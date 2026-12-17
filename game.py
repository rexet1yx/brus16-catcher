import sys
sys.path.insert(0, "Brus-16")
from tools.brus16_lib import *

# Прямоугольник задаётся флагом, координатами, размерами и цветом.
def box(x, y, w, h, color):
    return [1, x, y, w, h, rgb(color)]

scene = (
    box(0, 0, 640, 480, 0x10162e)
    + box(80, 52, 480, 16, 0x303955)
    + box(80, 52, 0, 16, 0xffc857)  # серия попаданий
    + box(0, 424, 640, 4, 0x414c73)
    + box(272, 400, 96, 16, 0x42dbcb)
    + box(96, 88, 16, 16, 0xff885c)
)
r = make_rects()
save_game("game.bin", f"""
def main():
    i = 0
    while i < {len(scene)}:
        poke({RECT_MEM} + i, picture[i])
        i += 1
    score = 0
    x = 272
    drop = 96
    y = 88
    while 1:
        poke({r[4].x}, x)
        poke({r[5].x}, drop)
        poke({r[5].y}, y)
        wait()
        if peek({KEY_MEM + KEY_LEFT}) & (x > 0):
            x -= 8
        if peek({KEY_MEM + KEY_RIGHT}) & (x < 544):
            x += 8
        y += 4 + score
        if y >= 384:
            if (drop < x + 96) & (drop + 16 > x):
                score += 1
            else:
                score = 0
            poke({r[2].w}, score * 96)
            y = 88
            drop += 232
            if drop >= 624:
                drop -= 624
        if score == 5:
            while peek({KEY_MEM + KEY_DOWN}) == 0:
                wait()
            score = 0
            poke({r[2].w}, 0)
            x = 272
picture = {scene}
""")

