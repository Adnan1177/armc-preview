"""Form pages for the approved theme: Booking (consultation request + WhatsApp code + payment),
Careers (jobs / training) and Contact. Field specs follow the client's form spec (2026-11-30)."""
from api_js import API_JS
from gensite import *  # noqa
from services_data import SERVICES

def H(n):
    return '{{' + n + '}}'

GUIDE = 'أحتاج إلى توجيه لتحديد الخدمة المناسبة'

FORM_CSS = r'''
.fgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 18px}
.fl{display:flex;flex-direction:column;gap:8px;min-width:0}.full{grid-column:1/-1}
.lb{font-weight:600;font-size:15px;color:var(--fg)}.lb em{color:#E07B1F;font-style:normal}.lb small{font-weight:400;color:var(--fg3);font-size:13px}
.in{font-family:inherit;font-size:16px;padding:14px 16px;border:1.5px solid rgba(var(--ln),0.22);border-radius:14px;background:var(--bg3);color:var(--fg);outline:none;transition:border-color .2s,box-shadow .2s;width:100%;box-sizing:border-box}
.in:focus{border-color:#FFC800 !important;box-shadow:0 0 0 4px rgba(255,200,0,.2)}
.in::placeholder{color:var(--fg3);opacity:.75}
.ltr{direction:ltr;text-align:right;font-family:'IBM Plex Sans',sans-serif}
select.in{appearance:none;-webkit-appearance:none;cursor:pointer;background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:22px 52%,16px 52%;background-size:6px 6px;background-repeat:no-repeat}
textarea.in{resize:vertical;min-height:120px;line-height:1.8}
.er{color:#E07B1F;font-size:13px;font-weight:600}
.hint{color:var(--fg3);font-size:13px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.opt{font-family:inherit;font-size:15px;font-weight:600;color:var(--fg);background:var(--bg3);border:1.5px solid rgba(var(--ln),0.22);border-radius:999px;padding:11px 18px;cursor:pointer;display:inline-flex;align-items:center;gap:10px;text-align:right;transition:border-color .2s,background .2s,transform .2s}
.opt:hover{border-color:rgba(255,200,0,.6);transform:translateY(-1px)}
.opt::before{content:"";width:18px;height:18px;border:2px solid rgba(var(--ln),.45);border-radius:50%;flex:none;box-sizing:border-box;transition:all .2s}
.opt.m::before{border-radius:6px}
.opt[aria-pressed="true"]{background:rgba(255,200,0,.14);border-color:#FFC800}
.opt[aria-pressed="true"]::before{background:#FFC800;border-color:#FFC800;box-shadow:inset 0 0 0 3px var(--bg3)}
.opt.m[aria-pressed="true"]::before{box-shadow:none;background:#FFC800 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%232B4944' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/12px no-repeat}
.opt.g{border-style:dashed}
.subbox{grid-column:1/-1;border:1px dashed rgba(255,200,0,.5);border-radius:22px;padding:20px 22px;background:rgba(255,200,0,.05);display:flex;flex-direction:column;gap:12px}
.subbox h4{margin:0;font-size:16px;display:flex;align-items:center;gap:10px}
.fcard{background:var(--card);border:1px solid rgba(var(--ln),.12);border-radius:32px;padding:40px 36px;box-shadow:var(--shadow);box-sizing:border-box;min-width:0}
.sect{grid-column:1/-1;margin:16px 0 0;font-size:14px;color:var(--acc);font-weight:700;display:flex;align-items:center;gap:12px}
.sect::after{content:"";flex:1;height:1px;background:rgba(var(--ln),.14)}
.sect:first-child{margin-top:0}
.fileb{display:flex;align-items:center;gap:14px;border:1.5px dashed rgba(var(--ln),.32);border-radius:18px;padding:18px 20px;cursor:pointer;background:var(--bg3);transition:border-color .2s}
.fileb:hover{border-color:#FFC800}
.sr{position:absolute;width:1px;height:1px;opacity:0;overflow:hidden}
.otp{flex:1 1 0;min-width:0;max-width:66px;width:auto;height:auto;aspect-ratio:66/74;box-sizing:border-box;padding:0;margin:0;-webkit-appearance:none;appearance:none;text-align:center;font-size:30px;font-family:'IBM Plex Sans',sans-serif;font-weight:600;border:2px solid rgba(var(--ln),.35);border-radius:16px;background:var(--bg3);color:var(--fg);outline:none}
.otp{caret-color:#FFC800;transition:border-color .25s,box-shadow .25s,transform .25s cubic-bezier(.2,.7,.2,1),background .25s}
.otp:focus{border-color:#FFC800;box-shadow:0 0 0 4px rgba(255,200,0,.18);transform:translateY(-2px)}
.otp::selection{background:transparent}
.otp.filled{border-color:rgba(255,200,0,.75);background:rgba(255,200,0,.08)}
.otp.pop{animation:otppop .32s cubic-bezier(.2,.9,.3,1.4)}
@keyframes otppop{0%{transform:scale(.86)}60%{transform:scale(1.08)}100%{transform:scale(1)}}
[role=group].done .otp{animation:otpdone .5s ease both}
[role=group].done .otp:nth-child(2){animation-delay:.06s}[role=group].done .otp:nth-child(3){animation-delay:.12s}[role=group].done .otp:nth-child(4){animation-delay:.18s}
@keyframes otpdone{0%{box-shadow:0 0 0 0 rgba(255,200,0,.45)}50%{box-shadow:0 0 0 6px rgba(255,200,0,.22);transform:translateY(-3px)}100%{box-shadow:0 0 0 0 rgba(255,200,0,0);transform:none}}
@media (prefers-reduced-motion: reduce){.otp,.otp.pop,[role=group].done .otp{animation:none !important;transition:none !important;transform:none !important}}
.tabs{display:inline-flex;gap:4px;background:var(--card);border:1px solid rgba(var(--ln),.14);border-radius:999px;padding:5px}
.tab{font-family:inherit;font-size:16px;font-weight:600;border:0;border-radius:999px;padding:12px 26px;cursor:pointer;background:transparent;color:var(--fg)}
.tab[aria-selected="true"]{background:#FFC800;color:#2B4944}
.pbtn{width:100%;min-height:58px;font-family:inherit;font-size:17px;font-weight:700;border:0;border-radius:999px;background:#FFC800;color:#2B4944;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:10px}
.sbtn{min-height:56px;padding:0 26px;font-family:inherit;font-size:16px;font-weight:600;border:1.5px solid rgba(var(--ln),.3);border-radius:999px;background:transparent;color:var(--fg);cursor:pointer}
.side{background:#2B4944;color:#FFFFFF;border-radius:32px 32px 32px 96px;padding:34px 30px;box-sizing:border-box;position:relative;overflow:hidden;min-width:0}
.side dt{color:#B9CCC7}.side dd{margin:0;font-weight:600;text-align:left}
@media (max-width: 640px){.fgrid{grid-template-columns:1fr}.fcard{padding:28px 20px;border-radius:26px}.otp{max-width:60px;font-size:26px;border-radius:14px}}
'''


