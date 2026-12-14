"""FRIDGE KINGDOM — Episode 38: "The Mural". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open; small title banner across the top for the first 2s).

Straight on from Ep 37: Sudsy is loose in the crisper drawer. Cold open mid-bounce: it BOINGs across the drawer floor
in a cloud of bubbles, lands SPLAT in front of Wilt's mural and winds up to scrub the tally rows... THUMP: Crumb drops
in from the shelf above, then the five Jar pickles, Peep (with Squeak on her head), shiny Dill (no crown: his icicle
crown is still up on the shelf) and Wilt. They stand shoulder to shoulder in front of the mural, arms up (drumroll).
Sudsy tilts its head... and grins. It scrubs them one by one, PING, PING: each pops squeaky-shiny and keels over,
dizzy, until only Wilt is left, floppy top raised like a shield, eyes squeezed shut. Sudsy BOINGs right over it onto
the wall, raises its scrubby top to the big Hand drawing... and stops. A music box starts. Its eyes go huge, and it
slowly slides down the wall gazing at the drawings: the tally rows, the Hand, the two Ducks. Wilt picks up its twig
and quickly scratches a portrait of Sudsy on the wall. Sudsy sees it, blushes so hard it blows a giant bubble (POP!),
the gang goes "awww". In the corner under the two-Ducks drawing, the Duck blinks at the new drawing (its one motion).
Sudsy hugs Wilt; HOORAY. Then light floods the drawer: the pink glove reaches down, pinches Wilt by its brown-edged
floppy top, and lifts it away. GASP. DUN DUN.

New: `portrait` (Wilt's scratched Sudsy portrait, drawn stroke by stroke), `two_ducks` (mural drawing), `blush_bubble`,
`dizzy_stars`, the drawer's right-hand corner wall.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from animate import heart
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill, crown,
                 INK, GOLD, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep9 import crumb_bitten
from ep11 import wilt11, glow_at, sline, scircle
from ep12 import word, hop
from ep14 import clean_duck
from ep16 import keyed
from ep22 import squeak_duck
from ep25 import drawer_bg25, drawer_floor, sduck
import ep30
import ep35
from ep35 import party_hat, draw_peep, tally_group, TALLY_Y, TALLY_X0, TALLY_DX, DRAW_C, confetti
from ep36 import glove, sudsy, bubbles
from ep37 import shiny, sparkle_burst

DUR = 40.0
END_T = 38.5
T_BANNER = 2.3
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
PINKY = hexc("#FF8FAB")
FL = ep35.FL                      # crisper-drawer floor (1550)
SS = 0.8                          # Sudsy's size in the drawer
SQ_S = ep35.SQ_S
PK = ep30.PK
WALL_R = 2560                     # the drawer's right-hand side wall (the Duck's corner)

# ---- where things are ----
X0 = dict(crumb=520, pk0=650, pk1=710, pk2=770, pk3=830, pk4=890, peep=1030, dill=1190)     # the wall
X1 = dict(crumb=880, pk0=1000, pk1=1050, pk2=1100, pk3=1150, pk4=1200, peep=1310, dill=1450)  # by the hug
ORDER = ("crumb", "pk0", "pk1", "pk2", "pk3", "pk4", "peep", "dill")
WILT0 = 1370
PORT = (1890, 1235)               # Wilt's portrait of Sudsy
DUCKS_D = ((2280, 870), (2480, 870))
DUCK_X = 2250

# ---- timing ----
COLD = ((-0.3, 0.45, 1500, 1180, 250), (0.45, 1.05, 1180, 840, 220), (1.05, 1.6, 840, 520, 190), (1.6, 2.15, 520, 300, 160))
T_SPLAT = 2.15
T_UPWALL = (2.9, 3.3)             # Sudsy hops up to the tally rows ...
T_WINDUP0 = (3.35, 4.1)           # ... and winds up
LAND = dict(crumb=4.25, pk0=4.65, pk1=4.77, pk2=4.89, pk3=5.01, pk4=5.13, peep=5.5, dill=5.9, wilt=6.35)
T_DROPBACK = (4.3, 4.65)          # Sudsy falls back to the floor, startled
SHOT_WALL = 7.0
T_HMPH = 7.5
T_TILT = 7.9                      # Sudsy: head tilt "?"
T_GRIN = 8.6                      # ... then a huge grin
T_WIGGLE = (9.1, 9.9)
# the scrubbing: (name, hop start, scrub start, ping)
HOPS = (("crumb", 10.0, 10.3, 10.9), ("pk", 10.9, 11.15, None), ("peep", 12.0, 12.25, 12.85), ("dill", 12.85, 13.1, 13.75))
PING = dict(crumb=10.9, peep=12.85, dill=13.75)
for _j in range(5):
    PING["pk%d" % _j] = 11.27 + 0.17 * _j
SWEEP = (11.15, 12.0)
T_TO_WILT = (13.75, 14.1)
SUD_W = 1160                      # Sudsy faces Wilt here
T_SHIELD = 14.25                  # Wilt raises its floppy top like a shield
T_SQUEEZE = 14.95                 # ... and squeezes its eyes shut
T_OVER = (15.6, 16.1)             # BOING: right over Wilt, onto the wall
T_FLINCH = (15.75, 16.2)          # Wilt scuttles aside
WILT_ASIDE = 1660
T_WIND = (16.1, 16.7)
T_STOP = 16.75
T_WIDE = (16.95, 17.25)
T_MBOX = 17.0                     # music box
SLIDE = (17.25, 21.4)             # Sudsy slides slowly down the wall, gazing
WALL_Y = 1075
SUD_M = 1420
T_TWIG = 21.9
T_WMOVE = (22.0, 22.55)
DRAWP = (22.6, 25.0)              # Wilt scratches the portrait
T_WAWAY = (25.05, 25.45)          # Wilt steps back, ta-da
WILT_P = 1600
T_SCOOT = (25.2, 25.75)
SUD_P = 1880
BLUSH = (25.75, 26.15)
BUBBLE = (25.95, 26.85)
T_POP = 26.9
SHOT_AWW = 27.0
T_UP = 27.0                       # the gang sits back up
SHOT_DUCK = 28.0
T_DBLINK = 29.3                   # the Duck's one motion: a blink
SHOT_HUG = 30.5
T_HUGHOP = (30.55, 30.9)
SUD_H = 1745
T_HOORAY = 30.95
T_LIGHT = 32.6                    # the door opens: light floods the drawer
T_LOOKUP = 32.75
GLOVE_IN = (33.0, 34.2)
T_PINCH = (34.2, 34.5)
LIFT = (34.6, 36.4)
LIFT_H = 760
T_GASP = 34.85
T_JUMP = (35.25, 35.95)
DUNS = (36.7, 37.2)


# ======================================================================
#   banner (variant B)
# ======================================================================
def banner(c, t):
    if t >= T_BANNER:
        return
    c.save(); c.translate(0, -260 * ease(seg(t, 2.0, T_BANNER)))
    rrect(c, 40, 34, W - 80, 176, 40); c.set_source_rgba(*hexc("#1C2541"), 0.88); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    text(c, "FRIDGE KINGDOM", W / 2 + 30, 112, 66, GOLD, olw=10)
    crown(c, 150, 120, 0.7, -0.2)
    text(c, "Ep. 38:  The Mural", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ======================================================================
#   new assets
# ======================================================================
def two_ducks(c, k=0.0):
    """The old two-Ducks drawing (from ep25's mural): two crowned ducks swapping places, arrows between them."""
    (ax, ay), (bx, by) = DUCKS_D
    glow_at(c, (ax + bx) / 2, ay, 260, k)
    sduck(c, ax, ay, 0.62, 1, a=0.8)
    sduck(c, bx, by, 0.62, -1, a=0.8)
    mx = (ax + bx) / 2
    for (y0, d) in ((ay - 140, 1), (ay + 100, -1)):
        pts = [(mx + 90 * d * math.cos(math.pi * (1 - i / 10)), y0 - d * 34 * math.sin(math.pi * i / 10)) for i in range(11)]
        sline(c, pts, 7, 0.75)
        ex, ey = pts[-1]
        sline(c, [(ex - 22 * d, ey - 14 * d), (ex, ey + 4 * d), (ex + 9 * d, ey - 24 * d)], 7, 0.75)


def _circle_pts(cx, cy, rx, ry, n=18, a0=0.0, a1=2 * math.pi):
    return [(cx + rx * math.cos(lerp(a0, a1, i / n)), cy + ry * math.sin(lerp(a0, a1, i / n))) for i in range(n + 1)]


def _portrait_strokes():
    """Wilt's quick portrait of Sudsy, as polylines in local coords (centre 0, 0)."""
    s = []
    s.append([(-105, -30), (-105, 80), (105, 80), (105, -30)])                                    # body
    top = [(-105, -30)]
    for i in range(1, 12):
        top.append((lerp(-105, 105, i / 11), -30 - (36 if i % 2 else 18)))
    top.append((105, -30))
    s.append(top)                                                                                   # scrubby buzz-cut
    s.append(_circle_pts(-42, 10, 22, 24))                                                          # eyes
    s.append(_circle_pts(42, 10, 22, 24))
    s.append([(-58, -18), (-66, -30)]); s.append([(-46, -20), (-48, -34)])                          # lashes
    s.append([(46, -20), (48, -34)]); s.append([(58, -18), (66, -30)])
    s.append(_circle_pts(0, 40, 56, 26, 12, 0.1, math.pi - 0.1) + [(-55, 43)])                     # grin
    s.append([(-20, 52), (-20, 64)]); s.append([(18, 54), (18, 66)])                                # teeth
    s.append(_circle_pts(-150, -70, 16, 16, 12))                                                    # bubbles
    s.append(_circle_pts(-172, -120, 10, 10, 10))
    # a little heart
    hp = [(160, -60), (144, -78), (150, -96), (160, -92), (170, -96), (176, -78), (160, -60)]
    s.append(hp)
    return s


PSTROKES = _portrait_strokes()


def _plen(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


PLENS = [_plen(p) for p in PSTROKES]
PTOTAL = sum(PLENS)


def portrait(c, p, glow=0.0):
    """Draw the portrait up to fraction p of its total stroke length; returns the world point the twig is at."""
    px, py = PORT
    if glow > 0:
        glow_at(c, px, py, 240, glow)
    left = p * PTOTAL
    tip = (px + PSTROKES[0][0][0], py + PSTROKES[0][0][1])
    for pts, ln in zip(PSTROKES, PLENS):
        if left <= 0:
            break
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            if left >= d:
                out.append(b); left -= d
            else:
                q = left / d if d else 1
                out.append((lerp(a[0], b[0], q), lerp(a[1], b[1], q))); left = 0
                break
        sline(c, [(px + x, py + y) for x, y in out], 7, 0.9)
        tip = (px + out[-1][0], py + out[-1][1])
    return tip


def dizzy_stars(c, t, x, y, k=1.0):
    for j in range(3):
        a = t * 5 + j * 2.1
        star(c, x + 50 * math.cos(a), y + 16 * math.sin(a), 15 * k, t * 4 + j, YEL)


def blush_overlay(c, x, y, s, k, t):
    """Sudsy blushing hard: deep red cheeks and a pink glow over its face."""
    if k <= 0:
        return
    for ex in (-120, 120):
        c.save(); c.translate(x + ex * s, y + 40 * s); c.scale(46 * s, 26 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 0.25, 0.4, 0.75 * k); c.fill()
    rrect(c, x - 175 * s, y - 60 * s, 350 * s, 170 * s, 38 * s); c.set_source_rgba(1, 0.4, 0.55, 0.2 * k); c.fill()
    # steam puffs
    for j in range(3):
        q = ((t * 1.4) + j / 3) % 1
        ellipse(c, x + (-150 + 150 * j) * s, y - 150 * s - 80 * q, 16 + 14 * q, 12 + 10 * q, (1, 1, 1), lw=3)


def giant_bubble(c, x, y, r, t):
    """A giant soap bubble, base at (x, y), radius r."""
    if r <= 2:
        return
    cy = y - r * 0.92
    c.save(); c.translate(x, cy); c.scale(1 + 0.03 * math.sin(t * 9), 1 - 0.03 * math.sin(t * 9))
    c.arc(0, 0, r, 0, 2 * math.pi)
    g = cairo.RadialGradient(-r * 0.3, -r * 0.3, r * 0.1, 0, 0, r)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.15); g.add_color_stop_rgba(0.7, 0.75, 0.9, 1.0, 0.22); g.add_color_stop_rgba(1, 1.0, 0.7, 0.9, 0.45)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK, 0.8); c.set_line_width(5); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(0, 0, r * 0.82, math.pi * 1.1, math.pi * 1.45); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(max(2, r * 0.06)); c.stroke()
    ellipse(c, r * 0.45, -r * 0.5, r * 0.07, r * 0.05, (1, 1, 1), stroke=False)
    # rainbow sheen
    c.arc(0, 0, r * 0.9, 0.1, 0.9); c.set_source_rgba(0.6, 1.0, 0.7, 0.5); c.set_line_width(max(2, r * 0.04)); c.stroke()
    c.arc(0, 0, r * 0.9, 0.9, 1.5); c.set_source_rgba(1.0, 0.6, 0.9, 0.5); c.stroke()
    c.restore()


