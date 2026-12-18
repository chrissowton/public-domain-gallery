"""Year 6 scenes (24)."""
import math

from kidart import C, col, dark, light, mix, ell, poly, rect, jit, cut, sm
from motifs6 import *
from motifs2 import cloud as cloud2

RUN = dict(lean=12, lth=58, lsh=8, rth=-38, rsh=-85, lua=-55, lfa=-20, rua=70, rfa=125)
STAND = dict(lua=8, lfa=8, rua=-8, rfa=-8)
KICK = dict(lean=-6, lth=-4, lsh=-2, rth=62, rsh=78, lua=-70, lfa=-85, rua=75, rfa=60)
JUMP = dict(lean=0, lth=25, lsh=-15, rth=-25, rsh=10, lua=105, lfa=110, rua=-105, rfa=-110)


def name_tag(cv, text, x=None, y=None, c="black", h=30):
    cv.text(text, cv.W - 330 if x is None else x, cv.H - 58 if y is None else y, h, c, med="pencil", w=5)


# ------------------------------------------------------------------ Room 3: people and portraits
def self_portrait(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "sky", w=14, med="pencil", gap=.5, over=0, angle=35)
    for k in range(5):
        cv.shape(ell(cv, 130 + k * 190, 150 + (k % 2) * 90, 90), fill=light("sky", .55), w=12, over=0, gap=.6, fmed="pencil")
    portrait6(cv, 500, 600, 430, skin="cocoa", hair="black", style="long", top="coral", lash=True, expr="smile", iris="brown")
    cv.text("SELF PORTRAIT", 230, 56, 60, "navy", med="pencil", w=7)
    name_tag(cv, "IMANI Y6")


def my_grandma(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "gold", w=26, med="pastel", gap=.8, over=0, angle=-20)
    cv.scribble([(0, H * .62), (W, H * .62), (W, H), (0, H)], light("orange", .3), w=26, med="pastel", gap=.8, over=0, angle=-20)
    portrait6(cv, 500, 600, 440, skin="peach", hair="grey", style="bun", top="olive", glasses=True, expr="smile", iris="blue", shade=True)
    for (fx, fy) in [(130, 1150), (240, 1230), (800, 1190), (880, 1100)]:
        for a in range(6):
            ang = a / 6 * 6.28
            cv.shape(ell(cv, fx + math.cos(ang) * 40, fy + math.sin(ang) * 40, 32, 22, rot=ang, wob=.03, n=10), fill="pink", w=12, over=1, gap=.7, fmed="pastel")
        cv.dot(fx, fy, 18, "yellow")
    cv.text("MY GRANDMA", 270, 50, 60, "maroon", med="pastel", w=11)
    name_tag(cv, "CALLUM Y6")


def best_friends(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "teal", w=26, med="paint", over=0, angle=2)
    cv.scribble([(0, H * .8), (W, H * .8), (W, H), (0, H)], "navy", w=26, med="paint", over=0, angle=-2)
    portrait6(cv, 400, 480, 520, skin="peach", hair="orange", style="plaits", top="purple", expr="grin", iris="green", freckles=True)
    portrait6(cv, 1010, 500, 500, skin="dark", hair="black", style="afro", top="yellow", expr="smile", iris="brown", lash=True)
    cv.text("BEST FRIENDS", 450, 30, 70, "white", med="felt", w=10)
    name_tag(cv, "SIENNA Y6", c="white")


def goalscorer(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 380, ["sky", light("sky", .35)], med="felt", w=22)
    cv.scribble([(0, 380), (W, 380), (W, H), (0, H)], "green", w=22, med="felt", gap=.8, over=0, angle=0)
    for k in range(8):
        cv.scribble([(0, 400 + k * 80), (W, 400 + k * 80), (W, 440 + k * 80), (0, 440 + k * 80)], dark("green", .12), w=18, med="felt", gap=.8, over=0, angle=0) if k % 2 else None
    # crowd
    for k in range(40):
        cv.shape(ell(cv, 20 + k * 36, 330 + (k % 3) * 10, 13, wob=.1, n=10), fill=cv.rng.choice(["peach", "tan", "cocoa"]), w=7, over=0, fmed="felt")
        cv.shape(rect(cv, 8 + k * 36, 346 + (k % 3) * 10, 34 + k * 36, 385, wob=1), fill=cv.rng.choice(["red", "blue", "yellow", "white", "purple"]), w=8, over=0, fmed="felt")
    # goal
    cv.line([(780, 640), (780, 400), (1330, 400), (1330, 640)], "white", w=16, med="felt", wob=1)
    for k in range(1, 9):
        cv.line([(780 + k * 61, 400), (780 + k * 61, 630)], "white", w=3, med="pencil", wob=.3)
    for k in range(1, 5):
        cv.line([(780, 400 + k * 55), (1330, 400 + k * 55)], "white", w=3, med="pencil", wob=.3)
    # keeper diving
    Fig(cv, 1040, 560, 120, dict(lean=78, lth=-70, lsh=-82, rth=-60, rsh=-85, lua=165, lfa=170, rua=150, rfa=160), skin="tan", hair="black", top="yellow", bottom="black", socks="black", shoes="white", style="short").draw()
    # striker
    Fig(cv, 330, 760, 185, KICK, skin="peach", hair="brown", top="red", bottom="white", socks="red", shoes="black", style="short").draw()
    shoe_ball(cv, 640, 790, 34)
    cv.line([(680, 780), (760, 700)], "white", w=4, med="pencil", wob=.5)
    cv.text("GOAL!", 520, 150, 120, "red", med="felt", w=18)
    name_tag(cv, "MASON Y6")


def ballet(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H * .72), (0, H * .72)], light("lilac", .6), w=20, med="wash", over=0, gap=.6, angle=88)
    cv.scribble([(0, H * .72), (W, H * .72), (W, H), (0, H)], "sand", w=20, med="wash", over=0, gap=.6, angle=2)
    # barre and mirror frame
    cv.line([(0, 760), (W, 740)], "brown", w=20, med="felt", wob=1)
    cv.line([(120, 500), (120, 740)], "brown", w=12, med="felt")
    cv.line([(870, 500), (870, 740)], "brown", w=12, med="felt")
    f = Fig(cv, 500, 860, 215, dict(lean=-4, lth=-2, lsh=-2, rth=-78, rsh=-92, lua=165, lfa=175, rua=-150, rfa=-170), skin="tan", hair="black", top="pink", bottom="pink", socks="peach", shoes="pink", style="bun", dress="pink")
    f.draw()
    # tutu layers
    for k in range(3):
        cv.line([(500 - 150 - k * 6, 870 - k * 14), (500, 890 - k * 10), (500 + 150 + k * 6, 870 - k * 14)], light("pink", .4), w=9, med="pencil", wob=.5)
    cv.text("BALLET", 380, 70, 80, "purple", med="felt", w=10)
    name_tag(cv, "POPPY Y6", x=640)


