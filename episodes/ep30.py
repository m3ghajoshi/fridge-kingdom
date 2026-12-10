"""FRIDGE KINGDOM — Episode 30: "Grandma's Letters". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open): the first frame is mid-action (the Ice King mid-sob); the title shows as a banner
across the top for the first 2s.

Straight on from Ep 29: the Ice King, stuck upside down in the vent, scrunches up and sobs; a big icicle tear falls
and shatters on the top shelf (tink!). Grandma Gherkin raps her cane (ahem!), reaches into her shawl and pulls out a
bundle of lettuce letters tied with string, scratched with frost pictures. The King's eyes go round. Close-up of one
letter: a jar, a crown, a heart. Flashback (sepia): long ago, young Grandma, bobbing in the brine of the closed Jar,
taps her cane on the lid (tok tok); far above, in the air duct, a young, small Ice King taps back on the vent grille
(tik tik). The Duck (no crown yet) sits on the Jar lid and turns its head. A lettuce letter flutters down through the
grille. Years pass in four quick beats: Grandma gets older, her bun goes white and her spectacles appear; the King
grows until he barely fits the duct; the pile of letters grows. Back now: Grandma raps three times; the five Jar
pickles run up and make a pyramid; she climbs it, springs, and BONKs the King on the nose with her cane. He stops
crying, stunned. She falls; his giant hand catches her and lifts her to his face; she pats his nose (pat pat). He
sniffles and smiles; the pickles go "awww" (and frost creeps up her shawl: brrr). Then the King looks down the
fridge, points a frosty finger at Squeak, peeping over the jello... and then at himself. Squeak is HIS. GASP. DUN DUN.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill, duck,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid, PICKLE_STYLES, LAVENDER, OLIVE, OLIVE_D, CANE
from ep8 import heart
from ep9 import fat_peep, crumb_bitten, GRAN_HEAD
from ep10 import VENT_X
from ep12 import word, hop
from ep14 import clean_duck
from ep16 import keyed
from ep19 import frost_shell, icicle
from ep21 import JX
from ep22 import squeak_duck, SQ_S
from ep23 import draw_chip
from ep25 import sepia
import ep26
import ep27
from ep27 import finger, flake, KING_B, KING_D
import ep28
import ep29
from ep29 import king_crown, KING_M, HOLE_Y, KS, GLOW

DUR = 40.0
END_T = 38.5
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
PINK = hexc("#FF8FAB")
GSC = 1.35                # Grandma's usual scale
GSC_P = 1.0               # ... on the King's palm (she's tiny next to him)
PK = 1.2                  # Jar pickle scale in the pyramid
CK = 1.22
D0 = 400.0                # how far the King's head hangs below the hole (as at the end of Ep 29)

# ---------------- places ----------------
GR_HOME = 250
GR_STEP = 300
DI_W = 600                             # the Dill statue (Duck on top)
STATUE_TOP = F - 420
HIDE_C, HIDE_CH = 225, 365             # Crumb (+Peep) and Chip inside the see-through ice block
BLOCK_K = 0.8
SQ_X = JX                              # Squeak, peeping over the jello
NOSE = (VENT_X, HOLE_Y + KS * (D0 - 222))
PYR_X = [110, 200, 290, 155, 245]      # pyramid slots: 3 at the bottom, 2 on top
PYR_K = [4, 2, 0, 1, 3]                # which pickle stands in each slot
PALM_CATCH = (370, 560)
PALM_PAT = (440, 372)

# ---------------- timing ----------------
T_TEAR = (1.45, 2.3)
T_SHATTER = 2.3
T_SNIFF = 3.0
T_AHEM = (4.15, 4.4)
T_STEP = (4.8, 5.6)
T_PULL = (5.8, 6.6)
T_FAN = (7.2, 7.7)
T_ZOOM = (8.0, 8.6)
T_RIP1 = 9.75
FB0 = 10.0
FB_TOK1 = [10.7, 10.95]
FB_TIK1 = [11.6, 11.85]
FB_DUCK = 12.05
FB_TOK2 = [12.35, 12.5, 12.65]
FB_TIK2 = [12.95, 13.1, 13.25]
FB_LETTER = (13.85, 15.2)
MB = [15.7, 16.7, 17.7, 18.7]           # "years pass" beats
T_RIP2 = 19.75
T_BACK = 20.0
T_SUMMON = [20.3, 20.5, 20.7]
T_RUN = (20.6, 21.6)
T_TOPROW = (21.6, 22.0)
T_CLIMB = [(22.0, 22.3), (22.3, 22.6)]
T_SPRING = 22.75
T_BONK = 23.2
T_CATCH = 23.7
T_LIFT = (24.0, 25.0)
T_BLINKS = [25.3, 25.7]
T_PATS = [26.2, 26.6, 27.0, 27.4]
T_SMILE = 27.9
T_AWW = 28.5
T_FROST = 29.3
T_BRRR = 29.9
T_LOOK = 31.0
T_POINT = (31.2, 31.75)
T_SQ = 31.9
T_STING = 32.4
T_SELF = (33.5, 34.05)
T_NOD = (34.4, 35.1)
T_GASP = 35.6
T_PUSH = 36.6
DUNS = (37.5, 37.95)


def in_fb(t):
    return FB0 <= t < T_BACK


# ---------------- banner (variant B) ----------------
def banner(c, t):
    if t >= 2.3:
        return
    c.save(); c.translate(0, -260 * ease(seg(t, 2.0, 2.3)))
    rrect(c, 40, 34, W - 80, 176, 40); c.set_source_rgba(*hexc("#1C2541"), 0.88); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    text(c, "FRIDGE KINGDOM", W / 2 + 30, 112, 66, GOLD, olw=10)
    crown(c, 150, 120, 0.7, -0.2)
    text(c, "Ep. 30:  Grandma's Letters", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ---------------- Grandma (with age: 0 = young, 1 = now) ----------------
def gran30(c, x, y, age=1.0, look=(-1, 0), cane="down", cane_ang=0.0, step=0.0, mood="stern", held=None, frosty=0.0):
    """Grandma Gherkin, as in ep6.grandma, plus an age (young: fresh green, straight, no wrinkles or spectacles,
    pale-green bun) and extra poses. cane: down/up/drum/aim (aim: pointing along cane_ang, 0 = straight up,
    + = clockwise). held(c) draws something in her free (right) hand, which is raised."""
    c.save(); c.translate(x, y)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = math.sin(step * 2 * math.pi)
    c.set_source_rgb(*INK); c.set_line_width(6)
    c.move_to(-9, -10); c.line_to(-11 - 5 * sw, 0); c.move_to(9, -10); c.line_to(11 + 5 * sw, 0); c.stroke()
    ellipse(c, -15 - 5 * sw, -2, 9, 5, INK, stroke=False); ellipse(c, 15 + 5 * sw, -2, 9, 5, INK, stroke=False)
    c.translate(0, -10); c.rotate(-0.22 * age); c.translate(0, 10)
    cy = -66
    body = tuple(lerp(a, b, age) for a, b in zip(hexc("#94C045"), OLIVE))
    if cane == "down":
        cx0, cy0, cx1, cy1 = -34, cy + 18, -44, 10
    elif cane == "up":
        cx0, cy0, cx1, cy1 = -16, cy - 40, -40, cy - 175
    elif cane == "drum":
        cx0, cy0, cx1, cy1 = -20, cy - 30, -10, cy - 150
    else:   # aim
        cx0, cy0 = -16, cy - 30
        cx1, cy1 = cx0 + 175 * math.sin(cane_ang), cy0 - 175 * math.cos(cane_ang)
    c.set_source_rgb(*INK); c.set_line_width(12); c.move_to(cx0, cy0); c.line_to(cx1, cy1); c.stroke()
    c.set_source_rgb(*CANE); c.set_line_width(7); c.move_to(cx0, cy0); c.line_to(cx1, cy1); c.stroke()
    ang = math.atan2(cy0 - cy1, cx0 - cx1)
    if cane == "aim":                  # the hook is at the far end when she swings it
        hx, hy, ang = cx1, cy1, ang + math.pi
    else:
        hx, hy = cx0, cy0
    c.save(); c.translate(hx, hy); c.rotate(ang)
    c.set_source_rgb(*INK); c.set_line_width(12); c.arc(12, 0, 12, math.pi, 2 * math.pi * 0.999); c.stroke()
    c.set_source_rgb(*CANE); c.set_line_width(7); c.arc(12, 0, 12, math.pi, 2 * math.pi * 0.999); c.stroke()
    c.restore()
    # body
    ellipse(c, 0, cy, 28, 56, body, lw=5)
    if age > 0.3:
        c.set_source_rgba(*OLIVE_D, min(1, (age - 0.3) / 0.5)); c.set_line_width(3)
        for wy in (-14, 2, 18):
            c.move_to(-14, cy + wy + 20); c.curve_to(-6, cy + wy + 16, 4, cy + wy + 24, 14, cy + wy + 19); c.stroke()
    # shawl (young: a little pink bow instead)
    if age > 0.2:
        c.move_to(-30, cy - 14); c.curve_to(-10, cy + 4, 10, cy + 4, 30, cy - 14); c.line_to(4, cy + 34); c.close_path()
        c.set_source_rgb(*LAVENDER); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        for i in range(4):
            ellipse(c, -16 + i * 11, cy + 2 + i * 7, 3, 3, (1, 1, 1), stroke=False)
        if frosty > 0.01:
            for i, (fx, fy, r) in enumerate([(-22, -8, 9), (-8, 4, 7), (8, 10, 8), (20, -6, 7), (-2, 22, 6)]):
                if frosty > i / 5:
                    ellipse(c, fx, cy + fy, r, r * 0.8, (0.93, 0.98, 1), lw=2)
    else:
        for sd in (-1, 1):
            c.move_to(0, cy - 2); c.line_to(16 * sd, cy - 12); c.line_to(16 * sd, cy + 8); c.close_path()
            c.set_source_rgb(*PINK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        ellipse(c, 0, cy - 2, 5, 5, PINK, lw=3)
    # face
    ey = cy - 24
    lx, ly = look
    for ex in (-11, 11):
        if mood in ("closed", "happy"):
            c.set_source_rgb(*INK); c.set_line_width(3)
            if mood == "happy":
                c.new_path(); c.arc(ex, ey + 3, 6, math.pi * 1.1, math.pi * 1.9); c.stroke()
            else:
                c.move_to(ex - 6, ey + 1); c.line_to(ex + 6, ey + 1); c.stroke()
        else:
            big = 1.25 if mood == "shock" else 1.0
            ellipse(c, ex, ey, 7 * big, 7 * big, (1, 1, 1), lw=2.5)
            ellipse(c, ex + lx * 3, ey + ly * 3, 3, 3, INK, stroke=False)
        if age > 0.45:
            c.save(); c.translate(ex, ey); c.scale(11, 11); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*hexc("#C9A227"), min(1, (age - 0.45) / 0.3)); c.set_line_width(3); c.stroke()
    if age > 0.45:
        c.set_source_rgba(*hexc("#C9A227"), min(1, (age - 0.45) / 0.3)); c.set_line_width(3); c.move_to(-1, ey); c.line_to(1, ey); c.stroke()
    brow = tuple(lerp(a, 1.0, min(1, age * 1.3)) for a in hexc("#3E5F1E"))
    c.set_source_rgb(*brow); c.set_line_width(lerp(3, 4, age))
    if mood == "angry":
        c.move_to(-22, ey - 20); c.line_to(-4, ey - 12); c.move_to(22, ey - 20); c.line_to(4, ey - 12)
    elif mood in ("soft", "happy", "young"):
        c.move_to(-20, ey - 13); c.line_to(-5, ey - 18); c.move_to(20, ey - 13); c.line_to(5, ey - 18)
    else:
        c.move_to(-22, ey - 14); c.line_to(-4, ey - 16); c.move_to(22, ey - 14); c.line_to(4, ey - 16)
    c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(3)
    if mood in ("soft", "happy", "young"):
        c.move_to(-8, ey + 18); c.curve_to(-3, ey + 23, 3, ey + 23, 8, ey + 18); c.stroke()      # smile
        if mood == "young":
            ellipse(c, -17, ey + 12, 5, 3, PINK, stroke=False); ellipse(c, 17, ey + 12, 5, 3, PINK, stroke=False)
    elif mood == "shock":
        ellipse(c, 0, ey + 20, 4, 5, hexc("#7A1F2B"), lw=2.5)
    else:
        c.move_to(-8, ey + 22); c.curve_to(-3, ey + 18, 3, ey + 18, 8, ey + 22); c.stroke()
    # garlic-clove bun (young: smaller, pale green)
    bk = lerp(0.8, 1.0, age)
    bun = tuple(lerp(a, b, min(1, age * 1.2)) for a, b in zip(hexc("#D8F5A2"), hexc("#F8F9FA")))
    c.save(); c.translate(0, cy - 52); c.scale(bk, bk); c.translate(0, -(cy - 52))
    c.move_to(0, cy - 56 - 30); c.curve_to(14, cy - 70, 18, cy - 56, 0, cy - 52)
    c.curve_to(-18, cy - 56, -14, cy - 70, 0, cy - 86)
    c.set_source_rgb(*bun); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.5); c.stroke()
    c.set_source_rgb(*hexc("#DEE2E6")); c.set_line_width(2); c.move_to(0, cy - 82); c.line_to(0, cy - 56); c.stroke()
    c.restore()
    # arm holding the cane
    c.set_source_rgb(*INK); c.set_line_width(5)
    c.move_to(-20, cy + 2); c.line_to(cx0 + (2 if cane == "down" else 0), cy0 + (2 if cane == "down" else 8)); c.stroke()
    if held is not None:
        c.move_to(20, cy); c.line_to(34, cy - 70); c.stroke()
        c.save(); c.translate(34, cy - 74); held(c); c.restore()
    c.restore()


def cane_tip(x, y, sc, ang):
    """Screen position of the hook end of Grandma's cane in 'aim' pose (approx.)."""
    lx = -16 + 175 * math.sin(ang)
    ly = -66 - 30 - 175 * math.cos(ang)
    a = -0.22
    rx = lx * math.cos(a) - (ly + 10) * math.sin(a)
    ry = lx * math.sin(a) + (ly + 10) * math.cos(a) - 10
    return x + sc * rx, y + sc * ry


