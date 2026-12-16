"""Admin dashboard (design) — own visual identity: dark-green sidebar, warm light workspace.
Views: overview, orders (CRM pipeline), reviews, homepage control, careers, messages."""
import json, math, random
from gensite import svg, logo, ARROW, WAI, CLOSE, MARK, SUN, MOON, ROOT, TRACKS
from workflow_data import P1, P2, EXC
from api_js import API_JS

def H(n):
    return '{{' + n + '}}'

I = {
    'overview': '<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
    'orders': '<path d="M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"/><rect x="9" y="3" width="6" height="4" rx="1"/><path d="M9 12h6M9 16h4"/>',
    'reviews': '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    'home': '<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    'careers': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>',
    'messages': '<path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12z"/>',
    'services': '<path d="M12 2l3 6 6 .9-4.5 4.3 1 6.3L12 16.6 6.5 19.5l1-6.3L3 8.9 9 8z"/>',
    'settings': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1A1.7 1.7 0 0 0 9 19.4a1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1A1.7 1.7 0 0 0 4.6 9a1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'eyeoff': '<path d="M3 3l18 18"/><path d="M10.6 5.1A10 10 0 0 1 12 5c6.4 0 10 7 10 7a17 17 0 0 1-3.2 4.1M6.6 6.6A17 17 0 0 0 2 12s3.6 7 10 7a9.7 9.7 0 0 0 5.4-1.6"/>',
    'pin': '<path d="M12 17v5"/><path d="M9 3h6l-1 6 3 3v2H7v-2l3-3z"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'x': '<path d="M6 6l12 12M18 6L6 18"/>',
    'up': '<path d="M12 19V5M6 11l6-6 6 6"/>',
    'down': '<path d="M12 5v14M18 13l-6 6-6-6"/>',
    'grip': '<circle cx="9" cy="6" r="1"/><circle cx="15" cy="6" r="1"/><circle cx="9" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="9" cy="18" r="1"/><circle cx="15" cy="18" r="1"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    'bell': '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/>',
    'ext': '<path d="M14 3h7v7"/><path d="M10 14L21 3"/><path d="M21 14v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5"/>',
    'doc': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h10"/>',
}

CSS = r'''
*{box-sizing:border-box}
body{margin:0;background:#EFEBE3}
.adm{--bg:#F3EFE7;--panel:#FFFFFF;--soft:#F8F5EF;--fg:#1D2B28;--fg2:#3E524E;--fg3:#71807D;--ln:#E6E0D5;--acc:#2B4944;--y:#FFC800;--o:#D96C00;--ok:#1E7A47;--bad:#C2412D;font-family:'IBM Plex Sans Arabic','IBM Plex Sans',sans-serif;color:var(--fg);background:var(--bg);min-height:100vh;display:flex}
.num{font-family:'IBM Plex Sans',sans-serif;font-feature-settings:"tnum"}
.sb{width:264px;flex:none;background:#2B4944;color:#FFFFFF;display:flex;flex-direction:column;padding:22px 16px;position:sticky;top:0;height:100vh;overflow-y:auto}
.sb .grp{font-size:11px;letter-spacing:.5px;color:#7E928D;margin:22px 12px 8px;font-weight:600}
.nv{display:flex;align-items:center;gap:12px;width:100%;padding:11px 12px;border:0;border-radius:12px;background:transparent;color:#C7D5D1;font-family:inherit;font-size:15px;font-weight:500;cursor:pointer;text-align:right;transition:background .2s,color .2s}
.nv:hover{background:rgba(255,255,255,.06);color:#FFFFFF}
.nv.on{background:#FFC800;color:#2B4944;font-weight:700}
.nv .bd{margin-inline-start:auto;font-family:'IBM Plex Sans',sans-serif;font-size:12px;font-weight:700;background:rgba(255,200,0,.18);color:#FFC800;border-radius:999px;padding:1px 8px}
.nv.on .bd{background:#2B4944;color:#FFC800}
.nv.dis{opacity:.45;cursor:default}
.main{flex:1;min-width:0;display:flex;flex-direction:column}
.top{display:flex;align-items:center;gap:14px;padding:18px 32px;border-bottom:1px solid var(--ln);background:rgba(243,239,231,.85);backdrop-filter:blur(10px);position:sticky;top:0;z-index:5}
.srch{display:flex;align-items:center;gap:8px;background:var(--panel);border:1px solid var(--ln);border-radius:12px;padding:9px 12px;color:var(--fg3);font-size:14px;min-width:240px}
.ib2{width:40px;height:40px;border-radius:12px;border:1px solid var(--ln);background:var(--panel);display:inline-flex;align-items:center;justify-content:center;color:var(--fg2);cursor:pointer;position:relative}
.ib2 .dot{position:absolute;top:8px;left:9px;width:8px;height:8px;border-radius:50%;background:var(--o);border:2px solid #fff}
.wrap{padding:28px 32px 60px;display:flex;flex-direction:column;gap:22px}
.pn{background:var(--panel);border:1px solid var(--ln);border-radius:20px;padding:22px;min-width:0}
.pn h3{margin:0;font-size:17px}
.ph{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:16px;flex-wrap:wrap}
.muted{color:var(--fg3);font-size:13px}
.seg{display:inline-flex;background:var(--soft);border:1px solid var(--ln);border-radius:12px;padding:3px;gap:2px}
.seg button{font-family:inherit;font-size:13px;font-weight:600;border:0;border-radius:9px;padding:7px 12px;background:transparent;color:var(--fg2);cursor:pointer}
.seg button[aria-pressed="true"]{background:var(--panel);color:var(--fg);box-shadow:0 1px 3px rgba(0,0,0,.08)}
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.kpi{position:relative;overflow:hidden}
.kpi .v{font-size:32px;font-weight:600;margin:8px 0 4px;letter-spacing:-.5px}
.dl{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:700;border-radius:999px;padding:2px 8px}
.dl.up{background:rgba(30,122,71,.1);color:var(--ok)}.dl.dn{background:rgba(194,65,45,.1);color:var(--bad)}
.g2{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:16px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.bar{height:8px;border-radius:999px;background:var(--soft);overflow:hidden}.bar span{display:block;height:100%;border-radius:999px}
.row{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-top:1px solid var(--ln)}
.row:first-child{border-top:0}
.chip{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;border-radius:999px;padding:3px 10px;white-space:nowrap}
.btn2{display:inline-flex;align-items:center;gap:8px;font-family:inherit;font-size:14px;font-weight:700;border-radius:12px;padding:10px 16px;border:1px solid var(--ln);background:var(--panel);color:var(--fg);cursor:pointer;text-decoration:none;white-space:nowrap}
.btn2.pri{background:var(--acc);border-color:var(--acc);color:#FFFFFF}
.btn2.y{background:var(--y);border-color:var(--y);color:#2B4944}
.btn2.sm{padding:6px 10px;font-size:13px;border-radius:10px}
.btn2:hover{filter:brightness(.97)}
.tg{width:44px;height:26px;border-radius:999px;border:0;padding:3px;cursor:pointer;display:inline-flex;transition:background .2s;flex:none}
.tg span{width:20px;height:20px;border-radius:50%;background:#FFFFFF;box-shadow:0 1px 3px rgba(0,0,0,.25);transition:transform .25s}
.tg[aria-pressed="true"]{background:var(--ok)}.tg[aria-pressed="false"]{background:#CFC8BB}
.tg[aria-pressed="true"] span{transform:translateX(-18px)}
.kb{display:grid;grid-template-columns:repeat(5,minmax(210px,1fr));gap:12px;overflow-x:auto;padding-bottom:6px}
.col{background:var(--soft);border:1px solid var(--ln);border-radius:16px;padding:12px;display:flex;flex-direction:column;gap:10px;min-height:320px}
.col h4{margin:0 0 2px;font-size:14px;display:flex;align-items:center;justify-content:space-between;gap:8px}
.card{background:var(--panel);border:1px solid var(--ln);border-radius:14px;padding:12px;cursor:pointer;text-align:right;font-family:inherit;color:inherit;width:100%;transition:border-color .2s,transform .2s,box-shadow .2s}
.card:hover{border-color:var(--y);transform:translateY(-2px);box-shadow:0 10px 20px -12px rgba(0,0,0,.25)}
.card.sel{border-color:var(--y);box-shadow:0 0 0 3px rgba(255,200,0,.3)}
.av{width:32px;height:32px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;flex:none}
.rv2{border:1px solid var(--ln);border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:10px;background:var(--panel)}
.gt{min-width:860px;font-size:14px}.gr{display:grid;grid-template-columns:1.6fr .8fr 1fr .9fr .8fr .7fr .7fr 1fr .8fr;gap:10px;align-items:center;padding:12px;border-bottom:1px solid var(--ln)}.gr:not(.gh):hover{background:var(--soft)}.gh{font-size:12px;color:var(--fg3);font-weight:600}
.tbl{width:100%;border-collapse:collapse;font-size:14px}
.tbl th{text-align:right;font-size:12px;color:var(--fg3);font-weight:600;padding:10px 12px;border-bottom:1px solid var(--ln);white-space:nowrap}
.tbl td{padding:12px;border-bottom:1px solid var(--ln);vertical-align:middle}
.tbl tr:hover td{background:var(--soft)}
.in2{font-family:inherit;font-size:14px;padding:10px 12px;border:1px solid var(--ln);border-radius:10px;background:var(--panel);color:var(--fg);width:100%;outline:none}
.in2:focus{border-color:var(--y);box-shadow:0 0 0 3px rgba(255,200,0,.25)}
.lbl{font-size:12px;font-weight:700;color:var(--fg2);margin-bottom:6px;display:block}
.sec{display:flex;align-items:center;gap:12px;padding:12px;border:1px solid var(--ln);border-radius:14px;background:var(--panel);transition:opacity .2s}
.sec.off{opacity:.55;background:var(--soft)}
.mini{background:#2B4944;border-radius:18px;padding:12px;display:flex;flex-direction:column;gap:6px}
.mini .blk{border-radius:8px;padding:8px 10px;font-size:11px;color:#C7D5D1;background:rgba(255,255,255,.06);border:1px dashed rgba(255,255,255,.12)}
.drawer{position:fixed;top:0;bottom:0;left:0;width:min(440px,94vw);background:var(--panel);z-index:30;box-shadow:30px 0 60px -20px rgba(0,0,0,.3);display:flex;flex-direction:column;animation:dr .35s cubic-bezier(.2,.7,.2,1) both}
@keyframes dr{from{transform:translateX(-100%)}to{transform:none}}
.scr{position:fixed;inset:0;background:rgba(43,73,68,.35);z-index:29}
.stp{display:flex;align-items:flex-start;gap:10px;font-size:13px;padding:6px 0}
.stp i{width:22px;height:22px;flex:none;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-style:normal;font-size:11px;font-weight:700;font-family:'IBM Plex Sans',sans-serif}
.demo{display:flex;align-items:center;gap:8px;font-size:12px;color:#7A5A00;background:#FFF4CC;border:1px dashed #E5B800;border-radius:10px;padding:6px 12px}
.fade{animation:fd .35s ease both}@keyframes fd{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.mb{display:none}
@media (max-width: 1180px){.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.g2,.g3{grid-template-columns:1fr}}
@media (max-width: 860px){.sb{display:none}.mb{display:inline-flex}.top{padding:14px 16px;flex-wrap:wrap}.srch{display:none}.wrap{padding:18px 14px 40px}.kpis{grid-template-columns:1fr 1fr}.kpi .v{font-size:24px}.hidem{display:none !important}}
@media (prefers-reduced-motion: reduce){*{animation:none !important;transition:none !important}}
'''

