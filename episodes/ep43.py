"""FRIDGE KINGDOM — Episode 43: "Wilt's Secret". 40.0s, 1080x1920 @ 30fps.

Variant A (2s "FRIDGE KINGDOM" title card first).

Straight on from Ep 42, inside the shut bin. Total dark: just everyone's eyes, shuffling. Then Peep's eggshell helmet
starts to glow (it caught the last of the light, hmmm...), and everyone huddles round it (ooooh...). Slip clears his
throat, takes off his stem-hat and, with a look at Wilt (who nods), tells the story. Sepia flashback, "the LAST
clean-out": the pink glove drops a fresh, bright-green Wilt over the rim, where the Duck sits watching. Wilt lands on the
peels, scared and alone, until Slip slides over and tips his hat... and Wilt slips on Slip (FWIP! BONK). They laugh;
they become friends (music box, hearts). Then Wilt climbs a hanging twine all the way up the steel wall, one day at a
time: day and night flicker past, a tally mark scratches onto the wall for every day, and Wilt's bright edges slowly
go brown. At the top it waves goodbye; the Duck turns its head to it (its one motion); far below, Slip waves back.
Back in the glow: Wilt nods slowly (sigh...). Its thought bubble: the tally rows it kept in the crisper drawer, counting
the days, until the glove came again. Crumb hugs Wilt (awww); Wilt pats him with its floppy top; Slip dabs a tear with
his hat, and Peep copies with a wing. Then: LURCH! The whole bin rocks. The floor heaves, everyone stumbles together,
the lid swings open, the steel walls slide away below them: they are inside the bin bag, and someone is lifting it
out. The bag's neck gathers above them in a striped sleeve's fist. DUN DUN.

The Duck: in the flashback, sitting on the bin's rim years ago. Its one motion: it turns its head to Wilt.
New: `liner` (the bin bag rising and gathering over them), `twine`, `tally_wall`, `glow_helmet`, partial-sepia
flashback (`old_film`), fresh-green Wilt (`wilt_fresh`, browning 0..1).
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
import numpy as np
from animate import heart
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill, bubble,
                 INK, GOLD, W, H, FPS, S)
from ep2 import end_card
from ep9 import crumb_bitten
import ep11
from ep11 import wilt11
from ep12 import word, hop
from ep14 import clean_duck
from ep35 import party_hat, draw_peep, draw_chip, SQ_S
from ep22 import squeak_duck
from ep36 import sudsy, bubbles, glove
from ep39 import sud_visor
from ep40 import sleeve
from ep30 import ripple
from ep42 import (slip, bin_inside, torn_bag, paper_ball, yogurt_cup, peel_pile, junk, stars_over,
                  FL, X0, X1, RIM, BAN, STEM)

DUR = 40.0
END_T = 38.5
T_TITLE = 2.0
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
PINKY = hexc("#FF8FAB")
WARM = (1.0, 0.86, 0.5)
SUD_S = 1.0

# ---- timing ----
# A: dark, then the glow
T_GLOW0 = 3.0            # helmet flickers
T_GLOW1 = 4.3            # fully lit
T_OOH = 4.6
T_AHEM = 5.6
HAT_OFF = (6.2, 6.8)
T_ASK = 6.9              # Slip looks at Wilt
T_NOD0 = 7.2             # Wilt nods: go on
T_STORY = 7.75           # Slip spreads his arms
T_RIP1 = 8.05            # ripple into the flashback (peak at +0.25)
FB0, FB1 = 8.3, 17.55    # the flashback
T_RIP2 = 17.3
# flashback beats
FB_DROP = 9.15           # the glove lets go
FB_LAND = 9.85
FB_SLIP_IN = (10.9, 11.8)
FB_TIP = (11.8, 12.35)
FB_STEP = (12.35, 12.6)
FB_FWIP = 12.6
FB_BONK = 13.0
FB_LAUGH = (13.25, 14.1)
FB_FRIENDS = (14.1, 15.0)
FB_GO = (15.0, 15.4)      # Wilt hops to the twine
CLIMB = (15.4, 16.6)
FB_WAVE = (16.65, 17.55)
T_DUCKTURN = 16.75
# C: back in the glow
T_BACK = 17.55
NOD = (18.0, 19.4)
T_SIGH = 18.3
BUB = (19.5, 23.4)
T_OHH = 22.6
HUG_WALK = (23.5, 24.2)
HUG = (24.2, 29.9)
T_PAT = 24.8
T_HATDAB = (26.3, 27.6)
T_PEEPDAB = (27.0, 28.2)
T_CHIPMELT = 25.4
T_SUDPOP = 28.4
# D: the lift
T_LURCH = 30.0
T_LURCH2 = 31.3
ROCK = (30.0, 33.2)
LID_OPEN = (32.9, 33.5)
RISE = (33.3, 35.6)
GATHER = (33.8, 36.4)
T_UP = 33.5
DUNS = (37.0, 37.5)

# positions
HUD = dict(su=165, wi=330, cr=590, ch=780, di=940, sl=1140)     # the huddle
E42 = dict(su=125, wi=260, cr=640, ch=790, di=930, sl=480)      # where Ep 42 left them (eyes)
TIGHT = dict(su=230, wi=400, cr=590, ch=745, di=860, sl=1030)    # squeezed together when the bin lurches
WI_HUG = 360
CR_HUG = 520
TWINE_X = 1290
FB_DUCK_X = 1080
FB_WILT_X = 560
FB_SLIP_X = 760


# ======================================================================
#   title card (variant A)
# ======================================================================
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 1380, 40, W / 2, 1380, 1500)
    g.add_color_stop_rgb(0, *hexc("#FFE8A3")); g.add_color_stop_rgb(0.3, *hexc("#8C6A3A")); g.add_color_stop_rgb(1, *hexc("#15120E"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 330 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else WHITE, olw=22)
        c.restore()
    q = ease_out(seg(t, 0.7, 1.1))
    if q > 0:
        c.save(); c.translate(W / 2, 760 + (1 - q) * 50)
        text(c, "Episode 43:", 0, 0, 60, WHITE, olw=10)
        text(c, "Wilt's Secret", 0, 125, 118, YEL, outline=INK, olw=20)
        c.restore()
    # Wilt and Slip, side by side in the glow
    c.save(); c.translate(0, 0)
    wilt11(c, 400, 1720, 0.5 + 0.15 * math.sin(t * 3), (1, -0.2), mood="shy", blush=0.6)
    slip(c, 690, 1720, 1.0, face=-1, mood="sly", look=(-1, 0), arms="tip", t=t, hat=(30 * abs(math.sin(t * 2)), -0.2, 0))
    c.restore()


# ======================================================================
#   props
# ======================================================================
def twine(c, top_y, bot_y, t, sway=0.0):
    """A length of kitchen twine hanging from the rim."""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((16, INK), (9, hexc("#E9D8A6"))):
        c.move_to(TWINE_X, top_y)
        c.curve_to(TWINE_X + 30 * sway, lerp(top_y, bot_y, 0.35), TWINE_X - 20 * sway, lerp(top_y, bot_y, 0.7), TWINE_X + 10 * sway, bot_y)
        c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    c.set_source_rgba(*hexc("#B08D57"), 0.9); c.set_line_width(3)
    for k in range(int((bot_y - top_y) / 60)):
        y = top_y + 30 + k * 60
        c.move_to(TWINE_X - 4, y); c.line_to(TWINE_X + 4, y + 14); c.stroke()
    # the knot on the rim
    ellipse(c, TWINE_X, top_y, 18, 14, hexc("#E9D8A6"), lw=5)


def tally_wall(c, n):
    """Tally marks scratched into the steel beside the twine, n of them (groups of five)."""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(int(n)):
        grp, j = divmod(k, 5)
        x0 = TWINE_X + 70
        y0 = lerp(FL - 300, RIM + 220, grp / 3)
        for lw, cc in ((9, hexc("#2B2F33")), (4, hexc("#E9ECEF"))):
            c.set_source_rgb(*cc); c.set_line_width(lw)
            if j < 4:
                c.move_to(x0 + j * 20, y0); c.line_to(x0 + j * 20 + 4, y0 + 70)
            else:
                c.move_to(x0 - 12, y0 + 52); c.line_to(x0 + 80, y0 + 16)
            c.stroke()


def glow_pos(t):
    """World position of Peep's glowing helmet."""
    x, y = peep_feet(t)
    return x + 6, y - 150


