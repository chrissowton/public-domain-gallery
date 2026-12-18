"""Year 2 motifs: big heads, stick limbs, shapes that float, a strip of sky and a strip of grass."""
import math

from kidart import C, col, dark, light, ell, poly, rect, jit, mix


def sky_strip(cv, h=.18, c="sky", med=None, w=22):
    cv.scribble([(-10, -10), (cv.W + 10, -10), (cv.W + 10, cv.H * h), (-10, cv.H * h)], c, w=w, med=med or cv.fmed, over=4, angle=cv.rng.choice([-6, 4, 90]), gap=1.1)


def grass_strip(cv, y=.82, c="lime", med=None, w=22, tufts=True):
    cv.scribble([(-10, cv.H * y), (cv.W + 10, cv.H * y + 8), (cv.W + 10, cv.H + 10), (-10, cv.H + 10)], c, w=w, med=med or cv.fmed, over=4, angle=cv.rng.choice([-8, 5, 88]), gap=1.15)
    if tufts:
        x = cv.rng.uniform(20, 70)
        while x < cv.W:
            yy = cv.H * y + cv.rng.uniform(-4, 14)
            for k in (-1, 0, 1):
                cv.line([(x + k * 7, yy), (x + k * 9 + cv.rng.uniform(-4, 4), yy - cv.rng.uniform(22, 38))], dark(c, .18), w=6, med="felt", wob=1)
            x += cv.rng.uniform(70, 150)


def sun(cv, x, y, r=60, rays=10, c="yellow", face=False):
    cv.shape(ell(cv, x, y, r), fill=c, edge="orange", w=12, ew=9)
    for i in range(rays):
        a = i / rays * 2 * math.pi + cv.rng.uniform(-.08, .08)
        cv.line([(x + math.cos(a) * (r + 14), y + math.sin(a) * (r + 14)), (x + math.cos(a) * (r + 48 + cv.rng.uniform(-6, 10)), y + math.sin(a) * (r + 48))], "orange" if cv.rng.random() < .5 else "yellow", w=9, med="felt", wob=1)
    if face:
        smile_face(cv, x, y, r * .8)


def cloud(cv, x, y, s=1.0, c="sky", fill=None):
    pts = []
    for i, (dx, dy, rr) in enumerate([(-50, 8, 34), (-14, -12, 40), (30, -4, 36), (62, 10, 28)]):
        pts.append((x + dx * s, y + dy * s, rr * s))
    P = []
    for (cx, cy, rr) in pts:
        P += [(cx + math.cos(a / 8 * math.pi - math.pi) * rr, cy + math.sin(a / 8 * math.pi - math.pi) * rr) for a in range(0, 9)]
    P += [(pts[-1][0], pts[-1][1] + 28 * s), (pts[0][0], pts[0][1] + 28 * s)]
    cv.line(P, c, w=9, med="felt" if cv.lmed != "pencil" else "pencil", closed=True)
    if fill:
        cv.shape(P, fill=fill, w=9, hatch_w=12)


def smile_face(cv, x, y, r, mouth="smile", eyes="dots", col_="black", cheeks=False):
    ex = r * .36
    ey = y - r * .12
    if eyes == "dots":
        for s in (-1, 1):
            cv.dot(x + s * ex + cv.rng.uniform(-r * .05, r * .05), ey + cv.rng.uniform(-r * .06, r * .06), max(4, r * .09 * cv.rng.uniform(.8, 1.25)), col_)
    elif eyes == "rings":
        for s in (-1, 1):
            cv.line([(x + s * ex + math.cos(a) * r * .13, ey + math.sin(a) * r * .13) for a in [i / 8 * 6.4 for i in range(9)]], col_, w=5, med="felt", wob=.5)
            cv.dot(x + s * ex, ey, max(3, r * .05), col_)
    elif eyes == "lines":
        for s in (-1, 1):
            cv.line([(x + s * ex - r * .1, ey), (x + s * ex + r * .1, ey - r * .03)], col_, w=6, med="felt", wob=.3)
    if mouth == "smile":
        cv.line([(x - r * .38, y + r * .25), (x - r * .15, y + r * .46), (x + r * .15, y + r * .46), (x + r * .38, y + r * .24)], "red" if cv.rng.random() < .7 else col_, w=7, med="felt", wob=.6)
    elif mouth == "open":
        cv.shape([(x - r * .3, y + r * .24), (x + r * .3, y + r * .24), (x + r * .2, y + r * .5), (x - r * .2, y + r * .5)], fill="red", edge=col_, w=6, ew=5, fmed="felt")
    elif mouth == "flat":
        cv.line([(x - r * .25, y + r * .35), (x + r * .25, y + r * .33)], col_, w=6, med="felt", wob=.3)
    elif mouth == "o":
        cv.line([(x + math.cos(a) * r * .12, y + r * .38 + math.sin(a) * r * .14) for a in [i / 8 * 6.4 for i in range(9)]], col_, w=6, med="felt", wob=.3)
    if cheeks:
        for s in (-1, 1):
            cv.dot(x + s * r * .6, y + r * .2, r * .13, "pink")


