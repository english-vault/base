"""Cảnh vẽ cho Part 6/assets (40 cảnh)."""
from common import *


# authentic = chính gốc, đích thực
@s("Part 6/assets/vocabulary-authentically.webp")
def _(c):
    full(c, "#fdeec9", "#c98a4e", 440)
    [(c.oval(x, 80, 34, 30, RED, **F), seg(c, x, 0, x, 52, GOLD, 4), seg(c, x, 110, x, 134, GOLD, 5)) for x in (90, 710)]
    f = behind(c, "ivy", 270, 410, 440, "hip", (21, 4, "open"), "happy", look=.5, top="#c0392b")
    X, Y = f["top"]
    c.poly([(X, Y - 46), (X + 92, Y + 34), (X - 92, Y + 34)], "#ead7a4", **F)
    [c.line([(X, Y - 46), (X + d, Y + 34)], "#cdb478", w=3, smooth=False) for d in (-60, -30, 0, 30, 60)]
    desk(c, 60, 410, 740, WOOD)
    bowl(c, 530, 410, 220, BLUE)
    c.oval(530, 320, 104, 24, "#e8b877", **F)
    [c.stroke([(450 + i * 18, 322), (462 + i * 18, 308), (476 + i * 18, 326)], "#fff6e0", w=7, smooth=True) for i in range(8)]
    [c.oval(x, y, 18, 9, "#a8604a", **F) for x, y in ((490, 316), (570, 326))]
    [leaf(c, x, y, 24, a, GREEN) for x, y, a in ((520, 322, -30), (550, 310, 20), (600, 320, -60))]
    steam(c, 530, 290, 50)
    [seg(c, 610 + i * 12, 330, 690 + i * 12, 240, BROWN, 6) for i in range(2)]
    burst(c, 560, 140, 70, "100%", RED, size=40)
    [c.oval(110 + i * 30, 398, 14, 12, col, **F) for i, col in enumerate((RED, GREEN, RED))]


# spree = một đợt (mua sắm, tiêu xài) thả ga
@s("Part 6/assets/vocabulary-spree.webp")
def _(c):
    full(c, "#fdeef3", "#d9c3d0", 500)
    shop(c, 130, 505, 220, 330, "#fbe3bd", "SHOES", BLUE)
    shop(c, 670, 505, 220, 330, "#fbe3bd", "FASHION", RED)
    confetti(c, 260, 540, 20, 180, 30)
    f = who(c, "eva", 400, 588, 450, (18, -4, "fist"), (18, -4, "fist"), "laugh", look=0, legs="walk", top=PINK, skirt=RED, glasses=True)
    for k, (x, y) in zip((-1, 1), f["hands"]):
        bag(c, x + k * 26, y + 150, 96, 120, (TEAL, YELLOW)[k > 0])
        bag(c, x - k * 22, y + 118, 74, 92, (PURPLE, ORANGE)[k > 0])
        bag(c, x + k * 4, y + 176, 70, 86, (GREEN, BLUE)[k > 0])
    box(c, 210, 590, 90, 60, RED)
    box(c, 210, 530, 76, 50, YELLOW)
    gift(c, 610, 590, 90, PURPLE)


# serve = phục vụ; làm việc cho, có tác dụng
@s("Part 6/assets/vocabulary-serve.webp")
def _(c):
    outdoor(c, 460, sun_=(80, 80), clouds=((250, 60, .7),))
    hall(c, 400, 490, 660, sign=None)
    c.rrect(320, 132, 480, 190, NAVY, r=8, **F)
    c.text((400, 162), "BANK", 46, color=WHITE)
    medal(c, 700, 110, 50, GOLD, "50")
    f = who(c, "ivy", 400, 588, 380, (18, 8, "open"), (18, 8, "open"), "happy", look=0, role="lady", lanyard=GOLD)
    who(c, "pop", 110, 588, 360, "wave", "down", "happy", look=.8, role="farmer")
    who(c, "nan", 230, 588, 340, "down", (11, 4, "open"), "happy", look=.8)
    who(c, "max", 590, 588, 370, (11, 2, "open"), "down", "happy", look=-.8, role="worker")
    who(c, "girl", 700, 588, 240, "wave", "wave", "laugh", look=-.8)


# from the outset = Ngay từ đầu
@s("Part 6/assets/vocabulary-from-the-outset.webp")
def _(c):
    blob(c)
    c.rrect(60, 470, 740, 500, "#d3dbea", r=14, **F)
    c.rrect(60, 470, 200, 500, GREEN, r=14, **F)
    c.oval(130, 485, 40, 40, GREEN, **F)
    c.text((130, 487), "1", 44, color=WHITE)
    [(c.oval(x, 485, 28, 28, "#aab4cc", **F), c.text((x, 487), str(i + 2), 32, color=WHITE)) for i, x in enumerate((280, 420, 560, 700))]
    flag(c, 130, 446, 150, GREEN)
    f = who(c, "ivy", 270, 440, 360, "point", "cheer", "happy", look=-.6, role="lady")
    star(c, 130, 200, 70)
    marks(c, 130, 200, -90, 84, 112, 7, 34, ORANGE, 8)
    [who(c, n, x, 440, 230, "cheer", "clap" if i else "cheer", "surprised" if i == 1 else "laugh", look=-.8) for i, (n, x) in enumerate((("gus", 480), ("di", 590), ("jo", 700)))]