def family_dinner(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], light("orange", .55), w=22, med="felt", gap=.8, over=0, angle=80)
    # window
    cv.shape(rect(cv, 960, 90, 1300, 400, wob=1), fill="navy", edge="brown", w=16, ew=14, fmed="felt")
    cv.shape(ell(cv, 1120, 190, 46), fill="white", w=9, over=0, fmed="felt")
    for k in range(10):
        cv.dot(990 + (k * 83) % 300, 130 + (k * 47) % 250, 4, "yellow")
    people = [(240, 640, 330, "grey", "long", "peach", "purple", True), (520, 590, 330, "brown", "short", "tan", "red", False), (800, 640, 250, "yellow", "short", "peach", "green", False),
              (1070, 600, 330, "black", "bob", "cocoa", "blue", False), (1290, 650, 270, "dark", "short", "dark", "orange", False)]
    for (x, y, hh, hair, st, sk, top, gl) in people:
        portrait6(cv, x, y, hh * .62, skin=sk, hair=hair, style=st, top=top, glasses=gl, expr=cv.rng.choice(["smile", "grin"]), shade=False, iris="brown")
    cv.shape(poly(cv, [(40, 800), (1360, 800), (1400, 990), (0, 990)], wob=2), fill="red", edge="maroon", w=18, ew=8, fmed="felt")
    for k in range(10):
        cv.line([(40 + k * 130, 810), (20 + k * 140, 985)], "white", w=7, med="felt", wob=.5)
    for x in (260, 520, 800, 1070, 1290):
        cv.shape(ell(cv, x, 880, 68, 22, wob=.02), fill="white", edge="grey", w=10, ew=6, fmed="felt")
        cv.shape(ell(cv, x - 20, 878, 24, 10, wob=.05, n=12), fill=cv.rng.choice(["orange", "green", "brown"]), w=6, over=0, fmed="felt")
    cv.shape(ell(cv, 700, 925, 130, 36, wob=.02), fill="gold", edge="brown", w=12, ew=7, fmed="felt")
    cv.text("SUNDAY LUNCH", 440, 12, 60, "maroon", med="felt", w=9)
    name_tag(cv, "AMIR Y6", x=60, y=950, c="white")


def relay(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 300, ["sky", light("sky", .3)], med="paint", w=18)
    cv.scribble([(0, 300), (W, 300), (W, 400), (0, 400)], "green", w=14, med="paint", over=0, angle=0)
    cv.scribble([(0, 400), (W, 400), (W, H), (0, H)], "terracotta" if "terracotta" in C else (196, 90, 60), w=20, med="paint", over=0, angle=1)
    for k in range(5):
        cv.line([(0, 480 + k * 130), (W, 470 + k * 130)], "white", w=12, med="paint", wob=1)
    cv.line([(1250, 400), (1250, H)], "white", w=20, med="paint", wob=1)
    for k in range(60):
        cv.shape(ell(cv, 14 + k * 23, 345 + (k % 4) * 8, 9, wob=.1, n=8), fill=cv.rng.choice(["peach", "tan", "cocoa", "dark"]), w=6, over=0, fmed="felt")
    Fig(cv, 330, 600, 120, RUN, skin="tan", hair="black", top="red", bottom="red", socks="red", shoes="white", style="pony").draw()
    Fig(cv, 760, 760, 150, RUN, skin="peach", hair="yellow", top="blue", bottom="blue", socks="white", shoes="white", style="short").draw()
    Fig(cv, 1090, 900, 150, RUN, skin="cocoa", hair="black", top="yellow", bottom="yellow", socks="yellow", shoes="black", style="curly").draw()
    cv.line([(870, 760), (930, 740)], "gold", w=10, med="felt", wob=.2)
    cv.text("SPORTS DAY", 420, 40, 80, "navy", med="felt", w=11)
    name_tag(cv, "JASMINE Y6", c="white", x=60, y=940)


def our_teacher(cv):
    W, H = cv.W, cv.H
    cv.shape(rect(cv, 0, 0, W, 800, wob=0), fill=light("green", .5), w=14, over=0, fmed="pencil", gap=.5)
    cv.shape(rect(cv, 90, 120, W - 90, 560, wob=1), fill="white", edge="grey", w=12, ew=12, fmed="pencil")
    cv.text("HELLO YEAR 6!", 130, 200, 70, "blue", med="felt", w=10)
    cv.text("TODAY WE ARE", 130, 330, 46, "black", med="felt", w=8)
    cv.text("DRAWING OURSELVES", 130, 410, 46, "red", med="felt", w=8)
    cv.scribble([(0, 800), (W, 800), (W, H), (0, H)], "tan", w=14, med="pencil", gap=.5, over=0, angle=1)
    portrait6(cv, 500, 880, 400, skin="tan", hair="black", style="short", top="navy", glasses=True, tie="red", expr="smile", beard="black", iris="brown")
    name_tag(cv, "ETHAN Y6", c="black")


def playground(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 340, ["sky", light("sky", .4)], med="felt", w=18)
    cv.scribble([(0, 340), (W, 340), (W, H), (0, H)], "grey", w=18, med="felt", gap=.8, over=0, angle=0)
    cv.scribble([(0, 300), (W, 300), (W, 420), (0, 420)], "lime", w=18, med="felt", gap=.8, over=0, angle=0)
    for (tx, th) in [(120, 230), (420, 190), (1050, 210)]:
        tree6(cv, tx, 400, th * 1.5, leaf=cv.rng.choice(["green", "forest"]))
    # climbing frame
    for x in (900, 1280):
        cv.line([(x, 260), (x, 700)], "red", w=18, med="felt", wob=1)
    cv.line([(900, 260), (1280, 260)], "red", w=18, med="felt", wob=1)
    for k in range(5):
        cv.line([(900, 330 + k * 85), (1280, 330 + k * 85)], "yellow", w=9, med="felt", wob=1)
    # hopscotch
    for k in range(5):
        cv.line([(110, 880 - k * 78), (260, 880 - k * 78), (260, 810 - k * 78), (110, 810 - k * 78), (110, 880 - k * 78)], "white", w=9, med="felt", wob=1)
        cv.text(str(2 if k == 1 else 6 if k == 3 else "").upper() if k in (1, 3) else "", 150, 826 - k * 78, 36, "white", med="felt", w=5)
    Fig(cv, 220, 790, 100, dict(lth=-10, lsh=-8, rth=-10, rsh=-50, lua=40, lfa=70, rua=-70, rfa=-70), skin="peach", hair="brown", top="pink", bottom="navy", socks="white", shoes="red", style="pony").draw()
    # skipping rope
    Fig(cv, 600, 760, 105, dict(lth=2, lsh=2, rth=2, rsh=2, lua=50, lfa=95, rua=-50, rfa=-95), skin="cocoa", hair="black", top="yellow", bottom="purple", socks="white", shoes="white", style="bun").draw()
    cv.line([(430, 800), (480, 910), (600, 960), (720, 910), (770, 800), (790, 600), (600, 380), (410, 600), (430, 800)], "brown", w=6, med="felt", wob=.5)
    Fig(cv, 1100, 880, 100, dict(lean=15, lth=50, lsh=5, rth=-35, rsh=-80, lua=-50, lfa=-30, rua=75, rfa=110), skin="tan", hair="dark", top="green", bottom="grey", socks="white", shoes="black", style="short").draw()
    shoe_ball(cv, 1260, 920, 30)
    cv.text("PLAYTIME", 520, 30, 76, "purple", med="felt", w=11)
    name_tag(cv, "EVIE Y6", c="white", x=60, y=940)


