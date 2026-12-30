"""Cảnh vẽ cho Part 7/2026/assets (206 cảnh)."""
from common import *


# Indeed = thật vậy; quả thực
@s("Part 7/2026/assets/vocabulary-indeed.webp")
def _(c):
    blob(c)
    board(c, 250, 50, 760, 420)
    r = 170
    X, Y = 505, 235
    [c.stroke(ellipse_pts(X, Y, q * 1.25, q * .9, 50, a0, a0 + 316), NAVY, w=9) for q, a0 in ((180, 20), (142, 150), (104, 280), (66, 60), (28, 200))]
    c.oval(505, 235, 11, 11, RED, **F)
    who(c, "leo", 660, 590, 330, "head", "down", "confused", look=-.7)
    f = who(c, "nan", 140, 585, 420, "hip", "point", "smile", look=.8)
    say(c, 130, 84, 190, 96, (140, 164), "Yes, it is!", size=32, ink=GREEN)


# solely = hoàn toàn, duy nhất
@s("Part 7/2026/assets/vocabulary-solely.webp")
def _(c):
    full(c, "#eef0f8", "#c3cade", 480)
    for i, (f_, on) in enumerate(((lambda x, y: heart(c, x, y, 40, "#c3c8d6"), 0), (lambda x, y: (bars(c, x - 44, y + 40, (30, 54, 80), 24, 8, (GREEN, GREEN, GREEN)), tick(c, x + 0, y - 60, 0.1)), 1), (lambda x, y: say(c, x, y - 6, 90, 60, (x - 20, y + 50), "...", "#d8dce6", 40, "#9aa3b9"), 0), (lambda x, y: coin(c, x, y, 40, "#c3c8d6"), 0))):
        x = 240 + i * 150
        c.rrect(x - 64, 90, x + 64, 250, WHITE if on else "#e0e4ee", r=14, **F)
        f_(x, 170)
        if on:
            c.stroke(rr(x - 64, 90, x + 64, 250, 14), GREEN, w=9, closed=True)
            okc(c, x + 60, 92, 28)
        else:
            seg(c, x - 56, 242, x + 56, 98, "#d98a82", 8)
    f = None
    f = who(c, "ivy", 390, 590, 310, "chin", "upopen", "smile", look=0, role="lady")
    gavel(c, 620, 500, 150, -30)


# respective = tương ứng
@s("Part 7/2026/assets/vocabulary-respective.webp")
def _(c):
    full(c, "#f1f3fa", "#c3cade", 470)
    for x, n, col, k in ((150, "leo", RED, 0), (400, "ivy", BLUE, 1), (650, "jo", GREEN, 2)):
        door(c, x, 470, 150, 330, col, sign=None)
        c.rrect(x - 50, 84, x + 50, 124, WHITE, r=6, **F)
        bust(c, n, x, 200, 34, "smile", WHITE)
        who(c, n, x + 0, 590, 260, "wave", "down", "smile", look=0, top=col, legs="walk")
        leader(c, [(x + 74, 560), (x + 74, 486)], col, w=9, head=28)
        c.text((x, 105), "ABC"[k], 34, color=col)


# carry out = thực hiện; tiến hành
@s("Part 7/2026/assets/vocabulary-carry-out.webp")
def _(c):
    outdoor(c, 450, sun_=None, clouds=((700, 70, .8),))
    f = who(c, "eva", 120, 585, 400, "hip", (15, 6, "grip"), "happy", look=.8, hat_="hard")
    x, y = f["hands"][1]
    clipb(c, x + 24, y - 20, 100, 130, 0, 4, "vvv ")
    leader(c, [(280, 250), (360, 250)], ORANGE, w=15, head=44)
    r = random.Random(1)
    c.rrect(420, 540, 760, 560, "#a98f6a", r=4, **F)
    bricks(c, 440, 330, 740, 540)
    c.rrect(560, 420, 630, 540, BROWN, r=3, **F)
    [c.rrect(x, 380, x + 60, 440, GLASS, r=3, **F) for x in (470, 660)]
    c.poly([(420, 330), (590, 200), (760, 330)], "#e9d2ae", **F)
    c.poly([(420, 330), (590, 200), (590, 330)], RED, **F)
    f = who(c, "max", 700, 300, 170, (12, 4, "grip"), "wave", "happy", look=-.8, role="worker")
    x, y = f["hands"][0]
    hammer(c, x, y, 50, 40)
    f = who(c, "jo", 350, 590, 270, "hip", (17, 0, "grip"), "happy", look=.8, role="worker")
    x, y = f["hands"][1]
    c.rrect(x - 4, y - 30, x + 60, y + 2, "#c96a50", r=2, **F)


# entitle = cho phép, trao quyền, cấp đặc quyền
@s("Part 7/2026/assets/vocabulary-entitle.webp")
def _(c):
    full(c, "#fff1dc", "#dcb58a", 470)
    f = behind(c, "max", 590, 400, 390, (21, 2, "grip"), "front", "happy", look=-.8, role="waiter")
    desk(c, 330, 400, 780, RED)
    x, y = f["hands"][0]
    g = who(c, "cy", 170, 585, 420, "wave", (20, 2, "grip"), "happy", look=.9)
    X, Y = g["hands"][1]
    ticket(c, X + 10, Y - 14, 96, -8, text="TICKET")
    glass(c, x - 4, y + 34, 90, .8, ORANGE, True)
    curve(c, (X + 20, Y - 70), (x - 10, y - 80), -50, GREEN, 9, 28)
    tag(c, 620, 80, "FREE", GREEN, 56)
    [bottle(c, 700 + i * 34, 400, 90, col) for i, col in enumerate((GREEN, BLUE))]


