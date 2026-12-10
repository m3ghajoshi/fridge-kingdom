"""FRIDGE KINGDOM — Episode 31: "The Lonely King". 40.0s, 1080x1920 @ 30fps.

Variant A: the 2s "FRIDGE KINGDOM" title card first.

Straight on from Ep 30 (the Ice King, stuck upside down in the vent, has claimed Squeak as HIS). The King sighs; one
big tear falls and freezes into a tear-shaped lump on the top shelf. A thought bubble swells and we go inside it:
long ago the King sat alone in a huge empty freezer (a snowball tumbles past). The freezer door's light: the Hand
drops in a rubber duck (Squeak). They play; the King laughs. Squeak bounces too far, SPLOOSH into the ice-cube tray,
and freezes. The King searches and searches as his beard grows, while snow drifts over the tray right behind him.
Pop: back now. The Duck is sitting on the frozen tear. Everyone sniffles; Chip sobs and melts into a puddle; Crumb
mops him up with his scarf. Squeak bounces up the shelves and hugs the King's nose. The King cups it in his hand for
a hug... and freezes it solid (oops). Peep flies up and HAAAHs it free, then swoops down and HAAAHs Dill out of his
ice statue too. Dill shivers... and his eyes slide up to the King's icicle crown. Tiptoe, tiptoe along the top shelf:
he jumps and YOINKs the crown off. Without his crown, the King starts to drip... drip... melt. DUN DUN.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill, hand,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep8 import heart
from ep9 import fat_peep, crumb_bitten, GRAN_HEAD
from ep10 import VENT_X
from ep12 import word, hop
from ep13 import bubble_r
from ep14 import clean_duck
from ep15 import puddle
from ep16 import keyed
from ep19 import frost_shell, icicle, shards, breath_puffs
from ep22 import squeak_duck, SQ_S
from ep23 import draw_chip
import ep26
import ep27
from ep27 import finger, flake, KING_B, KING_D
import ep28
import ep29
from ep29 import king_crown, KING_M, HOLE_Y, KS, GLOW
import ep30
from ep30 import (gran30, arm_path, hand_open, hand_tray, young_king, slot_pos, ripple, PYR_K, PALM_PAT, GSC_P,
                  D0, DI_W, STATUE_TOP, SQ_X, PK, CK)

DUR = 40.0
END_T = 38.5
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
PINK = hexc("#FF8FAB")
WATER = (0.6, 0.84, 1.0)

# ---------------- places ----------------
TEAR_X = VENT_X - KS * 128            # the King's left eye: where the tear falls from, and lands
CR_X, CH_X = 215, 420                 # Crumb (+Peep) and Chip, stepped out of the ice block
NOSE = (VENT_X, HOLE_Y + KS * (D0 - 222))
SQ_HUG = (VENT_X, NOSE[1] + 95)       # Squeak's feet while it hugs the nose
PEEP_UP = (760, 470)
DI_TOP_X0, DI_TOP_X1 = 1010, 660      # Dill tiptoes along the top shelf
DI_AFTER = 850                        # ... and hops back here with the crown

# ---------------- timing ----------------
T_TITLE = 2.0
T_SIGH = 2.2
T_TEAR = (2.55, 3.15)
T_PUFFS = (3.0, 3.6)
T_INTO = (3.6, 4.1)
M_ALONE = 4.1
M_DOOR = 5.5
M_DROP = (5.9, 6.3)
M_SEE = 6.35
M_PLAY = (6.7, 8.6)
M_FLY = (8.6, 9.15)
M_SPLOOSH = 9.15
M_FREEZE = (9.35, 9.75)
M_SEARCH = [9.95, 10.45, 10.95]
T_POP = (11.4, 11.8)
T_SNIFF = 12.0
T_CHIP = (12.8, 13.8)               # Chip sobs and melts into a puddle
T_MOP = (14.0, 15.0)
T_SQ_HOPS = [(15.1, 15.5), (15.5, 16.0), (16.0, 16.6)]
T_HUG = 16.6
T_CUP = (17.6, 18.3)
T_FREEZE = (18.9, 19.3)
T_OOPS = 19.5
T_FLY_UP = (20.1, 21.0)
T_BREATH = (21.1, 22.2)
T_THAW = (21.4, 22.3)
T_SHAKE = 22.4
T_FLY_DN = (22.9, 23.6)
T_BREATH2 = (23.6, 24.3)
T_SHATTER = 24.3
T_BRR = 24.8
T_GLEAM = 25.6
T_GRIN = 26.1
T_TIPTOE = (26.6, 28.3)
T_REACH = 28.3
T_JUMP = (28.6, 29.0)
T_YOINK = 29.0
T_LAND = (29.0, 29.6)
T_GASP = 30.0
T_PROUD = 30.3
T_DRIP1 = 31.3
T_DRIP2 = 32.2
T_MELT = (32.6, 38.0)
T_SPLAT = 34.4
T_DUCK = 36.2
DUNS = (37.5, 37.95)


def in_mem(t):
    return T_INTO[1] <= t < T_POP[0]


# ---------------- title card (variant A) ----------------
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(0.4, *hexc("#4DABF7")); g.add_color_stop_rgb(1, *hexc("#0B2A5B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for j in range(30):
        rnd = random.Random(j)
        flake(c, (rnd.uniform(0, W) + 60 * math.sin(t * 2 + j)) % W, (rnd.uniform(0, H) + t * rnd.uniform(160, 420)) % H, rnd.uniform(10, 24), t + j, 0.9)
    c.save(); c.translate(W / 2, -40 + 150 * ease_out(seg(t, 0.2, 0.9)) + 8 * math.sin(t * 5))
    king_crown(c, 1.3); c.restore()
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 600 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        if i:
            for j in range(9):
                icicle(c, -370 + 92 * j, 8, (50 + 34 * (j % 3)) * ease(seg(t, 0.9, 1.5)), 15)
        c.restore()
    q = ease_out(seg(t, 0.8, 1.2))
    if q > 0:
        c.save(); c.translate(W / 2, 1030 + (1 - q) * 50)
        text(c, "Episode 31:", 0, 0, 60, WHITE, olw=10)
        text(c, "The Lonely King", 0, 105, 110, hexc("#D0EBFF"), outline=INK, olw=16); c.restore()
    # Squeak, hopping, with a little heart
    c.save(); c.translate(W / 2 + 200 * math.sin(t * 3.4), 1700 - abs(math.sin(t * 7)) * 50)
    squeak_duck(c, 0, 0, 1.6, t=t, look=(0, -1), eyes="wide", beak=0.6 * max(0, math.sin(t * 7)))
    c.restore()
    heart(c, W / 2 + 200 * math.sin(t * 3.4) + 130, 1420 - 60 * ((t * 1.3) % 1), 2.0, 1 - (t * 1.3) % 1)


# ---------------- the King (upside down in the vent) ----------------
def king_face31(t):
    f = dict(look=(0.0, 0.0), slit=0.0, squeeze=0.0, mouth=0.0, glow=0.0, brow=0.0, tear=0.0, blink=0.0,
             smile=0.0, oh=0.0, wob=0.0)
    if t < T_PUFFS[0]:                              # wistful sigh; a tear wells up
        f.update(brow=1.0, look=(-0.3, -0.8), slit=0.2)
        f["tear"] = ease(seg(t, T_SIGH, T_TEAR[0]))
        if T_SIGH <= t < T_SIGH + 0.5:
            f["blink"] = 0.6 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.5))
        return f
    if t < T_POP[1]:
        f.update(brow=1.0, look=(-0.5, -1.0), slit=0.2, blink=0.5)
        return f
    if t < T_HUG - 0.4:                             # sniffly
        f.update(brow=1.0, squeeze=0.7 if t < T_SNIFF + 1.2 else 0.0, look=(0.6, 1.0))
        return f
    if t < T_CUP[0]:                                # Squeak hugs his nose: eyes go round
        f.update(brow=0.3, oh=ease(seg(t, T_HUG - 0.4, T_HUG)), look=(0.0, -0.2), slit=0.0)
        return f
    if t < T_FREEZE[0]:                             # happy hug
        f.update(smile=1.0, brow=0.8, tear=0.8)
        return f
    if t < T_SHAKE + 0.5:                           # oops! / watching Peep
        f.update(brow=-0.2, oh=1.0, look=(0.0, -0.3), slit=1.0)
        if T_FLY_UP[0] <= t:
            f["look"] = (0.9, 0.2)
        return f
    if t < T_YOINK:                                 # cooing at Squeak, eyes shut (doesn't see Dill coming)
        f.update(smile=1.0, brow=0.6)
        return f
    if t < T_DRIP1:                                 # YOINK: huh?
        k = ease(seg(t, T_YOINK, T_YOINK + 0.3))
        f.update(oh=0.7 * k, look=(0.5, 1.0), brow=0.3, slit=0.5)
        return f
    # melting: worried, eyes darting
    m = melt_k(t)
    f.update(brow=lerp(0.6, 1.0, m), oh=0.6 + 0.4 * m, look=(0.6 * math.sin(t * 2.5), 0.6 + 0.3 * math.sin(t * 1.7)), slit=0.0, wob=0.4 * m)
    if t >= T_DUCK - 0.1:
        f["look"] = (0.0, 0.0)
    return f


def melt_k(t):
    if t < T_DRIP1:
        return 0.0
    return 0.15 * ease(seg(t, T_DRIP1, T_DRIP2)) + 0.85 * ease(seg(t, *T_MELT))


def head_d(t):
    d = D0
    if T_YOINK <= t < T_YOINK + 0.6:
        d += 30 * math.exp(-(t - T_YOINK) * 6) * math.sin((t - T_YOINK) * 28)
    d += 40 * melt_k(t)
    return d


def crown_on(t):
    return t < T_YOINK


def king31(c, t):
    """ep30.king30, but with its own face/timing, a removable crown, and melting."""
    f = king_face31(t)
    D = head_d(t)
    Hb = HOLE_Y + D
    m = melt_k(t)
    c.save()
    c.rectangle(-900, 62, 3600, 3000); c.clip()
    c.translate(VENT_X, HOLE_Y); c.scale(KS, KS); c.translate(-VENT_X, -HOLE_Y)
    c.save(); c.translate(VENT_X, Hb)
    if T_YOINK <= t < T_YOINK + 0.8:
        c.rotate(0.06 * math.exp(-(t - T_YOINK) * 4) * math.sin((t - T_YOINK) * 25))
    sag = 1 + 0.05 * m
    c.scale(1 / sag, sag)
    for sx, col, ext in ((-84, KING_B, 0), (84, KING_M, 26)):
        top = -D - 60
        col = tuple(lerp(a, b, 0.35 * m) for a, b in zip(col, (0.75, 0.9, 1.0)))
        c.move_to(sx - 86, top); c.line_to(sx - 86, -86 + ext)
        c.arc_negative(sx, -86 + ext, 86, math.pi, 0)
        c.line_to(sx + 86, top); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.set_source_rgba(0.93, 0.98, 1, 0.85); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(sx - 64, top); c.line_to(sx - 64, -90 + ext); c.stroke()
        c.set_line_width(6); c.new_path(); c.arc(sx, -86 + ext, 64, math.pi * 0.62, math.pi * 0.92); c.stroke()
        if m > 0.01:                                   # wet shine
            c.set_source_rgba(1, 1, 1, 0.7 * m); c.set_line_width(14)
            c.move_to(sx + 40, -320); c.line_to(sx + 40, -200); c.stroke()
            c.set_line_width(8); c.move_to(sx + 52, -170); c.line_to(sx + 52, -130); c.stroke()
    for (fx, fy) in ((-130, -250), (-40, -330), (120, -300), (150, -200), (-150, -150)):
        ellipse(c, fx, fy, 9, 7, (0.9, 0.97, 1), stroke=False)
    if crown_on(t):
        c.save(); c.translate(0, -18); king_crown(c, 1.0); c.restore()
    else:
        # a bald, frost-free patch where the crown sat
        ellipse(c, 0, -14, 120, 18, (0.82, 0.93, 1.0), stroke=False)
    # melt drips hanging off his (bottom) head edge
    if m > 0.01:
        for j, bx in enumerate((-130, -70, -10, 50, 115)):
            ln = (40 + 70 * ((j * 3) % 4) / 3) * min(1, m * 2.2) * (0.7 + 0.3 * math.sin(t * 3 + j))
            if ln < 3:
                continue
            c.move_to(bx - 16, -6); c.curve_to(bx - 16, ln * 0.5, bx - 10, ln, bx, ln + 10)
            c.curve_to(bx + 10, ln, bx + 16, ln * 0.5, bx + 16, -6); c.close_path()
            c.set_source_rgba(0.55, 0.82, 1.0, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            ellipse(c, bx - 5, ln * 0.6, 4, 7, WHITE, stroke=False)
    # brows
    for sd in (-1, 1):
        a = 0.28 * f["brow"] * sd
        c.save(); c.translate(80 * sd, -96); c.rotate(a)
        bl = [(-40, 2, 26, 20), (-12, -4, 30, 22), (18, -2, 30, 22), (44, 4, 22, 17)]
        for (bx, byy, rx, ry) in bl:
            ellipse(c, bx, byy, rx + 3, ry + 3, INK, stroke=False)
        for (bx, byy, rx, ry) in bl:
            ellipse(c, bx, byy, rx - 2, ry - 2, (0.96, 0.99, 1), stroke=False)
        c.restore()
    # eyes
    for sd in (-1, 1):
        ex, ey = 80 * sd, -160
        sq = f["squeeze"]
        if sq > 0.6:
            c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
            c.move_to(ex - 40 * sd, ey - 32); c.line_to(ex + 30 * sd, ey); c.line_to(ex - 40 * sd, ey + 32); c.stroke()
            continue
        if f["smile"] > 0.5 and f["blink"] < 0.1:
            c.set_source_rgb(*INK); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.arc(ex, ey - 14, 44, math.pi * 0.15, math.pi * 0.85); c.stroke()
            continue
        oh = 44 * (1 - sq) * (1 - f["blink"])
        if oh < 4:
            c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(ex - 52, ey); c.line_to(ex + 52, ey); c.stroke()
            continue
        ellipse(c, ex, ey, 56, oh, (0.97, 1, 1), lw=7)
        lx, ly = f["look"]
        ix, iy = ex + 18 * lx, ey + min(oh - 26, 14) * ly
        ir = 32 if f["oh"] < 0.5 else lerp(32, 22, (f["oh"] - 0.5) * 2)
        ellipse(c, ix, iy, ir, max(4, min(ir, oh - 4)), GLOW, lw=4)
        pw = lerp(6, 18, f["slit"]) * ir / 32
        ellipse(c, ix, iy, pw, max(3, min(26 * ir / 32, oh - 8)), INK, stroke=False)
        ellipse(c, ix - 10, iy - 10, 6, 6, WHITE, stroke=False)
    # nose, with last episode's faded BONK bump
    ellipse(c, 0, -222, 34, 30, hexc("#A5D8FF"), lw=6)
    ellipse(c, -6, -230, 6.5, 5.5, hexc("#FFA8A8"), stroke=False)
    ellipse(c, -10, -230, 10, 8, WHITE, stroke=False)
    # mouth (above the nose: he's upside down)
    my = -290
    if f["smile"] > 0.05:
        k = f["smile"]
        c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-70, my + 10 * k); c.curve_to(-30, my - 30 * k, 30, my - 30 * k, 70, my + 10 * k); c.stroke()
        for sd in (-1, 1):
            ellipse(c, 100 * sd, my + 30, 26, 14, hexc("#FFC9C9"), stroke=False)
    elif f["oh"] > 0.05:
        k = f["oh"]
        c.move_to(-14 - 16 * k, my)
        n = 20
        for j in range(n + 1):
            a = math.pi * 2 * j / n
            wob = 1 + f["wob"] * 0.12 * math.sin(a * 5 + t * 30)
            c.line_to((14 + 16 * k) * math.cos(a + math.pi) * wob, my + (10 + 18 * k) * math.sin(a + math.pi) * wob)
        c.close_path()
        c.set_source_rgb(*hexc("#0B1F3F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    else:
        # sad mouth: upside down, so a frown curves UP on screen
        c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-60, my - 10); c.curve_to(-25, my + 18, 25, my + 18, 60, my - 10); c.stroke()
    # icicle beard, pointing UP
    by = -330
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for j in range(9):
        bx = -150 + 300 * j / 8
        ln = (130, 170, 150, 200, 175, 200, 150, 170, 130)[j]
        c.move_to(bx - 22, by); c.line_to(bx + 4 * math.sin(j), by - ln); c.line_to(bx + 22, by); c.close_path()
        c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for j in range(7):
        ellipse(c, -132 + 44 * j, by + 4, 33, 21, INK, stroke=False)
    for j in range(7):
        ellipse(c, -132 + 44 * j, by + 4, 28, 16, (0.96, 0.99, 1), stroke=False)
    # tears / sweat
    if f["tear"] > 0.01:
        k = f["tear"]
        for sd in ((-1, 1) if f["smile"] > 0.05 else (-1,)):
            tx, ty = 128 * sd, -138 + 40 * k
            c.save(); c.translate(tx, ty); c.scale(S(0.4 + 0.8 * k), S(0.4 + 0.8 * k))
            c.move_to(0, -30); c.curve_to(22, -4, 26, 22, 0, 30); c.curve_to(-26, 22, -22, -4, 0, -30); c.close_path()
            c.set_source_rgba(0.75, 0.92, 1, 0.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            ellipse(c, -6, 4, 6, 8, WHITE, stroke=False)
            c.restore()
    if m > 0.1:
        for j, (sx2, sy2) in enumerate(((-175, -250), (170, -120), (175, -300))):
            q = (t * 0.9 + j * 0.37) % 1
            c.save(); c.translate(sx2, sy2 + 60 * q); c.scale(0.9, 0.9)
            c.move_to(0, -24); c.curve_to(18, -2, 20, 18, 0, 24); c.curve_to(-20, 18, -18, -2, 0, -24); c.close_path()
            c.set_source_rgba(0.78, 0.93, 1, min(1, m * 2) * (1 - q)); c.fill_preserve(); c.set_source_rgba(*INK, min(1, m * 2) * (1 - q)); c.set_line_width(4); c.stroke()
            c.restore()
    c.restore()
    # ragged frost cape bunched in the hole
    c.move_to(VENT_X - 190, HOLE_Y - 40)
    for k in range(13):
        c.line_to(VENT_X - 190 + 380 * k / 12, HOLE_Y + 10 + (28 if k % 2 else 4) + 4 * math.sin(t * 6 + k))
    c.line_to(VENT_X + 190, HOLE_Y - 40); c.close_path()
    c.set_source_rgb(0.95, 0.98, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()


def to_world(lx, ly, D):
    return VENT_X + KS * lx, HOLE_Y + KS * (D + ly)


# ---------------- the King's arms ----------------
def right_hand(t):
    """-> (mode, hx, hy, dir)"""
    idle = ("open", VENT_X + 330 + 20 * 0.2 * math.sin(t * 2.3 + 1), 215, (0.55, -0.83))
    if t < T_CUP[0]:
        return idle
    cup = (VENT_X + 190, SQ_HUG[1] - 40)
    if t < T_OOPS:
        p = ease(seg(t, *T_CUP))
        return "open", lerp(idle[1], cup[0], p), lerp(215, cup[1], p), (lerp(0.55, -0.95, p), lerp(-0.83, 0.3, p))
    if t < T_MELT[0]:
        p = ease(seg(t, T_OOPS, T_OOPS + 0.35))
        x, y = lerp(cup[0], VENT_X + 360, p), lerp(cup[1], 230, p)
        return "open", x, y, (lerp(-0.95, 0.55, p), lerp(0.3, -0.83, p))
    # melting: the hand shakes in a panic
    return "open", VENT_X + 360 + 12 * math.sin(t * 30) * melt_k(t), 230, (0.55, -0.83)


def draw_arms(c, t):
    c.save(); c.rectangle(-900, 62, 3600, F - 200 - 62); c.clip()
    mode, hx, hy, (dx, dy) = right_hand(t)
    arm_path(c, 1, hx, hy, dx, dy)
    hand_open(c, hx, hy, dx, dy, t, wiggle=0.3 if t < T_CUP[0] else 0.08)
    # left hand: palm up, Grandma on it (as at the end of Ep 30)
    lx, ly = PALM_PAT[0], PALM_PAT[1] + 4 * math.sin(t * 2.4)
    if t >= T_DRIP2:
        ly += 30 * melt_k(t)
    arm_path(c, -1, lx - 70, ly + 40, 0.6, -0.8)
    hand_tray(c, lx, ly, t)
    c.restore()


def palm_y(t):
    ly = PALM_PAT[1] + 4 * math.sin(t * 2.4)
    if t >= T_DRIP2:
        ly += 30 * melt_k(t)
    return ly


# ---------------- Grandma ----------------
def draw_gran(c, t):
    x, y = PALM_PAT[0] - 8, palm_y(t)
    kw = dict(age=1.0, cane="down", look=(1, -0.6), mood="soft", frosty=1.0)
    if T_POP[1] <= t < T_HUG:
        kw.update(mood="closed")
    if T_FREEZE[0] <= t < T_SHAKE:
        kw.update(mood="shock", look=(1, -0.2))
    if T_YOINK <= t < T_DRIP1:
        kw.update(mood="shock", look=(1, 1))
    if t >= T_DRIP1:
        kw.update(mood="shock", look=(0.6, 1))
        if t >= T_MELT[0] + 1.5:
            kw.update(cane="up", mood="angry", look=(1, 1))     # shakes her cane at Dill
    c.save(); c.translate(x, y); c.scale(GSC_P, GSC_P)
    gran30(c, 0, 0, **kw)
    c.restore()
    k = GSC_P / ep30.GSC
    crown(c, x + GRAN_HEAD[0] * k, y + GRAN_HEAD[1] * k, 0.72 * k, -0.2)


# ---------------- the pickles ----------------
def draw_pyramid(c, t):
    for i in (0, 1, 2, 3, 4):
        sx, sy = slot_pos(i)
        look, mood = (1, -1), "calm"
        if T_POP[1] <= t < T_HUG:
            mood = "closed"
        if T_FREEZE[0] <= t < T_FREEZE[0] + 0.7 or T_GASP <= t < T_GASP + 0.8:
            mood = "shock"
        if T_YOINK - 0.3 <= t:
            look = (1, 0)
        if t >= T_MELT[0]:
            mood = "shock" if i % 2 else "calm"
            look = (1, -1)
        c.save(); c.translate(sx, sy + (4 * math.sin(t * 20 + i) if T_POP[1] <= t < T_HUG else 0)); c.scale(PK, PK)
        pickle_kid(c, 0, 0, PYR_K[i], look=look, arms="down", mood=mood)
        c.restore()


# ---------------- the frozen tear (the Duck sits on it) ----------------
def tear_lump(c, t):
    if t < T_TEAR[1]:
        return
    k = back_out(seg(t, T_TEAR[1], T_TEAR[1] + 0.25))
    c.save(); c.translate(TEAR_X, TOP); c.scale(S(k), S(k))
    c.move_to(0, -96); c.curve_to(30, -50, 52, -20, 46, -2); c.line_to(-46, -2); c.curve_to(-52, -20, -30, -50, 0, -96); c.close_path()
    g = cairo.LinearGradient(-40, -90, 40, 0)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(1, *hexc("#74C0FC"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-14, -60); c.line_to(-24, -26); c.stroke()
    c.restore()


def draw_duck(c, t):
    if t < T_POP[0]:
        return                    # (on the Dill statue until then; see bottom_shelf)
    tilt = 0.35 * ease(seg(t, T_DUCK, T_DUCK + 0.35))
    clean_duck(c, TEAR_X + 4, TOP - 70, tilt=-tilt, gaze=0.0, s=0.62, frosty=1.0)


def falling_tear(c, t):
    if not (T_TEAR[0] <= t < T_TEAR[1]):
        return
    ex, ey = to_world(-128, -98, D0)
    p = seg(t, *T_TEAR)
    y = lerp(ey, TOP - 40, p * p)
    c.save(); c.translate(ex, y); c.scale(1.3, 1.3)
    c.move_to(0, -30); c.curve_to(22, -4, 26, 22, 0, 30); c.curve_to(-26, 22, -22, -4, 0, -30); c.close_path()
    c.set_source_rgba(0.75, 0.92, 1, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ellipse(c, -6, 4, 6, 8, WHITE, stroke=False)
    c.restore()


# ---------------- Squeak ----------------
def squeak_state(t):
    """-> x, y, scale, kw, frozen 0..1"""
    s = SQ_S * 1.05
    if t < T_SQ_HOPS[0][0]:
        kw = dict(look=(-0.6, -1), eyes="open", tilt=0.25)
        if T_POP[1] <= t:
            kw = dict(look=(-0.6, -1), eyes="shut", tilt=0.25)
        return SQ_X, F - 165, s, kw, 0.0
    pts = [(SQ_X, F - 165), (880, TOP), (VENT_X + 250, palm_like_y()), SQ_HUG]
    for i, (a, b) in enumerate(T_SQ_HOPS):
        if t < b:
            x, y = hop(pts[i], pts[i + 1], seg(t, a, b), 160)
            return x, y, lerp(s, 0.85, (i + seg(t, a, b)) / 3), dict(look=(-0.4, -1), eyes="wide", beak=0.5), 0.0
    sq_s = 0.85
    x, y = SQ_HUG
    kw = dict(look=(0, -1), eyes="shut", beak=0.0, sq=0.92)
    if T_HUG <= t < T_HUG + 0.4:
        kw.update(beak=math.sin(math.pi * seg(t, T_HUG, T_HUG + 0.4)), sq=lerp(0.8, 0.92, seg(t, T_HUG, T_HUG + 0.4)))
    fr = 0.0
    if T_FREEZE[0] <= t:
        fr = ease(seg(t, *T_FREEZE)) * (1 - ease(seg(t, *T_THAW)))
        kw.update(eyes="wide" if t > T_FREEZE[1] else "shut", sq=0.92)
    if T_SHAKE <= t:
        kw.update(eyes="open", look=(0, -1), shiver=1.0 if t < T_SHAKE + 0.5 else 0.0,
                  beak=math.sin(math.pi * seg(t, T_SHAKE, T_SHAKE + 0.35)) if t < T_SHAKE + 0.35 else 0.0)
    if T_SHAKE + 0.8 <= t:
        kw.update(eyes="shut", look=(0, -1))
    if T_YOINK <= t:
        kw.update(eyes="wide", look=(1, 1))
    if t >= T_SPLAT - 0.6:
        kw.update(eyes="wide", look=(0, -1), shiver=0.6, wet=melt_k(t))
    return x, y + 10 * melt_k(t), sq_s, kw, fr


def palm_like_y():
    return 300


def draw_squeak(c, t):
    x, y, s, kw, fr = squeak_state(t)
    squeak_duck(c, x, y, s, t=t, **kw)
    if fr > 0.01:
        c.save(); c.translate(x, y)
        rrect(c, -120, -230, 240, 240, 40)
        c.set_source_rgba(0.75, 0.9, 1, 0.55 * fr); c.fill_preserve(); c.set_source_rgba(*INK, fr); c.set_line_width(6); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.9 * fr); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-90, -150); c.line_to(-60, -200); c.stroke(); c.move_to(70, -40); c.line_to(90, -80); c.stroke()
        for ix in (-80, -20, 40, 90):
            icicle(c, ix, 8, 40 * fr, 9)
        c.restore()


# ---------------- bottom shelf ----------------
def chip_kw(t):
    """-> kw, melt puddle radius"""
    if t < T_POP[1]:
        return dict(mood="scared", arms="cover"), 0.0
    if t < T_CHIP[0]:
        return dict(mood="eep", arms="cover", shiver=0.6), 0.0
    k = ease(seg(t, *T_CHIP))
    kw = dict(mood="eep", arms="cover", melt=0.5 * k, shiver=0.6 * (1 - k))
    pr = 30 + 150 * k
    if t >= T_MOP[0]:
        q = seg(t, *T_MOP)
        pr = lerp(180, 40, ease(q))
        kw["melt"] = 0.5 * (1 - 0.6 * ease(q))
        kw["mood"] = "happy" if t > T_MOP[1] - 0.3 else "eep"
    if t >= T_MOP[1]:
        kw = dict(mood="happy", arms="down", melt=0.2)
        pr = 40
    if t >= T_FREEZE[0]:
        kw.update(mood="eep" if t < T_SHAKE else "shy", arms="out" if t < T_SHAKE else "down")
    if t >= T_DRIP1:
        kw.update(mood="eep", arms="out")
    return kw, pr


def crumb_kw(t):
    kw = dict(mood="scared", look=(0.6, -0.6), arm="down", shake=2)
    rot = 0.0
    if t >= T_POP[1]:
        kw = dict(mood="worried", look=(0.5, -0.4), arm="down", shake=0)
    if T_CHIP[0] <= t < T_MOP[0]:
        kw = dict(mood="scared", look=(1, 0.4), arm="down", shake=0)
    if T_MOP[0] <= t < T_MOP[1] + 0.2:
        kw = dict(mood="worried", look=(1, 1), arm="none", shake=0)
        rot = 0.22
    if T_FLY_UP[0] <= t:
        kw = dict(mood="worried", look=(1, -1), arm="wave", shake=0)
    return kw, rot


def peep_state(t):
    """-> x, y, kw, flying"""
    home = (CR_X, F - 280)
    kw = dict(mood="blink" if T_POP[1] <= t < T_HUG else "shock", wings="hug", look=(0.4, -1))
    if t < T_FLY_UP[0]:
        dy = 0
        if T_MOP[0] <= t < T_MOP[1] + 0.2:
            return home[0] + 40, home[1] + 20, kw, False
        return home[0], home[1] + dy, kw, False
    if t < T_FLY_UP[1]:
        p = ease(seg(t, *T_FLY_UP))
        return lerp(home[0], PEEP_UP[0], p), lerp(home[1], PEEP_UP[1], p) - 120 * math.sin(math.pi * p), dict(mood="proud", wings="flap", look=(1, -1)), True
    if t < T_FLY_DN[0]:
        b = 10 * math.sin(t * 9)
        kw = dict(mood="proud", wings="flap", look=(-1, 0), face=-1.0)
        if T_BREATH[0] <= t < T_BREATH[1]:
            kw.update(mood="chirp")
        if T_SHAKE <= t:
            kw.update(mood="happy", wings="salute" if t < T_FLY_DN[0] - 0.1 else "flap")
            return PEEP_UP[0], PEEP_UP[1] + b, kw, t >= T_FLY_DN[0] - 0.1
        return PEEP_UP[0], PEEP_UP[1] + b, kw, True
    dill_spot = (DI_W + 250, F - 260)
    if t < T_FLY_DN[1]:
        p = ease(seg(t, *T_FLY_DN))
        return lerp(PEEP_UP[0], dill_spot[0], p), lerp(PEEP_UP[1], dill_spot[1], p), dict(mood="proud", wings="flap", look=(-1, 1), face=-1.0), True
    if t < T_BREATH2[1] + 0.3:
        return dill_spot[0], dill_spot[1] + 8 * math.sin(t * 9), dict(mood="chirp", wings="flap", look=(-1, 0), face=-1.0), True
    # back to Crumb's head
    p = ease(seg(t, T_BREATH2[1] + 0.3, T_BREATH2[1] + 1.0))
    x, y = lerp(dill_spot[0], home[0], p), lerp(dill_spot[1], home[1], p) - 80 * math.sin(math.pi * p)
    kw = dict(mood="happy", wings="flap" if p < 1 else "down", look=(1, -1))
    if t >= T_DRIP1:
        kw = dict(mood="shock", wings="hug", look=(1, -1))
    return x, y, kw, p < 1


def dill_state(t):
    """-> where ('statue'/'free'/'top'/'gone'), x, y, kw"""
    if t < T_SHATTER:
        return "statue", DI_W, F, dict(crown_on=False, mood="shocked", look=(-0.1, -1), arm="up")
    if t < T_GLEAM:
        sh = 3 if t < T_BRR + 0.8 else 0
        return "free", DI_W, F, dict(crown_on=False, mood="frozen" if t < T_BRR + 0.8 else "proud", look=(0, 0), arm="down", shake=sh)
    if t < T_TIPTOE[0]:
        kw = dict(crown_on=False, mood="proud", look=(0.3, -1), arm="down")
        if t >= T_GRIN:
            kw.update(mood="smug")
        return "free", DI_W, F, kw
    if t < T_REACH:
        p = seg(t, *T_TIPTOE)
        x = lerp(DI_TOP_X0, DI_TOP_X1, p)
        y = TOP - abs(math.sin(p * math.pi * 6)) * 14
        return "top", x, y, dict(crown_on=False, mood="smug", look=(-1, -0.6), arm="down", sq=1 + 0.04 * math.sin(p * math.pi * 12))
    if t < T_JUMP[0]:
        return "top", DI_TOP_X1, TOP, dict(crown_on=False, mood="smug", look=(-0.5, -1), arm="reach", sq=0.9)
    if t < T_YOINK:
        p = seg(t, *T_JUMP)
        return "top", DI_TOP_X1 - 40 * p, TOP - 130 * math.sin(math.pi * 0.5 * p), dict(crown_on=False, mood="angry", look=(-0.5, -1), arm="reach")
    if t < T_LAND[1]:
        p = seg(t, *T_LAND)
        x, y = hop((DI_TOP_X1 - 40, TOP - 130), (DI_AFTER, TOP), p, 120)
        return "top", x, y, dict(crown_on=False, mood="proud", look=(0.5, -1), arm="reach", rot=0.3 * math.sin(math.pi * p))
    kw = dict(crown_on=False, mood="proud", look=(0, -1), arm="reach")
    if t >= T_PROUD:
        kw["sq"] = 1 + 0.06 * math.sin((t - T_PROUD) * 14) if t < T_DRIP1 else 1.0
    if t >= T_DRIP1:
        kw.update(mood="shocked", look=(-1, -1))
    if t >= T_SPLAT:
        kw.update(mood="frozen", look=(0, -1))
    return "top", DI_AFTER, TOP, kw


def held_crown_pos(t):
    """Where the yanked crown is (world): above Dill's raised hands, spikes up."""
    where, x, y, kw = dill_state(t)
    sq = kw.get("sq", 1.0)
    return x - 10, y - 300 * sq


