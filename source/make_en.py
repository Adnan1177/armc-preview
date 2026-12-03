import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from en_dict import EN
from gensite import EN_PAGES, ROOT
AR = re.compile(r'[؀-ۿ]')
keys = sorted(EN, key=len, reverse=True)
ARROW_RTL = 'M19 12H5M11 6l-6 6 6 6'
ARROW_LTR = 'M5 12h14M13 6l6 6-6 6'
left = {}
for p in EN_PAGES:
    s = (ROOT / f'{p}.dc.html').read_text(encoding='utf-8')
    # lang switch -> back to Arabic (before translation, label stays Arabic)
    s = re.sub(r'<a class="icon-b langsw" href="[^"]*" hreflang="en" lang="en" aria-label="English" title="English">EN</a>',
               f'<a class="icon-b langsw" href="{p}.dc.html" hreflang="ar" lang="ar" aria-label="العربية" title="العربية" style="font-family: \'IBM Plex Sans Arabic\', sans-serif; font-size: 15px">ع</a>', s)
    s = re.sub(r'<a class="langsw2" href="[^"]*" hreflang="en" lang="en"', f'<a class="langsw2" href="{p}.dc.html" hreflang="ar" lang="ar"', s)
    s = s.replace('font-size: 15px; text-decoration: none">English</a>', 'font-size: 15px; text-decoration: none">@@ARLABEL@@</a>')
    # protect Arabic lang-switch labels
    s = s.replace('aria-label="العربية" title="العربية"', 'aria-label="@@AR@@" title="@@AR@@"').replace('font-size: 15px">ع</a>', 'font-size: 15px">@@AIN@@</a>')
    for k in keys:
        if k in s:
            s = s.replace(k, EN[k])
    s = s.replace('@@ARLABEL@@', 'العربية').replace('@@AR@@', 'العربية').replace('@@AIN@@', 'ع')
    # internal links -> EN pages
    for q in EN_PAGES:
        s = s.replace(f'href="{q}.dc.html"', f'href="{q}-EN.dc.html"')
    s = s.replace(f'href="{p}-EN.dc.html" hreflang="ar"', f'href="{p}.dc.html" hreflang="ar"')
    s = s.replace(f'<a class="langsw2" href="{p}-EN.dc.html" hreflang="ar"', f'<a class="langsw2" href="{p}.dc.html" hreflang="ar"')
    # direction + typography
    s = s.replace('<html lang="ar" dir="rtl">', '<html lang="en" dir="ltr">').replace('<div dir="rtl" class="th', '<div dir="ltr" class="th')
    s = s.replace("font-family: 'IBM Plex Sans Arabic', 'IBM Plex Sans', sans-serif", "font-family: 'IBM Plex Sans', 'IBM Plex Sans Arabic', sans-serif")
    s = s.replace(ARROW_RTL, ARROW_LTR)
    s = s.replace('text-align: right', '@@TAR@@').replace('text-align: left', 'text-align: right').replace('@@TAR@@', 'text-align: left')
    s = s.replace('text-align:right', '@@TAR@@').replace('text-align:left', 'text-align:right').replace('@@TAR@@', 'text-align:left')
    s = s.replace('translateX(-4px)', 'translateX(4px)')
    s = s.replace('direction: ltr; justify-content: flex-end', 'direction: ltr; justify-content: flex-start')
    s = s.replace('←', '→')
    rest = sorted(set(m.group(0) for m in re.finditer(r'[؀-ۿ][؀-ۿ\s،؟«»ـ\-–.:]*', s)) - {'العربية', 'ع'})
    left[p] = rest
    (ROOT / f'{p}-EN.dc.html').write_text(s, encoding='utf-8')
for p, r in left.items():
    if r: print(p, r[:12])
print('done')
