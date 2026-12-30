"""Nhân vật, đồ vật, bối cảnh dựng sẵn cho kiểu vector phẳng (toon.py).

    from props import *
    c = Toon("flat"); blob(c)
    f = who(c, "cy", 200, 560, 430, "hip", "point", face="happy", role="suit")   # người: tên trong CAST, tay trong ARM, vai trong ROLE
    laptop(c, 560, 430, 200)

Quy ước: đồ đứng trên mặt đất lấy (x, by) = giữa đáy; đồ cầm tay/treo lấy (x, y) = tâm.
`with turn(c, x, y, độ):` xoay mọi thứ vẽ bên trong; `with mirror(c, x):` lật trái phải.
"""
import random
from contextlib import contextmanager
from PIL import ImageFont
from toon import *

RED, ORANGE, YELLOW, GREEN, BLUE, NAVY, PURPLE, TEAL = ("#e8574d", "#f2994a", "#f7c948", "#4fb477", "#5b8fd6", "#3c4a86",
                                                        "#8566d6", "#4bb3b8")
PINK, GREY, DARK, WHITE, BROWN, WOOD, CREAM = "#f08fb0", "#c9cfdf", "#2f2c40", "#ffffff", "#8a5a3c", "#d99a5b", "#fdf0d9"
SKY, GRASS, LINE, GOLD, GLASS, STEEL, PALE = "#dff0fb", "#a9d9a0", "#c3cade", "#f2b632", "#cfe6f5", "#8b93ad", "#eef3fc"
F = dict(shade=0, outline=False)


@contextmanager
def turn(c, x, y, deg):
    old, c.tf = c.tf, (x, y, deg)
    yield
    c.tf = old


@contextmanager
def mirror(c, x):
    old, c.tf = c.tf, lambda p: [(2 * x - a, b) for a, b in p]
    yield
    c.tf = old


@contextmanager
def zoom(c, x, y, k):
    """Thu/phóng quanh (x, y) (nét `tube`, `line` không đổi bề dày)."""
    old, c.tf = c.tf, lambda p: [(x + (a - x) * k, y + (b - y) * k) for a, b in p]
    yield
    c.tf = old


def box_(c, x0, y0, x1, y1, color, r=6, line=None, w=2.4):
    """Chữ nhật bo góc; đồ trắng thì thêm viền nhạt để tách nền."""
    c.rrect(x0, y0, x1, y1, color, r=r, shade=0)
    if line or color == WHITE:
        q = []
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            q += ellipse_pts(cx, cy, r, r, 8, a, a + 90)
        c.stroke(q, line or LINE, w=w, closed=True)


def seg(c, x0, y0, x1, y1, color, w=6):
    c.tube([(x0, y0), (x1, y1)], w / 2, w / 2, color, **F)


# ================================================================ nền
def blob(c, color=None, **k):
    backdrop(c, color, **k)


def full(c, top, bottom=None, y=450):
    """Nền kín khung: tường/trời + sàn/đất."""
    c.poly(rect_pts(-5, -5, 805, 605), top, **F)
    if bottom:
        c.poly(rect_pts(-5, y, 805, 605), bottom, **F)


def split(c, a, b, x=400, line=WHITE):
    c.poly(rect_pts(-5, -5, x, 605), a, **F)
    c.poly(rect_pts(x, -5, 805, 605), b, **F)
    if line:
        c.poly(rect_pts(x - 4, -5, x + 4, 605), line, **F)


def cloud(c, x, y, s=1.0, color=WHITE):
    c.shape(None, color, m=union(*[c.tube_mask([(x + a * s, y + b * s), (x + a * s + 1, y + b * s)], r * s, r * s) for a, b, r in
                                   ((-44, 6, 22), (-14, -10, 30), (24, -4, 26), (50, 10, 18), (0, 10, 22))]), **F)


def sun(c, x, y, r=48, color=YELLOW, rays=True):
    c.oval(x, y, r, r, color, **F)
    for k in range(12 if rays else 0):
        a = math.radians(k * 30)
        seg(c, x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a), x + r * 1.55 * math.cos(a), y + r * 1.55 * math.sin(a), ORANGE, r * .14)


def moon(c, x, y, r=40, color="#ffe9a8"):
    m = ImageChops.subtract(c.mask(ellipse_pts(x, y, r, r), False), c.mask(ellipse_pts(x + r * .45, y - r * .2, r * .86, r * .86), False))
    c.shape(None, color, m=m, **F)


def outdoor(c, y=440, sky=SKY, grass=GRASS, hills=True, sun_=(690, 90), clouds=((150, 90, 1.0), (430, 70, .8))):
    full(c, sky, grass, y)
    if sun_:
        sun(c, *sun_, 40)
    for q in clouds:
        cloud(c, *q)
    if hills:
        c.shape([(-60, y + 30), (90, y - 50), (260, y - 10), (430, y - 60), (620, y - 14), (860, y - 60), (880, y + 60), (-60, y + 60)],
                mix(grass, "#5fae72", .35), **F)
        c.poly(rect_pts(-5, y + 14, 805, 605), grass, **F)


