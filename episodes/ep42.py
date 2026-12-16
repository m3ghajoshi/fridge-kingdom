"""FRIDGE KINGDOM — Episode 42: "The Bin". 40.0s, 1080x1920 @ 30fps.

Variant B (cold open; small title banner across the top for the first 2s).

Straight on from Ep 41. Cold open: the rescue team tumbles in through the bin's open lid and lands FWUMP on a soft
pile of peels: Dill, Chip, Peep (with Squeak on her head) and, last and biggest, Sudsy, right beside a used coffee
filter. The filter rustles... and Crumb pops out of it, then Wilt. Group hug: Peep hops onto Crumb's head again, Wilt
pats Crumb with its floppy top, Chip melts, and Dill crosses his arms (hmph!) and secretly wipes a tear. Jazzy sting:
a little brown top hat rises behind a crumpled paper ball, and a banana peel struts out: Slip, the mayor of the bin.
He tips his stem like a hat and bows (the Duck, sitting on an empty yogurt cup, nods back), then spreads his arms to
show off his kingdom of trash (ta-daaa!). Dill marches up to declare war (GRRR! HYAAA!); Slip lets one floppy arm-strip
flop onto the floor... FWIP! Dill slips, BONK. Crumb runs to help: FWIP! BONK. Chip: FWIP! BONK, on top of the pile.
Slip chuckles, scoops them all back up, and points up: the bin's rim is way, way up (the camera tilts to it). Peep
tries to fly out, flap flap flap... and drops back onto Crumb's head (slide whistle). Then Slip notices Wilt. He slides
over, leans in, squints... and GASPS, his stem-hat popping off: he KNOWS Wilt. Wilt blushes and looks away. Everyone:
?! Creeeak: the light above narrows. SLAM! The lid shuts. Total dark: just eyes, all turning to Wilt's. DUN DUN.

The Duck: inside the bin, sitting on an empty yogurt cup as if it lives there. Its one motion: a nod back at Slip's bow.
New: Slip (`slip`), the inside of the bin (`bin_inside`: steel walls, the open lid's light, a soft pile of peels), the
coffee filter (`coffee_filter`), the torn trash bag (`torn_bag`), a crumpled paper ball (`paper_ball`), the yogurt
cup (`yogurt_cup`), an apple core and eggshell bits (`junk`), and the eyes-in-the-dark ending (`dark_eyes`).
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from animate import heart
from ep1 import (ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp, back_out, dill, crown,
                 INK, GOLD, W, H, FPS, S)
from ep2 import end_card
from ep9 import crumb_bitten
from ep11 import wilt11
from ep12 import word, hop
from ep14 import clean_duck
from ep35 import party_hat, draw_peep, draw_chip, SQ_S
from ep22 import squeak_duck
from ep36 import sudsy, bubbles
from ep39 import dill_sword, sud_visor

DUR = 40.0
END_T = 38.5
T_BANNER = 2.4
WHITE = (1, 1, 1)
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFD43B")
PINKY = hexc("#FF8FAB")
BAN = hexc("#FFD43B")
BAN_D = hexc("#F2B705")
BAN_IN = hexc("#FFF3BF")
FRECK = hexc("#8C5A1E")
STEM = hexc("#8B5E34")
STEM_D = hexc("#4A2E14")

# ---- the world: inside the bin, at the team's scale ----
FL = 1600                  # top of the soft pile, where everyone stands
X0, X1 = -60, 1560         # the bin's inner walls
RIM = FL - 1300            # the rim, way up
DUCK_X, DUCK_Y, DUCK_S = 1450, FL - 300, 0.6
FILT_X = 410               # the coffee filter
BALL_X = 1390              # the paper ball Slip hides behind
SUD_S = 1.0

# ---- timing ----
FALLS = dict(di=(-0.45, 0.55, 700), ch=(0.15, 1.1, 860), pe=(0.7, 1.7, 1030), su=(1.35, 2.4, 140))
FALL_Y0 = FL - 1500
T_LOOK = 2.95
RUSTLE = (3.0, 4.05)
POP_C = (4.05, 4.4)
POP_W = (4.35, 4.7)
T_SEE = 4.55
OUT_C = (5.0, 5.4)
OUT_W = (5.15, 5.55)
RUN = (5.45, 6.15)
PEEP_HOP = (5.6, 6.3)
HUG = (6.2, 9.7)
T_PAT = 6.6
T_HMPH = 6.8
T_TEAR = 8.3
T_PEEK = 9.9
WALK = (10.4, 11.9)
T_TURN = 10.25
TIP = (12.1, 12.9)
BOW = (13.0, 13.9)
NOD = (13.25, 13.75)
WIDE = (14.05, 15.9)
PEEP_OFF = (15.1, 15.6)
D_MARCH = (16.0, 16.8)
T_GRR = 16.15
T_HYA = 16.9
ARM_FLOOR = (16.55, 16.95)
D_STEP = (17.15, 17.4)
SLIPS = dict(di=17.4, cr=18.9, ch=20.35)
C_RUN = (18.25, 18.9)
H_RUN = (19.75, 20.35)
FALL_D = 0.5
T_HEH = 21.1
HELP = (22.35, 23.15)
T_POINT = 23.4
TILT = (23.7, 24.6)
TILT_BACK = (25.25, 26.0)
FLY = (26.2, 27.3)
DROP = (27.3, 27.85)
T_NOTICE = 28.25
T_DOUBLE = 28.6
SLIDE = (28.9, 29.6)
SQUINT = (29.6, 30.5)
T_GASP = 30.6
HATPOP = (30.6, 31.3)
POINTS = (31.4, 33.1)
T_Q = 31.7
LIDFALL = (33.15, 33.85)
T_UPLOOK = 33.35
T_SLAM = 33.85
T_LOOKW = 35.0
T_WBLINK = 36.3
DUNS = (37.0, 37.5)

# positions
X_HUG = dict(wi=260, cr=470, ch=640, di=800, su=95)
X_AFTER = dict(cr=640, ch=790, di=930)
SLIP_X0, SLIP_X1, SLIP_X2 = BALL_X, 1180, 480
PEEP_X = 395
PILE_X = 1010              # feet x of the slipped pile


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
    text(c, "Ep. 42:  The Bin", W / 2, 182, 46, WHITE, olw=8)
    c.restore()


# ======================================================================
#   Slip, the mayor of the bin
# ======================================================================
# arm poses: (shoulder-relative) control point and tip, for the left (l) and right (r) strip, facing left.
ARMS = {
    "flop":  dict(l=((-125, -200), (-135, -90)),  r=((125, -200), (135, -90))),
    "strut": dict(l=((-150, -240), (-215, -185)), r=((115, -170), (125, -80))),
    "tip":   dict(l=((-125, -200), (-135, -90)),  r=((140, -340), (36, -292))),
    "bow":   dict(l=((-170, -235), (-285, -175)), r=((125, -200), (135, -90))),
    "wide":  dict(l=((-170, -300), (-250, -385)), r=((170, -300), (250, -385))),
    "floor": dict(l=((-120, -20), (-300, -8)),    r=((125, -200), (135, -90))),
    "lift":  dict(l=((-170, -120), (-250, -40)),  r=((-40, -150), (-165, -60))),
    "up":    dict(l=((-125, -200), (-135, -90)),  r=((150, -330), (120, -470))),
    "point": dict(l=((-180, -245), (-295, -235)), r=((125, -200), (135, -90))),
    "gasp":  dict(l=((-130, -320), (-170, -415)), r=((130, -320), (170, -415))),
    "chin":  dict(l=((-110, -140), (-30, -78)),   r=((125, -200), (135, -90))),
}


def arm_pose(a, b=None, k=0.0):
    pa = ARMS[a]
    if b is None or k <= 0:
        return pa
    pb = ARMS[b]
    out = {}
    for side in ("l", "r"):
        (c1a, ea), (c1b, eb) = pa[side], pb[side]
        out[side] = ((lerp(c1a[0], c1b[0], k), lerp(c1a[1], c1b[1], k)), (lerp(ea[0], eb[0], k), lerp(ea[1], eb[1], k)))
    return out


def peel_strip(c, base, ctrl, tip, wd=46, wobble=0.0):
    """One floppy peel strip: a tapered ribbon, yellow outside, a cream inside stripe, a brown tip."""
    bx, by = base
    cx_, cy_ = ctrl
    cy_ += wobble
    tx, ty = tip
    c2 = (cx_ + (tx - cx_) * 0.35, cy_ + (ty - cy_) * 0.35)

    def bz(q):
        u = 1 - q
        return (u ** 3 * bx + 3 * u * u * q * cx_ + 3 * u * q * q * c2[0] + q ** 3 * tx,
                u ** 3 * by + 3 * u * u * q * cy_ + 3 * u * q * q * c2[1] + q ** 3 * ty)
    N = 18
    pts = [bz(k / N) for k in range(N + 1)]
    L, R = [], []
    for k, (px, py) in enumerate(pts):
        a_ = pts[max(0, k - 1)]; b_ = pts[min(N, k + 1)]
        dx, dy = b_[0] - a_[0], b_[1] - a_[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        hw = wd / 2 * (1 - 0.6 * k / N)
        L.append((px + nx * hw, py + ny * hw)); R.append((px - nx * hw, py - ny * hw))
    c.move_to(*L[0])
    for p in L[1:]:
        c.line_to(*p)
    c.line_to(tx + (pts[-1][0] - pts[-2][0]) * 0.8, ty + (pts[-1][1] - pts[-2][1]) * 0.8)
    for p in reversed(R):
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(*BAN); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    # cream inside stripe along one edge
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(*[(l[0] * 0.65 + p[0] * 0.35, l[1] * 0.65 + p[1] * 0.35) for l, p in zip(L, pts)][1])
    for l, p in list(zip(L, pts))[2:N - 2]:
        c.line_to(l[0] * 0.62 + p[0] * 0.38, l[1] * 0.62 + p[1] * 0.38)
    c.set_source_rgb(*BAN_IN); c.set_line_width(wd * 0.16); c.stroke()
    ellipse(c, pts[-2][0] * 0.4 + tx * 0.6, pts[-2][1] * 0.4 + ty * 0.6, wd * 0.2, wd * 0.2, STEM_D, stroke=False)
    for q in (6, 11):
        px, py = pts[q]
        ellipse(c, px + 4, py - 3, 4.5, 3.5, FRECK, stroke=False)


def stem_hat(c, x, y, rot=0.0, s=1.0):
    """The banana's brown stem, worn as a tiny top hat. (x, y) = brim centre."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ellipse(c, 0, 0, 52, 14, STEM, lw=6)
    c.move_to(-26, 2); c.line_to(-22, -74); c.curve_to(-10, -82, 10, -82, 22, -74); c.line_to(26, 2); c.close_path()
    c.set_source_rgb(*STEM); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    ellipse(c, 0, -76, 22, 8, STEM_D, lw=5)
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(6); c.move_to(-14, -10); c.line_to(-12, -62); c.stroke()
    c.set_source_rgba(*STEM_D, 0.8); c.set_line_width(8); c.move_to(-25, -16); c.line_to(25, -16); c.stroke()
    c.restore()


