"""FRIDGE KINGDOM — Episode 36: "Wilt's Warning". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open; the title shows as a banner across the top for the first 2.3s).

Straight on from Ep 35: the treaty party is in full swing on the top shelf (door shut, dim). A floppy lettuce top slaps
onto the shelf edge in front of the dancers and Wilt hauls itself up from the crisper drawer, panting. It waves its
floppy top (psst!): nobody notices. Squeak bounces on its head (BOING BOING). Dill's dancing sword bonks it. Confetti in
its face. So Wilt takes a huge breath and SIIIIGHS: the bunting flaps, the confetti blows away and the music stops with
a record scratch. Everyone stares. Wilt mimes: scrub-scrub on the shelf (bubbles), then holds up a lettuce scrap with
its drawing: the Hand with a giant sponge and a trash bag full of fridge food. GASP. Dill laughs it off and shows off
his new icicle crown; Grandma Gherkin BONKs him with her cane. Then the Duck's one motion: halfway down the ice slide,
in its party hat, it slowly turns its head toward the door. Everyone turns to look. THMP. THMP. THMP. The door opens
(light, choir), and the Hand comes in wearing a huge yellow rubber glove, holding a dripping sponge... and the sponge
opens two big eyes and grins. DUN DUN.

The Duck: perched halfway down the ice slide, party hat on. Its one motion: turning its head toward the door.
New: `glove` (the Hand in a yellow rubber glove), `sudsy` (the living sponge), `scrap` (Wilt's lettuce-scrap drawing).
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep9 import crumb_bitten
from ep10 import VENT_X
from ep11 import wilt11, sline, glow_at, SCR
from ep12 import word, hop
from ep14 import clean_duck
from ep16 import keyed
from ep22 import squeak_duck
import ep27
import ep30
import ep35
from ep35 import (ice_slide, party_hat, icicle_crown_up, draw_chip, draw_peep, party_bunting, fridge_front, bez,
                  bez_ang, confetti)
from ep33 import fridge_set, draw_gran_at

DUR = 40.0
END_T = 38.5
T_BANNER = 2.3
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
GLOVE = hexc("#F783AC")
GLOVE_D = hexc("#D6336C")
SPONGE = hexc("#FFE066")
SPONGE_D = hexc("#FAB005")
SCRUB = hexc("#2F9E44")
SCRUB_D = hexc("#1F7A33")
LETTUCE = hexc("#4F7A1F")

# ---------------- places (top shelf) ----------------
PEEP_X = 545                       # Squeak rides on Peep's head
CHIP_X = 715
WILT_X = 905
DI_X = 1115
GR_X = 1240
CR_X = 1365
DUCK_P = 0.42                      # where on the ice slide the Duck sits
DUCK_S = 0.72
SQ_HEAD = 192                      # Squeak's feet above Peep's

# ---------------- timeline ----------------
BEAT = 0.5
T_SLAP = 0.45                      # floppy top slaps onto the shelf
T_HAUL = (1.25, 2.05)              # Wilt hauls itself up
T_PANT = (2.05, 3.0)
T_PSST = (3.1, 3.9)                # waves: psst! psst!
T_SQ = (4.4, 4.9)                  # Squeak hops onto Wilt's head
T_BOING = (4.9, 5.7)               # boing boing
T_SQ_BACK = (5.7, 6.2)
T_BONK_D = 6.9                     # Dill's dancing sword bonks Wilt
T_CONF = 7.8                       # confetti in the face
T_INHALE = (8.6, 9.5)
T_SIGH = 9.55
T_STOP = 9.8                       # record scratch: everyone stares
T_SCRUB = (10.8, 12.9)             # mime: scrub scrub
T_CARD = (13.1, 13.6)              # the lettuce scrap comes up
T_GASP = 14.5
T_CARD_DOWN = 16.6
T_LAUGH = (17.0, 18.9)             # Dill: HA HA HA
T_WIND = (18.9, 19.45)             # Grandma winds up
T_BONK = 19.5
T_DUCK = (21.9, 23.1)              # the Duck's one motion: it turns its head toward the door
T_LOOK = 23.6                      # everyone turns to look
STEPS = (24.9, 25.6, 26.3)         # THMP THMP THMP
T_OPEN = (27.0, 27.5)              # door opens: light + choir
T_HAND = (27.7, 29.4)              # the glove comes in from the right with the sponge
T_SQUEAK_G = 30.3                  # rubber glove squeak
T_EYES = 32.2                      # the sponge's eyes snap open
T_GRIN = 33.0
T_GIGGLE = 33.8
T_DOWN = 35.0                      # it looks down at them
DUNS = (36.6, 37.1)


# ======================================================================
#   party timing (ep35's dance helpers, retimed)
# ======================================================================
ep35.SHOT_D = -0.25
ep35.T_STOP = T_STOP
ep35.T_RESUME = 999.0
ep35.SHOT_E = 999.0
frozen = ep35.frozen
dance_hop = ep35.dance_hop
dance_sway = ep35.dance_sway
beat_ph = ep35.beat_ph


def light_k(t):
    return ease(seg(t, *T_OPEN))


# ======================================================================
#   banner (variant B)
# ======================================================================
def banner(c, t):
    if t >= T_BANNER:
        return
    from ep1 import crown
    c.save(); c.translate(0, -260 * ease(seg(t, 2.0, T_BANNER)))
    rrect(c, 40, 34, W - 80, 176, 40); c.set_source_rgba(*hexc("#1C2541"), 0.88); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    text(c, "FRIDGE KINGDOM", W / 2 + 30, 112, 66, GOLD, olw=10)
    crown(c, 150, 120, 0.7, -0.2)
    text(c, "Ep. 36:  Wilt's Warning", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ======================================================================
#   new assets
# ======================================================================
def scrap(c, x, y, k, t):
    """Wilt's lettuce scrap with its scratched drawing (the Hand + sponge + trash bag), centre (x, y), unrolled k."""
    if k <= 0.02:
        return
    c.save(); c.translate(x, y); c.rotate(0.05 * math.sin(t * 3)); c.scale(1.3 * S(k), 1.3)
    # wavy leaf edge
    c.move_to(-170, -140)
    for i in range(9):
        c.line_to(-170 + i * 42.5 + 21, -150 + (8 if i % 2 else -4))
    c.line_to(170, -140)
    for i in range(7):
        c.line_to(176 + (6 if i % 2 else -4), -140 + (i + 1) * 40)
    c.line_to(170, 140)
    for i in range(9):
        c.line_to(170 - i * 42.5 - 21, 148 + (6 if i % 2 else -4))
    c.line_to(-170, 140)
    for i in range(7):
        c.line_to(-176 + (6 if i % 2 else -4), 140 - (i + 1) * 40)
    c.close_path()
    c.set_source_rgb(*LETTUCE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.set_source_rgba(*hexc("#74B816"), 0.6); c.set_line_width(5)
    c.move_to(-160, 0); c.curve_to(-60, -8, 60, 8, 160, 0); c.stroke()
    # Wilt's scratched pictogram: the Hand + sponge (left), a trash bag with a crowned pickle and toast (right)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)

    def st(w=9, a=0.95):
        c.set_source_rgba(*SCR, a); c.set_line_width(w); c.stroke()
    # hand: wrist from the top edge, palm, four fingers down, thumb
    c.move_to(-120, -135); c.line_to(-122, -75); c.move_to(-50, -135); c.line_to(-48, -75); st()
    rrect(c, -135, -80, 100, 60, 22); st()
    for fx in (-128, -104, -80, -56):
        c.move_to(fx + 8, -22); c.line_to(fx + 8, 8); st(10)
    c.move_to(-36, -60); c.curve_to(-14, -52, -10, -30, -22, -14); st()
    # sponge held in the fingers
    rrect(c, -160, 10, 140, 62, 10); st()
    c.move_to(-160, 28); c.line_to(-20, 28); st(6, 0.8)
    for px, py in ((-130, 50), (-95, 46), (-60, 54), (-40, 44)):
        c.arc(px, py, 5, 0, 2 * math.pi); st(5, 0.8)
    for bx, by, r in ((-10, -10, 9), (8, 20, 13), (-170, -30, 10), (10, -50, 7)):
        c.arc(bx, by, r, 0, 2 * math.pi); st(5, 0.8)
    # arrow: into the bag
    c.move_to(-10, 70); c.curve_to(20, 95, 40, 95, 52, 70); st(6, 0.8)
    c.move_to(40, 68); c.line_to(54, 66); c.line_to(54, 82); st(6, 0.8)
    # trash bag with a tie
    c.move_to(55, 10); c.curve_to(20, 60, 30, 128, 100, 130); c.curve_to(170, 128, 175, 60, 145, 10)
    c.curve_to(125, 0, 110, 8, 104, -4); c.line_to(96, -4); c.curve_to(90, 8, 75, 0, 55, 10); st()
    c.move_to(96, -4); c.line_to(80, -22); c.move_to(104, -4); c.line_to(120, -22); st(7)
    # a crowned pickle and a slice of toast poking out of the bag
    c.save(); c.translate(70, -40); c.rotate(-0.3)
    c.save(); c.scale(16, 34); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); st(8)
    c.move_to(-12, -36); c.line_to(-14, -56); c.line_to(-5, -46); c.line_to(0, -60); c.line_to(5, -46); c.line_to(14, -56); c.line_to(12, -36); st(6)
    c.restore()
    c.save(); c.translate(135, -36); c.rotate(0.25)
    c.move_to(-24, 30); c.line_to(-24, -10); c.curve_to(-34, -40, 34, -40, 24, -10); c.line_to(24, 30); st(8)
    c.restore()
    c.restore()


