"""FRIDGE KINGDOM — Episode 26: "Copycats". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open): the first frame is mid-action; the title shows as a banner across the top for the first 2s.

Peep flaps; Squeak flaps. Peep hops; Squeak hops. Peep spins; Squeak spins, with Crumb stuck between them, head going
back and forth. Somebody finally copies PEEP: star eyes. The two tear round the fridge doing everything twice: a belly
slide down the butter rink, a boop off the Duck's head, a bounce on the jello, a head-spin on Dill (who falls over).
Crumb follows with his scarf, mopping; they run straight back over the clean shelf (bowling Dill over again) and over
Crumb's face. Crumb sits alone, missing Peep. Then Peep dives into the fallen milk carton; Squeak copies; they are
stuck, two tails sticking out, the Duck sitting on top of the carton. Crumb pulls, Dill pulls Crumb, Chip pulls Dill:
POP! Everyone lands in a milky heap. Peep hugs Crumb first. Squeak copies that too. The Duck's one motion: a tiny nod.
Then everyone's breath turns to clouds, and the ceiling vent crackles shut under thick ice. DUN DUN.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out,
                 bubble, INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card, jello
from ep6 import jar_pickles, drawer_back, drawer_front, JAR_X
from ep8 import fluff_path, heart, PEEP_C, PEEP_S, BEAK
from ep9 import fat_peep, crumb_bitten
from ep10 import ceiling_vent, frost, VENT_X
from ep12 import word, hop
from ep13 import ceiling
from ep14 import clean_duck
from ep15 import drop
from ep16 import keyed, butter_rink
from ep18 import lie
from ep21 import mist, splats, scarf_cloth, JX
from ep22 import squeak_duck, scarf_flat, SQ_S
from ep23 import draw_chip, draw_dill_full, DILL_HEAD

DUR = 40.0
END_T = 38.5
DIM = 0.22
FAT = 1.5
DUCK_S = 1.2
RED = (1, 0.35, 0.35)
WHITE = (1, 1, 1)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
SQ_Y = hexc("#FFF3BF")
SQ_W = hexc("#FFE8A3")
BUT = hexc("#FFE066")
PINK = hexc("#FF8FB3")

# ---------------- places ----------------
PE0, CR0, SQ0 = 395, 580, 765          # cold open: Peep, Crumb in the middle, Squeak
DUCK0 = 215                            # the Duck on the left end of the butter rink
DUCK_C = -20                           # ... later on top of the fallen milk carton
MX = 110                               # mouth of the fallen carton
CS = 1.3
C_H = 160 * CS
CRM = 560                              # where Crumb mops / sits alone
DI_X = 760
CH_X = 1135
JT = FLOOR - 150
F = FLOOR
HEADD = F - DILL_HEAD + 18
DUCKTOP = F - 290 * DUCK_S

# ---------------- timing ----------------
T_STARS = (2.95, 4.1)
LAP = 1.0                              # Squeak is always this far behind on lap 1
T_GO = 4.2
T_SLIDE = (4.7, 5.6)
T_BOOP = 5.85
T_JB = 6.85                            # first jello bounce
T_HEAD = 7.65                          # on Dill's head
T_OFFHEAD = 8.55
T_JELLO = 9.15                         # Peep back on the jello, bouncing
T_FALL1 = T_OFFHEAD + LAP + 0.1        # Dill topples
TR = 0.62                              # trampoline period
T_TRAMP_END = 12.63
L2 = 0.4
T_RUN1 = (13.0, 13.75)
T_HIT2 = 13.2
T_BACK = 14.45
T_ONCR = 14.8
T_OFFCR = 15.15
T_RIGHT = 15.75
T_SAD = (16.0, 18.0)
T_SPOT = 18.0
T_RUN3 = (18.45, 19.25)
T_IN = 19.65
L3 = 0.85
T_IN2 = T_IN + L3
T_CRUMBGO = (21.5, 22.3)
T_CPULL = 23.2
T_DGO = (23.9, 24.6)
T_CHGO = (24.9, 25.7)
HEAVES = (23.2, 24.8, 25.9, 26.6)
T_POP = 27.3
T_LAND = 28.05
T_LOOKS = 28.6
T_HUG = (29.1, 29.4)
T_HUG2 = (30.1, 30.4)
T_NOD = (32.1, 33.1)
T_COLD = 33.8
T_LOOKUP = 34.5
T_ICE = (35.0, 36.8)
DUNS = (37.2, 37.7)

TRAMP = []
_k = T_JELLO
while _k < T_TRAMP_END:
    TRAMP.append(_k); _k += TR


# ---------------- banner (variant B) ----------------
def banner(c, t):
    if t >= 2.3:
        return
    c.save(); c.translate(0, -260 * ease(seg(t, 2.0, 2.3)))
    rrect(c, 40, 34, W - 80, 176, 40); c.set_source_rgba(*hexc("#1C2541"), 0.88); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    text(c, "FRIDGE KINGDOM", W / 2 + 30, 112, 66, GOLD, olw=10)
    crown(c, 150, 120, 0.7, -0.2)
    text(c, "Ep. 26:  Copycats", W / 2, 182, 48, WHITE, olw=8)
    c.restore()


# ---------------- set ----------------
def fridge26(c, light):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#3D5285")); g.add_color_stop_rgb(1, *hexc("#24325A"))
    c.rectangle(-700, -400, W + 1400, H + 1200); c.set_source(g); c.fill()
    c.set_source_rgba(1, 1, 1, 0.06 + 0.1 * light); c.set_line_width(8)
    for i in range(6):
        c.move_to(150, 140 + i * 40); c.line_to(930, 140 + i * 40); c.stroke()
    c.save(); c.translate(JAR_X, TOP)
    rrect(c, -95, -330, 190, 330, 30); c.set_source_rgba(0.8, 0.95, 0.85, 0.35 + 0.25 * light); c.fill_preserve()
    c.set_source_rgba(*INK, 1); c.set_line_width(6); c.stroke()
    jar_pickles(c, 0, light)
    ellipse(c, 0, -330, 92, 14, (0.85, 0.95, 0.9), lw=5)
    c.restore()
    for sy in (TOP, FLOOR):
        c.rectangle(-700, sy, W + 1400, 34); c.set_source_rgba(0.75, 0.9, 1.0, 0.55 + 0.3 * light); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.rectangle(-700, sy + 6, W + 1400, 6); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    drawer_back(c)


def carton_bulge(t):
    b = 0.0
    if T_IN <= t < T_POP:
        b = 0.4 * back_out(seg(t, T_IN, T_IN + 0.3))
    if T_IN2 <= t < T_POP:
        b = 0.4 + 0.6 * back_out(seg(t, T_IN2, T_IN2 + 0.35)) + 0.07 * math.sin(t * 17)
    if t >= T_POP:
        q = t - T_POP
        b = math.exp(-q * 5) * math.cos(q * 24)
    return b


def carton_back(c, b):
    """The dark inside of the fallen carton's open mouth."""
    h = C_H + 46 * b
    ellipse(c, MX, F - h / 2, 30, h / 2 - 2, hexc("#141B33"), lw=6)


