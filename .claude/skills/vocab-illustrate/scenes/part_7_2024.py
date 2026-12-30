"""Cảnh vẽ cho Part 7/2024/assets (235 cảnh)."""
from common import *


# Aside = sang một bên
@s("Part 7/2024/assets/vocabulary-aside.webp")
def _(c):
    full(c, "#eef0f8", "#d3dbea", 430)
    c.poly([(180, 605), (320, 430), (480, 430), (620, 605)], "#e98f7d", **F)
    carry(c, "leo", 400, 590, 390, 130, lambda X, Y: [box(c, X, Y + 34 - i * 68, 130 - i * 16, 68, ("#d9a566", "#c98a4e")[i]) for i in range(2)], "smile", 29, look=.3, legs="walk")
    f = who(c, "fay", 660, 585, 410, "wave", "down", "smile", look=-.9)
    curve(c, (470, 160), (640, 130), -40, ORANGE, 11, 32)
    [c.oval(x, y, 16, 7, "#b9c6de", **F) for x, y in ((520, 560), (560, 574), (596, 562))]


# Fairly = khá, tương đối
@s("Part 7/2024/assets/vocabulary-fairly.webp")
def _(c):
    blob(c)
    f = behind(c, "bo", 220, 430, 440, "chin", (8, 17, "grip"), "think", look=.7)
    x, y = f["hands"][1]
    pen(c, x + 4, y + 6, 60, -60, BLUE)
    desk(c, 40, 430, 760)
    sheet(c, 290, 412, 110, 28, lines=0)
    for i in range(5):
        c.rrect(430 + i * 64, 330 - i * 44, 482 + i * 64, 370, (GREEN, "#a8c850", YELLOW)[i] if i < 3 else "#dfe3ec", r=8, **F)
    c.poly([(570, 160), (600, 160), (585, 186)], NAVY, **F)
    emoji(c, 585, 120, 30, "neutral")
    c.text((456, 400), "easy", 26, color=GREEN)
    c.text((712, 400), "hard", 26, color=RED)


# Mild = nhẹ, ôn hòa, không quá mức
@s("Part 7/2024/assets/vocabulary-mild.webp")
def _(c):
    outdoor(c, 430, sun_=(110, 100), clouds=((300, 70, 1), (520, 110, .8)))
    c.rrect(640, 60, 700, 380, WHITE, r=30, **F)
    c.oval(670, 400, 50, 50, WHITE, **F)
    [c.poly(rect_pts(660, y, 680, y + 60), col, **F) for y, col in ((80, "#f2a49c"), (150, "#bfe6c9"), (220, "#bfe6c9"), (290, "#a9c6f2"))]
    c.rrect(660, 200, 680, 390, GREEN, r=8, **F)
    c.oval(670, 400, 38, 38, GREEN, **F)
    c.text((670, 402), "22°", 32, color=WHITE)
    who(c, "cy", 320, 580, 400, "down", (14, 6, "open"), "happy", look=.6, legs="walk")
    dog(c, 450, 580, 110)
    bush_tree(c, 80, 520, 200)
    [flower(c, x, 585, 70, col) for x, col in ((560, PINK), (600, YELLOW), (170, PURPLE))]
    [c.stroke([(400, y), (450, y - 8), (500, y + 4), (540, y - 4)], WHITE, w=5, smooth=True) for y in (210, 250)]


# Presence = sự hiện diện; phong thái, khí chất
@s("Part 7/2024/assets/vocabulary-presence.webp")
def _(c):
    full(c, "#f3ecfa", "#cfc0e0", 500)
    c.glow(400, 330, 260, "#fff2c0", .9)
    [c.stroke(ellipse_pts(400, 300, q, q * .9, 40, 200, 340), GOLD, w=5) for q in (215, 250)]
    f = who(c, "nan", 400, 580, 440, "chest", "upopen", "smile", look=0, jacket=PURPLE, skirt=PURPLE)
    for n, x, l, r in (("an", 90, "down", "chest"), ("eva", 210, "chest", "down"), ("jo", 590, "down", "chest"), ("di", 710, "chest", "down")):
        who(c, n, x, 580, 350, l, r, "happy" if n in ("an", "di") else "smile", look=(400 - x) / 330)
    heart(c, 300, 170, 20)
    heart(c, 560, 200, 20)


# Powerhouse = trung tâm quyền lực, tổ chức/người rất mạnh
@s("Part 7/2024/assets/vocabulary-powerhouse.webp")
def _(c):
    full(c, "#dfe8f8", "#c3cade", 520)
    [c.poly([(400, 300), (400 + 700 * math.cos(math.radians(a)), 300 + 700 * math.sin(math.radians(a))), (400 + 700 * math.cos(math.radians(a + 8)), 300 + 700 * math.sin(math.radians(a + 8)))], "#eaf0fc", **F) for a in range(0, 360, 20)]
    c.poly(rect_pts(-5, 520, 805, 605), "#c3cade", **F)
    for k in (-1, 1):
        c.tube([(400 + k * 110, 330), (400 + k * 230, 350), (400 + k * 250, 200)], 40, 34, BLUE, **F)
        c.oval(400 + k * 236, 262, 44, 52, BLUE, **F)
        c.oval(400 + k * 250, 176, 38, 36, SKIN[0], **F)
        bolt(c, 400 + k * 330, 130, 100)
    tower(c, 400, 560, 260, 420, BLUE, 5, 0 or 6, door_=True)
    c.rrect(300, 210, 500, 340, tint(BLUE, .12), r=16, **F)
    [c.oval(400 + k * 44, 260, 13, 17, WHITE, **F) for k in (-1, 1)]
    [c.oval(400 + k * 44, 262, 7, 10, DARK, **F) for k in (-1, 1)]
    [seg(c, 400 + k * 66, 232, 400 + k * 26, 242, DARK, 8) for k in (-1, 1)]
    c.stroke([(366, 304), (400, 318), (434, 304)], WHITE, w=8, smooth=True)
    [tower(c, x, 560, 60, h, "#aab8d6", 2, 3) for x, h in ((80, 110), (160, 90), (640, 90), (720, 110))]


# Declining = đang giảm sút, suy giảm
@s("Part 7/2024/assets/vocabulary-declining.webp")
def _(c):
    blob(c, "#fdeae6")
    board(c, 250, 50, 770, 440)
    [c.rrect(290 + i * 90, 130 + i * 56, 350 + i * 90, 400, mix(RED, "#f6c9c3", 1 - i / 5), r=6, **F) for i in range(5)]
    leader(c, [(280, 90), (430, 150), (540, 230), (740, 380)], RED, w=13, head=40)
    seg(c, 276, 404, 750, 404, GREY, 6)
    ground(c, 130, 574, 110)
    f = who(c, "gus", 130, 566, 420, "head", "down", "sad", look=.9, role="suit")
    drops(c, f, -1)
    [coin(c, x, y, 20) for x, y in ((420, 540), (520, 566))]
    coin(c, 640, 560, 20)


# Desire = mong muốn, khát khao
@s("Part 7/2024/assets/vocabulary-desire.webp")
def _(c):
    full(c, "#38406f")
    [c.oval(40 + i * 97 % 760, 30 + i * 53 % 330, 3, 3, "#fff4cf", **F) for i in range(20)]
    c.shape([(-20, 605), (-20, 520), (200, 480), (420, 520), (420, 605)], "#4b5590", **F)
    f = who(c, "eva", 170, 560, 290, "chest", "chin", "love", look=.8)
    globe(c, 560, 260, 170)
    for a, col in ((-150, RED), (-70, ORANGE), (0, PINK)):
        pin(c, 560 + 110 * math.cos(math.radians(a)), 260 + 110 * math.sin(math.radians(a)), 60, col)
    plane(c, 420, 90, 150, -14)
    [heart(c, x, y, k) for x, y, k in ((260, 230, 20), (310, 180, 15), (350, 270, 13))]
    luggage(c, 300, 575, 110, RED)


# I think it looks great as is = tôi nghĩ nó trông rất tốt rồi, không cần thay đổi
@s("Part 7/2024/assets/vocabulary-great-as-is.webp")
def _(c):
    room(c, "#f6efe6")
    r = easel(c, 400, 575, 270, 260)
    c.poly(rect_pts(r[0] + 8, r[1] + 8, r[2] - 8, r[3] - 8), "#ffd9a8", **F)
    sun(c, 400, r[1] + 100, 34, ORANGE, False)
    c.poly([(r[0] + 8, r[3] - 8), (r[0] + 90, r[1] + 110), (r[0] + 170, r[3] - 60), (r[2] - 60, r[1] + 130), (r[2] - 8, r[3] - 8)], PURPLE, **F)
    c.poly(rect_pts(r[0] + 8, r[3] - 50, r[2] - 8, r[3] - 8), TEAL, **F)
    f = who(c, "jo", 130, 580, 420, "hip", (17, 0, "grip"), "think", look=.9, role="artist")
    x, y = f["hands"][1]
    brush(c, x + 82, y - 32, 80, 160, RED, False)
    g = who(c, "cy", 646, 580, 410, (20, -2, "open", 180), "thumb", "happy", look=-.9)
    sparkles(c, [(280, 60), (530, 70), (400, 40)], ORANGE, 20)
    heart(c, 560, 170, 22)


