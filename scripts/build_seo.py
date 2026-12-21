"""Build static, crawlable pages for search engines into the built site (_site/), after scripts/build_pages.py.

  python scripts/build_seo.py            pilot: the artists listed in PILOT below, and all of their works
  python scripts/build_seo.py --all      every named artist and every painting in the library
  python scripts/build_seo.py --site _site --base https://makeyourown.gallery

Writes:  artists/index.html, artists/<slug>/index.html, art/<slug>-<id>/index.html, sitemap.xml, robots.txt
The pages are plain HTML with real text (from library.json and notes.json), a "View in the gallery" link into the
3D rooms (/#p-<id>), canonical URLs, Open Graph / Twitter tags and schema.org JSON-LD. No JavaScript, no new images:
previews use the existing img/<id>.jpg and img/th/<id>.webp files. Output is deterministic (no timestamps), so the
Hostinger upload can skip files whose size has not changed."""
import argparse, collections, html, json, os, re, sys, unicodedata

# Spelling variants of the same artist in the library -> the one name used for the artist page.
ALIASES = {
    "Michelangelo Buonarroti": "Michelangelo", "Botticelli": "Sandro Botticelli",
    "Rembrandt van Rijn": "Rembrandt", "Velázquez": "Diego Velázquez",
    "Francisco de Goya": "Francisco Goya", "Goya": "Francisco Goya",
    "Auguste Renoir": "Pierre-Auguste Renoir", "Edouard Manet": "Édouard Manet",
    "Joseph Mallord William Turner": "J. M. W. Turner", "Sir Peter Paul Rubens": "Peter Paul Rubens",
    "James Abbott McNeill Whistler": "James McNeill Whistler",
    "Jean Auguste Dominique Ingres": "Jean-Auguste-Dominique Ingres",
    "Francis Calcroft Turner": "Francis Calcraft Turner", "Samuel Finley Breese Morse": "Samuel F. B. Morse",
    "Arthur G. Dove": "Arthur Dove", "Harold J. W. Gilman": "Harold Gilman",
}
# The pilot: thirty of the best-known artists.
PILOT = ["Leonardo da Vinci", "Michelangelo", "Raphael", "Sandro Botticelli", "Titian", "Caravaggio", "Rembrandt",
         "Johannes Vermeer", "Diego Velázquez", "Francisco Goya", "Vincent van Gogh", "Claude Monet",
         "Pierre-Auguste Renoir", "Edgar Degas", "Édouard Manet", "Paul Cézanne", "Paul Gauguin", "Camille Pissarro",
         "Georges Seurat", "Katsushika Hokusai", "Utagawa Hiroshige", "J. M. W. Turner", "John Constable",
         "Pieter Bruegel the Elder", "Jan van Eyck", "Albrecht Dürer", "Peter Paul Rubens", "El Greco",
         "Gustav Klimt", "James McNeill Whistler"]
SKIP_ARTIST = re.compile(r"^(unknown|anonymous|attributed to|after |circle of|follower of|workshop of|studio of)", re.I)

e = lambda s: html.escape(str(s), quote=True)

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60] or "x"

def first_sentences(text, limit):
    text = " ".join(text.split())
    if len(text) <= limit: return text
    cut = text[:limit]
    m = max(cut.rfind(". "), cut.rfind("; "))
    if m > limit * 0.5: return cut[:m + 1]
    return cut[:cut.rfind(" ")].rstrip(",;:") + "…"

