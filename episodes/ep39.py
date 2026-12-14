"""FRIDGE KINGDOM — Episode 39: "Into the Bag". 40.0s, 1080x1920 @ 30fps.

Variant A (2s "FRIDGE KINGDOM" title card first).

Straight on from Ep 38. Outside the open fridge, the pink glove holds Wilt up to the sunny kitchen window (heavenly
choir). Wilt sighs, looks down at the gang lined up at the front of the top shelf, and gives them a tiny wave with a
leaf. The glove carries it over to the trash bag, which now stands open on the counter beside the fridge, and lets go:
Wilt drops in (RUSTLE). GASP. Wilt peeks sadly over the rim. Crumb runs to the shelf edge and looks down at the drop
(tick... tock...). Dill grabs his crust: "no!" Crumb looks back at him, gives a small brave nod, pulls free and jumps:
HUP! He sails across and lands in the bag (FWUMP), then pops up beside Wilt and hugs it. On the counter, Sudsy can't
watch: it pulls its scrubby top down over its eyes like a visor (nonono). Beside the bag sits the Duck, party hat on
(how did it get out there?); its one motion: it slowly turns its head toward the bag. The glove comes back, Crumb and
Wilt duck down (eep!), it gathers the bag shut, twists it and ties a knot (SQUEAK). The fridge door swings shut on the
gang: THUNK. Dark fridge. Silence. Peep cries; Squeak, on her head, shuts its eyes. Dill slowly raises his toothpick
sword. DUN DUN.

The Duck: on the kitchen counter beside the bag. Its one motion: turning its head toward the bag.
New: the kitchen counter beside the fridge (`kitchen`, `window39`), the door seen from outside closing on the shelf
(`door39`, with the pizza and star magnets), a bag that gathers, twists and ties (`bag_back39`/`bag_front39`),
Sudsy's scrubby visor (`sud_visor`), Dill raising his sword at any angle (`dill_sword`), Wilt's little waving leaf.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from animate import heart
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep9 import crumb_bitten
from ep11 import wilt11, PALE, PALE_D
from ep12 import word, hop
from ep14 import clean_duck
from ep16 import keyed
import ep26, ep29, ep30
from ep33 import draw_gran_at
from ep35 import party_hat, draw_peep, draw_chip, SQ_S
from ep22 import squeak_duck
from ep36 import glove, sudsy, bubbles, SCRUB, SCRUB_D
from ep37 import BAG, BAG_D, BAG_H, BAG_W, shiny

DUR = 40.0
END_T = 38.5
T_TITLE = 2.0
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
PINKY = hexc("#FF8FAB")
TEAR = hexc("#74C0FC")

# ---- the set ----
FXR = 1650                        # right edge of the fridge opening (the door's hinge)
BODY_R = 1750                     # outside edge of the fridge's side
CT = 1240                         # kitchen counter top
BAGX = 2180                       # the trash bag on the counter
MOUTH = CT - BAG_H                # its open mouth (770)
IN_Y = 1010                       # feet of whoever is down inside the bag
DUCK_X, DUCK_S = 1860, 0.62       # the Duck, on the counter beside the bag
SUD_X, SS = 2820, 0.8             # Sudsy, on the counter
WIN = (2260, -330, 3160, 770)     # kitchen window
SUN = (2930, -40)

# ---- the gang on the top shelf ----
PK_X = (400, 458, 516, 574, 632)
GR_X, CH_X, CR0, PE_X, DI_X = 760, 905, 1045, 1205, 1385
EDGE = 1550                       # Crumb at the very end of the shelf
WILT_X = BAGX + 70                # Wilt in the bag
CR_IN = BAGX - 75                 # Crumb in the bag

# ---- timing ----
SHOT_A2 = 5.0                     # the gang looks up
SHOT_A3 = 6.4                     # Wilt looks down: a little wave
T_SIGH = 3.3
T_WAVE = (6.9, 7.9)
SHOT_B1 = 8.0                     # the glove carries Wilt to the bag
CARRY = (8.25, 9.75)
T_LET = 10.1
T_RUSTLE = 10.45
SHOT_B2 = 10.85                   # GASP
T_GASP = 10.95
SHOT_B3 = 12.4                    # Wilt peeks over the rim
T_PEEK = (12.55, 13.0)
SHOT_C = 14.0                     # Crumb runs to the edge
RUN = (14.0, 14.9)
T_TEETER = (14.9, 15.4)
T_LOOKDN = 15.4
T_GRAB = 16.05                    # Dill grabs his crust
T_NO = 16.25
T_LOOKBK = 16.95                  # Crumb looks back at Dill
T_NOD = 17.75
T_LETGO = 18.25
CROUCH = (18.45, 18.9)
JUMP = (18.95, 20.0)              # HUP! ... FWUMP
T_POPUP = (20.45, 20.85)          # Crumb pops up beside Wilt
T_HUG = 21.0
SHOT_D2 = 22.0                    # Sudsy can't watch
T_VISOR = (22.2, 22.5)
SHOT_D3 = 23.6                    # the Duck
T_DTURN = (24.5, 25.3)            # its one motion
SHOT_E = 26.0                     # the glove ties the bag
GLOVE_DN = (26.0, 26.55)
T_DUCKDN = (26.55, 26.8)
GATHER = (26.7, 27.3)
TWIST = (27.3, 28.0)
T_KNOT = 28.0
GLOVE_UP = (28.75, 29.3)
SHOT_E2 = 29.3                    # the door swings shut on the gang
DOOR = (29.75, 30.45)
SHOT_F = 31.0                     # dark fridge
T_SNIFF = 32.6
T_SWORD = (34.6, 36.4)            # Dill slowly raises his sword
DUNS = (36.75, 37.25)


# ======================================================================
#   title card (variant A)
# ======================================================================
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#E6FCF5")); g.add_color_stop_rgb(0.45, *hexc("#38D9A9")); g.add_color_stop_rgb(1, *hexc("#0B3B2E"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 330 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        c.restore()
    q = ease_out(seg(t, 0.7, 1.1))
    if q > 0:
        c.save(); c.translate(W / 2, 760 + (1 - q) * 50)
        text(c, "Episode 39:", 0, 0, 60, WHITE, olw=10)
        text(c, "Into the Bag", 0, 125, 130, hexc("#8CE99A"), outline=INK, olw=20)
        c.restore()
    # a trash bag hops in from below; Wilt's floppy top waves out of it
    p = seg(t, 0.3, 1.0)
    y = lerp(2500, 1820, ease_out(p)) - 60 * abs(math.sin(math.pi * 2 * seg(t, 1.0, 2.0))) * (t > 1.0)
    c.save(); c.translate(W / 2, y); c.scale(1.3, 1.3); c.translate(-W / 2, -CT)
    bag_back39(c, W / 2, 0.0)
    wilt11(c, W / 2 + 20, IN_Y - 40, -1.57 + 0.5 * math.sin(t * 7), (0, -1), mood="sad")
    bag_front39(c, W / 2, 1.0, 0.0, t)
    c.restore()


# ======================================================================
#   the kitchen beside the fridge
# ======================================================================
def window39(c, t):
    x0, y0, x1, y1 = WIN
    rrect(c, x0 - 34, y0 - 34, x1 - x0 + 68, y1 - y0 + 68, 22); c.set_source_rgb(*WHITE); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexc("#74C0FC")); g.add_color_stop_rgb(1, *hexc("#D0EBFF"))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    sx, sy = SUN
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    gs = cairo.RadialGradient(sx, sy, 20, sx, sy, 480)
    gs.add_color_stop_rgba(0, 1, 0.98, 0.8, 1); gs.add_color_stop_rgba(0.35, 1, 0.93, 0.6, 0.8); gs.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(gs); c.fill()
    ellipse(c, sx, sy, 120, 120, hexc("#FFE066"), lw=6)
    for (cx_, cy_) in ((x0 + (180 + t * 22) % 1100 - 100, 560), (x0 + (600 + t * 15) % 1100 - 100, 120)):
        for (dx, dy, r) in ((-60, 0, 50), (0, -24, 64), (64, 0, 48)):
            ellipse(c, cx_ + dx, cy_ + dy, r, r * 0.8, WHITE, stroke=False)
    c.restore()
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    for lw, col in ((16, INK), (7, WHITE)):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.move_to(mx, y0); c.line_to(mx, y1); c.move_to(x0, my); c.line_to(x1, my); c.stroke()
    rrect(c, x0 - 70, y1 + 34, x1 - x0 + 140, 44, 10); c.set_source_rgb(*hexc("#C48A4A")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()


def rays(c, t, a=1.0):
    sx, sy = SUN
    for j in range(8):
        ang = -1.25 + 0.3 * j + 0.04 * math.sin(t * 1.5 + j)
        c.move_to(sx, sy)
        c.line_to(sx + 3000 * math.sin(ang), sy + 3000 * math.cos(ang))
        c.line_to(sx + 3000 * math.sin(ang + 0.12), sy + 3000 * math.cos(ang + 0.12))
        c.close_path(); c.set_source_rgba(1, 0.96, 0.75, 0.2 * a); c.fill()


def kitchen(c, t):
    """Kitchen wall, window and counter to the right of the fridge."""
    c.rectangle(BODY_R, -2000, 4000, 5000); c.set_source_rgb(*hexc("#FFF1D6")); c.fill()
    c.set_source_rgba(*hexc("#E9C99A"), 0.6); c.set_line_width(3)
    for gx in range(BODY_R, BODY_R + 4000, 120):
        c.move_to(gx, -2000); c.line_to(gx, CT); c.stroke()
    for gy in range(-2000, CT, 120):
        c.move_to(BODY_R, gy); c.line_to(BODY_R + 4000, gy); c.stroke()
    window39(c, t)
    rays(c, t, 1.0)
    # counter
    c.rectangle(BODY_R - 20, CT, 4000, 56); c.set_source_rgb(*hexc("#C48A4A")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(6); c.move_to(BODY_R, CT + 14); c.line_to(BODY_R + 4000, CT + 14); c.stroke()
    c.rectangle(BODY_R - 10, CT + 56, 4000, 2000); c.set_source_rgb(*hexc("#3BA5A0")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for dx in (300, 900, 1500, 2100):
        rrect(c, BODY_R + dx - 260, CT + 120, 520, 800, 24); c.set_source_rgb(*hexc("#2F8F8A")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        rrect(c, BODY_R + dx - 60, CT + 170, 120, 26, 13); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve(); c.stroke()


def fridge_body(c):
    """The side of the fridge (white), between the opening and the kitchen."""
    c.rectangle(FXR, -2500, BODY_R - FXR, 5500); c.set_source_rgb(*hexc("#DDE7EE")); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(9)
    c.move_to(FXR, -2500); c.line_to(FXR, 3000); c.move_to(BODY_R, -2500); c.line_to(BODY_R, 3000); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(14); c.move_to(BODY_R - 30, -2500); c.line_to(BODY_R - 30, 3000); c.stroke()
    # the rubber seal
    c.set_source_rgb(*hexc("#ADB5BD")); c.set_line_width(12); c.move_to(FXR + 14, -2500); c.line_to(FXR + 14, 3000); c.stroke()


def door39(c, th, t):
    """The fridge door, hinged at FXR, seen from outside. th = pi/2 open (edge-on) .. 0 shut."""
    x1, x0 = FXR + 20, -1700
    y0, y1 = TOP - 2300, TOP + 1900
    xl = x1 - (x1 - x0) * math.cos(th)
    e = 380 * math.sin(th)
    c.move_to(xl, y0 - e); c.line_to(x1, y0); c.line_to(x1, y1); c.line_to(xl, y1 + e); c.close_path()
    c.set_source_rgb(*hexc("#F1F5F9")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    if xl < x1 - 30:
        # handle near the free edge
        u = 0.035
        hx = lerp(xl, x1, u)
        hy0, hy1 = TOP - 700 - (1 - u) * e * 0.4, TOP + 500 + (1 - u) * e * 0.4
        rrect(c, hx - 24, hy0, 48, hy1 - hy0, 24); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        # a soft sheen across the door
        c.save(); c.move_to(xl, y0 - e); c.line_to(x1, y0); c.line_to(x1, y1); c.line_to(xl, y1 + e); c.close_path(); c.clip()
        for j in range(3):
            xx = lerp(xl, x1, 0.25 + 0.22 * j)
            c.move_to(xx, y0 - 400); c.line_to(xx + 120, y0 - 400); c.line_to(xx - 500, y1 + 400); c.line_to(xx - 620, y1 + 400); c.close_path()
            c.set_source_rgba(1, 1, 1, 0.35); c.fill()
        c.restore()
    if th < 0.02:                     # magnets on the shut door: the star and the pizza
        star(c, 900, TOP - 380, 70, 0.15, hexc("#FF922B"))
        c.save(); c.translate(1250, TOP + 150); c.rotate(0.2)
        c.move_to(0, -90); c.line_to(80, 70); c.curve_to(30, 95, -30, 95, -80, 70); c.close_path()
        c.set_source_rgb(*hexc("#FFD43B")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.set_source_rgb(*hexc("#E8590C")); c.set_line_width(14)
        c.move_to(-80, 70); c.curve_to(-30, 95, 30, 95, 80, 70); c.stroke()
        for (px, py) in ((0, -20), (-28, 40), (30, 30)):
            ellipse(c, px, py, 14, 14, hexc("#E03131"), lw=4)
        c.restore()


def door_th(t):
    if t < DOOR[0]:
        return math.pi / 2
    p = seg(t, *DOOR)
    return math.pi / 2 * (1 - p * p)


# ======================================================================
#   the trash bag: open, gathered, twisted, tied
# ======================================================================
def bag_back39(c, x, g):
    """The dark inside of the bag's mouth (shrinks as it's gathered)."""
    k = 1 - g
    if k < 0.08:
        return
    y = MOUTH - 40 * g
    ellipse(c, x, y, BAG_W * 0.82 * k, 46 * k + 4, BAG_D, lw=6)
    ellipse(c, x, y + 10 * k, BAG_W * 0.7 * k, 30 * k + 2, (0.07, 0.09, 0.08), stroke=False)


def bag_front39(c, x, sq=1.0, g=0.0, t=0.0, tw=0.0, knot=0.0):
    """g 0..1 gathers the mouth shut into a neck; tw twists it; knot 0..1 ties a knot with two ears."""
    h = BAG_H * sq
    bw = BAG_W * 1.1 / S(sq) ** 0.3
    wr = BAG_W * 0.82 * (1 - 0.88 * g)
    top = -h - 40 * g
    c.save(); c.translate(x, CT)

    def body():
        c.move_to(-wr, top)
        c.curve_to(-bw * 1.05 * lerp(1, 0.9, g), -h * 0.75, -bw * 1.18, -h * 0.2, -bw * 0.9, -6)
        c.curve_to(-bw * 0.5, 6, bw * 0.5, 6, bw * 0.9, -6)
        c.curve_to(bw * 1.18, -h * 0.2, bw * 1.05 * lerp(1, 0.9, g), -h * 0.75, wr, top)
        c.curve_to(wr * 0.7, top + 34 * (1 - g), -wr * 0.7, top + 34 * (1 - g), -wr, top)
        c.close_path()
    body()
    gr = cairo.LinearGradient(-bw, 0, bw, 0)
    gr.add_color_stop_rgb(0, *BAG_D); gr.add_color_stop_rgb(0.35, *BAG); gr.add_color_stop_rgb(1, *BAG_D)
    c.set_source(gr); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(9)
    c.move_to(-bw * 0.55, -h * 0.75); c.curve_to(-bw * 0.75, -h * 0.5, -bw * 0.7, -h * 0.3, -bw * 0.5, -h * 0.15); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(6)
    c.move_to(bw * 0.3, -h * 0.8); c.curve_to(bw * 0.45, -h * 0.55, bw * 0.4, -h * 0.4, bw * 0.55, -h * 0.25); c.stroke()
    # creases: run up toward the gathered neck
    c.set_source_rgba(*INK, 0.5); c.set_line_width(4)
    for dx in (-0.45, -0.15, 0.15, 0.45):
        c.move_to(lerp(bw * dx * 0.6, wr * dx * 1.6, g), top + 40)
        c.curve_to(bw * dx, -h * 0.7, bw * (dx * 0.9), -h * 0.55, bw * dx * 1.1, -h * 0.4); c.stroke()
    if g < 0.5:                       # the ruffled rim
        a = 1 - 2 * g
        c.set_source_rgba(*BAG, a); c.set_line_width(14)
        c.move_to(-wr, top)
        for j in range(9):
            xx = lerp(-wr, wr, (j + 1) / 9)
            c.line_to(xx, top + 30 * (1 - g) * math.sin(math.pi * (j + 1) / 9) + (8 if j % 2 else -6))
        c.stroke_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    if g > 0.5:                       # the gathered neck, twisting
        k = (g - 0.5) * 2
        nh = 110 * k
        nw = 34
        c.move_to(-wr, top + 4); c.line_to(-nw, top - nh); c.line_to(nw, top - nh); c.line_to(wr, top + 4); c.close_path()
        c.set_source_rgb(*BAG); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.save(); c.move_to(-wr, top + 4); c.line_to(-nw, top - nh); c.line_to(nw, top - nh); c.line_to(wr, top + 4); c.close_path(); c.clip()
        c.set_source_rgba(*INK, 0.6); c.set_line_width(4)
        for j in range(6):
            yy = top - nh * (j + 0.5) / 6
            off = 14 * math.sin(tw * 9 + j)
            c.move_to(-60, yy + 10 + off); c.line_to(60, yy - 10 - off); c.stroke()
        c.restore()
        # a puff of ruffles above the neck
        ry = top - nh
        for j, dx in enumerate((-46, -16, 16, 46)):
            c.save(); c.translate(dx, ry - 18); c.rotate(0.3 * dx / 46 + 0.15 * math.sin(tw * 8 + j))
            ellipse(c, 0, -10, 20, 34 * k, BAG, lw=5)
            c.restore()
        if knot > 0:
            kk = back_out(knot)
            c.save(); c.translate(0, ry + 6); c.scale(S(kk), S(kk))
            for side in (-1, 1):          # two ears
                c.save(); c.rotate(side * 0.7)
                c.move_to(0, 0); c.curve_to(side * 30, -90, side * 90, -70, side * 40, -10); c.close_path()
                c.set_source_rgb(*BAG); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
                c.restore()
            ellipse(c, 0, 0, 36, 30, BAG_D, lw=6)
            c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(5); c.arc(-8, -8, 18, 3.6, 4.6); c.stroke()
            c.restore()
    c.restore()


def gather_k(t):
    return ease(seg(t, *GATHER)) if t >= GATHER[0] else 0.0


def bag_sq(t):
    sq = 1.0
    for t0, amp in ((T_RUSTLE, 0.12), (JUMP[1], 0.18)):
        if t0 <= t < t0 + 0.6:
            q = seg(t, t0, t0 + 0.6)
            sq -= amp * math.sin(math.pi * q * 3) * (1 - q)
    return sq


def bag_wobble(t):
    """small side-to-side wiggle of the bag (rad) while things move inside"""
    r = 0.0
    for t0, d, amp in ((T_RUSTLE, 0.7, 0.04), (JUMP[1], 0.8, 0.05), (T_POPUP[0], 0.5, 0.025), (T_DUCKDN[0], 0.5, 0.03)):
        if t0 <= t < t0 + d:
            q = seg(t, t0, t0 + d)
            r += amp * math.sin(q * 14) * (1 - q)
    if GATHER[0] <= t < TWIST[1]:
        r += 0.02 * math.sin(t * 30)
    return r


# ======================================================================
#   the glove (+ Wilt)
# ======================================================================
WBASE = 226


def glove_state(t):
    """-> x, tip_y, grip, holding_wilt, rot  (or None)"""
    if t < CARRY[0]:
        bob = 10 * math.sin(t * 2.2)
        return 2700, 190 + bob, 0.85, True, 0.0
    hover = (BAGX + 70, MOUTH - 410)
    if t < CARRY[1]:
        p = ease(seg(t, *CARRY))
        x, y = hop((2700, 190), hover, p, 120)
        return x, y, 0.85, True, 0.0
    if t < T_LET:
        return hover[0] + 5 * math.sin(t * 30) * seg(t, CARRY[1], T_LET), hover[1], 0.85, True, 0.0
    if t < T_LET + 1.0:
        p = ease(seg(t, T_LET + 0.25, T_LET + 1.0))
        return hover[0] + 150 * p, hover[1] - 1700 * p, lerp(0.85, 0.0, seg(t, T_LET, T_LET + 0.15)), False, 0.0
    if t < GLOVE_DN[0]:
        return None
    # tying the bag
    neck = (BAGX + 40, MOUTH - 40)
    if t < GLOVE_DN[1]:
        p = ease_out(seg(t, *GLOVE_DN))
        return neck[0] + 120 * (1 - p), lerp(-1400, neck[1] - 60, p), 0.0, False, 0.0
    g = gather_k(t)
    if t < TWIST[0]:
        return neck[0], neck[1] - 60 - 60 * g, ease(seg(t, GLOVE_DN[1], GATHER[0] + 0.15)) * 0.9, False, 0.0
    ny = neck[1] - 120
    if t < GLOVE_UP[0]:
        rot = 0.25 * math.sin((t - TWIST[0]) * 18) * (t < TWIST[1])
        lift = 20 * math.sin(math.pi * seg(t, T_KNOT, T_KNOT + 0.4))
        return neck[0], ny - 60 * seg(t, TWIST[0], T_KNOT) - lift, 0.9, False, rot
    p = ease(seg(t, *GLOVE_UP))
    return neck[0] + 200 * p, ny - 60 - 1700 * p, lerp(0.9, 0.0, seg(t, GLOVE_UP[0], GLOVE_UP[0] + 0.15)), False, 0.0


def wilt_state(t):
    """-> x, y, ang, kw, where ('glove' / 'fall' / 'bag')"""
    kw = dict(look=(-1, 0.6), mood="sad", blush=0.0, sq=1.0)
    gs = glove_state(t)
    if gs is not None and gs[3]:
        x, tip, _, _, _ = gs
        y = tip + 326
        kw["look"] = (0.3, -1) if t < T_SIGH + 0.3 else (-1, 0.8)
        if SHOT_A3 <= t:
            kw["look"] = (-1, 0.9)
        if T_SIGH <= t < T_SIGH + 1.0:
            q = seg(t, T_SIGH, T_SIGH + 1.0)
            kw["sq"] = 1 + 0.08 * math.sin(math.pi * min(1, q * 2)) - 0.1 * math.sin(math.pi * max(0, q * 2 - 1))
        if CARRY[1] <= t:
            kw.update(mood="shock", look=(0, 1))
        return x, y, -1.57, kw, "glove"
    if t < T_RUSTLE:
        p = seg(t, T_LET, T_RUSTLE)
        return WILT_X, lerp(MOUTH - 410 + 326, IN_Y, p * p), -1.57, dict(kw, mood="shock", look=(0, -1)), "fall"
    # in the bag
    y = IN_Y
    ang = lerp(-1.57, -2.5, ease(seg(t, T_RUSTLE + 0.3, T_RUSTLE + 1.0)))
    look = (-1, -0.6)
    mood = "sad"
    if t >= T_PEEK[0]:
        y = lerp(IN_Y, IN_Y - 135, ease(seg(t, *T_PEEK)))
    if t >= JUMP[1]:                                  # Crumb lands: Wilt bounces, startled
        mood = "shock"
        look = (-1, 0)
        y -= 40 * math.sin(math.pi * seg(t, JUMP[1], JUMP[1] + 0.35))
    if t >= T_POPUP[1]:
        mood, look = "shy", (-1, 0)
        kw["blush"] = ease(seg(t, T_HUG, T_HUG + 0.4))
    if t >= T_DUCKDN[0] - 0.4:
        mood, look = "shock", (0, -1)
    if t >= T_DUCKDN[0]:
        y = lerp(IN_Y - 135, IN_Y + 40, ease(seg(t, *T_DUCKDN)))
    return WILT_X, y, ang, dict(kw, mood=mood, look=look), "bag"


def wave_leaf(c, x, y, t):
    """Wilt's little waving leaf (a frond on its right side)."""
    if not (T_WAVE[0] <= t < T_WAVE[1] + 0.3):
        return
    k = math.sin(math.pi * seg(t, T_WAVE[0], T_WAVE[1] + 0.3))
    a = -0.9 + 0.55 * math.sin((t - T_WAVE[0]) * 12)
    c.save(); c.translate(x + 66, y - 120); c.rotate(a); c.scale(S(k), S(k))
    c.move_to(0, 0); c.curve_to(20, -40, 50, -70, 80, -70); c.curve_to(80, -40, 50, -10, 0, 0); c.close_path()
    c.set_source_rgb(*PALE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*PALE_D); c.set_line_width(3); c.move_to(4, -4); c.line_to(66, -56); c.stroke()
    c.restore()


