"""FRIDGE KINGDOM — Episode 37: "Sudsy". 40.0s, 1080x1920 @ 30fps.

Variant A (2s "FRIDGE KINGDOM" title card first).

Straight on from Ep 36: the pink glove sets Sudsy the sponge down on the top shelf, right in the middle of the frozen
party. It lands (SQUELCH), bounces, and wiggles hello (hiii!). ZOOM: everyone bolts and hides behind the Pickle Jar...
which is made of glass. Sudsy cleans. Everything. The frozen puddle (it hops over the Duck, sitting on the Jar lid), the
bunting (riding the string like a tightrope), the ice slide (sliding down it): ping, ping, ping. Dill steps out and
stands perfectly still to look brave: Sudsy scrubs him squeaky-shiny and his icicle crown pops off (plink). Then Sudsy
spots the treaty frost drawing on the back wall and scrubs it clean away while Dill and Chip watch (sad trombone). The
glove drops a trash bag on the shelf and fills it: the bunting, the King's frozen tear lump, and the Jar lid (whump),
but the Duck is already sitting on the bare puddle where the lid was. Finally Sudsy hops to the shelf edge, peers down,
and plops into the crisper drawer: Wilt's mural. Its eyes sparkle. Up on the shelf, Wilt GASPS. DUN DUN.

The Duck: on the Jar's lid on the frozen puddle; its one (unseen) motion: it hops off before the lid goes in the bag.
New: `trash_bag`, `jar_front` (glass over the hiders), `shiny` (squeaky-clean gloss + sparkles), `tear_lump37`.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid, lid_piece
from ep9 import crumb_bitten
from ep10 import VENT_X
from ep11 import wilt11, glow_at
from ep12 import word, hop
from ep14 import clean_duck
from ep16 import keyed
from ep22 import squeak_duck
from ep25 import drawer_bg25, drawer_floor
import ep30
import ep35
from ep35 import (ice_slide, party_hat, icicle_crown_up, draw_chip, draw_peep, party_bunting, fridge_front, bez,
                  confetti, treaty, TR_C)
from ep33 import fridge_set, draw_gran_at
from ep36 import glove, sudsy, suds_drips, bubbles, SPONGE, SCRUB

DUR = 40.0
END_T = 38.5
T_TITLE = 2.0
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
BAG = hexc("#3B4A3F")
BAG_D = hexc("#24302A")
FL = ep35.FL                       # crisper-drawer floor (drawer interior set)
DRAW_C = ep35.DRAW_C

SS = 0.72                          # Sudsy's size on the shelf
SQ_S = ep35.SQ_S

# ---------------- places ----------------
JAR_X = 170
LID_X = 800                        # the Jar lid lies on the frozen puddle; the Duck sits on it
TEAR_X = 905
BAG_X = 1300
# ep36's end positions (shot A)
A_POS = dict(pk=(180, 237, 294, 351, 408), peep=545, chip=715, wilt=905, dill=1115, gran=1240, crumb=1365)
# hiding behind the glass jar
H_POS = dict(pk=(118, 148, 178, 208, 238), peep=172, chip=322, wilt=262, dill=405, gran=100, crumb=36)
SUD_LAND = 1010

# ---------------- timeline ----------------
T_LOWER = (2.0, 3.0)               # the glove lowers Sudsy onto the shelf
T_LAND = 3.0
T_GLOVE_UP = (3.2, 3.9)
T_BOUNCE = (3.3, 3.9)
T_HI = (3.9, 4.6)                  # wiggle: hiii!
T_ZOOM = 4.7                       # everyone bolts
T_BLINK = (5.1, 5.7)               # Sudsy alone: blink blink ?
SHOT_B = 5.7                       # the jar: everyone "hiding" behind glass
SHOT_C = 7.0                       # the scrubbing spree
C_HOP1 = (7.0, 7.4)
C_SCR1 = (7.4, 8.0)
C_HOP2 = (8.0, 8.35)               # over the Duck
C_SCR2 = (8.35, 8.8)
C_JUMP = (8.8, 9.35)               # BOING up to the bunting
C_RIDE = (9.35, 10.8)
C_HOP3 = (10.8, 11.2)              # onto the slide
C_SLIDE = (11.2, 12.2)
C_SKID = (12.2, 12.6)
SHOT_D = 13.2                      # Dill stands still to look brave
D_STEP = (13.2, 13.8)
T_POSE = 13.8
T_NOTICE = 14.2
D_HOP = (14.5, 14.85)
D_SCRUB = (14.85, 16.3)
D_OFF = (16.3, 16.65)
T_SHINE = 16.65
T_POP = 16.8                       # the icicle crown pops off
T_CLINK = 17.45
SHOT_E = 19.0                      # the treaty drawing
T_OOH = 19.2
E_JUMP = (19.8, 20.3)
E_SCRUB = (20.3, 22.5)
E_FADE = (20.5, 22.3)
E_DROP = (22.5, 23.0)
SHOT_E2 = 23.0                     # Dill and Chip watch it go
T_TROMBONE = 23.3
SHOT_F = 25.0                      # the trash bag
T_BAG = (25.0, 25.4)
G1 = (25.5, 26.0, 26.2, 26.85)     # glove: reach, grip, ..., over the bag (bunting)
G2 = (26.95, 27.4, 27.55, 28.15)   # tear lump
SHOT_F2 = 28.45                    # close on the bag: the lid goes in
G3 = (28.45, 28.45, 28.45, 29.2)
T_WHUMP3 = 29.55
SHOT_F3 = 30.0                     # the Duck sits where the lid was
SHOT_G = 31.0                      # Sudsy peers over the edge
G_HOP = (31.2, 31.6)
T_PEER = 31.7
T_WIDE = 32.3
T_WHIP = (32.7, 33.2)
SHOT_H = 33.2                      # the crisper drawer: Wilt's mural
H_DROP = (33.45, 33.95)
T_OOOH = 34.3
SHOT_I = 35.4                      # Wilt GASPS
SHOT_J = 36.6
J_SCOOT = (36.6, 37.2)
DUNS = (37.0, 37.5)


# ======================================================================
#   title card (variant A)
# ======================================================================
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#FFF9DB")); g.add_color_stop_rgb(0.45, *hexc("#F783AC")); g.add_color_stop_rgb(1, *hexc("#3B1F5B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    bubbles(c, t, W / 2, 1900, n=18, spread=520, rise=1900, rate=0.5)
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 330 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        c.restore()
    q = ease_out(seg(t, 0.7, 1.1))
    if q > 0:
        c.save(); c.translate(W / 2, 760 + (1 - q) * 50)
        text(c, "Episode 37:", 0, 0, 60, WHITE, olw=10)
        text(c, "Sudsy", 0, 125, 150, SPONGE, outline=INK, olw=20)
        c.restore()
    # Sudsy bounces in from below and grins
    p = seg(t, 0.3, 1.0)
    y = lerp(2300, 1330, ease_out(p)) - 120 * abs(math.sin(math.pi * 2 * seg(t, 1.0, 2.0))) * (t > 1.0)
    sq = 1.0 - 0.15 * math.sin(math.pi * seg(t, 1.0, 1.15)) - 0.15 * math.sin(math.pi * seg(t, 1.5, 1.65))
    sudsy(c, W / 2, y, 1.25, eyes=ease_out(seg(t, 0.8, 1.0)), grin=back_out(seg(t, 1.0, 1.3)), look=(0, 0), sq=sq, t=t,
          blink=1.6 <= t < 1.7)
    k = back_out(seg(t, 1.2, 1.45))
    if k > 0:
        c.save(); c.translate(W / 2 + 250, 1110); c.rotate(0.1); c.scale(S(k), S(k)); text(c, "scrub!", 0, 0, 90, ICY, olw=12); c.restore()


# ======================================================================
#   new assets
# ======================================================================
def jar_front(c):
    """The glass Pickle Jar, drawn OVER whoever is 'hiding' behind it."""
    c.save(); c.translate(JAR_X, TOP)
    rrect(c, -95, -330, 190, 330, 30); c.set_source_rgba(0.78, 0.95, 0.88, 0.32); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    rrect(c, -70, -280, 22, 200, 11); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    rrect(c, 52, -300, 12, 90, 6); c.set_source_rgba(1, 1, 1, 0.4); c.fill()
    ellipse(c, 0, -330, 92, 14, (0.85, 0.95, 0.9), lw=5)
    c.restore()


def tear_lump37(c, x, y, s=1.0, rot=0.0):
    """The Ice King's frozen tear (from ep31), base centre at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(S(s), S(s))
    c.move_to(0, -96); c.curve_to(30, -50, 52, -20, 46, -2); c.line_to(-46, -2); c.curve_to(-52, -20, -30, -50, 0, -96); c.close_path()
    g = cairo.LinearGradient(-40, -90, 40, 0)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(1, *hexc("#74C0FC"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-14, -60); c.line_to(-24, -26); c.stroke()
    c.restore()


def bunting_wad(c, x, y, t):
    """The bunting, balled up in the glove's grip: a tangle of string and flags."""
    c.save(); c.translate(x, y)
    rnd = random.Random(4)
    c.set_source_rgb(*INK); c.set_line_width(4)
    c.move_to(-70, 10)
    for j in range(8):
        c.curve_to(rnd.uniform(-90, 90), rnd.uniform(-50, 60), rnd.uniform(-90, 90), rnd.uniform(-50, 60), rnd.uniform(-70, 70), rnd.uniform(-30, 50))
    c.stroke()
    for j in range(9):
        fx, fy, a = rnd.uniform(-70, 70), rnd.uniform(-30, 60), rnd.uniform(0, 6.28)
        col = (hexc("#FF6B9A"), hexc("#FFD43B"), hexc("#74C0FC"), hexc("#69DB7C"))[j % 4]
        c.save(); c.translate(fx, fy); c.rotate(a)
        c.move_to(-20, 0); c.line_to(20, 0); c.line_to(0, 36); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.restore()
    # two dangling flags on a loose end
    c.move_to(40, 40); c.curve_to(60, 90, 30, 130, 50, 170); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for j, (fx, fy) in enumerate(((52, 100), (44, 150))):
        c.move_to(fx - 18, fy); c.line_to(fx + 18, fy); c.line_to(fx, fy + 32); c.close_path()
        c.set_source_rgb(*(hexc("#69DB7C"), hexc("#FF6B9A"))[j]); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.restore()


BAG_H = 470
BAG_W = 210                        # half width


def bag_mouth_y():
    return TOP - BAG_H


def trash_bag_back(c, x, sq=1.0):
    """The dark inside of the bag's open mouth (drawn before anything falling in)."""
    y = TOP - BAG_H * sq
    ellipse(c, x, y, BAG_W * 0.82, 46, BAG_D, lw=6)
    ellipse(c, x, y + 10, BAG_W * 0.7, 30, (0.07, 0.09, 0.08), stroke=False)


def trash_bag_front(c, x, sq=1.0, t=0.0, fill=0.0):
    """A big dark-green trash bag standing open on the shelf, bulging more as it fills (fill 0..1)."""
    y0 = TOP; h = BAG_H * sq; bw = BAG_W * (1 + 0.12 * fill) / S(sq) ** 0.3
    c.save(); c.translate(x, y0)
    c.move_to(-BAG_W * 0.82, -h)
    c.curve_to(-bw * 1.05, -h * 0.75, -bw * 1.18, -h * 0.2, -bw * 0.9, -6)
    c.curve_to(-bw * 0.5, 6, bw * 0.5, 6, bw * 0.9, -6)
    c.curve_to(bw * 1.18, -h * 0.2, bw * 1.05, -h * 0.75, BAG_W * 0.82, -h)
    c.curve_to(BAG_W * 0.6, -h + 34, -BAG_W * 0.6, -h + 34, -BAG_W * 0.82, -h)
    c.close_path()
    g = cairo.LinearGradient(-bw, 0, bw, 0)
    g.add_color_stop_rgb(0, *BAG_D); g.add_color_stop_rgb(0.35, *BAG); g.add_color_stop_rgb(1, *BAG_D)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # shiny plastic creases
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(9)
    c.move_to(-bw * 0.55, -h * 0.75); c.curve_to(-bw * 0.75, -h * 0.5, -bw * 0.7, -h * 0.3, -bw * 0.5, -h * 0.15); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(6)
    c.move_to(bw * 0.3, -h * 0.8); c.curve_to(bw * 0.45, -h * 0.55, bw * 0.4, -h * 0.4, bw * 0.55, -h * 0.25); c.stroke()
    c.set_source_rgba(*INK, 0.5); c.set_line_width(4)
    for dx in (-0.2, 0.15, 0.5):
        c.move_to(bw * dx, -h + 40); c.curve_to(bw * (dx + 0.05), -h * 0.7, bw * (dx - 0.05), -h * 0.55, bw * dx, -h * 0.45); c.stroke()
    # the ruffled rim
    c.set_source_rgb(*BAG); c.set_line_width(14)
    c.move_to(-BAG_W * 0.82, -h)
    for j in range(9):
        xx = lerp(-BAG_W * 0.82, BAG_W * 0.82, (j + 1) / 9)
        c.line_to(xx, -h + 30 * math.sin(math.pi * (j + 1) / 9) + (8 if j % 2 else -6))
    c.stroke_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()


def shiny(c, t, x, y, h, k):
    """Squeaky-clean: a big white gloss streak and twinkling stars on someone whose feet are at (x, y)."""
    if k <= 0:
        return
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(1, 1, 1, 0.75 * k); c.set_line_width(16)
    c.move_to(x - 40, y - h * 0.78); c.curve_to(x - 58, y - h * 0.62, x - 58, y - h * 0.45, x - 44, y - h * 0.3); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.6 * k); c.set_line_width(10)
    c.move_to(x - 30, y - h * 0.22); c.line_to(x - 26, y - h * 0.16); c.stroke()
    for j in range(4):
        ph = (t * 1.3 + j * 0.27) % 1
        a = j * 1.6
        star(c, x + 95 * math.cos(a), y - h * 0.55 + 120 * math.sin(a) * 0.8, 26 * k * math.sin(math.pi * ph), t * 3 + j, WHITE)