def city(c, by=450, color="#c5d3ec", seed=3, x0=0, x1=800, hmin=90, hmax=230, win=None):
    """Dãy nhà cao tầng phía xa."""
    r, x = random.Random(seed), x0
    while x < x1:
        w, h = r.randint(56, 92), r.randint(hmin, hmax)
        w = min(w, x1 - x)
        col = mix(color, WHITE, r.random() * .25)
        c.poly(rect_pts(x, by - h, x + w + 1, by), col, **F)
        for j in range(int(h // 30) - 1):
            for i in range(max(1, int(w // 24))):
                c.poly(rect_pts(x + 10 + i * 22, by - h + 14 + j * 30, x + 20 + i * 22, by - h + 28 + j * 30), win or mix(col, WHITE, .5), **F)
        x += w


def night(c, y=470, sky="#2b3263", ground_="#3c4a86", n=26, moon_=(660, 100)):
    full(c, sky, ground_, y)
    r = random.Random(5)
    for _ in range(n):
        c.oval(r.randint(20, 780), r.randint(16, y - 120), *(r.choice((1.8, 2.6, 3.4)),) * 2, "#fff4cf", **F)
    if moon_:
        moon(c, *moon_, 46)


def room(c, wall="#fbeedd", floor="#e3bd92", y=470, skirt=None):
    """Phòng kín khung: tường, chân tường, sàn."""
    full(c, wall, floor, y)
    c.poly(rect_pts(-5, y - 14, 805, y), skirt or tint(wall, .08), **F)


def stage(c, floor=500, back="#4a3f6b", curtain=RED, spot=None, audience=0, seed=1):
    """Sân khấu: phông, rèm hai bên, diềm trên, đèn rọi tại x = spot, khán giả nhìn từ sau."""
    full(c, back, "#b9774a", floor)
    if spot is not None:
        c.poly([(spot - 34, -5), (spot + 34, -5), (spot + 150, floor + 34), (spot - 150, floor + 34)], mix(back, "#fff1c4", .32), **F)
        c.oval(spot, floor + 34, 150, 24, mix("#b9774a", "#fff1c4", .5), **F)
    for s in (0, 1):
        for i in range(3):
            x = i * 34 if s == 0 else 800 - i * 34
            d = 1 if s == 0 else -1
            c.shape([(x - 4 * d, -10), (x + 50 * d, -10), (x + 44 * d, 260), (x + 20 * d, floor + 10), (x - 10 * d, floor + 10)], tint(curtain, .2 - i * .1), **F)
    for i in range(9):
        c.oval(45 + i * 89, 26, 50, 42, tint(curtain, .08 * (i % 2)), **F)
    c.poly(rect_pts(-5, -5, 805, 26), curtain, **F)
    if audience:
        crowd(c, 606, audience, 96, seed)


def crowd(c, y, n=9, h=100, seed=1, x0=30, x1=770, colors=(BLUE, ORANGE, GREEN, PURPLE, RED, TEAL, YELLOW), up=()):
    """Khán giả nhìn từ sau lưng: đầu + vai. up = chỉ số người giơ tay."""
    r = random.Random(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n + r.randint(-6, 6)
        k, hc = h / 100, HAIR[("brown", "black", "blond", "black", "red", "grey")[r.randint(0, 5)]]
        yy = y + r.randint(-8, 8) * k
        col = colors[(i + seed) % len(colors)]
        sk = SKIN[r.randint(0, 3)]
        if i in up:
            c.tube([(x + 30 * k, yy - 20 * k), (x + 38 * k, yy - 100 * k)], 11 * k, 9 * k, col, **F)
            c.oval(x + 38 * k, yy - 112 * k, 11 * k, 13 * k, sk, **F)
        c.shape([(x - 46 * k, yy + 20 * k), (x - 42 * k, yy - 22 * k), (x - 16 * k, yy - 38 * k), (x + 16 * k, yy - 38 * k), (x + 42 * k, yy - 22 * k),
                 (x + 46 * k, yy + 20 * k)], col, **F)
        c.tube([(x, yy - 52 * k), (x, yy - 34 * k)], 10 * k, 11 * k, tint(sk, .12), **F)
        c.oval(x, yy - 70 * k, 23 * k, 27 * k, hc, **F)


def mountain(c, x, by, w, h, color="#8fa3c9", snow=True):
    c.poly([(x - w / 2, by), (x, by - h), (x + w / 2, by)], color, **F)
    c.poly([(x, by - h), (x + w / 2, by), (x + w * .12, by), (x + w * .04, by - h * .5)], tint(color, .12), **F)
    if snow:
        c.poly([(x, by - h), (x + w * .13, by - h * .74), (x + w * .06, by - h * .78), (x, by - h * .68), (x - w * .06, by - h * .78), (x - w * .13, by - h * .74)], WHITE, **F)


def road(c, y0=470, y1=605, color="#7d84a0", dash=True):
    c.poly(rect_pts(-5, y0, 805, y1), color, **F)
    c.poly(rect_pts(-5, y0, 805, y0 + 8), tint(color, -.2) if False else mix(color, WHITE, .35), **F)
    for i in range(7 if dash else 0):
        c.poly(rect_pts(20 + i * 120, (y0 + y1) / 2 - 3, 84 + i * 120, (y0 + y1) / 2 + 5), WHITE, **F)


def rain(c, x0, x1, y0, y1, n=22, color="#6d9fd8", seed=2, L=20, w=4, slant=-6):
    r = random.Random(seed)
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        seg(c, x, y, x + slant, y + L, color, w)


def sparkle(c, x, y, r=16, color=YELLOW):
    c.poly([(x + (r if i % 2 == 0 else r * .26) * math.cos(i * math.pi / 4), y + (r if i % 2 == 0 else r * .26) * math.sin(i * math.pi / 4)) for i in range(8)],
           color, **F)


def sparkles(c, pts, color=YELLOW, r=15):
    for i, (x, y) in enumerate(pts):
        sparkle(c, x, y, r * (1, .65, .85)[i % 3], color)


def confetti(c, x0=40, x1=760, y0=20, y1=260, n=40, seed=4):
    r = random.Random(seed)
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        c.rrect(x - 6, y - 3.4, x + 6, y + 3.4, r.choice((RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, PINK)), r=2, angle=r.randint(0, 180), **F)


# ================================================================ người
CAST = {
    "an": dict(hair="brown", style="short", skin=SKIN[0], top=BLUE),
    "bo": dict(hair="black", style="curly", skin=SKIN[2], top=ORANGE, bottom="#59607e"),
    "cy": dict(hair="black", style="bob", skin=SKIN[1], top=PURPLE),
    "di": dict(hair="blond", style="long", skin=SKIN[0], top=TEAL, bottom="#59607e"),
    "eva": dict(hair="red", style="bun", skin=SKIN[0], top=GREEN),
    "fay": dict(hair="black", style="bun", skin=SKIN[3], top=YELLOW),
    "gus": dict(hair="grey", style="bald", skin=SKIN[0], top="#a8805f", bottom="#59607e", glasses=True),
    "hal": dict(hair="black", style="side", skin=SKIN[1], top="#dfe8f6", jacket=NAVY, tie=RED, bottom=NAVY),
    "ivy": dict(hair="brown", style="long", skin=SKIN[1], top="#fdf3e6", jacket=RED, bottom=DARK),
    "jo": dict(hair="black", style="short", skin=SKIN[3], top=GREEN, bottom="#59607e"),
    "kim": dict(hair="black", style="long", skin=SKIN[1], top=RED),
    "leo": dict(hair="blond", style="side", skin=SKIN[0], top=TEAL),
    "max": dict(hair="red", style="short", skin=SKIN[0], top="#6f86c9", beard=True, bottom="#59607e"),
    "nan": dict(hair="grey", style="bun", skin=SKIN[0], top="#b98bd0", skirt="#6b5a99", glasses=True),
    "pop": dict(hair="grey", style="short", skin=SKIN[1], top="#6fa384", beard=True, bottom="#6b5a4c"),
    "boy": dict(hair="brown", style="short", skin=SKIN[0], top=RED, headk=1.4),
    "girl": dict(hair="black", style="bob", skin=SKIN[2], top=YELLOW, skirt=PINK, headk=1.4),
    "kid": dict(hair="black", style="curly", skin=SKIN[3], top=TEAL, headk=1.4),
}
ARM = {
    "down": (4, 27, "fist"), "hip": (1, 21, "fist", 150), "up": (6, -28, "fist"), "upopen": (8, -27, "open"), "cheer": (13, -25, "fist"),
    "wave": (17, -17, "open", -75), "point": (27, -4, "point"), "pointup": (20, -20, "point"), "pointdn": (21, 16, "point"),
    "finger": (9, -14, "point", -90), "give": (25, 4, "open"), "take": (25, 4, "grip"), "hold": (17, 12, "grip"), "low": (12, 23, "grip"),
    "chest": (-7, 10, "open", 200), "chin": (-6, -3, "fist", -80), "cheek": (1, -10, "open", -88), "head": (2, -19, "open", -140),
    "shrug": (17, 3, "open", -25), "cross": (-9, 12, "fist", 190), "pray": (-8, 5, "open", -90), "phone": (0, -11, "grip", -90),
    "read": (-2, 13, "grip"), "tray": (17, -3, "open", 0), "thumb": (18, 0, "thumb", 0), "clap": (-7, 3, "open", -70), "ear": (3, -12, "open", -95),
    "front": (-3, 21, "fist"), "type": (0, 21, "fist", 160),
}


def pose(q, left=False):
    """Tư thế tay theo tên. ARM ghi góc bàn tay cho tay phải ảnh; tay trái phải lật góc lại, không thì cổ tay bị bẻ ngược."""
    if not isinstance(q, str):
        return q
    a = ARM[q]
    return (*a[:3], 180 - a[3]) if left and len(a) > 3 and q != "clap" else a


ROLE = {
    "suit": dict(top="#dfe8f6", jacket=NAVY, tie=RED, bottom=NAVY),
    "lady": dict(top="#fdf3e6", jacket=PURPLE, skirt=NAVY),
    "chef": dict(top="#dfe8f6", bottom=DARK, hat="chef", apron="#ffffff"),
    "worker": dict(vest=ORANGE, hat="hard", bottom=NAVY),
    "doctor": dict(coat="#dde6f3", top=TEAL, steth=True),
    "waiter": dict(top="#dfe8f6", vest=DARK, bow=RED, bottom=DARK),
    "guard": dict(top=NAVY, bottom=DARK, hat="guard", badge_=GOLD),
    "clerk": dict(apron=GREEN),
    "grad": dict(coat=DARK, top=RED, bottom=DARK, hat="grad"),
    "farmer": dict(top=RED, overall="#5b7fc0", bottom="#5b7fc0", hat="straw"),
    "mechanic": dict(top="#59607e", overall=TEAL, bottom=TEAL, hat="cap"),
    "cleaner": dict(top=TEAL, apron="#eef3fc", hat="cap"),
    "artist": dict(apron="#eadcc6", hat="beret"),
    "referee": dict(top=DARK, bottom=DARK),
}


def who(c, name, x, y, h, L="down", R="down", face="smile", look=None, role=None, hat_=None, lanyard=None, **k):
    """Người theo tên. L/R = tay trái/phải ảnh: tên trong ARM hoặc (dx, dy, kiểu[, độ])."""
    a = dict(CAST[name])
    if role:
        a.update(ROLE[role])
    a.update(k)
    apron, over, steth, bow, h2 = (a.pop(q, None) for q in ("apron", "overall", "steth", "bow", "hat"))
    user = a.pop("after_torso", None)

    def extra(f):
        u, X, sy, hy = f["u"], f["x"], f["sy"], f["hy"]
        q = lambda s, t, base=sy: (X + s * u, base + t * u)
        if apron:
            for s in (-1, 1):
                c.line([q(s * 5, 9), q(s * 3.4, -1)], tint(apron, .16), w=1.1 * u, smooth=False)
            c.shape([q(-5.4, 8), q(5.4, 8), q(6.4, 17), q(9.6, 20), q(10.4, 11, hy), q(8, 15, hy), q(-8, 15, hy), q(-10.4, 11, hy), q(-9.6, 20), q(-6.4, 17)],
                    apron if apron != WHITE else "#f3f6fc", **F)
            c.stroke([q(-5, 3, hy), q(-5, 8.5, hy), q(5, 8.5, hy), q(5, 3, hy)], tint(apron, .18), w=.7 * u)
            c.stroke([q(-9.3, 21), q(9.3, 21)], tint(apron, .18), w=.9 * u)
        if over:
            for s in (-1, 1):
                c.poly([q(s * 7.4, -.4), q(s * 5, -1), q(s * 3.4, 11), q(s * 6, 11)], over, **F)
                c.oval(*q(s * 4.8, 11), .9 * u, .9 * u, GOLD, **F)
            c.shape([q(-6.6, 9.6), q(6.6, 9.6), q(9.4, 20), q(9, 3, hy), q(-9, 3, hy), q(-9.4, 20)], over, **F)
            c.stroke([q(-3.4, 13), q(-3.4, 18), q(3.4, 18), q(3.4, 13), q(-3.4, 13)], tint(over, .2), w=.6 * u)
        if a.get("vest") and a["vest"] in (ORANGE, YELLOW):  # sọc phản quang
            for t in (13.5, 20):
                c.poly([q(-9.6, t), q(-1.4, t), q(-1.4, t + 2.4), q(-9.4, t + 2.4)], "#fdf6c8", **F)
                c.poly([q(9.6, t), q(1.4, t), q(1.4, t + 2.4), q(9.4, t + 2.4)], "#fdf6c8", **F)
        if steth:
            c.stroke([q(-3.6, 0), q(-4.6, 9), q(0, 14), q(4.6, 9), q(3.6, 0)], NAVY, w=1.1 * u, smooth=True)
            c.oval(*q(1.2, 15), 1.8 * u, 1.8 * u, GREY, **F)
        if bow:
            for s in (-1, 1):
                c.poly([q(0, 1.8), q(s * 3.4, 0), q(s * 3.4, 3.6)], bow, **F)
        if lanyard:
            c.stroke([q(-3.6, -.4), q(0, 12), q(3.6, -.4)], lanyard, w=.9 * u)
            box_(c, *q(-2.8, 12), *q(2.8, 18.4), WHITE, r=2, w=1.4)
            c.oval(*q(0, 14), .9 * u, .9 * u, GREY, **F)
            c.line([q(-1.6, 16.6), q(1.6, 16.6)], GREY, w=.6 * u, smooth=False)
        if user:
            user(f)
    f = figure(c, x, y, h, face=face, look=(.7 if x < 400 else -.7) if look is None else look,
               arms=(pose(L, True), pose(R)), after_torso=extra, **a)
    if hat_ or h2:
        hat(c, f, hat_ or h2)
    return f


def regrip(c, f, *ids):
    """Vẽ lại bàn tay (0 = trái ảnh, 1 = phải ảnh) đè lên vật vừa vẽ, để ngón tay ôm lấy cán."""
    for i in ids or (0, 1):
        hand(c, *f["grip"][i])


def carry(c, name, x, y, h, w, draw, face="smile", low=26, **kw):
    """Người bưng đồ trước bụng: draw(X, Y) vẽ món đồ rộng w quanh tâm (X, Y), hai bàn tay ôm hai bên."""
    u = h / 100
    q = (w / 2 / u - 6.4, low - 4.4, "grip")
    return who(c, name, x, y, h, (*q, 20), (*q, 160), face, after_torso=lambda f: draw(f["x"], f["sy"] + low * u), **kw)


def behind(c, name, x, ty, h, *a, **k):
    """Người ngồi/đứng sau bàn có mặt bàn tại y = ty (vẽ người trước, bàn sau)."""
    return who(c, name, x, ty + .45 * h, h, *a, legs="none", **k)


def hat(c, f, kind, color=None):
    (hx, hy), u = f["head"], f["hu"]
    q = lambda a, b: (hx + a * u, hy + b * u)
    d = 1 if f["look"] >= 0 else -1
    if kind == "hard":
        col = color or YELLOW
        c.poly(ellipse_pts(*q(0, -4), 8.3 * u, 8.4 * u, 30, 180, 360), col, **F)
        c.rrect(*q(-1.7, -13), *q(1.7, -5), mix(col, WHITE, .4), r=1.6 * u, **F)
        c.rrect(*q(-9.6, -5.4), *q(9.6, -3), tint(col, .14), r=1.2 * u, **F)
    elif kind == "chef":
        c.shape(None, "#eef2fa", m=union(*[c.tube_mask([q(a, b), q(a + .1, b)], r * u, r * u) for a, b, r in ((-4.8, -14, 4.4), (0, -16.4, 5.2), (4.8, -14, 4.4))]), **F)
        c.rrect(*q(-6.2, -13.4), *q(6.2, -5.6), "#dbe3f2", r=1.2 * u, **F)
    elif kind == "grad":
        c.poly([q(-6.6, -9), q(6.6, -9), q(6.8, -4.4), q(-6.8, -4.4)], tint(DARK, .1), **F)
        c.poly([q(-12, -9.6), q(0, -13.6), q(12, -9.6), q(0, -5.8)], color or "#3f3b57", **F)
        c.line([q(0, -9.7), q(9.4, -8), q(9.4, -2)], GOLD, w=.8 * u, smooth=False)
        c.tube([q(9.4, -2), q(9.4, .4)], .8 * u, 1.1 * u, GOLD, **F)
    elif kind == "cap":
        col = color or BLUE
        c.poly(ellipse_pts(*q(0, -4), 7.9 * u, 7.6 * u, 30, 180, 360), col, **F)
        c.shape([q(d * 1, -4.8), q(d * 12.4, -4.2), q(d * 12, -2.6), q(d * 1, -3)], tint(col, .18), **F)
        c.oval(*q(0, -11.6), 1 * u, .7 * u, tint(col, .18), **F)
    elif kind == "beret":
        c.oval(*q(-d * 1.2, -8.6), 9.2 * u, 4.2 * u, color or RED, angle=-d * 10, **F)
        c.tube([q(-d * .6, -12), q(d * .2, -14.2)], .7 * u, .5 * u, color or RED, **F)
    elif kind == "party":
        c.poly([q(-4.8, -7.4), q(4.8, -7.4), q(.4, -19)], color or PURPLE, **F)
        for a, b in ((-2, -9), (1.8, -10), (0, -13)):
            c.oval(*q(a, b), .9 * u, .9 * u, YELLOW, **F)
        c.oval(*q(.4, -19), 1.7 * u, 1.7 * u, PINK, **F)
    elif kind == "crown":
        c.poly([q(-6.4, -6), q(-7, -14), q(-3.4, -10.4), q(0, -15.6), q(3.4, -10.4), q(7, -14), q(6.4, -6)], GOLD, **F)
        for a in (-3.4, 0, 3.4):
            c.oval(*q(a, -8), .9 * u, .9 * u, RED, **F)
    elif kind == "headset":
        c.stroke(ellipse_pts(*q(0, -1.4), 8.6 * u, 10 * u, 30, 190, 350), color or DARK, w=1.3 * u)
        c.rrect(*q(-d * 7.8 - 1.7, -2.6), *q(-d * 7.8 + 1.7, 3.6), color or DARK, r=1.4 * u, **F)
        c.stroke([q(-d * 7.8, 3), q(-d * 5, 7), q(d * .6, 7.4)], color or DARK, w=.8 * u, smooth=True)
        c.oval(*q(d * .8, 7.3), 1.2 * u, .9 * u, color or DARK, **F)
    elif kind == "straw":
        c.oval(*q(0, -5), 14 * u, 2.9 * u, "#e3bf6a", **F)
        c.shape([q(-6.8, -5), q(-6, -12), q(0, -13.4), q(6, -12), q(6.8, -5)], "#efd083", **F)
        c.poly([q(-6.9, -7.6), q(6.9, -7.6), q(7, -5.2), q(-7, -5.2)], RED, **F)
    elif kind == "guard":
        col = color or NAVY
        c.shape([q(-7.4, -5), q(-9.4, -10), q(0, -13.6), q(9.4, -10), q(7.4, -5)], col, **F)
        c.poly([q(-7.4, -7.2), q(7.4, -7.2), q(7.2, -4.6), q(-7.2, -4.6)], tint(col, .3), **F)
        c.shape([q(d * -3, -4.8), q(d * 9.6, -4.6), q(d * 8.6, -2.8), q(d * -2, -3.4)], DARK, **F)
        c.oval(*q(d * 1.5, -9.4), 1.4 * u, 1.6 * u, GOLD, **F)
    elif kind == "helmet":
        c.poly(ellipse_pts(*q(0, -3.4), 8.6 * u, 9 * u, 30, 176, 364), color or RED, **F)
        for a in (-3.6, 0, 3.6):
            c.tube([q(a, -10.4 + abs(a) * .3), q(a * 1.2, -6)], .6 * u, .6 * u, tint(color or RED, .3), **F)
    elif kind == "band":
        c.poly([q(-7.3, -5.6), q(7.3, -5.6), q(7.1, -3), q(-7.1, -3)], color or RED, **F)
    elif kind == "tophat":
        c.poly([q(-5.8, -7), q(-6.2, -18), q(6.2, -18), q(5.8, -7)], DARK, **F)
        c.poly([q(-5.9, -9.6), q(5.9, -9.6), q(5.8, -7), q(-5.8, -7)], RED, **F)
        c.rrect(*q(-9.6, -7.6), *q(9.6, -5.8), DARK, r=.9 * u, **F)


def bust(c, name, x, y, r, face="smile", bg="#d3e2f8", look=.5, hat_=None, **k):
    """Ảnh chân dung trong vòng tròn."""
    a = dict(CAST[name], **k)
    disk = c.mask(ellipse_pts(x, y, r, r), False)
    c.shape(None, bg, m=disk, **F)
    u = r / 13.5
    if a["style"] in ("long", "bob"):
        c.shape(None, tint(HAIR[a["hair"]], .12), m=ImageChops.multiply(disk, c.mask([(x - 8 * u, y - 10 * u), (x + 8 * u, y - 10 * u), (x + 9 * u, y + 10 * u), (x - 9 * u, y + 10 * u)])), **F)
    c.shape(None, a.get("jacket") or a["top"], m=ImageChops.multiply(disk, c.mask(ellipse_pts(x, y + 15 * u, 12 * u, 9.5 * u), False)), **F)
    c.tube([(x, y + 2 * u), (x, y + 7 * u)], 2.8 * u, 3.2 * u, tint(a["skin"], .13), **F)
    head(c, x, y - 2.6 * u, u * .92, a["skin"], a["hair"], a["style"], face, look, a.get("beard", False), a.get("glasses", False))
    f = {"head": (x, y - 2.6 * u), "hu": u * .92, "u": u, "look": look}
    if hat_:
        hat(c, f, hat_)
    return f


def lying(c, name, x, y, L, face="sleep", blanket=None, **k):
    """Người nằm ngửa, đầu ở (x, y) bên trái, chăn dài L về bên phải (đặt lên giường/võng tự vẽ)."""
    a = dict(CAST[name], **k)
    u = L / 62
    if a["style"] in ("long", "bob"):
        c.oval(x - 3 * u, y + 2 * u, 11 * u, 9 * u, tint(HAIR[a["hair"]], .12), **F)
    c.shape([(x + 6 * u, y - 5 * u), (x + 20 * u, y - 10 * u), (x + 40 * u, y - 9 * u), (x + 62 * u, y - 8 * u), (x + 64 * u, y + 10 * u), (x + 6 * u, y + 10 * u)], blanket or a["top"], **F)
    with turn(c, x, y, -78):
        head(c, x, y, u * 1.05, a["skin"], a["hair"], a["style"] if a["style"] != "long" else "bob", face, .3, a.get("beard", False), a.get("glasses", False))


# ================================================================ ký hiệu
def star(c, x, y, r=22, color=GOLD, deg=-90):
    c.poly([(x + (r if i % 2 == 0 else r * .46) * math.cos(math.radians(deg + i * 36)), y + (r if i % 2 == 0 else r * .46) * math.sin(math.radians(deg + i * 36)))
            for i in range(10)], color, **F)


def stars(c, x, y, n=5, r=22, gap=None, filled=None, color=GOLD):
    gap = gap or r * 2.3
    for i in range(n):
        star(c, x + (i - (n - 1) / 2) * gap, y, r, color if filled is None or i < filled else "#d5dbe9")


def heart(c, x, y, s=24, color=RED, deg=0):
    c.shape(rot([(x + a * s, y + b * s) for a, b in ((0, 1), (-.55, .45), (-1, -.1), (-.92, -.66), (-.5, -.88), (-.12, -.66), (0, -.42), (.12, -.66), (.5, -.88), (.92, -.66), (1, -.1), (.55, .45))],
                x, y, deg), color, **F)


def qm(c, x, y, size=80, color=RED, deg=0, s="?"):
    c.text((x, y), s, size, color=color, angle=deg)


def bulb(c, x, y, r=40, on=True):
    col = YELLOW if on else "#d5dbe9"
    for k in range(9 if on else 0):
        a = math.radians(-200 + k * 27.5)
        seg(c, x + r * 1.32 * math.cos(a), y + r * 1.32 * math.sin(a), x + r * 1.66 * math.cos(a), y + r * 1.66 * math.sin(a), ORANGE, r * .13)
    c.oval(x, y, r, r, col, **F)
    c.poly([(x - r * .74, y + r * .6), (x + r * .74, y + r * .6), (x + r * .42, y + r * 1.2), (x - r * .42, y + r * 1.2)], col, **F)
    c.stroke([(x - r * .2, y + r * 1.15), (x - r * .32, y + r * .2), (x, y + r * .5), (x + r * .32, y + r * .2), (x + r * .2, y + r * 1.15)], ORANGE if on else STEEL, w=r * .09)
    for i in range(3):
        c.rrect(x - r * .42, y + r * (1.2 + i * .19), x + r * .42, y + r * (1.35 + i * .19), STEEL, r=r * .07, **F)


def cog(c, x, y, r, color=STEEL, n=8, a0=0):
    m = [c.mask(ellipse_pts(x, y, r * .78, r * .78), False)]
    for i in range(n):
        m.append(c.mask(rot([(x - r * .2, y - r * .7), (x - r * .14, y - r), (x + r * .14, y - r), (x + r * .2, y - r * .7)], x, y, a0 + i * 360 / n), False))
    c.shape(None, color, m=ImageChops.subtract(union(*m), c.mask(ellipse_pts(x, y, r * .32, r * .32), False)), **F)


def target(c, x, y, r, arrow=True, colors=(RED, WHITE)):
    for i, k in enumerate((1, .76, .52, .28)):
        c.oval(x, y, r * k, r * k, colors[i % 2], **F)
    c.oval(x, y, r * .1, r * .1, WHITE, **F)
    if arrow:
        dart(c, x, y, r * .95, -40)


def dart(c, x, y, L, deg, color=NAVY):
    """Mũi tên cắm vào (x, y), đuôi về hướng deg."""
    P = lambda f, s: rot([(x + f * L, y + s * L)], x, y, deg)[0]
    seg(c, *P(0, 0), *P(.86, 0), color, max(5, L * .05))
    for s in (-1, 1):
        c.poly([P(.7, 0), P(.82, s * .11), P(1.04, s * .11), P(.9, 0)], ORANGE, **F)


def trophy(c, x, by, h, color=GOLD):
    u = h / 100
    P = lambda a, b: (x + a * u, by - b * u)
    for s in (-1, 1):
        c.stroke(ellipse_pts(x + s * 28 * u, by - 78 * u, 12 * u, 14 * u), color, w=6 * u, closed=True)
    c.poly([P(-29, 100), P(29, 100)] + ellipse_pts(x, by - 82 * u, 29 * u, 38 * u, 30, 0, 180), color, **F)
    c.poly([P(-5, 48), P(5, 48), P(9, 22), P(-9, 22)], tint(color, .12), **F)
    c.rrect(*P(-18, 26), *P(18, 14), color, r=3 * u, **F)
    c.rrect(*P(-25, 15), *P(25, 0), BROWN, r=3 * u, **F)
    star(c, x, by - 76 * u, 14 * u, mix(color, WHITE, .65))


def medal(c, x, y, r, color=GOLD, text="1"):
    for s in (-1, 1):
        c.poly([(x + s * r * 1.1, y - r * 2.5), (x + s * r * .3, y - r * 2.5), (x - s * r * .25, y - r * .7), (x + s * r * .5, y - r * .7)], RED if s < 0 else BLUE, **F)
    c.oval(x, y, r, r, color, **F)
    c.oval(x, y, r * .76, r * .76, mix(color, WHITE, .35), **F)
    if text:
        c.text((x, y), text, r, color=tint(color, .45))
    else:
        star(c, x, y, r * .5, color)


def shield(c, x, y, s, color=BLUE, mark="tick"):
    pts = [(0, -1.1), (.45, -.92), (.92, -.86), (.88, .05), (.52, .74), (0, 1.12)]
    full_ = [(x + a * s, y + b * s) for a, b in pts] + [(x - a * s, y + b * s) for a, b in pts[-2:0:-1]]
    c.poly(full_, color, **F)
    c.poly([(x + a * s * .8, y + b * s * .8) for a, b in pts] + [(x - a * s * .8, y + b * s * .8) for a, b in pts[-2:0:-1]], mix(color, WHITE, .22), **F)
    if mark == "tick":
        tick(c, x, y, s * .95, WHITE)
    elif mark == "lock":
        lock(c, x, y + s * .08, s * .42, WHITE, hole=color)


def lock(c, x, y, s, color=GOLD, open_=False, hole=DARK):
    w = s * .26
    with turn(c, x + s * .62, y - s * .3, 28 if open_ else 0):
        c.stroke([(x - s * .6, y - s * .1), (x - s * .6, y - s * .75)] + ellipse_pts(x, y - s * .75, s * .6, s * .62, 16, 180, 360) + [(x + s * .6, y - s * .1)], STEEL if color != WHITE else WHITE, w=w)
    c.rrect(x - s, y - s * .3, x + s, y + s * 1.1, color, r=s * .2, **F)
    c.oval(x, y + s * .3, s * .19, s * .19, hole, **F)
    c.poly([(x - s * .09, y + s * .36), (x + s * .09, y + s * .36), (x + s * .13, y + s * .74), (x - s * .13, y + s * .74)], hole, **F)


def key(c, x, y, L, deg=0, color=GOLD):
    """Chìa khoá: tay cầm tròn ở (x, y), răng về hướng deg."""
    with turn(c, x, y, deg):
        c.stroke(ellipse_pts(x, y, L * .15, L * .15), color, w=L * .09, closed=True)
        c.rrect(x + L * .17, y - L * .045, x + L, y + L * .045, color, r=2, **F)
        for a, b in ((.72, .16), (.88, .2)):
            c.rrect(x + L * a, y, x + L * (a + .08), y + L * b, color, r=2, **F)


def mag(c, x, y, r, deg=45, glass=.35, color=NAVY):
    a = math.radians(deg)
    c.tube([(x + r * 1.1 * math.cos(a), y + r * 1.1 * math.sin(a)), (x + r * 2.1 * math.cos(a), y + r * 2.1 * math.sin(a))], r * .13, r * .17, ORANGE, **F)
    c.shape(None, "#a9d8f5", m=c._scale(c.mask(ellipse_pts(x, y, r, r), False), glass), **F)
    c.stroke(ellipse_pts(x, y, r, r, 60), color, w=r * .17, closed=True)
    c.stroke(ellipse_pts(x, y, r * .72, r * .72, 12, 200, 250), WHITE, w=r * .09)


def puzzle(c, x, y, s, color, tabs=(0, 0, 0, 0)):
    """Mảnh ghép vuông cạnh s, tâm (x, y); tabs = (trên, phải, dưới, trái): 1 lồi, -1 lõm, 0 phẳng."""
    m = c.mask(rect_pts(x - s / 2, y - s / 2, x + s / 2, y + s / 2), False)
    for t, (dx, dy) in zip(tabs, ((0, -1), (1, 0), (0, 1), (-1, 0))):
        if t:
            k = .5 + .1 * t
            e = c.mask(ellipse_pts(x + dx * s * k, y + dy * s * k, s * .16, s * .16), False)
            m = ImageChops.lighter(m, e) if t > 0 else ImageChops.subtract(m, c.mask(ellipse_pts(x + dx * s * .4, y + dy * s * .4, s * .165, s * .165), False))
    c.shape(None, color, m=m, **F)


def balance(c, x, by, h, tilt=0, w=None, color=NAVY, pan=YELLOW):
    """Cân đĩa; tilt > 0: bên phải nặng hơn. Trả về tâm mặt 2 đĩa."""
    w = w or h * .55
    top = by - h
    c.poly([(x - h * .17, by), (x + h * .17, by), (x + h * .09, by - h * .07), (x - h * .09, by - h * .07)], color, **F)
    seg(c, x, by - h * .05, x, top, color, h * .045)
    a = math.radians(tilt)
    out = []
    ends = [(x + s * w * math.cos(a), top + s * w * math.sin(a)) for s in (-1, 1)]
    seg(c, *ends[0], *ends[1], color, h * .035)
    c.oval(x, top, h * .045, h * .045, pan, **F)
    for ex, ey in ends:
        py = ey + h * .42
        for d in (-1, 1):
            c.line([(ex, ey), (ex + d * h * .2, py)], STEEL, w=2.6, smooth=False)
        c.poly(ellipse_pts(ex, py, h * .24, h * .1, 30, 0, 180), pan, **F)
        out.append((ex, py))
    return out


def bell(c, x, y, s, color=GOLD):
    c.oval(x, y + s * .78, s * .2, s * .2, tint(color, .25), **F)
    c.shape([(x - s * .95, y + s * .62), (x - s * .66, y + s * .3), (x - s * .6, y - s * .4), (x, y - s * .95), (x + s * .6, y - s * .4), (x + s * .66, y + s * .3), (x + s * .95, y + s * .62)], color, **F)
    c.rrect(x - s, y + s * .5, x + s, y + s * .7, tint(color, .12), r=s * .1, **F)
    c.oval(x, y - s * .95, s * .13, s * .13, color, **F)


def horn(c, x, y, s, deg=0, color=RED):
    """Loa cầm tay, miệng loa hướng deg."""
    with turn(c, x, y, deg):
        k = 1 if abs(deg) < 90 else -1  # grip always below
        c.rrect(x - s * .3, y + s * (.425 * k - .325), x - s * .05, y + s * (.425 * k + .325), DARK, r=s * .08, angle=12 * k, **F)
        c.poly([(x - s * .5, y - s * .24), (x + s * .8, y - s * .72), (x + s * .8, y + s * .72), (x - s * .5, y + s * .24)], color, **F)
        c.rrect(x - s * .74, y - s * .27, x - s * .42, y + s * .27, tint(color, .18), r=s * .08, **F)
        c.oval(x + s * .8, y, s * .2, s * .76, mix(color, WHITE, .55), **F)
        c.oval(x + s * .82, y, s * .08, s * .3, tint(color, .2), **F)


def pin(c, x, by, h, color=RED):
    r = h * .34
    c.poly(ellipse_pts(x, by - h + r, r, r, 30, 160, 380) + [(x, by)], color, **F)
    c.oval(x, by - h + r, r * .42, r * .42, WHITE, **F)


def wifi(c, x, y, s, color=BLUE):
    c.oval(x, y, s * .11, s * .11, color, **F)
    for r in (.36, .66, .96):
        c.stroke(ellipse_pts(x, y, s * r, s * r, 16, 225, 315), color, w=s * .13)


def battery(c, x, y, w, h, level, color=None):
    """Pin đứng, tâm (x, y), mức 0..1."""
    col = color or (GREEN if level > .5 else YELLOW if level > .25 else RED)
    c.rrect(x - w * .2, y - h / 2 - h * .07, x + w * .2, y - h / 2 + 4, NAVY, r=4, **F)
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, NAVY, r=w * .14, **F)
    c.rrect(x - w / 2 + 9, y - h / 2 + 9, x + w / 2 - 9, y + h / 2 - 9, WHITE, r=w * .08, **F)
    if level > 0:
        c.rrect(x - w / 2 + 15, y + h / 2 - 15 - (h - 30) * level, x + w / 2 - 15, y + h / 2 - 15, col, r=w * .06, **F)


def gauge(c, x, y, r, val, colors=(RED, YELLOW, GREEN)):
    """Đồng hồ đo nửa vòng, val 0..1."""
    n = len(colors)
    for i, col in enumerate(colors):
        a, b = 180 + i * 180 / n, 180 + (i + 1) * 180 / n
        c.poly(ellipse_pts(x, y, r, r, 16, a, b) + ellipse_pts(x, y, r * .66, r * .66, 16, b, a), col, **F)
    a = math.radians(180 + 180 * val)
    c.tube([(x, y), (x + r * .84 * math.cos(a), y + r * .84 * math.sin(a))], r * .07, r * .02, NAVY, **F)
    c.oval(x, y, r * .12, r * .12, NAVY, **F)


def hourglass(c, x, y, h, top=.4):
    w = h * .3
    for s in (-1, 1):
        c.poly([(x - w, y + s * h * .42), (x + w, y + s * h * .42), (x + w * .95, y + s * h * .3), (x + w * .12, y), (x - w * .12, y), (x - w * .95, y + s * h * .3)], GLASS, **F)
        c.rrect(x - w * 1.25, y + s * h * .46 - h * .05, x + w * 1.25, y + s * h * .46 + h * .05, BROWN, r=h * .03, **F)
    c.poly([(x - w * .1 - w * .7 * top, y - h * .28 * top), (x + w * .1 + w * .7 * top, y - h * .28 * top), (x + w * .06, y), (x - w * .06, y)], ORANGE, **F)
    seg(c, x, y, x, y + h * .36, ORANGE, 4)
    c.shape([(x - w * .85, y + h * .41), (x - w * .4, y + h * .28), (x, y + h * .2), (x + w * .4, y + h * .28), (x + w * .85, y + h * .41)], ORANGE, **F)


def chain(c, x0, y0, x1, y1, w=9, color=STEEL):
    n = max(2, int(math.dist((x0, y0), (x1, y1)) / (w * 3.1)))
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    for i in range(n):
        x, y = lerp((x0, y0), (x1, y1), (i + .5) / n)
        c.stroke(rot(ellipse_pts(x, y, w * 2, w if i % 2 == 0 else w * .25), x, y, a), color if i % 2 == 0 else tint(color, .2), w=w * .55, closed=True)


def bolt(c, x, y, h, color=YELLOW):
    c.poly([(x + a * h, y + b * h) for a, b in ((.1, -.5), (-.28, .08), (-.02, .08), (-.12, .5), (.3, -.12), (.04, -.12), (.22, -.5))], color, **F)


def flag(c, x, by, h, color=RED, d=1, w=None):
    seg(c, x, by, x, by - h, STEEL, max(5, h * .03))
    w = w or h * .42
    c.shape([(x, by - h), (x + d * w * .5, by - h + h * .04), (x + d * w, by - h - h * .01), (x + d * w * .96, by - h * .74), (x + d * w * .5, by - h * .7), (x, by - h * .75)], color, **F)


def okc(c, x, y, r=34, color=GREEN):
    c.oval(x, y, r, r, color, **F)
    tick(c, x - r * .04, y + r * .04, r * .95, WHITE)


def noc(c, x, y, r=34, color=RED):
    c.oval(x, y, r, r, color, **F)
    xmark(c, x, y, r * .85, WHITE)


def ban(c, x, y, r, color=RED):
    """Vòng cấm (rỗng, vẽ đè lên vật bị cấm)."""
    c.stroke(ellipse_pts(x, y, r, r, 60), color, w=r * .17, closed=True)
    a = math.radians(45)
    seg(c, x - r * math.cos(a), y - r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), color, r * .17)


def rr(x0, y0, x1, y1, r=8):
    """Điểm viền chữ nhật bo góc."""
    q = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        q += ellipse_pts(cx, cy, r, r, 10, a, a + 90)
    return q


def lines(c, x, y, text, size, color=NAVY, gap=1.2):
    s = text.split("\n")
    for i, t in enumerate(s):
        c.text((x, y + (i - (len(s) - 1) / 2) * size * gap), t, size, color=color)


def say(c, x, y, w, h, tip, text=None, color=WHITE, size=26, ink=NAVY, line=LINE):
    """Bong bóng thoại tâm (x, y), đuôi chỉ tới tip."""
    sy = 1 if tip[1] >= y else -1
    bx = max(x - w * .3, min(x + w * .3, tip[0]))
    for g, col in ((3, line), (0, color)):
        r = min(w, h) * .42
        L = math.dist((bx, y + sy * h * .3), tip) or 1
        t = lerp((bx, y + sy * h * .3), tip, 1 + g * 1.6 / L)
        c.shape(None, col, m=union(c.mask(rr(x - w / 2 - g, y - h / 2 - g, x + w / 2 + g, y + h / 2 + g, r), False),
                                   c.mask([(bx - 15 - g, y + sy * h * .3), (bx + 15 + g, y + sy * h * .3), t], False)), **F)
    if text:
        lines(c, x, y, text, size, ink)


def thought(c, x, y, w, h, tip, color=WHITE, line=LINE):
    """Bong bóng suy nghĩ hình mây, chấm nhỏ dẫn tới tip."""
    for g, col in ((3, line), (0, color)):
        m = [c.mask(ellipse_pts(x, y, w * .4 + g, h * .38 + g), False)]
        for i in range(9):
            a = 2 * math.pi * i / 9
            m.append(c.mask(ellipse_pts(x + w * .34 * math.cos(a), y + h * .3 * math.sin(a), w * .16 + g, h * .2 + g), False))
        a0 = lerp((x, y), tip, .62) if abs(tip[1] - y) > h * .5 else lerp((x, y), tip, .7)
        for t, r in ((.25, 11), (.62, 7.5)):
            q = lerp(a0, tip, t)
            m.append(c.mask(ellipse_pts(*q, r + g, r + g), False))
        c.shape(None, col, m=union(*m), **F)


def zzz(c, x, y, s=30, color=BLUE):
    for i in range(3):
        c.text((x + i * s * .8, y - i * s * .9), "Z", s * (.7 + .3 * i), color=color, angle=-8)


def note(c, x, y, s=30, color=PURPLE):
    c.oval(x, y, s * .3, s * .22, color, angle=-18, **F)
    seg(c, x + s * .26, y, x + s * .26, y - s, color, s * .1)
    c.poly([(x + s * .22, y - s), (x + s * .75, y - s * .72), (x + s * .75, y - s * .42), (x + s * .22, y - s * .7)], color, **F)


def drops(c, f, side=None, color="#7fc0ee"):
    """Giọt mồ hôi cạnh đầu nhân vật f."""
    (x, y), u = f["head"], f["hu"]
    s = side or (-1 if f["look"] > 0 else 1)
    busy = [any(h and abs(h[0] - x - k * 11 * u) < 6.5 * u and abs(h[1] - y + 4 * u) < 8 * u for h in f.get("hands", ())) for k in (s, -s)]
    if busy[0] and not busy[1]:  # bàn tay đang để cạnh đầu: giọt mồ hôi sang bên trống
        s = -s
    for a, b, k in ((5, -15.5, 1), (10, -14, .8)) if all(busy) else ((9.6, -6, 1), (12.6, -1.5, .8)):
        X, Y = x + s * a * u, y + b * u
        c.shape([(X, Y - 2.4 * u * k), (X + 1.4 * u * k, Y + .6 * u * k), (X, Y + 1.9 * u * k), (X - 1.4 * u * k, Y + .6 * u * k)], color, **F)


def steam(c, x, y, h=44, n=3, gap=16, color="#c5cfe2"):
    for i in range(n):
        X = x + (i - (n - 1) / 2) * gap
        c.stroke([(X, y), (X - 6, y - h * .3), (X + 6, y - h * .65), (X, y - h)], color, w=4, smooth=True)


# ================================================================ văn phòng
def desk(c, x0, y, x1, color=WOOD, by=590, panel=None):
    """Bàn kín mặt trước (che chân người ngồi sau)."""
    c.poly(rect_pts(x0 + 14, y + 10, x1 - 14, by), panel or tint(color, .1), **F)
    for x in (x0 + 14, x1 - 34):
        c.poly(rect_pts(x, y + 10, x + 20, by), tint(color, .2), **F)
    c.rrect(x0, y, x1, y + 20, color, r=8, **F)


def laptop(c, x, by, w, scr="#eaf2fd", back=False, color="#4a5170"):
    """Trả về khung màn hình (x0, y0, x1, y1)."""
    h, t = w * .54, w * .05
    c.rrect(x - w * .41, by - t - h, x + w * .41, by - t + 4, color, r=w * .04, **F)
    r = (x - w * .38, by - t - h + w * .03, x + w * .38, by - t - w * .03)
    if back:
        c.oval(x, by - t - h * .5, w * .05, w * .05, mix(color, WHITE, .45), **F)
    else:
        c.rrect(*r, scr, r=w * .015, **F)
    c.rrect(x - w * .5, by - t, x + w * .5, by, mix(color, WHITE, .4), r=t * .5, **F)
    c.rrect(x - w * .08, by - t, x + w * .08, by - t * .55, color, r=2, **F)
    return r


def monitor(c, x, by, w, scr="#eaf2fd", color="#39405f"):
    h = w * .6
    c.poly([(x - w * .09, by - w * .16), (x + w * .09, by - w * .16), (x + w * .12, by - 6), (x - w * .12, by - 6)], tint(color, .2), **F)
    c.rrect(x - w * .2, by - w * .035, x + w * .2, by, color, r=5, **F)
    c.rrect(x - w / 2, by - w * .14 - h, x + w / 2, by - w * .14, color, r=w * .03, **F)
    r = (x - w * .465, by - w * .14 - h + w * .035, x + w * .465, by - w * .14 - w * .035)
    c.rrect(*r, scr, r=w * .015, **F)
    return r


def phone(c, x, y, h, deg=0, scr="#eaf2fd", color=DARK, ratio=.5):
    """Điện thoại (ratio .5) hoặc máy tính bảng (.72). Vẽ tiếp lên màn hình trong `with turn(c, x, y, deg)`."""
    w = h * ratio
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=h * .07, **F)
        c.rrect(x - w * .44, y - h * .43, x + w * .44, y + h * .43, scr, r=h * .03, **F)
        c.rrect(x - w * .14, y - h * .475, x + w * .14, y - h * .455, mix(color, WHITE, .4), r=2, **F)
    return (x - w * .44, y - h * .43, x + w * .44, y + h * .43)


def deskphone(c, x, by, w, color=RED, off=False):
    c.poly([(x - w * .5, by), (x + w * .5, by), (x + w * .38, by - w * .4), (x - w * .38, by - w * .4)], color, **F)
    c.rrect(x - w * .24, by - w * .3, x + w * .24, by - w * .07, mix(color, WHITE, .75), r=4, **F)
    for i in range(6):
        c.oval(x - w * .14 + (i % 3) * w * .14, by - w * .235 + (i // 3) * w * .1, w * .035, w * .035, tint(color, .3), **F)
    if not off:
        c.tube([(x - w * .44, by - w * .46), (x - w * .3, by - w * .54), (x + w * .3, by - w * .54), (x + w * .44, by - w * .46)], w * .075, w * .075, tint(color, .18), **F)


def printer(c, x, by, w, color="#dbe2f0"):
    h = w * .62
    c.rrect(x - w * .33, by - h - w * .22, x + w * .33, by - h + 10, WHITE, r=4, **F)
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=w * .06, **F)
    c.rrect(x - w * .5, by - h, x + w * .5, by - h * .62, tint(color, .14), r=w * .06, **F)
    c.rrect(x - w * .38, by - h * .42, x + w * .38, by - h * .32, DARK, r=4, **F)
    c.poly(rect_pts(x - w * .3, by - h * .38, x + w * .3, by + w * .02), WHITE, **F)
    for i in range(3):
        seg(c, x - w * .22, by - h * .24 + i * w * .07, x + w * (.2 - .08 * (i == 2)), by - h * .24 + i * w * .07, GREY, 4)
    c.oval(x + w * .4, by - h * .82, w * .025, w * .025, GREEN, **F)


def cabinet(c, x, by, w, h, n=3, color=STEEL):
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=6, **F)
    for i in range(n):
        y0 = by - h + 8 + i * (h - 8) / n
        c.rrect(x - w / 2 + 8, y0, x + w / 2 - 8, y0 + (h - 8) / n - 8, mix(color, WHITE, .3), r=4, **F)
        c.rrect(x - w * .13, y0 + 14, x + w * .13, y0 + 22, tint(color, .3), r=4, **F)


def board(c, x0, y0, x1, y1, color=WHITE, frame="#b9c3d8", r=8):
    c.rrect(x0 - 9, y0 - 9, x1 + 9, y1 + 9, frame, r=r + 4, **F)
    c.rrect(x0, y0, x1, y1, color, r=r, **F)


def flip(c, x, by, w, h, color=WHITE):
    """Bảng giấy lật có chân; trả về khung giấy."""
    for s in (-1, 1):
        seg(c, x + s * w * .2, by - h * .3, x + s * w * .44, by, STEEL, 8)
    y0 = by - h
    box_(c, x - w / 2, y0, x + w / 2, by - h * .28, color, r=6)
    c.rrect(x - w * .54, y0 - 10, x + w * .54, y0 + 10, NAVY, r=8, **F)
    return (x - w / 2, y0 + 10, x + w / 2, by - h * .28)


def clipb(c, x, y, w, h, deg=0, n=4, marks_=(), ink=GREY, color=BROWN):
    """Bìa kẹp giấy, tâm (x, y); marks_: chuỗi 'v', 'x', ' ' cho từng dòng."""
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=w * .06, **F)
        c.rrect(x - w * .43, y - h * .43, x + w * .43, y + h * .45, "#fbfcff", r=4, **F)
        c.rrect(x - w * .2, y - h * .55, x + w * .2, y - h * .42, STEEL, r=w * .04, **F)
        for i in range(n):
            yy = y - h * .28 + i * h * .64 / max(1, n - 1)
            m = marks_[i] if i < len(marks_) else ""
            if m == "v":
                tick(c, x - w * .3, yy, w * .13)
            elif m == "x":
                xmark(c, x - w * .3, yy, w * .12)
            elif m == "o":
                c.stroke(rect_pts(x - w * .35, yy - w * .05, x - w * .25, yy + w * .05), STEEL, w=2.6, closed=True)
            seg(c, x - w * (.18 if m else .32), yy, x + w * (.32 - .1 * (i % 2)), yy, ink, max(4, w * .03))


def env(c, x, y, w, deg=0, color="#fbdc9c", open_=False, seal=None):
    h = w * .62
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=6, **F)
        if open_:
            c.poly([(x - w / 2 + 2, y - h / 2 + 4), (x, y - h), (x + w / 2 - 2, y - h / 2 + 4)], tint(color, .1), **F)
        else:
            c.poly([(x - w / 2 + 3, y - h / 2 + 2), (x + w / 2 - 3, y - h / 2 + 2), (x, y + h * .14)], tint(color, .1), **F)
        if seal:
            c.oval(x, y + h * .06, w * .075, w * .075, seal, **F)


def pile(c, x, by, n=6, w=120, color=WHITE, seed=1):
    """Chồng giấy."""
    r = random.Random(seed)
    for i in range(n):
        d = r.uniform(-8, 8)
        box_(c, x - w / 2 + d, by - 11 - i * 10, x + w / 2 + d, by - i * 10, color, r=2, line="#aeb8cf", w=1.6)


def books(c, x, by, n=4, w=130, colors=(RED, BLUE, YELLOW, GREEN, PURPLE), h=22, seed=2):
    r = random.Random(seed)
    for i in range(n):
        d, ww, y1 = r.uniform(-7, 7), w * r.uniform(.86, 1), by - i * h
        col = colors[i % len(colors)]
        c.rrect(x - ww / 2 + d, y1 - h, x + ww / 2 + d, y1, col, r=5, **F)
        c.poly(rect_pts(x + ww / 2 + d - 9, y1 - h + 4, x + ww / 2 + d, y1 - 4), "#fdf6e6", **F)
        c.poly(rect_pts(x - ww / 2 + d + 14, y1 - h, x - ww / 2 + d + 20, y1), tint(col, .2), **F)
    return by - n * h


def book(c, x, y, w, h, color=BLUE, deg=0, title=True):
    with turn(c, x, y, deg):
        c.rrect(x - w / 2 + 5, y - h / 2 + 5, x + w / 2 + 5, y + h / 2 + 4, "#fdf6e6", r=4, **F)
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=5, **F)
        c.poly(rect_pts(x - w / 2, y - h / 2, x - w / 2 + w * .12, y + h / 2), tint(color, .18), **F)
        if title:
            c.rrect(x - w * .22, y - h * .32, x + w * .34, y - h * .16, mix(color, WHITE, .75), r=3, **F)


