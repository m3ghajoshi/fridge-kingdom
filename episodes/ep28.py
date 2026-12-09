"""FRIDGE KINGDOM — Episode 28: "The Claw in the Vent". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open): the first frame is mid-action; the title shows as a banner across the top for the first 2s.

Straight on from Ep 27: a giant icy-blue arm snakes down out of the broken vent. Its fingers pat over the Duck (sitting
right under the vent on the top shelf, unbothered) and then plunge down to the bottom shelf, sniffing for Squeak.
Everyone hides Squeak: Crumb throws his scarf over it (it squeaks), Dill snatches the bundle behind the frozen jello
(it squeaks), Dill stuffs Squeak inside his grape-skin parka and whistles innocently (it SQUEAKS). The claw YOINKs Dill
up by his hood. Tug-of-war: Crumb grabs Dill's feet, Peep grabs Crumb, the five Jar pickles and Chip grab on in a
chain, all slipping on the ice. RIIIP: the parka tears off, Dill drops, everyone tumbles into a heap and Squeak pops
out on top. The claw retreats into the vent with the empty purple parka. Grandma Gherkin hobbles up, springs and raps a
long pattern on the grille with her cane. Pause. An icy fingertip taps back. She listens, nods... he's coming down.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill, crumb,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import drawer_front, grandma, pickle_kid, PICKLE_STYLES
from ep7 import confetti
from ep9 import fat_peep, crumb_bitten
from ep10 import frost, VENT_X
from ep12 import word, hop
from ep13 import ceiling, gran_offset, HOOK, GRAN_HEAD
from ep14 import clean_duck
from ep16 import keyed, butter_rink
from ep17 import parka
from ep18 import draw_dill, lie
from ep19 import icicle
from ep21 import splats, JX
from ep22 import squeak_duck, scarf_flat, scarf_bundle, scarf_flying, SQ_S
from ep23 import draw_chip
import ep26
import ep27
from ep27 import finger, flake, KING_B, KING_D

DUR = 40.0
END_T = 38.5
DIM = 0.3
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
GSC = 1.35
PK = 1.45
CK = 1.22
DUCK_S = 1.2
HANG = 330                             # grip point -> hanging Dill's feet

# ---------------- places ----------------
DUCK_X = 430                           # the Duck, on the top shelf right under the vent
GR0 = 250                              # Grandma, on the top shelf
BLOCK_X = 290                          # the empty ice block on the throne (bottom shelf)
CR0, SQ0, DI0 = 560, 720, 860
HIDE_X = 1010                          # behind the jello
DI_OUT = 870
HANG_X = 640                           # where Dill dangles during the tug
KIDX = [890 + 95 * i for i in range(5)]
KID_K = [0, 1, 2, 3, 4]
CH_T = 1400
GO = gran_offset()
HANG_FEET = (HOOK[0] - GO[0], HOOK[1] - GO[1])

# ---------------- timing ----------------
T_DOWN = (2.3, 3.4)
T_GASP = 3.7
T_TURN = 4.4
T_FLING = (4.7, 5.05)
T_SQ1 = 5.85
T_DASH = (5.95, 6.1)
T_HOPB = (6.1, 6.4)
T_WHUMP = 6.4
T_SQ2 = 7.2
T_OUT = (7.7, 8.1)
T_SQ3 = 9.35
T_GRAB = 10.0
T_YOINK = (10.2, 10.9)
T_SEE = 11.3
T_RUN = (11.8, 12.35)
T_JUMP = (12.35, 12.75)
T_PEEP = (13.15, 13.6)
TK = [13.7 + 0.2 * i for i in range(5)]
T_CHIP = (14.5, 15.0)
T_TUG = 15.2
T_RIP = 24.0
T_HEAP = 24.55
T_SQLAND = 25.15
T_BACK = 27.1
T_DUCKM = 27.35
T_HOBBLE = (28.1, 29.4)
T_SPRING = 29.85
T_HOOK = 30.15
TOKS = [30.45, 30.7, 30.95, 31.45, 31.6, 32.05, 32.3]
TIKS = [33.0, 33.25, 33.5, 33.95, 34.1]
T_NOD = (34.5, 35.3)
T_BUB = 35.5
T_GANG = 36.55
T_RUMBLE = 37.2
DUNS = (37.5, 37.95)

# tug: how far the claw has hauled Dill up (L) and how far the chain skids toward it (SL)
LK = [(T_TUG, 0.0), (16.3, 90.0), (17.3, -25.0), (18.6, -25.0), (19.6, 170.0), (21.1, 30.0), (22.2, 70.0), (23.9, 40.0)]
SLK = [(T_TUG, 0.0), (16.3, 45.0), (17.3, 0.0), (18.6, 0.0), (19.6, 110.0), (21.1, 10.0), (22.2, 40.0), (23.9, 20.0)]


def L_at(t):
    v = keyed(LK, t)[0]
    if 22.2 <= t < T_RIP:
        v += 8 * math.sin(t * 40)
    return v


def SL_at(t):
    return keyed(SLK, t)[0]


def pulling(t):
    """True while the team is heaving back (L going down)."""
    for a, b in ((16.3, 17.3), (19.6, 21.1), (22.2, T_RIP)):
        if a <= t < b:
            return True
    return False


# ---------------- banner (variant B) ----------------
def banner(c, t):
    if t >= 2.3:
        return
    c.save(); c.translate(0, -260 * ease(seg(t, 2.0, 2.3)))
    rrect(c, 40, 34, W - 80, 176, 40); c.set_source_rgba(*hexc("#1C2541"), 0.88); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    text(c, "FRIDGE KINGDOM", W / 2 + 30, 112, 66, GOLD, olw=10)
    crown(c, 150, 120, 0.7, -0.2)
    text(c, "Ep. 28:  The Claw in the Vent", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ---------------- helpers ----------------
def rotp(x, y, a, dx, dy):
    """Point (dx, dy) in a frame at (x, y) rotated by -a (a = direction the hand points, from straight down)."""
    return x + dx * math.cos(a) + dy * math.sin(a), y - dx * math.sin(a) + dy * math.cos(a)


def stars_dizzy(c, t, x, y, r=70):
    for j in range(3):
        a = t * 5 + j * 2 * math.pi / 3
        star(c, x + r * math.cos(a), y + 18 * math.sin(a), 20, a, GOLD)


def sweat(c, x, y, t, ph=0.0):
    q = (t * 1.6 + ph) % 1
    c.save(); c.translate(x, y + 40 * q)
    c.move_to(0, -16); c.curve_to(10, -2, 12, 10, 0, 12); c.curve_to(-12, 10, -10, -2, 0, -16); c.close_path()
    c.set_source_rgba(0.6, 0.85, 1, 1 - q); c.fill_preserve(); c.set_source_rgba(*INK, 1 - q); c.set_line_width(3); c.stroke()
    c.restore()


def notes(c, t, x, y):
    """Innocent whistling: little music notes floating up."""
    for j in range(3):
        q = (t * 0.9 + j / 3) % 1
        nx, ny = x + 40 * q + 16 * math.sin(q * 9 + j), y - 120 * q
        c.save(); c.translate(nx, ny); c.rotate(0.2)
        a = math.sin(math.pi * q)
        ellipse(c, 0, 0, 13, 10, (1, 1, 1), lw=4) if a > 0.2 else None
        if a > 0.2:
            c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(11, -2); c.line_to(11, -40); c.line_to(28, -30); c.stroke()
        c.restore()


# ---------------- the claw ----------------
HK = [(0.0, 760, 380, 0.35), (0.6, 640, 260, 0.15), (1.2, 470, 175, -0.05), (1.9, 420, 185, 0.05), (2.3, 620, 330, 0.2),
      (3.4, 720, 700, 0.1), (4.3, 700, 690, -0.05), (4.6, 780, 720, 0.12), (5.05, 800, 740, -0.05), (5.9, 790, 760, -0.05),
      (6.15, 725, 820, 0.0), (6.38, 722, 1150, 0.0), (6.9, 760, 860, 0.12), (7.3, 840, 760, -0.1), (7.6, 1010, 760, -0.05),
      (8.1, 970, 770, -0.1), (8.45, 935, 790, -0.16), (9.3, 925, 795, -0.12), (9.8, 890, 860, 0.0), (T_GRAB, DI_OUT, 970, 0.0),
      (T_YOINK[0], DI_OUT, 970, 0.0), (T_YOINK[1], HANG_X, 580, -0.05), (11.5, HANG_X, 600, 0.0)]


def hand_state(t):
    """-> wx, wy, a, grip, wiggle"""
    if t < T_TUG:
        wx, wy, a = keyed(HK, t)
        if T_YOINK[1] <= t:
            wy += 12 * math.sin(t * 4)
    elif t < T_RIP:
        wx, wy, a = HANG_X + 10 * math.sin(t * 2.3), 600 - L_at(t), 0.0
    else:
        x0, y0 = HANG_X, 600 - L_at(T_RIP)
        p = seg(t, T_RIP, T_RIP + 0.3)
        q = ease(seg(t, T_RIP + 0.3, T_BACK))
        wx = lerp(x0, 620, q) + 30 * math.sin(t * 3) * (1 - q)
        wy = lerp(y0 - 90 * ease_out(p), -200, q)
        a = 0.08 * math.sin(t * 3) * (1 - q)
    grip = ease(seg(t, T_GRAB - 0.05, T_GRAB + 0.12))
    wig = 1.0 if grip < 0.5 else 0.0
    if 8.45 <= t < 9.3:
        wig = 0.4
    return wx, wy, a, grip, wig


def grip_point(t):
    wx, wy, a, _, _ = hand_state(t)
    return rotp(wx, wy, a, 0, 150)


def arm_path(c, wx, wy, a, dx=0.0):
    x0, y0 = VENT_X + 20, -40
    ex, ey = math.sin(a), math.cos(a)
    c.move_to(x0 + dx, y0); c.curve_to(x0 + dx, y0 + 300, wx - ex * 280 + dx, wy - ey * 280, wx + dx, wy)


def draw_arm(c, t, wx, wy, a):
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for dx, lw, col in ((0, 122, INK), (0, 104, KING_D), (-20, 56, KING_B), (-34, 12, (0.88, 0.96, 1.0))):
        arm_path(c, wx, wy, a, dx); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    # frost freckles along the arm
    x0, y0 = VENT_X + 20, -40
    ex, ey = math.sin(a), math.cos(a)
    P = [(x0, y0), (x0, y0 + 300), (wx - ex * 280, wy - ey * 280), (wx, wy)]
    for j in range(1, 9):
        u = j / 9
        bx = sum(P[i][0] * w for i, w in enumerate(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3)))
        by = sum(P[i][1] * w for i, w in enumerate(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3)))
        ellipse(c, bx + 22 * math.sin(j * 2.3), by, 9, 7, (0.9, 0.97, 1), stroke=False)
    # ragged frost cuff at the wrist
    c.save(); c.translate(wx, wy); c.rotate(-a)
    c.move_to(-66, -30)
    for k in range(9):
        c.line_to(-66 + 16.5 * k, -30 + (28 if k % 2 else 4))
    c.line_to(66, -30); c.line_to(66, -70); c.line_to(-66, -70); c.close_path()
    c.set_source_rgb(0.95, 0.98, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()


def draw_claw(c, t, wx, wy, a, grip, wig):
    c.save(); c.translate(wx, wy); c.rotate(-a)
    # thumb (behind the palm)
    c.save(); c.translate(84, 30)
    finger(c, 120 * (1 - 0.3 * grip), -0.8 + 0.5 * grip + 0.15 * wig * math.sin(t * 5), 0.5 * grip - 0.3, 46); c.restore()
    # palm
    ellipse(c, 0, 40, 112, 76, KING_D, lw=8)
    ellipse(c, -30, 26, 56, 36, KING_B, stroke=False)
    ellipse(c, -54, 14, 18, 10, (0.9, 0.97, 1), stroke=False)
    for i in range(4):
        x = -84 + 56 * i
        ln = (170, 215, 205, 160)[i] * (1 - 0.42 * grip)
        spread = 0.16 * (i - 1.5) * (1 - grip)
        curl = lerp(0.7 * math.sin(t * 6.5 + i * 0.8) * wig, 1.55, grip)
        c.save(); c.translate(x, 88); finger(c, ln, spread, curl, 50); c.restore()
    c.restore()


def claw_visible(t):
    return t < T_BACK + 0.1


def draw_claw_all(c, t, front=True):
    """Arm + hand (+ the parka it carries off). Clipped at the vent so it disappears into it."""
    if not claw_visible(t):
        return
    wx, wy, a, grip, wig = hand_state(t)
    c.save()
    c.rectangle(-900, 60, 3600, 3000); c.clip()
    draw_arm(c, t, wx, wy, a)
    if t >= T_RIP:                           # the empty purple parka, torn, dangling from the fist
        gx, gy = grip_point(t)
        sw = 0.25 * math.sin((t - T_RIP) * 6) * math.exp(-(t - T_RIP) * 0.8)
        c.save(); c.translate(gx, gy); c.rotate(sw); c.translate(-gx, -gy)
        parka(c, gx, gy + HANG, 0.0, 0.0, t)
        c.set_source_rgb(*INK); c.set_line_width(5)          # torn hem
        c.move_to(gx - 70, gy + HANG - 30)
        for k in range(8):
            c.line_to(gx - 70 + 20 * k, gy + HANG - 30 + (26 if k % 2 else 0))
        c.stroke()
        c.restore()
    draw_claw(c, t, wx, wy, a, grip, wig)
    c.restore()


# ---------------- set ----------------
def empty_block(c):
    """The Duck's ice block from Ep 27, still on the throne... empty."""
    c.save(); c.translate(BLOCK_X, F)
    rrect(c, -168, -352, 336, 356, 44)
    g = cairo.LinearGradient(-168, -352, 168, 0)
    g.add_color_stop_rgba(0, 0.9, 0.97, 1, 0.55); g.add_color_stop_rgba(0.5, 0.6, 0.85, 1, 0.3); g.add_color_stop_rgba(1, 0.45, 0.75, 1, 0.55)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # a duck-shaped hollow inside
    c.move_to(-90, -20); c.curve_to(-100, -110, -40, -120, -20, -130); c.curve_to(-60, -190, -10, -250, 30, -230)
    c.curve_to(70, -210, 60, -150, 30, -125); c.curve_to(90, -110, 100, -40, 80, -20); c.close_path()
    c.set_source_rgba(0.2, 0.35, 0.6, 0.35); c.fill_preserve(); c.set_source_rgba(*INK, 0.6); c.set_line_width(4); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.9)
    for (a, b, d, e, lw) in ((-140, -250, -90, -322, 13), (100, -40, 142, -100, 11)):
        c.set_line_width(lw); c.move_to(a, b); c.line_to(d, e); c.stroke()
    c.restore()