def pop_burst(c, t, x, y, r=240):
    if not (T_POP <= t < T_POP + 0.5):
        return
    q = seg(t, T_POP, T_POP + 0.5)
    for j in range(14):
        a = j * 2 * math.pi / 14
        rr = r * (0.8 + 0.6 * ease_out(q))
        ex, ey = x + rr * math.cos(a), y + rr * math.sin(a) + 120 * q * q
        c.save(); c.translate(ex, ey); c.rotate(a + math.pi / 2)
        c.move_to(0, -14); c.curve_to(10, -2, 11, 10, 0, 14); c.curve_to(-11, 10, -10, -2, 0, -14); c.close_path()
        c.set_source_rgba(0.85, 0.95, 1.0, 1 - q); c.fill_preserve(); c.set_source_rgba(*INK, 1 - q); c.set_line_width(3); c.stroke()
        c.restore()


def side_wall(c):
    """The drawer's right-hand wall: the corner the Duck sits in."""
    c.rectangle(WALL_R, -900, 2000, 3400); c.set_source_rgb(*hexc("#0F1F1D")); c.fill()
    c.move_to(WALL_R, -900); c.line_to(WALL_R, FL - 14); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(18); c.move_to(WALL_R + 30, -900); c.line_to(WALL_R + 30, FL - 20); c.stroke()