def hair2(cv, x, cy, r, style, c):
    if style == "spiky":
        for i in range(-3, 4):
            a = -math.pi / 2 + i * .32
            cv.line([(x + math.cos(a) * r * .9, cy + math.sin(a) * r * .9), (x + math.cos(a) * r * 1.4 + cv.rng.uniform(-4, 4), cy + math.sin(a) * r * 1.4)], c, w=10, wob=1)
    elif style == "scribble":
        cap = [(x + math.cos(a) * r * 1.04, cy + math.sin(a) * r * 1.04) for a in [math.pi + i / 12 * math.pi for i in range(13)]]
        cap += [(x + r * .8, cy - r * .3), (x - r * .8, cy - r * .3)]
        cv.shape(cap, fill=c, w=12, over=4, gap=.8)
    elif style == "long":
        cap = [(x + math.cos(a) * r * 1.08, cy + math.sin(a) * r * 1.08) for a in [math.pi + i / 12 * math.pi for i in range(13)]]
        cap += [(x + r * 1.15, cy + r * 1.3), (x + r * .85, cy + r * 1.3), (x + r * .8, cy - r * .35), (x - r * .8, cy - r * .35), (x - r * .85, cy + r * 1.3), (x - r * 1.15, cy + r * 1.3)]
        cv.shape(cap, fill=c, w=11, over=4, gap=.8)
    elif style == "bunches":
        for s in (-1, 1):
            cv.shape(ell(cv, x + s * r * 1.15, cy - r * .1, r * .32, r * .5), fill=c, w=11)
        cv.line([(x - r * .9, cy - r * .5), (x, cy - r * 1.1), (x + r * .9, cy - r * .5)], c, w=12)
    elif style == "curly":
        for i in range(-4, 5):
            a = -math.pi / 2 + i * .3
            cv.line(ell(cv, x + math.cos(a) * r * 1.0, cy + math.sin(a) * r * 1.0, r * .2, wob=.1, n=14), c, w=9, wob=.5)
    elif style == "bun":
        cv.shape(ell(cv, x, cy - r * 1.25, r * .36), fill=c, edge=dark(c), w=10)
        cv.line([(x - r * .9, cy - r * .2), (x - r * .5, cy - r * .85), (x + r * .5, cy - r * .85), (x + r * .9, cy - r * .2)], c, w=13)
    elif style == "bald":
        pass