def glove(c, x, tip_y, grip=0.0, sq=0.0):
    """The Hand in a big yellow rubber glove (same shape as ep1.hand, fingers point toward +y), with a rolled cuff."""
    c.save(); c.translate(x, tip_y)

    def shape(fill, lw):
        rrect(c, -116, -1400, 232, 1180, 72); fill();
        rrect(c, -150, -300, 300, 220, 90); fill()
        for i, fx in enumerate((-120, -60, 0, 60)):
            ln = lerp(170, 90, grip) + (8 * math.sin(sq * 6 + i) if sq else 0)
            rrect(c, fx - 4, -110, 56, ln, 28); fill()
        rrect(c, 120, -260, 60, lerp(170, 110, grip), 30); fill()

    def ink():
        c.set_source_rgb(*INK); c.set_line_width(14); c.stroke_preserve(); c.fill()

    def body():
        c.set_source_rgb(*GLOVE); c.fill()
    shape(ink, 14)
    shape(body, 0)
    # shine along the fingers
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for fx in (-104, -44, 16, 76):
        c.move_to(fx + 8, -80); c.line_to(fx + 8, -80 + lerp(110, 40, grip)); c.stroke()
    c.move_to(-90, -280); c.line_to(-90, -420); c.stroke()
    # finger creases
    c.set_source_rgba(*GLOVE_D, 0.9); c.set_line_width(5)
    for fx in (-120, -60, 0, 60):
        c.move_to(fx + 4, -60); c.curve_to(fx + 18, -54, fx + 34, -54, fx + 48, -60); c.stroke()
    # rolled cuff
    rrect(c, -138, -560, 276, 100, 40); c.set_source_rgb(*GLOVE_D); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(8); c.move_to(-110, -530); c.line_to(110, -530); c.stroke()
    c.restore()


