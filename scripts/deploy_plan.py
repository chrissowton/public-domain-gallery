"""Work out which built files differ from the live site, so a deploy only uploads those.

Usage: python scripts/deploy_plan.py _site CHANGED.txt [--skip-images]
Writes the list of changed files (paths relative to _site) to CHANGED.txt and
the full manifest to _site/deploy-manifest.json (uploaded last, after everything else
has gone up, so a half-finished deploy is simply redone next time).
The live manifest is read over HTTPS; if it is missing, every file counts as changed.
"""
import urllib.error, functools, hashlib, json, os, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

MANIFEST = "deploy-manifest.json"
LIVE = os.environ.get("DEPLOY_LIVE_BASE", "https://makeyourown.gallery/") + MANIFEST


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


print = functools.partial(print, flush=True)  # show progress in the Actions log as it happens


def ftp_manifest():
    """Fetch deploy-manifest.json from the FTP account (env H, U, P, D as in ftp_upload.sh)."""
    import subprocess, tempfile
    H, U, P, D = (os.environ.get(k) for k in ("H", "U", "P", "D"))
    if not (H and U and P): raise RuntimeError("no FTP settings in the environment")
    tls = os.environ.get("FTP_TLS", "true")
    out = os.path.join(tempfile.mkdtemp(), MANIFEST)
    cmd = ("set ftp:ssl-force %s; set ssl:check-hostname no; set net:max-retries 3; set net:timeout 20; set cmd:fail-exit true; "
           'get -O "%s" "%s/%s"; bye') % (tls, os.path.dirname(out), D or ".", MANIFEST)
    r = subprocess.run(["lftp", "-u", "%s,%s" % (U, P), "-e", cmd, H], capture_output=True, timeout=120)
    if r.returncode != 0 or not os.path.exists(out):
        if b"No such file" in r.stderr or b"550" in r.stderr: return {}   # no manifest on the server yet
        raise RuntimeError("lftp failed (%d)" % r.returncode)
    return json.load(open(out))["files"]


def main(site, out, skip_images, marker_only=False):
    t0 = time.time()
    files = {}
    for root, dirs, names in os.walk(site):
        dirs.sort()
        for n in sorted(names):
            p = os.path.join(root, n)
            rel = os.path.relpath(p, site).replace(os.sep, "/")
            if rel in (MANIFEST, ".nojekyll"):
                continue
            files[rel] = sha1(p)
            if len(files) % 5000 == 0: print("hashed %d files (%ds)" % (len(files), time.time() - t0))
    print("hashed all %d files in %ds" % (len(files), time.time() - t0))
    if marker_only:
        with open(out, "w") as f: f.write("")
        with open(os.path.join(site, MANIFEST), "w") as f: json.dump({"files": files}, f, separators=(",", ":"))
        print("marker only: nothing to upload except the manifest and version.json"); return
    live = {}
    last = None
    got = False
    for attempt in range(3):   # the runner's network can drop out for a moment; retry before falling back
        try:
            req = urllib.request.Request(LIVE + "?cb=%d" % int.from_bytes(os.urandom(3), "big"), headers={"Cache-Control": "no-cache"})
            live = json.load(urllib.request.urlopen(req, timeout=20))["files"]
            print("live manifest:", len(live), "files"); got = True
            break
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 404: got = True; break    # genuinely no manifest yet
            time.sleep(10)
        except Exception as e:
            last = e
            time.sleep(10)
    if not got:
        # The host sometimes refuses connections from the GitHub runners over HTTPS while FTP still works,
        # so read the manifest from the FTP account instead.
        try:
            live = ftp_manifest()
            print("live manifest (via FTP):", len(live), "files"); got = True
        except Exception as e:
            print("could not read the live manifest over HTTPS (%s) or FTP (%s); stopping so the deploy can be re-run" % (last, e))
            sys.exit(1)
    if not live: print("no live manifest (%s): checking the live site file by file" % last)
    if not live:
        # No manifest yet: ask the live site for each file and keep only those that differ or are missing.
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
    main(a[0], a[1], "--skip-images" in sys.argv, "--marker-only" in sys.argv)
