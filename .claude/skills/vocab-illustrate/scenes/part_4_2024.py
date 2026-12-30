"""Cảnh vẽ cho Part 4/2024/assets (105 cảnh)."""
from common import *


# to start things off = để bắt đầu, mở đầu
@s("Part 4/2024/assets/vocabulary-to-start-things-off.webp")
def _(c):
    stage(c, spot=250, audience=8)
    board(c, 420, 120, 680, 400)
    for i in range(4):
        y = 165 + i * 62
        c.oval(462, y, 24, 24, RED if i == 0 else "#dfe5f2", **F)
        c.text((462, y), str(i + 1), 28, color=WHITE if i == 0 else "#aab4cc")
        seg(c, 506, y, 650 - i * 14, y, NAVY if i == 0 else "#dfe5f2", 12)
    f = who(c, "ivy", 250, 530, 370, "wave", (6, 9, "grip"), "happy")
    x, y = f["hands"][1]
    mic(c, x - 6, y - 16, 74, -12)


# come across = tình cờ gặp, bắt gặp
@s("Part 4/2024/assets/vocabulary-come-across.webp")
def _(c):
    blob(c)
    ground(c, 400, 565, 330)
    box(c, 560, 560, 230, 150, open_=True)
    for x, y, a, col in ((500, 402, -14, BLUE), (610, 398, 10, GREEN)):
        c.rrect(x - 36, y - 36, x + 36, y + 20, col, r=6, angle=a, **F)
    f = who(c, "eva", 290, 560, 480, (17, -6, "grip"), (20, -7, "grip"), "surprised", legs="kneel")
    x, y = f["hands"][1]
    with turn(c, x + 40, y - 34, 8):
        c.rrect(x - 22, y - 100, x + 102, y + 32, GOLD, r=5, **F)
        c.poly(rect_pts(x - 10, y - 88, x + 90, y + 20), "#ead9b8", **F)
    bust(c, "an", x + 22, y - 32, 30, "smile", "#d8c39a")
    bust(c, "di", x + 66, y - 26, 28, "happy", "#d8c39a")
    marks(c, x + 40, y - 40, -90, 84, 116, n=5, spread=30, color=ORANGE, w=5)


# momentarily = trong giây lát, ngay sau đây
@s("Part 4/2024/assets/vocabulary-momentarily.webp")
def _(c):
    blob(c)
    clock_(c, 640, 130, 74, 10, 2)
    c.poly([(640, 130)] + ellipse_pts(640, 130, 60, 60, 8, -90, -52), ORANGE, **F)
    ground(c, 150, 572, 100)
    who(c, "gus", 150, 566, 400, "hip", "down", look=.9)
    luggage(c, 262, 566, 130, TEAL)
    f = behind(c, "cy", 540, 400, 420, "finger", "phone", "smile", look=-.8, jacket=NAVY, top="#f3f6fc")
    x, y = f["hands"][1]
    phone(c, x + 6, y - 14, 64, 8)
    desk(c, 330, 400, 760)
    bell(c, 420, 378, 22)
    sheet(c, 690, 392, 70, 16, lines=0)


# take up = bắt đầu (sở thích); chiếm (chỗ, thời gian)
@s("Part 4/2024/assets/vocabulary-take-up.webp")
def _(c):
    blob(c, "#fdf0dc")
    ground(c, 400, 570, 320)
    strum(c, "bo", 330, 566, 450, "happy", "#b5652f", k=.62)
    tag(c, 440, 150, "NEW", RED, 24, 20)
    seg(c, 660, 566, 660, 330, DARK, 8)
    seg(c, 620, 566, 660, 520, DARK, 7)
    seg(c, 700, 566, 660, 520, DARK, 7)
    book(c, 660, 280, 150, 170, TEAL, title=False)
    c.text((668, 250), "LESSON", 24, color=WHITE)
    c.text((668, 300), "1", 60, color=YELLOW)
    note(c, 150, 200, 60, PURPLE)
    note(c, 214, 140, 44, ORANGE)
    note(c, 540, 130, 40, TEAL)


# be sorry to see = tiếc khi thấy, buồn khi thấy
@s("Part 4/2024/assets/vocabulary-be-sorry-to-see.webp")
def _(c):
    blob(c)
    ground(c, 400, 570, 350)
    for i, ch in enumerate("GOODBYE"):
        x = 190 + i * 70
        c.poly([(x - 32, 60), (x + 32, 60), (x + 32, 112), (x, 134), (x - 32, 112)], (RED, YELLOW, BLUE, GREEN)[i % 4], **F)
        c.text((x, 88), ch, 36, color=WHITE)
    c.line([(140, 62), (400, 56), (660, 62)], NAVY, w=4)
    who(c, "di", 120, 560, 370, "down", "wave", "cry", look=.8)
    who(c, "bo", 250, 566, 390, "chest", "down", "sad", look=.8)
    who(c, "cy", 370, 560, 360, "down", "wave", "sad", look=.8)
    f = who(c, "leo", 610, 566, 400, (12, 17, "grip"), (12, 17, "grip"), "smile", look=-.7, after_torso=lambda f: (plant(c, 640, 400, 100), box(c, 610, 450, 150, 96)))
    luggage(c, 730, 566, 150, RED)


# retrieve = lấy lại, tìm lại
@s("Part 4/2024/assets/vocabulary-retrieve.webp")
def _(c):
    blob(c)
    shelf(c, 430, 150, 770, 400, 2, items="goods")
    c.rrect(440, 70, 760, 130, NAVY, r=10, **F)
    c.text((600, 100), "LOST & FOUND", 36, color=WHITE)
    behind(c, "gus", 610, 420, 380, (24, 6, "open"), "down", "smile", top=TEAL, look=-.8)
    desk(c, 440, 420, 780)
    ground(c, 220, 572, 150)
    def bagp(f):
        c.stroke(ellipse_pts(240, 330, 36, 40, 20, 180, 360), "#a83a4c", w=9)
        c.rrect(170, 326, 312, 436, RED, r=16, **F)
        c.rrect(170, 326, 312, 366, "#a83a4c", r=14, **F)
        c.oval(241, 368, 9, 9, GOLD, **F)
    who(c, "kim", 220, 566, 440, (3, 20, "open", 20), (7, 19, "open", 170), "love", top=YELLOW, after_torso=bagp)
    sparkles(c, [(340, 290), (110, 300), (360, 350)])


# reassurance = sự trấn an, lời trấn an
@s("Part 4/2024/assets/vocabulary-reassurance.webp")
def _(c):
    blob(c, "#fdeee0")
    sofa(c, 400, 570, 620, TEAL)
    who(c, "jo", 270, 575, 470, "chin", (5, 18, "fist"), "worried", legs="sit", look=.8)
    f = who(c, "nan", 500, 575, 460, (27, -1, "open"), (6, 20, "open", 170), "smile", legs="sit", look=-.8)
    say(c, 620, 90, 240, 110, (540, 190))
    heart(c, 560, 92, 26)
    tick(c, 640, 92, 56)
    for k in range(3):
        c.stroke([(190 + 20 * math.cos(t * .7 + k) * (1 + k * .5), 110 + 12 * math.sin(t * .9 + k) * (1 + k * .5)) for t in range(12)], "#9aa5c0", w=5, smooth=True)


# argue = tranh luận, lập luận
@s("Part 4/2024/assets/vocabulary-argue.webp")
def _(c):
    blob(c, "#fde4df")
    ground(c, 210, 572, 130)
    ground(c, 590, 572, 130)
    who(c, "max", 200, 566, 400, "hip", "point", "shout", look=.9, top=RED)
    who(c, "cy", 600, 566, 390, "point", "shrug", "shout", look=-.9)
    bolt(c, 400, 250, 160)
    say(c, 150, 70, 200, 90, (210, 120), "NO!!", RED, 40, WHITE, RED)
    say(c, 640, 70, 200, 90, (590, 130), "YES!!", BLUE, 40, WHITE, BLUE)


# polishing furniture = đánh bóng đồ nội thất
@s("Part 4/2024/assets/vocabulary-polishing-furniture.webp")
def _(c):
    room(c, "#e4f1ee", "#e3bd92", 500)
    frame(c, 560, 120, 130, 100)
    c.rrect(340, 260, 760, 530, "#a8683a", r=12, **F)
    c.rrect(326, 244, 774, 274, "#c98a4e", r=10, **F)
    for i in range(2):
        for j in range(2):
            c.rrect(364 + j * 196, 290 + i * 116, 544 + j * 196, 394 + i * 116, "#b97a42", r=8, **F)
            c.oval(454 + j * 196, 342 + i * 116, 10, 10, GOLD, **F)
    for x in (370, 730):
        c.poly(rect_pts(x - 10, 530, x + 10, 560), "#7d4c26", **F)
    c.poly([(560, 244), (620, 244), (600, 274), (540, 274)], "#f3d9b0", **F)
    c.poly([(640, 244), (660, 244), (640, 274), (620, 274)], "#f3d9b0", **F)
    f = who(c, "fay", 210, 575, 460, (12, 16, "grip"), (26, 9, "open", 10), "smile", role="cleaner", apron=RED)
    x, y = f["hands"][1]
    c.shape([(x - 26, y - 12), (x + 40, y - 16), (x + 50, y + 16), (x - 20, y + 18)], YELLOW, **F)
    x, y = f["hands"][0]
    c.rrect(x - 20, y - 24, x + 16, y + 52, BLUE, r=8, **F)
    c.poly(rect_pts(x - 10, y - 44, x + 6, y - 22), WHITE, **F)
    c.rrect(x - 30, y - 54, x + 8, y - 38, RED, r=4, **F)
    sparkles(c, [(420, 200), (700, 200), (500, 170)], ORANGE, 24)


# alternate parking sites = bãi đậu xe thay thế
@s("Part 4/2024/assets/vocabulary-alternate-parking-sites.webp")
def _(c):
    full(c, "#e9f0fa")
    c.poly(rect_pts(40, 60, 370, 300), "#8b93ad", **F)
    c.poly(rect_pts(430, 330, 770, 560), "#8b93ad", **F)
    for x0, y0 in ((40, 60), (430, 330)):
        for i in range(1, 3):
            seg(c, x0 + i * 110, y0 + 16, x0 + i * 110, y0 + 130, WHITE, 6)
    for i, col in enumerate((RED, BLUE, GREEN)):
        c.rrect(62 + i * 110, 84, 124 + i * 110, 196, col, r=20, **F)
        c.rrect(72 + i * 110, 112, 114 + i * 110, 140, GLASS, r=6, **F)
    c.rrect(452, 354, 514, 466, YELLOW, r=20, **F)
    c.rrect(462, 382, 504, 410, GLASS, r=6, **F)
    barrier(c, 60, 350, 226, 34)
    c.rrect(130, 10, 280, 56, RED, r=8, **F)
    c.text((205, 34), "FULL", 34, color=WHITE)
    for x, y, col in ((400, 90, "#aab4cc"), (690, 250, BLUE)):
        c.rrect(x - 38, y - 40, x + 38, y + 40, col, r=12, **F)
        c.text((x, y), "P", 60, color=WHITE)
        seg(c, x, y + 40, x, y + 78, STEEL, 8)
    leader(c, [(300, 400), (400, 380), (480, 250), (590, 250), (625, 300)], GREEN, w=14, head=40)
    ground(c, 170, 582, 110)
    who(c, "leo", 170, 576, 280, "down", "point", "smile", role="worker", hat_="cap")
    okc(c, 600, 430, 40)


# Not at all = không có gì (đáp lại lời cảm ơn)
@s("Part 4/2024/assets/vocabulary-not-at-all.webp")
def _(c):
    blob(c, "#e9f6ee")
    ground(c, 400, 570, 320)
    who(c, "pop", 220, 566, 430, "down", "chest", "happy", look=.8)
    say(c, 170, 74, 230, 88, (220, 140), "Thank you!", size=34)
    who(c, "kim", 560, 566, 430, "wave", "down", "laugh", look=-.8, top=ORANGE)
    bag(c, 390, 566, 100, 120, GREEN)
    bag(c, 300, 566, 80, 100, BLUE)
    say(c, 640, 74, 200, 100, (580, 140))
    heart(c, 610, 76, 26)
    c.text((672, 74), ":)", 44, color=ORANGE)


# invent = phát minh
@s("Part 4/2024/assets/vocabulary-invent.webp")
def _(c):
    blob(c, "#fff3d6")
    f = behind(c, "gus", 230, 400, 480, "up", (22, 6, "grip"), "laugh", role="doctor", steth=None, style="curly")
    desk(c, 60, 400, 750)
    c.rrect(440, 270, 680, 392, TEAL, r=18, **F)
    c.oval(500, 330, 36, 36, WHITE, **F)
    cog(c, 500, 330, 34, ORANGE)
    c.rrect(560, 296, 656, 330, DARK, r=6, **F)
    c.stroke([(566, 314), (582, 314), (592, 302), (606, 326), (616, 314), (650, 314)], GREEN, w=4)
    for i, col in enumerate((RED, YELLOW, GREEN)):
        c.oval(572 + i * 34, 358, 11, 11, col, **F)
    c.stroke([(560, 270), (560, 220), (610, 190)], STEEL, w=8, smooth=True)
    bulb(c, 620, 130, 46)
    wrench(c, 350, 384, 80, -10)
    marks(c, 560, 250, 180, 150, 180, n=2, color=ORANGE)


# were handed = được phát, được trao tay
@s("Part 4/2024/assets/vocabulary-were-handed.webp")
def _(c):
    blob(c)
    ground(c, 400, 570, 360)
    door(c, 90, 566, 130, 330, TEAL, open_=True)
    f = who(c, "ivy", 230, 566, 400, (10, 17, "grip"), "give", "happy", look=.8, lanyard=BLUE)
    x, y = f["hands"][0]
    pile(c, x, y + 10, 5, 70)
    x, y = f["hands"][1]
    who(c, "jo", 450, 566, 410, "take", "down", "smile", look=-.8)
    with turn(c, x + 14, y - 20, 8):
        c.rrect(x - 20, y - 66, x + 52, y + 24, RED, r=4, **F)
        c.poly(rect_pts(x - 10, y - 30, x + 42, y + 14), "#fff4ee", **F)
        seg(c, x - 8, y - 48, x + 36, y - 48, WHITE, 7)
    for n, px, col in (("nan", 590, BLUE), ("bo", 710, GREEN)):
        g = who(c, n, px, 566, 380, (3, 12, "grip"), "down", "smile", look=-.8)
        a, b = g["hands"][0]
        c.rrect(a - 26, b - 50, a + 26, b + 14, col, r=4, **F)
        seg(c, a - 14, b - 34, a + 14, b - 34, WHITE, 6)


# at the back of the room = ở phía sau phòng
@s("Part 4/2024/assets/vocabulary-at-the-back-of-the-room.webp")
def _(c):
    full(c, "#efe6f7", "#d9c7e8", 220)
    board(c, 270, 30, 530, 160)
    bars(c, 330, 140, (30, 60, 90), 34, 16, (BLUE, ORANGE, GREEN))
    who(c, "hal", 600, 230, 170, "point", "down", "smile", look=-.9)
    crowd(c, 280, 9, 50, 3, 170, 630)
    crowd(c, 380, 8, 74, 5, 110, 690)
    c.poly(rect_pts(-5, 470, 805, 605), "#fff0b8", **F)
    for i in range(6):
        if i != 3:
            c.rrect(50 + i * 126, 500, 130 + i * 126, 605, RED, r=14, **F)
    c.rrect(428, 500, 508, 605, RED, r=14, **F)
    crowd(c, 590, 1, 116, 2, 404, 532, colors=(TEAL,))
    leader(c, [(690, 440), (600, 440), (540, 500)], RED, w=12, head=34)


# audit procedure = quy trình kiểm toán
@s("Part 4/2024/assets/vocabulary-audit-procedure.webp")
def _(c):
    blob(c)
    for i in range(4):
        x = 330 + i * 125
        if i < 3:
            seg(c, x, 120, x + 125, 120, GREEN if i < 2 else GREY, 9)
        c.oval(x, 120, 40, 40, GREEN if i < 3 else "#dfe5f2", **F)
        c.text((x, 120), str(i + 1), 42, color=WHITE if i < 3 else "#aab4cc")
    f = behind(c, "gus", 160, 430, 470, "front", (20, 12, "grip"), "think", role="suit")
    desk(c, 40, 430, 770)
    openbook(c, 500, 340, 330, NAVY, n=5)
    ring(c, 580, 332, 66, 30)
    mag(c, 400, 330, 66, 150)
    c.text((400, 330), "$", 60, color=NAVY)
    books(c, 710, 430, 4, 90)