def openbook(c, x, y, w, cover=BLUE, ink=GREY, n=4):
    """Sách mở nhìn từ phía đọc; tâm gáy (x, y)."""
    h = w * .56
    c.poly([(x - w * .52, y - h * .46), (x, y - h * .36), (x + w * .52, y - h * .46), (x + w * .52, y + h * .54), (x, y + h * .62), (x - w * .52, y + h * .54)], cover, **F)
    for s in (-1, 1):
        c.shape([(x, y - h * .42), (x + s * w * .25, y - h * .55), (x + s * w * .48, y - h * .5), (x + s * w * .48, y + h * .44), (x + s * w * .25, y + h * .4), (x, y + h * .52)],
                "#fffdf6" if s > 0 else "#f6f1e4", smooth=False, **F)
        for i in range(n):
            yy = y - h * .32 + i * h * .62 / max(1, n - 1)
            seg(c, x + s * w * .07, yy + h * .03, x + s * w * .4, yy - h * .03, ink, max(3, w * .012))


def cal(c, x, y, w, h, marks_=None, color=RED, title=None, cols=7, rows=5, nums=False, start=1):
    """Tờ lịch tâm (x, y). marks_: {ô: 'x' | 'v' | 'o' | màu}. Trả về hàm at(ô) -> tâm ô."""
    marks_ = marks_ or {}
    x0, y0 = x - w / 2, y - h / 2
    box_(c, x0, y0, x0 + w, y0 + h, WHITE, r=12)
    c.rrect(x0, y0, x0 + w, y0 + h * .2, color, r=12, **F)
    c.poly(rect_pts(x0, y0 + h * .12, x0 + w, y0 + h * .2), color, **F)
    k = .25
    if title:
        c.text((x, y0 + h * .115), title, h * .1, color=WHITE)
        if ImageFont.truetype(FONT, 100).getlength(title) * h * .001 > w * .5 - 20:
            k = .4  # tiêu đề dài: đẩy hai móc ra ngoài cho khỏi đè chữ
    for s in (-k, k):
        c.rrect(x + s * w - 6, y0 - 12, x + s * w + 6, y0 + 16, NAVY, r=6, **F)
    gx, gy, cw, ch = x0 + w * .05, y0 + h * .25, w * .9 / cols, h * .71 / rows
    at = lambda i: (gx + (i % cols + .5) * cw, gy + (i // cols + .5) * ch)
    for i in range(cols * rows):
        if nums and i + start > 31:
            continue
        px, py = at(i)
        m = marks_.get(i)
        s = min(cw, ch) * .4
        if m in ("x", "v", "o") or m is None or nums:
            if nums:
                c.text((px, py), str(i + start), s * 1.15, color="#8b93ad")
            else:
                c.rrect(px - cw * .4, py - ch * .38, px + cw * .4, py + ch * .38, "#e9eef8", r=4, **F)
        if m == "x":
            xmark(c, px, py, s * 1.5)
        elif m == "v":
            tick(c, px, py, s * 1.5)
        elif m == "o":
            c.stroke(ellipse_pts(px, py, s * 1.35, s * 1.25), RED, w=5, closed=True)
        elif m:
            c.rrect(px - cw * .44, py - ch * .42, px + cw * .44, py + ch * .42, m, r=5, **F)
            if nums:
                c.text((px, py), str(i + start), s * 1.15, color=WHITE)
    return at


def clock_(c, x, y, r, h=10, m=10, color=NAVY, face=WHITE, ticks=True):
    c.oval(x, y, r, r, color, **F)
    c.oval(x, y, r * .84, r * .84, face, **F)
    for k in range(12 if ticks else 0):
        a = math.radians(k * 30)
        b = .66 if k % 3 == 0 else .72
        seg(c, x + r * b * math.cos(a), y + r * b * math.sin(a), x + r * .77 * math.cos(a), y + r * .77 * math.sin(a), "#9aa5c0", r * .05)
    a = math.radians((h % 12 + m / 60) * 30 - 90)
    seg(c, x, y, x + r * .42 * math.cos(a), y + r * .42 * math.sin(a), DARK, r * .1)
    a = math.radians(m * 6 - 90)
    seg(c, x, y, x + r * .62 * math.cos(a), y + r * .62 * math.sin(a), RED, r * .07)
    c.oval(x, y, r * .08, r * .08, DARK, **F)


def cup(c, x, by, h, color=RED, sleeve=None, lid=True):
    """Ly giấy mang đi."""
    w = h * .32
    c.poly([(x - w, by - h * .9), (x + w, by - h * .9), (x + w * .74, by), (x - w * .74, by)], "#fbf4e8", **F)
    c.poly([(x - w * .94, by - h * .66), (x + w * .94, by - h * .66), (x + w * .83, by - h * .28), (x - w * .83, by - h * .28)], sleeve or color, **F)
    if lid:
        c.rrect(x - w * 1.12, by - h * .94, x + w * 1.12, by - h * .84, DARK, r=4, **F)
        c.rrect(x - w * .86, by - h * 1.02, x + w * .86, by - h * .92, DARK, r=5, **F)


def mug(c, x, by, h, color=BLUE, hot=True):
    w = h * .42
    c.stroke(ellipse_pts(x + w * 1.05, by - h * .5, w * .46, h * .24), color, w=h * .1, closed=True)
    c.rrect(x - w, by - h, x + w, by, color, r=h * .12, **F)
    c.poly(rect_pts(x - w, by - h, x + w, by - h * .7), color, **F)
    c.oval(x, by - h, w, h * .09, "#6d4429", **F)
    if hot:
        steam(c, x, by - h * 1.16, h * .5, 2, w * .7)


def pen(c, x, y, L, deg=-50, color=BLUE, pencil=False):
    """Bút, ngòi tại (x, y), thân về hướng deg."""
    with turn(c, x, y, deg):
        t = L * .05
        c.poly([(x, y), (x + L * .13, y - t), (x + L * .13, y + t)], "#f3d2a8" if pencil else GREY, **F)
        c.poly([(x, y), (x + L * .045, y - t * .35), (x + L * .045, y + t * .35)], DARK, **F)
        c.poly(rect_pts(x + L * .13, y - t, x + L * .88, y + t), YELLOW if pencil else color, **F)
        c.rrect(x + L * .86, y - t, x + L, y + t, PINK if pencil else tint(color, .25), r=t * .6, **F)


def idcard(c, x, y, w, name="cy", color=BLUE, deg=0, strap=False):
    h = w * .64
    if strap:
        for s in (-1, 1):
            seg(c, x, y - h / 2, x + s * w * .3, y - h / 2 - w * .6, color, 7)
    box_(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, WHITE, r=w * .05)
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y - h * .3, color, r=w * .05, **F)
    bust(c, name, x - w * .27, y + h * .1, h * .28)
    for i in range(3):
        seg(c, x + w * .04, y - h * .06 + i * h * .15, x + w * (.4 - .1 * (i == 2)), y - h * .06 + i * h * .15, GREY, w * .03)


def stampmark(c, x, y, text, color=RED, deg=-12, size=34):
    w = len(text) * size * .68 + size * .8
    c.stroke(rot(rr(x - w / 2, y - size * .82, x + w / 2, y + size * .82, 8), x, y, deg), color, w=5, closed=True)
    c.text((x, y), text, size, color=color, angle=-deg)


def folder(c, x, y, w, color=YELLOW, paper=True, deg=0):
    h = w * .72
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h * .56, x - w * .08, y, tint(color, .12), r=6, **F)
        c.rrect(x - w / 2, y - h * .44, x + w / 2, y + h / 2, tint(color, .12), r=6, **F)
        if paper:
            box_(c, x - w * .42, y - h * .5, x + w * .4, y + h * .3, WHITE, r=3)
        c.rrect(x - w / 2, y - h * .3, x + w / 2, y + h / 2, color, r=6, **F)


def case_(c, x, by, w, color=BROWN):
    h = w * .66
    c.stroke([(x - w * .16, by - h), (x - w * .16, by - h * 1.2), (x + w * .16, by - h * 1.2), (x + w * .16, by - h)], tint(color, .25), w=w * .06)
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=w * .07, **F)
    c.poly(rect_pts(x - w / 2, by - h * .56, x + w / 2, by - h * .5), tint(color, .25), **F)
    c.rrect(x - w * .08, by - h * .62, x + w * .08, by - h * .42, GOLD, r=3, **F)


def trash(c, x, by, h, color=STEEL, paper=True):
    w = h * .36
    if paper:
        for a, b, r in ((-.5, 1.05, .2), (0, 1.12, .24), (.5, 1.04, .2)):
            c.oval(x + a * w, by - h * b, h * r * .62, h * r * .6, "#dfe6f3", **F)
    c.poly([(x - w * 1.1, by - h), (x + w * 1.1, by - h), (x + w * .84, by), (x - w * .84, by)], color, **F)
    for a in (-.5, 0, .5):
        seg(c, x + a * w * 1.1, by - h * .84, x + a * w * .9, by - h * .12, tint(color, .16), 5)
    c.rrect(x - w * 1.22, by - h * 1.02, x + w * 1.22, by - h * .92, tint(color, .16), r=4, **F)


def server(c, x, by, w, h, ok=True, n=5):
    c.rrect(x - w / 2, by - h, x + w / 2, by, "#39405f", r=8, **F)
    for i in range(n):
        y0 = by - h + 12 + i * (h - 16) / n
        c.rrect(x - w / 2 + 10, y0, x + w / 2 - 10, y0 + (h - 16) / n - 8, "#4d567c", r=5, **F)
        for j in range(3):
            c.oval(x + w / 2 - 26 - j * 16, y0 + (h - 16) / n / 2 - 4, 4.6, 4.6, (GREEN if ok else RED) if j == 0 else "#7f8ab3", **F)
        seg(c, x - w / 2 + 22, y0 + (h - 16) / n / 2 - 4, x - w * .06, y0 + (h - 16) / n / 2 - 4, "#7f8ab3", 5)


def chart(c, x0, y0, x1, y1, vals, color=GREEN, w=7, dots=True, axis=True, arrow=False):
    """Đường biểu đồ, vals 0..1. Trả về danh sách điểm."""
    if axis:
        c.stroke([(x0, y0), (x0, y1), (x1, y1)], "#9aa5c0", w=4)
    p = [(x0 + 14 + (x1 - x0 - 28) * i / (len(vals) - 1), y1 - 10 - (y1 - y0 - 20) * v) for i, v in enumerate(vals)]
    if arrow:
        leader(c, p[:-1] + [lerp(p[-2], p[-1], .92)] if len(p) > 2 else p, color, w=w, head=w * 2.8)
    else:
        c.stroke(p, color, w=w)
    for q in p if dots else ():
        c.oval(*q, w * 1.1, w * 1.1, color, **F)
    return p


def pie(c, x, y, r, parts, colors=(BLUE, ORANGE, GREEN, YELLOW, PURPLE), pull=None, hole=0, a0=-90):
    """parts: tỉ lệ; pull = chỉ số lát tách ra."""
    s, a = sum(parts), a0
    for i, v in enumerate(parts):
        b = a + 360 * v / s
        m = math.radians((a + b) / 2)
        d = r * .14 if pull == i else 0
        X, Y = x + d * math.cos(m), y + d * math.sin(m)
        c.poly([(X, Y)] + ellipse_pts(X, Y, r, r, max(4, int((b - a) / 5)), a, b), colors[i % len(colors)], **F)
        a = b
    if hole:
        c.oval(x, y, r * hole, r * hole, WHITE, **F)


