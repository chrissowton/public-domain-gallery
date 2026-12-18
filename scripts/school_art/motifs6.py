"""Year 6 motifs: sketched first, proportions mostly right, shading attempted, backgrounds filled in."""
import math

from kidart import C, col, dark, light, mix, ell, poly, rect, jit, sm


# ---------------------------------------------------------------- general helpers
def egg(cv, cx, cy, rx, ry, jaw=.22, n=36, wob=None):
    wob = cv.wob * .02 if wob is None else wob
    pts = []
    for i in range(n):
        t = i / n * 2 * math.pi
        x, y = math.cos(t), math.sin(t)
        narrow = 1 - jaw * max(0, y) ** 1.6
        f = 1 + cv.rng.uniform(-wob, wob)
        pts.append((cx + x * rx * narrow * f, cy + y * ry * f))
    return pts


def sky_bands(cv, y0, y1, colours, med=None, w=12, angle=0, gap=.7):
    n = len(colours)
    h = (y1 - y0) / n
    for i, c in enumerate(colours):
        top = y0 + i * h - (h * .25 if i else 0)
        cv.scribble([(-10, top), (cv.W + 10, top), (cv.W + 10, y0 + (i + 1) * h + h * .25), (-10, y0 + (i + 1) * h + h * .25)], c, w=w, med=med or cv.fmed, angle=angle, gap=gap, over=3)


def ridge(cv, y, amp, n=7, x0=-20, x1=None, bottom=None, phase=None):
    x1 = cv.W + 20 if x1 is None else x1
    bottom = cv.H + 10 if bottom is None else bottom
    ph = cv.rng.uniform(0, 6) if phase is None else phase
    pts = []
    k = 24
    for i in range(k + 1):
        t = i / k
        pts.append((x0 + (x1 - x0) * t, y - amp * (math.sin(t * n + ph) * .6 + math.sin(t * n * 2.3 + ph * 1.7) * .4)))
    return pts + [(x1, bottom), (x0, bottom)]


def hill(cv, y, amp, c, shade=None, med=None, w=12, n=5, edge=True, bottom=None):
    p = ridge(cv, y, amp, n=n, bottom=bottom)
    cv.shape(p, fill=c, edge=dark(c, .35) if edge else None, w=w, ew=6, fmed=med, gap=.65, over=3, hatch_w=w)
    return p


def puff(cv, x, y, s=1.0, c="white", edge="grey", w=11):
    parts = [(-60, 10, 38), (-22, -14, 46), (28, -8, 42), (66, 12, 32)]
    pts = []
    for (dx, dy, r) in parts:
        pts.append((x + dx * s, y + dy * s, r * s))
    P = []
    for (cx, cy, r) in pts:
        P += [(cx + math.cos(math.pi + a / 8 * math.pi) * r, cy + math.sin(math.pi + a / 8 * math.pi) * r) for a in range(0, 9)]
    P += [(pts[-1][0], pts[-1][1] + 22 * s), (pts[0][0], pts[0][1] + 22 * s)]
    cv.shape(P, fill=c, edge=edge, w=w, ew=5, over=3, gap=.6)