def draw_wilt_hung(c, t):
    x, y, ang, kw, where = wilt_state(t)
    if where != "glove":
        return
    sway = 0.06 * math.sin(t * 2.6)
    px, py = x - 10, y - WBASE - 170
    c.save(); c.translate(px, py); c.rotate(sway); c.translate(-px, -py)
    wilt11(c, x, y, ang, kw["look"], mood=kw["mood"], sq=kw["sq"])
    wave_leaf(c, x, y, t)
    if t >= SHOT_A3 + 0.8:                               # a tear
        q = ((t - SHOT_A3 - 0.8) * 0.8) % 1
        c.save(); c.translate(x - 22, y - 128 + 60 * q * q)
        c.move_to(0, -12); c.curve_to(9, 0, 9, 10, 0, 12); c.curve_to(-9, 10, -9, 0, 0, -12); c.close_path()
        c.set_source_rgba(*TEAR, 1 - q); c.fill(); c.restore()
    c.restore()


def draw_glove(c, t):
    gs = glove_state(t)
    if gs is None:
        return
    x, tip, grip, holding, rot = gs
    c.save(); c.translate(x, tip); c.rotate(rot); c.translate(-x, -tip)
    glove(c, x, tip, grip)
    c.restore()


# ======================================================================
#   Crumb
# ======================================================================
def crumb_state(t):
    """-> x, y, kw, rot, sq, where ('shelf' / 'air' / 'bag')"""
    kw = dict(mood="worried", look=(1, -1), arm="down")
    if t < RUN[0]:
        if t >= SHOT_A2:
            kw["look"] = (1, -1)
        if t >= SHOT_B2:
            kw.update(mood="scared", look=(1, -0.3), arm="wave_l")
        if t >= SHOT_B2 + 1.0:
            kw.update(mood="worried", arm="down", look=(1, 0.2))
        return CR0, TOP, kw, 0.0, 1.0, "shelf"
    if t < RUN[1]:
        p = seg(t, *RUN)
        x = lerp(CR0, EDGE, ease(p))
        y = TOP - 26 * abs(math.sin(p * math.pi * 4))
        return x, y, dict(kw, mood="scared", look=(1, 0), arm="wave"), 0.12, 1.0, "shelf"
    if t < T_LOOKDN:                                       # teeter on the edge
        q = seg(t, *T_TEETER)
        rot = 0.22 * math.sin(q * math.pi * 3) * (1 - q)
        return EDGE, TOP, dict(kw, mood="scared", look=(1, 1), arm="wave_l"), rot, 1.0, "shelf"
    if t < T_LOOKBK:
        sh = 2.0 if t >= T_GRAB else 0.0
        return EDGE, TOP, dict(kw, mood="worried", look=(0.7, 1), shake=sh), 0.0, 1.0, "shelf"
    if t < T_LETGO:
        nod = 0.08 * math.sin(math.pi * seg(t, T_NOD, T_NOD + 0.35))
        mood = "worried" if t < T_NOD - 0.2 else "sheepish"
        return EDGE, TOP, dict(kw, mood=mood, look=(-1, -0.1)), nod, 1.0, "shelf"
    if t < JUMP[0]:
        sq = 1.0
        if t >= CROUCH[0]:
            sq = 1 - 0.22 * ease(seg(t, *CROUCH))
        return EDGE, TOP, dict(kw, mood="worried", look=(1, 0.2)), 0.0, sq, "shelf"
    if t < JUMP[1]:
        p = seg(t, *JUMP)
        x, y = hop((EDGE, TOP), (CR_IN, IN_Y), p, 520)
        return x, y, dict(kw, mood="scared", look=(1, 1), arm="wave_l"), 0.5 * math.sin(math.pi * p), 1.0, "air"
    # in the bag
    y = IN_Y + 60
    mood, look = "scared", (1, -0.5)
    if t >= T_POPUP[0]:
        y = lerp(IN_Y + 60, IN_Y - 150, back_out(seg(t, *T_POPUP)))
        mood, look = "sheepish", (1, 0)
    if t >= T_DUCKDN[0] - 0.4:
        mood, look = "scared", (0, -1)
    if t >= T_DUCKDN[0]:
        y = lerp(IN_Y - 150, IN_Y + 60, ease(seg(t, *T_DUCKDN)))
    return CR_IN, y, dict(kw, mood=mood, look=look, arm="none"), 0.1 if T_HUG <= t < T_DUCKDN[0] else 0.0, 1.0, "bag"