def school_band(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "maroon", w=22, med="felt", gap=.8, over=0, angle=20)
    cv.scribble([(0, 780), (W, 780), (W, H), (0, H)], dark("brown", .1), w=22, med="felt", gap=.8, over=0, angle=2)
    for (x, y, c_) in [(150, 120, "yellow"), (1250, 150, "yellow"), (700, 90, "orange")]:
        cv.shape(ell(cv, x, y, 70, 40, wob=.02), fill=c_, edge="gold", w=14, ew=6, fmed="felt")
    # drum kit
    cv.shape(ell(cv, 700, 700, 125, 125, wob=.02), fill="red", edge="black", w=14, ew=9, fmed="felt")
    cv.text("BAND", 645, 675, 40, "white", med="felt", w=7)
    for (x, y, rx, ry) in [(520, 520, 95, 52), (880, 520, 95, 52), (430, 700, 110, 60)]:
        cv.shape(ell(cv, x, y, rx, ry, wob=.01), fill="blue", edge="black", w=12, ew=8, fmed="felt")
        cv.shape(ell(cv, x, y + 12, rx, ry * .85, wob=.01), fill=None, edge="grey", w=10, ew=8)
    for (x, y) in [(320, 400), (1020, 400)]:
        cv.line([(x, y + 10), (x, 600)], "grey", w=8, med="felt")
        cv.shape(ell(cv, x, y, 100, 18, wob=.01), fill="gold", edge="brown", w=10, ew=7, fmed="felt")
    Fig(cv, 700, 520, 100, dict(lth=70, lsh=0, rth=70, rsh=0, lua=100, lfa=150, rua=-100, rfa=-150), skin="peach", hair="orange", top="green", bottom="navy", socks="white", shoes="black", style="short").draw()
    # guitarist
    Fig(cv, 220, 800, 120, dict(lth=-8, lsh=-6, rth=12, rsh=8, lua=60, lfa=90, rua=-55, rfa=-70), skin="cocoa", hair="black", top="yellow", bottom="black", socks="black", shoes="white", style="curly").draw()
    cv.shape(ell(cv, 120, 700, 90, 62, rot=-.5, wob=.02), fill="brown", edge="black", w=12, ew=8, fmed="felt")
    cv.shape(ell(cv, 120, 700, 22, wob=.02), fill="black", w=6, over=0, fmed="felt")
    cv.line([(170, 670), (330, 560)], "brown", w=14, med="felt", wob=.5)
    # singer
    Fig(cv, 1190, 800, 125, dict(lth=-8, lsh=-6, rth=8, rsh=6, lua=100, lfa=165, rua=-20, rfa=-25), skin="tan", hair="black", top="purple", bottom="white", socks="black", shoes="black", style="long", dress=None).draw()
    cv.line([(1210, 480), (1215, 450)], "grey", w=12, med="felt")
    cv.text("OUR SCHOOL BAND", 420, 30, 60, "gold", med="felt", w=10)
    name_tag(cv, "ROHAN Y6", c="white", x=60, y=940)


def skateboard(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, 600), (0, 600)], "orange", w=14, med="pencil", gap=.5, over=0, angle=0)
    sky_bands(cv, 0, 360, [light("sky", .1), light("sky", .4)], med="pencil", w=14)
    for k in range(9):
        cv.shape(rect(cv, 20 + k * 160, 250 + (k % 3) * 40, 150 + k * 160, 620, wob=1), fill=cv.rng.choice(["grey", "olive", "navy", "maroon"]), edge="black", w=12, ew=5, fmed="pencil", gap=.5, over=1)
        for r_ in range(6):
            for c_ in range(2):
                cv.shape(rect(cv, 45 + k * 160 + c_ * 50, 290 + (k % 3) * 40 + r_ * 50, 75 + k * 160 + c_ * 50, 320 + (k % 3) * 40 + r_ * 50, wob=0), fill="yellow" if cv.rng.random() < .4 else "black", w=8, over=0, gap=.5, fmed="pencil")
    cv.scribble([(0, 620), (W, 620), (W, H), (0, H)], "grey", w=14, med="pencil", gap=.5, over=0, angle=2)
    cv.shape([(780, 940), (1400, 940), (1400, 640), (1250, 700), (1000, 840)], fill="tan", edge="black", w=14, ew=7, fmed="pencil", gap=.5)
    Fig(cv, 640, 560, 160, JUMP, skin="peach", hair="yellow", top="red", bottom="navy", socks="white", shoes="black", style="short", hat=None).draw()
    cv.shape(ell(cv, 640, 900, 150, 24, wob=.02), fill=dark("grey", .3), w=10, over=0, gap=.6, fmed="pencil", knock=False)
    cv.shape(poly(cv, [(500, 760), (780, 740), (775, 770), (505, 790)], wob=1), fill="green", edge="black", w=11, ew=7, fmed="pencil", gap=.5)
    for wx in (550, 730):
        cv.dot(wx, 800, 15, "white")
    cv.text("KICKFLIP!", 120, 880, 70, "black", med="pencil", w=9)
    name_tag(cv, "DEV Y6")


def swimming(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], "sky", w=16, med="wash", gap=.6, over=0, angle=4)
    for k in range(9):
        y = 40 + k * 110
        cv.scribble([(0, y), (W, y + 8), (W, y + 100), (0, y + 92)], mix("sky", "blue", .15 + .05 * (k % 2)), w=16, med="wash", gap=.6, over=0, angle=1)
    for k in range(5):
        y = 150 + k * 190
        cv.line([(0, y), (W, y - 8)], "white", w=8, med="felt", wob=1)
        for j in range(24):
            cv.dot(30 + j * 60, y - 4 - j * .3, 11, "red" if j % 2 else "white")
    cv.line([(0, 70), (W, 60)], "navy", w=12, med="felt")
    sw = [(280, 350)]
    # swimmer: head, one arm over, body in the water
    cv.shape(ell(cv, 720, 420, 120, 46, wob=.02), fill="tan", edge=dark("tan", .5), w=10, ew=6, fmed="felt")
    cv.shape(ell(cv, 880, 410, 42), fill="tan", edge=dark("tan", .5), w=9, ew=6, fmed="felt")
    cv.shape(sm(cv, [(850, 390), (880, 360), (920, 380), (920, 410), (870, 430)]), fill="red", edge="red", w=9, ew=6, fmed="felt")
    cv.line([(780, 400), (860, 300), (960, 250), (1010, 300)], "tan", w=30, med="felt", wob=1)
    cv.dot(1010, 305, 20, "tan", med="felt")
    cv.line([(380, 420), (300, 380), (250, 350)], "tan", w=26, med="felt", wob=1)
    cv.line([(380, 440), (290, 450), (240, 470)], "tan", w=26, med="felt", wob=1)
    for k in range(9):
        a = k / 9 * 6.28
        cv.dot(260 + math.cos(a) * 60, 360 + math.sin(a) * 40, 6, "white", med="felt")
    for (x, y) in [(980, 230), (1030, 270), (940, 210), (1060, 210)]:
        cv.shape(ell(cv, x, y, 14), fill="white", w=7, over=0, fmed="felt")
    cv.text("SWIMMING LESSON", 280, 880, 70, "navy", med="felt", w=10)
    name_tag(cv, "NIA Y6", x=1180, y=60, c="navy")


