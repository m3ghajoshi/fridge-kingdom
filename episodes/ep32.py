"""FRIDGE KINGDOM — Episode 32: "Melting Majesty". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open): the first frame is mid-action (the crownless Ice King dripping, Dill holding the crown in
horror); the title shows as a banner across the top for the first 2s.

Straight on from Ep 31. The King, still stuck upside down in the vent, is melting without his crown. Drips rain
down; one plips on Dill. Dill runs, jumps and jams the crown back on (CLUNK): the King sighs with relief... and
keeps dripping. Dill whistles everyone up. Cooling montage: Peep hovers and flaps a breeze at his face, Crumb fans
him with the scarf, the Jar pickles hold up frozen peas and pass one to Grandma, who presses it to his cheek, and
Chip hugs the top of his head (and blushes, and melts). Still dripping. "Psst!": Wilt pops up from the crisper
drawer and points at the cold freezer air leaking past the King's shoulder down to a frosty spot on the bottom
shelf. Dill and Crumb shove the King's long right arm all the way down into it: FSSSH, the hand frosts over and
the drips slow: it helps, a little. THMP THMP THMP: footsteps. The door opens, warm kitchen air rolls in, and the
King droops and groans, melting fast. The Hand reaches in, hovers... then turns toward the giant ice pop stuck in
the ceiling and reaches for it. The Duck, on top of the fallen milk carton, turns its head up. DUN DUN.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid, wilt
from ep8 import heart
from ep9 import fat_peep, crumb_bitten, GRAN_HEAD
from ep10 import VENT_X, hand_cuffed
from ep12 import word, hop
from ep14 import clean_duck
from ep15 import puddle
from ep16 import keyed
from ep17 import poof, lightbulb
from ep19 import frozen_pea, icicle
from ep21 import scarf_cloth
from ep22 import squeak_duck
from ep23 import draw_chip
import ep26
import ep27
from ep27 import flake
import ep28
import ep29
from ep29 import king_crown, HOLE_Y, KS
import ep30
from ep30 import gran30, arm_path, hand_open, hand_tray, slot_pos, PYR_K, PALM_PAT, GSC_P, D0, ph, PK, CK
import ep31

DUR = 40.0
END_T = 38.5
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
PINK = hexc("#FF8FAB")
ORANGE = hexc("#FFA94D")
WATER = (0.6, 0.84, 1.0)

# ---------------- places ----------------
DI0 = 850                  # Dill, top shelf, holding the crown (end of Ep 31)
DI_RUN = 760
DI_B = 1040                # where Dill stands after the CLUNK
CR_B, CH_B = 215, 420      # Crumb (+Peep) and Chip on the bottom shelf (end of Ep 31)
CR_T = 905                 # Crumb fanning, top shelf (right of the King's head)
CH_T = 585                 # Chip hugging the top of the King's head, top shelf
PEEP_FAN = (790, 470)      # Peep hovering by the King's right cheek
COLD = 860                 # the frosty spot on the bottom shelf where freezer air pools
DUCK_X = 40                # the Duck, on top of the fallen milk carton
WILT_X = 600

# ---------------- timing ----------------
T_BANNER = 2.3
T_PLIP = 1.2
T_LOOK = 2.4
T_RUN = (3.5, 4.15)
T_JUMP = (4.15, 4.75)
T_CLUNK = 4.75
T_BACK = (4.75, 5.35)
T_AHH = (5.3, 6.6)
T_YAY = 5.7
T_STILL = 6.9              # a drip falls: still melting
T_DOTS = 7.5
T_WHISTLE = 8.2
M = [9.2, 11.4, 13.6, 15.8]
M_END = 18.0
T_TOSS = (14.3, 14.9)      # top pickle tosses a pea to Grandma
T_CHIPMELT = 16.9
T_PANT = 18.0
T_PSST = 18.4
T_WILT = (18.4, 18.9)
T_POINT = 19.1
T_SEE = 19.6
T_SHOVE = (20.2, 21.6)
T_FSSH = 21.6
T_RELIEF = (21.9, 23.7)
T_LITTLE = 23.0
STEPS = [24.2, 24.8, 25.4]
T_OPEN = (26.0, 26.6)
T_WARM = (26.3, 28.8)
T_GROAN = 27.0
T_HAND = (30.6, 31.9)
T_HOVER = (31.9, 33.6)
T_Q = 32.9
T_TURN = 33.6
T_REACH = (34.0, 35.5)
T_GASP = 35.1
T_DUCK = (35.8, 36.9)
T_CREEP = (36.9, 38.5)
DUNS = (37.5, 37.95)


# ---------------- banner (variant B) ----------------
def banner(c, t):
    if t >= T_BANNER:
        return
    c.save(); c.translate(0, -260 * ease(seg(t, 2.0, T_BANNER)))
    rrect(c, 40, 34, W - 80, 176, 40); c.set_source_rgba(*hexc("#1C2541"), 0.88); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    text(c, "FRIDGE KINGDOM", W / 2 + 30, 112, 66, GOLD, olw=10)
    crown(c, 150, 120, 0.7, -0.2)
    text(c, "Ep. 32:  Melting Majesty", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ---------------- the King: melt, droop, face ----------------
MK = [(0.0, 0.9), (T_CLUNK, 1.0), (5.8, 0.8), (T_STILL, 0.82), (8.0, 0.92), (M[0], 0.92), (M[0] + 1.0, 0.8),
      (M[1], 0.88), (M[1] + 1.0, 0.78), (M[2], 0.86), (M[2] + 1.6, 0.72), (M[3], 0.8), (M[3] + 1.0, 0.62),
      (M_END, 0.8), (T_FSSH, 0.86), (T_RELIEF[1], 0.55), (T_OPEN[0], 0.6), (T_WARM[1], 1.35), (END_T, 1.45)]


def melt(t):
    return keyed(MK, t)[0]


def droop(t):
    return 30 * ease(seg(t, T_WARM[0], T_WARM[1]))


def head_d(t):
    d = D0 + 40 * min(1.0, melt(t)) + droop(t)
    if T_CLUNK <= t < T_CLUNK + 0.6:
        d += 26 * math.exp(-(t - T_CLUNK) * 6) * math.sin((t - T_CLUNK) * 28)
    return d


def crown_on(t):
    return t >= T_CLUNK


def face(t):
    f = dict(look=(0.0, 0.0), slit=0.0, squeeze=0.0, mouth=0.0, glow=0.0, brow=0.0, tear=0.0, blink=0.0,
             smile=0.0, oh=0.0, wob=0.0)
    if t < T_CLUNK:                                   # panic, eyes darting
        f.update(brow=1.0, oh=0.9, wob=0.5, look=(0.7 * math.sin(t * 3), 0.5 + 0.4 * math.sin(t * 2.1)))
        if t >= T_JUMP[0]:
            f.update(look=(0.8, 1.0), oh=1.0)
        return f
    if t < T_AHH[0]:                                  # CLUNK: blink
        f.update(blink=0.8, brow=0.3)
        return f
    if t < T_STILL + 0.2:                             # ahhh
        f.update(smile=1.0, brow=0.4)
        return f
    if t < M[0]:                                      # still dripping
        f.update(brow=1.0, oh=0.4, look=(0.3, 1.0), tear=0.6)
        return f
    if t < M_END:                                     # montage: each helper brings an "ahh"
        i = max(j for j in range(4) if t >= M[j])
        if t - M[i] < 1.4 or (i == 3 and t < T_CHIPMELT):
            f.update(smile=1.0, brow=0.5)
            if i == 2 and t >= T_TOSS[1]:
                f.update(tear=0.3)
        else:
            f.update(brow=1.0, oh=0.35, look=(0.0, 1.0))
        if i == 3 and t >= T_CHIPMELT:
            f.update(smile=0.0, oh=0.7, brow=0.2, look=(0.0, 1.0))
        return f
    if t < T_POINT:                                   # weary
        f.update(brow=1.0, oh=0.3, look=(0.0, 1.0), blink=0.3)
        return f
    if t < T_FSSH:                                    # looks down at Wilt / the cold spot; the shove
        f.update(brow=0.4, oh=0.6, look=(0.6, 1.0))
        if t >= T_SHOVE[0]:
            f.update(oh=1.0, look=(1.0, 1.0), wob=0.3)
        return f
    if t < STEPS[0]:                                  # relief
        f.update(smile=1.0, brow=0.6)
        if t >= T_LITTLE:
            f.update(smile=0.0, brow=0.8, oh=0.25, look=(0.0, 1.0))
        return f
    if t < T_OPEN[0]:                                 # footsteps: eyes go round
        f.update(oh=0.8, look=(0.4, 1.0), brow=-0.2)
        return f
    if t < T_HOVER[0]:                                # warm air: squeeze, groan
        f.update(squeeze=1.0, oh=1.0, wob=0.9, brow=1.0)
        if t < T_GROAN:
            f.update(squeeze=0.0, oh=1.0, look=(0.0, 1.0))
        return f
    if t < T_TURN:                                    # woozy, watching the Hand
        f.update(oh=0.7, wob=0.5, brow=1.0, look=(1.0, 1.0), blink=0.35)
        return f
    f.update(oh=1.0, wob=0.6, brow=-0.3, look=(1.0, 1.0), slit=0.0)  # it's reaching for HIM
    return f


# king31 (ep31) reads these module globals: point them at this episode's timeline
ep31.king_face31 = face
ep31.melt_k = melt
ep31.head_d = head_d
ep31.crown_on = crown_on
ep31.T_YOINK = T_CLUNK          # king31 wobbles his head right after T_YOINK: here, the CLUNK


def to_world(lx, ly, D):
    return VENT_X + KS * lx, HOLE_Y + KS * (D + ly)


def crown_world(t):
    return to_world(0, -18, head_d(t))


# ---------------- the King's arms ----------------
IDLE_R = (VENT_X + 330, 215, (0.55, -0.83))
IN_MIST = (COLD + 10, F - 40, (0.0, 1.0))


def right_hand(t):
    """-> hx, hy, (dx, dy), frost 0..1"""
    ix, iy, idir = IDLE_R
    if t < T_SHOVE[0]:
        return ix + 8 * math.sin(t * 2.3), iy, idir, 0.0
    if t < T_FSSH:
        p = seg(t, *T_SHOVE)
        q = ease(p)
        # two heaves: it gives a bit, sticks, then gives all the way
        q = 0.45 * ease(seg(p, 0.0, 0.4)) + 0.55 * ease(seg(p, 0.55, 1.0))
        d = (lerp(idir[0], 0.0, q), lerp(idir[1], 1.0, min(1, q * 1.6)))
        return lerp(ix, IN_MIST[0], q), lerp(iy, IN_MIST[1], q), d, 0.0
    fr = ease(seg(t, T_FSSH, T_FSSH + 0.8))
    hx, hy = IN_MIST[0], IN_MIST[1] + 6 * math.sin(t * 2)
    if t >= T_WARM[0]:                                 # warm air: the arm goes limp and slides a little
        hy += 20 * ease(seg(t, *T_WARM))
        fr *= 1 - ease(seg(t, T_WARM[0], T_WARM[1]))
    return hx, hy, IN_MIST[2], fr


def palm_y(t):
    return PALM_PAT[1] + 4 * math.sin(t * 2.4) + 30 * (melt(t) - 0.9) + droop(t) * 0.8


def draw_left_arm(c, t):
    c.save(); c.rectangle(-900, 62, 3600, F + 10 - 62); c.clip()
    lx, ly = PALM_PAT[0], palm_y(t)
    arm_path(c, -1, lx - 70, ly + 40, 0.6, -0.8)
    hand_tray(c, lx, ly, t)
    c.restore()


def draw_arms(c, t):
    c.save(); c.rectangle(-900, 62, 3600, F + 10 - 62); c.clip()
    hx, hy, (dx, dy), fr = right_hand(t)
    arm_path(c, 1, hx, hy, dx, dy)
    hand_open(c, hx, hy, dx, dy, t, wiggle=0.25 if t < T_SHOVE[0] else 0.05)
    if fr > 0.01:                                      # frost on the cooled hand
        c.save(); c.translate(hx, hy)
        for j in range(7):
            a = j * 0.9
            flake(c, 60 * math.cos(a), 40 + 50 * math.sin(a), 16, t + j, fr)
        c.restore()
    c.restore()


# ---------------- Grandma (on the King's left palm) ----------------
def draw_gran(c, t):
    x, y = PALM_PAT[0] - 8, palm_y(t)
    kw = dict(age=1.0, cane="down", look=(1, -0.6), mood="shock", frosty=1.0)
    if t < T_CLUNK:
        kw.update(cane="up", mood="angry", look=(1, 1))           # still shaking her cane at Dill
    elif t < T_STILL:
        kw.update(mood="happy")
    elif t < M[2]:
        kw.update(mood="soft", look=(1, -0.3))
    if M[2] <= t < M_END:
        kw.update(mood="soft", look=(1, -1))
        if t >= T_TOSS[1]:
            pr = 1 + 0.06 * math.sin(t * 9)
            kw.update(mood="happy", held=lambda c2: frozen_pea(c2, 0, -6, 24 * pr, 0.3))
    if t >= M_END:
        kw.update(mood="soft", look=(1, 1))
    if t >= STEPS[0]:
        kw.update(mood="shock", look=(1, 0.3))
    if t >= T_OPEN[1]:
        kw.update(mood="shock", look=(1, 1))
    c.save(); c.translate(x, y); c.scale(GSC_P, GSC_P)
    gran30(c, 0, 0, **kw)
    c.restore()
    k = GSC_P / ep30.GSC
    crown(c, x + GRAN_HEAD[0] * k, y + GRAN_HEAD[1] * k, 0.72 * k, -0.2)


# ---------------- the pickles (pyramid, top shelf left) ----------------
def draw_pyramid(c, t):
    for i in (0, 1, 2, 3, 4):
        sx, sy = slot_pos(i)
        k = PYR_K[i]
        look, mood, arms = (1, -1), "calm", "down"
        if t < T_CLUNK:
            mood = "shock"
        if M[2] <= t:
            arms = "up"
            mood = "calm"
        if t >= STEPS[0]:
            mood = "shock"
            look = (1, 0)
        jig = 4 * math.sin(t * 12 + i) if M[2] <= t < M_END else 0.0
        c.save(); c.translate(sx, sy + jig); c.scale(PK, PK)
        pickle_kid(c, 0, 0, k, look=look, arms=arms, mood=mood)
        c.restore()
        if M[2] <= t:
            # a frozen pea held up overhead (the top-right one throws its pea to Grandma)
            if i == 4 and t >= T_TOSS[0]:
                if t < T_TOSS[1]:
                    p = seg(t, *T_TOSS)
                    x, y = hop((sx, sy - ph(k) - 22), (PALM_PAT[0] + 34 - 8, palm_y(t) - 150), p, 160)
                    frozen_pea(c, x, y, 24, p * 8)
                continue
            frozen_pea(c, sx, sy - ph(k) - 22 + jig, 24, 0.4 * i)


# ---------------- Squeak (hugging the King's nose) ----------------
def draw_squeak(c, t):
    D = head_d(t)
    x, y = VENT_X, HOLE_Y + KS * (D - 222) + 95
    kw = dict(look=(0, -1), eyes="shut", sq=0.92, wet=min(1.0, melt(t)))
    if t < T_CLUNK:
        kw.update(eyes="wide", look=(1, 1), shiver=0.6)
    if STEPS[0] <= t:
        kw.update(eyes="wide", look=(0, 1), shiver=0.0)
    if T_OPEN[0] <= t:
        y += 26 * ease(seg(t, *T_WARM))          # slipping on the wet nose
        kw.update(shiver=0.4)
    squeak_duck(c, x, y, 0.85, t=t, **kw)


# ---------------- Dill ----------------
def dill_state(t):
    """-> x, y, kw, holding crown?"""
    if t < T_RUN[0]:
        kw = dict(crown_on=False, mood="shocked", look=(-1, -1), arm="reach")
        if t >= T_LOOK:
            kw["look"] = (0, -1) if t < T_LOOK + 0.4 else (-1, -1)
        return DI0, TOP, kw, True
    if t < T_JUMP[0]:
        p = seg(t, *T_RUN)
        return lerp(DI0, DI_RUN, ease(p)), TOP - abs(math.sin(p * math.pi * 4)) * 18, dict(crown_on=False, mood="angry", look=(-1, -1), arm="reach"), True
    if t < T_CLUNK:
        p = seg(t, *T_JUMP)
        x, y = hop((DI_RUN, TOP), (700, TOP - 60), p, 260)
        return x, y, dict(crown_on=False, mood="angry", look=(-1, -1), arm="reach"), p < 0.5
    if t < T_BACK[1]:
        p = seg(t, *T_BACK)
        x, y = hop((700, TOP - 60), (DI_B, TOP), p, 120)
        return x, y, dict(crown_on=False, mood="proud", look=(-1, -1), arm="reach", rot=0.25 * math.sin(math.pi * p)), False
    kw = dict(crown_on=False, mood="proud", look=(-1, -1), arm="down")
    if T_YAY <= t < T_STILL:
        kw.update(arm="up", sq=1 + 0.05 * math.sin((t - T_YAY) * 14))
    if T_STILL <= t:
        kw.update(mood="sad", look=(-1, -1), arm="down")
    if T_WHISTLE <= t < M[0]:
        kw.update(mood="angry", arm="up", look=(-1, 0.5))
    if M[0] <= t:
        kw.update(mood="proud", arm="cross", look=(-1, -1))
    if M_END <= t:
        kw.update(mood="sad", arm="down", look=(-1, -1), sq=1 + 0.03 * math.sin(t * 8))
    if T_SEE <= t:
        kw.update(mood="shocked", look=(-1, 1), arm="down")
    return DI_B, TOP, kw, False


def dill_shove(t):
    """During the shove Dill stands by the King's wrist and pushes it down."""
    if not (T_SEE + 0.2 <= t < T_RELIEF[0] + 0.6):
        return None
    hx, hy, _, _ = right_hand(t)
    x = 1010
    kw = dict(crown_on=False, mood="angry", look=(-1, 0), arm="pound", sq=1 - 0.05 * abs(math.sin(t * 10)))
    if t >= T_FSSH:
        kw.update(mood="proud", arm="up", sq=1.0)
    return x, TOP, kw