def sudsy(c, x, y, s=1.0, eyes=0.0, grin=0.0, look=(0, 0), sq=1.0, t=0.0, blink=False):
    """Sudsy, the living kitchen sponge: yellow sponge + green scrubby top, big lashed eyes, toothy grin.
    (x, y) = centre. eyes 0..1 opens them; grin 0..1 turns the line into a big toothy grin."""
    c.save(); c.translate(x, y); c.scale(S(s / S(sq) ** 0.5), S(s * sq))
    # sponge body
    rrect(c, -180, -70, 360, 190, 40); c.set_source_rgb(*SPONGE); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    rrect(c, -174, 70, 348, 46, 26); c.set_source_rgba(*SPONGE_D, 0.75); c.fill()
    rnd = random.Random(5)
    for _ in range(26):
        px, py = rnd.uniform(-160, 160), rnd.uniform(-50, 100)
        if abs(px) < 120 and -40 < py < 80:
            continue
        r = rnd.uniform(5, 11)
        ellipse(c, px, py, r, r * 0.8, SPONGE_D, stroke=False)
    # green scrubby top with a jagged buzz-cut edge
    c.move_to(-176, -60)
    for i in range(19):
        xx = -176 + i * (352 / 18)
        c.line_to(xx, -128 - (12 if i % 2 else 0) - 4 * math.sin(i * 1.7 + t * 2))
    c.line_to(176, -60); c.curve_to(176, -40, -176, -40, -176, -60); c.close_path()
    c.set_source_rgb(*SCRUB); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*SCRUB_D, 0.8); c.set_line_width(3)
    for i in range(22):
        xx = -160 + i * 15
        c.move_to(xx, -60); c.line_to(xx + 9, -110 + (i % 3) * 8); c.stroke()
    # cheeks
    for ex in (-120, 120):
        c.save(); c.translate(ex, 46); c.scale(26, 14); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 0.5, 0.55, 0.55 * max(eyes, grin)); c.fill()
    # eyes
    lx, ly = look
    for ex in (-70, 70):
        if eyes < 0.08 or blink:
            c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(ex - 34, -4); c.curve_to(ex - 12, 8, ex + 12, 8, ex + 34, -4); c.stroke()
            continue
        ey = -6
        ellipse(c, ex, ey, 44, 48 * eyes, WHITE, lw=6)
        c.save(); c.translate(ex, ey); c.scale(44, max(1, 48 * eyes)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.save(); c.clip()
        ellipse(c, ex + lx * 16, ey + ly * 18 + 4, 20, 22, INK, stroke=False)
        ellipse(c, ex + lx * 16 + 8, ey + ly * 18 - 6, 7, 7, WHITE, stroke=False)
        c.restore()
        # three lashes
        c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        side = 1 if ex > 0 else -1
        for j, a in enumerate((-0.5, -0.1, 0.3)):
            ax = ex + side * 30 * math.cos(1.3 + a) * 0 + side * (12 + 14 * j)
            ay = ey - 46 * eyes + 6 * j
            c.move_to(ax, ay); c.line_to(ax + side * 12, ay - 16 * eyes); c.stroke()
    # mouth
    c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if grin < 0.05:
        c.move_to(-30, 66); c.curve_to(-10, 74, 10, 74, 30, 66); c.stroke()
    else:
        wdt = 40 + 60 * grin
        c.move_to(-wdt, 52); c.curve_to(-wdt * 0.6, 52 + 60 * grin, wdt * 0.6, 52 + 60 * grin, wdt, 52)
        c.curve_to(wdt * 0.5, 60, -wdt * 0.5, 60, -wdt, 52); c.close_path()
        c.set_source_rgb(*hexc("#C92A2A")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        # teeth with a gap
        c.save(); c.clip_preserve() if False else None
        for tx in (-wdt * 0.55, -wdt * 0.2, wdt * 0.35):
            rrect(c, tx - 13, 56, 26, 18 * grin, 4); c.set_source_rgb(*WHITE); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        c.restore()
    c.restore()


def suds_drips(c, t, x0, x1, y):
    for j in range(6):
        q = ((t * 0.9) + j / 6) % 1
        xx = lerp(x0, x1, (j * 0.37) % 1)
        yy = y + 420 * q * q
        c.save(); c.translate(xx, yy)
        c.move_to(0, -16); c.curve_to(12, -2, 14, 12, 0, 16); c.curve_to(-14, 12, -12, -2, 0, -16); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - q)); c.fill_preserve(); c.set_source_rgba(*INK, 0.8 * (1 - q)); c.set_line_width(3); c.stroke()
        c.restore()


def bubbles(c, t, x, y, n=8, spread=160, t0=0.0, rise=260, rate=0.6):
    for j in range(n):
        q = ((t - t0) * rate + j / n) % 1
        rnd = random.Random(j * 13 + 7)
        bx = x + rnd.uniform(-spread, spread) + 18 * math.sin(t * 2 + j)
        by = y - rise * q
        r = rnd.uniform(10, 26) * (0.6 + 0.4 * q)
        a = 1 - q
        c.save(); c.translate(bx, by); c.arc(0, 0, r, 0, 2 * math.pi)
        c.set_source_rgba(0.9, 0.97, 1.0, 0.35 * a); c.fill_preserve()
        c.set_source_rgba(*INK, 0.7 * a); c.set_line_width(3); c.stroke()
        c.arc(-r * 0.35, -r * 0.35, r * 0.25, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9 * a); c.fill()
        c.restore()