# ================================================================ nhà cửa, đường phố
def tower(c, x, by, w, h, color="#9db4e0", cols=4, rows=None, win="#e6f0fc", door_=True, roof=None):
    c.poly(rect_pts(x - w / 2, by - h, x + w / 2, by), color, **F)
    c.poly(rect_pts(x - w / 2 - 6, by - h - 10, x + w / 2 + 6, by - h + 4), roof or tint(color, .2), **F)
    rows = rows or max(1, int((h - (70 if door_ else 20)) // 46))
    cw = w / (cols + .4)
    for j in range(rows):
        for i in range(cols):
            X = x - w / 2 + cw * (.2 + i + .16)
            Y = by - h + 20 + j * (h - (76 if door_ else 24)) / rows
            c.rrect(X, Y, X + cw * .68, Y + min(34, (h - 76) / rows * .7), win, r=3, **F)
    if door_:
        c.rrect(x - w * .13, by - 52, x + w * .13, by, tint(color, .35), r=3, **F)
        seg(c, x, by - 48, x, by, color, 3)


def house(c, x, by, w, wall="#fbe3bd", roof=RED, chimney=True):
    h = w * .52
    if chimney:
        c.poly(rect_pts(x + w * .2, by - h - w * .36, x + w * .31, by - h - w * .06), tint(roof, .3), **F)
    c.poly(rect_pts(x - w * .42, by - h, x + w * .42, by), wall, **F)
    c.poly([(x - w * .54, by - h + 4), (x, by - h - w * .4), (x + w * .54, by - h + 4)], roof, **F)
    c.rrect(x - w * .09, by - h * .62, x + w * .09, by, BROWN, r=w * .02, **F)
    c.oval(x + w * .05, by - h * .28, w * .014, w * .014, GOLD, **F)
    for s in (-1, 1):
        X = x + s * w * .27
        c.rrect(X - w * .085, by - h * .7, X + w * .085, by - h * .36, "#9fd0ee", r=w * .012, **F)
        seg(c, X, by - h * .69, X, by - h * .37, WHITE, w * .016)
        seg(c, X - w * .08, by - h * .53, X + w * .08, by - h * .53, WHITE, w * .016)


def awning(c, x0, x1, y, h=36, color=RED, n=None):
    n = n or max(4, int((x1 - x0) / 36))
    w = (x1 - x0) / n
    for i in range(n):
        col = color if i % 2 == 0 else "#fff4ee"
        c.poly(rect_pts(x0 + i * w, y, x0 + (i + 1) * w + .5, y + h * .62), col, **F)
        c.oval(x0 + (i + .5) * w, y + h * .62, w / 2, h * .38, col, **F)


def shop(c, x, by, w, h, color="#fbe3bd", sign=None, aw=RED, open_=True, goods=None):
    """Cửa hàng: biển hiệu, mái hiên sọc, cửa kính (goods(x0, y0, x1, y1) vẽ hàng trong tủ kính)."""
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=6, **F)
    c.rrect(x - w * .44, by - h + 12, x + w * .44, by - h * .74, tint(aw, .3), r=6, **F)
    if sign:
        c.text((x, by - h * .87 + 6), sign, min(h * .13, w * 1.3 / max(4, len(sign))), color=WHITE)
    r = (x - w * .43, by - h * .52, x + w * .1, by - h * .1)
    c.rrect(*r, GLASS if open_ else "#8b93ad", r=4, **F)
    if goods:
        goods(*r)
    c.rrect(x + w * .18, by - h * .54, x + w * .42, by, tint(aw, .35), r=4, **F)
    c.rrect(x + w * .21, by - h * .5, x + w * .39, by - h * .14, GLASS if open_ else "#8b93ad", r=3, **F)
    awning(c, x - w * .5, x + w * .5, by - h * .72, h * .16, aw)


def hall(c, x, by, w, color="#f1e6d2", roof=None, n=5, sign=None):
    """Toà nhà cột (ngân hàng, bảo tàng, toà thị chính, trường)."""
    h, roof = w * .42, roof or tint(color, .16)
    c.poly(rect_pts(x - w * .44, by - h, x + w * .44, by - 12), tint(color, .09), **F)
    c.poly([(x - w * .52, by - h), (x, by - h - w * .2), (x + w * .52, by - h)], roof, **F)
    c.poly([(x - w * .36, by - h - w * .025), (x, by - h - w * .16), (x + w * .36, by - h - w * .025)], color, **F)
    c.poly(rect_pts(x - w * .5, by - h, x + w * .5, by - h + w * .045), roof, **F)
    c.rrect(x - w * .06, by - h * .55, x + w * .06, by - 12, BROWN, r=3, **F)
    for i in range(n + n % 2):
        k = n + n % 2
        X = x - w * .39 + i * w * .78 / (k - 1)
        c.poly(rect_pts(X - w * .03, by - h + w * .045, X + w * .03, by - 12), color, **F)
        c.poly(rect_pts(X - w * .042, by - h + w * .04, X + w * .042, by - h + w * .065), roof, **F)
    c.poly(rect_pts(x - w * .5, by - 14, x + w * .5, by - 7), roof, **F)
    c.poly(rect_pts(x - w * .54, by - 7, x + w * .54, by), tint(roof, .1), **F)
    if sign:
        c.text((x, by - h + w * .024), sign, w * .034, color=NAVY)


def factory(c, x, by, w, color="#a7b3cf", smoke="#c3cade"):
    h = w * .42
    for i, a in enumerate((.18, .34)):
        c.poly([(x + w * a - w * .04, by - h * .7), (x + w * a - w * .028, by - h * 1.7), (x + w * a + w * .028, by - h * 1.7), (x + w * a + w * .04, by - h * .7)], tint(color, .25), **F)
        if smoke:
            for k in range(3):
                c.oval(x + w * a + k * w * .05, by - h * 1.8 - k * w * .07, w * (.04 + k * .017), w * (.035 + k * .015), smoke, **F)
    c.poly([(x - w / 2, by), (x - w / 2, by - h * .62), (x - w * .25, by - h), (x - w * .25, by - h * .62), (x, by - h), (x, by - h * .62), (x + w * .25, by - h),
            (x + w * .25, by - h * .62), (x + w / 2, by - h * .62), (x + w / 2, by)], color, **F)
    for i in range(4):
        c.rrect(x - w * .43 + i * w * .23, by - h * .42, x - w * .43 + i * w * .23 + w * .13, by - h * .2, "#fbe9a9", r=3, **F)


def signpost(c, x, by, h, items):
    """Cột chỉ đường. items: [(chữ, 1 | -1, màu)] từ trên xuống."""
    seg(c, x, by, x, by - h, BROWN, max(10, h * .035))
    for i, (t, d, col) in enumerate(items):
        y, w = by - h + 34 + i * 62, max(110, len(t) * 17 + 46)
        c.poly([(x - d * 22, y - 23), (x + d * (w - 24), y - 23), (x + d * w, y), (x + d * (w - 24), y + 23), (x - d * 22, y + 23)], col, **F)
        c.text((x + d * (w / 2 - 20), y), t, 22, color=WHITE)


def cone(c, x, by, h):
    w = h * .32
    c.poly([(x - w * .2, by - h), (x + w * .2, by - h), (x + w * .85, by - h * .1), (x - w * .85, by - h * .1)], ORANGE, **F)
    c.poly([(x - w * .42, by - h * .64), (x + w * .42, by - h * .64), (x + w * .6, by - h * .4), (x - w * .6, by - h * .4)], WHITE, **F)
    c.rrect(x - w * 1.25, by - h * .12, x + w * 1.25, by, tint(ORANGE, .2), r=4, **F)


def lamppost(c, x, by, h, on=True):
    seg(c, x, by, x, by - h, DARK, max(7, h * .03))
    if on:
        c.poly([(x + h * .16, by - h * .94), (x + h * .28, by - h * .94), (x + h * .42, by), (x + h * .02, by)], "#fff0b8", **F)
    c.stroke([(x, by - h), (x + h * .06, by - h * 1.05), (x + h * .2, by - h * 1.02)], DARK, w=max(6, h * .025), smooth=True)
    c.rrect(x + h * .13, by - h * 1.02, x + h * .31, by - h * .95, DARK, r=5, **F)


def barrier(c, x0, x1, y, h=30):
    for x in (x0 + 24, x1 - 24):
        seg(c, x, y + h, x, y + h + 62, STEEL, 10)
    c.rrect(x0, y, x1, y + h, "#fff4ee", r=5, **F)
    n = int((x1 - x0) / 34)
    for i in range(0, n, 2):
        a = x0 + i * (x1 - x0) / n
        c.poly([(a + 10, y), (a + 10 + (x1 - x0) / n, y), (a + (x1 - x0) / n - 8, y + h), (a - 8 if i else a, y + h)], RED, **F)


def fence(c, x0, x1, by, h=70, color=WHITE):
    for y in (.35, .72):
        c.poly(rect_pts(x0, by - h * y - 6, x1, by - h * y + 6), tint(color, .06), **F)
    n = int((x1 - x0) / 34)
    for i in range(n + 1):
        x = x0 + i * (x1 - x0) / n
        c.poly([(x - 10, by), (x - 10, by - h * .86), (x, by - h), (x + 10, by - h * .86), (x + 10, by)], color if color != WHITE else "#f3f6fc", **F)


# ================================================================ xe cộ
def wheel(c, x, y, r):
    c.oval(x, y, r, r, DARK, **F)
    c.oval(x, y, r * .46, r * .46, "#d8dce8", **F)


def bus(c, x, by, w, color=YELLOW, text=None, n=4):
    h = w * .42
    c.rrect(x - w / 2, by - h - w * .06, x + w / 2, by - w * .06, color, r=w * .05, **F)
    for i in range(n):
        a = x - w * .45 + i * w * .66 / n
        c.rrect(a, by - h, a + w * .66 / n - w * .02, by - h * .5, GLASS, r=5, **F)
    c.rrect(x + w * .24, by - h, x + w * .34, by - w * .08, tint(color, .16), r=4, **F)
    c.rrect(x + w * .25, by - h + 4, x + w * .33, by - h * .42, GLASS, r=3, **F)
    c.rrect(x + w * .37, by - h, x + w * .5, by - h * .46, GLASS, r=5, **F)
    c.poly(rect_pts(x - w / 2, by - h * .42, x + w * .235, by - h * .34), tint(color, .2), **F)
    c.oval(x + w * .475, by - h * .27, w * .018, w * .02, "#fff0b8", **F)
    for a in (-.3, .3):
        wheel(c, x + a * w, by - w * .055, w * .06)
    if text:
        c.text((x - w * .12, by - h * .2), text, w * .055, color=tint(color, .5))


def van(c, x, by, w, color=ORANGE, text=None, box=None):
    """Xe giao hàng, đầu bên phải; box = màu thùng khác màu cabin."""
    h = w * .5
    c.rrect(x - w / 2, by - h - w * .05, x + w * .2, by - w * .07, box or color, r=w * .03, **F)
    c.poly([(x + w * .18, by - h * .86), (x + w * .33, by - h * .86), (x + w * .44, by - h * .5), (x + w * .5, by - h * .44), (x + w * .5, by - w * .07), (x + w * .18, by - w * .07)], color, **F)
    c.poly([(x + w * .23, by - h * .78), (x + w * .32, by - h * .78), (x + w * .4, by - h * .5), (x + w * .23, by - h * .5)], GLASS, **F)
    c.poly(rect_pts(x - w / 2, by - w * .1, x + w / 2, by - w * .065), tint(color, .3), **F)
    c.oval(x + w * .48, by - h * .33, w * .016, w * .022, "#fff0b8", **F)
    for a in (-.3, .3):
        wheel(c, x + a * w, by - w * .065, w * .072)
    if text:
        c.text((x - w * .15, by - h * .62), text, w * .07, color=WHITE if box in (None,) else NAVY)


def taxi(c, x, by, w):
    car(c, x, by, w, YELLOW)
    k = w / 300
    c.rrect(x - 26 * k, by - 146 * k, x + 22 * k, by - 122 * k, DARK, r=5 * k, **F)
    c.text((x - 2 * k, by - 134 * k), "TAXI", 16 * k, color=YELLOW)
    for i in range(12):
        c.poly(rect_pts(x - 90 * k + i * 15 * k, by - 46 * k + (i % 2) * 7 * k, x - 75 * k + i * 15 * k, by - 39 * k + (i % 2) * 7 * k), DARK, **F)


def train(c, x0, by, x1, color=GREEN, engine=True):
    """Tàu hiện đại chạy ngang, đầu bên phải."""
    h = 150
    c.poly([(x0, by - h), (x1 - 90, by - h), (x1 - 26, by - h * .55), (x1, by - 24), (x1, by - 12), (x0, by - 12)], "#eef2fa", **F)
    c.poly([(x0, by - h * .34), (x1 - 12, by - h * .34), (x1, by - 24), (x1, by - 12), (x0, by - 12)], color, **F)
    c.poly([(x1 - 104, by - h * .86), (x1 - 82, by - h * .86), (x1 - 38, by - h * .52), (x1 - 104, by - h * .52)], "#7fb4dc", **F)
    i, x = 0, x1 - 190
    while x > x0 - 60:
        if x + 62 > x0 + 8:
            c.rrect(max(x, x0 + 8), by - h * .86, x + 62, by - h * .5, "#9fd0ee", r=6, **F)
        x -= 78
    for x in range(int(x0) + 30, int(x1) - 20, 74):
        c.oval(x, by - 8, 11, 11, DARK, **F)


def rails(c, y, color="#8b93ad"):
    for i in range(18):
        c.poly(rect_pts(i * 46 - 4, y + 4, i * 46 + 18, y + 12), BROWN, **F)
    c.poly(rect_pts(-5, y, 805, y + 6), color, **F)


def plane(c, x, y, w, deg=-10, color=WHITE, tail=RED):
    """Máy bay nhìn ngang, mũi bên phải."""
    body = color if color != WHITE else "#e6ecf7"
    with turn(c, x, y, deg):
        c.poly([(x - w * .47, y - w * .02), (x - w * .54, y - w * .2), (x - w * .44, y - w * .2), (x - w * .32, y - w * .04)], tail, **F)
        c.shape([(x - w * .5, y - w * .02), (x - w * .3, y - w * .065), (x + w * .28, y - w * .07), (x + w * .44, y - w * .035), (x + w * .5, y + w * .01), (x + w * .42, y + w * .04), (x - w * .2, y + w * .05), (x - w * .46, y + w * .01)], body, **F)
        c.poly([(x + w * .36, y - w * .045), (x + w * .43, y - w * .03), (x + w * .45, y - w * .008), (x + w * .36, y - w * .012)], "#7fb4dc", **F)
        for i in range(9):
            c.oval(x - w * .24 + i * w * .06, y - w * .02, w * .012, w * .014, "#7fb4dc", **F)
        c.poly([(x + w * .1, y + w * .01), (x - w * .06, y + w * .01), (x - w * .26, y + w * .22), (x - w * .16, y + w * .22)], tint(body, .14), **F)
        c.rrect(x - w * .1, y + w * .07, x + w * .03, y + w * .12, tail, r=w * .02, **F)


def ship(c, x, by, w, color=NAVY, stack=RED):
    c.poly([(x - w * .28, by - w * .16), (x - w * .28, by - w * .3), (x + w * .22, by - w * .3), (x + w * .28, by - w * .16)], "#eef2fa", **F)
    c.poly(rect_pts(x - w * .2, by - w * .3, x + w * .12, by - w * .38), "#dfe6f3", **F)
    for a in (-.12, .02):
        c.poly(rect_pts(x + a * w - w * .03, by - w * .5, x + a * w + w * .035, by - w * .38), stack, **F)
    for i in range(6):
        c.oval(x - w * .22 + i * w * .085, by - w * .235, w * .016, w * .016, "#7fb4dc", **F)
    c.poly([(x - w * .46, by - w * .17), (x + w * .5, by - w * .19), (x + w * .38, by), (x - w * .38, by)], color, **F)
    c.poly([(x - w * .4, by - w * .04), (x + w * .405, by - w * .04), (x + w * .38, by), (x - w * .38, by)], RED, **F)


def boat(c, x, by, w, sail=WHITE, color=BROWN):
    seg(c, x, by - w * .16, x, by - w * .95, BROWN, w * .035)
    c.poly([(x + w * .04, by - w * .92), (x + w * .04, by - w * .24), (x + w * .42, by - w * .24)], sail if sail != WHITE else "#f3f6fc", **F)
    c.poly([(x - w * .04, by - w * .8), (x - w * .04, by - w * .24), (x - w * .3, by - w * .24)], RED, **F)
    c.poly([(x - w * .5, by - w * .18), (x + w * .5, by - w * .18), (x + w * .32, by), (x - w * .34, by)], color, **F)


def bike(c, x, by, w, color=RED):
    r = w * .2
    a, b = (x - w * .29, by - r), (x + w * .29, by - r)
    for q in (a, b):
        c.stroke(ellipse_pts(*q, r, r, 40), DARK, w=w * .03, closed=True)
        for k in range(4):
            t = math.radians(k * 45)
            c.line([(q[0] - r * math.cos(t), q[1] - r * math.sin(t)), (q[0] + r * math.cos(t), q[1] + r * math.sin(t))], GREY, w=1.6, smooth=False)
    s, h_, p = (x - w * .1, by - w * .46), (x + w * .2, by - w * .48), (x - w * .02, by - r)
    for q0, q1 in ((a, s), (a, p), (p, s), (s, h_), (p, h_), (h_, b)):
        seg(c, *q0, *q1, color, w * .028)
    seg(c, *s, x - w * .115, by - w * .54, color, w * .025)
    c.rrect(x - w * .2, by - w * .57, x - w * .04, by - w * .53, DARK, r=w * .02, **F)
    c.stroke([h_, (x + w * .18, by - w * .58), (x + w * .28, by - w * .6)], DARK, w=w * .028)
    c.oval(*p, w * .035, w * .035, STEEL, **F)


def cart(c, x, by, w, fill=True):
    """Xe đẩy siêu thị, tay cầm bên trái."""
    if fill:
        for a, b, col in ((-.12, .62, RED), (.06, .7, GREEN), (.22, .6, YELLOW), (-.02, .56, BLUE)):
            c.rrect(x + a * w - w * .1, by - w * b, x + a * w + w * .1, by - w * .36, col, r=6, **F)
    c.poly([(x - w * .34, by - w * .56), (x + w * .46, by - w * .5), (x + w * .36, by - w * .22), (x - w * .24, by - w * .22)], "#b9c6de", **F)
    for t in (.2, .4, .6, .8):
        c.line([lerp((x - w * .34, by - w * .56), (x + w * .46, by - w * .5), t), lerp((x - w * .24, by - w * .22), (x + w * .36, by - w * .22), t)], WHITE, w=2.4, smooth=False)
    c.stroke([(x - w * .5, by - w * .68), (x - w * .37, by - w * .68), (x - w * .2, by - w * .12), (x + w * .36, by - w * .12)], STEEL, w=w * .035)
    for a in (-.14, .3):
        wheel(c, x + a * w, by - w * .05, w * .05)


# ================================================================ nội thất
def sofa(c, x, by, w, color=BLUE):
    h = w * .42
    for s in (-1, 1):
        c.poly(rect_pts(x + s * w * .4 - 6, by - 16, x + s * w * .4 + 6, by), BROWN, **F)
    c.rrect(x - w * .44, by - h, x + w * .44, by - h * .3, color, r=w * .05, **F)
    seg(c, x, by - h * .94, x, by - h * .5, tint(color, .16), 4)
    c.rrect(x - w * .4, by - h * .56, x + w * .4, by - h * .3, mix(color, WHITE, .16), r=w * .03, **F)
    seg(c, x, by - h * .54, x, by - h * .32, tint(color, .16), 4)
    c.rrect(x - w * .44, by - h * .34, x + w * .44, by - 12, tint(color, .08), r=w * .02, **F)
    for s in (-1, 1):
        c.rrect(x + s * w * .44 - w * .06, by - h * .68, x + s * w * .44 + w * .06, by - 12, tint(color, .16), r=w * .05, **F)


def chair(c, x, by, w, color=RED, d=1):
    """Ghế nhìn nghiêng, lưng ghế phía -d; mặt ghế cao .55w."""
    for a in (-.4, .4):
        seg(c, x + a * w, by, x + a * w * .9, by - w * .56, BROWN, w * .07)
    c.tube([(x - d * w * .42, by - w * .56), (x - d * w * .52, by - w * 1.2)], w * .06, w * .06, color, **F)
    c.rrect(x - w * .5, by - w * .62, x + w * .5, by - w * .5, color, r=w * .05, **F)


def stool(c, x, by, w, h, color=RED):
    for a in (-.38, .38):
        seg(c, x + a * w * 1.1, by, x + a * w * .7, by - h, BROWN, w * .1)
    c.rrect(x - w / 2, by - h - w * .1, x + w / 2, by - h + w * .1, color, r=w * .09, **F)


def bed(c, x, by, w, color=BLUE):
    """Giường nhìn ngang, đầu giường bên trái; mặt nệm cao .3w."""
    c.rrect(x - w * .5, by - w * .46, x - w * .46, by, BROWN, r=4, **F)
    c.rrect(x + w * .46, by - w * .3, x + w * .5, by, BROWN, r=4, **F)
    c.poly(rect_pts(x - w * .48, by - w * .14, x + w * .48, by - w * .06), BROWN, **F)
    c.rrect(x - w * .465, by - w * .24, x + w * .465, by - w * .12, "#f3f6fc", r=10, **F)
    c.rrect(x - w * .45, by - w * .3, x - w * .26, by - w * .22, "#dfe8f6", r=12, **F)


def window(c, x, y, w, h, sky=SKY, view=None, curtain=None):
    """Cửa sổ tâm (x, y); view(x0, y0, x1, y1) vẽ cảnh bên ngoài."""
    c.rrect(x - w / 2 - 10, y - h / 2 - 10, x + w / 2 + 10, y + h / 2 + 10, "#e9eef8", r=6, **F)
    c.poly(rect_pts(x - w / 2, y - h / 2, x + w / 2, y + h / 2), sky, **F)
    if view:
        view(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    seg(c, x, y - h / 2, x, y + h / 2, "#e9eef8", 7)
    seg(c, x - w / 2, y, x + w / 2, y, "#e9eef8", 7)
    c.rrect(x - w / 2 - 18, y + h / 2 + 6, x + w / 2 + 18, y + h / 2 + 18, "#d3dcec", r=4, **F)
    if curtain:
        for s in (-1, 1):
            c.poly([(x + s * (w / 2 + 14), y - h / 2 - 16), (x + s * w * .2, y - h / 2 - 16), (x + s * w * .42, y + h * .1), (x + s * w * .4, y + h / 2 + 14), (x + s * (w / 2 + 16), y + h / 2 + 14)], curtain, **F)
        seg(c, x - w / 2 - 26, y - h / 2 - 18, x + w / 2 + 26, y - h / 2 - 18, BROWN, 9)


def door(c, x, by, w, h, color="#c98a4e", open_=False, sign=None, frame=None, inside="#ffe9b8"):
    c.rrect(x - w / 2 - 9, by - h - 9, x + w / 2 + 9, by, frame or tint(color, .25), r=4, **F)
    if open_:
        c.poly(rect_pts(x - w / 2, by - h, x + w / 2, by), inside, **F)
        c.poly([(x - w / 2, by - h), (x - w * .18, by - h * .93), (x - w * .18, by + h * .06), (x - w / 2, by)], color, **F)
        c.oval(x - w * .24, by - h * .45, 5, 5, GOLD, **F)
        return
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=2, **F)
    for a, b in ((.08, .46), (.54, .92)):
        c.rrect(x - w * .34, by - h * (1 - a), x + w * .34, by - h * (1 - b), tint(color, .1), r=4, **F)
    c.oval(x + w * .38, by - h * .48, w * .05, w * .05, GOLD, **F)
    if sign:
        box_(c, x - w * .4, by - h * .8, x + w * .4, by - h * .64, WHITE, r=4)
        c.text((x, by - h * .72), sign, min(w * .2, w * 1.15 / len(sign)), color=RED)


def shelf(c, x0, y0, x1, y1, rows=3, color=WOOD, items="books", seed=3, back="#f6ead8"):
    c.rrect(x0, y0, x1, y1, color, r=6, **F)
    r, h = random.Random(seed), (y1 - y0 - 10) / rows
    for i in range(rows):
        a, b = y0 + 10 + i * h, y0 + (i + 1) * h
        c.poly(rect_pts(x0 + 10, a, x1 - 10, b), back, **F)
        x = x0 + 16
        while items == "books" and x < x1 - 30:
            w, hh = r.randint(12, 22), (b - a) * r.uniform(.62, .9)
            col = r.choice((RED, BLUE, GREEN, YELLOW, PURPLE, TEAL, ORANGE, NAVY))
            c.rrect(x, b - hh, x + w, b, col, r=2, **F)
            c.poly(rect_pts(x, b - hh * .8, x + w, b - hh * .72), mix(col, WHITE, .5), **F)
            x += w + 2 + (18 if r.random() < .1 else 0)
        while items in ("boxes", "goods") and x < x1 - 40:
            w = r.randint(34, 52)
            if x + w > x1 - 12:
                break
            if items == "boxes":
                box(c, x + w / 2, b, w, (b - a) * r.uniform(.5, .8))
            else:
                col = r.choice((RED, BLUE, GREEN, YELLOW, PURPLE, TEAL, ORANGE))
                c.rrect(x + 4, b - (b - a) * .66, x + w - 4, b, col, r=7, **F)
                c.rrect(x + 4, b - (b - a) * .44, x + w - 4, b - (b - a) * .2, mix(col, WHITE, .7), r=2, **F)
            x += w + 6


def lampf(c, x, by, h, color=YELLOW, on=True):
    if on:
        c.poly([(x - h * .13, by - h * .76), (x + h * .13, by - h * .76), (x + h * .32, by), (x - h * .32, by)], "#fff3c8", **F)
    seg(c, x, by, x, by - h * .8, DARK, 6)
    c.rrect(x - h * .11, by - 8, x + h * .11, by, DARK, r=4, **F)
    c.poly([(x - h * .08, by - h), (x + h * .08, by - h), (x + h * .15, by - h * .74), (x - h * .15, by - h * .74)], color, **F)


def desklamp(c, x, by, h, color=RED, d=1):
    c.rrect(x - h * .22, by - 8, x + h * .22, by, tint(color, .2), r=4, **F)
    c.stroke([(x, by - 6), (x - d * h * .22, by - h * .5), (x + d * h * .12, by - h * .88)], tint(color, .2), w=6)
    c.poly(rot([(x + d * h * .02, by - h * .98), (x + d * h * .3, by - h * 1.02), (x + d * h * .46, by - h * .72), (x - d * h * .06, by - h * .72)], x + d * h * .15, by - h * .85, -d * 14), color, **F)


def tv(c, x, by, w, scr="#cfe6f5"):
    r = (x - w * .48, by - w * .6, x + w * .48, by - w * .08)
    c.rrect(x - w / 2, by - w * .62, x + w / 2, by - w * .06, DARK, r=8, **F)
    c.poly(rect_pts(*r), scr, **F)
    c.rrect(x - w * .2, by - w * .06, x + w * .2, by, DARK, r=4, **F)
    return r


def frame(c, x, y, w, h, color=GOLD, art="hills"):
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=4, **F)
    x0, y0, x1, y1 = x - w / 2 + w * .07, y - h / 2 + w * .07, x + w / 2 - w * .07, y + h / 2 - w * .07
    c.poly(rect_pts(x0, y0, x1, y1), "#e8f3fb", **F)
    if art == "hills":
        c.oval(x + w * .2, y - h * .18, w * .08, w * .08, YELLOW, **F)
        c.poly([(x0, y1), (x - w * .15, y - h * .08), (x + w * .16, y1)], GREEN, **F)
        c.poly([(x - w * .1, y1), (x + w * .18, y + h * .02), (x1, y1)], tint(GREEN, .15), **F)
    elif art == "flower":
        flower(c, x, y1, (y1 - y0) * .86)
    elif art == "abstract":
        for a, b, k, col in ((-.16, -.12, .16, RED), (.12, .02, .2, BLUE), (-.08, .2, .13, YELLOW)):
            c.oval(x + a * w, y + b * h, w * k, w * k, col, **F)
    return x0, y0, x1, y1


def plant(c, x, by, h, color=GREEN, pot="#d9775f", n=5):
    w = h * .22
    for i in range(n):
        a = -90 + (i - (n - 1) / 2) * 32
        leaf(c, x, by - h * .32, h * (.68 - .1 * abs(i - (n - 1) / 2)), a, color if i % 2 == 0 else tint(color, .12), w=.24)
    c.poly([(x - w, by - h * .36), (x + w, by - h * .36), (x + w * .72, by), (x - w * .72, by)], pot, **F)
    c.rrect(x - w * 1.14, by - h * .4, x + w * 1.14, by - h * .31, tint(pot, .14), r=4, **F)


def flower(c, x, by, h, color=RED, r=None):
    r = r or h * .16
    seg(c, x, by, x, by - h + r, "#3f9d63", max(4, h * .035))
    leaf(c, x, by - h * .3, h * .26, -35)
    leaf(c, x, by - h * .22, h * .24, 215)
    for k in range(6):
        a = math.radians(k * 60)
        c.oval(x + r * .8 * math.cos(a), by - h + r + r * .8 * math.sin(a), r * .5, r * .5, color, **F)
    c.oval(x, by - h + r, r * .46, r * .46, YELLOW if color != YELLOW else BROWN, **F)


def palm(c, x, by, h, lean=.12):
    c.tube([(x, by), (x + h * lean * .3, by - h * .5), (x + h * lean, by - h)], h * .035, h * .024, "#b98352", **F)
    X, Y = x + h * lean, by - h
    for a in (-160, -125, -55, -20, 15, 165):
        leaf(c, X, Y, h * .42, a, "#4fa765" if a % 2 else "#5dbb74", w=.17)
    for s in (-1, 1):
        c.oval(X + s * h * .03, Y + h * .035, h * .026, h * .026, BROWN, **F)


# ================================================================ đồ ăn, tiền
def plate(c, x, y, w, color="#e6edf8"):
    c.oval(x, y, w / 2, w * .13, tint(color, .1), **F)
    c.oval(x, y - w * .012, w * .47, w * .11, color, **F)
    c.oval(x, y - w * .006, w * .32, w * .07, mix(color, WHITE, .6), **F)


def cake(c, x, by, w, candles=3, color=PINK, number=None):
    h = w * .4
    c.rrect(x - w / 2, by - h, x + w / 2, by, "#fbe0b4", r=8, **F)
    c.poly(rect_pts(x - w / 2, by - h * .5, x + w / 2, by - h * .36), color, **F)
    c.rrect(x - w / 2, by - h * 1.08, x + w / 2, by - h * .74, color, r=10, **F)
    for i in range(6):
        c.oval(x - w * .42 + i * w * .168, by - h * .74, w * .06, h * .16, color, **F)
    for i in range(candles):
        X = x + (i - (candles - 1) / 2) * w * .18
        c.rrect(X - 4, by - h * 1.6, X + 4, by - h * 1.06, (BLUE, YELLOW, GREEN)[i % 3], r=2, **F)
        c.shape([(X, by - h * 1.94), (X + 7, by - h * 1.7), (X, by - h * 1.6), (X - 7, by - h * 1.7)], ORANGE, **F)
    if number:
        c.text((x, by - h * 1.45), number, w * .34, color=RED)


def pizza(c, x, y, r, cut=0):
    """cut = số miếng (trên 8) đã lấy đi, bắt đầu từ góc phải trên."""
    a0, a1 = -90 + 45 * cut, 270
    P = lambda k: [(x, y)] * (cut > 0) + ellipse_pts(x, y, r * k, r * k, 50, a0, a1)
    c.poly(P(1), "#d99a5b", **F)
    c.poly(P(.88), YELLOW, **F)
    for i in range(8 - cut):
        a = math.radians(a0 + 45 * i + 22)
        for k, d in ((.6, 0), (.34, .28)):
            c.oval(x + r * k * math.cos(a + d), y + r * k * math.sin(a + d), r * .1, r * .1, RED, **F)
        b = math.radians(a0 + 45 * i)
        c.line([(x, y), (x + r * .9 * math.cos(b), y + r * .9 * math.sin(b))], "#e0a53a", w=3, smooth=False)


def pizza_slice(c, x, y, L, deg=0):
    with turn(c, x, y, deg):
        c.poly([(x, y + L), (x - L * .4, y), (x + L * .4, y)], YELLOW, **F)
        c.rrect(x - L * .44, y - L * .1, x + L * .44, y + L * .06, "#d99a5b", r=L * .07, **F)
        for a, b in ((-.12, .25), (.12, .42), (0, .64)):
            c.oval(x + a * L, y + b * L, L * .075, L * .075, RED, **F)


def cookie(c, x, y, r):
    c.oval(x, y, r, r, "#d9a05b", **F)
    for a, b in ((-.4, -.3), (.3, -.45), (.05, .1), (-.35, .4), (.48, .3)):
        c.oval(x + a * r, y + b * r, r * .15, r * .13, "#6d4429", **F)


def bread(c, x, by, w, color="#d9974f"):
    c.shape([(x - w * .5, by), (x - w * .52, by - w * .24), (x - w * .3, by - w * .4), (x + w * .3, by - w * .4), (x + w * .52, by - w * .24), (x + w * .5, by)], color, **F)
    for a in (-.24, 0, .24):
        c.tube([(x + a * w - w * .05, by - w * .3), (x + a * w + w * .05, by - w * .16)], w * .022, w * .022, mix(color, WHITE, .45), **F)


def burger(c, x, by, w):
    c.rrect(x - w * .46, by - w * .16, x + w * .46, by, "#d9974f", r=w * .07, **F)
    c.rrect(x - w * .5, by - w * .3, x + w * .5, by - w * .15, "#6d4429", r=w * .07, **F)
    c.rrect(x - w * .5, by - w * .36, x + w * .5, by - w * .28, YELLOW, r=3, **F)
    for i in range(6):
        c.oval(x - w * .42 + i * w * .168, by - w * .38, w * .1, w * .045, GREEN, **F)
    c.poly(ellipse_pts(x, by - w * .4, w * .48, w * .34, 30, 180, 360), "#d9974f", **F)
    for a, b in ((-.22, .52), (0, .62), (.2, .54), (-.08, .5), (.1, .5)):
        c.oval(x + a * w, by - w * b, w * .025, w * .016, "#fbe9c4", **F)


def apple(c, x, y, r, color=RED):
    c.shape(None, color, m=union(c.mask(ellipse_pts(x - r * .3, y, r * .72, r * .86)), c.mask(ellipse_pts(x + r * .3, y, r * .72, r * .86))), **F)
    seg(c, x, y - r * .7, x + r * .14, y - r * 1.2, BROWN, max(3, r * .13))
    leaf(c, x + r * .1, y - r * .95, r * .7, -25)