def sparkle_burst(c, t, t0, x, y, r=90, n=6, col=WHITE, d=0.6):
    if not (t0 <= t < t0 + d):
        return
    q = seg(t, t0, t0 + d)
    for j in range(n):
        a = j * 2 * math.pi / n + 0.3
        star(c, x + r * ease_out(q) * math.cos(a), y + r * ease_out(q) * math.sin(a), 22 * (1 - q) + 4, t * 6 + j, col)
    star(c, x, y, 40 * math.sin(math.pi * q), t * 4, col)


# ======================================================================
#   Sudsy's path
# ======================================================================
def sud_c(x, sq=1.0, s=SS, y=TOP):
    """centre of Sudsy whose bottom rests at y"""
    return x, y - 120 * s * S(sq)


def bunt_y(x):
    p = (x - 60) / 1000
    return 200 + 4 * 90 * p * (1 - p) * 0.95


def sudsy_state(t):
    """-> x, y (centre), dict(kw for sudsy), drawn: bool"""
    kw = dict(eyes=1.0, grin=1.0, look=(0, 0), sq=1.0, rot=0.0, s=SS, blink=False)
    if t < T_LAND:
        return None                                           # held in the glove (drawn there)
    if t < T_BOUNCE[0]:
        q = seg(t, T_LAND, T_BOUNCE[0])
        sq = 1 - 0.3 * math.sin(math.pi * q)
        x, y = sud_c(SUD_LAND, sq)
        return x, y, dict(kw, sq=sq, look=(0, 0.6), grin=0.6)
    if t < T_HI[0]:
        q = seg(t, *T_BOUNCE)
        hgt = 90 * abs(math.sin(math.pi * 2 * q))
        x, y = sud_c(SUD_LAND)
        return x, y - hgt, dict(kw, look=(-0.5, 0.3))
    if t < T_ZOOM + 0.1:
        q = seg(t, *T_HI)
        return (*sud_c(SUD_LAND), dict(kw, rot=0.18 * math.sin(q * math.pi * 6) * (1 - seg(t, T_HI[1] - 0.1, T_HI[1])), look=(-0.6, 0.2)))
    if t < SHOT_C:
        kw.update(look=(-1, 0) if t < T_BLINK[0] else (-1, 0.2), grin=0.0 if t >= T_BLINK[0] else 0.5,
                  blink=T_BLINK[0] + 0.1 <= t < T_BLINK[0] + 0.2 or T_BLINK[0] + 0.35 <= t < T_BLINK[0] + 0.45)
        return (*sud_c(SUD_LAND), kw)
    # ---- C: the scrubbing spree ----
    if t < C_HOP1[1]:
        p = seg(t, *C_HOP1)
        x, y = hop(sud_c(SUD_LAND), sud_c(960), ease(p), 140)
        return x, y, dict(kw, look=(-1, 0.4))
    if t < C_SCR1[1]:
        p = seg(t, *C_SCR1)
        x = lerp(960, 880, p) + 18 * math.sin(p * 40)
        sq = 1 + 0.05 * math.sin(p * 60)
        return (*sud_c(x, sq), dict(kw, sq=sq, look=(-1, 0.8), rot=0.06 * math.sin(p * 40)))
    if t < C_HOP2[1]:
        p = seg(t, *C_HOP2)
        x, y = hop(sud_c(880), sud_c(700), p, 240)
        return x, y, dict(kw, look=(-0.4, 1), rot=-0.6 * math.sin(math.pi * p))
    if t < C_SCR2[1]:
        p = seg(t, *C_SCR2)
        x = lerp(700, 540, p) + 18 * math.sin(p * 30)
        sq = 1 + 0.05 * math.sin(p * 50)
        return (*sud_c(x, sq), dict(kw, sq=sq, look=(-1, 0.8), rot=0.06 * math.sin(p * 30)))
    if t < C_JUMP[1]:
        p = seg(t, *C_JUMP)
        a = sud_c(540); b = (260, bunt_y(260) - 120 * SS + 6)
        x, y = hop(a, b, ease_out(p), 160)
        sq = 1 + 0.25 * math.sin(math.pi * seg(t, C_JUMP[0], C_JUMP[0] + 0.2))
        return x, y, dict(kw, look=(0, -1), sq=sq)
    if t < C_RIDE[1]:
        p = seg(t, *C_RIDE)
        x = lerp(260, 880, ease(p))
        y = bunt_y(x) - 120 * SS + 6 + 8 * math.sin(p * 50)
        return x, y, dict(kw, look=(1, 0.7), rot=0.25 * (bunt_y(x + 10) - bunt_y(x - 10)) / 20 + 0.05 * math.sin(p * 40))
    if t < C_HOP3[1]:
        p = seg(t, *C_HOP3)
        bx, by = bez(0.14)
        x, y = hop((880, bunt_y(880) - 120 * SS + 6), (bx, by - 120 * SS), ease(p), 120)
        return x, y, dict(kw, look=(-1, 0.3), rot=-0.4 * math.sin(math.pi * p))
    if t < C_SLIDE[1]:
        p = seg(t, *C_SLIDE) ** 1.5
        bp = lerp(0.14, 1.0, p)
        bx, by = bez(bp)
        return bx, by - 120 * SS, dict(kw, look=(0, 1), rot=0.3 * math.sin(p * 30))
    if t < C_SKID[1]:
        p = ease_out(seg(t, *C_SKID))
        return (*sud_c(lerp(470, 590, p)), dict(kw, look=(-1, 0), rot=-0.15 * (1 - p)))
    if t < D_HOP[0]:
        look = (-1, 0.1)
        g = 1.0
        if t >= T_NOTICE:
            look = (-1, -0.3)
        return (*sud_c(590), dict(kw, look=look, grin=g, blink=12.9 <= t < 13.0))
    # ---- D: Dill ----
    if t < D_HOP[1]:
        p = seg(t, *D_HOP)
        x, y = hop(sud_c(590), sud_c(400, 1.0, SS, TOP - 30), p, 120)
        return x, y, dict(kw, look=(-1, -0.3))
    if t < D_SCRUB[1]:
        q = (t - D_SCRUB[0]) * 4.5
        ph = 0.5 - 0.5 * math.cos(2 * math.pi * q)
        x = 400 + 26 * math.sin(2 * math.pi * q * 2.3)
        y = lerp(TOP - 110, TOP - 270, ph)
        return x, y, dict(kw, look=(-0.3, 0.5), rot=0.15 * math.sin(2 * math.pi * q * 2.3), sq=1 + 0.06 * math.sin(q * 20))
    if t < D_OFF[1]:
        p = seg(t, *D_OFF)
        x, y = hop((400, TOP - 110), sud_c(650), p, 120)
        return x, y, dict(kw, look=(-1, 0))
    if t < E_JUMP[0]:
        look = (-1, -0.2)
        if t >= SHOT_E:
            look = (0.0, -1.0)
        return (*sud_c(650), dict(kw, look=look, grin=1.0, blink=18.2 <= t < 18.3))
    # ---- E: the treaty ----
    tx, ty = TR_C
    if t < E_JUMP[1]:
        p = seg(t, *E_JUMP)
        x, y = hop(sud_c(650), (tx, ty + 20), ease_out(p), 60)
        sq = 1 + 0.25 * math.sin(math.pi * seg(t, E_JUMP[0], E_JUMP[0] + 0.2))
        return x, y, dict(kw, look=(0, -1), sq=sq)
    if t < E_SCRUB[1]:
        q = t - E_SCRUB[0]
        x = tx + 120 * math.sin(q * 7.5) * min(1, q * 2)
        y = ty + 20 + 60 * math.sin(q * 3.1)
        return x, y, dict(kw, look=(math.sin(q * 7.5) * 0.6, -0.2), rot=0.12 * math.sin(q * 15), sq=1 + 0.05 * math.sin(q * 30))
    if t < E_DROP[1]:
        p = seg(t, *E_DROP)
        x, y = lerp(tx, 1060, p), lerp(ty + 20, sud_c(1060)[1], p ** 2)
        return x, y, dict(kw, look=(1, 1), rot=0.5 * p)
    if t < SHOT_G:
        # beside the bag, bouncing happily as the glove fills it
        hb = 26 * abs(math.sin((t - E_DROP[1]) * 6)) if t >= SHOT_F else 0.0
        look = (1, -0.6) if t >= SHOT_F else (-1, 0)
        return sud_c(1060)[0], sud_c(1060)[1] - hb, dict(kw, look=look)
    # ---- G: to the edge ----
    if t < G_HOP[0]:
        return (*sud_c(1060), dict(kw, look=(0, 0.5)))
    if t < G_HOP[1]:
        p = seg(t, *G_HOP)
        x, y = hop(sud_c(1060), sud_c(1030), p, 90)
        return x, y, dict(kw, look=(0, 1))
    lean = ease(seg(t, G_HOP[1], T_PEER))
    eyes = 1.0 + 0.2 * (t >= T_WIDE)
    x, y = sud_c(1030)
    # it peers over the front lip: tips forward (squash + pupils down), then hops off
    fall = seg(t, T_WHIP[0] - 0.2, T_WHIP[1])
    y += 26 * lean + 1400 * fall * fall - 120 * math.sin(math.pi * min(1, fall * 3))
    return x, y, dict(kw, look=(0, 1), sq=1 - 0.14 * lean, rot=0.0, grin=1.0 if t < T_WIDE else 0.4, eyes=eyes)