def lbl(label, req):
    return '<span class="lb">' + label + (' <em>*</em>' if req else ' <small>(اختياري)</small>') + '</span>'


def err(k):
    return '<sc-if value="' + H('e_' + k) + '" hint-placeholder-val="{{ false }}"><span class="er" role="alert">' + H('e_' + k) + '</span></sc-if>'


def inp(label, k, typ='text', req=True, ph='', ltr=False, full=False, maxlen=None, mode=None):
    extra = (f' maxlength="{maxlen}"' if maxlen else '') + (f' inputmode="{mode}"' if mode else '')
    return ('<label class="fl' + (' full' if full else '') + '">' + lbl(label, req) +
            f'<input class="in{" ltr" if ltr else ""}" type="{typ}" value="' + H('v_' + k) + '" onChange="' + H('on_' + k) + f'" placeholder="{ph}"{extra} style="border-color: ' + H('b_' + k) + '">'
            + err(k) + '</label>')


def area(label, k, maxlen, req=False, ph=''):
    return ('<label class="fl full">' + lbl(label, req) +
            f'<textarea class="in" rows="4" maxlength="{maxlen}" onChange="' + H('on_' + k) + f'" placeholder="{ph}" style="border-color: ' + H('b_' + k) + '">' + H('v_' + k) + '</textarea>'
            + f'<span class="hint">حتى {maxlen} حرف</span>' + err(k) + '</label>')


def sel(label, k, opts, req=True):
    o = ''.join(f'<option value="{x}">{x}</option>' for x in opts)
    return ('<label class="fl">' + lbl(label, req) + '<select class="in" onChange="' + H('on_' + k) + '" style="border-color: ' + H('b_' + k) + '"><option value="">اختر</option>' + o + '</select>' + err(k) + '</label>')


def chips(label, k, multi=False, req=True, full=True, hint=''):
    h = f'<span class="hint">{hint}</span>' if hint else ''
    return ('<div class="fl' + (' full' if full else '') + '" role="group" aria-label="' + label + '">' + lbl(label, req) + h +
            '<div class="chips"><sc-for list="' + H('L_' + k) + '" as="o" hint-placeholder-count="3"><button type="button" class="opt' + (' m' if multi else '') + ' ' + H('o.cls') + '" aria-pressed="' + H('o.pressed') + '" onClick="' + H('o.pick') + '">' + H('o.label') + '</button></sc-for></div>'
            + err(k) + '</div>')


def filebox(label, k, accept, hint, req=True):
    return ('<div class="fl full">' + lbl(label, req) +
            f'<label class="fileb" style="border-color: ' + H('b_' + k) + f'"><input class="sr" type="file" accept="{accept}" onChange="' + H('on_' + k) + '">'
            '<span style="width: 46px; height: 46px; flex: none; border-radius: 14px; background: rgba(255,200,0,.14); color: var(--acc); display: inline-flex; align-items: center; justify-content: center">' + svg('<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3"/>', 22) + '</span>'
            '<span style="display: flex; flex-direction: column; gap: 2px; min-width: 0"><b style="font-size: 15px; overflow-wrap: anywhere">' + H('fn_' + k) + f'</b><span class="hint">{hint}</span></span></label>'
            + err(k) + '</div>')


APIERR = '<sc-if value="{{apiErr}}" hint-placeholder-val="{{ false }}"><p role="alert" style="margin: 18px 0 0; color: #E07B1F; font-weight: 600">{{apiErr}}</p></sc-if>'

JS_HELPERS = r'''const st = this.state;
    ''' + API_JS + r'''
    const PH = /^05\d{8}$/, EM = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    const REQ = 'هذا الحقل مطلوب';
    const one = (k, opts) => opts.map((o) => ({ label: o, cls: '', pressed: st[k] === o ? 'true' : 'false', pick: () => this.setState({ [k]: o }) }));
    const many = (k, opts, guide) => opts.map((o) => { const on = st[k].includes(o); return { label: o, cls: o === guide ? 'g' : '', pressed: on ? 'true' : 'false', pick: () => { let v = st[k].slice(); if (on) v = v.filter((x) => x !== o); else if (o === guide) v = [o]; else v = v.filter((x) => x !== guide).concat(o); this.setState({ [k]: v }); } }; });
    const fileOn = (k, re, msg) => (e) => { const f = e.target.files && e.target.files[0]; if (!f) return; const ok = re.test(f.name) && f.size <= 5 * 1024 * 1024; window.__armcFiles = window.__armcFiles || {}; window.__armcFiles[k] = ok ? f : null; this.setState({ [k]: ok ? f.name : '', [k + 'Bad']: ok ? '' : msg }); };
    const post = (path, fields, files) => { const fd = new FormData(); Object.keys(fields).forEach((k) => fd.append(k, Array.isArray(fields[k]) ? JSON.stringify(fields[k]) : (fields[k] == null ? '' : fields[k]))); (files || []).forEach((k) => { const fl = (window.__armcFiles || {})[k]; if (fl) fd.append(k, fl, fl.name); }); fd.append('csrf_token', window.ARMC_API.csrf); return fetch(path, { method: 'POST', credentials: 'same-origin', body: fd }).then((r) => r.json()); };
    const F = {};
    const bind = (keys, errs, show) => keys.forEach((k) => { const e = show ? (errs[k] || '') : ''; F['v_' + k] = st[k]; F['on_' + k] = (ev) => this.setState({ [k]: k === 'phone' ? toEn(ev.target.value).trim() : ev.target.value }); F['e_' + k] = e; F['b_' + k] = e ? '#E07B1F' : 'rgba(var(--ln),0.22)'; });'''


