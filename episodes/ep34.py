"""FRIDGE KINGDOM — Episode 34: "Two Kingdoms". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open; the title shows as a banner across the top for the first 2.3s).

Straight on from Ep 33. In the dark fridge Squeak comes spinning out of the ceiling vent and lands on Peep's head
(BOING!); Peep is thrilled (hearts). Then, from the vent: one lonely "tik..." and, a long while later, another
"tik...". Everyone looks up, then at Squeak. Squeak looks down at Peep, up at the vent, down at Peep, up at the vent
(tick... tock...), and droops. Chip steps forward, puffs out his chest, points at himself, then up at the vent: he'll
go home and keep the King company. GASP. Crumb shakes his head; Chip nods. Grandma raises her cane, Dill raises his
sword, the pickles salute. Goodbye: Crumb hugs Chip, who melts a little (drip drip); Crumb mops him one last time
with his blue-striped scarf, then ties it on him. Peep and Squeak flutter under Chip and fly him up to the vent; he
waves bye-bye and hops up into the frost. A long, quiet pause. Then: tik tik. DUN DUN.

The Duck: sitting in Chip's old cold spot (the puddle under the vent, top shelf). Its one motion: it looks up at
the vent during the long pause.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep8 import heart
from ep9 import fat_peep, crumb_bitten
from ep10 import VENT_X
from ep12 import word, hop
from ep14 import clean_duck
from ep16 import keyed
from ep17 import scarf
from ep21 import scarf_cloth
from ep22 import squeak_duck
from ep27 import flake
import ep30
from ep29 import HOLE_Y
from ep33 import (fridge_set, fridge_front, draw_gran_at, gran_top, draw_chip_at, GR_X)

DUR = 40.0
END_T = 38.5
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
WATER = (0.6, 0.84, 1.0)
CEIL = 48                   # the ceiling line: the vent hole opens above this

# ---------------- places (top shelf, left to right) ----------------
CH_X = 390                  # Chip
DUCK_X = 610                # the Duck, in Chip's old cold spot (the puddle under the vent)
PEEP_X = 790                # Peep (Squeak on its head)
CR_X = 920                  # Crumb
DI_X = 1035                 # Dill
PEEP_HEAD = 200             # Peep's head top, above its feet
SQ_S = 0.8
CHIP_H = 185                # Chip's height
CHIP_FWD = 440              # Chip after stepping forward
CR_HUG = 565                # Crumb hugging Chip

# ---------------- timeline ----------------
T_BANNER = 2.3
T_LAND = 0.45               # Squeak lands on Peep (BOING)
BOUNCES = (0.45, 0.95, 1.35)
SHOT_TIK = 3.9
TIKS = (5.0, 7.7)
SHOT_LOOK = 9.8
LOOKS = (10.5, 11.6, 12.7, 13.8)   # Squeak: Peep, vent, Peep, vent
T_DROOP = 14.7
SHOT_CHIP = 15.7
T_STEP = (16.0, 16.6)
T_PUFF = 17.0
T_SELF = (17.7, 18.9)       # points at himself
T_UPPT = (19.0, 20.0)       # points up at the vent
T_GASP = 20.0
T_NO = (20.6, 21.6)         # Crumb shakes his head
T_NOD = (21.7, 22.5)        # Chip nods
T_SALUTE = 22.6             # Grandma, Dill, the pickles
SHOT_BYE = 24.0
T_WALK = (24.0, 25.0)       # Crumb walks over
T_HUG = (25.0, 27.0)
T_MOP = (27.0, 28.4)
T_TIE = (28.5, 29.4)
T_SNIFF = 29.8
SHOT_FLY = 31.0
T_SQ_OFF = (31.0, 31.45)    # Squeak hops off Peep's head and flaps
T_UNDER = (31.45, 32.2)     # Peep + Squeak fly under Chip
T_HUP = (32.2, 32.55)       # Chip hops onto their heads
T_RISE = (32.6, 34.0)
T_WAVE = (34.0, 34.9)
T_GONE = (34.9, 35.35)      # Chip hops up into the hole
T_PAUSE = (35.4, 36.5)
T_DUCK = 35.8               # the Duck's one motion: it looks up
TIKS2 = (36.55, 36.85)
DUNS = (37.5, 37.95)

HOLE_C = (VENT_X, 100)      # centre of the hole (seen from below)


# ======================================================================
#   banner (variant B)
# ======================================================================
def banner(c, t):
    if t >= T_BANNER:
        return
    c.save(); c.translate(0, -260 * ease(seg(t, 2.0, T_BANNER)))
    rrect(c, 40, 34, W - 80, 176, 40); c.set_source_rgba(*hexc("#1C2541"), 0.88); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    text(c, "FRIDGE KINGDOM", W / 2 + 30, 112, 66, GOLD, olw=10)
    crown(c, 150, 120, 0.7, -0.2)
    text(c, "Ep. 34:  Two Kingdoms", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ======================================================================
#   states
# ======================================================================
def peep_state(t):
    """-> x, y (feet), kw, flying"""
    if t < T_LAND:
        return PEEP_X, TOP, dict(mood="love", wings="flap", look=(-0.5, -1)), False
    if t < SHOT_TIK:
        b = abs(math.sin((t - T_LAND) * 7)) * 26 * (t < 2.6)
        return PEEP_X, TOP - b, dict(mood="love", wings="flap" if t < 2.6 else "hug", look=(0, -1)), False
    if t < SHOT_LOOK:
        kw = dict(mood="happy", wings="hug", look=(-0.3, -1))
        if t >= TIKS[0]:
            kw = dict(mood="blink", wings="down", look=(-0.6, -1))
        return PEEP_X, TOP, kw, False
    if t < SHOT_CHIP:
        kw = dict(mood="happy", wings="hug", look=(0, -1))
        if t >= LOOKS[0]:
            kw = dict(mood="shock" if t >= T_DROOP else "happy", wings="hug", look=(0, -1))
        return PEEP_X, TOP, kw, False
    if t < SHOT_FLY:
        kw = dict(mood="shock", wings="hug", look=(-1, 0))
        if t >= T_SALUTE:
            kw = dict(mood="proud", wings="salute", look=(-1, 0))
        if t >= SHOT_BYE:
            kw = dict(mood="blink", wings="down", look=(-1, 0))
        return PEEP_X, TOP, kw, False
    # the flight
    fly = dict(mood="proud", wings="flap", look=(0, -1))
    if t < T_UNDER[0]:
        return PEEP_X, TOP - 30 * seg(t, SHOT_FLY, T_UNDER[0]), fly, True
    if t < T_UNDER[1]:
        p = ease(seg(t, *T_UNDER))
        return lerp(PEEP_X, CH_X_FLY - 85, p), TOP - 30 + 10 * math.sin(p * math.pi), fly, True
    gx, gy = group_pos(t)
    if t >= T_PAUSE[0] - 0.3:
        fly = dict(mood="blink", wings="flap", look=(0, -1))
    if t >= TIKS2[0]:
        fly = dict(mood="love", wings="flap", look=(0, -1))
    return gx - 85, gy + 10 * math.sin(t * 6), fly, True


CH_X_FLY = CHIP_FWD          # where Chip waits to be lifted


def group_pos(t):
    """feet of the two flyers (their mid-point) while carrying Chip."""
    x0, y0 = CH_X_FLY, TOP - 30
    if t < T_RISE[0]:
        return x0, y0
    p = ease(seg(t, *T_RISE))
    x1, y1 = VENT_X, CEIL + CHIP_H + PEEP_HEAD + 40
    return lerp(x0, x1, p), lerp(y0, y1, p)


def squeak_state(t):
    """-> x, y, kw"""
    px, py, _, _ = peep_state(t)
    head = py - PEEP_HEAD + 8
    if t < T_LAND:
        p = seg(t, -0.6, T_LAND)
        q = 1 - (1 - p) ** 1.6
        x = lerp(VENT_X + 120, px, q); y = lerp(330, head, q * q)
        return x, y, dict(eyes="shut", beak=1.0, rot=0.5 + 4 * q + 1.5)
    if t < SHOT_TIK:
        b = 0.0
        for i, b0 in enumerate(BOUNCES[:-1]):
            if b0 <= t < BOUNCES[i + 1]:
                b = (110 - 40 * i) * math.sin(math.pi * seg(t, b0, BOUNCES[i + 1]))
        sq = 1.0
        for b0 in BOUNCES:
            if b0 <= t < b0 + 0.12:
                sq = 0.7
        return px, head - b, dict(eyes="open", beak=0.8 if t < 1.6 else 0.0, sq=sq, look=(0, 1), rot=0.1 * math.sin(t * 9))
    if t < SHOT_LOOK:
        kw = dict(eyes="open", look=(0, 1))
        if t >= TIKS[0]:
            kw = dict(eyes="wide", look=(-0.6, -1))
        return px, head, kw
    if t < SHOT_CHIP:
        lk = [(0, 1), (-0.6, -1), (0, 1), (-0.6, -1)]
        kw = dict(eyes="wide", look=(-0.6, -1))
        for i, l0 in enumerate(LOOKS):
            if t >= l0:
                kw = dict(eyes="open", look=lk[i], tilt=0.15 * (1 if i % 2 else -1))
        if t >= T_DROOP:
            kw = dict(eyes="shut", look=(0, 1), tilt=-0.25, sq=0.9)
        return px, head, kw
    if t < SHOT_FLY:
        kw = dict(eyes="wide", look=(-1, 0))
        if t >= T_SALUTE:
            kw = dict(eyes="open", look=(-1, 0), beak=0.6 if t < T_SALUTE + 0.4 else 0.0)
        return px, head, kw
    # flight: hops off, flaps beside Peep (copying it), carries Chip's other foot
    fly = dict(eyes="open", look=(0, -1), beak=0.0, rot=0.12 * math.sin(t * 26))
    if t < T_SQ_OFF[1]:
        p = seg(t, *T_SQ_OFF)
        x, y = hop((px, head), (PEEP_X + 125, TOP - 40), p, 120)
        return x, y, fly
    if t < T_UNDER[1]:
        p = ease(seg(t, *T_UNDER))
        return lerp(PEEP_X + 125, CH_X_FLY + 85, p), TOP - 40 + 10 * math.sin(p * math.pi) + 8 * math.sin(t * 7), fly
    gx, gy = group_pos(t)
    if t >= TIKS2[0]:
        fly.update(beak=0.6 if t < TIKS2[0] + 0.3 else 0.0)
    return gx + 85, gy - 10 + 10 * math.sin(t * 6 + 1.5), fly


def chip_state(t):
    """-> x, y, kw, scale, scarf_on"""
    kw = dict(mood="shy", arms="down", melt=0.3, look=(1, -1))
    s = 1.0
    x = CH_X
    if t < SHOT_TIK:
        kw.update(mood="happy", look=(1, -0.5))
    elif t < SHOT_LOOK:
        kw.update(mood="shy", look=(0.3, -1))
    elif t < SHOT_CHIP:
        kw.update(mood="shy", look=(1, -0.6))
        if t >= T_DROOP:
            kw.update(look=(0.4, -1))
    if t < SHOT_CHIP:
        return x, TOP, kw, s, False
    y = TOP
    if t < T_STEP[0]:
        return x, y, dict(kw, look=(0.4, -1)), s, False
    p = seg(t, *T_STEP)
    x = lerp(CH_X, CHIP_FWD, ease(p))
    y = TOP - 50 * math.sin(math.pi * min(1.0, p))
    kw = dict(mood="happy", arms="down", melt=0.3, look=(1, 0))
    if t >= T_PUFF:
        s = 1.0 + 0.1 * ease(seg(t, T_PUFF, T_PUFF + 0.3))
        kw.update(look=(0, 0))
    if T_SELF[0] <= t < T_SELF[1]:
        kw.update(arms="cover", look=(0, 1))
    if T_UPPT[0] <= t < T_UPPT[1]:
        kw.update(arms="draw", look=(0.6, -1))
    if t >= T_GASP:
        kw.update(arms="down", look=(1, 0))
    if T_NOD[0] <= t < T_NOD[1]:
        q = seg(t, *T_NOD)
        y -= 30 * abs(math.sin(q * math.pi * 2))
        kw.update(mood="happy", look=(1, 0.3 * math.sin(q * math.pi * 4)))
    if t >= T_SALUTE:
        kw.update(arms="up", mood="happy", look=(0, 0))
    if t < SHOT_BYE:
        return x, y, kw, s, False
    s = 1.1
    # goodbye
    scarf_on = t >= T_TIE[0] + 0.5
    melt = 0.3 + 0.2 * ease(seg(t, T_HUG[0] + 0.6, T_HUG[1]))
    melt -= 0.12 * ease(seg(t, T_MOP[0], T_MOP[1]))
    kw = dict(mood="shy", arms="down", melt=melt, look=(1, -0.5), blush=0.0)
    if t >= T_HUG[0]:
        kw.update(mood="happy", look=(1, -0.6), blush=1.0)
    if T_MOP[0] <= t < T_MOP[1]:
        kw.update(mood="giggle", look=(0, 0))
    if t >= T_TIE[0]:
        kw.update(mood="happy", look=(1, -0.6))
    if t < SHOT_FLY:
        return x, y, kw, s, scarf_on
    # the flight
    kw = dict(mood="happy", arms="up", melt=0.18, look=(0, 1))
    if t < T_HUP[0]:
        return CH_X_FLY, TOP, kw, s, True
    gx, gy = group_pos(t)
    feet = gy - PEEP_HEAD + 6
    if t < T_HUP[1]:
        p = seg(t, *T_HUP)
        x, yy = hop((CH_X_FLY, TOP), (gx, feet), p, 90)
        return x, yy, kw, s, True
    kw.update(arms="out", look=(0, 1))
    if t >= T_WAVE[0]:
        w = int((t - T_WAVE[0]) * 6) % 2
        kw.update(arms="draw" if w else "out", mood="happy", look=(0, 1))
    y = feet + 10 * math.sin(t * 6)
    if t >= T_GONE[0]:
        p = seg(t, *T_GONE)
        y = feet - (CHIP_H + 120) * ease(p)
        kw.update(arms="up")
    return gx, y, kw, s, True


def crumb_state(t):
    """-> x, kw, mode (stand / hug / mop / tie)"""
    kw = dict(mood="worried", look=(-1, -1), arm="down")
    if t < SHOT_TIK:
        kw = dict(mood="sheepish", look=(-1, -1), arm="down")
    elif t < SHOT_LOOK:
        if t >= TIKS[0]:
            kw = dict(mood="worried", look=(-0.6, -1), arm="down")
    elif t < SHOT_CHIP:
        kw = dict(mood="worried", look=(-1, -0.4), arm="down")
    elif t < SHOT_BYE:
        kw = dict(mood="worried", look=(-1, 0), arm="down")
        if t >= T_GASP:
            kw = dict(mood="scared", look=(-1, 0), arm="wave_l")
        if T_NO[0] <= t < T_NO[1]:
            kw = dict(mood="scared", look=(-1 if int((t - T_NO[0]) * 8) % 2 else 1, 0), arm="down", shake=3)
        if t >= T_NO[1]:
            kw = dict(mood="worried", look=(-1, 0), arm="down")
    else:
        if t < T_WALK[1]:
            p = ease(seg(t, *T_WALK))
            return lerp(CR_X, CR_HUG, p), dict(mood="worried", look=(-1, 0), arm="down",
                                                rot=0.06 * math.sin(t * 16)), "walk"
        if t < T_MOP[0]:
            return CR_HUG, dict(mood="sheepish", look=(-1, 0.4), arm="none"), "hug"
        if t < T_TIE[0]:
            return CR_HUG, dict(mood="worried", look=(-1, 0.6), arm="none"), "mop"
        if t < T_TIE[1]:
            return CR_HUG, dict(mood="sheepish", look=(-1, 0.4), arm="none"), "tie"
        if t < T_SNIFF + 0.3:
            return CR_HUG, dict(mood="worried", look=(-1, 0), arm="down"), "stand"
        if t < SHOT_FLY:
            p = ease(seg(t, T_SNIFF + 0.3, SHOT_FLY))
            return lerp(CR_HUG, CR_X, p), dict(mood="worried", look=(-1, 0), arm="down", rot=0.05 * math.sin(t * 16)), "walk"
        kw = dict(mood="worried", look=(-0.3, -1), arm="wave_l" if T_WAVE[0] <= t < T_GONE[1] else "down")
        if t >= TIKS2[0]:
            kw = dict(mood="sheepish", look=(-0.3, -1), arm="wave_l")
        return CR_X, kw, "stand"
    return CR_X, kw, "stand"


def dill_kw(t):
    kw = dict(crown_on=False, mood="shocked", look=(-1, -1), arm="down")
    if SHOT_TIK <= t < SHOT_LOOK:
        kw.update(mood="frozen" if t >= TIKS[0] else "shocked", look=(-1, -1))
    elif SHOT_LOOK <= t < SHOT_CHIP:
        kw.update(mood="sad", look=(-1, -0.3))
    elif SHOT_CHIP <= t < SHOT_BYE:
        kw.update(mood="shocked" if t >= T_GASP else "sad", look=(-1, 0))
        if t >= T_SALUTE:
            kw.update(mood="proud", arm="up", look=(-1, 0))
    elif SHOT_BYE <= t < SHOT_FLY:
        kw.update(mood="sad", look=(-1, 0.3), arm="down")
    elif t >= SHOT_FLY:
        kw.update(mood="sad", look=(-0.6, -1), arm="up" if T_WAVE[0] <= t < T_GONE[1] else "down")
        if t >= TIKS2[0]:
            kw.update(mood="proud", arm="up")
    return kw


def duck_gaze(t):
    """The Duck's one motion: it tilts its head up toward the vent during the long pause."""
    return -0.32 * ease(seg(t, T_DUCK, T_DUCK + 0.5))