def stars_html(hole):
    return '<span class="num" style="color: #E0A800; letter-spacing: 1px; font-size: 14px">' + H(hole) + '</span>'

def nav_btn(k, label, badge=None, disabled=False):
    bd = f'<span class="bd">{H(badge)}</span>' if badge else ''
    if disabled:
        return f'<button type="button" class="nv dis" aria-disabled="true" title="داخل نظام أودو">{svg(I[k], 19)}{label}<span class="bd" style="background: rgba(255,255,255,.08); color: #9FB2AD">أودو</span></button>'
    return f'<button type="button" class="nv {H("nvc." + k)}" onClick="{H("go." + k)}" aria-current="{H("nva." + k)}">{svg(I[k], 19)}{label}{bd}</button>'

GATE_CSS = r"""
.gate{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:40px 16px;background:radial-gradient(circle at 70% 10%,rgba(255,200,0,.14),transparent 45%),#2B4944;color:#FFFFFF;font-family:'IBM Plex Sans Arabic','IBM Plex Sans',sans-serif}
.gbox{width:100%;max-width:440px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.12);border-radius:32px;padding:40px 34px;box-shadow:0 30px 80px -30px rgba(0,0,0,.6);text-align:center}
.gic{width:62px;height:62px;border-radius:20px;display:inline-flex;align-items:center;justify-content:center;background:rgba(255,200,0,.14);color:#FFC800;margin-bottom:18px}
.gbox h1{margin:0 0 8px;font-size:28px}
.gsub{margin:0 0 26px;color:#B7C7C2;line-height:1.8;font-size:15px}
.glbl{display:block;text-align:start;font-weight:600;font-size:14px;margin-bottom:8px}
.gin{width:100%;box-sizing:border-box;height:54px;border-radius:16px;border:1px solid rgba(255,255,255,.18);background:rgba(0,0,0,.2);color:#FFFFFF;font-size:18px;padding:0 16px;font-family:'IBM Plex Sans',sans-serif;text-align:left;outline:none;transition:border-color .2s,box-shadow .2s}
.gin:focus{border-color:#FFC800 !important;box-shadow:0 0 0 4px rgba(255,200,0,.15)}
.gin.code{text-align:center;letter-spacing:.6em;font-size:24px}
.gerr{margin:8px 0 0;color:#F0A35E;font-size:13px;text-align:start}
.gbtn{margin-top:20px;width:100%;height:54px;border:0;border-radius:999px;background:#FFC800;color:#2B4944;font-family:inherit;font-weight:700;font-size:16px;display:inline-flex;align-items:center;justify-content:center;gap:10px;cursor:pointer;box-shadow:0 0 34px rgba(255,200,0,.28);transition:transform .2s}
.gbtn:hover{transform:translateY(-2px)}
.gbtn:focus-visible,.glink:focus-visible{outline:2px solid #FFC800;outline-offset:3px}
.glink{margin-top:14px;background:none;border:0;color:#FFC800;font-family:inherit;font-weight:600;font-size:14px;cursor:pointer;text-decoration:underline;text-underline-offset:4px}
.gnote{margin:26px 0 0;display:flex;gap:8px;align-items:flex-start;text-align:start;color:#8FA39E;font-size:12.5px;line-height:1.7}
.gnote svg{flex:none;margin-top:2px}
@media (max-width:480px){.gbox{padding:32px 22px;border-radius:26px}}
"""

