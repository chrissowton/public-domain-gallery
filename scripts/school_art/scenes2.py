"""Year 2 scenes (24). Each takes a Canvas and draws one picture."""
import math

from kidart import C, col, dark, light, mix, ell, poly, rect, jit, cut
from motifs2 import *


def _kids_row(cv, xs, yb, hs, specs):
    for x, h, sp in zip(xs, hs, specs):
        kid2(cv, x, yb, h, **sp)


# ------------------------------------------------------------------ Room 1: me and my family
def my_family(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .15, w=22)
    sun(cv, 1260, 150, 62)
    grass_strip(cv, .8)
    cv.text("MY FAMILY", 330, 28, 78, "blue", med="crayon")
    kid2(cv, 250, 860, 560, skin="peach", hair="brown", top="purple", dress=True, style="long", arms="hold", cheeks=True)
    kid2(cv, 600, 870, 680, skin="peach", hair="dark", top="blue", bottom="navy", style="spiky", arms="hold", glasses=True)
    kid2(cv, 900, 860, 340, skin="peach", hair="yellow", top="pink", bottom="teal", style="bunches", arms="hold", cheeks=True)
    kid2(cv, 1090, 870, 230, skin="peach", hair="brown", top="orange", bottom="green", style="spiky", arms="up")
    cv.text("MUM", 205, 898, 40, "black", med="crayon", w=6)
    cv.text("DAD", 555, 910, 40, "black", med="crayon", w=6)
    cv.text("ME", 880, 910, 40, "black", med="crayon", w=6)
    cv.text("TED", 1055, 912, 34, "black", med="crayon", w=6)
    cloud(cv, 1000, 250, 1.2, "sky")


def my_mummy(cv):
    W, H = cv.W, cv.H
    # portrait: one big mum, hearts and flowers
    cv.scribble([(0, 0), (W, 0), (W, 160), (0, 160)], "pink", w=16, med="felt", over=2, angle=2)
    kid2(cv, W / 2, H - 150, H * .74, skin="cocoa", hair="black", top="red", dress=True, style="long", arms="out", cheeks=True, lw=14)
    for (fx, fy, c_) in [(130, H - 210, "yellow"), (250, H - 170, "pink"), (W - 150, H - 200, "orange"), (W - 260, H - 150, "purple"), (60, H - 120, "red")]:
        flower2(cv, fx, fy, 160, c=c_)
    for (hx, hy, s) in [(150, 330, 1.0), (W - 140, 280, 1.3), (W - 190, 520, .8), (110, 560, .7)]:
        cv.shape(poly(cv, [(hx, hy + 30 * s), (hx - 50 * s, hy - 20 * s), (hx - 25 * s, hy - 55 * s), (hx, hy - 25 * s), (hx + 25 * s, hy - 55 * s), (hx + 50 * s, hy - 20 * s)], wob=3), fill="red", edge=dark("red"), w=10, ew=7)
    cv.text("MY MUM", 250, 52, 70, "red", med="felt", w=9)
    cv.text("I LOVE YOU", 270, H - 70, 45, "purple", med="felt", w=8)


def dad_beach(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .12)
    cv.scribble([(-10, 200), (W + 10, 205), (W + 10, 480), (-10, 480)], "blue", w=22, med=cv.fmed, over=5, angle=3)
    for k in range(7):
        cv.line([(60 + k * 200, 260 + (k % 2) * 90), (100 + k * 200, 240 + (k % 2) * 90), (140 + k * 200, 262 + (k % 2) * 90)], "white", w=10, med="crayon", wob=1)
    cv.scribble([(-10, 480), (W + 10, 470), (W + 10, H + 10), (-10, H + 10)], "sand", w=22, med=cv.fmed, over=5, angle=-4)
    sun(cv, 1240, 100, 55, rays=9)
    kid2(cv, 360, 880, 560, skin="peach", hair="brown", top="red", bottom="blue", style="scribble", arms="hold", legs=True)
    kid2(cv, 560, 890, 300, skin="peach", hair="yellow", top="yellow", bottom="green", style="spiky", arms="hold", cheeks=True)
    # sandcastle
    cv.shape(poly(cv, [(850, 900), (1150, 900), (1120, 760), (880, 760)], wob=4), fill="sand", edge="brown", w=14, ew=9)
    for k in range(4):
        cv.shape(rect(cv, 880 + k * 80, 710, 930 + k * 80, 765, wob=2), fill="sand", edge="brown", w=10, ew=8)
    cv.line([(1000, 700), (1000, 600)], "brown", w=7, med="felt", wob=.5)
    cv.shape([(1000, 600), (1070, 622), (1000, 646)], fill="red", edge="red", w=9, ew=6, fmed="felt")
    cv.shape(poly(cv, [(1220, 840), (1300, 840), (1285, 920), (1235, 920)], wob=3), fill="red", edge="black", w=10, ew=7)
    cv.text("ME AND DAD AT THE BEACH", 120, 36, 52, "black", med="crayon", w=8, spacing=.2)