# ---------------- lettuce letters ----------------
def letter(c, x, y, s, rot, art=1):
    """A lettuce-leaf letter with frost-scratched pictures. art 1: jar -> crown, heart."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(S(s), S(s))
    c.move_to(-80, -55)
    for i in range(9):
        c.line_to(-80 + 160 * i / 8, -55 - (8 if i % 2 else 0))
    for i in range(7):
        c.line_to(80 + (8 if i % 2 else 0), -55 + 110 * i / 6)
    for i in range(9):
        c.line_to(80 - 160 * i / 8, 55 + (8 if i % 2 else 0))
    for i in range(7):
        c.line_to(-80 - (8 if i % 2 else 0), 55 - 110 * i / 6)
    c.close_path()
    c.set_source_rgb(*hexc("#B2F2BB")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*hexc("#8CE99A")); c.set_line_width(4)
    c.move_to(-70, 40); c.line_to(70, -40); c.stroke()
    if art:
        col = (0.97, 1, 1)
        c.set_source_rgb(*col); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        # a jar with a little pickle
        rrect(c, -64, -14, 34, 48, 8); c.stroke()
        c.move_to(-66, -18); c.line_to(-28, -18); c.stroke()
        c.move_to(-47, 26); c.line_to(-47, 2); c.stroke()
        # tap lines
        for k in range(3):
            c.move_to(-22 + 10 * k, -26 - 4 * k); c.line_to(-16 + 10 * k, -32 - 4 * k); c.stroke()
        # a crown with an icicle
        c.move_to(24, -10); c.line_to(28, -34); c.line_to(38, -20); c.line_to(48, -38); c.line_to(58, -20); c.line_to(66, -34); c.line_to(68, -10); c.close_path(); c.stroke()
        c.move_to(46, -10); c.line_to(46, 6); c.stroke()
        # heart between them
        c.save(); c.translate(6, 22); c.scale(0.9, 0.9)
        c.move_to(0, 14); c.curve_to(-22, 0, -14, -16, 0, -6); c.curve_to(14, -16, 22, 0, 0, 14); c.close_path()
        c.set_source_rgb(*hexc("#FFC9C9")); c.fill_preserve(); c.set_source_rgb(*col); c.stroke(); c.restore()
    c.restore()


def bundle(c, s=1.0, fan=0.0):
    """A bundle of letters tied with string; fan 0..1 spreads them out."""
    c.save(); c.scale(s, s)
    for k in range(5):
        a = (k - 2) * 0.32 * fan + (k - 2) * 0.03
        dy = -abs(k - 2) * 6 * fan
        letter(c, 0 + (k - 2) * 3 * (1 - fan), dy - k * 4 * (1 - fan), 0.55, a, art=(k == 4))
    if fan < 0.3:
        c.set_source_rgb(*hexc("#C2410C")); c.set_line_width(5)
        c.move_to(-50, -10); c.line_to(50, -10); c.move_to(0, -48); c.line_to(0, 30); c.stroke()
        ellipse(c, 0, -10, 9, 7, hexc("#C2410C"), lw=3)
    c.restore()


# ---------------- the Ice King, upside down in the vent ----------------
def king_face30(t):
    f = dict(look=(0.0, 0.0), slit=0.0, squeeze=0.0, mouth=0.0, puff=0.0, glow=0.0, brow=0.0, wob=0.0, tear=0.0, blink=0.0,
             smile=0.0, oh=0.0)
    if t < T_SNIFF + 0.5:                       # sobbing
        f.update(squeeze=1.0, brow=1.0, mouth=0.7, wob=1.0)
        if T_TEAR[0] - 0.6 < t < T_TEAR[0]:
            f["tear"] = ease(seg(t, T_TEAR[0] - 0.6, T_TEAR[0]))
        if T_SNIFF <= t:
            k = ease(seg(t, T_SNIFF, T_SNIFF + 0.4))
            f.update(mouth=lerp(0.7, 0.0, k), wob=1 - k)
        return f
    if t < T_AHEM[0] + 0.2:                     # sniffly, eyes shut
        f.update(squeeze=0.75, brow=1.0)
        return f
    if t < T_BACK:
        f["brow"] = 1.0
        f["look"] = (-1.0, 0.9) if t < T_PULL[0] else (-0.9, 0.3)
        f["slit"] = ease(seg(t, T_PULL[1], T_PULL[1] + 0.4))
        if t >= T_PULL[1]:
            f["brow"] = lerp(1.0, 0.4, ease(seg(t, T_PULL[1], T_PULL[1] + 0.4)))
            f["oh"] = ease(seg(t, T_PULL[1], T_PULL[1] + 0.4))
        if t < T_AHEM[1] + 0.3:
            f["blink"] = 1 - ease(seg(t, T_AHEM[0] + 0.2, T_AHEM[1] + 0.3))
        return f
    if t < T_BONK:                              # back now: watery, watching the pyramid
        f.update(brow=0.8, slit=0.6, look=(-1.0, 0.7))
        if t > T_SPRING:
            f.update(look=(-1, -0.3), slit=1.0, oh=0.6)
        return f
    if t < T_PATS[0]:                           # stunned
        f.update(slit=1.0, brow=-0.1, oh=0.9, look=(0.0, 0.0))
        k = seg(t, T_BONK, T_BONK + 1.0)
        f["look"] = (0.25 * math.sin(t * 18) * (1 - k), -0.2)        # cross-eyed wobble
        if t >= T_LIFT[0]:
            f["look"] = (-0.6, -0.4)
        for b in T_BLINKS:
            if b <= t < b + 0.25:
                f["blink"] = math.sin(math.pi * seg(t, b, b + 0.25))
        return f
    if t < T_LOOK:                              # being patted
        f.update(slit=1.0, brow=0.6, look=(-0.6, -0.4))
        if t < T_SMILE:
            f["oh"] = 0.5
            for p in T_PATS:
                if p <= t < p + 0.2:
                    f["blink"] = 0.8 * math.sin(math.pi * seg(t, p, p + 0.2))
        else:
            k = ease(seg(t, T_SMILE, T_SMILE + 0.4))
            f["smile"] = k; f["brow"] = 0.8
            f["tear"] = 0.8 * ease(seg(t, T_SMILE + 0.3, T_SMILE + 1.2))
            if T_BRRR <= t:
                f["look"] = (-0.7, -0.2)
        return f
    # Squeak
    k = ease(seg(t, T_LOOK, T_LOOK + 0.4))
    f.update(slit=lerp(1.0, 0.3, k), brow=lerp(0.6, -0.5, k), look=(lerp(-0.6, 0.8, k), lerp(-0.4, 1.0, k)), smile=0.0)
    if T_STING <= t:
        f["glow"] = 0.6 * ease(seg(t, T_STING, T_STING + 0.3))
    if T_SELF[0] <= t:
        f.update(look=(0.6, -0.4), brow=-0.7, slit=0.0)
    if T_PUSH <= t:
        f.update(look=(0.5, 0.9), brow=-0.8, smile=0.0, glow=0.9)
    return f


def head_bob(t):
    d = D0
    if t < T_SNIFF + 0.5:
        d += 6 * math.sin(t * 13)                       # sobs
    if T_BONK <= t < T_BONK + 0.6:
        d += 26 * math.exp(-(t - T_BONK) * 6) * math.sin((t - T_BONK) * 30)
    if T_NOD[0] <= t < T_NOD[1]:
        d += 18 * abs(math.sin(math.pi * 2 * seg(t, *T_NOD)))
    return d


def king30(c, t):
    f = king_face30(t)
    D = head_bob(t)
    Hb = HOLE_Y + D
    c.save()
    c.rectangle(-900, 62, 3600, 3000); c.clip()
    c.translate(VENT_X, HOLE_Y); c.scale(KS, KS); c.translate(-VENT_X, -HOLE_Y)
    c.save(); c.translate(VENT_X, Hb)
    if T_BONK <= t < T_BONK + 0.8:
        c.rotate(0.05 * math.exp(-(t - T_BONK) * 4) * math.sin((t - T_BONK) * 25))
    px = 1 + 0.12 * f["puff"]
    c.scale(px, 1)
    for sx, col, ext in ((-84, KING_B, 0), (84, KING_M, 26)):
        top = -D - 60
        c.move_to(sx - 86, top); c.line_to(sx - 86, -86 + ext)
        c.arc_negative(sx, -86 + ext, 86, math.pi, 0)
        c.line_to(sx + 86, top); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.set_source_rgba(0.93, 0.98, 1, 0.85); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(sx - 64, top); c.line_to(sx - 64, -90 + ext); c.stroke()
        c.set_line_width(6); c.new_path(); c.arc(sx, -86 + ext, 64, math.pi * 0.62, math.pi * 0.92); c.stroke()
    for (fx, fy) in ((-130, -250), (-40, -330), (120, -300), (150, -200), (-150, -150)):
        ellipse(c, fx, fy, 9, 7, (0.9, 0.97, 1), stroke=False)
    c.save(); c.translate(0, -18); king_crown(c, 1.0); c.restore()
    for sd in (-1, 1):
        a = 0.28 * f["brow"] * sd
        c.save(); c.translate(80 * sd, -96); c.rotate(a)
        bl = [(-40, 2, 26, 20), (-12, -4, 30, 22), (18, -2, 30, 22), (44, 4, 22, 17)]
        for (bx, byy, rx, ry) in bl:
            ellipse(c, bx, byy, rx + 3, ry + 3, INK, stroke=False)
        for (bx, byy, rx, ry) in bl:
            ellipse(c, bx, byy, rx - 2, ry - 2, (0.96, 0.99, 1), stroke=False)
        c.restore()
    for sd in (-1, 1):
        ex, ey = 80 * sd, -160
        sq = f["squeeze"]
        if sq > 0.6:
            c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
            c.move_to(ex - 40 * sd, ey - 32); c.line_to(ex + 30 * sd, ey); c.line_to(ex - 40 * sd, ey + 32); c.stroke()
            for j in range(3):
                c.set_line_width(6)
                c.move_to(ex + 48 * sd, ey - 30 + 30 * j); c.line_to(ex + 66 * sd, ey - 36 + 36 * j); c.stroke()
            continue
        if f["smile"] > 0.5 and f["blink"] < 0.1:
            # happy eyes: upside-down crescents (he's upside down, so they curve the other way)
            c.set_source_rgb(*INK); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.arc(ex, ey - 14, 44, math.pi * 0.15, math.pi * 0.85); c.stroke()
            continue
        oh = 44 * (1 - sq) * (1 - f["blink"])
        if f["glow"] > 0.01:
            gr = cairo.RadialGradient(ex, ey, 10, ex, ey, 150)
            gr.add_color_stop_rgba(0, 0.6, 0.95, 1, 0.75 * f["glow"]); gr.add_color_stop_rgba(1, 0.6, 0.95, 1, 0)
            c.new_path(); c.arc(ex, ey, 150, 0, 2 * math.pi); c.set_source(gr); c.fill()
        if oh < 4:
            c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(ex - 52, ey); c.line_to(ex + 52, ey); c.stroke()
            continue
        ellipse(c, ex, ey, 56, oh, (0.97, 1, 1), lw=7)
        lx, ly = f["look"]
        ix, iy = ex + 18 * lx, ey + min(oh - 26, 14) * ly
        ir = 32 if f["oh"] < 0.5 else lerp(32, 22, (f["oh"] - 0.5) * 2)
        ellipse(c, ix, iy, ir, min(ir, oh - 4), GLOW if f["glow"] < 0.5 else (0.85, 1, 1), lw=4)
        pw = lerp(6, 18, f["slit"]) * ir / 32
        ellipse(c, ix, iy, pw, min(26 * ir / 32, oh - 8), INK, stroke=False)
        ellipse(c, ix - 10, iy - 10, 6, 6, WHITE, stroke=False)
    # nose (a red BONK bump after the hit)
    ellipse(c, 0, -222, 34, 30, hexc("#A5D8FF"), lw=6)
    if t >= T_BONK:
        k = ease_out(seg(t, T_BONK, T_BONK + 0.2)) * (1 - 0.6 * ease(seg(t, T_PATS[0], T_SMILE)))
        ellipse(c, -6, -230, 16 * k + 0.5, 13 * k + 0.5, hexc("#FFA8A8"), stroke=False)
    ellipse(c, -10, -230, 10, 8, WHITE, stroke=False)
    # mouth (above the nose: he's upside down)
    my = -290
    m = f["mouth"]
    if f["smile"] > 0.05:
        k = f["smile"]
        c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        # upside-down smile: the corners point DOWN on screen
        c.move_to(-70, my + 10 * k); c.curve_to(-30, my - 30 * k, 30, my - 30 * k, 70, my + 10 * k); c.stroke()
        for sd in (-1, 1):
            ellipse(c, 100 * sd, my + 30, 26, 14, hexc("#FFC9C9"), stroke=False)
    elif f["oh"] > 0.05 and m < 0.05:
        k = f["oh"]
        ellipse(c, 0, my, 14 + 16 * k, 10 + 18 * k, hexc("#0B1F3F"), lw=7)
    elif m < 0.05:
        c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-70, my); c.line_to(-30, my - 6); c.line_to(10, my + 2); c.line_to(70, my - 4); c.stroke()
    else:
        mw, mh = 60 + 60 * m, 14 + 70 * m
        c.move_to(-mw, my)
        n = 24
        for j in range(n + 1):
            a = math.pi * 2 * j / n
            wob = 1 + f["wob"] * 0.13 * math.sin(a * 5 + t * 30)
            c.line_to(mw * math.cos(a + math.pi) * wob, my + mh * math.sin(a + math.pi) * wob)
        c.close_path()
        c.set_source_rgb(*hexc("#0B1F3F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        for j in (-1, 1):
            rrect(c, j * mw * 0.35 - 16, my + mh * 0.62, 32, 26 * min(1, m * 1.5), 5)
            c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # icicle beard, frozen stiff, pointing UP
    by = -330
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for j in range(9):
        bx = -150 + 300 * j / 8
        ln = (130, 170, 150, 200, 175, 200, 150, 170, 130)[j] + 6 * f["wob"] * math.sin(t * 40 + j)
        c.move_to(bx - 22, by); c.line_to(bx + 4 * math.sin(j), by - ln); c.line_to(bx + 22, by); c.close_path()
        c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for j in range(7):
        ellipse(c, -132 + 44 * j, by + 4, 33, 21, INK, stroke=False)
    for j in range(7):
        ellipse(c, -132 + 44 * j, by + 4, 28, 16, (0.96, 0.99, 1), stroke=False)
    if f["tear"] > 0.01:
        k = f["tear"]
        for sd in ((-1, 1) if f["smile"] > 0.05 else (-1,)):
            tx, ty = 128 * sd, -138 + 40 * k
            c.save(); c.translate(tx, ty); c.scale(S(0.4 + 0.8 * k), S(0.4 + 0.8 * k))
            c.move_to(0, -30); c.curve_to(22, -4, 26, 22, 0, 30); c.curve_to(-26, 22, -22, -4, 0, -30); c.close_path()
            c.set_source_rgba(0.75, 0.92, 1, 0.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            ellipse(c, -6, 4, 6, 8, WHITE, stroke=False)
            c.restore()
    c.restore()
    # ragged frost cape bunched in the hole
    c.move_to(VENT_X - 190, HOLE_Y - 40)
    for k in range(13):
        c.line_to(VENT_X - 190 + 380 * k / 12, HOLE_Y + 10 + (28 if k % 2 else 4) + 4 * math.sin(t * 6 + k))
    c.line_to(VENT_X + 190, HOLE_Y - 40); c.close_path()
    c.set_source_rgb(0.95, 0.98, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()


# ---------------- the King's arms ----------------
def arm_path(c, side, hx, hy, dirx, diry):
    """Arm from the hole edge to the wrist at (hx, hy); the hand points along (dirx, diry). Screen coords."""
    x0, y0 = VENT_X + side * 172, HOLE_Y - 34
    c1 = (x0 + side * 140, HOLE_Y + 50)
    c2 = (hx - dirx * 190, hy - diry * 190)
    for dx, lw, col in ((0, 110, INK), (0, 92, KING_D), (-16 * side, 44, KING_B), (-27 * side, 10, (0.88, 0.96, 1.0))):
        c.move_to(x0 + dx, y0); c.curve_to(c1[0] + dx, c1[1], c2[0] + dx, c2[1], hx + dx, hy)
        c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()


def hand_open(c, hx, hy, dirx, diry, t, wiggle=0.3, s=0.71):
    """The ep29 hand: palm + four hanging fingers, pointing along (dirx, diry)."""
    c.save(); c.translate(hx, hy); c.rotate(math.atan2(-dirx, diry)); c.scale(s, s)
    ellipse(c, 0, 30, 100, 70, KING_D, lw=9)
    ellipse(c, -26, 18, 46, 30, KING_B, stroke=False)
    for i in range(4):
        x = -78 + 52 * i
        ln = (140, 175, 170, 130)[i]
        c.save(); c.translate(x, 80); finger(c, ln, 0.15 * (i - 1.5), wiggle * math.sin(t * 6 + i), 46); c.restore()
    c.restore()


def hand_point(c, hx, hy, dirx, diry, t, side=1, s=0.71):
    """A pointing hand: one long finger along (dirx, diry), the others curled."""
    c.save(); c.translate(hx, hy); c.rotate(math.atan2(-dirx, diry)); c.scale(s, s)
    for i in (0, 2, 3) if side > 0 else (0, 1, 3):
        x = -60 + 40 * i
        c.save(); c.translate(x, 70); finger(c, 70, 0.0, 1.7, 44); c.restore()
    ellipse(c, 0, 30, 92, 66, KING_D, lw=9)
    ellipse(c, -24, 18, 42, 28, KING_B, stroke=False)
    ix = -20 if side > 0 else 20
    c.save(); c.translate(ix, 82); finger(c, 230, 0.0, 0.05 * math.sin(t * 5), 48); c.restore()
    c.restore()


def hand_tray(c, hx, hy, t, frost_k=0.0):
    """Palm up, held flat like a tray (Grandma stands on it). (hx, hy) = top centre of the palm."""
    c.save(); c.translate(hx, hy + 34)
    for i in range(4):                           # curled fingers at the far (right) side, tips up
        c.save(); c.translate(48 + 10 * i, -10 - 6 * i); c.rotate(math.pi + 0.5 - 0.12 * i)
        finger(c, 70, 0.0, 0.9, 30); c.restore()
    ellipse(c, 0, 0, 92, 38, KING_D, lw=8)
    ellipse(c, -10, -12, 64, 16, KING_B, stroke=False)
    c.save(); c.translate(-80, -8); c.rotate(math.pi - 0.6); finger(c, 64, 0.0, 0.8, 30); c.restore()   # thumb
    c.restore()


def left_hand(t):
    """-> (mode, hx, hy, dir) for the King's left arm (the one that catches Grandma)."""
    if t < T_SPRING:
        fl = 0.2 * math.sin(t * 2.1)
        return "open", VENT_X - 330 - 20 * fl, 215 + 10 * fl, (-0.55, -0.83)
    if t < T_CATCH:
        p = ease(seg(t, T_SPRING + 0.2, T_CATCH - 0.05))
        return "tray", lerp(VENT_X - 330, PALM_CATCH[0], p), lerp(215, PALM_CATCH[1], p), (1.0, 0.0)
    if t < T_LIFT[0]:
        b = 14 * math.exp(-(t - T_CATCH) * 9) * math.sin((t - T_CATCH) * 30)
        return "tray", PALM_CATCH[0], PALM_CATCH[1] + b, (1.0, 0.0)
    p = ease(seg(t, *T_LIFT))
    x, y = lerp(PALM_CATCH[0], PALM_PAT[0], p), lerp(PALM_CATCH[1], PALM_PAT[1], p)
    return "tray", x, y + 4 * math.sin(t * 2.4), (1.0, 0.0)


