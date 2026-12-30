"""Cảnh vẽ cho Part 3/2024/assets (101 cảnh)."""
from common import *


# go over = xem lại, ôn lại
@s("Part 3/2024/assets/vocabulary-go-over.webp")
def _(c):
    blob(c)
    behind(c, "jo", 200, 330, 430, "front", (19, 20, "point", 50), "smile", look=.8)
    behind(c, "eva", 600, 330, 420, "chin", "front", "think", look=-.8)
    c.poly([(40, 330), (760, 330), (800, 605), (0, 605)], WOOD, **F)
    with turn(c, 400, 440, 0):
        c.poly([(270, 350), (530, 350), (570, 590), (230, 590)], "#fbfcff", **F)
        c.text((400, 378), "REPORT", 30, color=NAVY)
        for i in range(4):
            y = 416 + i * 42
            w = 96 + i * 12
            seg(c, 400 - w + 40, y, 400 + w, y, GREY, 8)
            tick(c, 400 - w + 8, y - 2, 30)
    mug(c, 660, 420, 56, RED)
    clock_(c, 400, 100, 56, 8, 50)
    pen(c, 480, 500, 130, -50, RED)


# hand out = phát, phân phát
@s("Part 3/2024/assets/vocabulary-hand-out.webp")
def _(c):
    room(c, "#e4f1ee")
    board(c, 290, 60, 700, 240, "#3f7a63", BROWN)
    c.text((495, 150), "2 + 3 = ?", 52, color=WHITE)
    f = who(c, "ivy", 170, 575, 440, (12, 16, "grip"), "give", "smile", look=.9, top="#fdf3e6", jacket=TEAL, skirt=NAVY)
    x, y = f["hands"][0]
    pile(c, x, y + 8, 6, 74)
    x, y = f["hands"][1]
    sheet(c, x + 20, y - 18, 60, 78, 14, 4)
    for i, n in enumerate(("boy", "girl", "kid")):
        X = 390 + i * 150
        g = behind(c, n, X, 470, 250, "cheer" if i == 0 else "front", "front", "happy", look=-.8)
        desk(c, X - 66, 470, X + 66, YELLOW)
        if i:
            sheet(c, X, 462, 60, 14, lines=0)


# closing procedure = quy trình đóng cửa
@s("Part 3/2024/assets/vocabulary-closing-procedure.webp")
def _(c):
    night(c, 520, moon_=(720, 70))
    c.poly(rect_pts(250, 120, 640, 560), "#fbe3bd", **F)
    c.rrect(270, 134, 620, 190, "#7a2f3a", r=6, **F)
    awning(c, 240, 650, 196, 50, RED)
    c.text((445, 163), "BAKERY", 36, color=CREAM)
    c.rrect(280, 290, 430, 500, "#4b568f", r=4, **F)
    c.rrect(480, 280, 600, 560, "#7a2f3a", r=4, **F)
    c.rrect(496, 298, 584, 470, "#4b568f", r=3, **F)
    c.line([(540, 306), (520, 340), (562, 340), (540, 306)], CREAM, w=3, smooth=False)
    c.rrect(492, 338, 590, 384, RED, r=6, **F)
    c.text((541, 361), "BACK 8 AM", 16, color=WHITE)
    who(c, "eva", 690, 575, 380, (24, 7, "grip"), "down", "smile", role="clerk", look=-.9)
    key(c, 606, 330 + 82, 50, 180)
    clipb(c, 120, 370, 180, 250, -6, 4, "vvvv")


# regard = xem như, đánh giá
@s("Part 3/2024/assets/vocabulary-regard.webp")
def _(c):
    blob(c, "#fff3d6")
    ground(c, 400, 574, 330)
    c.rrect(310, 450, 490, 566, GOLD, r=8, **F)
    c.rrect(294, 436, 506, 462, mix(GOLD, WHITE, .35), r=8, **F)
    who(c, "fay", 400, 438, 330, "chest", "down", "happy", look=.3, jacket=NAVY, top="#fdf3e6", skirt=NAVY)
    stars(c, 400, 56, 5, 26, 66)
    for n, x, l, r, d in (("an", 90, "clap", "clap", 1), ("cy", 220, "down", "upopen", 1), ("gus", 590, "upopen", "down", -1), ("di", 715, "clap", "clap", -1)):
        who(c, n, x, 566, 330, l, r, "love" if n in ("cy", "di") else "happy", look=.9 * d)


# beforehand = trước, trước đó
# beforehand = trước đó
@s("Part 3/2024/assets/vocabulary-beforehand.webp", "Part 7/2026/assets/vocabulary-beforehand.webp")
def _(c):
    split(c, "#2f3a73", "#e4f1fb")
    moon(c, 60, 60, 24)
    c.text((200, 60), "SUN", 40, color=WHITE)
    c.text((600, 60), "MON", 40, color=NAVY)
    f = behind(c, "di", 130, 420, 360, "front", (20, 14, "grip"), "smile", look=.8)
    desk(c, 20, 420, 384)
    desklamp(c, 340, 420, 130, YELLOW, -1)
    backpack(c, 230, 418, 110, ORANGE)
    pile(c, 296, 418, 4, 56)
    clipb(c, 210, 180, 100, 130, 4, 3, "vvv")
    ground(c, 600, 574, 130)
    who(c, "di", 560, 566, 380, "down", (12, 20, "grip"), "happy", look=.8, legs="walk")
    case_(c, 640, 460, 90, ORANGE)
    door(c, 720, 566, 100, 260, BLUE, sign="ROOM")
    okc(c, 470, 160, 36)


# little out of the way = hơi xa một chút, hơi bất tiện về vị trí
@s("Part 3/2024/assets/vocabulary-little-out-of-the-way.webp")
def _(c):
    full(c, SKY, GRASS, 330)
    city(c, 330, "#b9c6de", 12, 0, 300, 90, 200)
    c.shape([(330, 340), (470, 220), (620, 200), (830, 280), (830, 420), (330, 420)], "#7fc08a", **F)
    c.stroke([(120, 605), (170, 480), (360, 440), (300, 380), (480, 350), (470, 300), (620, 280), (650, 230)], "#e9d9b4", w=30, smooth=True)
    c.stroke([(120, 605), (170, 480), (360, 440), (300, 380), (480, 350), (470, 300), (620, 280), (650, 230)], WHITE, w=3, smooth=True)
    shop(c, 680, 230, 110, 110, "#fbe3bd", "CAFE", RED)
    pin(c, 680, 104, 70, RED)
    bush_tree(c, 580, 240, 80)
    bush_tree(c, 770, 240, 90)
    bush_tree(c, 420, 470, 110)
    f = who(c, "bo", 220, 585, 330, (3, 12, "grip"), (3, 12, "grip"), "think", look=.7, legs="walk")
    mapp(c, 220, 400, 130, 84, 0)


