"""FRIDGE KINGDOM — Episode 29: "The Visitor". 40.0s, 1080x1920 @ 30fps.

Variant A (title card first): 2s "FRIDGE KINGDOM" title card, then the story.

Straight on from Ep 28: the vent rumbles, its bent grille rattles and pops off (CLANG!), and Grandma Gherkin rides
it down onto the top shelf. A jagged icicle crown pokes down out of the hole, then two glowing slit eyes, a frosty
nose, a mouth and an icicle beard: the Ice King, coming down head first, upside down... and he gets stuck at the
shoulders (KRUNCH). His arms pop out and flail. First full look; everyone GASPs. Everyone hides (Crumb, Peep, Squeak
and Chip behind the frozen jello, the Jar pickles in the milk carton) except Dill, parka-less and shivering, who
marches out alone and declares war (a fanfare that splutters). The King breathes on him: WHOOSH, Dill freezes into an
ice statue, sword up. When the frost clears, the Duck is sitting on the statue's head (nobody saw it move). The King's
eyes light up like searchlights and sweep the shelf... and Squeak pops up behind the jello (squeak!). The beams snap
onto it. The King opens his mouth wide... and his face scrunches up, a tear welling. A roar, or a sob?
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import drawer_front, grandma, pickle_kid, PICKLE_STYLES
from ep9 import fat_peep, crumb_bitten
from ep10 import frost, VENT_X
from ep12 import word, hop
from ep13 import ceiling, GRAN_HEAD
from ep14 import clean_duck
from ep16 import keyed, butter_rink
from ep18 import lie
from ep19 import frost_shell, icicle, ICE_D
from ep21 import splats, JX
from ep22 import squeak_duck, SQ_S
from ep23 import draw_chip
import ep26
import ep27
from ep27 import finger, flake, KING_B, KING_D
import ep28

DUR = 40.0
END_T = 38.5
T_START = 2.0
DIM = 0.3
F = FLOOR
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
YEL = hexc("#FFE066")
ICY = hexc("#A5D8FF")
GLOW = hexc("#9AF0FF")
KING_M = hexc("#339AF0")
GSC = 1.35
PK = 1.45
CK = 1.22
HOLE_Y = 130                           # bottom edge of the vent hole
KS = 1.15                              # the King is drawn this much bigger (too wide for the hole: that's why he's stuck)

# ---------------- places ----------------
DUCK_X = 430                           # the Duck, top shelf, under the vent (until it turns up on Dill)
GR_LAND = 700
GR_HOME = 250
DI0 = 640
DI_W = 600                             # where Dill declares war
CR0, SQ0, CH0 = 790, 905, 1090
KIDX0 = [1190 + 90 * i for i in range(5)]
HIDE_C, HIDE_CH = 225, 365                  # inside the (see-through) empty ice block: Crumb (+Peep), Chip
HIDE_S = JX                                 # Squeak crouches behind the jello
BLOCK_K = 0.8
STATUE_TOP = F - 420

# ---------------- timing ----------------
T_RATTLE = (2.5, 3.4)
T_POP = 3.5
T_LAND = 4.05
T_HOBBLE = (4.6, 5.9)
T_CROWN = 4.9
T_STUCK = 9.0
T_ARMS = 9.55
GRUNTS = [10.3, 11.3]
T_GASP = 12.15
T_HIDE = (14.0, 15.1)
T_KIDS = (14.0, 15.3)
T_ALONE = 15.35
T_MARCH = (16.0, 17.0)
T_WAR = 17.2
T_FANFARE = 18.2
T_BLINK = 19.6
T_INHALE = (20.2, 21.2)
T_BLOW = (21.25, 22.6)
T_FREEZE = (21.75, 22.15)
T_CLEAR = 22.7
T_DUCK = 23.0                          # cut: the Duck is on the statue
T_DUCKM = 24.0
T_BEAM = 25.0
T_SQPOP = 28.7
T_SNAP = 29.0
T_WIDE = 30.2
T_OPEN = (31.0, 32.0)
T_SCRUNCH = 33.4
T_HIC = 35.2
DUNS = (37.5, 37.95)

DK = [(0.0, -260.0), (T_CROWN, -200.0), (5.7, -40.0), (6.3, -40.0), (7.0, 120.0), (7.7, 120.0), (8.5, 320.0), (T_STUCK, 400.0)]


def D_at(t):
    """How far the top of the King's (upside-down) head hangs below the vent hole."""
    if t < T_STUCK:
        return keyed(DK, t)[0]
    d = 400 + 18 * math.exp(-(t - T_STUCK) * 5) * math.cos((t - T_STUCK) * 22)
    for g in GRUNTS:
        if g <= t < g + 0.6:
            d += 22 * math.sin(math.pi * seg(t, g, g + 0.6)) * math.sin((t - g) * 40)
    return d