def broken_vent(c, t):
    """The vent after Ep 27: a dark hole, glowing icy blue, bars bent where the fingers pushed through."""
    glow = 0.55 + 0.25 * math.sin(t * 5)
    if TIKS[0] - 0.2 <= t < TIKS[-1] + 0.4 or t >= T_RUMBLE:
        glow = 1.0
    c.save(); c.translate(VENT_X, 30)
    rrect(c, -170, -10, 340, 110, 18); c.set_source_rgb(0.02, 0.04, 0.1); c.fill()
    gr = cairo.RadialGradient(0, 50, 5, 0, 50, 180)
    gr.add_color_stop_rgba(0, 0.6, 0.9, 1, 0.8 * glow); gr.add_color_stop_rgba(1, 0.5, 0.85, 1, 0.0)
    rrect(c, -170, -10, 340, 110, 18); c.set_source(gr); c.fill()
    # two slit eyes deep inside, only when it rumbles at the end
    k = seg(t, T_RUMBLE + 0.2, T_RUMBLE + 0.5)
    if k > 0:
        for ex in (-48, 48):
            ellipse(c, ex, 44, 46, 30 * k, (0.6, 0.95, 1), stroke=False)
            ellipse(c, ex, 44, 34, 15 * k, hexc("#9AF0FF"), lw=5)
            ellipse(c, ex, 44, 5, 13 * k, INK, stroke=False)
    c.restore()


