"""FRIDGE KINGDOM — Episode 35: "The Treaty". 40.0s, 1080x1920 @ 30fps.

Variant A (title card first, 2s).

Straight on from Ep 34 (door shut, dim). Tik tik from the vent, then a tiny icy fanfare: an ice slide crackles down
out of the ceiling vent and Chip comes whooshing down it, wearing Crumb's scarf and a tiny icicle crown: the Ice
King's ambassador. He skids across the frozen puddle and stops nose-to-beak with the Duck, which is already sitting
there in a party hat. TA-DA! Chip bows. He has brought a gift from the King: a small, shiny icicle crown, for Dill.
Dill wears a crown again (sniff). Grandma, still in Dill's old gold crown, nods her approval.
Party! The pickles dance, Peep and Squeak copy them a beat late, Dill and Chip and Crumb dance, and the Ice King's
big icy eye peers down through the vent and winks. The Duck bobs once to the music: the music stops dead and
everybody stares at it. Then on with the party.
The treaty: Chip breathes on the back wall and a frost drawing appears (Dill's gold crown + the King's icicle crown +
a heart). Dill's sword tip and the King's icicle finger tap it together: TINK! Cheers and confetti.
Meanwhile, down in the dark crisper drawer, Wilt, alone, scratches one last tally mark on the mural. The tally row
ends at a drawing: the Hand with a giant sponge and a trash bag full of fridge food. Wilt gulps. DUN DUN.

The Duck: at the party, wearing a tiny party hat over its turban (top shelf, x=810). Its one motion: one bob to the
music.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill,
                 INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card
from ep6 import pickle_kid
from ep8 import heart
from ep9 import fat_peep, crumb_bitten
from ep10 import VENT_X
from ep11 import wilt11, sline, scircle, glow_at, SCR
from ep12 import word, hop
from ep14 import clean_duck
from ep15 import puddle
from ep16 import keyed
from ep17 import scarf
from ep22 import squeak_duck
from ep25 import drawer_bg25, drawer_floor
from ep27 import flake
import ep29
from ep29 import king_crown, HOLE_Y
import ep30
from ep33 import fridge_set, draw_gran_at, gran_top, draw_chip_at, GR_X

DUR = 40.0
END_T = 38.5
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
ICE_B = hexc("#4DABF7")
ICE_D = hexc("#1C7ED6")
PINK = hexc("#FF8FAB")
FL = 1550                    # crisper-drawer floor

# ---------------- places (top shelf) ----------------
PEEP_X = 560
DUCK_X = 825
DI_X = 950
CR_X = 1060
CH_STOP = 690                # Chip skids to a stop here, nose-to-beak with the Duck
PEEP_HEAD = 200
SQ_S = 0.8
CHIP_H = 185
DUCK_S = 0.85

# the ice slide: a cubic from inside the vent hole down to the top shelf
SL = [(470, 110), (250, 330), (290, 720), (470, TOP - 6)]

# ---------------- timeline ----------------
T_TITLE = 2.0
# B: Chip arrives
TIKS = (2.25, 2.45)
T_TOOT = 2.7
T_GROW = (3.0, 3.6)          # the slide crackles down
T_SLIDE = (3.75, 4.75)       # Chip slides down
T_SKID = (4.75, 5.45)        # ... and skids across the puddle
T_BUMP = 5.45                # nose-to-beak with the Duck
T_TADA = 6.2
T_BOW = (7.0, 7.9)
# C: the gift
SHOT_C = 8.0
T_GIFT = 8.5                 # Chip holds up the little icicle crown
T_GASP = 9.2
T_HOP = (9.9, 10.5)          # hops up and sets it on Dill's head
T_ON = 10.45
T_PROUD = 10.9
T_SNIFF = 11.6
SHOT_G = 12.4                # Grandma close-up
T_NODS = (12.9, 13.5)
# D: the party
SHOT_D = 14.0
BEAT = 0.5
T_EYE = (16.6, 17.2)         # the Ice King's eye appears in the vent
T_WINK = 18.6
T_EYE_OUT = (19.6, 19.9)
T_DBOB = 20.3                # the Duck's one motion: one bob to the music
T_STOP = 20.5                # record scratch: everyone stares
T_RESUME = 21.45
# E: the treaty
SHOT_E = 22.0
T_MARCH = (22.1, 23.1)       # Dill marches to the wall
T_BREATH = (22.3, 23.2)      # Chip breathes frost onto the back wall
T_REVEAL = (22.8, 23.6)
T_FINGER = (23.5, 24.4)      # the King's icicle finger comes down
T_RAISE = 24.3
T_TINK = 24.9
T_CHEER = 25.25
# F/G: the crisper drawer
SHOT_F = 28.0
T_RAISE_W = 29.0
T_SCRATCH = (29.7, 30.6)     # the last tally mark
T_SIGH = 31.2
T_PAN = (32.6, 34.2)         # camera follows the tally row to the drawing
T_REVEAL_D = 34.3
T_TURN = 34.9                # Wilt turns and sees it
T_GULP = 35.7
DUNS = (37.2, 37.7)


# ======================================================================
#   helpers
# ======================================================================
def bez(p):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = SL
    q = 1 - p
    x = q ** 3 * x0 + 3 * q * q * p * x1 + 3 * q * p * p * x2 + p ** 3 * x3
    y = q ** 3 * y0 + 3 * q * q * p * y1 + 3 * q * p * p * y2 + p ** 3 * y3
    return x, y


def bez_ang(p):
    a = bez(max(0.0, p - 0.01)); b = bez(min(1.0, p + 0.01))
    return math.atan2(b[1] - a[1], b[0] - a[0])


def ice_slide(c, k):
    """The King's ice slide, grown to k (0..1) from the vent downward."""
    if k <= 0.01:
        return
    n = int(60 * k) + 2
    pts = [bez(k * i / (n - 1)) for i in range(n)]
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, col, a in ((62, INK, 1.0), (50, hexc("#D0EBFF"), 1.0), (18, WHITE, 0.75)):
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.set_source_rgba(*col, a); c.set_line_width(lw); c.stroke()
    # rail lip
    c.move_to(pts[0][0] - 16, pts[0][1])
    for p in pts[1:]:
        c.line_to(p[0] - 16, p[1] + 10)
    c.set_source_rgba(*ICE_B, 0.6); c.set_line_width(6); c.stroke()
    # frosty growing tip
    if k < 0.999:
        x, y = pts[-1]
        for j in range(6):
            a = j * 1.05 + k * 9
            ellipse(c, x + 26 * math.cos(a), y + 26 * math.sin(a), 12, 12, WHITE, stroke=False)


