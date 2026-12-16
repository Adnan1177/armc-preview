# Generator for the approved design: theme "ساطع وداكن" + floating capsule header.
# Writes .dc.html pages into final/project. Shared parts: HEAD_CSS, header(active), footer(), wa().
import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from services_data import SERVICES
ROOT = pathlib.Path(__import__('os').environ.get('ARMC_DESIGN', str(pathlib.Path(__file__).resolve().parent.parent / 'design')))

M, L, A = 'Service-Management.dc.html', 'Service-Legal.dc.html', 'Service-Accounting.dc.html'
TRACKS = [
    dict(k='m', title='الاستشارات الإدارية', href=M,
         desc='نرسم استراتيجيتك، ونبني هيكلك وإجراءاتك، ونقيس أداءك لتنمو منشأتك بثبات.',
         short='استراتيجية، هيكلة، أداء.',
         subs=['الاستراتيجية وتطوير الأعمال', 'التأسيس والتنظيم الإداري', 'الهياكل التنظيمية والسياسات والإجراءات', 'التشغيل وتحسين العمليات', 'إدارة المخاطر واستمرارية الأعمال', 'الأداء ومؤشرات الأداء']),
    dict(k='l', title='الخدمات القانونية', href=L,
         desc='استشارات وعقود وتمثيل قانوني للأفراد والمنشآت.',
         short='استشارات، عقود، تمثيل.',
         subs=['الاستشارات القانونية العامة', 'مراجعة وصياغة العقود والاتفاقيات', 'استشارات النزاعات والمطالبات', 'استشارات الأراضي والعقارات', 'استشارات التركات والميراث', 'استشارات الشركات والأنظمة التجارية']),
    dict(k='a', title='الخدمات المالية والضريبية', href=A,
         desc='أساس مالي منضبط، وسجلات دقيقة، وامتثال ضريبي وزكوي يحميك من المخالفات.',
         short='سجلات، امتثال ضريبي وزكوي.',
         subs=['الاستشارات الضريبية', 'مسك الدفاتر', 'بناء شجرة الحسابات', 'بناء وتطوير النظام المحاسبي', 'الفحص والتدقيق المالي الداخلي']),
]
ICONS = {
    'm': '<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/><path d="M15 8h4v4"/>',
    'l': '<path d="M12 3v18"/><path d="M7 21h10"/><path d="M5 7h14"/><path d="M5 7l-3 7a3 3 0 0 0 6 0z"/><path d="M19 7l-3 7a3 3 0 0 0 6 0z"/>',
    'a': '<rect x="5" y="2" width="14" height="20" rx="2.5"/><path d="M8.5 6h7"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01M8.5 14.5h.01M12 14.5h.01M15.5 14.5v3M8.5 18h.01M12 18h.01"/>',
}
for _t in TRACKS:
    _t['subs'] = [n for n, _ in SERVICES[_t['k']]['services']]

def svg(paths, size=18, stroke='currentColor', sw=2, style=''):
    st = f' style="{style}"' if style else ''
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{st}>{paths}</svg>'
ARROW = '<path d="M19 12H5M11 6l-6 6 6 6"/>'
CHEV = '<path d="M6 9l6 6 6-6"/>'
PHONE = '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M10 18h4"/>'
WAI = '<path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12z"/>'
BURGER = '<path d="M4 8h16M4 16h10"/>'
CLOSE = '<path d="M6 6l12 12M18 6L6 18"/>'
MOON = '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>'
SUN = '<circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'
from brand_logo import LOGO_VB, LOGO_MARK_D, LOGO_WORD_D, MARK_VB, MARK_D
MARK = ''.join(f'<path d="{d}" fill="#FFC800"/>' for d in MARK_D)
BRAND = {'green': '#2B4944', 'cream': '#F7F2EB', 'yellow': '#FFC800', 'orange': '#D96C00'}

def logo(w=112, fill='#F7F2EB', var=False):
    """Official ARMC logo (yellow mark + wordmark). fill = wordmark colour."""
    vw, vh = (float(v) for v in LOGO_VB.split()[2:])
    h = round(w * vh / vw)
    f = 'style="fill: var(--logo)"' if var else f'fill="{fill}"'
    mark = ''.join(f'<path d="{d}" fill="#FFC800"/>' for d in LOGO_MARK_D)
    word = ''.join(f'<path d="{d}" {f}/>' for d in LOGO_WORD_D)
    return f'<svg width="{w}" height="{h}" viewBox="{LOGO_VB}" role="img" aria-label="أفكار الريادة">{mark}{word}</svg>'


def title_logo(uid):
    """The official logo inline in a heading (e.g. «لماذا تختار ARMC؟»), with an entrance and a light sweep.
    The two halves of the mark (the company and its client, per the brand story) slide in and meet."""
    m1, m2 = LOGO_MARK_D
    word = ''.join(f'<path class="wl-l" style="--i:{i}" d="{d}"/>' for i, d in enumerate(LOGO_WORD_D))
    shine = ''.join(f'<path d="{d}"/>' for d in LOGO_WORD_D + LOGO_MARK_D)
    return (f'<span class="wlogo" data-k="{uid}" dir="ltr" role="img" aria-label="ARMC"><svg viewBox="{LOGO_VB}" aria-hidden="true">'
            f'<defs><linearGradient id="wlsh-{uid}" gradientUnits="userSpaceOnUse" x1="-140" y1="0" x2="0" y2="0">'
            f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".85"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;640 0;640 0" keyTimes="0;.55;1" dur="4.2s" begin="1.4s" repeatCount="indefinite"/>'
            f'</linearGradient></defs>'
            f'<g class="wl-mk"><path class="wl-m1" d="{m1}" fill="#FFC800"/><path class="wl-m2" d="{m2}" fill="#FFC800"/></g>'
            f'<g class="wl-w" style="fill: var(--logo)">{word}</g>'
            f'<g class="wl-sh" fill="url(#wlsh-{uid})">{shine}</g></svg></span>')