def vent_bars(c, t):
    rum = 0.0
    if t >= T_RUMBLE:
        rum = 6 * math.sin(t * 60)
    for k in range(3):
        y = 46 + 24 * k
        c.move_to(VENT_X - 150, y)
        for i in range(4):
            x = VENT_X - 114 + 76 * i
            b = 12 * (1 if k else -1) + (rum if i % 2 else -rum)
            c.curve_to(x - 26, y, x - 24, y + b, x, y + b); c.curve_to(x + 24, y + b, x + 26, y, x + 37, y)
        c.line_to(VENT_X + 150, y)
        c.set_source_rgb(*INK); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(*hexc("#ADB5BD")); c.set_line_width(7); c.stroke()
    rrect(c, VENT_X - 160, 24, 320, 108, 16); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke_preserve()
    c.set_source_rgb(*hexc("#ADB5BD")); c.set_line_width(10); c.stroke()


def tik_finger(c, t):
    """The answer: one icy fingertip pokes out between the bars and taps them."""
    if not (TIKS[0] - 0.3 <= t < TIKS[-1] + 0.5):
        return
    out = ease_out(seg(t, TIKS[0] - 0.3, TIKS[0] - 0.05)) * (1 - ease(seg(t, TIKS[-1] + 0.2, TIKS[-1] + 0.5)))
    tap = 0.0
    for a in TIKS:
        if a - 0.1 <= t < a + 0.1:
            tap = math.sin(math.pi * seg(t, a - 0.1, a + 0.1))
    c.save(); c.rectangle(VENT_X - 160, 70, 320, 300); c.clip()
    c.save(); c.translate(VENT_X + 60, 40); finger(c, 120 * out + 26 * tap, 0.15 - 0.3 * tap, 0.4 * tap, 40); c.restore()
    c.restore()


def scene_set(c, t):
    ep27.fridge27(c)
    frost(c, t, 1.0)
    g = cairo.RadialGradient(VENT_X, 40, 0, VENT_X, 40, 1300)
    g.add_color_stop_rgba(0, 0.92, 0.98, 1, 0.75); g.add_color_stop_rgba(0.8, 0.85, 0.95, 1, 0.4); g.add_color_stop_rgba(1, 0.85, 0.95, 1, 0)
    c.rectangle(W + 400, -100, 900, TOP + 90); c.set_source(g); c.fill()
    ceiling(c, DIM)
    broken_vent(c, t)
    ep27.wall_frost(c, 40.0)
    ep27.shelf(c, TOP, ep27.EDGE + 900)
    c.rectangle(40, F + 90, 1000, 400); c.set_source_rgba(0.7, 0.85, 1, 0.18); c.fill()
    drawer_front(c)
    ep27.abyss(c)
    ep27.shelf(c, F, ep27.EDGE)
    for i in range(34):                      # icicles under the top shelf
        icicle(c, -500 + 62 * i, TOP + 33, 24 + 30 * ((i * 5) % 4), 12)
    butter_rink(c, 1.0)
    splats(c, 30.0)
    ep26.carton_back(c, 0.0)
    ep26.carton_front(c, 0.0)
    ep27.carton_beard(c, 40.0)
    ep27.ice_sheet(c, 40.0)
    empty_block(c)


# ---------------- the Duck (top shelf, under the vent) ----------------
def draw_duck(c, t):
    k = ease(seg(t, T_DUCKM, T_DUCKM + 0.5))
    clean_duck(c, DUCK_X, TOP, tilt=0.3 * k, gaze=1.2 * k, s=DUCK_S, frosty=0.6)


# ---------------- Grandma ----------------
def gran_state(t):
    """-> x, y, kw, pend (dangle angle about the cane tip, or None)"""
    hx = HANG_FEET[0]
    if t < T_HOBBLE[0]:
        mood = "stern" if t < 2.0 or t > 27 else "closed"
        look = (1, -0.6) if t < 2.3 else (1, 0.6)
        if 24.0 <= t < 27.2:
            look = (0.3, -1)
        sh = 3 if 0.5 < t < 2.0 else 0
        return GR0, TOP, dict(look=look, cane="down", mood=mood), None, sh
    if t < T_HOBBLE[1]:
        p = seg(t, *T_HOBBLE)
        return lerp(GR0, hx, ease(p)), TOP - abs(math.sin(p * math.pi * 6)) * 10, dict(look=(1, -0.3), cane="down", mood="stern", step=p * 6), None, 0
    if t < T_SPRING:
        return hx, TOP, dict(look=(0, -1), cane="up", mood="stern"), None, 0
    if t < T_HOOK:
        p = ease_out(seg(t, T_SPRING, T_HOOK))
        return hx, lerp(TOP, HANG_FEET[1], p), dict(look=(0, -1), cane="up", mood="stern"), None, 0
    dt = t - T_HOOK
    pend = 0.25 * math.exp(-dt * 2.2) * math.sin(dt * 7)
    jolt = 0
    for tt in TOKS:
        if tt <= t < tt + 0.12:
            jolt = 10 * (1 - seg(t, tt, tt + 0.12))
    mood = "closed" if t < TIKS[0] - 0.3 else "stern"
    look = (0, -1)
    bow = 0.0
    if T_NOD[0] <= t < T_NOD[1]:
        mood = "closed"
        bow = -0.22 * math.sin(math.pi * seg(t, *T_NOD) * 2) ** 2
    if t >= T_NOD[1]:
        mood = "stern"; look = (-0.4, 1)
    return hx, HANG_FEET[1] - jolt, dict(look=look, cane="up", mood=mood, bow=bow), pend, 0