def tree6(cv, x, yb, h, leaf="green", trunk="brown", kind="round", dabs=True, bare=False):
    tw = h * .06
    cv.shape(poly(cv, [(x - tw, yb), (x - tw * .6, yb - h * .55), (x + tw * .6, yb - h * .55), (x + tw, yb)], wob=2), fill=trunk, edge=dark(trunk), w=9, ew=6, gap=.6)
    for s in (-1, 1):
        cv.line([(x, yb - h * .45), (x + s * h * .16, yb - h * .66)], trunk, w=7, wob=1)
    if bare:
        for s in (-1, 0, 1):
            cv.line([(x, yb - h * .5), (x + s * h * .2, yb - h * .95)], trunk, w=6, wob=1.2)
        return
    if kind == "round":
        blobs = [(0, -.7, .26), (-.17, -.6, .21), (.17, -.6, .21), (0, -.86, .2), (-.12, -.78, .2), (.13, -.8, .2)]
    elif kind == "pine":
        for k in range(4):
            yy = yb - h * (.35 + k * .17)
            wd = h * (.3 - k * .06)
            cv.shape(poly(cv, [(x - wd, yy), (x, yy - h * .28), (x + wd, yy)], wob=2), fill=leaf if k % 2 else dark(leaf, .12), edge=dark(leaf, .4), w=10, ew=6, gap=.6, over=2)
        return
    else:
        blobs = [(0, -.75, .3), (-.2, -.62, .2), (.2, -.62, .2)]
    for (dx, dy, r) in blobs:
        cv.shape(ell(cv, x + dx * h, yb + dy * h, r * h, wob=.05), fill=mix(leaf, "lime", cv.rng.uniform(0, .35)), edge=None, w=9, gap=.6, over=3)
    cv.line(ell(cv, x, yb - h * .74, h * .3, h * .27, wob=.1, n=18), dark(leaf, .45), w=8, med="pencil", wob=1)
    if dabs:
        for _ in range(16):
            ax, ay = x + cv.rng.uniform(-.3, .3) * h, yb - h * .74 + cv.rng.uniform(-.25, .2) * h
            cv.dot(ax, ay, 5, light(leaf, .3) if cv.rng.random() < .5 else dark(leaf, .25))


def house6(cv, x, yb, w, h, wall="red", roof="brown", door="blue", side=True, bricks=False, windows=2, floors=2):
    """Front wall, a side wall in shadow and a pitched roof: a little perspective, a little wrong."""
    x0, x1 = x - w / 2, x + w / 2
    yt = yb - h
    sd = w * .35 if side else 0
    if side:
        sw = [(x1, yt), (x1 + sd, yt - h * .08), (x1 + sd, yb - h * .08), (x1, yb)]
        cv.shape(poly(cv, sw, wob=2), fill=dark(wall, .28), edge=dark(wall, .5), w=9, ew=6, gap=.6)
    cv.shape(poly(cv, [(x0, yt), (x1, yt), (x1, yb), (x0, yb)], wob=2), fill=wall, edge=dark(wall, .5), w=9, ew=6, gap=.6)
    if bricks:
        for r_ in range(int(h / 26)):
            yy = yt + 12 + r_ * 26
            cv.line([(x0 + 4, yy), (x1 - 4, yy)], dark(wall, .35), w=4, med="pencil", wob=.5)
            for k in range(int(w / 60)):
                xx = x0 + (r_ % 2) * 30 + k * 60 + 20
                if xx < x1 - 6:
                    cv.line([(xx, yy), (xx, yy + 26)], dark(wall, .35), w=4, med="pencil", wob=.3)
    ry = yt - h * .42
    rf = [(x0 - 18, yt + 4), (x - w * .1, ry), (x1 + sd * .6 + 6, ry - h * .03), (x1 + 18, yt + 4)]
    cv.shape(poly(cv, rf, wob=2), fill=roof, edge=dark(roof, .45), w=10, ew=6, gap=.6)
    if side:
        cv.shape(poly(cv, [(x1 + 18, yt + 4), (x1 + sd * .6 + 6, ry - h * .03), (x1 + sd + 12, yt - h * .08), (x1 + sd, yt - h * .06)], wob=1), fill=dark(roof, .25), edge=dark(roof, .5), w=9, ew=6, over=2)
    cv.shape(poly(cv, [(x + w * .22, ry + h * .12), (x + w * .22, ry - h * .14), (x + w * .32, ry - h * .14), (x + w * .32, ry + h * .08)], wob=1), fill="grey", edge="black", w=8, ew=5, over=1)
    dw, dh = w * .16, h * .46
    dx = x + (w * .05 if windows else 0)
    cv.shape(poly(cv, [(dx - dw / 2, yb - dh), (dx + dw / 2, yb - dh), (dx + dw / 2, yb), (dx - dw / 2, yb)], wob=1.5), fill=door, edge=dark(door, .5), w=9, ew=6, gap=.6)
    cv.dot(dx + dw * .3, yb - dh * .45, 5, "gold")
    wy = [yt + h * .2] + ([yt + h * .62] if floors > 1 else [])
    wx = [x - w * .3, x + w * .3]
    for ya in wy:
        for xa in wx:
            if abs(xa - dx) < dw * 1.2 and ya > yb - dh - 10:
                continue
            s = w * .075
            cv.shape(rect(cv, xa - s, ya - s * 1.2, xa + s, ya + s * 1.2, wob=1), fill=mix("sky", "yellow", .3 if cv.rng.random() < .3 else 0), edge="black", w=8, ew=5, gap=.6, over=1)
            cv.line([(xa - s, ya), (xa + s, ya)], "black", w=4, med="pencil", wob=.2)
            cv.line([(xa, ya - s * 1.2), (xa, ya + s * 1.2)], "black", w=4, med="pencil", wob=.2)
            cv.line([(xa - s * 1.2, ya + s * 1.3), (xa + s * 1.2, ya + s * 1.3)], "grey", w=7, wob=.4)


