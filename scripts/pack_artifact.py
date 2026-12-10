"""Build artifact-only files: ip/<name>.json (full images in one pack) and /tmp/artifact/library.json with 'ip' set.
usage: pack_artifact.py <packname> id1 id2 ..."""
import json, base64, sys, os
name, ids = sys.argv[1], sys.argv[2:]
os.makedirs("/tmp/artifact/ip", exist_ok=True)
import io
from PIL import Image
def small(i):
    im = Image.open(f"library/img/{i}.jpg").convert("RGB"); im.thumbnail((1400, 1400)); b = io.BytesIO(); im.save(b, "JPEG", quality=76, optimize=True); return base64.b64encode(b.getvalue()).decode()
pk = {i: small(i) for i in ids}
json.dump(pk, open(f"/tmp/artifact/ip/{name}.json", "w"), separators=(",", ":"))
src = "/tmp/artifact/library.json"
lib = json.load(open(src if os.path.exists(src) else "app/library.json"))
for p in lib["paintings"]:
    if p["id"] in pk: p["ip"] = f"ip/{name}.json"
json.dump(lib, open(src, "w"), ensure_ascii=False, separators=(",", ":"))
print(name, len(pk), os.path.getsize(f"/tmp/artifact/ip/{name}.json") // 1024, "KB")
