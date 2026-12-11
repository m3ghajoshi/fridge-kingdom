"""FRIDGE KINGDOM — Episode 33: "The Hand Meets the King". 40.0s, 1080x1920 @ 30fps.

Variant A (title card first, 2s).

Straight on from Ep 32. The Hand's fingers close around the melting Ice King's head; Grandma springs off his palm
and Chip scrambles out of the way. Two tugs (HNNG!), then POP!: he comes out of the vent like a cork in a burst of
frost, and Squeak, flung off his nose, bounces down onto the bottom shelf. Outside, the Hand holds the giant ice pop
up by its sticks to the window light (heavenly choir); the King trembles and drips. The Hand starts to lift him
up and away (gulp)... SQUEAK. The Duck, on the fallen milk carton, squeaks once. The Hand stops. Inside the fridge it
tilts the King down toward the two Ducks: the Duck on the carton and Squeak on the shelf. The King sees Squeak and
tears up. A heart pops over the Hand. Outside again, it opens the freezer, sets the King inside (ahhh, refreezing),
then dips into the fridge, pinches Squeak and drops it in beside him (plink). The doors shut. In the freezer the
King scoops Squeak into a hug... and freezes it solid (oops). He sets the block down, shuffles to the vent hole in
the freezer floor and waves goodbye down it, sniffling. Behind him: CRACK, CRACK, SMASH: Squeak breaks out, bounces
off his crown and dives down the vent (WHEEE!). In the dark fridge it comes flying out of the ceiling toward everyone,
and Peep spreads its wings. DUN DUN.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep8 import heart
from ep9 import fat_peep, crumb_bitten, GRAN_HEAD
from ep10 import VENT_X, hand_cuffed
from ep12 import word, hop
from ep14 import clean_duck
from ep15 import puddle
from ep16 import keyed
from ep18 import kitchen_bg, door, blizzard_inside, FX0, FX1, FTOP, FZB, MTOP, MBOT, KFLOOR
from ep19 import icicle
from ep20 import fridge_open_inside
import ep20
from ep22 import squeak_duck, shards
from ep23 import draw_chip
import ep26
import ep27
from ep27 import flake
import ep28
import ep29
from ep29 import king_crown, HOLE_Y, KS
import ep30
from ep30 import gran30, arm_path, hand_open, hand_tray, slot_pos, PYR_K, PALM_PAT, GSC_P, D0, PK, CK
import ep31
from king_free import king_up, NOSE_Y, CHEST_Y

DUR = 40.0
END_T = 38.5
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
ICE_D = hexc("#1971C2")
PINK = hexc("#FF8FAB")
ORANGE = hexc("#FFA94D")
WATER = (0.6, 0.84, 1.0)

# ---------------- shots ----------------
T_TITLE = 2.0
SHOT_B = 6.6          # outside: held up to the light
SHOT_C = 13.8         # the Duck squeaks
SHOT_D = 15.2         # outside: the Hand stops
SHOT_D2 = 16.5        # inside: the Hand looks down at the two Ducks
SHOT_E = 20.0         # outside: the freezer
SHOT_F = 28.0         # inside the freezer
SHOT_G = 35.4         # the dark fridge: Squeak comes flying out of the vent

# ---------------- shot A: the pull ----------------
T_GRIP = (2.05, 2.45)
T_CHIP = (2.15, 2.6)          # Chip scrambles out from under the Hand
T_GRAN = (2.4, 3.0)           # Grandma springs off his palm
T_TUG1 = (2.95, 3.45)
T_TUG2 = (3.65, 4.3)
T_POP = 4.45
T_OUT = (4.55, 5.9)
T_SQFLY = (4.45, 5.25)
T_PEEP_DN = (4.7, 5.4)
T_GASP_A = 5.6

# ---------------- shot B ----------------
T_RISE = (SHOT_B, SHOT_B + 0.9)
T_TURN = (8.2, 10.0)          # the Hand turns him this way and that
T_GULP = 10.5
T_LIFT = (11.3, 13.7)         # ... and starts to lift him away

# ---------------- shot C ----------------
T_SQUEAK = 14.35

# ---------------- shot D ----------------
T_STOP_Q = 15.75
T_LOWER = (15.9, 16.5)
T_TILT = (16.7, 17.4)
T_TILT2 = (18.0, 18.5)
T_SEE = 18.25
T_HEART = 19.0
T_UP = (19.55, 20.0)

# ---------------- shot E ----------------
T_E_RISE = (20.0, 20.8)
T_FOPEN = (20.9, 21.5)
T_IN = (21.5, 22.3)
T_LET = 22.3
T_AHH = 22.5
T_E_DOWN = (22.9, 23.4)
T_E_REACH = (23.4, 24.0)
T_PINCH = 24.0
T_E_LIFT = (24.15, 25.1)
T_DROP = 25.2
T_PLINK = 25.6
T_E_AWAY = (25.8, 26.4)
T_FCLOSE = (26.5, 26.85)
T_MCLOSE = (27.2, 27.55)

# ---------------- shot F/G (freezer) ----------------
T_HOHO = 28.3
T_HOP_IN = (28.6, 29.1)
T_FROZE = (29.6, 30.0)
T_OOPS = 30.1
T_SET = (30.6, 31.2)
T_WALK = (31.4, 32.1)
T_WAVE = (32.2, 34.4)
T_SNIFF = 32.9
CRACKS = (33.3, 33.85)
T_SMASH = 34.35
T_JUMP = (34.55, 35.15)      # Squeak hops off his crown and dives into the hole
T_BONK = 34.85
T_LOOKDN = 35.15

# ---------------- shot G ----------------
T_FALL = (35.5, 38.5)
DUNS = (37.5, 37.95)

# ---------------- places ----------------
GR_X = 200                 # Grandma lands on top of the pickle pyramid (between the two top pickles)
CH_FROM, CH_X = 585, 380   # Chip scrambles left
PEEP_AIR = (790, 470)
PEEP_X = 640               # Peep lands on the top shelf here
CR_X, DI_X = 905, 1040
SQ_LAND = 520              # Squeak, bottom shelf
DUCK_X = 40
D_A = D0 + 70.0            # how far the King's head hangs at the end of Ep 32


# ======================================================================
#   title card (variant A)
# ======================================================================
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#FFF4D6")); g.add_color_stop_rgb(0.45, *hexc("#74C0FC")); g.add_color_stop_rgb(1, *hexc("#0B2A5B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for j in range(26):
        rnd = random.Random(j)
        flake(c, (rnd.uniform(0, W) + 60 * math.sin(t * 2 + j)) % W, (rnd.uniform(0, H) + t * rnd.uniform(160, 420)) % H, rnd.uniform(10, 24), t + j, 0.9)
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 330 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        c.restore()
    q = ease_out(seg(t, 0.8, 1.2))
    if q > 0:
        c.save(); c.translate(W / 2, 760 + (1 - q) * 50)
        text(c, "Episode 33:", 0, 0, 60, WHITE, olw=10)
        text(c, "The Hand Meets", 0, 105, 100, hexc("#D0EBFF"), outline=INK, olw=16)
        text(c, "the King", 0, 210, 100, hexc("#D0EBFF"), outline=INK, olw=16)
        c.restore()
    # the King, held up by his sticks, trembling
    k = ease_out(seg(t, 0.3, 0.9))
    held_king(c, W / 2, 1880 + 600 * (1 - k), 0.06 * math.sin(t * 3), 1.0, 0.62, t,
              dict(oh=1.0, brow=1.0, look=(0.6, -0.8), wob=0.6), shiver=0.5)


# ======================================================================
#   shared: the Hand holding the King up by his sticks
# ======================================================================
def held_king(c, hx, hy, rot, grip, hs, t, face, ks=None, melt=0.0, shiver=0.0, arms=None, wave=(0, 0), extra=None,
              duck_turn=0.0):
    """(hx, hy) = the top of the Hand's fist; the King's sticks go down into it."""
    ks = ks if ks is not None else hs * KS
    c.save(); c.translate(hx, hy); c.rotate(rot)
    kw = dict(face)
    king_up(c, 0, 70 * hs, ks, t, melt=melt, shiver=shiver, arms=arms or ((-250, -300), (250, -300)), wave=wave, **kw)
    if extra:
        extra(c, ks)
    c.rotate(math.pi)
    c.scale(hs, hs)
    hand_cuffed(c, 0, -20, grip, duck_turn)
    c.restore()


# ======================================================================
#   shot A: inside, door open; the Hand grips the King and pulls
# ======================================================================
def head_A(t):
    d = D_A
    d += 28 * ease(seg(t, T_TUG1[0], T_TUG1[0] + 0.2)) - 14 * ease(seg(t, T_TUG1[0] + 0.25, T_TUG1[1]))
    d += 36 * ease(seg(t, T_TUG2[0], T_TUG2[0] + 0.3))
    if t >= T_TUG2[0] + 0.3:
        d += 5 * math.sin(t * 60)                 # straining
    return d


def melt_A(t):
    return 1.4


def face_A(t):
    f = dict(look=(1.0, 1.0), slit=0.0, squeeze=0.0, mouth=0.0, glow=0.0, brow=-0.3, tear=0.0, blink=0.0,
             smile=0.0, oh=1.0, wob=0.6)
    if T_TUG1[0] <= t < T_TUG1[1] or t >= T_TUG2[0]:
        f.update(squeeze=1.0, wob=1.0, brow=1.0)
    elif t >= T_GRIP[0]:
        f.update(look=(0.0, 1.0), brow=-0.4)
    return f


ep31.king_face31 = face_A
ep31.melt_k = melt_A
ep31.head_d = head_A
ep31.crown_on = lambda t: True
ep31.T_YOINK = 999.0


def crown_world_A(t):
    return VENT_X, HOLE_Y + KS * (head_A(t) - 18)


HAND_A0 = (712, 690, math.pi / 2 + 0.62)      # where Ep 32 left the Hand
GRIP_ROT = math.pi - 0.72


def hand_A(t):
    """-> x, y (fist top / fingertips), rot, grip, pre_pop"""
    cx, cy = crown_world_A(t)
    gx, gy = cx - 43, cy + 2
    if t < T_GRIP[1]:
        p = ease(seg(t, *T_GRIP))
        x0, y0, r0 = HAND_A0
        return lerp(x0, gx, p), lerp(y0, gy, p), lerp(r0, GRIP_ROT, p), p, True
    if t < T_POP:
        return gx, gy, GRIP_ROT, 1.0, True
    # free: jerk back, then away out of the fridge (down and to the right)
    q = ease_out(seg(t, T_POP, T_POP + 0.2))
    p = ease(seg(t, *T_OUT))
    x = gx + 60 * q + 700 * p
    y = gy + 260 * q + 1500 * p * p
    return x, y, GRIP_ROT + 0.3 * q + 0.4 * p, 1.0, False


def draw_hand_A(c, t):
    x, y, rot, grip, pre = hand_A(t)
    if pre:
        c.save(); c.translate(x, y); c.rotate(rot)
        hand_cuffed(c, 0, 0, grip)
        c.restore()
        return
    # the King comes out upside down like a cork, held by the head: his crown in the fist, his feet trailing
    c.save(); c.translate(x, y); c.rotate(rot)
    fl = math.sin(t * 16)
    c.save(); c.rotate(0.08 * math.sin(t * 9))
    king_up(c, 0, -65 + 724 * KS, KS, t, melt=1.0, oh=1.0, wob=1.0, brow=1.0, look=(0, 0),
            arms=((-300 + 40 * fl, -560), (300 - 40 * fl, -560)), wave=(0.5 * fl, -0.5 * fl))
    c.restore()
    hand_cuffed(c, 0, 0, 1.0)
    c.restore()


def draw_king_arms_A(c, t):
    """Before the POP: his arms, hanging from the hole. Left hand holds Grandma until she springs off."""
    c.save(); c.rectangle(-900, 62, 3600, F + 10 - 62); c.clip()
    pl = (PALM_PAT[0], PALM_PAT[1] + 40)
    if t < T_GRAN[0]:
        arm_path(c, -1, pl[0] - 70, pl[1] + 40, 0.6, -0.8)
        hand_tray(c, pl[0], pl[1], t)
    else:
        k = ease(seg(t, T_GRAN[0], T_GRAN[0] + 0.4))
        fx = lerp(pl[0], VENT_X - 360, k) + 30 * math.sin(t * 14) * k
        fy = lerp(pl[1] + 40, 330, k) + 30 * math.cos(t * 12) * k
        arm_path(c, -1, fx, fy, -0.5, 0.6)
        hand_open(c, fx, fy, -0.5, 0.6, t, wiggle=0.8)
    # right arm: was down in the cold spot on the bottom shelf; whips up to flail
    k = ease(seg(t, T_GRIP[0], T_GRIP[0] + 0.45))
    rx = lerp(870, VENT_X + 380, k) + 30 * math.sin(t * 13 + 1) * k
    ry = lerp(F - 40, 340, k) + 30 * math.cos(t * 11) * k
    d = (lerp(0.0, 0.5, k), lerp(1.0, 0.6, k))
    arm_path(c, 1, rx, ry, *d)
    hand_open(c, rx, ry, d[0], d[1], t, wiggle=0.8 * k + 0.1)
    c.restore()


def squeak_A(t):
    D = head_A(t)
    nx, ny = VENT_X, HOLE_Y + KS * (D - 222) - 22          # sitting on top of his (upside-down) nose
    if t < T_SQFLY[0]:
        return nx, ny, dict(eyes="wide", look=(0, 1), shiver=0.6, wet=1.0), 0.85
    if t < T_SQFLY[1]:
        p = seg(t, *T_SQFLY)
        x, y = hop((nx, ny), (SQ_LAND, F), p, 260)
        return x, y, dict(eyes="wide", look=(0, 1), rot=-p * 7, beak=0.8, wet=1.0), 0.85
    return squeak_floor(t)


def squeak_floor(t):
    """Squeak on the bottom shelf after the POP (until the Hand takes it in shot E)."""
    b = 70 * math.exp(-(t - T_SQFLY[1]) * 5) * abs(math.sin((t - T_SQFLY[1]) * 9))
    kw = dict(eyes="wide", look=(0, -1), wet=0.6)
    if t >= SHOT_D2:
        kw.update(look=(0.6, -1))
    if t >= T_SEE:
        kw.update(beak=0.7 if T_SEE + 0.1 <= t < T_SEE + 0.4 else 0.0, look=(0.6, -1))
    return SQ_LAND, F - b, kw, 0.85


def gran_A(t):
    """-> x, y, kw"""
    x0, y0 = PALM_PAT[0] - 8, PALM_PAT[1] + 40
    kw = dict(age=1.0, cane="down", look=(1, -0.6), mood="shock", frosty=1.0)
    if t < T_GRAN[0]:
        return x0, y0, kw
    if t < T_GRAN[1]:
        p = seg(t, *T_GRAN)
        x, y = hop((x0, y0), (GR_X, gran_top()), p, 160)
        kw.update(cane="up")
        return x, y, kw
    kw.update(look=(1, -1))
    if t >= T_GASP_A:
        kw.update(cane="up")
    return GR_X, gran_top(), kw


def gran_top():
    ys = [slot_pos(i)[1] - ep30.ph(PYR_K[i]) for i in (3, 4)]
    return min(ys) + 8


def draw_gran_at(c, x, y, kw):
    c.save(); c.translate(x, y); c.scale(GSC_P, GSC_P)
    gran30(c, 0, 0, **kw)
    c.restore()
    k = GSC_P / ep30.GSC
    crown(c, x + GRAN_HEAD[0] * k, y + GRAN_HEAD[1] * k, 0.72 * k, -0.2)


def chip_x(t):
    if t < SHOT_B:
        p = seg(t, *T_CHIP)
        return lerp(CH_FROM, CH_X, ease(p)), -abs(math.sin(p * math.pi * 3)) * 30 * (p < 1)
    return CH_X, 0.0


def draw_chip_at(c, t, x, y, kw):
    c.save(); c.translate(x, y); c.scale(CK, CK)
    draw_chip(c, t, 0, 0, kw, 1.0)
    c.restore()


def peep_A(t):
    """-> x, y, kw, flying"""
    if t < T_PEEP_DN[0]:
        return PEEP_AIR[0], PEEP_AIR[1] + 10 * math.sin(t * 9), dict(mood="shock", wings="flap", look=(-1, 0.3)), True
    if t < T_PEEP_DN[1]:
        p = seg(t, *T_PEEP_DN)
        x, y = hop(PEEP_AIR, (PEEP_X, TOP), ease(p), 60)
        return x, y, dict(mood="shock", wings="flap", look=(-1, 1)), True
    return PEEP_X, TOP, dict(mood="shock", wings="hug", look=(0, 1)), False


# ---------------- the crowd + set (used in shots A, C, D, G) ----------------
def fridge_set(c, t):
    ep29.scene_set(c, 80.0)
    ep26.carton_front(c, 0.0)
    ep27.carton_beard(c, 40.0)
    ep27.ice_sheet(c, 40.0)


def fridge_front(c, t):
    ep29.hole_rim(c)
    ep29.grille(c, 40.0)
    ep31.tear_lump(c, 40.0)
    puddle(c, VENT_X - 20, TOP - 6, 300)


def draw_pyramid(c, t, mood="shock", look=(1, -1), peas=False):
    for i in (0, 1, 2, 3, 4):
        sx, sy = slot_pos(i)
        k = PYR_K[i]
        jig = 3 * math.sin(t * 10 + i) if mood == "shock" else 0.0
        c.save(); c.translate(sx, sy + jig); c.scale(PK, PK)
        pickle_kid(c, 0, 0, k, look=look, arms="up" if peas else "down", mood=mood)
        c.restore()
        if peas:
            from ep19 import frozen_pea
            frozen_pea(c, sx, sy - ep30.ph(k) - 22 + jig, 24, 0.4 * i)


def draw_duck(c, t, sq=1.0, gaze=0.0, tilt=0.0):
    top = F - ep26.C_H + 6
    c.save(); c.translate(DUCK_X, top); c.scale(S(1 + (1 - sq) * 0.6), S(sq)); c.translate(-DUCK_X, -top)
    clean_duck(c, DUCK_X, top, tilt=tilt, gaze=gaze, s=1.0, frosty=1.0)
    c.restore()


def scene_A(c, t):
    fridge_set(c, t)
    if t < T_POP:
        c.save(); c.rectangle(-900, -900, 3800, F - 200 + 900); c.clip()
        ep31.king31(c, t)
        c.restore()
    fridge_front(c, t)
    if t < T_POP:
        draw_king_arms_A(c, t)
    draw_pyramid(c, t, look=(1, -1), peas=True)
    # Grandma
    gx, gy, gkw = gran_A(t)
    if t >= T_GRAN[0]:
        draw_gran_at(c, gx, gy, gkw)
    # Chip
    x, dy = chip_x(t)
    kw = dict(mood="eep", arms="cover", melt=0.3)
    if t >= T_CHIP[1]:
        kw = dict(mood="scared", arms="cover", melt=0.3, shiver=0.3)
    draw_chip_at(c, t, x, TOP + dy, kw)
    # Crumb, Dill
    cm = dict(mood="scared", look=(-1, -1), arm="down", shake=2)
    if t >= T_GASP_A:
        cm = dict(mood="scared", look=(-1, 1), arm="wave_l")
    crumb_bitten(c, CR_X, TOP, 1.0, **cm)
    dm = dict(crown_on=False, mood="shocked", look=(-1, -1), arm="up")
    if t >= T_GASP_A:
        dm = dict(crown_on=False, mood="shocked", look=(-1, 1), arm="up")
    dill(c, DI_X, TOP, **dm)
    # bottom shelf
    ep28.empty_block(c)
    ep27.jello27(c, 40.0)
    draw_duck(c, t, gaze=0.0, tilt=-0.32)
    # Peep
    px, py, pk, flying = peep_A(t)
    if flying:
        c.save(); c.translate(px, py); c.scale(0.9, 0.9); c.translate(-px, -py)
        fat_peep(c, px, py, 1.35, flap_t=t * 2, **pk); c.restore()
    else:
        c.save(); c.translate(px, py); c.scale(0.9, 0.9); c.translate(-px, -py)
        fat_peep(c, px, py, 1.35, flap_t=t, **pk); c.restore()
    # warm light
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(1.0, 0.85, 0.55, 0.16); c.fill()
    # Squeak
    sx, sy, skw, ss = squeak_A(t)
    squeak_duck(c, sx, sy, ss, t=t, **skw)
    if t < T_POP:
        drips_A(c, t)
    draw_hand_A(c, t)
    pop_burst(c, t)


def drips_A(c, t):
    D = head_A(t)
    rnd = random.Random(33)
    tt = -1.0
    while tt < T_POP:
        lx = rnd.choice((-130, -70, -10, 50, 115))
        if tt <= t < tt + 0.45:
            p = seg(t, tt, tt + 0.45)
            x0, y0 = VENT_X + KS * lx, HOLE_Y + KS * (D + 70)
            yy = lerp(y0, TOP - 14, p * p)
            c.save(); c.translate(x0, yy)
            c.move_to(0, -22); c.curve_to(16, -2, 18, 16, 0, 22); c.curve_to(-18, 16, -16, -2, 0, -22); c.close_path()
            c.set_source_rgba(*WATER, 0.97); c.fill_preserve(); c.set_source_rgba(*INK, 0.97); c.set_line_width(4); c.stroke()
            c.restore()
        tt += 0.21


def pop_burst(c, t):
    if not (T_POP <= t < T_POP + 1.2):
        return
    q = seg(t, T_POP, T_POP + 1.2)
    rnd = random.Random(7)
    for j in range(16):
        a = rnd.uniform(0.15, math.pi - 0.15)
        d = 60 + 420 * ease_out(q) * rnd.uniform(0.6, 1.1)
        r = (50 + 50 * rnd.random()) * (1 - 0.5 * q)
        ellipse(c, VENT_X + math.cos(a) * d * 1.2, 110 + math.sin(a) * d * 0.7, r, r * 0.8, (1, 1, 1), stroke=False)
        c.set_source_rgba(1, 1, 1, 0)
    c.rectangle(-900, -900, 3800, 4000); c.set_source_rgba(1, 1, 1, 0.5 * (1 - seg(t, T_POP, T_POP + 0.25))); c.fill()
    for j in range(10):                          # ice chips
        a = rnd.uniform(0.2, math.pi - 0.2)
        v = rnd.uniform(500, 1000)
        x = VENT_X + math.cos(a) * v * q
        y = 120 + math.sin(a) * v * q * 0.6 + 900 * q * q
        c.save(); c.translate(x, y); c.rotate(q * 8 + j)
        c.move_to(-16, 8); c.line_to(0, -18); c.line_to(14, 10); c.close_path()
        c.set_source_rgba(0.82, 0.93, 1.0, 0.95); c.fill_preserve(); c.set_source_rgb(*ICE_D); c.set_line_width(4); c.stroke()
        c.restore()


def words_A(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("grab!", 860, 560, 76, WHITE, T_GRIP[0] + 0.2, 0.6, 0.06)
    w("eep!", CH_FROM - 40, TOP - 260, 66, ICY, T_CHIP[0], 0.6, -0.05)
    w("BOING!", 300, 330, 70, GOLD, T_GRAN[0], 0.6, -0.06)
    w("HNNG!", 900, 420, 92, WHITE, T_TUG1[0], 0.55, 0.06)
    w("HNNNNNG!!", 830, 420, 96, WHITE, T_TUG2[0], 0.75, -0.05)
    w("creak...", VENT_X, 250, 60, ICY, T_TUG2[0] + 0.3, 0.5, 0.04)
    w("POP!", VENT_X, 260, 190, YEL, T_POP, 0.75, -0.06)
    w("squeak!", 380, 1040, 66, GOLD, T_SQFLY[0] + 0.3, 0.6, 0.05)
    w("boing!", SQ_LAND + 120, F - 160, 64, GOLD, T_SQFLY[1], 0.5, -0.05)
    w("GASP!", 560, TOP - 470, 110, WHITE, T_GASP_A, 0.8, -0.05)


def cam_A(t):
    keys = [(T_TITLE, 650, 470, 1.25), (T_GRIP[1], 640, 460, 1.3), (T_TUG2[0], 620, 430, 1.35), (T_POP, 600, 420, 1.35),
            (T_POP + 0.5, 580, 800, 0.85), (SHOT_B, 560, 860, 0.8)]
    cx, cy, z = keyed(keys, t)
    for (t0, q0, d) in ((T_TUG1[0], 10, 0.3), (T_TUG2[0], 12, 0.6), (T_POP, 26, 0.5)):
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ======================================================================
#   shots B + D(outside): the window light
# ======================================================================
WIN = (140, 140, 940, 980)       # window x0, y0, x1, y1


def bg_window(c, t, glow=1.0):
    c.rectangle(-400, -400, W + 800, H + 800); c.set_source_rgb(*hexc("#FFF1D6")); c.fill()
    c.set_source_rgba(*hexc("#E9C99A"), 0.6); c.set_line_width(3)
    for gx in range(-180, W + 200, 120):
        c.move_to(gx, -400); c.line_to(gx, H + 400); c.stroke()
    for gy in range(-400, H + 400, 120):
        c.move_to(-400, gy); c.line_to(W + 400, gy); c.stroke()
    x0, y0, x1, y1 = WIN
    rrect(c, x0 - 30, y0 - 30, x1 - x0 + 60, y1 - y0 + 60, 20); c.set_source_rgb(*hexc("#FFFFFF")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexc("#74C0FC")); g.add_color_stop_rgb(1, *hexc("#D0EBFF"))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    # sun + clouds
    sx, sy = 540, 420
    gs = cairo.RadialGradient(sx, sy, 20, sx, sy, 420)
    gs.add_color_stop_rgba(0, 1, 0.98, 0.8, 1); gs.add_color_stop_rgba(0.35, 1, 0.93, 0.6, 0.8 * glow); gs.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(gs); c.fill()
    ellipse(c, sx, sy, 110, 110, hexc("#FFE066"), lw=6)
    for (cx_, cy_) in ((250 + (t * 20) % 900, 760), (700 + (t * 14) % 600, 280)):
        cx_ = (cx_ - x0) % (x1 - x0 + 300) + x0 - 150
        for (dx, dy, r) in ((-60, 0, 50), (0, -24, 64), (64, 0, 48)):
            ellipse(c, cx_ + dx, cy_ + dy, r, r * 0.8, WHITE, stroke=False)
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(14)
    c.move_to((x0 + x1) / 2, y0); c.line_to((x0 + x1) / 2, y1); c.move_to(x0, (y0 + y1) / 2); c.line_to(x1, (y0 + y1) / 2); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(6)
    c.move_to((x0 + x1) / 2, y0); c.line_to((x0 + x1) / 2, y1); c.move_to(x0, (y0 + y1) / 2); c.line_to(x1, (y0 + y1) / 2); c.stroke()
    # sill + plant pot
    rrect(c, x0 - 60, y1 + 30, x1 - x0 + 120, 40, 10); c.set_source_rgb(*hexc("#C48A4A")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    # heavenly light rays
    for j in range(7):
        a = -0.95 + 0.32 * j + 0.04 * math.sin(t * 1.5 + j)
        c.move_to(sx, sy)
        c.line_to(sx + 2600 * math.sin(a), sy + 2600 * math.cos(a))
        c.line_to(sx + 2600 * math.sin(a + 0.13), sy + 2600 * math.cos(a + 0.13))
        c.close_path(); c.set_source_rgba(1, 0.96, 0.75, 0.22 * glow); c.fill()


def b_hand(t):
    """-> x, y (fist top), rot, lift"""
    x, y = 540, 1330
    rot = 0.0
    if t < T_RISE[1]:
        y += 1100 * (1 - ease_out(seg(t, *T_RISE)))
    if T_TURN[0] <= t < T_TURN[1]:
        p = seg(t, *T_TURN)
        rot = 0.16 * math.sin(p * math.pi * 2)
        x += 30 * math.sin(p * math.pi * 2)
    lift = ease(seg(t, *T_LIFT)) if t < SHOT_C else 1.0
    if t >= SHOT_D:
        lift = 1.0 - ease(seg(t, *T_LOWER))
    y -= 420 * lift
    if t >= SHOT_D and t < T_STOP_Q:
        x += 6 * math.sin(t * 50) * (1 - seg(t, SHOT_D, SHOT_D + 0.3))     # it stops dead (a little jolt)
    return x, y, rot, lift


def b_face(t):
    if t < SHOT_C:
        f = dict(oh=0.7, brow=1.0, look=(0.0, 0.6), wob=0.4)
        if t < T_RISE[1]:
            f = dict(oh=1.0, brow=1.0, look=(0.0, 1.0), wob=0.8)
        if T_TURN[0] <= t < T_TURN[1]:
            p = seg(t, *T_TURN)
            f = dict(oh=0.6, brow=1.0, look=(-math.sin(p * math.pi * 2), 0.7), wob=0.5)
        if T_GULP - 0.3 <= t < T_LIFT[0]:
            f = dict(frown=1.0, wob=1.0, brow=1.0, look=(0.0, 0.0))
        if t >= T_LIFT[0]:
            f = dict(oh=1.0, brow=1.0, look=(0.0, -1.0), wob=1.0, tear=ease(seg(t, T_LIFT[0] + 0.6, T_LIFT[1])) * 0.8)
        return f
    # after the squeak: the Hand has stopped. He peeks.
    f = dict(squeeze=1.0, oh=0.8, brow=1.0, wob=0.8)
    if t >= T_STOP_Q - 0.2:
        f = dict(oh=0.5, brow=0.6, look=(0.0, 1.0), blink=0.4, tear=0.5)
    if t >= T_LOWER[0]:
        f = dict(oh=0.6, brow=-0.2, look=(-0.5, 1.0), tear=0.5)
    return f


def scene_B(c, t):
    glow = 1.0
    bg_window(c, t, glow)
    x, y, rot, lift = b_hand(t)
    sh = 0.6 if t < SHOT_C else 0.25
    if T_LIFT[0] <= t < SHOT_C:
        sh = 1.0
    arms = ((-230, -360 + 20 * math.sin(t * 20) * sh), (230, -360 + 20 * math.cos(t * 20) * sh))
    if t >= T_LIFT[0] and t < SHOT_C:
        arms = ((-260, -650 + 30 * math.sin(t * 17)), (260, -650 + 30 * math.cos(t * 17)))
    held_king(c, x, y, rot, 1.0, 1.0, t, b_face(t), melt=0.9, shiver=sh, arms=arms)
    # sweat drops flying off when he's lifted
    if T_LIFT[0] + 0.3 <= t < SHOT_C:
        for j in range(3):
            q = ((t - T_LIFT[0]) * 1.5 + j / 3) % 1
            sx = x + (1 if j % 2 else -1) * (230 + 120 * q)
            sy = y - 680 - 60 * j + 200 * q * q
            c.save(); c.translate(sx, sy)
            c.move_to(0, -20); c.curve_to(14, -2, 16, 14, 0, 20); c.curve_to(-16, 14, -14, -2, 0, -20); c.close_path()
            c.set_source_rgba(0.75, 0.92, 1, 1 - q); c.fill_preserve(); c.set_source_rgba(*INK, 1 - q); c.set_line_width(4); c.stroke()
            c.restore()
    # water dripping off him in the warm light
    for j in range(4):
        q = (t * 1.4 + j * 0.27) % 1
        dx = (-150, -60, 70, 160)[j]
        yy = y - 260 + 900 * q * q
        ellipse(c, x + dx, yy, 9, 13, WATER, lw=3)

    def w(s, xx, yy, size, col, t0, d, rot=0.0):
        word(c, t, s, xx, yy, size, col, t0, t0 + d, rot)
    w("aaaaahhh~", 540, 200, 80, YEL, T_RISE[0] + 0.3, 1.3, -0.03)
    w("drip drip", x - 300, y - 200, 58, ICY, T_TURN[0] - 0.8, 0.9, -0.05)
    w("brrr...", x + 290, y - 600, 66, ICY, T_TURN[0] + 0.4, 0.8, 0.05)
    w("gulp.", x + 250, y - 760, 80, WHITE, T_GULP, 0.7, 0.06)
    w("!!", x, y - 1020, 130, RED, T_LIFT[0] + 0.15, 0.6, -0.04)
    w("nooo...", x - 250, y - 880, 66, ICY, T_LIFT[0] + 1.0, 1.0, -0.05)
    w("!", 820, 520, 150, RED, SHOT_D, 0.45, 0.08)
    w("?", 820, 520, 150, YEL, T_STOP_Q, 0.7, -0.08)


def cam_B(t):
    if t < SHOT_C:
        cx, cy, z = keyed([(SHOT_B, 540, 960, 1.0), (T_LIFT[0], 540, 960, 1.0), (SHOT_C, 540, 900, 1.08)], t)
        if T_RISE[0] <= t < T_RISE[0] + 0.4:
            q = 10 * (1 - seg(t, T_RISE[0], T_RISE[0] + 0.4)); cx += random.uniform(-q, q)
        return cx, cy, z
    return keyed([(SHOT_D, 540, 820, 1.0), (SHOT_D2, 540, 960, 1.0)], t)


# ======================================================================
#   shot C + D2: inside, door open. The Duck squeaks; the Hand looks at the two Ducks
# ======================================================================
def d2_hand(t):
    """-> x, y (fist top), rot"""
    x, y = 820, 1340
    rot = 0.0
    if t < SHOT_D2 + 0.5:
        y += 900 * (1 - ease_out(seg(t, SHOT_D2, SHOT_D2 + 0.5)))
    rot = -0.32 * ease(seg(t, *T_TILT))
    rot += 0.14 * ease(seg(t, *T_TILT2))
    if t >= T_HEART:
        rot += 0.05 * math.sin((t - T_HEART) * 10) * math.exp(-(t - T_HEART) * 2)
    if t >= T_UP[0]:
        p = ease(seg(t, *T_UP))
        y -= 1900 * p
        rot *= 1 - p
    return x, y, rot


def d2_face(t):
    f = dict(oh=0.5, brow=0.0, look=(-1.0, 1.0))
    if t >= T_TILT[1]:
        f = dict(oh=0.3, brow=0.6, look=(-1.0, 1.0))
    if t >= T_SEE:
        f = dict(frown=0.6, brow=1.0, look=(-0.4, 1.0), tear=ease(seg(t, T_SEE, T_SEE + 0.5)), wob=0.5)
    if t >= T_HEART + 0.2:
        f = dict(smile=0.6, brow=0.6, look=(-0.4, 1.0), tear=0.8)
    return f


def scene_C(c, t):
    fridge_set(c, t)
    fridge_front(c, t)
    draw_pyramid(c, t, mood="shock", look=(1, -1))
    draw_gran_at(c, GR_X, gran_top(), dict(age=1.0, cane="up", look=(1, -1), mood="shock", frosty=1.0))
    draw_chip_at(c, t, CH_X, TOP, dict(mood="scared", arms="cover", melt=0.3, shiver=0.3))
    c.save(); c.translate(PEEP_X, TOP); c.scale(0.9, 0.9); c.translate(-PEEP_X, -TOP)
    fat_peep(c, PEEP_X, TOP, 1.35, flap_t=t, mood="shock", wings="hug", look=(1, 1)); c.restore()
    crumb_bitten(c, CR_X, TOP, 1.0, mood="scared", look=(-1, 1), arm="wave_l")
    dill(c, DI_X, TOP, crown_on=False, mood="shocked", look=(-1, 1), arm="down")
    ep28.empty_block(c)
    ep27.jello27(c, 40.0)
    # the Duck: its one motion is a single squeak (a squash)
    sq = 1.0
    if T_SQUEAK <= t < T_SQUEAK + 0.35:
        sq = 1 - 0.22 * math.sin(math.pi * seg(t, T_SQUEAK, T_SQUEAK + 0.35))
    gaze = 0.0
    if t >= SHOT_D2:
        gaze = 0.6 * ease(seg(t, T_TILT[1], T_TILT[1] + 0.3))
    draw_duck(c, t, sq=sq, gaze=gaze, tilt=-0.32)
    sx, sy, skw, ss = squeak_floor(t)
    squeak_duck(c, sx, sy, ss, t=t, **skw)
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(1.0, 0.85, 0.55, 0.16); c.fill()
    for j in range(5):
        x = -200 + 380 * j
        c.move_to(x, -300); c.line_to(x + 160, -300); c.line_to(x + 420, H + 400); c.line_to(x + 200, H + 400); c.close_path()
        c.set_source_rgba(1, 0.97, 0.8, 0.10); c.fill()
    if t >= SHOT_D2:
        x, y, rot = d2_hand(t)
        held_king(c, x, y, rot, 1.0, 1.0, t, d2_face(t), melt=0.8,
                  arms=((-240, -330), (240, -330)) if t < T_SEE else ((-420, -200), (240, -330)),
                  duck_turn=ease(seg(t, T_HEART, T_HEART + 0.3)) * 0.0)
        if T_HEART <= t < T_UP[0]:
            q = seg(t, T_HEART, T_UP[0])
            heart(c, x + 230, y + 60 - 260 * ease_out(q), 3.2 * back_out(min(1, q * 3)), 1.0 - 0.3 * q)

    def w(s, xx, yy, size, col, t0, d, rot=0.0):
        word(c, t, s, xx, yy, size, col, t0, t0 + d, rot)
    w("SQUEAK.", DUCK_X + 230, F - 380, 86, YEL, T_SQUEAK, 0.9, 0.05)
    w("?", 300, 980, 150, YEL, T_TILT[1] - 0.1, 0.6, -0.08)
    w("squeak?", SQ_LAND + 40, F - 300, 62, GOLD, T_SEE + 0.1, 0.8, -0.05)
    w("sniff.", 520, 380, 64, ICY, T_SEE + 0.5, 0.7, 0.05)
    w("!", 1000, 1160, 150, RED, T_TILT2[0] - 0.4, 0.45, 0.08)


def cam_C(t):
    if t < SHOT_D:
        return keyed([(SHOT_C, 250, 1170, 1.45), (SHOT_D, 240, 1160, 1.55)], t)
    return keyed([(SHOT_D2, 560, 980, 0.8), (T_TILT[1], 520, 1000, 0.82), (T_UP[0], 520, 980, 0.82), (SHOT_E, 540, 900, 0.8)], t)


# ======================================================================
#   shot E: outside, the freezer
# ======================================================================
HE = 0.42
KE = HE * KS
KING_E = (520, FZB - 34)          # where he stands in the freezer
SQ_E = (250, FZB - 34)            # where Squeak lands
SQ_PICK = (260, 1330)             # Squeak on the fridge shelf (seen through the open main door)


def ftheta(t):
    th = 1.25 * back_out(seg(t, *T_FOPEN)) if t >= T_FOPEN[0] else 0.0
    if t >= T_FCLOSE[0]:
        th = 1.25 * (1 - ease(seg(t, *T_FCLOSE)) ** 2)
    return th


def mtheta(t):
    return 1.0 * (1 - ease(seg(t, *T_MCLOSE)) ** 2)


def e_king_state(t):
    """The King in the Hand (fist top x, y, rot) until he's let go, then None."""
    if t < T_E_RISE[1]:
        p = ease_out(seg(t, *T_E_RISE))
        return lerp(620, 600, p), lerp(1650, FZB + 80, p), 0.0
    if t < T_IN[0]:
        return 600 + 6 * math.sin(t * 8), FZB + 80, 0.0
    if t < T_LET:
        p = ease(seg(t, *T_IN))
        return lerp(600, KING_E[0], p), lerp(FZB + 80, KING_E[1] + 70 * HE, p), 0.0
    return None