def bottle(c, x, by, h, color=GREEN, label=WHITE):
    w = h * .16
    c.rrect(x - w * .36, by - h, x + w * .36, by - h * .6, color, r=4, **F)
    c.rrect(x - w * .42, by - h * 1.02, x + w * .42, by - h * .93, tint(color, .3), r=3, **F)
    c.shape([(x - w * .36, by - h * .76), (x + w * .36, by - h * .76), (x + w, by - h * .56), (x + w, by - h * .3), (x - w, by - h * .3), (x - w, by - h * .56)], color, **F)
    c.rrect(x - w, by - h * .56, x + w, by, color, r=w * .3, **F)
    if label:
        c.rrect(x - w, by - h * .44, x + w, by - h * .18, label, r=2, **F)


def glass(c, x, by, h, fill=.7, color="#f7c948", straw=False, w=None):
    w = w or h * .3
    k = lambda t: w * (.78 + .22 * t)
    c.poly([(x - k(1), by - h), (x + k(1), by - h), (x + k(0), by), (x - k(0), by)], "#dcebf8", **F)
    if fill:
        c.poly([(x - k(fill) + 4, by - h * fill), (x + k(fill) - 4, by - h * fill), (x + k(0) - 4, by - 5), (x - k(0) + 4, by - 5)], color, **F)
    if straw:
        seg(c, x + w * .1, by - h * .2, x + w * .6, by - h * 1.3, RED, 6)


def bowl(c, x, by, w, color=BLUE, food=None):
    if food:
        c.poly(ellipse_pts(x, by - w * .3, w * .44, w * .16, 30, 180, 360), food, **F)
    c.poly(ellipse_pts(x, by - w * .32, w / 2, w * .3, 30, 0, 180), color, **F)
    c.rrect(x - w * .18, by - w * .05, x + w * .18, by, tint(color, .15), r=3, **F)


def coin(c, x, y, r, color=GOLD, text="$"):
    c.oval(x, y, r, r, tint(color, .16), **F)
    c.oval(x, y, r * .82, r * .82, color, **F)
    c.text((x, y), text, r * 1.15, color=tint(color, .42))


def coins(c, x, by, n=5, r=30, color=GOLD, gap=None):
    """Chồng xu."""
    g = gap or r * .34
    for i in range(n):
        y = by - r * .2 - i * g
        c.oval(x, y, r, r * .28, tint(color, .24), **F)
        c.poly(rect_pts(x - r, y - g * .75, x + r, y), tint(color, .24), **F)
        c.oval(x, y - g * .75, r, r * .28, color if i < n - 1 else mix(color, WHITE, .2), **F)
    return by - r * .2 - (n - 1) * g - g


def bill(c, x, y, w, deg=0, color="#7cc28a", text="$"):
    h = w * .48
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=4, **F)
        c.stroke(rect_pts(x - w * .44, y - h * .38, x + w * .44, y + h * .38), mix(color, WHITE, .5), w=max(2, w * .018), closed=True)
        c.oval(x, y, h * .28, h * .28, mix(color, WHITE, .55), **F)
        px, py = c.T([(x, y)])[0]
    c.text((px, py), text, h * .44, color=tint(color, .45), angle=-deg)


def card(c, x, y, w, color=NAVY, deg=0):
    h = w * .62
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=w * .06, **F)
        c.poly(rect_pts(x - w / 2, y - h * .3, x + w / 2, y - h * .12), tint(color, .35), **F)
        c.rrect(x - w * .4, y + h * .02, x - w * .2, y + h * .2, GOLD, r=3, **F)
        for i in range(3):
            seg(c, x - w * .4 + i * w * .22, y + h * .34, x - w * .26 + i * w * .22, y + h * .34, mix(color, WHITE, .6), w * .035)


def tag(c, x, y, text, color=RED, size=34, deg=0):
    """Nhãn giá, lỗ xỏ bên trái."""
    w = len(text) * size * .64 + size * 1.5
    h = size * 1.8
    with turn(c, x, y, deg):
        c.poly([(x - w / 2, y), (x - w / 2 + h * .36, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2 + h * .36, y + h / 2)], color, **F)
        c.oval(x - w / 2 + h * .34, y, h * .09, h * .09, WHITE, **F)
        px, py = c.T([(x + h * .16, y)])[0]
    c.text((px, py), text, size, color=WHITE, angle=-deg)


def receipt(c, x, y, w, h, rows=(), total=None, head_=None, size=None, hl=None):
    """Hoá đơn: rows = [(chữ, giá)], total = chữ cuối, hl = chỉ số dòng khoanh đỏ."""
    x0, x1, y0, y1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    n = 9
    z = [(x1 - i * w / n, y1 + (0 if i % 2 == 0 else 10)) for i in range(n + 1)]
    c.poly([(x0, y0), (x1, y0)] + z, "#fbfcff", **F)
    c.stroke([(x0, y0), (x1, y0)] + z, LINE, w=2.4, closed=True)
    s = size or min(w * .1, h / (len(rows) + 3.4) * .62)
    y_ = y0 + s * 1.5
    if head_:
        c.text((x, y_), head_, s * 1.15, color=NAVY)
        y_ += s * 1.9
    g = (y1 - s * (2.6 if total else .8) - y_) / max(1, len(rows))
    for i, (a, b) in enumerate(rows):
        yy = y_ + i * g + s * .4
        c.text((x0 + w * .1, yy), a, s, color="#59607e", anchor="lm")
        c.text((x1 - w * .1, yy), b, s, color="#59607e", anchor="rm")
        if hl == i:
            c.stroke(ellipse_pts(x, yy, w * .46, s * .95, 40), RED, w=5, closed=True)
    if total:
        seg(c, x0 + w * .08, y1 - s * 2.5, x1 - w * .08, y1 - s * 2.5, NAVY, 3)
        c.text((x0 + w * .1, y1 - s * 1.35), "TOTAL", s * 1.05, color=NAVY, anchor="lm")
        c.text((x1 - w * .1, y1 - s * 1.35), total, s * 1.15, color=RED, anchor="rm")


def pig(c, x, by, w, color=PINK):
    for a in (-.22, .2):
        c.rrect(x + a * w - w * .055, by - w * .2, x + a * w + w * .055, by, tint(color, .16), r=5, **F)
    c.oval(x, by - w * .36, w * .4, w * .29, color, **F)
    c.oval(x + w * .36, by - w * .36, w * .1, w * .11, tint(color, .12), **F)
    for s in (-1, 1):
        c.oval(x + w * .36 + s * w * .03, by - w * .36, w * .014, w * .024, tint(color, .5), **F)
    c.poly([(x + w * .1, by - w * .62), (x + w * .24, by - w * .72), (x + w * .26, by - w * .54)], tint(color, .16), **F)
    c.oval(x + w * .22, by - w * .44, w * .022, w * .028, DARK, **F)
    c.stroke(ellipse_pts(x - w * .43, by - w * .42, w * .05, w * .05, 20, 40, 330), tint(color, .16), w=w * .025)
    c.rrect(x - w * .12, by - w * .645, x + w * .06, by - w * .615, tint(color, .5), r=3, **F)


def sack(c, x, by, h, color="#c9a06a", text="$"):
    c.shape([(x - h * .12, by - h * .74), (x + h * .12, by - h * .74), (x + h * .4, by - h * .36), (x + h * .36, by), (x - h * .36, by), (x - h * .4, by - h * .36)], color, **F)
    c.poly([(x - h * .16, by - h), (x + h * .16, by - h), (x + h * .1, by - h * .74), (x - h * .1, by - h * .74)], color, **F)
    c.rrect(x - h * .14, by - h * .8, x + h * .14, by - h * .72, tint(color, .3), r=4, **F)
    c.text((x, by - h * .34), text, h * .4, color=tint(color, .5))


# ================================================================ đồ vật khác
def gift(c, x, by, w, color=RED, rib=YELLOW, h=None):
    h = h or w * .8
    c.rrect(x - w * .46, by - h * .72, x + w * .46, by, color, r=5, **F)
    c.poly(rect_pts(x - w * .07, by - h * .72, x + w * .07, by), rib, **F)
    c.rrect(x - w / 2, by - h * .8, x + w / 2, by - h * .56, tint(color, .12), r=5, **F)
    c.poly(rect_pts(x - w * .07, by - h * .8, x + w * .07, by - h * .56), rib, **F)
    for s in (-1, 1):
        c.stroke(ellipse_pts(x + s * w * .13, by - h * .9, w * .12, h * .1, 24, rot=-s * 22), rib, w=w * .06, closed=True)


def balloon(c, x, y, r, color=RED, L=None):
    c.stroke([(x, y + r * 1.2), (x + r * .2, y + r * 1.9), (x - r * .15, y + r * 2.5), (x, y + (L or r * 3.2))], "#9aa5c0", w=2.4, smooth=True)
    c.oval(x, y, r, r * 1.16, color, **F)
    c.poly([(x, y + r * 1.1), (x - r * .16, y + r * 1.32), (x + r * .16, y + r * 1.32)], color, **F)
    c.oval(x - r * .35, y - r * .45, r * .16, r * .26, mix(color, WHITE, .5), angle=25, **F)


def box(c, x, by, w, h, color="#d9a566", open_=False, label=None, tape=True):
    if open_:
        c.poly([(x - w / 2, by - h), (x + w / 2, by - h), (x + w * .38, by - h - w * .1), (x - w * .38, by - h - w * .1)], tint(color, .35), **F)
        for s in (-1, 1):
            c.poly([(x + s * w / 2, by - h), (x + s * w * .72, by - h - w * .12), (x + s * w * .6, by - h - w * .22), (x + s * w * .38, by - h - w * .1)], mix(color, WHITE, .2), **F)
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=4, **F)
    if tape and not open_:
        c.poly(rect_pts(x - w * .09, by - h, x + w * .09, by - h * .62), mix(color, WHITE, .5), **F)
    if label:
        c.text((x, by - h * .32), label, min(h * .24, w * 1.4 / len(label)), color=tint(color, .6))


def luggage(c, x, by, h, color=RED, top=None):
    """Va li kéo; top = độ cao tay kéo (đặt bằng y của bàn tay để tay cầm đúng)."""
    w, t = h * .62, by - h if top is None else top
    c.stroke([(x - w * .24, by - h * .74), (x - w * .24, t), (x + w * .24, t), (x + w * .24, by - h * .74)], STEEL, w=h * .04)
    for s in (-1, 1):
        c.oval(x + s * w * .34, by - h * .03, h * .04, h * .04, DARK, **F)
    c.rrect(x - w / 2, by - h * .76, x + w / 2, by - h * .05, color, r=h * .07, **F)
    for a in (-.24, 0, .24):
        seg(c, x + a * w, by - h * .68, x + a * w, by - h * .13, tint(color, .16), h * .026)


def backpack(c, x, by, h, color=ORANGE):
    w = h * .72
    c.stroke(ellipse_pts(x, by - h * .92, w * .16, h * .09, 20, 180, 360), tint(color, .3), w=h * .05)
    c.shape([(x - w * .42, by - h * .5), (x - w * .34, by - h * .88), (x, by - h * .96), (x + w * .34, by - h * .88), (x + w * .42, by - h * .5), (x + w * .44, by), (x - w * .44, by)], color, **F)
    c.rrect(x - w * .32, by - h * .4, x + w * .32, by - h * .06, tint(color, .14), r=h * .06, **F)
    seg(c, x - w * .26, by - h * .56, x + w * .26, by - h * .56, tint(color, .3), h * .03)


def bag(c, x, by, w, h, color=BLUE, icon=None):
    """Túi mua sắm giấy."""
    c.stroke(ellipse_pts(x, by - h, w * .2, h * .2, 20, 180, 360), tint(color, .35), w=max(3, w * .04))
    c.poly([(x - w * .44, by - h), (x + w * .44, by - h), (x + w / 2, by), (x - w / 2, by)], color, **F)
    c.poly([(x + w * .28, by - h), (x + w * .44, by - h), (x + w / 2, by), (x + w * .32, by)], tint(color, .13), **F)
    if icon == "heart":
        heart(c, x - w * .06, by - h * .45, w * .17, WHITE)


def ticket(c, x, y, w, deg=0, color=YELLOW, text="TICKET"):
    h = w * .46
    with turn(c, x, y, deg):
        m = c.mask(rect_pts(x - w / 2, y - h / 2, x + w / 2, y + h / 2), False)
        for s in (-1, 1):
            m = ImageChops.subtract(m, c.mask(ellipse_pts(x + s * w / 2, y, h * .17, h * .17), False))
        c.shape(None, color, m=m, **F)
        for i in range(5):
            seg(c, x + w * .24, y - h * .4 + i * h * .18, x + w * .24, y - h * .32 + i * h * .18, tint(color, .3), 4)
        px, py = c.T([(x - w * .1, y)])[0]
    if text:
        c.text((px, py), text, min(h * .34, w * .95 / len(text)), color=tint(color, .55), angle=-deg)


def cert(c, x, y, w, deg=0, ribbon=RED, title=None):
    h = w * .72
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, GOLD, r=6, **F)
        c.poly(rect_pts(x - w * .455, y - h * .435, x + w * .455, y + h * .435), "#fffdf4", **F)
        c.rrect(x - w * .22, y - h * .3, x + w * .22, y - h * .2, NAVY, r=4, **F)
        for i, k in enumerate((.32, .36, .24)):
            seg(c, x - w * k, y - h * .06 + i * h * .12, x + w * k, y - h * .06 + i * h * .12, GREY, w * .02)
        for s in (-1, 1):
            c.poly([(x + w * .28, y + h * .28), (x + w * (.28 + s * .07), y + h * .5), (x + w * (.28 + s * .01), y + h * .46)], tint(ribbon, .2), **F)
        c.oval(x + w * .28, y + h * .27, w * .065, w * .065, ribbon, **F)


def mapp(c, x, y, w, h, deg=0, route=True, pins=((.3, -.1),), start=(-.36, .3)):
    """Bản đồ gấp; route từ start tới pin đầu tiên (toạ độ theo tỉ lệ khung)."""
    with turn(c, x, y, deg):
        for i in range(3):
            a, b = x - w / 2 + i * w / 3, x - w / 2 + (i + 1) * w / 3
            o = h * .06
            q = (o, 0) if i % 2 == 0 else (0, o)
            c.poly([(a, y - h / 2 + q[0]), (b, y - h / 2 + q[1]), (b, y + h / 2 + q[1]), (a, y + h / 2 + q[0])], "#dff0d3" if i % 2 == 0 else "#cde6be", **F)
        c.stroke([(x - w * .5, y - h * .1), (x - w * .2, y - h * .2), (x + w * .1, y + h * .06), (x + w * .5, y - h * .06)], "#9fd0ee", w=w * .05, smooth=True)
        c.stroke([(x - w * .12, y - h * .46), (x - w * .05, y + h * .1), (x + w * .16, y + h * .5)], WHITE, w=w * .035, smooth=True)
        if route:
            p = pins[0]
            leader(c, [(x + start[0] * w, y + start[1] * h), (x - w * .05, y + h * .16), (x + p[0] * w, y + p[1] * h - 2)], RED, w=max(4, w * .018), head=2, dashed=True)
            c.oval(x + start[0] * w, y + start[1] * h, w * .025, w * .025, NAVY, **F)
        for a, b in pins:
            pin(c, x + a * w, y + b * h, h * .28)


def mic(c, x, y, h, deg=0, color=DARK):
    """Micro cầm tay, đầu ở trên."""
    with turn(c, x, y, deg):
        c.poly([(x - h * .09, y - h * .2), (x + h * .09, y - h * .2), (x + h * .055, y + h * .5), (x - h * .055, y + h * .5)], color, **F)
        c.oval(x, y - h * .32, h * .16, h * .18, STEEL, **F)
        c.rrect(x - h * .13, y - h * .2, x + h * .13, y - h * .13, GREY, r=3, **F)


def micstand(c, x, by, h):
    c.oval(x, by, h * .14, h * .025, DARK, **F)
    seg(c, x, by, x, by - h * .9, DARK, 6)
    mic(c, x + 5, by - h * .92, h * .2, 18)


def lectern(c, x, by, w, h, color=WOOD, mic_=True):
    if mic_:
        c.stroke([(x + w * .2, by - h), (x + w * .16, by - h - w * .2), (x + w * .04, by - h - w * .3)], DARK, w=4, smooth=True)
        c.oval(x + w * .02, by - h - w * .32, w * .05, w * .06, DARK, **F)
    c.poly([(x - w * .38, by - h * .9), (x + w * .38, by - h * .9), (x + w * .3, by), (x - w * .3, by)], tint(color, .1), **F)
    c.rrect(x - w / 2, by - h, x + w / 2, by - h * .86, color, r=6, **F)
    c.rrect(x - w * .4, by - h * .07, x + w * .4, by, tint(color, .25), r=4, **F)
    star(c, x, by - h * .48, w * .12, GOLD)


def camera(c, x, y, w, color=DARK, flash=False):
    h = w * .64
    c.rrect(x - w * .22, y - h * .68, x + w * .1, y - h * .4, tint(color, -.0) if False else mix(color, WHITE, .15), r=6, **F)
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=w * .08, **F)
    c.poly(rect_pts(x - w / 2, y - h * .1, x + w / 2, y + h * .2), mix(color, WHITE, .18), **F)
    c.oval(x, y + h * .04, h * .4, h * .4, GREY, **F)
    c.oval(x, y + h * .04, h * .31, h * .31, "#4b6fa8", **F)
    c.oval(x - h * .09, y - h * .06, h * .09, h * .09, GLASS, **F)
    c.rrect(x + w * .28, y - h * .42, x + w * .42, y - h * .26, YELLOW if flash else GREY, r=3, **F)
    if flash:
        sparkle(c, x + w * .36, y - h * .4, w * .3, "#fff0a8")


def tripod(c, x, y, by):
    for d in (-1, 0, 1):
        seg(c, x, y, x + d * (by - y) * .3, by, DARK, 6)


def reel(c, x, y, r, color=DARK):
    c.oval(x, y, r, r, color, **F)
    for k in range(5):
        a = math.radians(-90 + k * 72)
        c.oval(x + r * .56 * math.cos(a), y + r * .56 * math.sin(a), r * .23, r * .23, WHITE, **F)
    c.oval(x, y, r * .13, r * .13, WHITE, **F)


def clapper(c, x, y, w, deg=0):
    h = w * .7
    with turn(c, x, y, deg):
        c.rrect(x - w / 2, y - h * .28, x + w / 2, y + h / 2, DARK, r=6, **F)
        for i in range(2):
            seg(c, x - w * .4, y + h * (.08 + i * .2), x + w * .4, y + h * (.08 + i * .2), "#6c6a86", 3)
        for t in (0, -14):
            q = lambda p: rot(p, x - w / 2, y - h * .28, t)
            y0 = y - h * (.28 if t == 0 else .44)
            c.poly(q(rect_pts(x - w / 2, y0, x + w / 2, y0 + h * .16)), DARK, **F)
            for i in range(5):
                a = x - w * .44 + i * w * .2
                c.poly(q([(a, y0), (a + w * .1, y0), (a + w * .06, y0 + h * .16), (a - w * .04, y0 + h * .16)]), WHITE, **F)


def popcorn(c, x, by, h):
    w = h * .36
    for a, b, r in ((-.7, 1, .2), (-.2, 1.1, .24), (.35, 1.08, .22), (.75, .98, .19), (0, .98, .24)):
        c.oval(x + a * w, by - h * b * .92, h * r * .62, h * r * .55, "#fdf0c0", **F)
    c.poly([(x - w, by - h * .84), (x + w, by - h * .84), (x + w * .74, by), (x - w * .74, by)], RED, **F)
    for a in (-.62, 0, .62):
        c.poly([(x + a * w - w * .16, by - h * .84), (x + a * w + w * .16, by - h * .84), (x + a * w * .76 + w * .12, by), (x + a * w * .76 - w * .12, by)], "#fff4ee", **F)


def guitar(c, x, y, L, deg=-35, color=ORANGE):
    with turn(c, x, y, deg):
        c.poly(rect_pts(x + L * .1, y - L * .03, x + L * .72, y + L * .03), BROWN, **F)
        c.rrect(x + L * .7, y - L * .05, x + L * .84, y + L * .05, tint(BROWN, .3), r=4, **F)
        c.shape(None, color, m=union(c.mask(ellipse_pts(x - L * .16, y, L * .2, L * .2)), c.mask(ellipse_pts(x + L * .06, y, L * .14, L * .15))), **F)
        c.oval(x - L * .02, y, L * .065, L * .065, "#5d3719", **F)
        c.rrect(x - L * .24, y - L * .07, x - L * .21, y + L * .07, "#5d3719", r=2, **F)
        for o in (-.014, .014):
            c.line([(x - L * .22, y + o * L), (x + L * .74, y + o * L)], "#f3e3c8", w=1.8, smooth=False)


def strum(c, name, x, y, h, face="happy", color=ORANGE, flip=1, k=.58, look=None, strap=DARK, **kw):
    """Người đang chơi ghi-ta: tay gảy trên thùng đàn, tay kia giữ cần. flip = -1: cần đàn hướng sang trái."""
    def inst(f):
        u, X = f["u"], f["x"]
        c.line([(X + 6.4 * u * flip, f["sy"] + .6 * u), (X - 9 * u * flip, f["sy"] + 21 * u)], strap, w=1.5 * u, smooth=False)
        guitar(c, X - 3 * u * flip, f["sy"] + 24 * u, k * h, -30 if flip > 0 else -150, color)
    a, b = (-3.6, 19.4, "grip", 24 if flip > 0 else 156), (15, 9, "grip", -64 if flip > 0 else -116, -flip)
    return who(c, name, x, y, h, *((a, b) if flip > 0 else (b, a)), face, look=.5 * flip if look is None else look, after_torso=inst, **kw)


def rocket(c, x, y, h, deg=0, fire=True):
    """Tên lửa tâm (x, y), mũi lên trên khi deg = 0."""
    with turn(c, x, y, deg):
        if fire:
            c.shape([(x - h * .11, y + h * .32), (x + h * .11, y + h * .32), (x + h * .07, y + h * .54), (x, y + h * .72), (x - h * .07, y + h * .54)], ORANGE, **F)
            c.shape([(x - h * .05, y + h * .32), (x + h * .05, y + h * .32), (x, y + h * .54)], YELLOW, **F)
        for s in (-1, 1):
            c.poly([(x + s * h * .13, y + h * .06), (x + s * h * .27, y + h * .34), (x + s * h * .1, y + h * .3)], RED, **F)
        c.shape([(x, y - h * .52), (x + h * .13, y - h * .3), (x + h * .165, y), (x + h * .12, y + h * .32), (x - h * .12, y + h * .32), (x - h * .165, y), (x - h * .13, y - h * .3)], "#e6ecf7", **F)
        c.poly(ellipse_pts(x, y - h * .27, h * .135, h * .25, 24, 180, 360), RED, **F)
        c.oval(x, y - h * .1, h * .075, h * .075, NAVY, **F)
        c.oval(x, y - h * .1, h * .05, h * .05, "#7fc0ee", **F)


def robot(c, x, by, h, color="#9db4e0", face="smile", arm=0):
    u = h / 100
    R = lambda a, b, a2, b2, col, r=4: c.rrect(x + a * u, by - b * u, x + a2 * u, by - b2 * u, col, r=r * u, **F)
    for s in (-1, 1):
        R(s * 12 - 5, 20, s * 12 + 5, 0, tint(color, .25))
        c.tube([(x + s * 26 * u, by - 56 * u), (x + s * 38 * u, by - (48 if s < 0 or not arm else 62) * u), (x + s * 40 * u, by - (34 if s < 0 or not arm else 80) * u)], 4 * u, 4 * u, tint(color, .2), **F)
        c.oval(x + s * 40 * u, by - (32 if s < 0 or not arm else 82) * u, 5.4 * u, 5.4 * u, tint(color, .35), **F)
    R(-25, 62, 25, 16, color, 7)
    R(-14, 52, 14, 30, mix(color, WHITE, .55), 4)
    heart(c, x, by - 41 * u, 6 * u)
    seg(c, x, by - 96 * u, x, by - 104 * u, tint(color, .3), 2.4 * u)
    c.oval(x, by - 105 * u, 3 * u, 3 * u, RED, **F)
    R(-21, 96, 21, 66, mix(color, WHITE, .25), 9)
    for s in (-1, 1):
        c.oval(x + s * 9 * u, by - 83 * u, 4 * u, 4 * u, NAVY, **F)
        c.oval(x + s * 9 * u + 1.2 * u, by - 84.2 * u, 1.3 * u, 1.3 * u, WHITE, **F)
    c.line([(x - 7 * u, by - 74 * u), (x, by - (71 if face == "smile" else 74) * u), (x + 7 * u, by - 74 * u)], NAVY, w=1.8 * u)


