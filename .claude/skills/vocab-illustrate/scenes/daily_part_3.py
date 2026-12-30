"""Cảnh vẽ cho Daily/Part 3/assets (18 cảnh)."""
from common import *


# is that all = chỉ vậy thôi sao? - vậy là hết rồi à?
@s("Daily/Part 3/assets/vocabulary-isthatall.webp")
def _(c):
    blob(c, "#fdeef3")
    ground(c, 420, 574, 330)
    box(c, 560, 566, 330, 240, RED, open_=True, tape=False)
    c.poly(rect_pts(540, 340, 580, 566), YELLOW, **F)
    f = who(c, "boy", 190, 566, 330, "head", (19, -20, "grip"), "sad", look=.8)
    x, y = f["hands"][1]
    y -= 14
    x -= 6
    c.oval(x + 18, y - 16, 15, 15, BLUE, **F)
    c.poly([(x + 6, y - 16), (x - 10, y - 26), (x - 10, y - 6)], BLUE, **F)
    c.poly([(x + 30, y - 16), (x + 46, y - 26), (x + 46, y - 6)], BLUE, **F)
    marks(c, x + 18, y - 16, -90, 26, 44, 5, 34, ORANGE, 5)
    qm(c, 130, 130, 90, RED, -10, "...?")


# bring something up = đề cập đến cái gì
@s("Daily/Part 3/assets/vocabulary-bringup.webp")
def _(c):
    blob(c)
    f = behind(c, "ivy", 400, 400, 460, "hip", "finger", "smile", look=.4, jacket=ORANGE)
    say(c, 620, 100, 230, 150, (480, 150))
    c.text((585, 102), "$", 76, color=GREEN)
    bars(c, 620, 140, (24, 44, 66), 20, 8, (BLUE,))
    for n, x, d in (("hal", 130, 1), ("fay", 250, 1), ("max", 560, -1), ("nan", 680, -1)):
        behind(c, n, x, 430, 330, "front", "front" if n != "max" else "chin", "smile" if n != "max" else "think", look=.9 * d)
    c.poly([(80, 400), (720, 400), (780, 600), (20, 600)], WOOD, **F)
    [c.poly([(x - 34, 446), (x + 34, 446), (x + 40, 490), (x - 40, 490)], WHITE, **F) for x in (170, 300, 520, 650)]
    mug(c, 410, 480, 44)


# odd = kỳ lạ, khác thường
@s("Daily/Part 3/assets/vocabulary-odd.webp")
def _(c):
    blob(c, "#fff3d6")
    [cat(c, x, 500, 170, "#8b8fa8") for x in (110, 255, 545, 690)]
    ring(c, 400, 420, 86, 110, RED, 9)
    dog(c, 400, 500, 150)
    qm(c, 400, 210, 110, RED)


# wind-resistant = chống gió
@s("Daily/Part 3/assets/vocabulary-windresistant.webp")
def _(c):
    full(c, "#cfdbee", "#a3c79a", 470)
    [cloud(c, x, y, k, "#8593b3") for x, y, k in ((180, 70, 1.1), (600, 60, 1.3))]
    for y in (150, 230, 330, 420):
        c.stroke([(20, y), (260, y - 10), (420, y + 6), (520, y - 6)], WHITE, w=7, smooth=True)
        c.stroke(ellipse_pts(520, y - 24, 22, 20, 16, -90, 130), WHITE, w=7)
    c.tube([(720, 480), (735, 380), (790, 300)], 16, 10, BROWN, **F)
    c.oval(790, 280, 70, 50, GREEN, angle=20, **F)
    [leaf(c, x, y, 26, a) for x, y, a in ((640, 260, 20), (700, 200, 60), (580, 350, -20))]
    f = who(c, "leo", 170, 585, 380, "shrug", (12, -12, "grip"), "surprised", look=.8, lean=9)
    x, y = f["hands"][1]
    seg(c, x, y, x + 60, y - 70, BROWN, 6)
    c.poly([(x + 60, y - 70), (x + 150, y - 120), (x + 170, y - 60), (x + 130, y + 10)], RED, **F)
    c.line([(x + 60, y - 70), (x + 170, y - 60)], WHITE, w=3)
    who(c, "eva", 500, 585, 410, "hip", "hip", "cool", look=-.4, top=ORANGE)
    shield(c, 500, 410, 48, BLUE)