HEAD_CSS = r'''
.wlogo{display:inline-block;vertical-align:-.04em;margin:0 .08em;line-height:0}
.wlogo svg{height:1.4em;width:auto;overflow:visible;display:block}
.wl-mk{filter:drop-shadow(0 0 0 rgba(255,200,0,0));animation:wlglow 3.6s ease-in-out 1.6s infinite}
.wl-m1,.wl-m2,.wl-l{transform-box:fill-box;transform-origin:center}
.wlogo.armed .wl-m1{animation:wlm1 1.1s cubic-bezier(.2,.85,.25,1) .15s both paused}
.wlogo.armed .wl-m2{animation:wlm2 1.1s cubic-bezier(.2,.85,.25,1) .15s both paused}
.wlogo.armed .wl-l{animation:wll .7s cubic-bezier(.2,.8,.2,1) calc(.55s + var(--i) * .09s) both paused}
.wlogo.armed.in .wl-m1,.wlogo.armed.in .wl-m2,.wlogo.armed.in .wl-l{animation-play-state:running}
.wl-sh{mix-blend-mode:overlay;pointer-events:none}
.th.light .wl-sh{opacity:.5}
@keyframes wlm1{0%{transform:translate(34%,-34%) rotate(-14deg);opacity:0}60%{opacity:1}100%{transform:none;opacity:1}}
@keyframes wlm2{0%{transform:translate(-34%,34%) rotate(-14deg);opacity:0}60%{opacity:1}100%{transform:none;opacity:1}}
@keyframes wll{0%{transform:translateY(28%);opacity:0;filter:blur(3px)}100%{transform:none;opacity:1;filter:none}}
@keyframes wlglow{0%,100%{filter:drop-shadow(0 0 0 rgba(255,200,0,0))}50%{filter:drop-shadow(0 0 10px rgba(255,200,0,.55))}}
.wlogo.done .wl-m1,.wlogo.done .wl-m2,.wlogo.done .wl-l{animation:none}
@media (prefers-reduced-motion: reduce){.wlogo .wl-m1,.wlogo .wl-m2,.wlogo .wl-l,.wl-mk{animation:none !important}.wl-sh{display:none}}

body{margin:0;background:#F7F2EB}
.th{--bg:#2B4944;--bg3:#33554F;--fg:#F7F2EB;--fg2:#D3E0DC;--fg3:#B9CCC7;--acc:#FFC800;--acc2:#FFC800;--ln:255,255,255;--logo:#F7F2EB;--wa:#7FD9A6;--tglow:0 0 40px rgba(255,200,0,0.45);--tglow2:0 0 30px rgba(255,200,0,0.4);--card:rgba(var(--ln),0.05);--soft:rgba(var(--ln),0.04);--shadow:0 30px 80px -30px rgba(0,0,0,0.6);--tex:.5;--glow:1}
.th.light{--bg:#F7F2EB;--bg3:#FFFFFF;--fg:#1F2D2A;--fg2:#3E524E;--fg3:#4A5E5A;--acc:#A84F00;--acc2:#2B4944;--ln:43,73,68;--logo:#2B4944;--wa:#1E7A47;--tglow:none;--tglow2:none;--card:#FFFFFF;--soft:#EFE8DC;--shadow:0 30px 70px -36px rgba(43,73,68,0.45);--tex:0;--glow:.55}
.th .keepdark,.th.light .keepdark{--bg:#2B4944;--fg:#F7F2EB;--fg2:#D3E0DC;--fg3:#B9CCC7;--acc:#FFC800;--ln:255,255,255;--logo:#F7F2EB}
.th.light .keepdark{background:#2B4944 !important}
.th{transition:background .4s,color .4s}
body:has(.th:not(.light)){background:#2B4944}
a{color:var(--acc)}a:hover{color:var(--fg)}
@keyframes up{from{opacity:0;transform:translateY(28px)}to{opacity:1;transform:none}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes glow{0%,100%{opacity:.55;transform:scale(1)}50%{opacity:.9;transform:scale(1.08)}}
@keyframes breathe{0%,100%{filter:drop-shadow(0 0 18px rgba(255,200,0,.45))}50%{filter:drop-shadow(0 0 42px rgba(255,200,0,.85))}}
@keyframes ring{0%{box-shadow:0 0 0 0 rgba(37,165,95,.5)}100%{box-shadow:0 0 0 20px rgba(37,165,95,0)}}
@keyframes shine{from{transform:translateX(120%) skewX(-20deg)}to{transform:translateX(-220%) skewX(-20deg)}}
@keyframes drop{from{opacity:0;transform:translateY(-10px) scale(.985)}to{opacity:1;transform:none}}
@keyframes sheet{from{transform:translateY(30px);opacity:0}to{transform:none;opacity:1}}
@keyframes dash{to{background-position:-40px 0}}
.up{animation:up .9s cubic-bezier(.2,.7,.2,1) both}
.d1{animation-delay:.1s}.d2{animation-delay:.25s}.d3{animation-delay:.4s}.d4{animation-delay:.55s}
.spin{animation:spin 100s linear infinite}.spin-r{animation:spin 140s linear infinite reverse}
.glow{animation:glow 7s ease-in-out infinite}
.breathe{animation:breathe 4s ease-in-out infinite}
.wa{animation:ring 2.4s ease-out infinite}
.drop{animation:drop .35s cubic-bezier(.2,.7,.2,1) both}
.sheet{animation:sheet .4s cubic-bezier(.2,.7,.2,1) both}
.btn{transition:transform .25s ease,box-shadow .25s ease;position:relative;overflow:hidden;justify-content:center;text-align:center}
a.btn{display:inline-flex;align-items:center}
button{text-align:center}
.btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px -10px rgba(0,0,0,.4)}
.btn-y::after{content:"";position:absolute;inset:0;width:40%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);animation:shine 3.5s ease-in-out infinite}
.navl{position:relative;transition:color .2s}
.navl::after{content:"";position:absolute;right:0;bottom:-6px;height:2px;width:0;background:#FFC800;transition:width .3s}
.navl:hover{color:#FFC800 !important}.navl:hover::after{width:100%}
.glass{transition:transform .45s cubic-bezier(.2,.7,.2,1),border-color .45s,box-shadow .45s}
.glass:hover{transform:translateY(-8px);border-color:rgba(255,200,0,.55) !important;box-shadow:0 30px 60px -24px rgba(255,200,0,.25)}
.eyebrow{display:flex;align-items:center;gap:14px;font-size:14px;color:var(--acc);font-weight:600}
.eyebrow b{font-family:'IBM Plex Sans',sans-serif;font-weight:500}
.eyebrow i{width:48px;height:1px;background:var(--acc);display:inline-block}
.step .dot{transition:transform .4s cubic-bezier(.2,.7,.2,1),background .3s,color .3s}
.step:hover .dot{transform:scale(1.1);background:#FFC800;color:#2B4944}
.dline{height:2px;background:repeating-linear-gradient(90deg,rgba(var(--ln),.35) 0 8px,transparent 8px 16px);animation:dash 2.5s linear infinite}
/* capsule header */
.capsule{display:flex;align-items:center;justify-content:space-between;gap:16px;background:rgba(34,59,55,0.78);backdrop-filter:blur(18px) saturate(140%);-webkit-backdrop-filter:blur(18px) saturate(140%);border:1px solid rgba(255,255,255,0.14);border-radius:999px;padding:8px 22px 8px 8px;box-shadow:0 24px 50px -24px rgba(0,0,0,0.6)}
.th.light .capsule{background:rgba(43,73,68,0.96);border-color:rgba(255,255,255,0.1);box-shadow:0 24px 50px -22px rgba(43,73,68,0.55)}
.pl{font-family:inherit;font-size:15px;color:#FFFFFF;text-decoration:none;padding:10px 18px;border-radius:999px;border:0;background:transparent;cursor:pointer;display:inline-flex;align-items:center;gap:6px;transition:background .25s,color .25s;white-space:nowrap}
.pl:hover{background:rgba(255,255,255,.1);color:#FFFFFF}
.pl.on{background:#FFC800;color:#2B4944;font-weight:600}.pl.on:hover{color:#2B4944}
.pl svg{transition:transform .3s}
.ib{display:inline-flex;align-items:center;gap:8px;color:#FFFFFF;text-decoration:none;font-size:15px;padding:6px 14px 6px 6px;border-radius:999px;transition:background .25s;white-space:nowrap}
.ib:hover{background:rgba(255,255,255,.08);color:#FFFFFF}
.ib span.c,.icon-b{width:38px;height:38px;border-radius:50%;border:1px solid rgba(255,255,255,.3);display:inline-flex;align-items:center;justify-content:center;flex:none}
.icon-b{background:transparent;color:#FFFFFF;cursor:pointer;padding:0;font-family:inherit;transition:background .25s}
.icon-b:hover{background:rgba(255,255,255,.1)}
.cta1{display:inline-flex;align-items:center;gap:10px;background:#FFC800;color:#2B4944;text-decoration:none;font-weight:700;font-size:15px;padding:6px 6px 6px 18px;padding-inline-start:20px;border-radius:999px;white-space:nowrap;position:relative;overflow:hidden}
.cta1:hover{color:#2B4944}
.cta1 span.c{width:36px;height:36px;border-radius:50%;background:#2B4944;color:#FFC800;display:inline-flex;align-items:center;justify-content:center;transition:transform .3s}
.cta1:hover span.c{transform:translateX(-4px)}
.tcol .tt{display:flex;align-items:center;gap:12px;text-decoration:none;color:#2B4944;font-weight:700;font-size:17px}
.tcol .tt:hover{color:#A84F00}
.icb{width:44px;height:44px;border-radius:14px;background:#2B4944;display:inline-flex;align-items:center;justify-content:center;flex:none;transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.tcol:hover .icb{transform:rotate(-10deg) scale(1.06)}
.sub{display:flex;align-items:center;gap:10px;text-decoration:none;padding:7px 0;font-size:15px;color:#1F2D2A;transition:color .2s,transform .25s}
.sub:hover{color:#A84F00;transform:translateX(-4px)}
.sub i{width:6px;height:6px;border-radius:50%;background:#D96C00;flex:none;display:inline-block}
.ml{display:flex;align-items:center;justify-content:space-between;padding:16px 4px;border-bottom:1px solid #E9E2D6;font-size:19px;font-weight:600;color:#2B4944;text-decoration:none}
.scrim{position:fixed;inset:0;background:rgba(10,20,18,.55);backdrop-filter:blur(3px);-webkit-backdrop-filter:blur(3px);z-index:60;animation:fade .3s ease both}
.drawer2{position:fixed;top:0;bottom:0;right:0;width:min(86vw,360px);background:#2B4944;color:#FFFFFF;z-index:61;display:flex;flex-direction:column;padding:18px 20px 22px;box-sizing:border-box;box-shadow:-30px 0 60px -20px rgba(0,0,0,.5);border-radius:28px 0 0 28px;animation:slidein .38s cubic-bezier(.2,.7,.2,1) both}
@keyframes slidein{from{transform:translateX(100%)}to{transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
.dl2{display:flex;align-items:center;justify-content:space-between;padding:15px 6px;font-size:18px;font-weight:600;color:#FFFFFF;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.08)}
.dl2:hover{color:#FFC800}
.dl2.on{color:#FFC800}
.dl2.sub2{font-size:15px;font-weight:500;color:#B9CCC7;padding:11px 22px 11px 6px;border-bottom:0}
.dl2.sub2.on{color:#FFC800}
.soc{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;box-sizing:border-box;text-decoration:none;border-radius:50%;transition:color .2s,border-color .2s,transform .2s}.soc:hover{transform:translateY(-2px)}.soc-ic{width:17px;height:17px;background:currentColor;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:center;mask-position:center;-webkit-mask-size:contain;mask-size:contain}.soc:hover{color:#FFC800 !important;border-color:#FFC800 !important}
.langsw{font-family:'IBM Plex Sans',sans-serif;font-size:13px;font-weight:600;letter-spacing:.5px;text-decoration:none}.langsw:hover{color:#FFC800 !important}

/* header effects */
@keyframes capin{from{opacity:0;transform:translateY(-18px) scale(.98)}to{opacity:1;transform:none}}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(37,165,95,.7)}100%{box-shadow:0 0 0 9px rgba(37,165,95,0)}}
@keyframes wig{0%,100%{transform:rotate(0)}25%{transform:rotate(-14deg)}75%{transform:rotate(14deg)}}
.capsule{animation:capin .8s cubic-bezier(.2,.7,.2,1) both;transition:box-shadow .4s,border-color .4s}
.capsule:hover{border-color:rgba(255,200,0,.28);box-shadow:0 28px 60px -24px rgba(0,0,0,.65),0 0 0 1px rgba(255,200,0,.08)}
.capsule > a:first-child svg{transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.capsule > a:first-child:hover svg{transform:scale(1.05)}
.pl{position:relative;transition:background .25s,color .25s,transform .25s}
.pl:not(.on):hover{color:#FFC800;transform:translateY(-1px)}
.pl:not(.on)::after{content:"";position:absolute;left:50%;bottom:4px;width:4px;height:4px;margin-left:-2px;border-radius:50%;background:#FFC800;opacity:0;transform:scale(0);transition:opacity .25s,transform .25s}
.pl:not(.on):hover::after{opacity:1;transform:scale(1)}
.pl.on{box-shadow:0 6px 18px -8px rgba(255,200,0,.7)}
.icon-b{transition:background .25s,border-color .25s,color .25s,transform .3s cubic-bezier(.2,.7,.2,1)}
.icon-b:hover{border-color:#FFC800;color:#FFC800;background:rgba(255,200,0,.1);transform:translateY(-1px)}
.icon-b svg{transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.icon-b[aria-pressed]:hover svg{transform:rotate(40deg)}
.ib.trk{gap:12px;padding:5px 6px 5px 24px;padding-inline-start:6px;padding-inline-end:24px;min-width:158px;min-height:46px;box-sizing:border-box;justify-content:flex-start;line-height:1;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.05);font-weight:600;transition:background .3s,border-color .3s,transform .3s,box-shadow .3s,color .3s}
.ib.trk:hover{background:rgba(255,200,0,.12);border-color:rgba(255,200,0,.6);color:#FFC800;transform:translateY(-1px);box-shadow:0 10px 24px -12px rgba(255,200,0,.6)}
.ib.trk .t{flex:1;text-align:center;font-size:15px;line-height:1}
.ib.trk span.c{position:relative;width:34px;height:34px;background:rgba(255,200,0,.14);border-color:rgba(255,200,0,.45);color:#FFC800}
.ib.trk span.c::after{content:"";position:absolute;top:1px;right:1px;width:8px;height:8px;border-radius:50%;background:#25A55F;border:1.5px solid #2B4944;animation:ping 2s ease-out infinite}
.ib.trk:hover span.c svg{animation:wig .5s ease}
.cta1{transition:transform .3s,box-shadow .3s}
.cta1:hover{transform:translateY(-1px);box-shadow:0 12px 28px -10px rgba(255,200,0,.75)}
.capsule a:focus-visible,.capsule button:focus-visible{outline:2px solid #FFC800;outline-offset:3px}
.mbtn{display:none !important}
@keyframes nodepulse{0%{box-shadow:0 0 0 0 rgba(255,200,0,.6),0 0 30px rgba(255,200,0,.6)}100%{box-shadow:0 0 0 22px rgba(255,200,0,0),0 0 30px rgba(255,200,0,.6)}}
.node{transition:transform .3s,background .3s,color .3s}.node:hover{transform:scale(1.08)}
.node-on{animation:nodepulse 2s ease-out infinite}
@keyframes drawer{from{opacity:0;transform:translateX(-24px)}to{opacity:1;transform:none}}
.drawer{animation:drawer .5s cubic-bezier(.2,.7,.2,1) both}
@supports (animation-timeline: view()){.rv{animation:up linear both;animation-timeline:view();animation-range:entry 0% entry 45%}}
@media (max-width: 1280px){.hnav{display:none !important}.mbtn{display:inline-flex !important}.megap{display:none !important}}
@media (max-width: 640px){.hwrap{padding:0 12px !important}h1{font-size:44px !important}h2{font-size:30px !important}section{padding-left:16px !important;padding-right:16px !important}.ib{display:none}.cta1 .t2{display:none}.capsule{padding:6px 10px 6px 6px}.hv{min-height:320px !important;zoom:.78}.ring{zoom:.64}}
@media (max-width: 640px){
.hero{padding-top:122px !important;padding-bottom:36px !important}
section:not(.hero){padding-bottom:64px !important}
.hv{display:none !important}
.hero .d4{flex-direction:column;align-items:stretch}.hero .d4 a{justify-content:center}
.glass{padding:24px 22px !important}
a.wa{width:50px !important;height:50px !important;left:14px !important;bottom:14px !important}
a.wa svg{width:24px;height:24px}
[role=note]{font-size:11px !important;padding:6px 12px !important;line-height:1.6 !important}
footer{padding:48px 16px 24px !important}
footer > div:first-child{gap:30px !important}
.getp{padding:32px 22px !important;border-radius:28px 28px 28px 64px !important}
.side{border-radius:28px 28px 28px 64px !important;padding:28px 22px !important}
.valrow{flex-wrap:wrap;gap:4px 14px !important;padding:20px 0 !important}.valrow h3{flex:1 1 auto !important;font-size:24px !important}.valrow p{flex:1 1 100% !important;font-size:16px !important}
.dline{display:none}
.stepsbar{grid-template-columns:repeat(4,minmax(0,1fr)) !important;gap:6px !important}
.stepsbar li{flex-direction:column;padding:10px 4px !important;text-align:center;gap:6px !important}
.stepsbar li > span:last-child > span:first-child{display:none}
.stepsbar li > span:last-child > span:last-child{font-size:12px;line-height:1.4}
.eyebrow i{width:28px}
p{overflow-wrap:anywhere}
h1{line-height:1.2 !important}
h2{line-height:1.35 !important}
h3{line-height:1.45}
section p{font-size:16px !important;line-height:1.9 !important}
.rv[style*="space-between"] > div{flex:1 1 100%;min-width:0}
#services,#story{padding-top:56px !important}
.mwhy{display:block !important}.dwhy{display:none !important}
.jcard{padding:26px 20px !important;border-radius:28px !important}
.jcard ol{gap:22px !important}
.step{display:grid !important;grid-template-columns:68px 1fr;column-gap:14px;row-gap:2px;align-items:start;padding:0 !important}
.step > div:first-child{grid-row:1 / 4}
.step .dot{width:52px !important;height:52px !important}
.step h3{font-size:20px !important}
.step p{max-width:none !important}
.vq h3{font-size:26px !important}
}
@media (prefers-reduced-motion: reduce){*{animation:none !important;transition:none !important}}
'''

