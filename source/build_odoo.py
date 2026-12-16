"""Build the approved pages into the Odoo module (armc_website/static/armc_pages).

Usage:  python3 build_odoo.py [/path/to/armc_website]   (default: ../odoo/armc_website)

Every page is rendered from design/*.dc.html, then:
- links between pages become tokens (__A__/route for Arabic, __E__/route for English) that the
  Odoo controller turns into real URLs with the right language prefix;
- the runtime script is served from the module, and <!--ARMC_API--> marks where the controller
  injects the live configuration (CSRF token, language);
- the reviews block becomes a card template the controller fills with approved reviews.
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

SRC = pathlib.Path(__file__).resolve().parent
REPO = SRC.parent
ROUTES = {
    'Main': '/', 'About': '/about', 'Services': '/services', 'Service-Management': '/services/management',
    'Service-Legal': '/services/legal', 'Service-Accounting': '/services/accounting', 'Booking': '/booking',
    'Track': '/track', 'Careers': '/careers', 'Contact': '/contact',
}
PAGES = list(ROUTES)


def run(*args):
    subprocess.run([sys.executable, *args], cwd=SRC, check=True, stdout=subprocess.DEVNULL)


def link_tokens(s):
    names = '|'.join(sorted(map(re.escape, ROUTES), key=len, reverse=True))
    pat = re.compile(r'(?<![\w/.-])(' + names + r')(-EN)?\.html')
    return pat.sub(lambda m: ('__E__' if m.group(2) else '__A__') + ROUTES[m.group(1)], s)


def tokenise_reviews(s):
    a, b = s.find('<!--armc-rcards-->'), s.find('<!--/armc-rcards-->')
    if a < 0:
        return s
    region = s[a + len('<!--armc-rcards-->'):b]
    card = region[:region.index('</figure>') + len('</figure>')]
    card = re.sub(r'(<span style="display: inline-flex; gap: 2px" role="img" aria-label=")[^"]*(">)(.*?)(</span>)',
                  r'\1__R_STARS_LABEL__\2__R_STARS__\4', card, count=1, flags=re.S)
    card = re.sub(r'«[^»]*»', '«__R_TEXT__»', card, count=1)
    card = re.sub(r'“[^”]*”', '“__R_TEXT__”', card, count=1)
    for ph, tok in (('[التاريخ]', '__R_DATE__'), ('[Date]', '__R_DATE__'), ('[ا]', '__R_INI__'), ('[A]', '__R_INI__'),
                    ('[اسم العميل]', '__R_NAME__'), ('[Client name]', '__R_NAME__'),
                    ('[الخدمة الفرعية]', '__R_SVC__'), ('[Service]', '__R_SVC__')):
        card = card.replace(ph, tok)
    s = s[:a] + '<!--armc-rcards-->' + card + s[b:]
    sec_a, sec_b = s.find('<!--armc-rsec-->'), s.find('<!--/armc-rsec-->')
    sec = s[sec_a:sec_b].replace('[4.9]', '__R_AVG__').replace('[عدد]', '__R_COUNT__').replace('[count]', '__R_COUNT__')
    return s[:sec_a] + sec + s[sec_b:]


DC_VER = __import__('hashlib').md5((SRC / 'dc-lite.js').read_bytes()).hexdigest()[:8]


def main(module_dir):
    out = pathlib.Path(module_dir) / 'static' / 'armc_pages'
    js = pathlib.Path(module_dir) / 'static' / 'src' / 'js'
    out.mkdir(parents=True, exist_ok=True)
    js.mkdir(parents=True, exist_ok=True)
    run('gensite.py')
    run('make_en.py')
    tmp = pathlib.Path(tempfile.mkdtemp())
    run('convert2.py', str(REPO / 'design'), str(tmp))
    for name in PAGES + [p + '-EN' for p in PAGES]:
        s = (tmp / f'{name}.html').read_text(encoding='utf-8')
        s = link_tokens(s)
        s = re.sub(r'<script src="dc-lite\.js"', f'<!--ARMC_API--><script src="/armc_website/static/src/js/dc-lite.js?v={DC_VER}"', s, count=1)
        s = tokenise_reviews(s)
        (out / f'{name}.html').write_text(s, encoding='utf-8')
    shutil.copy(SRC / 'dc-lite.js', js / 'dc-lite.js')
    shutil.rmtree(tmp)
    print('built', len(list(out.glob('*.html'))), 'pages into', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else str(REPO / 'odoo' / 'armc_website'))
