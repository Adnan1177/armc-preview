import base64
import json
import logging
import re
from datetime import timedelta

from markupsafe import escape

from odoo import fields, http
from odoo.http import request
from odoo.tools.misc import file_path

from odoo.addons.account_payment.controllers.payment import PaymentPortal
from odoo.addons.website.controllers.main import Website

from ..models.armc_tools import EXCEPTIONS, METHODS, SERVICES
from ..models.armc_visit import PAGE_NAMES, SOURCE_NAMES

_logger = logging.getLogger(__name__)

# page key -> (route, file name)
PAGES = {
    'home': ('/', 'Main'),
    'about': ('/about', 'About'),
    'services': ('/services', 'Services'),
    'svc_m': ('/services/management', 'Service-Management'),
    'svc_l': ('/services/legal', 'Service-Legal'),
    'svc_a': ('/services/accounting', 'Service-Accounting'),
    'booking': ('/booking', 'Booking'),
    'track': ('/track', 'Track'),
    'careers': ('/careers', 'Careers'),
    'contact': ('/contact', 'Contact'),
}
REVIEW_SCOPE = {'home': 'home', 'svc_m': 'm', 'svc_l': 'l', 'svc_a': 'a'}
TOKEN = re.compile(r'__([AE])__(/[^"\'#?\s<]*)')
HOME_SECTIONS = {
    'services': '#services', 'why': '#loop, .mwhy', 'journey': '#journey', 'reviews': '#reviews', 'cta': '.armc-cta',
}
MAX_FILE = 5 * 1024 * 1024
_CACHE = {}


def _read_page(name):
    if name not in _CACHE or request.env['ir.config_parameter'].sudo().get_param('armc_website.no_cache'):
        with open(file_path(f'armc_website/static/armc_pages/{name}.html'), encoding='utf-8') as f:
            _CACHE[name] = f.read()
    return _CACHE[name]


def _ok(**kw):
    return dict(ok=True, **kw)


def _err(msg):
    return {'ok': False, 'error': msg}