def draw_gran(c, t):
    x, y, kw, pend, sh = gran_state(t)
    if sh:
        x += sh * math.sin(t * 60)
    c.save()
    if pend is not None:
        c.translate(*HOOK); c.rotate(pend); c.translate(-HOOK[0], -HOOK[1])
    c.save(); c.translate(x, y); c.scale(GSC, GSC); c.translate(-x, -y)
    grandma(c, x, y, **kw)
    c.restore()
    bowk = kw.get("bow", 0)
    crown(c, x + GRAN_HEAD[0] - 60 * bowk, y + GRAN_HEAD[1] + 30 * abs(bowk), 0.72, -0.2 + bowk)
    c.restore()


def king_icon(c, t):
    """Grandma's picture: the Ice King squeezing DOWN out of the vent, toward all of us."""
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect(c, -70, -84, 140, 26, 6); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for k in range(3):
        c.move_to(-58 + 40 * k, -78); c.line_to(-38 + 40 * k, -62); c.stroke()
    dy = 10 * math.sin(t * 4)
    c.save(); c.translate(0, dy)
    # twin ice-pop body
    for sx in (-16, 16):
        rrect(c, sx - 18, -58, 36, 92, 16); c.set_source_rgb(*KING_B if sx < 0 else KING_D); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    ellipse(c, -22, -38, 5, 12, (0.9, 0.97, 1), stroke=False)
    # crown of icicles (points down: he's coming head first)
    for k in range(5):
        x = -28 + 14 * k
        c.move_to(x - 6, 32); c.line_to(x, 32 + (16 if k % 2 else 24)); c.line_to(x + 6, 32); c.close_path()
        c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    for ex in (-12, 12):                      # glowing slit eyes
        ellipse(c, ex, 4, 8, 5, hexc("#9AF0FF"), lw=2.5)
        ellipse(c, ex, 4, 1.6, 4, INK, stroke=False)
    c.restore()
    # big arrow down
    c.set_source_rgb(*RED); c.set_line_width(9)
    c.move_to(70, -40); c.line_to(70, 30); c.stroke()
    c.move_to(52, 22); c.line_to(70, 46); c.line_to(88, 22); c.close_path(); c.fill()
    # tiny us, on a shelf, looking up
    c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(-90, 84); c.line_to(90, 84); c.stroke()
    for i, (x, col) in enumerate([(-50, hexc("#7BC043")), (-22, hexc("#F6D9A3")), (6, hexc("#FFF3BF")), (32, hexc("#A5D8FF"))]):
        ellipse(c, x, 70, 10, 14, col, lw=2.5)
        ellipse(c, x, 66, 2.5, 2.5, INK, stroke=False)


def bubble(c, t):
    s = back_out(seg(t, T_BUB, T_BUB + 0.35)) * (1 - ease(seg(t, T_GANG - 0.1, T_GANG)))
    if s <= 0.01:
        return
    c.save(); c.translate(345, 300); c.scale(S(1.4 * s), S(1.4 * s))
    ellipse(c, 0, 0, 120, 104, (1, 1, 1), lw=6)
    for (bx, by, r) in ((132, 6, 16), (160, -6, 10)):       # little puffs toward Grandma (right)
        ellipse(c, bx, by, r, r, (1, 1, 1), lw=4)
    king_icon(c, t)
    c.restore()


# ---------------- the gang ----------------
def kid_h(k):
    return (14 + 2 * PICKLE_STYLES[k]["ry"]) * PK


def dill_state(t):
    """-> mode, x, y, kw, extra. mode: stand / carry / hang / fall / lie."""
    if t < T_DASH[0]:
        kw = dict(mood="shocked" if t > T_GASP - 0.1 else "frozen", look=(-0.6, -1) if t < 4.6 else (-1, -0.2), arm="flail" if T_GASP <= t < 4.4 else "down", shake=3)
        y = F
        if T_GASP <= t < T_GASP + 0.4:
            y -= 90 * math.sin(math.pi * seg(t, T_GASP, T_GASP + 0.4))
        if t >= 4.6:
            kw.update(mood="frozen", look=(-1, 0), shake=0)
        return "stand", DI0, y, kw, None
    if t < T_DASH[1]:
        p = ease(seg(t, *T_DASH))
        return "stand", lerp(DI0, SQ0 + 60, p), F - 30 * math.sin(math.pi * p), dict(mood="angry", look=(-1, 0), arm="point_l", rot=-0.15), None
    if t < T_HOPB[1]:
        p = seg(t, *T_HOPB)
        x, y = hop((SQ0 + 60, F), (HIDE_X, F), p, 160)
        return "carry", x, y, dict(mood="shocked", look=(1, 0), arm="none" if False else "down", rot=0.2), None
    if t < T_OUT[0]:
        mood = "shocked" if (T_SQ2 <= t < T_SQ2 + 0.4) else "frozen"
        return "hide", HIDE_X, F, dict(mood=mood, look=(-1, -0.4) if t < 6.9 else (-1, 0.2), arm="down", sq=0.9, shake=4 if mood == "shocked" else 0), None
    if t < T_OUT[1]:
        p = ease(seg(t, *T_OUT))
        return "stand", lerp(HIDE_X, DI_OUT, p), F - 20 * math.sin(math.pi * p), dict(mood="smug", look=(1, -0.3), arm="cross"), "lump"
    if t < T_GRAB:
        if t < T_SQ3:
            kw = dict(mood="smug", look=(1 if int(t * 1.2) % 2 else -1, -0.4), arm="cross")
        elif t < T_SQ3 + 0.3:
            kw = dict(mood="shocked", look=(0, 0), arm="cross", shake=6)
        else:
            kw = dict(mood="sad", look=(0.2, -1), arm="down", shake=2)
        return "stand", DI_OUT, F, kw, "lump"
    if t < T_RIP:
        gx, gy = grip_point(t)
        if t < T_YOINK[0]:
            kw = dict(mood="shocked", look=(0, -1), arm="down", shake=5)
        else:
            kw = dict(mood="shocked", look=(0, 1) if t < T_SEE + 0.8 else (0.5, 1), arm="flail" if int(t * 5) % 2 else "reach")
            if pulling(t):
                kw.update(mood="angry", arm="reach")
        sw = 0.0
        if T_YOINK[0] <= t:
            sw = 0.18 * math.sin(t * 5) * (1 if t < T_JUMP[1] else 0.25)
        return "hang", gx, gy, kw, sw
    if t < T_HEAP:
        gx, gy = grip_point(T_RIP)
        p = seg(t, T_RIP + 0.1, T_HEAP)
        x = lerp(gx, 780, p); y = lerp(gy + HANG, F - 60, p * p)
        return "fall", x, y, dict(mood="shocked", look=(0, -1), arm="flail"), ease(p)
    if t < 28.0:
        return "lie", 780, F - 60, dict(mood="dizzy" if False else "frozen", look=(0, -1), arm="down"), None
    return "bare", 640, F, dict(mood="shocked", look=(0.3, -1), arm="down", shake=3), None