def draw_crumb(c, t, where_want):
    x, y, kw, rot, sq, where = crumb_state(t)
    if where != where_want:
        return
    kw = dict(kw)
    c.save()
    if sq != 1.0:
        c.translate(x, y); c.scale(1 / S(sq) ** 0.5, S(sq)); c.translate(-x, -y)
    crumb_bitten(c, x, y, 1.0, rot=rot, **kw)
    if where == "bag" and T_HUG <= t < T_DUCKDN[0]:     # an arm around Wilt
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x + 68, y - 150); c.curve_to(x + 120, y - 190, x + 150, y - 170, x + 170, y - 150); c.stroke()
    if where == "shelf" and t < SHOT_F:
        shiny(c, t, x, y, 250, 0.35)
    c.restore()


# ======================================================================
#   Dill (and his sword at any angle)
# ======================================================================
def dill_sword(c, x, y, k, mood="angry", look=(0, -0.3), glint=0.0):
    """Dill (crownless) with his right arm raised by k (0 = hanging down, 1 = sword straight up)."""
    c.save()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.rectangle(x - 600, y - 800, 1200, 1000)
    c.rectangle(x + 77, y - 162, 80, 80)                 # hide the stock right arm
    c.clip()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    dill(c, x, y, mood=mood, look=look, arm="down", crown_on=False)
    c.restore()
    a = lerp(0.87, -1.25, ease(k))
    sx, sy = x + 70, y - 155
    hx, hy = sx + 104 * math.cos(a), sy + 104 * math.sin(a)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    sa = a - 0.2
    tx, ty = hx + 160 * math.cos(sa), hy + 160 * math.sin(sa)
    c.set_source_rgb(*INK); c.set_line_width(15); c.move_to(hx - 8 * math.cos(sa), hy - 8 * math.sin(sa)); c.line_to(tx, ty); c.stroke()
    c.set_source_rgb(*hexc("#E9C98B")); c.set_line_width(9); c.move_to(hx - 8 * math.cos(sa), hy - 8 * math.sin(sa)); c.line_to(tx, ty); c.stroke()
    fx, fy = hx + 95 * math.cos(sa), hy + 95 * math.sin(sa)
    nx, ny = -math.sin(sa), math.cos(sa)
    c.move_to(fx, fy); c.line_to(fx + 40 * nx + 10 * math.cos(sa), fy + 40 * ny + 10 * math.sin(sa))
    c.line_to(fx + 30 * math.cos(sa), fy + 30 * math.sin(sa)); c.close_path()
    c.set_source_rgb(*hexc("#FF4D6D")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(10); c.move_to(sx, sy); c.line_to(hx, hy); c.stroke()
    ellipse(c, hx, hy, 13, 13, hexc("#7BC043"), lw=4)
    if glint > 0:
        star(c, tx, ty, 40 * glint, glint * 4, WHITE)


def dill_state(t):
    """-> x, mode ('stock' kw / 'sword' k), kw"""
    x = DI_X
    kw = dict(mood="shocked", look=(1, -1), arm="down")
    if t < SHOT_B2:
        kw.update(mood="sad" if t >= SHOT_A2 + 0.4 else "shocked", look=(1, -1))
    elif t < RUN[0]:
        kw.update(mood="shocked", look=(1, 0) if t < SHOT_B2 + 1.0 else (1, 0.3))
    elif t < T_GRAB:
        kw.update(mood="shocked", look=(1, 0.3) if t < RUN[1] else (1, 0.5))
    elif t < T_LETGO:
        p = ease_out(seg(t, T_GRAB - 0.25, T_GRAB))
        x = lerp(DI_X, DI_X + 5, p)
        mood = "angry" if t < T_LOOKBK + 0.3 else "sad"
        lk = (1, 0)
        if T_NO <= t < T_LOOKBK:                           # shaking his head: no!
            lk = (math.sin((t - T_NO) * 22), 0)
        kw.update(mood=mood, look=lk, arm="point")
    elif t < JUMP[1]:
        x = lerp(DI_X + 5, DI_X, ease(seg(t, T_LETGO, T_LETGO + 0.4)))
        kw.update(mood="sad", look=(1, 0.3) if t < JUMP[0] else (1, -0.2), arm="down")
    elif t < SHOT_F:
        kw.update(mood="sad", look=(1, 0.5) if t < SHOT_E2 else (1, 0.2))
    else:
        kw.update(mood="sad", look=(0, 0.4))
        if t >= T_SWORD[0] - 0.5:
            kw.update(mood="angry", look=(0, -0.2))
    return x, kw


def draw_dill(c, t):
    x, kw = dill_state(t)
    if t >= SHOT_F:
        k = ease(seg(t, *T_SWORD))
        gl = math.sin(math.pi * seg(t, T_SWORD[1] - 0.1, T_SWORD[1] + 0.6)) if t >= T_SWORD[1] - 0.1 else 0.0
        dill_sword(c, x, TOP, k, mood=kw["mood"], look=kw["look"], glint=gl)
    else:
        dill(c, x, TOP, crown_on=False, **kw)
        shiny(c, t, x, TOP, 270, 0.35)


# ======================================================================
#   the rest of the gang
# ======================================================================
def gang_mood(t):
    """shared reaction phase: 'up' (looking up at Wilt), 'gasp', 'watch' (at the bag), 'dark'"""
    if t >= SHOT_F:
        return "dark"
    if SHOT_B2 <= t < SHOT_B2 + 1.4:
        return "gasp"
    if t < SHOT_B2:
        return "up"
    return "watch"


def draw_pickles(c, t):
    ph = gang_mood(t)
    for j, x in enumerate(PK_X):
        k = ep30.PYR_K[j]
        look, arms, mood, hop_ = (1, -1), "down", "shock", 0.0
        if ph == "gasp":
            arms, mood = "up", "shock"
            hop_ = 18 * math.sin(math.pi * seg(t, T_GASP + 0.03 * j, T_GASP + 0.3 + 0.03 * j))
        elif ph == "watch":
            look = (1, 0.2)
            if JUMP[0] <= t < JUMP[1] + 0.3:
                arms = "up"
        elif ph == "dark":
            look, mood = (0, 0.3), "closed"
        c.save(); c.translate(x, TOP - hop_); c.scale(ep30.PK, ep30.PK)
        pickle_kid(c, 0, 0, k, look=look, arms=arms, mood=mood)
        c.restore()


def draw_gran(c, t):
    ph = gang_mood(t)
    kw = dict(age=1.0, cane="down", look=(1, -0.8), mood="stern", frosty=1.0)
    if ph == "gasp":
        kw.update(mood="shock", cane="up")
    elif ph == "watch":
        kw.update(mood="shock" if JUMP[0] <= t < SHOT_E2 + 1.2 else "stern", look=(1, 0))
    elif ph == "dark":
        kw.update(mood="soft", look=(0.4, 0.4))
    c.save(); c.translate(GR_X, TOP); c.scale(1.35, 1.35); c.translate(-GR_X, -TOP)
    draw_gran_at(c, GR_X, TOP, kw)
    c.restore()


def draw_chipx(c, t):
    ph = gang_mood(t)
    kw = dict(mood="eep", arms="down", melt=0.12, look=(1, -1))
    if ph == "gasp":
        kw.update(mood="scared", arms="cover")
    elif ph == "watch":
        kw.update(mood="eep", look=(1, 0))
        if JUMP[0] <= t < JUMP[1] + 0.5:
            kw.update(arms="cover", mood="scared")
    elif ph == "dark":
        kw.update(mood="shy", look=(0, 0.6))
    draw_chip(c, t, CH_X, TOP, kw, 1.0, 0.0)


def draw_peepx(c, t):
    ph = gang_mood(t)
    pkw = dict(mood="shock", wings="down", look=(1, -1))
    skw = dict(eyes="wide", look=(1, -1))
    if ph == "up":
        pkw.update(mood="shock" if t < SHOT_A2 + 0.5 else "blink")
        skw.update(eyes="open")
    elif ph == "gasp":
        pkw.update(mood="shock", wings="hug", look=(1, 0))
        skw.update(eyes="wide", look=(1, 0))
    elif ph == "watch":
        pkw.update(mood="shock", wings="hug" if JUMP[0] <= t < JUMP[1] + 0.5 else "down", look=(1, 0.3))
        skw.update(eyes="wide", look=(1, 0.3))
        if T_HUG <= t < SHOT_E2:
            pkw.update(mood="love", wings="down")
            skw.update(eyes="open")
    elif ph == "dark":
        pkw.update(mood="blink" if t >= T_SNIFF else "shock", look=(0, 0.3), wings="down")
        skw.update(eyes="shut" if t >= T_SNIFF + 0.3 else "open", look=(0, 0.3))
    sob = 0.0
    if ph == "dark" and t >= T_SNIFF:
        sob = 6 * abs(math.sin((t - T_SNIFF) * 7))
    draw_peep(c, t, PE_X, TOP + sob * 0.3, **pkw)
    squeak_duck(c, PE_X, TOP - 192 + sob * 0.3, SQ_S, t=t, **skw)
    if ph == "dark" and t >= T_SNIFF:                       # crying: two streams of tears
        k = ease_out(seg(t, T_SNIFF, T_SNIFF + 0.4))
        for side in (-1, 1):
            for j in range(4):
                q = ((t - T_SNIFF) * 1.8 + j / 4) % 1
                tx = PE_X + side * (32 + 80 * q)
                ty = TOP - 88 - 40 * math.sin(math.pi * q) + 70 * q
                c.save(); c.translate(tx, ty)
                c.move_to(0, -15 * k); c.curve_to(11, 0, 11, 12, 0, 15); c.curve_to(-11, 12, -11, 0, 0, -15 * k); c.close_path()
                c.set_source_rgba(*TEAR, (1 - q) * k); c.fill_preserve(); c.set_source_rgba(*INK, 0.6 * (1 - q) * k); c.set_line_width(2); c.stroke()
                c.restore()


# ======================================================================
#   Sudsy + the Duck
# ======================================================================
def sud_visor(c, x, y, s, k, t):
    """Sudsy pulls its green scrubby top down over its eyes."""
    if k <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    yb = lerp(-60, 44, k)
    c.move_to(-178, -66)
    c.line_to(178, -66)
    c.line_to(178, yb)
    for i in range(19):
        xx = 178 - i * (356 / 18)
        c.line_to(xx, yb + (14 if i % 2 else 0))
    c.close_path()
    c.set_source_rgb(*SCRUB); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*SCRUB_D, 0.8); c.set_line_width(3)
    for i in range(22):
        xx = -160 + i * 15
        c.move_to(xx, -58); c.line_to(xx + 6, yb - 6 - (i % 3) * 6); c.stroke()
    c.restore()


