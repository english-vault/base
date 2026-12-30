"""Cảnh vẽ cho Part 7/2022/assets (156 cảnh)."""
from common import *


# Yummy = ngon, ngon miệng
@s("Part 7/2022/assets/vocabulary-yummy.webp")
def _(c):
    blob(c, "#fdeef3")
    f = behind(c, "girl", 400, 430, 520, (16, -2, "grip"), "thumb", "yum", look=0)
    desk(c, 100, 430, 700, WOOD)
    x, y = f["hands"][0]
    c.poly([(x - 26, y - 20), (x + 26, y - 20), (x, y + 60)], "#e0a04f", **F)
    c.oval(x, y - 40, 34, 30, PINK, **F)
    c.oval(x, y - 78, 28, 26, "#8a4b2f", **F)
    c.oval(x, y - 108, 10, 10, RED, **F)
    cake(c, 580, 430, 130, 3)
    bowl(c, 200, 430, 130, BLUE, RED)
    [heart(c, a, b, k) for a, b, k in ((200, 130, 26), (600, 120, 30), (680, 220, 20), (130, 240, 18))]


# short on time = hạn chế về mặt thời gian
@s("Part 7/2022/assets/vocabulary-short-on-time.webp")
def _(c):
    blob(c, "#fdeae6")
    f = behind(c, "hal", 330, 420, 430, (12, 2, "grip"), (12, -2, "grip"), "worried", look=.6, role="suit")
    drops(c, f)
    desk(c, 60, 420, 740)
    x, y = f["hands"][0]
    burger(c, x, y + 8, 80)
    x, y = f["hands"][1]
    phone(c, x + 6, y - 20, 70, 8)
    bowl(c, 480, 420, 110, BLUE, ORANGE)
    steam(c, 480, 360)
    hourglass(c, 650, 410, 210, .08)
    clock_(c, 600, 110, 70, 12, 55)
    c.poly([(600, 110)] + ellipse_pts(600, 110, 56, 56, 6, -120, -90), RED, **F)


# Turn off of = rẽ khỏi, quẹo ra khỏi (một con đường)
@s("Part 7/2022/assets/vocabulary-turn-off-proceed-onto.webp")
def _(c):
    full(c, "#cfe8c2")
    c.poly(rect_pts(240, -5, 340, 605), "#8b93ad", **F)
    c.poly(rect_pts(240, 210, 805, 310), "#8b93ad", **F)
    [c.poly(rect_pts(286, y, 294, y + 30), WHITE, **F) for y in (20, 80, 140, 340, 400, 460, 520, 580)]
    [c.poly(rect_pts(x, 256, x + 34, 264), WHITE, **F) for x in range(380, 800, 70)]
    c.stroke([(315, 590), (315, 300), (345, 284), (640, 284)], RED, w=20, smooth=False)
    c.poly([(630, 252), (700, 284), (630, 316)], RED, **F)
    house(c, 120, 200, 140)
    bush_tree(c, 60, 440, 110)
    bush_tree(c, 160, 520, 130)
    shop(c, 520, 190, 150, 130, "#fbe3bd", "CAFE", RED)
    bush_tree(c, 690, 180, 120)
    [bush_tree(c, x, 480, 130) for x in (470, 740)]
    house(c, 600, 540, 150, "#dcebfa", BLUE)
    c.rrect(60, 556, 226, 594, GREEN, r=6, **F)
    c.text((143, 576), "River St", 28, color=WHITE)
    c.rrect(560, 326, 790, 366, GREEN, r=6, **F)
    c.text((675, 347), "Elmont Ave", 30, color=WHITE)


# most economical way = cách tiết kiệm nhất
@s("Part 7/2022/assets/vocabulary-most-economical-way.webp")
def _(c):
    for i, (col, t, ok) in enumerate((("#f3e3e1", "$180", 0), ("#dff5e4", "$12", 1), ("#f3e3e1", "$75", 0))):
        a = 14 + i * 262
        c.rrect(a, 40 if ok else 80, a + 250, 560 if ok else 530, col, r=20, **F)
        x = a + 125
        if ok:
            c.stroke(rr(a, 40, a + 250, 560, 20), GREEN, w=9, closed=True)
        if i == 0:
            plane(c, x, 210, 200, -10)
        elif i == 1:
            train(c, a + 18, 260, a + 232, GREEN)
        else:
            taxi(c, x, 250, 190)
        tag(c, x - 6, 360, t, GREEN if ok else "#b9a3a0", 50 if ok else 40)
        (coins(c, x, 520, (0, 1, 5)[0] or (7, 1, 4)[i], 30) if not ok else coin(c, x, 470, 30))
    okc(c, 400, 60, 40)


# Get the most out of something = tận dụng tối đa, khai thác hiệu quả nhất từ cái gì đó
@s("Part 7/2022/assets/vocabulary-get-the-most-out-of.webp")
def _(c):
    blob(c, "#fff6d0")
    c.poly(rect_pts(-5, 520, 805, 605), WOOD, **F)
    glass(c, 400, 556, 240, .93, "#ffd23f", w=84)
    for x, y in ((140, 530), (220, 556), (610, 550), (690, 526)):
        c.oval(x, y, 48, 26, YELLOW, **F)
        c.oval(x, y - 6, 40, 17, "#f7f0c0", **F)
    c.poly([(330, 170), (400, 90), (480, 170), (440, 236), (366, 236)], YELLOW, **F)
    c.oval(400, 164, 104, 66, YELLOW, **F)
    [c.oval(x, 252 + i * 24, 7, 11, "#ffd23f", **F) for i, x in enumerate((400, 398))]
    hand(c, 484, 158, 15, 186, "grip", SKIN[2])
    c.tube([(830, 60), (540, 150)], 76, 54, TEAL, **F)
    hand(c, 316, 166, 15, -6, "grip", SKIN[2], -1)
    c.tube([(-30, 60), (262, 156)], 76, 54, TEAL, **F)
    marks(c, 400, 150, -90, 90, 120, 5, 26, ORANGE, 8)