def party_hat(c, x, y, s, tilt, sq=1.0):
    """Tiny striped party cone on the Duck, drawn in the Duck's head frame."""
    c.save(); c.translate(x, y); c.scale(S(s) / S(sq) ** 0.5, S(s) * S(sq)); c.translate(4, -142); c.rotate(tilt)
    c.translate(20, -112); c.rotate(0.28)
    c.move_to(-30, 0); c.line_to(0, -86); c.line_to(30, 0); c.close_path()
    c.set_source_rgb(*hexc("#FF6B9A")); c.fill_preserve()
    c.save(); c.clip()
    c.set_source_rgb(*hexc("#FFD43B"))
    for k in range(4):
        c.move_to(-40, -10 - 22 * k); c.line_to(40, -24 - 22 * k); c.line_to(40, -14 - 22 * k); c.line_to(-40, 0 - 22 * k); c.close_path(); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(-30, 0); c.line_to(0, -86); c.line_to(30, 0); c.close_path(); c.stroke()
    ellipse(c, 0, -90, 12, 12, hexc("#74C0FC"), lw=4)
    c.restore()


def duck_party(c, t):
    sq = 1.0
    if T_DBOB <= t < T_DBOB + 0.3:
        sq = 1 - 0.22 * math.sin(math.pi * seg(t, T_DBOB, T_DBOB + 0.3))
    c.save(); c.translate(DUCK_X, TOP - 4); c.scale(S(1 / S(sq) ** 0.5), S(sq)); c.translate(-DUCK_X, -(TOP - 4))
    clean_duck(c, DUCK_X, TOP - 4, tilt=0.0, gaze=-0.4, s=DUCK_S, frosty=1.0)
    c.restore()
    party_hat(c, DUCK_X, TOP - 4, DUCK_S, 0.0, sq)


def icicle_crown_up(c, x, y, s, rot=0.0, shine=0.0):
    """The King's icicle crown, spikes UP, band centre at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(S(s), -S(s))
    king_crown(c, 1.0)
    c.restore()
    if shine > 0:
        star(c, x + 70 * s, y - 80 * s, 26 * shine, shine * 3, WHITE)


def draw_chip(c, t, x, y, kw, s=1.0, rot=0.0, crown_k=1.0):
    """Chip in Crumb's scarf with his tiny ambassador crown."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(-x, -y)
    draw_chip_at(c, t, x, y, kw)
    melt = kw.get("melt", 0.15)
    c.save(); c.translate(x, y - (1 - 0.55 * melt) * 22); c.scale(0.95, 0.95)
    scarf(c, 0, 80, flap=0.5 * math.sin(t * 5))
    c.restore()
    if crown_k > 0:
        icicle_crown_up(c, x + 6, y - (1 - 0.55 * melt) * CHIP_H * 1.0 + 8, 0.2 * crown_k, -0.12)
    c.restore()


def squeak_on(c, t, px, py, **kw):
    squeak_duck(c, px, py - PEEP_HEAD + 8, SQ_S, t=t, **kw)


def draw_peep(c, t, x, y, **kw):
    c.save(); c.translate(x, y); c.scale(0.9, 0.9); c.translate(-x, -y)
    fat_peep(c, x, y, 1.35, flap_t=t, **kw)
    c.restore()


def draw_pyr(c, t, look=(1, -1), arms="down", bow=0.0):
    for i in (0, 1, 2, 3, 4):
        sx, sy = ep30.slot_pos(i)
        k = ep30.PYR_K[i]
        c.save(); c.translate(sx, sy); c.scale(ep30.PK, ep30.PK)
        pickle_kid(c, 0, 0, k, look=look, arms=arms, mood="calm", bow=bow)
        c.restore()


def fridge_front(c, t):
    ep29.hole_rim(c)
    puddle(c, VENT_X + 30, TOP - 6, 320)


def dim(c, a=0.18):
    c.rectangle(-900, -900, 3800, H + 2600); c.set_source_rgba(0.05, 0.1, 0.28, a); c.fill()


def confetti(c, t, t0, x0, x1, y0, n=40):
    if t < t0:
        return
    for j in range(n):
        rnd = random.Random(j * 7 + int(t0 * 10))
        x = rnd.uniform(x0, x1) + 30 * math.sin((t - t0) * 3 + j)
        y = y0 + (t - t0) * rnd.uniform(220, 420) - rnd.uniform(0, 200)
        col = (hexc("#FF6B9A"), hexc("#FFD43B"), hexc("#74C0FC"), hexc("#69DB7C"), WHITE)[j % 5]
        c.save(); c.translate(x, y); c.rotate((t - t0) * rnd.uniform(3, 8) + j)
        c.rectangle(-9, -5, 18, 10); c.set_source_rgb(*col); c.fill()
        c.restore()


# ======================================================================
#   title card (variant A)
# ======================================================================
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#FFF4D6")); g.add_color_stop_rgb(0.45, *hexc("#74C0FC")); g.add_color_stop_rgb(1, *hexc("#0B2A5B"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    confetti(c, t, 0.0, 0, W, -200, 60)
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 330 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        c.restore()
    q = ease_out(seg(t, 0.7, 1.1))
    if q > 0:
        c.save(); c.translate(W / 2, 760 + (1 - q) * 50)
        text(c, "Episode 35:", 0, 0, 60, WHITE, olw=10)
        text(c, "The Treaty", 0, 115, 120, hexc("#D0EBFF"), outline=INK, olw=18)
        c.restore()
    # the two crowns swoop in and clink together (TINK)
    p = ease(seg(t, 0.15, 0.85))
    bump = 30 * math.sin(math.pi * seg(t, 0.85, 1.1))
    crown(c, lerp(-250, W / 2 - 190, p) - bump, 1330, 3.2, -0.18)
    icicle_crown_up(c, lerp(W + 300, W / 2 + 190, p) + bump, 1320, 0.85, 0.18)
    if t >= 0.85:
        q = seg(t, 0.85, 1.6)
        star(c, W / 2, 1220, 70 * math.sin(math.pi * min(1, q * 1.5)), t * 3, WHITE)
        heart(c, W / 2, 1150 - 120 * q, 1.6, 1 - 0.5 * q)
    k = back_out(seg(t, 1.0, 1.4))
    if k > 0:
        c.save(); c.translate(W / 2, 1560); c.scale(S(k), S(k)); text(c, "TINK!", 0, 0, 110, ICY, olw=14); c.restore()


