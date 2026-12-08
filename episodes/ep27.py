"""FRIDGE KINGDOM — Episode 27: "The Big Chill". 40.0s, 1080x1920 @ 30fps.

Variant A (title card first, 2s).

With the vent sealed under ice, the whole fridge starts to freeze. Frost races along the bottom shelf: the fallen milk
carton grows an ice beard, the Duck freezes solid on the throne (icicle on its beak), the jello freezes mid-wobble.
Dill shouts at the cold and freezes mid-shout (Ep 19 callback); Crumb's hug and Peep's warm breath thaw him. The Jar
pickles jump down onto the jello to bounce, as always: TONK. They skid across the iced shelf, spinning toward the edge.
Everyone rushes to help and everyone slips. Only Chip can skate: to a waltz he catches them one by one, and grabs the
littlest by its sprout as it falls. Everyone cheers; he blushes, Crumb holds the scarf ready... and for once he doesn't
melt. Then the ice on the vent cracks and giant icy fingers push through the grille, groping. DUN DUN.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card, jello
from ep6 import drawer_front, pickle_kid, PICKLE_STYLES
from ep7 import confetti
from ep8 import heart
from ep9 import fat_peep, crumb_bitten
from ep10 import ceiling_vent, frost, VENT_X
from ep12 import word, hop
from ep13 import ceiling
from ep14 import clean_duck
from ep16 import keyed, butter_rink
from ep18 import lie
from ep19 import frost_shell, shards, breath_puffs, icicle, ICE_D
from ep21 import scarf_cloth, splats, JX
from ep22 import squeak_duck, scarf_flat, SQ_S
from ep23 import draw_chip, draw_dill_full
import ep26

DUR = 40.0
END_T = 38.5
T_START = 2.0
DIM = 0.3
FAT = 1.5
DUCK_S = 1.2
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
KING_B = hexc("#4DABF7")
KING_D = hexc("#1C7ED6")

# ---------------- places ----------------
DUCK_X = 290
DI0, CR0, SQ0, CH0 = 485, 690, 818, 925
CH_A = 1235                            # Chip starts on the far side of the jello
EDGE = 1720                            # the right-hand end of the bottom shelf
JT = F - 150
MX = ep26.MX
CK = 1.22                              # extra scale for Chip, the star of the episode
PK = 1.45                              # Jar pickle scale
ORD = [3, 2, 0, 4, 1]                  # who jumps when: sprout first

# ---------------- timing ----------------
FRONT = [(2.9, -500.0), (3.5, -60.0), (4.2, 130.0), (4.7, 260.0), (5.1, 400.0), (6.0, 850.0), (6.9, 985.0), (7.4, 1200.0), (8.2, 3000.0)]
T_BEARD = (3.5, 4.5)
T_DUCK = (4.75, 5.15)
T_WOB = 6.0
T_JFREEZE = 6.95
T_SHOUT = 8.45
T_FREEZE = (9.05, 9.4)
T_SEE = 9.8
T_HUG = (10.2, 10.5)
T_BREATH = (10.8, 12.35)
T_CRACK = 12.1
T_FREE = 12.55
T_LINE = 14.0
TJ = [14.85 + 0.47 * i for i in range(5)]
TL = [a + 0.4 for a in TJ]
T_RUSH = 18.2
T_SLIP = 18.75
T_EDGE = 19.8
T_CHUNK = 20.2
T_CHIP = 21.0
T_SKATE = 22.0
TC = {4: 22.6, 3: 23.35, 2: 24.1, 1: 24.85}   # order index -> when Chip catches it
CX = {4: 1230.0, 3: 1340.0, 2: 1450.0, 1: 1560.0}
T_OVER = 25.0
T_GRAB = 25.75
T_HUP = 26.7
T_ONHEAD = 27.25
T_HOME = 27.6
T_STOP = 28.35
T_HOLD = 29.3                          # everyone waits for the drip
T_DING = 31.1
T_DUCKM = 32.3                         # the Duck's one motion
T_VENT = 33.4
T_BREAK = 34.9
T_FING = (35.0, 35.7)
T_BELOW = 36.4
T_LAST = 37.4
DUNS = (37.5, 37.95)


# ---------------- title ----------------
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(0.4, *hexc("#4DABF7")); g.add_color_stop_rgb(1, *hexc("#0B2A5B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for j in range(30):
        rnd = random.Random(j)
        flake(c, (rnd.uniform(0, W) + 60 * math.sin(t * 2 + j)) % W, (rnd.uniform(0, H) + t * rnd.uniform(160, 420)) % H, rnd.uniform(10, 24), t + j, 0.9)
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 600 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        if i:
            for j in range(9):
                icicle(c, -370 + 92 * j, 8, (50 + 34 * (j % 3)) * ease(seg(t, 0.9, 1.5)), 15)
        c.restore()
    crown(c, W / 2 + 190, 460, 1.6 * back_out(seg(t, 0.6, 1.0)), 0.25)
    q = ease_out(seg(t, 0.8, 1.2))
    if q > 0:
        c.save(); c.translate(W / 2, 1030 + (1 - q) * 50)
        text(c, "Episode 27:", 0, 0, 60, WHITE, olw=10)
        text(c, "The Big Chill", 0, 105, 110, hexc("#D0EBFF"), outline=INK, olw=16); c.restore()
    c.save(); c.translate(W / 2 + 260 * math.sin(t * 3.4) * 0.7, 1690); c.scale(2.1, 2.1)
    c.scale(wide(math.cos(t * 9)), 1)
    draw_chip(c, t, 0, 0, dict(mood="happy", arms="up", breath=False), 1.0); c.restore()


# ---------------- ice ----------------
def flake(c, x, y, r, a, alpha):
    c.save(); c.translate(x, y); c.rotate(a); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(1, 1, 1, alpha); c.set_line_width(max(2.0, r * 0.2))
    for j in range(6):
        aa = j * math.pi / 3
        c.move_to(0, 0); c.line_to(math.cos(aa) * r, math.sin(aa) * r)
        c.move_to(math.cos(aa) * r * 0.55, math.sin(aa) * r * 0.55); c.line_to(math.cos(aa + 0.5) * r * 0.8, math.sin(aa + 0.5) * r * 0.8)
    c.stroke(); c.restore()


def front(t):
    return keyed(FRONT, t)[0]


def wide(v, m=0.36):
    """cos-spin that never goes paper-thin."""
    return math.copysign(max(abs(v), m), v if v else 1)


def iced(t, x, w=90):
    return seg(front(t), x, x + w)


def fridge27(c):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#4A66A0")); g.add_color_stop_rgb(1, *hexc("#2B3F73"))
    c.rectangle(-900, -800, 3600, H + 1800); c.set_source(g); c.fill()
    c.save(); c.translate(170, TOP)        # the open, empty Jar
    rrect(c, -95, -330, 190, 330, 30); c.set_source_rgba(0.8, 0.95, 0.85, 0.4); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    rrect(c, -70, -280, 22, 200, 11); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    ellipse(c, 0, -330, 92, 14, (0.85, 0.95, 0.9), lw=5)
    c.restore()


def shelf(c, y, x1):
    rrect(c, -900, y, x1 + 900, 34, 14); c.set_source_rgba(0.75, 0.9, 1.0, 0.75); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.rectangle(-900, y + 6, x1 + 890, 6); c.set_source_rgba(1, 1, 1, 0.6); c.fill()


def wall_frost(c, t):
    """Feathery frost on the back wall behind the bottom shelf, following the front."""
    fx = front(t)
    if fx < -480:
        return
    rnd = random.Random(27)
    g = cairo.LinearGradient(0, TOP + 60, 0, F)
    g.add_color_stop_rgba(0, 0.85, 0.95, 1, 0.05); g.add_color_stop_rgba(1, 0.88, 0.96, 1, 0.5)
    c.move_to(-900, F)
    c.line_to(-900, TOP + 34); c.line_to(fx - 190, TOP + 34)
    for i in range(1, 13):
        yy = lerp(TOP + 34, F, i / 12)
        c.line_to(fx - 190 + 190 * i / 12 + (34 if i % 2 else -24), yy)
    c.close_path(); c.set_source(g); c.fill()
    for i in range(100):
        x = -620 + 2780 * i / 100 + rnd.uniform(-20, 20); y = F - 30 - 600 * rnd.random()
        r = rnd.uniform(16, 38); a = rnd.uniform(0, 1)
        k = seg(fx, x + 60, x + 260)
        if k > 0.02:
            flake(c, x, y, r * back_out(k), a, 0.65)


def ice_sheet(c, t):
    """Glossy ice over the bottom shelf, up to the front."""
    fx = min(front(t), EDGE)
    if fx < -480:
        return
    c.move_to(-900, F - 8); c.line_to(fx - 30, F - 8)
    c.line_to(fx + (0 if fx >= EDGE else 24), F + 6); c.line_to(fx - 6, F + 30); c.line_to(-900, F + 30); c.close_path()
    g = cairo.LinearGradient(0, F - 8, 0, F + 30)
    g.add_color_stop_rgba(0, 0.95, 0.99, 1, 0.95); g.add_color_stop_rgba(1, 0.55, 0.8, 1, 0.9)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    rnd = random.Random(4)
    x = -600.0
    while x < fx - 90:
        ln = rnd.uniform(20, 60)
        c.move_to(x, F + 18); c.line_to(x + ln, F + 5); c.stroke()
        x += rnd.uniform(80, 150)
    x = -600
    i = 0
    while x < EDGE - 20:                     # icicles along the shelf edge
        k = iced(t, x + 40, 160)
        icicle(c, x, F + 33, (40 + 34 * ((i * 7) % 4)) * ease(k), 13)
        x += 52; i += 1
    if front(t) < EDGE + 40 and t > 2.9:     # the leading edge throws sparkles
        rr = random.Random(int(t * 30))
        for j in range(9):
            star(c, fx + rr.uniform(-60, 50), F - rr.uniform(0, 240), rr.uniform(8, 24), rr.random() * 3, (0.9, 0.97, 1))


def abyss(c):
    """Where the shelf stops: a long, dark drop."""
    g = cairo.LinearGradient(0, F + 34, 0, F + 560)
    g.add_color_stop_rgb(0, *hexc("#1B2850")); g.add_color_stop_rgb(1, *hexc("#04060F"))
    c.rectangle(1140, F + 34, 1600, 1400); c.set_source(g); c.fill()
    g = cairo.LinearGradient(EDGE, 0, EDGE + 160, 0)
    g.add_color_stop_rgba(0, 0.02, 0.03, 0.09, 0.0); g.add_color_stop_rgba(1, 0.02, 0.03, 0.09, 0.45)
    c.rectangle(EDGE, TOP + 34, 1000, F - TOP); c.set_source(g); c.fill()


def carton_beard(c, t):
    p = ease(seg(t, *T_BEARD))
    if p <= 0:
        return
    h = ep26.C_H
    top = F - h
    c.move_to(MX - 420, top + 6)             # snow along the top
    n = 14
    for i in range(n + 1):
        x = lerp(MX - 420, MX + 40, i / n)
        c.line_to(x, top - (20 + 10 * (i % 2)) * p)
    for i in range(n, -1, -1):
        c.line_to(lerp(MX - 420, MX + 40, i / n), top + (26 if i % 2 else 8) * p)
    c.close_path(); c.set_source_rgb(0.95, 0.98, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    # frosty eyebrows + moustache + a long beard of icicles round the mouth
    for j in range(9):
        x = MX - 66 + 18 * j
        ln = (150 - 11 * abs(j - 4) * 1.6) * back_out(seg(p, 0.05 * j, 0.45 + 0.06 * j))
        if ln > 4:
            c.move_to(x - 15, F - 150); c.line_to(x + 2, F - 150 + ln); c.line_to(x + 15, F - 150); c.close_path()
            c.set_source_rgb(*hexc("#D0EBFF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            c.move_to(x - 4, F - 142); c.line_to(x, F - 150 + ln * 0.6); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    q = back_out(seg(p, 0.3, 0.8))
    if q > 0.02:
        for sd in (-1, 1):
            c.save(); c.translate(MX + 6, F - 152); c.scale(sd * S(q), S(q))
            c.move_to(0, -18); c.curve_to(30, -38, 70, -22, 108, -44); c.curve_to(96, 8, 40, 22, 0, 12); c.close_path()
            c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()


def frozen_duck(c, t):
    """The Duck, frozen solid on the throne, icicle on its beak."""
    k = ease_out(seg(t, *T_DUCK))
    look = ease(seg(t, T_DUCKM + 0.25, T_DUCKM + 0.7))
    clean_duck(c, DUCK_X, F, tilt=0.0, gaze=0.5 * (1 - look) + 1.5 * look, s=DUCK_S, frosty=k)
    if k <= 0.01:
        return
    c.save(); c.translate(DUCK_X, F)
    kk = back_out(seg(t, *T_DUCK))
    c.scale(1, S(kk))
    rrect(c, -168, -352, 336, 356, 44)
    g = cairo.LinearGradient(-168, -352, 168, 0)
    g.add_color_stop_rgba(0, 0.9, 0.97, 1, 0.5); g.add_color_stop_rgba(0.5, 0.6, 0.85, 1, 0.28); g.add_color_stop_rgba(1, 0.45, 0.75, 1, 0.5)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.9)
    for (a, b, d, e, lw) in ((-140, -250, -90, -322, 13), (-138, -190, -60, -318, 7), (100, -40, 142, -100, 11)):
        c.set_line_width(lw); c.move_to(a, b); c.line_to(d, e); c.stroke()
    c.restore()
    ln = 78 * back_out(seg(t, T_DUCK[1] + 0.1, T_DUCK[1] + 0.4))
    icicle(c, DUCK_X + 6, F - 126, ln, 15)
    for j in range(3):
        q = (t * 0.8 + j / 3) % 1
        star(c, DUCK_X + (-150, 150, 90)[j], F - (330, 250, 20)[j], 24 * math.sin(math.pi * q), j + t, WHITE)


def jello27(c, t):
    """Wobbles... and freezes mid-wobble, leaning to the right like a ramp."""
    if t < T_WOB:
        sh = 0.0
    elif t < T_JFREEZE:
        q = t - T_WOB
        sh = -0.36 * math.sin(q * 2 * math.pi * 1.842) * min(1, q * 3)
    else:
        sh = -0.36
        q = t - T_JFREEZE
    tonk = 0
    for a in TL:
        if a <= t < a + 0.25:
            tonk = 4 * math.sin((t - a) * 90)
    k = seg(t, T_JFREEZE - 0.1, T_JFREEZE + 0.2)
    c.save(); c.translate(JX + tonk, F); c.transform(cairo.Matrix(1, 0, sh, 1, 0, 0))
    jello(c, 0, 0, 0)
    if k > 0:
        c.move_to(-90, 0); c.line_to(-70, -150); c.line_to(70, -150); c.line_to(90, 0); c.close_path()
        c.set_source_rgba(0.82, 0.94, 1, 0.55 * k); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        ellipse(c, 0, -152, 74, 19, (0.96, 0.99, 1), lw=6)
        c.set_source_rgba(1, 1, 1, 0.95 * k); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(10); c.move_to(-52, -50); c.line_to(-30, -112); c.stroke()
        c.set_line_width(6); c.move_to(-30, -40); c.line_to(-8, -108); c.stroke()
        for i in range(6):
            icicle(c, -62 + 25 * i, -140, (26 + 16 * (i % 3)) * k, 10)
        flake(c, 36, -60, 22, 0.3, 0.9 * k)
    c.restore()
    if k >= 1 and t < T_JFREEZE + 1.2:
        for j in range(5):
            q = seg(t, T_JFREEZE + 0.1 * j, T_JFREEZE + 0.1 * j + 0.6)
            star(c, JX - 60 + 55 * j, F - 190 + 40 * (j % 2), 30 * math.sin(math.pi * q), j, WHITE)


# ---------------- cast ----------------
def slip_k(t, t0, t1, up=99.0):
    """0 standing .. 1 flat on the ice."""
    return ease(seg(t, t0, t1)) * (1 - ease(seg(t, up, up + 0.4)))


def dill_all(t):
    sh = 3 if t < 8 else 1
    if t < T_SHOUT - 0.6:
        kw = dict(mood="frozen", look=(-1, 0) if t < 5.4 else (1, 0.2), arm="cross", shake=sh)
        y = F
        j0 = 5.15
        if j0 <= t < j0 + 0.45:               # frost under his feet
            y = F - 110 * math.sin(math.pi * seg(t, j0, j0 + 0.45)); kw.update(mood="shocked", arm="flail", look=(0, 1))
        return DI0, y, kw, 0.0, 1
    if t < T_SHOUT:
        return DI0, F, dict(mood="angry", look=(0.4, -1), arm="down", shake=3), 0.0, 1
    if t < T_FREE:
        kw = dict(mood="shocked", look=(0.4, -0.8), arm="up", shake=6 if t < T_FREEZE[0] else (4 if t > T_CRACK else 0))
        return DI0, F, kw, 0.0, 1
    if t < T_LINE:
        return DI0, F, dict(mood="frozen", look=(1, 0), arm="cross" if t > T_FREE + 0.3 else "flail", shake=9), 0.0, 1
    if t < T_HOME:                            # rushes to help; slips
        x = lerp(DI0 + 70, 830, seg(t, T_RUSH, T_SLIP + 0.25))
        k = slip_k(t, T_SLIP, T_SLIP + 0.3)
        kw = dict(mood="shocked", look=(1, 0), arm="point" if k < 0.1 else "flail")
        y = F - (abs(math.sin(t * 22)) * 20 if k == 0 and t > T_RUSH else 90 * math.sin(math.pi * seg(t, T_SLIP, T_SLIP + 0.3)))
        return x, y, kw, k, -1
    x = 425
    kw = dict(mood="proud", look=(1, 0), arm="up")
    y = F
    if t < T_HOLD:
        y -= abs(math.sin(t * 9)) * 40
    elif t < T_DING:
        kw = dict(mood="frozen", look=(1, 0.3), arm="cross")
    elif t < T_VENT:
        y -= abs(math.sin(t * 9)) * 40 * (1 - seg(t, 32, 32.3))
    else:
        kw = dict(mood="shocked", look=(0.8, -1), arm="down", shake=4)
    return x, y, kw, 0.0, 1


def draw_dill27(c, t):
    x, y, kw, k, side = dill_all(t)
    c.save()
    if k > 0.001:
        lie(c, x, y, k, side, 72)
    draw_dill_full(c, t, x, y, kw, "stand", 1.0)
    c.restore()
    if T_FREEZE[0] <= t < T_FREE:
        frost_shell(c, x, F, ease_out(seg(t, *T_FREEZE)), 0.0, t, 0.0)
        ck = seg(t, T_CRACK, T_FREE)
        if ck > 0:
            c.set_source_rgb(*ICE_D); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND)
            pts = [(40, -420), (0, -320), (70, -240), (10, -140), (60, -10)]
            pts2 = [(202, -260), (110, -250), (70, -240), (-40, -270), (-128, -210)]
            for P in (pts, pts2):
                n = 1 + int(ck * 3.99)
                c.move_to(x + P[0][0], F + P[0][1])
                for q in P[1:n + 1]:
                    c.line_to(x + q[0], F + q[1])
                c.stroke()
    shards(c, x, F, t, T_FREE)


def crumb_all(t):
    """-> x, y, kw, arms, lie_k"""
    kw = dict(mood="worried", look=(-1, 0), arm="down", shake=3)
    if t < T_SEE:
        y = F
        if t < 4.2:
            kw["look"] = (0, 0) if t < 2.8 else (-1, 0.3)
        if 5.5 <= t < 5.95:
            y = F - 130 * math.sin(math.pi * seg(t, 5.5, 5.95)); kw.update(mood="scared", look=(0, 1), arm="wave_l")
        if 5.95 <= t < 7.9:
            kw.update(look=(1, 0.2), mood="worried" if t < T_JFREEZE else "scared")
        if t > T_FREEZE[0]:
            kw.update(mood="scared")
        return CR0, y, kw, None, 0.0
    if t < T_FREE:
        p = ease(seg(t, *T_HUG))
        kw.update(mood="worried" if p < 1 else "sheepish", look=(-1, 0), arm="none" if p > 0.6 else "down", shake=2, rot=-0.06 * p)
        return lerp(CR0, DI0 + 250, p) + 4 * math.sin(t * 20) * (p >= 1), F, kw, "hug" if p > 0.6 else None, 0.0
    if t < T_LINE:
        kw.update(mood="sheepish", look=(-1, 0), shake=1)
        return DI0 + 270, F, kw, None, 0.0
    if t < T_HOME:
        x = lerp(CR0 + 50, 1010, seg(t, T_RUSH, T_SLIP + 0.5))
        k = slip_k(t, T_SLIP + 0.1, T_SLIP + 0.4)
        kw.update(mood="scared" if k < 0.5 else "dizzy", look=(1, 0), arm="wave_l", shake=0)
        if t > 21:
            kw.update(mood="scared")
        y = F - (abs(math.sin(t * 22 + 1)) * 20 if k == 0 and t > T_RUSH else 120 * math.sin(math.pi * seg(t, T_SLIP + 0.1, T_SLIP + 0.4)))
        return x, y, kw, None, k
    x, y = 545, F
    kw = dict(mood="sheepish", look=(1, 0), arm="wave_l")
    arms = None
    if t < T_HOLD:
        y -= abs(math.sin(t * 9 + 1)) * 40
    elif t < T_DING:
        p = ease(seg(t, T_HOLD, T_HOLD + 0.3))
        kw = dict(mood="worried", look=(1, 0.6), arm="none", bow=0.08 * p); arms = "scarf"; x += 12 * p
    elif t < T_VENT:
        y -= abs(math.sin(t * 9 + 1)) * 40 * (1 - seg(t, 32, 32.3))
    else:
        kw = dict(mood="scared", look=(0.5, -1), arm="down", shake=4)
    return x, y, kw, arms, 0.0


def draw_crumb(c, t):
    x, y, kw, arms, k = crumb_all(t)
    c.save()
    if k > 0.001:
        lie(c, x, y, k, -1, 60)
    crumb_bitten(c, x, y, 1.0, **kw)
    # Peep rides on Crumb's head
    if not (T_RUSH + 0.6 <= t < T_HOME):
        peep_on(c, t, x + (math.sin(kw.get("rot", 0)) * 285), y - 280)
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if arms == "hug":
        c.move_to(x - 66, y - 150); c.line_to(DI0 + 66, y - 205); c.move_to(x - 60, y - 90); c.line_to(DI0 + 50, y - 70); c.stroke()
    if arms == "scarf":                       # ready to mop
        hx, hy = x + 112, y - 24
        c.move_to(x + 66, y - 120); c.line_to(hx - 30, hy - 10); c.move_to(x - 60, y - 100); c.line_to(x - 96, y - 60); c.stroke()
        scarf_cloth(c, hx, hy, 150, 44, 0.05)


def peep_on(c, t, x, y):
    kw = dict(mood="happy", wings="hug", look=(-0.6, 0), face=0.0)
    if t < 8:
        kw.update(mood="shock" if 3.0 < t else "blink", look=(-1 if t < 5.6 else 1, 0.3))
    elif t < T_SEE:
        kw.update(mood="shock", look=(-1, 0))
    elif t < T_BREATH[0]:
        kw.update(mood="happy", look=(-1, 0.2), face=-0.6)
    elif t < T_BREATH[1]:
        kw.update(mood="chirp", wings="flap", look=(-1, 0.2), face=-0.8)
    elif t < T_LINE:
        kw.update(mood="proud", wings="down")
    elif t < T_HOME:
        kw.update(mood="shock", wings="flap", look=(1, 0))
    elif t < T_HOLD or T_DING <= t < T_VENT:
        kw.update(mood="chirp" if int(t * 5) % 2 else "happy", wings="flap", look=(1, 0))
    elif t < T_DING:
        kw.update(mood="shock", wings="down", look=(1, 0.5))
    else:
        kw.update(mood="shock", wings="hug", look=(0.5, -1))
    fat_peep(c, x + (2 * math.sin(t * 70) if t < 8 else 0), y, 1.35, flap_t=t, **kw)


def squeak_all(t):
    kw = dict(look=(-1, 0), eyes="open", beak=0.0, shiver=0.0)
    if t < 8:
        kw.update(shiver=1.0 if t < 3 else 0.5, eyes="open" if t > 2.6 else "shut")
        y = F
        if 5.8 <= t < 6.3:
            y = F - 150 * math.sin(math.pi * seg(t, 5.8, 6.3)); kw.update(eyes="wide", beak=0.9)
        elif t >= 6.3:
            kw["look"] = (1, 0)
        return SQ0, y, 0.0, kw
    if t < T_LINE:
        y = F - 16 * abs(math.sin(t * 9))
        kw.update(eyes="wide" if t < T_HUG[0] else "open", beak=0.7 if T_BREATH[0] < t < T_BREATH[1] and int(t * 4) % 2 else 0.0)
        return SQ0 + 40, y, 0.0, kw
    if t < T_HOME:
        x = lerp(SQ0, 1150, seg(t, T_RUSH - 0.1, T_SLIP + 0.7))
        if t < T_RUSH:
            return SQ0, F - 16 * abs(math.sin(t * 9)), 0.0, dict(kw, look=(1, 0))
        sp = seg(t, T_SLIP - 0.1, T_SLIP + 0.7)
        kw.update(eyes="wide", beak=0.8, look=(0, 0))
        y = F - 170 * math.sin(math.pi * sp) if sp > 0 else F - abs(math.sin(t * 18)) * 40
        return x, y, math.pi * 3 * ease_out(sp), kw
    y = F - abs(math.sin(t * 10)) * 34
    kw = dict(look=(-1, 0), eyes="open", beak=0.6 * abs(math.sin(t * 10)))
    if T_HOLD <= t < T_DING:
        y = F; kw = dict(look=(-1, 0.3), eyes="wide", beak=0.0)
    if t >= 32.0:
        y = F; kw = dict(look=(-0.3, -1), eyes="wide", beak=0.0)
        if t > T_BELOW + 0.55:
            kw["beak"] = 0.6 * math.sin(math.pi * seg(t, T_BELOW + 0.55, T_BELOW + 0.95)); kw["tilt"] = 0.22 * ease(seg(t, T_BELOW + 0.4, T_BELOW + 0.7))
    return 885, y, 0.0, kw


def draw_squeak(c, t):
    x, y, rot, kw = squeak_all(t)
    c.save(); c.translate(x, y - 95); c.rotate(rot); c.translate(-x, -(y - 95))
    squeak_duck(c, x, y, SQ_S * 1.05, t=t, **kw)
    c.restore()


# ---------------- the pickles ----------------
def kid_h(k):
    return (14 + 2 * PICKLE_STYLES[k]["ry"]) * PK


LINE_X = [940 - 98 * i for i in range(5)]


def chip_x(t):
    K = [(T_SKATE, CH0 + 0.0), (TC[4], CX[4] - 92), (TC[4] + 0.35, 1080.0), (TC[3], CX[3] - 92), (TC[3] + 0.35, 1190.0),
         (TC[2], CX[2] - 92), (TC[2] + 0.35, 1300.0), (TC[1], CX[1] - 92), (T_OVER + 0.2, 1500.0), (T_GRAB - 0.1, EDGE - 45.0)]
    if t < T_HUP:
        return keyed(K, t)[0]
    if t < T_HOME:
        return lerp(EDGE - 45, EDGE - 210, ease(seg(t, T_HUP, T_HUP + 0.4)))
    return lerp(1500, 690, ease_out(seg(t, T_HOME, T_STOP)))


def sprout_pos(t):
    """Hanging point while Chip holds it by the sprout."""
    sw = math.sin((t - T_GRAB) * 5) * 24 * math.exp(-(t - T_GRAB) * 0.8)
    return EDGE + 92 + sw, F + 300 + 34 * math.exp(-(t - T_GRAB) * 5) * math.cos((t - T_GRAB) * 22)


def kid_state(i, t):
    """i = order index -> x, y, spin(phase or None), rot, mood, arms"""
    k = ORD[i]
    if t < TJ[i]:
        x = LINE_X[i]
        sx = x - 560 * (1 - ease(seg(t, T_LINE - 0.1, T_LINE + 0.55)))
        mv = t < T_LINE + 0.55
        if i and t > TJ[i - 1]:
            sx = lerp(x, LINE_X[0], ease(seg(t, TJ[i] - 0.4, TJ[i] - 0.1)))
        return sx, TOP - (abs(math.sin(t * 14 + i)) * 14 if mv else 0), None, 0.0, "calm", "march" if mv else "down"
    topx = JX + 54
    if t < TL[i]:
        p = seg(t, TJ[i], TL[i])
        return lerp(LINE_X[0], topx, p), lerp(TOP, JT - 4, p * p) - 130 * math.sin(math.pi * p) * (1 - p), None, 0.0, "closed", "up"
    u = t - TL[i]
    if u < 0.22:                             # TONK: no bounce
        return topx, JT - 4, None, 0.0, "shock", "up"
    if u < 0.5:
        p = seg(u, 0.22, 0.5)
        return lerp(topx, 1150, p), lerp(JT, F, p * p), None, 0.9 * p, "shock", "up"
    a0 = TL[i] + 0.5
    target = EDGE - 12 if i == 0 else CX[i]
    if i == 0:
        if t < T_OVER:
            x = lerp(1150, target, ease_out(seg(t, a0, 19.9)))
            if t >= 19.9:                    # teetering on the edge
                w = math.sin((t - 19.9) * 7)
                return target - 8, F, None, 0.16 + 0.2 * w + 0.18 * seg(t, 24, T_OVER), "shock", "up"
            return x, F, t * 11, 0.1 * math.sin(t * 7), "shock", "up"
        if t < T_GRAB:
            p = seg(t, T_OVER, T_GRAB)
            return lerp(target, EDGE + 92, ease_out(min(1, p * 1.8))), F + 330 * p ** 1.8 , None, 0.4 * (1 - p), "shock", "up"
        if t < T_HUP:
            x, y = sprout_pos(t)
            return x, y, None, 0.10 * math.sin(t * 9), "shock" if t < T_GRAB + 0.4 else "calm", "up"
        if t < T_ONHEAD:
            p = seg(t, T_HUP, T_ONHEAD)
            x, y = hop((EDGE + 92, F + 300), (chip_x(t), F - 190), p, 420)
            return x, y, None, 2 * math.pi * p, "calm", "up"
        return None
    if t < TC[i]:
        wob = 60 * math.sin(t * 2.6 + i * 1.9) * (1 - seg(t, TC[i] - 0.7, TC[i])) * seg(t, a0, a0 + 1)
        x = lerp(1150, target - 40, ease_out(seg(t, a0, a0 + 1.8))) + 40 * seg(t, a0 + 1.8, TC[i]) + wob
        return x, F, t * 10 + i, 0.14 * math.sin(t * 6 + i), "shock", "up"
    # caught: joins the chain behind Chip, hand in hand
    p = ease(seg(t, TC[i], TC[i] + 0.35))
    # the newest catch is next to Chip; earlier ones shuffle back
    back = 1 + sum(ease(seg(t, TC[j], TC[j] + 0.35)) for j in (1, 2, 3, 4) if j < i)
    side = -1 if t < T_HOME else 1
    sp = 104 if t < T_HOME else 98
    cx = chip_x(t)
    tx = cx + side * (34 + sp * back)
    if t >= T_HOME:
        tx = max(tx, 960 + 92 * (back - 1)) if t > T_STOP - 0.35 else tx
        if t >= T_STOP - 0.35:
            tx = lerp(cx + (34 + sp * back), 985 + 88 * (back - 1), ease(seg(t, T_STOP - 0.35, T_STOP + 0.2)))
    x0 = CX[i]
    x, y = hop((x0, F), (tx, F), p, 250) if p < 1 else (tx, F)
    lean = -0.1 * side if t < T_STOP and not (T_OVER + 0.5 < t < T_HOME) else 0.0
    mood, arms = "calm", "march"
    if t >= T_STOP + 0.2:
        cheer = t < T_HOLD or T_DING <= t < 32
        y -= abs(math.sin(t * 9 + i)) * 36 if cheer else 0
        arms = "up" if cheer else "down"; mood = "calm" if t < T_VENT else "shock"
    elif T_OVER <= t < T_HUP + 0.2:
        mood = "shock"; lean = -0.16
    return x, y, None, (2 * math.pi * p if p < 1 else lean), mood, arms


def draw_kids(c, t):
    if t < T_LINE - 0.1:
        return
    for i in (4, 3, 2, 1, 0):
        st = kid_state(i, t)
        if st is None:
            continue
        x, y, spin, rot, mood, arms = st
        k = ORD[i]
        if T_GRAB <= t < T_HUP and i == 0:
            y += 0
        c.save(); c.translate(x, y)
        h = kid_h(k) / 2
        if rot and abs(rot) > 0.6:
            c.translate(0, -h); c.rotate(rot); c.translate(0, h); rot = 0.0
        c.scale(PK * (wide(math.cos(spin)) if spin is not None else 1), PK)
        lk = (1, 0)
        if t < T_LINE + 5 and y < F - 160: lk = (0.6, 1)
        if T_STOP < t: lk = (-1, 0) if t < T_VENT else (-0.5, -1)
        if i == 0 and T_GRAB <= t < T_HUP: lk = (-0.6, -1)
        pickle_kid(c, 0, 0, k, look=lk, arms=arms, rot=rot, mood=mood, step=t * 2 if arms == "march" and (t < T_LINE + 0.55) else 0.0)
        c.restore()
        if spin is not None:                 # whirl lines + skid marks
            c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for j in range(2):
                c.save(); c.translate(x, F - 60 - 90 * j); c.scale(80, 18); c.arc(0, 0, 1, spin + j * 2, spin + j * 2 + 1.9); c.restore(); c.stroke()


# ---------------- Chip ----------------
def chip_all(t):
    """-> x, y, kw, xscale"""
    kw = dict(mood="happy", look=(-1, 0), breath=True)
    if t < 8:
        kw.update(mood="shy", look=(-1, 0)) if t < 7.2 else kw.update(mood="happy", look=(-1, 0))
        return CH_A, F, kw, 1.0
    if t < T_LINE:
        return CH0, F, dict(mood="eep" if T_FREEZE[0] < t < T_FREE else "happy", look=(-1, 0)), 1.0
    if t < T_CHIP:
        return CH0, F, dict(mood="eep", look=(0.5, -1) if t < 17.4 else (1, 0), arms="cover" if t > 15.2 else "down"), 1.0
    if t < T_SKATE:
        u = t - T_CHIP
        if u < 0.35:
            return CH0, F, dict(mood="eep", look=(1, 0)), 1.0
        if u < 0.65:
            return CH0, F, dict(mood="shy", look=(0.2, 1.4)), 1.0          # looks down at the ice...
        return CH0, F, dict(mood="happy", arms="up" if u < 0.85 else "out", rot=-0.2 * seg(u, 0.8, 1.0)), 1.0
    x = chip_x(t)
    if t < T_OVER + 0.1:
        v = (chip_x(t + 0.03) - chip_x(t - 0.03)) / 0.06
        kw = dict(mood="happy", arms="out", rot=max(-0.3, min(0.35, v / 1600)))
        xs, y = 1.0, F
        for j in (4, 3, 2, 1):               # a twirl after every catch
            p = seg(t, TC[j] + 0.02, TC[j] + 0.4)
            if 0 < p < 1:
                xs = math.cos(2 * math.pi * p); kw.update(mood="giggle", arms="up", rot=0.0)
            if j == 2 and TC[2] - 0.45 <= t < TC[2]:                      # one big leap
                q = seg(t, TC[2] - 0.45, TC[2]); y = F - 170 * math.sin(math.pi * q); kw["rot"] = 2 * math.pi * q
        return x, y, kw, xs
    if t < T_GRAB - 0.1:
        return x, F, dict(mood="eep", look=(1, 0.6), arms="out", rot=0.35 * seg(t, T_OVER + 0.2, T_GRAB - 0.1)), 1.0
    if t < T_HUP:
        sh = 3 * math.sin(t * 50)
        return x + sh * 0.5, F, dict(mood="scared" if t < T_GRAB + 0.55 else "shy", look=(1, 1), arms="down", rot=0.42), 1.0
    if t < T_HOME:
        p = seg(t, T_HUP, T_HUP + 0.4)
        return x, F, dict(mood="giggle", arms="up", rot=0.42 * (1 - ease(p))), 1.0
    if t < T_STOP:
        return x, F, dict(mood="giggle", arms="out", rot=-0.28 * (1 - seg(t, T_STOP - 0.3, T_STOP))), 1.0
    kw = dict(mood="happy", arms="cover", blush=1.0)
    if t < T_HOLD:
        kw["arms"] = "down" if t < T_STOP + 0.35 else "cover"
    elif t < T_DING:
        kw = dict(mood="shy", look=(0, 1) if t < 30.0 else (-1 if t < 30.5 else 1, 0.6), arms="cover" if t < 30 else "down", blush=1.0)
        if t > 30.5:
            kw["arms"] = "cover" if int(t * 7) % 2 else "down"           # pats himself: tink tink
    elif t < T_VENT:
        kw = dict(mood="giggle", arms="up", blush=1.0)
        y = F - abs(math.sin((t - T_DING) * 9)) * 60 * (1 - seg(t, 32, 32.3))
        return x, y, kw, math.cos(2 * math.pi * seg(t, T_DING + 0.2, T_DING + 0.8)), 
    else:
        kw = dict(mood="scared", look=(0.4, -1), arms="cover")
    return x, F, kw, 1.0


def draw_chip27(c, t):
    x, y, kw, xs = chip_all(t)
    # swooshes on the ice
    if T_SKATE <= t < T_GRAB or T_HOME <= t < T_STOP:
        for j in range(12):
            q = t - 0.05 * j
            if q < T_SKATE or (t >= T_HOME and q < T_HOME):
                break
            a = chip_x(q); b = chip_x(q - 0.05)
            c.move_to(a, F + 14); c.line_to(b, F + 14)
            c.set_source_rgba(1, 1, 1, 0.9 * (1 - j / 12)); c.set_line_width(13 * (1 - j / 14)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            if j % 3 == 0:
                star(c, a, F - 30 - 36 * ((int(q * 20) * 7) % 5), 20 * (1 - j / 12), q * 4, WHITE)
    kw = dict(kw); rot = kw.pop("rot", 0.0)
    c.save(); c.translate(x, y)
    if abs(rot) > 0.6:
        c.translate(0, -90); c.rotate(rot); c.translate(0, 90)
    else:
        c.translate(0, -70 * abs(rot)); c.rotate(rot)
    c.scale(CK * wide(xs), CK)
    draw_chip(c, t, 0, 0, kw, 1.0)
    c.restore()
    # the save: one long arm over the edge, holding the sprout
    if T_GRAB - 0.1 <= t < T_HUP:
        sx, sy = sprout_pos(max(t, T_GRAB))
        hx, hy = sx + 22, sy - kid_h(3) - 26
        for lw, col in ((24, INK), (13, hexc("#A5D8FF"))):
            c.move_to(x + 108, F - 48); c.line_to(hx, hy); c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        ellipse(c, hx, hy, 17, 17, hexc("#D0EBFF"), lw=6)
    if t >= T_ONHEAD:                        # the littlest pickle rides on his head
        k = 3
        hy = y - 116 * 1.3 * CK
        c.save(); c.translate(x, hy + 6); c.scale(PK * 0.95, PK * 0.95)
        cheer = t < T_HOLD or T_DING <= t < 32
        pickle_kid(c, 0, 0, k, look=(0, 1) if t < T_VENT else (0.4, -1), arms="up" if cheer else "down", mood="calm" if t < T_VENT else "shock", rot=0.06 * math.sin(t * 8) if cheer else 0)
        c.restore()


def chain_hands(c, t):
    """Hand-holding lines, so the chain reads as a chain."""
    if not (TC[4] + 0.35 <= t < T_STOP):
        return
    pts = []
    for i in (1, 2, 3, 4):
        if t >= TC[i] + 0.35:
            pts.append(kid_state(i, t)[0])
    x = chip_x(t)
    side = -1 if t < T_HOME else 1
    prev = x + side * 80
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for px in pts:
        c.move_to(prev, F - 70); c.line_to(px - side * 42, F - 78)
        c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        prev = px + side * 42


# ---------------- the fingers ----------------
def finger(c, ln, spread, curl, w, shade=None):
    """One giant ice-pop-blue finger hanging from (0,0): knobbly knuckles, two joints, an icicle nail."""
    if ln < 6:
        return
    angs = (spread, spread + curl * 0.55, spread + curl * 1.5)
    pts = [(0.0, 0.0)]
    for a, f in zip(angs, (0.44, 0.32, 0.24)):
        pts.append((pts[-1][0] + math.sin(a) * ln * f, pts[-1][1] + math.cos(a) * ln * f))
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    ex, ey = pts[3]
    c.save(); c.translate(ex, ey); c.rotate(-angs[2])
    nl = min(ln * 0.3, 84)
    c.move_to(-w * 0.4, w * 0.1); c.line_to(0, w * 0.5 + nl); c.line_to(w * 0.4, w * 0.1); c.close_path()
    if shade:
        c.set_source_rgba(*shade); c.fill()
    else:
        c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.restore()

    def bones(col, wd, dx=0.0, knob=0.0):
        c.set_source_rgba(*col) if len(col) == 4 else c.set_source_rgb(*col)
        c.move_to(pts[0][0] + dx, pts[0][1])
        for p in pts[1:]:
            c.line_to(p[0] + dx, p[1])
        c.set_line_width(wd); c.stroke()
        if knob:
            for p in pts[1:3]:
                c.arc(p[0] + dx, p[1], wd / 2 + knob, 0, 2 * math.pi); c.fill()
    if shade:
        bones(shade, w, 0, 7); return
    bones(INK, w + 14, 0, 7); bones(KING_D, w, 0, 7)
    bones(KING_B, w * 0.64, -w * 0.12, 5); bones((0.88, 0.96, 1.0), w * 0.13, -w * 0.26)
    for j in (1, 2):                         # frosty knuckle creases
        c.save(); c.translate(*pts[j]); c.rotate(-angs[j]); c.set_source_rgb(*hexc("#0B4A8F")); c.set_line_width(6)
        for d in (-9, 9):
            c.move_to(-w * 0.26, d); c.curve_to(-6, d + 9, 6, d + 9, w * 0.26, d); c.stroke()
        c.restore()


def fingers(c, t, shade=None, scale=1.0):
    for i in range(4):
        x = -114 + 76 * i
        out = back_out(seg(t, T_FING[0] + 0.16 * i, T_FING[0] + 0.16 * i + 0.4))
        ln = (235, 300, 290, 225)[i] * out
        spread = 0.2 * (i - 1.5) + 0.12 * math.sin(t * 3.1)
        curl = 0.75 * math.sin(t * 6.5 + i * 0.8)
        if t >= T_LAST:                      # ... they stop. Then they all hook, and reach.
            q = ease_out(seg(t, T_LAST, T_LAST + 0.2))
            spread = lerp(spread, 0.3 * (i - 1.5), q); curl = lerp(curl, (0.6, 0.12, -0.12, -0.6)[i], q)
            ln *= 1 + 0.38 * back_out(seg(t, T_LAST + 0.1, T_LAST + 0.4))
        c.save(); c.translate(x * scale, 0); c.scale(scale, scale); finger(c, ln, spread, curl, 66, shade); c.restore()


def vent27(c, t):
    ceiling_vent(c, DIM)
    if t >= T_BREAK:
        glow = 0.6 + 0.3 * math.sin(t * 7)
        rrect(c, VENT_X - 150, 32, 300, 92, 10); c.set_source_rgb(0.02, 0.04, 0.1); c.fill()
        gr = cairo.RadialGradient(VENT_X, 70, 10, VENT_X, 70, 430)
        gr.add_color_stop_rgba(0, 0.5, 0.85, 1, 0.55 * glow); gr.add_color_stop_rgba(1, 0.5, 0.85, 1, 0)
        c.rectangle(VENT_X - 450, -400, 900, 950); c.set_source(gr); c.fill()
        c.save(); c.translate(VENT_X, 62); fingers(c, t); c.restore()
        # grille bars, bent round the knuckles
        for k in range(3):
            y = 46 + 24 * k
            c.move_to(VENT_X - 150, y)
            for i in range(4):
                x = VENT_X - 114 + 76 * i
                b = 12 * ease_out(seg(t, T_FING[0] + 0.16 * i, T_FING[0] + 0.16 * i + 0.3)) * (1 if k else -1)
                c.curve_to(x - 26, y, x - 24, y + b, x, y + b); c.curve_to(x + 24, y + b, x + 26, y, x + 37, y)
            c.line_to(VENT_X + 150, y)
            c.set_source_rgb(*INK); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(*hexc("#ADB5BD")); c.set_line_width(7); c.stroke()
        rrect(c, VENT_X - 160, 24, 320, 108, 16); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke_preserve()
        c.set_source_rgb(*hexc("#ADB5BD")); c.set_line_width(10); c.stroke()
        # icy rubble flying off
        q = t - T_BREAK
        if q < 1.3:
            rnd = random.Random(8)
            for j in range(30):
                a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(250, 900); s = rnd.uniform(18, 58)
                x = VENT_X + rnd.uniform(-230, 230) + math.cos(a) * v * q * 0.7; y = 60 + math.sin(a) * v * q * 0.6 + 1500 * q * q
                c.save(); c.translate(x, y); c.rotate(q * rnd.uniform(-9, 9) + a)
                c.move_to(-s, -s * 0.5); c.line_to(s * 0.5, -s * 0.8); c.line_to(s, s * 0.3); c.line_to(-s * 0.2, s * 0.7); c.close_path()
                c.set_source_rgb(*hexc("#BFE3FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
        return
    ep26.vent_ice(c, t + 40)
    cr = seg(t, T_VENT + 0.35, T_BREAK)
    if cr > 0:                               # three big cracks, each with a thump behind it
        rays = [[(0, 60), (70, 30), (120, 70), (190, 20), (262, 48)], [(0, 60), (-60, 96), (-130, 60), (-196, 110), (-260, 70)],
                [(0, 60), (24, 100), (-10, 128), (20, 160)], [(0, 60), (-40, 24), (-20, -4), (-60, -34)], [(0, 60), (54, 88), (96, 132), (150, 146)]]
        n = min(5, 1 + int(cr * 5))
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for r_, ray in enumerate(rays[:n]):
            for lw, col in ((15, hexc("#0B2A5B")), (6, hexc("#E7F5FF"))):
                c.move_to(VENT_X + ray[0][0], ray[0][1])
                for p in ray[1:]:
                    c.line_to(VENT_X + p[0], p[1])
                c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()


# ---------------- small effects ----------------
def breath(c, t, x, y, ph, s=1.0, d=1):
    q = (t * 0.75 + ph) % 1.0
    a = math.sin(math.pi * q)
    for dx, dy, r in ((0, 0, 24), (24, -8, 30), (52, 0, 22), (28, 12, 22)):
        c.arc(x + d * (dx + 46 * q) * s, y - 50 * q + dy * s, S(r * s * (0.5 + 0.7 * q)), 0, 2 * math.pi)
        c.set_source_rgba(0.93, 0.98, 1, 0.6 * a); c.fill()


def snow(c, t, cx, cy, z):
    for j in range(46):
        rnd = random.Random(j + 100)
        sp = rnd.uniform(90, 240)
        x = (rnd.uniform(0, W) + 50 * math.sin(t * 1.3 + j) - cx * z * 0.6) % W
        y = (rnd.uniform(0, H) + t * sp - cy * z * 0.6) % H
        c.arc(x, y, rnd.uniform(3, 8), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6 * seg(t, 2.8, 6)); c.fill()


def stars_dizzy(c, t, x, y):
    for j in range(3):
        a = t * 5 + j * 2 * math.pi / 3
        star(c, x + 74 * math.cos(a), y + 18 * math.sin(a), 20, a, GOLD)


# ---------------- camera ----------------
KEYS = [(2.0, 640, 1170, 1.45), (2.9, 640, 1170, 1.5), (3.35, 60, 1250, 1.55), (4.35, 70, 1260, 1.7),
        (4.75, 275, 1240, 1.85), (5.35, 285, 1240, 1.9), (5.8, 690, 1190, 1.35), (6.15, 985, 1270, 1.85), (7.85, 1010, 1280, 2.1),
        (8.2, 535, 1180, 1.5), (9.0, 545, 1170, 1.65), (9.6, 545, 1180, 1.65), (10.4, 620, 1140, 1.5), (12.4, 620, 1130, 1.62), (13.0, 620, 1150, 1.5), (T_LINE - 0.02, 620, 1150, 1.5),
        (T_LINE - 0.01, 740, 640, 1.5), (14.8, 830, 660, 1.5), (15.3, 985, 1200, 1.4), (16.0, 1020, 1200, 1.4), (17.2, 1100, 1220, 1.3), (18.0, 1330, 1230, 1.3), (T_RUSH - 0.01, 1330, 1230, 1.3),
        (T_RUSH, 760, 1200, 1.3), (T_SLIP + 0.3, 870, 1220, 1.32), (T_EDGE - 0.02, 880, 1230, 1.36),
        (T_EDGE - 0.01, 1600, 1330, 1.5), (T_CHUNK + 0.15, 1640, 1380, 1.5), (T_CHIP - 0.02, 1660, 1430, 1.5),
        (T_CHIP - 0.01, 925, 1310, 2.3), (21.95, 945, 1310, 2.5),
        (22.25, 1130, 1230, 1.5), (23.3, 1230, 1230, 1.5), (24.1, 1330, 1220, 1.45), (24.9, 1500, 1260, 1.4),
        (25.4, 1640, 1370, 1.5), (25.9, 1700, 1440, 1.6), (26.6, 1700, 1440, 1.75), (27.2, 1560, 1250, 1.45), (T_HOME - 0.01, 1540, 1250, 1.45),
        (T_HOME, 1080, 1190, 1.3), (28.3, 720, 1190, 1.3), (29.2, 690, 1180, 1.4), (29.7, 670, 1240, 1.95), (31.0, 675, 1230, 2.1),
        (31.3, 680, 1180, 1.4), (T_DUCKM - 0.16, 670, 1180, 1.4), (T_DUCKM + 0.04, 265, 1230, 1.95), (T_VENT - 0.02, 265, 1225, 2.1),
        (T_VENT - 0.01, 560, 210, 1.5), (T_BREAK, 560, 180, 1.75), (T_BREAK + 0.25, 560, 330, 1.45), (T_BELOW - 0.01, 560, 340, 1.5),
        (T_BELOW, 800, 1180, 1.45), (T_LAST - 0.01, 850, 1190, 1.7), (T_LAST, 560, 340, 1.45), (END_T, 560, 370, 1.75)]


def camera(t):
    cx, cy, z = keyed(KEYS, t)
    shakes = [(T_JFREEZE, 8, 0.25), (T_FREEZE[0], 10, 0.25), (T_FREE, 18, 0.35), (T_SLIP + 0.3, 14, 0.3), (T_SLIP + 0.5, 14, 0.3), (T_GRAB, 10, 0.25),
              (T_VENT + 0.35, 14, 0.25), (T_VENT + 0.75, 16, 0.25), (T_VENT + 1.15, 18, 0.25), (T_BREAK, 30, 0.5), (T_LAST + 0.1, 14, 0.4)] + [(a, 7, 0.2) for a in TL]
    for (t0, q0, d) in shakes:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ---------------- the scene ----------------
def scene(c, t):
    fridge27(c)
    frost(c, t, 1.0)
    g = cairo.RadialGradient(VENT_X, 40, 0, VENT_X, 40, 1300)
    g.add_color_stop_rgba(0, 0.92, 0.98, 1, 0.75); g.add_color_stop_rgba(0.8, 0.85, 0.95, 1, 0.4); g.add_color_stop_rgba(1, 0.85, 0.95, 1, 0)
    c.rectangle(W + 400, -100, 900, TOP + 90); c.set_source(g); c.fill()
    ceiling(c, DIM)
    wall_frost(c, t)
    shelf(c, TOP, EDGE + 900)
    c.rectangle(40, F + 90, 1000, 400); c.set_source_rgba(0.7, 0.85, 1, 0.18); c.fill()
    drawer_front(c)
    abyss(c)
    shelf(c, F, EDGE)
    for i in range(34):                      # icicles under the top shelf
        icicle(c, -500 + 62 * i, TOP + 33, (24 + 30 * ((i * 5) % 4)) * (0.3 + 0.7 * iced(t, -300 + 60 * i, 300)), 12)
    butter_rink(c, 1.0)
    splats(c, 30.0)
    ep26.carton_back(c, 0.0)
    ep26.carton_front(c, 0.0)
    carton_beard(c, t)
    ice_sheet(c, t)
    frozen_duck(c, t)
    jello27(c, t)

    # falling ice chunk: how deep is it?
    if T_CHUNK <= t < T_CHUNK + 0.75:
        q = t - T_CHUNK
        c.save(); c.translate(EDGE + 30 + 110 * q, F + 10 + 1100 * q * q); c.rotate(q * 9); s = 1
        c.move_to(-26, -14); c.line_to(16, -22); c.line_to(26, 14); c.line_to(-10, 22); c.close_path()
        c.set_source_rgb(*hexc("#D0EBFF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()

    if t < T_HOLD and not (t >= T_HOME):
        scarf_flat(c, 560, F + 8)
    late = t >= T_HOME
    if late:
        draw_squeak(c, t)
        draw_kids(c, t); chain_hands(c, t)
        draw_dill27(c, t); draw_chip27(c, t); draw_crumb(c, t)
    else:
        if t < T_CHIP and T_RUSH <= t:
            draw_chip27(c, t)
        draw_dill27(c, t) if not T_SLIP < t < T_HOME else None
        if T_SLIP < t < T_HOME:
            if t < T_CHIP:
                draw_dill27(c, t)
        if t < T_CHIP:
            draw_crumb(c, t)
            if T_RUSH + 0.6 <= t:            # Peep hovers over the pile
                fat_peep(c, 1010 - 60, F - 470 + 20 * math.sin(t * 9), 1.35, flap_t=t, mood="shock", wings="flap", look=(0.6, 1))
            draw_squeak(c, t)
        draw_kids(c, t)
        if not (T_RUSH <= t < T_CHIP):
            draw_chip27(c, t)
        chain_hands(c, t)

    # --- effects ---
    breath_puffs(c, DI0 + 205, F - 365, DI0 + 60, F - 225, t, *T_BREATH)
    if t < T_LINE:
        if t < T_SHOUT - 0.3 or t > T_FREE + 0.3:
            breath(c, t, DI0 - 20, F - 140, 0.1, 1.0, -1)
        if t < T_HUG[0]:
            breath(c, t, CR0 + 10, F - 105, 0.5)
        breath(c, t, SQ0 + 10, F - 120, 0.8, 0.9)
    if T_SLIP + 0.5 <= t < T_CHIP:
        stars_dizzy(c, t, 600, F - 190); stars_dizzy(c, t + 1, 760, F - 230)
    if T_DING <= t:
        confetti(c, t, T_DING, 690, F - 330, 50, 5)
    confetti(c, t, T_STOP, 690, F - 330, 60, 7)
    for j in range(6):
        h0 = T_STOP + 0.3 + 0.28 * j
        q = seg(t, h0, h0 + 1.2)
        if 0 < q < 1:
            heart(c, 690 + [110, 190, 70, 150, 210, 95][j], F - 300 - 190 * q, 2.0 + 0.4 * (j % 3), 1 - q ** 3)
    for j in range(8):                       # not melting: sparkling
        q = seg(t, T_DING + 0.07 * j, T_DING + 0.07 * j + 0.7)
        star(c, 690 + 190 * math.cos(j * 0.8), F - 110 + 150 * math.sin(j * 0.8), 40 * math.sin(math.pi * q), j, WHITE)
    for j in (4, 3, 2, 1):                   # tink! on each catch
        q = seg(t, TC[j], TC[j] + 0.35)
        if 0 < q < 1:
            for a in range(6):
                star(c, CX[j] - 46 + 120 * q * math.cos(a * 1.05), F - 110 + 120 * q * math.sin(a * 1.05), 26 * (1 - 0.55 * q), a, GOLD)
    if T_CHIP + 0.6 <= t < T_SKATE:
        q = seg(t, T_CHIP + 0.6, T_CHIP + 1.0)
        star(c, CH0 + 62, F - 165, 60 * math.sin(math.pi * q), t * 3, WHITE)

    # shadow of the fingers sweeping over everyone below
    if T_BELOW <= t < T_LAST:
        c.save(); c.translate(760 + 130 * math.sin((t - T_BELOW) * 3), 400); c.push_group()
        fingers(c, t, (0.02, 0.05, 0.2, 1.0), 2.5); c.pop_group_to_source(); c.paint_with_alpha(0.38); c.restore()

    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.14); c.fill()
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.45, 0.75, 1.0, 0.05 + 0.08 * seg(t, 3, 8)); c.fill()
    vent27(c, t)
    words(c, t)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("brrrrr!", 640, F - 590, 84, ICY, 2.15, 0.85, -0.05)
    w("crackle!", 90, F - 380, 78, ICY, 3.45, 0.95, -0.06)
    w("CLINK!", DUCK_X + 10, F - 430, 84, WHITE, T_DUCK[0] + 0.1, 0.5, 0.06)
    w("wobble", 910, F - 290, 54, hexc("#FFC9DE"), T_WOB + 0.1, 0.38, -0.1)
    w("wobble", 1030, F - 330, 54, hexc("#FFC9DE"), T_WOB + 0.5, 0.38, 0.1)
    w("KRK!", 1010, F - 280, 92, WHITE, T_JFREEZE, 0.75, 0.06)
    w("HYAAA-", DI0 + 30, F - 520, 110, YEL, T_SHOUT, T_FREEZE[0] - T_SHOUT, -0.05)
    w("CRACKLE!", DI0 + 30, F - 520, 88, ICY, T_FREEZE[0] + 0.02, 0.6, 0.04)
    w("!!", CR0, F - 590, 90, RED, T_SEE, 0.4)
    w("HAAAAAH", DI0 + 120, F - 600, 86, hexc("#FFC078"), T_BREATH[0], 1.2, -0.04)
    w("CRACK!", DI0 + 130, F - 600, 112, WHITE, T_FREE, 0.6, -0.06)
    w("brrr...", DI0 + 10, F - 440, 64, ICY, T_FREE + 0.7, 0.75, 0.05)
    w("hup!", 850, TOP - 330, 64, YEL, TJ[0] - 0.35, 0.5, -0.08)
    for i, a in enumerate(TL):
        w("TONK!", JX + (60 if i % 2 else 150), F - 480 + 45 * (i % 2), 84, WHITE if i % 2 else YEL, a, 0.36, 0.12 if i % 2 else -0.12)
    w("WAAAAA!", 1350, F - 400, 100, WHITE, 17.6, 0.6, -0.05)
    w("WHOOP!", 640, F - 420, 72, YEL, T_SLIP, 0.45, -0.08)
    w("THUD!", 800, F - 400, 100, WHITE, T_SLIP + 0.46, 0.5, 0.06)
    w("...tink", EDGE + 90, F + 280, 56, ICY, T_CHUNK + 0.72, 0.4, 0.06)
    w("eep!", EDGE - 110, F - 250, 62, YEL, T_EDGE + 0.1, 0.6, -0.08)
    w("ting!", CH0 + 20, F - 235, 54, WHITE, T_CHIP + 0.6, 0.4, 0.08)
    for n, j in enumerate((4, 3, 2, 1)):
        w("tink!", CX[j] - 60, F - 400 - 30 * (n % 2), 72, (YEL, WHITE)[n % 2], TC[j], 0.42, 0.1 if n % 2 else -0.1)
    w("!!!", EDGE - 210, F - 280, 100, RED, T_OVER + 0.05, 0.45)
    w("AAAAA!", EDGE + 60, F - 400, 80, WHITE, T_OVER + 0.2, 0.5, 0.1)
    w("GOTCHA!", EDGE - 20, F - 290, 100, GOLD, T_GRAB, 0.75, -0.05)
    w("HUP!", EDGE - 110, F - 380, 100, YEL, T_HUP, 0.45, 0.06)
    w("YAAAAY!", 690, F - 620, 120, GOLD, T_STOP, 0.9, -0.04)
    w("...", 700, F - 480, 80, WHITE, T_HOLD + 0.4, 0.75)
    w("tink tink", 690, F - 500, 56, ICY, 30.5, 0.55, 0.04)
    w("DING!", 690, F - 620, 130, GOLD, T_DING, 0.8, 0.05)
    w("mmf.", DUCK_X + 20, F - 400, 66, YEL, T_DUCKM + 0.35, 0.65, 0.06)
    for j, s in enumerate(("crk!", "CRRK!", "CRRRK!")):
        w(s, VENT_X + (-140, 140, 0)[j], 400 + 30 * j, 70 + 18 * j, ICY, T_VENT + 0.35 + 0.4 * j, 0.38, (-0.1, 0.1, 0)[j])
    w("KRASH!", VENT_X, 560, 124, WHITE, T_BREAK, 0.5, -0.05)
    w("squeak...?", 890, F - 350, 62, YEL, T_BELOW + 0.55, 0.45, 0.05)


def frame(c, t):
    if t < T_START:
        title_card(c, t)
        if t > 1.7:
            iris(c, W / 2, H / 2, lerp(1200, 0, ease(seg(t, 1.7, 2.0))))
        return
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    cx, cy, Z = camera(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    scene(c, t)
    c.restore()
    snow(c, t, cx, cy, Z)
    if t < T_START + 0.3:
        iris(c, W / 2, H / 2, lerp(0, 1300, ease(seg(t, T_START, T_START + 0.3))))
    for t0 in (T_FREE, T_BREAK):
        if t0 <= t < t0 + 0.1:
            c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.16); c.fill()
    if t >= END_T - 0.4:
        iris(c, W / 2 + (VENT_X - cx) * Z, H / 2 + (330 - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))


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