# ======================================================================
#   Sudsy
# ======================================================================
def sb(x, ybot=FL, sq=1.0):
    """centre of Sudsy whose bottom rests at ybot"""
    return x, ybot - 120 * SS * S(sq)


def sudsy_state(t):
    """-> x, y (centre), kw (eyes, grin, look, sq, rot, blink)"""
    kw = dict(eyes=1.0, grin=1.0, look=(0, 0), sq=1.0, rot=0.0, blink=False)
    # ---- cold open: bouncing across the drawer ----
    if t < T_SPLAT:
        for a, b, x0, x1, hgt in COLD:
            if t < b:
                p = seg(t, a, b)
                x, y = hop(sb(x0), sb(x1), p, hgt)
                sq = 1 + 0.15 * math.sin(math.pi * p) - 0.25 * max(0, 1 - p * 6)
                return x, y, dict(kw, look=(-1, 0.2), rot=-0.25 * math.sin(2 * math.pi * p), sq=sq)
    if t < T_UPWALL[0]:
        q = seg(t, T_SPLAT, T_SPLAT + 0.35)
        sq = 1 - 0.35 * math.sin(math.pi * q)
        look = (0, 0.4) if t < 2.5 else (-0.3, -1)
        return (*sb(300, FL, sq), dict(kw, sq=sq, look=look, rot=0.12 * math.sin(t * 25) * (t > 2.55) * (1 - seg(t, 2.6, 2.9))))
    wall = (340, 1180)
    if t < T_UPWALL[1]:
        p = seg(t, *T_UPWALL)
        x, y = hop(sb(300), wall, ease_out(p), 90)
        return x, y, dict(kw, look=(0, -1), sq=1 + 0.2 * math.sin(math.pi * seg(t, T_UPWALL[0], T_UPWALL[0] + 0.15)))
    if t < T_DROPBACK[0]:
        p = ease(seg(t, *T_WINDUP0))
        return wall[0], wall[1] + 8 * math.sin(t * 20), dict(kw, look=(-0.6, -0.6), rot=-0.5 * p)
    if t < T_DROPBACK[1]:
        p = seg(t, *T_DROPBACK)
        x, y = lerp(wall[0], 260, p), lerp(wall[1], sb(260)[1], p * p)
        return x, y, dict(kw, look=(1, 0), eyes=1.2, grin=0.0, rot=lerp(-0.5, 0.2, p))
    if t < SHOT_WALL:
        q = seg(t, T_DROPBACK[1], T_DROPBACK[1] + 0.3)
        sq = 1 - 0.2 * math.sin(math.pi * q)
        bl = 6.2 <= t < 6.3
        return (*sb(260, FL, sq), dict(kw, sq=sq, look=(1, -0.3 if t < 5.4 else 0), grin=0.0, eyes=1.1, blink=bl))
    if t < HOPS[0][1]:
        x, y = sb(260)
        kw.update(look=(1, 0), grin=0.0)
        if t >= T_TILT:
            kw.update(rot=0.2 * ease_out(seg(t, T_TILT, T_TILT + 0.25)))
        if t >= T_GRIN:
            kw.update(grin=back_out(seg(t, T_GRIN, T_GRIN + 0.3)), rot=lerp(0.2, 0.0, seg(t, T_GRIN, T_GRIN + 0.3)))
        if T_WIGGLE[0] <= t < T_WIGGLE[1]:
            kw["rot"] = 0.15 * math.sin((t - T_WIGGLE[0]) * 22)
            y -= 20 * abs(math.sin((t - T_WIGGLE[0]) * 11))
        if 8.3 <= t < 8.4:
            kw["blink"] = True
        return x, y, kw
    # ---- the scrubbing ----
    prev_x = 260
    for name, th, ts, tp in HOPS:
        tx = X0[name] if name != "pk" else X0["pk0"]
        hgt_lo = 110 if name != "pk" else 95
        if t < ts:
            p = seg(t, th, ts)
            x, y = hop(sb(prev_x), (tx, FL - hgt_lo), ease(p), 150)
            return x, y, dict(kw, look=(1, 0.3), rot=0.4 * math.sin(math.pi * p))
        if name == "pk":
            if t < SWEEP[1]:
                p = seg(t, *SWEEP)
                x = lerp(X0["pk0"], X0["pk4"], p)
                return x, FL - 95 + 12 * math.sin(p * 40), dict(kw, look=(1, 0.5), rot=0.1 * math.sin(p * 50), sq=1 + 0.05 * math.sin(p * 60))
            prev_x = X0["pk4"]
            continue
        if t < tp:
            q = (t - ts) * 4.6
            ph = 0.5 - 0.5 * math.cos(2 * math.pi * q)
            top = {"crumb": 250, "peep": 230, "dill": 270}[name]
            x = tx + 24 * math.sin(2 * math.pi * q * 2.3)
            y = lerp(FL - 110, FL - top, ph)
            return x, y, dict(kw, look=(-0.3, 0.5), rot=0.15 * math.sin(2 * math.pi * q * 2.3), sq=1 + 0.06 * math.sin(q * 20))
        prev_x = tx
    if t < T_TO_WILT[1]:
        p = seg(t, *T_TO_WILT)
        x, y = hop((X0["dill"], FL - 110), sb(SUD_W), p, 140)
        return x, y, dict(kw, look=(1, 0))
    # ---- the standoff ----
    if t < T_OVER[0]:
        q = seg(t, T_TO_WILT[1], T_TO_WILT[1] + 0.25)
        sq = 1 - 0.15 * math.sin(math.pi * q)
        rot = 0.1 * math.sin((t - 14.9) * 20) if t >= 14.9 else 0.0
        return (*sb(SUD_W, FL, sq), dict(kw, sq=sq, look=(1, -0.4), rot=rot, blink=14.6 <= t < 14.7))
    if t < T_OVER[1]:
        p = seg(t, *T_OVER)
        x, y = hop(sb(SUD_W), (SUD_M, WALL_Y), ease_out(p), 320)
        return x, y, dict(kw, look=(0.5, -1), rot=-0.8 * math.sin(math.pi * p), sq=1 + 0.2 * math.sin(math.pi * seg(t, T_OVER[0], T_OVER[0] + 0.15)))
    if t < T_STOP:
        p = ease(seg(t, *T_WIND))
        return SUD_M, WALL_Y + 6 * math.sin(t * 18), dict(kw, look=(0, -1), rot=-0.5 * p, sq=1 + 0.08 * p)
    # ---- the stop: it sees the drawings ----
    eyes = 1.0 + 0.35 * ease_out(seg(t, *T_WIDE))
    grin = max(0.0, 1.0 - 3 * seg(t, T_STOP, T_STOP + 0.4))
    if t < SLIDE[1]:
        p = ease(seg(t, *SLIDE))
        y = lerp(WALL_Y, sb(SUD_M)[1], p)
        rot = lerp(-0.5, -0.15, ease_out(seg(t, T_STOP, T_STOP + 0.3))) if t < SLIDE[0] else lerp(-0.15, 0.0, p)
        lk = keyed([(17.3, 0.0, -0.8), (18.0, -1.0, -0.1), (19.2, -0.2, -0.8), (20.2, 1.0, -0.7), (21.2, 0.3, 0.2)], t)
        return SUD_M, y, dict(kw, look=lk, eyes=eyes, grin=grin, rot=rot)
    # ---- on the floor: watching Wilt ----
    if t < T_SCOOT[0]:
        q = seg(t, SLIDE[1], SLIDE[1] + 0.3)
        sq = 1 - 0.12 * math.sin(math.pi * q)
        lk = (0.6, -0.4) if t < 22.3 else (1, -0.5)
        e = lerp(1.35, 1.0, seg(t, 21.6, 22.0))
        g = 0.5 * seg(t, 21.5, 21.8)
        return (*sb(SUD_M, FL, sq), dict(kw, sq=sq, look=lk, eyes=e, grin=g, rot=0.15 * ease_out(seg(t, 22.4, 22.7)),
                                         blink=23.6 <= t < 23.7))
    if t < T_SCOOT[1]:
        p = seg(t, *T_SCOOT)
        x, y = hop(sb(SUD_M), sb(SUD_P), ease(p), 300)
        return x, y, dict(kw, look=(0.6, -1), grin=0.3, rot=0.7 * math.sin(math.pi * p))
    # ---- it sees its portrait: blush + bubble ----
    if t < SHOT_HUG:
        k = ease_out(seg(t, *BLUSH))
        sh = 3 * math.sin(t * 50) * (BUBBLE[0] <= t < T_POP)
        e = 1.0 + 0.3 * ease_out(seg(t, T_SCOOT[1], T_SCOOT[1] + 0.2))
        g = 0.4 + 0.6 * seg(t, T_POP, T_POP + 0.3)
        return SUD_P + sh, sb(SUD_P)[1], dict(kw, look=(0.2, -1) if t < T_POP else (0.6, -0.4), eyes=e, grin=g,
                                               sq=1 - 0.06 * seg(t, *BUBBLE) + 0.1 * math.sin(math.pi * seg(t, T_POP, T_POP + 0.25)))
    # ---- the hug ----
    if t < T_HUGHOP[1]:
        p = seg(t, *T_HUGHOP)
        x, y = hop(sb(SUD_P), sb(SUD_H), p, 90)
        return x, y, dict(kw, look=(-1, 0))
    if t < T_LOOKUP:
        q = (t - T_HUGHOP[1])
        sq = 1 - 0.06 * abs(math.sin(q * 6))
        return (*sb(SUD_H, FL, sq), dict(kw, sq=sq, look=(-1, 0), eyes=0.0, grin=1.0, rot=-0.08))
    # ---- the glove ----
    lk = (0.6, -1)
    if t >= LIFT[0]:
        lk = (0.5, -1)
    if T_JUMP[0] <= t < T_JUMP[1]:
        p = seg(t, *T_JUMP)
        x, y = hop(sb(SUD_H), sb(SUD_H - 60), p, 330)
        return x, y, dict(kw, look=(0.4, -1), eyes=1.2, grin=0.0, sq=1.1)
    xx = SUD_H - (60 if t >= T_JUMP[1] else 0)
    q = seg(t, T_JUMP[1], T_JUMP[1] + 0.3)
    sq = 1 - 0.2 * math.sin(math.pi * q) if t >= T_JUMP[1] else 1.0
    return (*sb(xx, FL, sq), dict(kw, sq=sq, look=lk, eyes=1.2, grin=0.0))