def kid2(cv, x, yb, h, skin="peach", hair="brown", top="red", bottom="blue", dress=False, style="spiky", arms="out", mouth="smile", cheeks=False,
         eyes="dots", glasses=False, lw=11, shoes="black", legs=True, hat=None, beard=None, wave=False, nose=True):
    r = h * .21
    cy = yb - h + r
    bt = cy + r * .98
    bb = yb - h * .34
    sk = col(skin)
    # legs first (so the body is drawn over their tops)
    if legs and not dress:
        for s in (-1, 1):
            cv.line([(x + s * h * .06, bb - 6), (x + s * h * .09, yb - 10)], bottom, w=lw * 1.5, wob=1.5)
            cv.line([(x + s * h * .09, yb - 8), (x + s * h * .09 + s * h * .09, yb - 4)], shoes, w=lw * 1.2, wob=1)
    elif legs:
        for s in (-1, 1):
            cv.line([(x + s * h * .06, bb), (x + s * h * .08, yb - 6)], skin, w=lw * 1.1, wob=1.2)
            cv.line([(x + s * h * .08, yb - 5), (x + s * h * .08 + s * h * .08, yb - 3)], shoes, w=lw * 1.2, wob=1)
    # arms
    ay = bt + h * .04
    for s in (-1, 1):
        if arms == "out":
            end = (x + s * h * .32, ay + h * .11)
        elif arms == "up":
            end = (x + s * h * .27, ay - h * .1)
        elif arms == "down":
            end = (x + s * h * .2, ay + h * .24)
        elif arms == "hold":
            end = (x + s * h * .38, ay + h * .18)
        else:
            end = (x + s * h * .3, ay + h * .15)
        if wave and s == 1:
            end = (x + h * .28, ay - h * .16)
        cv.line([(x + s * h * .1, ay), end], top if cv.rng.random() < .55 else skin, w=lw * 1.1, wob=1.2)
        for k in (-1, 0, 1):
            cv.line([end, (end[0] + s * 12 + k * 6, end[1] + 10 + abs(k) * 2 - 4)], skin, w=6, med="felt", wob=.4)
    # body
    if dress:
        tri = [(x - h * .08, bt), (x + h * .08, bt), (x + h * .22, bb + h * .08), (x - h * .22, bb + h * .08)]
        cv.shape(poly(cv, tri, wob=4), fill=top, edge=dark(top), w=12, ew=9)
    else:
        tor = [(x - h * .11, bt), (x + h * .11, bt), (x + h * .12, bb), (x - h * .12, bb)]
        cv.shape(poly(cv, tor, wob=4), fill=top, edge=dark(top), w=12, ew=9)
    # head
    cv.shape(ell(cv, x, cy, r), fill=sk, edge=dark(sk, .35), w=12, ew=9)
    if hat:
        cv.shape(poly(cv, [(x - r * 1.1, cy - r * .35), (x + r * 1.1, cy - r * .35), (x + r * .8, cy - r * 1.3), (x - r * .8, cy - r * 1.3)], wob=3), fill=hat, edge=dark(hat), w=12, ew=8)
    else:
        hair2(cv, x, cy, r, style, hair)
    smile_face(cv, x, cy, r, mouth=mouth, eyes=eyes, cheeks=cheeks)
    if nose:
        cv.line([(x - 3, cy + r * .05), (x - r * .08, cy + r * .22), (x + r * .06, cy + r * .21)], dark(sk, .4), w=5, med="felt", wob=.2)
    if glasses:
        for s in (-1, 1):
            cv.line(ell(cv, x + s * r * .36, cy - r * .12, r * .26, wob=.04, n=14), "black", w=5, med="felt", wob=.3)
        cv.line([(x - r * .1, cy - r * .12), (x + r * .1, cy - r * .12)], "black", w=5, med="felt", wob=.2)
    if beard:
        cv.scribble([(x - r * .8, cy + r * .3), (x + r * .8, cy + r * .3), (x + r * .55, cy + r * 1.05), (x - r * .55, cy + r * 1.05)], beard, w=9, over=3, gap=.7)
        smile_face(cv, x, cy, r, mouth=mouth, eyes="none")
    return (x, cy, r)


