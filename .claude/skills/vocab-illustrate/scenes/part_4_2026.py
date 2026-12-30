"""Cảnh vẽ cho Part 4/2026/assets (10 cảnh)."""
from common import *


# but for perspective = Nhưng để khách quan mà nói...
@s("Part 4/2026/assets/vocabulary-but-for-perspective.webp")
def _(c):
    blob(c)
    ground(c, 150, 572, 110)
    who(c, "cy", 150, 566, 430, "hip", "point", "smile", role="lady")
    c.stroke([(300, 100), (770, 100)], NAVY, w=5)
    for x, h, col, t in ((400, 90, BLUE, "-5%"), (630, 340, "#aab4cc", "-20%")):
        c.poly([(x - 50, 104), (x + 50, 104), (x + 50, 104 + h), (x + 84, 104 + h), (x, 164 + h), (x - 84, 104 + h), (x - 50, 104 + h)], col, **F)
        c.text((x, 134 + h * .3), t, 34 if h > 100 else 32, color=WHITE)
    c.text((400, 62), "US", 40, color=BLUE)
    c.text((630, 62), "MARKET", 40, color=STEEL)
    okc(c, 400, 330, 34)


# as always = Như thường lệ
@s("Part 4/2026/assets/vocabulary-as-always.webp")
def _(c):
    for i, t in enumerate(("MON", "TUE", "WED", "THU")):
        a = 12 + i * 197
        c.rrect(a, 40, a + 186, 560, ("#dfe9fb", "#e4f5ea", "#fff0d6", "#f3e6fb")[i], r=18, **F)
        c.rrect(a + 28, 60, a + 158, 104, NAVY, r=10, **F)
        c.text((a + 93, 82), t, 28, color=WHITE)
        clock_(c, a + 93, 160, 36, 8, 0)
        f = who(c, "fay", a + 86, 540, 330, "down", (9, 7, "grip"), "happy", look=.5)
        x, y = f["hands"][1]
        cup(c, x + 6, y + 22, 58)