# ---------------- title ----------------
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(0.4, *hexc("#4DABF7")); g.add_color_stop_rgb(1, *hexc("#0B2A5B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for j in range(30):
        rnd = random.Random(j)
        flake(c, (rnd.uniform(0, W) + 60 * math.sin(t * 2 + j)) % W, (rnd.uniform(0, H) + t * rnd.uniform(160, 420)) % H, rnd.uniform(10, 24), t + j, 0.9)
    # the King's crown poking down from the top of the card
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
        text(c, "Episode 29:", 0, 0, 60, WHITE, olw=10)
        text(c, "The Visitor", 0, 105, 120, hexc("#D0EBFF"), outline=INK, olw=16); c.restore()
    c.save(); c.translate(W / 2 + 200 * math.sin(t * 3.4), 1700 - abs(math.sin(t * 7)) * 50)
    squeak_duck(c, 0, 0, 1.6, t=t, look=(0, -1), eyes="wide", beak=0.6 * max(0, math.sin(t * 7)))
    c.restore()


# ---------------- the Ice King ----------------
def king_crown(c, s=1.0):
    """Jagged icicle crown, upside down (spikes point DOWN). Origin = crown band centre."""
    c.save(); c.scale(s, s)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(-150, 0)]
    for k in range(7):
        x0 = -150 + 300 * k / 7
        ln = (70, 105, 80, 120, 80, 105, 70)[k]
        pts += [(x0 + 300 / 14, ln)]
        pts += [(x0 + 300 / 7, 18)]
    pts[-1] = (150, 0)
    c.move_to(-150, -26)
    for p in pts:
        c.line_to(*p)
    c.line_to(150, -26); c.close_path()
    g = cairo.LinearGradient(0, -26, 0, 120)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(1, *hexc("#A5D8FF"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for k, x in enumerate((-90, 0, 90)):                       # ice gems on the band
        ellipse(c, x, -8, 14, 11, hexc("#74C0FC") if k != 1 else GLOW, lw=4)
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-110, 10); c.line_to(-100, 50); c.stroke()
    c.restore()


def king_face(t):
    """-> dict of face controls: look (sx, sy screen), slit (0 slit .. 1 round), squeeze, mouth, puff, glow, brow."""
    f = dict(look=(0.0, 0.0), slit=0.0, squeeze=0.0, mouth=0.0, puff=0.0, glow=0.0, brow=0.0, wob=0.0, tear=0.0, blink=0.0)
    if t < T_STUCK:
        f["look"] = (0.4 * math.sin(t * 2.5), 0.6)
    elif t < T_GASP:
        f["look"] = (0.7 * math.sin(t * 3.2), 0.3)
        for g in GRUNTS:
            if g <= t < g + 0.6:
                f["squeeze"] = 0.8 * math.sin(math.pi * seg(t, g, g + 0.6)); f["brow"] = -1
    elif t < T_WAR:
        f["look"] = (0.6 if int(t * 1.5) % 2 else -0.6, 0.8)
        if t > T_GASP:
            f["slit"] = 0.0
    elif t < T_INHALE[0]:
        f["look"] = (0.15, 1.0)
        f["brow"] = -0.6 if t > T_FANFARE else 0.0
        if T_BLINK <= t < T_BLINK + 0.35:
            f["blink"] = math.sin(math.pi * seg(t, T_BLINK, T_BLINK + 0.35))
    elif t < T_BLOW[1]:
        f["look"] = (0.15, 1.0)
        f["puff"] = ease(seg(t, *T_INHALE)) * (1 - ease(seg(t, T_BLOW[0], T_BLOW[0] + 0.3)))
        f["mouth"] = 0.45 * ease(seg(t, T_BLOW[0], T_BLOW[0] + 0.2)) * (1 - ease(seg(t, T_BLOW[1] - 0.3, T_BLOW[1])))
        f["brow"] = -0.6
    elif t < T_BEAM:
        f["look"] = (0.15, 1.0)
    elif t < T_SNAP:
        f["glow"] = ease(seg(t, T_BEAM, T_BEAM + 0.4))
        f["look"] = (beam_target(t)[0] - VENT_X) / 600.0, 1.0
    elif t < T_OPEN[0]:
        f["glow"] = 1.0
        f["look"] = ((beam_target(t)[0] - VENT_X) / 600.0, 1.0)
        f["slit"] = ease(seg(t, T_WIDE + 0.2, T_WIDE + 0.6))
        f["brow"] = 0.6 * ease(seg(t, T_WIDE + 0.2, T_WIDE + 0.6))
    else:
        f["glow"] = 1.0 - ease(seg(t, T_OPEN[0], T_OPEN[0] + 0.5))
        f["look"] = (0.4, 1.0)
        f["slit"] = 1.0 - ease(seg(t, T_OPEN[0], T_OPEN[1]))
        f["mouth"] = ease(seg(t, *T_OPEN))
        f["puff"] = 0.5 * ease(seg(t, *T_OPEN))
        f["brow"] = -0.6 * ease(seg(t, *T_OPEN))
        if t >= T_SCRUNCH:
            k = ease(seg(t, T_SCRUNCH, T_SCRUNCH + 0.5))
            f["squeeze"] = k
            f["brow"] = lerp(-0.6, 1.0, k)
            f["mouth"] = lerp(1.0, 0.75, k)
            f["wob"] = k
            f["tear"] = ease(seg(t, 34.3, 36.6))
    return f


def king_arm(c, t, side, D):
    """One dangling arm from the edge of the hole. side -1 = left, 1 = right."""
    k = back_out(seg(t, T_ARMS, T_ARMS + 0.35))
    if k <= 0.01:
        return
    fl = 0.0
    if t < T_GASP:
        fl = math.sin(t * 9 + side) * 0.7
    elif t < T_WAR:
        fl = 0.25 * math.sin(t * 2 + side)
    for g in GRUNTS:
        if g <= t < g + 0.6:
            fl = -0.9 * side * math.sin(math.pi * seg(t, g, g + 0.6))   # push up against the ceiling
    if T_OPEN[0] <= t:
        fl = 0.15 * math.sin(t * 3 + side)
    hx = side * (240 + 70 * fl) * k + VENT_X
    hy = HOLE_Y + (330 - 160 * abs(fl) * (1 if fl * side < 0 else 0.3)) * k
    x0 = VENT_X + side * 150
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx, lw, col in ((0, 96, INK), (0, 80, KING_D), (-14 * side, 38, KING_B), (-24 * side, 9, (0.88, 0.96, 1.0))):
        c.move_to(x0 + dx, HOLE_Y - 30); c.curve_to(x0 + side * 120 + dx, HOLE_Y + 40, hx + dx, hy - 150, hx + dx, hy)
        c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    # hand
    c.save(); c.translate(hx, hy); c.scale(0.62, 0.62)
    ellipse(c, 0, 30, 100, 70, KING_D, lw=9)
    ellipse(c, -26 * side, 18, 46, 30, KING_B, stroke=False)
    for i in range(4):
        x = -78 + 52 * i
        ln = (140, 175, 170, 130)[i]
        c.save(); c.translate(x, 80); finger(c, ln, 0.15 * (i - 1.5), 0.5 * math.sin(t * 6 + i) * (1 if t < T_GASP else 0.3), 46); c.restore()
    c.restore()


def king(c, t):
    D = D_at(t)
    if D < -230:
        return
    f = king_face(t)
    Hb = HOLE_Y + D                                         # (unscaled) y of the top of his head (it points down)
    c.save()
    c.rectangle(-900, 62, 3600, 3000); c.clip()
    c.translate(VENT_X, HOLE_Y); c.scale(KS, KS); c.translate(-VENT_X, -HOLE_Y)
    # arms behind the head
    for sd in (-1, 1):
        king_arm(c, t, sd, D)
    c.save(); c.translate(VENT_X, Hb)
    sh = 0.0
    if T_STUCK <= t < T_GASP:
        sh = 0.04 * math.sin(t * 2.3)
    c.rotate(sh)
    px = 1 + 0.12 * f["puff"]
    c.scale(px, 1)
    # the two fused bars (upside down: the rounded ends are at the bottom)
    for sx, col, ext in ((-84, KING_B, 0), (84, KING_M, 26)):
        top = -D - 60
        c.move_to(sx - 86, top); c.line_to(sx - 86, -86 + ext)
        c.arc_negative(sx, -86 + ext, 86, math.pi, 0)
        c.line_to(sx + 86, top); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        # frosty bevel
        c.set_source_rgba(0.93, 0.98, 1, 0.85); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(sx - 64, top); c.line_to(sx - 64, -90 + ext); c.stroke()
        c.set_line_width(6); c.new_path(); c.arc(sx, -86 + ext, 64, math.pi * 0.62, math.pi * 0.92); c.stroke()
    # frost freckles
    for (fx, fy) in ((-130, -250), (-40, -330), (120, -300), (150, -200), (-150, -150)):
        ellipse(c, fx, fy, 9, 7, (0.9, 0.97, 1), stroke=False)
    # crown on the top of his head (pointing down)
    c.save(); c.translate(0, -18); king_crown(c, 1.0); c.restore()
    # bushy frost brows (below the eyes, since he's upside down); brow > 0 = sad, < 0 = cross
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
            for j in range(3):                           # squeeze creases
                c.set_line_width(6)
                c.move_to(ex + 48 * sd, ey - 30 + 30 * j); c.line_to(ex + 66 * sd, ey - 36 + 36 * j); c.stroke()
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
        ellipse(c, ix, iy, 32, min(32, oh - 4), GLOW if f["glow"] < 0.5 else (0.85, 1, 1), lw=4)
        pw = lerp(6, 22, f["slit"])
        ellipse(c, ix, iy, pw, min(26, oh - 8), INK, stroke=False)
        ellipse(c, ix - 10, iy - 10, 6, 6, WHITE, stroke=False)
    # icy nose on the seam
    ellipse(c, 0, -222, 34, 30, hexc("#A5D8FF"), lw=6)
    ellipse(c, -10, -230, 10, 8, WHITE, stroke=False)
    # mouth (above the nose, he's upside down)
    my = -290
    m = f["mouth"]
    if m < 0.05:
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
        # ice-cube teeth along the bottom of the opening (his upper teeth)
        for j in (-1, 1):
            rrect(c, j * mw * 0.35 - 16, my + mh * 0.62, 32, 26 * min(1, m * 1.5), 5)
            c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # icicle beard, frozen stiff, pointing UP from his chin to the vent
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
    # tear welling at the corner of his eye (falls DOWN, toward the crown)
    if f["tear"] > 0.01:
        k = f["tear"]
        tx, ty = -128, -138 + 40 * k
        c.save(); c.translate(tx, ty); c.scale(S(0.4 + 0.8 * k), S(0.4 + 0.8 * k))
        c.move_to(0, -30); c.curve_to(22, -4, 26, 22, 0, 30); c.curve_to(-26, 22, -22, -4, 0, -30); c.close_path()
        c.set_source_rgba(0.75, 0.92, 1, 0.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        ellipse(c, -6, 4, 6, 8, WHITE, stroke=False)
        c.restore()
    c.restore()
    # ragged frost cape bunched in the hole (that's where he's stuck)
    if D > 300:
        c.move_to(VENT_X - 190, HOLE_Y - 40)
        for k in range(13):
            c.line_to(VENT_X - 190 + 380 * k / 12, HOLE_Y + 10 + (28 if k % 2 else 4) + 4 * math.sin(t * 6 + k))
        c.line_to(VENT_X + 190, HOLE_Y - 40); c.close_path()
        c.set_source_rgb(0.95, 0.98, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()


def beam_target(t):
    """Where the King's searchlight eyes point on the bottom shelf."""
    keys = [(T_BEAM, 120.0), (25.9, 130.0), (26.6, DI_W), (27.3, DI_W), (28.1, JX), (28.6, 1100.0), (T_SNAP - 0.05, 1060.0),
            (T_SNAP + 0.1, HIDE_S)]
    return keyed(keys, t)[0], F - 200


def beams(c, t):
    if not (T_BEAM <= t < T_OPEN[0] + 0.5):
        return
    k = ease(seg(t, T_BEAM, T_BEAM + 0.4)) * (1 - ease(seg(t, T_OPEN[0], T_OPEN[0] + 0.5)))
    tx, ty = beam_target(t)
    D = D_at(t)
    for sd in (-1, 1):
        ex, ey = VENT_X + KS * 80 * sd, HOLE_Y + KS * (D - 160)
        c.move_to(ex - 24, ey); c.line_to(tx + 40 * sd - 170, ty + 220); c.line_to(tx + 40 * sd + 170, ty + 220); c.line_to(ex + 24, ey); c.close_path()
        g = cairo.LinearGradient(ex, ey, tx, ty)
        g.add_color_stop_rgba(0, 0.7, 0.97, 1, 0.55 * k); g.add_color_stop_rgba(1, 0.7, 0.97, 1, 0.22 * k)
        c.set_source(g); c.fill()
    c.save(); c.translate(tx, F - 4); c.scale(1, 0.2)
    c.new_path(); c.arc(0, 0, 220, 0, 2 * math.pi); c.set_source_rgba(0.8, 1, 1, 0.35 * k); c.fill(); c.restore()


# ---------------- set ----------------
def hole(c, t):
    """The vent with its grille gone: a dark hole glowing icy blue."""
    glow = 0.7 + 0.25 * math.sin(t * 5)
    c.save(); c.translate(VENT_X, 30)
    rrect(c, -170, -10, 340, 110, 18); c.set_source_rgb(0.02, 0.04, 0.1); c.fill()
    gr = cairo.RadialGradient(0, 50, 5, 0, 50, 200)
    gr.add_color_stop_rgba(0, 0.6, 0.9, 1, 0.8 * glow); gr.add_color_stop_rgba(1, 0.5, 0.85, 1, 0.0)
    rrect(c, -170, -10, 340, 110, 18); c.set_source(gr); c.fill()
    if t < T_POP + 0.6:                                     # the eyes, deep inside, before he comes down
        for ex in (-48, 48):
            ellipse(c, ex, 44, 46, 30, (0.6, 0.95, 1), stroke=False)
            ellipse(c, ex, 44, 34, 15, GLOW, lw=5)
            ellipse(c, ex, 44, 5, 13, INK, stroke=False)
    c.restore()


def hole_rim(c):
    rrect(c, VENT_X - 172, 22, 344, 112, 18); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()


def grille_state(t):
    """-> (dx, dy, rot) of the grille relative to its place in the vent."""
    if t < T_POP:
        r = 0.0
        if T_RATTLE[0] <= t:
            r = 5 * math.sin(t * 55)
        return r, 0.0, 0.0
    if t < T_LAND:
        p = seg(t, T_POP, T_LAND)
        return lerp(0, GR_LAND - VENT_X + 120, p), -60 * math.sin(math.pi * p) + (TOP - 54 - 75) * p * p, 0.9 * p
    b = 14 * math.exp(-(t - T_LAND) * 6) * abs(math.sin((t - T_LAND) * 25))
    return GR_LAND - VENT_X + 120, TOP - 54 - 75 - b, 0.9 + 0.12 * math.exp(-(t - T_LAND) * 4) * math.sin((t - T_LAND) * 18)


def grille(c, t):
    dx, dy, rot = grille_state(t)
    c.save(); c.translate(VENT_X + dx, 75 + dy); c.rotate(rot); c.translate(-VENT_X, -75)
    ep28.vent_bars(c, 0.0)
    c.restore()


def scene_set(c, t):
    ep27.fridge27(c)
    frost(c, t, 1.0)
    g = cairo.RadialGradient(VENT_X, 40, 0, VENT_X, 40, 1300)
    g.add_color_stop_rgba(0, 0.92, 0.98, 1, 0.75); g.add_color_stop_rgba(0.8, 0.85, 0.95, 1, 0.4); g.add_color_stop_rgba(1, 0.85, 0.95, 1, 0)
    c.rectangle(W + 400, -100, 900, TOP + 90); c.set_source(g); c.fill()
    ceiling(c, DIM)
    hole(c, t)
    ep27.wall_frost(c, 40.0)
    ep27.shelf(c, TOP, ep27.EDGE + 900)
    c.rectangle(40, F + 90, 1000, 400); c.set_source_rgba(0.7, 0.85, 1, 0.18); c.fill()
    drawer_front(c)
    ep27.abyss(c)
    ep27.shelf(c, F, ep27.EDGE)
    for i in range(34):
        icicle(c, -500 + 62 * i, TOP + 33, 24 + 30 * ((i * 5) % 4), 12)
    butter_rink(c, 1.0)
    splats(c, 30.0)
    ep26.carton_back(c, 0.0)


# ---------------- Grandma ----------------
def gran_state(t):
    """-> x, y, kw, pend"""
    hx, hy = ep28.HANG_FEET
    if t < T_POP:
        sw = 0.03 * math.sin(t * 55) if T_RATTLE[0] <= t else 0.0
        return hx, hy, dict(look=(0, -1), cane="up", mood="stern"), sw
    if t < T_LAND:
        dx, dy, rot = grille_state(t)
        return hx + dx * 0.9, hy + (TOP - hy) * seg(t, T_POP, T_LAND) ** 2 - 40 * math.sin(math.pi * seg(t, T_POP, T_LAND)), dict(look=(0, -1), cane="up", mood="stern"), 0.3 * math.sin(t * 9)
    if t < T_HOBBLE[0]:
        return GR_LAND, TOP, dict(look=(-0.3, -1), cane="down", mood="closed"), 0.0
    if t < T_HOBBLE[1]:
        p = seg(t, *T_HOBBLE)
        return lerp(GR_LAND, GR_HOME, ease(p)), TOP - abs(math.sin(p * math.pi * 7)) * 10, dict(look=(-1, 0), cane="down", mood="stern", step=p * 7), 0.0
    look = (1, -0.6)
    mood = "stern"
    if T_OPEN[0] <= t:
        mood = "closed"; look = (1, -0.3)
    return GR_HOME, TOP, dict(look=look, cane="down", mood=mood), 0.0


def draw_gran(c, t):
    x, y, kw, pend = gran_state(t)
    c.save()
    if pend:
        c.translate(x, y - 300); c.rotate(pend); c.translate(-x, -(y - 300))
    c.save(); c.translate(x, y); c.scale(GSC, GSC); c.translate(-x, -y)
    grandma(c, x, y, **kw)
    c.restore()
    crown(c, x + GRAN_HEAD[0], y + GRAN_HEAD[1], 0.72, -0.2)
    c.restore()
    if T_LAND <= t < T_HOBBLE[0]:
        ep28.stars_dizzy(c, t, x - 20, y - 300, 55)


# ---------------- the Duck ----------------
def draw_duck(c, t):
    if t < T_STUCK:
        clean_duck(c, DUCK_X, TOP, s=1.2, frosty=0.6)
    elif t >= T_FREEZE[1]:
        k = ease(seg(t, T_DUCKM, T_DUCKM + 0.5)) * (1 - ease(seg(t, T_DUCKM + 1.6, T_DUCKM + 2.0)))
        clean_duck(c, DI_W + 30, STATUE_TOP + 6, gaze=-1.2 * k, s=0.95, frosty=1.0)


# ---------------- Dill ----------------
def dill_state(t):
    """-> x, y, kw"""
    if t < T_GASP:
        kw = dict(mood="shocked" if t > T_STUCK else "frozen", look=(-0.3, -1), arm="down", shake=3)
        return DI0, F, kw
    if t < T_GASP + 0.5:
        return DI0, F - 100 * math.sin(math.pi * seg(t, T_GASP, T_GASP + 0.5)), dict(mood="shocked", look=(-0.3, -1), arm="flail")
    if t < T_ALONE:
        return DI0, F, dict(mood="shocked", look=(-0.3, -1), arm="down", shake=4)
    if t < T_MARCH[0]:
        lk = (1, 0) if t < T_ALONE + 0.3 else (-1, 0)
        return DI0, F, dict(mood="sad", look=lk, arm="cross", shake=5)
    if t < T_MARCH[1]:
        p = seg(t, *T_MARCH)
        return lerp(DI0, DI_W, p), F - abs(math.sin(p * math.pi * 4)) * 24, dict(mood="angry", look=(-0.2, -1), arm="down")
    if t < T_FREEZE[0]:
        arm = "up"
        y = F
        if T_WAR <= t < T_WAR + 0.4:
            y -= 60 * math.sin(math.pi * seg(t, T_WAR, T_WAR + 0.4))
        mood = "angry" if t < T_BLINK else ("proud" if t < T_INHALE[0] else "shocked")
        if T_INHALE[0] <= t:
            arm = "up"
        return DI_W, y, dict(mood=mood, look=(-0.1, -1), arm=arm, shake=0 if t < T_INHALE[0] else 3)
    return DI_W, F, dict(mood="shocked", look=(-0.1, -1), arm="up")


def draw_dill29(c, t):
    x, y, kw = dill_state(t)
    dill(c, x, y, crown_on=False, **kw)
    if t >= T_FREEZE[0]:
        frost_shell(c, x, F, ease_out(seg(t, *T_FREEZE)), ease(seg(t, T_FREEZE[1], T_FREEZE[1] + 0.4)), t, 0.0)


# ---------------- the others ----------------
def crumb_state(t):
    """-> x, y, kw, sc"""
    kw = dict(mood="scared", look=(-0.4, -1), arm="down", shake=3)
    if t < T_GASP:
        return CR0, F, kw, 1.0
    if t < T_GASP + 0.5:
        return CR0, F - 120 * math.sin(math.pi * seg(t, T_GASP, T_GASP + 0.5)), dict(kw, arm="wave_l", look=(-0.3, -1)), 1.0
    if t < T_HIDE[0]:
        return CR0, F, dict(kw, shake=5), 1.0
    if t < T_HIDE[1]:
        p = ease(seg(t, *T_HIDE))
        return lerp(CR0, HIDE_C, p), F - abs(math.sin(p * math.pi * 4)) * 30, dict(mood="scared", look=(-1, 0), arm="wave_l"), lerp(1.0, BLOCK_K, p)
    kw = dict(mood="scared", look=(0.6, -0.6), arm="down", shake=2)
    if 25.7 <= t < 26.6:                                      # the searchlight passes right over them
        kw = dict(mood="sheepish", look=(0.4, -1), arm="down")
    if T_SQPOP <= t < T_SNAP + 0.8:
        kw = dict(mood="scared", look=(1, 0), arm="wave", shake=6)
    if t >= T_OPEN[0]:
        kw = dict(mood="scared", look=(0.5, -1), arm="down", shake=3)
    return HIDE_C, F, kw, BLOCK_K


def peep_kw(t):
    kw = dict(mood="shock", wings="hug", look=(-0.4, -1))
    if T_HIDE[0] <= t < T_HIDE[1]:
        kw.update(wings="flap", look=(-1, 0))
    if 25.7 <= t < 26.6:
        kw.update(mood="blink", look=(0.4, -1))
    return kw


def squeak_state(t):
    """-> x, y, kw (Squeak hides badly)"""
    if t < T_HIDE[0]:
        y = F - abs(math.sin(t * 7)) * 18
        kw = dict(look=(-0.3, -1), eyes="wide" if t > T_STUCK else "open", beak=0.0)
        if T_GASP <= t < T_GASP + 0.4:
            kw["beak"] = 0.7 * math.sin(math.pi * seg(t, T_GASP, T_GASP + 0.4))
        return SQ0, y, kw
    if t < T_HIDE[1]:
        p = seg(t, T_HIDE[0] + 0.15, T_HIDE[1])
        x, y = hop((SQ0, F), (HIDE_S, F), p, 120)
        return x, y, dict(look=(1, 0), eyes="open", beak=0.0)
    if t < T_SQPOP:
        return HIDE_S, F, dict(look=(-0.5, -0.4), eyes="open", beak=0.0, sq=0.45)
    # pops up over the jello to have a look
    p = back_out(seg(t, T_SQPOP, T_SQPOP + 0.3))
    y = F - 165 * p
    op = 0.0
    if T_SQPOP + 0.15 <= t < T_SQPOP + 0.55:
        op = math.sin(math.pi * seg(t, T_SQPOP + 0.15, T_SQPOP + 0.55))
    eyes = "wide" if t < T_SNAP + 0.4 else "open"
    tilt = 0.25 * ease(seg(t, T_SNAP + 0.5, T_SNAP + 0.9))
    return HIDE_S, y, dict(look=(-0.6, -1), eyes=eyes, beak=0.8 * op, tilt=tilt)


def kid_state(i, t):
    """-> x, y, mood, arms, visible"""
    if t < T_KIDS[0] + 0.1 * i:
        y = F
        if T_GASP <= t < T_GASP + 0.45:
            y -= 70 * math.sin(math.pi * seg(t, T_GASP, T_GASP + 0.45))
        return KIDX0[i], y, "shock", "down", True
    t0 = T_KIDS[0] + 0.1 * i
    p = seg(t, t0, T_KIDS[1] - 0.1 * (4 - i))
    if p < 1:
        return lerp(KIDX0[i], ep26.MX + 40, ease(p)), F - abs(math.sin(p * math.pi * 6)) * 26, "shock", "march", True
    return 0, 0, "", "", False


def draw_kids(c, t):
    for i in (4, 3, 2, 1, 0):
        x, y, mood, arms, vis = kid_state(i, t)
        if not vis:
            continue
        c.save(); c.translate(x, y); c.scale(PK, PK)
        pickle_kid(c, 0, 0, i, look=(-1, 0) if arms == "march" else (-0.4, -1), arms=arms, mood=mood, step=t * 2 if arms == "march" else 0.0)
        c.restore()


def kid_eyes(c, t):
    """Five pairs of eyes peeping out of the dark carton mouth."""
    if t < T_KIDS[1] + 0.2:
        return
    lit = T_BEAM + 0.2 <= t < 26.2
    for j in range(5):
        x = ep26.MX - 2 + 8 * math.sin(j)
        y = F - 50 - 44 * j
        bl = 1.0 if int(t * 2 + j * 0.7) % 7 else 0.15
        for dx in (-9, 9):
            ellipse(c, x + dx, y, 8, 9 * bl, WHITE, lw=2.5)
            ellipse(c, x + dx - 2, y + 1, 3, 4 * bl, INK, stroke=False)


def chip_state(t):
    """-> x, y, kw"""
    if t < T_HIDE[0]:
        y = F
        if T_GASP <= t < T_GASP + 0.45:
            y -= 70 * math.sin(math.pi * seg(t, T_GASP, T_GASP + 0.45))
        return CH0, y, dict(mood="scared", arms="cover")
    if t < T_HIDE[1]:
        p = ease(seg(t, *T_HIDE))
        return lerp(CH0, HIDE_CH, p), F - abs(math.sin(p * math.pi * 4)) * 20, dict(mood="eep", arms="out")
    if 25.7 <= t < 26.6:
        return HIDE_CH, F, dict(mood="shy", arms="down")
    return HIDE_CH, F, dict(mood="scared", arms="cover")


def draw_chip29(c, t):
    x, y, kw = chip_state(t)
    k = CK * lerp(1.0, BLOCK_K, ease(seg(t, *T_HIDE)))
    c.save(); c.translate(x, y); c.scale(k, k)
    draw_chip(c, t, 0, 0, kw, 1.0)
    c.restore()


def draw_crumb29(c, t):
    x, y, kw, sc = crumb_state(t)
    c.save(); c.translate(x, y); c.scale(sc, sc); c.translate(-x, -y)
    crumb_bitten(c, x, y, 1.0, **kw)
    fat_peep(c, x, y - 280, 1.35, flap_t=t, **peep_kw(t))
    c.restore()


def draw_squeak29(c, t):
    x, y, kw = squeak_state(t)
    squeak_duck(c, x, y, SQ_S * 1.05, t=t, **kw)


# ---------------- effects ----------------
def frost_breath(c, t):
    if not (T_BLOW[0] <= t < T_BLOW[1] + 0.6):
        return
    D = D_at(t)
    x0, y0 = VENT_X, HOLE_Y + KS * (D - 290)
    x1, y1 = DI_W, F - 220
    k = 1 - seg(t, T_BLOW[1], T_BLOW[1] + 0.6)
    rnd = random.Random(29)
    for j in range(26):
        q = ((t - T_BLOW[0]) * 1.5 + j / 26) % 1
        if (t - T_BLOW[0]) * 1.5 < j / 26:
            continue
        x = lerp(x0, x1, q) + rnd.uniform(-1, 1) * 90 * q
        y = lerp(y0, y1, q) + rnd.uniform(-1, 1) * 40
        r = 30 + 110 * q
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        c.set_source_rgba(0.9, 0.97, 1, 0.55 * k * (1 - 0.5 * q)); c.fill()
    for j in range(10):
        q = ((t - T_BLOW[0]) * 1.2 + j / 10) % 1
        flake(c, lerp(x0, x1, q) + 120 * math.sin(j * 3 + q * 4) * q, lerp(y0, y1, q), 16 + 14 * q, t * 3 + j, 0.9 * k)


def mist_cloud(c, t):
    if not (T_FREEZE[0] <= t < T_CLEAR + 0.6):
        return
    k = ease(seg(t, T_FREEZE[0], T_FREEZE[0] + 0.3)) * (1 - ease(seg(t, T_CLEAR, T_CLEAR + 0.6)))
    if k <= 0.01:
        return
    c.push_group()
    for j in range(10):
        a = j * 0.63
        r = 140 + 30 * math.sin(j * 2.1 + t)
        c.new_path(); c.arc(DI_W + 190 * math.cos(a), F - 240 + 190 * math.sin(a), r, 0, 2 * math.pi)
        c.set_source_rgb(0.93, 0.98, 1); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(0.92 * k)


def effects(c, t):
    if T_STUCK <= t < T_STUCK + 0.7:                        # chunks of ice from the ceiling
        q = seg(t, T_STUCK, T_STUCK + 0.7)
        rnd = random.Random(9)
        for j in range(9):
            x = VENT_X + rnd.uniform(-220, 220); y = HOLE_Y + 20 + 700 * q * q * rnd.uniform(0.6, 1.2)
            c.save(); c.translate(x, y); c.rotate(q * 6 + j)
            rrect(c, -14, -10, 28, 20, 5); c.set_source_rgb(0.85, 0.95, 1); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); c.restore()
    if T_LAND <= t < T_LAND + 0.5:
        q = seg(t, T_LAND, T_LAND + 0.5)
        for j in range(7):
            a = math.pi + j * math.pi / 6
            ellipse(c, GR_LAND + 40 + 220 * q * math.cos(a), TOP - 20 + 50 * q * math.sin(a), 22 * (1 - q) + 3, 16 * (1 - q) + 3, (0.93, 0.98, 1), lw=3)
    if T_ALONE + 0.3 <= t < T_MARCH[0]:
        ep28.sweat(c, DI0 + 70, F - 300, t)


# ---------------- camera ----------------
KEYS = [(T_START, 560, 260, 2.2), (T_POP - 0.05, 570, 250, 2.3), (T_POP + 0.1, 600, 360, 1.7), (T_LAND + 0.2, 560, 420, 1.55),
        (T_CROWN + 0.6, 560, 390, 1.6), (6.4, 560, 380, 1.7), (7.8, 560, 400, 1.55), (8.8, 560, 520, 1.25), (9.6, 560, 560, 1.2),
        (11.6, 560, 820, 0.98), (T_GASP + 0.4, 600, 860, 1.0), (13.9, 620, 880, 1.02), (14.9, 660, 1000, 1.08),
        (T_ALONE + 0.1, 640, 1150, 1.55), (T_MARCH[0], 640, 1150, 1.6), (T_MARCH[1], 600, 1060, 1.3), (T_FANFARE + 0.6, 600, 1030, 1.3),
        (T_BLINK - 0.05, 600, 1030, 1.3), (T_BLINK, 560, 400, 1.6), (T_INHALE[1] - 0.05, 560, 410, 1.6),
        (T_INHALE[1], 590, 860, 0.98), (T_CLEAR + 0.25, 590, 860, 0.98), (T_DUCK, 610, 1120, 1.6), (T_DUCKM + 1.7, 610, 1110, 1.7),
        (T_BEAM - 0.02, 610, 1110, 1.7), (T_BEAM, 560, 860, 0.98), (T_SQPOP - 0.1, 600, 870, 0.98), (T_SNAP + 0.1, 820, 1150, 1.35),
        (T_WIDE - 0.02, 880, 1200, 1.7), (T_WIDE, 560, 430, 1.7), (T_OPEN[0], 560, 420, 1.6), (T_OPEN[1], 560, 440, 1.45),
        (T_SCRUNCH, 560, 420, 1.5), (36.5, 560, 380, 1.85), (END_T, 560, 370, 2.0)]
CUTS = {T_BLINK - 0.05, T_INHALE[1] - 0.05, T_CLEAR + 0.25, T_BEAM - 0.02, T_WIDE - 0.02}


def camera(t):
    cx, cy, z = keyed(KEYS, t)
    shakes = [(T_POP, 18, 0.35), (T_LAND, 14, 0.3), (T_STUCK, 26, 0.5), (T_ARMS, 8, 0.2), (T_GASP, 8, 0.25),
              (T_BLOW[0], 10, 1.2), (T_FREEZE[0], 12, 0.3), (T_SNAP, 8, 0.2)] + [(g, 10, 0.5) for g in GRUNTS]
    if T_RATTLE[0] <= t < T_POP:
        cx += random.uniform(-6, 6); cy += random.uniform(-6, 6)
    for (t0, q0, d) in shakes:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ---------------- the scene ----------------
def scene(c, t):
    scene_set(c, t)
    kid_eyes(c, t)
    if T_KIDS[0] <= t:
        draw_kids(c, t)
    ep26.carton_front(c, 0.0)
    ep27.carton_beard(c, 40.0)
    ep27.ice_sheet(c, 40.0)
    # the King hangs from the ceiling at the back; everything on the top shelf is in front of him
    c.save(); c.rectangle(-900, -900, 3800, F - 200 + 900); c.clip()
    king(c, t)
    c.restore()
    hole_rim(c)
    if t >= T_LAND:
        grille(c, t)
    if t < T_FREEZE[1]:
        draw_duck(c, t)
    if t >= T_POP:
        draw_gran(c, t)
    # Crumb, Peep and Chip inside the see-through ice block
    if t >= T_HIDE[1]:
        draw_chip29(c, t)
        draw_crumb29(c, t)
    ep28.empty_block(c)
    if t >= T_HIDE[1]:
        draw_squeak29(c, t)
    ep27.jello27(c, 40.0)
    if t < T_HIDE[1]:
        if t < T_KIDS[0]:
            draw_kids(c, t)
        draw_chip29(c, t)
        draw_squeak29(c, t)
        draw_crumb29(c, t)
    draw_dill29(c, t)
    if t >= T_FREEZE[1]:
        draw_duck(c, t)
    effects(c, t)
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.14); c.fill()
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.45, 0.75, 1.0, 0.1); c.fill()
    beams(c, t)
    if t < T_LAND:
        grille(c, t)
        if t < T_POP:
            draw_gran(c, t)
    frost_breath(c, t)
    mist_cloud(c, t)
    if T_DUCKM <= t < T_DUCKM + 0.8:
        q = seg(t, T_DUCKM + 0.3, T_DUCKM + 0.8)
        star(c, DI_W - 40, STATUE_TOP - 150, 26 * math.sin(math.pi * q), t * 3, WHITE)
    words(c, t)


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("RUMBLE", VENT_X, 210, 74, ICY, T_START, 0.6, 0.04)
    w("rattle rattle", VENT_X, 230, 56, WHITE, T_RATTLE[0] + 0.1, 0.8, -0.05)
    w("CLANG!", VENT_X + 60, 250, 110, GOLD, T_POP, 0.5, 0.06)
    w("CLANG!", GR_LAND + 40, TOP - 260, 90, GOLD, T_LAND, 0.45, -0.06)
    w("crackle...", VENT_X + 250, 240, 60, ICY, 5.0, 1.0, 0.05)
    w("crackle...", VENT_X - 260, 300, 60, ICY, 6.9, 0.9, -0.05)
    w("KRUNCH!", VENT_X, 140, 120, WHITE, T_STUCK, 0.6, -0.05)
    w("POP!", VENT_X - 300, 280, 70, YEL, T_ARMS, 0.35, -0.08)
    w("POP!", VENT_X + 300, 280, 70, YEL, T_ARMS + 0.1, 0.35, 0.08)
    w("HNNF!", VENT_X + 270, 200, 80, ICY, GRUNTS[0], 0.6, 0.06)
    w("HNNNF!!", VENT_X - 250, 200, 84, ICY, GRUNTS[1], 0.6, -0.06)
    w("GASP!!", 800, F - 520, 130, WHITE, T_GASP, 0.7, -0.05)
    w("!!!", 900, F - 430, 90, RED, T_HIDE[0], 0.5)
    w("...?", DI0 + 140, F - 420, 80, WHITE, T_ALONE + 0.3, 0.6, 0.05)
    w("brrr", DI0 - 150, F - 300, 60, ICY, T_ALONE + 0.4, 0.5, -0.06)
    w("stomp", DI0 - 130, F - 40, 52, WHITE, T_MARCH[0] + 0.1, 0.35, -0.08)
    w("stomp", DI0 + 80, F - 40, 52, WHITE, T_MARCH[0] + 0.6, 0.35, 0.08)
    w("HYAAAA!", DI_W + 40, F - 560, 110, YEL, T_WAR, 0.9, -0.05)
    w("ta-ta-TAAA...", DI_W + 40, F - 600, 70, GOLD, T_FANFARE, 0.7, 0.04)
    w("pfft.", DI_W + 200, F - 470, 64, WHITE, T_FANFARE + 0.7, 0.6, -0.04)
    w("blink.", VENT_X + 250, 520, 60, WHITE, T_BLINK + 0.05, 0.5, 0.05)
    w("hhhhHHHH", VENT_X, 220, 76, ICY, T_INHALE[0] + 0.1, 0.9, 0.0)
    w("WHOOOSH!", 320, 1000, 110, WHITE, T_BLOW[0] + 0.05, 0.8, -0.1)
    w("CRACKLE!", DI_W + 40, F - 560, 90, ICY, T_FREEZE[0] + 0.05, 0.6, 0.04)
    w("squeak.", DI_W + 170, STATUE_TOP - 140, 56, YEL, T_DUCKM + 0.35, 0.6, 0.05)
    w("eep!", ep26.MX + 60, F - 300, 60, WHITE, T_BEAM + 0.6, 0.5, -0.05)
    w("squeak!", HIDE_S - 50, F - 400, 82, YEL, T_SQPOP + 0.15, 0.55, -0.08)
    w("!!", VENT_X + 200, 420, 120, RED, T_SNAP, 0.6, 0.05)
    w("hhhhhHHHHH...", VENT_X, 120, 70, ICY, T_OPEN[0] + 0.2, 1.3, 0.0)
    w("hic.", VENT_X + 170, 300, 64, ICY, T_HIC, 0.5, 0.06)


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
    ep27.snow(c, t + 9, cx, cy, Z)
    if t < T_START + 0.3:
        iris(c, W / 2, H / 2, lerp(0, 1300, ease(seg(t, T_START, T_START + 0.3))))
    for t0 in (T_POP, T_FREEZE[0] + 0.2):
        if t0 <= t < t0 + 0.08:
            c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.4, 0.8, 0.18); c.fill()
    if t >= END_T - 0.4:
        D = D_at(t)
        iris(c, W / 2 + (VENT_X - cx) * Z, H / 2 + (HOLE_Y + KS * (D - 180) - cy) * Z, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))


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