def draw_sudsy(c, t):
    st = sudsy_state(t)
    if st is None:
        return
    x, y, kw = st
    rot = kw.pop("rot", 0.0)
    s = kw.pop("s", SS)
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    sudsy(c, x, y, s, eyes=min(1.0, kw["eyes"]), grin=kw["grin"], look=kw["look"], sq=kw["sq"], t=t, blink=kw["blink"])
    c.restore()
    if kw["eyes"] > 1.0:                                     # sparkly eyes
        for ex in (-70, 70):
            star(c, x + ex * s + 12, y - 30 * s, 14, t * 5, WHITE)
    bubbles(c, t, x, y - 80, n=5, spread=90, rise=220, rate=0.7)


# ======================================================================
#   the gang
# ======================================================================
def where(t):
    """-> 'A' (ep36 places, panicking), 'H' (hiding at the jar)"""
    return "A" if t < T_ZOOM else "H"


def tremble(t, j, amp=3.0):
    return amp * math.sin(t * 40 + j * 1.7)


def dill_state(t):
    """-> x, y, kw, sq, shine (0..1), crown (None | (x, y, rot))"""
    if t < T_ZOOM:
        kw = dict(crown_on=False, mood="shocked", look=(-1, 0.3 if t > T_LAND else -0.6), arm="up")
        y = TOP - (40 * math.sin(math.pi * seg(t, T_LAND, T_LAND + 0.3)))
        return A_POS["dill"], y, kw, 1.0, 0.0, ("on",)
    hx = H_POS["dill"]
    if t < D_STEP[0]:
        look = (1, 0.2)
        if SHOT_C <= t:
            look = (1 if sudsy_x(t) > hx else -1, -0.3 if t < C_SLIDE[0] else 0.3)
        return hx + tremble(t, 3), TOP, dict(crown_on=False, mood="scared", look=look, arm="down"), 1.0, 0.0, ("on",)
    if t < D_STEP[1]:
        p = ease(seg(t, *D_STEP))
        y = TOP - 30 * math.sin(math.pi * p)
        return lerp(hx, 400, p), y, dict(crown_on=False, mood="proud", look=(1, 0), arm="down"), 1.0, 0.0, ("on",)
    if t < D_HOP[1]:
        # perfectly still, chest out, sword up, eyes shut
        sq = 1.04 if t >= T_POSE else 1.0
        mood = "smug" if t < T_NOTICE + 0.4 else "scared"
        return 400, TOP, dict(crown_on=False, mood=mood, look=(1, 0) if mood == "smug" else (1, -0.4), arm="up"), sq, 0.0, ("on",)
    if t < D_OFF[0]:
        q = (t - D_SCRUB[0]) * 4.5
        return 400 + 6 * math.sin(q * 9), TOP, dict(crown_on=False, mood="dizzy", look=(0, 0), arm="up",
                                                      rot=0.06 * math.sin(q * 6)), 1 - 0.05 * math.sin(q * 12), 0.0, ("on",)
    shine = ease_out(seg(t, T_SHINE, T_SHINE + 0.25))
    mood = "shocked"
    look = (-1, -0.8) if t < T_CLINK else (1, 0.6)
    if t >= T_CLINK + 0.5:
        look = (-1, 0.2) if int((t - T_CLINK) * 2) % 2 else (1, 0.2)
    if t < T_POP:
        crown = ("on",)
    elif t < T_CLINK:
        p = seg(t, T_POP, T_CLINK)
        x, y = hop((404, TOP - 268), (500, TOP - 12), p, 260)
        crown = (x, y, p * 7)
    else:
        bump = 0.3 * math.sin((t - T_CLINK) * 30) * (1 - seg(t, T_CLINK, T_CLINK + 0.5))
        crown = (500, TOP - 12, bump)
    if t >= SHOT_E2:
        mood, look = "sad", (0.4, -1)
        if t >= T_TROMBONE + 0.4:
            look = (0.2, -0.3)
    if t >= SHOT_F:
        mood, look = "shocked", (1, -0.6)
    if t >= SHOT_F3:
        look = (1, 0.2)
    if t >= SHOT_I:
        mood, look = "scared", (-1, -0.2)
    y = TOP
    if T_POP <= t < T_POP + 0.3:
        y = TOP - 20 * math.sin(math.pi * seg(t, T_POP, T_POP + 0.3))
    return 400, y, dict(crown_on=False, mood=mood, look=look, arm="down"), 1.0, shine, crown