def small_hero(kicker, h1, lead, extra=''):
    return f'''<section class="hero" style="position: relative; padding: 170px 24px 60px; overflow: hidden">
<div class="glow" aria-hidden="true" style="position: absolute; left: 4%; top: 40px; width: 560px; height: 560px; border-radius: 50%; opacity: var(--glow); background: radial-gradient(circle, rgba(255,200,0,0.24) 0%, rgba(255,200,0,0.06) 40%, transparent 70%)"></div>
<svg class="spin" aria-hidden="true" style="position: absolute; left: 2%; top: -80px; width: 620px; height: 620px; opacity: 0.16" viewBox="0 0 700 700"><g fill="none" stroke="#FFC800" stroke-width="1"><circle cx="350" cy="350" r="340"/><circle cx="350" cy="350" r="260"/><circle cx="350" cy="350" r="180"/></g><circle cx="350" cy="10" r="5" fill="#FFC800"/></svg>
<div style="max-width: 1240px; margin: 0 auto; position: relative">
<p class="up d1" style="margin: 0 0 18px; font-size: 15px; color: var(--acc); font-weight: 600; display: inline-flex; align-items: center; gap: 10px"><span style="width: 8px; height: 8px; border-radius: 50%; background: #FFC800; box-shadow: 0 0 12px #FFC800"></span>{kicker}</p>
<h1 class="up d2" style="margin: 0; font-size: 64px; line-height: 1.2; font-weight: 700">{h1}</h1>
<p class="up d3" style="margin: 20px 0 0; font-size: 19px; line-height: 1.9; color: var(--fg2); max-width: 680px">{lead}</p>
{extra}
</div>
</section>'''


def bullet(t, c='#FFC800'):
    return f'<div style="display: flex; align-items: flex-start; gap: 10px"><span style="width: 8px; height: 8px; margin-top: 9px; flex: none; border-radius: 50%; background: {c}"></span><span>{t}</span></div>'


SIDE_RINGS = '<svg class="spin" style="position: absolute; left: -180px; bottom: -200px; width: 400px; opacity: 0.14" viewBox="0 0 400 400" aria-hidden="true"><g fill="none" stroke="#FFC800"><circle cx="200" cy="200" r="190"/><circle cx="200" cy="200" r="130"/></g></svg>'