def e_hand(t):
    """-> x, tip y, pointing ('up' holding the King / 'down'), grip"""
    ks = e_king_state(t)
    if ks is not None:
        return ks[0], ks[1], "up", 1.0
    if t < T_E_DOWN[0]:
        p = ease(seg(t, T_LET, T_E_DOWN[0]))
        return KING_E[0] + 60 * p, KING_E[1] + 70 * HE + 400 * p * p, "up", lerp(1.0, 0.0, min(1, p * 3))
    if t < T_E_DOWN[1]:
        p = ease(seg(t, *T_E_DOWN))
        return lerp(KING_E[0] + 60, SQ_PICK[0], p), lerp(KING_E[1] + 600, 2300, p), "up", 0.0
    # pointing down from above
    if t < T_E_REACH[1]:
        p = ease_out(seg(t, *T_E_REACH))
        return SQ_PICK[0], lerp(-200, SQ_PICK[1] - 60, p), "down", 0.0
    if t < T_E_LIFT[0]:
        return SQ_PICK[0], SQ_PICK[1] - 60, "down", 0.6 * ease(seg(t, T_PINCH, T_E_LIFT[0]))
    if t < T_DROP:
        p = ease(seg(t, *T_E_LIFT))
        return lerp(SQ_PICK[0], SQ_E[0], p), lerp(SQ_PICK[1] - 60, FTOP + 150, p), "down", 0.6
    if t < T_E_AWAY[0]:
        return SQ_E[0], FTOP + 150, "down", lerp(0.6, 0.0, seg(t, T_DROP, T_DROP + 0.15))
    p = ease(seg(t, *T_E_AWAY))
    return SQ_E[0], lerp(FTOP + 150, -900, p), "down", 0.0