def my_grandad(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "yellow", w=22, med="felt", over=0, angle=60, gap=.85)
    cv.scribble([(0, H - 190), (W, H - 190), (W, H), (0, H)], "lime", w=18, med="felt", over=0, angle=-10)
    kid2(cv, 500, H - 130, 760, skin="peach", hair="grey", top="green", bottom="brown", style="bald", arms="down", glasses=True, hat="navy", beard=None, mouth="smile", lw=13)
    cv.line([(280, H - 140), (330, H - 440)], "brown", w=16, med="felt", wob=2)
    cv.text("GRANDAD", 100, 30, 80, "navy", med="felt", w=10)
    sun(cv, 1160, 300, 70, c="orange")
    flower2(cv, 900, H - 140, 200, c="red")
    flower2(cv, 1040, H - 150, 150, c="pink")
    cv.text("HE IS 74", W - 330, H - 90, 40, "black", med="felt", w=6)


def baby_brother(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .12)
    grass_strip(cv, .78)
    # pram
    cv.shape(poly(cv, [(380, 520), (760, 520), (700, 760), (440, 760)], wob=4), fill="pink", edge=dark("pink"), w=13, ew=9)
    cv.shape(ell(cv, 570, 500, 195, 175), fill="white", edge="grey", w=11, ew=8, fmed="crayon")
    for wx in (470, 680):
        cv.shape(ell(cv, wx, 810, 65), fill="grey", edge="black", w=11, ew=10)
        cv.dot(wx, 810, 10, "black")
    cv.line([(760, 520), (900, 450)], "black", w=11, wob=1.5)
    kid2(cv, 570, 520, 300, skin="peach", hair="yellow", top="sky", style="curly", arms="up", legs=False, mouth="o", cheeks=True)
    kid2(cv, 1050, 850, 540, skin="tan", hair="black", top="orange", bottom="navy", style="bunches", arms="hold", cheeks=True)
    cv.text("MY BABY BROTHER", 140, 28, 62, "red", med="crayon", w=10, spacing=.2)
    cv.text("HE CRYS", 900, 905, 30, "black", med="crayon", w=6)
    cv.line([(770, 430), (800, 400), (770, 370)], "blue", w=6, med="felt")
    cv.shape(ell(cv, 790, 380, 14, 22), fill="sky", edge="blue", w=6, ew=5, fmed="felt")


def best_friend(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H * .55), (0, H * .55)], "sky", w=24, med="paint", over=0, angle=2)
    cv.scribble([(0, H * .55), (W, H * .55), (W, H), (0, H)], "lime", w=24, med="paint", over=0, angle=-3)
    sun(cv, 200, 170, 80)
    kid2(cv, 500, 880, 620, skin="peach", hair="brown", top="red", dress=True, style="bunches", arms="hold", cheeks=True)
    kid2(cv, 860, 890, 650, skin="cocoa", hair="black", top="purple", bottom="yellow", style="bun", arms="hold", cheeks=True)
    cv.line([(570, 720), (800, 730)], "peach", w=13, med="felt", wob=2)
    for (hx, hy, s) in [(680, 300, 1.2), (1000, 360, .9), (320, 330, .8)]:
        cv.shape(poly(cv, [(hx, hy + 30 * s), (hx - 50 * s, hy - 20 * s), (hx - 25 * s, hy - 55 * s), (hx, hy - 25 * s), (hx + 25 * s, hy - 55 * s), (hx + 50 * s, hy - 20 * s)], wob=3), fill="pink", edge="red", w=14, ew=8)
    cv.text("BEST FRIENDS", 340, 40, 70, "white", med="felt", w=10)
    cv.text("MIA AND ZARA", 820, 930, 36, "black", med="felt", w=6)


def swing(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .14, med="felt")
    sun(cv, 190, 140, 55)
    grass_strip(cv, .84, med="felt")
    tree2(cv, 1130, 840, 620, leaf="green", fruit="red")
    for x in (420, 900):
        cv.line([(x, 150), (x + (-60 if x < 600 else 60), 860)], "black", w=16, wob=1.5)
    cv.line([(600, 130), (740, 130)], "black", w=16, wob=1)
    cv.line([(420, 150), (900, 150)], "black", w=18, wob=2)
    for x in (610, 740):
        cv.line([(x, 150), (x - 12 + (x - 610) * .1, 580)], "grey", w=7, med="felt", wob=1)
    cv.shape(rect(cv, 580, 575, 770, 610, wob=2), fill="brown", edge="black", w=12, ew=8)
    kid2(cv, 675, 560, 330, skin="peach", hair="orange", top="blue", bottom="red", style="spiky", arms="hold", legs=False, mouth="open")
    for k in (-1, 1):
        cv.line([(675 + k * 25, 570), (675 + k * 70, 710), (675 + k * 70 + 30, 700)], "red", w=15, wob=1)
    cv.text("ME ON THE SWING", 380, 30, 56, "purple", med="felt", w=8)