def sud_x(t):
    return sudsy_state(t)[0]


def draw_sudsy(c, t):
    x, y, kw = sudsy_state(t)
    rot = kw.pop("rot", 0.0)
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    sudsy(c, x, y, SS, eyes=min(1.0, kw["eyes"]), grin=kw["grin"], look=kw["look"], sq=kw["sq"], t=t, blink=kw["blink"])
    if kw["eyes"] > 1.05 and not kw["blink"]:                    # extra-wide eyes: sparkles
        for ex in (-70, 70):
            star(c, x + ex * SS + 12, y - 26 * SS, 10 + 10 * (kw["eyes"] - 1), t * 5, WHITE)
    if t >= BLUSH[0]:
        k = ease_out(seg(t, *BLUSH)) * (1 - 0.6 * seg(t, SHOT_HUG + 1.0, T_LIGHT))
        blush_overlay(c, x, y, SS, k, t)
    c.restore()
    if BUBBLE[0] <= t < T_POP:
        r = 250 * ease_out(seg(t, *BUBBLE)) + 6 * math.sin(t * 30)
        giant_bubble(c, x + 10, y - 150 * SS, r, t)
    pop_burst(c, t, x + 10, y - 150 * SS - 230)
    if t < SLIDE[0] or t >= T_SCOOT[0]:
        bubbles(c, t, x, y - 80, n=5, spread=90, rise=220, rate=0.7)