def sudsy_x(t):
    s = sudsy_state(t)
    return s[0] if s else SUD_LAND


def draw_dill(c, t):
    x, y, kw, sq, shine, crown = dill_state(t)
    dill(c, x, y, sq=sq, **kw)
    rot = kw.get("rot", 0.0)
    if crown[0] == "on":
        icicle_crown_up(c, x + 4 + 70 * rot, y - 268 * sq, 0.36, 0.08 + rot)
    else:
        icicle_crown_up(c, crown[0], crown[1], 0.36, crown[2])
    if shine > 0:
        shiny(c, t, x, y, 270, shine)


CHIP_KW = [None]


def draw_chip_hide(c, t):
    draw_chip(c, t, H_POS["chip"], TOP, CHIP_KW[0], 1.0, 0.0)


def gang_hide(c, t):
    """Everyone crammed behind the glass jar (drawn back to front), then the jar's glass over them."""
    looky = (1, -0.2)
    if SHOT_C <= t < SHOT_D:
        sx = sudsy_x(t)
        looky = (1 if sx > 300 else -1, -0.6 if C_JUMP[0] <= t < C_SLIDE[0] else 0.2)
    if SHOT_D <= t < SHOT_E:
        looky = (1, -0.2)
    if SHOT_E <= t < SHOT_F:
        looky = (1, -0.8)
    if t >= SHOT_F:
        looky = (1, -0.5)
    if t >= SHOT_F3:
        looky = (1, 0.0)
    if t >= SHOT_G:
        looky = (1, 0.1)
    scared = t < SHOT_F3 or t >= SHOT_I
    # back row: Grandma, Peep (+ Squeak on its head)
    gx = H_POS["gran"]
    c.save(); c.translate(gx, TOP); c.scale(1.3, 1.3); c.translate(-gx, -TOP)
    draw_gran_at(c, gx + tremble(t, 1, 2), TOP, dict(age=1.0, cane="up", look=looky, mood="shock", frosty=1.0))
    c.restore()
    px = H_POS["peep"]
    draw_peep(c, t, px + tremble(t, 2, 2), TOP, mood="shock", wings="hug", look=looky)
    squeak_duck(c, px + tremble(t, 2, 2), TOP - 192, SQ_S, t=t, eyes="wide", look=looky)
    # Chip
    ckw = dict(mood="scared" if scared else "eep", arms="cover" if scared else "down", melt=0.12, look=looky,
               shiver=1.0 if scared else 0.0)
    if SHOT_E2 <= t < SHOT_F:
        ckw = dict(mood="eep", arms="down", melt=0.12 + 0.1 * seg(t, T_TROMBONE, T_TROMBONE + 1.2), look=(0.4, -1))
        if t >= T_TROMBONE + 0.4:
            ckw["look"] = (0.6, -0.2)
    CHIP_KW[0] = ckw
    # front row: the five Jar pickles
    for j, x in enumerate(H_POS["pk"]):
        k = ep30.PYR_K[j]
        c.save(); c.translate(x + tremble(t, j + 5, 2), TOP); c.scale(ep30.PK, ep30.PK)
        pickle_kid(c, 0, 0, k, look=looky, arms="up" if scared else "down", mood="shock")
        c.restore()
    jar_front(c)
    # sticking out of the sides: Crumb (left), Wilt (right)
    crumb_bitten(c, H_POS["crumb"] + tremble(t, 4), TOP, 1.0, mood="scared" if scared else "worried",
                 look=(1, looky[1]), arm="wave_l" if scared else "down", shake=0.0)
    draw_wilt(c, t)