def draw_sudsy(c, t):
    sq = 1.0
    look = (-0.8, -1)
    eyes, grin = 1.0, 0.0
    shake = 0.0
    if t >= CARRY[0]:
        look = (-1, -0.4)
    if t >= T_RUSTLE:
        look = (-1, 0.2)
        eyes = 1.0
    if JUMP[0] <= t < JUMP[1] + 0.3:
        look = (-1, -0.6)
    vk = 0.0
    if t >= T_VISOR[0]:
        vk = ease_out(seg(t, *T_VISOR)) - 0.45 * math.sin(math.pi * seg(t, 22.85, 23.35))
        shake = 4.0
    if t >= SHOT_E2:
        vk = 0.0
    x = SUD_X + shake * math.sin(t * 60)
    y = CT - 120 * SS * S(sq)
    sudsy(c, x, y, SS, eyes=eyes, grin=grin, look=look, sq=sq, t=t)
    sud_visor(c, x, y, SS, vk, t)
    if T_VISOR[0] <= t < SHOT_E:                          # soapy sobs
        bubbles(c, t, x, y - 60, n=6, spread=110, t0=T_VISOR[0], rise=260, rate=0.9)


def draw_duck(c, t):
    p = ease(seg(t, *T_DTURN)) if t >= T_DTURN[0] else 0.0
    gaze = lerp(-0.7, 1.0, p)
    tilt = 0.18 * p
    clean_duck(c, DUCK_X, CT, tilt=tilt, gaze=gaze, s=DUCK_S, frosty=1.0)
    party_hat(c, DUCK_X, CT, DUCK_S, tilt)