HELMET = ('<helmet>\n<link rel="preconnect" href="https://fonts.googleapis.com">\n'
          '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&amp;family=IBM+Plex+Sans:wght@300;400;500;600&amp;display=swap">\n'
          '<style>' + HEAD_CSS + '%%EXTRA%%</style>\n</helmet>')

NOTICE = '''<sc-if value="{{notice}}" hint-placeholder-val="{{ true }}">
<div role="note" style="position: relative; z-index: 41; background: #223B37; color: #FFC800; padding: 8px 24px; text-align: center; font-size: 13px; line-height: 1.7">تصميم أولي للعرض فقط — جميع الحقوق محفوظة © 2026 للمهندس عدنان البنا. يُمنع نسخ هذا التصميم أو استخدامه أو تنفيذه لدى أي جهة أخرى دون إذن كتابي مسبق.</div>
</sc-if>'''

def mega():
    cols = []
    for t in TRACKS:
        subs = ''.join(f'<a class="sub" href="{t["href"]}"><i></i>{s}</a>' for s in t['subs'][:4])
        more = len(t['subs']) - 4
        cols.append(f'''<div class="tcol">
<a class="tt" href="{t['href']}"><span class="icb">{svg(ICONS[t['k']], 22, '#FFC800', 1.8)}</span>{t['title']}</a>
<p style="margin: 12px 0 10px; font-size: 14px; line-height: 1.8; color: #4A5E5A">{t['short']}</p>
{subs}
<a href="{t['href']}" style="display: inline-flex; align-items: center; gap: 6px; margin-top: 10px; font-size: 14px; font-weight: 700; color: #A84F00; text-decoration: none">كل الخدمات (+{more}){svg(ARROW, 15)}</a>
</div>''')
    return ('<sc-if value="{{mega}}" hint-placeholder-val="{{ false }}">\n'
            '<div class="drop megap" role="region" aria-label="قائمة الخدمات" style="position: absolute; top: calc(100% + 12px); right: 0; left: 0; background: #F7F2EB; border-radius: 32px 32px 32px 96px; padding: 30px; box-shadow: 0 40px 80px -30px rgba(0,0,0,0.55); display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)) 290px; gap: 26px">\n'
            + ''.join(cols) +
            f'''<div style="background: #2B4944; color: #FFFFFF; border-radius: 24px 24px 24px 72px; padding: 26px; position: relative; overflow: hidden">
<svg class="spin" style="position: absolute; left: -90px; bottom: -90px; width: 260px; height: 260px; opacity: .2" viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="#FFC800"><circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="66"/><circle cx="100" cy="100" r="36"/></g></svg>
<div style="position: relative">
<div style="font-size: 13px; color: #FFC800; font-weight: 600">جهة واحدة</div>
<div style="margin-top: 10px; font-size: 21px; font-weight: 700; line-height: 1.5">لست متأكدًا من الخدمة المناسبة؟</div>
<p style="margin: 10px 0 18px; font-size: 14px; line-height: 1.8; color: #D3E0DC">اطلب استشارة أولى، ونوجّه طلبك للمختص في الإدارة أو القانون أو المال.</p>
<a class="btn btn-y" href="Booking.dc.html" style="display: inline-flex; background: #FFC800; color: #2B4944; text-decoration: none; font-weight: 700; padding: 11px 20px; border-radius: 999px; font-size: 14px">اطلب استشارة</a>
</div>
</div>
</div>
</sc-if>''')