def e_squeak(t):
    """-> x, y, kw, where ('fridge' / 'hand' / 'freezer')"""
    if t < T_PINCH:
        return SQ_PICK[0], SQ_PICK[1] + 140, dict(eyes="wide", look=(0, -1)), "fridge"
    if t < T_DROP:
        hx, tip, _, _ = e_hand(t)
        wig = 0.25 * math.sin(t * 14)
        return hx, tip + 25 * HE + 200 * HE, dict(eyes="wide", look=(0, 1), rot=wig, beak=0.6 if t < T_PINCH + 0.3 else 0.0), "hand"
    if t < T_PLINK:
        p = seg(t, T_DROP, T_PLINK)
        return SQ_E[0], lerp(FTOP + 150 + 225 * HE, SQ_E[1], p * p), dict(eyes="wide", look=(0, 1), rot=p * 2), "freezer"
    b = 50 * math.exp(-(t - T_PLINK) * 5) * abs(math.sin((t - T_PLINK) * 9))
    return SQ_E[0], SQ_E[1] - b, dict(eyes="open", look=(1, -0.6)), "freezer"


def e_king_face(t):
    if t < T_FOPEN[0]:
        return dict(oh=0.8, brow=1.0, look=(0.0, -1.0), wob=0.5)
    if t < T_LET:
        return dict(oh=0.4, brow=-0.3, look=(-1.0, -0.5))
    if t < T_DROP:
        return dict(smile=1.0, brow=0.4)
    return dict(oh=0.6, brow=-0.4, look=(-1.0, 0.6))