# ------------------------------------------------------------------ Room 4: places and nature
def seaside(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 330, ["sky", light("sky", .3), light("sky", .55), light("yellow", .7)], med="paint", w=18)
    sun6(cv, 1130, 280, 64, halo=True)
    cv.scribble([(0, 330), (W, 330), (W, 620), (0, 620)], "blue", w=18, med="paint", over=0, angle=1)
    cv.scribble([(0, 460), (W, 460), (W, 620), (0, 620)], mix("blue", "teal", .35), w=18, med="paint", over=0, angle=1)
    for r_ in range(7):
        for k in range(14):
            x = 40 + k * 100 + (r_ % 2) * 50 + cv.rng.uniform(-8, 8)
            y = 380 + r_ * 36
            cv.line([(x - 26, y), (x - 10, y - 12), (x, y), (x + 10, y - 12), (x + 26, y)], "white", w=7, med="paint", wob=.5)
    cv.scribble([(0, 620), (W, 620), (W, H), (0, H)], "sand", w=18, med="paint", over=0, angle=-2)
    cv.scribble([(0, 620), (500, 620), (400, 700), (0, 700)], mix("sand", "white", .4), w=14, med="paint", over=0, angle=-2)
    # lighthouse on rocks
    cv.shape(sm(cv, [(180, 640), (230, 560), (320, 520), (420, 560), (480, 640)]), fill="grey", edge="black", w=14, ew=6, fmed="paint")
    cv.shape(poly(cv, [(280, 540), (420, 540), (400, 240), (300, 240)], wob=2), fill="white", edge="grey", w=14, ew=6, fmed="paint")
    for (y0, y1) in [(300, 360), (430, 490)]:
        cv.shape(poly(cv, [(305 + (y0 - 240) * .05, y0), (395 - (y0 - 240) * .05, y0), (392 - (y1 - 240) * .05, y1), (308 + (y1 - 240) * .05, y1)], wob=1), fill="red", fmed="paint")
    cv.shape(rect(cv, 295, 200, 405, 240, wob=1), fill="black", fmed="paint")
    cv.shape(rect(cv, 315, 150, 385, 200, wob=1), fill="yellow", edge="black", w=9, ew=6, fmed="paint")
    cv.shape(poly(cv, [(300, 150), (350, 90), (400, 150)], wob=1), fill="red", edge="black", w=9, ew=6, fmed="paint")
    for (x, y) in [(760, 200), (900, 150), (1020, 220)]:
        bird6(cv, x, y, 1.3)
    # foreground: boat and rocks
    cv.shape(poly(cv, [(780, 800), (1080, 800), (1020, 900), (840, 900)], wob=2), fill="red", edge="black", w=12, ew=6, fmed="paint")
    cv.line([(930, 800), (930, 560)], "brown", w=10, med="paint")
    cv.shape(poly(cv, [(940, 580), (1060, 780), (940, 780)], wob=1), fill="white", edge="grey", w=10, ew=5, fmed="paint")
    cv.shape(poly(cv, [(920, 600), (850, 780), (920, 780)], wob=1), fill="yellow", edge="grey", w=10, ew=5, fmed="paint")
    for (x, y, r_) in [(150, 880, 90), (300, 930, 60), (1250, 900, 80)]:
        cv.shape(sm(cv, [(x - r_, y + r_ * .5), (x - r_ * .6, y - r_ * .5), (x + r_ * .3, y - r_ * .7), (x + r_, y + r_ * .5)]), fill="grey", edge="black", w=12, ew=6, fmed="paint")
    name_tag(cv, "HARRIET Y6")


def autumn_woods(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], light("sky", .5), w=26, med="pastel", gap=.7, over=0, angle=80)
    cv.scribble([(0, 0), (W, 0), (W, 360), (0, 360)], light("yellow", .5), w=26, med="pastel", gap=.7, over=0, angle=75)
    cv.scribble([(0, 520), (W, 520), (W, H), (0, H)], "olive", w=26, med="pastel", gap=.7, over=0, angle=5)
    # path vanishing into the trees
    cv.shape([(560, 520), (850, 520), (1250, H), (110, H)], fill="sand", w=26, fmed="pastel", gap=.7, over=2, knock=True)
    for k in range(5):
        cv.line([(700 - k * 6, 530 + k * 40), (700 - k * 40 - 40, 600 + k * 120)], dark("sand", .25), w=18, med="pastel", wob=2)
    cols = ["orange", "red", "gold", "yellow", "coral", "brown"]
    for (x, yb, h, big) in [(520, 560, 330, 0), (880, 560, 330, 0), (330, 700, 560, 1), (1060, 700, 560, 1), (110, 860, 800, 1), (1290, 860, 800, 1), (650, 540, 200, 0), (780, 540, 210, 0)]:
        cv.shape(poly(cv, [(x - h * .05, yb), (x - h * .035, yb - h * .6), (x + h * .035, yb - h * .6), (x + h * .05, yb)], wob=2), fill="brown", edge=dark("brown"), w=12, ew=7, fmed="pastel", gap=.7)
        for k in range(11):
            ax, ay = x + cv.rng.uniform(-.36, .36) * h, yb - h * (.62 + cv.rng.uniform(0, .38))
            cv.shape(ell(cv, ax, ay, h * cv.rng.uniform(.1, .18), wob=.1, n=12), fill=cv.rng.choice(cols), w=12, over=2, gap=.8, fmed="pastel", knock=False)
    for k in range(90):
        x, y = cv.rng.uniform(0, W), cv.rng.uniform(760, H)
        cv.dot(x, y, cv.rng.uniform(6, 13), cv.rng.choice(cols), med="pastel")
    name_tag(cv, "FINN Y6", c="black")


