import json
from gensite import *  # noqa
from services_data import SERVICES

CHECK = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
XMARK = '<circle cx="12" cy="12" r="9"/><path d="M15 9l-6 6M9 9l6 6"/>'
STAR = '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'


def stars(n=5, size=17):
    return ''.join(f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="#FFC800" stroke="#FFC800" stroke-width="1" stroke-linejoin="round" aria-hidden="true">{STAR}</svg>' for _ in range(n))


def reviews_section(name, n):
    card = f"""<figure class="glass rv" style="margin: 0; background: var(--card); border: 1px solid rgba(var(--ln),0.12); border-radius: 26px; padding: 28px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; justify-content: space-between; align-items: center; gap: 10px"><span style="display: inline-flex; gap: 2px" role="img" aria-label="5 من 5">{stars()}</span><span style="font-size: 13px; color: var(--fg3)">[التاريخ]</span></div>
<blockquote style="margin: 0; font-size: 17px; line-height: 1.9; color: var(--fg2)">«[نص التقييم كما يكتبه العميل عبر رابط التقييم]»</blockquote>
<figcaption style="margin-top: auto; display: flex; align-items: center; gap: 12px; padding-top: 16px; border-top: 1px solid rgba(var(--ln),0.12)">
<span style="width: 42px; height: 42px; flex: none; border-radius: 50%; background: rgba(255,200,0,0.15); color: var(--acc); display: inline-flex; align-items: center; justify-content: center; font-weight: 700">[ا]</span>
<span style="display: flex; flex-direction: column"><b style="font-size: 15px">[اسم العميل]</b><span style="font-size: 13px; color: var(--fg3)">[الخدمة الفرعية]</span></span>
<span style="margin-inline-start: auto; display: inline-flex; align-items: center; gap: 6px; font-size: 12px; color: var(--wa); font-weight: 600">{svg(WAI, 14)}تقييم موثّق</span>
</figcaption></figure>"""
    return f"""<!--armc-rsec--><section id="reviews" style="position: relative; padding: 0 24px 120px">
<div style="max-width: 1240px; margin: 0 auto">
<div class="rv" style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 24px; align-items: flex-end; margin-bottom: 44px">
<div><h2 style="margin: 0; font-size: 46px; line-height: 1.3">ماذا قال عملاؤنا عن<br><span style="color: var(--acc)">{name}؟</span></h2></div>
<div style="display: flex; align-items: center; gap: 18px; background: var(--card); border: 1px solid rgba(var(--ln),0.12); border-radius: 22px; padding: 18px 24px">
<span style="font-family: 'IBM Plex Sans', sans-serif; font-size: 46px; font-weight: 300; color: var(--acc); text-shadow: var(--tglow2)">[4.9]</span>
<span style="display: flex; flex-direction: column; gap: 6px"><span style="display: inline-flex; gap: 2px">{stars(5, 16)}</span><span style="font-size: 14px; color: var(--fg3)">من [عدد] تقييم</span></span>
</div>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px"><!--armc-rcards-->{card * 3}<!--/armc-rcards--></div>
<p class="rv" style="margin: 24px 0 0; display: flex; align-items: center; gap: 8px; font-size: 14px; color: var(--fg3)">{svg(WAI, 16)}تصل دعوة التقييم للعميل على واتساب بعد اكتمال طلبه، ولا يظهر التقييم إلا بعد مراجعته واعتماده.</p>
</div>
</section><!--/armc-rsec-->"""


def faq_section(n):
    return f"""<section id="faq" style="position: relative; padding: 0 24px 110px">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 48px; align-items: flex-start">
<div class="rv" style="flex: 1 1 300px"><h2 style="margin: 0; font-size: 46px; line-height: 1.3">أسئلة<br><span style="color: var(--acc)">قبل أن تبدأ.</span></h2>
<p style="margin: 18px 0 0; color: var(--fg3); font-size: 17px; line-height: 1.9">لم تجد إجابتك؟ <a href="Contact.dc.html" style="font-weight: 700">تواصل معنا</a></p></div>
<div style="flex: 2 1 560px; display: flex; flex-direction: column; gap: 12px">
<sc-for list="{{{{faqs}}}}" as="f" hint-placeholder-count="4">
<div style="background: var(--card); border: 1px solid {{{{f.border}}}}; border-radius: 22px; overflow: hidden; transition: border-color .3s">
<button type="button" onClick="{{{{f.toggle}}}}" aria-expanded="{{{{f.exp}}}}" style="width: 100%; display: flex; justify-content: space-between; align-items: center; gap: 16px; text-align: right; padding: 22px 26px; background: transparent; border: 0; cursor: pointer; font-family: inherit; font-size: 18px; font-weight: 700; color: var(--fg)">{{{{f.q}}}}<span style="width: 34px; height: 34px; flex: none; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; background: {{{{f.ibg}}}}; color: {{{{f.ifg}}}}; font-size: 22px; font-weight: 400; transition: transform .3s; transform: rotate({{{{f.rot}}}}deg)">+</span></button>
<sc-if value="{{{{f.open}}}}" hint-placeholder-val="{{{{ false }}}}"><p class="drop" style="margin: 0; padding: 0 26px 24px; color: var(--fg2); font-size: 17px; line-height: 1.9">{{{{f.a}}}}</p></sc-if>
</div>
</sc-for>
</div>
</div>
</section>"""


def service_page(k):
    d = SERVICES[k]
    chips = [n for n, _ in d['services']][:3]
    vis = ('<div class="up d3 hv" style="flex: 1 1 380px; min-width: 0; display: flex; align-items: center; justify-content: center; min-height: 440px; position: relative">'
           '<div aria-hidden="true" style="position: absolute; width: 360px; height: 360px; border-radius: 50%; border: 1px solid rgba(255,200,0,0.25); box-shadow: inset 0 0 80px rgba(255,200,0,0.12), 0 0 120px rgba(255,200,0,0.12)"></div>'
           '<div aria-hidden="true" style="position: absolute; width: 250px; height: 250px; border-radius: 50%; border: 1px solid rgba(var(--ln),0.12); background: radial-gradient(circle, rgba(255,200,0,0.14), transparent 70%)"></div>'
           f'<span class="breathe" style="position: relative; width: 150px; height: 150px; border-radius: 44px; background: #2B4944; display: flex; align-items: center; justify-content: center; border: 1px solid rgba(255,200,0,0.4)">{svg(ICONS[k], 72, "#FFC800", 1.4)}</span>'
           + ''.join(f'<span style="position: absolute; {p}; background: rgba(var(--ln),0.07); border: 1px solid rgba(var(--ln),0.14); backdrop-filter: blur(10px); border-radius: 999px; padding: 8px 16px; font-size: 14px; color: var(--fg2); max-width: 180px; text-align: center; line-height: 1.5">{c}</span>'
                     for p, c in zip(['top: 24px; right: 0', 'bottom: 30px; right: 20px', 'top: 70px; left: 0'], chips))
           + '</div>')
    hero = hero_inner(d['name'], d['h1'], d['intro'],
                      f'<div class="up d4" style="display: flex; flex-wrap: wrap; gap: 14px; margin-top: 40px">{btn_y("Booking.dc.html", "اطلب استشارة")}{btn_o("#list", "الخدمات")}</div>', vis)

    probs = ''.join(f'<li class="rv" style="display: flex; align-items: center; gap: 14px; background: var(--card); border: 1px solid rgba(var(--ln),0.12); border-radius: 20px; padding: 20px 22px">'
                    f'<span style="width: 40px; height: 40px; flex: none; border-radius: 12px; background: rgba(217,108,0,0.14); display: inline-flex; align-items: center; justify-content: center">{svg(XMARK, 20, "#D96C00", 1.8)}</span>'
                    f'<span style="font-size: 17px; font-weight: 600; line-height: 1.6">{x}</span></li>' for x in d['problems'])
    problems = f"""<section style="position: relative; padding: 90px 24px 110px">
<div style="max-width: 1240px; margin: 0 auto">
{section_head('01', 'مشكلات نحلها', 'هل تواجه <span style="color: var(--acc)">شيئًا من هذا؟</span>')}
<ul style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 14px">{probs}</ul>
</div>
</section>"""

    cards = ''.join(f"""<article class="glass rv" style="background: var(--card); border: 1px solid rgba(var(--ln),0.12); border-radius: 26px; padding: 30px 28px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; justify-content: space-between; align-items: center"><span></span><span class="icb" style="width: 40px; height: 40px; border-radius: 12px">{svg(ICONS[k], 19, '#FFC800', 1.8)}</span></div>
<h3 style="margin: 4px 0 0; font-size: 22px; line-height: 1.5">{n}</h3>
<p style="margin: 0; color: var(--fg3); line-height: 1.9; font-size: 16px">{x}</p>
<a href="Booking.dc.html" style="margin-top: auto; padding-top: 8px; color: var(--acc); font-weight: 700; text-decoration: none; display: inline-flex; align-items: center; gap: 6px">اطلب هذه الخدمة{svg(ARROW, 16)}</a>
</article>""" for i, (n, x) in enumerate(d['services']))
    lst = f"""<section id="list" style="position: relative; padding: 0 24px 110px; scroll-margin-top: 90px">
<div style="max-width: 1240px; margin: 0 auto">
{section_head('02', 'الخدمات', 'ماذا نقدّم <span style="color: var(--acc)">لك؟</span>')}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">{cards}</div>
</div>
</section>"""

    gets = ''.join(f'<li style="display: flex; align-items: center; gap: 14px; padding: 18px 0; border-top: 1px solid rgba(255,255,255,0.14)"><span style="width: 36px; height: 36px; flex: none; border-radius: 50%; background: #FFC800; color: #2B4944; display: inline-flex; align-items: center; justify-content: center">{svg(CHECK, 18, "currentColor", 2.4)}</span><span style="font-size: 20px; font-weight: 600">{x}</span></li>' for x in d['gets'])
    cta_btn = btn_y("Booking.dc.html", "اطلب استشارة", False).replace('style="', 'style="margin-top: 28px; ', 1)
    get = f"""<section style="position: relative; padding: 0 24px 110px">
<div class="rv keepdark getp" style="max-width: 1240px; margin: 0 auto; background: #2B4944; color: #FFFFFF; border-radius: 40px 40px 40px 120px; padding: 56px 52px; box-sizing: border-box; position: relative; overflow: hidden; display: flex; flex-wrap: wrap; gap: 48px; align-items: center">
<svg class="spin" aria-hidden="true" style="position: absolute; left: -160px; bottom: -200px; width: 520px; height: 520px; opacity: .16" viewBox="0 0 200 200"><g fill="none" stroke="#FFC800"><circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="66"/><circle cx="100" cy="100" r="36"/></g></svg>
<div style="flex: 1 1 300px; position: relative">
<h2 style="margin: 0; font-size: 46px; line-height: 1.3">ماذا ستحصل<br><span style="color: #FFC800">عليه؟</span></h2>
{cta_btn}
</div>
<ul style="flex: 1.4 1 380px; position: relative; list-style: none; margin: 0; padding: 0; border-bottom: 1px solid rgba(255,255,255,0.14)">{gets}</ul>
</div>
</section>"""

    n = 4
    parts = [hero, problems, lst, get]
    if d['partners']:
        parts.append(f"""<section style="position: relative; padding: 0 24px 110px">
<div style="max-width: 1240px; margin: 0 auto">
{section_head('04', 'شركاؤنا', 'شركاء <span style="color: var(--acc)">نثق بهم.</span>', 'التمثيل أمام المحاكم والجهات المختصة يتم من خلال مختصين مرخّصين.')}
<div class="rv" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px">
<div style="height: 130px; border-radius: 24px; background: var(--card); border: 1px solid rgba(var(--ln),0.14); display: flex; align-items: center; justify-content: center; flex-direction: column; gap: 6px"><span style="font-size: 22px; font-weight: 700; color: var(--fg2)">[شعار شركة الماب]</span><span style="font-size: 13px; color: var(--fg3)">يُستبدل بملف الشعار</span></div>
<div style="height: 130px; border-radius: 24px; border: 1px dashed rgba(var(--ln),0.22); display: flex; align-items: center; justify-content: center; color: var(--fg3); font-size: 14px">مكان لشريك إضافي</div>
</div>
</div>
</section>""")
        n = 5
    parts.append(faq_section(n))
    parts.append(reviews_section(d['name'], n + 1))
    parts.append(cta('جاهز تبدأ', f'مع {d["name"]}؟', 'اطلب استشارتك الآن، ونتواصل معك لتحديد احتياجك.', secondary=('Contact.dc.html', 'تواصل معنا')))
    faqs = json.dumps([{'q': q, 'a': a} for q, a in d['faq']], ensure_ascii=False)
    pre = ("const FAQ = " + faqs + ";\n    const fo = this.state.faq;\n"
           "    const faqs = FAQ.map((f, i) => { const o = i === fo; return { q: f.q, a: f.a, open: o, exp: o ? 'true' : 'false', rot: o ? 45 : 0, "
           "border: o ? 'rgba(255,200,0,0.55)' : 'rgba(var(--ln),0.12)', ibg: o ? '#FFC800' : 'rgba(var(--ln),0.08)', ifg: o ? '#2B4944' : 'var(--fg)', "
           "toggle: () => this.setState({ faq: o ? -1 : i }) }; });")
    return page(f'أفكار الريادة — {d["name"]}', d['file'], '\n'.join(parts), height=6200, state='faq: 0', pre=pre, vals='faqs,')


def services_page():
    blocks = []
    for i, t in enumerate(TRACKS):
        d = SERVICES[t['k']]
        subs = ''.join(f'<li style="display: flex; align-items: center; gap: 10px; padding: 12px 0; border-top: 1px solid rgba(var(--ln),0.1); font-size: 16px; color: var(--fg2)"><i style="width: 7px; height: 7px; border-radius: 50%; background: #FFC800; flex: none"></i>{n}</li>' for n, _ in d['services'])
        blocks.append(f"""<article class="glass rv" style="background: var(--card); border: 1px solid rgba(var(--ln),0.12); border-radius: 32px; padding: 36px 34px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; justify-content: space-between; align-items: center"><span></span><span class="icb">{svg(ICONS[t['k']], 22, '#FFC800', 1.8)}</span></div>
<h2 style="margin: 0; font-size: 28px">{t['title']}</h2>
<p style="margin: 0; color: var(--fg3); line-height: 1.9; font-size: 17px">{t['desc']}</p>
<ul style="list-style: none; margin: 6px 0 0; padding: 0; border-bottom: 1px solid rgba(var(--ln),0.1)">{subs}</ul>
<a class="btn" href="{t['href']}" style="margin-top: auto; align-self: flex-start; color: var(--fg); text-decoration: none; border: 1px solid rgba(var(--ln),0.3); border-radius: 999px; padding: 12px 22px; font-weight: 600; display: inline-flex; align-items: center; gap: 8px">تفاصيل الخدمة{svg(ARROW, 16)}</a>
</article>""")
    hero = hero_inner('خدماتنا', 'كل ما تحتاجه<br><span style="color: var(--acc); text-shadow: var(--tglow)">في مكان واحد.</span>',
                      'استشارات إدارية، وخدمات قانونية، وخدمات مالية وضريبية — مع فريق واحد يرى الصورة كاملة.',
                      f'<div class="up d4" style="display: flex; flex-wrap: wrap; gap: 14px; margin-top: 40px">{btn_y("Booking.dc.html", "اطلب استشارة")}{btn_o("#all", "تصفّح الخدمات")}</div>',
                      mark_visual(['الإدارة', 'القانون', 'المال']))
    body = hero + f"""
<section id="all" style="position: relative; padding: 70px 24px 110px; scroll-margin-top: 90px">
<div style="max-width: 1240px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fit, minmax(330px, 1fr)); gap: 22px">{''.join(blocks)}</div>
</section>
""" + cta('لست متأكدًا من', 'الخدمة المناسبة؟', 'اطلب استشارة أولى، ونوجّه طلبك للمختص.', secondary=('Contact.dc.html', 'تواصل معنا'))
    return page('أفكار الريادة — خدماتنا', 'Services.dc.html', body, height=3000)