def sheet(active):
    def row(h, t, sub=False):
        on = h == active
        cls = 'dl2 sub2' if sub else 'dl2'
        return f'<a class="{cls}{" on" if on else ""}" href="{h}"{" aria-current=\"page\"" if on else ""}>{t}{svg(ARROW, 16)}</a>'
    items = row('Main.dc.html', 'الرئيسية') + row('About.dc.html', 'من نحن') + row('Services.dc.html', 'خدماتنا')
    items += ''.join(row(t['href'], t['title'], True) for t in TRACKS)
    items += row('Careers.dc.html', 'انضم إلينا') + row('Contact.dc.html', 'تواصل معنا') + row('Track.dc.html', 'تابع طلبك')
    return f'''<sc-if value="{{{{menu}}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="scrim" onClick="{{{{toggleMenu}}}}" aria-hidden="true"></div>
<nav class="drawer2" role="dialog" aria-modal="true" aria-label="القائمة">
<div style="display: flex; align-items: center; justify-content: space-between; padding: 6px 4px 18px; border-bottom: 1px solid rgba(255,255,255,.12)">
{logo(100)}
<button type="button" class="icon-b" onClick="{{{{toggleMenu}}}}" aria-label="إغلاق القائمة">{svg(CLOSE, 18)}</button>
</div>
<div style="flex: 1; overflow-y: auto; padding: 8px 0">{items}</div>
<div style="display: flex; flex-direction: column; gap: 10px; padding-top: 16px; border-top: 1px solid rgba(255,255,255,.12)">
<a class="btn btn-y" href="Booking.dc.html" style="display: flex; justify-content: center; align-items: center; gap: 10px; background: #FFC800; color: #2B4944; text-decoration: none; font-weight: 700; padding: 15px; border-radius: 999px; font-size: 16px">اطلب استشارة{svg(ARROW, 18)}</a>
<a class="langsw2" href="{en_href(active)}" hreflang="en" lang="en" style="display: flex; justify-content: center; align-items: center; gap: 10px; color: #FFFFFF; border: 1px solid rgba(255,255,255,.25); font-weight: 600; padding: 13px; border-radius: 999px; font-size: 15px; text-decoration: none">English</a>
<button type="button" onClick="{{{{toggleTheme}}}}" style="display: flex; justify-content: center; align-items: center; gap: 10px; background: transparent; color: #FFFFFF; border: 1px solid rgba(255,255,255,.25); font-family: inherit; font-weight: 600; padding: 13px; border-radius: 999px; font-size: 15px; cursor: pointer"><sc-if value="{{{{isLight}}}}" hint-placeholder-val="{{{{ true }}}}">{svg(MOON, 17)}الوضع الداكن</sc-if><sc-if value="{{{{isDark}}}}" hint-placeholder-val="{{{{ false }}}}">{svg(SUN, 17)}الوضع الساطع</sc-if></button>
</div>
</nav>
</sc-if>'''

EN_PAGES = ['Main', 'About', 'Services', 'Service-Management', 'Service-Legal', 'Service-Accounting', 'Booking', 'Careers', 'Contact', 'Track']
def en_href(active):
    b = active.replace('.dc.html', '')
    return (b if b in EN_PAGES else 'Main') + '-EN.dc.html'

def header(active):
    nav = [('Main.dc.html', 'الرئيسية'), ('About.dc.html', 'من نحن'), (None, 'خدماتنا'), ('Careers.dc.html', 'انضم إلينا'), ('Contact.dc.html', 'تواصل معنا')]
    svc_on = active in (M, L, A, 'Services.dc.html')
    parts = []
    for h, t in nav:
        if h is None:
            cls = 'pl on' if svc_on else 'pl'
            parts.append(f'<button type="button" class="{cls}" onClick="{{{{toggleMega}}}}" aria-expanded="{{{{megaExp}}}}">{t}{svg(CHEV, 16, style="transform: rotate({{chev}}deg)")}</button>')
        else:
            on = h == active
            parts.append(f'<a class="pl{" on" if on else ""}" href="{h}"{" aria-current=\"page\"" if on else ""}>{t}</a>')
    return f'''<div class="hwrap" style="position: sticky; top: 0; z-index: 70; height: 0; padding: 0 24px">
<div style="max-width: 1240px; margin: 0 auto; position: relative; top: 18px">
<header class="capsule">
<a href="Main.dc.html" aria-label="أفكار الريادة — الرئيسية" style="display: flex; align-items: center; padding-inline-start: 10px">{logo(108)}</a>
<nav class="hnav" aria-label="القائمة الرئيسية" style="display: flex; gap: 2px; background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.08); border-radius: 999px; padding: 5px">
{''.join(parts)}
</nav>
<div style="display: flex; align-items: center; gap: 6px">
<a class="icon-b langsw" href="{en_href(active)}" hreflang="en" lang="en" aria-label="English" title="English">EN</a>
<button type="button" class="icon-b" onClick="{{{{toggleTheme}}}}" aria-pressed="{{{{lightPressed}}}}" aria-label="{{{{themeLabel}}}}" title="{{{{themeLabel}}}}"><sc-if value="{{{{isLight}}}}" hint-placeholder-val="{{{{ true }}}}">{svg(MOON, 17)}</sc-if><sc-if value="{{{{isDark}}}}" hint-placeholder-val="{{{{ false }}}}">{svg(SUN, 17)}</sc-if></button>
<a class="ib trk" href="Track.dc.html" aria-label="تابع طلبك"><span class="c">{svg(PHONE, 17)}</span><span class="t">تابع طلبك</span></a>
<a class="cta1 btn-y" href="Booking.dc.html"><span class="t2">اطلب استشارة</span><span class="c">{svg(ARROW, 17)}</span></a>
<button type="button" class="icon-b mbtn" onClick="{{{{toggleMenu}}}}" aria-expanded="{{{{menuExp}}}}" aria-label="القائمة"><sc-if value="{{{{menu}}}}" hint-placeholder-val="{{{{ false }}}}">{svg(CLOSE, 18)}</sc-if><sc-if value="{{{{noMenu}}}}" hint-placeholder-val="{{{{ true }}}}">{svg(BURGER, 18)}</sc-if></button>
</div>
</header>
{mega()}
{sheet(active)}
</div>
</div>'''

SOCIAL = [('إنستقرام', 'https://www.instagram.com/armc_sa'), ('لينكدإن', 'https://www.linkedin.com/company/%D8%B4%D8%B1%D9%83%D8%A9-%D8%A3%D9%81%D9%83%D8%A7%D8%B1-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%AF%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%B4%D8%A7%D8%B1%D8%A7%D8%AA-%D8%A7%D9%84%D8%A5%D8%AF%D8%A7%D8%B1%D9%8A%D8%A9'), ('تيك توك', 'https://www.tiktok.com/@armc_sa')]

SOCIAL_ICON = {'إنستقرام': 'instagram', 'لينكدإن': 'linkedin-in', 'تيك توك': 'tiktok'}
FA_BRANDS = 'https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.5.1/svgs/brands/'

def social_links(color='var(--fg3)', border='rgba(var(--ln),0.22)'):
    out = []
    for n, u in SOCIAL:
        ic = FA_BRANDS + SOCIAL_ICON[n] + '.svg'
        out.append(f'<a class="soc" href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}" style="color: {color}; border: 1px solid {border}"><span class="soc-ic" aria-hidden="true" style="-webkit-mask-image: url({ic}); mask-image: url({ic})"></span></a>')
    return ''.join(out)

def footer():
    svc = ''.join(f'<a class="navl" href="{t["href"]}" style="color: var(--fg3); text-decoration: none">{t["title"]}</a>' for t in TRACKS)
    return f'''<footer class="keepdark" style="position: relative; background: #223B37; color: var(--fg3); padding: 72px 24px 32px; border-top: 1px solid rgba(var(--ln),0.08)">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 48px">
<div style="flex: 1 1 300px; min-width: 0">
{logo(140, var=True)}
<p style="margin: 18px 0 0; line-height: 1.9; max-width: 340px">أفكار الريادة للاستشارات — شريك واحد يفهم الإدارة والقانون والمال، للأفراد والمنشآت.</p>
</div>
<div style="flex: 0 1 170px"><h3 style="margin: 0 0 16px; color: var(--acc); font-size: 16px">روابط</h3><div style="display: flex; flex-direction: column; gap: 10px"><a class="navl" href="About.dc.html" style="color: var(--fg3); text-decoration: none">من نحن</a><a class="navl" href="Services.dc.html" style="color: var(--fg3); text-decoration: none">خدماتنا</a><a class="navl" href="Booking.dc.html" style="color: var(--fg3); text-decoration: none">اطلب استشارة</a><a class="navl" href="Track.dc.html" style="color: var(--fg3); text-decoration: none">تابع طلبك</a><a class="navl" href="Careers.dc.html" style="color: var(--fg3); text-decoration: none">انضم إلينا</a><a class="navl" href="Contact.dc.html" style="color: var(--fg3); text-decoration: none">تواصل معنا</a></div></div>
<div style="flex: 0 1 230px"><h3 style="margin: 0 0 16px; color: var(--acc); font-size: 16px">الخدمات</h3><div style="display: flex; flex-direction: column; gap: 10px">{svc}</div></div>
<div style="flex: 0 1 220px"><h3 style="margin: 0 0 16px; color: var(--acc); font-size: 16px">تواصل</h3><div style="display: flex; flex-direction: column; gap: 10px"><span><a href="tel:+966126557000" dir="ltr" style="color: inherit; text-decoration: none; unicode-bidi: isolate"><bdo dir="ltr">+966 12 655 7000</bdo></a></span><span><a href="mailto:info@armc.com.sa" dir="ltr" style="color: inherit; text-decoration: none; unicode-bidi: isolate">info@armc.com.sa</a></span><a class="navl" href="https://www.google.com/maps/search/?api=1&amp;query=7039+King+Abdulaziz+Road+Al+Basatin+Jeddah+Saudi+Arabia" target="_blank" rel="noopener" style="color: var(--fg3); text-decoration: none; line-height: 1.8">حي البساتين – طريق الملك عبدالعزيز<br>جدة، المملكة العربية السعودية</a><span>ساعات العمل: 9 صباحًا – 3 مساءً</span><div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 6px">{social_links()}</div></div></div>
</div>
<div style="max-width: 1240px; margin: 56px auto 0; padding-top: 22px; border-top: 1px solid rgba(var(--ln),0.08); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; font-size: 14px">
<span>© 2026 أفكار الريادة للاستشارات. جميع الحقوق محفوظة.</span><span>السجل التجاري: <bdo dir="ltr">7031908598</bdo> · الرقم الضريبي: <bdo dir="ltr">311474978900003</bdo></span>
</div>
</footer>'''