def nana_birthday(cv):
    W, H = cv.W, cv.H
    cv.line([(0, 90), (400, 190), (800, 100), (1200, 200), (W, 110)], "black", w=5, med="felt", wob=2)
    for k, c_ in enumerate(["red", "yellow", "blue", "green", "orange", "purple", "pink"]):
        x = 130 + k * 190
        cv.shape([(x - 40, 140 + 22 * (k % 2) + 20), (x + 40, 140 + 22 * (k % 2) + 20), (x, 230 + 22 * (k % 2) + 20)], fill=c_, edge=dark(c_), w=12, ew=7, fmed="felt")
    # table + cake
    cv.shape(rect(cv, 420, 700, 980, 760, wob=3), fill="brown", edge=dark("brown"), w=14, ew=9)
    for x in (460, 940):
        cv.line([(x, 760), (x, 930)], "brown", w=22, wob=1)
    cv.shape(rect(cv, 520, 560, 880, 700, wob=3), fill="pink", edge="red", w=14, ew=9)
    cv.shape(rect(cv, 570, 480, 830, 560, wob=3), fill="cream", edge="brown", w=14, ew=9)
    for k, x in enumerate((620, 700, 780)):
        cv.line([(x, 480), (x, 410)], "blue", w=10, med="felt", wob=.5)
        cv.shape(ell(cv, x, 385, 14, 26), fill="yellow", edge="orange", w=8, ew=6, fmed="felt")
    kid2(cv, 250, 930, 560, skin="peach", hair="grey", top="lilac", dress=True, style="bun", arms="up", glasses=True, cheeks=True)
    kid2(cv, 1130, 930, 420, skin="peach", hair="brown", top="green", bottom="navy", style="spiky", arms="up")
    for (bx, by, c_) in [(1230, 330, "red"), (1310, 400, "blue"), (60, 380, "yellow")]:
        cv.shape(ell(cv, bx, by, 52, 66), fill=c_, edge=dark(c_), w=14, ew=8)
        cv.line([(bx, by + 66), (bx - 10, by + 190)], "black", w=4, med="pencil")
    cv.text("HAPPY BIRTHDAY NANA", 190, 12, 56, "red", med="crayon", w=9, spacing=.18)


def family_picnic(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H * .45), (0, H * .45)], "sky", w=24, med="paint", over=0, angle=3)
    cv.scribble([(0, H * .45), (W, H * .45), (W, H), (0, H)], "lime", w=24, med="paint", over=0, angle=-2)
    sun(cv, 1210, 150, 85, c="yellow")
    tree2(cv, 180, 560, 540, leaf="green")
    # blanket
    bl = [(300, 800), (1100, 800), (1180, 940), (220, 940)]
    cv.shape(poly(cv, bl, wob=4), fill="red", edge=dark("red"), w=50)
    for k in range(6):
        cv.line([(300 + k * 130, 800), (230 + k * 150, 940)], "white", w=16, med="paint", wob=1.2)
    for k in range(3):
        cv.line([(260 + k * 0, 840 + k * 40), (1150, 840 + k * 40)], "white", w=12, med="paint", wob=1.5)
    for (x, h, hair, top, st, sk) in [(420, 300, "brown", "blue", "long", "peach"), (620, 360, "dark", "yellow", "spiky", "tan"), (820, 250, "black", "purple", "bunches", "cocoa"), (1010, 330, "orange", "green", "curly", "peach")]:
        kid2(cv, x, 880, h, skin=sk, hair=hair, top=top, style=st, arms="up", legs=False, cheeks=True, mouth="open")
    cv.shape(ell(cv, 700, 925, 60, 18), fill="orange", edge="brown", w=10, ew=7, over=1)
    cv.shape(poly(cv, [(940, 920), (1020, 920), (1005, 960), (955, 960)], wob=2), fill="yellow", edge="orange", w=9, ew=6, over=0)
    bird2(cv, 700, 250, 1.2)
    bird2(cv, 880, 320, 1.0)
    cv.text("OUR PICNIC", 500, 30, 60, "navy", med="felt", w=9)