def glow_k(t):
    if t < T_GLOW0:
        return 0.0
    if t < T_GLOW0 + 0.6:       # flicker
        return 0.25 * (0.5 + 0.5 * math.sin((t - T_GLOW0) * 40)) * seg(t, T_GLOW0, T_GLOW0 + 0.2)
    return lerp(0.25, 1.0, ease(seg(t, T_GLOW0 + 0.6, T_GLOW1))) * (1 + 0.04 * math.sin(t * 9))


def glow_helmet(c, t):
    """A warm halo around Peep's helmet (drawn over everything, additive-looking)."""
    k = glow_k(t)
    if k <= 0.01:
        return
    x, y = glow_pos(t)
    g = cairo.RadialGradient(x, y, 10, x, y, 260 * k + 20)
    g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.55 * k); g.add_color_stop_rgba(0.35, 1, 0.9, 0.55, 0.25 * k)
    g.add_color_stop_rgba(1, 1, 0.9, 0.55, 0)
    c.arc(x, y, 280 * k + 20, 0, 2 * math.pi); c.set_source(g); c.fill()
    for j in range(6):
        a = t * 0.8 + j * math.pi / 3
        r = 130 + 20 * math.sin(t * 3 + j)
        star(c, x + r * math.cos(a), y + 0.6 * r * math.sin(a), 10 * k * (0.6 + 0.4 * math.sin(t * 5 + j)), a, (1, 0.95, 0.7))


# ======================================================================
#   fresh Wilt (the flashback)
# ======================================================================
FRESH = (hexc("#8CE99A"), hexc("#40C057"), hexc("#51CF66"))
OLD = (ep11.PALE, ep11.PALE_D, ep11.BROWN)


def wilt_fresh(c, x, y, brown, **kw):
    """Wilt as it was, bright green; brown 0..1 walks its colours back to today's."""
    def mix(a, b):
        return tuple(lerp(a[i], b[i], brown) for i in range(3))
    save = (ep11.PALE, ep11.PALE_D, ep11.BROWN)
    ep11.PALE, ep11.PALE_D = mix(FRESH[0], OLD[0]), mix(FRESH[1], OLD[1])
    ep11.BROWN = mix(FRESH[2], hexc("#7A5A2A"))
    try:
        wilt11(c, x, y, **kw)
    finally:
        ep11.PALE, ep11.PALE_D, ep11.BROWN = save


# ======================================================================
#   present-day characters
# ======================================================================
def squeeze_x(name, t):
    """x during the huddle / lurch, before the hug changes Crumb and Wilt."""
    if t < T_GLOW1:
        return lerp(E42[name], HUD[name], ease(seg(t, 2.3 + 0.15 * list(HUD).index(name), T_GLOW1)))
    x = HUD[name]
    if name == "cr" and t >= HUG_WALK[0]:
        x = lerp(HUD["cr"], CR_HUG, ease(seg(t, *HUG_WALK)))
    if name == "wi" and t >= HUG_WALK[0]:
        x = lerp(HUD["wi"], WI_HUG, ease(seg(t, *HUG_WALK)))
    if t >= T_LURCH2:
        base = CR_HUG if name == "cr" else (WI_HUG if name == "wi" else HUD[name])
        x = lerp(base, TIGHT[name], ease(seg(t, T_LURCH2, T_LURCH2 + 1.2)))
    return x + tilt_slide(t) * (1.0 if name != "su" else 0.6)


def rock_ang(t):
    """How the whole bin tips (radians)."""
    a = 0.0
    if ROCK[0] <= t < ROCK[1]:
        p = seg(t, *ROCK)
        a += 0.09 * math.sin(p * 2 * math.pi * 2.2) * (1 - 0.5 * p)
    if t >= RISE[0]:
        a += 0.05 * math.sin((t - RISE[0]) * 2.6) * ease(seg(t, RISE[0], RISE[0] + 1))
    return a


def tilt_slide(t):
    return -260 * rock_ang(t)


def jolt(t):
    """Vertical jolt: everyone gets thrown up a little."""
    y = 0.0
    for t0, h in ((T_LURCH, 70), (T_LURCH2, 50), (RISE[0], 40)):
        if t0 <= t < t0 + 0.45:
            y += h * math.sin(math.pi * seg(t, t0, t0 + 0.45))
    return y


def scared(t):
    return t >= T_LURCH


def look_up(t):
    return t >= T_UP


def crumb_xy(t):
    x = squeeze_x("cr", t)
    y = FL - jolt(t) - (22 * abs(math.sin(t * 10)) if HUG_WALK[0] <= t < HUG_WALK[1] else 0)
    return x, y


def peep_feet(t):
    x, y = crumb_xy(t)
    return x, y - 286 * 0.97