def right_hand(t):
    if t < T_POINT[0]:
        fl = 0.2 * math.sin(t * 2.3 + 1)
        return "open", VENT_X + 330 + 20 * fl, 215 + 10 * fl, (0.55, -0.83)
    tgt_sq = (SQ_X, F - 260)
    p_sq = (790.0, 830.0)
    p_self = (840.0, 330.0)
    if t < T_SELF[0]:
        p = ease(seg(t, *T_POINT))
        hx, hy = lerp(VENT_X + 330, p_sq[0], p), lerp(215, p_sq[1], p)
        d = (tgt_sq[0] - hx, tgt_sq[1] - hy)
        n = math.hypot(*d)
        return "point", hx, hy, (d[0] / n, d[1] / n)
    p = ease(seg(t, *T_SELF))
    hx, hy = lerp(p_sq[0], p_self[0], p), lerp(p_sq[1], p_self[1], p)
    a0 = math.atan2(tgt_sq[0] - p_sq[0], tgt_sq[1] - p_sq[1])
    a1 = math.atan2(-1.0, -0.05)
    a = lerp(a0, a1, p)
    jab = 0.0
    if T_NOD[0] <= t < T_NOD[1]:
        jab = 14 * abs(math.sin(math.pi * 2 * seg(t, *T_NOD)))
    return "point", hx - jab, hy, (math.sin(a), math.cos(a))