def city_night(cv):
    W, H = cv.W, cv.H
    # black sugar paper, chalk pastels
    cv.scribble([(0, 0), (W, 0), (W, 700), (0, 700)], "navy", w=26, med="pastel", gap=1.1, over=0, angle=80, p=.7)
    cv.shape(ell(cv, 760, 250, 96), fill="white", w=12, over=1, gap=.5, fmed="pastel", knock=False)
    for k in range(70):
        cv.dot(cv.rng.uniform(20, W - 20), cv.rng.uniform(20, 560), cv.rng.uniform(3, 6), "white", med="pastel")
    x = -20
    cols = ["purple", "navy", "teal", "maroon", "blue", dark("grey", .2)]
    while x < W:
        w = cv.rng.uniform(110, 200)
        h = cv.rng.uniform(340, 900)
        top = H - 250 - h
        c_ = cv.rng.choice(cols)
        cv.shape(rect(cv, x, top, x + w, H, wob=1), fill=c_, edge=light(c_, .35), w=14, ew=6, fmed="pastel", gap=.7, over=1)
        for r_ in range(int((h - 40) / 62)):
            for c2 in range(int((w - 20) / 44)):
                if cv.rng.random() < .55:
                    cv.shape(rect(cv, x + 16 + c2 * 44, top + 30 + r_ * 62, x + 40 + c2 * 44, top + 62 + r_ * 62, wob=0), fill=cv.rng.choice(["yellow", "gold", "white", "orange"]), w=9, over=0, gap=.6, fmed="pastel")
        x += w + cv.rng.uniform(-10, 14)
    # river reflections
    cv.scribble([(0, H - 250), (W, H - 250), (W, H), (0, H)], "ink", w=24, med="pastel", gap=1.0, over=0, angle=2, p=.8)
    for k in range(60):
        x0 = cv.rng.uniform(10, W - 10)
        y0 = H - 230 + cv.rng.uniform(0, 190)
        cv.line([(x0, y0), (x0 + cv.rng.uniform(-8, 8), y0 + cv.rng.uniform(20, 50))], cv.rng.choice(["yellow", "gold", "white", "orange"]), w=8, med="pastel", wob=1)
    cv.text("CITY AT NIGHT", 150, 50, 58, "white", med="pastel", w=9)
    cv.text("ANAYA Y6", 700, H - 50, 30, "white", med="pencil", w=5)


def horse_field(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 500, ["sky", light("sky", .3), light("sky", .6)], med="pencil", w=14)
    puff(cv, 300, 170, 1.4)
    puff(cv, 1050, 120, 1.1)
    hill(cv, 540, 60, "lime", med="pencil", w=14, n=4)
    hill(cv, 640, 50, "green", med="pencil", w=14, n=3)
    cv.scribble([(0, 700), (W, 700), (W, H), (0, H)], "olive", w=14, med="pencil", gap=.5, over=0, angle=2)
    # fence
    for k in range(9):
        x = 40 + k * 170
        cv.line([(x, 560), (x, 760)], "brown", w=14, med="pencil", wob=.5)
    for y in (590, 660, 730):
        cv.line([(0, y), (W, y + 4)], "brown", w=12, med="pencil", wob=.5)
    # horse in profile, facing left
    hx, hy = 700, 640
    cv.line([(hx + 280, hy - 60), (hx + 360, hy + 40), (hx + 330, hy + 220)], "black", w=22, med="pencil", wob=1)
    body = [(hx - 220, hy - 40), (hx - 150, hy - 120), (hx + 120, hy - 130), (hx + 250, hy - 60), (hx + 260, hy + 40), (hx + 190, hy + 100), (hx - 100, hy + 100), (hx - 200, hy + 50)]
    legs = [(hx - 190, hy + 60, hx - 220, hy + 330), (hx - 110, hy + 80, hx - 120, hy + 330), (hx + 120, hy + 80, hx + 140, hy + 330), (hx + 200, hy + 60, hx + 250, hy + 320)]
    for (x0, y0, x1, y1) in legs:
        cv.shape(poly(cv, [(x0 - 22, y0), (x0 + 22, y0), (x1 + 12, y1), (x1 - 12, y1)], wob=2), fill="brown", edge="black", w=12, ew=5, fmed="pencil", gap=.5)
        cv.shape(poly(cv, [(x1 - 14, y1), (x1 + 14, y1), (x1 + 16, y1 + 28), (x1 - 16, y1 + 28)], wob=1), fill="black", w=8, over=0, gap=.5, fmed="pencil")
    cv.shape(sm(cv, body), fill="brown", edge=dark("brown", .5), w=13, ew=6, fmed="pencil", gap=.5)
    cv.shape(poly(cv, [(hx - 180, hy - 90), (hx - 110, hy - 130), (hx - 250, hy - 330), (hx - 360, hy - 280)], wob=2), fill="brown", edge=dark("brown", .5), w=13, ew=6, fmed="pencil", gap=.5)
    cv.shape(sm(cv, [(hx - 250, hy - 330), (hx - 340, hy - 300), (hx - 470, hy - 160), (hx - 440, hy - 120), (hx - 330, hy - 190), (hx - 270, hy - 250)]), fill="brown", edge=dark("brown", .5), w=13, ew=6, fmed="pencil", gap=.5)
    cv.shape(poly(cv, [(hx - 310, hy - 305), (hx - 285, hy - 380), (hx - 265, hy - 310)], wob=1), fill="brown", edge="black", w=9, ew=5, fmed="pencil", gap=.5, over=1)
    cv.line([(hx - 270, hy - 330), (hx - 300, hy - 380), (hx - 230, hy - 280), (hx - 160, hy - 120)], "black", w=22, med="pencil", wob=2)
    cv.dot(hx - 345, hy - 262, 8, "black")
    cv.dot(hx - 455, hy - 130, 6, "black")
    cv.line([(hx - 200, hy - 40), (hx - 100, hy + 40)], dark("brown", .4), w=6, med="pencil", wob=2)
    cv.text("MY FAVOURITE HORSE", 300, 40, 52, "navy", med="pencil", w=8)
    name_tag(cv, "GRACE Y6")


def sunflowers(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, 900), (0, 900)], "teal", w=24, med="paint", over=0, angle=3)
    cv.scribble([(0, 900), (W, 900), (W, H), (0, H)], "gold", w=24, med="paint", over=0, angle=-3)
    cv.shape(poly(cv, [(360, 1000), (640, 1000), (680, 1300), (320, 1300)], wob=3), fill="blue", edge="navy", w=18, ew=9, fmed="paint")
    stems = [(500, 1000, 360, 360), (500, 1000, 640, 300), (500, 1000, 500, 220), (500, 1000, 250, 520), (500, 1000, 770, 480)]
    for (sx, sy, fx, fy) in stems:
        cv.line([(sx, sy), ((sx + fx) / 2 + cv.rng.uniform(-20, 20), (sy + fy) / 2), (fx, fy + 60)], "forest", w=24, med="paint", wob=3)
    for (fx, fy, r_) in [(360, 360, 130), (640, 300, 140), (500, 220, 120), (250, 520, 110), (770, 480, 115)]:
        for a in range(14):
            ang = a / 14 * 2 * math.pi
            cv.shape(poly(cv, [(fx + math.cos(ang - .22) * r_ * .5, fy + math.sin(ang - .22) * r_ * .5), (fx + math.cos(ang) * r_ * 1.35, fy + math.sin(ang) * r_ * 1.35), (fx + math.cos(ang + .22) * r_ * .5, fy + math.sin(ang + .22) * r_ * .5)], wob=1), fill="yellow" if a % 2 else "gold", edge="orange", w=14, ew=5, fmed="paint")
        cv.shape(ell(cv, fx, fy, r_ * .55, wob=.02), fill="brown", edge="black", w=14, ew=6, fmed="paint")
        for k in range(14):
            cv.dot(fx + cv.rng.uniform(-.4, .4) * r_, fy + cv.rng.uniform(-.4, .4) * r_, 4, "black", med="felt")
    for (lx, ly, d) in [(430, 760, -1), (580, 700, 1), (400, 560, -1)]:
        cv.shape(poly(cv, [(lx, ly), (lx + d * 110, ly - 40), (lx + d * 150, ly + 20), (lx + d * 40, ly + 40)], wob=2), fill="green", edge="forest", w=12, ew=5, fmed="paint")
    cv.text("LEON Y6", 700, H - 55, 30, "navy", med="pencil", w=5)


