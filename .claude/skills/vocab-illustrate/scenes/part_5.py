"""Cảnh vẽ cho Part 5/assets (23 cảnh)."""
from common import *


# also known as = còn được gọi là, hay còn gọi là
@s("Part 5/assets/vocabulary-aka.webp")
def _(c):
    full(c, "#ffe7c9", "#7fb8d8", 460)
    sun(c, 640, 150, 54, ORANGE, False)
    city(c, 462, "#e3b98f", 6, hmin=60, hmax=170)
    c.poly([(290, 462), (296, 230), (316, 130), (346, 74), (376, 130), (388, 230), (392, 462)], "#7a8fc9", **F)
    [seg(c, 300, y, 386, y, "#93a6da", 4) for y in range(200, 450, 24)]
    c.oval(396, 210, 40, 11, "#5f76b5", **F)
    [c.poly([(500 + i * 22, 462), (500 + i * 22, 150 - i * 0 + abs(i - 1) * 50), (522 + i * 22, 130 + abs(i - 1) * 50), (522 + i * 22, 462)], ("#8a9fd6", "#7389c8", "#8a9fd6")[i], **F) for i in range(3)]
    seg(c, 180, 590, 180, 230, STEEL, 12)
    box_(c, 40, 330, 400, 410, BLUE, 10, WHITE, 5)
    c.text((220, 371), "HO CHI MINH CITY", 34, color=WHITE)
    box_(c, 90, 430, 350, 510, GREEN, 10, WHITE, 5)
    c.text((220, 471), "SAIGON", 44, color=WHITE)
    c.text((220, 420), "=", 1, color=WHITE)
    f = who(c, "kim", 650, 590, 330, "point", "hip", "happy", look=-.8, hat_="straw")
    boat(c, 520, 560, 110)


# tuition reimbursement = Hoàn trả học phí
@s("Part 5/assets/vocabulary-tuition.webp")
def _(c):
    blob(c, "#e4f5ea")
    ground(c, 400, 574, 360)
    tower(c, 660, 566, 210, 400, BLUE, 4, 6)
    f = who(c, "fay", 240, 566, 440, (17, 3, "grip"), (22, 2, "open"), "happy", look=.8, role="grad")
    x, y = f["hands"][0]
    receipt(c, x - 8, y - 40, 110, 150, [("Course", "$900")], "PAID")
    curve(c, (540, 170), (380, 270), -40, GREEN, 13, 36)
    bill(c, 440, 150, 110, -16)
    bill(c, 480, 230, 110, 12)
    bill(c, 400, 210, 110, -4)
    books(c, 420, 566, 4, 130)


# diversify = đa dạng hóa
@s("Part 5/assets/vocabulary-diversify.webp")
def _(c):
    blob(c)
    mug(c, 130, 350, 110, RED)
    for i, (y, col) in enumerate(((90, BLUE), (215, ORANGE), (345, GREEN), (475, PURPLE))):
        curve(c, (220, 300), (420, y + 20), (-40, -20, 20, 40)[i], "#8fa3c9", 9, 26)
        c.oval(520, y + 14, 58, 58, mix(col, WHITE, .72), **F)
    shirt(c, 520, 104, 78, BLUE)
    bag(c, 520, 262, 50, 60, ORANGE)
    bottle(c, 520, 400, 80, GREEN)
    book(c, 520, 489, 54, 64, PURPLE)
    ground(c, 700, 574, 90)
    who(c, "max", 700, 566, 400, "upopen", "hip", "happy", look=-.8, role="clerk")


# intention = ý định, mục đích
@s("Part 5/assets/vocabulary-intention.webp")
def _(c):
    blob(c)
    f = who(c, "jo", 200, 720, 540, "hip", (9, 0, "fist"), "smile", look=.8)
    thought(c, 550, 230, 440, 360, (290, 220))
    mountain(c, 584, 350, 200, 170, "#8fa3c9", snow=False)
    c.poly([(584, 180), (610, 224), (596, 217), (584, 234), (572, 217), (558, 224)], "#dbe6f7", **F)
    flag(c, 584, 182, 60, RED)
    c.stroke([(430, 336), (480, 318), (506, 330), (540, 280), (562, 256), (580, 194)], ORANGE, w=7, smooth=True)
    [c.oval(x, y, 8, 8, ORANGE, **F) for x, y in ((430, 336), (506, 330), (545, 274))]
    target(c, 440, 180, 44)