def freezer_inside(t):
    bliz = blizzard_inside(t)

    def f(c, x0, x1, y0, y1):
        bliz(c, x0, x1, y0, y1)
        c.rectangle(x0, y1 - 40, x1 - x0, 40); c.set_source_rgb(*hexc("#A5D8FF")); c.fill()
        if t >= T_LET:
            king_up(c, KING_E[0], KING_E[1], KE, t, melt=max(0.0, 0.9 - 2 * (t - T_LET)),
                    arms=((-240, -330), (240, -330)) if t < T_DROP else ((-280, -560), (280, -560)), **e_king_face(t))
        sx, sy, skw, where = e_squeak(t)
        if where == "freezer":
            squeak_duck(c, sx, sy, 0.85 * HE * 1.15, t=t, **skw)
    return f


def main_inside(t):
    def f(c, x0, x1, y0, y1):
        fridge_open_inside(c, x0, x1, y0, y1)
        sx, sy, skw, where = e_squeak(t)
        if where == "fridge":
            squeak_duck(c, sx, sy, 0.85 * HE * 1.15, t=t, **skw)
    return f


def scene_E(c, t):
    kitchen_bg(c)
    c.rectangle(FX0 - 10, FTOP - 20, FX1 - FX0 + 20, KFLOOR - FTOP + 20); c.set_source_rgb(*hexc("#DDE7EE")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.rectangle(FX0 + 10, KFLOOR - 25, FX1 - FX0 - 20, 20); c.set_source_rgb(*hexc("#868E96")); c.fill()
    mth = mtheta(t)
    door(c, FX0, FX1, MTOP, MBOT, mth, main_inside(t))
    if mth < 0.02:
        star(c, 620, 1050, 46, 0.1, hexc("#FF922B"))
    th = ftheta(t)
    xl, _, _ = door(c, FX0, FX1, FTOP, FZB, th, freezer_inside(t))
    c.move_to(FX0, FZB + 12); c.line_to(FX1, FZB + 12); c.set_source_rgba(*hexc("#74C0FC"), 0.8); c.set_line_width(6); c.stroke()
    if th > 0.05:
        k = min(1.0, th)
        rnd = random.Random(11)
        for j in range(40):
            sp = 0.5 + rnd.random()
            q = (t * sp * 0.8 + rnd.random()) % 1
            fx = lerp((FX0 + xl) / 2, -200 + rnd.random() * (W + 400), q)
            fy = lerp(FTOP + rnd.random() * (FZB - FTOP), FTOP - 300 + rnd.random() * 1800, q)
            ellipse(c, fx, fy, 4 + 8 * q, 4 + 8 * q, (1, 1, 1), lw=2)
    # the Hand
    hx, tip, mode, grip = e_hand(t)
    ks = e_king_state(t)
    if ks is not None:
        held_king(c, ks[0], ks[1], ks[2], 1.0, HE, t, e_king_face(t), melt=0.9, shiver=0.3,
                  arms=((-240, -330), (240, -330)))
    elif mode == "up":
        c.save(); c.translate(hx, tip); c.rotate(math.pi); c.scale(HE, HE); hand_cuffed(c, 0, -20, grip); c.restore()
    else:
        c.save(); c.translate(hx, tip); c.scale(HE, HE); hand_cuffed(c, 0, 0, grip); c.restore()
        sx, sy, skw, where = e_squeak(t)
        if where == "hand":
            squeak_duck(c, sx, sy, 0.85 * HE * 1.15, t=t, **skw)
    # hearts when he's set down in the cold
    if T_AHH <= t < T_AHH + 1.2:
        q = seg(t, T_AHH, T_AHH + 1.2)
        for j in range(2):
            heart(c, KING_E[0] - 60 + 120 * j, KING_E[1] - 380 - 100 * q, 0.9, 1 - q)
    if T_FCLOSE[1] <= t < T_FCLOSE[1] + 0.6:
        q = seg(t, T_FCLOSE[1], T_FCLOSE[1] + 0.6)
        for j in range(8):
            ellipse(c, lerp(FX0, FX1, j / 7), FZB + 10 - 50 * q, 24 + 30 * q, 18 + 14 * q, (1, 1, 1), stroke=False)

    def w(s, xx, yy, size, col, t0, d, rot=0.0):
        word(c, t, s, xx, yy, size, col, t0, t0 + d, rot)
    w("WHOOOOSH!", 470, 230, 80, hexc("#74C0FC"), T_FOPEN[0] + 0.1, 0.9, -0.05)
    w("ahhhh...", KING_E[0] + 40, KING_E[1] - 470, 64, ICY, T_AHH, 1.1, 0.04)
    w("pinch!", SQ_PICK[0] + 170, SQ_PICK[1] - 160, 60, WHITE, T_PINCH, 0.6, 0.05)
    w("plink!", SQ_E[0] + 50, SQ_E[1] - 170, 60, GOLD, T_PLINK, 0.6, -0.05)
    w("THUD!", 560, FZB - 200, 110, YEL, T_FCLOSE[1], 0.7, -0.06)
    w("THUNK", 560, 1350, 80, WHITE, T_MCLOSE[1], 0.5, 0.05)


def cam_E(t):
    cx, cy, z = keyed([(SHOT_E, 560, 1050, 0.95), (T_FOPEN[0], 520, 760, 1.2), (T_LET, 480, 700, 1.35),
                       (T_E_DOWN[1], 520, 950, 1.05), (T_PINCH + 0.2, 500, 900, 1.05), (T_DROP, 440, 650, 1.35),
                       (T_E_AWAY[1], 520, 800, 1.1), (SHOT_F, 540, 980, 0.95)], t)
    for (t0, q0, d) in ((T_FCLOSE[1], 16, 0.35), (T_MCLOSE[1], 12, 0.3)):
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ======================================================================
#   shots F + G1: inside the freezer
# ======================================================================
FLE = ep20.FLE
HOLE = (930, FLE + 70)            # the vent hole in the freezer floor (he was stuck in it)
KF = 1.0
KING_F0 = 640
KING_F1 = 720                      # by the hole
SQ_F0 = (390, FLE + 40)
BLOCK_F = (360, FLE + 40)


def f_king_x(t):
    return lerp(KING_F0, KING_F1, ease(seg(t, *T_WALK)))


def f_block_k(t):
    return ease(seg(t, *T_FROZE)) if t < T_SMASH else 0.0


def f_squeak(t):
    """-> x, y, kw, in_hug, rot"""
    kx = f_king_x(t)
    hug = (kx, FLE + 50 + KF * CHEST_Y + 150)
    if t < T_HOP_IN[0]:
        b = 40 * abs(math.sin(t * 8))
        return SQ_F0[0], SQ_F0[1] - b, dict(eyes="open", look=(1, -0.6), beak=0.6 if T_HOHO <= t < T_HOHO + 0.3 else 0.0), False
    if t < T_HOP_IN[1]:
        p = seg(t, *T_HOP_IN)
        x, y = hop(SQ_F0, hug, p, 240)
        return x, y, dict(eyes="wide", look=(1, -1), beak=0.8), False
    if t < T_SET[0]:
        kw = dict(eyes="shut", look=(0, -1), sq=0.95)
        if t >= T_FROZE[0]:
            kw = dict(eyes="wide", look=(0, 0), sq=1.0)
        return hug[0], hug[1], kw, True
    if t < T_SET[1]:
        p = ease(seg(t, *T_SET))
        x, y = hop(hug, BLOCK_F, p, 80)
        return x, y, dict(eyes="wide", look=(0, 0)), False
    if t < T_SMASH:
        jig = 0.0
        for c0 in CRACKS:
            if c0 <= t < c0 + 0.25:
                jig = 8 * math.sin(t * 80)
        return BLOCK_F[0] + jig, BLOCK_F[1], dict(eyes="wide", look=(1, 0)), False
    if t < T_JUMP[0]:
        return BLOCK_F[0], BLOCK_F[1], dict(eyes="wide", look=(1, -1), beak=0.8, shiver=0.6), False
    # hop: block -> the King's crown (BONK) -> down the hole
    crown_top = (f_king_x(t) - 30, FLE + 50 + KF * (-740) - 20)
    if t < T_BONK:
        p = seg(t, T_JUMP[0], T_BONK)
        x, y = hop(BLOCK_F, crown_top, p, 320)
        return x, y, dict(eyes="wide", look=(1, -1), beak=0.8, rot=p * 2), False
    p = seg(t, T_BONK, T_JUMP[1])
    x, y = hop(crown_top, (HOLE[0], HOLE[1] + 140), p, 180)
    return x, y, dict(eyes="shut", look=(1, 1), beak=1.0, rot=0.6 + p * 3), False


def f_face(t):
    if t < T_HOHO:
        return dict(oh=0.4, look=(-1.0, 0.6), brow=-0.2)
    if t < T_HOP_IN[1] + 0.2:
        return dict(smile=1.0, brow=0.3)
    if t < T_FROZE[0]:
        return dict(smile=1.0, brow=0.4, blush=1.0)
    if t < T_OOPS:
        return dict(oh=0.7, look=(0.0, 1.0), brow=-0.3)
    if t < T_SET[1]:
        return dict(squeeze=1.0, frown=0.5, brow=1.0)
    if t < T_WAVE[0]:
        return dict(frown=0.4, brow=1.0, look=(-1.0, 1.0))
    if t < T_SMASH:
        k = ease(seg(t, T_WAVE[0], T_SNIFF))
        return dict(smile=0.4 if t < T_SNIFF else 0.0, frown=0.6, wob=0.6 * k, brow=1.0, look=(0.6, 1.0), tear=k)
    if t < T_BONK:
        return dict(oh=0.8, brow=-0.3, look=(-1.0, 0.0), tear=0.6)
    if t < T_LOOKDN:
        return dict(squeeze=1.0, oh=0.8, brow=0.6, tear=0.6)
    return dict(oh=1.0, brow=-0.4, look=(1.0, 1.0), tear=0.4)


def f_arms(t):
    if t < T_HOHO:
        return ((-240, -330), (240, -330)), (0, 0)
    if t < T_HOP_IN[1]:
        return ((-340, -620), (340, -620)), (0.3, -0.3)          # arms wide: ho ho!
    if t < T_SET[0]:
        return ((-60, -300), (60, -300)), (0, 0)                  # hug
    if t < T_SET[1]:
        p = ease(seg(t, *T_SET))
        return ((lerp(-60, -330, p), lerp(-300, -120, p)), (240, -330)), (0, 0)
    if t < T_WAVE[0]:
        return ((-240, -330), (240, -330)), (0, 0)
    if t < T_SMASH + 0.2:
        wv = 0.6 * math.sin((t - T_WAVE[0]) * 9)
        return ((-240, -330), (300, -560 + 40 * math.sin((t - T_WAVE[0]) * 9))), (0, wv)
    if t < T_LOOKDN:
        return ((-320, -520), (320, -520)), (0, 0)
    return ((-200, -150), (330, -120)), (0, 0)


def freezer_hole(c, t):
    hx, hy = HOLE
    ellipse(c, hx, hy, 190, 58, hexc("#0B1F3F"), lw=8)
    gr = cairo.RadialGradient(hx, hy + 20, 5, hx, hy + 20, 190)
    gr.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.55); gr.add_color_stop_rgba(1, 1, 0.92, 0.7, 0.0)
    c.save(); c.translate(hx, hy); c.scale(190, 58); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source(gr); c.fill()
    # frosty rim
    for j in range(10):
        a = math.pi * 2 * j / 10
        ellipse(c, hx + 190 * math.cos(a), hy + 58 * math.sin(a), 20, 9, (0.95, 0.99, 1), stroke=False)