def volcano(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 700, ["maroon", mix("red", "maroon", .3), "red", mix("red", "orange", .5), "orange", mix("orange", "yellow", .5), light("orange", .4)], med="paint", w=18)
    cv.scribble([(0, 690), (W, 690), (W, H), (0, H)], "blue", w=18, med="paint", over=0, angle=1)
    for k in range(10):
        cv.line([(30 + k * 140, 760 + (k % 3) * 60), (60 + k * 140, 750 + (k % 3) * 60), (90 + k * 140, 765 + (k % 3) * 60)], "white", w=7, med="paint", wob=.5)
    # smoke
    for (x, y, r_) in [(700, 170, 130), (560, 260, 110), (860, 280, 120), (480, 110, 90), (900, 120, 100), (700, 330, 100)]:
        cv.shape(ell(cv, x, y, r_, wob=.08), fill=dark("grey", .35), w=16, over=2, gap=.8, fmed="paint", knock=False)
    cone = [(220, 760), (600, 360), (800, 360), (1180, 760)]
    cv.shape(sm(cv, [(220, 760), (420, 560), (600, 380), (700, 340), (800, 380), (980, 560), (1180, 760)]), fill="brown", edge="black", w=16, ew=8, fmed="paint")
    cv.shape(poly(cv, [(600, 380), (700, 340), (800, 380), (740, 420), (700, 400), (640, 440)], wob=2), fill="red", edge="black", w=10, ew=5, fmed="paint", knock=False)
    for (x0, x1) in [(650, 560), (700, 700), (760, 880), (720, 1000)]:
        cv.line([(700, 400), ((700 + x0) / 2, 520), (x1, 760)], "orange", w=22, med="paint", wob=3)
    cv.line([(700, 400), (650, 560), (560, 700), (500, 770)], "orange", w=24, med="paint", wob=3)
    cv.line([(700, 400), (720, 560), (800, 700), (820, 770)], "yellow", w=14, med="paint", wob=3)
    for (x, y, r_) in [(330, 220, 28), (1040, 250, 34), (260, 380, 22), (1130, 420, 26)]:
        cv.shape(ell(cv, x, y, r_), fill="red", edge="black", w=10, ew=6, fmed="paint", knock=False)
        cv.line([(x, y + r_), (x + 14, y + r_ * 2.4)], "orange", w=9, med="paint")
    cv.text("MOUNT VESUVIUS", 260, 900, 75, "yellow", med="felt", w=12)
    cv.text("JAYDEN Y6", 60, 40, 30, "white", med="pencil", w=5)


def our_village(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], light("sky", .35), w=24, med="wash", gap=.6, over=0, angle=2)
    for (x, y, s) in [(260, 150, 1.4), (900, 110, 1.7), (1200, 220, 1.1)]:
        cv.shape(ell(cv, x, y, 90 * s, 36 * s, wob=.08), fill="white", w=24, over=2, gap=.6, fmed="wash", knock=False)
    hill(cv, 520, 80, "lime", med="wash", w=24, n=3, edge=False)
    hill(cv, 600, 60, "green", med="wash", w=24, n=4, edge=False)
    cv.scribble([(0, 800), (W, 800), (W, H), (0, H)], mix("green", "lime", .5), w=24, med="wash", gap=.6, over=0, angle=2)
    cv.line(ridge(cv, 520, 80, n=3)[:-2], "forest", w=6, med="felt", wob=1)
    cv.line(ridge(cv, 600, 60, n=4)[:-2], "forest", w=6, med="felt", wob=1)
    # river and bridge
    cv.line([(1100, 640), (900, 780), (860, 900), (880, 990)], "sky", w=110, med="wash", wob=4)
    # church
    cv.shape(rect(cv, 330, 440, 560, 740, wob=1), fill="sand", edge="brown", w=20, ew=7, fmed="wash")
    cv.shape(rect(cv, 430, 280, 520, 450, wob=1), fill="sand", edge="brown", w=20, ew=7, fmed="wash")
    cv.shape(poly(cv, [(420, 285), (475, 130), (530, 285)], wob=1), fill="grey", edge="black", w=14, ew=6, fmed="wash")
    cv.line([(475, 130), (475, 70)], "black", w=7, med="felt")
    cv.line([(455, 95), (495, 95)], "black", w=7, med="felt")
    cv.shape(poly(cv, [(310, 450), (445, 380), (580, 450)], wob=1), fill="brown", edge="black", w=14, ew=6, fmed="wash")
    cv.shape(sm(cv, [(380, 740), (380, 620), (445, 570), (510, 620), (510, 740)]), fill="brown", edge="black", w=11, ew=6, fmed="wash")
    cv.shape(ell(cv, 475, 350, 25), fill="white", edge="black", w=8, ew=5, fmed="wash")
    for (hx, hy, w_, h_, wall, roof) in [(720, 760, 200, 150, "coral", "brown"), (980, 800, 230, 170, "yellow", "red"), (1250, 780, 210, 160, "cream", "navy"), (110, 780, 220, 160, "pink", "maroon")]:
        house6(cv, hx, hy, w_, h_, wall=wall, roof=roof, side=False, windows=2, floors=1)
    for (x, y, h_) in [(640, 790, 250), (1150, 770, 280), (260, 820, 270), (1330, 800, 240)]:
        tree6(cv, x, y, h_, leaf=cv.rng.choice(["green", "forest", "olive"]))
    cv.text("OUR VILLAGE", 480, 20, 54, "navy", med="felt", w=8)
    cv.text("BETHANY Y6", 1010, H - 55, 30, "navy", med="pencil", w=5)