def draw_arm(c, t, side):
    mode, hx, hy, (dx, dy) = (left_hand if side < 0 else right_hand)(t)
    c.save(); c.rectangle(-900, 62, 3600, 3000); c.clip()
    if mode == "tray":
        arm_path(c, side, hx - 70, hy + 40, 0.6, -0.8)
        hand_tray(c, hx, hy, t)
    elif mode == "point":
        arm_path(c, side, hx, hy, dx, dy)
        hand_point(c, hx, hy, dx, dy, t, side)
    else:
        arm_path(c, side, hx, hy, dx, dy)
        hand_open(c, hx, hy, dx, dy, t)
    c.restore()


# ---------------- Grandma, present ----------------
def bonk_feet():
    """Where Grandma's feet are at the moment of the BONK, so her cane's hook lands on the King's nose."""
    rot, ang = 1.1, 0.35
    ox, oy = cane_tip(0, 0, GSC, ang)
    rx, ry = ox * math.cos(rot) - oy * math.sin(rot), ox * math.sin(rot) + oy * math.cos(rot)
    return NOSE[0] - rx, NOSE[1] - ry


def gran_state(t):
    """-> x, y, sc, rot, kw"""
    base = dict(age=1.0, cane="down", look=(1, -0.6), mood="stern")
    if t < T_AHEM[0]:
        return GR_HOME, TOP, GSC, 0.0, dict(base, look=(1, -1), mood="stern")
    if t < T_STEP[0]:
        k = 1 if any(a <= t < a + 0.12 for a in T_AHEM) else 0
        return GR_HOME, TOP - 6 * k, GSC, 0.0, dict(base, cane="up" if k else "down", look=(1, -1), mood="angry" if k else "stern")
    if t < T_STEP[1]:
        p = seg(t, *T_STEP)
        return lerp(GR_HOME, GR_STEP, ease(p)), TOP - abs(math.sin(p * math.pi * 4)) * 10, GSC, 0.0, dict(base, look=(1, -1), step=p * 4)
    if t < T_BACK:
        fan = ease(seg(t, *T_FAN))
        pull = ease_out(seg(t, *T_PULL))
        if t < T_PULL[0]:
            return GR_STEP, TOP, GSC, 0.0, dict(base, look=(1, -1))
        def held(c2, pull=pull, fan=fan):
            c2.save(); c2.translate(0, 40 * (1 - pull)); bundle(c2, lerp(0.4, 1.0, pull), fan); c2.restore()
        return GR_STEP, TOP, GSC, 0.0, dict(base, look=(1, -1), mood="soft" if t > T_FAN[0] else "stern", held=held)
    # --- back now ---
    if t < T_RUN[1]:
        k = 1 if any(a <= t < a + 0.12 for a in T_SUMMON) else 0
        return GR_STEP, TOP - 6 * k, GSC, 0.0, dict(base, cane="up" if k else "down", look=(-1, 0), mood="angry" if k else "stern")
    if t < T_CLIMB[0][0]:
        return GR_STEP, TOP, GSC, 0.0, dict(base, look=(-1, -0.6))
    if t < T_SPRING:
        # hop onto the bottom row, then the top row
        y_b = TOP - ph(PYR_K[2]) + 12
        y_t = y_b - ph(PYR_K[4]) + 12
        if t < T_CLIMB[0][1]:
            x, y = hop((GR_STEP, TOP), (PYR_X[2], y_b), seg(t, *T_CLIMB[0]), 70)
        elif t < T_CLIMB[1][1]:
            x, y = hop((PYR_X[2], y_b), (PYR_X[4], y_t), seg(t, *T_CLIMB[1]), 70)
        else:
            x, y = PYR_X[4], y_t
        return x, y, GSC, 0.0, dict(base, look=(1, -1), mood="angry")
    if t < T_BONK:
        y_t = TOP - ph(PYR_K[2]) - ph(PYR_K[4]) + 24
        p = seg(t, T_SPRING, T_BONK)
        bx, by = bonk_feet()
        x = lerp(PYR_X[4], bx, ease_out(p))
        y = lerp(y_t, by, p) - 160 * math.sin(math.pi * p * 0.9)
        rot = 1.1 * ease(p)
        return x, y, GSC, rot, dict(base, cane="aim", cane_ang=lerp(-0.6, 0.35, ease(seg(t, T_BONK - 0.25, T_BONK))), look=(1, 0), mood="angry")
    if t < T_CATCH:
        p = seg(t, T_BONK, T_CATCH)
        bx, by = bonk_feet()
        x = lerp(bx, PALM_CATCH[0], p)
        y = lerp(by, PALM_CATCH[1], p * p) - 60 * math.sin(math.pi * p)
        sc = lerp(GSC, GSC_P, p)
        return x, y, sc, lerp(1.1, -0.4, p), dict(base, cane="up", look=(0, -1), mood="shock")
    mode, hx, hy, _ = left_hand(t)
    gx, gy = hx - 8, hy
    if t < T_PATS[0] - 0.1:
        sq = 1.0
        return gx, gy, GSC_P, 0.0, dict(base, cane="down", look=(1, -0.6), mood="stern")
    if t < T_SMILE:
        a = 2.13
        for p in T_PATS:
            if p - 0.1 <= t < p + 0.25:
                a = 2.13 - 0.3 * math.sin(math.pi * seg(t, p - 0.1, p + 0.25))
        return gx, gy, GSC_P, 0.0, dict(base, cane="aim", cane_ang=a, look=(1, -0.6), mood="soft")
    fr = ease(seg(t, T_FROST, T_FROST + 0.6))
    kw = dict(base, cane="down", look=(1, -0.8), mood="soft", frosty=fr)
    if T_BRRR <= t < T_BRRR + 0.8:
        kw.update(mood="shock", look=(-0.3, 0.4))
        gx += 3 * math.sin(t * 70)
    if t >= T_BRRR + 0.8:
        kw.update(mood="stern", look=(1, -0.6))
    if t >= T_LOOK:
        kw.update(look=(1, 1), mood="stern")
    if t >= T_SELF[0]:
        kw.update(look=(1, -0.7), mood="shock")
    return gx, gy, GSC_P, 0.0, kw