WA = f'''<a class="wa" href="Contact.dc.html" aria-label="تواصل عبر واتساب" style="position: fixed; left: 24px; bottom: 24px; width: 60px; height: 60px; border-radius: 50%; background: #25A55F; display: flex; align-items: center; justify-content: center; box-shadow: 0 12px 28px rgba(0,0,0,0.35); z-index: 50">
<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{WAI}<path d="M9 9.5c.3 2.3 2.2 4.2 4.5 4.5l1-1.2 1.8.8"/></svg>
</a>'''

BASE_STATE = "light: false, mega: false, menu: false"
BASE_VALS = '''notice: !window.ARMC_API && (this.props.notice ?? true),
      isLight: this.state.light, isDark: !this.state.light, themeCls: this.state.light ? 'light' : '',
      lightPressed: this.state.light ? 'true' : 'false',
      themeLabel: this.state.light ? 'التبديل إلى الوضع الداكن' : 'التبديل إلى الوضع الساطع',
      toggleTheme: () => this.setState({ light: !this.state.light }),
      mega: this.state.mega, megaExp: this.state.mega ? 'true' : 'false', chev: this.state.mega ? 180 : 0,
      toggleMega: () => this.setState({ mega: !this.state.mega, menu: false }),
      menu: this.state.menu, noMenu: !this.state.menu, menuExp: this.state.menu ? 'true' : 'false',
      toggleMenu: () => this.setState({ menu: !this.state.menu, mega: false }),'''

def page(title, active, body, extra_css='', state='', vals='', height=3600, pre='', mount=''):
    st = BASE_STATE + (', ' + state if state else '')
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{HELMET.replace('%%EXTRA%%', extra_css)}
<div dir="rtl" class="th {{{{themeCls}}}}" style="font-family: 'IBM Plex Sans Arabic', 'IBM Plex Sans', sans-serif; color: var(--fg); background: var(--bg); min-height: 100vh; position: relative; overflow-x: clip">
<div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none; opacity: var(--tex); background: repeating-radial-gradient(circle at 30% 20%, rgba(var(--ln),0.025) 0 1px, transparent 1px 3px)"></div>
{NOTICE}
{header(active)}
{body}
{footer()}
{WA}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"notice":{{"editor":"boolean","default":true}},"$preview":{{"width":1440,"height":{height}}}}}'>
class Component extends DCLogic {{
  constructor(props) {{
    super(props);
    this.state = {{ {st} }};
  }}
  componentDidMount() {{
    {mount}
  }}
  renderVals() {{
    {pre}
    return {{
      {BASE_VALS}
      {vals}
    }};
  }}
}}
</script>
</body>
</html>
'''

def eyebrow(n, t):
    return ''

def hero_inner(kicker, h1, lead, buttons, visual, pad='190px 24px 110px'):
    return f'''<section class="hero" style="position: relative; padding: {pad}; overflow: hidden">
<div class="glow" aria-hidden="true" style="position: absolute; left: 6%; top: 60px; width: 620px; height: 620px; border-radius: 50%; opacity: var(--glow); background: radial-gradient(circle, rgba(255,200,0,0.28) 0%, rgba(255,200,0,0.08) 40%, transparent 70%)"></div>
<svg class="spin" aria-hidden="true" style="position: absolute; left: 4%; top: 0; width: 700px; height: 700px; opacity: 0.18" viewBox="0 0 700 700"><g fill="none" stroke="#FFC800" stroke-width="1"><circle cx="350" cy="350" r="340"/><circle cx="350" cy="350" r="260"/><circle cx="350" cy="350" r="180"/></g><circle cx="350" cy="10" r="5" fill="#FFC800"/><circle cx="610" cy="350" r="4" fill="#FFC800"/></svg>
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; align-items: center; gap: 48px; position: relative">
<div style="flex: 1.4 1 520px; min-width: 0">
<p class="up d1" style="margin: 0 0 26px; font-size: 15px; color: var(--acc); font-weight: 600; display: inline-flex; align-items: center; gap: 10px"><span style="width: 8px; height: 8px; border-radius: 50%; background: #FFC800; box-shadow: 0 0 12px #FFC800"></span>{kicker}</p>
<h1 class="up d2" style="margin: 0; font-size: 80px; line-height: 1.15; font-weight: 700; letter-spacing: -1px">{h1}</h1>
<p class="up d3" style="margin: 30px 0 0; font-size: 20px; line-height: 1.9; color: var(--fg2); max-width: 600px">{lead}</p>
{buttons}
</div>
{visual}
</div>
</section>'''

def btn_y(href, t, big=True):
    return f'<a class="btn btn-y" href="{href}" style="background: #FFC800; color: #2B4944; text-decoration: none; font-weight: 700; padding: {"18px 34px" if big else "13px 24px"}; border-radius: 999px; font-size: {17 if big else 15}px; box-shadow: 0 0 40px rgba(255,200,0,0.3); display: inline-flex; align-items: center; gap: 10px">{t}{svg(ARROW, 18, sw=2.2)}</a>'
def btn_o(href, t):
    return f'<a class="btn" href="{href}" style="color: var(--fg); text-decoration: none; font-weight: 500; padding: 17px 30px; border-radius: 999px; font-size: 17px; border: 1px solid rgba(var(--ln),0.3); background: rgba(var(--ln),0.04); display: inline-flex; align-items: center; justify-content: center; text-align: center">{t}</a>'

def mark_visual(chips):
    pos = ['top: 34px; right: 10px', 'bottom: 70px; right: 0', 'top: 120px; left: 0']
    cs = ''.join(f'<span style="position: absolute; {p}; background: rgba(var(--ln),0.07); border: 1px solid rgba(var(--ln),0.14); backdrop-filter: blur(10px); border-radius: 999px; padding: 8px 16px; font-size: 15px; color: var(--fg2)">{c}</span>' for p, c in zip(pos, chips))
    return f'''<div class="up d3 hv" style="flex: 1 1 380px; min-width: 0; display: flex; align-items: center; justify-content: center; min-height: 440px; position: relative">
<div aria-hidden="true" style="position: absolute; width: 360px; height: 360px; border-radius: 50%; border: 1px solid rgba(255,200,0,0.25); box-shadow: inset 0 0 80px rgba(255,200,0,0.12), 0 0 120px rgba(255,200,0,0.12)"></div>
<div aria-hidden="true" style="position: absolute; width: 250px; height: 250px; border-radius: 50%; border: 1px solid rgba(var(--ln),0.12); background: radial-gradient(circle, rgba(255,200,0,0.14), transparent 70%)"></div>
<svg class="breathe" style="position: relative; width: 230px; height: 144px" viewBox="{MARK_VB}" aria-hidden="true">{MARK}</svg>
{cs}
</div>'''

def cta(h2a, h2b, lead, primary=('Booking.dc.html', 'اطلب استشارة'), secondary=None):
    sec = btn_o(*secondary) if secondary else ''
    return f'''<section class="armc-cta" style="position: relative; padding: 40px 24px 130px; overflow: hidden; text-align: center">
<div class="glow" aria-hidden="true" style="position: absolute; left: 50%; top: 50%; width: 900px; height: 500px; margin: -250px 0 0 -450px; border-radius: 50%; opacity: var(--glow); background: radial-gradient(ellipse, rgba(255,200,0,0.2), transparent 65%)"></div>
<div class="rv" style="position: relative; max-width: 900px; margin: 0 auto">
<h2 style="margin: 0; font-size: 64px; line-height: 1.2; font-weight: 700">{h2a}<br><span style="color: var(--acc); text-shadow: var(--tglow)">{h2b}</span></h2>
<p style="margin: 24px 0 0; color: var(--fg3); font-size: 19px">{lead}</p>
<div style="display: flex; flex-wrap: wrap; gap: 14px; justify-content: center; margin-top: 36px">{btn_y(*primary)}{sec}</div>
</div>
</section>'''

def section_head(n, eb, h2, side=None, center=False):
    sp = f'<p style="margin: 0; max-width: 420px; font-size: 18px; line-height: 1.9; color: var(--fg3)">{side}</p>' if side else ''
    return f'''<div class="rv" style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 24px; align-items: flex-end; margin-bottom: 52px">
<div><h2 style="margin: 0; font-size: 50px; line-height: 1.25">{h2}</h2></div>
{sp}
</div>'''

PRE_HOME = r'''const defs = %%DEFS%%;
    const N = defs.length, cur = this.state.stage;
    const nodes = defs.map((d, i) => {
      const a = i * 2 * Math.PI / N, l = Math.round(280 + 220 * Math.sin(a) - 36), t = Math.round(280 - 220 * Math.cos(a) - 36);
      const on = i === cur, done = i < cur;
      return {
        num: String(i + 1), i0: i === 0, i1: i === 1, i2: i === 2, i3: i === 3, title: d.title, aria: 'السبب ' + (i + 1) + ': ' + d.title, pressed: on ? 'true' : 'false',
        cls: on ? 'node-on' : '', left: l, top: t, labelLeft: l - 24, labelTop: t + 80,
        bg: on ? '#FFC800' : (done ? 'rgba(255,200,0,0.18)' : 'rgba(var(--ln),0.06)'),
        fg: on ? '#2B4944' : (done ? 'var(--acc)' : 'var(--fg)'),
        border: on ? '#FFC800' : (done ? 'rgba(255,200,0,0.6)' : 'rgba(var(--ln),0.25)'),
        labelColor: on ? 'var(--acc)' : 'var(--fg3)',
        pick: () => this.setState({ stage: i })
      };
    });'''
def home_defs():
    d = [dict(title='جهة واحدة', desc='بدل التنقل بين مكاتب منفصلة للإدارة والقانون والمحاسبة.'),
         dict(title='فهم السوق المحلي', desc='خبرة بالأنظمة واللوائح السعودية.'),
         dict(title='أتمتة الإجراءات', desc='نطوّر إجراءاتك ونربطها بالأنظمة الرقمية حتى توفّر الوقت والجهد.'),
         dict(title='متابعة مستمرة', desc='نبقى معك بعد التسليم، لا تقرير وانتهى.')]
    return json.dumps(d, ensure_ascii=False)

# ---------------------------------------------------------------- HOME
def home():
    hero = hero_inner(
        'أفكار الريادة للاستشارات',
        'قرارات أوضح،<br><span style="color: var(--fg3); font-weight: 300">حقوق محفوظة،</span><br><span style="color: var(--acc); text-shadow: var(--tglow)">حسابات منضبطة.</span>',
        'نساعد المنشآت على تنظيم أعمالها وضبط حساباتها والتزاماتها الضريبية، ونحمي حقوق الأفراد والمنشآت قانونيًا، مع فريق واحد يرى الصورة كاملة.',
        f'<div class="up d4" style="display: flex; flex-wrap: wrap; gap: 14px; margin-top: 40px">{btn_y("Booking.dc.html", "اطلب استشارة")}{btn_o("#services", "تعرّف على خدماتنا")}</div>',
        mark_visual(['الإدارة', 'القانون', 'المال']))

    stats = '''<sc-if value="{{showStats}}" hint-placeholder-val="{{ true }}">