def bonfire_night(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, 760), (0, 760)], "ink", w=26, med="pastel", gap=1.1, over=0, angle=75, p=.7)
    # fireworks
    bursts = [(300, 250, 190, "red", "orange"), (780, 180, 230, "yellow", "white"), (1130, 330, 170, "green", "lime"), (560, 430, 120, "pink", "purple"), (1250, 120, 100, "sky", "white")]
    for (x, y, r_, c1, c2) in bursts:
        n = 18
        for k in range(n):
            a = k / n * 2 * math.pi
            c_ = c1 if k % 2 else c2
            cv.line([(x + math.cos(a) * r_ * .25, y + math.sin(a) * r_ * .25), (x + math.cos(a) * r_, y + math.sin(a) * r_)], c_, w=9, med="pastel", wob=1, taper=True)
            cv.dot(x + math.cos(a) * r_ * 1.08, y + math.sin(a) * r_ * 1.08, 7, c_, med="pastel")
        cv.dot(x, y, 12, "white", med="pastel")
    for k in range(40):
        cv.dot(cv.rng.uniform(20, W - 20), cv.rng.uniform(20, 560), cv.rng.uniform(2, 4), "white", med="pastel")
    cv.scribble([(0, 760), (W, 760), (W, H), (0, H)], mix("ink", "grey", .25), w=26, med="pastel", gap=.9, over=0, angle=2, p=.8)
    # bonfire
    for (dx, dy, hh, c_) in [(-90, 0, 230, "red"), (80, 0, 260, "orange"), (0, -30, 340, "orange"), (-30, 20, 200, "yellow"), (50, 10, 170, "yellow")]:
        cv.shape(poly(cv, [(700 + dx - 70, 880 + dy), (700 + dx - 20, 880 - hh * .6 + dy), (700 + dx + 10, 880 - hh + dy), (700 + dx + 30, 880 - hh * .5 + dy), (700 + dx + 90, 880 - hh * .7 + dy), (700 + dx + 80, 880 + dy)], wob=3), fill=c_, w=13, over=1, gap=.7, fmed="pastel", knock=False)
    for k in range(5):
        cv.line([(560 + k * 60, 930), (640 + k * 40, 840)], "brown", w=22, med="pastel", wob=2)
    # crowd silhouettes
    for k in range(18):
        x = 40 + k * 78 + cv.rng.uniform(-10, 10)
        hh = cv.rng.uniform(150, 230)
        if 480 < x < 940:
            continue
        cv.shape(ell(cv, x, H - hh - 20, 28, wob=.05, n=14), fill="black", edge=None, w=12, over=0, gap=.5, fmed="felt")
        cv.shape(sm(cv, [(x - 40, H), (x - 36, H - hh * .6), (x, H - hh * .75), (x + 36, H - hh * .6), (x + 40, H)]), fill="black", edge=None, w=12, fmed="felt")
    cv.text("TARIQ Y6", 60, H - 40, 28, "white", med="pencil", w=5)


def balloons(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 1150, [light("sky", .1), light("sky", .25), light("sky", .4), light("sky", .55), light("yellow", .6), light("yellow", .75)], med="felt", w=22)
    puff(cv, 220, 380, 1.3)
    puff(cv, 780, 240, 1.0)
    hill(cv, 1060, 70, "lime", med="felt", w=22, n=3)
    hill(cv, 1170, 50, "green", med="felt", w=22, n=4)
    for k in range(6):
        cv.line([(0, 1230 + k * 30), (W, 1220 + k * 30)], dark("green", .2), w=5, med="felt", wob=1)
    pats = ["stripes", "zig", "dots", "stripes2"]
    for i, (x, y, r_, c1, c2, p_) in enumerate([(300, 460, 180, "red", "yellow", 0), (700, 620, 130, "blue", "white", 1), (520, 220, 100, "purple", "pink", 2), (760, 340, 75, "orange", "yellow", 3)]):
        env = sm(cv, [(x - r_, y), (x - r_ * .8, y - r_ * .8), (x, y - r_ * 1.2), (x + r_ * .8, y - r_ * .8), (x + r_, y), (x + r_ * .6, y + r_ * .8), (x + r_ * .25, y + r_ * 1.2), (x - r_ * .25, y + r_ * 1.2), (x - r_ * .6, y + r_ * .8)])
        cv.shape(env, fill=c1, edge="black", w=14, ew=6, fmed="felt")
        for k in range(-2, 3):
            if p_ in (0, 3):
                cv.line([(x + k * r_ * .32, y - r_ * 1.15 + abs(k) * r_ * .15), (x + k * r_ * .2, y + r_ * 1.1)], c2, w=r_ * .12, med="felt", wob=1)
        if p_ == 1:
            for k in range(12):
                cv.dot(x + cv.rng.uniform(-.8, .8) * r_, y + cv.rng.uniform(-.8, .8) * r_ * .7, r_ * .08, c2, med="felt")
        if p_ == 2:
            cv.line([(x - r_, y + r_ * .1), (x + r_, y + r_ * .1)], c2, w=r_ * .22, med="felt", wob=1)
        cv.shape(env, fill=None, edge="black", w=14, ew=6)
        cv.shape(poly(cv, [(x - r_ * .2, y + r_ * 1.45), (x + r_ * .2, y + r_ * 1.45), (x + r_ * .17, y + r_ * 1.7), (x - r_ * .17, y + r_ * 1.7)], wob=1), fill="brown", edge="black", w=10, ew=5, fmed="felt")
        for s in (-1, 1):
            cv.line([(x + s * r_ * .22, y + r_ * 1.15), (x + s * r_ * .18, y + r_ * 1.45)], "black", w=5, med="felt", wob=.3)
    cv.text("UP, UP AND AWAY", 150, 30, 70, "navy", med="felt", w=10)
    cv.text("MATILDA Y6", 650, H - 50, 30, "white", med="pencil", w=5)


def under_sea(cv):
    W, H = cv.W, cv.H
    cv.shape(poly(cv, [(60, 60), (W - 60, 70), (W - 70, H - 60), (70, H - 70)], wob=2), fill="teal", fmed="collage")
    for k in range(5):
        y = 110 + k * 160
        cv.shape(cut(cv, [(70 + (k % 2) * 40, y + 30)] + [(70 + j * 90 + (k % 2) * 40, y + (14 if j % 2 else 36)) for j in range(1, 16)] + [(W - 70, y + 90), (70, y + 90)], 3), fill=mix("teal", "blue", .12 + .12 * k), fmed="collage")
    cv.shape(cut(cv, [(70, H - 180), (400, H - 200), (900, H - 190), (W - 70, H - 210), (W - 70, H - 70), (70, H - 70)], 4), fill="sand", fmed="collage")
    for (x, y, s, c1, c2, d) in [(420, 520, 1.6, "orange", "yellow", 1), (960, 400, 1.3, "pink", "purple", -1), (700, 780, 1.0, "yellow", "red", 1), (230, 300, .9, "lilac", "sky", -1), (1120, 700, 1.1, "orange", "white", -1)]:
        cv.shape(cut(cv, ell(cv, x, y, 110 * s, 62 * s, wob=.02, n=14), 4), fill=c1, fmed="collage")
        cv.shape(cut(cv, [(x - d * 100 * s, y), (x - d * 190 * s, y - 70 * s), (x - d * 190 * s, y + 70 * s)], 4), fill=c2, fmed="collage")
        for k in range(3):
            cv.shape(cut(cv, ell(cv, x + d * (10 - k * 40) * s, y, 16 * s, 32 * s, wob=.03, n=9), 2), fill=c2, fmed="collage")
        cv.shape(cut(cv, ell(cv, x + d * 70 * s, y - 14 * s, 17 * s, wob=.03, n=9), 2), fill="white", fmed="collage")
        cv.dot(x + d * 73 * s, y - 14 * s, 7 * s, "black")
    # jellyfish
    cv.shape(cut(cv, [(1170 + 80 * math.cos(math.pi + a / 10 * math.pi), 210 + 80 * math.sin(math.pi + a / 10 * math.pi)) for a in range(11)], 3), fill="pink", fmed="collage")
    for k in range(5):
        cv.line([(1120 + k * 25, 210), (1110 + k * 25, 280), (1130 + k * 25, 340)], "pink", w=8, med="felt", wob=3)
    # weed and coral
    for k, x in enumerate((180, 330, 1050, 1250)):
        for j in range(4):
            cv.shape(cut(cv, [(x + j * 16, H - 130), (x + j * 16 + 22 + (j % 2) * 10, H - 330 - j * 20), (x + j * 16 + 40, H - 130)], 3), fill=cv.rng.choice(["green", "lime", "forest"]), fmed="collage")
    for k, (x, c_) in enumerate([(560, "coral"), (840, "red"), (1330, "orange")]):
        cv.shape(cut(cv, [(x - 60, H - 130), (x - 50, H - 260), (x - 20, H - 200), (x, H - 330), (x + 20, H - 210), (x + 55, H - 270), (x + 60, H - 130)], 4), fill=c_, fmed="collage")
    for (x, y, r_) in [(350, 210, 22), (380, 150, 14), (1060, 560, 18), (610, 660, 12)]:
        cv.shape(cut(cv, ell(cv, x, y, r_, wob=.03, n=9), 2), fill="white", fmed="collage")
    cv.text("UNDER THE SEA", 250, 70, 56, "white", med="felt", w=8)
    cv.text("KAI Y6", 1180, H - 52, 30, "white", med="pencil", w=5)