def big_sister(cv):
    W, H = cv.W, cv.H
    # collage on pale yellow sugar paper
    cv.shape(poly(cv, [(80, 80), (W - 80, 90), (W - 70, H - 80), (90, H - 90)], wob=2), fill="lilac", fmed="collage")
    # figure from paper shapes
    cx = W / 2
    cv.shape(jit(cv, [(cx - 70, 520), (cx + 70, 520), (cx + 260, 940), (cx - 260, 940)], 6), fill="coral", fmed="collage")
    cv.shape(jit(cv, [(cx - 70, 520), (cx + 70, 520), (cx + 60, 640), (cx - 60, 640)], 4), fill="gold", fmed="collage")
    for s in (-1, 1):
        cv.shape(jit(cv, [(cx + s * 70, 540), (cx + s * 330, 640), (cx + s * 320, 690), (cx + s * 60, 600)], 5), fill="tan", fmed="collage")
        cv.shape(jit(cv, [(cx + s * 50, 930), (cx + s * 120, 930), (cx + s * 120, 990), (cx + s * 40, 990)], 4), fill="black", fmed="collage")
    cv.shape(jit(cv, [(cx - 75, 430), (cx + 75, 430), (cx + 75, 530), (cx - 75, 530)], 3), fill="tan", fmed="collage")
    cv.shape(cut(cv, ell(cv, cx, 330, 190, 205, wob=.02, n=16), 7), fill="tan", fmed="collage")
    cv.shape(cut(cv, [(cx - 215, 340), (cx - 190, 150), (cx - 50, 90), (cx + 100, 100), (cx + 200, 170), (cx + 220, 360), (cx + 150, 280), (cx + 40, 200), (cx - 100, 230), (cx - 170, 330)], 7), fill="maroon", fmed="collage")
    for s in (-1, 1):
        cv.shape(cut(cv, ell(cv, cx + s * 75, 330, 32, 24, wob=.02, n=10), 3), fill="white", fmed="collage")
        cv.dot(cx + s * 75, 332, 10, "black")
    cv.line([(cx - 55, 415), (cx, 445), (cx + 55, 415)], "red", w=11, med="felt", wob=.8)
    for k in range(6):
        cv.shape(cut(cv, ell(cv, 200 + k * 120 + (k % 2) * 30, 90 + (k % 2) * 770, 34, 34, wob=.1, n=9), 4), fill=["pink", "yellow", "sky", "lime", "orange", "white"][k], fmed="collage")
    cv.text("MY BIG SISTER ZAINAB", 190, 1220, 40, "white", med="felt", w=6)


def me_and_dog(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .13, med="pencil", w=16)
    grass_strip(cv, .8, med="pencil", w=16)
    sun(cv, 1210, 170, 58)
    kid2(cv, 360, 880, 580, skin="peach", hair="brown", top="red", bottom="navy", style="spiky", arms="hold", cheeks=True)
    cv.line([(470, 600), (700, 720)], "red", w=7, med="felt", wob=2)
    dog2(cv, 1000, 880, 2.1, c="brown", spots=True)
    cv.line([(700, 720), (880, 690)], "red", w=7, med="felt", wob=2)
    cv.text("ME AND REX", 380, 30, 64, "red", med="pencil", w=10)
    bone = [(110, 950), (130, 930), (150, 950), (230, 950), (250, 930), (270, 950), (250, 970), (230, 950), (150, 950), (130, 970)]
    cv.shape(poly(cv, bone, wob=1), fill="white", edge="grey", w=8, ew=6)


def holiday_plane(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "sky", w=22, med="crayon", over=0, angle=-4, gap=1.0)
    for (x, y, s) in [(220, 180, 1.5), (1050, 150, 1.9), (330, 800, 1.4), (1100, 820, 1.2)]:
        cloud(cv, x, y, s, "white", fill="white")
    sun(cv, 1230, 520, 55, rays=8)
    body = ell(cv, 700, 480, 470, 130, wob=.03)
    cv.shape([(280, 430), (170, 270), (250, 270), (420, 410)], fill="red", edge=dark("red"), w=13, ew=9)
    cv.shape(poly(cv, [(560, 560), (760, 760), (900, 760), (800, 540)], wob=3), fill="red", edge=dark("red"), w=13, ew=9)
    cv.shape(poly(cv, [(600, 410), (780, 220), (900, 220), (820, 420)], wob=3), fill="red", edge=dark("red"), w=13, ew=9)
    cv.shape(body, fill="white", edge="grey", w=14, ew=10, fmed="crayon")
    cv.line([(250, 520), (1150, 520)], "red", w=14, wob=1.5)
    for k in range(7):
        x = 380 + k * 100
        cv.shape(ell(cv, x, 455, 34, wob=.03, n=14), fill="sky", edge="black", w=8, ew=7, fmed="felt")
        if k % 2 == 0:
            cv.shape(ell(cv, x, 460, 15, wob=.1, n=10), fill=cv.rng.choice(["peach", "tan", "cocoa"]), w=6, over=0, fmed="felt")
    cv.shape(ell(cv, 1120, 480, 60, 50, wob=.03), fill="sky", edge="black", w=9, ew=8, fmed="felt")
    cv.text("GOING ON HOLIDAY", 240, 28, 64, "blue", med="crayon", w=11)
    cv.text("TO SPAIN", 560, 900, 50, "red", med="crayon", w=9)