def draw_crumb(c, t):
    x, y = crumb_xy(t)
    kw = dict(mood="worried", look=(1, -0.3), arm="down")
    if t < T_GLOW1:
        kw.update(mood="scared", look=(0, -1))
    elif t < T_STORY:
        kw.update(mood="sheepish", look=(0, -1))
        if t >= T_AHEM:
            kw.update(mood="worried", look=(1, 0))
        if t >= T_ASK:
            kw.update(look=(-1, 0))
    elif t < NOD[0]:
        kw.update(mood="worried", look=(1, 0))
    elif t < HUG_WALK[0]:
        kw.update(mood="worried", look=(-1, 0))
        if t >= BUB[0]:
            kw.update(look=(-1, -0.6))
        if t >= T_OHH:
            kw.update(mood="sheepish", look=(-1, 0))
    elif t < T_LURCH:
        kw.update(mood="sheepish", look=(-1, 0), arm="none")
    if scared(t):
        kw.update(mood="scared", look=(0, -1) if look_up(t) else (1, 0), arm="wave" if t < RISE[0] else "down")
    crumb_bitten(c, x, y, 1.0, **kw)
    # hugging arms around Wilt
    if HUG[0] <= t < T_LURCH:
        wx = squeeze_x("wi", t)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dy in (-150, -115):
            for lw, col in ((22, INK), (12, hexc("#C27C3E"))):
                c.move_to(x - 90, y + dy); c.curve_to(x - 150, y + dy - 30, wx + 40, y + dy - 40, wx + 10, y + dy + 10)
                c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()


def draw_peep_sq(c, t):
    x, y = peep_feet(t)
    pkw = dict(mood="blink", wings="down", look=(0, 0))
    if t < T_GLOW1:
        pkw.update(mood="shock", look=(0, -1))
    elif t < T_STORY:
        pkw.update(mood="proud", look=(0, -1))
        if t >= T_AHEM:
            pkw.update(mood="happy", look=(1, 0))
    elif t < HUG[0]:
        pkw.update(mood="happy", look=(-1, 0))
        if t >= T_OHH:
            pkw.update(mood="love")
    elif t < T_LURCH:
        pkw.update(mood="love", wings="hug", look=(-1, 0.5))
        if T_PEEPDAB[0] <= t < T_PEEPDAB[1]:
            pkw.update(mood="blink", wings="salute", look=(1, 0))
    if scared(t):
        pkw.update(mood="shock", wings="flap" if t < T_LURCH + 0.6 or T_LURCH2 <= t < T_LURCH2 + 0.6 else "hug",
                   look=(0, -1) if look_up(t) else (0, 0))
    hop_y = 40 * math.sin(math.pi * seg(t, T_LURCH, T_LURCH + 0.5)) if T_LURCH <= t < T_LURCH + 0.5 else 0
    draw_peep(c, t, x, y - hop_y, **pkw)
    if T_PEEPDAB[0] + 0.2 <= t < T_PEEPDAB[1]:
        q = seg(t, T_PEEPDAB[0] + 0.2, T_PEEPDAB[1])
        drop(c, x - 40, y - 120 + 60 * q, 1 - q)
    skw = dict(eyes="open", look=pkw["look"])
    if pkw["mood"] == "shock":
        skw["eyes"] = "wide"
    squeak_duck(c, x, y - 192 - hop_y * 1.4, SQ_S, t=t, **skw)