class ArmcPages(Website):
    """Public pages of the approved design, served inside Odoo."""

    # ------------------------------------------------------------------ language helpers
    def _armc_langs(self):
        website = request.website
        codes = website.language_ids.mapped('code') or [request.lang.code]
        ar = next((c for c in codes if c.startswith('ar')), 'ar_001')
        en = next((c for c in codes if c.startswith('en')), 'en_US')
        # Odoo resolves the visitor's language (URL prefix, then the language cookie, then the
        # browser, then the website default) and redirects to /en/... when English is chosen.
        is_en = request.lang.code.startswith('en') and en in codes and ar in codes
        return ar, en, is_en

    def _armc_url(self, path, lang_code):
        Lang = request.env['res.lang']
        frontend = Lang._get_frontend()
        if len(frontend) <= 1 or lang_code not in frontend:
            return path
        url_code = frontend[lang_code].url_code
        if url_code == request.env['ir.http']._get_default_lang().url_code:
            return path
        return f'/{url_code}' + ('' if path == '/' else path)

    def _armc_fee_preview(self):
        """Fee / VAT / total of the first session, shown in the booking summary before payment."""
        try:
            product = request.env['crm.lead'].sudo()._armc_fee_product()
            company = request.website.company_id
            taxes = product.taxes_id.filtered(lambda t: t.company_id == company or not t.company_id)
            res = taxes.compute_all(product.list_price, company.currency_id, 1, product=product)
            fmt = lambda v: f'{v:,.2f}'  # noqa: E731
            return {'fee': fmt(res['total_excluded']), 'tax': fmt(res['total_included'] - res['total_excluded']),
                    'total': fmt(res['total_included'])}
        except Exception:  # noqa: BLE001
            _logger.exception('ARMC: fee preview failed')
            return {}

    # ------------------------------------------------------------------ rendering
    def _armc_render(self, key, admin=False):
        ar, en, is_en = self._armc_langs()
        name = 'Admin' if admin else PAGES[key][1] + ('-EN' if is_en else '')
        html = _read_page(name)
        html = TOKEN.sub(lambda m: self._armc_url(m.group(2), ar if m.group(1) == 'A' else en), html)
        cfg = {'csrf': request.csrf_token(), 'lang': 'en' if is_en else 'ar'}
        if key == 'booking' and not admin:
            cfg.update(self._armc_fee_preview())
        html = html.replace('<!--ARMC_API-->', f'<script>window.ARMC_API = {json.dumps(cfg)};</script>', 1)
        tools = request.env['armc.tools']
        html = html.replace('__ARMC_WA__', re.sub(r'\D', '', tools.get_param('whatsapp_number', '')) or '')
        if not admin and key in REVIEW_SCOPE:
            html = self._armc_fill_reviews(html, REVIEW_SCOPE[key])
        if not admin and key == 'home':
            html = self._armc_apply_home(html, is_en)
        if not admin:
            self._armc_count_visit(key)
        return request.make_response(html, headers=[('Content-Type', 'text/html; charset=utf-8'), ('Cache-Control', 'no-store')])

    def _armc_fill_reviews(self, html, scope):
        a, b = html.find('<!--armc-rsec-->'), html.find('<!--/armc-rsec-->')
        if a < 0:
            return html
        reviews = request.env['armc.review'].public_list(scope)
        if not reviews:
            return html[:a] + html[b + len('<!--/armc-rsec-->'):]
        section = html[a:b]
        ca, cb = section.find('<!--armc-rcards-->'), section.find('</figure>') + len('</figure>')
        card_tpl = section[ca + len('<!--armc-rcards-->'):cb]
        star_svg = ''
        m = re.search(r'(<svg[^>]*>.*?</svg>)', section[section.find('__R_AVG__'):], re.S)
        if m:
            star_svg = m.group(1)
        cards = []
        for r in reviews:
            stars = ''.join(star_svg if i < r.stars else star_svg.replace('<svg ', '<svg style="opacity: .25" ', 1) for i in range(5))
            cards.append(card_tpl
                         .replace('__R_STARS_LABEL__', f'{r.stars} من 5')
                         .replace('__R_STARS__', stars)
                         .replace('__R_DATE__', str(escape(r.create_date.strftime('%d/%m/%Y'))))
                         .replace('__R_TEXT__', str(escape(r.text)))
                         .replace('__R_INI__', str(escape((r.name or ' ').strip()[:1])))
                         .replace('__R_NAME__', str(escape(r.name)))
                         .replace('__R_SVC__', str(escape(r.sub_service or SERVICES.get(r.service, '')))))
        shown = request.env['armc.review'].sudo().search([('state', '=', 'shown')] + ([] if scope == 'home' else [('service', '=', scope)]))
        avg = sum(shown.mapped('stars')) / len(shown) if shown else 0
        section = section[:ca + len('<!--armc-rcards-->')] + ''.join(cards) + section[section.find('<!--/armc-rcards-->'):]
        section = section.replace('__R_AVG__', f'{avg:.1f}').replace('__R_COUNT__', str(len(shown)))
        return html[:a] + section + html[b:]

    def _armc_apply_home(self, html, is_en):
        try:
            home = json.loads(request.env['armc.tools'].get_param('home', '{}') or '{}')
        except ValueError:
            home = {}
        hidden = [HOME_SECTIONS[s['k']] for s in home.get('secs', []) if not s.get('on') and s.get('k') in HOME_SECTIONS]
        if hidden:
            css = ', '.join(hidden) + '{display:none !important}'
            html = html.replace('</head>', f'<style>{css}</style></head>', 1)
        return html

    def _armc_count_visit(self, key):
        try:
            ua = (request.httprequest.user_agent.string or '').lower()
            if any(b in ua for b in ('bot', 'crawl', 'spider', 'preview')):
                return
            source = request.env['armc.visit'].source_of(request.httprequest.referrer, request.httprequest.host.split(':')[0])
            request.env['armc.visit'].sudo().hit(key, source)
        except Exception:  # noqa: BLE001 — counting must never break the page
            _logger.exception('ARMC: visit counter failed')

    # ------------------------------------------------------------------ routes
    @http.route('/', type='http', auth='public', website=True, sitemap=True)
    def index(self, **kw):
        return self._armc_render('home')

    @http.route('/about', type='http', auth='public', website=True, sitemap=True)
    def armc_about(self, **kw):
        return self._armc_render('about')

    @http.route('/services', type='http', auth='public', website=True, sitemap=True)
    def armc_services(self, **kw):
        return self._armc_render('services')

    @http.route('/services/management', type='http', auth='public', website=True, sitemap=True)
    def armc_svc_m(self, **kw):
        return self._armc_render('svc_m')

    @http.route('/services/legal', type='http', auth='public', website=True, sitemap=True)
    def armc_svc_l(self, **kw):
        return self._armc_render('svc_l')

    @http.route('/services/accounting', type='http', auth='public', website=True, sitemap=True)
    def armc_svc_a(self, **kw):
        return self._armc_render('svc_a')

    @http.route('/booking', type='http', auth='public', website=True, sitemap=True)
    def armc_booking(self, **kw):
        return self._armc_render('booking')

    @http.route('/track', type='http', auth='public', website=True, sitemap=False)
    def armc_track(self, **kw):
        return self._armc_render('track')

    @http.route('/careers', type='http', auth='public', website=True, sitemap=True)
    def armc_careers(self, **kw):
        return self._armc_render('careers')

    @http.route('/contact', type='http', auth='public', website=True, sitemap=True)
    def armc_contact(self, **kw):
        return self._armc_render('contact')

    @http.route('/armc-admin', type='http', auth='public', website=True, sitemap=False)
    def armc_admin_page(self, **kw):
        return self._armc_render('admin', admin=True)


