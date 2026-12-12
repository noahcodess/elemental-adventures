"""Builds index.html for the website from src/app.html (the same page used as the Claude artifact).
Run from the repo root:  python3 tools/build_site.py"""
import re
src = open("src/app.html", encoding="utf-8").read()
title = re.search(r"<title>(.*?)</title>", src).group(1)
body = re.sub(r"<title>.*?</title>\n?", "", src, count=1)
body = re.sub(r'<meta name="claude:[^"]+" content="[^"]*">\n?', "", body)
body = body.replace('<link rel="preconnect"', '<link rel="preconnect"', 1)
head_links = "\n".join(l for l in body.splitlines() if l.startswith("<link "))
body = "\n".join(l for l in body.splitlines() if not l.startswith("<link "))
body = body.replace('<script src="engine.js"></script>', '<script src="engine.js"></script>\n<script src="config.js"></script>\n<script src="live.js"></script>', 1)
page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0c2a63">
<link rel="icon" type="image/png" href="images/favicon.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<meta name="description" content="Elemental Adventures resort app: live wait times, shows, hotels, weather and crowd calendar.">
<title>{title}</title>
{head_links}
<style>html,body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}:root{{padding:env(safe-area-inset-top,0) 0 0}}</style>
</head>
<body>
{body}
</body>
</html>
"""
open("index.html", "w", encoding="utf-8").write(page)
print("index.html built")