def windmill(cv):
    W, H = cv.W, cv.H
    sky_bands(cv, 0, 780, ["navy", "purple", "rose", "coral", "orange", "gold", "yellow"], med="paint", w=18)
    sun6(cv, 450, 660, 90, c="yellow", halo=False)
    hill(cv, 700, 70, "forest", med="paint", w=18, n=3)
    cv.scribble([(0, 780), (W, 780), (W, H), (0, H)], "gold", w=18, med="paint", over=0, angle=0)
    for k in range(14):
        cv.line([(k * 110 - 30, H), (k * 110 + 220, 800)], dark("gold", .25), w=10, med="paint", wob=1)
    cv.shape(sm(cv, [(780, 800), (830, 700), (1000, 640), (1170, 700), (1230, 800)]), fill=dark("olive", .2), edge="black", w=14, ew=6, fmed="paint")
    # mill
    cv.shape(poly(cv, [(900, 780), (1100, 780), (1060, 420), (940, 420)], wob=2), fill="cream", edge="black", w=14, ew=7, fmed="paint")
    cv.shape(poly(cv, [(920, 420), (1080, 420), (1000, 310)], wob=1), fill="brown", edge="black", w=12, ew=6, fmed="paint")
    cv.shape(sm(cv, [(960, 780), (960, 700), (1000, 660), (1040, 700), (1040, 780)]), fill="brown", edge="black", w=10, ew=5, fmed="paint")
    cv.shape(ell(cv, 1000, 530, 26), fill="sky", edge="black", w=8, ew=5, fmed="paint")
    for k in range(4):
        a = k * math.pi / 2 + .35
        ex, ey = 1000 + math.cos(a) * 330, 440 + math.sin(a) * 330
        cv.line([(1000, 440), (ex, ey)], "brown", w=14, med="paint", wob=1)
        px, py = -math.sin(a), math.cos(a)
        sail = [(1000 + math.cos(a) * 60, 440 + math.sin(a) * 60), (ex, ey), (ex + px * 90, ey + py * 90), (1000 + math.cos(a) * 60 + px * 90, 440 + math.sin(a) * 60 + py * 90)]
        cv.shape(poly(cv, sail, wob=2), fill="white", edge="brown", w=12, ew=6, fmed="paint")
    cv.dot(1000, 440, 22, "brown", med="felt")
    for k in range(6):
        bird6(cv, 150 + k * 60, 260 + (k % 3) * 40, .9)
    cv.text("ALFIE Y6", 60, H - 50, 30, "white", med="pencil", w=5)


def rainy_day(cv):
    W, H = cv.W, cv.H
    cv.scribble([(0, 0), (W, 0), (W, H), (0, H)], mix("grey", "sky", .4), w=22, med="wash", gap=.6, over=0, angle=80)
    # buildings
    for (x0, x1, top, c_) in [(0, 330, 200, "brown"), (330, 650, 330, "maroon"), (650, 990, 150, "olive")]:
        cv.shape(rect(cv, x0, top, x1, 950, wob=1), fill=c_, edge="black", w=18, ew=6, fmed="wash", knock=False)
        for r_ in range(int((900 - top) / 150)):
            for c2 in range(2):
                wx = x0 + 50 + c2 * 140
                cv.shape(rect(cv, wx, top + 40 + r_ * 150, wx + 90, top + 140 + r_ * 150, wob=0), fill=cv.rng.choice(["yellow", "sky", "gold"]), edge="black", w=12, ew=5, fmed="wash", knock=False)
    cv.scribble([(0, 950), (W, 950), (W, H), (0, H)], "grey", w=20, med="wash", gap=.6, over=0, angle=1)
    cv.scribble([(0, 1050), (W, 1050), (W, H), (0, H)], dark("grey", .2), w=20, med="wash", gap=.6, over=0, angle=1)
    # people with umbrellas
    for (x, c1, c2, sk, h) in [(250, "red", "navy", "peach", 330), (600, "yellow", "purple", "cocoa", 300), (820, "blue", "green", "tan", 340)]:
        yb = 1240
        top = yb - h
        cv.shape(sm(cv, [(x - 60, top + 30), (x + 60, top + 30), (x + 58, yb - 160), (x - 58, yb - 160)]), fill=c2, edge="black", w=12, ew=6, fmed="felt")
        cv.line([(x - 22, yb - 160), (x - 25, yb - 10)], "black", w=22, med="felt", wob=.5)
        cv.line([(x + 22, yb - 160), (x + 25, yb - 10)], "black", w=22, med="felt", wob=.5)
        cv.shape(ell(cv, x, top + 6, 30), fill=sk, edge="black", w=9, ew=5, fmed="felt")
        cv.line([(x + 70, top - 150), (x + 5, top + 40)], "black", w=6, med="felt")
        um = [(x - 180 + 360 * a / 10, top - 100 - 120 * math.sin(math.pi * a / 10) + 40) for a in range(11)]
        cv.shape(sm(cv, um + [(x + 150, top - 90), (x, top - 80), (x - 150, top - 90)]), fill=c1, edge="black", w=12, ew=6, fmed="felt")
        cv.shape(ell(cv, x, yb + 20, 80, 14, wob=.02), fill=light("sky", .3), w=9, over=0, fmed="wash", knock=False)
    for k in range(160):
        x, y = cv.rng.uniform(0, W), cv.rng.uniform(0, H)
        cv.line([(x, y), (x - 9, y + 38)], "white" if k % 2 else "sky", w=4, med="felt", wob=0)
    cv.text("ZARA Y6", 700, H - 50, 30, "navy", med="pencil", w=5)