# perceptive = nhạy bén, sâu sắc
@s("Part 5/assets/vocabulary-perceptive.webp")
def _(c):
    blob(c)
    board(c, 330, 60, 770, 330)
    p = (.3, .45, .55, .5, .7, .85, 1)
    chart(c, 360, 90, 740, 300, p, BLUE, 8)
    c.oval(551, 200, 9, 9, RED, **F)
    f = who(c, "eva", 226, 700, 540, "chin", (25, -9, "grip"), "think", look=.95, glasses=True)
    x, y = f["hands"][1]
    mag(c, 551, 206, 64, 160)
    hand(c, x - 14, y + 4, 5.4, -14, "grip", SKIN[0])
    ring(c, 551, 200, 26, color=RED, w=6)
    for n, x in (("max", 480), ("di", 610), ("jo", 730)):
        bust(c, n, x, 480, 58, "happy", "#dcebfa", -.3)


# serve as = đóng vai trò là / làm nhiệm vụ như / dùng như
@s("Part 5/assets/vocabulary-serve-as.webp")
def _(c):
    split(c, "#fff1dc", "#fff1dc")
    [c.poly(rect_pts(a, 480, b, 605), "#d9b48c", **F) for a, b in ((-5, 396), (404, 805))]
    [window(c, x, 120, 120, 130) for x in (90, 494)]
    for x0, n1, n2 in ((0, "bo", "di"), (404, "gus", "ivy")):
        a = dict(role="suit") if x0 else {}
        behind(c, n1, x0 + 90, 420, 330, "front" if x0 else "cheek", "front", "happy" if not x0 else "smile", look=.8, **a)
        behind(c, n2, x0 + 310, 420, 320, "front", "wave" if not x0 else "front", "laugh" if not x0 else "smile", look=-.8, **(dict(jacket=NAVY, top="#fdf3e6") if x0 else {}))
        desk(c, x0 + 20, 420, x0 + 376)
    burger(c, 170, 420, 60)
    glass(c, 230, 420, 60)
    board(c, 656, 70, 786, 190)
    chart(c, 672, 88, 770, 174, (.2, .5, .9), GREEN, 5, False)
    laptop(c, 606, 420, 90, back=True)
    clock_(c, 200, 100, 40, 12, 0)
    clock_(c, 604, 100, 40, 2, 0)
    c.oval(400, 250, 40, 40, ORANGE, **F)
    leader(c, [(378, 250), (416, 250)], WHITE, w=10, head=24)


# subject matter = chủ đề, nội dung, vấn đề được đề cập
@s("Part 5/assets/vocabulary-subject-matter.webp")
def _(c):
    full(c, "#f3efe6", "#d9c3a5", 500)
    board(c, 230, 50, 740, 380, "#1f6fa3", BROWN)
    c.shape([(330, 230), (420, 150), (560, 150), (640, 220), (690, 180), (706, 210), (680, 250), (600, 290), (440, 300), (350, 280)], "#9db4e0", **F)
    c.oval(400, 220, 7, 7, DARK, **F)
    c.stroke([(340, 260), (430, 280), (520, 284)], WHITE, w=5, smooth=True)
    [c.stroke([(440, 150), (430 + k * 20, 110), (420 + k * 34, 116)], "#cfe8f7", w=6, smooth=True) for k in (-1, 1)]
    [seg(c, a, b, d, e, WHITE, 3) for a, b, d, e in ((640, 200, 700, 120), (480, 290, 520, 340))]
    seg(c, 690, 116, 730, 116, WHITE, 5)
    seg(c, 500, 346, 580, 346, WHITE, 5)
    f = who(c, "ivy", 120, 580, 420, "hip", (23, -4, "grip"), "smile", look=.9, glasses=True, jacket=GREEN)
    x, y = f["hands"][1]
    seg(c, x, y, x + 80, y - 60, BROWN, 6)
    crowd(c, 600, 5, 110, 8, 330, 740, up=(2,))