def draw_dill(c, t):
    s = dill_shove(t)
    if s is not None:
        x, y, kw = s
        dill(c, x, y, **kw)
        return
    if t >= T_RELIEF[0] + 0.6:
        x, y, kw, _ = DI_B, TOP, None, False
        kw = dict(crown_on=False, mood="proud", look=(-1, -1), arm="down")
        if STEPS[0] <= t:
            kw.update(mood="shocked", look=(0, 0.2))
        if T_OPEN[0] <= t:
            kw.update(mood="frozen" if t < T_OPEN[1] else "shocked", look=(0, 0), shake=2 if t >= T_GROAN else 0)
        if T_HAND[0] <= t:
            kw.update(mood="shocked", look=(-0.5, 1), shake=0)
        if T_GASP <= t:
            kw.update(arm="up", look=(-1, 0.5))
        dill(c, x, y, **kw)
        sweat(c, t, x + 70, y - 260, T_WARM[0])
        return
    x, y, kw, holding = dill_state(t)
    dill(c, x, y, **kw)
    if holding:
        # the crown, spikes up, held overhead (as at the end of Ep 31)
        c.save(); c.translate(x - 10, y - 300); c.scale(0.8, -0.8); king_crown(c, 1.0); c.restore()
    elif T_JUMP[0] <= t < T_CLUNK:
        # it flips over in the air onto his head
        p = ease(seg(t, T_JUMP[0] + 0.3, T_CLUNK))
        hx, hy = x - 10, y - 300
        cx, cy = crown_world(t)
        px, py = lerp(hx, cx, p), lerp(hy, cy, p) - 80 * math.sin(math.pi * p)
        sy = lerp(-0.8, KS, p)
        c.save(); c.translate(px, py); c.rotate(-0.6 * math.sin(math.pi * p)); c.scale(lerp(0.8, KS, p), S(sy) if sy > 0 else -S(-sy))
        king_crown(c, 1.0); c.restore()