# commission = giao nhiệm vụ, ủy quyền
@s("Daily/Part 3/assets/vocabulary-commission.webp")
def _(c):
    room(c, "#f6efe6")
    f = who(c, "gus", 160, 580, 420, "down", (25, 2, "grip"), "smile", look=.9, role="suit")
    x, y = f["hands"][1]
    sack(c, x + 16, y + 96, 100)
    dog(c, 270, 580, 110, "#d99a5b")
    r = easel(c, 640, 580, 224, 310)
    X = (r[0] + r[2]) / 2
    Y = r[3]
    dog(c, X, Y - 16, 140, "#d99a5b")
    f = who(c, "fay", 460, 580, 410, "hip", (18, -6, "grip"), "happy", look=-.6, role="artist")
    x, y = f["hands"][1]
    brush(c, x + 79, y - 50, 80, 150, RED, False)


# clever = thông minh, khôn khéo, lanh lợi
@s("Daily/Part 3/assets/vocabulary-clever.webp")
def _(c):
    full(c, "#e4f1ee", "#d9b48c", 510)
    board(c, 230, 40, 780, 380, "#3f7a63", BROWN)
    [c.text(p, t, k, color=WHITE) for p, t, k in (((370, 100), "x² + 7x = 60", 40), ((620, 100), "√144 = 12", 36), ((490, 180), "π ≈ 3.14", 36))]
    c.stroke([(560, 240), (560, 340), (720, 340), (560, 240)], WHITE, w=5)
    c.text((460, 290), "x = 5", 60, color=YELLOW)
    c.rrect(220, 510, 360, 575, RED, r=6, **F)
    f = who(c, "girl", 290, 512, 270, "hip", (17, -14, "grip"), "happy", look=.6, glasses=True)
    x, y = f["hands"][1]
    c.rrect(x - 4, y - 20, x + 6, y + 4, WHITE, r=2, **F)
    who(c, "gus", 110, 585, 400, "cheek", "cheek", "surprised", look=.9)
    who(c, "ivy", 680, 585, 390, "clap", "clap", "surprised", look=-.9)
    star(c, 290, 196, 22)


# turn in = nộp, đệ trình (bài tập, báo cáo)
@s("Daily/Part 3/assets/vocabulary-turnin.webp")
def _(c):
    room(c, "#e4f1ee")
    board(c, 60, 60, 400, 230, "#3f7a63", BROWN)
    c.text((230, 145), "DUE FRIDAY", 48, color=WHITE)
    f = behind(c, "ivy", 610, 410, 420, (22, 2, "open"), "front", "happy", look=-.9, glasses=True, jacket=TEAL)
    desk(c, 460, 410, 790)
    pile(c, 720, 410, 8, 100)
    apple(c, 640, 392, 18)
    f = who(c, "bo", 220, 580, 370, "down", (30, 0, "grip"), "smile", look=.9)
    x, y = f["hands"][1]
    sheet(c, x + 26, y - 20, 90, 116, 6, 5)


# anymore = không còn nữa
@s("Daily/Part 3/assets/vocabulary-anymore.webp")
def _(c):
    outdoor(c, 440, sun_=None, clouds=((150, 70, 1), (640, 60, .8)))
    house(c, 520, 540, 380, "#dcd8e4", "#8f94b0")
    seg(c, 700, 580, 700, 430, BROWN, 12)
    c.rrect(620, 380, 790, 450, RED, r=8, **F)
    c.text((705, 416), "MOVED", 42, color=WHITE)
    f = who(c, "an", 210, 580, 400, "head", (16, 6, "grip"), "sad", look=.8)
    x, y = f["hands"][1]
    [flower(c, x + a, y + 30, 90, col, 13) for a, col in ((-12, RED), (4, YELLOW), (20, PINK))]
    c.poly([(x - 20, y - 10), (x + 30, y - 10), (x + 8, y + 50)], "#fdf3e6", **F)
    [leaf(c, x, y, 24, a, ORANGE) for x, y, a in ((360, 560, 10), (440, 580, 40), (560, 570, -20))]


