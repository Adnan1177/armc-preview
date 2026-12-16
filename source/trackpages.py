"""Track page (login by phone + SMS code, two-part order timeline, deliverables, exceptions, demo switcher)
and the Workflow reference page, both in the approved theme."""
import json
from api_js import API_JS
from gensite import *  # noqa
from formpages import FORM_CSS, H, inp, err, small_hero, bullet, SIDE_RINGS
from workflow_data import P1, P2, EXC, DEV_NOTES

TRACK_CSS = FORM_CSS + r'''
.tl{list-style:none;margin:0;padding:0}
.tl li{display:flex;gap:16px;position:relative;padding-bottom:24px}
.tl li:last-child{padding-bottom:0}
.tl .ln{position:absolute;right:19px;top:44px;bottom:2px;width:2px;border-radius:2px}
.tl .dt{width:40px;height:40px;flex:none;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-family:'IBM Plex Sans',sans-serif;font-weight:700;font-size:15px;position:relative;z-index:1;transition:all .3s}
.badge{display:inline-flex;align-items:center;font-size:12px;font-weight:700;border-radius:999px;padding:3px 10px}
.wab{background:rgba(37,165,95,.12);border:1px solid rgba(37,165,95,.4);border-radius:18px;padding:16px 18px}
.demo{border:1.5px dashed rgba(255,200,0,.55);border-radius:24px;padding:18px 20px;background:rgba(255,200,0,.04)}
.demo .opt{padding:8px 14px;font-size:13px}
.demo .opt::before{width:14px;height:14px}
.prog{height:10px;border-radius:999px;background:rgba(var(--ln),.12);overflow:hidden}
.prog span{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#FFC800,#D96C00)}
.dl{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 0;border-top:1px solid rgba(var(--ln),.12)}
.abtn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 26px;border-radius:999px;font-family:inherit;font-weight:700;font-size:16px;border:0;cursor:pointer;text-decoration:none;background:#FFC800;color:#2B4944}
.abtn.o{background:transparent;color:var(--fg);border:1.5px solid rgba(var(--ln),.3);font-weight:600}
.abtn.g{background:#25A55F;color:#FFFFFF}
'''

DOC = '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/>'
CAL = '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'
VIDEO = '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/>'
PIN = '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'
CALL = '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'
ALERT = '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/>'


def tl(listname):
    return ('<ol class="tl"><sc-for list="' + H(listname) + '" as="s" hint-placeholder-count="5"><li>'
            '<span class="ln" aria-hidden="true" style="background: ' + H('s.line') + '"></span>'
            '<span class="dt ' + H('s.cls') + '" style="background: ' + H('s.bg') + '; color: ' + H('s.fg') + '; border: 1.5px solid ' + H('s.bd') + '">' + H('s.num') + '</span>'
            '<div style="padding-top: 7px; min-width: 0"><div style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px"><b style="font-size: 17px; color: ' + H('s.tc') + '">' + H('s.title') + '</b>'
            '<span class="badge" style="background: ' + H('s.bbg') + '; color: ' + H('s.bfg') + '">' + H('s.badge') + '</span></div>'
            '<p style="margin: 4px 0 0; font-size: 14px; line-height: 1.8; color: var(--fg3)">' + H('s.means') + '</p></div>'
            '</li></sc-for></ol>')


def demo_chips(k, label):
    return ('<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px"><span style="font-size: 13px; font-weight: 700; color: var(--acc); min-width: 92px">' + label + '</span>'
            '<sc-for list="' + H('D_' + k) + '" as="o" hint-placeholder-count="5"><button type="button" class="opt" aria-pressed="' + H('o.pressed') + '" onClick="' + H('o.pick') + '">' + H('o.label') + '</button></sc-for></div>')