def wilt_kw(t):
    ang, look, mood, shake = 0.6, (1, -0.2), "sad", 3.0
    if SHOT_C <= t < SHOT_D:
        look = (1, -0.6) if C_JUMP[0] <= t < C_SLIDE[0] else (1, 0.2)
    if t >= SHOT_F:
        look = (1, -0.4)
    if t >= SHOT_G:
        look, shake = (1, 0.4), 0.0
    if t >= SHOT_I:
        p = ease_out(seg(t, SHOT_I + 0.15, SHOT_I + 0.4))
        ang = lerp(0.6, -1.57, p)
        look, mood, shake = (0.4, 0.8), "shock", 5.0 * p
    return ang, look, mood, shake


def draw_wilt(c, t):
    ang, look, mood, shake = wilt_kw(t)
    sq = 1.0
    if t >= SHOT_I:
        sq = 1 + 0.12 * math.sin(math.pi * seg(t, SHOT_I + 0.1, SHOT_I + 0.45))
    wilt11(c, H_POS["wilt"], TOP, ang, look, mood=mood, sq=sq, shake=shake)


def gang_A(c, t):
    """ep36's end places, frozen in panic; they flinch when Sudsy lands."""
    jump = 30 * math.sin(math.pi * seg(t, T_LAND, T_LAND + 0.3))
    for j, x in enumerate(A_POS["pk"]):
        c.save(); c.translate(x, TOP - jump - 8 * abs(math.sin(t * 20 + j))); c.scale(ep30.PK, ep30.PK)
        pickle_kid(c, 0, 0, ep30.PYR_K[j], look=(1, -0.6), arms="up", mood="shock")
        c.restore()
    px = A_POS["peep"]
    draw_peep(c, t, px, TOP - jump, mood="shock", wings="flap", look=(1, -0.6))
    squeak_duck(c, px, TOP - jump - 192, SQ_S, t=t, eyes="wide", look=(1, -0.3))
    draw_chip(c, t, A_POS["chip"], TOP - jump, dict(mood="scared", arms="cover", melt=0.12, look=(1, -0.5), shiver=1.0), 1.0, 0.0)
    wilt11(c, A_POS["wilt"], TOP - jump, -1.0 + 0.2 * math.sin(t * 30), (1, -0.6 if t < T_LAND else 0.3), mood="shock", shake=3)
    draw_dill(c, t)
    gx = A_POS["gran"]
    c.save(); c.translate(gx, TOP - jump); c.scale(1.35, 1.35); c.translate(-gx, -(TOP - jump))
    draw_gran_at(c, gx, TOP - jump, dict(age=1.0, cane="up", look=(-1, -0.6 if t < T_LAND else 0.3), mood="shock", frosty=1.0))
    c.restore()
    crumb_bitten(c, A_POS["crumb"], TOP - jump, 1.0, mood="scared", look=(-1, -0.6 if t < T_LAND else 0.3), arm="wave_l", shake=4.0)


def zoom_dust(c, t):
    if not (T_ZOOM <= t < T_ZOOM + 0.7):
        return
    q = seg(t, T_ZOOM, T_ZOOM + 0.7)
    xs = list(A_POS["pk"]) + [A_POS[k] for k in ("peep", "chip", "wilt", "dill", "gran", "crumb")]
    for j, x in enumerate(xs):
        for i in range(4):
            r = (40 + 30 * i) * (1 - 0.5 * q)
            ellipse(c, x + 30 * i - 60 * q, TOP - 60 - 50 * i, r, r * 0.8, (0.95, 0.95, 1.0), lw=4 * (1 - q) + 0.5)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(9):
        y = TOP - 40 - 34 * j
        x0 = 1450 - 1800 * q - 60 * (j % 3)
        c.set_source_rgba(1, 1, 1, 0.8 * (1 - q)); c.set_line_width(8)
        c.move_to(x0, y); c.line_to(x0 + 420, y); c.stroke()


# ======================================================================
#   the Duck, the lid, the tear, the bunting
# ======================================================================
def lid_state(t):
    """-> None (gone) | (x, y, rot)"""
    if t < G3[3] - 0.7:
        return (LID_X, TOP - 22, 0.0)
    return None


def duck_xy(t):
    if t < SHOT_F2:
        return LID_X, TOP - 46
    return LID_X, TOP - 4


def draw_duck(c, t):
    x, y = duck_xy(t)
    tilt, gaze = 0.0, -0.3
    if SHOT_C <= t < SHOT_D and abs(sudsy_x(t) - x) < 140:
        gaze = 0.0
    clean_duck(c, x, y, tilt=tilt, gaze=gaze, s=0.66, frosty=1.0)
    party_hat(c, x, y, 0.66, tilt)


def bunting_on(t):
    return t < G1[2]