def house2(cv, x, yb, w, h, wall="red", roof="brown", door="blue", windows=2, chimney=True, smoke=True, roof_style="tri", lw=11, flowers=True):
    x0, x1 = x - w / 2, x + w / 2
    yt = yb - h
    cv.shape(rect(cv, x0, yt, x1, yb, wob=4), fill=wall, edge=dark(wall), w=14, ew=10, gap=.95)
    ry = yt - h * .42
    if chimney:
        cx = x + w * .26
        cv.shape(rect(cv, cx - 18, ry + 18, cx + 18, yt - h * .05, wob=3), fill="grey", edge="black", w=12, ew=8)
        if smoke:
            cv.line([(cx, ry + 10), (cx + 18, ry - 16), (cx - 6, ry - 40), (cx + 16, ry - 66), (cx - 4, ry - 90)], "grey", w=8, med="felt", wob=1)
    cv.shape(poly(cv, [(x0 - 22, yt + 4), (x, ry), (x1 + 22, yt + 4)], wob=4), fill=roof, edge=dark(roof), w=14, ew=10, gap=.95)
    dw, dh = w * .17, h * .55
    cv.shape(rect(cv, x - dw / 2 + (w * .06 if windows else 0), yb - dh, x + dw / 2 + (w * .06 if windows else 0), yb, wob=3), fill=door, edge=dark(door), w=12, ew=8)
    dx = x + (w * .06 if windows else 0)
    cv.dot(dx + dw * .3, yb - dh * .45, 6, "yellow")
    wins = []
    if windows >= 1:
        wins.append((x - w * .27, yt + h * .2))
    if windows >= 2:
        wins.append((x + w * .27, yt + h * .2))
    if windows >= 3:
        wins.append((x - w * .27, yt + h * .62))
    for (wx, wy) in wins:
        s = w * .09
        cv.shape(rect(cv, wx - s, wy - s, wx + s, wy + s, wob=2), fill="sky", edge="black", w=10, ew=7, fmed="felt" if cv.fmed != "paint" else "paint")
        cv.line([(wx - s, wy), (wx + s, wy)], "black", w=5, med="felt", wob=.3)
        cv.line([(wx, wy - s), (wx, wy + s)], "black", w=5, med="felt", wob=.3)
    if flowers:
        for k in range(3):
            fx = x0 + w * (.1 + .4 * k) + cv.rng.uniform(-10, 10)
            flower2(cv, fx, yb + 6, 34 + cv.rng.uniform(0, 14), c=cv.rng.choice(["pink", "yellow", "orange", "red", "purple"]))


def flower2(cv, x, y, h, c="pink", n=5):
    cv.line([(x, y), (x + cv.rng.uniform(-6, 6), y - h)], "green", w=7, med="felt", wob=1)
    pr = h * .2
    top = (x, y - h)
    for i in range(n):
        a = i / n * 2 * math.pi
        cv.shape(ell(cv, top[0] + math.cos(a) * pr * .9, top[1] + math.sin(a) * pr * .9, pr * .55, wob=.05, n=14), fill=c, w=7, hatch_w=7, over=1, fmed="felt")
    cv.dot(top[0], top[1], pr * .45, "yellow")


def tree2(cv, x, yb, h, trunk="brown", leaf="green", style="ball", fruit=None):
    tw = h * .1
    cv.shape(rect(cv, x - tw / 2, yb - h * .5, x + tw / 2, yb, wob=3), fill=trunk, edge=dark(trunk), w=11, ew=8)
    if style == "ball":
        cv.shape(ell(cv, x, yb - h * .72, h * .3, h * .27), fill=leaf, edge=dark(leaf), w=15, ew=9, gap=.9)
    elif style == "tri":
        cv.shape(poly(cv, [(x - h * .3, yb - h * .35), (x, yb - h), (x + h * .3, yb - h * .35)], wob=4), fill=leaf, edge=dark(leaf), w=14, ew=9)
    if fruit:
        for k in range(4):
            cv.dot(x + cv.rng.uniform(-h * .2, h * .2), yb - h * .72 + cv.rng.uniform(-h * .18, h * .16), 9, fruit)


def cat2(cv, x, yb, s=1.0, c="orange", stripes=True, face_dir=0):
    r = 70 * s
    cv.shape(ell(cv, x, yb - r * .9, r * 1.25, r * .85), fill=c, edge=dark(c), w=13, ew=9)
    # tail
    cv.line([(x + r * 1.15, yb - r * .7), (x + r * 1.7, yb - r * 1.0), (x + r * 1.55, yb - r * 1.7), (x + r * 1.9, yb - r * 1.9)], c, w=16, wob=1)
    for s_ in (-1, 1):
        cv.line([(x + s_ * r * .6, yb - r * .3), (x + s_ * r * .6, yb - 4)], c, w=17, wob=1)
    hx, hy = x - r * .85, yb - r * 1.75
    cv.shape(ell(cv, hx, hy, r * .75), fill=c, edge=dark(c), w=13, ew=9)
    for s_ in (-1, 1):
        cv.shape(poly(cv, [(hx + s_ * r * .2, hy - r * .55), (hx + s_ * r * .72, hy - r * 1.05), (hx + s_ * r * .72, hy - r * .25)], wob=2), fill=c, edge=dark(c), w=9, ew=8, over=1)
    if stripes:
        for k in range(4):
            cv.line([(x - r * .3 + k * r * .36, yb - r * 1.6), (x - r * .3 + k * r * .36 + 6, yb - r * 1.2)], dark(c, .4), w=7, med="felt", wob=.5)
    smile_face(cv, hx, hy, r * .75, mouth="smile", eyes="dots")
    cv.dot(hx, hy + r * .12, 7, "pink")
    for s_ in (-1, 1):
        for k in (-1, 0, 1):
            cv.line([(hx + s_ * r * .35, hy + r * .2), (hx + s_ * r * 1.05, hy + r * .12 + k * 14)], "black", w=3, med="pencil", wob=.2)