def carton_front(c, b, shk=0.0):
    """Milk carton lying on its side (mouth at x = MX, pointing right)."""
    h = C_H + 46 * b
    L = 560
    c.save(); c.translate(shk, 0)
    # flaps at the mouth
    for sy, yy in ((-1, F - h), (1, F)):
        c.move_to(MX - 6, yy); c.line_to(MX + 62, yy + sy * 14 - (0 if sy < 0 else 22)); c.line_to(MX - 2, yy - sy * 44); c.close_path()
        c.set_source_rgb(*hexc("#4DABF7")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.move_to(MX, F); c.line_to(MX - L, F); c.line_to(MX - L, F - C_H)
    c.line_to(MX - 260, F - C_H); c.curve_to(MX - 150, F - h - 6 * b, MX - 60, F - h, MX, F - h)
    c.curve_to(MX + 26, F - h * 0.7, MX + 26, F - h * 0.3, MX, F); c.close_path()
    c.set_source_rgb(0.76, 0.77, 0.84); c.fill_preserve()
    c.save(); c.clip()
    c.rectangle(MX - 46, F - h - 20, 100, h + 40); c.set_source_rgb(*hexc("#3B86C4")); c.fill()
    c.rectangle(MX - 320, F - h - 20, 120, h + 40); c.set_source_rgb(*hexc("#3B86C4")); c.fill()
    c.restore()
    c.move_to(MX, F); c.line_to(MX - L, F); c.line_to(MX - L, F - C_H)
    c.line_to(MX - 260, F - C_H); c.curve_to(MX - 150, F - h - 6 * b, MX - 60, F - h, MX, F - h)
    c.curve_to(MX + 26, F - h * 0.7, MX + 26, F - h * 0.3, MX, F); c.close_path()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # milk drop logo, sideways
    c.save(); c.translate(MX - 125, F - C_H / 2); c.rotate(math.pi / 2)
    c.move_to(0, -38); c.curve_to(24, -4, 28, 20, 0, 34); c.curve_to(-28, 20, -24, -4, 0, -38)
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
    c.restore()


def rumps(c, t):
    """Two stuck copycats, seen from behind: Peep on top, Squeak below, kicking in turn."""
    if not (T_IN <= t < T_POP):
        return
    pull = heave(t)
    ext = 26 * pull
    k1 = math.sin(t * 14)
    # Squeak's back half
    if t >= T_IN2:
        p = back_out(seg(t, T_IN2, T_IN2 + 0.25))
        wag = 0.16 * math.sin(t * 14 + math.pi)
        c.save(); c.translate(MX + 40 * p + ext, F - 70); c.rotate(wag)
        c.move_to(44, -36); c.line_to(112, -74); c.line_to(72, 8); c.close_path()
        c.set_source_rgb(*SQ_Y); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.move_to(94, -64); c.line_to(112, -74); c.line_to(102, -52); c.set_source_rgb(*hexc("#74C0FC")); c.set_line_width(8); c.stroke()
        ellipse(c, 0, 0, 88, 62, SQ_Y, lw=7)
        ellipse(c, 30, 8, 30, 20, SQ_W, stroke=False)
        c.restore()
    # Peep's fluffy rump + feet
    p = back_out(seg(t, T_IN, T_IN + 0.25))
    up = 68 if t >= T_IN2 else 20
    up = lerp(20, 68, ease(seg(t, T_IN2, T_IN2 + 0.15)))
    c.save(); c.translate(MX + 34 * p + ext, F - 100 - up); c.rotate(0.12 * k1)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j, sy in enumerate((-24, 24)):
        a = 0.45 * math.sin(t * 14 + j * math.pi)
        c.save(); c.translate(62, sy); c.rotate(a)
        for lw, col in ((17, INK), (9, BEAK)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.move_to(0, 0); c.line_to(44, 0)
            for dy in (-18, 0, 18):
                c.move_to(44, 0); c.line_to(60, dy)
            c.stroke()
        c.restore()
    fluff_path(c, 0, 0, 72)
    c.set_source_rgb(*PEEP_C); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for a in (-0.5, 0.0, 0.5):                  # tail tuft
        c.save(); c.translate(40, -4); c.rotate(a)
        ellipse(c, 18, 0, 20, 9, PEEP_S, lw=4); c.restore()
    c.restore()


def heave(t):
    """0..1 how hard they are pulling."""
    v = 0.0
    for i, h0 in enumerate(HEAVES):
        h1 = HEAVES[i + 1] if i + 1 < len(HEAVES) else T_POP
        if h0 <= t < h1:
            p = seg(t, h0, h1)
            v = min(1, p * 4) if i == len(HEAVES) - 1 else math.sin(math.pi * p) ** 0.6
            v *= 0.4 + 0.2 * i
    return v


# ---------------- paths: what Peep does, Squeak does a beat later ----------------
def peep_segs(lag, who):
    """(t0, t1, a, b, height, spins, mode)."""
    o = 0 if who == "P" else 1
    home = (PE0, F) if who == "P" else (SQ0, F)
    s = []
    a = lambda t0, t1, p, q, h=0, sp=0.0, m="hop": s.append((t0, t1, p, q, h, sp, m))
    if who == "P":
        a(T_GO + lag, T_SLIDE[0] + lag, home, (700, F), 390, 1)
    else:
        a(T_GO + lag, T_SLIDE[0] + lag, home, (700, F), 130, -1)
    a(T_SLIDE[0] + lag, T_SLIDE[1] + lag, (700, F), (330, F), 0, 0, "slide")
    a(T_SLIDE[1] + lag, T_BOOP + lag, (330, F), (DUCK0 + 20, DUCKTOP), 60, 0)
    a(T_BOOP + lag, T_JB + lag, (DUCK0 + 20, DUCKTOP), (JX, JT), 330, 1)
    a(T_JB + lag, T_HEAD + lag, (JX, JT), (DI_X, HEADD), 330, -1)
    a(T_HEAD + lag, T_OFFHEAD + lag, (DI_X, HEADD), (DI_X, HEADD), 0, 0, "headspin")
    side = -52 if who == "P" else 52
    a(T_OFFHEAD + lag, T_JELLO + lag, (DI_X, HEADD), (JX + side, JT), 180, 1)
    first = T_JELLO + lag
    # trampoline: the two are half a beat apart
    ph = T_JELLO if who == "P" else T_JELLO + lag + 0.0
    k = first
    while k + TR <= T_TRAMP_END - 0.01 + (0.0 if who == "P" else L2):
        a(k, k + TR, (JX + side, JT), (JX + side, JT), 330, 0.0, "tramp"); k += TR
    l2 = 0 if who == "P" else L2
    a(max(k, 12.62 + l2), T_RUN1[0] + l2, (JX + side, JT), (900, F), 120)
    a(T_RUN1[0] + l2, T_RUN1[1] + l2, (900, F), (300, F), 0, 0, "run")
    a(T_BACK + l2, T_ONCR + l2, (300, F), (CRM, F - 285), 160)
    a(T_ONCR + l2, T_OFFCR + l2, (CRM, F - 285), (CRM + 180, F), 120)
    a(T_OFFCR + l2, T_RIGHT + l2, (CRM + 180, F), (965 + 100 * o, F), 0, 0, "run")
    l3 = 0 if who == "P" else L3
    a(T_RUN3[0] + l3, T_RUN3[1] + l3, (965 + 100 * o, F), (410, F), 0, 0, "run")
    a(T_RUN3[1] + l3, T_IN + l3, (410, F), (MX + 10, F - 25), 45, -0.25, "dive")
    return s



P_SEGS = peep_segs(0.0, "P")
S_SEGS = peep_segs(LAP, "S")


def follow(segs, t, home):
    """-> x, y, rot, mode, p"""
    pos = home
    for (t0, t1, a, b, h, sp, m) in segs:
        if t < t0:
            return pos[0], pos[1], 0.0, "stand", 0.0
        if t < t1:
            p = seg(t, t0, t1)
            x, y = hop(a, b, p, h)
            rot = 2 * math.pi * sp * p
            if m == "slide":
                rot = -1.35
            if m == "run":
                y -= abs(math.sin(t * 22)) * 26
                rot = 0.16 * (1 if b[0] > a[0] else -1)
            if m == "headspin":
                rot = math.pi
            return x, y, rot, m, p
        pos = b
    return pos[0], pos[1], 0.0, "stand", 0.0


def opening(t, lag):
    """The copy game: flap, hop, spin. -> dy, rot, flap"""
    u = t - lag
    if u < 0.95:
        return -70 * abs(math.sin(math.pi * (u + 0.4) / 0.68)) if u >= -0.4 else 0.0, 0.0, u >= -0.4
    if 1.05 <= u < 1.4:
        return -170 * math.sin(math.pi * seg(u, 1.05, 1.4)), 0.0, False
    if 1.85 <= u < 2.3:
        p = seg(u, 1.85, 2.3)
        return -120 * math.sin(math.pi * p), 2 * math.pi * p, False
    return 0.0, 0.0, False


PILE_Y = F - 128                       # standing on flattened Dill
P_PILE, C_PILE, S_PILE = 480, 678, 845


def peep_all(t):
    """-> x, y, rot, kw"""
    kw = dict(mood="happy", wings="down", look=(0.6, 0), face=0.4)
    if t < T_GO:
        dy, rot, fl = opening(t, 0.0)
        kw.update(wings="flap" if fl else "down", mood="chirp" if fl or dy < -20 else "happy")
        if dy == 0 and 1.4 < t < 2.9:
            kw.update(mood="shock" if t > 2.5 else "happy", look=(1, 0))
        return PE0, F + dy, rot, kw
    if t < T_IN:
        x, y, rot, m, p = follow(P_SEGS, t, (PE0, F))
        kw.update(mood="chirp", wings="flap")
        if m in ("stand",):
            kw.update(mood="happy", wings="down", look=(1, 0) if x < 500 else (-1, 0), face=0.4 if x < 500 else -0.4)
            if t >= T_SPOT:
                kw.update(mood="chirp" if t > T_SPOT + 0.25 else "shock", look=(-1, 0))
        if m == "run":
            kw["face"] = 0.9 if rot > 0 else -0.9; kw["look"] = (0.8 if rot > 0 else -0.8, 0)
        if m == "slide":
            kw.update(mood="proud")
        return x, y, rot, kw
    if t < T_POP:
        return None
    # popped out
    if t < T_LAND:
        p = seg(t, T_POP, T_LAND)
        x, y = hop((MX + 60, F - 120), (P_PILE - 5, PILE_Y), p, 560)
        return x, y, 4 * math.pi * p, dict(mood="shock", wings="flap")
    kw = dict(mood="blink" if t < T_LAND + 0.3 else "happy", wings="down", look=(1, 0), face=0.4)
    x = P_PILE - 5
    if T_LOOKS <= t < T_HUG[0]:
        kw.update(mood="shock", look=(1, -0.2))
    if t >= T_HUG[0]:
        p = ease(seg(t, *T_HUG))
        xx, yy = hop((x, PILE_Y), (x + 48, PILE_Y), p, 70)
        kw = dict(mood="love" if t < T_COLD else "shock", wings="hug", look=(0.5, 0), face=0.6)
        if t >= T_LOOKUP:
            kw.update(look=(0.2, -1))
        return xx, yy, 0.2 * p + 0.03 * math.sin(t * 5) + (0.02 * math.sin(t * 60) if t > T_COLD else 0), kw
    return x, PILE_Y, 0.0, kw


def squeak_all(t):
    kw = dict(look=(-0.8, 0), eyes="open", beak=0.0)
    if t < T_GO + LAP:
        dy, rot, fl = opening(t, 0.42)
        kw["beak"] = 0.8 if dy < -25 else 0.0
        if t >= T_GO:
            kw["look"] = (-1, -0.3) if t < T_GO + 0.35 else (0.2, 0.3)
            dy = -24 * abs(math.sin(t * 9))
        return SQ0, F + dy, rot, kw, fl
    if t < T_IN2:
        x, y, rot, m, p = follow(S_SEGS, t, (SQ0, F))
        kw.update(beak=0.5 + 0.5 * math.sin(t * 16), eyes="wide" if m in ("hop", "dive", "tramp") else "open", look=(0, 0))
        if m == "stand":
            kw.update(beak=0.0, look=(-1, 0))
            y -= 16 * abs(math.sin(t * 9))
        if m == "run":
            kw["look"] = (1 if rot > 0 else -1, 0)
        if m == "slide":
            kw.update(eyes="shut")
        return x, y, rot, kw, False
    if t < T_POP:
        return None
    if t < T_LAND + 0.12:
        p = seg(t, T_POP, T_LAND + 0.12)
        x, y = hop((MX + 60, F - 80), (S_PILE + 40, PILE_Y), p, 700)
        return x, y, -4 * math.pi * p, dict(eyes="wide", beak=1.0, look=(0, 0)), False
    x, y, rot = S_PILE + 40, PILE_Y - 10 * abs(math.sin(t * 9)), 0.0
    kw = dict(look=(-1, 0), eyes="shut" if t < T_LAND + 0.35 else "open", beak=0.0)
    if T_HUG[0] <= t < T_HUG2[0]:
        rot = 0.0; kw["tilt"] = 0.3 * ease(seg(t, T_HUG[1], T_HUG[1] + 0.3)); kw["eyes"] = "wide"
    if t >= T_HUG2[0]:
        p = ease(seg(t, *T_HUG2))
        x, y = hop((x, PILE_Y), (x - 62, PILE_Y), p, 70)
        rot = -0.18 * p + 0.03 * math.sin(t * 5 + 1)
        kw = dict(look=(-0.6, 0), eyes="shut" if t < T_COLD else "wide", beak=0.0)
        if t >= T_LOOKUP:
            kw["look"] = (-0.3, -1)
    return x, y, rot, kw, False


def about(c, x, y, rot, h=100):
    c.translate(x, y - h); c.rotate(rot); c.translate(-x, -(y - h))


def star_eyes(c, x, y, r, dx, t):
    for s_ in (-1, 1):
        star(c, x + s_ * dx, y, r * (1 + 0.12 * math.sin(t * 14)), 0.2 * math.sin(t * 6), GOLD)


def draw_peep(c, t):
    st = peep_all(t)
    if st is None:
        return
    x, y, rot, kw = st
    c.save(); about(c, x, y, rot, 105)
    m = None
    for (t0, t1, a, b, h, sp, mode) in P_SEGS:
        if t0 <= t < t1:
            m = mode
    if m == "headspin":       # upside down, spinning like a top on his helmet
        c.translate(x, 0); c.scale(S(0.25 + 0.75 * abs(math.cos(t * 17))), 1); c.translate(-x, 0)
    fat_peep(c, x, y, FAT, flap_t=t, **kw)
    if T_STARS[0] <= t < T_STARS[1]:
        star_eyes(c, x + 8, y - 107, 34 * back_out(seg(t, T_STARS[0], T_STARS[0] + 0.25)), 40, t)
    c.restore()


def draw_squeak(c, t):
    st = squeak_all(t)
    if st is None:
        return
    x, y, rot, kw, fl = st
    c.save(); about(c, x, y, rot, 100)
    for (t0, t1, a, b, h, sp, mode) in S_SEGS:
        if mode == "headspin" and t0 <= t < t1:
            c.translate(x, 0); c.scale(S(0.25 + 0.75 * abs(math.cos(t * 17))), 1); c.translate(-x, 0)
    if fl:             # little rubber wings, flapping (copying!)
        for sd in (-1, 1):
            a = 0.9 + 0.6 * math.sin(t * 40)
            c.save(); c.translate(x + sd * 78, y - 84); c.rotate(sd * a)
            ellipse(c, sd * 20, 0, 24, 40, SQ_W, lw=6); c.restore()
    mir = t >= T_POP           # mirrored in the heap, so its tail points away from Crumb
    if mir:
        c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
        lk = kw.get("look", (0, 0)); kw = dict(kw, look=(-lk[0], lk[1]), tilt=-kw.get("tilt", 0.0), cap_rot=0.38)
    squeak_duck(c, x, y, SQ_S * 1.05, t=t, **kw)
    u0 = T_STARS[0] + 0.45
    if u0 <= t < T_STARS[1] + 0.2:
        star_eyes(c, x + 4, y - 168, 27 * back_out(seg(t, u0, u0 + 0.25)), 29, t)
    c.restore()


# ---------------- Crumb ----------------
def crumb_all(t):
    """-> x, y, kw, sq, cloth(x, y) or None, arms"""
    kw = dict(mood="worried", look=(0, 0), arm="down")
    if t < T_GO:              # tennis match
        n = int((t + 0.1) / 0.42)
        kw["look"] = (-1 if n % 2 == 0 else 1, -0.2)
        if t >= T_STARS[0]:
            kw["look"] = (-1, 0) if t < T_STARS[0] + 0.5 else (1, 0)
            if t > T_STARS[0] + 0.85:
                kw["look"] = (0, 0.1); kw["mood"] = "flat"
        return CR0, F, kw, 1.0, None, None
    if t < 6.9:
        y, sq = F, 1.0
        kw.update(mood="scared")
        if t < T_SLIDE[0]:
            sq = 1 - 0.25 * math.sin(math.pi * seg(t, T_GO, T_SLIDE[0]))     # ducks as Peep flies over
            kw["look"] = (0, -1)
        for j in (0, LAP):    # hops over each slider
            a0 = T_SLIDE[0] + j
            if a0 <= t < a0 + 0.62:
                y = F - 290 * math.sin(math.pi * seg(t, a0, a0 + 0.62)) ; kw["look"] = (0, 1)
        return CR0, y, kw, sq, None, None
    if t < 11.6:
        kw.update(mood="worried", look=(1, -0.6))
        return CR0 - 20 * ease(seg(t, 7, 8)), F, kw, 1.0, None, None
    if t < T_RUN1[0] + 0.2:   # mopping along the butter
        x = keyed([(11.6, 370.0), (12.9, 520.0)], t)[0]
        kw.update(mood="worried", look=(0.6, 1), arm="none", bow=0.12 + 0.05 * math.sin(t * 16))
        return x, F, kw, 1.0, (x + 125 + 34 * math.sin(t * 16), F - 22), "cloth"
    if t < T_SAD[0]:
        x = lerp(520, CRM, ease(seg(t, T_RUN1[0] + 0.2, T_RUN1[0] + 0.6)))
        kw.update(mood="scared", look=(-0.8, 0.4), arm="none")
        if t < T_RUN1[1] - 0.2:
            kw["look"] = (1, 0)
        if 14.0 <= t < T_ONCR - 0.15:
            kw.update(mood="worried", look=(0, 1))
        sq = 1.0
        for j in (0, L2):
            if T_ONCR + j - 0.02 <= t < T_OFFCR + j + 0.1:
                sq = 1 - 0.3 * math.sin(math.pi * seg(t, T_ONCR + j - 0.02, T_OFFCR + j + 0.1)); kw.update(mood="dizzy")
        if t >= T_OFFCR + L2 + 0.1:
            kw.update(mood="flat", look=(0, 0.2))
        return x, F, kw, sq, (x + 108, F - 78), "cloth"
    if t < T_IN2 + 0.1:       # alone
        s = ease(seg(t, T_SAD[0], T_SAD[0] + 0.4)) * (1 - ease(seg(t, T_IN - 0.2, T_IN + 0.2)))
        kw.update(mood="worried", look=(0.8 if t < 17.9 else -0.8, 0.7 * s), arm="none")
        if t >= T_RUN3[0]:
            kw["look"] = (-1, 0)
        return CRM, F, kw, 1 - 0.16 * s, (CRM + 108, F - 70 + 14 * s), "cloth"
    if t < T_CRUMBGO[0]:
        kw.update(mood="scared", look=(-1, 0))
        return CRM, F, kw, 1.0, None, None
    if t < T_CPULL:
        p = ease(seg(t, *T_CRUMBGO))
        kw.update(mood="scared", look=(-1, 0), arm="none" if p >= 1 else "wave_l")
        y = F - (abs(math.sin(t * 18)) * 24 if p < 1 else 0)
        return lerp(CRM, 335, p), y, kw, 1.0, None, "reach" if p >= 1 else None
    if t < T_POP:
        h = heave(t)
        kw.update(mood="scared" if h > 0.6 else "worried", look=(-1, 0.2), arm="none", rot=0.12 + 0.22 * h, shake=5 * h)
        return 335 + 14 * h, F, kw, 1 - 0.05 * h, None, "pull"
    if t < T_LAND:
        p = seg(t, T_POP, T_LAND)
        x, y = hop((345, F), (C_PILE, PILE_Y), p, 300)
        kw.update(mood="scared", arm="wave_l", rot=2 * math.pi * p)
        return x, y, kw, 1.0, None, None
    q = t - T_LAND
    sq = 1 - 0.3 * math.exp(-q * 6) * math.cos(q * 22)
    kw.update(mood="dizzy", arm="down")
    if t >= T_LOOKS:
        kw.update(mood="worried", look=(-1, 0))
    if t >= T_HUG[1]:
        kw.update(mood="scared" if t < T_HUG[1] + 0.35 else "sheepish", look=(-1, 0.2), arm="none")
        if t >= T_HUG2[0] + 0.2:
            kw["look"] = (1, 0.2)
        if t >= T_HUG2[1] + 0.7:
            kw["look"] = (0, 0)
        if t >= T_COLD:
            kw.update(mood="worried", look=(0, 0), shake=3)
        if t >= T_LOOKUP:
            kw.update(mood="scared", look=(0, -1), shake=3)
        return C_PILE, PILE_Y, kw, sq, None, "hug"
    return C_PILE, PILE_Y, kw, sq, None, None


def face_prints(c, t):
    """Pink jello footprints across Crumb's face (in his own coordinates)."""
    n = (t >= T_ONCR) + (t >= T_ONCR + L2)
    for (px, py, a) in [(-46, -226, -0.4), (-44, -66, 0.4)][:n]:
        c.save(); c.translate(px, py); c.rotate(a)
        for lw, col in ((15, INK), (8, PINK)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for d in (-16, 0, 16):
                c.move_to(0, 16); c.line_to(d, -14)
            c.stroke()
        c.restore()


def draw_crumb(c, t, front=False):
    x, y, kw, sq, cloth, arms = crumb_all(t)
    c.save()
    c.translate(x, y); c.scale(1 / S(sq) ** 0.5, S(sq)); c.translate(-x, -y)
    crumb_bitten(c, x, y, 1.0, **kw)
    c.save(); c.translate(x, y); c.rotate(kw.get("rot", 0.0)); c.translate(0, -20); c.rotate(kw.get("bow", 0.0)); c.translate(0, 20)
    face_prints(c, t); c.restore()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if arms == "cloth":
        hx, hy = cloth
        c.move_to(x + 66, y - 112 * sq); c.line_to(hx, hy); c.move_to(x - 70, y - 115 * sq); c.line_to(x - 100, y - 66 * sq); c.stroke()
        scarf_cloth(c, hx, hy, 130, 48, 0.12 * math.sin(t * 16) if t < T_RUN1[0] else 0.7, wet=0.3)
    if arms in ("pull", "reach"):
        h = heave(t)
        for dy, ey in ((-150, -165), (-95, -70)):
            c.move_to(x - 62, y + dy); c.line_to(MX + 100 + 26 * h if arms == "pull" else x - 150, F + ey)
        c.stroke()



# ---------------- Dill + Chip ----------------
def dill_all(t):
    """-> x, y, kw, sq, lie_k (0..1), side"""
    kw = dict(mood="proud", look=(-0.6, 0), arm="up")
    if t < T_HEAD:
        p = ease(seg(t, 4.9, 6.6))             # marches in to see what the noise is
        if p < 1:
            return lerp(1330, DI_X, p), F - (abs(math.sin(t * 11)) * 16 if p > 0 else 0), kw, 1.0, 0.0, 1
        kw["look"] = (-1, -0.2)
        if t > T_JB:
            kw.update(mood="shocked", look=(1, -0.6), arm="down")
        return DI_X, F, kw, 1.0, 0.0, 1
    if t < T_FALL1:
        sq = 1.0
        for h0 in (T_HEAD, T_HEAD + LAP):
            if h0 <= t < h0 + 0.3:
                sq = 1 - 0.22 * math.sin(math.pi * seg(t, h0, h0 + 0.3))
        kw = dict(mood="shocked", look=(math.cos(t * 14), math.sin(t * 14)), arm="flail")
        return DI_X, F, kw, sq, 0.0, 1
    if t < 12.0:
        k = ease(seg(t, T_FALL1, T_FALL1 + 0.35))
        return DI_X, F, dict(mood="shocked", look=(math.cos(t * 8), math.sin(t * 8)), arm="down"), 1.0, k, 1
    if t < T_HIT2:
        k = 1 - ease(seg(t, 12.0, 12.5))
        return DI_X, F, dict(mood="angry", look=(1, 0), arm="cross" if k < 0.1 else "down"), 1.0, k, 1
    if t < 16.4:
        p = seg(t, T_HIT2, T_HIT2 + 0.5)
        if p < 1:
            x, y = hop((DI_X, F), (DI_X, F), p, 170)
            return x, y, dict(mood="shocked", look=(0, 0), arm="flail", rot=2 * math.pi * p + 0.0), 1.0, 0.0, 1
        return DI_X, F, dict(mood="shocked", look=(math.cos(t * 8), math.sin(t * 8)), arm="down"), 1.0, min(1, (t - T_HIT2 - 0.5) / 0.15), 1
    if t < T_DGO[0]:
        k = 1 - ease(seg(t, 16.4, 16.9))
        kw = dict(mood="angry", look=(-1, 0), arm="cross" if k < 0.1 else "down")
        if T_RUN3[0] <= t < T_RUN3[0] + 1.3:
            kw = dict(mood="shocked", look=(-1, 0), arm="reach")       # not again!
        if t >= T_IN2 + 0.4:
            kw = dict(mood="smug", look=(-1, 0), arm="cross")          # serves them right
        return DI_X, F, kw, 1.0, k, 1
    if t < T_POP:
        p = ease(seg(t, *T_DGO))
        h = heave(t) if p >= 1 else 0.0
        kw = dict(mood="angry" if h > 0.3 else "frozen", look=(-1, 0), arm="point_l", rot=(0.14 + 0.2 * h) * p, shake=5 * h)
        return lerp(DI_X, 555, p) + 16 * h, F - (abs(math.sin(t * 16)) * 16 if 0 < p < 1 else 0), kw, 1.0, 0.0, 1
    if t < T_LAND - 0.15:
        p = seg(t, T_POP, T_LAND - 0.15)
        x, y = hop((565, F), (510, F), p, 170)
        return x, y, dict(mood="shocked", look=(-1, 0), arm="flail", rot=0.4 * p), 1.0, ease(p), 1
    kw = dict(mood="shocked", look=(-0.4, 0), arm="down")
    if t >= T_HUG[0]:
        kw = dict(mood="frozen", look=(-1, 0), arm="down")
    if t >= T_HUG2[1] + 0.4:
        kw = dict(mood="smug", look=(-1, 0), arm="down")
    if t >= T_COLD:
        kw = dict(mood="shocked", look=(-1, 0), arm="down", shake=2)
    return 510, F, kw, 1.0, 1.0, 1


def draw_dill26(c, t):
    x, y, kw, sq, k, side = dill_all(t)
    c.save()
    if k > 0.001:
        lie(c, x, y, k, side, 72)
        kw.pop("rot", None)
    if "rot" in kw and T_HIT2 <= t < T_HIT2 + 0.5:
        r = kw.pop("rot"); about(c, x, y, r, 150)
    draw_dill_full(c, t, x, y, kw, "stand", sq)
    c.restore()
    if T_DGO[1] <= t < T_POP:      # second arm, holding on to Crumb
        h = heave(t)
        c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x - 50, y - 120); c.line_to(335 + 92 + 26 * h, y - 92); c.stroke()


def chip_all(t):
    kw = dict(mood="happy", look=(-1, 0))
    x, y = CH_X, F
    if t < T_HEAD:
        kw = dict(mood="happy", look=(-1, 0), arms="up" if int(t * 3) % 2 else "down")
    elif t < T_FALL1 + 2:
        kw = dict(mood="eep", look=(-1, -0.6))
    elif t < T_SPOT:
        kw = dict(mood="shy", look=(-1, 0))
        if T_RUN1[0] - 0.2 <= t < 14.4 or T_OFFCR <= t < T_RIGHT + 0.5:
            kw = dict(mood="eep", look=(-1, 0), arms="cover")
    elif t < T_CHGO[0]:
        kw = dict(mood="eep" if t < T_IN2 + 1 else "shy", look=(-1, 0))
    elif t < T_POP:
        p = ease(seg(t, *T_CHGO))
        h = heave(t) if p >= 1 else 0.0
        kw = dict(mood="scared" if h > 0.2 else "shy", look=(-1, 0), arms="out", rot=(0.12 + 0.2 * h) * p)
        return lerp(CH_X, 722, p) + 16 * h, F, kw
    elif t < T_LAND + 0.1:
        p = seg(t, T_POP, T_LAND + 0.1)
        x, y = hop((735, F), (955, F), p, 260)
        return x, y, dict(mood="eep", look=(0, 0), arms="up", rot=2 * math.pi * p)
    else:
        x = 955
        kw = dict(mood="scared" if t < T_LOOKS else "shy", look=(-1, 0))
        if t >= T_HUG[1]:
            kw = dict(mood="happy", look=(-1, 0), blush=1.0, arms="cover" if t < T_HUG2[0] else "up", melt=0.22 * ease(seg(t, T_HUG[1], T_HUG2[1])))
        if t >= T_COLD:
            kw = dict(mood="shy", look=(-0.6, -1), melt=0.22 * (1 - ease(seg(t, T_COLD, T_COLD + 0.6))))
    return x, y, kw


# ---------------- effects ----------------
def foot(c, x, col, j):
    c.save(); c.translate(x, F + 17 + 5 * (j % 2))
    ellipse(c, 0, 0, 24, 8, col, lw=3)
    for d in (-12, 0, 12):
        ellipse(c, 24, d * 0.6, 12, 4.5, col, lw=2)
    c.restore()


def prints(c, t):
    mop = keyed([(11.6, 470.0), (12.9, 660.0)], t)[0] if t >= 11.6 else 0
    for i in range(5):                       # butter prints from lap 1
        x = 390 + 118 * i
        born = 5.2 + 0.35 * i
        if t >= born and not (t >= 11.6 and x < mop + 10):
            foot(c, x, BUT, i)
    for j, l in enumerate((0.0, L2)):        # pink jello prints, all over the clean shelf
        for i in range(4):
            x = 860 - 150 * i - 75 * j
            if t >= T_RUN1[0] + l + (900 - x) / 800:
                foot(c, x, PINK, i + j)


def slide_spray(c, t, t0, segs, home):
    if not (t0 <= t < t0 + 1.3):
        return
    rnd = random.Random(int(t0 * 10))
    for j in range(16):
        b = t0 + 0.9 * j / 16
        q = t - b
        if 0 <= q < 0.45:
            x0 = lerp(700, 330, seg(b, t0, t0 + 0.9))
            vx, vy = rnd.uniform(60, 320), -rnd.uniform(250, 560)
            ellipse(c, x0 + vx * q, F - 10 + vy * q + 1400 * q * q, 11, 9, BUT, lw=3)


def burst(c, t, t0, x, y, col, n=14, v0=500, seed=1, life=0.8, r=13):
    q = t - t0
    if not (0 <= q < life):
        return
    rnd = random.Random(seed)
    for j in range(n):
        a = -math.pi * rnd.uniform(0.02, 0.98); v = v0 * rnd.uniform(0.5, 1.2)
        ellipse(c, x + math.cos(a) * v * q, min(F - 5, y + math.sin(a) * v * q + 1100 * q * q), r * rnd.uniform(0.6, 1.2), r * 0.85, col, lw=3)


def milk_puddle(c, t):
    if t < T_POP:
        return
    p = ease_out(seg(t, T_POP, T_POP + 0.6))
    ellipse(c, MX + 140 * p, F + 10, 30 + 180 * p, 12, WHITE, lw=5)


def dizzy(c, t, x, y, n=3):
    for j in range(n):
        a = t * 5 + j * 2 * math.pi / n
        star(c, x + 70 * math.cos(a), y + 18 * math.sin(a), 18, a, GOLD)


def breath(c, t, x, y, ph, s=1.0):
    if t < T_COLD:
        return
    q = ((t - T_COLD) * 0.75 + ph) % 1.0
    if (t - T_COLD) * 0.75 + ph < 1 and ph > 0.5 and q > 0.99:
        return
    a = math.sin(math.pi * q) * min(1, (t - T_COLD) * 2)
    for dx, dy, r in ((0, 0, 24), (24, -8, 30), (52, 0, 22), (28, 12, 22)):
        c.arc(x + (dx + 46 * q) * s, y - 50 * q + dy * s, S(r * s * (0.5 + 0.7 * q)), 0, 2 * math.pi)
        c.set_source_rgba(0.93, 0.98, 1, 0.75 * a); c.fill()


def vent_ice(c, t):
    """Thick ice crackling shut over the vent."""
    p = seg(t, *T_ICE)
    if p <= 0:
        return
    rnd = random.Random(26)
    # icicle beard under the slab
    for i in range(11):
        x = VENT_X - 235 + 47 * i
        ln = (70 + 70 * rnd.random()) * ease(seg(p, 0.35 + 0.03 * i, 0.75 + 0.02 * i))
        if ln > 3:
            c.move_to(x - 22, 120); c.line_to(x + 22, 120); c.line_to(x + 2, 140 + ln); c.close_path()
            c.set_source_rgb(*hexc("#BFE3FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            c.move_to(x - 8, 130); c.line_to(x - 2, 130 + ln * 0.6); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(4); c.stroke()
    # two slabs of ice grind in from the sides and meet in the middle
    g0 = min(1.0, (int(p * 7) + back_out(seg(p * 7 % 1, 0, 0.45))) / 6.6)     # in jerks
    reach = 262 * g0
    for sd in (-1, 1):
        rr = random.Random(5 + sd)
        x0 = VENT_X + sd * 262
        xi = x0 - sd * reach
        top = [(x0 + sd * 34, 40), (x0 + sd * 12, -12)]
        n = 5
        for j in range(1, n):
            top.append((lerp(x0, xi, j / n), -30 + rr.uniform(-16, 14)))
        edge = [(xi, -26)] + [(xi + (26 if j % 2 else -10) * (1 if g0 < 0.99 else 0.55), -26 + 33 * j) for j in range(1, 5)] + [(xi, 148)]
        bot = [(lerp(xi, x0, j / n), 140 + rr.uniform(-12, 20)) for j in range(1, n)] + [(x0 + sd * 14, 118)]
        pts = top + edge + bot
        c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.close_path()
        gr = cairo.LinearGradient(0, -40, 0, 150)
        gr.add_color_stop_rgba(0, 0.93, 0.98, 1, 0.97); gr.add_color_stop_rgba(0.35, 0.72, 0.89, 1, 0.9); gr.add_color_stop_rgba(1, 0.45, 0.72, 0.95, 0.93)
        c.set_source(gr); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.save(); c.clip()
        for j in range(7):                  # facets and shine
            fx = x0 - sd * (20 + 40 * j); fy = rr.uniform(0, 70)
            c.move_to(fx - 26, fy + 34); c.line_to(fx + 8, fy - 12); c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(9 if j % 2 else 5); c.stroke()
            c.move_to(fx, fy + 70); c.line_to(fx + 30, fy + 34); c.set_source_rgba(0.25, 0.5, 0.8, 0.5); c.set_line_width(5); c.stroke()
        c.restore()
    if p >= 1:
        g = 0.5 + 0.5 * math.sin((t - T_ICE[1]) * 7)
        gr = cairo.RadialGradient(VENT_X, 60, 10, VENT_X, 60, 420)
        gr.add_color_stop_rgba(0, 0.55, 0.85, 1, 0.4 * g); gr.add_color_stop_rgba(1, 0.55, 0.85, 1, 0)
        c.rectangle(VENT_X - 450, -400, 900, 900); c.set_source(gr); c.fill()
        for j, (dx, dy) in enumerate(((-150, 20), (40, 85), (170, 30))):
            k = 34 * abs(math.sin((t - T_ICE[1]) * 4 + j * 2))
            c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(VENT_X + dx - k, dy); c.line_to(VENT_X + dx + k, dy); c.move_to(VENT_X + dx, dy - k); c.line_to(VENT_X + dx, dy + k); c.stroke()


def miss_icon(c):
    """Crumb's thought: Peep riding on his head."""
    c.save(); c.translate(0, -8); c.scale(0.34, 0.34)
    crumb_bitten(c, 0, 190, 1.0, mood="sheepish", look=(0, -0.5), arm="down")
    c.save(); c.translate(0, -84); c.scale(0.8, 0.8); fat_peep(c, 0, 0, 1.3, mood="proud", wings="down"); c.restore()
    heart(c, 150, -120, 2.6, 1.0); heart(c, -150, -60, 1.9, 1.0)
    c.restore()


# ---------------- camera ----------------
KEYS = [(0.0, 580, 1215, 1.72), (2.8, 580, 1215, 1.72), (3.1, 575, 1235, 1.8), (4.1, 575, 1235, 1.8),
        (4.5, 560, 1140, 1.35), (5.5, 480, 1140, 1.35), (5.9, 480, 1130, 1.3), (6.8, 640, 1080, 1.15), (7.6, 720, 1080, 1.3),
        (9.3, 740, 1080, 1.35), (10.1, 830, 1110, 1.4), (11.1, 830, 1110, 1.4),
        (11.8, 590, 1180, 1.45), (12.8, 620, 1150, 1.3), (13.6, 600, 1150, 1.25), (14.4, 560, 1160, 1.5), (15.6, 570, 1160, 1.5),
        (16.2, 600, 1140, 1.65), (17.7, 600, 1140, 1.65), (18.2, 700, 1170, 1.35), (18.6, 700, 1170, 1.35),
        (19.4, 390, 1130, 1.25), (20.6, 330, 1140, 1.35), (20.9, 190, 1260, 1.9), (21.7, 190, 1260, 1.9), (22.4, 330, 1150, 1.4),
        (24.0, 340, 1150, 1.35), (25.0, 385, 1120, 1.06), (27.2, 390, 1130, 1.09), (27.4, 430, 1110, 1.1), (28.1, 660, 1130, 1.3),
        (29.0, 665, 1160, 1.45), (30.7, 665, 1170, 1.65), (31.2, 665, 1170, 1.65), (31.8, 40, 1110, 1.9), (33.2, 40, 1110, 1.9),
        (33.7, 690, 1150, 1.4), (34.7, 690, 1140, 1.4), (35.4, 560, 420, 1.35), (36.8, 560, 330, 1.45), (END_T, 560, 270, 1.75)]


def camera(t):
    cx, cy, z = keyed(KEYS, t)
    shakes = [(T_FALL1 + 0.3, 10, 0.3), (T_HIT2, 12, 0.3), (T_HIT2 + 0.6, 10, 0.3), (T_IN, 8, 0.25), (T_IN2, 14, 0.35),
              (T_POP, 22, 0.4), (T_LAND, 20, 0.4), (T_JB, 5, 0.2), (T_JB + LAP, 5, 0.2), (T_ICE[1], 14, 0.3)]
    for (t0, q0, d) in shakes:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    if T_ICE[0] <= t < T_ICE[1]:
        cx += random.uniform(-4, 4); cy += random.uniform(-4, 4)
    h = heave(t)
    if h > 0.5:
        cx += random.uniform(-5, 5) * h; cy += random.uniform(-5, 5) * h
    return cx, cy, z


# ---------------- the scene ----------------
BOUNCES = [T_JB, T_JB + LAP] + [x for x in TRAMP] + [x + LAP for x in TRAMP if x + LAP < 13]


def jello_wob(t):
    w = 0.0
    for b in BOUNCES:
        if b <= t < b + 1.0:
            w += 1.5 * math.exp(-(t - b) * 5) * math.cos((t - b) * 24)
    return max(-2.5, min(2.5, w))


def draw_duck(c, t):
    gaze, tilt = 0.0, 0.0
    if t < 10.6:
        sq = 1.0
        for b in (T_BOOP, T_BOOP + LAP):
            if b - 0.05 <= t < b + 0.35:
                sq = 1 - 0.16 * math.sin(math.pi * seg(t, b - 0.05, b + 0.35))
        c.save(); c.translate(DUCK0, F); c.scale(1 / sq ** 0.5, sq); c.translate(-DUCK0, -F)
        clean_duck(c, DUCK0, F, tilt=0.0, gaze=0.8, s=DUCK_S)
        c.restore()
        return
    top = F - C_H - 30 * max(0, carton_bulge(t)) * 0.5 + 6
    c.save()
    if T_NOD[0] <= t < T_NOD[1]:             # the Duck's one motion: a tiny nod
        n = math.sin(math.pi * seg(t, *T_NOD)) ** 1.0
        c.translate(DUCK_C, top); c.scale(1 + 0.03 * n, 1 - 0.14 * n); c.translate(-DUCK_C, -top)
        tilt = 0.13 * n
    clean_duck(c, DUCK_C, top, tilt=0.12 + tilt, gaze=1.2, s=DUCK_S)
    c.restore()


def scene(c, t):
    L = DIM
    fridge26(c, L)
    frost(c, t, 1.0)
    ceiling(c, L)
    ceiling_vent(c, L)
    butter_rink(c, 1.0)
    splats(c, 30.0)
    mist(c, t, 0.35 * (1 - seg(t, T_ICE[0], T_ICE[0] + 1.2)))
    ellipse(c, 920, TOP + 2, 200, 12, (0.72, 0.88, 1.0), lw=3)
    prints(c, t)
    milk_puddle(c, t)

    b = carton_bulge(t)
    carton_back(c, b)
    rumps(c, t)
    # divers go in behind the carton's front
    if T_RUN3[1] <= t < T_IN:
        draw_peep(c, t)
    if T_RUN3[1] + L3 <= t < T_IN2:
        draw_squeak(c, t)
    if t >= 10.6:
        draw_duck(c, t)
    carton_front(c, b, 3 * math.sin(t * 40) * heave(t))
    if t < 10.6:
        draw_duck(c, t)

    jello(c, JX, F, jello_wob(t))
    if t < 11.5:
        scarf_flat(c, 470, F + 2)
    if T_IN2 + 0.1 <= t:
        scarf_flat(c, CRM + (0 if t < T_POP else 0), F + 6)

    chx, chy, chkw = chip_all(t)
    if t < T_CHGO[0] or t >= T_POP:
        draw_chip(c, t, chx, chy, chkw, 1.0)
    draw_dill26(c, t)
    if T_CHGO[0] <= t < T_POP:
        draw_chip(c, t, chx, chy, chkw, 1.0)

    draw_crumb(c, t)
    if not (T_RUN3[1] + L3 <= t < T_IN2):
        draw_squeak(c, t)
    if not (T_RUN3[1] <= t < T_IN):
        draw_peep(c, t)

    # --- effects ---
    slide_spray(c, t, T_SLIDE[0], None, None); slide_spray(c, t, T_SLIDE[0] + LAP, None, None)
    for i, x in enumerate(BOUNCES):
        burst(c, t, x, JX, JT, PINK, 6, 420, 60 + i, 0.6, 10)
    burst(c, t, T_POP, MX + 40, F - 110, WHITE, 34, 1000, 26, 1.1, 17)
    burst(c, t, T_IN, MX + 20, F - 110, WHITE, 10, 520, 27, 0.7, 12)
    burst(c, t, T_IN2, MX + 20, F - 110, WHITE, 14, 620, 28, 0.7, 13)
    if T_FALL1 + 0.3 <= t < 12.0:
        dizzy(c, t, DI_X + 260, F - 190)
    if T_HIT2 + 0.6 <= t < 16.4:
        dizzy(c, t, DI_X + 260, F - 190)
    if T_LAND + 0.1 <= t < T_LOOKS:
        dizzy(c, t, C_PILE, PILE_Y - 320)
    if T_SAD[0] + 0.5 <= t < T_SAD[1]:
        q = ((t - T_SAD[0]) % 0.9) / 0.9
        drop(c, CRM - 30, F - 125 + 70 * q, 1.1)
    for i in range(7):                       # hug hearts
        h0 = T_HUG[1] + 0.1 + 0.3 * i
        q = seg(t, h0, h0 + 1.3)
        if 0 < q < 1:
            heart(c, C_PILE + [-130, 120, -20, 170, -180, 60, -80][i] + 14 * math.sin(q * 8), PILE_Y - 300 - 190 * q, 2.0 + 0.4 * (i % 3), 1 - q ** 3)
    if T_COLD <= t:
        breath(c, t, P_PILE + 70, PILE_Y - 90, 0.0); breath(c, t, C_PILE + 10, PILE_Y - 115, 0.35)
        breath(c, t, S_PILE - 30, PILE_Y - 140, 0.15); breath(c, t, 810, F - 70, 0.25, 1.2)
        breath(c, t, 960, F - 60, 0.1)
    vent_ice(c, t)

    drawer_front(c)
    c.rectangle(-700, -800, W + 1400, H + 1400); c.set_source_rgba(0.05, 0.08, 0.2, 0.22 * (1 - L)); c.fill()
    if t >= T_COLD:
        c.rectangle(-700, -800, W + 1400, H + 1400); c.set_source_rgba(0.35, 0.65, 1.0, 0.13 * seg(t, T_COLD, T_COLD + 1)); c.fill()

    # --- Crumb's thought bubble ---
    if T_SAD[0] + 0.35 <= t < T_SAD[1] - 0.1:
        k = back_out(seg(t, T_SAD[0] + 0.35, T_SAD[0] + 0.65)) * (1 - ease(seg(t, T_SAD[1] - 0.3, T_SAD[1] - 0.1)))
        if k > 0.02:
            bubble(c, CRM + 85, F - 500, 1.05 * k, miss_icon)

    words(c, t)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("flap flap!", PE0 + 10, F - 375, 44, YEL, 0.05, 0.85, -0.08)
    w("flap flap!", SQ0 - 10, F - 345, 44, WHITE, 0.5, 0.85, 0.08)
    w("hop!", PE0, F - 400, 50, YEL, 1.05, 0.4, -0.08)
    w("hop!", SQ0, F - 400, 50, WHITE, 1.5, 0.4, 0.08)
    w("twirl!", PE0, F - 380, 50, YEL, 1.85, 0.5, -0.08)
    w("twirl!", SQ0, F - 380, 50, WHITE, 2.3, 0.5, 0.08)
    w("!!!", PE0 + 5, F - 320, 64, GOLD, T_STARS[0], 1.1, -0.06)
    w("!!!", SQ0 - 5, F - 320, 64, GOLD, T_STARS[0] + 0.45, 0.7, 0.06)
    for j, l in enumerate((0.0, LAP)):
        col = YEL if j == 0 else WHITE
        w("WHEEE!", 640 + 70 * j, F - 600 + 110 * j, 78, col, T_SLIDE[0] + l, 0.75, -0.08 if j == 0 else 0.08)
        w("boop!", DUCK0 + 60, F - 690, 56, col, T_BOOP + l - 0.05, 0.4, 0.1)
        w("BOING!", JX - 110, F - 420, 72, col, T_JB + l, 0.45, 0.08)
        w("whirrr!", DI_X - 130, F - 640, 60, col, T_HEAD + l + 0.1, 0.7, -0.08)
    w("OOF!", DI_X + 60, F - 290, 80, WHITE, T_FALL1 + 0.3, 0.7, -0.06)
    for i, x in enumerate(TRAMP[1:]):
        if x < 11.7:
            w("boing!", JX - 190 + (150 if i % 2 else 0), F - 590 - 60 * (i % 2), 54, YEL if i % 2 else WHITE, x, 0.4, 0.1 if i % 2 else -0.1)
    w("wipe wipe", 480, F - 390, 48, WHITE, 11.75, 1.0, -0.05)
    w("OOF!", DI_X + 30, F - 400, 90, WHITE, T_HIT2, 0.6, 0.08)
    w("...", CRM, F - 350, 70, WHITE, 14.0, 0.5)
    w("boop!", CRM - 90, F - 500, 56, YEL, T_ONCR, 0.35, -0.1)
    w("boop!", CRM + 70, F - 480, 56, WHITE, T_ONCR + L2, 0.4, 0.1)
    w("sigh", CRM - 150, F - 300, 46, ICY, T_SAD[0] + 0.2, 1.2, -0.05)
    w("!", 940, F - 330, 90, RED, T_SPOT + 0.05, 0.4)
    w("SHLOOP!", MX + 190, F - 400, 80, YEL, T_IN, 0.6, -0.06)
    w("SQUISH!", MX + 175, F - 400, 76, WHITE, T_IN2, 0.42, 0.06)
    for i in range(3):
        w("mmf!", MX + (230 if i % 2 else 130), F - 320 - 40 * (i % 2), 50, YEL if i % 2 == 0 else WHITE, T_IN2 + 0.75 + 0.42 * i, 0.38, 0.1 if i % 2 else -0.1)
    w("!!", 335, F - 360, 90, RED, T_CRUMBGO[1], 0.6)
    w("hnng!", 340, F - 400, 56, WHITE, HEAVES[0] + 0.1, 0.7, -0.05)
    w("HNNNG!", 450, F - 470, 76, WHITE, HEAVES[1] + 0.1, 0.8, 0.04)
    w("HNNNNNG!!", 500, F - 520, 96, RED, HEAVES[2] + 0.1, T_POP - HEAVES[2] - 0.15, -0.04)
    w("POP!", 400, F - 560, 200, GOLD, T_POP, 0.65, -0.08)
    w("THUD!", 640, F - 560, 96, WHITE, T_LAND, 0.5, 0.06)
    w("peep!", P_PILE - 20, PILE_Y - 340, 56, YEL, T_HUG[0], 0.7, -0.08)
    w("awww", C_PILE, PILE_Y - 390, 70, hexc("#FFC9DE"), T_HUG2[1] + 0.1, 1.1, 0.03)
    w("squeak.", DUCK_C + 150, F - 630, 60, YEL, T_NOD[0] + 0.25, 0.9, 0.06)
    w("brrrr", C_PILE, PILE_Y - 360, 66, ICY, T_COLD + 0.15, 0.9, -0.04)
    w("krrk!", VENT_X - 230, 330, 70, ICY, T_ICE[0] + 0.15, 0.45, -0.1)
    w("KRRRK!", VENT_X + 180, 380, 84, ICY, T_ICE[0] + 0.75, 0.5, 0.1)
    w("KRUNCH!", VENT_X, 420, 110, WHITE, T_ICE[1] - 0.2, 0.8, -0.04)


def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    cx, cy, Z = camera(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    scene(c, t)
    c.restore()
    if T_POP <= t < T_POP + 0.1:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.14); c.fill()
    if t >= END_T - 0.45:
        iris(c, W / 2 + (VENT_X - cx) * Z, H / 2 + (60 - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.45, END_T))))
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