def drop(c, x, y, a):
    if a <= 0:
        return
    c.save(); c.translate(x, y)
    c.move_to(0, -14); c.curve_to(10, 0, 10, 12, 0, 14); c.curve_to(-10, 12, -10, 0, 0, -14); c.close_path()
    c.set_source_rgba(*ICY, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()


def wilt_now(t):
    """-> ang, look, mood, blush"""
    ang, look, mood, blush = 0.5, (1, 0), "sad", 0.0
    if t < T_GLOW1:
        mood, look = "shock", (1, -1)
    elif t < T_STORY:
        look = (1, -0.5)
        if t >= T_AHEM:
            look = (1, 0)
        if t >= T_ASK:
            mood, look = "shy", (1, 0.4)
        if T_NOD0 <= t < T_NOD0 + 0.5:
            ang = 0.5 + 0.35 * math.sin(math.pi * seg(t, T_NOD0, T_NOD0 + 0.5))
    elif t < NOD[0]:
        mood, look = "sad", (1, 0)
    elif t < HUG[0]:
        mood, look = "sad", (0, 0.6)
        if t < NOD[1]:
            q = seg(t, *NOD)
            ang = 0.5 + 0.35 * abs(math.sin(q * 2 * math.pi))
        if t >= BUB[0]:
            look = (0.3, -0.8)
        if t >= HUG_WALK[0]:
            look = (1, 0)
    elif t < T_LURCH:
        mood, look, blush = "shy", (1, -0.3), 0.8
        if t >= T_PAT:
            ang = -0.3 + 0.45 * math.sin((t - T_PAT) * 7)
    if scared(t):
        mood, look, blush = "shock", (0, -1) if look_up(t) else (1, 0), 0.0
        ang = 0.3 if t < RISE[0] else -0.6
    return ang, look, mood, blush


def draw_wilt_now(c, t):
    x = squeeze_x("wi", t)
    ang, look, mood, blush = wilt_now(t)
    wilt11(c, x, FL - jolt(t) * 0.8, ang, look, mood=mood, blush=blush)


def draw_dill_now(c, t):
    x = squeeze_x("di", t)
    y = FL - jolt(t)
    kw = dict(mood="proud", look=(-1, 0), arm="down", crown_on=False)
    if t < T_GLOW1:
        kw.update(mood="shocked", look=(-1, -1))
    elif t < T_STORY:
        kw.update(mood="shocked", look=(-1, -0.5))
        if t >= T_AHEM:
            kw.update(mood="angry", look=(1, 0), arm="cross")
        if t >= T_ASK:
            kw.update(look=(-1, 0))
    elif t < HUG[0]:
        kw.update(mood="sad", look=(-1, 0))
        if t >= BUB[0]:
            kw.update(mood="sad", look=(-1, -0.6))
    elif t < T_LURCH:
        kw.update(mood="smug", look=(-1, 0), arm="cross")
        if 27.4 <= t < 28.4:
            kw.update(mood="sad", look=(1, 0.3), arm="up")
    if scared(t):
        kw.update(mood="scared", look=(0, -1) if look_up(t) else (-1, 0), arm="reach" if t < T_LURCH + 0.7 else "down")
    dill(c, x, y, rot=rock_ang(t) * 0.5, **kw)
    if 27.5 <= t < 28.4:
        q = seg(t, 27.5, 28.4)
        drop(c, x + 30, y - 200 + 60 * q, 1 - q)


def draw_chip_now(c, t):
    x = squeeze_x("ch", t)
    y = FL - jolt(t) * 1.1
    kw = dict(mood="happy", arms="down", melt=0.18, look=(-1, 0))
    if t < T_GLOW1:
        kw.update(mood="scared", arms="cover", look=(0, -1))
    elif t < T_STORY:
        kw.update(mood="eep", look=(-1, -0.6))
        if t >= T_AHEM:
            kw.update(mood="shy", look=(1, 0))
        if t >= T_ASK:
            kw.update(look=(-1, 0))
    elif t < HUG[0]:
        kw.update(mood="shy", look=(-1, 0))
        if t >= BUB[0]:
            kw.update(look=(-1, -0.6))
    elif t < T_LURCH:
        kw.update(mood="happy", arms="out", look=(-1, 0), blush=1.0,
                  melt=lerp(0.18, 0.34, ease(seg(t, T_CHIPMELT, T_CHIPMELT + 1.2))))
    if scared(t):
        kw.update(mood="scared", arms="up", look=(0, -1) if look_up(t) else (-1, 0), melt=0.3)
    draw_chip(c, t, x, y, kw, 1.0, rock_ang(t))


def draw_sud_now(c, t):
    x = squeeze_x("su", t)
    yc = FL - 120 * SUD_S - jolt(t) * 0.7
    kw = dict(eyes=1.0, grin=0.0, look=(1, 0))
    if t < T_GLOW1:
        kw.update(look=(1, -0.6))
    elif t < T_STORY:
        kw.update(grin=1.0 if t < T_AHEM else 0.0, look=(1, -0.3))
    elif t < HUG[0]:
        kw.update(look=(1, 0))
    elif t < T_LURCH:
        kw.update(grin=1.0, look=(1, 0))
    sq = 1.0
    if T_LURCH <= t < T_LURCH + 0.4:
        sq = 1 - 0.25 * math.sin(math.pi * seg(t, T_LURCH, T_LURCH + 0.4))
    sudsy(c, x, yc, SUD_S, eyes=kw["eyes"], grin=kw["grin"], look=kw["look"], sq=sq, t=t, blink=(int(t * 10) % 37 == 0))
    if t >= T_UP + 0.2:
        sud_visor(c, x, yc, SUD_S, ease_out(seg(t, T_UP + 0.2, T_UP + 0.5)), t)
    if HUG[0] + 0.5 <= t < T_LURCH:
        bubbles(c, t, x, yc - 60, n=5, spread=130, t0=HUG[0], rise=300, rate=0.7)


def slip_now(t):
    d = dict(face=-1, mood="sly", look=(-1, 0), arms="flop", arms_b=None, arms_k=0.0, rot=0.0, hat=(0, 0, 0), sq=1.0,
             cape_flow=0.0, tremble=0.0)
    x = squeeze_x("sl", t)
    if t < T_GLOW1:
        d.update(mood="gasp", look=(-1, -1))
    elif t < T_AHEM:
        d.update(mood="sly", look=(-1, -0.3))
    elif t < HAT_OFF[0]:
        d.update(mood="squint", arms="flop", arms_b="chin", arms_k=ease(seg(t, T_AHEM, T_AHEM + 0.3)))
        x -= 90 * ease(seg(t, T_AHEM, T_AHEM + 0.5))
    elif t < T_STORY:
        x -= 90
        p = ease(seg(t, *HAT_OFF))
        d.update(mood="sly", arms="flop", arms_b="tip", arms_k=p, hat=(60 * p, -0.5 * p, 30 * p))
        if t >= T_ASK:
            d.update(look=(-1, 0.2))
    elif t < T_BACK:
        x -= 90
        p = ease(seg(t, T_STORY, T_STORY + 0.3))
        d.update(mood="grin", arms="flop", arms_b="wide", arms_k=p, hat=(60, -0.5, 30))
    else:
        x -= 90 * (1 - ease(seg(t, T_BACK, T_BACK + 0.6)))
        d.update(mood="sly", look=(-1, 0.3))
        if T_HATDAB[0] <= t < T_HATDAB[1]:
            q = seg(t, *T_HATDAB)
            k = math.sin(math.pi * q)
            d.update(mood="chuckle" if q > 0.2 else "sly", arms="flop", arms_b="chin", arms_k=k,
                     hat=(40 * k, -1.0 * k, -40 * k))
        if t >= BUB[0] and t < HUG[0]:
            d.update(look=(-1, -0.6))
    if scared(t):
        d.update(mood="gasp", look=(0, -1) if look_up(t) else (-1, 0), arms="gasp", hat=(20 * abs(math.sin(t * 9)), 0.2, 0),
                 rot=rock_ang(t) * 0.8)
    d.update(x=x, y=FL - jolt(t))
    return d


def draw_slip_now(c, t):
    d = slip_now(t)
    x, y = d.pop("x"), d.pop("y")
    slip(c, x, y, t=t, **d)
    if T_HATDAB[0] + 0.3 <= t < T_HATDAB[1]:
        q = seg(t, T_HATDAB[0] + 0.3, T_HATDAB[1])
        drop(c, x - 50, y - 130 + 70 * q, 1 - q)


# ---- eyes in the dark ----
def eye_pair(c, x, y, r, look, blink=0.0, lid=0.0):
    ry = r * 1.15 * (1 - 0.92 * blink)
    if ry < 1:
        return
    for ex in (-r * 1.25, r * 1.25):
        ellipse(c, x + ex, y, r, ry, (0.96, 0.96, 0.9), stroke=False)
        c.save(); c.translate(x + ex, y); c.scale(r, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.save(); c.clip()
        ellipse(c, x + ex + r * 0.45 * look[0], y + r * 0.3 * look[1] + 2, r * 0.45, r * 0.5, INK, stroke=False)
        if lid > 0:
            c.rectangle(x + ex - r - 2, y - ry - 2, 2 * r + 4, 2 * ry * lid); c.set_source_rgb(*hexc("#5C4A0F")); c.fill()
        c.restore()


def dark_eyes(c, t, alpha):
    if alpha <= 0.01:
        return
    c.push_group()
    hx, hy = peep_feet(t)
    rows = [("wi", FL - 150, 26), ("sl", FL - 157, 34), ("cr", FL - 160, 29), ("ch", FL - 150, 22), ("di", FL - 205, 32),
            ("su", FL - 150, 34)]
    for j, (n, y, r) in enumerate(rows):
        x = squeeze_x(n, t)
        tb = 2.3 + j * 0.27
        bl = math.sin(math.pi * seg(t, tb, tb + 0.2)) if tb <= t < tb + 0.2 else 0.0
        look = (math.sin(t * 2 + j * 2) * 0.8, 0)
        if t >= T_GLOW0:
            gx, gy = glow_pos(t)
            look = (max(-1, min(1, (gx - x) / 200)), -0.8)
        eye_pair(c, x, y, r, look, bl, 0.5 if n == "sl" else 0.0)
    eye_pair(c, hx, hy - 120, 30, (0, -1) if t >= T_GLOW0 else (0.5 * math.sin(t * 3), 0))
    eye_pair(c, hx, hy - 272, 20, (0, -1) if t >= T_GLOW0 else (-0.5 * math.sin(t * 3), 0))
    c.pop_group_to_source(); c.paint_with_alpha(alpha)


# ======================================================================
#   the bag lifting out
# ======================================================================
def rise(t):
    return 2100 * ease(seg(t, *RISE))


def lid_k(t):
    """0 = shut (ep 42's end), 1 = open again."""
    return ease(seg(t, *LID_OPEN))


NECK_Y1 = FL - 1080


def liner_geom(t):
    g = ease(seg(t, *GATHER))
    mid = 640
    neck_y = lerp(RIM - 700, NECK_Y1, g)
    neck_w = lerp(1500, 90, g)
    side_in = lerp(-260, 120, g)
    return g, mid, neck_y, neck_w, side_in


def liner_path(c, mid, neck_y, neck_w, side_in):
    c.move_to(X0 + side_in, FL + 40)
    c.curve_to(X0 + side_in - 60, FL - 700, mid - neck_w / 2 - 260, neck_y + 380, mid - neck_w / 2, neck_y)
    c.line_to(mid + neck_w / 2, neck_y)
    c.curve_to(mid + neck_w / 2 + 260, neck_y + 380, X1 - side_in + 60, FL - 700, X1 - side_in, FL + 40)
    c.close_path()


def liner(c, t):
    """The black bin bag: its sides come up around the gang and gather overhead into a striped sleeve's fist."""
    g, mid, neck_y, neck_w, side_in = liner_geom(t)
    if g <= 0:
        return
    # the far wall of the bag, behind everyone (fades in over the steel and the light)
    c.save()
    liner_path(c, mid, neck_y, neck_w, side_in); c.clip()
    back = cairo.RadialGradient(mid, neck_y + 250, 40, mid, neck_y + 250, 1500)
    back.add_color_stop_rgb(0, *hexc("#6C757D")); back.add_color_stop_rgb(0.35, *hexc("#3A4046")); back.add_color_stop_rgb(1, *hexc("#1A1D20"))
    c.rectangle(-4000, -6000, 9000, 12000); c.set_source(back); c.paint_with_alpha(ease(seg(g, 0.0, 0.6)))
    # folds radiating from the neck
    c.set_source_rgba(1, 1, 1, 0.12 * g); c.set_line_width(16)
    for k in range(7):
        sx = lerp(X0 - 200, X1 + 200, k / 6)
        c.move_to(mid + (sx - mid) * 0.04, neck_y + 10); c.curve_to(mid + (sx - mid) * 0.3, neck_y + 500, sx, FL - 500, sx, FL + 200)
        c.stroke()
    c.restore()
    # the sides of the bag (opaque, outside the mouth)
    c.save()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.rectangle(-4000, -6000, 9000, 6000 + FL + 40)
    liner_path(c, mid, neck_y, neck_w, side_in)
    pg = cairo.LinearGradient(X0, 0, X1, 0)
    for s_, col in ((0, "#0F1113"), (0.3, "#2B3035"), (0.55, "#3A4046"), (0.8, "#22272B"), (1, "#0F1113")):
        pg.add_color_stop_rgb(s_, *hexc(col))
    c.set_source(pg); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(12)
    liner_path(c, mid, neck_y, neck_w, side_in); c.stroke()
    # the last chink of kitchen light at the neck
    ow = max(neck_w * 0.5, 30)
    ellipse(c, mid, neck_y + 8, ow, 20 + 10 * (1 - g), (1, 0.96, 0.82), lw=6)
    c.move_to(mid - ow, neck_y + 10); c.line_to(mid + ow, neck_y + 10); c.line_to(mid + ow * 2.5, FL - 200); c.line_to(mid - ow * 2.5, FL - 200)
    c.close_path(); c.set_source_rgba(1, 0.96, 0.82, 0.10 + 0.08 * g); c.fill()
    # the fist + striped sleeve gathering the neck
    if g > 0.45:
        k = ease(seg(g, 0.45, 1.0))
        tip = neck_y + lerp(-1100, 120, k)
        c.save(); c.translate(mid, tip); c.scale(0.8, 0.8); c.translate(-mid, -tip)
        sleeve(c, mid, tip)
        c.restore()


def world(c, t):
    r = rise(t)
    c.save(); c.translate(0, r)
    # the lid opens back up as the bag is lifted
    lk = lid_k(t)
    bin_inside(c, t, lk if lk > 0.01 else 0.0)
    c.restore()
    if r < 50:
        torn_bag(c)
        junk(c)
    peel_pile(c, t)
    yogurt_cup(c, 1450, FL - 300)
    paper_ball(c, 1390, FL + 20, 1.0)
    liner(c, t)
    draw_sud_now(c, t)
    draw_wilt_now(c, t)
    draw_crumb(c, t)
    draw_chip_now(c, t)
    draw_dill_now(c, t)
    draw_slip_now(c, t)
    draw_peep_sq(c, t)
    effects_now(c, t)


def wilt_bubble(c, t):
    if not (BUB[0] <= t < BUB[1] + 0.3):
        return
    s = 2.1 * back_out(seg(t, BUB[0], BUB[0] + 0.35)) * (1 - ease(seg(t, BUB[1], BUB[1] + 0.3)))
    x = squeeze_x("wi", t) + 300
    y = FL - 760

    def icon(cc):
        # tally rows (the crisper mural), filling in
        n = int(lerp(0, 22, seg(t, BUB[0] + 0.3, BUB[0] + 2.2)))
        cc.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(n):
            grp, j = divmod(k, 5)
            row, col = divmod(grp, 3)
            x0 = -88 + col * 48
            y0 = -58 + row * 44
            cc.set_source_rgb(*hexc("#2F9E44")); cc.set_line_width(4)
            if j < 4:
                cc.move_to(x0 + j * 8, y0); cc.line_to(x0 + j * 8 + 2, y0 + 28)
            else:
                cc.move_to(x0 - 6, y0 + 22); cc.line_to(x0 + 34, y0 + 6)
            cc.stroke()
        # ...then the glove
        q = back_out(seg(t, BUB[0] + 2.4, BUB[0] + 2.8))
        if q > 0:
            cc.save(); cc.translate(62, 20); cc.scale(S(0.12 * q), S(0.12 * q)); cc.rotate(0.3)
            glove(cc, 0, 300, 0.2)
            cc.restore()
            star(cc, 70, -50, 14 * q, t * 2, hexc("#FF6B6B"))

    bubble(c, x, y, s, icon)
    for j, (dx, dy, r) in enumerate(((-150, 210, 18), (-200, 300, 12))):
        if s > 0.5:
            ellipse(c, x + dx, y + dy, r, r, WHITE, lw=4)


def effects_now(c, t):
    if HUG[0] + 0.3 <= t < T_LURCH:
        for j in range(4):
            q = ((t - HUG[0]) * 0.6 + j / 4) % 1
            heart(c, (CR_HUG + WI_HUG) / 2 + 130 * (j - 1.5), FL - 560 - 220 * q, 1.0, 1 - q)
    if T_CHIPMELT <= t < T_CHIPMELT + 1.6:
        q = ((t - T_CHIPMELT) * 1.5) % 1
        drop(c, HUD["ch"] - 30, FL - 40 + 30 * q, 1 - q)


def words_now(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("hmmmm...", 590, FL - 720, 76, WARM, T_GLOW0 + 0.1, 1.1, -0.04)
    w("ooooh...", 800, FL - 620, 90, WHITE, T_OOH, 1.0, 0.05)
    w("ahem.", HUD["sl"] - 60, FL - 480, 80, WHITE, T_AHEM, 0.6, 0.06)
    w("?", HUD["wi"] + 10, FL - 330, 90, WHITE, T_ASK + 0.05, 0.35, -0.06)
    w("nod.", HUD["wi"] + 40, FL - 370, 70, WHITE, T_NOD0 + 0.05, 0.5, 0.06)
    w("sigh...", WI_HUG - 20, FL - 380, 80, ICY, T_SIGH, 1.2, -0.05)
    w("ohhh...", 860, FL - 540, 84, WHITE, T_OHH, 0.9, 0.05)
    w("awww!", (CR_HUG + WI_HUG) / 2 + 60, FL - 820, 110, PINKY, HUG[0] + 0.2, 1.2, -0.04)
    w("pat pat", WI_HUG - 40, FL - 440, 60, WHITE, T_PAT + 0.2, 1.0, -0.06)
    w("drip", HUD["ch"] + 60, FL - 260, 60, ICY, T_CHIPMELT + 0.2, 0.6, 0.06)
    w("sniff", HUD["sl"] - 100, FL - 470, 70, ICY, T_HATDAB[0] + 0.4, 0.8, 0.05)
    w("sniff!", 640, FL - 680, 56, ICY, T_PEEPDAB[0] + 0.3, 0.6, -0.06)
    w("hmph.", HUD["di"] + 30, FL - 430, 70, RED, 26.2, 0.6, 0.06)
    w("LURCH!", 640, FL - 760, 170, YEL, T_LURCH, 0.8, -0.06)
    w("!", 380, FL - 480, 120, RED, T_LURCH + 0.1, 0.5, 0.08)
    w("!", 900, FL - 520, 120, RED, T_LURCH + 0.18, 0.5, -0.08)
    w("WHOA!", 700, FL - 700, 120, WHITE, T_LURCH2, 0.6, 0.06)
    w("creeeak...", 640, FL - 900, 90, WHITE, LID_OPEN[0], 0.7, -0.04)
    w("!!!", 640, FL - 620, 130, RED, T_UP + 0.1, 0.6, 0.06)
    w("swisssh...", 660, FL - 820, 80, WHITE, 35.9, 1.0, -0.04)


# ======================================================================
#   the flashback (the LAST clean-out)
# ======================================================================
def fb_daynight(t):
    """During the climb the light flickers: day, night, day... (1 = day)"""
    if not (CLIMB[0] <= t < CLIMB[1] + 0.2):
        return 1.0
    p = seg(t, CLIMB[0], CLIMB[1])
    return 0.55 + 0.45 * math.cos(p * 2 * math.pi * 4)


def fb_wilt(t):
    """-> x, y, rot, brown, kw, visible"""
    kw = dict(ang=-1.0, look=(0, 1), mood="shock", blush=0.0)
    if t < FB_DROP:
        # dangling from the glove by its top
        return FB_WILT_X, RIM + 330 + 8 * math.sin(t * 6), 0.0, 0.0, dict(kw, ang=-1.57, look=(0, 1), mood="shock"), True
    if t < FB_LAND:
        p = seg(t, FB_DROP, FB_LAND)
        y = lerp(RIM + 330, FL, p * p)
        return FB_WILT_X, y, 0.3 * math.sin(p * 8), 0.0, dict(kw, ang=-1.57 + 1.6 * p, mood="shock", look=(0, 1)), True
    x, y, rot = FB_WILT_X, FL, 0.0
    brown = 0.0
    if t < FB_SLIP_IN[0]:
        kw.update(ang=lerp(0.2, -0.6, ease(seg(t, FB_LAND, FB_LAND + 0.4))), mood="sad", look=(-1, 0) if int(t * 1.5) % 2 else (1, 0))
    elif t < FB_STEP[0]:
        kw.update(ang=-0.6, mood="shock" if t < FB_TIP[0] else "shy", look=(1, 0), blush=0.5 if t >= FB_TIP[0] else 0)
    elif t < FB_FWIP:
        x = lerp(FB_WILT_X, FB_WILT_X + 80, seg(t, *FB_STEP))
        kw.update(ang=-0.6, mood="shy", look=(1, 0))
    elif t < FB_LAUGH[0]:
        # slip! onto its back
        x = FB_WILT_X + 80
        p = ease_out(seg(t, FB_FWIP, FB_BONK))
        rot = -1.45 * p
        y = FL - 160 * math.sin(math.pi * seg(t, FB_FWIP, FB_BONK)) - 40 * p
        kw.update(ang=-0.2, mood="shock", look=(0, -1))
    elif t < FB_GO[0]:
        x = FB_WILT_X + 80
        p = ease(seg(t, FB_LAUGH[0], FB_LAUGH[0] + 0.35))
        rot = -1.45 * (1 - p); y = FL - 40 * (1 - p)
        kw.update(ang=-0.6 + 0.3 * math.sin(t * 12) * (t < FB_FRIENDS[0]), mood="shy", look=(1, 0), blush=0.8)
    elif t < CLIMB[0]:
        x, y = hop((FB_WILT_X + 80, FL), (TWINE_X - 40, FL - 120), ease(seg(t, *FB_GO)), 200)
        kw.update(ang=-1.57, mood="shy", look=(0, -1))
    elif t < CLIMB[1]:
        p = seg(t, *CLIMB)
        x = TWINE_X - 40 + 10 * math.sin(p * 30)
        y = lerp(FL - 120, RIM + 150, ease(p))
        brown = ease(p)
        kw.update(ang=-1.57 + 0.15 * math.sin(p * 30), mood="sad" if p > 0.5 else "shy", look=(0, -1))
    else:
        # sitting up on the rim, waving goodbye with its floppy top
        x, y = TWINE_X - 90, RIM - 40
        brown = 1.0
        wv = t >= FB_WAVE[0]
        kw.update(ang=(-1.2 + 0.5 * math.sin((t - FB_WAVE[0]) * 9)) if wv else -1.0, mood="shy", look=(-0.6, 1), blush=0.3)
    return x, y, rot, brown, kw, True


def fb_slip(t):
    d = dict(face=-1, mood="sly", look=(-1, 0), arms="flop", arms_b=None, arms_k=0.0, rot=0.0, hat=(0, 0, 0), sq=1.0,
             cape_flow=0.0, tremble=0.0)
    if t < FB_SLIP_IN[0]:
        return None
    if t < FB_SLIP_IN[1]:
        p = seg(t, *FB_SLIP_IN)
        d.update(x=lerp(1500, FB_SLIP_X, ease(p)), y=FL - 18 * abs(math.sin(t * 8)), arms="strut", cape_flow=0.6,
                 mood="smirk", rot=0.1 * math.sin(t * 8))
        return d
    d.update(x=FB_SLIP_X, y=FL)
    if t < FB_TIP[1]:
        p = seg(t, *FB_TIP)
        k = math.sin(math.pi * p)
        d.update(mood="grin", arms="flop", arms_b="tip", arms_k=ease(min(1, p * 3)) * (1 - ease(seg(t, FB_TIP[1] - 0.15, FB_TIP[1]))),
                 hat=(50 * k, -0.35 * k, 0))
        return d
    if t < FB_LAUGH[0]:
        k = ease(seg(t, FB_TIP[1], FB_TIP[1] + 0.2))
        d.update(mood="smirk", arms="flop", arms_b="floor", arms_k=k, look=(-1, 0.4))
        if t >= FB_FWIP + 0.1:
            d.update(mood="gasp", arms="gasp", arms_b=None, arms_k=0)
        return d
    if t < FB_FRIENDS[0]:
        d.update(mood="chuckle", arms="flop", arms_b="chin", arms_k=0.6 + 0.4 * math.sin(t * 14), rot=0.05 * math.sin(t * 14))
        return d
    if t < FB_GO[0]:
        d.update(mood="grin", arms="flop", arms_b="lift", arms_k=ease(seg(t, FB_FRIENDS[0], FB_FRIENDS[0] + 0.3)),
                 x=FB_SLIP_X - 40 * ease(seg(t, FB_FRIENDS[0], FB_FRIENDS[0] + 0.3)))
        return d
    # watches Wilt go, then waves
    x = lerp(FB_SLIP_X - 40, 1080, ease(seg(t, FB_GO[0], FB_GO[1] + 0.3)))
    d.update(x=x, mood="sly", look=(1, -1), arms="flop")
    if t >= FB_WAVE[0] - 0.2:
        d.update(arms="flop", arms_b="up", arms_k=1.0, mood="grin", look=(1, -1), tremble=1.0)
    return d


def fb_scene(c, t):
    bin_inside(c, t, 1.0)
    # the Duck on the rim (years ago)
    turn = ease(seg(t, T_DUCKTURN, T_DUCKTURN + 0.5))
    clean_duck(c, FB_DUCK_X, RIM - 40, tilt=0.0, gaze=lerp(-0.7, 0.9, turn), s=0.6)
    # the twine and the days
    twine(c, RIM - 20, FL - 40, t, 0.3 * math.sin(t * 2))
    n = 0
    if t >= CLIMB[0]:
        n = lerp(0, 20, seg(t, *CLIMB))
    tally_wall(c, n)
    peel_pile(c, t)
    yogurt_cup(c, 300, FL + 10)
    # the glove, up at the rim
    if t < FB_DROP + 0.9:
        up = ease(seg(t, FB_DROP + 0.15, FB_DROP + 0.9))
        grip = 0.0 if t >= FB_DROP else 0.7
        glove(c, FB_WILT_X + 20, RIM + 90 - 1200 * up, grip)
    x, y, rot, brown, kw, vis = fb_wilt(t)
    d = fb_slip(t)
    if d is not None:
        sx, sy = d.pop("x"), d.pop("y")
        slip(c, sx, sy, t=t, **d)
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    wilt_fresh(c, x, y, brown, **kw)
    c.restore()
    # effects
    if FB_LAND <= t < FB_LAND + 0.5:
        q = seg(t, FB_LAND, FB_LAND + 0.5)
        for j in range(6):
            a = math.pi + (j + 0.5) * math.pi / 6
            r = 90 + 160 * ease_out(q)
            ellipse(c, FB_WILT_X + r * math.cos(a), FL + 0.5 * r * math.sin(a) + 200 * q * q, 20 * (1 - q) + 4, 8 * (1 - q) + 3,
                    hexc("#FD7E14" if j % 2 else "#8FBF5A"), lw=3)
    stars_over(c, t, FB_WILT_X + 40, FL - 160, FB_BONK, FB_LAUGH[0] + 0.3, n=4, r=80)
    if FB_FRIENDS[0] <= t < FB_GO[0] + 0.3:
        for j in range(3):
            q = ((t - FB_FRIENDS[0]) * 0.9 + j / 3) % 1
            heart(c, (FB_WILT_X + FB_SLIP_X) / 2 + 110 * (j - 1), FL - 420 - 200 * q, 1.0, 1 - q)
    if FB_TIP[0] + 0.25 <= t < FB_TIP[1] + 0.2:
        q = seg(t, FB_TIP[0] + 0.25, FB_TIP[1] + 0.2)
        star(c, FB_SLIP_X - 20, FL - 420, 30 * math.sin(math.pi * q), q * 2, WHITE)

    def w(s, x_, y_, size, col, t0, dd, rot_=0.0):
        word(c, t, s, x_, y_, size, col, t0, t0 + dd, rot_)
    w("FWUMP!", FB_WILT_X + 40, FL - 420, 100, WHITE, FB_LAND, 0.5, 0.06)
    w("sniff...", FB_WILT_X - 40, FL - 360, 70, ICY, FB_LAND + 0.5, 0.8, -0.05)
    w("ting!", FB_SLIP_X + 50, FL - 520, 76, WHITE, FB_TIP[0] + 0.3, 0.5, 0.06)
    w("FWIP!", FB_WILT_X + 180, FL - 330, 100, WHITE, FB_FWIP, 0.45, 0.06)
    w("BONK!", FB_WILT_X - 40, FL - 380, 110, YEL, FB_BONK, 0.5, -0.06)
    w("hee hee!", FB_WILT_X + 100, FL - 470, 76, WHITE, FB_LAUGH[0] + 0.2, 0.7, -0.04)
    w("heh heh!", FB_SLIP_X + 60, FL - 540, 70, WHITE, FB_LAUGH[0] + 0.45, 0.6, 0.05)
    w("scritch", TWINE_X + 200, FL - 520, 60, WHITE, CLIMB[0] + 0.2, 0.9, 0.05)
    w("bye...", TWINE_X - 240, RIM - 330, 80, WHITE, FB_WAVE[0] + 0.1, 0.9, -0.05)


def fb_keys():
    return [
        (FB0, 800, RIM + 420, 1.45),
        (FB_DROP, 760, RIM + 460, 1.45),
        (FB_LAND - 0.1, 640, FL - 330, 1.7),
        (FB_SLIP_IN[0], 620, FL - 300, 1.85),
        (FB_SLIP_IN[1], 680, FL - 300, 1.7),
        (FB_LAUGH[1], 690, FL - 300, 1.8),
        (FB_GO[0], 760, FL - 320, 1.55),
        (CLIMB[0], 1180, FL - 380, 1.5),
        (CLIMB[1], 1150, RIM + 200, 1.5),
        (FB_WAVE[0] + 0.2, 1110, RIM + 80, 1.65),
        (FB1, 1110, RIM + 80, 1.7),
    ]


FB_KEYS = fb_keys()


def old_film(c, t):
    """Partial sepia (numpy on the frame): keeps a hint of colour so fresh green reads against brown."""
    surf = c.get_target(); surf.flush()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    f = a[:, :, :3].astype(np.float32)
    lum = 0.114 * f[:, :, 0] + 0.587 * f[:, :, 1] + 0.299 * f[:, :, 2]
    sep = np.stack([lum * 0.66, lum * 0.90, lum * 1.10], axis=2)        # B, G, R
    out = 0.62 * sep + 0.38 * f
    a[:, :, :3] = np.clip(out, 0, 255).astype(np.uint8)
    surf.mark_dirty()
    c.save(); c.identity_matrix()
    g = cairo.RadialGradient(W / 2, H / 2, 520, W / 2, H / 2, 1150)
    g.add_color_stop_rgba(0, 0.12, 0.06, 0.02, 0); g.add_color_stop_rgba(1, 0.12, 0.06, 0.02, 0.85)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    rnd = random.Random(int(t * 12))
    for _ in range(3):
        x = rnd.uniform(0, W); c.move_to(x, 0); c.line_to(x + rnd.uniform(-10, 10), H)
        c.set_source_rgba(1, 0.95, 0.8, 0.16); c.set_line_width(2); c.stroke()
    for _ in range(6):
        c.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 5), 0, 7); c.set_source_rgba(1, 0.95, 0.8, 0.35); c.fill()
    dn = fb_daynight(t)
    if dn < 1:
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.03, 0.03, 0.12, 0.6 * (1 - dn)); c.fill()
    c.restore()