# ======================================================================
#   drawing
# ======================================================================
def draw_peep(c, t):
    px, py, pk, flying = peep_state(t)
    c.save(); c.translate(px, py); c.scale(0.9, 0.9); c.translate(-px, -py)
    fat_peep(c, px, py, 1.35, flap_t=t * (2 if flying else 1), **pk)
    c.restore()


def draw_squeak(c, t):
    sx, sy, skw = squeak_state(t)
    squeak_duck(c, sx, sy, SQ_S, t=t, **skw)
    if t >= SHOT_FLY + 0.2 and t < T_PAUSE[1] + 2:       # little wing flaps, copying Peep
        a = 0.6 * math.sin(t * 40)
        for side in (-1, 1):
            c.save(); c.translate(sx + side * 70 * SQ_S, sy - 75 * SQ_S); c.rotate(side * (0.8 + a))
            ellipse(c, side * 12, 0, 18, 28, hexc("#FFE8A3"), lw=5)
            c.restore()


def draw_chip_full(c, t):
    x, y, kw, s, scarf_on = chip_state(t)
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(-x, -y)
    draw_chip_at(c, t, x, y, kw)
    if scarf_on:
        melt = kw.get("melt", 0.3)
        k = back_out(seg(t, T_TIE[0] + 0.5, T_TIE[0] + 0.8)) if t < SHOT_FLY else 1.0
        c.save(); c.translate(x, y - (1 - 0.55 * melt) * 22); c.scale(S(0.95 * k), S(0.95 * k))
        scarf(c, 0, 80, flap=0.5 * math.sin(t * 5))
        c.restore()
    c.restore()
    return x, y, kw, s


