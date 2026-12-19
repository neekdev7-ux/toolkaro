#!/usr/bin/env python3
"""Serve the built site locally and verify pages, links, SEO tags, JSON-LD."""
import functools
import http.server
import json
import os
import re
import threading
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{port}"

pages = ["/"] + [f"/{d}/" for d in sorted(os.listdir(ROOT))
                 if os.path.isfile(os.path.join(ROOT, d, "index.html"))]
failures, titles, metas = [], {}, {}
all_links = set()
for path in pages:
    try:
        with urllib.request.urlopen(BASE + path, timeout=5) as r:
            body = r.read().decode("utf-8")
            status = r.status
    except Exception as e:
        failures.append(f"{path}: fetch failed {e}")
        continue
    if status != 200:
        failures.append(f"{path}: status {status}")
    title = re.search(r"<title>(.*?)</title>", body, re.S)
    meta = re.search(r'<meta name="description" content="(.*?)"', body)
    if not title or not meta:
        failures.append(f"{path}: missing title/meta")
    else:
        if title.group(1) in titles:
            failures.append(f"{path}: duplicate title with {titles[title.group(1)]}")
        titles[title.group(1)] = path
        metas[path] = len(meta.group(1))
    if "<h1>" not in body:
        failures.append(f"{path}: missing h1")
    for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S):
        try:
            json.loads(ld)
        except Exception as e:
            failures.append(f"{path}: invalid JSON-LD {e}")
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    print(f"{path:55s} 200  words={words:5d}  meta={metas.get(path, 0)}")
    for href in re.findall(r'href="(/[^"#]*)"', body):
        all_links.add(href)

for link in sorted(all_links):
    try:
        with urllib.request.urlopen(BASE + link, timeout=5) as r:
            if r.status != 200:
                failures.append(f"link {link}: status {r.status}")
    except Exception as e:
        failures.append(f"link {link}: {e}")

# sitemap matches pages
sitemap = open(os.path.join(ROOT, "sitemap.xml")).read()
for path in pages:
    if path == "/404/":
        continue
    if f"neekdev7-ux.github.io/toolkaro{path}<" not in sitemap:
        failures.append(f"sitemap missing {path}")

# placeholder leak check: only allowed placeholders are domain + contact email
for root, _, files in os.walk(ROOT):
    if "__pycache__" in root:
        continue
    for f in files:
        if f.endswith((".html", ".xml", ".txt")):
            text = open(os.path.join(root, f), encoding="utf-8").read()
            for bad in ("TODO", "Lorem", "XXX", "ca-pub-", "G-XXXX"):
                if bad in text:
                    failures.append(f"{os.path.join(root, f)}: contains {bad}")

print(f"\n{len(pages)} pages, {len(all_links)} internal links checked")
if failures:
    print("FAILURES:")
    for f in failures:
        print(" -", f)
    raise SystemExit(1)
print("All site checks passed")