class ArmcApi(http.Controller):
    """JSON endpoints used by the pages. Business errors return {'ok': False, 'error': '...'}."""

    # ------------------------------------------------------------------ OTP
    @http.route('/armc/otp/send', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def otp_send(self, phone='', purpose='booking', **kw):
        if purpose not in ('booking', 'track', 'admin'):
            return _err('طلب غير صالح.')
        tools = request.env['armc.tools']
        local, _e164 = tools.normalize_phone(phone)
        if not local:
            return _err('أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx')
        if purpose == 'track' and not self._leads_for_phone(local):
            return _err('لا يوجد طلب مسجّل بهذا الرقم.')
        if purpose == 'admin' and not self._admin_user_for_phone(local):
            return _err('هذا الرقم غير مسجّل كمدير للموقع.')
        ok, error = request.env['armc.otp'].issue(local, purpose)
        return _ok() if ok else _err(error)

    # ------------------------------------------------------------------ booking
    @http.route('/armc/booking/submit', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def booking_submit(self, code='', **data):
        tools = request.env['armc.tools']
        required = ('first', 'last', 'phone', 'email', 'as', 'method')
        if any(not (data.get(k) or '').strip() for k in required) or not data.get('svc'):
            return _err('يرجى استكمال الحقول المطلوبة.')
        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', data['email'].strip()):
            return _err('أدخل بريدًا إلكترونيًا صحيحًا.')
        local, _e164 = tools.normalize_phone(data['phone'])
        if not local:
            return _err('أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx')
        ok, error = request.env['armc.otp'].check(local, 'booking', code)
        if not ok:
            return _err(error)
        for key in ('first', 'last', 'orgName', 'note', 'size'):
            data[key] = (data.get(key) or '')[:500]
        lead = request.env['crm.lead'].sudo().armc_create_booking(data, request.website.company_id)
        move = lead.armc_invoice_id
        try:
            pay_url = lead.armc_payment_url()
        except Exception:  # noqa: BLE001
            _logger.exception('ARMC: payment link failed for %s', lead.armc_ref)
            pay_url = ''
        request.session['armc_phone'] = local
        request.session['armc_refs'] = list(set((request.session.get('armc_refs') or []) + [lead.armc_ref]))
        fmt = lambda v: f'{v:,.2f}'  # noqa: E731
        return _ok(ref=lead.armc_ref, fee=fmt(move.amount_untaxed), tax=fmt(move.amount_tax), total=fmt(move.amount_total), pay_url=pay_url)

    @http.route('/armc/booking/status', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def booking_status(self, ref='', **kw):
        if ref not in (request.session.get('armc_refs') or []):
            return _err('')
        lead = request.env['crm.lead'].sudo().search([('armc_ref', '=', ref)], limit=1)
        if not lead or not lead.armc_paid:
            return _err('')
        return _ok(ref=lead.armc_ref, first=(lead.contact_name or '').split(' ')[0])

    # ------------------------------------------------------------------ track
    def _leads_for_phone(self, raw):
        tools = request.env['armc.tools']
        leads = request.env['crm.lead'].sudo().with_context(active_test=False).search(
            [('armc_from_site', '=', True)] + tools.phone_domain('phone', raw), order='create_date desc', limit=20)
        return leads.filtered(lambda l: tools.same_phone(l.phone, raw))

    @http.route('/armc/track/login', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def track_login(self, phone='', code='', **kw):
        ok, error = request.env['armc.otp'].check(phone, 'track', code)
        if not ok:
            return _err(error)
        local, _e = request.env['armc.tools'].normalize_phone(phone)
        request.session['armc_phone'] = local
        return _ok(orders=self._leads_for_phone(local).armc_track_payload())

    @http.route('/armc/track/session', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def track_session(self, **kw):
        phone = request.session.get('armc_phone')
        if not phone:
            return _err('')
        return _ok(orders=self._leads_for_phone(phone).armc_track_payload())

    @http.route('/armc/track/logout', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def track_logout(self, **kw):
        request.session.pop('armc_phone', None)
        return _ok()

    @http.route('/armc/review/submit', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def review_submit(self, ref='', stars=0, text='', **kw):
        phone = request.session.get('armc_phone')
        if not phone:
            return _err('انتهت الجلسة. سجّل الدخول مرة أخرى.')
        lead = self._leads_for_phone(phone).filtered(lambda l: l.armc_ref == ref)[:1]
        if not lead:
            return _err('الطلب غير موجود.')
        try:
            stars = int(stars)
        except (TypeError, ValueError):
            stars = 0
        if not 1 <= stars <= 5:
            return _err('اختر عدد النجوم.')
        Review = request.env['armc.review'].sudo()
        if Review.search_count([('lead_id', '=', lead.id)]):
            return _err('سبق أن قيّمت هذا الطلب، شكرًا لك.')
        words = [w[2:] if w.startswith('ال') and len(w) > 2 else w for w in (lead.contact_name or '').split()]
        display = '. '.join(w[:1] for w in words[:2]) + '.' if words else 'عميل'
        svc_key = next((k for k, v in SERVICES.items() if v in (lead.armc_services or '')), 'm')
        Review.create({'name': display, 'lead_id': lead.id, 'service': svc_key, 'stars': stars,
                       'text': (text or '').strip()[:600] or '—'})
        return _ok()

    # ------------------------------------------------------------------ careers / contact (multipart)
    def _json(self, data):
        return request.make_json_response(data)

    def _file(self, upload, exts):
        if not upload or not getattr(upload, 'filename', ''):
            return None, None, ''
        name = upload.filename
        if not re.search(r'\.(' + exts + r')$', name, re.I):
            return None, None, 'نوع الملف غير مسموح.'
        content = upload.read(MAX_FILE + 1)
        if len(content) > MAX_FILE:
            return None, None, 'حجم الملف أكبر من 5 ميجابايت.'
        return base64.b64encode(content), name, ''

    def _basic_errors(self, post):
        tools = request.env['armc.tools']
        if any(not (post.get(k) or '').strip() for k in ('first', 'last', 'phone', 'email')):
            return 'يرجى استكمال الحقول المطلوبة.'
        if not tools.normalize_phone(post['phone'])[0]:
            return 'أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx'
        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', post['email'].strip()):
            return 'أدخل بريدًا إلكترونيًا صحيحًا.'
        return ''

    @http.route('/armc/careers/submit', type='http', auth='public', website=True, methods=['POST'], csrf=True)
    def careers_submit(self, **post):
        error = self._basic_errors(post)
        cv, cv_name, ferr = self._file(request.httprequest.files.get('cv'), 'pdf')
        if error or ferr or not cv:
            return self._json(_err(error or ferr or 'أرفق سيرتك الذاتية بصيغة PDF.'))
        clip = lambda k, n=200: (post.get(k) or '').strip()[:n]  # noqa: E731
        request.env['armc.application'].sudo().create({
            'kind': 'train' if post.get('kind') == 'train' else 'job',
            'first': clip('first'), 'last': clip('last'), 'phone': request.env['armc.tools'].normalize_phone(post['phone'])[1],
            'email': clip('email'), 'city': clip('city'), 'qual': clip('qual'), 'major': clip('major'),
            'experience': clip('exp'), 'start': clip('start'), 'university': clip('uni'), 'period': clip('period'),
            'training_type': clip('ttype'), 'linkedin': clip('linkedin', 300), 'bio': clip('bio', 1000), 'birkman': clip('birk'),
            'cv': cv, 'cv_name': cv_name,
        })
        return self._json(_ok())

    @http.route('/armc/contact/submit', type='http', auth='public', website=True, methods=['POST'], csrf=True)
    def contact_submit(self, **post):
        error = self._basic_errors(post) or ('' if (post.get('msg') or '').strip() else 'اكتب نص الرسالة.')
        att, att_name, ferr = self._file(request.httprequest.files.get('att'), 'pdf|png|jpe?g|webp|heic')
        if error or ferr:
            return self._json(_err(error or ferr))
        types = {'استفسار': 'inquiry', 'شكوى': 'complaint', 'Inquiry': 'inquiry', 'Complaint': 'complaint'}
        request.env['armc.message'].sudo().create({
            'first': post['first'].strip()[:200], 'last': post['last'].strip()[:200],
            'phone': request.env['armc.tools'].normalize_phone(post['phone'])[1], 'email': post['email'].strip()[:200],
            'msg_type': types.get(post.get('type'), 'other'), 'body': post['msg'].strip()[:2000],
            'attachment': att or False, 'attachment_name': att_name or False,
        })
        return self._json(_ok())

    # ------------------------------------------------------------------ admin
    def _admin_user_for_phone(self, raw):
        tools = request.env['armc.tools']
        users = request.env['res.users'].sudo().search([('share', '=', False)])
        return users.filtered(lambda u: tools.same_phone(u.partner_id.phone, raw) and u.has_group('armc_website.group_armc_manager'))[:1]

    def _admin_user(self):
        uid = request.session.get('armc_admin_uid')
        if uid:
            user = request.env['res.users'].sudo().browse(uid).exists()
            if user and user.has_group('armc_website.group_armc_manager'):
                return user
        if request.session.uid and request.env.user.has_group('armc_website.group_armc_manager'):
            return request.env.user
        return None

    @http.route('/armc/admin/login', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def admin_login(self, phone='', code='', **kw):
        user = self._admin_user_for_phone(phone)
        if not user:
            return _err('هذا الرقم غير مسجّل كمدير للموقع.')
        ok, error = request.env['armc.otp'].check(phone, 'admin', code)
        if not ok:
            return _err(error)
        request.session['armc_admin_uid'] = user.id
        return _ok()

    @http.route('/armc/admin/logout', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def admin_logout(self, **kw):
        request.session.pop('armc_admin_uid', None)
        return _ok()

    @http.route('/armc/admin/data', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def admin_data(self, **kw):
        user = self._admin_user()
        if not user:
            return _err('')
        env = request.env(su=True)
        leads = env['crm.lead'].search([('armc_from_site', '=', True)], order='create_date desc', limit=300)
        now = fields.Datetime.now()
        orders = []
        for lead in leads:
            idx = lead.stage_id.armc_index
            if idx < 0:
                continue  # unpaid requests stay in CRM; the board shows paid ones
            age = now - lead.create_date
            ago = f'منذ {age.days} يوم' if age.days >= 1 else f'منذ {max(1, age.seconds // 3600)} ساعة'
            orders.append({
                'id': lead.armc_ref, 'lid': lead.id, 'name': lead.partner_name or lead.contact_name or lead.partner_id.name or '',
                'svc': lead.armc_services or '', 'method': METHODS.get(lead.armc_method, ''),
                'amount': f'{lead.armc_invoice_id.amount_total:,.2f} ر.س' if lead.armc_invoice_id else '',
                'stage': idx, 'ago': ago, 'exc': EXCEPTIONS.get(lead.armc_exception, '') if lead.armc_exception != 'unpaid' else '',
            })
        reviews = [{
            'rid': r.id, 'name': r.name, 'svc': SERVICES.get(r.service, ''), 'stars': r.stars,
            'date': r.create_date.strftime('%d/%m'), 'status': r.state, 'home': r.on_home, 'text': r.text,
        } for r in env['armc.review'].search([], limit=200)]
        msg_types = dict(env['armc.message']._fields['msg_type'].selection)
        msgs = [{
            'mid': m.id, 'name': m.full_name, 'type': msg_types.get(m.msg_type, ''), 'date': m.create_date.strftime('%d/%m %H:%M'),
            'att': bool(m.attachment), 'new': m.state == 'new', 'text': m.body,
        } for m in env['armc.message'].search([], limit=200)]
        app_states = dict(env['armc.application']._fields['state'].selection)
        apps = [{
            'name': a.full_name, 'type': 'توظيف' if a.kind == 'job' else 'تدريب', 'major': a.major or '', 'qual': a.qual or '',
            'city': a.city or '', 'birk': a.birkman or '', 'date': a.create_date.strftime('%d/%m'), 'status': app_states.get(a.state, ''),
        } for a in env['armc.application'].search([], limit=200)]
        series, kpi = self._admin_stats(env, leads)
        try:
            home = json.loads(env['armc.tools'].get_param('home', '{}') or '{}')
        except ValueError:
            home = {}
        return _ok(orders=orders, reviews=reviews, msgs=msgs, apps=apps, S=series, kpi=kpi, home=home, user=user.name)

    def _admin_stats(self, env, leads):
        today = fields.Date.context_today(env['res.users'])
        visits = env['armc.visit'].search([('day', '>', today - timedelta(days=180))])
        per_day = {}
        for v in visits:
            per_day[v.day] = per_day.get(v.day, 0) + v.count
        series, kpi = {}, {'orders': {}, 'ordersD': {}, 'visitsD': {}, 'conv': {}, 'sources': [], 'pages': []}
        for n in (7, 30, 90):
            days = [today - timedelta(days=n - 1 - i) for i in range(n)]
            cur = [per_day.get(d, 0) for d in days]
            prev = sum(per_day.get(today - timedelta(days=2 * n - 1 - i), 0) for i in range(n))
            series[str(n)] = cur
            start = fields.Datetime.to_datetime(days[0])
            prev_start = start - timedelta(days=n)
            paid = leads.filtered(lambda l: l.armc_paid)
            cur_orders = len(paid.filtered(lambda l: l.create_date >= start))
            prev_orders = len(paid.filtered(lambda l: prev_start <= l.create_date < start))
            pct = lambda a, b: (f'{"+" if a >= b else "−"}{abs(round((a - b) / b * 100))}%' if b else '')  # noqa: E731
            kpi['orders'][str(n)] = str(cur_orders)
            kpi['ordersD'][str(n)] = pct(cur_orders, prev_orders)
            kpi['visitsD'][str(n)] = pct(sum(cur), prev)
            kpi['conv'][str(n)] = f'{(cur_orders / sum(cur) * 100):.1f}%' if sum(cur) else '—'
        last30 = visits.filtered(lambda v: v.day > today - timedelta(days=30))
        total = sum(last30.mapped('count')) or 0
        by_src, by_page = {}, {}
        for v in last30:
            by_src[v.source] = by_src.get(v.source, 0) + v.count
            by_page[v.page] = by_page.get(v.page, 0) + v.count
        kpi['sources'] = [[SOURCE_NAMES.get(k, k), round(c / total * 100) if total else 0]
                          for k, c in sorted(by_src.items(), key=lambda x: -x[1])[:5]] or [['لا توجد زيارات بعد', 0]]
        kpi['pages'] = [[PAGE_NAMES.get(k, k), f'{c:,}'] for k, c in sorted(by_page.items(), key=lambda x: -x[1])[:5]] or [['—', '0']]
        return series, kpi

    @http.route('/armc/admin/order', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def admin_order(self, lead_id=0, stage=None, exc=None, **kw):
        if not self._admin_user():
            return _err('انتهت الجلسة.')
        lead = request.env['crm.lead'].sudo().browse(int(lead_id)).exists()
        if not lead or not lead.armc_from_site:
            return _err('الطلب غير موجود.')
        vals = {}
        if stage is not None:
            st = request.env['crm.stage'].sudo().search([('armc_index', '=', int(stage))], limit=1)
            if st:
                vals['stage_id'] = st.id
        if exc is not None:
            vals['armc_exception'] = {v: k for k, v in EXCEPTIONS.items()}.get(exc, False)
        if vals:
            lead.with_user(self._admin_user()).sudo().write(vals)
        return _ok()

    @http.route('/armc/admin/review', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def admin_review(self, review_id=0, status=None, home=None, **kw):
        if not self._admin_user():
            return _err('انتهت الجلسة.')
        review = request.env['armc.review'].sudo().browse(int(review_id)).exists()
        if not review:
            return _err('التقييم غير موجود.')
        vals = {}
        if status in ('pending', 'shown', 'hidden'):
            vals['state'] = status
        if home is not None:
            vals['on_home'] = bool(home)
        review.write(vals)
        return _ok()

    @http.route('/armc/admin/message_done', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def admin_message_done(self, message_id=0, **kw):
        if not self._admin_user():
            return _err('انتهت الجلسة.')
        request.env['armc.message'].sudo().browse(int(message_id)).exists().write({'state': 'done'})
        return _ok()

    @http.route('/armc/admin/home', type='jsonrpc', auth='public', website=True, methods=['POST'])
    def admin_home(self, **data):
        if not self._admin_user():
            return _err('انتهت الجلسة.')
        keep = {k: data[k] for k in ('secs', 'heroTitle', 'heroText', 'btn1', 'btn2') if k in data}
        request.env['armc.tools'].set_param('home', json.dumps(keep, ensure_ascii=False))
        return _ok()


class ArmcPaymentPortal(PaymentPortal):
    """Use the ARMC payment page for first-session invoices of website requests."""

    def _armc_invoice(self, invoice_id):
        try:
            invoice = request.env['account.move'].sudo().browse(int(invoice_id)).exists()
        except (TypeError, ValueError):
            return None
        return invoice if invoice and invoice.armc_lead_id else None

    def _get_payment_page_template_xmlid(self, **kwargs):
        if self._armc_invoice(kwargs.get('invoice_id')):
            return 'armc_website.payment_page'
        return super()._get_payment_page_template_xmlid(**kwargs)

    def _get_extra_payment_form_values(self, invoice_id=None, access_token=None, **kwargs):
        values = super()._get_extra_payment_form_values(invoice_id=invoice_id, access_token=access_token, **kwargs)
        invoice = self._armc_invoice(invoice_id)
        if invoice:
            values.update(
                armc_lead=invoice.armc_lead_id, armc_invoice=invoice,
                submit_button_label='Pay now' if (getattr(request, 'lang', None) and request.lang.code or '').startswith('en') else 'ادفع الآن',
            )
        return values
