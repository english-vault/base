"""Cảnh vẽ cho Part 3/2026/assets (9 cảnh)."""
from common import *


# contemporary flair = phong cách đương đại
@s("Part 3/2026/assets/vocabulary-contemporary-flair.webp")
def _(c):
    full(c, "#f3ede2", "#d9c3a5", 470)
    [(c.rrect(x - 26, 60, x + 26, 470, "#e6dccb", r=2, **F), c.rrect(x - 40, 40, x + 40, 66, "#d8ccb6", r=4, **F), c.rrect(x - 40, 452, x + 40, 474, "#d8ccb6", r=4, **F), [seg(c, x + d, 72, x + d, 450, "#d8ccb6", 5) for d in (-12, 0, 12)]) for x in (70, 730)]
    frame(c, 400, 190, 260, 190, DARK, None)
    c.poly(rect_pts(284, 104, 516, 276), "#fdf3e6", **F)
    c.oval(360, 180, 48, 48, RED, **F)
    c.poly([(400, 250), (470, 130), (500, 250)], BLUE, **F)
    c.stroke([(300, 240), (380, 210), (440, 160), (500, 150)], YELLOW, w=12, smooth=True)
    for x, y, col in ((190, 180, YELLOW), (610, 160, TEAL)):
        seg(c, x, -5, x, y - 40, DARK, 4)
        c.poly(ellipse_pts(x, y, 56, 50, 24, 180, 360), col, **F)
        c.oval(x, y + 4, 12, 10, "#fff1c4", **F)
    c.rrect(230, 430, 570, 490, PURPLE, r=26, **F)
    c.rrect(230, 370, 330, 480, PURPLE, r=26, **F)
    [seg(c, x, 490, x + d, 540, GOLD, 8) for x, d in ((260, -10), (540, 10))]
    c.oval(500, 420, 30, 26, YELLOW, **F)
    c.oval(400, 575, 80, 18, GOLD, **F)
    plant(c, 640, 560, 160)
    who(c, "ivy", 160, 580, 330, "hip", "upopen", "happy", look=.8, jacket=NAVY, skirt=NAVY)


# inspiration = cảm hứng
@s("Part 3/2026/assets/vocabulary-inspiration.webp")
def _(c):
    outdoor(c, 420, sun_=None)
    [flower(c, x, 470 + (i % 2) * 20, 130 + (i % 3) * 20, col) for i, (x, col) in enumerate(((90, RED), (170, YELLOW), (250, PINK), (330, PURPLE)))]
    for x, y, col in ((230, 180, ORANGE), (330, 260, BLUE)):
        [c.oval(x + k * 20, y + d, 20, 24 if d < 0 else 16, col, **F) for k in (-1, 1) for d in (-10, 14)]
        seg(c, x, y - 22, x, y + 26, DARK, 6)
    f = who(c, "fay", 480, 580, 420, (19, 14, "grip"), (9, 14, "grip"), "happy", look=-.8)
    x, y = f["hands"][0]
    with turn(c, x - 40, y - 20, -8):
        box_(c, x - 110, y - 90, x + 20, y + 60, WHITE, 6)
    X = x - 48
    Y = y - 60
    c.poly([(X - 16, Y - 10), (X + 16, Y - 10), (X + 14, Y + 24), (X + 40, Y + 88), (X - 40, Y + 88), (X - 14, Y + 24)], PINK, **F)
    [c.oval(X + a, Y + b, 7, 7, col, **F) for a, b, col in ((-16, 60, YELLOW), (10, 70, RED), (-4, 40, WHITE))]
    c.poly([(660, 240), (720, 240), (716, 310), (780, 520), (600, 520), (664, 310)], PINK, **F)
    seg(c, 690, 520, 690, 570, DARK, 10)
    c.oval(690, 574, 50, 10, DARK, **F)
    c.oval(690, 214, 18, 20, "#e9d2b8", **F)
    for x, y, col in ((640, 470, RED), (700, 440, YELLOW), (740, 490, PURPLE), (680, 370, RED), (660, 420, PURPLE), (720, 380, YELLOW)):
        [c.oval(x + 9 * math.cos(math.radians(a)), y + 9 * math.sin(math.radians(a)), 7, 7, col, **F) for a in range(0, 360, 72)]
        c.oval(x, y, 5, 5, WHITE, **F)
    bulb(c, 560, 90, 36)