# backed by = được hậu thuẫn, được bảo đảm bởi
@s("Part 7/2026/assets/vocabulary-backed-by.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 350)
    for n, x, h, r in (("hal", 90, 440, "suit"), ("nan", 210, 420, "lady"), ("gus", 330, 440, "suit")):
        f = who(c, n, x, 566, h, "hip" if x < 300 else "hip", (18, 0, "open", 0), "smile", look=.9, role=r)
    rocket(c, 600, 300, 230, 40)
    f = who(c, "jo", 520, 575, 260, "cheer", "wave", "laugh", look=.6, top=ORANGE)
    sack(c, 680, 574, 100)
    [coin(c, a, b, 20) for a, b in ((430, 230), (440, 170))]


# minor = nhỏ, không quan trọng
@s("Part 7/2026/assets/vocabulary-minor.webp")
def _(c):
    outdoor(c, 470, sun_=(80, 80), clouds=((250, 60, .7),))
    tower(c, 480, 560, 280, 440, "#fbe3bd", 5, 6, roof=BLUE)
    c.stroke([(376, 480), (388, 500), (380, 516), (392, 534)], BROWN, w=5, smooth=False)
    c.stroke(ellipse_pts(384, 507, 44, 44, 40), RED, w=6, closed=True)
    f = who(c, "max", 220, 588, 370, "hip", (22, 3, "grip"), "smile", look=.8, role="worker")
    x, y = f["hands"][1]
    brush(c, x + 50, y + 47, 60, 220, STEEL)
    c.rrect(660, 90, 780, 170, WHITE, r=12, **F)
    c.text((720, 131), "$5", 54, color=GREEN)
    okc(c, 768, 92, 24)
    bucket(c, 320, 588, 46, STEEL)


# convey = truyền tải
@s("Part 7/2026/assets/vocabulary-convey.webp")
def _(c):
    blob(c)
    ground(c, 180, 574, 120)
    ground(c, 620, 574, 120)
    who(c, "eva", 180, 566, 370, "chest", (17, -4, "open"), "happy", look=.9)
    who(c, "jo", 620, 566, 380, (14, 2, "open"), "chest", "happy", look=-.9)
    [(c.shape(ellipse_pts(x, 90, 92, 62, 30), WHITE, **F), c.stroke(ellipse_pts(x, 90, 92, 62, 40), LINE, w=4, closed=True), sun(c, x - 26, 84, 16), heart(c, x + 32, 94, 24)) for x in (180, 620)]
    [heart(c, x, y, k, col) for x, y, k, col in ((340, 330, 20, "#f7b2ab"), (400, 318, 26, "#f08a80"), (470, 326, 32, RED))]
    curve(c, (290, 100), (510, 100), -40, ORANGE, 11, 34)


# concrete example = ví dụ cụ thể
@s("Part 7/2026/assets/vocabulary-concreteexample.webp")
def _(c):
    room(c, "#eef4ee")
    board(c, 60, 50, 420, 330, "#4f9b7d", BROWN)
    c.text((240, 130), "2 + 1 = 3", 60, color=WHITE)
    f = who(c, "ivy", 500, 585, 420, (20, 4, "open"), (20, 0, "open", 0), "happy", look=.4, role="lady")
    (a, b), (x, y) = f["hands"]
    desk(c, 60, 430, 420, WOOD)
    [apple(c, q, 402, 27, col) for q, col in ((110, RED), (170, RED), (290, GREEN))]
    c.text((230, 402), "+", 54, color=NAVY)
    f = who(c, "boy", 690, 590, 290, "cheek", "pointup", "happy", look=-.8)
    bulb(c, 620, 150, 40)


# need to contract it out = cần thuê ngoài
@s("Part 7/2026/assets/vocabulary-contractout.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 400, 605), "#eef0fb", **F)
    c.poly(rect_pts(-5, 490, 400, 605), "#c9b48a", **F)
    c.poly(rect_pts(400, -5, 805, 605), SKY, **F)
    c.poly(rect_pts(400, 490, 805, 605), GRASS, **F)
    c.poly(rect_pts(392, -5, 410, 605), "#8b93ad", **F)
    pile(c, 90, 580, 20, 130)
    f = who(c, "gus", 240, 585, 410, "head", (24, 2, "grip"), "tired", look=.9, role="suit")
    drops(c, f, -1)
    x, y = f["hands"][1]
    van(c, 680, 480, 220, ORANGE, text="PRO")
    g = who(c, "bo", 540, 588, 400, (21, 3, "grip"), "thumb", "happy", look=-.9, role="worker")
    c.rrect(x + 6, y - 50, x + 86, y + 50, WHITE, r=4, **F)
    c.stroke(rr(x + 6, y - 50, x + 86, y + 50, 4), LINE, w=3, closed=True)
    [seg(c, x + 18, y - 32 + i * 16, x + 72, y - 32 + i * 16, GREY, 6) for i in range(4)]
    c.stroke([(x + 20, y + 36), (x + 34, y + 26), (x + 46, y + 38), (x + 66, y + 28)], BLUE, w=4, smooth=True)
    curve(c, (300, 130), (520, 130), -60, GREEN, 11, 34)


# critical = then chốt, cực kỳ quan trọng
@s("Part 7/2026/assets/vocabulary-critical.webp")
def _(c):
    blob(c)
    r = random.Random(3)
    c.rrect(240, 560, 560, 580, "#aab4cc", r=5, **F)
    for j in range(8):
        for i in range(3):
            if j == 0 and i != 1:
                continue
            c.rrect(310 + i * 60, 510 - j * 50, 366 + i * 60, 556 - j * 50, RED if j == 0 else (WOOD, "#e6bd84", "#c98a4e")[(i + j) % 3], r=4, **F)
    c.text((398, 534), "!", 38, color=WHITE)
    f = who(c, "eva", 130, 580, 410, (4, 2, "open"), (25, 14, "open", 0), "shout", look=.8)
    drops(c, f, -1)
    who(c, "leo", 670, 580, 380, "cheek", "cheek", "surprised", look=-.8)
    marks(c, 398, 534, 0, 60, 90, 3, 26, RED, 7)
    marks(c, 398, 534, 180, 60, 90, 3, 26, RED, 7)


# purified = đã lọc sạch, đã tinh chế
@s("Part 7/2026/assets/vocabulary-purified.webp")
def _(c):
    blob(c)
    c.rrect(60, 200, 230, 470, "#eaf3fb", r=12, **F)
    c.poly(rect_pts(68, 270, 222, 462), "#a8855a", **F)
    [c.oval(x, y, r, r, "#6d5236", **F) for x, y, r in ((100, 320, 9), (150, 380, 7), (190, 300, 8), (120, 430, 10), (180, 430, 7), (90, 380, 6), (200, 360, 9))]
    c.stroke(rr(60, 200, 230, 470, 12), "#aab8d6", w=6, closed=True)
    noc(c, 145, 150, 34)
    c.stroke([(230, 330), (300, 330)], STEEL, w=22)
    c.stroke([(500, 330), (570, 330)], STEEL, w=22)
    c.rrect(300, 200, 500, 470, NAVY, r=18, **F)
    [c.rrect(320, 224 + i * 78, 480, 288 + i * 78, col, r=6, **F) for i, col in enumerate(("#c9b48a", "#8b93ad", "#dfe6f4"))]
    [c.oval(340 + (i % 7) * 20, 240 + (i // 7) * 16, 5, 5, "#a08a60", **F) for i in range(21)]
    [seg(c, 330 + i * 20, 378 + 14, 330 + i * 20, 430, "#b9c6de", 4) for i in range(8)]
    c.rrect(570, 200, 740, 470, "#eaf6ff", r=12, **F)
    c.poly(rect_pts(578, 270, 732, 462), "#8fd0f3", **F)
    c.stroke(rr(570, 200, 740, 470, 12), "#aab8d6", w=6, closed=True)
    sparkles(c, [(620, 330), (690, 400), (650, 240)], WHITE, 22)
    okc(c, 655, 150, 34)
    leader(c, [(330, 530), (470, 530)], BLUE, w=13, head=36)


# whimsical = kỳ quặc dễ thương, ngộ nghĩnh, bay bổng
@s("Part 7/2026/assets/vocabulary-whimsical.webp")
def _(c):
    full(c, "#3a3f78")
    [c.oval(30 + i * 131 % 760, 20 + i * 71 % 380, 3.4, 3.4, "#fff4cf", **F) for i in range(26)]
    moon(c, 660, 120, 60)
    fish(c, 390, 290, 300, ORANGE, 1)
    wing(c, 380, 270, 60, 1, "#ffe3c0")
    cat(c, 380, 232, 150, "#8b8fa8")
    X, Y = 380, 104
    c.rrect(X - 44, Y - 8, X + 44, Y + 4, PURPLE, r=4, **F)
    c.rrect(X - 28, Y - 62, X + 28, Y - 4, PURPLE, r=4, **F)
    c.rrect(X - 28, Y - 22, X + 28, Y - 8, YELLOW, r=2, **F)
    umbrella(c, 160, 200, 70, RED, 90)
    snail(c, 160, 320, 90, TEAL)
    c.poly([(400, 570), (90, 540), (120, 440), (400, 480), (680, 440), (710, 540)], WHITE, **F)
    c.poly([(400, 584), (80, 552), (90, 536), (400, 568), (710, 536), (720, 552)], RED, **F)
    seg(c, 400, 480, 400, 570, "#c3cade", 5)
    [star(c, x, y, k) for x, y, k in ((250, 400, 16), (560, 390, 20), (620, 260, 13), (90, 110, 15))]
    [flower(c, x, 470 - 0, 70, col) for x, col in ((200, PINK), (600, YELLOW))]


# biweekly = hai tuần một lần
@s("Part 7/2026/assets/vocabulary-biweekly.webp")
def _(c):
    blob(c)
    box_(c, 90, 60, 640, 540, WHITE, 16)
    c.poly(rect_pts(90, 60, 640, 130), RED, **F)
    [c.text((132 + i * 78, 96), t, 32, color=WHITE) for i, t in enumerate("MTWTFSS")]
    for j in range(4):
        for i in range(7):
            on = i == 4 and j in (1, 3)
            c.rrect(98 + i * 78, 140 + j * 98, 168 + i * 78, 230 + j * 98, "#ffe08a" if on else "#f3f6fc", r=8, **F)
            (coins(c, 133 + i * 78, 222 + j * 98, 5, 26) if on else None)
    (c.stroke([(660, 290), (700, 380), (668, 474)], GREEN, w=9, smooth=True), c.poly([(640, 474), (690, 494), (684, 446)], GREEN, **F))
    c.text((740, 384), "14", 54, color=GREEN)
    c.text((740, 424), "days", 30, color=GREEN)


# intensive = chuyên sâu
@s("Part 7/2026/assets/vocabulary-intensive.webp")
def _(c):
    room(c, "#fff0dd")
    cal(c, 140, 130, 180, 170, {i: ORANGE for i in range(30)}, title="8 H / DAY", cols=6, rows=5)
    f = behind(c, "di", 430, 430, 420, "head", (8, 13, "grip"), "think", look=.3)
    drops(c, f, -1)
    drops(c, f, 1)
    desk(c, 60, 430, 740)
    x, y = f["hands"][1]
    pen(c, x + 2, y + 10, 56, -112, RED)
    openbook(c, 420, 424, 130)
    y0 = books(c, 150, 430, 7, 120)
    y1 = books(c, 660, 430, 8, 120, seed=5)
    [say(c, x, y, 110, 60, (x + d, y + 54), t, size=30, ink=col) for x, y, d, t, col in ((620, 90, -20, "¡Hola!", RED), (720, 180, -30, "¿Qué?", BLUE), (300, 90, 20, "Sí", GREEN))]
    mug(c, 560, 430, 44, RED)


# had fallen behind = đã bị chậm trễ
@s("Part 7/2026/assets/vocabulary-fallenbehind.webp")
def _(c):
    full(c, "#dfe9f7", "#c3cfe4", 556)
    c.rrect(60, 40, 740, 320, WHITE, r=16, **F)
    [c.text((90, y), t, 36, color=NAVY, anchor="lm") for y, t in ((130, "PLAN"), (240, "NOW"))]
    [c.rrect(210, y - 24, 700, y + 24, "#e6ebf5", r=20, **F) for y in (130, 240)]
    c.rrect(210, 106, 610, 154, GREEN, r=20, **F)
    c.rrect(210, 216, 370, 264, RED, r=20, **F)
    [seg(c, 610, y, 610, y + 14, NAVY, 4) for y in range(160, 290, 26)]
    leader(c, [(400, 240), (596, 240)], ORANGE, w=9, head=26)
    leader(c, [(520, 240), (384, 240)], ORANGE, w=9, head=26)
    f = who(c, "bo", 160, 590, 240, "cheek", "cheek", "worried", look=.8, role="worker")
    drops(c, f)
    cloud(c, 640, 400, 1.2, "#7d8cab")
    bolt(c, 640, 480, 70)
    rain(c, 570, 720, 440, 540, 14)
    [c.rrect(300 + i * 60, 560 - j * 40, 354 + i * 60, 594 - j * 40, "#c9a98a", r=3, **F) for i in range(4) for j in range(2) if not (j == 1 and i > 1)]


# as it turned out = hóa ra là, cuối cùng thì
@s("Part 7/2026/assets/vocabulary-asitturnedout.webp")
def _(c):
    room(c, "#eef0f8")
    c.rrect(390, 60, 770, 480, "#dfe8f5", r=4, **F)
    desk(c, 450, 380, 730, WOOD, 480)
    [c.rrect(x - 26, 290, x + 26, 380, "#aab8d6", r=12, **F) for x in (500, 590, 680)]
    c.rrect(440, 110, 740, 200, WHITE, r=8, **F)
    c.text((590, 156), "CANCELED", 44, color=RED)
    f = who(c, "an", 200, 585, 420, (8, 14, "grip"), "head", "surprised", look=.8, tie=RED, top="#dfe8f6")
    drops(c, f, -1)
    x, y = f["hands"][0]
    case_(c, x, y + 84, 100)
    [c.stroke([(384, 70), (384, 480)], "#8b93ad", w=12)]
    clock_(c, 290, 100, 40, 9, 0)
    c.text((330, 210), "!?", 60, color=ORANGE)


# manage to + V = đã xoay xở/cố gắng để làm được
@s("Part 7/2026/assets/vocabulary-managedto.webp")
def _(c):
    outdoor(c, 460, sun_=(700, 80), clouds=((330, 60, .8),))
    bricks(c, 330, 250, 520, 540, "#c96a50")
    c.rrect(320, 236, 530, 262, tint("#c96a50", .15), r=4, **F)
    f = who(c, "jo", 425, 240, 190, "cheer", "cheer", "laugh", look=0, top=YELLOW)
    drops(c, f, -1)
    drops(c, f, 1)
    [(c.stroke([(70, 560), (150, 560 - h), (260, 560)], "#b9c2d8", w=6, smooth=True)) for h in (120, 210)]
    [xmark(c, x, y, 28, RED) for x, y in ((100, 420), (170, 330))]
    curve(c, (90, 540), (320, 200), -110, GREEN, 9, 28)
    okc(c, 250, 130, 34)
    flag(c, 660, 540, 200, RED)


# creased = nhăn, có nếp gấp
@s("Part 7/2026/assets/vocabulary-creased.webp")
def _(c):
    room(c, "#eef4f8")
    c.stroke([(480, 70), (480, 50), (500, 40), (510, 56)], STEEL, w=6, smooth=True)
    c.stroke([(390, 120), (480, 76), (570, 120)], STEEL, w=7)
    shirt(c, 480, 290, 380, "#a9c9ee")
    r = random.Random(5)
    [c.stroke([(400 + r.random() * 150, 170 + i * 26), (430 + r.random() * 120, 184 + i * 26), (410 + r.random() * 150, 196 + i * 26)], "#6f97c9", w=5, smooth=False) for i in range(9)]
    [c.stroke(p, "#6f97c9", w=5) for p in ([(330, 200), (360, 220), (346, 240)], [(610, 196), (634, 220), (616, 238)])]
    who(c, "leo", 160, 585, 420, "head", "point", "worried", look=.8)
    iron(c, 690, 560, 130, RED)
    steam(c, 690, 480, 40)
    luggage(c, 270, 585, 110, ORANGE)


# outgrow = lớn hơn (so với), đã không còn vừa/phù hợp nữa
@s("Part 7/2026/assets/vocabulary-outgrow.webp")
def _(c):
    outdoor(c, 460, sun_=(90, 70), clouds=())
    c.rrect(50, 270, 330, 540, "#fbe3bd", r=3, **F)
    c.poly(rect_pts(66, 300, 314, 528), "#fff7e6", **F)
    c.rrect(40, 256, 340, 280, RED, r=3, **F)
    for i, (n, x, y) in enumerate((("gus", 100, 500), ("di", 160, 500), ("jo", 220, 500), ("ivy", 280, 500))):
        behind(c, n, x, y - 60, 260, "front", "front", "worried" if i % 2 else "surprised", look=(190 - x) / 90)
    c.rrect(66, 450, 314, 528, WOOD, r=3, **F)
    [behind(c, n, x, 262, 200, "wave" if d < 0 else "front", "wave" if d > 0 else "front", "surprised", look=d * .6) for n, x, d in (("bo", 120, -1), ("eva", 250, 1))]
    c.rrect(40, 256, 340, 280, RED, r=3, **F)
    laptop(c, 130, 450, 60, back=True)
    laptop(c, 240, 450, 60, back=True)
    leader(c, [(370, 400), (460, 400)], ORANGE, w=16, head=44)
    tower(c, 630, 540, 230, 420, BLUE, 5, 6)


# high-resolution video = video độ phân giải cao
@s("Part 7/2026/assets/vocabulary-highres.webp")
def _(c):
    full(c, "#dfe8f5", "#aab8d6", 520)
    c.rrect(130, 180, 670, 510, DARK, r=14, **F)
    c.poly(rect_pts(148, 198, 652, 492), SKY, **F)
    c.poly(rect_pts(148, 430, 652, 492), GRASS, **F)
    mountain(c, 520, 440, 260, 190, "#8fa3c9")
    sun(c, 600, 250, 24)
    [flower(c, x, 484, 50, col) for x, col in ((440, RED), (490, PINK), (600, YELLOW))]
    r = random.Random(3)
    S = 36
    [c.poly(rect_pts(148 + i * S, 198 + j * S, 148 + i * S + S, min(492, 198 + j * S + S)), (["#cfe6f5", "#bcd9ef", "#dcebf7"] if j < 4 else ["#8fa3c9", "#a7b5d2", "#7f94bd"] if j < 6 else ["#a9d9a0", "#97cc8d", "#b9e2b0"])[r.randrange(3)], **F) for i in range(7) for j in range(9)]
    seg(c, 400, 198, 400, 492, WHITE, 7)
    [(c.rrect(x - 52, 212, x + 52, 254, col, r=8, **F), c.text((x, 234), t, 32, color=WHITE)) for x, t, col in ((270, "240p", STEEL), (480, "4K", RED))]
    drone(c, 400, 90, 220)
    [c.stroke([(400 + d, 130), (400 + d * 3.4, 172)], RED, w=5) for d in (-20, 0, 20)]


# precondition = điều kiện tiên quyết
@s("Part 7/2026/assets/vocabulary-precondition.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((110, 70, .8), (420, 60, .7)))
    fence(c, 330, 800, 540, 90)
    c.rrect(330, 260, 354, 560, NAVY, r=5, **F)
    barrier(c, 340, 560, 400)
    f = who(c, "kim", 180, 585, 410, "down", (17, -2, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    c.rrect(x - 20, y - 60, x + 90, y + 20, WHITE, r=6, **F)
    c.stroke(rr(x - 20, y - 60, x + 90, y + 20, 6), GREEN, w=5, closed=True)
    c.text((x + 35, y - 34), "PERMIT", 25, color=NAVY)
    tick(c, x + 35, y - 2, 26)
    drone(c, 640, 210, 220)
    [(c.oval(x, y, 34, 34, col, **F), c.text((x, y), t, 44, color=WHITE)) for x, y, t, col in ((250, 120, "1", GREEN), (640, 90, "2", BLUE))]
    leader(c, [(300, 120), (590, 100)], ORANGE, w=9, head=28, dashed=True)
    lock(c, 450, 400, 56)


# civil = thuộc về dân, liên quan đến dân sự
@s("Part 7/2026/assets/vocabulary-civil.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 500, 605), SKY, **F)
    c.poly(rect_pts(-5, 470, 500, 605), GRASS, **F)
    c.poly(rect_pts(500, -5, 805, 605), "#cdd2dd", **F)
    c.poly(rect_pts(500, 470, 805, 605), "#aab0bf", **F)
    drone(c, 250, 100, 170, BLUE)
    box(c, 250, 196, 60, 46)
    for n, x, h, r, l, rr_ in (("eva", 70, 320, None, "down", "wave"), ("girl", 156, 220, None, "cheer", "cheer"), ("max", 240, 340, "chef", "down", "wave"), ("jo", 340, 340, "worker", "down", "wave"), ("nan", 440, 320, None, "chest", "down")):
        who(c, n, x, 580, h, l, rr_, "happy", look=.2, role=r)
    c.rrect(560, 470, 760, 520, "#7f8794", r=20, **F)
    [c.oval(586 + i * 37, 512, 18, 18, "#5f6673", **F) for i in range(5)]
    c.poly([(570, 470), (590, 430), (740, 430), (760, 470)], "#8b93a0", **F)
    c.rrect(620, 392, 710, 434, "#8b93a0", r=8, **F)
    seg(c, 620, 410, 530, 396, "#7f8794", 13)
    noc(c, 660, 250, 70, "#8b93a0")
    okc(c, 440, 70, 40)


# going-away party = bữa tiệc chia tay
@s("Part 7/2026/assets/vocabulary-goingaway.webp")
def _(c):
    room(c, "#fdf0dc")
    [c.stroke([(x, 20), (x + 100, 44), (x + 200, 20)], NAVY, w=4, smooth=True) for x in (0, 200, 400, 600)]
    [c.poly([(30 + i * 50, 26 + (8 if i % 4 in (1, 2) else 2)), (62 + i * 50, 26 + (8 if i % 4 in (1, 2) else 2)), (46 + i * 50, 70)], (RED, YELLOW, GREEN, BLUE, PURPLE)[i % 5], **F) for i in range(15)]
    c.rrect(180, 86, 620, 160, WHITE, r=10, **F)
    c.text((400, 124), "GOOD LUCK, MARIA!", 38, color=RED)
    f = who(c, "ivy", 610, 585, 400, "wave", (12, 23, "grip"), "happy", look=-.6)
    x, y = f["hands"][1]
    luggage(c, x + 14, 590, 136, BLUE, y + 2)
    regrip(c, f, 1)
    [who(c, n, x, 585, h, l, r, "happy" if n != "nan" else "cry", look=.8) for n, x, h, l, r in (("jo", 84, 390, "down", "cheer"), ("nan", 192, 370, "chest", "wave"))]
    desk(c, 270, 440, 490, WHITE, 585, None)
    cake(c, 350, 440, 120, 3)
    [glass(c, 430 + i * 28, 440, 44, .7, ORANGE) for i in range(2)]
    [balloon(c, x, y, 26, col) for x, y, col in ((740, 160, RED), (34, 126, PURPLE))]


# integrity = sự chính trực; tính toàn vẹn
@s("Part 7/2026/assets/vocabulary-integrity.webp")
def _(c):
    room(c, "#e9eef8", "#b9c6de")
    desk(c, 250, 430, 560, WOOD)
    f = who(c, "gus", 660, 585, 420, (25, 6, "grip"), "hip", "smile", look=-.8, role="suit", jacket="#59607e")
    x, y = f["hands"][0]
    [bill(c, x - 26, y - 4 - i * 9, 96, -4 + i * 5) for i in range(4)]
    f = who(c, "hal", 180, 585, 420, "chest", (24, -2, "open", 0), "neutral", look=.8, role="suit")
    x, y = f["hands"][1]
    ban(c, 400, 120, 66)
    c.text((400, 122), "$", 70, color=GREEN)
    ban(c, 400, 120, 66)
    shield(c, 170, 80, 76, BLUE)


# count toward = được tính vào, được công nhận vào
@s("Part 7/2026/assets/vocabulary-counttoward.webp")
def _(c):
    blob(c)
    for i, (col, t) in enumerate(((BLUE, "+10"), (ORANGE, "+10"), (PURPLE, "+10"))):
        x = 130
        y = 110 + i * 130
        laptop(c, x, y + 50, 120, scr="#eaf2fd")
        c.poly([(x - 12, y - 10), (x + 16, y + 6), (x - 12, y + 22)], col, **F)
        c.text((x + 96, y), t, 40, color=GREEN)
        leader(c, [(x + 140, y + 10), (400, 290 + (i - 1) * 40)], ORANGE, w=9, head=28)
    c.rrect(430, 170, 560, 520, WHITE, r=18, **F)
    [c.rrect(444, 456 - i * 44, 546, 494 - i * 44, (GREEN, GREEN, GREEN, GREEN, BLUE, ORANGE, PURPLE)[i], r=6, **F) for i in range(7)]
    c.stroke(rr(430, 170, 560, 520, 18), NAVY, w=9, closed=True)
    c.poly([(415, 130), (495, 96), (575, 130), (495, 164)], DARK, **F)
    seg(c, 560, 136, 560, 180, GOLD, 6)
    c.text((495, 556), "120 / 120", 36, color=NAVY)
    who(c, "cy", 680, 580, 400, "point", "cheer", "laugh", look=-.8)


# incur = gánh chịu (chi phí, tổn thất)
@s("Part 7/2026/assets/vocabulary-incur.webp")
def _(c):
    room(c, "#f6efe6")
    shelf(c, 420, 40, 780, 300, 3)
    behind(c, "nan", 600, 420, 360, (15, 8, "open"), "front", "neutral", look=-.8)
    desk(c, 420, 420, 790, WOOD)
    f = who(c, "leo", 200, 585, 420, "head", (20, 6, "grip"), "surprised", look=.8)
    drops(c, f, -1)
    x, y = f["hands"][1]
    book(c, x + 26, y - 6, 66, 84, BLUE)
    cal(c, 340, 110, 130, 120, {i: "x" for i in range(12, 16)}, cols=6, rows=5)
    [tag(c, 480 + i * 100, 500, "+$5", RED, 32) for i in range(3)]


# convinced = tin chắc, chắc chắn
@s("Part 7/2026/assets/vocabulary-convinced.webp")
def _(c):
    blob(c)
    board(c, 330, 60, 770, 360)
    chart(c, 360, 90, 640, 330, (.2, .35, .5, .92), GREEN, arrow=True, w=10)
    trophy(c, 700, 200, 110)
    ground(c, 180, 574, 130)
    f = who(c, "eva", 180, 566, 430, "chest", "point", "happy", look=.8)
    tick(c, 700, 290, 50)
    c.rrect(400, 420, 700, 520, GREEN, r=20, **F)
    c.text((550, 472), "100% SURE", 48, color=WHITE)


# household name = cái tên quen thuộc, người/thương hiệu nổi tiếng
@s("Part 7/2026/assets/vocabulary-householdname.webp")
def _(c):
    outdoor(c, 420, sun_=None, clouds=((400, 50, .8),))
    for x, y, w, col, r in ((130, 420, 170, "#fbe3bd", RED), (400, 420, 170, "#e4f1fb", BLUE), (670, 420, 170, "#fdeef3", PURPLE), (130, 590, 150, "#eef4ee", TEAL), (670, 590, 150, "#fff0c9", ORANGE)):
        house(c, x, y, w, col, r)
    for x, y in ((130, 190), (400, 180), (670, 190)):
        say(c, x, y - 60, 150, 96, (x, y + 40))
        c.oval(x, y - 60, 36, 36, RED, **F)
        star(c, x, y - 60, 24, WHITE)
    bottle(c, 400, 590, 150, RED, WHITE)
    star(c, 400, 546, 16, RED)
    [heart(c, x, 520, 18) for x in (330, 470)]


# resolution = sự giải quyết; quyết tâm
@s("Part 7/2026/assets/vocabulary-resolution.webp")
def _(c):
    blob(c)
    tangle(c, 170, 200, 100, RED, 9, 6)
    c.stroke([(20, 200), (80, 200)], RED, w=9)
    c.stroke([(262, 200), (330, 200)], RED, w=9)
    leader(c, [(350, 200), (450, 200)], NAVY, w=15, head=42)
    c.stroke([(480, 200), (770, 200)], GREEN, w=13)
    okc(c, 625, 120, 46)
    f = who(c, "ivy", 290, 590, 330, "down", (26, 3, "open"), "happy", look=.8, role="lady")
    g = who(c, "gus", 510, 590, 340, (26, 3, "open"), "down", "happy", look=-.8, role="suit")
    c.oval((f["hands"][1][0] + g["hands"][0][0]) / 2, f["hands"][1][1], 21, 17, SKIN[1], **F)


# earmark = dành riêng, chỉ định (tiền, nguồn lực) cho một mục đích cụ thể
@s("Part 7/2026/assets/vocabulary-earmark.webp")
def _(c):
    blob(c, "#e4f5ea")
    for i, (col, lv) in enumerate((("#cfd6e6", .25), (GREEN, .8), ("#cfd6e6", .2))):
        x = 330 + i * 170
        c.rrect(x - 66, 250, x + 66, 500, "#eef4fb", r=18, **F)
        [coin(c, x - 34 + (k % 3) * 34, 478 - (k // 3) * 32, 18, GOLD if i == 1 else "#d9d2bd") for k in range(18 if i == 1 else 4)]
        c.stroke(rr(x - 66, 250, x + 66, 500, 18), "#aab8d6", w=6, closed=True)
        c.rrect(x - 74, 226, x + 74, 256, NAVY if i == 1 else STEEL, r=6, **F)
    c.poly([(560, 60), (560, 200), (440, 200), (440, 60)], WHITE, **F)
    c.stroke(rect_pts(440, 60, 560, 200), GREEN, w=7, closed=True, smooth=False)
    bush_tree(c, 480, 180, 96)
    bush_tree(c, 526, 180, 70)
    c.stroke([(500, 200), (500, 226)], GREEN, w=6)
    c.text((500, 545), "$2M", 54, color=GREEN)
    f = who(c, "hal", 130, 585, 410, "hip", (22, 0, "grip"), "happy", look=.9, role="suit")
    x, y = f["hands"][1]
    coin(c, x + 8, y - 20, 22)


# bear = chịu đựng, chịu (trách nhiệm, chi phí)
@s("Part 7/2026/assets/vocabulary-bear.webp")
def _(c):
    blob(c)
    c.shape([(-10, 605), (-10, 560), (300, 520), (600, 450), (810, 420), (810, 605)], "#cdeed6", **F)
    f = who(c, "an", 400, 516, 380, "cheer", "cheer", "pain", look=.6, legs="walk", lean=8)
    (a, b), (x, y) = f["hands"]
    drops(c, f, -1)
    drops(c, f, 1)
    Y = min(b, y) + 6
    c.rrect(280, Y - 130, 560, Y, "#d9a566", r=8, **F)
    c.rrect(396, Y - 130, 444, Y, "#c98a4e", r=2, **F)
    tag(c, 500, Y - 66, "$$$", RED, 40)
    who(c, "di", 690, 440, 260, "clap", "clap", "happy", look=-.8)


# shortcoming = thiếu sót
@s("Part 7/2026/assets/vocabulary-shortcoming.webp")
def _(c):
    blob(c)
    c.poly([(300, 230), (560, 230), (520, 470), (340, 470)], BLUE, **F)
    c.oval(430, 230, 130, 26, tint(BLUE, .15), **F)
    c.oval(430, 234, 112, 19, "#8fd0f3", **F)
    c.stroke([(306, 226), (330, 110), (530, 110), (554, 226)], STEEL, w=9, smooth=True)
    for x, y, d in ((330, 330, -1), (400, 400, 0), (516, 350, 1)):
        c.oval(x, y, 15, 12, DARK, **F)
        c.stroke([(x, y), (x + d * 44, y + 20), (x + d * 60, 545)] if d else [(x, y), (x + 4, 545)], "#7fc0ee", w=15, smooth=True)
        ring(c, x, y, 32, 28, RED, 5)
    c.oval(430, 556, 190, 22, "#a9d8f3", **F)
    f = who(c, "jo", 160, 580, 400, "head", "point", "sad", look=.8)
    who(c, "kim", 690, 580, 390, "chin", "hip", "worried", look=-.8)


# credible = đáng tin cậy
@s("Part 7/2026/assets/vocabulary-credible.webp")
def _(c):
    split(c, "#e4f5ea", "#fdeae6")
    f = behind(c, "nan", 190, 440, 400, "hip", (13, 6, "grip"), "smile", look=.4, role="doctor")
    x, y = f["hands"][1]
    desk(c, 30, 440, 370, WOOD)
    pile(c, 90, 440, 5, 90)
    c.rrect(x - 20, y - 90, x + 90, y + 20, WHITE, r=5, **F)
    bars(c, x - 4, y + 6, (26, 46, 70), 18, 8, (BLUE, GREEN, ORANGE))
    shield(c, 200, 90, 70, BLUE)
    who(c, "leo", 520, 580, 360, "down", (8, -10, "open", -60), "wink", look=.8)
    who(c, "eva", 690, 580, 350, "cheek", "down", "surprised", look=-.8)
    say(c, 600, 90, 240, 96, (550, 200), "psst...", "#e6e8ee", 40, "#7d8499")
    noc(c, 730, 60, 40)


# attuned = nhạy bén, thấu hiểu
@s("Part 7/2026/assets/vocabulary-attuned.webp")
def _(c):
    blob(c)
    f = who(c, "ivy", 400, 580, 420, "ear", "chest", "smile", look=0, role="lady", jacket=NAVY)
    heart(c, 400, 90, 40)
    for n, x, m, e, d in (("jo", 110, "sad", "sad", 1), ("di", 690, "happy", "happy", -1)):
        who(c, n, x, 580, 360, "down", "down", m, look=d * .9)
    for (x, y), e, col, d in (((130, 130), "sad", "#8fb8ec", 1), ((670, 130), "happy", YELLOW, -1), ((230, 330), "cry", "#f0a38c", 1), ((570, 330), "neutral", "#cfe0b0", -1)):
        emoji(c, x, y, 40, e, col)
        [c.stroke(ellipse_pts(x + d * 20, y, 50 + k * 22, 50 + k * 22, 14, -28 if d > 0 else 152, 28 if d > 0 else 208), ORANGE, w=6) for k in range(2)]


# have you covered = đã lo liệu đầy đủ, đảm bảo giúp bạn
@s("Part 7/2026/assets/vocabulary-havecovered.webp")
def _(c):
    full(c, "#dfeaf7", "#c3cade", 500)
    rain(c, 20, 780, 20, 480, 40)
    f = who(c, "gus", 190, 585, 430, "hip", (20, -10, "grip"), "happy", look=.8, role="suit")
    x, y = f["hands"][1]
    X = 500
    c.poly(ellipse_pts(X, y - 30, 280, 160, 40, 180, 360), BLUE, **F)
    [c.poly([(X, y - 190), (X + a * 280, y - 30), (X + b * 280, y - 30)], tint(BLUE, .14), **F) for a, b in ((-.6, -.2), (.2, .6))]
    [c.oval(X + (i - 2) * 112, y - 28, 56, 18, "#dfeaf7", **F) for i in range(5)]
    seg(c, X, y - 60, x, y + 6, NAVY, 10)
    c.oval(x, y + 4, 15, 14, SKIN[0], **F)
    who(c, "di", 470, 585, 300, "wave", "down", "happy", look=-.5)
    who(c, "bo", 580, 585, 310, "down", "wave", "happy", look=-.5)
    luggage(c, 670, 588, 110, ORANGE)
    [(c.oval(x, y - 90, 34, 34, WHITE, **F), f_(x, y - 90)) for x, f_ in ((400, lambda x, y: plane(c, x, y, 50, -8)), (500, lambda x, y: tower(c, x, y + 20, 26, 40, "#fbe3bd", 2, 3, roof=RED)), (600, lambda x, y: heart(c, x, y, 18)))]


# come out = được phát hành, ra mắt; lộ ra
@s("Part 7/2026/assets/vocabulary-comeout.webp")
def _(c):
    stage(c, spot=400)
    book(c, 400, 300, 200, 270, BLUE, title=False)
    star(c, 400, 260, 50)
    c.text((400, 370), "VOL. 2", 40, color=WHITE)
    burst(c, 540, 170, 62, "NEW", RED, size=38)
    [marks(c, 400, 300, a, 170, 210, 3, 20, YELLOW, 7) for a in (180, 14)]
    crowd(c, 612, 9, 110, 5, up=(0, 2, 5, 7))


# virtually = hầu như, gần như; trên thực tế
@s("Part 7/2026/assets/vocabulary-virtually.webp")
def _(c):
    blob(c)
    [phone(c, x, 250, 330, 0, scr="#dcebfa") for x in (250, 540)]
    [(sun(c, x, 180, 22), mountain(c, x, 330, 120, 80), [c.rrect(x - 50 + i * 36, 350, x - 22 + i * 36, 378, (RED, GREEN, ORANGE)[i], r=6, **F) for i in range(3)]) for x in (250, 540)]
    c.oval(540, 398, 6, 6, RED, **F)
    ring(c, 540, 398, 24, 20, RED, 5)
    c.oval(395, 250, 62, 62, GREEN, **F)
    c.text((395, 252), "99%", 46, color=WHITE)
    f = who(c, "gus", 690, 585, 330, (15, -2, "grip"), "hip", "surprised", look=-.8)
    x, y = f["hands"][0]
    mag(c, x - 22, y - 22, 28, 45)
    who(c, "cy", 100, 585, 320, "chin", "shrug", "confused", look=.8)


# managerial = liên quan đến quản lý, điều hành
@s("Part 7/2026/assets/vocabulary-managerial.webp")
def _(c):
    blob(c)
    c.rrect(300, 40, 500, 190, WHITE, r=14, **F)
    c.stroke(rr(300, 40, 500, 190, 14), ORANGE, w=8, closed=True)
    bust(c, "ivy", 400, 114, 58, "happy", "#ffe9cf", jacket=NAVY)
    c.stroke([(400, 194), (400, 240), (150, 240), (150, 280)], NAVY, w=6)
    c.stroke([(400, 240), (650, 240), (650, 280)], NAVY, w=6)
    seg(c, 400, 240, 400, 280, NAVY, 6)
    star(c, 500, 44, 28)
    for n, x, ic in (("jo", 150, lambda x: laptop(c, x, 520, 90)), ("di", 400, lambda x: cal(c, x, 476, 84, 76)), ("bo", 650, lambda x: coins(c, x, 520, 6, 30))):
        c.rrect(x - 84, 280, x + 84, 400, WHITE, r=14, **F)
        c.stroke(rr(x - 84, 280, x + 84, 400, 14), BLUE, w=5, closed=True)
        bust(c, n, x, 340, 46, "smile", "#dcebfa")
        ic(x)
        seg(c, x, 402, x, 432, GREY, 5)


# satisfy = thỏa mãn; đáp ứng (yêu cầu)
@s("Part 7/2026/assets/vocabulary-satisfy.webp")
def _(c):
    room(c, "#eef4ee")
    c.rrect(280, 40, 560, 400, WHITE, r=12, **F)
    c.stroke(rr(280, 40, 560, 400, 12), LINE, w=3, closed=True)
    [(f_(330, 90 + i * 82), c.rrect(376, 82 + i * 82, 470 - (i % 2) * 20, 98 + i * 82, GREY, r=6, **F), tick(c, 516, 90 + i * 82, 44)) for i, f_ in enumerate((lambda x, y: (c.poly([(x - 30, y - 4), (x, y - 20), (x + 30, y - 4), (x, y + 12)], DARK, **F), c.poly([(x - 16, y + 6), (x, y + 14), (x + 16, y + 6), (x + 16, y + 20), (x - 16, y + 20)], DARK, **F)), lambda x, y: laptop(c, x, y + 18, 56), lambda x, y: say(c, x, y - 4, 52, 34, (x - 12, y + 24), "Hi", size=20), lambda x, y: medal(c, x, y + 4, 16)))]
    who(c, "fay", 170, 585, 420, "cheer", "hip", "laugh", look=.8, jacket=NAVY, top=WHITE)
    behind(c, "gus", 680, 430, 390, "thumb", "front", "happy", look=-.8, role="suit")
    desk(c, 580, 430, 790, WOOD)


# dramatic surge = sự tăng vọt đột ngột, mạnh mẽ
@s("Part 7/2026/assets/vocabulary-dramatic-surge.webp")
def _(c):
    blob(c, "#fff0dd")
    board(c, 230, 50, 780, 480)
    seg(c, 262, 440, 750, 440, NAVY, 7)
    seg(c, 262, 84, 262, 440, NAVY, 7)
    c.stroke([(272, 410), (350, 400), (430, 408), (510, 392)], "#aab8d6", w=13)
    leader(c, [(510, 392), (580, 330), (650, 100)], RED, w=19, head=56)
    [box(c, x, 436, 46, 36) for x in (560, 610)]
    [box(c, x, 400, 46, 36) for x in (585,)]
    [box(c, 700, 436 - i * 38, 46, 36) for i in range(6)]
    f = who(c, "leo", 120, 580, 420, "cheek", "cheek", "surprised", look=.8, role="clerk")


# profile = viết bài giới thiệu (về ai/công ty); hồ sơ
@s("Part 7/2026/assets/vocabulary-profile.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((100, 70, .8),))
    shop(c, 630, 550, 310, 360, "#fbe3bd", "FLOWERS", PINK)
    f = who(c, "nan", 430, 588, 370, "chest", "hip", "happy", look=-.7, role="clerk")
    f = who(c, "hal", 260, 588, 400, (8, 9, "grip"), (18, -4, "grip"), "smile", look=.9)
    x, y = f["hands"][1]
    mic(c, x + 8, y - 16, 60, 40)
    x, y = f["hands"][0]
    clipb(c, x, y - 6, 54, 70, -8, 4)
    f = who(c, "kim", 100, 588, 390, (8, -9, "grip"), (8, -9, "grip"), "smile", look=.9)
    x, y = f["hands"][1]
    camera(c, 110, y + 4, 90, flash=True)
    say(c, 360, 90, 180, 84, (420, 200))
    [seg(c, 300, 72 + i * 18, 410 - i * 20, 72 + i * 18, GREY, 7) for i in range(3)]
    [flower(c, x, 590, 70, col) for x, col in ((700, RED), (740, PINK))]


# early July = đầu tháng 7
@s("Part 7/2026/assets/vocabulary-early-july.webp")
def _(c):
    full(c, SKY, "#f3deaa", 470)
    c.poly(rect_pts(-5, 400, 805, 472), "#6db7e8", **F)
    sun(c, 90, 80, 40)
    palm(c, 720, 500, 260)
    c.rrect(150, 60, 610, 500, WHITE, r=16, **F)
    c.poly(rect_pts(150, 76, 610, 150), RED, **F)
    c.rrect(150, 60, 610, 110, RED, r=16, **F)
    c.text((380, 108), "07", 66, color=WHITE)
    c.rrect(166, 166, 594, 226, "#ffd257", r=12, **F)
    [c.text((198 + i * 61, 198 + j * 62), str(i + 1 + j * 7), 34, color=RED if j == 0 else "#aab4cc") for j in range(5) for i in range(7) if i + 1 + j * 7 < 32]
    umbrella(c, 90, 460, 80, ORANGE, 110)
    glass(c, 690, 570, 70, .7, ORANGE, True)


# organisation = tổ chức
@s("Part 7/2026/assets/vocabulary-organisation.webp")
def _(c):
    blob(c)
    tower(c, 400, 330, 180, 270, BLUE, 4, 4)
    c.oval(400, 130, 48, 48, WHITE, **F)
    heart(c, 400, 132, 30)
    for n, x, y in (("jo", 110, 180), ("ivy", 690, 180), ("nan", 110, 400), ("max", 690, 400), ("cy", 270, 500), ("bo", 530, 500)):
        seg(c, x, y, 400, 300, NAVY, 5)
    tower(c, 400, 330, 180, 270, BLUE, 4, 4)
    c.oval(400, 130, 48, 48, WHITE, **F)
    heart(c, 400, 132, 30)
    for n, x, y in (("jo", 110, 180), ("ivy", 690, 180), ("nan", 110, 400), ("max", 690, 400), ("cy", 270, 500), ("bo", 530, 500)):
        bust(c, n, x, y, 60, "happy", "#dcebfa")
        c.stroke(ellipse_pts(x, y, 60, 60, 40), GREEN, w=6, closed=True)


# prime seat = chỗ ngồi đẹp nhất
@s("Part 7/2026/assets/vocabulary-prime-seat.webp")
def _(c):
    full(c, "#3a3260")
    c.poly([(120, 40), (680, 40), (640, 200), (160, 200)], "#ffcf70", **F)
    c.rrect(110, 196, 690, 216, WOOD, r=4, **F)
    who(c, "leo", 340, 196, 130, "cheer", (6, 0, "grip"), "shout", top=RED)
    strum(c, "eva", 450, 196, 130, "happy", top=BLUE)
    for j in range(4):
        n = 7 + j
        w = 66 + j * 6
        for i in range(n):
            x = 400 + (i - (n - 1) / 2) * w
            y = 290 + j * 84
            on = j == 0 and i == 3
            f = behind(c, "cy", 400, 300, 170, "cheer", "cheer", "love", look=0) if on else None
            [c.oval(f["head"][0], f["head"][1] + 1.6 * f["hu"], 8.8 * f["hu"], 9.6 * f["hu"], HAIR["black"], **F) for _i in (1,) if on]
            c.rrect(x - w * .4, y - w * .5, x + w * .4, y + w * .5, GOLD if on else "#a94a55", r=12, **F)
            c.rrect(x - w * .44, y + w * .16, x + w * .44, y + w * .52, tint(GOLD, .16) if on else "#8d3b47", r=8, **F)
    star(c, 400, 278, 19, WHITE)
    [marks(c, 400, 262, a, 62, 84, 3, 24, YELLOW, 6) for a in (0, 180)]


# marvellous = tuyệt vời, kỳ diệu
@s("Part 7/2026/assets/vocabulary-marvellous.webp")
def _(c):
    full(c, "#ffd9a8", "#6db07a", 420)
    sun(c, 400, 240, 70, "#ff9b3d")
    [cloud(c, x, y, k, "#fff1dc") for x, y, k in ((130, 100, 1.1), (660, 80, 1))]
    mountain(c, 160, 440, 360, 230, "#a78bc9")
    mountain(c, 660, 440, 380, 260, "#8f7ab8")
    mountain(c, 420, 450, 260, 130, "#b99ad6")
    c.shape([(250, 460), (420, 440), (560, 470), (500, 540), (300, 530)], "#8fd0ee", **F)
    c.shape([(-20, 605), (-20, 520), (180, 500), (330, 560), (360, 605)], "#4f8d5a", **F)
    f = who(c, "bo", 150, 520, 330, "cheer", "cheer", "love", look=.8, top=RED)
    [star(c, x, y, 13, WHITE) for x, y in ((300, 60), (520, 90))]
    bird(c, 520, 170, 40, WHITE)
    bird(c, 590, 200, 30, WHITE)


# stumble upon = tình cờ gặp, phát hiện
@s("Part 7/2026/assets/vocabulary-stumble-upon.webp")
def _(c):
    outdoor(c, 330, sun_=(690, 70), clouds=((150, 70, .9),))
    c.poly(rect_pts(-5, 350, 805, 605), "#b9774a", **F)
    c.poly(rect_pts(-5, 330, 805, 356), GRASS, **F)
    c.poly([(330, 340), (560, 340), (540, 540), (350, 540)], "#8d5a35", **F)
    f = who(c, "pop", 250, 340, 270, (12, 6, "grip"), "cheek", "surprised", look=.8, role="farmer", hat_="straw")
    shovel(c, 320, 270, 130, 60)
    c.rrect(380, 450, 520, 540, GOLD, r=8, **F)
    c.poly(ellipse_pts(450, 454, 70, 44, 20, 180, 360), tint(GOLD, .12), **F)
    c.rrect(436, 440, 464, 476, BROWN, r=4, **F)
    [seg(c, x, 420, x, 540, "#c98a2e", 5) for x in (400, 500)]
    [coin(c, x, y, 13) for x, y in ((370, 530), (532, 528), (350, 520))]
    marks(c, 450, 430, -90, 50, 86, 7, 24, YELLOW, 8)
    [c.oval(x, y, 13, 9, "#8d5a35", **F) for x, y in ((90, 440), (160, 540), (640, 420), (720, 520), (620, 570))]
    c.text((330, 60), "!", 80, color=RED)


# thankfully = may mắn thay
@s("Part 7/2026/assets/vocabulary-thankfully.webp")
def _(c):
    full(c, "#e9eef8", "#c3cade", 480)
    c.rrect(480, -5, 805, 480, "#fbe3bd", r=2, **F)
    window(c, 640, 130, 150, 150)
    c.rrect(550, 214, 730, 230, WOOD, r=3, **F)
    plant(c, 690, 214, 70)
    f = who(c, "an", 260, 585, 420, "head", "chest", "smile", look=.8)
    drops(c, f, 1)
    drops(c, f, -1)
    [seg(c, 430 + d, 180, 430 + d, 460, "#b9c6de", 5) for d in (-20, 0, 20)]
    [c.poly(p, "#d9775f", **F) for p in ([(380, 560), (420, 540), (430, 580), (390, 590)], [(440, 550), (480, 560), (470, 590), (446, 588)], [(490, 570), (516, 560), (520, 590), (496, 592)])]
    c.shape([(400, 590), (420, 566), (470, 570), (490, 592)], "#6d4a34", **F)
    [leaf(c, 440, 570, 50, a, GREEN) for a in (-150, -100, -40)]
    marks(c, 440, 560, -90, 60, 84, 5, 34, ORANGE, 6)
    okc(c, 130, 130, 46)


# incline to = Có khuynh hướng, xu hướng
@s("Part 7/2026/assets/vocabulary-incline-to.webp")
def _(c):
    blob(c)
    [(c.rrect(x - 84, 130, x + 84, 250, col, r=14, **F), c.text((x, 191), t, 64, color=WHITE), seg(c, x, 250, x, 566, tint(BROWN, .2), 14)) for x, t, col in ((130, "NO", "#c3c9d8"), (660, "YES", GREEN))]
    ground(c, 400, 574, 300)
    f = who(c, "jo", 380, 566, 420, "down", (22, -4, "open"), "happy", look=.9, lean=20)
    curve(c, (330, 80), (540, 110), -40, ORANGE, 11, 34)
    heart(c, 560, 280, 22)


# in connection with this = Liên quan đến việc này
@s("Part 7/2026/assets/vocabulary-in-connection-with-this.webp")
def _(c):
    room(c, "#eef0fb")
    [(c.oval(x, 170, 110, 110, WHITE, **F), c.stroke(ellipse_pts(x, 170, 110, 110, 50), NAVY, w=7, closed=True)) for x in (190, 610)]
    env(c, 190, 170, 130, 0, open_=False)
    cal(c, 610, 170, 130, 120, {1: "o"}, title="MON", cols=6, rows=4)
    [c.stroke(rr(300 + i * 70, 146, 390 + i * 70, 194, 24), ORANGE if i % 2 else BLUE, w=13, closed=True) for i in range(3)]
    f = behind(c, "di", 400, 470, 340, "point", "point", "happy", look=0, jacket=NAVY)
    desk(c, 200, 470, 600, WOOD)


# It is such an honour = Đó là một vinh dự
@s("Part 7/2026/assets/vocabulary-it-is-such-an-honour.webp")
def _(c):
    stage(c, spot=400)
    f = who(c, "fay", 290, 555, 370, "chest", "cheek", "cry", look=.6, top=TEAL, skirt=TEAL)
    g = who(c, "gus", 560, 555, 390, (22, 0, "grip"), "down", "happy", look=-.8, role="suit")
    x, y = g["hands"][0]
    trophy(c, x - 26, y + 30, 130)
    crowd(c, 610, 9, 84, 5, up=(0, 3, 6, 8))
    [heart(c, a, b, 18) for a, b in ((190, 200), (230, 150))]
    stars(c, 400, 90, 5, 20, 50)


# given our time constraints = với những hạn chế về thời gian của chúng ta
@s("Part 7/2026/assets/vocabulary-given-our-time-constraints.webp")
def _(c):
    room(c, "#eef4f8")
    board(c, 360, 50, 770, 380)
    [(c.text((400, 96 + i * 62), t, 36, color=NAVY if i < 3 else "#b9c2d8", anchor="lm"), tick(c, 730, 96 + i * 62, 30) if i < 3 else None) for i, t in enumerate(("1. Welcome", "2. Report", "3. Plan", "4. Q & A", "5. Coffee"))]
    [seg(c, 390, 96 + i * 62, 700, 96 + i * 62, RED, 8) for i in (3, 4)]
    f = who(c, "ivy", 210, 585, 420, (6, -4, "fist"), "point", "worried", look=.6, role="lady")
    drops(c, f, -1)
    x, y = f["hands"][0]
    hourglass(c, 470, 500, 150, .12)
    clock_(c, 620, 500, 60, 11, 55)


# I was just packing up = Tôi vừa mới thu dọn đồ đạc xong
@s("Part 7/2026/assets/vocabulary-packingup.webp")
def _(c):
    room(c, "#fff0dd")
    window(c, 160, 130, 190, 160, "#ff9b6a", lambda a, b, d, e: sun(c, 170, 170, 26, "#ffd257", False))
    clock_(c, 660, 110, 56, 5, 0)
    f = behind(c, "cy", 330, 430, 420, (13, 10, "grip"), (18, 6, "grip"), "surprised", look=.8)
    desk(c, 60, 430, 760)
    x, y = f["hands"][1]
    c.rrect(400, 360, 540, 430, BROWN, r=10, **F)
    c.stroke([(440, 360), (446, 330), (494, 330), (500, 360)], BROWN, w=9)
    c.rrect(x - 30, y - 10, x + 60, y + 2, "#aab4cc", r=3, **F)
    deskphone(c, 660, 430, 110, RED)
    marks(c, 660, 360, -90, 50, 78, 5, 30, ORANGE, 7)
    mug(c, 150, 430, 46, TEAL)


# thank goodness = ơn trời, may quá, cảm ơn trời đất
@s("Part 7/2026/assets/vocabulary-thankgoodness.webp")
def _(c):
    full(c, "#e4ebf7", "#c3cade", 480)
    c.rrect(330, 50, 770, 330, "#26305c", r=10, **F)
    c.text((550, 86), "DEPARTURES", 32, color=WHITE)
    [(c.text((360, 146 + i * 56), t, 30, color="#ffd257", anchor="lm"), c.text((740, 146 + i * 56), s_, 30, color=col, anchor="rm")) for i, (t, s_, col) in enumerate((("PARIS", "CANCELED", "#ff7b6e"), ("HANOI", "ON TIME", "#62e08a"), ("TOKYO", "CANCELED", "#ff7b6e")))]
    c.stroke(rr(346, 176, 754, 228, 10), "#62e08a", w=5, closed=True)
    f = who(c, "eva", 190, 585, 420, "pray", "pray", "happy", look=.8)
    drops(c, f, -1)
    luggage(c, 300, 588, 150, ORANGE)
    say(c, 150, 70, 190, 80, (180, 170), "Phew!", size=42, ink=GREEN)


# custodian = người trông coi, lao công
@s("Part 7/2026/assets/vocabulary-custodian.webp")
def _(c):
    full(c, "#dfe8f5", "#c3cade", 520)
    c.rrect(330, 20, 805, 540, "#b98a6a", r=2, **F)
    [c.rrect(380 + i * 150, 60, 470 + i * 150, 190, GLASS, r=3, **F) for i in range(3)]
    door(c, 560, 540, 170, 300, NAVY)
    [c.oval(x, 330, 14, 18, "#ffe9a8", **F) for x in (440, 680)]
    f = who(c, "pop", 220, 585, 430, "hip", (16, 0, "grip"), "smile", look=.6, role="cleaner")
    x, y = f["hands"][1]
    ring(c, x + 6, y + 8, 26, 26, STEEL, 6)
    [key(c, x + 6 + d, y + 40, 60, 90 + a) for d, a in ((-16, 14), (4, 0), (24, -14))]
    broom(c, 390, 585, 300, 8)
    bucket(c, 100, 588, 90, BLUE)
    toolbox(c, 700, 588, 110)


# spearhead = tiên phong, dẫn đầu
@s("Part 7/2026/assets/vocabulary-spearhead.webp")
def _(c):
    blob(c, "#fff0dd")
    c.poly([(60, 330), (560, 330), (560, 230), (780, 420), (560, 605), (560, 510), (60, 510)], ORANGE, **F)
    for n, x, y, h in (("jo", 130, 490, 250), ("di", 240, 490, 250), ("max", 350, 490, 260), ("cy", 460, 490, 250)):
        who(c, n, x, y, h, "down", "wave" if n in ("di", "cy") else "down", "happy", look=.8, legs="walk")
    f = who(c, "eva", 620, 510, 350, "hip", (15, -10, "grip"), "shout", look=.9, legs="walk", top=RED)
    x, y = f["hands"][1]
    seg(c, x, y - 130, x - 6, y + 90, BROWN, 9)
    c.poly([(x, y - 130), (x - 90, y - 104), (x - 2, y - 74)], RED, **F)
    c.oval(x, y, 13, 12, SKIN[0], **F)


# somewhat big = hơi to
@s("Part 7/2026/assets/vocabulary-somewhatbig.webp")
def _(c):
    blob(c)
    board(c, 50, 60, 270, 540, "#dfeaf7", WOOD)
    J = "#b98554"
    c.text((160, 130), "S  M  L", 46, color=NAVY)
    ring(c, 218, 130, 30, 32, RED, 6)
    coat(c, 160, 220, 190, J)
    f = who(c, "leo", 500, 584, 440, "down", "down", "confused", look=-.3, top=WHITE)
    u, x, sy, hy = f["u"], 500, f["sy"], f["hy"]
    D = "#8d6236"
    W = 27 * u
    for k in (-1, 1):
        c.shape([(x + k * 10 * u, sy + .5 * u), (x + k * 21 * u, sy + 8 * u), (x + k * 26 * u, sy + 24 * u), (x + k * 28 * u, sy + 45 * u), (x + k * 18 * u, sy + 46 * u), (x + k * 15 * u, sy + 28 * u), (x + k * 11 * u, sy + 16 * u)], tint(J, .1), **F)
        c.poly([(x + k * 28.2 * u, sy + 41 * u), (x + k * 28.4 * u, sy + 46 * u), (x + k * 17.8 * u, sy + 47 * u), (x + k * 17.2 * u, sy + 42 * u)], D, **F)
    c.poly([(x - 11 * u, sy - .4 * u), (x - 4 * u, sy - 3.6 * u), (x, sy + 14 * u), (x + 4 * u, sy - 3.6 * u), (x + 11 * u, sy - .4 * u), (x + 17 * u, sy + 14 * u), (x + 18 * u, sy + 50 * u), (x - 18 * u, sy + 50 * u), (x - 17 * u, sy + 14 * u)], J, **F)
    seg(c, x, sy + 14 * u, x, sy + 50 * u, D, 4)
    [c.oval(x + 2.4 * u, sy + (20 + i * 9) * u, 6, 6, D, **F) for i in range(3)]
    [c.rrect(x + k * 10 * u - 4 * u, sy + 35 * u, x + k * 10 * u + 4 * u, sy + 37 * u, D, r=3, **F) for k in (-1, 1)]
    [c.poly([(x + k * 4 * u, sy - 3.6 * u), (x + k * 8 * u, sy + 1 * u), (x + k * 5 * u, sy + 10 * u), (x, sy + 14 * u)], tint(J, .2), **F) for k in (-1, 1)]
    tag(c, 700, 170, "L", RED, 56)
    qm(c, 610, 110, 80, ORANGE, 8)


# comparatively large = tương đối lớn
@s("Part 7/2026/assets/vocabulary-comparatively.webp")
def _(c):
    blob(c)
    for x0, y0, x1, y1, col, t in ((60, 270, 270, 450, "#c3cade", "18 m²"), (330, 90, 760, 450, GREEN, "32 m²")):
        c.poly(rect_pts(x0, y0, x1, y1), "#fdf6e8", **F)
        c.stroke(rect_pts(x0, y0, x1, y1), col, w=11, closed=True, smooth=False)
    c.rrect(80, 300, 180, 420, BLUE, r=8, **F)
    c.rrect(86, 306, 174, 336, WHITE, r=8, **F)
    c.rrect(360, 190, 500, 420, BLUE, r=10, **F)
    c.rrect(368, 200, 492, 244, WHITE, r=10, **F)
    c.rrect(660, 130, 730, 260, ORANGE, r=12, **F)
    c.oval(590, 350, 46, 46, WOOD, **F)
    plant(c, 700, 430, 90)
    c.oval(580, 200, 56, 34, "#e3c9f0", **F)
    c.text((165, 235), "18 m²", 40, color=STEEL)
    c.text((545, 50), "32 m²", 56, color=GREEN)
    [tag(c, x, 510, "$80", RED, 40) for x in (165, 545)]


# take possession of = nhận quyền sở hữu, nhận bàn giao
@s("Part 7/2026/assets/vocabulary-takepossession.webp")
def _(c):
    outdoor(c, 460, sun_=(90, 80), clouds=((300, 60, .8),))
    house(c, 570, 540, 330, "#fbe3bd", RED)
    f = who(c, "hal", 130, 588, 400, "hip", (22, 0, "grip"), "happy", look=.9, role="suit")
    x, y = f["hands"][1]
    key(c, x + 6, y + 6, 74, 70)
    g = who(c, "eva", 340, 588, 380, (20, 0, "open"), "cheer", "love", look=-.8)
    who(c, "jo", 440, 588, 400, "chest", "cheer", "laugh", look=-.6)
    seg(c, 720, 588, 720, 440, WHITE, 11)
    c.rrect(660, 420, 780, 490, RED, r=6, **F)
    c.text((720, 456), "SOLD", 38, color=WHITE)
    heart(c, 390, 150, 24)


# in anticipation of = để chuẩn bị cho
@s("Part 7/2026/assets/vocabulary-anticipation.webp")
def _(c):
    room(c, "#fdf0dc")
    cal(c, 160, 130, 200, 180, dict([(i, "x") for i in range(20)] + [(23, "o")]), title="DECEMBER", cols=7, rows=5)
    shelf(c, 520, 60, 780, 400, 4)
    carry(c, "jo", 420, 585, 400, 128, lambda X, Y: box(c, X, Y + 43, 128, 86), "happy", 27, look=.6, role="clerk")
    who(c, "ivy", 640, 588, 370, "point", "hip", "happy", look=-.6, role="clerk")
    [box(c, 90 + i * 84, 588 - j * 64, 80, 62, ("#d9a566", "#e6bd84", "#c98a4e")[(i + j) % 3]) for j in range(4) for i in range(3) if i + j < 4]
    [gift(c, x, 588, 60, col) for x, col in ((740, RED),)]


# drastically = một cách mạnh mẽ, đáng kể, đột ngột
@s("Part 7/2026/assets/vocabulary-drastically.webp")
def _(c):
    split(c, "#fdeae6", "#e4f5ea")
    [who(c, n, 60 + i * 42, 580 - (i % 2) * 6, 270, "down", "down", "tired" if i % 2 else "sad", look=.8) for i, n in enumerate(("jo", "di", "gus", "eva", "bo", "cy", "max"))]
    c.text((190, 150), "60 min", 70, color=RED)
    who(c, "jo", 640, 580, 330, "cheer", "wave", "laugh", look=0)
    c.text((640, 150), "3 min", 70, color=GREEN)
    c.oval(400, 330, 70, 70, WHITE, **F)
    leader(c, [(360, 290), (446, 380)], RED, w=20, head=52)
    c.text((400, 60), "-95%", 60, color=NAVY)


# informed decision = quyết định sáng suốt
@s("Part 7/2026/assets/vocabulary-informed.webp")
def _(c):
    blob(c)
    f = behind(c, "di", 400, 470, 330, "chin", "point", "happy", look=.5)
    desk(c, 200, 470, 600, WOOD)
    for x, s_, n, ok, col in ((150, 2, "38", 0, "#c3c9d8"), (650, 5, "2,410", 1, GREEN)):
        c.rrect(x - 110, 50, x + 110, 400, WHITE, r=16, **F)
        c.stroke(rr(x - 110, 50, x + 110, 400, 16), col, w=8, closed=True)
        camera(c, x, 130, 120, color=DARK if ok else "#8b93ad")
        stars(c, x, 220, 5, 16, 38, filled=s_)
        [(emoji(c, x - 76, 270 + i * 40, 14, "happy" if ok else "sad", YELLOW if ok else "#f0a38c"), c.rrect(x - 50, 264 + i * 40, x + 84 - i * 16, 276 + i * 40, GREY, r=6, **F)) for i in range(3)]
    okc(c, 756, 56, 34)


# legroom = chỗ để chân
@s("Part 7/2026/assets/vocabulary-legroom.webp")
def _(c):
    full(c, "#e9f0fa", "#8b93ad", 520)
    c.rrect(-5, 60, 805, 200, "#dbe5f3", r=2, **F)
    [c.rrect(x - 44, 80, x + 44, 180, "#8fc4ea", r=30, **F) for x in (120, 300, 480, 660)]
    for x in (200, 620):
        c.rrect(x - 40, 230, x + 20, 470, BLUE, r=22, **F)
        c.rrect(x - 40, 420, x + 130, 470, tint(BLUE, .1), r=16, **F)
        [seg(c, x + d, 470, x + d, 540, STEEL, 12) for d in (0, 100)]
        c.rrect(x - 34, 224, x + 14, 280, WHITE, r=12, **F)
    f = sitside(c, "max", 256, 424, 380, "out", arm=(.16, .06))
    leader(c, [(480, 300), (570, 300)], RED, w=12, head=32)
    leader(c, [(480, 300), (330, 300)], RED, w=12, head=32)
    sparkles(c, [(440, 240)], YELLOW, 18)


# unintentionally = vô tình, không cố ý
@s("Part 7/2026/assets/vocabulary-unintentionally.webp")
def _(c):
    room(c, "#eef0f8")
    f = behind(c, "an", 300, 420, 430, "cheek", (17, 16, "open", 40), "surprised", look=.8)
    drops(c, f, -1)
    desk(c, 60, 420, 760)
    laptop(c, 600, 420, 170, scr="#dcebfa")
    with turn(c, 470, 400, 62):
        mug(c, 470, 430, 66, RED, hot=False)
    c.shape([(500, 404), (560, 396), (650, 402), (720, 412), (660, 424), (520, 424)], "#8d5a3c", **F)
    [c.oval(x, y, 7, 9, "#8d5a3c", **F) for x, y in ((540, 380), (560, 366), (700, 440), (690, 470))]
    c.stroke([(700, 420), (702, 460)], "#8d5a3c", w=9)
    bolt(c, 640, 330, 44, ORANGE)
    say(c, 470, 100, 210, 96, (350, 190), "Oops!", size=52, ink=RED)


# The stand is mobile = giá đỡ là di động
@s("Part 7/2026/assets/vocabulary-mobilestand.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 400, 605), "#fdeef3", **F)
    c.poly(rect_pts(400, -5, 805, 605), "#e4f1fb", **F)
    c.poly(rect_pts(-5, 520, 805, 605), "#dcb58a", **F)
    c.rrect(385, -5, 415, 160, "#b9c6de", r=2, **F)
    sofa(c, 690, 520, 200, BLUE)
    bed(c, 80, 520, 200, PINK)
    c.rrect(320, 160, 580, 330, DARK, r=10, **F)
    c.poly(rect_pts(334, 174, 566, 316), "#8fc4ea", **F)
    c.poly([(430, 214), (430, 276), (484, 245)], WHITE, **F)
    seg(c, 450, 330, 450, 530, STEEL, 16)
    c.rrect(370, 420, 530, 436, STEEL, r=5, **F)
    c.rrect(350, 530, 550, 548, STEEL, r=7, **F)
    [wheel(c, x, 566, 18) for x in (370, 530)]
    f = who(c, "kim", 230, 590, 400, "hip", (22, 0, "open", 0), "happy", look=.9, legs="walk")
    leader(c, [(600, 400), (720, 400)], ORANGE, w=15, head=42)
    [marks(c, x, 566, 200, 26, 44, 3, 30, "#8b93ad", 4) for x in (370,)]


# tear off = xé (túi) ra
@s("Part 7/2026/assets/vocabulary-tearoff.webp")
def _(c):
    full(c, "#e3bd92")
    c.poly(rect_pts(-5, -5, 805, 605), WOOD, **F)
    c.rrect(200, 20, 600, 360, WHITE, r=5, **F)
    c.text((400, 64), "FORM", 44, color=NAVY)
    [seg(c, 240, 120 + i * 44, 560 - (i % 2) * 70, 120 + i * 44, GREY, 9) for i in range(5)]
    [seg(c, 204 + i * 27, 360, 218 + i * 27, 360, "#8b93ad", 4) for i in range(8)]
    with turn(c, 200, 400, 11):
        pts = [(200, 384), (600, 384), (600, 530), (200, 530)]
        c.poly([(200 + i * 20, 384 + (5 if i % 2 else -3)) for i in range(21)] + [(600, 530), (200, 530)], "#fff7dc", **F)
        c.text((290, 424), "Name", 30, color=NAVY)
        seg(c, 340, 430, 560, 430, GREY, 6)
        c.text((290, 480), "Date", 30, color=NAVY)
        seg(c, 340, 486, 560, 486, GREY, 6)
    hand(c, 640, 530, 17, 200, "grip", SKIN[1])
    c.tube([(860, 620), (690, 552)], 84, 60, TEAL, **F)
    hand(c, 180, 230, 17, -10, "open", SKIN[1], -1)
    c.tube([(-60, 260), (120, 238)], 84, 60, TEAL, **F)
    leader(c, [(100, 390), (100, 510)], RED, w=14, head=42)


# flimsy = mỏng manh, yếu ớt, không chắc chắn
@s("Part 7/2026/assets/vocabulary-flimsy.webp")
def _(c):
    outdoor(c, 460, sun_=(690, 80), clouds=((130, 70, .9),))
    f = who(c, "di", 290, 585, 430, "cheek", (22, -4, "grip"), "surprised", look=.8)
    drops(c, f, -1)
    x, y = f["hands"][1]
    X = x + 60
    c.stroke([(X - 50, y + 60), (X - 46, y - 6), (x + 4, y - 2)], "#ee8d84", w=9, smooth=True)
    c.stroke([(X + 50, y + 60), (X + 40, y - 10), (x + 10, y)], "#ee8d84", w=9, smooth=True)
    c.poly([(X - 74, y + 50), (X + 74, y + 50), (X + 84, y + 200), (X + 50, y + 176), (X + 24, y + 214), (X - 6, y + 170), (X - 40, y + 210), (X - 84, y + 190)], "#f7b8b1", **F)
    [c.line([(X + a, y + 60), (X + a * 1.1 + 6, y + 150)], "#ee8d84", w=4) for a in (-46, -10, 34)]
    [apple(c, a, b, 22, col) for a, b, col in ((X - 60, y + 250, RED), (X + 20, y + 270, GREEN), (X - 110, 566, RED), (X + 120, 566, RED))]
    bottle(c, X + 84, y + 330, 90, TEAL)
    bread(c, X - 10, 588, 90)
    [c.stroke([(X + a, y + 214), (X + a, y + 236)], "#8fa3c9", w=4) for a in (-60, 20, 80)]


# withhold = giữ lại, từ chối cung cấp
@s("Part 7/2026/assets/vocabulary-withhold.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((110, 70, .8), (440, 50, .7)))
    [c.rrect(520 + i * 62, 520 - j * 50, 576 + i * 62, 564 - j * 50, "#c96a50", r=3, **F) for i in range(4) for j in range(5) if j < 2 or i < 5 - j - 1]
    c.stroke(rect_pts(516, 316, 768, 566), "#aab4cc", w=4, closed=True, smooth=False)
    c.rrect(556, 60, 740, 120, WHITE, r=14, **F)
    progress(c, 576, 90, 676, .5, 22, ORANGE)
    c.text((708, 92), "50%", 24, color=NAVY)
    f = who(c, "gus", 170, 585, 420, (15, 14, "grip"), (20, -4, "open", -60), "neutral", look=.8, role="suit")
    x, y = f["hands"][0]
    sack(c, x - 14, y + 90, 100)
    lock(c, x - 14, y + 66, 36)
    who(c, "bo", 420, 585, 410, (18, 4, "open"), "hip", "sad", look=-.8, role="worker")


# prompt = nhanh chóng, kịp thời
@s("Part 7/2026/assets/vocabulary-promptadj.webp")
def _(c):
    blob(c)
    f = behind(c, "ivy", 400, 440, 430, "front", "front", "happy", look=.5, role="lady")
    desk(c, 180, 440, 620, WOOD)
    laptop(c, 400, 440, 190, back=True)
    env(c, 120, 200, 130, 0)
    clock_(c, 120, 330, 46, 9, 0)
    c.text((120, 410), "9:00", 40, color=NAVY)
    env(c, 680, 200, 130, 0, "#cdeed6", seal=GREEN)
    clock_(c, 680, 330, 46, 9, 5)
    c.text((680, 410), "9:01", 40, color=GREEN)
    curve(c, (190, 150), (606, 150), -80, ORANGE, 11, 34)
    speed(c, 540, 190, 3, 60, 24)


# unprecedented = chưa từng có tiền lệ / chưa từng xảy ra trước đây
@s("Part 7/2026/assets/vocabulary-unprecedented.webp")
def _(c):
    full(c, SKY, "#c3cade", 440)
    shop(c, 400, 440, 380, 340, "#fbe3bd", "SALE", RED)
    f = who(c, "gus", 400, 450, 250, "cheek", "cheek", "surprised", look=0, role="clerk")
    burst(c, 670, 110, 74, "WOW!", ORANGE, size=40)
    crowd(c, 500, 12, 100, 3, 10, 790, up=(1, 4, 8, 10))
    crowd(c, 560, 11, 120, 7, 20, 780, up=(0, 3, 6, 9))
    crowd(c, 620, 10, 140, 9, 10, 790, up=(2, 5, 7))


# subsidiary = công ty con
@s("Part 7/2026/assets/vocabulary-subsidiary.webp")
def _(c):
    full(c, "#e4f1fb")
    world(c, 400, 300, 760, "#c9def0")
    tower(c, 230, 520, 230, 400, BLUE, 5, 6)
    c.oval(230, 180, 48, 48, WHITE, **F)
    star(c, 230, 180, 34)
    tower(c, 620, 520, 130, 200, BLUE, 3, 3)
    c.oval(620, 356, 32, 32, WHITE, **F)
    star(c, 620, 356, 22)
    curve(c, (356, 230), (600, 300), -90, ORANGE, 13, 38)
    c.oval(400, 530, 380, 16, "#b3cbe2", **F)
    c.text((230, 565), "HQ", 44, color=NAVY)
    c.text((620, 565), "SINGAPORE", 36, color=NAVY)


# distinguished = lỗi lạc, xuất chúng
@s("Part 7/2026/assets/vocabulary-distinguished.webp")
def _(c):
    full(c, "#e9eef8", "#c3cade", 480)
    c.poly([(330, 480), (470, 480), (600, 605), (200, 605)], RED, **F)
    [c.rrect(x - 8, 380, x + 8, 560, GOLD, r=4, **F) or 0 for x in (230, 570)]
    [c.oval(x, 376, 14, 14, GOLD, **F) for x in (230, 570)]
    f = who(c, "gus", 400, 580, 470, "hip", "wave", "smile", look=.2, role="suit", jacket=DARK)
    u = f["u"]
    [medal(c, 400 + d * u, f["sy"] + 14 * u, 13) for d in (4.5, 8.5)]
    stars(c, 400, 40, 5, 20, 50)
    for n, x, d in (("di", 70, 1), ("jo", 165, 1), ("eva", 640, -1), ("hal", 735, -1)):
        who(c, n, x, 588, 350, "clap", "clap", "happy", look=d * .8)


# respectively = theo thứ tự tương ứng
@s("Part 7/2026/assets/vocabulary-respectively.webp")
def _(c):
    blob(c)
    [(bust(c, n, 130, y, 74, "happy", "#dcebfa"), c.stroke(ellipse_pts(130, y, 74, 74, 40), col, w=8, closed=True), c.text((292, y), t, 46, color=col)) for n, y, t, col in (("di", 170, "ANNA", BLUE), ("bo", 420, "BEN", ORANGE))]
    [(c.rrect(580, y - 80, 750, y + 80, WHITE, r=14, **F), c.stroke(rr(580, y - 80, 750, y + 80, 14), col, w=8, closed=True), c.text((665, y + 4), t, 84, color=col)) for y, t, col in ((170, "90", BLUE), (420, "85", ORANGE))]
    [leader(c, [(372, y), (564, y)], col, w=13, head=38) for y, col in ((170, BLUE), (420, ORANGE))]


# operational successes and challenges = những thành công và thách thức về mặt hoạt động
@s("Part 7/2026/assets/vocabulary-opschallenges.webp")
def _(c):
    room(c, "#eef0fb")
    board(c, 200, 40, 770, 400)
    c.poly(rect_pts(210, 50, 484, 390), "#e4f5ea", **F)
    c.poly(rect_pts(486, 50, 760, 390), "#fdeae6", **F)
    trophy(c, 290, 150, 90)
    c.poly([(640, 66), (686, 146), (594, 146)], ORANGE, **F)
    c.text((640, 122), "!", 50, color=WHITE)
    [(tick(c, 240, 200 + i * 60, 30), seg(c, 276, 200 + i * 60, 450 - (i % 2) * 40, 200 + i * 60, GREY, 9)) for i in range(3)]
    [(c.oval(516, 200 + i * 60, 9, 9, RED, **F), seg(c, 546, 200 + i * 60, 726 - (i % 2) * 40, 200 + i * 60, GREY, 9)) for i in range(3)]
    cog(c, 400, 106, 34, GREEN)
    c.oval(400, 106, 11, 11, "#e4f5ea", **F)
    who(c, "hal", 110, 585, 400, "hip", "point", "smile", look=.8, role="suit")
    [behind(c, n, x, 610, 240, "front", "front", "smile", look=-.2) for n, x in (("di", 340), ("jo", 480), ("nan", 620))]


# I realize this is a lot to ask = Tôi biết đây là một yêu cầu khá lớn
@s("Part 7/2026/assets/vocabulary-alottoask.webp")
def _(c):
    room(c, "#fdf0dc")
    cal(c, 400, 130, 170, 150, {4: "o"}, title="FRIDAY", cols=5, rows=4)
    f = who(c, "leo", 190, 585, 400, "pray", "pray", "worried", look=.8)
    drops(c, f, -1)
    g = who(c, "ivy", 640, 585, 400, "hip", "cheek", "surprised", look=-.8)
    c.rrect(330, 440, 500, 585, "#d9a566", r=5, **F)
    pile(c, 415, 440, 12, 130)


# curated = được tuyển chọn, chọn lọc cẩn thận
@s("Part 7/2026/assets/vocabulary-curated.webp")
def _(c):
    full(c, "#efe6e0", "#b98a6a", 500)
    c.rrect(30, 60, 330, 500, "#8d5a3c", r=6, **F)
    [c.rrect(42, 74 + j * 142, 318, 200 + j * 142, "#6d4330", r=3, **F) for j in range(3)]
    [bottle(c, 66 + i * 45, 196 + j * 142, 100, "#8b8f9a", "#b9bcc6") for i in range(6) for j in range(3) if (i, j) not in ((1, 0), (4, 1), (2, 2))]
    f = who(c, "gus", 440, 588, 420, (13, 2, "grip"), "point", "smile", look=.8, role="waiter")
    x, y = f["hands"][0]
    bottle(c, x, y + 60, 110, GREEN)
    c.rrect(590, 330, 770, 350, GOLD, r=4, **F)
    c.rrect(610, 350, 750, 588, NAVY, r=6, **F)
    [bottle(c, x, 330, 130, col) for x, col in ((630, "#c94a55"), (680, GREEN), (730, "#d9a02e"))]
    stars(c, 680, 160, 3, 18, 46)


# nationwide = trên toàn quốc
@s("Part 7/2026/assets/vocabulary-nationwide.webp")
def _(c):
    full(c, "#cfe9f7")
    c.shape([(150, 170), (250, 90), (400, 120), (520, 70), (650, 130), (690, 250), (640, 360), (680, 470), (540, 540), (400, 500), (270, 530), (170, 430), (110, 300)], "#a9d9a0", **F)
    hub = (400, 310)
    pts = [(230, 190), (400, 180), (590, 180), (600, 380), (560, 470), (300, 450), (190, 330)]
    [c.stroke([hub, ((hub[0] + x) / 2 + (y - hub[1]) * .12, (hub[1] + y) / 2 - (x - hub[0]) * .12), (x, y)], WHITE, w=9, smooth=True) for x, y in pts]
    [pin(c, x, y + 4, 60, RED) for x, y in pts]
    van(c, 400, 350, 150, ORANGE)
    [box(c, x, y, 34, 26) for x, y in ((310, 260), (500, 260), (490, 400))]


# personally identifiable information = Thông tin nhận dạng cá nhân
@s("Part 7/2026/assets/vocabulary-personally-identifiable-information.webp")
def _(c):
    blob(c)
    c.rrect(90, 110, 560, 440, WHITE, r=24, **F)
    c.stroke(rr(90, 110, 560, 440, 24), LINE, w=4, closed=True)
    c.poly(rect_pts(90, 134, 560, 180), BLUE, **F)
    c.rrect(90, 110, 560, 150, BLUE, r=22, **F)
    bust(c, "cy", 180, 270, 62, "smile", "#dcebfa")
    [(c.text((270, 220 + i * 50), t, 24, color=STEEL, anchor="lm"), c.text((352, 220 + i * 50), v, 26, color=NAVY, anchor="lm")) for i, (t, v) in enumerate((("Name", "Amy Lee"), ("Phone", "555-0123"), ("Home", "12 Oak St.")))]
    [c.stroke(ellipse_pts(180, 396, 10 + i * 9, 13 + i * 10, 24, 150, 390), NAVY, w=4) for i in range(3)]
    c.rrect(270, 376, 520, 410, "#e9eef8", r=6, **F)
    [seg(c, 284 + i * 12, 380, 284 + i * 12, 406, NAVY, 3 + (i * 7) % 5) for i in range(19)]
    shield(c, 670, 400, 110, GREEN, "lock")


# privacy statement = Tuyên bố về quyền riêng tư
@s("Part 7/2026/assets/vocabulary-privacy-statement.webp")
def _(c):
    blob(c)
    f = who(c, "di", 170, 585, 420, "chin", (16, 4, "point"), "think", look=.8)
    c.rrect(330, 30, 640, 570, WHITE, r=12, **F)
    c.stroke(rr(330, 30, 640, 570, 12), LINE, w=4, closed=True)
    shield(c, 380, 100, 46, BLUE)
    c.text((524, 102), "YOUR DATA", 32, color=NAVY)
    [seg(c, 364, 176 + i * 30, 606 - (i % 3) * 34, 176 + i * 30, GREY, 9) for i in range(9)]
    c.rrect(364, 468, 396, 500, WHITE, r=5, **F)
    c.stroke(rr(364, 468, 396, 500, 5), GREEN, w=5, closed=True)
    tick(c, 382, 482, 30)
    c.text((414, 485), "I agree", 34, color=NAVY, anchor="lm")
    c.rrect(364, 516, 606, 556, BLUE, r=12, **F)
    c.text((485, 537), "SIGN UP", 26, color=WHITE)
    lock(c, 710, 320, 80)


# in accordance with = phù hợp với, theo như, đúng với
@s("Part 7/2026/assets/vocabulary-in-accordance-with.webp")
def _(c):
    outdoor(c, 420, sun_=(700, 80), clouds=((420, 60, .8),))
    road(c, 460)
    seg(c, 170, 200, 170, 470, STEEL, 13)
    c.oval(170, 150, 90, 90, WHITE, **F)
    c.stroke(ellipse_pts(170, 150, 80, 80, 50), RED, w=18, closed=True)
    c.text((170, 154), "50", 80, color=NAVY)
    car(c, 500, 560, 340, BLUE)
    c.rrect(410, 210, 650, 330, "#141a40", r=16, **F)
    c.text((530, 272), "50 km/h", 54, color="#62e08a")
    okc(c, 650, 210, 36)
    c.poly([(510, 330), (550, 330), (530, 360)], "#141a40", **F)


# comfort = sự thoải mái; sự an ủi
@s("Part 7/2026/assets/vocabulary-comfort.webp")
def _(c):
    room(c, "#fdeedd", "#c98a5e")
    c.oval(400, 560, 340, 36, "#e8c3a0", **F)
    window(c, 150, 150, 180, 170, "#2f3a73", lambda a, b, d, e: moon(c, 160, 140, 24))
    lampf(c, 690, 560, 380)
    c.rrect(230, 260, 330, 520, TEAL, r=40, **F)
    c.rrect(250, 420, 520, 520, TEAL, r=30, **F)
    c.rrect(236, 390, 300, 470, tint(TEAL, .15), r=26, **F)
    c.rrect(540, 440, 640, 520, tint(TEAL, .1), r=20, **F)
    [seg(c, x, 516, x, 550, BROWN, 13) for x in (270, 490, 570, 620)]
    f = sitside(c, "eva", 350, 424, 440, "out", face="happy", arm=(.12, -.03), top=ORANGE)
    x, y = f["hands"][0]
    mug(c, x + 14, y + 4, 44, RED)
    c.shape([(360, 380), (460, 370), (560, 420), (570, 470), (440, 470), (352, 440)], "#f2a49c", **F)
    [c.stroke([(380 + i * 50, 384 + i * 8), (376 + i * 50, 450)], "#fbd6d0", w=8) for i in range(4)]
    cat(c, 460, 390, 90, "#8b8fa8")


# on a rotating basis = Trên cơ sở luân phiên
@s("Part 7/2026/assets/vocabulary-on-a-rotating-basis.webp")
def _(c):
    blob(c)
    cal(c, 400, 300, 200, 180, {5: ORANGE, 6: ORANGE, 12: BLUE, 13: BLUE, 19: GREEN, 20: GREEN, 26: ORANGE, 27: ORANGE}, title="WEEKENDS", cols=7, rows=4)
    P = [(400, 80, "leo", ORANGE), (640, 460, "fay", BLUE), (160, 460, "gus", GREEN)]
    for a0, a1 in ((-70, 12), (56, 120), (164, 246)):
        c.stroke(ellipse_pts(400, 310, 270, 235, 40, a0, a1), NAVY, w=11)
        t = math.radians(a1 + 3)
        x, y = 400 + 270 * math.cos(t), 310 + 235 * math.sin(t)
        d = t + math.pi / 2
        c.poly([(x + 26 * math.cos(d), y + 26 * math.sin(d)), (x + 22 * math.cos(d + 2.3), y + 22 * math.sin(d + 2.3)), (x + 22 * math.cos(d - 2.3), y + 22 * math.sin(d - 2.3))], NAVY, **F)
    for x, y, n, col in P:
        bust(c, n, x, y, 66, "happy", WHITE)
        c.stroke(ellipse_pts(x, y, 66, 66, 40), col, w=9, closed=True)


# prime = tốt nhất; chính, chủ yếu
@s("Part 7/2026/assets/vocabulary-prime.webp")
def _(c):
    full(c, "#e9f2e4")
    [c.poly(p, "#d3dbea", **F) for p in (rect_pts(20, 20, 230, 180), rect_pts(20, 420, 230, 590), rect_pts(570, 20, 780, 180), rect_pts(570, 420, 780, 590))]
    c.poly(rect_pts(250, -5, 550, 605), "#e9e3d3", **F)
    c.poly(rect_pts(-5, 200, 805, 400), "#e9e3d3", **F)
    [tower(c, x, y, 70, h, "#aab8d6", 2, 3, door_=False) for x, y, h in ((80, 170, 110), (170, 170, 90), (80, 580, 120), (170, 580, 90), (630, 170, 100), (720, 170, 120), (630, 580, 90), (720, 580, 120))]
    c.oval(400, 420, 150, 40, "#fff0b0", **F)
    shop(c, 400, 420, 220, 190, "#fbe3bd", None, RED)
    c.poly([(400, 220), (346, 130), (454, 130)], GOLD, **F)
    c.oval(400, 110, 66, 66, GOLD, **F)
    star(c, 400, 110, 40, WHITE)
    [pin(c, x, y, 50, "#b9c2d8") for x, y in ((60, 60), (740, 60), (60, 470), (740, 470))]
    [who(c, n, x, 560, 130, "down", "wave", "happy", look=d, legs="walk") for n, x, d in (("di", 270, .8), ("jo", 330, .8), ("eva", 480, -.8), ("bo", 540, -.8))]
    [who(c, n, x, 390, 110, "down", "down", "happy", look=d, legs="walk") for n, x, d in (("gus", 130, .8), ("cy", 210, .8), ("max", 600, -.8), ("ivy", 690, -.8))]


# hectic bustle = sự nhộn nhịp đến mức căng thẳng, hối hả
@s("Part 7/2026/assets/vocabulary-hectic-bustle.webp")
def _(c):
    full(c, "#dfe6f2", "#8b93ad", 380)
    city(c, 380, "#aab8d6", 2, hmin=150, hmax=300)
    city(c, 380, "#8fa3c9", 7, hmin=80, hmax=190)
    bus(c, 170, 440, 250, RED, n=4)
    taxi(c, 420, 440, 190)
    car(c, 660, 440, 220, BLUE)
    [marks(c, x, 330, -90, 0, 30, 3, 30, ORANGE, 6) for x in (420, 660)]
    c.poly(rect_pts(-5, 450, 805, 605), "#c3cade", **F)
    for i, (n, x, l, r, r_, d) in enumerate((("hal", 60, "down", "phone", "suit", 1), ("di", 170, "down", "wave", None, 1), ("gus", 290, "phone", "down", "suit", -1), ("eva", 400, "down", "down", None, 1), ("bo", 510, "down", (8, -9, "grip"), None, -1), ("ivy", 620, "phone", "down", "lady", -1), ("jo", 735, "down", "down", None, -1))):
        f = who(c, n, x, 598 - (i % 2) * 14, 290, l, r, "neutral" if i % 2 else "worried", look=d * .8, role=r_, legs="run" if i % 2 else "walk")
        [(phone(c, f["hands"][j][0] + (3 if j else -3), f["hands"][j][1] - 10, 46, 6 if j else -8), regrip(c, f, j)) for j, q in ((0, l), (1, r)) if q == "phone"]


# measure = biện pháp; sự đo lường
@s("Part 7/2026/assets/vocabulary-measure.webp")
def _(c):
    room(c, "#eef4ee")
    f = who(c, "eva", 190, 585, 420, "hip", (19, -4, "point"), "happy", look=.8)
    x, y = f["hands"][1]
    c.rrect(x + 4, y - 44, x + 64, y + 44, WHITE, r=8, **F)
    c.stroke(rr(x + 4, y - 44, x + 64, y + 44, 8), LINE, w=4, closed=True)
    c.rrect(x + 22, y - 22, x + 46, y + 22, "#dfe6f4", r=5, **F)
    c.rrect(x + 24, y, x + 44, y + 20, GREEN, r=4, **F)
    [(c.oval(X, Y, 62, 62, WHITE, **F), c.stroke(ellipse_pts(X, Y, 62, 62, 40), GREEN, w=6, closed=True)) for X, Y in ((480, 130), (670, 130), (670, 300))]
    bulb(c, 480, 120, 30, on=False)
    solar(c, 670, 172, 84)
    c.oval(670, 300, 40, 40, "#e9eef8", **F)
    c.text((670, 301), "20°", 34, color=BLUE)
    [bolt(c, 470 + i * 70, 500 , h, YELLOW) for i, h in enumerate((130, 90, 54))]
    c.text((700, 500), "-30%", 50, color=GREEN)


# instance = ví dụ, trường hợp
@s("Part 7/2026/assets/vocabulary-instance.webp")
def _(c):
    room(c, "#eef0fb")
    c.rrect(60, 480, 740, 510, WOOD, r=5, **F)
    [folder(c, 130 + i * 135, 420 if i != 2 else 300, 120, "#cfd6e6" if i != 2 else YELLOW) for i in range(5)]
    [c.text((130 + i * 135, 430 if i != 2 else 312), "CASE %d" % (i + 1), 22 if i != 2 else 24, color=STEEL if i != 2 else NAVY) for i in range(5)]
    c.stroke(ellipse_pts(400, 296, 100, 90, 50), NAVY, w=13, closed=True)
    c.tube([(470, 364), (540, 440)], 20, 24, NAVY, **F)
    c.text((400, 120), "e.g.", 90, color=RED)


# objective = mục tiêu; khách quan
@s("Part 7/2026/assets/vocabulary-objective.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((120, 70, .9),))
    c.shape([(-10, 605), (-10, 560), (250, 520), (420, 470), (600, 440), (640, 460), (500, 520), (400, 605)], "#e9d9b4", **F)
    target(c, 620, 260, 150)
    [seg(c, x0, 400, x1, 480, BROWN, 12) for x0, x1 in ((560, 530), (680, 710))]
    f = who(c, "ivy", 210, 575, 390, "hip", "point", "happy", look=.8, role="lady")
    who(c, "jo", 90, 580, 380, "chest", "down", "happy", look=.8)


# possess = sở hữu, có (đồ vật, phẩm chất, khả năng)
@s("Part 7/2026/assets/vocabulary-possess.webp")
def _(c):
    room(c, "#eef4f8")
    f = who(c, "jo", 230, 585, 420, (12, 4, "grip"), (20, -4, "grip"), "happy", look=.8, tie=RED, top=WHITE)
    x, y = f["hands"][0]
    key(c, x, y + 6, 60, 80)
    x, y = f["hands"][1]
    c.rrect(x - 20, y - 110, x + 190, y + 20, WHITE, r=12, **F)
    c.stroke(rr(x - 20, y - 110, x + 190, y + 20, 12), BLUE, w=6, closed=True)
    c.rrect(x - 20, y - 110, x + 190, y - 78, BLUE, r=10, **F)
    c.text((x + 85, y - 93), "DRIVER LICENSE", 20, color=WHITE)
    bust(c, "jo", x + 26, y - 32, 32, "smile", "#dcebfa")
    [seg(c, x + 76, y - 54 + i * 22, x + 170 - i * 14, y - 54 + i * 22, GREY, 7) for i in range(3)]
    okc(c, x + 190, y + 16, 28)
    behind(c, "di", 650, 440, 370, "thumb", "front", "happy", look=-.8, role="lady", jacket=NAVY)
    desk(c, 520, 440, 790, WOOD)


# complete = đầy đủ; hoàn thành
@s("Part 7/2026/assets/vocabulary-complete.webp")
def _(c):
    blob(c)
    S = 120
    for j in range(2):
        for i in range(3):
            puzzle(c, 270 + i * S, 200 + j * S, S, (BLUE, GREEN, ORANGE, PURPLE, YELLOW, TEAL)[i + 3 * j], (0, 0, 0, 0))
    [c.oval(330 + i * S, 200 + j * S, 17, 17, (BLUE, GREEN, PURPLE, YELLOW)[i + 2 * j], **F) for i in range(2) for j in range(2)]
    [c.oval(270 + i * S, 260, 17, 17, (BLUE, GREEN, ORANGE)[i], **F) for i in range(3)]
    c.stroke(rr(206, 136, 574, 384, 8), GREEN, w=9, closed=True)
    okc(c, 574, 136, 40)
    c.text((390, 450), "6 / 6", 64, color=GREEN)
    f = who(c, "cy", 690, 585, 380, "thumb", "cheer", "laugh", look=-.8)
    who(c, "bo", 100, 585, 380, "cheer", "thumb", "happy", look=.8)


# vary from … to … = dao động / thay đổi / khác nhau từ … đến …
@s("Part 7/2026/assets/vocabulary-vary-from-to.webp")
def _(c):
    blob(c, "#fff0dd")
    c.rrect(50, 440, 750, 466, WOOD, r=6, **F)
    [cake(c, x, 440, w, k) for x, w, k in ((110, 70, 0), (260, 110, 1), (440, 150, 2), (650, 200, 4))]
    tag(c, 110, 300, "$10", GREEN, 46)
    tag(c, 650, 160, "$50", RED, 60)
    leader(c, [(190, 280), (560, 180)], NAVY, w=11, head=34)
    seg(c, 80, 530, 720, 530, "#c3cade", 14)
    [c.oval(x, 530, 20, 20, col, **F) for x, col in ((80, GREEN), (720, RED))]
    seg(c, 80, 530, 720, 530, ORANGE, 9)
    [c.oval(x, 530, 22, 22, col, **F) for x, col in ((80, GREEN), (720, RED))]


# single introductory session = một buổi giới thiệu duy nhất
@s("Part 7/2026/assets/vocabulary-single-introductory-session.webp")
def _(c):
    room(c, "#e6f1ee", "#aab8c9")
    c.rrect(60, 40, 330, 110, GREEN, r=10, **F)
    c.text((195, 76), "WELCOME!", 44, color=WHITE)
    cal(c, 650, 130, 200, 180, {9: "o"}, title="MAY", cols=7, rows=4)
    burst(c, 740, 250, 44, "x1", ORANGE, size=36)
    f = who(c, "max", 190, 585, 420, "wave", "point", "happy", look=.8, top=ORANGE, sleeves="short", lanyard=BLUE)
    [who(c, n, x, 588, 340, l, r, "happy", look=-.7) for n, x, l, r in (("di", 430, "down", "wave"), ("gus", 540, "chest", "down"), ("cy", 640, "down", "down"))]


# violate = vi phạm
@s("Part 7/2026/assets/vocabulary-violate.webp")
def _(c):
    outdoor(c, 420, sun_=None, clouds=((420, 60, .8),))
    road(c, 470)
    seg(c, 150, 190, 150, 480, STEEL, 13)
    c.oval(150, 140, 84, 84, BLUE, **F)
    c.stroke(ellipse_pts(150, 140, 74, 74, 50), RED, w=16, closed=True)
    seg(c, 98, 88, 202, 192, RED, 16)
    car(c, 360, 560, 360, RED)
    f = who(c, "gus", 650, 590, 400, (11, 4, "grip"), (6, 4, "grip"), "angry", look=-.8, role="guard")
    x, y = f["hands"][0]
    c.rrect(x - 40, y - 50, x + 24, y + 30, YELLOW, r=4, **F)
    [seg(c, x - 30, y - 34 + i * 16, x + 14, y - 34 + i * 16, "#c98a2e", 5) for i in range(4)]
    sheet(c, 440, 400, 44, 56, 8, 3)


# timely fashion = kịp thời, đúng lúc, trong thời gian hợp lý
@s("Part 7/2026/assets/vocabulary-timely-fashion.webp")
def _(c):
    blob(c)
    seg(c, 60, 470, 740, 470, "#c3cade", 15)
    seg(c, 60, 470, 470, 470, GREEN, 15)
    flag(c, 660, 466, 170, RED)
    clock_(c, 660, 240, 56, 5, 0)
    c.text((660, 522), "5:00", 40, color=RED)
    c.text((470, 522), "4:30", 40, color=GREEN)
    f = who(c, "bo", 330, 458, 330, "down", (20, 4, "grip"), "happy", look=.9, legs="run", lean=6)
    x, y = f["hands"][1]
    env(c, x + 40, y - 6, 96, -6)
    okc(c, x + 90, y - 50, 28)
    speed(c, 90, 330, 4, 90, 34)


# wish to + V = muốn / mong muốn làm gì
@s("Part 7/2026/assets/vocabulary-wish-to-v.webp")
def _(c):
    blob(c)
    f = who(c, "leo", 200, 580, 420, "chest", (18, 6, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    c.rrect(x - 30, y - 90, x + 70, y + 40, WHITE, r=5, **F)
    c.stroke(rr(x - 30, y - 90, x + 70, y + 40, 5), LINE, w=3, closed=True)
    c.text((x + 20, y - 68), "CV", 28, color=NAVY)
    bust(c, "leo", x - 4, y - 28, 20, "smile", "#dcebfa")
    [seg(c, x + 26, y - 38 + i * 16, x + 58, y - 38 + i * 16, GREY, 5) for i in range(4)]
    c.shape(ellipse_pts(570, 210, 200, 160, 30), WHITE, **F)
    c.stroke(ellipse_pts(570, 210, 200, 160, 50), LINE, w=4, closed=True)
    [c.oval(a, b, r, r, "#dfe6f4", **F) for a, b, r in ((376, 160, 16), (334, 150, 10))]
    behind(c, "leo", 570, 270, 230, "front", "front", "happy", look=0, role="suit", jacket=NAVY, tie=RED)
    desk(c, 440, 270, 700, WOOD, 340)
    c.rrect(500, 290, 640, 326, GOLD, r=5, **F)
    c.text((570, 309), "MANAGER", 24, color=NAVY)
    star(c, 690, 130, 24)


# steady = ổn định
@s("Part 7/2026/assets/vocabulary-steady.webp")
def _(c):
    blob(c, "#e4f5ea")
    seg(c, 40, 540, 760, 540, "#c98a4e", 10)
    for i in range(5):
        x = 110 + i * 145
        h = 100 + i * 76
        c.poly([(x - 34, 480), (x + 34, 480), (x + 26, 536), (x - 26, 536)], "#d9775f", **F)
        seg(c, x, 480, x, 480 - h + 30, "#3f9a5a", 9)
        [leaf(c, x, 476 - k * 44, 44, a, GREEN) for k in range(1 + i * 1 + 1) for a in (-150, -30)]
        c.text((x, 570), str(2022 + i), 26, color=NAVY)
    leader(c, [(70, 340), (730, 20)], ORANGE, w=10, head=34, dashed=True)


# be down = bị ngừng hoạt động / bị lỗi / không truy cập được
@s("Part 7/2026/assets/vocabulary-be-down.webp")
def _(c):
    full(c, "#e4e8f2", "#aab4cc", 480)
    monitor(c, 420, 440, 330, scr="#26305c")
    c.text((420, 250), "ERROR", 60, color="#ff7b6e")
    c.text((420, 320), "00:30:00", 40, color=WHITE)
    desk(c, 240, 440, 600, WOOD)
    server(c, 700, 560, 130, 330, ok=False)
    [c.stroke([(680 + i * 24, 220), (670 + i * 24, 190), (686 + i * 24, 164), (676 + i * 24, 136)], "#8b93ad", w=9, smooth=True) for i in range(3)]
    f = who(c, "di", 140, 585, 420, "cheek", "cheek", "surprised", look=.8)
    drops(c, f, -1)


# be due to = được trả cho, thuộc về (ai)
@s("Part 7/2026/assets/vocabulary-be-due-to.webp")
def _(c):
    outdoor(c, 460, sun_=(400, 70), clouds=((110, 70, .8), (690, 60, .8)))
    house(c, 400, 540, 280, "#fbe3bd", GREEN)
    okc(c, 400, 230, 40)
    f = who(c, "gus", 170, 588, 410, "hip", (22, 2, "grip"), "happy", look=.9, role="suit")
    x, y = f["hands"][1]
    env(c, x + 26, y - 8, 90, -4, WHITE, open_=True)
    bill(c, x + 26, y - 44, 70, -4)
    who(c, "max", 620, 588, 420, (24, 2, "open"), "thumb", "laugh", look=-.9, role="worker")


# take the liberty of + V-ing = mạn phép / tự cho phép mình
@s("Part 7/2026/assets/vocabulary-take-the-liberty-of-v-ing.webp")
def _(c):
    room(c, "#eef0fb")
    c.rrect(330, 50, 770, 400, WHITE, r=14, **F)
    c.stroke(rr(330, 50, 770, 400, 14), LINE, w=4, closed=True)
    c.rrect(330, 50, 770, 94, BLUE, r=12, **F)
    env(c, 362, 72, 32)
    c.text((360, 132), "To:", 32, color=STEEL, anchor="lm")
    c.rrect(430, 112, 560, 152, "#e9eef8", r=18, **F)
    c.text((495, 133), "Client", 28, color=NAVY)
    c.text((360, 192), "Cc:", 32, color=STEEL, anchor="lm")
    c.rrect(424, 166, 620, 218, "#d6f1df", r=24, **F)
    c.stroke(rr(424, 166, 620, 218, 24), GREEN, w=5, closed=True)
    bust(c, "jo", 452, 192, 20, "smile", WHITE)
    c.text((526, 193), "+ Alex", 32, color=GREEN)
    [seg(c, 360, 256 + i * 32, 720 - (i % 2) * 80, 256 + i * 32, GREY, 9) for i in range(4)]
    f = who(c, "ivy", 170, 585, 420, "chest", "point", "smile", look=.8, role="lady")
    drops(c, f, -1)


# make up for = bù lại
@s("Part 7/2026/assets/vocabulary-make-up-for.webp")
def _(c):
    blob(c)
    (a, b), (d, e) = balance(c, 400, 566, 430, 0, 260)
    clock_(c, a, b - 60, 54, 4, 0)
    c.text((a, 86), "LATE", 46, color=RED)
    c.text((d, 86), "GIFT", 46, color=GREEN)
    gift(c, d - 34, e + 2, 74, GREEN)
    tag(c, d + 44, e - 30, "-20%", RED, 30)
    [who(c, n, x, 588, 180, l, r, m, look=k) for n, x, l, r, m, k in (("ivy", 300, "hip", "shrug", "smile", .6), ("leo", 510, "thumb", "hip", "happy", -.6))]


# I have plenty to go around = tôi có đủ (dư) để chia cho mọi người
@s("Part 7/2026/assets/vocabulary-i-have-plenty-to-go-around.webp")
def _(c):
    outdoor(c, 440, sun_=(90, 80), clouds=((690, 70, .8),))
    f = behind(c, "nan", 400, 400, 380, "upopen", "upopen", "laugh", look=0)
    desk(c, 200, 400, 600, WHITE, 560, None)
    [cookie(c, 250 + i * 50, 384 - j * 26 + (i % 2) * 4, 24) for j in range(3) for i in range(7) if j <= min(i, 6 - i)]
    [cookie(c, 250 + i * 50, 384, 24) for i in range(7)]
    for n, x, h, l, r, d in (("boy", 90, 270, "wave", (12, 0, "grip"), 1), ("girl", 180, 260, "down", (12, 0, "grip"), 1), ("jo", 640, 350, (13, -2, "grip"), "wave", -1), ("di", 740, 340, (13, -2, "grip"), "down", -1)):
        f = who(c, n, x, 588, h, l, r, "happy", look=d * .8)
        X, Y = f["hands"][1 if d > 0 else 0]
        cookie(c, X, Y - 14, 22)


# slightly = hơi, một chút
@s("Part 7/2026/assets/vocabulary-slightly.webp")
def _(c):
    blob(c)
    [c.rrect(x - 74, 500 - h, x + 74, 500, col, r=8, **F) for x, h, col in ((290, 270, "#a9c6f2"), (510, 300, BLUE))]
    seg(c, 180, 503, 620, 503, NAVY, 7)
    c.text((290, 380), "$50", 54, color=WHITE)
    c.text((510, 380), "$52", 54, color=WHITE)
    [seg(c, 216 + i * 24, 230, 230 + i * 24, 230, NAVY, 4) for i in range(17)]
    leader(c, [(640, 262), (640, 200)], ORANGE, w=9, head=24)
    c.text((700, 216), "+$2", 40, color=ORANGE)
    f = who(c, "gus", 110, 585, 380, "hip", (16, -8, "point"), "smile", look=.8)


# occasionally = thỉnh thoảng
@s("Part 7/2026/assets/vocabulary-occasionally.webp")
def _(c):
    full(c, "#fdf0dc", "#c98a5e", 480)
    c.rrect(40, 40, 400, 400, WHITE, r=16, **F)
    c.rrect(40, 40, 400, 96, RED, r=14, **F)
    c.text((220, 69), "MAY", 38, color=WHITE)
    for j in range(5):
        for i in range(6):
            x, y = 76 + i * 58, 132 + j * 54
            on = (i, j) in ((2, 1), (4, 3))
            c.rrect(x - 24, y - 22, x + 24, y + 22, "#ffe08a" if on else "#f3f6fc", r=6, **F)
            (seg(c, x - 7, y - 14, x - 7, y + 14, RED, 5), seg(c, x + 7, y - 14, x + 7, y + 14, RED, 5)) if on else c.oval(x, y, 4, 4, "#c3cade", **F)
    f = behind(c, "eva", 610, 430, 390, "chest", (11, -2, "grip"), "happy", look=-.4, top=PURPLE)
    desk(c, 440, 430, 780, WHITE, 590, None)
    plate(c, 600, 432, 130)
    c.shape([(560, 424), (580, 400), (630, 396), (646, 424)], "#c9774a", **F)
    leaf(c, 640, 412, 30, -30)
    x, y = f["hands"][1]
    seg(c, x, y - 34, x, y + 24, STEEL, 6)
    glass(c, 730, 432, 70, .6, "#c94a55")
    [flower(c, 480, 432, 60, RED)]


# word of mouth = truyền miệng
@s("Part 7/2026/assets/vocabulary-word-of-mouth.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 370)
    for i, (n, x) in enumerate((("di", 100), ("jo", 270), ("eva", 440), ("gus", 610), ("cy", 730))):
        who(c, n, x if i < 4 else 730, 566, 330, "cheek" if i in (0,) else "down", (8, -12, "open", -70) if i < 4 else "chin", "surprised" if i == 4 else "happy", look=.9 if i < 4 else -.8)
    for i, x in enumerate((130, 300, 470, 640)):
        say(c, x + 20, 120 - (i % 2) * 14, 130, 90, (x - 6, 210))
        (burger(c, x + 20, 142 - (i % 2) * 14, 56))
        star(c, x + 62, 96 - (i % 2) * 14, 12)


# by the very nature of their business = Bởi bản chất kinh doanh của họ
@s("Part 7/2026/assets/vocabulary-by-the-very-nature-of-their-business.webp")
def _(c):
    full(c, "#cfe9cf")
    c.stroke([(-20, 520), (180, 430), (330, 480), (520, 400), (640, 240), (820, 200)], "#f3ead2", w=80, smooth=True)
    [pin(c, x, y, 76, col) for x, y, col in ((110, 400, "#b9c2d8"), (350, 420, "#b9c2d8"), (660, 180, RED))]
    van(c, 510, 420, 270, ORANGE, box="#fff0dd")
    awning(c, 390, 520, 300, 34, RED)
    c.rrect(400, 334, 510, 376, "#6d4a34", r=4, **F)
    bust(c, "max", 452, 356, 20, "happy", "#6d4a34", hat_="chef")
    burger(c, 455, 290, 70)
    [bush_tree(c, x, y, 90) for x, y in ((60, 260), (250, 300), (720, 420), (640, 560), (330, 180))]
    curve(c, (150, 330), (320, 350), -40, NAVY, 8, 24, True)
    curve(c, (400, 210), (620, 140), -50, NAVY, 8, 24, True)
    [who(c, n, x, 590, 130, "wave", "down", "happy", look=.8) for n, x in (("di", 420), ("jo", 480))]


# reliance = sự phụ thuộc, sự tin cậy
@s("Part 7/2026/assets/vocabulary-reliance.webp")
def _(c):
    full(c, SKY, "#7fbde0", 480)
    cloud(c, 120, 90, .9)
    cloud(c, 690, 70, .8)
    c.rrect(150, 230, 650, 268, GRASS, r=14, **F)
    c.rrect(170, 262, 630, 290, "#b9875a", r=10, **F)
    [house(c, x, 232, 90, "#fbe3bd", col) for x, col in ((220, RED), (320, BLUE), (560, PURPLE))]
    tower(c, 440, 232, 80, 130, TEAL, 3, 4)
    c.poly([(360, 290), (440, 290), (430, 560), (370, 560)], ORANGE, **F)
    c.oval(400, 420, 60, 60, WHITE, **F)
    palm(c, 392, 462, 80)
    luggage(c, 428, 462, 36, RED)
    c.stroke([(376, 300), (396, 326), (380, 346), (402, 364)], BROWN, w=5, smooth=False)
    c.stroke([(424, 500), (404, 520), (420, 546)], BROWN, w=5, smooth=False)
    c.oval(400, 566, 110, 16, "#5fa3cc", **F)
    f = None
    [marks(c, 400, 420, a, 84, 110, 3, 24, RED, 6) for a in (0, 180)]


# moving forward = tiến lên, tiếp tục thực hiện
@s("Part 7/2026/assets/vocabulary-moving-forward.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 805, 605), "#e4f1fb", **F)
    c.poly([(250, 605), (360, 330), (440, 330), (550, 605)], "#7d84a0", **F)
    [c.poly([(396 - k, 350 + i * 80), (404 + k, 350 + i * 80), (408 + k, 390 + i * 80), (392 - k, 390 + i * 80)], WHITE, **F) for i, k in ((0, 0), (1, 3), (2, 6))]
    c.poly(rect_pts(-5, 330, 805, 334), "#b9d3a9", **F)
    [c.poly(p, GRASS, **F) for p in ([(-5, 334), (359, 334), (250, 605), (-5, 605)], [(441, 334), (805, 334), (805, 605), (550, 605)])]
    laptop(c, 400, 322, 230)
    okc(c, 400, 230, 40)
    f = who(c, "hal", 400, 590, 230, "cheer", "hip", "happy", look=.3, role="suit", legs="walk")
    pile(c, 120, 560, 9, 120)
    noc(c, 120, 430, 36)
    c.rrect(590, 430, 770, 490, RED, r=8, **F)
    c.text((680, 462), "FROM NOW", 30, color=WHITE)
    seg(c, 680, 490, 680, 580, WHITE, 10)


# as a courtesy = Với thiện chí / Như một cử chỉ lịch sự
@s("Part 7/2026/assets/vocabulary-as-a-courtesy.webp")
def _(c):
    full(c, "#fdeedd", "#c98a5e", 480)
    f = who(c, "hal", 180, 588, 430, (3, 13, "fist"), (22, 0, "open", -10), "smile", look=.9, role="waiter", lean=5)
    x, y = f["hands"][1]
    plate(c, x + 40, y - 6, 120, STEEL)
    cake(c, x + 40, y - 12, 80, 1)
    tag(c, x + 46, y - 150, "$0", GREEN, 50)
    behind(c, "di", 560, 440, 380, "clap", "clap", "love", look=-.8)
    behind(c, "bo", 690, 440, 390, "front", "cheer", "laugh", look=-.8)
    desk(c, 440, 440, 780, WHITE, 590, None)
    [plate(c, x, 442, 80) for x in (540, 690)]
    heart(c, 600, 130, 22)


# If all goes according to schedule = Nếu mọi chuyện diễn ra theo đúng lịch trình
@s("Part 7/2026/assets/vocabulary-if-all-goes-according-to-schedule.webp")
def _(c):
    blob(c)
    board(c, 60, 60, 740, 420)
    [c.text((150 + i * 120, 96), t, 28, color=NAVY) for i, t in enumerate(("FEB", "MAR", "APR", "MAY", "JUNE"))]
    [seg(c, 90 + i * 120, 120, 90 + i * 120, 400, "#e3e8f3", 3) for i in range(6)]
    [c.rrect(100 + a * 120, 134 + j * 64, 100 + b * 120 - 16, 176 + j * 64, col, r=12, **F) for j, (a, b, col) in enumerate(((0, 1.2, GREEN), (1, 2.4, GREEN), (2, 3.4, ORANGE), (3, 4, "#c3cee6")))]
    [tick(c, x, y, 30, WHITE) for x, y in ((160, 156), (290, 220))]
    shop(c, 640, 404, 120, 120, "#fbe3bd", "OPEN", RED)
    star(c, 640, 250, 24)
    f = who(c, "max", 330, 590, 200, "cheer", "point", "happy", look=.8, role="worker")


# association = Hiệp hội, tổ chức; sự liên kết
@s("Part 7/2026/assets/vocabulary-association.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((90, 60, .8), (710, 60, .8)))
    [shop(c, x, 480, 150, 190, "#fbe3bd", None, col) for x, col in ((120, RED), (310, BLUE), (490, GREEN), (680, PURPLE))]
    [f_(x) for x, f_ in ((120, lambda x: bread(c, x, 280, 76)), (310, lambda x: fish(c, x, 262, 70)), (490, lambda x: shirt(c, x, 262, 60, GREEN)), (680, lambda x: book(c, x, 262, 40, 54, PURPLE)))]
    c.stroke([(120, 210), (310, 150), (490, 150), (680, 210)], ORANGE, w=9, smooth=True)
    c.oval(400, 110, 62, 62, WHITE, **F)
    c.stroke(ellipse_pts(400, 110, 62, 62, 40), ORANGE, w=8, closed=True)
    shake(c, 400, 108, 24, RED, BLUE)
    F_ = [who(c, n, x, 592, 230, (13, 2, "open"), (13, 2, "open"), "happy", look=0, role=r) for n, x, r in (("max", 160, "chef"), ("pop", 320, "farmer"), ("nan", 480, "clerk"), ("jo", 640, "worker"))]
    [c.oval((F_[i]["hands"][1][0] + F_[i + 1]["hands"][0][0]) / 2, F_[i]["hands"][1][1], 16, 13, SKIN[1], **F) for i in range(3)]


# late-stage = Giai đoạn cuối
@s("Part 7/2026/assets/vocabulary-late-stage.webp")
def _(c):
    blob(c)
    for i in range(5):
        x = 60 + i * 138
        c.poly([(x, 420), (x + 110, 420), (x + 146, 470), (x + 110, 520), (x, 520), (x + 34, 470)], GREEN if i < 3 else ORANGE if i == 3 else "#d3dbea", **F)
        c.text((x + 78, 472), str(i + 1), 50, color=WHITE)
    rocket(c, 530, 250, 260, 0, fire=False)
    [seg(c, x, 170, x, 396, STEEL, 9) for x in (440, 620)]
    [seg(c, 440, y, 470, y, STEEL, 7) for y in (220, 300)]
    [seg(c, 590, y, 620, y, STEEL, 7) for y in (220, 300)]
    f = who(c, "jo", 250, 400, 270, (9, 8, "grip"), "point", "happy", look=.8, role="doctor")
    x, y = f["hands"][0]
    clipb(c, x, y, 56, 72, -6, 3, "vv ")
    progress(c, 80, 80, 330, .85, 28, ORANGE)


# It will be paid upon delivery. = Nó sẽ được thanh toán sau khi giao hàng
@s("Part 7/2026/assets/vocabulary-it-will-be-paid-upon-delivery.webp")
def _(c):
    outdoor(c, 480, sun_=None, clouds=((130, 70, .8),))
    c.rrect(500, 40, 805, 560, "#fbe3bd", r=2, **F)
    door(c, 690, 560, 160, 380, TEAL, open_=True)
    f = who(c, "bo", 220, 588, 420, "hip", (22, 0, "open", 0), "happy", look=.9, role="worker", hat_="cap")
    c.rrect(60, 420, 180, 588, "#d9a566", r=5, **F)
    c.rrect(108, 420, 132, 588, "#c98a4e", r=2, **F)
    chair(c, 120, 520, 70, WHITE)
    okc(c, 180, 420, 24)
    g = who(c, "di", 560, 588, 400, (24, 0, "grip"), "hip", "happy", look=-.9)
    x, y = g["hands"][0]
    [bill(c, x - 20, y - 4 - i * 9, 84, -4 + i * 5) for i in range(3)]


# instrumental = góp phần quan trọng, thiết yếu
@s("Part 7/2026/assets/vocabulary-instrumental.webp")
def _(c):
    blob(c)
    [cog(c, x, y, r, col, a0=a) for x, y, r, col, a in ((470, 180, 84, BLUE, 0), (640, 270, 90, ORANGE, 8), (590, 440, 70, GREEN, 14))]
    [c.oval(x, y, r, r, WHITE, **F) for x, y, r in ((470, 180, 28), (640, 270, 30), (590, 440, 23))]
    f = who(c, "fay", 200, 580, 430, "hip", (26, -2, "grip"), "happy", look=.9, top=PURPLE)
    x, y = f["hands"][1]
    cog(c, 440, 336, 74, GOLD, a0=20)
    star(c, 440, 336, 32, WHITE)
    [marks(c, 440, 336, a, 86, 116, 3, 24, YELLOW, 7) for a in (180, 90)]
    rocket(c, 720, 90, 110, 40)


# promise = lời hứa; triển vọng
@s("Part 7/2026/assets/vocabulary-promise.webp")
def _(c):
    full(c, "#fdf0dc", "#c9a07a", 480)
    who(c, "gus", 90, 588, 390, "chin", "down", "surprised", look=.8, role="chef")
    f = who(c, "boy", 240, 588, 320, (9, 6, "grip"), "thumb", "happy", look=.6, role="chef")
    x, y = f["hands"][0]
    plate(c, x - 6, y - 2, 84)
    c.shape([(x - 38, y - 8), (x - 16, y - 34), (x + 16, y - 28), (x + 26, y - 8)], "#c9774a", **F)
    leaf(c, x - 6, y - 28, 24, -60)
    c.shape(ellipse_pts(570, 230, 215, 195, 40), WHITE, **F)
    c.stroke(ellipse_pts(570, 230, 215, 195, 60), GOLD, w=7, closed=True)
    [c.oval(a, b, r, r, WHITE, **F) for a, b, r in ((372, 370, 17), (336, 392, 11))]
    f = who(c, "an", 560, 410, 310, "hip", (15, -8, "grip"), "happy", look=.2, role="chef")
    x, y = f["hands"][1]
    trophy(c, x + 10, y + 16, 90)
    stars(c, 470, 200, 1, 20)
    star(c, 440, 260, 16)
    star(c, 700, 300, 18)


# point it out to someone = chỉ ra điều gì đó cho ai đó biết
@s("Part 7/2026/assets/vocabulary-point-it-out-to-someone.webp")
def _(c):
    room(c, "#eef0fb")
    c.rrect(300, 60, 560, 410, WHITE, r=6, **F)
    c.stroke(rr(300, 60, 560, 410, 6), LINE, w=3, closed=True)
    [seg(c, 330, 106 + i * 36, 530 - (i % 3) * 30, 106 + i * 36, GREY, 9) for i in (0, 1, 2, 6, 7)]
    c.text((430, 246), "2 + 2 = 5", 40, color=NAVY)
    ring(c, 430, 246, 116, 34, RED, 7)
    f = who(c, "eva", 170, 585, 420, "hip", (28, -2, "point"), "smile", look=.8)
    g = who(c, "leo", 670, 585, 410, "chin", "head", "surprised", look=-.8)
    c.text((660, 110), "!", 80, color=RED)


# driving force = động lực thúc đẩy
@s("Part 7/2026/assets/vocabulary-driving-force.webp")
def _(c):
    outdoor(c, 440, sun_=(90, 80), clouds=((330, 60, .8),))
    road(c, 490, dash=False)
    tower(c, 540, 500, 210, 380, BLUE, 5, 5)
    c.rrect(410, 496, 670, 520, NAVY, r=8, **F)
    [wheel(c, x, 538, 26) for x in (460, 620)]
    f = who(c, "eva", 270, 566, 400, (26, 0, "open", 180), (26, 2, "open", 0), "happy", look=.9, legs="walk", lean=14, jacket=RED, top=WHITE)
    drops(c, f, -1)
    speed(c, 60, 420, 4, 90, 34)
    leader(c, [(672, 330), (752, 330)], ORANGE, w=17, head=46)


# tremendous = to lớn, khổng lồ, cực kỳ
@s("Part 7/2026/assets/vocabulary-tremendous.webp")
def _(c):
    full(c, "#25306b")
    for x, y, r, col in ((150, 130, 110, RED), (640, 110, 120, YELLOW), (400, 90, 80, TEAL)):
        [c.stroke([(x + r * .3 * math.cos(math.radians(a)), y + r * .3 * math.sin(math.radians(a))), (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))], col, w=7) for a in range(0, 360, 30)]
        [c.oval(x + r * 1.14 * math.cos(math.radians(a + 15)), y + r * 1.14 * math.sin(math.radians(a + 15)), 5, 5, col, **F) for a in range(0, 360, 30)]
    c.rrect(210, 230, 590, 420, GOLD, r=8, **F)
    c.poly(rect_pts(226, 246, 574, 420), "#5b3a78", **F)
    who(c, "kim", 400, 420, 170, "cheer", "wave", "laugh", top=GOLD)
    [who(c, n, x, 420, 140, "cheer", "cheer", "happy") for n, x in (("jo", 300), ("leo", 500))]
    crowd(c, 480, 13, 80, 3, 10, 790, up=(1, 4, 7, 10))
    crowd(c, 540, 12, 100, 7, 10, 790, up=(0, 3, 6, 9, 11))
    crowd(c, 610, 10, 130, 9, 10, 790, up=(1, 2, 5, 8))


# privilege = đặc ân, đặc quyền
@s("Part 7/2026/assets/vocabulary-privilege.webp")
def _(c):
    full(c, "#3a3260", "#5a4470", 480)
    c.poly([(420, 605), (500, 400), (640, 400), (740, 605)], RED, **F)
    door(c, 570, 420, 130, 270, GOLD, open_=True)
    c.rrect(500, 60, 640, 120, GOLD, r=8, **F)
    c.text((570, 91), "VIP", 50, color="#3a3260")
    [(seg(c, x, 420, x, 570, GOLD, 10), c.oval(x, 412, 12, 12, GOLD, **F)) for x in (330, 420, 740)]
    c.stroke([(330, 430), (375, 480), (420, 430)], RED, w=13, smooth=True)
    f = who(c, "eva", 570, 570, 330, "wave", (6, 10, "grip"), "happy", look=.2, top=TEAL, skirt=TEAL, lanyard=GOLD)
    [who(c, n, x, 585, 330, "down", "down", m, look=.8) for n, x, m in (("leo", 80, "sad"), ("bo", 170, "surprised"), ("di", 260, "sad"))]
    sparkles(c, [(470, 200), (680, 220)], YELLOW, 18)


# building permit = Giấy phép xây dựng
@s("Part 7/2026/assets/vocabulary-building-permit.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((90, 60, .8),))
    crane(c, 700, 550, 460, 240, d=-1)
    [c.rrect(560 + i * 62, 500 - j * 50, 616 + i * 62, 546 - j * 50, "#c9a98a", r=3, **F) for i in range(3) for j in range(2)]
    c.rrect(250, 60, 540, 440, "#fffdf3", r=8, **F)
    c.stroke(rr(250, 60, 540, 440, 8), GOLD, w=8, closed=True)
    c.text((395, 106), "APPROVED", 42, color=NAVY)
    c.stroke([(310, 270), (310, 200), (395, 140), (480, 200), (480, 270), (310, 270)], BLUE, w=6, smooth=False)
    c.stroke([(372, 270), (372, 220), (418, 220), (418, 270)], BLUE, w=6, smooth=False)
    [seg(c, 286, 310 + i * 28, 500 - i * 40, 310 + i * 28, GREY, 8) for i in range(3)]
    okc(c, 480, 388, 44)
    f = who(c, "max", 140, 588, 410, "hip", (20, -2, "grip"), "happy", look=.8, role="worker")


# commercial-free = Không có quảng cáo
@s("Part 7/2026/assets/vocabulary-commercial-free.webp")
def _(c):
    room(c, "#4b5590", "#5f5478")
    tv(c, 540, 350, 380, scr="#2b2350")
    c.poly(rect_pts(420, 480, 660, 500), WOOD, **F)
    [seg(c, x, 500, x, 570, WOOD, 12) for x in (440, 640)]
    X = 540
    who(c, "kim", X, 300, 150, "wave", (6, 0, "grip"), "shout", top=GOLD)
    guitar(c, X + 90, 210, 90)
    [note(c, a, b, 26, YELLOW) for a, b in ((430, 180), (640, 130))]
    c.rrect(60, 60, 250, 190, "#fdf3d6", r=8, **F)
    c.text((155, 126), "AD", 84, color=NAVY)
    ban(c, 155, 125, 88)
    sofa(c, 190, 580, 300, TEAL)
    [who(c, n, x, 590, 290, l, r, "happy", look=.8, legs="sit") for n, x, l, r in (("leo", 130, "down", "down"), ("di", 240, "down", "cheer"))]
    popcorn(c, 185, 480, 60)


# journal = tạp chí học thuật/chuyên ngành
@s("Part 7/2026/assets/vocabulary-journal.webp")
def _(c):
    blob(c)
    [c.rrect(120 + i * 14, 80 + i * 10, 420 + i * 14, 500 + i * 10, col, r=5, **F) for i, col in ((2, "#c3cade"), (1, "#dfe5f0"))]
    c.rrect(120, 80, 420, 500, "#1f5f8b", r=5, **F)
    c.rrect(120, 80, 420, 170, "#174a6d", r=5, **F)
    c.text((270, 112), "MEDICINE", 44, color=WHITE)
    c.text((270, 150), "Vol. 12, No. 3", 22, color="#a9d4f3")
    c.rrect(150, 200, 390, 360, WHITE, r=4, **F)
    heart(c, 220, 280, 40)
    c.stroke([(262, 280), (290, 280), (304, 240), (324, 320), (338, 280), (376, 280)], RED, w=6, smooth=False)
    [seg(c, 150, 396 + i * 28, 390 - i * 50, 396 + i * 28, "#8fc4ea", 8) for i in range(3)]
    f = who(c, "nan", 620, 580, 420, "read", "read", "smile", look=0, role="doctor")
    (a, b), (d, e) = f["hands"]
    openbook(c, (a + d) / 2, b - 6, 120, "#1f5f8b")


# transformation = sự biến đổi, sự chuyển đổi
@s("Part 7/2026/assets/vocabulary-transformation.webp")
def _(c):
    full(c, "#e4f5ea", "#a9d9a0", 500)
    sun(c, 700, 80, 36)
    c.tube([(20, 470), (220, 440), (330, 470)], 16, 12, BROWN, **F)
    leaf(c, 200, 440, 100, -50)
    caterpillar(c, 130, 446, 200, GREEN)
    c.tube([(330, 130), (470, 150)], 14, 12, BROWN, **F)
    c.shape([(400, 150), (440, 200), (440, 300), (400, 360), (362, 300), (362, 200)], "#c9b26a", **F)
    [c.stroke([(368, 200 + i * 34), (400, 214 + i * 34), (434, 200 + i * 34)], "#a8904c", w=5, smooth=True) for i in range(4)]
    butterfly(c, 636, 290, 224, ORANGE, YELLOW, 12)
    [leader(c, p, NAVY, w=12, head=34) for p in ([(250, 360), (330, 290)], [(452, 260), (520, 260)])]
    [flower(c, x, 590, 90, col) for x, col in ((560, RED), (640, PINK), (720, PURPLE))]


# functional = có chức năng, hoạt động bình thường
@s("Part 7/2026/assets/vocabulary-functional.webp")
def _(c):
    blob(c)
    laptop(c, 330, 500, 470)
    for f_, y in ((lambda x, y: cog(c, x, y, 26, BLUE), 270), (lambda x, y: wifi(c, x, y + 12, 28), 340), (lambda x, y: battery(c, x, y, 50, 26, .9), 410)):
        f_(180, y)
        seg(c, 236, y, 376, y, GREY, 10)
        c.rrect(410, y - 19, 486, y + 19, GREEN, r=19, **F)
        c.oval(466, y, 15, 15, WHITE, **F)
    okc(c, 536, 216, 44)
    who(c, "jo", 680, 580, 410, "thumb", "hip", "happy", look=-.8, role="mechanic")


# other than = ngoài, trừ
@s("Part 7/2026/assets/vocabulary-other-than.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((90, 40, .7), (720, 60, .7)))
    for i, (f_, ok) in enumerate(((lambda x, y: plane(c, x, y, 100, -8), 1), (lambda x, y: tower(c, x, y + 44, 64, 90, "#fbe3bd", 3, 4, roof=BLUE), 1), (lambda x, y: (cloud(c, x, y - 10, .55, "#8b93ad"), rain(c, x - 34, x + 34, y + 16, y + 44, 7)), 0), (lambda x, y: burger(c, x, y + 26, 80), 1), (lambda x, y: camera(c, x, y, 80), 1))):
        x = 90 + i * 155
        c.rrect(x - 66, 110, x + 66, 290, WHITE, r=10, **F)
        c.stroke(rr(x - 66, 110, x + 66, 290, 10), GREEN if ok else RED, w=6, closed=True)
        f_(x, 180)
        tick(c, x, 262, 32) if ok else xmark(c, x, 262, 26, RED)
    who(c, "leo", 340, 588, 260, "cheer", "wave", "happy")
    who(c, "di", 450, 588, 250, "wave", "cheer", "laugh")
    luggage(c, 250, 590, 100, ORANGE)


# upkeep = sự bảo trì, sự duy trì, chi phí bảo dưỡng
@s("Part 7/2026/assets/vocabulary-upkeep.webp")
def _(c):
    outdoor(c, 430, sun_=(90, 70), clouds=((420, 50, .7),))
    house(c, 600, 460, 300, "#fbe3bd", BLUE)
    [c.shape(ellipse_pts(x, 470, 64, 56, 14), "#4fae63", **F) for x in (70, 170, 270)]
    fence(c, -10, 330, 540, 60)
    f = who(c, "pop", 380, 588, 400, (22, 4, "grip"), "hip", "happy", look=-.8, role="farmer", hat_="straw")
    x, y = f["hands"][0]
    scissors(c, x - 32, y - 6, 110, 190, YELLOW)
    regrip(c, f, 0)
    [leaf(c, a, b, 18, d, "#4fae63") for a, b, d in ((230, 390, 20), (200, 360, -40), (260, 350, 70))]
    g = who(c, "nan", 672, 590, 350, (17, 8, "grip"), "down", "smile", look=-.7)
    x, y = g["hands"][0]
    wcan(c, x - 34, y + 24, 40, TEAL, d=-1, water=3.5)
    [flower(c, q, 592, 60, col) for q, col in ((464, RED), (494, YELLOW), (524, PINK))]


# commissioner = Ủy viên, thành viên của một ủy ban
@s("Part 7/2026/assets/vocabulary-commissioner.webp")
def _(c):
    outdoor(c, 430, sun_=(700, 70), clouds=((90, 60, .8),))
    hall(c, 180, 440, 280, sign="CITY HALL")
    [bush_tree(c, x, 460, 130) for x in (740, 660)]
    behind(c, "gus", 380, 400, 400, "front", (22, -2, "open", -10), "happy", look=.6, role="suit")
    f = None
    lectern(c, 380, 580, 180, 180, NAVY)
    r = easel(c, 620, 588, 220, 220)
    c.poly(rect_pts(r[0] + 8, r[1] + 8, r[2] - 8, r[3] - 8), "#cdeed6", **F)
    [bush_tree(c, x, r[3] - 20, h) for x, h in ((570, 70), (670, 90))]
    bench = c.rrect(596, r[3] - 40, 640, r[3] - 32, WOOD, r=2, **F)
    [behind(c, n, x, 620, 210, "front", "up" if i else "front", "smile", look=.4) for i, (n, x) in enumerate((("di", 90), ("bo", 190)))]
    medal(c, 362, 300, 14)


# persist = kiên trì; tồn tại, dai dẳng
@s("Part 7/2026/assets/vocabulary-persist.webp")
def _(c):
    full(c, "#aebfd9")
    [cloud(c, x, y, k, "#7d8cab") for x, y, k in ((120, 60, 1.2), (330, 40, 1.1))]
    mountain(c, 560, 605, 700, 470, "#8fa3c9")
    flag(c, 560, 140, 90, RED)
    c.poly([(210, 605), (560, 135), (590, 170), (330, 605)], "#b9c7e2", **F)
    rain(c, 20, 780, 90, 560, 40, "#dfe8f6")
    f = who(c, "jo", 372, 452, 250, (11, 10, "fist"), (17, -7, "fist"), "pain", look=.8, legs="walk", lean=16, top=RED)
    [c.stroke([(720 - i * 34, 236 + i * 56), (640 - i * 34, 226 + i * 56), (570 - i * 40, 248 + i * 56), (500 - i * 34, 232 + i * 56)], WHITE, w=8, smooth=True) for i in range(3)]
    [c.oval(300 - i * 28, 500 + i * 38, 10, 6, "#6d7ea6", **F) for i in range(3)]


# step down = từ chức, rút lui khỏi vị trí
@s("Part 7/2026/assets/vocabulary-step-down.webp")
def _(c):
    room(c, "#e9eef8", "#b9c6de")
    stairs(c, 330, 560, 430, 230, 4, BLUE)
    c.rrect(630, 130, 740, 330, "#8d5a3c", r=22, **F)
    c.rrect(616, 290, 754, 330, "#a86d48", r=10, **F)
    c.rrect(630, 60, 740, 106, GOLD, r=6, **F)
    c.text((685, 84), "CEO", 36, color=NAVY)
    f = who(c, "gus", 380, 505, 330, "wave", (8, 14, "grip"), "smile", look=-.7, role="suit", legs="walk")
    x, y = f["hands"][1]
    case_(c, x, y + 60, 74)
    curve(c, (606, 200), (500, 400), 70, RED, 12, 36)
    [who(c, n, x, 588, 320, "clap", "clap", "happy", look=.8) for n, x in (("ivy", 90), ("jo", 190))]


# usable = có thể sử dụng, có thể dùng được
@s("Part 7/2026/assets/vocabulary-usable.webp")
def _(c):
    room(c, "#eef4f8")
    f = behind(c, "cy", 590, 400, 390, "thumb", "hip", "happy", look=-.5)
    c.glow(430, 300, 110, "#ffe08a", .8)
    desk(c, 300, 400, 790, WOOD, 585)
    desklamp(c, 400, 400, 150, GREEN)
    mug(c, 510, 400, 62, BLUE)
    clock_(c, 720, 350, 44, 10, 10)
    [okc(c, x, y, 25) for x, y in ((430, 200), (514, 290), (720, 270))]
    trash(c, 150, 585, 210)
    c.poly([(96, 374), (150, 340), (160, 396), (106, 402)], "#c9d2e4", **F)
    c.poly([(150, 380), (196, 350), (210, 398), (160, 404)], RED, **F)
    noc(c, 150, 270, 36)


# It is always a treat to see = Thật tuyệt vời khi thấy
@s("Part 7/2026/assets/vocabulary-it-is-always-a-treat-to-see.webp")
def _(c):
    stage(c, spot=400)
    strum(c, "girl", 290, 540, 260, "happy", look=.3)
    f = who(c, "boy", 500, 540, 270, "wave", (6, -4, "grip"), "laugh", look=-.3)
    x, y = f["hands"][1]
    mic(c, x - 2, y - 16, 46, -20)
    [note(c, a, b, k, col) for a, b, k, col in ((220, 210, 34, YELLOW), (400, 170, 40, PINK), (590, 220, 34, TEAL))]
    [behind(c, n, x, 610, 220, "clap", "clap", "love", look=(400 - x) / 300) for n, x in (("nan", 110), ("max", 690))]
    crowd(c, 612, 6, 84, 5, 200, 600)
    [heart(c, x, y, 18) for x, y in ((110, 330), (690, 330))]


# submission = sự nộp, bài/hồ sơ được nộp
@s("Part 7/2026/assets/vocabulary-submission.webp")
def _(c):
    room(c, "#eef4f8")
    c.rrect(450, 340, 710, 580, BLUE, r=10, **F)
    c.rrect(436, 316, 724, 354, tint(BLUE, .15), r=8, **F)
    c.rrect(486, 328, 674, 341, DARK, r=4, **F)
    c.text((580, 466), "APPLICATIONS", 32, color=WHITE)
    c.rrect(524, 176, 636, 334, WHITE, r=5, **F)
    c.stroke(rr(524, 176, 636, 334, 5), LINE, w=3, closed=True)
    bust(c, "eva", 554, 214, 20, "smile", "#dcebfa")
    [seg(c, 584 if i < 2 else 542, 204 + i * 22, 616 - (i % 2) * 14, 204 + i * 22, GREY, 7) for i in range(5)]
    f = who(c, "eva", 366, 585, 420, "hip", (27, -8, "grip"), "happy", look=.9)
    cal(c, 120, 130, 150, 140, {4: "o"}, title="FRIDAY", cols=5, rows=4)
    leader(c, [(690, 190), (690, 290)], GREEN, w=12, head=34)


# medium = phương tiện (truyền tải, chất liệu nghệ thuật)
@s("Part 7/2026/assets/vocabulary-medium.webp")
def _(c):
    full(c, "#e4f1fb")
    tv(c, 400, 370, 380, scr="#26305c")
    bust(c, "ivy", 400, 250, 88, "happy", "#3c4a86")
    [c.stroke(ellipse_pts(400, 236, 236 + k * 46, 190 + k * 40, 24, a0, a0 + 56), ORANGE, w=10) for k in range(3) for a0 in (-28, 152)]
    [behind(c, n, x, 608 + (i % 2) * 14, 190, "front", "front", "happy", look=(400 - x) / 400) for i, (n, x) in enumerate((("jo", 60), ("di", 160), ("max", 260), ("cy", 360), ("gus", 460), ("eva", 560), ("bo", 660), ("nan", 750)))]


# follow-up = việc theo dõi, hành động tiếp theo
@s("Part 7/2026/assets/vocabulary-follow-up.webp")
def _(c):
    blob(c)
    [(c.oval(x, 230, 160, 150, col, **F)) for x, col in ((200, "#dcebfa"), (600, "#d6f1df"))]
    [behind(c, n, x, 270, 190, "front", "front" if x > 200 else "point", "smile", look=d) for n, x, d in (("ivy", 140, .8), ("gus", 260, -.8))]
    desk(c, 90, 270, 310, WOOD, 340)
    c.text((180, 440), "MON", 44, color=NAVY)
    tick(c, 272, 440, 34)
    env(c, 600, 220, 170, -6, open_=False)
    c.text((600, 440), "TUE", 44, color=NAVY)
    leader(c, [(376, 230), (424, 230)], ORANGE, w=15, head=42)
    phone(c, 690, 300, 90, 12)
    speed(c, 480, 260, 3, 40, 22)


# delivery rates = giá cước giao hàng
@s("Part 7/2026/assets/vocabulary-deliveryrates.webp")
def _(c):
    room(c, "#fdf0dc")
    [(box(c, x, 420, w, h), tag(c, x, 420 - h - 50, t, col, z)) for x, w, h, t, col, z in ((330, 70, 56, "$5", GREEN, 34), (480, 120, 100, "$12", ORANGE, 42), (670, 180, 170, "$25", RED, 52))]
    c.rrect(250, 420, 790, 446, WOOD, r=6, **F)
    [seg(c, x, 446, x, 585, tint(WOOD, .15), 14) for x in (280, 760)]
    [c.text((x, 484), t, 30, color=NAVY) for x, t in ((330, "1 kg"), (480, "5 kg"), (670, "20 kg"))]
    van(c, 540, 588, 116, BLUE)
    who(c, "bo", 130, 585, 420, "hip", "point", "happy", look=.8, role="worker", hat_="cap")


# confusingly worded = diễn đạt một cách khó hiểu
@s("Part 7/2026/assets/vocabulary-confusing.webp")
def _(c):
    blob(c)
    f = who(c, "leo", 170, 585, 420, "head", "shrug", "confused", look=.8)
    c.rrect(330, 40, 700, 560, WHITE, r=8, **F)
    c.stroke(rr(330, 40, 700, 560, 8), LINE, w=3, closed=True)
    c.text((515, 86), "SURVEY", 44, color=NAVY)
    r = random.Random(4)
    for i in range(3):
        y = 150 + i * 136
        pts = [(370 + k * 24, y + r.randrange(-34, 40)) for k in range(12)]
        c.stroke(pts, (RED, BLUE, PURPLE)[i], w=6, smooth=True)
        c.stroke([(380 + k * 40, y + 20 + r.randrange(-30, 30)) for k in range(7)], "#8b93ad", w=5, smooth=True)
        [c.oval(390 + k * 90, y + 72, 11, 11, "#e9eef8", **F) for k in range(4)]
        [c.stroke(ellipse_pts(390 + k * 90, y + 72, 11, 11, 20), STEEL, w=3, closed=True) for k in range(4)]
    qm(c, 740, 140, 100, ORANGE, 12)
    qm(c, 250, 110, 80, RED, -12)


# align with = phù hợp với
@s("Part 7/2026/assets/vocabulary-alignswith.webp")
def _(c):
    blob(c)
    target(c, 690, 230, 90, False)
    c.poly([(60, 180), (470, 180), (470, 140), (570, 230), (470, 320), (470, 280), (60, 280)], NAVY, **F)
    c.text((260, 232), "COMPANY", 50, color=WHITE)
    c.poly([(200, 360), (480, 360), (480, 334), (556, 392), (480, 450), (480, 424), (200, 424)], GREEN, **F)
    c.text((340, 394), "PROJECT", 38, color=WHITE)
    [seg(c, x, 296, x, 344, ORANGE, 8) for x in (240, 300, 360, 420)]
    who(c, "kim", 110, 590, 200, "hip", "cheer", "happy", look=.8)
    okc(c, 620, 400, 36)


# proposition = đề xuất, đề nghị / mệnh đề
@s("Part 7/2026/assets/vocabulary-proposition.webp")
def _(c):
    room(c, "#eef0fb")
    f = who(c, "ivy", 180, 585, 420, "hip", "point", "happy", look=.8, role="lady")
    c.rrect(330, 60, 600, 380, WHITE, r=8, **F)
    c.stroke(rr(330, 60, 600, 380, 8), LINE, w=4, closed=True)
    tower(c, 420, 340, 60, 100, "#b9c6de", 2, 3)
    leader(c, [(456, 290), (486, 290)], ORANGE, w=8, head=22)
    tower(c, 536, 340, 80, 220, BLUE, 3, 6)
    tag(c, 404, 112, "$$$", RED, 36)
    behind(c, "gus", 690, 440, 380, "chin", "front", "think", look=-.8, role="suit")
    desk(c, 600, 440, 795, WOOD)
    qm(c, 700, 90, 80, ORANGE)


# at the forefront of = hàng đầu, dẫn đầu, ở vị trí ưu tiên số một
@s("Part 7/2026/assets/vocabulary-forefront.webp")
def _(c):
    full(c, "#2b3263")
    [c.oval(30 + i * 131 % 760, 20 + i * 71 % 560, 3, 3, "#fff4cf", **F) for i in range(30)]
    [rocket(c, x, y, h, 60, True) for x, y, h in ((150, 520, 110), (230, 380, 120), (330, 500, 110))]
    rocket(c, 580, 220, 270, 60, True)
    star(c, 730, 76, 50)
    [c.stroke([(400 - i * 30, 330 + i * 34), (330 - i * 30, 372 + i * 34)], "#8fa3dd", w=6) for i in range(2)]


# well-being = sức khỏe và hạnh phúc, sự an lành
@s("Part 7/2026/assets/vocabulary-wellbeing.webp")
def _(c):
    full(c, "#e4f5ea", "#bfe3c4", 470)
    c.glow(400, 300, 230, "#fff2b8", .9)
    c.rrect(230, 556, 570, 582, PURPLE, r=12, **F)
    f = lotus(c, "di", 400, 566, 450, "pray", "pray", "sleep", look=0, top=TEAL)
    [plant(c, x, 560, 160) for x in (90, 710)]
    for (x, y), g in (((150, 130), lambda x, y: apple(c, x, y, 34)), ((650, 130), lambda x, y: heart(c, x, y, 38)), ((120, 300), lambda x, y: (moon(c, x - 6, y, 26, "#f3c95a"), zzz(c, x + 6, y - 2, 18))), ((680, 300), lambda x, y: dumbbell(c, x, y, 76, -30)), ((400, 70), lambda x, y: emoji(c, x, y, 34, "happy"))):
        c.oval(x, y, 56, 56, WHITE, **F)
        c.stroke(ellipse_pts(x, y, 56, 56, 40), GREEN, w=5, closed=True)
        g(x, y)


# custom-tailored = được may đo riêng, thiết kế riêng theo yêu cầu cá nhân
@s("Part 7/2026/assets/vocabulary-customtailored.webp")
def _(c):
    room(c, "#f6efe6")
    board(c, 600, 60, 770, 500, "#dfeaf7", WOOD)
    shelf(c, 30, 60, 200, 260, 2)
    f = who(c, "hal", 420, 585, 430, "shrug", "shrug", "happy", look=.2, role="suit", jacket="#59607e")
    u = f["u"]
    (a, b), (x, y) = f["hands"]
    c.stroke([(420, f["sy"] - 1 * u), (420, f["hy"] + 6 * u)], YELLOW, w=9)
    [seg(c, 415, f["sy"] + i * 12, 425, f["sy"] + i * 12, NAVY, 2.4) for i in range(1, 13)]
    c.stroke([(420 - 11 * u, f["sy"] + 12 * u), (420, f["sy"] + 15 * u), (420 + 11 * u, f["sy"] + 12 * u)], YELLOW, w=9, smooth=True)
    g = who(c, "nan", 210, 588, 390, "down", (24, 0, "grip"), "smile", look=.9)
    x, y = g["hands"][1]
    c.stroke([(x, y), (x + 20, y + 60), (x - 6, y + 120)], YELLOW, w=9, smooth=True)
    c.text((685, 110), "L 74 cm", 30, color=NAVY)
    c.text((685, 160), "W 81 cm", 30, color=NAVY)
    shirt(c, 685, 300, 130, "#59607e")


# cross-trained = đã được đào tạo chéo, đa kỹ năng
@s("Part 7/2026/assets/vocabulary-crosstrained.webp")
def _(c):
    blob(c)
    bust(c, "jo", 400, 290, 100, "happy", "#dcebfa")
    c.stroke(ellipse_pts(400, 290, 100, 100, 50), NAVY, w=9, closed=True)
    for (x, y), h_, ic, col in (((140, 130), "chef", lambda x, y: pizza(c, x, y, 26), ORANGE), ((660, 130), "headset", lambda x, y: deskphone(c, x, y + 20, 50), BLUE), ((140, 450), "hard", lambda x, y: hammer(c, x, y, 60, -40), YELLOW), ((660, 450), "cap", lambda x, y: box(c, x, y + 20, 48, 40), GREEN)):
        d = 1 if x < 400 else -1
        e = 1 if y < 290 else -1
        leader(c, [(400 - d * 104, 290 - e * 40), (x + d * 92, y + e * 34)], NAVY, w=9, head=28)
        bust(c, "jo", x, y, 74, "smile", tint(col, .5), hat_=h_)
        c.stroke(ellipse_pts(x, y, 74, 74, 40), col, w=8, closed=True)
        c.oval(x - d * 60, y + 56, 40, 40, WHITE, **F)
        ic(x - d * 60, y + 56)


# specifically = một cách cụ thể
@s("Part 7/2026/assets/vocabulary-specifically.webp")
def _(c):
    blob(c)
    laptop(c, 190, 440, 250)
    cog(c, 190, 340, 40, BLUE)
    c.oval(190, 340, 13, 13, "#eaf2fd", **F)
    for y, f_, ok in ((110, lambda y: tower(c, 640, y + 74, 80, 140, "#c3cade", 3, 5), 0), (300, lambda y: shop(c, 640, y + 80, 160, 150, "#fbe3bd", None, RED), 1), (490, lambda y: factory(c, 640, y + 70, 150, "#c3cade", None), 0)):
        c.rrect(530, y - 90, 760, y + 90, WHITE if ok else "#f3f5fa", r=16, **F)
        f_(y)
        if ok:
            c.stroke(rr(530, y - 90, 760, y + 90, 16), GREEN, w=9, closed=True)
            okc(c, 760, y - 86, 28)
    leader(c, [(330, 320), (510, 300)], GREEN, w=17, head=48)


# embrace = ôm / đón nhận, chấp nhận (thay đổi, ý tưởng)
@s("Part 7/2026/assets/vocabulary-embrace.webp")
def _(c):
    full(c, "#fdeef3")
    ground(c, 420, 576, 260, "#e9c9d6")
    robot(c, 480, 572, 430, TEAL, arm=0)
    f = who(c, "eva", 318, 572, 380, (20, 12, "open"), (34, 12, "open", 10), "love", look=.8, lean=9, top=ORANGE)
    c.tube([(404, 372), (330, 402), (262, 380)], 17, 15, tint(TEAL, .2), **F)
    c.oval(256, 378, 20, 20, tint(TEAL, .1), **F)
    [heart(c, x, y, k) for x, y, k in ((350, 80, 34), (270, 130, 20), (640, 110, 24), (600, 190, 16))]
    tag(c, 620, 330, "NEW", RED, 36, -6)
    who(c, "leo", 710, 578, 320, "clap", "clap", "happy", look=-.8)
    who(c, "jo", 100, 578, 330, "clap", "clap", "happy", look=.8)


# run from ... until ... = diễn ra từ ngày đến ngày
@s("Part 7/2026/assets/vocabulary-runsfromuntil.webp")
def _(c):
    blob(c)
    [(c.rrect(x - 100, 60, x + 100, 270, WHITE, r=14, **F), c.stroke(rr(x - 100, 60, x + 100, 270, 14), LINE, w=4, closed=True), c.rrect(x - 100, 60, x + 100, 116, col, r=12, **F), c.text((x, 90), t, 34, color=WHITE), c.text((x, 196), d, 110, color=NAVY)) for x, t, d, col in ((150, "MAY", "1", GREEN), (650, "JUNE", "30", RED))]
    leader(c, [(270, 170), (534, 170)], ORANGE, w=17, head=50)
    c.rrect(100, 330, 700, 360, "#e6ebf5", r=14, **F)
    c.rrect(100, 330, 700, 360, ORANGE, r=14, **F)
    [c.oval(x, 345, 22, 22, col, **F) for x, col in ((100, GREEN), (700, RED))]
    [frame(c, x, 450, 110, 90, GOLD, a) for x, a in ((250, "hills"), (400, "hills"), (550, "hills"))]
    [who(c, n, x, 594, 130, "chin", "down", "happy", look=.3) for n, x in (("di", 325), ("gus", 475))]


# promising sign = dấu hiệu đầy hứa hẹn
@s("Part 7/2026/assets/vocabulary-promising.webp")
def _(c):
    full(c, "#ffe9c2", "#a9d9a0", 470)
    sun(c, 400, 400, 90, "#ffb54d")
    c.poly(rect_pts(-5, 470, 805, 605), "#a9d9a0", **F)
    tower(c, 620, 530, 200, 340, "#fbe3bd", 4, 6, roof=RED)
    c.rrect(550, 200, 690, 240, RED, r=5, **F)
    c.text((620, 221), "HOTEL", 30, color=WHITE)
    f = who(c, "gus", 130, 588, 400, "hip", "point", "happy", look=.8, role="suit")
    board(c, 240, 70, 480, 270)
    chart(c, 262, 90, 450, 246, (.15, .25, .22, .5, .85), GREEN, arrow=True, w=9)
    c.shape(ellipse_pts(350, 586, 60, 20, 16), "#8d5a35", **F)
    seg(c, 350, 576, 350, 500, "#3f9a5a", 8)
    leaf(c, 350, 510, 56, -40)
    leaf(c, 350, 516, 56, -140)
    sparkles(c, [(410, 480), (296, 470)], YELLOW, 16)


# futurist = nhà tương lai học, người dự báo tương lai
@s("Part 7/2026/assets/vocabulary-futurist.webp")
def _(c):
    full(c, "#1f2550")
    [c.oval(30 + i * 131 % 760, 20 + i * 71 % 260, 3, 3, "#cfd8ff", **F) for i in range(24)]
    c.shape(ellipse_pts(500, 240, 270, 200, 40), "#34407f", **F)
    [c.poly([(x - w, 420), (x - w * .7, 420 - h), (x, 420 - h - 40), (x + w * .7, 420 - h), (x + w, 420)], col, **F) for x, w, h, col in ((340, 24, 130, "#5fd0e0"), (430, 34, 210, "#7d8cf0"), (530, 30, 170, "#b98bf0"), (620, 26, 120, "#5fd0e0"))]
    [c.rrect(x - 34, y - 9, x + 34, y + 9, col, r=9, **F) for x, y, col in ((390, 120, ORANGE), (610, 160, YELLOW), (680, 250, RED))]
    [c.oval(x, y - 12, 15, 9, "#cfeefb", **F) for x, y in ((390, 120), (610, 160), (680, 250))]
    c.text((500, 90), "2050", 56, color=WHITE)
    c.poly(rect_pts(-5, 420, 805, 605), "#2b3263", **F)
    f = who(c, "nan", 170, 580, 420, "hip", (22, -6, "open", -20), "happy", look=.9, jacket=TEAL)
    robot(c, 690, 580, 170, "#8fa3dd", arm=1)
    crowd(c, 612, 5, 80, 5, 290, 600)


# insertion into the community = sự hòa nhập/hội nhập vào cộng đồng
@s("Part 7/2026/assets/vocabulary-insertion.webp")
def _(c):
    blob(c)
    S = 150
    cols = (BLUE, GREEN, ORANGE, PURPLE, YELLOW)
    ns = ("max", "nan", "jo", "ivy", "gus")
    P = [(0, 0), (1, 0), (2, 0), (0, 1), (2, 1)]
    for (i, j), col in zip(P, cols):
        puzzle(c, 250 + i * S, 150 + j * S, S, tint(col, .25), (0, 0, 1 if (i, j) == (1, 0) else 0, 0))
    for (i, j), n in zip(P, ns):
        bust(c, n, 250 + i * S, 150 + j * S, 50, "happy", WHITE)
    c.stroke(rect_pts(400 - S / 2, 300 - S / 2 + 2, 400 + S / 2, 300 + S / 2), "#aab8d6", w=5, closed=True, smooth=False)
    puzzle(c, 400, 490, S * .96, RED, (0, 0, 0, 0))
    bust(c, "fay", 400, 494, 50, "happy", WHITE)
    leader(c, [(400, 410), (400, 340)], ORANGE, w=11, head=32)
    [heart(c, x, y, 20) for x, y in ((130, 480), (670, 480))]
    [who(c, n, x, 594, 150, "wave", "cheer", "happy", look=(400 - x) / 300) for n, x in (("di", 200), ("bo", 600))]


# cement = củng cố, gắn kết
@s("Part 7/2026/assets/vocabulary-cement.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((110, 60, .8), (690, 60, .8)))
    [(c.rrect(x - 90, 350, x + 90, 560, col, r=4, **F), c.text((x, 456), t, 80, color=WHITE)) for x, col, t in ((290, BLUE, "A"), (510, ORANGE, "B"))]
    c.rrect(380, 350, 420, 560, "#c3c6cf", r=2, **F)
    [c.oval(x, y, r, r, "#a9adb9", **F) for x, y, r in ((392, 380, 5), (408, 420, 6), (394, 470, 5), (408, 520, 6))]
    c.shape([(366, 354), (376, 330), (424, 330), (436, 354)], "#c3c6cf", **F)
    f = who(c, "max", 170, 588, 410, "hip", (29, 0, "grip"), "happy", look=.8, role="worker")
    x, y = f["hands"][1]
    g = who(c, "jo", 640, 588, 410, "hip", "wave", "happy", look=-.8, role="worker")
    c.poly([(x + 6, y - 4), (x + 84, y + 26), (x + 60, y + 54)], STEEL, **F)
    seg(c, x - 10, y - 8, x + 16, y + 6, BROWN, 13)
    c.oval(400, 160, 118, 96, WHITE, **F)
    c.stroke(ellipse_pts(400, 160, 118, 96, 50), GREEN, w=8, closed=True)
    shake(c, 400, 166, 30, BLUE, ORANGE)


# dean = trưởng khoa
@s("Part 7/2026/assets/vocabulary-dean.webp")
def _(c):
    full(c, "#e4ebf8", "#b9c6de", 480)
    hall(c, 510, 440, 520, sign="UNIVERSITY")
    f = behind(c, "nan", 190, 420, 410, "hip", (20, -10, "open"), "happy", look=.7, coat="#3a2f63", top=WHITE, hat_="grad")
    u = f["u"]
    [c.poly([(190 + k * 7 * u, f["sy"] - 1 * u), (190 + k * 2 * u, f["sy"] + 1 * u), (190, 420), (190 + k * 9 * u, 420)], GOLD, **F) for k in (-1, 1)]
    lectern(c, 190, 580, 200, 170, WOOD)
    [behind(c, n, x, 612, 210, l, r, "happy", look=-.7, role="grad") for n, x, l, r in (("jo", 370, "cheer", "front"), ("di", 480, "front", "front"), ("cy", 590, "front", "front"), ("leo", 700, "front", "cheer"))]


# trade-in = đổi cũ lấy mới (có trừ tiền)
@s("Part 7/2026/assets/vocabulary-tradein.webp")
def _(c):
    room(c, "#eef4f8")
    f = who(c, "leo", 130, 585, 410, "hip", (20, -2, "grip"), "smile", look=.8)
    x, y = f["hands"][1]
    phone(c, x + 16, y - 30, 110, 10, "#8b93ad", "#6d7490")
    c.stroke([(x + 0, y - 60), (x + 20, y - 40), (x + 8, y - 22), (x + 30, y - 6)], WHITE, w=4, smooth=False)
    g = who(c, "ivy", 670, 585, 400, (20, -2, "grip"), "hip", "happy", look=-.8, lanyard=BLUE)
    X, Y = g["hands"][0]
    phone(c, X - 16, Y - 34, 130, -8, "#7fd0f0")
    star(c, X - 16, Y - 34, 16, WHITE)
    desk(c, 270, 430, 530, WHITE, 585)
    curve(c, (290, 170), (510, 170), -70, GREEN, 12, 34)
    curve(c, (510, 330), (290, 330), -50, ORANGE, 12, 34)
    tag(c, 400, 250, "-$200", RED, 44)


# rapport = mối quan hệ thân thiện, sự hiểu nhau và đồng cảm
@s("Part 7/2026/assets/vocabulary-rapport.webp")
def _(c):
    room(c, "#e6f1ee")
    c.rrect(230, 40, 570, 230, "#3f8f74", r=8, **F)
    c.stroke(rr(230, 40, 570, 230, 8), WOOD, w=10, closed=True)
    c.text((400, 88), "HELLO!", 56, color=WHITE)
    emoji(c, 290, 180, 26)
    heart(c, 510, 180, 26)
    f = who(c, "nan", 400, 550, 390, (17, 8, "open"), (17, 8, "open"), "laugh", look=0)
    kids = [("boy", 160, 290, "wave", (13, -8, "open"), .8), ("girl", 280, 270, "down", "down", .6), ("kid", 530, 280, "down", "down", -.6), ("girl", 640, 290, (13, -8, "open"), "wave", -.8)]
    [who(c, n, x, 590, h, l, r, "laugh", look=k, **({"top": TEAL} if i == 3 else {})) for i, (n, x, h, l, r, k) in enumerate(kids)]
    [heart(c, x, y, s_) for x, y, s_ in ((160, 230, 22), (640, 230, 22), (90, 160, 15), (720, 160, 15))]


# flaw = khuyết điểm, lỗi
@s("Part 7/2026/assets/vocabulary-flaw.webp")
def _(c):
    room(c, "#eef0fb", "#d9b48c")
    desk(c, 40, 440, 600, WOOD, 590)
    c.poly([(70, 440), (76, 250), (560, 240), (575, 440)], BLUE, **F)
    c.rrect(60, 236, 574, 262, tint(BLUE, .15), r=12, **F)
    [c.oval(110 + i * 58, 276 + j * 46, 8, 8, "#a9c6f2", **F) for i in range(8) for j in range(4)]
    c.shape(ellipse_pts(330, 350, 32, 24, 12), "#26305c", **F)
    [c.stroke([(330 + dx, 350 + dy), (330 + dx * 1.6, 350 + dy * 1.6)], "#dfe9f8", w=4) for dx, dy in ((-34, -8), (32, -14), (-20, 24), (22, 24), (4, -28))]
    c.stroke(ellipse_pts(330, 350, 92, 92, 60), NAVY, w=16, closed=True)
    c.tube([(264, 416), (190, 496)], 22, 26, NAVY, **F)
    marks(c, 330, 350, -90, 108, 136, 5, 26, RED, 8)
    f = who(c, "ivy", 690, 588, 420, (25, 12, "point"), "hip", "angry", look=-.9)
    noc(c, 520, 170, 40)


# aesthetic appeal = vẻ đẹp thẩm mỹ; sức hấp dẫn về mặt thị giác
@s("Part 7/2026/assets/vocabulary-aesthetic.webp")
def _(c):
    outdoor(c, 440, sun_=(80, 70), clouds=((690, 60, .8),))
    c.rrect(190, 270, 610, 440, WHITE, r=5, **F)
    c.shape([(400, 60), (420, 100), (500, 150), (500, 230), (300, 230), (300, 150), (380, 100)], "#8fd0f5", **F)
    c.rrect(290, 220, 510, 280, "#f3ead2", r=5, **F)
    seg(c, 400, 40, 400, 70, GOLD, 6)
    [(c.shape([(x, 150), (x + 12, 176), (x + 44, 200), (x + 44, 250), (x - 44, 250), (x - 44, 200), (x - 12, 176)], "#8fd0f5", **F), c.rrect(x - 50, 246, x + 50, 276, "#f3ead2", r=4, **F)) for x in (230, 570)]
    [c.shape([(x - 22, 440), (x - 22, 340), (x, 306), (x + 22, 340), (x + 22, 440)], "#7fa8d8", **F) for x in (240, 320, 400, 480, 560)]
    [c.rrect(x - 7, 100, x + 7, 440, "#f3ead2", r=4, **F) for x in (150, 650)]
    [c.shape([(x, 60), (x + 16, 100), (x - 16, 100)], "#8fd0f5", **F) for x in (150, 650)]
    c.poly([(360, 440), (440, 440), (520, 605), (280, 605)], "#7fc4ee", **F)
    [flower(c, x, y, 50, col) for x, y, col in ((250, 520, RED), (550, 520, RED), (230, 580, YELLOW), (570, 580, YELLOW))]
    sparkles(c, [(320, 60), (500, 70), (100, 180), (700, 170)], GOLD, 24)
    f = who(c, "di", 130, 594, 300, "cheek", "cheek", "love", look=.8)
    g = who(c, "hal", 680, 594, 310, (5, -11, "grip"), (6, -11, "grip"), "happy", look=-.8)
    (a, b), (x, y) = g["hands"]
    camera(c, (a + x) / 2 - 8, (b + y) / 2, 60, flash=False)


# gauge = ước lượng, thăm dò
@s("Part 7/2026/assets/vocabulary-gauge.webp")
def _(c):
    room(c, "#eef4fb", "#d9c3a5", 500)
    gauge(c, 500, 250, 170, .72, (RED, YELLOW, GREEN))
    emoji(c, 320, 296, 30, "sad", "#f2a08c")
    emoji(c, 680, 296, 30, "smile", YELLOW)
    heart(c, 500, 316, 30)
    f = who(c, "ivy", 130, 592, 420, (3, 9, "grip"), (15, -3, "point"), "think", look=.8, role="lady")
    x, y = f["hands"][0]
    clipb(c, x + 20, y - 4, 74, 96, -4, 4, "vvxv")
    for i, (n, fc) in enumerate((("jo", "happy"), ("di", "happy"), ("gus", "neutral"), ("eva", "happy"))):
        x = 320 + i * 122
        bust(c, n, x, 440, 48, fc, "#d6f0dd" if fc == "happy" else "#e3e6ee")
        (okc(c, x + 36, 476, 17) if fc == "happy" else noc(c, x + 36, 476, 17))
    c.rrect(290, 520, 720, 566, WHITE, r=10, **F)
    [c.text((330 + i * 86, 544), str(i + 1), 32, color=WHITE if i == 3 else NAVY) if i != 3 else (c.oval(330 + i * 86, 542, 22, 22, GREEN, **F), c.text((330 + i * 86, 544), "4", 32, color=WHITE)) for i in range(5)]


# touchscreen = màn hình cảm ứng
@s("Part 7/2026/assets/vocabulary-touchscreen.webp")
def _(c):
    full(c, "#e9eef8")
    c.rrect(70, 60, 620, 500, DARK, r=30, **F)
    c.rrect(100, 90, 590, 470, "#dcebfb", r=10, **F)
    ic = ((BLUE, "env"), (GREEN, "phone"), (ORANGE, "music"), (RED, "heart"), (PURPLE, "cam"), (TEAL, "globe"), (YELLOW, "sun"), (PINK, "star"))
    for i, (col, k) in enumerate(ic):
        x, y = 160 + (i % 4) * 122, 180 + (i // 4) * 180
        c.rrect(x - 46, y - 46, x + 46, y + 46, col, r=18, **F)
        {"env": lambda: env(c, x, y, 58, 0, WHITE), "phone": lambda: phone(c, x, y, 62), "music": lambda: note(c, x, y, 34, WHITE), "heart": lambda: heart(c, x, y + 2, 26, WHITE), "cam": lambda: camera(c, x, y, 56), "globe": lambda: globe(c, x, y, 28), "sun": lambda: sun(c, x, y, 18, WHITE), "star": lambda: star(c, x, y, 28, WHITE)}[k]()
    X, Y = 404, 360
    [c.stroke(ellipse_pts(X, Y, r, r, 50), RED, w=7, closed=True) for r in (62, 86)]
    c.tube([(X + 6, Y + 8), (X + 74, Y + 92)], 24, 30, SKIN[0], **F)
    c.oval(X + 4, Y + 6, 13, 10, "#ffe6dc", angle=40, **F)
    c.shape([(X + 50, Y + 100), (X + 110, Y + 60), (X + 210, Y + 110), (X + 250, Y + 200), (X + 190, Y + 270), (X + 90, Y + 200)], SKIN[0], **F)
    [c.tube([(X + 118 + i * 34, Y + 84 + i * 16), (X + 96 + i * 34, Y + 134 + i * 16)], 20, 18, "#eeb796", **F) for i in range(3)]
    c.tube([(X + 420, Y + 330), (X + 216, Y + 190)], 80, 62, NAVY, **F)


# passed down from my grandfather = được ông nội truyền lại
@s("Part 7/2026/assets/vocabulary-passeddown.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e", 480)
    [(c.rrect(x - 58, 54, x + 58, 190, GOLD, r=6, **F), bust(c, n, x, 122, 44, "smile", "#fff6e0")) for x, n in ((300, "gus"), (500, "leo"))]
    leader(c, [(372, 122), (426, 122)], ORANGE, w=9, head=26)
    f = who(c, "gus", 210, 594, 420, "down", (17, 6, "open"), "happy", look=.8)
    g = who(c, "boy", 590, 594, 310, (18, -9, "open"), "down", "laugh", look=-.8)
    (x, y), (a, b) = f["hands"][1], g["hands"][0]
    X, Y = (x + a) / 2, min(y, b) - 6
    c.stroke([(X, Y - 12), (X - 30, Y - 40), (x + 14, y - 6)], GOLD, w=6, smooth=True)
    c.oval(X, Y + 30, 46, 46, GOLD, **F)
    clock_(c, X, Y + 30, 38, 10, 10, GOLD)
    c.rrect(X - 9, Y - 26, X + 9, Y - 12, GOLD, r=3, **F)
    marks(c, X, Y + 30, -90, 64, 84, 5, 34, YELLOW, 6)
    [heart(c, x_, y_, r) for x_, y_, r in ((660, 220, 18), (110, 180, 18))]


# shed light on = hé lộ, làm sáng tỏ, làm rõ
@s("Part 7/2026/assets/vocabulary-shedlight.webp")
def _(c):
    full(c, "#1f2648", "#2b3263", 500)
    c.oval(590, 300, 180, 190, "#fff3b8", **F)
    c.poly([(262, 286), (540, 118), (540, 482), (262, 320)], "#fff3b8", **F)
    c.oval(590, 300, 166, 176, "#fffbe0", **F)
    [qm(c, x, y, z, "#4b5282") for x, y, z in ((300, 80, 80), (430, 60, 60), (90, 90, 70), (330, 540, 70), (740, 540, 60), (760, 70, 70), (450, 560, 50))]
    key(c, 520, 280, 130, 0)
    c.text((590, 400), "!", 120, color=RED)
    f = who(c, "ivy", 130, 594, 420, "down", (14, 1, "grip"), "surprised", look=.8, role="lady")
    x, y = f["hands"][1]
    c.poly([(x - 34, y - 13), (x + 30, y - 13), (x + 30, y + 13), (x - 34, y + 13)], STEEL, **F)
    c.poly([(x + 28, y - 13), (x + 62, y - 26), (x + 62, y + 26), (x + 28, y + 13)], YELLOW, **F)


# prose by = văn xuôi của...
@s("Part 7/2026/assets/vocabulary-prose.webp")
def _(c):
    full(c, "#eef4fb", "#d9b48a", 500)
    c.rrect(30, 60, 250, 470, "#eef0f5", r=6, **F)
    c.text((140, 100), "POEM", 40, color="#a3abc0")
    [[seg(c, 70, 150 + k * 110 + i * 24, 70 + w_, 150 + k * 110 + i * 24, "#c5cbd9", 7) for i, w_ in enumerate((90, 120, 80))] for k in range(3)]
    c.rrect(280, 30, 560, 520, WHITE, r=6, **F)
    c.stroke(rr(280, 30, 560, 520, 6), ORANGE, w=7, closed=True)
    c.text((420, 74), "STORY", 48, color=NAVY)
    c.text((420, 118), "by Eva Lee", 32, color=ORANGE)
    [[seg(c, 310 + (24 if i == 0 else 0), 158 + k * 122 + i * 22, 530 - (90 if i == 4 else 0), 158 + k * 122 + i * 22, "#7d84a0", 8) for i in range(5)] for k in range(3)]
    f = who(c, "eva", 680, 594, 420, (15, 4, "grip"), "down", "happy", look=-.8, role="lady")
    x, y = f["hands"][0]
    pen(c, x - 24, y - 6, 80, 200 - 150, BLUE)
    thought(c, 690, 70, 190, 100, (680, 160))
    castle(c, 690, 108, 70, "#c9cfe0")


# reasonably = tương đối
@s("Part 7/2026/assets/vocabulary-reasonably.webp")
def _(c):
    room(c, "#eef4fb", "#d9c3a5", 500)
    [c.poly(rect_pts(60 + i * 160, 300, 220 + i * 160, 370), col, **F) for i, col in enumerate((BLUE, GREEN, RED))]
    [c.text((140 + i * 160, 337), t, 44, color=WHITE) for i, t in enumerate(("$", "$$", "$$$"))]
    shirt(c, 300, 130, 170, BLUE)
    tag(c, 390, 80, "$20", GREEN, 34, 8)
    c.poly([(300, 296), (268, 244), (332, 244)], NAVY, **F)
    [c.text((140 + i * 320, 420), t, 34, color=NAVY) for i, t in enumerate(("cheap", "too much"))]
    okc(c, 300, 424, 32)
    f = who(c, "jo", 670, 594, 420, "thumb", (3, 11, "grip"), "happy", look=-.8)
    x, y = f["hands"][1]
    bag(c, x, y + 10, 70, 84, ORANGE, None)


# adjournment = sự tạm hoãn, kết thúc (phiên họp)
@s("Part 7/2026/assets/vocabulary-adjournment.webp")
def _(c):
    room(c, "#f3efe8", "#c9b196", 480)
    clock_(c, 400, 110, 74, 5, 0)
    f = behind(c, "ivy", 400, 440, 330, (5, 11, "grip"), "wave", "happy", look=-.4, role="suit")
    desk(c, 200, 440, 600, "#a5653f", 594, None)
    c.poly([(300, 440), (312, 414), (412, 408), (420, 440)], RED, **F)
    c.poly([(300, 440), (420, 440), (420, 430), (304, 430)], tint(RED, .16), **F)
    gavel(c, 540, 420, 80)
    door(c, 730, 480, 120, 300, "#c98a4e", True, None, WHITE, "#dff0fb")
    say(c, 160, 80, 260, 100, (300, 170), "See you!", size=46)
    [who(c, n, x, 594, 380, l, r_, "happy", look=.8, legs="walk") for n, x, l, r_ in (("gus", 77, "down", "down"), ("jo", 163, "down", "down"))]
    [who(c, n, x, 594, 360, "down", "down", "happy", look=.8, legs="walk") for n, x in (("di", 706, ),)]
    leader(c, [(590, 130), (690, 130)], ORANGE, w=14, head=40)


# commission = đặt làm, ủy nhiệm
@s("Part 7/2026/assets/vocabulary-commission.webp")
def _(c):
    outdoor(c, 470, sun_=None, clouds=((90, 50, .7),))
    c.rrect(330, 90, 800, 470, "#e3d6c0", r=4, **F)
    c.rrect(330, 70, 800, 96, "#b9a184", r=4, **F)
    c.text((640, 124), "LIBRARY", 44, color=NAVY)
    c.stroke(rr(480, 156, 780, 330, 6), "#b9a184", w=6, closed=True)
    f = who(c, "hal", 170, 594, 420, "down", (17, 0, "grip"), "happy", look=.8, role="suit")
    x, y = f["hands"][1]
    [bill(c, x + 16 + i * 6, y - 12 - i * 9, 92, -12 + i * 12) for i in (0, 1, 2)]
    regrip(c, f, 1)
    g = who(c, "bo", 590, 594, 400, (17, 1, "grip"), (16, 3, "grip"), "laugh", look=-.8, role="artist")
    a, b = g["hands"][0]
    with turn(c, a - 20, b - 54, -5):
        c.rrect(a - 86, b - 116, a + 58, b + 14, WHITE, r=4, **F)
        c.poly(rect_pts(a - 76, b - 106, a + 48, b + 4), "#bfe3fb", **F)
        sun(c, a + 18, b - 82, 12, YELLOW, False)
        c.shape([(a - 76, b - 30), (a - 40, b - 56), (a, b - 34), (a + 48, b - 60), (a + 48, b + 4), (a - 76, b + 4)], GREEN, smooth=False, **F)
        [flower(c, a - 56 + i * 30, b + 2, 34, col, 7) for i, col in enumerate((RED, YELLOW, PINK, PURPLE))]
    p, q = g["hands"][1]
    regrip(c, g, 0)
    brush(c, p + 9, q - 74, 80, 97, RED)


# act as master of = đóng vai trò làm chủ, điều khiển (buổi lễ)
@s("Part 7/2026/assets/vocabulary-act-as-master-of.webp")
def _(c):
    stage(c, floor=450, spot=400)
    c.rrect(230, 40, 570, 112, GOLD, r=10, **F)
    c.text((400, 78), "CHARITY GALA", 44, color=NAVY)
    f = who(c, "hal", 400, 500, 360, (18, -2, "open"), (4, -9, "grip"), "laugh", look=-.4, role="suit")
    x, y = f["hands"][1]
    hx, hy = f["head"]
    mic(c, x - 2, y - 16, 60, 10)
    f_ = f["u"]
    a, b = f["hands"][0]
    g = who(c, "ivy", 190, 500, 320, "wave", "down", "happy", look=.8, top=RED, bottom=RED)
    crowd(c, 606, 9, 120, 5, 30, 770, up=(1, 4, 7))
    [star(c, x_, y_, 15, YELLOW) for x_, y_ in ((250, 150), (550, 150), (610, 220))]


# check out = thanh toán, trả phòng; xem thử
@s("Part 7/2026/assets/vocabulary-check-out.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e", 480)
    c.rrect(60, 36, 340, 110, NAVY, r=10, **F)
    c.text((200, 75), "RECEPTION", 44, color=WHITE)
    clock_(c, 430, 90, 50, 11, 0)
    behind(c, "eva", 190, 420, 330, "front", "give", "happy", look=.8, role="clerk")
    desk(c, 40, 420, 400, WOOD, 594, None)
    bell(c, 90, 404, 26)
    f = who(c, "gus", 520, 594, 420, (17, 2, "grip"), "down", "happy", look=-.8)
    x, y = f["hands"][0]
    key(c, x - 8, y + 2, 84, 100)
    c.rrect(x - 40, y + 40, x + 4, y + 96, ORANGE, r=6, **F)
    c.text((x - 18, y + 70), "12", 28, color=WHITE)
    luggage(c, 640, 592, 170, RED)
    [bill(c, 300 + i * 8, 404 - i * 8, 76, -6 + i * 8) for i in range(2)]
    door(c, 730, 480, 110, 290, "#c98a4e", True, None, WHITE, "#dff0fb")
    leader(c, [(620, 240), (690, 240)], GREEN, w=14, head=40)


# great-grandfather = ông cố
@s("Part 7/2026/assets/vocabulary-great-grandfather.webp")
def _(c):
    full(c, "#f4efe2")
    bush_tree(c, 0, 0, .1)
    c.oval(400, 250, 380, 250, "#cfe8c6", **F)
    c.tube([(400, 600), (400, 80)], 26, 14, "#a5845c", **F)
    [seg(c, 400, y, 400 + d, y, "#a5845c", 9) for y, d in ((230, -150), (230, 150), (370, 150), (370, -150))]
    c.oval(400, 96, 84, 84, GOLD, **F)
    bust(c, "gus", 400, 96, 74, "happy", "#fff6e0", beard=True, hair="grey")
    [bust(c, n, x, y, r, "smile", bg) for n, x, y, r, bg in (("gus", 400, 262, 54, WHITE), ("max", 400, 396, 50, WHITE), ("boy", 400, 524, 54, "#ffe08a"))]
    [bust(c, n, x, y, 38, "smile", "#e9f3e4") for n, x, y in (("nan", 250, 230), ("eva", 250, 370), ("jo", 550, 370), ("cy", 550, 230))]
    [(c.oval(700, y, 26, 26, col, **F), c.text((700, y + 2), t, 32, color=WHITE)) for y, t, col in ((96, "3", RED), (262, "2", "#9aa5c0"), (396, "1", "#9aa5c0"))]
    [seg(c, x0, y, 664, y, "#c9b48f", 4) for x0, y in ((492, 96), (462, 262), (456, 396))]
    leader(c, [(740, 520), (740, 110)], RED, w=12, head=36)
    seg(c, 470, 524, 740, 524, RED, 12)


# marking the first find = Đánh dấu phát hiện đầu tiên
@s("Part 7/2026/assets/vocabulary-marking-the-first-find.webp")
def _(c):
    outdoor(c, 250, sun_=(700, 70), clouds=((120, 60, .8),))
    c.poly(rect_pts(-5, 300, 805, 605), "#d9b27c", **F)
    c.shape([(300, 420), (420, 380), (620, 380), (740, 420), (760, 520), (640, 580), (400, 580), (290, 520)], "#8d5a3c", **F)
    c.shape([(330, 440), (430, 410), (610, 410), (710, 440), (720, 510), (620, 552), (420, 552), (330, 510)], "#6d4430", **F)
    [c.oval(x, y, 12, 8, "#b98a5e", **F) for x, y in ((400, 530), (660, 520), (560, 540), (380, 470))]
    seg(c, 690, 440, 690, 200, "#f3ead2", 9)
    c.poly([(690, 200), (786, 222), (690, 264)], RED, **F)
    c.text((722, 232), "1st", 34, color=WHITE)
    f = who(c, "gus", 170, 592, 400, "down", (20, -4, "open"), "laugh", look=.8, role="farmer")
    g = who(c, "ivy", 520, 520, 300, (12, -8, "open"), "cheer", "laugh", look=-.6, role="worker")
    X, Y = 366, 330
    c.shape([(X - 24, Y - 74), (X + 24, Y - 74), (X + 20, Y - 48), (X + 54, Y - 6), (X + 30, Y + 60), (X - 30, Y + 60), (X - 54, Y - 6), (X - 20, Y - 48)], "#c9654e", **F)
    c.rrect(X - 30, Y - 84, X + 30, Y - 68, "#b9573f", r=5, **F)
    [c.stroke([(X - 48 + i * 16, Y - 8 + (i % 2) * 14) for i in range(7)], "#fbe3bd", w=6)]
    seg(c, X - 40, Y + 26, X + 40, Y + 26, "#fbe3bd", 5)
    sparkles(c, [(X - 80, Y - 90), (X + 76, Y - 100), (X, Y - 130)], YELLOW, 18)


# subcompact = xe hạng nhỏ, xe cỡ nhỏ
@s("Part 7/2026/assets/vocabulary-subcompact.webp")
def _(c):
    full(c, "#e3f0fb", "#c9cfdb", 430)
    [seg(c, x, 440, x - 30, 600, WHITE, 7) for x in (290, 540)]
    van(c, 660, 520, 250, "#9aa5c0")
    car(c, 140, 520, 250, "#8f97ad")
    c.poly([(30, 460), (56, 392), (210, 392), (244, 460)], "#8f97ad", **F)
    c.poly([(56, 454), (74, 404), (130, 404), (130, 454)], "#dff0fb", **F)
    c.poly([(142, 454), (142, 404), (200, 404), (222, 454)], "#dff0fb", **F)
    c.shape([(330, 520), (330, 470), (360, 426), (440, 426), (476, 468), (498, 482), (498, 520)], RED, **F)
    c.poly([(366, 470), (380, 440), (404, 440), (404, 470)], "#dff0fb", **F)
    c.poly([(412, 470), (412, 440), (434, 440), (458, 470)], "#dff0fb", **F)
    wheel(c, 364, 520, 25)
    wheel(c, 466, 520, 25)
    ring(c, 414, 480, 118, 86, RED, 8)
    [c.text((x, y), t, z, color=col) for x, y, t, z, col in ((140, 340, "BIG", 40, "#7d84a0"), (660, 300, "BIG", 40, "#7d84a0"), (414, 354, "SMALL", 48, RED))]
    tag(c, 414, 268, "$19 / day", GREEN, 40, 0)


# mass = số đông; khối lượng lớn
@s("Part 7/2026/assets/vocabulary-mass.webp")
def _(c):
    full(c, "#eef4fb", "#c9d3ec", 210)
    c.rrect(210, 20, 590, 190, NAVY, r=12, **F)
    c.rrect(224, 34, 576, 176, "#ffe08a", r=6, **F)
    bottle(c, 290, 168, 120, RED, WHITE)
    c.text((440, 104), "NEW!", 78, color=RED)
    names = ("ivy", "jo", "di", "hal", "kim", "bo", "eva", "gus", "cy", "max", "fay", "nan")
    for j in range(5):
        for i in range(13):
            x, y = 34 + i * 60 + (j % 2) * 28, 366 + j * 57
            f = who(c, names[(i * 5 + j * 3) % 12], x, y, 150, "down", (5, -11, "grip"), "happy", look=(6 - i) / 8)
            a, b = f["hands"][1]
            bottle(c, a, b + 5, 38, RED, WHITE)


# underserved = chưa được phục vụ
@s("Part 7/2026/assets/vocabulary-underserved.webp")
def _(c):
    outdoor(c, 420, sky="#f3e6c9", grass="#dcc08f", hills=True, sun_=(720, 70), clouds=())
    c.poly(rect_pts(-5, 440, 805, 605), "#cfae78", **F)
    c.rrect(560, 300, 760, 500, "#fff6e0", r=4, **F)
    c.poly([(540, 304), (780, 304), (740, 250), (580, 250)], "#b9573f", **F)
    c.rrect(630, 262, 690, 322, WHITE, r=5, **F)
    c.poly(rect_pts(653, 272, 667, 312), RED, **F)
    c.poly(rect_pts(640, 285, 680, 299), RED, **F)
    c.rrect(610, 360, 710, 500, "#5d4a3c", r=4, **F)
    behind(c, "fay", 660, 440, 200, "down", "down", "worried", look=-.8, role="doctor")
    c.rrect(600, 440, 720, 500, WOOD, r=4, **F)
    ns = ("nan", "bo", "ivy", "gus", "kim", "jo", "an", "cy", "fay")
    [who(c, n, 540 - i * 64, 594 - (i % 2) * 14, 290 + (i % 3) * 14, "down", "down", "worried" if i % 3 else "sad", look=.8) for i, n in reversed(list(enumerate(ns)))]
    c.rrect(60, 60, 330, 210, WHITE, r=10, **F)
    bust(c, "fay", 116, 134, 42, "worried", "#cfe3fb")
    c.text((180, 138), ":", 60, color=NAVY)
    [(c.oval(214 + (i % 5) * 24, 104 + (i // 5) * 30, 8, 8, ORANGE, **F)) for i in range(15)]


# curator = giám tuyển, người phụ trách bảo tàng
@s("Part 7/2026/assets/vocabulary-curator.webp")
def _(c):
    room(c, "#f3efe8", "#b98a5e", 490)
    [frame(c, x, 150, w, h, GOLD, "hills") for x, w, h in ((110, 150, 120), (690, 160, 130))]
    c.rrect(420, 440, 640, 594, WHITE, r=5, **F)
    c.rrect(410, 424, 650, 450, "#d5dbe8", r=5, **F)
    c.rrect(430, 170, 630, 426, "#dff0fb", r=5, **F)
    c.stroke(rr(430, 170, 630, 426, 5), "#9fc4e4", w=6, closed=True)
    X, Y = 530, 350
    c.shape([(X - 22, Y - 80), (X + 22, Y - 80), (X + 18, Y - 54), (X + 50, Y - 8), (X + 28, Y + 70), (X - 28, Y + 70), (X - 50, Y - 8), (X - 18, Y - 54)], BLUE, **F)
    c.rrect(X - 28, Y - 90, X + 28, Y - 74, NAVY, r=5, **F)
    c.stroke([(X - 44, Y - 6), (X - 22, Y - 20), (X, Y - 6), (X + 22, Y - 20), (X + 44, Y - 6)], WHITE, w=6, smooth=True)
    seg(c, X - 36, Y + 26, X + 36, Y + 26, WHITE, 5)
    f = who(c, "ivy", 280, 592, 440, (4, 27, "fist", 96), (18, -1, "open", -12), "happy", look=.8, role="lady", lanyard=ORANGE)
    u = f["u"]
    for (x, y), dg, kd in zip(f["hands"], (96, -12), ("fist", "open")):
        a = math.radians(dg)
        X0, Y0 = x - 3.4 * u * math.cos(a), y - 3.4 * u * math.sin(a)
        hand(c, X0 - 3 * math.cos(a), Y0 - 3 * math.sin(a), u * 1.16, dg, kd, "#8fa3c8")
        hand(c, X0, Y0, u * 1.02, dg, kd, WHITE)
        seg(c, X0 - 9 * math.sin(a), Y0 + 9 * math.cos(a), X0 + 9 * math.sin(a), Y0 - 9 * math.cos(a), "#8fa3c8", 7)
        c.rrect(456, 470, 604, 540, GOLD, r=5, **F)
        [seg(c, 474, 492 + i * 20, 586 - i * 30, 492 + i * 20, "#8d6a1e", 6) for i in range(2)]
        who(c, "gus", 720, 592, 360, "chin", "down", "happy", look=-.8)


# optic = quang học
@s("Part 7/2026/assets/vocabulary-optic.webp")
def _(c):
    full(c, "#161c3a")
    cols = ("#5ad1ff", "#7dffcf", "#ff8fd0", "#ffe066", "#9f8bff", "#5ad1ff", "#7dffcf", "#ff8fd0", "#ffe066")
    ends = [(300 + i * 58, 120 + ((i * 53) % 90) + abs(i - 4) * 16) for i in range(9)]
    for i, (x, y) in enumerate(ends):
        c.stroke([(120, 500 + (i - 4) * 4), (260, 440 + (i - 4) * 5), (380 + (i - 4) * 18, 320), (x, y)], "#3f4c86", w=11, smooth=True)
        c.stroke([(120, 500 + (i - 4) * 4), (260, 440 + (i - 4) * 5), (380 + (i - 4) * 18, 320), (x, y)], cols[i], w=4, smooth=True)
    for i, (x, y) in enumerate(ends):
        c.oval(x, y, 30, 30, "#2b3568", **F)
        c.oval(x, y, 19, 19, cols[i], **F)
        c.oval(x, y, 9, 9, WHITE, **F)
        [seg(c, x + 24 * math.cos(math.radians(a)), y + 24 * math.sin(math.radians(a)), x + 38 * math.cos(math.radians(a)), y + 38 * math.sin(math.radians(a)), cols[i], 4) for a in range(-150, 0, 30)]
    c.tube([(-40, 566), (60, 530), (190, 474)], 42, 42, "#59628c", **F)
    c.tube([(-40, 556), (60, 520), (184, 466)], 10, 10, "#8b93ad", **F)
    laptop(c, 640, 570, 210, "#5ad1ff")
    c.text((640, 484), "1000 Mb", 32, color=NAVY)


# commodity = hàng hóa cơ bản, nguyên liệu thô
@s("Part 7/2026/assets/vocabulary-commodity.webp")
def _(c):
    full(c, "#eef4fb", "#c98a5e", 440)
    c.rrect(150, 24, 650, 214, "#22305c", r=10, **F)
    chart(c, 180, 50, 620, 190, (.2, .4, .3, .55, .45, .75, .66, .95), "#7dffa8", 7, False, False, True)
    sack(c, 130, 560, 210, "#c9a06a", "")
    c.oval(130, 500, 34, 24, "#6d4430", angle=-30, **F)
    c.stroke([(108, 512), (128, 500), (152, 488)], "#c9a06a", w=4, smooth=True)
    [c.oval(60 + i * 26, 574 + (i % 2) * 10, 13, 9, "#6d4430", angle=-30, **F) for i in range(6)]
    c.rrect(262, 340, 392, 560, NAVY, r=14, **F)
    [c.rrect(256, y - 7, 398, y + 7, "#59628c", r=4, **F) for y in (346, 414, 486, 554)]
    c.shape([(327, 420), (350, 460), (327, 484), (304, 460)], YELLOW, **F)
    c.text((327, 516), "OIL", 34, color=WHITE)
    [(c.stroke([(500 + d, 560), (500 + d * 1.4, 400)], "#d9a032", w=6), [c.oval(500 + d * 1.4 + k * 8, 392 - j * 17, 8, 12, GOLD, angle=k * 24, **F) for j in range(5) for k in (-1, 1)]) for d in (-40, -20, 0, 20, 40)]
    c.rrect(452, 466, 548, 486, RED, r=5, **F)
    [c.poly([(x - 46, y), (x - 34, y - 38), (x + 34, y - 38), (x + 46, y)], GOLD, **F) for x, y in ((640, 560), (738, 560), (689, 520))]
    [c.poly([(x - 30, y - 32), (x + 30, y - 32), (x + 32, y - 25), (x - 32, y - 25)], "#ffe08a", **F) for x, y in ((640, 560), (738, 560), (689, 520))]


# shrub = bụi cây
@s("Part 7/2026/assets/vocabulary-shrub.webp")
def _(c):
    outdoor(c, 330, sun_=(80, 80), clouds=((330, 60, .9), (640, 90, .7)))
    fence(c, 0, 800, 380, 110)
    c.poly(rect_pts(-5, 380, 805, 605), "#a9d9a0", **F)
    c.oval(290, 566, 190, 26, "#8cc583", **F)
    [c.oval(x, y, r, r * .92, "#4fa35a", **F) for x, y, r in ((190, 480, 82), (390, 480, 82), (290, 420, 100), (290, 500, 100))]
    [c.oval(x, y, r, r * .8, "#66ba6f", **F) for x, y, r in ((240, 400, 40), (340, 450, 46), (190, 470, 34), (290, 520, 40), (400, 490, 30))]
    [c.oval(x, y, 9, 9, PINK, **F) for x, y in ((220, 440), (300, 390), (370, 430), (330, 510), (180, 510), (420, 470))]
    f = who(c, "gus", 640, 592, 420, (19, 1, "grip"), (6, 5, "grip"), "happy", look=-.8, role="farmer")
    x, y = f["hands"][0]
    scissors(c, x - 50, y - 6, 150, 180)
    [leaf(c, a, b, 26, d, "#66ba6f") for a, b, d in ((470, 330, 30), (450, 380, -40), (500, 300, 80))]


# security deposit = tiền đặt cọc
@s("Part 7/2026/assets/vocabulary-securitydeposit.webp")
def _(c):
    split(c, "#eaf4fb", "#eaf6ee")
    [c.poly(rect_pts(x0, 480, x1, 605), "#d9c3a5", **F) for x0, x1 in ((-5, 396), (404, 805))]
    c.rrect(100, 24, 300, 84, BLUE, r=10, **F)
    c.text((200, 56), "MOVE IN", 40, color=WHITE)
    c.rrect(484, 24, 726, 84, GREEN, r=10, **F)
    c.text((605, 56), "MOVE OUT", 40, color=WHITE)
    f = who(c, "di", 80, 592, 340, "down", (16, 0, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    bill(c, x + 16, y - 14, 80, -8)
    c.text((200, 250), "$500", 44, color=RED)
    leader(c, [(150, 290), (250, 290)], RED, w=11, head=32)
    g = who(c, "gus", 320, 592, 350, (16, 5, "grip"), "down", "happy", look=-.8)
    a, b = g["hands"][0]
    key(c, a - 6, b + 4, 64, 110)
    f = who(c, "di", 490, 592, 340, "down", (16, 0, "grip"), "laugh", look=.8)
    x, y = f["hands"][1]
    bill(c, x + 16, y - 14, 80, -8)
    c.text((610, 250), "$500", 44, color=GREEN)
    leader(c, [(660, 290), (560, 290)], GREEN, w=11, head=32)
    g = who(c, "gus", 730, 592, 350, (14, 5, "open"), "down", "happy", look=-.8)
    house(c, 200, 200, 110, "#fbe3bd", RED)
    house(c, 610, 200, 110, "#fbe3bd", RED)


# integral = không thể thiếu
@s("Part 7/2026/assets/vocabulary-integral.webp")
def _(c):
    split(c, "#fdeae6", "#e4f5ea")
    for X, ok in ((0, 0), (404, 1)):
        cog(c, X + 90, 200, 62, STEEL, 10, 0)
        cog(c, X + 306, 200, 62, STEEL, 10, 0)
        if ok:
            cog(c, X + 198, 200, 60, GOLD, 10, 18)
            [c.stroke(ellipse_pts(X + dx, 200, 84, 84, 20, 200, 300), GREEN, w=6) for dx in (90, 306)]
        else:
            [c.stroke(ellipse_pts(X + 198, 200, 56, 56, 6, a, a + 18), RED, w=6) for a in range(0, 360, 36)]
        robot(c, X + 198, 560, 230, "#9db4e0" if ok else "#b9bfcc", "smile" if ok else "sad", 40 if ok else 0)
        (okc if ok else noc)(c, X + 340, 60, 34)
    cog(c, 60, 440, 40, GOLD, 10, 0)


# cordially = một cách thân mật, nồng hậu, chân thành
@s("Part 7/2026/assets/vocabulary-cordially.webp")
def _(c):
    full(c, "#fdf0dc", "#c98a5e", 500)
    c.rrect(230, 70, 570, 520, "#8d5a3c", r=8, **F)
    c.rrect(250, 90, 550, 520, "#ffe9b8", r=6, **F)
    [balloon(c, x, y, 30, col) for x, y, col in ((262, 90, RED), (538, 90, YELLOW), (210, 130, BLUE), (590, 130, GREEN))]
    f = who(c, "nan", 400, 560, 420, (19, -5, "open"), (19, -5, "open"), "laugh", look=.1)
    hx, hy = f["head"]
    [c.oval(hx + k * 18, hy + 12, 8, 5, "#f2a08c", **F) for k in (-1, 1)]
    [heart(c, x, y, r) for x, y, r in ((300, 190, 20), (500, 190, 20))]
    for n, x, k in (("jo", 110, .8), ("ivy", 700, -.8)):
        g = who(c, n, x, 594, 390, "down" if k > 0 else (13, 3, "grip"), (13, 3, "grip") if k > 0 else "down", "laugh", look=k, role="lady" if n == "ivy" else None)
        a, b = g["hands"][1 if k > 0 else 0]
        (gift(c, a + 10, b + 14, 66, RED) if k > 0 else [flower(c, a - 6 + d, b + 26, 90, col, 14) for d, col in ((-14, RED), (0, YELLOW), (14, PINK))])


# casual = thường ngày, tự nhiên, không trang trọng
@s("Part 7/2026/assets/vocabulary-casual.webp")
def _(c):
    split(c, "#e6e9f1", "#fff3cf")
    c.poly(rect_pts(-5, 520, 396, 605), "#cfd4df", **F)
    c.poly(rect_pts(404, 520, 805, 605), "#e3c79a", **F)
    f = who(c, "hal", 200, 590, 480, "down", "down", "neutral", look=.3, role="suit")
    x, y = f["hands"][1]
    case_(c, x + 6, y + 74, 80, BROWN)
    g = who(c, "bo", 604, 590, 480, "wave", (9, 14, "grip"), "laugh", look=-.2, top=RED, bottom=BLUE)
    u = g["u"]
    hx, hy = g["head"]
    [c.oval(hx + k * 3.7 * u - .4 * u, hy + .4 * u, 2.9 * u, 2.3 * u, DARK, **F) for k in (-1, 1)]
    seg(c, hx - 3 * u, hy, hx + 2.4 * u, hy, DARK, 4)
    sun(c, 740, 70, 34)
    c.rrect(110, 24, 290, 84, NAVY, r=10, **F)
    c.text((200, 56), "MONDAY", 36, color=WHITE)
    c.rrect(500, 24, 680, 84, ORANGE, r=10, **F)
    c.text((590, 56), "FRIDAY", 38, color=WHITE)
    star(c, 604, 352, 34, YELLOW)


# bump = vết sưng; chỗ gồ ghề
@s("Part 7/2026/assets/vocabulary-bump.webp")
def _(c):
    full(c, "#dff0fb", "#7d84a0", 440)
    [bush_tree(c, x, 440, h) for x, h in ((60, 130), (740, 150))]
    c.poly(rect_pts(-5, 428, 805, 446), "#c9cfdb", **F)
    m = c.mask([(430, 520), (470, 470), (540, 452), (610, 470), (650, 520)], True)
    c.shape(None, YELLOW, m=m, **F)
    [c.shape(None, DARK, m=ImageChops.multiply(m, c.mask([(x, 530), (x + 30, 440), (x + 56, 440), (x + 26, 530)], False)), **F) for x in (430, 490, 550, 610)]
    c.poly(rect_pts(-5, 518, 805, 605), "#59607e", **F)
    with turn(c, 330, 500, -9):
        car(c, 300, 500, 520, RED)
    c.poly([(690, 130), (760, 200), (690, 270), (620, 200)], YELLOW, **F)
    c.stroke([(690, 142), (748, 200), (690, 258), (632, 200)], DARK, w=5, closed=True)
    c.shape([(652, 216), (672, 192), (690, 186), (708, 192), (728, 216)], DARK, **F)
    c.rrect(685, 270, 695, 430, STEEL, r=3, **F)
    c.rrect(30, 60, 360, 160, WHITE, r=16, **F)
    snail(c, 92, 144, 84)
    c.text((252, 114), "10 km/h", 42, color=RED)


# accomplished = tài giỏi, thành thạo
@s("Part 7/2026/assets/vocabulary-accomplished.webp")
def _(c):
    room(c, "#fdf6e8", "#c98a5e", 490)
    [frame(c, x, 170, w, h, GOLD, "hills") for x, w, h in ((130, 170, 150), (660, 180, 150))]
    c.rrect(290, 60, 500, 270, GOLD, r=5, **F)
    c.rrect(304, 74, 486, 256, "#fff6e0", r=3, **F)
    flower(c, 350, 250, 130, RED, 28)
    flower(c, 420, 250, 150, YELLOW, 30)
    flower(c, 462, 250, 100, PURPLE, 20)
    f = who(c, "kim", 400, 594, 400, (12, 8, "grip"), "hip", "laugh", look=.2, role="artist")
    u = f["u"]
    medal(c, 400, f["sy"] + 21 * u, 22, GOLD, "1")
    x, y = f["hands"][0]
    palette(c, x - 14, y - 4, 74, 0)
    trophy(c, 560, 560, 120)
    c.rrect(516, 560, 604, 594, WOOD, r=4, **F)
    [who(c, n, x, 594, 370, l, r_, fc, look=k) for n, x, l, r_, k, fc in (("gus", 100, "clap", "clap", .8, "happy"), ("di", 710, "clap", "clap", -.8, "love"))]
    [star(c, x, 40, 15, GOLD) for x in (340, 395, 450)]


# movement = phong trào; sự chuyển động
@s("Part 7/2026/assets/vocabulary-movement.webp")
def _(c):
    outdoor(c, 380, sun_=(80, 60), clouds=((250, 50, .8), (480, 70, .7)))
    c.poly(rect_pts(-5, 400, 805, 605), "#cfd4df", **F)
    def banner(f, k):
        a, b = f["hands"][1]
        seg(c, a, b + 24 * k, a, b - 84 * k, "#8d5a3c", 5 * k)
        c.poly([(a, b - 84 * k), (a + 62 * k, b - 76 * k), (a + 62 * k, b - 36 * k), (a, b - 42 * k)], GREEN, **F)
        leaf(c, a + 17 * k, b - 52 * k, 30 * k, -20, WHITE)
    for i, n in enumerate(("gus", "eva", "jo", "kim", "leo")):
        f = who(c, n, 76 + i * 112, 486, 250, "down", (3, -19, "grip"), "happy" if i % 2 else "shout", look=.8, legs="walk")
        banner(f, 1)
    for i, n in enumerate(("di", "bo", "nan", "max", "cy")):
        who(c, n, 40 + i * 116, 596, 268, "down", "down", "shout" if i % 2 else "happy", look=.8, legs="walk")
    f = who(c, "ivy", 680, 594, 390, "down", (7, -14, "grip"), "shout", look=.8, legs="walk", top=GREEN, jacket=None)
    a, b = f["hands"][1]
    seg(c, a, b + 40, a, b - 130, "#8d5a3c", 8)
    c.poly([(a, b - 130), (a - 130, b - 116), (a - 130, b - 46), (a, b - 58)], GREEN, **F)
    leaf(c, a - 98, b - 76, 60, -20, WHITE)


# escape from = Thoát khỏi
@s("Part 7/2026/assets/vocabulary-escape-from.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 400, 605), "#aab0bf", **F)
    c.poly(rect_pts(400, -5, 805, 605), "#cdeafc", **F)
    [tower(c, x, 470, w, h, col, 3, win="#d3d8e4") for x, w, h, col in ((40, 90, 330, "#7d84a0"), (140, 80, 260, "#8f97ad"), (236, 100, 360, "#6d7590"))]
    [cloud(c, x, y, k, "#8b93a8") for x, y, k in ((90, 60, 1), (280, 50, .8))]
    sun(c, 700, 80, 44)
    mountain(c, 560, 470, 300, 260, "#7fb08a")
    mountain(c, 720, 470, 280, 210, "#6aa27a")
    c.poly(rect_pts(-5, 470, 400, 605), "#59607e", **F)
    c.poly(rect_pts(400, 470, 805, 605), "#8fcf86", **F)
    [bush_tree(c, x, 480, h) for x, h in ((760, 130), (640, 100))]
    [flower(c, x, 590, 50, col, 9) for x, col in ((560, RED), (690, YELLOW), (760, PINK))]
    f = who(c, "jo", 420, 592, 380, (11, -2, "fist"), (14, -6, "fist"), "laugh", look=.8, legs="run", top=ORANGE)
    speed(c, 310, 330, 4, 90, 34, "#dfe3ec", 7)
    [c.rrect(x, y, x + 40, y + 50, WHITE, r=3, angle=a, **F) for x, y, a in ((230, 500, -20), (170, 420, 14))]
    [seg(c, x, y, x + 20, y, GREY, 4) for x, y in ((240, 520), (180, 440))]


# up and running = đi vào hoạt động, vận hành ổn định
@s("Part 7/2026/assets/vocabulary-up-and-running.webp")
def _(c):
    room(c, "#eaf6ee", "#cfd9ea", 500)
    server(c, 130, 500, 170, 360, True, 6)
    monitor(c, 420, 430, 330, "#e4f5ea")
    okc(c, 420, 210, 50)
    c.rrect(330, 280, 510, 326, GREEN, r=8, **F)
    c.text((420, 305), "ONLINE", 38, color=WHITE)
    desk(c, 260, 430, 580, WOOD, 594, None)
    f = who(c, "max", 680, 594, 420, "thumb", "down", "laugh", look=-.8, role="mechanic")
    [cog(c, x, y, r, col) for x, y, r, col in ((280, 80, 34, STEEL), (328, 112, 24, ORANGE))]
    c.stroke([(560, 80), (600, 80), (620, 50), (645, 110), (665, 80), (740, 80)], GREEN, w=8)


# Annual Percentage Yield = lợi suất phần trăm hằng năm (APY)
@s("Part 7/2026/assets/vocabulary-annual-percentage-yield.webp")
def _(c):
    full(c, "#eef6f0", "#c9b48f", 500)
    c.rrect(60, 40, 310, 160, GREEN, r=16, **F)
    c.text((185, 88), "4%", 84, color=WHITE)
    c.text((185, 138), "a year", 34, color=WHITE)
    [(pig(c, x, 500, w), c.rrect(x - 74, 520, x + 74, 582, WHITE, r=10, **F), c.text((x, 553), t, 48, color=NAVY)) for x, w, t in ((170, 200, "$100"), (630, 250, "$104"))]
    coin(c, 176, 276, 30)
    [coin(c, x, y, 26) for x, y in ((570, 236), (630, 250), (606, 192))]
    cal(c, 400, 250, 150, 150, None, RED, "1 YEAR")
    leader(c, [(290, 420), (480, 420)], ORANGE, w=18, head=52)
    c.text((722, 170), "+$4", 60, color=GREEN)


# thrive = phát triển mạnh mẽ, phát đạt
@s("Part 7/2026/assets/vocabulary-thrive.webp")
def _(c):
    outdoor(c, 460, sun_=(80, 70), clouds=((250, 50, .7),))
    c.poly(rect_pts(-5, 470, 805, 605), "#d3d8e4", **F)
    c.rrect(30, 400, 160, 490, WOOD, r=4, **F)
    awning(c, 24, 166, 340, 36, RED)
    [seg(c, x, 370, x, 420, BROWN, 6) for x in (40, 150)]
    bread(c, 94, 400, 60)
    shop(c, 310, 490, 180, 210, "#fbe3bd", "CAFE", RED)
    shop(c, 620, 490, 330, 390, "#fbe3bd", "CAFE", RED)
    [flag(c, x, 104, 44, col) for x, col in ((500, YELLOW), (740, GREEN))]
    curve(c, (110, 322), (268, 262), -40, ORANGE, 12, 34)
    curve(c, (330, 262), (446, 170), -30, ORANGE, 12, 34)
    [who(c, n, x, 594, h, l, r_, "happy", look=k) for n, x, h, l, r_, k in (("bo", 96, 200, "down", "down", .5), ("eva", 250, 210, "down", "down", .8), ("gus", 350, 210, "down", "down", -.5), ("ivy", 480, 220, "down", "wave", .8), ("jo", 550, 224, "down", "down", .8), ("di", 620, 220, "down", "down", -.4), ("max", 690, 226, "down", "down", -.8), ("nan", 760, 210, "wave", "down", -.8))]


# next door = ở nhà bên cạnh, ngay bên cạnh
@s("Part 7/2026/assets/vocabulary-next-door.webp")
def _(c):
    outdoor(c, 440, sun_=None, clouds=((90, 60, .8), (690, 50, .8)))
    house(c, 200, 480, 270, "#fbe3bd", RED)
    house(c, 600, 480, 270, "#d6e6fb", BLUE)
    fence(c, 344, 456, 500, 60)
    c.poly(rect_pts(-5, 500, 805, 605), "#a9d9a0", **F)
    [(c.oval(x, 288, 34, 34, WHITE, **F), c.text((x, 291), t, 40, color=NAVY)) for x, t in ((200, "12"), (600, "14"))]
    who(c, "ivy", 300, 594, 270, "down", "wave", "happy", look=.8)
    who(c, "gus", 500, 594, 280, "wave", "down", "laugh", look=-.8)
    curve(c, (250, 190), (546, 190), -80, ORANGE, 15, 44)


# move from place to place = Di chuyển từ nơi này sang nơi khác
@s("Part 7/2026/assets/vocabulary-move-from-place-to-place.webp")
def _(c):
    full(c, "#dff0d8")
    c.poly(rect_pts(-5, -5, 805, 605), "#e4f2dc", **F)
    [c.stroke(p, WHITE, w=36, smooth=True) for p in ([(-20, 470), (200, 480), (330, 330), (420, 190), (560, 210), (690, 330), (820, 340)], [(200, 480), (260, 620)], [(560, 210), (600, -20)])]
    c.shape([(560, 450), (680, 420), (820, 440), (820, 620), (540, 620)], "#8fcdf0", **F)
    [bush_tree(c, x, y, 70) for x, y in ((60, 380), (300, 200), (480, 420), (760, 150), (120, 160))]
    P = [(140, 478), (240, 440), (330, 330), (420, 196), (560, 210), (650, 290), (700, 330)]
    [c.oval(P[i][0] + (P[i + 1][0] - P[i][0]) * t, P[i][1] + (P[i + 1][1] - P[i][1]) * t, 7, 7, RED, **F) for i in range(6) for t in (.1, .4, .7)]
    for x, y, d in ((140, 440, "MON"), (420, 170, "WED"), (690, 300, "FRI")):
        van(c, x, y, 170, ORANGE, None)
        burger(c, x - 26, y - 52, 40)
        awning(c, x - 80, x + 30, y - 92, 20, RED)
        c.rrect(x - 50, y - 170, x + 50, y - 122, NAVY, r=8, **F)
        c.text((x, y - 144), d, 34, color=WHITE)


# high-definition image = Ảnh có độ phân giải cao
@s("Part 7/2026/assets/vocabulary-high-definition-image.webp")
def _(c):
    full(c, "#3b4468")
    c.rrect(50, 60, 750, 540, WHITE, r=10, **F)
    X0, Y0, X1, Y1 = 70, 80, 730, 520
    c.poly(rect_pts(X0, Y0, X1, Y1), "#bfe3fb", **F)
    N, W = 12, (400 - X0) / 6
    import random
    R = random.Random(4)
    def colr(x, y):
        d = math.hypot(x - 400, y - 250)
        if d < 60:
            return "#f7c948"
        if d < 150:
            return "#ef6f6a"
        if y > 330 and abs(x - 400) < 34:
            return "#58b368"
        return "#8fcf86" if y > 430 else "#bfe3fb"
    [[c.poly(rect_pts(X0 + i * W, Y0 + j * W, X0 + (i + 1) * W + 1, min(Y1, Y0 + (j + 1) * W + 1)), tint(colr(X0 + (i + .5) * W, Y0 + (j + .5) * W), R.choice((0, .1, .2))), **F) for i in range(6)] for j in range(8)]
    m = c.mask(rect_pts(400, Y0, X1, Y1), False)
    c.shape(None, "#8fcf86", m=ImageChops.multiply(m, c.mask([(300, 440), (560, 420), (760, 440), (760, 560), (300, 560)], True)), **F)
    c.shape(None, "#4f9e4f", m=ImageChops.multiply(m, c.mask(rect_pts(388, 300, 414, 520), False)), **F)
    [c.shape(None, RED if k % 2 else "#f28b86", m=ImageChops.multiply(m, c.mask(ellipse_pts(400 + 100 * math.cos(math.radians(k * 36)), 250 + 100 * math.sin(math.radians(k * 36)), 52, 52), False)), **F) for k in range(10)]
    c.shape(None, "#f7c948", m=ImageChops.multiply(m, c.mask(ellipse_pts(400, 250, 60, 60), False)), **F)
    [c.shape(None, "#c98a2e", m=ImageChops.multiply(m, c.mask(ellipse_pts(400 + 30 * math.cos(k), 250 + 30 * math.sin(k), 7, 7), False)), **F) for k in range(7)]
    leaf(c, 412, 440, 110, -30, "#58b368")
    butterfly(c, 620, 170, 46, ORANGE)
    c.poly(rect_pts(396, 60, 404, 540), WHITE, **F)
    noc(c, 110, 480, 30)
    okc(c, 690, 480, 30)
    c.rrect(600, 20, 740, 76, GREEN, r=8, **F)
    c.text((670, 50), "4K", 44, color=WHITE)


# arts-and-crafts = Thủ công mỹ nghệ
@s("Part 7/2026/assets/vocabulary-arts-and-crafts.webp")
def _(c):
    room(c, "#fff3e0", "#e3bd92", 420)
    [c.stroke([(60, 60), (400, 110), (740, 60)], "#b98a5e", w=5, smooth=True)]
    [c.poly([(x - 26, y), (x + 26, y), (x, y + 50)], col, **F) for x, y, col in ((130, 74, RED), (220, 88, YELLOW), (310, 98, GREEN), (400, 102, BLUE), (490, 98, ORANGE), (580, 88, PURPLE), (670, 74, TEAL))]
    G = [behind(c, n, x, 420, h, (2, q, "grip", 78), (2, q, "grip", 102), fc, look=l) for n, x, h, q, fc, l in (("girl", 200, 290, 24, "laugh", .5), ("boy", 600, 290, 24, "laugh", -.5), ("nan", 400, 340, 24.5, "happy", -.3))]
    c.poly([(60, 410), (740, 410), (790, 572), (10, 572)], WOOD, **F)
    c.poly(rot(rect_pts(166, 414, 234, 452), 200, 433, -5), YELLOW, **F)
    heart(c, 600, 436, 24, RED)
    c.poly(rot(rect_pts(362, 418, 438, 456), 400, 437, 4), "#8fd0f0", **F)
    [regrip(c, g) for g in G]
    c.poly(rect_pts(10, 572, 790, 605), "#b9784a", **F)
    c.shape([(90, 520), (100, 470), (170, 470), (180, 520), (160, 556), (110, 556)], "#5b8fd6", **F)
    [c.stroke([(96, 500), (110, 490), (126, 500), (142, 490), (158, 500), (176, 490)], WHITE, w=5, smooth=True)]
    scissors(c, 270, 520, 110, -20)
    c.rrect(348, 470, 412, 562, WHITE, r=6, **F)
    c.poly([(360, 470), (400, 470), (386, 438), (374, 438)], RED, **F)
    c.text((380, 520), "GLUE", 21, color=RED)
    [c.poly(rot(rect_pts(x - 34, y - 26, x + 34, y + 26), x, y, a), col, **F) for x, y, a, col in ((470, 540, 14, PINK), (500, 520, -10, YELLOW), (478, 510, 4, TEAL))]
    [c.stroke(ellipse_pts(640, 520, r, r * .9, 30), col, w=9, closed=True) for r, col in ((40, RED), (28, "#f28b86"), (14, RED))]
    c.stroke([(676, 530), (710, 560), (740, 540)], RED, w=6, smooth=True)
    heart(c, 566, 540, 28, PINK)
    star(c, 220, 566, 20)


# building home addition = Việc xây dựng/cải tạo để mở rộng nhà ở
@s("Part 7/2026/assets/vocabulary-building-home-addition.webp")
def _(c):
    outdoor(c, 470, sun_=(80, 70), clouds=((640, 50, .8),))
    house(c, 230, 500, 330, "#fbe3bd", RED)
    c.poly(rect_pts(-5, 500, 805, 605), "#cdb28f", **F)
    c.poly(rect_pts(396, 330, 640, 500), "#fff3cf", **F)
    [c.poly(rect_pts(x, 330, x + 12, 500), WOOD, **F) for x in (396, 456, 516, 576, 628)]
    c.poly(rect_pts(390, 322, 646, 340), WOOD, **F)
    c.poly(rect_pts(390, 410, 646, 420), WOOD, **F)
    c.stroke([(380, 326), (518, 236), (656, 326)], WOOD, w=14)
    [seg(c, x, 326, 518, 240, WOOD, 7) for x in (440, 518, 596)]
    bricks(c, 396, 440, 640, 500, "#c96a50", 20, 44)
    c.oval(518, 170, 40, 40, GREEN, **F)
    c.text((518, 174), "+1", 44, color=WHITE)
    f = who(c, "bo", 706, 594, 330, (15, -2, "grip"), "down", "happy", look=-.8, role="worker")
    x, y = f["hands"][0]
    hammer(c, x + 2, y + 8, 92, -100)
    g = who(c, "max", 330, 594, 300, "down", (13, 2, "grip"), "happy", look=.8, role="worker")
    a, b = g["hands"][1]
    c.poly(rot(rect_pts(a - 30, b - 10, a + 120, b + 8), a, b, -8), "#d9a566", **F)
    regrip(c, g, 1)
    [c.rrect(20 + i * 8, 560 - i * 16, 190 + i * 4, 574 - i * 16, "#d9a566", r=3, **F) for i in range(3)]


# inclusiveness = tính bao trùm, sự hòa nhập
@s("Part 7/2026/assets/vocabulary-inclusiveness.webp")
def _(c):
    full(c, "#eef4fb")
    c.oval(400, 330, 372, 254, "#fff3cf", **F)
    c.stroke(ellipse_pts(400, 330, 372, 254, 90)[4:86], ORANGE, w=9)
    for n, x, y, h, l, r_, k in (("ivy", 270, 330, 230, "down", "wave", .3), ("gus", 390, 316, 230, "down", "down", 0), ("fay", 510, 330, 230, "wave", "down", -.3), ("nan", 170, 440, 230, "down", "wave", .6)):
        who(c, n, x, y, h, l, r_, "happy", look=k)
    f = who(c, "jo", 250, 560, 250, "down", (13, -2, "open"), "laugh", look=.8)
    sitside(c, "bo", 398, 482, 232, "bend", 1, "laugh", (.27, -.2))
    hand(c, 455, 398, 2.7, -44, "open", CAST["bo"]["skin"])
    wheelchair(c, 404, 560, 170)
    who(c, "boy", 540, 560, 190, "down", "wave", "laugh", look=.8)
    h = who(c, "eva", 720, 540, 250, (15, 0, "open"), "down", "smile", look=-.8)
    leader(c, [(700, 250), (620, 300)], GREEN, w=13, head=38)
    heart(c, 400, 54, 28)


# self-sufficiency = tính tự cung tự cấp, khả năng tự lực
@s("Part 7/2026/assets/vocabulary-self-sufficiency.webp")
def _(c):
    outdoor(c, 330, sun_=(720, 70), clouds=((90, 50, .7), (560, 50, .7)))
    house(c, 400, 360, 240, "#fbe3bd", RED)
    solar(c, 640, 360, 130)
    turbine(c, 742, 360, 190)
    c.poly(rect_pts(-5, 360, 805, 605), "#a9d9a0", **F)
    fruit_tree(c, 110, 380, 210, RED, 9)
    [c.poly([(40, y), (330, y), (340, y + 26), (30, y + 26)], "#8d5a3c", **F) for y in (430, 490, 550)]
    [carrot(c, x, 444, 40, 90) for x in (70, 130, 190, 250, 310)]
    [c.oval(x, 494, 20, 16, "#7cc576", **F) for x in (70, 130, 190, 250, 310)]
    [(c.oval(x, 552, 13, 13, RED, **F), leaf(c, x, 540, 18, -90)) for x in (70, 130, 190, 250, 310)]
    c.rrect(690, 420, 780, 500, "#b9a184", r=6, **F)
    c.poly([(680, 380), (790, 380), (735, 340)], RED, **F)
    [seg(c, x, 376, x, 424, WOOD, 7) for x in (696, 774)]
    bucket(c, 735, 424, 34, BLUE)
    carry(c, "max", 410, 594, 280, 80, lambda X, Y: crate(c, X, Y + 14, 76, GREEN, 5), "laugh", look=.5, role="farmer")
    who(c, "ivy", 530, 594, 270, "down", "hip", "happy", look=-.4)
    [bird(c, x, y, 40, "#fff3da", d) for x, y, d in ((620, 520, 1), (720, 540, -1), (630, 572, 1))]


# nationally televised = Được truyền hình toàn quốc
@s("Part 7/2026/assets/vocabulary-nationally-televised.webp")
def _(c):
    full(c, "#e3f0fb")
    g = lambda p: (40 + (p[0] + 125) * 12.4, 110 + (49.4 - p[1]) * 18)
    P = [(-124.7, 48.4), (-95, 49), (-88, 46.8), (-83, 42), (-76.5, 44), (-69, 47.3), (-70, 41.6), (-75.5, 37.5), (-81.3, 30), (-80.2, 25.5), (-82.8, 29), (-89.5, 30), (-97, 28), (-97.2, 26), (-104.5, 29.7), (-111, 31.3), (-117.1, 32.5), (-122.5, 37.5), (-124.2, 43)]
    c.poly([(x, y + 12) for x, y in map(g, P)], "#9fb8dc", **F)
    c.poly([g(p) for p in P], "#c5d8f2", **F)
    def show(x, y, w):
        tv(c, x, y, w, "#fff0b8")
        h = w * .5
        c.poly(rect_pts(x - w * .36, y - w * .28, x + w * .36, y - w * .2), "#8fcf86", **F)
        [balloon(c, x + d * w, y - w * .46, w * .06, col, w * .12) for d, col in ((-.24, RED), (.24, BLUE))]
        star(c, x, y - w * .4, w * .1, ORANGE)
    [show(x, y, w) for x, y, w in ((160, 270, 130), (330, 240, 110), (500, 300, 120), (250, 420, 120), (420, 440, 110), (650, 260, 110), (590, 420, 110))]
    c.rrect(280, 24, 520, 92, RED, r=12, **F)
    c.oval(318, 58, 13, 13, WHITE, **F)
    c.text((420, 60), "LIVE", 54, color=WHITE)
    c.stroke([(700, 560), (740, 440), (780, 560)], STEEL, w=8)
    [seg(c, 700 + a, y, 780 - a, y, STEEL, 5) for a, y in ((10, 530), (20, 500), (28, 474))]
    [c.stroke(ellipse_pts(740, 430, r, r, 16, a, a + 70), RED, w=6) for r in (26, 44) for a in (-35, 145)]


# inaugural exhibit = Triển lãm khai mạc
@s("Part 7/2026/assets/vocabulary-inaugural-exhibit.webp")
def _(c):
    room(c, "#f3efe8", "#c98a5e", 490)
    [frame(c, x, 190, w, h, GOLD, "hills") for x, w, h in ((110, 150, 120), (690, 150, 120), (400, 190, 140))]
    c.rrect(210, 24, 590, 92, RED, r=10, **F)
    c.text((400, 60), "OPENING DAY", 48, color=WHITE)
    [seg(c, x, 380, x, 560, GOLD, 9) for x in (150, 650)]
    c.stroke([(150, 400), (400, 430), (650, 400)], RED, w=18, smooth=True)
    f = who(c, "ivy", 400, 594, 360, "down", (9, 6, "grip"), "laugh", look=.4, role="lady")
    x, y = f["hands"][1]
    scissors(c, x + 22, y + 6, 90, 20)
    [who(c, n, x_, 594, 340, l, r_, "happy", look=k) for n, x_, k, l, r_ in (("jo", 70, .8, "clap", "clap"), ("di", 235, .8, "clap", "clap"), ("gus", 565, -.8, "clap", "clap"), ("eva", 730, -.8, "clap", "clap"))]
    confetti(c, 60, 740, 90, 180, 26)


# function = buổi tiệc, buổi lễ; chức năng
@s("Part 7/2026/assets/vocabulary-function.webp")
def _(c):
    room(c, "#fbe9d0", "#b9784a", 470)
    [balloon(c, x, 80, 30, col) for x, col in ((40, RED), (76, YELLOW), (724, RED), (760, YELLOW))]
    c.stroke([(400, -5), (400, 60)], GOLD, w=6)
    [c.stroke([(400, 60), (400 + d, 110), (400 + d, 96)], GOLD, w=6, smooth=True) for d in (-70, 70)]
    [c.oval(400 + d, 92, 13, 17, "#ffe9a8", **F) for d in (-70, 0, 70)]
    desk(c, 270, 400, 530, WHITE, 560, WHITE)
    cake(c, 400, 400, 110, 3)
    [glass(c, x, 400, 50, .6, "#f7c948") for x in (300, 326, 474, 500)]
    for n, x, l, r_, k, ro, kw in (("hal", 90, "down", (11, -4, "grip"), .8, "suit", {}), ("ivy", 210, "down", (11, -4, "grip"), .5, None, dict(top=RED, bottom=RED)), ("fay", 590, (11, -4, "grip"), "down", -.5, None, dict(top=PURPLE, bottom=PURPLE)), ("gus", 710, (11, -4, "grip"), "down", -.8, "suit", {})):
        f = who(c, n, x, 594, 370, l, r_, "laugh", look=k, role=ro, **kw)
        a, b = f["hands"][1 if k > 0 else 0]
        glass(c, a, b + 10, 48, .6, "#f7c948")


# airfare = tiền vé máy bay
@s("Part 7/2026/assets/vocabulary-airfare.webp")
def _(c):
    full(c, "#dff0fb", "#c9e2f7", 420)
    [cloud(c, x, y, k) for x, y, k in ((120, 70, .9), (660, 110, 1))]
    plane(c, 400, 130, 330, -8)
    with turn(c, 330, 380, 0):
        c.rrect(70, 270, 590, 490, WHITE, r=14, **F)
        c.rrect(70, 270, 590, 324, BLUE, r=14, **F)
        c.poly(rect_pts(70, 300, 590, 324), BLUE, **F)
        c.text((220, 300), "PLANE TICKET", 28, color=WHITE)
        c.text((150, 380), "HAN", 54, color=NAVY)
        plane(c, 262, 380, 90, 0)
        c.text((370, 380), "SGN", 54, color=NAVY)
        [seg(c, 100, 430 + i * 26, 400 - i * 90, 430 + i * 26, GREY, 7) for i in range(2)]
        [seg(c, 450, y, 450, y + 12, "#c5cfe2", 4) for y in range(334, 484, 24)]
        [seg(c, 480 + i * 12, 350, 480 + i * 12, 460, DARK, 3 + (i * 5) % 6) for i in range(8)]
    tag(c, 600, 260, "$350", RED, 62, 8)
    [bill(c, 640 + i * 10, 540 - i * 14, 170, -6 + i * 7) for i in range(3)]
    coins(c, 520, 580, 5, 30)


# cruise-ship passenger = hành khách tàu du lịch, hành khách tàu biển (du ngoạn)
@s("Part 7/2026/assets/vocabulary-cruise.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 805, 260), "#bfe3fb", **F)
    c.poly(rect_pts(-5, 260, 805, 420), "#3f8ac4", **F)
    sun(c, 260, 80, 40)
    [bird(c, x, y, 30, WHITE, 1) for x, y in ((420, 90), (520, 130))]
    c.shape([(560, 262), (620, 220), (700, 214), (770, 240), (790, 262)], "#5fae5a", **F)
    palm(c, 680, 226, 90)
    [c.stroke([(x, y), (x + 24, y - 8), (x + 48, y)], "#8fc4ea", w=5, smooth=True) for x, y in ((440, 310), (640, 340), (540, 380), (740, 390))]
    c.poly(rect_pts(-5, 400, 805, 605), "#e3bd92", **F)
    [seg(c, -5, y, 805, y, "#cfa474", 4) for y in (450, 505, 560)]
    c.rrect(-10, 40, 130, 480, WHITE, r=10, **F)
    [(c.oval(66, y, 34, 34, NAVY, **F), c.oval(66, y, 25, 25, "#bfe3fb", **F)) for y in (120, 230, 340)]
    for n, x, l, r_, k, t in (("max", 210, "down", "wave", .6, "#f28b86"), ("di", 350, "down", (12, -4, "grip"), .5, YELLOW), ("nan", 500, "down", "down", -.4, PINK), ("gus", 640, "wave", "down", -.5, "#6fc3c0")):
        f = who(c, n, x, 580, 380, l, r_, "laugh", look=k, top=t, hat_=None)
        hx, hy = f["head"]
        u = f["u"]
        c.oval(hx, hy - 6 * u, 15 * u, 3.6 * u, "#f3d58a", **F)
        c.shape([(hx - 8 * u, hy - 6 * u), (hx - 7 * u, hy - 13 * u), (hx, hy - 15 * u), (hx + 7 * u, hy - 13 * u), (hx + 8 * u, hy - 6 * u)], "#f3d58a", **F)
        c.poly(rect_pts(hx - 8 * u, hy - 8.6 * u, hx + 8 * u, hy - 6.4 * u), RED, **F)
        (glass(c, f["hands"][1][0], f["hands"][1][1] + 14, 56, .7, ORANGE, True) if n == "di" else None)
    c.poly(rect_pts(130, 440, 805, 454), WHITE, **F)
    [c.poly(rect_pts(x, 440, x + 9, 600), WHITE, **F) for x in range(140, 805, 60)]
    c.poly(rect_pts(130, 520, 805, 529), WHITE, **F)
    lifebuoy(c, 740, 520, 44)


# stellar = rất xuất sắc, vượt trội
@s("Part 7/2026/assets/vocabulary-stellar.webp")
def _(c):
    full(c, "#26305c", "#3c4a86", 520)
    [star(c, x, y, r, "#5b6cb0") for x, y, r in ((60, 80, 12), (740, 90, 14), (90, 420, 10), (720, 440, 12), (40, 260, 9), (770, 280, 9))]
    c.rrect(130, 60, 670, 400, WHITE, r=22, **F)
    stars(c, 400, 146, 5, 40, 92)
    c.text((400, 252), "10 / 10", 92, color=GREEN)
    bust(c, "di", 210, 340, 36, "love", "#ffe08a")
    [seg(c, 270, y, x, y, GREY, 8) for y, x in ((326, 590), (354, 500))]
    f = None
    c.oval(400, 556, 190, 26, "#5b6cb0", **F)
    plate(c, 400, 548, 230)
    c.shape([(330, 536), (350, 496), (420, 486), (466, 510), (456, 540), (380, 550)], "#a5583c", **F)
    [seg(c, 370 + i * 24, 500, 384 + i * 24, 536, "#7d3f2b", 6) for i in range(3)]
    c.oval(330, 540, 18, 14, "#7cc576", **F)
    [sparkle(c, x, y, 22) for x, y in ((220, 480), (590, 480), (280, 440), (530, 440))]


# straighten up = dọn dẹp, sắp xếp gọn gàng
@s("Part 7/2026/assets/vocabulary-straightening.webp")
def _(c):
    split(c, "#ececf2", "#eaf6ee")
    [c.poly(rect_pts(x0, 440, x1, 605), col, **F) for x0, x1, col in ((-5, 396, "#cfc7ba"), (404, 805, "#e3c79a"))]
    c.poly(rot(rect_pts(60, 380, 330, 400), 200, 390, 5), WOOD, **F)
    [seg(c, x, y, x, 520, BROWN, 9) for x, y in ((90, 390), (310, 404))]
    [c.rrect(x - 26, y - 18, x + 26, y + 18, WHITE, r=3, angle=a, **F) for x, y, a in ((110, 352, 20), (180, 366, -14), (250, 372, 32), (150, 560, 24), (260, 550, -30), (60, 540, 10))]
    chair(c, 80, 590, 90, RED)
    with turn(c, 300, 540, 80):
        chair(c, 300, 590, 90, RED)
    cup(c, 220, 380, 44, BROWN)
    with turn(c, 290, 380, 70):
        cup(c, 290, 390, 40, BROWN)
    trash(c, 356, 580, 70)
    noc(c, 60, 60, 30)
    c.rrect(430, 370, 690, 392, WOOD, r=4, **F)
    [seg(c, x, 390, x, 520, BROWN, 9) for x in (450, 670)]
    pile(c, 490, 370, 5, 70)
    plant(c, 580, 370, 90)
    [chair(c, x, 590, 90, RED) for x in (480, 590)]
    okc(c, 460, 60, 30)
    f = who(c, "eva", 720, 594, 380, (14, 6, "grip"), "hip", "happy", look=-.8, role="clerk")
    leader(c, [(330, 200), (480, 200)], ORANGE, w=17, head=48)
    sparkles(c, [(540, 300), (600, 270)], GOLD, 18)


# recovered material = vật liệu tái chế, vật liệu thu hồi
@s("Part 7/2026/assets/vocabulary-recovered.webp")
def _(c):
    full(c, "#eaf6ee", "#d9c3a5", 500)
    [c.poly(rot(rect_pts(x - 90, y - 13, x + 90, y + 13), x, y, a), col, **F) for x, y, a, col in ((130, 480, 0, "#a5845c"), (140, 452, 8, "#b9966b"), (124, 424, -7, "#8d6b45"))]
    [c.oval(x, y, 4, 4, "#59607e", **F) for x, y in ((60, 480), (200, 480), (70, 446), (190, 418))]
    bottle(c, 66, 400, 110, GREEN)
    bottle(c, 110, 396, 100, BLUE)
    [c.oval(190, 356, r, r, col, **F) for r, col in ((44, DARK), (24, "#eaf6ee"))]
    recycle(c, 400, 300, 120, GREEN)
    leader(c, [(240, 320), (290, 320)], ORANGE, w=14, head=40)
    leader(c, [(520, 320), (570, 320)], ORANGE, w=14, head=40)
    chair(c, 690, 520, 170, "#a5845c", -1)
    sparkles(c, [(620, 230), (770, 240), (700, 190)], GOLD, 22)
    c.rrect(620, 90, 780, 156, RED, r=12, **F)
    c.text((700, 125), "NEW", 46, color=WHITE)


# synthetic = tổng hợp, nhân tạo
@s("Part 7/2026/assets/vocabulary-synthetic.webp")
def _(c):
    split(c, "#f4f1ea", "#e6f0fd")
    [seg(c, x0, y0, x1, y1, "#8d7350", 8) for x0, y0, x1, y1 in ((120, 470, 120, 240), (120, 360, 70, 290), (120, 330, 170, 260))]
    [([c.oval(x + dx, y + dy, 26, 24, WHITE, **F) for dx, dy in ((-16, 0), (16, 0), (0, -16), (0, 12))], c.poly([(x - 14, y + 26), (x + 14, y + 26), (x, y + 44)], "#8d7350", **F)) for x, y in ((120, 220), (62, 280), (180, 250))]
    shirt(c, 280, 400, 150, "#efe6d2")
    leader(c, [(190, 330), (240, 360)], GREY, w=10, head=28)
    c.oval(80, 80, 36, 36, GREEN, **F)
    leaf(c, 62, 92, 40, -40, WHITE)
    c.poly([(500, 130), (540, 130), (540, 210), (600, 330), (440, 330), (500, 210)], "#dff0fb", **F)
    c.poly([(478, 254), (562, 254), (600, 330), (440, 330)], PURPLE, **F)
    c.stroke([(500, 130), (500, 210), (440, 330), (600, 330), (540, 210), (540, 130)], "#7fa3c9", w=7)
    c.rrect(490, 118, 550, 134, "#7fa3c9", r=5, **F)
    [c.oval(x, y, r, r, "#d9c9ff", **F) for x, y, r in ((500, 300, 8), (530, 280, 6), (548, 310, 7))]
    c.stroke([(600, 300), (640, 280), (640, 330), (680, 310), (680, 350)], PURPLE, w=8, smooth=True)
    shirt(c, 690, 430, 170, PURPLE)
    cog(c, 700, 90, 44, STEEL)
    ring(c, 690, 430, 104, 96, RED, 8)


# by means of = bằng cách, thông qua
@s("Part 7/2026/assets/vocabulary-bymeansof.webp")
def _(c):
    full(c, "#eef4fb", "#cfd4df", 500)
    c.rrect(60, 380, 740, 420, DARK, r=20, **F)
    [c.oval(x, 400, 13, 13, STEEL, **F) for x in range(84, 730, 48)]
    [c.poly(rect_pts(x, 420, x + 20, 560), "#59607e", **F) for x in (130, 390, 650)]
    c.rrect(60, 368, 740, 386, ORANGE, r=8, **F)
    [box(c, x, 368, 84, 70) for x in (170, 290, 410, 530, 650)]
    [leader(c, [(a, 460), (a + 70, 460)], RED, w=13, head=36) for a in (180, 440)]
    f = who(c, "bo", 60, 594, 330, "down", (12, 2, "open"), "happy", look=.8, role="worker")
    g = who(c, "eva", 750, 594, 320, (12, 2, "open"), "down", "happy", look=-.8, role="worker")
    c.rrect(30, 60, 190, 200, "#a7b3cf", r=6, **F)
    c.text((110, 104), "A", 60, color=WHITE)
    c.rrect(610, 60, 770, 200, "#a7b3cf", r=6, **F)
    c.text((690, 104), "B", 60, color=WHITE)
    [box(c, x, 194, 44, 38) for x in (84, 134)]
    [box(c, x, 194, 44, 38) for x in (664, 714)]
    curve(c, (210, 130), (590, 130), -50, RED, 13, 38)


# perimeter = chu vi
@s("Part 7/2026/assets/vocabulary-perimeter.webp")
def _(c):
    full(c, "#cfe8c6")
    P = [(150, 110), (650, 110), (650, 470), (150, 470)]
    c.poly(P, "#8fcf86", **F)
    [bush_tree(c, x, y, 90) for x, y in ((220, 230), (340, 250), (560, 230), (240, 420), (590, 400), (520, 320))]
    c.oval(400, 330, 84, 52, "#7fc0ee", **F)
    [c.stroke([(x, 326), (x + 18, 320), (x + 36, 326)], WHITE, w=4, smooth=True) for x in (350, 410)]
    c.stroke(P, RED, w=15, closed=True)
    [c.oval(x, y, 13, 13, RED, **F) for x, y in P]
    c.text((400, 70), "100 m", 50, color=RED)
    c.text((400, 520), "100 m", 50, color=RED)
    c.text((76, 292), "70 m", 46, color=RED)
    c.text((728, 292), "70 m", 46, color=RED)
    c.rrect(210, 548, 590, 594, WHITE, r=10, **F)
    c.text((400, 573), "100+70+100+70 = 340 m", 28, color=NAVY)


# dismantle = tháo dỡ, tháo rời
@s("Part 7/2026/assets/vocabulary-dismantle.webp")
def _(c):
    full(c, "#eef4fb", "#cfd4df", 480)
    c.rrect(150, 430, 560, 490, "#8d5a3c", r=5, **F)
    [c.poly(rect_pts(x, 100, x + 16, 432), STEEL, **F) for x in (170, 520)]
    [([seg(c, x, y, x + 16, y + 36, "#c5cfe2", 4) for y in range(110, 420, 40)]) for x in (170, 520)]
    c.poly(rect_pts(170, 100, 390, 120), STEEL, **F)
    c.poly(rot(rect_pts(400, 130, 540, 150), 400, 140, -24), STEEL, **F)
    c.poly([(190, 130), (340, 130), (330, 300), (300, 330), (260, 300), (220, 350), (190, 320)], RED, **F)
    ladder(c, 440, 490, 250, 56)
    f = who(c, "max", 440, 400, 250, "down", (9, -11, "grip"), "neutral", look=.5, role="worker")
    x, y = f["hands"][1]
    wrench(c, x + 6, y - 10, 70, 60)
    g = who(c, "bo", 672, 594, 340, (5, 17, "grip", 100), (5, 17, "grip", 80), "happy", look=-.6, role="worker", legs="walk")
    (a, b), (a2, b2) = g["hands"]
    c.poly(rect_pts(a - 46, b - 9, a2 + 58, b + 13), STEEL, **F)
    [seg(c, x, b - 9, x + 14, b + 13, "#c5cfe2", 3) for x in range(int(a) - 40, int(a2) + 46, 24)]
    [hand(c, q, b - 12, 3.8, 90, "grip", SKIN[2], s_) for q, s_ in ((a, 1), (a2, -1))]
    [c.rrect(20 + i * 6, 574 - i * 22, 220 - i * 6, 592 - i * 22, col, r=3, **F) for i, col in enumerate((STEEL, "#8d5a3c", STEEL, "#8d5a3c"))]
    c.shape([(40, 510), (100, 480), (190, 490), (200, 510)], RED, **F)
    curve(c, (150, 380), (90, 450), 40, ORANGE, 11, 32)


# symbolising = đang tượng trưng cho, đang biểu tượng hóa
@s("Part 7/2026/assets/vocabulary-symbolising.webp")
def _(c):
    full(c, "#bfe3fb")
    cloud(c, 120, 90, 1.1)
    cloud(c, 690, 80, .9)
    X, Y = 320, 210
    c.shape([(X - 130, Y + 10), (X - 200, Y - 30), (X - 214, Y + 20), (X - 190, Y + 50), (X - 120, Y + 40)], WHITE, **F)
    c.shape([(X - 140, Y + 20), (X - 60, Y - 20), (X + 40, Y - 30), (X + 100, Y - 50), (X + 136, Y - 30), (X + 120, Y + 10), (X + 60, Y + 50), (X - 40, Y + 66)], WHITE, **F)
    c.shape([(X - 50, Y - 10), (X - 110, Y - 130), (X - 60, Y - 170), (X + 10, Y - 120), (X + 50, Y - 20)], "#eef3fb", **F)
    c.shape([(X - 20, Y - 6), (X + 10, Y - 140), (X + 70, Y - 170), (X + 90, Y - 100), (X + 60, Y - 16)], WHITE, **F)
    c.poly([(X + 130, Y - 36), (X + 166, Y - 26), (X + 130, Y - 18)], ORANGE, **F)
    c.oval(X + 108, Y - 34, 6, 6, DARK, **F)
    c.stroke([(X + 150, Y - 26), (X + 190, Y + 6), (X + 230, Y + 14)], "#6d8f4f", w=6, smooth=True)
    [leaf(c, X + 160 + i * 18, Y - 14 + i * 11, 28, a, GREEN) for i, a in ((0, 80), (1, -30), (2, 80), (3, -20))]
    leader(c, [(400, 300), (400, 360)], ORANGE, w=16, head=46)
    c.shape([(-20, 480), (200, 450), (420, 470), (640, 450), (820, 480), (820, 610), (-20, 610)], "#8fcf86", **F)
    [who(c, n, x, 590, 210, (10, 6, "open"), (10, 6, "open"), "happy", look=0) for n, x in (("ivy", 160), ("jo", 256), ("nan", 352), ("bo", 448), ("di", 544), ("gus", 640))]
    [heart(c, x, y, r) for x, y, r in ((90, 420, 20), (710, 410, 22), (740, 460, 14))]


# personnel file = hồ sơ nhân sự
@s("Part 7/2026/assets/vocabulary-personnelfile.webp")
def _(c):
    full(c, "#eef4fb", "#d9b48a", 500)
    c.shape([(70, 130), (90, 80), (240, 80), (262, 120), (740, 120), (740, 560), (70, 560)], "#f2b84b", smooth=False, **F)
    c.rrect(100, 100, 700, 520, WHITE, r=6, **F)
    c.rrect(130, 130, 300, 340, "#cfe3fb", r=6, **F)
    bust(c, "jo", 215, 235, 74, "smile", "#cfe3fb")
    c.text((420, 156), "NAME", 26, color="#8b93ad")
    c.text((470, 192), "John Hill", 44, color=NAVY)
    c.text((408, 246), "JOB", 26, color="#8b93ad")
    c.text((452, 282), "Driver", 44, color=NAVY)
    c.text((420, 336), "SINCE", 26, color="#8b93ad")
    c.text((436, 372), "2019", 44, color=NAVY)
    [okc(c, 150, y, 14) for y in (400, 440, 480)]
    [seg(c, 180, y, x, y, GREY, 8) for y, x in ((400, 330), (440, 300), (480, 320))]
    stars(c, 540, 440, 5, 17, 40, 4)
    cert(c, 620, 330, 110, 6)
    c.poly([(70, 560), (60, 200), (100, 200), (110, 520), (760, 520), (740, 560)], "#e0a436", **F)


# drum = cái trống
@s("Part 7/2026/assets/vocabulary-drum.webp")
def _(c):
    full(c, "#fdeee0", "#d9a878", 470)
    c.oval(400, 536, 230, 30, "#c08c5e", **F)
    c.poly([(200, 270), (600, 270), (580, 500), (220, 500)], RED, **F)
    c.oval(400, 500, 180, 40, RED, **F)
    [c.stroke([(214 + i * 62, 286), (245 + i * 62, 490 + (12 if 0 < i < 5 else 0)), (276 + i * 62, 286)], YELLOW, w=7) for i in range(6)]
    c.oval(400, 270, 206, 56, YELLOW, **F)
    c.oval(400, 264, 190, 46, "#fff6e6", **F)
    c.stroke(ellipse_pts(400, 500, 182, 42, 40, 0, 180), YELLOW, w=16)
    [(c.tube([(x0, y0), (x1, y1)], 9, 7, "#c98a4e", **F), c.oval(x1, y1, 17, 14, "#a5673a", **F)) for x0, y0, x1, y1 in ((150, 90, 330, 240), (650, 60, 480, 230))]
    [hand(c, x, y, 14, a, "grip", SKIN[1], k) for x, y, a, k in ((166, 104, 40, 1), (634, 76, 140, -1))]
    c.tube([(-40, -30), (130, 74)], 56, 42, BLUE, **F)
    c.tube([(840, -60), (670, 44)], 56, 42, BLUE, **F)
    marks(c, 330, 236, -90, 30, 62, 3, 34, ORANGE, 7)
    marks(c, 480, 226, -90, 30, 62, 3, 34, ORANGE, 7)
    [note(c, x, y, z, col) for x, y, z, col in ((90, 300, 46, PURPLE), (710, 280, 50, TEAL), (400, 90, 46, RED))]


# magazine = tạp chí phổ thông
@s("Part 7/2026/assets/vocabulary-magazine.webp")
def _(c):
    room(c, "#eef4fb", "#d9c3a5", 490)
    c.rrect(470, 60, 770, 560, WOOD, r=8, **F)
    [c.rrect(484, y, 756, y + 144, "#fff6e0", r=4, **F) for y in (74, 236, 398)]
    def mag_(x, y, w, col, t, art):
        h = w * 1.34
        c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, r=4, **F)
        c.text((x, y - h * .38), t, w * .24, color=WHITE)
        art(x, y + h * .1)
    for x, y, col, t, art in ((536, 146, RED, "FOOD", lambda x, y: burger(c, x, y + 20, 50)), (620, 146, BLUE, "CARS", lambda x, y: car(c, x, y + 14, 60, YELLOW)), (704, 146, PINK, "STYLE", lambda x, y: dress(c, x, y - 18, 50, PURPLE)), (536, 308, GREEN, "HOME", lambda x, y: house(c, x, y + 26, 46)), (620, 308, ORANGE, "SPORT", lambda x, y: dumbbell(c, x, y, 50)), (704, 308, PURPLE, "MUSIC", lambda x, y: note(c, x, y, 24, WHITE)), (536, 470, TEAL, "GAME", lambda x, y: star(c, x, y, 20)), (620, 470, NAVY, "SPACE", lambda x, y: rocket(c, x, y, 50)), (704, 470, RED, "PETS", lambda x, y: cat(c, x, y + 26, 50))):
        mag_(x, y, 74, col, t, art)
    f = who(c, "di", 220, 594, 440, (9, 5, "grip"), (9, 5, "grip"), "happy", look=.1)
    (a, b), (d, e) = f["hands"]
    X, Y = (a + d) / 2, b - 10
    W = d - a + 24
    c.poly([(X - W / 2, Y - 82), (X, Y - 70), (X + W / 2, Y - 82), (X + W / 2, Y + 60), (X, Y + 74), (X - W / 2, Y + 60)], "#cfe3fb", **F)
    c.poly([(X + 3, Y - 70), (X + W / 2, Y - 82), (X + W / 2, Y + 60), (X + 3, Y + 74)], BLUE, **F)
    c.text((X + W / 4, Y - 48), "TRAVEL", 19, color=WHITE)
    plane(c, X + W / 4, Y - 4, 60, -10, WHITE)
    [seg(c, X - W / 2 + 14, Y - 40 + i * 20, X - 12, Y - 36 + i * 20, "#9fb8dc", 5) for i in range(5)]
    seg(c, X, Y - 70, X, Y + 74, "#2f5fa8", 4)
    [hand(c, p, q, 4.4, 90, "grip", SKIN[0]) for p, q in ((a, b), (d, e))]


# minimally = tối thiểu
@s("Part 7/2026/assets/vocabulary-minimally.webp")
def _(c):
    room(c, "#f6f1e8", "#dcc09a", 440)
    window(c, 590, 190, 190, 210)
    c.poly([(470, 600), (690, 600), (650, 456), (520, 456)], "#f3dcb4", **F)
    chair(c, 250, 556, 176, TEAL, 1)
    f = who(c, "ivy", 262, 556, 370, "read", "read", "happy", look=.4, legs="sitr")
    (a, b), (d, e) = f["hands"]
    X, Y = (a + d) / 2, b - 12
    c.poly([(X - 44, Y - 30), (X, Y - 20), (X + 44, Y - 30), (X + 44, Y + 30), (X, Y + 40), (X - 44, Y + 30)], BLUE, **F)
    seg(c, X, Y - 20, X, Y + 38, "#3f6fb3", 4)
    [hand(c, p, q, 3.7, 90, "grip", SKIN[1]) for p, q in ((X - 40, Y + 10), (X + 40, Y + 10))]
    plant(c, 716, 470, 120)
    c.rrect(60, 60, 420, 150, WHITE, r=45, **F)
    c.text((98, 104), "–", 50, color=NAVY)
    c.text((384, 106), "+", 46, color=GREY)
    seg(c, 136, 105, 344, 105, "#dbe2f0", 14)
    seg(c, 136, 105, 152, 105, ORANGE, 14)
    c.oval(156, 105, 21, 21, ORANGE, **F)
    c.oval(156, 105, 9, 9, WHITE, **F)
    f = None
    sparkles(c, [(120, 300), (400, 250)], "#f2d9a8", 16)