# ======================================================================
#   the gang
# ======================================================================
def member_state(name, t):
    """-> None (not yet dropped in) | (x, y, rot, sq, shine, stars, pose)"""
    L = LAND[name]
    if t < L - 0.42:
        return None
    x = X1[name] if t >= SHOT_DUCK else X0[name]
    y, sq = FL, 1.0
    if t < L:
        p = seg(t, L - 0.42, L)
        y = lerp(FL - 1500, FL, p * p)
        return x, y, 0.0, 1.06, 0.0, False, "fall"
    q = seg(t, L, L + 0.3)
    if q < 1:
        sq = 1 - 0.25 * math.sin(math.pi * q)
    P = PING[name]
    rot, shine, stars = 0.0, 0.0, False
    pose = "brave" if t >= SHOT_WALL - 0.4 else "land"
    if t >= P:
        shine = ease_out(seg(t, P, P + 0.2))
        if t < T_UP:
            rot = -1.3 * back_out(seg(t, P + 0.05, P + 0.4))
            stars = t >= P + 0.35
            pose = "dizzy"
        else:
            rot = -1.3 * (1 - back_out(seg(t, T_UP, T_UP + 0.3)))
            pose = "love"
    elif t >= PING["crumb"] - 0.1:
        pose = "brace"
    if t >= SHOT_HUG:
        pose = "cheer"
        j = ORDER.index(name)
        y -= 50 * abs(math.sin((t - SHOT_HUG) * 7 + j * 0.8)) * (t < T_LIGHT)
    if t >= T_LIGHT:
        pose = "up"
    if t >= T_GASP:
        pose = "gasp"
    return x, y, rot, sq, shine, stars, pose


def draw_member(c, t, name):
    st = member_state(name, t)
    if st is None:
        return
    x, y, rot, sq, shine, stars, pose = st
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    if sq != 1.0:
        c.translate(x, y); c.scale(1 / S(sq) ** 0.5, S(sq)); c.translate(-x, -y)
    sx = sud_x(t)
    face = 1 if sx > x else -1
    looks = dict(fall=(0, 1), land=(-1, 0), brave=(-1, 0), brace=(face, -0.2), dizzy=(0, 0), love=(1, -0.2),
                 cheer=(1, -0.3), up=(0, -1), gasp=(0.4, -1))
    look = looks[pose]
    if name == "crumb":
        mood = dict(fall="scared", land="worried", brave="worried", brace="scared", dizzy="dizzy", love="sheepish",
                    cheer="sheepish", up="scared", gasp="scared")[pose]
        arm = "wave_l" if pose in ("brave", "brace", "cheer", "gasp") else "down"
        crumb_bitten(c, x, y, 1.0, mood=mood, look=look, arm=arm, shake=3.0 if pose == "brace" else 0.0)
        h = 250
    elif name.startswith("pk"):
        j = int(name[2])
        mood = dict(fall="shock", land="calm", brave="calm", brace="shock", dizzy="closed", love="closed",
                    cheer="calm", up="shock", gasp="shock")[pose]
        arms = "up" if pose in ("brave", "brace", "cheer", "gasp", "fall") else "down"
        c.save(); c.translate(x, y); c.scale(PK, PK)
        pickle_kid(c, 0, 0, ep30.PYR_K[j], look=look, arms=arms, mood=mood)
        c.restore()
        h = 170
    elif name == "peep":
        mood = dict(fall="shock", land="proud", brave="proud", brace="shock", dizzy="blink", love="love",
                    cheer="happy", up="shock", gasp="shock")[pose]
        wings = "flap" if pose in ("brave", "cheer", "fall") else "hug" if pose in ("brace", "gasp") else "down"
        draw_peep(c, t, x, y, mood=mood, wings=wings, look=look)
        eyes = "shut" if pose == "dizzy" else "wide" if pose in ("fall", "brace", "up", "gasp") else "open"
        squeak_duck(c, x, y - 192, SQ_S, t=t, eyes=eyes, look=look, beak=0.6 if pose == "cheer" else 0.0)
        h = 300
    else:  # dill
        mood = dict(fall="shocked", land="angry", brave="angry", brace="scared", dizzy="frozen", love="proud",
                    cheer="proud", up="shocked", gasp="shocked")[pose]
        if pose == "brace" and t >= PING["peep"] - 0.3:
            mood = "frozen"
        arm = "up" if pose in ("brave", "cheer", "fall") else "down"
        dill(c, x, y, mood=mood, look=look, arm=arm, crown_on=False)
        h = 270
    if shine > 0:
        shiny(c, t, x, y, h, shine)
    if name == "dill" and t < PING["dill"]:
        shiny(c, t, x, y, h, 0.7)                                  # still shiny from Ep 37
    c.restore()
    P = PING[name]
    if P <= t < P + 0.6:
        sparkle_burst(c, t, P, x, y - h * 0.55, r=110, n=6, d=0.6)
    if stars:
        d = h * 0.95
        hx, hy = x + d * math.sin(rot), y - d * math.cos(rot)
        dizzy_stars(c, t + ORDER.index(name) * 0.4, hx, hy - 30)
    if pose == "love" and t < SHOT_DUCK:
        q = ((t - T_UP) * 0.9 + ORDER.index(name) * 0.13) % 1
        heart(c, x + 20, y - h - 30 - 90 * q, 0.9, 1 - q)


def draw_gang(c, t):
    for name in ORDER:
        draw_member(c, t, name)


# ======================================================================
#   Wilt
# ======================================================================
WBASE = 226
WREACH = 268


def wilt_ik(tx, ty):
    """Wilt's x and top angle so that its twig tip lands on (tx, ty) (as in ep35)."""
    ang = math.asin(max(-1, min(1, (ty - (FL - WBASE)) / WREACH)))
    return tx - WREACH * math.cos(ang) + 10, ang


def portrait_p(t):
    return ease(seg(t, *DRAWP)) if t >= DRAWP[0] else 0.0