def draw_bunting(c, t):
    if not bunting_on(t):
        return
    if G1[1] <= t < G1[2]:                       # yanked: the string lifts toward the grip point
        q = seg(t, G1[1], G1[2])
        c.save(); c.translate(700, 260); c.scale(1 - 0.4 * q, 1 - 0.3 * q); c.translate(-700, -260 - 40 * q)
        party_bunting(c, t); c.restore()
        return
    party_bunting(c, t)
    # flags already scrubbed: shine
    if SHOT_C <= t:
        for j in range(14):
            p = (j + 0.5) / 14
            x = lerp(60, 1060, p)
            ts = lerp(C_RIDE[0], C_RIDE[1], ease_inv((x - 260) / 620)) if 260 <= x <= 880 else None
            if ts is not None and t >= ts:
                y = 200 + 4 * 90 * p * (1 - p) * 0.95 + 4 * math.sin(t * 3 + j)
                sparkle_burst(c, t, ts, x, y + 20, r=40, n=4, d=0.5)


def ease_inv(v):
    """inverse of ease() on [0, 1] (bisection)"""
    v = max(0.0, min(1.0, v)); lo, hi = 0.0, 1.0
    for _ in range(18):
        m = (lo + hi) / 2
        if ease(m) < v:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def tear_on(t):
    return t < G2[2]


def draw_treaty(c, t):
    a = 1 - ease(seg(t, *E_FADE))
    if a <= 0:
        return
    c.push_group(); treaty(c, 99.0); c.pop_group_to_source(); c.paint_with_alpha(a)


# ======================================================================
#   the glove (fingers down) + carried things
# ======================================================================
def glove_state(t):
    """-> (x, tip_y, grip, carrying) or None"""
    # shot A: lowering Sudsy, then going away
    if t < T_GLOVE_UP[1]:
        if t < T_LOWER[1]:
            p = ease(seg(t, *T_LOWER))
            y = lerp(150, TOP - 120 * SS * 2 - 10, p)
            return SUD_LAND + 30, y, 0.4, "sudsy"
        p = ease(seg(t, *T_GLOVE_UP)) if t >= T_GLOVE_UP[0] else 0.0
        return SUD_LAND + 30 + 200 * p, TOP - 120 * SS * 2 - 10 - 900 * p, lerp(0.4, 0.0, seg(t, T_LAND, T_LAND + 0.2)), None
    if SHOT_F <= t < SHOT_F2:
        r0, r1, g, b = G1
        r2_0, r2_1, g2, b2 = G2
        bag_top = (BAG_X + 30, TOP - BAG_H - 140)
        if t < r1:
            p = ease(seg(t, r0, r1))
            return lerp(1400, 730, p), lerp(-500, 190, p), 0.0, None
        if t < g:
            return 730, 190, ease(seg(t, r1, g)), None
        if t < b:
            p = ease(seg(t, g, b))
            x, y = hop((730, 190), bag_top, p, 60)
            return x, y, 1.0, "bunting"
        if t < b + 0.15:
            return bag_top[0], bag_top[1], lerp(1.0, 0.0, seg(t, b, b + 0.12)), None
        if t < r2_1:
            p = ease(seg(t, b + 0.15, r2_1))
            return lerp(bag_top[0], TEAR_X + 30, p), lerp(bag_top[1], TOP - 170, p), 0.0, None
        if t < g2:
            return TEAR_X + 30, TOP - 170, ease(seg(t, r2_1, g2)), None
        if t < b2:
            p = ease(seg(t, g2, b2))
            x, y = hop((TEAR_X + 30, TOP - 170), bag_top, p, 80)
            return x, y, 1.0, "tear"
        if t < b2 + 0.15:
            return bag_top[0], bag_top[1], lerp(1.0, 0.0, seg(t, b2, b2 + 0.12)), None
        p = ease(seg(t, b2 + 0.15, SHOT_F2))
        return lerp(bag_top[0], LID_X + 30, p), lerp(bag_top[1], TOP - 200, p), 0.0, None
    if SHOT_F2 <= t < SHOT_F3:
        bag_top = (BAG_X + 30, TOP - BAG_H - 140)
        b = G3[3]
        if t < b:
            p = ease_out(seg(t, SHOT_F2, b))
            return lerp(LID_X + 30, bag_top[0], p), lerp(TOP - 300, bag_top[1], p) - 60 * math.sin(math.pi * p), 1.0, "lid"
        p = ease(seg(t, b + 0.25, SHOT_F3))
        return bag_top[0] + 300 * p, bag_top[1] - 900 * p, lerp(1.0, 0.0, seg(t, b, b + 0.12)), None
    return None


def carried(c, t, kind, x, y):
    """Draw what the glove holds, just under its fingertips (x, tip_y)."""
    if kind == "sudsy":
        sudsy(c, x - 30, y + 120 * SS + 30, SS, eyes=1.0, grin=1.0, look=(0, 0.8), sq=1.0, t=t)
    elif kind == "bunting":
        bunting_wad(c, x - 30, y + 60, t)
    elif kind == "tear":
        tear_lump37(c, x - 30, y + 120, 1.0, 0.2)
    elif kind == "lid":
        lid_piece(c, x - 30, y + 60, 0.15)


def draw_glove(c, t):
    s = glove_state(t)
    if s is None:
        return
    x, y, grip, kind = s
    if kind:
        carried(c, t, kind, x, y)
    glove(c, x, y, grip)


# falling things (dropped into the bag)
def falling(c, t):
    for b, kind in ((G1[3], "bunting"), (G2[3], "tear"), (G3[3], "lid")):
        if b <= t < b + 0.6:
            q = seg(t, b, b + 0.45)
            x0, y0 = BAG_X + 30, TOP - BAG_H - 140
            y = y0 + 520 * q * q
            if kind == "bunting":
                bunting_wad(c, x0 - 30, y + 60, t)
            elif kind == "tear":
                tear_lump37(c, x0 - 30, y + 120, 1.0, 0.2 + q)
            else:
                lid_piece(c, x0 - 30, y + 60, 0.15 + 0.6 * q)


def bag_state(t):
    """-> (x, y_offset, sq, fill) or None"""
    if t < T_BAG[0]:
        return None
    p = seg(t, *T_BAG)
    yoff = -900 * (1 - p * p) if t < T_BAG[1] else 0.0
    sq = 1.0
    if T_BAG[1] <= t < T_BAG[1] + 0.3:
        sq = 1 - 0.18 * math.sin(math.pi * seg(t, T_BAG[1], T_BAG[1] + 0.3))
    fill = 0.0
    for b in (G1[3], G2[3], G3[3]):
        if t >= b + 0.35:
            fill += 1 / 3
            if t < b + 0.65:
                sq *= 1 - 0.08 * math.sin(math.pi * seg(t, b + 0.35, b + 0.65))
    return BAG_X, yoff, sq, fill


