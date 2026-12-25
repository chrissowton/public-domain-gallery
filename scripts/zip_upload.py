"""Fast deploy: send the changed files as a few big zips instead of one FTP session per file.

Why: the host only lets a handful of FTP logins through per half minute and hangs a session after its
first transfer, so sending thousands of files one by one takes 2.5+ hours (runs 256 to 258 on 25 Dec).
A zip is one login and one transfer; a tiny PHP script on the site (random name, one-time key,
deleted at the end) unzips it into the web root.

Usage: python scripts/zip_upload.py SITE CHANGED.txt REMAINING.txt
Env: H U P (FTP host, user, password), D (remote dir, default "."), SITE_URL (default https://makeyourown.gallery/),
     BATCH_MB (default 150), FTP_TLS (default true).
Writes the files that could NOT be confirmed on the server to REMAINING.txt (so ftp_upload.sh can send those
one by one as before). Exits 0 as long as it could write that list.
"""
import functools, json, os, secrets, subprocess, sys, tempfile, time, urllib.parse, urllib.request, zipfile

print = functools.partial(print, flush=True)
SITE, LIST, REMAINING = sys.argv[1:4]
H, U, P = (os.environ.get(k, "") for k in ("H", "U", "P"))
D = os.environ.get("D", ".")
TLS = os.environ.get("FTP_TLS", "true")
URL = os.environ.get("SITE_URL", "https://makeyourown.gallery/")
BATCH = int(float(os.environ.get("BATCH_MB", "150")) * 1024 * 1024)
KEY = secrets.token_hex(16)
NAME = "_unpack_" + secrets.token_hex(6) + ".php"

PHP = r"""<?php
// One-time unzip helper written by the deploy workflow; deleted when the deploy ends.
header('Content-Type: application/json');
if (!hash_equals('%KEY%', (string)($_GET['k'] ?? ''))) { http_response_code(403); echo '{"ok":false,"err":"key"}'; exit; }
if (isset($_GET['fin'])) { @unlink(__FILE__); echo '{"ok":true,"deleted":true}'; exit; }
@set_time_limit(0); @ini_set('memory_limit', '512M');
$zip = basename((string)($_GET['z'] ?? ''));
if (!preg_match('/^_batch_[0-9a-f]+\.zip$/', $zip)) { echo '{"ok":false,"err":"name"}'; exit; }
$path = __DIR__ . '/' . $zip;
if (!class_exists('ZipArchive')) { echo '{"ok":false,"err":"no ZipArchive"}'; exit; }
$z = new ZipArchive();
if ($z->open($path) !== true) { echo '{"ok":false,"err":"open"}'; exit; }
$n = $z->numFiles; $done = 0; $bad = [];
for ($i = 0; $i < $n; $i++) {
  $name = $z->getNameIndex($i);
  if ($name === false || $name[0] === '/' || strpos($name, '..') !== false || substr($name, -1) === '/') { continue; }
  $dest = __DIR__ . '/' . $name;
  if (!is_dir(dirname($dest))) { @mkdir(dirname($dest), 0755, true); }
  $in = $z->getStream($name);
  if (!$in) { $bad[] = $name; continue; }
  $tmp = $dest . '.part';
  $out = fopen($tmp, 'wb');
  if (!$out) { fclose($in); $bad[] = $name; continue; }
  stream_copy_to_stream($in, $out); fclose($in); fclose($out);
  if (filesize($tmp) === $z->statIndex($i)['size'] && @rename($tmp, $dest)) { $done++; } else { @unlink($tmp); $bad[] = $name; }
}
$z->close(); @unlink($path);
echo json_encode(['ok' => count($bad) === 0, 'files' => $n, 'done' => $done, 'bad' => array_slice($bad, 0, 20)]);
"""