def draw_gran(c, t):
    x, y, sc, rot, kw = gran_state(t)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    gran30(c, 0, 0, **kw)
    c.restore()
    k = sc / GSC
    hx, hy = GRAN_HEAD[0] * k, GRAN_HEAD[1] * k
    crown(c, x + hx * math.cos(rot) - hy * math.sin(rot), y + hx * math.sin(rot) + hy * math.cos(rot), 0.72 * k, -0.2 + rot)


# ---------------- the Jar pickles' pyramid ----------------
def ph(k):
    return (14 + 2 * PICKLE_STYLES[k]["ry"]) * PK


def slot_pos(i):
    if i < 3:
        return PYR_X[i], TOP
    below = [j for j in range(3) if abs(PYR_X[j] - PYR_X[i]) < 60]
    return PYR_X[i], TOP - min(ph(PYR_K[j]) for j in below) + 12


def kid_state(i, t):
    """slot i -> x, y, look, arms, mood, step"""
    sx, sy = slot_pos(i)
    if t < T_RUN[0] + 0.1 * i:
        return None
    if i < 3:
        p = seg(t, T_RUN[0] + 0.1 * i, T_RUN[1] - 0.1 * (2 - i))
        if p < 1:
            return lerp(-120, sx, ease(p)), TOP - abs(math.sin(p * math.pi * 5)) * 20, (1, 0), "march", "calm", p * 5
    else:
        x0 = PYR_X[i - 3] - 60
        p = seg(t, T_RUN[0] + 0.1 * i, T_RUN[1])
        if p < 1:
            return lerp(-120, x0, ease(p)), TOP - abs(math.sin(p * math.pi * 5)) * 20, (1, 0), "march", "calm", p * 5
        q = seg(t, T_TOPROW[0] + 0.15 * (i - 3), T_TOPROW[0] + 0.15 * (i - 3) + 0.25)
        if q < 1:
            x, y = hop((x0, TOP), (sx, sy), q, 80)
            return x, y, (1, -0.5), "up", "calm", 0.0
    look = (1, -1)
    mood = "calm"
    arms = "down"
    if T_CLIMB[0][0] <= t < T_SPRING + 0.3:
        mood = "closed" if i < 3 else "calm"
    if T_BONK <= t < T_BONK + 0.6:
        mood = "shock"
    if T_AWW <= t < T_LOOK:
        mood = "closed"
    if T_STING <= t:
        look = (1, 1); mood = "shock" if t < T_STING + 0.6 or t >= T_GASP else "calm"
    if T_SELF[0] <= t < T_GASP:
        look = (1, -1)
    return sx, sy, look, arms, mood, 0.0


def draw_pyramid(c, t):
    for i in (0, 1, 2, 3, 4):
        st = kid_state(i, t)
        if st is None:
            continue
        x, y, look, arms, mood, step = st
        c.save(); c.translate(x, y); c.scale(PK, PK)
        pickle_kid(c, 0, 0, PYR_K[i], look=look, arms=arms, mood=mood, step=step)
        c.restore()


# ---------------- bottom shelf ----------------
def bottom_shelf(c, t):
    look_sq = T_STING <= t < T_SELF[0] or T_GASP <= t
    # Crumb (+Peep) and Chip in the block
    ckw = dict(mood="scared", arms="cover")
    if look_sq:
        ckw = dict(mood="eep", arms="out")
    c.save(); c.translate(HIDE_CH, F); c.scale(CK * BLOCK_K, CK * BLOCK_K)
    draw_chip(c, t, 0, 0, ckw, 1.0)
    c.restore()
    c.save(); c.translate(HIDE_C, F); c.scale(BLOCK_K, BLOCK_K); c.translate(-HIDE_C, -F)
    kw = dict(mood="scared", look=(0.6, -0.6), arm="down", shake=2)
    pk = dict(mood="shock", wings="hug", look=(0.4, -1))
    if look_sq:
        kw = dict(mood="scared", look=(1, 0), arm="wave", shake=4)
        pk = dict(mood="shock", wings="flap", look=(1, 0))
    crumb_bitten(c, HIDE_C, F, 1.0, **kw)
    fat_peep(c, HIDE_C, F - 280, 1.35, flap_t=t, **pk)
    c.restore()
    ep28.empty_block(c)
    # Squeak, peeping over the jello
    y = F - 165
    kw = dict(look=(-0.6, -1), eyes="open", beak=0.0, tilt=0.25)
    if T_SQ <= t:
        p = back_out(seg(t, T_SQ, T_SQ + 0.3))
        y = F - 165 - 60 * p
        op = math.sin(math.pi * seg(t, T_SQ + 0.1, T_SQ + 0.5)) if t < T_SQ + 0.5 else 0.0
        kw = dict(look=(-0.5, -1), eyes="wide", beak=0.8 * op, tilt=0.0)
        if T_SELF[0] <= t:
            kw.update(look=(-0.6, -1), eyes="wide", tilt=-0.2 * ease(seg(t, T_SELF[1], T_SELF[1] + 0.4)))
        if T_GASP <= t:
            kw.update(look=(-1, 0) if t < T_GASP + 0.6 else (-0.5, -1))
    squeak_duck(c, SQ_X, y, SQ_S * 1.05, t=t, **kw)
    ep27.jello27(c, 40.0)
    # Dill, frozen, with the Duck on his head
    dill(c, DI_W, F, crown_on=False, mood="shocked", look=(-0.1, -1), arm="up")
    frost_shell(c, DI_W, F, 1.0, 1.0, t, 0.0)
    clean_duck(c, DI_W + 30, STATUE_TOP + 6, gaze=0.0, s=0.95, frosty=1.0)