# ======================================================================
#   B + C + D + E: the fridge
# ======================================================================
def chip_state(t):
    """-> x, y, kw, rot"""
    kw = dict(mood="happy", arms="up", melt=0.12, look=(1, 0.3))
    if t < T_SLIDE[0]:
        x, y = bez(0.0)
        return x, y - 400, kw, 0.0                         # still up in the freezer
    if t < T_SLIDE[1]:
        p = seg(t, *T_SLIDE) ** 1.6
        x, y = bez(p)
        return x, y - 8, dict(kw, mood="giggle", arms="up"), 0.25 * math.sin(bez_ang(p) - 0.0) * 0.4
    if t < T_SKID[1]:
        p = ease_out(seg(t, *T_SKID))
        return lerp(bez(1)[0], CH_STOP, p), TOP - 4, dict(kw, mood="happy", arms="out", look=(1, 0)), -0.12 * (1 - p)
    if t < T_TADA:
        mood = "eep" if t < T_BUMP + 0.5 else "shy"
        look = (1, 0) if t < T_BUMP + 0.4 else (0, 0.3)
        return CH_STOP, TOP, dict(kw, mood=mood, arms="cover" if mood == "eep" else "down", look=look, blush=1.0 if t > T_BUMP + 0.4 else 0.0), 0.0
    if t < T_BOW[0]:
        return CH_STOP, TOP, dict(kw, mood="happy", arms="up", look=(-0.5, 0)), 0.0
    if t < SHOT_C:
        b = math.sin(math.pi * seg(t, *T_BOW))
        return CH_STOP, TOP, dict(kw, mood="happy", arms="down", look=(-0.5, 0.6)), -0.0 + 0.0 * b
    if t < SHOT_D:
        kw = dict(mood="happy", arms="down", melt=0.12, look=(1, -0.6))
        if T_GIFT <= t < T_HOP[0]:
            kw.update(arms="up")
        if t < T_HOP[0]:
            return CH_STOP, TOP, kw, 0.0
        if t < T_HOP[1]:
            p = seg(t, *T_HOP)
            # up beside Dill's head and back
            x, y = hop((CH_STOP, TOP), (CH_STOP, TOP), p, 170)
            return x + 130 * math.sin(math.pi * p), y, dict(kw, arms="up", mood="giggle"), 0.15 * math.sin(math.pi * p)
        return CH_STOP, TOP, dict(kw, mood="happy", arms="down", look=(1, -0.5)), 0.0
    if t < SHOT_E:
        return 715, TOP - dance_hop(t, 1, 0) * 0.8, dance_kw(t, dict(mood="giggle", melt=0.12, look=(-0.3, 0)), "chip"), 0.08 * dance_sway(t, 0)
    kw = dict(mood="happy", arms="down", melt=0.12, look=(-0.4, -1))
    if T_BREATH[0] <= t < T_BREATH[1]:
        kw.update(mood="eep", look=(-0.4, -1))
    if t >= T_CHEER:
        kw.update(arms="up", mood="giggle")
        return CH_STOP, TOP - 40 * abs(math.sin((t - T_CHEER) * 7)), kw, 0.0
    return CH_STOP, TOP, kw, 0.0


def chip_bow_rot(t):
    if T_BOW[0] <= t < SHOT_C:
        return 0.45 * math.sin(math.pi * seg(t, *T_BOW))
    return 0.0


# ---------------- dance ----------------
def frozen(t):
    return T_STOP <= t < T_RESUME


def beat_ph(t, lag=0):
    """beat index and phase, lag in beats (copycats lag one beat)."""
    u = (t - SHOT_D) / BEAT - lag
    return int(math.floor(u)), u - math.floor(u)


def dance_hop(t, h, lag):
    if t < SHOT_D or frozen(t) or t >= SHOT_E:
        return 0.0
    i, ph = beat_ph(t, lag)
    if i < 0:
        return 0.0
    return h * 40 * math.sin(math.pi * ph)


def dance_sway(t, lag):
    if t < SHOT_D or frozen(t) or t >= SHOT_E:
        return 0.0
    i, ph = beat_ph(t, lag)
    if i < 0:
        return 0.0
    return 1 if i % 2 else -1


def dance_kw(t, kw, who, lag=0):
    i, ph = beat_ph(t, lag)
    up = (i % 2 == 0) and i >= 0 and not frozen(t)
    kw = dict(kw)
    if who == "chip":
        kw["arms"] = "up" if up else "out"
    if frozen(t):
        if who == "chip":
            kw.update(arms="down", mood="eep", look=(1, 0))
    return kw


def pickle_line(c, t):
    """the five Jar pickles dancing in a line; they look at the Duck when the music stops."""
    xs = (180, 237, 294, 351, 408)
    for j, x in enumerate(xs):
        k = ep30.PYR_K[j]
        i, ph = beat_ph(t, 0)
        hop_ = dance_hop(t, 1.0, 0)
        arms = "up" if (i + j) % 2 == 0 else "march"
        look = (1 if i % 2 else -1, -0.3)
        rot = 0.12 * dance_sway(t, 0)
        if frozen(t):
            arms, look, rot, hop_ = "down", (1, 0), 0.0, 0.0
        c.save(); c.translate(x, TOP - hop_); c.scale(ep30.PK, ep30.PK)
        pickle_kid(c, 0, 0, k, look=look, arms=arms, mood="shock" if frozen(t) else "calm", rot=rot, step=ph if not frozen(t) else 0)
        c.restore()


PARTY_PEEP = [None]


def party_people(c, t):
    """Shot D: everyone dancing."""
    fz = frozen(t)
    # Grandma on the shelf, drumming her cane
    gkw = dict(age=1.0, cane="drum" if beat_ph(t)[0] % 2 else "down", look=(1, -0.3), mood="happy", frosty=1.0)
    if fz:
        gkw.update(cane="down", look=(1, 0), mood="shock")
    draw_gran_at(c, 105, TOP - dance_hop(t, 0.4, 0), gkw)
    pickle_line(c, t)
    # Squeak and Peep copy the pickles one beat late
    i, ph = beat_ph(t, 1)
    copy_arms = "flap" if i % 2 == 0 and i >= 0 else "salute"
    pkw = dict(mood="proud", wings=copy_arms, look=(-1, -0.2))
    if fz:
        pkw = dict(mood="shock", wings="down", look=(1, 0))
    if T_EYE[0] + 0.3 <= t < T_EYE_OUT[1] and not fz:
        pkw.update(mood="love", look=(-0.3, -1))
    PARTY_PEEP[:] = [pkw]
    skw = dict(eyes="open", look=(-1, 0), beak=0.6 if ph < 0.3 and i >= 0 else 0.0, rot=0.18 * dance_sway(t, 1))
    if fz:
        skw = dict(eyes="wide", look=(1, 0))
    squeak_duck(c, 470, TOP - dance_hop(t, 1.0, 1), SQ_S, t=t, **skw)
    # Dill (icicle crown), Crumb
    di, _ = beat_ph(t, 0)
    dkw = dict(crown_on=False, mood="proud", look=(-1 if di % 2 else 1, 0), arm="up" if di % 2 == 0 else "down",
               rot=0.08 * dance_sway(t, 0))
    if fz:
        dkw = dict(crown_on=False, mood="shocked", look=(-1, 0), arm="down")
    dy = TOP - dance_hop(t, 0.8, 0)
    dill(c, DI_X, dy, **dkw)
    icicle_crown_up(c, DI_X + 4 + 25 * dkw.get("rot", 0) * 10 * 0.28, dy - 268, 0.36, 0.08 + dkw.get("rot", 0))
    ckw = dict(mood="happy", look=(-1, 0), arm="wave" if di % 2 else "wave_l", rot=0.08 * dance_sway(t, 0))
    if fz:
        ckw = dict(mood="scared", look=(-1, 0), arm="down")
    crumb_bitten(c, CR_X, TOP - dance_hop(t, 0.9, 0), 1.0, **ckw)


