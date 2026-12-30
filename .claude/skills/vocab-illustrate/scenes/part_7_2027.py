"""Cảnh vẽ cho Part 7/2027/assets (3 cảnh)."""
from common import *


# standing water = nước đọng
@s("Part 7/2027/assets/vocabulary-standing-water.webp")
def _(c):
    full(c, "#e6f1ee", "#d99a5b", 400)
    [seg(c, 0, y, 800, y, "#d3e3de", 3) for y in (80, 160, 240, 320)]
    [seg(c, x + (40 if j % 2 else 0), j * 80, x + (40 if j % 2 else 0), j * 80 + 80, "#d3e3de", 3) for x in range(0, 800, 120) for j in range(5)]
    c.poly(rect_pts(-5, 386, 805, 410), tint(WOOD, .16), **F)
    [c.stroke([(0, y), (300, y - 6), (800, y + 4)], tint(WOOD, .1), w=3, smooth=True) for y in (450, 500, 560)]
    c.rrect(40, 356, 260, 400, "#c3cee6", r=10, **F)
    c.rrect(56, 366, 244, 400, "#9fb0cb", r=8, **F)
    c.stroke([(150, 366), (150, 230), (180, 196), (224, 206), (232, 250)], STEEL, w=20, smooth=True)
    [c.shape([(232, y), (240, y + 18), (232, y + 28), (224, y + 18)], "#6db6ea", **F) for y in (270, 312)]
    c.shape([(230, 500), (280, 450), (380, 436), (500, 446), (560, 490), (530, 550), (400, 568), (290, 556)], "#8fcdf0", **F)
    c.shape([(262, 500), (300, 466), (390, 454), (480, 462), (520, 490), (490, 530), (400, 546), (310, 536)], "#b3dff7", **F)
    [c.stroke([(x, y), (x + 60, y - 4)], WHITE, w=6) for x, y in ((320, 486), (400, 510))]
    c.shape([(500, 440), (640, 420), (680, 470), (650, 540), (530, 548), (480, 500)], YELLOW, **F)
    [c.stroke([(510 + i * 34, 446 + i), (520 + i * 34, 540 - i * 3)], "#e0a93a", w=4) for i in range(5)]
    hand(c, 612, 462, 17, 200, "grip", SKIN[1])
    c.tube([(830, 300), (660, 430)], 74, 54, TEAL, **F)


# outpatient service = dịch vụ ngoại trú
@s("Part 7/2027/assets/vocabulary-outpatient-service.webp")
def _(c):
    outdoor(c, 440, sun_=(420, 70), clouds=((560, 60, .7),))
    c.rrect(20, 130, 280, 500, "#eef3fc", r=6, **F)
    c.rrect(10, 114, 290, 142, TEAL, r=6, **F)
    c.rrect(104, 40, 196, 126, WHITE, r=8, **F)
    c.poly(rect_pts(138, 50, 162, 116), RED, **F)
    c.poly(rect_pts(117, 71, 183, 95), RED, **F)
    [c.rrect(x, 170, x + 56, 226, "#cfe6f5", r=5, **F) for x in (44, 122, 200)]
    door(c, 90, 500, 96, 200, TEAL, open_=True)
    behind(c, "fay", 212, 420, 270, "wave", "front", "happy", look=.8, role="doctor")
    desk(c, 150, 420, 276, WHITE, 500, None)
    house(c, 690, 500, 190, "#fbe3bd", ORANGE)
    c.stroke([(160, 560), (400, 575), (600, 555), (690, 520)], "#f3ead2", w=34, smooth=True)
    f = who(c, "pop", 450, 576, 330, "wave", (10, 10, "grip"), "happy", look=.8, legs="walk")
    x, y = f["hands"][1]
    bag(c, x, y + 74, 60, 70, WHITE, None)
    c.poly(rect_pts(x - 5, y + 24, x + 5, y + 52), RED, **F)
    c.poly(rect_pts(x - 14, y + 33, x + 14, y + 43), RED, **F)
    clock_(c, 350, 220, 46, 9, 0)
    clock_(c, 640, 220, 46, 11, 0)
    leader(c, [(406, 220), (584, 220)], GREEN, w=11, head=30)
    leader(c, [(540, 470), (610, 470)], ORANGE, w=11, head=30)


# crafting = việc chế tạo, làm thủ công
@s("Part 7/2027/assets/vocabulary-crafting.webp")
def _(c):
    room(c, "#fdf0dc", "#c98a5e", 480)
    c.rrect(500, 90, 780, 108, WOOD, r=4, **F)
    c.rrect(500, 210, 780, 228, WOOD, r=4, **F)
    for x, by, col, w in ((550, 90, TEAL, 50), (640, 90, "#d9775f", 60), (730, 90, BLUE, 48), (560, 210, YELLOW, 56), (650, 210, RED, 48), (735, 210, GREEN, 56)):
        c.shape([(x - w * .3, by - w * 1.1), (x + w * .3, by - w * 1.1), (x + w * .26, by - w * .9), (x + w * .56, by - w * .5), (x + w * .34, by), (x - w * .34, by), (x - w * .56, by - w * .5), (x - w * .26, by - w * .9)], col, **F)
        c.stroke([(x - w * .5, by - w * .5), (x - w * .25, by - w * .6), (x, by - w * .5), (x + w * .25, by - w * .6), (x + w * .5, by - w * .5)], WHITE, w=4, smooth=True)
    f = behind(c, "eva", 300, 470, 480, (6.4, 17.5, "none"), (6.4, 17.5, "none"), "happy", look=.3, role="clerk")
    C = "#c9744e"
    X, Y = 300, 470
    desk(c, 90, 500, 510, WOOD, 598, None)
    c.rrect(X - 22, 484, X + 22, 502, "#8b93ad", r=2, **F)
    c.rrect(X - 116, 470, X + 116, 488, STEEL, r=8, **F)
    c.shape([(X - 40, 344), (X + 40, 344), (X + 34, 364), (X + 74, 410), (X + 50, 470), (X - 50, 470), (X - 74, 410), (X - 34, 364)], C, **F)
    c.oval(X, 344, 42, 11, "#8e4a2c", **F)
    [c.stroke([(X - 66 + abs(i) * 6, 400 + i * 20), (X, 410 + i * 20), (X + 66 - abs(i) * 6, 400 + i * 20)], tint(C, .16), w=5, smooth=True) for i in (0, 1, 2)]
    hand(c, X - 72, 404, 6, 30, "open", SKIN[0], -1)
    hand(c, X + 72, 404, 6, 150, "open", SKIN[0])
    [c.stroke([(X + k * 142, 430), (X + k * 156, 456), (X + k * 142, 482)], ORANGE, w=7, smooth=True) for k in (-1, 1)]