def slip(c, x, y, s=1.05, face=-1, mood="sly", look=(-1, 0), arms="flop", arms_b=None, arms_k=0.0,
         rot=0.0, hat=(0.0, 0.0, 0.0), t=0.0, sq=1.0, cape_flow=0.0, tremble=0.0):
    """Slip the banana peel. (x, y) = the bottom of his rounded peel foot. face -1 = facing left.
    mood: sly / grin / chuckle / squint / gasp / smirk. hat = (lift, tilt, extra x) for the stem-hat."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(S(s) * face * -1 / S(sq) ** 0.5, S(s) * S(sq))
    # now drawing as if facing left (face=-1 means no flip)
    pose = arm_pose(arms, arms_b, arms_k)
    wob = 6 * math.sin(t * 7)
    # the back strip: a cape, flowing behind (to the right)
    peel_strip(c, (20, -226), (120 + 40 * cape_flow, -260), (150 + 60 * cape_flow, -10 + 4 * math.sin(t * 5)), 58, 0)
    # body: a rounded cup of peel
    c.move_to(-80, -222); c.curve_to(-96, -110, -62, -6, 0, -4); c.curve_to(62, -6, 96, -110, 80, -222)
    c.curve_to(48, -240, -48, -240, -80, -222); c.close_path()
    g = cairo.LinearGradient(-90, 0, 90, 0)
    g.add_color_stop_rgb(0, *BAN); g.add_color_stop_rgb(0.55, *hexc("#FFE066")); g.add_color_stop_rgb(1, *BAN_D)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # the peel's ridges
    c.set_source_rgba(*BAN_D, 0.9); c.set_line_width(5)
    for dx in (-44, 46):
        c.move_to(dx, -220); c.curve_to(dx * 1.15, -150, dx * 0.9, -60, dx * 0.4, -14); c.stroke()
    # the open top: cream inside showing
    ellipse(c, 0, -224, 76, 16, BAN_IN, lw=6)
    # the dark blossom-end foot
    ellipse(c, 0, -6, 16, 9, STEM_D, stroke=False)
    for (fx, fy, r) in ((-56, -70, 6), (40, -54, 5), (60, -150, 5), (-62, -176, 4), (-24, -34, 4), (20, -200, 4)):
        ellipse(c, fx, fy, r, r * 0.8, FRECK, stroke=False)
    # face
    lx, ly = look
    lx *= -face * -1 if face == 1 else 1
    if mood == "chuckle":
        c.set_source_rgb(*INK); c.set_line_width(6)
        for ex in (-28, 24):
            c.move_to(ex - 16, -146); c.curve_to(ex - 8, -160, ex + 8, -160, ex + 16, -146); c.stroke()
    else:
        big = 1.35 if mood == "gasp" else 1.0
        for ex in (-28, 24):
            ellipse(c, ex, -150, 19 * big, 22 * big, WHITE, lw=4)
            ellipse(c, ex + 7 * lx, -146 + 6 * ly, 8, 9, INK, stroke=False)
            ellipse(c, ex + 7 * lx - 3, -150 + 6 * ly, 2.5, 2.5, WHITE, stroke=False)
            lid = {"sly": 0.5, "grin": 0.45, "smirk": 0.55, "squint": 0.8, "gasp": 0.0}.get(mood, 0.5)
            if lid > 0:
                c.save()
                c.translate(ex, -150); c.scale(19 * big, 22 * big); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                c.save(); c.clip()
                yl = -150 - 22 + 44 * lid
                c.rectangle(ex - 30, -180, 60, yl + 180); c.set_source_rgb(*BAN_D); c.fill()
                c.restore()
                c.set_source_rgb(*INK); c.set_line_width(4)
                yl = -150 - 22 * big + 44 * big * lid
                c.move_to(ex - 19, yl + (3 if ex < 0 else -3)); c.line_to(ex + 19, yl + (-3 if ex < 0 else 3)); c.stroke()
            c.save(); c.translate(ex, -150); c.scale(19 * big, 22 * big); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        # brows
        c.set_source_rgb(*INK); c.set_line_width(5)
        if mood == "squint":
            c.move_to(-50, -186); c.line_to(-10, -176); c.move_to(4, -174); c.line_to(44, -186); c.stroke()
        elif mood == "gasp":
            c.move_to(-50, -196 - 8); c.line_to(-12, -204 - 8); c.move_to(4, -204 - 8); c.line_to(44, -196 - 8); c.stroke()
        else:   # one cocky raised brow
            c.move_to(-50, -182); c.line_to(-10, -180); c.move_to(4, -186); c.curve_to(20, -196, 34, -196, 46, -188); c.stroke()
    # mouth
    c.set_source_rgb(*INK); c.set_line_width(5)
    if mood == "gasp":
        ellipse(c, -2, -98, 16, 20, hexc("#5C2B12"), lw=5)
    elif mood in ("grin", "chuckle"):
        c.move_to(-40, -108); c.curve_to(-20, -80, 20, -78, 44, -112); c.curve_to(10, -100, -14, -100, -40, -108)
        c.close_path(); c.set_source_rgb(*hexc("#5C2B12")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        rrect(c, -16, -104, 22, 12, 3); c.set_source_rgb(*WHITE); c.fill()
    else:   # crooked grin, higher on one side
        c.move_to(-32, -104); c.curve_to(-14, -96, 14, -94, 36, -116); c.stroke()
        c.move_to(30, -118); c.line_to(42, -112); c.stroke()
    # arms (the two side strips)
    for side, sx in (("l", -70), ("r", 70)):
        (ctrl, tip) = pose[side]
        tr = tremble * math.sin(t * 60) if side == "l" else 0.0
        peel_strip(c, (sx, -214), ctrl, (tip[0] + tr, tip[1] + tr), 46, wob if arms in ("flop", "strut") else 0)
    # the stem-hat
    lift, tilt, hx = hat
    stem_hat(c, -4 + hx, -232 - lift, -0.12 + tilt)
    c.restore()


# ======================================================================
#   the bin, inside
# ======================================================================
def bin_inside(c, t, light=1.0):
    # steel walls
    g = cairo.LinearGradient(X0, 0, X1, 0)
    for s_, col in ((0, "#3A3F45"), (0.2, "#6C757D"), (0.45, "#868E96"), (0.7, "#5C636A"), (1, "#343A40")):
        g.add_color_stop_rgb(s_, *hexc(col))
    c.rectangle(X0 - 3000, -4000, X1 - X0 + 6000, 8000); c.set_source_rgb(*hexc("#1E2226")); c.fill()
    c.rectangle(X0, RIM - 400, X1 - X0, FL + 600 - RIM); c.set_source(g); c.fill()
    # vertical seams and scuffs
    c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(10)
    for x in (220, 730, 1240):
        c.move_to(x, RIM); c.line_to(x + 10, FL); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(4)
    for x in (234, 744, 1254):
        c.move_to(x, RIM); c.line_to(x + 10, FL); c.stroke()
    rnd = random.Random(42)
    for _ in range(14):
        sx, sy = rnd.uniform(X0 + 60, X1 - 60), rnd.uniform(RIM + 100, FL - 200)
        c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(3)
        c.move_to(sx, sy); c.line_to(sx + rnd.uniform(-60, 60), sy + rnd.uniform(-10, 10)); c.stroke()
    # the rim, and above it the open lid + kitchen light
    rrect(c, X0 - 60, RIM - 40, X1 - X0 + 120, 70, 24); c.set_source_rgb(*hexc("#ADB5BD")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    op = light
    if op > 0.01:
        c.save(); c.rectangle(X0 - 3000, RIM - 3000, X1 - X0 + 6000, 3000 - 40); c.clip()
        c.rectangle(X0 - 3000, RIM - 3000, X1 - X0 + 6000, 3000); c.set_source_rgb(*hexc("#FFF4D6")); c.fill()
        # the lid, propped up and back (its underside), dropping as light -> 0
        # sunbeams
        for k in range(5):
            bx = X0 + 200 + k * 300
            c.move_to(bx, RIM - 900); c.line_to(bx + 120, RIM - 900); c.line_to(bx + 60, RIM - 40); c.line_to(bx - 40, RIM - 40); c.close_path()
            c.set_source_rgba(1, 1, 1, 0.35); c.fill()
        ang = lerp(1.0, 0.0, op)
        lh = 60 + 840 * op
        c.move_to(X0 - 40, RIM - 1500); c.line_to(X1 + 40, RIM - 1500); c.line_to(X1 + 40, RIM - 40 - lh * (1 if ang > 0 else 1)); c.line_to(X0 - 40, RIM - 40 - lh); c.close_path()
        lg = cairo.LinearGradient(0, RIM - 40 - lh, 0, RIM)
        lg.add_color_stop_rgb(0, *hexc("#495057")); lg.add_color_stop_rgb(1, *hexc("#868E96"))
        c.set_source(lg); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        c.restore()
    else:
        c.rectangle(X0 - 3000, RIM - 3000, X1 - X0 + 6000, 3000 - 40); c.set_source_rgb(*hexc("#495057")); c.fill()
    # a cone of light down into the bin
    if op > 0.01:
        lg = cairo.LinearGradient(0, RIM, 0, FL)
        lg.add_color_stop_rgba(0, 1, 0.96, 0.82, 0.34 * op); lg.add_color_stop_rgba(1, 1, 0.96, 0.82, 0.08 * op)
        w0 = (X1 - X0) / 2 * op
        mx = (X0 + X1) / 2
        c.move_to(mx - w0, RIM); c.line_to(mx + w0, RIM); c.line_to(mx + w0 * 1.1, FL); c.line_to(mx - w0 * 1.1, FL); c.close_path()
        c.set_source(lg); c.fill()


def torn_bag(c):
    """The tied black trash bag, ripped open at the side (where Crumb and Wilt got out)."""
    x, y = 120, FL + 10
    c.save(); c.translate(x, y)
    c.move_to(-260, 0); c.curve_to(-330, -260, -230, -600, -40, -620); c.curve_to(150, -640, 260, -420, 230, -160)
    c.curve_to(220, -60, 160, 0, 100, 10); c.close_path()
    g = cairo.LinearGradient(-300, 0, 260, 0)
    g.add_color_stop_rgb(0, *hexc("#16191C")); g.add_color_stop_rgb(0.45, *hexc("#3A4046")); g.add_color_stop_rgb(1, *hexc("#16191C"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    # knot
    for (dx, dy, r) in ((-60, -660, 40), (10, -690, 46), (-30, -630, 34)):
        ellipse(c, dx, dy, r, r * 0.8, hexc("#2B3035"), lw=6)
    # the rip (jagged, dark inside)
    c.move_to(110, -380)
    for k, (dx, dy) in enumerate(((150, -330), (130, -290), (185, -250), (150, -200), (200, -150), (140, -110), (110, -150), (90, -230), (120, -300))):
        c.line_to(dx, dy)
    c.close_path(); c.set_source_rgb(*hexc("#0B0D0F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.2); c.set_line_width(10)
    c.move_to(-200, -150); c.curve_to(-240, -300, -180, -480, -90, -540); c.stroke()
    c.restore()


def paper_ball(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rnd = random.Random(7)
    pts = []
    for k in range(14):
        a = k / 14 * 2 * math.pi
        r = 190 + rnd.uniform(-26, 26)
        pts.append((r * math.cos(a), -180 + r * 0.92 * math.sin(a)))
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgb(*hexc("#F1F3F5")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_source_rgba(*hexc("#ADB5BD"), 1); c.set_line_width(4)
    for k in range(9):
        a = rnd.uniform(0, 2 * math.pi); r0 = rnd.uniform(10, 80)
        c.move_to(r0 * math.cos(a), -180 + r0 * math.sin(a)); c.line_to((r0 + 90) * math.cos(a + 0.4), -180 + (r0 + 90) * math.sin(a + 0.4)); c.stroke()
    c.set_source_rgba(*hexc("#74C0FC"), 0.6); c.set_line_width(3)
    for k in range(3):
        c.move_to(-120, -260 + 50 * k); c.line_to(60, -280 + 50 * k); c.stroke()
    c.restore()


def yogurt_cup(c, x, y):
    c.save(); c.translate(x, y)
    c.move_to(-95, -190); c.line_to(95, -190); c.line_to(74, 0); c.line_to(-74, 0); c.close_path()
    c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.rectangle(-88, -140, 176, 70); c.set_source_rgb(*hexc("#F783AC")); c.fill()
    for k in range(3):
        ellipse(c, -50 + 50 * k, -105, 14, 14, hexc("#E64980"), stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(-86, -140); c.line_to(86, -140); c.move_to(-82, -70); c.line_to(82, -70); c.stroke()
    ellipse(c, 0, -190, 98, 18, hexc("#E9ECEF"), lw=7)
    # the peeled-back foil lid
    c.move_to(40, -196); c.curve_to(90, -240, 140, -250, 150, -210); c.curve_to(120, -200, 90, -196, 60, -188); c.close_path()
    c.set_source_rgb(*hexc("#CED4DA")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()


def peel_pile(c, t):
    """The soft floor of peels and scraps the team lands on (drawn over the walls' foot)."""
    c.rectangle(X0 - 600, FL - 10, X1 - X0 + 1200, 1200); c.set_source_rgb(*hexc("#4A3B2A")); c.fill()
    rnd = random.Random(3)
    cols = ["#E8590C", "#FD7E14", "#C2A061", "#8FBF5A", "#D9B26B", "#B5651D"]
    for row in range(4):
        for k in range(16):
            x = X0 - 200 + k * 130 + rnd.uniform(-40, 40) + 60 * (row % 2)
            y = FL + 30 + row * 95 + rnd.uniform(-15, 15)
            col = hexc(cols[rnd.randrange(len(cols))])
            c.save(); c.translate(x, y); c.rotate(rnd.uniform(-0.6, 0.6))
            c.move_to(-90, 0); c.curve_to(-60, -50, 60, -54, 90, -6); c.curve_to(50, 16, -50, 18, -90, 0); c.close_path()
            c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            c.restore()
    c.set_source_rgb(*INK); c.set_line_width(7)
    c.move_to(X0 - 600, FL); c.curve_to(200, FL - 30, 700, FL + 20, X1 + 600, FL - 10); c.stroke()


def junk(c):
    """An apple core and some eggshell bits, scattered at the back of the pile."""
    # apple core
    x, y = 640, FL - 4
    c.save(); c.translate(x, y)
    c.move_to(-50, -170); c.curve_to(-90, -170, -90, -120, -30, -110); c.curve_to(-10, -80, -10, -60, -40, -40)
    c.curve_to(-90, -30, -80, 0, -40, 0); c.line_to(40, 0); c.curve_to(80, 0, 90, -30, 40, -40)
    c.curve_to(10, -60, 10, -80, 30, -110); c.curve_to(90, -120, 90, -170, 50, -170); c.close_path()
    c.set_source_rgb(*hexc("#FFF0C2")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for (dx, dy) in ((-60, -150), (60, -150), (-58, -16), (58, -16)):
        ellipse(c, dx, dy, 16, 12, hexc("#E03131"), stroke=False)
    c.set_source_rgb(*hexc("#6B3E1F")); c.set_line_width(8); c.move_to(0, -170); c.line_to(6, -210); c.stroke()
    ellipse(c, -6, -82, 6, 9, hexc("#3B2410"), stroke=False); ellipse(c, 8, -70, 6, 9, hexc("#3B2410"), stroke=False)
    c.restore()
    for (ex, ey, r) in ((960, FL - 8, 0.4), (1080, FL - 4, -0.3)):
        c.save(); c.translate(ex, ey); c.rotate(r)
        c.move_to(-50, 0); c.line_to(-40, -40); c.line_to(-20, -20); c.line_to(0, -50); c.line_to(18, -22); c.line_to(40, -44); c.line_to(52, 0); c.close_path()
        c.set_source_rgb(*hexc("#FFF8E7")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.restore()


# ---- the coffee filter ----
FW0, FW1, FH = 190, 130, 270    # top half width, bottom half width, height


def filter_path(c, x, y, wig=0.0):
    c.move_to(x - FW0 + wig, y - FH)
    n = 14
    for k in range(n + 1):           # fluted top edge
        xx = lerp(x - FW0, x + FW0, k / n) + wig
        c.line_to(xx, y - FH + (10 if k % 2 else -8))
    c.line_to(x + FW1, y); c.line_to(x - FW1, y); c.close_path()


def coffee_filter_back(c, x, y, wig=0.0):
    ellipse(c, x + wig, y - FH, FW0, 30, hexc("#E9DCC5"), lw=6)
    ellipse(c, x + wig, y - FH + 8, FW0 - 20, 20, hexc("#5C3B1E"), stroke=False)     # wet grounds inside


def coffee_filter_front(c, x, y, wig=0.0):
    filter_path(c, x, y, wig)
    g = cairo.LinearGradient(x - FW0, 0, x + FW0, 0)
    g.add_color_stop_rgb(0, *hexc("#E3D3B5")); g.add_color_stop_rgb(0.45, *hexc("#FBF5E8")); g.add_color_stop_rgb(1, *hexc("#D9C6A2"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.save(); filter_path(c, x, y, wig); c.clip()
    c.set_source_rgba(*hexc("#B89B6E"), 0.7); c.set_line_width(4)
    for k in range(1, 9):
        q = k / 9
        c.move_to(lerp(x - FW0, x + FW0, q) + wig, y - FH); c.line_to(lerp(x - FW1, x + FW1, q), y); c.stroke()
    # a coffee stain
    ellipse(c, x + 40, y - 120, 60, 40, hexc("#C8A97E"), stroke=False)
    c.restore()


# ======================================================================
#   helpers
# ======================================================================
def bounce(t, t0, h=110, d=0.4):
    if t0 <= t < t0 + d:
        return h * math.sin(math.pi * seg(t, t0, t0 + d))
    return 0.0


def squash(t, t0, d=0.25, amp=0.25):
    if t0 <= t < t0 + d:
        return 1 - amp * math.sin(math.pi * seg(t, t0, t0 + d))
    return 1.0


def fall_xy(name, t):
    a, b, x = FALLS[name]
    if t < a:
        return x, -99999, 0.0
    p = seg(t, a, b)
    xs = x + dict(di=-60, ch=40, pe=-40, su=80)[name]
    return lerp(xs, x, p), lerp(FALL_Y0, FL, p * p), p


LIE_LIFT = dict(di=82, cr=78, ch=96)
PILE_Y = dict(di=0, cr=150, ch=300)
PILE_DX = dict(di=0, cr=-40, ch=-110)


def slip_state(name, t):
    """For the slipping trio: -> x(feet), y(feet), ang, phase ('stand','fly','lie','up')."""
    ts = SLIPS[name]
    xs = PILE_X
    if t < ts:
        return None
    lift = LIE_LIFT[name]
    yl = FL - lift - PILE_Y[name]
    xl = PILE_X + PILE_DX[name]
    if t < ts + FALL_D:
        p = seg(t, ts, ts + FALL_D)
        ang = -math.pi / 2 * ease_out(p) - 0.35 * math.sin(math.pi * p)
        x = lerp(xs, xl, p)
        y = lerp(FL, yl, p) - 300 * math.sin(math.pi * p) * (1.3 if name == "ch" else 1.0)
        if name == "ch":
            ang = -math.pi / 2 - 2 * math.pi * ease_out(p)
        return x, y, ang, "fly"
    if t < HELP[0]:
        sq = squash(t, ts + FALL_D, 0.25, 0.15)
        # the pile squashes a bit when the next one lands
        dy = 0.0
        for other, t2 in SLIPS.items():
            if t2 > ts and t2 + FALL_D <= t < t2 + FALL_D + 0.25:
                dy += 20 * math.sin(math.pi * seg(t, t2 + FALL_D, t2 + FALL_D + 0.25))
        return xl, yl + dy, -math.pi / 2, "lie"
    if t < HELP[1]:
        k = dict(di=0.0, cr=0.12, ch=0.24)[name]
        p = seg(t, HELP[0] + k, HELP[1] - 0.24 + k)
        x, y = hop((xl, yl), (X_AFTER[name], FL), ease(p), 220)
        return x, y, -math.pi / 2 * (1 - ease(p)), "up"
    return None


def lying(c, x, y, ang, fn):
    c.save(); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
    fn(x, y)
    c.restore()


def stars_over(c, t, x, y, t0, t1, n=5, r=90):
    if not (t0 <= t < t1):
        return
    for j in range(n):
        a = t * 5 + j * 2 * math.pi / n
        star(c, x + r * math.cos(a), y + 0.35 * r * math.sin(a), 18, a, YEL)


# ======================================================================
#   characters
# ======================================================================
def walk_bob(t, a, b, h=24, f=9):
    if a <= t < b:
        return h * abs(math.sin(t * f))
    return 0.0


def dill_x(t):
    if t < FALLS["di"][1]:
        return fall_xy("di", t)[0]
    if t < RUN[0]:
        return FALLS["di"][2]
    if t < D_MARCH[0]:
        return lerp(FALLS["di"][2], X_HUG["di"], ease(seg(t, *RUN)))
    if t < D_STEP[0]:
        return lerp(X_HUG["di"], 960, ease(seg(t, *D_MARCH)))
    return lerp(960, PILE_X, seg(t, *D_STEP))


def draw_dill(c, t):
    ss = slip_state("di", t)
    if ss is not None:
        x, y, ang, ph = ss
        mood = "shocked" if ph == "fly" else ("dizzy" if ph == "lie" and t < HELP[0] - 0.3 else "shocked")
        lying(c, x, y, ang, lambda xx, yy: dill(c, xx, yy, mood=mood, look=(0, -1), arm="reach" if ph == "fly" else "down", crown_on=False))
        return
    if t < FALLS["di"][1]:
        x, y, p = fall_xy("di", t)
        dill(c, x, y, mood="scared", look=(0, 1), arm="reach", crown_on=False, rot=0.6 * math.sin(p * 7 + 1))
        return
    x = dill_x(t)
    y = FL - bounce(t, FALLS["di"][1], 90, 0.35) - walk_bob(t, *RUN) - walk_bob(t, *D_MARCH)
    sq = squash(t, FALLS["di"][1], 0.22, 0.3)
    if t >= HELP[1]:
        x = X_AFTER["di"]; y = FL
    # moods through the episode
    if t < T_LOOK:
        dill(c, x, y, mood="dizzy", look=(0, 0), arm="down", crown_on=False, sq=sq); return
    if t < T_SEE:
        dill(c, x, y, mood="angry", look=(-1, -0.3) if t > RUSTLE[0] + 0.3 else (1, 0), arm="down", crown_on=False); return
    if t < RUN[0]:
        dill(c, x, y, mood="shocked", look=(-1, -0.2), arm="up", crown_on=False); return
    if t < HUG[1]:
        if t < T_HMPH:
            dill(c, x, y, mood="proud", look=(-1, 0), arm="down", crown_on=False); return
        if T_TEAR <= t < T_TEAR + 0.9:
            # turns away and wipes a tear
            dill(c, x, y, mood="sad", look=(1, 0.3), arm="up", crown_on=False)
            q = seg(t, T_TEAR, T_TEAR + 0.9)
            c.save(); c.translate(x + 30, y - 200 + 60 * q)
            c.move_to(0, -12); c.curve_to(9, 0, 9, 10, 0, 12); c.curve_to(-9, 10, -9, 0, 0, -12); c.close_path()
            c.set_source_rgba(*ICY, 1 - q); c.fill(); c.restore()
            return
        dill(c, x, y, mood="smug", look=(1, -0.3), arm="cross", crown_on=False); return
    if t < D_MARCH[0]:
        look = (1, -0.3) if t >= T_TURN else (-1, 0)
        mood = "shocked" if T_TURN <= t < WALK[1] else ("frozen" if BOW[0] <= t < BOW[1] else "angry")
        dill(c, x, y, mood=mood, look=look, arm="cross" if t >= WIDE[0] else "down", crown_on=False); return
    if t < SLIPS["di"]:
        k = ease(seg(t, D_MARCH[0], D_MARCH[0] + 0.4))
        dill_sword(c, x, y, k, mood="angry", look=(1, -0.2), glint=1.0 if t >= T_HYA else 0.0)
        return
    # after being helped up: dizzy, then watching
    mood, look = "proud", (1, -0.3)
    if t < HELP[1] + 0.6:
        mood = "dizzy"
    elif t >= TILT[0] and t < TILT_BACK[1]:
        mood, look = "shocked", (0.3, -1)
    elif t >= FLY[0] and t < DROP[1] + 0.3:
        mood, look = "shocked", (-1, -1)
    elif t >= T_GASP:
        mood, look = "shocked", (-1, 0)
    if t >= T_Q:
        mood = "angry" if t < LIDFALL[0] else mood
    if t >= T_UPLOOK:
        mood, look = "scared", (0, -1)
    dill(c, x, y, mood=mood, look=look, arm="down", crown_on=False)


def chip_x(t):
    if t < FALLS["ch"][1]:
        return fall_xy("ch", t)[0]
    if t < RUN[0]:
        return FALLS["ch"][2]
    if t < H_RUN[0]:
        return lerp(FALLS["ch"][2], X_HUG["ch"], ease(seg(t, *RUN)))
    return lerp(X_HUG["ch"], PILE_X - 40, seg(t, *H_RUN) ** 1.5)


def draw_chipx(c, t):
    ss = slip_state("ch", t)
    if ss is not None:
        x, y, ang, ph = ss
        kw = dict(mood="eep" if ph != "lie" else "scared", arms="up", melt=0.15, look=(0, -1))
        lying(c, x, y, ang, lambda xx, yy: draw_chip(c, t, xx, yy, kw, 1.0, 0.0))
        return
    if t < FALLS["ch"][1]:
        x, y, p = fall_xy("ch", t)
        draw_chip(c, t, x, y, dict(mood="scared", arms="up", melt=0.12, look=(0, 1)), 1.0, 0.7 * math.sin(p * 6))
        return
    x = chip_x(t)
    y = FL - bounce(t, FALLS["ch"][1], 80, 0.35) - walk_bob(t, *RUN, h=18)
    kw = dict(mood="happy", arms="down", melt=0.12, look=(-1, 0))
    if t >= HELP[1]:
        x = X_AFTER["ch"]; y = FL
    if t < T_LOOK:
        kw.update(mood="eep", look=(0, -1))
    elif t < T_SEE:
        kw.update(mood="shy", look=(-1, 0))
    elif t < RUN[0]:
        kw.update(mood="eep", arms="up", look=(-1, -0.3))
    elif t < HUG[1]:
        kw.update(mood="happy", arms="out", look=(-1, -0.3), melt=lerp(0.12, 0.3, ease(seg(t, HUG[0], HUG[0] + 1.0))), blush=1.0)
    elif t < H_RUN[0]:
        kw.update(mood="happy", melt=0.22, look=(1, 0))
        if t >= T_TURN:
            kw.update(mood="eep", look=(1, -0.2))
        if WIDE[0] <= t:
            kw.update(mood="giggle", arms="up")
        if t >= D_MARCH[0]:
            kw.update(mood="scared", arms="cover", look=(1, 0))
        if t >= SLIPS["di"] + 0.4:
            kw.update(mood="eep", arms="down", look=(1, 0.5))
    elif t < SLIPS["ch"]:
        kw.update(mood="eep", arms="up", look=(1, 0))
    else:
        kw.update(mood="happy", look=(1, 0), melt=0.2)
        if t < HELP[1] + 0.6:
            kw.update(mood="scared", look=(0, 0))
        elif TILT[0] <= t < TILT_BACK[1]:
            kw.update(mood="eep", look=(0, -1))
        elif FLY[0] <= t < DROP[1] + 0.3:
            kw.update(mood="eep", look=(-1, -1))
        elif t >= T_GASP:
            kw.update(mood="eep", arms="cover", look=(-1, 0))
        if t >= T_Q:
            kw.update(mood="shy", arms="down", look=(-1, 0))
        if t >= T_UPLOOK:
            kw.update(mood="scared", look=(0, -1))
    draw_chip(c, t, x, y, kw, 1.0, 0.0)


def crumb_pos(t):
    """-> x, y, where ('in' filter / 'out')"""
    if t < POP_C[0]:
        return FILT_X + 70, FL + 400, "in"
    if t < OUT_C[0]:
        p = back_out(seg(t, *POP_C))
        return FILT_X + 70, lerp(FL + 120, FL - 210, p), "in"
    if t < OUT_C[1]:
        x, y = hop((FILT_X + 70, FL - 210), (X_HUG["cr"], FL), ease(seg(t, *OUT_C)), 120)
        return x, y, "out"
    if t < C_RUN[0]:
        return X_HUG["cr"], FL, "out"
    return lerp(X_HUG["cr"], PILE_X - 20, seg(t, *C_RUN) ** 1.3), FL - walk_bob(t, *C_RUN, h=26, f=11), "out"


def crumb_load(t):
    """Is Peep sitting on Crumb's head?"""
    return (PEEP_HOP[1] <= t < PEEP_OFF[0]) or t >= DROP[1]


def draw_crumbx(c, t, layer):
    ss = slip_state("cr", t)
    if ss is not None:
        if layer != "out":
            return
        x, y, ang, ph = ss
        mood = "scared" if ph == "fly" else ("dizzy" if t < HELP[0] - 0.3 else "worried")
        lying(c, x, y, ang, lambda xx, yy: crumb_bitten(c, xx, yy, 1.0, mood=mood, look=(0, -1), arm="wave_l" if ph == "fly" else "down"))
        return
    if t >= HELP[1]:
        x, y, where = X_AFTER["cr"], FL, "out"
    else:
        x, y, where = crumb_pos(t)
    if where != layer:
        return
    kw = dict(mood="worried", look=(1, -0.3), arm="down")
    sq = 1.0
    if t < T_SEE:
        kw.update(mood="worried", look=(-1, -0.5) if t < POP_C[1] + 0.2 else (1, -0.2))
    elif t < RUN[0]:
        kw.update(mood="scared", look=(1, 0), arm="wave")
    elif t < HUG[1]:
        kw.update(mood="sheepish", look=(1, -0.2), arm="wave")
        if t >= PEEP_HOP[1]:
            kw.update(look=(0, -1), arm="wave_l")
    elif t < C_RUN[0]:
        kw.update(mood="worried", look=(1, -0.2), arm="down")
        if t >= T_TURN:
            kw.update(mood="scared", look=(1, -0.1))
        if BOW[0] <= t < D_MARCH[0]:
            kw.update(mood="sheepish")
        if t >= D_MARCH[0]:
            kw.update(mood="scared", look=(1, 0))
    elif t < SLIPS["cr"]:
        kw.update(mood="scared", look=(1, 0.3), arm="wave")
    else:
        kw.update(mood="worried", look=(1, -0.3))
        if t < HELP[1] + 0.6:
            kw.update(mood="dizzy")
        elif TILT[0] <= t < TILT_BACK[1]:
            kw.update(mood="worried", look=(0.4, -1))
        elif FLY[0] <= t < DROP[1]:
            kw.update(mood="scared", look=(-1, -1))
        elif t >= DROP[1]:
            kw.update(mood="sheepish", look=(0, -1))
        if t >= T_NOTICE:
            kw.update(mood="worried", look=(-1, 0))
        if t >= T_Q:
            kw.update(mood="worried", look=(-1, -0.2))
        if t >= T_UPLOOK:
            kw.update(mood="scared", look=(0, -1))
    if crumb_load(t):
        t0 = PEEP_HOP[1] if t < PEEP_OFF[0] else DROP[1]
        sq = squash(t, t0, 0.35, 0.25) * 0.97
    c.save()
    if sq != 1.0:
        c.translate(x, y); c.scale(1 / S(sq) ** 0.5, S(sq)); c.translate(-x, -y)
    crumb_bitten(c, x, y, 1.0, **kw)
    c.restore()


def crumb_head_y(t):
    x, y = (X_AFTER["cr"], FL) if t >= HELP[1] else crumb_pos(t)[:2]
    sq = 0.97
    return x, y - 286 * sq


def wilt_state(t):
    """-> x, y, where ('in' / 'out'), ang, look, mood, blush"""
    if t < POP_W[0]:
        return FILT_X - 80, FL + 400, "in", 0.5, (1, 0), "sad", 0.0
    if t < OUT_W[0]:
        p = back_out(seg(t, *POP_W))
        return FILT_X - 80, lerp(FL + 100, FL - 190, p), "in", 0.5 - 0.6 * seg(t, *POP_W), (1, -0.3), "shock" if t < T_SEE + 0.2 else "sad", 0.0
    if t < OUT_W[1]:
        x, y = hop((FILT_X - 80, FL - 190), (X_HUG["wi"], FL), ease(seg(t, *OUT_W)), 110)
        return x, y, "out", 0.0, (1, 0), "sad", 0.0
    x, y = X_HUG["wi"], FL
    ang, look, mood, blush = 0.5, (1, 0), "sad", 0.0
    if HUG[0] <= t < HUG[1]:
        mood = "shy"; look = (1, -0.4)
        if t >= T_PAT:
            ang = -0.3 + 0.45 * math.sin((t - T_PAT) * 7)   # pat pat on Crumb's head
        blush = 0.6
    if T_TURN <= t < D_MARCH[0]:
        look = (1, 0)
    if t >= T_NOTICE:
        look = (1, 0)
    if t >= SLIDE[1]:
        look, mood = (1, -0.3), "sad"
    if t >= SQUINT[0] + 0.3:
        mood = "shy"; look = (0.6, -0.2)
    if t >= T_GASP:
        mood, look, blush = "shock", (1, 0), 0.0
    if t >= T_GASP + 0.5:
        mood, look, blush = "shy", (-1, 0.4), 1.0       # looks away, blushing
        ang = 0.5 + 0.5 * ease(seg(t, T_GASP + 0.5, T_GASP + 1.2))
    if t >= POINTS[0] + 0.9:
        mood, look = "sad", (1, 0.2)
    if t >= T_UPLOOK:
        mood, look = "shock", (0, -1)
    return x, y, "out", ang, look, mood, blush


def draw_wilt(c, t, layer):
    x, y, where, ang, look, mood, blush = wilt_state(t)
    if where != layer:
        return
    wilt11(c, x, y, ang, look, mood=mood, blush=blush)


def peep_state(t):
    """-> x, y (Peep's feet), pkw, rot, sq"""
    pkw = dict(mood="happy", wings="down", look=(-1, 0))
    if t < FALLS["pe"][1]:
        x, y, p = fall_xy("pe", t)
        return x, y, dict(pkw, mood="shock", wings="flap", look=(0, 1)), 0.4 * math.sin(p * 6), 1.0
    if t < PEEP_HOP[0]:
        y = FL - bounce(t, FALLS["pe"][1], 80, 0.35)
        mood = "blink" if t < T_LOOK else ("shock" if t >= T_SEE else "happy")
        return FALLS["pe"][2], y, dict(pkw, mood=mood, look=(-1, 0)), 0.0, squash(t, FALLS["pe"][1], 0.22, 0.3)
    if t < PEEP_HOP[1]:
        x0, y0 = FALLS["pe"][2], FL
        x1, y1 = crumb_head_y(PEEP_HOP[1])
        x, y = hop((x0, y0), (x1, y1), ease(seg(t, *PEEP_HOP)), 330)
        return x, y, dict(pkw, mood="love", wings="flap", look=(-1, 0.5)), 0.0, 1.0
    if t < PEEP_OFF[0]:
        x, y = crumb_head_y(t)
        mood = "love" if t < HUG[1] else "happy"
        look = (1, 0) if t >= T_TURN else (0, 1)
        if WIDE[0] <= t:
            mood = "proud"
        return x, y, dict(pkw, mood=mood, wings="hug" if t < HUG[1] else "down", look=look), 0.0, squash(t, PEEP_HOP[1], 0.3, 0.2)
    if t < PEEP_OFF[1]:
        x0, y0 = crumb_head_y(PEEP_OFF[0])
        x, y = hop((x0, y0), (PEEP_X, FL), ease(seg(t, *PEEP_OFF)), 120)
        return x, y, dict(pkw, mood="happy", wings="flap", look=(1, 0)), 0.0, 1.0
    if t < FLY[0]:
        mood, look, wings = "happy", (1, 0), "down"
        if t >= D_MARCH[0]:
            mood, wings = "shock", "hug"
        if SLIPS["di"] + FALL_D <= t < HELP[0]:
            mood = "blink" if int(t * 3) % 2 else "shock"
        if TILT[0] <= t < TILT_BACK[1]:
            mood, look = "shock", (0, -1)
        if t >= TILT_BACK[1]:
            mood, look, wings = "proud", (0, -1), "salute"
        return PEEP_X, FL, dict(pkw, mood=mood, look=look, wings=wings), 0.0, squash(t, PEEP_OFF[1], 0.22, 0.2)
    if t < FLY[1]:
        p = seg(t, *FLY)
        y = FL - 560 * ease_out(p) + 18 * math.sin(t * 30)
        x = PEEP_X + 60 * math.sin(p * 4)
        tired = p > 0.7
        return x, y, dict(pkw, mood="chirp" if not tired else "blink", wings="flap", look=(0, -1)), 0.0, 1.0
    if t < DROP[1]:
        p = seg(t, *DROP)
        x0, y0 = PEEP_X + 60 * math.sin(4), FL - 560
        x1, y1 = crumb_head_y(DROP[1])
        return lerp(x0, x1, ease(p)), lerp(y0, y1, p * p), dict(pkw, mood="shock", wings="down", look=(0, 1)), 0.3 * math.sin(p * 9), 1.0
    x, y = crumb_head_y(t)
    mood, look = "blink", (0, 0)
    if t >= DROP[1] + 0.6:
        mood, look = "happy", (-1, 0)
    if t >= T_GASP:
        mood, look = "shock", (-1, 0.3)
    if t >= T_UPLOOK:
        mood, look = "shock", (0, -1)
    return x, y, dict(pkw, mood=mood, look=look, wings="down"), 0.0, squash(t, DROP[1], 0.3, 0.3)


def draw_peepx(c, t):
    x, y, pkw, rot, sq = peep_state(t)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1 / S(sq) ** 0.4, S(sq)); c.translate(-x, -y)
    draw_peep(c, t, x, y, **pkw)
    c.restore()
    # Squeak rides on Peep's head throughout
    hy = y - 192 * sq
    skw = dict(eyes="open", look=pkw["look"])
    if pkw["mood"] in ("shock",):
        skw["eyes"] = "wide"
    if t < FALLS["pe"][1] or FLY[0] <= t < DROP[1]:
        skw["eyes"] = "wide"
    squeak_duck(c, x, hy - bounce(t, FALLS["pe"][1], 40, 0.3), SQ_S, t=t, rot=rot * 1.2, **skw)


def sud_state(t):
    """-> x, y(centre), kw, sq"""
    kw = dict(eyes=1.0, grin=0.0, look=(1, 0.3))
    yc = FL - 120 * SUD_S
    if t < FALLS["su"][1]:
        x, y, p = fall_xy("su", t)
        return x, y - 120 * SUD_S, dict(kw, grin=1.0, look=(0, 1)), 1.0
    sq = squash(t, FALLS["su"][1], 0.4, 0.4)
    x = lerp(FALLS["su"][2], X_HUG["su"], ease(seg(t, *RUN)))
    if t < T_LOOK:
        kw.update(grin=1.0, look=(1, 0.5))
    elif t < HUG[1]:
        kw.update(grin=1.0, look=(1, 0))
    else:
        kw.update(grin=0.0, look=(1, 0))
        if WIDE[0] <= t < D_MARCH[0]:
            kw["grin"] = 1.0
        if T_HEH <= t < HELP[1]:
            kw.update(grin=1.0)
        if T_GASP <= t:
            kw.update(grin=0.0, look=(1, 0))
    y = yc + 120 * SUD_S * (1 - sq) - bounce(t, FALLS["su"][1] + 0.4, 50, 0.3)
    return x, y, kw, sq


def draw_sud(c, t):
    x, y, kw, sq = sud_state(t)
    sudsy(c, x, y, SUD_S, eyes=kw["eyes"], grin=kw["grin"], look=kw["look"], sq=sq, t=t, blink=(int(t * 10) % 41 == 0))
    if t >= T_UPLOOK + 0.2:
        sud_visor(c, x, y, SUD_S, ease_out(seg(t, T_UPLOOK + 0.2, T_UPLOOK + 0.5)), t)
    if FALLS["su"][1] <= t < FALLS["su"][1] + 1.4 or HUG[0] <= t < HUG[1]:
        bubbles(c, t, x, y - 60, n=6, spread=140, t0=FALLS["su"][1], rise=260, rate=0.8)


# ---- Slip ----
def slip_pose(t):
    """-> dict of slip() kwargs, plus 'x', 'y', and visible"""
    d = dict(face=-1, mood="sly", look=(-1, 0), arms="flop", arms_b=None, arms_k=0.0, rot=0.0, hat=(0, 0, 0), sq=1.0, cape_flow=0.0, tremble=0.0)
    if t < T_PEEK:
        return None
    if t < WALK[0]:
        # leaning out from behind the paper ball
        p = ease_out(seg(t, T_PEEK, T_PEEK + 0.45))
        d.update(x=BALL_X - lerp(20, 170, p), y=FL, rot=-0.4 * p, look=(-1, 0), mood="smirk")
        return d
    if t < WALK[1]:
        p = seg(t, *WALK)
        if p < 0.6:            # struts out...
            x = lerp(BALL_X - 170, 1020, ease(p / 0.6))
        else:                  # ...and moonwalks back to centre stage
            x = lerp(1020, SLIP_X1, ease((p - 0.6) / 0.4))
        y = FL - 18 * abs(math.sin(t * 8))
        d.update(x=x, y=y, arms="strut", rot=0.12 * math.sin(t * 8), cape_flow=0.6, mood="smirk")
        return d
    x, y = SLIP_X1, FL
    d.update(x=x, y=y)
    if t < TIP[0]:
        d.update(mood="smirk", arms="strut", arms_b="flop", arms_k=seg(t, WALK[1], TIP[0]))
        return d
    if t < BOW[0]:
        p = seg(t, *TIP)
        k = math.sin(math.pi * p)
        d.update(mood="grin", arms="flop", arms_b="tip", arms_k=ease(min(1, p * 3)) * (1 - ease(seg(t, TIP[1] - 0.2, TIP[1]))),
                 hat=(50 * k, -0.35 * k, 0))
        return d
    if t < WIDE[0]:
        p = seg(t, *BOW)
        k = math.sin(math.pi * p)
        d.update(mood="sly", arms="flop", arms_b="bow", arms_k=k, rot=-0.55 * k, look=(-1, 0.6 * k))
        return d
    if t < ARM_FLOOR[0]:
        p = seg(t, *WIDE)
        k = ease(min(1, p * 4)) * (1 - ease(seg(t, WIDE[1] - 0.3, WIDE[1])))
        d.update(mood="grin", arms="flop", arms_b="wide", arms_k=k, sq=1 + 0.05 * k, rot=0.04 * math.sin(t * 6) * k)
        if t >= D_MARCH[0]:
            d.update(mood="smirk", look=(-1, 0))
        return d
    if t < HELP[0]:
        k = ease(seg(t, *ARM_FLOOR))
        d.update(mood="smirk", arms="flop", arms_b="floor", arms_k=k, look=(-1, 0.4))
        if t >= SLIPS["di"] and t < SLIPS["di"] + 0.6:
            d.update(mood="grin")
        if t >= T_HEH:
            d.update(mood="chuckle", rot=0.05 * math.sin(t * 25))
        return d
    if t < T_POINT:
        p = seg(t, *HELP)
        k = math.sin(math.pi * p)
        d.update(mood="grin", arms="floor", arms_b="lift", arms_k=min(1, p * 2.5), rot=-0.2 * k)
        return d
    if t < T_NOTICE:
        k = ease(seg(t, T_POINT, T_POINT + 0.3)) * (1 - ease(seg(t, TILT_BACK[1], TILT_BACK[1] + 0.3)))
        d.update(mood="sly", arms="lift" if t < T_POINT + 0.01 else "flop", arms_b="up", arms_k=k, look=(0, -1) if k > 0.5 else (-1, 0))
        if FLY[0] <= t:
            d.update(mood="smirk", look=(-0.6, -1))
        if DROP[1] <= t:
            d.update(mood="chuckle")
        return d
    if t < SLIDE[0]:
        d.update(mood="sly", look=(-1, 0))
        if t >= T_DOUBLE:
            d.update(mood="gasp" if t < T_DOUBLE + 0.15 else "squint", look=(-1, 0))
        return d
    if t < SLIDE[1]:
        p = seg(t, *SLIDE)
        d.update(x=lerp(SLIP_X1, SLIP_X2, ease(p)), mood="squint", arms="strut", rot=-0.1, cape_flow=1.0)
        return d
    x = SLIP_X2
    d.update(x=x)
    if t < T_GASP:
        p = seg(t, *SQUINT)
        d.update(mood="squint", arms="chin", rot=-0.3 * ease(min(1, p * 3)), look=(-1, -0.2))
        return d
    if t < POINTS[0]:
        p = seg(t, *HATPOP)
        lift = 260 * math.sin(math.pi * p)
        d.update(mood="gasp", arms="gasp", rot=0.1 * (1 - p), hat=(lift, 2 * math.pi * p, 0), look=(-1, 0), sq=1 + 0.1 * math.sin(math.pi * p))
        return d
    k = ease(seg(t, POINTS[0], POINTS[0] + 0.3))
    d.update(mood="gasp", arms="gasp", arms_b="point", arms_k=k, look=(-1, 0), tremble=8.0)
    if t >= T_UPLOOK:
        d.update(mood="gasp", look=(0, -1), arms="flop", arms_b=None, arms_k=0, tremble=0)
    return d


def draw_slip(c, t):
    d = slip_pose(t)
    if d is None:
        return
    x, y = d.pop("x"), d.pop("y")
    slip(c, x, y, t=t, **d)


def draw_duck(c, t):
    k = math.sin(math.pi * seg(t, *NOD)) if NOD[0] <= t < NOD[1] else 0.0
    yogurt_cup(c, DUCK_X, DUCK_Y)
    dy = DUCK_Y - 186
    clean_duck(c, DUCK_X, dy, tilt=-0.25 * k, gaze=-0.6, s=DUCK_S, frosty=1.0)
    party_hat(c, DUCK_X, dy, DUCK_S, -0.25 * k)


# ======================================================================
#   eyes in the dark
# ======================================================================
def dark_eyes(c, t):
    """After the SLAM: just everyone's eyes, glowing in the black (world coords)."""
    # (x, y, r, kind, blink offset)
    wx = X_HUG["wi"]
    to_w = ease(seg(t, T_LOOKW, T_LOOKW + 0.4))
    hx, hy = crumb_head_y(t)
    eyes = [
        ("wi", wx, FL - 150, 15, 0.0),
        ("sl", SLIP_X2, FL - 150 * 1.05, 20, 0.7),
        ("cr", X_AFTER["cr"], FL - 160, 17, 1.3),
        ("pe", hx, hy - 120, 18, 0.4),
        ("sq", hx, hy - 192 - 80, 12, 1.9),
        ("ch", X_AFTER["ch"], FL - 150, 13, 1.0),
        ("di", X_AFTER["di"], FL - 205, 19, 1.6),
        ("su", X_HUG["su"] + 30, FL - 150, 20, 0.2),
    ]
    for name, x, y, r, off in eyes:
        k = ease_out(seg(t, T_SLAM + 0.15 + off * 0.25, T_SLAM + 0.45 + off * 0.25))
        if k <= 0:
            continue
        bl = 0.0
        tb = T_SLAM + 0.9 + off
        if tb <= t < tb + 0.2:
            bl = math.sin(math.pi * seg(t, tb, tb + 0.2))
        if name == "wi" and T_WBLINK <= t < T_WBLINK + 0.3:
            bl = math.sin(math.pi * seg(t, T_WBLINK, T_WBLINK + 0.3))
        look0 = math.sin(t * 2 + off * 3) * 0.8
        look = lerp(look0, -1.0 if x > wx else 1.0, to_w)
        if name == "wi":
            look = lerp(look0, 0.0, to_w)
        r = r * 1.7
        ry = r * 1.15 * k * (1 - 0.92 * bl)
        sep = r * 1.25
        for ex in (-sep, sep):
            if ry < 1:
                continue
            ellipse(c, x + ex, y, r * k, ry, (0.96, 0.96, 0.9), stroke=False)
            c.save(); c.translate(x + ex, y); c.scale(r * k, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.save(); c.clip()
            ellipse(c, x + ex + r * 0.45 * look, y + 2, r * 0.45, r * 0.5, INK, stroke=False)
            if name == "sl":        # Slip keeps his heavy half-lids, even in the dark
                c.rectangle(x + ex - r - 2, y - ry - 2, 2 * r + 4, ry * (0.9 if t < T_LOOKW + 0.8 else 1.15))
                c.set_source_rgb(*hexc("#5C4A0F")); c.fill()
            c.restore()


# ======================================================================
#   scene
# ======================================================================
def light_k(t):
    if t < LIDFALL[0]:
        return 1.0
    p = seg(t, *LIDFALL)
    return 1 - p ** 1.6


def scene(c, t):
    bin_inside(c, t, light_k(t))
    torn_bag(c)
    junk(c)
    peel_pile(c, t)
    # Slip hides behind the ball at first
    if t < WALK[0] + 0.5:
        draw_slip(c, t)
        paper_ball(c, BALL_X, FL + 20, 1.0)
    else:
        paper_ball(c, BALL_X, FL + 20, 1.0)
    draw_duck(c, t)
    draw_sud(c, t)
    # the coffee filter with Crumb and Wilt inside
    wig = 0.0
    if RUSTLE[0] <= t < POP_C[1]:
        wig = 10 * math.sin(t * 40) * math.sin(math.pi * seg(t, RUSTLE[0], POP_C[1]))
    coffee_filter_back(c, FILT_X, FL, wig)
    c.save(); c.rectangle(-5000, -5000, 10000, 5000 + FL - FH + 20); c.clip()
    draw_wilt(c, t, "in")
    draw_crumbx(c, t, "in")
    c.restore()
    coffee_filter_front(c, FILT_X, FL, wig)
    # everyone else (back to front)
    draw_wilt(c, t, "out")
    if t >= WALK[0] + 0.5 and t < SLIDE[0]:
        draw_slip(c, t)
    # the slipped pile draws bottom-up: Dill, Crumb, Chip
    draw_dill(c, t)
    draw_crumbx(c, t, "out")
    draw_chipx(c, t)
    draw_peepx(c, t)
    if t >= SLIDE[0]:
        draw_slip(c, t)
    effects(c, t)
    words(c, t)


def effects(c, t):
    # landing puffs (peel bits fly)
    for name in ("di", "ch", "pe", "su"):
        t0 = FALLS[name][1]
        if t0 <= t < t0 + 0.5:
            q = seg(t, t0, t0 + 0.5)
            x = FALLS[name][2]
            big = 1.6 if name == "su" else 1.0
            for j in range(6):
                a = math.pi + (j + 0.5) * math.pi / 6
                r = (90 + 160 * ease_out(q)) * big
                c.save(); c.translate(x + r * math.cos(a), FL + 0.5 * r * math.sin(a) + 220 * q * q); c.rotate(j + q * 6)
                ellipse(c, 0, 0, 22 * big * (1 - q) + 4, 9 * big * (1 - q) + 3, hexc("#FD7E14" if j % 2 else "#8FBF5A"), lw=3)
                c.restore()
    # hearts in the hug
    if HUG[0] + 0.3 <= t < HUG[1]:
        for j in range(4):
            q = ((t - HUG[0]) * 0.7 + j / 4) % 1
            heart(c, X_HUG["cr"] + 140 * (j - 1.5), FL - 600 - 200 * q, 1.0, 1 - q)
    # the hat-tip sparkle
    if TIP[0] + 0.3 <= t < TIP[1] + 0.3:
        q = seg(t, TIP[0] + 0.3, TIP[1] + 0.3)
        star(c, SLIP_X1 - 20, FL - 420, 30 * math.sin(math.pi * q), q * 2, WHITE)
    # the mayor's kingdom sparkles
    if WIDE[0] + 0.2 <= t < WIDE[1]:
        rnd = random.Random(11)
        for j in range(12):
            sx, sy = rnd.uniform(0, 1500), rnd.uniform(FL - 500, FL + 80)
            q = ((t - WIDE[0]) * 1.3 + j / 12) % 1
            star(c, sx, sy, 22 * math.sin(math.pi * q), q * 3, YEL)
    # slips: a slick streak on the strip
    for name, ts in SLIPS.items():
        if ts <= t < ts + 0.3:
            q = seg(t, ts, ts + 0.3)
            c.set_source_rgba(1, 1, 1, 1 - q); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for j in range(3):
                c.move_to(PILE_X - 40 + 30 * j, FL - 20 - 30 * j); c.line_to(PILE_X + 80 + 30 * j + 60 * q, FL - 60 - 30 * j - 40 * q); c.stroke()
    # BONK stars over the pile
    top = dict(di=SLIPS["di"] + FALL_D, cr=SLIPS["cr"] + FALL_D, ch=SLIPS["ch"] + FALL_D)
    stars_over(c, t, PILE_X - 260, FL - 280, top["di"], HELP[0])
    stars_over(c, t, PILE_X - 220, FL - 430, top["cr"], HELP[0], n=4, r=80)
    stars_over(c, t, PILE_X - 200, FL - 560, top["ch"], HELP[0], n=3, r=70)
    # Peep's frantic flapping: feather puffs
    if FLY[0] <= t < FLY[1]:
        x, y = peep_state(t)[:2]
        for j in range(3):
            q = ((t - FLY[0]) * 2.5 + j / 3) % 1
            ellipse(c, x + 140 * (j - 1), y - 80 + 160 * q, 12, 7, hexc("#FFF3BF"), lw=3)
    # Slip's gasp: shock rings
    if T_GASP <= t < T_GASP + 0.6:
        q = seg(t, T_GASP, T_GASP + 0.6)
        for j in range(2):
            r = 120 + 260 * ease_out(q) + 60 * j
            c.set_source_rgba(1, 1, 1, (1 - q) * 0.8); c.set_line_width(8)
            c.arc(SLIP_X2, FL - 170, r, 0, 2 * math.pi); c.stroke()


# ======================================================================
#   words
# ======================================================================
def words(c, t):
    def w(s, x, y, size, col, t0, d, rot=0.0):
        word(c, t, s, x, y, size, col, t0, t0 + d, rot)
    w("AAAAH!", 470, FALL_Y0 + 450 + 700 * seg(t, 0, 0.7), 110, YEL, 0.0, 0.7, -0.06)
    for name, col in (("di", WHITE), ("ch", WHITE), ("pe", WHITE)):
        w("FWUMP!", FALLS[name][2] + 20, FL - 400, 96, col, FALLS[name][1], 0.45, 0.06 if name != "ch" else -0.06)
    w("FWUMP!!", FALLS["su"][2] + 200, FL - 520, 150, YEL, FALLS["su"][1], 0.6, -0.05)
    w("rustle", FILT_X + 20, FL - 380, 64, WHITE, RUSTLE[0] + 0.1, 0.45, 0.06)
    w("rustle", FILT_X - 60, FL - 420, 64, WHITE, RUSTLE[0] + 0.55, 0.45, -0.06)
    w("POP!", FILT_X + 120, FL - 560, 100, YEL, POP_C[0] + 0.05, 0.45, 0.06)
    w("pop!", FILT_X - 160, FL - 480, 80, YEL, POP_W[0] + 0.05, 0.4, -0.06)
    w("!!", 860, FL - 520, 130, RED, T_SEE, 0.55, 0.08)
    w("peep!", X_HUG["cr"] + 160, FL - 720, 80, PINKY, PEEP_HOP[1], 0.5, 0.06)
    w("awww!", X_HUG["cr"] + 60, FL - 880, 110, PINKY, HUG[0] + 0.4, 1.1, -0.04)
    w("pat pat", X_HUG["wi"] - 20, FL - 470, 60, WHITE, T_PAT + 0.2, 0.9, -0.06)
    w("hmph!", X_HUG["di"] + 50, FL - 430, 80, RED, T_HMPH, 0.6, 0.06)
    w("sniff", X_HUG["di"] + 80, FL - 420, 64, ICY, T_TEAR + 0.1, 0.7, -0.05)
    # Slip
    w("?", BALL_X - 60, FL - 560, 110, WHITE, T_PEEK + 0.2, 0.5, 0.06)
    w("!", 640, FL - 520, 120, RED, T_TURN, 0.45, -0.06)
    w("!", 820, FL - 540, 110, RED, T_TURN + 0.08, 0.4, 0.06)
    w("ting!", SLIP_X1 + 40, FL - 520, 76, WHITE, TIP[0] + 0.35, 0.5, 0.06)
    w("ta-daaa!", SLIP_X1 - 220, FL - 620, 110, YEL, WIDE[0] + 0.2, 1.2, -0.05)
    w("ooooh!", 520, FL - 640, 84, WHITE, WIDE[0] + 0.6, 0.9, 0.05)
    # war
    w("GRRR!", X_HUG["di"] + 40, FL - 520, 100, RED, T_GRR, 0.6, -0.06)
    w("HYAAA!", 860, FL - 600, 120, RED, T_HYA, 0.5, 0.06)
    w("flop.", 1080, FL - 120, 60, WHITE, ARM_FLOOR[1] - 0.1, 0.5, -0.05)
    for name, ts in SLIPS.items():
        w("FWIP!", PILE_X + 140, FL - 330 - (40 if name == "cr" else 0), 100, WHITE, ts, 0.45, 0.06)
        w("BONK!", PILE_X - 220, FL - 420 - PILE_Y[name], 120, YEL, ts + FALL_D, 0.5, -0.06 if name != "cr" else 0.06)
    w("eep!", X_HUG["ch"] + 60, FL - 380, 76, ICY, H_RUN[0], 0.5, 0.06)
    w("heh heh heh", SLIP_X1 - 60, FL - 520, 66, WHITE, T_HEH, 1.0, -0.05)
    w("hup!", PILE_X - 100, FL - 520, 80, WHITE, HELP[0] + 0.1, 0.5, 0.05)
    w("flap flap flap", PEEP_X + 40, FL - 860, 70, WHITE, FLY[0] + 0.2, 0.9, -0.05)
    w("...", PEEP_X + 160, FL - 820, 90, WHITE, FLY[1] - 0.35, 0.4, 0.0)
    w("FWUMP!", X_AFTER["cr"] + 100, FL - 560, 90, WHITE, DROP[1], 0.5, 0.06)
    # Wilt
    w("?", SLIP_X1 - 40, FL - 470, 100, WHITE, T_NOTICE, 0.35, 0.06)
    w("!?", SLIP_X1 - 40, FL - 480, 110, RED, T_DOUBLE, 0.35, -0.06)
    w("hmmm...", (SLIP_X2 + X_HUG["wi"]) / 2 + 60, FL - 470, 66, WHITE, SQUINT[0] + 0.2, 0.8, 0.04)
    w("GASP!", SLIP_X2 + 40, FL - 560, 120, YEL, T_GASP, 0.6, -0.05)
    w("!!!", SLIP_X2 + 30, FL - 700, 110, RED, T_GASP + 0.1, 0.6, 0.06)
    w("?", X_AFTER["cr"], FL - 820, 100, WHITE, T_Q, 1.2, 0.06)
    w("?", X_AFTER["ch"] + 10, FL - 400, 90, WHITE, T_Q + 0.12, 1.1, -0.06)
    w("?!", X_AFTER["di"] + 30, FL - 440, 100, WHITE, T_Q + 0.24, 1.0, 0.06)
    w("creeeak...", 720, FL - 900, 90, WHITE, LIDFALL[0] + 0.05, 0.7, -0.04)
    w("SLAM!", 700, FL - 640, 200, WHITE, T_SLAM, 0.6, -0.05)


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


def _k(t, cx, z, cy=None):
    return (t, cx, FL - 960 / z + 250 if cy is None else cy, z)


CAMK = [
    _k(0.0, 700, 1.2, FL - 1150),
    _k(0.9, 760, 1.1),
    _k(1.8, 820, 1.0),
    _k(2.4, 580, 0.85),
    _k(3.3, 560, 0.95),
    _k(4.1, 470, 1.2),
    _k(5.6, 560, 1.0),
    _k(6.4, 540, 1.25),
    _k(9.7, 560, 1.25),
    _k(10.3, 960, 0.95),
    _k(11.9, 1000, 1.0),
    _k(12.3, 1110, 1.5),
    _k(13.9, 1100, 1.4),
    _k(14.4, 820, 0.9),
    _k(15.9, 820, 0.9),
    _k(16.4, 960, 1.2),
    _k(17.3, 960, 1.2),
    _k(18.0, 860, 1.05),
    _k(21.0, 900, 1.1),
    _k(23.3, 950, 1.1),
    _k(TILT[0], 950, 1.1),
    _k(TILT[1], 760, 0.62, (RIM + FL) / 2 - 120),
    _k(TILT_BACK[0], 760, 0.62, (RIM + FL) / 2 - 120),
    _k(TILT_BACK[1], 560, 0.95, FL - 650),
    _k(DROP[1], 600, 1.0),
    _k(T_NOTICE, 800, 1.0),
    _k(SLIDE[0], 800, 1.0),
    _k(SLIDE[1], 390, 1.4),
    _k(T_GASP, 380, 1.5),
    _k(POINTS[0], 400, 1.45),
    _k(T_Q, 600, 1.05),
    _k(LIDFALL[0], 600, 1.05),
    _k(T_SLAM, 600, 1.15),
    _k(T_LOOKW, 520, 1.25),
    _k(END_T, 270, 1.6, FL - 170),
]


def cam(t):
    cx, cy, z = ckeys(CAMK, t)
    shakes = [(FALLS[n][1], 10 if n != "su" else 22) for n in FALLS] + [(SLIPS[n] + FALL_D, 10) for n in SLIPS] + \
             [(T_SLAM, 26), (DROP[1], 8), (T_GASP, 10), (DUNS[0], 8)]
    for t0, amp in shakes:
        if t0 <= t < t0 + 0.3:
            q = amp * (1 - seg(t, t0, t0 + 0.3)) / max(z, 0.3); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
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
    # the bin is dim; darker toward the edges
    g = cairo.RadialGradient(W / 2, H * 0.45, 300, W / 2, H * 0.45, 1300)
    g.add_color_stop_rgba(0, 0, 0, 0.03, 0.0); g.add_color_stop_rgba(1, 0, 0, 0.03, 0.4)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if t >= LIDFALL[0]:
        k = 1 - light_k(t)
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0.02, 0.45 * k); c.fill()
    if t >= T_SLAM:
        c.rectangle(0, 0, W, H); c.set_source_rgb(0.01, 0.01, 0.02); c.fill()
        if t < T_SLAM + 0.1:
            c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
        c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
        dark_eyes(c, t)
        def w(s, x, y, size, col, t0, d, rot=0.0):
            word(c, t, s, x, y, size, col, t0, t0 + d, rot)
        w("SLAM!", 640, FL - 760, 200, WHITE, T_SLAM, 0.7, -0.05)
        c.restore()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.6, 0.1, 0.1, 0.22); c.fill()
    if t >= END_T - 0.45:
        x, y = X_HUG["wi"], FL - 150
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