def dog2(cv, x, yb, s=1.0, c="brown", spots=True, ears="floppy"):
    r = 70 * s
    cv.shape(rect(cv, x - r * 1.4, yb - r * 1.45, x + r * .9, yb - r * .55, wob=5), fill=c, edge=dark(c), w=13, ew=9)
    for dx in (-1.2, -.5, .35, .75):
        cv.line([(x + dx * r, yb - r * .6), (x + dx * r, yb - 4)], c, w=17, wob=1)
    cv.line([(x - r * 1.4, yb - r * 1.35), (x - r * 1.85, yb - r * 1.85)], c, w=15, wob=1)
    hx, hy = x + r * 1.05, yb - r * 1.7
    cv.shape(rect(cv, hx - r * .55, hy - r * .55, hx + r * .55, hy + r * .5, wob=4), fill=c, edge=dark(c), w=12, ew=9)
    cv.shape(rect(cv, hx + r * .35, hy, hx + r * 1.0, hy + r * .5, wob=3), fill=light(c, .25), edge=dark(c), w=10, ew=8)
    cv.dot(hx + r * 1.0, hy + r * .05, 9, "black")
    for s_ in (-1, 1):
        cv.shape(ell(cv, hx + s_ * r * .5, hy - r * .1, r * .18, r * .5), fill=dark(c, .3), edge="black", w=9, ew=6, over=1)
    cv.dot(hx + r * .1, hy - r * .2, 6, "black")
    cv.dot(hx - r * .25, hy - r * .2, 6, "black")
    if spots:
        for k in range(3):
            cv.shape(ell(cv, x - r * .8 + k * r * .6, yb - r * (1.2 - .2 * (k % 2)), r * .18), fill="white", w=9, over=1)


def fish2(cv, x, y, s=1.0, c="orange", dirn=1):
    r = 70 * s
    body = ell(cv, x, y, r * 1.2, r * .7)
    tail = [(x - dirn * r * 1.1, y), (x - dirn * r * 1.9, y - r * .6), (x - dirn * r * 1.9, y + r * .6)]
    cv.shape(poly(cv, tail, wob=2), fill=c, edge=dark(c), w=10, ew=8, over=2)
    cv.shape(body, fill=c, edge=dark(c), w=12, ew=9)
    cv.dot(x + dirn * r * .65, y - r * .15, 8, "black")
    cv.line([(x + dirn * r * 1.05, y + r * .2), (x + dirn * r * .85, y + r * .3), (x + dirn * r * .7, y + r * .25)], "black", w=5, med="felt", wob=.3)
    for k in range(3):
        cv.line([(x - r * .2 + k * r * .35, y - r * .4), (x - r * .1 + k * r * .35, y + r * .35)], dark(c, .25), w=5, med="felt", wob=.4)


def bubbles(cv, x, y, n=4, r=14):
    for k in range(n):
        cv.line(ell(cv, x + cv.rng.uniform(-20, 20), y - k * 46 - cv.rng.uniform(0, 14), r * (1 + .2 * k), wob=.04, n=12), "blue", w=4, med="felt", wob=.2)


def bird2(cv, x, y, s=1.0, c="black"):
    cv.line([(x - 32 * s, y + 6 * s), (x - 12 * s, y - 14 * s), (x, y), (x + 12 * s, y - 14 * s), (x + 32 * s, y + 6 * s)], c, w=6, med="felt", wob=.8)


