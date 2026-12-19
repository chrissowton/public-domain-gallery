"""Link-preview pages for the ready-made galleries, built into _site/ after scripts/build_pages.py.

  python scripts/build_share_cards.py [--site _site] [--base https://makeyourown.gallery]

For every gallery in galleries.json this writes gallery/<slug>/index.html and img/og/<slug>.jpg:
a small page with Open Graph and Twitter tags (title, description, a 1200x630 collage of the gallery's own paintings)
that sends a person on to /#v-<slug>, where the site opens that gallery. Link-preview robots (WhatsApp, iMessage, Facebook,
X, Slack) do not run JavaScript or read the part of an address after "#", so a path of its own is what gives each gallery its card.
The slug rule must match gvSlug() in app/index.html."""
import argparse, html, json, os, re, sys, unicodedata
from PIL import Image

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60].strip("-") or "x"

e = lambda s: html.escape(str(s), quote=True)

def good(path):
    """A picture sharp enough to fill a 300 x 630 strip: at least 600 px on its short side and not a tiny file."""
    try:
        if os.path.getsize(path) < 60000: return False
        with Image.open(path) as t: return min(t.size) >= 600
    except OSError: return False

def collage(site, ids, out):
    im = Image.new("RGB", (1200, 630), "#15130f"); w0 = 1200 // len(ids)
    for k, i in enumerate(ids):
        t = Image.open(f"{site}/img/{i}.jpg").convert("RGB"); w, h = t.size; s = max(w0 / w, 630 / h)
        t = t.resize((round(w * s) + 1, round(h * s) + 1), Image.LANCZOS)
        l, tp = (t.width - w0) // 2, (t.height - 630) // 2
        im.paste(t.crop((l, tp, l + w0, tp + 630)), (k * w0, 0))
    im.save(out, quality=80, optimize=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--site", default="_site"); ap.add_argument("--base", default="https://makeyourown.gallery")
    a = ap.parse_args(); site, base = a.site, a.base.rstrip("/")
    gal = json.load(open("app/galleries.json", encoding="utf-8"))
    os.makedirs(f"{site}/img/og", exist_ok=True)
    seen, n = set(), 0
    for g in gal:
        sl = slug(g["title"])
        if sl in seen: sys.exit(f"duplicate gallery slug {sl}")
        seen.add(sl)
        ids = [i for r in g["rooms"] for i in r["items"] if good(f"{site}/img/{i}.jpg")]
        if len(ids) < 4: print("skipped (fewer than 4 pictures):", g["title"]); continue
        pick = [ids[k * len(ids) // 4] for k in range(4)]
        collage(site, pick, f"{site}/img/og/{sl}.jpg")
        title = f'{g["title"]} | makeyourown.gallery'
        desc = " ".join((g.get("blurb") or g.get("strap") or "A gallery on makeyourown.gallery.").split())
        if len(desc) > 200: desc = desc[:desc.rfind(" ", 0, 197)].rstrip(",;:.") + "…"
        url, img = f"{base}/gallery/{sl}/", f"{base}/img/og/{sl}.jpg"
        os.makedirs(f"{site}/gallery/{sl}", exist_ok=True)
        open(f"{site}/gallery/{sl}/index.html", "w", encoding="utf-8").write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<link rel="icon" href="/img/logo/favicon.svg">
<meta property="og:site_name" content="makeyourown.gallery"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{img}">
<noscript><meta http-equiv="refresh" content="0;url=/#v-{sl}"></noscript>
<script>location.replace("/#v-{sl}")</script>
<style>body{{margin:0;background:#15130f;color:#f2eee6;font:18px/1.6 system-ui,sans-serif;display:grid;place-items:center;min-height:100vh;text-align:center;padding:24px}}a{{color:#d4ab55}}</style></head>
<body><main><h1>{e(g["title"])}</h1><p>{e(desc)}</p><p><a href="/#v-{sl}">Open this gallery on makeyourown.gallery</a></p></main></body></html>
''')
        n += 1
    print(f"share cards: {n} gallery pages")

main()