# municipal = thuộc về đô thị, thuộc chính quyền địa phương
@s("Part 4/2026/assets/vocabulary-municipal.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((120, 80, .8), (690, 100, .9)))
    flag(c, 400, 150, 130, RED)
    hall(c, 400, 450, 420, sign="CITY HALL")
    c.oval(150, 530, 130, 42, "#e6edf8", **F)
    c.oval(150, 528, 114, 33, "#5fb8e0", **F)
    for i in range(2):
        c.stroke([(80 + i * 60, 526), (100 + i * 60, 518), (120 + i * 60, 526), (140 + i * 60, 518)], WHITE, w=4, smooth=True)
    bus(c, 640, 575, 230, BLUE, n=4)
    bush_tree(c, 60, 450, 130)
    bush_tree(c, 740, 450, 130)


# the margin for error is zero = không có chỗ cho sai sót
@s("Part 4/2026/assets/vocabulary-the-margin-for-error-is-zero.webp")
def _(c):
    full(c, "#fde6cf")
    sun(c, 640, 110, 50, ORANGE, False)
    c.poly([(-5, 330), (150, 330), (190, 605), (-5, 605)], "#b9774a", **F)
    c.poly([(805, 330), (650, 330), (610, 605), (805, 605)], "#b9774a", **F)
    c.poly([(-5, 330), (150, 330), (156, 370), (-5, 370)], "#8fc48f", **F)
    c.poly([(805, 330), (650, 330), (644, 370), (805, 370)], "#8fc48f", **F)
    c.stroke([(140, 336), (400, 352), (660, 336)], DARK, w=5, smooth=True)
    f = who(c, "max", 390, 352, 280, (26, 2, "grip"), (26, 2, "grip"), "worried", look=.6, legs="walk", top=RED)
    drops(c, f)
    (a, b), (d, e) = f["hands"]
    c.stroke([(a - 120, b + 24), ((a + d) / 2, b - 4), (d + 120, e + 24)], BROWN, w=8, smooth=True)
    for x in (330, 400, 470):
        cloud(c, x, 560, .7, "#f7d5b5")


# act up = trục trặc (máy); quấy phá
@s("Part 4/2026/assets/vocabulary-act-up.webp")
def _(c):
    blob(c, "#fdeae6")
    f = behind(c, "an", 210, 420, 460, "head", "shrug", "angry", look=.8)
    desk(c, 50, 420, 760)
    r = laptop(c, 540, 420, 320, "#2f3a5c")
    for x in (490, 590):
        c.oval(x, 310, 16, 20, RED, **F)
    c.stroke([(466, 278), (512, 294)], RED, w=8)
    c.stroke([(614, 278), (568, 294)], RED, w=8)
    c.stroke([(490, 370), (510, 356), (530, 372), (550, 356), (570, 372), (590, 356)], WHITE, w=6)
    for x, y, rr in ((560, 190, 22), (590, 150, 30), (556, 104, 26)):
        c.oval(x, y, rr, rr * .9, "#b4bacb", **F)
    bolt(c, 400, 250, 70)
    bolt(c, 700, 240, 70)
    qm(c, 330, 110, 70, RED, 0, "?!")


# on-demand = theo yêu cầu, khi cần thiết
@s("Part 4/2026/assets/vocabulary-on-demand.webp")
def _(c):
    room(c, "#2f3a73", "#25306b", 520, "#26305f")
    r = tv(c, 520, 420, 440, "#141a40")
    for i in range(6):
        x, y = 336 + (i % 3) * 124, 186 + (i // 3) * 106
        c.rrect(x, y, x + 112, y + 92, (RED, BLUE, GREEN, YELLOW, PURPLE, TEAL)[i], r=6, **F)
        if i == 1:
            c.stroke(rr(x - 3, y - 3, x + 115, y + 95, 8), WHITE, w=7, closed=True)
            c.poly([(x + 42, y + 24), (x + 78, y + 46), (x + 42, y + 68)], WHITE, **F)
    f = who(c, "leo", 160, 730, 440, "down", (20, -4, "grip"), "happy", look=.9, legs="none", top="#dfe8f6")
    x, y = f["hands"][1]
    c.rrect(x - 8, y - 40, x + 16, y + 26, DARK, r=6, angle=30, **F)
    for i in range(3):
        c.stroke(ellipse_pts(x + 20, y - 40, 22 + i * 16, 22 + i * 16, 12, -80, 0), YELLOW, w=5)
    c.rrect(-10, 500, 330, 620, BLUE, r=20, **F)
    popcorn(c, 270, 510, 80)
    c.oval(690, 90, 44, 44, YELLOW, **F)
    c.text((690, 90), "24/7", 26, color=NAVY)


# tune in to = Xem hoặc nghe một chương trình phát sóng
@s("Part 4/2026/assets/vocabulary-tune-in-to.webp")
def _(c):
    blob(c, "#fff0dd")
    c.rrect(250, 210, 680, 460, ORANGE, r=30, **F)
    c.rrect(262, 222, 668, 448, tint(ORANGE, .1), r=24, **F)
    seg(c, 620, 214, 700, 80, STEEL, 8)
    c.oval(700, 80, 9, 9, RED, **F)
    c.oval(370, 340, 82, 82, DARK, **F)
    c.oval(370, 340, 62, 62, "#565370", **F)
    c.oval(370, 340, 22, 22, DARK, **F)
    c.rrect(480, 250, 646, 310, "#fff8dc", r=6, **F)
    for i in range(9):
        seg(c, 494 + i * 17, 262, 494 + i * 17, 280 if i % 2 else 290, NAVY, 3)
    seg(c, 560, 254, 560, 306, RED, 5)
    c.oval(610, 380, 40, 40, CREAM, **F)
    seg(c, 610, 380, 632, 352, DARK, 7)
    c.oval(510, 380, 22, 22, CREAM, **F)
    hand(c, 690, 440, 11, 218, "grip", SKIN[1])
    c.tube([(790, 540), (694, 446)], 40, 30, TEAL, **F)
    for i in range(3):
        c.stroke(ellipse_pts(250, 340, 40 + i * 34, 60 + i * 40, 16, 130, 230), RED, w=8)
    note(c, 120, 170, 60, PURPLE)
    note(c, 200, 110, 46, BLUE)
    c.text((420, 520), "FM 99.5", 40, color=NAVY)


# chair = chủ tọa, chủ tịch (cuộc họp)
@s("Part 4/2026/assets/vocabulary-chair.webp")
def _(c):
    blob(c)
    f = behind(c, "nan", 400, 330, 400, "hip", "finger", "neutral", look=.2, jacket=NAVY, top="#f3f6fc")
    for n, x, d in (("jo", 110, 1), ("di", 230, 1), ("hal", 570, -1), ("fay", 690, -1)):
        (who(c, n, x, 562, 360, "down", "down", "smile", look=.9 * d) if x in (110, 690) else behind(c, n, x, 370, 360, "front", "front", "smile", look=.9 * d))
    c.poly([(210, 330), (590, 330), (770, 580), (30, 580)], WOOD, **F)
    c.poly([(210, 330), (590, 330), (602, 346), (198, 346)], mix(WOOD, WHITE, .25), **F)
    gavel(c, 330, 420, 130, -24)
    mug(c, 520, 420, 44)
    for x, y in ((180, 470), (290, 520), (520, 520), (630, 470)):
        c.poly([(x - 34, y - 14), (x + 30, y - 14), (x + 38, y + 16), (x - 40, y + 16)], WHITE, **F)


# inappropriate = Không phù hợp
@s("Part 4/2026/assets/vocabulary-inappropriate.webp")
def _(c):
    full(c, "#4a3f6b", "#6a4a56", 470)
    for x in (130, 400, 670):
        c.stroke([(x, -5), (x, 60)], GOLD, w=4)
        c.poly([(x - 50, 100), (x + 50, 100), (x + 24, 60), (x - 24, 60)], GOLD, **F)
        c.glow(x, 116, 20, "#fff1c4", .9)
    who(c, "hal", 110, 566, 400, "down", "cheek", "surprised", look=.9, jacket=DARK, tie=DARK)
    who(c, "ivy", 230, 566, 380, "cheek", "down", "surprised", look=.9, jacket=None, top=PURPLE, skirt=PURPLE)
    who(c, "gus", 690, 566, 400, "point", "hip", "angry", look=-.9, jacket=DARK, tie=DARK, top="#dfe8f6")
    f = who(c, "leo", 450, 570, 420, "hip", "wave", "cool", look=.4, sleeves="short", top=YELLOW, skirt=None, bottom=SKIN[0], shoes=ORANGE, hat_="straw")
    u, X = f["u"], 450
    c.poly([(X - 9.4 * u, f["hy"] - 2 * u), (X + 9.4 * u, f["hy"] - 2 * u), (X + 11 * u, f["hy"] + 17 * u), (X + 1.4 * u, f["hy"] + 17 * u), (X, f["hy"] + 8 * u), (X - 1.4 * u, f["hy"] + 17 * u), (X - 11 * u, f["hy"] + 17 * u)], RED, **F)
    for a, b in ((-6, 4), (5, 3), (-7, 12), (7, 12)):
        flower(c, X + a * u, f["hy"] + (b + 5) * u, 20, WHITE, 6)
    c.stroke(ellipse_pts(X, 330, 78, 34, 40), WHITE, w=26, closed=True)
    for k in range(6):
        a = math.radians(k * 60)
        c.oval(X + 78 * math.cos(a), 330 + 34 * math.sin(a), 12, 12, RED, **F)


# compromise = thỏa hiệp; làm tổn hại
@s("Part 4/2026/assets/vocabulary-compromise.webp")
def _(c):
    split(c, "#ffe6d1", "#dcebfa", line=None)
    ground(c, 400, 574, 330)
    f = who(c, "max", 246, 566, 440, "down", (27, 4, "open"), "smile", look=.9, top=RED)
    g = who(c, "cy", 556, 566, 430, (27, 4, "open"), "down", "smile", look=-.9, top=BLUE)
    say(c, 150, 80, 170, 92, (210, 150), "28°", size=52, ink=RED)
    say(c, 650, 80, 170, 92, (590, 150), "20°", size=52, ink=BLUE)
    c.rrect(316, 110, 484, 240, NAVY, r=22, **F)
    c.rrect(332, 126, 468, 224, "#eaf2fd", r=12, **F)
    c.text((400, 176), "24°", 58, color=GREEN)