# ======================================================================
#   the top-shelf scene
# ======================================================================
def scene_shelf(c, t):
    fridge_set(c, t)
    ice_slide(c, 1.0)
    draw_treaty(c, t)
    fridge_front(c, t)
    # slide sparkles where Sudsy has slid
    if C_SLIDE[0] <= t < C_SLIDE[1] + 0.8:
        for j in range(6):
            bp = 0.2 + 0.13 * j
            ts = lerp(C_SLIDE[0], C_SLIDE[1], ((bp - 0.14) / 0.86) ** (1 / 1.5))
            if t >= ts:
                sparkle_burst(c, t, ts, *bez(bp), r=50, n=4, d=0.55)
    draw_bunting(c, t)
    # puddle sparkles (scrubbed)
    for x, ts in ((940, 7.55), (890, 7.85), (660, 8.45), (560, 8.75)):
        sparkle_burst(c, t, ts, x, TOP - 10, r=60, n=5, d=0.6)
    lid = lid_state(t)
    if lid:
        lid_piece(c, *lid)
    if tear_on(t):
        tear_lump37(c, TEAR_X, TOP - 2)
    draw_duck(c, t)
    bs = bag_state(t)
    if bs:
        bx, yoff, sq, fill = bs
        c.save(); c.translate(0, yoff)
        trash_bag_back(c, bx, sq)
        c.restore()
    if t < T_ZOOM:
        gang_A(c, t)
    else:
        gang_hide(c, t)
        draw_dill(c, t)
        draw_chip_hide(c, t)
        if t >= SHOT_I:
            draw_wilt(c, t)                      # Wilt in front for its GASP
    zoom_dust(c, t)
    if bs:
        falling(c, t)
        c.save(); c.translate(0, yoff)
        trash_bag_front(c, bx, sq, t, fill)
        c.restore()
    if t >= T_LAND:
        draw_sudsy(c, t)
    if D_SCRUB[0] <= t < D_SCRUB[1] + 0.4:
        bubbles(c, t, 400, TOP - 140, n=14, spread=110, t0=D_SCRUB[0], rise=260, rate=1.1)
    if E_SCRUB[0] <= t < E_SCRUB[1] + 0.4:
        bubbles(c, t, TR_C[0], TR_C[1] + 40, n=12, spread=160, t0=E_SCRUB[0], rise=220, rate=1.0)
    draw_glove(c, t)
    if t < T_LAND + 0.3 and t >= T_LOWER[0]:
        gs = glove_state(t)
        if gs:
            suds_drips(c, t, gs[0] - 170, gs[0] + 110, gs[1] + 200)
    # light (door open)
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(1.0, 0.95, 0.8, 0.16); c.fill()
    for j in range(6):
        x = 1500 - 330 * j
        c.move_to(x, -300); c.line_to(x + 140, -300); c.line_to(x - 400, H + 400); c.line_to(x - 620, H + 400); c.close_path()
        c.set_source_rgba(1, 0.98, 0.85, 0.1); c.fill()
    words_shelf(c, t)


def words_shelf(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("SQUELCH!", SUD_LAND - 40, TOP + 110, 96, YEL, T_LAND, 0.8, -0.04)
    w("hiii!", SUD_LAND + 30, TOP - 330, 90, YEL, T_HI[0], 0.8, 0.06)
    w("ZOOM!", 930, TOP - 380, 130, WHITE, T_ZOOM, 0.7, -0.05)
    w("?", SUD_LAND + 120, TOP - 300, 120, WHITE, T_BLINK[0] + 0.2, 0.6, 0.1)
    w("...", 200, TOP - 420, 110, WHITE, SHOT_B + 0.35, 1.0)
    w("scrub", 860, TOP - 260, 66, ICY, C_SCR1[0], 0.45, -0.06)
    w("scrub!", 560, TOP - 280, 66, ICY, C_SCR2[0], 0.45, 0.06)
    w("BOING!", 420, TOP - 300, 96, YEL, C_JUMP[0], 0.5, -0.06)
    w("PING!", 520, 420, 76, WHITE, C_RIDE[0] + 0.4, 0.45, 0.06)
    w("PING!", 820, 440, 76, WHITE, C_RIDE[0] + 1.1, 0.45, -0.06)
    w("wheee!", 300, 520, 76, YEL, C_SLIDE[0] + 0.1, 0.7, -0.05)
    w("PING!", 620, TOP - 230, 80, WHITE, C_SKID[0], 0.45, 0.05)
    w("hmph!", 450, TOP - 360, 80, WHITE, T_POSE, 0.7, -0.05)
    w("!", 650, TOP - 300, 120, RED, T_NOTICE, 0.5, 0.1)
    w("scrub scrub", 520, TOP - 420, 70, ICY, D_SCRUB[0] + 0.1, 0.7, 0.05)
    w("scrub scrub!", 380, TOP - 470, 70, ICY, D_SCRUB[0] + 0.8, 0.7, -0.05)
    w("SQUEAK!", 300, TOP - 330, 90, WHITE, T_SHINE, 0.6, -0.06)
    w("plink!", 500, TOP - 120, 76, ICY, T_CLINK, 0.6, 0.06)
    w("ooh!", 760, TOP - 360, 90, YEL, T_OOH, 0.6, 0.05)
    w("squeak squeak", 640, 560, 64, ICY, E_SCRUB[0] + 0.2, 0.9, -0.04)
    w("squeak!", 830, 230, 70, ICY, E_SCRUB[0] + 1.2, 0.7, 0.05)
    w("WHUMP!", BAG_X, TOP + 110, 100, WHITE, T_BAG[1], 0.6, -0.04)
    w("rustle", BAG_X - 20, TOP - BAG_H - 60, 62, WHITE, G1[3] + 0.3, 0.5, 0.05)
    w("rustle", BAG_X + 10, TOP - BAG_H - 60, 62, WHITE, G2[3] + 0.3, 0.5, -0.05)
    w("WHUMP.", BAG_X, TOP - BAG_H - 40, 100, WHITE, T_WHUMP3, 0.5, 0.04)
    w("...?", 560, TOP - 280, 100, WHITE, SHOT_F3 + 0.4, 0.6)
    w("boing", 1130, TOP - 280, 64, YEL, G_HOP[0], 0.45, 0.06)
    w("!", 1030, TOP - 290, 120, RED, T_WIDE, 0.6, 0.08)
    w("GASP!", 270, TOP - 420, 120, WHITE, SHOT_I + 0.15, 1.0, -0.05)


# ======================================================================
#   the crisper drawer: Wilt's mural
# ======================================================================
def scene_drawer(c, t):
    drawer_bg25(c)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for r, y in enumerate(ep35.TALLY_Y):
        for g in range(8):
            bx = ep35.TALLY_X0 + g * ep35.TALLY_DX + (6 if r % 2 else 0)
            ep35.tally_group(c, bx, y, 5, 1.0, 0.6)
    from ep11 import sline
    ax0 = ep35.TALLY_X0 + 8 * ep35.TALLY_DX - 20
    sline(c, [(ax0, ep35.TALLY_Y[2] + 35), (1130, ep35.TALLY_Y[2] + 35)], 6, 0.55)
    sline(c, [(1100, ep35.TALLY_Y[2] + 12), (1135, ep35.TALLY_Y[2] + 35), (1100, ep35.TALLY_Y[2] + 58)], 6, 0.55)
    ep35.drawing(c, 99.0)
    drawer_floor(c)
    # a shaft of light from above, where Sudsy came in
    g = cairo.LinearGradient(0, 500, 0, FL)
    g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.25); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.0)
    c.move_to(900, 400); c.line_to(1200, 400); c.line_to(1360, FL); c.line_to(880, FL); c.close_path(); c.set_source(g); c.fill()
    # Sudsy
    s = 0.95
    if t < H_DROP[0]:
        pass
    else:
        if t < H_DROP[1]:
            p = seg(t, *H_DROP) ** 2
            x, y, sq = 1080, lerp(300, FL - 120 * s, p), 1.0
            kw = dict(look=(0, 1), eyes=1.0, grin=1.0)
        else:
            q = seg(t, H_DROP[1], H_DROP[1] + 0.3)
            sq = 1 - 0.28 * math.sin(math.pi * q)
            x = 1080
            if t >= J_SCOOT[0]:
                x = lerp(1080, 1170, ease(seg(t, *J_SCOOT))) + 6 * math.sin(t * 30) * (t < J_SCOOT[1])
            y = FL - 120 * s * sq
            look = (0, 0.6) if t < T_OOOH else (1, -0.7)
            kw = dict(look=look, eyes=1.0, grin=1.0 if t < T_OOOH else 0.0)
            if t >= T_OOOH + 0.9:
                kw["grin"] = back_out(seg(t, T_OOOH + 0.9, T_OOOH + 1.2))
        bristle = 1.0 + (0.12 * abs(math.sin(t * 20)) if t >= J_SCOOT[0] else 0.0)
        c.save(); c.translate(x, y); c.scale(1.0, bristle ** 0.3); c.translate(-x, -y)
        sudsy(c, x, y, s, eyes=kw["eyes"], grin=kw["grin"], look=kw["look"], sq=sq, t=t)
        c.restore()
        if t >= T_OOOH:
            for j, ex in enumerate((-70, 70)):
                star(c, x + ex * s + 14, y - 22 * s, 16 + 6 * math.sin(t * 9 + j), t * 5, WHITE)
        bubbles(c, t, x, y - 100, n=6, spread=110, rise=300, rate=0.6)
        if t >= T_OOOH:
            from ep8 import heart
            q = ((t - T_OOOH) * 0.8) % 1
            heart(c, x + 40, y - 200 - 120 * q, 1.0, 1 - q)
    def w(s_, x_, y_, size, col, t0, d, rot=0.0):
        word(c, t, s_, x_, y_, size, col, t0, t0 + d, rot)
    w("SPLUT!", 1080, FL + 40, 96, YEL, H_DROP[1], 0.6, -0.04)
    w("ooooh!", 1040, FL - 380, 96, YEL, T_OOOH, 1.0, 0.05)
    w("hee hee!", 1120, FL - 400, 84, YEL, J_SCOOT[0] + 0.1, 1.2, -0.05)
    c.rectangle(-900, -900, 6000, 4000); c.set_source_rgba(0.02, 0.06, 0.08, 0.12); c.fill()