def sweat(c, t, x, y, t0):
    if t < t0:
        return
    for j in range(2):
        q = ((t - t0) * 1.4 + j * 0.5) % 1
        c.save(); c.translate(x + 30 * j, y + 60 * q); c.scale(0.8, 0.8)
        c.move_to(0, -20); c.curve_to(14, -2, 16, 14, 0, 20); c.curve_to(-16, 14, -14, -2, 0, -20); c.close_path()
        c.set_source_rgba(0.75, 0.92, 1, 1 - q); c.fill_preserve(); c.set_source_rgba(*INK, 1 - q); c.set_line_width(4); c.stroke()
        c.restore()


# ---------------- Crumb, Peep, Chip ----------------
def crumb_up(t):
    return t >= M[1]


def draw_crumb_top(c, t):
    if not crumb_up(t):
        return
    x, y = CR_T, TOP
    fanning = t < M_END or (STEPS[0] - 0.5 > t >= T_OPEN[0]) or t >= T_OPEN[1]
    if T_SEE <= t < T_RELIEF[0] + 0.6:
        # leaning on the King's arm, shoving it down with Dill
        lean = 0.18 if T_SHOVE[0] <= t < T_FSSH else 0.0
        crumb_bitten(c, x - 20, y, 1.0, rot=-lean, mood="scared" if lean else "worried", look=(-1, 1), arm="wave_l")
        return
    if STEPS[0] <= t < T_OPEN[1]:
        crumb_bitten(c, x, y, 1.0, mood="scared", look=(0, 0.2), arm="down", shake=2)
        return
    if not fanning:
        crumb_bitten(c, x, y, 1.0, mood="worried", look=(1, -1), arm="down")
        return
    speed = 14 if t < M_END else 20
    sw = math.sin(t * speed)
    mood = "worried" if t < T_OPEN[0] else "scared"
    crumb_bitten(c, x, y, 1.0, mood=mood, look=(1, -1), arm="none", shake=2 if t >= T_OPEN[1] else 0)
    sx, sy = x - 150 + 25 * sw, y - 210 + 60 * sw
    c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ay in (-170, -120):
        c.move_to(x - 40, y + ay); c.line_to(sx + 50, sy + (ay + 145) * 0.4); c.stroke()
    scarf_cloth(c, sx, sy, 120, 150, rot=0.35 * sw)
    if t >= T_OPEN[1]:
        sweat(c, t, x + 80, y - 240, T_OPEN[1])


