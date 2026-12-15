"""FRIDGE KINGDOM — Episode 40: "The Rescue Plan". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open; small title banner across the top for the first 2s).

Straight on from Ep 39 (door shut, dark fridge, Crumb and Wilt tied up in the trash bag outside). Cold open mid-swing:
Dill bangs his toothpick sword on the shelf, CLANG! CLANG! The gang hurries over to him; Chip gets an idea and scrambles
up the ice slide into the freezer vent. Dill's war council: he scratches a plan on the frosty back wall with his sword
tip, hopping to reach (the door -> the Hand -> the tied bag). Everyone tilts their heads: huh? Dill: hmph.
Tik tik from the vent: Chip comes whizzing back down the ice slide with a huge icicle (the King's help), skids along
the shelf (the pickles hop over him) and presents it. Dill hoists it... and topples over backwards (THUD). From the
vent, an icy-blue ice-pop fist pokes out and gives a thumbs-up. Grandma taps her cane (tok tok), points it at Squeak,
and a lightbulb pings over her head: a thought bubble shows Squeak squeaking -> the Hand. Everyone turns to Squeak,
who puffs up proudly. They all run to the front of the shelf and line up; Squeak takes a huge breath, swelling
(drumroll)... SQUEEEEAK! Silence. THMP THMP THMP. Outside, the fridge door swings open; on top of the tied bag's knot
sits the Duck, party hat on (its one motion: it turns its head toward the fridge); the bag wriggles. Inside: light,
choir. The Hand comes down in its red-and-white striped sleeve, reaching past the shelf for the milk; HUP! HUP! HUP!
HUP!: Dill, Peep, Squeak and Chip leap onto the sleeve and cling on. Grandma salutes with her cane; the pickles wave.
The Hand rises, carrying them up. DUN DUN.

The Duck: outside, sitting on top of the trash bag's knot (party hat on). Its one motion: turning its head to the fridge.
New: `plan_strokes` (Dill's frost-wall plan, drawn stroke by stroke), `big_icicle`, `king_thumb` (the Ice King's
thumbs-up from the vent), `lightbulb`, `sleeve` (the Hand's red-and-white striped knit sleeve), Squeak swelling up.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill, crown, hand, bubble,
                 INK, GOLD, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep11 import sline, glow_at
from ep12 import word, hop
from ep14 import clean_duck
from ep16 import keyed
import ep29, ep30
from ep33 import draw_gran_at
from ep35 import party_hat, draw_peep, draw_chip, SQ_S, ice_slide, bez, bez_ang
from ep22 import squeak_duck
from ep39 import (dill_sword, kitchen, fridge_body, door39, bag_back39, bag_front39, fridge_inside, BAGX, CT, FXR)

DUR = 40.0
END_T = 38.5
T_BANNER = 2.3
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
PINKY = hexc("#FF8FAB")
POP_B = hexc("#4DABF7")
POP_D = hexc("#1C7ED6")
SLEEVE = hexc("#E03131")
SLEEVE_D = hexc("#A61E1E")
SCR = (0.92, 0.97, 1.0)
VX = ep29.VENT_X                  # freezer vent (hole at y 20..130)

# ---- where everyone stands ----
START = dict(pk=(400, 458, 516, 574, 632), gr=760, ch=905, pe=1205, di=1385)          # as Ep 39 ended
GATH = dict(pk=(540, 598, 656, 714, 772), gr=890, pe=1030, ch=1180, di=1330)         # around Dill
LINE = dict(pk=(720, 770, 820, 870, 920), gr=1010, ch=1130, pe=1255, di=1375)        # at the front, by the door
HX = 1650                         # where the Hand comes down
TIP_STOP = TOP + 700
PLAN_C = (1520, 300)              # Dill's plan on the frosty wall

# ---- timing ----
BANGS = (0.3, 0.9)                # CLANG! CLANG!
T_GATHER = (1.5, 3.0)
T_CHIP_IDEA = 1.0
T_CHIP_RUN = (1.25, 2.0)
T_CHIP_UP = (2.0, 3.6)
T_DI_TO = (3.2, 3.9)
DRAW = (4.1, 8.3)
T_DI_DOWN = (8.3, 8.6)
T_HUH = 8.8
T_HMPH = 9.5
TIKS = (10.0, 10.25)
T_SLIDE = (10.45, 11.15)
T_SKID = (11.15, 11.85)
T_TADA = 11.95
T_GRAB = 12.55
T_HOIST = (12.6, 13.0)
T_TOPPLE = (13.25, 13.65)
SHOT_VENT = 14.0
T_FIST = (14.2, 14.6)
T_THUMB = 14.75
T_FIST_OUT = (15.5, 15.85)
SHOT_GRAN = 16.0
T_TOK = (16.2, 16.55)
T_AIM = 17.0
T_BULB = 17.45
T_THINK = (17.9, 20.3)
T_TURN = 20.0
T_PROUD = 20.5
T_DI_UP = 20.2
SHOT_LINE = 22.0
T_RUN = (22.2, 24.4)
SHOT_SQ = 24.8
INHALE = (25.3, 27.8)
T_SQUEAK = 28.0
T_DEFLATE = (28.75, 29.1)
THMPS = (29.4, 29.85, 30.3)
SHOT_OUT = (30.75, 32.25)
T_DOOR = (30.85, 31.55)
T_DTURN = (31.45, 32.1)
T_LIT = 32.25
HAND_IN = (33.0, 34.3)
LEAPS = dict(di=(34.45, 34.95), pe=(34.85, 35.4), sq=(35.35, 35.8), ch=(35.75, 36.3))
RISE = (36.6, 38.6)
RISE_H = 900
DUNS = (37.0, 37.5)

# clinging spots on the sleeve (dx from HX, feet y relative to the hand tip)
CLING = dict(di=(-80, TOP + 40), ch=(85, TOP + 30), pe=(5, TOP - 230), sq=(-25, TOP - 540))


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
    text(c, "Ep. 40:  The Rescue Plan", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ======================================================================
#   new props
# ======================================================================
def _plan_strokes():
    """Dill's plan, local coords around PLAN_C: the door -> the Hand -> the tied bag (with a toast face peeking)."""
    s = []
    s.append([(-200, 110), (-200, -110), (-80, -110), (-80, 110), (-200, 110)])          # the door
    s.append([(-105, -10), (-100, 5), (-108, 12), (-112, -2), (-105, -10)])             # its handle
    s.append([(-60, 0), (-20, 0)]); s.append([(-36, -14), (-18, 0), (-36, 14)])        # arrow
    s.append([(5, -120), (5, 20), (0, 60), (14, 70), (24, 30), (32, 75), (46, 75), (52, 30), (60, 70), (74, 62),
              (78, 20), (78, -120)])                                                   # the Hand
    s.append([(100, 0), (140, 0)]); s.append([(124, -14), (142, 0), (124, 14)])         # arrow
    s.append([(185, -40), (160, 30), (165, 110), (255, 110), (262, 30), (235, -40), (185, -40)])  # the bag
    s.append([(210, -40), (190, -80), (205, -95), (212, -45)])                          # knot ears
    s.append([(214, -45), (225, -95), (240, -80), (216, -40)])
    s.append([(195, 30), (195, 70), (230, 70), (230, 30), (195, 30)])                   # Crumb inside
    s.append([(205, 45), (205, 47)]); s.append([(220, 45), (220, 47)])                 # his eyes
    return s