# excerpt = đoạn trích
@s("Part 4/2024/assets/vocabulary-excerpt.webp")
def _(c):
    blob(c, "#fdf0dc")
    openbook(c, 290, 330, 480, PURPLE, n=7)
    c.poly(rect_pts(320, 250, 500, 340), "#ffe27a", **F)
    for i in range(3):
        seg(c, 338, 270 + i * 26, 482 - (i == 2) * 60, 270 + i * 26, NAVY, 7)
    for k in range(9):
        seg(c, 316 + k * 22, 244, 327 + k * 22, 244, RED, 4)
        seg(c, 316 + k * 22, 346, 327 + k * 22, 346, RED, 4)
    curve(c, (500, 240), (640, 160), -70, RED, 8, 26)
    box_(c, 560, 190, 780, 400, "#fff8dc", 12, GOLD, 5)
    c.text((606, 250), "“", 90, color=ORANGE)
    c.text((736, 384), "”", 90, color=ORANGE)
    for i in range(3):
        seg(c, 596, 270 + i * 34, 744 - (i == 2) * 60, 270 + i * 34, NAVY, 9)
    for sg in (-1, 1):
        c.stroke(ellipse_pts(560 + sg * 22, 520, 20, 20), RED, w=9, closed=True)
        c.poly([(560 - sg * 4, 500), (560 + sg * 4, 500), (560 - sg * 38, 420), (560 - sg * 46, 432)], STEEL, **F)


# I'll keep you posted = tôi sẽ cập nhật thông tin cho bạn sau
@s("Part 4/2024/assets/vocabulary-ill-keep-you-posted.webp")
def _(c):
    split(c, "#e4eefb", "#fdeedd")
    ground(c, 180, 572, 110)
    ground(c, 620, 572, 110)
    f = who(c, "an", 180, 566, 440, "down", (3, 5, "grip"), "smile", look=.8)
    x, y = f["hands"][1]
    phone(c, x + 2, y - 26, 84, -8)
    f = who(c, "eva", 620, 566, 430, (3, 5, "grip"), "down", "happy", look=-.8)
    x, y = f["hands"][0]
    phone(c, x - 2, y - 26, 84, 8)
    for i, (y, t) in enumerate(((90, "Mon"), (190, "Wed"), (290, "Fri"))):
        c.rrect(300, y - 38, 510, y + 38, (GREEN, BLUE, ORANGE)[i], r=22, **F)
        c.text((360, y), t, 30, color=WHITE)
        tick(c, 450, y, 34, WHITE)
        leader(c, [(516, y), (548, y + 6)], (GREEN, BLUE, ORANGE)[i], w=8, head=22)


# stay informed of = cập nhật thông tin về, theo dõi tin tức về
@s("Part 4/2024/assets/vocabulary-stay-informed-of.webp")
def _(c):
    blob(c)
    ground(c, 400, 572, 260)
    chair(c, 400, 566, 170, BLUE)
    f = who(c, "nan", 400, 566, 480, (4, 13, "grip"), (4, 13, "grip"), "smile", legs="sit", look=.1)
    x, y = 400, 372
    c.poly([(x - 150, y - 84), (x, y - 66), (x + 150, y - 84), (x + 150, y + 74), (x, y + 92), (x - 150, y + 74)], "#f6f1e4", **F)
    c.line([(x, y - 66), (x, y + 92)], "#c9bfa8", w=3, smooth=False)
    c.text((x - 76, y - 48), "NEWS", 32, color=NAVY)
    c.rrect(x + 24, y - 54, x + 130, y + 6, "#a9cbe8", r=3, **F)
    for i in range(3):
        seg(c, x - 130, y - 14 + i * 24, x - 26, y - 6 + i * 24, GREY, 6)
        seg(c, x + 26, y + 26 + i * 18, x + 130, y + 18 + i * 18, GREY, 6)
    for px, py in ((110, 150), (690, 150), (120, 420), (690, 420)):
        badge(c, px, py, 72, "#ffffff", BLUE)
    tv(c, 110, 190, 84)
    bell(c, 690, 150, 34)
    c.oval(714, 124, 13, 13, RED, **F)
    phone(c, 120, 420, 90)
    wifi(c, 690, 446, 60)


# retain = giữ lại, duy trì
@s("Part 4/2024/assets/vocabulary-retain.webp")
def _(c):
    blob(c)
    ground(c, 400, 572, 350)
    door(c, 730, 566, 100, 280, "#8b93ad", sign="EXIT")
    f = who(c, "hal", 130, 566, 440, "hip", (21, 1, "grip"), "happy", look=.8)
    magnet(c, 270, 256, 110, 0)
    for i in range(3):
        c.stroke(ellipse_pts(360 + i * 20, 256, 14, 40 + i * 12, 16, -60, 60), YELLOW, w=6)
    for n, x, h, l, r, fc in (("cy", 440, 390, "take", "down", "happy"), ("bo", 545, 400, "take", "wave", "laugh"), ("di", 640, 380, "take", "down", "happy")):
        who(c, n, x, 566, h, l, r, fc, look=-.9, legs="walk")
    for x in (440, 545, 640):
        star(c, x, 130, 22)


# ultimately = cuối cùng, xét cho cùng
@s("Part 4/2024/assets/vocabulary-ultimately.webp")
def _(c):
    full(c, "#e9f0fa")
    pts = [(70, 540), (260, 540), (260, 420), (90, 420), (90, 290), (330, 290), (330, 440), (460, 440), (460, 200), (230, 200), (230, 90), (590, 90), (590, 300)]
    c.stroke(pts, "#c3cfe6", w=64)
    c.stroke(pts, WHITE, w=50)
    leader(c, pts[:-1] + [(590, 280)], RED, w=8, head=30, dashed=False)
    for x, y in ((260, 480), (90, 350), (400, 440), (460, 320), (230, 150)):
        noc(c, x, y, 20)
    c.oval(640, 440, 160, 150, "#d5efdd", **F)
    ground(c, 650, 566, 120)
    flag(c, 712, 560, 300, GREEN, 1, 78)
    who(c, "jo", 628, 560, 290, "cheer", "cheer", "laugh")


# elaborate = trình bày chi tiết hơn
@s("Part 4/2024/assets/vocabulary-elaborate.webp")
def _(c):
    blob(c)
    ground(c, 150, 572, 120)
    who(c, "cy", 150, 566, 440, "hip", "point", "smile", role="lady")
    c.rrect(290, 250, 400, 340, YELLOW, r=14, **F)
    c.text((345, 295), "PLAN", 32, color=NAVY)
    for y in (110, 295, 480):
        c.poly([(400, 285), (400, 305), (500, y + 60), (500, y - 60)], "#fdeec0", **F)
    for i, y in enumerate((110, 295, 480)):
        box_(c, 500, y - 76, 770, y + 76, WHITE, 14)
    for i in range(4):
        c.rrect(524 + i * 30, 60, 546 + i * 30, 82, (RED, BLUE, GREEN, ORANGE)[i], r=4, **F)
    for i in range(3):
        seg(c, 524, 104 + i * 24, 740 - i * 36, 104 + i * 24, GREY, 8)
    bars(c, 530, 350, (34, 62, 48, 90), 28, 14, (BLUE,))
    c.text((720, 295), "$", 56, color=GREEN)
    for i in range(3):
        c.oval(552 + i * 82, 480, 28, 28, (TEAL, ORANGE, PURPLE)[i], **F)
        c.text((552 + i * 82, 480), str(i + 1), 30, color=WHITE)


# economical = tiết kiệm, có hiệu quả về chi phí
@s("Part 4/2024/assets/vocabulary-economical.webp")
def _(c):
    full(c, "#e3f1fb")
    city(c, 420, "#cfdcf0")
    road(c, 420)
    bus(c, 260, 500, 400, GREEN)
    tag(c, 250, 150, "$2", GREEN, 60)
    okc(c, 390, 150, 34)
    taxi(c, 630, 580, 260)
    tag(c, 640, 330, "$25", RED, 50)
    pig(c, 420, 590, 130)
    coin(c, 416, 480, 24)


# grateful = biết ơn
@s("Part 4/2024/assets/vocabulary-grateful.webp")
def _(c):
    outdoor(c, 430)
    house(c, 640, 460, 230)
    f = who(c, "jo", 480, 570, 420, (12, 21, "grip"), (12, 21, "grip"), "smile", look=-.8)
    for x, y in f["hands"]:
        bag(c, x, y + 96, 80, 84, BLUE if x < 480 else ORANGE)
    who(c, "nan", 230, 570, 400, "pray", "pray", "happy", look=.9)
    for x, y, r in ((330, 150, 30), (380, 100, 20), (290, 90, 18)):
        heart(c, x, y, r)
    c.text((130, 110), "Thanks!", 40, color=NAVY)


# sluggish = chậm chạp, trì trệ
@s("Part 4/2024/assets/vocabulary-sluggish.webp")
def _(c):
    blob(c, "#eceff6")
    behind(c, "leo", 200, 410, 460, "cheek", "front", "tired", look=.9)
    desk(c, 60, 410, 760)
    r = monitor(c, 610, 410, 270)
    X, Y = 610, 284
    for k in range(10):
        a = math.radians(k * 36)
        seg(c, X + 26 * math.cos(a), Y - 10 + 26 * math.sin(a), X + 46 * math.cos(a), Y - 10 + 46 * math.sin(a), mix(BLUE, WHITE, .9 - k * .09), 9)
    progress(c, 520, 346, 700, .12, 14)
    snail(c, 400, 412, 170)
    zzz(c, 310, 130, 34)


# anyway = dù sao thì
@s("Part 4/2024/assets/vocabulary-anyway.webp")
def _(c):
    full(c, "#aebfd8", "#8dba8a", 440)
    mountain(c, 620, 440, 380, 300, "#7a8fb8")
    for x, y, k in ((150, 80, 1.5), (400, 60, 1.6), (650, 80, 1.4)):
        cloud(c, x, y, k, "#74829f")
    c.shape([(330, 620), (420, 520), (560, 470), (600, 440), (620, 440), (610, 480), (520, 540), (500, 620)], "#d8c39a", **F)
    rain(c, 20, 790, 130, 560, 44, "#dcebfa")
    for n, x, h, col in (("max", 180, 420, YELLOW), ("kim", 340, 400, RED)):
        f = who(c, n, x, 580, h, "hip", "point" if n == "max" else "up", "laugh", look=.8, legs="walk", top=col, vest=None)
        hat(c, f, "straw") if n == "max" else hat(c, f, "cap", RED)


# I could grant those requests = tôi có thể chấp thuận những yêu cầu đó
@s("Part 4/2024/assets/vocabulary-grant-those-requests.webp")
def _(c):
    blob(c)
    ground(c, 160, 572, 110)
    who(c, "eva", 160, 566, 430, "pray", "pray", "happy", look=.9)
    behind(c, "hal", 590, 400, 460, (20, 14, "grip"), "thumb", "smile", look=-.7, hair="grey")
    desk(c, 320, 400, 780)
    for x, y, a in ((400, 330, -8), (490, 344, 6)):
        sheet(c, x, y, 100, 124, a, lines=4)
    stampmark(c, 440, 330, "OK", GREEN, -12, 44)
    say(c, 330, 90, 250, 100, (560, 170))
    tick(c, 270, 92, 40)
    tick(c, 330, 92, 40)
    tick(c, 390, 92, 40)


# profitable = có lợi nhuận
@s("Part 4/2024/assets/vocabulary-profitable.webp")
def _(c):
    blob(c, "#e9f6ee")
    ground(c, 400, 572, 350)
    shop(c, 230, 566, 330, 330, "#fbe3bd", "SHOP", GREEN, goods=lambda a, b, e, d: [c.rrect(a + 14 + i * 40, d - 60, a + 46 + i * 40, d - 8, (RED, BLUE, YELLOW, PURPLE)[i], r=6, **F) for i in range(4)])
    for i, n in enumerate((3, 6, 9, 13)):
        coins(c, 470 + i * 78, 566, n, 34)
    leader(c, [(440, 470), (540, 400), (640, 320), (740, 200)], GREEN, w=13, head=38)
    for x, y, a in ((420, 120, -20), (560, 90, 14), (680, 90, -8)):
        bill(c, x, y, 110, a)


# right outside = ngay bên ngoài
@s("Part 4/2024/assets/vocabulary-right-outside.webp")
def _(c):
    outdoor(c, 470, clouds=((620, 90, .9),), sun_=None)
    tower(c, 250, 480, 380, 430, "#b9cdea", 5, 3, door_=False)
    c.rrect(200, 330, 330, 480, NAVY, r=6, **F)
    c.poly(rect_pts(210, 340, 320, 480), "#ffe9b8", **F)
    awning(c, 186, 344, 312, 34, RED)
    road(c, 500)
    who(c, "cy", 264, 500, 210, "down", "wave", "happy")
    car(c, 480, 540, 330, RED)
    pin(c, 480, 392, 100, BLUE)
    curve(c, (296, 270), (436, 330), -50, ORANGE, 12, 34)


# rideshare = đi xe chung, dịch vụ đi chung xe
@s("Part 4/2024/assets/vocabulary-rideshare.webp")
def _(c):
    full(c, "#e3f1fb")
    city(c, 400, "#cfdcf0", 7)
    road(c, 440)
    car(c, 560, 560, 380, BLUE)
    bust(c, "max", 612, 446, 27, "smile", GLASS)
    bust(c, "di", 510, 446, 27, "happy", GLASS)
    f = who(c, "fay", 170, 575, 400, "wave", (15, -5, "grip"), "happy")
    x, y = f["hands"][1]
    phone(c, x + 1, y - 13, 64, 10, "#dff0d3")
    regrip(c, f, 1)
    luggage(c, 290, 575, 150, ORANGE)
    phone(c, 600, 175, 300, 0, "#dff0d3")
    with turn(c, 600, 175, 0):
        c.stroke([(545, 100), (600, 150), (590, 220), (650, 260)], WHITE, w=20)
        leader(c, [(560, 250), (590, 190), (630, 110)], BLUE, w=7, head=2, dashed=True)
        pin(c, 632, 114, 60)
        c.rrect(552, 238, 584, 256, BLUE, r=6, **F)
    curve(c, (300, 222), (500, 176), -50, ORANGE, 6, 20, True)


# wander to = lang thang đến, lan man đến
@s("Part 4/2024/assets/vocabulary-wander-to.webp")
def _(c):
    blob(c)
    thought(c, 560, 170, 400, 280, (330, 250))
    house(c, 540, 260, 170)
    bush_tree(c, 660, 262, 110)
    sun(c, 450, 110, 22)
    bird(c, 640, 110, 14)
    c.poly(rect_pts(430, 258, 690, 266), GREEN, **F)
    behind(c, "an", 240, 440, 460, "cheek", "front", "smile", look=.8)
    desk(c, 50, 440, 760)
    laptop(c, 560, 440, 200)
    pile(c, 400, 440, 4, 100)
    sheet(c, 100, 430, 60, 14, lines=0)


# nuanced = tinh tế, có nhiều sắc thái
@s("Part 4/2024/assets/vocabulary-nuanced.webp")
def _(c):
    blob(c)
    ground(c, 660, 572, 110)
    for i in range(8):
        c.rrect(40 + i * 62, 90, 104 + i * 62, 330, mix("#241f4d", "#dfe6fb", i / 7), r=4, **F)
    for i in range(5):
        c.rrect(130 + i * 52, 380, 182 + i * 52, 500, mix("#e8574d", "#f7a08f", i / 4), r=4, **F)
    who(c, "gus", 660, 566, 440, (22, -10, "grip"), "chin", "think", look=-.9, role="artist")
    mag(c, 420, 200, 96, 24, .25)


# weight-loss = giảm cân
@s("Part 4/2024/assets/vocabulary-weight-loss.webp")
def _(c):
    blob(c, "#e9f6ee")
    ground(c, 270, 572, 170)
    c.rrect(170, 540, 370, 572, STEEL, r=10, **F)
    c.oval(270, 552, 24, 10, WHITE, **F)
    who(c, "bo", 270, 545, 450, (12, 24, "grip"), (12, 24, "grip"), "laugh", top=TEAL)
    c.poly([(196, 336), (344, 336), (350, 530), (286, 530), (270, 410), (254, 530), (190, 530)], BLUE, **F)
    c.poly(rect_pts(196, 332, 344, 350), tint(BLUE, .25), **F)
    c.poly(rect_pts(232, 326, 308, 340), "#7fa9e6", **F)
    chart(c, 480, 160, 740, 420, (.9, .7, .55, .3, .14), GREEN, 10, arrow=True)
    c.text((560, 128), "80 kg", 38, color="#aab4cc")
    c.text((690, 460), "65 kg", 44, color=GREEN)
    apple(c, 520, 520, 34, RED)
    bottle(c, 610, 566, 110, BLUE)