# ------------------------------------------------------------------ Room 2: houses and animals
def my_house(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .14, med="felt")
    grass_strip(cv, .78, med="felt")
    sun(cv, 190, 130, 55)
    house2(cv, 640, 780, 560, 420, wall="orange", roof="red", door="blue", windows=3, flowers=False)
    cv.text("12", 700, 600, 70, "black", med="felt", w=10)
    cv.line([(620, 790), (560, 990)], "grey", w=28, med="felt", wob=1.5)
    cv.line([(680, 790), (800, 990)], "grey", w=28, med="felt", wob=1.5)
    tree2(cv, 1150, 810, 520, fruit="red")
    for k in range(5):
        flower2(cv, 220 + k * 90, 860 + (k % 2) * 40, 120 + (k % 3) * 30, c=cv.rng.choice(["red", "yellow", "pink", "purple"]))
    cv.text("MY HOUSE", 480, 22, 70, "purple", med="felt", w=10)
    bird2(cv, 980, 180, 1.2)


def our_street(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .12)
    cv.scribble([(0, 820), (W, 820), (W, H), (0, H)], "grey", w=22, med="crayon", over=0, angle=-2)
    cv.line([(40, 930), (200, 930)], "white", w=16, med="crayon", wob=1)
    cv.line([(380, 940), (560, 940)], "white", w=16, med="crayon", wob=1)
    cv.line([(760, 930), (940, 930)], "white", w=16, med="crayon", wob=1)
    cv.line([(1140, 940), (1330, 940)], "white", w=16, med="crayon", wob=1)
    cols = [("red", "brown"), ("yellow", "red"), ("sky", "navy"), ("pink", "purple")]
    hs = [380, 330, 420, 350]
    for k, (w_, r_) in enumerate(cols):
        house2(cv, 190 + k * 340, 820, 250, hs[k] * .62, wall=w_, roof=r_, door=cv.rng.choice(["blue", "green", "red", "yellow"]), windows=2 if k % 2 else 3, flowers=False, smoke=k == 1)
    # car
    cv.shape(poly(cv, [(420, 900), (780, 900), (780, 830), (700, 830), (660, 770), (540, 770), (500, 830), (420, 830)], wob=4), fill="green", edge=dark("green"), w=13, ew=9)
    for wx in (500, 700):
        cv.shape(ell(cv, wx, 905, 36), fill="black", edge="black", w=10, ew=7)
    cv.shape(rect(cv, 550, 785, 650, 825, wob=2), fill="sky", edge="black", w=8, ew=6)
    cv.text("OUR STREET", 460, 22, 66, "red", med="crayon", w=11)


def cat_biscuit(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, H * .72), (W, H * .72), (W, H), (0, H)], "tan", w=20, med="felt", over=0, angle=2)
    cat2(cv, 640, 840, 3.1, c="orange")
    cv.shape(ell(cv, 1160, 880, 90, 30), fill="red", edge="black", w=10, ew=7, fmed="felt")
    cv.text("BISCUIT", 1080, 920, 36, "black", med="felt", w=6)
    for k in range(4):
        cv.dot(1100 + k * 40, 885, 8, "brown")
    cv.text("MY CAT", 500, 30, 80, "orange", med="felt", w=12)
    sun(cv, 200, 250, 50, c="yellow")
    cv.shape(ell(cv, 1140, 330, 55, 40), fill="yellow", edge="orange", w=10, ew=7, fmed="felt")
    cv.text("ZZZ", 1100, 240, 40, "blue", med="felt", w=7)


def big_fish(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "blue", w=60, med="paint", over=0, angle=4)
    cv.scribble([(0, H - 110), (W, H - 100), (W, H), (0, H)], "sand", w=60, med="paint", over=0, angle=-3)
    fish2(cv, 640, 430, 3.3, c="orange")
    fish2(cv, 1180, 700, 1.1, c="yellow", dirn=-1)
    fish2(cv, 200, 750, .9, c="pink")
    for sx in (90, 1300, 980, 1100):
        cv.line([(sx, H - 90), (sx + 20, H - 260), (sx - 10, H - 380), (sx + 15, H - 470)], "green", w=22, med="paint", wob=2)
    bubbles(cv, 1000, 300, 5, 16)
    cv.text("THE BIG FISH", 440, 40, 70, "yellow", med="felt", w=10)


def rex_dog(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .14)
    grass_strip(cv, .78)
    sun(cv, 1230, 140, 58, face=True)
    dog2(cv, 540, 880, 2.8, c="tan", spots=False)
    # kennel
    cv.shape(rect(cv, 1000, 640, 1330, 880, wob=4), fill="red", edge=dark("red"), w=14, ew=9)
    cv.shape(poly(cv, [(970, 650), (1165, 520), (1360, 650)], wob=4), fill="brown", edge=dark("brown"), w=14, ew=9)
    cv.shape(poly(cv, [(1090, 880), (1090, 740), (1170, 700), (1250, 740), (1250, 880)], wob=3), fill="black", edge="black", w=13, ew=8)
    cv.text("MAX", 1115, 600, 40, "white", med="crayon", w=8)
    cv.text("MAX THE DOG", 340, 30, 70, "brown", med="crayon", w=11)