# ======================================================================
#   states
# ======================================================================
def wilt_state(t):
    """-> x, y, ang, kw (look/mood/blush/shake), sq"""
    kw = dict(look=(-1, -0.4), mood="sad")
    sq = 1.0
    if t < T_HAUL[0]:
        y = lerp(TOP + 330, TOP + 210, ease_out(seg(t, 0.0, T_SLAP)))
        ang = lerp(-1.2, 0.25, ease_out(seg(t, 0.15, T_SLAP))) if t < T_SLAP + 0.1 else 0.25
        return WILT_X, y, ang, dict(kw, mood="shock" if t > T_SLAP else "sad", look=(0, -1)), 1.0
    if t < T_HAUL[1]:
        p = seg(t, *T_HAUL)
        x, y = hop((WILT_X, TOP + 210), (WILT_X, TOP), ease(p), 120)
        return x, y, lerp(0.25, -0.5, math.sin(math.pi * p)), dict(kw, mood="shock", look=(0, -1)), 1.0 + 0.1 * math.sin(math.pi * p)
    if t < T_PANT[1]:
        sq = 1 + 0.06 * math.sin((t - T_PANT[0]) * 18)
        return WILT_X, TOP, 0.9, dict(kw, look=(-1, 0.3)), sq
    if t < T_SQ[0]:
        ph = (t - T_PSST[0]) * 9
        ang = -1.6 + 0.6 * math.sin(ph) if t >= T_PSST[0] else 0.9
        return WILT_X, TOP, ang, dict(look=(1, -0.2), mood="shock" if t > T_PSST[0] else "sad"), 1.0
    if t < T_SQ_BACK[0]:
        if t >= T_BOING[0]:
            q = ((t - T_BOING[0]) / 0.4) % 1
            sq = 1 - 0.16 * math.sin(math.pi * q)
        return WILT_X, TOP, 1.1, dict(look=(0, -1), mood="shock" if t >= T_BOING[0] else "sad"), sq
    if t < T_BONK_D:
        return WILT_X, TOP, -1.2 + 0.3 * math.sin(t * 8), dict(look=(1, -0.3), mood="shock"), 1.0
    if t < T_CONF:
        q = seg(t, T_BONK_D, T_BONK_D + 0.35)
        return WILT_X, TOP, lerp(-1.2, 1.2, ease_out(q)), dict(look=(0, 0), mood="sad", shake=4 if q < 1 else 0), 1 - 0.12 * math.sin(math.pi * q)
    if t < T_INHALE[0]:
        return WILT_X, TOP, 1.3, dict(look=(0, 0.6), mood="sad"), 1.0
    if t < T_SIGH:
        p = ease(seg(t, *T_INHALE))
        return WILT_X, TOP, lerp(1.3, -1.4, p), dict(look=(0, -1), mood="shock"), 1 + 0.14 * p
    if t < T_SCRUB[0]:
        q = seg(t, T_SIGH, T_SIGH + 0.6)
        return WILT_X, TOP, lerp(-1.4, 0.6, ease_out(q)), dict(look=(-1, 0), mood="sad"), lerp(0.84, 1.0, ease_out(q))
    if t < T_CARD[0]:
        ang = 1.05 + 0.3 * math.sin((t - T_SCRUB[0]) * 14)
        return WILT_X, TOP, ang, dict(look=(1, 0.6), mood="sad"), 1 + 0.03 * math.sin((t - T_SCRUB[0]) * 28)
    if t < T_CARD_DOWN + 0.4:
        p = ease_out(seg(t, *T_CARD))
        ang = lerp(1.0, -1.25, p)
        if t >= T_CARD_DOWN:
            ang = lerp(-1.25, 0.6, ease(seg(t, T_CARD_DOWN, T_CARD_DOWN + 0.4)))
        return WILT_X, TOP, ang, dict(look=(-1, -0.2), mood="sad"), 1.0
    if t < T_BONK:
        return WILT_X, TOP, 0.6, dict(look=(1, -0.3), mood="sad"), 1.0
    if t < T_LOOK:
        return WILT_X, TOP, 0.6, dict(look=(1, -0.4), mood="sad", blush=0.0), 1.0
    if t < STEPS[0]:
        return WILT_X, TOP, 0.6, dict(look=(1, 0), mood="shock"), 1.0
    if t < T_HAND[1] + 0.6:
        return WILT_X, TOP, -1.0 + 0.2 * math.sin(t * 30), dict(look=(1, -0.6), mood="shock", shake=3), 1.0
    return WILT_X, TOP, -1.0, dict(look=(1, -1), mood="shock", shake=2), 1.0


def scrap_pos(t):
    x, y, ang, kw, sq = wilt_state(t)
    ox, oy = x - 10, y - 226 * sq
    tx, ty = ox + 170 * math.cos(ang), oy + 170 * math.sin(ang)
    return tx + 20, ty - 150


def squeak_state(t):
    """-> x, y, kw (Squeak rides on Peep's head except when it bounces on Wilt)"""
    _, ph_ = peep_kw(t)
    home = (PEEP_X, TOP - ph_ - SQ_HEAD)
    base = dict(eyes="open", look=(-1, 0), beak=0.0, rot=0.0)
    if t < T_SQ[0]:
        i, ph = beat_ph(t, 1)
        return home[0], home[1], dict(base, beak=0.6 if ph < 0.3 else 0.0, rot=0.18 * dance_sway(t, 1))
    wx, wy, ang, wkw, wsq = wilt_state(t)
    head = (WILT_X - 5, TOP - 236)
    if t < T_SQ[1]:
        p = seg(t, *T_SQ)
        x, y = hop(home, head, p, 200)
        return x, y, dict(base, eyes="wide", look=(1, 0), rot=0.6 * p)
    if t < T_SQ_BACK[0]:
        q = ((t - T_BOING[0]) / 0.4) % 1 if t >= T_BOING[0] else 0
        return head[0], head[1] + 26 * (1 - wsq) / 0.16 - 120 * math.sin(math.pi * q) * (t >= T_BOING[0]) + 10, \
            dict(base, eyes="wink" if q > 0.5 else "open", look=(0, 1), beak=0.7 if q < 0.3 else 0.0)
    if t < T_SQ_BACK[1]:
        p = seg(t, *T_SQ_BACK)
        x, y = hop(head, home, p, 160)
        return x, y, dict(base, eyes="open", look=(-1, 0), rot=-0.5 * math.sin(math.pi * p))
    if not frozen(t):
        i, ph = beat_ph(t, 1)
        return home[0], home[1], dict(base, beak=0.6 if ph < 0.3 else 0.0, rot=0.18 * dance_sway(t, 1))
    kw = dict(eyes="wide", look=(1, 0))
    if t >= T_DUCK[1] - 0.3 and t < T_LOOK:
        kw.update(look=(-1, -0.3))
    if t >= STEPS[0]:
        kw.update(eyes="wide", look=(1, -0.3))
    return home[0], home[1], kw