# ---------------- the King's eye in the vent ----------------
def king_eye(c, t):
    if not (T_EYE[0] <= t < T_EYE_OUT[1]):
        return
    k = ease(seg(t, *T_EYE)) * (1 - ease(seg(t, *T_EYE_OUT)))
    c.save()
    rrect(c, VENT_X - 166, 28, 332, 102, 14); c.clip()
    c.translate(0, -110 * (1 - k))
    g = cairo.LinearGradient(0, 20, 0, 140)
    g.add_color_stop_rgb(0, *ICE_D); g.add_color_stop_rgb(1, *ICE_B)
    c.rectangle(VENT_X - 200, 0, 400, 160); c.set_source(g); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(VENT_X - 200, 112, 400, 30); c.fill()
    ex, ey = VENT_X + 20, 84
    lx = 14 * math.sin(t * 2.2) if t < T_WINK - 0.6 else 0.0
    wink = T_WINK <= t < T_WINK + 0.45
    if wink:
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(ex - 58, ey + 4); c.curve_to(ex - 20, ey - 26, ex + 20, ey - 26, ex + 58, ey + 4); c.stroke()
        for d in (-40, 0, 40):
            c.move_to(ex + d, ey - 12); c.line_to(ex + d * 1.3, ey + 8); c.stroke()
    else:
        ellipse(c, ex, ey, 66, 40, WHITE, lw=7)
        ellipse(c, ex + lx, ey + 4, 30, 30, hexc("#A5D8FF"), lw=4)
        c.save(); c.translate(ex + lx, ey + 4); c.scale(7, 24); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*INK); c.fill()
        ellipse(c, ex + lx + 10, ey - 6, 6, 6, WHITE, stroke=False)
    # bushy frost brow
    c.move_to(ex - 90, ey - 44)
    for j in range(7):
        c.line_to(ex - 90 + j * 30 + 15, ey - 70 + (8 if j % 2 else 0) - (6 if wink else 0))
        c.line_to(ex - 90 + j * 30 + 30, ey - 48 - (6 if wink else 0))
    c.line_to(ex + 120, ey - 30); c.line_to(ex - 90, ey - 30); c.close_path()
    c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()
    if wink:
        star(c, ex + 110, ey + 70, 40 * math.sin(math.pi * seg(t, T_WINK, T_WINK + 0.45)), t * 4, WHITE)


# ---------------- the treaty: frost drawing + the King's finger ----------------
TR_C = (640, 330)


def treaty(c, t):
    k = ease(seg(t, *T_REVEAL))
    if k <= 0:
        return
    x, y = TR_C
    c.save()
    g = cairo.RadialGradient(x, y, 20, x, y, 190)
    g.add_color_stop_rgba(0, 0.92, 0.98, 1, 0.85 * k); g.add_color_stop_rgba(0.75, 0.9, 0.97, 1, 0.7 * k); g.add_color_stop_rgba(1, 0.9, 0.97, 1, 0)
    c.save(); c.translate(x, y); c.scale(1.0, 0.72); c.arc(0, 0, 200, 0, 2 * math.pi); c.restore()
    c.set_source(g); c.fill()
    glowing = t >= T_TINK
    lit = seg(t, T_TINK, T_TINK + 0.3)
    a = k
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # gold crown (Dill) on the left, icicle crown (King) on the right, a heart between and a line under both
    if glowing:
        crown(c, x - 75, y + 45, 1.1 * (1 + 0.15 * math.sin(math.pi * lit)), -0.1)
        icicle_crown_up(c, x + 85, y + 40, 0.36 * (1 + 0.15 * math.sin(math.pi * lit)), 0.1)
        heart(c, x + 5, y - 70, 1.0 + 0.3 * math.sin(math.pi * lit), 1.0)
    else:
        col = hexc("#5C7C99")
        c.set_source_rgba(*col, a); c.set_line_width(7)
        cx_, cy_ = x - 75, y + 45
        pts = [(-48, 0), (-52, -52), (-26, -24), (0, -64), (26, -24), (52, -52), (48, 0)]
        c.move_to(cx_ + pts[0][0] * 1.1, cy_ + pts[0][1] * 1.1)
        for px, py in pts[1:]:
            c.line_to(cx_ + px * 1.1, cy_ + py * 1.1)
        c.close_path(); c.stroke()
        ix, iy = x + 85, y + 40
        c.move_to(ix - 54, iy)
        for j in range(7):
            c.line_to(ix - 54 + j * 108 / 7 + 108 / 14, iy - (26, 38, 29, 43, 29, 38, 26)[j])
            c.line_to(ix - 54 + (j + 1) * 108 / 7, iy - 6)
        c.line_to(ix + 54, iy + 9); c.line_to(ix - 54, iy + 9); c.close_path(); c.stroke()
        hx, hy = x + 5, y - 70
        c.move_to(hx, hy + 22); c.curve_to(hx - 40, hy - 4, hx - 18, hy - 36, hx, hy - 14)
        c.curve_to(hx + 18, hy - 36, hx + 40, hy - 4, hx, hy + 22); c.stroke()
    c.restore()
    if glowing and t < T_TINK + 0.6:
        q = seg(t, T_TINK, T_TINK + 0.6)
        for j in range(10):
            ang = j * math.pi / 5
            star(c, x + math.cos(ang) * 200 * ease_out(q), y + math.sin(ang) * 140 * ease_out(q), 24 * (1 - q), t * 5 + j, GOLD if j % 2 else WHITE)


def finger_tip(t):
    p = ease(seg(t, *T_FINGER))
    tap = 18 * math.sin(math.pi * seg(t, T_TINK - 0.25, T_TINK + 0.05)) if t < T_TINK + 0.05 else 0.0
    up = ease(seg(t, T_CHEER + 1.2, T_CHEER + 2.2))
    return 700, lerp(40, 315, p) + tap - 120 * up