def peep_state(t):
    """-> x, y, kw, flying"""
    home = (CR_B, F - 280)
    if t < M[0]:
        kw = dict(mood="shock", wings="hug", look=(0.4, -1))
        if t >= T_WHISTLE:
            kw = dict(mood="proud", wings="salute", look=(1, -1))
        return home[0], home[1], kw, False
    x, y = PEEP_FAN[0], PEEP_FAN[1] + 10 * math.sin(t * 9)
    kw = dict(mood="proud", wings="flap", look=(-1, -0.3), face=-1.0)
    if M_END <= t < T_SEE:
        kw.update(mood="blink")
    if T_SEE <= t < STEPS[0]:
        kw.update(mood="happy", look=(1, 1))
    if STEPS[0] <= t:
        kw.update(mood="shock", look=(0, 0))
    if T_HAND[0] <= t:
        kw.update(mood="shock", look=(1, 1))
    return x, y, kw, True


def draw_peep_flying(c, t):
    px, py, pk, flying = peep_state(t)
    if not flying:
        return
    c.save(); c.translate(px, py); c.scale(0.9, 0.9); c.translate(-px, -py)
    gl = cairo.RadialGradient(px, py - 100, 10, px, py - 100, 200)
    gl.add_color_stop_rgba(0, 1, 0.85, 0.3, 0.45); gl.add_color_stop_rgba(1, 1, 0.85, 0.3, 0)
    c.new_path(); c.arc(px, py - 100, 200, 0, 2 * math.pi); c.set_source(gl); c.fill()
    fat_peep(c, px, py, 1.35, flap_t=t * 2, **pk)
    c.restore()
    # breeze lines toward his face
    if t < STEPS[0]:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(3):
            q = (t * 2.2 + j / 3) % 1
            x0 = px - 130 - 160 * q
            y0 = py - 150 + 50 * (j - 1)
            c.set_source_rgba(1, 1, 1, 0.9 * (1 - q)); c.set_line_width(7)
            c.move_to(x0, y0); c.curve_to(x0 - 30, y0 - 18, x0 - 60, y0 + 18, x0 - 90, y0); c.stroke()


