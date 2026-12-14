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