def ice_block(c, x, y, k, crack=0):
    if k <= 0.01:
        return
    rrect(c, x - 110, y - 230, 220, 236, 30)
    c.set_source_rgba(0.75, 0.9, 1, 0.6 * k); c.fill_preserve(); c.set_source_rgba(*INK, k); c.set_line_width(7); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.9 * k); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - 75, y - 170); c.line_to(x - 48, y - 212); c.stroke()
    c.set_source_rgba(*INK, k); c.set_line_width(5)
    if crack >= 1:
        c.move_to(x - 20, y - 230); c.line_to(x + 5, y - 170); c.line_to(x - 15, y - 120); c.line_to(x + 20, y - 60); c.stroke()
    if crack >= 2:
        c.move_to(x + 110, y - 140); c.line_to(x + 50, y - 110); c.line_to(x + 60, y - 50); c.stroke()
        c.move_to(x - 110, y - 90); c.line_to(x - 55, y - 100); c.line_to(x - 40, y - 30); c.stroke()


def scene_F(c, t):
    ep20.e_bg(c, 0.0)
    freezer_hole(c, t)
    kx = f_king_x(t)
    arms, wave = f_arms(t)
    sx, sy, skw, in_hug = f_squeak(t)

    def hug_draw(cc):
        if in_hug:
            # local king coords: feet at origin, scale KF
            squeak_duck(cc, (sx - kx) / KF, (sy - (FLE + 50)) / KF, 0.85 * 1.15, t=t, **skw)
            ice_block(cc, (sx - kx) / KF, (sy - (FLE + 50)) / KF + 6, f_block_k(t))
    walk = math.sin((t - T_WALK[0]) * 14) * 0.05 if T_WALK[0] <= t < T_WALK[1] else 0.0
    king_up(c, kx, FLE + 50, KF, t, arms=arms, wave=wave, rot=walk, hug=hug_draw, **f_face(t))
    # Squeak, when not in his arms
    if not in_hug:
        in_hole = t >= T_BONK and sy > HOLE[1] - 10
        if in_hole:
            c.save(); c.rectangle(-900, -900, 3800, HOLE[1] + 900); c.clip()
        squeak_duck(c, sx, sy, 0.85 * 1.15, t=t, **skw)
        if in_hole:
            c.restore()
        if t < T_SMASH:
            n = sum(1 for c0 in CRACKS if t >= c0)
            ice_block(c, sx, sy + 6, f_block_k(t), n)
    shards(c, t, T_SMASH, BLOCK_F[0], BLOCK_F[1] + 6)
    if T_BONK <= t < T_BONK + 0.5:
        q = seg(t, T_BONK, T_BONK + 0.5)
        for j in range(6):
            a = j * math.pi / 3
            star(c, kx - 30 + (60 + 90 * q) * math.cos(a), FLE + 50 - 760 + (40 + 60 * q) * math.sin(a), 22 * (1 - q) + 2, a, GOLD)
    if T_HOP_IN[1] <= t < T_FROZE[0]:
        q = ((t - T_HOP_IN[1]) * 0.9) % 1
        for j in range(2):
            heart(c, kx - 140 + 280 * j, FLE + 50 - 820 - 120 * q, 1.4, 1 - q)
    if T_FROZE[0] <= t < T_FROZE[1] + 0.3:
        q = seg(t, T_FROZE[0], T_FROZE[1] + 0.3)
        for j in range(8):
            a = j * math.pi / 4
            flake(c, kx + (100 + 120 * q) * math.cos(a), FLE + 50 - 300 + (100 + 120 * q) * math.sin(a), 18, q * 3, 1 - q)
    # snow drifting
    for j in range(24):
        rnd = random.Random(j + 300)
        flake(c, (rnd.uniform(-200, W + 400) + 40 * math.sin(t + j)) % (W + 400) - 100, (rnd.uniform(0, H) + t * rnd.uniform(80, 200)) % H, rnd.uniform(8, 18), t + j, 0.8)

    def w(s, xx, yy, size, col, t0, d, rot=0.0):
        word(c, t, s, xx, yy, size, col, t0, t0 + d, rot)
    w("ho ho!", kx - 40, 520, 92, hexc("#1C7ED6"), T_HOHO, 0.9, -0.05)
    w("squeak!", SQ_F0[0] + 40, SQ_F0[1] - 300, 64, GOLD, T_HOP_IN[0], 0.6, 0.05)
    w("CRACKLE", kx + 230, 900, 76, WHITE, T_FROZE[0], 0.6, 0.05)
    w("...oops.", kx - 60, 520, 78, hexc("#1C7ED6"), T_OOPS, 0.9, -0.04)
    w("sniff.", kx + 220, 560, 70, ICY, T_SNIFF, 0.8, 0.05)
    w("bye bye...", KING_F1 + 120, 450, 64, hexc("#1C7ED6"), T_WAVE[0] + 0.2, 1.0, -0.04)
    w("CRACK", BLOCK_F[0] - 20, BLOCK_F[1] - 330, 68, WHITE, CRACKS[0], 0.4, -0.06)
    w("CRACK", BLOCK_F[0] + 30, BLOCK_F[1] - 360, 76, WHITE, CRACKS[1], 0.4, 0.06)
    w("SMASH!", BLOCK_F[0] + 20, BLOCK_F[1] - 380, 96, YEL, T_SMASH, 0.5, -0.05)
    w("BONK!", kx - 60, 560, 90, GOLD, T_BONK, 0.45, 0.06)
    w("WHEEEE!", HOLE[0] - 120, HOLE[1] - 280, 92, GOLD, T_BONK + 0.1, 0.8, -0.05)
    w("?!", kx + 200, 520, 130, RED, T_LOOKDN + 0.05, 0.4, 0.06)