# ======================================================================
#   camera
# ======================================================================
def cam(t):
    if t < SHOT_B:
        keys = [(T_TITLE, 980, 430, 1.15), (T_LAND, 980, 520, 1.15), (T_HI[0], 1000, 560, 1.5), (T_HI[1], 1000, 560, 1.55),
                (T_ZOOM, 900, 540, 1.1), (T_BLINK[0], 1000, 560, 1.5), (SHOT_B, 1010, 560, 1.65)]
    elif t < SHOT_C:
        keys = [(SHOT_B, 190, 560, 2.0), (SHOT_C, 190, 550, 2.1)]
    elif t < SHOT_D:
        keys = [(SHOT_C, 880, 540, 1.3), (C_SCR1[1], 820, 540, 1.35), (C_JUMP[0], 640, 540, 1.3), (C_RIDE[0], 420, 380, 1.25),
                (C_RIDE[1], 800, 380, 1.25), (C_SLIDE[0], 560, 420, 1.2), (C_SLIDE[1], 470, 540, 1.3), (SHOT_D, 450, 540, 1.45)]
    elif t < SHOT_E:
        keys = [(SHOT_D, 400, 540, 1.6), (T_POSE, 410, 560, 1.85), (T_NOTICE, 450, 560, 1.6), (D_SCRUB[0], 420, 560, 1.75),
                (D_SCRUB[1], 420, 560, 1.85), (T_SHINE + 0.2, 480, 570, 1.65), (T_CLINK + 0.3, 480, 580, 1.6), (SHOT_E, 470, 580, 1.7)]
    elif t < SHOT_E2:
        keys = [(SHOT_E, 640, 500, 1.25), (E_JUMP[1], 640, 400, 1.45), (E_SCRUB[1], 640, 400, 1.5), (SHOT_E2, 760, 460, 1.2)]
    elif t < SHOT_F:
        keys = [(SHOT_E2, 360, 540, 2.1), (SHOT_F, 360, 520, 2.2)]
    elif t < SHOT_F2:
        keys = [(SHOT_F, 1000, 470, 1.12), (G1[1], 960, 450, 1.12), (G2[0], 1020, 470, 1.12), (SHOT_F2, 1040, 480, 1.12)]
    elif t < SHOT_F3:
        keys = [(SHOT_F2, BAG_X - 60, 300, 1.45), (SHOT_F3, BAG_X - 60, 310, 1.5)]
    elif t < SHOT_G:
        keys = [(SHOT_F3, LID_X - 120, 580, 2.0), (SHOT_G, LID_X - 110, 580, 2.1)]
    elif t < SHOT_H:
        keys = [(SHOT_G, 1050, 580, 1.75), (T_PEER, 1030, 600, 2.0), (T_WHIP[0], 1030, 610, 2.1), (SHOT_H, 1030, 1500, 1.6)]
    elif t < SHOT_I:
        keys = [(SHOT_H, 1290, 1150, 1.0), (H_DROP[1], 1290, 1180, 1.05), (SHOT_I, 1290, 1180, 1.1)]
    elif t < SHOT_J:
        keys = [(SHOT_I, 270, 570, 2.3), (SHOT_J, 270, 570, 2.5)]
    else:
        keys = [(SHOT_J, 1290, 1180, 1.1), (END_T, 1290, 1200, 1.3)]
    cx, cy, z = keyed(keys, t)
    for t0, amp in ((T_LAND, 8), (T_ZOOM, 10), (T_BAG[1], 12), (T_WHUMP3, 8), (H_DROP[1], 8), (SHOT_I + 0.15, 8),
                    (DUNS[0], 6)):
        if t0 <= t < t0 + 0.3:
            q = amp * (1 - seg(t, t0, t0 + 0.3)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


# ======================================================================
def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    if t < T_TITLE:
        title_card(c, t); return
    random.seed(int(t * 30))
    cx, cy, Z = cam(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    if SHOT_H <= t < SHOT_I or t >= SHOT_J:
        scene_drawer(c, t)
    else:
        scene_shelf(c, t)
    c.restore()
    # whip pan down into the drawer: motion streaks
    if T_WHIP[0] <= t < SHOT_H + 0.15:
        q = math.sin(math.pi * seg(t, T_WHIP[0], SHOT_H + 0.15))
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.5 * q); c.fill()
        c.set_source_rgba(1, 1, 1, 0.8 * q); c.set_line_width(10)
        for j in range(12):
            x = 60 + 90 * j
            c.move_to(x, 100 + (j * 211) % 600); c.line_to(x, 900 + (j * 307) % 900); c.stroke()
    if SHOT_E2 <= t < SHOT_F:                                  # the sad close-up: a little blue
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.15, 0.4, 0.15 * seg(t, T_TROMBONE, T_TROMBONE + 0.6)); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.18); c.fill()
    if t >= END_T - 0.4:
        iris(c, W / 2 + (1260 - cx) * Z, H / 2 + (1250 - cy) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.4, END_T))))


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