# ======================================================================
#   camera
# ======================================================================
def keyed(keys, t):
    if t <= keys[0][0]:
        return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if t < b[0]:
            p = ease(seg(t, a[0], b[0]))
            z = math.exp(lerp(math.log(a[3]), math.log(b[3]), p))
            return lerp(a[1], b[1], p), lerp(a[2], b[2], p), z
    return keys[-1][1:]


MED = FL - 330
KEYS = [
    (T_TITLE, 640, MED, 1.1),
    (T_GLOW0, 600, MED - 60, 1.2),
    (T_GLOW1, 640, MED, 0.98),
    (T_AHEM - 0.2, 640, MED, 0.98),
    (T_AHEM + 0.3, 960, MED - 40, 1.45),
    (T_STORY, 1000, MED - 60, 1.6),
    (T_RIP1 + 0.25, 1000, MED - 80, 1.9),
    (T_BACK, 480, MED - 20, 1.45),
    (NOD[1], 450, MED - 40, 1.55),
    (BUB[0] + 0.2, 560, MED - 160, 1.2),
    (BUB[1], 560, MED - 160, 1.2),
    (HUG[0] + 0.2, 470, MED - 30, 1.5),
    (T_HATDAB[0] - 0.3, 560, MED - 30, 1.35),
    (T_HATDAB[0] + 0.1, 900, MED - 30, 1.35),
    (T_HATDAB[1] + 0.2, 760, MED - 40, 1.2),
    (T_LURCH - 0.02, 640, MED, 1.02),
    (T_LURCH + 0.3, 640, MED, 0.95),
    (RISE[0], 640, MED - 120, 0.95),
    (GATHER[1], 640, (NECK_Y1 - 250 + FL + 80) / 2, 0.82),
    (END_T, 640, (NECK_Y1 - 150 + FL + 60) / 2, 0.88),
]