def admin():
    random.seed(7)
    def series(n, base, amp):
        out = []
        for i in range(n):
            v = base + amp * math.sin(i / 3.1) + amp * 0.6 * math.sin(i / 1.3) + random.uniform(-amp * .35, amp * .35) + i * base * 0.004
            out.append(max(40, round(v)))
        return out
    S = {'7': series(7, 520, 90), '30': series(30, 430, 110), '90': series(90, 380, 120)}

    sidebar = ('<aside class="sb" aria-label="القائمة الجانبية">'
               '<div style="display: flex; align-items: center; justify-content: space-between; padding: 4px 8px 6px">' + logo(104) + '<span class="chip" style="background: rgba(255,200,0,.15); color: #FFC800">الإدارة</span></div>'
               '<p class="grp">الرئيسية</p>' + nav_btn('overview', 'نظرة عامة') + nav_btn('orders', 'الطلبات', 'ordCount')
               + '<p class="grp">محتوى الموقع</p>' + nav_btn('reviews', 'التقييمات', 'pendCount') + nav_btn('home', 'الصفحة الرئيسية') + nav_btn('services', 'الخدمات', disabled=True)
               + '<p class="grp">الوارد</p>' + nav_btn('careers', 'التوظيف والتدريب', 'appNew') + nav_btn('messages', 'الرسائل', 'msgNew')
               + '<p class="grp">النظام</p>' + nav_btn('settings', 'الإعدادات', disabled=True) +
               '<div style="margin-top: auto; display: flex; align-items: center; gap: 10px; padding: 14px 10px 4px; border-top: 1px solid rgba(255,255,255,.08)">'
               '<span class="av" style="background: #FFC800; color: #2B4944">{{adminIni}}</span><span style="display: flex; flex-direction: column; font-size: 13px"><b>{{adminName}}</b><span style="color: #7E928D">مدير الموقع</span></span></div>'
               '</aside>')

    top = ('<header class="top">'
           '<button type="button" class="ib2 mb" onClick="{{toggleNav}}" aria-label="القائمة">' + svg(I['menu'], 18) + '</button>'
           '<div style="display: flex; flex-direction: column"><h1 style="margin: 0; font-size: 22px">{{title}}</h1><span class="muted">{{subtitle}}</span></div>'
           '<div style="margin-inline-start: auto; display: flex; align-items: center; gap: 10px">'
           '<sc-if value="{{notLive}}" hint-placeholder-val="{{ true }}">' + '<span class="demo hidem">' + svg(I['eye'], 14) + 'بيانات توضيحية للعرض</span>' + '</sc-if>'
           '<div class="srch" role="search">' + svg(I['search'], 16) + 'بحث برقم الطلب أو اسم العميل</div>'
           '<button type="button" class="ib2" aria-label="الإشعارات">' + svg(I['bell'], 18) + '<span class="dot"></span></button>'
           '<a class="btn2 hidem" href="Main.dc.html">' + svg(I['ext'], 16) + 'عرض الموقع</a>'
           '<button type="button" class="btn2" onClick="{{logout}}">' + svg('<path d="M15 17l5-5-5-5"/><path d="M20 12H9"/><path d="M12 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7"/>', 16) + '<span class="hidem">خروج</span></button>'
           '</div></header>')

    mobnav = ('<sc-if value="{{navOpen}}" hint-placeholder-val="{{ false }}"><div class="scr" onClick="{{toggleNav}}"></div>'
              '<div class="drawer" style="right: 0; left: auto; background: #2B4944; padding: 18px 14px; gap: 4px; animation-name: drr">'
              + ''.join(nav_btn(k, l, b) for k, l, b in [('overview', 'نظرة عامة', None), ('orders', 'الطلبات', 'ordCount'), ('reviews', 'التقييمات', 'pendCount'), ('home', 'الصفحة الرئيسية', None), ('careers', 'التوظيف والتدريب', 'appNew'), ('messages', 'الرسائل', 'msgNew')]) +
              '</div></sc-if>')

    # ---------------- overview
    kpi = lambda label, v, d, up, icon, note: (f'<div class="pn kpi"><div style="display: flex; justify-content: space-between; align-items: center"><span class="muted" style="font-weight: 600">{label}</span>'
                                              f'<span style="width: 36px; height: 36px; border-radius: 11px; background: var(--soft); color: var(--acc); display: inline-flex; align-items: center; justify-content: center">{svg(I[icon], 18)}</span></div>'
                                              f'<div class="v num">{H(v)}</div><div style="display: flex; align-items: center; gap: 8px"><span class="dl {up}">{H(d)}</span><span class="muted">{note}</span></div></div>')
    overview = ('<sc-if value="{{isOverview}}" hint-placeholder-val="{{ true }}"><div class="fade" style="display: flex; flex-direction: column; gap: 16px">'
                '<div class="kpis">' + kpi('زيارات الموقع', 'kVisits', 'kVisitsD', 'up', 'eye', 'عن الفترة السابقة') + kpi('طلبات جديدة', 'kOrders', 'kOrdersD', 'up', 'orders', 'طلبات مدفوعة')
                + kpi('معدل التحويل', 'kConv', 'kConvD', 'dn', 'overview', 'من الزيارة إلى الطلب') + kpi('متوسط التقييم', 'kRating', 'kRatingD', 'up', 'reviews', 'من التقييمات المعتمدة') + '</div>'
                '<div class="g2">'
                '<div class="pn"><div class="ph"><div><h3>الزيارات</h3><span class="muted">زوار الموقع يوميًا</span></div>'
                '<div class="seg" role="group" aria-label="الفترة"><sc-for list="{{ranges}}" as="r" hint-placeholder-count="3"><button type="button" aria-pressed="{{r.pressed}}" onClick="{{r.pick}}">{{r.label}}</button></sc-for></div></div>'
                '<svg viewBox="0 0 640 220" style="width: 100%; height: auto; display: block" role="img" aria-label="رسم الزيارات">'
                '<defs><linearGradient id="ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC800" stop-opacity=".35"/><stop offset="1" stop-color="#FFC800" stop-opacity="0"/></linearGradient></defs>'
                '<g stroke="#E6E0D5" stroke-width="1"><line x1="0" y1="40" x2="640" y2="40"/><line x1="0" y1="100" x2="640" y2="100"/><line x1="0" y1="160" x2="640" y2="160"/></g>'
                '<path d="{{areaPath}}" fill="url(#ag)"/><path d="{{linePath}}" fill="none" stroke="#D96C00" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>'
                '<circle cx="{{lastX}}" cy="{{lastY}}" r="5" fill="#FFFFFF" stroke="#D96C00" stroke-width="2.5"/>'
                '<text x="0" y="214" font-size="11" fill="#71807D" font-family="IBM Plex Sans">{{axisEnd}}</text><text x="640" y="214" font-size="11" fill="#71807D" text-anchor="end" font-family="IBM Plex Sans">{{axisStart}}</text>'
                '</svg>'
                '<div style="display: flex; gap: 22px; flex-wrap: wrap; margin-top: 10px"><span class="muted">الإجمالي <b class="num" style="color: var(--fg)">{{kVisits}}</b></span><span class="muted">أعلى يوم <b class="num" style="color: var(--fg)">{{peak}}</b></span><span class="muted">المتوسط اليومي <b class="num" style="color: var(--fg)">{{avg}}</b></span></div>'
                '</div>'
                '<div class="pn"><div class="ph"><h3>مصادر الزيارات</h3></div>'
                '<sc-for list="{{sources}}" as="s" hint-placeholder-count="5"><div style="margin-bottom: 14px"><div style="display: flex; justify-content: space-between; font-size: 14px; margin-bottom: 6px"><span>{{s.name}}</span><b class="num">{{s.pct}}%</b></div><div class="bar"><span style="width: {{s.pct}}%; background: {{s.color}}"></span></div></div></sc-for>'
                '<sc-if value="{{notLive}}" hint-placeholder-val="{{ true }}">' + '<div class="row" style="border-top: 1px solid var(--ln); margin-top: 6px"><span class="muted">الجوال / الكمبيوتر</span><b class="num">68% / 32%</b></div>' + '</sc-if>'
                '</div></div>'
                '<div class="g3">'
                '<div class="pn"><div class="ph"><h3>الطلبات حسب المرحلة</h3><button type="button" class="btn2 sm" onClick="{{go.orders}}">عرض الكل</button></div>'
                '<sc-for list="{{stageSummary}}" as="s" hint-placeholder-count="5"><div class="row"><span style="display: flex; align-items: center; gap: 8px; font-size: 14px"><i style="width: 9px; height: 9px; border-radius: 50%; background: {{s.color}}"></i>{{s.title}}</span><b class="num">{{s.count}}</b></div></sc-for></div>'
                '<div class="pn"><div class="ph"><h3>الصفحات الأكثر زيارة</h3></div>'
                '<sc-for list="{{pages}}" as="p" hint-placeholder-count="5"><div class="row"><span style="font-size: 14px">{{p.name}}</span><span class="num muted">{{p.v}}</span></div></sc-for></div>'
                '<div class="pn"><div class="ph"><h3>تقييمات بانتظار المراجعة</h3><button type="button" class="btn2 sm" onClick="{{go.reviews}}">مراجعة</button></div>'
                '<sc-for list="{{pendingTop}}" as="r" hint-placeholder-count="3"><div class="row" style="align-items: flex-start"><div style="min-width: 0"><div style="display: flex; gap: 8px; align-items: center"><b style="font-size: 14px">{{r.name}}</b>' + stars_html('r.starsTxt') + '</div><p style="margin: 4px 0 0; font-size: 13px; color: var(--fg2); line-height: 1.7">{{r.short}}</p></div>'
                '<button type="button" class="btn2 sm pri" onClick="{{r.approve}}">اعتماد</button></div></sc-for>'
                '<sc-if value="{{noPending}}" hint-placeholder-val="{{ false }}"><p class="muted" style="margin: 0">لا توجد تقييمات بانتظار المراجعة.</p></sc-if></div>'
                '</div></div></sc-if>')

    # ---------------- orders
    orders = ('<sc-if value="{{isOrders}}" hint-placeholder-val="{{ false }}"><div class="fade" style="display: flex; flex-direction: column; gap: 16px">'
              '<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px">'
              '<div class="seg" role="group" aria-label="الجزء"><button type="button" aria-pressed="{{p1On}}" onClick="{{toP1}}">الجزء الأول: الاستشارة الأولى</button><button type="button" aria-pressed="{{p2On}}" onClick="{{toP2}}">الجزء الثاني: تنفيذ الخدمة</button></div>'
              '<span class="muted" style="display: inline-flex; align-items: center; gap: 6px">' + svg(I['orders'], 15) + 'مراحل الطلب مرتبطة بمراحل CRM في نظام أودو — أي نقل يرسل رسالة واتساب للعميل تلقائيًا</span></div>'
              '<div class="kb">'
              '<sc-for list="{{cols}}" as="c" hint-placeholder-count="5"><section class="col" aria-label="{{c.title}}"><h4><span>{{c.title}}</span><span class="chip num" style="background: var(--panel); border: 1px solid var(--ln)">{{c.count}}</span></h4>'
              '<sc-for list="{{c.cards}}" as="o" hint-placeholder-count="2"><button type="button" class="card {{o.sel}}" onClick="{{o.open}}">'
              '<div style="display: flex; justify-content: space-between; align-items: center; gap: 6px"><span class="num muted" style="font-weight: 600">{{o.id}}</span><span class="muted">{{o.ago}}</span></div>'
              '<div style="display: flex; align-items: center; gap: 8px; margin: 8px 0"><span class="av" style="background: {{o.avBg}}; color: {{o.avFg}}">{{o.ini}}</span><b style="font-size: 14px">{{o.name}}</b></div>'
              '<div style="font-size: 13px; color: var(--fg2); line-height: 1.6">{{o.svc}}</div>'
              '<div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px"><span class="chip" style="background: var(--soft); color: var(--fg2)">{{o.method}}</span><span class="chip num" style="background: rgba(43,73,68,.08); color: var(--acc)">{{o.amount}}</span>'
              '<sc-if value="{{o.exc}}" hint-placeholder-val="{{ false }}"><span class="chip" style="background: rgba(194,65,45,.1); color: var(--bad)">{{o.exc}}</span></sc-if></div>'
              '</button></sc-for>'
              '<sc-if value="{{c.empty}}" hint-placeholder-val="{{ false }}"><p class="muted" style="text-align: center; margin: 20px 0">لا توجد طلبات</p></sc-if>'
              '</section></sc-for></div></div></sc-if>')

    drawer = ('<sc-if value="{{hasSel}}" hint-placeholder-val="{{ false }}"><div class="scr" onClick="{{closeSel}}"></div>'
              '<aside class="drawer" role="dialog" aria-label="تفاصيل الطلب">'
              '<div style="display: flex; align-items: center; justify-content: space-between; padding: 18px 20px; border-bottom: 1px solid var(--ln)"><div><span class="num muted" style="font-weight: 600">{{sel.id}}</span><h2 style="margin: 2px 0 0; font-size: 20px">{{sel.name}}</h2></div>'
              '<button type="button" class="ib2" onClick="{{closeSel}}" aria-label="إغلاق">' + svg(I['x'], 18) + '</button></div>'
              '<div style="flex: 1; overflow-y: auto; padding: 18px 20px; display: flex; flex-direction: column; gap: 16px">'
              '<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; font-size: 13px">'
              '<div class="pn" style="padding: 12px"><span class="muted">الخدمة</span><div style="font-weight: 600; margin-top: 4px">{{sel.svc}}</div></div>'
              '<div class="pn" style="padding: 12px"><span class="muted">طريقة الجلسة</span><div style="font-weight: 600; margin-top: 4px">{{sel.method}}</div></div>'
              '<div class="pn" style="padding: 12px"><span class="muted">الجوال</span><div class="num" style="font-weight: 600; margin-top: 4px; direction: ltr; text-align: right">05•• ••• ••{{sel.tail}}</div></div>'
              '<div class="pn" style="padding: 12px"><span class="muted">المدفوع</span><div class="num" style="font-weight: 600; margin-top: 4px">{{sel.amount}}</div></div></div>'
              '<div><b style="font-size: 14px">المراحل</b><div style="margin-top: 8px"><sc-for list="{{selSteps}}" as="s" hint-placeholder-count="5"><div class="stp"><i style="background: {{s.bg}}; color: {{s.fg}}">{{s.mark}}</i><span style="color: {{s.tc}}; font-weight: {{s.fw}}">{{s.title}}</span></div></sc-for></div></div>'
              '<div style="background: rgba(37,165,95,.08); border: 1px solid rgba(37,165,95,.35); border-radius: 14px; padding: 12px 14px"><p style="margin: 0 0 6px; font-size: 12px; font-weight: 700; color: var(--ok); display: flex; align-items: center; gap: 6px">' + svg(WAI, 14) + 'الرسالة التي ستُرسل عند النقل للمرحلة التالية</p><p style="margin: 0; font-size: 13px; line-height: 1.8">{{nextMsg}}</p></div>'
              '<div><span class="lbl">إضافة حالة استثنائية</span><div style="display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{excBtns}}" as="e" hint-placeholder-count="4"><button type="button" class="btn2 sm" aria-pressed="{{e.pressed}}" onClick="{{e.pick}}" style="border-color: {{e.bd}}; background: {{e.bg}}">{{e.label}}</button></sc-for></div></div>'
              '</div>'
              '<div style="display: flex; gap: 10px; padding: 16px 20px; border-top: 1px solid var(--ln)">'
              '<button type="button" class="btn2 y" onClick="{{advance}}" style="flex: 1; justify-content: center">{{advanceLabel}}' + svg(ARROW, 16) + '</button>'
              '<a class="btn2" href="#" title="فتح الطلب في نظام أودو">' + svg(I['ext'], 16) + 'أودو</a></div>'
              '</aside></sc-if>')

    # ---------------- reviews
    reviews = ('<sc-if value="{{isReviews}}" hint-placeholder-val="{{ false }}"><div class="fade g2" style="align-items: start">'
               '<div class="pn"><div class="ph"><div class="seg" role="group" aria-label="الحالة"><sc-for list="{{revTabs}}" as="t" hint-placeholder-count="4"><button type="button" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}">{{t.label}} <span class="num" style="opacity: .6">{{t.count}}</span></button></sc-for></div>'
               '<div class="seg" role="group" aria-label="الخدمة"><sc-for list="{{svcTabs}}" as="t" hint-placeholder-count="4"><button type="button" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}">{{t.label}}</button></sc-for></div></div>'
               '<div style="display: flex; flex-direction: column; gap: 12px">'
               '<sc-for list="{{revList}}" as="r" hint-placeholder-count="4"><article class="rv2" style="border-color: {{r.bd}}">'
               '<div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap"><span class="av" style="background: rgba(255,200,0,.18); color: #8A6A00">{{r.ini}}</span><b>{{r.name}}</b>' + stars_html('r.starsTxt') +
               '<span class="chip" style="background: var(--soft); color: var(--fg2)">{{r.svc}}</span><span class="chip" style="background: {{r.stBg}}; color: {{r.stFg}}">{{r.stLabel}}</span>'
               '<sc-if value="{{r.home}}" hint-placeholder-val="{{ false }}"><span class="chip" style="background: rgba(255,200,0,.2); color: #8A6A00">' + svg(I['pin'], 12) + 'في الرئيسية</span></sc-if>'
               '<span class="muted" style="margin-inline-start: auto">{{r.date}} · عبر واتساب</span></div>'
               '<p style="margin: 0; font-size: 15px; line-height: 1.9; color: var(--fg2)">«{{r.text}}»</p>'
               '<div style="display: flex; flex-wrap: wrap; gap: 8px; align-items: center; border-top: 1px solid var(--ln); padding-top: 10px">'
               '<sc-if value="{{r.isPending}}" hint-placeholder-val="{{ false }}"><button type="button" class="btn2 sm pri" onClick="{{r.approve}}">' + svg(I['check'], 14) + 'اعتماد وعرض</button><button type="button" class="btn2 sm" onClick="{{r.hide}}">' + svg(I['x'], 14) + 'رفض</button></sc-if>'
               '<sc-if value="{{r.notPending}}" hint-placeholder-val="{{ true }}"><span style="display: inline-flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600">عرض في صفحة الخدمة<button type="button" class="tg" aria-pressed="{{r.shownP}}" onClick="{{r.toggleShow}}" aria-label="عرض في صفحة الخدمة"><span></span></button></span>'
               '<span style="display: inline-flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600; margin-inline-start: 12px">إبراز في الرئيسية<button type="button" class="tg" aria-pressed="{{r.homeP}}" onClick="{{r.toggleHome}}" aria-label="إبراز في الرئيسية"><span></span></button></span></sc-if>'
               '</div></article></sc-for>'
               '<sc-if value="{{revEmpty}}" hint-placeholder-val="{{ false }}"><p class="muted" style="text-align: center; padding: 30px 0">لا توجد تقييمات في هذا التصنيف.</p></sc-if>'
               '</div></div>'
               '<div style="display: flex; flex-direction: column; gap: 16px; position: sticky; top: 90px">'
               '<div class="pn"><div class="ph"><h3>ملخص التقييمات</h3></div><div style="display: flex; align-items: center; gap: 16px"><span class="num" style="font-size: 44px; font-weight: 600">{{avgRating}}</span><div><div style="color: #E0A800; font-size: 18px; letter-spacing: 2px">★★★★★</div><span class="muted">من {{approvedCount}} تقييم معتمد</span></div></div>'
               '<sc-for list="{{dist}}" as="d" hint-placeholder-count="5"><div style="display: flex; align-items: center; gap: 10px; margin-top: 8px; font-size: 13px"><span class="num" style="width: 14px">{{d.n}}</span><div class="bar" style="flex: 1"><span style="width: {{d.pct}}%; background: #FFC800"></span></div><span class="num muted" style="width: 22px">{{d.c}}</span></div></sc-for></div>'
               '<div class="pn"><div class="ph"><h3>معاينة: {{previewTitle}}</h3><span class="muted">كما تظهر أسفل الصفحة</span></div>'
               '<div class="mini" style="gap: 8px"><sc-for list="{{previewList}}" as="r" hint-placeholder-count="3"><div style="background: rgba(255,255,255,.06); border-radius: 12px; padding: 10px 12px"><div style="color: #FFC800; font-size: 12px; letter-spacing: 1px">{{r.starsTxt}}</div><p style="margin: 4px 0; font-size: 12px; color: #D3E0DC; line-height: 1.7">«{{r.short}}»</p><b style="font-size: 12px; color: #FFFFFF">{{r.name}}</b></div></sc-for>'
               '<sc-if value="{{previewEmpty}}" hint-placeholder-val="{{ false }}"><p style="margin: 0; font-size: 12px; color: #9FB2AD; text-align: center; padding: 14px">لا توجد تقييمات معروضة — يُخفى القسم تلقائيًا</p></sc-if></div></div>'
               '<div class="pn" style="background: var(--soft)"><b style="font-size: 14px">كيف تصل التقييمات؟</b><p class="muted" style="margin: 6px 0 0; line-height: 1.8">بعد اكتمال الطلب تصل للعميل رسالة واتساب برابط تقييم خاص. التقييم يدخل هنا «بانتظار المراجعة» ولا يظهر في الموقع إلا بعد اعتماده.</p></div>'
               '</div></div></sc-if>')

    # ---------------- homepage control
    home = ('<sc-if value="{{isHome}}" hint-placeholder-val="{{ false }}"><div class="fade g2" style="align-items: start">'
            '<div style="display: flex; flex-direction: column; gap: 16px">'
            '<div class="pn"><div class="ph"><div><h3>أقسام الصفحة الرئيسية</h3><span class="muted">أظهر أو أخفِ القسم، وغيّر ترتيبه بالأسهم</span></div></div>'
            '<div style="display: flex; flex-direction: column; gap: 8px"><sc-for list="{{secs}}" as="s" hint-placeholder-count="7"><div class="sec {{s.cls}}">'
            '<span style="color: var(--fg3)">' + svg(I['grip'], 18) + '</span><span class="num muted" style="width: 20px">{{s.n}}</span>'
            '<div style="flex: 1; min-width: 0"><b style="font-size: 15px">{{s.name}}</b><div class="muted">{{s.desc}}</div></div>'
            '<button type="button" class="ib2" style="width: 34px; height: 34px" onClick="{{s.up}}" aria-label="تحريك لأعلى">' + svg(I['up'], 15) + '</button>'
            '<button type="button" class="ib2" style="width: 34px; height: 34px" onClick="{{s.down}}" aria-label="تحريك لأسفل">' + svg(I['down'], 15) + '</button>'
            '<button type="button" class="tg" aria-pressed="{{s.onP}}" onClick="{{s.toggle}}" aria-label="إظهار القسم"><span></span></button></div></sc-for></div></div>'
            '<div class="pn"><div class="ph"><h3>نصوص الواجهة</h3></div>'
            '<div style="display: grid; gap: 12px">'
            '<label><span class="lbl">العنوان الرئيسي</span><input class="in2" value="{{heroTitle}}" onChange="{{onHeroTitle}}"></label>'
            '<label><span class="lbl">النص التعريفي</span><textarea class="in2" rows="3" onChange="{{onHeroText}}" style="resize: vertical; line-height: 1.8">{{heroText}}</textarea></label>'
            '<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px"><label><span class="lbl">الزر الأساسي</span><input class="in2" value="{{btn1}}" onChange="{{onBtn1}}"></label><label><span class="lbl">الزر الثانوي</span><input class="in2" value="{{btn2}}" onChange="{{onBtn2}}"></label></div>'
            '</div></div>'
            '</div>'
            '<div style="display: flex; flex-direction: column; gap: 16px; position: sticky; top: 90px">'
            '<div class="pn"><div class="ph"><h3>معاينة مباشرة</h3><span class="chip" style="background: {{saveBg}}; color: {{saveFg}}">{{saveLabel}}</span></div>'
            '<div class="mini"><div style="display: flex; align-items: center; justify-content: space-between; background: rgba(255,255,255,.06); border-radius: 999px; padding: 6px 10px"><span style="color: #FFFFFF; font-size: 11px; font-weight: 700">armc</span><span style="width: 44px; height: 14px; border-radius: 999px; background: #FFC800"></span></div>'
            '<sc-for list="{{previewSecs}}" as="s" hint-placeholder-count="5"><div class="blk" style="{{s.style}}"><b style="color: #FFFFFF; display: block">{{s.name}}</b><span>{{s.text}}</span></div></sc-for>'
            '<div class="blk" style="background: #223B37; border-style: solid">الفوتر</div></div></div>'
            '<div style="display: flex; gap: 10px"><button type="button" class="btn2 y" onClick="{{save}}" style="flex: 1; justify-content: center">' + svg(I['check'], 16) + 'حفظ ونشر</button><a class="btn2" href="Main.dc.html">' + svg(I['ext'], 16) + 'فتح الصفحة</a></div>'
            '</div></div></sc-if>')

    # ---------------- careers
    careers = ('<sc-if value="{{isCareers}}" hint-placeholder-val="{{ false }}"><div class="fade pn">'
               '<div class="ph"><div class="seg" role="group"><sc-for list="{{appTabs}}" as="t" hint-placeholder-count="3"><button type="button" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}">{{t.label}} <span class="num" style="opacity: .6">{{t.count}}</span></button></sc-for></div>'
               '<span class="muted">الطلبات تصل إلى تطبيق التوظيف في أودو مع السيرة الذاتية</span></div>'
               '<div style="overflow-x: auto"><div class="gt" role="table" aria-label="طلبات التوظيف والتدريب"><div class="gr gh" role="row"><span>المتقدّم</span><span>النوع</span><span>التخصص</span><span>المؤهل</span><span>المدينة</span><span>بيركمان</span><span>التاريخ</span><span>الحالة</span><span></span></div>'
               '<sc-for list="{{apps}}" as="a" hint-placeholder-count="5"><div class="gr" role="row"><span style="display: flex; align-items: center; gap: 8px"><span class="av" style="background: var(--soft); color: var(--acc)">{{a.ini}}</span><b>{{a.name}}</b></span>'
               '<span><span class="chip" style="background: {{a.tBg}}; color: {{a.tFg}}">{{a.type}}</span></span><span>{{a.major}}</span><span>{{a.qual}}</span><span>{{a.city}}</span><span>{{a.birk}}</span><span class="num muted">{{a.date}}</span>'
               '<span><span class="chip" style="background: {{a.sBg}}; color: {{a.sFg}}">{{a.status}}</span></span><span><a class="btn2 sm" href="#">' + svg(I['doc'], 14) + 'السيرة</a></span></div></sc-for>'
               '</div></div></div></sc-if>')

    # ---------------- messages
    messages = ('<sc-if value="{{isMessages}}" hint-placeholder-val="{{ false }}"><div class="fade pn">'
                '<div class="ph"><div class="seg" role="group"><sc-for list="{{msgTabs}}" as="t" hint-placeholder-count="4"><button type="button" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}">{{t.label}} <span class="num" style="opacity: .6">{{t.count}}</span></button></sc-for></div>'
                '<span class="muted">رسائل «تواصل معنا» — تُسجّل في CRM</span></div>'
                '<sc-for list="{{msgs}}" as="m" hint-placeholder-count="5"><div class="row" style="align-items: flex-start; padding: 14px 4px">'
                '<span class="av" style="background: {{m.tBg}}; color: {{m.tFg}}">{{m.ini}}</span>'
                '<div style="flex: 1; min-width: 0"><div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap"><b>{{m.name}}</b><span class="chip" style="background: {{m.tBg}}; color: {{m.tFg}}">{{m.type}}</span><sc-if value="{{m.att}}" hint-placeholder-val="{{ false }}"><span class="chip" style="background: var(--soft); color: var(--fg2)">' + svg(I['doc'], 12) + 'مرفق</span></sc-if><span class="muted" style="margin-inline-start: auto">{{m.date}}</span></div>'
                '<p style="margin: 6px 0 0; font-size: 14px; color: var(--fg2); line-height: 1.8">{{m.text}}</p></div>'
                '<sc-if value="{{m.isNew}}" hint-placeholder-val="{{ false }}"><button type="button" class="btn2 sm" onClick="{{m.done}}">' + svg(I['check'], 14) + 'تم الرد</button></sc-if>'
                '<sc-if value="{{m.notNew}}" hint-placeholder-val="{{ true }}"><span class="chip" style="background: rgba(30,122,71,.1); color: var(--ok)">تم الرد</span></sc-if>'
                '</div></sc-for></div></sc-if>')

    body = (f'<div class="adm" dir="rtl">{sidebar}<main class="main">{top}<div class="wrap">'
            f'{overview}{orders}{reviews}{home}{careers}{messages}</div></main>{drawer}{mobnav}</div>')

    phone_ic = '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M10 18h4"/>'
    lock_ic = '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>'
    gate = ('<div class="gate" dir="rtl"><div class="gbox">'
            '<div style="margin-bottom: 28px"><a href="Main.dc.html" aria-label="الرئيسية" style="display: inline-flex">' + logo(130) + '</a></div>'
            '<span class="gic">' + svg(lock_ic, 26, 'currentColor', 1.9) + '</span>'
            '<sc-if value="{{gPhone}}" hint-placeholder-val="{{ true }}">'
            '<h1>دخول الإدارة</h1><p class="gsub">أدخل رقم الجوال المسجّل لدينا كمدير، وسنرسل لك رمز تحقق.</p>'
            '<label class="glbl" for="aphone">رقم الجوال</label>'
            '<input id="aphone" class="gin" type="tel" inputmode="numeric" maxlength="10" dir="ltr" placeholder="05XXXXXXXX" value="{{v_aphone}}" onChange="{{on_aphone}}" style="border-color: {{b_aphone}}">'
            '<sc-if value="{{e_aphone}}" hint-placeholder-val="{{ false }}"><p class="gerr" role="alert">{{e_aphone}}</p></sc-if>'
            '<button type="button" class="gbtn" onClick="{{sendA}}">أرسل رمز التحقق' + svg(ARROW, 18, '#2B4944', 2.2) + '</button>'
            '</sc-if>'
            '<sc-if value="{{gCode}}" hint-placeholder-val="{{ false }}">'
            '<h1>رمز التحقق</h1><p class="gsub">أرسلنا رمزًا من 4 أرقام إلى <bdo dir="ltr" style="font-weight: 700; color: #FFFFFF">{{maskedA}}</bdo></p>'
            '<label class="glbl" for="acode">الرمز</label>'
            '<input id="acode" class="gin code" type="text" inputmode="numeric" maxlength="4" dir="ltr" placeholder="• • • •" value="{{v_acode}}" onChange="{{on_acode}}" style="border-color: {{b_acode}}">'
            '<sc-if value="{{e_acode}}" hint-placeholder-val="{{ false }}"><p class="gerr" role="alert">{{e_acode}}</p></sc-if>'
            '<button type="button" class="gbtn" onClick="{{verifyA}}">تحقق ودخول' + svg(ARROW, 18, '#2B4944', 2.2) + '</button>'
            '<button type="button" class="glink" onClick="{{backA}}">تغيير الرقم</button>'
            '</sc-if>'
            '<sc-if value="{{gErr}}" hint-placeholder-val="{{ false }}"><p class="gerr" role="alert" style="text-align: center; margin-top: 14px">{{gErr}}</p></sc-if>'
            '<p class="gnote">' + svg('<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>', 15) + 'الدخول مقصور على المدراء المسجّلين.<sc-if value="{{notLive}}" hint-placeholder-val="{{ true }}"> في هذه المعاينة يُقبل أي رقم صحيح وأي رمز من 4 أرقام.</sc-if></p>'
            '</div></div>')
    body = ('<sc-if value="{{locked}}" hint-placeholder-val="{{ true }}">' + gate + '</sc-if>'
            '<sc-if value="{{unlocked}}" hint-placeholder-val="{{ false }}">' + body + '</sc-if>')

    data = dict(
        S=S,
        ORDERS=[
            dict(id='#ARMC-1042', name='محمد العتيبي', svc='الاستشارات الإدارية', method='اتصال مرئي', amount='[المبلغ] ر.س', stage=0, ago='منذ ساعة', exc='', tail='21'),
            dict(id='#ARMC-1041', name='منشأة الأفق للتجارة', svc='الخدمات المالية والضريبية', method='حضوري', amount='[المبلغ] ر.س', stage=0, ago='منذ 3 ساعات', exc='', tail='08'),
            dict(id='#ARMC-1039', name='سارة القحطاني', svc='الخدمات القانونية', method='اتصال هاتفي', amount='[المبلغ] ر.س', stage=1, ago='منذ يوم', exc='بحاجة إلى معلومات', tail='55'),
            dict(id='#ARMC-1037', name='شركة مسار', svc='الاستشارات الإدارية', method='اتصال مرئي', amount='[المبلغ] ر.س', stage=2, ago='منذ يومين', exc='', tail='73'),
            dict(id='#ARMC-1036', name='عبدالله الزهراني', svc='الخدمات القانونية', method='حضوري', amount='[المبلغ] ر.س', stage=2, ago='منذ يومين', exc='تم تأجيل الموعد', tail='40'),
            dict(id='#ARMC-1031', name='نورة الشهري', svc='الخدمات المالية والضريبية', method='اتصال مرئي', amount='[المبلغ] ر.س', stage=3, ago='منذ 4 أيام', exc='', tail='12'),
            dict(id='#ARMC-1028', name='منشأة البناء الحديث', svc='الاستشارات الإدارية', method='حضوري', amount='[المبلغ] ر.س', stage=4, ago='منذ 5 أيام', exc='', tail='66'),
            dict(id='#ARMC-1022', name='خالد الحربي', svc='الخدمات القانونية', method='اتصال هاتفي', amount='[المبلغ] ر.س', stage=5, ago='منذ أسبوع', exc='', tail='90'),
            dict(id='#ARMC-1019', name='شركة رواد الخليج', svc='الاستشارات الإدارية', method='حضوري', amount='[المبلغ] ر.س', stage=6, ago='منذ أسبوعين', exc='', tail='31'),
            dict(id='#ARMC-1015', name='ريم الدوسري', svc='الخدمات المالية والضريبية', method='اتصال مرئي', amount='[المبلغ] ر.س', stage=6, ago='منذ أسبوعين', exc='', tail='77'),
            dict(id='#ARMC-1011', name='منشأة النخبة', svc='الخدمات القانونية', method='حضوري', amount='[المبلغ] ر.س', stage=7, ago='منذ 3 أسابيع', exc='لم يكتمل الدفع', tail='04'),
            dict(id='#ARMC-1004', name='فهد المالكي', svc='الاستشارات الإدارية', method='اتصال مرئي', amount='[المبلغ] ر.س', stage=8, ago='منذ شهر', exc='', tail='18'),
            dict(id='#ARMC-0998', name='هيا السبيعي', svc='الخدمات المالية والضريبية', method='اتصال هاتفي', amount='[المبلغ] ر.س', stage=9, ago='منذ شهر', exc='', tail='29'),
        ],
        REVIEWS=[
            dict(name='أ. م.', svc='الخدمات القانونية', stars=5, date='28 نوفمبر', status='pending', home=False, text='وضوح في الشرح من أول جلسة، وعرفت موقفي النظامي والخيارات المتاحة بدون تعقيد.'),
            dict(name='منشأة ر.', svc='الاستشارات الإدارية', stars=5, date='27 نوفمبر', status='pending', home=False, text='ساعدونا نرتّب الصلاحيات ونوثّق الإجراءات، والفريق متابع معنا بعد التسليم.'),
            dict(name='ن. ش.', svc='الخدمات المالية والضريبية', stars=4, date='25 نوفمبر', status='pending', home=False, text='سجلاتنا صارت منتظمة وجاهزة، ونتمنى لو كانت مدة التسليم أقصر قليلًا.'),
            dict(name='ف. ع.', svc='الاستشارات الإدارية', stars=5, date='20 نوفمبر', status='shown', home=True, text='خطة عمل واضحة بمواعيد محددة، وفهموا احتياجنا من كل الزوايا.'),
            dict(name='شركة م.', svc='الخدمات القانونية', stars=5, date='18 نوفمبر', status='shown', home=False, text='صياغة عقودنا تمت باحترافية، وقلّت عندنا الخلافات مع الموردين.'),
            dict(name='ع. ز.', svc='الخدمات المالية والضريبية', stars=5, date='15 نوفمبر', status='shown', home=True, text='التزامنا الضريبي صار في مواعيده، وارتحنا من الغرامات.'),
            dict(name='س. ح.', svc='الخدمات القانونية', stars=2, date='10 نوفمبر', status='hidden', home=False, text='تأخر الرد في البداية، لكن تم حل الموضوع لاحقًا.'),
        ],
        SECS=[
            dict(k='hero', name='الواجهة', desc='العنوان والنص والأزرار', on=True),
            dict(k='services', name='خدماتنا', desc='المسارات الثلاثة', on=True),
            dict(k='why', name='لماذا تختار ARMC؟', desc='الدائرة التفاعلية — 4 أسباب', on=True),
            dict(k='journey', name='كيف تبدو تجربتك معنا؟', desc='4 خطوات', on=True),
            dict(k='reviews', name='آراء عملائنا', desc='التقييمات المبرزة في الرئيسية', on=True),
            dict(k='cta', name='دعوة للتواصل', desc='تبحث عن شريك يفهم احتياجك؟', on=True),
        ],
        APPS=[
            dict(name='ريان الغامدي', type='توظيف', major='محاسبة', qual='بكالوريوس', city='جدة', birk='نعم', date='30/11', status='جديد'),
            dict(name='لمى العمري', type='تدريب', major='قانون', qual='بكالوريوس', city='جدة', birk='لا', date='29/11', status='جديد'),
            dict(name='تركي الشمري', type='توظيف', major='إدارة أعمال', qual='ماجستير', city='الرياض', birk='نعم', date='27/11', status='قيد المراجعة'),
            dict(name='جود الحارثي', type='تدريب', major='نظم معلومات', qual='بكالوريوس', city='مكة', birk='لا', date='25/11', status='مقابلة'),
            dict(name='مازن القرني', type='توظيف', major='قانون', qual='بكالوريوس', city='جدة', birk='لا', date='22/11', status='قيد المراجعة'),
        ],
        MSGS=[
            dict(name='عبدالرحمن س.', type='استفسار', date='اليوم 10:24', att=False, new=True, text='هل تقدمون استشارات لتأسيس شركة ذات مسؤولية محدودة؟ وكم تستغرق؟'),
            dict(name='منى ك.', type='شكوى', date='أمس', att=True, new=True, text='لم يصلني رابط الاجتماع لموعد اليوم، أرفقت صورة رسالة التأكيد.'),
            dict(name='شركة ب.', type='استفسار', date='28 نوفمبر', att=False, new=False, text='نرغب في عرض سعر لمسك الدفاتر بشكل شهري لمنشأة متوسطة.'),
            dict(name='يوسف ح.', type='أخرى', date='26 نوفمبر', att=False, new=False, text='شكرًا على سرعة التجاوب في طلبي السابق.'),
        ],
    )
    allst = [s['title'] for s in P1] + [s['title'] for s in P2]
    js = ('const st = this.state;\n    ' + API_JS + '\n    const D = ' + json.dumps(data, ensure_ascii=False) + ';\n'
          '    const ST = ' + json.dumps(allst, ensure_ascii=False) + ';\n'
          '    const MSG = ' + json.dumps([s['msg'] for s in P1] + [s['msg'] for s in P2], ensure_ascii=False) + ';\n'
          '    const EXC = ' + json.dumps([e['title'] for e in EXC], ensure_ascii=False) + ';\n' + r'''
    const set = (o) => this.setState(o);
    const views = ['overview', 'orders', 'reviews', 'home', 'careers', 'messages'];
    const titles = { overview: ['نظرة عامة', 'أداء الموقع والطلبات'], orders: ['الطلبات', 'مراحل الطلب من CRM'], reviews: ['التقييمات', 'اعتمد واختر ما يُعرض في الموقع'], home: ['الصفحة الرئيسية', 'تحكم في الأقسام والنصوص'], careers: ['التوظيف والتدريب', 'طلبات «انضم إلينا»'], messages: ['الرسائل', 'رسائل «تواصل معنا»'] };
    const nvc = {}, nva = {}, go = {};
    views.forEach((v) => { nvc[v] = st.view === v ? 'on' : ''; nva[v] = st.view === v ? 'page' : 'false'; go[v] = () => set({ view: v, sel: null, navOpen: false }); });
    const ini = (n) => n.replace(/^(منشأة|شركة)\s+/, '').trim().charAt(0);
    // chart
    const ser = (st.S || D.S)[st.range]; const mx = Math.max(...ser) * 1.1, mn = 0; const W = 640, Hh = 190;
    const pts = ser.map((v, i) => [Math.round(i * W / (ser.length - 1)), Math.round(Hh - (v - mn) / (mx - mn) * (Hh - 20))]);
    const linePath = 'M' + pts.map((p) => p.join(' ')).join(' L');
    const areaPath = linePath + ' L' + W + ' ' + Hh + ' L0 ' + Hh + ' Z';
    const tot = ser.reduce((a, b) => a + b, 0); const fmt = (n) => n.toLocaleString('en-US');
    const K = st.kpi || null;
    const ranges = [['7', '7 أيام'], ['30', '30 يومًا'], ['90', '90 يومًا']].map((r) => ({ label: r[1], pressed: st.range === r[0] ? 'true' : 'false', pick: () => set({ range: r[0] }) }));
    // orders
    const orders = st.orders;
    const stageColor = (i) => ['#FFC800', '#E0A800', '#D96C00', '#2B4944', '#1E7A47', '#FFC800', '#D96C00', '#C2412D', '#2B4944', '#1E7A47'][i];
    const base = st.part === 1 ? 0 : 5;
    const cols = [0, 1, 2, 3, 4].map((j) => { const s = base + j; const cards = orders.filter((o) => o.stage === s).map((o) => ({ ...o, ini: ini(o.name), sel: st.sel === o.id ? 'sel' : '', avBg: stageColor(s), avFg: [0, 1, 5].includes(s) ? '#2B4944' : '#FFFFFF', open: () => set({ sel: o.id }) })); return { title: ST[s], count: String(cards.length), cards, empty: cards.length === 0 }; });
    const sel = orders.find((o) => o.id === st.sel) || null;
    const selSteps = sel ? ST.slice(sel.stage < 5 ? 0 : 5, sel.stage < 5 ? 5 : 10).map((t, j) => { const s = (sel.stage < 5 ? 0 : 5) + j, done = s < sel.stage, on = s === sel.stage; return { title: t, mark: done ? '✓' : String(j + 1), bg: on ? '#FFC800' : (done ? '#2B4944' : '#EFEBE3'), fg: on ? '#2B4944' : (done ? '#FFC800' : '#71807D'), tc: on || done ? 'var(--fg)' : 'var(--fg3)', fw: on ? '700' : '500' }; }) : [];
    const nextS = sel ? Math.min(9, sel.stage + 1) : 0;
    const upd = (id, patch) => { set({ orders: orders.map((o) => (o.id === id ? { ...o, ...patch } : o)) }); if (LIVE) { const o = orders.find((x) => x.id === id); api('/armc/admin/order', { lead_id: o.lid, stage: patch.stage, exc: patch.exc }).then((r) => { if (!r.ok) set({ toast: r.error }); }).catch(() => set({ toast: NETERR })); } };
    const excBtns = sel ? [''].concat(EXC).map((e) => ({ label: e || 'بدون', pressed: sel.exc === e ? 'true' : 'false', bd: sel.exc === e ? '#FFC800' : 'var(--ln)', bg: sel.exc === e ? 'rgba(255,200,0,.15)' : 'var(--panel)', pick: () => upd(sel.id, { exc: e }) })) : [];
    // reviews
    const rv = st.reviews;
    const revSt = { pending: ['بانتظار المراجعة', 'rgba(217,108,0,.12)', '#B25800', '#F2C9A0'], shown: ['معروض', 'rgba(30,122,71,.1)', '#1E7A47', 'var(--ln)'], hidden: ['مخفي', 'rgba(113,128,125,.12)', '#71807D', 'var(--ln)'] };
    const updR = (i, patch) => { set({ reviews: rv.map((r, j) => (j === i ? { ...r, ...patch } : r)) }); if (LIVE) api('/armc/admin/review', { review_id: rv[i].rid, status: patch.status, home: patch.home }).catch(() => set({ toast: NETERR })); };
    const starsTxt = (n) => '★'.repeat(n) + '☆'.repeat(5 - n);
    const mkR = (r, i) => ({ ...r, ini: ini(r.name), starsTxt: starsTxt(r.stars), short: r.text.length > 70 ? r.text.slice(0, 68) + '…' : r.text,
      stLabel: revSt[r.status][0], stBg: revSt[r.status][1], stFg: revSt[r.status][2], bd: revSt[r.status][3], isPending: r.status === 'pending', notPending: r.status !== 'pending',
      shownP: r.status === 'shown' ? 'true' : 'false', homeP: r.home ? 'true' : 'false',
      approve: () => updR(i, { status: 'shown' }), hide: () => updR(i, { status: 'hidden', home: false }),
      toggleShow: () => updR(i, { status: r.status === 'shown' ? 'hidden' : 'shown', home: r.status === 'shown' ? false : r.home }), toggleHome: () => updR(i, { home: !r.home, status: 'shown' }) });
    const all = rv.map(mkR);
    const SV = ['الكل', 'الاستشارات الإدارية', 'الخدمات القانونية', 'الخدمات المالية والضريبية'];
    const svcOk = (r) => st.revSvc === 'الكل' || r.svc === st.revSvc;
    const tabsDef = [['all', 'الكل'], ['pending', 'بانتظار المراجعة'], ['shown', 'معروض'], ['hidden', 'مخفي']];
    const revTabs = tabsDef.map((t) => ({ label: t[1], count: String(all.filter((r) => svcOk(r) && (t[0] === 'all' || r.status === t[0])).length), pressed: st.revTab === t[0] ? 'true' : 'false', pick: () => set({ revTab: t[0] }) }));
    const svcTabs = SV.map((s) => ({ label: s === 'الكل' ? 'كل الخدمات' : s.replace('الخدمات ', '').replace('الاستشارات ', ''), pressed: st.revSvc === s ? 'true' : 'false', pick: () => set({ revSvc: s }) }));
    const revList = all.filter((r) => svcOk(r) && (st.revTab === 'all' || r.status === st.revTab));
    const approved = all.filter((r) => r.status !== 'pending');
    const avgRating = approved.length ? (approved.reduce((a, r) => a + r.stars, 0) / approved.length).toFixed(1) : '—';
    const dist = [5, 4, 3, 2, 1].map((n) => { const c = approved.filter((r) => r.stars === n).length; return { n: String(n), c: String(c), pct: approved.length ? Math.round(c / approved.length * 100) : 0 }; });
    const previewList = st.revSvc === 'الكل' ? all.filter((r) => r.home) : all.filter((r) => r.status === 'shown' && r.svc === st.revSvc);
    const pending = all.filter((r) => r.status === 'pending');
    // homepage control
    const secs = st.secs;
    const moveS = (i, d) => { const a = secs.slice(); const j = i + d; if (j < 0 || j >= a.length) return; [a[i], a[j]] = [a[j], a[i]]; set({ secs: a, saved: false }); };
    const secsV = secs.map((s, i) => ({ ...s, n: String(i + 1), cls: s.on ? '' : 'off', onP: s.on ? 'true' : 'false', up: () => moveS(i, -1), down: () => moveS(i, 1), toggle: () => set({ secs: secs.map((x, j) => (j === i ? { ...x, on: !x.on } : x)), saved: false }) }));
    const previewSecs = secs.filter((s) => s.on).map((s) => ({ name: s.name, text: s.k === 'hero' ? st.heroTitle : (s.k === 'stats' ? st.stats.map((v) => v + '+').join(' · ') : (s.k === 'reviews' ? all.filter((r) => r.home).length + ' تقييمات مبرزة' : s.desc)), style: s.k === 'hero' ? 'background: rgba(255,200,0,.12); border-color: rgba(255,200,0,.45); padding: 14px 10px' : '' }));
    const statsEd = ['سنوات خبرة', 'عميل', 'مشروع', 'مستشار متخصص'].map((l, i) => ({ label: l, v: st.stats[i], on: (e) => set({ stats: st.stats.map((x, j) => (j === i ? e.target.value : x)), saved: false }) }));
    // careers / messages
    const APPS = st.apps || D.APPS;
    const appTabs = [['all', 'الكل'], ['توظيف', 'التوظيف'], ['تدريب', 'التدريب']].map((t) => ({ label: t[1], count: String(APPS.filter((a) => t[0] === 'all' || a.type === t[0]).length), pressed: st.appTab === t[0] ? 'true' : 'false', pick: () => set({ appTab: t[0] }) }));
    const stC = { 'جديد': ['rgba(255,200,0,.2)', '#8A6A00'], 'قيد المراجعة': ['rgba(43,73,68,.1)', '#2B4944'], 'مقابلة': ['rgba(30,122,71,.1)', '#1E7A47'], 'مقبول': ['rgba(30,122,71,.1)', '#1E7A47'], 'مرفوض': ['rgba(113,128,125,.12)', '#71807D'] };
    const apps = APPS.filter((a) => st.appTab === 'all' || a.type === st.appTab).map((a) => ({ ...a, ini: ini(a.name), tBg: a.type === 'توظيف' ? 'rgba(43,73,68,.1)' : 'rgba(217,108,0,.12)', tFg: a.type === 'توظيف' ? '#2B4944' : '#B25800', sBg: stC[a.status][0], sFg: stC[a.status][1] }));
    const msgsAll = st.msgs;
    const mT = { 'استفسار': ['rgba(43,73,68,.1)', '#2B4944'], 'شكوى': ['rgba(194,65,45,.1)', '#C2412D'], 'أخرى': ['rgba(113,128,125,.12)', '#71807D'] };
    const msgTabs = [['all', 'الكل'], ['new', 'جديدة'], ['شكوى', 'الشكاوى'], ['done', 'تم الرد']].map((t) => ({ label: t[1], count: String(msgsAll.filter((m) => t[0] === 'all' || (t[0] === 'new' ? m.new : (t[0] === 'done' ? !m.new : m.type === t[0]))).length), pressed: st.msgTab === t[0] ? 'true' : 'false', pick: () => set({ msgTab: t[0] }) }));
    const msgs = msgsAll.map((m, i) => ({ ...m, i })).filter((m) => st.msgTab === 'all' || (st.msgTab === 'new' ? m.new : (st.msgTab === 'done' ? !m.new : m.type === st.msgTab))).map((m) => ({ ...m, ini: ini(m.name), tBg: mT[m.type][0], tFg: mT[m.type][1], isNew: m.new, notNew: !m.new, done: () => { set({ msgs: msgsAll.map((x, j) => (j === m.i ? { ...x, new: false } : x)) }); if (LIVE) api('/armc/admin/message_done', { message_id: m.mid }).catch(() => set({ toast: NETERR })); } }));'''
          )
    vals = r'''nvc, nva, go, title: titles[st.view][0], subtitle: titles[st.view][1],
      isOverview: st.view === 'overview', isOrders: st.view === 'orders', isReviews: st.view === 'reviews', isHome: st.view === 'home', isCareers: st.view === 'careers', isMessages: st.view === 'messages',
      navOpen: st.navOpen, toggleNav: () => set({ navOpen: !st.navOpen }),
      ordCount: String(orders.filter((o) => o.stage < 9).length), pendCount: String(pending.length), appNew: String(APPS.filter((a) => a.status === 'جديد').length), msgNew: String(msgsAll.filter((m) => m.new).length),
      kVisits: fmt(tot), kVisitsD: K ? K.visitsD[st.range] : (st.range === '7' ? '+12%' : (st.range === '30' ? '+18%' : '+31%')), kOrders: K ? K.orders[st.range] : (st.range === '7' ? '9' : (st.range === '30' ? '37' : '104')), kOrdersD: K ? K.ordersD[st.range] : '+8%', kConv: K ? K.conv[st.range] : (st.range === '7' ? '2.6%' : '2.9%'), kConvD: K ? '' : '−0.3%', kRating: avgRating, kRatingD: K ? '' : '+0.2',
      ranges, linePath, areaPath, lastX: pts[pts.length - 1][0], lastY: pts[pts.length - 1][1], peak: fmt(Math.max(...ser)), avg: fmt(Math.round(tot / ser.length)), axisStart: st.range === '7' ? 'قبل 7 أيام' : (st.range === '30' ? 'قبل 30 يومًا' : 'قبل 90 يومًا'), axisEnd: 'اليوم',
      sources: (K ? K.sources : [['بحث قوقل', 46], ['زيارة مباشرة', 21], ['إنستقرام', 15], ['لينكدإن', 11], ['تيك توك', 7]]).map((s, i) => ({ name: s[0], pct: s[1], color: ['#2B4944', '#FFC800', '#D96C00', '#1E7A47', '#71807D'][i % 5] })),
      stageSummary: ST.slice(0, 5).map((t, i) => ({ title: t, color: stageColor(i), count: String(orders.filter((o) => o.stage === i).length) })),
      pages: (K ? K.pages : [['الرئيسية', '5,812'], ['الخدمات القانونية', '2,140'], ['اطلب استشارة', '1,966'], ['الاستشارات الإدارية', '1,503'], ['الخدمات المالية والضريبية', '1,227']]).map((p) => ({ name: p[0], v: p[1] })),
      pendingTop: pending.slice(0, 3), noPending: pending.length === 0,
      p1On: st.part === 1 ? 'true' : 'false', p2On: st.part === 2 ? 'true' : 'false', toP1: () => set({ part: 1, sel: null }), toP2: () => set({ part: 2, sel: null }), cols,
      hasSel: !!sel, sel: sel || {}, selSteps, closeSel: () => set({ sel: null }), excBtns,
      nextMsg: sel ? (sel.stage >= 9 ? 'الطلب مكتمل — لا توجد مرحلة تالية.' : MSG[nextS]) : '',
      advanceLabel: sel ? (sel.stage >= 9 ? 'مكتمل' : 'نقل إلى: ' + ST[nextS]) : '',
      advance: () => { if (!sel || sel.stage >= 9) return; upd(sel.id, { stage: nextS, exc: '' }); if (nextS === 5) set({ part: 2 }); },
      revTabs, svcTabs, revList, revEmpty: revList.length === 0, avgRating, approvedCount: String(approved.length), dist,
      previewTitle: st.revSvc === 'الكل' ? 'الرئيسية' : st.revSvc, previewList, previewEmpty: previewList.length === 0,
      secs: secsV, previewSecs, statsEd,
      heroTitle: st.heroTitle, heroText: st.heroText, btn1: st.btn1, btn2: st.btn2,
      onHeroTitle: (e) => set({ heroTitle: e.target.value, saved: false }), onHeroText: (e) => set({ heroText: e.target.value, saved: false }), onBtn1: (e) => set({ btn1: e.target.value, saved: false }), onBtn2: (e) => set({ btn2: e.target.value, saved: false }),
      save: () => { set({ saved: true }); if (LIVE) api('/armc/admin/home', { secs: st.secs, heroTitle: st.heroTitle, heroText: st.heroText, btn1: st.btn1, btn2: st.btn2, stats: st.stats }).catch(() => set({ toast: NETERR, saved: false })); }, saveLabel: st.saved ? 'منشور' : 'تعديلات غير محفوظة', saveBg: st.saved ? 'rgba(30,122,71,.1)' : 'rgba(217,108,0,.12)', saveFg: st.saved ? '#1E7A47' : '#B25800',
      appTabs, apps, msgTabs, msgs, adminName: st.adminName || '[اسم المدير]', adminIni: (st.adminName || 'م').trim().charAt(0),
      locked: st.auth !== 'in', unlocked: st.auth === 'in', gPhone: st.auth === 'phone', gCode: st.auth === 'code',
      v_aphone: st.aphone, on_aphone: (e) => set({ aphone: e.target.value.replace(/[^0-9]/g, '') }),
      e_aphone: st.atried && !/^05[0-9]{8}$/.test(st.aphone) ? 'أدخل رقم جوال صحيح يبدأ بـ 05 ومكوّن من 10 أرقام.' : '',
      b_aphone: st.atried && !/^05[0-9]{8}$/.test(st.aphone) ? '#E07B1F' : 'rgba(255,255,255,.18)',
      notLive: !LIVE, gErr: st.gErr,
      sendA: () => { if (!/^05[0-9]{8}$/.test(st.aphone)) { set({ atried: true }); return; } if (!LIVE) { set({ auth: 'code', atried: false, acode: '' }); return; }
        set({ gErr: '' }); api('/armc/otp/send', { phone: st.aphone, purpose: 'admin' }).then((r) => set(r.ok ? { auth: 'code', atried: false, acode: '', gErr: '' } : { gErr: r.error })).catch(() => set({ gErr: NETERR })); },
      maskedA: st.aphone.length === 10 ? st.aphone.slice(0, 3) + ' ••• ••' + st.aphone.slice(-2) : '',
      v_acode: st.acode, on_acode: (e) => set({ acode: e.target.value.replace(/[^0-9]/g, '') }),
      e_acode: st.atried && !/^[0-9]{4}$/.test(st.acode) ? 'أدخل الرمز المكوّن من 4 أرقام.' : '',
      b_acode: st.atried && !/^[0-9]{4}$/.test(st.acode) ? '#E07B1F' : 'rgba(255,255,255,.18)',
      verifyA: () => { if (!/^[0-9]{4}$/.test(st.acode)) { set({ atried: true }); return; } if (!LIVE) { set({ auth: 'in', atried: false }); return; }
        api('/armc/admin/login', { phone: st.aphone, code: st.acode }).then((r) => { if (!r.ok) { set({ gErr: r.error }); return; } this.loadAdmin(); }).catch(() => set({ gErr: NETERR })); },
      backA: () => set({ auth: 'phone', atried: false, gErr: '' }),
      logout: () => { if (LIVE) api('/armc/admin/logout', {}).catch(() => {}); set({ auth: 'phone', aphone: '', acode: '', atried: false, navOpen: false, sel: null }); },'''
    state = ("auth: 'phone', aphone: '', acode: '', atried: false, gErr: '', toast: '', view: 'overview', navOpen: false, range: '30', part: 1, sel: null, revTab: 'all', revSvc: 'الكل', appTab: 'all', msgTab: 'all', saved: true, "
             "orders: " + json.dumps(data['ORDERS'], ensure_ascii=False) + ", reviews: " + json.dumps(data['REVIEWS'], ensure_ascii=False) + ", secs: " + json.dumps(data['SECS'], ensure_ascii=False) +
             ", msgs: " + json.dumps(data['MSGS'], ensure_ascii=False) +
             ", heroTitle: 'قرارات أوضح، حقوق محفوظة، حسابات منضبطة.', heroText: 'نساعد المنشآت على تنظيم أعمالها وضبط حساباتها والتزاماتها الضريبية، ونحمي حقوق الأفراد والمنشآت قانونيًا، مع فريق واحد يرى الصورة كاملة.', btn1: 'اطلب استشارة', btn2: 'تعرّف على خدماتنا', stats: ['[1]', '[1]', '[1]', '[1]']")
    css = CSS + '@keyframes drr{from{transform:translateX(100%)}to{transform:none}}' + GATE_CSS
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>أفكار الريادة — لوحة الإدارة</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&amp;family=IBM+Plex+Sans:wght@400;500;600&amp;display=swap">
<style>{css}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1500}}}}'>
class Component extends DCLogic {{
  constructor(props) {{
    super(props);
    this.state = {{ {state} }};
  }}
  loadAdmin() {{
    const api = (path, params) => fetch(path, {{ method: 'POST', credentials: 'same-origin', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify({{ jsonrpc: '2.0', method: 'call', params: params || {{}} }}) }}).then((r) => r.json()).then((d) => d.result || {{}});
    return api('/armc/admin/data', {{}}).then((r) => {{ if (!r.ok) {{ this.setState({{ auth: 'phone' }}); return; }} this.setState({{ auth: 'in', atried: false, gErr: '', orders: r.orders, reviews: r.reviews, msgs: r.msgs, apps: r.apps, S: r.S, kpi: r.kpi, secs: r.home.secs || this.state.secs, heroTitle: r.home.heroTitle || this.state.heroTitle, heroText: r.home.heroText || this.state.heroText, btn1: r.home.btn1 || this.state.btn1, btn2: r.home.btn2 || this.state.btn2, stats: r.home.stats || this.state.stats, adminName: r.user || '' }}); }});
  }}
  componentDidMount() {{
    if (window.ARMC_API) this.loadAdmin().catch(() => {{}});
  }}
  renderVals() {{
    {js}
    return {{
      {vals}
    }};
  }}
}}
</script>
</body>
</html>
'''

if __name__ == '__main__':
    (ROOT / 'Admin.dc.html').write_text(admin(), encoding='utf-8')
    print('ok')