# sore = đau, nhức
@s("Part 4/2024/assets/vocabulary-sore.webp")
def _(c):
    blob(c, "#fdeee0")
    ground(c, 400, 572, 300)
    f = who(c, "leo", 380, 566, 470, "head", (0, 22, "open", 170), "pain", bottom=DARK, sleeves="short", lean=-3)
    for x, y in ((345, 460), (424, 385), (330, 245)):
        for r in (34, 24):
            ring(c, x, y, r, r, RED if r == 24 else "#f6a9a2", 6)
        c.oval(x, y, 10, 10, RED, **F)
    for x in (560, 720):
        c.rrect(x - 26, 490, x + 26, 570, NAVY, r=10, **F)
        c.rrect(x - 40 if x < 600 else x + 14, 506, x - 14 if x < 600 else x + 40, 556, NAVY, r=8, **F)
    c.poly(rect_pts(584, 522, 698, 540), STEEL, **F)
    drops(c, f)
    bolt(c, 200, 330, 70, RED)
    bolt(c, 540, 270, 60, RED)


# debrief = báo cáo, hỏi tình hình sau nhiệm vụ
@s("Part 4/2024/assets/vocabulary-debrief.webp")
def _(c):
    full(c, "#e6ecdf")
    board(c, 60, 50, 420, 250, "#f3efd9", BROWN)
    c.stroke([(90, 220), (160, 150), (240, 180), (330, 90)], RED, w=7, smooth=True)
    flag(c, 336, 96, 60, GREEN)
    c.oval(90, 220, 10, 10, NAVY, **F)
    okc(c, 385, 215, 24)
    for n, x in (("jo", 480), ("max", 600), ("eva", 720)):
        hat(c, behind(c, n, x, 420, 380, "front", "front", ("smile", "tired", "smile")[(x - 480) // 120], look=-.8, top="#6f8f62"), "hard", "#55724a")
    f = behind(c, "hal", 190, 420, 440, (6, 17, "grip"), (18, 8, "point"), "smile", look=.9, top="#4c6343", jacket=None, tie=None, hair="grey")
    desk(c, 30, 420, 780, "#a98b5d")
    clipb(c, 300, 392, 90, 60, 0, 2)
    mug(c, 540, 420, 44, "#55724a")
    mug(c, 660, 420, 44, "#55724a")


# conception = ý tưởng ban đầu; sự hình thành
@s("Part 4/2024/assets/vocabulary-conception.webp")
def _(c):
    blob(c, "#fff3d6")
    f = behind(c, "di", 210, 440, 500, "chin", (25.4, 3, "grip", 10), "surprised", look=.8)
    bulb(c, 330, 100, 52)
    desk(c, 40, 440, 770)
    sheet(c, 480, 372, 210, 150, -4, lines=0)
    P = lambda a, b: (480 + a, 372 + b)
    c.stroke([P(-60, 50), P(-60, -10), P(0, -52), P(60, -10), P(60, 50), P(-60, 50)], NAVY, w=5)
    c.stroke([P(-14, 50), P(-14, 14), P(14, 14), P(14, 50)], NAVY, w=4)
    c.stroke([P(-72, -4), P(0, -54), P(72, -4)], NAVY, w=4)
    pen(c, 420, 350, 112, -120, ORANGE, True)
    regrip(c, f, 1)
    leader(c, [(556, 284), (564, 232), (594, 200)], "#aab4cc", w=7, head=22, dashed=True)
    with zoom(c, 690, 210, 1):
        house(c, 690, 230, 170, "#f3ead8", "#e9a49d")


# misconception = quan niệm sai lầm
@s("Part 4/2024/assets/vocabulary-misconception.webp")
def _(c):
    outdoor(c, 430, sun_=None)
    ground(c, 200, 572, 100, "#8cc084")
    f = who(c, "an", 190, 566, 420, "shrug", "cheek", "surprised", look=.9, lean=-4)
    drops(c, f, -1)
    thought(c, 420, 130, 320, 210, (250, 170))
    c.shape([(360, 200), (350, 120), (400, 60), (470, 90), (460, 150), (430, 200)], "#5a3a78", **F)
    c.oval(392, 110, 9, 12, RED, **F)
    c.oval(436, 112, 9, 12, RED, **F)
    c.poly([(384, 150), (400, 176), (410, 152), (424, 178), (436, 150)], WHITE, **F)
    noc(c, 548, 200, 46)
    c.stroke([(700, 540), (560, 550), (480, 520), (560, 490), (680, 500), (720, 450), (650, 400), (600, 420)], GREEN, w=36, smooth=True)
    c.oval(590, 400, 40, 32, GREEN, **F)
    for a in (574, 604):
        c.oval(a, 392, 5, 7, DARK, **F)
    c.stroke([(572, 410), (588, 420), (606, 410)], DARK, w=4, smooth=True)
    flower(c, 640, 384, 60, PINK)
    heart(c, 540, 340, 18)


# carbon footprint = dấu chân carbon, lượng khí thải carbon
@s("Part 4/2024/assets/vocabulary-carbon-footprint.webp")
def _(c):
    full(c, "#dcead9")
    c.oval(400, 640, 560, 200, "#a9d9a0", **F)
    c.shape([(330, 560), (300, 470), (320, 360), (300, 270), (330, 200), (410, 190), (470, 230), (480, 320), (450, 410), (460, 500), (430, 570), (380, 590)], "#4a4760", **F)
    for x, y, rx, ry in ((322, 150, 30, 38), (378, 128, 24, 30), (424, 136, 21, 26), (464, 158, 18, 22), (496, 190, 15, 19)):
        c.oval(x, y, rx, ry, "#4a4760", **F)
    c.text((384, 320), "CO", 66, color=WHITE)
    c.text((452, 342), "2", 38, color=WHITE)
    factory(c, 650, 470, 220)
    plane(c, 170, 120, 220, -12)
    car(c, 150, 480, 190, RED)
    cloud(c, 40, 440, .5, "#a5abbf")
    cloud(c, 60, 170, .5, "#c9cede")


# seriously = nghiêm túc, thật sự
@s("Part 4/2024/assets/vocabulary-seriously.webp")
def _(c):
    blob(c)
    ground(c, 200, 572, 120)
    who(c, "gus", 180, 566, 450, "hip", "point", "neutral", role="doctor", look=.8)
    board(c, 340, 70, 560, 330)
    heart(c, 450, 180, 66)
    c.stroke([(350, 280), (400, 280), (416, 250), (436, 310), (452, 280), (550, 280)], NAVY, w=6)
    chair(c, 660, 566, 160, TEAL, -1)
    f = who(c, "bo", 650, 566, 470, (4, 16, "grip"), "chin", "neutral", legs="sitl", look=-.9)
    clipb(c, 580, 400, 80, 100, -10, 3)
    c.text((620, 110), "!", 100, color=RED)


# stay tuned = tiếp tục theo dõi, chờ thêm thông tin
@s("Part 4/2024/assets/vocabulary-stay-tuned.webp")
def _(c):
    room(c, "#dfe3f5", "#c9a27a", 500)
    r = tv(c, 400, 400, 520, "#3c4a86")
    f = behind(c, "ivy", 300, 330, 270, "front", "front", "smile", look=.4)
    c.rrect(170, 326, 440, 368, "#25306b", r=6, **F)
    c.rrect(470, 130, 630, 210, RED, r=10, **F)
    c.text((550, 170), "NEXT", 48, color=WHITE)
    for i in range(3):
        c.poly([(490 + i * 44, 240), (524 + i * 44, 264), (490 + i * 44, 288)], YELLOW, **F)
    sofa(c, 400, 640, 700, RED)
    crowd(c, 520, 2, 130, 4, 210, 590, colors=(TEAL, ORANGE))
    popcorn(c, 400, 560, 90)


# obligation = nghĩa vụ, bổn phận
# obligation = nghĩa vụ, bổn phận
@s("Part 4/2024/assets/vocabulary-obligation.webp", "Daily/Part 7/assets/vocabulary-obligation.webp")
def _(c):
    blob(c)
    ground(c, 210, 572, 140)
    f = who(c, "hal", 200, 566, 450, "chest", (22, 5, "open"), "neutral", look=.8)
    sheet(c, 600, 270, 290, 400, 0, lines=0)
    c.text((600, 112), "CONTRACT", 36, color=NAVY)
    for i in range(4):
        seg(c, 490, 170 + i * 44, 710 - (i % 2) * 50, 170 + i * 44, GREY, 9)
    c.stroke([(500, 400), (530, 372), (546, 410), (570, 380), (596, 402), (640, 388)], BLUE, w=6, smooth=True)
    c.oval(690, 400, 32, 32, RED, **F)
    star(c, 690, 400, 18, WHITE)
    x, y = f["hands"][1]
    chain(c, x + 20, y + 4, 462, 300, 7)
    ring(c, x - 2, y + 2, 15, 17, STEEL, 8)


# to begin with = trước hết, đầu tiên là
@s("Part 4/2024/assets/vocabulary-to-begin-with.webp")
def _(c):
    full(c, "#e3f4f6")
    for i, (x, y, k) in enumerate(((210, 520, 1.25), (400, 430, 1), (560, 350, .8), (690, 280, .62))):
        c.oval(x, y, 112 * k, 38 * k, (RED if i == 0 else "#b9c6de"), **F)
        c.oval(x, y - 9 * k, 112 * k, 38 * k, (mix(RED, WHITE, .18) if i == 0 else "#d8e1f0"), **F)
        if i:
            c.text((x, y - 9 * k), str(i + 1), 50 * k, color="#94a2c2")
    who(c, "kim", 200, 520, 400, "hip", "point", "happy", look=.8, legs="walk")
    c.oval(330, 520, 34, 34, RED, **F)
    c.text((330, 520), "1", 44, color=WHITE)
    flag(c, 700, 272, 130, GREEN)
    for x, y in ((60, 200), (640, 480), (450, 560)):
        c.stroke([(x, y), (x + 20, y - 8), (x + 40, y), (x + 60, y - 8)], WHITE, w=5, smooth=True)


# precaution = biện pháp phòng ngừa
@s("Part 4/2024/assets/vocabulary-precaution.webp")
def _(c):
    full(c, "#d9effa", "#f5dfb0", 430)
    c.poly(rect_pts(-5, 360, 805, 440), "#7cc4e4", **F)
    sun(c, 660, 110, 60)
    for i in range(3):
        leader(c, [(590 - i * 14, 150 + i * 46), (440, 236 + i * 40)], ORANGE, w=9, head=26)
    f = who(c, "di", 260, 575, 450, "hip", (12, 9, "grip"), "happy", hat_="straw", top="#f08fb0", sleeves="short")
    shield(c, 395, 280, 76, BLUE)
    c.rrect(560, 440, 640, 566, ORANGE, r=14, **F)
    c.rrect(580, 410, 620, 444, WHITE, r=6, **F)
    c.text((600, 490), "SPF", 28, color=WHITE)
    c.text((600, 526), "50", 38, color=WHITE)


# stationed all around the office = được bố trí khắp văn phòng
@s("Part 4/2024/assets/vocabulary-stationed-around-the-office.webp")
def _(c):
    full(c, "#f0ede6")
    c.poly(rect_pts(60, 50, 740, 550), "#8b93ad", **F)
    c.poly(rect_pts(74, 64, 726, 536), "#fbf8f1", **F)
    seg(c, 400, 64, 400, 230, "#8b93ad", 14)
    seg(c, 74, 330, 280, 330, "#8b93ad", 14)
    seg(c, 520, 380, 726, 380, "#8b93ad", 14)
    c.poly(rect_pts(350, 530, 450, 556), "#fbf8f1", **F)
    for x, y in ((230, 180), (560, 170), (400, 330), (190, 440), (630, 460)):
        c.rrect(x - 54, y - 30, x + 54, y + 30, WOOD, r=8, **F)
        c.rrect(x - 20, y - 16, x + 20, y + 8, DARK, r=3, **F)
    for i, (x, y) in enumerate(((110, 110), (690, 110), (110, 490), (690, 320), (330, 505), (470, 505), (340, 110))):
        bust(c, ("hal", "jo", "max", "bo", "leo", "gus", "an")[i], x, y, 40, "neutral", "#ffd9a0", hat_="guard", top=NAVY, jacket=None)


# insufficient = không đủ, thiếu
@s("Part 4/2024/assets/vocabulary-insufficient.webp")
def _(c):
    blob(c, "#fde8e4")
    ground(c, 210, 572, 120)
    f = who(c, "an", 200, 566, 440, (3, 24, "open"), "give", "sad", look=.8)
    x, y = f["hands"][1]
    coin(c, x + 8, y - 24, 20)
    coin(c, x + 34, y - 16, 20)
    c.poly([(150, 390), (120, 420), (150, 440), (172, 410)], WHITE, **F)
    c.stroke([(150, 390), (120, 420), (150, 440), (172, 410)], LINE, w=3, closed=True)
    r = monitor(c, 590, 420, 260)
    chart(c, r[0] + 20, r[1] + 16, r[2] - 20, r[3] - 14, (.2, .5, .4, .9), BLUE, 6)
    desk(c, 420, 420, 780)
    tag(c, 640, 90, "$900", RED, 48)
    noc(c, 480, 170, 40)


# sufficient = đủ, đầy đủ
@s("Part 4/2024/assets/vocabulary-sufficient.webp")
def _(c):
    blob(c, "#e4f5ea")
    ground(c, 210, 572, 120)
    f = who(c, "an", 200, 566, 440, "up", "give", "laugh", look=.8)
    x, y = f["hands"][1]
    for i in range(5):
        bill(c, x + 28, y - 30 - i * 6, 96, -34 + i * 17)
    r = monitor(c, 590, 420, 260)
    chart(c, r[0] + 20, r[1] + 16, r[2] - 20, r[3] - 14, (.2, .5, .4, .9), BLUE, 6)
    desk(c, 420, 420, 780)
    tag(c, 640, 90, "$900", GREEN, 48)
    okc(c, 490, 150, 40)


# perspectives = quan điểm, góc nhìn
@s("Part 4/2024/assets/vocabulary-perspectives.webp")
def _(c):
    blob(c)
    ground(c, 400, 572, 330)
    c.rrect(330, 330, 470, 500, ORANGE, r=4, **F)
    c.oval(400, 500, 70, 22, ORANGE, **F)
    c.oval(400, 330, 70, 22, mix(ORANGE, WHITE, .4), **F)
    who(c, "an", 130, 566, 380, "down", "point", "smile", look=.9)
    who(c, "fay", 670, 566, 380, "point", "down", "smile", look=-.9)
    thought(c, 190, 90, 190, 130, (150, 170))
    c.oval(190, 90, 40, 40, BLUE, **F)
    thought(c, 610, 90, 190, 130, (650, 170))
    c.rrect(572, 50, 648, 130, RED, r=4, **F)
    qm(c, 400, 230, 70, NAVY)


# diverse = đa dạng
@s("Part 4/2024/assets/vocabulary-diverse.webp")
def _(c):
    blob(c, "#fff0dd")
    ground(c, 400, 572, 370)
    for i, col in enumerate((RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE)):
        c.stroke(ellipse_pts(400, 400, 370 - i * 18, 370 - i * 18, 60, 190, 350), col, w=18)
    for n, x, h, l, r, fc, k in (("pop", 90, 390, "down", "cheer", "happy", {}), ("girl", 200, 270, "cheer", "wave", "laugh", {}), ("kim", 310, 400, "cheer", "down", "smile", dict(skirt=NAVY)), ("jo", 430, 440, "hip", "cheer", "laugh", {}), ("eva", 550, 390, "clap", "clap", "laugh", dict(top=BLUE, bottom="#59607e")), ("max", 650, 420, "down", "cheer", "laugh", dict(top=ORANGE)), ("nan", 736, 370, "down", "clap", "smile", {})):
        who(c, n, x, 566, h, l, r, fc, look=.4 if x < 400 else -.4, **k)


# seating usher = nhân viên hướng dẫn chỗ ngồi
@s("Part 4/2024/assets/vocabulary-seating-usher.webp")
def _(c):
    full(c, "#4a3f6b", "#6a4a56", 470)
    for j, y in enumerate((330, 430, 540)):
        for i in range(6):
            c.rrect(400 + i * 74 - j * 22, y, 464 + i * 74 - j * 22, y + 96, tint(RED, .28 - j * .12), r=16, **F)
    f = who(c, "leo", 290, 588, 420, "wave", (17, 10, "grip"), "smile", look=.9, role="waiter", vest=RED, hat_="guard")
    x, y = f["hands"][1]
    c.poly([(x + 34, y - 14), (x + 34, y + 16), (560, 580), (600, 536)], "#fff1b0", **F)
    c.poly([(x - 14, y - 9), (x + 14, y - 9), (x + 36, y - 20), (x + 36, y + 22), (x + 14, y + 10), (x - 14, y + 10)], DARK, **F)
    hand(c, x, y, 4.2, 0, "grip", SKIN[0])
    c.rrect(552, 540, 616, 636, YELLOW, r=16, **F)
    star(c, 584, 576, 20, WHITE)
    who(c, "di", 110, 590, 380, "down", (13, 1, "grip"), "happy", look=.8)
    ticket(c, 150, 130, 200, -6, "#ffe08a", "C - 12")


# reside = sinh sống, cư trú
@s("Part 4/2024/assets/vocabulary-reside.webp")
def _(c):
    outdoor(c, 430)
    house(c, 330, 500, 400, "#fbe3bd", BLUE)
    fence(c, 540, 790, 520, 80)
    seg(c, 590, 580, 590, 480, BROWN, 14)
    c.rrect(550, 430, 640, 484, RED, r=20, **F)
    c.text((592, 458), "No. 7", 24, color=WHITE)
    seg(c, 640, 452, 640, 414, YELLOW, 7)
    who(c, "pop", 200, 575, 300, "wave", "hip", "happy")
    cat(c, 700, 580, 80, ORANGE)
    pin(c, 330, 120, 100, RED)
    flower(c, 60, 575, 90, PINK)
    flower(c, 100, 580, 70, YELLOW)


# stimulation = sự kích thích, sự thúc đẩy
@s("Part 4/2024/assets/vocabulary-stimulation.webp")
def _(c):
    blob(c, "#efe8fb")
    brain(c, 400, 156, 116)
    for k in range(9):
        a = math.radians(-180 + k * 22.5)
        seg(c, 400 + 170 * math.cos(a), 154 + 122 * math.sin(a), 400 + 200 * math.cos(a), 154 + 142 * math.sin(a), ORANGE, 9)
    for x, y, col in ((130, 210, RED), (670, 210, BLUE)):
        c.oval(x, y, 46, 46, col, **F)
    note(c, 120, 226, 50, WHITE)
    star(c, 670, 210, 28, YELLOW)
    bolt(c, 250, 300, 80)
    bolt(c, 550, 300, 80)
    ground(c, 400, 572, 300)
    who(c, "boy", 400, 566, 270, "cheer", "cheer", "laugh", look=.2)
    for x, y, col, t in ((190, 566, YELLOW, "A"), (260, 566, GREEN, "B"), (225, 500, RED, "C")):
        c.rrect(x - 32, y - 64, x + 32, y, col, r=6, **F)
        c.text((x, y - 32), t, 40, color=WHITE)
    puzzle(c, 560, 534, 62, BLUE, (0, 1, 0, 0))
    puzzle(c, 624, 534, 62, ORANGE, (0, 0, 0, -1))
    c.oval(700, 536, 30, 30, PURPLE, **F)


# dependable = đáng tin cậy, đáng để nương tựa
@s("Part 4/2024/assets/vocabulary-dependable.webp")
def _(c):
    blob(c)
    ground(c, 400, 572, 280)
    who(c, "jo", 540, 566, 440, (22, 12, "open"), (12, 20, "open", 160), "smile", look=-.8, top=GREEN)
    with turn(c, 230, 556, 32):
        who(c, "kim", 230, 556, 420, "cross", "cross", "sleep", look=.6)
    hand(c, 444, 330, 4.4, 200, "open", SKIN[3])
    shield(c, 680, 170, 66, BLUE)


# period = thời kỳ, giai đoạn
@s("Part 4/2024/assets/vocabulary-period.webp")
def _(c):
    full(c, "#f7efe0")
    c.rrect(290, 60, 530, 520, "#ffe3a8", r=20, **F)
    c.poly([(60, 400), (150, 250), (240, 400)], "#e3bd72", **F)
    c.poly([(150, 250), (240, 400), (170, 400)], tint("#e3bd72", .12), **F)
    sun(c, 80, 130, 24)
    for x in (320, 470):
        c.poly(rect_pts(x, 220, x + 36, 400), "#8b93ad", **F)
        c.poly([(x - 8, 222), (x + 18, 170), (x + 44, 222)], RED, **F)
    c.poly(rect_pts(350, 280, 476, 400), "#aab4cc", **F)
    for i in range(4):
        c.poly(rect_pts(352 + i * 32, 262, 370 + i * 32, 284), "#aab4cc", **F)
    c.poly(ellipse_pts(413, 360, 24, 30, 20, 180, 360) + [(437, 400), (389, 400)], BROWN, **F)
    flag(c, 412, 264, 80, BLUE)
    for x, h, col in ((600, 200, BLUE), (660, 260, PURPLE), (724, 170, TEAL)):
        tower(c, x, 400, 52, h, mix(col, WHITE, .3), 2, door_=False)
    seg(c, 40, 440, 760, 440, NAVY, 9)
    c.poly([(760, 424), (786, 440), (760, 456)], NAVY, **F)
    for x, t in ((150, "2500 BC"), (410, "1200"), (660, "2000")):
        c.oval(x, 440, 14, 14, RED if x == 410 else NAVY, **F)
        c.text((x, 484), t, 32, color=RED if x == 410 else NAVY)


# politician = chính trị gia
@s("Part 4/2024/assets/vocabulary-politician.webp")
def _(c):
    full(c, "#e3f1fb", "#cfdcf0", 440)
    hall(c, 400, 440, 560)
    for x in (90, 710):
        flag(c, x, 460, 330, BLUE if x < 400 else RED, 1 if x < 400 else -1)
    f = behind(c, "hal", 400, 390, 340, "wave", "pointup", "shout", look=.3)
    lectern(c, 400, 560, 180, 190, NAVY)
    crowd(c, 600, 9, 100, 4, up=(1, 7))
    sign(c, 190, 480, 130, "VOTE", BLUE, WHITE)
    sign(c, 620, 480, 130, "VOTE", RED, WHITE)


# to voice = bày tỏ, lên tiếng về
@s("Part 4/2024/assets/vocabulary-to-voice.webp")
def _(c):
    full(c, "#e6eaf0", "#c3d6b4", 450)
    factory(c, 640, 450, 260)
    cloud(c, 700, 120, 1.1, "#b4bacb")
    who(c, "bo", 130, 576, 380, "down", "cheer", "angry", look=.8)
    sign(c, 196, 260, 170, "CLEAN\nAIR!", WHITE, GREEN, size=36)
    who(c, "nan", 600, 580, 320, "cheer", "down", "angry", look=.8, top=PURPLE)
    f = who(c, "kim", 330, 580, 440, "hip", (18, -9, "grip"), "shout", look=.9)
    x, y = f["hands"][1]
    horn(c, x + 14, y - 14, 66, -8, ORANGE)
    marks(c, x + 60, y - 22, -8, 60, 110, 4, 22, RED, 7)


# opposition = sự phản đối, phe đối lập
@s("Part 4/2024/assets/vocabulary-opposition.webp")
def _(c):
    blob(c, "#fdeae6")
    ground(c, 400, 574, 370)
    board(c, 540, 90, 770, 290, "#dfeccd")
    c.stroke([(540, 250), (640, 230), (680, 150), (770, 120)], "#7d84a0", w=32, smooth=True)
    c.stroke([(540, 250), (640, 230), (680, 150), (770, 120)], WHITE, w=3, smooth=True)
    who(c, "hal", 680, 566, 400, "shrug", "down", "worried", look=-.9)
    for n, x, l, r in (("max", 90, "hip", "cheer"), ("cy", 220, "hip", "cheer"), ("jo", 350, "hip", "cheer")):
        f = who(c, n, x, 566, 400, l, r, "angry", look=.9)
        X, Y = f["hands"][1]
        sign(c, X, Y + 14, 130, "x" if n != "cy" else "NO!", WHITE, RED, size=46)


# within seconds = trong vòng vài giây
@s("Part 4/2024/assets/vocabulary-within-seconds.webp")
def _(c):
    blob(c)
    r = phone(c, 300, 300, 520, 0)
    for i in range(6):
        c.rrect(r[0] + 18 + (i % 2) * 100, 110 + (i // 2) * 100, r[0] + 106 + (i % 2) * 100, 194 + (i // 2) * 100, (RED, BLUE, YELLOW, GREEN, PURPLE, TEAL)[i], r=14, **F)
    progress(c, r[0] + 20, 450, r[2] - 20, 1, 26)
    speed(c, 150, 200, 5, 80, 50, "#9fb2cf", 5)
    c.rrect(575, 118, 625, 160, NAVY, r=8, **F)
    c.oval(600, 300, 142, 142, NAVY, **F)
    c.oval(600, 300, 118, 118, WHITE, **F)
    c.poly([(600, 300)] + ellipse_pts(600, 300, 104, 104, 8, -90, -58), ORANGE, **F)
    c.text((600, 330), "0:03", 60, color=RED)
    seg(c, 600, 300, 600, 210, NAVY, 7)
    okc(c, 430, 500, 48)


# criticize = chỉ trích, phê bình
@s("Part 4/2024/assets/vocabulary-criticize.webp")
def _(c):
    blob(c, "#fdeae6")
    ground(c, 400, 572, 320)
    who(c, "gus", 200, 566, 460, (22, 8, "grip"), "point", "shout", look=.9, role="suit")
    f = who(c, "leo", 610, 566, 420, "down", "down", "sad", look=-.5, lean=2)
    with turn(c, 90, 330, -8):
        sheet(c, 90, 330, 120, 160, 0, lines=5)
        xmark(c, 70, 290, 36)
        xmark(c, 110, 350, 36)
    say(c, 420, 90, 230, 110, (260, 150), None, RED, line=RED)
    for i in range(3):
        x = 350 + i * 70
        c.rrect(x - 8, 64, x + 22, 92, WHITE, r=5, **F)
        c.rrect(x - 4, 86, x + 8, 122, WHITE, r=5, **F)
        c.rrect(x + 22, 62, x + 32, 94, WHITE, r=2, **F)
    cloud(c, 620, 80, .9, "#9aa5c0")
    rain(c, 580, 680, 110, 130, 7)


# rave review = đánh giá cực kỳ tích cực, lời khen ngợi nhiệt liệt
@s("Part 4/2024/assets/vocabulary-rave-review.webp")
def _(c):
    blob(c, "#fff3d6")
    f = who(c, "max", 190, 700, 500, "thumb", "tray", "happy", role="chef", look=.6)
    x, y = f["hands"][1]
    plate(c, x + 40, y - 14, 170)
    c.oval(x + 26, y - 40, 46, 24, "#8a4b2f", **F)
    c.oval(x + 80, y - 36, 18, 14, GREEN, **F)
    c.oval(x + 70, y - 54, 12, 12, RED, **F)
    steam(c, x + 34, y - 74, 40)
    for i, (n, t) in enumerate((("cy", "WOW!"), ("jo", "Amazing!"), ("di", "10/10"))):
        X = 512 + i * 112
        yy = 130 + (i % 2) * 70
        bust(c, n, X, yy + 112, 44, ("love", "yum", "happy")[i], "#fde0c4")
        say(c, X, yy, 112, 60, (X, yy + 62), t, size=24 if len(t) < 6 else 19, ink=RED)
    stars(c, 606, 440, 5, 38, 78)


# keep in mind = ghi nhớ, lưu ý
@s("Part 4/2024/assets/vocabulary-keep-in-mind.webp")
def _(c):
    room(c, "#eaf1fb", "#d9c3a5", 500)
    f = behind(c, "fay", 210, 440, 440, "front", "chin", "think", look=.8)
    desk(c, 40, 440, 420, WOOD, 594, None)
    laptop(c, 300, 440, 130, back=True)
    thought(c, 570, 190, 400, 330, (330, 210))
    cal(c, 570, 190, 230, 200, {4: "o"}, title="DUE")
    c.rrect(490, 400, 720, 530, YELLOW, r=6, angle=-3, **F)
    pin(c, 610, 414, 44, RED)
    c.text((606, 456), "FRIDAY!", 46, color=NAVY, angle=3)
    seg(c, 530, 506, 684, 499, ORANGE, 8)


# modernize = hiện đại hóa
@s("Part 4/2024/assets/vocabulary-modernize.webp")
def _(c):
    split(c, "#e6dccb", "#dff0fb")
    c.poly(rect_pts(-5, 470, 396, 605), "#b8a88f", **F)
    c.poly(rect_pts(404, 470, 805, 605), "#a9d9a0", **F)
    for x, y, r in ((70, 200, 30), (105, 160, 38), (60, 120, 26)):
        c.oval(x, y, r, r, "#8f8a86", **F)
    bus(c, 200, 510, 330, "#a58b63", n=3)
    c.stroke([(80, 380), (110, 410), (90, 440)], "#6d5a3c", w=4)
    c.poly(rect_pts(250, 392, 290, 420), "#8a7350", **F)
    seg(c, 74, 300, 74, 380, "#6d5a3c", 12)
    rails(c, 520)
    c.poly(rect_pts(-5, 515, 396, 540), "#b8a88f", **F)
    train(c, 404, 516, 780, TEAL)
    wifi(c, 640, 300, 60)
    bolt(c, 560, 270, 60)
    sun(c, 720, 90, 36)
    leaf(c, 480, 280, 60, -40)
    c.oval(400, 200, 44, 44, GREEN, **F)
    leader(c, [(376, 200), (412, 200)], WHITE, w=10, head=26)


# underway = đang tiến hành, đang diễn ra
@s("Part 4/2024/assets/vocabulary-underway.webp")
def _(c):
    full(c, SKY, "#7cc4e4", 460)
    city(c, 460, "#cfdcf0", 9)
    c.poly(rect_pts(-5, 455, 805, 605), "#7cc4e4", **F)
    for x in (130, 330):
        c.poly(rect_pts(x - 22, 360, x + 22, 560), "#8b93ad", **F)
    c.poly(rect_pts(-5, 330, 440, 366), "#7d84a0", **F)
    c.poly(rect_pts(680, 330, 805, 366), "#7d84a0", **F)
    c.poly(rect_pts(700, 360, 744, 560), "#8b93ad", **F)
    for i in range(5):
        seg(c, 440 + i * 2, 340 + i * 5, 470, 340 + i * 5, ORANGE, 3)
    crane(c, 600, 590, 500, 300, lambda x, y: (c.stroke([(x, y), (x - 50, y + 40), (x + 50, y + 40), (x, y)], DARK, w=3), c.poly(rect_pts(x - 70, y + 40, x + 70, y + 72), "#7d84a0", **F)), d=-1)
    who(c, "jo", 230, 330, 180, "down", "pointup", "happy", role="worker")
    who(c, "cy", 330, 330, 170, "hip", "wave", "smile", role="worker", vest=YELLOW)
    cone(c, 410, 330, 50)
    cone(c, 60, 330, 50)
    c.rrect(60, 40, 380, 110, WHITE, r=16, **F)
    progress(c, 80, 75, 290, .45, 26)
    c.text((334, 76), "45%", 30, color=NAVY)


# anticipate = dự đoán, trông đợi
@s("Part 4/2024/assets/vocabulary-anticipate.webp")
def _(c):
    blob(c)
    thought(c, 540, 140, 420, 240, (270, 210))
    for j in range(3):
        for i in range(8 - j % 2):
            c.oval(400 + i * 40 + (j % 2) * 20, 100 + j * 40, 14, 15, HAIR[("brown", "black", "blond", "red", "grey")[(i * 3 + j) % 5]], **F)
            c.poly(ellipse_pts(400 + i * 40 + (j % 2) * 20, 134 + j * 40, 19, 20, 14, 180, 360), (RED, BLUE, GREEN, YELLOW, PURPLE)[(i + j) % 5], **F)
    ground(c, 170, 572, 110)
    f = who(c, "ivy", 170, 566, 430, (12, 15, "grip"), "chin", "think", look=.9)
    x, y = f["hands"][0]
    clipb(c, x - 6, y - 10, 70, 92, -6, 3, "vv ")
    for j in range(2):
        for i in range(5):
            chair(c, 380 + i * 88 + j * 26, 470 + j * 110, 62, RED if j else tint(RED, .15))


# misplace = để nhầm chỗ, làm mất
@s("Part 4/2024/assets/vocabulary-misplace.webp")
def _(c):
    room(c, "#fbeedd")
    c.rrect(470, 110, 720, 560, "#b9cdea", r=10, **F)
    c.rrect(488, 128, 702, 540, "#f3f8fe", r=6, **F)
    for y in (260, 390):
        seg(c, 488, y, 702, y, "#b9cdea", 8)
    c.poly([(720, 110), (790, 90), (790, 580), (720, 560)], "#9db4e0", **F)
    bottle(c, 530, 256, 96, "#e6edf8", BLUE)
    apple(c, 590, 232, 22)
    apple(c, 640, 232, 22, GREEN)
    cake(c, 640, 538, 90, 0)
    bowl(c, 540, 538, 80, ORANGE, GREEN)
    key(c, 550, 340, 110, 12)
    c.oval(536, 356, 18, 18, RED, **F)
    ring(c, 596, 348, 84, 40, RED, 6)
    f = who(c, "di", 230, 575, 460, "head", "shrug", "confused", look=-.7)
    qm(c, 120, 130, 80, ORANGE, 14)
    qm(c, 330, 90, 60, ORANGE, -12)
    c.rrect(60, 520, 130, 566, PURPLE, r=10, angle=12, **F)


# strive = nỗ lực, cố gắng hết sức
@s("Part 4/2024/assets/vocabulary-strive.webp")
def _(c):
    full(c, "#2f3a73")
    r = random.Random(3)
    for _ in range(30):
        c.oval(r.randint(10, 790), r.randint(10, 380), 2.6, 2.6, "#fff4cf", **F)
    c.oval(400, 700, 560, 190, "#4b5aa0", **F)
    y = books(c, 380, 560, 6, 250, h=36)
    who(c, "eva", 380, y, 280, (3, -28, "open"), "up", "happy", look=.4, lean=4)
    star(c, 456, 74, 52, YELLOW)
    marks(c, 456, 74, -20, 66, 92, 3, 34, YELLOW, 5)
    for i, p in enumerate(((160, 470, RED), (610, 480, TEAL))):
        books(c, p[0], 566, 2, 110, (p[2], YELLOW), 24)


# portal = cổng thông tin điện tử
@s("Part 4/2024/assets/vocabulary-portal.webp")
def _(c):
    blob(c)
    r = laptop(c, 420, 520, 620, "#dff0fb")
    c.poly(rect_pts(r[0], r[1], r[2], r[1] + 40), BLUE, **F)
    c.text((420, r[1] + 21), "STUDENT", 26, color=WHITE)
    c.rrect(330, 270, 460, 490, "#fff1c4", r=4, **F)
    c.poly([(460, 270), (520, 250), (520, 500), (460, 490)], ORANGE, **F)
    c.oval(508, 376, 6, 6, WHITE, **F)
    who(c, "jo", 396, 492, 205, "down", "point", "happy", look=.8, legs="walk")
    for x, y, d in ((240, 270, 0), (240, 370, 1), (240, 450, 2), (590, 270, 3), (590, 370, 4)):
        box_(c, x - 40, y - 34, x + 40, y + 34, WHITE, 10)
        if d == 0:
            c.text((x, y), "A+", 36, color=GREEN)
        elif d == 1:
            cal(c, x, y + 4, 46, 44, {}, cols=4, rows=3)
        elif d == 2:
            env(c, x, y, 48)
        elif d == 3:
            chart(c, x - 30, y - 24, x + 30, y + 24, (.2, .5, .9), BLUE, 4, False)
        else:
            book(c, x, y, 36, 46, PURPLE)


# paycheck = phiếu lương, tiền lương
@s("Part 4/2024/assets/vocabulary-paycheck.webp")
def _(c):
    blob(c, "#e4f5ea")
    ground(c, 200, 572, 120)
    with turn(c, 540, 280, -5):
        c.rrect(330, 170, 770, 390, "#d6f0dc", r=12, **F)
        c.stroke(rect_pts(344, 184, 756, 376), GREEN, w=3, closed=True)
        seg(c, 372, 260, 590, 260, GREEN, 5)
        seg(c, 372, 340, 510, 340, GREEN, 5)
        c.stroke([(610, 336), (636, 314), (654, 344), (680, 318), (720, 338)], NAVY, w=5, smooth=True)
    c.text((474, 224), "SALARY", 34, color=NAVY, angle=5)
    c.text((664, 246), "$2,400", 42, color=GREEN, angle=5)
    who(c, "bo", 200, 566, 460, "cheer", (22, 6, "grip"), "laugh", look=.7, top=BLUE)
    cal(c, 620, 500, 150, 120, {27: "o"}, rows=4)
    coins(c, 420, 566, 4, 30)
    coins(c, 486, 566, 7, 30)


# eve = đêm trước, ngày hôm trước
@s("Part 4/2024/assets/vocabulary-eve.webp")
def _(c):
    room(c, "#2f3a73", "#7a5a4a", 480, "#26305f")
    window(c, 190, 190, 190, 220, "#141a40", lambda a, b, d, e: (moon(c, 230, 130, 26), [c.oval(a + 20 + i * 37 % 170, b + 30 + i * 61 % 170, 3, 3, WHITE, **F) for i in range(9)]), RED)
    for i, w in enumerate((230, 180, 120)):
        c.poly([(610, 130 + i * 0), (610 - w / 2, 480 - i * 110), (610 + w / 2, 480 - i * 110)], tint(GREEN, .22 - i * .1), **F)
    c.poly(rect_pts(594, 480, 626, 530), BROWN, **F)
    star(c, 610, 130, 30, YELLOW)
    for x, y, col in ((570, 440, RED), (650, 450, YELLOW), (610, 390, BLUE), (585, 330, YELLOW), (640, 340, RED), (612, 260, ORANGE)):
        c.oval(x, y, 11, 11, col, **F)
    gift(c, 520, 560, 80, RED)
    gift(c, 700, 566, 90, BLUE, WHITE)
    box_(c, 355, 90, 475, 230, WHITE, 10)
    c.poly(rect_pts(355, 90, 475, 124), RED, **F)
    c.text((415, 108), "DEC", 24, color=WHITE)
    c.text((415, 176), "24", 66, color=NAVY)
    who(c, "girl", 330, 570, 260, "clap", "clap", "happy", look=.9)
    who(c, "boy", 210, 575, 250, "down", "point", "surprised", look=.9)


# eve of the retirement = thời điểm sắp nghỉ hưu
@s("Part 4/2024/assets/vocabulary-eve-of-the-retirement.webp")
def _(c):
    full(c, "#fdf0dc", "#e3bd92", 500)
    c.rrect(170, 24, 630, 88, PURPLE, r=10, **F)
    c.text((400, 57), "FAREWELL, BOSS!", 40, color=WHITE)
    confetti(c, 40, 760, 100, 300, 40)
    for x, y, col in ((70, 150, RED), (120, 158, YELLOW), (690, 128, BLUE), (752, 112, ORANGE)):
        balloon(c, x, y, 34, col)
    who(c, "cy", 140, 566, 380, "cheer", "clap", "laugh", hat_="party")
    who(c, "jo", 670, 566, 400, "clap", "cheer", "laugh", hat_="party")
    who(c, "pop", 400, 580, 430, "chest", "chest", "surprised", look=.2, role="suit", hat_="party")
    cake(c, 270, 580, 130, 5)
    cal(c, 548, 500, 150, 140, {14: "x", 15: "x", 16: "x", 17: "x", 18: "x", 19: "x", 20: "o"}, rows=4)


# inception = sự khởi đầu, thời điểm thành lập
@s("Part 4/2024/assets/vocabulary-inception.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((420, 80, .9),))
    c.poly(rect_pts(90, 330, 310, 500), "#fbe3bd", **F)
    c.poly([(70, 334), (200, 250), (330, 334)], RED, **F)
    c.rrect(130, 380, 270, 500, "#dfe5f2", r=4, **F)
    for i in range(3):
        seg(c, 136, 404 + i * 28, 264, 404 + i * 28, "#b9c6de", 4)
    flag(c, 330, 505, 290, RED, w=130)
    c.text((394, 250), "2005", 40, color=WHITE)
    who(c, "an", 230, 575, 230, "cheer", "cheer", "happy")
    who(c, "eva", 330, 580, 220, "clap", "clap", "happy")
    tower(c, 660, 500, 170, 390, "#cfdcf0", 4, win="#eef4fc")
    leader(c, [(420, 470), (490, 440), (550, 400)], "#9fb2cf", w=9, head=28, dashed=True)
    marks(c, 200, 250, -90, 20, 56, 5, 26, ORANGE, 8)


# unfailing = không bao giờ suy giảm, luôn kiên định
@s("Part 4/2024/assets/vocabulary-unfailing.webp")
def _(c):
    for i, (col, fl) in enumerate((("#c9d6ea", "#8fa7cc"), ("#dfeaf8", "#f5f9ff"), ("#2f3a73", "#4b5aa0"))):
        a = 14 + i * 262
        c.rrect(a, 30, a + 250, 570, col, r=18, **F)
        c.rrect(a, 470, a + 250, 570, fl, r=18, **F)
        if i == 0:
            cloud(c, a + 125, 90, .9, "#74829f")
            rain(c, a + 14, a + 236, 130, 440, 22)
        if i == 1:
            r = random.Random(1)
            [c.oval(a + r.randint(14, 236), r.randint(50, 460), 5, 5, WHITE, **F) for _ in range(34)]
        if i == 2:
            moon(c, a + 200, 80, 22)
            [c.oval(a + 20 + k * 47 % 210, 60 + k * 71 % 160, 2.6, 2.6, WHITE, **F) for k in range(12)]
        if i == 2:
            c.oval(a + 140, 370, 104, 104, "#56619c", **F)
            c.oval(a + 140, 370, 66, 66, "#7780b4", **F)
        f = who(c, "eva", a + 78, 545, 290, "down", (5, -9, "grip") if i < 2 else (15, 4, "grip"), "smile", look=.8)
        x, y = f["hands"][1]
        who(c, "leo", a + 178, 545, 280, "down", "down", ("sad", "tired", "smile")[i], look=-.7)
        umbrella(c, x + 8, y - 76, 112, RED, 80) if i < 2 else (c.rrect(x - 12, y + 12, x + 20, y + 56, YELLOW, r=8, **F), c.rrect(x - 16, y + 6, x + 24, y + 16, DARK, r=3, **F), c.rrect(x - 16, y + 54, x + 24, y + 62, DARK, r=3, **F))


# thanks largely to = phần lớn là nhờ vào
@s("Part 4/2024/assets/vocabulary-thanks-largely-to.webp")
def _(c):
    blob(c)
    pie(c, 520, 300, 210, (80, 20), ("#ffdf9a", "#c9d6ea"), a0=-20)
    c.text((640, 214), "20%", 30, color=STEEL)
    for n, x, y in (("jo", 440, 300), ("di", 530, 360), ("max", 430, 400), ("cy", 530, 250), ("fay", 610, 430)):
        bust(c, n, x, y, 44, "happy", WHITE)
    ground(c, 170, 572, 120)
    f = who(c, "hal", 170, 566, 430, "up", "point", "happy", look=.9)
    x, y = f["hands"][0]
    trophy(c, x, y + 6, 110)


# having said that = tuy nhiên, dù vậy
@s("Part 4/2024/assets/vocabulary-having-said-that.webp")
def _(c):
    blob(c, "#fff3d6")
    f = who(c, "cy", 400, 760, 600, (28, 0, "open", -165), (28, 0, "open", -15), "smile", look=.7)
    (a, b), (d, e) = f["hands"]
    tag(c, a - 20, b - 84, "$$$", RED, 50)
    c.oval(a - 20, b - 180, 36, 36, YELLOW, **F)
    c.oval(a - 32, b - 188, 4, 6, DARK, **F)
    c.oval(a - 8, b - 188, 4, 6, DARK, **F)
    c.stroke([(a - 34, b - 160), (a - 20, b - 168), (a - 6, b - 160)], DARK, w=4, smooth=True)
    plate(c, d + 20, e - 30, 170)
    c.oval(d + 14, e - 58, 50, 24, "#8a4b2f", **F)
    c.oval(d + 64, e - 52, 16, 12, GREEN, **F)
    stars(c, d + 14, e - 130, 5, 20, 40)
    c.oval(d + 14, e - 196, 36, 36, YELLOW, **F)
    c.oval(d + 2, e - 204, 4, 6, DARK, **F)
    c.oval(d + 26, e - 204, 4, 6, DARK, **F)
    c.stroke([(d - 4, e - 186), (d + 14, e - 174), (d + 32, e - 186)], DARK, w=4, smooth=True)
    curve(c, (a + 40, b - 200), (d - 46, e - 210), -70, ORANGE, 9, 28)


# back out = rút lui, nuốt lời
@s("Part 4/2024/assets/vocabulary-back-out.webp")
def _(c):
    blob(c)
    f = behind(c, "ivy", 270, 390, 450, (18, 10, "grip"), "shrug", "surprised", look=.9)
    x, y = f["hands"][0]
    pen(c, x + 6, y + 20, 90, -70, NAVY)
    desk(c, 60, 390, 500)
    sheet(c, 390, 372, 130, 30, lines=0)
    sheet(c, 300, 480, 150, 110, 0, lines=3)
    seg(c, 320, 516, 366, 516, NAVY, 4)
    xmark(c, 344, 502, 26)
    ground(c, 650, 574, 110)
    f = who(c, "leo", 640, 566, 430, (22, 4, "open", 170), (8, 22, "grip"), "worried", look=.7, legs="walk", role="suit", jacket="#59607e")
    x, y = f["hands"][1]
    case_(c, x, y + 74, 100)
    leader(c, [(690, 110), (770, 110)], RED, w=12, head=34)
    swoosh(c, 560, 420, 3, 50, 30)


# head off = ngăn chặn; lên đường
@s("Part 4/2024/assets/vocabulary-head-off.webp")
def _(c):
    full(c, "#e9f0fa")
    c.poly([(-5, 200), (560, 470), (805, 470), (805, 605), (-5, 605)], "#a9d9a0", **F)
    c.oval(200, 220, 86, 86, "#8b7d72", **F)
    c.oval(176, 196, 20, 16, "#a3958a", **F)
    c.oval(232, 246, 24, 18, "#776a60", **F)
    c.text((206, 222), "!", 90, color=YELLOW)
    leader(c, [(270, 130), (370, 170), (430, 240)], RED, w=10, head=30, dashed=True)
    who(c, "kim", 500, 470, 300, (24, -4, "open", 180), "hip", "neutral", look=-.9, role="worker")
    c.poly([(400 + 46 * math.cos(math.radians(22.5 + k * 45)), 344 + 46 * math.sin(math.radians(22.5 + k * 45))) for k in range(8)], RED, **F)
    c.text((400, 344), "STOP", 28, color=WHITE)
    c.poly([(600, 470), (690, 330), (790, 470)], ORANGE, **F)
    c.poly([(670, 470), (690, 330), (716, 470)], CREAM, **F)
    flag(c, 690, 336, 60, BLUE)


# phenomenal = phi thường, xuất sắc
@s("Part 4/2024/assets/vocabulary-phenomenal.webp")
def _(c):
    stage(c, spot=400, audience=0)
    stars(c, 400, 90, 5, 26, 66)
    f = who(c, "kim", 400, 540, 370, "upopen", (5, 0, "grip"), "laugh", look=.4, top=GOLD, skirt=GOLD)
    x, y = f["hands"][1]
    mic(c, x - 4, y - 24, 70, -20)
    for x, y in ((220, 200), (580, 190), (260, 320), (560, 340)):
        sparkle(c, x, y, 26)
    note(c, 520, 260, 50, WHITE)
    note(c, 270, 260, 40, WHITE)
    crowd(c, 606, 8, 100, 6, up=(0, 2, 5, 7))


# as a result of = do, kết quả của
@s("Part 4/2024/assets/vocabulary-as-a-result-of.webp")
def _(c):
    split(c, "#c9d6ea", "#eef3fc")
    for x, y, k in ((110, 100, 1.2), (250, 90, 1.4)):
        cloud(c, x, y, k, "#5f6b8c")
    bolt(c, 230, 220, 130)
    rain(c, 20, 380, 160, 420, 26)
    plane(c, 180, 470, 300, 0)
    board(c, 460, 70, 770, 300, "#2f3a5c", DARK)
    for i, t in enumerate(("PARIS", "TOKYO", "ROME")):
        c.text((480, 116 + i * 68), t, 28, color=YELLOW, anchor="lm")
        c.text((752, 116 + i * 68), "CANCELED", 24, color="#ff8a7d", anchor="rm")
    c.oval(400, 180, 40, 40, RED, **F)
    leader(c, [(378, 180), (410, 180)], WHITE, w=10, head=24)
    f = who(c, "an", 590, 580, 270, "head", "down", "sad", look=-.5)
    luggage(c, 680, 580, 100, RED)
    who(c, "nan", 500, 580, 240, "down", "down", "worried", look=.6)


# outage = sự cố mất điện, gián đoạn dịch vụ
@s("Part 4/2024/assets/vocabulary-outage.webp")
def _(c):
    full(c, "#1f2550", "#171b3d", 500)
    [cloud(c, x, y, k, "#3a4170") for x, y, k in ((130, 70, 1.3), (330, 50, 1.2), (560, 70, 1.4), (730, 50, 1.1))]
    bolt(c, 640, 180, 190, YELLOW)
    r = random.Random(3)
    x = 0
    for w, h in ((90, 190), (80, 250), (100, 160), (80, 220), (70, 180)):
        c.poly(rect_pts(x, 500 - h, x + w, 500), "#2b3263", **F)
        [c.poly(rect_pts(x + 14 + i * 26, 500 - h + 18 + j * 34, x + 28 + i * 26, 500 - h + 36 + j * 34), "#161a3a", **F) for i in range(int(w // 28)) for j in range(int(h // 40))]
        x += w + 4
    seg(c, 640, 290, 640, 560, "#6d4a34", 16)
    seg(c, 580, 310, 700, 310, "#6d4a34", 11)
    c.stroke([(586, 314), (500, 350), (430, 330)], "#8b93ad", w=4, smooth=True)
    c.stroke([(694, 314), (730, 380), (712, 440), (740, 500)], "#8b93ad", w=4, smooth=True)
    [marks(c, 740, 506, a, 10, 32, 4, 40, YELLOW, 5) for a in (-90,)]
    marks(c, 640, 290, -90, 14, 40, 5, 34, ORANGE, 6)
    c.glow(250, 380, 190, "#ffcf6b", .75)
    f = who(c, "di", 250, 592, 350, "cheek", (12, 6, "grip"), "worried", look=.6)
    a, b = f["hands"][1]
    c.rrect(a - 9, b - 46, a + 9, b + 8, "#fff3cf", r=3, **F)
    fire(c, a, b - 46, 36)
    who(c, "boy", 370, 592, 230, "chest", "chest", "worried", look=-.7)


# lawmaker = nhà lập pháp, người làm luật
@s("Part 4/2024/assets/vocabulary-lawmaker.webp")
def _(c):
    full(c, "#efe6d6", "#b98a5e", 330)
    [c.poly(rect_pts(x, 40, x + 44, 330), "#dccfb8", **F) for x in (30, 160, 596, 726)]
    c.poly(rect_pts(-5, 20, 805, 46), "#cfc0a4", **F)
    c.oval(400, 100, 54, 54, GOLD, **F)
    star(c, 400, 100, 34, WHITE)
    behind(c, "ivy", 400, 290, 260, "front", "wave", "happy", look=0, role="lady", jacket=NAVY)
    lectern(c, 400, 400, 150, 120, WOOD, False)
    c.rrect(196, 130, 300, 262, "#fffaf0", r=5, **F)
    c.stroke(rr(196, 130, 300, 262, 5), LINE, w=3, closed=True)
    c.text((248, 160), "BILL 7", 27, color=NAVY)
    [seg(c, 212, 190 + i * 20, 284 - i * 8, 190 + i * 20, GREY, 6) for i in range(3)]
    gavel(c, 556, 230, 110)
    for y, xs in ((470, (90, 210, 330, 470, 590, 710)), (596, (60, 190, 330, 470, 610, 740))):
        for i, x in enumerate(xs):
            behind(c, ("gus", "di", "jo", "nan", "hal", "cy", "max", "eva")[(i + (3 if y > 500 else 0)) % 8], x, y - 30, 200, "up" if i % 2 else "front", "front" if i % 2 else "up", "smile", look=(400 - x) / 400, role="suit" if i % 2 else "lady")
        c.shape([(-20, y - 16), (400, y - 40), (820, y - 16), (820, y + 40), (-20, y + 40)], "#8d5a3c" if y < 500 else "#7a4c32", **F)


# raffle = xổ số, rút thăm trúng thưởng
@s("Part 4/2024/assets/vocabulary-raffle.webp")
def _(c):
    full(c, "#fdf0f3", "#e3bd92", 500)
    confetti(c, 40, 760, 10, 150, 36)
    f = behind(c, "max", 250, 410, 400, "front", (13, -21, "grip"), "laugh", look=.7, role="suit", jacket=PURPLE, tie=YELLOW)
    desk(c, 40, 410, 470, RED, 585)
    c.shape(ellipse_pts(150, 330, 92, 84, 30), "#dff0fb", **F)
    r = random.Random(4)
    [c.rrect(150 + a - 20, 340 + b - 12, 150 + a + 20, 340 + b + 12, col, r=3, angle=r.randrange(-50, 50), **F) for a, b, col in ((-46, 20, RED), (-10, 34, YELLOW), (30, 26, GREEN), (52, 4, BLUE), (-30, -6, ORANGE), (14, 2, PINK), (-58, -16, TEAL), (40, -24, RED))]
    c.stroke(ellipse_pts(150, 330, 92, 84, 50), "#a9c6dd", w=6, closed=True)
    c.rrect(96, 246, 204, 262, "#cfe3f0", r=6, **F)
    x, y = f["hands"][1]
    ticket(c, x + 30, y - 24, 146, -6, YELLOW, "No. 27")
    regrip(c, f, 1)
    f = who(c, "eva", 640, 588, 400, (12, -20, "grip"), "cheer", "laugh", look=-.6)
    x, y = f["hands"][0]
    ticket(c, x - 24, y - 26, 130, 8, YELLOW, "No. 27")
    regrip(c, f, 0)
    gift(c, 500, 588, 100, GREEN)


# fluid = chất lỏng
@s("Part 4/2024/assets/vocabulary-fluid.webp")
def _(c):
    room(c, "#eaf4fb", "#d99a5b", 420)
    c.shape([(120, 60), (240, 96), (214, 230), (92, 190)], "#cfe6f5", **F)
    c.shape([(112, 118), (228, 150), (214, 226), (96, 188)], "#6db6ea", **F)
    c.stroke([(116, 80), (60, 100), (56, 160), (98, 176)], "#a9c6dd", w=14, smooth=True)
    c.stroke([(236, 100), (286, 130), (300, 220), (300, 420)], "#6db6ea", w=22, smooth=True)
    glass(c, 300, 520, 190, .72, "#6db6ea", w=62)
    [c.oval(x, y, r, r, "#6db6ea", **F) for x, y, r in ((262, 316, 8), (344, 330, 7), (350, 296, 5))]
    [glass(c, x, 520, 150, .8, col, w=44) for x, col in ((430, ORANGE), (520, "#c94a55"))]
    bottle(c, 120, 520, 170, "#7fd0b0")
    f = who(c, "jo", 640, 590, 460, "hip", SIP, "yum", look=.6)
    sip(c, f, skin=SKIN[3])
    drops(c, f, -1)


# sturdy = chắc chắn, bền vững
@s("Part 4/2024/assets/vocabulary-sturdy.webp")
def _(c):
    room(c, "#f3efe6")
    [c.rrect(x - 17, 130, x + 17, 580, "#8d5a3c", r=4, **F) for x in (240, 740)]
    [c.rrect(220, y, 760, y + 32, "#a86d48", r=4, **F) for y in (270, 430, 560)]
    r = random.Random(5)
    x = 262
    for w, col in zip((38, 44, 34, 48, 40, 36, 46, 40, 44, 36), (RED, BLUE, GREEN, NAVY, ORANGE, PURPLE, TEAL, RED, GOLD, BLUE)):
        c.rrect(x, 270 - 120 - (w % 5) * 5, x + w, 270, col, r=4, **F)
        seg(c, x + 6, 190, x + w - 6, 190, WHITE, 4)
        x += w + 2
    c.poly([(320, 430), (340, 340), (440, 340), (460, 430)], DARK, **F)
    c.stroke(ellipse_pts(390, 326, 28, 22, 30), DARK, w=13, closed=True)
    c.text((390, 392), "100 kg", 32, color=WHITE)
    [c.rrect(520, 430 - 28 * (i + 1), 700, 430 - 28 * i - 2, col, r=4, **F) for i, col in enumerate((GREEN, ORANGE, BLUE, RED))]
    f = who(c, "gus", 110, 588, 400, "hip", (17, 6, "open"), "happy", look=.8)
    box(c, 390, 560, 150, 90)
    box(c, 600, 560, 170, 96)
    okc(c, 744, 120, 40)


# padded straps = quai có đệm mềm
@s("Part 4/2024/assets/vocabulary-padded-straps.webp")
def _(c):
    blob(c)
    c.rrect(110, 110, 400, 540, NAVY, r=56, **F)
    c.rrect(130, 130, 380, 520, "#4d5ea6", r=44, **F)
    c.stroke([(220, 112), (232, 66), (278, 66), (290, 112)], DARK, w=15, smooth=True)
    [c.rrect(150, 190 + i * 100, 360, 262 + i * 100, "#5f71bb", r=16, **F) for i in range(3)]
    for s_ in (-1, 1):
        c.stroke([(255 + s_ * 44, 150), (255 + s_ * 118, 220), (255 + s_ * 128, 360), (255 + s_ * 92, 480)], ORANGE, w=62, smooth=True)
        c.stroke([(255 + s_ * 44, 150), (255 + s_ * 118, 220), (255 + s_ * 128, 360), (255 + s_ * 92, 480)], "#f9bd85", w=34, smooth=True)
        [c.oval(255 + s_ * a, b, 5, 5, ORANGE, **F) for a, b in ((92, 190), (116, 240), (124, 300), (122, 360), (108, 420))]
    leader(c, [(590, 150), (420, 240)], RED, w=10, head=30)
    c.oval(640, 130, 92, 84, WHITE, **F)
    c.stroke(ellipse_pts(640, 130, 92, 84, 50), RED, w=6, closed=True)
    c.rrect(584, 104, 696, 164, "#fdeedd", r=24, **F)
    c.stroke(rr(584, 104, 696, 164, 24), ORANGE, w=5, closed=True)
    [c.oval(604 + i * 24, 134, 6, 6, "#f9bd85", **F) for i in range(4)]
    f = who(c, "di", 640, 588, 340, "thumb", "down", "happy", look=-.5)
    u = f["u"]
    [c.stroke([(640 + s_ * 6 * u, f["sy"] - 1 * u), (640 + s_ * 7.4 * u, f["sy"] + 12 * u), (640 + s_ * 7 * u, f["sy"] + 20 * u)], ORANGE, w=15, smooth=True) for s_ in (-1, 1)]


# laptop sleeve = túi chống sốc laptop
@s("Part 4/2024/assets/vocabulary-laptop-sleeve.webp")
def _(c):
    room(c, "#eef4f8", "#d99a5b", 430)
    c.poly(rect_pts(-5, 430, 805, 605), WOOD, **F)
    c.rrect(210, 70, 550, 330, "#b9c2d6", r=18, **F)
    c.rrect(222, 82, 538, 330, "#d3dae8", r=12, **F)
    c.oval(380, 180, 22, 22, WHITE, **F)
    c.rrect(180, 230, 580, 540, TEAL, r=26, **F)
    c.rrect(180, 230, 580, 262, tint(TEAL, .2), r=12, **F)
    c.stroke(rr(196, 276, 564, 524, 18), "#8fd3d6", w=4, closed=True)
    c.rrect(330, 380, 430, 420, tint(TEAL, .2), r=8, **F)
    leader(c, [(660, 110), (660, 250)], ORANGE, w=14, head=42)
    hand(c, 380, 62, 16, 90, "grip", SKIN[1])
    c.tube([(380, -40), (380, 24)], 50, 44, RED, **F)
    backpack(c, 96, 560, 240, ORANGE)
    [marks(c, x, y, a, 16, 40, 3, 24, YELLOW, 6) for x, y, a in ((600, 300, 0),)]


# urban planner = nhà quy hoạch đô thị
@s("Part 4/2024/assets/vocabulary-urban-planner.webp")
def _(c):
    room(c, "#eef0fb")
    c.rrect(250, 40, 780, 520, "#e9f2e4", r=8, **F)
    c.stroke(rr(250, 40, 780, 520, 8), WOOD, w=10, closed=True)
    [c.poly(rect_pts(256, y, 774, y + 26), "#c9cfdf", **F) for y in (180, 350)]
    [c.poly(rect_pts(x, 46, x + 26, 514), "#c9cfdf", **F) for x in (410, 600)]
    for x0, y0, x1, y1 in ((262, 52, 404, 174), (442, 52, 594, 174), (632, 52, 768, 174), (262, 212, 404, 344), (632, 212, 768, 344), (262, 382, 404, 508), (442, 382, 594, 508), (632, 382, 768, 508)):
        [c.poly(rect_pts(x0 + 8 + i * 45, y0 + 10 + j * 56, x0 + 44 + i * 45, y0 + 52 + j * 56), (BLUE, "#f2b48a", "#d9c9f2", "#a9b9da")[(i + j + x0) % 4], **F) for i in range(3) for j in range(2) if x0 + 44 + i * 45 < x1]
    c.rrect(436, 206, 600, 350, "#8fd08a", r=10, **F)
    [bush_tree(c, x, y, 62) for x, y in ((468, 274), (560, 272), (480, 340), (560, 342))]
    c.oval(516, 304, 22, 14, "#6db6ea", **F)
    ring(c, 518, 278, 106, 96, RED, 8)
    f = who(c, "fay", 150, 588, 430, "hip", (28, -7, "point"), "happy", look=.8, role="lady", jacket=ORANGE)
    c.tube([(80, 470), (110, 360)], 11, 11, "#cfe0f3", **F)


# packet = gói, túi nhỏ đựng đồ vật hoặc tài liệu
@s("Part 4/2024/assets/vocabulary-packet.webp")
def _(c):
    room(c, "#e6f1ee")
    f = who(c, "ivy", 160, 588, 420, (12, 8, "grip"), (24, 2, "grip"), "happy", look=.8, role="lady")
    def pk(x, y, k, a=0):
        with turn(c, x, y, a):
            [c.rrect(x - 40 * k + i * 22 * k, y - (74 - i * 9) * k, x + 6 * k + i * 22 * k, y, col, r=3, **F) for i, col in enumerate((WHITE, "#cfe6f5", "#ffe8a3"))]
            c.rrect(x - 50 * k, y - 40 * k, x + 50 * k, y + 62 * k, "#e9b872", r=5, **F)
            c.rrect(x - 34 * k, y - 8 * k, x + 34 * k, y + 28 * k, WHITE, r=4, **F)
            c.text((x, y + 11 * k), "INFO", int(24 * k), color=NAVY)
    (a, b), (x, y) = f["hands"]
    pk(a - 6, b - 10, .8, -6)
    pk(a - 10, b - 30, .8, 4)
    pk(x + 40, y - 6, 1.25, 6)
    [who(c, n, q, 590, h, l, r_, "happy", look=-.8) for n, q, h, l, r_ in (("boy", 420, 290, (15, -8, "open"), "down"),)]
    for n, q, h in (("girl", 560, 280), ("kid", 690, 280)):
        g = who(c, n, q, 590, h, "read", "read", "happy", look=-.4)
        (p, w), (p2, w2) = g["hands"]
        pk((p + p2) / 2, w - 4, .8)


# handrails = tay vịn cầu thang hoặc dốc
@s("Part 4/2024/assets/vocabulary-handrails.webp")
def _(c):
    room(c, "#eef0fb", "#d9c3a5", 560)
    ts = stairs(c, 200, 570, 560, 340, 6, "#b9c2d8")
    w, h = 560 / 6, 340 / 6
    [seg(c, 200 + (i + .5) * w, 570 - (i + 1) * h, 200 + (i + .5) * w, 570 - (i + 1) * h - 150, STEEL, 9) for i in range(6)]
    c.stroke([(150, 420 + 0), (200 + .5 * w, 570 - h - 150), (200 + 5.5 * w, 570 - 6 * h - 150), (790, 70)], ORANGE, w=24, smooth=False)
    f = who(c, "nan", 350, 570 - 2 * h, 330, "hip", (18, 3, "grip"), "happy", look=.8, legs="walk")
    x, y = f["hands"][1]
    hand(c, x, y, 3.6, 0, "grip", SKIN[0])
    marks(c, x, y, -70, 24, 46, 5, 34, RED, 6)


# royal inhabitant = cư dân hoàng gia (thành viên hoàng tộc sống tại nơi đó)
@s("Part 4/2024/assets/vocabulary-royal-inhabitant.webp")
def _(c):
    outdoor(c, 470, sun_=(80, 70), clouds=((250, 60, .8),))
    castle(c, 480, 480, 520, "#d9cfe8")
    c.poly([(330, 480), (560, 480), (680, 605), (210, 605)], RED, **F)
    P = (("pop", 330, 420, PURPLE), ("nan", 470, 390, "#c94a55"), ("girl", 590, 260, PINK))
    for n, x, h, col in P:
        f = who(c, n, x, 590, h, "wave" if x < 400 else "down", "down" if x < 400 else "wave", "happy", look=(420 - x) / 300, coat=col, **({} if n != "girl" else {}))
        u = f["u"]
        c.shape([(x - 8 * u, f["sy"] - 3 * u), (x + 8 * u, f["sy"] - 3 * u), (x + 10 * u, f["sy"] + 5 * u), (x, f["sy"] + 8 * u), (x - 10 * u, f["sy"] + 5 * u)], "#f6f3ea", **F)
        [c.oval(x + a * u, f["sy"] + b * u, .8 * u, 1.1 * u, DARK, **F) for a, b in ((-6, 2), (-2, 4), (2, 4), (6, 2))]
        crown(c, x, f["top"][1] + 3 * u * (1.3 if n == "girl" else 1), 14 * u * (1.35 if n == "girl" else 1))


# century = thế kỷ (một khoảng thời gian 100 năm)
@s("Part 4/2024/assets/vocabulary-century.webp")
def _(c):
    blob(c)
    seg(c, 90, 430, 710, 430, "#c3cade", 16)
    seg(c, 90, 430, 710, 430, ORANGE, 16)
    [seg(c, 90 + i * 62, 412, 90 + i * 62, 448, WHITE if 0 < i < 10 else NAVY, 5) for i in range(11)]
    [(c.oval(x, 430, 24, 24, NAVY, **F), c.text((x, 494), t, 56, color=NAVY)) for x, t in ((90, "1900"), (710, "2000"))]
    c.text((400, 130), "100", 150, color=RED)
    c.text((400, 236), "YEARS", 60, color=NAVY)
    curve(c, (120, 380), (680, 380), -84, RED, 11, 32)
    c.rrect(70, 296, 170, 340, "#8d5a3c", r=6, **F)
    c.poly([(96, 296), (104, 262), (160, 262), (160, 296)], "#6d4a34", **F)
    [(c.oval(x, 344, 17, 17, DARK, **F), c.oval(x, 344, 7, 7, GOLD, **F)) for x in (92, 150)]
    car(c, 700, 360, 150, BLUE)


# playwright = nhà viết kịch
@s("Part 4/2024/assets/vocabulary-playwright.webp")
def _(c):
    full(c, "#efe0c9", "#a86d48", 500)
    f = behind(c, "gus", 250, 450, 470, "front", (15, 13, "grip"), "think", look=.7, top="#3a2f45", glasses=False, beard=True, hair="#6d4a34")
    u = f["u"]
    [c.oval(250 + a * u, f["sy"] - 1.6 * u, 2.6 * u, 2.6 * u, WHITE, **F) for a in (-8, -5.4, -2.8, 0, 2.8, 5.4, 8)]
    desk(c, 40, 450, 560, "#8d5a3c", 595)
    c.shape([(230, 452), (420, 430), (450, 448), (260, 474)], "#fff6dc", **F)
    x, y = f["hands"][1]
    c.stroke([(x - 14, y + 30), (x + 6, y - 6), (x + 40, y - 80)], "#8b93ad", w=5, smooth=True)
    c.shape([(x + 6, y - 8), (x + 34, y - 100), (x + 66, y - 124), (x + 52, y - 50), (x + 18, y - 2)], "#dfe9f8", **F)
    c.rrect(480, 412, 524, 450, NAVY, r=6, **F)
    c.rrect(490, 400, 514, 414, DARK, r=3, **F)
    [c.rrect(76, 450 - 20 * (i + 1), 170, 450 - 20 * i - 2, col, r=3, **F) for i, col in enumerate((RED, GREEN, BLUE))]
    thought(c, 590, 170, 370, 270, (330, 150))
    c.rrect(470, 90, 710, 250, "#4a3f6b", r=5, **F)
    c.poly(rect_pts(470, 222, 710, 250), "#b9774a", **F)
    [c.shape([(x0, 88), (x0 + d * 44, 88), (x0 + d * 30, 170), (x0 + d * 12, 230), (x0, 230)], RED, **F) for x0, d in ((470, 1), (710, -1))]
    c.rrect(466, 78, 714, 102, RED, r=6, **F)
    who(c, "kim", 550, 236, 110, "cheer", "down", "happy", look=.8, skirt=GOLD, top=GOLD)
    who(c, "hal", 630, 236, 114, "chest", "down", "love", look=-.8)


# clogged oil filter = bộ lọc dầu bị tắc
@s("Part 4/2024/assets/vocabulary-clogged-oil-filter.webp")
def _(c):
    room(c, "#e6f0f2")
    desk(c, 200, 470, 780, STEEL, 590)
    for x, col, pl, ok in ((330, "#4a4038", "#2f2822", 0), (620, "#dfe6f2", "#fff3cf", 1)):
        c.rrect(x - 84, 250, x + 84, 470, pl, r=10, **F)
        [c.rrect(x - 78 + i * 20, 260, x - 68 + i * 20, 462, tint(pl, .16), r=4, **F) for i in range(8)]
        c.rrect(x - 98, 226, x + 98, 262, col if ok else "#5d5148", r=10, **F)
        c.rrect(x - 98, 450, x + 98, 478, col if ok else "#5d5148", r=10, **F)
        c.oval(x, 238, 34, 9, DARK, **F)
        (okc if ok else noc)(c, x + 84, 200, 36)
    c.shape([(240, 280), (290, 262), (380, 270), (420, 262), (414, 330), (396, 380), (372, 330), (346, 410), (316, 340), (290, 392), (262, 340)], "#17130f", **F)
    [c.shape([(x, y), (x + 9, y + 24), (x, y + 36), (x - 9, y + 24)], "#17130f", **F) for x, y in ((290, 490), (346, 500), (396, 486))]
    c.oval(340, 566, 90, 14, "#17130f", **F)
    f = who(c, "max", 110, 588, 420, "head", (19, 2, "point"), "surprised", look=.8, role="mechanic")


# showroom = phòng trưng bày
@s("Part 4/2024/assets/vocabulary-showroom.webp")
def _(c):
    full(c, "#e9eef8", "#c9d1e3", 420)
    c.poly(rect_pts(40, 40, 760, 300), "#cfe6f5", **F)
    [c.poly(rect_pts(x - 6, 40, x + 6, 300), WHITE, **F) for x in (40, 280, 520, 760)]
    [c.poly([(x - 18, 0), (x + 18, 0), (x + 110, 470), (x - 110, 470)], "#fff6cf", **F) for x in (400,)]
    [c.rrect(x - 26, 0, x + 26, 16, DARK, r=5, **F) for x in (220, 400, 580)]
    c.oval(400, 480, 260, 46, "#aab4cc", **F)
    c.oval(400, 466, 260, 46, WHITE, **F)
    car(c, 400, 470, 400, RED)
    sparkles(c, [(250, 290), (560, 300), (600, 380)], YELLOW, 18)
    who(c, "hal", 110, 590, 380, "hip", "give", "happy", look=.8, role="suit")
    who(c, "di", 640, 590, 360, "clap", "clap", "love", look=-.8)
    who(c, "bo", 735, 590, 370, "chin", "down", "happy", look=-.8)
    tag(c, 560, 440, "$", GREEN, 34)


# sample = thử, lấy mẫu
@s("Part 4/2024/assets/vocabulary-sample.webp")
def _(c):
    room(c, "#fdf0dc")
    c.rrect(40, 60, 760, 130, GREEN, r=8, **F)
    c.text((400, 97), "FREE - TRY ONE!", 48, color=WHITE)
    behind(c, "eva", 230, 400, 370, "front", "give", "happy", look=.8, role="clerk")
    desk(c, 60, 400, 460, WHITE, 585, None)
    for i in range(5):
        x = 95 + i * 62
        c.poly([(x - 20, 366), (x + 20, 366), (x + 14, 398), (x - 14, 398)], (RED, BLUE, ORANGE, PURPLE, TEAL)[i], **F)
        c.oval(x, 366, 20, 7, "#f7e3b8", **F)
        seg(c, x + 4, 364, x + 14, 326, "#c98a4e", 4)
    f = who(c, "gus", 640, 588, 430, (9, -8.5, "grip", -18), "hip", "yum", look=-.6)
    mx, my = mouth(f)
    x, y = f["hands"][0]
    seg(c, x - 6, y + 2, mx - 14, my + 1, "#c98a4e", 6)
    c.rrect(mx - 34, my - 13, mx - 4, my + 13, "#f2b04a", r=6, **F)
    hand(c, x - 13, y + 5, 4.3, -18, "grip", SKIN[0])
    heart(c, 740, 200, 24)
    heart(c, 700, 160, 15, PINK)


# melt the snow = làm tan tuyết
@s("Part 4/2024/assets/vocabulary-melt-the-snow.webp")
def _(c):
    full(c, "#bfe3f7", "#f3f8fd", 420)
    c.glow(640, 110, 170, "#ffe08a", .8)
    sun(c, 640, 110, 64, YELLOW)
    mountain(c, 170, 430, 420, 300, "#9ab0d0")
    mountain(c, 430, 430, 320, 210, "#aebfdb")
    c.shape([(430, 605), (460, 520), (560, 470), (700, 480), (810, 440), (810, 605)], GRASS, **F)
    [flower(c, x, 586, 60, col) for x, col in ((640, RED), (730, YELLOW))]
    snowman(c, 300, 570, 330, 1)
    [c.shape([(x, y), (x + 8, y + 20), (x, y + 30), (x - 8, y + 20)], "#6db6ea", **F) for x, y in ((226, 440), (380, 470), (300, 330), (352, 390), (246, 500))]
    [c.stroke([(x, 180 + i * 3), (x - 34, 236 + i * 4), (x - 70, 290)], ORANGE, w=9) for i, x in enumerate((580, 620, 660))]


# fastening all restraints = thắt chặt tất cả dây đai an toàn
@s("Part 4/2024/assets/vocabulary-fastening-all-restraints.webp")
def _(c):
    outdoor(c, 400, sun_=None, clouds=((120, 70, .9), (420, 50, .7)))
    c.stroke([(-20, 340), (120, 200), (260, 120), (380, 210), (470, 360), (620, 250), (820, 300)], "#c3cade", w=14, smooth=True)
    [seg(c, x, y, x, 480, "#d3dbea", 8) for x, y in ((120, 200), (260, 124), (380, 210), (620, 252))]
    c.poly(rect_pts(-5, 520, 805, 605), "#8b93ad", **F)
    c.poly(rect_pts(-5, 510, 805, 526), DARK, **F)
    R = [behind(c, n, x, 440, 300, (9.6, -2, "grip", -62, 1), (9.6, -2, "grip", -118, -1), "happy", look=.4) for n, x in (("di", 150), ("cy", 280), ("bo", 410))]
    c.shape([(40, 380), (80, 420), (490, 420), (550, 450), (540, 520), (60, 520)], RED, **F)
    [c.oval(x, 520, 26, 26, DARK, **F) for x in (130, 450)]
    [c.stroke([(x - 50, 296), (x - 42, 380), (x + 42, 380), (x + 50, 296)], YELLOW, w=17, smooth=True) for x in (150, 280, 410)]
    [regrip(c, q) for q in R]
    [okc(c, x, 190, 26) for x in (150, 280)]
    f = who(c, "jo", 640, 590, 440, (26, 9, "grip"), "hip", "happy", look=-.9, role="clerk", hat_="cap")
    x, y = f["hands"][0]
    seg(c, 460, 296, x + 4, y, YELLOW, 17)
    hand(c, x + 16, y - 2, 4.6, 186, "grip", SKIN[3])
    leader(c, [(410, 150), (410, 216)], ORANGE, w=14, head=36)


# restraint = vật cố định, dây đai; sự kiềm chế
@s("Part 4/2024/assets/vocabulary-restraint.webp")
def _(c):
    full(c, "#e4ebf8")
    c.stroke([(-20, 200), (160, 90), (400, 60), (640, 90), (820, 200)], "#c9d3e8", w=20, smooth=True)
    c.rrect(190, 40, 610, 590, NAVY, r=70, **F)
    c.rrect(230, 80, 570, 560, "#5b6cb8", r=56, **F)
    f = behind(c, "leo", 400, 540, 620, "down", "down", "laugh", look=0)
    u = f["u"]
    sy = f["sy"]
    [c.stroke([(400 + k * 9 * u, sy - 8 * u), (400 + k * 9 * u, sy + 6 * u), (400 + k * 4 * u, sy + 20 * u)], ORANGE, w=44, smooth=True) for k in (-1, 1)]
    [c.stroke([(400 + k * 15 * u, sy + 38 * u), (400 + k * 3 * u, sy + 23 * u)], ORANGE, w=36) for k in (-1, 1)]
    c.rrect(400 - 6 * u, sy + 15 * u, 400 + 6 * u, sy + 27 * u, DARK, r=12, **F)
    c.rrect(400 - 3 * u, sy + 18 * u, 400 + 3 * u, sy + 24 * u, RED, r=6, **F)
    c.rrect(200, 540, 600, 605, NAVY, r=20, **F)
    [marks(c, 400, sy + 21 * u, a, 56, 84, 3, 24, YELLOW, 8) for a in (0, 180)]
    okc(c, 690, 130, 44)
    lock(c, 690, 260, 60)


# burst = vỡ tung, bùng phát
@s("Part 4/2024/assets/vocabulary-burst.webp")
def _(c):
    full(c, "#dfe7f2", "#a9b7cf", 470)
    [c.rrect(x0, 168, x1, 250, "#5f6c8c", r=6, **F) for x0, x1 in ((-20, 316), (452, 820))]
    [c.rrect(x0, 180, x1, 198, "#8593b5", r=6, **F) for x0, x1 in ((-20, 300), (470, 820))]
    [c.rrect(x, 154, x + 30, 264, "#454f6b", r=5, **F) for x in (90, 600, 720)]
    c.poly([(300, 168), (344, 150), (330, 186), (366, 200), (334, 214), (350, 262), (300, 250)], "#5f6c8c", **F)
    c.poly([(468, 168), (424, 148), (440, 188), (404, 204), (438, 216), (420, 266), (468, 250)], "#5f6c8c", **F)
    [c.stroke(p, "#5fb0ea", w=w, smooth=True) for w, p in ((26, [(384, 210), (384, 120), (380, 30)]), (20, [(376, 210), (330, 90), (250, 40)]), (20, [(394, 210), (440, 90), (520, 40)]), (34, [(384, 210), (384, 340), (380, 520)]), (24, [(374, 214), (300, 330), (270, 520)]), (24, [(394, 214), (470, 330), (500, 520)]))]
    [c.oval(x, y, r, r, "#5fb0ea", **F) for x, y, r in ((200, 70, 11), (170, 120, 8), (570, 70, 11), (600, 110, 8), (300, 30, 8), (450, 26, 9), (230, 400, 10), (540, 400, 10))]
    [c.poly(rot([(384 + 96, 204 - 8), (384 + 150, 204), (384 + 96, 204 + 8)], 384, 204, a), ORANGE, **F) for a in (-30, 30, 150, 210)]
    c.shape([(-20, 520), (120, 500), (400, 512), (650, 498), (820, 520), (820, 605), (-20, 605)], "#5fb0ea", **F)
    f = who(c, "gus", 680, 596, 330, "head", "head", "shout", look=-.8)
    drops(c, f, -1)
    c.poly(rect_pts(600, 548, 760, 605), "#5fb0ea", **F)
    bucket(c, 110, 550, 90, RED)
    c.poly(rect_pts(40, 534, 180, 605), "#5fb0ea", **F)


# undergoing = đang trải qua, đang tiến hành
@s("Part 4/2024/assets/vocabulary-undergoing.webp")
def _(c):
    outdoor(c, 460, sun_=None, clouds=((90, 60, .8),))
    tower(c, 330, 540, 380, 400, "#dfe8f6", 7, 6, win="#a9c6f2")
    c.rrect(280, 60, 380, 150, WHITE, r=8, **F)
    c.poly(rect_pts(319, 70, 341, 140), RED, **F)
    c.poly(rect_pts(295, 94, 365, 116), RED, **F)
    [seg(c, x, 130, x, 540, ORANGE, 9) for x in (340, 435, 530)]
    [seg(c, 330, y, 545, y, WOOD, 13) for y in (220, 330, 440)]
    [seg(c, x0, y0, x1, y1, ORANGE, 5) for x0, y0, x1, y1 in ((340, 440, 435, 330), (435, 330, 530, 220), (435, 540, 530, 440), (340, 330, 435, 220))]
    [who(c, n, x, y, 100, l, r, "happy", look=-.8, role="worker") for n, x, y, l, r in (("max", 390, 214, "wave", "hip"), ("bo", 480, 324, "point", "down"), ("eva", 390, 434, "hip", "up"))]
    c.rrect(560, 60, 780, 190, WHITE, r=14, **F)
    c.text((670, 100), "60%", 54, color=ORANGE)
    progress(c, 584, 150, 756, .6, 26, ORANGE)
    who(c, "ivy", 670, 588, 370, "point", (12, 8, "grip"), "smile", look=-.8, role="lady", hat_="hard")
    barrier(c, 20, 300, 560, 30)


# case for your jewelry = hộp đựng trang sức
@s("Part 4/2024/assets/vocabulary-case-for-your-jewelry.webp")
def _(c):
    full(c, "#fbeef3", "#c98a5e", 440)
    c.poly([(150, 300), (190, 90), (610, 90), (650, 300)], "#8d3a5c", **F)
    c.poly([(180, 288), (214, 112), (586, 112), (620, 288)], "#e08aa8", **F)
    c.rrect(140, 296, 660, 520, "#8d3a5c", r=14, **F)
    c.poly([(160, 308), (640, 308), (626, 400), (174, 400)], "#b3496f", **F)
    [c.rrect(196 + i * 74, 330, 252 + i * 74, 392, "#d46f92", r=8, **F) for i in range(3)]
    [gem(c, 224 + i * 74, 366, 18, col) for i, col in enumerate(("#7fd0f0", RED, "#8fe0a8"))]
    c.rrect(390, 440, 410, 470, GOLD, r=4, **F)
    c.oval(400, 452, 16, 16, GOLD, **F)
    [c.oval(430 + 160 * t, 330 + 62 * math.sin(math.pi * t), 9, 9, "#fdf6ea", **F) for t in [i / 14 for i in range(15)]]
    c.stroke([(300, 150), (320, 220), (400, 262), (480, 220), (500, 150)], GOLD, w=6, smooth=True)
    c.poly([(400, 256), (418, 276), (400, 300), (382, 276)], "#7fd0f0", **F)
    [sparkle(c, x, y, r, "#fff3c0") for x, y, r in ((250, 160, 18), (560, 150, 20), (400, 180, 14))]
    f = who(c, "ivy", 716, 592, 360, (13, 0, "open"), "hip", "love", look=-.8)


# occasion = dịp, sự kiện
@s("Part 4/2024/assets/vocabulary-occasion.webp")
def _(c):
    full(c, "#fdf0dc", "#e3bd92", 490)
    [c.stroke([(-10 + i * 205, 30), (92 + i * 205, 90), (195 + i * 205, 30)], GOLD, w=4, smooth=True) for i in range(4)]
    [c.poly([(20 + i * 51, 44 + 34 * math.sin((i % 4) / 4 * math.pi)), (56 + i * 51, 44 + 34 * math.sin(((i + 1) % 4 or 4) / 4 * math.pi) if (i + 1) % 4 else 44), (38 + i * 51, 100 + 26 * math.sin((i % 4 + .5) / 4 * math.pi))], (RED, YELLOW, GREEN, BLUE, PURPLE)[i % 5], **F) for i in range(15)]
    [balloon(c, x, y, 34, col) for x, y, col in ((60, 200, RED), (120, 160, YELLOW), (740, 200, BLUE), (690, 160, PINK))]
    f = who(c, "ivy", 270, 588, 420, "hip", (13, -10, "grip"), "laugh", look=.7, jacket=None, top="#c94a78", skirt="#c94a78")
    x, y = f["hands"][1]
    glass(c, x + 4, y + 6, 52, .7, "#f7d774", w=12)
    g = who(c, "hal", 530, 588, 430, (13, -10, "grip"), "hip", "laugh", look=-.7, role="suit", jacket=DARK)
    X, Y = g["hands"][0]
    glass(c, X - 4, Y + 6, 52, .7, "#f7d774", w=12)
    marks(c, (x + X) / 2, y - 50, -90, 20, 48, 5, 34, ORANGE, 6)
    cal(c, 400, 200, 130, 120, {8: "o"}, title="JUNE", cols=5, rows=4)
    desk(c, 330, 470, 470, WHITE, 588, None)
    cake(c, 400, 470, 100, 3)


# At a recent well-attended public comment meeting = Tại một cuộc họp lấy ý kiến công chúng được đông đảo người tham dự gần đây
@s("Part 4/2024/assets/vocabulary-public-comment-meeting.webp")
def _(c):
    room(c, "#eef0fb", "#d9c3a5", 420)
    board(c, 270, 30, 530, 170)
    tower(c, 340, 160, 60, 100, BLUE, 3, 4)
    [bush_tree(c, x, 160, 60) for x in (410, 460)]
    [behind(c, n, x, 280, 190, "front", l, "smile", look=(400 - x) / 400, role=r) for n, x, l, r in (("hal", 260, "front", "suit"), ("ivy", 400, "chin", "lady"), ("gus", 540, "front", "suit"))]
    desk(c, 170, 280, 630, WOOD, 380)
    [c.rrect(x - 34, 296, x + 34, 322, WHITE, r=3, **F) for x in (260, 400, 540)]
    for y, h, n, sd in ((470, 84, 13, 3), (530, 96, 12, 6)):
        crowd(c, y, n, h, sd, 10, 330)
        crowd(c, y, n, h, sd + 1, 480, 790)
    crowd(c, 606, 6, 116, 9, 0, 330, up=(1, 4))
    crowd(c, 606, 6, 116, 4, 480, 800, up=(2, 5))
    f = who(c, "nan", 405, 596, 270, "point", (9, -3, "grip"), "shout", look=.4)
    x, y = f["hands"][1]
    seg(c, 440, y + 6, 440, 590, DARK, 6)
    mic(c, 440, y - 8, 44, -10)
    say(c, 660, 80, 160, 96, (590, 150))
    [seg(c, 612, 60 + i * 22, 706 - i * 20, 60 + i * 22, STEEL, 8) for i in range(3)]


# neat = gọn gàng, ngăn nắp
@s("Part 4/2024/assets/vocabulary-neat.webp")
def _(c):
    split(c, "#dfe5f2", "#e4f5ea")
    for X, ok in ((0, 0), (404, 1)):
        c.rrect(X + 40, 130, X + 360, 560, WOOD, r=6, **F)
        [c.rrect(X + 54, y0, X + 346, y1, "#f6ead8", r=3, **F) for y0, y1 in ((144, 280), (294, 420), (434, 546))]
        if ok:
            [c.rrect(X + 66 + i * 30, 176 - (i % 2) * 0, X + 92 + i * 30, 280, (RED, ORANGE, YELLOW, GREEN, TEAL, BLUE, PURPLE)[i], r=3, **F) for i in range(7)]
            plant(c, X + 312, 280, 80)
            [c.rrect(X + 66 + j * 94, 420 - 20 * (i + 1), X + 146 + j * 94, 420 - 20 * i - 3, col, r=8, **F) for j, col in enumerate((BLUE, PINK, GREEN)) for i in range(5)]
            [box(c, X + 110 + i * 92, 546, 76, 70) for i in range(3)]
            sparkles(c, [(X + 30, 110), (X + 372, 200), (X + 380, 420)], YELLOW, 20)
        else:
            r = random.Random(2)
            [c.rrect(X + 80 + i * 40, 230 - (i % 3) * 22, X + 146 + i * 40, 252 - (i % 3) * 22, col, r=3, angle=r.randrange(-60, 60), **F) for i, col in enumerate((RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE))]
            [c.shape([(X + 70 + i * 60, 420), (X + 66 + i * 60, 370 - (i % 2) * 20), (X + 110 + i * 60, 346), (X + 150 + i * 56, 380), (X + 140 + i * 56, 424)], col, **F) for i, col in enumerate((BLUE, PINK, GREEN, ORANGE))]
            [c.shape([(X + 60, 580), (X + 90, 520), (X + 180, 500), (X + 230, 540), (X + 330, 520), (X + 370, 580)], PURPLE, **F)]
            shirt(c, X + 300, 540, 90, RED)
            shirt(c, X + 120, 556, 90, TEAL)
            shirt(c, X + 360, 470, 60, YELLOW)
        (okc if ok else noc)(c, X + 200, 66, 42)


# laundry = quần áo cần giặt, việc giặt đồ
@s("Part 4/2024/assets/vocabulary-laundry.webp")
def _(c):
    room(c, "#e4f1f6", "#b9cdd9")
    washer(c, 590, 570, 260)
    c.rrect(130, 430, 370, 570, "#8fd0a4", r=20, **F)
    [c.rrect(154 + i * 42, 460, 174 + i * 42, 540, "#5fae7a", r=8, **F) for i in range(5)]
    [c.shape([(x - 62, 440), (x - 50, y), (x, y - 26), (x + 54, y + 6), (x + 62, 440)], col, **F) for x, y, col in ((190, 380, BLUE), (310, 376, RED), (250, 340, YELLOW), (220, 396, PURPLE), (290, 402, ORANGE))]
    c.rrect(116, 424, 384, 448, "#6dbb88", r=12, **F)
    c.oval(214, 380, 10, 8, BROWN, **F)
    c.oval(312, 370, 12, 9, BROWN, **F)
    jeans(c, 372, 470, 50, 90, NAVY)
    f = who(c, "di", 440, 580, 420, (17, 12, "grip"), (22, 16, "grip"), "happy", look=.6)
    x, y = f["hands"][1]
    shirt(c, x + 20, y + 34, 80, ORANGE)
    [c.oval(a, b, r_, r_, WHITE, **F) for a, b, r_ in ((500, 220, 14), (540, 180, 20), (620, 200, 16), (670, 160, 12))]


# paperback = sách bìa mềm
@s("Part 4/2024/assets/vocabulary-paperback.webp")
def _(c):
    blob(c)
    c.text((214, 78), "$7", 60, color=GREEN)
    c.text((590, 78), "$22", 60, color=STEEL)
    [c.stroke([(70, 250 + i * 7), (150, 188 + i * 7), (220, 170 + i * 7), (290, 188 + i * 7), (370, 250 + i * 7)], ORANGE if i in (0, 1, 13, 14) else ("#fff6dc" if i % 2 else "#e9dcb8"), w=8, smooth=True) for i in range(15)]
    hand(c, 72, 300, 15, 60, "grip", SKIN[1], -1)
    hand(c, 368, 300, 15, 120, "grip", SKIN[1])
    [c.tube([(x0, 420), (x1, 344)], 44, 38, TEAL, **F) for x0, x1 in ((20, 52), (420, 388))]
    [c.rrect(450, y, 730, y + 22, "#7a2f3a", r=5, **F) for y in (180, 300)]
    c.rrect(450, 180, 478, 322, "#5a2029", r=8, **F)
    c.poly(rect_pts(474, 202, 716, 300), "#fff6dc", **F)
    [seg(c, 478, 212 + i * 13, 716, 212 + i * 13, "#e9dcb8", 3) for i in range(7)]
    c.rrect(150, 440, 270, 590, ORANGE, r=4, **F)
    c.rrect(166, 462, 254, 500, "#fff6dc", r=3, **F)
    c.text((210, 482), "NOVEL", 24, color=ORANGE)
    c.oval(210, 540, 24, 24, YELLOW, **F)
    c.rrect(530, 420, 670, 592, "#7a2f3a", r=6, **F)
    c.rrect(530, 420, 552, 592, "#5a2029", r=6, **F)
    c.rrect(568, 446, 656, 488, GOLD, r=3, **F)
    c.text((612, 468), "NOVEL", 24, color="#5a2029")
    c.oval(612, 536, 26, 26, GOLD, **F)
    okc(c, 300, 450, 30)


# overhaul = sự đại tu, cải tổ toàn diện
@s("Part 4/2024/assets/vocabulary-overhaul.webp")
def _(c):
    room(c, "#e6ecf2", "#aab7cb", 400)
    car(c, 590, 390, 340, BLUE)
    c.poly([(690, 296), (744, 170), (766, 178), (724, 306)], tint(BLUE, .18), **F)
    [c.oval(x, y, r, r, "#c3cade", **F) for x, y, r in ((700, 150, 18), (680, 116, 24), (712, 80, 28))]
    f = who(c, "max", 170, 500, 400, "hip", (18, 2, "grip"), "think", look=.7, role="mechanic")
    x, y = f["hands"][1]
    wrench(c, x + 3, y - 4, 92, -50)
    c.poly([(250, 450), (780, 450), (800, 590), (230, 590)], "#eef3fc", **F)
    cog(c, 310, 500, 34, STEEL)
    c.oval(310, 500, 11, 11, "#eef3fc", **F)
    cog(c, 370, 550, 26, ORANGE)
    c.oval(370, 550, 9, 9, "#eef3fc", **F)
    [(c.rrect(424 + i * 46, 474, 456 + i * 46, 512, "#8b93ad", r=4, **F), seg(c, 440 + i * 46, 512, 440 + i * 46, 546, STEEL, 10), c.oval(440 + i * 46, 552, 12, 12, STEEL, **F)) for i in range(4)]
    c.rrect(616, 466, 740, 556, "#717a96", r=8, **F)
    [c.oval(646 + i * 32, 494, 12, 12, DARK, **F) for i in range(3)]
    [c.oval(646 + i * 32, 530, 7, 7, YELLOW, **F) for i in range(3)]
    toolbox(c, 90, 586, 120, RED)
    ring(c, 270, 560, 18, 18, STEEL, 7)


# acoustics = âm thanh học, chất lượng âm thanh (của phòng)
@s("Part 4/2024/assets/vocabulary-acoustics.webp")
def _(c):
    full(c, "#4a3f6b", "#8d5a3c", 470)
    c.poly([(0, 0), (800, 0), (640, 90), (160, 90)], "#b98a5e", **F)
    c.poly([(0, 0), (160, 90), (160, 470), (0, 560)], "#a5704a", **F)
    c.poly([(800, 0), (640, 90), (640, 470), (800, 560)], "#a5704a", **F)
    [c.poly([(x, 0), (x + 40, 0), (x * .6 + 184, 90), (x * .6 + 160, 90)], "#c99a6a", **F) for x in (80, 280, 480, 640)]
    strum(c, "ivy", 230, 540, 330, "laugh", look=.5, top=RED, bottom=DARK, jacket=None)
    for p in ([(300, 330), (400, 100), (520, 330)], [(300, 380), (600, 250), (540, 400)], [(300, 420), (520, 430)]):
        c.stroke(p, "#7fd8ff", w=7)
        q, r_ = p[-2], p[-1]
        leader(c, [((q[0] + r_[0]) / 2, (q[1] + r_[1]) / 2), r_], "#7fd8ff", w=7, head=26)
    [note(c, x, y, z, YELLOW) for x, y, z in ((330, 190, 32), (440, 300, 28), (570, 170, 30))]
    [who(c, n, x, 594, 270, "clap", "clap", fc, look=-.8) for n, x, fc in (("gus", 560, "happy"), ("di", 650, "love"), ("jo", 740, "laugh"))]