def draw_dill(c, t):
    where, x, y, kw = dill_state(t)
    if where == "statue":
        dill(c, x, y, **kw)
        frost_shell(c, x, y, 1.0, 1.0, t, ease(seg(t, T_BREATH2[0] + 0.3, T_SHATTER)) * 0.3)
        if t < T_POP[0]:
            clean_duck(c, DI_W + 30, STATUE_TOP + 6, gaze=0.0, s=0.95, frosty=1.0)
        return
    if where == "top":
        return            # drawn in the top-shelf layer
    dill(c, x, y, **kw)


def draw_dill_top(c, t):
    where, x, y, kw = dill_state(t)
    if where != "top":
        return
    if t >= T_YOINK:
        # the crown, flipped spikes-up, held overhead
        cx, cy = held_crown_pos(t)
        dill(c, x, y, **kw)
        c.save(); c.translate(cx, cy); c.scale(0.8, -0.8); king_crown(c, 1.0); c.restore()
    else:
        dill(c, x, y, **kw)
    if t >= T_SPLAT:
        q = seg(t, T_SPLAT, T_SPLAT + 0.5)
        ellipse(c, x + 10, y - 250 + 6 * q, 60 * (0.6 + 0.4 * ease_out(q)), 26, WATER, lw=4)
        for j in range(3):
            ellipse(c, x - 30 + 30 * j, y - 225 + 40 * q + 30 * j * q, 8, 12, WATER, lw=3)


