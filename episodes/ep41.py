"""FRIDGE KINGDOM — Episode 41: "The Kitchen Floor". 40.0s, 1080x1920 @ 30fps.

Variant A (2s "FRIDGE KINGDOM" title card first).

Straight on from Ep 40. Dill, Chip, Peep and Squeak are riding the Hand's red-and-white striped sleeve out of the fridge,
high above the kitchen floor. They look down (!), and let go: AAAAAH! Dill lands BOING, Peep lands BOING, Squeak lands
on Peep's head (squeak!), and Chip, who held on a moment too long, falls last, straight into Peep's wings. He blushes
and melts a little. The camera pulls back: the kitchen is ENORMOUS (the fridge, a long run of teal cabinets, the
counter, the sink and the window way up high). Far away, under the sink, stands a tall steel pedal bin. A gigantic
fuzzy pink slipper slides in and presses the pedal; the lid flips up; the Hand drops the tied trash bag (Crumb and Wilt
inside) into the bin; CLANG, the lid slams. Dill points at the bin: there! They march across the checker tiles (tum
tum), past the Duck, which sits on the fallen pizza magnet and slowly turns its head to watch them go. A tiny floor
crumb bows to Chip's icicle crown; Chip melts; crownless Dill points at his own bare head (hmph!), and the crumb bows
to Chip again. Up on the counter, Sudsy spots them (!), bumps the dish-soap bottle over, rides along it and slides
down the stream of soap pouring off the counter (wheee!), landing SQUELCH beside the team. Hiii! Everyone hops on its
back and it slides them across the soapy floor, with a spin in the middle (wheee!), and skids to a stop at the bin
(SKRRRT). They hop off and look up. The pedal goes down by itself: click. Nobody is standing on it. The lid creaks
open. In the dark gap, two half-lidded eyes open and blink. DUN DUN.

The Duck: on the kitchen floor, sitting on the pizza magnet that fell off the fridge door. Its one motion: turning its
head to watch the team march past.
New: the kitchen seen from the floor (`room41`: the fridge's side, tiled wall, teal cabinets, counter, sink, window,
checker floor), the steel pedal bin with a lid that lifts (`pedal_bin`), the giant fuzzy slipper (`slipper`), the
dish-soap bottle that tips over (`soap_bottle`) and its stream (`soap_stream`), a tiny floor crumb that bows
(`floor_crumb`), the pizza magnet lying on the floor (`pizza_magnet`), the eyes in the bin (`bin_eyes`).
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from animate import heart
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, W, H, FPS, S)
from ep2 import end_card
from ep12 import word, hop
from ep14 import clean_duck
from ep35 import party_hat, draw_peep, draw_chip, SQ_S
from ep22 import squeak_duck
from ep36 import sudsy, bubbles
from ep37 import BAG_H
from ep39 import dill_sword, sud_visor, bag_front39
from ep40 import sleeve

DUR = 40.0
END_T = 38.5
T_TITLE = 2.0
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
PINKY = hexc("#FF8FAB")
SOAP = hexc("#69DB7C")
SOAP_D = hexc("#2B8A3E")

# ---- the world (one big kitchen, seen from the floor) ----
FL = 3000                          # where the team stands (front of the floor)
WALL_Y = 2820                      # where the floor meets the wall / cabinets
CTOP = -200                        # counter top
CAB0, CAB1 = 1500, 5700            # cabinet run
BIN_X, BIN_W, BIN_HT = 5000, 520, 1500
BIN_B = 2880                       # bin's base
BIN_TOP = BIN_B - BIN_HT           # its rim (1380)
PEDAL_Y = BIN_B + 10
WIN = (4150, -2900, 5850, -1000)   # window over the sink
DUCK_X, DUCK_S = 1250, 0.62
CRB_X = 1730                       # the floor crumb
BOT_X, BOT_W, BOT_H = 2300, 110, 700   # dish-soap bottle (base centre x, half width, height)
NOZ = (BOT_X + BOT_W + BOT_H + 40, CTOP - BOT_W)   # its nozzle once tipped over
STREAM_X = NOZ[0] + 50
SUD0 = (2050, CTOP - 120 * 0.8)    # Sudsy on the counter
SS0, SS1 = 0.8, 1.3                # Sudsy's size: counter / floor

# ---- the sleeve (as Ep 40 ended) ----
HX, TIPY = 800, 1000
CLING = dict(di=(-80, -660), ch=(85, -670), pe=(5, -930), sq=(-25, -1240))

# ---- timing ----
T_LOOK = 2.45                      # they look down: !
T_LETGO = 3.2                      # AAAAAH
FALL = dict(di=(3.2, 4.5), pe=(3.25, 4.65), sq=(3.25, 4.9), ch=(3.85, 5.35))
LAND = dict(di=(1000, FL), pe=(440, FL))
T_CATCH = 5.35
T_MELT = 5.8
SET_DOWN = (6.7, 7.15)
CH_X0 = 740
SHOT_WIDE = 8.0
PULL = (8.0, 9.5)
SLIP_IN = (9.2, 9.7)
T_PRESS = 9.75
LID1 = (9.8, 10.05)
HAND_DN = (9.0, 10.0)
T_DROP = 10.25
BAG_FALL = (10.25, 10.6)
T_UNPRESS = 10.75
T_SLAM = 10.85
SLIP_OUT = (10.95, 11.5)
HAND_UP = (10.45, 11.4)
SHOT_POINT = 11.7
T_POINT = 12.0
PAN = (12.55, 13.35)
SHOT_MARCH = 14.0
MARCH1 = (14.2, 16.6)
T_DTURN = (15.9, 16.6)
T_BOW = 16.75
T_CMELT = 17.05
T_HMPH = 17.35
T_BOW2 = 17.75
MARCH2 = (18.1, 19.9)
SHOT_SUD = 20.0
T_SPOT = 20.3
T_GIG = 20.75
BUMP = (21.2, 21.5)
TIP = (21.5, 21.85)
POUR = (21.8, 22.5)
SUD_ON = (21.95, 22.25)            # hops onto the lying bottle
SUD_ALONG = (22.25, 22.7)          # slides along it to the nozzle
SUD_DOWN = (22.7, 24.0)            # down the stream
T_SQUELCH = 24.0
T_EEK = 24.15
T_HIII = 24.7
HOPS = dict(di=(25.35, 25.75), ch=(25.5, 25.9), pe=(25.65, 26.05))
RIDE = (26.2, 30.9)
SPIN = (28.0, 28.8)
T_SKID = 30.9
HOPS_OFF = dict(pe=(31.45, 31.95), ch=(31.55, 32.05), di=(31.65, 32.15))
T_UP = 32.3
T_CLICK = 33.0
LID2 = (33.4, 35.0)
T_EYES = 35.2
T_BLINK = 36.35
DUNS = (37.0, 37.5)

# team positions
M_DI = (1000, 1900, 2700)          # start, mid, end of the march
M_CH = (CH_X0, 1560, 2440)
M_PE = (440, 1260, 2140)
SUD_FLOOR = STREAM_X               # Sudsy lands here
RIDE_X = (SUD_FLOOR, 4100)
ON = dict(di=150, ch=0, pe=-150)    # spots on Sudsy's back
OFF = dict(pe=4530, ch=4720, di=5330)


# ======================================================================
#   title card (variant A)
# ======================================================================
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(0.45, *hexc("#4C6EF5")); g.add_color_stop_rgb(1, *hexc("#1B2A6B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # checker floor along the bottom
    c.save(); c.rectangle(0, 1480, W, 440); c.clip()
    for i in range(-1, 10):
        for j in range(4):
            if (i + j) % 2 == 0:
                c.rectangle(i * 140 - 30 * j, 1480 + j * 110, 140, 110); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(8); c.move_to(0, 1480); c.line_to(W, 1480); c.stroke()
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 330 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        c.restore()
    q = ease_out(seg(t, 0.7, 1.1))
    if q > 0:
        c.save(); c.translate(W / 2, 760 + (1 - q) * 50)
        text(c, "Episode 41:", 0, 0, 60, WHITE, olw=10)
        text(c, "The Kitchen Floor", 0, 125, 112, hexc("#FFD43B"), outline=INK, olw=20)
        c.restore()
    # Sudsy slides across the floor with three riders
    p = seg(t, 0.2, 2.0)
    x = lerp(-300, W + 300, p)
    y = 1530
    c.save(); c.translate(x, y); c.scale(0.55, 0.55); c.translate(-x, -y)
    rider_stack(c, t, x, y + 40, 1.0)
    c.restore()


def rider_stack(c, t, x, y, k):
    """Sudsy with Dill, Chip and Peep on its back (used on the title card)."""
    sudsy(c, x, y - 156, SS1, eyes=1.0, grin=1.0, look=(1, 0), t=t)
    top = y - 156 - 130 * SS1 + 30
    draw_peep(c, t, x - 150, top, mood="happy", wings="flap", look=(1, 0))
    squeak_duck(c, x - 150, top - 192, SQ_S, t=t, eyes="wide", look=(1, 0))
    draw_chip(c, t, x, top, dict(mood="giggle", arms="up", melt=0.12, look=(1, 0)), 1.0, 0.0)
    dill_sword(c, x + 150, top, 0.45, mood="proud", look=(1, 0))


# ======================================================================
#   the room
# ======================================================================
def window41(c, t):
    x0, y0, x1, y1 = WIN
    rrect(c, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 26); c.set_source_rgb(*WHITE); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexc("#74C0FC")); g.add_color_stop_rgb(1, *hexc("#D0EBFF"))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    ellipse(c, x1 - 330, y0 + 330, 150, 150, hexc("#FFE066"), lw=7)
    for (cx_, cy_) in ((x0 + (300 + t * 30) % 1900 - 150, y0 + 1300), (x0 + (1100 + t * 20) % 1900 - 150, y0 + 500)):
        for (dx, dy, r) in ((-80, 0, 70), (0, -34, 90), (90, 0, 66)):
            ellipse(c, cx_ + dx, cy_ + dy, r, r * 0.8, WHITE, stroke=False)
    c.restore()
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    for lw, col in ((20, INK), (9, WHITE)):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.move_to(mx, y0); c.line_to(mx, y1); c.move_to(x0, my); c.line_to(x1, my); c.stroke()


def faucet(c):
    x = BIN_X
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((70, INK), (52, hexc("#CED4DA"))):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.move_to(x + 260, CTOP - 10); c.line_to(x + 260, CTOP - 520)
        c.curve_to(x + 260, CTOP - 760, x - 60, CTOP - 760, x - 60, CTOP - 520); c.line_to(x - 60, CTOP - 430); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(12)
    c.move_to(x + 250, CTOP - 60); c.line_to(x + 250, CTOP - 500); c.stroke()
    ellipse(c, x + 260, CTOP - 8, 110, 30, hexc("#ADB5BD"), lw=7)
    # the sink's rim, cut into the counter
    c.set_source_rgb(*hexc("#868E96")); c.set_line_width(14)
    c.move_to(x - 650, CTOP + 6); c.line_to(x + 650, CTOP + 6); c.stroke()


def room41(c, t):
    # wall
    c.rectangle(-4000, -9000, 14000, 9000 + WALL_Y); c.set_source_rgb(*hexc("#FFF1D6")); c.fill()
    c.set_source_rgba(*hexc("#E9C99A"), 0.6); c.set_line_width(5)
    for gx in range(0, 9000, 240):
        c.move_to(gx, -9000); c.line_to(gx, WALL_Y); c.stroke()
    for gy in range(-9000, WALL_Y, 240):
        c.move_to(0, gy); c.line_to(9000, gy); c.stroke()
    window41(c, t)
    # upper cabinets (left of the window) and a wall clock
    for k in range(3):
        x0 = CAB0 + 40 + k * 860
        rrect(c, x0, -5000, 820, 1900, 30); c.set_source_rgb(*hexc("#3BA5A0")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        rrect(c, x0 + 60, -4920, 700, 1740, 26); c.set_source_rgb(*hexc("#2F8F8A")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        rrect(c, x0 + (640 if k % 2 == 0 else 120), -3500, 50, 260, 25); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    ellipse(c, 700, -2300, 330, 330, WHITE, lw=14)
    for k in range(12):
        a = k * math.pi / 6
        c.set_source_rgb(*INK); c.set_line_width(12)
        c.move_to(700 + 260 * math.cos(a), -2300 + 260 * math.sin(a)); c.line_to(700 + 300 * math.cos(a), -2300 + 300 * math.sin(a)); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ang, L, lw in ((t * 0.02 - 1.2, 170, 22), (t * 0.6 - 0.4, 240, 14)):
        c.set_source_rgb(*INK); c.set_line_width(lw); c.move_to(700, -2300); c.line_to(700 + L * math.cos(ang), -2300 + L * math.sin(ang)); c.stroke()
    ellipse(c, 700, -2300, 26, 26, hexc("#E03131"), lw=6)
    # a wall socket, for scale
    rrect(c, 640, 1500, 200, 300, 24); c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for dy in (1590, 1710):
        for dx in (705, 775):
            rrect(c, dx - 10, dy - 24, 20, 48, 6); c.set_source_rgb(*INK); c.fill()
    # skirting board between the fridge and the cabinets
    c.rectangle(0, WALL_Y - 90, CAB0, 90); c.set_source_rgb(*WHITE); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    # cabinets
    c.rectangle(CAB0, CTOP + 70, CAB1 - CAB0, WALL_Y - CTOP - 70); c.set_source_rgb(*hexc("#3BA5A0")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.rectangle(CAB0 + 20, WALL_Y - 150, CAB1 - CAB0 - 40, 150); c.set_source_rgb(*hexc("#1F6E6A")); c.fill()
    n = 4
    dw = (CAB1 - CAB0) / n
    for k in range(n):
        x0 = CAB0 + k * dw + 40
        rrect(c, x0, CTOP + 150, dw - 80, WALL_Y - CTOP - 340, 34); c.set_source_rgb(*hexc("#2F8F8A")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        hx = x0 + (dw - 80) - 120 if k % 2 == 0 else x0 + 70
        rrect(c, hx, CTOP + 260, 50, 300, 25); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    # counter
    c.rectangle(CAB0 - 50, CTOP, CAB1 - CAB0 + 100, 70); c.set_source_rgb(*hexc("#C48A4A")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(8); c.move_to(CAB0 - 40, CTOP + 18); c.line_to(CAB1 + 40, CTOP + 18); c.stroke()
    faucet(c)
    # floor: blue/white checker, rows widening toward us
    c.rectangle(-4000, WALL_Y, 14000, 4000); c.set_source_rgb(*hexc("#F1F3F5")); c.fill()
    y = WALL_Y
    for j, hh in enumerate((90, 140, 210, 300, 420, 600)):
        sk = 0.18 * j
        for i in range(-12, 30):
            if (i + j) % 2 == 0:
                x0 = i * 300
                c.move_to(x0 - sk * 100, y); c.line_to(x0 + 300 - sk * 100, y)
                c.line_to(x0 + 300 - (sk + 0.18) * 100, y + hh); c.line_to(x0 - (sk + 0.18) * 100, y + hh); c.close_path()
                c.set_source_rgb(*hexc("#4C6EF5")); c.fill()
        y += hh
    c.set_source_rgb(*INK); c.set_line_width(8); c.move_to(-4000, WALL_Y); c.line_to(10000, WALL_Y); c.stroke()
    # the fridge's side (left)
    c.rectangle(-4000, -9000, 4000, 9000 + WALL_Y + 40); c.set_source_rgb(*hexc("#DDE7EE")); c.fill()
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(26); c.move_to(-60, -9000); c.line_to(-60, WALL_Y - 280); c.stroke()
    c.rectangle(-4000, WALL_Y - 260, 4000, 300); c.set_source_rgb(*hexc("#495057")); c.fill()
    for gx in range(-1800, 0, 90):
        rrect(c, gx, WALL_Y - 220, 50, 200, 12); c.set_source_rgb(*hexc("#212529")); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(10); c.move_to(0, -9000); c.line_to(0, WALL_Y + 40); c.stroke()
    c.move_to(-4000, WALL_Y - 260); c.line_to(0, WALL_Y - 260); c.stroke()


# ======================================================================
#   props
# ======================================================================
def pizza_magnet(c, x, y, s=1.0):
    """The pizza magnet, fallen flat on the floor (a squashed slice)."""
    c.save(); c.translate(x, y); c.scale(s, s * 0.42)
    c.move_to(-170, 30); c.line_to(150, -60); c.curve_to(190, 0, 180, 60, 150, 90); c.close_path()
    c.set_source_rgb(*hexc("#FFD43B")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    c.set_source_rgb(*hexc("#E8590C")); c.set_line_width(26)
    c.move_to(150, -60); c.curve_to(190, 0, 180, 60, 150, 90); c.stroke()
    for (px, py) in ((40, 0), (-40, 25), (100, 30)):
        ellipse(c, px, py, 20, 20, hexc("#E03131"), lw=5)
    c.restore()


def floor_crumb(c, x, y, bow=0.0, look=(0, 0), wave=0.0, s=1.0):
    """A tiny bread crumb who lives on the kitchen floor. bow 0..1 tips it forward (to the left)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.55 * bow)
    c.move_to(-46, 0); c.curve_to(-60, -40, -44, -86, -8, -92); c.curve_to(30, -100, 58, -64, 50, -24)
    c.curve_to(56, -6, 40, 2, 20, 0); c.close_path()
    c.set_source_rgb(*hexc("#E8B86D")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.move_to(-30, -86); c.curve_to(0, -104, 40, -86, 48, -52)
    c.set_source_rgb(*hexc("#A0622D")); c.set_line_width(12); c.stroke()
    for (px, py) in ((-28, -30), (16, -18), (-4, -60)):
        ellipse(c, px, py, 4, 3, hexc("#C98A45"), stroke=False)
    lx, ly = look
    for ex in (-18, 12):
        ellipse(c, ex, -52, 9, 11, WHITE, lw=3)
        ellipse(c, ex + 3 * lx, -51 + 3 * ly, 4.5, 5.5, INK, stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(3); c.arc(-3, -36, 9, 0.3, math.pi - 0.3); c.stroke()
    if wave > 0:
        c.set_line_width(6); c.move_to(44, -40); c.line_to(70, -70 - 12 * math.sin(wave * 18)); c.stroke()
    c.restore()


def soap_bottle(c, rot):
    """Dish-soap bottle on the counter, tipping over to the right about its bottom-right corner (rot 0 .. pi/2)."""
    px, py = BOT_X + BOT_W, CTOP
    c.save(); c.translate(px, py); c.rotate(rot); c.translate(-BOT_W, 0)
    w, h = BOT_W, BOT_H
    c.move_to(-w, 0); c.line_to(-w, -h * 0.62); c.curve_to(-w, -h * 0.8, -w * 0.45, -h * 0.84, -w * 0.4, -h * 0.9)
    c.line_to(w * 0.4, -h * 0.9); c.curve_to(w * 0.45, -h * 0.84, w, -h * 0.8, w, -h * 0.62); c.line_to(w, 0); c.close_path()
    g = cairo.LinearGradient(-w, 0, w, 0)
    g.add_color_stop_rgb(0, *hexc("#40C057")); g.add_color_stop_rgb(0.4, *hexc("#8CE99A")); g.add_color_stop_rgb(1, *hexc("#2F9E44"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    # label: a bubble
    rrect(c, -w * 0.75, -h * 0.55, w * 1.5, h * 0.3, 20); c.set_source_rgb(*WHITE); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ellipse(c, -12, -h * 0.4, 30, 30, hexc("#A5D8FF"), lw=5)
    ellipse(c, 34, -h * 0.36, 16, 16, hexc("#A5D8FF"), lw=4)
    # cap + nozzle
    rrect(c, -w * 0.45, -h - 30, w * 0.9, h * 0.1 + 30, 12); c.set_source_rgb(*hexc("#F8F9FA")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    rrect(c, -16, -h - 70, 32, 46, 8); c.set_source_rgb(*hexc("#F8F9FA")); c.fill_preserve(); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(12); c.move_to(-w * 0.65, -40); c.line_to(-w * 0.65, -h * 0.6); c.stroke()
    c.restore()


def bottle_rot(t):
    if t < TIP[0]:
        return 0.0
    p = seg(t, *TIP)
    return math.pi / 2 * min(1.0, p * p * 1.0) + (0.06 * math.sin(math.pi * seg(t, TIP[1], TIP[1] + 0.3)) if t >= TIP[1] else 0)


def soap_stream(c, t):
    """Green soap pours from the nozzle, over the counter's lip, down the cabinets to a puddle."""
    if t < POUR[0]:
        return
    p = ease_out(seg(t, *POUR))
    thin = 1 - ease(seg(t, 24.6, 25.4))          # the bottle runs dry
    nx, ny = NOZ
    y_end = lerp(CTOP + 60, WALL_Y + 40, p)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    wob = 8 * math.sin(t * 9)

    def path():
        c.move_to(nx, ny)
        c.curve_to(nx + 40, ny, STREAM_X, CTOP - 10, STREAM_X, CTOP + 90)
        steps = 12
        for k in range(1, steps + 1):
            yy = lerp(CTOP + 90, y_end, k / steps)
            c.line_to(STREAM_X + wob * math.sin(k * 1.3 + t * 6), yy)
    if thin > 0.02:
        path(); c.set_source_rgb(*INK); c.set_line_width(16 + 48 * thin); c.stroke()
        path(); c.set_source_rgb(*SOAP); c.set_line_width(48 * thin); c.stroke()
        path(); c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(10 * thin); c.stroke()
    if p >= 1:
        k = ease_out(seg(t, POUR[1], POUR[1] + 0.6))
        ellipse(c, STREAM_X, WALL_Y + 110, 380 * k + 30, 70 * k + 12, SOAP, lw=7)
        ellipse(c, STREAM_X - 60, WALL_Y + 96, 120 * k + 2, 18 * k + 2, WHITE, stroke=False)
        # a slick trail across the floor toward the bin once the ride starts
    if t >= RIDE[0]:
        x1 = sud_state(t)[0]
        c.set_source_rgba(*SOAP, 0.55); c.set_line_width(40)
        c.move_to(STREAM_X, FL - 10); c.line_to(x1, FL - 10); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8)
        c.move_to(STREAM_X, FL - 18); c.line_to(x1, FL - 18); c.stroke()


def lid_h(t):
    """how far the bin's lid is lifted"""
    if LID1[0] <= t < T_SLAM:
        return 380 * back_out(seg(t, *LID1))
    if T_SLAM <= t < T_SLAM + 0.3:
        return 40 * math.sin(math.pi * seg(t, T_SLAM, T_SLAM + 0.3) * 2) * (1 - seg(t, T_SLAM, T_SLAM + 0.3))
    if t >= LID2[0]:
        p = seg(t, *LID2)
        jitter = 10 * math.sin(t * 40) * (p < 1)
        return 300 * ease(p) ** 1.3 + jitter * p
    return 0.0


def pedal_k(t):
    if T_PRESS - 0.1 <= t < T_UNPRESS + 0.1:
        return ease_out(seg(t, T_PRESS - 0.1, T_PRESS)) * (1 - seg(t, T_UNPRESS, T_UNPRESS + 0.1))
    if t >= T_CLICK:
        return ease_out(seg(t, T_CLICK - 0.08, T_CLICK))
    return 0.0


def bin_eyes(c, t, cx, cy, s=1.0):
    """Two half-lidded eyes in the dark gap under the lid."""
    if t < T_EYES:
        return
    k = ease_out(seg(t, T_EYES, T_EYES + 0.5))
    look = math.sin(math.pi * 2 * seg(t, T_EYES + 0.45, T_EYES + 1.05)) * 0.8
    blink = 0.0
    if T_BLINK <= t < T_BLINK + 0.22:
        blink = math.sin(math.pi * seg(t, T_BLINK, T_BLINK + 0.22))
    c.save(); c.translate(cx, cy); c.scale(s, s)
    for ex in (-80, 80):
        ry = 48 * k * (1 - 0.92 * blink)
        if ry < 1:
            continue
        g = cairo.RadialGradient(ex, 0, 10, ex, 0, 140)
        g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.35 * k); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
        c.rectangle(ex - 150, -150, 300, 300); c.set_source(g); c.fill()
        c.save(); c.translate(ex, 0); c.scale(1, ry / 48)
        c.arc(0, 0, 48, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*hexc("#FFFBE6")); c.fill()
        c.save(); c.translate(ex, 0); c.scale(1, ry / 48); c.arc(0, 0, 48, 0, 2 * math.pi); c.restore(); c.clip()
        ellipse(c, ex + 18 * look, 6, 20, 24, INK, stroke=False)
        ellipse(c, ex + 18 * look - 7, -2, 6, 6, WHITE, stroke=False)
        # a heavy, sly upper lid
        c.move_to(ex - 60, -60); c.line_to(ex + 60, -60); c.line_to(ex + 60, -6 + (8 if ex > 0 else -8)); c.line_to(ex - 60, -6 - (8 if ex > 0 else -8))
        c.close_path(); c.set_source_rgb(*hexc("#5C4A0F")); c.fill()
        c.reset_clip()
        c.save(); c.translate(ex, 0); c.scale(1, ry / 48); c.arc(0, 0, 48, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()


def pedal_bin(c, t, behind=None):
    """Steel pedal bin. behind(c) draws whatever is inside (between the dark mouth and the front)."""
    x, w = BIN_X, BIN_W
    h = lid_h(t)
    # the dark mouth (visible when the lid is up)
    if h > 2:
        c.move_to(x - w, BIN_TOP); c.line_to(x - w + 20, BIN_TOP - h); c.line_to(x + w - 20, BIN_TOP - h); c.line_to(x + w, BIN_TOP); c.close_path()
        g = cairo.LinearGradient(0, BIN_TOP - h, 0, BIN_TOP)
        g.add_color_stop_rgb(0, 0.04, 0.04, 0.06); g.add_color_stop_rgb(1, 0.12, 0.12, 0.15)
        c.set_source(g); c.fill()
        c.save(); c.move_to(x - w, BIN_TOP); c.line_to(x - w + 20, BIN_TOP - h); c.line_to(x + w - 20, BIN_TOP - h); c.line_to(x + w, BIN_TOP); c.close_path(); c.clip()
        bin_eyes(c, t, x, BIN_TOP - h * 0.5 + 6, min(1.0, h / 220))
        c.restore()
    if behind is not None:
        behind(c)
    # body
    c.move_to(x - w, BIN_TOP); c.line_to(x + w, BIN_TOP); c.line_to(x + w - 40, BIN_B - 40)
    c.curve_to(x + w - 44, BIN_B, x - w + 44, BIN_B, x - w + 40, BIN_B - 40); c.close_path()
    g = cairo.LinearGradient(x - w, 0, x + w, 0)
    for s_, col in ((0, "#868E96"), (0.18, "#DEE2E6"), (0.32, "#F8F9FA"), (0.55, "#CED4DA"), (1, "#868E96")):
        g.add_color_stop_rgb(s_, *hexc(col))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4)
    for dx in (-300, -280, 120):
        c.move_to(x + dx, BIN_TOP + 120); c.line_to(x + dx * 0.95, BIN_B - 120); c.stroke()
    # base band
    rrect(c, x - w + 30, BIN_B - 130, 2 * w - 60, 110, 20); c.set_source_rgb(*hexc("#495057")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # pedal
    pk = pedal_k(t)
    c.save(); c.translate(x, PEDAL_Y - 60 + 40 * pk)
    rrect(c, -170, -30, 340, 56, 22); c.set_source_rgb(*hexc("#343A40")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(5); c.move_to(-140, -16); c.line_to(140, -16); c.stroke()
    c.restore()
    # rim
    rrect(c, x - w - 14, BIN_TOP - 10, 2 * w + 28, 46, 18); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    # lid
    c.save(); c.translate(0, -h)
    c.move_to(x - w - 16, BIN_TOP); c.curve_to(x - w - 10, BIN_TOP - 170, x + w + 10, BIN_TOP - 170, x + w + 16, BIN_TOP); c.close_path()
    g = cairo.LinearGradient(x - w, 0, x + w, 0)
    for s_, col in ((0, "#868E96"), (0.3, "#F8F9FA"), (1, "#868E96")):
        g.add_color_stop_rgb(s_, *hexc(col))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - w * 0.55, BIN_TOP - 70); c.curve_to(x - w * 0.35, BIN_TOP - 110, x - w * 0.1, BIN_TOP - 120, x + w * 0.1, BIN_TOP - 122); c.stroke()
    c.restore()


def slipper(c, t):
    """The giant fuzzy pink slipper that presses the pedal. Its toe (left end) is at the pedal when pressing."""
    if not (SLIP_IN[0] <= t < SLIP_OUT[1]):
        return
    dx = 2600 * (1 - ease_out(seg(t, *SLIP_IN))) + 2600 * ease(seg(t, *SLIP_OUT))
    lift = -60 * (1 - seg(t, T_PRESS - 0.25, T_PRESS)) if t < T_PRESS else 0.0
    if t >= T_UNPRESS:
        lift = -90 * ease_out(seg(t, T_UNPRESS, T_UNPRESS + 0.2))
    x0, y0 = BIN_X - 120 + dx, FL + 140 + lift
    c.save(); c.translate(x0, y0)
    c.move_to(0, -40); c.curve_to(0, -380, 700, -520, 1500, -560); c.line_to(3200, -560); c.line_to(3200, 60)
    c.line_to(200, 60); c.curve_to(60, 60, 0, 20, 0, -40); c.close_path()
    c.set_source_rgb(*hexc("#F783AC")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    # fluff
    rnd = random.Random(4)
    for _ in range(40):
        fx, fy = rnd.uniform(150, 3000), rnd.uniform(-420, -60)
        if fx < 600 and fy < -300:
            continue
        ellipse(c, fx, fy, rnd.uniform(30, 60), rnd.uniform(26, 50), hexc("#FAA2C1"), stroke=False)
    # sole
    rrect(c, 40, 10, 3160, 70, 30); c.set_source_rgb(*hexc("#E8EAED")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    # a pompom
    for k in range(8):
        a = k * math.pi / 4
        ellipse(c, 700 + 70 * math.cos(a), -470 + 70 * math.sin(a), 80, 80, hexc("#FFDEEB"), lw=7)
    ellipse(c, 700, -470, 90, 90, hexc("#FFDEEB"), stroke=False)
    c.restore()


# ======================================================================
#   the Hand + the tied bag
# ======================================================================
KNOT_OFF = BAG_H + 40 + 110 - 6     # knot above the bag's bottom
HAND_X = BIN_X + 30


def bag_state(t):
    """-> bottom y of the bag (or None), hand tip y (or None)"""
    hold_b = BIN_TOP - 60
    if t < HAND_DN[0]:
        return None, None
    if t < T_DROP:
        p = ease_out(seg(t, *HAND_DN))
        b = lerp(-3800, hold_b, p)
        return b, b - KNOT_OFF + 50
    tip0 = hold_b - KNOT_OFF + 50
    tip = tip0 - 4200 * ease(seg(t, *HAND_UP)) if t >= HAND_UP[0] else tip0
    if t < BAG_FALL[1]:
        p = seg(t, *BAG_FALL)
        return lerp(hold_b, BIN_B - 60, p * p), tip
    return None, (tip if t < HAND_UP[1] else None)


def draw_bag_inside(c, t):
    b, _ = bag_state(t)
    if b is None:
        return
    c.save(); c.translate(0, b - 1240)              # bag_front39 draws with its bottom at y=1240 (Ep 39's counter)
    bag_front39(c, HAND_X, 1.0, 1.0, t, 1.0, 1.0)
    c.restore()


def draw_hand(c, t):
    _, tip = bag_state(t)
    if tip is None:
        return
    sleeve(c, HAND_X, tip)


# ======================================================================
#   characters
# ======================================================================
def fall_pos(name, t):
    a, b = FALL[name]
    dx, dy = CLING[name]
    x0, y0 = HX + dx, TIPY + dy
    if name == "sq":
        x1, y1 = LAND["pe"][0], FL - 192
    elif name == "ch":
        x1, y1 = LAND["pe"][0] + 125, FL - 40
    else:
        x1, y1 = LAND[name]
    p = seg(t, a, b)
    return lerp(x0, x1, ease(p)), lerp(y0, y1, p * p), p


def bounce(t, t0, h=110, d=0.4):
    if t0 <= t < t0 + d:
        return h * math.sin(math.pi * seg(t, t0, t0 + d))
    return 0.0


def squash(t, t0, d=0.25, amp=0.25):
    if t0 <= t < t0 + d:
        q = seg(t, t0, t0 + d)
        return 1 - amp * math.sin(math.pi * q)
    return 1.0


def march_x(xs, t):
    if t < MARCH1[0]:
        return xs[0]
    if t < MARCH2[0]:
        return lerp(xs[0], xs[1], seg(t, *MARCH1))
    return lerp(xs[1], xs[2], seg(t, *MARCH2))


def marching(t):
    return MARCH1[0] <= t < MARCH1[1] or MARCH2[0] <= t < MARCH2[1]


def sud_state(t):
    """-> x, y(centre), s, rot, kw"""
    kw = dict(eyes=1.0, grin=0.0, look=(0.3, 0.6), sq=1.0)
    if t < SHOT_SUD:
        return SUD0[0], SUD0[1], SS0, 0.0, dict(kw, look=(0.6, 0.2))
    if t < BUMP[0]:
        kw["look"] = (0.4, 1)
        if t >= T_GIG:
            kw.update(grin=1.0)
        return SUD0[0], SUD0[1] - bounce(t, T_SPOT, 40, 0.3), SS0, 0.0, kw
    if t < SUD_ON[0]:
        p = seg(t, *BUMP)
        x = SUD0[0] + 50 * math.sin(math.pi * p)
        return x, SUD0[1], SS0, 0.08 * math.sin(math.pi * p), dict(kw, grin=1.0, look=(1, 0))
    top = CTOP - 2 * BOT_W                       # top of the lying bottle
    yb = top - 120 * SS0 + 40
    if t < SUD_ON[1]:
        p = seg(t, *SUD_ON)
        x, y = hop(SUD0, (BOT_X + 400, yb), ease(p), 160)
        return x, y, SS0, 0.0, dict(kw, grin=1.0, look=(1, 0))
    if t < SUD_ALONG[1]:
        p = seg(t, *SUD_ALONG)
        return lerp(BOT_X + 400, NOZ[0] - 20, p * p), yb, SS0, 0.0, dict(kw, grin=1.0, look=(1, 0.5))
    if t < SUD_DOWN[1]:
        p = seg(t, *SUD_DOWN)
        s = lerp(SS0, SS1, ease(p))
        y = lerp(yb, FL - 120 * SS1, ease(p) * 0.4 + p * p * 0.6)
        x = lerp(NOZ[0] - 20, STREAM_X, ease_out(seg(t, SUD_DOWN[0], SUD_DOWN[0] + 0.3)))
        return x, y, s, 0.15 * math.sin(t * 9), dict(kw, grin=1.0, look=(0, 1))
    yf = FL - 120 * SS1
    if t < RIDE[0]:
        sq = squash(t, T_SQUELCH, 0.35, 0.35)
        kw.update(grin=1.0, look=(-1, 0), sq=sq)
        if t >= HOPS["di"][0]:
            kw["look"] = (-0.5, -1)
            sq *= squash(t, HOPS["di"][1], 0.2, 0.1) * squash(t, HOPS["pe"][1], 0.2, 0.1)
            kw["sq"] = sq
        y = yf + 120 * SS1 * (1 - sq)
        if T_HIII <= t < T_HIII + 0.6:
            y -= bounce(t, T_HIII, 60, 0.3)
        return STREAM_X, y, SS1, 0.06 * math.sin((t - T_HIII) * 20) * (T_HIII <= t < T_HIII + 0.6), kw
    if t < T_SKID:
        p = seg(t, *RIDE)
        x = lerp(RIDE_X[0], RIDE_X[1], ease(p))
        return x, yf + 4 * math.sin(t * 20), SS1, -0.05, dict(kw, grin=1.0, look=(1, 0))
    sq = squash(t, T_SKID, 0.35, 0.18)
    kw.update(grin=1.0, look=(1, -0.5), sq=sq)
    if t >= T_UP:
        kw.update(grin=0.0, look=(1, -1))
    if t >= T_CLICK:
        kw.update(look=(1, 0.6))
    return RIDE_X[1], yf + 120 * SS1 * (1 - sq), SS1, 0.12 * math.sin(math.pi * seg(t, T_SKID, T_SKID + 0.35)), kw


def spin_k(t):
    """flat-card spin during the ride: 1 -> -1 -> 1"""
    if SPIN[0] <= t < SPIN[1]:
        return math.cos(2 * math.pi * seg(t, *SPIN))
    return 1.0


def rider_pos(name, t):
    """position while on Sudsy's back (feet)"""
    x, y, s, rot, kw = sud_state(t)
    top = y - 130 * s * kw.get("sq", 1.0) + 26
    return x + ON[name] * spin_k(t), top


def on_floor_target(name):
    return dict(di=M_DI[2], ch=M_CH[2], pe=M_PE[2])[name]


def team_pos(name, t):
    """-> x, y, where ('sleeve','fall','floor','sud','ride','hop')"""
    if t < HOPS[name][0]:
        # before boarding Sudsy
        if t < FALL[name if name != "sq" else "sq"][0]:
            dx, dy = CLING[name]
            jig = 6 * math.sin(t * 5 + dx)
            return HX + dx, TIPY + dy - hand_rise(t), "sleeve"
        if t < FALL[name][1]:
            x, y, _ = fall_pos(name, t)
            return x, y, "fall"
        if name == "ch" and t < SET_DOWN[1]:
            if t < SET_DOWN[0]:
                return LAND["pe"][0] + 125, FL - 40 - bounce(t, T_CATCH, 30, 0.3), "caught"
            x, y = hop((LAND["pe"][0] + 125, FL - 40), (CH_X0, FL), ease(seg(t, *SET_DOWN)), 90)
            return x, y, "hop"
        xs = dict(di=M_DI, ch=M_CH, pe=M_PE)[name]
        x = march_x(xs, t)
        y = FL
        if marching(t):
            y -= 26 * abs(math.sin(t * 9 + len(name)))
        if name in LAND:
            y -= bounce(t, FALL[name][1], 130, 0.42)
        if T_EEK <= t < T_EEK + 0.35:
            y -= bounce(t, T_EEK, 70, 0.35)
        return x, y, "floor"
    a, b = HOPS[name]
    if t < b:
        x0 = on_floor_target(name)
        tx, ty = rider_pos(name, b)
        x, y = hop((x0, FL), (tx, ty), ease(seg(t, a, b)), 180)
        return x, y, "hop"
    if t < HOPS_OFF[name][0]:
        x, y = rider_pos(name, t)
        lurch = 0.0
        if T_SKID <= t < T_SKID + 0.4:
            lurch = 40 * math.sin(math.pi * seg(t, T_SKID, T_SKID + 0.4))
        return x + lurch, y, "ride"
    a, b = HOPS_OFF[name]
    if t < b:
        x0, y0 = rider_pos(name, a)
        x, y = hop((x0, y0), (OFF[name], FL), ease(seg(t, a, b)), 160)
        return x, y, "hop"
    x = OFF[name]
    # huddle back when the lid creaks
    if t >= LID2[0] + 0.3:
        k = ease(seg(t, LID2[0] + 0.3, LID2[0] + 0.8))
        x += k * dict(pe=-40, ch=-110, di=-430)[name]
    return x, FL, "floor"


def hand_rise(t):
    if t < T_LETGO:
        return 0.0
    return 3500 * ease(seg(t, T_LETGO + 0.2, T_LETGO + 1.2))


def sleeve_shot(c, t):
    if t >= T_LETGO + 1.3:
        return
    sleeve(c, HX, TIPY - hand_rise(t))


# ---- Dill ----
def draw_dill(c, t):
    x, y, where = team_pos("di", t)
    rot = 0.0
    if where == "sleeve":
        mood = "shocked" if t >= T_LOOK else "angry"
        dill(c, x, y, mood=mood, look=(0, 1) if t >= T_LOOK else (0, -1), arm="reach", crown_on=False, rot=0.06 * math.sin(t * 5))
        return
    if where == "fall":
        _, _, p = fall_pos("di", t)
        dill(c, x, y, mood="scared", look=(0, 1), arm="reach", crown_on=False, rot=0.5 * math.sin(p * 7))
        return
    if where == "hop":
        dill(c, x, y, mood="proud", look=(1, 0), arm="up", crown_on=False, rot=0.3 * math.sin(math.pi * seg(t, *HOPS["di"])))
        return
    if where == "ride":
        sk = spin_k(t)
        c.save(); c.translate(x, y); c.scale(S(abs(sk)) * (1 if sk >= 0 else -1), 1); c.translate(-x, -y)
        lurch = 0.35 * math.sin(math.pi * seg(t, T_SKID, T_SKID + 0.4)) if t >= T_SKID else 0.0
        c.save(); c.translate(x, y); c.rotate(lurch); c.translate(-x, -y)
        dill_sword(c, x, y, 0.45, mood="proud" if t < T_SKID else "shocked", look=(1, 0))
        c.restore(); c.restore()
        return
    sq = squash(t, FALL["di"][1], 0.22, 0.3)
    if t < SHOT_POINT:
        mood, look, arm = ("dizzy" if t < FALL["di"][1] + 0.9 else "proud"), (-1, 0), "down"
        if T_CATCH - 0.3 <= t < SET_DOWN[1]:
            mood, look = "shocked", (-1, -0.3)
            if t >= T_MELT:
                mood = "smug"
        if t >= SHOT_WIDE:
            mood, look = "shocked", (1, -1)
        if SLIP_IN[0] <= t:
            mood, look = "shocked", (1, -0.5)
        dill(c, x, y, mood=mood, look=look, arm=arm, crown_on=False, sq=sq)
        return
    if t < MARCH1[0]:
        dill(c, x, y, mood="angry", look=(1, -0.2), arm="point", crown_on=False)
        return
    if t < SHOT_SUD:
        if MARCH1[1] <= t < MARCH2[0]:
            if T_HMPH <= t < T_BOW2 + 0.3:
                dill(c, x, y, mood="angry", look=(-1, -0.5), arm="up", crown_on=False, shake=3)
                return
            dill(c, x, y, mood="shocked" if t < T_HMPH else "sad", look=(-1, 0.2), arm="down", crown_on=False)
            return
        dill_sword(c, x, y, 1.0, mood="proud", look=(1, -0.2))
        return
    # Sudsy arrives
    if t < T_SQUELCH - 0.6:
        dill(c, x, y, mood="shocked", look=(0.5, -1), arm="down", crown_on=False)
        return
    if t < HOPS["di"][0]:
        if t < T_HIII:
            dill_sword(c, x, y, 1.0, mood="shocked", look=(1, 0))
        else:
            dill(c, x, y, mood="smug", look=(1, -0.3), arm="cross", crown_on=False)
        return
    # by the bin
    mood, look = "proud", (1, -1)
    if t >= T_CLICK:
        mood, look = "shocked", (-0.6, 1)
    if t >= LID2[0]:
        mood, look = "scared", (-0.4, -1)
    if t >= T_EYES:
        mood = "frozen"
    dill(c, x, y, mood=mood, look=look, arm="down" if t < LID2[0] + 0.3 else "wave_l", crown_on=False,
         shake=2.0 if t >= T_EYES else 0.0)


# ---- Chip ----
def draw_chipx(c, t):
    x, y, where = team_pos("ch", t)
    kw = dict(mood="eep", arms="up", melt=0.12, look=(0, 1))
    rot = 0.0
    if where == "sleeve":
        kw.update(mood="happy" if t < T_LOOK else "scared", arms="up", look=(0, 1) if t >= T_LOOK else (0, -1))
        if t >= T_LETGO:
            kw.update(mood="eep", look=(-1, 1))
            x += 4 * math.sin(t * 50)
    elif where == "fall":
        _, _, p = fall_pos("ch", t)
        kw.update(mood="scared", arms="up", look=(0, 1)); rot = 0.6 * math.sin(p * 6)
    elif where == "caught":
        kw.update(mood="shy", arms="down", look=(-0.6, -0.4))
        if t >= T_MELT:
            kw.update(mood="happy", melt=lerp(0.12, 0.28, ease(seg(t, T_MELT, T_MELT + 0.5))), blush=1.0)
    elif where == "hop":
        kw.update(mood="giggle", arms="up", look=(1, 0), melt=0.2)
    elif where == "ride":
        kw.update(mood="giggle", arms="up", look=(1, 0), melt=0.15)
        if t >= T_SKID:
            kw.update(mood="eep")
    else:
        kw.update(mood="happy", arms="down", look=(1, 0), melt=0.2)
        if T_MELT <= t < SHOT_WIDE:
            kw.update(blush=1.0, melt=0.28)
        if SHOT_WIDE <= t < MARCH1[0]:
            kw.update(mood="eep", look=(1, -1))
        if MARCH1[1] <= t < MARCH2[0]:
            kw.update(mood="shy", look=(1, 0.5))
            if t >= T_CMELT:
                kw.update(mood="happy", blush=1.0, melt=lerp(0.2, 0.32, ease(seg(t, T_CMELT, T_CMELT + 0.4))))
        if t >= SHOT_SUD:
            kw.update(mood="eep", look=(0.5, -1), melt=0.15)
            if t >= T_EEK:
                kw.update(mood="scared", arms="cover", look=(1, 0))
            if t >= T_HIII + 0.3:
                kw.update(mood="happy", arms="up", look=(1, -0.3))
        if t >= HOPS_OFF["ch"][1]:
            kw.update(mood="happy", arms="down", look=(1, -1))
            if t >= T_CLICK:
                kw.update(mood="eep", look=(-0.2, 1))
            if t >= LID2[0] + 0.3:
                kw.update(mood="scared", arms="cover", look=(0, -1))
    if where == "ride" or where == "hop" and t > HOPS["ch"][0] and t < HOPS_OFF["ch"][0]:
        sk = spin_k(t)
        c.save(); c.translate(x, y); c.scale(S(abs(sk)) * (1 if sk >= 0 else -1), 1); c.translate(-x, -y)
        draw_chip(c, t, x, y, kw, 1.0, rot)
        c.restore()
    else:
        draw_chip(c, t, x, y, kw, 1.0, rot)
    if (where == "caught" and t >= T_MELT) or (where == "floor" and (T_MELT <= t < SHOT_WIDE or T_CMELT <= t < MARCH2[0])):
        q = ((t - T_MELT) * 1.5) % 1
        c.save(); c.translate(x + 50, y - 20 + 60 * q * q)
        c.move_to(0, -12); c.curve_to(9, 0, 9, 10, 0, 12); c.curve_to(-9, 10, -9, 0, 0, -12); c.close_path()
        c.set_source_rgba(*ICY, 1 - q); c.fill_preserve(); c.set_source_rgba(*INK, 0.6 * (1 - q)); c.set_line_width(2); c.stroke()
        c.restore()


# ---- Peep + Squeak ----
def draw_peepx(c, t):
    x, y, where = team_pos("pe", t)
    pkw = dict(mood="shock", wings="down", look=(0, 1))
    rot = 0.0
    if where == "sleeve":
        pkw.update(mood="proud" if t < T_LOOK else "shock", wings="hug", look=(0, 1) if t >= T_LOOK else (0, -1))
    elif where == "fall":
        _, _, p = fall_pos("pe", t)
        pkw.update(mood="shock", wings="flap"); rot = 0.4 * math.sin(p * 6)
    elif where in ("hop", "ride"):
        pkw.update(mood="happy", wings="flap", look=(1, 0))
        if where == "ride" and t >= T_SKID:
            pkw.update(mood="shock")
    else:
        pkw.update(mood="blink", wings="down", look=(1, 0))
        if t < SHOT_WIDE:
            if FALL["ch"][0] <= t < T_CATCH:
                pkw.update(mood="shock", wings="hug", look=(0.5, -1))
            elif T_CATCH <= t < SET_DOWN[1]:
                pkw.update(mood="love", wings="hug", look=(0.5, -0.5))
        elif t < MARCH1[0]:
            pkw.update(mood="shock", look=(1, -1))
        elif MARCH1[1] <= t < MARCH2[0]:
            pkw.update(mood="happy", look=(1, 0.5))
        elif t >= SHOT_SUD:
            pkw.update(mood="shock", look=(0.5, -1))
            if t >= T_EEK:
                pkw.update(wings="hug", look=(1, 0))
            if t >= T_HIII + 0.3:
                pkw.update(mood="happy", wings="flap", look=(1, 0))
        if marching(t):
            pkw.update(mood="proud", wings="salute", look=(1, 0))
        if t >= HOPS_OFF["pe"][1]:
            pkw.update(mood="happy", wings="down", look=(1, -1))
            if t >= T_CLICK:
                pkw.update(mood="shock", look=(1, 0.6))
            if t >= LID2[0] + 0.3:
                pkw.update(mood="shock", wings="hug", look=(1, -1))
    sq = squash(t, FALL["pe"][1], 0.22, 0.3) * (squash(t, T_CATCH, 0.3, 0.2) if where == "floor" else 1.0)
    sk = spin_k(t) if where == "ride" else 1.0
    c.save(); c.translate(x, y); c.scale(S(abs(sk)) * (1 if sk >= 0 else -1), S(sq)); c.rotate(rot); c.translate(-x, -y)
    draw_peep(c, t, x, y, **pkw)
    c.restore()
    # Squeak
    skw = dict(eyes="wide", look=(0, 1))
    if t < FALL["sq"][0]:
        sx, sy = HX + CLING["sq"][0], TIPY + CLING["sq"][1] - hand_rise(t)
        skw.update(eyes="open" if t < T_LOOK else "wide", look=(0, -1) if t < T_LOOK else (0, 1))
        squeak_duck(c, sx, sy, SQ_S, t=t, rot=0.06 * math.sin(t * 5), **skw)
        return
    if t < FALL["sq"][1]:
        sx, sy, p = fall_pos("sq", t)
        if t >= FALL["pe"][1]:
            sx = lerp(sx, x, seg(t, FALL["pe"][1], FALL["sq"][1]))
        squeak_duck(c, sx, sy, SQ_S, t=t, eyes="wide", look=(0, 1), rot=0.8 * math.sin(p * 8))
        return
    hy = y - 192 * sq
    if where == "floor":
        skw.update(eyes="open", look=pkw["look"])
        if t < FALL["sq"][1] + 0.5:
            skw.update(eyes="shut")
        if t >= LID2[0] + 0.3:
            skw.update(eyes="wide", look=(1, -1))
    else:
        skw.update(eyes="wide", look=(1, 0))
    c.save(); c.translate(x, hy); c.scale(S(abs(sk)) * (1 if sk >= 0 else -1), 1); c.translate(-x, -hy)
    squeak_duck(c, x, hy - bounce(t, FALL["sq"][1], 60, 0.3), SQ_S, t=t, **skw)
    c.restore()


def draw_sud(c, t):
    x, y, s, rot, kw = sud_state(t)
    sk = spin_k(t) if RIDE[0] <= t < T_SKID else 1.0
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(S(abs(sk)) * (1 if sk >= 0 else -1), 1); c.translate(-x, -y)
    sudsy(c, x, y, s, eyes=kw["eyes"], grin=kw["grin"], look=kw["look"], sq=kw["sq"], t=t,
          blink=(int(t * 10) % 37 == 0))
    if t >= LID2[0] + 0.4:
        sud_visor(c, x, y, s, ease_out(seg(t, LID2[0] + 0.4, LID2[0] + 0.7)) - 0.4 * math.sin(math.pi * seg(t, T_EYES - 0.2, T_EYES + 0.6)), t)
    c.restore()
    if SUD_DOWN[0] <= t < RIDE[1] + 0.4 or T_HIII <= t < T_HIII + 1.2:
        bubbles(c, t, x - 40, y - 60, n=7, spread=160 * s, t0=SUD_DOWN[0], rise=300, rate=0.9)


def draw_duck(c, t):
    p = ease(seg(t, *T_DTURN)) if t >= T_DTURN[0] else 0.0
    gaze = lerp(-0.8, 1.0, p)
    tilt = 0.2 * p
    dy = FL + 150
    pizza_magnet(c, DUCK_X, dy + 10, 1.0)
    clean_duck(c, DUCK_X, dy, tilt=tilt, gaze=gaze, s=DUCK_S, frosty=1.0)
    party_hat(c, DUCK_X, dy, DUCK_S, tilt)


def crumb_kw(t):
    bow = 0.0
    for tb in (T_BOW, T_BOW2):
        if tb <= t < tb + 0.7:
            bow = math.sin(math.pi * seg(t, tb, tb + 0.7))
    look = (-1, 0)
    if T_HMPH <= t < T_BOW2:
        look = (1, -0.6)
    wave = (t - MARCH2[0]) if MARCH2[0] + 0.3 <= t < MARCH2[1] else 0.0
    return bow, look, wave


# ======================================================================
#   scene
# ======================================================================
def scene(c, t):
    room41(c, t)
    # counter top: bottle + Sudsy (+ stream)
    soap_bottle(c, bottle_rot(t))
    soap_stream(c, t)
    x, y, s, rot, kw = sud_state(t)
    if t < SUD_DOWN[1]:
        draw_sud(c, t)
    # the bin, with the bag dropping inside
    pedal_bin(c, t, behind=lambda cc: draw_bag_inside(cc, t))
    draw_hand(c, t)
    slipper(c, t)
    sleeve_shot(c, t)
    if t >= SUD_DOWN[1]:
        draw_sud(c, t)
    # team (Peep behind; Dill front)
    draw_peepx(c, t)
    draw_chipx(c, t)
    draw_dill(c, t)
    # floor things, in front of the team
    draw_duck(c, t)
    bow, look, wave = crumb_kw(t)
    floor_crumb(c, CRB_X, FL + 110, bow=bow, look=look, wave=wave, s=1.3)
    effects(c, t)
    words(c, t)


def effects(c, t):
    for name in ("di", "pe"):
        t0 = FALL[name][1]
        if t0 <= t < t0 + 0.5:
            q = seg(t, t0, t0 + 0.5)
            x = LAND[name][0]
            for j in range(6):
                a = math.pi + j * math.pi / 5
                c.set_source_rgba(1, 1, 1, 1 - q); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(x + (80 + 120 * q) * math.cos(a), FL + 0.4 * (80 + 120 * q) * math.sin(a))
                c.line_to(x + (120 + 160 * q) * math.cos(a), FL + 0.4 * (120 + 160 * q) * math.sin(a)); c.stroke()
    if T_CATCH + 0.2 <= t < SET_DOWN[0] + 0.3:
        for j in range(3):
            q = ((t - T_CATCH) * 0.8 + j / 3) % 1
            heart(c, LAND["pe"][0] + 60 * (j - 1), FL - 420 - 140 * q, 0.9, 1 - q)
    if T_CMELT <= t < MARCH2[0]:
        for j in range(2):
            q = ((t - T_CMELT) * 0.9 + j / 2) % 1
            heart(c, M_CH[1] + 40 * (j * 2 - 1), FL - 330 - 120 * q, 0.7, 1 - q)
    if T_SQUELCH <= t < T_SQUELCH + 0.6:
        q = seg(t, T_SQUELCH, T_SQUELCH + 0.6)
        for j in range(8):
            a = math.pi + j * math.pi / 7
            r = 200 + 260 * ease_out(q)
            ellipse(c, STREAM_X + r * math.cos(a), FL - 40 + 0.5 * r * math.sin(a) + 200 * q * q, 26 * (1 - q) + 4, 22 * (1 - q) + 4, SOAP, lw=4)
    if T_SKID <= t < T_SKID + 0.7:
        q = seg(t, T_SKID, T_SKID + 0.7)
        for j in range(5):
            ellipse(c, RIDE_X[1] + 260 + 40 * j + 200 * q, FL - 30 - 30 * j * q, 60 * (1 - q) + 10, 40 * (1 - q) + 6, (0.95, 0.97, 1.0), lw=4)
    if RIDE[0] <= t < T_SKID:                                  # speed lines
        x = sud_state(t)[0]
        for j in range(4):
            yy = FL - 120 - 90 * j
            c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            ph = ((t * 3 + j * 0.3) % 1)
            c.move_to(x - 360 - 120 * ph, yy); c.line_to(x - 560 - 120 * ph, yy); c.stroke()
    if T_CLICK <= t < T_CLICK + 0.5:                         # pedal goes down: a little shock mark
        q = seg(t, T_CLICK, T_CLICK + 0.5)
        for j in range(3):
            a = -math.pi / 2 + (j - 1) * 0.6
            c.set_source_rgba(*YEL, 1 - q); c.set_line_width(10)
            c.move_to(BIN_X + 100 * math.cos(a), PEDAL_Y - 80 + 100 * math.sin(a))
            c.line_to(BIN_X + 170 * math.cos(a), PEDAL_Y - 80 + 170 * math.sin(a)); c.stroke()


# ======================================================================
#   words
# ======================================================================
def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("!", HX - 80, TIPY - 1000, 120, RED, T_LOOK, 0.5, 0.08)
    w("!", HX + 200, TIPY - 900, 110, RED, T_LOOK + 0.1, 0.45, -0.08)
    w("gulp.", HX + 260, TIPY - 700, 80, WHITE, T_LOOK + 0.35, 0.45, 0.05)
    w("AAAAAAH!", HX + 60, TIPY - 1100 + 1400 * seg(t, T_LETGO, T_LETGO + 1.0), 110, YEL, T_LETGO, 1.0, -0.06)
    w("eep!", HX + 330, TIPY - 500 + 1500 * seg(t, FALL["ch"][0], FALL["ch"][0] + 1.0), 90, ICY, FALL["ch"][0] - 0.2, 0.9, 0.08)
    w("BOING!", LAND["di"][0] + 40, FL - 420, 110, YEL, FALL["di"][1], 0.5, 0.06)
    w("BOING!", LAND["pe"][0] - 60, FL - 520, 100, YEL, FALL["pe"][1], 0.45, -0.06)
    w("squeak!", LAND["pe"][0] + 240, FL - 700, 76, WHITE, FALL["sq"][1], 0.5, 0.06)
    w("!", LAND["pe"][0] - 60, FL - 430, 110, RED, FALL["ch"][1] - 0.45, 0.35, -0.06)
    w("FWUMP!", LAND["pe"][0] + 30, FL - 520, 100, WHITE, T_CATCH, 0.55, 0.05)
    w("awww...", LAND["pe"][0] + 80, FL - 620, 80, PINKY, T_MELT + 0.1, 0.9, -0.04)
    # the wide shot: big words for the far camera
    w("ooooh...", 1500, 800, 420, WHITE, PULL[1] - 0.6, 1.4, -0.04)
    w("CLANK!", BIN_X - 200, BIN_B - 500, 300, WHITE, T_PRESS, 0.5, -0.05)
    w("FWUMP!", BIN_X, BIN_TOP - 560, 330, YEL, BAG_FALL[1] - 0.1, 0.6, 0.05)
    w("CLANG!", BIN_X, BIN_TOP - 420, 380, WHITE, T_SLAM, 0.6, -0.05)
    w("!", M_DI[0] - 20, FL - 600, 340, RED, T_SLAM + 0.15, 0.55, 0.08)
    w("!", M_DI[0] + 60, FL - 460, 140, RED, T_POINT, 0.5, -0.08)
    w("hmm!", M_DI[0] + 20, FL - 500, 90, WHITE, T_POINT + 0.25, 0.4, 0.06)
    w("DUN!", BIN_X, BIN_TOP - 250, 200, RED, PAN[1], 0.6, -0.05)
    # march
    if marching(t):
        k = int((t - MARCH1[0]) * 2.5) % 2
        word(c, t, "tum" if k == 0 else "tum!", march_x(M_DI, t) - 300, FL - 520 - 30 * k, 70, WHITE, t - 0.01, t + 0.2, 0.06 * (1 if k else -1))
    w("creeeak", DUCK_X + 60, FL + 330, 56, WHITE, T_DTURN[0] + 0.1, 0.7, -0.05)
    w("ooh!", CRB_X, FL - 110, 60, WHITE, T_BOW - 0.2, 0.5, 0.05)
    w("hmph!", M_DI[1] - 20, FL - 460, 96, RED, T_HMPH, 0.6, -0.06)
    w("?!", M_DI[1] + 70, FL - 520, 80, WHITE, T_HMPH + 0.15, 0.4, 0.06)
    # Sudsy
    w("!", SUD0[0], SUD0[1] - 230, 110, RED, T_SPOT, 0.45, 0.08)
    w("hee hee!", SUD0[0] + 40, SUD0[1] - 270, 80, YEL, T_GIG, 0.6, -0.05)
    w("bonk", BOT_X, CTOP - BOT_H - 60, 70, WHITE, BUMP[1] - 0.1, 0.4, 0.06)
    w("CLONK!", BOT_X + 500, CTOP - 340, 90, WHITE, TIP[1], 0.5, -0.05)
    w("glug glug", STREAM_X + 220, CTOP + 260, 70, SOAP, POUR[0] + 0.1, 0.9, 0.05)
    w("wheee!", STREAM_X - 330, sud_state(t)[1] - 150, 100, YEL, SUD_DOWN[0], 1.2, -0.05)
    w("SQUELCH!", STREAM_X, FL - 430, 110, SOAP, T_SQUELCH, 0.6, 0.05)
    w("eek!", M_CH[2], FL - 440, 90, WHITE, T_EEK, 0.5, -0.05)
    w("hiii!", STREAM_X + 40, FL - 470, 100, PINKY, T_HIII, 0.7, 0.05)
    # ride
    for k, nm in enumerate(("di", "ch", "pe")):
        w("hup!", on_floor_target(nm), FL - 450 - 40 * k, 70, WHITE, HOPS[nm][0], 0.35, 0.06 * (1 if k % 2 else -1))
    rx = sud_state(t)[0]
    w("wheee!", rx + 40, FL - 760, 110, YEL, RIDE[0] + 0.4, 1.4, -0.05)
    w("wheeeee!", rx, FL - 800, 110, YEL, SPIN[0], 1.0, 0.05)
    w("SKRRRT!", RIDE_X[1] + 280, FL - 480, 110, WHITE, T_SKID, 0.6, -0.05)
    # the bin
    w("click.", BIN_X + 230, PEDAL_Y - 260, 90, WHITE, T_CLICK, 0.7, -0.05)
    w("?", OFF["ch"], FL - 420, 110, WHITE, T_CLICK + 0.3, 0.6, 0.06)
    w("creeeeeak...", BIN_X, BIN_TOP - 520, 96, WHITE, LID2[0] + 0.1, 1.5, -0.04)


# ======================================================================
#   camera (log-zoom keyframes)
# ======================================================================
def ckeys(keys, t):
    if t <= keys[0][0]:
        return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if t < b[0]:
            p = ease(seg(t, a[0], b[0]))
            z = math.exp(lerp(math.log(a[3]), math.log(b[3]), p))
            return lerp(a[1], b[1], p), lerp(a[2], b[2], p), z
    return keys[-1][1:]


def cam(t):
    if t < T_LETGO:
        cx, cy, z = ckeys([(T_TITLE, 830, TIPY - 780, 1.2), (T_LETGO, 840, TIPY - 760, 1.3)], t)
    elif t < FALL["di"][1]:
        # follow the fall
        y = fall_pos("di", t)[1]
        p = seg(t, T_LETGO, FALL["di"][1])
        cx = lerp(840, 700, p)
        cy = min(FL - 330, lerp(TIPY - 760, y - 100, ease(seg(t, T_LETGO, T_LETGO + 0.5))))
        z = lerp(1.3, 1.1, p)
    elif t < PULL[0]:
        cx, cy, z = ckeys([(FALL["di"][1], 700, FL - 330, 1.1), (T_CATCH, 700, FL - 330, 1.2), (PULL[0], 700, FL - 330, 1.22)], t)
    elif t < SHOT_POINT:
        cx, cy, z = ckeys([(PULL[0], 700, FL - 330, 1.22), (PULL[1], 2680, -1900, 0.165), (SHOT_POINT, 2680, -1880, 0.168)], t)
    elif t < PAN[0]:
        cx, cy, z = ckeys([(SHOT_POINT, M_DI[0] + 60, FL - 330, 1.2), (PAN[0], M_DI[0] + 80, FL - 330, 1.3)], t)
    elif t < SHOT_MARCH:
        cx, cy, z = ckeys([(PAN[0], M_DI[0] + 80, FL - 330, 1.3), (PAN[1], BIN_X, BIN_TOP + 650, 0.62), (SHOT_MARCH, BIN_X, BIN_TOP + 640, 0.64)], t)
    elif t < SHOT_SUD:
        mid = (march_x(M_DI, t) + march_x(M_PE, t)) / 2
        cx, cy, z = mid + 60, FL - 330, 1.0
        if MARCH1[1] <= t < MARCH2[0]:
            k = math.sin(math.pi * seg(t, MARCH1[1], MARCH2[0]))
            cy -= 20 * k
            z = 1.0 + 0.25 * k
    elif t < SUD_ON[0]:
        cx, cy, z = ckeys([(SHOT_SUD, 2180, CTOP - 250, 1.3), (BUMP[1], 2240, CTOP - 260, 1.35), (SUD_ON[0], 2560, CTOP - 260, 1.0)], t)
    elif t < SUD_DOWN[0]:
        cx, cy, z = ckeys([(SUD_ON[0], 2560, CTOP - 260, 1.0), (SUD_DOWN[0], 2900, CTOP - 100, 1.0)], t)
    elif t < T_SQUELCH:
        y = sud_state(t)[1]
        k = seg(t, SUD_DOWN[0], SUD_DOWN[0] + 0.3)
        cx = lerp(2900, STREAM_X - 280, k)
        cy = min(FL - 380, lerp(CTOP - 100, y + 150, k))
        z = lerp(1.0, 0.9, seg(t, *SUD_DOWN))
    elif t < RIDE[0]:
        cx, cy, z = ckeys([(T_SQUELCH, STREAM_X - 300, FL - 380, 0.9), (T_HIII, STREAM_X - 250, FL - 370, 1.0), (RIDE[0], STREAM_X - 200, FL - 400, 0.95)], t)
    elif t < T_SKID:
        x = sud_state(t)[0]
        cx, cy, z = x + 120, FL - 420, 0.95
    elif t < T_UP:
        cx, cy, z = ckeys([(T_SKID, RIDE_X[1] + 120, FL - 420, 0.95), (HOPS_OFF["pe"][0], RIDE_X[1] + 300, FL - 400, 0.9), (T_UP, BIN_X - 120, FL - 420, 0.85)], t)
    elif t < T_EYES - 0.2:
        cx, cy, z = ckeys([(T_UP, BIN_X - 120, FL - 420, 0.85), (T_CLICK, BIN_X - 80, FL - 820, 0.72), (LID2[0], BIN_X - 60, BIN_B - 900, 0.72),
                           (T_EYES - 0.2, BIN_X - 40, BIN_B - 1000, 0.75)], t)
    else:
        cx, cy, z = ckeys([(T_EYES - 0.2, BIN_X - 40, BIN_B - 1000, 0.75), (T_EYES + 0.9, BIN_X, BIN_TOP - 40, 1.25), (END_T, BIN_X, BIN_TOP - 60, 1.45)], t)
    for t0, amp in ((FALL["di"][1], 12), (T_CATCH, 8), (T_SLAM, 6), (T_SQUELCH, 12), (T_SKID, 10), (DUNS[0], 8)):
        if t0 <= t < t0 + 0.3:
            q = amp * (1 - seg(t, t0, t0 + 0.3)) / max(z, 0.3); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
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
    scene(c, t)
    c.restore()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.18); c.fill()
    if t >= LID2[0]:                                    # the room dims as the lid opens
        k = ease(seg(t, LID2[0], T_EYES + 0.5))
        g = cairo.RadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 1300)
        g.add_color_stop_rgba(0, 0, 0, 0.05, 0.0); g.add_color_stop_rgba(1, 0, 0, 0.05, 0.55 * k)
        c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if t < T_TITLE + 0.4:
        iris(c, W / 2, H / 2, lerp(0, 1400, ease(seg(t, T_TITLE, T_TITLE + 0.4))))
    if t >= END_T - 0.45:
        ey = BIN_TOP - lid_h(t) * 0.5
        iris(c, W / 2 + (BIN_X - cx) * Z, H / 2 + (ey - cy) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.45, END_T))))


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