def wilt_state(t):
    """-> x, y, ang, kw"""
    kw = dict(look=(-1, 0), twig=False, mood="sad", shake=0.0, blush=0.0, sq=1.0)
    L = LAND["wilt"]
    if t < L - 0.42:
        return None
    if t < L:
        p = seg(t, L - 0.42, L)
        return WILT0, lerp(FL - 1500, FL, p * p), -1.57, dict(kw, mood="shock", look=(0, 1))
    if t < T_SHIELD:
        q = seg(t, L, L + 0.3)
        sq = 1 - 0.25 * math.sin(math.pi * q) if q < 1 else 1.0
        look = (-1, 0) if t < 10.0 else (-1, -0.2)
        ang = 0.5 if t < SHOT_WALL else -0.4
        return WILT0, FL, ang, dict(kw, sq=sq, look=look, shake=2.5 if t >= 10.0 else 0.0)
    if t < T_OVER[0]:
        p = ease_out(seg(t, T_SHIELD, T_SHIELD + 0.3))
        mood = "shock" if t < T_SQUEEZE else "sad"
        return WILT0, FL, lerp(-0.4, -1.57, p), dict(kw, look=(-1, 0), mood=mood, shake=4.0)
    if t < T_FLINCH[1]:
        p = seg(t, *T_FLINCH)
        x, y = hop((WILT0, FL), (WILT_ASIDE, FL), ease(p), 80)
        return x, y, -1.57 + 0.6 * p, dict(kw, look=(-1, -1), mood="shock")
    if t < T_WMOVE[0]:
        ang = lerp(-0.97, 0.5, ease(seg(t, T_FLINCH[1], T_FLINCH[1] + 0.4)))
        look = (-0.6, -1) if t < SLIDE[1] else (-1, -0.2)
        mood = "shock" if t < 17.6 else "sad"
        return WILT_ASIDE, FL, ang, dict(kw, look=look, mood=mood, twig=t >= T_TWIG)
    # ---- the portrait ----
    tip0 = (PORT[0] + PSTROKES[0][0][0], PORT[1] + PSTROKES[0][0][1])
    if t < DRAWP[0]:
        p = ease(seg(t, *T_WMOVE))
        x1, a1 = wilt_ik(*tip0)
        return lerp(WILT_ASIDE, x1, p), FL, lerp(0.5, a1, p), dict(kw, look=(1, -0.6), twig=True, mood="shy")
    if t < DRAWP[1]:
        c0 = Ctx()
        tx, ty = portrait(c0, portrait_p(t))
        jit = 3 * math.sin(t * 60)
        x, a = wilt_ik(tx, ty + jit)
        return x, FL, a, dict(kw, look=(1, -0.6), twig=True, mood="shy")
    xe, ae = wilt_ik(*portrait(Ctx(), 1.0))
    if t < T_WAWAY[1]:
        p = seg(t, *T_WAWAY)
        x, y = hop((xe, FL), (WILT_P, FL), ease(p), 120)
        return x, y, lerp(ae, -1.2, p), dict(kw, look=(1, -0.3), twig=True, mood="shy")
    if t < SHOT_HUG:
        ang = -1.2 + 0.3 * math.sin((t - T_WAWAY[1]) * 3)
        bl = ease_out(seg(t, T_POP, T_POP + 0.4))
        return WILT_P, FL, ang, dict(kw, look=(1, -0.3), twig=False, mood="shy", blush=bl)
    if t < T_LOOKUP:
        sq = 1 - 0.05 * abs(math.sin((t - SHOT_HUG) * 6)) * (t >= T_HUGHOP[1])
        return WILT_P - 15, FL, 0.2, dict(kw, look=(1, 0), mood="shy", blush=1.0, sq=sq)
    if t < LIFT[0]:
        p = ease_out(seg(t, T_LOOKUP, T_LOOKUP + 0.3))
        return WILT_P - 15, FL, lerp(0.2, -1.57, p), dict(kw, look=(0, -1), mood="shock", shake=2.0 * (t >= T_PINCH[0]))
    p = ease(seg(t, *LIFT))
    y = FL - LIFT_H * p
    return WILT_P - 15, y, -1.57, dict(kw, look=(-0.4, 1) if t >= 35.4 else (0, -1), mood="shock" if t < 35.4 else "sad")


class Ctx:
    """A do-nothing drawing context (to ask portrait() where the twig is without drawing)."""
    def __getattr__(self, name):
        return lambda *a, **k: None


def draw_wilt(c, t):
    st = wilt_state(t)
    if st is None:
        return
    x, y, ang, kw = st
    if t >= LIFT[0]:
        sway = 0.07 * math.sin((t - LIFT[0]) * 4.5) * seg(t, LIFT[0], LIFT[0] + 0.5)
        px, py = x - 10, y - WBASE - 170
        c.save(); c.translate(px, py); c.rotate(sway); c.translate(-px, -py)
        wilt11(c, x, y, ang, kw["look"], twig=False, mood=kw["mood"], sq=kw["sq"], shake=0.0, blush=kw["blush"])
        c.restore()
        return
    wilt11(c, x, y, ang, kw["look"], twig=kw["twig"], mood=kw["mood"], sq=kw["sq"], shake=kw["shake"], blush=kw["blush"])


def wilt_xy(t):
    st = wilt_state(t)
    return (st[0], st[1]) if st else (WILT0, FL)


# ======================================================================
#   the glove
# ======================================================================
def glove_state(t):
    if t < GLOVE_IN[0]:
        return None
    wx = WILT_P - 15
    top_y = FL - WBASE - 170
    tip_y = top_y + 70
    if t < GLOVE_IN[1]:
        p = ease_out(seg(t, *GLOVE_IN))
        return wx + 300 * (1 - p), lerp(-700, tip_y, p), 0.0
    grip = ease(seg(t, *T_PINCH)) * 0.85
    lift = LIFT_H * ease(seg(t, *LIFT))
    return wx, tip_y - lift, grip


def draw_glove(c, t):
    s = glove_state(t)
    if s is None:
        return
    x, y, g = s
    glove(c, x, y, g)


# ======================================================================
#   the drawer
# ======================================================================
def mural(c, t):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # faint old drawings at far left
    scircle(c, 120, 760, 60, 36, 6, 0.4); scircle(c, 140, 700, 30, 28, 6, 0.4)
    scircle(c, 210, 760, 60, 36, 6, 0.4); scircle(c, 230, 700, 30, 28, 6, 0.4)
    gk = math.sin(math.pi * seg(t, 17.6, 18.9))
    glow_at(c, 650, 1160, 420, 0.9 * gk)
    for r, y in enumerate(TALLY_Y):
        for g in range(8):
            bx = TALLY_X0 + g * TALLY_DX + (6 if r % 2 else 0)
            tally_group(c, bx, y, 5, 1.0, 0.6)
    ax0 = TALLY_X0 + 8 * TALLY_DX - 20
    sline(c, [(ax0, TALLY_Y[2] + 35), (1130, TALLY_Y[2] + 35)], 6, 0.55)
    sline(c, [(1100, TALLY_Y[2] + 12), (1135, TALLY_Y[2] + 35), (1100, TALLY_Y[2] + 58)], 6, 0.55)
    hk = math.sin(math.pi * seg(t, 18.9, 20.2)) + 0.6 * math.sin(math.pi * seg(t, T_STOP, 17.6))
    glow_at(c, DRAW_C[0], DRAW_C[1], 380, 0.9 * hk)
    ep35.drawing(c, 0.0)
    two_ducks(c, 0.9 * math.sin(math.pi * seg(t, 20.0, 21.2)) + 0.5 * math.sin(math.pi * seg(t, SHOT_DUCK, SHOT_DUCK + 2.0)))
    pg = 0.9 * math.sin(math.pi * seg(t, DRAWP[1], DRAWP[1] + 1.2))
    if t >= DRAWP[0]:
        portrait(c, portrait_p(t), pg)


def draw_duck(c, t):
    x, y, s = DUCK_X, FL, 0.62
    clean_duck(c, x, y, tilt=-0.1, gaze=-0.8, s=s, frosty=1.0)
    party_hat(c, x, y, s, -0.1)
    if T_DBLINK <= t < T_DBLINK + 0.16:                       # its one motion: a slow blink
        hx, hy = x + 4 * s, y - 142 * s
        for ex in (-19, 19):
            gx = hx + (ex - 0.8 * 6) * s
            ellipse(c, gx, hy - 8 * s, 14 * s, 16 * s, hexc("#FFD43B"), stroke=False)
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(gx - 11 * s, hy - 6 * s); c.curve_to(gx - 4 * s, hy - 1 * s, gx + 4 * s, hy - 1 * s, gx + 11 * s, hy - 6 * s); c.stroke()


