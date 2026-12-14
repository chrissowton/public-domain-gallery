#!/usr/bin/env python3
"""Build app/library-hashes.json: a 64-bit difference hash for every library image, so the upload screen can tell
when a member uploads something already in our library. Same algorithm as supabase/functions/screen-upload/lib.mjs.
Usage: python3 scripts/make_library_hashes.py [image_dir] [out_file]   (defaults: library/img, app/library-hashes.json)
Run again whenever images are added."""
import json, os, sys
from PIL import Image

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "library/img"
    out = sys.argv[2] if len(sys.argv) > 2 else "app/library-hashes.json"
    res = {}
    for f in sorted(os.listdir(src)):
        if f.lower().endswith((".jpg", ".jpeg", ".png")):
            try:
                im = Image.open(os.path.join(src, f)); im.draft("L", (640, 640))  # fast JPEG decode at reduced size
                im.load()
                res[os.path.splitext(f)[0]] = dhash(im)
            except Exception as e:
                print("skip", f, e, file=sys.stderr)
    with open(out, "w") as fh: json.dump(res, fh, separators=(",", ":"), sort_keys=True)
    print(len(res), "hashes written to", out)

def dhash(im):
    im = im.convert("L"); w, h = im.size; px = im.load()
    cell = [[0.0] * 9 for _ in range(8)]
    for cy in range(8):
        y0 = h * cy // 8; y1 = max(y0 + 1, h * (cy + 1) // 8)
        for cx in range(9):
            x0 = w * cx // 9; x1 = max(x0 + 1, w * (cx + 1) // 9)
            s = n = 0
            for y in range(y0, y1):
                for x in range(x0, x1):
                    s += px[x, y]; n += 1
            cell[cy][cx] = s / n
    bits = "".join("1" if cell[y][x] > cell[y][x + 1] else "0" for y in range(8) for x in range(8))
    return "".join("%x" % int(bits[i:i + 4], 2) for i in range(0, 64, 4))

if __name__ == "__main__": main()