# be new to = mới đối với / mới tham gia / chưa quen với
@s("Part 5/assets/vocabulary-be-new-to.webp")
def _(c):
    full(c, "#e9f0fa", "#c9d6e6", 490)
    f = who(c, "an", 180, 580, 420, (4, 14, "grip"), (4, 14, "grip"), "worried", look=.8, lanyard=RED)
    drops(c, f, -1)
    box(c, 180, 440, 130, 80, open_=True)
    plant(c, 210, 372, 70)
    c.poly([(90 + (48 if i % 2 == 0 else 37) * math.cos(i * math.pi / 10), 120 + (48 if i % 2 == 0 else 37) * math.sin(i * math.pi / 10)) for i in range(20)], ORANGE, **F)
    c.text((90, 120), "DAY 1", 21, color=WHITE)
    for n, x, l, r in (("cy", 430, "wave", "down"), ("jo", 550, "upopen", "hip"), ("eva", 670, "down", "wave")):
        who(c, n, x, 580, 390, l, r, "happy", look=-.9)
    say(c, 520, 90, 200, 90, (450, 170), "Hi there!", size=36)


# for + N = để có…, muốn có…
@s("Part 5/assets/vocabulary-for-n.webp")
def _(c):
    outdoor(c, 470, sun_=None, clouds=((700, 50, .7),))
    shop(c, 610, 520, 300, 330, "#fbe3bd", "PAINTERS' BEST", PURPLE)
    palette(c, 550, 400, 84)
    [brush(c, 620 + i * 26, 402, 80, -80 + i * 8, col) for i, col in enumerate((RED, BLUE, GREEN))]
    f = who(c, "fay", 130, 588, 380, "chin", "down", "happy", look=.6, hat_="beret", apron=TEAL)
    thought(c, 215, 100, 290, 160, (170, 196))
    palette(c, 156, 104, 96)
    [brush(c, 240 + i * 26, 112, 66, -76 + i * 8, col) for i, col in enumerate((RED, YELLOW, BLUE))]
    curve(c, (240, 330), (436, 430), -60, ORANGE, 14, 40)


# prolong = kéo dài (thời gian)
@s("Part 5/assets/vocabulary-prolong.webp")
def _(c):
    room(c, "#e6f3f4", "#cfe0e6")
    lying(c, "leo", 90, 420, 420, "worried", BLUE)
    seg(c, 40, 470, 520, 470, "#9db1bf", 14)
    [seg(c, x, 420, x, 560, "#9db1bf", 12) for x in (40, 520)]
    phone(c, 300, 250, 90, 12, "#fbd5cf")
    cloud(c, 160, 170, .8, "#7d84a0")
    bolt(c, 160, 210, 60)
    env(c, 410, 260, 70, -10)
    progress(c, 60, 90, 740, .94, 34, RED)
    c.rrect(60, 73, 300, 107, GREEN, r=17, **F)
    c.text((290, 40), "5 days", 32, color=GREEN)
    c.text((690, 40), "15 days", 32, color=RED)
    leader(c, [(310, 140), (680, 140)], RED, w=11, head=32)
    who(c, "di", 660, 580, 380, "shrug", "hip", "worried", look=-.9, role="doctor")