# ---------------- effects ----------------
def falling_tear(c, t):
    if not (T_TEAR[0] <= t < T_SHATTER + 0.6):
        return
    ex, ey = VENT_X - KS * 128, HOLE_Y + KS * (D0 - 138 + 40)
    if t < T_SHATTER:
        p = seg(t, *T_TEAR)
        y = lerp(ey, TOP - 30, p * p)
        c.save(); c.translate(ex - 10 * p, y); c.scale(1.3, 1.3)
        c.move_to(0, -30); c.curve_to(22, -4, 26, 22, 0, 30); c.curve_to(-26, 22, -22, -4, 0, -30); c.close_path()
        c.set_source_rgba(0.75, 0.92, 1, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        ellipse(c, -6, 4, 6, 8, WHITE, stroke=False)
        c.restore()
    else:
        q = seg(t, T_SHATTER, T_SHATTER + 0.6)
        rnd = random.Random(30)
        for j in range(9):
            a = math.pi + math.pi * (j + 0.5) / 9
            sp = rnd.uniform(120, 260)
            x = ex - 10 + sp * math.cos(a) * q
            y = TOP - 10 + sp * math.sin(a) * q + 300 * q * q
            c.save(); c.translate(x, y); c.rotate(q * 8 + j)
            c.move_to(0, -12); c.line_to(8, 6); c.line_to(-8, 6); c.close_path()
            c.set_source_rgba(0.85, 0.96, 1, 1 - q); c.fill_preserve(); c.set_source_rgba(*INK, 1 - q); c.set_line_width(3); c.stroke()
            c.restore()


def effects(c, t):
    falling_tear(c, t)
    if T_BONK <= t < T_BONK + 0.6:
        q = seg(t, T_BONK, T_BONK + 0.6)
        for j in range(8):
            a = j * math.pi / 4
            r = 60 + 90 * q
            star(c, NOSE[0] - 20 + r * math.cos(a), NOSE[1] + r * math.sin(a), 22 * (1 - q) + 2, a, GOLD)
    if T_BONK + 0.2 <= t < T_LIFT[1] + 0.6:
        ep28.stars_dizzy(c, t, VENT_X, HOLE_Y + KS * (D0 + 70), 110)
    if T_AWW <= t < T_AWW + 1.6:
        q = seg(t, T_AWW, T_AWW + 1.6)
        for j in range(6):
            qq = (q * 1.4 + j / 6) % 1
            heart(c, 200 + 40 * math.sin(j * 2 + qq * 5) + (j % 3 - 1) * 60, TOP - 380 - 260 * qq, 1.6, 1 - qq)
    if T_SMILE + 0.3 <= t < T_SMILE + 1.6:
        q = seg(t, T_SMILE + 0.3, T_SMILE + 1.6)
        for j in range(3):
            qq = (q * 1.2 + j / 3) % 1
            heart(c, PALM_PAT[0] + 40 + 50 * math.sin(j * 2), PALM_PAT[1] - 170 - 200 * qq, 1.8, 1 - qq)


# ---------------- present-day scene ----------------
def scene_present(c, t):
    ep29.scene_set(c, 40.0 + t)
    ep26.carton_front(c, 0.0)
    ep27.carton_beard(c, 40.0)
    ep27.ice_sheet(c, 40.0)
    c.save(); c.rectangle(-900, -900, 3800, F - 200 + 900); c.clip()
    king30(c, t)
    c.restore()
    ep29.hole_rim(c)
    ep29.grille(c, 40.0)
    draw_pyramid(c, t)
    c.save(); c.rectangle(-900, -900, 3800, F - 200 + 900); c.clip()
    draw_arm(c, t, 1)
    draw_arm(c, t, -1)
    c.restore()
    draw_gran(c, t)
    bottom_shelf(c, t)
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.14); c.fill()
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.45, 0.75, 1.0, 0.1); c.fill()
    effects(c, t)
    words(c, t)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("sob!", VENT_X + 250, 250, 70, ICY, 0.0, 0.5, 0.06)
    w("SOB!", VENT_X - 260, 300, 80, ICY, 0.75, 0.55, -0.06)
    w("tink!", VENT_X - 130, TOP - 120, 72, WHITE, T_SHATTER, 0.6, -0.05)
    w("sniff.", VENT_X + 230, 270, 64, ICY, T_SNIFF, 0.7, 0.05)
    w("AHEM!", GR_HOME + 20, TOP - 330, 84, YEL, T_AHEM[0], 0.7, -0.05)
    w("tok tok", GR_HOME - 40, TOP - 40, 54, GOLD, T_AHEM[0] + 0.05, 0.6, 0.05)
    w("rustle rustle", GR_STEP, TOP - 420, 52, WHITE, T_PULL[0], 0.8, -0.04)
    w("!", VENT_X + 160, 520, 100, YEL, T_PULL[1], 0.5, 0.05)
    w("tok tok tok", GR_STEP - 10, TOP - 330, 56, GOLD, T_SUMMON[0], 0.7, -0.05)
    w("hup! hup!", 140, TOP - 420, 56, WHITE, T_TOPROW[0], 0.5, 0.05)
    w("BOING!", PYR_X[4] - 10, TOP - 650, 80, YEL, T_SPRING, 0.45, -0.06)
    w("BONK!", NOSE[0] + 30, NOSE[1] - 140, 130, GOLD, T_BONK, 0.7, 0.08)
    w("fwump", PALM_CATCH[0] - 30, PALM_CATCH[1] + 120, 56, WHITE, T_CATCH, 0.5, -0.05)
    w("blink.", VENT_X + 250, 520, 58, WHITE, T_BLINKS[0], 0.6, 0.05)
    w("pat", PALM_PAT[0] + 20, PALM_PAT[1] - 260, 58, YEL, T_PATS[0], 0.4, -0.06)
    w("pat", PALM_PAT[0] + 80, PALM_PAT[1] - 250, 58, YEL, T_PATS[1], 0.4, 0.06)
    w("pat", PALM_PAT[0] + 20, PALM_PAT[1] - 260, 58, YEL, T_PATS[2], 0.4, -0.06)
    w("pat", PALM_PAT[0] + 80, PALM_PAT[1] - 250, 58, YEL, T_PATS[3], 0.4, 0.06)
    w("sniff...", VENT_X + 240, 230, 60, ICY, T_PATS[3] + 0.3, 0.6, 0.05)
    w("awww!", 200, TOP - 360, 76, PINK, T_AWW, 0.9, -0.05)
    w("brrr!", PALM_PAT[0] - 120, PALM_PAT[1] - 130, 60, ICY, T_BRRR, 0.7, -0.08)
    w("squeak?", SQ_X - 40, F - 470, 70, YEL, T_SQ + 0.1, 0.6, -0.06)
    w("!", 860, 880, 150, RED, T_STING, 0.6, 0.06)
    w("HMF!", VENT_X + 250, 160, 90, ICY, T_NOD[0], 0.7, 0.06)
    w("GASP!!", 560, F - 560, 130, WHITE, T_GASP, 0.7, -0.05)