def draw_crumb(c, t):
    x, kw, mode = crumb_state(t)
    crumb_bitten(c, x, TOP, 1.0, **kw)
    if mode == "hug":
        # both arms wrapped around Chip
        cx = chip_state(t)[0]
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x - 70, TOP - 130); c.curve_to(x - 120, TOP - 170, cx + 20, TOP - 190, cx - 40, TOP - 150); c.stroke()
        c.move_to(x - 70, TOP - 110); c.curve_to(x - 110, TOP - 60, cx + 10, TOP - 70, cx - 50, TOP - 90); c.stroke()
    elif mode == "mop":
        sw = math.sin((t - T_MOP[0]) * 14)
        cx = chip_state(t)[0]
        sx, sy = cx + 5 + 35 * sw, TOP - 110 + 30 * math.cos((t - T_MOP[0]) * 14)
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for ay in (-130, -100):
            c.move_to(x - 66, TOP + ay); c.line_to(sx + 40, sy + (ay + 115) * 0.3); c.stroke()
        scarf_cloth(c, sx, sy, 80, 80, rot=0.3 * sw, wet=seg(t, T_MOP[0], T_MOP[1]))
    elif mode == "tie":
        p = seg(t, *T_TIE)
        cx = chip_state(t)[0]
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if p < 0.55:
            q = p / 0.55
            sx, sy = lerp(cx + 70, cx + 10, q), TOP - 45
            for ay in (-130, -100):
                c.move_to(x - 66, TOP + ay); c.line_to(sx + 40, sy + (ay + 115) * 0.3); c.stroke()
            scarf_cloth(c, sx, sy, lerp(80, 170, q), lerp(80, 36, q), rot=0.0, wet=0.6)
        else:
            k = 6 * math.sin(t * 30)
            c.move_to(x - 66, TOP - 110); c.line_to(cx + 40 + k, TOP - 50); c.stroke()
            c.move_to(x - 66, TOP - 90); c.line_to(cx + 40 - k, TOP - 40); c.stroke()