CSS = ("body{margin:0;background:#15130f;color:#f2eee6;font:17px/1.6 Georgia,'Times New Roman',serif}"
       "a{color:#d4ab55}main{max-width:860px;margin:0 auto;padding:24px 18px 60px}"
       "header.s{border-bottom:1px solid #3a342a;padding:12px 18px}header.s a{font:600 15px system-ui,sans-serif;text-decoration:none}"
       "h1{font-size:2rem;line-height:1.2;margin:.4em 0 .1em}h2{font-size:1.25rem;margin:1.6em 0 .4em;color:#d4ab55}"
       ".by{color:#b3aa9b;margin:0}.meta{color:#b3aa9b;font-size:.95rem}img.hero{max-width:100%;height:auto;max-height:80vh;display:block;margin:18px auto;background:#1e1b16}"
       ".cta{display:inline-block;background:#d4ab55;color:#15130f;font:700 16px system-ui,sans-serif;padding:11px 20px;border-radius:6px;text-decoration:none;margin:6px 0 14px}"
       "ul.g{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}"
       "ul.g li{font-size:.9rem;line-height:1.3}ul.g img{width:100%;height:150px;object-fit:cover;background:#1e1b16;display:block;margin-bottom:4px}"
       "ul.g a{text-decoration:none;color:#f2eee6}ul.l{padding-left:1.1em}footer{border-top:1px solid #3a342a;margin-top:40px;padding-top:14px;color:#b3aa9b;font-size:.85rem}")