def peep_kw(t):
    if not frozen(t):
        i, ph = beat_ph(t, 1)
        return dict(mood="proud", wings="flap" if i % 2 == 0 and i >= 0 else "salute", look=(-1, -0.2)), dance_hop(t, 1.0, 1)
    kw = dict(mood="shock", wings="down", look=(1, 0))
    if T_SCRUB[0] <= t < T_GASP:
        kw.update(mood="happy", look=(1, 0))
    if t >= T_GASP:
        kw.update(mood="shock", wings="hug")
    if T_DUCK[1] - 0.3 <= t < T_LOOK:
        kw.update(look=(-0.6, -0.6))
    if t >= T_LOOK:
        kw.update(look=(1, -0.2))
    if t >= STEPS[0]:
        kw.update(mood="shock", wings="flap", look=(1, -0.6))
    return kw, 0.0


def chip_kw(t):
    if not frozen(t):
        i, ph = beat_ph(t, 0)
        up = i % 2 == 0 and i >= 0
        return dict(mood="giggle", arms="up" if up else "out", melt=0.12, look=(-0.3, 0)), dance_hop(t, 0.8, 0)
    kw = dict(mood="eep", arms="down", melt=0.12, look=(1, 0))
    if t >= T_GASP:
        kw.update(mood="scared", arms="cover")
    if T_LAUGH[0] <= t < T_DUCK[0]:
        kw.update(mood="shy", arms="down", look=(1, -0.3))
    if T_DUCK[1] - 0.3 <= t < T_LOOK:
        kw.update(look=(-1, -0.5))
    if t >= T_LOOK:
        kw.update(look=(1, -0.2), mood="eep")
    if t >= STEPS[0]:
        kw.update(mood="scared", arms="cover", look=(1, -0.5), shiver=1.0)
    return kw, 0.0


def dill_state(t):
    """-> x, y, kw, sq"""
    if not frozen(t):
        di, _ = beat_ph(t, 0)
        kw = dict(crown_on=False, mood="proud", look=(-1 if di % 2 else 1, 0), arm="up" if di % 2 == 0 else "down",
                  rot=0.08 * dance_sway(t, 0))
        if T_BONK_D - 0.3 <= t < T_BONK_D + 0.5:
            kw.update(arm="up", look=(-1, 0), rot=-0.2 * math.sin(math.pi * seg(t, T_BONK_D - 0.3, T_BONK_D + 0.5)))
        return DI_X, TOP - dance_hop(t, 0.8, 0), kw, 1.0
    kw = dict(crown_on=False, mood="shocked", look=(-1, 0), arm="down")
    sq = 1.0
    if T_GASP <= t < T_LAUGH[0]:
        kw.update(mood="shocked", look=(-1, -0.6))
    if T_LAUGH[0] <= t < T_BONK:
        sh = math.sin((t - T_LAUGH[0]) * 26)
        kw.update(mood="smug", look=(-1, -0.2), arm="up", rot=0.07 * sh)
        sq = 1 + 0.04 * sh
    if T_BONK <= t < T_BONK + 1.6:
        q = seg(t, T_BONK, T_BONK + 0.45)
        sq = 1 - 0.18 * math.sin(math.pi * q)
        kw.update(mood="sad", look=(1, -0.6), arm="down")
    if T_BONK + 1.6 <= t:
        kw.update(mood="sad", look=(-1, 0), arm="down")
    if T_DUCK[1] - 0.3 <= t < T_LOOK:
        kw.update(look=(-1, -0.6))
    if t >= T_LOOK:
        kw.update(mood="shocked", look=(1, 0))
    if t >= STEPS[0]:
        kw.update(mood="shocked", look=(1, -1), arm="up")
    y = TOP
    if t >= STEPS[0]:
        for s0 in STEPS:
            if s0 <= t < s0 + 0.3:
                y = TOP - 40 * math.sin(math.pi * seg(t, s0, s0 + 0.3))
    return DI_X, y, kw, sq


def gran_state(t):
    """-> x, y, kw"""
    kw = dict(age=1.0, cane="down", look=(-1, 0), mood="happy", frosty=1.0)
    y = TOP
    if not frozen(t):
        kw.update(cane="drum" if beat_ph(t)[0] % 2 else "down", look=(-1, -0.3))
        return GR_X, TOP - dance_hop(t, 0.4, 0), kw
    kw.update(mood="shock", look=(-1, 0))
    if T_SCRUB[0] <= t < T_GASP:
        kw.update(mood="stern")
    if T_LAUGH[0] <= t < T_WIND[0]:
        kw.update(mood="stern", look=(-1, -0.4))
    if T_WIND[0] <= t < T_BONK + 0.5:
        p = seg(t, T_WIND[0], T_BONK)
        ang = lerp(0.3, -1.3, ease(p)) if t < T_BONK else lerp(-1.3, -1.0, seg(t, T_BONK, T_BONK + 0.5))
        kw.update(cane="aim", cane_ang=ang, mood="stern", look=(-1, -0.6))
        y = TOP - 30 * math.sin(math.pi * seg(t, T_WIND[0], T_BONK + 0.2))
    if T_BONK + 0.5 <= t < T_LOOK:
        kw.update(cane="down", mood="stern", look=(-1, -0.2))
    if T_DUCK[1] - 0.3 <= t < T_LOOK:
        kw.update(look=(-1, -0.6))
    if t >= T_LOOK:
        kw.update(mood="shock", look=(1, -0.2))
    if t >= STEPS[0]:
        kw.update(cane="up", look=(1, -0.8))
    return GR_X, y, kw


def crumb_state(t):
    if not frozen(t):
        di, _ = beat_ph(t, 0)
        return CR_X, TOP - dance_hop(t, 0.9, 0), dict(mood="happy", look=(-1, 0), arm="wave" if di % 2 else "wave_l",
                                                       rot=0.08 * dance_sway(t, 0))
    kw = dict(mood="worried", look=(-1, 0), arm="down")
    if t >= T_GASP:
        kw.update(mood="scared")
    if T_LAUGH[0] <= t < T_LOOK:
        kw.update(mood="worried", look=(-1, -0.3))
    if T_DUCK[1] - 0.3 <= t < T_LOOK:
        kw.update(look=(-1, -0.6))
    if t >= T_LOOK:
        kw.update(mood="worried", look=(1, 0))
    if t >= STEPS[0]:
        kw.update(mood="scared", look=(1, -0.8), arm="wave_l", shake=4.0)
    return CR_X, TOP, kw