PSTROKES = _plan_strokes()
PLENS = [sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])) for p in PSTROKES]
PTOTAL = sum(PLENS)


def plan(c, p, glow=0.0):
    """Draw the plan up to fraction p; returns the world point the sword tip is at."""
    px, py = PLAN_C
    if glow > 0:
        glow_at(c, px + 30, py, 330, glow)
    left = p * PTOTAL
    tip = (px + PSTROKES[0][0][0], py + PSTROKES[0][0][1])
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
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
        wp = [(px + x, py + y) for x, y in out]
        if len(wp) > 1:
            sline(c, wp, 9, 0.9, SCR)
        tip = wp[-1]
    return tip


class Ctx:
    def __getattr__(self, name):
        return lambda *a, **k: None


def plan_p(t):
    return ease(seg(t, *DRAW)) if t >= DRAW[0] else 0.0


def big_icicle(c, x, y, ang, L=330):
    """A huge icicle (centre x, y), pointing along ang; thick end at the back."""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.move_to(-L / 2, -34); c.curve_to(-L / 2 - 18, -10, -L / 2 - 18, 10, -L / 2, 34)
    c.line_to(-L / 2 + 40, 26); c.line_to(L / 2, 0); c.line_to(-L / 2 + 40, -26); c.close_path()
    g = cairo.LinearGradient(0, -34, 0, 34)
    g.add_color_stop_rgb(0, *hexc("#E7F5FF")); g.add_color_stop_rgb(0.5, *hexc("#A5D8FF")); g.add_color_stop_rgb(1, *hexc("#74C0FC"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(7); c.move_to(-L / 2 + 10, -16); c.line_to(L / 2 - 90, -5); c.stroke()
    for dx in (-90, -20, 50):
        c.set_source_rgba(*hexc("#1C7ED6"), 0.4); c.set_line_width(4); c.move_to(dx, 18); c.line_to(dx + 22, 4); c.stroke()
    c.restore()


def king_thumb(c, t):
    """The Ice King's icy ice-pop fist pokes out of the vent and gives a thumbs-up."""
    if not (T_FIST[0] <= t < T_FIST_OUT[1]):
        return
    k = ease_out(seg(t, *T_FIST)) * (1 - ease(seg(t, *T_FIST_OUT)))
    th = back_out(seg(t, T_THUMB, T_THUMB + 0.3)) if t >= T_THUMB else 0.0
    y0 = 110
    yb = y0 + 230 * k
    c.save(); c.translate(VX + 10, 0)
    # the wrist: a blue ice-pop bar out of the hole
    rrect(c, -60, y0 - 40, 120, yb - y0 + 10, 30); c.set_source_rgb(*POP_D); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8); c.move_to(-36, y0 - 20); c.line_to(-36, yb - 30); c.stroke()
    # the fist
    rrect(c, -95, yb - 40, 190, 150, 52); c.set_source_rgb(*POP_B); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*INK, 0.6); c.set_line_width(5)
    for fx in (-48, 0, 48):
        c.move_to(fx, yb + 50); c.line_to(fx, yb + 105); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(9); c.move_to(-70, yb - 15); c.line_to(60, yb - 15); c.stroke()
    # the thumb: folded across, then pops straight up beside the fist
    if th <= 0:
        rrect(c, -80, yb + 10, 130, 44, 22); c.set_source_rgb(*POP_B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    else:
        c.save(); c.translate(95, yb + 40); c.rotate(lerp(-1.57, 0.0, min(1, th)) - 0.15 * (th - 1))
        rrect(c, -26, -130, 52, 150, 26); c.set_source_rgb(*POP_B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(7); c.move_to(-8, -110); c.line_to(-8, -40); c.stroke()
        c.restore()
        if t >= T_THUMB + 0.15:
            q = seg(t, T_THUMB + 0.15, T_THUMB + 0.9)
            star(c, 150, yb - 120, 40 * math.sin(math.pi * q), q * 4, WHITE)
    # frosty icicle beard drips at the wrist
    for j, dx in enumerate((-50, -15, 20, 50)):
        ln = (24 + 12 * (j % 2)) * k
        c.move_to(dx - 12, yb - 40); c.line_to(dx + 12, yb - 40); c.line_to(dx, yb - 40 + ln); c.close_path()
        c.set_source_rgb(*hexc("#D0EBFF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()
    # icy slit eyes glinting in the hole above it
    a = k
    for ex in (-48, 48):
        ellipse(c, VX + ex, 74, 30, 18, (0.6 * a + 0.02, 0.95 * a + 0.04, 1 * a + 0.1), stroke=False)
        ellipse(c, VX + ex, 74, 4, 12, INK, stroke=False)


def lightbulb(c, x, y, k, t):
    if k <= 0:
        return
    c.save(); c.translate(x, y); c.scale(S(k), S(k))
    glow_at(c, 0, -10, 170, 0.8 + 0.2 * math.sin(t * 12))
    for j in range(8):
        a = j * math.pi / 4 + 0.2
        c.set_source_rgb(*YEL); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(78 * math.cos(a), -10 + 78 * math.sin(a)); c.line_to(108 * math.cos(a), -10 + 108 * math.sin(a)); c.stroke()
    c.move_to(-26, 40); c.curve_to(-26, 10, -54, -2, -54, -36); c.curve_to(-54, -72, -26, -88, 0, -88)
    c.curve_to(26, -88, 54, -72, 54, -36); c.curve_to(54, -2, 26, 10, 26, 40); c.close_path()
    c.set_source_rgb(*hexc("#FFF3BF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_source_rgb(*hexc("#F59F00")); c.set_line_width(5)
    c.move_to(-14, 30); c.line_to(-14, -20); c.curve_to(-14, -40, 14, -40, 14, -20); c.line_to(14, 30); c.stroke()
    rrect(c, -30, 40, 60, 34, 8); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(7); c.arc(0, -36, 36, 3.5, 4.4); c.stroke()
    c.restore()


def think_icon(c, t):
    """Inside the thought bubble: Squeak squeaking -> the Hand."""
    c.save(); c.translate(-60, 50)
    squeak_duck(c, 0, 0, 0.5, t=t, eyes="shut", beak=1.0)
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in (28, 44):
        c.arc(-40, 0, r + 20, -0.9, -0.1); c.stroke()
    c.move_to(4, 6); c.line_to(32, 6); c.stroke()
    c.move_to(22, -4); c.line_to(34, 6); c.line_to(22, 16); c.stroke()
    c.save(); c.translate(80, 80); c.scale(0.13, 0.13)
    hand(c, 0, 0, 0.0)
    c.restore()


def sleeve(c, x, tip_y):
    """The Hand (ep1.hand) in a red-and-white striped knit sleeve with a ribbed cuff."""
    hand(c, x, tip_y, 0.0)
    top, cuff = tip_y - 2800, tip_y - 560
    rrect(c, x - 165, top, 330, cuff - top, 60)
    c.set_source_rgb(*SLEEVE); c.fill_preserve()
    c.save(); c.clip()
    for y in range(int(cuff) - 230, int(top), -230):
        c.rectangle(x - 200, y, 400, 90); c.set_source_rgb(*hexc("#FFF5F5")); c.fill()
    c.set_source_rgba(*SLEEVE_D, 0.35); c.set_line_width(4)
    for dx in range(-150, 160, 30):
        c.move_to(x + dx, top); c.line_to(x + dx, cuff); c.stroke()
    c.restore()
    rrect(c, x - 165, top, 330, cuff - top, 60); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    # ribbed cuff
    rrect(c, x - 178, cuff - 40, 356, 120, 36); c.set_source_rgb(*SLEEVE_D); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(5)
    for dx in range(-150, 160, 25):
        c.move_to(x + dx, cuff - 30); c.line_to(x + dx, cuff + 70); c.stroke()


def hand_tip(t):
    if t < HAND_IN[0]:
        return None
    y = lerp(-1300, TIP_STOP, ease_out(seg(t, *HAND_IN)))
    return y - RISE_H * ease(seg(t, *RISE))


# ======================================================================
#   the gang
# ======================================================================
def line_x(name, t, j=None):
    """x along gathering / lining up"""
    st = START[name] if j is None else START[name][j]
    ga = GATH[name] if j is None else GATH[name][j]
    li = LINE[name] if j is None else LINE[name][j]
    lag = 0.05 * (j or 0)
    if t < SHOT_LINE:
        return lerp(st, ga, ease(seg(t, T_GATHER[0] + lag, T_GATHER[1] + lag)))
    return lerp(ga, li, ease(seg(t, T_RUN[0] + lag, T_RUN[1] + lag)))


def walk_bob(name, t, j=0):
    lag = 0.05 * j
    for a, b in ((T_GATHER[0] + lag, T_GATHER[1] + lag), (T_RUN[0] + lag, T_RUN[1] + lag)):
        if a <= t < b:
            return 22 * abs(math.sin((t - a) * 11 + j))
    return 0.0


def hop_over_chip(x, t):
    """everyone Chip skids past hops up"""
    if not (T_SKID[0] - 0.1 <= t < T_SKID[1] + 0.2):
        return 0.0
    cx = chip_state(t)[0]
    d = abs(cx - x)
    return 70 * max(0.0, 1 - d / 110)


def gang_phase(t):
    if t < SHOT_LINE:
        return "council"
    if t < T_SQUEAK:
        return "line"
    if t < THMPS[0]:
        return "squeak"
    if t < T_LIT:
        return "thmp"
    return "lit"


def light_k(t):
    if t >= SHOT_OUT[0]:
        return ease(seg(t, T_DOOR[0], T_DOOR[1]))
    return 0.0


def draw_pickles(c, t):
    ph = gang_phase(t)
    for j in range(5):
        x = line_x("pk", t, j)
        y = TOP - walk_bob("pk", t, j) - hop_over_chip(x, t)
        k = ep30.PYR_K[j]
        look, arms, mood = (1, -0.5), "down", "calm"
        if t < T_GATHER[0]:
            look, mood = (1, -0.3), "shock" if t > BANGS[0] else "closed"
        elif T_HUH <= t < T_HMPH + 0.5:
            look, mood = (1 if j % 2 else -1, -1), "shock"
        elif T_SKID[0] - 0.1 <= t < T_TADA:
            arms, mood = "up", "shock"
        elif T_TOPPLE[0] <= t < SHOT_VENT:
            mood = "shock"
        elif T_TURN <= t < SHOT_LINE:
            look = (1, -1)
        if ph == "line" and t >= INHALE[0]:
            arms, mood, look = "up", "closed", (1, -1)
        elif ph == "squeak":
            arms, mood = "up", "closed"
        elif ph == "thmp":
            look, mood = (1, -0.2), "shock"
        elif ph == "lit":
            look, mood = (1, -1), "shock" if t < LEAPS["di"][0] else "calm"
            if t >= LEAPS["di"][0]:
                arms = "up"
                y -= 16 * abs(math.sin((t - LEAPS["di"][0]) * 8 + j))
        bow = 0.0
        c.save(); c.translate(x, y); c.scale(ep30.PK, ep30.PK)
        if T_HUH <= t < T_HMPH + 0.5:
            c.rotate(0.25 * (1 if j % 2 else -1) * ease_out(seg(t, T_HUH, T_HUH + 0.3)))
        pickle_kid(c, 0, 0, k, look=look, arms=arms, mood=mood, bow=bow)
        c.restore()


def draw_gran(c, t):
    ph = gang_phase(t)
    x = line_x("gr", t)
    y = TOP - walk_bob("gr", t, 6) - hop_over_chip(x, t)
    kw = dict(age=1.0, cane="down", look=(1, -0.6), mood="stern", frosty=1.0)
    if t < T_GATHER[0]:
        kw.update(mood="soft" if t < BANGS[0] else "shock", look=(1, -0.3))
    elif T_HUH <= t < T_HMPH + 0.6:
        kw.update(mood="stern", look=(1, -1))
    elif T_TOPPLE[0] <= t < SHOT_VENT:
        kw.update(mood="shock", look=(1, 0))
    elif SHOT_GRAN <= t < SHOT_LINE:
        if t < T_TOK[0]:
            kw.update(look=(1, 0))
        elif t < T_AIM:
            kw.update(cane="drum", look=(1, -0.5))
        else:
            kw.update(cane="aim", cane_ang=0.75, look=(1, -1), mood="happy" if t >= T_BULB else "stern")
        if t >= T_TURN + 0.4:
            kw.update(cane="down", mood="happy")
    if ph in ("line", "squeak"):
        kw.update(look=(1, -0.8), mood="stern")
        if ph == "squeak":
            kw.update(mood="shock")
    elif ph == "thmp":
        kw.update(look=(1, -0.2), mood="shock")
    elif ph == "lit":
        kw.update(look=(1, -1), mood="shock" if t < LEAPS["di"][0] else "happy")
        if t >= LEAPS["ch"][1]:
            kw.update(cane="up")                         # a salute
    if T_TOK[0] <= t < T_TOK[1]:
        y -= 0
    c.save(); c.translate(x, y); c.scale(1.35, 1.35); c.translate(-x, -y)
    draw_gran_at(c, x, y, kw)
    c.restore()
    lightbulb(c, x + 10, y - 440, back_out(seg(t, T_BULB, T_BULB + 0.3)) * (1 - seg(t, T_THINK[1] - 0.2, T_THINK[1] + 0.1)), t)


# ---- Chip ----
def chip_state(t):
    """-> x, y, kw, rot, carrying, visible"""
    kw = dict(mood="shy", arms="down", melt=0.12, look=(1, 0.3))
    if t < T_CHIP_IDEA:
        return START["ch"], TOP, dict(kw, look=(1, -0.3), mood="shy" if t < BANGS[0] else "eep"), 0.0, False, True
    if t < T_CHIP_RUN[0]:
        return START["ch"], TOP, dict(kw, mood="happy", arms="up", look=(-1, -0.6)), 0.0, False, True
    bx, by = bez(1.0)
    if t < T_CHIP_RUN[1]:
        p = seg(t, *T_CHIP_RUN)
        return lerp(START["ch"], bx + 10, ease(p)), TOP - 20 * abs(math.sin(p * 18)), dict(kw, mood="happy", arms="out", look=(-1, 0)), 0.0, False, True
    if t < T_CHIP_UP[1]:
        p = 1 - ease(seg(t, *T_CHIP_UP))
        x, y = bez(p)
        return x + 20, y - 4 - 8 * abs(math.sin(t * 20)), dict(kw, mood="happy", arms="up", look=(-0.6, -1)), bez_ang(p) + math.pi + 0.0, False, True
    if t < T_SLIDE[0]:
        x, y = bez(0.0)
        return x, y, kw, 0.0, True, False
    if t < T_SLIDE[1]:
        p = seg(t, *T_SLIDE) ** 1.5
        x, y = bez(p)
        return x, y - 8, dict(kw, mood="giggle", arms="up", look=(1, 0.3)), 0.3 * math.sin(bez_ang(p)) * 0.5, True, True
    if t < T_SKID[1]:
        p = ease_out(seg(t, *T_SKID))
        return lerp(bx, GATH["ch"], p), TOP - 4, dict(kw, mood="giggle", arms="up", look=(1, 0)), -0.12 * (1 - p), True, True
    if t < T_GRAB:
        return GATH["ch"], TOP - 30 * math.sin(math.pi * seg(t, T_TADA, T_TADA + 0.3)), dict(kw, mood="happy", arms="up", look=(1, -0.5)), 0.0, True, True
    x = line_x("ch", t)
    y = TOP - walk_bob("ch", t, 3)
    ph = gang_phase(t)
    kw.update(mood="happy", arms="down", look=(1, -0.5))
    if T_TOPPLE[0] <= t < SHOT_VENT + 0.5:
        kw.update(mood="eep", arms="cover", look=(1, 0))
    elif SHOT_GRAN <= t < SHOT_LINE:
        kw.update(mood="shy", look=(-1, -0.5) if t < T_TURN else (-1, -1))
    if ph == "line" and t >= INHALE[0]:
        kw.update(mood="eep", arms="cover", look=(1, -1))
    elif ph == "squeak":
        kw.update(mood="scared", arms="cover")
    elif ph == "thmp":
        kw.update(mood="scared", arms="down", look=(1, 0))
    elif ph == "lit":
        kw.update(mood="eep", arms="up", look=(1, -1))
    lp = LEAPS["ch"]
    if t >= lp[0]:
        return cling_or_leap("ch", t, (LINE["ch"], TOP), kw)
    return x, y, kw, 0.0, False, True


def cling_or_leap(name, t, frm, kw, frm_y_from_hand=False):
    a, b = LEAPS[name]
    tip = hand_tip(t)
    dx, cy = CLING[name]
    tx, ty = HX + dx, cy + (tip - TIP_STOP)
    sway = 0.06 * math.sin((t - b) * 5 + dx)
    if t < b:
        p = seg(t, a, b)
        x, y = hop(frm, (tx, ty), ease(p), 140)
        kw = dict(kw)
        return x, y, kw, 0.6 * math.sin(math.pi * p) * (1 if tx > frm[0] else -1), False, True
    return tx, ty, kw, sway, False, True


def draw_chipx(c, t):
    x, y, kw, rot, carry, vis = chip_state(t)
    if not vis:
        return
    if t < T_CHIP_UP[1] and t >= T_CHIP_UP[0]:
        c.save(); c.rectangle(-3000, 125, 8000, 8000); c.clip()      # vanishes up into the vent
    draw_chip(c, t, x, y, kw, 1.0, rot)
    if T_CHIP_UP[0] <= t < T_CHIP_UP[1]:
        c.restore()
    if carry and t < T_GRAB:
        big_icicle(c, x, y - 290, -0.1 + 0.05 * math.sin(t * 9), 330)


# ---- Peep + Squeak ----
def squeak_scale(t):
    if t < INHALE[0]:
        return 1.0
    if t < T_SQUEAK:
        return 1.0 + 0.75 * ease(seg(t, *INHALE))
    if t < T_DEFLATE[0]:
        return 1.85 + 0.05 * math.sin(t * 50)
    return lerp(1.85, 1.0, ease_out(seg(t, *T_DEFLATE)))


def peep_state(t):
    ph = gang_phase(t)
    x = line_x("pe", t)
    y = TOP - walk_bob("pe", t, 2) - hop_over_chip(x, t)
    pkw = dict(mood="blink", wings="down", look=(1, -0.3))
    skw = dict(eyes="open", look=(1, -0.3), beak=0.0)
    if t < T_GATHER[0]:
        pkw.update(mood="shock" if t >= BANGS[0] else "blink", look=(1, 0))
        skw.update(eyes="wide" if t >= BANGS[0] else "shut", look=(1, 0))
    elif DRAW[0] <= t < T_HUH:
        pkw.update(mood="happy", look=(1, -1)); skw.update(look=(1, -1))
    elif T_HUH <= t < T_HMPH + 0.6:
        pkw.update(mood="blink", look=(1, -1)); skw.update(eyes="wide", look=(-1, -1))
    elif T_SKID[0] - 0.1 <= t < T_TADA:
        pkw.update(mood="shock", wings="flap"); skw.update(eyes="wide")
    elif T_TADA <= t < T_TOPPLE[0]:
        pkw.update(mood="happy", look=(1, -0.6)); skw.update(look=(1, -0.6))
    elif T_TOPPLE[0] <= t < SHOT_VENT + 0.5:
        pkw.update(mood="shock", wings="hug", look=(1, 0)); skw.update(eyes="wide", look=(1, 0))
    elif SHOT_GRAN <= t < SHOT_LINE:
        pkw.update(mood="happy", look=(-1, -0.4)); skw.update(look=(-1, 0))
        if t >= T_AIM:
            skw.update(eyes="wide", look=(-1, -0.3))
        if t >= T_TURN:
            pkw.update(mood="love", look=(0, -1)); skw.update(eyes="open", look=(0, 0))
        if t >= T_PROUD:
            skw.update(eyes="shut", beak=0.35)                 # proudly puffed up
    if ph == "line":
        pkw.update(mood="proud", wings="flap" if t < T_RUN[1] else "down", look=(1, -0.3))
        if t >= INHALE[0]:
            pkw.update(mood="shock", wings="hug", look=(0, -1))
            skw.update(eyes="shut", beak=0.0, look=(0, 0))
    elif ph == "squeak":
        pkw.update(mood="shock", wings="hug", look=(0, -1))
        skw.update(eyes="shut" if t < T_SQUEAK + 0.6 else "wide", beak=1.0 if t < T_DEFLATE[0] else 0.0)
    elif ph == "thmp":
        pkw.update(mood="shock", wings="hug", look=(1, 0)); skw.update(eyes="wide", look=(1, 0))
    elif ph == "lit":
        pkw.update(mood="shock", wings="down", look=(1, -1)); skw.update(eyes="wide", look=(1, -1))
    return x, y, pkw, skw


def draw_peepx(c, t):
    x, y, pkw, skw = peep_state(t)
    rot = 0.0
    sq_on = True
    if t >= LEAPS["pe"][0]:
        pkw = dict(pkw, mood="proud" if t >= LEAPS["pe"][1] else "shock", wings="hug")
        x, y, _, rot, _, _ = cling_or_leap("pe", t, (LINE["pe"], TOP), pkw)
    if T_SQUEAK <= t < T_DEFLATE[0]:
        x += 4 * math.sin(t * 60)
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    draw_peep(c, t, x, y, **pkw)
    hx, hy = x, y - 192
    if t < LEAPS["sq"][0]:
        k = squeak_scale(t)
        c.save(); c.translate(hx, hy); c.scale(k, k); c.translate(-hx, -hy)
        squeak_duck(c, hx, hy, SQ_S, t=t, **skw)
        c.restore()
        if INHALE[0] <= t < T_SQUEAK:                          # breath being sucked in
            q = ((t - INHALE[0]) * 2.2) % 1
            for j in range(5):
                a = j * 2 * math.pi / 5 + 0.4
                r = lerp(320, 110, q) * k ** 0.3
                c.set_source_rgba(1, 1, 1, 0.7 * (1 - q)); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(hx + r * math.cos(a), hy - 80 + r * math.sin(a))
                c.line_to(hx + (r + 60) * math.cos(a), hy - 80 + (r + 60) * math.sin(a)); c.stroke()
    c.restore()
    if t >= LEAPS["sq"][0]:
        a, b = LEAPS["sq"]
        tip = hand_tip(t)
        dx, cy = CLING["sq"]
        tx, ty = HX + dx, cy + (tip - TIP_STOP)
        if t < b:
            p = seg(t, a, b)
            sx, sy = hop((hx, hy), (tx, ty), ease(p), 120)
            squeak_duck(c, sx, sy, SQ_S, t=t, eyes="wide", look=(0, -1), rot=0.5 * math.sin(math.pi * p))
        else:
            squeak_duck(c, tx, ty, SQ_S, t=t, eyes="open", look=(-1, 0.3), rot=0.06 * math.sin(t * 5))
    if T_SQUEAK <= t < T_DEFLATE[0] + 0.3:                     # the shock rings
        q0 = t - T_SQUEAK
        for j in range(4):
            q = (q0 * 1.6 - j * 0.22)
            if 0 < q < 1:
                r = 80 + 900 * q
                c.arc(hx, hy - 90 * 1.8, r, 0, 2 * math.pi)
                c.set_source_rgba(1, 1, 1, 0.75 * (1 - q)); c.set_line_width(18 * (1 - q) + 3); c.stroke()


# ---- Dill ----
def dill_sword_k(t):
    return keyed([(0.0, 0.55), (BANGS[0], 0.0), (0.55, 0.95), (BANGS[1], 0.0), (1.25, 1.0)], t)[0]


def dill_draw(c, t):
    ph = gang_phase(t)
    if t < 1.25:
        k = dill_sword_k(t)
        dill_sword(c, START["di"], TOP, k, mood="angry", look=(1, 0.4))
        return
    if t < T_DI_TO[0]:
        x = START["di"]
        dill_sword(c, x, TOP, 1.0, mood="angry", look=(-1, 0), glint=0.0)
        return
    tip0 = (PLAN_C[0] + PSTROKES[0][0][0], PLAN_C[1] + PSTROKES[0][0][1])
    if t < DRAW[0]:
        p = ease(seg(t, *T_DI_TO))
        tx, ty = tip0
        x1, y1 = tx - 122, min(TOP, ty + 413)
        x, y = hop((START["di"], TOP), (x1, y1), p, 60)
        dill_sword(c, x, y, 1.0, mood="proud", look=(0.4, -1))
        return
    if t < DRAW[1]:
        tx, ty = plan(Ctx(), plan_p(t))
        jit = 4 * math.sin(t * 50)
        x, y = tx - 122, min(TOP, ty + 413 + jit)
        dill_sword(c, x, y, 1.0, mood="angry", look=(0.4, -1))
        return
    tx, ty = plan(Ctx(), 1.0)
    xe, ye = tx - 122, min(TOP, ty + 413)
    if t < T_DI_DOWN[1]:
        p = seg(t, *T_DI_DOWN)
        x, y = hop((xe, ye), (GATH["di"], TOP), ease(p), 40)
        dill(c, x, y, mood="proud", look=(-1, -0.3), arm="down", crown_on=False)
        return
    if t < T_GRAB:
        x = GATH["di"]
        if t < T_HMPH:
            dill(c, x, TOP, mood="proud", look=(-1, 0), arm="up", crown_on=False)
        elif t < TIKS[0]:
            dill(c, x, TOP, mood="angry", look=(-1, 0), arm="cross", crown_on=False)
        else:
            dill(c, x, TOP, mood="shocked", look=(-1, -0.2), arm="down", crown_on=False)
        return
    # the icicle
    x = GATH["di"]
    if t < T_TOPPLE[0]:
        p = ease_out(seg(t, *T_HOIST))
        wob = 0.12 * math.sin((t - T_HOIST[0]) * 14) * p
        dill(c, x, TOP, mood="proud" if t < T_HOIST[1] + 0.1 else "shocked", look=(0, -1), arm="reach", crown_on=False, rot=wob,
             sq=1 - 0.08 * p)
        big_icicle(c, x + 30 + 300 * math.sin(wob), TOP - 300 - 30 * p, wob * 1.5, 330)
        return
    if t < T_DI_UP:
        p = back_out(seg(t, *T_TOPPLE))
        rot = 1.45 * min(1.05, p)
        dill(c, x, TOP, mood="shocked" if t < T_TOPPLE[1] else "frozen", look=(0, 0), arm="reach", crown_on=False, rot=rot)
        if t >= T_TOPPLE[1]:
            for j in range(3):
                a = t * 5 + j * 2.1
                star(c, x + 250 + 50 * math.cos(a), TOP - 120 + 16 * math.sin(a), 15, t * 4 + j, YEL)
        return
    # back up and in the line
    if t < SHOT_LINE:
        p = back_out(seg(t, T_DI_UP, T_DI_UP + 0.3))
        dill(c, x, TOP - 30 * math.sin(math.pi * seg(t, T_DI_UP, T_DI_UP + 0.3)), mood="shocked", look=(-1, -0.5),
             arm="down", crown_on=False, rot=1.45 * (1 - min(1, p)))
        return
    if t < LEAPS["di"][0]:
        xx = line_x("di", t)
        y = TOP - walk_bob("di", t, 4)
        mood, look, arm = "angry", (-1, -0.5), "down"
        if t < T_RUN[1]:
            arm = "up"
        elif ph == "line" and t >= INHALE[0]:
            mood, look = "frozen", (-1, -0.8)
        if ph == "squeak":
            mood, arm = "frozen", "reach"
        elif ph == "thmp":
            mood, look = "shocked", (1, 0)
        elif ph == "lit":
            mood, look = "angry", (1, -1)
        dill(c, xx, y, mood=mood, look=look, arm=arm, crown_on=False)
        return
    x, y, _, rot, _, _ = cling_or_leap("di", t, (LINE["di"], TOP), {})
    dill(c, x, y, mood="angry", look=(0, -1), arm="reach", crown_on=False, rot=rot)


def draw_lying_icicle(c, t):
    if T_TOPPLE[0] <= t:
        p = seg(t, *T_TOPPLE)
        if p < 1:
            x = lerp(GATH["di"] + 30, GATH["di"] + 330, ease(p))
            y = lerp(TOP - 330, TOP - 30, p * p)
            big_icicle(c, x, y, lerp(0.0, 0.05, p), 330)
        else:
            big_icicle(c, GATH["di"] + 330, TOP - 30, 0.05, 330)


def draw_gang(c, t):
    draw_pickles(c, t)
    draw_gran(c, t)
    draw_lying_icicle(c, t)
    if t < LEAPS["di"][0]:
        draw_chipx(c, t)
        draw_peepx(c, t)
        dill_draw(c, t)


def draw_clingers(c, t):
    """in front of the sleeve: everyone who has leapt"""
    if t >= LEAPS["di"][0]:
        dill_draw(c, t)
        draw_peepx(c, t)
        draw_chipx(c, t)


# ======================================================================
#   scenes
# ======================================================================
def scene_inside(c, t):
    fridge_inside(c, t)
    ice_slide(c, 1.0)
    ep29.hole_rim(c)
    king_thumb(c, t)
    plan(c, plan_p(t), 0.8 * math.sin(math.pi * seg(t, DRAW[1], DRAW[1] + 1.2)) + 0.5 * math.sin(math.pi * seg(t, T_THINK[0], T_THINK[1])))
    if T_CHIP_UP[0] <= t < T_SLIDE[0] or T_SLIDE[0] <= t < T_SKID[1]:
        pass
    draw_gang(c, t)
    lk = light_k(t)
    c.rectangle(-3000, -3000, 8000, 8000); c.set_source_rgba(0.03, 0.06, 0.2, 0.42 * (1 - lk)); c.fill()
    g = cairo.RadialGradient(1100, TOP - 200, 50, 1100, TOP - 200, 900)
    g.add_color_stop_rgba(0, 0.6, 0.75, 1.0, 0.16 * (1 - lk)); g.add_color_stop_rgba(1, 0.6, 0.75, 1.0, 0.0)
    c.rectangle(-3000, -3000, 8000, 8000); c.set_source(g); c.fill()
    if lk > 0:
        c.rectangle(-3000, -3000, 8000, 8000); c.set_source_rgba(1.0, 0.95, 0.8, 0.12 * lk); c.fill()
        for j in range(6):
            x = 2300 - 260 * j
            c.move_to(x, -800); c.line_to(x + 150, -800); c.line_to(x - 420, TOP + 600); c.line_to(x - 640, TOP + 600); c.close_path()
            c.set_source_rgba(1, 0.98, 0.85, 0.08 * lk); c.fill()
    tip = hand_tip(t)
    if tip is not None:
        sleeve(c, HX, tip)
    draw_clingers(c, t)
    if T_THINK[0] <= t < T_THINK[1]:
        k = back_out(seg(t, T_THINK[0], T_THINK[0] + 0.35)) * (1 - ease(seg(t, T_THINK[1] - 0.25, T_THINK[1])))
        gx = GATH["gr"]
        for j, (dx, dy, r) in enumerate(((60, -400, 16), (100, -470, 24))):
            if k > 0.2 * j:
                ellipse(c, gx + dx, TOP + dy, r * S(k), r * S(k), WHITE, lw=5)
        bubble(c, gx + 200, TOP - 650, 1.5 * k, lambda cc: think_icon(cc, t))
    words_inside(c, t)


def scene_outside(c, t):
    """Cutaway: the fridge door swings open; the Duck on top of the tied bag turns its head."""
    c.save(); c.rectangle(-3000, -3000, FXR + 3000, 7000); c.clip()
    fridge_inside(c, t)
    ice_slide(c, 1.0)
    ep29.hole_rim(c)
    plan(c, 1.0)
    draw_gang(c, t)
    c.rectangle(-3000, -3000, FXR + 3000, 7000); c.set_source_rgba(1.0, 0.95, 0.8, 0.16 * light_k(t)); c.fill()
    c.restore()
    kitchen(c, t)
    fridge_body(c)
    # the tied bag, wriggling (Crumb and Wilt inside)
    wob = 0.04 * math.sin(t * 7) * (1 if int(t * 2) % 2 else 0.4)
    c.save(); c.translate(BAGX, CT); c.rotate(wob); c.translate(-BAGX, -CT)
    bag_back39(c, BAGX, 1.0)
    bag_front39(c, BAGX, 1.0 + 0.02 * math.sin(t * 9), 1.0, t, 1.0, 1.0)
    # the Duck, perched on the knot
    p = ease(seg(t, *T_DTURN)) if t >= T_DTURN[0] else 0.0
    gaze = lerp(0.6, -1.0, p)
    tilt = -0.15 * p
    dx, dy = BAGX + 4, DUCK_Y
    clean_duck(c, dx, dy, tilt=tilt, gaze=gaze, s=0.62, frosty=1.0)
    party_hat(c, dx, dy, 0.62, tilt)
    c.restore()
    th = math.pi / 2 * ease(seg(t, *T_DOOR))
    if th < math.pi / 2 - 0.01:
        door39(c, th, t)
    if t >= T_DOOR[0]:                                     # light spilling out of the opening
        lk = light_k(t)
        g = cairo.LinearGradient(FXR, 0, FXR + 900, 0)
        g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.35 * lk); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.0)
        c.move_to(FXR, TOP - 900); c.line_to(FXR + 900, TOP - 1200); c.line_to(FXR + 900, CT + 300); c.line_to(FXR, TOP + 700); c.close_path()
        c.set_source(g); c.fill()
    w = lambda s, x, y, size, col, t0, d, rot=0.0: word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("creeeak", BAGX - 40, DUCK_Y - 200, 60, WHITE, T_DTURN[0] + 0.05, 0.8, -0.05)
    w("mmf! mmf!", BAGX - 60, CT - 200, 60, WHITE, SHOT_OUT[0] + 0.1, 0.8, 0.05)


DUCK_Y = CT - 470 - 150 + 30          # on top of the knot


# ======================================================================
#   words
# ======================================================================
def words_inside(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    for k, b in enumerate(BANGS):
        w("CLANG!", START["di"] + 250, TOP - 140 - 60 * k, 100, YEL, b, 0.45, -0.06 + 0.12 * k)
    w("!", START["ch"], TOP - 330, 110, RED, T_CHIP_IDEA, 0.45, 0.08)
    w("scrabble", 520, 330, 60, ICY, T_CHIP_UP[0] + 0.1, 0.8, -0.1)
    w("squeak squeak", 1360, 120, 60, ICY, DRAW[0] + 0.2, 1.2, -0.04)
    w("scritch!", 1500, 150, 60, ICY, DRAW[0] + 2.2, 0.8, 0.05)
    w("ta-da!", 1330, 60, 80, YEL, DRAW[1] + 0.05, 0.7, -0.05)
    w("huh?", 750, TOP - 330, 96, WHITE, T_HUH, 0.75, -0.06)
    w("?", GATH["gr"], TOP - 470, 110, WHITE, T_HUH + 0.15, 0.7, 0.1)
    w("?", GATH["pe"] + 40, TOP - 480, 110, WHITE, T_HUH + 0.3, 0.6, -0.1)
    w("hmph!", GATH["di"], TOP - 400, 90, WHITE, T_HMPH, 0.7, -0.05)
    w("tik", VX - 60, 210, 70, ICY, TIKS[0], 0.4, -0.08)
    w("tik", VX + 80, 230, 70, ICY, TIKS[1], 0.4, 0.08)
    w("wheee!", 330, 430, 84, YEL, T_SLIDE[0] + 0.05, 0.8, -0.06)
    w("hup!", 650, TOP - 260, 66, WHITE, T_SKID[0] + 0.1, 0.4, 0.05)
    w("hup!", GATH["gr"], TOP - 400, 66, WHITE, T_SKID[0] + 0.35, 0.4, -0.05)
    w("ta-da!", GATH["ch"], TOP - 520, 90, YEL, T_TADA, 0.6, 0.05)
    w("ooh!", GATH["di"] + 30, TOP - 420, 84, WHITE, T_GRAB, 0.5, -0.05)
    w("wobble", GATH["di"] + 80, TOP - 560, 66, WHITE, T_HOIST[1], 0.4, 0.06)
    w("THUD!", GATH["di"] + 220, TOP - 260, 110, WHITE, T_TOPPLE[1], 0.6, -0.06)
    w("tik!", VX + 230, 300, 84, ICY, T_THUMB, 0.6, 0.06)
    w("tok", GATH["gr"] + 40, TOP + 20, 70, WHITE, T_TOK[0], 0.3, -0.06)
    w("tok", GATH["gr"] + 80, TOP + 20, 70, WHITE, T_TOK[0] + 0.35, 0.3, 0.06)
    w("ding!", GATH["gr"] - 150, TOP - 520, 80, YEL, T_BULB, 0.6, -0.05)
    w("!!", GATH["pe"], TOP - 440, 110, RED, T_TURN + 0.05, 0.45, 0.06)
    w("ahem.", GATH["pe"] + 60, TOP - 470, 70, WHITE, T_PROUD + 0.1, 0.7, 0.05)
    w("tip tap tip tap", 1000, TOP + 110, 60, WHITE, T_RUN[0] + 0.2, 1.4, -0.03)
    w("hhhhhhhhh...", LINE["pe"], TOP - 640, 70, WHITE, INHALE[0] + 0.3, 1.6, -0.04)
    w("SQUEEEEAK!!", 1150, TOP - 560, 130, YEL, T_SQUEAK, 0.85, -0.05)
    w("THMP", 1380, TOP - 520, 100, WHITE, THMPS[0], 0.4, -0.06)
    w("THMP", 1240, TOP - 430, 110, WHITE, THMPS[1], 0.4, 0.06)
    w("THMP!", 1340, TOP - 560, 130, WHITE, THMPS[2], 0.45, -0.04)
    w("aaaahhh~", 1250, -40, 84, YEL, T_LIT + 0.05, 1.0, -0.04)
    for k, nm in enumerate(("di", "pe", "sq", "ch")):
        a = LEAPS[nm][0]
        w("HUP!", HX - 200 + 90 * (k % 2), TOP - 380 - 70 * k, 96, YEL, a, 0.4, 0.07 * (1 if k % 2 else -1))


# ======================================================================
#   camera
# ======================================================================
def cam(t):
    if t < 1.4:
        keys = [(0.0, START["di"] + 80, 560, 1.6), (1.4, START["di"] + 60, 540, 1.55)]
    elif t < T_DI_TO[0]:
        keys = [(1.4, 900, 460, 1.12), (T_DI_TO[0], 1010, 460, 1.22)]
    elif t < T_HUH:
        keys = [(T_DI_TO[0], 1250, 380, 1.2), (DRAW[0], 1330, 360, 1.3), (DRAW[1], 1340, 370, 1.32), (T_HUH, 1300, 400, 1.2)]
    elif t < TIKS[0]:
        keys = [(T_HUH, 1050, 450, 1.2), (TIKS[0], 1060, 450, 1.25)]
    elif t < T_SLIDE[0]:
        keys = [(TIKS[0], VX - 30, 260, 1.45), (T_SLIDE[0], VX - 30, 270, 1.45)]
    elif t < T_SKID[1]:
        x, y = chip_state(t)[:2]
        k = seg(t, T_SLIDE[0], T_SLIDE[0] + 0.3)
        return lerp(VX - 30, x + 100, k), lerp(270, min(y, TOP) - 220, k), 1.25
    elif t < SHOT_VENT:
        keys = [(T_SKID[1], GATH["ch"] + 100, TOP - 220, 1.25), (T_GRAB, GATH["di"] + 20, TOP - 260, 1.3), (T_TOPPLE[1], GATH["di"] + 100, TOP - 220, 1.25),
                (SHOT_VENT, GATH["di"] + 100, TOP - 220, 1.3)]
    elif t < SHOT_GRAN:
        keys = [(SHOT_VENT, VX + 40, 300, 1.4), (T_THUMB, VX + 50, 300, 1.55), (SHOT_GRAN, VX + 50, 300, 1.6)]
    elif t < T_THINK[0]:
        keys = [(SHOT_GRAN, GATH["gr"] + 70, TOP - 250, 1.45), (T_THINK[0], GATH["gr"] + 90, TOP - 300, 1.35)]
    elif t < T_TURN:
        keys = [(T_THINK[0], GATH["gr"] + 130, TOP - 360, 1.3), (T_TURN, GATH["gr"] + 130, TOP - 360, 1.35)]
    elif t < SHOT_LINE:
        keys = [(T_TURN, GATH["pe"] + 40, TOP - 280, 1.5), (SHOT_LINE, GATH["pe"] + 40, TOP - 280, 1.6)]
    elif t < SHOT_SQ:
        keys = [(SHOT_LINE, 1000, 460, 1.2), (SHOT_SQ, 1100, 460, 1.25)]
    elif t < T_SQUEAK:
        keys = [(SHOT_SQ, LINE["pe"], TOP - 330, 1.45), (INHALE[0], LINE["pe"], TOP - 340, 1.5), (T_SQUEAK, LINE["pe"], TOP - 400, 1.75)]
    elif t < THMPS[0]:
        keys = [(T_SQUEAK, 1100, 430, 1.1), (THMPS[0], 1110, 430, 1.15)]
    elif t < SHOT_OUT[0]:
        keys = [(THMPS[0], 1100, 460, 1.25), (SHOT_OUT[0], 1120, 460, 1.3)]
    elif t < SHOT_OUT[1]:
        keys = [(SHOT_OUT[0], 1930, DUCK_Y + 300, 1.35), (T_DTURN[0], 2080, DUCK_Y + 200, 1.7), (SHOT_OUT[1], 2140, DUCK_Y + 150, 2.0)]
    elif t < HAND_IN[0]:
        keys = [(SHOT_OUT[1], 1200, 460, 1.25), (HAND_IN[0], 1250, 450, 1.2)]
    elif t < RISE[0]:
        keys = [(HAND_IN[0], 1300, 430, 1.1), (HAND_IN[1], 1420, 420, 1.15), (LEAPS["ch"][1], 1520, 380, 1.2), (RISE[0], 1530, 380, 1.22)]
    else:
        tip = hand_tip(t)
        dy = tip - TIP_STOP
        cy = 380 + dy * 0.75
        return 1560, cy, 1.22 + 0.2 * seg(t, RISE[0], END_T)
    cx, cy, z = keyed(keys, t)
    shakes = [(BANGS[0], 10), (BANGS[1], 10), (T_TOPPLE[1], 10), (T_SQUEAK, 14), (THMPS[0], 10), (THMPS[1], 12), (THMPS[2], 16)]
    for t0, amp in shakes:
        if t0 <= t < t0 + 0.3:
            q = amp * (1 - seg(t, t0, t0 + 0.3)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z


def clingers_xy(t):
    tip = hand_tip(t) or TIP_STOP
    return HX, TOP - 200 + (tip - TIP_STOP)


# ======================================================================
def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    cx, cy, Z = cam(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    if SHOT_OUT[0] <= t < SHOT_OUT[1]:
        scene_outside(c, t)
    else:
        scene_inside(c, t)
    c.restore()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.18); c.fill()
    if T_SQUEAK <= t < T_SQUEAK + 0.12:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    if t >= END_T - 0.45:
        x, y = clingers_xy(t)
        iris(c, W / 2 + (x - cx) * Z, H / 2 + (y - cy) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.45, END_T))))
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