def chip_up(t):
    return t >= M[3]


def chip_kw(t):
    if not chip_up(t):
        kw = dict(mood="scared", arms="cover")
        if t >= T_WHISTLE:
            kw = dict(mood="eep", arms="out")
        return kw
    kw = dict(mood="happy", arms="up", blush=1.0 if t >= M[3] + 0.5 else 0.0)
    if t >= T_CHIPMELT:
        kw.update(mood="eep", melt=0.35 * ease(seg(t, T_CHIPMELT, T_CHIPMELT + 0.6)), arms="up")
    if t >= M_END:
        kw = dict(mood="shy", arms="down", melt=0.3, blush=0.4)
    if t >= STEPS[0]:
        kw = dict(mood="scared", arms="cover", melt=0.3)
    if t >= T_OPEN[1]:
        kw = dict(mood="eep", arms="cover", melt=0.3 + 0.2 * ease(seg(t, *T_WARM)), shiver=0.3)
    return kw


def draw_chip_top(c, t):
    if not chip_up(t):
        return
    kw = chip_kw(t)
    c.save(); c.translate(CH_T, TOP); c.scale(CK, CK)
    draw_chip(c, t, 0, 0, kw, 1.0)
    c.restore()
    if t >= T_CHIPMELT:
        q = ease(seg(t, T_CHIPMELT, T_CHIPMELT + 0.6))
        ellipse(c, CH_T, TOP + 2, 40 + 70 * q, 10, (0.55, 0.8, 1.0), lw=4)


def bottom_shelf(c, t):
    ep28.empty_block(c)
    if not chip_up(t):
        c.save(); c.translate(CH_B, F); c.scale(CK, CK)
        draw_chip(c, t, 0, 0, chip_kw(t), 1.0)
        c.restore()
    if not crumb_up(t):
        kw = dict(mood="scared", look=(0.6, -0.6), arm="down")
        if t >= T_WHISTLE:
            kw = dict(mood="worried", look=(1, -1), arm="wave")
        crumb_bitten(c, CR_B, F, 1.0, **kw)
    px, py, pk, flying = peep_state(t)
    if not flying:
        fat_peep(c, px, py, 1.35, flap_t=t, **pk)
    ep27.jello27(c, 40.0)


def draw_duck(c, t):
    top = F - ep26.C_H + 6
    tilt = 0.0
    sq = 1.0
    if t >= T_DUCK[0] + 0.25:               # the Duck's one motion: it tips its head back to look up
        tilt = -0.32 * ease(seg(t, T_DUCK[0] + 0.25, T_DUCK[0] + 0.7))
    c.save()
    clean_duck(c, DUCK_X, top, tilt=tilt, gaze=0.0 if t < T_DUCK[0] else -0.4, s=1.0, frosty=1.0)
    c.restore()


def wilt_y(t):
    if t < T_WILT[0]:
        return None
    base = F + 230
    if t < T_WILT[1]:
        p = seg(t, *T_WILT)
        return lerp(F + 560, base, ease_out(p)) - 100 * math.sin(math.pi * p)
    if t < T_RELIEF[1]:
        return base
    return lerp(base, F + 600, ease(seg(t, T_RELIEF[1], T_RELIEF[1] + 0.5)))


def draw_wilt(c, t):
    y = wilt_y(t)
    if y is None or y > F + 590:
        return
    c.save(); c.rectangle(-900, -900, 3800, F + 330 + 900); c.clip()
    droop = 0.0
    look = (0, -1)
    if T_POINT <= t < T_SHOVE[0]:
        droop = -0.6 * ease(seg(t, T_POINT, T_POINT + 0.3))   # top swings right: pointing at the cold spot
        look = (1, -0.5)
    c.save(); c.translate(WILT_X, y)
    if droop < 0:
        c.scale(-1, 1)
        wilt(c, 0, 0, droop=-droop, look=(-look[0], look[1]))
    else:
        wilt(c, 0, 0, droop=0.15 + 0.1 * math.sin(t * 3), look=look)
    c.restore()
    c.restore()
    if T_POINT <= t < T_POINT + 1.2:
        lightbulb(c, WILT_X, y - 380, 1.0, 1.0)


