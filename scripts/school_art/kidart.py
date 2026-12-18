"""A tiny 'child at a table' renderer for the sample school gallery.

Everything here is drawn by code: wobbly outlines, scribbled fills that stray over the line, wax-crayon grain,
felt-tip overlaps, streaky poster paint and cut-paper collage. Nothing is copied from any real child's work or any
photograph; there are no input images at all, only random numbers and shapes.

Canvas.fill / Canvas.line take a medium name: crayon, felt, pencil, paint, pastel, wash (watercolour), collage.
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# ---------------------------------------------------------------- colours
C = dict(
    red=(214, 48, 44), orange=(240, 138, 30), yellow=(246, 212, 38), green=(58, 160, 62), lime=(140, 205, 70),
    blue=(44, 108, 208), sky=(108, 196, 240), purple=(124, 66, 168), pink=(238, 120, 168), brown=(132, 82, 48),
    black=(28, 28, 32), white=(250, 250, 246), grey=(140, 144, 150), peach=(244, 196, 160), tan=(214, 162, 116),
    cocoa=(160, 104, 64), dark=(104, 64, 40), navy=(30, 52, 110), teal=(30, 150, 150), maroon=(120, 30, 50),
    cream=(246, 234, 200), gold=(226, 170, 40), olive=(120, 130, 50), lilac=(184, 150, 220), coral=(240, 110, 90),
    sand=(232, 208, 150), forest=(30, 100, 50), rose=(220, 80, 110), ink=(40, 44, 70),
)
SKINS = ["peach", "tan", "cocoa", "dark"]
HAIRS = ["black", "brown", "yellow", "orange", "dark", "gold", "grey"]


def col(c):
    return C[c] if isinstance(c, str) else tuple(c)


def mix(a, b, t):
    a, b = col(a), col(b)
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


def dark(c, t=.3):
    return mix(c, (20, 20, 30), t)


def light(c, t=.3):
    return mix(c, (255, 255, 250), t)


# ---------------------------------------------------------------- stroke font (capitals) for names and titles
def _arc(cx, cy, rx, ry, a0, a1, n=10):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


FONT = {
    "A": [[(0, 1), (.5, 0), (1, 1)], [(.2, .66), (.8, .66)]],
    "B": [[(0, 1), (0, 0), (.65, 0), (.88, .13), (.7, .46), (0, .5)], [(.7, .48), (1, .72), (.82, .94), (0, 1)]],
    "C": [[(1, .2), (.7, 0), (.3, 0), (0, .3), (0, .7), (.3, 1), (.7, 1), (1, .8)]],
    "D": [[(0, 0), (0, 1), (.6, 1), (1, .7), (1, .3), (.6, 0), (0, 0)]],
    "E": [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, .5), (.7, .5)]],
    "F": [[(1, 0), (0, 0), (0, 1)], [(0, .5), (.7, .5)]],
    "G": [[(1, .2), (.7, 0), (.3, 0), (0, .3), (0, .7), (.3, 1), (.7, 1), (1, .72), (1, .52), (.55, .52)]],
    "H": [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .5), (1, .5)]],
    "I": [[(.5, 0), (.5, 1)], [(.2, 0), (.8, 0)], [(.2, 1), (.8, 1)]],
    "J": [[(.8, 0), (.8, .75), (.55, 1), (.25, 1), (0, .75)]],
    "K": [[(0, 0), (0, 1)], [(1, 0), (0, .58)], [(.25, .42), (1, 1)]],
    "L": [[(0, 0), (0, 1), (.9, 1)]],
    "M": [[(0, 1), (0, 0), (.5, .62), (1, 0), (1, 1)]],
    "N": [[(0, 1), (0, 0), (1, 1), (1, 0)]],
    "O": [_arc(.5, .5, .5, .5, 0, 360, 16)],
    "P": [[(0, 1), (0, 0), (.75, 0), (1, .22), (.75, .5), (0, .5)]],
    "Q": [_arc(.5, .5, .5, .5, 0, 360, 16), [(.6, .7), (1, 1.05)]],
    "R": [[(0, 1), (0, 0), (.75, 0), (1, .22), (.75, .5), (0, .5)], [(.4, .5), (1, 1)]],
    "S": [[(1, .18), (.7, 0), (.25, 0), (0, .2), (.25, .45), (.75, .55), (1, .8), (.75, 1), (.3, 1), (0, .84)]],
    "T": [[(0, 0), (1, 0)], [(.5, 0), (.5, 1)]],
    "U": [[(0, 0), (0, .7), (.3, 1), (.7, 1), (1, .7), (1, 0)]],
    "V": [[(0, 0), (.5, 1), (1, 0)]],
    "W": [[(0, 0), (.25, 1), (.5, .4), (.75, 1), (1, 0)]],
    "X": [[(0, 0), (1, 1)], [(1, 0), (0, 1)]],
    "Y": [[(0, 0), (.5, .5), (1, 0)], [(.5, .5), (.5, 1)]],
    "Z": [[(0, 0), (1, 0), (0, 1), (1, 1)]],
    "2": [[(0, .2), (.3, 0), (.7, 0), (1, .25), (.8, .5), (0, 1), (1, 1)]],
    "6": [[(.9, .1), (.5, 0), (.15, .25), (0, .65), (.2, .95), (.6, 1), (.95, .8), (.8, .55), (.4, .55), (.05, .7)]],
    "!": [[(.5, 0), (.5, .65)], [(.5, .92), (.5, 1)]],
    "'": [[(.5, 0), (.45, .3)]],
    ",": [[(.5, .9), (.4, 1.15)]],
    ".": [[(.5, .95), (.5, 1)]],
}


# ---------------------------------------------------------------- the canvas
class Canvas:
    def __init__(self, W, H, seed=1, paper="white", tooth=1.0, fmed="crayon", lmed="crayon", wob=1.0):
        self.W, self.H = W, H
        self.rng = random.Random(seed)
        self.nr = np.random.default_rng(seed)
        self.fmed, self.lmed, self.wob = fmed, lmed, wob
        self.ws = 1.0  # this child's line weight
        # paper tooth (a fixed pattern, so every crayon stroke catches the same bumps)
        g = self.nr.random((H, W)).astype(np.float32)
        gi = Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))
        g = np.asarray(gi, dtype=np.float32)
        g = (g - g.mean()) / (g.std() + 1e-6)
        self.grain = np.clip(.5 + .27 * g * tooth, 0, 1)
        gf = np.asarray(Image.fromarray((self.nr.random((H, W)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.55)), np.float32)
        gf = (gf - gf.mean()) / (gf.std() + 1e-6)
        self.grain_f = np.clip(.5 + .24 * gf * tooth, 0, 1)
        # horizontal / vertical brush streaks
        sh = Image.fromarray((self.nr.random((H, max(4, W // 60))) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        sv = Image.fromarray((self.nr.random((max(4, H // 60), W)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        self.streak = {"h": np.asarray(sh, dtype=np.float32) / 255, "v": np.asarray(sv, dtype=np.float32) / 255}
        def lowf(div):
            im = Image.fromarray((self.nr.random((max(3, H // div), max(3, W // div))) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
            return np.asarray(im, np.float32) / 255
        self.blot, self.blot2 = lowf(90), lowf(26)
        base = np.array(col(paper), np.float32)
        self.a = np.empty((H, W, 3), np.float32)
        self.a[:] = base
        # paper: faint grain, a few fibres, uneven light
        self.a *= (1 + .035 * (self.grain - .5))[..., None]
        if paper != "white":
            # sugar paper: darker and lighter flecks
            fl = self.nr.random((H, W)) < .0022
            fl = np.asarray(Image.fromarray((fl * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)), np.float32) / 255
            self.a *= (1 - .55 * fl)[..., None]
        # a few paper fibres
        fib = Image.new('L', (W, H), 0)
        fd = ImageDraw.Draw(fib)
        for _ in range(int(W * H / 7000)):
            x, y = self.rng.randrange(W), self.rng.randrange(H)
            ln = self.rng.randint(5, 16)
            ang = self.rng.random() * 6.28
            fd.line((x, y, x + ln * math.cos(ang), y + ln * math.sin(ang)), fill=255, width=1)
        fib = np.asarray(fib, np.float32) / 255
        self.a *= (1 - .035 * fib)[..., None]
        self.paper_col = base
        self.paper0 = self.a.copy()

    # ------------------------------------------------------------ helpers
    def _dense(self, pts, step=3.0, wob=0.0, closed=False):
        pts = [tuple(map(float, p)) for p in pts]
        if closed:
            pts = pts + [pts[0]]
        if len(pts) < 2:
            return pts
        # Catmull-Rom through the points
        P = [pts[0]] + pts + [pts[-1]]
        out = []
        for i in range(1, len(P) - 2):
            p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
            seg = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
            n = max(1, int(seg / step))
            for k in range(n):
                t = k / n
                t2, t3 = t * t, t * t * t
                out.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
        out.append(pts[-1])
        if wob > 0 and len(out) > 3:
            # low-frequency wobble along the normal
            L = [0.0]
            for i in range(1, len(out)):
                L.append(L[-1] + math.hypot(out[i][0] - out[i - 1][0], out[i][1] - out[i - 1][1]))
            knots = max(2, int(L[-1] / 55) + 2)
            kv = [self.rng.uniform(-1, 1) for _ in range(knots + 1)]
            res = []
            for i, (x, y) in enumerate(out):
                u = L[i] / max(L[-1], 1) * knots
                k = int(u)
                f = u - k
                f = (1 - math.cos(f * math.pi)) / 2
                o = kv[k] * (1 - f) + kv[min(k + 1, knots)] * f
                a, b = out[max(0, i - 1)], out[min(len(out) - 1, i + 1)]
                dx, dy = b[0] - a[0], b[1] - a[1]
                n = math.hypot(dx, dy) or 1
                res.append((x - dy / n * o * wob, y + dx / n * o * wob))
            out = res
        return out

    def _stamp(self, pts, widths):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        mw = max(widths)
        x0, y0 = int(max(0, min(xs) - mw - 3)), int(max(0, min(ys) - mw - 3))
        x1, y1 = int(min(self.W, max(xs) + mw + 4)), int(min(self.H, max(ys) + mw + 4))
        if x1 <= x0 or y1 <= y0:
            return None
        im = Image.new("L", (x1 - x0, y1 - y0), 0)
        d = ImageDraw.Draw(im)
        for (x, y), w in zip(pts, widths):
            r = w / 2
            d.ellipse((x - x0 - r, y - y0 - r, x - x0 + r, y - y0 + r), fill=255)
        im = im.filter(ImageFilter.GaussianBlur(.7))
        return x0, y0, np.asarray(im, np.float32) / 255

    def _apply(self, mk, c, med, p=1.0, direction="h", jitter=True):
        if mk is None:
            return
        x0, y0, m = mk
        h, w = m.shape
        x1, y1 = min(self.W, x0 + w), min(self.H, y0 + h)
        m = m[:y1 - y0, :x1 - x0]
        g = self.grain[y0:y1, x0:x1]
        c = np.array(col(c), np.float32)
        if jitter:
            c = np.clip(c + self.rng.uniform(-7, 7), 0, 255)
        if med == "crayon":
            cov = np.clip((p - g) * 5 + .5, 0, 1)
            st = self.streak[direction][y0:y1, x0:x1]
            a = m * cov * np.clip(.92 + .6 * (st - .5), .55, 1) * .97
        elif med == "pencil":
            gf = self.grain_f[y0:y1, x0:x1]
            cov = np.clip((p * .98 - gf) * 6 + .5, 0, 1)
            a = m * cov * .78
        elif med == "pastel":
            cov = np.clip((p * 1.1 - g) * 4 + .6, 0, 1)
            a = m * cov * .9
        elif med == "felt":
            a = m * (.80 + .08 * self.blot[y0:y1, x0:x1]) * (1 - .08 * g)
        elif med == "paint":
            st = self.streak[direction][y0:y1, x0:x1]
            bl = self.blot[y0:y1, x0:x1]
            cc = (c[None, None, :] * (1 + .2 * (st - .5) + .16 * (bl - .5))[..., None])
            a = np.clip((m - .3 - .25 * (self.blot2[y0:y1, x0:x1] - .5)) * 3, 0, 1) * .97
            reg = self.a[y0:y1, x0:x1]
            reg[:] = reg * (1 - a[..., None]) + np.clip(cc, 0, 255) * a[..., None]
            return
        elif med == "wash":
            a = m * (.5 + .12 * (g - .5))
        else:
            a = m * .95
        reg = self.a[y0:y1, x0:x1]
        reg[:] = reg * (1 - a[..., None]) + c * a[..., None]

    # ------------------------------------------------------------ strokes
    def line(self, pts, c, w=10, med=None, p=1.0, wob=None, taper=False, closed=False, direction="h"):
        med = med or self.lmed
        wob = (self.wob * 1.6 if wob is None else wob)
        k = {"crayon": 1.0, "felt": .62, "pencil": .32, "paint": 1.1, "pastel": 1.5, "wash": 1.2}.get(med, 1.0)
        w = w * k * self.ws
        dense = self._dense(pts, step=max(1.6, w * .22), wob=wob, closed=closed)
        n = len(dense)
        ws = []
        for i in range(n):
            t = i / max(1, n - 1)
            f = 1.0
            if taper:
                f = .25 + .75 * math.sin(math.pi * t) ** .6
            ws.append(max(1.2, w * f * (1 + .06 * math.sin(i * .21))))
        self._apply(self._stamp(dense, ws), c, med, p, direction)

    def scribble(self, poly, c, w=10, med=None, angle=None, gap=1.0, over=6, p=1.0, wob=None):
        """Colour a region in with back-and-forth hatching that strays a little over the edge."""
        med = med or self.fmed
        k = {"crayon": 1.0, "felt": .8, "pencil": .35, "pastel": 1.5, "paint": 3.2, "wash": 2.5}.get(med, 1.0)
        w = w * k * self.ws
        xs = [q[0] for q in poly]
        ys = [q[1] for q in poly]
        pad = int(over + w + 6)
        x0, y0 = int(max(0, min(xs) - pad)), int(max(0, min(ys) - pad))
        x1, y1 = int(min(self.W, max(xs) + pad)), int(min(self.H, max(ys) + pad))
        if x1 <= x0 or y1 <= y0:
            return
        bw, bh = x1 - x0, y1 - y0
        pm = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(pm).polygon([(q[0] - x0, q[1] - y0) for q in poly], fill=255)
        reg = pm.filter(ImageFilter.GaussianBlur(max(1.0, over * .8)))
        reg = np.asarray(reg, np.float32) / 255
        noise = self.nr.random((bh, bw)).astype(np.float32)
        noise = np.asarray(Image.fromarray((noise * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)), np.float32) / 255
        thr = .5 - (over / (over + 8)) * .42 + (noise - .5) * .9 * min(1, over / 12)
        reg = np.clip((reg - np.clip(thr, .05, .6)) * 8 + .5, 0, 1)
        if over <= 0:
            reg = np.asarray(pm, np.float32) / 255
        # hatch lines
        ang = math.radians(self.rng.uniform(-60, 60) if angle is None else angle + self.rng.uniform(-8, 8))
        cx, cy = bw / 2, bh / 2
        L = math.hypot(bw, bh) / 2 + 10
        hm = Image.new("L", (bw, bh), 0)
        hd = ImageDraw.Draw(hm)
        if med == 'felt':
            gap = min(gap, .85)
        sp = max(2.0, w * .72 * gap)
        t = -L
        flip = False
        ca, sa = math.cos(ang), math.sin(ang)
        path = []
        while t < L:
            a = (-L, t + self.rng.uniform(-sp * .25, sp * .25))
            b = (L, t + self.rng.uniform(-sp * .25, sp * .25))
            if flip:
                a, b = b, a
            for (u, v) in (a, b):
                path.append((cx + u * ca - v * sa, cy + u * sa + v * ca))
            flip = not flip
            t += sp
        # draw the zig-zag a stroke at a time: each one a little different in pressure and width
        for i in range(len(path) - 1):
            hd.line([path[i], path[i + 1]], fill=int(255 * self.rng.uniform(.72, 1.0)), width=max(1, int(w * self.rng.uniform(.85, 1.12))))
            r_ = w / 2
            hd.ellipse((path[i + 1][0] - r_, path[i + 1][1] - r_, path[i + 1][0] + r_, path[i + 1][1] + r_), fill=255)
        hm = hm.filter(ImageFilter.GaussianBlur(.6))
        mk = (x0, y0, np.asarray(hm, np.float32) / 255 * reg)
        direction = "h" if abs(math.cos(ang)) > .7 else "v"
        self._apply(mk, c, med, p, direction)

    def solid(self, poly, c, med="paint", edge=1.5, p=1.0, direction="h", alpha=1.0):
        """Flat colour (paint, wash, collage paper) with a slightly uneven edge."""
        xs = [q[0] for q in poly]
        ys = [q[1] for q in poly]
        pad = 8
        x0, y0 = int(max(0, min(xs) - pad)), int(max(0, min(ys) - pad))
        x1, y1 = int(min(self.W, max(xs) + pad)), int(min(self.H, max(ys) + pad))
        if x1 <= x0 or y1 <= y0:
            return
        pm = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(pm).polygon([(q[0] - x0, q[1] - y0) for q in poly], fill=255)
        pm = pm.filter(ImageFilter.GaussianBlur(edge))
        m = np.asarray(pm, np.float32) / 255 * alpha
        if med == "paint":
            rg = self.blot2[y0:y1, x0:x1]
            m = np.clip((m - .5 + (rg - .5) * .5 * min(2.5, self.wob)) * 5 + .5, 0, 1)
        if med == "wash":
            # watercolour: a paler wash with a slightly darker rim where the water pooled
            inner = np.asarray(pm.filter(ImageFilter.GaussianBlur(6)), np.float32) / 255
            rim = np.clip(m - inner, 0, 1) * 1.6
            m = np.clip(m * .62 + rim * .35, 0, 1)
        self._apply((x0, y0, m), c, med, p, direction)

    def paper(self, poly, c, shadow=True):
        """Cut-paper collage piece with fibres, a thin edge and a little shadow."""
        c = col(c)
        xs = [q[0] for q in poly]
        ys = [q[1] for q in poly]
        if shadow:
            sp = [(q[0] + 4, q[1] + 5) for q in poly]
            self.solid(sp, (60, 55, 50), med="wash", edge=3, alpha=.35)
        self.solid(poly, dark(c, .22), med="felt", edge=.8, alpha=1)
        inner = _inset(poly, 1.6)
        self._apply(self._poly_mask(inner), c, "flat")
        # fibre
        x0, y0 = int(max(0, min(xs))), int(max(0, min(ys)))
        x1, y1 = int(min(self.W, max(xs))), int(min(self.H, max(ys)))
        if x1 > x0 and y1 > y0:
            m = self._poly_mask(poly)
            if m is not None:
                _, _, mm = m
                g = self.grain[m[1]:m[1] + mm.shape[0], m[0]:m[0] + mm.shape[1]]
                reg = self.a[m[1]:m[1] + mm.shape[0], m[0]:m[0] + mm.shape[1]]
                reg *= (1 + .05 * (g - .5) * (mm > .5))[..., None]

    def _poly_mask(self, poly, blur=.6):
        xs = [q[0] for q in poly]
        ys = [q[1] for q in poly]
        x0, y0 = int(max(0, min(xs) - 3)), int(max(0, min(ys) - 3))
        x1, y1 = int(min(self.W, max(xs) + 4)), int(min(self.H, max(ys) + 4))
        if x1 <= x0 or y1 <= y0:
            return None
        pm = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(pm).polygon([(q[0] - x0, q[1] - y0) for q in poly], fill=255)
        pm = pm.filter(ImageFilter.GaussianBlur(blur))
        return x0, y0, np.asarray(pm, np.float32) / 255

    # ------------------------------------------------------------ the one-call shape helpers
    def shape(self, poly, fill=None, edge=None, w=9, ew=None, fmed=None, emed=None, gap=1.0, over=None, angle=None, p=1.0, hatch_w=None, knock=True):
        """Fill and/or outline a polygon in the canvas's current media."""
        fm = fmed or self.fmed
        em = emed or self.lmed
        if fill is not None:
            if knock and fm in ("crayon", "felt", "pencil", "pastel", "wash"):
                # a child colours inside each region, so whatever was drawn there before is not seen through the new colour
                mk = self._poly_mask(poly, blur=1.0)
                if mk is not None:
                    x0, y0, mm = mk
                    hh, ww = mm.shape
                    x1, y1 = min(self.W, x0 + ww), min(self.H, y0 + hh)
                    mm = mm[:y1 - y0, :x1 - x0, None]
                    self.a[y0:y1, x0:x1] = self.a[y0:y1, x0:x1] * (1 - mm) + self.paper0[y0:y1, x0:x1] * mm
            if fm == "collage":
                self.paper(poly, fill)
            elif fm in ("paint", "wash"):
                self.solid(poly, fill, med=fm, edge=1.3 * self.wob + .5, direction="h" if angle is None else ("h" if abs(math.cos(math.radians(angle))) > .7 else "v"))
            else:
                self.scribble(poly, fill, w=hatch_w or w, med=fm, angle=angle, gap=gap, over=(5 + 6 * self.wob) if over is None else over, p=p)
        if edge is not None and fm != "collage":
            self.line(poly, edge, w=ew or w * .75, med=em, closed=True, wob=self.wob * 1.2)

    def dot(self, x, y, r, c, med=None):
        self.line([(x - r * .3, y), (x + r * .3, y + r * .1)], c, w=r * 2, med=med or "felt", wob=0)

    def text(self, s, x, y, h, c, med="pencil", w=None, spacing=.25, slope=0, wob=2.0, width=.62):
        """Hand-lettering in capitals; wobbles on the baseline like a Year 2 title."""
        cx = x
        for ch in s.upper():
            if ch == " ":
                cx += h * width * .8
                continue
            g = FONT.get(ch)
            if g is None:
                continue
            gw = h * width
            ox = self.rng.uniform(-wob, wob)
            oy = self.rng.uniform(-wob, wob) + slope * (cx - x)
            sz = h * self.rng.uniform(.92, 1.08)
            for st in g:
                pts = [(cx + px * gw + ox, y + py * sz + oy) for px, py in st]
                self.line(pts, c, w=w or max(3, h * .13), med=med, wob=wob * .35)
            cx += gw + h * spacing

    # ------------------------------------------------------------ finishing
    def finish(self, vignette=.05, light_tilt=.03):
        a = self.a
        H, W = self.H, self.W
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a *= (1 - vignette * np.clip(r - .6, 0, 1))[..., None]
        a *= (1 + light_tilt * ((xx / W - .5) * .8 + (yy / H - .5) * .6))[..., None]
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.55))
        arr = np.asarray(im, np.float32)
        arr += self.nr.normal(0, 2.2, arr.shape[:2])[..., None] + self.nr.normal(0, 1.2, arr.shape)
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def _inset(poly, d):
    cx = sum(p[0] for p in poly) / len(poly)
    cy = sum(p[1] for p in poly) / len(poly)
    out = []
    for x, y in poly:
        dx, dy = x - cx, y - cy
        n = math.hypot(dx, dy) or 1
        out.append((x - dx / n * d, y - dy / n * d))
    return out