# ================================================================ BOOKING
def booking():
    m, l, a = (SERVICES[k] for k in 'mla')
    SV = [m['name'], l['name'], a['name'], GUIDE]
    sub_box = lambda key, title, icon: ('<sc-if value="' + H('show' + key) + '" hint-placeholder-val="{{ false }}"><div class="subbox drop" role="group"><h4><span class="icb" style="width: 34px; height: 34px; border-radius: 10px">' + svg(ICONS[icon], 17, '#FFC800', 1.8) + '</span>' + title + ' <small style="font-weight: 400; color: var(--fg3); font-size: 13px">(اختياري — يمكن اختيار أكثر من خيار)</small></h4>'
                                        '<div class="chips"><sc-for list="' + H('L_sub' + key) + '" as="o" hint-placeholder-count="4"><button type="button" class="opt m ' + H('o.cls') + '" aria-pressed="' + H('o.pressed') + '" onClick="' + H('o.pick') + '">' + H('o.label') + '</button></sc-for></div></div></sc-if>')
    step1 = ('<sc-if value="{{isStep1}}" hint-placeholder-val="{{ true }}"><div class="up">'
             '<h2 style="margin: 0 0 26px; font-size: 30px">طلب استشارة</h2>'
             '<div class="fgrid">'
             '<p class="sect">بياناتك</p>'
             + inp('الاسم الأول', 'first', ph='مثال: محمد') + inp('الاسم الأخير', 'last', ph='مثال: العتيبي')
             + inp('رقم الجوال', 'phone', 'tel', ph='05XXXXXXXX', ltr=True, maxlen=10, mode='numeric') + inp('البريد الإلكتروني', 'email', 'email', ph='name@example.com', ltr=True)
             + '<p class="sect">صفة مقدّم الطلب</p>'
             + chips('أتقدّم بالطلب بصفتي', 'as')
             + '<sc-if value="{{isOrg}}" hint-placeholder-val="{{ false }}">' + inp('اسم المنشأة', 'orgName', req=False, ph='اسم المنشأة', full=True) + chips('حجم المنشأة', 'size', req=False) + '</sc-if>'
             + '<p class="sect">الخدمة المطلوبة</p>'
             + chips('الخدمة المطلوبة', 'svc', multi=True, hint='يمكنك اختيار أكثر من خدمة، وتظهر لك أنواعها.')
             + sub_box('M', 'نوع الاستشارة الإدارية', 'm') + sub_box('L', 'نوع الخدمة القانونية', 'l') + sub_box('A', 'نوع الخدمة المالية والضريبية', 'a')
             + '<p class="sect">الجلسة</p>'
             + chips('طريقة الجلسة', 'method')
             + area('وصف مختصر لاحتياجك', 'note', 500, ph='اكتب باختصار ما تحتاج المساعدة فيه')
             + '</div>'
             '<sc-if value="{{showErrNote}}" hint-placeholder-val="{{ false }}"><p role="alert" style="margin: 22px 0 0; color: #E07B1F; font-weight: 600">يرجى استكمال الحقول المطلوبة المعلّمة أعلاه.</p></sc-if>' + APIERR +
             '<button type="button" class="pbtn btn btn-y" onClick="{{next}}" style="margin-top: 26px">{{nextLabel}}' + svg(ARROW, 18, sw=2.2) + '</button>'
             '</div></sc-if>')
    otp = ''.join(f'<input class="otp" aria-label="الرقم {i+1}" inputmode="numeric" pattern="[0-9]*" autocomplete="{"one-time-code" if i == 0 else "off"}"{" autofocus" if i == 0 else ""}>' for i in range(4))
    step2 = ('<sc-if value="{{isStep2}}" hint-placeholder-val="{{ false }}"><div class="up" style="max-width: 560px">'
             '<div class="pop" style="width: 72px; height: 72px; border-radius: 22px; background: rgba(255,200,0,.14); color: var(--acc); display: flex; align-items: center; justify-content: center; margin-bottom: 18px">' + svg('<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M10 18h4"/><path d="M9.5 9.5l1.8 1.8 3.2-3.3"/>', 34, 'currentColor', 1.9) + '</div>'
             '<h2 style="margin: 0 0 6px; font-size: 30px">تحقق من رقم جوالك</h2>'
             '<p style="margin: 0 0 6px; color: var(--fg3)">أرسلنا رمزًا من 4 أرقام على واتساب إلى <span class="ltr" style="unicode-bidi: isolate; font-weight: 600; color: var(--fg)">{{maskedPhone}}</span></p>'
             '<p style="margin: 0 0 26px; font-size: 14px; color: var(--fg3)">الرمز صالح لمدة 5 دقائق</p>'
             f'<div role="group" aria-label="رمز التحقق" style="display: flex; gap: 12px; direction: ltr; justify-content: flex-end; margin-bottom: 18px">{otp}</div>'
             '<p style="margin: 0 0 26px; color: var(--fg3); font-size: 15px">لم يصلك الرمز؟ إعادة الإرسال بعد <span class="ltr" style="font-weight: 600; color: var(--acc)">00:45</span> · <button type="button" onClick="{{back}}" style="font-family: inherit; font-size: 15px; background: none; border: 0; padding: 0; color: var(--fg); text-decoration: underline; cursor: pointer">تغيير الرقم</button></p>'
             + APIERR + '<button type="button" class="pbtn btn btn-y" onClick="{{verify}}" style="margin-top: 8px">تأكيد الرمز والمتابعة للدفع' + svg(ARROW, 18, sw=2.2) + '</button>'
             '</div></sc-if>')
    step3 = ('<sc-if value="{{isStep3}}" hint-placeholder-val="{{ false }}"><div class="up">'
             '<h2 style="margin: 0 0 6px; font-size: 30px">الدفع</h2><p style="margin: 0 0 24px; color: var(--fg3)">ادفع رسوم الجلسة الأولى لتأكيد طلبك. تصلك الفاتورة فورًا على واتساب والبريد الإلكتروني.</p>'
             '<div style="background: var(--bg3); border: 1px solid rgba(var(--ln),.14); border-radius: 22px; padding: 22px 24px; margin-bottom: 24px">'
             '<div style="display: flex; justify-content: space-between; gap: 12px; padding-bottom: 12px"><span style="color: var(--fg3)">الخدمة</span><b style="text-align: left">{{svcShown}}</b></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px; padding-bottom: 12px"><span style="color: var(--fg3)">طريقة الجلسة</span><b>{{methodShown}}</b></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px; padding-bottom: 12px"><span style="color: var(--fg3)">رسوم الجلسة الأولى</span><b>{{fee}} ر.س</b></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px; padding-bottom: 14px; border-bottom: 1px dashed rgba(var(--ln),.22)"><span style="color: var(--fg3)">ضريبة القيمة المضافة 15%</span><b>{{tax}} ر.س</b></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px; padding-top: 14px; font-size: 20px"><b>الإجمالي</b><b style="color: var(--acc)">{{total}} ر.س</b></div></div>'
             + '<sc-if value="{{notLive}}" hint-placeholder-val="{{ true }}">' + chips('طريقة الدفع', 'pay') + '</sc-if>'
             + '<p style="margin: 18px 0 22px; display: flex; align-items: center; gap: 8px; color: var(--fg3); font-size: 14px">' + svg('<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>', 16) + 'تتم عملية الدفع عبر بوابة دفع آمنة ومعتمدة، ولا نحتفظ ببيانات بطاقتك.</p>'
             + APIERR + '<div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 8px"><button type="button" class="sbtn" onClick="{{back}}" style="flex: 1 1 140px">رجوع</button><button type="button" class="pbtn btn btn-y" onClick="{{pay}}" style="flex: 2 1 260px; width: auto">ادفع {{total}} ر.س' + svg(ARROW, 18, sw=2.2) + '</button></div>'
             '</div></sc-if>')
    step4 = ('<sc-if value="{{isStep4}}" hint-placeholder-val="{{ false }}"><div style="text-align: center">'
             '<div class="pop" style="width: 88px; height: 88px; border-radius: 50%; background: #FFC800; display: flex; align-items: center; justify-content: center; margin: 0 auto 20px; box-shadow: var(--tglow2)">' + svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 42, '#2B4944', 2.6) + '</div>'
             '<h2 style="margin: 0 0 10px; font-size: 32px">تم الدفع واستلام طلبك</h2>'
             '<p style="margin: 0 0 4px; color: var(--fg2); font-size: 17px">رقم الطلب <span class="ltr" style="unicode-bidi: isolate; font-weight: 600; color: var(--acc)">{{ref}}</span></p>'
             '<p style="margin: 0 0 28px; color: var(--fg3); font-size: 16px">أرسلنا الفاتورة إلى بريدك الإلكتروني وواتساب، وسيتواصل معك أحد مستشارينا لتأكيد الموعد.</p>'
             '<div style="max-width: 480px; margin: 0 auto 28px; background: var(--soft); border-radius: 22px; padding: 18px; text-align: right">'
             '<div style="display: flex; align-items: center; gap: 8px; color: var(--wa); font-weight: 700; font-size: 14px; margin-bottom: 10px">' + svg(WAI, 18) + 'واتساب — أفكار الريادة</div>'
             '<p style="margin: 0; background: rgba(37,165,95,.16); border-radius: 18px 18px 4px 18px; padding: 14px 16px; line-height: 1.8; font-size: 15px">مرحبًا {{firstName}}، استلمنا طلبك رقم {{ref}} وتم دفع رسوم الجلسة الأولى بنجاح. سيتواصل معك أحد مستشارينا خلال [يوم عمل] لتأكيد الموعد. لمتابعة طلبك: [رابط تابع طلبك]</p>'
             '<p style="margin: 8px 0 0; display: inline-flex; align-items: center; gap: 8px; background: var(--bg3); border-radius: 12px; padding: 8px 12px; font-size: 13px">' + svg('<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/>', 16) + 'فاتورة-ARMC-[____].pdf</p></div>'
             '<div style="display: flex; flex-wrap: wrap; gap: 12px; justify-content: center">'
             '<a class="btn btn-y" href="Track.dc.html" style="min-height: 54px; box-sizing: border-box; display: inline-flex; align-items: center; padding: 0 30px; border-radius: 999px; background: #FFC800; color: #2B4944; text-decoration: none; font-weight: 700">تابع طلبك</a>'
             '<a class="btn" href="Main.dc.html" style="min-height: 54px; box-sizing: border-box; display: inline-flex; align-items: center; padding: 0 30px; border-radius: 999px; color: var(--fg); text-decoration: none; font-weight: 600; border: 1.5px solid rgba(var(--ln),.3)">العودة للرئيسية</a></div>'
             '</div></sc-if>')
    steps = ('<ol class="stepsbar" aria-label="خطوات الطلب" style="list-style: none; margin: 0 0 24px; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px">'
             '<sc-for list="{{steps}}" as="s" hint-placeholder-count="4"><li style="display: flex; align-items: center; gap: 12px; background: {{s.cardBg}}; border: 1px solid {{s.cardBorder}}; border-radius: 18px; padding: 14px 16px">'
             '<span style="width: 38px; height: 38px; flex: none; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-family: \'IBM Plex Sans\', sans-serif; background: {{s.bg}}; color: {{s.fg}}">{{s.num}}</span>'
             '<span style="display: flex; flex-direction: column"><span style="font-size: 12px; color: var(--fg3)">{{s.sub}}</span><span style="font-weight: 700">{{s.label}}</span></span></li></sc-for></ol>')
    aside = ('<aside class="side keepdark" aria-label="ملخص الطلب" style="flex: 1 1 300px">' + SIDE_RINGS +
             '<h2 style="margin: 0 0 22px; font-size: 20px; color: #FFC800; position: relative">ملخص طلبك</h2>'
             '<dl style="margin: 0; display: flex; flex-direction: column; gap: 16px; font-size: 15px; position: relative">'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>الاسم</dt><dd>{{nameShown}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>الصفة</dt><dd>{{asShown}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>الخدمة</dt><dd>{{svcShown}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>طريقة الجلسة</dt><dd>{{methodShown}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px; border-top: 1px solid rgba(255,255,255,0.18); padding-top: 16px"><dt>رسوم الجلسة الأولى</dt><dd style="color: #FFC800">{{fee}} ر.س</dd></div></dl>'
             '<div style="margin-top: 26px; display: flex; flex-direction: column; gap: 10px; font-size: 14px; color: #D3E0DC; position: relative">'
             + bullet('تدفع عند الطلب، وتصلك الفاتورة فورًا') + bullet('رمز تحقق يصلك على واتساب') + bullet('تحديثات طلبك تصلك على واتساب') + bullet('تابع طلبك في أي وقت من «تابع طلبك»')
             + '</div></aside>')
    body = small_hero('اطلب استشارة', 'اطلب استشارتك <span style="color: var(--acc); text-shadow: var(--tglow)">في دقائق.</span>',
                      'اختر الخدمة، وأكّد رقم جوالك برمز يصلك على واتساب، ثم ادفع — وتصلك فاتورتك على واتساب والبريد الإلكتروني.') + f'''
<section style="position: relative; padding: 0 24px 110px">
<div style="max-width: 1240px; margin: 0 auto">
{steps}
<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-start">
<div class="fcard" style="flex: 2 1 600px">{step1}{step2}{step3}{step4}</div>
{aside}
</div>
</div>
</section>'''
    js = JS_HELPERS + '''
    const SV = ''' + json.dumps(SV, ensure_ascii=False) + ''';
    const G = ''' + json.dumps(GUIDE, ensure_ascii=False) + ''';
    const SUBM = ''' + json.dumps([n for n, _ in m['services']] + [GUIDE], ensure_ascii=False) + ''';
    const SUBL = ''' + json.dumps([n for n, _ in l['services']] + [GUIDE], ensure_ascii=False) + ''';
    const SUBA = ''' + json.dumps([n for n, _ in a['services']] + [GUIDE], ensure_ascii=False) + ''';
    const errs = {};
    if (!st.first.trim()) errs.first = REQ;
    if (!st.last.trim()) errs.last = REQ;
    if (!PH.test(st.phone.trim())) errs.phone = st.phone.trim() ? 'أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx' : REQ;
    if (!EM.test(st.email.trim())) errs.email = st.email.trim() ? 'أدخل بريدًا إلكترونيًا صحيحًا' : REQ;
    if (!st.as) errs.as = 'اختر صفة مقدّم الطلب';
    if (!st.svc.length) errs.svc = 'اختر خدمة واحدة على الأقل';
    if (!st.method) errs.method = 'اختر طريقة الجلسة';
    bind(['first', 'last', 'phone', 'email', 'orgName', 'note', 'as', 'size', 'svc', 'method', 'pay'], errs, st.tried);
    if (st.payTried && !st.pay) { F.e_pay = 'اختر طريقة الدفع'; }
    const stepDefs = [['البيانات والخدمة', 'الخطوة 1'], ['التحقق', 'الخطوة 2'], ['الدفع', 'الخطوة 3'], ['التأكيد', 'الخطوة 4']];
    const steps = stepDefs.map((d, i) => { const n = i + 1, cur = n === st.step, done = n < st.step; return { num: done ? '✓' : String(n), label: d[0], sub: d[1], bg: cur ? '#FFC800' : (done ? '#2B4944' : 'rgba(var(--ln),0.1)'), fg: cur ? '#2B4944' : (done ? '#FFC800' : 'var(--fg3)'), cardBg: cur ? 'var(--card)' : 'transparent', cardBorder: cur ? '#FFC800' : 'rgba(var(--ln),0.14)' }; });
    const p = st.phone.trim();'''
    vals = '''...F, steps,
      L_as: one('as', ['فرد', 'منشأة']), isOrg: st.as === 'منشأة',
      L_size: one('size', ['1–10 موظفين', '11–50 موظفًا', 'أكثر من 50 موظفًا']),
      L_svc: many('svc', SV, G), showM: st.svc.includes(SV[0]), showL: st.svc.includes(SV[1]), showA: st.svc.includes(SV[2]),
      L_subM: many('subM', SUBM, G), L_subL: many('subL', SUBL, G), L_subA: many('subA', SUBA, G),
      L_method: one('method', ['اتصال هاتفي', 'اتصال مرئي', 'حضوري']),
      L_pay: one('pay', ['مدى', 'فيزا / ماستركارد', 'Apple Pay']),
      isStep1: st.step === 1, isStep2: st.step === 2, isStep3: st.step === 3, isStep4: st.step === 4,
      showErrNote: st.tried && Object.keys(errs).length > 0,
      nameShown: (st.first + ' ' + st.last).trim() || '—', firstName: st.first.trim() || '[الاسم]',
      asShown: st.as ? (st.as === 'منشأة' && st.orgName.trim() ? 'منشأة — ' + st.orgName.trim() : st.as) : '—',
      svcShown: st.svc.length ? st.svc.join('، ') : '—', methodShown: st.method || '—',
      maskedPhone: p.length >= 4 ? p.slice(0, 2) + '•• ••• •' + p.slice(-2) : '05•• ••• •••',
      notLive: !LIVE, apiErr: st.apiErr, fee: st.fee, tax: st.tax, total: st.total, ref: st.ref,
      nextLabel: st.busy ? 'جارٍ الإرسال…' : 'التالي: التحقق من رقم الجوال',
      next: () => { if (Object.keys(errs).length) { this.setState({ tried: true }); return; } if (!LIVE) { this.setState({ step: 2, tried: false }); return; } if (st.busy) return; this.setState({ busy: true, apiErr: '' }); api('/armc/otp/send', { phone: st.phone.trim(), purpose: 'booking' }).then((r) => this.setState(r.ok ? { step: 2, tried: false, busy: false } : { busy: false, apiErr: r.error })).catch(() => this.setState({ busy: false, apiErr: NETERR })); },
      back: () => this.setState({ step: Math.max(1, st.step - 1), apiErr: '' }),
      verify: () => { if (!LIVE) { this.setState({ step: 3 }); return; } if (st.busy) return; const code = otpCode(); if (!/^[0-9]{4}$/.test(code)) { this.setState({ apiErr: 'أدخل الرمز المكوّن من 4 أرقام.' }); return; } this.setState({ busy: true, apiErr: '' });
        api('/armc/booking/submit', { code, first: st.first, last: st.last, phone: st.phone, email: st.email, as: st.as, orgName: st.orgName, size: st.size, svc: st.svc, subM: st.subM, subL: st.subL, subA: st.subA, method: st.method, note: st.note })
          .then((r) => this.setState(r.ok ? { step: 3, busy: false, fee: r.fee, tax: r.tax, total: r.total, ref: r.ref, payUrl: r.pay_url } : { busy: false, apiErr: r.error })).catch(() => this.setState({ busy: false, apiErr: NETERR })); },
      pay: () => { if (LIVE) { if (st.payUrl) window.location.href = st.payUrl; return; } if (!st.pay) this.setState({ payTried: true }); else this.setState({ step: 4 }); },'''
    state = "step: 1, tried: false, payTried: false, busy: false, apiErr: '', fee: '[المبلغ]', tax: '[الضريبة]', total: '[الإجمالي]', ref: '#ARMC-[____]', payUrl: '', first: '', last: '', phone: '', email: '', as: '', orgName: '', size: '', svc: [], subM: [], subL: [], subA: [], method: '', note: '', pay: ''"
    mount = r"""if (!window.ARMC_API) return;
    if (window.ARMC_API.fee) this.setState({ fee: window.ARMC_API.fee, tax: window.ARMC_API.tax, total: window.ARMC_API.total });
    const q = new URLSearchParams(window.location.search); const ref = q.get('done');
    if (ref) fetch('/armc/booking/status', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: { ref } }) }).then((r) => r.json()).then((d) => { const r = d.result || {}; if (r.ok) this.setState({ step: 4, ref: r.ref, first: r.first || this.state.first }); });"""
    return page('أفكار الريادة — اطلب استشارة', 'Booking.dc.html', body, extra_css=FORM_CSS, state=state, pre=js, vals=vals, height=2400, mount=mount)

# ================================================================ CAREERS
def careers():
    common = (inp('الاسم الأول', 'first', ph='مثال: سارة') + inp('الاسم الأخير', 'last', ph='مثال: القحطاني')
              + inp('رقم الجوال', 'phone', 'tel', ph='05XXXXXXXX', ltr=True, maxlen=10, mode='numeric') + inp('البريد الإلكتروني', 'email', 'email', ph='name@example.com', ltr=True)
              + inp('مدينة الإقامة', 'city', ph='مثال: جدة'))
    edu = sel('المؤهل العلمي', 'qual', ['دبلوم', 'بكالوريوس', 'ماجستير', 'دكتوراه']) + inp('التخصص', 'major', ph='مثال: محاسبة')
    tail = (filebox('السيرة الذاتية', 'cv', '.pdf,application/pdf', 'ملف PDF حتى 5 ميجابايت')
            + inp('رابط LinkedIn', 'linkedin', 'url', req=False, ph='https://www.linkedin.com/in/...', ltr=True, full=True)
            + area('نبذة مختصرة عنك', 'bio', 500, ph='عرّفنا بنفسك وبخبراتك باختصار')
            + chips('هل سبق لك إجراء مقياس بيركمان (Birkman)؟', 'birk'))
    job = ('<sc-if value="{{isJob}}" hint-placeholder-val="{{ true }}"><div class="fgrid">'
           '<p class="sect">البيانات الشخصية</p>' + common + '<span class="fl" aria-hidden="true"></span>'
           '<p class="sect">المؤهل والخبرة</p>' + edu
           + sel('سنوات الخبرة', 'exp', ['أقل من سنة', '1–3', '4–7', 'أكثر من 7']) + sel('متى يمكنك البدء؟', 'start', ['فورًا', 'خلال شهر', 'أكثر من شهر'])
           + '<p class="sect">المرفقات والتعريف</p>' + tail + '</div></sc-if>')
    train = ('<sc-if value="{{isTrain}}" hint-placeholder-val="{{ false }}"><div class="fgrid">'
             '<p class="sect">البيانات الشخصية</p>' + common + '<span class="fl" aria-hidden="true"></span>'
             '<p class="sect">التعليم والتدريب</p>' + edu
             + inp('الجامعة أو الجهة التعليمية', 'uni', ph='مثال: جامعة الملك عبدالعزيز') + inp('فترة التدريب المطلوبة', 'period', ph='مثال: من يناير إلى مارس 2027')
             + chips('نوع التدريب', 'ttype')
             + '<p class="sect">المرفقات والتعريف</p>' + tail + '</div></sc-if>')
    form = ('<sc-if value="{{notSent}}" hint-placeholder-val="{{ true }}"><div>'
            '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; margin-bottom: 26px">'
            '<div><h2 style="margin: 0; font-size: 30px">{{formTitle}}</h2></div>'
            '<div class="tabs" role="tablist" aria-label="نوع الطلب"><button type="button" role="tab" class="tab" aria-selected="{{jobSel}}" onClick="{{toJob}}">التوظيف</button><button type="button" role="tab" class="tab" aria-selected="{{trainSel}}" onClick="{{toTrain}}">التدريب</button></div></div>'
            + job + train +
            '<sc-if value="{{showErrNote}}" hint-placeholder-val="{{ false }}"><p role="alert" style="margin: 22px 0 0; color: #E07B1F; font-weight: 600">يرجى استكمال الحقول المطلوبة المعلّمة أعلاه.</p></sc-if>' + APIERR +
            '<button type="button" class="pbtn btn btn-y" onClick="{{submit}}" style="margin-top: 26px">إرسال الطلب' + svg(ARROW, 18, sw=2.2) + '</button>'
            '</div></sc-if>')
    done = ('<sc-if value="{{sent}}" hint-placeholder-val="{{ false }}"><div style="text-align: center; padding: 30px 0">'
            '<div class="pop" style="width: 88px; height: 88px; border-radius: 50%; background: #FFC800; display: flex; align-items: center; justify-content: center; margin: 0 auto 20px">' + svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 42, '#2B4944', 2.6) + '</div>'
            '<h2 style="margin: 0 0 10px; font-size: 30px">تم استلام طلبك</h2>'
            '<p style="margin: 0 auto 26px; color: var(--fg3); font-size: 17px; max-width: 460px; line-height: 1.9">شكرًا لاهتمامك بالانضمام إلى أفكار الريادة. وصل طلب {{doneKind}} إلى فريقنا، وسنتواصل معك إن كان ملفك مناسبًا.</p>'
            '<a class="btn" href="Main.dc.html" style="min-height: 54px; box-sizing: border-box; display: inline-flex; align-items: center; padding: 0 30px; border-radius: 999px; color: var(--fg); text-decoration: none; font-weight: 600; border: 1.5px solid rgba(var(--ln),.3)">العودة للرئيسية</a>'
            '</div></sc-if>')
    aside = ('<aside class="side keepdark" style="flex: 1 1 300px">' + SIDE_RINGS +
             '<h2 style="margin: 0 0 18px; font-size: 20px; color: #FFC800; position: relative">مساران للانضمام</h2>'
             '<div style="position: relative; display: flex; flex-direction: column; gap: 18px; font-size: 15px; line-height: 1.8; color: #D3E0DC">'
             '<div><b style="color: #FFFFFF; font-size: 17px">التوظيف</b><br>للمختصين في الإدارة والقانون والمحاسبة والضريبة.</div>'
             '<div><b style="color: #FFFFFF; font-size: 17px">التدريب</b><br>تدريب تعاوني كمتطلب جامعي، أو تدريب بعد التخرج.</div>'
             '<div style="border-top: 1px solid rgba(255,255,255,.18); padding-top: 18px; display: flex; flex-direction: column; gap: 10px">' + bullet('يصل طلبك مباشرة إلى فريقنا') + bullet('جهّز سيرتك الذاتية بصيغة PDF') + '</div>'
             '</div></aside>')
    body = small_hero('انضم إلينا', 'ابنِ مسيرتك <span style="color: var(--acc); text-shadow: var(--tglow)">معنا.</span>',
                      'نرحّب بالكفاءات في الإدارة والقانون والمال، وبالطلاب والخريجين الباحثين عن تدريب عملي.') + f'''
<section style="position: relative; padding: 0 24px 110px">
<div style="max-width: 920px; margin: 0 auto">
<div class="fcard">{form}{done}</div>
</div>
</section>'''
    js = JS_HELPERS + '''
    const isJob = st.kind === 'job';
    const errs = {};
    ['first', 'last', 'city', 'major'].forEach((k) => { if (!st[k].trim()) errs[k] = REQ; });
    if (!PH.test(st.phone.trim())) errs.phone = st.phone.trim() ? 'أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx' : REQ;
    if (!EM.test(st.email.trim())) errs.email = st.email.trim() ? 'أدخل بريدًا إلكترونيًا صحيحًا' : REQ;
    if (!st.qual) errs.qual = REQ;
    if (isJob) { if (!st.exp) errs.exp = REQ; if (!st.start) errs.start = REQ; }
    else { if (!st.uni.trim()) errs.uni = REQ; if (!st.period.trim()) errs.period = REQ; if (!st.ttype) errs.ttype = 'اختر نوع التدريب'; }
    if (!st.cv) errs.cv = st.cvBad || 'أرفق سيرتك الذاتية';
    if (!st.birk) errs.birk = 'اختر إجابة';
    bind(['first', 'last', 'phone', 'email', 'city', 'qual', 'major', 'exp', 'start', 'uni', 'ttype', 'period', 'cv', 'linkedin', 'bio', 'birk'], errs, st.tried);
    if (st.cvBad) { F.e_cv = st.cvBad; F.b_cv = '#E07B1F'; }
    F.on_cv = fileOn('cv', /\\.pdf$/i, 'ارفع ملف PDF بحجم لا يتجاوز 5 ميجابايت');
    F.fn_cv = st.cv || 'اضغط لاختيار الملف';'''
    vals = '''...F, isJob, isTrain: !isJob, jobSel: isJob ? 'true' : 'false', trainSel: isJob ? 'false' : 'true',
      formTitle: isJob ? 'نموذج التوظيف' : 'نموذج التدريب', doneKind: isJob ? 'التوظيف' : 'التدريب',
      toJob: () => this.setState({ kind: 'job', tried: false }), toTrain: () => this.setState({ kind: 'train', tried: false }),
      L_ttype: one('ttype', ['تدريب تعاوني (متطلب جامعي)', 'تدريب بعد التخرج']), L_birk: one('birk', ['نعم', 'لا']),
      sent: st.sent, notSent: !st.sent, showErrNote: st.tried && Object.keys(errs).length > 0,
      apiErr: st.apiErr,
      submit: () => { if (Object.keys(errs).length) { this.setState({ tried: true }); return; } if (!LIVE) { this.setState({ sent: true }); return; } if (st.busy) return; this.setState({ busy: true, apiErr: '' });
        post('/armc/careers/submit', { kind: st.kind, first: st.first, last: st.last, phone: st.phone, email: st.email, city: st.city, qual: st.qual, major: st.major, exp: st.exp, start: st.start, uni: st.uni, ttype: st.ttype, period: st.period, linkedin: st.linkedin, bio: st.bio, birk: st.birk }, ['cv'])
          .then((r) => this.setState(r.ok ? { sent: true, busy: false } : { busy: false, apiErr: r.error })).catch(() => this.setState({ busy: false, apiErr: NETERR })); },'''
    state = "kind: 'job', tried: false, sent: false, busy: false, apiErr: '', first: '', last: '', phone: '', email: '', city: '', qual: '', major: '', exp: '', start: '', uni: '', ttype: '', period: '', cv: '', cvBad: '', linkedin: '', bio: '', birk: ''"
    return page('أفكار الريادة — انضم إلينا', 'Careers.dc.html', body, extra_css=FORM_CSS, state=state, pre=js, vals=vals, height=2500)

# ================================================================ CONTACT
def contact():
    form = ('<sc-if value="{{notSent}}" hint-placeholder-val="{{ true }}"><div>'
            '<h2 style="margin: 0 0 26px; font-size: 30px">أرسل لنا احتياجك</h2>'
            '<div class="fgrid">'
            + inp('الاسم الأول', 'first', ph='مثال: محمد') + inp('الاسم الأخير', 'last', ph='مثال: العتيبي')
            + inp('رقم الجوال', 'phone', 'tel', ph='05XXXXXXXX', ltr=True, maxlen=10, mode='numeric') + inp('البريد الإلكتروني', 'email', 'email', ph='name@example.com', ltr=True)
            + chips('نوع الرسالة', 'type')
            + area('نص الرسالة', 'msg', 1000, req=True, ph='اكتب رسالتك هنا')
            + filebox('مرفق', 'att', '.pdf,image/*', 'ملف PDF أو صورة حتى 5 ميجابايت', req=False)
            + '</div>'
            '<sc-if value="{{showErrNote}}" hint-placeholder-val="{{ false }}"><p role="alert" style="margin: 22px 0 0; color: #E07B1F; font-weight: 600">يرجى استكمال الحقول المطلوبة المعلّمة أعلاه.</p></sc-if>' + APIERR +
            '<button type="button" class="pbtn btn btn-y" onClick="{{submit}}" style="margin-top: 26px">إرسال' + svg(ARROW, 18, sw=2.2) + '</button>'
            '</div></sc-if>')
    done = ('<sc-if value="{{sent}}" hint-placeholder-val="{{ false }}"><div style="text-align: center; padding: 30px 0">'
            '<div class="pop" style="width: 88px; height: 88px; border-radius: 50%; background: #FFC800; display: flex; align-items: center; justify-content: center; margin: 0 auto 20px">' + svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 42, '#2B4944', 2.6) + '</div>'
            '<h2 style="margin: 0 0 10px; font-size: 30px">وصلتنا رسالتك</h2>'
            '<p style="margin: 0 auto 26px; color: var(--fg3); font-size: 17px; max-width: 440px; line-height: 1.9">شكرًا لتواصلك معنا. سيرد عليك فريقنا في أقرب وقت على رقم جوالك أو بريدك الإلكتروني.</p>'
            '<button type="button" class="sbtn" onClick="{{reset}}">إرسال رسالة أخرى</button></div></sc-if>')
    info = [('الهاتف', '<a href="tel:+966126557000" dir="ltr" style="color: inherit; text-decoration: none; unicode-bidi: isolate"><bdo dir="ltr">+966 12 655 7000</bdo></a>', '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M10 18h4"/>'),
            ('البريد الإلكتروني', '<a href="mailto:info@armc.com.sa" dir="ltr" style="color: inherit; text-decoration: none; unicode-bidi: isolate">info@armc.com.sa</a>', '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
            ('العنوان', '7039 طريق الملك عبدالعزيز، حي البساتين<br>الوحدة رقم 1 – الدور الثاني، جدة', '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
            ('ساعات العمل', '9 صباحًا – 3 مساءً', '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')]
    items = ''.join(f'<div style="display: flex; align-items: center; gap: 14px; position: relative"><span style="width: 46px; height: 46px; flex: none; border-radius: 14px; background: rgba(255,200,0,.14); color: #FFC800; display: inline-flex; align-items: center; justify-content: center">{svg(p, 22)}</span><span style="display: flex; flex-direction: column"><span style="font-size: 13px; color: #B9CCC7">{t}</span><b style="font-size: 16px">{v}</b></span></div>' for t, v, p in info)
    aside = ('<aside class="side keepdark" style="flex: 1 1 300px; display: flex; flex-direction: column; gap: 22px">' + SIDE_RINGS +
             '<h2 style="margin: 0; font-size: 20px; color: #FFC800; position: relative">بيانات التواصل</h2>' + items +
             '<div style="position: relative; display: flex; flex-wrap: wrap; gap: 8px">' + social_links('#FFFFFF', 'rgba(255,255,255,0.3)') + '</div>'
             '<a class="btn" href="https://wa.me/__ARMC_WA__" target="_blank" rel="noopener" style="position: relative; display: inline-flex; align-items: center; justify-content: center; gap: 10px; background: #25A55F; color: #FFFFFF; text-decoration: none; font-weight: 700; padding: 15px; border-radius: 999px">' + svg(WAI, 20) + 'راسلنا على واتساب</a>'
             '<a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query=7039+King+Abdulaziz+Road+Al+Basatin+Jeddah+Saudi+Arabia" target="_blank" rel="noopener" style="position: relative; display: flex; align-items: center; justify-content: center; gap: 10px; min-height: 52px; border-radius: 999px; border: 1px solid rgba(255,255,255,.3); color: #FFFFFF; text-decoration: none; font-weight: 600">' + svg('<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>', 18) + 'عرض الموقع على الخريطة</a>'
             '</aside>')
    body = small_hero('تواصل معنا', 'نسعد <span style="color: var(--acc); text-shadow: var(--tglow)">بالحديث معك.</span>',
                      'لديك استفسار أو ملاحظة؟ اكتب لنا، وسيرد عليك فريقنا في أقرب وقت. ولطلب استشارة، استخدم <a href="Booking.dc.html" style="font-weight: 700">نموذج طلب الاستشارة</a>.') + f'''
<section style="position: relative; padding: 0 24px 110px">
<div style="max-width: 920px; margin: 0 auto">
<div class="fcard">{form}{done}</div>
</div>
</section>'''
    js = JS_HELPERS + '''
    const errs = {};
    if (!st.first.trim()) errs.first = REQ;
    if (!st.last.trim()) errs.last = REQ;
    if (!PH.test(st.phone.trim())) errs.phone = st.phone.trim() ? 'أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx' : REQ;
    if (!EM.test(st.email.trim())) errs.email = st.email.trim() ? 'أدخل بريدًا إلكترونيًا صحيحًا' : REQ;
    if (!st.type) errs.type = 'اختر نوع الرسالة';
    if (!st.msg.trim()) errs.msg = REQ;
    if (st.attBad) errs.att = st.attBad;
    bind(['first', 'last', 'phone', 'email', 'type', 'msg', 'att'], errs, st.tried);
    if (st.attBad) { F.e_att = st.attBad; F.b_att = '#E07B1F'; }
    F.on_att = fileOn('att', /\\.(pdf|png|jpe?g|webp|heic)$/i, 'ارفع ملف PDF أو صورة بحجم لا يتجاوز 5 ميجابايت');
    F.fn_att = st.att || 'اضغط لإرفاق ملف';'''
    vals = '''...F, L_type: one('type', ['استفسار', 'شكوى', 'أخرى']),
      sent: st.sent, notSent: !st.sent, showErrNote: st.tried && Object.keys(errs).length > 0,
      apiErr: st.apiErr,
      submit: () => { if (Object.keys(errs).length) { this.setState({ tried: true }); return; } if (!LIVE) { this.setState({ sent: true }); return; } if (st.busy) return; this.setState({ busy: true, apiErr: '' });
        post('/armc/contact/submit', { first: st.first, last: st.last, phone: st.phone, email: st.email, type: st.type, msg: st.msg }, ['att'])
          .then((r) => this.setState(r.ok ? { sent: true, busy: false } : { busy: false, apiErr: r.error })).catch(() => this.setState({ busy: false, apiErr: NETERR })); },
      reset: () => this.setState({ sent: false, tried: false, msg: '', att: '', attBad: '', type: '' }),'''
    state = "tried: false, sent: false, busy: false, apiErr: '', first: '', last: '', phone: '', email: '', type: '', msg: '', att: '', attBad: ''"
    return page('أفكار الريادة — تواصل معنا', 'Contact.dc.html', body, extra_css=FORM_CSS, state=state, pre=js, vals=vals, height=1900)