# quote = báo giá; trích dẫn
@s("Part 6/assets/vocabulary-quote.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((110, 60, .8),))
    house(c, 640, 520, 270, "#fbe3bd", "#a9b4c9")
    ladder(c, 760, 520, 260, 46, -16)
    f = who(c, "max", 150, 588, 420, "hip", (20, -2, "grip"), "happy", look=.8, role="worker")
    c.rrect(250, 50, 500, 430, WHITE, r=6, **F)
    c.stroke(rr(250, 50, 500, 430, 6), LINE, w=4, closed=True)
    c.rrect(250, 50, 500, 112, BLUE, r=6, **F)
    house(c, 290, 104, 46, WHITE, YELLOW, False)
    c.text((400, 82), "NEW ROOF", 30, color=WHITE)
    [(c.text((272, 156 + i * 46), a, 28, color=NAVY, anchor="lm"), c.text((478, 156 + i * 46), b, 28, color=NAVY, anchor="rm")) for i, (a, b) in enumerate((("Tiles", "$900"), ("Labor", "$600"), ("Paint", "$200")))]
    seg(c, 270, 290, 480, 290, NAVY, 4)
    c.text((272, 330), "TOTAL", 28, color=RED, anchor="lm")
    c.text((478, 330), "$1,700", 32, color=RED, anchor="rm")
    stampmark(c, 380, 386, "FREE", GREEN, -6, 30)
    who(c, "di", 560, 588, 380, "chin", "hip", "think", look=-.8)


# capable = có khả năng, có năng lực
@s("Part 6/assets/vocabulary-capable.webp")
def _(c):
    room(c, "#eef0fb")
    [sheet(c, x, y, 70, 90, a, 4) for x, y, a in ((560, 90, 14), (640, 170, 30), (700, 80, -12), (500, 170, -20), (610, 270, 8), (720, 260, 24))]
    printer(c, 420, 500, 260, "#c3cee6")
    c.rrect(280, 500, 560, 526, WOOD, r=5, **F)
    [seg(c, x, 526, x, 585, BROWN, 14) for x in (300, 540)]
    gauge(c, 400, 220, 84, .97)
    c.text((400, 262), "100 / MIN", 34, color=NAVY)
    speed(c, 460, 60, 3, 50, 26)
    f = who(c, "gus", 150, 585, 420, "cheek", "point", "surprised", look=.8, role="suit")
    pile(c, 680, 585, 16, 130)


# do not keep them in suspense = đừng khiến họ hồi hộp
@s("Part 6/assets/vocabulary-do-not-keep-them-in-suspense.webp")
def _(c):
    split(c, "#fdeae6", "#e4f5ea")
    for X, ok in ((0, 0), (400, 1)):
        f = who(c, "ivy", X + 90, 588, 330, "hip", (22, 6, "grip") if not ok else (17, -14, "open"), "smile" if not ok else "happy", look=.8, role="lady")
        c.rrect(X + 160, 380, X + 270, 410, WOOD, r=5, **F)
        seg(c, X + 215, 410, X + 215, 588, WOOD, 22)
        if ok:
            trophy(c, X + 215, 382, 110)
            marks(c, X + 222, 316, -72, 84, 110, 4, 34, ORANGE, 7)
        else:
            c.shape([(X + 150, 388), (X + 160, 290), (X + 190, 262), (X + 240, 262), (X + 270, 290), (X + 280, 388)], PURPLE, **F)
            c.text((X + 216, 330), "?", 80, color=WHITE)
        g = [behind(c, n, X + x - 14, 612, 230, l, r, m, look=-.8) for n, x, l, r, m in ((("gus", 290, "chin", "front", "worried"), ("jo", 360, "head", "head", "worried")) if not ok else (("gus", 290, "clap", "clap", "happy"), ("jo", 350, "front", "cheer", "laugh")))]
        if not ok:
            [drops(c, q, 1) for q in g]
            hourglass(c, X + 330, 200, 90, .3)
        (okc if ok else noc)(c, X + 200, 90, 46)


# destined = được định sẵn, định đoạt từ trước
@s("Part 6/assets/vocabulary-destined.webp")
def _(c):
    full(c, "#2b3263")
    r = random.Random(3)
    [c.oval(r.randrange(10, 790), r.randrange(10, 420), 3, 3, "#fff4cf", **F) for _ in range(40)]
    c.shape([(-10, 605), (-10, 500), (200, 470), (420, 440), (640, 400), (810, 390), (810, 605)], "#3c4a86", **F)
    c.stroke([(90, 560), (260, 520), (400, 500), (520, 430), (640, 380)], YELLOW, w=9, smooth=True)
    [star(c, x, y, k) for x, y, k in ((90, 420, 16), (200, 340, 18), (320, 280, 20), (440, 200, 22), (540, 150, 26))]
    c.stroke([(90, 420), (200, 340), (320, 280), (440, 200), (540, 150), (640, 110)], "#fff4cf", w=4)
    c.glow(660, 220, 150, "#ffe08a", .7)
    podium(c, 660, 390, 230, (60, 100, 40))
    trophy(c, 660, 290, 150)
    g = box(c, 130, 560, 110, 90)
    cute(c, 130, 520, 26)
    limbs(c, 130, 560, 90, 50, True, WHITE)


# comedian = diễn viên hài
@s("Part 6/assets/vocabulary-comedian.webp")
def _(c):
    full(c, "#4a2f3f")
    bricks(c, -5, -5, 805, 430, "#a8574a")
    c.poly([(330, -5), (470, -5), (620, 500), (180, 500)], "#e0a083", **F)
    c.poly(rect_pts(-5, 430, 805, 605), "#5a4470", **F)
    c.oval(400, 470, 210, 34, "#8f7aa8", **F)
    f = who(c, "max", 400, 476, 380, (11, -7, "grip"), "shrug", "laugh", look=.2, top=YELLOW, glasses=True, tie=RED)
    x, y = f["hands"][0]
    mic(c, x + 6, y - 18, 56, 24)
    stool(c, 560, 476, 70, 110, RED)
    glass(c, 560, 368, 40, .7, "#cfeefb")
    [c.text((x, y), "HA!", k, color=col, angle=a) for x, y, k, col, a in ((120, 330, 54, YELLOW, 12), (240, 240, 40, WHITE, -8), (680, 300, 54, YELLOW, -12), (590, 200, 40, WHITE, 10))]
    [behind(c, n, x, 612, 190, l, r, "laugh", look=(400 - x) / 300) for n, x, l, r in (("di", 80, "front", "cheer"), ("jo", 190, "clap", "clap"), ("nan", 300, "cheek", "front"), ("gus", 500, "front", "cheek"), ("cy", 610, "clap", "clap"), ("bo", 720, "cheer", "front"))]


# however we can = bằng mọi cách có thể
@s("Part 6/assets/vocabulary-howeverwecan.webp")
def _(c):
    blob(c)
    f = who(c, "nan", 400, 584, 310, "chest", "chest", "happy", look=0)
    for (x, y), n, col, g in (((140, 150), "ivy", BLUE, lambda x, y: deskphone(c, x, y + 20, 56)), ((400, 110), "bo", ORANGE, lambda x, y: toolbox(c, x, y + 20, 56)), ((660, 150), "jo", GREEN, lambda x, y: van(c, x, y + 20, 64, BLUE)), ((130, 440), "leo", PURPLE, lambda x, y: laptop(c, x, y + 18, 60)), ((670, 440), "eva", RED, lambda x, y: gift(c, x, y + 22, 44, TEAL))):
        bust(c, n, x, y, 70, "happy", tint(col, .6))
        c.stroke(ellipse_pts(x, y, 70, 70, 40), col, w=7, closed=True)
        X = x + (52 if x <= 400 else -52)
        c.oval(X, y + 50, 42, 42, WHITE, **F)
        c.stroke(ellipse_pts(X, y + 50, 42, 42, 40), col, w=4, closed=True)
        g(X, y + 50)
        dx, dy = 400 - x, 400 - y
        L = math.hypot(dx, dy)
        p = (118, 118) if x != 400 else (84, 142)
        leader(c, [(x + dx / L * p[0], y + dy / L * p[0]), (400 - dx / L * p[1], 400 - dy / L * p[1])], col, w=9, head=26)


# before long = Chẳng bao lâu sau
@s("Part 6/assets/vocabulary-before-long.webp")
def _(c):
    full(c, SKY, GRASS, 330)
    [cloud(c, x, y, k) for x, y, k in ((120, 70, .9), (330, 50, .7))]
    c.poly([(360, 330), (400, 330), (560, 605), (40, 605)], "#c9b79a", **F)
    [seg(c, 380 - (i * 34 + 20), 350 + i * i * 9 + i * 14, 380 + (i * 26 + 20), 350 + i * i * 9 + i * 14, BROWN, 5 + i * 1.6) for i in range(5)]
    [seg(c, x0, 330, x1, 605, STEEL, 6) for x0, x1 in ((368, 130), (392, 470))]
    c.rrect(336, 246, 424, 338, GREEN, r=16, **F)
    c.rrect(348, 258, 412, 292, "#dff1fb", r=6, **F)
    [c.oval(x, 314, 8, 8, YELLOW, **F) for x in (352, 408)]
    c.rrect(370, 304, 390, 322, WHITE, r=3, **F)
    [marks(c, 380, 290, a, 60, 84, 3, 26, WHITE, 6) for a in (180, 0)]
    c.poly([(470, 420), (805, 420), (805, 605), (600, 605)], "#d3dbea", **F)
    c.poly([(470, 420), (490, 420), (624, 605), (600, 605)], YELLOW, **F)
    f = who(c, "di", 700, 580, 370, "wave", "down", "happy", look=-.8)
    luggage(c, 616, 560, 100, RED)
    c.rrect(520, 40, 760, 150, "#141a40", r=10, **F)
    clock_(c, 574, 95, 38, 9, 58)
    c.text((680, 95), "2 min", 44, color="#ffd34d")


# finest = tốt nhất, xuất sắc nhất, hảo hạng
@s("Part 6/assets/vocabulary-finest.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e")
    f = who(c, "an", 230, 588, 430, (12, 4, "grip"), (22, -6, "grip"), "happy", look=.8, role="chef")
    x, y = f["hands"][1]
    X, Y = x + 40, y - 46
    c.glow(X, Y, 120, "#ffe08a", .9)
    apple(c, X, Y, 44, RED)
    marks(c, X, Y, -90, 66, 92, 7, 40, GOLD, 7)
    crown = [(X - 30, Y - 78), (X - 34, Y - 116), (X - 14, Y - 98), (X, Y - 124), (X + 14, Y - 98), (X + 34, Y - 116), (X + 30, Y - 78)]
    c.poly(crown, GOLD, **F)
    desk(c, 420, 430, 780, WOOD, 590)
    bowl(c, 540, 428, 130, WHITE)
    [apple(c, a, b, 20, RED) for a, b in ((510, 366), (545, 356), (576, 368))]
    c.rrect(630, 340, 700, 430, "#f3e4c8", r=10, **F)
    c.text((665, 390), "A+", 34, color=RED)
    [egg(c, a, 412, 15) for a in (724, 752)]
    trash(c, 90, 590, 120, paper=False)
    [apple(c, a, b, 15, "#9a8a5a") for a, b in ((74, 462), (106, 464))]
    stars(c, 640, 120, 5, 22, 48)


# preferable = đáng được ưu tiên
@s("Part 6/assets/vocabulary-preferable.webp")
def _(c):
    split(c, "#fff0c9", "#36407f")
    sun(c, 200, 110, 50)
    moon(c, 620, 100, 42)
    [star(c, x, y, 7, "#fff4cf") for x, y in ((520, 60), (720, 160), (480, 170), (750, 60))]
    clock_(c, 200, 260, 58, 9, 0)
    clock_(c, 600, 260, 58, 8, 0)
    [behind(c, n, x, 540, 270, l, r, m, look=k) for n, x, l, r, m, k in (("ivy", 130, "wave", "front", "happy", .6), ("jo", 270, "front", "thumb", "happy", -.6), ("ivy", 530, "cheek", "front", "tired", .6), ("jo", 670, "front", "head", "tired", -.6))]
    desk(c, 60, 530, 340, WOOD, 595)
    desk(c, 460, 530, 740, WOOD, 595)
    [mug(c, x, 530, 34, RED) for x in (200,)]
    zzz(c, 706, 300, 26, WHITE)
    c.stroke(rr(10, 10, 388, 592, 18), GREEN, w=14, closed=True)
    okc(c, 350, 60, 40)


# beautiful setting = Bối cảnh đẹp, khung cảnh đẹp
@s("Part 6/assets/vocabulary-beautiful-setting.webp")
def _(c):
    full(c, "#ffe3cf", "#8cc7e6", 330)
    sun(c, 400, 230, 50, "#ffb54d")
    [mountain(c, x, 332, w, h, col) for x, w, h, col in ((130, 360, 220, "#a9b0d3"), (660, 420, 250, "#9aa3cb"))]
    [c.stroke([(x, y), (x + 60, y)], "#cfeaf7", w=5) for x, y in ((90, 370), (250, 400), (560, 370), (680, 410), (400, 360))]
    c.shape([(-10, 605), (-10, 470), (250, 446), (560, 446), (810, 470), (810, 605)], GRASS, **F)
    c.poly([(350, 450), (450, 450), (520, 605), (280, 605)], WHITE, **F)
    c.stroke([(290, 520), (290, 260), (340, 180), (400, 160), (460, 180), (510, 260), (510, 520)], WHITE, w=16, smooth=True)
    r = random.Random(5)
    [(c.oval(x + r.randrange(-12, 13), y + r.randrange(-12, 13), 14, 14, (PINK, RED, WHITE, PURPLE)[i % 4], **F), leaf(c, x, y, 18, r.randrange(360))) for i, (x, y) in enumerate(((290, 330), (292, 270), (312, 220), (340, 190), (370, 168), (400, 160), (430, 168), (460, 190), (488, 220), (508, 270), (510, 330)))]
    who(c, "an", 365, 560, 250, "down", (6, 8, "grip"), "happy", look=.8, role="suit", jacket=DARK)
    f = who(c, "di", 438, 560, 235, (6, 8, "grip"), "down", "happy", look=-.8, top=WHITE, skirt=WHITE)
    [chair(c, x, y, 50, WHITE, d) for x, y, d in ((160, 540, 1), (90, 560, 1), (640, 540, -1), (710, 560, -1))]
    [flower(c, x, 598, 60, col) for x, col in ((40, RED), (210, PINK), (590, PINK), (760, RED))]


# forthcoming = sắp tới; sẵn lòng cung cấp (thông tin)
@s("Part 6/assets/vocabulary-forthcoming.webp")
def _(c):
    blob(c)
    for i in range(5):
        x = 90 + i * 155
        on = i == 3
        c.rrect(x - 62, 90 - on * 20, x + 62, 230 + on * 10, WHITE, r=10, **F)
        c.stroke(rr(x - 62, 90 - on * 20, x + 62, 230 + on * 10, 10), RED if on else LINE, w=8 if on else 4, closed=True)
        c.rrect(x - 62, 90 - on * 20, x + 62, 128 - on * 10, RED if on else "#c3cade", r=8, **F)
        c.text((x, 182), str(12 + i), 60, color=RED if on else STEEL)
    ring(c, 90, 182, 44, 40, BLUE, 6)
    leader(c, [(90, 262), (230, 320), (400, 332), (522, 324), (556, 270)], ORANGE, w=11, head=32, dashed=True)
    f = who(c, "ivy", 130, 588, 250, "hip", "point", "happy", look=.8, role="lady")
    board(c, 380, 370, 700, 580, "#fff0c9", GOLD)
    mic(c, 440, 470, 90, 20)
    c.text((585, 440), "LIVE", 46, color=RED)
    c.text((585, 500), "SOON", 48, color=RED)


# The details will be forthcoming = Chi tiết sẽ có sau
@s("Part 6/assets/vocabulary-the-details-will-be-forthcoming.webp")
def _(c):
    room(c, "#eef0fb")
    c.rrect(280, 50, 580, 440, WHITE, r=10, **F)
    c.stroke(rr(280, 50, 580, 440, 10), LINE, w=4, closed=True)
    c.rrect(280, 50, 580, 116, BLUE, r=10, **F)
    c.text((430, 84), "BIG EVENT!", 40, color=WHITE)
    for i, (g, y) in enumerate(((lambda x, y: cal(c, x, y, 54, 50, {4: "o"}, cols=4, rows=3), 170), (lambda x, y: clock_(c, x, y, 28), 260), (lambda x, y: pin(c, x, y + 30, 60), 350))):
        g(330, y)
        c.rrect(384, y - 26, 550, y + 26, "#eef1f8", r=10, **F)
        [c.oval(430 + k * 36, y, 7, 7, STEEL, **F) for k in range(3)]
    f = who(c, "ivy", 150, 585, 410, "hip", "point", "smile", look=.8, role="lady")
    env(c, 700, 150, 130, 8, seal=RED)
    curve(c, (700, 220), (600, 300), 34, ORANGE, 11, 32)
    hourglass(c, 690, 500, 150, .45)


# prove = chứng minh
@s("Part 6/assets/vocabulary-prove.webp")
def _(c):
    room(c, "#e6f1f6")
    c.rrect(260, 440, 760, 470, WOOD, r=6, **F)
    [seg(c, x, 470, x, 585, tint(WOOD, .15), 16) for x in (290, 730)]
    plant(c, 360, 440, 110, "#b9ab5a", n=3)
    plant(c, 630, 440, 330, GREEN, n=7)
    bottle(c, 500, 440, 100, PURPLE)
    noc(c, 360, 280, 30)
    okc(c, 730, 130, 46)
    f = who(c, "fay", 140, 585, 420, (12, 4, "grip"), "point", "happy", look=.8, role="doctor", glasses=True)
    x, y = f["hands"][0]
    clipb(c, x, y, 76, 100, -6, 3, "vvv")
    board(c, 300, 40, 520, 190)
    chart(c, 320, 56, 500, 172, (.15, .3, .55, .95), GREEN, arrow=True)


# accordingly = tương ứng, phù hợp với
@s("Part 6/assets/vocabulary-accordingly.webp")
def _(c):
    split(c, "#cfe0f3", "#fff0c9")
    cloud(c, 150, 80, 1.1)
    [c.oval(30 + (i * 83) % 340, 130 + (i * 57) % 380, 7, 7, WHITE, **F) for i in range(30)]
    c.poly(rect_pts(-5, 540, 396, 605), WHITE, **F)
    sun(c, 640, 90, 50)
    c.poly(rect_pts(404, 540, 805, 605), "#f1d9a0", **F)
    f = who(c, "leo", 200, 570, 400, "down", "wave", "happy", look=.3, coat=RED, hat_=None)
    u = f["u"]
    hx, hy = f["head"][0], f["hy"]
    c.shape([(200 - 10 * u, f["top"][1] + 4 * u), (200 - 9 * u, f["top"][1] - 5 * u), (200, f["top"][1] - 9 * u), (200 + 9 * u, f["top"][1] - 5 * u), (200 + 10 * u, f["top"][1] + 4 * u)], BLUE, **F)
    c.oval(200, f["top"][1] - 10 * u, 4 * u, 4 * u, WHITE, **F)
    c.rrect(200 - 11 * u, f["top"][1] + 1 * u, 200 + 11 * u, f["top"][1] + 6.5 * u, WHITE, r=8, **F)
    c.rrect(200 - 8 * u, f["sy"] - 5 * u, 200 + 8 * u, f["sy"] + 1 * u, YELLOW, r=8, **F)
    c.rrect(200 + 1 * u, f["sy"] - 2 * u, 200 + 7 * u, f["sy"] + 14 * u, YELLOW, r=5, **F)
    palm(c, 740, 560, 260)
    who(c, "leo", 570, 570, 400, "wave", "hip", "happy", look=-.3, top=TEAL, sleeves="short", hat_="straw", bottom=ORANGE)


# conform = tuân theo; phù hợp với
@s("Part 6/assets/vocabulary-conform.webp")
def _(c):
    room(c, "#eef4f8")
    c.rrect(40, 430, 760, 470, DARK, r=20, **F)
    [c.oval(80 + i * 92, 450, 13, 13, STEEL, **F) for i in range(8)]
    c.poly([(330, 140), (520, 140), (520, 430), (490, 430), (490, 230), (360, 230), (360, 430), (330, 430)], BLUE, **F)
    c.text((425, 186), "SAFETY", 38, color=WHITE)
    [box(c, x, 430, 96, 96) for x in (110, 230, 425, 600, 710)]
    [okc(c, x, 300, 26) for x in (600, 710)]
    leader(c, [(150, 280), (290, 280)], ORANGE, w=11, head=32)
    c.shape([(560, 590), (546, 540), (590, 500), (640, 530), (660, 590)], "#d9a566", **F)
    xmark(c, 606, 552, 34, RED)
    f = None


# and as our name suggests = Và đúng như tên gọi của chúng tôi
@s("Part 6/assets/vocabulary-and-as-our-name-suggests.webp")
def _(c):
    outdoor(c, 470, sun_=(80, 80), clouds=((250, 60, .8),))
    shop(c, 440, 500, 420, 300, "#d6f1df", None, GREEN)
    c.rrect(230, 110, 650, 190, "#2f7d52", r=10, **F)
    leaf(c, 250, 172, 56, -50, "#8be0a0")
    c.text((472, 152), "GREEN LEAF", 48, color=WHITE)
    [plant(c, x, 588, h) for x, h in ((330, 150), (440, 130), (550, 160))]
    [plant(c, x, 500, h) for x, h in ((668, 200), (738, 150))]
    f = who(c, "fay", 150, 588, 400, "hip", (16, -16, "point"), "happy", look=.8, top=YELLOW, apron=GREEN)
    [flower(c, x, 590, 90, col) for x, col in ((640, RED), (680, PINK), (730, YELLOW))]


# somehow = bằng cách nào đó
@s("Part 6/assets/vocabulary-somehow.webp")
def _(c):
    outdoor(c, 440, sun_=None, clouds=((420, 50, .8),))
    house(c, 130, 460, 190, "#fbe3bd", BLUE)
    house(c, 660, 460, 210, "#fbe3bd", RED)
    c.oval(130, 250, 34, 34, WHITE, **F)
    c.text((130, 252), "12", 38, color=BLUE)
    c.oval(660, 236, 34, 34, WHITE, **F)
    c.text((660, 238), "98", 38, color=RED)
    c.stroke([(250, 560), (330, 480), (280, 420), (400, 380), (440, 480), (340, 520), (380, 580), (500, 540), (480, 440), (560, 480), (570, 540)], ORANGE, w=9, smooth=True)
    box(c, 600, 574, 124, 92, tape=False)
    c.rrect(550, 504, 650, 548, WHITE, r=4, **F)
    c.text((600, 527), "No. 12", 28, color=NAVY)
    f = who(c, "gus", 726, 590, 300, "head", "hip", "confused", look=-.8)
    qm(c, 494, 300, 100, RED, 10)
    qm(c, 400, 230, 64, ORANGE, -12)
    who(c, "di", 60, 590, 270, "cheek", "shrug", "confused", look=.8)


# especially value = đặc biệt coi trọng
@s("Part 6/assets/vocabulary-especially-value.webp")
def _(c):
    full(c, "#fdeef3")
    c.glow(500, 260, 230, "#ffe08a", .9)
    [who(c, n, x, 480, 210, "down", "down", "smile", look=k, top="#c3cade", bottom="#aab4cc", skin="#dfe3ee", hair="#b3bdd3") for n, x, k in (("leo", 640, -.8), ("cy", 710, -.8), ("bo", 770, -.8))]
    c.rrect(400, 520, 600, 590, GOLD, r=10, **F)
    star(c, 500, 556, 24, WHITE)
    f = who(c, "nan", 500, 520, 340, "chest", "wave", "love", look=-.3)
    g = who(c, "max", 200, 588, 400, "hip", (26, -8, "open"), "happy", look=.8, role="clerk")
    x, y = g["hands"][1]
    heart(c, x + 30, y - 52, 48)
    c.poly([(470, 172), (464, 132), (484, 150), (500, 122), (516, 150), (536, 132), (530, 172)], GOLD, **F)
    [heart(c, a, b, 15) for a, b in ((420, 150), (590, 180))]


# long-term customers = Khách hàng lâu năm
@s("Part 6/assets/vocabulary-long-term-customers.webp")
def _(c):
    blob(c)
    seg(c, 60, 520, 740, 520, "#c3cade", 12)
    for i, (x, yr, hair, st, face) in enumerate(((150, "2006", "#5d3a26", 230, "happy"), (400, "2016", "#8a6a58", 270, "happy"), (650, "2026", "#c9cdd8", 265, "laugh"))):
        shop(c, x + 40, 505, 150, 200, "#fbe3bd", "CAFE", RED)
        f = who(c, "di", x - 76, 514, st, "hip", (10, 6, "grip"), face, look=.6, hair=hair, top=TEAL, glasses=i == 2)
        X, Y = f["hands"][1]
        cup(c, X, Y + 14, 40, RED)
        c.oval(x, 520, 15, 15, ORANGE, **F)
        c.text((x, 562), yr, 36, color=NAVY)
    tag(c, 690, 170, "-10%", GREEN, 40)
    heart(c, 560, 150, 24)
    [leader(c, [(a, 160), (a + 110, 160)], ORANGE, w=9, head=26) for a in (210,)]


# consensus = sự đồng lòng, sự đồng thuận
@s("Part 6/assets/vocabulary-consensus.webp")
def _(c):
    room(c, "#eef0fb")
    P = (("ivy", 130), ("gus", 270), ("cy", 400), ("jo", 530), ("eva", 670))
    [behind(c, n, x, 430, 350, "thumb" if i % 2 else "front", "front" if i % 2 else "thumb", "happy", look=(400 - x) / 300, role=r) for i, ((n, x), r) in enumerate(zip(P, ("lady", "suit", None, None, None)))]
    desk(c, 40, 430, 760, WOOD, 590)
    [(say(c, x, 70, 100, 80, (x, 136)), tick(c, x, 70, 44)) for n, x in P]
    pile(c, 400, 428, 3, 120)


# how much you mean to us = bạn có ý nghĩa với chúng tôi như thế nào
@s("Part 6/assets/vocabulary-how-much-you-mean-to-us.webp")
def _(c):
    room(c, "#fdeef3", "#e3bd92")
    heart(c, 400, 170, 130, "#f7a8b0")
    f = who(c, "ivy", 190, 585, 420, "chest", (22, 2, "grip"), "love", look=.9, role="lady")
    g = who(c, "pop", 610, 585, 420, (22, 2, "open"), "chest", "love", look=-.9)
    x = (f["hands"][1][0] + g["hands"][0][0]) / 2
    y = f["hands"][1][1]
    W = g["hands"][0][0] - f["hands"][1][0]
    gift(c, x, y + 46, W + 14, RED, YELLOW, 88)
    regrip(c, f, 1)
    regrip(c, g, 0)
    c.rrect(330, 110, 470, 210, WHITE, r=6, angle=-4, **F)
    c.text((400, 150), "THANK", 32, color=RED, angle=-4)
    c.text((403, 184), "YOU", 32, color=RED, angle=-4)
    [heart(c, a, b, k) for a, b, k in ((90, 110, 20), (700, 100, 22), (260, 90, 14), (560, 70, 15))]


# be in the process of + V-ing = đang trong quá trình làm gì đó
@s("Part 6/assets/vocabulary-be-in-the-process-of-v-ing.webp")
def _(c):
    blob(c)
    laptop(c, 420, 520, 520)
    c.rrect(196, 216, 644, 250, BLUE, r=3, **F)
    [c.oval(214 + i * 18, 233, 5, 5, WHITE, **F) for i in range(3)]
    c.rrect(210, 266, 400, 380, "#c9dcf5", r=5, **F)
    c.poly([(214, 378), (270, 300), (310, 350), (340, 320), (396, 378)], "#9dbfe8", **F)
    [seg(c, 420, 280 + i * 26, 540 - i * 20, 280 + i * 26, GREY, 9) for i in range(2)]
    c.stroke(rr(420, 330, 630, 380, 5), STEEL, w=4, closed=True)
    [seg(c, 430 + i * 40, 376, 454 + i * 40, 334, YELLOW, 7) for i in range(5)]
    progress(c, 220, 418, 620, .6, 30, GREEN)
    c.text((420, 420), "60%", 24, color=NAVY)
    f = who(c, "max", 90, 585, 330, "hip", (20, -6, "grip"), "happy", look=.8, role="worker")
    x, y = f["hands"][1]
    hammer(c, x, y, 80, 20)
    who(c, "bo", 540, 214, 160, "hip", (12, 10, "grip"), "smile", look=.5, role="worker")
    ladder(c, 700, 580, 330, 50, -12)
    cog(c, 330, 150, 40, ORANGE)
    cog(c, 392, 116, 28, STEEL)
    [c.oval(a, b, r, r, WHITE, **F) for a, b, r in ((330, 150, 13), (392, 116, 9))]


# take over = tiếp quản, nắm quyền điều hành
@s("Part 6/assets/vocabulary-take-over.webp")
def _(c):
    full(c, "#fdf0dc", "#c98a5e", 490)
    shop(c, 400, 494, 460, 390, "#fbe3bd", "BAKERY", RED)
    f = who(c, "pop", 190, 588, 400, "hip", (24, 0, "grip"), "happy", look=.9, apron=GREY)
    x, y = f["hands"][1]
    g = who(c, "eva", 560, 588, 400, (24, -1, "open"), "cheer", "laugh", look=-.9, apron=RED, top=TEAL)
    X, Y = g["hands"][0]
    key(c, (x + X) / 2, y - 8, 90, 0)
    marks(c, (x + X) / 2, y - 20, -90, 40, 66, 5, 34, ORANGE, 6)
    leader(c, [(280, 180 + 380), (460, 180 + 380)], GREEN, w=13, head=36)


# matinee = suất diễn/chiếu ban ngày
@s("Part 6/assets/vocabulary-matinee.webp")
def _(c):
    outdoor(c, 460, sun_=(110, 100), clouds=((300, 60, .8),))
    c.rrect(250, 120, 750, 500, "#c9525a", r=6, **F)
    c.poly([(230, 200), (770, 200), (750, 290), (250, 290)], "#fff3cf", **F)
    c.stroke([(230, 200), (770, 200), (750, 290), (250, 290)], GOLD, w=8, closed=True, smooth=False)
    c.text((500, 247), "TODAY 2:00 PM", 50, color=RED)
    [c.oval(246 + i * 46, 196, 7, 7, YELLOW, **F) for i in range(12)]
    c.text((500, 160), "THEATER", 52, color=WHITE)
    [door(c, x, 500, 80, 170, "#8d3a42") for x in (420, 500, 580)]
    f = who(c, "nan", 215, 588, 380, "hip", (19, 5, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    ticket(c, x + 36, y - 12, 110, -8)
    tag(c, 660, 400, "-50%", GREEN, 44)
    who(c, "kid", 88, 588, 250, "cheer", "wave", "laugh", look=.6)


# even so = tuy vậy, dù vậy, mặc dù thế
@s("Part 6/assets/vocabulary-even-so.webp")
def _(c):
    full(c, "#e4ebf8", "#b9c6de", 480)
    c.rrect(40, 150, 300, 500, RED, r=8, **F)
    c.rrect(70, 250, 270, 400, "#fff3cf", r=6, **F)
    behind(c, "ivy", 170, 400, 270, "front", "front", "happy", look=.6)
    c.rrect(60, 396, 280, 420, WOOD, r=4, **F)
    c.text((170, 200), "TICKETS", 44, color=WHITE)
    tag(c, 170, 462, "$250", NAVY, 44)
    stampmark(c, 170, 90, "SOLD OUT", RED, -5, 48)
    [who(c, n, x, 588 - (i % 2) * 10, 340, l, r, m, look=-.8) for i, (n, x, l, r, m) in enumerate((("di", 370, "cheer", "down", "laugh"), ("jo", 455, "down", "down", "happy"), ("gus", 540, "clap", "clap", "happy"), ("cy", 625, "down", "down", "laugh"), ("leo", 698, "down", "wave", "happy")))]
    say(c, 560, 90, 240, 100, (500, 190))
    sack(c, 500, 128, 70)
    coins(c, 580, 130, 4, 20)
    bill(c, 636, 90, 70)


# document = ghi chép lại, lưu tư liệu; tài liệu
@s("Part 6/assets/vocabulary-document.webp")
def _(c):
    outdoor(c, 440, sun_=None, clouds=((90, 60, .8),))
    f = who(c, "fay", 170, 588, 410, (1.5, 19, "grip", 20), (-1.5, 14.5, "grip", 200), "smile", look=.8, lanyard=RED, after_torso=lambda f: (c.rrect(128, 300, 212, 396, WHITE, r=5, **F), c.stroke(rr(128, 300, 212, 396, 5), NAVY, w=5, closed=True), [seg(c, 142, 320 + i * 17, 198 - (i % 2) * 12, 320 + i * 17, GREY, 5) for i in range(4)]))
    x, y = f["hands"][1]
    pen(c, x - 12, y + 12, 66, -56, RED)
    camera(c, 400, 330, 110, DARK, True)
    tripod(c, 400, 366, 580)
    hall(c, 640, 440, 260, sign="CITY HALL")
    who(c, "gus", 600, 580, 230, "wave", "hip", "happy", look=-.4, role="suit")
    who(c, "nan", 690, 580, 220, "clap", "clap", "happy", look=-.6)
    [(c.rrect(x - 60, 50, x + 60, 160, WHITE, r=5, angle=a, **F), c.rrect(x - 50, 60, x + 50, 130, SKY, r=3, angle=a, **F)) for x, a in ((300, -5), (440, 3))]
    hall(c, 300, 128, 70)
    [bust(c, n, x, 98, 24, "happy", "#cfe3f8") for n, x in (("gus", 440),)]
    curve(c, (420, 270), (440, 180), 30, ORANGE, 7, 22)


# resemblance = sự giống nhau, sự tương đồng
@s("Part 6/assets/vocabulary-resemblance.webp")
def _(c):
    room(c, "#fdf0dc")
    [(c.rrect(x - 130, 50, x + 130, 390, GOLD, r=8, **F), c.rrect(x - 112, 68, x + 112, 372, "#dcebfa", r=4, **F)) for x in (220, 580)]
    k = dict(hair="#c0572f", glasses=True)
    bust(c, "max", 220, 240, 104, "happy", "#dcebfa", glasses=True)
    bust(c, "boy", 580, 240, 104, "happy", "#dcebfa", glasses=True, hair="#b5502c", top="#6f86c9")
    [seg(c, 368, y, 432, y, RED, 13) for y in (208, 236)]
    who(c, "nan", 400, 594, 180, "chin", "hip", "surprised", look=-.5)
    c.text((220, 430), "DAD", 40, color=NAVY)
    c.text((580, 430), "SON", 40, color=NAVY)


# trivia = chuyện lặt vặt thú vị
@s("Part 6/assets/vocabulary-trivia.webp")
def _(c):
    room(c, "#3f3566", "#2f2850", 480)
    [c.oval(x, 40, 13, 13, "#ffe08a", **F) for x in range(40, 800, 80)]
    seg(c, 0, 24, 800, 24, "#59508a", 5)
    c.rrect(180, 70, 620, 240, "#fffbea", r=14, **F)
    c.oval(280, 140, 42, 40, "#ef8a6a", **F)
    [c.stroke([(250 + i * 20, 168), (242 + i * 21, 200), (254 + i * 19, 222)], "#ef8a6a", w=12, smooth=True) for i in range(4)]
    [c.oval(268 + k * 24, 136, 7, 9, WHITE, **F) or c.oval(268 + k * 24, 137, 4, 5, DARK, **F) for k in (0, 1)]
    [heart(c, 400 + i * 66, 130, 24) for i in range(3)]
    c.text((466, 196), "TRUE ?", 44, color=NAVY)
    [behind(c, n, x, 440, 300, l, r_, fc, look=k) for n, x, l, r_, fc, k in (("di", 140, "up", "down", "laugh", .6), ("bo", 290, "down", "chin", "think", .4), ("eva", 510, "chin", "down", "surprised", -.4), ("max", 660, "down", "up", "laugh", -.6))]
    desk(c, 60, 440, 740, WOOD, 594, None)
    [glass(c, x, 440, 62, .6, "#f7c948") for x in (220, 580)]
    bell(c, 400, 420, 40)


# savour = thưởng thức
@s("Part 6/assets/vocabulary-savour.webp")
def _(c):
    room(c, "#fdeef0", "#d9a878", 470)
    window(c, 640, 150, 180, 190, "#ffe0c2")
    f = behind(c, "ivy", 380, 430, 480, "front", (8, -8, "grip"), "yum", look=.1)
    hx, hy = f["head"]
    u = f["u"]
    a, b = f["hands"][1]
    c.tube([(a - 4, b - 6), (hx + 7.5 * u, hy + 6.4 * u)], 5, 5, STEEL, **F)
    c.oval(hx + 6 * u, hy + 6.2 * u, 13, 9, STEEL, **F)
    c.oval(hx + 6 * u, hy + 4.8 * u, 10, 8, "#8d4a34", **F)
    [heart(c, x, y, r) for x, y, r in ((230, 90, 20), (270, 150, 14), (520, 110, 18))]
    desk(c, 60, 430, 740, WOOD, 594, None)
    plate(c, 330, 424, 170)
    c.shape([(270, 412), (270, 372), (390, 360), (390, 412)], "#8d4a34", smooth=False, **F)
    c.poly(rect_pts(270, 384, 390, 394), "#fff3da", **F)
    c.oval(330, 354, 14, 14, RED, **F)
    clock_(c, 130, 140, 60, 3, 0)
    snail(c, 130, 290, 110)
    mug(c, 540, 430, 70, TEAL)


# freshly brewed = mới pha, mới ủ, mới nấu
@s("Part 6/assets/vocabulary-freshbrewed.webp")
def _(c):
    full(c, "#fdf0dc", "#b9784a", 470)
    with turn(c, 500, 170, -24):
        c.shape([(430, 70), (590, 70), (620, 260), (400, 260)], "#dff0fb", smooth=False, **F)
        c.shape([(420, 150), (600, 150), (620, 260), (400, 260)], "#6d3f28", smooth=False, **F)
        c.rrect(424, 52, 596, 82, DARK, r=8, **F)
        c.stroke([(596, 90), (680, 110), (676, 220), (612, 226)], DARK, w=20, smooth=True)
        c.poly([(430, 82), (396, 96), (424, 118)], "#dff0fb", **F)
    c.tube([(392, 208), (372, 280), (368, 400)], 9, 8, "#6d3f28", **F)
    c.stroke([(450, 390), (530, 396), (520, 480), (440, 486)], RED, w=20, smooth=True)
    c.poly([(270, 370), (460, 370), (440, 540), (290, 540)], RED, **F)
    c.oval(365, 370, 96, 22, "#c94a45", **F)
    c.oval(365, 372, 82, 16, "#6d3f28", **F)
    c.oval(365, 548, 140, 18, WHITE, **F)
    [c.stroke([(x, 340), (x - 22, 290), (x + 18, 240), (x - 12, 180), (x + 10, 130)], "#c9b9a8", w=11, smooth=True) for x in (230, 290)]
    [c.oval(x, y, 15, 10, "#6d3f28", angle=a, **F) for x, y, a in ((110, 540, 20), (150, 560, -30), (90, 572, 60), (610, 560, 10), (650, 540, -40), (690, 566, 30))]
    clock_(c, 90, 110, 52, 7, 0)


# socialise = giao lưu, kết bạn
@s("Part 6/assets/vocabulary-socialise.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e", 480)
    sofa(c, 330, 500, 300, TEAL)
    who(c, "kim", 80, 594, 370, "down", "clap", "happy", look=.8, top=PURPLE)
    g = who(c, "jo", 455, 594, 400, (19.4, 11, "grip", 170), "down", "laugh", look=-.8)
    f = who(c, "ivy", 205, 594, 390, "down", (19.9, 11, "grip", 10), "laugh", look=.8)
    say(c, 170, 76, 260, 100, (205, 186), "Hi, I'm Ivy!", size=38)
    say(c, 480, 76, 220, 100, (452, 166), "I'm Jo!", size=42)
    h = who(c, "gus", 588, 594, 380, "down", (8, -1, "grip"), "happy", look=.8)
    a, b = h["hands"][1]
    glass(c, a, b + 24, 78, .7, "#f7c948")
    [c.tube([(a - 10, b - 7 + i * 7), (a + 9, b - 7 + i * 7)], 7, 6, SKIN[0], **F) for i in range(3)]
    h = who(c, "di", 730, 594, 370, (8, -1, "grip"), "clap", "laugh", look=-.8)
    a, b = h["hands"][0]
    glass(c, a, b + 24, 78, .7, RED)
    [c.tube([(a + 10, b - 7 + i * 7), (a - 9, b - 7 + i * 7)], 7, 6, SKIN[0], **F) for i in range(3)]


# inn = nhà trọ, khách sạn nhỏ
@s("Part 6/assets/vocabulary-inn.webp")
def _(c):
    outdoor(c, 450, sky="#fbd9b8", grass="#9fcf94", sun_=None, clouds=((110, 70, .9), (690, 60, .8)))
    mountain(c, 90, 470, 260, 170, "#a98fc0")
    mountain(c, 720, 470, 260, 190, "#a98fc0")
    c.poly(rect_pts(250, 200, 590, 510), "#fff3da", **F)
    c.poly([(210, 214), (630, 214), (540, 90), (300, 90)], "#b9573f", **F)
    c.rrect(520, 60, 556, 130, "#8d4a34", r=3, **F)
    c.stroke([(538, 50), (528, 34), (546, 18)], WHITE, w=8, smooth=True)
    c.poly(rect_pts(250, 344, 590, 356), "#e3c79a", **F)
    for x in (300, 420, 540):
        c.rrect(x - 32, 242, x + 32, 322, "#ffd35c", r=4, **F)
        c.stroke(rr(x - 32, 242, x + 32, 322, 4), "#8d5a3c", w=5, closed=True)
        seg(c, x, 244, x, 320, "#8d5a3c", 4)
        c.rrect(x - 40, 322, x + 40, 332, "#d9775f", r=3, **F)
        [c.oval(x + d, 320, 8, 8, col, **F) for d, col in ((-26, RED), (0, PINK), (26, RED))]
    [(c.rrect(x - 32, 384, x + 32, 464, "#ffd35c", r=4, **F), c.stroke(rr(x - 32, 384, x + 32, 464, 4), "#8d5a3c", w=5, closed=True), seg(c, x, 386, x, 462, "#8d5a3c", 4)) for x in (300,)]
    c.poly(rect_pts(-5, 510, 805, 605), "#d9c3a5", **F)
    door(c, 420, 510, 80, 130, "#8d5a3c", True)
    seg(c, 640, 540, 640, 250, "#6d4a34", 12)
    seg(c, 640, 262, 772, 262, "#6d4a34", 9)
    [seg(c, x, 262, x, 292, STEEL, 4) for x in (672, 750)]
    c.rrect(650, 290, 774, 396, "#2f6f5a", r=10, **F)
    bed(c, 712, 344, 80, YELLOW)
    c.text((712, 374), "$40", 32, color=WHITE)
    who(c, "nan", 510, 560, 250, "wave", "down", "laugh", look=-.8, role="clerk")
    who(c, "jo", 160, 594, 320, "down", "wave", "happy", look=.8, legs="walk")
    luggage(c, 76, 592, 120, BLUE)


# flock to = đổ xô đến
@s("Part 6/assets/vocabulary-flockto.webp")
def _(c):
    full(c, "#7fc4ea")
    c.shape([(-20, 210), (200, 180), (420, 210), (640, 180), (820, 210), (820, 610), (-20, 610)], "#f6dfa8", **F)
    c.shape([(-20, 196), (200, 166), (420, 196), (640, 166), (820, 196), (820, 214), (640, 186), (420, 214), (200, 186), (-20, 214)], WHITE, **F)
    sun(c, 710, 70, 40)
    boat(c, 160, 130, 80)
    [umbrella(c, x, 300, 56, col, 90) for x, col in ((330, RED), (470, BLUE))]
    palm(c, 400, 330, 150)
    names = ("ivy", "jo", "di", "max", "kim", "bo", "eva", "gus", "cy", "fay", "nan", "an")
    P = [(60, 330, 1), (130, 350, 1), (200, 330, 1), (740, 330, -1), (670, 350, -1), (600, 334, -1), (40, 440, 1), (120, 456, 1), (205, 440, 1), (285, 462, 1), (760, 440, -1), (680, 456, -1), (595, 440, -1), (515, 462, -1), (60, 580, 1), (155, 594, 1), (250, 580, 1), (345, 596, 1), (745, 580, -1), (650, 594, -1), (555, 580, -1), (450, 596, -1)]
    for i, (x, y, d) in enumerate(P):
        h = 130 + (y - 330) * .36
        f = who(c, names[(i * 5) % 12], x, y, h, "up" if i % 3 == 0 and d < 0 else "down", "up" if i % 3 == 0 and d > 0 else "down", "laugh", look=.8 * d, legs="run")


# unscented = không mùi hương
@s("Part 6/assets/vocabulary-unscented.webp")
def _(c):
    full(c, "#eef4fb", "#d9e6f3", 500)
    c.rrect(210, 180, 390, 540, WHITE, r=30, **F)
    c.stroke(rr(210, 180, 390, 540, 30), "#c5d5ea", w=5, closed=True)
    c.rrect(270, 120, 330, 184, "#8fb4dc", r=6, **F)
    c.poly([(236, 96), (340, 96), (340, 124), (250, 124)], "#8fb4dc", **F)
    c.rrect(226, 300, 374, 470, "#dcebfb", r=12, **F)
    c.text((300, 356), "0%", 70, color=BLUE)
    c.text((300, 424), "PERFUME", 26, color=NAVY)
    flower(c, 560, 260, 190, PINK, 40)
    flower(c, 510, 260, 130, PURPLE, 26)
    flower(c, 620, 260, 130, ORANGE, 26)
    ban(c, 562, 160, 118)
    f = who(c, "ivy", 640, 594, 280, "down", "down", "smile", look=-.8)
    okc(c, 520, 400, 34)


# filler = Chất làm đầy
@s("Part 6/assets/vocabulary-filler.webp")
def _(c):
    full(c, "#e9dfd0")
    c.stroke([(90, 40), (150, 120), (110, 200), (210, 280), (190, 340)], "#7d6a5a", w=16)
    c.stroke([(150, 120), (210, 100)], "#7d6a5a", w=9)
    c.stroke([(190, 340), (280, 380), (360, 470), (470, 510)], WHITE, w=40, smooth=True)
    c.stroke([(190, 340), (280, 380), (360, 470), (470, 510)], "#f6f1e8", w=26, smooth=True)
    with turn(c, 210, 330, 40):
        c.poly([(170, 300), (250, 300), (240, 370), (180, 370)], "#c3cde0", **F)
        c.rrect(194, 230, 226, 304, "#c98a4e", r=8, **F)
    hand(c, 262, 262, 20, 220 - 90, "grip", SKIN[1])
    c.tube([(620, -64), (292, 226)], 92, 54, BLUE, **F)
    with turn(c, 640, 330, 12):
        c.rrect(570, 220, 710, 470, ORANGE, r=14, **F)
        c.rrect(560, 456, 720, 484, "#d9772e", r=6, **F)
        c.poly([(600, 222), (680, 222), (652, 170), (628, 170)], WHITE, **F)
        c.rrect(590, 270, 690, 410, WHITE, r=8, **F)
        bricks(c, 604, 290, 676, 390, "#d9cdb9", 24, 40)
        c.stroke([(620, 292), (646, 330), (630, 356), (656, 388)], "#7d6a5a", w=7)
    [okc(c, 430, 560, 26), noc(c, 60, 120, 26)]


# year-round = quanh năm, suốt cả năm
@s("Part 6/assets/vocabulary-year-round.webp")
def _(c):
    full(c, "#eef4fb")
    X, Y, R = 400, 300, 270
    for i, col in enumerate(("#cfe3fb", "#cdeec9", "#ffeaa0", "#ffd2ac")):
        c.poly([(X, Y)] + [(X + R * math.cos(math.radians(a)), Y + R * math.sin(math.radians(a))) for a in range(-90 + i * 90, i * 90 + 1, 3)], col, **F)
    [seg(c, X, Y, X + R * math.cos(math.radians(a)), Y + R * math.sin(math.radians(a)), WHITE, 7) for a in (0, 90, 180, 270)]
    [c.text((X + 236 * math.cos(math.radians(-75 + i * 30)), Y + 236 * math.sin(math.radians(-75 + i * 30))), m, 27, color=NAVY) for i, m in enumerate(("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"))]
    snowman(c, 500, 226, 110)
    [flower(c, x, 420, 74, col, 13) for x, col in ((474, PINK), (508, YELLOW), (540, RED))]
    sun(c, 290, 400, 32)
    bush_tree(c, 300, 230, 120, ORANGE)
    [leaf(c, x, y, 18, a, "#e07b39") for x, y, a in ((250, 226, 20), (340, 232, 140))]
    c.oval(X, Y, 92, 92, WHITE, **F)
    c.stroke(ellipse_pts(X, Y, 92, 92, 60), GREEN, w=9, closed=True)
    plant(c, X, Y + 66, 130)
    [okc(c, x, y, 28) for x, y in ((90, 90), (710, 90), (90, 510), (710, 510))]