def bottom_shelf(c, t):
    ep28.empty_block(c)
    # Chip (+ his melt puddle)
    kw, pr = chip_kw(t)
    if pr > 2:
        ellipse(c, CH_X, F + 2, pr, max(6, pr * 0.16), (0.55, 0.8, 1.0), lw=4)
        ellipse(c, CH_X - pr * 0.35, F - 1, pr * 0.22, 3, WHITE, stroke=False)
    c.save(); c.translate(CH_X, F); c.scale(CK, CK)
    draw_chip(c, t, 0, 0, kw, 1.0)
    c.restore()
    # Crumb mopping with his scarf
    ckw, rot = crumb_kw(t)
    crumb_bitten(c, CR_X, F, 1.0, rot=rot, **ckw)
    if ckw.get("arm") == "none":
        sx = CH_X - 20 + 60 * math.sin((t - T_MOP[0]) * 14)
        sy = F - 14
        for ax in (-30, 20):
            c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(CR_X + 50 + ax * 0.3, F - 120); c.line_to(sx + ax, sy - 6); c.stroke()
        rrect(c, sx - 60, sy - 26, 120, 34, 12); c.set_source_rgb(1, 1, 1); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.set_source_rgb(*hexc("#4DABF7")); c.set_line_width(7)
        for j in (-30, 0, 30):
            c.move_to(sx + j, sy - 22); c.line_to(sx + j, sy + 4); c.stroke()
    # Peep (on Crumb's head unless flying)
    px, py, pk, flying = peep_state(t)
    if not flying:
        fat_peep(c, px, py, 1.35, flap_t=t, **pk)
    # Squeak waits behind the jello until it starts hopping
    if t < T_SQ_HOPS[0][0]:
        draw_squeak(c, t)
    ep27.jello27(c, 40.0)
    draw_dill(c, t)
    if T_SHATTER <= t:
        shards(c, DI_W, F, t, T_SHATTER)