# rebate = hoàn tiền, giảm giá (sau khi mua)
@s("Part 3/2024/assets/vocabulary-rebate.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 350)
    shop(c, 170, 566, 270, 330, "#fbe3bd", "TV STORE", BLUE, goods=lambda a, b, e, d: tv(c, (a + e) / 2, d - 10, 110, "#7fc0ee"))
    f = who(c, "jo", 620, 566, 430, (25, 0, "open"), "hip", "laugh", look=-.8)
    box(c, 730, 566, 120, 100, label="TV")
    curve(c, (300, 230), (500, 220), -130, GREEN, 12, 34)
    bill(c, 390, 130, 130, -8)
    bill(c, 420, 160, 130, 6)
    receipt(c, 390, 400, 130, 170, [("TV", "$900")], "$900")
    c.text((410, 60), "$50", 44, color=GREEN)


# by means of = bằng cách, thông qua
@s("Part 3/2024/assets/vocabulary-by-means-of.webp")
def _(c):
    full(c, SKY, "#aab4cc", 420)
    cloud(c, 130, 90, 1)
    cloud(c, 420, 60, .7)
    c.poly([(300, 605), (400, 420), (440, 420), (560, 605)], "#c3cade", **F)
    c.poly([(460, 300), (800, 250), (800, 320), (460, 330)], "#c9d3e6", **F)
    c.oval(540, 290, 130, 126, "#e6ecf7", **F)
    c.poly(ellipse_pts(540, 280, 92, 74, 30, 200, 340) + [(620, 282), (460, 282)], "#4b6fa8", **F)
    seg(c, 540, 206, 540, 282, "#e6ecf7", 8)
    c.oval(540, 330, 20, 16, "#c9d3e6", **F)
    for s_ in (-1, 1):
        c.poly([(540 + s_ * 110, 320), (540 + s_ * 300, 340), (540 + s_ * 300, 356), (540 + s_ * 110, 356)], "#d3dcec", **F)
        c.oval(540 + s_ * 190, 376, 32, 32, BLUE, **F)
        c.oval(540 + s_ * 190, 376, 20, 20, DARK, **F)
    seg(c, 540, 410, 540, 450, STEEL, 10)
    wheel(c, 540, 456, 16)
    f = who(c, "max", 170, 582, 430, "cheer", "cheer", "neutral", look=.8, role="worker", vest=YELLOW, hat_="headset", hat=None)
    for x, y in f["hands"]:
        seg(c, x, y, x + (x - 170) * .16, y - 84, ORANGE, 18)


# deserved = xứng đáng, được nhận một cách chính đáng
@s("Part 3/2024/assets/vocabulary-deserved.webp")
def _(c):
    split(c, "#2f3a73", "#fff3d6")
    moon(c, 340, 70, 24)
    f = behind(c, "eva", 180, 430, 380, "chin", "front", "tired", look=.6)
    desk(c, 30, 430, 380)
    laptop(c, 270, 430, 130, back=True)
    pile(c, 100, 430, 9, 84)
    mug(c, 180, 430, 34, RED)
    clock_(c, 70, 90, 40, 11, 0)
    ground(c, 600, 574, 170)
    f = who(c, "eva", 600, 566, 420, "down", "up", "laugh", look=.3, jacket=NAVY, top="#fdf3e6")
    x, y = f["hands"][1]
    trophy(c, x, y + 8, 110)
    confetti(c, 420, 780, 30, 250, 34)
    for x, d in ((452, 1), (752, -1)):
        hand(c, x, 520, 5, -80 + 14 * d, "open", SKIN[2])
        hand(c, x + 24 * d, 512, 5, -110 + 14 * d, "open", SKIN[2], -1)


# approved accommodations = chỗ ở được chấp thuận (theo danh sách công ty)
@s("Part 3/2024/assets/vocabulary-approved-accommodations.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 360)
    tower(c, 620, 566, 240, 400, "#9db4e0", 4, 5)
    c.rrect(530, 180, 710, 226, NAVY, r=8, **F)
    c.text((620, 203), "HOTEL", 34, color=WHITE)
    okc(c, 730, 170, 54)
    clipb(c, 330, 330, 250, 330, 0, 0)
    c.text((330, 220), "HOTELS", 30, color=NAVY)
    for i, t in enumerate(("Grand Inn", "City Hotel", "Bay Lodge")):
        tick(c, 250, 284 + i * 62, 32)
        c.text((276, 284 + i * 62), t, 27, color=NAVY, anchor="lm")
    who(c, "hal", 110, 566, 400, "down", "point", "happy", look=.8)
    luggage(c, 200, 566, 110, RED)


# travel reimbursement = hoàn tiền công tác
@s("Part 3/2024/assets/vocabulary-travel-reimbursement.webp")
def _(c):
    blob(c, "#e4f5ea")
    f = behind(c, "cy", 620, 400, 420, (25, 6, "open"), "front", "smile", look=-.8, glasses=True)
    desk(c, 480, 400, 780)
    x, y = f["hands"][0]
    [bill(c, x - 26, y - 22 - i * 5, 100, 14 - i * 12) for i in range(4)]
    ground(c, 170, 574, 130)
    f = who(c, "hal", 160, 566, 440, (12, 14, "grip"), "give", "happy", look=.8)
    luggage(c, 270, 566, 130, ORANGE)
    receipt(c, 520, 160, 130, 180, [("Hotel", "$320"), ("Taxi", "$45")], "$365")
    plane(c, 290, 100, 200, -12)
    sheet(c, 680, 388, 80, 20, lines=0)


# uneventful = không có gì đặc biệt xảy ra, bình thường
@s("Part 3/2024/assets/vocabulary-uneventful.webp")
def _(c):
    full(c, "#2b3263", "#33508a", 330)
    r = random.Random(8)
    for _ in range(30):
        c.oval(r.randint(10, 790), r.randint(10, 300), 2.6, 2.6, "#fff4cf", **F)
    moon(c, 620, 110, 54)
    [c.rrect(590 - i * 12, 350 + i * 22, 650 + i * 12, 357 + i * 22, "#ffe9a8", r=3, **F) for i in range(4)]
    c.poly(rect_pts(-5, 470, 805, 605), "#b9774a", **F)
    [seg(c, -5, 500 + i * 34, 805, 500 + i * 34, "#9b6233", 3) for i in range(4)]
    for x in range(20, 800, 95):
        seg(c, x, 390, x, 480, WHITE, 8)
    seg(c, -5, 392, 805, 392, WHITE, 12)
    seg(c, -5, 434, 805, 434, WHITE, 6)
    f = who(c, "pop", 270, 575, 420, "cheek", (18, 6, "fist"), "sleep", look=.6, top="#f3f6fc", hat_="guard")
    zzz(c, 340, 130, 36, "#a9c6f2")
    mug(c, 392, 386, 40, RED, True)
    c.stroke(ellipse_pts(640, 520, 46, 22, 40), "#e9d9b4", w=11, closed=True)
    c.stroke(ellipse_pts(640, 510, 36, 16, 40), "#d8c39a", w=9, closed=True)


# behind schedule = trễ lịch, chậm tiến độ
@s("Part 3/2024/assets/vocabulary-behind-schedule.webp")
def _(c):
    blob(c, "#fdeae6")
    ground(c, 160, 574, 120)
    f = who(c, "leo", 150, 566, 440, "head", "shrug", "worried", look=.9, role="suit")
    drops(c, f)
    board(c, 310, 70, 770, 430)
    for i, (t, k, col) in enumerate((("PLAN", .85, "#9fb2cf"), ("NOW", .4, RED))):
        y = 150 + i * 110
        c.text((336, y), t, 30, color=NAVY, anchor="lm")
        progress(c, 450, y, 740, k, 44, col)
    leader(c, [(694, 330), (640, 330), (580, 330)], RED, w=9, head=26)
    seg(c, 696, 110, 696, 360, NAVY, 4)
    c.text((560, 384), "2 weeks late", 32, color=RED)
    clock_(c, 390, 372, 40, 12, 40)


# How's everything in the office? = Mọi thứ ở văn phòng thế nào rồi?
@s("Part 3/2024/assets/vocabulary-hows-everything-in-the-office.webp")
def _(c):
    c.poly([(-5, -5), (470, -5), (330, 605), (-5, 605)], "#e3f1fb", **F)
    c.poly([(470, -5), (805, -5), (805, 605), (330, 605)], "#fdeedd", **F)
    c.poly([(464, -5), (476, -5), (336, 605), (324, 605)], WHITE, **F)
    window(c, 130, 150, 190, 170, view=lambda a, b, d, e: plane(c, 130, 150, 150, -10))
    f = who(c, "hal", 190, 580, 420, "hip", "phone", "smile", look=.8)
    x, y = f["hands"][1]
    phone(c, x + 4, y - 12, 64, 6)
    luggage(c, 80, 580, 130, TEAL)
    say(c, 360, 70, 180, 90, (250, 170))
    tower(c, 330, 104, 40, 56, BLUE, 3, 2)
    c.text((400, 72), "?", 60, color=RED)
    f = behind(c, "di", 610, 400, 400, "phone", "thumb", "happy", look=-.8)
    x, y = f["hands"][0]
    phone(c, x - 4, y - 12, 64, -6)
    desk(c, 420, 400, 800)
    laptop(c, 740, 400, 110, back=True)
    plant(c, 480, 400, 90)
    clock_(c, 720, 110, 46, 9, 0)


# stamp = đóng dấu
@s("Part 3/2024/assets/vocabulary-stamp.webp")
def _(c):
    full(c, "#e3bd92")
    c.poly(rect_pts(-5, -5, 805, 605), WOOD, **F)
    with turn(c, 330, 380, -8):
        c.rrect(90, 240, 570, 520, "#eaf2fd", r=16, **F)
        c.poly(rect_pts(90, 280, 570, 290), BLUE, **F)
        c.rrect(116, 320, 236, 440, BLUE, r=14, **F)
    c.text((176 - 4, 402), "P", 90, color=WHITE, angle=8)
    c.text((254, 271), "PARKING", 28, color=NAVY, angle=8)
    stampmark(c, 410, 400, "PAID", RED, -8, 64)
    with turn(c, 610, 250, 18):
        c.rrect(520, 300, 700, 350, DARK, r=8, **F)
        c.rrect(530, 350, 690, 364, RED, r=4, **F)
        c.poly([(580, 300), (640, 300), (630, 200), (590, 200)], BROWN, **F)
        c.oval(610, 180, 48, 42, BROWN, **F)
    hand(c, 676, 120, 12, 118, "grip", SKIN[0])
    c.tube([(790, -10), (690, 104)], 46, 34, TEAL, **F)
    for r in (70, 96):
        c.stroke(ellipse_pts(566, 384, r, r * .5, 20, 20, 90), ORANGE, w=5)


# reduction of sugar = giảm lượng đường
@s("Part 3/2024/assets/vocabulary-reduction-of-sugar.webp")
def _(c):
    blob(c)
    for x, n, col in ((210, 6, RED), (590, 2, GREEN)):
        mug(c, x, 470, 130, col, True)
        plate(c, x, 486, 230)
        for i in range(n):
            c.rrect(x - 84 + (i % 3) * 58, 226 - (i // 3) * 58, x - 34 + (i % 3) * 58, 276 - (i // 3) * 58, "#b7c6e2", r=6, **F)
            c.rrect(x - 80 + (i % 3) * 58, 230 - (i // 3) * 58, x - 38 + (i % 3) * 58, 272 - (i // 3) * 58, WHITE, r=5, **F)
    leader(c, [(340, 330), (470, 330)], NAVY, w=13, head=36)
    emoji(c, 210, 100, 40, "sad")
    emoji(c, 590, 150, 40, "happy")
    heart(c, 680, 250, 26)


# going forward = từ bây giờ trở đi, trong tương lai
@s("Part 3/2024/assets/vocabulary-going-forward.webp")
def _(c):
    full(c, "#e3f1fb", "#b9d9a8", 330)
    c.poly([(-5, 605), (300, 330), (330, 330), (330, 605)], "#b9bfce", **F)
    c.poly([(200, 605), (380, 330), (440, 330), (720, 605)], "#7d84a0", **F)
    c.poly(rect_pts(-5, 330, 300, 605), "#d3d7e0", **F)
    c.poly([(200, 605), (380, 330), (440, 330), (720, 605)], "#7d84a0", **F)
    for t in (0, .3, .55, .75):
        y = 590 - t * 250
        k = 1 - t * .8
        c.poly([(452 - 8 * k - t * 42, y), (468 + 8 * k - t * 50, y), (462 + 6 * k - t * 52, y - 50 * k), (450 - 6 * k - t * 42, y - 50 * k)], WHITE, **F)
    sun(c, 420, 230, 52)
    f = who(c, "ivy", 250, 575, 400, "hip", "point", "happy", look=.9)
    box_(c, 40, 90, 190, 240, WHITE, 12)
    c.poly(rect_pts(40, 90, 190, 130), RED, **F)
    c.text((115, 110), "TODAY", 26, color=WHITE)
    c.text((115, 184), "1", 74, color=NAVY)
    curve(c, (200, 160), (420, 330), -70, RED, 12, 34, True)


# overseeing = giám sát, quản lý
@s("Part 3/2024/assets/vocabulary-overseeing.webp")
def _(c):
    full(c, "#e9eef8", "#c3cade", 480)
    c.poly(rect_pts(-5, 260, 330, 284), "#59607e", **F)
    [seg(c, x, 180, x, 262, "#8b93ad", 6) for x in range(20, 330, 60)]
    seg(c, -5, 184, 326, 184, "#8b93ad", 8)
    c.poly(rect_pts(280, 284, 300, 480), "#59607e", **F)
    f = who(c, "eva", 170, 260, 236, (8, 15, "grip"), "point", "neutral", look=.9, jacket=NAVY, top="#f3f6fc", hat_="hard")
    x, y = f["hands"][0]
    clipb(c, x - 4, y - 4, 48, 62, -6, 2)
    c.rrect(330, 440, 805, 470, DARK, r=12, **F)
    [c.oval(x, 455, 9, 9, STEEL, **F) for x in range(350, 800, 40)]
    for x in (400, 540, 680):
        box(c, x, 440, 76, 58)
    for n, x in (("jo", 470), ("leo", 610), ("bo", 750)):
        who(c, n, x, 590, 280, (22, -2, "open"), "down", "smile", look=-.7, role="worker")
    for a in (-8, 6):
        pass


# be about to = sắp, chuẩn bị
@s("Part 3/2024/assets/vocabulary-be-about-to.webp")
def _(c):
    full(c, "#2f3a73", "#8b7fb8", 480)
    r = random.Random(4)
    for _ in range(24):
        c.oval(r.randint(10, 790), r.randint(10, 380), 2.6, 2.6, "#fff4cf", **F)
    c.poly(rect_pts(150, 470, 350, 490), "#59607e", **F)
    rocket(c, 250, 330, 280, 0, False)
    [cloud(c, x, 486, .5, "#d5dbe9") for x in (190, 310)]
    c.rrect(430, 70, 720, 200, "#141a40", r=14, **F)
    c.text((575, 136), "00:01", 84, color=RED)
    c.rrect(470, 420, 720, 560, "#c3cade", r=16, **F)
    c.oval(595, 440, 74, 30, tint(RED, .25), **F)
    c.oval(595, 420, 74, 30, RED, **F)
    hand(c, 624, 286, 11, 106, "point", SKIN[1])
    c.tube([(720, 190), (632, 272)], 36, 28, TEAL, **F)
    for i in range(2):
        c.stroke([(556 - i * 10, 380 - i * 14), (540 - i * 14, 366 - i * 16)], YELLOW, w=6)


# eventually = cuối cùng, dần dần theo thời gian
@s("Part 3/2024/assets/vocabulary-eventually.webp")
def _(c):
    outdoor(c, 420, sun_=(120, 110))
    c.stroke([(30, 560), (200, 500), (330, 550), (480, 490), (620, 530)], "#e9d9b4", w=40, smooth=True)
    c.stroke([(30, 560), (200, 500), (330, 550), (480, 490), (560, 512)], "#c9b27c", w=5, smooth=True)
    turtle(c, 520, 546, 200)
    [seg(c, x, 560, x, 330, STEEL, 9) for x in (660, 780)]
    c.rrect(630, 300, 805, 356, RED, r=6, **F)
    c.text((718, 328), "FINISH", 36, color=WHITE)
    for i, (x, y, a, t) in enumerate(((250, 200, -14, "1"), (340, 150, 8, "2"), (440, 200, -6, "3"))):
        with turn(c, x, y, a):
            box_(c, x - 38, y - 42, x + 38, y + 42, WHITE, 6)
            c.poly(rect_pts(x - 38, y - 42, x + 38, y - 20), BLUE, **F)
        c.text((x, y + 12), t, 40, color=NAVY, angle=-a)
    drops(c, {"head": (612, 480), "hu": 4, "look": -1})


# work one's way up = dần dần thăng tiến
@s("Part 3/2024/assets/vocabulary-work-ones-way-up.webp")
def _(c):
    blob(c)
    st = stairs(c, 60, 575, 690, 280, 3, BLUE)
    f = who(c, "jo", st[0][0], st[0][1], 270, "down", "tray", "smile", look=.8, top="#dfe8f6", bottom="#59607e")
    x, y = f["hands"][1]
    cup(c, x + 4, y + 2, 44)
    f = who(c, "jo", st[1][0], st[1][1], 270, "down", (3, 16, "grip"), "smile", look=.8, top=TEAL, bottom=NAVY, tie=NAVY)
    c.rrect(st[1][0] - 6, st[1][1] - 170, st[1][0] + 54, st[1][1] - 130, "#4a5170", r=5, **F)
    f = who(c, "jo", st[2][0], st[2][1], 230, "hip", "up", "laugh", look=.3, role="suit")
    x, y = f["hands"][1]
    star(c, x, y - 26, 26)
    leader(c, [(80, 220), (250, 190), (420, 90)], ORANGE, w=11, head=34)


# relief = sự nhẹ nhõm, cảm giác thở phào
@s("Part 3/2024/assets/vocabulary-relief.webp")
def _(c):
    blob(c, "#e4f5ea")
    f = who(c, "bo", 330, 760, 620, "chest", "head", "sleep", look=.5, top=TEAL)
    say(c, 610, 130, 220, 110, (430, 210), "Phew!", size=54, ink=GREEN)
    sheet(c, 640, 400, 150, 190, 8, lines=4)
    okc(c, 650, 420, 46)
    drops(c, f)
    cloud(c, 100, 110, .9, "#b4bacb")
    leader(c, [(60, 170), (20, 190)], "#b4bacb", w=6, head=18)
    [c.stroke([(440 + i * 14, 296 + i * 24), (500 + i * 14, 288 + i * 24), (540 + i * 10, 300 + i * 24)], "#9fd0ee", w=6, smooth=True) for i in range(2)]


# initiative = sáng kiến, chủ động
@s("Part 3/2024/assets/vocabulary-initiative.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 350)
    for i, (n, x) in enumerate((("an", 440), ("cy", 560), ("max", 680))):
        a = dict(top="#c3cade", bottom="#9aa5c0")
        who(c, n, x, 540, 350, ("chin", "shrug", "down")[i], ("down", "shrug", "head")[i], ("think", "confused", "neutral")[i], look=-.7, **a)
    who(c, "kim", 210, 572, 450, "up", "hip", "happy", look=.3, legs="walk")
    bulb(c, 330, 100, 46)


# to express doubt = bày tỏ sự nghi ngờ
@s("Part 3/2024/assets/vocabulary-to-express-doubt.webp")
def _(c):
    blob(c)
    f = who(c, "max", 200, 700, 520, "down", (24, -4, "open"), "happy", look=.8)
    board(c, 330, 70, 560, 260)
    chart(c, 350, 90, 540, 240, (.1, .3, .6, 1), GREEN, 8, arrow=True)
    c.text((420, 110), "+900%", 30, color=RED)
    who(c, "cy", 640, 720, 560, "chin", "cross", "confused", look=-.8)
    say(c, 690, 86, 170, 104, (650, 148), "Hmm...?", size=36, ink=RED)


# scheduling mix-up = nhầm lẫn lịch trình
@s("Part 3/2024/assets/vocabulary-scheduling-mix-up.webp")
def _(c):
    full(c, "#eef3fc", "#d5dcea", 500)
    door(c, 400, 566, 170, 350, BLUE)
    box_(c, 335, 250, 465, 330, WHITE, 8)
    c.text((400, 275), "ROOM A", 28, color=NAVY)
    c.text((400, 306), "10:00", 28, color=RED)
    f = who(c, "hal", 190, 575, 400, "down", (20, -8, "grip"), "surprised", look=.9)
    x, y = f["hands"][1]
    sheet(c, x + 8, y - 34, 70, 84, 0, lines=0)
    c.text((x + 8, y - 34), "10:00", 21, color=RED)
    f = who(c, "ivy", 610, 575, 390, (20, -8, "grip"), "down", "surprised", look=-.9, jacket=GREEN)
    x, y = f["hands"][0]
    sheet(c, x - 8, y - 34, 70, 84, 0, lines=0)
    c.text((x - 8, y - 34), "10:00", 21, color=RED)
    who(c, "di", 80, 575, 370, "chin", "down", "confused", look=.9)
    who(c, "gus", 708, 575, 370, "down", "head", "confused", look=-.9)
    qm(c, 330, 90, 90, RED, 12)
    qm(c, 470, 90, 90, RED, -12)


# greet some visitors = chào đón một số khách
@s("Part 3/2024/assets/vocabulary-greet-some-visitors.webp")
def _(c):
    full(c, "#fdf3e6", "#e3bd92", 500)
    door(c, 640, 540, 150, 380, TEAL, open_=True)
    c.rrect(500, 560, 780, 590, RED, r=6, **F)
    f = who(c, "ivy", 230, 576, 430, "hip", "give", "happy", look=.9, lanyard=BLUE)
    g = who(c, "hal", 480, 576, 430, (25, 5, "open"), "down", "happy", look=-.9)
    who(c, "nan", 610, 580, 390, "down", "wave", "happy", look=-.9)
    luggage(c, 720, 588, 110, ORANGE)
    say(c, 250, 74, 230, 88, (240, 140), "Welcome!", size=38)
    plant(c, 70, 576, 170)


# close to = gần, sắp đến
@s("Part 3/2024/assets/vocabulary-close-to.webp")
def _(c):
    full(c, "#e3f1fb")
    c.poly(rect_pts(-5, 440, 805, 605), "#e58a5f", **F)
    [seg(c, -5, y, 805, y, WHITE, 5) for y in (490, 545)]
    [seg(c, x, 560, x, 90, NAVY, 14) for x in (560, 780)]
    c.rrect(545, 70, 795, 140, NAVY, r=8, **F)
    [c.poly(rect_pts(556 + i * 19, 80 + j * 25, 575 + i * 19, 105 + j * 25), WHITE if (i + j) % 2 else DARK, **F) for i in range(12) for j in range(2)]
    c.stroke([(560, 350), (670, 356), (780, 350)], RED, w=12, smooth=True)
    f = who(c, "jo", 420, 560, 420, "cheer", (28, -6, "open"), "happy", look=.9, legs="run", lean=6, sleeves="short", top=YELLOW)
    drops(c, f)
    speed(c, 280, 280, 4, 90, 40)
    c.rrect(40, 40, 470, 110, WHITE, r=20, **F)
    progress(c, 64, 75, 360, .95, 32)
    c.text((412, 76), "95%", 32, color=GREEN)


# understaffed = thiếu nhân lực, không đủ nhân viên
@s("Part 3/2024/assets/vocabulary-understaffed.webp")
def _(c):
    full(c, "#e6f3f4", "#cfe0e6", 490)
    c.rrect(60, 60, 200, 120, WHITE, r=10, **F)
    c.poly(rect_pts(120, 68, 140, 112), RED, **F)
    c.poly(rect_pts(108, 80, 152, 100), RED, **F)
    f = behind(c, "di", 150, 430, 400, "head", "phone", "worried", look=.8, coat="#dde6f3")
    x, y = f["hands"][1]
    phone(c, x + 4, y - 12, 60, 6, "#eaf2fd")
    drops(c, f, -1)
    desk(c, 30, 430, 300, "#7fc0cf")
    pile(c, 254, 430, 9, 60)
    for n, x, l, r, fc in (("gus", 370, "chin", "down", "pain"), ("nan", 470, "down", "chest", "tired"), ("bo", 575, "head", "down", "pain"), ("max", 675, "cross", "cross", "angry"), ("kim", 748, "down", "chin", "sad")):
        who(c, n, x, 580, 350, l, r, fc, look=-.9)
    [box_(c, 330 + i * 90, 90, 400 + i * 90, 180, "#dbe6ee", 8, "#b4c4d0") for i in range(4)]
    [c.text((365 + i * 90, 136), "?", 46, color="#9db1bf") for i in range(4)]


# afford = đủ khả năng chi trả, có thể cho phép bản thân
@s("Part 3/2024/assets/vocabulary-afford.webp")
def _(c):
    blob(c, "#e4f5ea")
    (a, b), (d, e) = balance(c, 480, 566, 380, 0, 210)
    sack(c, a, b + 2, 130, "#c9a06a")
    car(c, d, e + 2, 180, RED)
    okc(c, 480, 110, 44)
    ground(c, 130, 574, 100)
    who(c, "an", 130, 566, 420, "hip", "thumb", "happy", look=.9)


# sort out = giải quyết, sắp xếp ổn thỏa, làm rõ
@s("Part 3/2024/assets/vocabulary-sort-out.webp")
def _(c):
    blob(c)
    tangle(c, 170, 250, 130, RED, 9, 3)
    tangle(c, 170, 250, 110, BLUE, 9, 7)
    tangle(c, 170, 250, 96, YELLOW, 9, 11)
    ground(c, 400, 574, 110)
    who(c, "fay", 400, 566, 440, (24, -2, "open"), (24, 0, "open"), "smile", look=.7)
    for i, col in enumerate((RED, BLUE, YELLOW)):
        c.stroke([(270, 250), (300, 260 + i * 6)], col, w=9)
        c.stroke([(510, 262 + i * 5), (570, 180 + i * 76), (760, 180 + i * 76)], col, w=9, smooth=True)
        c.oval(760, 180 + i * 76, 20, 20, col, **F)
        tick(c, 760, 180 + i * 76, 20, WHITE)


# thorough = kỹ lưỡng, toàn diện, tỉ mỉ
@s("Part 3/2024/assets/vocabulary-thorough.webp")
def _(c):
    blob(c)
    ground(c, 330, 574, 300)
    car(c, 300, 566, 420, BLUE)
    clipb(c, 660, 300, 190, 420, 4, 8, "vvvvvvvv")
    f = who(c, "leo", 470, 580, 420, (20, 18, "grip"), "hip", "think", look=-.9, role="mechanic")
    x, y = f["hands"][0]
    mag(c, x - 62, y + 20, 56, -16)
    for x, y in ((180, 380), (290, 420)):
        sparkle(c, x, y, 16, WHITE)


# intact = còn nguyên vẹn, không bị hư hại
@s("Part 3/2024/assets/vocabulary-intact.webp")
def _(c):
    blob(c)
    c.rrect(60, 430, 740, 456, WOOD, r=8, **F)
    [c.poly(rect_pts(x - 10, 456, x + 10, 575), tint(WOOD, .2), **F) for x in (110, 690)]
    def vase(x, col):
        c.shape([(x - 26, 260), (x + 26, 260), (x + 20, 300), (x + 58, 360), (x + 34, 430), (x - 34, 430), (x - 58, 360), (x - 20, 300)], col, **F)
        c.poly(rect_pts(x - 50, 350, x + 50, 366), mix(col, WHITE, .5), **F)
    vase(400, TEAL)
    marks(c, 400, 330, -90, 120, 160, 7, 28, YELLOW, 8)
    okc(c, 480, 230, 34)
    for x, col, sd in ((190, RED, 1), (610, PURPLE, 2)):
        r = random.Random(sd)
        c.poly([(x - 50, 430), (x - 56, 380), (x - 30, 396), (x - 14, 366), (x + 10, 392), (x + 34, 372), (x + 54, 430)], col, **F)
        for k in range(6):
            a, b = x + r.randint(-84, 84), 420 - r.randint(0, 8)
            c.poly([(a, b - r.randint(16, 30)), (a + 20, b + 8), (a - 16, b + 8)], tint(col, .1 * (k % 3)), **F)
        xmark(c, x, 310, 34)


# justify = biện minh, chứng minh tính hợp lý
@s("Part 3/2024/assets/vocabulary-justify.webp")
def _(c):
    blob(c)
    ground(c, 210, 574, 120)
    who(c, "eva", 200, 566, 430, "chest", "point", "smile", look=.9, role="lady", jacket=TEAL)
    for i, y in enumerate((110, 230, 350)):
        c.rrect(370, y - 48, 590, y + 48, ("#dcebfa", "#e4f5ea", "#fff0d6")[i], r=16, **F)
        tick(c, 556, y, 32)
    bars(c, 396, 142, (24, 40, 60), 20, 10, (BLUE,))
    c.text((444, 230), "$", 66, color=GREEN)
    stars(c, 446, 350, 3, 20, 42)
    f = who(c, "gus", 690, 566, 430, "cross", "cross", "think", look=-.9, role="suit")
    qm(c, 690, 90, 60, RED, 0, "Why?")


# consist = bao gồm, cấu thành (consist of)
@s("Part 3/2024/assets/vocabulary-consist.webp")
def _(c):
    blob(c)
    c.oval(400, 300, 300, 262, "#ffffff", **F)
    c.stroke(ellipse_pts(400, 300, 300, 262, 70), ORANGE, w=9, closed=True)
    for i, (n, x, y) in enumerate((("jo", 240, 230), ("max", 400, 170), ("cy", 560, 230), ("an", 310, 340), ("bo", 490, 340))):
        bust(c, n, x, y, 66, "smile", "#dcebfa", hat_="hard")
    for n, x in (("kim", 330, ), ("leo", 470)):
        bust(c, n, x, 480, 58, "happy", "#fde0c4", hat_="beret")
    c.text((690, 545), "5 + 2", 50, color=NAVY)


# It's our best turnout yet = Đây là lần có đông người tham dự nhất từ trước đến nay
@s("Part 3/2024/assets/vocabulary-best-turnout-yet.webp")
def _(c):
    full(c, "#4a3f6b")
    c.rrect(220, 20, 580, 96, RED, r=12, **F)
    c.text((400, 58), "SOLD OUT", 54, color=WHITE)
    r = random.Random(12)
    ns = list(CAST)[:15]
    for j in range(4):
        for i in range(9 - j % 2):
            x, y, k = 48 + i * 88 + (j % 2) * 44, 170 + j * 86, 34
            n = ns[r.randint(0, 14)]
            a = CAST[n]
            c.poly(ellipse_pts(x, y + 72, 46, 44, 20, 180, 360) + [(x + 46, y + 110), (x - 46, y + 110)], (RED, BLUE, GREEN, YELLOW, PURPLE, TEAL, ORANGE)[r.randint(0, 6)], **F)
            head(c, x, y, 3.5, a["skin"], a["hair"], a["style"] if a["style"] != "bun" else "bob", ("happy", "laugh", "smile")[r.randint(0, 2)], r.uniform(-.5, .5), a.get("beard", False), a.get("glasses", False))
    c.poly(rect_pts(-5, 540, 805, 605), "#b9774a", **F)
    who(c, "ivy", 400, 598, 300, "cheer", "cheer", "laugh", look=.3, top="#fdf3e6", jacket=GOLD)


# streamlined = được tối giản, gọn gàng, hiệu quả hơn
@s("Part 3/2024/assets/vocabulary-streamlined.webp")
def _(c):
    split(c, "#fde8e4", "#e4f5ea")
    p = [(70, 120), (200, 90), (330, 150), (110, 250), (300, 280), (180, 380), (340, 420), (90, 470), (260, 530)]
    c.stroke(p, "#d99a94", w=6)
    [c.rrect(x - 40, y - 24, x + 40, y + 24, RED if i % 2 else ORANGE, r=8, **F) for i, (x, y) in enumerate(p)]
    [c.rrect(530, y - 40, 680, y + 40, GREEN, r=16, **F) for y in (150, 300, 450)]
    [tick(c, 605, y, 40, WHITE) for y in (150, 300, 450)]
    [leader(c, [(605, y), (605, y + 44)], GREEN, w=9, head=26) for y in (196, 346)]
    bolt(c, 740, 150, 90)
    c.oval(400, 300, 40, 40, NAVY, **F)
    leader(c, [(378, 300), (410, 300)], WHITE, w=10, head=24)


# run in = cuộc va chạm, bất đồng (a run-in)
@s("Part 3/2024/assets/vocabulary-run-in.webp")
def _(c):
    blob(c, "#fde4df")
    who(c, "gus", 230, 720, 560, "hip", (19, -8, "point"), "shout", look=.95, role="suit")
    who(c, "leo", 590, 720, 540, (20, 0, "open", 190), "hip", "angry", look=-.95)
    c.poly([(400 + (84 if i % 2 == 0 else 46) * math.cos(i * math.pi / 8), 150 + (84 if i % 2 == 0 else 46) * math.sin(i * math.pi / 8)) for i in range(16)], RED, **F)
    c.text((400, 150), "!!", 60, color=WHITE)
    cal(c, 90, 110, 130, 120, {8: "x"}, rows=3, cols=5)
    cloud(c, 660, 80, .9, "#9aa5c0")
    bolt(c, 660, 130, 60)


# novelty = sự mới lạ, điều thú vị lúc đầu
@s("Part 3/2024/assets/vocabulary-novelty.webp")
def _(c):
    blob(c, "#fff3d6")
    ground(c, 400, 574, 330)
    box(c, 540, 566, 200, 130, PURPLE, open_=True)
    robot(c, 540, 456, 190, arm=1)
    who(c, "kid", 260, 566, 340, "cheer", "cheer", "love", look=.9)
    marks(c, 540, 350, -90, 130, 170, 7, 26, YELLOW, 7)
    c.poly([(680 + (56 if i % 2 == 0 else 42) * math.cos(i * math.pi / 10), 180 + (56 if i % 2 == 0 else 42) * math.sin(i * math.pi / 10)) for i in range(20)], RED, **F)
    c.text((680, 180), "NEW", 32, color=WHITE)


# wear off = mất dần, phai đi, hết tác dụng
@s("Part 3/2024/assets/vocabulary-wear-off.webp")
def _(c):
    for i, (col, fc, k) in enumerate((("#fff0c8", "love", 1), ("#fdf4e2", "smile", .55), ("#eef0f5", "tired", .2))):
        a = 14 + i * 262
        c.rrect(a, 40, a + 250, 560, col, r=18, **F)
        who(c, "fay", a + 105, 545, 380, "clap" if i == 0 else "down", ("clap", "down", "chin")[i], fc, look=.7, top=mix("#c9cfdf", YELLOW, k))
        robot(c, a + 200, 545, 110, mix("#d5dbe9", RED, k), arm=1 if i == 0 else 0)
        for x, y, r in ((60, 110, 26), (190, 100, 20), (125, 76, 16))[:3 - i]:
            heart(c, a + x, y, r, mix(col, RED, k + .1))
    for x in (270, 532):
        leader(c, [(x - 10, 300), (x + 6, 300)], NAVY, w=11, head=28)


# glitch = lỗi kỹ thuật nhỏ, trục trặc tạm thời
@s("Part 3/2024/assets/vocabulary-glitch.webp")
def _(c):
    full(c, "#e9eef8", "#cfd8e8", 500)
    board(c, 270, 60, 750, 400, "#25306b", DARK)
    r = random.Random(6)
    for i in range(12):
        y = 80 + i * 26
        c.poly(rect_pts(286 + r.randint(0, 120), y, 460 + r.randint(0, 270), y + r.randint(6, 16)), (RED, TEAL, PURPLE, YELLOW, WHITE)[i % 5], **F)
    c.rrect(410, 170, 610, 300, RED, r=10, **F)
    c.text((510, 214), "ERROR", 46, color=WHITE)
    c.text((510, 262), "X_X", 40, color=WHITE)
    f = who(c, "leo", 150, 580, 430, "head", (22, 0, "grip"), "worried", look=.8, role="suit", jacket=TEAL)
    drops(c, f, -1)
    x, y = f["hands"][1]
    c.rrect(x - 8, y - 30, x + 12, y + 20, DARK, r=5, **F)
    crowd(c, 606, 5, 90, 3, 300, 780)


# makeover = cải tạo, thay đổi diện mạo
@s("Part 3/2024/assets/vocabulary-makeover.webp")
def _(c):
    split(c, "#d8d6d2", "#dff0fb")
    c.poly(rect_pts(-5, 520, 396, 605), "#b0aca6", **F)
    c.poly(rect_pts(404, 520, 805, 605), "#a9d9a0", **F)
    shop(c, 200, 530, 300, 330, "#b9b1a6", None, "#8f8a86", open_=False)
    c.poly([(90, 330), (110, 370), (96, 400), (124, 440)], "#8f8a86", **F)
    c.stroke([(100, 210), (130, 250), (112, 290), (140, 330)], "#7d776f", w=5)
    c.stroke([(280, 480), (300, 430), (270, 400)], "#5c5a66", w=4)
    trash(c, 60, 560, 60, "#8f8a86")
    shop(c, 600, 530, 300, 330, "#fbe3bd", "CAFE", RED, goods=lambda a, b, e, d: [flower(c, a + 30 + i * 46, d, 80, (RED, YELLOW, PINK)[i]) for i in range(3)])
    plant(c, 446, 556, 100)
    plant(c, 752, 556, 100)
    sparkles(c, [(470, 150), (740, 170), (600, 120)], ORANGE, 26)
    c.oval(400, 110, 42, 42, GREEN, **F)
    leader(c, [(376, 110), (412, 110)], WHITE, w=11, head=26)


# on the way out = sắp hết thời, đang lỗi thời
@s("Part 3/2024/assets/vocabulary-on-the-way-out.webp")
def _(c):
    full(c, "#fdf3e6", "#e3bd92", 500)
    door(c, 130, 540, 170, 380, BROWN, open_=True, inside="#8b93ad")
    c.rrect(60, 80, 200, 134, GREEN, r=8, **F)
    c.text((130, 107), "EXIT", 36, color=WHITE)
    mapp(c, 330, 400, 170, 130, 6, pins=((.3, -.1),))
    cute(c, 320, 410, 24, "sad")
    limbs(c, 330, 466, 100, 70, True)
    r = phone(c, 620, 330, 270, 0, "#dff0d3")
    pin(c, 640, 270, 70)
    c.stroke([(560, 400), (610, 340), (636, 280)], BLUE, w=8, smooth=True)
    cute(c, 612, 380, 26, "happy")
    limbs(c, 620, 466, 100, 76, False, up=True)
    leader(c, [(460, 210), (360, 190), (250, 210)], RED, w=10, head=30, dashed=True)


# give way to = nhường chỗ cho, bị thay thế bởi
@s("Part 3/2024/assets/vocabulary-give-way-to.webp")
def _(c):
    split(c, "#ddd9d2", "#dff0fb")
    c.poly(rect_pts(-5, 500, 396, 605), "#b0aca6", **F)
    c.poly(rect_pts(404, 500, 805, 605), "#c3cade", **F)
    factory(c, 180, 510, 260, "#a39c94", "#b9b4ae")
    c.stroke([(180, 340), (210, 390), (170, 430), (220, 500)], "#5c5a66", w=6)
    [c.poly([(x, 520), (x + 26, 494), (x + 44, 524)], "#8f8a86", **F) for x in (60, 120, 250, 300)]
    seg(c, 380, 60, 250, 60, YELLOW, 12)
    seg(c, 270, 60, 236, 260, DARK, 4)
    c.oval(232, 286, 34, 34, DARK, **F)
    marks(c, 214, 300, 160, 40, 70, 3, 30, ORANGE)
    c.poly(rect_pts(440, 260, 770, 510), "#e9eef8", **F)
    [c.rrect(456 + i * 78, 280, 522 + i * 78, 360, GLASS, r=4, **F) for i in range(4)]
    c.rrect(430, 200, 780, 262, PURPLE, r=8, **F)
    c.text((605, 231), "MALL", 42, color=WHITE)
    awning(c, 450, 760, 380, 34, RED)
    c.rrect(550, 420, 660, 510, "#5e7fb8", r=4, **F)
    seg(c, 605, 424, 605, 510, WHITE, 4)
    for n, x in (("kim", 490), ("jo", 720)):
        f = who(c, n, x, 590, 180, "low", "low", "happy")
        [bag(c, a, b + 40, 34, 36, (YELLOW, BLUE)[k]) for k, (a, b) in enumerate(f["hands"])]
    c.oval(400, 110, 40, 40, GREEN, **F)
    leader(c, [(378, 110), (412, 110)], WHITE, w=11, head=24)


# sense of the area = cảm nhận về khu vực, hiểu biết về nơi đó
@s("Part 3/2024/assets/vocabulary-sense-of-the-area.webp")
def _(c):
    blob(c)
    f = who(c, "kim", 180, 700, 540, "hip", "finger", "smile", look=.8)
    thought(c, 540, 230, 470, 380, (270, 210))
    c.stroke([(380, 250), (520, 240), (700, 260)], "#c3cade", w=26, smooth=True)
    c.stroke([(540, 100), (530, 240), (560, 380)], "#c3cade", w=26, smooth=True)
    shop(c, 440, 214, 84, 90, "#fbe3bd", None, RED)
    bush_tree(c, 640, 220, 90)
    bush_tree(c, 690, 224, 70)
    house(c, 450, 350, 90)
    bus(c, 640, 350, 110, BLUE)
    pin(c, 530, 236, 60)


# last through = kéo dài suốt, đủ dùng cho đến hết
@s("Part 3/2024/assets/vocabulary-last-through.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((640, 60, .7),))
    mountain(c, 640, 440, 300, 230)
    for i in range(4):
        x = 90 + i * 150
        battery(c, x, 110, 60, 110, (1, .8, .62, .45)[i], GREEN)
        c.text((x, 196), "Day " + str(i + 1), 24, color=NAVY)
        if i < 3:
            leader(c, [(x + 48, 110), (x + 86, 110)], NAVY, w=7, head=20)
    f = who(c, "leo", 250, 585, 340, "down", (9, 4, "grip"), "happy", look=.8, legs="walk", hat_="cap")
    x, y = f["hands"][1]
    phone(c, x + 4, y - 24, 80, 8, "#bff0cf")
    c.stroke([(560, 605), (600, 520), (560, 470), (640, 440)], "#e9d9b4", w=22, smooth=True)


# hurry = vội vàng, vội vã
@s("Part 3/2024/assets/vocabulary-hurry.webp")
def _(c):
    full(c, "#e3f1fb")
    city(c, 420, "#cfdcf0", 5)
    road(c, 420)
    bus(c, 620, 530, 400, GREEN)
    speed(c, 400, 400, 3, 60, 40, WHITE)
    f = who(c, "hal", 230, 580, 420, (18, 8, "fist"), (25, -6, "open"), "shout", look=.9, legs="run", lean=7)
    drops(c, f, -1)
    x, y = f["hands"][0]
    case_(c, x - 6, y + 66, 80)
    clock_(c, 90, 100, 62, 8, 59)
    sheet(c, 100, 330, 44, 56, -20, 3)
    sheet(c, 60, 420, 44, 56, 24, 3)


# close by = ở gần, ngay gần đó
@s("Part 3/2024/assets/vocabulary-close-by.webp")
def _(c):
    outdoor(c, 440, sun_=(90, 90), clouds=((300, 80, .8),))
    shop(c, 590, 540, 270, 330, "#fbe3bd", "COFFEE", BROWN, goods=lambda a, b, e, d: mug(c, (a + e) / 2 - 8, d - 16, 60, RED))
    who(c, "di", 220, 575, 420, "down", "point", "happy", look=.9)
    leader(c, [(330, 560), (420, 560)], RED, w=11, head=32)
    c.rrect(316, 470, 440, 524, WHITE, r=14, **F)
    c.text((378, 497), "30 m", 34, color=RED)
    pin(c, 590, 170, 80)


# rumor = tin đồn
@s("Part 3/2024/assets/vocabulary-rumor.webp")
def _(c):
    blob(c, "#efe8fb")
    ground(c, 400, 574, 350)
    for i, (n, x, fc) in enumerate((("cy", 130, "smile"), ("jo", 300, "surprised"), ("di", 480, "smile"), ("max", 660, "surprised"))):
        who(c, n, x, 566, 390, "ear" if i % 2 else "down", (7, -11, "open", -80) if i < 3 else "cheek", fc, look=.9 if i in (0, 1, 2) else -.8)
    for i, (x, r) in enumerate(((214, 34), (390, 48), (566, 66))):
        say(c, x, 150 - i * 20, r * 2.3, r * 1.5, (x - 10, 210 - i * 6), None, WHITE)
        c.text((x, 150 - i * 20), ("psst", "psst!", "PSST!!")[i], (24, 32, 42)[i], color=PURPLE)


# aspiring = có khát vọng, đang phấn đấu trở thành
@s("Part 3/2024/assets/vocabulary-aspiring.webp")
def _(c):
    room(c, "#f6e6ef", "#d9b9a0", 500)
    c.rrect(410, 50, 740, 560, GOLD, r=30, **F)
    c.rrect(428, 68, 722, 542, "#4a3f6b", r=20, **F)
    c.poly([(545, 68), (605, 68), (690, 542), (460, 542)], "#7d6f94", **F)
    who(c, "di", 575, 540, 400, "wave", "hip", "happy", look=-.5, top=RED, skirt=RED)
    stars(c, 575, 100, 3, 18, 50)
    [sparkle(c, x, y, 18) for x, y in ((470, 220), (690, 260), (480, 400))]
    who(c, "di", 220, 580, 420, "hip", "wave", "smile", look=.8, top="#9fb2cf", bottom="#59607e")
    book(c, 70, 540, 90, 60, PURPLE, 0)


# overseas = ở nước ngoài, hải ngoại
@s("Part 3/2024/assets/vocabulary-overseas.webp")
def _(c):
    full(c, "#a9d8f0")
    [c.stroke([(x, y), (x + 18, y - 8), (x + 36, y), (x + 54, y - 8)], WHITE, w=4, smooth=True) for x, y in ((330, 480), (420, 420), (380, 200), (450, 330), (60, 90))]
    c.shape([(-40, 190), (120, 170), (250, 230), (270, 360), (190, 470), (150, 640), (-40, 640)], "#a9d9a0", **F)
    c.shape([(840, 60), (640, 70), (540, 160), (560, 290), (640, 380), (660, 520), (840, 600)], "#f0dba6", **F)
    tower(c, 690, 250, 60, 120, BLUE, 2, door_=False)
    tower(c, 750, 260, 50, 170, PURPLE, 2, door_=False)
    house(c, 90, 290, 120)
    curve(c, (190, 250), (600, 230), -170, RED, 7, 26, True)
    plane(c, 400, 120, 200, 2)
    who(c, "kim", 660, 575, 250, "cheer", "down", "happy", look=-.8)
    luggage(c, 740, 575, 100, ORANGE)
    who(c, "nan", 110, 560, 220, "down", "wave", "smile", look=.9)


# audition = buổi thử giọng, thử vai
@s("Part 3/2024/assets/vocabulary-audition.webp")
def _(c):
    stage(c, spot=400)
    f = who(c, "eva", 400, 520, 340, "wave", (4, -1, "grip"), "laugh", look=.3)
    x, y = f["hands"][1]
    mic(c, x - 4, y - 22, 62, -16)
    box_(c, 372, 296, 428, 336, WHITE, 4)
    c.text((400, 316), "12", 30, color=RED)
    note(c, 260, 220, 46, YELLOW)
    note(c, 520, 190, 40, YELLOW)
    c.poly(rect_pts(120, 540, 680, 605), "#7d4c26", **F)
    crowd(c, 560, 3, 116, 5, 150, 650, colors=(NAVY, RED, TEAL))
    [box_(c, x - 30, 556, x + 30, 598, WHITE, 5) for x in (230, 570)]
    c.text((230, 577), "9", 32, color=GREEN)
    c.text((570, 577), "10", 32, color=GREEN)


# all booked up = hết chỗ, kín lịch
@s("Part 3/2024/assets/vocabulary-all-booked-up.webp")
def _(c):
    full(c, "#fdf3e6")
    cal(c, 560, 190, 360, 290, {i: RED for i in range(31)}, NAVY, "JULY", nums=True)
    f = behind(c, "bo", 200, 420, 420, "phone", "shrug", "sad", look=.8, role="waiter")
    x, y = f["hands"][0]
    phone(c, x - 4, y - 14, 64, -8)
    desk(c, -20, 420, 820)
    c.rrect(470, 356, 660, 420, RED, r=10, **F)
    c.text((565, 388), "FULL", 44, color=WHITE)
    bell(c, 380, 398, 22)


# last longer = bền hơn, kéo dài hơn
@s("Part 3/2024/assets/vocabulary-last-longer.webp")
def _(c):
    split(c, "#eceff6", "#e4f5ea")
    battery(c, 200, 270, 150, 260, .1, RED)
    cute(c, 200, 250, 26, "sad")
    c.text((200, 480), "2 days", 44, color=RED)
    battery(c, 600, 250, 150, 260, .8, GREEN)
    cute(c, 600, 260, 28, "happy", WHITE)
    limbs(c, 600, 380, 120, 60, True, up=True)
    c.text((600, 500), "10 days", 44, color=GREEN)
    speed(c, 490, 230, 3, 50, 40)
    okc(c, 720, 120, 40)


# cost breakdown = bảng phân tích chi phí
@s("Part 3/2024/assets/vocabulary-cost-breakdown.webp")
def _(c):
    blob(c)
    pie(c, 530, 260, 180, (55, 25, 12, 8), (BLUE, ORANGE, GREEN, YELLOW), pull=0, hole=.42)
    c.text((530, 260), "$1,450", 36, color=NAVY)
    for i, (t, p) in enumerate((("Labor", "$800"), ("Wood", "$400"), ("Paint", "$150"), ("Permit", "$100"))):
        x = 320 + (i % 2) * 240
        y = 500 + (i // 2) * 52
        c.rrect(x, y - 15, x + 30, y + 15, (BLUE, ORANGE, GREEN, YELLOW)[i], r=6, **F)
        c.text((x + 42, y), t, 26, color=NAVY, anchor="lm")
        c.text((x + 210, y), p, 26, color=RED, anchor="rm")
    ground(c, 150, 574, 110)
    f = who(c, "max", 150, 566, 440, "hip", "point", "smile", look=.8, role="worker")


# breakdown = bảng phân tích chi tiết; sự cố
@s("Part 3/2024/assets/vocabulary-breakdown.webp")
def _(c):
    split(c, "#e4f1fb", "#e8e4de")
    pie(c, 200, 230, 130, (45, 30, 25), (BLUE, ORANGE, GREEN), pull=1)
    for i, (t, col) in enumerate((("45%", BLUE), ("30%", ORANGE), ("25%", GREEN))):
        c.rrect(60, 420 + i * 50, 96, 456 + i * 50, col, r=6, **F)
        seg(c, 114, 438 + i * 50, 240, 438 + i * 50, "#b9c6de", 9)
        c.text((330, 438 + i * 50), t, 30, color=NAVY)
    c.poly(rect_pts(404, 470, 805, 605), "#8b93ad", **F)
    car(c, 640, 520, 260, RED)
    c.poly([(716, 448), (756, 344), (774, 350), (742, 456)], tint(RED, .18), **F)
    for x, y, r in ((716, 336, 22), (690, 286, 32), (724, 222, 42)):
        c.oval(x, y, r, r * .85, "#8f8d96", **F)
    f = who(c, "an", 474, 588, 310, "hip", "phone", "worried", look=.7)
    x, y = f["hands"][1]
    phone(c, x + 4, y - 11, 52, 6)
    regrip(c, f, 1)
    drops(c, f, -1)
    c.poly([(640, 594), (672, 534), (704, 594)], "#c9423a", **F)
    c.poly([(656, 586), (672, 556), (688, 586)], WHITE, **F)


# devise = nghĩ ra, lên kế hoạch
@s("Part 3/2024/assets/vocabulary-devise.webp")
def _(c):
    blob(c)
    board(c, 210, 60, 600, 360)
    ring(c, 270, 290, 24, color=BLUE, w=8)
    xmark(c, 350, 280, 34)
    xmark(c, 420, 150, 34)
    c.stroke([(300, 280), (350, 200), (430, 250), (480, 170), (540, 130)], GREEN, w=9, smooth=True)
    leader(c, [(500, 156), (556, 110)], GREEN, w=9, head=28)
    star(c, 562, 100, 20)
    ground(c, 400, 574, 340)
    f = who(c, "eva", 130, 566, 420, "hip", (21, -6, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    pen(c, x + 58, y - 51, 70, 140, RED)
    who(c, "jo", 640, 566, 420, "point", "chin", "think", look=-.8)
    who(c, "nan", 734, 566, 380, "down", "clap", "happy", look=-.8)
    bulb(c, 690, 80, 38)


# unveil = tiết lộ, ra mắt
@s("Part 3/2024/assets/vocabulary-unveil.webp")
def _(c):
    full(c, "#efe6f7", "#c9b3a0", 490)
    c.rrect(330, 400, 470, 560, "#e6e1ee", r=4, **F)
    c.rrect(314, 386, 486, 410, "#d3ccdf", r=4, **F)
    star(c, 400, 260, 112, GOLD)
    star(c, 400, 260, 60, mix(GOLD, WHITE, .5))
    sparkles(c, [(300, 160), (500, 150), (400, 100)], ORANGE, 20)
    c.shape([(500, 170), (610, 230), (690, 330), (640, 420), (560, 380), (520, 420), (490, 380), (520, 280)], RED, **F)
    c.stroke([(530, 220), (560, 300), (540, 380)], tint(RED, .2), w=6, smooth=True)
    c.stroke([(580, 250), (620, 320), (600, 390)], tint(RED, .2), w=6, smooth=True)
    who(c, "hal", 700, 580, 420, (12, -2, "grip"), "hip", "happy", look=-.7, role="suit")
    for n, x, l, r in (("di", 70, "clap", "clap"), ("max", 180, "cheek", "cheek")):
        who(c, n, x, 580, 380, l, r, "surprised" if n == "max" else "love", look=.9)
    seg(c, 280, 470, 280, 575, GOLD, 8)
    seg(c, 520, 470, 520, 575, GOLD, 8)
    c.stroke([(280, 474), (400, 520), (520, 474)], RED, w=9, smooth=True)


# informal = thân mật, không chính thức
@s("Part 3/2024/assets/vocabulary-informal.webp")
def _(c):
    room(c, "#fff1dc", "#dcb58a", 440)
    window(c, 640, 150, 190, 180)
    plant(c, 72, 480, 150)
    for x, by, q, col in ((400, 516, .84, PURPLE), (190, 580, 1, ORANGE), (610, 580, 1, TEAL)):
        c.shape([(x - 110 * q, by), (x - 120 * q, by - 100 * q), (x - 50 * q, by - 180 * q), (x + 50 * q, by - 180 * q), (x + 120 * q, by - 100 * q), (x + 110 * q, by)], col, **F)
    f = who(c, "leo", 190, 590, 420, (18, 4, "grip"), "shrug", "laugh", look=.8, legs="sit", bottom="#7a9ad0", top=RED)
    x, y = f["hands"][0]
    mug(c, x - 6, y + 14, 44, BLUE)
    f = who(c, "ivy", 610, 590, 420, "up", (16, 6, "grip"), "happy", look=-.8, legs="sit", bottom=NAVY, top=YELLOW)
    x, y = f["hands"][1]
    mug(c, x + 6, y + 14, 44, GREEN)
    f = who(c, "jo", 400, 520, 370, "shrug", (18, 4, "grip"), "laugh", look=.3, legs="sit", bottom="#59607e", top="#f3f6fc")
    x, y = f["hands"][1]
    mug(c, x + 6, y + 14, 40, RED)
    c.oval(400, 560, 90, 24, WOOD, **F)
    cookie(c, 370, 550, 16)
    cookie(c, 410, 556, 16)
    cookie(c, 440, 548, 16)


# reaction = phản ứng
@s("Part 3/2024/assets/vocabulary-reaction.webp")
def _(c):
    full(c, "#eef0f8", "#c9b3a0", 490)
    frame(c, 400, 190, 320, 240, GOLD, "hills")
    [c.poly([(x - 14, 20), (x + 14, 20), (x + 34, 60), (x - 34, 60)], STEEL, **F) for x in (400,)]
    for n, x, l, r, fc, d, h in (("kim", 101, "cheek", "cheek", "surprised", 1, 380), ("pop", 230, "clap", "clap", "happy", .9, 380), ("di", 370, "chest", "chest", "love", .1, 330), ("bo", 500, "cheer", "cheer", "laugh", -.3, 340), ("nan", 620, "chest", "down", "cry", -.9, 350), ("jo", 706, "down", "head", "surprised", -.9, 390)):
        who(c, n, x, 585, h, l, r, fc, look=d)


# grant = khoản tài trợ
@s("Part 3/2024/assets/vocabulary-grant.webp")
def _(c):
    blob(c, "#e4f5ea")
    ground(c, 400, 574, 360)
    hall(c, 190, 566, 300, sign="ARTS FUND")
    r = easel(c, 660, 566, 170, 170)
    c.poly(rect_pts(r[0] + 10, r[1] + 80, r[2] - 10, r[3] - 10), GREEN, **F)
    c.oval(r[0] + 50, r[1] + 50, 20, 20, YELLOW, **F)
    f = who(c, "bo", 520, 566, 400, (24, 4, "open", 170), "cheer", "laugh", look=-.8, role="artist")
    x, y = f["hands"][0]
    sack(c, x - 22, y + 4, 120)
    curve(c, (150, 350), (290, 220), -60, GREEN, 11, 32)
    cert(c, 330, 110, 150, -6)


# awareness = nhận thức, ý thức
@s("Part 3/2024/assets/vocabulary-awareness.webp")
def _(c):
    full(c, "#dff0fb", "#8fd0ee", 440)
    c.poly(rect_pts(420, 80, 760, 330), "#1f6fa3", **F)
    box_(c, 412, 72, 768, 338, "#1f6fa3", 8, WHITE, 8)
    fish(c, 590, 190, 130, ORANGE)
    bottle(c, 500, 310, 80, "#c9e6f5", WHITE)
    bag(c, 690, 310, 60, 70, WHITE)
    c.stroke(ellipse_pts(560, 190, 16, 46, 20), WHITE, w=4, closed=True)
    [seg(c, x, 338, x, 480, BROWN, 12) for x in (460, 720)]
    f = who(c, "eva", 190, 580, 430, "hip", (21, -7, "grip"), "shout", look=.9, top=GREEN)
    x, y = f["hands"][1]
    horn(c, x + 14, y - 12, 62, -10, RED)
    r = [(390, "jo"), (510, "di"), (630, "an"), (740, "cy")]
    for i, (X, n) in enumerate(r):
        bust(c, n, X, 520, 50, "surprised" if i % 2 else "think", "#eaf5fd", -.8)
        bulb(c, X, 430, 20)


# threat = mối đe dọa
@s("Part 3/2024/assets/vocabulary-threat.webp")
def _(c):
    full(c, "#c9d6ea")
    [cloud(c, x, y, k, "#74829f") for x, y, k in ((130, 70, 1.3), (330, 50, 1.2))]
    bolt(c, 330, 140, 100)
    c.poly(rect_pts(480, 470, 805, 605), "#e3cf9a", **F)
    house(c, 590, 480, 130, "#fbe3bd", RED)
    house(c, 720, 490, 130, "#dcebfa", BLUE)
    c.shape([(-20, 610), (-20, 330), (120, 220), (300, 170), (430, 230), (470, 330), (430, 300), (370, 310), (390, 400), (470, 500), (560, 560), (560, 610)], "#3f8fc4", **F)
    c.stroke([(120, 226), (300, 176), (430, 236), (468, 326)], WHITE, w=20, smooth=True)
    c.stroke([(60, 420), (200, 330), (330, 380)], "#7cc4e4", w=12, smooth=True)
    c.stroke([(80, 520), (240, 440), (380, 510)], "#7cc4e4", w=12, smooth=True)
    [c.oval(x, y, 9, 9, WHITE, **F) for x, y in ((470, 210), (500, 260), (450, 180), (490, 330))]
    who(c, "di", 560, 595, 170, "cheek", "cheek", "surprised", look=-.9)
    who(c, "hal", 680, 595, 180, "wave", "cheer", "shout", look=-.9, legs="run")


# preliminary = sơ bộ, ban đầu
@s("Part 3/2024/assets/vocabulary-preliminary.webp")
def _(c):
    blob(c)
    f = behind(c, "ivy", 210, 420, 440, "chin", (18, 14, "grip"), "think", look=.8, coat="#eef3fb", glasses=True)
    desk(c, 40, 420, 760, "#a9c6e6")
    scope_ = None
    seg(c, 330, 410, 420, 410, NAVY, 16)
    c.poly([(402, 408), (420, 408), (420, 270), (402, 270)], NAVY, **F)
    seg(c, 340, 300, 410, 260, NAVY, 26)
    seg(c, 324, 380, 400, 380, STEEL, 10)
    clipb(c, 600, 250, 230, 300, 4, 0)
    for i in range(6):
        x = 512 + i * 27
        if i < 2:
            c.rrect(x, 330 - i * 22, x + 19, 360, GREEN, r=3, **F)
        else:
            c.stroke(rr(x, 330 - i * 22, x + 19, 360, 3), "#b4c0d8", w=3, closed=True)
    progress(c, 520, 214, 700, .3, 20)
    c.text((612, 174), "Results 1/3", 28, color=NAVY)


# sales forecasting = dự báo doanh số
@s("Part 3/2024/assets/vocabulary-sales-forecasting.webp")
def _(c):
    blob(c)
    board(c, 250, 60, 770, 420)
    p = [(300, 350), (360, 310), (420, 330), (480, 260)]
    seg(c, 290, 380, 740, 380, GREY, 5)
    seg(c, 290, 100, 290, 380, GREY, 5)
    c.stroke(p, BLUE, w=9)
    [c.oval(x, y, 10, 10, BLUE, **F) for x, y in p]
    c.poly(rect_pts(484, 90, 744, 378), "#fff3d6", **F)
    c.poly([(480, 260), (730, 110), (730, 230)], "#ffe1a6", **F)
    leader(c, [(480, 260), (600, 220), (724, 160)], ORANGE, w=9, head=28, dashed=True)
    seg(c, 482, 90, 482, 380, "#c3cade", 3)
    for i, t in enumerate(("JAN", "FEB", "MAR", "APR", "MAY", "JUN")):
        c.text((312 + i * 80, 400), t, 20, color=NAVY if i < 3 else ORANGE)
    ground(c, 140, 574, 110)
    who(c, "fay", 140, 566, 430, "hip", "point", "smile", look=.9, jacket=NAVY, top="#fdf3e6")
    c.oval(600, 500, 62, 62, "#b9a6f0", **F)
    c.oval(582, 480, 18, 14, WHITE, **F)
    c.poly([(550, 570), (650, 570), (636, 540), (564, 540)], BROWN, **F)
    bars(c, 574, 526, (14, 26, 40), 14, 6, (WHITE,))


# left over = còn lại, dư lại (sau khi dùng)
@s("Part 3/2024/assets/vocabulary-left-over.webp")
def _(c):
    room(c, "#fff1dc", "#dcb58a", 440)
    c.poly([(60, 430), (740, 430), (790, 605), (10, 605)], WOOD, **F)
    box_(c, 250, 440, 550, 590, "#e9d2a4", 8, "#caa766", 5)
    c.oval(400, 516, 120, 60, "#f7ecd2", **F)
    for d, k in ((20, 0), (-30, 1)):
        with turn(c, 400, 516, 0):
            c.poly([(400, 516), (400 + 118 * math.cos(math.radians(d)), 516 + 58 * math.sin(math.radians(d))), (400 + 118 * math.cos(math.radians(d - 40)), 516 + 58 * math.sin(math.radians(d - 40)))], "#f3b548", **F)
    for x, y in ((470, 510), (480, 480), (440, 470), (500, 530)):
        c.oval(x, y - 4, 9, 7, RED, **F)
    for i in range(3):
        c.oval(350 + i * 12, 530 - (i % 2) * 20, 4, 3, "#caa766", **F)
    behind(c, "max", 160, 430, 340, "chest", "down", "yum", look=.5)
    behind(c, "di", 640, 430, 330, "down", "chest", "sleep", look=-.5)
    behind(c, "an", 400, 430, 330, "shrug", "shrug", "happy", look=.2)
    [plate(c, x, 560, 90) for x in (130, 670)]


# on the line = bị đặt cược, đang bị đe dọa
@s("Part 3/2024/assets/vocabulary-on-the-line.webp")
def _(c):
    full(c, "#e4ebf8")
    [cloud(c, x, y, k) for x, y, k in ((120, 80, .9), (690, 110, .8))]
    city(c, 605, "#cfdcf0", 7, hmin=60, hmax=150)
    for x0, x1 in ((-5, 165), (635, 805)):
        c.poly(rect_pts(x0, 440, x1, 605), "#8fa3c9", **F)
        c.poly(rect_pts(x0 - 8, 428, x1 + 8, 446), "#6f84b0", **F)
        [c.poly(rect_pts(a, b, a + 24, b + 26), "#dfe8f6", **F) for a in ((20, 66, 112) if x0 < 0 else (660, 706, 752)) for b in (470, 520)]
    c.stroke([(150, 434), (280, 456), (400, 468), (520, 458), (640, 434)], "#c9a06a", w=10, smooth=True)
    [seg(c, x, y - 5, x + 8, y + 5, "#8d6a38", 3) for x, y in ((200, 443), (240, 450), (290, 457), (340, 463), (460, 463), (500, 460))]
    [c.stroke([(558, 450), (570, 450 + d), (584, 450 + 1.8 * d)], "#c9a06a", w=4, smooth=True) for d in (-12, 12, 20)]
    marks(c, 566, 446, -90, 22, 42, 3, 30, RED, 5)
    f = who(c, "hal", 400, 474, 350, (25, 2, "grip"), (25, 2, "grip"), "worried", look=.7, role="suit", legs="walk")
    drops(c, f, -1)
    drops(c, f, 1)
    y = f["hands"][0][1]
    seg(c, 190, y, 610, y, BROWN, 9)
    seg(c, 206, y, 206, y + 40, STEEL, 4)
    seg(c, 594, y, 594, y + 40, STEEL, 4)
    case_(c, 206, y + 104, 86)
    c.rrect(552, y + 38, 636, y + 98, WHITE, r=7, **F)
    c.stroke(rr(552, y + 38, 636, y + 98, 7), RED, w=5, closed=True)
    c.text((594, y + 69), "JOB", 34, color=RED)


# spotlighting = chiếu đèn sân khấu vào; làm nổi bật một vấn đề trước công chúng
@s("Part 3/2024/assets/vocabulary-spotlighting.webp")
def _(c):
    full(c, "#1f2a55", "#2b3769", 480)
    c.poly([(150, 130), (180, 90), (690, 440), (300, 560)], "#5c659a", **F)
    c.oval(500, 500, 220, 66, "#fff1b8", **F)
    with turn(c, 130, 90, 36):
        c.rrect(60, 50, 170, 130, STEEL, r=12, **F)
        c.rrect(160, 40, 184, 140, DARK, r=6, **F)
    turtle(c, 500, 510, 220, GREEN)
    c.stroke(ellipse_pts(596, 440, 34, 14, 24, ), WHITE, w=5, closed=True)
    [bottle(c, x, 530, 66, "#c9e6f5", WHITE) for x in (380, 640)]
    bag(c, 330, 540, 50, 54, WHITE)
    crowd(c, 606, 6, 90, 5, 40, 420)
    f = None
    camera(c, 700, 300, 90)
    tripod(c, 700, 330, 560)
    clapper(c, 720, 130, 110, -8)


# advocate = người ủng hộ, vận động
# advocate = người ủng hộ / ủng hộ
@s("Part 3/2024/assets/vocabulary-advocate.webp", "Part 7/2022/assets/vocabulary-advocate.webp")
def _(c):
    blob(c)
    ground(c, 400, 574, 350)
    f = who(c, "ivy", 230, 566, 450, (12, -12, "grip"), (21, -5, "grip"), "shout", look=.9, role="lady", jacket=ORANGE)
    x, y = f["hands"][1]
    horn(c, x + 14, y - 12, 64, -8, RED)
    marks(c, x + 60, y - 20, -8, 60, 100, 3, 24, RED, 7)
    x, y = f["hands"][0]
    sign(c, x, y + 10, 160, "SCHOOL\nFOR ALL", BLUE, WHITE, size=32)
    for n, x, fc in (("boy", 480, "happy"), ("girl", 590, "laugh"), ("kid", 700, "happy")):
        f = who(c, n, x, 566, 270, (3, 16, "grip"), (3, 16, "grip"), fc, look=-.6)
        book(c, x, 440, 62, 50, (RED, YELLOW, GREEN)[["boy", "girl", "kid"].index(n)])
    heart(c, 590, 180, 34)


# justified = có lý do chính đáng, được biện hộ
@s("Part 3/2024/assets/vocabulary-justified.webp")
def _(c):
    blob(c, "#fdeae6")
    f = behind(c, "leo", 620, 400, 400, "head", "shrug", "worried", look=-.8, role="clerk")
    drops(c, f)
    desk(c, 470, 400, 790)
    ground(c, 220, 574, 160)
    f = who(c, "di", 180, 566, 440, "hip", "point", "angry", look=.9)
    c.poly([(330, 566), (470, 566), (480, 460), (320, 470)], "#c9955c", **F)
    c.stroke([(340, 474), (370, 520), (350, 550)], "#7d5a2c", w=5)
    c.stroke([(460, 464), (430, 500), (450, 540)], "#7d5a2c", w=5)
    [c.poly([(x, 566), (x + 18, 540), (x + 36, 566)], TEAL, **F) for x in (296, 470, 260)]
    receipt(c, 480, 200, 110, 150, [("Vase", "$80")], "PAID")
    tick(c, 330, 130, 64)
    say(c, 330, 120, 150, 110, (240, 190), None)
    tick(c, 330, 120, 60)


# nowadays = ngày nay, hiện nay
@s("Part 3/2024/assets/vocabulary-nowadays.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 270, 605), "#e4ddcf", **F)
    c.poly(rect_pts(276, -5, 805, 605), "#e3f1fb", **F)
    f = who(c, "pop", 130, 575, 340, (11, 13, "grip"), (11, 13, "grip"), "neutral", look=.3, top="#a89c88", bottom="#8a806f", hat_=None)
    c.poly([(56, 370), (130, 382), (204, 370), (204, 460), (130, 472), (56, 460)], "#f7f2e6", **F)
    [seg(c, 70, 396 + i * 16, 120, 400 + i * 16, "#b9ae98", 4) for i in range(4)]
    [seg(c, 140, 400 + i * 16, 190, 396 + i * 16, "#b9ae98", 4) for i in range(4)]
    c.text((130, 80), "1970", 48, color="#a89c88")
    box_(c, 460, 30, 620, 130, WHITE, 10)
    c.poly(rect_pts(460, 30, 620, 58), RED, **F)
    c.text((540, 94), "TODAY", 34, color=NAVY)
    for i, (n, x) in enumerate((("kim", 340), ("jo", 458), ("fay", 576), ("an", 694))):
        f = who(c, n, x, 575, 370, "down", (7, 6, "grip"), ("laugh", "smile", "surprised", "happy")[i], look=.5)
        X, Y = f["hands"][1]
        phone(c, X + 2, Y - 18, 64, 6, "#bfe0f7")
        q = (heart, )[0]
        c.oval(X + 24, Y - 90, 24, 24, (RED, BLUE, GREEN, PURPLE)[i], **F)
        (heart(c, X + 24, Y - 90, 13, WHITE) if i == 0 else tick(c, X + 24, Y - 90, 22, WHITE) if i == 2 else c.text((X + 24, Y - 90), "@" if i == 1 else "f", 26, color=WHITE))


# soap mixture = hỗn hợp xà phòng
@s("Part 3/2024/assets/vocabulary-soap-mixture.webp")
def _(c):
    full(c, "#dff0f3", "#bcdde2", 330)
    [seg(c, x, -5, x, 330, WHITE, 4) for x in range(60, 800, 110)]
    [seg(c, -5, y, 805, y, WHITE, 4) for y in range(60, 330, 90)]
    bucket(c, 400, 560, 250, BLUE, "#d9eefb")
    r = random.Random(5)
    for i in range(26):
        x = 400 + r.randint(-120, 120)
        y = 330 - abs(r.gauss(0, 34))
        c.oval(x, y, r.randint(14, 30), r.randint(14, 28), mix("#ffffff", "#cfe8f7", r.random() * .6), **F)
    for x, y, q in ((250, 190, 20), (560, 150, 26), (480, 90, 14), (300, 100, 12)):
        c.stroke(ellipse_pts(x, y, q, q, 24), "#7fb8dc", w=4, closed=True)
        c.oval(x - q * .3, y - q * .3, q * .2, q * .2, WHITE, **F)
    seg(c, 500, 80, 420, 330, WOOD, 16)
    hand(c, 506, 70, 9, 200, "grip", SKIN[1])
    c.tube([(620, -20), (514, 62)], 36, 26, TEAL, **F)
    bottle(c, 130, 560, 200, GREEN, WHITE)
    c.oval(130, 470, 18, 18, "#bfe3f7", **F)
    c.rrect(600, 500, 720, 560, YELLOW, r=10, **F)
    c.poly(rect_pts(600, 500, 720, 516), GREEN, **F)
    [c.oval(x, y, 5, 4, tint(YELLOW, .15), **F) for x, y in ((630, 534), (660, 544), (690, 530))]


# dry = khô
@s("Part 3/2024/assets/vocabulary-dry.webp")
def _(c):
    full(c, "#fde3b8", "#d9a566", 360)
    sun(c, 640, 120, 62, ORANGE)
    r = random.Random(4)
    for y0, y1, n in ((360, 420, 9), (420, 500, 7), (500, 605, 5)):
        w = 800 / n
        for i in range(n + 1):
            a = i * w - w / 2 + r.randint(-12, 12)
            c.stroke([(a, y0), (a + r.randint(-24, 24), (y0 + y1) / 2), (a + r.randint(-20, 20), y1)], "#8d5a2c", w=5)
        c.stroke([(i * 80, y0 + r.randint(-7, 7)) for i in range(11)], "#8d5a2c", w=5)
    c.tube([(170, 480), (180, 360), (160, 250)], 34, 18, "#8d6a4a", **F)
    [c.tube([(170, a), b, d], 14, 6, "#8d6a4a", **F) for a, b, d in ((340, (100, 270), (70, 190)), (300, (230, 230), (270, 160)), (260, (130, 190), (140, 120)))]
    f = who(c, "an", 470, 575, 380, "head", (18, 10, "grip"), "tired", look=.6)
    drops(c, f)
    x, y = f["hands"][1]
    with turn(c, x, y, 150):
        bottle(c, x, y + 40, 90, "#c9e6f5", BLUE)
    c.oval(x + 26, y + 80, 4, 6, "#5fb0e6", **F)


# strange = lạ lùng, kỳ quặc
@s("Part 3/2024/assets/vocabulary-strange.webp")
def _(c):
    outdoor(c, 430, sun_=None)
    lamppost(c, 90, 480, 300)
    fish(c, 520, 300, 260, ORANGE)
    [c.tube([(500 + k * 26, 370), (490 + k * 36, 470), (490 + k * 40, 550)], 13, 11, BLUE, **F) for k in (-1, 1)]
    [c.oval(496 + k * 40, 556, 26, 11, RED, **F) for k in (-1, 1)]
    c.rrect(548, 218, 636, 236, DARK, r=6, **F)
    c.rrect(566, 146, 620, 226, DARK, r=4, **F)
    c.poly(rect_pts(566, 200, 620, 214), RED, **F)
    umbrella(c, 700, 250, 90, PURPLE, 150)
    c.tube([(560, 340), (640, 360), (700, 330)], 11, 9, ORANGE, **F)
    who(c, "hal", 210, 580, 420, "head", "shrug", "confused", look=.9)
    qm(c, 320, 110, 80, RED, 12)
    dog(c, 330, 580, 90, d=1)


# given that = vì, xét rằng
@s("Part 3/2024/assets/vocabulary-given-that.webp")
def _(c):
    room(c, "#e6e9f5")
    window(c, 300, 200, 330, 270, "#93a4c4", lambda a, b, d, e: (cloud(c, 230, 120, .9, "#66748f"), cloud(c, 390, 110, .8, "#66748f"), rain(c, a, d, b + 60, e, 26)), BLUE)
    f = None
    cal(c, 670, 150, 190, 170, {12: "x"}, title="TRIP", cols=5, rows=4)
    f = who(c, "di", 540, 580, 400, "hip", "down", "sad", look=-.8)
    luggage(c, 660, 580, 130, ORANGE)
    who(c, "boy", 170, 580, 240, "cheek", "down", "sad", look=.8)
    box_(c, 300, 500, 420, 575, "#d9a566", 8, "#b9824a", 4)
    c.stroke(ellipse_pts(360, 500, 50, 46, 24, 180, 360), "#b9824a", w=8)


# furnish = trang bị nội thất, bày biện đồ đạc
@s("Part 3/2024/assets/vocabulary-furnish.webp")
def _(c):
    room(c, "#fdf0dc")
    window(c, 640, 160, 170, 180, curtain=TEAL)
    frame(c, 380, 140, 130, 100)
    c.poly([(150, 540), (700, 540), (760, 605), (90, 605)], "#e98f7d", **F)
    lampf(c, 90, 540, 330)
    plant(c, 730, 540, 170)
    f = who(c, "max", 230, 566, 380, "down", (12, 25, "grip"), "happy", look=.8)
    g = who(c, "eva", 590, 566, 370, (12, 25, "grip"), "down", "happy", look=-.8)
    sofa(c, 410, 474, 270, BLUE)
    regrip(c, f, 1)
    regrip(c, g, 0)
    stool(c, 430, 595, 70, 50, YELLOW)


# moderate = vừa phải, ở mức trung bình
@s("Part 3/2024/assets/vocabulary-moderate-level.webp")
def _(c):
    outdoor(c, 430, sun_=(90, 90), clouds=((300, 80, .8),))
    c.oval(610, 230, 170, 170, WHITE, **F)
    for i, col in enumerate(("#a9c6f2", GREEN, "#f2a49c")):
        c.poly(ellipse_pts(610, 250, 140, 140, 20, 180 + i * 60, 240 + i * 60) + ellipse_pts(610, 250, 92, 92, 20, 180 + i * 60, 240 + i * 60)[::-1], col, **F)
    c.poly([(600, 250), (620, 250), (610, 136)], NAVY, **F)
    c.oval(610, 250, 16, 16, NAVY, **F)
    c.text((610, 330), "30 min", 44, color=NAVY)
    bush_tree(c, 760, 470, 130)
    who(c, "fay", 260, 580, 420, (13, 9, "fist"), (15, 6, "fist"), "happy", look=.9, legs="walk", sleeves="short", hat_="band")
    snail(c, 80, 575, 80)
    speed(c, 130, 380, 3, 40, 40)


# head to = đi đến, hướng đến
@s("Part 3/2024/assets/vocabulary-head-to.webp")
def _(c):
    outdoor(c, 420, sun_=(90, 80), clouds=((250, 60, .8),))
    road(c, 470)
    plane(c, 540, 120, 230, -14)
    taxi(c, 270, 560, 330)
    bust(c, "di", 305, 452, 26, "happy", "#cfe6f5")
    seg(c, 680, 250, 680, 500, STEEL, 13)
    c.poly([(520, 200), (730, 200), (784, 250), (730, 300), (520, 300)], BLUE, **F)
    c.text((626, 252), "AIRPORT", 42, color=WHITE)
    speed(c, 30, 500, 4, 70, 26)
    curve(c, (460, 450), (640, 400), -34, ORANGE, 15, 42)


# walk-in refrigerator = phòng lạnh đủ rộng để đi vào bên trong
@s("Part 3/2024/assets/vocabulary-walk-in-refrigerator.webp")
def _(c):
    full(c, "#cfd9ea", "#aab7cb", 500)
    c.rrect(230, 40, 640, 540, "#8b93ad", r=8, **F)
    c.poly(rect_pts(254, 64, 616, 540), "#dff3fb", **F)
    c.poly([(254, 540), (300, 470), (570, 470), (616, 540)], "#bfdcea", **F)
    [c.poly(rect_pts(274, y, 376, y + 9), STEEL, **F) for y in (200, 310, 420)]
    [c.poly(rect_pts(500, y, 602, y + 9), STEEL, **F) for y in (200, 310, 420)]
    [seg(c, x, 120, x, 480, STEEL, 6) for x in (276, 374, 502, 600)]
    [c.shape([(x - 20, y), (x - 24, y - 34), (x, y - 52), (x + 24, y - 34), (x + 18, y)], "#d9605c", **F) for x, y in ((302, 200), (350, 200), (302, 310), (350, 310))]
    [box(c, x, y, 40, 36) for x, y in ((302, 420), (350, 420), (526, 420), (576, 420))]
    [bottle(c, x, 200, 56, WHITE, BLUE) for x in (522, 550, 578)]
    [apple(c, x, 298, 13, col) for x, col in ((520, RED), (550, GREEN), (580, RED))]
    carry(c, "an", 440, 540, 330, 112, lambda X, Y: box(c, X, Y + 32, 112, 64), "happy", 25, look=-.3, role="chef")
    c.poly([(616, 40), (770, 90), (770, 580), (616, 540)], "#aab4cc", **F)
    c.poly([(636, 70), (752, 108), (752, 550), (636, 516)], "#c3cde0", **F)
    c.rrect(652, 290, 668, 350, DARK, r=5, **F)
    c.rrect(60, 90, 190, 170, "#26305c", r=10, **F)
    c.text((125, 132), "2°C", 48, color="#7fd0f0")
    for x, y, r in ((125, 270, 44), (320, 100, 16), (560, 104, 16)):
        [seg(c, x - r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a)), x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)), "#5fb0e0", r * .16) for a in (0, 60, 120)]


# shutting off = tắt, ngắt (nguồn/thiết bị)
@s("Part 3/2024/assets/vocabulary-shutting-off.webp")
def _(c):
    split(c, "#fdeae6", "#e4f5ea")
    for X, on in ((0, 1), (404, 0)):
        c.rrect(X + 40, 250, X + 360, 560, "#dbe2f0", r=12, **F)
        c.rrect(X + 40, 250, X + 360, 282, "#aab4cc", r=8, **F)
        c.oval(X + 200, 420, 84, 84, WHITE, **F)
        c.oval(X + 200, 420, 60, 60, DARK, **F)
        a = math.radians(0 if on else -90)
        seg(c, X + 200, 420, X + 200 + 52 * math.cos(a), 420 + 52 * math.sin(a), WHITE, 11)
        c.text((X + 200, 314), "0", 42, color=RED if not on else STEEL)
        c.text((X + 306, 422), "6", 42, color=GREEN if on else STEEL)
        c.rrect(X + 120, 236, X + 280, 252, DARK, r=5, **F)
        if on:
            [fire(c, X + 140 + i * 40, 238, 60) for i in range(4)]
        pot = [(X + 110, 90), (X + 290, 90), (X + 280, 176), (X + 120, 176)]
        dy = 0 if on else 56
        c.rrect(X + 118, 96 + dy, X + 282, 180 + dy, RED, r=16, **F)
        c.rrect(X + 108, 84 + dy, X + 292, 104 + dy, tint(RED, .2), r=8, **F)
        (steam(c, X + 200, 70, 40, 3) if on else None)
    hand(c, 604, 420 + 8, 20, 180 + 40, "grip", SKIN[2])
    c.tube([(820, 600), (650, 470)], 80, 60, TEAL, **F)
    c.stroke(ellipse_pts(604, 420, 108, 108, 20, -10, -62), ORANGE, w=11)
    c.poly([(640, 312), (676, 306), (662, 342)], ORANGE, **F)


# on the panel of = trong ban, hội đồng của
@s("Part 3/2024/assets/vocabulary-on-the-panel-of.webp")
def _(c):
    stage(c, floor=440, spot=650)
    f = who(c, "kim", 650, 470, 290, "cheer", (6, -2, "grip"), "shout", look=-.7, skirt=RED)
    x, y = f["hands"][1]
    mic(c, x - 2, y - 16, 44, -14)
    desk(c, 20, 452, 520, WOOD, 595, None)
    for n, x, l, m, r, t, col in (("ivy", 90, "front", "happy", "lady", "9", GREEN), ("gus", 256, "chin", "smile", "suit", "8", ORANGE), ("fay", 420, "front", "happy", None, "10", RED)):
        behind(c, n, x, 452, 270, l, (13, -4, "grip"), m, look=.8, role=r)
    desk(c, 20, 452, 520, WOOD, 595, None)
    for x, t, col in ((90, "9", GREEN), (256, "8", ORANGE), (420, "10", RED)):
        seg(c, x + 62, 300, x + 62, 404, WOOD, 9)
        c.rrect(x + 26, 216, x + 98, 304, WHITE, r=8, **F)
        c.stroke(rr(x + 26, 216, x + 98, 304, 8), col, w=5, closed=True)
        c.text((x + 62, 262), t, 48, color=col)
        c.rrect(x - 50, 490, x + 50, 530, GOLD, r=5, **F)
        star(c, x, 510, 14, WHITE)


# testimonial = lời chứng thực, thư giới thiệu
@s("Part 3/2024/assets/vocabulary-testimonial.webp")
def _(c):
    blob(c)
    x0, y0, x1, y1 = laptop(c, 400, 560, 720)
    c.poly(rect_pts(x0, y0, x1, y0 + 34), "#c9d8f2", **F)
    [c.oval(x0 + 20 + i * 20, y0 + 17, 6, 6, col, **F) for i, col in enumerate((RED, YELLOW, GREEN))]
    bust(c, "eva", x0 + 104, y0 + 142, 72, "happy", "#fdf0dc")
    c.text((x0 + 104, y0 + 250), "Anna P.", 32, color=NAVY)
    c.rrect(x0 + 200, y0 + 60, x1 - 20, y1 - 84, WHITE, r=18, **F)
    c.poly([(x0 + 202, y0 + 130), (x0 + 178, y0 + 144), (x0 + 202, y0 + 160)], WHITE, **F)
    c.text((x0 + 232, y0 + 116), "“", 110, color=ORANGE)
    [c.text(((x0 + 200 + x1 - 20) / 2 + 6, y0 + 100 + i * 46), t, 34, color=NAVY) for i, t in enumerate(("This service", "saved my", "business!"))]
    c.text((x1 - 50, y0 + 226), "”", 110, color=ORANGE)
    stars(c, (x0 + x1) / 2 + 90, y1 - 44, 5, 20, 46)


# port authority = cơ quan cảng vụ
@s("Part 3/2024/assets/vocabulary-port-authority.webp")
def _(c):
    full(c, SKY, "#6db6e0", 400)
    cloud(c, 120, 60, .8)
    ship(c, 610, 470, 340, NAVY)
    [c.rrect(520 + i * 46, 344 - j * 30, 562 + i * 46, 370 - j * 30, (RED, YELLOW, GREEN, BLUE)[(i + j) % 4], r=2, **F) for i in range(3) for j in range(2)]
    crane(c, 420, 480, 330, 180)
    c.poly(rect_pts(-5, 480, 805, 605), "#aab4cc", **F)
    c.poly(rect_pts(-5, 472, 805, 488), "#7d84a0", **F)
    c.rrect(30, 200, 330, 500, "#fbe3bd", r=5, **F)
    c.rrect(110, 110, 250, 200, "#cfe6f5", r=5, **F)
    c.rrect(100, 96, 260, 116, RED, r=5, **F)
    c.rrect(50, 216, 310, 276, NAVY, r=6, **F)
    c.text((180, 247), "HARBOR OFFICE", 28, color=WHITE)
    [c.rrect(x, 300, x + 50, 350, "#cfe6f5", r=4, **F) for x in (54, 256)]
    door(c, 180, 500, 70, 150, BLUE)
    f = who(c, "gus", 400, 596, 370, (12, 7, "grip"), "point", "smile", look=.8, role="guard")
    x, y = f["hands"][0]
    clipb(c, x, y, 66, 88, -4, 3, "vv ")


# cleared to leave = được cấp phép khởi hành
@s("Part 3/2024/assets/vocabulary-cleared-to-leave.webp")
def _(c):
    full(c, SKY, "#a9d9a0", 440)
    [cloud(c, x, y, k) for x, y, k in ((470, 60, .8),)]
    c.poly([(-5, 480), (805, 480), (805, 605), (-5, 605)], "#7d84a0", **F)
    [c.poly(rect_pts(20 + i * 120, 556, 90 + i * 120, 566), WHITE, **F) for i in range(7)]
    plane(c, 280, 420, 480, 0)
    c.poly(rect_pts(700, 210, 750, 480), "#c3cee6", **F)
    c.poly([(664, 130), (786, 130), (764, 210), (686, 210)], "#8fc1ea", **F)
    c.rrect(654, 114, 796, 136, NAVY, r=5, **F)
    seg(c, 725, 114, 725, 76, STEEL, 6)
    signal(c, 560, 480, 230, "green")
    f = who(c, "jo", 660, 592, 300, "thumb", (8, 8, "grip"), "happy", look=-.7, role="worker")
    x, y = f["hands"][1]
    clipb(c, x, y, 54, 72, 4, 3, "vvv")
    c.rrect(50, 60, 330, 200, WHITE, r=12, **F)
    c.stroke(rr(50, 60, 330, 200, 12), GREEN, w=7, closed=True)
    c.text((190, 110), "FLIGHT 208", 34, color=NAVY)
    c.text((170, 162), "OK TO GO", 38, color=GREEN)
    okc(c, 318, 70, 32)
    speed(c, 20, 330, 3, 60, 26)


# terrace = sân thượng, hiên ngoài trời
@s("Part 3/2024/assets/vocabulary-terrace.webp")
def _(c):
    full(c, "#ffe9cf", "#cfe0f3", 330)
    sun(c, 690, 90, 40, "#ffb54d")
    city(c, 400, "#c3d3ee", 4, hmin=80, hmax=200)
    c.poly(rect_pts(-5, 440, 805, 605), "#d9a878", **F)
    [c.poly(rect_pts(-5, y, 805, y + 5), "#c9935f", **F) for y in (480, 524, 570)]
    [seg(c, x, 360, x, 446, NAVY, 7) for x in range(20, 800, 40)]
    c.poly(rect_pts(-5, 350, 805, 366), NAVY, **F)
    [plant(c, x, 470, 130) for x in (62, 738)]
    [c.oval(40 + i * 60, 186 + 14 * math.sin(i * 1.05), 7, 7, YELLOW, **F) for i in range(13)]
    c.rrect(393, 150, 407, 456, BROWN, r=3, **F)
    umbrella(c, 400, 210, 210, RED, -30)
    for n, x, d in (("di", 236, 1), ("jo", 564, -1)):
        chair(c, x, 586, 116, TEAL, d)
        sitside(c, n, x, 514, 330, "bend", d, "happy", (.3, -.1))
    c.rrect(388, 462, 412, 580, STEEL, r=3, **F)
    c.oval(400, 584, 56, 11, STEEL, **F)
    c.oval(400, 456, 100, 15, WHITE, **F)
    cup(c, 352, 454, 46, BLUE)
    cup(c, 448, 454, 46, RED)


# orchard = vườn cây ăn trái
@s("Part 3/2024/assets/vocabulary-orchard.webp")
def _(c):
    outdoor(c, 380, sun_=(90, 80), clouds=((250, 60, .8), (620, 50, .7)))
    [c.poly([(400 + (i - 3.5) * 40, 380), (400 + (i - 2.5) * 40, 380), (400 + (i - 2.5) * 330, 610), (400 + (i - 3.5) * 330, 610)], "#9bd18f" if i % 2 else "#b6dfa8", **F) for i in range(8)]
    [fruit_tree(c, x, y, h, RED, 7) for x, y, h in ((310, 410, 130), (490, 410, 130), (230, 450, 190), (570, 450, 190))]
    fruit_tree(c, 100, 560, 380, RED, 12)
    fruit_tree(c, 690, 560, 380, RED, 12)
    ladder(c, 560, 585, 300, 56, 40)
    f = who(c, "eva", 574, 506, 260, "down", (10, -17, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    apple(c, x, y - 12, 15)
    crate(c, 370, 590, 150)
    crate(c, 230, 595, 110)


# clientele = tập khách hàng thường xuyên (tập thể)
@s("Part 3/2024/assets/vocabulary-clientele.webp")
def _(c):
    full(c, "#fdf0dc", "#d9d3e6", 470)
    shop(c, 400, 470, 440, 330, "#fbe3bd", "CAFE", TEAL)
    behind(c, "ivy", 290, 412, 170, "wave", "front", "happy", look=.3, role="clerk")
    c.rrect(196, 396, 400, 420, "#8d5a3c", r=4, **F)
    P = ("gus", "di", "jo", "nan", "hal", "kim", "bo", "eva")
    [(who(c, n, 60 + i * 97, 592, 300 - (i % 2) * 22, "down" if i % 3 else (9, -4, "grip"), "down" if i % 2 else "wave", "happy", look=(3.5 - i) / 4), heart(c, 60 + i * 97, 266 + (i % 2) * 22, 17)) for i, n in enumerate(P)]
    c.rrect(560, 30, 780, 160, WHITE, r=12, **F)
    [c.oval(592 + i * 39, 74 + j * 44, 15, 15, GOLD if j * 5 + i < 9 else "#dfe5f2", **F) for i in range(5) for j in range(2)]
    [star(c, 592 + i * 39, 74 + j * 44, 9, WHITE) for i in range(5) for j in range(2) if j * 5 + i < 9]


# recreation = hoạt động giải trí, nghỉ ngơi tái tạo sức khỏe
@s("Part 3/2024/assets/vocabulary-recreation.webp")
def _(c):
    outdoor(c, 330, sun_=(80, 70), clouds=((230, 50, .8), (470, 80, .6)))
    c.shape([(-20, 440), (200, 410), (500, 430), (820, 390), (820, 450), (500, 490), (200, 470), (-20, 500)], "#f3ead2", **F)
    [bush_tree(c, x, y, h) for x, y, h in ((60, 380, 150), (740, 370, 170))]
    ride(c, "cy", 190, 478, 190, "bike", BLUE)
    c.poly([(480, 60), (520, 110), (480, 176), (440, 110)], RED, **F)
    c.poly([(480, 60), (520, 110), (480, 110)], YELLOW, **F)
    c.poly([(480, 176), (440, 110), (480, 110)], YELLOW, **F)
    c.stroke([(480, 176), (500, 200), (470, 220), (496, 244)], RED, w=4, smooth=True)
    f = who(c, "girl", 640, 392, 200, "down", "up", "laugh", look=-.6)
    x, y = f["hands"][1]
    c.stroke([(480, 112), (560, 196), (x, y)], NAVY, w=2.6, smooth=True)
    gingham(c, 290, 670, 520, 230, 730, 594)
    lotus(c, "di", 360, 574, 270, "wave", "front", "laugh", look=.6)
    lotus(c, "bo", 604, 574, 270, "front", "hip", "happy", look=-.6)
    basket(c, 482, 574, 90)
    apple(c, 468, 524, 12)
    bread(c, 500, 530, 44)


# billboard ads = quảng cáo trên biển hiệu lớn
@s("Part 3/2024/assets/vocabulary-billboard-ads.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((90, 60, .8), (730, 60, .6)))
    road(c, 480)
    [c.rrect(x - 10, 330, x + 10, 486, "#59607e", r=4, **F) for x in (250, 550)]
    c.rrect(110, 50, 690, 346, "#59607e", r=8, **F)
    c.poly(rect_pts(126, 66, 674, 330), RED, **F)
    c.poly([(420, 66), (674, 66), (674, 330), (340, 330)], "#c43f3a", **F)
    [c.oval(500 + a, 200 + b, r, r, "#f2918a", **F) for a, b, r in ((90, -80, 12), (120, -20, 8), (-60, -90, 9), (130, 70, 12), (-70, 60, 8))]
    c.text((276, 130), "NEW!", 70, color=YELLOW)
    c.text((262, 206), "ICE COLA", 50, color=WHITE)
    c.rrect(180, 250, 346, 304, YELLOW, r=26, **F)
    c.text((263, 278), "$1 only", 34, color=RED)
    bottle(c, 520, 322, 240, "#5b2a26", WHITE)
    c.text((520, 262), "ICE", 28, color=RED)
    [(c.poly([(x - 14, 40), (x + 14, 40), (x + 40, 66), (x - 40, 66)], "#fff6cf", **F), c.rrect(x - 16, 26, x + 16, 42, DARK, r=4, **F)) for x in (220, 400, 580)]
    car(c, 260, 560, 210, BLUE)
    car(c, 620, 566, 210, YELLOW)


# postal delivery = dịch vụ chuyển phát thư từ
@s("Part 3/2024/assets/vocabulary-postal-delivery.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((250, 60, .8),))
    van(c, 170, 520, 300, WHITE)
    env(c, 120, 420, 90, 0, YELLOW)
    c.poly(rect_pts(560, 90, 805, 520), "#fbe3bd", **F)
    c.poly(rect_pts(540, 80, 805, 110), RED, **F)
    door(c, 700, 520, 130, 300, TEAL, open_=True)
    c.poly(rect_pts(540, 516, 805, 540), "#c9b79c", **F)
    f = who(c, "hal", 430, 590, 420, (9, 8, "grip"), "give", "happy", look=.8, jacket=None, top=BLUE, bottom=NAVY, hat_="cap")
    g = who(c, "di", 700, 560, 340, (17, 2, "open"), "down", "happy", look=-.8)
    x, y = f["hands"][1]
    env(c, x + 24, y - 14, 86, -6, "#fbdc9c", seal=RED)
    a, b = f["hands"][0]
    c.rrect(a - 50, b - 10, a + 30, b + 66, "#8d5a3c", r=8, **F)
    [env(c, a - 30 + i * 22, b - 16, 46, -8 + 8 * i, WHITE) for i in range(3)]
    c.rrect(a - 50, b + 4, a + 30, b + 66, "#a86d48", r=8, **F)
    c.rrect(556, 330, 604, 400, BLUE, r=8, **F)
    c.rrect(564, 346, 596, 354, DARK, r=3, **F)


# walk-in appointment = cuộc hẹn không cần đặt trước
@s("Part 3/2024/assets/vocabulary-walk-in-appointment.webp")
def _(c):
    room(c, "#e6f4f4", "#cfd9ea")
    c.rrect(290, 40, 770, 130, TEAL, r=10, **F)
    c.text((530, 87), "NO BOOKING NEEDED", 42, color=WHITE)
    door(c, 120, 560, 170, 400, "#8fbfd0", open_=True, inside=SKY)
    f = who(c, "gus", 230, 590, 400, "down", "wave", "happy", look=.8, legs="walk")
    behind(c, "eva", 640, 430, 330, "wave", "front", "happy", look=-.8, role="doctor")
    desk(c, 500, 430, 780, WHITE, 588, None)
    c.poly(rect_pts(626, 470, 654, 550), RED, **F)
    c.poly(rect_pts(600, 496, 680, 524), RED, **F)
    cal(c, 420, 220, 130, 120, {}, cols=5, rows=4)
    noc(c, 480, 270, 30)
    leader(c, [(330, 480), (470, 480)], GREEN, w=15, head=42)


# elevated = nâng cao, ở mức cao hơn
@s("Part 3/2024/assets/vocabulary-elevated.webp")
def _(c):
    room(c, "#eef4fb")
    c.rrect(250, 50, 770, 470, WHITE, r=16, **F)
    c.stroke(rr(250, 50, 770, 470, 16), "#b9c3d8", w=6, closed=True)
    seg(c, 300, 430, 730, 430, GREY, 5)
    c.rrect(350, 270, 450, 430, GREEN, r=8, **F)
    c.rrect(560, 130, 660, 430, RED, r=8, **F)
    [seg(c, 300 + i * 30, 268, 316 + i * 30, 268, NAVY, 5) for i in range(15)]
    c.text((400, 236), "120", 48, color=GREEN)
    c.text((610, 98), "165", 54, color=RED)
    emoji(c, 400, 350, 30, "smile")
    emoji(c, 610, 350, 30, "worried")
    leader(c, [(705, 262), (705, 140)], RED, w=15, head=42)
    heart(c, 400, 400, 14, WHITE)
    heart(c, 610, 400, 14, WHITE)
    f = who(c, "fay", 130, 590, 440, "hip", (26, -4, "point"), "worried", look=.8, role="doctor")


# potassium = kali (khoáng chất)
@s("Part 3/2024/assets/vocabulary-potassium.webp")
def _(c):
    blob(c)
    c.rrect(90, 110, 370, 420, PURPLE, r=18, **F)
    c.text((130, 150), "19", 46, color=WHITE)
    c.text((230, 270), "K", 190, color=WHITE)
    c.text((230, 382), "39.10", 40, color="#e3d8fa")
    banana(c, 590, 190, 330, -14)
    banana(c, 610, 250, 330, 2, "#fbd95c")
    c.shape(ellipse_pts(520, 440, 76, 54, 40), "#b98a5e", **F)
    [c.oval(520 + a, 440 + b, 5, 4, "#8d5a3c", **F) for a, b in ((-40, -14), (-10, 16), (26, -20), (44, 14), (-30, 24))]
    c.shape([(690, 350), (740, 400), (742, 470), (690, 510), (636, 470), (640, 400)], "#4f8f4f", **F)
    c.shape([(690, 372), (724, 408), (726, 462), (690, 492), (652, 462), (656, 408)], "#e8efa9", **F)
    c.oval(690, 444, 24, 26, "#8d5a3c", **F)
    curve(c, (470, 330), (392, 300), 30, ORANGE, 11, 32)
    [(c.oval(x, y, 15, 15, PURPLE, **F), c.text((x, y + 1), "K", 20, color=WHITE)) for x, y in ((560, 214), (640, 226), (510, 430), (690, 396))]


# restoration = sự phục chế, sự khôi phục
@s("Part 3/2024/assets/vocabulary-restoration.webp")
def _(c):
    split(c, "#dcd8d3", "#dff0fb")
    hall(c, 200, 500, 330, "#b3a798", "#8a7f74", 5)
    hall(c, 604, 500, 330, "#fff3da", GOLD, 5)
    c.poly(rect_pts(-5, 500, 396, 605), "#a9a294", **F)
    c.poly(rect_pts(404, 500, 805, 605), GRASS, **F)
    [c.stroke(p, "#5d534a", w=5) for p in ([(110, 300), (126, 340), (108, 380), (130, 430)], [(300, 330), (286, 370), (308, 410)], [(180, 296), (196, 318), (184, 330)])]
    c.poly([(330, 300), (370, 330), (366, 420), (340, 420)], "#dcd8d3", **F)
    [c.shape([(x, 500), (x - 10, 450), (x + 8, 470), (x + 16, 440), (x + 26, 500)], "#6f8f62", **F) for x in (60, 170, 320)]
    [c.rrect(x, y, x + 40, y + 24, "#8a7f74", r=4, **F) for x, y in ((60, 520), (120, 540), (330, 526))]
    ladder(c, 716, 520, 300, 46, 0)
    f = who(c, "max", 700, 420, 190, (16, -8, "grip"), "down", "happy", look=-.8, role="worker")
    x, y = f["hands"][0]
    brush(c, x - 58, y - 36, 60, 30, RED)
    who(c, "eva", 480, 590, 210, "hip", "thumb", "happy", look=.6, role="worker")
    sparkles(c, [(450, 220), (600, 130), (760, 220)], YELLOW, 20)
    leader(c, [(344, 90), (464, 90)], ORANGE, w=16, head=46)
    [flower(c, x, 560, 44, col) for x, col in ((560, RED), (600, YELLOW), (640, PINK))]


# anniversary = ngày kỷ niệm
@s("Part 3/2024/assets/vocabulary-anniversary.webp")
def _(c):
    room(c, "#fdeef0", "#e3bd92")
    c.rrect(60, 60, 250, 230, GOLD, r=6, **F)
    c.poly(rect_pts(74, 74, 236, 216), "#dff0fb", **F)
    bust(c, "eva", 124, 150, 38, "happy", "#dff0fb")
    bust(c, "max", 190, 150, 38, "happy", "#dff0fb")
    heart(c, 157, 98, 16)
    c.poly(rect_pts(70, 238, 240, 262), WHITE, **F)
    c.text((155, 251), "2001", 24, color=NAVY)
    f = who(c, "nan", 270, 592, 420, "hip", (12, -10, "grip"), "laugh", look=.8)
    g = who(c, "pop", 560, 592, 440, (12, -10, "grip"), "hip", "laugh", look=-.8, role="suit")
    (x, y), (X, Y) = f["hands"][1], g["hands"][0]
    glass(c, x + 2, y + 6, 54, .7, "#f7d774", w=12)
    glass(c, X - 2, Y + 6, 54, .7, "#f7d774", w=12)
    marks(c, (x + X) / 2, y - 50, -90, 18, 46, 5, 34, ORANGE, 6)
    desk(c, 336, 470, 496, WHITE, 590, None)
    cake(c, 416, 470, 120, 0, PINK, "25")
    (cal(c, 690, 160, 150, 140, {}, cols=5, rows=4), heart(c, 690, 184, 22))
    [heart(c, x, y, r_) for x, y, r_ in ((416, 150, 26), (360, 110, 14), (470, 104, 16))]
    balloon(c, 740, 330, 32, GOLD)
    balloon(c, 60, 340, 32, RED)


# fruit orchard = vườn cây ăn trái
@s("Part 3/2024/assets/vocabulary-fruit-orchard.webp")
def _(c):
    outdoor(c, 330, sun_=(700, 70), clouds=((140, 60, .8),))
    [fruit_tree(c, 60 + i * 135 + j * 60, 380 + j * 80, 170 + j * 50, ORANGE, 9 + j, "#4aa564") for j in range(3) for i in range(6)]
    c.poly(rect_pts(-5, 540, 805, 605), GRASS, **F)
    f = who(c, "gus", 260, 592, 330, (11, 7, "grip"), "up", "happy", look=.8, role="farmer")
    x, y = f["hands"][1]
    c.oval(x + 4, y - 14, 17, 17, ORANGE, **F)
    a, b = f["hands"][0]
    crate(c, a - 10, b + 56, 90, ORANGE, 4)
    crate(c, 440, 590, 140, ORANGE)
    crate(c, 600, 590, 140, ORANGE)
    crate(c, 520, 520, 130, ORANGE)


# reclaimed lumber = gỗ tái sử dụng từ công trình cũ
@s("Part 3/2024/assets/vocabulary-reclaimed-lumber.webp")
def _(c):
    outdoor(c, 470, sun_=None, clouds=((560, 50, .7),))
    c.poly([(30, 250), (170, 140), (310, 250), (310, 500), (30, 500)], "#9b8a78", **F)
    [seg(c, x, 250 - max(0, 1 - abs(x - 170) / 140) * 100, x, 500, "#7d6d5d", 4) for x in range(58, 310, 28)]
    c.poly([(10, 256), (170, 126), (330, 256), (316, 274), (170, 154), (24, 274)], "#6d5d50", **F)
    c.poly([(120, 350), (220, 350), (220, 500), (120, 500)], "#4a3f36", **F)
    c.poly([(236, 300), (300, 316), (296, 340), (232, 326)], "#4a3f36", **F)
    [c.rrect(20 + i * 6, 560 - i * 15, 230 - i * 4, 573 - i * 15, ("#9b8a78", "#b09d88", "#85745f")[i % 3], r=2, **F) for i in range(4)]
    leader(c, [(340, 226), (456, 226)], GREEN, w=16, head=44)
    recycle(c, 392, 120, 52)
    c.rrect(470, 180, 790, 560, "#fdf0dc", r=8, **F)
    [c.rrect(486, 196 + i * 26, 774, 219 + i * 26, ("#9b8a78", "#b09d88", "#85745f", "#a5937c")[(i * 3) % 4], r=2, **F) for i in range(7)]
    [seg(c, 486 + (i * 97) % 240 + 24, 198 + i * 26, 486 + (i * 97) % 240 + 24, 217 + i * 26, "#6d5d50", 3) for i in range(7)]
    c.poly(rect_pts(486, 378, 774, 546), "#e3bd92", **F)
    [c.rrect(520 + i * 0, 452 + i * 9, 740, 460 + i * 9, ("#9b8a78", "#85745f")[i], r=2, **F) for i in range(2)]
    [seg(c, x, 468, x, 540, DARK, 8) for x in (540, 720)]
    mug(c, 590, 452, 34, RED)
    mug(c, 670, 452, 34, BLUE)
    c.rrect(566, 214, 694, 262, DARK, r=5, **F)
    c.text((630, 239), "CAFE", 32, color=WHITE)
    who(c, "max", 392, 592, 300, "hip", (13, 8, "grip"), "happy", look=.8, role="worker")


# hydrated = đủ nước, được cấp ẩm
@s("Part 3/2024/assets/vocabulary-hydrated.webp")
def _(c):
    outdoor(c, 440, sun_=(90, 90), clouds=((600, 60, .7),))
    road(c, 500, dash=False)
    f = who(c, "jo", 270, 580, 470, "hip", (5, -13, "grip", 200), "yum", look=.7, top=RED, bottom=DARK, legs="run")
    drops(c, f, -1)
    sip(c, f, "bottle", 118, "#8fcdf0", tilt=16, skin=SKIN[3])
    P = [(620, 110), (690, 220), (724, 310), (690, 390), (620, 416), (550, 390), (516, 310), (550, 220)]
    c.shape(P, "#cfe6f5", **F)
    m = c.mask(P, True)
    c.shape(None, "#5fb0ea", m=ImageChops.multiply(m, c.mask(rect_pts(480, 200, 760, 430), False)), **F)
    cute(c, 620, 310, 60, "smile")
    okc(c, 720, 150, 36)
    c.text((620, 464), "100%", 52, color=BLUE)


# soap = xà phòng
@s("Part 3/2024/assets/vocabulary-soap.webp")
def _(c):
    full(c, "#e4f4f8", "#bfe0ec", 430)
    c.oval(400, 470, 260, 50, "#9fb8d6", **F)
    c.oval(400, 456, 260, 50, "#c3d5ea", **F)
    c.shape([(190, 330), (240, 280), (560, 280), (610, 330), (610, 410), (560, 456), (240, 456), (190, 410)], "#e58fb0", **F)
    c.shape([(190, 316), (240, 262), (560, 262), (610, 316), (610, 376), (560, 420), (240, 420), (190, 376)], "#f7b3cb", **F)
    c.stroke(ellipse_pts(400, 342, 130, 48, 50), "#e58fb0", w=7, closed=True)
    [flower(c, 400, 376, 60, WHITE)]
    r = random.Random(4)
    [(c.oval(x, y, q, q, WHITE, **F), c.oval(x - q * .3, y - q * .3, q * .22, q * .22, "#cfe9f5", **F)) for x, y, q in ((230, 440, 40), (290, 462, 34), (560, 446, 42), (620, 420, 30), (500, 470, 30), (190, 400, 26), (350, 480, 26))]
    [(c.stroke(ellipse_pts(x, y, q, q, 40), "#7fc4e4", w=4, closed=True), c.oval(x - q * .35, y - q * .35, q * .2, q * .2, WHITE, **F)) for x, y, q in ((150, 180, 34), (250, 110, 24), (580, 120, 36), (690, 200, 26), (480, 70, 18), (720, 90, 16), (90, 300, 18))]
    sparkles(c, [(330, 200), (650, 320), (130, 80)], "#fff3c0", 22)


# vacuum cleaner = máy hút bụi
@s("Part 3/2024/assets/vocabulary-vacuum-cleaner.webp")
def _(c):
    room(c, "#fdf0dc", "#e3bd92", 460)
    window(c, 640, 150, 180, 190)
    plant(c, 90, 460, 160)
    c.oval(420, 560, 380, 34, "#f2b8c6", **F)
    X, Y = dyson(c, 270, 560, 200, RED)
    f = who(c, "jo", 450, 570, 430, "down", (16, 8, "grip"), "happy", look=.8)
    a, b = f["hands"][1]
    c.stroke([(X, Y), (X + 60, Y - 130), (a - 40, b - 60), (a, b)], "#59607e", w=20, smooth=True)
    seg(c, a - 14, b - 20, 690, 556, STEEL, 13)
    c.poly([(650, 572), (668, 546), (740, 546), (762, 572)], DARK, **F)
    [c.oval(x, y, r, r * .8, "#8d7a68", **F) for x, y, r in ((784, 566, 6), (770, 550, 4), (790, 545, 4))]
    [c.stroke([(x, y), (x - 24, y + 4)], "#b9a184", w=5) for x, y in ((796, 556), (790, 574))]


# renewable = có thể tái tạo, gia hạn được
@s("Part 3/2024/assets/vocabulary-renewable.webp")
def _(c):
    outdoor(c, 420, sun_=(690, 100), clouds=((120, 70, .8),))
    turbine(c, 130, 460, 330, 10)
    turbine(c, 270, 440, 250, 40)
    [solar(c, x, 560, 170) for x in (120, 310)]
    c.oval(560, 340, 170, 170, WHITE, **F)
    recycle(c, 560, 340, 150, GREEN)
    bolt(c, 562, 336, 130)


# plastic bucket = xô nhựa
@s("Part 3/2024/assets/vocabulary-plastic-bucket.webp")
def _(c):
    full(c, "#dff1f8", "#b9d9e8", 440)
    [c.poly(rect_pts(x, 0, x + 3, 440), "#c9e4ef", **F) for x in range(80, 800, 110)]
    [c.poly(rect_pts(0, y, 800, y + 3), "#c9e4ef", **F) for y in range(60, 440, 95)]
    [c.poly([(400 + k * 130 * .7, 440), (404 + k * 130 * .7, 440), (404 + k * 260, 605), (398 + k * 260, 605)], "#a5cbdc", **F) for k in range(-4, 5)]
    X, by, w0, w1, h = 400, 566, 128, 184, 320
    c.oval(X, by + 4, 190, 20, "#98bfd2", **F)
    c.stroke([(X - w1 - 2, by - h + 20), (X - 150, by - h - 96), (X, by - h - 150), (X + 150, by - h - 96), (X + w1 + 2, by - h + 20)], "#c9cfdf", w=9, smooth=True)
    c.rrect(X - 44, by - h - 164, X + 44, by - h - 134, WHITE, r=14, **F)
    c.poly([(X - w1, by - h), (X + w1, by - h), (X + w0, by), (X - w0, by)], BLUE, **F)
    c.oval(X, by, w0, 16, BLUE, **F)
    c.poly([(X - w1 + 26, by - h + 30), (X - w1 + 66, by - h + 30), (X - w0 + 44, by - 6), (X - w0 + 16, by - 6)], "#84aee6", **F)
    c.poly([(X + w1 - 40, by - h + 30), (X + w1, by - h), (X + w0, by), (X + w0 - 24, by)], "#4a7cc2", **F)
    c.oval(X, by - h, w1 + 12, 42, "#76a3e0", **F)
    c.oval(X, by - h + 2, w1 - 6, 31, "#3f6fb3", **F)
    c.oval(X, by - h + 12, w1 - 26, 20, "#a9dcf5", **F)
    [c.oval(X + k * (w1 + 2), by - h + 22, 14, 14, "#4a7cc2", **F) for k in (-1, 1)]
    [c.stroke([(X - w1 + 20 + t * 14, by - h + 56 + t * 0), (X, by - h + 92), (X + w1 - 20 - t * 14, by - h + 56)], "#4a7cc2", w=6, smooth=True) for t in (0,)]
    recycle(c, X, by - 112, 58, "#d7e6fb")
    [(c.oval(x, y, r, r, "#ffffff", **F), c.oval(x, y, r * .8, r * .8, "#cdeaf6", **F)) for x, y, r in ((330, 232, 20), (372, 214, 26), (424, 226, 22), (470, 216, 17), (300, 190, 11), (520, 178, 13))]