def track():
    otp = ''.join(f'<input class="otp" aria-label="الرقم {i+1}" inputmode="numeric" pattern="[0-9]*" autocomplete="{"one-time-code" if i == 0 else "off"}"{" autofocus" if i == 0 else ""}>' for i in range(4))
    login = ('<sc-if value="{{isLogin}}" hint-placeholder-val="{{ true }}"><div class="fcard up" style="max-width: 560px; margin: 0 auto">'
             '<div style="width: 64px; height: 64px; border-radius: 20px; background: rgba(255,200,0,.14); color: var(--acc); display: flex; align-items: center; justify-content: center; margin-bottom: 18px">' + svg('<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M10 18h4"/>', 30, 'currentColor', 1.9) + '</div>'
             '<h2 style="margin: 0 0 6px; font-size: 30px">الدخول برقم الجوال</h2><p style="margin: 0 0 24px; color: var(--fg3); line-height: 1.8">أدخل رقم الجوال الذي سجّلت به طلبك، وسنرسل لك رمز تحقق على واتساب.</p>'
             '<div class="fgrid" style="grid-template-columns: 1fr">' + inp('رقم الجوال', 'phone', 'tel', ph='05XXXXXXXX', ltr=True, maxlen=10, mode='numeric') + '</div>'
             '<sc-if value="{{apiErr}}" hint-placeholder-val="{{ false }}"><p role="alert" style="margin: 16px 0 0; color: #E07B1F; font-weight: 600">{{apiErr}}</p></sc-if>''<button type="button" class="pbtn btn btn-y" onClick="{{sendCode}}" style="margin-top: 22px">أرسل رمز التحقق' + svg(ARROW, 18, sw=2.2) + '</button>'
             '<p style="margin: 18px 0 0; font-size: 14px; color: var(--fg3)">ليس لديك طلب؟ <a href="Booking.dc.html" style="font-weight: 700">اطلب استشارة</a></p>'
             '</div></sc-if>')
    code = ('<sc-if value="{{isOtp}}" hint-placeholder-val="{{ false }}"><div class="fcard up" style="max-width: 560px; margin: 0 auto">'
            '<h2 style="margin: 0 0 6px; font-size: 30px">أدخل رمز التحقق</h2>'
            '<p style="margin: 0 0 24px; color: var(--fg3)">أرسلنا رمزًا من 4 أرقام على واتساب إلى <span class="ltr" style="unicode-bidi: isolate; font-weight: 600; color: var(--fg)">{{maskedPhone}}</span> — صالح لمدة 5 دقائق.</p>'
            f'<div role="group" aria-label="رمز التحقق" style="display: flex; gap: 12px; direction: ltr; justify-content: flex-end; margin-bottom: 22px">{otp}</div>'
            '<sc-if value="{{apiErr}}" hint-placeholder-val="{{ false }}"><p role="alert" style="margin: 16px 0 0; color: #E07B1F; font-weight: 600">{{apiErr}}</p></sc-if>''<button type="button" class="pbtn btn btn-y" onClick="{{verify}}" style="margin-top: 8px">تحقق ودخول' + svg(ARROW, 18, sw=2.2) + '</button>'
            '<p style="margin: 18px 0 0; color: var(--fg3); font-size: 15px">لم يصلك الرمز؟ إعادة الإرسال بعد <span class="ltr" style="font-weight: 600; color: var(--acc)">00:45</span> · <button type="button" onClick="{{changeNumber}}" style="font-family: inherit; font-size: 15px; background: none; border: 0; padding: 0; color: var(--fg); text-decoration: underline; cursor: pointer">تغيير الرقم</button></p>'
            '</div></sc-if>')

    demo = ('<div class="demo" role="region" aria-label="معاينة الحالات" style="margin-bottom: 22px; display: flex; flex-direction: column; gap: 12px">'
            '<p style="margin: 0; display: flex; align-items: center; gap: 8px; font-size: 13px; color: var(--fg3)">' + svg('<circle cx="12" cy="12" r="3"/><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/>', 16) + '<b style="color: var(--acc)">معاينة الحالات — للعرض فقط ولا تظهر للعميل.</b> اختر مرحلة لترى شكل الصفحة والرسالة فيها.</p>'
            + demo_chips('p1', 'الاستشارة الأولى') + demo_chips('p2', 'تنفيذ الخدمة') + demo_chips('exc', 'حالة استثنائية') + demo_chips('method', 'طريقة الجلسة') +
            '</div>')

    exc = ('<sc-if value="{{excOn}}" hint-placeholder-val="{{ false }}"><div role="alert" class="drop" style="display: flex; gap: 14px; align-items: flex-start; border-radius: 22px; padding: 18px 20px; margin-bottom: 18px; background: {{excBg}}; border: 1px solid {{excBd}}">'
           '<span style="width: 42px; height: 42px; flex: none; border-radius: 13px; display: inline-flex; align-items: center; justify-content: center; background: {{excBd}}; color: #FFFFFF">' + svg(ALERT, 20, 'currentColor', 2) + '</span>'
           '<div style="flex: 1; min-width: 0"><b style="font-size: 18px">{{excTitle}}</b><p style="margin: 4px 0 0; color: var(--fg2); line-height: 1.8">{{excMeans}}</p>'
           '<sc-if value="{{excUnpaid}}" hint-placeholder-val="{{ false }}"><a class="abtn btn btn-y" href="#" style="margin-top: 12px; min-height: 46px">إتمام الدفع</a></sc-if>'
           '<sc-if value="{{excInfo}}" hint-placeholder-val="{{ false }}"><a class="abtn g btn" href="#" style="margin-top: 12px; min-height: 46px">' + svg(WAI, 18) + 'إرسال عبر واتساب</a></sc-if>'
           '</div></div></sc-if>')

    actions = ('<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 20px">'
               '<sc-if value="{{aVideo}}" hint-placeholder-val="{{ false }}"><a class="abtn btn btn-y" href="{{meetUrl}}" target="_blank" rel="noopener">' + svg(VIDEO, 18) + 'الانضمام للجلسة</a></sc-if>'
               '<sc-if value="{{aOffice}}" hint-placeholder-val="{{ false }}"><a class="abtn btn btn-y" href="https://www.google.com/maps/search/?api=1&amp;query=7039+King+Abdulaziz+Road+Al+Basatin+Jeddah+Saudi+Arabia" target="_blank" rel="noopener">' + svg(PIN, 18) + 'موقع المكتب على الخريطة</a></sc-if>'
               '<sc-if value="{{aPhone}}" hint-placeholder-val="{{ false }}"><span class="abtn o" style="cursor: default">' + svg(CALL, 18) + 'سيتصل بك المستشار على رقمك المسجل</span></sc-if>'
               '<sc-if value="{{aOffer}}" hint-placeholder-val="{{ false }}"><a class="abtn btn btn-y" href="#">مراجعة العرض والموافقة عليه' + svg(ARROW, 18) + '</a><a class="abtn o" href="#">' + svg(DOC, 18) + 'تحميل خطة العمل</a></sc-if>'
               '<sc-if value="{{aPay}}" hint-placeholder-val="{{ false }}"><a class="abtn btn btn-y" href="{{payUrl}}">{{payLabel}}' + svg(ARROW, 18) + '</a></sc-if>'
               '<sc-if value="{{aFeedback}}" hint-placeholder-val="{{ false }}"><a class="abtn btn btn-y" href="#">إرسال ملاحظاتك' + svg(ARROW, 18) + '</a></sc-if>'
               '<sc-if value="{{aRate}}" hint-placeholder-val="{{ false }}"><button type="button" class="abtn btn btn-y" onClick="{{openRate}}" style="border: 0; cursor: pointer; font-family: inherit">قيّم تجربتك' + svg(ARROW, 18) + '</button></sc-if>'
               '</div>')

    deliv = ('<sc-if value="{{showDeliv}}" hint-placeholder-val="{{ false }}"><div class="drop" style="margin-top: 22px; background: var(--bg3); border: 1px solid rgba(var(--ln),.14); border-radius: 22px; padding: 20px 22px">'
             '<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 10px"><b style="font-size: 17px">مخرجات الخدمة</b><span style="font-family: \'IBM Plex Sans\', sans-serif; font-weight: 600; color: var(--acc)">{{progTxt}}</span></div>'
             '<div class="prog" style="margin-bottom: 8px"><span style="width: {{progPct}}%"></span></div>'
             '<sc-for list="{{deliv}}" as="d" hint-placeholder-count="4"><div class="dl"><span style="display: flex; align-items: center; gap: 10px; font-size: 15px"><i style="width: 9px; height: 9px; border-radius: 50%; background: {{d.dot}}; flex: none"></i>{{d.name}}</span>'
             '<span class="badge" style="background: {{d.bbg}}; color: {{d.bfg}}">{{d.status}}</span></div></sc-for>'
             '<p style="margin: 10px 0 0; font-size: 13px; color: var(--fg3)">أسماء المخرجات مثال توضيحي — تأتي من مهام المشروع في أودو.</p></div></sc-if>')

    status = ('<div class="fcard" style="padding: 32px 30px; opacity: {{cardOp}}">'
              + exc +
              '<p style="margin: 0 0 8px; font-size: 14px; color: var(--acc); font-weight: 600">{{partLabel}} · الحالة الآن</p>'
              '<h2 style="margin: 0; font-size: 32px; line-height: 1.35">{{cur.title}}</h2>'
              '<p style="margin: 10px 0 0; color: var(--fg2); font-size: 17px; line-height: 1.9">{{cur.means}}</p>'
              + actions + deliv +
              '<div class="wab" style="margin-top: 22px"><p style="margin: 0 0 8px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: var(--wa); font-weight: 700">' + svg(WAI, 16) + 'آخر رسالة وصلتك على واتساب</p>'
              '<p style="margin: 0; line-height: 1.9; font-size: 16px">{{waMsg}}</p>'
              '<sc-if value="{{reminder}}" hint-placeholder-val="{{ false }}"><p style="margin: 10px 0 0; padding-top: 10px; border-top: 1px dashed rgba(37,165,95,.4); font-size: 14px; color: var(--fg3)"><b style="color: var(--wa)">{{reminderLabel}}</b> {{reminder}}</p></sc-if>'
              '</div></div>')

    timelines = ('<div class="fcard" style="padding: 30px">'
                 '<h3 style="margin: 0 0 20px; font-size: 20px; display: flex; align-items: center; gap: 10px"><span class="badge" style="background: #FFC800; color: #2B4944">الجزء الأول</span>الاستشارة الأولى</h3>'
                 + tl('tl1') +
                 '<div style="height: 1px; background: rgba(var(--ln),.12); margin: 28px 0"></div>'
                 '<h3 style="margin: 0 0 20px; font-size: 20px; display: flex; align-items: center; gap: 10px"><span class="badge" style="background: {{p2bg}}; color: {{p2fg}}">الجزء الثاني</span>تنفيذ الخدمة</h3>'
                 '<sc-if value="{{part2}}" hint-placeholder-val="{{ false }}">' + tl('tl2') + '</sc-if>'
                 '<sc-if value="{{notPart2}}" hint-placeholder-val="{{ true }}"><p style="margin: 0; display: flex; align-items: center; gap: 10px; color: var(--fg3); font-size: 15px; border: 1px dashed rgba(var(--ln),.25); border-radius: 18px; padding: 16px 18px">' + svg('<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>', 18) + 'يظهر هذا الجزء بعد موافقتك على العرض.</p></sc-if>'
                 '</div>')

    aside = ('<aside class="side keepdark" style="flex: 1 1 300px; display: flex; flex-direction: column; gap: 18px">' + SIDE_RINGS +
             '<h2 style="margin: 0; font-size: 20px; color: #FFC800; position: relative">تفاصيل الطلب</h2>'
             '<dl style="margin: 0; display: flex; flex-direction: column; gap: 14px; font-size: 15px; position: relative">'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>رقم الطلب</dt><dd class="ltr">{{oRef}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>الخدمة</dt><dd>{{oSvc}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>طريقة الجلسة</dt><dd>{{method}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>المستشار</dt><dd>{{oAdvisor}}</dd></div>'
             '<div style="display: flex; justify-content: space-between; gap: 12px"><dt>تاريخ الطلب</dt><dd>{{oDate}}</dd></div></dl>'
             '<div style="position: relative; border-top: 1px solid rgba(255,255,255,.18); padding-top: 18px; display: flex; flex-direction: column; gap: 10px">'
             '<b style="color: #FFC800; font-size: 15px">المستندات</b>'
             '<a href="{{invUrl}}" target="_blank" rel="noopener" style="display: flex; align-items: center; gap: 10px; color: #FFFFFF; text-decoration: none; background: rgba(255,255,255,.06); border-radius: 14px; padding: 12px 14px; font-size: 14px">' + svg(DOC, 18) + 'فاتورة الجلسة الأولى</a>'
             '<sc-if value="{{hasOffer}}" hint-placeholder-val="{{ false }}"><a href="#" style="display: flex; align-items: center; gap: 10px; color: #FFFFFF; text-decoration: none; background: rgba(255,255,255,.06); border-radius: 14px; padding: 12px 14px; font-size: 14px">' + svg(DOC, 18) + 'خطة العمل والعرض المكتوب</a></sc-if>'
             '<sc-if value="{{part2}}" hint-placeholder-val="{{ false }}"><a href="#" style="display: flex; align-items: center; gap: 10px; color: #FFFFFF; text-decoration: none; background: rgba(255,255,255,.06); border-radius: 14px; padding: 12px 14px; font-size: 14px">' + svg(DOC, 18) + 'فواتير الدفعات</a></sc-if>'
             '</div>'
             '<a class="btn" href="https://wa.me/__ARMC_WA__" target="_blank" rel="noopener" style="position: relative; display: inline-flex; align-items: center; justify-content: center; gap: 10px; background: #25A55F; color: #FFFFFF; text-decoration: none; font-weight: 700; padding: 14px; border-radius: 999px">' + svg(WAI, 20) + 'تواصل مع فريقك</a>'
             '</aside>')

    rate = ('<sc-if value="{{rateOpen}}" hint-placeholder-val="{{ false }}"><div class="fcard drop" style="padding: 26px">'
            '<sc-if value="{{rateNotSent}}" hint-placeholder-val="{{ true }}"><h3 style="margin: 0 0 6px; font-size: 22px">قيّم تجربتك معنا</h3><p style="margin: 0 0 16px; color: var(--fg3)">يظهر تقييمك في الموقع بعد مراجعته واعتماده.</p>'
            '<div role="group" aria-label="التقييم" style="display: flex; gap: 8px; direction: ltr; justify-content: flex-end; margin-bottom: 14px"><sc-for list="{{starBtns}}" as="s" hint-placeholder-count="5"><button type="button" onClick="{{s.pick}}" aria-label="{{s.label}}" aria-pressed="{{s.pressed}}" style="width: 46px; height: 46px; border-radius: 14px; border: 1px solid rgba(var(--ln),.22); background: {{s.bg}}; color: {{s.fg}}; font-size: 22px; cursor: pointer">★</button></sc-for></div>'
            '<textarea class="in" rows="4" maxlength="600" placeholder="اكتب رأيك في تجربتك" onChange="{{onRateText}}" style="width: 100%; box-sizing: border-box; padding: 14px; resize: vertical">{{rateText}}</textarea>'
            '<sc-if value="{{rateErr}}" hint-placeholder-val="{{ false }}"><p role="alert" style="margin: 10px 0 0; color: #E07B1F; font-weight: 600">{{rateErr}}</p></sc-if>'
            '<button type="button" class="pbtn btn btn-y" onClick="{{sendRate}}" style="margin-top: 16px">إرسال التقييم</button></sc-if>'
            '<sc-if value="{{rateSent}}" hint-placeholder-val="{{ false }}"><h3 style="margin: 0 0 6px; font-size: 22px">شكرًا لتقييمك</h3><p style="margin: 0; color: var(--fg3)">وصل تقييمك، وسيظهر بعد مراجعته.</p></sc-if>'
            '</div></sc-if>')
    dash = ('<sc-if value="{{isDash}}" hint-placeholder-val="{{ false }}"><div class="up">'
            '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 14px; margin-bottom: 20px">'
            '<div><h2 style="margin: 0; font-size: 34px">مرحبًا {{oName}}</h2><p style="margin: 6px 0 0; color: var(--fg3)">طلبك رقم <span class="ltr" style="unicode-bidi: isolate; font-weight: 600; color: var(--fg)">{{oRef}}</span></p></div>'
            '<button type="button" class="sbtn" onClick="{{logout}}" style="min-height: 46px">تسجيل الخروج</button></div>'
            + '<sc-if value="{{notLive}}" hint-placeholder-val="{{ true }}">' + demo + '</sc-if>' +
            '<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">'
            '<div style="flex: 2 1 600px; min-width: 0; display: flex; flex-direction: column; gap: 22px">' + status + rate + timelines + '</div>'
            + aside + '</div></div></sc-if>')

    body = small_hero('تابع طلبك', 'طلبك <span style="color: var(--acc); text-shadow: var(--tglow)">خطوة بخطوة.</span>',
                      'ادخل برقم جوالك ورمز تحقق، وتابع مرحلة طلبك والرسائل والمستندات في مكان واحد.') + f'''
<section style="position: relative; padding: 0 24px 110px">
<div style="max-width: 1240px; margin: 0 auto">{login}{code}{dash}</div>
</section>'''

    js = '''const st = this.state;
    ''' + API_JS + '''
    const P1 = ''' + json.dumps(P1, ensure_ascii=False) + ''';
    const P2 = ''' + json.dumps(P2, ensure_ascii=False) + ''';
    const EXC = ''' + json.dumps(EXC, ensure_ascii=False) + ''';
    const PH = /^05\\d{8}$/;
    const pErr = st.tried && !PH.test(st.phone.trim()) ? (st.phone.trim() ? 'أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx' : 'هذا الحقل مطلوب') : '';
    const k = st.stage, part2 = k >= 5, cur = part2 ? P2[k - 5] : P1[k];
    const ex = EXC.find((e) => e.key === st.exc);
    const mk = (list, base) => list.map((s, i) => {
      const idx = base + i, done = idx < k, on = idx === k, cancelled = st.exc === 'cancel';
      return { num: done ? '✓' : String(i + 1), title: s.title, means: s.means, cls: on && !cancelled ? 'node-on' : '',
        bg: on ? '#FFC800' : (done ? 'rgba(255,200,0,0.16)' : 'transparent'), fg: on ? '#2B4944' : (done ? 'var(--acc)' : 'var(--fg3)'),
        bd: on || done ? '#FFC800' : 'rgba(var(--ln),0.25)', tc: on || done ? 'var(--fg)' : 'var(--fg3)',
        line: i === list.length - 1 ? 'transparent' : (done ? '#FFC800' : 'rgba(var(--ln),0.18)'),
        badge: on ? (cancelled ? 'ملغى' : 'الحالية') : (done ? 'تمت' : (s.optional ? 'عند الدفعات' : '')),
        bbg: on ? (cancelled ? 'rgba(217,80,60,0.18)' : '#FFC800') : (done ? 'rgba(255,200,0,0.14)' : (s.optional ? 'rgba(var(--ln),0.08)' : 'transparent')),
        bfg: on ? (cancelled ? '#E0705C' : '#2B4944') : (done ? 'var(--acc)' : 'var(--fg3)') };
    });
    const V = P1[2].variants.find((v) => v[0] === st.method);
    let waMsg = k === 2 ? V[1] : cur.msg, reminder = '', reminderLabel = '';
    if (k === 2) { reminder = P1[2].reminder; reminderLabel = 'تذكير قبل الموعد بيوم:'; }
    if (k === 6) { reminder = P2[1].reminder; reminderLabel = 'عند اكتمال كل مخرج:'; }
    if (ex) { waMsg = ex.msg; reminder = ''; }
    const D = st.deliv || [['تحليل الوضع الحالي', 'مكتمل'], ['الهيكل التنظيمي', 'جارٍ'], ['دليل السياسات والإجراءات', 'لم يبدأ'], ['مؤشرات الأداء', 'لم يبدأ']];
    const deliv = D.map((d) => ({ name: d[0], status: d[1], dot: d[1] === 'مكتمل' ? '#25A55F' : (d[1] === 'جارٍ' ? '#FFC800' : 'rgba(var(--ln),0.3)'),
      bbg: d[1] === 'مكتمل' ? 'rgba(37,165,95,0.16)' : (d[1] === 'جارٍ' ? 'rgba(255,200,0,0.16)' : 'rgba(var(--ln),0.08)'),
      bfg: d[1] === 'مكتمل' ? 'var(--wa)' : (d[1] === 'جارٍ' ? 'var(--acc)' : 'var(--fg3)') }));
    const nDone = D.filter((d) => d[1] === 'مكتمل').length + D.filter((d) => d[1] === 'جارٍ').length * 0.5;
    const pct = D.length ? Math.round(nDone / D.length * 100) : 0;
    const O = st.order || {};
    const loadOrder = (r) => { const o = (r.orders || [])[0]; if (!o) { this.setState({ screen: 'login', busy: false, apiErr: 'لا يوجد طلب مسجّل بهذا الرقم.' }); return; } this.setState({ screen: 'dash', busy: false, apiErr: '', order: o, stage: o.stage, exc: o.exc || '', method: o.method || 'اتصال هاتفي', deliv: o.deliv && o.deliv.length ? o.deliv : null }); };
    const exStyle = { unpaid: ['rgba(255,200,0,0.1)', '#D96C00'], info: ['rgba(255,200,0,0.1)', '#B98A00'], resched: ['rgba(60,140,200,0.12)', '#3C8CC8'], cancel: ['rgba(217,80,60,0.12)', '#D9503C'] };
    const chip = (key, val, label) => ({ label, pressed: st[key] === val ? 'true' : 'false', pick: () => this.setState({ [key]: val }) });
    const p = st.phone.trim();
    const noAct = !!ex;'''
    vals = '''isLogin: st.screen === 'login', isOtp: st.screen === 'otp', isDash: st.screen === 'dash',
      v_phone: st.phone, on_phone: (e) => this.setState({ phone: toEn(e.target.value).trim() }), e_phone: pErr, b_phone: pErr ? '#E07B1F' : 'rgba(var(--ln),0.22)',
      maskedPhone: p.length >= 4 ? p.slice(0, 2) + '•• ••• •' + p.slice(-2) : '05•• ••• •••',
      notLive: !LIVE, apiErr: st.apiErr,
      oRef: O.ref || '#ARMC-[____]', oName: O.name || '[الاسم]', oSvc: O.svc || '[الخدمة المطلوبة]', oAdvisor: O.advisor || '[اسم المستشار]', oDate: O.date || '[التاريخ]',
      invUrl: O.invoice_url || '#', payUrl: O.pay_url || '#', meetUrl: O.meet_url || '#',
      sendCode: () => { if (!PH.test(st.phone.trim())) { this.setState({ tried: true }); return; } if (!LIVE) { this.setState({ screen: 'otp', tried: false }); return; } if (st.busy) return; this.setState({ busy: true, apiErr: '' });
        api('/armc/otp/send', { phone: st.phone.trim(), purpose: 'track' }).then((r) => this.setState(r.ok ? { screen: 'otp', tried: false, busy: false } : { busy: false, apiErr: r.error })).catch(() => this.setState({ busy: false, apiErr: NETERR })); },
      verify: () => { if (!LIVE) { this.setState({ screen: 'dash' }); return; } const code = otpCode(); if (!/^\\d{4}$/.test(code)) { this.setState({ apiErr: 'أدخل الرمز المكوّن من 4 أرقام.' }); return; } if (st.busy) return; this.setState({ busy: true, apiErr: '' });
        api('/armc/track/login', { phone: st.phone.trim(), code }).then((r) => { if (!r.ok) { this.setState({ busy: false, apiErr: r.error }); return; } loadOrder(r); }).catch(() => this.setState({ busy: false, apiErr: NETERR })); },
      changeNumber: () => this.setState({ screen: 'login', apiErr: '' }),
      logout: () => { if (LIVE) api('/armc/track/logout', {}).catch(() => {}); this.setState({ screen: 'login', order: null, apiErr: '', rateOpen: false }); },
      rateOpen: st.rateOpen, rateSent: st.rateSent, rateNotSent: !st.rateSent, rateErr: st.rateErr, rateText: st.rateText,
      openRate: () => this.setState({ rateOpen: true }), onRateText: (e) => this.setState({ rateText: e.target.value }),
      starBtns: [1, 2, 3, 4, 5].map((n) => ({ label: n + ' من 5', pressed: st.rateStars >= n ? 'true' : 'false', bg: st.rateStars >= n ? '#FFC800' : 'transparent', fg: st.rateStars >= n ? '#2B4944' : 'var(--fg3)', pick: () => this.setState({ rateStars: n }) })),
      sendRate: () => { if (!st.rateStars) { this.setState({ rateErr: 'اختر عدد النجوم.' }); return; } if (!LIVE) { this.setState({ rateSent: true, rateErr: '' }); return; }
        api('/armc/review/submit', { ref: O.ref, stars: st.rateStars, text: st.rateText }).then((r) => this.setState(r.ok ? { rateSent: true, rateErr: '' } : { rateErr: r.error })).catch(() => this.setState({ rateErr: NETERR })); },
      D_p1: P1.map((s, i) => chip('stage', i, (i + 1) + '. ' + s.short)), D_p2: P2.map((s, i) => chip('stage', i + 5, (i + 1) + '. ' + s.short)),
      D_exc: [chip('exc', '', 'بدون')].concat(EXC.map((e) => chip('exc', e.key, e.title))),
      D_method: ['اتصال هاتفي', 'اتصال مرئي', 'حضوري'].map((m) => chip('method', m, m)),
      cur, partLabel: part2 ? 'الجزء الثاني: تنفيذ الخدمة' : 'الجزء الأول: الاستشارة الأولى',
      tl1: mk(P1, 0), tl2: mk(P2, 5), part2, notPart2: !part2,
      p2bg: part2 ? '#FFC800' : 'rgba(var(--ln),0.1)', p2fg: part2 ? '#2B4944' : 'var(--fg3)',
      waMsg, reminder, reminderLabel, method: st.method,
      excOn: !!ex, excTitle: ex ? ex.title : '', excMeans: ex ? ex.means : '', excBg: ex ? exStyle[ex.key][0] : '', excBd: ex ? exStyle[ex.key][1] : '',
      excUnpaid: st.exc === 'unpaid', excInfo: st.exc === 'info', cardOp: st.exc === 'cancel' ? 0.85 : 1,
      aVideo: !noAct && k === 2 && st.method === 'اتصال مرئي', aOffice: !noAct && k === 2 && st.method === 'حضوري', aPhone: !noAct && k === 2 && st.method === 'اتصال هاتفي',
      aOffer: !noAct && k === 4, aPay: !noAct && (k === 5 || k === 7), payLabel: k === 5 ? 'سداد الدفعة الأولى [المبلغ]' : 'سداد الدفعة [رقم] [المبلغ]',
      aFeedback: !noAct && k === 8, aRate: !noAct && k === 9,
      showDeliv: k === 6 && st.exc !== 'cancel', deliv, progPct: pct, progTxt: pct + '%', hasOffer: k >= 4,'''
    state = "screen: 'login', phone: '', tried: false, busy: false, apiErr: '', order: null, deliv: null, rateOpen: false, rateSent: false, rateStars: 0, rateText: '', rateErr: '', stage: 2, exc: '', method: 'اتصال مرئي'"
    mount = r"""if (!window.ARMC_API) return;
    fetch('/armc/track/session', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: {} }) }).then((r) => r.json()).then((d) => { const r = d.result || {}; const o = (r.orders || [])[0]; if (r.ok && o) this.setState({ screen: 'dash', order: o, stage: o.stage, exc: o.exc || '', method: o.method || 'اتصال هاتفي', deliv: o.deliv && o.deliv.length ? o.deliv : null }); }).catch(() => {});"""
    return page('أفكار الريادة — تابع طلبك', 'Track.dc.html', body, extra_css=TRACK_CSS, state=state, pre=js, vals=vals, height=2400, mount=mount)


# ================================================================ WORKFLOW REFERENCE
def workflow():
    def chain(items, n0, color):
        out = []
        for i, s in enumerate(items):
            opt = ' <small style="font-weight: 400; opacity: .75">(عند الدفعات)</small>' if s.get('optional') else ''
            out.append(f'<span style="display: inline-flex; align-items: center; gap: 8px; background: {color}; border: 1px solid rgba(var(--ln),.16); border-radius: 999px; padding: 9px 16px; font-size: 15px; font-weight: 600"><b style="font-family: \'IBM Plex Sans\', sans-serif; color: var(--acc)">{n0 + i}</b>{s["title"]}{opt}</span>')
            if i < len(items) - 1:
                out.append(f'<span aria-hidden="true" style="color: var(--acc)">{svg(ARROW, 18)}</span>')
        return ''.join(out)

    def cards(items, label):
        rows = []
        for i, s in enumerate(items):
            msg = s['msg']
            if s.get('variants'):
                msg = ''.join(f'<span style="display: block; margin-bottom: 8px"><b style="color: var(--wa)">{v}:</b> {m}</span>' for v, m in s['variants'])
            rem = ''
            if s.get('reminder'):
                lab = 'تذكير قبل الموعد بيوم' if s['key'] == 'booked' else 'عند اكتمال كل مخرج'
                rem = f'<p style="margin: 10px 0 0; padding-top: 10px; border-top: 1px dashed rgba(37,165,95,.4); font-size: 14px"><b style="color: var(--wa)">{lab}:</b> {s["reminder"]}</p>'
            num = f'{i + 1}' if label else '!'
            rows.append(f'''<article class="rv" style="background: var(--card); border: 1px solid rgba(var(--ln),.12); border-radius: 26px; padding: 26px; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.25fr); gap: 22px">
<div style="display: flex; gap: 14px; align-items: flex-start"><span style="width: 44px; height: 44px; flex: none; border-radius: 50%; background: {'#FFC800' if label else '#D9503C'}; color: {'#2B4944' if label else '#FFFFFF'}; display: inline-flex; align-items: center; justify-content: center; font-family: 'IBM Plex Sans', sans-serif; font-weight: 700">{num}</span>
<div><h3 style="margin: 6px 0 10px; font-size: 21px">{s['title']}</h3>
<p style="margin: 0 0 8px; font-size: 15px; line-height: 1.8"><b style="color: var(--acc)">تعني للعميل:</b> <span style="color: var(--fg2)">{s['means']}</span></p>
<p style="margin: 0; font-size: 15px; line-height: 1.8"><b style="color: var(--acc)">متى تتغير:</b> <span style="color: var(--fg2)">{s['when']}</span></p></div></div>
<div class="wab" style="font-size: 15px; line-height: 1.9"><p style="margin: 0 0 8px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: var(--wa); font-weight: 700">{svg(WAI, 16)}رسالة الواتساب</p>{msg}{rem}</div>
</article>''')
        return '<div style="display: flex; flex-direction: column; gap: 14px">' + ''.join(rows) + '</div>'

    notes = ''.join(f'<li style="display: flex; gap: 12px; padding: 14px 0; border-top: 1px solid rgba(var(--ln),.12); line-height: 1.9; color: var(--fg2)"><span style="color: var(--acc); font-family: \'IBM Plex Sans\', sans-serif; font-weight: 600">0{i + 1}</span>{n}</li>' for i, n in enumerate(DEV_NOTES))
    login_flow = chain([{'title': t} for t in ['اختيار الخدمة والبيانات', 'رمز التحقق (واتساب)', 'الدفع', 'الفاتورة على واتساب والبريد']], 1, 'var(--card)')
    body = small_hero('سير العمل', 'من الطلب <span style="color: var(--acc); text-shadow: var(--tglow)">حتى اكتمال الخدمة.</span>',
                      'مراحل الطلب كما تظهر للعميل في صفحة «تابع طلبك»، ومتى تتغير كل مرحلة في أودو، والرسالة التي تصل العميل تلقائيًا.') + f'''
<section style="position: relative; padding: 10px 24px 90px">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-direction: column; gap: 26px">
<div class="rv fcard" style="padding: 30px">
<p style="margin: 0 0 14px; font-weight: 700; color: var(--acc)">الطلب من الموقع</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px">{login_flow}</div>
<p style="margin: 22px 0 14px; font-weight: 700; color: var(--acc)">الجزء الأول: الاستشارة الأولى</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px">{chain(P1, 1, 'rgba(255,200,0,.1)')}</div>
<p style="margin: 22px 0 14px; font-weight: 700; color: var(--acc)">الجزء الثاني: تنفيذ الخدمة <small style="font-weight: 400; color: var(--fg3)">— يظهر في «تابع طلبك» بعد موافقة العميل على العرض</small></p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px">{chain(P2, 1, 'rgba(37,165,95,.1)')}</div>
<p style="margin: 22px 0 14px; font-weight: 700; color: #E0705C">حالات استثنائية (في الجزأين)</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px">{''.join(f'<span style="background: rgba(217,80,60,.1); border: 1px solid rgba(217,80,60,.35); border-radius: 999px; padding: 9px 16px; font-size: 15px; font-weight: 600">{e["title"]}</span>' for e in EXC)}</div>
</div>
</div>
</section>
<section style="position: relative; padding: 0 24px 90px"><div style="max-width: 1240px; margin: 0 auto">
{section_head('01', 'الجزء الأول', 'الاستشارة <span style="color: var(--acc)">الأولى.</span>')}
{cards(P1, True)}
</div></section>
<section style="position: relative; padding: 0 24px 90px"><div style="max-width: 1240px; margin: 0 auto">
{section_head('02', 'الجزء الثاني', 'تنفيذ <span style="color: var(--acc)">الخدمة.</span>', 'يظهر في صفحة «تابع طلبك» بعد موافقة العميل على العرض.')}
{cards(P2, True)}
</div></section>
<section style="position: relative; padding: 0 24px 90px"><div style="max-width: 1240px; margin: 0 auto">
{section_head('03', 'في الجزأين', 'حالات <span style="color: var(--acc)">استثنائية.</span>')}
{cards(EXC, False)}
</div></section>
<section style="position: relative; padding: 0 24px 120px"><div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 40px">
<div class="rv" style="flex: 1 1 300px">{eyebrow('04', 'ملاحظات للمطوّر')}<h2 style="margin: 18px 0 0; font-size: 44px; line-height: 1.3">قواعد <span style="color: var(--acc)">الربط.</span></h2></div>
<ol class="rv" style="flex: 2 1 560px; list-style: none; margin: 0; padding: 0; border-bottom: 1px solid rgba(var(--ln),.12)">{notes}</ol>
</div></section>'''
    css = TRACK_CSS + '@media (max-width: 760px){article.rv{grid-template-columns:1fr !important}}'
    return page('أفكار الريادة — سير العمل', 'Workflow.dc.html', body, extra_css=css, height=5200)