def king_finger(c, t):
    if t < T_FINGER[0]:
        return
    x, ty = finger_tip(t)
    if ty < 60:
        return
    c.save()
    c.rectangle(-500, 40, 2000, 4000); c.clip()
    wig = 0.06 * math.sin((t - T_CHEER) * 10) if t >= T_CHEER else 0.0
    c.translate(x, ty); c.rotate(wig)
    rrect(c, -46, -(ty - 20), 92, ty - 20 + 46, 46)
    g = cairo.LinearGradient(-46, 0, 46, 0)
    g.add_color_stop_rgb(0, *ICE_D); g.add_color_stop_rgb(0.5, *ICE_B); g.add_color_stop_rgb(1, *ICE_D)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-22, -(ty - 60)); c.line_to(-22, -14); c.stroke()
    # knuckle creases + frosty nail
    c.set_source_rgb(*INK); c.set_line_width(4)
    for ky in (-110, -170):
        if ky > -(ty - 40):
            c.move_to(-14, ky); c.curve_to(-4, ky + 6, 4, ky + 6, 14, ky); c.stroke()
    ellipse(c, 0, 10, 24, 18, hexc("#E7F5FF"), lw=4)
    # an icicle drip hanging from the tip
    c.move_to(-8, 30); c.line_to(0, 60); c.line_to(8, 30); c.close_path()
    c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()


def dill_E(t):
    """-> x, y, kw, sword lift"""
    if t < T_MARCH[0]:
        return DI_X, TOP, dict(crown_on=False, mood="proud", look=(-1, 0), arm="down"), 0
    if t < T_MARCH[1]:
        p = seg(t, *T_MARCH)
        return lerp(DI_X, 470, ease(p)), TOP - 20 * abs(math.sin((t - T_MARCH[0]) * 14)), \
            dict(crown_on=False, mood="proud", look=(-1, 0), arm="up", rot=0.05 * math.sin(t * 14)), 0
    kw = dict(crown_on=False, mood="proud", look=(1, -1), arm="down")
    if t >= T_RAISE:
        kw.update(arm="up")
    if t >= T_CHEER:
        kw.update(mood="proud", look=(1, -0.5))
    y = TOP
    if T_TINK - 0.25 <= t < T_TINK + 0.15:
        y = TOP - 16 * math.sin(math.pi * seg(t, T_TINK - 0.25, T_TINK + 0.15))
    if t >= T_CHEER:
        y = TOP - 30 * abs(math.sin((t - T_CHEER) * 6))
    return 470, y, kw, 0


def scene_fridge(c, t):
    fridge_set(c, t)
    ice_slide(c, ease_out(seg(t, *T_GROW)))
    fridge_front(c, t)
    if t >= SHOT_E:
        treaty(c, t)
    if SHOT_D <= t < SHOT_E:
        party_bunting(c, t)
        king_eye(c, t)
        party_people(c, t)
        cx, cy, ckw, rot = chip_state(t)
        draw_chip(c, t, cx, cy, ckw, 1.0, rot)
        draw_peep(c, t, 575, TOP - dance_hop(t, 1.0, 1), **PARTY_PEEP[0])
        duck_party(c, t)
        dim(c, 0.12)
        confetti(c, t, SHOT_D, 0, 1100, -100, 50)
        words_D(c, t)
        return
    # B, C, E: pyramid + Grandma on top, Peep (Squeak on its head), the Duck, Dill, Crumb
    pyr_look = (1, -1) if t < T_SLIDE[1] else (1, 0)
    bow = 0.5 * math.sin(math.pi * seg(t, T_BOW[0] + 0.15, T_BOW[1] + 0.1)) if t < SHOT_C else 0.0
    arms = "up" if t >= T_CHEER else "down"
    draw_pyr(c, t, pyr_look, arms, bow)
    gkw = dict(age=1.0, cane="down", look=(1, -1), mood="stern", frosty=1.0)
    if t >= T_SKID[0]:
        gkw.update(look=(1, 0))
    if t >= T_TADA:
        gkw.update(mood="happy")
    if t >= SHOT_C:
        gkw.update(look=(1, 0), mood="stern")
    if SHOT_G <= t:
        gkw.update(mood="closed" if T_NODS[0] <= t < T_NODS[1] + 0.4 else "happy")
    if t >= T_CHEER:
        gkw.update(cane="up", mood="happy")
    gy = gran_top()
    if T_NODS[0] <= t < T_NODS[1]:
        gy += 14 * abs(math.sin(math.pi * 2 * seg(t, *T_NODS)))
    draw_gran_at(c, GR_X, gy, gkw)
    # Peep + Squeak
    pk = dict(mood="happy", wings="down", look=(0, -1))
    sk = dict(eyes="open", look=(0, -1))
    if t >= TIKS[0]:
        pk.update(mood="love" if t >= T_SLIDE[0] else "happy", wings="flap" if t >= T_SLIDE[0] else "down")
        sk.update(eyes="wide", look=(-0.6, -1))
    if t >= T_SKID[0]:
        sk.update(look=(1, 0), eyes="wide"); pk.update(look=(1, 0))
    if t >= T_TADA:
        pk.update(mood="love", wings="flap"); sk.update(eyes="open", beak=0.6 if t < T_TADA + 0.4 else 0.0)
    if t >= SHOT_C:
        pk.update(mood="happy", wings="hug", look=(1, -0.3)); sk.update(look=(1, 0))
    if t >= SHOT_E:
        pk.update(mood="happy", wings="hug", look=(0.3, -1)); sk.update(look=(0.3, -1), eyes="open")
    if t >= T_CHEER:
        pk.update(mood="love", wings="flap"); sk.update(beak=0.6 if (t - T_CHEER) % 0.6 < 0.2 else 0.0)
    py = TOP - (40 * abs(math.sin((t - T_CHEER) * 7)) if t >= T_CHEER else 0)
    draw_peep(c, t, PEEP_X, py, **pk)
    squeak_on(c, t, PEEP_X, py, **sk)
    hopping = T_HOP[0] <= t < T_ON + 0.1
    if not hopping:
        draw_chip_B(c, t)
    duck_party(c, t)
    # Dill
    if t < SHOT_E:
        dkw = dict(crown_on=False, mood="sad", look=(-1, -1), arm="down")
        dy = TOP
        if t >= T_SKID[0]:
            dkw.update(mood="shocked", look=(-1, 0))
        if t >= T_TADA:
            dkw.update(mood="proud", arm="up")
        if t >= SHOT_C:
            dkw.update(mood="sad", look=(-1, 0), arm="down")
        if t >= T_GASP:
            dkw.update(mood="shocked", look=(-1, 0))
        if t >= T_PROUD:
            dkw.update(mood="proud", arm="up", look=(-1, -0.4))
            dy = TOP - 20 * math.sin(math.pi * seg(t, T_PROUD, T_PROUD + 0.3))
        dill(c, DI_X, dy, **dkw)
        if t >= T_ON:
            icicle_crown_up(c, DI_X + 4, dy - 268, 0.36, 0.08, shine=math.sin(math.pi * seg(t, T_PROUD, T_PROUD + 0.9)))
    # Crumb
    ckw = dict(mood="worried", look=(-1, -1), arm="down")
    if t >= T_SKID[0]:
        ckw.update(mood="scared", look=(-1, 0))
    if t >= T_TADA:
        ckw.update(mood="happy", arm="wave_l")
    if t >= SHOT_C:
        ckw.update(mood="sheepish", arm="down", look=(-1, 0))
    if t >= T_PROUD:
        ckw.update(mood="happy", arm="wave_l")
    if t >= SHOT_E:
        ckw.update(mood="worried", arm="down", look=(-1, -1))
    if t >= T_CHEER:
        ckw.update(mood="happy", arm="wave")
    crumb_bitten(c, CR_X, TOP, 1.0, **ckw)
    if hopping:
        draw_chip_B(c, t)
    # Dill in front for the march
    if t >= SHOT_E:
        dx, dy, dkw, _ = dill_E(t)
        dill(c, dx, dy, **dkw)
        icicle_crown_up(c, dx + 4, dy - 268, 0.36, 0.08 + dkw.get("rot", 0))
        king_finger(c, t)
    # Chip's frost breath
    if T_BREATH[0] <= t < T_BREATH[1] + 0.5:
        for j in range(14):
            s0 = (t - T_BREATH[0]) * 1.6 - j * 0.08
            if 0 <= s0 <= 1:
                bx = lerp(CH_STOP - 10, TR_C[0] + 30 * math.sin(j), s0)
                by = lerp(TOP - 140, TR_C[1] + 20, s0)
                ellipse(c, bx, by, 18 + 26 * s0, 18 + 26 * s0, (0.92, 0.98, 1.0), stroke=False)
    dim(c, 0.14)
    if t >= T_CHEER:
        confetti(c, t, T_CHEER, 150, 1100, -100, 60)
    hearts_C(c, t)
    words_BCE(c, t)


