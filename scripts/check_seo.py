"""Check the SEO pages in a built site (after scripts/build_seo.py): every sitemap URL has a page with a title,
meta description, canonical URL that matches, an Open Graph image that exists, and a "View in the gallery" link
to a real painting id; robots.txt points at the sitemap; internal links resolve. Exit 1 on any problem."""
import json, os, re, sys, urllib.parse
site = sys.argv[1] if len(sys.argv) > 1 else "_site"
base = "https://makeyourown.gallery"
ids = {p["id"] for p in json.load(open(f"{site}/library.json", encoding="utf-8"))["paintings"]}
errs = []
sm = open(f"{site}/sitemap.xml", encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc>", sm)
if len(locs) != len(set(locs)): errs.append("duplicate sitemap urls")
if "Sitemap: " + base + "/sitemap.xml" not in open(f"{site}/robots.txt").read(): errs.append("robots.txt lacks the sitemap line")
for u in locs:
    if not u.startswith(base + "/"): errs.append(f"bad url {u}"); continue
    path = u[len(base) + 1:]
    if not path: continue
    f = os.path.join(site, path) if path.endswith(".html") else os.path.join(site, path, "index.html")
    if not os.path.exists(f): errs.append(f"{u}: no file"); continue
    h = open(f, encoding="utf-8").read()
    for pat, what in ((r"<title>[^<]{10,}</title>", "title"), (r'<meta name="description" content="[^"]{30,}"', "description"),
                      (r'<meta property="og:image" content="', "og:image"), (f'<link rel="canonical" href="{re.escape(u)}">', "canonical")):
        if not re.search(pat, h): errs.append(f"{u}: missing {what}")
    for i in re.findall(r'href="/#p-([^"]+)"', h):
        if urllib.parse.unquote(i) not in ids: errs.append(f"{u}: unknown painting {i}")
    for l in re.findall(r'href="(/(?:art|artists)/[^"]*)"', h):
        if not os.path.exists(os.path.join(site, l.lstrip("/"), "index.html")): errs.append(f"{u}: broken link {l}")
    if path.startswith("art/") and 'class="cta"' not in h: errs.append(f"{u}: no gallery link")
    for m in re.findall(r'og:image" content="' + re.escape(base) + r'/([^"]+)"', h):
        if not os.path.exists(os.path.join(site, m)): errs.append(f"{u}: og image {m} missing")
print(f"seo check: {len(locs)} sitemap urls, {len(errs)} problems")
for x in errs[:40]: print(" -", x)
sys.exit(1 if errs else 0)