# conscious = có ý thức, nhận thức rõ, tỉnh táo
@s("Daily/Part 3/assets/vocabulary-conscious.webp")
def _(c):
    split(c, "#dfe5f2", "#e4f5ea")
    f = lying(c, "leo", 92, 384, 270, "sleep", BLUE)
    c.rrect(30, 430, 370, 462, "#c3cade", r=8, **F)
    [seg(c, x, 462, x, 560, STEEL, 12) for x in (60, 340)]
    zzz(c, 150, 270, 40, STEEL)
    noc(c, 200, 100, 44)
    c.rrect(440, 430, 780, 462, "#c3cade", r=8, **F)
    [seg(c, x, 462, x, 560, STEEL, 12) for x in (470, 750)]
    g = behind(c, "leo", 500, 432, 330, "front", "wave", "happy", look=.9)
    c.rrect(450, 396, 770, 434, BLUE, r=14, **F)
    h = who(c, "nan", 700, 588, 400, (13, -6, "point"), "hip", "smile", look=-.9, role="doctor")
    okc(c, 730, 80, 44)
    say(c, 530, 90, 100, 76, (510, 140), "Yes!", size=30)


# run something by someone = hỏi ý kiến ai đó trước khi quyết định
@s("Daily/Part 3/assets/vocabulary-runby.webp")
def _(c):
    blob(c)
    desk(c, 60, 430, 740)
    r = laptop(c, 330, 430, 300)
    f = behind(c, "jo", 590, 430, 420, (18, -2, "point", 190), "front", "think", look=-.8)
    behind(c, "di", 120, 430, 420, "front", (12, 6, "point"), "smile", look=.8)
    laptop(c, 330, 430, 300)
    env(c, 330, 290, 90)
    [seg(c, r[0] + 24, 340 + i * 18, r[2] - 40 - i * 40, 340 + i * 18, GREY, 7) for i in range(2)]
    c.rrect(r[2] - 90, r[3] - 40, r[2] - 14, r[3] - 12, BLUE, r=6, **F)
    c.text((r[2] - 52, r[3] - 26), "SEND", 20, color=WHITE)
    say(c, 230, 100, 200, 100, (150, 170), "OK?", size=56, ink=ORANGE)
    thought(c, 610, 80, 170, 100, (600, 160))
    tick(c, 580, 80, 40)
    xmark(c, 645, 80, 34)


# cancel out = triệt tiêu, bù trừ, làm mất tác dụng lẫn nhau
@s("Daily/Part 3/assets/vocabulary-cancelout.webp")
def _(c):
    blob(c)
    (a, b), (d, e) = balance(c, 400, 540, 360, 0, 230)
    c.oval(a, b - 62, 62, 62, GREEN, **F)
    c.text((a, b - 62), "+50", 44, color=WHITE)
    c.oval(d, e - 62, 62, 62, RED, **F)
    c.text((d, e - 62), "-50", 44, color=WHITE)
    curve(c, (a, 140), (330, 84), -30, GREEN, 13, 36)
    curve(c, (d, 140), (470, 84), -30, RED, 13, 36)
    c.oval(400, 100, 62, 62, NAVY, **F)
    c.text((400, 102), "= 0", 52, color=WHITE)


# counteroffer = lời đề nghị ngược lại, phản đề nghị
@s("Daily/Part 3/assets/vocabulary-counteroffer.webp")
def _(c):
    blob(c)
    f = behind(c, "gus", 150, 420, 420, "hip", (19, 6, "grip"), "smile", look=.9, role="suit")
    x, y = f["hands"][1]
    g = behind(c, "kim", 650, 420, 410, (19, 6, "grip"), "hip", "smile", look=-.9, role="lady")
    a, b = g["hands"][0]
    desk(c, 40, 420, 760)
    box_(c, x - 20, y - 90, x + 100, y + 10, WHITE, 6)
    c.text((x + 40, y - 40), "$400", 40, color=NAVY)
    seg(c, x - 6, y - 38, x + 88, y - 44, RED, 7)
    box_(c, a - 100, b - 90, a + 20, b + 10, "#e4f5ea", 6, GREEN, 4)
    c.text((a - 40, b - 40), "$500", 40, color=GREEN)
    curve(c, (240, 120), (540, 120), -60, BLUE, 11, 32)
    curve(c, (560, 190), (260, 190), -50, GREEN, 11, 32)


