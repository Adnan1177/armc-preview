"""Build the public site into the repository root.

Runs the generators, converts design/*.dc.html into static pages and
writes them next to this repo's README, with Main.html served as index.html.
"""
import pathlib, re, shutil, subprocess, sys, tempfile

SRC = pathlib.Path(__file__).resolve().parent
REPO = SRC.parent
PAGES = ['Main', 'About', 'Services', 'Service-Management', 'Service-Legal', 'Service-Accounting',
         'Booking', 'Careers', 'Contact', 'Track']
ALL = PAGES + [p + '-EN' for p in PAGES] + ['Admin']

def run(*args):
    subprocess.run([sys.executable, *args], cwd=SRC, check=True, stdout=subprocess.DEVNULL)

run('gensite.py'); run('adminpage.py'); run('make_en.py')
tmp = pathlib.Path(tempfile.mkdtemp())
run('convert2.py', str(REPO / 'design'), str(tmp))

def out_name(p):
    return 'index.html' if p == 'Main' else p + '.html'

for p in ALL:
    s = (tmp / f'{p}.html').read_text(encoding='utf-8')
    s = re.sub(r'(?<![\w-])Main\.html', 'index.html', s)
    s = s.replace('https://wa.me/__ARMC_WA__', 'https://wa.me/966126557000')
    if 'name="robots"' not in s:
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
    (REPO / out_name(p)).write_text(s, encoding='utf-8')
shutil.copy(SRC / 'dc-lite.js', REPO / 'dc-lite.js')
shutil.rmtree(tmp)
print('built', len(ALL), 'pages')