def duck_pos():
    x, y = bez(DUCK_P)
    return x + 6, y - 18


def draw_duck(c, t):
    x, y = duck_pos()
    p = ease(seg(t, *T_DUCK))
    tilt = 0.32 * p
    gaze = lerp(-0.4, 1.0, p)
    rot = bez_ang(DUCK_P) * 0.0
    c.save(); c.translate(x, y); c.rotate(-0.25); c.translate(-x, -y)
    clean_duck(c, x, y, tilt=tilt, gaze=gaze, s=DUCK_S, frosty=1.0)
    party_hat(c, x, y, DUCK_S, tilt)
    c.restore()


def pickle_line(c, t):
    xs = (180, 237, 294, 351, 408)
    for j, x in enumerate(xs):
        k = ep30.PYR_K[j]
        i, ph = beat_ph(t, 0)
        hop_ = dance_hop(t, 1.0, 0)
        arms = "up" if (i + j) % 2 == 0 else "march"
        look = (1 if i % 2 else -1, -0.3)
        rot = 0.12 * dance_sway(t, 0)
        mood = "calm"
        if frozen(t):
            arms, look, rot, hop_, mood = "down", (1, 0), 0.0, 0.0, "shock"
            if T_DUCK[1] - 0.3 <= t < T_LOOK:
                look = (-1, -0.6)
            if t >= STEPS[0]:
                arms = "up"
                hop_ = 10 * abs(math.sin(t * 20 + j))
        c.save(); c.translate(x, TOP - hop_); c.scale(ep30.PK, ep30.PK)
        pickle_kid(c, 0, 0, k, look=look, arms=arms, mood=mood, rot=rot, step=ph if not frozen(t) else 0)
        c.restore()


# ======================================================================
#   the scene
# ======================================================================
def bunting(c, t):
    if T_SIGH <= t < T_SIGH + 1.2:      # flapping hard in the sigh
        q = seg(t, T_SIGH, T_SIGH + 1.2)
        c.save(); c.translate(0, 0)
        m = cairo.Matrix(1, 0, -0.25 * math.sin(math.pi * q) * (1 + 0.3 * math.sin(t * 40)), 1, 0, 0)
        c.translate(WILT_X, 200); c.transform(m); c.translate(-WILT_X, -200)
        party_bunting(c, t)
        c.restore()
    else:
        party_bunting(c, t)


def scene(c, t):
    fridge_set(c, t)
    ice_slide(c, 1.0)
    fridge_front(c, t)
    bunting(c, t)
    draw_duck(c, t)
    pickle_line(c, t)
    # Squeak (behind Wilt unless on its head)
    sx, sy, skw = squeak_state(t)
    on_head = T_SQ[0] + 0.25 <= t < T_SQ_BACK[0] + 0.2
    pkw, ph = peep_kw(t)
    draw_peep(c, t, PEEP_X, TOP - ph, **pkw)
    if not on_head:
        squeak_duck(c, sx, sy, ep35.SQ_S, t=t, **skw)
    ckw, ch = chip_kw(t)
    draw_chip(c, t, CHIP_X, TOP - ch, ckw, 1.0, 0.0)
    # Dill + his icicle crown
    dx, dy, dkw, dsq = dill_state(t)
    dill(c, dx, dy, sq=dsq, **dkw)
    rot = dkw.get("rot", 0.0)
    cr_y = dy - 268 * dsq
    wob = 0.25 * math.sin((t - T_BONK) * 30) * (1 - seg(t, T_BONK, T_BONK + 0.8)) if T_BONK <= t < T_BONK + 0.8 else 0.0
    icicle_crown_up(c, dx + 4 + 70 * rot, cr_y, 0.36, 0.08 + rot + wob,
                    shine=math.sin(math.pi * seg(t, T_LAUGH[0] + 0.7, T_LAUGH[0] + 1.5)) if T_LAUGH[0] + 0.7 <= t < T_LAUGH[0] + 1.5 else 0.0)
    gx, gy, gkw = gran_state(t)
    c.save(); c.translate(gx, gy); c.scale(1.35, 1.35); c.translate(-gx, -gy)
    draw_gran_at(c, gx, gy, gkw)
    c.restore()
    rx, ry, rkw = crumb_state(t)
    crumb_bitten(c, rx, ry, 1.0, **rkw)
    # Wilt, in front (clipped behind the shelf edge while climbing up)
    wx, wy, ang, wkw, wsq = wilt_state(t)
    c.save()
    if wy > TOP + 1:
        c.rectangle(-900, -900, 4000, TOP + 8 + 900); c.clip()
    wilt11(c, wx, wy, ang, wkw["look"], mood=wkw["mood"], sq=wsq, shake=wkw.get("shake", 0.0), blush=wkw.get("blush", 0.0))
    c.restore()
    if on_head:
        squeak_duck(c, sx, sy, ep35.SQ_S, t=t, **skw)
    # the lettuce scrap
    if T_CARD[0] <= t < T_CARD_DOWN + 0.3:
        k = ease_out(seg(t, T_CARD[0] + 0.15, T_CARD[1])) * (1 - ease(seg(t, T_CARD_DOWN, T_CARD_DOWN + 0.3)))
        px, py = scrap_pos(t)
        scrap(c, px, py, k, t)
    effects(c, t)
    # light: dim fridge, then the door opens
    lk = light_k(t)
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, 0.14 * (1 - lk)); c.fill()
    if lk > 0:
        c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(1.0, 0.95, 0.8, 0.2 * lk); c.fill()
        for j in range(6):
            x = 1500 - 330 * j
            c.move_to(x, -300); c.line_to(x + 140, -300); c.line_to(x - 400, H + 400); c.line_to(x - 620, H + 400); c.close_path()
            c.set_source_rgba(1, 0.98, 0.85, 0.12 * lk); c.fill()
    if not frozen(t):
        confetti(c, t, 0.0, 150, 1300, -100, 50)
    draw_hand(c, t)
    words(c, t)