def page(base, path, title, desc, body, image=None, og_type="article", jsonld=None):
    url = f"{base}/{path}"
    og = [("og:site_name", "makeyourown.gallery"), ("og:type", og_type), ("og:title", title), ("og:description", desc), ("og:url", url)]
    if image: og += [("og:image", f"{base}/{image}")]
    tw = [("twitter:card", "summary_large_image" if image else "summary"), ("twitter:title", title), ("twitter:description", desc)]
    if image: tw += [("twitter:image", f"{base}/{image}")]
    meta = "".join(f'<meta property="{k}" content="{e(v)}">' for k, v in og) + "".join(f'<meta name="{k}" content="{e(v)}">' for k, v in tw)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>' if jsonld else ""
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{e(url)}">'
            f'<link rel="icon" type="image/svg+xml" href="/img/logo/favicon.svg">{meta}{ld}<style>{CSS}</style></head><body>'
            f'<header class="s"><a href="/">makeyourown.gallery</a> · <a href="/artists/">Artists</a></header><main>{body}'
            f'<footer>Images: Wikimedia Commons and open-access museum collections (public domain). <a href="/">Make your own gallery</a> from over 10,000 public-domain paintings and walk through it in 3D.</footer></main></body></html>')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="_site"); ap.add_argument("--base", default="https://makeyourown.gallery")
    ap.add_argument("--all", action="store_true", help="every named artist, not just the pilot list")
    ap.add_argument("--notes", default="app/notes.json")
    a = ap.parse_args(); base = a.base.rstrip("/"); site = a.site
    lib = json.load(open(f"{site}/library.json", encoding="utf-8"))["paintings"]
    notes = json.load(open(a.notes, encoding="utf-8"))

    def artist_of(r): return ALIASES.get(r.get("a") or "", r.get("a") or "")
    by_artist = collections.defaultdict(list)
    for r in lib:
        n = artist_of(r)
        if not n or SKIP_ARTIST.search(n): continue
        if r["p"] == "Sculpture" or not os.path.exists(f"{site}/img/{r['id']}.jpg"): continue  # no flat image to show
        by_artist[n].append(r)
    names = sorted(by_artist) if a.all else [n for n in PILOT if n in by_artist]
    missing = [n for n in PILOT if n not in by_artist]
    if missing and not a.all: sys.exit(f"pilot artists not found in library: {missing}")

    def yr(r):
        m = re.search(r"\d{3,4}", r.get("d") or ""); return int(m.group()) if m else 9999
    def sortk(r): return (yr(r), r["t"])
    aslug = {}
    for n in names:
        s = slug(n); k = 2
        while s in aslug.values(): s = f"{slug(n)}-{k}"; k += 1
        aslug[n] = s
    pslug = {r["id"]: f"{slug(r['t'])}-{slug(r['id'])}" for n in names for r in by_artist[n]}

    urls, written = ["", "about.html"], 0
    def write(path, content):
        nonlocal written
        d = os.path.join(site, path); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(content); written += 1
        urls.append(path + "/")

    for n in names:
        works = sorted(by_artist[n], key=sortk)
        life = collections.Counter((r.get("ab"), r.get("ad")) for r in works if r.get("ab") or r.get("ad")).most_common(1)
        lifes = f" ({life[0][0][0] or '?'}–{life[0][0][1] or '?'})" if life else ""
        for r in works:
            nt = notes.get(r["id"], {}); about = nt.get("about", "")
            paras = [p for p in about.split("\n") if p.strip()]
            meta = [x for x in [r.get("d"), ", ".join(r.get("md") or []), (r.get("c") or [""])[0],
                                f"{round(r['h'])} × {round(r['w'])} cm" if r.get("h") and r.get("w") else ""] if x]
            title = f"{r['t']} by {n}" + (f" ({r['d']})" if r.get("d") else "") + " | makeyourown.gallery"
            desc = first_sentences(paras[0] if paras else f"{r['t']}, a public-domain work by {n}.", 158)
            spots = nt.get("spots", [])
            rel = [x for x in works if x["id"] != r["id"]]
            i = next((k for k, x in enumerate(works) if x["id"] == r["id"]), 0)
            rel = (works[i + 1:] + works[:i])[:8]
            srcs = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a></li>' for t, u in nt.get("src", []))
            body = (f'<p class="meta"><a href="/artists/{aslug[n]}/">{e(n)}</a></p><h1>{e(r["t"])}</h1>'
                    f'<p class="by">{e(n)}{e(lifes)}</p><p class="meta">{e(" · ".join(meta))}</p>'
                    f'<img class="hero" src="/img/{e(r["id"])}.jpg" alt="{e(r["t"])} by {e(n)}" width="800" height="{round(800 / r["ar"]) if r.get("ar") else 600}">'
                    f'<a class="cta" href="/#p-{e(r["id"])}">View in the gallery</a>'
                    + (f'<h2>About this painting</h2>' + "".join(f"<p>{e(p)}</p>" for p in paras) if paras else "")
                    + (f'<h2>Details to look for</h2><ul class="l">' + "".join(f'<li><b>{e(s["t"])}.</b> {e(s["d"])}</li>' for s in spots) + "</ul>" if spots else "")
                    + (f'<h2>Sources</h2><ul class="l">{srcs}</ul>' if srcs else "")
                    + (f'<p><a href="https://en.wikipedia.org/wiki/{e(r["wk"].replace(" ", "_"))}" rel="noopener">Wikipedia article</a></p>' if r.get("wk") else "")
                    + f'<h2>More by {e(n)}</h2><ul class="g">' + "".join(
                        f'<li><a href="/art/{pslug[x["id"]]}/"><img loading="lazy" src="/img/th/{e(x["id"])}.webp" alt="" width="150" height="150">{e(x["t"])}</a></li>' for x in rel) + "</ul>"
                    + f'<p><a href="/artists/{aslug[n]}/">All {len(works)} works by {e(n)}</a></p>')
            ld = {"@context": "https://schema.org", "@type": "VisualArtwork", "name": r["t"], "creator": {"@type": "Person", "name": n},
                  "image": f"{base}/img/{r['id']}.jpg", "url": f"{base}/art/{pslug[r['id']]}/", "description": desc}
            if r.get("d"): ld["dateCreated"] = r["d"]
            if r.get("md"): ld["artMedium"] = ", ".join(r["md"])
            write(f"art/{pslug[r['id']]}", page(base, f"art/{pslug[r['id']]}/", title, desc, body, f"img/{r['id']}.jpg", jsonld=ld))

        # artist page
        ys = [yr(r) for r in works if yr(r) != 9999]
        cols = [c for c, _ in collections.Counter((r.get("c") or [None])[0] for r in works if r.get("c")).most_common(4)]
        mds = [m for m, _ in collections.Counter(m for r in works for m in (r.get("md") or [])).most_common(3)]
        intro = (f"{n}{lifes}: {len(works)} public-domain work{'s' if len(works) != 1 else ''} in the makeyourown.gallery library"
                 + (f", dated {min(ys)} to {max(ys)}" if ys else "") + (f", mostly {', '.join(mds)}" if mds else "")
                 + (f", from {', '.join(cols)}" if cols else "") + ".")
        top = next((x for x in works if notes.get(x["id"], {}).get("about")), works[0])
        feat = first_sentences(notes.get(top["id"], {}).get("about", "").split("\n")[0], 400)
        title = f"{n}: paintings and artworks | makeyourown.gallery"
        desc = first_sentences(intro, 158)
        body = (f'<h1>{e(n)}</h1><p class="by">{e(lifes.strip())}</p><p>{e(intro)}</p>'
                f'<a class="cta" href="/#p-{e(top["id"])}">View in the gallery</a>'
                + (f'<h2>{e(top["t"])}</h2><p>{e(feat)} <a href="/art/{pslug[top["id"]]}/">Read more</a></p>' if feat else "")
                + f'<h2>All works</h2><ul class="g">' + "".join(
                    f'<li><a href="/art/{pslug[x["id"]]}/"><img loading="lazy" src="/img/th/{e(x["id"])}.webp" alt="{e(x["t"])}" width="150" height="150">{e(x["t"])}{" (" + e(x["d"]) + ")" if x.get("d") else ""}</a></li>' for x in works) + "</ul>")
        ld = {"@context": "https://schema.org", "@type": "Person", "name": n, "url": f"{base}/artists/{aslug[n]}/"}
        if life and life[0][0][0]: ld["birthDate"] = life[0][0][0]
        if life and life[0][0][1]: ld["deathDate"] = life[0][0][1]
        write(f"artists/{aslug[n]}", page(base, f"artists/{aslug[n]}/", title, desc, body, f"img/{top['id']}.jpg", "profile", ld))

    idx = ('<h1>Artists</h1><p>Public-domain painters in the makeyourown.gallery library. Pick one to see their works, read the notes, '
           'and hang them in your own 3D gallery.</p><ul class="l">' + "".join(
               f'<li><a href="/artists/{aslug[n]}/">{e(n)}</a> ({len(by_artist[n])})</li>' for n in names) + "</ul>")
    write("artists", page(base, "artists/", "Artists | makeyourown.gallery", "Browse painters in the makeyourown.gallery library of public-domain art, from Leonardo and Rembrandt to Van Gogh and Hokusai.", idx, "img/og-home.jpg", "website"))

    # Link-preview image for the home page and shared gallery links: a 1200x630 collage of four famous paintings.
    try:
        from PIL import Image
        ids = [next(x["id"] for x in sorted(by_artist[n], key=lambda r: r["id"]) if os.path.getsize(f"{site}/img/{x['id']}.jpg") > 2000)
               for n in ("Vincent van Gogh", "Johannes Vermeer", "Claude Monet", "Katsushika Hokusai") if n in by_artist]
        if len(ids) == 4:
            im = Image.new("RGB", (1200, 630), "#15130f")
            for k, i in enumerate(ids):
                t = Image.open(f"{site}/img/{i}.jpg").convert("RGB"); w, h = t.size; s = max(300 / w, 630 / h)
                t = t.resize((round(w * s) + 1, round(h * s) + 1)); l, tp = (t.width - 300) // 2, (t.height - 630) // 2
                im.paste(t.crop((l, tp, l + 300, tp + 630)), (k * 300, 0))
            im.save(f"{site}/img/og-home.jpg", quality=82)
    except Exception as ex: print("og-home.jpg not made:", ex)

    urls = sorted(set(urls), key=lambda u: (u != "", u))
    open(f"{site}/sitemap.xml", "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{e(base + '/' + u)}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(f"{site}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /review.html\nDisallow: /school/\n\nSitemap: {base}/sitemap.xml\n")
    print(f"seo: {len(names)} artists, {written - len(names) - 1} painting pages, {len(urls)} sitemap urls")

main()