# ---------------- effects ----------------
def falling_drips(c, t):
    m = melt_k(t)
    if m <= 0:
        return
    D = head_d(t)
    rnd = random.Random(31)
    starts = [T_DRIP1, T_DRIP2] + [T_MELT[0] + 0.33 * k + rnd.uniform(0, 0.2) for k in range(16)]
    xs = [-10, 50] + [rnd.choice((-130, -70, -10, 50, 115)) for _ in range(16)]
    for t0, lx in zip(starts, xs):
        if t0 <= t < t0 + 0.75:
            p = seg(t, t0, t0 + 0.45)
            x0, y0 = to_world(lx, 70, D)
            if lx == 50 and t0 >= T_SPLAT - 0.5:
                pass
            y = lerp(y0, TOP - 14, p * p)
            if p < 1:
                c.save(); c.translate(x0, y)
                c.move_to(0, -22); c.curve_to(16, -2, 18, 16, 0, 22); c.curve_to(-18, 16, -16, -2, 0, -22); c.close_path()
                c.set_source_rgba(*WATER, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
                c.restore()
            else:
                q = seg(t, t0 + 0.45, t0 + 0.75)
                for sd in (-1, 1):
                    ellipse(c, x0 + sd * 30 * q, TOP - 16 - 30 * math.sin(math.pi * q), 7, 7, (*WATER,), lw=3)
    # the splat onto Dill
    if T_SPLAT - 0.45 <= t < T_SPLAT:
        p = seg(t, T_SPLAT - 0.45, T_SPLAT)
        x0, y0 = to_world(150, 60, D)
        x = lerp(x0, DI_AFTER + 10, p); y = lerp(y0, TOP - 260, p * p)
        c.save(); c.translate(x, y); c.scale(1.5, 1.5)
        c.move_to(0, -22); c.curve_to(16, -2, 18, 16, 0, 22); c.curve_to(-18, 16, -16, -2, 0, -22); c.close_path()
        c.set_source_rgba(*WATER, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.restore()
    # puddle under him on the top shelf
    puddle(c, VENT_X - 20, TOP - 6, 220 * m)


def effects(c, t):
    falling_tear(c, t)
    if T_TEAR[1] <= t < T_TEAR[1] + 0.5:
        q = seg(t, T_TEAR[1], T_TEAR[1] + 0.5)
        for j in range(6):
            a = math.pi + math.pi * (j + 0.5) / 6
            flake(c, TEAR_X + 120 * q * math.cos(a), TOP - 50 + 90 * q * math.sin(a), 14, q * 4, 1 - q)
    if T_HUG <= t < T_HUG + 1.4:
        q = seg(t, T_HUG, T_HUG + 1.4)
        for j in range(3):
            qq = (q * 1.3 + j / 3) % 1
            heart(c, VENT_X - 90 + 90 * j, SQ_HUG[1] - 220 - 180 * qq, 1.6, 1 - qq)
    if T_CUP[1] <= t < T_FREEZE[0]:
        q = seg(t, T_CUP[1], T_FREEZE[0])
        for j in range(2):
            heart(c, VENT_X + 60 * (j * 2 - 1), SQ_HUG[1] - 260 - 120 * q, 1.4, 1 - q)
    if T_FREEZE[0] <= t < T_FREEZE[1] + 0.4:
        q = seg(t, T_FREEZE[0], T_FREEZE[1] + 0.4)
        for j in range(8):
            a = j * math.pi / 4
            flake(c, SQ_HUG[0] + (80 + 120 * q) * math.cos(a), SQ_HUG[1] - 110 + (80 + 120 * q) * math.sin(a), 18, q * 3, 1 - q)
    # Peep's warm breath
    px, py, _, _ = peep_state(t)
    breath_puffs(c, px - 60, py - 120, SQ_HUG[0] + 40, SQ_HUG[1] - 110, t, *T_BREATH)
    breath_puffs(c, px - 60, py - 120, DI_W + 40, F - 230, t, *T_BREATH2)
    if T_THAW[0] <= t < T_THAW[1] + 0.3:
        for j in range(5):
            q = ((t - T_THAW[0]) * 1.5 + j / 5) % 1
            ellipse(c, SQ_HUG[0] - 100 + 50 * j, SQ_HUG[1] + 10 + 100 * q, 7, 10, WATER, lw=3)
    if T_GLEAM <= t < T_GLEAM + 0.6:            # the crown glints
        q = seg(t, T_GLEAM, T_GLEAM + 0.6)
        x, y = to_world(60, 40, head_d(t))
        star(c, x, y, 50 * math.sin(math.pi * q) + 1, q * 2, (1, 1, 1))
    if T_YOINK <= t < T_YOINK + 0.5:
        q = seg(t, T_YOINK, T_YOINK + 0.5)
        x, y = to_world(0, 40, D0)
        for j in range(8):
            a = j * math.pi / 4
            star(c, x + (60 + 120 * q) * math.cos(a), y + (60 + 120 * q) * math.sin(a), 22 * (1 - q) + 2, a, GOLD)
    if t >= T_YOINK + 0.3 and t < T_DRIP1:
        cx, cy = held_crown_pos(t)
        for j in range(3):
            q = ((t - T_YOINK) * 1.2 + j / 3) % 1
            star(c, cx - 100 + 100 * j, cy - 80 - 60 * q, 14 * (1 - q) + 2, q * 3, (1, 1, 1))
    falling_drips(c, t)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("sigh...", VENT_X + 250, 250, 70, ICY, T_SIGH, 0.9, 0.06)
    w("tink!", TEAR_X - 150, TOP - 140, 70, WHITE, T_TEAR[1], 0.6, -0.05)
    w("sniff!", 190, TOP - 300, 64, ICY, T_SNIFF, 0.5, -0.06)
    w("sniff!", VENT_X + 230, 260, 64, ICY, T_SNIFF + 0.4, 0.5, 0.06)
    w("WAAAH!", CH_X + 40, F - 380, 80, ICY, T_CHIP[0], 0.8, 0.06)
    w("drip drip", CH_X + 60, F - 160, 52, WHITE, T_CHIP[0] + 0.6, 0.7, -0.04)
    w("mop mop!", CR_X + 60, F - 420, 66, WHITE, T_MOP[0] + 0.1, 0.8, -0.05)
    w("boing!", 880, TOP - 260, 64, YEL, T_SQ_HOPS[0][1], 0.45, 0.06)
    w("boing!", VENT_X + 320, 160, 64, YEL, T_SQ_HOPS[1][1], 0.45, -0.06)
    w("squeak!", VENT_X + 250, SQ_HUG[1] - 260, 72, YEL, T_HUG, 0.6, -0.06)
    w("aww...", VENT_X - 300, 210, 64, PINK, T_CUP[1], 0.6, -0.05)
    w("CRACKLE!", VENT_X, SQ_HUG[1] + 110, 84, ICY, T_FREEZE[0], 0.6, 0.05)
    w("oops.", VENT_X + 230, 200, 76, WHITE, T_OOPS, 0.6, 0.06)
    w("HAAAAH!", PEEP_UP[0] - 40, PEEP_UP[1] - 300, 76, hexc("#FFA94D"), T_BREATH[0], 0.8, -0.05)
    w("squeak!", VENT_X - 260, SQ_HUG[1] - 230, 70, YEL, T_SHAKE, 0.55, 0.06)
    w("HAAAH!", DI_W + 250, F - 520, 76, hexc("#FFA94D"), T_BREATH2[0], 0.6, 0.05)
    w("CRASH!", DI_W + 20, F - 520, 100, WHITE, T_SHATTER, 0.5, -0.06)
    w("brrr!", DI_W - 150, F - 380, 64, ICY, T_BRR, 0.6, -0.08)
    w("ting!", DI_W + 140, F - 600, 64, WHITE, T_GLEAM, 0.5, 0.06)
    w("heh heh heh", DI_W + 20, F - 400, 56, GOLD, T_GRIN, 0.5, -0.04)
    w("tiptoe", DI_TOP_X0 - 120, TOP - 420, 52, WHITE, T_TIPTOE[0] + 0.1, 0.5, -0.05)
    w("tiptoe", DI_TOP_X0 - 300, TOP - 420, 52, WHITE, T_TIPTOE[0] + 0.85, 0.5, 0.05)
    w("YOINK!", DI_TOP_X1 + 120, 260, 120, GOLD, T_YOINK, 0.8, 0.07)
    w("GASP!", 200, TOP - 330, 84, WHITE, T_GASP, 0.6, -0.06)
    w("drip.", VENT_X - 180, TOP - 160, 66, ICY, T_DRIP1 + 0.2, 0.7, -0.05)
    w("drip.", VENT_X + 160, TOP - 170, 66, ICY, T_DRIP2 + 0.2, 0.7, 0.05)
    w("drip drip drip", VENT_X, TOP - 80, 60, ICY, T_MELT[0] + 1.2, 1.0, -0.03)
    w("SPLAT!", DI_AFTER - 20, TOP - 420, 76, WHITE, T_SPLAT, 0.6, 0.06)


# ---------------- present scene ----------------
def scene_present(c, t):
    ep29.scene_set(c, 40.0 + t)
    ep26.carton_front(c, 0.0)
    ep27.carton_beard(c, 40.0)
    ep27.ice_sheet(c, 40.0)
    c.save(); c.rectangle(-900, -900, 3800, F - 200 + 900); c.clip()
    king31(c, t)
    c.restore()
    ep29.hole_rim(c)
    ep29.grille(c, 40.0)
    tear_lump(c, t)
    draw_duck(c, t)
    draw_pyramid(c, t)
    draw_arms(c, t)
    draw_gran(c, t)
    if t >= T_SQ_HOPS[0][0]:
        draw_squeak(c, t)
    draw_dill_top(c, t)
    bottom_shelf(c, t)
    px, py, pk, flying = peep_state(t)
    if flying:
        c.save(); c.translate(px, py); c.scale(0.9, 0.9); c.translate(-px, -py)
        gl = cairo.RadialGradient(px, py - 100, 10, px, py - 100, 200)
        gl.add_color_stop_rgba(0, 1, 0.85, 0.3, 0.45); gl.add_color_stop_rgba(1, 1, 0.85, 0.3, 0)
        c.new_path(); c.arc(px, py - 100, 200, 0, 2 * math.pi); c.set_source(gl); c.fill()
        fat_peep(c, px, py, 1.35, flap_t=t * 2, **pk)
        c.restore()
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.12); c.fill()
    effects(c, t)
    words(c, t)


# ---------------- the memory (inside the thought bubble) ----------------
M_FLOOR = 1330
TRAY = (520, 880)
S_TRAY = 734          # the middle tray cell          # ice-cube tray x range, on the floor at the right


def m_squeak(t):
    """-> x, y, kw, state ('none'/'free'/'tray')"""
    if t < M_DROP[0]:
        return None
    if t < M_DROP[1]:
        p = seg(t, *M_DROP)
        return 680, lerp(760, M_FLOOR, p * p), dict(eyes="wide", look=(0, 1)), "free"
    if t < M_PLAY[0]:
        b = abs(math.sin((t - M_DROP[1]) * 9)) * 60 * math.exp(-(t - M_DROP[1]) * 4)
        return 680, M_FLOOR - b, dict(eyes="open", look=(-1, 0)), "free"
    if t < M_PLAY[1]:
        n = 4
        p = seg(t, *M_PLAY) * n
        i = int(p)
        xs = [680, 500, 680, 500, 680]
        x, y = hop((xs[i], M_FLOOR), (xs[i + 1], M_FLOOR), p - i, 230)
        beak = 0.8 if (p - i) < 0.25 else 0.0
        return x, y, dict(eyes="wide", look=(-1 if xs[i + 1] < xs[i] else 1, -1), beak=beak), "free"
    if t < M_SPLOOSH:
        p = seg(t, M_FLY[0], M_SPLOOSH)
        x, y = hop((680, M_FLOOR), (S_TRAY, M_FLOOR - 40), p, 380)
        return x, y, dict(eyes="wide", look=(1, 1), beak=0.8, rot=p * 6), "free"
    return S_TRAY, M_FLOOR - 40, dict(eyes="wide", look=(0, -1)), "tray"


def mem_scene(c, t):
    # a huge, empty freezer hall
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#A5D8FF")); g.add_color_stop_rgb(0.65, *hexc("#E7F5FF")); g.add_color_stop_rgb(1, *hexc("#D0EBFF"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for j, px in enumerate((80, 1000)):
        rrect(c, px - 60, 150, 120, M_FLOOR - 150, 30); c.set_source_rgba(0.85, 0.95, 1, 0.7); c.fill_preserve()
        c.set_source_rgba(*INK, 0.5); c.set_line_width(5); c.stroke()
    for i in range(12):
        icicle(c, 40 + 92 * i, 0, 60 + 50 * ((i * 7) % 3), 14)
    c.rectangle(0, M_FLOOR, W, H - M_FLOOR); c.set_source_rgb(*hexc("#C5E3FA")); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(6); c.move_to(0, M_FLOOR); c.line_to(W, M_FLOOR); c.stroke()
    for j in range(5):
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(6); c.move_to(60 + 220 * j, M_FLOOR + 80); c.line_to(140 + 220 * j, M_FLOOR + 80); c.stroke()
    # the door light + the Hand
    if M_DOOR <= t < M_PLAY[0] + 0.3:
        k = math.sin(math.pi * seg(t, M_DOOR, M_PLAY[0] + 0.3))
        gl = cairo.LinearGradient(0, 0, 0, M_FLOOR)
        gl.add_color_stop_rgba(0, 1, 1, 0.9, 0.9 * k); gl.add_color_stop_rgba(1, 1, 1, 0.9, 0)
        c.move_to(500, 0); c.line_to(860, 0); c.line_to(960, M_FLOOR); c.line_to(400, M_FLOOR); c.close_path(); c.set_source(gl); c.fill()
        hy = 680 * ease(seg(t, M_DOOR, M_DROP[0])) - 600 * ease(seg(t, M_DROP[1], M_PLAY[0] + 0.3))
        hand(c, 680, hy + 80, grip=1.0 if t < M_DROP[0] else 0.0)
    # the ice-cube tray, slowly buried by snow during the search
    tx0, tx1 = TRAY
    rrect(c, tx0 + 120, M_FLOOR - 90, tx1 - tx0 - 140, 100, 14); c.set_source_rgb(*hexc("#E9ECEF")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for k in range(3):
        cx = tx0 + 150 + 92 * k
        rrect(c, cx, M_FLOOR - 76, 80, 70, 10)
        c.set_source_rgb(*(hexc("#A5D8FF") if t < M_FREEZE[0] else hexc("#D0EBFF"))); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # the King
    age = 0.55
    for i, s0 in enumerate(M_SEARCH):
        if t >= s0:
            age = 0.55 + 0.15 * (i + 1)
    kx, look, mood, tap = 360, (0.0, 0.7), "flat", 0.0
    if M_SEE <= t < M_FLY[0]:
        look, mood = (1.0, 0.3), "happy"
        tap = abs(math.sin((t - M_SEE) * 6)) if t >= M_PLAY[0] else 0.0
    if M_FLY[0] <= t < M_SEARCH[0]:
        look, mood = (1.0, 0.0), "flat"
    if t >= M_SEARCH[0]:
        i = sum(1 for s0 in M_SEARCH if t >= s0) - 1
        kx, look = ((300, (-1, 0.3)), (560, (-1, -0.8)), (240, (-1, 0.8)))[i]
    jump = 0.0
    if M_SEE <= t < M_SEE + 0.3:
        jump = 50 * math.sin(math.pi * seg(t, M_SEE, M_SEE + 0.3))
    young_king(c, kx, M_FLOOR - jump, 1.0, age, tap, look=look, mood=mood)
    # Squeak
    sq = m_squeak(t)
    if sq is not None:
        x, y, kw, st = sq
        squeak_duck(c, x, y, 0.95, t=t, **kw)
        if st == "tray":
            k = ease(seg(t, *M_FREEZE))
            rrect(c, S_TRAY - 95, M_FLOOR - 220, 190, 210, 30)
            c.set_source_rgba(0.75, 0.9, 1, 0.6 * k); c.fill_preserve(); c.set_source_rgba(*INK, k); c.set_line_width(6); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.9 * k); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(S_TRAY - 65, M_FLOOR - 160); c.line_to(S_TRAY - 40, M_FLOOR - 200); c.stroke()
            if M_SPLOOSH <= t < M_SPLOOSH + 0.5:
                q = seg(t, M_SPLOOSH, M_SPLOOSH + 0.5)
                for j in range(7):
                    a = math.pi + math.pi * (j + 0.5) / 7
                    ellipse(c, S_TRAY + 170 * q * math.cos(a), M_FLOOR - 80 + 170 * q * math.sin(a) + 200 * q * q, 12, 16, WATER, lw=3)
    # snow drift burying the tray as the years go by
    n = sum(1 for s0 in M_SEARCH if t >= s0)
    if n:
        h = (0, 120, 220, 300)[n]
        c.move_to(TRAY[0] + 40, M_FLOOR)
        c.curve_to(TRAY[0] + 140, M_FLOOR - h * 0.9, TRAY[1] - 120, M_FLOOR - h * 1.2, TRAY[1] + 20, M_FLOOR - h)
        c.line_to(TRAY[1] + 20, M_FLOOR + 10); c.line_to(TRAY[0] + 40, M_FLOOR + 10); c.close_path()
        c.set_source_rgb(0.97, 0.99, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    # the tumbling snowball (he's all alone)
    if M_ALONE <= t < M_DOOR:
        p = seg(t, M_ALONE + 0.2, M_DOOR)
        x = lerp(W + 100, -100, p)
        c.save(); c.translate(x, M_FLOOR - 40 - abs(math.sin(p * 14)) * 40); c.rotate(-p * 14)
        ellipse(c, 0, 0, 40, 40, (0.97, 0.99, 1), lw=5)
        c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.move_to(-20, -10); c.line_to(10, 20); c.stroke()
        c.restore()
    # snow falling
    for j in range(24):
        rnd = random.Random(j + 100)
        flake(c, (rnd.uniform(0, W) + 40 * math.sin(t + j)) % W, (rnd.uniform(0, H) + t * rnd.uniform(80, 200)) % H, rnd.uniform(8, 18), t + j, 0.8)

    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("sigh...", 360, 600, 76, hexc("#1C7ED6"), M_ALONE + 0.3, 1.0, -0.05)
    w("!", 520, 640, 130, RED, M_SEE, 0.5, 0.06)
    w("boing!", 680, 1180, 64, GOLD, M_DROP[1], 0.45, -0.05)
    w("ho ho ho!", 330, 640, 72, hexc("#1C7ED6"), M_PLAY[0] + 0.3, 1.0, -0.05)
    w("squeak!", 620, 900, 64, GOLD, M_PLAY[0] + 0.9, 0.6, 0.05)
    w("SPLOOSH!", 700, 1000, 92, hexc("#1C7ED6"), M_SPLOOSH, 0.5, 0.06)
    w("CRACKLE", 720, 1130, 64, WHITE, M_FREEZE[0], 0.5, -0.05)
    w("?", 160, 700, 130, hexc("#1C7ED6"), M_SEARCH[0] + 0.05, 0.45, -0.1)
    w("?", 420, 640, 130, hexc("#1C7ED6"), M_SEARCH[1] + 0.05, 0.45, 0.1)
    w("?", 160, 700, 130, hexc("#1C7ED6"), M_SEARCH[2] + 0.05, 0.45, -0.1)
    if M_PLAY[0] + 0.3 <= t < M_FLY[0]:
        q = (t * 0.8) % 1
        for j in range(2):
            heart(c, 460 + 160 * j, 900 - 160 * ((q + j / 2) % 1), 1.6, 1 - (q + j / 2) % 1)


def cloud_path(c, cx, cy, r, t):
    n = 14
    for j in range(n):
        a0 = 2 * math.pi * j / n
        a1 = 2 * math.pi * (j + 1) / n
        x0, y0 = cx + r * math.cos(a0), cy + r * 1.25 * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * 1.25 * math.sin(a1)
        mx, my = cx + r * 1.12 * math.cos((a0 + a1) / 2), cy + r * 1.4 * math.sin((a0 + a1) / 2)
        if j == 0:
            c.move_to(x0, y0)
        c.curve_to(mx, my, mx, my, x1, y1)
    c.close_path()


def mem_frame(c, t):
    mem_scene(c, t)
    # dreamy cloud border
    c.save()
    c.rectangle(0, 0, W, H)
    cloud_path(c, W / 2, H / 2, 560, t)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(1, 1, 1, 0.92); c.fill()
    c.restore()
    c.new_path(); cloud_path(c, W / 2, H / 2, 560, t); c.set_source_rgba(*hexc("#74C0FC"), 0.8); c.set_line_width(10); c.stroke()
    for (x, y, r) in ((90, 1820, 40), (60, 1700, 22)):
        ellipse(c, x, y, r, r, WHITE, lw=5)
    for m in M_SEARCH:
        if m <= t < m + 0.1:
            c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.6 * (1 - seg(t, m, m + 0.1))); c.fill()


# ---------------- camera ----------------
KEYS = [(T_TITLE, 560, 380, 1.7), (T_TEAR[0], 540, 440, 1.6), (T_TEAR[1], 520, 480, 1.5), (T_PUFFS[0], 560, 400, 1.6),
        (T_INTO[1], 560, 400, 1.6),
        (T_POP[1], 430, 560, 1.25), (T_CHIP[0] - 0.02, 430, 560, 1.25), (T_CHIP[0], 330, 1170, 1.7), (T_MOP[1], 330, 1170, 1.7),
        (T_SQ_HOPS[0][0], 620, 900, 0.97), (T_SQ_HOPS[1][1], 620, 700, 1.05), (T_HUG, 560, 430, 1.5), (T_FREEZE[1], 560, 430, 1.6),
        (T_FLY_UP[0], 560, 430, 1.6), (T_FLY_UP[1], 620, 560, 1.3), (T_SHAKE + 0.3, 620, 520, 1.35),
        (T_FLY_DN[1], 680, 1180, 1.15), (T_SHATTER + 0.5, 650, 1180, 1.2), (T_GLEAM, 620, 1110, 1.5),
        (T_TIPTOE[0] - 0.02, 620, 1110, 1.5), (T_TIPTOE[0], 780, 520, 1.25), (T_REACH, 680, 500, 1.3), (T_YOINK, 680, 480, 1.3),
        (T_PROUD, 640, 560, 1.15), (T_DRIP1, 600, 540, 1.2), (T_MELT[0], 600, 520, 1.25), (T_DUCK - 0.3, 600, 520, 1.15),
        (T_DUCK + 0.4, 600, 560, 1.4), (END_T, 620, 480, 1.5)]


def camera(t):
    cx, cy, z = keyed(KEYS, t)
    shakes = [(T_TEAR[1], 6, 0.25), (T_FREEZE[0], 8, 0.3), (T_SHATTER, 16, 0.4), (T_YOINK, 18, 0.4), (T_SPLAT, 8, 0.25)]
    for (t0, q0, d) in shakes:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    if t >= T_MELT[0]:
        cx += 3 * math.sin(t * 40) * melt_k(t)
    return cx, cy, z


def thought_puffs(c, t, cx, cy, Z):
    """Little bubbles rising from the King's head toward the screen centre."""
    if not (T_PUFFS[0] <= t < T_INTO[1]):
        return
    sx = lambda x: W / 2 + (x - cx) * Z
    sy = lambda y: H / 2 + (y - cy) * Z
    hx, hy = sx(VENT_X + 200), sy(HOLE_Y + 200)
    pts = [(hx + 40, hy + 40, 22), (hx + 70, hy + 140, 36), (hx + 40, hy + 290, 56)]
    for i, (x, y, r) in enumerate(pts):
        k = back_out(seg(t, T_PUFFS[0] + 0.15 * i, T_PUFFS[0] + 0.15 * i + 0.25))
        ellipse(c, x, y, r * k + 0.5, r * k + 0.5, WHITE, lw=5)


def frame(c, t):
    if t < T_TITLE:
        title_card(c, t)
        if t > 1.7:
            iris(c, W / 2, H / 2, lerp(1200, 0, ease(seg(t, 1.7, 2.0))))
        return
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    if in_mem(t):
        mem_frame(c, t)
    else:
        cx, cy, Z = camera(t)
        c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
        scene_present(c, t)
        c.restore()
        ep27.snow(c, t + 3, cx, cy, Z)
        thought_puffs(c, t, cx, cy, Z)
        # bubble opening / popping
        r = 0.0
        if T_PUFFS[1] <= t < T_INTO[1]:
            r = lerp(60, 1400, ease(seg(t, *T_INTO)))
        if T_POP[0] <= t < T_POP[1]:
            r = lerp(1400, 0, ease(seg(t, *T_POP)))
        if r > 1:
            c.save(); c.new_path()
            cloud_path(c, W / 2 + 120 * (1 - r / 1400), H / 2 + 300 * (1 - r / 1400), r, t); c.clip()
            mem_frame(c, min(max(t, T_INTO[1]), T_POP[0] - 0.01))
            c.restore(); c.new_path()
            cloud_path(c, W / 2 + 120 * (1 - r / 1400), H / 2 + 300 * (1 - r / 1400), r, t)
            c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        if T_POP[0] <= t < T_POP[1]:
            word(c, t, "pop!", W / 2, H / 2, 120, WHITE, T_POP[0] + 0.15, T_POP[1], 0.05)
        for d in DUNS:
            if d <= t < d + 0.12:
                c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.18); c.fill()
        if t < T_TITLE + 0.4:
            iris(c, W / 2, H / 2, lerp(0, 1400, ease(seg(t, T_TITLE, T_TITLE + 0.4))))
        if t >= END_T - 0.4:
            iris(c, W / 2 + (VENT_X - cx) * Z, H / 2 + (HOLE_Y + KS * (D0 - 120) - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))
    if T_YOINK <= t < T_YOINK + 0.08:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.4); c.fill()


def main(out, preview=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    if preview is not None:
        c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint(); frame(c, preview); surf.write_to_png(out); return
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                             "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint()
        frame(c, i / FPS); surf.flush(); proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close(); proc.wait()


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else None)
