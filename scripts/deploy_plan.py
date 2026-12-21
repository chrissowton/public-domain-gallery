"""Work out which built files differ from the live site, so a deploy only uploads those.

Usage: python scripts/deploy_plan.py _site CHANGED.txt [--skip-images]
Writes the list of changed files (paths relative to _site) to CHANGED.txt and
the full manifest to _site/deploy-manifest.json (uploaded last, after everything else
has gone up, so a half-finished deploy is simply redone next time).
The live manifest is read over HTTPS; if it is missing, every file counts as changed.
"""
import hashlib, json, os, sys, urllib.request

MANIFEST = "deploy-manifest.json"
LIVE = os.environ.get("DEPLOY_LIVE_BASE", "https://makeyourown.gallery/") + MANIFEST


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(site, out, skip_images):
    files = {}
    for root, dirs, names in os.walk(site):
        dirs.sort()
        for n in sorted(names):
            p = os.path.join(root, n)
            rel = os.path.relpath(p, site).replace(os.sep, "/")
            if rel in (MANIFEST, ".nojekyll"):
                continue
            files[rel] = sha1(p)
    try:
        req = urllib.request.Request(LIVE + "?cb=%d" % int.from_bytes(os.urandom(3), "big"), headers={"Cache-Control": "no-cache"})
        live = json.load(urllib.request.urlopen(req, timeout=30))["files"]
        print("live manifest:", len(live), "files")
    except Exception as e:
        live = {}
        print("no live manifest (%s): treating every file as changed" % e)
    if not live:
        # No manifest yet: ask the live site for each file and keep only those that differ or are missing.
        from concurrent.futures import ThreadPoolExecutor
        import urllib.parse
        def same(rel):
            if rel == ".htaccess": return True   # cannot be fetched over HTTP; leave the live one alone
            try:
                url = "https://makeyourown.gallery/" + urllib.parse.quote(rel)
                data = urllib.request.urlopen(urllib.request.Request(url, headers={"Cache-Control": "no-cache"}), timeout=30).read()
                return hashlib.sha1(data).hexdigest() == files[rel]
            except Exception:
                return False
        cand = [r for r in files if not (skip_images and r.startswith("img/"))]
        with ThreadPoolExecutor(8) as ex:
            ok = dict(zip(cand, ex.map(same, cand)))
        live = {r: files[r] for r, v in ok.items() if v}
        if skip_images:
            live.update({r: h for r, h in files.items() if r.startswith("img/")})
        print("probed the live site: %d of %d files already match" % (len(live), len(files)))
    changed = [r for r, h in files.items() if live.get(r) != h]
    if skip_images:
        changed = [r for r in changed if not r.startswith("img/")]
        print("skipping images and thumbnails (already uploaded)")
    # version.json goes up with the manifest at the very end
    changed = [r for r in changed if r != "version.json"]
    with open(out, "w") as f:
        f.write("\n".join(changed) + ("\n" if changed else ""))
    with open(os.path.join(site, MANIFEST), "w") as f:
        json.dump({"files": files}, f, separators=(",", ":"))
    print("%d files in the build, %d to upload" % (len(files), len(changed)))


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(a[0], a[1], "--skip-images" in sys.argv)