def light_k(t):
    return ease(seg(t, T_LIGHT, T_LIGHT + 0.4))


def scene(c, t):
    drawer_bg25(c)
    side_wall(c)
    mural(c, t)
    drawer_floor(c)
    c.rectangle(WALL_R, FL - 14, 2000, 900); c.set_source_rgb(*hexc("#132826")); c.fill()
    # a shaft of light from the gap above
    g = cairo.LinearGradient(0, 300, 0, FL)
    a0 = 0.16 + 0.4 * light_k(t)
    g.add_color_stop_rgba(0, 1, 0.97, 0.8, a0); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.0)
    c.move_to(900, 300); c.line_to(1300, 300); c.line_to(1460, FL); c.line_to(860, FL); c.close_path(); c.set_source(g); c.fill()
    draw_duck(c, t)
    # Wilt behind Sudsy while it passes; in front of the gang
    draw_gang(c, t)
    if SHOT_HUG <= t < GLOVE_IN[0]:
        draw_sudsy(c, t); draw_wilt(c, t)                       # the hug: Wilt leans in front
    else:
        draw_wilt(c, t); draw_sudsy(c, t)
    # cold-open bubble cloud
    if t < 4.0:
        bubbles(c, t, sud_x(t), FL - 120, n=14, spread=260, rise=600, rate=0.5)
    if T_SPLAT <= t < T_SPLAT + 1.2:
        bubbles(c, t, 300, FL - 60, n=16, spread=240, t0=T_SPLAT, rise=520, rate=0.9)
    for name, th, ts, tp in HOPS:
        if tp is not None and ts <= t < tp + 0.3:
            bubbles(c, t, X0[name], FL - 150, n=10, spread=110, t0=ts, rise=260, rate=1.1)
    if SWEEP[0] <= t < SWEEP[1] + 0.3:
        bubbles(c, t, sud_x(t), FL - 100, n=8, spread=90, t0=SWEEP[0], rise=200, rate=1.2)
    if T_HOORAY <= t < T_LIGHT:
        confetti(c, t, T_HOORAY, 800, 2000, 500, n=46)
    if SHOT_HUG + 0.4 <= t < T_LIGHT:
        for j in range(3):
            q = ((t - SHOT_HUG) * 0.7 + j / 3) % 1
            heart(c, SUD_H - 70 + 50 * (j - 1), FL - 320 - 160 * q, 1.1, 1 - q)
    # scratch curls
    if DRAWP[0] <= t < DRAWP[1]:
        sx, sy = portrait(Ctx(), portrait_p(t))
        for j in range(4):
            rnd = random.Random(int(t * 30) * 4 + j)
            ellipse(c, sx + rnd.uniform(-26, 26), sy + rnd.uniform(-10, 34), 4, 4, (0.92, 0.97, 1.0), stroke=False)
    draw_glove(c, t)
    # light (door open)
    lk = light_k(t)
    if lk > 0:
        c.rectangle(-900, -900, 6000, 4000); c.set_source_rgba(1.0, 0.95, 0.8, 0.14 * lk); c.fill()
        for j in range(6):
            x = 2600 - 300 * j
            c.move_to(x, -600); c.line_to(x + 140, -600); c.line_to(x - 380, FL); c.line_to(x - 600, FL); c.close_path()
            c.set_source_rgba(1, 0.98, 0.85, 0.09 * lk); c.fill()
    words(c, t)
    c.rectangle(-900, -900, 6000, 4000); c.set_source_rgba(0.02, 0.06, 0.08, 0.1 * (1 - lk)); c.fill()


def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    for k, (a, b, x0, x1, hgt) in enumerate(COLD[1:]):
        w("BOING!", x0 + 40, FL - 380, 84, YEL, a, 0.4, 0.06 * (1 if k % 2 else -1))
    w("SPLAT!", 330, FL + 70, 110, YEL, T_SPLAT, 0.7, -0.05)
    w("scrub...?", 420, 900, 76, ICY, T_WINDUP0[0] + 0.1, 0.75, 0.05)
    w("THUMP!", X0["crumb"], FL - 420, 100, WHITE, LAND["crumb"], 0.45, -0.05)
    w("thump thump", 790, FL - 380, 70, WHITE, LAND["pk1"], 0.6, 0.04)
    w("THUMP!", X0["peep"], FL - 470, 100, WHITE, LAND["peep"], 0.4, 0.05)
    w("THUMP!", X0["dill"], FL - 450, 100, WHITE, LAND["dill"], 0.4, -0.05)
    w("flop!", WILT0 + 20, FL - 440, 84, WHITE, LAND["wilt"], 0.5, 0.06)
    w("hmph!", 1010, FL - 560, 90, WHITE, T_HMPH, 0.8, -0.05)
    w("?", 330, FL - 330, 120, WHITE, T_TILT, 0.6, 0.12)
    w("hee hee!", 330, FL - 380, 84, YEL, T_GRIN + 0.1, 0.9, -0.06)
    w("scrub scrub", X0["crumb"], FL - 420, 64, ICY, 10.35, 0.5, 0.05)
    for name in ORDER:
        P = PING[name]
        xx = X0[name]
        j = ORDER.index(name)
        w("PING!", xx + (30 if name.startswith("pk") else 0), FL - ((260 + 120 * (j % 2)) if name.startswith("pk") else 400),
          70 if name.startswith("pk") else 84, WHITE, P, 0.35, 0.08 * (1 if ORDER.index(name) % 2 else -1))
    w("SQUEAK!", X0["dill"] + 10, FL - 520, 96, WHITE, PING["dill"], 0.55, -0.05)
    w("!", WILT0 + 80, FL - 520, 130, RED, T_SHIELD, 0.6, 0.1)
    w("BOING!", 1300, FL - 560, 100, YEL, T_OVER[0], 0.5, -0.06)
    w("scrub--", SUD_M + 40, WALL_Y - 260, 76, ICY, T_WIND[0] + 0.1, 0.55, 0.05)
    w("...", SUD_M + 10, WALL_Y - 250, 120, WHITE, T_STOP + 0.05, 0.6)
    w("ooooh...", SUD_M + 40, WALL_Y - 280, 80, YEL, 17.4, 1.1, -0.04)
    w("?", WILT_ASIDE + 60, FL - 470, 110, WHITE, 17.7, 0.7, 0.1)
    w("ting!", WILT_ASIDE + 150, FL - 300, 64, WHITE, T_TWIG, 0.5, 0.06)
    w("scritch", PORT[0] - 60, PORT[1] - 210, 60, WHITE, DRAWP[0] + 0.1, 0.6, -0.06)
    w("scratch", PORT[0] + 60, PORT[1] - 180, 60, WHITE, DRAWP[0] + 0.9, 0.6, 0.06)
    w("scritch!", PORT[0] - 20, PORT[1] - 220, 60, WHITE, DRAWP[0] + 1.7, 0.6, -0.04)
    w("ta-da!", WILT_P - 110, FL - 720, 80, YEL, T_WAWAY[1], 0.6, 0.05)
    w("BOING!", (SUD_M + SUD_P) / 2, FL - 620, 90, YEL, T_SCOOT[0], 0.45, -0.05)
    w("!!", SUD_P - 40, FL - 430, 110, PINKY, T_SCOOT[1], 0.5, -0.06)
    w("POP!", SUD_P + 10, FL - 560, 120, WHITE, T_POP, 0.5, 0.05)
    w("awww!", 900, FL - 520, 110, PINKY, SHOT_AWW + 0.25, 0.75, -0.04)
    w("squeak.", DUCK_X - 40, FL - 260, 56, WHITE, T_DBLINK + 0.05, 0.6, 0.05)
    w("HOORAY!", 1350, FL - 620, 110, YEL, T_HOORAY, 0.8, -0.05)
    w("!", WILT_P, FL - 560, 130, RED, T_LOOKUP, 0.5, 0.08)
    w("SQUEAK!", WILT_P + 230, FL - 560, 90, WHITE, T_PINCH[0] + 0.05, 0.5, 0.06)
    w("GASP!", 1320, FL - 470, 120, WHITE, T_GASP, 0.8, -0.05)