def zoo(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .12)
    grass_strip(cv, .84)
    # giraffe
    gx, gy = 260, 860
    cv.shape(ell(cv, gx, gy - 210, 150, 90), fill="yellow", edge="orange", w=13, ew=9)
    for dx in (-90, -40, 40, 90):
        cv.line([(gx + dx, gy - 150), (gx + dx, gy - 6)], "yellow", w=22, wob=1)
    cv.shape(poly(cv, [(gx - 135, gy - 260), (gx - 85, gy - 260), (gx - 105, gy - 640), (gx - 160, gy - 640)], wob=3), fill="yellow", edge="orange", w=13, ew=9)
    cv.shape(ell(cv, gx - 150, gy - 680, 75, 50, rot=-.2), fill="yellow", edge="orange", w=12, ew=8)
    cv.line([(gx - 175, gy - 730), (gx - 180, gy - 780)], "brown", w=9, wob=.5)
    cv.line([(gx - 130, gy - 730), (gx - 125, gy - 780)], "brown", w=9, wob=.5)
    cv.dot(gx - 170, gy - 695, 7, "black")
    for (dx, dy) in [(-60, 230), (20, 200), (-100, 330), (-130, 450), (60, 250), (-30, 270), (-110, 520)]:
        cv.shape(ell(cv, gx + dx, gy - dy, 17, wob=.1, n=10), fill="brown", w=8, over=0, fmed="felt")
    # lion
    lx, ly = 700, 840
    cv.shape(rect(cv, lx - 120, ly - 300, lx + 280, ly - 130, wob=5), fill="gold", edge="brown", w=14, ew=9)
    for dx in (-90, -30, 190, 250):
        cv.line([(lx + dx, ly - 140), (lx + dx, ly - 8)], "gold", w=24, wob=1)
    cv.line([(lx + 280, ly - 250), (lx + 380, ly - 330), (lx + 390, ly - 250)], "gold", w=14, wob=1)
    cv.shape(ell(cv, lx + 400, ly - 255, 25), fill="brown", w=9, over=1, fmed="felt")
    cv.shape(ell(cv, lx - 150, ly - 330, 130, wob=.1, n=20), fill="orange", edge="brown", w=14, ew=9, gap=.9)
    cv.shape(ell(cv, lx - 150, ly - 330, 78), fill="gold", edge="brown", w=11, ew=8)
    smile_face(cv, lx - 150, ly - 330, 78, mouth="smile", eyes="dots")
    cv.dot(lx - 150, ly - 322, 9, "black")
    # elephant
    ex, ey = 1130, 850
    cv.shape(ell(cv, ex, ey - 210, 190, 150), fill="grey", edge="black", w=14, ew=9)
    for dx in (-100, -30, 60, 130):
        cv.shape(rect(cv, ex + dx - 22, ey - 120, ex + dx + 22, ey - 6, wob=2), fill="grey", edge="black", w=12, ew=8)
    cv.shape(ell(cv, ex - 170, ey - 280, 100, 88), fill="grey", edge="black", w=13, ew=9)
    cv.line([(ex - 235, ey - 250), (ex - 270, ey - 130), (ex - 240, ey - 60), (ex - 200, ey - 40)], "grey", w=44, wob=1.5)
    cv.shape(ell(cv, ex - 100, ey - 280, 55, 80, rot=.2), fill="lilac", edge="black", w=10, ew=7, over=1)
    cv.dot(ex - 190, ey - 310, 9, "black")
    cv.line([(ex - 215, ey - 230), (ex - 245, ey - 180)], "white", w=14, wob=.5)
    cv.text("AT THE ZOO", 450, 28, 68, "blue", med="crayon", w=11)


def rainbow_house(cv):
    W, H = cv.W, cv.H
    rainbow2(cv, 700, 520, r=470)
    grass_strip(cv, .8, tufts=False)
    cols = ["red", "orange", "yellow", "green", "blue", "purple"]
    x0, x1, yt, yb = 480, 920, 600, 880
    for k, c_ in enumerate(cols):
        cv.scribble([(x0 + k * 73, yt), (x0 + (k + 1) * 73, yt), (x0 + (k + 1) * 73, yb), (x0 + k * 73, yb)], c_, w=14, med="crayon", over=3, angle=88)
    cv.line(poly(cv, [(x0, yt), (x1, yt), (x1, yb), (x0, yb)], wob=3), "black", w=7, med="felt", closed=True, wob=1)
    cv.shape(poly(cv, [(x0 - 30, yt + 5), (700, 440), (x1 + 30, yt + 5)], wob=3), fill="grey", edge="black", w=14, ew=9)
    cv.shape(rect(cv, 650, 740, 750, yb, wob=2), fill="white", edge="black", w=12, ew=8)
    for (wx, wy) in [(560, 680), (840, 680)]:
        cv.shape(rect(cv, wx - 30, wy - 30, wx + 30, wy + 30, wob=1), fill="white", edge="black", w=9, ew=7)
    sun(cv, 1210, 130, 60, face=True)
    cloud(cv, 240, 150, 1.3, "blue", fill="white")
    cv.text("MY RAINBOW HOUSE", 270, 940, 40, "purple", med="crayon", w=8)


