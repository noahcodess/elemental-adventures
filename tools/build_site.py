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
# Cache-busting: every local script gets ?v=<hash of all scripts>, so a phone never pairs a new page with old scripts
import hashlib
ver = hashlib.sha1("".join(open(f, encoding="utf-8").read() for f in ["data.js", "beta-dining.js", "entertainment.js", "stadium.js", "maps.js", "signals.js", "engine.js", "config.js", "live.js"]).encode()).hexdigest()[:10]
body = re.sub(r'<script src="(data|beta-dining|entertainment|stadium|maps|signals|engine|config|live)\.js"></script>', lambda m: f'<script src="{m.group(1)}.js?v={ver}"></script>', body)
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