# elaborately = Một cách công phu
@s("Part 5/assets/vocabulary-elaborately.webp")
def _(c):
    full(c, "#5b3a63", "#8a5a4a", 490)
    [c.stroke([(x, 90), (x + 66, 140), (x + 133, 90)], GOLD, w=8, smooth=True) for x in range(0, 800, 133)]
    [c.oval(x, 92, 13, 13, RED, **F) for x in range(0, 801, 133)]
    [c.oval(x + 66, 146, 9, 9, YELLOW, **F) for x in range(0, 800, 133)]
    seg(c, 400, -5, 400, 90, GOLD, 7)
    for w, y in ((150, 190), (100, 140)):
        c.stroke([(400 - w, y), (400 - w * .5, y + 40), (400, y + 50), (400 + w * .5, y + 40), (400 + w, y)], GOLD, w=9, smooth=True)
        [(seg(c, 400 + w * k, y, 400 + w * k, y - 26, CREAM, 8), c.oval(400 + w * k, y - 36, 8, 12, YELLOW, **F)) for k in (-1, -.5, .5, 1)]
    [c.oval(400 + k * 38, 250, 7, 11, "#d9ecfa", **F) for k in (-2, -1, 0, 1, 2)]
    for x in (90, 710):
        c.rrect(x - 34, 250, x + 34, 500, "#efe0c8", r=4, **F)
        c.stroke([(x - 34, 300), (x + 34, 340), (x - 34, 380), (x + 34, 420), (x - 34, 460)], GREEN, w=9, smooth=True)
        [flower(c, x + d, y, 30, PINK, 10) for d, y in ((-20, 340), (20, 380), (-14, 440), (16, 480))]
        c.rrect(x - 46, 236, x + 46, 256, GOLD, r=5, **F)
    who(c, "di", 300, 580, 330, "chest", "upopen", "love", look=.5, top=TEAL, skirt=TEAL, lean=0)
    who(c, "hal", 500, 580, 350, "upopen", "hip", "surprised", look=-.5, role="suit", jacket=DARK)


# roughly = khoảng, xấp xỉ, đại khái
@s("Part 5/assets/vocabulary-roughly.webp")
def _(c):
    blob(c, "#efe8fb")
    c.rrect(90, 200, 370, 566, "#e6f1fa", r=40, **F)
    r = random.Random(9)
    for j in range(9):
        for i in range(8):
            c.oval(124 + i * 31 + (j % 2) * 8 + r.randint(-4, 4), 536 - j * 34 + r.randint(-4, 4), 17, 17, (RED, YELLOW, GREEN, BLUE, PURPLE, ORANGE, PINK)[r.randint(0, 6)], **F)
    c.rrect(110, 160, 350, 206, BLUE, r=12, **F)
    c.stroke([(116, 240), (112, 500)], WHITE, w=8)
    f = who(c, "cy", 600, 720, 540, "chin", "shrug", "think", look=-.8)
    say(c, 540, 90, 260, 120, (590, 180), "≈ 200?", size=60, ink=RED)


# be of + noun = có (tính chất, chất lượng…)
@s("Part 5/assets/vocabulary-be-of-noun.webp")
def _(c):
    blob(c, "#fff3d6")
    f = who(c, "ivy", 190, 700, 540, "chest", (22, 0, "grip"), "love", look=.9, jacket=NAVY)
    x, y = f["hands"][1]
    book(c, 480, 330, 210, 280, NAVY, -6, False)
    seg(c, 398, 200, 420, 470, GOLD, 8)
    star(c, 490, 320, 40, GOLD)
    pen(c, 660, 360, 250, -70, "#8e2f38")
    env(c, 640, 520, 150, 6, "#fdf3e6", seal=RED)
    medal(c, 590, 140, 50, GOLD, "A+")
    sparkles(c, [(400, 130), (720, 170), (560, 520)], ORANGE, 24)


# constructive = Mang tính xây dựng
@s("Part 5/assets/vocabulary-constructive.webp")
def _(c):
    blob(c, "#e4f5ea")
    f = behind(c, "ivy", 190, 420, 430, "finger", (19, 14, "point"), "smile", look=.8, jacket=GREEN)
    behind(c, "leo", 610, 420, 430, "chin", "front", "happy", look=-.8)
    desk(c, 40, 420, 760)
    with turn(c, 400, 300, 0):
        box_(c, 310, 200, 490, 416, WHITE, 6)
        [seg(c, 330, 236 + i * 30, 470 - (i % 2) * 40, 236 + i * 30, GREY, 7) for i in range(6)]
        c.stroke(ellipse_pts(400, 266, 78, 20, 30), GREEN, w=5, closed=True)
        tick(c, 520, 240, 34)
        tick(c, 520, 330, 34)
    say(c, 330, 80, 200, 90, (240, 170), "Try this!", size=36, ink=GREEN)
    [c.rrect(560 + i * 0 + (i % 2) * 0, 0, 0, 0, RED) for i in range(0)]
    stairs(c, 640, 120, 120, 70, 3, GREEN)
    star(c, 740, 30, 18)