def garden_rabbit(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .12, med="pencil", w=14)
    grass_strip(cv, .74, med="pencil", w=14)
    rabbit2(cv, 560, 840, 3.0, c="tan")
    for k in range(4):
        x = 1000 + k * 85
        cv.line([(x, 790), (x - 10, 710)], "green", w=10, med="felt", wob=1)
        cv.shape(poly(cv, [(x - 18, 790), (x + 18, 790), (x, 910)], wob=1), fill="orange", edge=dark("orange"), w=9, ew=7)
    for k in range(5):
        flower2(cv, 150 + k * 80, 830 + (k % 2) * 40, 150, c=cv.rng.choice(["yellow", "white", "pink"]))
    sun(cv, 1210, 120, 55)
    cv.text("THE RABBIT IN OUR GARDEN", 120, 28, 50, "navy", med="pencil", w=8)


def butterfly_garden(cv):
    W, H = cv.W, cv.H
    cv.shape(poly(cv, [(70, 70), (W - 70, 80), (W - 80, H - 70), (80, H - 80)], wob=2), fill="sky", fmed="collage")
    cv.shape(poly(cv, [(80, 760), (W - 80, 740), (W - 80, H - 80), (80, H - 80)], wob=2), fill="lime", fmed="collage")
    for k, (x, c_) in enumerate([(250, "red"), (480, "yellow"), (700, "pink"), (930, "orange"), (1150, "purple")]):
        cv.line([(x, 880), (x + cv.rng.uniform(-10, 10), 520 + 40 * (k % 2))], "forest", w=14, med="felt", wob=2)
        fy = 520 + 40 * (k % 2)
        for a in range(6):
            ang = a / 6 * 2 * math.pi
            cv.shape(cut(cv, ell(cv, x + math.cos(ang) * 52, fy + math.sin(ang) * 52, 42, 30, rot=ang, wob=.03, n=10), 4), fill=c_, fmed="collage")
        cv.shape(cut(cv, ell(cv, x, fy, 30, 30, wob=.03, n=9), 3), fill="gold", fmed="collage")
    for (bx, by, s, c1, c2) in [(400, 250, 1.6, "purple", "pink"), (900, 330, 2.0, "orange", "yellow"), (1180, 200, 1.1, "red", "orange")]:
        for sx in (-1, 1):
            cv.shape(cut(cv, ell(cv, bx + sx * 56 * s, by - 26 * s, 56 * s, 40 * s, rot=sx * -.5, wob=.03, n=10), 4), fill=c1, fmed="collage")
            cv.shape(cut(cv, ell(cv, bx + sx * 42 * s, by + 36 * s, 40 * s, 28 * s, rot=sx * .5, wob=.03, n=10), 4), fill=c2, fmed="collage")
        cv.line([(bx, by - 54 * s), (bx, by + 60 * s)], "black", w=11, med="felt", wob=.5)
    sun_x, sun_y = 160, 170
    cv.shape(cut(cv, ell(cv, sun_x, sun_y, 70, 70, wob=.02, n=12), 4), fill="yellow", fmed="collage")
    cv.text("BUTTERFLY GARDEN", 330, 800, 52, "white", med="felt", w=7)


def snail_race(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H * .6), (0, H * .6)], "sky", w=24, med="paint", over=0, angle=3)
    cv.scribble([(0, H * .6), (W, H * .6), (W, H), (0, H)], "lime", w=24, med="paint", over=0, angle=-2)
    for k, (x, y, c_, s) in enumerate([(300, 560, "orange", 1.7), (760, 720, "purple", 1.8), (1160, 880, "red", 1.5)]):
        snail2(cv, x, y, s, c=c_)
    cv.line([(980, 520), (980, 960)], "black", w=12, med="paint", wob=1)
    cv.text("FINISH", 900, 450, 50, "red", med="felt", w=9)
    sun(cv, 1230, 120, 70)
    cv.text("THE SNAIL RACE", 320, 30, 66, "purple", med="felt", w=10)
    cv.text("1", 340, 600, 50, "black", med="felt", w=8)