def cam(t):
    if FB0 <= t < FB1:
        cx, cy, z = keyed(FB_KEYS, t)
        if FB_LAND <= t < FB_LAND + 0.25 or FB_BONK <= t < FB_BONK + 0.25:
            q = 10 / z; cx += random.uniform(-q, q); cy += random.uniform(-q, q)
        return cx, cy, z, 0.0
    cx, cy, z = keyed(KEYS, t)
    for t0, amp in ((T_LURCH, 30), (T_LURCH2, 22), (RISE[0], 16), (DUNS[0], 8)):
        if t0 <= t < t0 + 0.4:
            q = amp * (1 - seg(t, t0, t0 + 0.4)) / max(z, 0.3); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return cx, cy, z, rock_ang(t)


def dark_amount(t):
    """How dark the bin is outside the helmet's glow."""
    if t < T_GLOW0:
        return 0.97
    d = lerp(0.97, 0.72, ease(seg(t, T_GLOW0, T_GLOW1)))
    if t >= LID_OPEN[0]:
        d = lerp(d, 0.12, lid_k(t))
    if t >= GATHER[0]:
        d = lerp(d, 0.55, ease(seg(t, GATHER[0] + 1.0, GATHER[1])))
    return d


def lighting(c, t, cx, cy, Z):
    d = dark_amount(t)
    gx, gy = glow_pos(t)
    sx, sy = W / 2 + (gx - cx) * Z, H / 2 + (gy - cy) * Z
    k = glow_k(t)
    r0 = (120 + 380 * k) * Z
    g = cairo.RadialGradient(sx, sy, r0 * 0.2, sx, sy, r0 * 2.2 + 1)
    g.add_color_stop_rgba(0, 0.02, 0.02, 0.04, d * (1 - k)); g.add_color_stop_rgba(0.45, 0.02, 0.02, 0.04, d * (1 - 0.6 * k))
    g.add_color_stop_rgba(1, 0.02, 0.02, 0.04, d)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if k > 0.02:
        g2 = cairo.RadialGradient(sx, sy, 10, sx, sy, r0 * 1.6)
        g2.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.16 * k); g2.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        c.rectangle(0, 0, W, H); c.set_source(g2); c.fill()