# prospective = triển vọng
# prospective = tiềm năng; trong tương lai
@s("Part 7/2022/assets/vocabulary-prospective.webp", "Part 7/2024/assets/vocabulary-prospective.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 360)
    shop(c, 110, 566, 180, 260, "#fbe3bd", "GYM", RED)
    f = who(c, "eva", 290, 566, 400, "hip", (23, 2, "grip"), "happy", look=.9, top=RED)
    x, y = f["hands"][1]
    sheet(c, x + 20, y - 24, 60, 80, 10, 3)
    for n, x, fc in (("jo", 470, "smile"), ("di", 590, "think"), ("max", 710, "smile")):
        who(c, n, x, 566, 370, "chin" if n == "di" else (16, 2, "open") if n == "jo" else "down", "down", fc, look=-.9)
        c.stroke(ellipse_pts(x, 104, 44, 44, 40), "#9fb2cf", w=5, closed=True)
        star(c, x, 104, 24, GOLD) if n == "jo" else heart(c, x, 104, 20) if n == "di" else c.text((x, 105), "?", 50, color=ORANGE)


# We're backed up with a big job for Noble Architects = Chúng ta đang còn tồn đọng một dự án lớn cho Noble Architects.
@s("Part 7/2022/assets/vocabulary-backed-up-with-a-big-job.webp")
def _(c):
    full(c, "#eef0f8", "#c9cfdf", 480)
    f = behind(c, "max", 400, 440, 370, "head", "phone", "worried", look=.3)
    drops(c, f, -1)
    x, y = f["hands"][1]
    phone(c, x + 4, y - 12, 56, 6)
    desk(c, 60, 440, 740)
    for x, n in ((130, 13), (230, 9), (590, 11), (690, 15)):
        pile(c, x, 440, n, 96)
    clock_(c, 640, 100, 50, 6, 45)
    cal(c, 170, 110, 170, 140, {i: "x" for i in range(4)}, cols=5, rows=3)
    c.rrect(280, 480, 520, 560, WHITE, r=6, **F)
    tower(c, 330, 552, 44, 60, BLUE, 3, 3)
    c.stroke([(380, 548), (380, 500), (430, 490), (480, 520), (480, 548), (380, 548)], NAVY, w=4)


# How about first thing tomorrow? = Thế sáng sớm ngày mai thì sao?
@s("Part 7/2022/assets/vocabulary-first-thing-tomorrow.webp")
def _(c):
    c.poly([(-5, -5), (430, -5), (370, 605), (-5, 605)], "#e4f1fb", **F)
    c.poly([(430, -5), (805, -5), (805, 605), (370, 605)], "#fdeedd", **F)
    c.poly([(424, -5), (436, -5), (376, 605), (364, 605)], WHITE, **F)
    f = who(c, "ivy", 150, 580, 400, "hip", "phone", "smile", look=.9)
    x, y = f["hands"][1]
    phone(c, x + 4, y - 12, 60, 6)
    f = who(c, "jo", 650, 580, 400, "phone", "thumb", "happy", look=-.9)
    x, y = f["hands"][0]
    phone(c, x - 4, y - 12, 60, -6)
    say(c, 270, 100, 280, 150, (190, 190))
    c.poly(ellipse_pts(210, 130, 40, 40, 20, 180, 360), YELLOW, **F)
    [seg(c, 210 + 52 * math.cos(math.radians(a)), 130 + 52 * math.sin(math.radians(a)), 210 + 66 * math.cos(math.radians(a)), 130 + 66 * math.sin(math.radians(a)), ORANGE, 6) for a in (-160, -125, -90, -55, -20)]
    seg(c, 146, 134, 274, 134, ORANGE, 7)
    clock_(c, 340, 98, 48, 8, 0)


# reportedly = theo báo cáo, theo đưa tin, được cho là, nghe nói là
@s("Part 7/2022/assets/vocabulary-reportedly.webp")
def _(c):
    full(c, "#25306b")
    c.rrect(230, 60, 770, 380, "#141a40", r=12, **F)
    phone(c, 420, 220, 230, 0, "#2f3a73", "#3a4378")
    c.text((420, 222), "?", 120, color=YELLOW)
    c.poly(rect_pts(230, 316, 770, 380), RED, **F)
    c.text((500, 349), "NEW PHONE NEXT MONTH?", 34, color=WHITE)
    c.text((620, 200), "2027", 60, color="#8fa3d9")
    f = who(c, "eva", 130, 590, 430, "hip", (8, -2, "grip"), "surprised", look=.8, role="lady", jacket=RED)
    x, y = f["hands"][1]
    mic(c, x - 4, y - 24, 66, -14)
    say(c, 330, 460, 200, 84, (220, 330), "They say...", size=32)
    crowd(c, 606, 4, 90, 5, 480, 780)


# That said = tuy nhiên, dù vậy, nói vậy chứ
@s("Part 7/2022/assets/vocabulary-that-said.webp")
def _(c):
    blob(c)
    tower(c, 400, 560, 230, 300, "#fbe3bd", 5, 4, win="#a9d4f0")
    c.rrect(320, 210, 480, 262, NAVY, r=8, **F)
    c.text((400, 237), "HOTEL", 38, color=WHITE)
    c.oval(150, 150, 110, 110, "#fbdcd6", **F)
    c.text((150, 130), "$$$", 64, color=RED)
    emoji(c, 150, 200, 34, "sad")
    c.oval(650, 150, 110, 110, "#d6f1df", **F)
    stars(c, 650, 130, 5, 17, 36)
    emoji(c, 650, 200, 34, "happy")
    curve(c, (270, 110), (530, 110), -60, ORANGE, 13, 38)
    who(c, "an", 150, 575, 290, "shrug", "hip", "worried", look=.7)
    f = who(c, "leo", 650, 575, 290, (14, 4, "grip"), "tray", "happy", look=-.7, role="waiter")
    x, y = f["hands"][1]
    cup(c, x + 4, y + 2, 40)


# sound financial strategy = chiến lược tài chính vững chắc, đúng đắn
@s("Part 7/2022/assets/vocabulary-sound-financial-strategy.webp")
def _(c):
    full(c, "#dfe8f6")
    cloud(c, 120, 80, 1.2, "#8593b3")
    bolt(c, 130, 140, 70)
    c.poly(rect_pts(-5, 540, 805, 605), "#b9c3d8", **F)
    c.rrect(250, 440, 770, 560, "#8b93ad", r=6, **F)
    [seg(c, x, 440, x, 500, "#767f9c", 4) for x in (380, 510, 640)]
    seg(c, 250, 500, 770, 500, "#767f9c", 4)
    [seg(c, x, 500, x, 560, "#767f9c", 4) for x in (320, 450, 580, 710)]
    for x, n in ((320, 5), (430, 8), (540, 11), (650, 15)):
        coins(c, x, 436, n, 40)
    leader(c, [(290, 280), (410, 220), (520, 170), (690, 90)], GREEN, w=13, head=38)
    shield(c, 730, 380, 56, BLUE)
    who(c, "gus", 140, 575, 380, "hip", "point", "happy", look=.9, role="suit")


# unparalleled = vô song, không gì sánh bằng
@s("Part 7/2022/assets/vocabulary-unparalleled.webp")
def _(c):
    full(c, "#dfeefb", "#c3d6ee", 500)
    for x, h, col in ((130, 90, "#aab8d6"), (240, 130, "#aab8d6"), (560, 110, "#aab8d6"), (670, 80, "#aab8d6")):
        c.rrect(x - 44, 540 - h, x + 44, 540, col, r=6, **F)
    c.rrect(340, 150, 460, 540, GOLD, r=8, **F)
    c.poly([(350, 146), (450, 146), (464, 80), (424, 112), (400, 60), (376, 112), (336, 80)], YELLOW, **F)
    [c.oval(x, y, 9, 9, RED, **F) for x, y in ((336, 78), (400, 56), (464, 78))]
    c.text((400, 220), "1", 90, color=WHITE)
    marks(c, 400, 120, -90, 90, 130, 3, 60, ORANGE, 8)
    who(c, "leo", 185, 590, 250, "cheek", "cheek", "surprised", look=.8)
    who(c, "fay", 620, 590, 250, "point", "chest", "surprised", look=-.8)
    stars(c, 400, 480, 3, 18, 36, color=WHITE)


# Knowing nothing = Không biết gì
@s("Part 7/2022/assets/vocabulary-knowing-nothing.webp")
def _(c):
    blob(c)
    f = behind(c, "leo", 400, 420, 460, "shrug", "shrug", "confused", look=.2)
    desk(c, 100, 420, 700)
    [qm(c, x, y, k, col, a) for x, y, k, col, a in ((130, 130, 110, RED, -14), (250, 90, 70, ORANGE, 8), (560, 80, 80, BLUE, -8), (680, 150, 110, PURPLE, 14), (110, 300, 60, BLUE, 10), (720, 320, 60, ORANGE, -10))]
    with turn(c, 560, 380, 8):
        box_(c, 510, 300, 640, 420, WHITE, 6)
    c.text((580, 344), "0/10", 44, color=RED, angle=-8)


# on a regular basis = thường xuyên, đều đặn; định kỳ
@s("Part 7/2022/assets/vocabulary-on-a-regular-basis.webp")
def _(c):
    blob(c)
    at = cal(c, 580, 190, 340, 260, {1: "v", 8: "v", 15: "v", 22: "v", 29: "v"}, title=None)
    c.stroke(ellipse_pts(580, 440, 60, 60, 30, -60, 230), GREEN, w=12)
    c.poly([(596, 372), (640, 392), (600, 420)], GREEN, **F)
    ground(c, 260, 574, 220)
    c.rrect(230, 330, 400, 560, STEEL, r=10, **F)
    c.oval(315, 400, 40, 40, "#e6ebf5", **F)
    seg(c, 315, 400, 334, 376, RED, 5)
    [c.oval(276 + i * 38, 480, 11, 11, (GREEN, YELLOW, RED)[i], **F) for i in range(3)]
    c.poly(rect_pts(256, 510, 374, 540), "#767f9c", **F)
    f = who(c, "jo", 130, 566, 420, (9, 14, "grip"), (20, 4, "grip"), "smile", look=.9, role="mechanic")
    x, y = f["hands"][0]
    clipb(c, x, y, 70, 90, -6, 3, "vv ")
    x, y = f["hands"][1]
    wrench(c, x, y, 60, -20)


# tentative = dự kiến, tạm thời
@s("Part 7/2022/assets/vocabulary-tentative.webp")
def _(c):
    blob(c)
    cal(c, 510, 270, 420, 360, {}, title="JUNE")
    X, Y = 516, 314
    [c.stroke(ellipse_pts(X, Y, 50, 44, 5, a, a + 22), "#7d84a0", w=7) for a in range(0, 360, 40)]
    c.text((X, Y + 2), "?", 60, color="#7d84a0")
    f = who(c, "eva", 160, 700, 520, "chin", (24, 0, "grip"), "think", look=.9)
    x, y = f["hands"][1]
    pen(c, x + 128, y - 14, 160, 174, YELLOW, True)
    memo(c, 660, 500, 170, 90, "maybe?", 36, deg=-4)


# tentative itinerary = lịch trình dự kiến
@s("Part 7/2022/assets/vocabulary-tentative-itinerary.webp")
def _(c):
    full(c, "#e3bd92")
    c.poly(rect_pts(-5, -5, 805, 605), WOOD, **F)
    c.rrect(130, 30, 620, 640, "#fffdf6", r=8, **F)
    for i, t in enumerate(("DAY 1", "DAY 2", "DAY 3")):
        y = 120 + i * 180
        c.text((200, y), t, 34, color=NAVY)
        [c.stroke(rr(270 + k * 120, y - 54, 370 + k * 120, y + 54, 10)[j:j + 3], "#8fa3c9", w=4) for k in range(2 + 0) for j in range(0, len(rr(0, 0, 1, 1, 10)) - 2, 5)]
        if i < 2:
            [seg(c, 200, y + 50 + q * 26, 200, y + 62 + q * 26, "#8fa3c9", 6) for q in range(3)]
        if i == 0:
            plane(c, 320, y, 84, -8)
            tower(c, 440, y + 42, 50, 80, BLUE, 3)
        elif i == 1:
            c.poly([(320, y - 46), (346, y + 42), (334, y + 42), (320, y + 6), (306, y + 42), (294, y + 42)], RED, **F)
            seg(c, 304, y + 4, 336, y + 4, RED, 6)
            bowl(c, 440, y + 26, 76, ORANGE, GREEN)
        else:
            c.text((320, y), "?", 70, color="#8fa3c9")
            c.text((440, y), "?", 70, color="#8fa3c9")
    pen(c, 610, 330, 230, -60, YELLOW, True)
    luggage(c, 710, 570, 150, RED)


# detail-oriented = tỉ mỉ, chú ý chi tiết
@s("Part 7/2022/assets/vocabulary-detailoriented.webp")
def _(c):
    blob(c)
    f = behind(c, "cy", 220, 440, 460, "front", (24.6, 12, "grip"), "think", look=.9, glasses=True)
    desk(c, 30, 440, 770)
    with turn(c, 540, 280, 0):
        box_(c, 400, 80, 680, 430, WHITE, 8)
        [seg(c, 430, 130 + i * 40, 650 - (i % 3) * 30, 130 + i * 40, GREY, 9) for i in range(7)]
    mag(c, 520, 252, 92, 135, .3)
    regrip(c, f, 1)
    c.text((520, 246), "recieve", 40, color=NAVY)
    c.stroke([(494, 274), (504, 280), (514, 274), (524, 280), (534, 274)], RED, w=5)
    [seg(c, 690 + i * 0, 0, 0, 0, RED, 1) for i in range(0)]
    c.rrect(690, 400, 760, 436, YELLOW, r=4, **F)
    [pen(c, 704 + i * 20, 398, 70, -84 + i * 6, (RED, BLUE, GREEN)[i]) for i in range(3)]


# be slated to = được lên lịch, dự kiến sẽ (làm gì / xảy ra)
@s("Part 7/2022/assets/vocabulary-slated.webp")
def _(c):
    outdoor(c, 460, sun_=(100, 90), clouds=((620, 80, .9),))
    shop(c, 330, 560, 400, 400, "#fbe3bd", "BOOKS", GREEN, open_=False)
    c.poly([(150, 330), (510, 300), (510, 370), (150, 400)], YELLOW, **F)
    c.text((330, 352), "OPENING JUNE 1", 40, color=NAVY, angle=5)
    cal(c, 670, 220, 190, 170, {0: "o"}, title="JUNE", cols=6, rows=4)
    ladder(c, 560, 560, 260, 60, 8)
    f = who(c, "max", 670, 585, 290, "hip", (14, 2, "grip"), "happy", look=-.7, role="worker")
    x, y = f["hands"][1]
    hammer(c, x, y, 50, -60)


# ware = đồ dùng (hậu tố -ware)
@s("Part 7/2022/assets/vocabulary-ware.webp")
def _(c):
    full(c, "#fdf3e6")
    c.rrect(60, 40, 740, 560, WOOD, r=8, **F)
    [c.poly(rect_pts(80, 58 + j * 168, 720, 208 + j * 168), "#f6ead8", **F) for j in range(3)]
    for x, col in ((170, RED), (330, BLUE), (490, ORANGE)):
        c.rrect(x - 52, 136, x + 52, 208, col, r=10, **F)
        c.rrect(x - 60, 126, x + 60, 142, tint(col, .15), r=6, **F)
        c.oval(x, 120, 9, 7, DARK, **F)
        [seg(c, x + k * 56, 164, x + k * 74, 164, DARK, 9) for k in (-1, 1)]
    c.oval(620, 180, 50, 24, DARK, **F)
    seg(c, 660, 176, 706, 160, DARK, 10)
    [glass(c, 130 + i * 72, 376, 90, .6, "#8cc8ec") for i in range(4)]
    [(c.poly(ellipse_pts(x, 300, 26, 44, 20, 0, 180), "#8cc8ec", **F), seg(c, x, 336, x, 370, "#8cc8ec", 6), seg(c, x - 18, 373, x + 18, 373, "#8cc8ec", 6)) for x in (450, 520, 590)]
    bottle(c, 670, 376, 120, TEAL)
    [c.rrect(110, 526 - i * 12, 250, 536 - i * 12, (WHITE, "#d9e6f7")[i % 2], r=5, **F) for i in range(7)]
    [mug(c, x, 544, 66, col, False) for x, col in ((330, GREEN), (420, YELLOW), (510, PINK))]
    [bowl(c, x, 544, 90, col) for x, col in ((620, PURPLE),)]


# disturbance = sự xáo trộn, sự quấy rầy, tiếng ồn gây phiền
@s("Part 7/2022/assets/vocabulary-disturbance.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 430, 605), "#e4ecf8", **F)
    c.poly(rect_pts(444, -5, 805, 605), "#fde3c4", **F)
    c.poly(rect_pts(424, -5, 450, 605), "#8b93ad", **F)
    f = behind(c, "ivy", 200, 430, 420, "cheek", "cheek", "pain", look=.2)
    desk(c, 30, 430, 400)
    openbook(c, 200, 428, 130)
    [c.stroke(ellipse_pts(440, 330, 60 + i * 34, 70 + i * 40, 16, 150, 210), RED, w=9) for i in range(3)]
    f = who(c, "max", 620, 585, 420, (4, 15, "grip"), (4, 15, "grip"), "neutral", look=-.7, role="worker")
    X = 620
    c.rrect(X - 26, 330, X + 26, 440, YELLOW, r=8, **F)
    seg(c, X - 66, 352, X + 66, 352, DARK, 14)
    regrip(c, f)
    c.poly([(X - 10, 440), (X + 10, 440), (X + 5, 560), (X, 575), (X - 5, 560)], STEEL, **F)
    [c.poly([(x, 594), (x + 14, 570), (x + 28, 594)], "#8b7d72", **F) for x in (560, 640, 590)]
    marks(c, X, 565, -90, 44, 80, 5, 40, RED, 8)


# vocational school = trường dạy nghề
@s("Part 7/2022/assets/vocabulary-vocational.webp")
def _(c):
    full(c, "#eaf0fa", "#d9b48c", 480)
    c.rrect(200, 24, 600, 90, NAVY, r=10, **F)
    c.text((400, 58), "TRADE SKILLS", 46, color=WHITE)
    f = who(c, "gus", 130, 580, 420, "hip", "finger", "smile", look=.8, role="mechanic", hat_="hard")
    for i, (n, x) in enumerate((("bo", 330), ("kim", 500), ("leo", 670))):
        f = behind(c, n, x, 430, 300, *(((2, 16.5, "grip", 80), (3, 19, "grip", 110)) if i == 0 else ("front", (12, -3, "grip"))), "smile", look=-.6, role="worker")
        x, y = f["hands"][1]
        g = f if i == 0 else g
        wrench(c, x + 2, y + 2, 74, -62) if i == 1 else hammer(c, x, y + 10, 84, -72) if i == 2 else None
        regrip(c, f, 1) if i else None
    desk(c, 250, 430, 780, WOOD)
    c.rrect(288, 420, 400, 436, "#e6c79a", r=2, **F)
    saw(c, 304, 410, 92, 0)
    regrip(c, g)
    toolbox(c, 580, 430, 70)
    [cog(c, 440 + i * 50, 150, 24, (ORANGE, BLUE)[i], 8) for i in range(2)]
    bolt(c, 640, 160, 60)
    hammer(c, 280, 180, 70, -50)


# discipline = kỷ luật, sự rèn luyện
@s("Part 7/2022/assets/vocabulary-discipline.webp")
def _(c):
    room(c, "#2f3a73", "#25306b", 480, "#26305f")
    window(c, 170, 170, 200, 200, "#f7b58a", lambda a, b, d, e: sun(c, 170, 250, 40, YELLOW, False))
    f = behind(c, "fay", 400, 430, 400, "chin", (8, 16, "grip"), "neutral", look=-.3)
    desk(c, 180, 430, 760)
    openbook(c, 400, 426, 150)
    desklamp(c, 560, 430, 150, YELLOW, -1)
    cal(c, 640, 150, 220, 190, {i: "v" for i in range(0, 25)}, cols=7, rows=5)
    box(c, 690, 430, 110, 70, "#8b93ad", label=None)
    lock(c, 690, 400, 24)
    c.rrect(90, 292, 250, 340, "#141a40", r=8, **F)
    c.text((170, 317), "5:30 AM", 32, color="#ff8a7d")


# sophisticated = tinh vi
@s("Part 7/2022/assets/vocabulary-sophisticated.webp")
def _(c):
    full(c, "#e6edf9", "#c3cade", 500)
    c.rrect(60, 430, 780, 470, DARK, r=18, **F)
    [c.oval(x, 450, 12, 12, STEEL, **F) for x in range(90, 770, 50)]
    [box(c, x, 430, 70, 60, col, tape=False) for x, col in ((160, TEAL), (400, TEAL), (660, TEAL))]
    c.rrect(330, -10, 470, 60, STEEL, r=8, **F)
    c.tube([(400, 50), (330, 150)], 34, 28, ORANGE, **F)
    c.oval(330, 150, 26, 26, NAVY, **F)
    c.tube([(330, 150), (400, 260)], 28, 20, ORANGE, **F)
    c.oval(400, 260, 20, 20, NAVY, **F)
    c.poly([(384, 270), (416, 270), (408, 300), (392, 300)], DARK, **F)
    c.poly([(396, 300), (404, 300), (440, 372), (360, 372)], "#ffb0a6", **F)
    seg(c, 360, 372, 440, 372, RED, 5)
    board(c, 540, 90, 770, 290, "#1f2a55", DARK)
    c.stroke(rr(570, 120, 650, 200, 6), "#62e08a", w=4, closed=True)
    [c.oval(610, 160, q, q, "#1f2a55", **F) or c.stroke(ellipse_pts(610, 160, q, q, 30), "#62e08a", w=3, closed=True) for q in (26, 14)]
    bars(c, 672, 200, (24, 50, 74), 18, 8, (BLUE,))
    c.text((655, 250), "99.9%", 40, color="#62e08a")
    cog(c, 130, 130, 60, "#aab8d6", 10)
    cog(c, 214, 196, 38, "#c3cee6", 8, 12)
    okc(c, 720, 350, 30)


# institutional = thể chế
@s("Part 7/2022/assets/vocabulary-institutional.webp")
def _(c):
    full(c, "#dff0fb", "#a9d9a0", 330)
    [cloud(c, x, y, k) for x, y, k in ((300, 50, .6), (560, 44, .6))]
    tower(c, 120, 340, 170, 230, "#c3d3ee", 4, 4)
    c.rrect(84, 66, 156, 122, WHITE, r=5, **F)
    c.poly(rect_pts(112, 72, 128, 116), RED, **F)
    c.poly(rect_pts(98, 86, 142, 102), RED, **F)
    hall(c, 400, 340, 330, sign=None)
    c.rrect(296, 176, 504, 216, NAVY, r=6, **F)
    c.text((400, 197), "UNIVERSITY", 30, color=WHITE)
    hall(c, 680, 340, 210, "#d9e2f3", sign=None)
    c.rrect(630, 222, 730, 254, NAVY, r=5, **F)
    c.text((680, 239), "BANK", 24, color=WHITE)
    [leader(c, p, GREEN, w=13, head=38) for p in ([(120, 372), (304, 456)], [(690, 372), (506, 456)])]
    coin(c, 206, 380, 24)
    coin(c, 604, 380, 24)
    c.glow(474, 400, 74, "#ffe08a", .9)
    f = who(c, "eva", 390, 592, 220, "cheer", (23, -10, "grip"), "laugh", look=.4)
    x, y = f["hands"][1]
    bulb(c, x + 12, y - 28, 32)
    [who(c, n, q, 592, 180, l, r, "happy", look=d) for n, q, l, r, d in (("jo", 250, "clap", "clap", .8), ("cy", 580, "clap", "clap", -.8))]


# faculty = giảng viên
@s("Part 7/2022/assets/vocabulary-faculty.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((90, 80, .8), (710, 70, .8)))
    hall(c, 400, 450, 640)
    c.rrect(250, 196, 550, 250, NAVY, r=8, **F)
    c.text((400, 225), "UNIVERSITY", 44, color=WHITE)
    for n, x, h, a in (("gus", 110, 380, dict(jacket=BROWN, tie=NAVY)), ("ivy", 230, 370, dict(jacket=TEAL, glasses=True)), ("jo", 350, 400, dict(jacket=NAVY, tie=RED)), ("nan", 465, 370, dict(jacket=PURPLE)), ("hal", 580, 390, dict(jacket="#59607e", tie=GREEN)), ("eva", 695, 370, dict(jacket=ORANGE, glasses=True))):
        f = who(c, n, x, 588, h * .82, (3, 13, "grip"), "down", "smile", look=0, **a)
        X, Y = f["hands"][0]
        book(c, X + 6, Y, 46, 60, (RED, BLUE, YELLOW, GREEN, RED, BLUE)[[110, 230, 350, 465, 580, 695].index(x)], 6)


# Board of Trustees = Hội đồng Quản trị
@s("Part 7/2022/assets/vocabulary-board.webp")
def _(c):
    full(c, "#5e4a3a", "#3f3028", 500)
    [c.rrect(x, 40, x + 150, 230, "#6f5946", r=4, **F) for x in (40, 230, 420, 610)]
    frame(c, 400, 120, 130, 120, GOLD, None)
    hall(c, 400, 160, 96)
    for n, x in (("gus", 100), ("nan", 250), ("hal", 400), ("ivy", 550), ("pop", 700)):
        behind(c, n, x, 400, 320, "front", "pointup" if n == "hal" else "front", "smile" if n != "hal" else "happy", look=(400 - x) / 330, jacket="#38405f", top="#f3f6fc", tie=RED if n in ("gus", "hal", "pop") else None)
    c.poly([(30, 400), (770, 400), (820, 605), (-20, 605)], WOOD, **F)
    [c.poly([(x - 36, 430), (x + 36, 430), (x + 42, 474), (x - 42, 474)], WHITE, **F) for x in (110, 250, 550, 690)]
    box_(c, 330, 420, 470, 560, WHITE, 5)
    c.text((400, 448), "BUDGET", 28, color=NAVY)
    stampmark(c, 400, 510, "APPROVED", GREEN, -10, 24)


# Faculty Senate = Hội đồng Khoa
@s("Part 7/2022/assets/vocabulary-senate.webp")
def _(c):
    full(c, "#e9e3da", "#b98a5a", 560)
    ns = ("jo", "di", "gus", "eva", "hal", "fay", "max", "cy", "bo", "ivy", "leo", "nan")
    k = 0
    for j, (y, n) in enumerate(((300, 5), (410, 5))):
        for i in range(n):
            x = 110 + i * 145 + (0 if j else 0)
            behind(c, ns[k], x, y, 240, "front", "up" if k not in (2, 6) else "front", "smile", look=(400 - x) / 400, jacket=("#59607e", NAVY, BROWN, TEAL, PURPLE)[k % 5])
            k += 1
        c.rrect(20, y, 780, y + (60 if j == 0 else 70), tint(WOOD, .12 * j), r=6, **F)
        [box_(c, 80 + i * 145, y + 14, 140 + i * 145, y + 40, CREAM, 3) for i in range(5)]
    lectern(c, 400, 600, 130, 130, BROWN)
    board(c, 280, 14, 520, 60, NAVY, GOLD)
    c.text((400, 38), "VOTE: 8 - 2", 30, color=WHITE)


# well-rounded = toàn diện
@s("Part 7/2022/assets/vocabulary-wellrounded.webp")
def _(c):
    blob(c)
    c.stroke(ellipse_pts(400, 270, 250, 210, 60), "#c3d1ee", w=10, closed=True)
    who(c, "kim", 400, 520, 400, "cheer", "cheer", "laugh", top=ORANGE)
    ground(c, 400, 528, 110)
    P = [(400 + 250 * math.cos(math.radians(a)), 270 + 210 * math.sin(math.radians(a))) for a in (-150, -90, -30, 30, 150)]
    P = [(170, 150), (150, 340), (650, 340), (630, 150), (240, 480), (560, 480)]
    for i, (x, y) in enumerate(P):
        c.oval(x, y, 58, 58, (RED, BLUE, GREEN, YELLOW, PURPLE, TEAL)[i], **F)
    book(c, 170, 150, 56, 66, WHITE)
    c.oval(150, 340, 36, 36, ORANGE, **F)
    c.stroke([(114, 340), (186, 340)], DARK, w=3)
    c.stroke([(150, 304), (150, 376)], DARK, w=3)
    note(c, 645, 350, 50, WHITE)
    palette(c, 630, 150, 80)
    globe(c, 240, 480, 36)
    heart(c, 560, 482, 32, WHITE)


# tabletop = mặt bàn
@s("Part 7/2022/assets/vocabulary-tabletop.webp")
def _(c):
    full(c, "#eef3fb", "#d9c3a5", 420)
    c.poly([(110, 300), (690, 300), (790, 440), (10, 440)], WOOD, **F)
    c.poly(rect_pts(10, 440, 790, 468), tint(WOOD, .2), **F)
    [c.poly(rect_pts(x, 468, x + 34, 605), tint(WOOD, .28), **F) for x in (50, 716)]
    [c.stroke([(140 + i * 10, 330 + i * 34), (400, 326 + i * 36), (660 - i * 4, 332 + i * 34)], tint(WOOD, .1), w=4, smooth=True) for i in range(3)]
    c.stroke([(110, 300), (690, 300), (790, 440), (10, 440)], ORANGE, w=9, closed=True)
    leader(c, [(400, 110), (400, 280)], RED, w=16, head=46)
    mug(c, 200, 380, 70)
    plant(c, 610, 370, 110)


# stale air = không khí ngột ngạt, hôi, thiếu lưu thông
@s("Part 7/2022/assets/vocabulary-staleair.webp")
def _(c):
    room(c, "#d9d8b4", "#b0a27c", 480, "#c3c19c")
    window(c, 600, 180, 220, 230, "#9aa79a")
    lock(c, 600, 300, 24)
    for x, y, k in ((120, 130, 1.0), (340, 90, .9), (440, 250, .8), (90, 330, .7)):
        cloud(c, x, y, k, "#b7c07a")
    [c.stroke([(x, y), (x + 14, y - 24), (x, y - 48), (x + 14, y - 72)], "#93a052", w=7, smooth=True) for x, y in ((450, 420), (500, 430), (120, 460), (700, 440))]
    f = who(c, "eva", 260, 585, 430, "shrug", (2, -14, "grip"), "pain", look=.2)
    box_(c, 420, 520, 600, 560, "#c9a873", 6, "#a88753", 4)
    pizza_slice(c, 480, 512, 50)
    trash(c, 690, 575, 110)
    [c.oval(x, y, 4, 3, DARK, **F) for x, y in ((470, 470), (520, 480), (680, 440), (720, 450))]


# respite from = sự nghỉ ngơi tạm thời khỏi (điều gì khó chịu, căng thẳng)
@s("Part 7/2022/assets/vocabulary-respite.webp")
def _(c):
    full(c, "#ffd89b", "#e9b566", 440)
    sun(c, 650, 100, 70, ORANGE)
    [c.stroke([(x, 420), (x + 10, 400), (x, 380), (x + 10, 360)], "#f08a3c", w=6, smooth=True) for x in (520, 600, 690, 760)]
    c.poly(rect_pts(420, 500, 805, 605), "#8b8478", **F)
    [c.poly(rect_pts(x, 548, x + 50, 556), WHITE, **F) for x in (450, 560, 670, 780)]
    c.oval(220, 560, 260, 60, "#6fae74", **F)
    c.tube([(90, 560), (100, 380), (120, 260)], 40, 28, BROWN, **F)
    [c.oval(x, y, q, q * .8, GREEN, **F) for x, y, q in ((120, 180, 110), (240, 150, 110), (190, 90, 90), (330, 200, 80), (30, 160, 80))]
    [seg(c, x, 474, x, 572, "#6b4a35", 14) for x in (164, 336)]
    [c.rrect(140, y, 360, y + q, "#c98a4e", r=5, **F) for y, q in ((372, 24), (408, 24), (462, 22))]
    f = who(c, "jo", 250, 575, 390, "down", (15, 4, "grip"), "sleep", look=.3, legs="sit")
    x, y = f["hands"][1]
    glass(c, x + 6, y + 16, 80, .7, "#f7a5b8", True)
    [c.stroke([(340, y), (400, y - 8), (450, y + 4)], "#bfe6f5", w=7, smooth=True) for y in (330, 370)]


# double-glazed window = cửa sổ kính 2 lớp
@s("Part 7/2022/assets/vocabulary-doubleglazed.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 330, 605), "#aebfdd", **F)
    c.poly(rect_pts(470, -5, 805, 605), "#fff0d6", **F)
    r = random.Random(2)
    [c.oval(r.randint(10, 280), r.randint(10, 590), 5, 5, WHITE, **F) for _ in range(34)]
    c.poly(rect_pts(330, -5, 470, 70), "#8d6a4a", **F)
    c.poly(rect_pts(330, 530, 470, 605), "#8d6a4a", **F)
    c.poly(rect_pts(330, 70, 470, 530), "#e9f5fd", **F)
    for x in (346, 432):
        c.rrect(x, 60, x + 24, 540, "#7fc0ee", r=3, **F)
        c.stroke([(x + 7, 110), (x + 7, 300)], WHITE, w=5)
    for y, col in ((170, RED), (330, BLUE), (460, RED)):
        c.stroke([(90, y - 50), (310, y), (110, y + 50)], col, w=10)
        c.poly([(100, y + 32), (92, y + 62), (128, y + 62)], col, **F)
    horn(c, 60, 110, 44, 20, ORANGE)
    c.text((60, 330), "-5°", 48, color=BLUE)
    c.rrect(540, 330, 740, 562, TEAL, r=36, **F)
    f = who(c, "nan", 640, 590, 400, (13, 6, "grip"), "chest", "sleep", look=-.2, legs="sit")
    x, y = f["hands"][0]
    mug(c, x - 6, y + 16, 50, RED)
    c.text((640, 90), "22°", 60, color=ORANGE)


# loved ones = những người thân yêu
@s("Part 7/2022/assets/vocabulary-lovedones.webp")
def _(c):
    full(c, "#fdeef3", "#e3bd92", 520)
    lampf(c, 740, 540, 340)
    for n, x, h, l, r, d in (("pop", 170, 390, "down", (17, 5, "open"), .8), ("nan", 290, 370, "down", (15, 5, "open"), .5), ("an", 410, 400, (13, 5, "open"), (15, 5, "open"), 0), ("eva", 530, 380, (13, 5, "open"), "down", -.5)):
        who(c, n, x, 575, h, l, r, "happy", look=d)
    who(c, "girl", 350, 585, 220, "cheer", "wave", "laugh")
    who(c, "boy", 480, 585, 210, "wave", "cheer", "laugh")
    dog(c, 630, 580, 110, d=-1)
    [heart(c, x, y, k) for x, y, k in ((350, 90, 40), (230, 130, 20), (470, 120, 24), (560, 150, 16), (130, 170, 15))]


# dull = thiếu sắc, không rõ nét rõ ràng
@s("Part 7/2022/assets/vocabulary-dull.webp")
def _(c):
    split(c, "#fff3d6", "#d5d6da")
    for x0, g in ((0, 0), (404, 1)):
        q = lambda col: mix(col, "#b4b5ba", .78 * g)
        X = x0 + 198
        c.rrect(X - 150, 90, X + 150, 330, q(GOLD), r=6, **F)
        c.poly(rect_pts(X - 132, 108, X + 132, 312), q(SKY), **F)
        c.poly([(X - 132, 312), (X - 60, 190), (X + 20, 280), (X + 70, 220), (X + 132, 312)], q(GREEN), **F)
        c.oval(X + 80, 156, 28, 28, q(YELLOW), **F)
        [(seg(c, X + a, 312, X + a, 280, q(GREEN), 5), c.oval(X + a, 272, 13, 13, q(col), **F)) for a, col in ((-90, RED), (-50, PINK), (-20, PURPLE))]
        n = "kim"
        who(c, n, X, 590, 230, "cheer" if not g else "down", "cheer" if not g else "chin", "laugh" if not g else "tired", top=q(RED), bottom=q(NAVY))
    sparkles(c, [(60, 80), (340, 70), (350, 360)], ORANGE, 22)
    zzz(c, 700, 420, 30, "#8f9199")


# on-the-move = thường xuyên di chuyển
@s("Part 7/2022/assets/vocabulary-onthemove.webp")
def _(c):
    full(c, "#dff0fb", "#c3cade", 480)
    train(c, 60, 420, 520, BLUE)
    c.poly(rect_pts(-5, 420, 805, 440), "#8b93ad", **F)
    plane(c, 650, 110, 190, -14)
    speed(c, 180, 200, 4, 80, 30)
    f = who(c, "ivy", 400, 585, 440, (18, 14, "grip"), "phone", "smile", look=.8, legs="run", jacket=RED, lean=4)
    x, y = f["hands"][1]
    phone(c, x + 4, y - 12, 62, 6)
    x, y = f["hands"][0]
    luggage(c, x - 26, 585, 130, ORANGE)
    speed(c, 150, 480, 3, 60, 30)
    pin(c, 740, 470, 90)


# on my own = một mình, không có ai đi cùng
@s("Part 7/2022/assets/vocabulary-onmyown.webp")
def _(c):
    full(c, "#ffe3c4", "#8fb98a", 420)
    sun(c, 560, 200, 66, ORANGE, False)
    mountain(c, 230, 430, 440, 260, "#9aa8cf")
    mountain(c, 640, 430, 420, 200, "#b3bedd")
    c.shape([(-20, 605), (0, 480), (200, 440), (420, 470), (560, 560), (600, 605)], "#5f9a68", **F)
    f = who(c, "fay", 300, 480, 280, (12, 14, "grip"), "hip", "happy", look=.8)
    backpack(c, 262, 380, 100, RED)
    x, y = f["hands"][0]
    seg(c, x, y - 20, x - 14, 490, BROWN, 7)
    [c.oval(60 + i * 44, 560 - i * 12 + (i % 2) * 14, 10, 6, "#4b7d54", **F) for i in range(5)]
    [bird(c, x, y, 20, "#7d84a0") for x, y in ((420, 90), (470, 120))]


# discover = khám phá, phát hiện
@s("Part 7/2022/assets/vocabulary-discover.webp")
def _(c):
    full(c, "#3a2f4a")
    c.shape([(120, 605), (140, 260), (280, 90), (540, 70), (700, 240), (720, 605)], "#5c4a6b", **F)
    c.shape([(-20, 605), (-20, 560), (820, 550), (820, 605)], "#2b2238", **F)
    c.glow(530, 470, 210, "#ffe08a", .9)
    f = who(c, "eva", 240, 570, 390, "cheek", (20, 0, "grip"), "surprised", look=.9, hat_="hard")
    x, y = f["hands"][1]
    seg(c, x, y + 30, x + 6, y - 30, BROWN, 11)
    fire(c, x + 7, y - 26, 60)
    c.rrect(440, 460, 640, 560, BROWN, r=8, **F)
    c.poly([(440, 456), (460, 380), (660, 380), (640, 456)], tint(BROWN, .15), **F)
    c.rrect(528, 456, 552, 490, GOLD, r=4, **F)
    [coin(c, 460 + i * 28, 452 - (i % 3) * 8, 16) for i in range(7)]
    [c.poly([(x, 440), (x + 13, 422), (x + 26, 440), (x + 13, 458)], col, **F) for x, col in ((490, RED), (570, TEAL))]
    marks(c, 545, 420, -90, 60, 100, 7, 24, YELLOW, 7)


# avid = say mê, nhiệt tình, hăm hở
@s("Part 7/2022/assets/vocabulary-avid.webp")
def _(c):
    full(c, "#fdf0dc", "#e3bd92", 500)
    shelf(c, 30, 40, 240, 480, 4)
    shelf(c, 560, 40, 770, 480, 4)
    books(c, 250, 580, 11, 130)
    books(c, 560, 580, 13, 130)
    books(c, 690, 580, 6, 120)
    books(c, 405, 582, 5, 176, (PURPLE, YELLOW, TEAL, RED, BLUE), 22, 5)
    f = who(c, "bo", 405, 590, 420, "read", "read", "love", look=0, legs="sit")
    openbook(c, 405, 400, 150)
    [heart(c, x, y, k) for x, y, k in ((330, 130, 22), (480, 120, 26), (405, 80, 18))]


# tried to get to know the participants = đã cố gắng làm quen với những người tham gia
@s("Part 7/2022/assets/vocabulary-getknow.webp")
def _(c):
    full(c, "#eef0fb", "#c9cfe6", 490)
    f = who(c, "an", 330, 580, 420, "wave", (17, 5, "open"), "happy", look=.8, lanyard=RED)
    g = who(c, "cy", 500, 580, 400, (17, 5, "open"), "down", "happy", look=-.8, lanyard=BLUE)
    who(c, "gus", 100, 580, 380, "hip", "down", "smile", look=.8, lanyard=GREEN)
    who(c, "di", 680, 580, 390, "wave", "down", "smile", look=-.8, lanyard=ORANGE)
    say(c, 270, 90, 210, 90, (310, 160), "Hi! I'm An.", size=34)
    say(c, 540, 90, 210, 90, (510, 160), "I'm Cy!", size=36)
    who(c, "jo", 205, 580, 400, "chest", "down", "smile", look=.8, lanyard=PURPLE)


# contentious = gây tranh cãi, đang bị tranh luận gay gắt
@s("Part 7/2022/assets/vocabulary-contentious.webp")
def _(c):
    full(c, "#fdeae6", "#b9bfce", 480)
    seg(c, 400, 560, 400, 200, STEEL, 14)
    c.rrect(330, 90, 470, 260, BLUE, r=16, **F)
    c.text((400, 145), "P", 90, color=WHITE)
    c.text((400, 224), "$5", 50, color=YELLOW)
    for n, x, l, r, d in (("max", 96, "cheer", "down", 1), ("di", 190, "down", (6, -27, "fist"), 1), ("hal", 300, "hip", "point", 1), ("nan", 500, "point", "hip", -1), ("bo", 610, (6, -27, "fist"), "down", -1), ("ivy", 704, "down", "cheer", -1)):
        who(c, n, x, 580, 370, l, r, "shout" if n in ("hal", "nan", "max") else "angry", look=.9 * d)
    okc(c, 190, 90, 40)
    noc(c, 610, 90, 40)
    bolt(c, 280, 150, 60, RED)
    bolt(c, 520, 150, 60, RED)


# somewhat = đến một mức độ nào đó, hơi, hoặc một chút
@s("Part 7/2022/assets/vocabulary-somewhat.webp")
def _(c):
    blob(c, "#fdeae6")
    f = behind(c, "di", 260, 420, 440, "chin", (14, 4, "grip"), "neutral", look=.5)
    drops(c, f, -1)
    desk(c, 60, 420, 740)
    bowl(c, 400, 420, 170, BLUE, ORANGE)
    steam(c, 400, 330)
    x, y = f["hands"][1]
    [seg(c, x, y, x + 60 + k * 10, y + 60, BROWN, 6) for k in (0, 1)]
    for i in range(5):
        x = 440 + i * 70
        col = RED if i < 2 else "#d9dbe3"
        c.shape([(x - 14, 110), (x + 14, 104), (x + 22, 160), (x + 2, 210), (x - 12, 222), (x - 2, 180)], col, **F)
        c.stroke([(x, 106), (x + 4, 86), (x + 16, 80)], GREEN if i < 2 else "#c3c7d3", w=7, smooth=True)


# go a long way to = giúp ích rất nhiều, có tác dụng lớn
@s("Part 7/2022/assets/vocabulary-longway.webp")
def _(c):
    full(c, "#e4f5ea")
    f = who(c, "girl", 130, 575, 290, "down", (19, 4, "grip"), "happy", look=.9)
    x, y = f["hands"][1]
    bottle(c, x + 6, y + 50, 70, "#9fd0ee")
    c.rrect(200, 430, 290, 570, GREEN, r=8, **F)
    c.rrect(192, 416, 298, 438, tint(GREEN, .15), r=6, **F)
    c.stroke(ellipse_pts(245, 505, 24, 24, 20, -60, 230), WHITE, w=7)
    c.poly([(252, 474), (276, 484), (254, 500)], WHITE, **F)
    c.stroke([(300, 520), (420, 560), (520, 480), (440, 400), (360, 320), (430, 240), (520, 230)], GREEN, w=22, smooth=True)
    c.poly([(510, 196), (570, 230), (510, 264)], GREEN, **F)
    [leaf(c, x, y, 34, a) for x, y, a in ((430, 540, -60), (510, 440, 30), (380, 350, -70), (440, 210, -60))]
    globe(c, 680, 220, 110)
    cute(c, 680, 210, 40, "happy")
    [heart(c, x, y, k) for x, y, k in ((570, 110, 22), (780, 90, 16))]


# incidentally = nhân tiện, tiện thể
@s("Part 7/2022/assets/vocabulary-incidentally.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 330)
    who(c, "eva", 230, 566, 400, "hip", "finger", "happy", look=.8)
    who(c, "jo", 670, 566, 400, "chin", "down", "smile", look=-.8)
    say(c, 220, 86, 250, 130, (240, 160))
    chart(c, 130, 40, 310, 130, (.3, .5, .4, .9), "#aab4cc", 7, False)
    c.stroke([(350, 90), (420, 90), (440, 130)], ORANGE, w=7, smooth=True)
    say(c, 470, 180, 210, 90, (320, 240), "Room 5!", ORANGE, 40, WHITE, ORANGE)


# intermission = giờ giải lao
@s("Part 7/2022/assets/vocabulary-intermission.webp")
def _(c):
    stage(c, floor=360, audience=0)
    [c.shape([(x, -5), (x + 82, -5), (x + 70, 360), (x + 12, 360)], tint(RED, .06 * (i % 2)), **F) for i, x in enumerate(range(0, 800, 80))]
    c.poly(rect_pts(-5, 356, 805, 605), "#e3bd92", **F)
    c.rrect(300, 90, 500, 180, WHITE, r=12, **F)
    c.text((400, 136), "15 MIN", 50, color=RED)
    f = who(c, "an", 150, 590, 330, "down", (13, 4, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    popcorn(c, x + 4, y + 30, 66)
    f = who(c, "di", 290, 590, 320, "wave", (12, 5, "grip"), "laugh", look=-.6)
    x, y = f["hands"][1]
    glass(c, x + 4, y + 20, 56, .7, RED, True)
    behind(c, "bo", 620, 450, 260, "wave", "front", "happy", look=-.7, role="waiter")
    desk(c, 500, 450, 760, RED, 590)
    [glass(c, 530 + i * 40, 450, 44) for i in range(2)]
    popcorn(c, 720, 450, 60)
    who(c, "nan", 440, 590, 300, "point", (10, 8, "grip"), "smile", look=.8)


# artist-in-residence = nghệ sĩ lưu trú
@s("Part 7/2022/assets/vocabulary-artistresidence.webp")
def _(c):
    outdoor(c, 480, sun_=None, clouds=((80, 70, .8), (740, 60, .7)))
    c.poly(rect_pts(90, 170, 710, 560), "#f1e6d2", **F)
    c.poly([(60, 176), (400, 40), (740, 176)], "#d8c9ab", **F)
    c.text((400, 128), "MUSEUM", 50, color=NAVY)
    [c.rrect(x, 176, x + 40, 560, "#e2d3b5", r=2, **F) for x in (96, 664)]
    c.poly(rect_pts(150, 210, 650, 550), "#fffaf0", **F)
    c.poly(rect_pts(150, 500, 650, 550), "#d9b48c", **F)
    bed(c, 250, 520, 170)
    r = easel(c, 560, 540, 130, 130)
    c.oval(r[0] + 40, r[1] + 44, 18, 18, YELLOW, **F)
    c.poly([(r[0] + 8, r[3] - 8), (r[0] + 60, r[1] + 60), (r[2] - 8, r[3] - 8)], TEAL, **F)
    f = who(c, "fay", 440, 540, 270, "hip", (14, -4, "grip"), "happy", look=.8, role="artist")
    x, y = f["hands"][1]
    brush(c, x + 49, y - 31, 50, 150, RED, False)
    frame(c, 220, 290, 80, 60)
    frame(c, 320, 280, 60, 80, RED)


# medley = liên khúc
@s("Part 7/2022/assets/vocabulary-medley.webp")
def _(c):
    full(c, "#38306b", "#5a4a86", 500)
    cols = ((RED, "SONG 1"), ("#e8a93a", "SONG 2"), ("#4a9fd8", "SONG 3"))
    for i, (col, t) in enumerate(cols):
        x = 150 + i * 250
        c.rrect(x - 82, 24, x + 82, 146, WHITE, r=10, **F)
        c.rrect(x - 82, 24, x + 82, 64, col, r=8, **F)
        c.text((x, 46), t, 28, color=WHITE)
        note(c, x - 24, 128, 40, col)
        note(c, x + 28, 124, 40, col)
        leader(c, [(x, 154), (x, 206)], col, w=11, head=28)
        c.poly(rect_pts(30 + i * 247, 218, 30 + (i + 1) * 247, 318), col, **F)
        [note(c, 62 + i * 247 + k * 58, 302 - (k * 19 + i * 11) % 34, 38, WHITE) for k in range(4)]
    [seg(c, 30, 236 + k * 16, 771, 236 + k * 16, "#ffffff", 2) for k in range(5)]
    c.stroke(rr(26, 214, 775, 322, 10), WHITE, w=8, closed=True)
    f = who(c, "kim", 400, 592, 250, "cheer", (5, -1, "grip"), "laugh", top=RED, skirt=RED)
    x, y = f["hands"][1]
    mic(c, x - 2, y - 16, 42, -16)
    strum(c, "leo", 190, 592, 240, "happy", look=.6)
    g = who(c, "jo", 620, 592, 240, (6, 22, "grip", 90), (6, 22, "grip", 90), "happy", look=-.5)
    c.rrect(540, 474, 700, 510, DARK, r=6, **F)
    [c.poly(rect_pts(549 + i * 18, 478, 564 + i * 18, 506), WHITE, **F) for i in range(8)]
    [seg(c, x, 510, x, 592, DARK, 8) for x in (560, 680)]
    regrip(c, g)


# once-bustling = từng nhộn nhịp
@s("Part 7/2022/assets/vocabulary-oncebustling.webp")
def _(c):
    split(c, "#ffe9bf", "#d9dbe3")
    c.poly(rect_pts(-5, 470, 396, 605), "#e0bb85", **F)
    c.poly(rect_pts(404, 470, 805, 605), "#b4b7c2", **F)
    for x0, g in ((0, 0), (404, 1)):
        q = lambda col: mix(col, "#a7a9b3", .8 * g)
        [(c.poly(rect_pts(x0 + a, 380, x0 + a + 110, 480), q(col), **F), awning(c, x0 + a - 8, x0 + a + 118, 260, 34, q(RED)), seg(c, x0 + a + 4, 290, x0 + a + 4, 380, q(BROWN), 6), seg(c, x0 + a + 106, 290, x0 + a + 106, 380, q(BROWN), 6)) for a, col in ((30, YELLOW), (150, TEAL), (270, ORANGE))]
    [apple(c, 50 + i * 24, 372, 12, (RED, GREEN)[i % 2]) for i in range(4)]
    [bread(c, 180 + i * 40, 380, 36) for i in range(2)]
    [fish(c, 310 + i * 40, 368, 36, BLUE) for i in range(2)]
    for n, x, h in (("nan", 50, 220), ("max", 120, 250), ("cy", 190, 230), ("bo", 260, 250), ("di", 330, 230), ("boy", 360, 160)):
        f = who(c, n, x, 595, h, "down", "wave" if x % 20 else "down", "happy", look=.5)
    tangle(c, 690, 560, 26, "#8d8468", 3)
    [c.stroke([(520 + i * 30, 540 + i * 14), (600 + i * 30, 534 + i * 14)], WHITE, w=4) for i in range(3)]
    who(c, "pop", 480, 595, 230, "down", "down", "sad", look=.8, top="#8f929e", bottom="#74778a")
    c.text((198, 60), "1980", 50, color=ORANGE)
    c.text((602, 60), "NOW", 50, color="#8f929e")


# shipbuilder = thợ đóng tàu
@s("Part 7/2022/assets/vocabulary-shipbuilder.webp")
def _(c):
    full(c, "#dff0fb", "#c9b48a", 500)
    crane(c, 90, 520, 440, 200, d=1)
    c.shape([(230, 250), (790, 250), (830, 250), (830, 480), (330, 480), (270, 400)], "#c0564a", **F)
    c.poly([(214, 220), (820, 220), (820, 262), (234, 262)], NAVY, **F)
    [c.oval(x, 320, 20, 20, "#8b93ad", **F) for x in (420, 520, 620, 720)]
    [seg(c, x, 262, x + 14, 480, "#a8463c", 4) for x in (350, 470, 590, 710)]
    [c.poly(rect_pts(x, 480, x + 40, 540), WOOD, **F) for x in (360, 500, 640, 760)]
    f = who(c, "max", 230, 585, 330, "hip", (15, 0, "grip"), "happy", look=.9, role="worker")
    x, y = f["hands"][1]
    hammer(c, x, y, 70, -50)
    marks(c, 310, 370, 0, 14, 34, 5, 34, YELLOW, 6)
    f = who(c, "jo", 560, 590, 280, (13, -3, "grip"), "down", "smile", look=-.5, role="worker")
    x, y = f["hands"][0]
    [c.oval(x - 10 + a, y - 10 + b, 4, 4, YELLOW, **F) for a, b in ((0, 0), (-14, -10), (8, -16), (-6, 14))]
    ladder(c, 700, 590, 330, 56)


# treasured = quý giá
@s("Part 7/2022/assets/vocabulary-treasured.webp")
def _(c):
    blob(c, "#fff0dd")
    f = who(c, "nan", 260, 720, 560, "chest", (14, -2, "grip"), "love", look=.8)
    x, y = f["hands"][1]
    c.oval(x + 24, y - 46, 50, 50, GOLD, **F)
    c.oval(x + 24, y - 46, 38, 38, "#fffdf3", **F)
    seg(c, x + 24, y - 46, x + 24, y - 72, DARK, 5)
    seg(c, x + 24, y - 46, x + 42, y - 38, DARK, 5)
    c.rrect(x + 16, y - 108, x + 32, y - 92, GOLD, r=4, **F)
    thought(c, 610, 170, 300, 230, (400, 190), "#fde3ec")
    (who(c, "an", 560, 268, 170, "down", (15, 4, "open"), "happy", look=.8, role="suit"), who(c, "eva", 650, 268, 164, (15, 4, "open"), "down", "happy", look=-.8, top=WHITE, skirt=WHITE))
    heart(c, 606, 100, 18)
    [heart(c, a, b, k) for a, b, k in ((110, 140, 24), (150, 80, 15))]
    c.rrect(470, 470, 730, 560, "#7a2f3a", r=12, **F)
    c.poly([(470, 470), (490, 400), (710, 400), (730, 470)], "#93404c", **F)
    c.oval(600, 474, 80, 16, "#5e222b", **F)
    sparkles(c, [(520, 440), (690, 430)], YELLOW, 16)


# endure = chịu đựng
@s("Part 7/2022/assets/vocabulary-endure.webp")
def _(c):
    full(c, "#4a5a85")
    [cloud(c, x, y, k, "#36446b") for x, y, k in ((120, 80, 1.6), (640, 90, 1.8), (380, 40, 1.2))]
    bolt(c, 620, 170, 130)
    rain(c, 10, 790, 140, 440, 46, "#8fa8d9")
    c.shape([(230, 520), (300, 460), (500, 460), (580, 520), (600, 605), (200, 605)], "#5c5a66", **F)
    c.poly([(344, 470), (456, 470), (434, 170), (366, 170)], WHITE, **F)
    [c.poly([(344 + k * 3.7 * 1.0 + 0, 470 - k * 50), (456 - k * 3.7, 470 - k * 50), (456 - (k + 1) * 3.7, 420 - k * 50), (344 + (k + 1) * 3.7, 420 - k * 50)], RED, **F) for k in (0, 2, 4)]
    c.poly([(400, 140), (-10, 60), (-10, 220)], "#8c93a8", **F)
    c.rrect(362, 110, 438, 172, YELLOW, r=6, **F)
    c.poly([(352, 112), (448, 112), (400, 70)], RED, **F)
    c.rrect(384, 420, 416, 470, NAVY, r=4, **F)
    c.shape([(-20, 605), (-20, 430), (110, 350), (230, 390), (260, 470), (200, 450), (170, 500), (300, 570), (340, 605)], "#2f6f9f", **F)
    c.stroke([(-10, 434), (110, 356), (226, 392), (256, 462)], WHITE, w=14, smooth=True)
    c.shape([(820, 605), (820, 470), (680, 430), (560, 500), (600, 540), (520, 605)], "#2f6f9f", **F)
    c.stroke([(810, 474), (680, 436), (566, 502)], WHITE, w=12, smooth=True)


# away on business = đi công tác
@s("Part 7/2022/assets/vocabulary-awaybusiness.webp")
def _(c):
    split(c, "#eef0f8", SKY)
    c.poly(rect_pts(-5, 500, 396, 605), "#c9cfdf", **F)
    c.rrect(146, 236, 254, 400, "#5fb0b4", r=20, **F)
    c.rrect(162, 254, 238, 400, "#7cc5c8", r=12, **F)
    desk(c, 40, 400, 370)
    laptop(c, 200, 400, 120, "#8b93ad", back=True)
    c.rrect(80, 110, 320, 210, "#fff3a8", r=6, angle=2, **F)
    c.text((200, 142), "BACK ON", 32, color=NAVY, angle=-2)
    c.text((200, 180), "FRIDAY", 36, color=RED, angle=-2)
    plant(c, 90, 400, 90)
    c.poly(rect_pts(404, 500, 805, 605), "#c3cade", **F)
    city(c, 500, "#a9bcdf", 6, 404, 800, 120, 300)
    plane(c, 640, 100, 180, -14)
    f = who(c, "hal", 610, 585, 380, (11, 24, "grip"), "wave", "happy", look=.6, role="suit", legs="walk")
    x, y = f["hands"][0]
    luggage(c, x - 14, 588, 128, RED, y + 2)
    regrip(c, f, 0)


# shame = sự xấu hổ
@s("Part 7/2022/assets/vocabulary-shame.webp")
def _(c):
    room(c, "#eef0f8")
    f = who(c, "boy", 280, 575, 330, "cheek", "cheek", "sad", look=0, top=BLUE)
    hx, hy = f["head"]
    k = f["hu"]
    [c.oval(hx + s_ * 4.6 * k, hy + 3.4 * k, 2.4 * k, 1.5 * k, "#f58a86", **F) for s_ in (-1, 1)]
    cloud(c, 280, 90, .9, "#8593b3")
    r = random.Random(3)
    [c.poly([(x, 580), (x + r.randint(14, 24), 580 - r.randint(20, 44)), (x + r.randint(34, 50), 580)], (TEAL, "#7fd0d3")[i % 2], **F) for i, x in enumerate((400, 440, 480, 510, 380))]
    c.stroke([(420, 580), (470, 560), (530, 570)], GREEN, w=5, smooth=True)
    c.oval(540, 568, 14, 14, RED, **F)
    who(c, "ivy", 670, 585, 430, "hip", "hip", "neutral", look=-.9)


# aspiring = đầy hoài bão
@s("Part 7/2022/assets/vocabulary-aspiring.webp")
def _(c):
    room(c, "#f6efe6")
    f = behind(c, "bo", 220, 430, 400, (8, 15, "type"), (12, 14, "type"), "happy", look=.8)
    desk(c, 40, 430, 420)
    laptop(c, 270, 430, 130, back=True)
    pile(c, 110, 430, 7, 80)
    mug(c, 380, 430, 44, RED)
    trash(c, 480, 580, 90)
    thought(c, 560, 200, 420, 320, (310, 200))
    c.poly(rect_pts(400, 260, 720, 276), WOOD, **F)
    [books(c, x, 260, 4, 74, h=16) for x in (430, 690)]
    behind(c, "bo", 560, 262, 170, "wave", "up", "laugh", jacket=NAVY)
    c.rrect(480, 262, 640, 320, WOOD, r=4, **F)
    c.text((560, 292), "BESTSELLER", 22, color=WHITE)
    stars(c, 560, 72, 5, 13, 28)


# blockbuster film = phim bom tấn
@s("Part 7/2022/assets/vocabulary-blockbuster.webp")
def _(c):
    full(c, "#1f2a55")
    c.rrect(200, 30, 600, 400, "#141a40", r=8, **F)
    c.poly(rect_pts(214, 44, 586, 386), "#3a1f3f", **F)
    [c.poly([(400, 260), (400 + 330 * math.cos(math.radians(a)), 260 + 330 * math.sin(math.radians(a))), (400 + 330 * math.cos(math.radians(a + 11)), 260 + 330 * math.sin(math.radians(a + 11)))], "#5a2f4a", **F) for a in range(0, 360, 30)]
    c.poly(rect_pts(-5, 400, 805, 605), "#1f2a55", **F)
    c.poly(rect_pts(-5, -5, 805, 30), "#1f2a55", **F)
    c.poly(rect_pts(-5, -5, 200, 605), "#1f2a55", **F)
    c.poly(rect_pts(600, -5, 805, 605), "#1f2a55", **F)
    burst(c, 400, 230, 130, None, ORANGE, 12)
    burst(c, 400, 230, 86, None, YELLOW, 10)
    who(c, "kim", 400, 372, 260, "hip", "cheer", "cool", top=RED, bottom=NAVY)
    c.shape([(380, 200), (330, 330), (300, 350), (345, 210)], RED, **F)
    c.rrect(200, 372, 600, 420, RED, r=4, **F)
    c.text((400, 397), "SOLD OUT", 38, color=WHITE)
    [seg(c, 194 + i * 41, 24, 194 + i * 41, 24.1, YELLOW, 14) for i in range(11)]
    crowd(c, 606, 9, 120, 5, 40, 760, up=(1, 6))
    popcorn(c, 120, 340, 130)
    reel(c, 700, 260, 70)


# staged reading = buổi đọc kịch có dàn dựng
@s("Part 7/2022/assets/vocabulary-stagedreading.webp")
def _(c):
    stage(c, spot=400, audience=0)
    for n, x, r, fc, l in (("ivy", 220, "upopen", "shout", 0), ("jo", 400, "chest", "smile", 0), ("nan", 580, "finger", "surprised", 0)):
        f = who(c, n, x, 520, 350, (6, 8, "grip"), r, fc, look=.2)
        seg(c, x, 540, x, 350, DARK, 6)
        c.poly([(x - 46, 366), (x + 46, 366), (x + 40, 316), (x - 40, 316)], "#59607e", **F)
        c.poly([(x - 34, 356), (x + 34, 356), (x + 30, 310), (x - 30, 310)], WHITE, **F)
        [seg(c, x - 22, 320 + i * 11, x + 20, 320 + i * 11, GREY, 4) for i in range(3)]
        seg(c, x - 26, 544, x + 26, 544, DARK, 7)
    crowd(c, 606, 9, 100, 5)


# financial aid = hỗ trợ tài chính
@s("Part 7/2022/assets/vocabulary-financialaid.webp")
def _(c):
    blob(c)
    ground(c, 420, 574, 350)
    hall(c, 610, 566, 330, sign="COLLEGE")
    f = who(c, "fay", 300, 566, 420, "cheer", "hip", "laugh", look=-.6, role="grad")
    x, y = f["hands"][0]
    hand(c, 150, 150, 14, 24, "grip", SKIN[0], -1)
    c.tube([(-30, 30), (120, 136)], 60, 46, NAVY, **F)
    sack(c, 176, 330, 160)
    cert(c, 610, 160, 150, 4)
    y = books(c, 140, 566, 4, 130)


# diligently = siêng năng, nỗ lực
@s("Part 7/2022/assets/vocabulary-diligently.webp")
def _(c):
    room(c, "#eef0fb")
    f = behind(c, "an", 330, 420, 430, "front", (7, 16, "grip"), "neutral", look=.2)
    drops(c, f, -1)
    desk(c, 60, 420, 740)
    sheet(c, 360, 404, 120, 30, lines=0)
    pile(c, 150, 420, 12, 100)
    okc(c, 150, 250, 30)
    pile(c, 560, 420, 3, 100)
    mug(c, 660, 420, 50, RED)
    desklamp(c, 470, 420, 170, YELLOW, -1)
    x, y = f["hands"][1]
    pen(c, x + 2, y + 10, 60, -112, RED)
    clock_(c, 640, 110, 56, 7, 0)
    bee(c, 480, 110, 46)


# conversely = ngược lại
@s("Part 7/2022/assets/vocabulary-conversely.webp")
def _(c):
    split(c, "#e4f1fb", "#fff0dd")
    ground(c, 200, 574, 130)
    ground(c, 600, 574, 130)
    who(c, "di", 200, 566, 340, "chest", "thumb", "happy", look=-.4)
    who(c, "max", 600, 566, 350, "thumb", "chest", "happy", look=.4)
    c.oval(200, 130, 76, 76, WHITE, **F)
    env(c, 200, 130, 96)
    c.oval(600, 130, 76, 76, WHITE, **F)
    phone(c, 600, 130, 100, 10)
    leader(c, [(384, 440), (290, 440)], BLUE, w=17, head=46)
    leader(c, [(420, 440), (514, 440)], ORANGE, w=17, head=46)
    [heart(c, x, y, 18) for x, y in ((290, 90), (690, 90))]


# condense into = cô đọng thành
@s("Part 7/2022/assets/vocabulary-condense.webp")
def _(c):
    blob(c)
    pile(c, 110, 300, 24, 160, seed=4)
    leader(c, [(206, 200), (256, 200)], NAVY, w=13, head=36)
    c.poly([(262, 110), (482, 110), (402, 300), (402, 400), (342, 400), (342, 300)], "#8fa3c9", **F)
    c.oval(372, 110, 110, 24, "#c3d1ea", **F)
    [sheet(c, x, y, 50, 64, a, 3) for x, y, a in ((326, 80, -20), (390, 66, 12), (440, 90, 34))]
    leader(c, [(372, 416), (372, 470), (470, 470), (520, 420)], NAVY, w=13, head=36)
    f = who(c, "ivy", 700, 580, 420, (22, 4, "grip"), "hip", "happy", look=-.8)
    x, y = f["hands"][0]
    sheet(c, x - 26, y - 26, 104, 134, -6, 4)
    star(c, x - 26, y - 50, 18)
    c.text((110, 340), "120 p.", 40, color=RED)
    c.text((x - 24, y + 66), "1 p.", 40, color=GREEN)


# pilot program = chương trình thí điểm, dự án chạy thử
@s("Part 7/2022/assets/vocabulary-pilotprogram.webp")
def _(c):
    full(c, "#e6ecf6")
    [c.rrect(20 + i * 134, 20 + j * 146, 134 + i * 134, 146 + j * 146, "#d3dbea", r=10, **F) for i in range(6) for j in range(4)]
    [tower(c, 50 + i * 134 + (j % 2) * 40, 136 + j * 146, 40, 60 + (i * 17 + j * 23) % 50, "#c0cbe0", 2, 3, door_=False) for i in range(6) for j in range(4)]
    c.oval(400, 310, 210, 190, "#cdeed6", **F)
    c.stroke(ellipse_pts(400, 310, 210, 190, 60), GREEN, w=10, closed=True)
    bus(c, 400, 400, 290, GREEN, n=4)
    bolt(c, 400, 200, 80)
    c.rrect(330, 418, 470, 470, YELLOW, r=8, **F)
    c.text((400, 445), "TEST", 38, color=NAVY)
    clipb(c, 680, 440, 130, 170, 6, 3, "vv ")


# housewarming = tiệc tân gia, lễ mừng nhà mới
@s("Part 7/2022/assets/vocabulary-housewarming.webp")
def _(c):
    room(c, "#fff1dc")
    c.rrect(230, 24, 570, 90, TEAL, r=10, **F)
    c.text((400, 58), "NEW HOME!", 46, color=WHITE)
    [balloon(c, x, y, 30, col) for x, y, col in ((170, 90, RED), (640, 90, YELLOW))]
    for n, x, l, r in (("jo", 90, "hip", (11, 8, "grip")), ("di", 210, "down", (13, 8, "grip"))):
        f = who(c, n, x, 580, 370, l, r, "happy", look=.8)
        X, Y = f["hands"][1]
        (gift(c, X + 14, Y + 8, 60, PURPLE) if n == "jo" else plant(c, X + 14, Y + 20, 100))
    who(c, "max", 440, 580, 390, (18, 4, "open"), "cheer", "laugh", look=-.8)
    who(c, "eva", 560, 580, 370, "wave", "hip", "laugh", look=-.8)
    [box(c, 700, 580 - i * 80, 120, 80) for i in range(2)]
    cake(c, 700, 420, 80, 1)


# pilot tested = đã được thử nghiệm thí điểm
@s("Part 7/2022/assets/vocabulary-pilottested.webp")
def _(c):
    full(c, "#eef2fa")
    r = random.Random(4)
    for j in range(5):
        for i in range(11):
            x = 40 + i * 72 + (j % 2) * 30
            y = 90 + j * 104
            c.oval(x, y, 17, 18, "#c0c9db", **F)
            c.poly(ellipse_pts(x, y + 42, 25, 25, 14, 180, 360), "#d0d7e6", **F)
    c.oval(400, 300, 250, 170, "#d6f1df", **F)
    c.stroke(ellipse_pts(400, 300, 250, 170, 60), GREEN, w=9, closed=True)
    [bust(c, n, x, 280, 50, m, WHITE) for n, x, m in (("cy", 240, "happy"), ("max", 350, "smile"), ("fay", 460, "happy"), ("leo", 570, "smile"))]
    [okc(c, x + 36, 320, 18) for x in (240, 350, 460, 570)]
    c.rrect(300, 370, 500, 426, NAVY, r=10, **F)
    c.text((400, 399), "TRIAL 1", 38, color=WHITE)


# close a deal = chốt được thương vụ, ký kết xong thỏa thuận
@s("Part 7/2022/assets/vocabulary-closedeal.webp")
def _(c):
    blob(c)
    confetti(c, 80, 720, 20, 180, 40)
    f = behind(c, "ivy", 210, 420, 430, "hip", (29, 2, "open"), "happy", look=.9, role="lady")
    behind(c, "gus", 590, 420, 430, (29, 2, "open"), "hip", "happy", look=-.9, role="suit")
    c.oval(400, f["hands"][1][1], 28, 22, SKIN[1], **F)
    desk(c, 60, 420, 740)
    c.poly([(300, 428), (500, 428), (520, 566), (280, 566)], WHITE, **F)
    c.text((400, 454), "CONTRACT", 28, color=NAVY)
    [seg(c, 316, 484 + i * 18, 480 - i * 30, 484 + i * 18, GREY, 6) for i in range(2)]
    c.stroke([(310, 540), (330, 526), (346, 542), (366, 524), (386, 538)], BLUE, w=5, smooth=True)
    c.stroke([(420, 540), (440, 526), (456, 542), (486, 526)], RED, w=5, smooth=True)


# Commission scheme = chế độ hoa hồng
@s("Part 7/2022/assets/vocabulary-commission-scheme.webp")
def _(c):
    blob(c)
    for i, (n, p, k, col) in enumerate((("1+", "2%", 1, "#9fc0f0"), ("120+", "4%", 3, BLUE), ("300+", "6%", 6, NAVY))):
        x = 320 + i * 170
        h = 100 + i * 100
        c.rrect(x - 76, 560 - h, x + 76, 560, col, r=8, **F)
        c.text((x, 590 - h + 14), n, 40, color=WHITE)
        c.text((x, 520 - h - k * 11 - 40), p, 54, color=GREEN)
        coins(c, x, 556 - h, k, 32)
    f = who(c, "hal", 130, 575, 400, "hip", "point", "happy", look=.9, role="suit")


# On top of = cộng thêm vào, ngoài ... ra
@s("Part 7/2022/assets/vocabulary-on-top-of.webp")
def _(c):
    blob(c, "#e4f5ea")
    c.rrect(260, 330, 600, 560, BLUE, r=10, **F)
    c.text((430, 430), "SALARY", 56, color=WHITE)
    c.text((430, 500), "$2,000", 50, color="#d6e6ff")
    c.rrect(260, 190, 600, 290, GREEN, r=10, **F)
    c.text((430, 241), "+ 4%", 60, color=WHITE)
    c.tube([(790, 40), (660, 190)], 60, 44, ORANGE, **F)
    hand(c, 632, 218, 12, 130, "grip", SKIN[3])
    [leader(c, [(x, 296), (x, 322)], GREEN, w=9, head=24) for x in (320, 540)]
    f = who(c, "bo", 130, 575, 390, "cheer", "wave", "laugh", look=.8)
    coins(c, 690, 566, 5, 36)


# permanent pay raise = đợt tăng lương cố định, lâu dài
@s("Part 7/2022/assets/vocabulary-permanent-pay-raise.webp")
def _(c):
    blob(c, "#e4f5ea")
    board(c, 230, 60, 780, 430)
    seg(c, 262, 390, 750, 390, GREY, 6)
    seg(c, 262, 90, 262, 390, GREY, 6)
    c.stroke([(262, 330), (420, 330), (420, 180), (700, 180)], GREEN, w=17)
    leader(c, [(660, 180), (764, 180)], GREEN, w=17, head=44)
    c.poly(rect_pts(428, 190, 740, 388), "#d9f3e1", **F)
    c.text((340, 296), "$2,000", 34, color=STEEL)
    c.text((560, 236), "$2,300", 48, color=GREEN)
    lock(c, 560, 340, 40, GOLD)
    ground(c, 130, 574, 100)
    who(c, "kim", 130, 566, 420, "cheer", "point", "laugh", look=.8)


# memorandum = bản ghi nhớ
@s("Part 7/2022/assets/vocabulary-memorandum.webp")
def _(c):
    full(c, "#e9eef8", "#c3cade", 490)
    board(c, 330, 30, 770, 470, "#d9a566", BROWN)
    c.rrect(410, 60, 690, 440, WHITE, r=4, **F)
    c.oval(550, 74, 12, 12, RED, **F)
    for i, (a, b) in enumerate((("TO:", "All staff"), ("FROM:", "Manager"), ("DATE:", "Dec 1"), ("RE:", "Holiday hours"))):
        c.text((430, 118 + i * 38), a, 24, color=RED, anchor="lm")
        c.text((524, 118 + i * 38), b, 24, color=NAVY, anchor="lm")
    seg(c, 430, 262, 670, 262, NAVY, 4)
    [seg(c, 430, 294 + i * 28, 660 - (i % 2) * 60, 294 + i * 28, GREY, 8) for i in range(5)]
    memo_ = None
    [c.rrect(x, y, x + 50, y + 50, col, r=2, **F) for x, y, col in ((346, 80, YELLOW), (706, 360, PINK))]
    who(c, "jo", 120, 580, 400, "chin", "down", "think", look=.9)
    who(c, "eva", 250, 580, 380, "hip", "point", "smile", look=.9)


# spare key = chìa khóa dự phòng (chìa sơ cua)
@s("Part 7/2022/assets/vocabulary-spare-key.webp")
def _(c):
    full(c, "#f3e3cf", "#c9b9a6", 470)
    door(c, 560, 500, 210, 420, TEAL)
    c.poly([(420, 520), (700, 520), (740, 590), (380, 590)], "#8d6a4a", **F)
    c.shape([(420, 520), (380, 590), (330, 540), (380, 480)], "#a8825e", **F)
    c.oval(400, 560, 44, 14, "#e8dccb", **F)
    key(c, 370, 566, 90, 0)
    marks(c, 410, 556, -100, 34, 60, 5, 34, YELLOW, 6)
    f = who(c, "kim", 210, 585, 420, "cheek", (21, 22, "open", 60), "happy", look=.8, legs="kneel")
    x, y = f["hands"][1]
    c.rrect(676, 160, 720, 196, YELLOW, r=6, **F)
    plant(c, 740, 520, 150)


# how it went = mọi chuyện đã diễn ra như thế nào
@s("Part 7/2022/assets/vocabulary-how-it-went.webp")
def _(c):
    room(c, "#fdf0dc")
    window(c, 400, 130, 200, 140)
    f = behind(c, "fay", 200, 420, 420, "chin", (10, 6, "open"), "smile", look=.9)
    behind(c, "an", 600, 420, 430, "thumb", "chest", "happy", look=-.9, role="suit")
    desk(c, 100, 420, 700, "#d9a566")
    mug(c, 330, 420, 54, RED)
    mug(c, 480, 420, 54, BLUE)
    say(c, 170, 80, 230, 110, (190, 180))
    case_(c, 130, 106, 64)
    c.text((210, 84), "...?", 48, color=ORANGE)
    say(c, 640, 80, 230, 100, (610, 170), "Great!", size=50, ink=GREEN)


# in their late 40s = ở độ tuổi 47–49 (cuối tuổi 40, sát mốc 50)
@s("Part 7/2022/assets/vocabulary-late-40s.webp")
def _(c):
    blob(c, "#fff0dd")
    f = who(c, "max", 200, 566, 420, "wave", (17, 6, "grip"), "happy", look=.6, hat_="party")
    cake(c, 560, 420, 260, 0, number="48")
    c.poly(rect_pts(420, 430, 700, 520), "#fff6e0", **F)
    [c.poly([(420 + i * 40, 430), (440 + i * 40, 430), (440 + i * 40, 520), (420 + i * 40, 520)], "#f7d9b0", **F) for i in range(7)]
    c.rrect(410, 420, 710, 440, WOOD, r=5, **F)
    seg(c, 330, 520, 330, 520, RED, 1)
    c.rrect(300, 494, 780, 566, WHITE, r=14, **F)
    seg(c, 330, 530, 750, 530, "#c3cade", 9)
    seg(c, 624, 530, 708, 530, RED, 17)
    [c.text((330 + i * 210, 552), t, 26, color=NAVY) for i, t in enumerate(("40", "45", "50"))]
    [c.oval(330 + i * 42, 530, 6, 6, NAVY, **F) for i in range(11)]
    c.text((666, 508), "47-49", 22, color=RED)


# the group's earlier paintings = những bức tranh thời kỳ đầu của nhóm
@s("Part 7/2022/assets/vocabulary-earlier-paintings.webp")
def _(c):
    full(c, "#f3efe6", "#c9a98a", 480)
    [c.rrect(20, 40, 500, 400, "#ffe9bf", r=14, **F)]
    for i, (x, col, t) in enumerate(((100, RED, "1962"), (260, BLUE, "1965"), (420, GREEN, "1968"))):
        c.rrect(x - 66, 90, x + 66, 270, GOLD, r=4, **F)
        c.poly(rect_pts(x - 54, 102, x + 54, 258), CREAM, **F)
        c.oval(x - 14, 160, 34, 34, col, **F)
        c.poly([(x - 30, 246), (x + 20, 170), (x + 48, 246)], tint(col, .3), **F)
        c.stroke([(x - 46, 226), (x, 200), (x + 46, 230)], YELLOW, w=8, smooth=True)
        c.text((x, 330), t, 36, color=NAVY)
    for x, t in ((590, "1990"), (720, "2005")):
        c.rrect(x - 50, 110, x + 50, 250, "#b9bfce", r=4, **F)
        c.poly(rect_pts(x - 40, 120, x + 40, 240), "#dfe3ec", **F)
        c.text((x, 330), t, 30, color="#aab4cc")
    who(c, "gus", 180, 590, 260, "chin", "point", "happy", look=.4)
    who(c, "di", 330, 590, 250, "clap", "clap", "love", look=-.3)


# alliance = liên minh, khối liên kết, sự hợp tác
@s("Part 7/2022/assets/vocabulary-alliance.webp")
def _(c):
    full(c, "#dff0fb")
    [cloud(c, x, y, k) for x, y, k in ((110, 110, 1.1), (690, 130, 1.0), (180, 520, 1.2), (640, 530, 1.1))]
    world(c, 400, 300, 640, "#c3e0f3")
    plane(c, 190, 190, 280, -8, WHITE, BLUE)
    with mirror(c, 610):
        plane(c, 610, 190, 280, -8, WHITE, ORANGE)
    c.oval(400, 380, 130, 130, WHITE, **F)
    c.stroke(ellipse_pts(400, 380, 130, 130, 50), GOLD, w=10, closed=True)
    shake(c, 400, 384, 44, BLUE, ORANGE)


# help out where needed = hỗ trợ khi cần thiết
@s("Part 7/2022/assets/vocabulary-help-out.webp")
def _(c):
    outdoor(c, 420, sun_=(90, 80), clouds=((300, 70, .8),))
    [c.poly([(x - 60, 430), (x, 330), (x + 60, 430)], col, **F) for x, col in ((620, RED), (720, YELLOW))]
    f = who(c, "eva", 340, 580, 410, (9, 13, "grip"), (9, 13, "grip"), "happy", look=.8, legs="run", top=ORANGE)
    box(c, 340, 418, 132, 92)
    [hand(c, x - s * 13, y - 5, 4.3, 90 - s * 68, "grip", SKIN[0], s) for (x, y), s in zip(f["hands"], (1, -1))]
    who(c, "nan", 120, 580, 340, "hip", "wave", "smile", look=.8)
    behind(c, "leo", 640, 470, 280, "wave", "front", "surprised", look=-.8, role="chef")
    desk(c, 540, 470, 780, RED, 580)
    burger(c, 740, 470, 56)
    say(c, 640, 150, 130, 80, (640, 210), "SOS!", size=40, ink=RED)
    curve(c, (440, 300), (560, 330), -40, GREEN, 9, 28)


# pageantry = hoạt động thi sắc đẹp; sự phô trương lộng lẫy
@s("Part 7/2022/assets/vocabulary-pageantry.webp")
def _(c):
    stage(c, floor=490, back="#5b3a78", audience=0)
    [star(c, x, y, k, GOLD) for x, y, k in ((150, 110, 16), (650, 110, 16), (400, 70, 26), (270, 80, 12), (530, 80, 12))]
    for n, x, h, col, l, r in (("cy", 230, 340, TEAL, "clap", "clap"), ("fay", 570, 350, PINK, "clap", "clap"), ("kim", 400, 410, GOLD, "wave", (9, 6, "grip"))):
        f = who(c, n, x, 560, h, l, r, "happy", look=(400 - x) / 300, top=col, skirt=col)
        u = f["u"]
        c.poly([(x - 8 * u, f["sy"] - 1 * u), (x - 4.6 * u, f["sy"] - 2 * u), (x + 8 * u, f["hy"] - 1 * u), (x + 5 * u, f["hy"] + 2 * u)], WHITE, **F)
        if n == "kim":
            X, Y = f["hands"][1]
            [flower(c, X + a, Y + 30, 70, q, 13) for a, q in ((-14, RED), (2, PINK), (18, RED))]
            X, Y = f["top"]
            c.poly([(X - 26, Y + 6), (X + 26, Y + 6), (X + 34, Y - 30), (X + 14, Y - 12), (X, Y - 40), (X - 14, Y - 12), (X - 34, Y - 30)], GOLD, **F)
            c.oval(X, Y - 6, 5, 5, RED, **F)
    crowd(c, 612, 9, 80, 5)


# enlightening = mang tính khai sáng, giúp hiểu ra nhiều điều
@s("Part 7/2022/assets/vocabulary-enlightening.webp")
def _(c):
    full(c, "#38406f")
    c.glow(400, 210, 300, "#fff0b0", .5)
    c.rrect(170, 412, 630, 440, WOOD, r=6, **F)
    f = who(c, "gus", 325, 420, 330, "hip", (27, -9, "grip"), "happy", look=.4, role="suit")
    x, y = f["hands"][1]
    bulb(c, x + 12, y - 60, 41)
    for i, n in enumerate(("cy", "jo", "eva", "max", "fay")):
        x = 100 + i * 150
        behind(c, n, x, 605, 330, "chest" if i % 2 else "chin", "down", ("surprised", "happy", "love", "surprised", "happy")[i], look=(400 - x) / 340)
        bulb(c, x, 330, 22)


# personnel supervision = giám sát nhân sự
@s("Part 7/2022/assets/vocabulary-personnel-supervision.webp")
def _(c):
    full(c, "#e9f0fa", "#c3cade", 500)
    f = who(c, "ivy", 140, 580, 430, "hip", (13, 14, "grip"), "smile", look=.9, role="lady", jacket=NAVY)
    x, y = f["hands"][1]
    clipb(c, x + 10, y - 6, 90, 116, 6, 4, "vvv ")
    for i, (n, m) in enumerate((("leo", "clerk"), ("bo", "worker"), ("nan", "cleaner"))):
        x = 360 + i * 160
        f = who(c, n, x, 580, 330, "down", (9, 11, "grip") if i == 2 else "hip", "smile", look=-.5, role=m)
        c.stroke(ellipse_pts(x, 166, 40, 40, 40), GREEN if i < 2 else ORANGE, w=5, closed=True)
        tick(c, x, 166, 34) if i < 2 else clock_(c, x, 166, 26, 10, 0)
    mop(c, f["hands"][1][0], 582, 262)
    regrip(c, f, 1)


# ethical = có đạo đức, hợp đạo đức
@s("Part 7/2022/assets/vocabulary-ethical.webp")
def _(c):
    blob(c)
    [c.rrect(x - 110, 90, x + 110, 400, col, r=18, **F) for x, col in ((330, "#e3e6ee"), (610, "#dff5e4"))]
    shirt(c, 330, 180, 130, STEEL)
    shirt(c, 610, 180, 130, GREEN)
    heart(c, 610, 180, 26, WHITE)
    factory(c, 330, 370, 130, "#8b93ad", "#7a8099")
    [bust(c, n, x, 340, 32, "happy", WHITE) for n, x in (("cy", 560), ("jo", 620), ("nan", 680))]
    leaf(c, 540, 270, 40, -40)
    recycle(c, 680, 262, 22)
    f = who(c, "eva", 470, 590, 200, "hip", "cheer", "happy", look=.7)
    okc(c, 700, 100, 40)
    noc(c, 420, 100, 34, "#aab4cc")
    curve(c, (500, 440), (600, 420), -30, GREEN, 9, 26)


# worth making = đáng làm, đáng thực hiện
@s("Part 7/2022/assets/vocabulary-worth-making.webp")
def _(c):
    blob(c, "#e4f5ea")
    (a, b), (d, e) = balance(c, 450, 566, 400, 13, 210)
    coins(c, a, b + 2, 3, 36)
    factory(c, d, e + 2, 170, BLUE, "#dfe8f6")
    star(c, d - 20, e - 180, 26)
    okc(c, d + 60, e - 150, 30)
    ground(c, 130, 574, 100)
    who(c, "hal", 110, 566, 400, "hip", "chest", "happy", look=.9, role="suit")


# sustainability expert = chuyên gia về tính bền vững
@s("Part 7/2022/assets/vocabulary-sustainability-expert.webp")
def _(c):
    outdoor(c, 440, sun_=(100, 80), clouds=((330, 80, .9),))
    turbine(c, 540, 470, 400)
    turbine(c, 700, 450, 320, 50)
    solar(c, 480, 560, 170)
    solar(c, 670, 570, 170)
    f = who(c, "ivy", 200, 585, 430, "hip", (18, -4, "open", -40), "happy", look=.9, jacket=GREEN, glasses=True)
    x, y = f["hands"][1]
    globe(c, x + 24, y - 56, 46)
    leaf(c, x + 50, y - 100, 40, -50)


# Yes, they most certainly are. = Vâng, chắc chắn là như vậy.
@s("Part 7/2022/assets/vocabulary-most-certainly.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 330)
    who(c, "di", 200, 566, 400, "hip", "shrug", "confused", look=.9)
    say(c, 200, 80, 180, 110, (200, 160), "?", size=80, ink=ORANGE)
    who(c, "gus", 570, 566, 430, "thumb", "thumb", "laugh", look=-.6, role="suit")
    tick(c, 520, 70, 70)
    tick(c, 620, 70, 70)
    tick(c, 720, 90, 50)


# likely = có khả năng, có thể xảy ra
@s("Part 7/2022/assets/vocabulary-likely.webp")
def _(c):
    full(c, "#dfe8f5")
    r = phone(c, 520, 300, 520, 0, "#4b6fa8")
    cloud(c, 520, 170, 1.1, WHITE)
    rain(c, 460, 580, 210, 280, 9, "#cfe6fb")
    c.text((520, 350), "80%", 90, color=WHITE)
    progress(c, 420, 430, 620, .8, 24, YELLOW)
    c.text((520, 90), "TOMORROW", 28, color="#cfe0f8")
    ground(c, 200, 574, 130)
    f = who(c, "an", 190, 566, 420, "chin", (13, 2, "grip"), "think", look=.8)
    x, y = f["hands"][1]
    umbrella(c, x + 10, y - 70, 92, RED, 80)


# contend = tranh luận, khẳng định (rằng); cạnh tranh
@s("Part 7/2022/assets/vocabulary-contend.webp")
def _(c):
    full(c, "#e9eef8", "#9fb0cf", 500)
    c.poly(rect_pts(-5, -5, 400, 500), "#dbe7fa", **F)
    c.poly(rect_pts(400, -5, 805, 500), "#fbdfd9", **F)
    behind(c, "ivy", 220, 400, 400, "front", (19, -8, "point"), "shout", look=.9, jacket=NAVY)
    behind(c, "hal", 580, 400, 410, (17, 0, "open", 190), "front", "angry", look=-.9, role="suit")
    lectern(c, 220, 570, 170, 180, BLUE)
    lectern(c, 580, 570, 170, 180, RED)
    say(c, 200, 80, 200, 96, (220, 170))
    tag(c, 200, 82, "$$$", GREEN, 40)
    say(c, 600, 80, 200, 96, (580, 160))
    heart(c, 580, 80, 26)
    leaf(c, 610, 100, 44, -50)
    vs(c, 400, 260, 44)
    crowd(c, 612, 8, 76, 5)


# dominate = thống trị, chi phối, lấn át
@s("Part 7/2022/assets/vocabulary-dominate.webp")
def _(c):
    full(c, SKY, "#c3cade", 480)
    city(c, 480, "#c3d1ea", 4, hmin=60, hmax=150)
    [shop(c, x, 570, 110, 110, "#fbe3bd", None, col) for x, col in ((80, GREEN), (210, YELLOW), (600, TEAL), (730, PINK))]
    f = who(c, "gus", 400, 585, 580, "hip", "hip", "cool", role="suit", look=0)
    X, Y = f["top"]
    [who(c, n, x, 598, 120, "cheek" if i % 2 else "point", "down", "surprised", look=(400 - x) / 300) for i, (n, x) in enumerate((("cy", 150), ("bo", 270), ("di", 540), ("max", 670)))]
    pie(c, 680, 150, 90, (85, 15), (RED, "#e6ebf5"))
    c.text((664, 160), "85%", 40, color=WHITE)


# wasteful business spending = chi tiêu kinh doanh lãng phí
@s("Part 7/2022/assets/vocabulary-wasteful-spending.webp")
def _(c):
    room(c, "#eef0f8")
    f = who(c, "gus", 260, 580, 440, "hip", (22, -4, "open", 30), "laugh", look=.8, role="suit")
    x, y = f["hands"][1]
    trash(c, 540, 575, 230)
    [bill(c, a, b, 90, d) for a, b, d in ((420, 230, -20), (480, 180, 14), (540, 250, 40), (590, 190, -30), (510, 310, 70), (580, 320, -10))]
    [coin(c, a, b, 18) for a, b in ((450, 290), (620, 270))]
    [bill(c, 500 + i * 34, 340, 76, -70 + i * 26) for i in range(4)]
    [lampf(c, 740, 575, 300)]
    c.text((130, 90), "-$$$", 64, color=RED)


# proprietor = chủ sở hữu (doanh nghiệp, cửa hàng)
@s("Part 7/2022/assets/vocabulary-proprietor.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((90, 70, .8), (720, 70, .8)))
    shop(c, 470, 550, 480, 430, "#fbe3bd", "BAKERY", BROWN, goods=lambda a, b, e, d: [bread(c, a + 40 + i * 70, d - 4, 56) for i in range(3)])
    f = who(c, "pop", 170, 585, 420, "hip", (18, -4, "grip"), "happy", look=.6, role="clerk")
    x, y = f["hands"][1]
    key(c, x + 2, y + 8, 70, 80)
    c.rrect(560, 250, 680, 290, GREEN, r=6, **F)
    c.text((620, 271), "OPEN", 30, color=WHITE)
    heart(c, 250, 170, 24)


# viewpoint = quan điểm, góc nhìn
@s("Part 7/2022/assets/vocabulary-viewpoint.webp")
def _(c):
    full(c, "#e9eef8")
    c.poly([(150, 330), (650, 330), (760, 600), (40, 600)], "#d3dbea", **F)
    c.stroke([(462, 420), (430, 400), (380, 410), (346, 460), (344, 510), (370, 545), (420, 548), (452, 522), (446, 486), (410, 470), (366, 482), (346, 505)], RED, w=26, smooth=True)
    who(c, "an", 120, 560, 380, "chin", (22, 6, "point"), "shout", look=.9)
    who(c, "fay", 680, 560, 380, (22, 6, "point"), "chin", "shout", look=-.9)
    say(c, 180, 90, 130, 110, (150, 170), "6", size=80, ink=BLUE)
    say(c, 620, 90, 130, 110, (650, 170), "9", size=80, ink=ORANGE)


# responsible image = hình ảnh có trách nhiệm
@s("Part 7/2022/assets/vocabulary-responsible-image.webp")
def _(c):
    full(c, "#f3efe6", "#c9d6c0", 490)
    c.rrect(190, 40, 610, 410, GOLD, r=8, **F)
    c.poly(rect_pts(212, 62, 588, 388), "#dff0fb", **F)
    c.poly(rect_pts(212, 320, 588, 388), GRASS, **F)
    tower(c, 400, 350, 130, 230, BLUE, 4, 5)
    [bush_tree(c, x, 372, 120) for x in (270, 530)]
    c.oval(400, 180, 50, 50, WHITE, **F)
    heart(c, 400, 182, 30, GREEN)
    recycle(c, 540, 120, 26)
    sun(c, 270, 120, 24)
    for n, x, l, r in (("di", 90, "clap", "clap"), ("max", 710, "chest", "chest")):
        who(c, n, x, 585, 330, l, r, "love" if n == "di" else "happy", look=(400 - x) / 330)
        f = None


# reluctant = do dự, miễn cưỡng
@s("Part 7/2022/assets/vocabulary-reluctant.webp")
def _(c):
    blob(c)
    f = behind(c, "eva", 620, 410, 420, (20, 6, "open", 170), "front", "smile", look=-.8, role="clerk")
    desk(c, 470, 410, 800)
    bottle(c, 520, 410, 120, GREEN, WHITE)
    leaf(c, 520, 340, 26, -50, GREEN)
    tag(c, 560, 110, "$45", RED, 50)
    ground(c, 210, 574, 130)
    f = who(c, "hal", 210, 566, 430, (5, 6, "grip"), (5, 4, "grip"), "worried", look=.6, lean=-8)
    drops(c, f, -1)
    c.rrect(170, 268, 246, 326, BROWN, r=8, **F)
    c.rrect(170, 268, 246, 286, tint(BROWN, .2), r=6, **F)
    c.oval(208, 288, 6, 6, GOLD, **F)
    [c.stroke([(80 - i * 18, 240), (66 - i * 18, 320), (80 - i * 18, 400)], "#b9c6de", w=6, smooth=True) for i in range(2)]
    c.text((130, 100), "Hmm...", 44, color=STEEL)


# anything extra = bất cứ thứ gì thêm
@s("Part 7/2022/assets/vocabulary-anything-extra.webp")
def _(c):
    full(c, "#fff1dc", "#dcb58a", 480)
    f = behind(c, "bo", 210, 400, 390, "front", (17, 0, "open", -30), "happy", look=.8, role="waiter")
    desk(c, 40, 400, 760, RED)
    plate(c, 380, 396, 150)
    burger(c, 380, 390, 110)
    for i, x in enumerate((530, 630, 730)):
        c.oval(x, 180, 46, 46, WHITE, **F)
        c.stroke(ellipse_pts(x, 180, 46, 46, 40), ORANGE, w=5, closed=True)
        c.oval(x + 34, 146, 17, 17, GREEN, **F)
        c.text((x + 34, 146), "+", 30, color=WHITE)
    egg(c, 530, 184, 30)
    fries(c, 630, 212, 60)
    glass(c, 730, 210, 56, .7, RED, True)
    say(c, 400, 90, 120, 90, (270, 180), "?", size=70, ink=ORANGE)


# almost ready = gần như đã sẵn sàng
@s("Part 7/2022/assets/vocabulary-almost-ready.webp")
def _(c):
    room(c, "#fdeef3")
    f = behind(c, "max", 200, 420, 430, "hip", (24, -6, "grip"), "happy", look=.9, role="chef")
    x, y = f["hands"][1]
    desk(c, 40, 420, 760)
    cake(c, 480, 420, 240, 0)
    c.oval(x + 12, y + 10, 15, 15, RED, **F)
    c.stroke([(x + 12, y - 2), (x + 22, y - 24)], GREEN, w=4)
    [c.oval(410 + i * 46, 304, 14, 14, RED, **F) for i in range(1, 4)]
    [c.stroke([(410 + i * 46, 292), (418 + i * 46, 274)], GREEN, w=4) for i in range(1, 4)]
    c.stroke(ellipse_pts(410, 304, 16, 16, 20), RED, w=3, closed=True)
    c.rrect(430, 60, 760, 124, WHITE, r=20, **F)
    progress(c, 450, 92, 660, .95, 30)
    c.text((710, 93), "95%", 32, color=GREEN)


# everything else = mọi thứ khác
@s("Part 7/2022/assets/vocabulary-everything-else.webp")
def _(c):
    blob(c)
    c.oval(500, 320, 270, 210, "#fff0d6", **F)
    c.stroke(ellipse_pts(500, 320, 270, 210, 60), ORANGE, w=9, closed=True)
    [f_() for f_ in (lambda: mug(c, 370, 300, 80, BLUE), lambda: book(c, 480, 240, 60, 76, PURPLE), lambda: shirt(c, 600, 250, 100, GREEN), lambda: bottle(c, 330, 420, 110, TEAL), lambda: umbrella(c, 450, 390, 60, RED, 50), lambda: phone(c, 560, 380, 100, 8), lambda: gift(c, 660, 420, 80, PURPLE), lambda: clock_(c, 440, 470, 30), lambda: camera(c, 540, 480, 70))]
    apple(c, 110, 340, 46)
    noc(c, 160, 290, 24)
    c.stroke(ellipse_pts(110, 340, 78, 78, 40), "#c3cade", w=5, closed=True)


# pity = lòng thương hại; điều đáng tiếc
@s("Part 7/2022/assets/vocabulary-pity.webp")
def _(c):
    room(c, "#dfe3ee", "#b9c1d6")
    window(c, 510, 210, 440, 320, "#cfeefb", lambda a, b, d, e: (c.poly(rect_pts(a, 290, d, e), GRASS, **F), sun(c, 680, 100, 26), c.poly([(420, 330), (620, 330), (650, 366), (390, 366)], RED, **F), who(c, "cy", 430, 356, 190, "cheer", "wave", "laugh"), who(c, "max", 600, 356, 190, "wave", "cheer", "laugh"), c.oval(520, 338, 26, 10, WHITE, **F), balloon(c, 510, 130, 20, YELLOW)))
    f = who(c, "an", 160, 585, 420, "cheek", "down", "sad", look=.9)
    c.rrect(164, 440, 206, 578, WHITE, r=12, **F)
    [seg(c, 167, 460 + i * 22, 203, 454 + i * 22, "#c5d0e4", 4) for i in range(6)]
    x, y = f["hands"][1]
    seg(c, x + 6, 330, x + 14, 588, STEEL, 9)
    seg(c, x - 18, 332, x + 30, 330, STEEL, 12)
    seg(c, x - 6, y - 4, x + 24, y - 4, STEEL, 10)
    hand(c, x + 2, y - 4, 4.2, 100, "grip", SKIN[0])


# out of order = bị hỏng, không dùng được; không theo thứ tự
@s("Part 7/2022/assets/vocabulary-out-of-order.webp")
def _(c):
    full(c, "#eceff6", "#c3cade", 520)
    elevator(c, 300, 540, 220, 360, ok=False)
    c.poly([(180, 270), (420, 420), (420, 450), (180, 300)], YELLOW, **F)
    c.poly([(180, 440), (420, 290), (420, 320), (180, 470)], YELLOW, **F)
    [c.poly([(200 + i * 46, 282 + i * 29), (216 + i * 46, 292 + i * 29), (216 + i * 46, 322 + i * 29), (200 + i * 46, 312 + i * 29)], DARK, **F) for i in range(5)]
    c.rrect(236, 330, 364, 420, WHITE, r=8, **F)
    wrench(c, 262, 398, 66, -45)
    xmark(c, 326, 376, 40, RED)
    stairs(c, 560, 540, 240, 260, 5, STEEL)
    f = who(c, "di", 520, 590, 380, "head", "down", "sad", look=-.8)
    luggage(c, 610, 590, 120, ORANGE)


# stipulate = quy định, đặt điều kiện (trong hợp đồng)
@s("Part 7/2022/assets/vocabulary-stipulate.webp")
def _(c):
    full(c, "#e3bd92")
    c.poly(rect_pts(-5, -5, 805, 605), WOOD, **F)
    c.rrect(110, 30, 600, 640, "#fffdf6", r=6, **F)
    c.text((355, 80), "CONTRACT", 46, color=NAVY)
    for i in range(7):
        c.text((150, 150 + i * 62), "%d." % (i + 1), 28, color=NAVY, anchor="lm")
        seg(c, 190, 150 + i * 62, 560 - (i % 3) * 40, 150 + i * 62, "#c3cade", 9)
    c.rrect(136, 306, 574, 366, "#ffe98a", r=8, **F)
    c.text((150, 336), "4.", 28, color=NAVY, anchor="lm")
    c.text((190, 337), "Pay within 30 days", 34, color=RED, anchor="lm")
    hand(c, 652, 384, 13, 204, "point", SKIN[2])
    c.tube([(850, 580), (694, 414)], 84, 54, NAVY, **F)
    cal(c, 700, 130, 150, 130, {29: "o"}, title="30", cols=6, rows=5)


# foremost = quan trọng nhất, hàng đầu
@s("Part 7/2022/assets/vocabulary-foremost.webp")
def _(c):
    blob(c)
    c.rrect(230, 60, 760, 250, GOLD, r=20, **F)
    c.text((300, 156), "1", 130, color=WHITE)
    c.poly(ellipse_pts(480, 180, 80, 80, 30, 180, 360), YELLOW, **F)
    c.rrect(384, 176, 576, 196, tint(YELLOW, .1), r=9, **F)
    c.rrect(466, 96, 494, 180, mix(YELLOW, WHITE, .4), r=8, **F)
    shield(c, 670, 155, 60, BLUE)
    for i, (n, col) in enumerate((("2", "#c3cee6"), ("3", "#d3dbea"))):
        c.rrect(330 + i * 30, 280 + i * 100, 690 - i * 30, 364 + i * 96, col, r=14, **F)
        c.text((380 + i * 26, 324 + i * 98), n, 56 - i * 8, color=WHITE)
        (clock_(c, 540, 322, 28) if i == 0 else coin(c, 540, 420, 26))
    who(c, "jo", 130, 575, 420, "hip", "up", "happy", look=.8, role="worker")


# acclaimed = được ca ngợi, được hoan nghênh
@s("Part 7/2022/assets/vocabulary-acclaimed.webp")
def _(c):
    full(c, "#3a3260")
    [c.poly([(x, -5), (x + 50, -5), (400 + d + 130, 605), (400 + d - 130, 605)], "#544a80", **F) for x, d in ((110, 0), (640, 0))]
    f = who(c, "gus", 400, 560, 430, "wave", (12, -6, "grip"), "happy", role="suit", jacket=DARK, look=0)
    x, y = f["hands"][1]
    trophy(c, x + 4, y + 10, 120)
    stars(c, 400, 60, 5, 26, 66)
    for x, y, t in ((130, 150, "A MASTERPIECE!"), (660, 170, "BEST OF 2026")):
        c.rrect(x - 118, y - 36, x + 118, y + 36, "#fffdf3", r=6, angle=-4 if x < 400 else 5, **F)
        c.text((x, y), t, 25, color=RED, angle=4 if x < 400 else -5)
    crowd(c, 612, 9, 120, 5, up=(0, 2, 3, 5, 6, 8))
    clapper(c, 640, 330, 100, 8)


# weeklong = kéo dài một tuần
@s("Part 7/2022/assets/vocabulary-weeklong.webp")
def _(c):
    blob(c)
    box_(c, 50, 130, 750, 420, WHITE, 16)
    c.poly(rect_pts(50, 130, 750, 194), RED, **F)
    [c.text((102 + i * 99, 163), t, 28, color=WHITE) for i, t in enumerate(("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"))]
    [c.rrect(58 + i * 99, 204, 146 + i * 99, 410, "#f3f6fc", r=8, **F) for i in range(7)]
    c.rrect(64, 270, 736, 346, ORANGE, r=38, **F)
    [c.text((102 + i * 99, 232), str(i + 1), 32, color=NAVY) for i in range(7)]
    clapper(c, 120, 310, 60)
    c.text((400, 309), "FILM FESTIVAL", 46, color=WHITE)
    reel(c, 684, 308, 28)
    [who(c, n, x, 590, 160, "cheer", "wave", "happy") for n, x in (("cy", 200), ("jo", 300), ("eva", 500), ("bo", 600))]
    popcorn(c, 400, 590, 100)


# classic film = bộ phim kinh điển
@s("Part 7/2022/assets/vocabulary-classic-film.webp")
def _(c):
    full(c, "#2b2838")
    c.rrect(130, 40, 670, 400, "#d9d9d9", r=6, **F)
    c.poly(rect_pts(130, 340, 670, 400), "#a9a9a9", **F)
    [seg(c, x, 44, x + 4, 396, "#c3c3c3", 2) for x in (200, 330, 520, 610)]
    f = None
    X = 400
    c.poly([(X - 34, 180), (X + 34, 180), (X + 40, 290), (X - 40, 290)], "#333333", **F)
    c.poly([(X - 8, 182), (X + 8, 182), (X + 4, 240), (X - 4, 240)], "#f3f3f3", **F)
    [c.poly([(X + s_ * 6, 286), (X + s_ * 34, 286), (X + s_ * 40, 376), (X + s_ * 14, 376)], "#4b4b4b", **F) for s_ in (-1, 1)]
    [c.oval(X + s_ * 40, 380, 28, 10, "#1f1f1f", **F) for s_ in (-1, 1)]
    c.oval(X, 146, 31, 35, "#f0f0f0", **F)
    c.poly(ellipse_pts(X, 122, 33, 32, 20, 180, 360), "#222222", **F)
    c.oval(X, 122, 46, 7, "#222222", **F)
    [c.oval(X + s_ * 11, 142, 3.4, 4.4, "#222222", **F) for s_ in (-1, 1)]
    c.rrect(X - 8, 156, X + 8, 164, "#222222", r=2, **F)
    c.stroke([(X - 8, 172), (X, 176), (X + 8, 172)], "#222222", w=3, smooth=True)
    c.tube([(X - 34, 196), (X - 70, 236), (X - 40, 262)], 13, 10, "#333333", **F)
    c.tube([(X + 34, 196), (X + 74, 230), (X + 84, 262)], 13, 10, "#333333", **F)
    c.stroke([(X + 92, 246), (X + 84, 240), (X + 78, 250), (X + 86, 380)], "#222222", w=5, smooth=True)
    crowd(c, 606, 8, 120, 5, colors=("#59607e", "#6d5a7e", "#7e5a5a"))
    reel(c, 60, 470, 44, "#565370")
    reel(c, 740, 470, 44, "#565370")


# fall on = rơi vào (một ngày nào đó)
@s("Part 7/2022/assets/vocabulary-fall-on.webp")
def _(c):
    blob(c)
    at = cal(c, 400, 380, 560, 400, {12: ORANGE}, title="MAY", cols=7, rows=4, nums=True)
    x, y = at(12)
    cake(c, 610, 200, 120, 3)
    c.stroke([(560, 70), (556, 110)], "#9fb2cf", w=7)
    c.stroke([(660, 70), (664, 110)], "#9fb2cf", w=7)
    c.stroke([(610, 40), (610, 80)], "#9fb2cf", w=7)
    curve(c, (640, 210), (x + 26, y - 26), -40, RED, 11, 32)
    who(c, "girl", 90, 580, 250, "cheer", "cheer", "laugh", look=.8)


# barely breaking even at the end of its initial run = chỉ vừa đủ hòa vốn khi hết đợt chiếu đầu tiên
@s("Part 7/2022/assets/vocabulary-break-even.webp")
def _(c):
    blob(c)
    [c.rrect(x - 74, 200, x + 74, 500, col, r=8, **F) for x, col in ((330, RED), (560, GREEN))]
    c.text((330, 350), "$5.0M", 44, color=WHITE)
    c.text((560, 350), "$5.0M", 44, color=WHITE)
    clapper(c, 330, 440, 84, -4)
    ticket(c, 560, 440, 100, -8)
    [seg(c, 230 + i * 34, 194, 250 + i * 34, 194, NAVY, 7) for i in range(13)]
    c.text((445, 350), "=", 70, color=NAVY)
    seg(c, 220, 504, 680, 504, GREY, 7)
    f = who(c, "max", 120, 575, 400, "head", "down", "tired", look=.8)
    drops(c, f, -1)
    c.text((445, 120), "PROFIT: $0", 50, color=NAVY)
    c.text((330, 545), "cost", 34, color=RED)
    c.text((560, 545), "sales", 34, color=GREEN)


# successive = liên tiếp, kế tiếp nhau
@s("Part 7/2022/assets/vocabulary-successive.webp")
def _(c):
    blob(c, "#fff3d6")
    for i, t in enumerate(("2024", "2025", "2026")):
        x = 170 + i * 230
        c.rrect(x - 84, 440, x + 84, 540, (BLUE, ORANGE, GREEN)[i], r=8, **F)
        c.text((x, 491), t, 52, color=WHITE)
        trophy(c, x, 438, 190)
        if i < 2:
            leader(c, [(x + 90, 490), (x + 134, 490)], NAVY, w=11, head=30)
    confetti(c, 60, 740, 40, 220, 40)
    clapper(c, 400, 110, 120, -6)


# cult status = vị thế đình đám, được hâm mộ cuồng nhiệt
@s("Part 7/2022/assets/vocabulary-cult-status.webp")
def _(c):
    full(c, "#2b2350")
    c.glow(400, 200, 300, "#ffcf70", .7)
    c.rrect(290, 40, 510, 330, GOLD, r=8, **F)
    c.poly(rect_pts(306, 56, 494, 314), "#7a2f3a", **F)
    robot(c, 400, 290, 180, "#ffd36b", arm=1)
    stars(c, 400, 80, 3, 12, 28)
    for i, (n, x, l, r) in enumerate((("leo", 90, "cheer", "cheer"), ("cy", 200, "clap", "clap"), ("bo", 600, "clap", "clap"), ("eva", 710, "cheer", "cheer"))):
        who(c, n, x, 575, 330, l, r, "love", look=(400 - x) / 330, top=RED)
    who(c, "max", 330, 590, 300, "cheer", "cheer", "love", look=.2, top=RED, legs="kneel")
    who(c, "kim", 480, 590, 300, "cheer", "cheer", "love", look=-.2, top=RED, legs="kneel")
    [heart(c, x, y, k) for x, y, k in ((240, 160, 22), (570, 140, 26), (200, 90, 14), (640, 90, 16))]


# credit = ghi nhận (công lao), cho là nhờ
@s("Part 7/2022/assets/vocabulary-credit.webp")
def _(c):
    stage(c, spot=400, audience=7)
    f = who(c, "hal", 290, 540, 380, "chest", (20, 4, "open"), "happy", look=.8, role="suit")
    g = who(c, "fay", 510, 540, 360, "cheek", (10, 6, "grip"), "surprised", look=-.7, top=TEAL, skirt=TEAL)
    x, y = g["hands"][1]
    trophy(c, x + 6, y + 20, 110)
    say(c, 270, 90, 240, 84, (290, 150), "It was her!", size=36, ink=RED)
    [heart(c, a, b, k) for a, b, k in ((430, 180, 18), (580, 150, 22))]


# has repeatedly stated = đã nhiều lần tuyên bố
@s("Part 7/2022/assets/vocabulary-repeatedly-stated.webp")
def _(c):
    full(c, "#e9eef8", "#c3cade", 500)
    behind(c, "gus", 220, 420, 420, "front", "finger", "shout", look=.8, role="suit")
    lectern(c, 220, 590, 190, 190, NAVY)
    [mic(c, x, 400, 60, a) for x, a in ((170, 24), (270, -24))]
    for i in range(4):
        say(c, 480 + i * 62, 120 + i * 104, 210, 88, (300 + i * 30, 260 + i * 60), "FICTION!", size=40, ink=(RED, "#ee7a70", "#f29d95", "#f6bdb8")[i])
    c.text((720, 100), "x4", 60, color=NAVY)


# derive = bắt nguồn từ, có được từ
@s("Part 7/2022/assets/vocabulary-derive.webp")
def _(c):
    blob(c)
    with turn(c, 190, 280, -5):
        c.rrect(80, 120, 300, 440, "#f3e2bd", r=6, **F)
        [seg(c, 104, 190 + j * 80 + i * 11, 276, 190 + j * 80 + i * 11, "#c9ad78", 3) for j in range(3) for i in range(4)]
        [note(c, 130 + i * 48, 200 + j * 80 + (i % 2) * 10, 24, "#8d6a38") for j in range(3) for i in range(3)]
    c.text((180, 156), "1890", 34, color="#8d6a38", angle=5)
    curve(c, (320, 270), (470, 270), -70, ORANGE, 14, 40)
    c.rrect(500, 100, 740, 460, DARK, r=8, **F)
    c.poly(rect_pts(516, 116, 724, 390), "#3a3260", **F)
    note(c, 620, 250, 110, GOLD)
    moon(c, 560, 160, 18)
    [c.rrect(524 + i * 34, 408, 544 + i * 34, 426, "#565370", r=3, **F) for i in range(6)]
    stars(c, 620, 444, 5, 9, 24)
    who(c, "bo", 400, 580, 230, "point", "point", "happy", look=.3)


# break new ground = tạo bước đột phá, mở ra hướng mới
@s("Part 7/2022/assets/vocabulary-break-new-ground.webp")
def _(c):
    outdoor(c, 420, sun_=None, clouds=((110, 70, .8), (680, 60, .8)))
    c.poly(rect_pts(-5, 440, 805, 605), "#b9774a", **F)
    c.poly(rect_pts(-5, 420, 805, 446), GRASS, **F)
    [c.oval(x, y, 9, 6, "#9a5f38", **F) for x, y in ((60, 520), (150, 570), (250, 500), (620, 540), (720, 490), (760, 570))]
    c.shape([(420, 446), (440, 520), (520, 540), (600, 520), (622, 446)], "#7d4a2c", **F)
    c.shape(ellipse_pts(400, 436, 46, 24, 16), "#8d5a35", **F)
    c.shape(ellipse_pts(640, 436, 46, 24, 16), "#8d5a35", **F)
    c.glow(520, 330, 170, "#ffe08a", .9)
    bulb(c, 520, 330, 84)
    tag(c, 610, 60, "1st!", RED, 40, -8)
    f = who(c, "hal", 280, 436, 390, "hip", (14, 18, "grip"), "happy", look=.8, role="suit", hat_="hard")
    (a, b), (x, y) = f["hands"]
    c.tube([(x - 60, y - 70), (x + 62, y + 72)], 8, 8, WOOD, **F)
    c.poly([(x + 42, y + 62), (x + 78, y + 32), (x + 108, y + 84), (x + 88, y + 108)], STEEL, **F)
    hand(c, x, y, 4, 40, "grip", SKIN[1])
    who(c, "ivy", 726, 436, 320, "clap", "clap", "surprised", look=-.8, role="lady", hat_="hard")
    who(c, "jo", 100, 436, 330, "clap", "clap", "happy", look=.8, hat_="hard")


# transcend = vượt qua, vượt lên trên (giới hạn)
@s("Part 7/2022/assets/vocabulary-transcend.webp")
def _(c):
    full(c, SKY, "#a9d9a0", 520)
    [cloud(c, x, y, k) for x, y, k in ((120, 90, 1), (690, 110, 1.1), (560, 60, .7))]
    bricks(c, 330, 350, 470, 540)
    c.rrect(320, 336, 480, 360, tint("#c96a50", .15), r=4, **F)
    c.rrect(340, 410, 460, 474, WHITE, r=6, **F)
    c.text((400, 443), "LIMIT", 38, color=RED)
    f = who(c, "fay", 400, 306, 250, "cheer", "cheer", "laugh", look=.8, legs="run", lean=8, top=ORANGE)
    c.stroke([(70, 520), (150, 360), (280, 200)], ORANGE, w=9, smooth=True)
    leader(c, [(520, 190), (650, 330), (720, 490)], ORANGE, w=9, head=32)
    star(c, 560, 110, 24)
    star(c, 250, 90, 18)


# highly relevant = rất phù hợp, rất liên quan
@s("Part 7/2022/assets/vocabulary-highly-relevant.webp")
def _(c):
    blob(c)
    for x, col in ((230, BLUE), (570, GREEN)):
        c.rrect(x - 130, 90, x + 130, 440, WHITE, r=16, **F)
        c.stroke(rr(x - 130, 90, x + 130, 440, 16), col, w=6, closed=True)
    c.text((230, 130), "JOB", 40, color=NAVY)
    hat_ = None
    c.oval(230, 230, 60, 60, "#dcebfa", **F)
    c.poly(rect_pts(204, 232, 256, 262), WHITE, **F)
    [c.oval(x, y, 24, 22, WHITE, **F) for x, y in ((208, 218), (230, 206), (252, 218))]
    bust(c, "max", 570, 200, 66, "happy", "#d6f1df", hat_="chef")
    for i in range(3):
        [tick(c, x - 80, 324 + i * 38, 26) for x in (230, 570)]
        [seg(c, x - 50, 324 + i * 38, x + 80 - i * 20, 324 + i * 38, GREY, 9) for x in (230, 570)]
    c.oval(400, 270, 58, 58, GREEN, **F)
    c.text((400, 272), "98%", 42, color=WHITE)
    target(c, 400, 510, 50)


# all the more = càng ... hơn (vì lý do đó)
@s("Part 7/2022/assets/vocabulary-all-the-more.webp")
def _(c):
    blob(c, "#fff3d6")
    ground(c, 400, 574, 330)
    trophy(c, 400, 350, 300)
    f = who(c, "kid", 400, 566, 240, "cheer", "cheer", "laugh", look=0)
    coin(c, 140, 500, 26)
    c.text((140, 556), "$10", 40, color=STEEL)
    [leader(c, [(190, 440), (250, 380)], ORANGE, w=9, head=28)]
    who(c, "di", 650, 566, 330, "cheek", "cheek", "surprised", look=-.8)
    c.text((560, 110), "!", 60, color=RED)
    c.text((610, 98), "!", 84, color=RED)
    c.text((664, 84), "!", 108, color=RED)


# break box office records = phá kỷ lục phòng vé
@s("Part 7/2022/assets/vocabulary-box-office-records.webp")
def _(c):
    full(c, "#25306b")
    c.poly([(420, 605), (420, 170), (580, 170), (580, 605)], GOLD, **F)
    [c.poly([(500, 160), (500 + 260 * math.cos(math.radians(a)), 160 + 200 * math.sin(math.radians(a))), (500 + 260 * math.cos(math.radians(a + 10)), 160 + 200 * math.sin(math.radians(a + 10)))], "#ffcf6a", **F) for a in range(180, 361, 24)]
    c.poly([(400, 180), (500, 50), (600, 180)], GOLD, **F)
    [c.rrect(x, 230, x + w, 246, WHITE, r=3, **F) for x, w in ((60, 340), (600, 160))]
    [c.poly([(x, y), (x + 26, y - 10), (x + 18, y + 14)], WHITE, **F) for x, y in ((390, 210), (610, 200), (370, 270), (640, 280))]
    c.text((180, 206), "OLD BEST", 38, color=WHITE)
    clapper(c, 500, 330, 110, -6)
    [ticket(c, x, y, 90, a) for x, y, a in ((150, 340, -14), (270, 420, 10), (700, 380, 16))]
    [c.rrect(x, 605 - h, x + 60, 605, "#4b5aa0", r=4, **F) for x, h in ((60, 150), (150, 190), (240, 120), (640, 170), (720, 140))]
    crowd(c, 612, 9, 90, 5, up=(1, 3, 6, 8))


# pioneer = người tiên phong, người đi đầu
@s("Part 7/2022/assets/vocabulary-pioneer.webp")
def _(c):
    full(c, SKY, "#eef4fb", 420)
    mountain(c, 640, 430, 420, 250, "#9aa8cf")
    c.shape([(-20, 605), (-20, 540), (300, 470), (560, 420), (820, 400), (820, 605)], "#ffffff", **F)
    c.stroke([(560, 430), (420, 470), (250, 510), (60, 570)], "#c9d6ea", w=22, smooth=True)
    [c.oval(540 - i * 52, 440 + i * 14 + (i % 2) * 12, 9, 6, "#9fb0cf", **F) for i in range(9)]
    f = who(c, "eva", 600, 440, 330, "hip", (13, -8, "grip"), "happy", look=.7, top=RED)
    x, y = f["hands"][1]
    flag(c, x, y + 130, 230, ORANGE)
    for i, (n, x, h) in enumerate((("jo", 300, 180), ("di", 200, 160), ("max", 110, 140))):
        who(c, n, x, 505 + i * 22, h, "down", "wave", "happy", look=.8, legs="walk")


# grooming kit = bộ dụng cụ chải chuốt
@s("Part 7/2022/assets/vocabulary-grooming-kit.webp")
def _(c):
    blob(c, "#fdeef3")
    c.rrect(330, 210, 740, 540, "#7a4fb8", r=24, **F)
    c.rrect(350, 230, 720, 520, "#9a72d1", r=18, **F)
    seg(c, 535, 230, 535, 520, "#7a4fb8", 6)
    comb(c, 440, 290, 140, 0, YELLOW)
    scissors(c, 440, 380, 140, 0, RED)
    c.rrect(380, 440, 500, 470, TEAL, r=8, **F)
    [seg(c, 390 + i * 11, 470, 390 + i * 11, 496, WHITE, 4) for i in range(10)]
    bottle(c, 590, 500, 190, GREEN, WHITE)
    c.oval(680, 330, 34, 44, PINK, **F)
    [seg(c, 660 + i * 13, 310, 660 + i * 13, 350, WHITE, 4) for i in range(4)]
    seg(c, 680, 370, 680, 490, PINK, 16)
    dog(c, 190, 550, 260, "#d99a5b")
    [sparkle(c, x, y, 22) for x, y in ((90, 230), (290, 150), (60, 380))]


# what it was = nó là cái gì
@s("Part 7/2022/assets/vocabulary-what-it-was.webp")
def _(c):
    blob(c)
    box(c, 560, 566, 260, 130, open_=True)
    f = who(c, "an", 230, 566, 430, "head", (22, -4, "open", -20), "confused", look=.9)
    x, y = f["hands"][1]
    X, Y = 520, 270
    c.rrect(X - 70, Y - 40, X + 70, Y + 50, TEAL, r=20, **F)
    c.oval(X - 30, Y + 4, 22, 22, "#141a40", **F)
    c.oval(X - 30, Y + 4, 11, 11, "#62e08a", **F)
    [c.oval(X + 24 + i * 22, Y - 10, 8, 8, col, **F) for i, col in enumerate((RED, YELLOW))]
    c.stroke([(X + 14, Y + 26), (X + 30, Y + 16), (X + 46, Y + 28), (X + 60, Y + 14)], WHITE, w=5, smooth=True)
    [(c.stroke([(X + k * 30, Y - 40), (X + k * 50, Y - 70), (X + k * 36, Y - 100)], DARK, w=6, smooth=True), c.oval(X + k * 36, Y - 104, 11, 11, ORANGE, **F)) for k in (-1, 1)]
    [c.tube([(X + k * 40, Y + 50), (X + k * 56, Y + 90)], 9, 7, DARK, **F) for k in (-1, 0, 1)]
    marks(c, X, Y, -90, 130, 160, 5, 26, ORANGE, 7)
    qm(c, 704, 110, 100, RED, 12)
    qm(c, 380, 110, 70, RED, -12)


# Unlikely = khó xảy ra, không chắc
@s("Part 7/2022/assets/vocabulary-unlikely.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((120, 80, .9), (420, 60, .7)))
    c.stroke([(-10, 520), (810, 520)], "#e9d9b4", w=60)
    snail(c, 190, 530, 210, ORANGE)
    box(c, 170, 440, 80, 64, label=None)
    box(c, 180, 376, 56, 46, "#c98a4e")
    flag(c, 740, 520, 180, RED, -1)
    cal(c, 640, 200, 210, 190, {4: "o"}, title="FRIDAY", cols=5, rows=4)
    c.rrect(260, 200, 480, 280, WHITE, r=16, **F)
    progress(c, 280, 258, 460, .05, 18, RED)
    c.text((370, 222), "5%", 44, color=RED)
    [seg(c, 330 + i * 60, 520, 356 + i * 60, 520, "#c9b27c", 5) for i in range(6)]


# Upkeep Fee = phí bảo trì
@s("Part 7/2022/assets/vocabulary-upkeep-fee.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((90, 70, .8), (420, 50, .6)))
    tower(c, 300, 540, 260, 420, "#fbe3bd", 5, 6, roof=RED)
    f = who(c, "max", 110, 585, 330, "hip", (15, 2, "grip"), "happy", look=.8, role="worker")
    x, y = f["hands"][1]
    brush(c, x + 75, y - 68, 90, 140, BLUE)
    f = who(c, "nan", 480, 585, 310, "hip", (10, 8, "grip"), "smile", look=-.7, role="cleaner")
    x, y = f["hands"][1]
    broom(c, x, 585, 230, 0)
    c.rrect(560, 90, 770, 370, WHITE, r=8, **F)
    c.stroke(rr(560, 90, 770, 370, 8), LINE, w=3, closed=True)
    c.text((665, 128), "MONTHLY", 34, color=NAVY)
    wrench(c, 610, 200, 60, -45)
    c.text((700, 186), "$20", 32, color=NAVY)
    broom(c, 612, 272, 66, 12)
    c.text((700, 246), "$30", 32, color=NAVY)
    seg(c, 580, 290, 750, 290, NAVY, 5)
    c.text((665, 330), "$50", 56, color=RED)
    wcan(c, 660, 560, 36, GREEN)
    plant(c, 740, 575, 120)


# extra charge = phụ phí
@s("Part 7/2022/assets/vocabulary-extra-charge.webp")
def _(c):
    blob(c)
    c.rrect(230, 40, 570, 520, WHITE, r=8, **F)
    c.stroke(rr(230, 40, 570, 520, 8), LINE, w=3, closed=True)
    c.text((400, 86), "HOTEL", 44, color=NAVY)
    [c.text((262, 160 + i * 60), a, 32, color=NAVY, anchor="lm") for i, a in enumerate(("Room", "Breakfast"))]
    [c.text((540, 160 + i * 60), a, 32, color=NAVY, anchor="rm") for i, a in enumerate(("$120", "$15"))]
    c.rrect(216, 266, 584, 346, "#ffe0dc", r=14, **F)
    c.stroke(rr(216, 266, 584, 346, 14), RED, w=6, closed=True)
    clock_(c, 262, 306, 26, 2, 0)
    c.text((310, 307), "2 PM", 34, color=RED, anchor="lm")
    c.text((556, 307), "+ $30", 46, color=RED, anchor="rm")
    seg(c, 258, 384, 542, 384, NAVY, 5)
    c.text((262, 440), "TOTAL", 40, color=NAVY, anchor="lm")
    c.text((540, 440), "$165", 48, color=NAVY, anchor="rm")
    f = who(c, "leo", 120, 580, 390, "head", "point", "surprised", look=.9)
    who(c, "ivy", 690, 580, 380, "point", "hip", "smile", look=-.9, role="lady")


# discrepancy = sự chênh lệch, sự không khớp
@s("Part 7/2022/assets/vocabulary-discrepancy.webp")
def _(c):
    blob(c)
    [(c.rrect(x - 120, 70, x + 120, 380, WHITE, r=8, **F), c.stroke(rr(x - 120, 70, x + 120, 380, 8), LINE, w=3, closed=True)) for x in (210, 590)]
    c.text((210, 112), "INVOICE", 36, color=NAVY)
    c.text((590, 112), "PAID", 36, color=NAVY)
    [seg(c, x - 90, 160 + i * 32, x + 80 - i * 30, 160 + i * 32, GREY, 9) for x in (210, 590) for i in range(3)]
    c.text((210, 312), "$500", 64, color=NAVY)
    c.text((590, 312), "$450", 64, color=RED)
    ring(c, 590, 312, 100, 44, RED, 7)
    c.oval(400, 230, 56, 56, RED, **F)
    c.text((400, 230), "≠", 80, color=WHITE)
    f = who(c, "gus", 400, 590, 280, "chin", (17, -6, "grip"), "confused", look=.6)
    x, y = f["hands"][1]
    mag(c, x + 34, y - 36, 34, 135)


# on a routine basis = một cách thường xuyên, định kỳ
@s("Part 7/2022/assets/vocabulary-routine-basis.webp")
def _(c):
    full(c, "#e6f3f4", "#cfe0e6", 490)
    c.rrect(300, 210, 480, 560, "#9db4e0", r=12, **F)
    c.rrect(286, 540, 494, 572, NAVY, r=6, **F)
    c.rrect(322, 236, 458, 320, "#26305c", r=8, **F)
    c.stroke([(334, 284), (358, 284), (372, 254), (392, 308), (406, 284), (446, 284)], "#62e08a", w=6, smooth=False)
    cog(c, 356, 400, 44, ORANGE)
    c.oval(356, 400, 14, 14, WHITE, **F)
    cog(c, 424, 442, 30, STEEL, a0=12)
    c.oval(424, 442, 10, 10, WHITE, **F)
    [c.oval(340 + i * 32, 510, 10, 10, col, **F) for i, col in enumerate((GREEN, YELLOW, RED, BLUE))]
    f = who(c, "jo", 150, 585, 420, (10, 4, "grip"), (24, -2, "point"), "happy", look=.8, role="mechanic")
    x, y = f["hands"][0]
    clipb(c, x, y, 80, 104, -6, 3, "vvv")
    c.stroke(ellipse_pts(650, 270, 112, 112, 60, -70, 262), GREEN, w=13)
    c.poly([(674, 128), (726, 158), (666, 192)], GREEN, **F)
    [(c.rrect(650 + 112 * math.cos(a) - 36, 270 + 112 * math.sin(a) - 25, 650 + 112 * math.cos(a) + 36, 270 + 112 * math.sin(a) + 25, WHITE, r=8, **F), c.text((650 + 112 * math.cos(a), 270 + 112 * math.sin(a)), t, 27, color=NAVY)) for a, t in ((0, "MAR"), (math.pi / 2, "JUN"), (math.pi, "SEP"), (-math.pi / 2, "DEC"))]
    okc(c, 650, 270, 42)


# Consequently = do đó, vì vậy
# Consequently = do đó, vì vậy
@s("Part 7/2022/assets/vocabulary-consequently.webp", "Part 7/2024/assets/vocabulary-consequently.webp")
def _(c):
    full(c, "#fff3dc", "#d9b48c", 480)
    def dom(x, a, col, icon):
        with turn(c, x, 540, a):
            c.rrect(x - 60, 300, x + 60, 540, col, r=14, **F)
            c.oval(x, 420, 46, 46, WHITE, **F)
        t = math.radians(a)
        X, Y = x + 120 * math.sin(t), 540 - 120 * math.cos(t)
        icon(X, Y)
    dom(150, 34, BLUE, lambda x, y: (cloud(c, x, y - 8, .4, "#74829f"), bolt(c, x, y + 20, 30)))
    dom(330, 24, ORANGE, lambda x, y: plane(c, x, y, 76, 0))
    dom(500, 14, GREEN, lambda x, y: clock_(c, x, y, 34, 11, 0))
    dom(680, 0, RED, lambda x, y: (door(c, x, y + 34, 38, 62, BROWN), xmark(c, x, y, 40)))
    curve(c, (90, 220), (650, 230), -110, NAVY, 11, 34)
    hand(c, 50, 330, 11, 10, "point", SKIN[0], -1)
    c.tube([(-40, 300), (20, 322)], 40, 30, TEAL, **F)


# Opening remarks = phát biểu khai mạc
@s("Part 7/2022/assets/vocabulary-opening-remarks.webp")
def _(c):
    full(c, "#efe6f7", "#b9a3c9", 480)
    c.rrect(180, 30, 620, 110, PURPLE, r=12, **F)
    c.text((400, 72), "WELCOME!", 60, color=WHITE)
    behind(c, "nan", 400, 390, 360, "upopen", "upopen", "happy", role="lady", jacket=RED, look=0)
    lectern(c, 400, 570, 180, 190, NAVY)
    [plant(c, x, 520, 170) for x in (120, 680)]
    clock_(c, 700, 170, 50, 9, 0)
    crowd(c, 612, 9, 110, 5)


# homelessness = tình trạng vô gia cư
@s("Part 7/2022/assets/vocabulary-homelessness.webp")
def _(c):
    full(c, "#c3cde2", "#9aa3b9", 440)
    bricks(c, -5, 150, 805, 440, "#a08a94", 30, 66)
    rain(c, 500, 790, 20, 140, 10)
    lamppost(c, 720, 470, 330)
    c.poly([(120, 560), (440, 560), (410, 530), (150, 530)], "#c9a873", **F)
    f = who(c, "pop", 270, 575, 330, "chest", "down", "sad", look=.6, legs="sit", top="#8a806f", hat_=None)
    c.shape([(170, 575), (180, 430), (230, 390), (320, 390), (360, 430), (380, 575)], "#7d84a8", **F)
    dog(c, 420, 578, 90, "#a8825e", d=-1)
    f = who(c, "eva", 590, 585, 380, (20, 6, "grip"), "hip", "smile", look=-.9, top=ORANGE)
    x, y = f["hands"][0]
    bowl(c, x - 16, y + 14, 80, BLUE, ORANGE)
    steam(c, x - 16, y - 30, 30)
    heart(c, 500, 230, 26)
    cup(c, 130, 575, 0.1)


# counseling = tư vấn, tham vấn (tâm lý)
@s("Part 7/2022/assets/vocabulary-counseling.webp")
def _(c):
    room(c, "#e6f1ee", "#c9b48a")
    plant(c, 72, 560, 170)
    frame(c, 400, 130, 130, 90, WOOD)
    c.rrect(110, 300, 290, 560, TEAL, r=36, **F)
    c.rrect(500, 300, 700, 560, ORANGE, r=36, **F)
    f = who(c, "ivy", 200, 590, 420, (13, 12, "grip"), "down", "smile", look=.9, legs="sit", glasses=True)
    x, y = f["hands"][0]
    clipb(c, x, y - 4, 70, 90, -6, 3)
    who(c, "leo", 600, 590, 430, "cheek", "shrug", "sad", look=-.9, legs="sit")
    thought(c, 660, 90, 190, 130, (610, 190))
    tangle(c, 660, 88, 44, RED, 6, 4)
    say(c, 230, 90, 180, 100, (210, 190))
    c.stroke([(170, 90), (200, 76), (230, 90), (260, 104), (290, 90)], GREEN, w=9, smooth=True)


# Corporate and private donations = khoản đóng góp của doanh nghiệp và cá nhân
@s("Part 7/2022/assets/vocabulary-donations.webp")
def _(c):
    blob(c, "#fdeef3")
    ground(c, 400, 574, 370)
    c.rrect(300, 350, 500, 566, RED, r=10, **F)
    c.rrect(286, 330, 514, 362, tint(RED, .16), r=8, **F)
    c.rrect(350, 340, 450, 350, DARK, r=4, **F)
    heart(c, 400, 460, 56, WHITE)
    tower(c, 120, 566, 160, 340, BLUE, 4, 6)
    f = None
    curve(c, (200, 230), (370, 300), -80, BLUE, 10, 30)
    bill(c, 290, 180, 110, -10)
    bill(c, 300, 210, 110, 10)
    f = who(c, "fay", 600, 566, 380, (22, -2, "grip"), "down", "happy", look=-.9)
    x, y = f["hands"][0]
    coin(c, x - 8, y - 22, 24)
    who(c, "girl", 710, 566, 260, (16, 2, "grip"), "wave", "happy", look=-.9)
    coin(c, 430, 290, 20)


# tendency = xu hướng, khuynh hướng
@s("Part 7/2022/assets/vocabulary-tendency.webp")
def _(c):
    blob(c)
    board(c, 60, 70, 500, 400)
    for i, (v, t) in enumerate(((.3, "AUG"), (.34, "SEP"), (.38, "OCT"), (.62, "NOV"), (.95, "DEC"))):
        c.rrect(90 + i * 80, 350 - v * 240, 146 + i * 80, 350, RED if i > 2 else "#b9c6de", r=5, **F)
        c.text((118 + i * 80, 374), t, 24, color=NAVY)
    ground(c, 640, 574, 130)
    f = who(c, "kim", 640, 566, 430, "low", "low", "laugh", look=-.4, hat_=None)
    [bag(c, x + d, y + 92 + q, 70, 74, col) for (x, y), k in zip(f["hands"], (-1, 1)) for d, q, col in ((k * 14, 10, RED if k < 0 else GREEN), (k * -8, 0, YELLOW if k < 0 else PURPLE))]
    gift(c, 90, 560, 70, RED)
    gift(c, 170, 560, 60, GREEN, WHITE)
    leader(c, [(110, 250), (260, 230), (380, 130)], ORANGE, w=9, head=28)


# stand-up routine = tiết mục hài độc thoại
@s("Part 7/2022/assets/vocabulary-stand-up-routine.webp")
def _(c):
    full(c, "#a8574a")
    bricks(c, -5, -5, 805, 500, "#b9604f")
    c.poly([(330, -5), (470, -5), (620, 540), (180, 540)], "#d98a74", **F)
    c.poly(rect_pts(-5, 500, 805, 605), "#5e3a32", **F)
    stool(c, 240, 540, 70, 120, WOOD)
    glass(c, 240, 420, 46, .7, "#9fd0ee")
    f = who(c, "bo", 420, 545, 400, "upopen", (6, -1, "grip"), "laugh", look=-.3, jacket=NAVY, top="#f3f6fc")
    x, y = f["hands"][1]
    mic(c, x - 4, y - 22, 66, -16)
    [c.text(p, "HA!", k, color=YELLOW, angle=a) for p, k, a in (((110, 160), 56, 14), ((680, 130), 66, -12), ((640, 300), 48, 8), ((110, 330), 44, -8))]
    crowd(c, 612, 8, 110, 5, up=(1, 5))


# regular-sized = cỡ thông thường, cỡ vừa
@s("Part 7/2022/assets/vocabulary-regular-sized.webp")
def _(c):
    full(c, "#fff1dc")
    c.poly(rect_pts(-5, 480, 805, 605), WOOD, **F)
    [cup(c, x, 490, h, col) for x, h, col in ((180, 150, "#c9cfdf"), (390, 220, RED), (630, 300, "#c9cfdf"))]
    ring(c, 390, 380, 110, 140, ORANGE, 9)
    [c.text((x, 545), t, 50, color=WHITE) for x, t in ((180, "S"), (390, "M"), (630, "L"))]
    okc(c, 480, 250, 32)


# double-sized = có kích thước gấp đôi
@s("Part 7/2022/assets/vocabulary-double-sized.webp")
def _(c):
    full(c, "#e4f1fb")
    c.poly(rect_pts(-5, 500, 805, 605), "#9db4e0", **F)
    cup(c, 210, 510, 190, RED)
    cup(c, 540, 510, 400, RED)
    leader(c, [(380, 506), (380, 116)], ORANGE, w=11, head=34)
    leader(c, [(100, 506), (100, 324)], ORANGE, w=11, head=34)
    burst(c, 700, 120, 66, "x2", RED, size=60)


# Department of Planning = sở/phòng quy hoạch; phòng kế hoạch
@s("Part 7/2022/assets/vocabulary-planning.webp")
def _(c):
    room(c, "#eef0f8")
    mapp(c, 230, 160, 300, 200, 0, pins=((.3, -.1), (-.2, .2)))
    c.rrect(470, 60, 760, 260, "#3f6fb5", r=6, **F)
    [c.stroke(p, WHITE, w=4) for p in ([(500, 230), (500, 130), (570, 90), (640, 130), (640, 230), (500, 230)], [(670, 230), (670, 100), (730, 100), (730, 230), (670, 230)], [(540, 230), (540, 180), (580, 180), (580, 230)])]
    behind(c, "gus", 150, 420, 360, "chin", "down", "think", look=.8, hat_="hard")
    behind(c, "eva", 400, 420, 350, (14, 8, "point"), (14, 8, "point"), "smile", look=.2, jacket=NAVY)
    behind(c, "jo", 660, 420, 360, (20, 8, "point"), "hip", "happy", look=-.8)
    desk(c, 40, 420, 760, WOOD)
    [tower(c, x, 420, w, h, col, 2, 3, door_=False) for x, w, h, col in ((250, 34, 70, BLUE), (296, 30, 100, TEAL), (500, 34, 84, ORANGE), (548, 30, 56, PURPLE))]
    [bush_tree(c, x, 420, 40) for x in (330, 470, 584)]


# around the clock = suốt 24 giờ, không ngừng nghỉ ngày đêm
@s("Part 7/2022/assets/vocabulary-clock.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 400, 605), "#ffe6b0", **F)
    c.poly(rect_pts(400, -5, 805, 605), "#2f3a73", **F)
    sun(c, 110, 110, 44)
    moon(c, 700, 100, 40)
    [c.oval(x, y, 3, 3, "#fff4cf", **F) for x, y in ((640, 60), (760, 160), (720, 220), (650, 190), (500, 50))]
    clock_(c, 400, 190, 130, 12, 0)
    c.text((400, 240), "24h", 44, color=RED)
    c.stroke(ellipse_pts(400, 190, 160, 160, 50, 200, 340), ORANGE, w=10)
    leader(c, [(543, 118), (556, 150)], ORANGE, w=10, head=30)
    behind(c, "ivy", 190, 450, 320, "cheek", "front", "happy", look=.4, hat_="headset")
    behind(c, "bo", 610, 450, 330, "front", "cheek", "smile", look=-.4, hat_="headset")
    desk(c, 30, 450, 770, "#7d84c9")
    laptop(c, 300, 450, 110, back=True)
    laptop(c, 500, 450, 110, back=True)


# join forces with = hợp lực với, bắt tay với, liên kết với
@s("Part 7/2022/assets/vocabulary-joinforces.webp")
def _(c):
    outdoor(c, 450, sun_=None, clouds=((110, 70, .8), (700, 70, .8)))
    shop(c, 400, 520, 320, 380, "#fbe3bd", "FARM CAFE", GREEN)
    f = who(c, "max", 215, 585, 420, "wave", (29, 3, "open"), "happy", look=.9, role="chef")
    g = who(c, "nan", 585, 585, 410, (29, 1, "open"), "wave", "happy", look=-.9, role="farmer")
    c.oval(400, (f["hands"][1][1] + g["hands"][0][1]) / 2, 26, 21, SKIN[0], **F)
    bread(c, 70, 580, 110)
    [apple(c, x, y, 20, col) for x, y, col in ((700, 566, RED), (742, 566, GREEN), (721, 536, RED))]


# formally = một cách chính thức
@s("Part 7/2022/assets/vocabulary-formally.webp")
def _(c):
    full(c, "#eef0f8", "#8e3a45", 500)
    [c.rrect(x, 0, x + 70, 500, "#7a4fb8", r=2, **F) for x in (0, 730)]
    frame(c, 400, 100, 200, 120, GOLD, "hills")
    f = who(c, "gus", 210, 580, 410, "chest", (24, 2, "open", -10), "smile", look=.9, role="suit")
    g = who(c, "hal", 440, 580, 410, "chest", "down", "smile", look=.2, role="suit", jacket=DARK)
    f = who(c, "ivy", 640, 580, 390, (16, 6, "grip"), (0, 12, "grip"), "happy", look=-.9, role="lady", jacket=NAVY)
    x, y = f["hands"][0]
    cert(c, x - 6, y - 10, 90, 0)
    [flower(c, 330 + i * 14, 0, 1, RED) for i in range(1)]


# assume the role of = đảm nhận vai trò
@s("Part 7/2022/assets/vocabulary-assume.webp")
def _(c):
    full(c, "#e9f0fa", "#c3cade", 500)
    f = who(c, "gus", 200, 580, 420, "down", (22, -8, "grip"), "happy", look=.9, role="suit")
    x, y = f["hands"][1]
    c.oval(x + 26, y + 10, 50, 10, NAVY, **F)
    c.shape([(x - 20, y + 6), (x - 26, y - 26), (x + 26, y - 40), (x + 78, y - 26), (x + 72, y + 6)], WHITE, **F)
    c.poly(rect_pts(x - 20, y - 4, x + 72, y + 10), NAVY, **F)
    star(c, x + 26, y + 2, 10)
    behind(c, "cy", 560, 430, 420, (13, -8, "open"), "chest", "happy", look=-.6, role="lady", jacket=RED)
    desk(c, 420, 430, 780)
    c.rrect(500, 480, 700, 540, GOLD, r=6, **F)
    c.text((600, 511), "DIRECTOR", 34, color=NAVY)
    leader(c, [(400, 130), (500, 150)], ORANGE, w=11, head=32)


# enterprising = dám nghĩ dám làm
@s("Part 7/2022/assets/vocabulary-enterprising.webp")
def _(c):
    outdoor(c, 430, sun_=(700, 80), clouds=((420, 60, .7),))
    hall(c, 180, 450, 300, sign="CAMPUS")
    road(c, 500)
    ride(c, "fay", 440, 565, 320, "scooter", RED, top=TEAL)
    speed(c, 180, 440, 3, 70, 30)
    [c.oval(x, y, 34, 34, WHITE, **F) for x, y in ((610, 200), (690, 260), (600, 300))]
    burger(c, 610, 218, 46)
    mug(c, 688, 276, 34, RED)
    pizza(c, 600, 300, 24)
    bulb(c, 520, 110, 36)


# excess = sự vượt quá, phần dư thừa
@s("Part 7/2022/assets/vocabulary-excess.webp")
def _(c):
    full(c, "#e9f0fa", "#c3cade", 480)
    f = who(c, "di", 170, 580, 410, "head", (18, 4, "open"), "worried", look=.9)
    drops(c, f, -1)
    c.rrect(300, 500, 560, 550, STEEL, r=8, **F)
    c.rrect(320, 488, 540, 506, DARK, r=4, **F)
    c.rrect(336, 330, 524, 488, ORANGE, r=16, **F)
    [seg(c, x, 330, x, 488, tint(ORANGE, .15), 6) for x in (384, 430, 476)]
    [c.shape(p, col, **F) for p, col in (([(340, 340), (320, 300), (360, 270), (400, 310), (410, 340)], RED), ([(400, 340), (410, 280), (460, 270), (470, 320), (460, 340)], BLUE), ([(456, 340), (480, 290), (530, 290), (540, 330), (520, 344)], GREEN))]
    c.stroke([(350, 370), (300, 400), (310, 440)], PURPLE, w=16, smooth=True)
    c.rrect(590, 380, 760, 470, "#141a40", r=10, **F)
    c.text((675, 426), "31 kg", 46, color="#ff6b5c")
    seg(c, 675, 470, 675, 550, STEEL, 14)
    c.rrect(600, 270, 750, 340, WHITE, r=10, **F)
    c.text((675, 306), "MAX 23", 34, color=NAVY)
    c.text((430, 210), "+8", 80, color=RED)


# involve someone in = cho... tham gia vào
@s("Part 7/2022/assets/vocabulary-involve.webp")
def _(c):
    blob(c)
    S = 100
    [puzzle(c, 330 + i * S, 190 + j * S, S, (BLUE, GREEN, ORANGE, PURPLE)[i + 2 * j], (0, 1 if i == 0 else 0, 1 if j == 0 else 0, 0)) for j in (1, 0) for i in (1, 0) if (i, j) != (1, 1)]
    c.stroke(rect_pts(380, 240, 480, 340), "#b9c6de", w=5, closed=True)
    ground(c, 400, 574, 360)
    who(c, "gus", 130, 566, 400, "hip", (22, -4, "open"), "happy", look=.9, role="suit")
    who(c, "di", 250, 575, 330, "down", (13, 6, "open"), "smile", look=.8)
    f = who(c, "bo", 660, 566, 400, (22, 4, "grip"), "down", "happy", look=-.9)
    x, y = f["hands"][0]
    puzzle(c, x - 16, y - 12, 80, PURPLE, (0, 0, 0, 0))
    curve(c, (x - 60, y - 40), (470, 250), 30, ORANGE, 9, 28)
    who(c, "eva", 400, 590, 220, "wave", "wave", "happy")


# as such = với tư cách đó, vì thế là
@s("Part 7/2022/assets/vocabulary-assuch.webp")
def _(c):
    blob(c)
    ground(c, 190, 574, 130)
    f = who(c, "leo", 190, 566, 420, "down", "wave", "smile", look=.5, lanyard=RED)
    burst(c, 110, 130, 60, "NEW", ORANGE)
    leader(c, [(320, 300), (410, 300)], NAVY, w=16, head=44)
    c.rrect(440, 110, 770, 540, WHITE, r=20, **F)
    c.stroke(rr(440, 110, 770, 540, 20), BLUE, w=6, closed=True)
    board(c, 470, 140, 740, 280, "#e4f5ea", GREEN)
    c.text((605, 210), "TRAINING", 44, color=GREEN)
    behind(c, "ivy", 530, 450, 230, "front", (16, 0, "point"), "happy", look=.8, role="lady")
    behind(c, "leo", 680, 450, 220, "front", "front", "smile", look=-.8, lanyard=RED)
    desk(c, 460, 450, 750, by=530)
    openbook(c, 680, 446, 70)


# undertaking = công việc lớn, dự án, nhiệm vụ
@s("Part 7/2022/assets/vocabulary-undertaking.webp")
def _(c):
    full(c, SKY, "#d9c39a", 500)
    sun(c, 90, 90, 36)
    crane(c, 700, 520, 470, 260, d=-1)
    c.rrect(290, 506, 690, 526, "#a98f6a", r=4, **F)
    for j in range(5):
        [c.rrect(300 + i * 74, 440 - j * 66, 368 + i * 74, 500 - j * 66, "#f0b27a" if (i + j) % 3 else "#8fc4ea", r=3, **F) for i in range(5) if not (j == 4 and i > 1) and not (j == 3 and i > 3)]
    [seg(c, x, 120, x, 510, "#8b93ad", 6) for x in (290, 480, 676)]
    [seg(c, 284, y, 684, y, "#8b93ad", 6) for y in (180, 300, 420)]
    [who(c, n, x, y, 90, "down", "wave", "smile", role="worker") for n, x, y in (("jo", 340, 178), ("max", 590, 298), ("kim", 420, 298))]
    f = who(c, "eva", 130, 585, 300, "hip", (13, 8, "grip"), "surprised", look=.9, hat_="hard")
    x, y = f["hands"][1]
    c.rrect(x - 10, y - 34, x + 70, y + 24, "#3f6fb5", r=3, **F)
    c.stroke([(x + 8, y + 12), (x + 8, y - 10), (x + 30, y - 24), (x + 52, y - 10), (x + 52, y + 12), (x + 8, y + 12)], WHITE, w=3)


# entail = kéo theo, đòi hỏi, bao hàm
@s("Part 7/2022/assets/vocabulary-entail.webp")
def _(c):
    blob(c)
    case_(c, 170, 470, 220)
    pts = [(290, 380), (400, 330), (510, 380), (640, 330)]
    c.stroke([(230, 380), (300, 340), (420, 300), (560, 250), (720, 200)], NAVY, w=8, smooth=True)
    for x, y, col in ((330, 330, ORANGE), (470, 280, BLUE), (610, 236, GREEN), (730, 196, PURPLE)):
        c.oval(x, y, 56, 56, WHITE, **F)
        c.stroke(ellipse_pts(x, y, 56, 56, 40), col, w=6, closed=True)
    clock_(c, 330, 330, 34, 9, 0)
    plane(c, 470, 280, 84, -8)
    pile(c, 610, 262, 6, 60)
    phone(c, 730, 196, 60, 8)
    ground(c, 580, 574, 130)
    f = who(c, "an", 580, 566, 230, "head", "shrug", "surprised", look=-.6)


# grade of the produce = hạng chất lượng của nông sản
@s("Part 7/2022/assets/vocabulary-grade-of-the-produce.webp")
def _(c):
    room(c, "#fdf3e4", "#d9b48a", 440)
    c.rrect(20, 400, 780, 440, "#a86d48", r=6, **F)
    for i, (g_, col, p, n, cc) in enumerate((("A", RED, "$5", 4, GREEN), ("B", "#d9705c", "$3", 4, ORANGE), ("C", "#a8674a", "$1", 4, STEEL))):
        x = 140 + i * 260
        crate(c, x, 400, 200, col, 4)
        c.oval(x, 110, 58, 58, cc, **F)
        c.text((x, 113), g_, 80, color=WHITE)
        tag(c, x, 496, p, cc, 44)
        for j in range(3):
            apple(c, x - 58 + j * 58, 252 + (j % 2) * 0, 27 - i * 4, col)
        if i == 0:
            sparkles(c, [(x - 90, 190), (x + 84, 210)], GOLD, 18)
        if i == 2:
            [c.oval(x - 62 + j * 58, 256, 8, 6, "#5d3a2a", **F) for j in range(3)]
            [c.oval(x - 50 + j * 58, 246, 4, 4, "#5d3a2a", **F) for j in range(3)]
    f = None


# glossy color = màu bóng, màu láng bóng
@s("Part 7/2022/assets/vocabulary-glossy-color.webp")
def _(c):
    split(c, "#eceff5", "#fdeaf1")
    for X, ok in ((0, 0), (404, 1)):
        col = "#c98a96" if not ok else "#ee3f6b"
        c.poly([(X + 70, 130), (X + 330, 130), (X + 330, 480), (X + 70, 480)], col, **F)
        c.poly(rect_pts(X + 70, 130, X + 88, 480), tint(col, .2), **F)
        c.text((X + 210, 190), "TRAVEL", 52, color=WHITE if ok else "#ead9dc")
        m = c.mask(rect_pts(X + 88, 240, X + 330, 430), False)
        c.shape(None, "#8fd0f5" if ok else "#aab9c4", m=m, **F)
        c.poly([(X + 88, 430), (X + 180, 290), (X + 250, 390), (X + 280, 350), (X + 330, 430)], "#2f9e6e" if ok else "#8a9a8c", **F)
        c.oval(X + 284, 286, 24, 24, "#ffd23c" if ok else "#d9cba4", **F)
        if ok:
            for x0, w in ((X + 120, 46), (X + 190, 20)):
                c.shape(None, mix(col, WHITE, .62), m=ImageChops.multiply(c.mask([(x0 + 110, 130), (x0 + 110 + w, 130), (x0 - 40 + w, 480), (x0 - 40, 480)], False), c.mask(rect_pts(X + 70, 130, X + 330, 480), False)).point(lambda v: v // 2), **F)
            sparkles(c, [(X + 60, 130), (X + 338, 150), (X + 340, 470), (X + 210, 100)], GOLD, 28)
            okc(c, X + 200, 540, 34)
        else:
            c.text((X + 200, 540), "matte", 40, color="#7d84a0")


# modest = khiêm tốn
@s("Part 7/2022/assets/vocabulary-modest.webp")
def _(c):
    room(c, "#fdf3e4", "#e3bd92", 470)
    f = who(c, "hal", 330, 592, 430, "chest", (14, 2, "open"), "happy", look=.6, role="suit")
    u = f["u"]
    hx, hy = f["head"]
    [c.oval(hx + k * 4.6 * u, hy + 3 * u, 1.7 * u, 1.1 * u, "#f2a08c", **F) for k in (-.4, 1.2)]
    medal(c, 330, 380, 28, GOLD, "1")
    say(c, 200, 90, 330, 110, (300, 180), "It was teamwork!", size=36)
    [who(c, n, x, 592, h, "clap", "clap", "happy", look=-.8) for n, x, h in (("di", 500, 380), ("jo", 610, 400), ("eva", 720, 380))]
    [star(c, x, y, r) for x, y, r in ((520, 130, 22), (600, 90, 28), (690, 130, 22))]
    trophy(c, 110, 592, 150)


# edible = đồ ăn được, thực phẩm
@s("Part 7/2022/assets/vocabulary-edible.webp")
def _(c):
    split(c, "#e4f5ea", "#fdeae6", 520)
    okc(c, 260, 60, 38)
    noc(c, 660, 60, 38)
    desk(c, 20, 470, 500, WOOD, 595, None)
    c.oval(240, 462, 150, 20, "#c3d5ea", **F)
    bowl(c, 200, 470, 170, BLUE, None)
    [c.oval(x, y, r, r, col, **F) for x, y, r, col in ((150, 366, 30, "#7cc576"), (200, 352, 34, "#8fd08a"), (250, 368, 30, "#5fae5a"))]
    [(c.oval(x + 12 * math.cos(a * 1.256), y + 12 * math.sin(a * 1.256), 9, 9, col, **F)) for x, y, col in ((160, 344, PURPLE), (236, 340, PINK)) for a in range(5)]
    [c.oval(x, y, 7, 7, YELLOW, **F) for x, y in ((160, 344), (236, 340))]
    [c.oval(x, y, 10, 10, RED, **F) for x, y in ((198, 372), (268, 372))]
    apple(c, 60, 440, 26)
    carrot(c, 360, 440, 110, -10)
    f = who(c, "di", 440, 592, 400, (7, -13, "grip"), "down", "yum", look=-.7)
    x, y = f["hands"][0]
    [c.oval(x - 8 + 9 * math.cos(a * 1.256), y - 14 + 9 * math.sin(a * 1.256), 7, 7, PURPLE, **F) for a in range(5)]
    c.oval(x - 8, y - 14, 6, 6, YELLOW, **F)
    mushroom(c, 660, 250, 130, RED)
    battery(c, 660, 340, 110, 50, .8)
    c.shape([(590, 530), (610, 440), (680, 420), (740, 460), (744, 530)], "#8b93ad", **F)
    [c.oval(x, y, 9, 6, "#717a96", **F) for x, y in ((640, 490), (690, 470), (700, 510))]


# pollen = phấn hoa
@s("Part 7/2022/assets/vocabulary-pollen.webp")
def _(c):
    outdoor(c, 520, sun_=None, clouds=((690, 60, .7),))
    c.tube([(230, 600), (240, 380)], 20, 18, "#4f9e4f", **F)
    c.shape([(236, 520), (300, 470), (370, 470), (310, 530)], "#58b368", **F)
    [c.shape([(240 + 60 * math.cos(math.radians(a - 16)), 300 + 60 * math.sin(math.radians(a - 16))), (240 + 180 * math.cos(math.radians(a - 9)), 300 + 180 * math.sin(math.radians(a - 9))), (240 + 200 * math.cos(math.radians(a)), 300 + 200 * math.sin(math.radians(a))), (240 + 180 * math.cos(math.radians(a + 9)), 300 + 180 * math.sin(math.radians(a + 9))), (240 + 60 * math.cos(math.radians(a + 16)), 300 + 60 * math.sin(math.radians(a + 16)))], "#f7a8c4", **F) for a in range(0, 360, 36)]
    c.oval(240, 300, 82, 82, "#8d5a3c", **F)
    r = random.Random(3)
    [c.oval(240 + q * math.cos(t), 300 + q * math.sin(t), 8, 8, YELLOW, **F) for q, t in [(r.uniform(0, 74), r.uniform(0, 6.28)) for _ in range(60)]]
    [c.oval(x, y, z, z, YELLOW, **F) for x, y, z in [(330 + r.uniform(0, 190), 190 + r.uniform(-70, 120), r.uniform(4, 8)) for _ in range(34)]]
    bee(c, 470, 150, 90)
    [c.oval(x, y, 17, 17, YELLOW, **F) for x, y in ((446, 206), (486, 210))]
    ring(c, 660, 360, 108, 108, NAVY, 14)
    c.oval(660, 360, 102, 102, "#eaf4fd", **F)
    seg(c, 736, 438, 790, 494, NAVY, 26)
    [(c.oval(x, y, z, z, YELLOW, **F), [c.oval(x + z * .55 * math.cos(a), y + z * .55 * math.sin(a), z * .13, z * .13, "#d99a1f", **F) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.24)]) for x, y, z in ((630, 330, 38), (706, 350, 30), (660, 412, 34), (596, 396, 22))]
    curve(c, (500, 230), (556, 300), 14, ORANGE, 9, 26)


# full-spectrum lightbulb = bóng đèn quang phổ đầy đủ
@s("Part 7/2022/assets/vocabulary-lightbulb.webp")
def _(c):
    full(c, "#fdf6e4", "#d9a878", 470)
    c.glow(400, 210, 250, "#fff0b0", 1)
    [seg(c, 400 + 150 * math.cos(math.radians(a)), 200 + 150 * math.sin(math.radians(a)), 400 + 190 * math.cos(math.radians(a)), 200 + 190 * math.sin(math.radians(a)), YELLOW, 11) for a in range(-130, -10, 27)]
    c.oval(400, 190, 104, 104, WHITE, **F)
    c.stroke(ellipse_pts(400, 190, 104, 104, 60), "#e3e8f2", w=6, closed=True)
    c.poly([(350, 276), (450, 276), (436, 320), (364, 320)], WHITE, **F)
    [c.rrect(362, 320 + i * 17, 438, 334 + i * 17, STEEL, r=6, **F) for i in range(3)]
    c.stroke([(372, 270), (376, 200), (400, 230), (424, 200), (428, 270)], ORANGE, w=6, smooth=True)
    [c.poly(rect_pts(190 + i * 60, 400, 250 + i * 60, 460), col, **F) for i, col in enumerate(("#e8564a", "#f29a49", "#f6c945", "#4fb37a", "#4aa3e0", "#4a55b8", "#8a5fd0"))]
    c.rrect(178, 388, 622, 400, NAVY, r=4, **F)
    c.rrect(178, 460, 622, 472, NAVY, r=4, **F)
    sun(c, 110, 150, 48)
    c.text((226, 160), "=", 90, color=NAVY)
    f = None
    behind(c, "gus", 690, 540, 280, (7, 9, "grip"), (7, 9, "grip"), "happy", look=-.5)
    openbook(c, 690, 480, 120, RED)
    desk(c, 570, 540, 800, WOOD, 600, None)


# miniature = vật thu nhỏ, mô hình nhỏ
@s("Part 7/2022/assets/vocabulary-miniature.webp")
def _(c):
    room(c, "#eef4fb", "#d9c3a5", 500)
    c.rrect(40, 50, 230, 330, "#dff0fb", r=8, **F)
    c.stroke(rr(40, 50, 230, 330, 8), WOOD, w=9, closed=True)
    tower(c, 135, 322, 100, 220, "#8fa8d8", 4, 7)
    c.text((135, 370), "50 m", 38, color="#59607e")
    curve(c, (240, 180), (330, 270), -40, ORANGE, 12, 34)
    desk(c, 230, 440, 640, WHITE, 588, None)
    c.oval(430, 434, 180, 22, "#9bd18f", **F)
    [tower(c, x, 432, w, h, col, 3, r_) for x, w, h, col, r_ in ((330, 36, 92, BLUE, 5), (374, 30, 62, ORANGE, 3), (500, 36, 80, PURPLE, 4))]
    house(c, 430, 434, 50, "#fbe3bd", RED)
    [bush_tree(c, x, 436, 34) for x in (296, 462, 534)]
    car(c, 410, 446, 38, RED)
    c.stroke([(262, 438), (262, 330), (330, 280), (430, 266), (530, 280), (598, 330), (598, 438)], "#a9c6dd", w=7, smooth=True)
    seg(c, 570, 350, 570, 432, NAVY, 4)
    [seg(c, 561, y, 579, y, NAVY, 4) for y in (350, 432)]
    c.text((430, 510), "5 cm", 46, color=NAVY)
    c.stroke([(566, 392), (548, 392)], NAVY, w=3)
    f = who(c, "gus", 710, 592, 420, "point", "down", "surprised", look=-.8)
    g = None


# wander = đi lang thang, dạo bước
@s("Part 7/2022/assets/vocabulary-wander.webp")
def _(c):
    outdoor(c, 300, sun_=(720, 70), clouds=((120, 60, .8),))
    [house(c, x, 330, 130, w_, r_) for x, w_, r_ in ((90, "#fbe3bd", RED), (250, "#e4effb", BLUE), (560, "#fdeaf1", ORANGE), (710, "#e4f5ea", TEAL))]
    [bush_tree(c, x, y, h) for x, y, h in ((400, 330, 110), (40, 470, 110), (770, 470, 120))]
    [flower(c, x, y, 50, col) for x, y, col in ((150, 500, RED), (190, 520, YELLOW), (650, 480, PINK), (700, 540, PURPLE), (610, 560, YELLOW))]
    P = catmull([(40, 590), (190, 540), (230, 470), (90, 440), (110, 390), (300, 392), (330, 500), (410, 580), (560, 560), (590, 470), (490, 420), (560, 372), (700, 392), (830, 372)], closed=False, n=14)
    c.tube(P, 20, 20, "#f3ead2", **F)
    [c.oval(x, y, 6, 6, ORANGE, **F) for i, (x, y) in enumerate(P) if i % 3 == 0]
    f = who(c, "di", 400, 592, 370, "hip", (11, -5, "grip"), "happy", look=.8, legs="walk")
    x, y = f["hands"][1]
    camera(c, x + 8, y - 8, 56)
    note(c, 500, 170, 36, PURPLE)
    note(c, 300, 200, 28, PURPLE)


# ripe = (trái cây) đã chín tới, sẵn sàng để ăn
@s("Part 7/2022/assets/vocabulary-ripe.webp")
def _(c):
    c.poly(rect_pts(0, 0, 268, 600), "#eef2ea", **F)
    c.poly(rect_pts(268, 0, 534, 600), "#fff3b8", **F)
    c.poly(rect_pts(534, 0, 800, 600), "#ece6e0", **F)
    [seg(c, x, 0, x, 600, WHITE, 8) for x in (268, 534)]
    for x, col, tip, sp, m in ((134, "#8cc152", "#5f8f3a", 0, "sad"), (401, "#f9cf3c", "#7a5a34", 0, "yum"), (667, "#a5713e", "#4a3325", 14, "sad")):
        [banana(c, x + 6, 200 + i * 54, 220, -14 + i * 8, tint(col, .05 * (2 - i)), tip, sp) for i in range(3)]
    noc(c, 134, 90, 34)
    okc(c, 401, 80, 46)
    noc(c, 667, 90, 34)
    [emoji(c, x, 480, 58, m) for x, m in ((134, "sad"), (401, "smile"), (667, "sad"))]
    leader(c, [(236, 480), (300, 480)], ORANGE, w=11, head=32)
    leader(c, [(502, 480), (566, 480)], ORANGE, w=11, head=32)


# etch = khắc
@s("Part 7/2022/assets/vocabulary-etch.webp")
def _(c):
    full(c, "#e9edf5", "#b98a5e", 470)
    c.shape([(120, 100), (170, 66), (600, 66), (650, 100), (650, 500), (120, 500)], "#a9b0c4", smooth=False, **F)
    c.shape([(144, 116), (182, 90), (588, 90), (626, 116), (626, 480), (144, 480)], "#bcc3d6", smooth=False, **F)
    [c.oval(x, y, 5, 4, "#9aa2ba", **F) for x, y in ((180, 160), (560, 140), (200, 430), (590, 400), (330, 450))]
    c.text((372, 182), "1998", 60, color="#6a7290")
    c.text((374, 184), "1998", 60, color="#59607e")
    c.text((362, 272), "ANNA LEE", 62, color="#59607e")
    c.text((276, 362), "TOM", 62, color="#59607e")
    c.stroke([(372, 336), (372, 388)], "#59607e", w=9)
    c.stroke([(372, 336), (404, 352)], "#59607e", w=9)
    with turn(c, 404, 352, -38):
        c.poly([(404, 352), (424, 342), (480, 340), (480, 364), (424, 362)], STEEL, **F)
        c.rrect(480, 334, 590, 370, WOOD, r=12, **F)
    hand(c, 520, 270, 17, 150, "grip", SKIN[0], -1)
    c.tube([(830, 130), (640, 200), (540, 258)], 78, 56, BLUE, **F)
    [c.oval(x, y, r, r, "#d9deea", **F) for x, y, r in ((390, 384, 7), (420, 394, 5), (380, 410, 5), (440, 376, 4), (408, 420, 6))]
    [marks(c, 404, 352, a, 14, 34, 3, 30, ORANGE, 5) for a in (120,)]


# potluck = bữa tiệc góp món
@s("Part 7/2022/assets/vocabulary-potluck.webp")
def _(c):
    room(c, "#fdf0dc", "#e3bd92", 460)
    [c.poly([(20 + i * 78, 40), (70 + i * 78, 40), (45 + i * 78, 84)], (RED, YELLOW, GREEN, BLUE, PURPLE)[i % 5], **F) for i in range(10)]
    seg(c, 0, 40, 800, 40, WOOD, 4)
    P = (("ivy", 80, .8), ("jo", 220, .8), ("nan", 400, 0), ("hal", 580, -.8), ("kim", 720, -.8))
    G = []
    for i, (n, x, k) in enumerate(P):
        f = behind(c, n, x, 440, 330, (6, 2, "grip"), (6, 2, "grip"), "happy", look=k)
        (a, b), (p, q) = f["hands"]
        G.append(((a + p) / 2, (b + q) / 2))
    [plate(c, x, y + 4, 110) for x, y in G]
    x, y = G[0]
    cake(c, x, y, 80, 0)
    x, y = G[1]
    bowl(c, x, y + 6, 96, RED, "#7cc576")
    x, y = G[2]
    [c.oval(x + a, y - 14, 17, 14, "#c98a4e", **F) for a in (-26, 0, 26)]
    x, y = G[3]
    [bread(c, x + a, y, 50) for a in (-22, 22)]
    x, y = G[4]
    c.poly([(x - 40, y), (x - 34, y - 34), (x + 34, y - 34), (x + 40, y)], "#e8a13c", **F)
    [seg(c, x - 26 + i * 18, y - 32, x - 30 + i * 20, y - 2, "#c97a24", 4) for i in range(4)]
    desk(c, 20, 440, 780, WHITE, 595, None)
    [c.rrect(x - 50, 470, x + 50, 510, col, r=6, **F) for x, col in zip((80, 220, 400, 580, 720), (RED, GREEN, ORANGE, BLUE, PURPLE))]
    [c.text((x, 491), t, 26, color=WHITE) for x, t in zip((80, 220, 400, 580, 720), ("Ivy", "Jo", "Nan", "Hal", "Kim"))]


# kick off = bắt đầu, khởi động
@s("Part 7/2022/assets/vocabulary-kickoff.webp")
def _(c):
    full(c, "#cfe6f5", "#6fbf6a", 260)
    crowd(c, 262, 16, 90, 5, 10, 790)
    c.poly(rect_pts(-5, 254, 805, 268), WHITE, **F)
    [c.poly([(400 + (i - 3) * 140, 268), (400 + (i - 2) * 140, 268), (400 + (i - 2) * 300, 610), (400 + (i - 3) * 300, 610)], "#7ccb76" if i % 2 else "#6fbf6a", **F) for i in range(6)]
    c.stroke(ellipse_pts(400, 500, 230, 74, 60), WHITE, w=7, closed=True)
    seg(c, 400, 268, 400, 605, WHITE, 7)
    c.rrect(280, 30, 520, 124, NAVY, r=10, **F)
    c.text((400, 60), "0 : 0", 46, color=YELLOW)
    c.text((400, 100), "00:01", 30, color=WHITE)
    f = who(c, "jo", 270, 560, 330, "down", "wave", "happy", look=.8, legs="run", top=RED, bottom=WHITE)
    c.oval(428, 520, 26, 26, WHITE, **F)
    c.poly([(428 + 11 * math.cos(math.radians(a)), 520 + 11 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], DARK, **F)
    [seg(c, 428 + 11 * math.cos(math.radians(a)), 520 + 11 * math.sin(math.radians(a)), 428 + 25 * math.cos(math.radians(a)), 520 + 25 * math.sin(math.radians(a)), DARK, 3) for a in range(-90, 270, 72)]
    speed(c, 398, 512, 3, 26, 14, WHITE, 4)
    g = who(c, "gus", 640, 590, 330, (7, -13, "grip"), "up", "shout", look=-.8, role="referee")
    x, y = g["hands"][0]
    c.oval(x - 6, y - 6, 12, 10, STEEL, **F)
    marks(c, x - 10, y - 8, 180, 22, 46, 3, 26, ORANGE, 6)


# defaced = bị bôi bẩn, bị viết vẽ làm hỏng bề mặt
@s("Part 7/2022/assets/vocabulary-defaced.webp")
def _(c):
    full(c, "#eef0fb", "#d9a878", 470)
    c.poly([(150, 170), (380, 200), (610, 170), (640, 520), (380, 550), (120, 520)], "#8d3a3a", **F)
    c.poly([(168, 176), (376, 206), (376, 530), (142, 504)], "#fff9ea", **F)
    c.poly([(592, 176), (384, 206), (384, 530), (618, 504)], "#fff9ea", **F)
    [seg(c, 190, 226 + i * 34, 352, 246 + i * 33, "#c5cfe2", 8) for i in range(8)]
    [seg(c, 408, 246 + i * 33, 572, 226 + i * 34, "#c5cfe2", 8) for i in range(8)]
    tangle(c, 260, 330, 84, RED, 9, 4)
    c.stroke([(410, 260), (480, 300), (420, 340), (520, 370), (440, 410), (560, 440)], DARK, w=10, smooth=True)
    c.stroke([(560, 240), (520, 280), (580, 300), (530, 340)], RED, w=9, smooth=True)
    c.shape([(180, 440), (230, 420), (280, 450), (260, 496), (200, 490)], "#6d5542", **F)
    c.poly([(618, 504), (560, 512), (580, 470), (622, 440)], "#d9a878", **F)
    noc(c, 130, 130, 44)
    f = who(c, "nan", 700, 592, 380, "head", "cheek", "shout", look=-.8)
    pen(c, 90, 540, 100, -60, RED)


# furnish = trang bị nội thất, bày biện đồ đạc
@s("Part 7/2022/assets/vocabulary-furnish.webp")
def _(c):
    split(c, "#eef0f6", "#fdf3e4")
    [c.poly(rect_pts(x, 440, x + 396, 605), "#e3c9a5", **F) for x in (-4, 404)]
    [window(c, X + 200, 170, 150, 150) for X in (0, 404)]
    leader(c, [(344, 330), (464, 330)], ORANGE, w=17, head=48)
    sofa(c, 530, 500, 190, RED)
    lampf(c, 760, 500, 220)
    plant(c, 444, 500, 110)
    c.oval(620, 556, 150, 26, "#8fb8e0", **F)
    c.rrect(570, 520, 700, 536, WOOD, r=6, **F)
    [seg(c, x, 536, x, 566, BROWN, 9) for x in (584, 686)]
    mug(c, 636, 520, 30, BLUE)
    [c.poly([(604 + k * 58, 80), (604 + k * 96, 80), (604 + k * 104, 270), (604 + k * 76, 270)], TEAL, **F) for k in (-1, 1)]
    seg(c, 496, 78, 712, 78, BROWN, 9)
    f = None
    [seg(c, x, 440, x - 20, 600, "#d1b48c", 3) for x in (60, 150, 240, 330)]
    f = who(c, "max", 90, 592, 290, "hip", (15, 9, "grip"), "happy", look=.8, role="mechanic")
    x, y = f["hands"][1]
    chair(c, x + 50, y + 116, 96, BLUE)
    regrip(c, f, 1)


# cramped = chật chội, chật hẹp
@s("Part 7/2022/assets/vocabulary-cramped.webp")
def _(c):
    full(c, "#eae4da", "#c9b79c", 520)
    c.poly([(-5, -5), (120, 60), (120, 520), (-5, 605)], "#d9d0c2", **F)
    c.poly([(805, -5), (680, 60), (680, 520), (805, 605)], "#d9d0c2", **F)
    c.poly([(-5, -5), (805, -5), (680, 60), (120, 60)], "#f3eee4", **F)
    [box(c, x, y, w, h) for x, y, w, h in ((180, 200, 110, 90), (620, 210, 110, 100), (180, 112, 90, 50))]
    [c.rrect(120, 200, 260, 212, WOOD, r=3, **F), c.rrect(540, 210, 680, 222, WOOD, r=3, **F)]
    [behind(c, n, x, 380, 300, l, r, m, look=k) for n, x, l, r, m, k in (("gus", 190, "front", "front", "sad", .5), ("ivy", 290, "front", "front", "worried", -.5), ("hal", 390, "front", "front", "worried", .5), ("kim", 490, "front", "front", "sad", -.5), ("max", 600, "front", "front", "worried", -.5))]
    desk(c, 130, 380, 670, WOOD, 440, None)
    [laptop(c, x, 380, 84, back=True) for x in (190, 290, 390, 490, 600)]
    fs = [behind(c, n, x, 520, 330, "front", "front", m, look=k) for n, x, m, k in (("jo", 130, "worried", .6), ("eva", 260, "sad", .4), ("bo", 400, "worried", 0), ("di", 540, "sad", -.4), ("cy", 672, "worried", -.6))]
    desk(c, 40, 520, 760, "#c98a4e", 605, None)
    [laptop(c, x, 522, 100, back=True) for x in (130, 262, 400, 540, 672)]
    [drops(c, f, -1) for f in fs[::2]]


# screenplay = kịch bản phim
@s("Part 7/2022/assets/vocabulary-screenplay.webp")
def _(c):
    full(c, "#e9eef8", "#b98a5e", 520)
    with turn(c, 300, 310, -4):
        c.rrect(130, 40, 470, 570, WHITE, r=5, **F)
        c.stroke(rr(130, 40, 470, 570, 5), "#c5cfe2", w=4, closed=True)
        [c.oval(156, y, 8, 8, GOLD, **F) for y in (90, 305, 520)]
        c.text((300, 100), "INT. CAFE - DAY", 32, color=NAVY)
        [seg(c, 190, 146 + i * 22, 440 - i * 60, 146 + i * 22, GREY, 7) for i in range(2)]
        [(c.text((310, 226 + i * 120), n, 30, color=RED), c.text((310, 262 + i * 120), t, 28, color=NAVY)) for i, (n, t) in enumerate((("ANNA", "You are late!"), ("TOM", "I missed the bus."), ("ANNA", "Again?")))]
    clapper(c, 610, 440, 250, 8)
    camera(c, 640, 180, 170)
    reel(c, 590, 86, 44)
    reel(c, 684, 86, 44)


# indulge = thả mình vào, tận hưởng; nuông chiều
@s("Part 7/2022/assets/vocabulary-indulge.webp")
def _(c):
    full(c, "#fdeaf1", "#e3bd92", 470)
    [heart(c, x, y, r, col) for x, y, r, col in ((150, 120, 26, RED), (240, 70, 18, PINK), (560, 90, 22, RED), (660, 160, 16, PINK))]
    f = behind(c, "di", 430, 470, 500, (7, -7, "grip", -24), "cheek", "yum", look=-.5)
    u = f["u"]
    hx, hy = f["head"]
    [c.oval(hx - 1.2 * u + k * 5 * u, hy + 3 * u, 1.6 * u, 1.1 * u, "#f59db0", **F) for k in (-1, 1)]
    desk(c, 80, 470, 720, WHITE, 598, None)
    mx, my = mouth(f)
    x, y = f["hands"][0]
    seg(c, x - 4, y + 3, mx - 24, my + 2, STEEL, 7)
    c.oval(mx - 15, my + 1, 17, 9, STEEL, **F)
    c.oval(mx - 14, my - 3, 15, 9, "#6d4030", **F)
    hand(c, x - 15, y + 7, 5, -24, "grip", SKIN[0])
    plate(c, 210, 462, 210)
    c.shape([(140, 452), (148, 372), (272, 372), (280, 452)], "#6d4030", smooth=False, **F)
    c.shape([(136, 392), (140, 356), (280, 356), (284, 396), (260, 416), (240, 394), (216, 424), (194, 396), (168, 414)], "#4a2a20", **F)
    c.oval(210, 344, 18, 18, RED, **F)
    c.oval(182, 350, 16, 12, WHITE, **F)
    c.oval(240, 350, 16, 12, WHITE, **F)
    glass(c, 610, 470, 120, .75, "#e8a7bd", w=34)
    sparkles(c, [(110, 330), (330, 200), (690, 380)], GOLD, 20)
    c.rrect(664, 410, 690, 470, "#fff6e0", r=4, **F)
    fire(c, 677, 410, 34)


# accompaniment = món ăn kèm
@s("Part 7/2022/assets/vocabulary-accompaniment.webp")
def _(c):
    full(c, "#fdf3e4", "#c98a5e", 200)
    c.oval(226, 400, 196, 128, "#dfe6f2", **F)
    c.oval(226, 392, 172, 110, WHITE, **F)
    c.shape(ellipse_pts(226, 390, 132, 80, 40), "#d9822b", **F)
    [c.oval(x - 40, y, r, r * .8, col, **F) for x, y, r, col in ((210, 370, 24, "#a5532a"), (290, 350, 26, "#a5532a"), (324, 410, 24, "#a5532a"), (240, 420, 22, "#e8b04a"), (276, 440, 16, "#e8b04a"), (196, 410, 14, RED), (340, 372, 13, "#6bbf59"))]
    steam(c, 226, 280, 56, 3)
    c.text((460, 396), "+", 100, color=WHITE)
    c.oval(640, 396, 146, 146, "#ffe08a", **F)
    c.shape([(544, 424), (562, 352), (612, 316), (662, 312), (714, 350), (736, 424)], WHITE, **F)
    r = random.Random(2)
    [c.oval(566 + r.uniform(0, 150), 356 + r.uniform(0, 50), 7, 4, "#e6ebf4", **F) for _ in range(24)]
    bowl(c, 640, 484, 208, BLUE, None)
    steam(c, 640, 238, 40, 2)
    okc(c, 760, 282, 34)