def dinosaur(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, H * .78), (W, H * .78), (W, H), (0, H)], "lime", w=20, med="felt", over=0, angle=2)
    # T-rex
    cv.shape(poly(cv, [(950, 700), (1380, 560), (1360, 640), (1000, 780)], wob=4), fill="green", edge=dark("green"), w=14, ew=9)
    cv.shape(ell(cv, 720, 600, 330, 250, rot=-.15), fill="green", edge=dark("green"), w=16, ew=10)
    for k in range(7):
        x = 520 + k * 80
        cv.shape([(x - 22, 400 + abs(k - 3) * 14), (x, 330 + abs(k - 3) * 14), (x + 22, 410 + abs(k - 3) * 14)], fill="orange", edge=dark("orange"), w=9, ew=7, over=0, fmed="felt")
    for dx in (-120, 60):
        cv.shape(poly(cv, [(720 + dx - 60, 780), (720 + dx + 70, 780), (720 + dx + 50, 930), (720 + dx - 120, 940), (720 + dx - 120, 900)], wob=3), fill="green", edge=dark("green"), w=14, ew=9)
        for t in (-100, -60, -20):
            cv.line([(720 + dx + t, 930), (720 + dx + t - 14, 960)], "white", w=8, med="felt", wob=.2)
    cv.shape(ell(cv, 390, 440, 210, 150, rot=.1), fill="green", edge=dark("green"), w=15, ew=10)
    cv.shape(poly(cv, [(220, 470), (560, 500), (540, 570), (230, 540)], wob=3), fill="green", edge=dark("green"), w=14, ew=9, over=2)
    for k in range(7):
        x = 250 + k * 40
        cv.shape([(x, 490 + k * 3), (x + 22, 490 + k * 3), (x + 11, 540 + k * 3)], fill="white", edge="black", w=6, ew=5, over=0, fmed="felt")
    cv.shape(ell(cv, 390, 410, 28), fill="yellow", edge="black", w=8, ew=7, fmed="felt")
    cv.dot(396, 410, 10, "black")
    for s in (-1, 1):
        cv.line([(560, 620), (500, 690), (470, 680)], "green", w=22, wob=1)
    cv.line([(470, 678), (452, 690)], "white", w=9, med="felt", wob=.2)
    cv.line([(520, 700), (498, 715)], "white", w=9, med="felt", wob=.2)
    cv.shape(ell(cv, 200, 120, 60), fill="yellow", edge="orange", w=11, ew=8)
    cv.text("DINOSAUR", 390, 40, 90, "red", med="felt", w=14)
    cv.text("ROAR", 70, 400, 50, "black", med="felt", w=9)


def birds_tree(cv):
    W, H = cv.W, cv.H
    sky_strip(cv, .1)
    grass_strip(cv, .86)
    # a big tree
    cv.shape(poly(cv, [(560, 900), (620, 480), (780, 480), (840, 900)], wob=4), fill="brown", edge=dark("brown"), w=15, ew=10)
    cv.shape(ell(cv, 700, 360, 440, 280), fill="green", edge=dark("green"), w=16, ew=10, gap=.9)
    cv.line([(780, 560), (1000, 480)], "brown", w=24, wob=2)
    cv.line([(620, 570), (420, 500)], "brown", w=22, wob=2)
    # nest with eggs
    cv.shape(ell(cv, 1000, 480, 90, 40), fill="tan", edge="brown", w=12, ew=9)
    for dx in (-35, 0, 35):
        cv.shape(ell(cv, 1000 + dx, 458, 18, 24, wob=.03, n=12), fill="sky", edge="blue", w=7, ew=6, fmed="felt")
    for (x, y, c_, s) in [(420, 440, "red", 1.0), (760, 250, "blue", 1.2), (620, 300, "yellow", .9)]:
        cv.shape(ell(cv, x, y, 45 * s, 34 * s), fill=c_, edge=dark(c_), w=11, ew=8)
        cv.shape(ell(cv, x - 40 * s, y - 20 * s, 24 * s), fill=c_, edge=dark(c_), w=9, ew=7)
        cv.shape([(x - 60 * s, y - 20 * s), (x - 95 * s, y - 14 * s), (x - 60 * s, y - 6 * s)], fill="orange", edge="orange", w=7, ew=5, over=0, fmed="felt")
        cv.dot(x - 46 * s, y - 26 * s, 5, "black")
        cv.line([(x + 40 * s, y), (x + 85 * s, y + 16 * s)], dark(c_), w=9, wob=.5)
    cv.line([(1130, 300), (1190, 260), (1250, 300)], "black", w=6, med="felt", wob=.6)
    cv.line([(1210, 190), (1260, 155), (1310, 190)], "black", w=6, med="felt", wob=.6)
    sun(cv, 150, 330, 60)
    cv.text("BIRDS IN MY TREE", 380, 20, 54, "navy", med="crayon", w=9)