def hand_state(t):
    """-> tip x, tip y (world), grip"""
    if t < T_HAND[0]:
        return None
    p = ease_out(seg(t, *T_HAND))
    x = lerp(2300, 1180, p) + 10 * math.sin((t - T_HAND[1]) * 2.0) * (t > T_HAND[1])
    y = 275 + 8 * math.sin((t - T_HAND[0]) * 2.6)
    return x, y, 0.35


def sponge_pos(t):
    s = hand_state(t)
    x, y, _ = s
    return x - 175, y + 4


def draw_hand(c, t):
    s = hand_state(t)
    if s is None:
        return
    x, y, grip = s
    sx, sy = sponge_pos(t)
    suds_drips(c, t, sx - 150, sx + 150, sy + 110)
    eyes = ease_out(seg(t, T_EYES, T_EYES + 0.25))
    blink = T_GIGGLE + 1.4 <= t < T_GIGGLE + 1.55
    grin = back_out(seg(t, T_GRIN, T_GRIN + 0.35))
    look = (0, 0)
    if t >= T_EYES + 0.5:
        look = (-0.6, 0.2)
    if t >= T_DOWN:
        look = (-0.3, 1.0)
    sq = 1.0
    if T_GIGGLE <= t < T_GIGGLE + 0.9:
        sq = 1 + 0.06 * math.sin((t - T_GIGGLE) * 30)
    if t < T_EYES:
        sq = 1 + 0.03 * math.sin(t * 9)
    sudsy(c, sx, sy, 1.0, eyes=eyes, grin=grin, look=look, sq=sq, t=t, blink=blink)
    c.save(); c.translate(x, y); c.rotate(math.pi / 2)
    glove(c, 0, 0, grip, sq=t if T_SQUEAK_G <= t < T_SQUEAK_G + 0.5 else 0.0)
    c.restore()
    bubbles(c, t, sx, sy - 120, n=10, spread=200, rise=380, rate=0.45)
    if T_GIGGLE <= t < T_GIGGLE + 1.0:
        bubbles(c, t, sx, sy - 60, n=8, spread=120, t0=T_GIGGLE, rise=300, rate=1.3)


def effects(c, t):
    # slap dust
    if T_SLAP <= t < T_SLAP + 0.4:
        q = seg(t, T_SLAP, T_SLAP + 0.4)
        for j in range(6):
            a = math.pi + math.pi * j / 5
            ellipse(c, WILT_X + 120 + (40 + 90 * q) * math.cos(a), TOP - 10 + (20 + 40 * q) * math.sin(a), 12 * (1 - q) + 2, 12 * (1 - q) + 2, WHITE, stroke=False)
    # stars over Wilt after the sword bonk, over Dill after the cane bonk
    for t0, x, y in ((T_BONK_D, WILT_X - 10, TOP - 260), (T_BONK, DI_X, TOP - 330)):
        if t0 <= t < t0 + 1.2:
            q = seg(t, t0, t0 + 1.2)
            for j in range(3):
                a = t * 6 + j * 2.1
                star(c, x + 70 * math.cos(a), y + 22 * math.sin(a), 20 * (1 - 0.5 * q), a, GOLD)
    # the sigh: wind streaks blowing left
    if T_SIGH <= t < T_SIGH + 1.1:
        q = seg(t, T_SIGH, T_SIGH + 1.1)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(7):
            y = TOP - 380 + 60 * j
            x0 = WILT_X - 60 - 700 * q - 40 * (j % 3)
            c.set_source_rgba(1, 1, 1, 0.75 * (1 - q)); c.set_line_width(9)
            c.move_to(x0, y); c.curve_to(x0 - 120, y - 20, x0 - 220, y + 20, x0 - 330, y); c.stroke()
        # confetti blown away
        for j in range(30):
            rnd = random.Random(j * 3)
            x = rnd.uniform(200, 1250) - 1300 * q ** 1.3
            y = rnd.uniform(-50, TOP) + 60 * math.sin(j + t * 8)
            col = (hexc("#FF6B9A"), YEL, hexc("#74C0FC"), hexc("#69DB7C"))[j % 4]
            c.save(); c.translate(x, y); c.rotate(t * 9 + j); c.rectangle(-9, -5, 18, 10); c.set_source_rgb(*col); c.fill(); c.restore()
    # confetti stuck on Wilt's face
    if T_CONF <= t < T_SIGH:
        for j, (dx, dy, col) in enumerate(((-18, -150, hexc("#FF6B9A")), (20, -128, YEL), (-30, -110, hexc("#74C0FC")))):
            q = back_out(seg(t, T_CONF + 0.08 * j, T_CONF + 0.08 * j + 0.2))
            c.save(); c.translate(WILT_X + dx, TOP + dy); c.rotate(j * 0.7); c.scale(S(q), S(q))
            c.rectangle(-11, -6, 22, 12); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
            c.restore()
    # scrub bubbles
    if T_SCRUB[0] <= t < T_CARD[1] + 0.8:
        bubbles(c, t, WILT_X + 130, TOP - 30, n=9, spread=90, t0=T_SCRUB[0], rise=260, rate=0.8)
        if t < T_CARD[0]:
            for j in range(3):
                q = ((t - T_SCRUB[0]) * 1.5 + j / 3) % 1
                star(c, WILT_X + 60 + 80 * j, TOP - 20 - 20 * q, 16 * math.sin(math.pi * q), t * 5, WHITE)
    # sweat drops in the panic
    if t >= STEPS[0]:
        for x, y in ((WILT_X + 70, TOP - 230), (CR_X + 90, TOP - 250), (DI_X - 90, TOP - 250)):
            q = ((t - STEPS[0]) * 1.2) % 1
            c.save(); c.translate(x, y + 40 * q)
            c.move_to(0, -16); c.curve_to(12, -2, 14, 12, 0, 16); c.curve_to(-14, 12, -12, -2, 0, -16); c.close_path()
            c.set_source_rgba(0.6, 0.84, 1.0, 1 - 0.5 * q); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
            c.restore()


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("FLOP!", WILT_X + 40, TOP + 130, 90, WHITE, T_SLAP, 0.7, 0.06)
    w("huff", WILT_X - 120, TOP - 330, 60, WHITE, T_PANT[0], 0.45, -0.06)
    w("huff", WILT_X + 140, TOP - 360, 60, WHITE, T_PANT[0] + 0.45, 0.45, 0.06)
    w("psst!", WILT_X - 40, TOP - 470, 72, WHITE, T_PSST[0], 0.45, -0.05)
    w("PSST!", WILT_X + 60, TOP - 500, 84, WHITE, T_PSST[0] + 0.45, 0.5, 0.05)
    w("BOING!", WILT_X - 120, TOP - 520, 84, YEL, T_BOING[0], 0.45, -0.06)
    w("BOING!", WILT_X + 110, TOP - 560, 84, YEL, T_BOING[0] + 0.4, 0.45, 0.06)
    w("bonk", WILT_X + 40, TOP - 380, 76, WHITE, T_BONK_D, 0.6, 0.05)
    w("pfft.", WILT_X - 120, TOP - 300, 66, WHITE, T_CONF + 0.3, 0.6, -0.04)
    w("SIIIIIGH", WILT_X - 260, TOP - 440, 104, WHITE, T_SIGH, 1.0, -0.04)
    w("!!!", 640, TOP - 520, 120, RED, T_STOP + 0.1, 0.9)
    w("scrub", WILT_X - 200, TOP - 300, 62, ICY, T_SCRUB[0] + 0.1, 0.8, -0.06)
    w("scrub!", WILT_X - 150, TOP - 380, 62, ICY, T_SCRUB[0] + 0.9, 0.8, 0.06)
    w("GASP!", 700, TOP - 330, 110, WHITE, T_GASP, 0.8, -0.04)
    w("HA HA HA!", DI_X - 20, TOP - 470, 90, GOLD, T_LAUGH[0], 1.7, 0.05)
    w("BONK!", DI_X + 40, TOP - 430, 110, YEL, T_BONK, 0.8, -0.06)
    dx, dy = duck_pos()
    w("creeeak...", dx + 150, dy - 170, 56, WHITE, T_DUCK[0] + 0.2, 1.0, 0.05)
    w("...", 760, TOP - 470, 100, WHITE, T_LOOK + 0.3, 1.0)
    for k, s0 in enumerate(STEPS):
        w("THMP", (520, 860, 680)[k], (240, 300, 380)[k], 120 + 10 * k, WHITE, s0, 0.55, (-0.06, 0.05, -0.02)[k])
    w("AAAAH!", 640, 140, 90, GOLD, T_OPEN[0] + 0.1, 1.2, 0.03)
    if hand_state(t) is not None:
        sx, sy = sponge_pos(t)
        w("squeak squeak", sx + 260, sy - 230, 58, YEL, T_SQUEAK_G, 0.7, -0.05)
        w("blink!", sx - 210, sy - 200, 70, WHITE, T_EYES, 0.6, -0.06)
        w("hee hee!", sx - 30, sy - 250, 80, YEL, T_GIGGLE, 1.0, 0.05)