def lump(c, t, x, y, rot=0.0):
    """Squeak stuffed inside the parka: a wriggling bump, its chipped beak poking out between the toggles."""
    c.save(); c.translate(x, y); c.rotate(rot)
    w = 4 * math.sin(t * 13)
    ellipse(c, 24 + w, -86, 40, 34, hexc("#7048E8"), lw=5)
    ellipse(c, 14 + w, -98, 12, 7, hexc("#9775FA"), stroke=False)
    op = 0.0
    for a in (T_SQ3, 16.6, 19.9, 22.6):
        if a <= t < a + 0.45:
            op = math.sin(math.pi * seg(t, a, a + 0.45))
    c.move_to(52 + w, -96); c.line_to(80 + w + 14 * op, -92 - 10 * op); c.line_to(54 + w, -80); c.close_path()
    c.set_source_rgb(*hexc("#FF922B")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if op > 0.1:
        c.move_to(54 + w, -88); c.line_to(80 + w + 14 * op, -80 + 10 * op); c.line_to(54 + w, -80); c.close_path()
        c.set_source_rgb(*hexc("#FF922B")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.restore()


def draw_dill28(c, t):
    mode, x, y, kw, ex = dill_state(t)
    kw = dict(kw)
    if mode in ("stand", "carry"):
        draw_dill(c, t, x, y, kw)
        if ex == "lump":
            lump(c, t, x, y)
        if mode == "carry":
            scarf_bundle(c, x + 6, y - 60, 0.6 * math.sin(t * 20), 0.55)
        return
    if mode == "hide":
        sq = kw.pop("sq", 1.0)
        c.save(); c.translate(x, y); c.scale(1, sq); c.translate(-x, -y)
        draw_dill(c, t, x, y, kw)
        c.restore()
        return
    if mode == "hang":
        gx, gy = x, y
        c.save(); c.translate(gx, gy); c.rotate(ex); c.translate(-gx, -gy)
        fx, fy = gx, gy + HANG
        draw_dill(c, t, fx, fy, kw)
        lump(c, t, fx, fy)
        c.restore()
        return
    if mode == "fall":
        c.save(); lie(c, x, y, 0.8 * ex, 1, 70)
        dill(c, x, y, crown_on=False, **kw); c.restore()
        return
    if mode == "lie":
        c.save(); lie(c, x, y, 1.0, 1, 70)
        dill(c, x, y, crown_on=False, **kw); c.restore()
        stars_dizzy(c, t, x + 260, y - 120)
        return
    dill(c, x, y, crown_on=False, **kw)


def dill_feet(t):
    """World position of the hanging Dill's feet."""
    gx, gy = grip_point(t)
    _, _, _, _, sw = dill_state(t)
    return gx - HANG * math.sin(sw), gy + HANG * math.cos(sw)


def crumb_state(t):
    """-> x, y, kw, arms, lie_k, rot"""
    kw = dict(mood="scared", look=(0.4, -1), arm="down", shake=3)
    if t < T_FLING[0]:
        if T_GASP <= t < T_GASP + 0.4:
            return CR0, F - 90 * math.sin(math.pi * seg(t, T_GASP, T_GASP + 0.4)), dict(kw, arm="wave_l", look=(0, -1)), None, 0, 0.0
        if t > 4.4:
            kw.update(look=(1, 0), mood="worried")
        return CR0, F, kw, None, 0, 0.0
    if t < T_FLING[1]:
        return CR0, F, dict(mood="worried", look=(1, 0), arm="wave"), None, 0, -0.1
    if t < T_GRAB:
        kw = dict(mood="sheepish", look=(-1 if int(t * 1.4) % 2 else 1, -0.3), arm="down")
        if T_SQ1 <= t < T_SQ1 + 0.5 or T_SQ2 <= t < T_SQ2 + 0.5 or T_SQ3 <= t < T_SQ3 + 0.5:
            kw = dict(mood="scared", look=(1, 0), arm="down", shake=5)
        return CR0, F, kw, None, 0, 0.0
    if t < T_RUN[0]:
        return CR0, F, dict(mood="scared", look=(0.5, -1), arm="wave_l", shake=3), None, 0, 0.0
    if t < T_RUN[1]:
        p = ease(seg(t, *T_RUN))
        return lerp(CR0, HANG_X, p), F - abs(math.sin(p * math.pi * 3)) * 26, dict(mood="worried", look=(0.6, -1), arm="wave_l"), None, 0, 0.0
    if t < T_JUMP[1]:
        p = seg(t, *T_JUMP)
        return HANG_X, F - 90 * math.sin(math.pi * p), dict(mood="worried", look=(0, -1), arm="none"), "up", 0, 0.0
    if t < T_RIP:
        L = L_at(t)
        lift = max(0.0, L - 20)
        rot = 0.0 if lift > 10 else (0.14 if pulling(t) else 0.06)
        mood = "scared" if lift > 10 else "worried"
        return HANG_X - 0.0, F - lift, dict(mood=mood, look=(0, -1), arm="none", shake=2 if pulling(t) else 0), "up", 0, rot
    if t < T_HEAP:
        p = seg(t, T_RIP, T_HEAP)
        return lerp(HANG_X, 760, p), F, dict(mood="scared", look=(0, -1), arm="wave"), None, ease(p), 0.0
    if t < 28.0:
        return 760, F, dict(mood="dizzy", look=(0, 0), arm="down"), None, 1.0, 0.0
    return 790, F, dict(mood="scared", look=(0, -1), arm="down", shake=3), None, 0, 0.0


def draw_crumb28(c, t):
    x, y, kw, arms, k, rot = crumb_state(t)
    c.save()
    if k > 0.001:
        lie(c, x, y, k, 1, 60)
    if rot:
        c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    crumb_bitten(c, x, y, 1.0, **kw)
    if t < T_PEEP[0] or t >= 28.0:
        peep_on(c, t, x, y - 280)
    c.restore()
    if T_FLING[0] <= t < T_FLING[1]:
        p = seg(t, *T_FLING)
        sx, sy = hop((CR0 + 60, F - 160), (SQ0, F - 160), p, 200)
        scarf_flying(c, sx, sy, p, t)
    if arms == "up":                          # both arms up, hanging on to Dill's feet
        if t < T_JUMP[0] + 0.2:
            fx, fy = x + 30, y - 400
        else:
            fx, fy = dill_feet(t)
        c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for sd in (-1, 1):
            sx, sy = rotp(x, y, -rot, sd * 62, -190)
            c.move_to(sx, sy); c.line_to(fx + sd * 22, fy - 4); c.stroke()
            ellipse(c, fx + sd * 22, fy - 4, 13, 13, INK, stroke=False)


def peep_on(c, t, x, y):
    kw = dict(mood="shock", wings="hug", look=(0.5, -1))
    if T_FLING[0] <= t < T_GRAB:
        kw.update(mood="happy" if int(t * 2) % 2 else "blink", look=(1, 0), wings="down")
        if T_SQ1 <= t < T_SQ1 + 0.5 or T_SQ2 <= t < T_SQ2 + 0.5 or T_SQ3 <= t < T_SQ3 + 0.5:
            kw.update(mood="shock", wings="flap")
    if t >= 28.0:
        kw.update(mood="shock", wings="hug", look=(0, -1))
    fat_peep(c, x, y, 1.35, flap_t=t, **kw)


def peep_state(t):
    """Peep off Crumb's head: -> x, y, kw, lie"""
    if t < T_PEEP[1]:
        p = seg(t, *T_PEEP)
        cx, cy, _, _, _, _ = crumb_state(t)
        x, y = hop((cx, cy - 280), (HANG_X + 150, F), p, 140)
        return x, y, dict(mood="shock", wings="flap", look=(-1, 0)), 0.0
    if t < T_RIP:
        L = L_at(t)
        lift = max(0.0, L - 120)
        x = HANG_X + 150 - 0.3 * SL_at(t)
        kw = dict(mood="chirp" if pulling(t) else "shock", wings="flap", look=(-1, -0.4), face=-0.7)
        return x, F - lift, kw, 0.0
    if t < T_HEAP:
        p = seg(t, T_RIP, T_HEAP)
        x, y = hop((HANG_X + 150, F), (930, F - 150), p, 160)
        return x, y, dict(mood="shock", wings="flap", look=(0, -1)), 0.0
    return 930, F - 150, dict(mood="blink" if int(t * 3) % 2 else "shock", wings="down", look=(0, 0)), 0.0


def draw_peep28(c, t):
    if T_PEEP[0] <= t < 28.0:
        x, y, kw, _ = peep_state(t)
        fat_peep(c, x, y, 1.35, flap_t=t, **kw)
        if T_PEEP[1] <= t < T_RIP:            # wings gripping the back of Crumb's crust
            cx, cy, _, _, _, _ = crumb_state(t)
            c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for dy in (-120, -80):
                c.move_to(x - 40, y + dy); c.line_to(cx + 70, cy + dy - 30); c.stroke()


def squeak_state(t):
    """-> mode, x, y, rot, kw"""
    kw = dict(look=(0, -1), eyes="wide", beak=0.0)
    if t < T_FLING[1]:
        y = F - abs(math.sin(t * 8)) * 26
        kw = dict(look=(0, -1) if t < T_TURN else (0.3, -1), eyes="open", beak=0.0, tilt=0.25 if t > T_TURN else 0.0)
        if T_TURN <= t < T_TURN + 0.4:
            kw["beak"] = 0.7 * math.sin(math.pi * seg(t, T_TURN, T_TURN + 0.4))
        if t < 2.3:
            kw["look"] = (-0.6, -1)
        return "duck", SQ0, y, 0.0, kw
    if t < T_DASH[1]:
        return "bundle", SQ0, F, 0.0, None
    if t < T_RIP:
        return "hidden", 0, 0, 0, None
    if t < T_SQLAND:
        p = seg(t, T_RIP + 0.05, T_SQLAND)
        fx, fy = grip_point(T_RIP)
        x, y = hop((fx + 30, fy + 220), (850, F - 175), p, 120)
        return "duck", x, y, 4 * math.pi * ease_out(p), dict(look=(0, 0), eyes="wide", beak=0.8)
    if t < 28.0:
        op = math.sin(math.pi * seg(t, T_SQLAND, T_SQLAND + 0.4))
        return "duck", 850, F - 175, 0.0, dict(look=(0.3, 0.3), eyes="open", beak=0.8 * op, tilt=0.15)
    return "duck", 905, F, 0.0, dict(look=(0, -1), eyes="wide", beak=0.0)


def draw_squeak28(c, t):
    mode, x, y, rot, kw = squeak_state(t)
    if mode == "duck":
        c.save(); c.translate(x, y - 95); c.rotate(rot); c.translate(-x, -(y - 95))
        squeak_duck(c, x, y, SQ_S * 1.05, t=t, **kw)
        c.restore()
    elif mode == "bundle":
        wob = 0.0
        if T_SQ1 <= t < T_SQ1 + 0.45:
            wob = math.sin(seg(t, T_SQ1, T_SQ1 + 0.45) * math.pi * 4)
        scarf_bundle(c, x, y, wob)


def kid_state(i, t):
    """-> x, y, rot, mood, arms, lie_k"""
    tx = KIDX[i]
    if t < TK[i]:
        return 1560 + 100 * i, F, 0.0, "shock", "down", 0.0
    if t < TK[i] + 0.55:
        p = ease(seg(t, TK[i], TK[i] + 0.55))
        return lerp(1560 + 100 * i, tx, p), F - abs(math.sin(p * math.pi * 3)) * 30, 0.0, "shock", "march", 0.0
    if t < T_RIP:
        x = tx - (0.75 - 0.1 * i) * SL_at(t) if t > T_TUG else tx
        lift = max(0.0, L_at(t) - 150) if i == 0 else 0.0
        rot = 0.3 if pulling(t) else 0.16
        if t < T_TUG:
            rot = 0.1
        return x, F - lift, rot, "closed" if pulling(t) else "shock", "up", 0.0
    if t < T_HEAP + 0.15:
        p = seg(t, T_RIP, T_HEAP + 0.15)
        return lerp(tx, tx + 80, p), F, 0.3, "shock", "up", ease(p)
    if t < 28.0:
        return tx + 80, F, 0.0, "closed", "down", 1.0
    return 1190 + 90 * i, F, 0.0, "shock", "down", 0.0


def draw_kids(c, t):
    for i in (4, 3, 2, 1, 0):
        x, y, rot, mood, arms, k = kid_state(i, t)
        c.save()
        if k > 0.001:
            lie(c, x, y, k, 1, 40)
        c.translate(x, y); c.scale(PK, PK)
        lk = (-1, 0) if t < T_RIP else (0, -1)
        if t >= 28.0:
            lk = (-0.3, -1)
        pickle_kid(c, 0, 0, KID_K[i], look=lk, arms=arms, rot=rot, mood=mood, step=t * 2 if arms == "march" else 0.0)
        c.restore()


def chip_state(t):
    """-> x, y, kw, lie"""
    if t < T_CHIP[0]:
        return 1780, F, dict(mood="scared", arms="cover"), 0.0
    if t < T_CHIP[1]:
        p = ease_out(seg(t, *T_CHIP))
        return lerp(1780, CH_T, p), F, dict(mood="eep", arms="out", rot=-0.2), 0.0
    if t < T_RIP:
        x = CH_T - 0.4 * SL_at(t) if t > T_TUG else CH_T
        return x, F, dict(mood="scared" if pulling(t) else "eep", arms="out", rot=0.25 if pulling(t) else 0.12), 0.0
    if t < T_HEAP + 0.25:
        p = seg(t, T_RIP, T_HEAP + 0.25)
        return lerp(CH_T, CH_T + 60, p), F, dict(mood="eep", arms="up", rot=0.4 * p), 0.0
    if t < 28.0:
        return CH_T + 60, F, dict(mood="shy", arms="down", rot=0.0), 0.0
    return 1090, F, dict(mood="scared", arms="cover", rot=0.0, look=(0, -1)), 0.0


def draw_chip28(c, t):
    x, y, kw, _ = chip_state(t)
    kw = dict(kw); rot = kw.pop("rot", 0.0)
    c.save(); c.translate(x, y); c.translate(0, -70 * abs(rot)); c.rotate(rot); c.scale(CK, CK)
    draw_chip(c, t, 0, 0, kw, 1.0)
    c.restore()
    if T_RIP + 0.4 <= t < 28.0:
        stars_dizzy(c, t, x, y - 230, 60)


def chain(c, t):
    """Hands linking Crumb - Peep - pickles - Chip, so the tug reads as one long chain."""
    if not (TK[0] + 0.55 <= t < T_RIP):
        return
    px, py, _, _ = peep_state(t)
    pts = [(px + 50, py - 90)]
    for i in range(5):
        if t >= TK[i] + 0.55:
            x, y, rot, _, _, _ = kid_state(i, t)
            hy = y - kid_h(KID_K[i]) * 0.5
            pts.append((x - 40, hy)); pts.append((x + 40, hy))
    if t >= T_CHIP[1]:
        x, y, _, _ = chip_state(t)
        pts.append((x - 100, y - 90))
    c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(0, len(pts) - 1, 2):
        (a, b), (d, e) = pts[j], pts[j + 1]
        c.move_to(a, b); c.line_to(d, e); c.stroke()
        ellipse(c, (a + d) / 2, (b + e) / 2, 11, 11, INK, stroke=False)


def effort_lines(c, t, x, y):
    if pulling(t):
        for j in range(3):
            q = (t * 3 + j / 3) % 1
            c.move_to(x + 60 + 40 * q, y - 40 * j); c.line_to(x + 100 + 40 * q, y - 40 * j)
            c.set_source_rgba(1, 1, 1, 1 - q); c.set_line_width(6); c.stroke()


# ---------------- camera ----------------
KEYS = [(0.0, 560, 470, 1.35), (1.9, 520, 450, 1.4), (2.3, 560, 480, 1.35), (3.4, 680, 1000, 1.0), (4.3, 690, 1060, 1.05),
        (4.5, 720, 1160, 1.45), (5.8, 720, 1160, 1.45), (6.3, 790, 1150, 1.35), (7.5, 860, 1140, 1.35), (8.1, 870, 1150, 1.6),
        (9.8, 870, 1150, 1.7), (10.1, 860, 1100, 1.5), (10.9, 700, 960, 1.35), (11.6, 680, 1000, 1.3), (12.8, 690, 1080, 1.25),
        (13.5, 860, 1120, 1.08), (15.2, 960, 1080, 1.0), (16.0, 760, 1000, 1.35), (17.4, 720, 1010, 1.45), (18.4, 940, 1100, 1.05),
        (19.6, 940, 1060, 1.0), (20.2, 980, 1260, 1.5), (21.4, 1020, 1270, 1.55), (22.0, 820, 1060, 1.25), (23.9, 800, 1060, 1.3),
        (24.4, 880, 1180, 1.2), (25.0, 900, 1250, 1.45), (25.9, 880, 1230, 1.45), (26.7, 620, 560, 1.3), (T_DUCKM - 0.05, 560, 360, 1.45),
        (T_DUCKM + 0.2, 470, 560, 1.85), (28.0, 470, 560, 1.85), (28.4, 430, 480, 1.45), (29.6, 520, 420, 1.45), (30.2, 590, 300, 2.0),
        (32.6, 590, 290, 2.1), (33.0, 590, 250, 2.25), (34.4, 590, 250, 2.25), (35.0, 480, 320, 1.65), (T_GANG - 0.02, 470, 310, 1.7),
        (T_GANG, 870, 1220, 1.5), (T_RUMBLE - 0.02, 870, 1200, 1.6), (T_RUMBLE, 560, 210, 1.8), (END_T, 560, 120, 2.4)]
CUTS = {4.3, T_DUCKM - 0.05, T_GANG - 0.02, T_RUMBLE - 0.02}


def camera(t):
    cx, cy, z = keyed(KEYS, t)
    shakes = [(T_WHUMP, 22, 0.35), (T_GRAB, 10, 0.2), (T_YOINK[0], 14, 0.3), (T_RIP, 24, 0.4), (T_HEAP, 20, 0.35),
              (T_SPRING, 8, 0.2), (T_RUMBLE, 14, 1.3)] + [(a, 5, 0.12) for a in TOKS] + [(a, 7, 0.15) for a in TIKS]
    for (t0, q0, d) in shakes:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ---------------- the scene ----------------
def scene(c, t):
    scene_set(c, t)
    # top shelf
    draw_duck(c, t)
    draw_gran(c, t)
    # bottom shelf: Dill hiding behind the jello is drawn BEFORE the jello
    mode = dill_state(t)[0]
    if mode == "hide":
        draw_dill28(c, t)
    ep27.jello27(c, 40.0)
    if T_DASH[1] <= t < 28.0 and t >= T_OUT[0]:
        scarf_flat(c, 940, F + 8)
    if t < T_FLING[0]:
        scarf_flat(c, CR0 + 60, F + 8)
    draw_kids(c, t)
    chain(c, t)
    draw_chip28(c, t)
    draw_squeak28(c, t) if t < T_RIP else None
    if mode in ("lie", "fall"):
        draw_crumb28(c, t)
        draw_dill28(c, t)
        draw_peep28(c, t)
        draw_squeak28(c, t)
    elif mode != "hide":
        draw_peep28(c, t)
        draw_crumb28(c, t)
        draw_dill28(c, t)
        if t >= 28.0:
            draw_squeak28(c, t)
    else:
        draw_peep28(c, t); draw_crumb28(c, t)

    # effects
    if T_TUG <= t < T_RIP:
        cx, cy, _, _, _, _ = crumb_state(t)
        effort_lines(c, t, cx, cy - 200)
        x, y, _, _ = chip_state(t); effort_lines(c, t, x + 40, y - 120)
    if T_SQ3 + 0.3 <= t < T_GRAB:
        sweat(c, DI_OUT + 70, F - 300, t); sweat(c, DI_OUT - 60, F - 280, t, 0.5)
    if T_OUT[1] <= t < T_SQ3:
        notes(c, t, DI_OUT + 60, F - 260)
    if T_FLING[1] <= t < T_SQ1:
        notes(c, t, CR0 + 50, F - 250)
    if T_WHUMP <= t < T_WHUMP + 0.6:          # frost poof where the claw slams the empty shelf
        q = seg(t, T_WHUMP, T_WHUMP + 0.6)
        for j in range(10):
            a = j * 0.63
            ellipse(c, SQ0 + 200 * q * math.cos(a), F - 30 - 80 * q * abs(math.sin(a)), 30 * (1 - q) + 4, 22 * (1 - q) + 3, (0.93, 0.98, 1), lw=3)
    if T_RIP <= t < T_RIP + 0.8:              # purple scraps
        q = seg(t, T_RIP, T_RIP + 0.8)
        gx, gy = grip_point(T_RIP)
        rnd = random.Random(28)
        for j in range(10):
            a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(200, 500)
            c.save(); c.translate(gx + math.cos(a) * v * q, gy + 260 + math.sin(a) * v * q + 600 * q * q); c.rotate(q * 8 + j)
            rrect(c, -12, -7, 24, 14, 4); c.set_source_rgb(*hexc("#7048E8")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
            c.restore()
    if T_HEAP <= t < T_HEAP + 0.5:
        q = seg(t, T_HEAP, T_HEAP + 0.5)
        for j in range(8):
            a = math.pi + j * math.pi / 7
            ellipse(c, 900 + 300 * q * math.cos(a), F - 20 + 60 * q * math.sin(a), 26 * (1 - q) + 3, 18 * (1 - q) + 3, (0.93, 0.98, 1), lw=3)
    if T_DUCKM <= t < T_DUCKM + 0.8:
        q = seg(t, T_DUCKM + 0.3, T_DUCKM + 0.8)
        star(c, DUCK_X + 50, TOP - 230, 30 * math.sin(math.pi * q), t * 3, WHITE)

    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.14); c.fill()
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.45, 0.75, 1.0, 0.1); c.fill()
    # the claw, over everything below; then the bars over the claw
    draw_claw_all(c, t)
    tik_finger(c, t)
    vent_bars(c, t)
    if t >= T_HOOK:                           # Grandma hangs IN FRONT of the bars
        draw_gran(c, t)
    bubble(c, t)
    words(c, t)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("creeeak...", 760, 150, 64, ICY, 0.2, 1.1, -0.05)
    w("pat pat", DUCK_X - 10, TOP - 330, 62, WHITE, 1.15, 0.7, 0.06)
    w("...", DUCK_X + 140, TOP - 260, 80, WHITE, 1.6, 0.6)
    w("GASP!", 700, F - 560, 120, WHITE, T_GASP, 0.55, -0.05)
    w("sniff... sniff...", 780, 760, 64, ICY, 3.6, 0.8, 0.04)
    w("squeak?", SQ0 + 40, F - 330, 60, YEL, T_TURN, 0.5, 0.06)
    w("FWOOSH", SQ0 - 20, F - 420, 76, WHITE, T_FLING[0], 0.4, -0.06)
    w("mmf!", SQ0 + 20, F - 290, 64, YEL, T_FLING[1], 0.45, 0.08)
    w("sniff...", 760, F - 650, 60, ICY, 5.2, 0.6, -0.04)
    w("squeak!", SQ0 + 40, F - 300, 72, YEL, T_SQ1, 0.4, -0.08)
    w("YOINK!", SQ0 + 120, F - 470, 80, GOLD, T_DASH[0], 0.4, 0.08)
    w("WHUMP!", SQ0, F - 200, 120, WHITE, T_WHUMP, 0.5, -0.05)
    w("?", SQ0 + 120, F - 540, 110, WHITE, T_WHUMP + 0.5, 0.5)
    w("SQUEAK!", HIDE_X - 10, F - 360, 84, YEL, T_SQ2, 0.45, 0.07)
    w("fweet~", DI_OUT + 175, F - 290, 64, WHITE, T_OUT[1] + 0.1, 0.7, -0.06)
    w("tick...", 700, F - 560, 64, WHITE, 8.55, 0.4, 0.05)
    w("tock...", 700, F - 560, 64, WHITE, 9.0, 0.35, -0.05)
    w("SQUEAK!", DI_OUT + 175, F - 200, 80, YEL, T_SQ3, 0.45, 0.08)
    w("gulp.", DI_OUT - 130, F - 360, 64, WHITE, T_SQ3 + 0.35, 0.45, -0.06)
    w("YOINK!", DI_OUT, 760, 140, GOLD, T_GRAB + 0.05, 0.7, -0.06)
    w("AAAAAA!", 860, 640, 96, WHITE, 10.8, 0.75, 0.05)
    w("!!", CR0 - 100, F - 380, 110, RED, T_SEE, 0.45)
    w("HUP!", HANG_X + 210, F - 560, 92, YEL, T_JUMP[0] + 0.15, 0.45, 0.08)
    w("peep!", HANG_X + 240, F - 300, 64, YEL, T_PEEP[0] + 0.1, 0.4, -0.06)
    for i in range(5):
        w("hup!", KIDX[i], F - 300 - 30 * (i % 2), 54, YEL if i % 2 else WHITE, TK[i] + 0.4, 0.3, 0.1 if i % 2 else -0.1)
    w("eep!", CH_T, F - 330, 64, ICY, T_CHIP[1] - 0.1, 0.4, 0.08)
    w("HNNNNG!", 860, F - 470, 76, GOLD, 16.4, 0.85, -0.04)
    w("squeak!", HANG_X + 160, 820, 62, YEL, 16.6, 0.4, 0.06)
    w("creak...", 1180, F - 300, 64, ICY, 17.6, 0.6, 0.05)
    w("HNNNNNNG!!", 980, F - 520, 88, GOLD, 19.8, 1.1, 0.04)
    w("squeak!", HANG_X + 160, 760, 62, YEL, 19.9, 0.4, 0.06)
    w("creeeak", 1260, F - 420, 70, ICY, 21.3, 0.6, -0.05)
    w("squeak!", HANG_X + 160, 820, 62, YEL, 22.6, 0.4, -0.06)
    w("RIIIIP!", HANG_X + 20, 900, 140, WHITE, T_RIP, 0.7, -0.06)
    w("THUD!", 920, F - 380, 120, WHITE, T_HEAP, 0.55, 0.05)
    w("squeak!", 870, F - 440, 76, YEL, T_SQLAND, 0.5, -0.06)
    w("shhhk!", VENT_X + 160, 300, 72, ICY, 26.4, 0.6, 0.06)
    w("squeak.", DUCK_X + 150, TOP - 330, 60, YEL, T_DUCKM + 0.35, 0.6, 0.05)
    w("hm.", GR0 + 60, TOP - 330, 64, WHITE, 28.3, 0.5, -0.05)
    w("BOING!", HANG_FEET[0] + 40, TOP - 120, 90, GOLD, T_SPRING, 0.45, 0.06)
    for j, a in enumerate(TOKS):
        w("tok", VENT_X - 150 + 25 * (j % 3), 240 + 46 * (j % 2), 52, hexc("#E8C07D"), a, 0.24, -0.1 if j % 2 else 0.1)
    w("...", VENT_X + 210, 230, 90, WHITE, 32.5, 0.45)
    for j, a in enumerate(TIKS):
        w("tik", VENT_X + 150 + 30 * (j % 3), 210 + 44 * (j % 2), 58, ICY, a, 0.26, 0.1 if j % 2 else -0.1)
    w("hm.", HANG_FEET[0] + 120, 220, 64, WHITE, T_NOD[0] + 0.1, 0.6, 0.05)
    w("GASP!!", 870, F - 560, 130, WHITE, T_GANG + 0.05, 0.6, -0.05)
    w("RUMBLE", VENT_X, -50, 80, ICY, T_RUMBLE + 0.1, 0.8, 0.04)


def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    cx, cy, Z = camera(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    scene(c, t)
    c.restore()
    ep27.snow(c, t + 5, cx, cy, Z)
    if T_RIP <= t < T_RIP + 0.08:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.18); c.fill()
    if t >= END_T - 0.4:
        iris(c, W / 2 + (VENT_X - cx) * Z, H / 2 + (75 - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))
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