<section style="position: relative; padding: 0 24px 30px">
<div class="rv" style="max-width: 1240px; margin: 0 auto; position: relative">
<span style="position: absolute; top: -12px; right: 24px; z-index: 1; background: var(--bg); color: var(--acc); border: 1px dashed var(--acc); border-radius: 999px; padding: 3px 12px; font-size: 12px; font-weight: 600">يُفعّل بعد جمع البيانات</span>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1px; background: rgba(var(--ln),0.1); border: 1px dashed rgba(var(--ln),0.25); border-radius: 24px; overflow: hidden">
''' + ''.join(f'<div style="background: var(--bg3); padding: 28px; text-align: center"><p style="margin: 0; font-family: \'IBM Plex Sans\', sans-serif; font-size: 44px; font-weight: 300; color: var(--acc); text-shadow: var(--tglow2)"><span dir="ltr">+[1]</span></p><p style="margin: 6px 0 0; font-size: 16px; color: var(--fg2)">{t}</p></div>' for t in ['سنوات خبرة', 'عميل', 'مشروع', 'مستشار متخصص']) + '''
</div>
</div>
</section>
</sc-if>'''

    cards = ''.join(f'''<a class="glass rv" href="{t['href']}" style="text-decoration: none; color: var(--fg); background: var(--card); border: 1px solid rgba(var(--ln),0.12); border-radius: 28px; padding: 36px 32px; display: flex; flex-direction: column; gap: 16px; backdrop-filter: blur(8px)">
<div style="display: flex; justify-content: space-between; align-items: center"><span></span><span class="icb">{svg(ICONS[t['k']], 22, '#FFC800', 1.8)}</span></div>
<h3 style="margin: 0; font-size: 26px">{t['title']}</h3>
<p style="margin: 0; color: var(--fg3); line-height: 1.9; font-size: 17px">{t['desc']}</p>
<span style="margin-top: auto; color: var(--acc); font-weight: 700; display: inline-flex; align-items: center; gap: 6px">استكشف الخدمة{svg(ARROW, 16)}</span>
</a>''' for i, t in enumerate(TRACKS))
    services = f'''<section id="services" style="position: relative; padding: 90px 24px 110px; scroll-margin-top: 90px">
<div style="max-width: 1240px; margin: 0 auto">
<div class="rv" style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 20px; margin-bottom: 48px">
<div><h2 style="margin: 0; font-size: 50px; line-height: 1.25">كل ما تحتاجه <span style="color: var(--acc)">في مكان واحد.</span></h2></div>
<a class="btn" href="Services.dc.html" style="color: var(--fg); text-decoration: none; border: 1px solid rgba(var(--ln),0.3); border-radius: 999px; padding: 13px 24px; font-weight: 600">كل الخدمات ←</a>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 22px">{cards}</div>
</div>
</section>'''

    why_items = [('جهة واحدة', 'بدل التنقل بين مكاتب منفصلة للإدارة والقانون والمحاسبة.', '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/>'),
                 ('فهم السوق المحلي', 'خبرة بالأنظمة واللوائح السعودية.', '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
                 ('أتمتة الإجراءات', 'نطوّر إجراءاتك ونربطها بالأنظمة الرقمية حتى توفّر الوقت والجهد.', '<path d="M4 12a8 8 0 0 1 13.7-5.7L20 8"/><path d="M20 4v4h-4"/><path d="M20 12a8 8 0 0 1-13.7 5.7L4 16"/><path d="M4 20v-4h4"/>'),
                 ('متابعة مستمرة', 'نبقى معك بعد التسليم، لا تقرير وانتهى.', '<path d="M3 12h4l3-8 4 16 3-8h4"/>')]
    why_cards = ''.join(f'''<div class="glass rv" style="background: var(--card); border: 1px solid rgba(var(--ln),0.1); border-radius: 24px; padding: 30px 28px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: center; justify-content: space-between"><span style="width: 52px; height: 52px; border-radius: 16px; background: rgba(255,200,0,0.12); border: 1px solid rgba(255,200,0,0.35); display: inline-flex; align-items: center; justify-content: center">{svg(p, 24, 'var(--acc)', 1.8, 'stroke: var(--acc)')}</span></div>
<h3 style="margin: 0; font-size: 22px">{t}</h3><p style="margin: 0; color: var(--fg3); line-height: 1.85; font-size: 16px">{d}</p></div>''' for i, (t, d, p) in enumerate(why_items))
    why = f'''<section class="mwhy" style="display: none; position: relative; padding: 0 24px 120px">
<div style="max-width: 1240px; margin: 0 auto">
{section_head('02', 'لماذا نحن', 'لماذا تختار ' + title_logo('m') + '؟', 'لأن القرار الإداري له أثر قانوني، والالتزام القانوني له أثر مالي — ونحن نرى الصورة كاملة.')}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 18px">{why_cards}</div>
</div>
</section>'''

    steps = [('تحكي لنا', 'في جلسة أولى تشاركنا احتياجك، فردًا كنت أو منشأة.', WAI),
             ('تحصل على تشخيص', 'نوضّح لك الفجوات الإدارية أو القانونية أو المالية وأولويات معالجتها.', '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/><path d="M8 11h6M11 8v6"/>'),
             ('تستلم خطة', 'خطة عمل واضحة بمخرجات ومواعيد، ثم نبدأ التنفيذ.', '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>'),
             ('نبقى معك', 'متابعة دورية للنتائج حتى تطمئن أن كل شيء يسير كما يجب.', '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>')]
    st_html = ''.join(f'''<li class="step" style="position: relative; display: flex; flex-direction: column; gap: 14px; padding: 6px 4px">
<div style="display: flex; align-items: center; gap: 12px">
<span class="dot" style="width: 64px; height: 64px; flex: none; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; background: {'#2B4944' if i < 3 else '#FFC800'}; color: {'#FFC800' if i < 3 else '#2B4944'}; border: 8px solid var(--soft); box-sizing: content-box; position: relative; z-index: 1">{svg(p, 24, 'currentColor', 1.9)}</span>
{'<span class="dline" aria-hidden="true" style="flex: 1; min-width: 20px"></span>' if i < 3 else ''}
</div>
<p style="margin: 6px 0 0; font-family: 'IBM Plex Sans', sans-serif; font-size: 13px; color: var(--acc); font-weight: 600; letter-spacing: 1px">الخطوة 0{i+1}</p>
<h3 style="margin: 0; font-size: 23px">{t}</h3>
<p style="margin: 0; color: var(--fg3); line-height: 1.85; font-size: 16px; max-width: 260px">{d}</p>
</li>''' for i, (t, d, p) in enumerate(steps))
    chips = ''.join(f'<span style="font-size: 14px; border: 1px solid rgba(var(--ln),0.2); border-radius: 999px; padding: 7px 16px; color: var(--fg3)">{c}</span>' for c in ['للأفراد والمنشآت', 'تشخيص قبل التنفيذ', 'مخرجات ومواعيد واضحة', 'متابعة دورية بعد التسليم'])
    journey = f'''<section id="journey" style="position: relative; padding: 0 24px 120px">