# ---------------------------------------------------------------- wobbly shapes
def ell(cv, cx, cy, rx, ry=None, rot=0, wob=None, n=40):
    ry = rx if ry is None else ry
    wob = cv.wob * .06 if wob is None else wob
    ph = [cv.rng.uniform(0, 6.28) for _ in range(3)]
    am = [cv.rng.uniform(.4, 1) * wob for _ in range(3)]
    pts = []
    for i in range(n):
        t = i / n * 2 * math.pi
        f = 1 + am[0] * math.sin(2 * t + ph[0]) + am[1] * math.sin(3 * t + ph[1]) + am[2] * math.sin(5 * t + ph[2])
        x, y = math.cos(t) * rx * f, math.sin(t) * ry * f
        c_, s_ = math.cos(rot), math.sin(rot)
        pts.append((cx + x * c_ - y * s_, cy + x * s_ + y * c_))
    return pts


def poly(cv, pts, wob=None, sub=6, closed=True):
    """A polygon whose straight edges bow a little, as if drawn freehand."""
    wob = cv.wob * 5 if wob is None else wob
    out = []
    P = list(pts)
    n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        if not closed and i == n - 1:
            break
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        k = max(1, min(sub, int(L / 40) + 1))
        bow = cv.rng.uniform(-1, 1) * wob * min(1, L / 120)
        for j in range(k):
            t = j / k
            nx, ny = -(b[1] - a[1]) / (L or 1), (b[0] - a[0]) / (L or 1)
            f = math.sin(math.pi * t) * bow
            out.append((a[0] + (b[0] - a[0]) * t + nx * f + cv.rng.uniform(-1, 1) * wob * .15,
                        a[1] + (b[1] - a[1]) * t + ny * f + cv.rng.uniform(-1, 1) * wob * .15))
    return out


def rect(cv, x0, y0, x1, y1, wob=None, lean=0):
    return poly(cv, [(x0 + lean, y0), (x1 + lean, y0), (x1, y1), (x0, y1)], wob)


def jit(cv, pts, a):
    return [(x + cv.rng.uniform(-a, a), y + cv.rng.uniform(-a, a)) for x, y in pts]


def cut(cv, pts, a=6):
    """Scissor-cut paper: straight edges, slightly uneven corners."""
    return jit(cv, pts, a)


def sm(cv, pts, step=7):
    """Round the corners of a polygon (Catmull-Rom) so a shoulder or a fringe is not a hard-edged box."""
    d = cv._dense(pts, step=step, wob=0, closed=True)
    return d[:-1]