def cam_F(t):
    cx, cy, z = keyed([(SHOT_F, 620, 1020, 0.95), (T_HOP_IN[1], 600, 1000, 1.05), (T_SET[1], 600, 1000, 1.05),
                       (T_WAVE[0], 720, 1000, 1.05), (CRACKS[0] - 0.05, 700, 1000, 1.0), (T_JUMP[0], 650, 980, 0.92),
                       (SHOT_G, 760, 1050, 1.0)], t)
    if T_SMASH <= t < T_SMASH + 0.3:
        q = 14 * (1 - seg(t, T_SMASH, T_SMASH + 0.3)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ======================================================================
#   shot G: the dark fridge. Squeak flies out of the vent
# ======================================================================
def g_squeak(t):
    p = seg(t, *T_FALL)
    q = 1 - (1 - p) ** 2.4          # fast out of the hole, slowing into a dramatic hang
    x = lerp(VENT_X, PEEP_X - 30, q)
    y = lerp(105, 430, q)
    return x, y, dict(eyes="shut", look=(0, 1), beak=1.0, rot=0.5 + 4 * q, glint=1.0)


def scene_G(c, t):
    fridge_set(c, t)
    # cold air falling from the hole again
    k = 0.5
    c.save()
    x0, y0 = VENT_X, HOLE_Y
    for j in range(14):
        s0 = (t * 0.3 + j / 14) % 1
        ellipse(c, x0 + 120 * math.sin(j * 2.3 + t), lerp(y0, TOP - 30, s0), 26, 26, (1, 1, 1), stroke=False)
    c.restore()
    fridge_front(c, t)
    draw_pyramid(c, t, mood="calm", look=(1, -1))
    draw_gran_at(c, GR_X, gran_top(), dict(age=1.0, cane="down", look=(1, -1), mood="shock", frosty=1.0))
    draw_chip_at(c, t, CH_X, TOP, dict(mood="eep", arms="up", melt=0.3))
    crumb_bitten(c, CR_X - 40, TOP, 1.0, mood="worried", look=(-1, -1), arm="up")
    dill(c, DI_X, TOP, crown_on=False, mood="shocked", look=(-1, -1), arm="down")
    ep28.empty_block(c)
    ep27.jello27(c, 40.0)
    # Peep: thrilled, wings wide open
    c.save(); c.translate(PEEP_X, TOP); c.scale(0.9, 0.9); c.translate(-PEEP_X, -TOP)
    fat_peep(c, PEEP_X, TOP - 10 * abs(math.sin(t * 9)), 1.35, flap_t=t * 2, mood="love", wings="flap", look=(-0.3, -1)); c.restore()
    # dim: the door is shut
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.2); c.fill()
    sx, sy, skw = g_squeak(t)
    # speed lines
    p = seg(t, *T_FALL)
    c.save(); c.rectangle(-900, HOLE_Y, 3800, 4000); c.clip()
    for j in range(5):
        c.set_source_rgba(1, 1, 1, 0.8 * (1 - p)); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(sx - 80 + 40 * j, sy - 200); c.line_to(sx - 80 + 40 * j, sy - 340); c.stroke()
    c.restore()
    c.save(); c.rectangle(-900, 26, 3800, 4000); c.clip()
    squeak_duck(c, sx, sy, 0.85, t=t, **skw)
    c.restore()

    def w(s, xx, yy, size, col, t0, d, rot=0.0):
        word(c, t, s, xx, yy, size, col, t0, t0 + d, rot)
    w("WHEEEEEE!", 600, 200, 100, GOLD, T_FALL[0] + 0.1, 2.0, -0.05)
    w("!!", 860, 330, 120, RED, T_FALL[0] + 0.5, 0.8, 0.06)