<div style="max-width: 1240px; margin: 0 auto">
<div class="rv" style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 24px; align-items: flex-end; margin-bottom: 52px">
<div><h2 style="margin: 0; font-size: 50px; line-height: 1.25">كيف تبدو <span style="color: var(--acc)">تجربتك معنا؟</span></h2>
<p style="margin: 16px 0 0; max-width: 620px; font-size: 18px; line-height: 1.9; color: var(--fg3)">من أول حديث حتى النتائج، تعرف دائمًا أين وصلنا وما الخطوة التالية.</p></div>
</div>
<div class="rv jcard" style="background: var(--card); border: 1px solid rgba(var(--ln),0.14); border-radius: 40px; padding: 52px 44px 40px; box-shadow: var(--shadow)">
<ol style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 28px">{st_html}</ol>
</div>
</div>
</section>'''


    loop = f"""<section id="loop" class="dwhy" style="position: relative; padding: 0 24px 120px; scroll-margin-top: 90px">
<div style="max-width: 1240px; margin: 0 auto">
<div class="rv" style="text-align: center; margin-bottom: 52px">
<h2 style="margin: 0; font-size: 50px; line-height: 1.25">لماذا تختار {title_logo('d')}؟</h2>
<p style="margin: 16px auto 0; max-width: 640px; color: var(--fg3); line-height: 1.8; font-size: 17px">لأن القرار الإداري له أثر قانوني، والالتزام القانوني له أثر مالي — ونحن نرى الصورة كاملة.</p>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 48px; align-items: center; justify-content: center">
<div class="ring" style="flex: 0 0 auto; position: relative; width: 560px; max-width: 100%; height: 560px">
<svg class="spin-r" aria-hidden="true" style="position: absolute; inset: 0; width: 560px; height: 560px" viewBox="0 0 560 560"><circle cx="280" cy="280" r="220" fill="none" stroke="rgba(255,200,0,0.4)" stroke-width="1.5" stroke-dasharray="4 10"/><circle cx="280" cy="280" r="150" fill="none" style="stroke: rgba(var(--ln),0.1)"/></svg>
<div aria-hidden="true" style="position: absolute; left: 160px; top: 160px; width: 240px; height: 240px; border-radius: 50%; background: radial-gradient(circle, rgba(255,200,0,0.22), transparent 70%)"></div>
<div style="position: absolute; left: 180px; top: 196px; width: 200px; text-align: center">
<svg style="width: 86px; height: 54px" viewBox="{MARK_VB}" aria-hidden="true">{MARK}</svg>
<p style="margin: 14px 0 0; font-size: 24px; font-weight: 700; color: var(--acc)">{{{{cur.title}}}}</p>
</div>
<sc-for list="{{{{nodes}}}}" as="n" hint-placeholder-count="7">
<button type="button" class="node {{{{n.cls}}}}" onClick="{{{{n.pick}}}}" aria-label="{{{{n.aria}}}}" aria-pressed="{{{{n.pressed}}}}" style="position: absolute; left: {{{{n.left}}}}px; top: {{{{n.top}}}}px; width: 72px; height: 72px; border-radius: 50%; cursor: pointer; font-family: 'IBM Plex Sans', sans-serif; font-size: 24px; font-weight: 600; border: 1px solid {{{{n.border}}}}; background: {{{{n.bg}}}}; color: {{{{n.fg}}}}"><sc-if value="{{{{n.i0}}}}" hint-placeholder-val="{{{{ false }}}}"><svg style="width: 28px; height: 28px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/></svg></sc-if><sc-if value="{{{{n.i1}}}}" hint-placeholder-val="{{{{ false }}}}"><svg style="width: 28px; height: 28px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></sc-if><sc-if value="{{{{n.i2}}}}" hint-placeholder-val="{{{{ false }}}}"><svg style="width: 28px; height: 28px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12a8 8 0 0 1 13.7-5.7L20 8"/><path d="M20 4v4h-4"/><path d="M20 12a8 8 0 0 1-13.7 5.7L4 16"/><path d="M4 20v-4h4"/></svg></sc-if><sc-if value="{{{{n.i3}}}}" hint-placeholder-val="{{{{ false }}}}"><svg style="width: 28px; height: 28px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg></sc-if></button>
<span aria-hidden="true" style="position: absolute; left: {{{{n.labelLeft}}}}px; top: {{{{n.labelTop}}}}px; width: 120px; text-align: center; font-size: 15px; font-weight: 600; color: {{{{n.labelColor}}}}">{{{{n.title}}}}</span>
</sc-for>
</div>
<div class="drawer" style="flex: 1 1 380px; max-width: 520px; min-width: 0; background: var(--card); border: 1px solid rgba(255,200,0,0.35); border-radius: 28px; padding: 34px; backdrop-filter: blur(12px); box-shadow: var(--shadow)">
<h3 style="margin: 0 0 12px; font-size: 30px">{{{{cur.title}}}}</h3>
<p style="margin: 0; color: var(--fg2); line-height: 1.9; font-size: 18px">{{{{cur.desc}}}}</p>
<div style="display: flex; gap: 10px; margin-top: 22px; flex-wrap: wrap">
<button type="button" onClick="{{{{prev}}}}" style="min-height: 46px; padding: 0 20px; border-radius: 999px; border: 1px solid rgba(var(--ln),0.3); background: transparent; color: var(--fg); font-family: inherit; font-size: 15px; cursor: pointer">السابق</button>
<button type="button" onClick="{{{{next}}}}" style="min-height: 46px; padding: 0 22px; border-radius: 999px; border: 0; background: #FFC800; color: #2B4944; font-family: inherit; font-weight: 700; font-size: 15px; cursor: pointer">التالي</button>
</div>
</div>
</div>
</div>
</section>"""
    end = cta('تبحث عن شريك', 'يفهم احتياجك؟', 'نسعد بالحديث معك.', secondary=('Contact.dc.html', 'تواصل معنا'))
    import svcpages
    revs = svcpages.reviews_section('أفكار الريادة', 3)
    body = '\n'.join([hero, services, loop, why, journey, revs, end])
    return page('أفكار الريادة — الرئيسية', 'Main.dc.html', body, height=5000,
                state='stage: 0', pre=PRE_HOME.replace('%%DEFS%%', home_defs()), vals="showStats: this.props.stats ?? true, nodes, cur: defs[cur], curNum: String(cur + 1), next: () => this.setState({ stage: (cur + 1) % N }), prev: () => this.setState({ stage: (cur + N - 1) % N }),")

# ---------------------------------------------------------------- ABOUT
def about():
    hero = hero_inner(
        'من نحن',
        'شريك واحد<br><span style="color: var(--fg3); font-weight: 300">يفهم الإدارة والقانون</span><br><span style="color: var(--acc); text-shadow: var(--tglow)">والمال.</span>',
        'جمعنا خبرات الإدارة والقانون والمال تحت سقف واحد، ليحصل عملاؤنا على رؤية متكاملة وحلول عملية قابلة للتطبيق.',
        f'<div class="up d4" style="display: flex; flex-wrap: wrap; gap: 14px; margin-top: 40px">{btn_y("Booking.dc.html", "اطلب استشارة")}{btn_o("#story", "قصتنا")}</div>',
        mark_visual(['الإدارة', 'القانون', 'المال']))

    story = f'''<section id="story" style="position: relative; padding: 90px 24px 110px; scroll-margin-top: 90px">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 56px; align-items: flex-start">
<div class="rv" style="flex: 1 1 380px; min-width: 0">
<h2 style="margin: 0; font-size: 46px; line-height: 1.35">القرار السليم <span style="color: var(--acc)">لا يُبنى من زاوية واحدة.</span></h2>
</div>
<div class="rv" style="flex: 1.3 1 480px; min-width: 0">
<p style="margin: 0; font-size: 21px; line-height: 2; color: var(--fg2)">أفكار الريادة شركة سعودية تأسست لتكون شريكًا موثوقًا للأفراد والمنشآت في ثلاثة مجالات مترابطة: الإدارة، والقانون، والمال.</p>
<p style="margin: 22px 0 0; font-size: 19px; line-height: 2; color: var(--fg3)">نؤمن بأن القرار السليم لا يُبنى من زاوية واحدة؛ فلكل قرار إداري أثر قانوني، ولكل التزام قانوني أثر مالي. لذلك جمعنا هذه الخبرات تحت سقف واحد، ليحصل عملاؤنا على رؤية متكاملة وحلول عملية قابلة للتطبيق.</p>
<div style="margin-top: 34px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1px; background: rgba(var(--ln),0.12); border: 1px solid rgba(var(--ln),0.12); border-radius: 22px; overflow: hidden">
{''.join(f'<div style="background: var(--bg3); padding: 20px; display: flex; flex-direction: column; gap: 10px"><span class="icb">{svg(ICONS[t["k"]], 20, "#FFC800", 1.8)}</span><span style="font-weight: 700; font-size: 17px">{n}</span></div>' for t, n in zip(TRACKS, ['الإدارة', 'القانون', 'المال']))}
</div>
</div>
</div>
</section>'''

    vm = [('رؤيتنا', 'أن نكون الشريك الاستشاري الذي يثق به الأفراد والمنشآت في المملكة لبناء أعمال منظمة ومستدامة.', '<circle cx="12" cy="12" r="3"/><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/>'),
          ('رسالتنا', 'نقدّم استشارات إدارية وخدمات قانونية ومالية وضريبية متكاملة، بمنهجية واضحة وفريق متخصص، تساعد عملاءنا على اتخاذ قرارات سليمة، وحماية حقوقهم، وتحقيق نمو مستدام.', '<path d="M22 2L11 13"/><path d="M22 2l-7 20-4-9-9-4z"/>')]
    vm_html = ''.join(f'''<div class="glass rv" style="background: var(--card); border: 1px solid rgba(var(--ln),0.12); border-radius: 32px; padding: 40px 36px; position: relative; overflow: hidden">
<svg class="spin" aria-hidden="true" style="position: absolute; left: -120px; bottom: -140px; width: 320px; height: 320px; opacity: .14" viewBox="0 0 200 200"><g fill="none" stroke="#FFC800"><circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="66"/></g></svg>
<div style="position: relative">
<span style="width: 56px; height: 56px; border-radius: 18px; background: #FFC800; color: #2B4944; display: inline-flex; align-items: center; justify-content: center; box-shadow: var(--tglow2)">{svg(p, 26, 'currentColor', 1.9)}</span>
<h3 style="margin: 22px 0 12px; font-size: 30px">{t}</h3>
<p style="margin: 0; color: var(--fg2); line-height: 2; font-size: 18px">{d}</p>
</div></div>''' for t, d, p in vm)
    vision = f'''<section style="position: relative; padding: 0 24px 110px">