# ======================================================================
#   camera
# ======================================================================
def cam(t):
    dxp, dyp = duck_pos()
    sx, sy = 1005, 279
    WIDE = (955, 310, 1.05)
    keys = [(0.0, 950, 560, 1.5), (T_HAUL[0], 950, 560, 1.5), (T_PANT[1], 940, 470, 1.4),
            (T_PSST[1], *WIDE), (T_SQ[0], 800, 360, 1.15), (T_BOING[1], 850, 400, 1.3),
            (T_BONK_D + 0.3, 1000, 430, 1.35), (T_INHALE[0], 940, 470, 1.5), (T_SIGH, 900, 440, 1.35),
            (T_STOP + 0.3, *WIDE), (T_SCRUB[0], *WIDE), (T_SCRUB[0] + 0.5, 980, 480, 1.5),
            (T_CARD[0], 980, 460, 1.5), (T_CARD[1] + 0.4, 960, 300, 1.65), (T_GASP - 0.1, 960, 300, 1.65),
            (T_GASP + 0.3, *WIDE), (T_CARD_DOWN + 0.2, *WIDE), (T_LAUGH[0] + 0.3, 1170, 500, 1.6),
            (T_BONK + 0.8, 1170, 500, 1.6), (T_DUCK[0] - 0.2, dxp + 20, dyp - 70, 2.2), (T_DUCK[1] + 0.3, dxp + 30, dyp - 70, 2.25),
            (T_LOOK - 0.1, 930, 320, 1.0), (STEPS[2] + 0.4, 930, 320, 1.0), (T_HAND[0], 950, 320, 1.0),
            (T_HAND[1] + 0.3, 1000, 340, 1.05), (T_EYES - 0.3, sx, 400, 1.3), (T_GRIN + 0.3, sx, sy + 90, 1.7),
            (T_DOWN, sx, sy + 120, 1.6), (DUNS[0], sx, sy + 120, 1.75), (END_T, sx, sy + 100, 1.95)]
    cx, cy, z = keyed(keys, t)
    for t0, amp in ((T_SLAP, 6), (T_BONK, 8), (T_STOP, 6), (STEPS[0], 14), (STEPS[1], 16), (STEPS[2], 18), (DUNS[0], 6)):
        if t0 <= t < t0 + 0.3:
            q = amp * (1 - seg(t, t0, t0 + 0.3)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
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
    if T_STOP <= t < T_STOP + 0.6:
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.1, 0.2, 0.15 * (1 - seg(t, T_STOP, T_STOP + 0.6))); c.fill()
    if T_OPEN[0] <= t < T_OPEN[1] + 0.4:                 # white flash as the door opens
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 0.95, 0.6 * math.sin(math.pi * seg(t, T_OPEN[0], T_OPEN[1] + 0.4))); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.18); c.fill()
    if t >= END_T - 0.4:
        sx, sy = sponge_pos(t)
        iris(c, W / 2 + (sx - cx) * Z, H / 2 + (sy - cy) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.4, END_T))))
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