# Real estate broker = môi giới bất động sản
@s("Part 7/2024/assets/vocabulary-real-estate-broker.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((120, 70, .9), (450, 50, .7)))
    house(c, 420, 530, 330, "#fbe3bd", RED)
    seg(c, 660, 575, 660, 400, WHITE, 12)
    c.rrect(572, 392, 768, 480, RED, r=8, **F)
    c.text((670, 438), "FOR SALE", 34, color=WHITE)
    f = who(c, "ivy", 230, 585, 410, (13, 10, "grip"), (20, -2, "grip"), "happy", look=-.8, role="lady", jacket=NAVY)
    x, y = f["hands"][1]
    key(c, x, y + 10, 60, 80)
    x, y = f["hands"][0]
    clipb(c, x, y, 54, 72, -8, 3)
    who(c, "jo", 79, 585, 390, "down", "chest", "happy", look=.9)
    who(c, "eva", 138, 590, 370, "down", "down", "love", look=.9)


# Dressed up = ăn mặc chỉnh tề, diện đẹp
@s("Part 7/2024/assets/vocabulary-dressed-up.webp")
def _(c):
    full(c, "#3a2f5a", "#5a4470", 500)
    [(seg(c, x, -5, x, 50, GOLD, 5), [c.oval(x + d, 60 + abs(d) * -.2, 8, 12, "#ffe9a8", **F) for d in (-26, 0, 26)], c.stroke([(x - 30, 50), (x, 62), (x + 30, 50)], GOLD, w=6, smooth=True)) for x in (200, 600)]
    f = who(c, "hal", 270, 580, 440, "hip", "down", "smile", look=.5, jacket=DARK, top=WHITE, tie=None, hat_="tophat")
    x, y = f["x"], f["sy"]
    u = f["u"]
    [c.poly([(x, y + 1.0 * u), (x + k * 4 * u, y - 1.2 * u), (x + k * 4 * u, y + 3.2 * u)], RED, **F) for k in (-1, 1)]
    f = who(c, "eva", 480, 580, 420, "chest", "hip", "happy", look=-.5, top=GOLD, skirt=GOLD)
    u = f["u"]
    c.poly([(480 - 8 * u, f["hy"] - 3 * u), (480 + 8 * u, f["hy"] - 3 * u), (480 + 19 * u, 584), (480 - 19 * u, 584)], GOLD, **F)
    [c.oval(480 + a * u, f["sy"] - .6 * u + abs(a) * -.3 * u, 4.5, 4.5, WHITE, **F) for a in (-4, -2.6, -1.3, 0, 1.3, 2.6, 4)]
    cat(c, 660, 580, 130, "#8b8fa8")
    c.poly([(660, 506), (636, 494), (636, 520)], RED, **F)
    c.poly([(660, 506), (684, 494), (684, 520)], RED, **F)
    sparkles(c, [(140, 160), (380, 110), (600, 200), (560, 330)], YELLOW, 22)


# Assert = khẳng định, quả quyết
@s("Part 7/2024/assets/vocabulary-assert.webp")
def _(c):
    blob(c)
    f = behind(c, "fay", 400, 390, 460, (10, 16, "fist"), (14, -10, "point", -80), "shout", look=.3, jacket=RED, top="#fdf3e6")
    say(c, 610, 100, 240, 130, (480, 170), "YES, IT WILL!", RED, 34, WHITE, RED)
    for n, x, d in (("gus", 120, 1), ("max", 240, 1), ("ivy", 570, -1), ("jo", 690, -1)):
        behind(c, n, x, 420, 320, "front", "front" if n != "gus" else "chin", "surprised" if n in ("max", "ivy") else "neutral", look=.9 * d)
    c.poly([(60, 390), (740, 390), (790, 600), (10, 600)], WOOD, **F)
    marks(c, 365, 392, -90, 20, 44, 5, 34, ORANGE, 7)


# That much! = nhiều đến vậy!, đến mức đó!
@s("Part 7/2024/assets/vocabulary-that-much.webp")
def _(c):
    blob(c, "#fdeae6")
    ground(c, 210, 574, 130)
    f = who(c, "an", 210, 566, 440, "cheek", "cheek", "surprised", look=.8)
    drops(c, f)
    mug(c, 520, 540, 100, BLUE)
    c.rrect(400, 540, 760, 560, WOOD, r=5, **F)
    tag(c, 580, 250, "$900", RED, 78, -6)
    [c.stroke([(540, 416), (556, 310)], "#aab4cc", w=4)]
    marks(c, 570, 250, -96, 104, 142, 3, 22, ORANGE, 9)
    c.text((370, 130), "?!", 90, color=RED)


# Altogether = hoàn toàn, tổng cộng, nói chung
@s("Part 7/2024/assets/vocabulary-altogether.webp")
def _(c):
    blob(c)
    for x, n, col in ((108, 8, RED), (298, 7, GREEN), (488, 5, ORANGE)):
        c.rrect(x - 80, 200, x + 80, 290, WOOD, r=6, **F)
        [apple(c, x - 54 + (i % 4) * 36, 190 - (i // 4) * 32, 17, col) for i in range(n)]
        seg(c, x - 80, 232, x + 80, 232, tint(WOOD, .2), 4)
        c.text((x, 262), str(n), 42, color=WHITE)
    [c.text((x, 250), "+", 50, color=NAVY) for x in (203, 393)]
    c.stroke([(30, 304), (34, 322), (290, 322), (298, 340), (306, 322), (562, 322), (566, 304)], NAVY, w=7, smooth=False)
    c.rrect(158, 470, 438, 584, WOOD, r=8, **F)
    [apple(c, 178 + (i % 8) * 35 + (i // 8) * 17, 458 - (i // 8) * 29, 17, (RED, GREEN, ORANGE)[i % 3]) for i in range(20)]
    c.text((298, 528), "= 20", 70, color=WHITE)
    who(c, "kim", 680, 580, 420, "hip", "upopen", "happy", look=-.8, role="clerk")


# Shall I move forward = tôi có nên tiến hành không?
@s("Part 7/2024/assets/vocabulary-move-forward.webp")
def _(c):
    full(c, "#e9f0fa", "#c3cade", 480)
    c.poly([(300, 605), (420, 470), (560, 470), (520, 605)], "#a9d9b4", **F)
    leader(c, [(410, 590), (480, 490)], WHITE, w=16, head=44)
    signal(c, 620, 480, 260, "green")
    f = who(c, "jo", 390, 585, 400, "hip", (12, 8, "open"), "smile", look=-.7, legs="walk")
    say(c, 430, 80, 210, 100, (400, 180))
    leader(c, [(360, 80), (440, 80)], GREEN, w=13, head=36)
    c.text((486, 82), "?", 70, color=ORANGE)
    behind(c, "ivy", 130, 440, 400, "front", "thumb", "happy", look=.8, role="lady")
    desk(c, 10, 440, 240)


# Just keep in mind that = chỉ cần ghi nhớ rằng
@s("Part 7/2024/assets/vocabulary-keep-in-mind.webp")
def _(c):
    blob(c)
    ground(c, 260, 574, 140)
    f = who(c, "an", 260, 566, 430, "hip", (5, -20, "point", 190), "smile", look=.6)
    X, Y = f["top"]
    c.shape(ellipse_pts(560, 180, 190, 130, 30), WHITE, **F)
    c.stroke(ellipse_pts(560, 180, 190, 130, 50), LINE, w=4, closed=True)
    [c.oval(x, y, r, r, "#dfe6f4", **F) for x, y, r in ((372, 250, 17), (340, 230, 10))]
    c.rrect(470, 90, 650, 262, YELLOW, r=5, angle=-3, **F)
    c.text((560, 126), "DEADLINE", 28, color=NAVY, angle=3)
    c.text((560, 196), "FRI", 84, color=RED, angle=3)
    c.oval(560, 92, 11, 11, RED, **F)
    ring(c, 560, 198, 84, 46, RED, 6)


# Disturbing = gây lo ngại, đáng lo, làm bất an
@s("Part 7/2024/assets/vocabulary-disturbing.webp")
def _(c):
    full(c, "#4b5378", "#3a4164", 470)
    c.rrect(330, 60, 760, 430, WHITE, r=10, **F)
    [emoji(c, 400 + i * 96, 380 - (i * 62 + 26), 32, ("neutral", "sad", "sad", "cry")[i], ("#ffd36b", "#f3b35c", "#ec8a5a", RED)[i]) for i in range(4)]
    [c.rrect(372 + i * 96, 390 - i * 62, 428 + i * 96, 400, mix(RED, "#f6c9c3", .25 + i * .25), r=4, **F) for i in range(4)]
    seg(c, 356, 402, 736, 402, NAVY, 6)
    leader(c, [(370, 270), (500, 200), (640, 90)], RED, w=10, head=34)
    f = who(c, "eva", 170, 580, 430, "cheek", "cheek", "worried", look=.9)
    drops(c, f, -1)
    [c.stroke([(60 + i * 12, 190 + i * 40), (46 + i * 12, 214 + i * 40), (66 + i * 12, 236 + i * 40), (50 + i * 12, 260 + i * 40)], "#aab4dc", w=5, smooth=True) for i in range(2)]


# Voided = bị hủy, vô hiệu hóa
@s("Part 7/2024/assets/vocabulary-voided.webp")
def _(c):
    blob(c, "#fdeae6")
    for d, a in ((-1, 9), (1, -11)):
        with turn(c, 400 + d * 130, 290, a):
            pts = [(400 + d * 20, 80), (400 + d * 250, 80), (400 + d * 250, 500), (400 + d * 20, 500)] + [(400 + d * (20 + (18 if i % 2 else -8)), 500 - i * 42) for i in range(1, 10)]
            c.poly(pts, "#fffdf6", **F)
            c.stroke(pts, LINE, w=3, closed=True, smooth=False)
            [seg(c, 400 + d * 60, 190 + i * 38, 400 + d * (220 - (i % 3) * 30), 190 + i * 38, GREY, 9) for i in range(6)]
            c.text((400 + d * 140, 132), "CONT" if d < 0 else "RACT", 46, color=NAVY)
            if d > 0:
                c.stroke([(480, 450), (510, 426), (530, 456), (560, 424), (590, 450)], BLUE, w=5, smooth=True)
    xmark(c, 400, 300, 190, RED)
    hand(c, 60, 360, 15, 0, "grip", SKIN[0], -1)
    hand(c, 740, 360, 15, 180, "grip", SKIN[0])
    c.tube([(-40, 420), (30, 372)], 60, 50, NAVY, **F)
    c.tube([(840, 420), (770, 372)], 60, 50, NAVY, **F)


# Arise = xuất hiện, phát sinh (vấn đề, cơ hội)
@s("Part 7/2024/assets/vocabulary-arise.webp")
def _(c):
    outdoor(c, 380, sun_=None, clouds=((110, 70, .8), (420, 60, .7)))
    [c.oval(x, y, r, r * .3, "#6d4a34", **F) for x, y, r in ((420, 450, 66), (590, 520, 74), (700, 420, 58))]
    for x, y, h in ((420, 450, 120), (590, 520, 150), (700, 420, 90)):
        c.poly([(x, y - h), (x + h * .5, y), (x - h * .5, y)], RED, **F)
        c.poly([(x, y - h + 24), (x + h * .36, y - 9), (x - h * .36, y - 9)], "#fff0dc", **F)
        c.text((x, y - h * .32), "!", h * .5, color=RED)
        c.poly(ellipse_pts(x, y, 66 if h == 120 else 74 if h == 150 else 58, 20, 20, 0, 180), "#8d6a4a", **F)
        leader(c, [(x, y - h - 14), (x, y - h - 60)], ORANGE, w=8, head=24)
    f = who(c, "bo", 200, 580, 420, "cheek", "upopen", "surprised", look=.8, role="worker")
    drops(c, f, -1)
    toolbox(c, 330, 585, 110)


# Imitative = bắt chước, mô phỏng
@s("Part 7/2024/assets/vocabulary-imitate.webp")
def _(c):
    room(c, "#f6efe6")
    for x, k in ((160, 1), (550, 0)):
        r = easel(c, x, 580, 250, 290)
        c.poly(rect_pts(r[0] + 6, r[1] + 6, r[2] - 6, r[3] - 6), "#dff0fb", **F)
        cat(c, x, r[3] - 14, 150, "#f0a35c")
        star(c, r[2] - 34, r[1] + 34, 16)
    f = who(c, "fay", 350, 585, 380, (12, 0, "grip"), "hip", "happy", look=-.9, role="artist")
    x, y = f["hands"][0]
    brush(c, x - 60, y - 25, 60, 20, BLUE, False)
    f = who(c, "leo", 735, 585, 380, (12, 0, "grip"), "chin", "smile", look=-1, role="artist")
    x, y = f["hands"][0]
    brush(c, x - 60, y - 25, 60, 20, RED, False)
    leader(c, [(700, 90), (310, 60)], "#9fb2cf", w=5, head=18, dashed=True)


# Trustee = người được ủy thác, thành viên hội đồng quản trị
@s("Part 7/2024/assets/vocabulary-trustee.webp")
def _(c):
    outdoor(c, 460, sun_=(400, 80), clouds=((200, 70, .7), (620, 60, .8)))
    house(c, 610, 540, 300, "#fbe3bd", BLUE)
    f = who(c, "gus", 350, 585, 440, (15, 8, "grip"), (16, 4, "grip"), "smile", look=-.3, role="suit")
    (a, b), (x, y) = f["hands"]
    clipb(c, a, b - 4, 70, 92, -6, 3)
    key(c, x, y + 8, 80, 70)
    who(c, "di", 90, 585, 350, "chest", "down", "happy", look=.9)
    who(c, "kid", 170, 590, 230, "wave", "down", "happy", look=.9)
    sack(c, 470, 585, 110)
    sack(c, 560, 588, 84)


# Prefabricated = được chế tạo sẵn, lắp ghép sẵn
@s("Part 7/2024/assets/vocabulary-prefabricated.webp")
def _(c):
    outdoor(c, 460, sun_=(80, 80), clouds=((250, 70, .8),))
    crane(c, 720, 560, 500, 330, d=-1)
    c.rrect(270, 540, 620, 562, "#aab4cc", r=4, **F)
    c.rrect(290, 380, 420, 540, "#fbe3bd", r=2, **F)
    c.rrect(320, 420, 390, 490, GLASS, r=4, **F)
    seg(c, 355, 420, 355, 490, WHITE, 5)
    X, Y = 490, 190
    c.line([(X, 96), (X - 60, Y)], DARK, w=4, smooth=False)
    c.line([(X, 96), (X + 60, Y)], DARK, w=4, smooth=False)
    c.rrect(X - 66, Y, X + 66, Y + 160, "#fbe3bd", r=2, **F)
    c.rrect(X - 26, Y + 50, X + 26, Y + 160, BROWN, r=3, **F)
    c.stroke(rect_pts(430, 384, 556, 540), ORANGE, w=5, closed=True)
    leader(c, [(X, 356), (X, 382)], ORANGE, w=8, head=24)
    who(c, "max", 180, 585, 370, "hip", "upopen", "happy", look=.8, role="worker")
    [c.rrect(20 + i * 16, 470, 28 + i * 16 + 0, 590, "#e6c89a", r=1, **F) for i in range(5)]
    who(c, "kim", 640, 590, 270, "wave", "hip", "happy", look=-.8, role="worker")


# Coalition = liên minh, liên hiệp (giữa các đảng/nhóm)
@s("Part 7/2024/assets/vocabulary-coalition.webp")
def _(c):
    full(c, "#eef0f8", "#c3cade", 480)
    [flag(c, x, 470, 400, col) for x, col in ((100, RED), (320, BLUE), (540, GREEN))]
    f = [behind(c, n, x, 420, 380, "up", "up", "happy", look=0, role=r, jacket=col, tie=WHITE) for n, x, r, col in (("hal", 190, "suit", RED), ("ivy", 400, "lady", BLUE), ("gus", 610, "suit", GREEN))]
    desk(c, 60, 420, 740, NAVY)
    star(c, 400, 500, 40)


# excel = vượt trội, xuất sắc, giỏi hơn người khác
@s("Part 7/2024/assets/vocabulary-excel.webp")
def _(c):
    blob(c)
    [c.rrect(x - 50, 540 - h, x + 50, 540, col, r=6, **F) for x, h, col in ((110, 120, "#c3cee6"), (240, 150, "#c3cee6"), (370, 270, GOLD), (500, 140, "#c3cee6"), (630, 100, "#c3cee6"))]
    [c.text((x, 516), t, 40, color=WHITE) for x, t in ((110, "62"), (240, "74"), (370, "100"), (500, "70"), (630, "58"))]
    f = who(c, "girl", 370, 270, 200, "cheer", "cheer", "laugh", look=0)
    medal(c, 370, 184, 15)
    [who(c, n, x, 540 - h, 190, "clap", "clap", "surprised", look=(370 - x) / 260) for n, x, h in (("kid", 110, 120), ("boy", 240, 150), ("cy", 500, 140), ("leo", 630, 100))]
    c.text((680, 110), "x²+y", 60, color=PURPLE)
    sparkles(c, [(280, 100), (460, 80), (480, 190)], ORANGE, 20)


# superfluous = thừa thãi, không cần thiết, dư thừa
@s("Part 7/2024/assets/vocabulary-superfluous.webp")
def _(c):
    blob(c)
    c.rrect(280, 30, 610, 570, WHITE, r=8, **F)
    c.stroke(rr(280, 30, 610, 570, 8), LINE, w=3, closed=True)
    for i in range(9):
        y = 90 + i * 54
        keep = i in (0, 4)
        c.rrect(316, y - 9, 570 - (i % 3) * 30, y + 9, GREEN if keep else "#d3d9e6", r=8, **F)
        if not keep:
            seg(c, 304, y + 8, 584 - (i % 3) * 30, y - 8, RED, 7)
        else:
            tick(c, 640, y, 34)
    f = who(c, "ivy", 140, 580, 430, "hip", (18, 0, "grip"), "think", look=.9)
    x, y = f["hands"][1]
    pen(c, x + 92, y + 12, 90, 188, RED)
    trash(c, 720, 570, 130)


# arbitrary = tùy tiện, thiếu cơ sở, độc đoán
@s("Part 7/2024/assets/vocabulary-arbitrary.webp")
def _(c):
    room(c, "#eef0fb")
    board(c, 480, 60, 770, 350)
    target(c, 625, 200, 100, False, ("#f3f5fa", "#c3cee6"))
    c.text((625, 130), "YES", 32, color=GREEN)
    c.text((625, 272), "NO", 32, color=RED)
    dart(c, 440, 220, 90, 8, RED)
    f = who(c, "gus", 230, 580, 430, "hip", (17, -4, "grip"), "smile", look=.9, role="suit")
    u = f["u"]
    hx, hy = f["head"]
    c.poly([(hx - 7.6 * u, hy - 2.6 * u), (hx + 7.6 * u, hy - 2.2 * u), (hx + 7.6 * u, hy + 1.6 * u), (hx - 7.6 * u, hy + 1.2 * u)], RED, **F)
    c.poly([(hx - 7 * u, hy - 1 * u), (hx - 13 * u, hy + 3 * u), (hx - 11 * u, hy - 2 * u)], tint(RED, -.1), **F)
    [who(c, n, x, 585, 250, l, "shrug", "confused", look=-.8) for n, x, l in (("di", 560, "shrug"), ("bo", 690, "cheek"))]


# spares no effort = không tiếc công sức
@s("Part 7/2024/assets/vocabulary-spares-no-effort.webp")
def _(c):
    full(c, "#e4f1fb", "#c9b48a", 520)
    star(c, 560, 70, 44)
    f = who(c, "gus", 420, 585, 360, "cheer", "cheer", "pain", look=.2, top=TEAL, sleeves="short")
    drops(c, f, -1)
    drops(c, f, 1)
    (a, b), (x, y) = f["hands"]
    c.rrect(min(a, x) - 40, min(b, y) - 26, max(a, x) + 40, min(b, y) - 4, WOOD, r=6, **F)
    Y = min(b, y) - 26
    who(c, "boy", 440, Y, 170, "hip", (12, -14, "open"), "happy", look=.8)
    y0 = books(c, 160, 580, 7, 150)
    mug(c, 160, y0, 50, RED)
    clock_(c, 160, 170, 60, 11, 0)
    leader(c, [(660, 520), (660, 280)], ORANGE, w=11, head=34)


# By comparison = so sánh mà nói; so với
@s("Part 7/2024/assets/vocabulary-by-comparison.webp")
def _(c):
    split(c, "#fdeae6", "#e4f5ea")
    clock_(c, 200, 120, 60, 12, 0)
    c.text((200, 224), "60 min", 50, color=RED)
    clock_(c, 600, 120, 60, 1, 0)
    c.text((600, 224), "5 min", 50, color=GREEN)
    c.poly([(600, 120), (600, 66)] + ellipse_pts(600, 120, 54, 54, 8, -90, -60), "#8fdca6", **F)
    [seg(c, a, 540, b, 540, "#c3cade", 14) for a, b in ((30, 370), (430, 770))]
    turtle(c, 170, 536, 200)
    rocket(c, 610, 430, 190, 90)
    speed(c, 430, 380, 4, 50, 32)
    vs(c, 400, 300, 46)


# come standard = có sẵn theo mặc định
@s("Part 7/2024/assets/vocabulary-come-standard.webp")
def _(c):
    full(c, "#cfe3f2")
    c.poly(rect_pts(-5, 230, 805, 330), "#a9d9a0", **F)
    c.poly([(180, 330), (290, 230), (330, 230), (470, 330)], "#9aa3b9", **F)
    c.poly([(-5, -5), (90, -5), (20, 300), (-5, 330)], "#4a5170", **F)
    c.poly(rect_pts(-5, 310, 805, 605), "#59607e", **F)
    c.poly(rect_pts(-5, 310, 805, 336), "#6d7596", **F)
    c.stroke(ellipse_pts(270, 420, 210, 170, 60), DARK, w=34, closed=True)
    c.oval(270, 415, 176, 146, WHITE, **F)
    c.stroke(ellipse_pts(270, 415, 176, 146, 50), LINE, w=5, closed=True)
    [c.stroke([(270 + 150 * math.cos(math.radians(a)), 415 + 124 * math.sin(math.radians(a))), (270 + 110 * math.cos(math.radians(a)), 415 + 88 * math.sin(math.radians(a)))], LINE, w=5) for a in range(0, 360, 45)]
    c.text((270, 418), "AIRBAG", 46, color=RED)
    c.rrect(530, 50, 770, 480, WHITE, r=16, **F)
    for i, f_ in enumerate((lambda x, y: (c.oval(x, y, 28, 25, "#dcebfa", **F), c.oval(x, y, 11, 10, BLUE, **F)), lambda x, y: fan(c, x, y + 28, 60), lambda x, y: wifi(c, x, y + 14, 34))):
        f_(596, 112 + i * 88)
        tick(c, 696, 112 + i * 88, 46)
    seg(c, 556, 368, 744, 368, "#c3cade", 5)
    c.text((650, 426), "+ $0", 70, color=GREEN)


# As a matter of fact = thực ra; thật ra mà nói
@s("Part 7/2024/assets/vocabulary-as-a-matter-of-fact.webp")
def _(c):
    room(c, "#fdf0dc")
    frame(c, 350, 160, 200, 220, NAVY, "hills")
    c.poly(rect_pts(264, 64, 436, 256), SKY, **F)
    c.poly([(350, 80), (362, 150), (390, 252), (370, 252), (350, 200), (330, 252), (310, 252), (338, 150)], STEEL, **F)
    seg(c, 334, 172, 366, 172, STEEL, 9)
    f = who(c, "di", 140, 580, 420, "chin", "point", "smile", look=.8)
    f = who(c, "bo", 660, 580, 430, (21, 2, "grip"), "hip", "laugh", look=-.7)
    x, y = f["hands"][0]
    c.rrect(x - 90, y - 70, x + 14, y + 60, WHITE, r=5, angle=-5, **F)
    c.poly(rect_pts(x - 80, y - 60, x + 4, y + 34), "#cfeefb", **F)
    c.poly([(x - 56, y - 54), (x - 50, y - 10), (x - 36, y + 34), (x - 48, y + 34), (x - 56, y + 8), (x - 64, y + 34), (x - 76, y + 34), (x - 62, y - 10)], STEEL, **F)
    bust(c, "bo", x - 20, y + 6, 26, "laugh", None or "#cfeefb")


# publicist = người phụ trách truyền thông, quảng bá
@s("Part 7/2024/assets/vocabulary-publicist.webp")
def _(c):
    full(c, "#f3ecfa", "#c9455a", 480)
    [c.rrect(x - 74, 40, x + 74, 230, col, r=6, **F) for x, col in ((520, ORANGE), (690, PURPLE))]
    [(bust(c, "fay", x, 120, 48, "happy", WHITE), stars(c, x, 200, 3, 12, 30)) for x in (520, 690)]
    f = who(c, "fay", 600, 580, 400, "wave", "hip", "happy", look=0, top=GOLD, skirt=GOLD)
    f = who(c, "eva", 380, 580, 400, (12, -8, "grip"), (22, 0, "open", 0), "laugh", look=-.8, jacket=NAVY)
    x, y = f["hands"][0]
    horn(c, x - 8, y - 28, 60, 180)
    regrip(c, f, 0)
    g = behind(c, "leo", 90, 600, 350, "front", (16, -7, "grip"), "smile", look=.9)
    x, y = g["hands"][1]
    camera(c, x + 4, y - 26, 84, flash=True)
    g = behind(c, "jo", 230, 620, 300, "front", (12, -6, "grip"), "happy", look=.9)
    x, y = g["hands"][1]
    mic(c, x + 12, y - 20, 66, 30)


# former = cựu, trước đây
@s("Part 7/2024/assets/vocabulary-former.webp")
def _(c):
    room(c, "#eef0f8")
    c.rrect(50, 60, 250, 320, GOLD, r=6, **F)
    c.poly(rect_pts(66, 76, 234, 260), "#dcd6cc", **F)
    bust(c, "ivy", 150, 176, 74, "smile", "#dcd6cc")
    c.text((150, 290), "2012 - 2024", 30, color=WHITE)
    behind(c, "jo", 620, 410, 420, "front", "front", "happy", look=-.4, role="suit")
    desk(c, 470, 410, 780)
    c.rrect(560, 470, 690, 526, GOLD, r=6, **F)
    c.text((625, 500), "CEO", 40, color=NAVY)
    carry(c, "ivy", 380, 585, 400, 116, lambda X, Y: (plant(c, X + 22, Y - 26, 76), box(c, X, Y + 38, 116, 76)), "smile", 28, look=-.7, jacket=STEEL)


# administrate = quản lý, điều hành
@s("Part 7/2024/assets/vocabulary-administrate.webp")
def _(c):
    blob(c)
    f = behind(c, "eva", 400, 440, 420, "front", (14, 0, "point", -60), "smile", look=0, role="lady", jacket=NAVY)
    desk(c, 220, 440, 580)
    laptop(c, 340, 440, 110, back=True)
    for (x, y), f_ in (((130, 130), lambda x, y: [bust(c, n, x + d, y, 26, "smile", WHITE) for n, d in (("leo", -28), ("fay", 28))]), ((670, 130), lambda x, y: coins(c, x, y + 34, 6, 32)), ((110, 380), lambda x, y: cal(c, x, y, 90, 84)), ((690, 380), lambda x, y: folder(c, x, y, 96))):
        c.oval(x, y, 78, 78, WHITE, **F)
        c.stroke(ellipse_pts(x, y, 78, 78, 40), BLUE, w=6, closed=True)
        f_(x, y)
        d = 1 if x < 400 else -1
        seg(c, x + d * 84, y + (30 if y < 200 else -20), 400 - d * 110, 250 + (0 if y < 200 else 60), "#b9c6de", 6)


# we offer upward and global mobility, tuition reimbursement = cơ hội thăng tiến, làm việc toàn cầu, hoàn học phí
@s("Part 7/2024/assets/vocabulary-upward-mobility.webp")
def _(c):
    blob(c)
    who(c, "ivy", 90, 580, 400, "hip", "point", "happy", look=.9, role="lady")
    for i, col in enumerate((BLUE, GREEN, ORANGE)):
        x = 270 + i * 195
        c.rrect(x - 86, 110, x + 86, 440, WHITE, r=18, **F)
        c.stroke(rr(x - 86, 110, x + 86, 440, 18), col, w=7, closed=True)
    ts = stairs(c, 200, 410, 140, 170, 4, BLUE)
    who(c, "leo", 322, ts[-1][1] if isinstance(ts[-1], (tuple, list)) else 240, 96, "cheer", "cheer", "happy")
    globe(c, 465, 290, 60)
    plane(c, 470, 180, 120, -10)
    hat_x = 660
    c.poly([(hat_x - 66, 200), (hat_x, 170), (hat_x + 66, 200), (hat_x, 230)], DARK, **F)
    c.poly([(hat_x - 36, 214), (hat_x, 230), (hat_x + 36, 214), (hat_x + 36, 246), (hat_x, 258), (hat_x - 36, 246)], DARK, **F)
    seg(c, hat_x + 52, 206, hat_x + 52, 250, GOLD, 5)
    bill(c, 660, 320, 100, -6)
    curve(c, (610, 372), (712, 372), 50, GREEN, 8, 24)
    [okc(c, x, 440, 26) for x in (270, 465, 660)]


# we are on track = đang đi đúng tiến độ
@s("Part 7/2024/assets/vocabulary-on-track.webp")
def _(c):
    outdoor(c, 400, sun_=(90, 80), clouds=((300, 70, .9),))
    rails(c, 520)
    train(c, 30, 520, 470, GREEN)
    flag(c, 744, 520, 260, RED, -1)
    [(c.oval(x, 560, 20, 20, GREEN if k else "#e0e4ee", **F), tick(c, x, 560, 22, WHITE) if k else None) for x, k in ((120, 1), (260, 1), (400, 1), (560, 0), (730, 0))]
    c.rrect(420, 60, 660, 160, WHITE, r=16, **F)
    progress(c, 446, 132, 634, .6, 20)
    c.text((540, 92), "60%", 40, color=GREEN)


# let's not overlook that = đừng quên rằng
@s("Part 7/2024/assets/vocabulary-overlook.webp")
def _(c):
    room(c, "#eef0fb")
    board(c, 120, 40, 560, 390)
    chart(c, 150, 70, 440, 360, (.2, .4, .34, .62, .86), GREEN, arrow=True)
    c.rrect(456, 300, 546, 376, "#fff2c9", r=8, **F)
    emoji(c, 501, 328, 20, "smile")
    stars(c, 501, 362, 3, 8, 20)
    ring(c, 501, 338, 66, 54, RED, 8)
    f = who(c, "kim", 670, 580, 430, (20, 0, "point"), "hip", "smile", look=-.9)
    [behind(c, n, x, 560, 270, "front", "chin", "surprised", look=.8) for n, x in (("gus", 130), ("jo", 300))]
    desk(c, 40, 540, 420, by=605)


# inattentive = thiếu tập trung
@s("Part 7/2024/assets/vocabulary-inattentive.webp")
def _(c):
    outdoor(c, 400, sun_=None, clouds=((110, 70, .8), (330, 50, .7)))
    road(c, 440)
    seg(c, 660, 200, 660, 470, STEEL, 14)
    r = 74
    c.poly([(660 + r * math.cos(math.radians(22.5 + 45 * k)), 140 + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)], RED, **F)
    c.text((660, 142), "STOP", 44, color=WHITE)
    c.text((764, 130), "!", 100, color=ORANGE)
    c.shape([(170, 400), (220, 250), (270, 226), (420, 226), (470, 250), (524, 366), (530, 400)], BLUE, **F)
    c.poly([(226, 372), (258, 268), (284, 252), (406, 252), (436, 268), (482, 372)], "#dff0fb", **F)
    f = behind(c, "leo", 330, 372, 236, "front", (8, 5, "grip"), "laugh", look=.5, top=ORANGE)
    x, y = f["hands"][1]
    phone(c, x + 8, y - 16, 52, 14, "#7fd0f0")
    c.stroke(ellipse_pts(430, 352, 14, 40, 30), DARK, w=9, closed=True)
    c.poly([(396, 250), (408, 250), (440, 374), (426, 374)], BLUE, **F)
    c.rrect(90, 370, 560, 500, BLUE, r=34, **F)
    c.rrect(300, 384, 644, 500, BLUE, r=44, **F)
    c.rrect(90, 466, 644, 502, tint(BLUE, .2), r=16, **F)
    seg(c, 340, 384, 340, 490, tint(BLUE, .2), 4)
    seg(c, 366, 410, 400, 410, NAVY, 7)
    c.oval(622, 426, 13, 18, "#ffe9a8", **F)
    [wheel(c, x, 506, 50) for x in (190, 530)]
    say(c, 180, 130, 130, 84, (290, 220), "LOL", size=40)
    speed(c, 20, 420, 4, 56, 28)


# feasible = khả thi
@s("Part 7/2024/assets/vocabulary-feasible.webp")
def _(c):
    blob(c)
    c.rrect(90, 60, 500, 330, "#3f6fb5", r=8, **F)
    [seg(c, 90, 60 + i * 45, 500, 60 + i * 45, "#5784c6", 2) for i in range(1, 6)]
    [seg(c, 90 + i * 51, 60, 90 + i * 51, 330, "#5784c6", 2) for i in range(1, 8)]
    c.stroke([(120, 250), (470, 250)], WHITE, w=7)
    c.stroke([(120, 250), (295, 130), (470, 250)], WHITE, w=6, smooth=True)
    [seg(c, x, 250, x, 250 - (1 - ((x - 295) / 175) ** 2) * 110, WHITE, 3) for x in (170, 220, 270, 320, 370, 420)]
    [seg(c, x, 250, x, 300, WHITE, 7) for x in (170, 420)]
    c.rrect(90, 370, 500, 560, WHITE, r=14, **F)
    for i, f_ in enumerate((lambda x, y: coin(c, x, y, 34), lambda x, y: clock_(c, x, y, 34), lambda x, y: bust(c, "max", x, y, 38, "happy", hat_="hard"))):
        x = 160 + i * 135
        f_(x, 432)
        tick(c, x, 520, 50)
    who(c, "eva", 640, 580, 420, "thumb", "hip", "happy", look=-.7, hat_="hard")


# profiled = được giới thiệu, được phân tích chi tiết
@s("Part 7/2024/assets/vocabulary-profiled.webp")
def _(c):
    full(c, "#e9eef8")
    c.poly([(120, 60), (400, 90), (400, 570), (120, 540)], RED, **F)
    c.poly([(400, 90), (680, 60), (680, 540), (400, 570)], WHITE, **F)
    c.text((262, 122), "LEADERS", 50, color=WHITE)
    behind(c, "eva", 262, 540, 520, "hip", "chest", "happy", look=.3, role="lady", jacket=NAVY)
    c.poly([(110, 536), (400, 566), (400, 605), (110, 605)], "#e9eef8", **F)
    c.text((540, 130), "HER STORY", 38, color=NAVY)
    [seg(c, 430, 176 + i * 26, 528, 176 + i * 26, GREY, 9) for i in range(13)]
    [seg(c, 556, 176 + i * 26, 652, 176 + i * 26, GREY, 9) for i in range(5)]
    shop(c, 604, 440, 96, 96, "#fbe3bd", None, ORANGE)
    [seg(c, 556, 470 + i * 22, 652, 470 + i * 22, GREY, 9) for i in range(2)]
    seg(c, 400, 90, 400, 568, "#c3cade", 5)


# Administrative = thuộc về hành chính
@s("Part 7/2024/assets/vocabulary-administrative.webp")
def _(c):
    room(c, "#eef4ee")
    cabinet(c, 90, 470, 130, 280, 4)
    shelf(c, 560, 60, 770, 220, 1)
    clock_(c, 300, 110, 46)
    f = behind(c, "di", 400, 410, 420, "phone", (14, 20, "grip"), "happy", look=.4, role="lady", glasses=True)
    desk(c, 190, 410, 780)
    x, y = f["hands"][0]
    phone(c, x - 4, y - 14, 64, -8)
    regrip(c, f, 0)
    x, y = f["hands"][1]
    pen(c, x + 4, y + 8, 54, -60)
    monitor(c, 270, 410, 130)
    pile(c, 600, 410, 7, 100)
    cal(c, 710, 370, 90, 78)
    c.rrect(470, 396, 540, 410, WHITE, r=2, **F)


# results in = dẫn tới, gây ra
@s("Part 7/2024/assets/vocabulary-results-in.webp")
def _(c):
    blob(c)
    cog(c, 150, 270, 90, BLUE)
    cog(c, 262, 370, 62, ORANGE, a0=10)
    c.oval(150, 270, 30, 30, WHITE, **F)
    c.oval(262, 370, 20, 20, WHITE, **F)
    leader(c, [(330, 290), (430, 290)], NAVY, w=20, head=54)
    van(c, 620, 400, 270, GREEN)
    speed(c, 440, 330, 3, 50, 28)
    clock_(c, 620, 140, 52, 12, 10)
    leader(c, [(710, 90), (710, 190)], GREEN, w=13, head=36)
    seg(c, 440, 404, 780, 404, "#c3cade", 8)
    ground(c, 180, 574, 110)
    who(c, "kim", 180, 566, 170, "up", "point", "happy", look=.8)


# It so happens that = tình cờ là, ngẫu nhiên là
@s("Part 7/2024/assets/vocabulary-it-so-happens.webp")
def _(c):
    outdoor(c, 460, sun_=(700, 80), clouds=((130, 80, .8),))
    f = who(c, "di", 180, 585, 410, "chin", (16, 0, "grip"), "surprised", look=.9)
    x, y = f["hands"][1]
    c.rrect(x - 14, y - 110, x + 76, y + 10, WHITE, r=5, **F)
    bust(c, "max", x + 31, y - 52, 36, "happy", "#dcebfa")
    who(c, "cy", 460, 585, 400, "wave", (19, -4, "open"), "laugh", look=-.6)
    who(c, "max", 640, 585, 420, "chest", "wave", "laugh", look=-.6)
    [star(c, a, b, 15) for a, b in ((560, 120), (590, 90))]
    say(c, 440, 80, 230, 84, (450, 170), "My friend!", size=36, ink=GREEN)


# expect to = mong đợi, dự kiến
@s("Part 7/2024/assets/vocabulary-expect-to.webp")
def _(c):
    blob(c)
    f = who(c, "max", 170, 580, 420, "chin", "point", "happy", look=.8, role="worker")
    c.shape(ellipse_pts(530, 230, 230, 170, 30), WHITE, **F)
    c.stroke(ellipse_pts(530, 230, 230, 170, 50), LINE, w=4, closed=True)
    [c.oval(x, y, r, r, "#dfe6f4", **F) for x, y, r in ((300, 220, 16), (264, 206, 10))]
    hall(c, 480, 340, 230)
    sparkles(c, [(360, 130), (600, 150)], ORANGE, 16)
    cal(c, 640, 250, 130, 120, {29: "o"}, title="MAY", cols=6, rows=5)
    c.rrect(330, 480, 750, 510, "#e0e4ee", r=14, **F)
    c.rrect(330, 480, 640, 510, GREEN, r=14, **F)
    flag(c, 740, 480, 80, RED)


# know-how = bí quyết, kiến thức thực tế
@s("Part 7/2024/assets/vocabulary-know-how.webp")
def _(c):
    room(c, "#eef0f8", "#aab4cc")
    c.rrect(420, 170, 740, 560, STEEL, r=14, **F)
    c.rrect(450, 200, 710, 430, "#3a4164", r=8, **F)
    [cog(c, x, y, r, col) for x, y, r, col in ((520, 280, 46, ORANGE), (600, 330, 38, YELLOW), (650, 260, 32, TEAL))]
    [c.stroke([(470, 400 - i * 14), (560, 410 - i * 6), (690, 390 - i * 20)], col, w=6, smooth=True) for i, col in enumerate((RED, GREEN))]
    [c.oval(480 + i * 40, 490, 13, 13, col, **F) for i, col in enumerate((GREEN, GREEN, YELLOW))]
    f = who(c, "nan", 250, 585, 420, "hip", (18, 0, "grip"), "smile", look=.9, role="mechanic")
    x, y = f["hands"][1]
    wrench(c, x + 5, y - 2, 104, 4)
    thought(c, 180, 84, 230, 130, (250, 160))
    bulb(c, 120, 78, 32)
    cog(c, 190, 84, 30, BLUE)
    hammer(c, 232, 108, 58, -55)
    toolbox(c, 110, 585, 130)


# Glowing article = bài viết ca ngợi, bài đánh giá tích cực
@s("Part 7/2024/assets/vocabulary-glowing-article.webp")
def _(c):
    full(c, "#fff1d0")
    c.glow(500, 290, 330, "#ffd34d", .8)
    c.rrect(330, 70, 690, 520, "#fffdf3", r=5, **F)
    c.text((510, 110), "DAILY NEWS", 44, color=NAVY)
    seg(c, 356, 142, 664, 142, NAVY, 4)
    c.poly(rect_pts(356, 160, 664, 330), SKY, **F)
    shop(c, 510, 330, 210, 150, "#fbe3bd", "BISTRO", RED)
    stars(c, 510, 366, 5, 22, 56)
    [seg(c, 356 + k * 160, 410 + i * 24, 496 + k * 160, 410 + i * 24, "#c3c8d6", 9) for k in (0, 1) for i in range(4)]
    f = who(c, "max", 160, 580, 420, "cheer", "cheer", "love", look=.8, role="chef")
    [heart(c, x, y, k) for x, y, k in ((290, 120, 18), (740, 160, 20), (250, 60, 13))]


# Undeterred = không nản lòng
@s("Part 7/2024/assets/vocabulary-undeterred.webp")
def _(c):
    full(c, "#4b5b8c", "#3a4672", 470)
    [cloud(c, x, y, k, "#7c8ab5") for x, y, k in ((140, 60, 1.3), (400, 40, 1.4), (670, 70, 1.3))]
    c.poly(rect_pts(240, 180, 560, 330), "#ffcf70", **F)
    who(c, "leo", 400, 330, 180, "cheer", (6, 0, "grip"), "shout", top=RED)
    c.rrect(220, 326, 580, 360, "#2b3357", r=4, **F)
    [c.rrect(x, 200, x + 50, 330, DARK, r=4, **F) for x in (184, 566)]
    rain(c, 20, 780, 90, 560, 60, "#a9c8f2")
    for i, (n, x) in enumerate((("cy", 90), ("jo", 220), ("di", 350), ("bo", 480), ("eva", 610), ("max", 720))):
        who(c, n, x, 640, 280, "cheer" if i % 2 else "wave", "cheer", "laugh", look=0, top=(YELLOW, TEAL, YELLOW, ORANGE, YELLOW, TEAL)[i])


# live up to = đáp ứng được kỳ vọng, xứng với
@s("Part 7/2024/assets/vocabulary-live-up-to.webp")
def _(c):
    outdoor(c, 460, sun_=(80, 80), clouds=((330, 60, .7),))
    tower(c, 600, 540, 260, 400, "#fbe3bd", 5, 6, roof=BLUE)
    c.rrect(510, 150, 690, 190, BLUE, r=5, **F)
    c.text((600, 171), "HOTEL", 32, color=WHITE)
    stars(c, 600, 100, 5, 20, 48)
    f = who(c, "fay", 170, 585, 420, "hip", (18, -6, "grip"), "happy", look=.9)
    x, y = f["hands"][1]
    X, Y = x + 60, y - 60
    c.rrect(X - 70, Y - 90, X + 70, Y + 80, WHITE, r=5, **F)
    c.poly(rect_pts(X - 60, Y - 80, X + 60, Y + 40), SKY, **F)
    tower(c, X, Y + 40, 64, 96, "#fbe3bd", 5, 5, roof=BLUE)
    stars(c, X, Y + 60, 5, 8, 20)
    c.text((420, 350), "=", 80, color=GREEN)
    luggage(c, 290, 585, 110, ORANGE)


# much-needed = rất cần thiết, đang cần gấp
@s("Part 7/2024/assets/vocabulary-much-needed.webp")
def _(c):
    full(c, "#fdd9a0", "#e9b96e", 420)
    sun(c, 660, 100, 60, "#ff9b3d")
    c.shape([(-20, 460), (160, 380), (360, 430), (560, 370), (820, 440), (820, 480), (-20, 480)], "#f0c67e", **F)
    [c.tube([(x, 470), (x, 470 - h)], 30, 28, "#5fae6e", **F) for x, h in ((740, 170),)]
    c.tube([(740, 390), (700, 380), (698, 340)], 18, 16, "#5fae6e", **F)
    f = who(c, "an", 300, 560, 400, (12, -4, "open"), (16, 4, "open"), "tired", look=.8, legs="kneel")
    drops(c, f, -1)
    drops(c, f, 1)
    g = who(c, "eva", 580, 585, 420, (22, 4, "grip"), "hip", "smile", look=-.9, hat_="straw")
    x, y = g["hands"][0]
    glass(c, x - 6, y + 40, 90, .85, "#6db7e8", w=30)
    marks(c, x - 6, y - 0, -90, 70, 96, 5, 26, WHITE, 6)
    [c.oval(60 + i * 46, 570 - i * 3, 14, 6, "#d6a257", **F) for i in range(4)]


# associated with = liên kết với
@s("Part 7/2024/assets/vocabulary-associated-with.webp")
def _(c):
    blob(c)
    luggage(c, 400, 420, 220, ORANGE)
    for (x, y), f_, t in (((130, 130), lambda x, y: plane(c, x, y, 110, -8), "$400"), ((670, 130), lambda x, y: tower(c, x, y + 44, 66, 92, "#fbe3bd", 3, 4, roof=BLUE), "$300"), ((130, 420), lambda x, y: taxi(c, x, y + 26, 100), "$50"), ((670, 420), lambda x, y: burger(c, x, y + 24, 80), "$90")):
        d = 1 if x < 400 else -1
        seg(c, x + d * 80, y + (10 if y < 200 else -10), 400 - d * 84, 300 + (-20 if y < 200 else 20), NAVY, 6)
        c.oval(x, y, 82, 82, WHITE, **F)
        c.stroke(ellipse_pts(x, y, 82, 82, 40), NAVY, w=6, closed=True)
        f_(x, y)
        tag(c, x, y + 100, t, RED, 34)


# Rest assured that = hãy yên tâm rằng
@s("Part 7/2024/assets/vocabulary-rest-assured.webp")
def _(c):
    full(c, "#e4f1fb", "#c3cade", 490)
    f = who(c, "ivy", 250, 580, 430, "chest", "upopen", "smile", look=.7, hat_="headset", lanyard=BLUE)
    shield(c, 400, 190, 110, BLUE, "tick")
    c.rrect(530, 330, 740, 560, ORANGE, r=36, **F)
    who(c, "gus", 636, 590, 390, "down", "down", "happy", look=-.8, legs="sit")
    lock(c, 400, 400, 60)


# incentives = ưu đãi, phần thưởng khuyến khích
@s("Part 7/2024/assets/vocabulary-incentive.webp")
def _(c):
    outdoor(c, 440, sun_=(80, 80), clouds=((330, 60, .7),))
    road(c, 490, dash=False)
    f = who(c, "bo", 260, 580, 400, (12, 2, "open"), (18, 0, "open", 0), "laugh", look=.9, legs="run", lean=8, role=None, tie=RED, top=WHITE)
    X = 560
    seg(c, 760, 60, 520, 120, WOOD, 11)
    hand(c, 762, 62, 13, 170, "grip", SKIN[0])
    c.tube([(840, 60), (790, 60)], 50, 46, NAVY, **F)
    seg(c, 520, 120, 520, 250, "#8b93ad", 4)
    gift(c, 520, 340, 100, RED)
    [coin(c, a, b, 20) for a, b in ((620, 290), (650, 340))]
    c.text((640, 240), "BONUS", 38, color=RED)
    speed(c, 60, 400, 4, 80, 30)


# Remain in place = vẫn còn hiệu lực, vẫn giữ nguyên
@s("Part 7/2024/assets/vocabulary-remain-in-place.webp")
def _(c):
    outdoor(c, 440, sun_=None, clouds=((120, 70, .8), (680, 60, .8)))
    seg(c, 400, 160, 400, 540, STEEL, 18)
    c.rrect(290, 60, 510, 300, BLUE, r=18, **F)
    c.text((400, 150), "P", 130, color=WHITE)
    c.text((400, 258), "2 HOURS", 42, color=WHITE)
    c.poly([(340, 560), (460, 560), (440, 516), (360, 516)], "#8b93ad", **F)
    lock(c, 400, 420, 56)
    for x, t in ((110, "JAN"), (690, "DEC")):
        cal(c, x, 330, 150, 140, {}, title=t, cols=6, rows=4)
    car(c, 600, 575, 190, RED)
    okc(c, 520, 70, 36)


# takeover = sự tiếp quản; vụ mua lại
@s("Part 7/2024/assets/vocabulary-takeover.webp")
def _(c):
    full(c, "#8fd0ee", "#5fb0db", 90)
    [c.oval(x, y, r, r, "#cfeefb", **F) for x, y, r in ((90, 180, 12), (120, 130, 8), (700, 160, 10), (740, 210, 14), (60, 480, 10))]
    c.stroke([(-10, 92), (100, 80), (200, 98), (300, 80), (400, 98), (500, 80), (600, 98), (700, 80), (810, 96)], WHITE, w=9, smooth=True)
    c.shape([(330, 330), (380, 220), (520, 180), (660, 240), (740, 330), (660, 440), (520, 480), (390, 440)], NAVY, **F)
    c.poly([(720, 330), (800, 240), (800, 430)], NAVY, **F)
    c.poly([(500, 186), (590, 120), (620, 214)], tint(NAVY, .15), **F)
    c.poly([(336, 330), (450, 262), (440, 330), (450, 400)], "#c94a55", **F)
    [c.poly([(352 + i * 26, 318 - i * 14), (366 + i * 26, 310 - i * 14), (366 + i * 26, 336 - i * 10)], WHITE, **F) for i in range(4)]
    [c.poly([(352 + i * 26, 342 + i * 14), (366 + i * 26, 350 + i * 14), (366 + i * 26, 324 + i * 10)], WHITE, **F) for i in range(4)]
    c.oval(500, 260, 22, 24, WHITE, **F)
    c.oval(494, 262, 10, 12, DARK, **F)
    seg(c, 474, 228, 524, 236, DARK, 7)
    tower(c, 600, 400, 80, 120, "#7d9bdc", 3, 4)
    fish(c, 190, 330, 180, ORANGE, -1)
    shop(c, 190, 356, 60, 56, "#fbe3bd", None, RED)


# wholly = hoàn toàn; toàn bộ
@s("Part 7/2024/assets/vocabulary-wholly.webp")
def _(c):
    blob(c)
    c.oval(290, 280, 190, 190, BLUE, **F)
    c.text((290, 282), "100%", 96, color=WHITE)
    hall(c, 640, 430, 250, sign="GOVERNMENT")
    curve(c, (640, 200), (480, 190), 50, GREEN, 13, 38)
    coins(c, 640, 566, 6, 40)
    coins(c, 560, 566, 3, 34)
    c.stroke(ellipse_pts(290, 280, 206, 206, 60), GOLD, w=8, closed=True)
    okc(c, 440, 440, 44)


# contingent = phụ thuộc vào, tùy thuộc vào
@s("Part 7/2024/assets/vocabulary-contingent.webp")
def _(c):
    blob(c)
    [behind(c, n, x, 330, 270, "front", "upopen", "smile", look=.2, role=r) for n, x, r in (("gus", 90, "suit"), ("ivy", 200, "lady"), ("hal", 310, "suit"))]
    desk(c, 20, 330, 390, by=470)
    c.text((200, 400), "BOARD", 44, color=WHITE)
    leader(c, [(410, 310), (500, 310)], NAVY, w=15, head=42)
    c.oval(455, 230, 40, 40, WHITE, **F)
    c.text((455, 232), "IF", 46, color=ORANGE)
    c.rrect(530, 130, 770, 470, WHITE, r=16, **F)
    c.stroke(rr(530, 130, 770, 470, 16), "#aab4cc", w=6, closed=True, smooth=False)
    c.text((650, 176), "DEAL", 48, color=NAVY)
    shake(c, 650, 280, 29, BLUE, ORANGE)
    seg(c, 566, 410, 734, 410, GREY, 6)
    lock(c, 650, 420, 66)
    tick(c, 200, 520, 50)


# nothing but = chỉ toàn; không gì khác ngoài
@s("Part 7/2024/assets/vocabulary-nothing-but.webp")
def _(c):
    room(c, "#e6f1f4", "#aab8d0")
    c.rrect(330, 50, 650, 570, "#b9cdea", r=18, **F)
    c.rrect(354, 74, 626, 546, "#f7fbff", r=10, **F)
    [c.rrect(354, y, 626, y + 8, "#b9cdea", r=2, **F) for y in (180, 296, 412)]
    [(c.oval(385 + i * 42, y - 22, 15, 18, "#e9ae78", **F), c.poly(ellipse_pts(385 + i * 42, y - 24, 14, 25, 20, 180, 360), "#e9ae78", **F), c.oval(380 + i * 42, y - 32, 3.5, 5, "#f8d9b8", **F)) for y in (180, 296, 412, 544) for i in range(6)]
    c.poly([(650, 60), (770, 90), (770, 590), (650, 562)], "#cfdef2", **F)
    f = who(c, "leo", 170, 585, 420, "head", "shrug", "sad", look=.9)


# dismissed = bị sa thải; bị bác bỏ; bị giải tán
@s("Part 7/2024/assets/vocabulary-dismissed.webp")
def _(c):
    room(c, "#eef0f8")
    door(c, 680, 520, 170, 370, open_=True, inside="#dff0fb")
    behind(c, "gus", 160, 420, 410, "hip", (22, -2, "point"), "angry", look=.9, role="suit")
    desk(c, 20, 420, 300)
    carry(c, "an", 470, 585, 400, 122, lambda X, Y: (plant(c, X + 28, Y - 26, 70), frame(c, X - 26, Y - 48, 44, 48, GOLD), box(c, X, Y + 38, 122, 76)), "sad", 28, look=.8, legs="walk")


# likewise = tương tự; cũng vậy
@s("Part 7/2024/assets/vocabulary-likewise.webp")
def _(c):
    blob(c)
    ground(c, 200, 574, 120)
    ground(c, 600, 574, 120)
    who(c, "di", 210, 566, 430, "wave", "thumb", "laugh", look=.8)
    who(c, "leo", 590, 566, 440, "thumb", "wave", "laugh", look=-.8)
    curve(c, (290, 130), (510, 130), -60, ORANGE, 11, 34)
    [c.rrect(370, y, 430, y + 14, GREEN, r=6, **F) for y in (300, 326)]
    [heart(c, x, 60, 16) for x in (210, 590)]


# typically = thường; thông thường
@s("Part 7/2024/assets/vocabulary-typically.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((90, 250, .7), (720, 260, .7)))
    road(c, 480)
    for i, t in enumerate(("M", "T", "W", "T", "F", "S", "S")):
        x = 82 + i * 106
        on = i != 3
        c.rrect(x - 48, 30, x + 48, 180, WHITE, r=10, **F)
        c.rrect(x - 48, 30, x + 48, 64, BLUE if on else "#c3cade", r=8, **F)
        c.text((x, 48), t, 28, color=WHITE)
        bike(c, x, 160, 78, GREEN) if on else bus(c, x, 156, 76, "#c3cade", n=3)
    ride(c, "eva", 400, 575, 320, "bike", GREEN, top=ORANGE)
    speed(c, 150, 430, 3, 70, 34)


# ordinarily = thông thường; trong điều kiện bình thường
@s("Part 7/2024/assets/vocabulary-ordinarily.webp")
def _(c):
    full(c, "#dfe8f5", "#c3cade", 520)
    c.rrect(330, 40, 770, 540, "#8fa3c9", r=4, **F)
    door(c, 480, 540, 200, 440, BLUE, open_=False)
    c.rrect(600, 110, 750, 330, WHITE, r=8, **F)
    c.text((675, 146), "HOURS", 30, color=NAVY)
    [c.text((675, 188 + i * 34), t, 26, color=NAVY) for i, t in enumerate(("Mon  8:00", "Tue  8:00", "Wed 8:00"))]
    c.rrect(610, 276, 740, 318, RED, r=6, **F)
    c.text((675, 298), "Today 10:00", 21, color=WHITE)
    clock_(c, 675, 420, 52, 8, 0)
    f = who(c, "gus", 180, 585, 420, "cheek", (18, 6, "grip"), "surprised", look=.8, role="suit")
    x, y = f["hands"][1]
    key(c, x + 4, y, 60, 10)


# membership dues = phí hội viên; lệ phí thành viên
@s("Part 7/2024/assets/vocabulary-membership-dues.webp")
def _(c):
    room(c, "#e4f1ee", "#aab8c9")
    f = behind(c, "jo", 600, 400, 380, (20, 8, "open"), "front", "happy", look=-.8, role="clerk")
    desk(c, 420, 400, 790, TEAL)
    g = who(c, "fay", 210, 585, 420, "hip", (22, 6, "grip"), "happy", look=.8, top=ORANGE)
    x, y = g["hands"][1]
    bill(c, x + 26, y - 4, 86, -8)
    bill(c, x + 30, y - 26, 86, 6)
    c.rrect(300, 50, 540, 200, NAVY, r=14, **F)
    bust(c, "fay", 352, 124, 38, "smile", WHITE)
    c.text((460, 90), "CLUB", 36, color=WHITE)
    [c.rrect(410, 122 + i * 26, 510 - i * 30, 134 + i * 26, "#8fa3dd", r=5, **F) for i in range(2)]
    cal(c, 716, 116, 130, 120, {0: "o"}, title="2026", cols=6, rows=5)
    dumbbell(c, 605, 500, 130, 0, WHITE)


# rewarding do-it-yourself project = dự án tự làm mang lại nhiều giá trị
@s("Part 7/2024/assets/vocabulary-diy.webp")
def _(c):
    room(c, "#fdf0dc")
    shelf(c, 430, 90, 730, 540, 4, WOOD)
    f = who(c, "max", 230, 580, 430, (14, 2, "grip"), "thumb", "happy", look=.6, apron=ORANGE)
    x, y = f["hands"][0]
    hammer(c, x, y - 6, 90, 60)
    toolbox(c, 110, 585, 130)
    star(c, 330, 90, 34)
    sparkles(c, [(390, 60), (760, 80), (400, 330)], ORANGE, 18)
    [seg(c, 280 + i * 20, 578 - i * 9, 420 + i * 10, 578 - i * 9, tint(WOOD, .1 * i), 9) for i in range(3)]


# considerable = đáng kể; khá lớn
@s("Part 7/2024/assets/vocabulary-considerable.webp")
def _(c):
    blob(c)
    c.poly([(330, 300)] + ellipse_pts(330, 300, 220, 220, 60, -90, 200), ORANGE, **F)
    c.poly([(318, 290)] + ellipse_pts(318, 290, 200, 200, 20, 206, 264), BLUE, **F)
    clock_(c, 400, 330, 84, 10, 10)
    coin(c, 210, 200, 26)
    f = who(c, "di", 660, 580, 380, "cheek", "cheek", "surprised", look=-.8)
    drops(c, f, 1)
    c.text((660, 120), "!", 110, color=RED)


# wrap up = kết thúc; hoàn tất
@s("Part 7/2024/assets/vocabulary-wrap-up.webp")
def _(c):
    room(c, "#eef0fb")
    board(c, 240, 40, 560, 280)
    [(tick(c, 280, 86 + i * 50, 30), seg(c, 316, 86 + i * 50, 520 - (i % 2) * 50, 86 + i * 50, GREY, 9)) for i in range(4)]
    clock_(c, 680, 120, 56, 12, 0)
    f = behind(c, "ivy", 400, 430, 330, "upopen", "upopen", "happy", look=0, role="lady")
    desk(c, 180, 430, 620, WOOD)
    book(c, 400, 416, 90, 24, BLUE)
    f = who(c, "gus", 124, 585, 390, "wave", (9, 14, "grip"), "happy", look=.6, role="suit", legs="walk")
    f = who(c, "jo", 690, 585, 390, (8, 15, "grip"), "hip", "happy", look=-.6, legs="walk")
    x, y = f["hands"][0]
    case_(c, x, y + 70, 80)
    mug(c, 520, 430, 40, RED)
    mug(c, 290, 430, 40, TEAL)


# custodial worker = nhân viên vệ sinh; lao công
@s("Part 7/2024/assets/vocabulary-custodial.webp")
def _(c):
    full(c, "#e9eef8", "#b9c6de", 440)
    [(c.rrect(20 + i * 98, 90, 110 + i * 98, 440, ("#e9a75f", "#e09a50")[i % 2], r=4, **F), [seg(c, 44 + i * 98, 120 + k * 14, 86 + i * 98, 120 + k * 14, "#b9743a", 4) for k in range(3)], c.oval(96 + i * 98, 270, 5, 5, WHITE, **F)) for i in range(8)]
    c.shape([(420, 560), (520, 520), (700, 530), (760, 570), (600, 596), (460, 592)], "#dcebfa", **F)
    f = who(c, "gus", 320, 585, 430, (16, 6, "grip"), (18, 12, "grip"), "happy", look=.8, role="cleaner")
    mop(c, 460, 585, 340, -14)
    bucket(c, 160, 585, 110, YELLOW, "#8fc4ea")
    c.poly([(650, 400), (700, 400), (740, 580), (610, 580)], YELLOW, **F)
    c.poly([(675, 440), (702, 490), (648, 490)], DARK, **F)
    c.text((675, 474), "!", 34, color=YELLOW)
    c.text((675, 530), "WET", 32, color=DARK)
    sparkles(c, [(540, 480), (590, 520)], WHITE, 16)


# housekeeper = người giúp việc; nhân viên dọn phòng
@s("Part 7/2024/assets/vocabulary-housekeeper.webp")
def _(c):
    room(c, "#f3ecfa", "#c9a98a")
    window(c, 180, 150, 200, 200, curtain=PURPLE)
    bed(c, 520, 560, 420, "#8fb4ec")
    f = who(c, "nan", 210, 585, 420, "hip", (21, 4, "grip"), "happy", look=.8, role="cleaner")
    x, y = f["hands"][1]
    [c.rrect(x - 10, y - 34 - i * 20, x + 100, y - 16 - i * 20, col, r=8, **F) for i, col in enumerate((WHITE, "#cfe3f7", WHITE))]
    c.rrect(x - 10, y - 14, x + 100, y + 4, "#cfe3f7", r=8, **F)
    sparkles(c, [(560, 260), (640, 300), (480, 290)], ORANGE, 16)
    bucket(c, 90, 590, 90, BLUE)
    spray_ = bottle(c, 96, 520, 60, GREEN)


# on an as-needed basis = khi cần; theo nhu cầu thực tế
@s("Part 7/2024/assets/vocabulary-as-needed.webp")
def _(c):
    split(c, "#e9f0fa", "#fff0dd")
    behind(c, "ivy", 200, 330, 300, "front", "front", "smile", look=.4, role="clerk")
    desk(c, 50, 330, 360, BLUE, 480)
    who(c, "an", 290, 590, 250, "down", "wave", "happy", look=-.5)
    for n, x in (("bo", 490), ("ivy", 600), ("kim", 700)):
        behind(c, n, x, 330, 300, "front", "wave" if n != "ivy" else "front", "happy", look=-.2, role="clerk", **({"top": PURPLE} if n == "kim" else {}))
    desk(c, 440, 330, 760, BLUE, 480)
    [who(c, n, x, 594, 230, "down", "down", "smile", look=-.2) for i, (n, x) in enumerate((("leo", 446), ("gus", 508), ("di", 570), ("jo", 632), ("cy", 694), ("max", 754)))]
    [phone(c, x, 80, 60, 12) for x in (490, 710)]
    [marks(c, x, 80, -90, 42, 58, 5, 30, ORANGE, 5) for x in (490, 710)]


# due on = đến hạn vào
@s("Part 7/2024/assets/vocabulary-due-on.webp")
def _(c):
    blob(c)
    c.rrect(90, 70, 400, 420, WHITE, r=16, **F)
    c.stroke(rr(90, 70, 400, 420, 16), LINE, w=4, closed=True)
    c.rrect(90, 70, 400, 160, RED, r=14, **F)
    [c.oval(x, 72, 11, 20, NAVY, **F) for x in (170, 320)]
    c.text((245, 118), "MAY", 50, color=WHITE)
    c.text((245, 262), "15", 150, color=NAVY)
    c.text((245, 376), "FRIDAY", 46, color=RED)
    f = who(c, "jo", 700, 580, 420, (19, 2, "grip"), "down", "happy", look=-.9)
    x, y = f["hands"][0]
    sheet(c, x - 44, y - 20, 110, 140, -4, 0)
    c.text((x - 44, y - 66), "REPORT", 21, color=NAVY)
    bars(c, x - 82, y + 38, (20, 40, 62), 18, 8, (BLUE, ORANGE, GREEN))
    leader(c, [(x - 112, y + 20), (412, 300)], GREEN, w=11, head=32)
    clock_(c, 245, 500, 46, 5, 0)


# to date = cho đến nay; tính đến nay
@s("Part 7/2024/assets/vocabulary-to-date.webp")
def _(c):
    blob(c)
    [c.rrect(70 + i * 88, 460 - h, 132 + i * 88, 460, col, r=6, **F) for i, (h, col) in enumerate(((90, "#a9c6f2"), (150, "#a9c6f2"), (120, "#a9c6f2"), (190, "#a9c6f2"), (310, GOLD)))]
    [c.stroke(rr(70 + i * 88, 460 - h, 132 + i * 88, 460, 6), "#c3cade", w=3, closed=True) for i, h in ((5, 200), (6, 200), (7, 200))]
    seg(c, 40, 464, 780, 464, NAVY, 7)
    seg(c, 500, 80, 500, 500, RED, 6)
    c.rrect(430, 500, 570, 548, RED, r=8, **F)
    c.text((500, 525), "TODAY", 34, color=WHITE)
    star(c, 453, 116, 32)
    [c.text((x, 380), "?", 60, color="#b9c2d8") for x in (541, 629, 717)]
    [c.text((101 + i * 88, 490), t, 20, color=STEEL) for i, t in enumerate(("2022", "2023", "2024", "2025"))]


# wit = sự hóm hỉnh; trí thông minh lanh lợi
@s("Part 7/2024/assets/vocabulary-wit.webp")
def _(c):
    room(c, "#5b4470", "#8d5a4a")
    [(seg(c, x, -5, x, 60, GOLD, 4), c.poly([(x - 40, 90), (x + 40, 90), (x + 20, 56), (x - 20, 56)], GOLD, **F), c.glow(x, 110, 90, "#ffe9a8", .5)) for x in (400,)]
    f = behind(c, "bo", 400, 400, 400, "shrug", "finger", "laugh", look=.4, role="suit")
    [behind(c, n, x, 400, 370, l, r, "laugh", look=d) for n, x, l, r, d in (("di", 130, "front", "clap", .8), ("gus", 260, "chest", "front", .8), ("eva", 560, "front", "chest", -.8), ("max", 690, "clap", "clap", -.8))]
    desk(c, 30, 400, 770, WHITE, 590, None)
    [(plate(c, x, 402, 90), glass(c, x + 56, 402, 50, .6, "#c94a55")) for x in (130, 380, 620)]
    say(c, 560, 90, 130, 100, (440, 190))
    bolt(c, 560, 92, 70)
    [c.text(p, "HA!", k, color=YELLOW, angle=a) for p, k, a in (((90, 110), 44, 12), ((230, 80), 36, -8), ((720, 150), 44, -10))]


# newcomer = người mới; kẻ mới đến
@s("Part 7/2024/assets/vocabulary-newcomer.webp")
def _(c):
    room(c, "#fdf0dc")
    door(c, 180, 530, 200, 420, BROWN, open_=True, inside="#dff0fb")
    f = who(c, "leo", 250, 585, 400, (8, 15, "grip"), "wave", "smile", look=.8, legs="walk")
    x, y = f["hands"][0]
    luggage(c, x - 8, 590, 130, RED)
    burst(c, 330, 110, 56, "DAY 1", ORANGE, size=25)
    for n, x, l, r in (("ivy", 490, "wave", "down"), ("jo", 605, "down", "down"), ("nan", 715, "down", "down")):
        who(c, n, x, 585, 390, l, r if r != "clap" else "chest", "happy", look=-.9)


# unlikely to surpass = khó có thể vượt qua; khó vượt trội hơn
@s("Part 7/2024/assets/vocabulary-unlikely-to-surpass.webp")
def _(c):
    outdoor(c, 460, sun_=(90, 80), clouds=((300, 60, .8),))
    [seg(c, x, 60, x, 560, STEEL, 12) for x in (480, 760)]
    seg(c, 474, 110, 766, 110, RED, 13)
    c.rrect(540, 46, 700, 92, NAVY, r=6, **F)
    c.text((620, 70), "RECORD", 34, color=WHITE)
    c.rrect(500, 490, 750, 560, BLUE, r=12, **F)
    f = who(c, "cy", 360, 470, 260, "cheer", (14, -4, "open"), "pain", look=.8, legs="run", lean=12, top=RED)
    drops(c, f, -1)
    leader(c, [(620, 300), (620, 136)], ORANGE, w=8, head=26, dashed=True)
    c.text((680, 230), "?", 80, color=ORANGE)
    speed(c, 200, 330, 3, 70, 30)


# sector = lĩnh vực; ngành; khu vực
@s("Part 7/2024/assets/vocabulary-sector.webp")
def _(c):
    blob(c)
    parts = (22, 20, 18, 40)
    cols = ("#c3cee6", "#d3dbea", "#b9c6de", ORANGE)
    pie(c, 400, 290, 210, parts, cols, pull=3)
    import math as m
    a = -90
    for i, p in enumerate(parts):
        t = m.radians(a + p * 1.8)
        a += p * 3.6
        x, y = 400 + (130 + (24 if i == 3 else 0)) * m.cos(t), 290 + (130 + (24 if i == 3 else 0)) * m.sin(t)
        (lambda: leaf(c, x - 10, y + 24, 56, -50), lambda: cart(c, x, y + 32, 70), lambda: pillb(c, x, y + 32, 60, RED), lambda: laptop(c, x, y + 38, 120))[i]()
    leader(c, [(140, 420), (140, 240)], GREEN, w=15, head=44)
    who(c, "hal", 690, 580, 380, "point", "hip", "happy", look=-.8, role="suit")


# pursue = theo đuổi; truy đuổi
@s("Part 7/2024/assets/vocabulary-pursue.webp")
def _(c):
    outdoor(c, 420, sun_=(90, 80), clouds=((330, 60, .8),))
    c.poly([(-10, 605), (-10, 540), (560, 440), (640, 440), (420, 605)], "#e9d9b4", **F)
    tower(c, 640, 440, 220, 300, WHITE, 4, 4, win="#a9cdf0")
    c.rrect(600, 160, 680, 240, RED, r=10, **F)
    c.rrect(630, 174, 650, 226, WHITE, r=3, **F)
    c.rrect(614, 190, 666, 210, WHITE, r=3, **F)
    f = who(c, "fay", 250, 575, 400, (9, 8, "grip"), (20, -8, "open", -30), "happy", look=.9, legs="run", lean=10)
    x, y = f["hands"][0]
    book(c, x + 6, y - 4, 64, 80, BLUE, 10)
    speed(c, 50, 400, 4, 70, 32)
    star(c, 520, 90, 26)


# reputation = danh tiếng; uy tín
@s("Part 7/2024/assets/vocabulary-reputation.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((90, 60, .8),))
    shop(c, 580, 550, 330, 380, "#fbe3bd", None, BLUE)
    c.rrect(450, 190, 710, 260, NAVY, r=8, **F)
    fish(c, 580, 226, 120, ORANGE)
    stars(c, 580, 130, 5, 26, 60)
    for i, (n, x) in enumerate((("di", 90), ("bo", 190), ("nan", 290))):
        who(c, n, x, 588, 340, "cheek" if i == 0 else "down", "thumb" if i else "down", "happy", look=.8 if i < 2 else -.8)
    say(c, 130, 130, 180, 90, (110, 230))
    stars(c, 130, 130, 3, 18, 44)
    say(c, 310, 180, 130, 80, (290, 240))
    fish(c, 312, 180, 76, ORANGE)


# highly regarded = được đánh giá cao; được trọng vọng
@s("Part 7/2024/assets/vocabulary-regarded.webp")
def _(c):
    full(c, "#e9eef8", "#c3cade", 500)
    c.poly([(400, -5), (460, -5), (560, 560), (240, 560), (340, -5)], "#fff3cf", **F)
    c.rrect(290, 470, 510, 580, GOLD, r=8, **F)
    star(c, 400, 526, 32, WHITE)
    f = who(c, "hal", 400, 470, 380, "wave", "chest", "smile", look=0, role="suit")
    for n, x, l, r in (("ivy", 80, "clap", "clap"), ("gus", 190, "clap", "clap"), ("jo", 610, "clap", "clap"), ("di", 720, "clap", "clap")):
        who(c, n, x, 590, 300, l, r, "love" if n in ("ivy", "di") else "happy", look=(400 - x) / 320)
    stars(c, 400, 44, 5, 20, 48)


# the annual open house = ngày hội mở cửa thường niên
@s("Part 7/2024/assets/vocabulary-open-house.webp")
def _(c):
    outdoor(c, 460, sun_=(90, 80), clouds=((700, 70, .8),))
    hall(c, 440, 520, 440, sign="SCHOOL")
    c.poly(rect_pts(390, 390, 490, 520), "#ffe9b8", **F)
    [c.poly([(440 + k * 50, 390), (440 + k * 92, 402), (440 + k * 92, 530), (440 + k * 50, 520)], BROWN, **F) for k in (-1, 1)]
    [balloon(c, x, y, 26, col) for x, y, col in ((250, 250, RED), (290, 220, YELLOW), (600, 230, BLUE), (640, 260, PINK))]
    c.rrect(300, 100, 580, 160, GREEN, r=8, **F)
    c.text((440, 131), "WELCOME!", 44, color=WHITE)
    who(c, "eva", 160, 590, 300, "down", "point", "happy", look=.8, legs="walk")
    who(c, "girl", 250, 592, 210, "wave", "down", "laugh", look=.8, legs="walk")
    who(c, "gus", 600, 590, 300, (18, 2, "open"), "down", "happy", look=-.8, role="suit")
    cal(c, 720, 420, 110, 100, {14: "o"}, title="YEARLY", cols=6, rows=5)


# deeply = một cách sâu sắc
@s("Part 7/2024/assets/vocabulary-deeply.webp")
def _(c):
    full(c, "#efe6f7", "#c9b0d9", 490)
    behind(c, "gus", 180, 400, 370, "chest", "upopen", "smile", look=.7, role="suit")
    lectern(c, 180, 580, 170, 180, PURPLE)
    f = who(c, "eva", 600, 585, 430, "chest", "cheek", "cry", look=-.8)
    X, Y = 400, 200
    [heart(c, X, Y, k, col) for k, col in ((110, "#fbd3de"), (82, "#f59ab0"), (54, RED))]


# stem = ngăn chặn, kìm lại (sự lan rộng)
@s("Part 7/2024/assets/vocabulary-stem.webp")
def _(c):
    full(c, "#dfeefa")
    c.poly(rect_pts(-5, 500, 805, 605), GRASS, **F)
    c.shape([(-20, 605), (-20, 190), (60, 150), (170, 170), (260, 130), (330, 190), (350, 300), (350, 605)], "#4f9bd6", **F)
    [c.stroke([(-10, 230 + i * 70), (80, 210 + i * 70), (170, 236 + i * 70), (260, 214 + i * 70), (330, 240 + i * 70)], "#a9d4f3", w=8, smooth=True) for i in range(5)]
    c.rrect(350, 150, 410, 605, "#9aa3b9", r=6, **F)
    [seg(c, 352, y, 408, y, "#7f89a3", 4) for y in range(190, 600, 44)]
    drops_ = [c.oval(x, y, 7, 10, "#7fc0ee", **F) for x, y in ((430, 170), (450, 200), (426, 220))]
    f = who(c, "bo", 520, 575, 400, (23, 0, "open", 180), (23, 6, "open", 15), "pain", look=-.9, lean=-10, role="worker")
    drops(c, f, 1)
    house(c, 700, 540, 130, "#fbe3bd", RED)
    bush_tree(c, 620, 530, 90)


# harm = sự tổn hại, tác hại
@s("Part 7/2024/assets/vocabulary-harm.webp")
def _(c):
    blob(c, "#fdeae6")
    c.rrect(60, 470, 400, 510, WHITE, r=5, **F)
    c.stroke(rr(60, 470, 400, 510, 5), LINE, w=3, closed=True)
    c.rrect(60, 470, 160, 510, ORANGE, r=5, **F)
    c.rrect(384, 470, 410, 510, RED, r=5, **F)
    c.stroke([(410, 460), (440, 410), (400, 360), (450, 300), (430, 240)], "#8b93ad", w=20, smooth=True)
    c.oval(430, 160, 80, 70, "#8b93ad", **F)
    c.rrect(392, 200, 468, 246, "#8b93ad", r=10, **F)
    [c.oval(430 + k * 30, 160, 18, 20, WHITE, **F) for k in (-1, 1)]
    c.poly([(430, 178), (420, 196), (440, 196)], WHITE, **F)
    [seg(c, x, 222, x, 244, WHITE, 5) for x in (412, 430, 448)]
    f = who(c, "hal", 640, 580, 420, "chest", "head", "pain", look=-.6)
    drops(c, f, 1)
    heart(c, 210, 250, 90, "#c94a55")
    c.stroke([(210, 200), (190, 244), (228, 268), (206, 320)], WHITE, w=8, smooth=False)
    c.oval(180, 250, 7, 9, DARK, **F)
    c.oval(242, 250, 7, 9, DARK, **F)
    c.stroke([(192, 288), (210, 278), (228, 288)], DARK, w=6, smooth=True)


# on behalf of = thay mặt cho; đại diện cho
@s("Part 7/2024/assets/vocabulary-on-behalf-of.webp")
def _(c):
    stage(c, spot=None)
    c.rrect(240, 50, 560, 224, "#eaf2fd", r=8, **F)
    [bust(c, n, x, 152, 44, "happy", WHITE) for n, x in (("cy", 300), ("jo", 400), ("nan", 500))]
    c.text((400, 82), "TEAM A", 34, color=NAVY)
    f = who(c, "eva", 400, 560, 310, (10, 6, "grip"), "wave", "happy", look=.2, top=TEAL, skirt=TEAL)
    x, y = f["hands"][0]
    trophy(c, x - 10, y + 20, 110)
    crowd(c, 610, 9, 86, 5)
    f = who(c, "gus", 600, 560, 320, "clap", "clap", "happy", look=-.7, role="suit")


# commonly = thường xuyên; phổ biến
@s("Part 7/2024/assets/vocabulary-commonly.webp")
def _(c):
    full(c, "#e9f0fa", "#c3cade", 480)
    city(c, 480, "#cfdaf0", 6)
    for i, (n, x) in enumerate((("leo", 80), ("ivy", 205), ("jo", 330), ("gus", 460), ("eva", 590), ("kim", 720))):
        f = who(c, n, x, 585, 330, "down", (6, 9, "grip") if i != 3 else "down", "smile", look=.3, legs="walk")
        X, Y = f["hands"][1]
        if i != 3:
            cup(c, X + 2, Y + 16, 58, RED)
            c.oval(x, 180, 22, 22, GREEN, **F)
            tick(c, x, 180, 24, WHITE)
        else:
            c.oval(x, 180, 22, 22, "#c3cade", **F)
    c.text((400, 90), "5 / 6", 80, color=RED)


# sincerely = chân thành; thành thật
@s("Part 7/2024/assets/vocabulary-sincerely.webp")
def _(c):
    blob(c, "#fdeef3")
    ground(c, 250, 574, 130)
    ground(c, 610, 574, 110)
    f = who(c, "hal", 230, 566, 420, "chest", (24, 2, "grip"), "sad", look=.8, lean=12, role="suit")
    x, y = f["hands"][1]
    [flower(c, x + dx, y + 46, h, col, 15) for dx, h, col in ((-16, 96, RED), (18, 96, PINK), (1, 112, RED))]
    c.poly([(x - 22, y - 8), (x + 24, y - 8), (x + 8, y + 58), (x - 6, y + 58)], "#cfe6f5", **F)
    hand(c, x, y + 14, 4.2, 0, "grip", SKIN[1])
    who(c, "nan", 620, 566, 390, (18, 4, "open"), "chest", "love", look=-.8)
    say(c, 200, 80, 220, 100, (262, 156), "I'm sorry", size=38)
    heart(c, 440, 120, 40)
    heart(c, 500, 170, 18)


# lately = gần đây; dạo này
@s("Part 7/2024/assets/vocabulary-lately.webp")
def _(c):
    blob(c)
    board(c, 260, 60, 780, 260)
    for i, t in enumerate(("JUL", "AUG", "SEP", "OCT", "NOV")):
        x = 316 + i * 102
        on = i > 2
        c.text((x, 100), t, 28, color=NAVY if on else "#b9c2d8")
        emoji(c, x, 172, 36, "sad" if on else "happy", ORANGE if on else "#e0e4ee")
    c.stroke(rr(570, 74, 774, 228, 14), RED, w=6, closed=True)
    c.poly([(724, 296), (704, 270), (744, 270)], RED, **F)
    c.text((724, 318), "NOW", 34, color=RED)
    f = behind(c, "cy", 330, 450, 360, "cheek", "front", "tired", look=.6)
    desk(c, 170, 450, 560)
    mug(c, 460, 450, 60, RED)
    pile(c, 230, 450, 5, 80)
    zzz(c, 180, 300, 34)


# concerned about = lo lắng về
@s("Part 7/2024/assets/vocabulary-concerned.webp")
def _(c):
    full(c, "#4b5590", "#5f5478", 470)
    window(c, 640, 130, 170, 150, "#2b3263", lambda a, b, d, e: moon(c, 650, 126, 26))
    sofa(c, 580, 560, 300, PURPLE)
    c.glow(580, 400, 130, "#a9c6ff", .55)
    f = who(c, "boy", 580, 580, 290, (6, 9, "grip"), (6, 9, "grip"), "surprised", look=0, legs="sit")
    X = (f["hands"][0][0] + f["hands"][1][0]) / 2
    phone(c, X, f["hands"][0][1] - 8, 66, scr="#dff0ff")
    for n, x, l, r in (("eva", 130, "cheek", "down"), ("max", 270, "down", "chin")):
        f = who(c, n, x, 585, 420, l, r, "worried", look=.9)
    drops(c, f, 1)
    clock_(c, 430, 110, 44, 11, 30)


# profoundly = một cách sâu sắc; hết sức
@s("Part 7/2024/assets/vocabulary-profoundly.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 400, 605), "#8b93ad", **F)
    c.poly(rect_pts(-5, 460, 400, 605), "#6d7590", **F)
    cloud(c, 130, 80, 1.2, "#6d7590")
    cloud(c, 290, 110, .9, "#6d7590")
    rain(c, 40, 360, 130, 420, 24, "#b9c2d8")
    c.poly(rect_pts(400, -5, 805, 605), SKY, **F)
    c.poly(rect_pts(400, 460, 805, 605), GRASS, **F)
    sun(c, 690, 90, 44)
    mountain(c, 640, 460, 280, 170, "#8fa3c9")
    [flower(c, x, 580, 80, col) for x, col in ((470, RED), (760, PINK), (720, YELLOW), (500, PURPLE))]
    who(c, "an", 190, 580, 380, "cheek", "down", "sad", look=.4, top="#59607e", bottom="#3a4060")
    who(c, "an", 610, 580, 400, "cheer", "cheer", "laugh", look=0, top=ORANGE)
    c.oval(400, 320, 62, 62, WHITE, **F)
    leader(c, [(364, 320), (440, 320)], RED, w=15, head=42)


# overly = quá mức; thái quá
@s("Part 7/2024/assets/vocabulary-overly.webp")
def _(c):
    outdoor(c, 440, sun_=(690, 80), clouds=((120, 70, .8),))
    c.oval(560, 560, 80, 18, "#7fc0ee", **F)
    f = who(c, "leo", 300, 575, 430, (16, 4, "open"), (14, -6, "grip"), "worried", look=.8, hat_="helmet")
    u = f["u"]
    drops(c, f, -1)
    x, y = f["hands"][1]
    c.stroke(ellipse_pts(300, f["hy"] - 3 * u, 62, 38, 40), RED, w=26, closed=True)
    [c.poly(ellipse_pts(300, f["hy"] - 3 * u, 74, 50, 6, a, a + 22) + ellipse_pts(300, f["hy"] - 3 * u, 50, 26, 6, a + 22, a), WHITE, **F) for a in (20, 110, 200, 290)]
    umbrella(c, x + 4, y - 132, 100, BLUE, 144)
    [c.rrect(300 + k * 20 - 15, 480, 300 + k * 20 + 15, 512, ORANGE, r=8, **F) for k in (-1, 1)]
    hx, hy = f["head"]
    [c.oval(hx + k * 3.1 * u, hy - .4 * u, 2.6 * u, 2.2 * u, "#cfe6fb", **F) for k in (-1, 1)]
    [c.stroke(ellipse_pts(hx + k * 3.1 * u, hy - .4 * u, 2.6 * u, 2.2 * u, 24), DARK, w=5, closed=True) for k in (-1, 1)]
    [c.oval(hx + k * 3.1 * u + 2, hy - .4 * u, 3, 4, DARK, **F) for k in (-1, 1)]
    f = who(c, "girl", 690, 580, 250, "shrug", "shrug", "confused", look=-.8)


# bidder = người đấu giá; người trả giá
@s("Part 7/2024/assets/vocabulary-bidder.webp")
def _(c):
    full(c, "#efe6f7", "#b98a6a", 480)
    f0 = behind(c, "gus", 150, 360, 330, "front", (14, -10, "grip"), "shout", look=.6, role="suit")
    lectern(c, 150, 520, 160, 170, NAVY)
    gavel(c, f0["hands"][1][0] - 8, f0["hands"][1][1] + 4, 90, -40, False)
    easel_ = easel(c, 420, 480, 220, 210)
    r = easel_
    c.poly(rect_pts(r[0] + 8, r[1] + 8, r[2] - 8, r[3] - 8), "#ffd9a8", **F)
    sun(c, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, 24, ORANGE, False)
    c.stroke(rect_pts(*r), GOLD, w=9, closed=True, smooth=False)
    tag(c, 640, 110, "$9,000", RED, 48)
    for i, (n, x, k) in enumerate((("di", 330, "12"), ("bo", 480, None), ("ivy", 620, "27"), ("max", 740, None))):
        f = behind(c, n, x, 610, 330, "front", "up" if k else "chin", "happy" if n == "ivy" else "smile", look=-.7)
        X, Y = f["hands"][1]
        if k:
            seg(c, X, Y + 10, X, Y - 30, WOOD, 8)
            c.oval(X, Y - 58, 38, 38, WHITE, **F)
            c.stroke(ellipse_pts(X, Y - 58, 38, 38, 30), RED, w=5, closed=True)
            c.text((X, Y - 57), k, 38, color=NAVY)


# alternatively = ngoài ra; hoặc thay vào đó
@s("Part 7/2024/assets/vocabulary-alternatively.webp")
def _(c):
    full(c, "#cfe9cf")
    c.stroke([(120, 520), (180, 380), (260, 200), (430, 130), (640, 170)], "#f3ead2", w=66, smooth=True)
    c.stroke([(120, 520), (330, 500), (520, 420), (640, 230)], "#f3ead2", w=66, smooth=True)
    bus(c, 330, 190, 150, ORANGE, n=3)
    f = who(c, "jo", 480, 480, 170, "down", "wave", "happy", look=.8, legs="walk")
    who(c, "cy", 110, 580, 250, "chin", "shrug", "think", look=.8)
    c.rrect(590, 60, 770, 220, BLUE, r=14, **F)
    c.text((680, 94), "STATION", 32, color=WHITE)
    c.rrect(630, 120, 730, 196, WHITE, r=14, **F)
    c.rrect(644, 132, 716, 164, GLASS, r=5, **F)
    [c.oval(x, 180, 7, 7, YELLOW, **F) for x in (650, 710)]
    [seg(c, 640 + k * 80, 200, 630 + k * 100, 214, WHITE, 5) for k in (0, 1)]
    [bush_tree(c, x, y, 90) for x, y in ((60, 260), (420, 320), (300, 370), (700, 460), (740, 560), (610, 560))]
    [(c.oval(x, y, 28, 28, col, **F), c.text((x, y), t, 34, color=WHITE)) for x, y, t, col in ((210, 270, "A", ORANGE), (360, 540, "B", GREEN))]


# alternate = xen kẽ; thay thế; luân phiên
@s("Part 7/2024/assets/vocabulary-alternate.webp")
def _(c):
    blob(c)
    for i, t in enumerate(("MON", "TUE", "WED", "THU", "FRI", "SAT")):
        x = 90 + i * 124
        k = i % 2
        c.rrect(x - 56, 60, x + 56, 240, "#dcebfa" if k == 0 else "#ffe4cc", r=12, **F)
        c.text((x, 88), t, 28, color=NAVY)
        bust(c, ("leo", "eva")[k], x, 166, 42, "smile", WHITE)
    [curve(c, (90 + i * 124, 252), (204 + i * 124, 252), 40, (BLUE, ORANGE)[i % 2], 7, 20) for i in range(5)]
    f = who(c, "leo", 270, 590, 270, "hip", (13, 4, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    plate(c, x + 14, y - 10, 60)
    f = who(c, "eva", 530, 590, 260, (13, 4, "open"), "hip", "happy", look=-.8)
    curve(c, (340, 380), (460, 380), -40, GREEN, 8, 24)
    curve(c, (460, 540), (340, 540), -40, GREEN, 8, 24)


# hard-earned money = tiền kiếm được bằng mồ hôi công sức
@s("Part 7/2024/assets/vocabulary-hard-earned.webp")
def _(c):
    outdoor(c, 430, sun_=(690, 90), clouds=((120, 70, .8),))
    c.shape([(480, 580), (540, 470), (640, 440), (740, 490), (790, 580)], "#b9774a", **F)
    f = who(c, "max", 300, 580, 430, (14, 6, "grip"), "head", "tired", look=.6, role="worker")
    drops(c, f, -1)
    drops(c, f, 1)
    x, y = f["hands"][0]
    c.tube([(x, y - 50), (x - 24, 560)], 9, 9, WOOD, **F)
    c.poly([(x - 46, 530), (x - 2, 536), (x - 10, 590), (x - 40, 588)], STEEL, **F)
    [bill(c, 560 + i * 8, 330 - i * 12, 130, -6 + i * 5) for i in range(3)]
    coins(c, 700, 360, 4, 30)
    marks(c, 600, 310, -90, 90, 124, 7, 24, YELLOW, 8)


# informed financial decisions = quyết định tài chính sáng suốt; có cơ sở
@s("Part 7/2024/assets/vocabulary-informed-decisions.webp")
def _(c):
    room(c, "#eef4ee")
    f = behind(c, "kim", 260, 420, 420, "chin", (14, 6, "grip"), "think", look=.8)
    x, y = f["hands"][1]
    mag(c, x + 24, y - 20, 30, 135)
    desk(c, 40, 420, 760)
    y0 = books(c, 110, 420, 4, 110)
    openbook(c, 400, 414, 130)
    bulb(c, 300, 60, 34)
    for i, (f_, ok) in enumerate(((lambda x, y: pig(c, x, y + 34, 84), 1), (lambda x, y: chart(c, x - 40, y - 34, x + 40, y + 34, (.8, .5, .6, .1), RED), 0), (lambda x, y: house(c, x, y + 38, 84), 1))):
        X = 470 + i * 122
        c.rrect(X - 54, 90, X + 54, 270, WHITE, r=12, **F)
        f_(X, 160)
        tick(c, X, 240, 34) if ok else xmark(c, X, 240, 28, RED)


# move beyond = vượt qua, tiến xa hơn (so với hiện tại)
@s("Part 7/2024/assets/vocabulary-move-beyond.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 360, 605), "#c3c8d6", **F)
    c.poly(rect_pts(-5, 480, 360, 605), "#a3a9bb", **F)
    c.poly(rect_pts(360, -5, 805, 605), "#dff0fb", **F)
    c.poly(rect_pts(360, 480, 805, 605), "#a9d9b4", **F)
    seg(c, 360, 0, 360, 605, WHITE, 12)
    c.rrect(50, 380, 240, 470, "#7d8499", r=10, **F)
    c.rrect(80, 330, 210, 390, "#8f96aa", r=6, **F)
    c.rrect(90, 260, 200, 344, "#e9ebf1", r=3, **F)
    [c.oval(76 + i * 28, 420 + j * 24, 9, 8, "#e9ebf1", **F) for i in range(6) for j in range(2)]
    [seg(c, 104, 280 + i * 18, 186, 280 + i * 18, "#a3a9bb", 5) for i in range(3)]
    c.poly([(20, 470), (270, 470), (270, 490), (20, 490)], "#8d93a6", **F)
    f = who(c, "eva", 430, 580, 430, "cheer", (18, -2, "open"), "laugh", look=.9, legs="run", lean=6)
    robot(c, 690, 560, 230, TEAL, arm=1)
    rocket(c, 700, 150, 150, 40)
    sparkles(c, [(600, 90), (560, 220)], YELLOW, 20)


# outcomes = kết quả, hệ quả
@s("Part 7/2024/assets/vocabulary-outcomes.webp")
def _(c):
    blob(c)
    [(c.rrect(x - 100, 110, x + 100, 400, WHITE, r=14, **F), c.stroke(rr(x - 100, 110, x + 100, 400, 14), col, w=6, closed=True)) for x, col in ((130, "#c3cade"), (670, GREEN))]
    bust(c, "leo", 130, 200, 54, "sad", "#e9eef8")
    c.text((130, 330), "45", 90, color=RED)
    bust(c, "leo", 670, 200, 54, "happy", "#d6f1df")
    c.text((670, 330), "95", 90, color=GREEN)
    star(c, 750, 120, 28)
    board(c, 300, 180, 500, 310, "#4f9b7d", BROWN)
    c.text((400, 246), "a + b", 44, color=WHITE)
    [behind(c, n, x, 430, 170, "front", "up" if i else "front", "smile", look=.2) for i, (n, x) in enumerate((("leo", 350), ("cy", 450)))]
    desk(c, 296, 430, 504, by=500)
    leader(c, [(236, 370), (290, 370)], NAVY, w=11, head=30)
    leader(c, [(510, 370), (564, 370)], NAVY, w=11, head=30)
    arrow_ = leader(c, [(130, 560), (400, 540), (670, 450)], GREEN, w=12, head=36)


# intentional = có chủ đích, cố ý
@s("Part 7/2024/assets/vocabulary-intentional.webp")
def _(c):
    room(c, "#fdf0dc")
    desk(c, 60, 380, 560, WOOD, 590)
    cat(c, 330, 384, 250, "#f0a35c")
    c.tube([(400, 330), (470, 340), (524, 350)], 34, 28, "#f0a35c", **F)
    c.oval(530, 350, 18, 16, "#fbe3c8", **F)
    with turn(c, 590, 370, 28):
        mug(c, 590, 420, 84, BLUE, hot=False)
    c.shape([(620, 440), (640, 420), (654, 470), (640, 520), (622, 490)], "#8d5a3c", **F)
    [c.oval(x, y, 7, 10, "#8d5a3c", **F) for x, y in ((664, 530), (630, 548), (690, 500))]
    who(c, "di", 712, 590, 340, "cheek", "cheek", "surprised", look=-.8)


# repetition = sự lặp lại
@s("Part 7/2024/assets/vocabulary-repetition.webp")
def _(c):
    blob(c)
    f = who(c, "cy", 170, 580, 420, "chin", (13, 6, "grip"), "happy", look=.8)
    x, y = f["hands"][1]
    c.rrect(x - 10, y - 90, x + 90, y - 10, WHITE, r=8, **F)
    c.stroke(rr(x - 10, y - 90, x + 90, y - 10, 8), RED, w=4, closed=True)
    apple(c, x + 40, y - 46, 24)
    [(c.rrect(380, 70 + i * 130, 590, 160 + i * 130, WHITE, r=20, **F), c.stroke(rr(380, 70 + i * 130, 590, 160 + i * 130, 20), LINE, w=3, closed=True), c.text((440 + 60, 116 + i * 130), "apple", 46, color=NAVY), apple(c, 414, 116 + i * 130, 18)) for i in range(4)]
    c.stroke(ellipse_pts(690, 310, 62, 200, 60, -80, 110), ORANGE, w=11)
    c.poly([(690, 80), (690, 140), (646, 108)], ORANGE, **F)
    c.text((700, 310), "x4", 60, color=ORANGE)


# exposure = sự tiếp xúc (với ngôn ngữ, môi trường...)
@s("Part 7/2024/assets/vocabulary-exposure.webp")
def _(c):
    blob(c)
    f = who(c, "ivy", 400, 580, 380, "ear", "wave", "happy", look=0, hat_="headset")
    its = [((130, 130), lambda x, y: tv(c, x, y + 50, 130)), ((670, 130), lambda x, y: say(c, x + 6, y - 14, 150, 80, (x - 40, y + 66), "HELLO", size=32, ink=BLUE)), ((110, 400), lambda x, y: openbook(c, x, y + 30, 120)), ((690, 400), lambda x, y: phone(c, x, y, 110, 6))]
    for (x, y), f_ in its:
        f_(x, y)
        d = 1 if x < 400 else -1
        leader(c, [(x + d * 90, y + (24 if y < 200 else -20)), (400 - d * 100, 260 + (0 if y < 200 else 60))], ORANGE, w=9, head=28)
    [c.text(p, t, k, color=col) for p, t, k, col in (((130, 124), "ABC", 34, NAVY), ((400, 60), "ENGLISH", 50, NAVY))]
    note(c, 300, 130, 34)
    note(c, 500, 120, 34)


# professional needs = nhu cầu chuyên môn, nhu cầu nghề nghiệp
@s("Part 7/2024/assets/vocabulary-professional-needs.webp")
def _(c):
    blob(c)
    c.rrect(60, 60, 470, 480, WHITE, r=16, **F)
    c.stroke(rr(60, 60, 470, 480, 16), LINE, w=3, closed=True)
    for i, f_ in enumerate((lambda x, y: laptop(c, x, y + 26, 84), lambda x, y: say(c, x, y - 6, 80, 46, (x - 20, y + 34), "Hi!", size=26), lambda x, y: bars(c, x - 34, y + 30, (22, 40, 60), 18, 6, (BLUE, ORANGE, GREEN)), lambda x, y: cert(c, x, y, 76))):
        f_(130, 116 + i * 96)
        c.rrect(210, 108 + i * 96, 360 - (i % 2) * 30, 124 + i * 96, GREY, r=7, **F)
        tick(c, 416, 116 + i * 96, 40)
    f = who(c, "hal", 630, 580, 440, (13, 0, "point"), (6, 15, "grip"), "happy", look=-.6, role="suit")
    x, y = f["hands"][1]
    case_(c, x + 4, y + 76, 90)


# discontinued = bị ngừng (sản xuất, cung cấp)
@s("Part 7/2024/assets/vocabulary-discontinued.webp")
def _(c):
    full(c, "#e9ecf3", "#b9c1d2", 520)
    c.rrect(60, 400, 740, 440, "#59607e", r=20, **F)
    [c.oval(90 + i * 68, 420, 13, 13, "#aab4cc", **F) for i in range(10)]
    [seg(c, x, 440, x, 560, "#8b93ad", 16) for x in (130, 400, 670)]
    [(c.rrect(x - 44, 250, x + 44, 400, "#aab4cc", r=10, **F), c.rrect(x - 34, 264, x + 34, 316, "#dfe3ec", r=4, **F), [c.oval(x - 22 + a * 22, 336 + b * 20, 7, 6, "#dfe3ec", **F) for a in range(3) for b in range(3)]) for x in (170, 330, 490)]
    c.stroke(rr(606, 250, 694, 400, 10), "#aab4cc", w=4, closed=True)
    ban(c, 330, 300, 130, RED)
    f = None
    tag(c, 640, 120, "LAST 3", RED, 44)


# while away = trong lúc đi vắng
@s("Part 7/2024/assets/vocabulary-while-away.webp")
def _(c):
    split(c, "#fdf0dc", "#cfe9fb")
    c.rrect(140, 230, 260, 420, "#8b93ad", r=26, **F)
    desk(c, 40, 400, 360, WOOD, 560)
    pile(c, 90, 400, 8, 80)
    deskphone(c, 290, 400, 90, RED)
    marks(c, 290, 350, -90, 40, 62, 5, 32, ORANGE, 6)
    monitor(c, 190, 400, 110)
    c.rrect(66, 60, 330, 160, WHITE, r=10, **F)
    clock_(c, 112, 110, 32, 2, 0)
    [bust(c, n, x, 112, 26, "smile", "#e9eef8") for n, x in (("gus", 190), ("jo", 246))]
    c.stroke(ellipse_pts(300, 112, 26, 26, 30), RED, w=4, closed=True)
    c.text((300, 113), "?", 36, color=RED)
    [cloud(c, x, y, k) for x, y, k in ((480, 90, .8), (720, 210, .9), (490, 520, 1.1))]
    plane(c, 600, 170, 330, -10)
    f = who(c, "eva", 650, 590, 300, (13, 23, "grip"), "wave", "happy", look=.3, role="lady", jacket=NAVY)
    x, y = f["hands"][0]
    luggage(c, x - 12, 592, 112, RED, y + 2)
    regrip(c, f, 0)


# solid financial ground = nền tảng tài chính vững chắc
@s("Part 7/2024/assets/vocabulary-solid-financial-ground.webp")
def _(c):
    full(c, SKY)
    cloud(c, 130, 90, 1)
    cloud(c, 660, 120, .9)
    tower(c, 400, 350, 210, 280, BLUE, 4, 5, roof=NAVY)
    c.poly([(150, 350), (650, 350), (700, 480), (100, 480)], "#8b93ad", **F)
    c.poly([(100, 480), (700, 480), (740, 605), (60, 605)], "#6d7590", **F)
    [c.line([(x, 352), (x + (x - 400) * .2, 478)], "#7a829c", w=4, smooth=False) for x in (260, 400, 540)]
    [c.line([(x, 484), (x + (x - 400) * .2, 600)], "#5b6380", w=4, smooth=False) for x in (200, 330, 470, 600)]
    [coin(c, x, 418, 28) for x in (210, 330, 470, 590)]
    [coin(c, x, 545, 32) for x in (130, 265, 400, 535, 670)]
    shield(c, 590, 230, 84, GREEN)
    f = who(c, "gus", 220, 352, 220, "hip", "cheer", "happy", look=.6, role="suit")


# come to expect = dần dần mong đợi, coi là điều hiển nhiên
@s("Part 7/2024/assets/vocabulary-become-to-expect.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((420, 60, .8),))
    c.rrect(-5, 60, 300, 560, "#fbe3bd", r=2, **F)
    door(c, 110, 560, 170, 370, TEAL, open_=True)
    f = who(c, "di", 230, 585, 400, "hip", (18, 2, "open", -20), "smile", look=.9)
    ride(c, "bo", 570, 565, 300, "scooter", GREEN, d=-1, top=ORANGE, box_col="#d9a566")
    clock_(c, 400, 210, 50, 12, 5)
    [(c.rrect(490 + i * 84, 60, 560 + i * 84, 140, WHITE, r=8, **F), box(c, 525 + i * 84, 112, 34, 26), tick(c, 546 + i * 84, 122, 24)) for i in range(3)]
    speed(c, 740, 420, 3, 50, 30)


# straightforward = đơn giản, dễ hiểu, rõ ràng
@s("Part 7/2024/assets/vocabulary-straightforward.webp")
def _(c):
    outdoor(c, 380, sun_=None, clouds=((110, 60, .8),))
    c.poly([(-5, 440), (805, 440), (805, 540), (-5, 540)], "#7d84a0", **F)
    [(c.oval(x, 490, 40, 40, WHITE, **F), c.oval(x, 490, 33, 33, GREEN, **F)) for x in (290, 450, 610)]
    [c.text((x, 491), t, 46, color=WHITE) for x, t in ((290, "1"), (450, "2"), (610, "3"))]
    [leader(c, [(x, 490), (x + 66, 490)], WHITE, w=9, head=26) for x in (336, 496)]
    leader(c, [(656, 490), (706, 490)], WHITE, w=9, head=26)
    flag(c, 750, 470, 200, RED, -1)
    f = who(c, "cy", 140, 575, 400, "hip", "thumb", "happy", look=.8, legs="walk")
    c.oval(480, 180, 100, 90, WHITE, **F)
    tangle(c, 480, 180, 60, "#9aa3b9", 6, 5)
    xmark(c, 548, 108, 40, RED)


# it seems that = có vẻ như
@s("Part 7/2024/assets/vocabulary-it-seems.webp")
def _(c):
    room(c, "#eef0fb")
    clock_(c, 640, 100, 52, 10, 20)
    c.shape(ellipse_pts(330, 120, 160, 96, 30), WHITE, **F)
    c.stroke(ellipse_pts(330, 120, 160, 96, 50), LINE, w=4, closed=True)
    [c.oval(x, y, r, r, "#dfe6f4", **F) for x, y, r in ((220, 214, 15), (190, 240, 9))]
    bust(c, "leo", 270, 120, 46, "sleep")
    zzz(c, 316, 80, 20)
    c.text((410, 130), "...?", 54, color=ORANGE)
    behind(c, "ivy", 170, 430, 360, "chin", "front", "think", look=.7, role="lady")
    behind(c, "gus", 650, 430, 370, "shrug", "front", "confused", look=-.7)
    c.rrect(360, 260, 480, 440, "#b9c6de", r=30, **F)
    c.stroke(rr(360, 260, 480, 440, 30), "#8fa3c9", w=5, closed=True)
    desk(c, 60, 430, 740, WOOD)
    c.rrect(376, 470, 464, 510, WHITE, r=5, **F)
    c.text((420, 491), "LEO", 28, color=NAVY)


# then = sau đó, rồi; lúc đó; vậy thì
@s("Part 7/2024/assets/vocabulary-then.webp")
def _(c):
    split(c, "#fff0dd", "#dfe5fb")
    c.text((60, 60), "1", 70, color=ORANGE)
    c.text((740, 60), "2", 70, color=BLUE)
    behind(c, "cy", 190, 430, 360, "cheek", "front", "tired", look=.4)
    desk(c, 40, 430, 350, WOOD, 570)
    laptop(c, 260, 430, 100, back=True)
    pile(c, 90, 430, 6, 70)
    clock_(c, 290, 110, 44, 10, 0)
    moon(c, 640, 110, 34)
    bed(c, 600, 560, 330, PURPLE)
    lying(c, "cy", 490, 460, 210, "sleep", PURPLE)
    zzz(c, 520, 380, 36)
    c.oval(400, 290, 56, 56, WHITE, **F)
    leader(c, [(366, 290), (438, 290)], RED, w=15, head=42)


# prefer that = thích/ưa rằng...
@s("Part 7/2024/assets/vocabulary-prefer-that.webp")
def _(c):
    split(c, "#e4f5ea", "#fdeae6")
    f = who(c, "eva", 130, 580, 400, "hip", (6, -8, "grip"), "happy", look=.6)
    x, y = f["hands"][1]
    phone(c, x + 4, y - 14, 70, 14)
    [c.stroke(ellipse_pts(x + 26, y - 40, q, q, 16, -60, 30), GREEN, w=6) for q in (30, 48)]
    okc(c, 320, 90, 52)
    heart(c, 270, 220, 26)
    door(c, 700, 580, 160, 390, BROWN)
    f = who(c, "max", 530, 580, 400, "hip", (15, 0, "fist"), "smile", look=.8)
    marks(c, 620, 366, 0, 14, 36, 3, 36, ORANGE, 6)
    noc(c, 480, 90, 52)


# specify = chỉ rõ, quy định cụ thể
@s("Part 7/2024/assets/vocabulary-specify.webp")
def _(c):
    blob(c)
    c.rrect(60, 40, 480, 560, WHITE, r=16, **F)
    c.stroke(rr(60, 40, 480, 560, 16), LINE, w=3, closed=True)
    c.text((90, 90), "ORDER", 40, color=NAVY, anchor="lm")
    shirt(c, 390, 130, 110, BLUE)
    c.text((90, 210), "Size", 32, color=STEEL, anchor="lm")
    [(c.rrect(200 + i * 86, 184, 270 + i * 86, 236, "#e9eef8", r=10, **F), c.text((235 + i * 86, 211), t, 36, color=NAVY)) for i, t in enumerate(("S", "M", "L"))]
    ring(c, 321, 210, 50, 38, RED, 6)
    c.text((90, 310), "Color", 32, color=STEEL, anchor="lm")
    [c.oval(236 + i * 86, 310, 27, 27, col, **F) for i, col in enumerate((RED, BLUE, GREEN))]
    ring(c, 322, 310, 40, 40, RED, 6)
    c.text((90, 410), "Date", 32, color=STEEL, anchor="lm")
    c.rrect(200, 384, 440, 436, "#e9eef8", r=10, **F)
    c.text((320, 411), "May 15, 2 PM", 32, color=NAVY)
    c.rrect(170, 480, 370, 530, GREEN, r=14, **F)
    tick(c, 270, 506, 36, WHITE)
    f = who(c, "di", 640, 580, 420, (18, 6, "grip"), "hip", "happy", look=-.8)
    x, y = f["hands"][0]
    pen(c, x - 84, y - 21, 90, 20, BLUE)


# sacrifice = sự hi sinh, sự đánh đổi
@s("Part 7/2024/assets/vocabulary-sacrifice.webp")
def _(c):
    full(c, "#c3d1e6", "#9fb0cb", 470)
    [cloud(c, x, y, k, "#7d8cab") for x, y, k in ((140, 70, 1.2), (400, 50, 1.3), (670, 80, 1.2))]
    rain(c, 20, 780, 120, 560, 54, "#6d9fd8")
    f = who(c, "max", 240, 580, 440, "hip", (28, -6, "grip"), "smile", look=.8, top="#5670a8")
    drops(c, f, -1)
    drops(c, f, 1)
    x, y = f["hands"][1]
    who(c, "girl", 540, 580, 270, "wave", "down", "laugh", look=-.6)
    [c.poly(ellipse_pts(540, y - 40, 170, 130, 30, 180, 360), RED, **F)]
    [c.poly([(540, y - 170), (540 + a * 170, y - 40), (540 + b * 170, y - 40)], tint(RED, .16), **F) for a, b in ((-.62, -.2), (.2, .62))]
    [c.oval(540 + (i - 2) * 68, y - 38, 34, 13, "#c3d1e6", **F) for i in range(5)]
    seg(c, 540, y - 60, x + 6, y + 6, BROWN, 9)
    c.oval(x, y, 15, 14, SKIN[0], **F)
    heart(c, 420, 400, 24)
    c.oval(240, 590, 110, 11, "#7fa6d6", **F)


# resign = từ chức; từ bỏ
@s("Part 7/2024/assets/vocabulary-resign.webp")
def _(c):
    room(c, "#eef0f8")
    behind(c, "gus", 620, 420, 420, "cheek", "front", "surprised", look=-.8, role="suit")
    desk(c, 450, 420, 780)
    f = who(c, "ivy", 230, 585, 420, "wave", (24, 4, "grip"), "smile", look=.8, role="lady", jacket=TEAL)
    x, y = f["hands"][1]
    env(c, x + 40, y - 8, 96, -6, WHITE, seal=RED)
    c.rrect(60, 500, 160, 584, "#d9a566", r=4, **F)
    c.rrect(54, 490, 166, 510, "#c98a4e", r=3, **F)
    plant(c, 110, 500, 90)
    c.text((x + 40, y - 80), "Bye!", 40, color=NAVY)


# in contrast to = trái ngược với
@s("Part 7/2024/assets/vocabulary-in-contrast-to.webp")
def _(c):
    split(c, "#fff0c9", "#dfe8f8")
    f = who(c, "bo", 190, 580, 430, "cheer", (12, -8, "grip"), "shout", look=.4, top=RED)
    x, y = f["hands"][1]
    horn(c, x + 6, y - 28, 60, 0)
    regrip(c, f, 1)
    [note(c, a, b, k, col) for a, b, k, col in ((70, 120, 40, PURPLE), (350, 116, 34, ORANGE), (310, 70, 28, RED))]
    [bolt(c, a, b, 40, ORANGE) for a, b in ((60, 320), (350, 330))]
    lampf(c, 744, 580, 330)
    c.rrect(488, 310, 688, 560, BLUE, r=36, **F)
    f = who(c, "bo", 588, 590, 420, (9, 12, "grip"), (9, 12, "grip"), "smile", look=0, legs="sit", top="#8fa3c9")
    openbook(c, 588, f["hands"][0][1] + 4, 140)
    regrip(c, f)


# elated = vô cùng vui mừng; hân hoan
@s("Part 7/2024/assets/vocabulary-elated.webp")
def _(c):
    full(c, "#fff3cf")
    [c.poly([(400, 330), (400 + 700 * math.cos(math.radians(a)), 330 + 700 * math.sin(math.radians(a))), (400 + 700 * math.cos(math.radians(a + 10)), 330 + 700 * math.sin(math.radians(a + 10)))], "#ffe39a", **F) for a in range(0, 360, 24)]
    confetti(c, 30, 770, 20, 560, 70)
    f = who(c, "eva", 400, 520, 430, "cheer", (13, -25, "grip"), "laugh", look=0, legs="run")
    x, y = f["hands"][1]
    env(c, x + 14, y - 14, 90, 10, WHITE, open_=True)
    heart(c, x + 14, y - 34, 18)
    c.oval(400, 566, 110, 14, "#ecc96a", **F)
    [heart(c, a, b, k) for a, b, k in ((180, 230, 28), (640, 260, 24), (150, 420, 18))]
    [star(c, a, b, 20) for a, b in ((240, 100), (680, 420))]


# take on = đảm nhận
@s("Part 7/2024/assets/vocabulary-take-on.webp")
def _(c):
    room(c, "#eef4ee")
    f = who(c, "jo", 240, 585, 420, (13, 15, "grip"), (13, 15, "grip"), "happy", look=.6)
    (a, b), (x, y) = f["hands"]
    for i, col in enumerate((BLUE, ORANGE, GREEN)):
        c.rrect(150, y - 18 - i * 46, 330, y + 26 - i * 46, WHITE, r=6, **F)
        c.rrect(150, y - 16 - i * 46, 330, y + 24 - i * 46, col, r=6, **F)
        c.text((240, y + 6 - i * 46), "TASK %d" % (i + 1), 28, color=WHITE)
    [hand(c, p, y + 8, 4.2, 0, "grip", SKIN[3], s_) for p, s_ in ((150, 1), (330, -1))]
    g = who(c, "gus", 640, 585, 430, (22, 5, "grip"), "hip", "happy", look=-.8, role="suit")
    p, q = g["hands"][0]
    c.rrect(p - 168, q - 22, p + 8, q + 20, RED, r=6, **F)
    c.text((p - 84, q + 1), "TASK 4", 28, color=WHITE)
    hand(c, p + 2, q + 4, 4.2, 180, "grip", SKIN[0])
    c.text((p - 84, q - 76), "+1", 76, color=RED)
    curve(c, (p - 150, q - 40), (350, 250), 30, ORANGE, 9, 28)


# acquired = đã có được; thu thập
@s("Part 7/2024/assets/vocabulary-acquired.webp")
def _(c):
    blob(c)
    f = who(c, "fay", 400, 580, 400, "upopen", "upopen", "happy", look=0)
    for i, (f_, a) in enumerate(((lambda x, y: laptop(c, x, y + 24, 70), 200), (lambda x, y: wrench(c, x, y, 70, -45), 240), (lambda x, y: say(c, x, y - 6, 74, 46, (x - 16, y + 34), "Hola", size=22), 300), (lambda x, y: palette(c, x, y, 70), 340))):
        x, y = 400 + 290 * math.cos(math.radians(a)), 330 + 235 * math.sin(math.radians(a))
        c.oval(x, y, 58, 58, WHITE, **F)
        c.stroke(ellipse_pts(x, y, 58, 58, 40), (BLUE, ORANGE, GREEN, PURPLE)[i], w=7, closed=True)
        f_(x, y)
        d = (400 - x, 330 - y)
        n = math.hypot(*d)
        leader(c, [(x + d[0] / n * 72, y + d[1] / n * 72), (x + d[0] / n * 120, y + d[1] / n * 120)], NAVY, w=9, head=26)
        c.text((x + (56 if i > 1 else -56), y + 56), "+1", 34, color=RED)


# motivation = động lực
@s("Part 7/2024/assets/vocabulary-motivation.webp")
def _(c):
    outdoor(c, 450, sun_=None, clouds=((110, 70, .8),))
    mountain(c, 620, 460, 420, 320, "#8fa3c9")
    flag(c, 620, 146, 90, RED)
    f = who(c, "gus", 130, 580, 420, "cheer", (11, -8, "grip"), "shout", look=.8, top=RED, hat_="cap")
    x, y = f["hands"][1]
    horn(c, x + 20, y - 6, 60, 0)
    say(c, 300, 110, 270, 96, (236, 226), "You can do it!", size=36, ink=RED)
    [c.stroke([(560 + i * 14, 420 - i * 44), (568 + i * 14, 396 - i * 44)], WHITE, w=8) for i in range(5)]
    who(c, "fay", 480, 540, 260, "cheer", (9, 6, "fist"), "happy", look=.8, legs="run", lean=8, top=ORANGE)
    speed(c, 350, 450, 3, 50, 26)


# possible = có thể; khả thi
@s("Part 7/2024/assets/vocabulary-possible.webp")
def _(c):
    full(c, SKY)
    cloud(c, 400, 90, 1.1)
    [c.poly(p, "#b9875a", **F) for p in ([(-5, 420), (270, 420), (250, 605), (-5, 605)], [(530, 420), (805, 420), (805, 605), (550, 605)])]
    [c.poly(rect_pts(a, 404, b, 430), GRASS, **F) for a, b in ((-5, 276), (524, 805))]
    c.rrect(250, 388, 552, 408, WOOD, r=4, **F)
    f = who(c, "cy", 330, 390, 270, "cheer", "wave", "happy", look=.8, legs="walk")
    flag(c, 690, 404, 190, RED)
    okc(c, 400, 510, 46)
    who(c, "leo", 100, 404, 250, "cheek", "point", "surprised", look=.8)


# adequate = đủ; phù hợp; tạm được
@s("Part 7/2024/assets/vocabulary-adequate.webp")
def _(c):
    blob(c)
    c.rrect(60, 470, 560, 500, WOOD, r=6, **F)
    for x, k, col, ok in ((170, .3, "#8fc4ea", 0), (430, .72, "#5aa9e6", 1)):
        c.rrect(x - 84, 170, x + 84, 470, "#eaf3fb", r=14, **F)
        c.poly(rect_pts(x - 76, 462 - 280 * k, x + 76, 462), col, **F)
        c.stroke(rr(x - 84, 170, x + 84, 470, 14), "#aab8d6", w=6, closed=True)
        (okc if ok else noc)(c, x, 110, 36)
    [seg(c, a, 270, a + 22, 270, RED, 6) for a in range(66, 560, 36)]
    c.text((300, 244), "MIN", 32, color=RED)
    who(c, "eva", 680, 580, 420, "point", "hip", "happy", look=-.8)


# stand out = nổi bật; nổi trội
@s("Part 7/2024/assets/vocabulary-stand-out.webp")
def _(c):
    full(c, "#eef0f5")
    r = random.Random(2)
    for j in range(3):
        for i in range(7):
            x = 60 + i * 116 + (j % 2) * 40
            y = 250 + j * 160
            if (i, j) != (3, 1):
                c.poly(ellipse_pts(x, y + 80, 56, 60, 20, 180, 360) + [(x + 56, y + 180), (x - 56, y + 180)], ("#c3c9d6", "#b5bccb", "#a7afc0")[j], **F)
                c.oval(x, y, 33, 36, ("#d3d8e2", "#c7cdda", "#bbc2d1")[j], **F)
            else:
                who(c, "eva", x, 700, 470, "cheer", "wave", "laugh", look=0, top=ORANGE)
                marks(c, x, 210, -90, 60, 96, 7, 24, YELLOW, 9)


# boost = tăng cường; thúc đẩy; cải thiện
@s("Part 7/2024/assets/vocabulary-boost.webp")
def _(c):
    outdoor(c, 440, sun_=(90, 80), clouds=((330, 60, .8),))
    f = who(c, "fay", 220, 580, 400, "cheer", (10, 6, "fist"), "happy", look=.8, legs="run", lean=6, top=RED)
    speed(c, 40, 380, 4, 70, 32)
    c.rrect(560, 90, 700, 480, WHITE, r=22, **F)
    c.rrect(600, 66, 660, 94, NAVY, r=8, **F)
    c.stroke(rr(560, 90, 700, 480, 22), NAVY, w=10, closed=True)
    [c.rrect(578, 420 - i * 74, 682, 420 - i * 74 + 60 - 14 + 8, col, r=8, **F) for i, col in enumerate((RED, ORANGE, YELLOW, GREEN, GREEN))]
    leader(c, [(500, 470), (500, 110)], GREEN, w=17, head=50)
    bolt(c, 630, 270, 110, WHITE)


# insight into = cái nhìn sâu sắc về; sự thấu hiểu về
@s("Part 7/2024/assets/vocabulary-insight.webp")
def _(c):
    blob(c)
    c.shape([(560, 560), (560, 470), (500, 440), (470, 350), (440, 330), (476, 270), (480, 170), (560, 80), (680, 80), (760, 170), (760, 290), (710, 380), (720, 560)], "#8fa3c9", **F)
    c.oval(620, 210, 104, 100, WHITE, **F)
    cart(c, 590, 240, 80)
    heart(c, 660, 160, 20)
    tag(c, 650, 250, "$", RED, 30)
    f = who(c, "hal", 180, 580, 430, "hip", (24, -6, "grip"), "happy", look=.9, role="suit")
    x, y = f["hands"][1]
    c.tube([(x, y), (x + 40, y - 30)], 12, 12, NAVY, **F)
    c.stroke(ellipse_pts(x + 96, y - 76, 66, 66, 40), NAVY, w=14, closed=True)
    c.shape(ellipse_pts(x + 96, y - 76, 60, 60, 40), "#dff0ff", **F)
    bulb(c, x + 96, y - 82, 28)


# webinar = hội thảo trực tuyến
@s("Part 7/2024/assets/vocabulary-webinar.webp")
def _(c):
    room(c, "#eef4f4")
    monitor(c, 480, 430, 460, scr="#eaf2fd")
    c.rrect(276, 150, 540, 330, "#3f6fb5", r=6, **F)
    behind(c, "ivy", 370, 300, 210, "front", "point", "happy", look=.6, role="lady")
    c.poly(rect_pts(274, 331, 542, 348), "#eaf2fd", **F)
    chart(c, 454, 176, 530, 250, (.2, .5, .9), YELLOW, w=5, axis=False)
    [c.rrect(556 + (i % 2) * 64, 150 + (i // 2) * 62, 614 + (i % 2) * 64, 206 + (i // 2) * 62, "#dcebfa", r=5, **F) or bust(c, n, 585 + (i % 2) * 64, 178 + (i // 2) * 62, 24, "smile", "#dcebfa") for i, n in enumerate(("jo", "di", "gus", "cy", "bo", "eva"))]
    [bust(c, n, 585 + (i % 2) * 64, 178 + (i // 2) * 62, 24, "smile", "#c9dcf5") for i, n in enumerate(("jo", "di", "gus", "cy", "bo", "eva"))]
    desk(c, 40, 430, 770, WOOD)
    f = behind(c, "leo", 130, 600, 440, (6, 6, "grip"), "wave", "happy", look=.9, hat_="headset")
    c.rrect(286, 160, 340, 184, RED, r=6, **F)
    c.text((313, 173), "LIVE", 18, color=WHITE)


# executive = giám đốc điều hành; lãnh đạo cấp cao
@s("Part 7/2024/assets/vocabulary-executive.webp")
def _(c):
    full(c, "#dfe8f8", "#b98a6a", 470)
    c.rrect(60, 40, 740, 340, SKY, r=4, **F)
    city(c, 340, "#aebfe0", 5, 64, 736, 60, 200)
    [seg(c, x, 40, x, 340, WHITE, 9) for x in (60, 230, 400, 570, 740)]
    seg(c, 60, 40, 740, 40, WHITE, 9)
    f = behind(c, "hal", 400, 420, 430, (11, 8, "open"), (11, 8, "open"), "smile", look=0, role="suit")
    [behind(c, n, x, 440, 330, "front", "chin" if i % 2 else "front", "smile", look=(400 - x) / 260, role=r) for i, (n, x, r) in enumerate((("ivy", 130, "lady"), ("gus", 670, "suit")))]
    c.poly([(120, 420), (680, 420), (800, 600), (0, 600)], "#7a4f36", **F)
    c.rrect(330, 470, 470, 520, GOLD, r=5, **F)
    c.text((400, 496), "CEO", 38, color=NAVY)
    laptop(c, 220, 480, 90, back=True)
    pile(c, 590, 480, 4, 90)


# can lead to = có thể dẫn đến
@s("Part 7/2024/assets/vocabulary-can-lead-to.webp")
def _(c):
    blob(c)
    f = [(130, 26), (300, 14), (470, 4)]
    for i, x in enumerate((130, 400, 670)):
        c.oval(x, 250, 112, 112, ("#3a4672", "#fff0dd", "#fdeae6")[i], **F)
        c.stroke(ellipse_pts(x, 250, 112, 112, 50), (NAVY, ORANGE, RED)[i], w=8, closed=True)
    [leader(c, [(x, 250), (x + 40, 250)], NAVY, w=13, head=34) for x in (246, 516)]
    moon(c, 90, 190, 22)
    bust(c, "leo", 140, 270, 62, "surprised", "#3a4672")
    phone(c, 188, 300, 60, 10)
    bust(c, "leo", 400, 256, 74, "tired", "#fff0dd")
    zzz(c, 446, 190, 26)
    bust(c, "leo", 670, 256, 74, "sad", "#fdeae6")
    c.stroke([(676, 282), (722, 306)], WHITE, w=9)
    c.oval(724, 307, 7, 7, RED, **F)
    c.rrect(630, 196, 706, 214, WHITE, r=6, **F)
    c.rrect(660, 194, 676, 216, "#e6ebf5", r=2, **F)
    clock_(c, 130, 440, 46, 2, 0)
    pillb(c, 640, 490, 80, ORANGE)
    heart(c, 710, 446, 30, "#c94a55")
    c.stroke([(710, 428), (700, 446), (718, 456), (708, 474)], WHITE, w=5, smooth=False)
    emoji(c, 400, 440, 40, "sad")


# facilitator = người điều phối; người hỗ trợ
@s("Part 7/2024/assets/vocabulary-facilitator.webp")
def _(c):
    room(c, "#fdf0dc")
    board(c, 250, 40, 550, 260)
    [c.rrect(280 + (i % 4) * 64, 64 + (i // 4) * 84, 330 + (i % 4) * 64, 114 + (i // 4) * 84, col, r=2, **F) for i, col in enumerate((YELLOW, PINK, GREEN, BLUE, ORANGE, YELLOW, PINK, GREEN))]
    f = who(c, "ivy", 400, 580, 400, (21, 2, "open"), (21, 2, "open"), "happy", look=0, role="lady", jacket=PURPLE)
    for n, x, y, h in (("jo", 90, 590, 300), ("di", 210, 596, 270), ("max", 600, 596, 270), ("cy", 720, 590, 300)):
        who(c, n, x, y, h, "chin" if n in ("jo",) else "down", "upopen" if n in ("di", "cy") else "down", "happy", look=(400 - x) / 300)
    [say(c, x, y, 84, 56, (x + d, y + 50), "...", size=36, ink=col) for x, y, d, col in ((110, 210, -6, GREEN), (700, 210, 6, BLUE))]


# publicize = quảng bá; công bố rộng rãi
@s("Part 7/2024/assets/vocabulary-publicize.webp")
def _(c):
    outdoor(c, 470, sun_=None, clouds=((90, 60, .8),))
    bricks(c, 380, 60, 780, 480, "#d98a74")
    [(c.rrect(x - 70, y - 90, x + 70, y + 90, col, r=4, angle=a, **F), c.text((x, y - 50), "MUSIC", 32, color=WHITE, angle=-a), guitar(c, x, y + 26, 100, color=YELLOW if col == ORANGE else ORANGE), ) for x, y, col, a in ((470, 190, PURPLE, -3), (640, 180, TEAL, 4), (560, 380, ORANGE, 0))]
    f = who(c, "eva", 180, 580, 420, "hip", (15, -3, "grip"), "laugh", look=.9)
    x, y = f["hands"][1]
    horn(c, x + 14, y - 34, 80, 0)
    regrip(c, f, 1)
    [heart(c, a, b, 18) for a, b in ((330, 120), (300, 70))]
    [sheet(c, a, b, 44, 56, d, 3) for a, b, d in ((340, 480, 20), (400, 540, -14), (300, 550, 8))]


# remarkable = đáng chú ý
@s("Part 7/2024/assets/vocabulary-remarkable.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 330, 605), "#aab0bf", **F)
    c.poly(rect_pts(-5, 500, 330, 605), "#8b91a3", **F)
    c.poly(rect_pts(330, -5, 805, 605), SKY, **F)
    c.poly(rect_pts(330, 500, 805, 605), GRASS, **F)
    tower(c, 160, 520, 180, 260, "#8f8578", 4, 4, win="#6d6a72")
    c.stroke([(110, 300), (140, 360), (120, 410), (150, 470)], "#5b5560", w=6, smooth=False)
    c.rrect(100, 270, 220, 300, "#6d6a72", r=3, angle=9, **F)
    cloud(c, 90, 90, 1, "#8b91a3")
    cloud(c, 250, 130, .8, "#8b91a3")
    tower(c, 550, 520, 240, 380, "#ffe0a8", 5, 6, roof=GOLD)
    c.rrect(480, 160, 620, 200, RED, r=5, **F)
    c.text((550, 181), "HOTEL", 32, color=WHITE)
    stars(c, 550, 100, 5, 20, 46)
    sparkles(c, [(400, 200), (710, 160), (690, 330), (420, 380)], YELLOW, 24)
    leader(c, [(270, 400), (400, 400)], ORANGE, w=17, head=46)
    [who(c, n, x, 590, 190, "cheek", "cheek", "surprised", look=-.6) for n, x in (("di", 730), )]
    who(c, "bo", 660, 592, 190, "upopen", "cheek", "surprised", look=-.6)
    fountain = [bush_tree(c, x, 530, 90) for x in (400,)]


# gladly = vui lòng; sẵn sàng
@s("Part 7/2024/assets/vocabulary-gladly.webp")
def _(c):
    outdoor(c, 460, sun_=(90, 80), clouds=((300, 60, .8),))
    van(c, 620, 560, 320, ORANGE)
    carry(c, "jo", 300, 585, 420, 136, lambda X, Y: box(c, X, Y + 46, 136, 92), "laugh", 27, look=-.6)
    who(c, "nan", 120, 585, 390, "clap", "clap", "happy", look=.8)
    say(c, 330, 80, 240, 90, (310, 160), "Of course!", size=38, ink=GREEN)
    heart(c, 210, 180, 22)
    [box(c, x, 585, 70, 56) for x in (450,)]


# I'm not sure what more we can do = Tôi không chắc chúng ta có thể làm gì thêm
@s("Part 7/2024/assets/vocabulary-not-sure-what-more.webp")
def _(c):
    room(c, "#eceff6", "#b9c1d2")
    c.rrect(300, 190, 520, 470, STEEL, r=16, **F)
    c.rrect(326, 216, 494, 330, "#3a4164", r=8, **F)
    emoji(c, 410, 272, 40, "cry", "#8fa3c9")
    [c.oval(350 + i * 40, 380, 13, 13, RED, **F) for i in range(4)]
    [c.stroke([(340 + i * 60, 180), (330 + i * 60, 150), (346 + i * 60, 120)], "#9aa3b9", w=8, smooth=True) for i in range(3)]
    who(c, "bo", 150, 585, 410, "head", "shrug", "sad", look=.8, role="mechanic")
    who(c, "eva", 660, 585, 400, "shrug", "shrug", "confused", look=-.8)
    wrench(c, 290, 560, 90, 20)
    hammer(c, 400, 560, 80, -20)
    toolbox(c, 500, 580, 100)
    [xmark(c, x, 520, 20, RED) for x in (290, 400, 500)]


# the drop in = sự sụt giảm trong; sự giảm của
@s("Part 7/2024/assets/vocabulary-drop-in.webp")
def _(c):
    blob(c, "#fdeae6")
    board(c, 60, 50, 590, 470)
    seg(c, 90, 430, 560, 430, NAVY, 7)
    seg(c, 90, 80, 90, 430, NAVY, 7)
    c.stroke([(100, 170), (180, 140), (260, 160), (330, 120)], GREEN, w=13)
    leader(c, [(330, 120), (380, 270), (490, 400)], RED, w=15, head=46)
    coin(c, 420, 200, 24)
    coin(c, 470, 260, 20)
    coin(c, 520, 330, 22)
    c.text((210, 340), "-40%", 76, color=RED)
    f = who(c, "hal", 690, 580, 430, "cheek", "cheek", "surprised", look=-.8, role="suit")
    drops(c, f, 1)


# away from = rời khỏi; thoát khỏi; không còn tập trung vào
@s("Part 7/2024/assets/vocabulary-away-from.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 300, 605), "#cdd2dd", **F)
    c.poly(rect_pts(-5, 480, 300, 605), "#b1b8c8", **F)
    c.poly(rect_pts(300, -5, 805, 605), "#e4f1fb", **F)
    c.poly(rect_pts(300, 480, 805, 605), "#b9d3ec", **F)
    c.rrect(30, 110, 250, 260, "#e9ebf1", r=5, **F)
    c.text((140, 150), "NEWS", 40, color="#8b91a3")
    [seg(c, 56, 186 + i * 22, 224, 186 + i * 22, "#c3c8d4", 8) for i in range(3)]
    [seg(c, x, 260, x, 480, "#a3a9b9", 11) for x in (70, 210)]
    pile(c, 140, 570, 8, 130, "#e3e6ec")
    f = who(c, "hal", 400, 585, 420, (14, 12, "open"), (10, 8, "open"), "happy", look=.9, legs="walk", role="suit")
    phone(c, 670, 330, 330, 4, "#dcebfa")
    play_ = c.poly([(646, 220), (646, 280), (700, 250)], RED, **F)
    heart(c, 640, 350, 22)
    [seg(c, 630, 400 + i * 24, 710, 400 + i * 24, "#a9c6f2", 9) for i in range(2)]
    leader(c, [(300, 60), (560, 60)], ORANGE, w=13, head=38)


# relaxation of government restrictions = nới lỏng các quy định của chính phủ
@s("Part 7/2024/assets/vocabulary-relaxation.webp")
def _(c):
    outdoor(c, 460, sun_=(700, 80), clouds=((440, 60, .8),))
    hall(c, 160, 430, 310)
    c.rrect(20, 262, 300, 306, NAVY, r=6, **F)
    c.text((160, 286), "CITY HALL", 36, color=WHITE)
    shop(c, 640, 550, 290, 320, "#fbe3bd", "OPEN", GREEN)
    f = who(c, "gus", 330, 592, 250 + 100, "hip", (19, 4, "grip"), "happy", look=.8, role="suit")
    x, y = f["hands"][1]
    lock(c, 510, y + 92, 72, GOLD, open_=True)
    key(c, x + 6, y + 2, 72, 0)
    hand(c, x - 14, y + 2, 3.8, 0, "grip", SKIN[0])
    chain(c, 420, 590, 540, 576)
    who(c, "eva", 700, 592, 270, "cheer", "cheer", "laugh", look=-.6)


# readily = dễ dàng; sẵn sàng
@s("Part 7/2024/assets/vocabulary-readily.webp")
def _(c):
    blob(c)
    f = behind(c, "cy", 200, 420, 420, "front", (20, 4, "point"), "happy", look=.8)
    desk(c, 40, 420, 760)
    laptop(c, 460, 420, 260)
    [(sheet(c, x, y, 66, 84, a, 4), okc(c, x + 34, y + 34, 16)) for x, y, a in ((380, 150, -14), (470, 110, 4), (560, 150, 16))]
    leader(c, [(470, 250), (470, 180)], GREEN, w=13, head=36)
    c.oval(690, 330, 46, 46, WHITE, **F)
    clock_(c, 690, 330, 44, 12, 0)
    c.text((690, 260), "1 sec", 36, color=GREEN)
    c.rrect(384, 300, 536, 340, WHITE, r=14, **F)
    mag(c, 404, 318, 11)
    seg(c, 430, 320, 510, 320, GREY, 8)


# on hold = tạm hoãn; đang chờ
@s("Part 7/2024/assets/vocabulary-on-hold.webp")
def _(c):
    outdoor(c, 450, sun_=None, clouds=((110, 70, .9), (690, 80, .8)), sky="#dfe6ee")
    [c.rrect(290 + i * 78, 460 - j * 70, 360 + i * 78, 522 - j * 70, "#c9a98a", r=3, **F) for i in range(4) for j in range(3) if not (j == 2 and i > 1)]
    crane(c, 700, 540, 460, 300, d=-1)
    c.oval(430, 230, 96, 96, WHITE, **F)
    c.oval(430, 230, 84, 84, ORANGE, **F)
    [c.rrect(430 + k * 30 - 13, 184, 430 + k * 30 + 13, 276, WHITE, r=5, **F) for k in (-1, 1)]
    c.rrect(56, 492, 164, 576, "#a98f6a", r=4, **F)
    c.rrect(176, 492, 288, 576, "#a98f6a", r=4, **F)
    f = who(c, "bo", 110, 590, 380, "chin", "down", "neutral", look=.6, legs="sit", role="worker")
    f = who(c, "max", 232, 590, 370, "down", (8, 6, "grip"), "tired", look=-.4, legs="sit", role="worker")
    x, y = f["hands"][1]
    mug(c, x, y + 16, 34, RED)
    [cone(c, x, 590, 60) for x in (380, 480, 580)]


# knowledgeable = am hiểu; có kiến thức rộng
@s("Part 7/2024/assets/vocabulary-knowledgeable.webp")
def _(c):
    blob(c)
    f = behind(c, "nan", 400, 440, 420, "upopen", (13, -2, "grip"), "happy", look=0, role="doctor")
    x, y = f["hands"][1]
    apple(c, x + 4, y - 24, 26)
    desk(c, 200, 440, 600)
    books(c, 270, 440, 5, 120)
    openbook(c, 480, 434, 110)
    its = [((120, 130), lambda x, y: heart(c, x, y, 34)), ((680, 130), lambda x, y: (leaf(c, x - 20, y + 26, 60, -60))), ((100, 330), lambda x, y: bread(c, x, y + 18, 70)), ((700, 330), lambda x, y: bottle(c, x, y + 36, 74, BLUE)), ((250, 70), lambda x, y: brain(c, x, y, 38)), ((550, 70), lambda x, y: fish(c, x, y, 64, ORANGE))]
    [(c.oval(x, y, 52, 52, WHITE, **F), c.stroke(ellipse_pts(x, y, 52, 52, 40), GREEN, w=5, closed=True), f_(x, y)) for (x, y), f_ in its]


# I did not care for them at all = tôi hoàn toàn không thích chúng
@s("Part 7/2024/assets/vocabulary-not-care-for.webp")
def _(c):
    full(c, "#fdeae6", "#dcb58a", 480)
    f = behind(c, "leo", 330, 410, 430, (12, -4, "open"), (24, 6, "open", 0), "pain", look=-.7)
    desk(c, 80, 410, 740, WHITE, 590, None)
    plate(c, 560, 406, 170)
    c.shape([(500, 396), (520, 360), (570, 350), (620, 366), (630, 398)], "#8fae6a", **F)
    [c.oval(x, y, 9, 8, "#6d8a4c", **F) for x, y in ((530, 384), (566, 370), (600, 384))]
    [c.stroke([(536 + i * 30, 340), (526 + i * 30, 316), (542 + i * 30, 296), (532 + i * 30, 270)], "#9fc06a", w=6, smooth=True) for i in range(3)]
    leader(c, [(660, 390), (740, 390)], RED, w=11, head=30)
    stars(c, 190, 90, 5, 20, 44, filled=1)
    noc(c, 660, 130, 50)
    glass(c, 180, 410, 90, .7, "#9fd0ee")


# agency = cơ quan; công ty; đại lý
@s("Part 7/2024/assets/vocabulary-agency.webp")
def _(c):
    room(c, "#e4f1fb", "#b9c6de")
    [(c.rrect(x - 76, 14, x + 76, 194, WHITE, r=4, **F), c.poly(rect_pts(x - 66, 24, x + 66, 144), sky, **F), f_(x), c.text((x, 171), t, 26, color=NAVY)) for x, sky, f_, t in ((130, "#ffd9a8", lambda x: palm(c, x, 144, 90), "BALI"), (310, SKY, lambda x: mountain(c, x, 144, 120, 84), "ALPS"), (490, "#cfeefb", lambda x: ship(c, x, 134, 100), "CRUISE"))]
    globe(c, 700, 130, 60)
    f = behind(c, "ivy", 560, 420, 340, (16, 4, "open"), "front", "happy", look=-.8, role="lady", jacket=TEAL)
    desk(c, 380, 420, 790, TEAL)
    plane(c, 590, 500, 160, -6)
    monitor(c, 690, 420, 110)
    who(c, "max", 110, 590, 365, "down", "chest", "happy", look=.8)
    who(c, "eva", 240, 590, 360, "chin", "point", "happy", look=.8)
    luggage(c, 330, 590, 100, ORANGE)


# on a scale of = trên thang điểm; theo mức độ từ... đến...
@s("Part 7/2024/assets/vocabulary-scale-of.webp")
def _(c):
    blob(c)
    xs = [70 + i * 73.3 for i in range(10)]
    cols = ["#e8574d", "#ea6a4c", "#ee804b", "#f2994a", "#f5b049", "#f7c948", "#c9c858", "#93c066", "#6dba70", "#4fb477"]
    c.rrect(40, 236, 760, 262, "#e3e8f3", r=13, **F)
    [c.oval(x, 249, 33, 33, col, **F) for x, col in zip(xs, cols)]
    [c.text((x, 251), str(i + 1), 36, color=WHITE) for i, x in enumerate(xs)]
    c.stroke(ellipse_pts(xs[7], 249, 45, 45, 40), NAVY, w=9, closed=True)
    emoji(c, 90, 130, 42, "sad", "#f29a92")
    emoji(c, 400, 130, 42, "neutral", YELLOW)
    emoji(c, 716, 130, 42, "happy", "#8fd0a4")
    f = who(c, "eva", xs[7] - 96, 590, 280, "hip", (13, -20, "point"), "happy", look=.5)
    clipb(c, 200, 450, 130, 170, -5, 4, "vvv")


# Closer Look = cái nhìn kỹ hơn, xem xét kỹ hơn
@s("Part 7/2024/assets/vocabulary-closer-look.webp")
def _(c):
    room(c, "#eef4fb", "#d9c3a5", 500)
    c.rrect(300, 40, 770, 440, WHITE, r=10, **F)
    c.stroke(rr(300, 40, 770, 440, 10), "#b9c3d8", w=5, closed=True)
    [c.rrect(340 + i * 70, 400 - h, 384 + i * 70, 400, col, r=4, **F) for i, (h, col) in enumerate(((120, BLUE), (180, BLUE), (150, BLUE), (230, BLUE), (200, BLUE), (280, BLUE)))]
    seg(c, 480, 382, 372, 470, NAVY, 30)
    c.oval(560, 250, 150, 150, NAVY, **F)
    c.oval(560, 250, 134, 134, "#eaf4fd", **F)
    m = c.mask(ellipse_pts(560, 250, 134, 134), False)
    for x, h, col in ((470, 60, BLUE), (566, 150, ORANGE), (662, 90, BLUE)):
        c.shape(None, col, m=ImageChops.multiply(m, c.mask(rect_pts(x - 38, 330 - h, x + 38, 400), False)), **F)
    c.text((566, 224), "+3%", 38, color=WHITE)
    [c.oval(566 + a, 262 + b, 6, 6, WHITE, **F) for a, b in ((-16, 0), (10, 20), (16, -4), (-6, 34))]
    f = who(c, "ivy", 170, 592, 440, "chin", (27, 11, "grip"), "think", look=.8, role="lady")


# Outreach = hoạt động tiếp cận cộng đồng
@s("Part 7/2024/assets/vocabulary-outreach.webp")
def _(c):
    outdoor(c, 420, sun_=None, clouds=((120, 60, .8),))
    city(c, 420, "#c9d6ea", 5, hmin=90, hmax=220)
    c.poly(rect_pts(-5, 420, 805, 605), "#d3d8e4", **F)
    van(c, 180, 500, 330, WHITE)
    heart(c, 120, 420, 42)
    f = who(c, "eva", 350, 592, 400, "down", "give", "happy", look=.8, top=RED)
    x, y = f["hands"][1]
    bowl(c, x + 24, y + 6, 76, BLUE, ORANGE)
    steam(c, x + 24, y - 40, 26, 2)
    g = who(c, "cy", 590, 592, 330, (17, 1, "open"), "down", "happy", look=-.8, top="#8a7f74", bottom="#5d534a")
    h_ = who(c, "girl", 720, 592, 290, "down", "down", "smile", look=-.8, top="#a39788")
    u = h_["u"]
    c.shape([(720 - 11 * u, h_["sy"] - 2 * u), (720 + 11 * u, h_["sy"] - 2 * u), (720 + 15 * u, h_["sy"] + 34 * u), (720 - 15 * u, h_["sy"] + 34 * u)], TEAL, **F)
    [seg(c, 720 - 13 * u, h_["sy"] + k * u, 720 + 13 * u, h_["sy"] + k * u, YELLOW, 6) for k in (9, 22)]
    heart(c, 480, 210, 26)
    heart(c, 660, 200, 18)


# Conductor = nhạc trưởng; người soát vé
@s("Part 7/2024/assets/vocabulary-conductor.webp")
def _(c):
    full(c, "#5a3b4f", "#b9774a", 470)
    [c.poly([(x, 0), (x + 60, 0), (x + 46, 300), (x + 14, 300)], "#6d4a60", **F) for x in range(0, 800, 100)]
    for i, (n, x, y) in enumerate((("di", 70, 440), ("bo", 190, 420), ("kim", 610, 420), ("max", 730, 440))):
        strum(c, n, x, y + 94, 270, "smile", "#a5532a", 1 if x < 400 else -1, look=.8 if x < 400 else -.8, role="suit", jacket=DARK, tie=DARK, legs="none")
    c.poly([(-5, 440), (260, 420), (260, 470), (-5, 500)], "#8d5a3c", **F)
    c.poly([(805, 440), (540, 420), (540, 470), (805, 500)], "#8d5a3c", **F)
    c.rrect(290, 560, 510, 605, "#6d4034", r=6, **F)
    f = who(c, "gus", 400, 566, 450, "up", (18, -8, "grip"), "happy", look=.2, role="suit", jacket=DARK, tie=WHITE)
    x, y = f["hands"][1]
    seg(c, x, y, x + 58, y - 70, WHITE, 6)
    c.oval(x, y, 9, 9, WOOD, **F)
    u = f["u"]
    c.poly([(400 - 7 * u, f["sy"] + 24 * u), (400 - 12 * u, f["sy"] + 50 * u), (400 - 5 * u, f["sy"] + 44 * u)], DARK, **F)
    c.poly([(400 + 7 * u, f["sy"] + 24 * u), (400 + 12 * u, f["sy"] + 50 * u), (400 + 5 * u, f["sy"] + 44 * u)], DARK, **F)
    [note(c, a, b, z, YELLOW) for a, b, z in ((160, 120, 36), (280, 70, 28), (600, 80, 34), (700, 150, 28))]


# Comedy = hài kịch, phim hài
@s("Part 7/2024/assets/vocabulary-comedy.webp")
def _(c):
    stage(c, floor=430, spot=400)
    f = who(c, "bo", 400, 440, 300, "cheer", "cheer", "surprised", look=.4, legs="run", top=YELLOW, bottom=RED)
    u = f["u"]
    hx, hy = f["head"]
    c.oval(hx + 1.6 * u, hy + 2.5 * u, 1.8 * u, 1.8 * u, RED, **F)
    banana(c, 330, 446, 80, 10)
    swoosh(c, 290, 380, 3, 46, 20, WHITE)
    [c.text((x, y), t, z, color=YELLOW, angle=a) for x, y, t, z, a in ((206, 200, "HA HA!", 44, 12), (602, 180, "HA HA!", 44, -10), (640, 330, "HA!", 40, 8), (160, 340, "HA!", 40, -8))]
    crowd(c, 600, 8, 130, 6, 40, 760, up=(1, 4, 6))


# Cupboard = tủ đựng đồ (thường trong bếp)
@s("Part 7/2024/assets/vocabulary-cupboard.webp")
def _(c):
    full(c, "#eef4f0", "#e3bd92", 545)
    [c.poly(rect_pts(x, 330, x + 48, 378), "#dcebe2" if (x // 50 + 0) % 2 else "#cfe3d8", **F) for x in range(0, 800, 50)]
    [c.poly(rect_pts(x, 380, x + 48, 428), "#cfe3d8" if (x // 50) % 2 else "#dcebe2", **F) for x in range(0, 800, 50)]
    c.rrect(200, 40, 600, 310, "#5b8fb0", r=6, **F)
    c.poly(rect_pts(214, 54, 586, 296), "#f6ead8", **F)
    [c.rrect(214, y, 586, y + 10, "#c9a06a", r=2, **F) for y in (128, 210, 288)]
    for d, x0, x1 in ((-1, 200, 60), (1, 600, 740)):
        c.poly([(x0, 40), (x1, 14), (x1, 336), (x0, 310)], "#7fb0cc", **F)
        c.stroke([(x0 + d * 22, 66), (x1 - d * 18, 46), (x1 - d * 18, 304), (x0 + d * 22, 284)], "#5b8fb0", w=5, closed=True)
        c.oval(x1 - d * 34, 180, 8, 8, GOLD, **F)
    [mug(c, 252 + i * 66, 128, 46, col, False) for i, col in enumerate((RED, BLUE, YELLOW, GREEN, PURPLE))]
    [plate(c, 280, 208 - i * 7, 110) for i in range(6)]
    [bowl(c, 450 + 0 * i, 210 - i * 18, 90, col) for i, col in enumerate((ORANGE, TEAL))]
    [glass(c, 540 + i * 30, 210, 50, 0, w=11) for i in range(2)]
    [bottle(c, 250 + i * 40, 288, 66, col, WHITE) for i, col in enumerate((GREEN, "#7a2f3a"))]
    [c.rrect(340 + i * 60, 236, 388 + i * 60, 288, col, r=5, **F) for i, col in enumerate((RED, YELLOW, BLUE, GREEN))]
    c.rrect(-10, 430, 810, 460, "#c98a4e", r=4, **F)
    c.poly(rect_pts(-5, 460, 805, 590), "#5b8fb0", **F)
    [c.stroke(rr(x, 474, x + 180, 578, 4), "#7fb0cc", w=5, closed=True) for x in (20, 214, 408, 602)]
    c.rrect(120, 392, 200, 430, STEEL, r=6, **F)
    steam(c, 160, 384, 34, 2)
    apple(c, 680, 412, 18)
    apple(c, 722, 412, 18, GREEN)


# Keep up with = theo kịp, bắt kịp
@s("Part 7/2024/assets/vocabulary-keep-up-with.webp")
def _(c):
    outdoor(c, 420, sun_=(90, 80), clouds=((300, 60, .8),))
    c.poly(rect_pts(-5, 470, 805, 605), "#d9705c", **F)
    [seg(c, -5, y, 805, y, WHITE, 5) for y in (500, 560)]
    f = who(c, "jo", 560, 556, 390, (11, -2, "fist"), (13, -4, "fist"), "happy", look=.8, legs="run", top=GREEN, bottom=DARK)
    g = who(c, "max", 380, 590, 390, (11, -2, "fist"), (13, -4, "fist"), "worried", look=.8, legs="run", top=ORANGE, bottom=NAVY)
    drops(c, g, -1)
    speed(c, 300, 330, 4, 90, 40, "#8fb8d8", 7)
    leader(c, [(420, 150), (640, 150)], GREEN, w=17, head=48)
    okc(c, 720, 150, 38)


# Distinctive = nổi bật, đặc trưng, dễ nhận ra
@s("Part 7/2024/assets/vocabulary-distinctive.webp")
def _(c):
    full(c, "#e4e7ee", "#cfd4df", 500)
    c.oval(420, 330, 190, 190, "#fff3b0", **F)
    for y, h, xs in ((500, 330, (70, 210, 350, 490, 630, 746)), (590, 390, (130, 280, 560, 690))):
        [who(c, n, x, y, h, "down", "down", "neutral", look=0, skin="#c3c8d3", top="#a9b0bf" if (i + int(y / 90)) % 2 else "#98a0b1", bottom="#7d8598", jacket=None, tie=None, hair="grey") for i, (x, n) in enumerate(zip(xs, ("hal", "gus", "cy", "gus", "hal", "gus")))]
    f = who(c, "di", 420, 594, 430, "hip", "wave", "laugh", look=.4, hair="red", jacket=PINK, top=YELLOW, bottom=TEAL)
    u = f["u"]
    hx, hy = f["head"]
    [star(c, hx + k * 4.2 * u + 1 * u, hy - .2 * u, 3.6 * u, PURPLE) for k in (-1, 1)]
    c.poly([(hx - 6 * u, hy - 8 * u), (hx + 7 * u, hy - 9 * u), (hx + 3 * u, hy - 24 * u)], TEAL, **F)
    c.oval(hx + 3 * u, hy - 24 * u, 2.4 * u, 2.4 * u, YELLOW, **F)
    sparkles(c, [(300, 110), (356, 60), (540, 66), (590, 120)], GOLD, 24)


# Up-and-coming = đầy triển vọng, đang nổi lên
@s("Part 7/2024/assets/vocabulary-up-and-coming.webp")
def _(c):
    full(c, "#efeafb")
    [c.rrect(50 + i * 190, 580 - h, 226 + i * 190, 590, col, r=6, **F) for i, (h, col) in enumerate(((60, "#d9cdf7"), (130, "#c3b0f0"), (220, "#a98ce8")))]
    for i, (x, y, h, t) in enumerate(((138, 520, 200, "50"), (328, 450, 230, "5K"), (518, 360, 280, "500K"))):
        strum(c, "cy", x, y, h, ("smile", "happy", "laugh")[i], look=.4, top=RED)
        c.rrect(x - 56, 530, x + 56, 572, WHITE, r=10, **F)
        c.text((x + 14, 552), t, 28, color=NAVY)
        heart(c, x - 38, 551, 9)
    star(c, 690, 150, 74, GOLD)
    curve(c, (600, 330), (680, 236), 30, ORANGE, 14, 40)
    sparkles(c, [(600, 90), (760, 260), (620, 200)], GOLD, 18)


# Columnist = nhà báo viết chuyên mục định kỳ
@s("Part 7/2024/assets/vocabulary-columnist.webp")
def _(c):
    full(c, "#eef4f0", "#d9a878", 520)
    c.poly([(60, 60), (430, 40), (450, 540), (80, 560)], "#fffdf5", **F)
    with turn(c, 255, 300, -3):
        c.text((255, 96), "DAILY NEWS", 52, color=NAVY)
        seg(c, 84, 130, 426, 130, NAVY, 5)
        [seg(c, 90, 160 + i * 24, 200, 160 + i * 24, "#c5cfe2", 7) for i in range(15)]
        c.rrect(214, 146, 426, 540, "#fff0b0", r=8, **F)
        c.stroke(rr(214, 146, 426, 540, 8), RED, w=6, closed=True)
        bust(c, "eva", 268, 204, 42, "happy", WHITE)
        c.text((362, 190), "Eva's", 28, color=RED)
        c.text((362, 222), "Corner", 28, color=RED)
        [seg(c, 232, 272 + i * 24, 408 - (i % 3) * 20, 272 + i * 24, GREY, 7) for i in range(11)]
    behind(c, "eva", 620, 460, 360, "type", "type", "happy", look=-.6)
    laptop(c, 600, 460, 190, back=True)
    desk(c, 470, 460, 790, WOOD, 598, None)
    mug(c, 740, 460, 46, RED)
    c.rrect(530, 60, 770, 160, WHITE, r=14, **F)
    [c.text((560 + i * 45, 92), t, 28, color=NAVY) for i, t in enumerate("MTWTF")]
    [okc(c, 560 + i * 45, 128, 14) for i in range(5)]


# Compelling = hấp dẫn, thuyết phục, cuốn hút
@s("Part 7/2024/assets/vocabulary-compelling.webp")
def _(c):
    room(c, "#f3e9dc", "#b98a5e", 470)
    board(c, 240, 50, 500, 300, WHITE, WOOD)
    mag(c, 300, 130, 34)
    footprint = [c.oval(x, y, 9, 16, "#59607e", **F) for x, y in ((390, 110), (414, 150), (440, 110), (464, 150))]
    chart(c, 270, 200, 470, 280, (.1, .3, .5, 1), RED, 6, True, True)
    okc(c, 480, 70, 28)
    f = who(c, "ivy", 140, 592, 440, "hip", (22, -10, "point"), "happy", look=.8, role="suit")
    [behind(c, n, x, 430, 300, "chin" if n != "jo" else "front", "front", "surprised" if n == "jo" else "happy", look=-.8) for n, x in (("gus", 560), ("jo", 660), ("di", 752))]
    c.poly(rect_pts(500, 430, 805, 590), "#8d5a3c", **F)
    c.rrect(490, 418, 810, 446, "#a86d48", r=5, **F)
    [okc(c, x, 100 + 0 * x, 24) for x in (560, 660, 752)]


# Next on the horizon = điều sắp xảy ra, điều tiếp theo đang đến gần
@s("Part 7/2024/assets/vocabulary-on-the-horizon.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 805, 300), "#ffd9a8", **F)
    c.oval(520, 300, 130, 130, "#ff9f5a", **F)
    c.oval(520, 300, 96, 96, "#ffc04d", **F)
    c.poly(rect_pts(-5, 300, 805, 605), "#4f8fc4", **F)
    [seg(c, 520 - w, 316 + i * 22, 520 + w, 316 + i * 22, "#ffc98a", 7) for i, w in enumerate((110, 80, 56, 30))]
    ship(c, 520, 306, 130, NAVY)
    c.rrect(470, 160, 570, 206, WHITE, r=8, **F)
    c.text((520, 184), "NEW!", 34, color=RED)
    seg(c, 520, 206, 520, 250, NAVY, 4)
    curve(c, (590, 330), (560, 470), 40, ORANGE, 13, 38)
    c.shape([(-20, 470), (180, 440), (330, 480), (420, 605), (-20, 605)], "#d9b27a", **F)
    f = who(c, "di", 190, 560, 400, "hip", (4, -13, "open"), "happy", look=.8)
    [c.stroke([(x, y), (x + 20, y - 8), (x + 40, y)], "#8fc1ea", w=5, smooth=True) for x, y in ((440, 420), (660, 400), (700, 500), (480, 540), (620, 560))]


# Come with = đi kèm với, bao gồm
@s("Part 7/2024/assets/vocabulary-come-with.webp")
def _(c):
    full(c, "#eaf6ee")
    c.rrect(60, 60, 330, 540, WHITE, r=16, **F)
    phone(c, 195, 300, 380, 0)
    [c.rrect(136 + (i % 3) * 42, 170 + (i // 3) * 46, 168 + (i % 3) * 42, 202 + (i // 3) * 46, col, r=7, **F) for i, col in enumerate((RED, BLUE, GREEN, ORANGE, PURPLE, TEAL, YELLOW, PINK, NAVY))]
    [c.text((388, 300), "+", 110, color=ORANGE)]
    c.rrect(450, 60, 740, 540, "#fff3cf", r=16, **F)
    c.rrect(500, 110, 580, 180, WHITE, r=12, **F)
    [seg(c, 522 + i * 34, 110, 522 + i * 34, 84, STEEL, 9) for i in range(2)]
    c.stroke([(580, 146), (640, 146), (660, 190), (610, 210), (690, 220)], WHITE, w=10, smooth=True)
    c.rrect(682, 208, 712, 232, STEEL, r=4, **F)
    c.stroke([(540, 300), (540, 340), (596, 370), (650, 340), (650, 300)], WHITE, w=7, smooth=True)
    [(c.oval(x, 290, 18, 22, WHITE, **F), c.oval(x, 290, 8, 11, STEEL, **F)) for x in (540, 650)]
    c.rrect(520, 420, 670, 500, NAVY, r=14, **F)
    c.stroke(rr(534, 434, 656, 486, 8), "#8b9cc4", w=4, closed=True)
    [okc(c, 734, y, 26) for y in (140, 320, 460)]


# Wall-mounted = gắn tường, lắp vào tường
@s("Part 7/2024/assets/vocabulary-wall-mounted.webp")
def _(c):
    room(c, "#eef0fb", "#d9b48a", 490)
    c.rrect(220, 80, 640, 320, DARK, r=10, **F)
    c.poly(rect_pts(236, 96, 624, 304), "#8fd0f5", **F)
    c.poly([(236, 304), (340, 190), (420, 260), (500, 170), (624, 304)], "#4fb37a", **F)
    c.oval(560, 140, 24, 24, YELLOW, **F)
    f = who(c, "max", 130, 592, 400, "hip", (13, -9, "grip"), "happy", look=.8, role="worker")
    x, y = f["hands"][1]
    c.rrect(x - 6, y - 26, x + 50, y + 4, ORANGE, r=6, **F)
    seg(c, x + 50, y - 12, x + 74, y - 12, STEEL, 6)
    c.rrect(x - 4, y, x + 16, y + 34, DARK, r=5, **F)
    c.oval(690, 430, 104, 104, WHITE, **F)
    c.stroke(ellipse_pts(690, 430, 104, 104, 60), NAVY, w=6, closed=True)
    c.poly(rect_pts(740, 352, 764, 508), "#c9b79c", **F)
    c.poly(rect_pts(700, 420, 742, 440), STEEL, **F)
    c.rrect(730, 392, 742, 468, STEEL, r=2, **F)
    c.rrect(676, 370, 702, 490, DARK, r=5, **F)
    [c.oval(736, y, 4, 4, DARK, **F) for y in (402, 458)]


# Is housed = được lưu giữ, được đặt tại
@s("Part 7/2024/assets/vocabulary-housed.webp")
def _(c):
    outdoor(c, 520, sun_=(90, 70), clouds=((680, 60, .8),))
    c.poly([(150, 170), (440, 40), (730, 170)], "#e3d3b6", **F)
    c.poly([(200, 158), (440, 62), (680, 158)], "#f1e6d2", **F)
    c.text((440, 132), "MUSEUM", 40, color=BROWN)
    c.rrect(170, 168, 710, 200, "#d3c1a0", r=4, **F)
    c.poly(rect_pts(190, 200, 690, 500), "#fffaf0", **F)
    [c.rrect(x, 200, x + 26, 500, "#e3d3b6", r=4, **F) for x in (190, 664)]
    c.rrect(150, 500, 730, 526, "#d3c1a0", r=4, **F)
    c.rrect(130, 526, 750, 556, "#c4b08c", r=4, **F)
    frame(c, 300, 270, 120, 90)
    frame(c, 450, 270, 100, 100)
    frame(c, 584, 270, 110, 90)
    [c.rrect(x - 34, 430, x + 34, 500, "#dfe6f2", r=4, **F) for x in (280, 440, 600)]
    c.shape([(262, 430), (252, 392), (270, 366), (268, 352), (292, 352), (290, 366), (308, 392), (298, 430)], "#c96a50", **F)
    [c.oval(280, y, 20, 3, "#8d3a2a", **F) for y in (386, 400)]
    crown(c, 440, 428, 56)
    c.poly([(600, 366), (626, 396), (600, 430), (574, 396)], "#7fd0f0", **F)
    curve(c, (40, 330), (178, 390), -40, ORANGE, 14, 40)
    c.shape([(28, 420), (18, 382), (36, 356), (34, 342), (58, 342), (56, 356), (74, 382), (64, 420)], TEAL, **F)


# Modest = khiêm tốn, vừa phải, không phô trương
@s("Part 7/2024/assets/vocabulary-modest.webp")
def _(c):
    outdoor(c, 450, sun_=None, clouds=((470, 50, .7),))
    house(c, 660, 500, 190, "#fbe3bd", RED)
    [flower(c, x, 520, 50, col) for x, col in ((560, RED), (770, YELLOW))]
    bike(c, 690, 588, 190, GREEN)
    who(c, "di", 88, 584, 350, "hip", "cheer", "laugh", look=.8)
    f = who(c, "bo", 208, 584, 360, "clap", "clap", "laugh", look=.8)
    burst(c, 172, 116, 104, "No. 1!", RED, 12, size=46)
    f = who(c, "gus", 440, 588, 450, (17, 7, "open", 200), (17, 7, "open", -20), "smile", look=-.5)
    u = f["u"]
    hx, hy = f["head"]
    [c.oval(hx - 1.2 * u + k * 4.6 * u, hy + 3.4 * u, 1.5 * u, 1 * u, "#f2a08f", **F) for k in (-1, 1)]
    c.stroke([(420, 254), (438, 330), (458, 254)], BLUE, w=10)
    c.oval(438, 346, 27, 27, tint(GOLD, .14), **F)
    c.oval(438, 346, 21, 21, "#f7d774", **F)
    c.text((438, 347), "1", 28, color="#8d6a1e")
    say(c, 640, 104, 260, 90, (500, 168), "Just lucky!", size=40)


# Will be on hand = sẽ có mặt, sẵn sàng hỗ trợ
@s("Part 7/2024/assets/vocabulary-on-hand.webp")
def _(c):
    outdoor(c, 400, sun_=(700, 70), clouds=((130, 60, .8),))
    c.poly(rect_pts(-5, 440, 805, 605), "#d9705c", **F)
    [seg(c, -5, y, 805, y, WHITE, 5) for y in (470, 520)]
    [who(c, n, x, 512, 250, (11, -2, "fist"), (13, -4, "fist"), "happy", look=.8, legs="run", top=t, bottom=DARK) for n, x, t in (("cy", 60, GREEN), ("di", 190, YELLOW))]
    c.rrect(350, 150, 780, 200, WHITE, r=6, **F)
    c.poly([(340, 150), (565, 70), (790, 150)], RED, **F)
    c.poly([(440, 150), (565, 70), (500, 150)], WHITE, **F)
    c.poly([(630, 150), (565, 70), (690, 150)], WHITE, **F)
    [seg(c, x, 200, x, 590, STEEL, 9) for x in (360, 770)]
    f = who(c, "fay", 480, 592, 390, "thumb", "down", "happy", look=-.4, role="doctor")
    g = who(c, "hal", 640, 592, 410, "wave", (9, 13, "grip"), "happy", look=-.4, role="doctor")
    x, y = g["hands"][1]
    c.rrect(x - 50, y + 6, x + 40, y + 74, RED, r=8, **F)
    c.poly(rect_pts(x - 13, y + 18, x + 3, y + 64), WHITE, **F)
    c.poly(rect_pts(x - 28, y + 33, x + 18, y + 49), WHITE, **F)
    c.stroke([(x - 24, y + 6), (x - 24, y - 6), (x + 14, y - 6), (x + 14, y + 6)], DARK, w=5)
    c.poly(rect_pts(556, 96, 574, 142), RED, **F)


# Wages = tiền lương (trả theo giờ hoặc ngày)
@s("Part 7/2024/assets/vocabulary-wages.webp")
def _(c):
    room(c, "#fdf3e4", "#cfd4df", 480)
    c.rrect(230, 40, 770, 190, WHITE, r=14, **F)
    clock_(c, 290, 114, 46, 5, 0)
    c.text((404, 90), "40 h", 40, color=NAVY)
    c.text((404, 142), "x $15", 38, color=NAVY)
    c.text((512, 116), "=", 66, color=ORANGE)
    c.text((652, 118), "$600", 78, color=GREEN)
    f = who(c, "ivy", 240, 592, 390, "down", "give", "happy", look=.8, role="lady")
    g = who(c, "bo", 540, 592, 400, (15, 2, "open"), "down", "laugh", look=-.8, role="worker")
    x, y = f["hands"][1]
    env(c, x + 26, y - 4, 96, -6, "#fbdc9c")
    [bill(c, x + 26 + i * 8, y - 44 - i * 6, 76, -14 + i * 12) for i in range(3)]
    toolbox(c, 690, 590, 130, RED)


# Superintendent = người giám sát, quản lý tòa nhà; hiệu trưởng khu học chính
@s("Part 7/2024/assets/vocabulary-superintendent.webp")
def _(c):
    room(c, "#eef0e6", "#cbb594", 480)
    [door(c, x, 480, 100, 260, "#7f9fbf", sign=None) for x in (400, 560, 720)]
    [(c.rrect(x - 26, 246, x + 26, 278, WHITE, r=4, **F), c.text((x, 263), t, 24, color=NAVY)) for x, t in ((400, "101"), (560, "102"), (720, "103"))]
    c.stroke([(-10, 70), (300, 70), (300, 130), (810, 130)], "#a9b4cc", w=22)
    c.oval(450, 130, 22, 22, RED, **F)
    [c.rrect(x - 40, 40, x + 40, 56, YELLOW, r=6, **F) for x in (520, 700)]
    f = who(c, "max", 220, 592, 440, (12, 6, "grip"), (18, -9, "point"), "think", look=.8, hat_="cap", top="#5b7fb0", bottom=NAVY)
    a, b = f["hands"][0]
    clipb(c, a, b, 76, 100, -6, 4, "vvx ")
    u = f["u"]
    ring(c, 220 + 8 * u, f["sy"] + 41 * u, 15, 15, STEEL, 5)
    [key(c, 220 + 8 * u + d, f["sy"] + 47 * u, 40, 80 + d) for d in (-6, 8)]


# Household items = đồ dùng gia đình
@s("Part 7/2024/assets/vocabulary-household-items.webp")
def _(c):
    full(c, "#eaf4fd")
    c.poly([(400, 14), (780, 170), (20, 170)], RED, **F)
    c.rrect(60, 160, 740, 590, "#fffaf0", r=6, **F)
    [c.rrect(60, y, 740, y + 14, "#c98a4e", r=2, **F) for y in (330, 480 + 90)]
    c.rrect(110, 270, 230, 328, STEEL, r=10, **F)
    c.rrect(100, 262, 240, 276, tint(STEEL, .2), r=5, **F)
    c.oval(170, 256, 10, 8, DARK, **F)
    iron(c, 330, 330, 120, BLUE)
    fan(c, 470, 330, 130, TEAL)
    lampf(c, 590, 330, 130, YELLOW)
    [plate(c, 680, 326 - i * 8, 90) for i in range(6)]
    bucket(c, 140, 570, 100, BLUE)
    broom(c, 240, 570, 190, 0, ORANGE)
    [c.rrect(300, 546 - i * 24, 420, 568 - i * 24, col, r=9, **F) for i, col in enumerate((PINK, GREEN, YELLOW))]
    mug(c, 480, 570, 66, RED, False)
    c.rrect(530, 490, 640, 568, "#dbe2f0", r=8, **F)
    [c.rrect(546 + i * 44, 480, 576 + i * 44, 496, DARK, r=3, **F) for i in range(2)]
    clock_(c, 694, 520, 34, 10, 10)


# Steadily = đều đặn, ổn định, liên tục
@s("Part 7/2024/assets/vocabulary-steadily.webp")
def _(c):
    full(c, "#fdf6ee")
    P = []
    for i, yr in enumerate(("2010", "2013", "2016", "2019", "2022", "2025")):
        x = 90 + i * 124
        v = .16 + i * .15
        thermo(c, x, 520, 330, v)
        c.text((x, 560), yr, 34, color=NAVY)
    leader(c, [(70, 330), (750, 62)], ORANGE, w=14, head=44)
    [c.oval(90 + i * 124, 330 - (20 + i * 124) * 268 / 680, 13, 13, RED, **F) for i in range(6)]


# Diminish = giảm bớt, thu nhỏ, suy yếu
@s("Part 7/2024/assets/vocabulary-diminish.webp")
def _(c):
    full(c, "#eaf4fd", "#c9dbec", 470)
    for i, (x, w, m) in enumerate(((130, 200, "happy"), (345, 140, "smile"), (520, 92, "sad"), (652, 54, "sad"))):
        c.oval(x, 486, w * .5 + 26 + i * 6, 16, "#9fd0f0", **F)
        c.rrect(x - w / 2, 486 - w, x + w / 2, 486, "#bfe3f7", r=w * .14, **F)
        c.poly([(x - w * .36, 486 - w * .86), (x - w * .1, 486 - w * .86), (x - w * .36, 486 - w * .5)], "#e4f5fd", **F)
        cute(c, x, 486 - w * .44, w * .24, "smile" if i < 2 else "sad")
    c.oval(752, 488, 36, 12, "#9fd0f0", **F)
    leader(c, [(90, 180), (730, 380)], ORANGE, w=17, head=50)
    sun(c, 700, 90, 44)


# Priming the filter = mồi bộ lọc, chuẩn bị lọc hoạt động
@s("Part 7/2024/assets/vocabulary-priming-filter.webp")
def _(c):
    full(c, "#e6f1f4", "#c9d8e0", 520)
    tap(c, 230, 170, 150, 330)
    [c.rrect(176, 250, 284, 420, WHITE, r=12, **F), c.rrect(170, 236, 290, 262, BLUE, r=8, **F), c.rrect(170, 408, 290, 432, BLUE, r=8, **F)]
    [c.rrect(190, 280 + i * 30, 270, 296 + i * 30, "#c5d5ea", r=4, **F) for i in range(4)]
    [seg(c, x, 432, x + d, 505, "#6db6ea", 9) for x, d in ((196, -8), (222, -2), (240, 2), (264, 8))]
    c.oval(230, 512, 130, 20, "#9fd0f0", **F)
    hand(c, 126, 340, 18, 0, "grip", SKIN[1], -1)
    c.tube([(-40, 420), (96, 350)], 70, 52, ORANGE, **F)
    [c.oval(x, y, 7, 7, "#6db6ea", **F) for x, y in ((310, 300), (322, 340), (306, 460))]
    c.oval(60, 70, 34, 34, GREEN, **F)
    c.text((60, 72), "1", 44, color=WHITE)
    c.oval(500, 70, 34, 34, STEEL, **F)
    c.text((500, 72), "2", 44, color=WHITE)
    leader(c, [(350, 330), (450, 330)], ORANGE, w=16, head=46)
    c.shape([(510, 170), (700, 170), (724, 210), (700, 230), (690, 520), (520, 520)], "#cfe6f5", smooth=False, **F)
    c.stroke([(700, 220), (766, 250), (766, 420), (694, 460)], "#a9c6dd", w=18, smooth=True)
    c.poly([(516, 360), (697, 360), (690, 520), (520, 520)], "#7fc4ee", **F)
    c.rrect(556, 180, 656, 340, WHITE, r=10, **F)
    c.rrect(550, 170, 662, 194, BLUE, r=6, **F)
    [c.rrect(570, 210 + i * 28, 642, 224 + i * 28, "#c5d5ea", r=4, **F) for i in range(4)]


# rainfall = lượng mưa
@s("Part 7/2024/assets/vocabulary-rainfall.webp")
def _(c):
    full(c, "#b9cbe0", "#8fb383", 480)
    cloud(c, 170, 70, 1.6, "#7f92b0")
    cloud(c, 330, 60, 1.2, "#93a5c1")
    rain(c, 30, 420, 130, 470, 44, "#4f86c9", 3, 24, 5)
    c.rrect(150, 210, 290, 540, "#eaf4fd", r=14, **F)
    c.poly(rect_pts(160, 360, 280, 532), "#5fb0ea", **F)
    c.poly([(130, 196), (310, 196), (286, 236), (154, 236)], "#cfe0f0", **F)
    [(seg(c, 250 - (i % 2) * 0, 516 - i * 34, 280, 516 - i * 34, NAVY, 5), c.text((228, 516 - i * 34), str(i * 10), 24, color=NAVY)) for i in range(9) if i]
    c.rrect(440, 60, 780, 450, WHITE, r=14, **F)
    [(c.rrect(470 + i * 50, 390 - h, 508 + i * 50, 390, "#5fa8e4", r=4, **F), c.text((489 + i * 50, 418), t, 28, color=NAVY)) for i, (h, t) in enumerate(((60, "J"), (90, "F"), (150, "M"), (210, "A"), (260, "M"), (180, "J")))]
    c.text((500, 100), "mm", 38, color=NAVY)
    f = who(c, "di", 370, 594, 230, "down", (-1, 4, "grip", -90), "smile", look=-.6)
    x, y = f["hands"][1]
    umbrella(c, x, 372, 78, RED, y - 372 + 30)
    hand(c, x, y + 7.8, 2.3, -90, "grip", SKIN[0])


# supplemental = bổ sung
@s("Part 7/2024/assets/vocabulary-supplemental.webp")
def _(c):
    full(c, "#eef4fb", "#d9b48a", 480)
    book(c, 200, 310, 250, 340, BLUE, 0, False)
    c.text((212, 240), "MATH", 64, color=WHITE)
    c.rrect(130, 320, 292, 336, WHITE, r=4, **F)
    c.text((390, 310), "+", 140, color=ORANGE)
    for x, y, a, col, bg in ((520, 190, -8, GREEN, WHITE), (670, 180, 6, ORANGE, "#fff3cf")):
        with turn(c, x, y, a):
            c.rrect(x - 64, y - 90, x + 64, y + 90, bg, r=5, **F)
            c.stroke(rr(x - 64, y - 90, x + 64, y + 90, 5), col, w=5, closed=True)
            c.text((x, y - 62), "EXTRA", 25, color=col)
            ([seg(c, x - 44, y - 26 + i * 24, x + 44 - (i % 2) * 20, y - 26 + i * 24, GREY, 6) for i in range(5)] if col == GREEN else c.poly([(x - 40, y + 60), (x - 40, y - 30), (x + 42, y + 60)], ORANGE, **F))
    book(c, 520, 400, 110, 140, GREEN, 0, False)
    c.text((526, 384), "EXTRA", 22, color=WHITE)
    f = who(c, "boy", 680, 592, 270, "point", "hip", "laugh", look=-.6)


# site coordinate = tọa độ địa điểm
@s("Part 7/2024/assets/vocabulary-site-coordinate.webp")
def _(c):
    room(c, "#eef0fb", "#d9c3a5", 520)
    mapp(c, 300, 250, 520, 380, 0, False, (), (0, 0))
    [seg(c, 60 + i * 80, 64, 60 + i * 80, 436, "#a9bfa0", 2) for i in range(1, 6)]
    [seg(c, 44, 64 + i * 74, 556, 64 + i * 74, "#a9bfa0", 2) for i in range(1, 5)]
    [(seg(c, a, 64, a, 436, RED, 4), seg(c, 44, b, 556, b, RED, 4)) for a, b in ((330, 250),)]
    pin(c, 330, 250, 90, RED)
    c.rrect(110, 456, 510, 520, NAVY, r=10, **F)
    c.text((310, 489), "10.77 N, 106.70 E", 38, color=YELLOW)
    f = who(c, "eva", 680, 592, 430, (22, -6, "point"), (4, 6, "grip"), "happy", look=-.8, role="worker")
    x, y = f["hands"][1]
    phone(c, x + 6, y - 20, 84, 8)


# Skyler employees enjoy many perks = nhân viên Skyler được hưởng nhiều phúc lợi
@s("Part 7/2024/assets/vocabulary-perks.webp")
def _(c):
    full(c, "#fdf6e4", "#d9d3e6", 480)
    c.rrect(250, 30, 550, 100, NAVY, r=10, **F)
    c.text((400, 67), "OUR TEAM", 46, color=WHITE)
    [who(c, n, x, 592, 330, l, r, "laugh", look=(400 - x) / 400, role=ro) for n, x, l, r, ro in (("fay", 290, "cheer", "down", "lady"), ("cy", 400, "cheer", "cheer", None), ("hal", 510, "down", "cheer", "suit"))]
    for i, (x, y) in enumerate(((100, 180), (100, 330), (100, 480), (700, 180), (700, 330), (700, 480))):
        c.oval(x, y, 66, 66, (YELLOW, "#cdeed5", "#cfe3fb", "#fbd3df", "#e3d8fa", "#ffd9b8")[i], **F)
        [lambda: (burger(c, x, y + 30, 80)), lambda: dumbbell(c, x, y, 96), lambda: bus(c, x, y + 32, 96, ORANGE), lambda: (heart(c, x, y, 38), c.poly(rect_pts(x - 5, y - 18, x + 5, y + 14), WHITE, **F), c.poly(rect_pts(x - 16, y - 7, x + 16, y + 3), WHITE, **F)), lambda: (palm(c, x - 8, y + 44, 84), sun(c, x + 34, y - 30, 10, YELLOW, False)), lambda: gift(c, x, y + 36, 60, RED)][i]()
        okc(c, x + 50, y - 50, 18)


# Date of Issuance = ngày cấp
@s("Part 7/2024/assets/vocabulary-date-of-issuance.webp")
def _(c):
    full(c, "#eef0fb", "#d9b48a", 500)
    c.rrect(90, 60, 710, 540, "#7a2f3a", r=18, **F)
    c.rrect(110, 80, 690, 520, "#fffaf0", r=10, **F)
    seg(c, 110, 300, 690, 300, "#e3d9c6", 4)
    c.text((400, 116), "PASSPORT", 40, color="#7a2f3a")
    c.rrect(150, 330, 290, 490, "#dff0fb", r=6, **F)
    bust(c, "ivy", 220, 410, 62, "smile", "#dff0fb")
    [seg(c, 330, 340 + i * 26, 480 - i * 30, 340 + i * 26, GREY, 7) for i in range(2)]
    c.text((376, 412), "From", 30, color="#59607e")
    c.text((568, 412), "12 MAR 2024", 29, color=NAVY)
    c.text((382, 480), "Until", 28, color="#a9a9b4")
    c.text((568, 480), "11 MAR 2034", 30, color="#a9a9b4")
    ring(c, 568, 410, 112, 32, RED, 8)
    stampmark(c, 260, 210, "APPROVED", GREEN, -10, 40)
    cal(c, 560, 212, 120, 110, {}, title="MAR", cols=5, rows=4)
    leader(c, [(740, 300), (690, 380)], RED, w=13, head=38)


# superior = vượt trội, thượng đẳng
@s("Part 7/2024/assets/vocabulary-superior.webp")
def _(c):
    full(c, "#eef4fb", "#c9d3ec", 470)
    c.rrect(110, 440, 390, 600, GOLD, r=8, **F)
    c.rrect(450, 520, 700, 600, STEEL, r=8, **F)
    c.text((250, 520), "1", 90, color=WHITE)
    c.text((575, 562), "2", 60, color=WHITE)
    phone(c, 250, 280, 320, 0, scr="#e4f5ea")
    phone(c, 575, 370, 300, 0, scr="#fdeae6")
    battery(c, 250, 250, 104, 54, 1.0, GREEN)
    c.text((250, 330), "30 h", 52, color=GREEN)
    battery(c, 575, 340, 96, 50, .3, RED)
    c.text((575, 416), "9 h", 48, color=RED)
    crown(c, 250, 112, 96)
    sparkles(c, [(120, 170), (380, 160), (130, 380), (384, 370)], GOLD, 22)


# interoffice meeting = cuộc họp liên văn phòng
@s("Part 7/2024/assets/vocabulary-interoffice-meeting.webp")
def _(c):
    room(c, "#eef4fb", "#d9c3a5", 480)
    c.rrect(120, 30, 680, 300, DARK, r=10, **F)
    for i, (t, ns) in enumerate((("HANOI", ("kim", "cy", "bo")), ("TOKYO", ("hal", "di", "an")))):
        x0 = 134 + i * 270
        c.poly(rect_pts(x0, 44, x0 + 262, 286), ("#e4f5ea", "#fdf0dc")[i], **F)
        [behind(c, n, x0 + 50 + j * 82, 250, 170, "front", "front", "happy", look=(1 - j) * .5) for j, n in enumerate(ns)]
        c.rrect(x0 + 6, 236, x0 + 256, 270, WOOD, r=4, **F)
        c.rrect(x0 + 8, 50, x0 + 116, 84, NAVY, r=6, **F)
        c.text((x0 + 62, 68), t, 26, color=WHITE)
    c.poly(rect_pts(394, 44, 406, 286), DARK, **F)
    c.rrect(376, 300, 424, 330, DARK, r=3, **F)
    [behind(c, n, x, 500, 300, l, r, "happy", look=k) for n, x, l, r, k in (("ivy", 140, "front", "wave", .8), ("gus", 300, "front", "front", .3), ("jo", 500, "front", "front", -.3), ("eva", 660, "wave", "front", -.8))]
    desk(c, 40, 500, 760, WOOD, 600, None)
    [mug(c, x, 500, 32, col, False) for x, col in ((220, RED), (580, BLUE))]
    laptop(c, 400, 502, 110, back=True)


# innovative = đổi mới
@s("Part 7/2024/assets/vocabulary-innovative.webp")
def _(c):
    full(c, "#c9d8ea", "#a9b7cb", 480)
    cloud(c, 130, 60, 1.1, "#8fa3c4")
    cloud(c, 640, 50, 1.2, "#8fa3c4")
    city(c, 480, "#b6c6de", 4, hmin=80, hmax=190)
    rain(c, 20, 780, 100, 560, 60, "#6f9ad0", 4, 22, 4)
    f = who(c, "cy", 290, 592, 330, (8, 4, "grip"), (10, 2, "grip"), "happy", look=.5, top=YELLOW)
    (a, b), (x, y) = f["hands"]
    cup(c, a, b + 14, 46, RED)
    phone(c, x, y - 14, 64, 8)
    c.shape([(150, 200), (180, 130), (290, 96), (400, 130), (430, 200), (376, 184), (333, 200), (290, 184), (247, 200), (204, 184)], TEAL, **F)
    drone(c, 290, 78, 150)
    [seg(c, 290, 100, 290, 130, DARK, 5)]
    [(who(c, n, x, 592, h, l, r, m, look=-.8)) for n, x, h, l, r, m in (("max", 560, 320, "point", "down", "surprised"), ("di", 700, 300, "cheek", "down", "surprised"))]
    bulb(c, 470, 130, 44)
    marks(c, 470, 130, -90, 66, 90, 5, 32, YELLOW, 7)


# videoconference = hội nghị truyền hình, cuộc họp video
@s("Part 7/2024/assets/vocabulary-videoconference.webp")
def _(c):
    full(c, "#eaf0fb", "#d9b48a", 500)
    x0, y0, x1, y1 = laptop(c, 400, 560, 760, "#26305c")
    w, h = (x1 - x0 - 40) / 3, (y1 - y0 - 80) / 2
    for i, (n, bg) in enumerate((("ivy", "#ffe08a"), ("jo", "#cdeed5"), ("gus", "#cfe3fb"), ("kim", "#fbd3df"), ("max", "#e3d8fa"), ("fay", "#ffd9b8"))):
        x, y = x0 + 10 + (i % 3) * (w + 10), y0 + 10 + (i // 3) * (h + 10)
        c.rrect(x, y, x + w, y + h, bg, r=10, **F)
        bust(c, n, x + w / 2, y + h / 2 + 4, h * .46, ("happy", "laugh", "smile")[i % 3], bg)
    [c.oval(400 + d, y1 - 28, 20, 20, col, **F) for d, col in ((-60, "#59607e"), (0, "#59607e"), (60, RED))]
    mic(c, 340, y1 - 28, 24, 0, WHITE)
    c.rrect(388, y1 - 36, 406, y1 - 20, WHITE, r=3, **F)
    c.poly([(408, y1 - 28), (416, y1 - 35), (416, y1 - 21)], WHITE, **F)
    c.rrect(448, y1 - 32, 472, y1 - 24, WHITE, r=4, **F)


# follow-up class = lớp học tiếp theo
@s("Part 7/2024/assets/vocabulary-follow-up-class.webp")
def _(c):
    split(c, "#eef0f6", "#fdf3e4")
    c.poly(rect_pts(-5, 450, 396, 605), "#ccd2e2", **F)
    c.poly(rect_pts(404, 450, 805, 605), "#efd3a8", **F)
    for X, t, col, ok in ((0, "1", STEEL, 1), (404, "2", ORANGE, 0)):
        c.rrect(X + 130, 60, X + 370, 250, "#3f5f55", r=6, **F)
        c.stroke(rr(X + 130, 60, X + 370, 250, 6), WOOD, w=8, closed=True)
        c.text((X + 250, 130), "PART " + t, 52, color=WHITE)
        [seg(c, X + 170, 184 + k * 26, X + 330 - k * 50, 184 + k * 26, "#a9c3b8", 6) for k in range(2)]
        who(c, "nan", X + 80, 470, 330, "hip", "point", "happy", look=.8)
        [behind(c, n, X + x, 560, 200, "up" if (n == "girl") else "front", "front", "happy", look=-.5) for n, x in (("girl", 180), ("boy", 270), ("kid", 356))]
        c.rrect(X + 130, 540, X + 396, 566, WOOD, r=5, **F)
        c.poly(rect_pts(X + 140, 566, X + 386, 605), tint(WOOD, .1), **F)
    okc(c, 366, 66, 30)
    leader(c, [(300, 30), (500, 30)], ORANGE, w=14, head=40)
    c.rrect(20, 520, 116, 590, WHITE, r=8, **F)
    c.text((68, 556), "MON", 34, color=NAVY)
    c.rrect(424, 520, 520, 590, WHITE, r=8, **F)
    c.text((472, 556), "FRI", 34, color=RED)


# amid = giữa (bối cảnh)
@s("Part 7/2024/assets/vocabulary-amid.webp")
def _(c):
    full(c, "#5f7396", "#3f6a9c", 380)
    [cloud(c, x, y, k, "#46587a") for x, y, k in ((120, 60, 1.7), (400, 40, 1.8), (680, 70, 1.7))]
    bolt(c, 130, 190, 150)
    bolt(c, 690, 180, 130)
    rain(c, 20, 780, 120, 560, 70, "#a9c6e6", 4, 26, 4)
    c.oval(400, 330, 190, 176, "#ffe9a8", **F)
    boat(c, 400, 440, 250)
    c.shape([(-20, 440), (70, 400), (160, 450), (250, 410), (330, 456), (420, 420), (510, 456), (600, 410), (690, 450), (770, 404), (830, 440), (830, 610), (-20, 610)], "#3f7fba", **F)
    c.shape([(-20, 520), (90, 480), (200, 530), (310, 484), (420, 530), (540, 486), (660, 530), (760, 484), (830, 510), (830, 610), (-20, 610)], "#2f6aa3", **F)
    ring(c, 400, 330, 196, 182, ORANGE, 10)


# Bustling = nhộn nhịp, tấp nập
@s("Part 7/2024/assets/vocabulary-bustling.webp")
def _(c):
    full(c, "#ffe3c0", "#aab4c8", 420)
    [tower(c, x, 420, w, h, col, 3, None, "#fff3c0") for x, w, h, col in ((60, 130, 330, "#8fa3cf"), (200, 120, 260, "#c99a86"), (350, 130, 360, "#a48fc9"), (500, 120, 280, "#7fb3a8"), (640, 130, 350, "#8fa3cf"), (770, 100, 250, "#c99a86"))]
    [(c.rrect(x - 44, y, x + 44, y + 40, col, r=6, **F), c.text((x, y + 21), t, 26, color=WHITE)) for x, y, t, col in ((130, 210, "CAFE", RED), (276, 270, "SALE", TEAL), (430, 190, "FOOD", ORANGE), (570, 240, "SHOP", PURPLE), (712, 200, "HOTEL", BLUE))]
    awning(c, 0, 300, 380, 34, RED)
    awning(c, 480, 800, 380, 34, GREEN)
    crowd(c, 460, 15, 86, 3, 10, 790)
    bus(c, 180, 520, 260, YELLOW)
    taxi(c, 470, 520, 190)
    ride(c, "di", 690, 526, 130, "scooter", RED)
    crowd(c, 566, 12, 96, 9, 10, 790)
    crowd(c, 612, 10, 112, 5, 0, 800)


# charitable = từ thiện
@s("Part 7/2024/assets/vocabulary-charitable.webp")
def _(c):
    full(c, "#fdf0f3", "#e3bd92", 490)
    f = who(c, "max", 210, 592, 420, (10, 4, "grip"), (16, 4, "grip"), "happy", look=.8, top=RED)
    u = f["u"]
    heart(c, 204, f["sy"] + 13 * u, 24, WHITE)
    g = who(c, "nan", 470, 592, 370, (15, 4, "open"), "down", "happy", look=-.8)
    who(c, "kid", 590, 592, 250, "cheer", "down", "laugh", look=-.8)
    x, y = f["hands"][1]
    box(c, x + 24, y + 34, 130, 74, open_=False)
    [c.rrect(x - 26 + i * 30, y - 48, x - 2 + i * 30, y, col, r=5, **F) for i, col in enumerate((GREEN, YELLOW, ORANGE))]
    apple(c, x + 74, y - 14, 13)
    c.rrect(650, 420, 780, 590, "#cfe6f5", r=16, **F)
    c.rrect(660, 400, 770, 424, BLUE, r=6, **F)
    c.poly(rect_pts(660, 500, 770, 580), GOLD, **F)
    [c.oval(676 + (i % 5) * 20, 506 + (i // 5) * 20, 11, 11, tint(GOLD, .1 * (i % 3)), **F) for i in range(15)]
    heart(c, 715, 462, 24)
    coin(c, 715, 350, 24)
    leader(c, [(752, 330), (752, 390)], ORANGE, w=8, head=22)
    heart(c, 340, 150, 30)
    heart(c, 420, 110, 20)
    heart(c, 530, 170, 22)


# remedy = biện pháp khắc phục, phương thuốc
@s("Part 7/2024/assets/vocabulary-remedy.webp")
def _(c):
    c.poly(rect_pts(0, 0, 262, 600), "#dfe6f2", **F)
    c.poly(rect_pts(262, 0, 542, 600), "#fff3cf", **F)
    c.poly(rect_pts(542, 0, 800, 600), "#dff3e4", **F)
    [seg(c, x, 0, x, 600, WHITE, 8) for x in (262, 542)]
    f = who(c, "gus", 130, 594, 400, "head", "cheek", "sad", look=.5, top="#8fa3c4")
    u = f["u"]
    hx, hy = f["head"]
    c.shape([(130 - 9 * u, f["sy"] - 4 * u), (130 + 9 * u, f["sy"] - 4 * u), (130 + 9 * u, f["sy"] + 3 * u), (130 - 9 * u, f["sy"] + 3 * u)], RED, **F)
    c.poly(rect_pts(130 - 7 * u, f["sy"] + 2 * u, 130 - 2 * u, f["sy"] + 17 * u), RED, **F)
    c.oval(hx + 2 * u, hy + 1.6 * u, 1.6 * u, 1.3 * u, "#e8604f", **F)
    bolt(c, 220, 150, 60, "#e8604f")
    bolt(c, 50, 150, 60, "#e8604f")
    mug(c, 392, 290, 150, RED)
    lemon(c, 330, 380, 40)
    c.shape([(420, 360), (450, 346), (480, 360), (496, 396), (482, 424), (452, 422), (438, 404), (418, 408), (410, 384)], "#d9a566", **F)
    c.rrect(350, 460, 450, 580, GOLD, r=14, **F)
    c.rrect(342, 446, 458, 472, "#c98a4e", r=6, **F)
    c.rrect(364, 494, 436, 550, WHITE, r=5, **F)
    bee(c, 400, 520, 22)
    who(c, "gus", 662, 594, 400, "cheer", "thumb", "laugh", look=-.4, top="#8fa3c4")
    okc(c, 760, 70, 30)
    [leader(c, [(a, 90), (a + 70, 90)], ORANGE, w=14, head=40) for a in (228, 508)]


# constantly = liên tục; không ngừng
@s("Part 7/2024/assets/vocabulary-constantly.webp")
def _(c):
    full(c, "#eef0fb")
    P = ((8, 0, "#fff3cf"), (12, 0, "#dff0fb"), (6, 0, "#ffd9b8"), (11, 0, "#2b3263"))
    for i, (h, m, bg) in enumerate(P):
        X, Y = 20 + (i % 2) * 390, 20 + (i // 2) * 288
        c.rrect(X, Y, X + 370, Y + 272, bg, r=16, **F)
        clock_(c, X + 76, Y + 84, 48, h, m)
        f = behind(c, "di", X + 230, Y + 272, 300, (6, 5, "grip"), (6, 5, "grip"), "smile", look=-.2, top=(TEAL, RED, PURPLE, ORANGE)[i])
        (a, b), (x, y) = f["hands"]
        phone(c, (a + x) / 2, (b + y) / 2 - 10, 78, 0, color="#15152a")
        [c.rrect(X + 300, Y + 40 + j * 44, X + 352, Y + 72 + j * 44, (GREEN, BLUE, ORANGE)[j], r=10, **F) for j in range(3)]
        [[c.oval(X + 314 + k * 12, Y + 56 + j * 44, 3.4, 3.4, WHITE, **F) for k in range(3)] for j in range(3)]
        c.poly(rect_pts(X, Y + 273, X + 370, Y + 290), "#eef0fb", **F)
    c.oval(400, 300, 62, 62, WHITE, **F)
    c.stroke([(400 + 38 * math.sin(t / 20 * 6.283), 300 + 19 * math.sin(2 * t / 20 * 6.283)) for t in range(20)], RED, w=11, smooth=True, closed=True)


# rescue = giải cứu, cứu thoát
@s("Part 7/2024/assets/vocabulary-rescue.webp")
def _(c):
    full(c, "#cfe6f5", "#4f9ad0", 250)
    cloud(c, 640, 60, .9)
    c.shape([(-20, 260), (120, 244), (260, 262), (420, 244), (600, 264), (820, 246), (820, 340), (-20, 340)], "#5fa8dc", **F)
    f = behind(c, "max", 250, 420, 330, "point", (22, 6, "grip"), "surprised", look=.8, role="worker")
    x, y = f["hands"][1]
    c.shape([(40, 384), (240, 384), (440, 384), (446, 420), (432, 470), (380, 510), (100, 510), (50, 470)], ORANGE, **F)
    c.rrect(36, 372, 452, 398, "#f7b47a", r=10, **F)
    c.rrect(20, 400, 50, 470, DARK, r=5, **F)
    band = lambda a0, a1, col: c.shape([(630 + 112 * math.cos(math.radians(a)), 470 + 50 * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 6)] + [(630 + 68 * math.cos(math.radians(a)), 470 + 22 * math.sin(math.radians(a))) for a in range(a1, a0 - 1, -6)], col, smooth=False, **F)
    band(180, 360, WHITE)
    [band(a, a + 30, RED) for a in (198, 312)]
    g = behind(c, "boy", 630, 496, 300, "cheer", "cheer", "surprised", look=-.6, top=YELLOW)
    band(0, 180, WHITE)
    [band(a, a + 36, RED) for a in (18, 72, 126)]
    c.stroke([(x, y), (430, 340), (480, 430), (524, 462)], "#fff6e0", w=7, smooth=True)
    c.shape([(-20, 500), (120, 484), (280, 506), (440, 486), (600, 516), (820, 490), (820, 610), (-20, 610)], "#3f8ac4", **F)
    [c.stroke([(x_, y_), (x_ + 24, y_ - 8), (x_ + 48, y_)], "#8fc4ea", w=5, smooth=True) for x_, y_ in ((500, 560), (700, 550), (120, 560), (320, 570))]


# quest = cuộc tìm kiếm; hành trình; mục tiêu
@s("Part 7/2024/assets/vocabulary-quest.webp")
def _(c):
    full(c, "#2f3b6e", "#4a5a94", 420)
    r = random.Random(4)
    [c.oval(r.uniform(0, 800), r.uniform(0, 250), 2.4, 2.4, WHITE, **F) for _ in range(40)]
    c.poly([(420, 520), (620, 130), (820, 520)], "#6d7db8", **F)
    c.poly([(620, 130), (566, 236), (600, 226), (626, 250), (650, 224), (674, 236)], WHITE, **F)
    c.poly([(230, 520), (380, 300), (540, 520)], "#5b6aa6", **F)
    c.shape([(-20, 470), (300, 440), (820, 490), (820, 610), (-20, 610)], "#3f7f5f", **F)
    c.glow(620, 90, 90, "#ffe9a8", 1)
    star(c, 620, 88, 44, GOLD)
    marks(c, 620, 88, -90, 56, 78, 7, 40, YELLOW, 6)
    P = catmull([(250, 560), (370, 540), (470, 500), (430, 440), (540, 390), (590, 330), (570, 270), (616, 200), (618, 150)], closed=False, n=10)
    [c.oval(x, y, 6, 6, YELLOW, **F) for i, (x, y) in enumerate(P) if i % 3 == 0]
    c.glow(320, 356, 60, "#ffe9a8", .8)
    f = who(c, "cy", 190, 588, 370, (17, -1, "grip", 180), (23, -2, "grip", 0), "happy", look=.8, top=ORANGE, bottom=BROWN, legs="walk")
    hat(c, f, "straw")
    a, b = f["hands"][0]
    mapp(c, a - 22, b - 8, 96, 74, -8)
    regrip(c, f, 0)
    x, y = f["hands"][1]
    c.rrect(x - 17, y + 16, x + 17, y + 62, YELLOW, r=6, **F)
    c.rrect(x - 21, y + 8, x + 21, y + 20, DARK, r=4, **F)
    c.rrect(x - 21, y + 58, x + 21, y + 68, DARK, r=4, **F)
    c.stroke([(x - 12, y + 10), (x, y - 7), (x + 12, y + 10)], DARK, w=4, smooth=True)
    regrip(c, f, 1)


# island = đảo
@s("Part 7/2024/assets/vocabulary-island.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 805, 605), "#4fa8dc", **F)
    r = random.Random(4)
    [c.stroke([(x, y), (x + 20, y - 8), (x + 40, y)], "#8fcdf0", w=5, smooth=True) for x, y in ((60, 80), (180, 40), (640, 60), (720, 160), (50, 260), (90, 480), (200, 560), (420, 570), (620, 540), (700, 430), (730, 300), (380, 40), (520, 30), (40, 380))]
    c.shape(ellipse_pts(400, 320, 290, 180, 40), "#8fd4f0", **F)
    c.shape([(150, 330), (190, 230), (300, 190), (430, 180), (570, 210), (650, 300), (620, 400), (500, 450), (350, 456), (210, 420)], "#f6e3a8", **F)
    c.shape([(210, 320), (250, 240), (350, 220), (470, 216), (570, 270), (580, 350), (470, 396), (330, 400), (240, 376)], "#7cc576", **F)
    mountain(c, 400, 330, 190, 150, "#8d9f7a", False)
    [palm(c, x, y, h) for x, y, h in ((270, 360, 130), (540, 350, 140), (330, 390, 110), (490, 396, 110))]
    house(c, 420, 390, 70, "#fbe3bd", RED)
    boat(c, 690, 520, 90)
    boat(c, 110, 190, 70, RED)


# installment = kỳ trả góp; phần (của loạt bài/sách)
@s("Part 7/2024/assets/vocabulary-installment.webp")
def _(c):
    full(c, "#eef4fb", "#d9d3e6", 480)
    scooter(c, 190, 540, 300, RED, None)
    c.text((190, 120), "$600", 72, color=NAVY)
    c.text((190, 206), "= 12 x $50", 48, color=RED)
    c.rrect(380, 50, 770, 480, WHITE, r=16, **F)
    c.rrect(380, 50, 770, 100, ORANGE, r=14, **F)
    c.text((575, 77), "$50 / month", 36, color=WHITE)
    for i in range(12):
        x, y = 430 + (i % 4) * 96, 154 + (i // 4) * 110
        done = i < 5
        c.oval(x, y, 38, 38, GOLD if done else "#e6ebf5", **F)
        c.text((x, y + 1), str(i + 1), 34, color=WHITE if done else "#a9b4cc")
        (okc(c, x + 28, y + 26, 15) if done else None)
    f = None
    progress(c, 470, 545, 764, 5 / 12, 26, GREEN)
    bill(c, 416, 545, 80, -8)


# area chambers of commerce = phòng thương mại khu vực
@s("Part 7/2024/assets/vocabulary-chamber-of-commerce.webp")
def _(c):
    outdoor(c, 430, sun_=None, clouds=((90, 50, .7), (720, 60, .7)))
    [shop(c, x, 430, 156, 306, "#fbe3bd", t, col) for x, t, col in ((90, "CAFE", RED), (260, "TOYS", BLUE), (540, "ART", GREEN), (710, "BIKES", PURPLE))]
    c.poly(rect_pts(-5, 430, 805, 605), "#d3d8e4", **F)
    c.rrect(150, 30, 650, 110, NAVY, r=10, **F)
    c.text((400, 72), "CITY BUSINESS CLUB", 44, color=WHITE)
    [who(c, n, x, 592, h, l, r, "happy", look=k, role=ro) for n, x, h, l, r, k, ro in (("an", 66, 330, "down", "down", .8, "chef"), ("eva", 172, 330, "down", "down", .8, "clerk"), ("bo", 634, 340, "down", "hip", -.8, "mechanic"), ("kim", 742, 330, "down", "down", -.8, "artist"))]
    g = who(c, "hal", 533, 594, 390, (21.4, 11, "grip", 170), "down", "happy", look=-.8, role="suit")
    f = who(c, "ivy", 275, 594, 380, "down", (21.6, 11, "grip", 10), "happy", look=.8, role="lady")
    heart(c, 404, 200, 28)


# lodging = chỗ ở; nơi lưu trú
@s("Part 7/2024/assets/vocabulary-lodging.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e", 480)
    c.rrect(24, 60, 300, 320, "#2f3b6e", r=8, **F)
    c.stroke(rr(24, 60, 300, 320, 8), WOOD, w=9, closed=True)
    bed(c, 162, 306, 230, BLUE)
    moon(c, 256, 106, 22)
    [star(c, x, y, 7, YELLOW) for x, y in ((70, 110), (120, 90), (196, 120))]
    zzz(c, 100, 214, 26, WHITE)
    c.rrect(500, 40, 730, 116, GREEN, r=10, **F)
    c.text((615, 80), "ROOMS", 52, color=WHITE)
    f = behind(c, "nan", 620, 420, 320, (18, 4, "grip"), "front", "happy", look=-.8)
    desk(c, 490, 420, 790, WOOD, 595, None)
    x, y = f["hands"][0]
    key(c, x - 4, y + 6, 70, 110)
    who(c, "cy", 380, 594, 420, "down", (15, -1, "open"), "happy", look=.8)
    luggage(c, 262, 592, 160, RED)
    [key(c, 706 + i * 30, 182, 50, 90) for i in range(3)]
    c.rrect(690, 154, 784, 168, BROWN, r=4, **F)


# cultivate = vun đắp, trau dồi
@s("Part 7/2024/assets/vocabulary-cultivate.webp")
def _(c):
    full(c, "#fdf6e4", "#b98a5e", 500)
    f = who(c, "ivy", 150, 592, 420, "down", (15, 1, "open"), "happy", look=.8, role="lady")
    g = who(c, "hal", 690, 592, 430, (18, 0, "grip"), "down", "happy", look=-.8, role="suit")
    x, y = g["hands"][0]
    wcan(c, x - 72, y + 15, 74, GREEN, -1, 3.2)
    regrip(c, g, 0)
    c.shape([(300, 520), (500, 520), (484, 596), (316, 596)], "#d9775f", smooth=False, **F)
    c.rrect(290, 500, 510, 526, "#c9654e", r=6, **F)
    c.tube([(400, 502), (400, 330)], 9, 7, "#4f9e4f", **F)
    [c.shape([(400, y0), (400 + k * 40, y0 - 34), (400 + k * 84, y0 - 24), (400 + k * 50, y0 + 6)], GREEN, **F) for y0, k in ((460, 1), (430, -1), (390, 1), (370, -1))]
    [heart(c, x, y, r) for x, y, r in ((400, 290, 40), (340, 330, 22), (464, 326, 22))]
    bust(c, "ivy", 340, 120, 56, "happy", "#ffe08a")
    bust(c, "hal", 470, 120, 56, "happy", "#cfe3fb")
    heart(c, 405, 120, 20)


# enrollment = việc đăng ký; số lượng học sinh đăng ký
@s("Part 7/2024/assets/vocabulary-enrollment.webp")
def _(c):
    room(c, "#eaf4fb", "#d9c3a5", 480)
    c.rrect(180, 36, 620, 110, BLUE, r=10, **F)
    c.text((400, 75), "NEW STUDENTS", 50, color=WHITE)
    behind(c, "eva", 200, 420, 320, "front", "give", "happy", look=.8, role="clerk")
    desk(c, 40, 420, 430, WOOD, 590, None)
    f = who(c, "cy", 510, 592, 390, (13, 9, "grip"), "down", "happy", look=-.8)
    u = f["u"]
    x, y = f["hands"][0]
    c.poly([(270, 416), (290, 392), (420, 392), (412, 416)], WHITE, **F)
    [seg(c, 304, 398 + i * 6, 396 - i * 20, 398 + i * 6, GREY, 3) for i in range(3)]
    pen(c, x - 26, y + 62, 60, 290, RED)
    [who(c, n, x, 592, h, "down", "down", "happy", look=-.8) for n, x, h in (("bo", 620, 380), ("di", 725, 360))]
    [c.stroke([(x + k * 20, 592 - h * .8), (x + k * 24, 592 - h * .56)], RED, w=9) for x, h in ((510, 390), (620, 380), (725, 360)) for k in (-1, 1)]
    pile(c, 90, 420, 6, 70)
    c.oval(690, 150, 46, 46, GREEN, **F)
    c.text((690, 153), "+1", 44, color=WHITE)


# admission = sự nhận vào (trường, nơi chốn); phí vào cửa
@s("Part 7/2024/assets/vocabulary-admission.webp")
def _(c):
    outdoor(c, 460, sun_=(80, 70), clouds=((230, 60, .7),))
    hall(c, 580, 480, 380, "#f1e6d2", RED, 5)
    c.poly([(500, 480), (660, 480), (720, 605), (440, 605)], "#e3d3b6", **F)
    f = who(c, "di", 210, 592, 400, "cheer", (14, -8, "grip"), "laugh", look=.6)
    x, y = f["hands"][1]
    with turn(c, x + 60, y - 30, 6):
        c.rrect(x - 40, y - 110, x + 170, y + 60, WHITE, r=6, **F)
        c.stroke(rr(x - 40, y - 110, x + 170, y + 60, 6), GOLD, w=6, closed=True)
        c.text((x + 65, y - 64), "WELCOME!", 34, color=RED)
        c.text((x + 65, y - 20), "You are in", 30, color=NAVY)
        okc(c, x + 65, y + 26, 20)
    confetti(c, 500, 780, 20, 180, 24)
    confetti(c, 130, 240, 90, 200, 8)


# satellite campus = cơ sở vệ tinh; campus phụ
@s("Part 7/2024/assets/vocabulary-campus.webp")
def _(c):
    full(c, "#dff0d8")
    [c.poly(rect_pts(x, 0, x + 26, 600), WHITE, **F) for x in (90, 420, 700)]
    [c.poly(rect_pts(0, y, 800, y + 26), WHITE, **F) for y in (150, 420)]
    c.shape([(-20, 330), (200, 300), (420, 360), (620, 300), (820, 330), (820, 380), (620, 350), (420, 410), (200, 350), (-20, 380)], "#8fcdf0", **F)
    hall(c, 210, 300, 300, "#f1e6d2", RED, 5)
    flag(c, 210, 160, 60, RED)
    c.rrect(110, 306, 310, 350, NAVY, r=8, **F)
    c.text((210, 329), "MAIN", 34, color=WHITE)
    hall(c, 640, 520, 150, "#f1e6d2", RED, 3)
    flag(c, 640, 456, 34, RED)
    c.rrect(570, 526, 710, 562, ORANGE, r=8, **F)
    c.text((640, 545), "CITY", 28, color=WHITE)
    [c.oval(330 + (560 - 330) * t, 270 + (440 - 270) * t - 60 * math.sin(math.pi * t), 7, 7, RED, **F) for t in [i / 12 for i in range(13)]]
    c.rrect(440, 200, 570, 256, WHITE, r=10, **F)
    c.text((505, 229), "8 km", 40, color=RED)
    [bush_tree(c, x, y, 60) for x, y in ((40, 560), (300, 540), (760, 120), (560, 110), (170, 560))]


# prestigious = uy tín; danh giá; có tiếng tăm
@s("Part 7/2024/assets/vocabulary-prestigious.webp")
def _(c):
    full(c, "#26305c", "#3c4a86", 480)
    [c.poly([(400, 250), (400 + 700 * math.cos(math.radians(a)), 250 + 700 * math.sin(math.radians(a))), (400 + 700 * math.cos(math.radians(a + 9)), 250 + 700 * math.sin(math.radians(a + 9)))], "#2f3b6e", **F) for a in range(0, 360, 20)]
    hall(c, 400, 490, 420, "#fff3da", GOLD, 6)
    laurel(c, 400, 160, 112)
    c.shape([(340, 90), (400, 74), (460, 90), (456, 170), (400, 214), (344, 170)], RED, **F)
    c.text((400, 144), "No.1", 48, color=WHITE)
    [star(c, 400 + k * 170, 80 + abs(k) * 20, 22) for k in (-1, 1)]
    [star(c, 400 + k * 230, 160, 18) for k in (-1, 1)]
    for n, x in (("ivy", 110), ("jo", 690)):
        f = who(c, n, x, 592, 380, "cheer", "down", "laugh", look=(400 - x) / 400, jacket="#4a5aa8", top="#4a5aa8")
        u = f["u"]
        hx, hy = f["head"]
        c.poly([(hx - 12 * u, hy - 9 * u), (hx, hy - 14 * u), (hx + 12 * u, hy - 9 * u), (hx, hy - 4 * u)], DARK, **F)
        seg(c, hx + 10 * u, hy - 9 * u, hx + 10 * u, hy - 1 * u, GOLD, 4)


# state = tiểu bang
@s("Part 7/2024/assets/vocabulary-state.webp")
def _(c):
    full(c, "#dff0fb")
    g = lambda p: (60 + (p[0] + 125) * 11.8, 90 + (49.4 - p[1]) * 17.4)
    c.poly([g((a, b - .5)) for a, b in US], "#b7c9e6", **F)
    c.poly([g(p) for p in US], "#8fb0e0", **F)
    for ln in ([(-124, 46), (-117, 46)], [(-117, 49), (-117, 42)], [(-124.2, 42), (-111, 42)], [(-120, 42), (-120, 39), (-114.6, 35)], [(-114, 42), (-114, 34.5)], [(-111, 49), (-111, 41)], [(-111, 45), (-104, 45)], [(-104, 49), (-104, 41)], [(-111, 41), (-102, 41)], [(-109, 41), (-109, 31.4)], [(-114, 37), (-94.6, 37)], [(-102, 41), (-102, 37)], [(-104, 43), (-96.5, 43)], [(-104, 46), (-96.5, 46)], [(-96.8, 49), (-96.4, 43)], [(-102, 40), (-95.3, 40)], [(-95.3, 43.5), (-94.6, 37), (-94.4, 33.5)], [(-96.4, 43.5), (-91.2, 43.5)], [(-91.5, 40.5), (-95.8, 40.5)], [(-92, 46.7), (-91.2, 43.5), (-90.6, 41.8), (-91.4, 40.2), (-89.2, 37), (-90, 35), (-91.1, 33), (-91.5, 31)], [(-90.6, 42.5), (-87.8, 42.5)], [(-87.5, 41.7), (-87.6, 38)], [(-84.8, 41.7), (-84.8, 39.1)], [(-87, 41.7), (-80.5, 42)], [(-89.4, 36.5), (-75.9, 36.5)], [(-90.2, 35), (-81.5, 35)], [(-88.2, 35), (-88.4, 30.3)], [(-85.6, 35), (-85, 31)], [(-87.6, 31), (-82, 30.6)], [(-83, 35), (-81, 32)], [(-80.5, 42.2), (-80.5, 39.7), (-75.8, 39.7)], [(-79.8, 42), (-75, 42), (-74.7, 41)], [(-73.4, 45), (-73.4, 41.2)], [(-94.5, 33), (-91.2, 33)], [(-71.5, 45), (-71, 43)], [(-89.4, 38), (-82, 38.6)]):
        c.stroke([g(p) for p in ln], WHITE, w=3.4)
    T = [g(p) for p in TX]
    c.poly([(x, y - 10) for x, y in T], tint(RED, .2), **F)
    c.poly([(x, y - 18) for x, y in T], RED, **F)
    X, Y = g((-99.4, 31.8))
    c.text((X, Y - 14), "TEXAS", 28, color=WHITE)
    leader(c, [(150, 540), (X - 92, Y + 34)], ORANGE, w=14, head=40)
    c.text((110, 566), "1 / 50", 44, color=NAVY)


# dozens of = hàng chục (+ danh từ số nhiều)
@s("Part 7/2024/assets/vocabulary-dozens-of.webp")
def _(c):
    full(c, "#fdf3e4", "#d9d3e6", 330)
    c.rrect(130, 24, 670, 100, WHITE, r=14, **F)
    c.text((400, 64), "12 + 12 + 12 + 12 ...", 54, color=RED)
    names = ("ivy", "jo", "di", "hal", "kim", "bo", "eva", "gus", "cy", "max", "fay", "nan")
    [who(c, names[(i * 5 + j * 3) % 12], 44 + i * 65 + (j % 2) * 30, 330 + j * 86, 190, "cheer" if (i + j) % 4 == 0 else "down", "wave" if (i * j) % 5 == 1 else "down", "happy", look=(5.5 - i) / 8) for j in range(4) for i in range(12)]


# gently = nhẹ nhàng
@s("Part 7/2024/assets/vocabulary-gently.webp")
def _(c):
    full(c, "#fdeef0", "#e3bd92", 460)
    c.oval(330, 500, 270, 70, "#b98a5e", **F)
    c.oval(330, 486, 240, 54, "#f7c9d4", **F)
    c.shape([(150, 480), (170, 380), (260, 340), (380, 340), (480, 390), (500, 470), (430, 510), (230, 512)], "#e9a45c", **F)
    c.shape([(170, 470), (150, 400), (176, 350), (196, 372), (250, 372), (274, 350), (292, 400), (270, 470), (220, 490)], "#f0b472", **F)
    [c.stroke([(x - 14, 420), (x, 430), (x + 14, 420)], DARK, w=5, smooth=True) for x in (196, 246)]
    c.poly([(214, 440), (228, 440), (221, 449)], "#d9626f", **F)
    c.stroke([(206, 452), (221, 460), (236, 452)], DARK, w=3.4, smooth=True)
    [c.stroke([(x, 352), (x + 8, 390)], "#d18a40", w=8) for x in (330, 370, 410)]
    c.stroke([(490, 470), (430, 520), (300, 516)], "#d18a40", w=26, smooth=True)
    hand(c, 440, 250, 22, 146, "open", SKIN[0], -1)
    c.tube([(820, 40), (600, 140), (470, 234)], 84, 58, TEAL, **F)
    [heart(c, x, y, r) for x, y, r in ((120, 230, 26), (190, 160, 18), (260, 230, 14))]
    zzz(c, 90, 330, 34)


# convention = hội nghị lớn; quy ước
@s("Part 7/2024/assets/vocabulary-convention.webp")
def _(c):
    full(c, "#3f4c86", "#4f5c96", 360)
    c.rrect(170, 30, 630, 300, WHITE, r=8, **F)
    c.text((390, 80), "WORLD SCIENCE", 46, color=NAVY)
    c.text((340, 134), "2025", 54, color=ORANGE)
    globe(c, 340, 222, 54)
    c.rrect(120, 330, 680, 372, "#8d5a3c", r=6, **F)
    who(c, "fay", 540, 336, 216, "wave", "down", "happy", look=-.4, jacket=PURPLE)
    lectern(c, 540, 338, 104, 96)
    [(c.poly([(x - 60, 90), (x + 60, 90), (x + 60, 300), (x - 60, 300)], col, **F), c.oval(x, 160, 30, 30, WHITE, **F)) for x, col in ((80, RED), (720, GREEN))]
    [cog(c, 80, 160, 20, RED), bulb(c, 720, 158, 18)]
    crowd(c, 450, 15, 84, 3, 10, 790)
    crowd(c, 520, 13, 100, 7, 10, 790)
    crowd(c, 606, 10, 124, 5, 10, 790, up=(2, 7))


# tended = đã có xu hướng; đã chăm sóc
@s("Part 7/2024/assets/vocabulary-tend-to.webp")
def _(c):
    full(c, "#26305c", "#4a3f6b", 480)
    window(c, 150, 150, 190, 190, "#1c2550")
    moon(c, 170, 130, 30)
    [star(c, x, y, 7, YELLOW) for x, y in ((90, 100), (110, 190), (220, 200))]
    clock_(c, 340, 140, 60, 1, 0)
    f = behind(c, "hal", 230, 450, 330, "type", "type", "sad", look=.4)
    laptop(c, 300, 450, 160, back=True)
    mug(c, 130, 450, 46, RED)
    desk(c, 60, 450, 440, WOOD, 595, None)
    c.rrect(470, 60, 780, 520, WHITE, r=16, **F)
    for i, d in enumerate(("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")):
        y = 100 + i * 62
        late = i != 5
        c.text((532, y), d, 32, color=NAVY)
        c.text((640, y), "1:00" if late else "10:00", 32, color=RED if late else GREEN)
        (moon(c, 736, y, 17, GOLD) if late else okc(c, 736, y, 17))


# in total = tổng cộng
@s("Part 7/2024/assets/vocabulary-in-total.webp")
def _(c):
    full(c, "#fdf6e4")
    for k, (y, n, t, col) in enumerate(((90, 10, "20", BLUE), (220, 9, "18", GREEN), (350, 6, "12", ORANGE))):
        c.rrect(40, y - 56, 600, y + 60, WHITE, r=14, **F)
        [(c.oval(80 + i * 50, y - 26 + j * 46, 10, 10, col, **F), c.shape([(64 + i * 50, y + 6 + j * 46), (68 + i * 50, y - 12 + j * 46), (92 + i * 50, y - 12 + j * 46), (96 + i * 50, y + 6 + j * 46)], col, **F)) for i in range(n) for j in range(2)]
        c.text((690, y + 4), t, 80, color=col)
    seg(c, 620, 430, 770, 430, NAVY, 9)
    c.text((690, 508), "50", 110, color=RED)
    ring(c, 690, 504, 92, 74, RED, 9)
    c.text((390, 508), "=", 110, color=NAVY)
    c.rrect(70, 450, 300, 566, NAVY, r=14, **F)
    c.text((185, 510), "GUESTS", 48, color=WHITE)


# prescribe = kê đơn thuốc; quy định, chỉ định
@s("Part 7/2024/assets/vocabulary-prescribe.webp")
def _(c):
    room(c, "#e6f4f4", "#cfd9ea", 480)
    c.rrect(60, 60, 240, 230, WHITE, r=8, **F)
    heart(c, 150, 130, 40)
    c.stroke([(84, 190), (124, 190), (140, 166), (160, 212), (176, 190), (218, 190)], RED, w=6)
    f = behind(c, "fay", 250, 420, 360, "front", "give", "happy", look=.8, role="doctor")
    desk(c, 70, 420, 480, WHITE, 592, None)
    pillb(c, 130, 420, 70, ORANGE)
    g = who(c, "gus", 660, 592, 420, (14, 1, "open"), "down", "happy", look=-.8)
    x, y = g["hands"][0]
    with turn(c, x - 30, y - 60, -6):
        c.rrect(x - 110, y - 160, x + 50, y + 40, WHITE, r=6, **F)
        c.stroke(rr(x - 110, y - 160, x + 50, y + 40, 6), TEAL, w=5, closed=True)
        c.text((x - 72, y - 124), "Rx", 46, color=TEAL)
        [seg(c, x - 92, y - 84 + i * 26, x + 30 - (i % 2) * 34, y - 84 + i * 26, GREY, 6) for i in range(4)]
        c.stroke([(x - 20, y + 20), (x - 4, y + 8), (x + 8, y + 22), (x + 34, y + 10)], NAVY, w=4, smooth=True)


# intervention = sự can thiệp
@s("Part 7/2024/assets/vocabulary-intervention.webp")
def _(c):
    full(c, "#eef4fb", "#c9d3ec", 470)
    [c.poly(rot([(x - 15, 470), (x + 15, 470), (x + 15, 330), (x - 15, 330)], x + 15, 470, a), col, **F) for x, a, col in ((70, 66, RED), (130, 58, ORANGE), (190, 48, YELLOW), (250, 34, GREEN))]
    [c.rrect(x - 16, 326, x + 16, 470, col, r=4, **F) for x, col in ((470, BLUE), (540, PURPLE), (610, PINK), (680, TEAL), (750, RED))]
    c.tube([(380, -40), (380, 150)], 76, 60, NAVY, **F)
    c.rrect(344, 140, 416, 176, WHITE, r=6, **F)
    hand(c, 380, 170, 30, 90, "open", SKIN[1])
    [marks(c, 330, 330, 180, 14, 44, 3, 28, RED, 8)]
    okc(c, 610, 230, 46)
    curve(c, (60, 250), (270, 270), -50, RED, 11, 32)


# setting = bối cảnh, môi trường; sự cài đặt
@s("Part 7/2024/assets/vocabulary-setting.webp")
def _(c):
    full(c, "#fdf0dc", "#c98a5e", 440)
    c.poly([(60, 430), (400, 480), (740, 430), (760, 560), (400, 600), (40, 560)], "#8d3a3a", **F)
    c.shape([(80, 420), (240, 400), (400, 470), (400, 584), (240, 530), (60, 548)], "#fff9ea", **F)
    c.shape([(720, 420), (560, 400), (400, 470), (400, 584), (560, 530), (740, 548)], "#fff9ea", **F)
    [seg(c, 100, 480 + i * 20, 220 - i * 10, 474 + i * 20, "#d9cdb4", 6) for i in range(3)]
    [seg(c, 580 + i * 10, 474 + i * 20, 700, 480 + i * 20, "#d9cdb4", 6) for i in range(3)]
    c.oval(400, 260, 330, 220, "#dff0fb", **F)
    m = c.mask(ellipse_pts(400, 260, 330, 220), False)
    c.shape(None, "#a9d9a0", m=ImageChops.multiply(m, c.mask([(0, 330), (200, 280), (420, 320), (640, 276), (800, 310), (800, 600), (0, 600)], True)), **F)
    c.shape(None, "#8fcf86", m=ImageChops.multiply(m, c.mask([(0, 400), (240, 360), (500, 390), (800, 356), (800, 600), (0, 600)], True)), **F)
    sun(c, 250, 140, 32)
    cloud(c, 520, 120, .8)
    house(c, 470, 366, 130, "#f7e3c0", RED)
    [bush_tree(c, x, y, h) for x, y, h in ((250, 366, 110), (610, 370, 100), (170, 340, 70))]
    fence(c, 290, 400, 400, 40)
    [c.stroke([(x, 430), (x + 40, 412), (x + 90, 420)], "#7cb873", w=7, smooth=True) for x in (300, 420, 520)]
    sparkles(c, [(80, 200), (720, 190), (740, 340), (60, 350)], GOLD, 20)


# on way to = trên đường đến
@s("Part 7/2024/assets/vocabulary-on-way-to.webp")
def _(c):
    outdoor(c, 380, sun_=(400, 70), clouds=((250, 60, .7), (560, 90, .7)))
    house(c, 110, 420, 180, "#fbe3bd", RED)
    tower(c, 700, 420, 150, 300, "#8fa8d8", 3, 6)
    c.shape([(60, 440), (400, 520), (760, 440), (780, 500), (400, 600), (40, 500)], "#f3ead2", **F)
    P = [(130 + i * 37, 470 + 62 * math.sin(math.pi * i / 15)) for i in range(16)]
    [c.oval(x, y, 9, 9, ORANGE if x < 400 else "#c9bfa8", **F) for x, y in P]
    f = who(c, "hal", 400, 560, 350, "down", "phone", "happy", look=.8, role="suit", legs="walk")
    x, y = f["hands"][0]
    case_(c, x - 4, y + 70, 76, BROWN)
    x, y = f["hands"][1]
    phone(c, x + 4, y - 12, 56, 6)
    regrip(c, f, 1)
    pin(c, 700, 116, 60, RED)
    leader(c, [(520, 330), (610, 330)], ORANGE, w=16, head=46)


# fantastic = tuyệt vời, tuyệt diệu
@s("Part 7/2024/assets/vocabulary-fantastic.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 805, 605), "#ff9f6b", **F)
    c.poly(rect_pts(-5, 160, 805, 605), "#ffb877", **F)
    c.poly(rect_pts(-5, 280, 805, 605), "#ffd38f", **F)
    sun(c, 540, 250, 84, "#fff0a8", False)
    [seg(c, 540 + 104 * math.cos(math.radians(a)), 250 + 104 * math.sin(math.radians(a)), 540 + 140 * math.cos(math.radians(a)), 250 + 140 * math.sin(math.radians(a)), "#fff0a8", 11) for a in range(-170, 0, 28)]
    mountain(c, 330, 430, 380, 220, "#8f6fa8")
    mountain(c, 700, 430, 340, 250, "#7d5f9a")
    mountain(c, 520, 450, 260, 130, "#a987bf")
    c.shape([(-20, 440), (200, 410), (460, 450), (820, 420), (820, 610), (-20, 610)], "#5f9f6e", **F)
    f = who(c, "eva", 230, 594, 430, "thumb", "thumb", "laugh", look=.4)
    u = f["u"]
    say(c, 180, 76, 260, 100, (220, 160), "WOW!", size=62)
    stars(c, 580, 520, 5, 30, 70, color=YELLOW)


# bookkeeping = ghi chép sổ sách kế toán
@s("Part 7/2024/assets/vocabulary-bookkeeping.webp")
def _(c):
    full(c, "#eef4f0", "#d9a878", 380)
    c.poly([(60, 110), (330, 130), (600, 110), (620, 480), (330, 500), (40, 480)], GREEN, **F)
    c.poly([(74, 116), (326, 136), (326, 486), (56, 466)], "#fffdf5", **F)
    c.poly([(586, 116), (334, 136), (334, 486), (604, 466)], "#fffdf5", **F)
    c.text((196, 166), "IN", 44, color=GREEN)
    c.text((464, 166), "OUT", 44, color=RED)
    [(seg(c, 90, 210 + i * 56, 300, 216 + i * 56, "#d5dced", 3), c.text((210, 238 + i * 56), a, 36, color=NAVY)) for i, a in enumerate(("+ $500", "+ $320", "+ $180", "+ $90"))]
    [(seg(c, 360, 216 + i * 56, 574, 210 + i * 56, "#d5dced", 3), c.text((468, 238 + i * 56), a, 36, color=NAVY)) for i, a in enumerate(("- $120", "- $45", "- $60", ""))]
    hand(c, 620, 420, 17, 200, "grip", SKIN[1])
    pen(c, 540, 396, 110, -40, BLUE)
    c.tube([(830, 540), (650, 430)], 76, 54, PURPLE, **F)
    c.rrect(650, 90, 780, 270, DARK, r=12, **F)
    c.rrect(664, 104, 766, 144, "#cdeed5", r=5, **F)
    c.text((716, 126), "865", 34, color=NAVY)
    [c.rrect(664 + (i % 4) * 27, 158 + (i // 4) * 27, 684 + (i % 4) * 27, 178 + (i // 4) * 27, ORANGE if i % 4 == 3 else WHITE, r=4, **F) for i in range(16)]
    [c.rrect(120 + i * 80, 520, 180 + i * 80, 590, WHITE, r=3, **F) for i in range(3)]
    [[seg(c, 130 + i * 80, 536 + j * 14, 168 + i * 80 - j * 8, 536 + j * 14, GREY, 4) for j in range(3)] for i in range(3)]
    coins(c, 420, 590, 4, 24)


# esteemed = được đánh giá cao, được kính trọng, đáng kính
@s("Part 7/2024/assets/vocabulary-esteemed.webp")
def _(c):
    stage(c, floor=430, spot=400)
    f = who(c, "gus", 430, 470, 330, "chest", "wave", "happy", look=-.4, role="suit")
    u = f["u"]
    medal(c, 430, f["sy"] + 20 * u, 26, GOLD, "1")
    g = who(c, "ivy", 270, 470, 300, "down", (14, 2, "grip"), "happy", look=.8, role="lady")
    x, y = g["hands"][1]
    [flower(c, x + d, y + 6, 66, col, 13) for d, col in ((-16, RED), (0, YELLOW), (16, PINK), (8, PURPLE))]
    c.poly([(x - 20, y - 14), (x + 24, y - 14), (x + 6, y + 40), (x - 4, y + 40)], WHITE, **F)
    [heart(c, a, b, r) for a, b, r in ((560, 170, 24), (610, 230, 16), (540, 240, 14))]
    crowd(c, 606, 9, 140, 5, 30, 770, up=(0, 1, 3, 4, 6, 8))


# viability = tính khả thi, khả năng tồn tại được
@s("Part 7/2024/assets/vocabulary-viable.webp")
def _(c):
    room(c, "#eef4fb", "#d9c3a5", 490)
    board(c, 250, 40, 620, 440, WHITE)
    c.text((435, 86), "PROJECT", 46, color=NAVY)
    for i, (t, v) in enumerate((("Money", 0), ("Time", 1), ("Team", 2))):
        y = 160 + i * 70
        (coin(c, 306, y, 24) if i == 0 else clock_(c, 306, y, 24, 10, 10) if i == 1 else bust(c, "jo", 306, y, 24, "happy", "#ffe08a"))
        c.text((430, y + 2), t, 40, color=NAVY)
        okc(c, 566, y, 24)
    c.rrect(300, 370, 570, 420, GREEN, r=24, **F)
    c.text((435, 396), "IT CAN WORK!", 34, color=WHITE)
    who(c, "ivy", 140, 592, 420, "hip", (20, -4, "point"), "happy", look=.8, role="lady")
    who(c, "gus", 716, 592, 420, "thumb", "down", "happy", look=-.8, role="suit")


# gratifying = thỏa mãn, mãn nguyện, đáng hài lòng
@s("Part 7/2024/assets/vocabulary-gratifying.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e", 480)
    f = who(c, "nan", 240, 592, 420, "chest", "chest", "happy", look=.8)
    u = f["u"]
    hx, hy = f["head"]
    [c.oval(hx + k * 4.4 * u + 1 * u, hy + 3 * u, 1.5 * u, 1 * u, "#f2a08c", **F) for k in (-1, 1)]
    [heart(c, x, y, r) for x, y, r in ((130, 150, 26), (190, 96, 18), (320, 110, 20), (90, 230, 14))]
    g = who(c, "cy", 560, 592, 400, "cheer", (12, -10, "grip"), "laugh", look=-.6, jacket=NAVY, top=NAVY, bottom=NAVY)
    u = g["u"]
    hx, hy = g["head"]
    c.poly([(hx - 12 * u, hy - 9 * u), (hx, hy - 14 * u), (hx + 12 * u, hy - 9 * u), (hx, hy - 4 * u)], DARK, **F)
    seg(c, hx - 10 * u, hy - 9 * u, hx - 10 * u, hy - 1 * u, GOLD, 4)
    x, y = g["hands"][1]
    cert(c, x + 20, y - 20, 120, 6)
    confetti(c, 420, 780, 20, 180, 22)


# exceptional = xuất sắc, đặc biệt, ngoại lệ
@s("Part 7/2024/assets/vocabulary-exceptional.webp")
def _(c):
    full(c, "#eef0fb", "#d9d3e6", 540)
    [c.rrect(60 + i * 100, 540 - h, 130 + i * 100, 540, "#c3c9d8", r=6, **F) for i, h in enumerate((110, 130, 100, 124))]
    [emoji(c, 95 + i * 100, 500 - 0 * i, 20, "smile", "#e6e9f1") for i in range(4)]
    c.rrect(490, 270, 630, 540, GOLD, r=8, **F)
    star(c, 560, 420, 50, WHITE)
    strum(c, "girl", 560, 270, 220, "laugh", look=.3)
    [note(c, x, y, z, col) for x, y, z, col in ((440, 100, 40, PURPLE), (680, 80, 46, RED), (460, 200, 30, TEAL), (690, 190, 34, BLUE))]
    marks(c, 560, 60, -90, 0, 0, 0)
    sparkles(c, [(480, 320), (650, 300), (660, 460)], GOLD, 24)
    seg(c, 40, 420, 470, 420, "#9aa5c0", 5)


# it was once = đã từng có lúc, ngày xưa từng
@s("Part 7/2024/assets/vocabulary-it-was-once.webp")
def _(c):
    split(c, "#ecdcc0", "#dff0fb")
    c.poly(rect_pts(-5, 380, 396, 605), "#c9b48f", **F)
    c.poly(rect_pts(404, 380, 805, 605), "#6db6e0", **F)
    [house(c, x, 384, w, "#d9c6a0", "#a5845c") for x, w in ((80, 110), (210, 120), (330, 90))]
    [c.rrect(30 + i * 100, 420, 40 + i * 100, 480, "#8d7350", r=2, **F) for i in range(4)]
    c.rrect(10, 410, 360, 426, "#a5845c", r=3, **F)
    boat(c, 130, 540, 120, "#f3e6c9", "#8d7350")
    boat(c, 280, 570, 100, "#f3e6c9", "#8d7350")
    c.rrect(130, 40, 270, 100, "#8d7350", r=8, **F)
    c.text((200, 71), "1950", 44, color=WHITE)
    [tower(c, x, 400, w, h, col, 3) for x, w, h, col in ((450, 70, 200, "#8fa3cf"), (540, 90, 280, "#a48fc9"), (640, 80, 230, "#7fb3a8"), (736, 90, 300, "#8fa3cf"))]
    c.poly(rect_pts(404, 396, 805, 420), "#c9d1e3", **F)
    ship(c, 610, 530, 240, NAVY)
    c.rrect(534, 40, 674, 100, GREEN, r=8, **F)
    c.text((604, 71), "2025", 44, color=WHITE)
    leader(c, [(330, 240), (470, 240)], ORANGE, w=17, head=48)


# top-notch = hàng đầu, xuất sắc, chất lượng cao
@s("Part 7/2024/assets/vocabulary-top-notch.webp")
def _(c):
    full(c, "#fdf3e4", "#c94a55", 480)
    [c.poly(rect_pts(x, 0, x + 36, 480), "#fbe9d0", **F) for x in range(0, 800, 72)]
    stars(c, 400, 80, 5, 42, 96)
    f = who(c, "cy", 250, 594, 440, "down", (16, -6, "open"), "happy", look=.8, role="waiter")
    x, y = f["hands"][1]
    cloche(c, x + 6, y - 8, 150)
    g = who(c, "ivy", 600, 594, 400, "cheek", "cheek", "love", look=-.8, role="lady")
    medal(c, 730, 240, 54, GOLD, "1")
    sparkles(c, [(330, 190), (480, 220), (430, 330)], GOLD, 20)
    luggage(c, 720, 592, 130, BLUE)


# majority = phần lớn, đa số
@s("Part 7/2024/assets/vocabulary-majority.webp")
def _(c):
    full(c, "#eef4fb")
    names = ("ivy", "jo", "di", "hal", "kim", "bo", "eva", "gus", "cy", "fay")
    for i, n in enumerate(names):
        x, y = 66 + (i % 5) * 108, 300 + (i // 5) * 290
        up = i not in (3, 7)
        c.rrect(x - 50, y - 280, x + 50, y - 0, "#d6f0dd" if up else "#e3e6ee", r=10, **F)
        (who(c, n, x, y - 6, 220, "down", "up", "happy", look=0) if up else who(c, n, x, y - 6, 220, "down", "down", "neutral", look=0, skin="#c3c8d3", hair="grey", top="#a9b0bf", bottom="#7d8598", jacket=None, tie=None))
    pie(c, 680, 210, 96, (8, 2), (GREEN, "#c3c9d8"))
    c.text((680, 372), "8 / 10", 60, color=GREEN)
    okc(c, 680, 460, 44)


# just about = gần như, hầu như
@s("Part 7/2024/assets/vocabulary-just-about.webp")
def _(c):
    outdoor(c, 330, sun_=None, clouds=((120, 60, .8), (330, 40, .6)))
    c.poly(rect_pts(-5, 380, 805, 470), "#d9705c", **F)
    [seg(c, -5, y, 805, y, WHITE, 5) for y in (400, 450)]
    f = who(c, "jo", 480, 440, 300, (11, -2, "fist"), (14, -4, "fist"), "laugh", look=.8, legs="run", top=YELLOW, bottom=DARK)
    speed(c, 390, 260, 4, 110, 36, "#8fb8d8", 6)
    [seg(c, x, 120, x, 460, NAVY, 11) for x in (640,)]
    [[c.poly(rect_pts(640 + i * 24, 90 + j * 24, 664 + i * 24, 114 + j * 24), DARK if (i + j) % 2 else WHITE, **F) for i in range(5)] for j in range(3)]
    c.poly(rect_pts(-5, 470, 805, 605), "#eef4fb", **F)
    progress(c, 60, 536, 600, .97, 54, GREEN)
    c.text((694, 538), "97%", 72, color=GREEN)
    leader(c, [(556, 180), (622, 180)], RED, w=8, head=22)
    leader(c, [(622, 180), (556, 180)], RED, w=8, head=22)


# circulation = sự lưu thông, tuần hoàn; số lượng phát hành
@s("Part 7/2024/assets/vocabulary-circulation.webp")
def _(c):
    full(c, "#fdf0f3")
    B = "#d5dcec"
    c.oval(400, 84, 50, 58, B, **F)
    c.tube([(400, 130), (400, 170)], 24, 26, B, **F)
    c.shape([(330, 170), (470, 170), (480, 260), (462, 360), (338, 360), (320, 260)], B, **F)
    [c.tube([(400 + k * 70, 186), (400 + k * 150, 280), (400 + k * 200, 380)], 26, 20, B, **F) for k in (-1, 1)]
    [c.tube([(400 + k * 36, 350), (400 + k * 50, 470), (400 + k * 56, 590)], 36, 24, B, **F) for k in (-1, 1)]
    for k, col, d in ((-1, BLUE, 0), (1, RED, 0)):
        c.stroke([(400 + k * 14, 230), (400 + k * 16, 150), (400 + k * 14, 70)], col, w=9, smooth=True)
        c.stroke([(400 + k * 20, 236), (400 + k * 80, 196), (400 + k * 150, 280), (400 + k * 196, 376)], col, w=9, smooth=True)
        c.stroke([(400 + k * 14, 260), (400 + k * 30, 360), (400 + k * 50, 470), (400 + k * 56, 582)], col, w=9, smooth=True)
    heart(c, 400, 246, 46, RED)
    [leader(c, p, col, w=9, head=30) for p, col in (([(640, 200), (690, 300), (660, 420)], RED), ([(140, 420), (110, 300), (160, 200)], BLUE))]
    marks(c, 400, 236, -30, 66, 88, 2, 26, RED, 6)
    marks(c, 400, 236, 210, 66, 88, 2, 26, RED, 6)


# charge for = tính tiền cho
@s("Part 7/2024/assets/vocabulary-charge-for.webp")
def _(c):
    room(c, "#e4effb", "#cfd4df", 490)
    c.rrect(210, 40, 590, 150, NAVY, r=12, **F)
    luggage(c, 270, 134, 74, RED)
    c.text((330, 98), "+1", 44, color=WHITE)
    c.text((400, 98), "=", 52, color=WHITE)
    c.text((500, 98), "$30", 72, color=YELLOW)
    behind(c, "eva", 230, 410, 320, "front", "give", "happy", look=.8, role="clerk")
    desk(c, 80, 410, 400, BLUE, 594, None)
    c.rrect(420, 560, 570, 594, STEEL, r=5, **F)
    luggage(c, 462, 560, 150, RED)
    luggage(c, 536, 560, 120, GREEN)
    f = who(c, "gus", 670, 594, 410, (17, 2, "grip"), "down", "worried", look=-.8)
    x, y = f["hands"][0]
    card(c, x - 12, y - 10, 66, NAVY, -10)
    plane(c, 700, 90, 150, -14)


# enclosed = kèm theo; được bao quanh
@s("Part 7/2024/assets/vocabulary-enclosed.webp")
def _(c):
    full(c, "#eef4fb", "#d9b48a", 500)
    c.poly([(180, 330), (400, 190), (620, 330)], "#e3b86a", **F)
    with turn(c, 330, 250, -5):
        c.rrect(220, 60, 440, 420, WHITE, r=5, **F)
        c.stroke(rr(220, 60, 440, 420, 5), "#c5cfe2", w=4, closed=True)
        [seg(c, 246, 104 + i * 30, 414 - (i % 3) * 30, 104 + i * 30, GREY, 7) for i in range(7)]
    with turn(c, 480, 240, 6):
        c.rrect(380, 40, 570, 420, "#fff3cf", r=5, **F)
        c.stroke(rr(380, 40, 570, 420, 5), ORANGE, w=5, closed=True)
        [c.rrect(404 + i * 38, 200 - h, 432 + i * 38, 200, BLUE, r=3, **F) for i, h in enumerate((40, 70, 56, 100))]
        [seg(c, 404, 230 + i * 26, 546, 230 + i * 26, "#d9b878", 6) for i in range(3)]
    c.stroke([(452, 86), (452, 34), (482, 34), (482, 104), (462, 104), (462, 56)], STEEL, w=7, smooth=True)
    c.poly([(180, 330), (400, 460), (620, 330), (620, 560), (180, 560)], "#fbdc9c", **F)
    c.poly([(180, 560), (360, 436), (400, 460), (440, 436), (620, 560)], "#f2c877", **F)
    leader(c, [(710, 150), (596, 190)], ORANGE, w=15, head=44)
    c.text((740, 124), "+1", 54, color=ORANGE)


# cable = cáp; dây điện
@s("Part 7/2024/assets/vocabulary-cable.webp")
def _(c):
    full(c, "#eef4fb", "#d3dbea", 480)
    c.stroke([(250, 330), (160, 420), (110, 300), (240, 210), (430, 260), (520, 420), (610, 450), (670, 350)], "#3c4468", w=34, smooth=True)
    c.stroke([(250, 330), (160, 420), (110, 300), (240, 210), (430, 260), (520, 420), (610, 450), (670, 350)], "#59628c", w=9, smooth=True)
    c.poly(rot([(250, 290), (330, 280), (350, 330), (330, 380), (250, 370)], 250, 330, 0), "#3c4468", **F)
    [c.rrect(340, y - 9, 400, y + 9, STEEL, r=4, **F) for y in (306, 354)]
    with turn(c, 670, 350, -58):
        c.poly(rect_pts(670, 326, 710, 374), "#e8eef8", **F)
        [(c.stroke([(702, 350 + d * .5), (740, 350 + d), (780, 350 + d * 1.5)], col, w=15, smooth=True), c.stroke([(776, 350 + d * 1.45), (812, 350 + d * 1.8)], "#d98a3f", w=9)) for d, col in ((-22, RED), (0, YELLOW), (22, BLUE))]
    bolt(c, 470, 110, 100)
    bolt(c, 560, 150, 66)


# severely = một cách nghiêm trọng
@s("Part 7/2024/assets/vocabulary-severely.webp")
def _(c):
    full(c, "#8d9ab8", "#7f8f6f", 430)
    [cloud(c, x, y, k, "#5f6c8c") for x, y, k in ((140, 60, 1.5), (420, 40, 1.7), (680, 70, 1.5))]
    rain(c, 20, 780, 110, 420, 40, "#c3d3ea", 3, 24, 4)
    c.poly([(250, 300), (330, 330), (420, 300), (520, 340), (600, 310), (600, 500), (250, 500)], "#e3cba3", **F)
    c.poly([(250, 300), (330, 330), (420, 300), (520, 340), (600, 310), (600, 330), (520, 360), (420, 322), (330, 350), (250, 320)], "#c4a578", **F)
    [c.poly(rot(rect_pts(x - w / 2, y - 13, x + w / 2, y + 13), x, y, a), col, **F) for x, y, w, a, col in ((330, 270, 240, -24, RED), (560, 250, 200, 38, "#b9443f"), (180, 470, 200, 12, RED), (660, 500, 170, -14, "#8d5a3c"), (420, 520, 210, 8, "#8d5a3c"))]
    c.rrect(300, 380, 360, 440, "#26305c", r=3, **F)
    [seg(c, 300, y0, 360, y1, "#8d5a3c", 7) for y0, y1 in ((380, 440), (440, 380))]
    c.poly([(440, 500), (440, 390), (506, 400), (516, 500)], "#6d4a34", **F)
    [c.stroke(p, "#8a6d48", w=5) for p in ([(400, 330), (384, 380), (410, 420), (390, 470)], [(560, 350), (546, 400), (570, 440)], [(272, 340), (286, 380), (266, 430)])]
    c.tube([(620, 560), (780, 470)], 26, 16, "#7d5636", **F)
    c.shape([(740, 500), (730, 430), (780, 400), (820, 420), (820, 520)], "#4f8f4f", **F)
    [c.rrect(x, y, x + 40, y + 24, "#b9a184", r=4, **F) for x, y in ((220, 510), (300, 540), (520, 536), (400, 560))]
    f = who(c, "nan", 90, 592, 330, "head", "cheek", "sad", look=.8)
    gauge(c, 690, 260, 70, .97, (GREEN, YELLOW, RED))


# payroll department = phòng tính lương
@s("Part 7/2024/assets/vocabulary-payroll.webp")
def _(c):
    room(c, "#eaf6ee", "#d9c3a5", 480)
    c.rrect(210, 36, 590, 110, GREEN, r=10, **F)
    c.text((400, 75), "SALARY OFFICE", 46, color=WHITE)
    behind(c, "fay", 200, 410, 320, "front", "give", "happy", look=.8, role="lady")
    desk(c, 40, 410, 420, WOOD, 592, None)
    c.rrect(70, 350, 134, 410, DARK, r=6, **F)
    c.rrect(78, 358, 126, 374, "#cdeed5", r=3, **F)
    [c.rrect(78 + i * 17, 380 + j * 14, 90 + i * 17, 390 + j * 14, WHITE, r=2, **F) for i in range(3) for j in range(2)]
    [env(c, 300 + i * 6, 394 - i * 12, 74, 0, "#fbdc9c") for i in range(3)]
    coins(c, 390, 410, 4, 18)
    for n, x, h, l in (("bo", 520, 400, (13, 1, "grip")), ("max", 630, 410, "down"), ("ivy", 730, 390, "down")):
        f = who(c, n, x, 592, h, l, "down", "happy", look=-.8, role="mechanic" if n == "max" else "worker" if n == "bo" else None)
        (env(c, f["hands"][0][0] - 6, f["hands"][0][1] - 6, 78, -6, "#fbdc9c"), c.text((f["hands"][0][0] - 6, f["hands"][0][1] + 6), "$", 26, color=GREEN)) if n == "bo" else None


# keynote speech = bài phát biểu chính (mở đầu hội nghị)
@s("Part 7/2024/assets/vocabulary-keynote.webp")
def _(c):
    full(c, "#2f3b6e", "#4a5a94", 380)
    c.rrect(90, 30, 460, 270, WHITE, r=8, **F)
    for i, (t, w, col) in enumerate((("9:00", 170, RED), ("10:30", 110, STEEL), ("13:00", 110, STEEL), ("15:00", 110, STEEL))):
        y = 66 + i * 54
        c.rrect(104, y - 24, 446, y + 24, "#fff0b8" if i == 0 else WHITE, r=8, **F)
        c.text((160, y + 2), t, 34 if i == 0 else 28, color=col)
        seg(c, 230, y, 230 + w, y, col, 15 if i == 0 else 9)
    star(c, 424, 66, 18)
    c.poly([(560, -10), (640, -10), (760, 380), (470, 380)], "#5b6cb0", **F)
    c.rrect(60, 372, 780, 412, "#8d5a3c", r=6, **F)
    f = behind(c, "ivy", 610, 362, 300, "wave", "point", "happy", look=-.5, role="suit")
    lectern(c, 610, 376, 120, 84, WOOD, False)
    mic(c, 566, 288, 40, 30)
    crowd(c, 500, 13, 96, 3, 10, 790)
    crowd(c, 602, 10, 124, 8, 10, 790)


# enact = ban hành; thực thi
@s("Part 7/2024/assets/vocabulary-enact.webp")
def _(c):
    room(c, "#f3e9dc", "#8d5a3c", 480)
    [(seg(c, x, 60, x, 520, GOLD, 8), c.oval(x, 522, 26, 7, GOLD, **F), c.poly([(x, 66), (x + 84, 82), (x + 78, 260), (x + 40, 240), (x, 270)], col, **F), star(c, x + 38, 160, 20, WHITE)) for x, col in ((40, RED), (680, BLUE))]
    [behind(c, n, x, 424, 330, "clap", "clap", "happy", look=(400 - x) / 400, role=r) for n, x, r in (("ivy", 210, "lady"), ("jo", 600, "suit"))]
    f = behind(c, "gus", 392, 424, 360, "front", (-1, 17, "grip", 120), "smile", look=.2, role="suit")
    desk(c, 90, 420, 710, "#a5653f", 594, None)
    c.poly([(338, 402), (474, 402), (492, 424), (320, 424)], WHITE, **F)
    c.stroke([(338, 402), (474, 402), (492, 424), (320, 424), (338, 402)], LINE, w=3)
    x, y = f["hands"][1]
    pen(c, x - 20, y + 26, 84, -58, BLUE)
    hand(c, x + 7, y - 13, 4.4, 120, "grip", SKIN[0])
    c.rrect(270, 446, 530, 586, WHITE, r=6, **F)
    c.stroke(rr(270, 446, 530, 586, 6), GOLD, w=6, closed=True)
    c.text((400, 480), "NEW LAW", 40, color=NAVY)
    seg(c, 300, 512, 500, 512, GREY, 6)
    c.stroke([(400, 556), (420, 542), (432, 560), (452, 542), (490, 554)], NAVY, w=5, smooth=True)
    c.oval(330, 548, 19, 19, RED, **F)
    star(c, 330, 548, 11, WHITE)


# solicit = kêu gọi; vận động; xin; chào mời
@s("Part 7/2024/assets/vocabulary-solicit.webp")
def _(c):
    outdoor(c, 440, sun_=None, clouds=((130, 60, .8),))
    shop(c, 610, 480, 340, 330, "#fbe3bd", "BAKERY", ORANGE)
    c.poly(rect_pts(-5, 480, 805, 605), "#d3d8e4", **F)
    f = who(c, "eva", 210, 592, 400, (4, 8, "grip"), "give", "happy", look=.8, top=RED)
    u = f["u"]
    x, y = 212, f["sy"] + 26 * u
    c.rrect(x - 46, y - 40, x + 46, y + 44, WHITE, r=8, **F)
    c.stroke(rr(x - 46, y - 40, x + 46, y + 44, 8), RED, w=5, closed=True)
    heart(c, x, y + 8, 24)
    c.rrect(x - 18, y - 32, x + 18, y - 24, DARK, r=3, **F)
    g = who(c, "gus", 500, 592, 400, (14, 3, "grip"), "down", "happy", look=-.8, role="clerk")
    p, q = g["hands"][0]
    coin(c, p - 6, q - 16, 20)
    say(c, 230, 90, 330, 100, (240, 190), "Please help us!", size=38)


# entrepreneur = doanh nhân; người khởi nghiệp
@s("Part 7/2024/assets/vocabulary-entrepreneur.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((90, 60, .7),))
    shop(c, 430, 500, 460, 360, "#fdf0dc", "MY COFFEE", TEAL)
    c.poly(rect_pts(-5, 500, 805, 605), "#d3d8e4", **F)
    [seg(c, x, 400, x, 540, GOLD, 9) for x in (170, 700)]
    c.stroke([(170, 420), (430, 446), (700, 420)], RED, w=17, smooth=True)
    f = who(c, "cy", 430, 594, 350, "cheer", (9, 6, "grip"), "laugh", look=.4, role="suit", tie=None)
    x, y = f["hands"][1]
    scissors(c, x + 22, y + 6, 90, 20)
    bulb(c, 250, 90, 46)
    marks(c, 250, 86, -90, 64, 88, 5, 32, YELLOW, 7)
    [who(c, n, x_, 594, 330, "clap", "clap", "happy", look=k) for n, x_, k in (("di", 80, .8), ("jo", 740, -.8))]
    confetti(c, 480, 780, 20, 140, 20)


# four-course dinner = bữa tối bốn món
@s("Part 7/2024/assets/vocabulary-four-course-dinner.webp")
def _(c):
    full(c, "#7a2f3a", "#fffaf0", 330)
    [(c.rrect(x - 11, 190, x + 11, 330, "#fff6e0", r=4, **F), c.oval(x, 168, 46, 46, "#93443f", **F), fire(c, x, 190, 40)) for x in (300, 500)]
    [flower(c, 400 + d, 330, 110 - abs(d) * .5, col, 17) for d, col in ((-34, RED), (0, PINK), (34, YELLOW))]
    for i, x in enumerate((104, 302, 500, 698)):
        c.oval(x, 470, 94, 44, "#d3dbea", **F)
        c.oval(x, 464, 82, 36, WHITE, **F)
        c.oval(x, 372, 27, 27, GOLD, **F)
        c.text((x, 374), str(i + 1), 36, color=WHITE)
    [c.oval(104 + a, 452 + b, r, r * .8, col, **F) for a, b, r, col in ((-26, 4, 24, "#7cc576"), (20, 6, 26, "#5fae5a"), (0, -8, 24, "#8fd08a"), (-12, 2, 9, RED), (26, -2, 9, RED), (4, 14, 8, YELLOW))]
    bowl(c, 302, 482, 120, BLUE, ORANGE)
    steam(c, 302, 414, 24, 2)
    c.shape([(452, 462), (470, 434), (520, 430), (548, 452), (530, 478), (480, 482)], "#8d4a34", **F)
    [seg(c, 478 + i * 18, 442, 488 + i * 18, 470, "#6d3526", 5) for i in range(3)]
    c.oval(548, 474, 12, 9, "#7cc576", **F)
    cake(c, 698, 478, 90, 0)
    [(seg(c, x, 420, x, 540, STEEL, 6)) for x in (203, 401, 599)]
    clock_(c, 400, 80, 46, 7, 0, GOLD)


# base of operations = cơ sở hoạt động
@s("Part 7/2024/assets/vocabulary-base-of-operations.webp")
def _(c):
    full(c, "#dff0d8")
    c.shape([(-20, 120), (160, 90), (300, 160), (420, 60), (600, 100), (820, 40), (820, -20), (-20, -20)], "#8fcdf0", **F)
    [c.stroke(p, WHITE, w=9, smooth=True) for p in ([(0, 300), (240, 260), (400, 330), (600, 270), (800, 320)], [(200, 600), (260, 420), (400, 330), (470, 180), (440, 70)], [(620, 600), (560, 440), (600, 270), (700, 120)])]
    pts = ((120, 230), (170, 500), (650, 180), (690, 470), (420, 560))
    [leader(c, [(400 + (x - 400) * .26, 300 + (y - 300) * .26), (400 + (x - 400) * .86, 300 + (y - 300) * .86)], RED, w=9, head=26) for x, y in pts]
    [pin(c, x, y + 10, 70, ORANGE) for x, y in pts]
    c.oval(400, 300, 112, 104, WHITE, **F)
    c.stroke(ellipse_pts(400, 300, 112, 104, 60), RED, w=8, closed=True)
    tower(c, 400, 376, 90, 136, "#5b7fb0", 3, 4)
    flag(c, 400, 238, 40, RED)


# workforce = lực lượng lao động; nhân lực
@s("Part 7/2024/assets/vocabulary-workforce.webp")
def _(c):
    outdoor(c, 420, sun_=None, clouds=((640, 50, .8),))
    factory(c, 400, 430, 640)
    c.poly(rect_pts(-5, 430, 805, 605), "#c9cfdb", **F)
    for n, x, y, h, ro in (("hal", 90, 500, 260, "suit"), ("fay", 210, 500, 260, "doctor"), ("di", 330, 500, 255, None), ("max", 450, 500, 265, "mechanic"), ("kim", 570, 500, 255, "lady"), ("cy", 700, 500, 260, "guard"), ("eva", 40, 594, 300, "clerk"), ("bo", 160, 594, 310, "worker"), ("an", 285, 594, 305, "chef"), ("jo", 405, 594, 315, "worker"), ("ivy", 520, 594, 305, "suit"), ("gus", 640, 594, 310, "cleaner"), ("nan", 750, 594, 295, None)):
        who(c, n, x, y, h, "down", "down", "happy", look=(400 - x) / 500, role=ro)


# Society for = Hội; Hiệp hội về
@s("Part 7/2024/assets/vocabulary-society-for.webp")
def _(c):
    outdoor(c, 430, sun_=(80, 70), clouds=((680, 60, .8),))
    c.rrect(210, 36, 590, 150, GREEN, r=14, **F)
    bush_tree(c, 270, 142, 96, "#cdeed5", WHITE)
    c.text((440, 74), "TREE", 46, color=WHITE)
    c.text((440, 118), "FRIENDS", 40, color=WHITE)
    [seg(c, x, 150, x, 420, WOOD, 9) for x in (222, 578)]
    for i, (n, x, l, r_) in enumerate((("di", 90, "down", "wave"), ("jo", 230, "down", (12, 12, "grip")), ("nan", 560, (12, 12, "grip"), "down"), ("cy", 710, "wave", "down"))):
        f = who(c, n, x, 592, 370, l, r_, "happy", look=(400 - x) / 400, top="#5fbf7f")
        u = f["u"]
        g = f if i == 1 else g if i else None
        c.oval(x + 5 * u, f["sy"] + 8 * u, 3.6 * u, 3.6 * u, WHITE, **F)
        c.poly([(x + 5 * u, f["sy"] + 5 * u), (x + 7.4 * u, f["sy"] + 9.4 * u), (x + 2.6 * u, f["sy"] + 9.4 * u)], GREEN, **F)
    c.oval(400, 566, 110, 24, "#8d5a3c", **F)
    bush_tree(c, 400, 566, 230)
    x, y = g["hands"][1]
    shovel(c, x, y - 2, 196, 78)
    regrip(c, g, 1)


# fitting = phù hợp, thích hợp
@s("Part 7/2024/assets/vocabulary-fitting.webp")
def _(c):
    split(c, "#e4f5ea", "#fdeae6")
    for X, ok in ((0, 1), (404, 0)):
        c.rrect(X + 40, 380, X + 360, 560, WOOD, r=12, **F)
        c.rrect(X + 30, 350, X + 370, 396, tint(WOOD, .12), r=10, **F)
        hx, hy = X + 200, 470
        star(c, hx, hy, 66, "#5d3a2a")
        if ok:
            star(c, hx, 214, 62, YELLOW)
            leader(c, [(hx, 296), (hx, 384)], GREEN, w=17, head=46)
            okc(c, X + 74, 80, 44)
        else:
            c.rrect(hx - 58, 156, hx + 58, 272, RED, r=6, **F)
            leader(c, [(hx, 296), (hx, 384)], RED, w=17, head=46)
            noc(c, X + 74, 80, 44)
        hand(c, hx + (70 if ok else 76), 200, 15, 180, "grip", SKIN[0])
        c.tube([(X + 340, -50), (hx + 106, 180)], 48, 38, BLUE if ok else PURPLE, **F)


# wholesale = bán buôn; bán sỉ
@s("Part 7/2024/assets/vocabulary-wholesale.webp")
def _(c):
    split(c, "#eef4fb", "#fdf0dc", 520)
    c.poly(rect_pts(-5, 500, 516, 605), "#c9cfdb", **F)
    [[box(c, 90 + i * 74, 500 - j * 62, 70, 58) for i in range(5)] for j in range(4)]
    c.rrect(46, 500, 430, 524, "#a86d48", r=4, **F)
    [c.rrect(x, 524, x + 40, 544, "#8d5a3c", r=3, **F) for x in (60, 218, 380)]
    c.rrect(50, 40, 330, 210, GREEN, r=14, **F)
    c.text((190, 90), "100 boxes", 44, color=WHITE)
    c.text((190, 160), "$2 each", 62, color=YELLOW)
    f = who(c, "bo", 470, 594, 330, "point", "down", "happy", look=-.8, role="worker")
    c.poly(rect_pts(524, 500, 805, 605), "#e3bd92", **F)
    desk(c, 560, 440, 780, WHITE, 594, None)
    box(c, 670, 440, 90, 74)
    c.rrect(560, 40, 780, 210, ORANGE, r=14, **F)
    c.text((670, 90), "1 box", 44, color=WHITE)
    c.text((670, 160), "$5", 70, color=WHITE)


# rolls of steel = cuộn thép
@s("Part 7/2024/assets/vocabulary-steel-rolls.webp")
def _(c):
    full(c, "#e3e8f1", "#b9c0cf", 400)
    [c.poly(rect_pts(x, 0, x + 24, 400), "#cfd6e4", **F) for x in (60, 260, 460, 660)]
    [c.poly([(x - 20, 0), (x + 20, 0), (x + 34, 18), (x - 34, 18)], YELLOW, **F) for x in (170, 370, 570)]
    seg(c, -5, 70, 805, 70, "#f0a23c", 24)
    [coil(c, x, 430, 74) for x in (90, 270, 450, 630)]
    [coil(c, x, 584, 88) for x in (110, 330, 550)]
    seg(c, 700, 70, 700, 190, DARK, 6)
    c.stroke([(700, 186), (720, 204), (706, 226), (688, 214)], DARK, w=9, smooth=True)
    f = who(c, "max", 740, 594, 270, (10, 6, "grip"), "down", "happy", look=-.8, role="worker")
    x, y = f["hands"][0]
    clipb(c, x - 4, y, 46, 60, -6, 3, "vvv")


# advanced to = tiến đến; thăng lên; lọt vào
@s("Part 7/2024/assets/vocabulary-advanced-to.webp")
def _(c):
    full(c, "#e9eef8")
    T = lambda x, y, t, col, ink=WHITE: (c.rrect(x - 74, y - 28, x + 74, y + 28, col, r=8, **F), c.text((x, y + 2), t, 30, color=ink))
    [c.stroke([(174, a), (230, a), (230, b), (174, b)], "#9aa5c0", w=6) for a, b in ((90, 210), (390, 510))]
    [c.stroke([(230, m), (290, m)], "#9aa5c0", w=6) for m in (150, 450)]
    c.stroke([(438, 150), (500, 150), (500, 450), (438, 450)], "#9aa5c0", w=6)
    c.stroke([(500, 300), (560, 300)], "#9aa5c0", w=6)
    [T(100, y, t, col, ink) for y, t, col, ink in ((90, "LIONS", RED, WHITE), (210, "BEARS", "#d5dbe8", "#7d84a0"), (390, "FOXES", "#d5dbe8", "#7d84a0"), (510, "WOLVES", BLUE, WHITE))]
    T(364, 150, "LIONS", RED)
    T(364, 450, "WOLVES", BLUE)
    T(636, 300, "FINAL", GOLD)
    trophy(c, 636, 262, 130)
    curve(c, (420, 110), (560, 268), -50, RED, 14, 42)
    [who(c, n, x, 594, 210, "cheer", "cheer", "laugh", look=0, top=RED, jacket=None, bottom=NAVY) for n, x in (("bo", 580), ("jo", 660), ("max", 740))]


# swirl = xoáy; cuộn; khuấy
@s("Part 7/2024/assets/vocabulary-swirl.webp")
def _(c):
    full(c, "#fdf0dc", "#d9a878", 180)
    c.oval(400, 380, 320, 200, "#8fa8d8", **F)
    c.oval(400, 366, 296, 180, "#b9cdf0", **F)
    c.oval(400, 366, 264, 154, "#fff6e0", **F)
    P = [(400 + (14 + 21 * t) * 1.0 * math.cos(t), 366 + (14 + 21 * t) * .58 * math.sin(t)) for t in [i * .18 for i in range(62)]]
    c.tube(P, 15, 15, "#c97a2e", **F)
    c.tube([(p[0] + 2, p[1] - 3) for p in P], 5, 5, "#e8a55c", **F)
    with turn(c, 420, 340, 0):
        c.tube([(700, 60), (470, 316)], 13, 11, "#c3cde0", **F)
        c.oval(452, 336, 44, 30, "#aab4c8", **F)
    hand(c, 716, 60, 19, 150, "grip", SKIN[1])
    c.tube([(860, -40), (740, 44)], 74, 54, RED, **F)
    c.stroke(ellipse_pts(400, 360, 350, 236, 24, 196, 262), ORANGE, w=14)
    c.poly([(330, 104), (398, 128), (336, 158)], ORANGE, **F)


# paying advertiser = nhà quảng cáo trả tiền; khách hàng quảng cáo
@s("Part 7/2024/assets/vocabulary-paying-advertiser.webp")
def _(c):
    room(c, "#eef0fb", "#d9c3a5", 480)
    f = who(c, "hal", 170, 592, 420, "down", (16, -2, "grip"), "happy", look=.8, role="suit")
    x, y = f["hands"][1]
    [bill(c, x + 10 + i * 6, y - 10 - i * 8, 92, -12 + i * 12) for i in range(3)]
    g = who(c, "eva", 620, 592, 410, (17, 1, "grip"), "down", "happy", look=-.8, role="lady")
    a, b = g["hands"][0]
    with turn(c, a - 10, b - 60, -5):
        c.rrect(a - 90, b - 170, a + 70, b + 50, WHITE, r=4, **F)
        c.stroke(rr(a - 90, b - 170, a + 70, b + 50, 4), "#b9c3d8", w=4, closed=True)
        c.text((a - 10, b - 146), "MAGAZINE", 23, color=NAVY)
        c.rrect(a - 78, b - 124, a + 58, b - 14, RED, r=6, **F)
        c.text((a - 10, b - 98), "SHOES", 32, color=WHITE)
        c.shape([(a - 50, b - 34), (a - 48, b - 70), (a - 24, b - 72), (a - 4, b - 54), (a + 28, b - 46), (a + 30, b - 32)], WHITE, **F)
        [seg(c, a - 76, b + 4 + i * 16, a + 54 - i * 30, b + 4 + i * 16, GREY, 5) for i in range(2)]
    leader(c, [(250, 80), (470, 80)], GREEN, w=14, head=40)
    coin(c, 350, 80, 30)


# To whom it may concern = Kính gửi người có liên quan
@s("Part 7/2024/assets/vocabulary-to-whom.webp")
def _(c):
    full(c, "#eef4fb", "#d9b48a", 520)
    c.rrect(60, 40, 440, 560, WHITE, r=6, **F)
    c.stroke(rr(60, 40, 440, 560, 6), "#c5cfe2", w=4, closed=True)
    c.rrect(84, 96, 420, 176, "#fff0a8", r=8, **F)
    c.text((170, 138), "Dear", 50, color=NAVY)
    [seg(c, 240, 160, 400, 160, NAVY, 5)]
    qm(c, 320, 134, 60, RED)
    [seg(c, 90, 220 + i * 40, 410 - (i % 3) * 40, 220 + i * 40, "#c5cfe2", 9) for i in range(6)]
    c.stroke([(280, 500), (310, 476), (326, 506), (350, 480), (400, 500)], NAVY, w=5, smooth=True)
    leader(c, [(460, 250), (548, 250)], ORANGE, w=16, head=46)
    c.rrect(566, 60, 780, 520, "#8fa8d8", r=8, **F)
    c.rrect(552, 44, 794, 72, "#6f86bd", r=5, **F)
    [(c.rrect(584, 92 + i * 140, 762, 212 + i * 140, "#eaf2fd", r=5, **F), shade_man(c, 673, 212 + i * 140, 104)) for i in range(3)]


# itemize = liệt kê chi tiết; ghi từng mục
@s("Part 7/2024/assets/vocabulary-itemize.webp")
def _(c):
    full(c, "#eef4f0", "#d9a878", 470)
    c.rrect(190, 24, 560, 576, WHITE, r=8, **F)
    c.stroke(rr(190, 24, 560, 576, 8), "#c5cfe2", w=4, closed=True)
    for i, (n, p) in enumerate((("Hotel", "$120"), ("Flight", "$310"), ("Taxi", "$30"), ("Lunch", "$25"), ("Coffee", "$5"))):
        y = 84 + i * 76
        c.rrect(210, y - 30, 540, y + 30, "#eaf6ee" if i < 4 else "#fff3cf", r=8, **F)
        c.text((300, y + 2), n, 36, color=NAVY)
        c.text((452, y + 2), p, 36, color=NAVY)
        (tick(c, 520, y, 15, GREEN) if i < 4 else None)
    seg(c, 210, 470, 540, 470, NAVY, 5)
    c.text((300, 522), "TOTAL", 40, color=RED)
    c.text((466, 522), "$490", 46, color=RED)
    bed(c, 100, 104, 96, BLUE)
    plane(c, 104, 160, 120, -10)
    taxi(c, 104, 260, 110)
    burger(c, 104, 336, 76)
    cup(c, 104, 420, 66, BROWN)
    hand(c, 646, 440, 18, 200, "grip", SKIN[1])
    pen(c, 584, 410, 120, -40, RED)
    c.tube([(830, 560), (674, 452)], 74, 54, TEAL, **F)


# recurring = tái diễn; định kỳ
@s("Part 7/2024/assets/vocabulary-recurring.webp")
def _(c):
    full(c, "#eef0fb")
    [cal(c, 144 + i * 256, 250, 220, 230, {17: RED}, RED, t) for i, t in enumerate(("JAN", "FEB", "MAR"))]
    for i in range(3):
        x = 144 + i * 256
        bill(c, x, 440, 130, 0)
        c.text((x, 520), "$10", 56, color=GREEN)
    [curve(c, (180 + i * 256, 96), (366 + i * 256, 100), -60, ORANGE, 13, 36) for i in range(2)]


# staples = đồ dùng thiết yếu, mặt hàng chủ lực
@s("Part 7/2024/assets/vocabulary-staples.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e", 520)
    c.rrect(40, 90, 760, 540, WOOD, r=10, **F)
    [c.rrect(58, y0, 742, y1, "#fff6e0", r=4, **F) for y0, y1 in ((108, 302), (326, 522))]
    c.rrect(260, 20, 540, 82, RED, r=10, **F)
    c.text((400, 53), "EVERY DAY", 40, color=WHITE)
    sack(c, 130, 300, 160, "#e3cfa3", "")
    c.text((130, 250), "RICE", 34, color="#8d5a3c")
    bread(c, 270, 300, 120)
    [egg(c, 372 + i * 40, 272, 18) for i in range(3)]
    c.rrect(350, 282, 474, 302, "#b9a184", r=5, **F)
    bottle(c, 540, 300, 150, WHITE, "#8fc4ea")
    c.rrect(610, 200, 690, 300, "#e9eef8", r=8, **F)
    c.rrect(622, 184, 678, 206, BLUE, r=5, **F)
    c.text((650, 254), "SALT", 26, color=BLUE)
    pile(c, 150, 520, 9, 150, WHITE)
    c.rrect(280, 430, 360, 520, BLUE, r=8, **F)
    [(c.rrect(x - 7, 372 + d, x + 7, 450, col, r=3, **F), c.poly([(x - 7, 372 + d), (x + 7, 372 + d), (x, 352 + d)], "#f3d3a4", **F)) for x, d, col in ((300, 12, RED), (320, 0, GREEN), (340, 10, NAVY))]
    c.rrect(280, 440, 360, 520, BLUE, r=8, **F)
    books(c, 480, 520, 4, 140)
    [c.oval(x, 486, 34, 34, "#f0f3f9", **F) for x in (620, 690)]
    [(c.oval(x, 486, 12, 12, "#c5cfe2", **F)) for x in (620, 690)]


# brick-and-mortar = cửa hàng thực tế (không phải trực tuyến)
@s("Part 7/2024/assets/vocabulary-brick-and-mortar.webp")
def _(c):
    split(c, "#dff0fb", "#e9e6f5", 540)
    c.poly(rect_pts(-5, 500, 536, 605), "#d3d8e4", **F)
    bricks(c, 60, 130, 470, 500, "#c96a50", 30, 66)
    c.rrect(90, 150, 440, 216, GREEN, r=8, **F)
    c.text((265, 184), "BOOK SHOP", 50, color=WHITE)
    awning(c, 80, 450, 226, 40, ORANGE)
    window(c, 170, 370, 160, 130, "#fff3cf")
    books(c, 170, 432, 3, 110)
    door(c, 370, 500, 100, 200, "#8d5a3c", True)
    f = who(c, "ivy", 290, 592, 300, "wave", "down", "happy", look=.6, legs="walk")
    who(c, "gus", 120, 592, 300, "down", (13, 4, "grip"), "happy", look=.8, legs="walk")
    bag(c, 172, 500, 50, 60, RED, None)
    okc(c, 480, 74, 42)
    phone(c, 672, 330, 320, 0, "#eaf2fd")
    c.rrect(606, 210, 738, 250, BLUE, r=5, **F)
    c.text((672, 232), "e-SHOP", 32, color=WHITE)
    [c.rrect(608 + (i % 2) * 68, 264 + (i // 2) * 76, 668 + (i % 2) * 68, 330 + (i // 2) * 76, "#cfe0f7", r=6, **F) for i in range(4)]
    ban(c, 672, 350, 98)


# consult with = tham khảo ý kiến; hỏi ý; tư vấn với
@s("Part 7/2024/assets/vocabulary-consult-with.webp")
def _(c):
    room(c, "#e6f4f4", "#cfd9ea", 490)
    c.rrect(330, 40, 470, 190, WHITE, r=8, **F)
    c.poly(rect_pts(388, 66, 412, 164), RED, **F)
    c.poly(rect_pts(351, 103, 449, 127), RED, **F)
    behind(c, "gus", 170, 430, 340, "front", (14, 3, "open"), "worried", look=.8)
    behind(c, "fay", 630, 430, 340, (14, 3, "open"), "front", "happy", look=-.8, role="doctor")
    desk(c, 60, 430, 740, WHITE, 594, None)
    pillb(c, 400, 430, 96, ORANGE)
    thought(c, 150, 70, 220, 116, (180, 170), WHITE)
    pillb(c, 116, 104, 66, ORANGE)
    qm(c, 190, 74, 80, RED)
    say(c, 640, 72, 260, 118, (630, 160))
    okc(c, 560, 72, 28)
    c.text((676, 74), "1 a day", 40, color=NAVY)


# engagement = sự gắn kết, sự tham gia
@s("Part 7/2024/assets/vocabulary-engage.webp")
def _(c):
    full(c, "#eef0fb", "#d9d3e6", 520)
    phone(c, 400, 300, 540, 0, WHITE)
    c.rrect(290, 80, 510, 300, "#ffd98a", r=6, **F)
    burger(c, 400, 250, 150)
    heart(c, 318, 336, 20)
    c.text((418, 340), "9,842", 40, color=RED)
    for i, (n, w_) in enumerate((("ivy", 120), ("jo", 90), ("nan", 110))):
        y = 392 + i * 52
        bust(c, n, 312, y, 21, "happy", "#cfe3fb")
        c.rrect(342, y - 17, 342 + w_, y + 17, "#e6ecf8", r=14, **F)
        seg(c, 356, y, 330 + w_, y, "#9aa5c0", 6)
    for n, x, l, r_, k in (("eva", 110, "down", (15, -4, "grip"), .8), ("max", 690, (15, -4, "grip"), "down", -.8)):
        f = who(c, n, x, 594, 400, l, r_, "laugh", look=k)
        p, q = f["hands"][1 if k > 0 else 0]
        phone(c, p + (6 if k > 0 else -6), q - 22, 84, 8 if k > 0 else -8, "#eaf2fd")
    [heart(c, x, y, r) for x, y, r in ((230, 150, 28), (180, 80, 20), (250, 60, 16), (570, 90, 24), (620, 160, 18))]
    [(c.rrect(x - 36, y - 24, x + 36, y + 24, col, r=20, **F), c.poly([(x - 10, y + 20), (x + 10, y + 20), (x - 6, y + 40)], col, **F), [c.oval(x + d, y, 5, 5, WHITE, **F) for d in (-16, 0, 16)]) for x, y, col in ((90, 70, BLUE), (720, 60, GREEN))]
    [emoji(c, x, y, 24, "smile") for x, y in ((44, 190), (756, 180))]


# local attraction = điểm tham quan địa phương
@s("Part 7/2024/assets/vocabulary-local-attraction.webp")
def _(c):
    outdoor(c, 430, sun_=(720, 80), clouds=((90, 60, .8),))
    pagoda(c, 430, 450, 214)
    pin(c, 430, 94, 84, RED)
    [bush_tree(c, x, 450, h) for x, h in ((170, 150), (670, 170), (740, 130))]
    c.poly([(360, 450), (480, 450), (560, 605), (280, 605)], "#ecdcb8", **F)
    f = who(c, "eva", 90, 592, 330, "down", "up", "happy", look=.8, top=RED)
    x, y = f["hands"][1]
    seg(c, x, y + 20, x, y - 80, BROWN, 6)
    c.poly([(x, y - 80), (x + 54, y - 64), (x, y - 44)], YELLOW, **F)
    who(c, "di", 262, 592, 310, "wave", "down", "laugh", look=.3)
    who(c, "gus", 360, 592, 316, "down", "thumb", "happy", look=.3)
    f = who(c, "jo", 690, 592, 330, (13, -6, "grip"), (6, -4, "grip"), "happy", look=-.8)
    x, y = f["hands"][0]
    camera(c, x - 8, y - 14, 70, DARK, True)


# spacious = rộng rãi
@s("Part 7/2024/assets/vocabulary-spacious.webp")
def _(c):
    c.poly(rect_pts(-5, -5, 805, 605), "#fff9ec", **F)
    c.poly([(160, 110), (640, 110), (640, 400), (160, 400)], "#fdf0dc", **F)
    c.poly([(0, 0), (800, 0), (640, 110), (160, 110)], WHITE, **F)
    c.poly([(0, 600), (800, 600), (640, 400), (160, 400)], "#e3bd92", **F)
    [c.poly([(x0, 600), (x0 + 8, 600), (x1 + 4, 400), (x1, 400)], "#d3a878", **F) for x0, x1 in ((120, 232), (270, 316), (420, 400), (570, 484), (710, 560))]
    c.poly([(0, 40), (110, 130), (110, 390), (0, 520)], "#cfeefb", **F)
    [c.stroke(p, WHITE, w=9) for p in ([(0, 40), (110, 130), (110, 390), (0, 520)], [(56, 86), (56, 456)], [(0, 280), (110, 260)])]
    c.rrect(250, 150, 550, 330, "#cfeefb", r=4, **F)
    sun(c, 480, 200, 24, YELLOW, False)
    c.stroke(rr(250, 150, 550, 330, 4), WHITE, w=9, closed=True)
    [seg(c, x, 150, x, 330, WHITE, 7) for x in (350, 450)]
    sofa(c, 330, 420, 130, TEAL)
    plant(c, 610, 420, 90)
    lampf(c, 190, 420, 120)
    who(c, "ivy", 460, 470, 130, "cheer", "cheer", "laugh", look=.1)
    [leader(c, p, ORANGE, w=13, head=38) for p in ([(400, 560), (150, 560)], [(400, 560), (650, 560)])]
    [leader(c, p, ORANGE, w=11, head=32) for p in ([(700, 300), (700, 130)], [(700, 300), (700, 460)])]


# Galvanized steel panels = tấm thép mạ kẽm
@s("Part 7/2024/assets/vocabulary-galvanized.webp")
def _(c):
    outdoor(c, 470, sky="#dbe7f2", sun_=None, hills=False, clouds=((150, 70, 1.1), (330, 50, .9)))
    X0, X1, Y0, Y1 = 400, 772, 200, 510
    c.poly([(X0 - 22, Y0 + 8), ((X0 + X1) / 2, 80), (X1 + 22, Y0 + 8)], "#8b93ad", **F)
    c.poly(rect_pts(X0, Y0, X1, Y1), "#c4cedd", **F)
    for i in range(16):
        x = X0 + i * (X1 - X0) / 16
        c.poly(rect_pts(x, Y0, x + 9, Y1), "#eef3fa", **F)
        c.poly(rect_pts(x + 15, Y0, x + 21, Y1), "#a3b0c6", **F)
    [c.poly(rect_pts(X0, y, X1, y + 5), "#8b98b1", **F) for y in (Y0, 304, 407, Y1 - 5)]
    [c.oval(X0 + 12 + i * 46.5, y + 14, 3.4, 3.4, "#6d7a94", **F) for y in (Y0, 304, 407) for i in range(8)]
    c.poly([(X0 - 30, Y0 + 14), ((X0 + X1) / 2, 84), (X1 + 30, Y0 + 14), (X1 + 30, Y0 - 4), ((X0 + X1) / 2, 62), (X0 - 30, Y0 - 4)], "#6d7a94", **F)
    sparkles(c, [(470, 250), (700, 350), (560, 450)], WHITE, 24)
    f = who(c, "bo", 150, 572, 400, (14, 9, "grip"), (14, 9, "grip"), "happy", look=.5, role="worker")
    (a, b), (d, e) = f["hands"]
    W, H = d - a + 6, 170
    X, Y = (a + d) / 2, b + H / 2 - 4
    c.poly(rect_pts(X - W / 2, Y - H / 2, X + W / 2, Y + H / 2), "#c4cedd", **F)
    for i in range(7):
        x = X - W / 2 + i * W / 7
        c.poly(rect_pts(x, Y - H / 2, x + 9, Y + H / 2), "#f3f7fc", **F)
        c.poly(rect_pts(x + 14, Y - H / 2, x + 20, Y + H / 2), "#a3b0c6", **F)
    c.stroke(rr(X - W / 2, Y - H / 2, X + W / 2, Y + H / 2, 3), "#6d7a94", w=4, closed=True)
    [hand(c, p, q, 4, 90, "grip", SKIN[2]) for p, q in ((a - 2, b - 6), (d + 2, e - 6))]
    x0, y0 = 304, 128
    c.oval(x0, y0, 92, 92, WHITE, **F)
    c.poly([(x0 - 84, y0 + 34), (x0 + 84, y0 + 34), (x0 + 66, y0 + 63), (x0 + 34, y0 + 84), (x0, y0 + 91), (x0 - 34, y0 + 84), (x0 - 66, y0 + 63)], "#7d8aa5", **F)
    c.poly(rect_pts(x0 - 90, y0 + 2, x0 + 90, y0 + 36), "#cfe3f7", **F)
    c.text((x0, y0 + 19), "Zn", 28, color=NAVY)
    [c.shape([(x, y - 17), (x + 9, y + 2), (x + 6, y + 10), (x, y + 13), (x - 6, y + 10), (x - 9, y + 2)], "#5b9bd8", **F) for x, y in ((x0 - 46, y0 - 32), (x0, y0 - 54), (x0 + 46, y0 - 32))]
    [c.oval(x0 + k * 46 + j * 15, y0 - 12, 4, 4, "#5b9bd8", **F) for k in (-1, 1) for j in (-1, 1)]
    c.stroke(ellipse_pts(x0, y0, 92, 92, 40), NAVY, w=8, closed=True)
    okc(c, 744, 150, 34)


# Informative = mang tính thông tin, hữu ích về kiến thức
@s("Part 7/2024/assets/vocabulary-informative.webp")
def _(c):
    room(c, "#eaf3fb", "#dcc7a6", 500)
    c.rrect(300, 60, 776, 470, WOOD, r=12, **F)
    c.rrect(316, 76, 760, 454, WHITE, r=6, **F)
    [c.poly(rect_pts(x, 470, x + 16, 560), "#8a5a3c", **F) for x in (360, 700)]
    c.oval(378, 136, 44, 44, BLUE, **F)
    c.oval(378, 114, 7, 7, WHITE, **F)
    c.rrect(371, 128, 385, 162, WHITE, r=5, **F)
    [seg(c, 442, y, x, y, col, 9) for y, x, col in ((112, 730, NAVY), (136, 700, GREY), (160, 670, GREY))]
    mapp(c, 420, 270, 180, 120, 0, True)
    clock_(c, 590, 262, 50, 9, 0)
    [seg(c, 656, y, 740, y, GREY, 8) for y in (236, 262, 288)]
    frame(c, 400, 392, 130, 88, "#c9cfdf")
    chart(c, 500, 350, 610, 436, (.2, .45, .4, .8), GREEN, 7)
    c.oval(690, 392, 44, 44, "#e3ebf7", **F)
    pie(c, 690, 392, 44, (.45, .3, .25))
    f = who(c, "di", 168, 580, 450, "hip", (24, -9, "point"), "happy", look=.8)
    bulb(c, 168, 56, 30)


# Cyberattack = cuộc tấn công mạng
@s("Part 7/2024/assets/vocabulary-cyberattack.webp")
def _(c):
    full(c, "#232a55", "#1a2044", 470)
    r = random.Random(3)
    [c.text((30 + (i % 13) * 62, 26 + i // 13 * 44), r.choice(("0", "1", "01", "10")), 20, color="#39427a") for i in range(130)]
    desk(c, 440, 452, 780, "#59607e", 590, "#4a5170")
    X, Y = 612, 452
    c.shape([(X - 130, Y), (X - 116, Y - 100), (X - 60, Y - 150), (X, Y - 164), (X + 60, Y - 150), (X + 116, Y - 100), (X + 130, Y)], "#11142b", **F)
    c.shape([(X - 74, Y - 150), (X - 70, Y - 236), (X, Y - 306), (X + 70, Y - 236), (X + 74, Y - 150), (X, Y - 116)], "#171b38", **F)
    c.oval(X, Y - 204, 48, 60, "#05070f", **F)
    [c.oval(X + k * 19, Y - 212, 9, 6, "#ff5a4f", **F) for k in (-1, 1)]
    c.stroke([(X - 66, Y - 148), (X, Y - 118), (X + 66, Y - 148)], "#2b3263", w=6, smooth=True)
    laptop(c, X, Y + 8, 190, back=True, color="#8b93ad")
    c.oval(X, Y - 54, 15, 15, "#ff5a4f", **F)
    a, b, d, e = monitor(c, 200, 470, 300, "#ffdfdc")
    mx, my = (a + d) / 2, (b + e) / 2
    lock(c, mx, my + 4, 92, GOLD, True)
    c.stroke([(mx - 4, my - 6), (mx + 12, my + 12), (mx - 6, my + 26), (mx + 8, my + 44)], RED, w=6)
    burst(c, d - 24, b + 22, 38, "!", RED, 9, WHITE, 40)
    def bug(x, y, k, deg):
        with turn(c, x, y, deg):
            [seg(c, x + i * 13 * k, y, x + i * 13 * k + j * 5 * k, y + j * 26 * k, "#ff5a4f", 5 * k) for i in (-1, 0, 1) for j in (-1, 1)]
            c.oval(x, y, 26 * k, 16 * k, "#ff5a4f", **F)
            c.oval(x - 26 * k, y, 11 * k, 11 * k, "#c9372d", **F)
            seg(c, x - 14 * k, y, x + 24 * k, y, "#c9372d", 3)
    [bug(x, y, k, q) for x, y, k, q in ((420, 120, 1.1, -24), (408, 214, 1.25, -8), (424, 312, 1.1, 10))]
    [seg(c, x, y, x + 46, y + dy, "#ff8a80", 5) for x, y, dy in ((462, 104, -16), (456, 208, -6), (468, 318, 6))]