def ladder(c, x, by, h, w=60, lean=0, color=WOOD):
    a, b = (x - w / 2, by), (x + w / 2, by)
    a2, b2 = (x - w / 2 + lean, by - h), (x + w / 2 + lean, by - h)
    for i in range(1, int(h // 40) + 1):
        t = i * 40 / h - .06
        seg(c, *lerp(a, a2, t), *lerp(b, b2, t), tint(color, .14), 8)
    seg(c, *a, *a2, color, 11)
    seg(c, *b, *b2, color, 11)


def crane(c, x, by, h, w=None, load=None, color=YELLOW, d=1):
    """Cần cẩu tháp; trả về điểm móc. load(x, y) vẽ vật đang treo."""
    w = w or h * .7
    s = h * .05
    for i in range(int(h / (2 * s))):
        y = by - i * 2 * s
        c.line([(x - s, y), (x + s, y - 2 * s)], tint(color, .2), w=4, smooth=False)
    for a in (-s, s):
        seg(c, x + a, by, x + a, by - h, color, 7)
    top = by - h
    c.poly(rect_pts(min(x - d * w * .3, x + d * w), top - s * .5, max(x - d * w * .3, x + d * w), top + s * .5), color, **F)
    c.poly([(x - s, top), (x + s, top), (x, top - h * .14)], tint(color, .12), **F)
    c.stroke([(x - d * w * .28, top), (x, top - h * .13), (x + d * w * .9, top)], tint(color, .3), w=3)
    c.rrect(x - d * w * .3 - 16, top + s * .3, x - d * w * .3 + 16, top + s * 2, STEEL, r=3, **F)
    c.rrect(x + d * s - s, top + s * .4, x + d * s + s * 1.4, top + s * 2.4, GLASS, r=4, **F)
    hx, hy = x + d * w * .72, top + h * .3
    seg(c, hx, top + s * .4, hx, hy, DARK, 3)
    if load:
        load(hx, hy)
    return hx, hy


def hammer(c, x, y, L, deg=0):
    """Búa: tay cầm từ (x, y) hướng deg, đầu búa ở cuối."""
    with turn(c, x, y, deg):
        c.rrect(x, y - L * .045, x + L * .86, y + L * .045, WOOD, r=4, **F)
        c.rrect(x + L * .76, y - L * .22, x + L * .94, y + L * .16, STEEL, r=5, **F)
        c.rrect(x + L * .73, y + L * .13, x + L * .97, y + L * .24, tint(STEEL, .2), r=3, **F)


def wrench(c, x, y, L, deg=0, color=STEEL):
    with turn(c, x, y, deg):
        c.rrect(x, y - L * .05, x + L * .8, y + L * .05, color, r=5, **F)
        for q in (x, x + L * .86):
            e = c.mask(ellipse_pts(q, y, L * .15, L * .15), False)
            cut = c.mask(rect_pts(q + (L * .02 if q > x else -L * .2), y - L * .055, q + (L * .2 if q > x else -L * .02), y + L * .055), False)
            c.shape(None, color, m=ImageChops.subtract(e, cut), **F)


def brush(c, x, y, L, deg=0, color=BLUE, wide=True):
    """Cọ sơn: đầu cọ dính màu ở (x, y), cán về hướng deg."""
    with turn(c, x, y, deg):
        w = L * (.13 if wide else .05)
        c.poly([(x, y - w * .8), (x + L * .26, y - w), (x + L * .26, y + w), (x, y + w * .8)], color, **F)
        c.poly(rect_pts(x + L * .24, y - w * 1.05, x + L * .36, y + w * 1.05), GREY, **F)
        c.shape([(x + L * .36, y - w), (x + L * .5, y - w * .4), (x + L, y - w * .42), (x + L, y + w * .42), (x + L * .5, y + w * .4), (x + L * .36, y + w)], BROWN, **F)


def roller(c, x, y, L, deg=0, color=BLUE):
    with turn(c, x, y, deg):
        c.stroke([(x + L * .2, y), (x + L * .3, y), (x + L * .3, y + L * .28), (x, y + L * .28), (x, y + L * .5)], STEEL, w=L * .045)
        c.rrect(x - L * .3, y - L * .1, x + L * .24, y + L * .1, color, r=6, **F)
        c.rrect(x - L * .05, y + L * .46, x + L * .05, y + L, BROWN, r=5, **F)


def broom(c, x, by, h, deg=0, color=ORANGE):
    with turn(c, x, by, deg):
        seg(c, x, by - h * .2, x, by - h, BROWN, h * .035)
        c.poly([(x - h * .06, by - h * .24), (x + h * .06, by - h * .24), (x + h * .15, by), (x - h * .15, by)], color, **F)
        for a in (-.07, 0, .07):
            seg(c, x + a * h * .7, by - h * .16, x + a * h * 1.4, by - h * .02, tint(color, .2), 3)


def mop(c, x, by, h, deg=0):
    with turn(c, x, by, deg):
        seg(c, x, by - h * .1, x, by - h, WOOD, h * .035)
        for a in (-.12, -.06, 0, .06, .12):
            c.tube([(x + a * h * .35, by - h * .13), (x + a * h, by - h * .01)], h * .026, h * .03, "#dfe8f6", **F)
        c.rrect(x - h * .07, by - h * .17, x + h * .07, by - h * .11, BLUE, r=4, **F)


def bucket(c, x, by, h, color=BLUE, fill=None):
    w = h * .5
    c.stroke(ellipse_pts(x, by - h, w * .95, h * .5, 24, 180, 360), STEEL, w=4)
    c.poly([(x - w, by - h), (x + w, by - h), (x + w * .74, by), (x - w * .74, by)], color, **F)
    c.oval(x, by - h, w, h * .12, fill or tint(color, .3), **F)


def toolbox(c, x, by, w, color=RED):
    h = w * .42
    c.stroke([(x - w * .16, by - h), (x - w * .16, by - h * 1.3), (x + w * .16, by - h * 1.3), (x + w * .16, by - h)], DARK, w=w * .05)
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=6, **F)
    c.poly(rect_pts(x - w / 2, by - h * .7, x + w / 2, by - h * .6), tint(color, .25), **F)
    for s in (-1, 1):
        c.rrect(x + s * w * .28 - w * .05, by - h * .76, x + s * w * .28 + w * .05, by - h * .48, GREY, r=3, **F)


def shovel(c, x, y, L, deg=60):
    """Xẻng: tay cầm ở (x, y), lưỡi ở cuối hướng deg."""
    with turn(c, x, y, deg):
        c.rrect(x - L * .03, y - L * .07, x + L * .03, y + L * .07, RED, r=4, **F)
        seg(c, x, y, x + L * .74, y, WOOD, L * .045)
        c.shape([(x + L * .7, y - L * .1), (x + L * .88, y - L * .1), (x + L, y), (x + L * .88, y + L * .1), (x + L * .7, y + L * .1)], STEEL, **F)


def wcan(c, x, y, s, color=GREEN, d=1, water=0):
    """Bình tưới tâm (x, y), vòi phía d; water = độ dài tia nước (bội số của s)."""
    P = lambda a, b: (x + d * a * s, y + b * s)
    if water:
        for i in range(4):
            c.tube([P(1.42 + i * .09, -.5), P(1.5 + i * .16, -.5 + water)], 2, 2, "#7fc0ee", **F)
    c.stroke([P(-.5, .3), P(-1.05, .1), P(-.9, -.5), P(-.4, -.5)], tint(color, .2), w=s * .13, smooth=True)
    c.tube([P(.4, .3), P(1.3, -.5)], s * .13, s * .09, tint(color, .12), **F)
    c.poly([P(1.14, -.6), P(1.5, -.76), P(1.62, -.42), P(1.36, -.3)], tint(color, .3), **F)
    c.poly([P(-.52, -.5), P(.52, -.5), P(.62, .6), P(-.62, .6)], color, **F)


def easel(c, x, by, w, h, color=BROWN):
    """Giá vẽ; trả về khung tranh trống (x0, y0, x1, y1)."""
    seg(c, x, by - h, x, by - h * .1, tint(color, .2), 9)
    for s in (-1, 1):
        seg(c, x + s * w * .1, by - h * .98, x + s * w * .46, by, color, 11)
    r = (x - w / 2, by - h * .92, x + w / 2, by - h * .34)
    box_(c, *r, WHITE, r=3)
    c.rrect(x - w * .56, by - h * .34, x + w * .56, by - h * .3, color, r=4, **F)
    return r


def palette(c, x, y, w, deg=0):
    with turn(c, x, y, deg):
        m = ImageChops.subtract(c.mask(ellipse_pts(x, y, w / 2, w * .36), False), c.mask(ellipse_pts(x + w * .2, y + w * .16, w * .07, w * .06), False))
        c.shape(None, "#e0b070", m=m, **F)
        for a, b, col in ((-.3, .02, RED), (-.18, -.17, YELLOW), (.04, -.22, BLUE), (.26, -.12, GREEN), (-.16, .2, PURPLE)):
            c.oval(x + a * w, y + b * w, w * .065, w * .055, col, **F)


def umbrella(c, x, y, r, color=RED, L=None, deg=0):
    """Ô mở, đỉnh tán ở (x, y - r*.62), cán dài L xuống dưới (x, y + L)."""
    with turn(c, x, y, deg):
        L = L or r
        c.stroke([(x, y - r * .5), (x, y + L * .86), (x + r * .06, y + L), (x + r * .16, y + L * .96)], BROWN, w=max(5, r * .06))
        c.poly(ellipse_pts(x, y, r, r * .62, 40, 180, 360) + [p for i in range(4) for p in ellipse_pts(x + r - r * .25 - i * r * .5, y, r * .25, r * .09, 10, 360, 180)], color, **F)
        c.poly(ellipse_pts(x, y, r * .5, r * .62, 30, 180, 360) + ellipse_pts(x + r * .25, y, r * .25, r * .09, 10, 0, -180) + ellipse_pts(x - r * .25, y, r * .25, r * .09, 10, 0, -180), mix(color, WHITE, .2), **F)
        seg(c, x, y - r * .6, x, y - r * .7, BROWN, 5)


def binoculars(c, x, y, w, color=DARK):
    for s in (-1, 1):
        c.rrect(x + s * w * .26 - w * .19, y - w * .16, x + s * w * .26 + w * .19, y + w * .2, color, r=w * .07, **F)
        c.oval(x + s * w * .26, y + w * .02, w * .13, w * .13, "#7fc0ee", **F)
    c.rrect(x - w * .1, y - w * .06, x + w * .1, y + w * .08, mix(color, WHITE, .2), r=3, **F)


def scope(c, x, y, L, deg=-20):
    """Kính viễn vọng: mắt nhìn ở (x, y), ống hướng deg."""
    with turn(c, x, y, deg):
        c.rrect(x, y - L * .06, x + L * .36, y + L * .06, BROWN, r=4, **F)
        c.rrect(x + L * .32, y - L * .085, x + L * .72, y + L * .085, GOLD, r=4, **F)
        c.rrect(x + L * .68, y - L * .11, x + L, y + L * .11, BROWN, r=5, **F)


def fish(c, x, y, L, color=ORANGE, d=1):
    P = lambda a, b: (x + d * a * L, y + b * L)
    c.poly([P(-.3, 0), P(-.54, -.2), P(-.48, 0), P(-.54, .2)], tint(color, .14), **F)
    c.shape([P(-.36, 0), P(-.1, -.2), P(.22, -.18), P(.44, 0), P(.22, .18), P(-.1, .2)], color, **F)
    c.poly([P(-.04, -.18), P(.1, -.3), P(.16, -.17)], tint(color, .14), **F)
    c.oval(*P(.27, -.05), L * .035, L * .04, DARK, **F)
    c.line([P(.14, -.12), P(.1, 0), P(.14, .12)], tint(color, .2), w=max(2, L * .02))


def bird(c, x, y, s, color=BLUE, d=1):
    P = lambda a, b: (x + d * a * s, y + b * s)
    c.poly([P(-.7, .1), P(-1.2, -.06), P(-1.14, .26)], tint(color, .2), **F)
    c.shape([P(-.8, .1), P(-.3, -.3), P(.2, -.4), P(.5, -.1), P(.2, .4), P(-.3, .42)], color, **F)
    c.oval(*P(.42, -.42), s * .34, s * .32, color, **F)
    c.poly([P(.72, -.5), P(1.04, -.38), P(.72, -.28)], ORANGE, **F)
    c.oval(*P(.52, -.48), s * .055, s * .065, DARK, **F)
    c.shape([P(-.42, -.1), P(.12, -.16), P(.06, .16), P(-.3, .22)], tint(color, .2), **F)


def dog(c, x, by, h, color="#d99a5b", d=1, tail=True, happy=True):
    """Chó ngồi nhìn về phía d."""
    P = lambda a, b: (x + d * a * h, by - b * h)
    if tail:
        c.tube([P(-.26, .1), P(-.42, .16), P(-.46, .34)], h * .04, h * .025, color, **F)
    c.shape([P(-.3, 0), P(-.34, .22), P(-.16, .5), P(.08, .62), P(.2, .42), P(.18, 0)], color, **F)
    c.tube([P(.12, .4), P(.14, .03)], h * .055, h * .05, color, **F)
    c.oval(*P(.17, .025), h * .07, h * .035, color, **F)
    c.shape([P(-.3, 0), P(-.3, .16), P(-.12, .22), P(0, .08), P(.06, 0)], tint(color, .1), **F)
    c.oval(*P(.1, .74), h * .19, h * .18, color, **F)
    c.shape([P(.16, .76), P(.38, .74), P(.4, .66), P(.32, .6), P(.12, .6)], mix(color, WHITE, .4), **F)
    c.oval(*P(.385, .735), h * .032, h * .027, DARK, **F)
    c.oval(*P(.19, .79), h * .022, h * .028, DARK, **F)
    if happy:
        c.rrect(*sorted_box(P(.24, .62), P(.31, .52)), "#f08fa0", r=h * .03, **F)
    c.shape([P(-.02, .9), P(-.12, .78), P(-.12, .58), P(-.02, .6), P(.05, .8)], tint(color, .28), **F)
    c.poly([P(-.03, .6), P(.17, .56), P(.17, .52), P(-.03, .55)], RED, **F)


def sorted_box(a, b):
    return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])


def cat(c, x, by, h, color="#8b8fa8", d=1, face="smile"):
    """Mèo ngồi nhìn thẳng."""
    P = lambda a, b: (x + d * a * h, by - b * h)
    c.tube([P(-.2, .06), P(-.42, .12), P(-.4, .4)], h * .04, h * .03, tint(color, .12), **F)
    c.shape([P(-.24, 0), P(-.24, .3), P(-.1, .56), P(.1, .56), P(.24, .3), P(.24, 0)], color, **F)
    for s in (-1, 1):
        c.poly([P(s * .22, .74), P(s * .2, 1), P(s * .04, .88)], color, **F)
        c.oval(*P(s * .08, .03), h * .065, h * .04, mix(color, WHITE, .4), **F)
    c.oval(*P(0, .7), h * .23, h * .2, color, **F)
    for s in (-1, 1):
        c.oval(*P(s * .09, .72), h * .026, h * .036, DARK, **F)
        c.line([P(s * .1, .64), P(s * .27, .66)], tint(color, .35), w=2, smooth=False)
    c.poly([P(-.03, .67), P(.03, .67), P(0, .64)], PINK, **F)


def fire(c, x, by, h):
    c.shape([(x, by - h), (x + h * .2, by - h * .62), (x + h * .32, by - h * .3), (x + h * .2, by), (x - h * .2, by), (x - h * .32, by - h * .3), (x - h * .18, by - h * .5), (x - h * .1, by - h * .72)], ORANGE, **F)
    c.shape([(x, by - h * .56), (x + h * .16, by - h * .24), (x + h * .1, by), (x - h * .1, by), (x - h * .16, by - h * .24)], YELLOW, **F)


def podium(c, x, by, w, hs=(110, 160, 80), colors=(BLUE, GOLD, ORANGE)):
    """Bục nhì - nhất - ba; trả về toạ độ mặt bục theo thứ tự hạng 1, 2, 3."""
    out = []
    for i, (h, t) in enumerate(zip(hs, ("2", "1", "3"))):
        X = x + (i - 1) * w / 3
        c.rrect(X - w / 6 + 2, by - h, X + w / 6 - 2, by, colors[i], r=5, **F)
        c.text((X, by - h * .5), t, 50, color=WHITE)
        out.append((X, by - h))
    return out[1], out[0], out[2]


def stairs(c, x0, by, w, h, n=5, color=BLUE, up=1):
    """Bậc thang đi lên bên phải (up = 1) hoặc bên trái; trả về mặt từng bậc."""
    out = []
    for i in range(n):
        k = i if up > 0 else n - 1 - i
        a, y = x0 + i * w / n, by - h * (k + 1) / n
        c.poly(rect_pts(a, y, a + w / n + .6, by), mix(color, WHITE, .5 - .5 * (k + 1) / n), **F)
        out.append((a + w / n / 2, y))
    return out


def signal(c, x, by, h, on="green"):
    seg(c, x, by, x, by - h * .55, DARK, 9)
    c.rrect(x - h * .11, by - h, x + h * .11, by - h * .46, DARK, r=h * .05, **F)
    for i, (n_, col) in enumerate((("red", RED), ("yellow", YELLOW), ("green", GREEN))):
        c.oval(x, by - h * .91 + i * h * .175, h * .065, h * .065, col if n_ == on else "#565370", **F)


def globe(c, x, y, r, color="#6db7e8"):
    c.oval(x, y, r, r, color, **F)
    disk = c.mask(ellipse_pts(x, y, r, r), False)
    for pts in ([(-.9, -.4), (-.5, -.75), (-.05, -.62), (-.1, -.25), (-.4, -.05), (-.35, .4), (-.62, .55), (-.9, .1)],
                [(.2, -.8), (.75, -.6), (.98, -.1), (.8, .3), (.5, .2), (.34, -.2), (.1, -.42)], [(0, .55), (.4, .45), (.68, .66), (.35, 1), (0, .92)]):
        c.shape(None, GREEN, m=ImageChops.multiply(c.mask([(x + a * r, y + b * r) for a, b in pts]), disk), **F)


def world(c, x, y, w, color="#a9cbe8"):
    """Bản đồ thế giới cách điệu; trả về hàm at(tên) -> toạ độ."""
    k = w / 100
    for pts in ([(-46, -14), (-36, -22), (-22, -21), (-16, -13), (-24, -6), (-29, 1), (-34, -3), (-42, -6)], [(-28, 3), (-19, 5), (-15, 11), (-21, 22), (-25, 28), (-27, 18), (-30, 9)],
                [(-6, -12), (-2, -20), (8, -21), (9, -12), (2, -7), (-5, -6)], [(-7, -4), (4, -5), (11, 1), (15, 5), (9, 12), (6, 22), (1, 21), (-1, 9), (-8, 4)],
                [(10, -21), (26, -25), (44, -20), (47, -13), (38, -6), (33, 1), (26, 4), (21, -1), (15, 1), (11, -8)], [(33, 12), (42, 9), (47, 15), (43, 21), (34, 20)], [(27, 5), (33, 5), (36, 9), (29, 9)]):
        c.shape([(x + a * k, y + b * k) for a, b in pts], color, **F)
    P = {"us": (-30, -11), "sa": (-22, 14), "eu": (2, -13), "af": (4, 5), "asia": (28, -9), "jp": (43, -9), "au": (40, 15), "vn": (30, 5), "in": (22, -1)}
    return lambda n: (x + P[n][0] * k, y + P[n][1] * k)


def pillb(c, x, by, h, color=ORANGE):
    c.rrect(x - h * .3, by - h * .8, x + h * .3, by, color, r=h * .07, **F)
    c.rrect(x - h * .3, by - h * .6, x + h * .3, by - h * .2, WHITE, r=2, **F)
    c.poly(rect_pts(x - h * .04, by - h * .52, x + h * .04, by - h * .28), RED, **F)
    c.poly(rect_pts(x - h * .12, by - h * .44, x + h * .12, by - h * .36), RED, **F)
    c.rrect(x - h * .34, by - h, x + h * .34, by - h * .78, "#e6ecf7", r=h * .05, **F)


def fan(c, x, by, h, color=TEAL):
    c.rrect(x - h * .2, by - h * .06, x + h * .2, by, DARK, r=5, **F)
    seg(c, x, by - 6, x, by - h * .6, DARK, h * .04)
    c.oval(x, by - h * .7, h * .3, h * .3, "#e3eaf6", **F)
    for k in range(4):
        a = math.radians(k * 90 + 20)
        c.oval(x + h * .13 * math.cos(a), by - h * .7 + h * .13 * math.sin(a), h * .13, h * .075, color, angle=k * 90 + 20, **F)
    c.oval(x, by - h * .7, h * .045, h * .045, DARK, **F)
    c.stroke(ellipse_pts(x, by - h * .7, h * .3, h * .3, 50), STEEL, w=5, closed=True)


def fridge(c, x, by, h, color="#b9cdea", w=None):
    w = w or h * .5
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=10, **F)
    seg(c, x - w / 2 + 4, by - h * .64, x + w / 2 - 4, by - h * .64, tint(color, .2), 5)
    for a, b in ((.94, .7), (.58, .3)):
        seg(c, x - w * .36, by - h * a, x - w * .36, by - h * b, tint(color, .35), 8)


def oven(c, x, by, w, inside=None, hot=True, color="#b9cdea"):
    h = w * 1.02
    c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=8, **F)
    c.poly(rect_pts(x - w / 2, by - h * .8, x + w / 2, by - h * .775), tint(color, .2), **F)
    for i in range(4):
        c.oval(x - w * .3 + i * w * .2, by - h * .89, w * .05, w * .05, NAVY, **F)
    seg(c, x - w * .34, by - h * .7, x + w * .34, by - h * .7, STEEL, 9)
    c.rrect(x - w * .38, by - h * .62, x + w * .38, by - h * .12, "#5d3a2a" if not hot else "#c8622e", r=8, **F)
    if hot:
        c.rrect(x - w * .34, by - h * .58, x + w * .34, by - h * .16, ORANGE, r=6, **F)
        c.oval(x, by - h * .3, w * .28, h * .12, YELLOW, **F)
    if inside:
        inside(x, by - h * .2)


def shirt(c, x, y, w, color=BLUE, text=None):
    """Áo thun trải phẳng, tâm (x, y)."""
    P = lambda a, b: (x + a * w, y + b * w)
    c.poly([P(-.14, -.44), P(-.28, -.42), P(-.56, -.2), P(-.42, 0), P(-.29, -.1), P(-.29, .48), P(.29, .48), P(.29, -.1), P(.42, 0), P(.56, -.2), P(.28, -.42), P(.14, -.44)], color, **F)
    c.poly(ellipse_pts(x, y - w * .44, w * .14, w * .1, 20, 0, 180), tint(color, .22), **F)
    if text:
        c.text((x, y + w * .12), text, w * .26, color=WHITE)


def link(c, x0, y0, x1, y1, color=GREY, w=6):
    """Nối 2 nút sơ đồ."""
    seg(c, x0, y0, x1, y1, color, w)


def ring(c, x, y, rx, ry=None, color=RED, w=7):
    """Khoanh tay quanh vật cần chú ý."""
    c.stroke(ellipse_pts(x, y, rx, ry or rx, 60), color, w=w, closed=True)


def vs(c, x, y, r=36):
    c.oval(x, y, r, r, NAVY, **F)
    c.text((x, y), "VS", r * .9, color=WHITE)


