"""Cảnh vẽ cho Daily/Part 7/assets (97 cảnh)."""
from common import *


# easygoing = dễ gần, thoải mái, không lo lắng
@s("Daily/Part 7/assets/vocabulary-easygoing.webp")
def _(c):
    full(c, "#bfe6f5", "#f3dfa6", 430)
    c.poly(rect_pts(-5, 330, 805, 430), "#5fb8dc", **F)
    sun(c, 640, 110, 48)
    palm(c, 100, 560, 380, .05)
    palm(c, 700, 560, 380, -.05)
    c.shape([(120, 330), (240, 440), (400, 480), (560, 440), (680, 330), (560, 400), (400, 430), (240, 400)], RED, **F)
    f = who(c, "bo", 400, 662, 370, "head", (16, 2, "grip"), "cool", look=.3, legs="none", top=YELLOW)
    c.shape([(120, 330), (240, 420), (400, 450), (560, 420), (680, 330), (570, 480), (400, 530), (230, 480)], RED, **F)
    c.stroke([(120, 330), (240, 420), (400, 450), (560, 420), (680, 330)], tint(RED, .22), w=9, smooth=True)
    x, y = f["hands"][1]
    glass(c, x + 4, y + 8, 60, straw=True)
    note(c, 300, 170, 40, PURPLE)
    note(c, 346, 226, 30, BLUE)


# Not on such short notice = Không thể, với thời gian gấp gáp như vậy
@s("Daily/Part 7/assets/vocabulary-shortnotice.webp")
def _(c):
    full(c, "#fff1dc", "#dcb58a", 480)
    shelf(c, 560, 60, 780, 300, 2, items="goods")
    f = behind(c, "max", 620, 420, 420, (22, 0, "open", 180), (22, -6, "open"), "worried", look=-.8, role="chef")
    drops(c, f, 1)
    desk(c, 470, 420, 800)
    f = who(c, "ivy", 180, 580, 430, "hip", (18, -6, "point"), "shout", look=.9)
    say(c, 350, 90, 270, 130, (230, 180))
    cake(c, 300, 140, 110, 4)
    clock_(c, 420, 90, 44, 12, 50)
    noc(c, 520, 200, 36)