# happen to have = tình cờ/lỡ như có sẵn (cái gì đó)
@s("Daily/Part 3/assets/vocabulary-happentohave.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 340)
    f = who(c, "leo", 190, 566, 420, "head", (18, 2, "grip"), "worried", look=.8)
    x, y = f["hands"][1]
    r = phone(c, x + 6, y - 40, 110, 6, "#3a3850")
    battery(c, x + 8, y - 40, 24, 44, .1, RED)
    f = who(c, "fay", 560, 566, 430, (22, -10, "grip"), (8, 18, "grip"), "happy", look=-.8)
    x, y = f["hands"][1]
    bag(c, x + 6, y + 120, 130, 130, PURPLE)
    a, b = f["hands"][0]
    c.rrect(a - 60, b - 66, a + 6, b + 24, GREEN, r=12, **F)
    bolt(c, a - 27, b - 22, 52)
    c.stroke([(a - 60, b), (a - 100, b + 20), (a - 90, b + 60)], DARK, w=5, smooth=True)
    marks(c, a - 27, b - 30, -90, 70, 94, 5, 30, ORANGE, 6)


# glare-proof material = vật liệu chống chói
@s("Daily/Part 3/assets/vocabulary-glareproof.webp")
def _(c):
    split(c, "#fdf0dc", "#e4f5ea")
    for X, ok in ((0, 0), (404, 1)):
        sun(c, X + 330, 74, 38, YELLOW)
        x0, y0, x1, y1 = laptop(c, X + 180, 430, 330, "#eaf2fd")
        if ok:
            c.poly(rect_pts(x0, y0, x1, y1), "#d6f0e2", **F)
            [c.rrect(x0 + 24, y0 + 30 + i * 30, x1 - 40 - i * 26, y0 + 46 + i * 30, NAVY, r=5, **F) for i in range(4)]
            c.poly([(x1 - 56, y0 - 2), (x1 + 2, y0 - 2), (x1 + 2, y0 + 56)], "#4a5170", **F)
            c.poly([(x1 - 56, y0), (x1 - 50, y0 + 50), (x1, y0 + 56)], WHITE, **F)
            leader(c, [(X + 296, 112), (X + 226, 214)], ORANGE, w=8, head=1)
            leader(c, [(X + 226, 214), (X + 130, 128)], ORANGE, w=8, head=26)
        else:
            [c.rrect(x0 + 24, y0 + 30 + i * 30, x1 - 40 - i * 26, y0 + 46 + i * 30, "#c3cade", r=5, **F) for i in range(4)]
            c.poly([(x0 + 60, y1), (x0 + 190, y0), (x0 + 250, y0), (x0 + 120, y1)], WHITE, **F)
            c.poly([(x0 + 140, y1), (x1 - 4, y0 + 10), (x1, y0 + 40), (x0 + 170, y1)], WHITE, **F)
            c.poly([(X + 304, 100), (X + 314, 112), (x0 + 220, y0 + 60), (x0 + 170, y0 + 40)], "#ffe08a", **F)
            c.oval(x0 + 186, y0 + 60, 44, 44, "#fff3c0", **F)
            c.oval(x0 + 186, y0 + 60, 28, 28, WHITE, **F)
            [seg(c, x0 + 186 + 50 * math.cos(math.radians(a)), y0 + 60 + 50 * math.sin(math.radians(a)), x0 + 186 + 74 * math.cos(math.radians(a)), y0 + 60 + 74 * math.sin(math.radians(a)), "#ffc93c", 6) for a in (20, 70, 110, 160, 200, 250)]
        who(c, "di", X + 334, 592, 270, "thumb" if ok else (-7, -13, "open"), "down", "happy" if ok else "worried", look=-.8)
        (okc if ok else noc)(c, X + 60, 90, 38)


# affix = đóng vào, gắn vào, dán vào
@s("Daily/Part 3/assets/vocabulary-affix.webp")
def _(c):
    full(c, "#e3bd92")
    with turn(c, 380, 340, -6):
        c.rrect(80, 150, 660, 520, "#fffaf0", r=8, **F)
        c.stroke(rr(80, 150, 660, 520, 8), "#d9cbb0", w=5, closed=True)
        [seg(c, 130, 300 + i * 46, 420 - i * 50, 300 + i * 46, GREY, 9) for i in range(4)]
        [seg(c, x0, y0, x1, y1, "#b9a98a", 4) for x0, y0, x1, y1 in ((490, 190, 530, 190), (560, 190, 600, 190), (490, 336, 530, 336), (560, 336, 600, 336))]
    with turn(c, 556, 250, 4):
        c.rrect(494, 182, 610, 324, WHITE, r=3, **F)
        [c.oval(494 + i * 16.6, y, 5, 5, "#e3e8f1", **F) for i in range(8) for y in (182, 324)]
        c.rrect(506, 194, 598, 312, "#8fc4ea", r=2, **F)
        mountain(c, 552, 300, 80, 66, "#5b8fd6")
        sun(c, 580, 216, 9, YELLOW, False)
        c.text((526, 214), "1", 24, color=WHITE)
    c.tube([(612, 262), (700, 190)], 24, 32, SKIN[0], **F)
    c.oval(610, 262, 14, 11, "#ffe6dc", angle=-40, **F)
    c.shape([(676, 170), (740, 120), (840, 60), (840, 260), (760, 280), (700, 230)], SKIN[0], **F)
    [c.tube([(720 + i * 30, 236 + i * 6), (690 + i * 34, 290 + i * 4)], 20, 18, "#eeb796", **F) for i in range(3)]
    c.tube([(900, 60), (800, 150)], 90, 74, GREEN, **F)
    marks(c, 552, 250, 200, 90, 124, 3, 26, ORANGE, 8)


# moderate = vừa phải, trung bình
@s("Daily/Part 3/assets/vocabulary-moderate.webp")
def _(c):
    full(c, "#eef4fb", "#e3d3b6", 470)
    gauge(c, 400, 280, 210, .5, (GREEN, YELLOW, RED))
    c.text((156, 320), "LOW", 38, color=GREEN)
    c.text((644, 320), "HIGH", 38, color=RED)
    [cup(c, x, 560, h, col) for x, h, col in ((200, 100, "#c5cbd9"), (400, 150, ORANGE), (610, 210, "#c5cbd9"))]
    ring(c, 400, 490, 86, 96, RED, 8)
    okc(c, 512, 404, 28)


# tidy = dọn dẹp, sắp xếp ngăn nắp
@s("Daily/Part 3/assets/vocabulary-tidy.webp")
def _(c):
    room(c, "#eef4fb", "#e3bd92", 470)
    c.rrect(40, 90, 330, 470, WOOD, r=8, **F)
    [c.rrect(54, y, 316, y + 108, "#fff6e0", r=4, **F) for y in (104, 228, 352)]
    books(c, 120, 212, 4, 110)
    [c.rrect(200 + i * 24, 128, 220 + i * 24, 212, col, r=3, **F) for i, col in enumerate((RED, BLUE, GREEN, YELLOW))]
    [c.rrect(70, 336 - 24 * (i + 1), 180, 336 - 24 * i - 3, col, r=6, **F) for i, col in enumerate((TEAL, PINK, WHITE, PURPLE))]
    plant(c, 260, 334, 84)
    box(c, 120, 458, 100, 80, ORANGE, True)
    balloon(c, 0, 0, .1)
    f = who(c, "eva", 480, 594, 430, (18, -7, "grip"), (8, 10, "grip"), "happy", look=-.8)
    x, y = f["hands"][0]
    book(c, x - 16, y - 20, 60, 80, BLUE, -10, False)
    c.poly([(610, 480), (780, 480), (764, 590), (626, 590)], "#d9a566", **F)
    [c.poly([(610, 480 + i * 28), (780, 480 + i * 28), (778, 488 + i * 28), (612, 488 + i * 28)], "#c08c4e", **F) for i in range(1, 4)]
    [c.oval(x_, y_, r, r, col, **F) for x_, y_, r, col in ((650, 470, 26, RED), (700, 466, 24, BLUE), (740, 474, 22, YELLOW))]
    sparkles(c, [(370, 130), (380, 260), (370, 400)], GOLD, 20)


# scriptwriter = biên kịch
@s("Daily/Part 3/assets/vocabulary-scriptwriter.webp")
def _(c):
    room(c, "#f3efe8", "#c98a5e", 480)
    behind(c, "bo", 220, 420, 360, "type", "type", "think", look=.7)
    laptop(c, 270, 420, 170, back=True)
    mug(c, 90, 420, 60, RED)
    desk(c, 40, 420, 440, WOOD, 594, None)
    thought(c, 200, 70, 290, 120, (210, 160))
    bust(c, "ivy", 130, 72, 36, "sad", "#ffe08a")
    bust(c, "jo", 204, 72, 36, "happy", "#cfe3fb")
    heart(c, 276, 72, 24)
    c.rrect(470, 40, 770, 500, WHITE, r=6, **F)
    c.stroke(rr(470, 40, 770, 500, 6), "#c5cfe2", w=4, closed=True)
    c.text((620, 86), "SCENE 1", 48, color=NAVY)
    c.text((620, 128), "A cafe. Night.", 28, color="#7d84a0")
    [(c.text((620, y), n, 32, color=col), lines(c, 620, y + 40, t, 28)) for y, n, t, col in ((192, "ANNA", "Don't go!", RED), (298, "TOM", "I must.", BLUE), (404, "ANNA", "Then run!", RED))]
    clapper(c, 716, 552, 120, -8)