# ---------------- the flashback ----------------
def young_king(c, x, y, s, age, tap, look=(0, 0.6), mood="happy"):
    """The Ice King long ago: a small blue twin ice pop, upright, round eyes, a little icicle crown, a beard that
    grows with age. Feet at (x, y). tap 0..1 swings the icicle wand down to his left."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for sd in (-1, 1):                                          # wooden stick legs
        rrect(c, 30 * sd - 14, -100, 28, 104, 12); c.set_source_rgb(*hexc("#E9C46A")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for sx, col, ext in ((-62, KING_B, 0), (62, KING_M, -18)):
        c.move_to(sx - 64, -90); c.line_to(sx - 64, -400 + ext)
        c.arc(sx, -400 + ext, 64, math.pi, 0)
        c.line_to(sx + 64, -90); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.set_source_rgba(0.93, 0.98, 1, 0.85); c.set_line_width(8)
        c.move_to(sx - 46, -110); c.line_to(sx - 46, -400 + ext); c.stroke()
    c.save(); c.translate(0, -455); c.scale(0.55, -0.55); king_crown(c, 1.0); c.restore()
    # brows grow bushier with age
    for sd in (-1, 1):
        ellipse(c, 60 * sd, -372, 26 + 14 * age, 10 + 8 * age, (0.96, 0.99, 1), lw=4)
    for sd in (-1, 1):
        ex, ey = 60 * sd, -320
        ellipse(c, ex, ey, 34, 38, (0.97, 1, 1), lw=6)
        ellipse(c, ex + 10 * look[0], ey + 12 * look[1], 20, 22, GLOW, lw=3)
        ellipse(c, ex + 10 * look[0], ey + 12 * look[1], 7, 16, INK, stroke=False)
        ellipse(c, ex + 10 * look[0] - 7, ey + 12 * look[1] - 8, 5, 5, WHITE, stroke=False)
    ellipse(c, 0, -268, 22, 18, hexc("#A5D8FF"), lw=5)
    c.set_source_rgb(*INK); c.set_line_width(8)
    if mood == "happy":
        c.move_to(-46, -228); c.curve_to(-20, -200, 20, -200, 46, -228); c.stroke()
    else:
        c.move_to(-30, -220); c.line_to(30, -220); c.stroke()
    ellipse(c, -84, -240, 16, 9, hexc("#FFC9C9"), stroke=False); ellipse(c, 84, -240, 16, 9, hexc("#FFC9C9"), stroke=False)
    # icicle beard, growing with the years
    ln = 18 + 120 * age
    if age > 0.05:
        for j in range(7):
            bx = -90 + 30 * j
            l = ln * (0.7 + 0.3 * ((j * 7) % 3) / 2)
            c.move_to(bx - 14, -196); c.line_to(bx, -196 + l); c.line_to(bx + 14, -196); c.close_path()
            c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # left arm with the icicle wand (taps down-left); right arm waves
    a = lerp(-0.4, 0.55, tap)
    c.save(); c.translate(-120, -230); c.rotate(a)
    c.set_source_rgb(*INK); c.set_line_width(30); c.move_to(0, 0); c.line_to(-70, 60); c.stroke()
    c.set_source_rgb(*KING_B); c.set_line_width(20); c.move_to(0, 0); c.line_to(-70, 60); c.stroke()
    c.move_to(-74, 54); c.line_to(-210, 170); c.line_to(-66, 70); c.close_path()
    c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ellipse(c, -70, 62, 20, 20, KING_B, lw=5)
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(30); c.move_to(120, -230); c.line_to(170, -170); c.stroke()
    c.set_source_rgb(*KING_M); c.set_line_width(20); c.move_to(120, -230); c.line_to(170, -170); c.stroke()
    ellipse(c, 172, -166, 20, 20, KING_M, lw=5)
    c.restore()


DUCT = (330, 700)          # the air duct (cut-away) between these y's
GRILLE = (300, 560)        # grille x range in the duct floor (right over the Jar)
SHELF_FB = 1700
JAR_C = 400
JAR_K = 1.6


def fb_age(t):
    if t < MB[0]:
        return 0.0
    i = sum(1 for m in MB if t >= m)
    return i / 4.0


def fb_letters(t):
    if t < FB_LETTER[1]:
        return 0
    return (0, 1, 4, 8, 13)[sum(1 for m in MB if t >= m)]


def taps_at(t):
    """-> (gran_tap 0..1, king_tap 0..1) for the current time in the flashback."""
    toks = FB_TOK1 + FB_TOK2 + [m + 0.25 for m in MB] + [m + 0.4 for m in MB]
    tiks = FB_TIK1 + FB_TIK2 + [m + 0.6 for m in MB] + [m + 0.75 for m in MB]
    g = max([math.sin(math.pi * seg(t, a, a + 0.14)) for a in toks if a <= t < a + 0.14] + [0.0])
    k = max([math.sin(math.pi * seg(t, a, a + 0.14)) for a in tiks if a <= t < a + 0.14] + [0.0])
    return g, k, toks, tiks


def fb_scene(c, t):
    age = fb_age(t)
    g_tap, k_tap, toks, tiks = taps_at(t)
    # inside the walls (above the duct)
    c.rectangle(0, 0, W, DUCT[0]); c.set_source_rgb(*hexc("#C9D6E3")); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(6)
    for j in range(7):
        c.move_to(-40 + 170 * j, DUCT[0] - 40)
        for k in range(6):
            c.line_to(-40 + 170 * j + 28 * k, DUCT[0] - 40 - (60 if k % 2 else 0) - 120 * (j % 2))
        c.stroke()
    # the duct, cut away
    g = cairo.LinearGradient(0, 0, W, 0)
    g.add_color_stop_rgb(0, *hexc("#3B4A63")); g.add_color_stop_rgb(1, *hexc("#7FA6C9"))
    c.rectangle(0, DUCT[0], W, DUCT[1] - DUCT[0]); c.set_source(g); c.fill()
    gr = cairo.RadialGradient(W + 50, (DUCT[0] + DUCT[1]) / 2, 20, W + 50, (DUCT[0] + DUCT[1]) / 2, 600)
    gr.add_color_stop_rgba(0, 0.85, 0.97, 1, 0.8); gr.add_color_stop_rgba(1, 0.85, 0.97, 1, 0)
    c.rectangle(0, DUCT[0], W, DUCT[1] - DUCT[0]); c.set_source(gr); c.fill()
    c.set_source_rgba(1, 1, 1, 0.15); c.set_line_width(4)
    for j in range(8):
        c.move_to(140 * j, DUCT[0]); c.line_to(140 * j, DUCT[1]); c.stroke()
    for j in range(8):
        for yy in (DUCT[0] + 18, DUCT[1] - 18):
            ellipse(c, 70 + 140 * j, yy, 6, 6, (0.8, 0.85, 0.9), lw=2)
    c.rectangle(-10, DUCT[0] - 14, W + 20, 14); c.set_source_rgb(*hexc("#8D99AE")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    # the young King, growing with the years (squeezed by the duct at the end)
    ks = 0.62 + 0.28 * age
    squash = min(1.0, (DUCT[1] - DUCT[0] - 12) / (520 * ks))
    c.save(); c.rectangle(0, DUCT[0], W, DUCT[1] - DUCT[0] + 40); c.clip()
    c.save(); c.translate(0, DUCT[1]); c.scale(1, squash); c.translate(0, -DUCT[1])
    look = (-0.6, 0.8)
    mood = "happy" if (t < FB_TIK1[0] - 0.1 or t >= FB_TIK1[0]) else "flat"
    young_king(c, 770, DUCT[1] - 4 - 14 * k_tap, ks, age, k_tap, look=look, mood=mood)
    c.restore()
    c.restore()
    # duct floor with the grille
    c.rectangle(-10, DUCT[1], W + 20, 70); c.set_source_rgb(*hexc("#B8C4D2")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    rrect(c, GRILLE[0], DUCT[1] + 8, GRILLE[1] - GRILLE[0], 54, 10); c.set_source_rgb(*hexc("#495057")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for j in range(7):
        rrect(c, GRILLE[0] + 16 + j * (GRILLE[1] - GRILLE[0] - 32) / 7, DUCT[1] + 18, (GRILLE[1] - GRILLE[0] - 32) / 7 - 10, 34, 5)
        c.set_source_rgb(*hexc("#212529")); c.fill()
    # the fridge below
    g = cairo.LinearGradient(0, DUCT[1] + 70, 0, H)
    g.add_color_stop_rgb(0, *hexc("#DDEBF7")); g.add_color_stop_rgb(1, *hexc("#AFC8DE"))
    c.rectangle(0, DUCT[1] + 70, W, H); c.set_source(g); c.fill()
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(8)
    for i in range(5):
        c.move_to(120, DUCT[1] + 150 + i * 40); c.line_to(960, DUCT[1] + 150 + i * 40); c.stroke()
    # the Jar, closed
    jw, jh = 190 * JAR_K / 2, 330 * JAR_K
    jt = SHELF_FB - jh
    # brine
    c.save(); rrect(c, JAR_C - jw, jt, 2 * jw, jh, 30 * JAR_K); c.clip()
    by = jt + 150 + 8 * math.sin(t * 3)
    c.move_to(JAR_C - jw - 10, by)
    for k in range(9):
        c.line_to(JAR_C - jw + 2 * jw * k / 8, by + 8 * math.sin(t * 4 + k))
    c.line_to(JAR_C + jw + 10, SHELF_FB + 10); c.line_to(JAR_C - jw - 10, SHELF_FB + 10); c.close_path()
    c.set_source_rgba(0.75, 0.88, 0.45, 0.5); c.fill()
    c.restore()
    # young Grandma, bobbing in the brine, taps the lid with her cane
    gy = jt + 150 + 190 + 10 * math.sin(t * 3)
    c.save(); rrect(c, JAR_C - jw + 4, jt + 4, 2 * jw - 8, jh - 8, 30 * JAR_K); c.clip()
    c.translate(JAR_C - 10, gy); c.scale(1.75, 1.75)
    mood = "young" if age < 0.5 else ("soft" if age < 1 else "happy")
    if FB_LETTER[1] <= t < MB[0]:
        mood = "happy"
    if g_tap > 0:
        gran30(c, 0, 0, age=age, cane="aim", cane_ang=0.12 - 0.08 * g_tap, look=(0.3, -1), mood=mood)
    else:
        gran30(c, 0, 0, age=age, cane="aim", cane_ang=0.25, look=(0.5, -1), mood=mood)
    c.restore()
    # brine in front (half-submerged look)
    c.save(); rrect(c, JAR_C - jw, jt, 2 * jw, jh, 30 * JAR_K); c.clip()
    c.move_to(JAR_C - jw - 10, by + 60)
    for k in range(9):
        c.line_to(JAR_C - jw + 2 * jw * k / 8, by + 60 + 6 * math.sin(t * 4 + k + 1))
    c.line_to(JAR_C + jw + 10, SHELF_FB + 10); c.line_to(JAR_C - jw - 10, SHELF_FB + 10); c.close_path()
    c.set_source_rgba(0.7, 0.85, 0.4, 0.35); c.fill()
    for j in range(6):
        ellipse(c, JAR_C - 80 + 34 * j, SHELF_FB - 40 - ((t * 120 + j * 70) % 380), 7, 7, (1, 1, 1), lw=2)
    c.restore()
    c.save(); c.translate(JAR_C, SHELF_FB)
    rrect(c, -jw, -jh, 2 * jw, jh, 30 * JAR_K); c.set_source_rgba(0.85, 0.97, 0.9, 0.25); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    rrect(c, -jw + 30, -jh + 60, 30, jh - 140, 15); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    # tally marks scratched on the glass as the years go by
    n_tally = int(age * 16)
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(4)
    for j in range(n_tally):
        grp, k = divmod(j, 5)
        xx = jw - 110 + grp * 34
        yy = -jh + 380
        if k < 4:
            c.move_to(xx + k * 6, yy); c.line_to(xx + k * 6, yy + 34); c.stroke()
        else:
            c.move_to(xx - 4, yy + 4); c.line_to(xx + 26, yy + 30); c.stroke()
    # the red lid (pushed up a little by each tap)
    lid_y = -jh - 4 * g_tap
    rrect(c, -jw - 14, lid_y - 44, 2 * jw + 28, 46, 12); c.set_source_rgb(*hexc("#E03131")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.set_source_rgb(*hexc("#A61E1E")); c.set_line_width(5)
    for i in range(9):
        c.move_to(-jw + 6 + i * (2 * jw - 12) / 8, lid_y - 38); c.line_to(-jw + 6 + i * (2 * jw - 12) / 8, lid_y - 6); c.stroke()
    c.restore()
    lid_top = SHELF_FB - jh - 44
    # the Duck sits on the lid (no crown yet); its one motion: it turns its head toward us
    turn = ease(seg(t, FB_DUCK, FB_DUCK + 0.35))
    duck(c, JAR_C + 10, lid_top - 4 * g_tap, turn=turn, s=0.85)
    # the shelf
    c.rectangle(-10, SHELF_FB, W + 20, 30); c.set_source_rgba(0.85, 0.95, 1, 0.9); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.rectangle(-10, SHELF_FB + 30, W + 20, 400); c.set_source_rgb(*hexc("#8FA7C0")); c.fill()
    # pile of letters beside the Jar
    n = fb_letters(t)
    for j in range(n):
        letter(c, 820 + 10 * math.sin(j * 2.3), SHELF_FB - 24 - 22 * j, 0.85, 0.12 * math.sin(j * 1.7), art=0)
    # the letter fluttering down from the grille
    if FB_LETTER[0] <= t < FB_LETTER[1]:
        p = seg(t, *FB_LETTER)
        x = lerp((GRILLE[0] + GRILLE[1]) / 2, 820, ease(p)) + 120 * math.sin(p * 9) * (1 - p)
        y = lerp(DUCT[1] + 60, SHELF_FB - 24, p)
        letter(c, x, y, 0.85, 0.5 * math.sin(p * 9), art=1)
    for m in MB:                                   # each beat, a new letter drops onto the pile
        if m + 0.05 <= t < m + 0.55:
            p = seg(t, m + 0.05, m + 0.55)
            n0 = (0, 1, 4, 8, 13)[MB.index(m) + 1]
            letter(c, 820, lerp(DUCT[1] + 80, SHELF_FB - 24 - 22 * n0, ease(p)), 0.85, 0.3 * math.sin(p * 8), art=1)
    # tap waves between them
    for a in toks:
        if a <= t < a + 0.6:
            q = seg(t, a, a + 0.6)
            for r in (0, 0.25):
                qq = q - r
                if 0 < qq < 1:
                    yy = lerp(lid_top, DUCT[1] + 70, qq)
                    c.new_path(); c.arc(JAR_C, yy, 50 + 20 * qq, math.pi * 1.15, math.pi * 1.85)
                    c.set_source_rgba(*GOLD, 1 - qq); c.set_line_width(8); c.stroke()
            word(c, t, "tok", JAR_C - 170, lid_top - 60, 70, GOLD, a, a + 0.35, -0.08)
    for a in tiks:
        if a <= t < a + 0.6:
            q = seg(t, a, a + 0.6)
            for r in (0, 0.25):
                qq = q - r
                if 0 < qq < 1:
                    yy = lerp(DUCT[1] + 70, lid_top - 160, qq)
                    c.new_path(); c.arc(JAR_C + 30, yy, 50 + 20 * qq, math.pi * 0.15, math.pi * 0.85)
                    c.set_source_rgba(*ICY, 1 - qq); c.set_line_width(8); c.stroke()
            word(c, t, "tik", 620, DUCT[1] + 170, 70, ICY, a, a + 0.35, 0.08)
    if FB_TIK2[-1] + 0.15 <= t < FB_LETTER[0]:
        q = seg(t, FB_TIK2[-1] + 0.15, FB_LETTER[0])
        word(c, t, "hee hee!", 300, 1000, 64, WHITE, FB_TIK2[-1] + 0.15, FB_LETTER[0], -0.05)
        word(c, t, "ho ho!", 820, DUCT[0] - 60, 64, WHITE, FB_TIK2[-1] + 0.2, FB_LETTER[0], 0.05)
    if FB_LETTER[1] <= t < MB[0]:
        q = seg(t, FB_LETTER[1], MB[0])
        for j in range(3):
            heart(c, JAR_C - 60 + 60 * j, gy - 260 - 120 * q, 1.4, 1 - q)


def ripple(c, t, t0):
    """A wavy dissolve, peaking at t0 + 0.25."""
    if not (t0 <= t < t0 + 0.5):
        return
    k = math.sin(math.pi * seg(t, t0, t0 + 0.5))
    c.save(); c.identity_matrix()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 0.97, 0.88, 0.9 * k); c.fill()
    for j in range(14):
        y = (j * 150 + t * 900) % (H + 150) - 75
        c.move_to(0, y)
        for x in range(0, W + 60, 60):
            c.line_to(x, y + 30 * math.sin(x / 80 + t * 10 + j))
        c.set_source_rgba(1, 1, 1, 0.8 * k); c.set_line_width(22); c.stroke()
    c.restore()


def fb_frame(c, t):
    c.save(); c.translate(W / 2, H / 2); c.scale(1.16, 1.16); c.translate(-500, -1030)
    fb_scene(c, t)
    c.restore()
    sepia(c, t)
    for m in MB:
        if m <= t < m + 0.1:
            c.rectangle(0, 0, W, H); c.set_source_rgba(1, 0.97, 0.9, 0.6 * (1 - seg(t, m, m + 0.1))); c.fill()


# ---------------- the letter close-up ----------------
def letter_insert(c, t):
    if not (T_ZOOM[0] <= t < T_BACK):
        return
    k = ease(seg(t, *T_ZOOM))
    c.save(); c.identity_matrix()
    c.rectangle(0, 0, W, H); c.set_source_rgba(0.04, 0.08, 0.2, 0.55 * k); c.fill()
    x = lerp(W * 0.35, W / 2, k)
    y = lerp(H * 0.45, H / 2, k)
    s = lerp(0.6, 5.2, k) * (1 + 0.02 * math.sin(t * 4))
    letter(c, x, y, s, lerp(0.3, -0.06, k), art=1)
    c.restore()


# ---------------- camera ----------------
KEYS = [(0.0, 560, 400, 1.6), (T_TEAR[0], 560, 420, 1.55), (T_SHATTER, 520, 470, 1.4), (T_SNIFF + 0.6, 520, 460, 1.4),
        (T_AHEM[0] + 0.2, 400, 470, 1.45), (T_PULL[1], 390, 470, 1.45), (T_FAN[1], 360, 440, 1.6), (T_ZOOM[0], 330, 420, 2.0),
        (T_ZOOM[1], 320, 400, 2.6), (T_BACK - 0.01, 320, 400, 2.6),
        (T_BACK, 380, 470, 1.15), (T_RUN[1], 360, 450, 1.15), (T_SPRING, 390, 420, 1.2), (T_CATCH + 0.2, 420, 420, 1.25),
        (T_LIFT[1], 470, 390, 1.55), (T_SMILE, 490, 380, 1.65), (T_AWW - 0.05, 470, 400, 1.6), (T_AWW, 380, 450, 1.15),
        (T_FROST - 0.05, 380, 450, 1.15), (T_FROST, 470, 380, 1.7), (T_LOOK - 0.02, 470, 380, 1.7),
        (T_LOOK, 620, 880, 0.97), (T_SELF[0] - 0.02, 620, 880, 0.97), (T_SELF[0], 620, 400, 1.4),
        (T_NOD[1], 620, 400, 1.45), (T_GASP - 0.02, 620, 400, 1.45), (T_GASP, 620, 900, 0.97), (T_PUSH, 620, 900, 0.97),
        (T_PUSH + 0.02, 600, 420, 1.5), (END_T, 580, 400, 1.85)]


def camera(t):
    cx, cy, z = keyed(KEYS, t)
    shakes = [(T_SHATTER, 8, 0.25), (T_BONK, 24, 0.5), (T_CATCH, 8, 0.25), (T_STING, 8, 0.25), (T_GASP, 10, 0.3)]
    for (t0, q0, d) in shakes:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    if in_fb(t):
        fb_frame(c, t)
    else:
        cx, cy, Z = camera(t)
        c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
        scene_present(c, t)
        c.restore()
        ep27.snow(c, t + 3, cx, cy, Z)
        letter_insert(c, t)
        for d in DUNS:
            if d <= t < d + 0.12:
                c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.18); c.fill()
        if t >= END_T - 0.4:
            iris(c, W / 2 + (VENT_X - cx) * Z, H / 2 + (HOLE_Y + KS * (D0 - 180) - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))
    ripple(c, t, T_RIP1)
    ripple(c, t, T_RIP2)
    if T_BONK <= t < T_BONK + 0.08:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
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