# ======================================================================
#   camera
# ======================================================================
def fy(z, r=0.74):
    """camera y that puts the drawer floor at fraction r of the screen height"""
    return FL - (r - 0.5) * H / z


def cam(t):
    if t < T_SPLAT:
        keys = [(-0.01, 1380, fy(1.25), 1.25), (T_SPLAT, 520, fy(1.3), 1.3)]
    elif t < LAND["crumb"] - 0.3:
        keys = [(T_SPLAT, 520, fy(1.3), 1.3), (T_UPWALL[0], 450, fy(1.5), 1.5), (T_UPWALL[1], 420, 1170, 1.6), (4.0, 430, 1170, 1.65)]
    elif t < SHOT_WALL:
        keys = [(LAND["crumb"] - 0.3, 830, fy(0.95), 0.95), (SHOT_WALL, 840, fy(0.95), 0.95)]
    elif t < T_TILT:
        keys = [(SHOT_WALL, 930, fy(1.02), 1.02), (T_TILT, 950, fy(1.05), 1.05)]
    elif t < HOPS[0][1]:
        keys = [(T_TILT, 380, fy(1.6), 1.6), (T_WIGGLE[1], 400, fy(1.7), 1.7), (HOPS[0][1], 520, fy(1.4), 1.4)]
    elif t < T_TO_WILT[1]:
        x = sud_x(t)
        return x + 90, fy(1.4), 1.4
    elif t < T_OVER[0]:
        keys = [(T_TO_WILT[1], SUD_W + 150, fy(1.45), 1.45), (T_SHIELD, SUD_W + 130, fy(1.75), 1.75), (T_OVER[0], SUD_W + 130, fy(1.8), 1.8)]
    elif t < T_MBOX + 0.4:
        keys = [(T_OVER[0], 1350, fy(1.35, 0.8), 1.35), (T_OVER[1], SUD_M, 1150, 1.5), (T_STOP, SUD_M, 1120, 1.6), (T_MBOX + 0.4, SUD_M, 1110, 1.75)]
    elif t < SLIDE[1]:
        keys = [(T_MBOX + 0.4, SUD_M, 1110, 1.75), (18.2, 720, 1150, 1.2), (19.1, 1360, 1010, 1.2), (20.2, 2300, 950, 1.3),
                (21.0, 2200, 1050, 1.25), (SLIDE[1], 1650, fy(1.35), 1.35)]
    elif t < T_SCOOT[0]:
        keys = [(SLIDE[1], 1650, fy(1.3), 1.3), (DRAWP[0], 1650, fy(1.3), 1.3), (DRAWP[1], 1660, fy(1.35), 1.35), (T_SCOOT[0], 1660, fy(1.35), 1.35)]
    elif t < SHOT_AWW:
        keys = [(T_SCOOT[0], 1800, fy(1.45), 1.45), (T_SCOOT[1], 1900, fy(1.5, 0.78), 1.5), (BUBBLE[1], 1900, fy(1.45, 0.8), 1.45), (SHOT_AWW, 1900, fy(1.5, 0.8), 1.5)]
    elif t < SHOT_DUCK:
        keys = [(SHOT_AWW, 820, fy(1.2), 1.2), (SHOT_DUCK, 820, fy(1.3), 1.3)]
    elif t < SHOT_HUG:
        keys = [(SHOT_DUCK, 2060, fy(1.45, 0.78), 1.45), (T_DBLINK - 0.3, 2060, fy(1.6, 0.8), 1.6), (SHOT_HUG, 2070, fy(1.65, 0.8), 1.65)]
    elif t < T_LIGHT:
        keys = [(SHOT_HUG, 1380, fy(1.05), 1.05), (T_LIGHT, 1400, fy(1.08), 1.08)]
    elif t < LIFT[0]:
        keys = [(T_LIGHT, 1400, fy(1.08), 1.08), (GLOVE_IN[0], 1560, fy(1.0, 0.8), 1.0), (T_PINCH[1], 1620, fy(1.1, 0.8), 1.1), (LIFT[0], 1630, fy(1.1, 0.8), 1.1)]
    else:
        wx, wy = wilt_xy(t)
        k = seg(t, LIFT[0], LIFT[0] + 0.6)
        y0 = fy(1.1, 0.8)
        cy = lerp(y0, wy - 300, ease(k))
        return lerp(1630, wx + 60, ease(k)), min(y0, max(cy, 820)), 1.1 + 0.15 * seg(t, DUNS[0], END_T)
    cx, cy, z = keyed(keys, t)
    for t0, amp in ((T_SPLAT, 10), (LAND["crumb"], 10), (LAND["peep"], 8), (LAND["dill"], 10), (T_POP, 6), (T_GASP, 8), (DUNS[0], 6)):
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
    if SLIDE[0] - 0.2 <= t < SLIDE[1]:                          # the music-box moment: a soft warm vignette
        k = math.sin(math.pi * seg(t, SLIDE[0] - 0.2, SLIDE[1]))
        g = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1200)
        g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.0); g.add_color_stop_rgba(1, 0.3, 0.15, 0.05, 0.35 * k)
        c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.18); c.fill()
    if t >= END_T - 0.45:
        wx, wy = wilt_xy(t)
        iris(c, W / 2 + (wx - cx) * Z, H / 2 + (wy - 150 - cy) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.45, END_T))))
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