# ======================================================================
def frame(c, t):
    if t >= END_T:
        end_card(c, t, END_T); return
    if t < T_TITLE:
        title_card(c, t); return
    random.seed(int(t * 30))
    cx, cy, Z, rot = cam(t)
    if FB0 <= t < FB1:
        c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
        fb_scene(c, t)
        c.restore()
        old_film(c, t)
    else:
        c.save(); c.translate(W / 2, H / 2); c.rotate(rot); c.scale(Z, Z); c.translate(-cx, -cy)
        world(c, t)
        c.restore()
        lighting(c, t, cx, cy, Z)
        # eyes float over the dark until the glow takes over
        ea = 1 - ease(seg(t, T_GLOW0 + 0.6, T_GLOW1))
        if ea > 0.01:
            c.save(); c.translate(W / 2, H / 2); c.rotate(rot); c.scale(Z, Z); c.translate(-cx, -cy)
            dark_eyes(c, t, ea)
            glow_helmet(c, t)
            words_now(c, t)
            c.restore()
        else:
            # keep key words readable over the dark edges
            c.save(); c.translate(W / 2, H / 2); c.rotate(rot); c.scale(Z, Z); c.translate(-cx, -cy)
            glow_helmet(c, t)
            wilt_bubble(c, t)
            words_now(c, t)
            c.restore()
        for d in DUNS:
            if d <= t < d + 0.12:
                c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.22); c.fill()
        if t >= END_T - 0.45:
            gx, gy = glow_pos(t)
            iris(c, W / 2 + (gx - cx) * Z, H / 2 + (gy - cy + 60) * Z, lerp(1300, 0, ease(seg(t, END_T - 0.45, END_T))))
    ripple(c, t, T_RIP1)
    ripple(c, t, T_RIP2)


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