# ---------------- the cold freezer air leaking past his shoulder ----------------
def cold_air(c, t):
    k = 0.55
    if T_POINT <= t < T_FSSH + 2:
        k = 0.55 + 0.35 * math.sin(math.pi * seg(t, T_POINT, T_FSSH + 2))
    if t >= T_OPEN[0]:
        k *= 1 - 0.6 * ease(seg(t, *T_WARM))
    x0, y0 = VENT_X + 210, HOLE_Y - 20
    c.save()
    c.move_to(x0 - 30, y0)
    for i in range(11):
        s = i / 10
        c.line_to(lerp(x0 - 30, COLD - 120, s) + 14 * math.sin(t * 2.2 + s * 9), lerp(y0, F, s))
    for i in range(10, -1, -1):
        s = i / 10
        c.line_to(lerp(x0 + 40, COLD + 120, s) + 14 * math.sin(t * 2.0 + s * 8 + 1), lerp(y0, F, s))
    c.close_path()
    g = cairo.LinearGradient(0, y0, 0, F)
    g.add_color_stop_rgba(0, 0.9, 0.97, 1, 0.7 * k); g.add_color_stop_rgba(1, 0.94, 0.99, 1, 0.55 * k)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.6 * k); c.set_line_width(5); c.stroke()
    # swirly wisps so the cold air reads against the pale wall
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(6):
        s0 = (t * 0.18 + j / 6) % 1
        x = lerp(x0, COLD, s0) + 40 * math.sin(j * 2.1)
        y = lerp(y0, F - 40, s0)
        c.set_source_rgba(1, 1, 1, 0.9 * k * math.sin(math.pi * s0)); c.set_line_width(8)
        c.new_path(); c.arc(x, y, 34, 0.2 + t * 2 + j, 4.2 + t * 2 + j); c.stroke()
    for j in range(26):
        s = (t * 0.22 + j / 26) % 1
        off = ((j * 37) % 23) / 11.5 - 1
        x = lerp(x0, COLD, s) + off * lerp(30, 100, s) + 12 * math.sin(t * 3 + j)
        y = lerp(y0, F - 10, s)
        ellipse(c, x, y, 5 + (j % 3) * 2, 5 + (j % 3) * 2, (1, 1, 1), stroke=False)
    c.save(); c.translate(COLD, F + 6); c.scale(150, 18); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.92, 0.98, 1.0, min(1, 0.4 + 0.6 * k)); c.fill()
    c.restore()