def cam_G(t):
    return keyed([(SHOT_G, 600, 420, 1.15), (END_T, 600, 450, 1.3)], t)


# ======================================================================
def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    if t < T_TITLE:
        title_card(c, t); return
    random.seed(int(t * 30))
    if t < SHOT_B:
        cx, cy, Z = cam_A(t); scene, wd = scene_A, words_A
    elif t < SHOT_C:
        cx, cy, Z = cam_B(t); scene, wd = scene_B, None
    elif t < SHOT_D:
        cx, cy, Z = cam_C(t); scene, wd = scene_C, None
    elif t < SHOT_D2:
        cx, cy, Z = cam_B(t); scene, wd = scene_B, None
    elif t < SHOT_E:
        cx, cy, Z = cam_C(t); scene, wd = scene_C, None
    elif t < SHOT_F:
        cx, cy, Z = cam_E(t); scene, wd = scene_E, None
    elif t < SHOT_G:
        cx, cy, Z = cam_F(t); scene, wd = scene_F, None
    else:
        cx, cy, Z = cam_G(t); scene, wd = scene_G, None
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    scene(c, t)
    if wd:
        wd(c, t)
    c.restore()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.18); c.fill()
    for t0 in (SHOT_B, SHOT_C, SHOT_D, SHOT_D2, SHOT_E, SHOT_F, SHOT_G):
        if t0 <= t < t0 + 0.07:
            c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    if t >= END_T - 0.4:
        sx, sy, _ = g_squeak(t)
        iris(c, W / 2 + (sx - cx) * Z, H / 2 + (sy - 100 - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))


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