def rainbow2(cv, x, y, r=240):
    for i, c in enumerate(["red", "orange", "yellow", "green", "blue", "purple"]):
        rr = r - i * 20
        cv.line([(x + math.cos(math.pi + k / 14 * math.pi) * rr, y + math.sin(math.pi + k / 14 * math.pi) * rr * .8) for k in range(15)], c, w=18, med="crayon" if cv.lmed in ("crayon", "pastel") else "felt", wob=1)


def butterfly2(cv, x, y, s=1.0, c1="purple", c2="pink"):
    for sx in (-1, 1):
        cv.shape(ell(cv, x + sx * 52 * s, y - 28 * s, 52 * s, 38 * s, rot=sx * -.4), fill=c1, edge=dark(c1), w=11, ew=8, over=3)
        cv.shape(ell(cv, x + sx * 40 * s, y + 38 * s, 38 * s, 28 * s, rot=sx * .4), fill=c2, edge=dark(c2), w=10, ew=8, over=3)
        cv.dot(x + sx * 56 * s, y - 28 * s, 9 * s, "white")
    cv.line([(x, y - 50 * s), (x, y + 60 * s)], "black", w=11, med="felt", wob=.5)
    for sx in (-1, 1):
        cv.line([(x, y - 50 * s), (x + sx * 24 * s, y - 92 * s)], "black", w=4, med="felt", wob=.5)


def snail2(cv, x, yb, s=1.0, c="orange"):
    cv.shape(poly(cv, [(x - 90 * s, yb), (x + 70 * s, yb), (x + 90 * s, yb - 30 * s), (x + 78 * s, yb - 74 * s), (x + 60 * s, yb - 30 * s), (x - 90 * s, yb - 10 * s)], wob=3), fill="lime", edge=dark("lime"), w=11, ew=8)
    cv.shape(ell(cv, x - 10 * s, yb - 72 * s, 66 * s), fill=c, edge=dark(c), w=12, ew=9)
    cv.line([(x - 10 * s + math.cos(t) * (4 + t * 9) * s, yb - 72 * s + math.sin(t) * (4 + t * 9) * s) for t in [i * .5 for i in range(1, 14)]], dark(c, .4), w=6, med="felt", wob=.2)
    cv.dot(x + 80 * s, yb - 66 * s, 6, "black")
    for dx in (70, 90):
        cv.line([(x + dx * s - 6, yb - 80 * s), (x + dx * s + 6, yb - 112 * s)], "black", w=4, med="felt", wob=.2)


def rabbit2(cv, x, yb, s=1.0, c="white"):
    r = 70 * s
    cv.shape(ell(cv, x, yb - r * .9, r * .95, r * .8), fill=c, edge="grey", w=12, ew=9, fmed="crayon")
    hx, hy = x + r * .8, yb - r * 1.7
    for sx in (-1, 1):
        cv.shape(ell(cv, hx + sx * r * .22, hy - r * .85, r * .15, r * .62, rot=sx * .12), fill=c, edge="grey", w=10, ew=8, over=2)
        cv.line([(hx + sx * r * .22, hy - r * 1.2), (hx + sx * r * .22, hy - r * .6)], "pink", w=9, med="felt", wob=.5)
    cv.shape(ell(cv, hx, hy, r * .5), fill=c, edge="grey", w=11, ew=9)
    cv.dot(hx + 14 * s, hy - 8 * s, 6, "black")
    cv.dot(hx + 36 * s, hy + 8 * s, 6, "pink")
    cv.shape(ell(cv, x - r * .85, yb - r * .7, r * .22), fill=c, edge="grey", w=9, ew=7, over=1)
    for dx in (-.5, .5):
        cv.line([(x + dx * r, yb - r * .3), (x + dx * r, yb - 4)], "grey", w=12, wob=1)
    cv.line([(hx + 5, hy + 22), (hx + 60, hy + 14)], "black", w=3, med="pencil", wob=.2)
    cv.line([(hx + 5, hy + 28), (hx + 60, hy + 32)], "black", w=3, med="pencil", wob=.2)