# in common = có điểm chung, giống nhau
@s("Part 5/assets/vocabulary-in-common.webp")
def _(c):
    blob(c)
    c.oval(300, 200, 170, 170, "#fbd9d4", **F)
    c.oval(500, 200, 170, 170, "#d5e4fb", **F)
    lens = [(400 + math.cos(math.radians(a)) * 0, 0) for a in (0,)]
    A = ellipse_pts(300, 200, 170, 170, 80)
    B = ellipse_pts(500, 200, 170, 170, 80)
    m = c.mask(A, False)
    n = c.mask(B, False)
    from PIL import ImageChops
    c.shape(None, "#d9c9f2", m=ImageChops.multiply(m, n), **F)
    c.stroke(A, RED, w=6, closed=True)
    c.stroke(B, BLUE, w=6, closed=True)
    mountain(c, 400, 240, 120, 96, "#6d7fb0")
    guitar(c, 215, 190, 150)
    camera(c, 590, 190, 90)
    ground(c, 400, 574, 330)
    who(c, "fay", 220, 570, 250, "point", "wave", "happy", look=.8, top=RED)
    who(c, "cy", 580, 570, 250, "wave", "point", "happy", look=-.8, top=BLUE)
    heart(c, 400, 470, 26)


# timely = kịp thời
@s("Part 5/assets/vocabulary-timely.webp")
def _(c):
    room(c, "#fdf0dc")
    trash(c, 520, 560, 130)
    fire(c, 520, 450, 150)
    [cloud(c, x, y, k, "#b9bccb") for x, y, k in ((540, 250, .7), (580, 180, .9))]
    shelf(c, 640, 180, 780, 470, 3)
    f = who(c, "jo", 210, 580, 440, (18, 4, "grip"), (18, 4, "grip"), "shout", look=.9, legs="run", lean=5)
    x, y = f["hands"][1]
    c.rrect(x - 24, y - 20, x + 24, y + 96, RED, r=16, **F)
    c.rrect(x - 12, y - 40, x + 12, y - 18, DARK, r=4, **F)
    c.stroke([(x + 8, y - 34), (x + 50, y - 34), (x + 70, y + 6)], DARK, w=8, smooth=True)
    c.poly([(x + 60, y - 2), (x + 84, y + 4), (500, 480), (470, 400)], "#e8f2fb", **F)
    [c.oval(q, w, 16, 14, WHITE, **F) for q, w in ((470, 420), (490, 450), (450, 400), (500, 480))]
    clock_(c, 120, 100, 58, 12, 1)
    speed(c, 90, 330, 3, 60, 40)


# be responsible for = chịu trách nhiệm cho
@s("Part 5/assets/vocabulary-be-responsible-for.webp")
def _(c):
    full(c, "#e9f0fa", "#c9d6e6", 490)
    board(c, 330, 50, 760, 290)
    [c.rrect(360 + i * 130, 90, 460 + i * 130, 150, (BLUE, ORANGE, GREEN)[i], r=8, **F) for i in range(3)]
    [leader(c, [(464 + i * 130, 120), (486 + i * 130, 120)], NAVY, w=6, head=16) for i in range(2)]
    c.text((545, 220), "TRAINING", 52, color=NAVY)
    f = who(c, "nan", 200, 580, 430, (12, 14, "grip"), "point", "happy", look=.9, jacket=NAVY, skirt=NAVY, top="#fdf3e6")
    x, y = f["hands"][0]
    clipb(c, x - 4, y - 4, 80, 104, -6, 3, "vv ")
    for n, x in (("an", 440), ("fay", 570), ("leo", 700)):
        carry(c, n, x, 590, 280, 78, lambda X, Y: openbook(c, X, Y, 84), "smile", 25, look=-.9)