# nice touch = chi tiết tinh tế, điểm nhấn đẹp
@s("Part 3/2026/assets/vocabulary-nice-touch.webp")
def _(c):
    blob(c, "#fdeef3")
    box(c, 420, 560, 330, 170, open_=True)
    c.poly(rect_pts(290, 380, 550, 396), "#f7dce6", **F)
    shirt(c, 440, 340, 150, BLUE)
    with turn(c, 250, 250, -10):
        box_(c, 130, 160, 360, 330, "#fffaf0", 8, "#e9cfa8", 4)
    c.text((236, 220), "Thank you,", 38, color=RED, angle=10, face="hand")
    c.text((250, 274), "Anna!", 42, color=RED, angle=10, face="hand")
    heart(c, 340, 290, 18)
    flower(c, 560, 400, 150, PINK)
    flower(c, 600, 420, 120, YELLOW)
    who(c, "cy", 690, 700, 520, "chest", "chest", "love", look=-.8)
    [heart(c, x, y, r) for x, y, r in ((560, 110, 22), (610, 70, 14), (760, 120, 16))]


# doubt = sự nghi ngờ
@s("Part 3/2026/assets/vocabulary-doubt.webp")
def _(c):
    blob(c)
    f = who(c, "gus", 210, 700, 520, "chin", (17, 4, "grip"), "confused", look=.9)
    x, y = f["hands"][1]
    mag(c, x + 60, y - 56, 60, 135)
    X, Y = x + 62, y - 58
    g = who(c, "leo", 640, 700, 520, (25, -1, "open", 190), "hip", "cool", look=-.9, top="#59607e", jacket=DARK, hat_="tophat")
    a, b = g["hands"][0]
    c.oval(a - 10, b - 44, 40, 40, GOLD, **F)
    c.oval(a - 10, b - 44, 28, 28, WHITE, **F)
    seg(c, a - 10, b - 44, a - 10, b - 62, DARK, 4)
    seg(c, a - 10, b - 44, a + 2, b - 38, DARK, 4)
    tag(c, 420, 420, "100% GOLD", GOLD, 30)
    qm(c, 300, 90, 90, RED, 12)
    qm(c, 120, 100, 60, ORANGE, -14)


# partial = một phần, không hoàn chỉnh
@s("Part 3/2026/assets/vocabulary-partial.webp")
def _(c):
    blob(c, "#e4f5ea")
    who(c, "jo", 160, 566, 430, "hip", (24, 6, "open"), "happy", look=.8)
    f = behind(c, "eva", 620, 410, 420, (22, 6, "open"), "front", "smile", look=-.8, role="clerk")
    desk(c, 480, 410, 790)
    x, y = f["hands"][0]
    bill(c, x - 40, y - 20, 110, 10)
    bill(c, x - 44, y - 30, 110, -8)
    for i in range(5):
        a = 236 + i * 62
        if i < 2:
            bill(c, a + 20, 170, 70, 90)
        else:
            c.stroke(rr(a + 1, 134, a + 39, 206, 4), "#9fb2cf", w=4, closed=True)
    c.text((320, 74), "$40", 64, color=GREEN)
    c.text((450, 82), "/ $100", 40, color=STEEL)


# as opposed to = thay vì, trái ngược với, so với
@s("Part 3/2026/assets/vocabulary-as-opposed-to.webp")
def _(c):
    split(c, "#e4f5ea", "#eceef3")
    c.poly(rect_pts(-5, 440, 396, 605), "#a9d9a0", **F)
    rails(c, 510)
    train(c, 90, 500, 392, GREEN)
    who(c, "cy", 120, 590, 300, "cheer", "hip", "happy", look=.5)
    okc(c, 80, 80, 44)
    sun(c, 310, 100, 34)
    c.poly(rect_pts(404, 330, 805, 605), "#8b93ad", **F)
    for i, (x, y, w, col) in enumerate(((470, 390, 100, RED), (590, 390, 100, YELLOW), (710, 390, 100, BLUE), (480, 480, 140, PURPLE), (650, 480, 140, ORANGE), (790, 480, 140, TEAL), (560, 585, 180, RED), (760, 585, 180, GREEN))):
        car(c, x, y, w, col)
    [cloud(c, x, y, .5, "#b4bacb") for x, y in ((470, 260), (600, 240), (730, 270))]
    noc(c, 720, 80, 44)
    vs(c, 400, 200, 34)