def draw_pyr(c, t):
    look = (1, -1)
    arms = "down"
    if SHOT_CHIP <= t < SHOT_FLY:
        look = (1, 0)
    if T_SALUTE + 0.3 <= t < SHOT_BYE:
        arms = "up"
    if t >= SHOT_FLY:
        look = (1, -1)
    if t >= TIKS2[0]:
        arms = "up"
    for i in (0, 1, 2, 3, 4):
        sx, sy = ep30.slot_pos(i)
        k = ep30.PYR_K[i]
        c.save(); c.translate(sx, sy); c.scale(ep30.PK, ep30.PK)
        pickle_kid(c, 0, 0, k, look=look, arms=arms, mood="calm")
        c.restore()


def draw_gran(c, t):
    kw = dict(age=1.0, cane="down", look=(1, -1), mood="stern", frosty=1.0)
    if SHOT_LOOK <= t < SHOT_CHIP:
        kw.update(look=(1, 0))
    if SHOT_CHIP <= t < SHOT_FLY:
        kw.update(look=(1, 0), mood="shock" if T_GASP <= t < T_SALUTE else "stern")
        if t >= T_SALUTE:
            kw.update(cane="up", mood="closed")
    if t >= TIKS2[0]:
        kw.update(mood="closed", cane="up")
    draw_gran_at(c, GR_X, gran_top(), kw)