# ---------------- drips ----------------
def drip_shape(c, x, y, s=1.0, a=0.97):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -22); c.curve_to(16, -2, 18, 16, 0, 22); c.curve_to(-18, 16, -16, -2, 0, -22); c.close_path()
    c.set_source_rgba(*WATER, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    c.restore()


DRIP_XS = (-130, -70, -10, 50, 115)


def falling_drips(c, t):
    m = melt(t)
    D = head_d(t)
    rnd = random.Random(32)
    slots = []
    tt = -1.0
    while tt < END_T:
        slots.append((tt, rnd.choice(DRIP_XS), rnd.random()))
        tt += 0.17
    for t0, lx, r in slots:
        # how many drips fall depends on the melt: a trickle at 0.55, a downpour past 1.0
        if r > (m - 0.45) * 1.25:
            continue
        if not (t0 <= t < t0 + 0.75):
            continue
        p = seg(t, t0, t0 + 0.45)
        x0, y0 = to_world(lx, 70, D)
        if p < 1:
            drip_shape(c, x0, lerp(y0, TOP - 14, p * p))
        else:
            q = seg(t, t0 + 0.45, t0 + 0.75)
            for sd in (-1, 1):
                ellipse(c, x0 + sd * 30 * q, TOP - 16 - 30 * math.sin(math.pi * q), 7, 7, WATER, lw=3)
    # special drips that hit Dill
    for t1, (tx, ty) in ((T_PLIP, (DI0 + 10, TOP - 250)), (T_STILL + 0.45, (DI_B + 10, TOP - 250))):
        if t1 - 0.45 <= t < t1:
            p = seg(t, t1 - 0.45, t1)
            x0, y0 = to_world(115, 60, D)
            drip_shape(c, lerp(x0, tx, p), lerp(y0, ty, p * p), 1.4)
        if t1 <= t < t1 + 0.5:
            q = seg(t, t1, t1 + 0.5)
            ellipse(c, tx, ty + 6 * q, 50 * (0.6 + 0.4 * ease_out(q)), 20, WATER, lw=4)
            for j in range(3):
                ellipse(c, tx - 30 + 30 * j, ty + 25 + 40 * q + 20 * j * q, 7, 10, WATER, lw=3)
    puddle(c, VENT_X - 20, TOP - 6, 150 + 110 * m)


# ---------------- the Hand ----------------
def hand_state(t):
    """-> tip x, tip y, rotation, grip (rotation pi/2 = pointing left, arm off to the right)."""
    if t < T_HAND[0]:
        return None
    if t < T_HAND[1]:
        p = ease_out(seg(t, *T_HAND))
        return lerp(1500, 860, p), 1080, math.pi / 2, 0.3
    if t < T_REACH[0]:
        return 860 + 14 * math.sin((t - T_HAND[1]) * 3), 1080 + 10 * math.sin((t - T_HAND[1]) * 2.2), math.pi / 2 + 0.05 * math.sin(t * 2), 0.3
    if t < T_CREEP[0]:
        p = ease(seg(t, *T_REACH))
        return lerp(860, 735, p), lerp(1080, 720, p), lerp(math.pi / 2, math.pi / 2 + 0.62, p), lerp(0.3, 0.0, p)
    p = ease(seg(t, *T_CREEP))
    return lerp(735, 712, p), lerp(720, 690, p), math.pi / 2 + 0.62, 0.0


def draw_hand(c, t):
    s = hand_state(t)
    if s is None:
        return
    x, y, rot, grip = s
    c.save(); c.translate(x, y); c.rotate(rot)
    hand_cuffed(c, 0, 0, grip)
    c.restore()


# ---------------- warm kitchen air ----------------
def warm_k(t):
    return ease(seg(t, T_OPEN[0], T_OPEN[1] + 0.4))


def warm_air(c, t):
    k = warm_k(t)
    if k <= 0:
        return
    c.save()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(9):
        q = ((t - T_OPEN[0]) * 0.35 + j / 9) % 1
        x = 1250 - 1100 * q
        y = 1650 - 1300 * q + 90 * (j % 3)
        a = k * math.sin(math.pi * q) * 0.75
        c.set_source_rgba(*ORANGE, a * 0.8); c.set_line_width(10)
        c.move_to(x, y)
        for i in range(1, 25):
            c.line_to(x - 10 * i, y - 5 * i + 14 * math.sin(i * 0.45 + t * 4 + j))
        c.stroke()
    c.restore()


# ---------------- effects + words ----------------
def effects(c, t):
    if T_CLUNK <= t < T_CLUNK + 0.5:
        q = seg(t, T_CLUNK, T_CLUNK + 0.5)
        x, y = crown_world(t)
        for j in range(8):
            a = j * math.pi / 4
            star(c, x + (80 + 140 * q) * math.cos(a), y + (60 + 100 * q) * math.sin(a), 24 * (1 - q) + 2, a, GOLD)
    if T_AHH[0] <= t < T_AHH[1]:
        q = seg(t, *T_AHH)
        for j in range(2):
            heart(c, VENT_X + 200 * (j * 2 - 1), 300 - 140 * q, 1.4, 1 - q)
    for t0 in M:
        poof(c, {0: PEEP_FAN[0], 1: CR_T, 2: 200, 3: CH_T}[M.index(t0)], {0: PEEP_FAN[1] - 100, 1: TOP - 150, 2: TOP - 200, 3: TOP - 100}[M.index(t0)], t, t0, 1.2)
    if M[3] + 0.3 <= t < T_CHIPMELT:
        q = seg(t, M[3] + 0.3, T_CHIPMELT)
        for j in range(2):
            heart(c, CH_T - 70 + 140 * j, TOP - 260 - 120 * q, 1.2, 1 - q)
    if T_CHIPMELT <= t < M_END:
        for j in range(3):
            q = ((t - T_CHIPMELT) * 1.6 + j / 3) % 1
            drip_shape(c, CH_T - 60 + 60 * j, TOP - 120 + 100 * q, 0.7, 1 - q)
    if T_FSSH <= t < T_FSSH + 1.0:
        q = seg(t, T_FSSH, T_FSSH + 1.0)
        for j in range(7):
            a = math.pi + math.pi * j / 6
            flake(c, COLD + (60 + 160 * q) * math.cos(a), F - 60 + (40 + 120 * q) * math.sin(a), 20, q * 3, 1 - q)
    if T_OPEN[0] <= t < T_HOVER[1]:            # god rays from the open door
        k = warm_k(t)
        c.save()
        for j in range(5):
            x = -200 + 380 * j
            c.move_to(x, -300); c.line_to(x + 160, -300); c.line_to(x + 420, H + 400); c.line_to(x + 200, H + 400); c.close_path()
            c.set_source_rgba(1, 0.97, 0.8, 0.10 * k); c.fill()
        c.restore()
    falling_drips(c, t)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("drip drip drip", VENT_X + 20, TOP - 90, 62, ICY, 0.3, 1.2, -0.04)
    w("plip!", DI0 + 130, TOP - 400, 70, WHITE, T_PLIP, 0.6, 0.06)
    w("!!", DI0 - 120, TOP - 430, 110, RED, T_LOOK, 0.6, -0.05)
    w("HUP!", DI_RUN + 120, TOP - 420, 80, WHITE, T_JUMP[0], 0.5, 0.06)
    w("CLUNK!", 820, 300, 110, GOLD, T_CLUNK, 0.7, 0.06)
    w("ahhh...", VENT_X - 260, 200, 70, ICY, T_AHH[0], 1.2, -0.05)
    w("YAY!", DI_B - 20, TOP - 430, 84, YEL, T_YAY, 0.8, 0.05)
    w("drip.", DI_B + 10, TOP - 420, 66, ICY, T_STILL + 0.45, 0.8, 0.05)
    w("...", 560, TOP - 170, 90, WHITE, T_DOTS, 0.7)
    w("FWEET!", DI_B - 60, TOP - 440, 90, WHITE, T_WHISTLE, 0.8, 0.06)
    w("!", CR_B + 20, F - 520, 110, RED, T_WHISTLE + 0.25, 0.6, 0.05)
    w("!", CH_B + 20, F - 330, 110, RED, T_WHISTLE + 0.3, 0.6, -0.05)
    w("FLAP FLAP FLAP!", PEEP_FAN[0] - 40, PEEP_FAN[1] - 330, 62, YEL, M[0] + 0.3, 1.5, -0.04)
    w("ahh...", VENT_X - 230, 180, 64, ICY, M[0] + 0.6, 1.0, 0.04)
    w("whoosh! whoosh!", CR_T - 140, TOP - 470, 62, WHITE, M[1] + 0.3, 1.5, 0.04)
    w("hup!", 200, 150, 64, WHITE, T_TOSS[0], 0.5, -0.05)
    w("tsss...", PALM_PAT[0] - 40, 180, 64, ICY, T_TOSS[1] + 0.1, 0.9, 0.05)
    w("ahh...", VENT_X + 220, 200, 64, ICY, T_TOSS[1] + 0.2, 0.9, -0.04)
    w("hug!", CH_T + 140, TOP - 300, 70, PINK, M[3] + 0.3, 0.7, 0.06)
    w("drip drip", CH_T + 150, TOP - 120, 56, ICY, T_CHIPMELT + 0.1, 0.9, -0.04)
    w("pant pant", 750, TOP - 480, 58, WHITE, T_PANT + 0.1, 0.8, -0.04)
    w("drip.", VENT_X + 40, TOP - 150, 62, ICY, T_PANT + 0.4, 0.8, 0.04)
    w("psst!", WILT_X + 160, F + 40, 80, hexc("#C5D86D"), T_PSST, 0.8, 0.06)
    w("!", 700, TOP - 470, 110, RED, T_SEE, 0.5, 0.05)
    w("!", CR_T - 40, TOP - 380, 110, RED, T_SEE + 0.05, 0.5, -0.05)
    w("HUP!", 1000, TOP - 470, 76, WHITE, T_SHOVE[0], 0.5, 0.06)
    w("HNNNG!", 960, TOP - 470, 80, WHITE, T_SHOVE[0] + 0.75, 0.6, -0.05)
    w("FSSSSH!", COLD - 120, F - 220, 86, ICY, T_FSSH, 0.8, -0.05)
    w("ahhhh...", VENT_X - 120, 210, 72, ICY, T_RELIEF[0] + 0.2, 1.1, -0.04)
    w("drip.", VENT_X + 120, TOP - 150, 62, ICY, T_LITTLE, 0.8, 0.05)
    for i, s0 in enumerate(STEPS):
        w("THMP", 820 - 220 * (i % 2), 900 + 120 * i, 96, WHITE, s0, 0.5, 0.06 * (1 if i % 2 else -1))
    w("!!", 560, TOP - 420, 120, RED, STEPS[0] + 0.15, 0.6, 0.05)
    w("CREAK...", 760, 1150, 84, YEL, T_OPEN[0], 0.8, -0.05)
    w("UUUUGH...", VENT_X + 200, 160, 84, ICY, T_GROAN, 1.4, 0.05)
    w("drip drip drip drip", VENT_X - 60, TOP + 110, 56, ICY, T_GROAN + 0.6, 1.6, -0.03)
    w("phew...", CR_T - 60, TOP - 460, 60, ORANGE, T_GROAN + 1.0, 1.0, 0.05)
    w("tick...", 1010, 900, 70, WHITE, T_HOVER[0] + 0.1, 0.6, 0.05)
    w("tock...", 760, 900, 70, WHITE, T_HOVER[0] + 0.75, 0.6, -0.05)
    w("?", 980, 850, 140, YEL, T_Q, 0.6, 0.08)
    w("!", 980, 820, 150, RED, T_TURN, 0.5, -0.08)
    w("GASP!", 230, TOP - 330, 90, WHITE, T_GASP, 0.6, -0.06)
    w("squeak.", DUCK_X + 200, F - 420, 64, YEL, T_DUCK[0] + 0.35, 0.6, 0.05)


# ---------------- scene ----------------
def scene_present(c, t):
    ep29.scene_set(c, 40.0 + t)
    ep26.carton_front(c, 0.0)
    ep27.carton_beard(c, 40.0)
    ep27.ice_sheet(c, 40.0)
    c.save(); c.rectangle(-900, -900, 3800, F - 200 + 900); c.clip()
    ep31.king31(c, t)
    c.restore()
    cold_air(c, t)
    ep29.hole_rim(c)
    ep29.grille(c, 40.0)
    ep31.tear_lump(c, 40.0)
    draw_left_arm(c, t)
    draw_pyramid(c, t)
    draw_gran(c, t)
    draw_squeak(c, t)
    draw_chip_top(c, t)
    draw_crumb_top(c, t)
    draw_dill(c, t)
    draw_duck(c, t)
    bottom_shelf(c, t)
    draw_wilt(c, t)
    draw_arms(c, t)
    draw_peep_flying(c, t)
    if t < T_OPEN[0]:
        c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.12); c.fill()
    else:
        k = warm_k(t)
        c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(1.0, 0.85, 0.55, 0.16 * k); c.fill()
    effects(c, t)
    warm_air(c, t)
    draw_hand(c, t)
    words(c, t)