# ======================================================================
#   scenes
# ======================================================================
def fridge_inside(c, t):
    """The fridge interior (the established frosty set), with the jar and milk carton."""
    ep29.scene_set(c, 80.0)
    ep26.carton_front(c, 0.0)


def draw_gang(c, t):
    draw_pickles(c, t)
    draw_gran(c, t)
    draw_chipx(c, t)
    draw_peepx(c, t)
    if t < SHOT_F:
        x, kw = dill_state(t)
        if kw.get("arm") == "point":                      # Dill grabs the crust: drawn over Crumb
            draw_crumb(c, t, "shelf")
            draw_dill(c, t)
            return
    draw_dill(c, t)
    draw_crumb(c, t, "shelf")


def light_open(c, a=1.0):
    c.rectangle(-2000, -2500, FXR + 2000, 6000); c.set_source_rgba(1.0, 0.95, 0.8, 0.16 * a); c.fill()


def scene_outside(c, t):
    """The open fridge (left), its white side, and the kitchen counter with the bag (right)."""
    # the inside of the fridge, clipped to the opening
    c.save(); c.rectangle(-3000, -3000, FXR + 3000, 7000); c.clip()
    fridge_inside(c, t)
    draw_gang(c, t)
    light_open(c)
    c.restore()
    kitchen(c, t)
    th = door_th(t)
    fridge_body(c)
    # bag + Sudsy + Duck
    draw_duck(c, t)
    draw_sudsy(c, t)
    g = gather_k(t)
    wob = bag_wobble(t)
    c.save(); c.translate(BAGX, CT); c.rotate(wob); c.translate(-BAGX, -CT)
    bag_back39(c, BAGX, g)
    wx, wy, ang, wkw, where = wilt_state(t)
    c.save()
    if where in ("fall", "bag"):
        if where == "bag":
            c.rectangle(BAGX - 600, -3000, 1200, MOUTH + 3000 + 60); c.clip()
        wilt11(c, wx, wy, ang, wkw["look"], mood=wkw["mood"], sq=wkw["sq"], blush=wkw["blush"])
    c.restore()
    c.save(); c.rectangle(BAGX - 600, -3000, 1200, MOUTH + 3000 + 60); c.clip()
    draw_crumb(c, t, "bag")
    c.restore()
    tw = seg(t, *TWIST) if t >= TWIST[0] else 0.0
    kn = seg(t, T_KNOT, T_KNOT + 0.35) if t >= T_KNOT else 0.0
    bag_front39(c, BAGX, bag_sq(t), g, t, tw, kn)
    c.restore()
    if T_HUG + 0.2 <= t < T_DUCKDN[0]:                    # hearts over the pair
        for j in range(3):
            q = ((t - T_HUG) * 0.8 + j / 3) % 1
            heart(c, BAGX + 60 * (j - 1), MOUTH - 300 - 140 * q, 0.9, 1 - q)
    if T_RUSTLE <= t < T_RUSTLE + 0.8:
        bits(c, t, T_RUSTLE)
    if JUMP[1] <= t < JUMP[1] + 0.8:
        bits(c, t, JUMP[1])
    draw_crumb(c, t, "air")
    draw_wilt_hung(c, t)
    draw_glove(c, t)
    # the door, last: it swings shut over the opening
    if th < math.pi / 2 - 0.01:
        door39(c, th, t)
    words_outside(c, t)