def lftp(cmds, limit):
    cmd = ("set ftp:ssl-force %s; set ssl:check-hostname no; set net:max-retries 3; set net:reconnect-interval-base 5; "
           "set net:timeout 30; set cmd:fail-exit true; %s; bye") % (TLS, cmds)
    r = subprocess.run(["timeout", str(limit), "lftp", "-u", "%s,%s" % (U, P), "-e", cmd, H], capture_output=True)
    return r.returncode == 0


def put(local, remote_name, limit):
    for n, wait in enumerate((20, 60, 120, 180), 1):   # the host sometimes refuses logins for a few minutes: back off
        if lftp('put -c -O "%s" "%s"' % (D, local), limit): return True
        print("  upload of %s failed (try %d), waiting %ds" % (remote_name, n, wait)); time.sleep(wait)
    return False


def call(zipname, fin=False):
    q = {"k": KEY, "z": zipname}
    if fin: q["fin"] = "1"
    url = URL + NAME + "?" + urllib.parse.urlencode(q)
    for n in range(1, 4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"Cache-Control": "no-cache"}), timeout=900))
        except Exception as e:
            print("  unzip call failed (try %d): %s" % (n, e)); time.sleep(10)
    return None


def finish(remaining):
    with open(REMAINING, "w") as f: f.write("".join(p + "\n" for p in remaining))
    print("%d files left for the one-by-one upload" % len(remaining))
    sys.exit(0)


files = [l.strip() for l in open(LIST) if l.strip()]
if not files: finish([])

# 1. put the helper on the site and check it answers
tmp = tempfile.mkdtemp()
helper = os.path.join(tmp, NAME)
open(helper, "w").write(PHP.replace("%KEY%", KEY))
print("== zip upload: %d files" % len(files))
if not put(helper, NAME, 120):
    print("could not upload the unzip helper"); finish(files)
probe = call("nope.zip")
if not probe or probe.get("err") != "name":
    print("unzip helper does not run on the host (%s); using one-by-one upload" % probe)
    if not call("x", fin=True): lftp('rm -f "%s/%s"' % (D, NAME), 60)
    finish(files)

# 2. batches of ~BATCH bytes
batches, cur, size = [], [], 0
for p in files:
    s = os.path.getsize(os.path.join(SITE, p))
    if cur and size + s > BATCH: batches.append(cur); cur, size = [], 0
    cur.append(p); size += s
if cur: batches.append(cur)
remaining = []
for i, b in enumerate(batches):
    name = "_batch_%s.zip" % secrets.token_hex(4)
    zp = os.path.join(tmp, name)
    t0 = time.time()
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_STORED) as z:
        for p in b: z.write(os.path.join(SITE, p), p)
    mb = os.path.getsize(zp) / 1048576
    ok = put(zp, name, 1500)
    res = call(name) if ok else None
    os.remove(zp)
    if res and res.get("ok"):
        print("batch %d/%d ok: %d files, %.0f MB in %ds" % (i + 1, len(batches), res["done"], mb, time.time() - t0))
    else:
        print("batch %d/%d FAILED (%s); its files go one by one" % (i + 1, len(batches), res))
        remaining += b
# 3. the manifest and version marker go last, in one more zip, so the live site only claims to be current when
#    everything else is up. (Only when every batch worked; otherwise ftp_upload.sh sends them after the stragglers.)
if not remaining:
    name = "_batch_%s.zip" % secrets.token_hex(4)
    zp = os.path.join(tmp, name)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_STORED) as z:
        for p in ("deploy-manifest.json", "version.json"): z.write(os.path.join(SITE, p), p)
    res = call(name) if put(zp, name, 300) else None
    if res and res.get("ok"): print("manifest and version marker published"); manifest_done = True
    else: print("could not publish the manifest through the helper (%s); ftp_upload.sh will" % res)
else:
    manifest_done = False
# 4. the helper deletes itself (no extra login); if that call fails, try once over FTP
fin = call("x", fin=True)
if not (fin and fin.get("deleted")):
    lftp('rm -f "%s/%s"' % (D, NAME), 60)
if manifest_done: open(REMAINING, "w").close(); print("done: no files left"); sys.exit(0)
finish(remaining)