# unfulfilled = Không được đáp ứng, không được thỏa mãn
@s("Part 5/assets/vocabulary-unfulfilled.webp")
def _(c):
    full(c, "#eef0f5", "#c9cfdf", 480)
    c.rrect(330, 90, 780, 480, STEEL, r=4, **F)
    [c.poly(rect_pts(344, 104 + j * 125, 766, 214 + j * 125), "#dfe4ef", **F) for j in range(3)]
    box(c, 420, 214, 70, 54)
    [c.stroke(rr(x - 34, y - 60, x + 34, y, 5), "#aab4cc", w=3, closed=True) for x, y in ((520, 212), (610, 212), (700, 212), (420, 338), (520, 338), (610, 338), (700, 338), (420, 462), (520, 462), (610, 462), (700, 462))]
    f = who(c, "max", 200, 580, 440, "head", (15, 14, "grip"), "worried", look=.7, role="clerk")
    x, y = f["hands"][1]
    clipb(c, x + 30, y - 10, 130, 170, 6, 0)
    for i in range(4):
        xmark(c, x - 8 - i * 2 , y - 54 + i * 30, 20)
        seg(c, x + 12 - i * 2, y - 54 + i * 30, x + 66 - i * 2, y - 50 + i * 30, GREY, 7)


# indefinite = không xác định, vô thời hạn
@s("Part 5/assets/vocabulary-indefinite.webp")
def _(c):
    full(c, "#e6e9f5", "#b9c1d6", 500)
    shop(c, 250, 540, 360, 380, "#d8d3e6", "SHOP", "#8f94b0", open_=False)
    c.rrect(150, 330, 350, 410, RED, r=8, **F)
    c.text((250, 370), "CLOSED", 46, color=WHITE)
    chain(c, 330, 450, 420, 450, 7)
    lock(c, 376, 470, 30)
    cal(c, 610, 180, 260, 210, {}, title="REOPEN")
    [qm(c, x, 210, 62, RED) for x in (540, 610, 680)]
    f = who(c, "di", 560, 590, 270, "shrug", "chin", "confused", look=-.7)
    hourglass(c, 720, 515, 130)


# role in + V-ing = Vai trò trong việc làm gì
@s("Part 5/assets/vocabulary-role-in-v-ing.webp")
def _(c):
    blob(c)
    S = 128
    X, Y = 330, 120
    for (i, j), col, tb in (((0, 0), "#a9c6f2", (0, 1, 1, 0)), ((1, 0), "#bfe3c8", (0, 0, 1, 0)), ((0, 1), "#d9c9f2", (0, 1, 0, 0))):
        puzzle(c, X + i * S, Y + j * S, S, col, tb)
    globe(c, X - 4, Y - 4, 40)
    c.text((X + S, Y), "$", 80, color=GREEN)
    sheet(c, X - 4, Y + S, 62, 78, 0, 4)
    c.stroke(rect_pts(X + S / 2 + 2, Y + S / 2 + 2, X + 1.5 * S, Y + 1.5 * S), "#aab4cc", w=5, closed=True, smooth=False)
    f = who(c, "bo", 620, 588, 400, (22, -10, "grip"), "hip", "laugh", look=-.8, role="suit", jacket=TEAL)
    a, b = f["hands"][0]
    puzzle(c, a - 52, b + 6, S, GOLD, (0, 0, 0, 0))
    star(c, a - 52, b + 6, 40, WHITE)
    marks(c, a - 52, b + 6, 90, 82, 108, 3, 24, ORANGE, 8)
    who(c, "gus", 146, 588, 390, "thumb", (13, 8, "grip"), "happy", look=.8, role="suit")
    sack(c, 228, 440, 90)
    [who(c, n, x, 588, 260, "clap", "clap", "happy", look=.8) for n, x in (("di", 300), ("jo", 390))]