# ---------------- camera ----------------
KEYS = [(0.0, 720, 440, 1.5), (T_RUN[0], 700, 430, 1.5), (T_CLUNK, 680, 420, 1.45), (T_STILL, 740, 440, 1.45),
        (T_WHISTLE - 0.02, 760, 460, 1.45), (T_WHISTLE, 560, 1000, 0.8), (M[0] - 0.02, 560, 1000, 0.8),
        (M[0], 660, 420, 1.5), (M[1] - 0.02, 660, 420, 1.5),
        (M[1], 760, 470, 1.45), (M[2] - 0.02, 760, 470, 1.45),
        (M[2], 330, 420, 1.45), (M[3] - 0.02, 330, 420, 1.45),
        (M[3], 590, 520, 1.55), (M_END - 0.02, 590, 520, 1.55),
        (M_END, 600, 780, 0.9), (T_PSST, 600, 800, 0.9), (T_WILT[1], 680, 1300, 1.15), (T_SEE - 0.1, 700, 1250, 1.1),
        (T_SHOVE[0], 700, 950, 0.8), (T_FSSH, 700, 950, 0.8), (T_RELIEF[0] + 0.2, 620, 520, 1.2), (T_RELIEF[1], 620, 520, 1.25),
        (STEPS[0], 620, 800, 0.9), (T_OPEN[1], 620, 800, 0.9), (T_GROAN, 580, 480, 1.3), (T_HAND[0] - 0.2, 580, 500, 1.25),
        (T_HAND[1], 700, 820, 0.9), (T_REACH[0], 700, 820, 0.9), (T_REACH[1], 660, 640, 1.05),
        (T_DUCK[0] - 0.02, 660, 640, 1.05), (T_DUCK[0], 150, 1150, 1.4), (T_DUCK[1] - 0.02, 150, 1150, 1.45),
        (T_DUCK[1], 640, 620, 1.15), (END_T, 640, 560, 1.4)]


def camera(t):
    cx, cy, z = keyed(KEYS, t)
    shakes = [(T_CLUNK, 16, 0.4), (T_FSSH, 8, 0.3), (STEPS[0], 10, 0.25), (STEPS[1], 12, 0.25), (STEPS[2], 14, 0.25)]
    for (t0, q0, d) in shakes:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    cx, cy, Z = camera(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    scene_present(c, t)
    c.restore()
    if t < T_OPEN[0] + 0.5:
        ep27.snow(c, t + 3, cx, cy, Z)
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.18); c.fill()
    for t0 in M:                                     # montage whip flash
        if t0 <= t < t0 + 0.08:
            c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    if T_CLUNK <= t < T_CLUNK + 0.08:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.4); c.fill()
    if t >= END_T - 0.4:
        D = head_d(t)
        iris(c, W / 2 + (VENT_X + 60 - cx) * Z, H / 2 + (HOLE_Y + KS * (D - 160) - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))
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