<div style="max-width: 1240px; margin: 0 auto">
{section_head('02', 'رؤيتنا ورسالتنا', 'إلى أين نتجه، <span style="color: var(--acc)">وكيف نصل.</span>')}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr)); gap: 22px">{vm_html}</div>
</div>
</section>'''

    who = [('رواد الأعمال', 'من الفكرة إلى منشأة منظمة.', '<path d="M12 2c3 3 4 6 4 9l-4 4-4-4c0-3 1-6 4-9z"/><path d="M8 15l-3 3 1 3 3-1 3-3"/><circle cx="12" cy="9" r="1.5"/>'),
           ('المنشآت الصغيرة والمتوسطة', 'بناء الهيكل وضبط الحسابات والالتزامات.', '<rect x="3" y="9" width="18" height="12" rx="1.5"/><path d="M7 9V5h10v4"/><path d="M10 14h4"/>'),
           ('الشركات القائمة', 'تحسين الأداء والحوكمة والامتثال.', '<path d="M3 21h18"/><rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>'),
           ('الأفراد', 'حماية الحقوق ووضوح القرار.', '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>')]
    who_html = ''.join(f'''<div class="glass rv" style="background: var(--card); border: 1px solid rgba(var(--ln),0.1); border-radius: 24px; padding: 28px; display: flex; flex-direction: column; gap: 12px">
<span style="width: 50px; height: 50px; border-radius: 15px; background: rgba(255,200,0,0.12); border: 1px solid rgba(255,200,0,0.35); display: inline-flex; align-items: center; justify-content: center">{svg(p, 24, 'var(--acc)', 1.8, 'stroke: var(--acc)')}</span>
<h3 style="margin: 4px 0 0; font-size: 21px">{t}</h3><p style="margin: 0; color: var(--fg3); line-height: 1.8">{d}</p></div>''' for t, d, p in who)
    whos = f'''<section style="position: relative; padding: 0 24px 110px">
<div style="max-width: 1240px; margin: 0 auto">
{section_head('03', 'من نخدم', 'نعمل مع <span style="color: var(--acc)">كل من يبني أو يحمي.</span>')}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 18px">{who_html}</div>
</div>
</section>'''

    vals = [('الوضوح', 'نشرح لك الموقف والخيارات بلغة مفهومة، دون تعقيد.'),
            ('السرية', 'نتعامل مع معلوماتك وبياناتك بأعلى درجات الأمانة.'),
            ('الالتزام', 'نحترم المواعيد، ونفي بما نتفق عليه.'),
            ('التكامل', 'ننظر إلى احتياجك من كل الزوايا، لا من زاوية واحدة.')]
    vicons = ['<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
              '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><circle cx="12" cy="15.5" r="1.5"/>',
              '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
              '<circle cx="9" cy="9" r="5"/><circle cx="15" cy="9" r="5"/><circle cx="12" cy="15" r="5"/>']
    vals_html = ''.join(f'''<li class="vq rv">
<span class="vq-ic">{svg(vicons[i], 26, 'var(--acc)', 1.7, 'stroke: var(--acc)')}</span>
<h3>{t}</h3>
<p>{d}</p>
<span class="vq-bar" aria-hidden="true"></span>
</li>''' for i, (t, d) in enumerate(vals))
    values = f'''<section style="position: relative; padding: 0 24px 120px">
<style>
.vwrap{{position:relative;max-width:1240px;margin:0 auto}}
.vgrid{{position:relative;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;background:var(--card);border:1px solid rgba(var(--ln),0.14);border-radius:40px;overflow:hidden;box-shadow:var(--shadow)}}
.vgrid::before,.vgrid::after{{content:"";position:absolute;background:linear-gradient(var(--gd,90deg),transparent,rgba(255,200,0,.5),transparent);pointer-events:none;z-index:1}}
.vgrid::before{{left:6%;right:6%;top:50%;height:1px}}
.vgrid::after{{--gd:180deg;top:8%;bottom:8%;left:50%;width:1px}}
.vq{{--gx:0%;--gy:100%;position:relative;padding:52px 52px 64px;min-height:0;display:flex;flex-direction:column;gap:14px;overflow:hidden;isolation:isolate;transition:background .5s}}
.vq:nth-child(2){{--gx:100%;--gy:100%}}.vq:nth-child(3){{--gx:0%;--gy:0%}}.vq:nth-child(4){{--gx:100%;--gy:0%}}
[dir=ltr] .vq:nth-child(1){{--gx:100%}}[dir=ltr] .vq:nth-child(2){{--gx:0%}}[dir=ltr] .vq:nth-child(3){{--gx:100%}}[dir=ltr] .vq:nth-child(4){{--gx:0%}}
.vq::before{{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(circle at var(--gx) var(--gy),rgba(255,200,0,.22),transparent 62%);opacity:0;transition:opacity .5s}}
.vq:hover::before{{opacity:1}}
.vq-n{{position:absolute;inset-inline-end:34px;top:22px;font-family:'IBM Plex Sans',sans-serif;font-size:150px;font-weight:600;line-height:1;color:transparent;-webkit-text-stroke:1.2px rgba(255,200,0,.32);z-index:-1;transition:color .5s,-webkit-text-stroke-color .5s,transform .6s cubic-bezier(.2,.7,.2,1)}}
@media (min-width:861px){{.vq:nth-child(n+3) .vq-n{{top:64px}}.vq:nth-child(3) .vq-n{{inset-inline-end:130px}}}}
.vq:hover .vq-n{{color:rgba(255,200,0,.1);-webkit-text-stroke-color:rgba(255,200,0,.75);transform:translateY(-6px)}}
.vq-ic{{width:62px;height:62px;border-radius:20px;display:inline-flex;align-items:center;justify-content:center;background:rgba(255,200,0,.1);border:1px solid rgba(255,200,0,.35);transition:transform .5s cubic-bezier(.2,.7,.2,1),background .4s}}
.vq:hover .vq-ic{{transform:rotate(-8deg) scale(1.08);background:rgba(255,200,0,.2)}}
.vq h3{{margin:18px 0 0;font-size:40px;line-height:1.2}}
.vq p{{margin:0;max-width:380px;color:var(--fg3);font-size:18px;line-height:1.9}}
.vq-bar{{position:absolute;bottom:0;inset-inline-start:52px;height:3px;width:48px;border-radius:3px;background:var(--acc);transition:width .6s cubic-bezier(.2,.7,.2,1)}}
.vq:hover .vq-bar{{width:calc(100% - 104px)}}
.vcore{{position:absolute;left:50%;top:50%;width:132px;height:132px;margin:-66px 0 0 -66px;border-radius:50%;z-index:2;display:flex;align-items:center;justify-content:center;background:var(--bg);border:1px solid rgba(255,200,0,.5);box-shadow:0 0 0 10px rgba(255,200,0,.06),0 0 60px rgba(255,200,0,.28)}}
.vcore::before{{content:"";position:absolute;inset:-22px;border-radius:50%;border:1px dashed rgba(255,200,0,.4);animation:vspin 30s linear infinite}}
@keyframes vspin{{to{{transform:rotate(360deg)}}}}
@media (prefers-reduced-motion:reduce){{.vcore::before{{animation:none}}}}
@media (max-width:860px){{.vgrid{{grid-template-columns:1fr;border-radius:30px}}.vgrid::before,.vgrid::after,.vcore{{display:none}}.vq{{min-height:0;padding:36px 26px 40px;border-top:1px solid rgba(var(--ln),.12)}}.vq:first-child{{border-top:0}}.vq{{--gx:50%!important;--gy:0%!important}}.vq-n{{font-size:96px;top:16px;inset-inline-end:20px}}.vq h3{{font-size:30px;margin-top:10px}}.vq p{{font-size:16px}}.vq-bar{{inset-inline-start:26px}}.vq:hover .vq-bar{{width:calc(100% - 52px)}}.vq-ic{{width:54px;height:54px;border-radius:17px}}}}
</style>
<div class="vwrap">
<div class="rv" style="text-align: center; margin-bottom: 52px">
<h2 style="margin: 0; font-size: 50px; line-height: 1.25">أربع قيم <span style="color: var(--acc)">نعمل بها.</span></h2>
</div>
<div style="position: relative">
<ol class="vgrid">{vals_html}</ol>
<div class="vcore" aria-hidden="true"><svg style="width: 70px; height: 44px" viewBox="{MARK_VB}">{MARK}</svg></div>
</div>
</div>
</section>'''
    end = cta('خطوتك الأولى', 'تبدأ بحديث.', 'احجز استشارتك الأولى، ونرسم معك الصورة كاملة إداريًا وقانونيًا وماليًا.', secondary=('Contact.dc.html', 'تواصل معنا'))
    body = '\n'.join([hero, story, vision, whos, values, end])
    return page('أفكار الريادة — من نحن', 'About.dc.html', body, height=4200)

if __name__ == '__main__':
    which = sys.argv[1:] or ['home', 'about', 'svc', 'forms', 'track']
    if 'home' in which: (ROOT / 'Main.dc.html').write_text(home(), encoding='utf-8')
    if 'about' in which: (ROOT / 'About.dc.html').write_text(about(), encoding='utf-8')
    if 'svc' in which:
        import svcpages
        for k in 'mla': (ROOT / SERVICES[k]['file']).write_text(svcpages.service_page(k), encoding='utf-8')
        (ROOT / 'Services.dc.html').write_text(svcpages.services_page(), encoding='utf-8')
    if 'forms' in which:
        import formpages
        (ROOT / 'Booking.dc.html').write_text(formpages.booking(), encoding='utf-8')
        (ROOT / 'Careers.dc.html').write_text(formpages.careers(), encoding='utf-8')
        (ROOT / 'Contact.dc.html').write_text(formpages.contact(), encoding='utf-8')
    if 'track' in which:
        import trackpages
        (ROOT / 'Track.dc.html').write_text(trackpages.track(), encoding='utf-8')
        (ROOT / 'Workflow.dc.html').write_text(trackpages.workflow(), encoding='utf-8')
    print('ok', which)