def bits(c, t, t0):
    """little scraps puffing out of the bag"""
    q = seg(t, t0, t0 + 0.8)
    rnd = random.Random(int(t0 * 10))
    for j in range(7):
        a = -math.pi / 2 + rnd.uniform(-1.0, 1.0)
        r = 260 * ease_out(q) * rnd.uniform(0.6, 1.0)
        bx = BAGX + r * math.cos(a)
        by = MOUTH - 20 + r * math.sin(a) + 300 * q * q
        c.save(); c.translate(bx, by); c.rotate(q * 6 + j)
        col = (hexc("#FF6B9A"), hexc("#FFD43B"), hexc("#74C0FC"), hexc("#8CE99A"))[j % 4]
        c.rectangle(-12, -8, 24, 16); c.set_source_rgba(*col, 1 - q); c.fill_preserve()
        c.set_source_rgba(*INK, 1 - q); c.set_line_width(3); c.stroke()
        c.restore()


def scene_dark(c, t):
    fridge_inside(c, t)
    draw_gang(c, t)
    c.rectangle(-3000, -3000, 8000, 8000); c.set_source_rgba(0.03, 0.06, 0.2, 0.42); c.fill()
    # a faint glow on the gang (so faces read)
    g = cairo.RadialGradient(1100, TOP - 200, 50, 1100, TOP - 200, 900)
    g.add_color_stop_rgba(0, 0.6, 0.75, 1.0, 0.16); g.add_color_stop_rgba(1, 0.6, 0.75, 1.0, 0.0)
    c.rectangle(-3000, -3000, 8000, 8000); c.set_source(g); c.fill()
    if t >= T_SWORD[0]:                                   # a cold light catches the raised sword
        k = ease(seg(t, *T_SWORD))
        g = cairo.RadialGradient(DI_X + 140, TOP - 420, 20, DI_X + 140, TOP - 420, 420)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.25 * k); g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        c.rectangle(-3000, -3000, 8000, 8000); c.set_source(g); c.fill()
    words_dark(c, t)