def bricks(c, x0, y0, x1, y1, color="#c96a50", h=30, w=66):
    c.poly(rect_pts(x0, y0, x1, y1), mix(color, WHITE, .45), **F)
    for j in range(int((y1 - y0) / h) + 1):
        x = x0 - (j % 2) * w / 2
        while x < x1:
            a, b, t, d = max(x + 2, x0), min(x + w - 2, x1), y0 + j * h + 2, min(y0 + (j + 1) * h - 2, y1)
            if b > a and d > t:
                c.poly(rect_pts(a, t, b, d), mix(color, WHITE, .1 * ((j * 3 + int(x // w)) % 3)), **F)
            x += w


def progress(c, x0, y, x1, k, h=30, color=GREEN):
    c.rrect(x0, y - h / 2, x1, y + h / 2, "#dfe5f2", r=h / 2, **F)
    if k > 0:
        c.rrect(x0, y - h / 2, x0 + max(h, (x1 - x0) * k), y + h / 2, color, r=h / 2, **F)


def curve(c, p0, p1, bend=-60, color=RED, w=7, head=22, dashed=False):
    """Mũi tên cong từ p0 tới p1, võng `bend` điểm ảnh theo trục dọc."""
    m = lerp(p0, p1, .5)
    leader(c, [p0, (m[0], m[1] + bend), p1], color, w=w, head=head, dashed=dashed)


def magnet(c, x, y, s, deg=0, color=RED):
    """Nam châm chữ U, miệng hướng deg (0 = phải)."""
    with turn(c, x, y, deg):
        c.stroke([(x + s * .6, y - s * .42)] + ellipse_pts(x - s * .1, y, s * .42, s * .42, 24, 270, 90) + [(x + s * .6, y + s * .42)], color, w=s * .3)
        for k in (-1, 1):
            c.poly(rect_pts(x + s * .45, y + k * s * .42 - s * .15, x + s * .78, y + k * s * .42 + s * .15), "#dfe6f3", **F)


def snail(c, x, by, w, color=ORANGE):
    c.shape([(x - w * .5, by), (x - w * .3, by - w * .12), (x + w * .24, by - w * .14), (x + w * .34, by - w * .42), (x + w * .5, by - w * .4), (x + w * .5, by - w * .12), (x + w * .4, by)], "#e8c79a", **F)
    for a in (.38, .47):
        seg(c, x + a * w, by - w * .38, x + (a + .04) * w, by - w * .56, "#e8c79a", w * .03)
        c.oval(x + (a + .04) * w, by - w * .57, w * .026, w * .026, DARK, **F)
    c.oval(x - w * .04, by - w * .3, w * .27, w * .27, color, **F)
    c.stroke([(x - w * .04 + w * t * .023 * math.cos(t * .62), by - w * .3 + w * t * .023 * math.sin(t * .62)) for t in range(1, 20, 1)][:10], tint(color, .25), w=w * .035, smooth=True)
    c.stroke(ellipse_pts(x - w * .04, by - w * .3, w * .17, w * .17, 24, 20, 330), tint(color, .25), w=w * .03)


def jeans(c, x, y, w, h, color=BLUE):
    """Quần dài trải phẳng, giữa cạp ở (x, y)."""
    c.poly([(x - w * .46, y), (x + w * .46, y), (x + w * .56, y + h), (x + w * .1, y + h), (x, y + h * .36), (x - w * .1, y + h), (x - w * .56, y + h)], color, **F)
    c.poly(rect_pts(x - w * .46, y, x + w * .46, y + h * .08), tint(color, .2), **F)
    c.oval(x, y + h * .04, w * .03, w * .03, GOLD, **F)


def brain(c, x, y, s, color=PINK):
    """Não nhìn nghiêng, bề rộng khoảng 2s."""
    m = [c.mask(ellipse_pts(x + a * s, y + b * s, r * s, r * s * .9), False) for a, b, r in
         ((-.55, -.05, .42), (-.25, -.4, .42), (.2, -.48, .42), (.58, -.2, .42), (.62, .15, .32), (-.35, .28, .36), (.12, .1, .5), (.2, .3, .34))]
    c.rrect(x + s * .2, y + s * .3, x + s * .42, y + s * .82, tint(color, .16), r=s * .1, **F)
    c.shape(None, color, m=union(*m), **F)
    for p in ([(-.8, 0), (-.5, -.2), (-.36, .06), (-.1, -.12)], [(-.4, -.6), (-.2, -.3), (.1, -.44), (.2, -.74)], [(.3, -.3), (.5, -.44), (.62, -.1), (.86, -.12)], [(-.5, .32), (-.2, .16), (.1, .34), (.4, .14)], [(0, -.1), (.2, .02), (.36, -.12)]):
        c.stroke([(x + a * s, y + b * s) for a, b in p], tint(color, .24), w=s * .055, smooth=True)


def gavel(c, x, y, L, deg=-30, base=True):
    """Búa chủ toạ, cán từ (x, y) hướng deg."""
    if base:
        c.rrect(x + L * .55, y + L * .06, x + L * 1.1, y + L * .16, tint(BROWN, .15), r=4, **F)
    with turn(c, x, y, deg):
        c.rrect(x, y - L * .04, x + L * .8, y + L * .04, WOOD, r=4, **F)
        c.rrect(x + L * .62, y - L * .24, x + L * .94, y + L * .24, BROWN, r=6, **F)
        for s in (-1, 1):
            c.rrect(x + L * .59, y + s * L * .2 - L * .04, x + L * .97, y + s * L * .2 + L * .04, tint(BROWN, .25), r=3, **F)


def sign(c, x, by, h, text, color=WHITE, ink=RED, w=None, size=None):
    """Biển cầm tay có que; by = chỗ tay cầm."""
    size = size or h * .3
    w = w or max(h * .8, max(len(t) for t in text.split("\n")) * size * .66 + 24)
    seg(c, x, by, x, by - h * .6, WOOD, 9)
    box_(c, x - w / 2, by - h * 1.1, x + w / 2, by - h * .5, color, 6)
    if text == "x":
        xmark(c, x, by - h * .8, h * .42)
    elif text == "v":
        tick(c, x, by - h * .8, h * .42)
    else:
        lines(c, x, by - h * .8, text, size, ink)


def cute(c, x, y, s, mood="smile", ink=DARK):
    """Mặt ngộ nghĩnh vẽ lên đồ vật; s = nửa khoảng cách hai mắt."""
    for k in (-1, 1):
        if mood in ("happy", "sleep"):
            d = -1 if mood == "happy" else 1
            c.stroke([(x + k * s - s * .32, y), (x + k * s, y + d * s * .36), (x + k * s + s * .32, y)], ink, w=s * .16, smooth=True)
        else:
            c.oval(x + k * s, y, s * .2, s * .28, ink, **F)
        if mood in ("angry", "sad"):
            c.stroke([(x + k * s * 1.45, y - s * (.75 if mood == "angry" else .35)), (x + k * s * .6, y - s * (.35 if mood == "angry" else .75))], ink, w=s * .16)
    if mood == "happy":
        c.poly(ellipse_pts(x, y + s * .5, s * .5, s * .5, 20, 0, 180), "#8e2f38", **F)
    elif mood == "surprised":
        c.oval(x, y + s * .8, s * .24, s * .32, "#8e2f38", **F)
    else:
        d = {"smile": 1, "sleep": .6, "sad": -1, "angry": -1}.get(mood, 0)
        c.stroke([(x - s * .5, y + s * (.7 - .12 * d)), (x, y + s * (.7 + .2 * d)), (x + s * .5, y + s * (.7 - .12 * d))], ink, w=s * .16, smooth=True)


def emoji(c, x, y, r, mood="smile", color=YELLOW):
    c.oval(x, y, r, r, color, **F)
    cute(c, x, y - r * .18, r * .4, mood)


def limbs(c, x, y, w, h, walk=True, color=DARK, arms=True, up=False):
    """Chân tay que cho đồ vật có mặt cười: (x, y) = giữa đáy vật, w = bề rộng, h = chiều dài chân."""
    for k in (-1, 1):
        fx = x + k * w * (.32 if walk else .2)
        c.tube([(x + k * w * .2, y), (x + k * w * .22, y + h * .5), (fx, y + h)], h * .07, h * .07, color, **F)
        c.oval(fx + h * .12, y + h, h * .2, h * .1, color, **F)
        if arms:
            c.tube([(x + k * w * .5, y - h * .9), (x + k * w * .72, y - h * (1.1 if up else .6)), (x + k * w * .8, y - h * (1.6 if up else .3))], h * .06, h * .06, color, **F)


def turtle(c, x, by, w, color=GREEN):
    for a in (-.26, .2):
        c.rrect(x + a * w - w * .06, by - w * .16, x + a * w + w * .07, by, "#a5c97a", r=w * .04, **F)
    c.poly([(x - w * .4, by - w * .14), (x - w * .54, by - w * .1), (x - w * .4, by - w * .2)], "#a5c97a", **F)
    c.tube([(x + w * .3, by - w * .18), (x + w * .42, by - w * .28)], w * .07, w * .07, "#a5c97a", **F)
    c.oval(x + w * .46, by - w * .32, w * .1, w * .09, "#a5c97a", **F)
    c.oval(x + w * .49, by - w * .34, w * .016, w * .022, DARK, **F)
    c.stroke([(x + w * .48, by - w * .28), (x + w * .52, by - w * .28)], DARK, w=w * .014)
    c.poly(ellipse_pts(x - w * .03, by - w * .14, w * .38, w * .34, 30, 180, 360), color, **F)
    for a, b in ((-.2, .26), (0, .36), (.16, .24), (-.03, .2)):
        c.oval(x + a * w, by - w * b, w * .06, w * .05, tint(color, .18), **F)
    c.rrect(x - w * .42, by - w * .17, x + w * .36, by - w * .11, tint(color, .25), r=w * .03, **F)


def tangle(c, x, y, r, color=RED, w=6, seed=3):
    """Cuộn rối."""
    q = random.Random(seed)
    p = []
    for i in range(26):
        a, k = i * 2.35, q.uniform(.35, 1)
        p.append((x + r * k * math.cos(a), y + r * k * math.sin(a)))
    c.stroke(p, color, w=w, smooth=True)


def burst(c, x, y, r, text=None, color=RED, n=10, ink=WHITE, size=None):
    """Hình nổ/huy hiệu răng cưa, vd. NEW."""
    c.poly([(x + r * (1 if i % 2 == 0 else .78) * math.cos(i * math.pi / n), y + r * (1 if i % 2 == 0 else .78) * math.sin(i * math.pi / n)) for i in range(2 * n)], color, **F)
    if text:
        lines(c, x, y, text, size or r * 1.05 / max(1.7, len(max(text.split("\n"), key=len)) * .55), ink)


def croissant(c, x, by, w):
    for a, b, r in ((-.42, .16, .12), (-.28, .28, .17), (0, .34, .22), (.28, .28, .17), (.42, .16, .12)):
        c.oval(x + a * w, by - b * w, r * w, r * w, tint("#e0a04f", abs(a) * .2), **F)
    for a in (-.2, .0, .2):
        c.stroke([(x + a * w - w * .03, by - w * .46), (x + a * w * 1.2, by - w * .2)], "#b87a33", w=w * .025)


def saw(c, x, y, L, deg=0):
    with turn(c, x, y, deg):
        c.poly([(x, y - L * .06), (x + L * .78, y - L * .03), (x + L * .78, y + L * .06)] + [(x + L * (.78 - i * .065), y + L * (.1 if i % 2 else .06)) for i in range(12)] + [(x, y + L * .08)], STEEL, **F)
        c.rrect(x - L * .24, y - L * .1, x + L * .03, y + L * .12, ORANGE, r=L * .05, **F)
        c.rrect(x - L * .17, y - L * .03, x - L * .05, y + L * .05, WHITE, r=L * .03, **F)


def wing(c, x, y, s, d=1, color=WHITE):
    for i in range(3):
        c.oval(x + d * s * (.3 + i * .16), y - s * (.34 - i * .2), s * (.5 - i * .08), s * .16, color, angle=-24 * d, line=LINE, lw=2) if False else c.oval(x + d * s * (.3 + i * .1), y - s * (.34 - i * .2), s * (.5 - i * .08), s * .16, tint(color, .03 * i), angle=-24 * d, **F)


def wheelchair(c, x, by, h, color=BLUE):
    """Xe lăn; người ngồi vẽ trước, xe vẽ sau."""
    c.stroke(ellipse_pts(x - h * .12, by - h * .3, h * .3, h * .3, 30), DARK, w=h * .05, closed=True)
    c.stroke(ellipse_pts(x - h * .12, by - h * .3, h * .22, h * .22, 30), STEEL, w=h * .02, closed=True)
    c.oval(x + h * .42, by - h * .08, h * .08, h * .08, DARK, **F)
    seg(c, x - h * .3, by - h * .42, x + h * .3, by - h * .42, color, h * .06)
    seg(c, x - h * .34, by - h * .9, x - h * .28, by - h * .42, color, h * .06)
    seg(c, x + h * .3, by - h * .42, x + h * .42, by - h * .1, color, h * .05)


def turbine(c, x, by, h, a0=20):
    c.poly([(x - h * .025, by), (x + h * .025, by), (x + h * .012, by - h * .7), (x - h * .012, by - h * .7)], "#aab8d6", **F)
    for i in range(3):
        a = math.radians(a0 + i * 120)
        X, Y = x + math.cos(a) * h * .36, by - h * .7 + math.sin(a) * h * .36
        n = (-math.sin(a) * h * .03, math.cos(a) * h * .03)
        c.poly([(x, by - h * .7), (x + (X - x) * .3 + n[0], by - h * .7 + (Y - by + h * .7) * .3 + n[1]), (X, Y)], "#7d92bf", **F)
    c.oval(x, by - h * .7, h * .03, h * .03, STEEL, **F)


def solar(c, x, by, w):
    seg(c, x, by, x, by - w * .3, STEEL, w * .05)
    P = lambda u, v: (x - w * .5 + u * w + (1 - v) * w * .16 - w * .08, by - w * .62 + v * w * .46)
    c.poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], "#2f5fa8", **F)
    for i in range(1, 4):
        c.line([P(i / 4, 0), P(i / 4, 1)], "#a9c6f2", w=2.6, smooth=False)
    for j in (1 / 3, 2 / 3):
        c.line([P(0, j), P(1, j)], "#a9c6f2", w=2.6, smooth=False)


def recycle(c, x, y, r, color=GREEN):
    for k in range(3):
        a = k * 120
        c.stroke(ellipse_pts(x, y, r, r, 12, a + 12, a + 88), color, w=r * .3)
        t = math.radians(a + 104)
        X, Y = x + r * math.cos(t), y + r * math.sin(t)
        d = t + math.pi / 2
        c.poly([(X + r * .42 * math.cos(d), Y + r * .42 * math.sin(d)), (X + r * .36 * math.cos(d + 2.2), Y + r * .36 * math.sin(d + 2.2)), (X + r * .36 * math.cos(d - 2.2), Y + r * .36 * math.sin(d - 2.2))], color, **F)


def elevator(c, x, by, w, h, open_=False, ok=True):
    c.rrect(x - w / 2 - 14, by - h - 16, x + w / 2 + 14, by, "#8b93ad", r=4, **F)
    c.poly(rect_pts(x - w / 2, by - h, x + w / 2, by), "#59607e" if open_ else "#c9d2e4", **F)
    if open_:
        for s in (-1, 1):
            c.poly(rect_pts(x + s * w * .5, by - h, x + s * w * .36, by), "#c9d2e4", **F)
    else:
        seg(c, x, by - h, x, by, "#8b93ad", 4)
    c.rrect(x - w * .2, by - h - 52, x + w * .2, by - h - 22, DARK, r=5, **F)
    c.text((x, by - h - 37), "3" if ok else "--", 24, color="#62e08a" if ok else "#ff6b5c")


def egg(c, x, y, r):
    c.shape([(x - r, y), (x - r * .6, y - r * .7), (x + r * .3, y - r * .8), (x + r, y - r * .2), (x + r * .8, y + r * .6), (x - r * .3, y + r * .75)], WHITE, **F)
    c.oval(x, y, r * .42, r * .38, YELLOW, **F)


def fries(c, x, by, h):
    for i, d in enumerate((-.3, -.15, 0, .15, .3, -.22, .08)):
        c.poly([(x + d * h * .8 - h * .05, by - h * .4), (x + d * h - h * .05, by - h * (.95 if i % 2 else .82)), (x + d * h + h * .06, by - h * (.95 if i % 2 else .82)), (x + d * h * .8 + h * .06, by - h * .4)], YELLOW if i % 2 else "#f3bd3f", **F)
    c.poly([(x - h * .36, by - h * .52), (x + h * .36, by - h * .52), (x + h * .28, by), (x - h * .28, by)], RED, **F)


def bee(c, x, y, s):
    for d in (-.2, .25):
        c.oval(x + d * s, y - s * .55, s * .28, s * .42, "#d9ecfa", angle=d * 60, **F)
    c.oval(x, y, s * .7, s * .46, YELLOW, **F)
    for d in (-.22, .06, .34):
        c.poly(rect_pts(x + d * s - s * .07, y - s * (.4 if abs(d) < .3 else .3), x + d * s + s * .07, y + s * (.4 if abs(d) < .3 else .3)), DARK, **F)
    c.oval(x - s * .48, y - s * .06, s * .06, s * .08, DARK, **F)


def shake(c, x, y, s, ca=BLUE, cb=ORANGE, sa=None, sb=None):
    """Bắt tay cận cảnh; s = bề rộng bàn tay."""
    sa, sb = sa or SKIN[1], sb or SKIN[3]
    for k, col in ((-1, ca), (1, cb)):
        c.tube([(x + k * 3.4 * s, y + .75 * s), (x + k * 1.3 * s, y + .12 * s)], s * .62, s * .5, col, **F)
        c.tube([(x + k * 1.5 * s, y + .18 * s), (x + k * 1.2 * s, y + .1 * s)], s * .46, s * .44, WHITE, **F)
    c.tube([(x - 1.15 * s, y + .08 * s), (x - .1 * s, y - .02 * s), (x + .55 * s, y + .06 * s)], s * .36, s * .34, sa, **F)
    c.tube([(x + 1.15 * s, y + .08 * s), (x + .1 * s, y - .02 * s)], s * .36, s * .37, sb, **F)
    for i in range(4):
        yy = y - .27 * s + i * .19 * s
        c.tube([(x + .05 * s, yy), (x - (.62 - abs(i - 1.4) * .07) * s, yy + .05 * s)], s * .1, s * .09, tint(sb, .05 * (i % 2)), **F)
    c.tube([(x - .55 * s, y - .28 * s), (x - .05 * s, y - .5 * s), (x + .3 * s, y - .4 * s)], s * .13, s * .1, tint(sa, .04), **F)


def comb(c, x, y, L, deg=0, color=TEAL):
    with turn(c, x, y, deg):
        c.rrect(x - L / 2, y - L * .13, x + L / 2, y, color, r=L * .04, **F)
        for i in range(11):
            c.rrect(x - L / 2 + L * (.03 + i * .088), y - L * .02, x - L / 2 + L * (.07 + i * .088), y + L * .17, color, r=2, **F)


def scissors(c, x, y, L, deg=0, color=RED):
    with turn(c, x, y, deg):
        for k in (-1, 1):
            c.poly([(x, y - k * L * .02), (x + L * .56, y + k * L * .07), (x + L * .5, y + k * L * .1), (x - L * .05, y + k * L * .05)], STEEL, **F)
            c.tube([(x, y), (x - L * .2, y - k * L * .11)], L * .03, L * .03, color, **F)
            c.stroke(ellipse_pts(x - L * .31, y - k * L * .15, L * .12, L * .09, 24), color, w=L * .05, closed=True)
        c.oval(x, y, L * .03, L * .03, DARK, **F)


def scooter(c, x, by, w, color=RED, box_col=ORANGE):
    for d in (-.36, .36):
        wheel(c, x + d * w, by - w * .13, w * .13)
    c.shape([(x - w * .5, by - w * .3), (x - w * .3, by - w * .42), (x - w * .05, by - w * .36), (x + .02 * w, by - w * .18), (x + w * .2, by - w * .18), (x + w * .24, by - w * .1), (x - w * .2, by - w * .1), (x - w * .3, by - w * .26)], color, **F)
    c.tube([(x + w * .22, by - w * .14), (x + w * .28, by - w * .4), (x + w * .24, by - w * .66)], w * .05, w * .03, color, **F)
    c.tube([(x + w * .28, by - w * .4), (x + w * .36, by - w * .14)], w * .03, w * .03, STEEL, **F)
    c.stroke([(x + w * .16, by - w * .7), (x + w * .28, by - w * .66)], DARK, w=w * .04)
    c.oval(x + w * .31, by - w * .52, w * .05, w * .05, "#ffe9a8", **F)
    c.rrect(x - w * .36, by - w * .5, x - w * .02, by - w * .42, DARK, r=w * .03, **F)
    if box_col:
        c.rrect(x - w * .62, by - w * .84, x - w * .28, by - w * .48, box_col, r=w * .03, **F)


def ride(c, name, x, by, w, kind="bike", color=RED, d=1, face="happy", hat_="helmet", box_col=ORANGE, **k):
    """Người đi xe nhìn ngang (đầu xe hướng phải, d=-1 hướng trái). kind: bike | scooter; w = bề ngang xe."""
    if d < 0:
        with mirror(c, x):
            return ride(c, name, x, by, w, kind, color, 1, face, hat_, box_col, **k)
    a = dict(CAST[name], **k)
    skin, top, bot = a["skin"], a.get("jacket") or a["top"], a.get("bottom", NAVY)
    P = lambda px, py: (x + px * w, by - py * w)
    if kind == "bike":
        hip, sh, kn, ft, kf, ff, el, hd = P(-.12, .6), P(.0, .9), P(.1, .47), P(.02, .17), P(.09, .55), P(-.03, .31), P(.1, .7), P(.24, .61)
    else:
        hip, sh, kn, ft, kf, ff, el, hd = P(-.17, .55), P(-.11, .88), P(.07, .5), P(.1, .23), P(.1, .52), P(.14, .24), P(.02, .66), P(.17, .7)
    leg = lambda h_, k_, f_, col: (c.tube([h_, k_], w * .115, w * .09, col, **F), c.tube([k_, f_], w * .09, w * .07, col, **F), c.shape([(f_[0] - w * .035, f_[1] + w * .005), (f_[0] + w * .02, f_[1] - w * .03), (f_[0] + w * .1, f_[1] + w * .02), (f_[0] + w * .095, f_[1] + w * .045), (f_[0] - w * .035, f_[1] + w * .045)], DARK, **F))
    leg(hip, kf, ff, tint(bot, .18))
    if kind == "bike":
        bike(c, x, by, w, color)
    else:
        scooter(c, x, by, w, color, box_col)
    u = w / 100
    X, Y = sh[0] + 2.5 * u, sh[1] - 12.5 * u
    if a["style"] in ("long", "bob"):
        n = 17 if a["style"] == "long" else 9
        c.shape([(X - 8 * u, Y - 4 * u), (X, Y - 8 * u), (X + 5 * u, Y), (X - 1 * u, Y + n * .8 * u), (X - 9 * u, Y + n * u), (X - 12 * u, Y + n * .5 * u)], tint(HAIR[a["hair"]], .12), **F)
    leg(hip, kn, ft, bot)
    c.tube([(sh[0], sh[1]), (X - .6 * u, Y + 3 * u)], 6 * u, 5.4 * u, tint(skin, .13), **F)
    c.tube([(hip[0] + .5 * u, hip[1] + 1.5 * u), (sh[0] - .5 * u, sh[1] + 4 * u)], w * .125, w * .14, top, **F)
    c.tube([(sh[0] - 1 * u, sh[1] + 3 * u), el], w * .078, w * .066, tint(top, .1), **F)
    c.tube([el, hd], w * .066, w * .05, tint(top, .1), **F)
    c.oval(hd[0], hd[1], w * .034, w * .031, skin, **F)
    head(c, X, Y, u * 1.02, skin, a["hair"], a["style"], face, .9, a.get("beard", False), a.get("glasses", False))
    f = {"head": (X, Y), "hu": u * 1.02, "u": u, "look": .9, "hands": [hd, hd]}
    if hat_:
        hat(c, f, hat_)
    return f


def drone(c, x, y, w, color="#59607e", cam=True):
    for k in (-1, 1):
        c.tube([(x, y), (x + k * w * .36, y - w * .06)], w * .05, w * .04, color, **F)
        seg(c, x + k * w * .36, y - w * .06, x + k * w * .36, y - w * .15, color, w * .03)
        c.oval(x + k * w * .36, y - w * .16, w * .19, w * .022, "#aab8d6", **F)
        c.stroke([(x + k * w * .12, y + w * .06), (x + k * w * .2, y + w * .2)], color, w=w * .025)
        seg(c, x + k * w * .27, y + w * .2, x + k * w * .13, y + w * .2, color, w * .025)
    c.rrect(x - w * .16, y - w * .08, x + w * .16, y + w * .08, tint(color, .12), r=w * .06, **F)
    if cam:
        c.oval(x, y + w * .1, w * .06, w * .06, DARK, **F)
        c.oval(x, y + w * .1, w * .028, w * .028, "#8fc4ea", **F)


def iron(c, x, by, w, color=BLUE):
    c.shape([(x - w * .5, by - w * .1), (x - w * .1, by - w * .34), (x + w * .42, by - w * .36), (x + w * .5, by - w * .1)], color, **F)
    c.poly([(x - w * .56, by), (x + w * .5, by), (x + w * .5, by - w * .1), (x - w * .5, by - w * .1)], STEEL, **F)
    c.stroke([(x - w * .1, by - w * .32), (x - w * .02, by - w * .54), (x + w * .36, by - w * .54), (x + w * .38, by - w * .34)], tint(color, -.12) if False else NAVY, w=w * .08)
    c.oval(x + w * .16, by - w * .22, w * .07, w * .07, WHITE, **F)


def sitside(c, name, x, by, h, legs="out", d=1, face="happy", arm=(.2, -.02), **k):
    """Người ngồi nhìn ngang, (x, by) = mặt ghế ngay dưới hông; h = chiều cao đứng. legs: out | bend."""
    if d < 0:
        with mirror(c, x):
            return sitside(c, name, x, by, h, legs, 1, face, arm, **k)
    a = dict(CAST[name], **k)
    skin, top, bot = a["skin"], a.get("jacket") or a["top"], a.get("bottom", NAVY)
    u = h / 100
    hip, sh = (x, by - 6 * u), (x - 2 * u, by - 33 * u)
    kn = (x + 24 * u, by - 8 * u)
    ft = (x + 46 * u, by + 14 * u) if legs == "out" else (x + 25 * u, by + 17 * u)
    X, Y = sh[0] + 2 * u, sh[1] - 13 * u
    if a["style"] in ("long", "bob"):
        n = 18 if a["style"] == "long" else 9
        c.shape([(X - 8 * u, Y - 4 * u), (X, Y - 8 * u), (X + 5 * u, Y), (X - 1 * u, Y + n * .8 * u), (X - 9 * u, Y + n * u), (X - 11 * u, Y + n * .5 * u)], tint(HAIR[a["hair"]], .12), **F)
    c.tube([sh, (X - .6 * u, Y + 3 * u)], 6 * u, 5.4 * u, tint(skin, .13), **F)
    for q in (tint(bot, .15), bot):
        e = 3 * u if q != bot else 0
        c.tube([hip, (kn[0] - e, kn[1] - e * .3)], 11.5 * u, 9 * u, q, **F)
        c.tube([(kn[0] - e, kn[1] - e * .3), (ft[0] - e, ft[1] - e * .3)], 9 * u, 7 * u, q, **F)
        c.shape([(ft[0] - e - 3.5 * u, ft[1] - 1 * u), (ft[0] - e + 1.5 * u, ft[1] - 3.5 * u), (ft[0] - e + 9.5 * u, ft[1] + 2 * u), (ft[0] - e + 9 * u, ft[1] + 5 * u), (ft[0] - e - 3.5 * u, ft[1] + 5 * u)], DARK, **F)
    c.tube([(hip[0] + .5 * u, hip[1] + 1 * u), (sh[0], sh[1] + 4 * u)], 13.5 * u, 14.5 * u, top, **F)
    el, hd = (sh[0] + 5 * u, sh[1] + 17 * u), (x + arm[0] * h, by - 19 * u + arm[1] * h)
    c.tube([(sh[0], sh[1] + 3 * u), el], 7.6 * u, 6.4 * u, tint(top, .1), **F)
    c.tube([el, hd], 6.4 * u, 5 * u, tint(top, .1), **F)
    c.oval(hd[0], hd[1], 3.4 * u, 3.1 * u, skin, **F)
    head(c, X, Y, u * 1.02, skin, a["hair"], a["style"], face, .9, a.get("beard", False), a.get("glasses", False))
    return {"head": (X, Y), "hu": u * 1.02, "u": u, "look": .9, "hands": [hd, hd], "foot": ft, "knee": kn}


def butterfly(c, x, y, s, color=ORANGE, inner=YELLOW, deg=0):
    with turn(c, x, y, deg):
        for k in (-1, 1):
            c.shape([(x, y - .05 * s), (x + k * .18 * s, y - .5 * s), (x + k * .56 * s, y - .56 * s), (x + k * .6 * s, y - .2 * s), (x + k * .3 * s, y + .04 * s)], color, **F)
            c.shape([(x, y + .02 * s), (x + k * .34 * s, y + .04 * s), (x + k * .44 * s, y + .3 * s), (x + k * .24 * s, y + .44 * s), (x + k * .06 * s, y + .22 * s)], tint(color, .18), **F)
            c.oval(x + k * .4 * s, y - .36 * s, .09 * s, .09 * s, inner, **F)
            c.oval(x + k * .27 * s, y + .22 * s, .06 * s, .06 * s, inner, **F)
            c.stroke([(x, y - .22 * s), (x + k * .08 * s, y - .42 * s), (x + k * .16 * s, y - .46 * s)], DARK, w=max(2.5, .02 * s), smooth=True)
        c.tube([(x, y - .22 * s), (x, y + .26 * s)], .09 * s, .06 * s, DARK, **F)


def caterpillar(c, x, by, w, color=GREEN):
    r = w * .13
    for i in range(5):
        c.oval(x - w * .38 + i * w * .17, by - r - (r * .55 if i in (1, 2) else 0), r, r, color if i % 2 else tint(color, .2), **F)
        seg(c, x - w * .38 + i * w * .17, by - r * .3, x - w * .38 + i * w * .17, by, DARK, 4)
    X, Y = x + w * .42, by - r * 1.7
    c.oval(X, Y, r * 1.2, r * 1.2, color, **F)
    for k in (-1, 1):
        c.oval(X + k * r * .4, Y - r * .1, r * .13, r * .17, DARK, **F)
        c.stroke([(X + k * r * .4, Y - r), (X + k * r * .7, Y - r * 1.8)], DARK, w=3.4)
        c.oval(X + k * r * .7, Y - r * 1.85, r * .16, r * .16, DARK, **F)
    c.stroke([(X - r * .3, Y + r * .4), (X, Y + r * .56), (X + r * .3, Y + r * .4)], DARK, w=3.4, smooth=True)


def dumbbell(c, x, y, w, deg=0, color=NAVY):
    with turn(c, x, y, deg):
        seg(c, x - w * .4, y, x + w * .4, y, STEEL, w * .09)
        for k in (-1, 1):
            c.rrect(x + k * w * .3 - w * .06, y - w * .24, x + k * w * .3 + w * .06, y + w * .24, color, r=w * .04, **F)
            c.rrect(x + k * w * .43 - w * .05, y - w * .16, x + k * w * .43 + w * .05, y + w * .16, color, r=w * .04, **F)


def swoosh(c, x, y, n=3, L=60, gap=20, color="#9fb2cf", w=5):
    speed(c, x, y, n, L, gap, color, w)


def crown(c, x, y, w, color=GOLD):
    """Vương miện, (x, y) = giữa đáy."""
    h = w * .62; c.poly([(x - w * .5, y), (x - w * .56, y - h * .8), (x - w * .27, y - h * .42), (x, y - h), (x + w * .27, y - h * .42), (x + w * .56, y - h * .8), (x + w * .5, y)], color, **F); [c.oval(x + a * w, y - h * b, w * .06, w * .06, RED, **F) for a, b in ((-.56, .84), (0, 1.04), (.56, .84))]; c.rrect(x - w * .5, y - h * .16, x + w * .5, y + h * .06, tint(color, .12), r=3, **F)


def washer(c, x, by, w, color="#e9eef8", water=True):
    """Máy giặt cửa trước."""
    h = w * 1.15; c.rrect(x - w / 2, by - h, x + w / 2, by, color, r=10, **F); c.rrect(x - w / 2, by - h, x + w / 2, by - h * .82, tint(color, .1), r=10, **F); c.rrect(x - w * .42, by - h * .95, x - w * .08, by - h * .87, WHITE, r=4, **F); [c.oval(x + w * a, by - h * .91, w * .035, w * .035, col, **F) for a, col in ((.16, GREEN), (.27, ORANGE), (.38, STEEL))]; c.oval(x, by - h * .4, w * .36, w * .36, STEEL, **F); c.oval(x, by - h * .4, w * .29, w * .29, "#26305c", **F)
    if water: c.shape(None, "#8fcdf0", m=ImageChops.multiply(c.mask(ellipse_pts(x, by - h * .4, w * .27, w * .27), False), c.mask(rect_pts(x - w, by - h * .38, x + w, by), False)), **F)


def castle(c, x, by, w, color="#c9cfe0"):
    """Lâu đài: 2 tháp nhọn + thân giữa có cổng."""
    h = w * .62; c.poly(rect_pts(x - w * .32, by - h * .62, x + w * .32, by), color, **F); [c.poly(rect_pts(x - w * .32 + i * w * .107, by - h * .7, x - w * .32 + i * w * .107 + w * .06, by - h * .6), color, **F) for i in range(6)]
    for s in (-1, 1): c.poly(rect_pts(x + s * w * .4 - w * .1, by - h * .9, x + s * w * .4 + w * .1, by), tint(color, .08), **F); c.poly([(x + s * w * .4 - w * .13, by - h * .9), (x + s * w * .4, by - h * 1.32), (x + s * w * .4 + w * .13, by - h * .9)], RED, **F); flag(c, x + s * w * .4, by - h * 1.28, w * .13, GOLD); c.rrect(x + s * w * .4 - w * .025, by - h * .72, x + s * w * .4 + w * .025, by - h * .58, NAVY, r=5, **F)


def snowman(c, x, by, h, melt=0):
    """Người tuyết; melt=1: chảy nghiêng, có vũng nước."""
    if melt: c.oval(x, by, h * .52, h * .07, "#8fcdf0", **F)
    r1, r2, r3 = h * .24, h * .19, h * .14; dx = h * .05 * melt
    c.oval(x, by - r1 * .86, r1 * (1 + .18 * melt), r1 * (1 - .1 * melt), WHITE, **F); c.oval(x + dx, by - r1 * 1.7 - r2 * .6, r2, r2, "#f3f8fd", **F); hx, hy = x + dx * 2.4, by - r1 * 1.7 - r2 * 1.7 - r3 * .5; c.oval(hx, hy, r3, r3, WHITE, **F)
    [c.oval(hx + k * r3 * .36, hy - r3 * .15, r3 * .1, r3 * .1, DARK, **F) for k in (-1, 1)]; c.poly([(hx, hy + r3 * .06), (hx + r3 * .9, hy + r3 * (.24 + .3 * melt)), (hx, hy + r3 * .3)], ORANGE, **F); c.stroke([(hx - r3 * .4, hy + (.62 if melt else .46) * r3), (hx, hy + (.46 if melt else .62) * r3), (hx + r3 * .3, hy + (.6 if melt else .46) * r3)], DARK, w=3.4, smooth=True)
    [c.oval(x + dx, by - r1 * 1.7 - r2 * (.2 + .5 * i), 4.4, 4.4, DARK, **F) for i in range(3)]; c.stroke([(x + dx - r2 * .9, by - r1 * 1.7 - r2 * .8), (x - r2 * 1.9, by - r1 * 1.7 - r2 * (.4 if melt else 1.4))], BROWN, w=6); c.stroke([(x + dx + r2 * .9, by - r1 * 1.7 - r2 * .8), (x + r2 * 2, by - r1 * 1.7 - r2 * (.3 if melt else 1.4))], BROWN, w=6)
    c.poly(rect_pts(hx - r3 * 1.1, hy - r3 * .86, hx + r3 * 1.1, hy - r3 * .66), DARK, **F); c.poly(rect_pts(hx - r3 * .7, hy - r3 * 1.8, hx + r3 * .7, hy - r3 * .7), DARK, **F)


def gem(c, x, y, r, color="#7fd0f0"):
    """Nhẫn: vòng vàng + viên đá."""
    c.stroke(ellipse_pts(x, y, r, r, 40), GOLD, w=r * .24, closed=True); c.poly([(x - r * .5, y - r * 1.5), (x + r * .5, y - r * 1.5), (x + r * .8, y - r * 1.2), (x, y - r * .66), (x - r * .8, y - r * 1.2)], color, **F)


def fruit_tree(c, x, by, h, fruit=RED, n=9, color="#58b368"):
    """Cây ăn quả tán tròn, quả rải đều."""
    c.tube([(x, by), (x, by - h * .5)], h * .06, h * .045, "#8a5a3c", **F); c.shape(None, color, m=union(*[c.tube_mask([(x + a * h, by - b * h), (x + a * h + 1, by - b * h)], r * h, r * h) for a, b, r in ((0, .78, .22), (-.2, .62, .19), (.2, .62, .19), (0, .54, .19))]), **F)
    for a, b in ((-.26, .66), (-.1, .84), (.1, .7), (.25, .56), (-.04, .52), (.2, .8), (-.18, .5), (-.02, .69), (.08, .9), (-.3, .52), (.32, .68), (.1, .46))[:n]: c.oval(x + a * h, by - b * h, h * .042, h * .042, fruit, **F)


def crate(c, x, by, w, fruit=RED, n=5, color="#c98a4e", label=None):
    """Thùng gỗ thưa đựng trái cây; (x, by) = giữa đáy."""
    r = w / n * .5; [c.oval(x - w / 2 + r + i * 2 * r, by - w * .42, r * 1.02, r * 1.02, fruit, **F) for i in range(n)]; [c.oval(x - w / 2 + 2 * r + i * 2 * r, by - w * .42 - r * 1.3, r * 1.02, r * 1.02, tint(fruit, .08), **F) for i in range(n - 1)]
    [c.rrect(x - w * .54, by - w * .4 + i * w * .14, x + w * .54, by - w * .4 + i * w * .14 + w * .12, color, r=3, **F) for i in range(3)]; [c.rrect(x + k * w * .5 - w * .035, by - w * .42, x + k * w * .5 + w * .035, by + w * .01, tint(color, .2), r=3, **F) for k in (-1, 1)]
    if label: c.rrect(x - w * .2, by - w * .33, x + w * .2, by - w * .06, WHITE, r=4, **F); c.text((x, by - w * .185), label, w * .24, color=NAVY)


def banana(c, x, y, s, deg=0, color="#f7ce46", tip="#7a5a34", spots=0):
    """Quả chuối cong, tâm (x, y), dài s."""
    with turn(c, x, y, deg):
        c.shape([(x - s * .5, y - s * .16), (x - s * .34, y + s * .08), (x, y + s * .2), (x + s * .34, y + s * .1), (x + s * .5, y - s * .14), (x + s * .4, y - s * .1), (x + s * .24, y - s * .02), (x, y + s * .02), (x - s * .26, y - s * .04), (x - s * .4, y - s * .14)], color, **F); c.stroke([(x - s * .42, y - s * .08), (x - s * .24, y + s * .06), (x, y + s * .1), (x + s * .26, y + s * .05), (x + s * .42, y - s * .06)], tint(color, .16), w=s * .02, smooth=True)
        c.tube([(x - s * .46, y - s * .14), (x - s * .56, y - s * .26)], s * .035, s * .03, tip, **F); c.oval(x + s * .47, y - s * .13, s * .03, s * .03, tip, **F); r = random.Random(3)
        for i in range(spots): t = r.uniform(-.34, .34); c.oval(x + t * s, y + s * (.12 - .5 * t * t) + r.uniform(-.03, .03) * s, s * .02, s * .014, tip, **F)


def dress(c, x, y, w, color=PINK):
    """Váy liền treo, (x, y) = giữa vai."""
    c.poly([(x - w * .24, y), (x - w * .1, y), (x, y + w * .12), (x + w * .1, y), (x + w * .24, y), (x + w * .2, y + w * .34), (x + w * .16, y + w * .5), (x + w * .46, y + w * 1.3), (x - w * .46, y + w * 1.3), (x - w * .16, y + w * .5), (x - w * .2, y + w * .34)], color, **F); c.poly([(x - w * .17, y + w * .46), (x + w * .17, y + w * .46), (x + w * .18, y + w * .54), (x - w * .18, y + w * .54)], tint(color, .25), **F)


def coat(c, x, y, w, color=NAVY):
    """Áo khoác/vest treo, (x, y) = giữa vai."""
    c.poly([(x - w * .4, y + w * .1), (x - w * .14, y), (x + w * .14, y), (x + w * .4, y + w * .1), (x + w * .5, y + w * .86), (x + w * .34, y + w * .88), (x + w * .28, y + w * .4), (x + w * .28, y + w * 1.02), (x - w * .28, y + w * 1.02), (x - w * .28, y + w * .4), (x - w * .34, y + w * .88), (x - w * .5, y + w * .86)], color, **F); c.poly([(x - w * .12, y), (x + w * .12, y), (x, y + w * .44)], WHITE, **F); seg(c, x, y + w * .44, x, y + w * 1.0, tint(color, .25), 4); [c.oval(x + w * .06, y + w * (.56 + i * .16), w * .024, w * .024, GOLD, **F) for i in range(3)]


def hanger(c, x, y, w):
    """Móc áo, (x, y) = điểm treo."""
    c.stroke([(x, y), (x + w * .06, y + w * .06), (x, y + w * .12), (x, y + w * .2)], STEEL, w=4, smooth=True); c.stroke([(x - w * .36, y + w * .34), (x, y + w * .2), (x + w * .36, y + w * .34)], STEEL, w=5)


def pillt(c, x, y, r, color=WHITE):
    """Viên thuốc tròn có rãnh."""
    c.oval(x, y, r, r * .8, color, **F); seg(c, x - r * .6, y, x + r * .6, y, tint(color, .16), r * .16)


def cheese(c, x, by, w, color=YELLOW):
    """Miếng phô mai tam giác có lỗ."""
    c.poly([(x - w * .5, by), (x - w * .5, by - w * .26), (x + w * .5, by - w * .5), (x + w * .5, by)], color, **F); c.poly([(x - w * .5, by - w * .26), (x + w * .1, by - w * .62), (x + w * .5, by - w * .5)], tint(color, .12), **F); [c.oval(x + a * w, by - b * w, r * w, r * w, tint(color, .2), **F) for a, b, r in ((-.24, .12, .06), (.06, .22, .08), (.3, .12, .05), (.34, .33, .05))]


def mushroom(c, x, by, h, color=RED):
    c.tube([(x, by - h * .06), (x, by - h * .5)], h * .24, h * .2, "#fff6e0", **F); c.shape(None, color, m=ImageChops.multiply(c.mask(ellipse_pts(x, by - h * .46, h * .46, h * .46), False), c.mask(rect_pts(x - h, by - h * 1.2, x + h, by - h * .46), False)), **F); [c.oval(x + a * h, by - b * h, h * .05, h * .05, WHITE, **F) for a, b in ((-.22, .6), (.04, .76), (.24, .58))]


def carrot(c, x, y, L, deg=0):
    with turn(c, x, y, deg): c.shape([(x - L * .5, y), (x + L * .3, y - L * .15), (x + L * .42, y), (x + L * .3, y + L * .15)], ORANGE, **F); [c.stroke([(x + L * .38, y), (x + L * .56, y + k * L * .1), (x + L * .7, y + k * L * .16)], GREEN, w=L * .055, smooth=True) for k in (-1, 0, 1)]; [seg(c, x - L * a, y - L * .03, x - L * a + L * .06, y - L * .03, tint(ORANGE, .2), 3) for a in (.2, 0, -.2)]


def thermo(c, x, by, h, val, color=RED):
    """Nhiệt kế; (x, by) = đáy bầu, val 0..1."""
    r = h * .11; c.tube([(x, by - r), (x, by - h + r * .7)], r * .72, r * .72, "#cfd8ea", **F); c.oval(x, by - r, r * 1.25, r * 1.25, "#cfd8ea", **F); c.tube([(x, by - r), (x, by - h + r * .7)], r * .48, r * .48, WHITE, **F); top = by - r * 2 - (h - r * 3) * val; c.tube([(x, by - r), (x, top)], r * .48, r * .48, color, **F); c.oval(x, by - r, r, r, color, **F); [seg(c, x + r * .9, by - r * 2.6 - i * (h - r * 3.6) / 5, x + r * 1.7, by - r * 2.6 - i * (h - r * 3.6) / 5, "#9aa5c0", 3) for i in range(6)]


def tap(c, x, y, s, water=0):
    """Vòi nước, (x, y) = miệng vòi; water = chiều dài dòng nước."""
    if water: c.poly(rect_pts(x - s * .09, y, x + s * .09, y + water), "#6db6ea", **F)
    c.stroke([(x + s * .9, y - s * .5), (x + s * .3, y - s * .5), (x, y - s * .42), (x, y - s * .06)], STEEL, w=s * .2, smooth=False); c.rrect(x - s * .15, y - s * .1, x + s * .15, y + s * .02, tint(STEEL, .15), r=3, **F); c.poly(rect_pts(x + s * .46, y - s * .8, x + s * .56, y - s * .5), STEEL, **F); c.rrect(x + s * .3, y - s * .9, x + s * .72, y - s * .78, RED, r=4, **F)


def lifebuoy(c, x, y, r):
    c.oval(x, y, r, r * .8, WHITE, **F); [c.shape([(x + r * k0 * math.cos(math.radians(a + d)), y + r * .8 * k0 * math.sin(math.radians(a + d))) for k0, d in ((1, -16), (1, 0), (1, 16), (.5, 16), (.5, 0), (.5, -16))], RED, **F) for a in (45, 135, 225, 315)]; c.oval(x, y, r * .5, r * .4, "#5fa8dc", **F)


def lemon(c, x, y, r):
    c.oval(x, y, r, r, YELLOW, **F); c.oval(x, y, r * .84, r * .84, "#fff6c9", **F); [c.poly([(x, y), (x + r * .72 * math.cos(math.radians(a + 8)), y + r * .72 * math.sin(math.radians(a + 8))), (x + r * .72 * math.cos(math.radians(a + 52)), y + r * .72 * math.sin(math.radians(a + 52)))], "#ffe066", **F) for a in range(0, 360, 60)]


def laurel(c, x, y, r, color=GOLD):
    """Vòng nguyệt quế quanh (x, y)."""
    for k in (-1, 1):
        c.stroke([(x + k * r * math.sin(t), y + r * math.cos(t)) for t in [i * .24 for i in range(1, 11)]], color, w=r * .06, smooth=True)
        for i in range(1, 9): t = i * .29; px, py = x + k * r * math.sin(t), y + r * math.cos(t); a = math.degrees(math.atan2(-math.sin(t), k * math.cos(t))); [c.poly(rot([(px, py), (px + r * .16, py - r * .07), (px + r * .3, py), (px + r * .16, py + r * .07)], px, py, a + d), color, **F) for d in (-34, 34)]


def cloche(c, x, by, w, color="#c3cde0"):
    """Nắp đậy món ăn + đĩa."""
    c.oval(x, by, w * .56, w * .07, tint(color, .12), **F); c.shape(None, color, m=ImageChops.multiply(c.mask(ellipse_pts(x, by - w * .03, w * .46, w * .42), False), c.mask(rect_pts(x - w, by - w, x + w, by - w * .03), False)), **F); c.oval(x, by - w * .48, w * .05, w * .05, tint(color, .2), **F); c.stroke([(x - w * .3, by - w * .14), (x - w * .24, by - w * .28), (x - w * .12, by - w * .36)], WHITE, w=w * .03, smooth=True)


def coil(c, x, by, r, color="#aab4c8"):
    """Cuộn thép nhìn chéo."""
    c.poly([(x, by - 2 * r), (x + r * 1.1, by - 2 * r), (x + r * 1.1, by), (x, by)], tint(color, .1), **F); c.oval(x + r * 1.1, by - r, r * .62, r, tint(color, .1), **F); [seg(c, x + r * .1, by - r * (2 - k), x + r * 1.1, by - r * (2 - k), tint(color, .02), r * .05) for k in (.16, .5, 1.1, 1.6)]; c.oval(x, by - r, r * .62, r, color, **F); [c.stroke(ellipse_pts(x, by - r, r * .62 * k, r * k, 50), tint(color, .24), w=r * .035, closed=True) for k in (.9, .78, .66, .54)]; c.oval(x, by - r, r * .26, r * .42, "#4a5170", **F); c.poly(rect_pts(x + r * .5, by - 2 * r, x + r * .62, by), "#59607e", **F)


def pagoda(c, x, by, w, wall="#f3d9a8", roof=RED):
    """Chùa/đền cổ nhiều tầng mái cong, w = bề rộng tầng dưới."""
    c.rrect(x - w * .62, by - w * .08, x + w * .62, by, "#c9cfdb", r=5, **F); y = by - w * .08
    for k, (ww, hh) in enumerate(((1, .4), (.72, .3), (.46, .24))):
        a = w * ww / 2; h = w * hh; c.poly(rect_pts(x - a * .8, y - h, x + a * .8, y), wall, **F); n = 4 - k
        [c.poly(rect_pts(x - a * .8 + i * a * 1.6 / n - 3, y - h, x - a * .8 + i * a * 1.6 / n + 3, y), "#b9573f", **F) for i in range(n + 1)]
        if k == 0: c.rrect(x - w * .08, y - h * .8, x + w * .08, y, "#7d3b2c", r=4, **F)
        c.poly([(x - a * 1.24, y - h - w * .05), (x - a * 1.1, y - h + w * .015), (x + a * 1.1, y - h + w * .015), (x + a * 1.24, y - h - w * .05), (x + a * .74, y - h - w * .15), (x - a * .74, y - h - w * .15)], roof, **F); c.rrect(x - a * .78, y - h - w * .165, x + a * .78, y - h - w * .14, tint(roof, .25), r=3, **F); y -= h + w * .14
    c.poly([(x - w * .16, y + 4), (x + w * .16, y + 4), (x, y - w * .14)], roof, **F); c.oval(x, y - w * .15, w * .025, w * .04, GOLD, **F)


def shade_man(c, x, by, h, color="#b9c3d8", mark="?"):
    """Người lạ: bóng xám có dấu hỏi."""
    r = h * .17; c.oval(x, by - h + r, r, r, color, **F); c.shape([(x - h * .27, by), (x - h * .25, by - h * .45), (x - h * .1, by - h * .6), (x + h * .1, by - h * .6), (x + h * .25, by - h * .45), (x + h * .27, by)], color, **F); c.text((x, by - h * .28), mark, h * .36, color=WHITE)


def dyson(c, x, by, w, color=RED):
    """Máy hút bụi có bánh, x = tâm thân máy; trả về đầu ống."""
    c.shape([(x - w * .5, by - w * .12), (x - w * .46, by - w * .5), (x - w * .1, by - w * .66), (x + w * .34, by - w * .5), (x + w * .5, by - w * .12)], color, **F); c.rrect(x - w * .5, by - w * .2, x + w * .5, by - w * .06, tint(color, .2), r=8, **F); [wheel(c, x + k * w * .32, by - w * .1, w * .13) for k in (-1, 1)]; c.oval(x + w * .02, by - w * .38, w * .12, w * .12, WHITE, **F); return x + w * .36, by - w * .42


def mouth(f):
    """Tâm miệng của người vừa vẽ (dict trả về từ who/behind): để đưa thìa, ly, đồ ăn vào đúng miệng."""
    u, (x, y) = f["hu"], f["head"]
    return x + f["look"] * 2.3 * u, y + 5 * u


SIP = (2.4, -10, "grip", 215)  # tay phải ảnh cầm ly/chai kề miệng, dùng với look > 0 (tay trái: đổi 215 thành -35, look < 0)
SIPL = (2.4, -10, "grip", -35)


def sip(c, f, kind="glass", h=None, color="#6db6ea", d=1, tilt=12, fill=.95, skin=None):
    """Ly hoặc chai kề miệng người f. d = 1: đáy ly hướng sang phải (đi với tay phải SIP), -1: sang trái (SIPL).
    skin: màu da để vẽ các ngón tay ôm phía trước ly."""
    (x, y), u = mouth(f), f["hu"]
    h = h or (10.5 if kind == "glass" else 20) * u
    with turn(c, x, y, -d * (90 + tilt)):
        if kind == "glass":
            glass(c, x, y + h, h, fill, color, w=h * .29)
        else:
            bottle(c, x, y + h * 1.02, h, color)
    hx, hy = f["hands"][1 if d > 0 else 0]
    if skin:
        for i in range(3):
            c.tube([(hx + d * 2.6 * u, hy + (i * 1.5 - .6) * u), (hx - d * 1.6 * u, hy + (i * 1.5 - 1.6) * u)], 1.5 * u, 1.3 * u, skin, **F)
    return hx, hy


def lotus(c, name, x, by, h, L="front", R="front", face="smile", look=None, **k):
    """Người ngồi khoanh chân nhìn thẳng, by = mặt đất, h = chiều cao đứng."""
    u, bot = h / 100, k.get("bottom") or CAST[name].get("bottom", NAVY)
    f = who(c, name, x, by + 38 * u, h, L, R, face, look=look, legs="none", **k)
    hy = f["hy"]
    for s in (-1, 1):
        c.tube([(x + s * 4 * u, hy), (x + s * 19 * u, by - 5 * u)], 12 * u, 9.5 * u, tint(bot, .08), **F)
    for s in (1, -1):
        c.oval(x - s * 10 * u, by - 2.6 * u, 5 * u, 2.6 * u, DARK, **F)
        c.tube([(x + s * 19 * u, by - 5 * u), (x - s * 6 * u, by - 3 * u)], 9.5 * u, 6.5 * u, bot if s < 0 else tint(bot, .15), **F)
    return f


def gingham(c, x0, x1, y0, X0, X1, y1, color=RED, nx=9, ny=4):
    """Khăn trải dã ngoại kẻ ô: cạnh xa (x0..x1, y0), cạnh gần (X0..X1, y1)."""
    q = lambda i, j: (lerp((x0 + (x1 - x0) * i / nx, y0), (X0 + (X1 - X0) * i / nx, y1), j / ny))
    for i in range(nx):
        for j in range(ny):
            col = (WHITE, mix(color, WHITE, .5), color)[(i % 2 == 0) + (j % 2 == 0)]
            c.poly([q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)], col, **F)


def basket(c, x, by, w, color="#c98a4e"):
    """Giỏ mây dã ngoại có quai."""
    h = w * .5
    c.stroke(ellipse_pts(x, by - h, w * .36, w * .42, 24, 180, 360), tint(color, .2), w=w * .07)
    c.poly([(x - w / 2, by - h), (x + w / 2, by - h), (x + w * .42, by), (x - w * .42, by)], color, **F)
    for i in (1, 2):
        seg(c, x - w * (.5 - .027 * i), by - h + i * h / 3, x + w * (.5 - .027 * i), by - h + i * h / 3, tint(color, .18), w * .025)
    c.rrect(x - w * .54, by - h * 1.1, x + w * .54, by - h * .86, tint(color, .12), r=w * .04, **F)