def cold_air(c, t, k=1.0):
    for j in range(10):
        s0 = (t * 0.25 + j / 10) % 1
        ellipse(c, VENT_X + 110 * math.sin(j * 2.3 + t * 0.7), lerp(HOLE_Y, TOP - 40, s0), 22, 22, (1, 1, 1), stroke=False)
    c.set_source_rgba(1, 1, 1, 0)


def scene(c, t):
    fridge_set(c, t)
    c.save(); c.push_group()
    cold_air(c, t)
    c.pop_group_to_source(); c.paint_with_alpha(0.35); c.restore()
    fridge_front(c, t)
    # the lonely flake drifting down from the vent after the first tik
    if TIKS[0] <= t < SHOT_LOOK + 1.2:
        p = seg(t, TIKS[0], SHOT_LOOK + 1.2)
        flake(c, VENT_X + 60 * math.sin(p * 9), lerp(HOLE_Y + 40, TOP - 60, p), 26, t, 0.95)
    draw_pyr(c, t)
    draw_gran(c, t)
    # the Duck, in Chip's old cold spot
    clean_duck(c, DUCK_X, TOP - 4, tilt=duck_gaze(t), gaze=0.0, s=0.85, frosty=1.0)
    dill(c, DI_X, TOP, **dill_kw(t))
    flying = t >= T_SQ_OFF[0]
    # Crumb behind Chip when walking/standing, Chip in front
    x, ckw, mode = crumb_state(t)
    if mode in ("walk", "stand"):
        if mode == "stand":
            draw_crumb(c, t)
        if not flying:
            draw_peep(c, t)
            draw_squeak(c, t)
        if mode == "walk":
            draw_crumb(c, t)
        if not flying:
            draw_chip_full(c, t)
    else:
        if not flying:
            draw_peep(c, t)
            draw_squeak(c, t)
        draw_chip_full(c, t)
        draw_crumb(c, t)
    # dim: the door is shut
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.2); c.fill()
    if flying:
        c.save(); c.rectangle(-900, CEIL, 3800, 4000); c.clip()
        if t >= T_HUP[0]:
            pass
        draw_peep(c, t)
        draw_squeak(c, t)
        c.restore()
        c.save(); c.rectangle(-900, 128, 3800, 4000); c.rectangle(398, 24, 324, 110); c.clip()
        draw_chip_full(c, t)
        if t >= T_RISE[1]:                       # the dark inside of the vent swallows him
            c.rectangle(398, 24, 324, 110); c.set_source_rgba(0.04, 0.08, 0.16, 0.45 * seg(t, T_GONE[0], T_GONE[1])); c.fill()
        c.restore()
    drips(c, t)
    puffs(c, t)
    hearts(c, t)
    words(c, t)