# practical and stylish = vừa tiện dụng vừa đẹp, có phong cách
@s("Part 5/assets/vocabulary-practical-and-stylish.webp")
def _(c):
    split(c, "#e4effb", "#fdeaf1")
    backpack(c, 200, 560, 330, TEAL)
    [leader(c, p, ORANGE, w=9, head=28) for p in ([(90, 180), (150, 270)], [(200, 150), (200, 250)], [(310, 180), (250, 270)])]
    laptop(c, 80, 160, 130)
    bottle(c, 200, 140, 110, BLUE)
    umbrella(c, 316, 90, 50, RED, 80)
    okc(c, 340, 330, 34)
    okc(c, 340, 420, 34)
    okc(c, 340, 510, 34)
    f = who(c, "di", 600, 592, 470, "hip", "head", "happy", look=.4, jacket=RED, bottom=DARK)
    u = f["u"]
    hx, hy = f["head"]
    [c.rrect(hx + k * 4 * u - 3 * u, hy - 1.6 * u, hx + k * 4 * u + 3 * u, hy + 1.8 * u, DARK, r=6, **F) for k in (-1, 1)]
    seg(c, hx - 2 * u, hy - .6 * u, hx + 2 * u, hy - .6 * u, DARK, 4)
    [c.stroke([(600 + k * 6 * u, f["sy"] - 1 * u), (600 + k * 7 * u, f["sy"] + 12 * u), (600 + k * 6.6 * u, f["sy"] + 19 * u)], TEAL, w=15, smooth=True) for k in (-1, 1)]
    sparkles(c, [(450, 130), (740, 190), (470, 350), (740, 420)], GOLD, 26)
    heart(c, 720, 90, 26)
    heart(c, 460, 230, 18)


# deepen = làm sâu thêm, gia tăng, làm trầm trọng hơn
@s("Part 5/assets/vocabulary-deepen.webp")
def _(c):
    full(c, SKY, "#b98a5e", 200)
    c.poly(rect_pts(-5, 190, 805, 214), "#7cc576", **F)
    [c.poly(rect_pts(-5, y, 805, y + 5), "#a5774c", **F) for y in (330, 460)]
    c.poly(rect_pts(70, 186, 250, 300), "#7d5636", **F)
    c.poly(rect_pts(320, 186, 740, 560), "#7d5636", **F)
    f = who(c, "bo", 160, 300, 170, "down", (10, 6, "grip"), "smile", look=.7, role="worker")
    c.text((160, 350), "1 m", 44, color=WHITE)
    [(seg(c, 756, y, 776, y, WHITE, 5)) for y in (200, 290, 380, 470, 556)]
    seg(c, 776, 200, 776, 556, WHITE, 5)
    c.text((690, 230), "4 m", 44, color=WHITE)
    g = who(c, "max", 590, 560, 220, (12, 8, "grip"), (15, 2, "grip"), "happy", look=-.7, role="worker")
    (a, b), (x, y) = g["hands"]
    seg(c, x + 4, y - 24, a - 34, b + 74, WOOD, 9)
    c.shape([(a - 26, b + 58), (a - 44, b + 72), (a - 66, b + 108), (a - 40, b + 112), (a - 16, b + 78)], STEEL, **F)
    leader(c, [(430, 250), (430, 520)], YELLOW, w=26, head=72)
    [c.oval(x, y, r, r * .7, "#a5774c", **F) for x, y, r in ((490, 552, 24), (516, 540, 18), (470, 556, 16))]
    curve(c, (180, 150), (400, 150), -60, ORANGE, 11, 32)


# wildly = một cách dữ dội, mãnh liệt, không kiểm soát
@s("Part 5/assets/vocabulary-wildly.webp")
def _(c):
    full(c, "#eef1fb", "#d9d3e6", 560)
    c.rrect(60, 30, 740, 380, WHITE, r=14, **F)
    [seg(c, 80, y, 720, y, "#e3e8f3", 4) for y in (110, 200, 290)]
    P = [(90, 240), (150, 70), (205, 340), (265, 90), (315, 300), (375, 50), (430, 350), (495, 110), (545, 320), (610, 60), (660, 280), (712, 120)]
    c.stroke(P, RED, w=12)
    [c.oval(x, y, 9, 9, RED, **F) for x, y in P]
    [who(c, n, x, 660, 330, l, r_, fc, look=k) for n, x, l, r_, fc, k in (("hal", 180, "head", "head", "shout", .4), ("ivy", 400, "cheek", "cheek", "surprised", 0), ("gus", 620, "head", "head", "shout", -.4))]