# I recommend taking the terminal bypass = Tôi khuyên bạn nên đi theo đường vòng sân bay/nhà ga
@s("Part 3/2026/assets/vocabulary-i-recommend-taking-the-terminal-bypass.webp")
def _(c):
    full(c, "#cfe8c2")
    c.stroke([(-10, 470), (560, 470)], "#7d84a0", w=74)
    c.stroke([(60, 470), (140, 440), (220, 200), (420, 130), (640, 170), (690, 330)], WHITE, w=66, smooth=True)
    c.stroke([(60, 470), (140, 440), (220, 200), (420, 130), (640, 170), (690, 330)], "#7d84a0", w=56, smooth=True)
    leader(c, [(110, 456), (150, 420), (226, 204), (420, 132), (640, 172), (686, 300)], GREEN, w=13, head=40)
    for i, x in enumerate((180, 270, 360, 450, 540)):
        c.rrect(x - 36, 452, x + 36, 492, (RED, YELLOW, BLUE, ORANGE, PURPLE)[i], r=12, **F)
        c.rrect(x - 16, 458, x + 12, 486, GLASS, r=5, **F)
    c.poly(rect_pts(600, 380, 790, 520), "#eef3fb", **F)
    c.shape([(590, 384), (640, 350), (740, 350), (800, 384)], BLUE, **F)
    [c.rrect(612 + i * 44, 420, 646 + i * 44, 500, GLASS, r=4, **F) for i in range(4)]
    plane(c, 700, 560, 150, -8)
    who(c, "jo", 90, 340, 260, "down", "point", "smile", look=.8)
    c.text((360, 545), "TRAFFIC JAM", 34, color=RED)
    c.rrect(330, 200, 530, 252, GREEN, r=8, **F)
    c.text((430, 226), "5 MIN", 36, color=WHITE)


# be down to = do, nhờ vào; tùy (ai) quyết định
@s("Part 3/2026/assets/vocabulary-be-down-to.webp")
def _(c):
    blob(c, "#fff3d6")
    ground(c, 400, 574, 360)
    trophy(c, 210, 300, 190)
    curve(c, (590, 180), (310, 130), 80, ORANGE, 12, 36)
    for n, x, l, r, a in (("max", 350, (12, 14, "grip"), "down", dict(role="worker")), ("eva", 470, "down", "hip", dict(role="clerk")), ("jo", 590, "down", "thumb", dict(role="chef")), ("nan", 710, "down", "down", dict(role="cleaner"))):
        who(c, n, x, 566, 350, l, r, "happy", look=-.6, **a)
    who(c, "hal", 180, 566, 250, "hip", "point", "happy", look=.9, role="suit")


# All proceeds go toward something = Tất cả số tiền thu được sẽ dành cho việc gì đó
@s("Part 3/2026/assets/vocabulary-all-proceeds-go-toward-something.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 360)
    behind(c, "nan", 170, 420, 300, "wave", "down", "happy", look=.5)
    c.poly(rect_pts(40, 420, 300, 566), YELLOW, **F)
    awning(c, 30, 310, 200, 46, RED)
    seg(c, 44, 200, 44, 420, BROWN, 9)
    seg(c, 296, 200, 296, 420, BROWN, 9)
    cake(c, 90, 420, 70, 0)
    cookie(c, 250, 406, 16)
    c.text((170, 490), "BAKE SALE", 36, color=RED)
    c.rrect(200, 340, 270, 420, "#dcecf8", r=10, **F)
    [coin(c, 214 + (i % 3) * 20, 408 - (i // 3) * 16, 9) for i in range(9)]
    leader(c, [(350, 330), (470, 330)], GREEN, w=16, head=42)
    coin(c, 380, 270, 24)
    coin(c, 430, 250, 24)
    coin(c, 400, 390, 24)
    c.poly(rect_pts(520, 280, 780, 566), "#fbe3bd", **F)
    c.poly([(500, 286), (650, 170), (800, 286)], BLUE, **F)
    c.rrect(550, 300, 750, 344, NAVY, r=6, **F)
    c.text((650, 323), "LIBRARY", 32, color=WHITE)
    shelf(c, 540, 370, 620, 500, 2)
    shelf(c, 680, 370, 760, 500, 2)
    c.rrect(630, 420, 670, 566, BROWN, r=4, **F)
    who(c, "girl", 590, 590, 170, (3, 16, "grip"), (3, 16, "grip"), "happy")
    book(c, 590, 520, 40, 30, RED)