def drips(c, t):
    if not (T_HUG[0] + 0.6 <= t < T_MOP[0]):
        return
    cx = chip_state(t)[0]
    tt = T_HUG[0] + 0.6
    k = 0
    while tt < T_MOP[0]:
        if tt <= t < tt + 0.5:
            p = seg(t, tt, tt + 0.5)
            x = cx + (-50, 45, -10)[k % 3]
            y = lerp(TOP - 110, TOP - 10, p * p)
            c.save(); c.translate(x, y)
            c.move_to(0, -18); c.curve_to(13, -2, 15, 13, 0, 18); c.curve_to(-15, 13, -13, -2, 0, -18); c.close_path()
            c.set_source_rgba(*WATER, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
            c.restore()
        tt += 0.3; k += 1


def puffs(c, t):
    """frost puffs from the hole: each tik, and when Chip goes up."""
    for t0, big in ((TIKS[0], 0.6), (TIKS[1], 0.6), (T_GONE[0] + 0.2, 1.3), (TIKS2[0], 0.5), (TIKS2[1], 0.5)):
        if t0 <= t < t0 + 0.9:
            q = seg(t, t0, t0 + 0.9)
            rnd = random.Random(int(t0 * 10))
            for j in range(9):
                a = rnd.uniform(0.2, math.pi - 0.2)
                d = (40 + 160 * ease_out(q)) * big
                r = (28 + 20 * rnd.random()) * big * (1 - 0.6 * q)
                ellipse(c, VENT_X + math.cos(a) * d * 1.4, 150 + math.sin(a) * d * 0.6, r, r, (1, 1, 1), stroke=False)


def hearts(c, t):
    if T_LAND <= t < 3.6:
        for j in range(4):
            t0 = T_LAND + 0.15 + 0.6 * j
            if t0 <= t < t0 + 1.2:
                q = seg(t, t0, t0 + 1.2)
                heart(c, PEEP_X + (-90 if j % 2 else 90) + 20 * math.sin(q * 8), TOP - 260 - 220 * q, 1.0, 1 - q)
    if T_HUG[0] + 0.2 <= t < T_MOP[0]:
        q = seg(t, T_HUG[0] + 0.2, T_MOP[0])
        heart(c, (chip_state(t)[0] + CR_HUG) / 2, TOP - 330 - 120 * q, 1.2, 1 - q * 0.6)
    if TIKS2[0] + 0.1 <= t < END_T:
        q = seg(t, TIKS2[0] + 0.1, TIKS2[0] + 1.3)
        heart(c, VENT_X + 30, 200 - 60 * q, 0.8 + 0.4 * back_out(min(1, q * 3)), 1 - 0.5 * q)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("BOING!", PEEP_X - 60, TOP - 460, 110, GOLD, T_LAND, 0.7, -0.06)
    w("peep!!", PEEP_X + 60, TOP - 320, 66, GOLD, 1.0, 0.8, 0.06)
    w("tik...", VENT_X + 210, 230, 74, ICY, TIKS[0], 1.6, 0.05)
    w("tik...", VENT_X - 200, 260, 74, ICY, TIKS[1], 1.6, -0.05)
    w("tick", PEEP_X - 220, TOP - 420, 54, WHITE, LOOKS[0], 0.7, -0.08)
    w("tock", PEEP_X + 180, TOP - 440, 54, WHITE, LOOKS[1], 0.7, 0.08)
    w("tick", PEEP_X - 220, TOP - 420, 54, WHITE, LOOKS[2], 0.7, -0.08)
    w("tock", PEEP_X + 180, TOP - 440, 54, WHITE, LOOKS[3], 0.7, 0.08)
    w("...", PEEP_X, TOP - 420, 80, WHITE, T_DROOP + 0.2, 0.8)
    w("ahem!", CHIP_FWD - 40, TOP - 330, 70, ICY, T_STEP[0] + 0.1, 0.7, -0.05)
    w("me!", CHIP_FWD + 10, TOP - 360, 84, GOLD, T_SELF[0] + 0.1, 1.0, 0.05)
    w("GASP!", 650, TOP - 520, 110, WHITE, T_GASP, 0.7, -0.05)
    w("nuh-uh!", CR_X - 40, TOP - 400, 62, WHITE, T_NO[0], 1.0, 0.06)
    w("mm-hm!", CHIP_FWD, TOP - 360, 66, ICY, T_NOD[0], 0.8, -0.05)
    w("HYAAA!", DI_X - 140, TOP - 450, 80, RED, T_SALUTE, 0.8, 0.06)
    w("drip", CHIP_FWD - 140, TOP - 40, 50, ICY, T_HUG[0] + 1.0, 0.6, -0.05)
    w("drip", CHIP_FWD + 130, TOP - 70, 50, ICY, T_HUG[0] + 1.6, 0.6, 0.05)
    w("sniff.", CR_HUG + 60, TOP - 380, 60, WHITE, T_SNIFF, 0.9, 0.05)
    w("flap flap flap", 600, TOP - 470, 56, WHITE, T_UNDER[0], 1.0, -0.04)
    w("hup!", CHIP_FWD + 190, TOP - 290, 70, ICY, T_HUP[0], 0.5, 0.05)
    w("bye bye!", VENT_X + 240, 380, 70, ICY, T_WAVE[0], 1.0, 0.05)
    w("fsshh", VENT_X - 230, 180, 60, WHITE, T_GONE[0] + 0.2, 0.7, -0.05)
    w("tik", VENT_X - 160, 240, 80, ICY, TIKS2[0], 1.6, -0.06)
    w("tik", VENT_X + 170, 230, 80, ICY, TIKS2[1], 1.3, 0.06)


# ======================================================================
#   camera
# ======================================================================
def cam(t):
    keys = [(0.0, 790, 450, 1.8), (1.6, 790, 460, 1.75), (SHOT_TIK - 0.1, 760, 450, 1.6),
            (4.7, 600, 330, 1.3), (8.4, 600, 330, 1.3), (9.4, 620, 380, 1.2),
            (SHOT_LOOK + 0.4, 780, 460, 1.9), (T_DROOP + 0.6, 790, 470, 2.0),
            (SHOT_CHIP + 0.3, 470, 480, 1.8), (T_UPPT[0], 480, 430, 1.6), (T_GASP, 600, 380, 1.15),
            (T_SALUTE + 1.0, 600, 380, 1.15),
            (SHOT_BYE + 0.4, 520, 480, 1.75), (T_TIE[1], 510, 490, 1.85), (SHOT_FLY - 0.2, 600, 420, 1.4),
            (T_RISE[0], 560, 360, 1.3), (T_WAVE[0], 560, 300, 1.3), (T_PAUSE[0], 590, 340, 1.2),
            (TIKS2[0], 590, 340, 1.2), (END_T, 570, 280, 1.4)]
    cx, cy, z = keyed(keys, t)
    if T_LAND <= t < T_LAND + 0.25:
        q = 10 * (1 - seg(t, T_LAND, T_LAND + 0.25)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ======================================================================
def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    cx, cy, Z = cam(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    scene(c, t)
    c.restore()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.18); c.fill()
    if t >= END_T - 0.4:
        iris(c, W / 2 + (VENT_X - cx) * Z, H / 2 + (170 - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))
    banner(c, t)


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
