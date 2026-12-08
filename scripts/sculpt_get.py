"""Download the chosen sculpture scans (data/sculpt.select), simplify them for the web and save
library/sculpt/<id>.bin : compact mesh (quantised positions + 16-bit indices), standing upright,
scaled to the real height in metres. Format (little endian):
  'SCL1', uint32 nV, uint32 nT, float32 min[3], float32 size[3], uint16 pos[nV*3], uint16 idx[nT*3]"""
import json, os, struct, sys, urllib.request, io
import numpy as np, trimesh, fast_simplification
UA = "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"
sel = json.load(open("data/sculpt.select"))
os.makedirs("library/sculpt", exist_ok=True)
TARGET = int(os.environ.get("FACES", "60000"))
for s in sel:
    out = f"library/sculpt/{s['id']}.bin"
    if os.path.exists(out) and not s.get("redo"): continue
    print("get", s["id"], s["url"], file=sys.stderr)
    raw = urllib.request.urlopen(urllib.request.Request(s["url"], headers={"User-Agent": UA}), timeout=600).read()
    m = trimesh.load(io.BytesIO(raw), file_type="stl", force="mesh")
    m.merge_vertices()
    v, f = np.asarray(m.vertices, dtype=np.float64), np.asarray(m.faces)
    if len(f) > TARGET:
        v, f = fast_simplification.simplify(v.astype(np.float32), f.astype(np.int32), target_reduction=1 - TARGET / len(f))
        v = v.astype(np.float64)
    # orientation: chosen up axis (default z), optional flip and extra turn
    up = s.get("up", "z")
    if up == "z": v = v[:, [0, 2, 1]] * np.array([1, 1, -1])
    elif up == "x": v = v[:, [1, 0, 2]]
    if s.get("flip"): v[:, 1] *= -1; v[:, 2] *= -1
    t = np.radians(s.get("tilt", 0)); ct, st = np.cos(t), np.sin(t)
    v = np.stack([v[:, 0], v[:, 1] * ct - v[:, 2] * st, v[:, 1] * st + v[:, 2] * ct], 1)
    a = np.radians(s.get("turn", 0)); c, sn = np.cos(a), np.sin(a)
    v = np.stack([v[:, 0] * c + v[:, 2] * sn, v[:, 1], -v[:, 0] * sn + v[:, 2] * c], 1)
    lo, hi = v.min(0), v.max(0)
    v = (v - [(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2]) * (s["height"] / (hi[1] - lo[1]))
    if len(v) > 65535: raise SystemExit(f"{s['id']}: too many vertices {len(v)}")
    lo, hi = v.min(0), v.max(0); size = np.maximum(hi - lo, 1e-6)
    q = np.round((v - lo) / size * 65535).astype("<u2")
    with open(out, "wb") as fh:
        fh.write(b"SCL1" + struct.pack("<II", len(v), len(f)) + struct.pack("<6f", *lo, *size))
        fh.write(q.tobytes()); fh.write(np.asarray(f, dtype="<u2").tobytes())
    print(s["id"], len(v), len(f), os.path.getsize(out) // 1000, "KB", "extent", np.round(size, 2).tolist(), file=sys.stderr)