def sun6(cv, x, y, r, c="yellow", halo=True):
    if halo:
        for k, t in ((2.2, .75), (1.6, .45)):
            cv.shape(ell(cv, x, y, r * k, wob=.02), fill=light(c, t), w=14, over=2, gap=.7, fmed=cv.fmed if cv.fmed != "paint" else "wash")
    cv.shape(ell(cv, x, y, r, wob=.02), fill=c, edge="orange", w=11, ew=7, gap=.6)


def bird6(cv, x, y, s=1.0, c="black"):
    cv.line([(x - 30 * s, y), (x - 15 * s, y - 14 * s), (x, y), (x + 15 * s, y - 14 * s), (x + 30 * s, y)], c, w=6, med="pencil", wob=.5)


# ---------------------------------------------------------------- people
def _ear(cv, x, y, r, skin):
    cv.shape(ell(cv, x, y, r * .4, r * .7, wob=.03, n=14), fill=skin, edge=dark(skin, .4), w=7, ew=5, over=1)


def portrait6(cv, x, y, hh, skin="peach", hair="brown", style="short", top="blue", expr="smile", glasses=False, shade=True,
              iris="brown", lash=False, collar=True, beard=None, hat=None, tie=None, ears=True, freckles=False):
    """Head and shoulders. (x, y) is the middle of the face; hh is the head height."""
    sk = col(skin)
    rx, ry = hh * .36, hh * .5
    # shoulders and neck
    shy = y + hh * .98
    sh = [(x - hh * .22, y + hh * .5), (x + hh * .22, y + hh * .5), (x + hh * .5, shy), (x + hh * 1.1, shy + hh * .22), (x + hh * 1.2, y + hh * 1.9), (x - hh * 1.2, y + hh * 1.9), (x - hh * 1.1, shy + hh * .22), (x - hh * .5, shy)]
    # hair behind
    if style in ("long", "bob", "afro", "curly", "bun", "plaits"):
        bw = {"long": 1.25, "bob": 1.1, "afro": 1.35, "curly": 1.25, "bun": 1.08, "plaits": 1.12}[style]
        bl = {"long": 1.75, "bob": .95, "afro": .95, "curly": 1.2, "bun": .5, "plaits": 1.1}[style]
        back = [(x - rx * bw, y - ry * .2), (x - rx * bw * .9, y - ry * .95), (x - rx * bw * .4, y - ry * 1.28), (x + rx * bw * .4, y - ry * 1.28), (x + rx * bw * .9, y - ry * .95), (x + rx * bw, y - ry * .2),
                (x + rx * bw * 1.02, y + ry * bl * .7), (x + rx * bw * .85, y + ry * bl), (x + rx * bw * .55, y + ry * bl * .96), (x - rx * bw * .55, y + ry * bl * .96), (x - rx * bw * .85, y + ry * bl), (x - rx * bw * 1.02, y + ry * bl * .7)]
        if style == "afro":
            back = [(x + math.cos(a / 20 * 2 * math.pi) * rx * 1.45, y - ry * .15 + math.sin(a / 20 * 2 * math.pi) * ry * 1.25) for a in range(20)]
        cv.shape(sm(cv, back) if style != "afro" else back, fill=hair, edge=dark(hair, .5), w=10, ew=6, gap=.55, over=3)
    cv.shape(sm(cv, sh), fill=top, edge=dark(top, .5), w=11, ew=6, gap=.55, over=3)
    if collar:
        cv.shape(poly(cv, [(x - hh * .26, y + hh * .5), (x, y + hh * .8), (x + hh * .26, y + hh * .5), (x + hh * .22, y + hh * .5), (x, y + hh * .66), (x - hh * .22, y + hh * .5)], wob=1), fill=light(top, .55), edge=dark(top, .5), w=6, ew=5, over=1, gap=.5)
    if tie:
        cv.shape(poly(cv, [(x - hh * .05, y + hh * .72), (x + hh * .05, y + hh * .72), (x + hh * .09, y + hh * 1.45), (x, y + hh * 1.55), (x - hh * .09, y + hh * 1.45)], wob=1), fill=tie, edge=dark(tie, .5), w=7, ew=5, over=1, gap=.5)
    # neck
    nk = [(x - hh * .17, y + hh * .3), (x + hh * .17, y + hh * .3), (x + hh * .2, y + hh * .72), (x, y + hh * .82), (x - hh * .2, y + hh * .72)]
    cv.shape(poly(cv, nk, wob=1), fill=sk, edge=dark(sk, .4), w=9, ew=5, gap=.55, over=2)
    cv.shape([(x - hh * .17, y + hh * .4), (x + hh * .17, y + hh * .4), (x + hh * .18, y + hh * .56), (x, y + hh * .64), (x - hh * .18, y + hh * .56)], fill=dark(sk, .22), w=8, gap=.9, over=0, fmed="pencil", knock=False)
    if ears:
        for s in (-1, 1):
            _ear(cv, x + s * rx * .98, y + ry * .06, hh * .17, sk)
    head = egg(cv, x, y, rx, ry, jaw=.26)
    cv.shape(head, fill=sk, edge=dark(sk, .4), w=10, ew=6, gap=.55, over=2)
    if shade:
        # one side of the face in shadow, as the art lesson said
        sd = [(x + rx * .55, y - ry * .55), (x + rx * 1.0, y - ry * .2), (x + rx * .85, y + ry * .55), (x + rx * .25, y + ry * .98), (x + rx * .5, y + ry * .3)]
        cv.shape(poly(cv, sd, wob=2), fill=dark(sk, .22), w=7, gap=.9, over=0, fmed="pencil", knock=False)
    # hair in front
    if style in ("short", "boy", "bob", "long", "plaits", "bun", "curly", "afro", "side"):
        hy0 = y - ry * .92
        fr = [(x - rx * 1.05, y - ry * .1), (x - rx * .98, y - ry * .85), (x - rx * .4, y - ry * 1.18), (x + rx * .4, y - ry * 1.18), (x + rx * .98, y - ry * .85), (x + rx * 1.05, y - ry * .1),
              (x + rx * .78, y - ry * .5), (x + rx * .3, y - ry * .72), (x - rx * .1, y - ry * .66), (x - rx * .6, y - ry * .55)]
        if style == "side":
            fr = [(x - rx * 1.05, y - ry * .05), (x - rx * .98, y - ry * .85), (x, y - ry * 1.2), (x + rx * .98, y - ry * .8), (x + rx * 1.05, y - ry * .05), (x + rx * .7, y - ry * .58), (x - rx * .1, y - ry * .74), (x - rx * .75, y - ry * .3)]
        cv.shape(sm(cv, fr), fill=hair, edge=dark(hair, .5), w=10, ew=6, gap=.5, over=2)
        for k in range(7):
            ax = x - rx * .8 + k * rx * .27
            cv.line([(ax, y - ry * 1.1), (ax + rx * .1 * (k - 3) * .3, y - ry * .62)], dark(hair, .35), w=4, med="pencil", wob=.6)
        if style == "bun":
            cv.shape(ell(cv, x, y - ry * 1.4, rx * .42), fill=hair, edge=dark(hair, .5), w=9, ew=6, over=1, gap=.5)
        if style == "plaits":
            for s in (-1, 1):
                for k in range(5):
                    cv.shape(ell(cv, x + s * rx * 1.15, y + ry * (.35 + k * .22), rx * .14, ry * .12, wob=.02, n=12), fill=hair, edge=dark(hair, .5), w=6, ew=5, over=0, gap=.5)
    if hat:
        cv.shape(poly(cv, [(x - rx * 1.15, y - ry * .55), (x + rx * 1.15, y - ry * .55), (x + rx * .95, y - ry * 1.4), (x - rx * .95, y - ry * 1.4)], wob=2), fill=hat, edge=dark(hat, .5), w=10, ew=6, over=2, gap=.5)
    # eyes
    ey = y - ry * .02
    ex = rx * .46
    for s in (-1, 1):
        ew, eh = rx * .3, rx * .15
        cv.shape(poly(cv, [(x + s * ex - ew, ey), (x + s * ex, ey - eh), (x + s * ex + ew, ey), (x + s * ex, ey + eh * .8)], wob=.6), fill="white", edge=None, w=6, over=0, fmed="felt")
        cv.shape(ell(cv, x + s * ex + s * -1 * 2, ey - 1, eh * .85, wob=.02, n=14), fill=iris, w=5, over=0, fmed="felt")
        cv.dot(x + s * ex - s * 2, ey - 1, eh * .42, "black")
        cv.dot(x + s * ex - s * 2 + eh * .25, ey - eh * .3, eh * .15, "white")
        cv.line([(x + s * ex - ew * 1.05, ey + 2), (x + s * ex - ew * .3, ey - eh * 1.1), (x + s * ex + ew * .5, ey - eh * 1.0), (x + s * ex + ew * 1.1, ey + 3)], "black", w=7, med="felt", wob=.3)
        cv.line([(x + s * ex - ew * .7, ey + eh * .6), (x + s * ex, ey + eh * .85), (x + s * ex + ew * .7, ey + eh * .5)], dark(sk, .45), w=5, med="pencil", wob=.2)
        if lash:
            for k in range(4):
                cv.line([(x + s * ex + (k - 1.5) * ew * .45, ey - eh * 1.05), (x + s * ex + (k - 1.5) * ew * .55 + s * 3, ey - eh * 1.7)], "black", w=4, med="felt", wob=.1)
        cv.line([(x + s * ex - ew * .9, ey - eh * 2.3), (x + s * ex, ey - eh * 2.9), (x + s * ex + ew * 1.0, ey - eh * 2.2)], dark(hair, .3), w=9, med="felt", wob=.5)
    # nose
    cv.line([(x - 2, ey + ry * .08), (x - rx * .12, ey + ry * .32), (x + rx * .04, ey + ry * .37), (x + rx * .16, ey + ry * .32)], dark(sk, .45), w=7, med="pencil", wob=.3)
    cv.dot(x - rx * .1, ey + ry * .36, 3.5, dark(sk, .5), med="felt")
    cv.dot(x + rx * .13, ey + ry * .36, 3.5, dark(sk, .5), med="felt")
    # mouth
    my = y + ry * .55
    lip = "rose" if skin in ("peach", "tan") else "maroon"
    if expr == "smile":
        cv.shape(poly(cv, [(x - rx * .38, my - 3), (x, my + 4), (x + rx * .38, my - 3), (x + rx * .3, my + ry * .1), (x, my + ry * .17), (x - rx * .3, my + ry * .1)], wob=.4), fill="white", edge=None, w=6, over=0, fmed="felt")
        cv.line([(x - rx * .4, my - 4), (x - rx * .2, my + 2), (x, my + 4), (x + rx * .2, my + 2), (x + rx * .4, my - 4)], lip, w=8, med="felt", wob=.3)
        cv.line([(x - rx * .35, my - 2), (x - rx * .15, my + ry * .1), (x + rx * .15, my + ry * .1), (x + rx * .35, my - 2)], lip, w=7, med="felt", wob=.3)
    elif expr == "grin":
        cv.shape(poly(cv, [(x - rx * .42, my - 4), (x, my + 2), (x + rx * .42, my - 4), (x + rx * .32, my + ry * .17), (x, my + ry * .24), (x - rx * .32, my + ry * .17)], wob=.4), fill="white", edge=lip, w=6, ew=6, over=0, fmed="felt")
        cv.line([(x - rx * .35, my + 4), (x + rx * .35, my + 4)], dark(sk, .3), w=3, med="pencil", wob=.1)
    else:
        cv.line([(x - rx * .3, my), (x + rx * .3, my - 1)], lip, w=9, med="felt", wob=.3)
    for s in (-1, 1):
        cv.solid(ell(cv, x + s * rx * .62, my - ry * .12, rx * .2, rx * .15, wob=.02, n=16), "rose" if skin in ("peach", "tan") else "coral", med="wash", edge=7, alpha=.55)
    if freckles:
        for _ in range(14):
            cv.dot(x + cv.rng.uniform(-rx * .55, rx * .55), ey + ry * .2 + cv.rng.uniform(-ry * .08, ry * .12), 2.2, dark(sk, .4), med="felt")
    if beard:
        cv.shape([(x - rx * .9, my - ry * .25), (x - rx * .6, y + ry * 1.0), (x, y + ry * 1.12), (x + rx * .6, y + ry * 1.0), (x + rx * .9, my - ry * .25), (x + rx * .5, my + ry * .02), (x, my - ry * .06), (x - rx * .5, my + ry * .02)], fill=beard, w=7, over=1, gap=.45, fmed="pencil")
    if glasses:
        for s in (-1, 1):
            cv.line(ell(cv, x + s * ex, ey - 2, rx * .38, rx * .3, wob=.02, n=18), "black", w=8, med="felt", wob=.4)
        cv.line([(x - ex + rx * .38, ey - 6), (x, ey - 8), (x + ex - rx * .38, ey - 6)], "black", w=7, med="felt", wob=.3)
        for s in (-1, 1):
            cv.line([(x + s * (ex + rx * .38), ey - 4), (x + s * rx * 1.05, ey - 6)], "black", w=6, med="felt", wob=.3)