# ======================================================================
#   words
# ======================================================================
def words_outside(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("aaaaahhh~", 2700, -330, 80, YEL, 2.1, 1.1, -0.04)
    w("sigh...", 2950, 230, 80, ICY, T_SIGH + 0.1, 1.1, 0.05)
    w("!", CR0, TOP - 420, 130, RED, SHOT_A2 + 0.05, 0.5, 0.08)
    w("bye...", 2900, 330, 76, WHITE, T_WAVE[0] + 0.1, 0.9, -0.05)
    w("!!", BAGX + 280, MOUTH - 360, 120, RED, CARRY[1] - 0.1, 0.5, 0.06)
    w("RUSTLE!", BAGX, MOUTH - 230, 100, YEL, T_RUSTLE, 0.7, -0.05)
    w("GASP!", 1100, TOP - 470, 130, WHITE, T_GASP, 0.9, -0.05)
    w("sniff...", WILT_X + 130, MOUTH - 230, 66, ICY, T_PEEK[1] + 0.1, 0.9, 0.05)
    w("!", EDGE, TOP - 420, 130, RED, RUN[0] + 0.05, 0.5, 0.08)
    w("tick...", EDGE + 60, TOP - 430, 72, WHITE, T_LOOKDN + 0.05, 0.5, -0.05)
    w("tock...", EDGE + 80, TOP - 380, 72, WHITE, T_LOOKDN + 0.55, 0.45, 0.05)
    w("NO!", DI_X - 40, TOP - 470, 120, RED, T_NO, 0.7, -0.06)
    w("...", EDGE - 30, TOP - 400, 110, WHITE, T_LOOKBK + 0.2, 0.7)
    w("HUP!", EDGE + 40, TOP - 420, 120, YEL, JUMP[0], 0.6, -0.06)
    w("FWUMP!", BAGX, MOUTH - 260, 110, YEL, JUMP[1], 0.7, 0.05)
    w("!", WILT_X + 40, MOUTH - 330, 110, RED, JUMP[1] + 0.05, 0.4, 0.08)
    w("awww...", BAGX, MOUTH - 420, 80, PINKY, T_HUG + 0.1, 1.0, -0.04)
    w("nonono!", SUD_X, CT - 360, 80, WHITE, T_VISOR[0] + 0.1, 1.2, 0.05)
    w("creeeak", DUCK_X - 10, CT - 230, 56, WHITE, T_DTURN[0] + 0.1, 0.8, -0.05)
    w("eep!", BAGX, MOUTH - 330, 90, WHITE, T_DUCKDN[0] - 0.2, 0.5, 0.06)
    w("squeak squeak", BAGX + 40, MOUTH - 420, 66, ICY, TWIST[0] + 0.05, 0.7, -0.05)
    w("SQUEAK!", BAGX + 60, MOUTH - 420, 100, WHITE, T_KNOT + 0.05, 0.6, 0.05)
    w("!", PE_X, TOP - 420, 130, RED, DOOR[0] - 0.25, 0.4, 0.08)
    w("THUNK!", 1250, TOP - 280, 140, WHITE, DOOR[1], 0.65, -0.05)


def words_dark(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("sniff...", PE_X + 10, TOP - 420, 72, ICY, T_SNIFF + 0.05, 0.8, -0.05)
    w("sniff!", PE_X + 30, TOP - 440, 72, ICY, T_SNIFF + 1.0, 0.7, 0.05)
    w("waaah...", PE_X, TOP - 460, 80, ICY, T_SNIFF + 1.75, 0.9, -0.04)


# ======================================================================
#   camera
# ======================================================================
GANG_CAM = (1255, 420, 1.08)


def cam(t):
    if t < SHOT_A2:
        keys = [(T_TITLE, 2700, 330, 1.45), (SHOT_A2, 2700, 400, 1.75)]
    elif t < SHOT_A3:
        keys = [(SHOT_A2, 1210, 470, 1.3), (SHOT_A3, 1215, 455, 1.4)]
    elif t < SHOT_B1:
        keys = [(SHOT_A3, 2720, 330, 1.45), (SHOT_B1, 2720, 320, 1.55)]
    elif t < SHOT_B2:
        keys = [(SHOT_B1, 2500, 420, 0.92), (CARRY[1], 2280, 520, 0.95), (T_RUSTLE, 2250, 640, 1.0), (SHOT_B2, 2250, 650, 1.05)]
    elif t < SHOT_B3:
        keys = [(SHOT_B2, 1090, 470, 1.12), (SHOT_B3, 1100, 460, 1.2)]
    elif t < SHOT_C:
        keys = [(SHOT_B3, 2200, 700, 1.4), (SHOT_C, 2210, 690, 1.5)]
    elif t < JUMP[0]:
        keys = [(SHOT_C, 1230, 480, 1.25), (RUN[1], 1470, 500, 1.3), (T_LOOKDN, 1600, 640, 1.1), (T_GRAB - 0.1, 1590, 620, 1.1),
                (T_LOOKBK, 1480, 470, 1.45), (T_LETGO, 1490, 470, 1.55), (JUMP[0], 1560, 500, 1.35)]
    elif t < T_POPUP[1]:
        keys = [(JUMP[0], 1560, 500, 1.35), (JUMP[1] - 0.15, 1950, 560, 1.0), (JUMP[1] + 0.2, 2150, 720, 1.05), (T_POPUP[1], 2160, 700, 1.3)]
    elif t < SHOT_D2:
        keys = [(T_POPUP[1], 2160, 700, 1.3), (SHOT_D2, 2160, 690, 1.4)]
    elif t < SHOT_D3:
        keys = [(SHOT_D2, 2800, 1000, 1.4), (SHOT_D3, 2800, 990, 1.5)]
    elif t < SHOT_E:
        keys = [(SHOT_D3, 1960, 1020, 1.6), (T_DTURN[0], 1900, 1070, 1.9), (SHOT_E, 1890, 1080, 2.0)]
    elif t < SHOT_E2:
        keys = [(SHOT_E, 2180, 600, 1.0), (T_DUCKDN[1], 2180, 560, 1.1), (T_KNOT, 2190, 540, 1.2), (SHOT_E2, 2190, 540, 1.2)]
    elif t < SHOT_F:
        keys = [(SHOT_E2, 1250, 450, 1.05), (DOOR[0], 1250, 450, 1.05), (DOOR[1], 1300, 450, 0.95), (DOOR[1] + 0.25, 1720, 560, 0.62), (SHOT_F, 1730, 560, 0.6)]
    elif t < T_SNIFF:
        keys = [(SHOT_F, 990, 450, 0.98), (T_SNIFF, 1000, 455, 1.03)]
    elif t < T_SWORD[0] - 0.3:
        keys = [(T_SNIFF, PE_X, 520, 1.5), (T_SWORD[0] - 0.3, PE_X + 5, 520, 1.6)]
    else:
        keys = [(T_SWORD[0] - 0.3, DI_X - 30, 420, 1.35), (T_SWORD[1], DI_X, 380, 1.5), (END_T, DI_X + 5, 380, 1.62)]
    cx, cy, z = keyed(keys, t)
    if JUMP[0] <= t < JUMP[1]:                             # follow Crumb through the air
        x, y = crumb_state(t)[:2]
        k = math.sin(math.pi * seg(t, *JUMP))
        cx, cy = lerp(cx, x + 60, 0.6 * k), lerp(cy, y - 120, 0.6 * k)
    for t0, amp in ((T_RUSTLE, 10), (T_GASP, 10), (JUMP[1], 12), (T_KNOT, 6), (DOOR[1], 18), (DUNS[0], 8)):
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
    if t < SHOT_F:
        scene_outside(c, t)
    else:
        scene_dark(c, t)
    c.restore()
    if SHOT_F <= t < SHOT_F + 0.35:                        # cut to black, then fade up on the dark fridge
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, 1 - seg(t, SHOT_F, SHOT_F + 0.35)); c.fill()
    if DOOR[1] + 0.35 <= t < SHOT_F:
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, ease(seg(t, DOOR[1] + 0.35, SHOT_F))); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.18); c.fill()
    if t < T_TITLE + 0.4:
        iris(c, W / 2, H / 2, lerp(0, 1400, ease(seg(t, T_TITLE, T_TITLE + 0.4))))
    if t >= END_T - 0.45:
        iris(c, W / 2 + (DI_X + 40 - cx) * Z, H / 2 + (TOP - 230 - cy) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.45, END_T))))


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
