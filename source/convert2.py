import re, sys, pathlib

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

for f in sorted(src.glob("*.dc.html")):
    s = f.read_text(encoding="utf-8")
    m = re.search(r"<helmet>(.*?)</helmet>", s, re.S)
    helmet = m.group(1) if m else ""
    body = re.search(r"<x-dc>(.*?)</x-dc>", s, re.S).group(1)
    body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)
    script = re.search(r"<script type=\"text/x-dc\"[^>]*>(.*?)</script>", s, re.S).group(1)
    body = re.sub(r'href="([A-Za-z0-9_-]+)\.dc\.html"', r'href="\1.html"', body)
    title = re.search(r"<title>(.*?)</title>", s, re.S)
    ht = re.search(r"<html[^>]*>", s)
    html_tag = ht.group(0) if ht else '<html lang="ar" dir="rtl">'
    html = f"""<!doctype html>
{html_tag}
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 181.8 181.8"%3E%3Crect width="100%25" height="100%25" rx="40.0" fill="#2B4944"/%3E%3Cg transform="translate(13.9 41.7)"%3E%3Cpath d="M153.02 48.74L92.53 48.74C79.39 48.74 68.74 38.09 68.74 24.96L68.74 2.46C68.74 1.10 69.84 0.00 71.20 0.00L87.72 0.00C89.08 0.00 90.18 1.10 90.18 2.46L90.18 11.45C90.18 26.71 101.37 39.67 116.47 41.88L153.14 47.26C154.04 47.41 153.93 48.74 153.02 48.74" fill="#FFC800"/%3E%3Cpath d="M1.02 49.57L61.51 49.57C74.65 49.57 85.30 60.22 85.30 73.36L85.30 95.86C85.30 97.21 84.20 98.31 82.84 98.31L66.32 98.31C64.96 98.31 63.86 97.21 63.86 95.86L63.86 86.86C63.86 71.60 52.67 58.65 37.57 56.43L0.90 51.05C0.00 50.90 0.11 49.57 1.02 49.57" fill="#FFC800"/%3E%3C/g%3E%3C/svg%3E">
<title>{title.group(1) if title else f.stem}</title>
{helmet.strip()}
<script src="dc-lite.js"></script>
<script>
{script.strip()}
window.Component = Component;
</script>
</head>
<body>
<template id="dc-tpl">{body}</template>
<div id="dc-root"></div>
</body>
</html>
"""
    (out / (f.name.replace(".dc.html", ".html"))).write_text(html, encoding="utf-8")
    print("wrote", f.name)