def draw_chip_B(c, t):
    cx, cy, ckw2, rot = chip_state(t)
    if t >= T_SLIDE[0]:
        c.save()
        if t < T_SLIDE[0] + 0.3:
            c.rectangle(-900, HOLE_Y - 4, 3800, 4000); c.clip()
        if t < SHOT_C and t >= T_BOW[0]:
            c.translate(cx, cy); c.rotate(-chip_bow_rot(t)); c.translate(-cx, -cy)
        crown_k = 0.0 if (SHOT_C <= t and False) else 1.0
        draw_chip(c, t, cx, cy, ckw2, 1.0, rot, crown_k)
        # the gift, held up / carried to Dill
        if SHOT_C <= t < T_ON:
            if t >= T_GIFT:
                gk = back_out(seg(t, T_GIFT, T_GIFT + 0.3))
                gx, gy = cx + 10, cy - 300
                if t >= T_HOP[0]:
                    p = ease(seg(t, *T_HOP))
                    gx, gy = lerp(cx + 10, DI_X + 4, p), lerp(cy - 300, TOP - 268, p)
                icicle_crown_up(c, gx, gy, 0.36 * gk, 0.0, shine=math.sin(math.pi * seg(t, T_GIFT, T_GIFT + 1.0)))
        c.restore()


def party_bunting(c, t):
    """A string of tiny flags (frozen pea-pod garland) hung for the party under the vent."""
    c.set_source_rgb(*INK); c.set_line_width(4)
    c.move_to(60, 200); c.curve_to(300, 290, 820, 290, 1060, 200); c.stroke()
    for j in range(14):
        p = (j + 0.5) / 14
        x = lerp(60, 1060, p)
        y = 200 + 4 * 90 * p * (1 - p) * 0.95 + 4 * math.sin(t * 3 + j)
        col = (hexc("#FF6B9A"), hexc("#FFD43B"), hexc("#74C0FC"), hexc("#69DB7C"))[j % 4]
        c.move_to(x - 22, y); c.line_to(x + 22, y); c.line_to(x, y + 40); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()


def hearts_C(c, t):
    if T_TADA <= t < T_TADA + 1.4:
        for j in range(3):
            q = seg(t, T_TADA + 0.2 * j, T_TADA + 0.2 * j + 1.0)
            if 0 < q < 1:
                heart(c, PEEP_X + (-70, 60, -10)[j], TOP - 330 - 200 * q, 0.9, 1 - q)
    if T_PROUD <= t < SHOT_G:
        q = seg(t, T_PROUD, SHOT_G)
        heart(c, (CH_STOP + DI_X) / 2, TOP - 430 - 100 * q, 1.0, 1 - q)


