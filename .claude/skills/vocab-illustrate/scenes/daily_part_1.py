"""Cảnh vẽ cho Daily/Part 1/assets (1 cảnh)."""
from common import *


# squeezing a plastic bottle = bóp chai nhựa
@s("Daily/Part 1/assets/vocabulary-squeezebottle.webp")
def _(c):
    full(c, "#fdeed3")
    c.poly(rect_pts(-5, 470, 805, 605), WOOD, **F)
    plate(c, 330, 520, 420)
    c.rrect(170, 440, 500, 500, "#e0a04f", r=30, **F)
    c.rrect(150, 424, 520, 460, "#c9553d", r=18, **F)
    c.rrect(170, 448, 500, 512, "#eab566", r=30, **F)
    c.stroke([(190 + i * 26, 430 + (i % 2) * 14) for i in range(9)], RED, w=12, smooth=True)
    with turn(c, 470, 230, 218):
        c.shape([(420, 120), (520, 120), (528, 190), (506, 230), (528, 270), (520, 340), (420, 340), (412, 270), (434, 230), (412, 190)], RED, **F)
        c.poly([(440, 120), (500, 120), (480, 50), (460, 50)], WHITE, **F)
        c.rrect(436, 250, 504, 320, WHITE, r=8, **F)
    c.stroke([(394, 360), (392, 400), (398, 430)], RED, w=12, smooth=True)
    hand(c, 520, 200, 17, 200, "grip", SKIN[0])
    c.tube([(830, 120), (570, 190)], 80, 54, BLUE, **F)
    [c.stroke([(a, b), (d, e)], ORANGE, w=7) for a, b, d, e in ((380, 180, 350, 160), (372, 220, 336, 220))]