# tie into = liên quan chặt chẽ đến, kết nối với
@s("Daily/Part 7/assets/vocabulary-tieinto.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 350)
    c.rrect(60, 250, 300, 470, BLUE, r=16, **F)
    chart(c, 90, 280, 270, 440, (.2, .4, .7, 1), WHITE, 9, False)
    c.rrect(500, 250, 740, 470, ORANGE, r=16, **F)
    horn(c, 600, 370, 80, -10, WHITE)
    c.stroke([(300, 360), (350, 390), (400, 360), (430, 330), (400, 310), (370, 330), (400, 372), (450, 390), (500, 360)], BROWN, w=15, smooth=True)
    c.oval(400, 356, 24, 20, tint(BROWN, .12), **F)
    [c.poly([(x - 20, 470), (x + 20, 470), (x + 20, 566), (x - 20, 566)], tint(col, .15), **F) for x, col in ((120, BLUE), (240, BLUE), (560, ORANGE), (680, ORANGE))]
    for x, d in ((180, 1), (620, -1)):
        emoji(c, x, 150, 44, "happy")
    curve(c, (240, 140), (560, 140), -40, GREEN, 9, 26)
    curve(c, (560, 180), (240, 180), -20, GREEN, 9, 26)


# It appears = có vẻ như
@s("Daily/Part 7/assets/vocabulary-itappears.webp")
def _(c):
    full(c, "#c9d6ea", "#a3c79a", 460)
    [cloud(c, x, y, k, col) for x, y, k, col in ((620, 120, 2.0, "#6a7898"), (430, 80, 1.3, "#8593b3"), (740, 210, 1.2, "#5f6b8c"))]
    sun(c, 90, 90, 34)
    f = who(c, "hal", 260, 585, 430, "chin", (22, -10, "open", -30), "think", look=.9)
    thought(c, 180, 100, 190, 120, (220, 180))
    umbrella(c, 180, 118, 50, RED, 40)
    x, y = f["hands"][1]
    [c.oval(a, b, 5, 8, "#5f9bd6", **F) for a, b in ((x + 12, y - 40), (600, 260), (680, 300))]
    qm(c, 262, 70, 46, ORANGE, 8)
    bush_tree(c, 640, 500, 150)


# consecutive = liên tiếp
@s("Daily/Part 7/assets/vocabulary-consecutive.webp")
def _(c):
    blob(c)
    box_(c, 60, 120, 740, 330, WHITE, 16)
    c.poly(rect_pts(60, 120, 740, 180), BLUE, **F)
    for i, t in enumerate(("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")):
        x = 112 + i * 96
        c.text((x, 150), t, 28, color=WHITE)
        c.rrect(x - 38, 200, x + 38, 310, GREEN if i < 5 else "#e6ebf5", r=12, **F)
        if i < 5:
            tick(c, x, 255, 40, WHITE)
        if i < 4:
            seg(c, x + 38, 255, x + 58, 255, GREEN, 14)
    ground(c, 400, 580, 200)
    who(c, "jo", 400, 575, 225, "cheer", "cheer", "laugh", sleeves="short", hat_="band")
    fire(c, 160, 550, 120)
    c.text((160, 510), "5", 50, color=WHITE)
    medal(c, 640, 470, 50)


# seamless = liền mạch, không bị gián đoạn
@s("Daily/Part 7/assets/vocabulary-seamless.webp")
def _(c):
    full(c, SKY, "#e58a5f", 430)
    [seg(c, -5, y, 805, y, WHITE, 5) for y in (480, 550)]
    city(c, 430, "#cfe0f3", 4)
    f = who(c, "kim", 230, 570, 420, (18, 4, "fist"), (25, 4, "grip"), "happy", look=.9, legs="run", sleeves="short", lean=6)
    g = who(c, "bo", 540, 570, 420, (24, 4, "grip"), (17, -4, "fist"), "smile", look=-.5, legs="run", sleeves="short", lean=6)
    (x, y), (a, b) = f["hands"][1], g["hands"][0]
    c.tube([(x - 10, y + 2), (a + 10, b + 2)], 16, 16, YELLOW, **F)
    speed(c, 100, 330, 4, 70, 34)
    curve(c, (120, 130), (700, 130), -50, GREEN, 13, 36)


# all the way up = hoàn toàn, đến tận cùng/mức tối đa
@s("Daily/Part 7/assets/vocabulary-allthewayup.webp")
def _(c):
    outdoor(c, 480, sun_=(100, 90), clouds=((640, 90, 1.1), (300, 180, .7)))
    tower(c, 420, 560, 200, 420, "#9db4e0", 4, 9)
    leader(c, [(270, 540), (270, 150)], RED, w=20, head=52)
    who(c, "eva", 420, 142, 120, "cheer", "cheer", "laugh")
    flag(c, 490, 142, 70, RED)
    for i in range(6):
        c.text((580, 530 - i * 72), str(i * 10 or 1), 34 if i < 5 else 50, color=STEEL if i < 5 else RED)
    who(c, "leo", 130, 580, 260, "up", "hip", "surprised", look=.8)


# remainder = phần còn lại
@s("Daily/Part 7/assets/vocabulary-remainder.webp")
def _(c):
    blob(c)
    c.rrect(60, 130, 740, 230, "#fff1c4", r=20, **F)
    c.rrect(60, 130, 264, 230, "#c9cfdf", r=20, **F)
    c.poly(rect_pts(240, 130, 264, 230), "#c9cfdf", **F)
    c.text((162, 181), "PAID", 40, color=WHITE)
    c.text((500, 181), "$700", 60, color=RED)
    c.stroke(rr(262, 126, 744, 234, 20), RED, w=8, closed=True)
    ground(c, 220, 574, 130)
    f = who(c, "cy", 210, 566, 300, "chin", (22, -4, "point"), "think", look=.8)
    for i in range(10):
        x = 380 + (i % 5) * 84
        y = 400 + (i // 5) * 110
        if i < 3:
            c.stroke(ellipse_pts(x, y, 32, 32, 26), "#aab4cc", w=4, closed=True)
        else:
            coin(c, x, y, 34)


# preparations are well under way = công tác chuẩn bị đang tiến triển tốt
@s("Daily/Part 7/assets/vocabulary-underway.webp")
def _(c):
    full(c, "#fdeef3", "#e3bd92", 490)
    [c.stroke([(x, 60), (x + 100, 110), (x + 200, 60)], NAVY, w=4, smooth=True) for x in (0, 200, 400)]
    [c.poly([(20 + i * 40, 74 + 30 * abs(math.sin((i + .4) * math.pi / 5))), (50 + i * 40, 74 + 30 * abs(math.sin((i + .9) * math.pi / 5))), (36 + i * 40, 124 + 30 * abs(math.sin((i + .6) * math.pi / 5)))], (RED, YELLOW, BLUE, GREEN)[i % 4], **F) for i in range(14)]
    ladder(c, 640, 570, 380, 80)
    f = who(c, "max", 640, 450, 330, "cheer", "down", "happy", look=-.6)
    x, y = f["hands"][0]
    c.poly(rect_pts(150, 440, 430, 456), WHITE, **F)
    c.poly(rect_pts(160, 456, 420, 575), "#f7dce6", **F)
    cake(c, 230, 440, 90, 0)
    [glass(c, 310 + i * 36, 440, 50) for i in range(3)]
    f = who(c, "fay", 80, 580, 380, "hip", (18, 4, "grip"), "smile", look=.8)
    x, y = f["hands"][1]
    plate(c, x + 20, y, 70)
    f = who(c, "di", 500, 580, 370, (13, 12, "grip"), "up", "smile", look=.4)
    x, y = f["hands"][0]
    clipb(c, x - 6, y - 6, 70, 90, -6, 4, "vvv ")
    c.rrect(130, 150, 430, 206, WHITE, r=20, **F)
    progress(c, 148, 178, 350, .75, 26)
    c.text((392, 179), "75%", 28, color=GREEN)


# due in no small part to = phần lớn là nhờ vào, một phần không nhỏ là do
@s("Daily/Part 7/assets/vocabulary-duetopart.webp")
def _(c):
    blob(c, "#fff3d6")
    ground(c, 330, 574, 280)
    f = who(c, "bo", 400, 566, 420, "point", "up", "laugh", look=-.6, sleeves="short", top=RED, hat_="band")
    x, y = f["hands"][1]
    trophy(c, x, y + 8, 120)
    who(c, "nan", 170, 566, 380, "chest", "down", "happy", look=.9, top=BLUE, hat_="cap")
    pie(c, 660, 390, 110, (75, 25), (BLUE, "#dfe4ef"))
    bust(c, "nan", 680, 410, 44, "happy", WHITE, hat_="cap")
    heart(c, 270, 220, 24)


# poetry = thơ ca
@s("Daily/Part 7/assets/vocabulary-poetry.webp")
def _(c):
    full(c, "#38306b")
    [c.oval(40 + i * 83 % 740, 30 + i * 57 % 240, 3, 3, "#fff4cf", **F) for i in range(18)]
    moon(c, 660, 100, 44)
    c.poly(rect_pts(-5, 520, 805, 605), "#5b4a8a", **F)
    openbook(c, 480, 440, 420, "#8e2f38", ink="#fdf8ee")
    [c.stroke([(310, y), (400 + (i % 2) * 24, y + 6)], "#b9a6d9", w=6) for i, y in enumerate(range(350, 440, 22))]
    [c.stroke([(530, y + 6), (620 + (i % 2) * 24, y)], "#b9a6d9", w=6) for i, y in enumerate(range(350, 440, 22))]
    c.tube([(600, 330), (650, 230), (740, 180)], 4, 34, "#f3f6fc", **F)
    c.stroke([(596, 338), (650, 236), (730, 186)], "#aab4cc", w=4, smooth=True)
    f = who(c, "ivy", 160, 580, 400, "chest", "upopen", "sleep", look=.7, top=RED, skirt=RED)
    [heart(c, x, y, r, col) for x, y, r, col in ((330, 230, 22, RED), (400, 170, 16, PINK), (300, 150, 13, PINK))]
    note(c, 460, 230, 36, YELLOW)
    star(c, 520, 170, 14, YELLOW)


# grime = lớp bẩn bám chặt, dính
@s("Daily/Part 7/assets/vocabulary-grime.webp")
def _(c):
    full(c, "#dfeef0")
    for x in range(0, 800, 133):
        for y in range(0, 600, 120):
            c.rrect(x + 4, y + 4, x + 129, y + 116, "#f3f9fa", r=4, **F)
    r = random.Random(8)
    c.shape([(-20, 120), (180, 60), (420, 130), (640, 80), (830, 180), (830, 520), (600, 560), (340, 500), (120, 560), (-20, 460)], "#5f5a4c", **F)
    for _ in range(46):
        c.oval(r.randint(0, 800), r.randint(130, 520), r.randint(8, 30), r.randint(6, 22), ("#4a463b", "#6f6a58", "#3a372f")[r.randint(0, 2)], **F)
    [c.tube([(x, 140), (x + 4, 240 + d), (x + 2, 330 + d)], 16, 9, "#3a372f", **F) for x, d in ((90, 0), (230, 40), (680, 20))]
    c.stroke([(300, 420), (420, 300), (520, 360), (640, 230)], "#f3f9fa", w=86, smooth=True)
    [c.oval(x, y, q, q, WHITE, **F) for x, y, q in ((640, 230, 34), (600, 270, 24), (680, 260, 22), (630, 190, 20))]
    c.rrect(596, 200, 716, 266, YELLOW, r=10, angle=-30, **F)
    hand(c, 676, 268, 13, 250, "grip", "#62b0e8")
    c.tube([(820, 480), (690, 288)], 60, 44, "#62b0e8", **F)


# dust = lớp bụi mịn, khô
@s("Daily/Part 7/assets/vocabulary-dust.webp")
def _(c):
    full(c, "#efe6d8")
    [c.rrect(280, y, 790, y + 26, BROWN, r=4, **F) for y in (250, 500)]
    books(c, 380, 250, 4, 130)
    clock_(c, 540, 190, 56, 3, 0)
    frame(c, 700, 180, 110, 120)
    r = random.Random(3)
    c.shape([(280, 252), (330, 234), (400, 246), (470, 236), (560, 246), (650, 234), (740, 246), (790, 238), (790, 258), (280, 258)], "#c9c3b8", **F)
    [cloud(c, x, y, k, "#c9c3b8") for x, y, k in ((470, 484, .55), (640, 478, .7), (330, 490, .4))]
    [c.oval(r.randint(260, 790), r.randint(270, 480), r.randint(2, 5), r.randint(2, 5), "#b3ab9c", **F) for _ in range(50)]
    f = who(c, "di", 150, 590, 440, "cheek", (22, -7, "grip"), "pain", look=.7, role="cleaner")
    x, y = f["hands"][1]
    seg(c, x, y, x + 50, y - 34, BROWN, 9)
    [c.oval(x + 60 + a, y - 44 + b, 24, 20, PURPLE, **F) for a, b in ((0, 0), (24, -14), (44, -30), (30, 6), (54, -10))]
    say(c, 150, 90, 190, 86, (150, 150), "Achoo!", size=36)


# essence = bản chất, cốt lõi
@s("Daily/Part 7/assets/vocabulary-essence.webp")
def _(c):
    full(c, "#1f2a55")
    [c.oval(400, 290, q, q, col, **F) for q, col in ((250, "#7a4fb8"), (200, "#a566c9"), (150, "#e07fb0"), (100, "#ffb27a"), (62, "#ffe08a"))]
    marks(c, 400, 290, -90, 66, 94, 12, 30, "#fff6d6", 7)
    heart(c, 400, 292, 40, RED)
    f = who(c, "cy", 110, 600, 300, "chin", (26, -14, "point"), "love", look=.9)
    leader(c, [(660, 120), (470, 250)], WHITE, w=10, head=30)


# How so = Tại sao vậy, sao lại thế
@s("Daily/Part 7/assets/vocabulary-howso.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 330)
    who(c, "max", 200, 566, 385, "shrug", "point", "neutral", look=.9)
    say(c, 170, 80, 260, 100, (200, 150))
    shop(c, 100, 116, 56, 60, "#fbe3bd", None, RED)
    chart(c, 150, 44, 270, 116, (1, .7, .4, .1), RED, 7, False)
    f = who(c, "fay", 560, 566, 385, "shrug", "chin", "confused", look=-.9, lean=-4)
    say(c, 610, 80, 220, 110, (580, 160), "Why?", size=54, ink=ORANGE)


# Four out of five = bốn trên năm
@s("Daily/Part 7/assets/vocabulary-fouroutoffive.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 370)
    for i, n in enumerate(("cy", "jo", "eva", "max", "hal")):
        x = 110 + i * 145
        a = dict(top=GREEN) if i < 4 else dict(top="#b9bfce", bottom="#8b93ad")
        who(c, n, x, 566, 370, "down" if i < 4 else "cross", "thumb" if i < 4 else "cross", ("happy", "smile", "laugh", "happy", "neutral")[i], look=0, **a)
        (okc(c, x, 130, 36) if i < 4 else noc(c, x, 130, 36, "#b9bfce"))


# critique = sự phê bình; phê bình, đánh giá
@s("Daily/Part 7/assets/vocabulary-critique.webp")
def _(c):
    full(c, "#f3efe6", "#c9b3a0", 490)
    frame(c, 500, 200, 300, 240, GOLD, "hills")
    f = who(c, "gus", 180, 580, 420, "chin", (15, 12, "grip"), "think", look=.9, jacket=PURPLE)
    x, y = f["hands"][1]
    clipb(c, x + 24, y - 4, 110, 140, 6, 0)
    for i, m in enumerate("+-+"):
        c.text((x - 6 - i * 3, y - 36 + i * 32), m, 40, color=GREEN if m == "+" else RED)
        seg(c, x + 14 - i * 3, y - 36 + i * 32, x + 58 - i * 3, y - 32 + i * 32, GREY, 7)
    who(c, "bo", 660, 580, 400, "chest", "head", "worried", look=-.9, role="artist")
    [c.oval(x, y, 20, 20, col, **F) for x, y, col in ((440, 170, GREEN), (590, 260, RED))]
    tick(c, 440, 170, 20, WHITE)
    xmark(c, 590, 260, 18, WHITE)


# If that is the case = Nếu đúng là như vậy, nếu quả thật là vậy
@s("Daily/Part 7/assets/vocabulary-ifthatisthecase.webp")
def _(c):
    blob(c)
    c.oval(110, 300, 80, 80, "#dfe6f5", **F)
    cloud(c, 110, 280, .8, "#74829f")
    rain(c, 70, 160, 306, 350, 6)
    qm(c, 110, 170, 70, NAVY)
    for y, col, t in ((160, GREEN, "YES"), (440, RED, "NO")):
        c.stroke([(200, 300), (270, y), (330, y)], "#b9c3d8", w=14, smooth=True)
        leader(c, [(420, y), (490, y)], "#b9c3d8", w=14, head=36)
        c.rrect(320, y - 32, 420, y + 32, col, r=14, **F)
        c.text((370, y + 1), t, 38, color=WHITE)
    c.rrect(510, 40, 780, 290, "#c9d6ea", r=20, **F)
    c.rrect(510, 320, 780, 570, "#ffe9bf", r=20, **F)
    rain(c, 530, 760, 60, 270, 12)
    f = who(c, "an", 640, 282, 190, "down", (6, -8, "grip"), "smile")
    x, y = f["hands"][1]
    umbrella(c, x, y - 40, 70, RED, 46)
    sun(c, 730, 370, 24)
    who(c, "an", 640, 562, 200, "wave", "hip", "cool", sleeves="short")


# concretize = cụ thể hóa, hiện thực hóa
@s("Daily/Part 7/assets/vocabulary-concretize.webp")
def _(c):
    split(c, "#eaf0fb", SKY)
    c.poly(rect_pts(404, 480, 805, 605), GRASS, **F)
    thought(c, 210, 170, 330, 250, (190, 330))
    c.stroke([(130, 180), (210, 110), (290, 180), (270, 180), (270, 250), (150, 250), (150, 180), (130, 180)], BLUE, w=6)
    c.stroke(rect_pts(196, 200, 226, 250), BLUE, w=5, closed=True)
    c.stroke(rect_pts(160, 196, 184, 220), BLUE, w=4, closed=True)
    who(c, "eva", 190, 590, 260, "hip", "finger", "happy", look=.8, hat_="hard")
    house(c, 600, 530, 300, "#fbe3bd", RED)
    bush_tree(c, 760, 540, 130)
    c.oval(400, 300, 42, 42, ORANGE, **F)
    leader(c, [(376, 300), (412, 300)], WHITE, w=11, head=26)
    hammer(c, 470, 560, 90, -40)


# appointment = bổ nhiệm
@s("Daily/Part 7/assets/vocabulary-appointment.webp")
def _(c):
    full(c, "#e9eef8", "#c3cade", 490)
    door(c, 640, 540, 170, 380, BROWN)
    c.rrect(570, 260, 710, 310, GOLD, r=6, **F)
    c.text((640, 286), "DIRECTOR", 26, color=NAVY)
    f = who(c, "gus", 170, 580, 420, "hip", (25, 3, "grip"), "happy", look=.9, role="suit")
    x, y = f["hands"][1]
    key(c, x + 4, y - 20, 90, -60)
    g = who(c, "cy", 420, 580, 410, (17, 2, "open"), "chest", "laugh", look=-.8, role="lady", jacket=RED)
    star(c, 420, 100, 30)
    confetti(c, 300, 560, 30, 170, 24)


# small-scale = quy mô nhỏ
@s("Daily/Part 7/assets/vocabulary-smallscale.webp")
def _(c):
    full(c, "#e8f3fb", GRASS, 440)
    factory(c, 610, 440, 330, "#d3dbea", "#e3e8f2")
    awning(c, 60, 330, 260, 44, GREEN)
    [seg(c, x, 260, x, 520, BROWN, 9) for x in (74, 316)]
    behind(c, "nan", 195, 430, 300, "front", "wave", "happy", look=.4, role="clerk")
    c.poly(rect_pts(60, 430, 330, 560), WOOD, **F)
    [c.rrect(90 + i * 62, 380, 128 + i * 62, 430, col, r=8, **F) for i, col in enumerate((RED, ORANGE, YELLOW)) if i != 1]
    [c.rrect(94 + i * 62, 370, 124 + i * 62, 382, DARK, r=2, **F) for i in (0, 2)]
    [bush_tree(c, x, 580, 90, GREEN) for x in (420, 500)]
    ring(c, 195, 400, 170, 170, ORANGE, 8)


# boast = tự hào / sở hữu, có
@s("Daily/Part 7/assets/vocabulary-boast.webp")
def _(c):
    full(c, SKY, "#f3dfa6", 440)
    tower(c, 520, 450, 330, 330, "#fbe3bd", 6, 5, win="#a9d4f0")
    c.rrect(420, 60, 620, 122, NAVY, r=10, **F)
    c.text((520, 92), "HOTEL", 46, color=WHITE)
    stars(c, 520, 36, 5, 16, 36)
    c.oval(560, 530, 220, 52, "#e6edf8", **F)
    c.oval(560, 528, 200, 42, "#4fb4de", **F)
    [c.stroke([(x, 524), (x + 18, 516), (x + 36, 524), (x + 54, 516)], WHITE, w=4, smooth=True) for x in (430, 560, 640)]
    palm(c, 750, 470, 230)
    umbrella(c, 330, 440, 60, RED, 90)
    who(c, "hal", 160, 585, 430, "chest", "upopen", "laugh", look=.8, role="suit")


# wearability = tính ứng dụng, thực tế của sản phẩm
@s("Daily/Part 7/assets/vocabulary-wearability.webp")
def _(c):
    split(c, "#f3e6f7", "#e4f5ea")
    ground(c, 200, 574, 130)
    ground(c, 600, 574, 150)
    c.poly([(80, 566), (320, 566), (250, 300), (150, 300)], PURPLE, **F)
    f = who(c, "ivy", 200, 566, 400, "shrug", "shrug", "pain", legs="none", top=PURPLE)
    x, y = f["top"][0], f["top"][1]
    [c.poly([(200 + a * 26, 330), (200 + a * 60, 250 - 20 * (abs(a) < 2)), (200 + a * 40, 350)], GOLD, **F) for a in (-2, -1, 1, 2)]
    c.poly([(150, y + 6), (250, y + 6), (236, y - 90), (200, y - 50), (164, y - 90)], GOLD, **F)
    [c.oval(q, w, 12, 12, RED, **F) for q, w in ((130, 500), (200, 460), (270, 500), (200, 540))]
    noc(c, 330, 90, 36)
    who(c, "ivy", 600, 566, 410, "wave", (14, 6, "fist"), "happy", look=.4, legs="walk", top=BLUE, bottom="#5f7fb5", shoes=ORANGE)
    okc(c, 730, 90, 36)


# reinstate = khôi phục lại
@s("Daily/Part 7/assets/vocabulary-reinstate.webp")
def _(c):
    split(c, "#e3e6ee", "#e4f5ea")
    f = who(c, "leo", 190, 580, 390, (6, 10, "grip"), (6, 10, "grip"), "sad", look=-.8, legs="walk", role="suit", jacket="#8b93ad")
    box(c, 190, 440, 130, 90, open_=True)
    plant(c, 210, 360, 60)
    leader(c, [(150, 90), (60, 90)], RED, w=14, head=38)
    f = who(c, "ivy", 700, 580, 380, (21, 4, "grip"), "hip", "happy", look=-.9, role="lady")
    x, y = f["hands"][0]
    g = who(c, "leo", 510, 580, 390, "cheer", (13, 6, "open"), "laugh", look=.8, role="suit")
    idcard(c, x - 10, y + 10, 60, "leo")
    curve(c, (280, 100), (540, 100), -50, GREEN, 14, 38)


# win over = thuyết phục được, chinh phục được
@s("Daily/Part 7/assets/vocabulary-winover.webp")
def _(c):
    blob(c, "#fdeef3")
    ground(c, 400, 574, 350)
    f = who(c, "cy", 180, 566, 430, "chest", "give", "happy", look=.9, role="lady", jacket=RED)
    for i, (n, x, m, fc) in enumerate((("gus", 420, "cross", "happy"), ("max", 560, "chest", "love"), ("nan", 690, "clap", "love"))):
        who(c, n, x, 566, 400, m, m, fc, look=-.9)
    for i, m in enumerate(("angry", "sad", "smile", "happy")):
        emoji(c, 330 + i * 120, 90, 36, m, ("#ff9b8a", "#ffc48a", YELLOW, "#ffd84a")[i])
    [leader(c, [(374 + i * 120, 90), (408 + i * 120, 90)], NAVY, w=7, head=18) for i in range(3)]
    [heart(c, x, y, s_) for x, y, s_ in ((300, 260, 22), (330, 210, 15), (480, 180, 16))]


# draw up something = soạn thảo
@s("Daily/Part 7/assets/vocabulary-drawup.webp")
def _(c):
    room(c, "#f3efe6", "#c98a5e")
    shelf(c, 30, 40, 230, 280, 3)
    desk(c, 60, 470, 740, WOOD, 595)
    c.rrect(250, 60, 600, 560, WHITE, r=5, **F)
    c.stroke(rr(250, 60, 600, 560, 5), LINE, w=4, closed=True)
    c.text((425, 104), "CONTRACT", 44, color=NAVY)
    for i in range(4):
        seg(c, 280, 156 + i * 32, 570 - (i % 2) * 50, 156 + i * 32, NAVY, 8)
    seg(c, 280, 284, 420, 284, NAVY, 8)
    [seg(c, 280, y, 570, y, "#dfe5f2", 5) for y in (330, 370, 410, 450, 490, 530)]
    c.line([(286, 252), (400, 252)], RED, w=5)
    pen(c, 424, 288, 150, -56, BLUE)
    c.tube([(840, 444), (544, 296)], 84, 60, NAVY, **F)
    c.poly([(531, 256), (552, 267), (522, 325), (501, 314)], "#a9c4ee", **F)
    hand(c, 516, 286, 15, 207, "grip", SKIN[1])


# accrue = tích lũy, tăng dần theo thời gian
@s("Daily/Part 7/assets/vocabulary-accrue.webp")
def _(c):
    blob(c, "#e4f5ea")
    c.rrect(40, 500, 760, 524, WOOD, r=6, **F)
    for i, k in enumerate((1, 3, 6, 10)):
        x = 130 + i * 180
        c.rrect(x - 64, 310, x + 64, 500, "#dcecf8", r=22, **F)
        c.rrect(x - 54, 290, x + 54, 316, NAVY, r=8, **F)
        for j in range(k):
            coin(c, x - 40 + (j % 3) * 40, 480 - (j // 3) * 40, 18)
        c.text((x, 556), ("Jan", "Apr", "Aug", "Dec")[i], 32, color=NAVY)
        if i < 3:
            c.text((x + 90, 400), "+", 60, color=GREEN)
    curve(c, (120, 230), (690, 110), -50, GREEN, 13, 38)
    c.text((330, 80), "+5%", 50, color=GREEN)


# outlet = cơ quan truyền thông (tin tức)
@s("Daily/Part 7/assets/vocabulary-outlet.webp")
def _(c):
    full(c, "#25306b")
    [c.rrect((20, 20, 624, 624)[i], (120, 260, 120, 260)[i], (176, 176, 780, 780)[i], (240, 380, 240, 380)[i], (BLUE, RED, TEAL, PURPLE)[i], r=10, **F) for i in range(4)]
    world(c, 98, 182, 126, WHITE)
    chart(c, 42, 280, 154, 360, (.2, .6, .4, .9), WHITE, 6, False)
    mic(c, 702, 170, 90)
    hall(c, 702, 360, 110, WHITE)
    c.rrect(200, 24, 600, 104, WHITE, r=12, **F)
    c.text((400, 65), "NEWS", 78, color=RED)
    behind(c, "hal", 290, 440, 330, "front", "front", "smile", role="suit")
    behind(c, "cy", 500, 440, 320, "front", "front", "happy", role="lady", jacket=RED)
    desk(c, 130, 440, 670, "#4b5aa0", 610)
    camera(c, 120, 480, 150)
    tripod(c, 120, 520, 610)


# Customer Service Appreciation Week = Tuần lễ tri ân bộ phận chăm sóc khách hàng
@s("Daily/Part 7/assets/vocabulary-csweek.webp")
def _(c):
    full(c, "#fff1dc", "#e3bd92", 500)
    c.rrect(200, 20, 600, 100, PURPLE, r=12, **F)
    c.text((400, 61), "THANK YOU!", 58, color=WHITE)
    [balloon(c, x, y, 36, col) for x, y, col in ((60, 120, RED), (130, 90, YELLOW), (670, 90, BLUE), (740, 130, GREEN))]
    confetti(c, 160, 640, 110, 260, 30)
    f = behind(c, "eva", 260, 450, 370, "cheek", "chest", "laugh", hat_="headset", top=TEAL)
    behind(c, "jo", 540, 450, 380, "chest", "cheer", "love", hat_="headset", top=TEAL)
    desk(c, 120, 450, 680, by=600)
    laptop(c, 400, 450, 130, back=True)
    [flower(c, 170 + i * 16, 450, 100 + (i % 2) * 14, col, 14) for i, col in enumerate((RED, YELLOW, PINK))]
    c.rrect(160, 410, 212, 450, BLUE, r=6, **F)
    gift(c, 625, 450, 70, RED)


# moderation = sự điều độ, chừng mực; sự điều phối
@s("Daily/Part 7/assets/vocabulary-moderation.webp")
def _(c):
    blob(c, "#e4f5ea")
    f = behind(c, "di", 230, 420, 440, (12, 6, "grip"), (20, -4, "open", -90), "happy", look=.3)
    x, y = f["hands"][0]
    cookie(c, x - 16, y - 24, 26)
    desk(c, 40, 420, 760)
    plate(c, 590, 412, 260)
    [cookie(c, 510 + i * 40, 386, 24) for i in range(5)]
    [cookie(c, 530 + i * 40, 350, 24) for i in range(4)]
    cake(c, 590, 330, 130, 3)
    [cookie(c, x, 320, 18) for x in (500, 680)]
    c.poly(ellipse_pts(400, 130, 110, 110, 40, 180, 360), "#dfe4ef", **F)
    [c.poly(ellipse_pts(400, 130, 104, 104, 16, 180 + i * 60, 240 + i * 60) + ellipse_pts(400, 130, 62, 62, 16, 180 + i * 60, 240 + i * 60)[::-1], col, **F) for i, col in enumerate(("#a9c6f2", GREEN, "#f2a49c"))]
    c.poly([(392, 130), (408, 130), (400, 46)], NAVY, **F)
    c.oval(400, 130, 12, 12, NAVY, **F)


# unusually low = mức thấp bất thường
@s("Daily/Part 7/assets/vocabulary-unusuallylow.webp")
def _(c):
    blob(c)
    board(c, 270, 60, 770, 460)
    for i, v in enumerate((.8, .86, .78, .9, .08, .84)):
        c.rrect(306 + i * 76, 420 - v * 320, 356 + i * 76, 420, RED if i == 4 else BLUE, r=6, **F)
    seg(c, 290, 422, 752, 422, GREY, 5)
    ring(c, 635, 400, 50, 44, RED, 8)
    c.text((635, 300), "?!", 80, color=RED)
    ground(c, 140, 574, 110)
    who(c, "max", 140, 566, 430, "head", "point", "surprised", look=.9)


# be driven by = được thúc đẩy bởi, bị chi phối bởi
@s("Daily/Part 7/assets/vocabulary-drivenby.webp")
def _(c):
    blob(c)
    cog(c, 260, 350, 170, BLUE, 12, 0)
    c.oval(260, 350, 104, 104, WHITE, **F)
    cart(c, 262, 410, 120)
    cog(c, 520, 230, 105, ORANGE, 9, 12)
    c.oval(520, 230, 62, 62, WHITE, **F)
    chart(c, 486, 196, 556, 262, (.1, .4, .6, 1), GREEN, 8, False)
    c.stroke(ellipse_pts(260, 350, 196, 196, 24, 140, 220), NAVY, w=9)
    leader(c, [(116, 224), (134, 200)], NAVY, w=9, head=30)
    leader(c, [(690, 420), (690, 130)], GREEN, w=22, head=58)


# coupled with = kết hợp với, cùng với, đi đôi với
@s("Daily/Part 7/assets/vocabulary-coupledwith.webp")
def _(c):
    full(c, "#e9eef8", "#b9c6a8", 450)
    rails(c, 520)
    for x0, x1, col, t in ((60, 340, RED, "PRICES"), (430, 710, BLUE, "WAGES")):
        c.rrect(x0, 280, x1, 470, col, r=14, **F)
        [wheel(c, x, 484, 30) for x in (x0 + 60, x1 - 60)]
        c.text(((x0 + x1) / 2 - 30, 380), t, 48, color=WHITE)
    leader(c, [(305, 420), (305, 320)], WHITE, w=12, head=34)
    leader(c, [(675, 320), (675, 420)], WHITE, w=12, head=34)
    chain(c, 344, 440, 428, 440, 11)
    ring(c, 386, 440, 70, 60, ORANGE, 8)
    for n, x, h in (("an", 220, 230), ("di", 330, 220), ("girl", 430, 150)):
        pass
    pig(c, 200, 270, 130)
    c.stroke([(190, 180), (205, 205), (190, 225), (206, 250)], DARK, w=4)
    bill(c, 560, 230, 100, -14)
    [cloud(c, x, 90, 1, "#c3cbdd") for x in (130, 640)]
    emoji(c, 386, 150, 50, "sad")


# inclusion = sự bao gồm
@s("Daily/Part 7/assets/vocabulary-inclusion.webp")
def _(c):
    full(c, "#fdf0dc")
    c.oval(330, 330, 300, 250, "#ffe1ac", **F)
    c.stroke(ellipse_pts(330, 330, 300, 250, 60, 22, 338), ORANGE, w=9)
    for n, x, y, h, l, r in (("nan", 130, 440, 290, "down", "wave"), ("jo", 250, 400, 320, "down", "cheer"), ("cy", 370, 400, 310, "cheer", "down")):
        who(c, n, x, y, h, l, r, "happy", look=.9)
    sitside(c, "bo", 220, 488, 232, "bend", 1, "laugh", (.27, -.2))
    hand(c, 277, 404, 2.7, -44, "open", CAST["bo"]["skin"])
    wheelchair(c, 226, 566, 170, BLUE)
    who(c, "an", 460, 540, 340, "hip", (25, 0, "open"), "happy", look=.9)
    who(c, "kim", 690, 550, 340, (22, 0, "open", 190), "down", "smile", look=-.9)
    leader(c, [(720, 140), (600, 180)], GREEN, w=14, head=38)


# their own = của riêng họ, của chính họ
@s("Daily/Part 7/assets/vocabulary-theirown.webp")
def _(c):
    outdoor(c, 440, sun_=(90, 90), clouds=((680, 80, .9),))
    shop(c, 400, 540, 400, 400, "#fbe3bd", "TOM & MIA'S", RED, goods=lambda a, b, e, d: [cup(c, a + 24 + i * 44, d, 46, col) for i, col in enumerate((RED, GREEN, ORANGE))])
    f = who(c, "max", 140, 585, 380, "cheer", "hip", "laugh", look=.6, role="clerk")
    f = who(c, "cy", 660, 585, 370, (9, -12, "grip"), "hip", "happy", look=-.6, role="clerk", apron=RED)
    x, y = f["hands"][0]
    key(c, x - 4, y - 14, 70, -70)
    heart(c, 720, 200, 26)


# necessarily reflect the opinions = không nhất thiết phản ánh các ý kiến
@s("Daily/Part 7/assets/vocabulary-reflectopinions.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 360)
    f = who(c, "bo", 180, 566, 400, "hip", "wave", "shout", look=.9)
    say(c, 250, 90, 210, 120, (190, 170))
    c.oval(210, 90, 34, 34, RED, **F)
    heart(c, 290, 90, 30)
    micstand(c, 290, 566, 300)
    tower(c, 640, 566, 190, 330, "#9db4e0", 4, 5)
    say(c, 620, 100, 210, 120, (640, 220))
    c.rrect(560, 70, 620, 130, BLUE, r=6, **F)
    star(c, 670, 100, 34, GREEN)
    c.oval(430, 100, 48, 48, NAVY, **F)
    c.text((430, 100), "≠", 66, color=WHITE)


# constitute = cấu thành, tạo nên, được coi là
@s("Daily/Part 7/assets/vocabulary-constitute.webp")
def _(c):
    blob(c)
    for i in range(10):
        x = 104 + (i % 5) * 84
        y = 250 + (i // 5) * 250
        w = i in (0, 2, 4, 6, 8)
        n = ("cy", "eva", "di", "fay", "kim")[i // 2] if w else ("an", "jo", "max", "bo", "leo")[i // 2]
        who(c, n, x, y, 220, "down", "down", "smile", look=0, **(dict(top=PURPLE) if w else dict(top="#c3cade", bottom="#9aa5c0")))
    pie(c, 650, 290, 120, (48, 52), (PURPLE, "#c3cade"), hole=.5)
    c.text((650, 290), "48%", 46, color=PURPLE)
    bust(c, "cy", 650, 480, 50, "happy", "#e6dcf8", top=PURPLE)


# endorsement = sự chứng thực, sự tán thành, sự bảo trợ (quảng cáo)
@s("Daily/Part 7/assets/vocabulary-endorsement.webp")
def _(c):
    full(c, "#3a3260")
    [c.poly([(x, -5), (x + 60, -5), (x + d + 160, 605), (x + d - 60, 605)], "#514878", **F) for x, d in ((90, 120), (620, -140))]
    f = who(c, "kim", 330, 580, 500, (17, -3, "grip"), "thumb", "happy", look=-.3, top=GOLD, skirt=GOLD, glasses=False)
    x, y = f["hands"][0]
    c.rrect(x - 40, y - 100, x + 20, y + 20, TEAL, r=12, **F)
    c.rrect(x - 24, y - 124, x + 4, y - 96, NAVY, r=5, **F)
    leaf(c, x - 10, y - 40, 30, -50, WHITE)
    stars(c, 600, 90, 5, 26, 60)
    c.oval(620, 260, 80, 80, RED, **F)
    c.text((620, 262), "#1", 74, color=WHITE)
    [camera(c, x, 560, 80, flash=True) for x in (600, 720)]
    [sparkle(c, x, y, 20) for x, y in ((180, 180), (470, 140), (130, 400))]


# assumption = giả định
@s("Daily/Part 7/assets/vocabulary-assumption.webp")
def _(c):
    full(c, "#ffe3ad", "#c99b63", 500)
    c.poly([(60, 470), (420, 60), (800, 60), (800, 500), (60, 500)], "#fff1cf", **F)
    sh = "#8d7a63"
    c.oval(560, 270, 110, 100, sh, **F)
    c.oval(560, 270, 150, 140, sh, **F)
    [c.poly([(560 + a, 160), (560 + a + 30, 90), (560 + a + 60, 160)], sh, **F) for a in (-120, 60)]
    c.shape([(420, 330), (700, 330), (740, 500), (390, 500)], sh, **F)
    [c.poly([(500 + i * 24, 320), (512 + i * 24, 350), (524 + i * 24, 320)], "#fff1cf", **F) for i in range(5)]
    [c.oval(x, 250, 13, 16, "#fff1cf", **F) for x in (515, 605)]
    cat(c, 400, 560, 90, ORANGE)
    c.rrect(230, 540, 270, 570, DARK, r=4, **F)
    c.poly([(270, 545), (300, 535), (300, 575), (270, 565)], YELLOW, **F)
    f = who(c, "an", 130, 585, 400, "cheek", "cheek", "surprised", look=.9)
    drops(c, f)


# shown in = được thể hiện/trình bày trong
@s("Daily/Part 7/assets/vocabulary-shownin.webp")
def _(c):
    full(c, WOOD)
    c.rrect(120, 30, 640, 640, "#fffdf6", r=6, **F)
    [seg(c, 160, 70 + i * 30, 600 - (i % 2) * 90, 70 + i * 30, "#c3cade", 9) for i in range(3)]
    c.rrect(160, 170, 600, 470, "#eaf2fd", r=8, **F)
    chart(c, 190, 200, 570, 430, (.2, .35, .5, .95), GREEN, 11, arrow=True)
    c.text((300, 230), "+20%", 54, color=GREEN)
    [seg(c, 160, 505 + i * 30, 590 - i * 100, 505 + i * 30, "#c3cade", 9) for i in range(2)]
    hand(c, 560, 330, 15, 220, "point", SKIN[2])
    c.tube([(840, 620), (600, 370)], 90, 56, NAVY, **F)
    marks(c, 520, 282, -120, 40, 66, 4, 34, ORANGE, 7)


# We'll get to it soon = Chúng ta sẽ giải quyết việc đó sớm
@s("Daily/Part 7/assets/vocabulary-gettoit.webp")
def _(c):
    full(c, "#e9eef8", "#b9c1d6", 480)
    car(c, 230, 560, 260, BLUE)
    f = who(c, "jo", 330, 585, 400, (18, 14, "grip"), "wave", "happy", look=.8, role="mechanic")
    x, y = f["hands"][0]
    wrench(c, x - 10, y + 6, 70, 200)
    say(c, 480, 90, 210, 100, (370, 200), "Next!", size=48, ink=GREEN)
    [car(c, x, 575, 150, col) for x, col in ((560, RED),)]
    f = who(c, "di", 690, 585, 380, "down", (6, -4, "grip"), "smile", look=-.9)
    clock_(c, 690, 110, 54, 10, 10)
    c.poly(ellipse_pts(690, 110, 40, 40, 10, -90, -30) + [(690, 110)], ORANGE, **F)
    for i, t in enumerate(("1", "2")):
        c.oval((230, 560)[i], (400, 470)[i], 28, 28, (GREEN, ORANGE)[i], **F)
        c.text(((230, 560)[i], (401, 471)[i]), t, 36, color=WHITE)


# shortly = ngay lập tức, chẳng bao lâu
@s("Daily/Part 7/assets/vocabulary-shortly.webp")
def _(c):
    full(c, "#dfeaf8", "#c3cade", 470)
    c.poly(rect_pts(-5, 470, 805, 530), "#8b93ad", **F)
    rails(c, 500)
    c.rrect(200, 40, 620, 170, "#1f2a55", r=14, **F)
    c.text((330, 106), "09:15", 56, color=YELLOW)
    c.text((510, 106), "2 min", 56, color="#62e08a")
    [seg(c, x, -5, x, 40, STEEL, 8) for x in (260, 560)]
    train(c, 470, 505, 780, RED)
    c.poly(rect_pts(-5, 530, 805, 605), "#e6e9f2", **F)
    seg(c, -5, 536, 805, 536, YELLOW, 8)
    who(c, "hal", 120, 595, 340, "down", (9, -2, "grip"), "smile", look=.9, role="suit")
    luggage(c, 200, 595, 90, ORANGE)
    who(c, "eva", 300, 595, 330, "hip", "up", "happy", look=.9)


# commonsense = lẽ thường, sự hiểu biết thông thường
@s("Daily/Part 7/assets/vocabulary-commonsense.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((120, 80, .9),))
    c.poly([(610, 560), (630, 60), (720, 60), (730, 560)], BROWN, **F)
    [c.oval(x, y, 120, 80, GREEN, **F) for x, y in ((680, 40), (760, 90), (590, 30))]
    c.poly([(640, 240), (640, 280), (260, 268), (260, 250)], BROWN, **F)
    [leaf(c, x, y, 34, a) for x, y, a in ((280, 246, -60), (300, 280, 50), (330, 246, -40))]
    f = who(c, "leo", 420, 330, 260, "hip", (24, 6, "grip"), "happy", look=.8, legs="sit")
    x, y = f["hands"][1]
    saw(c, x, 236, 110, 60)
    who(c, "fay", 170, 585, 300, "head", "pointup", "worried", look=.8)
    noc(c, 520, 110, 46)
    c.stroke([(560, 256), (572, 262), (560, 270)], DARK, w=4)


# negate = giảm thiểu, phủ nhận, làm mất hiệu lực
@s("Daily/Part 7/assets/vocabulary-negate.webp")
def _(c):
    split(c, "#e4f5ea", "#fdeae6")
    ground(c, 200, 574, 140)
    ground(c, 610, 574, 150)
    f = who(c, "max", 190, 566, 400, (16, 4, "fist"), (16, 0, "fist"), "tired", look=.8, legs="run", sleeves="short", hat_="band", top=GREEN)
    drops(c, f, -1)
    c.rrect(40, 40, 230, 110, WHITE, r=16, **F)
    c.text((135, 76), "-300 kcal", 34, color=GREEN)
    f = who(c, "max", 620, 566, 400, (12, 4, "grip"), (18, 4, "grip"), "yum", look=.4, sleeves="short", hat_="band", top=GREEN)
    x, y = f["hands"][1]
    burger(c, x + 6, y + 4, 90)
    x, y = f["hands"][0]
    cup(c, x - 6, y + 10, 70)
    c.rrect(570, 40, 770, 110, WHITE, r=16, **F)
    c.text((670, 76), "+300 kcal", 34, color=RED)
    c.stroke([(54, 60), (216, 92)], RED, w=9)
    c.oval(400, 300, 46, 46, NAVY, **F)
    c.text((400, 302), "= 0", 42, color=WHITE)


# contingency plan = kế hoạch dự phòng
@s("Daily/Part 7/assets/vocabulary-contingency.webp")
def _(c):
    full(c, "#dff0fb", GRASS, 330)
    c.poly([(330, 605), (470, 605), (440, 470), (640, 330), (590, 330), (400, 440), (210, 330), (160, 330), (360, 470)], "#7d84a0", **F)
    for x, col, t, a in ((200, "#aab4cc", "A", 0), (600, GREEN, "B", 0)):
        seg(c, x, 330, x, 190, BROWN, 12)
        c.rrect(x - 100, 130, x + 100, 210, col, r=10, **F)
        c.text((x, 171), t, 44, color=WHITE)
    barrier(c, 170, 330, 380, 36)
    xmark(c, 300, 130, 46)
    okc(c, 716, 130, 40)
    [cone(c, x, 400, 50) for x in (150, 340)]
    f = who(c, "eva", 400, 595, 270, "down", "point", "happy", look=.8, legs="walk")
    leader(c, [(480, 420), (560, 366)], YELLOW, w=11, head=32)


# we do our best to avoid = chúng tôi cố gắng hết sức để tránh
@s("Daily/Part 7/assets/vocabulary-dobest.webp")
def _(c):
    room(c, "#fff1dc")
    f = who(c, "jo", 330, 530, 420, (22, 2, "open"), "tray", "worried", look=.5, role="waiter", legs="run", lean=4)
    drops(c, f, -1)
    x, y = f["hands"][1]
    plate(c, x + 6, y - 6, 150)
    cake(c, x + 6, y - 12, 100, 3)
    c.oval(330, 575, 90, 14, "#cda673", **F)
    c.oval(560, 560, 110, 26, "#8fd0ee", **F)
    c.oval(530, 554, 34, 6, "#c9ebfa", **F)
    c.poly([(600, 580), (640, 440), (690, 440), (720, 580)], YELLOW, **F)
    c.poly([(640, 440), (690, 440), (684, 420), (646, 420)], tint(YELLOW, .15), **F)
    c.text((664, 520), "!", 80, color=DARK)
    curve(c, (430, 470), (770, 520), -130, GREEN, 9, 28, True)


# required information = thông tin cần thiết
@s("Daily/Part 7/assets/vocabulary-requiredinfo.webp")
def _(c):
    full(c, "#dfe9fb")
    c.rrect(150, 20, 600, 640, WHITE, r=14, **F)
    c.poly(rect_pts(150, 40, 600, 80), BLUE, **F)
    c.text((375, 58), "FORM", 32, color=WHITE)
    for i, t in enumerate(("Name", "Email", "Phone", "Address")):
        y = 150 + i * 112
        c.text((222, y - 34), t, 32, color=NAVY, anchor="lm")
        if i != 3:
            star(c, 202, y - 36, 14, RED)
        box_(c, 186, y - 12, 560, y + 38, "#f3f6fc", 8, RED if i == 1 else "#b9c6de", 6 if i == 1 else 3)
        if i in (0, 2):
            seg(c, 206, y + 13, 400 - i * 30, y + 13, NAVY, 8)
    c.oval(520, 275, 16, 16, RED, **F)
    c.text((520, 276), "!", 26, color=WHITE)
    hand(c, 610, 330, 13, 216, "grip", SKIN[3])
    pen(c, 586, 316, 150, -54, ORANGE)
    c.tube([(830, 590), (640, 356)], 80, 50, TEAL, **F)


# means = phương tiện, cách thức, phương pháp
@s("Daily/Part 7/assets/vocabulary-means.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 130)
    who(c, "leo", 400, 566, 300, "shrug", "shrug", "think", look=.3)
    for x, y, col in ((130, 160, BLUE), (400, 110, ORANGE), (670, 160, GREEN), (130, 430, PURPLE), (670, 430, RED)):
        c.oval(x, y, 100, 100, mix(col, WHITE, .74), **F)
    bus(c, 130, 200, 140, YELLOW, n=3)
    plane(c, 400, 110, 150, -10)
    bike(c, 670, 205, 140)
    ship(c, 130, 470, 140)
    car(c, 670, 470, 140, RED)
    [leader(c, [(a, b), (d, e)], "#8fa3c9", w=7, head=22) for a, b, d, e in ((330, 300, 236, 220), (400, 256, 400, 224), (470, 300, 564, 220), (320, 400, 244, 414), (480, 400, 556, 414))]


# chairperson = chủ tọa
@s("Daily/Part 7/assets/vocabulary-chairperson.webp")
def _(c):
    full(c, "#eef0f8", "#c9b3a0", 520)
    flag(c, 90, 470, 340, RED)
    for n, x in (("jo", 130), ("di", 250), ("max", 560), ("fay", 680)):
        behind(c, n, x, 450, 270, "front", "front", "smile", look=.8 if x < 400 else -.8, jacket="#7d84a0")
    f = behind(c, "ivy", 405, 420, 380, "front", (17, -8, "grip"), "smile", jacket=NAVY, top="#fdf3e6")
    x, y = f["hands"][1]
    desk(c, 40, 450, 760, WOOD, 605)
    c.rrect(300, 420, 510, 605, tint(WOOD, .12), r=4, **F)
    c.rrect(330, 450, 480, 510, GOLD, r=6, **F)
    c.text((405, 481), "MS. LEE", 32, color=NAVY)
    gavel(c, x, y + 6, 110, -40, False)
    mic(c, 340, 396, 60, 20)


# hold on = chờ đã, đợi chút; giữ chặt, bám chặt
@s("Daily/Part 7/assets/vocabulary-holdon.webp")
def _(c):
    split(c, "#e4f1fb", "#cfdbee")
    ground(c, 200, 574, 130)
    f = who(c, "cy", 200, 566, 430, "phone", (17, -12, "open", -90), "smile", look=.5)
    x, y = f["hands"][0]
    phone(c, x - 4, y - 14, 66, -8)
    hourglass(c, 340, 510, 110)
    [c.stroke([(420, y), (520, y - 8), (640, y + 4), (780, y - 8)], WHITE, w=7, smooth=True) for y in (110, 330, 560)]
    [leaf(c, x, y, 26, a) for x, y, a in ((740, 120, 20), (460, 220, 50), (760, 470, 0))]
    seg(c, 582, -5, 582, 605, STEEL, 22)
    f = who(c, "leo", 640, 540, 400, (17, -9, "none"), "down", "shout", look=-.8, lean=16, legs="run")
    hand(c, 578, 196, 4.6, -10, "grip", SKIN[0])


# adversity = nghịch cảnh
@s("Daily/Part 7/assets/vocabulary-adversity.webp")
def _(c):
    full(c, "#8d9cbd")
    c.poly([(-5, 605), (-5, 540), (800, 180), (805, 605)], "#6b7a55", **F)
    [cloud(c, x, y, k, "#5b6885") for x, y, k in ((150, 80, 1.4), (380, 60, 1.2))]
    rain(c, 20, 520, 130, 420, 34, "#c9dcf2")
    bolt(c, 250, 170, 110)
    sun(c, 610, 76, 44)
    c.oval(470, 220, 108, 104, "#8b7d72", **F)
    c.oval(440, 190, 24, 18, "#a3958a", **F)
    c.oval(510, 250, 28, 20, "#776a60", **F)
    f = who(c, "bo", 280, 432, 300, (26, -5, "open", -140), (26, 1, "open", -40), "angry", look=.9, legs="run", lean=16, top=RED)
    drops(c, f, -1)
    flag(c, 716, 222, 100, GOLD)


# elite = tầng lớp tinh hoa, ưu tú
@s("Daily/Part 7/assets/vocabulary-elite.webp")
def _(c):
    full(c, "#2b2350", "#4a3a5e", 480)
    [c.oval(x, y, 3, 3, "#fff4cf", **F) for x, y in ((60, 60), (150, 120), (260, 50), (720, 80), (640, 40), (760, 170))]
    c.poly([(300, 605), (360, 330), (440, 330), (500, 605)], RED, **F)
    c.rrect(290, 70, 510, 330, GOLD, r=8, **F)
    c.rrect(310, 90, 490, 330, "#7a2f3a", r=6, **F)
    c.text((400, 200), "VIP", 76, color=GOLD)
    for s_ in (-1, 1):
        [seg(c, 400 + s_ * a, b - 70, 400 + s_ * a, b, GOLD, 8) for a, b in ((90, 400), (150, 580))]
        c.stroke([(400 + s_ * 90, 334), (400 + s_ * 126, 440), (400 + s_ * 150, 514)], "#c2384a", w=9, smooth=True)
    who(c, "hal", 345, 570, 330, "hip", "down", "cool", role="suit", jacket=DARK, tie=DARK)
    who(c, "di", 455, 570, 320, "down", "hip", "happy", top=GOLD, skirt=GOLD)
    crowd(c, 606, 3, 110, 4, 30, 200)
    crowd(c, 606, 3, 110, 8, 600, 770)
    [camera(c, x, 470, 56, flash=True) for x in (150, 650)]


# blessed = được ban phước, may mắn
@s("Daily/Part 7/assets/vocabulary-blessed.webp")
def _(c):
    full(c, "#fff0c8", GRASS, 450)
    [c.poly([(400, -40), (400 + 900 * math.cos(math.radians(a)), -40 + 900 * math.sin(math.radians(a))), (400 + 900 * math.cos(math.radians(a + 9)), -40 + 900 * math.sin(math.radians(a + 9)))], "#ffe59b", **F) for a in range(4, 180, 20)]
    sun(c, 400, 30, 60, YELLOW, False)
    c.poly(rect_pts(-5, 450, 805, 605), GRASS, **F)
    who(c, "an", 260, 580, 390, "down", (17, 5, "open"), "happy", look=.7)
    who(c, "eva", 420, 580, 370, "pray", "pray", "sleep", look=0, top=WHITE, skirt=PINK)
    who(c, "girl", 540, 580, 240, "cheer", "wave", "laugh", look=-.6)
    who(c, "boy", 150, 580, 230, "wave", "cheer", "laugh", look=.6)
    [heart(c, x, y, k) for x, y, k in ((420, 150, 28), (330, 130, 18), (510, 140, 20), (600, 230, 15), (220, 160, 16))]
    dog(c, 640, 580, 110, d=-1)


# rollout = ra mắt, triển khai
@s("Daily/Part 7/assets/vocabulary-rollout.webp")
def _(c):
    blob(c)
    world(c, 420, 270, 700)
    factory(c, 130, 560, 200)
    burst(c, 640, 110, 70, "NEW", size=44)
    phone(c, 420, 300, 230, 0, "#bfe0f7")
    star(c, 420, 300, 40)
    for p, q, b in (((340, 330), (160, 250), 40), ((500, 330), (700, 300), -40), ((460, 200), (560, 100), -30), ((370, 200), (230, 130), 30)):
        curve(c, p, q, b, ORANGE, 9, 28)
    [van(c, x, 566, 150, col) for x, col in ((330, ORANGE), (500, BLUE), (670, GREEN))]
    [phone(c, x, 520, 44, 0, "#bfe0f7") for x in (300, 470, 640)]


# provided that = miễn là, với điều kiện là
@s("Daily/Part 7/assets/vocabulary-providedthat.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 350)
    f = who(c, "hal", 200, 566, 390, "finger", (20, 2, "grip"), "neutral", look=.9)
    x, y = f["hands"][1]
    key(c, x + 6, y + 10, 80, 80)
    g = who(c, "ivy", 560, 566, 420, (22, 2, "open"), "chest", "happy", look=-.8)
    say(c, 230, 74, 300, 110, (210, 150))
    clock_(c, 150, 74, 38, 9, 0)
    c.text((280, 76), "9 PM", 50, color=RED)
    car(c, 690, 566, 200, RED)


# notice of intent to cancel = thông báo về ý định hủy
@s("Daily/Part 7/assets/vocabulary-noticecancel.webp")
def _(c):
    blob(c)
    with turn(c, 300, 300, -5):
        c.rrect(130, 60, 470, 540, WHITE, r=8, **F)
        c.stroke(rr(130, 60, 470, 540, 8), LINE, w=3, closed=True)
        [seg(c, 170, 230 + i * 36, 430 - (i % 3) * 50, 230 + i * 36, "#c3cade", 9) for i in range(5)]
    c.text((286, 104), "CLOSE MY", 42, color=RED, angle=5)
    c.text((290, 152), "ACCOUNT", 42, color=RED, angle=5)
    card(c, 300, 460, 130, NAVY, -5)
    xmark(c, 300, 460, 70)
    cal(c, 640, 190, 220, 190, {14: "o"}, title="30 DAYS")
    env(c, 640, 440, 190, 6, "#fbdc9c", True)
    leader(c, [(500, 420), (560, 430)], ORANGE, w=11, head=32)
    hand(c, 128, 440, 9, -20, "grip", SKIN[1])
    c.tube([(-20, 560), (110, 456)], 46, 36, PURPLE, **F)


# attribute = quy cho, cho là do; đặc điểm, thuộc tính
# attribute = quy cho, cho là do
@s("Daily/Part 7/assets/vocabulary-attribute.webp", "Part 7/2022/assets/vocabulary-attribute.webp")
def _(c):
    blob(c, "#fff3d6")
    ground(c, 400, 574, 350)
    f = who(c, "cy", 400, 566, 430, "up", "chest", "happy", look=.5, role="lady", jacket=RED)
    x, y = f["hands"][0]
    trophy(c, x, y + 8, 120)
    who(c, "gus", 670, 566, 400, "clap", "clap", "happy", look=-.9, role="suit")
    y = books(c, 130, 566, 6, 140, h=26)
    clock_(c, 130, y - 60, 48, 10, 0)
    curve(c, (270, 120), (150, 270), 60, ORANGE, 11, 32)
    curve(c, (470, 120), (650, 130), -50, ORANGE, 11, 32)


# I can't see that happening = Tôi không nghĩ điều đó sẽ xảy ra
@s("Daily/Part 7/assets/vocabulary-cantsee.webp")
def _(c):
    blob(c)
    f = who(c, "ivy", 200, 720, 540, "cross", "cross", "neutral", look=.7)
    thought(c, 550, 220, 440, 330, (290, 230))
    cloud(c, 420, 130, .6, "#dff0fb")
    cloud(c, 690, 310, .6, "#dff0fb")
    wing(c, 540, 190, 130, -1, "#dbe6fb")
    pig(c, 560, 290, 190)
    wing(c, 560, 200, 130, -1, "#eef3fe")
    noc(c, 700, 100, 46)


# complement = phần bổ sung; bổ sung, làm hoàn thiện thêm
@s("Daily/Part 7/assets/vocabulary-complement.webp")
def _(c):
    room(c, "#f6e6ef", "#d9b9a0", 500)
    c.poly([(350, 220), (450, 220), (446, 310), (540, 520), (260, 520), (354, 310)], RED, **F)
    seg(c, 400, 520, 400, 580, DARK, 12)
    c.oval(400, 584, 70, 12, DARK, **F)
    c.oval(400, 170, 30, 36, "#e9d2b8", **F)
    seg(c, 400, 200, 400, 224, "#e9d2b8", 20)
    c.oval(400, 144, 80, 16, NAVY, **F)
    c.poly(ellipse_pts(400, 142, 42, 46, 20, 180, 360), NAVY, **F)
    c.poly(rect_pts(358, 128, 442, 142), RED, **F)
    c.oval(400, 232, 34, 7, GOLD, **F)
    f = who(c, "eva", 170, 585, 420, "hip", (22, 4, "grip"), "love", look=.9)
    x, y = f["hands"][1]
    bag(c, x + 8, y + 104, 90, 80, NAVY)
    who(c, "fay", 646, 585, 410, "chest", "thumb", "happy", look=-.9)
    sparkles(c, [(530, 130), (290, 90), (540, 260)], ORANGE, 22)


# mixed opinions = ý kiến trái chiều
@s("Daily/Part 7/assets/vocabulary-mixedopinions.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 370)
    clapper(c, 400, 110, 150, -6)
    for n, x, l, m, col in (("cy", 100, "thumb", "happy", GREEN), ("gus", 255, "down", "angry", RED), ("jo", 400, "chin", "think", ORANGE), ("di", 545, "thumb", "love", GREEN), ("max", 700, "cross", "sad", RED)):
        who(c, n, x, 566, 330, "down" if l == "thumb" else l, l, m, look=0)
        emoji(c, x, 190 if x != 400 else 206, 30, {"happy": "happy", "love": "happy", "angry": "angry", "sad": "sad", "think": "neutral"}[m], {GREEN: "#a8e0bd", RED: "#ffaca0", ORANGE: "#ffd98a"}[col])


# eliminate = loại bỏ, xóa bỏ, tiêu diệt
@s("Daily/Part 7/assets/vocabulary-eliminate.webp")
def _(c):
    blob(c)
    [seg(c, 90 + i * 150, 150, 200 + i * 150, 150, "#b9c3d8", 8) for i in range(4)]
    for i in range(5):
        x = 90 + i * 155
        bad = i in (1, 3)
        c.rrect(x - 54, 104, x + 54, 196, "#e6e9f2" if bad else GREEN, r=12, **F)
        c.text((x, 151), str(i + 1), 54, color="#aab4cc" if bad else WHITE)
        if bad:
            xmark(c, x, 150, 90)
    ground(c, 330, 574, 260)
    trash(c, 520, 566, 170)
    f = who(c, "fay", 280, 566, 320, "hip", (24, -6, "grip"), "happy", look=.9)
    x, y = f["hands"][1]
    c.rrect(x + 4, y - 50, x + 80, y + 10, "#e6e9f2", r=10, angle=-16, **F)
    xmark(c, x + 42, y - 20, 40)
    c.rrect(480, 330, 556, 390, "#e6e9f2", r=10, angle=20, **F)
    xmark(c, 518, 360, 40)
    curve(c, (x + 90, y - 30), (500, 320), -40, NAVY, 6, 20, True)


# across = trên khắp cả ...
@s("Daily/Part 7/assets/vocabulary-across.webp")
def _(c):
    full(c, "#a9d8f0")
    L = [(110, 170), (240, 100), (420, 130), (560, 90), (700, 170), (720, 310), (640, 420), (600, 520), (430, 480), (300, 520), (180, 430), (90, 320)]
    c.shape([(x + 6, y + 14) for x, y in L], "#7fb890", **F)
    c.shape(L, "#a9d9a0", **F)
    P = [(190, 210), (330, 180), (470, 200), (620, 190), (240, 330), (400, 320), (560, 330), (330, 440), (520, 440)]
    [c.line([P[i], P[j]], WHITE, w=4, smooth=False) for i, j in ((0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 6), (6, 3), (1, 5), (5, 7), (5, 8), (6, 8), (4, 7), (2, 5))]
    [pin(c, x, y, 78, col) for (x, y), col in zip(P, (RED, BLUE, RED, ORANGE, PURPLE, RED, BLUE, ORANGE, RED))]


# pull off = thực hiện thành công (việc khó), làm được
@s("Daily/Part 7/assets/vocabulary-pulloff.webp")
def _(c):
    full(c, "#4a3f6b", "#6a4a56", 480)
    c.poly([(300, -5), (480, -5), (700, 560), (200, 560)], "#6d6190", **F)
    c.poly(rect_pts(330, 390, 690, 410), WOOD, **F)
    [seg(c, x, 410, x, 570, BROWN, 14) for x in (350, 670)]
    [glass(c, x, 390, 66, .6, RED) for x in (380, 640)]
    plate(c, 510, 384, 140)
    mug(c, 440, 390, 44)
    bottle(c, 580, 390, 120, GREEN)
    f = who(c, "hal", 170, 580, 430, "cheer", (18, 5, "grip"), "laugh", look=.8, role="suit", jacket=DARK, hat_="tophat")
    x, y = f["hands"][1]
    c.shape([(x - 6, y - 14), (x + 50, y - 20), (330, 420), (300, 500), (250, 540), (x - 10, y + 90)], WHITE, **F)
    c.stroke([(x + 20, y + 10), (x + 40, y + 70), (x + 20, y + 120)], "#d5dbe9", w=5, smooth=True)
    swoosh(c, 300, 380, 3, 40, 22, WHITE)
    crowd(c, 606, 6, 90, 5, 330, 780, up=(1, 3, 4))
    sparkles(c, [(450, 260), (560, 230), (650, 300)], YELLOW, 18)


# get to = có mặt được, tham dự được
@s("Daily/Part 7/assets/vocabulary-getto.webp")
def _(c):
    full(c, "#e9f0fa", "#c9d6e6", 490)
    door(c, 600, 540, 200, 380, BLUE, open_=True)
    c.rrect(500, 80, 700, 140, NAVY, r=8, **F)
    c.text((600, 111), "MEETING", 38, color=WHITE)
    clock_(c, 400, 110, 56, 8, 58)
    f = who(c, "an", 330, 580, 420, "wave", (14, 6, "fist"), "laugh", look=.9, legs="run", lean=3)
    drops(c, f, -1)
    backpack(c, 262, 420, 100, ORANGE)
    speed(c, 130, 360, 4, 70, 34)
    who(c, "kim", 710, 580, 380, "wave", "hip", "happy", look=-.9)


# presently = ngay bây giờ, hiện tại
@s("Daily/Part 7/assets/vocabulary-presently.webp")
def _(c):
    blob(c)
    seg(c, 40, 480, 740, 480, "#aab4cc", 12)
    c.poly([(736, 458), (776, 480), (736, 502)], "#aab4cc", **F)
    [c.oval(x, 480, 13, 13, "#aab4cc", **F) for x in (120, 240, 560, 680)]
    c.oval(400, 480, 24, 24, RED, **F)
    c.rrect(330, 520, 470, 580, RED, r=12, **F)
    c.text((400, 551), "NOW", 42, color=WHITE)
    c.poly([(380, 524), (400, 504), (420, 524)], RED, **F)
    c.oval(400, 230, 200, 200, WHITE, **F)
    c.stroke(ellipse_pts(400, 230, 200, 200, 60), RED, w=8, closed=True)
    behind(c, "kim", 390, 330, 270, (8, 13, "type"), (8, 13, "type"), "smile", look=.3)
    c.rrect(230, 330, 570, 350, WOOD, r=5, **F)
    laptop(c, 400, 332, 130, back=True)
    clock_(c, 510, 150, 34, 10, 10)


# in response to = đáp ứng
@s("Daily/Part 7/assets/vocabulary-inresponse.webp")
def _(c):
    split(c, "#e4f1fb", "#fff1dc")
    ground(c, 200, 574, 160)
    ground(c, 610, 574, 160)
    for n, x, y0 in (("an", 90, 180), ("cy", 200, 120), ("nan", 310, 180)):
        who(c, n, x, 566, 320, "down", "wave", "shout" if n == "cy" else "smile", look=.8)
    say(c, 200, 90, 290, 110, (200, 200))
    [clock_(c, 110, 90, 36, 10, 0)]
    c.text((240, 92), "10 PM?", 44, color=NAVY)
    shop(c, 610, 566, 300, 400, "#fbe3bd", "SHOP", BLUE)
    c.rrect(500, 100, 720, 160, GREEN, r=12, **F)
    c.text((610, 131), "TILL 10 PM", 36, color=WHITE)
    c.oval(400, 300, 42, 42, ORANGE, **F)
    leader(c, [(376, 300), (412, 300)], WHITE, w=11, head=26)


# the company is justified in claiming = công ty có đủ cơ sở để khẳng định ...
@s("Daily/Part 7/assets/vocabulary-justified.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 360)
    tower(c, 170, 566, 200, 330, BLUE, 4, 5)
    say(c, 240, 110, 230, 130, (180, 230), "No. 1!", size=58, ink=RED)
    for i, y in enumerate((130, 260, 390)):
        c.rrect(400, y - 54, 620, y + 54, ("#dcebfa", "#fff0d6", "#e4f5ea")[i], r=16, **F)
        tick(c, 584, y, 36)
    chart(c, 424, 90, 540, 170, (.2, .5, .7, 1), GREEN, 7, False)
    stars(c, 484, 260, 4, 17, 34)
    medal(c, 484, 400, 34)
    f = who(c, "gus", 710, 566, 380, "chin", "down", "smile", look=-.9, role="suit")


# pertinent = liên quan trực tiếp, đúng trọng tâm
@s("Daily/Part 7/assets/vocabulary-pertinent.webp")
def _(c):
    blob(c)
    f = behind(c, "eva", 180, 420, 430, "chin", (20, 6, "grip"), "think", look=.9)
    x, y = f["hands"][1]
    desk(c, 20, 420, 780)
    folder(c, 330, 370, 150, YELLOW)
    for i, (px, py, ok) in enumerate(((320, 130, 1), (450, 130, 1), (580, 130, 0), (710, 130, 0))):
        box_(c, px - 54, py - 70, px + 54, py + 70, WHITE if ok else "#eceef3", 8, GREEN if ok else "#c9cfdf", 6 if ok else 3)
        (okc if ok else noc)(c, px + 44, py + 66, 22)
    bust(c, "eva", 320, 106, 26, "smile")
    [seg(c, 284, 150 + i * 14, 350, 150 + i * 14, GREY, 6) for i in range(2)]
    cert(c, 450, 124, 84)
    pizza(c, 580, 124, 36)
    cat(c, 710, 164, 80, "#aab0c4")
    curve(c, (360, 220), (340, 300), 30, GREEN, 9, 26)
    trash(c, 660, 420, 100)


# oversight = sự giám sát, quản lý; sự sơ suất, bỏ sót
@s("Daily/Part 7/assets/vocabulary-oversight.webp")
def _(c):
    blob(c, "#fdeae6")
    clipb(c, 560, 310, 330, 470, 3, 0)
    for i in range(5):
        y = 190 + i * 72
        x = 450 - i * 3
        if i != 3:
            tick(c, x, y, 44)
        else:
            c.stroke(rr(x - 20, y - 20, x + 20, y + 20, 5), RED, w=6, closed=True)
            ring(c, 550, y, 158, 38, RED, 8)
        seg(c, x + 44, y, x + 190 - (i % 2) * 40, y, GREY, 11)
    f = who(c, "hal", 190, 720, 550, "head", "shrug", "worried", look=.8)
    drops(c, f)


# escort = hộ tống, đi cùng để bảo vệ
@s("Daily/Part 7/assets/vocabulary-escort.webp")
def _(c):
    full(c, "#eef0fb", "#c94a55", 470)
    [c.oval(x, y, 46, 46, "#dfe5f6", **F) for x, y in ((90, 120), (700, 110))]
    c.poly(rect_pts(-5, 470, 805, 486), GOLD, **F)
    [who(c, n, x, 476, 262, l, r, "happy", look=k) for n, x, l, r, k in (("bo", 62, "up", "up", .8), ("eva", 738, "up", "up", -.8))]
    [(seg(c, x, 360, x, 480, GOLD, 9), c.oval(x, 356, 11, 11, GOLD, **F)) for x in (14, 170, 630, 786)]
    [c.stroke([(a, 372), ((a + b) / 2, 410), (b, 372)], RED, w=11, smooth=True) for a, b in ((14, 170), (630, 786))]
    fs = [who(c, n, x, 592, 470, l, r, m, look=k, role="suit", jacket=DARK, tie=DARK, legs="walk") for n, x, l, r, m, k in (("max", 255, (14, 13, "open", 172), "down", "neutral", -.8), ("jo", 545, "down", (14, 13, "open", 8), "neutral", .8))]
    for f in fs:
        u = f["u"]
        hx, hy = f["head"]
        q = .8 if hx > 400 else -.8
        [c.rrect(hx + q * 2 * u + k * 3 * u - 2.6 * u, hy - 1.6 * u, hx + q * 2 * u + k * 3 * u + 2.6 * u, hy + 1.2 * u, "#15152a", r=6, **F) for k in (-1, 1)]
        c.stroke([(hx - q * 7 * u, hy + 1 * u), (hx - q * 7.6 * u, hy + 6 * u), (hx - q * 6 * u, hy + 11 * u)], WHITE, w=3, smooth=True)
    f = who(c, "ivy", 400, 592, 430, "down", "down", "happy", look=.2, jacket=None, top=GOLD, skirt=GOLD)
    x, y = f["hands"][1]
    bag(c, x + 2, y + 62, 46, 40, RED)
    shield(c, 400, 80, 60, BLUE)


# disperse = phân tán, giải tán, loan truyền
@s("Daily/Part 7/assets/vocabulary-disperse.webp")
def _(c):
    full(c, "#cfe8c4")
    c.oval(400, 310, 150, 112, "#f3ead2", **F)
    for i, (n, a, d) in enumerate((("gus", 200, 1), ("di", 160, 1), ("jo", 240, 1), ("eva", -60, 1), ("hal", -20, 1), ("kim", 20, 1), ("bo", 120, 1), ("nan", 60, 1), ("cy", -120, 1))):
        t = math.radians(a)
        x, y = 400 + 300 * math.cos(t), 330 + 200 * math.sin(t)
        leader(c, [(400 + 60 * math.cos(t), 310 + 44 * math.sin(t)), (400 + 176 * math.cos(t), 310 + 118 * math.sin(t))], ORANGE, w=12, head=34)
    for i, (n, a) in enumerate(sorted((("gus", 200), ("di", 160), ("jo", 240), ("eva", 300), ("hal", 340), ("kim", 20), ("bo", 120), ("nan", 60)), key=lambda p: math.sin(math.radians(p[1])))):
        t = math.radians(a)
        x, y = 400 + 310 * math.cos(t), 392 + (274 if abs(math.cos(t)) > .9 else 200) * math.sin(t)
        who(c, n, x, min(y, 594), 170, "down", "down", "smile", look=.9 if math.cos(t) > 0 else -.9, legs="walk")


# end up saving money = cuối cùng cũng không tiết kiệm được tiền
@s("Daily/Part 7/assets/vocabulary-piggybank.webp")
def _(c):
    room(c, "#eaf6ee")
    c.rrect(40, 50, 300, 400, WHITE, r=10, **F)
    c.rrect(330, 50, 590, 400, "#fffbe8", r=10, **F)
    c.stroke(rr(330, 50, 590, 400, 10), GREEN, w=8, closed=True)
    [cup(c, 80 + (i % 5) * 45, 176 + (i // 5) * 84, 60, BROWN) for i in range(10)]
    c.text((170, 336), "$4 x 10", 36, color=NAVY)
    c.text((170, 376), "= $40", 40, color=RED)
    mug(c, 450, 220, 120, RED)
    c.text((460, 300), "1 mug", 36, color=NAVY)
    c.text((460, 356), "= $12", 48, color=GREEN)
    okc(c, 590, 56, 34)
    f = who(c, "di", 690, 592, 420, "point", "hip", "happy", look=-.8)
    pig(c, 300, 590, 230)
    [coin(c, 270 + i * 34, 390 - 0 * i + (i % 2) * 20, 20) for i in range(0)]
    coin(c, 300, 436, 24)
    c.rrect(420, 470, 590, 550, GREEN, r=12, **F)
    c.text((505, 512), "+$28", 52, color=WHITE)


# scrub = chà xát sạch
@s("Daily/Part 7/assets/vocabulary-scrubbing.webp")
def _(c):
    full(c, "#e4f1f6", "#c9d8e8", 440)
    c.oval(330, 380, 290, 190, "#59607e", **F)
    c.oval(330, 372, 262, 166, "#7d84a0", **F)
    c.shape([(110, 330), (200, 250), (330, 230), (330, 520), (200, 520), (100, 440)], "#4a3f36", **F)
    [c.oval(x, y, r, r * .7, "#6d5542", **F) for x, y, r in ((170, 340, 24), (220, 440, 30), (260, 300, 18), (150, 420, 16))]
    c.shape([(320, 226), (470, 246), (580, 330), (580, 430), (460, 510), (320, 530), (356, 380)], "#a9b4cc", **F)
    sparkles(c, [(480, 300), (530, 400), (440, 460)], WHITE, 24)
    [c.oval(x, y, r, r, WHITE, **F) for x, y, r in ((300, 440, 34), (350, 470, 40), (400, 446, 30), (270, 400, 26), (420, 400, 24), (330, 500, 26))]
    c.rrect(236, 330, 460, 382, WOOD, r=18, angle=-12, **F)
    [seg(c, 250 + i * 14, 404 - i * 3, 250 + i * 14, 436 - i * 3, YELLOW, 8) for i in range(15)]
    c.tube([(840, 120), (560, 260), (420, 330)], 86, 58, TEAL, **F)
    hand(c, 440, 322, 22, 156, "grip", SKIN[0], -1)
    curve(c, (180, 200), (460, 170), -50, ORANGE, 12, 34)
    [(c.stroke(ellipse_pts(x, y, q, q, 40), "#7fc4e4", w=4, closed=True)) for x, y, q in ((80, 170, 22), (130, 90, 14), (660, 420, 26), (720, 350, 16))]


# multiuse complex = khu phức hợp đa chức năng
@s("Daily/Part 7/assets/vocabulary-multiuse.webp")
def _(c):
    outdoor(c, 520, sun_=(730, 80), clouds=((80, 70, .8),))
    c.rrect(150, 60, 650, 560, "#8b9cc4", r=8, **F)
    c.rrect(140, 50, 660, 72, NAVY, r=4, **F)
    cols = ("#fdf0dc", "#e4f5ea", "#e8effb", "#fdeaf1")
    for i, (y0, y1) in enumerate(((84, 192), (204, 312), (324, 432), (444, 556))):
        c.poly(rect_pts(164, y0, 394, y1), cols[i], **F)
        c.poly(rect_pts(406, y0, 636, y1), cols[(i + 2) % 4], **F)
    bed(c, 280, 188, 170, BLUE)
    lampf(c, 380, 190, 80)
    sofa(c, 510, 190, 130, RED)
    plant(c, 612, 190, 56)
    behind(c, "di", 240, 280, 100, "type", "type", "happy", look=.5)
    laptop(c, 290, 280, 70, back=True)
    desk(c, 200, 280, 370, WOOD, 311, None)
    behind(c, "hal", 480, 280, 100, "type", "type", "happy", look=.5, role="suit")
    laptop(c, 530, 280, 70, back=True)
    desk(c, 440, 280, 610, WOOD, 311, None)
    f = who(c, "jo", 230, 430, 92, "cheer", "cheer", "happy", look=0)
    (a, b), (x, y) = f["hands"]
    dumbbell(c, (a + x) / 2, b - 4, 80)
    ride(c, "eva", 330, 430, 84, "bike", RED)
    fork = lambda x, y: (seg(c, x, y - 22, x, y + 24, STEEL, 5), [seg(c, x + k * 6, y - 26, x + k * 6, y - 8, STEEL, 3) for k in (-1, 0, 1)])
    behind(c, "kim", 470, 400, 84, "front", (8, -4, "grip"), "happy", look=.6)
    behind(c, "bo", 580, 400, 84, (8, -4, "grip"), "front", "happy", look=-.6)
    desk(c, 440, 400, 610, WHITE, 431, None)
    pizza(c, 525, 394, 16)
    awning(c, 158, 400, 444, 28, RED)
    awning(c, 402, 642, 444, 28, TEAL)
    cart(c, 230, 554, 70)
    [shirt(c, 330 + i * 44, 512, 34, col) for i, col in enumerate((BLUE, ORANGE))]
    shelf(c, 430, 484, 520, 552, 2)
    who(c, "nan", 580, 556, 84, "down", "wave", "happy")


# anecdote = giai thoại, mẩu chuyện nhỏ
@s("Daily/Part 7/assets/vocabulary-anecdote.webp")
def _(c):
    night(c, 420)
    [c.poly([(x - 46, 420), (x, 250 - k * 20), (x + 46, 420)], "#24305c", **F) for x, k in ((30, 1), (110, 0), (720, 2), (780, 0))]
    fire(c, 400, 560, 90)
    [c.tube([(360, 562 - k * 8), (440, 556 + k * 6)], 14, 14, BROWN, **F) for k in (0, 1)]
    [(c.oval(o, 536, 16, 40, "#6a4630", **F), c.poly(rect_pts(min(e, o), 496, max(e, o), 576), "#7a5236", **F), c.oval(e, 536, 16, 40, "#d9ab78", **F), c.stroke(ellipse_pts(e, 536, 8, 21, 24), "#a87748", w=4, closed=True)) for e, o in ((324, 52), (476, 760))]
    [who(c, n, x, 590, h, l, r, m, look=k, legs="sit") for n, x, h, l, r, m, k in (("eva", 120, 330, "down", "clap", "laugh", .8), ("jo", 260, 330, "down", (9, -2, "grip"), "laugh", .8), ("di", 690, 330, "clap", "down", "laugh", -.8))]
    who(c, "gus", 540, 592, 350, "up", "give", "laugh", look=-.6, legs="sit")
    say(c, 330, 120, 420, 200, (510, 250))
    f = who(c, "hal", 270, 208, 120, "up", "up", "surprised", look=-.8, legs="run")
    dog(c, 420, 208, 74, "#d99a5b", -1)
    c.rrect(150, 96, 196, 128, "#e9c48f", r=6, **F)
    c.rrect(150, 108, 196, 116, RED, r=3, **F)
    speed(c, 500, 150, 3, 34, 20)
    [c.text((x, y), "HA!", 30, color=YELLOW, angle=a) for x, y, a in ((80, 236, 10), (220, 254, -8), (720, 238, -10))]


# commercial-grade = loại chuyên dụng, dành cho nhà hàng/thương mại
@s("Daily/Part 7/assets/vocabulary-commercialgrade.webp")
def _(c):
    split(c, "#fdf0dc", "#e6ecf5", 270)
    house(c, 136, 160, 130, "#fbe3bd", ORANGE)
    desk(c, 30, 460, 240, WOOD, 590, None)
    (c.rrect(66, 350, 206, 458, RED, r=10, **F), c.rrect(78, 364, 168, 444, "#26305c", r=6, **F), [c.oval(188, 380 + i * 28, 8, 8, WHITE, **F) for i in range(3)], c.oval(122, 424, 28, 10, YELLOW, **F))
    c.rrect(420, 40, 790, 110, NAVY, r=8, **F)
    c.text((605, 77), "RESTAURANT", 44, color=WHITE)
    c.rrect(430, 190, 790, 580, "#c3cde0", r=8, **F)
    c.rrect(430, 190, 790, 236, "#a9b4cc", r=6, **F)
    [c.oval(466 + i * 48, 214, 13, 13, DARK, **F) for i in range(7)]
    [(c.rrect(448, y, 772, y + 146, "#8b9cc4", r=6, **F), c.rrect(466, y + 34, 754, y + 130, "#26305c", r=5, **F), c.rrect(520, y + 10, 700, y + 22, WHITE, r=5, **F)) for y in (252, 412)]
    [bread(c, 510 + i * 66, y, 56) for y in (366, 526) for i in range(4)]
    [seg(c, 470, y + 4, 750, y + 4, STEEL, 4) for y in (366, 526)]
    c.rrect(450, 140, 560, 190, STEEL, r=8, **F)
    steam(c, 505, 132, 26, 3)
    c.rrect(640, 150, 770, 190, STEEL, r=8, **F)
    steam(c, 705, 140, 26, 3)
    f = who(c, "an", 350, 592, 400, "hip", "thumb", "happy", look=.6, role="chef")


# relentless = không ngừng nghỉ
@s("Daily/Part 7/assets/vocabulary-relentless.webp")
def _(c):
    c.poly(rect_pts(0, 0, 268, 600), "#bfe3f7", **F)
    c.poly(rect_pts(268, 0, 534, 600), "#a9b9d0", **F)
    c.poly(rect_pts(534, 0, 800, 600), "#26305c", **F)
    c.poly(rect_pts(-5, 500, 268, 605), "#7d84a0", **F)
    c.poly(rect_pts(268, 500, 534, 605), "#5f6c8c", **F)
    c.poly(rect_pts(534, 500, 805, 605), "#dfe8f6", **F)
    sun(c, 134, 90, 46)
    cloud(c, 340, 70, .9, "#7d8aa8")
    cloud(c, 470, 90, .8, "#7d8aa8")
    rain(c, 280, 526, 120, 480, 30, "#5f86c4")
    moon(c, 720, 80, 36)
    r = random.Random(3)
    [c.oval(r.uniform(546, 794), r.uniform(20, 490), q, q, WHITE, **F) for q in [r.uniform(3, 7) for _ in range(46)]]
    [seg(c, x, 0, x, 600, WHITE, 10) for x in (268, 534)]
    for x in (140, 402, 668):
        f = who(c, "max", x, 560, 380, (9, -4, "fist"), (12, -3, "fist"), "neutral", look=.8, top=RED, bottom=DARK, legs="run")
        drops(c, f, -1)
        speed(c, x - 70, 330, 3, 34, 26, WHITE if x > 600 else "#8b9cc4", 5)
    [clock_(c, x, 540 + 26, 26, h, 0) for x, h in ((60, 9), (322, 3), (590, 11))]


# reframe = tái định hình
@s("Daily/Part 7/assets/vocabulary-reframe.webp")
def _(c):
    split(c, "#dfe3ee", "#fff3cf")
    bust(c, "hal", 200, 90, 62, "sad", "#c3cade")
    glass(c, 200, 426, 210, .5, "#6db6ea", w=74)
    c.text((200, 500), "half empty...", 40, color="#59607e")
    bust(c, "hal", 604, 90, 62, "laugh", "#ffe08a")
    c.rrect(484, 176, 724, 456, GOLD, r=8, **F)
    c.rrect(508, 200, 700, 432, "#fffbe8", r=4, **F)
    glass(c, 604, 420, 200, .5, "#6db6ea", w=70)
    c.text((604, 502), "half FULL!", 46, color=GREEN)
    sparkles(c, [(460, 170), (752, 190), (756, 430)], GOLD, 24)
    leader(c, [(318, 320), (462, 320)], ORANGE, w=17, head=48)


# terrific = tuyệt vời, phi thường
@s("Daily/Part 7/assets/vocabulary-terrific.webp")
def _(c):
    full(c, "#fff3cf", "#f2b48a", 470)
    [c.poly([(400, 260), (400 + 700 * math.cos(math.radians(a)), 260 + 700 * math.sin(math.radians(a))), (400 + 700 * math.cos(math.radians(a + 12)), 260 + 700 * math.sin(math.radians(a + 12)))], "#ffe6a3", **F) for a in range(0, 360, 24)]
    c.oval(400, 640, 420, 170, "#d9776a", **F)
    who(c, "kim", 400, 560, 380, "cheer", "cheer", "laugh", look=0, skirt=PURPLE)
    [star(c, x, y, r) for x, y, r in ((240, 130, 34), (560, 130, 34), (180, 230, 22), (620, 230, 22), (400, 66, 40))]
    confetti(c, 40, 760, 20, 440, 40)
    for n, x, k in (("gus", 96, .8), ("jo", 704, -.8)):
        behind(c, n, x, 540, 330, (4, 8, "grip"), (4, 8, "grip"), "laugh", look=k)
        c.rrect(x - 74, 420, x + 74, 516, WHITE, r=10, **F)
        c.stroke(rr(x - 74, 420, x + 74, 516, 10), ORANGE, w=5, closed=True)
        c.text((x, 470), "10/10", 48, color=RED)
    c.poly(rect_pts(-5, 540, 200, 605), NAVY, **F)
    c.poly(rect_pts(600, 540, 805, 605), NAVY, **F)


# garment = quần áo, y phục
@s("Daily/Part 7/assets/vocabulary-garment.webp")
def _(c):
    room(c, "#fdf3ec", "#e3bd92", 500)
    seg(c, 60, 120, 740, 120, STEEL, 14)
    [seg(c, x, 120, x, 560, STEEL, 12) for x in (66, 734)]
    [seg(c, x - 50, 560, x + 50, 560, STEEL, 12) for x in (66, 734)]
    [hanger(c, x, 122, 120) for x in (150, 290, 420, 550, 670)]
    shirt(c, 150, 230, 130, BLUE)
    dress(c, 290, 158, 150, RED)
    coat(c, 420, 160, 150, NAVY)
    c.poly([(510, 164), (590, 164), (590, 190), (510, 190)], BROWN, **F)
    jeans(c, 550, 176, 84, 230, "#4d6fae")
    c.poly([(632, 162), (708, 162), (716, 184), (744, 330), (596, 330), (624, 184)], GREEN, **F)
    c.poly(rect_pts(624, 162, 716, 182), tint(GREEN, .25), **F)
    [seg(c, 670 + k * 20, 186, 670 + k * 36, 328, tint(GREEN, .15), 4) for k in (-1, 0, 1)]
    [tag(c, x, y, "$", YELLOW, 20) for x, y in ((206, 300), (584, 350))]
    c.rrect(120, 480, 250, 510, PURPLE, r=10, **F)
    c.rrect(116, 510, 254, 540, ORANGE, r=10, **F)
    c.rrect(120, 540, 250, 570, TEAL, r=10, **F)


# testimonial = lời chứng thực
@s("Daily/Part 7/assets/vocabulary-testimonial.webp")
def _(c):
    full(c, "#e4effb")
    for i, (n, y, t, u_) in enumerate((("gus", 110, "Great service!", 5), ("kim", 300, "I love this hotel.", 5), ("jo", 490, "Fast and friendly.", 5))):
        x = 70 + (i % 2) * 50
        c.rrect(x, y - 76, x + 610, y + 76, WHITE, r=22, **F)
        bust(c, n, x + 78, y, 58, "happy", ("#ffe08a", "#fbd3df", "#cdeed5")[i])
        c.text((x + 176, y - 8), "“", 90, color=ORANGE)
        c.text((x + 372, y - 20), t, 40, color=NAVY)
        c.text((x + 575, y + 26), "”", 90, color=ORANGE)
        stars(c, x + 330, y + 40, 5, 15, 36)


# company-wide donation drive = chiến dịch quyên góp toàn công ty
@s("Daily/Part 7/assets/vocabulary-donationdrive.webp")
def _(c):
    room(c, "#eef0fb", "#d9c3a5")
    [window(c, x, 130, 110, 130) for x in (90, 710)]
    c.rrect(170, 40, 630, 110, RED, r=10, **F)
    heart(c, 210, 74, 20, WHITE)
    heart(c, 590, 74, 20, WHITE)
    c.text((400, 77), "GIVE TOGETHER", 38, color=WHITE)
    c.rrect(280, 400, 520, 570, "#d9a566", r=6, **F)
    c.rrect(270, 386, 530, 412, "#c98a4e", r=5, **F)
    heart(c, 400, 486, 44)
    [shirt(c, 320, 372, 66, BLUE), c.rrect(366, 330, 410, 392, RED, r=5, **F), c.rrect(370, 348, 406, 372, WHITE, r=2, **F), apple(c, 440, 370, 18), c.rrect(466, 320, 508, 392, YELLOW, r=5, **F)]
    for n, x, h, l, r, k, role, it in (("ivy", 90, 400, "down", (13, -4, "grip"), .8, "lady", 0), ("max", 210, 420, "hip", (11, -6, "grip"), .8, "mechanic", 1), ("hal", 600, 420, (11, -6, "grip"), "hip", -.8, "suit", 2), ("fay", 715, 400, (13, -4, "grip"), "down", -.8, "clerk", 3)):
        f = who(c, n, x, 592, h, l, r, "happy", look=k, role=role)
        p = f["hands"][1 if k > 0 else 0]
        (shirt(c, p[0], p[1] + 24, 60, PURPLE) if it == 0 else c.rrect(p[0] - 18, p[1] - 34, p[0] + 18, p[1] + 14, GREEN, r=5, **F) if it == 1 else bill(c, p[0] - 4, p[1] - 8, 66, -10) if it == 2 else book(c, p[0], p[1] - 14, 40, 52, BLUE))


# circulate = lưu hành, phổ biến
@s("Daily/Part 7/assets/vocabulary-circulate.webp")
def _(c):
    full(c, "#eef4fb")
    c.oval(400, 310, 118, 96, WHITE, **F)
    c.text((400, 312), "NEWS", 50, color=NAVY)
    P = (("ivy", 400, 188, 0), ("jo", 690, 380, 1), ("gus", 400, 590, 2), ("di", 110, 380, 3))
    [(who(c, n, x, y + (0 if y > 500 else 0), 170 if y != 380 else 190, "down", "down", "happy", look=(400 - x) / 400), c.rrect(x + 30, y - 110, x + 72, y - 56, WHITE, r=3, **F), c.stroke(rr(x + 30, y - 110, x + 72, y - 56, 3), GREY, w=3, closed=True), [seg(c, x + 37, y - 100 + k * 13, x + 65 - k * 6, y - 100 + k * 13, BLUE, 4) for k in range(3)]) for n, x, y, i in P]
    [curve(c, a, b, bend, ORANGE, 14, 40) for a, b, bend in (((500, 90), (660, 170), -34), ((670, 410), (500, 530), -34), ((330, 530), (150, 410), -34), ((130, 170), (320, 80), -34))]


# panel of judges = hội đồng giám khảo
@s("Daily/Part 7/assets/vocabulary-paneljudges.webp")
def _(c):
    full(c, "#fdf0dc", "#e9c79b", 480)
    [c.poly(rect_pts(x, 0, x + 40, 480), "#fae3c0", **F) for x in range(0, 800, 80)]
    [behind(c, n, x, 400, 320, l, r, m, look=-.7, role=ro) for n, x, l, r, m, ro in (("fay", 390, "chin", "front", "think", "lady"), ("gus", 540, "front", "chin", "smile", "suit"), ("eva", 690, "front", "front", "happy", "lady"))]
    desk(c, 310, 400, 780, WHITE, 588, None)
    for x, t in ((390, "9"), (540, "10"), (690, "8")):
        c.rrect(x - 40, 440, x + 40, 520, NAVY, r=8, **F)
        c.text((x, 482), t, 54, color=YELLOW)
        plate(c, x, 392, 70)
        c.poly([(x - 20, 388), (x + 22, 388), (x + 14, 366), (x - 14, 366)], PINK, **F)
    f = who(c, "an", 150, 592, 420, "hip", (13, 6, "open"), "happy", look=.8, role="chef")
    x, y = f["hands"][1]
    plate(c, x + 14, y - 4, 110)
    cake(c, x + 14, y - 8, 84, 0)
    medal(c, 700, 90, 40, GOLD, "1")
    medal(c, 610, 84, 30, STEEL, "2")


# puzzling = khó hiểu, khó lý giải, gây bối rối
@s("Daily/Part 7/assets/vocabulary-puzzling.webp")
def _(c):
    full(c, "#eef0fb", "#d9d3e6", 480)
    c.rrect(330, 60, 770, 420, "#3f5f55", r=10, **F)
    c.stroke(rr(330, 60, 770, 420, 10), WOOD, w=12, closed=True)
    [c.text((x, y), t, z, color=col, angle=a) for x, y, t, z, col, a in ((420, 130, "7 = 3 ?", 44, WHITE, 6), (650, 130, "x > y < x", 42, "#ffe08a", -5), (540, 372, "1 + 1 = 11", 46, WHITE, 3))]
    tangle(c, 550, 250, 66, "#ffb0a8", 6, 5)
    c.stroke([(390, 200), (430, 260), (380, 310), (450, 340)], WHITE, w=6, smooth=True)
    c.stroke([(650, 210), (720, 210), (720, 300), (650, 300), (650, 240), (694, 240), (694, 274), (672, 274)], WHITE, w=6)
    [qm(c, x, y, z, RED, a) for x, y, z, a in ((60, 160, 80, -14), (290, 90, 70, 14), (270, 220, 50, 8))]
    f = who(c, "hal", 170, 592, 420, "head", "chin", "confused", look=.8)


# allowance = tiền trợ cấp, phụ cấp
@s("Daily/Part 7/assets/vocabulary-allowance.webp")
def _(c):
    room(c, "#eaf6ee")
    c.rrect(300, 50, 640, 540, WHITE, r=8, **F)
    c.stroke(rr(300, 50, 640, 540, 8), "#c5cfe2", w=5, closed=True)
    c.text((470, 100), "PAY SLIP", 42, color=NAVY)
    seg(c, 326, 134, 614, 134, GREY, 4)
    c.text((392, 176), "Salary", 32, color="#59607e")
    c.text((560, 176), "$2,000", 32, color="#59607e")
    for i, (t, v) in enumerate((("Travel", "+$150"), ("Meals", "+$100"), ("Phone", "+$50"))):
        y = 246 + i * 78
        c.rrect(316, y - 32, 624, y + 32, "#fff0b8", r=10, **F)
        c.text((420, y + 2), t, 36, color=NAVY)
        c.text((564, y + 2), v, 36, color=GREEN)
    bus(c, 720, 280, 110, YELLOW)
    burger(c, 716, 360, 70)
    phone(c, 716, 440, 80)
    seg(c, 326, 466, 614, 466, GREY, 4)
    c.text((470, 504), "$2,300", 44, color=RED)
    f = who(c, "jo", 150, 592, 430, "hip", (11, -8, "grip"), "laugh", look=.7, role="suit")
    x, y = f["hands"][1]
    [bill(c, x + 6 + i * 6, y - 16 - i * 5, 90, -12 + i * 12) for i in range(3)]


# dispense = phân phát, cấp phát
@s("Daily/Part 7/assets/vocabulary-dispense.webp")
def _(c):
    room(c, "#e6f4f4", "#cfd9ea")
    shelf(c, 60, 40, 540, 250, 2, WHITE, "boxes", back="#dbeaea")
    behind(c, "fay", 250, 400, 350, "down", "give", "happy", look=.8, role="doctor")
    f = who(c, "gus", 650, 592, 390, (19, 1, "open"), "down", "happy", look=-.8)
    desk(c, 60, 400, 500, WHITE, 588, None)
    c.poly(rect_pts(256, 440, 284, 540), GREEN, **F)
    c.poly(rect_pts(220, 476, 320, 504), GREEN, **F)
    x, y = f["hands"][0]
    pillb(c, x - 4, y + 2, 84, ORANGE)
    c.oval(130, 392, 60, 14, "#c3d5ea", **F)
    [pillt(c, 96 + i * 17, 386 - (i % 2) * 6, 9, (WHITE, "#fbd3df")[i % 2]) for i in range(5)]
    c.rrect(560, 50, 770, 160, WHITE, r=10, **F)
    [pillt(c, 592 + i * 34, 80 + j * 26, 11, (RED, "#fbd3df")[(i + j) % 2]) for i in range(5) for j in range(2)]
    c.text((665, 138), "x 10", 36, color=NAVY)


# issuance = việc cấp phát, việc ban hành, việc phát hành
@s("Daily/Part 7/assets/vocabulary-issuance.webp")
def _(c):
    room(c, "#eef0fb", "#cfd9ea")
    c.rrect(180, 36, 620, 106, NAVY, r=8, **F)
    c.text((400, 73), "PASSPORT OFFICE", 42, color=WHITE)
    behind(c, "ivy", 250, 400, 370, (-2, 13, "grip"), "give", "happy", look=.8, role="guard")
    desk(c, 60, 400, 500, WOOD, 588, None)
    f = who(c, "bo", 640, 592, 430, (17, 0, "open"), "down", "laugh", look=-.8)
    x, y = f["hands"][0]
    c.rrect(x - 44, y - 62, x + 24, y + 26, RED, r=7, angle=-6, **F)
    c.oval(x - 10, y - 26, 17, 17, GOLD, **F)
    c.rrect(x - 28, y + 4, x + 8, y + 11, GOLD, r=3, **F)
    c.rrect(90, 372, 180, 398, NAVY, r=5, **F)
    c.rrect(112, 340, 158, 376, "#c98a4e", r=6, **F)
    c.oval(135, 336, 18, 14, "#8d5a3c", **F)
    [c.rrect(330 + i * 4, 386 - i * 9, 400 + i * 4, 394 - i * 9, RED if i % 2 else NAVY, r=3, **F) for i in range(3)]
    stampmark(c, 440, 190, "12 MAY 2025", RED, -8, 28)
    cal(c, 110, 180, 120, 110, {}, cols=5, rows=4)


# dating back to = có từ, bắt nguồn từ
@s("Daily/Part 7/assets/vocabulary-datingback.webp")
def _(c):
    outdoor(c, 400, sun_=None, clouds=((90, 70, .8), (720, 60, .8)))
    castle(c, 240, 420, 370, "#c9bfa8")
    c.poly(rect_pts(-5, 440, 805, 605), "#fff7e4", **F)
    seg(c, 90, 526, 720, 526, NAVY, 14)
    [seg(c, 90 + i * 90, 510, 90 + i * 90, 542, NAVY, 6) for i in range(8)]
    c.oval(130, 526, 20, 20, RED, **F)
    c.text((130, 576), "1220", 48, color=RED)
    c.oval(690, 526, 20, 20, GREEN, **F)
    c.text((690, 576), "2025", 48, color=GREEN)
    curve(c, (670, 498), (150, 498), -36, ORANGE, 14, 40)
    f = who(c, "di", 650, 450, 270, "point", "hip", "happy", look=-.8)


# hotel occupancy averaged = tỷ lệ trung bình lấp đầy khách sạn
@s("Daily/Part 7/assets/vocabulary-occupancy.webp")
def _(c):
    night(c, 520, moon_=(60, 70))
    c.rrect(110, 60, 450, 560, "#5b6cb8", r=8, **F)
    c.rrect(170, 26, 390, 84, RED, r=8, **F)
    c.text((280, 57), "CITY INN", 38, color=WHITE)
    for i in range(20):
        x, y = 152 + (i % 4) * 74, 110 + (i // 4) * 74
        on = i not in (3, 9, 12, 18)
        c.rrect(x, y, x + 50, y + 54, "#ffe08a" if on else "#2b3263", r=5, **F)
        (c.oval(x + 25, y + 24, 9, 9, "#c98a4e", **F), c.shape([(x + 10, y + 54), (x + 14, y + 38), (x + 36, y + 38), (x + 40, y + 54)], "#c98a4e", **F)) if on else None
    c.rrect(244, 492, 316, 560, "#ffe9b8", r=4, **F)
    c.rrect(490, 110, 780, 450, WHITE, r=14, **F)
    vals = (.7, .95, .62, .86, .87)
    [c.rrect(516 + i * 50, 390 - v * 180, 552 + i * 50, 390, BLUE, r=4, **F) for i, v in enumerate(vals)]
    [c.text((534 + i * 50, 418), t, 26, color=NAVY) for i, t in enumerate("JFMAM")]
    [seg(c, 508 + i * 24, 246, 520 + i * 24, 246, RED, 7) for i in range(11)]
    c.text((635, 160), "80%", 70, color=RED)


# incoming = đang đến, đang vào
@s("Daily/Part 7/assets/vocabulary-incomingoutgoing.webp")
def _(c):
    full(c, "#e4effb", "#7d84a0", 440)
    c.poly(rect_pts(396, 0, 404, 600), WHITE, **F)
    c.rrect(20, 30, 380, 110, GREEN, r=12, **F)
    c.text((160, 72), "IN", 60, color=WHITE)
    leader(c, [(230, 70), (330, 70)], WHITE, w=13, head=36)
    c.rrect(420, 30, 780, 110, ORANGE, r=12, **F)
    c.text((520, 72), "OUT", 60, color=WHITE)
    leader(c, [(620, 70), (730, 70)], WHITE, w=13, head=36)
    c.rrect(262, 200, 396, 440, "#c3cde0", r=4, **F)
    c.rrect(284, 260, 396, 440, "#59607e", r=4, **F)
    c.rrect(404, 200, 538, 440, "#c3cde0", r=4, **F)
    c.rrect(404, 260, 516, 440, "#59607e", r=4, **F)
    van(c, 160, 500, 240, GREEN)
    van(c, 640, 500, 240, ORANGE)
    leader(c, [(60, 560), (330, 560)], GREEN, w=17, head=46)
    leader(c, [(470, 560), (750, 560)], ORANGE, w=17, head=46)
    [env(c, x, y, 70, a, "#fbdc9c") for x, y, a in ((90, 180, -8), (180, 220, 8))]
    [env(c, x, y, 70, a, WHITE) for x, y, a in ((620, 220, -8), (720, 180, 8))]
    curve(c, (110, 250), (240, 290), -26, GREEN, 9, 26)
    curve(c, (560, 290), (690, 250), -26, ORANGE, 9, 26)


# spreading rapidly = lan rộng nhanh chóng
@s("Daily/Part 7/assets/vocabulary-spreading.webp")
def _(c):
    full(c, "#f6f2ea")
    r = random.Random(7)
    for k, (X, n) in enumerate(((20, 1), (282, 12), (544, 40))):
        c.rrect(X, 110, X + 236, 470, WHITE, r=14, **F)
        c.rrect(X, 60, X + 236, 104, (GREEN, ORANGE, RED)[k], r=10, **F)
        c.text((X + 118, 83), "DAY %d" % (k + 1), 34, color=WHITE)
        pts = [(X + 34 + i * 34 , 146 + j * 36) for j in range(9) for i in range(6)]
        pts.sort(key=lambda p: (p[0] - X - 118) ** 2 + (p[1] - 300) ** 2)
        for i, (x, y) in enumerate(pts):
            col = RED if i < n else "#c3cade"
            c.oval(x, y - 7, 6.5, 6.5, col, **F)
            c.shape([(x - 10, y + 13), (x - 8, y + 1), (x + 8, y + 1), (x + 10, y + 13)], col, **F)
    [leader(c, [(a, 290), (a + 26, 290)], NAVY, w=9, head=22) for a in (252, 514)]
    chart(c, 60, 494, 740, 584, (.02, .04, .1, .22, .5, 1), RED, 8, False, False, True)


# purveyor = nhà cung cấp, người bán hàng hóa
@s("Daily/Part 7/assets/vocabulary-purveyor.webp")
def _(c):
    full(c, "#fdf0dc", "#c9d1e3", 480)
    c.rrect(60, 190, 540, 560, WOOD, r=6, **F)
    c.poly(rect_pts(76, 206, 524, 400), "#6d4a34", **F)
    awning(c, 40, 560, 130, 74, GREEN)
    c.rrect(150, 60, 450, 122, NAVY, r=8, **F)
    c.text((300, 92), "FINE FOODS", 42, color=WHITE)
    f = behind(c, "gus", 300, 420, 290, "give", "give", "happy", look=.5, role="clerk")
    c.rrect(40, 400, 560, 436, "#c98a4e", r=6, **F)
    c.poly(rect_pts(60, 436, 540, 560), "#e3bd92", **F)
    cheese(c, 120, 400, 90)
    cheese(c, 200, 400, 70, "#ffe39a")
    bottle(c, 440, 400, 110, "#7a2f3a")
    bottle(c, 484, 400, 110, GREEN)
    [c.oval(120 + i * 60, 486, 22, 16, "#b9574f", **F) for i in range(3)]
    [c.oval(120 + i * 60, 486, 14, 9, "#f2b4a8", **F) for i in range(3)]
    [bread(c, 340 + i * 74, 506, 66) for i in range(3)]
    star(c, 510, 92, 26)
    star(c, 90, 92, 26)
    f = who(c, "an", 700, 592, 420, (10, 11, "grip"), "down", "happy", look=-.8, role="chef")
    x, y = f["hands"][0]
    c.poly([(x - 28, y + 26), (x - 14, y - 6), (x, y + 26)], "#e3b071", **F)
    c.oval(x + 18, y + 22, 13, 13, RED, **F)
    bag(c, x, y + 116, 78, 98, "#e9c48f", None)
    regrip(c, f, 0)


# procure = thu mua
@s("Daily/Part 7/assets/vocabulary-procure.webp")
def _(c):
    outdoor(c, 420, sun_=None, clouds=((300, 60, .7),))
    c.poly(rect_pts(-5, 470, 805, 605), "#c9d1e3", **F)
    van(c, 170, 500, 310, ORANGE)
    [box(c, x, y, 66, 56) for x, y in ((120, 590), (190, 590), (155, 534))]
    f = who(c, "max", 330, 592, 400, "hip", (13, 4, "grip"), "happy", look=.8, role="mechanic")
    g = who(c, "ivy", 610, 592, 410, (13, 2, "grip"), (9, 8, "grip"), "happy", look=-.8, role="lady")
    x, y = f["hands"][1]
    box(c, x + 18, y + 34, 76, 62)
    a, b = g["hands"][0]
    bill(c, a - 2, b - 16, 86, -10)
    bill(c, a + 4, b - 26, 86, 4)
    p, q = g["hands"][1]
    clipb(c, p + 6, q, 60, 80, 6, 3, "vvv")
    c.rrect(560, 40, 780, 150, WHITE, r=10, **F)
    c.text((670, 74), "ORDER", 34, color=NAVY)
    [box(c, 600 + i * 26, 136, 22, 20) for i in range(3)]
    c.text((726, 124), "x 50", 32, color=ORANGE)
    leader(c, [(420, 176), (520, 176)], ORANGE, w=11, head=30)
    leader(c, [(520, 212), (420, 212)], GREEN, w=11, head=30)


# scavenger hunt = trò chơi săn tìm kho báu
@s("Daily/Part 7/assets/vocabulary-scavengerhunt.webp")
def _(c):
    outdoor(c, 380, sun_=(730, 70), clouds=((560, 70, .8),))
    [tree(c, x, y, h) for x, y, h in ((420, 420, 190), (742, 430, 210))] if "tree" in globals() else None
    c.rrect(30, 40, 330, 560, BROWN, r=16, **F)
    c.rrect(50, 74, 310, 540, WHITE, r=6, **F)
    c.rrect(130, 24, 230, 64, STEEL, r=10, **F)
    def leaf(x, y):
        c.shape([(x - 34, y + 16), (x - 10, y - 20), (x + 34, y - 20), (x + 14, y + 16)], GREEN, **F)
        seg(c, x - 40, y + 22, x + 22, y - 12, "#2f8a5a", 5)
    def feather(x, y):
        c.shape([(x - 36, y + 18), (x - 14, y - 16), (x + 36, y - 24), (x + 12, y + 10)], BLUE, **F)
        seg(c, x - 44, y + 26, x + 26, y - 16, NAVY, 4)
        [seg(c, x - 16 + i * 16, y + 4 - i * 9, x - 14 + i * 16, y + 18 - i * 11, WHITE, 3) for i in range(3)]
    def shell(x, y):
        c.shape([(x - 34, y - 2), (x - 20, y - 24), (x, y - 30), (x + 20, y - 24), (x + 34, y - 2), (x + 8, y + 24), (x - 8, y + 24)], "#f5b7a0", **F)
        [seg(c, x, y + 20, x + k * 13, y - 22, "#d9826b", 4) for k in (-2, -1, 0, 1, 2)]
    def rock(x, y):
        c.shape([(x - 34, y + 20), (x - 28, y - 10), (x - 2, y - 26), (x + 28, y - 8), (x + 34, y + 20)], "#9aa3b8", **F)
        c.stroke([(x - 14, y - 4), (x + 2, y - 12)], WHITE, w=5)
    for i, (d, ok) in enumerate(((leaf, 1), (shell, 1), (feather, 0), (rock, 0))):
        y = 134 + i * 108
        d(120, y)
        box_(c, 206, y - 28, 262, y + 28, WHITE, 8, NAVY, 5)
        if ok:
            c.stroke([(216, y), (230, y + 16), (256, y - 24)], GREEN, w=10)
    [c.oval(x, y, r, r * .8, col, **F) for x, y, r, col in ((620, 540, 70, "#3f9a63"), (672, 556, 52, "#4fb477"), (566, 566, 44, "#4fb477"))]
    feather(612, 456)
    f = who(c, "boy", 446, 572, 320, "up", (24, 13, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    g = who(c, "girl", 738, 566, 250, (24, 8, "point"), "up", "laugh", look=-.8)
    mag(c, 610, 452, 44, 232)
    hand(c, x - 3, y - 3, 3.2, 50, "grip", SKIN[0])


# record high = mức cao kỷ lục
@s("Daily/Part 7/assets/vocabulary-recordhigh.webp")
def _(c):
    blob(c)
    X0, Y0, X1, Y1 = 90, 60, 560, 520
    c.stroke([(X0, Y0), (X0, Y1), (X1, Y1)], NAVY, w=8)
    V = [(120, .3), (180, .46), (236, .36), (300, .62), (356, .5), (410, .56), (452, .7), (500, 1.02)]
    P = [(x, Y1 - v * 390) for x, v in V]
    ym = Y1 - .62 * 390
    [seg(c, x, ym, x + 18, ym, GREY, 5) for x in range(X0 + 14, X1, 34)]
    c.shape([(P[0][0], Y1 - 4)] + P + [(P[-1][0], Y1 - 4)], "#d3efdd", smooth=False, **F)
    c.stroke(P, GREEN, w=12)
    [c.oval(x, y, 11, 11, WHITE, **F) for x, y in P]
    [c.oval(x, y, 7, 7, GREEN, **F) for x, y in P]
    c.oval(300, P[3][1], 15, 15, STEEL, **F)
    c.oval(*P[-1], 21, 21, RED, **F)
    flag(c, P[-1][0], P[-1][1] - 14, 84, RED) if P[-1][1] > 100 else None
    sparkles(c, [(430, 110), (452, 190), (556, 170)], YELLOW, 24)
    f = who(c, "hal", 680, 566, 400, "cheer", "cheer", "laugh", look=-.6)


# press release = thông cáo báo chí
@s("Daily/Part 7/assets/vocabulary-pressrelease.webp")
def _(c):
    full(c, "#eaf3fb", "#cfdcee", 500)
    tower(c, 118, 500, 150, 330, "#8fa9dc", 3)
    c.rrect(76, 134, 160, 166, NAVY, r=5, **F)
    star(c, 118, 150, 12, YELLOW)
    X, Y = 366, 300
    c.rrect(X - 98, Y - 146, X + 98, Y + 146, WHITE, r=6, **F)
    c.stroke(rr(X - 98, Y - 146, X + 98, Y + 146, 6), LINE, w=4, closed=True)
    c.rrect(X - 98, Y - 146, X + 98, Y - 96, NAVY, r=6, **F)
    star(c, X - 66, Y - 121, 15, YELLOW)
    [seg(c, X - 34, y, x, y, WHITE, 7) for y, x in ((Y - 130, X + 74), (Y - 112, X + 40))]
    [seg(c, X - 76, Y - 70 + i * 24, X + (76 if i % 4 != 3 else 20), Y - 70 + i * 24, "#b9c3d8", 8) for i in range(6)]
    stampmark(c, X + 28, Y + 104, "OFFICIAL", RED, -10, 25)
    horn(c, 250, 130, 70, -20)
    [leader(c, p, ORANGE, w=12, head=34) for p in ([(206, 330), (254, 330)], [(484, 230), (556, 160)], [(484, 310), (556, 310)], [(484, 390), (556, 460)])]
    c.rrect(590, 60, 770, 196, "#fffdf6", r=5, **F)
    c.stroke(rr(590, 60, 770, 196, 5), LINE, w=4, closed=True)
    c.text((680, 82), "DAILY NEWS", 23, color=DARK)
    frame(c, 632, 142, 66, 70, "#c9cfdf")
    [seg(c, 680, 114 + i * 18, 756, 114 + i * 18, "#b9c3d8", 6) for i in range(4)]
    tv(c, 680, 372, 184, "#eaf2fd")
    c.rrect(600, 268, 760, 294, NAVY, r=3, **F)
    star(c, 616, 281, 8, YELLOW)
    [seg(c, 604 + 6, y, x, y, "#b9c3d8", 6) for y, x in ((312, 750), (328, 720))]
    micx = None
    phone(c, 680, 490, 176, 0, "#eaf2fd", DARK, .56)
    c.rrect(640, 424, 720, 448, NAVY, r=3, **F)
    star(c, 654, 436, 7, YELLOW)
    [seg(c, 648, 464 + i * 17, 712 if i % 3 != 2 else 684, 464 + i * 17, "#b9c3d8", 6) for i in range(5)]
