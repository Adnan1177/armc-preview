import logging

from odoo import Command, api, fields, models
from odoo.addons.payment import utils as payment_utils

from .armc_tools import EXCEPTIONS, METHODS, SERVICES

_logger = logging.getLogger(__name__)


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    armc_from_site = fields.Boolean('من الموقع', readonly=True, copy=False)
    armc_ref = fields.Char('رقم الطلب', readonly=True, copy=False, index=True)
    armc_requester = fields.Selection([('individual', 'فرد'), ('org', 'منشأة')], 'صفة مقدّم الطلب')
    armc_org_size = fields.Char('حجم المنشأة')
    armc_services = fields.Char('الخدمات المطلوبة')
    armc_sub_services = fields.Text('أنواع الخدمات')
    armc_method = fields.Selection(list(METHODS.items()), 'طريقة الجلسة')
    armc_meet_url = fields.Char('رابط الجلسة المرئية')
    armc_appointment = fields.Datetime('موعد الجلسة')
    armc_invoice_id = fields.Many2one('account.move', 'فاتورة الجلسة الأولى', readonly=True, copy=False)
    armc_paid = fields.Boolean('تم دفع الجلسة الأولى', readonly=True, copy=False, tracking=True)
    armc_exception = fields.Selection(list(EXCEPTIONS.items()), 'حالة استثنائية', tracking=True, copy=False)
    armc_stage_index = fields.Integer(related='stage_id.armc_index')

    # ------------------------------------------------------------------ creation from the website
    @api.model
    def armc_create_booking(self, data, company):
        """Create partner, lead and the first-session invoice from the booking form.

        `data` is the validated form payload. Returns the lead (sudo)."""
        tools = self.env['armc.tools']
        local, e164 = tools.normalize_phone(data['phone'])
        Partner = self.env['res.partner'].sudo()
        partner = Partner.search(tools.phone_domain('phone', local), limit=1)
        name = f"{data['first'].strip()} {data['last'].strip()}".strip()
        if not partner:
            partner = Partner.create({'name': name, 'phone': e164, 'email': data['email'].strip(), 'company_id': False})
        elif not partner.email:
            partner.email = data['email'].strip()

        services = [s for s in data.get('svc') or [] if s]
        subs = []
        for key, label in (('subM', SERVICES['m']), ('subL', SERVICES['l']), ('subA', SERVICES['a'])):
            if data.get(key):
                subs.append(f"{label}: {'، '.join(data[key])}")
        method = {v: k for k, v in METHODS.items()}.get(data.get('method'), False)
        first_stage = self.env.ref('armc_website.stage_armc_new', raise_if_not_found=False)
        org = data.get('as') == 'منشأة'
        ref = self.env['ir.sequence'].sudo().next_by_code('armc.lead') or '/'
        # Who receives website requests (Settings > ARMC website); empty = unassigned.
        owner = self.env['res.users'].sudo().browse(int(tools.get_param('lead_user_id', '0') or 0)).exists()
        team = self.env['crm.team'].sudo().browse(int(tools.get_param('lead_team_id', '0') or 0)).exists()
        if not team and owner:
            team = owner.sale_team_id if 'sale_team_id' in owner._fields else self.env['crm.team']
        lead = self.sudo().create({
            'type': 'opportunity',
            'name': f"{ref} — {'، '.join(services) or 'طلب استشارة'}",
            'armc_ref': ref,
            'armc_from_site': True,
            'user_id': owner.id or False,
            'team_id': team.id or False,
            'partner_id': partner.id,
            'contact_name': name,
            'partner_name': data.get('orgName') if org else False,
            'phone': e164,
            'email_from': data['email'].strip(),
            'description': data.get('note') or False,
            'armc_requester': 'org' if org else 'individual',
            'armc_org_size': data.get('size') if org else False,
            'armc_services': '، '.join(services),
            'armc_sub_services': '\n'.join(subs) or False,
            'armc_method': method,
            'armc_exception': 'unpaid',
            'stage_id': first_stage.id if first_stage else False,
            'company_id': company.id,
        })
        lead._armc_create_invoice(company)
        return lead

    def _armc_fee_product(self):
        tools = self.env['armc.tools']
        product = self.env['product.product'].sudo().browse(int(tools.get_param('fee_product_id', '0') or 0)).exists()
        return product or self.env.ref('armc_website.product_first_session')

    def _armc_create_invoice(self, company):
        self.ensure_one()
        product = self._armc_fee_product()
        move = self.env['account.move'].sudo().with_company(company).create({
            'move_type': 'out_invoice',
            'partner_id': self.partner_id.id,
            'armc_lead_id': self.id,
            'invoice_origin': self.armc_ref,
            'invoice_line_ids': [Command.create({
                'product_id': product.id,
                'quantity': 1,
                'name': f"{product.name} — {self.armc_ref}",
            })],
        })
        self.sudo().armc_invoice_id = move.id
        return move

    # ------------------------------------------------------------------ payment
    def armc_payment_url(self):
        """Payment page for the first-session invoice.

        The invoice stays in draft until the payment is confirmed: Odoo then posts it and records the
        payment automatically, so abandoned requests never leave posted, unpaid invoices behind."""
        self.ensure_one()
        move = self.sudo().armc_invoice_id
        if not move or self.armc_paid or move.payment_state in ('paid', 'in_payment'):
            return ''
        if move.state == 'posted':
            return move._get_portal_payment_link()
        amount = move.amount_total
        token = payment_utils.generate_access_token(move.partner_id.id, amount, move.currency_id.id)
        return f'/payment/pay?invoice_id={move.id}&amount={amount}&access_token={token}'

    def armc_mark_paid(self):
        """Called when the first-session payment is confirmed by the payment provider."""
        paid_stage = self.env.ref('armc_website.stage_armc_paid', raise_if_not_found=False)
        for lead in self.sudo().filtered(lambda l: not l.armc_paid):
            vals = {'armc_paid': True, 'armc_exception': False}
            if paid_stage and lead.stage_id.armc_index < 0:
                vals['stage_id'] = paid_stage.id  # triggers the stage message
            lead.write(vals)
            lead._armc_send_invoice()

    def _armc_send_invoice(self):
        """Send the paid invoice: WhatsApp template (with the PDF) when configured, and always by email."""
        tools = self.env['armc.tools']
        for lead in self:
            move = lead.armc_invoice_id
            if not move or move.state != 'posted':
                continue
            tools.send_whatsapp(move, tools.get_param('wa_invoice_template', 'armc_invoice'))
            template = self.env.ref('account.email_template_edi_invoice', raise_if_not_found=False)
            if template and move.partner_id.email:
                try:
                    template.sudo().send_mail(move.id, force_send=False)
                except Exception:  # noqa: BLE001
                    _logger.exception('ARMC: invoice email failed for %s', move.name)

    # ------------------------------------------------------------------ notifications on change
    def write(self, vals):
        old = {lead.id: (lead.stage_id.id, lead.armc_exception) for lead in self} if ('stage_id' in vals or 'armc_exception' in vals) else {}
        res = super().write(vals)
        for lead in self.filtered('armc_from_site'):
            if lead.id not in old:
                continue
            old_stage, old_exc = old[lead.id]
            if 'stage_id' in vals and lead.stage_id.id != old_stage and lead.stage_id.armc_index >= 0:
                lead._armc_notify(lead.stage_id.armc_wa_template, lead.stage_id.armc_message)
            if 'armc_exception' in vals and lead.armc_exception and lead.armc_exception != old_exc and lead.armc_exception != 'unpaid':
                tools = self.env['armc.tools']
                lead._armc_notify(tools.get_param('wa_tpl_exc_' + lead.armc_exception, 'armc_exc_' + lead.armc_exception), EXCEPTIONS[lead.armc_exception])
        return res

    def _armc_notify(self, template_name, text):
        """Send the WhatsApp template for this change; if it cannot be sent, leave a note for the team."""
        self.ensure_one()
        sent = self.env['armc.tools'].send_whatsapp(self, template_name)
        if not sent:
            self.sudo().message_post(
                body=f"لم تُرسل رسالة واتساب تلقائيًا (القالب «{template_name or '—'}» غير مُعدّ أو غير معتمد). النص المقترح: {text or ''}",
                message_type='comment', subtype_xmlid='mail.mt_note')

    # ------------------------------------------------------------------ «تابع طلبك»
    def armc_track_payload(self):
        """Data shown to the customer in «تابع طلبك» (no internal notes)."""
        out = []
        for lead in self.sudo():
            idx = lead.stage_id.armc_index
            exc = lead.armc_exception or ''
            if idx < 0:
                idx, exc = 0, exc or 'unpaid'
            move = lead.armc_invoice_id
            invoice_url = pay_url = ''
            if move:
                move._portal_ensure_token()
                invoice_url = move.get_portal_url() if move.state == 'posted' else ''
                if not lead.armc_paid:
                    try:
                        pay_url = lead.armc_payment_url()
                    except Exception:  # noqa: BLE001
                        pay_url = ''
            out.append({
                'ref': lead.armc_ref or '',
                'name': (lead.contact_name or lead.partner_id.name or '').split(' ')[0],
                'svc': lead.armc_services or '',
                'advisor': lead.user_id.name or 'سيُحدَّد قريبًا',
                'date': lead.create_date.strftime('%d/%m/%Y') if lead.create_date else '',
                'stage': idx,
                'exc': exc,
                'method': METHODS.get(lead.armc_method, ''),
                'invoice_url': invoice_url,
                'pay_url': pay_url,
                'meet_url': lead.armc_meet_url or '',
                'deliv': [],
            })
        return out