def limb(cv, a, b, w, c, edge=None, med="felt"):
    cv.line([a, b], c, w=w, med=med, wob=.5)


class Fig:
    """A jointed figure: pose angles in degrees, 0 = hanging straight down, positive = swung forwards (to the right)."""

    def __init__(self, cv, x, y, u, pose, skin="peach", hair="brown", top="red", bottom="blue", shoes="black", socks=None, style="short", sleeves=True, dress=None, face=True, flip=1, head_tilt=0, hat=None):
        self.cv, self.u = cv, u
        self.x, self.y = x, y
        self.skin, self.hair, self.top, self.bottom, self.shoes, self.socks = skin, hair, top, bottom, shoes, socks or skin
        self.style, self.sleeves, self.dress, self.flip, self.hat = style, sleeves, dress, flip, hat
        self.pose = pose
        self.tilt = head_tilt

    def pt(self, o, ang, ln):
        a = math.radians(ang)
        return (o[0] + math.sin(a) * ln * self.flip, o[1] + math.cos(a) * ln)

    def draw(self):
        cv, u, P = self.cv, self.u, self.pose
        hip = (self.x, self.y)
        lean = P.get("lean", 0)
        sh = self.pt(hip, 180 - lean, u * .95)
        sh = (hip[0] + math.sin(math.radians(lean)) * u * .95 * self.flip, hip[1] - math.cos(math.radians(lean)) * u * .95)
        hd = (sh[0] + math.sin(math.radians(lean + self.tilt)) * u * .5 * self.flip, sh[1] - math.cos(math.radians(lean + self.tilt)) * u * .5)
        lw = u * .2
        # legs: back leg first
        legs = []
        for k in ("l", "r"):
            th = self.pt(hip, P.get(k + "th", 0), u * .78)
            sn = self.pt(th, P.get(k + "sh", 0), u * .74)
            legs.append((k, th, sn))
        for k, th, sn in legs:
            cv.line([hip, th], self.bottom, w=lw * 1.15, med="felt", wob=.4)
            cv.line([th, sn], self.socks, w=lw * .95, med="felt", wob=.4)
            ft = (sn[0] + self.flip * u * .26, sn[1] + u * .04)
            cv.shape(poly(cv, [(sn[0] - u * .08 * self.flip, sn[1] - u * .06), (sn[0] + u * .08 * self.flip, sn[1] - u * .06), ft, (sn[0] - u * .05 * self.flip, sn[1] + u * .1), ], wob=.6), fill=self.shoes, edge=None, w=7, over=0, fmed="felt")
        # arms behind the body
        arms = []
        for k in ("l", "r"):
            el = self.pt(sh, P.get(k + "ua", 0), u * .62)
            hnd = self.pt(el, P.get(k + "fa", 0), u * .58)
            arms.append((k, el, hnd))
        for k, el, hnd in arms[:1]:
            cv.line([sh, el], self.top if self.sleeves else self.skin, w=lw * .85, med="felt", wob=.3)
            cv.line([el, hnd], self.skin, w=lw * .7, med="felt", wob=.3)
            cv.dot(hnd[0], hnd[1], lw * .45, self.skin, med="felt")
        # body
        if self.dress:
            sk_ = [(sh[0] - u * .26, sh[1]), (sh[0] + u * .26, sh[1]), (hip[0] + u * .62, hip[1] + u * .1), (hip[0] - u * .62, hip[1] + u * .1), (hip[0] - u * .26, hip[1] - u * .05)]
            cv.shape(poly(cv, [(sh[0] - u * .24, sh[1]), (sh[0] + u * .24, sh[1]), (hip[0] + u * .2, hip[1] - u * .05), (hip[0] - u * .2, hip[1] - u * .05)], wob=1), fill=self.top, edge=dark(self.top, .5), w=9, ew=5, over=1, gap=.5)
            cv.shape(poly(cv, [(hip[0] - u * .2, hip[1] - u * .1), (hip[0] + u * .2, hip[1] - u * .1), (hip[0] + u * .75, hip[1] + u * .12), (hip[0] - u * .75, hip[1] + u * .12)], wob=1), fill=self.dress, edge=dark(self.dress, .45), w=9, ew=5, over=1, gap=.5)
        else:
            tw = u * .3
            tor = [(sh[0] - tw, sh[1]), (sh[0] + tw, sh[1]), (hip[0] + tw * .9, hip[1]), (hip[0] - tw * .9, hip[1])]
            cv.shape(poly(cv, tor, wob=1), fill=self.top, edge=dark(self.top, .5), w=10, ew=5, over=1, gap=.5)
            hp = [(hip[0] - tw * .95, hip[1] - u * .05), (hip[0] + tw * .95, hip[1] - u * .05), (hip[0] + tw * .95, hip[1] + u * .3), (hip[0] - tw * .95, hip[1] + u * .3)]
            cv.shape(poly(cv, hp, wob=1), fill=self.bottom, edge=dark(self.bottom, .5), w=9, ew=5, over=1, gap=.5)
        for k, el, hnd in arms[1:]:
            cv.line([sh, el], self.top if self.sleeves else self.skin, w=lw * .85, med="felt", wob=.3)
            cv.line([el, hnd], self.skin, w=lw * .7, med="felt", wob=.3)
            cv.dot(hnd[0], hnd[1], lw * .45, self.skin, med="felt")
        # neck and head
        cv.line([sh, (sh[0] + (hd[0] - sh[0]) * .5, sh[1] + (hd[1] - sh[1]) * .5)], self.skin, w=lw * .6, med="felt", wob=0)
        hr = u * .33
        hc = (hd[0], hd[1])
        cv.shape(ell(cv, hc[0], hc[1], hr * .95, hr, wob=.02), fill=self.skin, edge=dark(self.skin, .4), w=9, ew=6, over=1, gap=.5)
        if self.hat:
            cv.shape(poly(cv, [(hc[0] - hr * 1.0, hc[1] - hr * .15), (hc[0] + hr * 1.0, hc[1] - hr * .15), (hc[0] + hr * .8, hc[1] - hr * 1.0), (hc[0] - hr * .8, hc[1] - hr * 1.0)], wob=1), fill=self.hat, edge=dark(self.hat, .5), w=8, ew=5, over=1, gap=.5)
        else:
            self.hairdo(hc, hr)
        for s in (-1, 1):
            cv.dot(hc[0] + (s * .35 + self.flip * .12) * hr, hc[1] + hr * .0, 3.5, "black", med="felt")
        cv.line([(hc[0] - hr * .3 + self.flip * hr * .12, hc[1] + hr * .45), (hc[0], hc[1] + hr * .58), (hc[0] + hr * .3 + self.flip * hr * .12, hc[1] + hr * .43)], "red", w=5, med="felt", wob=.2)
        return hc, hr, sh, hip, arms, legs

    def hairdo(self, hc, hr):
        cv, s = self.cv, self.style
        c = self.hair
        if s == "bald":
            return
        cap = [(hc[0] + math.cos(math.pi + a / 12 * math.pi) * hr * 1.03, hc[1] + math.sin(math.pi + a / 12 * math.pi) * hr * 1.03) for a in range(13)]
        cap += [(hc[0] + hr * .8, hc[1] - hr * .2), (hc[0], hc[1] - hr * .5), (hc[0] - hr * .8, hc[1] - hr * .2)]
        if s in ("long", "pony"):
            cap = cap[:-3] + [(hc[0] + hr * 1.05, hc[1] + hr * 1.3), (hc[0] + hr * .8, hc[1] + hr * 1.3), (hc[0] + hr * .75, hc[1] - hr * .15), (hc[0] - hr * .75, hc[1] - hr * .15), (hc[0] - hr * .8, hc[1] + hr * 1.3), (hc[0] - hr * 1.05, hc[1] + hr * 1.3)]
        cv.shape(poly(cv, cap, wob=1.5), fill=c, edge=dark(c, .5), w=8, ew=5, over=1, gap=.5)
        if s == "pony":
            cv.line([(hc[0] - self.flip * hr * .9, hc[1] - hr * .6), (hc[0] - self.flip * hr * 1.7, hc[1] - hr * .2), (hc[0] - self.flip * hr * 1.7, hc[1] + hr * .9)], c, w=hr * .35, med="felt", wob=.5)
        if s == "bun":
            cv.shape(ell(cv, hc[0], hc[1] - hr * 1.2, hr * .4), fill=c, edge=dark(c, .5), w=7, ew=5, over=1, gap=.5)
        if s == "curly":
            for k in range(9):
                a = math.pi + k / 8 * math.pi
                cv.shape(ell(cv, hc[0] + math.cos(a) * hr * 1.05, hc[1] + math.sin(a) * hr * 1.05, hr * .22, wob=.05, n=10), fill=c, edge=None, w=7, over=0, gap=.5, fmed="felt")


def shoe_ball(cv, x, y, r):
    cv.shape(ell(cv, x, y, r, wob=.01), fill="white", edge="black", w=9, ew=6, over=1, gap=.5)
    for k in range(5):
        a = k / 5 * 2 * math.pi + .3
        cv.shape(poly(cv, [(x + math.cos(a) * r * .15, y + math.sin(a) * r * .15), (x + math.cos(a - .5) * r * .55, y + math.sin(a - .5) * r * .55), (x + math.cos(a + .5) * r * .55, y + math.sin(a + .5) * r * .55)], wob=.3), fill="black", w=5, over=0, gap=.4, fmed="felt")