def words_BCE(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("tik", VENT_X - 170, 230, 70, ICY, TIKS[0], 0.8, -0.06)
    w("tik", VENT_X + 170, 230, 70, ICY, TIKS[1], 0.7, 0.06)
    w("toot-toot!", VENT_X + 40, 300, 76, GOLD, T_TOOT, 0.9, 0.04)
    w("CRACKLE", 230, 470, 60, WHITE, T_GROW[0], 0.7, -0.1)
    w("WHEEE!", 520, 330, 90, ICY, T_SLIDE[0] + 0.15, 0.9, 0.06)
    w("sssssk!", 560, TOP - 330, 64, WHITE, T_SKID[0], 0.6, -0.04)
    w("!", CH_STOP + 10, TOP - 290, 110, RED, T_BUMP, 0.6)
    w("TA-DA!", CH_STOP, TOP - 380, 110, GOLD, T_TADA, 0.9, -0.05)
    w("ooooh!", 300, TOP - 560, 70, WHITE, T_TADA + 0.35, 0.8, 0.05)
    w("ta-da!", CH_STOP + 20, TOP - 440, 72, GOLD, T_GIFT, 0.8, -0.05)
    w("GASP!", DI_X - 30, TOP - 460, 84, WHITE, T_GASP, 0.6, 0.05)
    w("plink!", DI_X + 90, TOP - 420, 62, ICY, T_ON, 0.6, 0.06)
    w("sniff.", DI_X - 120, TOP - 420, 62, WHITE, T_SNIFF, 0.8, -0.05)
    w("mm.", GR_X + 90, gran_top() - 170, 44, WHITE, T_NODS[0], 0.5, 0.05)
    w("mm!", GR_X + 95, gran_top() - 190, 44, GOLD, T_NODS[0] + 0.5, 0.6, -0.05)
    w("haaaa...", CH_STOP + 120, TOP - 300, 62, ICY, T_BREATH[0], 0.9, 0.05)
    w("TINK!", TR_C[0] + 10, TR_C[1] - 190, 110, ICY, T_TINK, 0.8, -0.04)
    w("HOORAY!", 620, TOP - 70, 100, GOLD, T_CHEER, 1.4, 0.04)


def words_D(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("wink!", VENT_X + 250, 210, 70, ICY, T_WINK, 0.8, 0.06)
    w("bop.", DUCK_X + 40, TOP - 290, 66, GOLD, T_DBOB, 0.6, -0.04)
    w("!!!", 560, TOP - 470, 110, RED, T_STOP + 0.05, 0.9)


# ======================================================================
#   F + G: the crisper drawer
# ======================================================================
TALLY_Y = (1010, 1120, 1230)
TALLY_X0 = 300
TALLY_DX = 86
LAST = (2, 7)                      # row, group of the last tally (its slash is scratched in this episode)
DRAW_C = (1380, 1010)              # the drawing


def tally_group(c, bx, y, marks=5, slash=1.0, a=0.75):
    for i in range(min(4, marks)):
        sline(c, [(bx + i * 13, y), (bx + i * 13 + 3, y + 70)], 7, a)
    if marks >= 5 and slash > 0:
        x0, y0, x1, y1 = bx - 8, y + 52, bx + 56, y + 14
        sline(c, [(x0, y0), (lerp(x0, x1, slash), lerp(y0, y1, slash))], 7, a)


def slash_pt(p):
    r, g = LAST
    bx = TALLY_X0 + g * TALLY_DX
    y = TALLY_Y[r]
    return lerp(bx - 8, bx + 56, p), lerp(y + 52, y + 14, p)


def drawing(c, t):
    """The Hand with a giant sponge and a trash bag full of fridge food."""
    x, y = DRAW_C
    glow_at(c, x, y, 380, 0.9 * seg(t, T_REVEAL_D, T_REVEAL_D + 0.5) * (0.8 + 0.2 * math.sin(t * 8)))
    c.save(); c.translate(x, y); c.scale(0.85, 0.85)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # the Hand coming down from the top
    sline(c, [(-60, -330), (-64, -170)]); sline(c, [(40, -330), (44, -170)])
    sline(c, [(-64, -170), (-120, -140), (-124, -60)])                        # thumb
    for i, fx in enumerate((-92, -50, -8, 34)):
        sline(c, [(fx, -160), (fx + 2, -70 + 8 * (i in (1, 2)))], 9)
    sline(c, [(44, -170), (60, -120)])
    # a giant sponge gripped in the fingers
    c.save(); c.translate(-30, -10); c.rotate(-0.12)
    c.rectangle(-140, -60, 280, 130); c.set_source_rgba(*SCR, 0.85); c.set_line_width(8); c.stroke()
    sline(c, [(-140, -20), (140, -20)], 6, 0.6)
    for px, py, r in ((-90, 20, 10), (-40, 40, 7), (10, 15, 12), (60, 45, 8), (100, 10, 9), (-110, 50, 6), (30, -40, 6)):
        scircle(c, px, py, r, r, 5, 0.75)
    c.restore()
    for bx, by, r in ((-200, -60, 20), (-230, 10, 14), (130, -120, 16), (-180, -130, 11)):     # soap bubbles
        scircle(c, bx, by, r, r, 5, 0.65)
    # the trash bag, bulging, with fridge food poking out of the top
    c.save(); c.translate(250, 110)
    c.move_to(-110, -40); c.curve_to(-170, 40, -150, 190, -10, 200); c.curve_to(140, 205, 170, 60, 110, -40)
    c.curve_to(60, -70, 30, -60, 20, -80); c.line_to(-20, -80); c.curve_to(-30, -60, -70, -70, -110, -40)
    c.set_source_rgba(*SCR, 0.85); c.set_line_width(8); c.stroke()
    sline(c, [(-30, -80), (-55, -120)], 7); sline(c, [(30, -80), (55, -120)], 7)              # the tie
    # a little pickle (with a crown!) and a slice of toast sticking out
    scircle(c, -70, -95, 18, 34, 6, 0.85)
    sline(c, [(-88, -128), (-92, -150), (-78, -138), (-70, -156), (-62, -138), (-48, -150), (-52, -128)], 5)
    sline(c, [(70, -40), (75, -120), (130, -120), (130, -50)], 6)
    c.arc(102, -122, 28, math.pi, 2 * math.pi); c.set_source_rgba(*SCR, 0.85); c.set_line_width(6); c.stroke()
    c.restore()
    # motion lines: down it comes
    for dx in (-210, 200):
        sline(c, [(dx, -300), (dx, -220)], 5, 0.5)
    c.restore()


def wilt_state(t):
    """-> x, ang, kw"""
    ox_off = 10
    if t < T_RAISE_W:
        return 760, 0.5, dict(look=(1, -0.6), twig=True, mood="sad")
    if t < T_SCRATCH[0]:
        p = ease(seg(t, T_RAISE_W, T_SCRATCH[0]))
        tx, ty = slash_pt(0.0)
        x = 760
        ang_t = math.atan2(ty - (FL - 226), tx - (x - ox_off))
        return x, lerp(0.5, ang_t, p), dict(look=(1, -0.6), twig=True, mood="sad")
    if t < T_SCRATCH[1] + 0.2:
        p = seg(t, *T_SCRATCH)
        tx, ty = slash_pt(p)
        jit = 3 * math.sin(t * 60)
        ang = math.asin(max(-1, min(1, (ty - (FL - 226) + jit) / 268.0)))
        x = tx - 268 * math.cos(ang) + ox_off
        return x, ang, dict(look=(1, -0.6), twig=True, mood="sad")
    tx, ty = slash_pt(1.0)
    ang_end = math.asin((ty - (FL - 226)) / 268.0)
    x_end = tx - 268 * math.cos(ang_end) + ox_off
    if t < T_SIGH + 0.6:
        return x_end, lerp(ang_end, 0.5, ease(seg(t, T_SCRATCH[1] + 0.3, T_SIGH))), dict(look=(1, -0.6), twig=True, mood="sad")
    kw = dict(look=(1, -0.6), twig=True, mood="sad")
    p = ease(seg(t, *T_PAN))
    x = lerp(x_end, 1060, p)
    if t >= T_TURN:
        kw.update(look=(1, -1), mood="shock")
    return x, 0.5, kw


def scene_drawer(c, t):
    drawer_bg25(c)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # older drawings at the left: the two Ducks and the crying king (faint)
    c.save(); c.translate(-40, 0)
    scircle(c, 160, 760, 60, 36, 6, 0.4); scircle(c, 180, 700, 30, 28, 6, 0.4)
    scircle(c, 250, 760, 60, 36, 6, 0.4); scircle(c, 270, 700, 30, 28, 6, 0.4)
    c.restore()
    # rows of tally marks, counting down to the drawing
    r_last, g_last = LAST
    for r, y in enumerate(TALLY_Y):
        for g in range(8):
            if (r, g) > LAST:
                continue
            bx = TALLY_X0 + g * TALLY_DX + (6 if r % 2 else 0)
            if (r, g) == LAST:
                p = seg(t, *T_SCRATCH)
                tally_group(c, TALLY_X0 + g * TALLY_DX, y, 5, p, 0.85)
                if T_SCRATCH[0] <= t < T_SCRATCH[1] + 0.4:
                    glow_at(c, *slash_pt(p), 70, 1.0)
            else:
                tally_group(c, bx, y, 5, 1.0, 0.6)
    # an arrow scratched from the last tally to the drawing
    ax0 = TALLY_X0 + 8 * TALLY_DX - 20
    sline(c, [(ax0, TALLY_Y[2] + 35), (1130, TALLY_Y[2] + 35)], 6, 0.55)
    sline(c, [(1100, TALLY_Y[2] + 12), (1135, TALLY_Y[2] + 35), (1100, TALLY_Y[2] + 58)], 6, 0.55)
    drawing(c, t)
    drawer_floor(c)
    x, ang, kw = wilt_state(t)
    sq = 1.0
    if T_GULP <= t < T_GULP + 0.4:
        sq = 1 - 0.12 * math.sin(math.pi * seg(t, T_GULP, T_GULP + 0.4))
    shake = 4.0 if t >= T_TURN + 0.2 else 0.0
    wilt11(c, x, FL, ang, kw["look"], twig=kw["twig"], mood=kw["mood"], sq=sq, shake=shake)
    if t >= T_GULP:                                                # sweat drop
        q = seg(t, T_GULP, T_GULP + 1.2)
        c.save(); c.translate(x + 70, FL - 230 + 60 * q)
        c.move_to(0, -18); c.curve_to(13, -2, 15, 13, 0, 18); c.curve_to(-15, 13, -13, -2, 0, -18); c.close_path()
        c.set_source_rgba(0.6, 0.84, 1.0, 1 - 0.5 * q); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.restore()
    # scratching curls
    if T_SCRATCH[0] <= t < T_SCRATCH[1]:
        sx, sy = slash_pt(seg(t, *T_SCRATCH))
        for j in range(4):
            rnd = random.Random(int(t * 30) * 4 + j)
            ellipse(c, sx + rnd.uniform(-30, 30), sy + rnd.uniform(-10, 40), 4, 4, SCR, stroke=False)
    def w(s, x_, y_, size, col, t0, d, rot=0.0):
        word(c, t, s, x_, y_, size, col, t0, t0 + d, rot)
    sx, sy = slash_pt(0.5)
    w("scritch", sx - 20, sy - 120, 56, WHITE, T_SCRATCH[0], 0.5, -0.06)
    w("scratch", sx + 40, sy - 80, 56, WHITE, T_SCRATCH[0] + 0.45, 0.5, 0.06)
    w("sigh.", x - 40, FL - 420, 60, WHITE, T_SIGH, 0.9, -0.04)
    w("gulp.", x + 160, FL - 360, 80, WHITE, T_GULP, 1.0, 0.05)
    # muffled party music notes drifting down from above
    if t < T_PAN[0]:
        for j in range(3):
            q = ((t - SHOT_F) * 0.5 + j / 3) % 1
            text(c, "~", 500 + 260 * j, 520 + 300 * q, 60, (0.8, 0.9, 1.0), olw=6)
    c.rectangle(-900, -900, 6000, 4000); c.set_source_rgba(0.02, 0.06, 0.08, 0.18); c.fill()


# ======================================================================
#   camera
# ======================================================================
GT = gran_top()


def cam(t):
    if t < SHOT_C:
        keys = [(T_TITLE, 560, 330, 1.25), (T_GROW[0], 520, 330, 1.25), (T_SLIDE[0], 480, 340, 1.25),
                (T_SKID[0], 600, 420, 1.45), (T_BUMP, 760, 450, 1.75), (T_TADA - 0.2, 760, 450, 1.75),
                (T_TADA + 0.4, 650, 300, 1.15), (SHOT_C, 650, 300, 1.15)]
    elif t < SHOT_G:
        keys = [(SHOT_C, 830, 450, 1.75), (T_GIFT, 830, 440, 1.8), (T_HOP[1], 900, 430, 1.95),
                (SHOT_G, 910, 430, 2.0)]
    elif t < SHOT_D:
        keys = [(SHOT_G, 200, GT - 90, 3.2), (SHOT_D, 200, GT - 80, 3.4)]
    elif t < SHOT_E:
        keys = [(SHOT_D, 290, 430, 1.55), (15.3, 330, 430, 1.55), (16.2, 560, 420, 1.5), (T_EYE[0] - 0.1, 580, 400, 1.45), (T_EYE[1], 570, 220, 1.75),
                (T_WINK + 0.6, 570, 220, 1.75), (T_EYE_OUT[1] + 0.1, 650, 320, 1.2), (T_DBOB - 0.1, 790, 420, 1.5),
                (T_STOP + 0.3, 800, 430, 1.6), (T_RESUME, 800, 430, 1.6), (SHOT_E, 640, 330, 1.2)]
    elif t < SHOT_F:
        keys = [(SHOT_E, 640, 350, 1.3), (T_REVEAL[1], 640, 330, 1.4), (T_TINK - 0.2, 650, 330, 1.6),
                (T_CHEER + 0.3, 650, 330, 1.15), (SHOT_F, 650, 330, 1.1)]
    else:
        keys = [(SHOT_F, 820, 1290, 1.7), (T_SCRATCH[0], 900, 1330, 1.95), (T_SIGH, 890, 1330, 1.9),
                (T_PAN[0], 900, 1300, 1.7), (T_PAN[1], 1340, 1180, 1.3), (T_TURN + 0.3, 1340, 1180, 1.3),
                (T_GULP + 0.2, 1330, 1200, 1.32), (END_T, 1360, 1110, 1.45)]
    cx, cy, z = keyed(keys, t)
    for t0, amp in ((T_BUMP, 8), (T_TINK, 10), (T_STOP, 6)):
        if t0 <= t < t0 + 0.25:
            q = amp * (1 - seg(t, t0, t0 + 0.25)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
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
        scene_fridge(c, t)
    else:
        scene_drawer(c, t)
    c.restore()
    if T_STOP <= t < T_RESUME:                       # the music stops: a little desaturating hush
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.1, 0.2, 0.12); c.fill()
    if SHOT_F <= t < SHOT_F + 0.35:                   # drop down into the drawer
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, 1 - seg(t, SHOT_F, SHOT_F + 0.35)); c.fill()
    if SHOT_F - 0.3 <= t < SHOT_F:
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, seg(t, SHOT_F - 0.3, SHOT_F)); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.18); c.fill()
    if t >= END_T - 0.4:
        iris(c, W / 2 + (DRAW_C[0] - cx) * Z, H / 2 + (DRAW_C[1] - 40 - cy) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.4, END_T))))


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
