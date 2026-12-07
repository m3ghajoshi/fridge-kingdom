"""FRIDGE KINGDOM — Episode 25: "The Duck in the Dark". 40.0s, 1080x1920 @ 30fps.

Variant A (title card first).

Continues from Ep 24: everyone stares up at the vent that squeaked back. "Psst!": Wilt pops up out of the crisper drawer
and waves everyone down. Squeak dives in first, then Dill, then Crumb with Peep. The Duck stays on the throne. In the drawer,
Wilt pulls back a second lettuce curtain (and the Duck is already sitting behind it): new scratchings of TWO Ducks, one
sliding down out of the vent at night, swapping places. Sepia flashback to the dark fridge of Ep 4: Crumb (in the crown)
hides behind his egg wall; Squeak pops upside down out of the vent, drops beside the Duck and winks; the lights go out
and two pairs of eyes hop about in the dark: every time it's light again the two Ducks have swapped. Dill comes home:
?!, the Duck is on his throne; behind him Squeak waves from the milk carton and zips back up the vent. Back in the
drawer Dill and Crumb look at each other, at the Duck, at Squeak. Crumb faints onto Peep. Squeak acts it out, sliding
down the scratched slide, landing beside the Duck and sitting perfectly still for once (the Duck's one motion: it slides
its eyes to Squeak). Peep copies the slide and lands on the Duck's head. Wilt sighs and pulls down one last leaf: the
newest drawing is the crowned shadow from the freezer, crying icicles. Squeak stops moving. A scratched tear falls out
of the drawing and lands as real ice (TINK). DUN DUN.
"""
import os
import math, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import cairo
from ep1 import (crown, dill, crumb, duck, fridge_bg, ellipse, rrect, star, text, iris, hexc, seg, ease, ease_out, lerp,
                 back_out, dark_overlay, INK, GOLD, FLOOR, TOP, W, H, FPS, S)
from ep2 import end_card, jello
from ep4 import egg_wall, wall_pos, toothpick_spear, shell
from ep6 import drawer_front, drawer_back
from ep9 import fat_peep, crumb_bitten
from ep10 import ceiling_vent, frost, frost_cloud, VENT_X
from ep11 import wilt11, wilt_tip, sline, scircle, glow_at, curtain, FL, WALL, PALE, PALE_D, BROWN, SCR, TWIG
from ep12 import word, hop
from ep13 import ceiling
from ep14 import clean_duck
from ep16 import keyed, butter_rink
from ep21 import mist, splats, JX
from ep22 import squeak_duck, scarf_flat, SQ_S
from ep23 import draw_chip, draw_dill_full, DILL_HEAD
import ep24

DUR = 40.0
END_T = 38.5
T_START = 2.0
DIM = 0.22
FAT = 1.5
DUCK_S = 1.2
RED = (1, 0.35, 0.35)
ICY = hexc("#A5D8FF")
YEL = hexc("#FFE066")
LEAFY = hexc("#C5D86D")

# ---------------- timing ----------------
# A: the shelf
T_PSST = 2.7
T_LOOKDOWN = 3.1
WAVE = (3.3, 4.7)
T_SQGO = 4.5
T_SQIN = 5.15
T_DIGO = 5.1
T_DIIN = 5.75
T_CRGO = 5.45
T_CRIN = 6.1
T_WDOWN = 4.9
T_CUT = 6.5
# B: the curtain and the mural
LANDS = (6.75, 7.05, 7.35)      # Squeak, Dill, Crumb
T_WALK = 7.5
T_PULL = 8.5
T_OPEN = 9.6
T_SEEDUCK = 9.9
HL = (10.7, 11.5, 12.2)          # moon/vent, slide, the swapping pair
# C: flashback
T_FB = 13.2
F_POP = 13.9
F_LOOKS = (14.4, 14.8)
F_DROP = 15.1
F_LAND = 15.5
F_WINK = 15.8
BLINK_D = 0.28
BLINKS = (16.5, 17.7, 18.5, 19.1, 19.6)
F_HOME = 19.6                    # the last blink: Dill is home
F_SEE = 20.3
F_WAVE = 20.9
F_ZIP = 21.6
T_BACK = 22.3
# D: the penny drops
T_LOOK1 = 22.8                   # at each other
T_LOOK2 = 23.6                   # at the Duck
T_LOOK3 = 24.3                   # at Squeak
T_GASP = 24.9
T_FAINT = 25.6
T_FLAT = 26.1
T_PPOP = 26.8
# E: acting it out
T_CLIMB = 27.4
T_TOP = 28.0
T_SLIDE = 28.2
T_SLEND = 28.9
T_SQLAND = 29.4
T_STILL = 29.6
T_GAZE = 30.2
T_GIGGLE = 30.9
T_PGO = 31.3
T_PTOP = 31.75
T_PEND = 32.35
T_PLAND = 32.8
# F: the newest drawing
T_SIGH = 33.1
T_WTO = 33.4
T_RIP = 34.4
T_SEEK = 34.7
T_QUIET = 35.4
T_TEAR = 36.1
T_TINK = 36.75
DUNS = (37.2, 37.7)

# ---------------- places in the drawer ----------------
DI_X, CR_X, PE_X, DK_X, SQ_X, WI_X = 1105, 1265, 1455, 1645, 1830, 1965
KING = (2480, 860)
SL = [(1262, 610), (1250, 980), (1330, 1150), (1520, 1130)]      # the scratched slide (bezier)


def bez(p):
    q = 1 - p
    return tuple(q ** 3 * a + 3 * q * q * p * b + 3 * q * p * p * d + p ** 3 * e for a, b, d, e in zip(*SL))


def blink_k(t):
    """1 while the lights are out in the flashback."""
    for b in BLINKS:
        if b <= t < b + BLINK_D:
            return seg(t, b, b + BLINK_D)
    return None


# ---------------- title card (variant A) ----------------
def title_card(c, t):
    g = cairo.RadialGradient(W / 2, 820, 50, W / 2, 820, 1300)
    g.add_color_stop_rgb(0, *hexc("#9775FA")); g.add_color_stop_rgb(0.4, *hexc("#3B2F80")); g.add_color_stop_rgb(1, *hexc("#0B1026"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for j in range(22):
        rnd = random.Random(j)
        star(c, rnd.uniform(40, 1040), rnd.uniform(60, 1300), 9 + 7 * math.sin(t * 5 + j), j + t, (1, 1, 0.85))
    for i, wd in enumerate(["FRIDGE", "KINGDOM"]):
        p = back_out(seg(t, 0.1 + i * 0.25, 0.55 + i * 0.25))
        c.save(); c.translate(W / 2, 600 + i * 170 + 8 * math.sin(t * 6 + i)); c.rotate(0.04 * (1 if i else -1))
        c.scale(S(p), S(p)); text(c, wd, 0, 0, 170, GOLD if i else (1, 1, 1), olw=22); c.restore()
    crown(c, W / 2 + 190, 460, 1.6 * back_out(seg(t, 0.6, 1.0)), 0.25)
    q = ease_out(seg(t, 0.9, 1.3))
    if q > 0:
        c.save(); c.translate(W / 2, 1010 + (1 - q) * 50)
        text(c, "Episode 25:", 0, 0, 60, (1, 1, 1), olw=10)
        text(c, "The Duck in the Dark", 0, 95, 88, hexc("#FFF3BF"), outline=INK, olw=14)
        c.restore()
    # two ducks swapping places every beat
    k = int(t / 0.5) % 2
    h = 60 * math.sin(math.pi * ((t / 0.5) % 1))
    ax, bx = (320, 760) if k == 0 else (760, 320)
    clean_duck(c, ax, 1700, s=1.5)
    squeak_duck(c, bx, 1700 - h, 1.5, beak=0.5 * h / 60, t=t)


# ---------------- A: the shelf ----------------
def shelf_wilt(t):
    if t < T_PSST or t > T_WDOWN + 0.5:
        return None
    y = lerp(FLOOR + 560, FLOOR + 250, back_out(seg(t, T_PSST, T_PSST + 0.35)))
    if t >= T_WDOWN:
        y = lerp(FLOOR + 250, FLOOR + 640, ease(seg(t, T_WDOWN, T_WDOWN + 0.5)))
    ang = -1.1
    if t >= WAVE[0]:
        ang = -1.1 + 0.55 * math.sin((t - WAVE[0]) * 11)
    return y, ang


def spun(x, y, rot, h=100):
    """Feet position so that a duck rotated by rot turns about its body centre."""
    return x - h * math.sin(rot), y - h + h * math.cos(rot)


def into_drawer(a, t, t0, t1, tx):
    p = seg(t, t0, t1)
    x, y = hop(a, (tx, FLOOR + 420), p, 330)
    return x, y, p


def shelf_scene(c, t):
    ep24.fridge24(c, DIM, 39.0)
    frost(c, t, 1.0); ceiling(c, DIM); ceiling_vent(c, DIM)
    butter_rink(c, 1.0); splats(c, 30.0); mist(c, t, 0.35)
    scarf_flat(c, 610, FLOOR + 2)
    ellipse(c, 920, TOP + 2, 200, 12, (0.72, 0.88, 1.0), lw=3)
    jello(c, JX, FLOOR, 0.0)
    up = t < T_LOOKDOWN
    # Chip stays by his cold spot, waving them off
    draw_chip(c, t, 885, FLOOR, dict(mood="scared", look=(-0.3, -1), shiver=1.0) if up else
              dict(mood="shy", look=(-1, 0.6), arms="up" if t > T_SQIN else "down"), 1.0)
    # the Duck: still on the throne, still looking at the vent
    clean_duck(c, 320, FLOOR, tilt=0.75, gaze=1.8, s=DUCK_S)

    def d_dill():
        if t >= T_DIIN:
            return
        kw = dict(mood="shocked", look=(0, -1), arm="down") if up else dict(mood="smug", look=(-0.6, 1), arm="down")
        x, y = 735, FLOOR
        if t >= T_DIGO:
            x, y, p = into_drawer((735, FLOOR), t, T_DIGO, T_DIIN, 600)
            kw = dict(mood="proud", look=(0, 1), arm="reach", rot=-0.5 * p)
        draw_dill_full(c, t, x, y, kw, "stand", 1.0)

    def d_crumb():
        if t >= T_CRIN:
            return
        kw = dict(mood="scared", look=(0.3, -1)) if up else dict(mood="worried", look=(1, 1))
        x, y = 175, FLOOR
        if T_SQIN <= t < T_CRGO:
            kw["mood"] = "scared"
        if t >= T_CRGO:
            x, y, p = into_drawer((175, FLOOR), t, T_CRGO, T_CRIN, 420)
            kw = dict(mood="scared", look=(0, 1), arm="wave", rot=0.5 * p)
        crumb_bitten(c, x, y, 1.0, **kw)
        pk = dict(mood="shock", look=(0, -1), face=0.3) if up else dict(mood="happy", look=(0.5, 1), face=0.5, wings="flap" if t > T_CRGO else "down")
        r = kw.get("rot", 0)
        fat_peep(c, x + 270 * math.sin(r), y - 270 * math.cos(r), FAT * 0.9, flap_t=t, **pk)

    def d_squeak():
        if t >= T_SQIN:
            return
        x, y, rot = 500, FLOOR, 0.0
        kw = dict(look=(0, -1), eyes="wide")
        if not up:
            y -= 60 * abs(math.sin((t - T_LOOKDOWN) * 9)); kw = dict(look=(0.4, 1), eyes="open", beak=0.5 * abs(math.sin((t - T_LOOKDOWN) * 9)))
        if t >= T_SQGO:
            x, y, p = into_drawer((500, FLOOR), t, T_SQGO, T_SQIN, 520)
            rot = 2 * math.pi * ease(p); kw = dict(look=(0, 1), eyes="shut", beak=1.0)
            x, y = spun(x, y, rot)
        squeak_duck(c, x, y, SQ_S, rot=rot, t=t, **kw)

    d_dill(); d_crumb()
    if t < T_SQGO:
        d_squeak()
    ws = shelf_wilt(t)
    if ws:
        wy, ang = ws
        wx = 625
        c.save(); c.translate(wx, wy); c.scale(1.35, 1.35)
        wilt11(c, 0, 0, ang=ang, look=(-0.4, -1), mood="shy")
        c.restore()
    if t >= T_SQGO:
        d_squeak()
    sh = 0.0
    for t0 in (T_SQIN, T_DIIN, T_CRIN):
        if t0 <= t < t0 + 0.4:
            sh += 12 * math.sin((t - t0) * 45) * (1 - seg(t, t0, t0 + 0.4))
    drawer_front(c, sh)
    dark_overlay(c, DIM)
    word(c, t, "...", 560, 330, 90, ICY, 2.0, T_PSST, 0.0)
    word(c, t, "psst!", 800, FLOOR - 10, 84, LEAFY, T_PSST + 0.1, T_PSST + 1.1, 0.08)
    word(c, t, "?", 500, FLOOR - 380, 90, (1, 1, 1), T_LOOKDOWN, T_LOOKDOWN + 0.7, 0.1)
    word(c, t, "WHEEE!", 540, FLOOR - 470, 90, YEL, T_SQGO, T_SQIN, -0.06)
    for t0, x in ((T_SQIN, 520), (T_DIIN, 660), (T_CRIN, 400)):
        word(c, t, "SHHHK!", x, FLOOR + 130, 66, (1, 1, 1), t0, t0 + 0.32, -0.06)


SHELF_KEYS = [(2.0, 520, 900, 1.1), (T_PSST, 520, 900, 1.1), (T_PSST + 0.6, 500, 1260, 1.26), (T_SQGO, 500, 1260, 1.26),
              (T_DIGO, 520, 1270, 1.3), (T_CUT, 520, 1290, 1.35)]


# ---------------- scratchings ----------------
def sduck(c, x, y, s=1.0, face=1, rot=0.0, a=0.9, w=9):
    """A scratched duck with a bottle-cap crown, side view (face 1 = right). (x, y) = body centre."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * face, s)
    scircle(c, 0, 0, 100, 60, w, a, fill=WALL)
    sline(c, [(-86, -20), (-126, -54), (-92, 14)], w - 1, a)
    scircle(c, 34, -86, 50, 48, w, a, fill=WALL)
    sline(c, [(76, -88), (122, -76), (76, -64)], w - 1, a)
    c.arc(50, -100, 7, 0, 2 * math.pi); c.set_source_rgba(*SCR, 0.95); c.fill()
    sline(c, [(6, -128), (10, -156), (22, -140), (34, -162), (46, -140), (58, -156), (62, -128)], w - 2, a)
    c.restore()


def mural25(c, t):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for (hx, hy, r), th in zip([(1650, 590, 330), (1300, 900, 330), (1650, 920, 330)], HL):
        glow_at(c, hx, hy, r, 1.6 * math.sin(math.pi * seg(t, th, th + 0.9)))
    # night: a moon and stars
    c.save(); c.translate(1640, 590)
    c.arc(0, 0, 70, 0.6, 2 * math.pi - 0.95); c.set_source_rgba(*SCR, 0.85); c.set_line_width(9); c.stroke()
    c.arc(38, -4, 56, 1.0, 2 * math.pi - 1.35); c.stroke()
    c.restore()
    for sx, sy in ((1480, 550), (1780, 540), (1500, 680), (1790, 670)):
        for a in (0, math.pi / 3, 2 * math.pi / 3):
            r = 20
            sline(c, [(sx - r * math.cos(a), sy - r * math.sin(a)), (sx + r * math.cos(a), sy + r * math.sin(a))], 6, 0.75)
    # the vent
    sline(c, [(1180, 500), (1350, 500), (1350, 590), (1180, 590), (1180, 500)], 9)
    for k in (522, 545, 568):
        sline(c, [(1205, k), (1325, k)], 6, 0.75)
    # the slide: two rails
    for off in (-1, 1):
        pts = []
        for i in range(21):
            p = i / 20
            x, y = bez(p); x2, y2 = bez(min(1, p + 0.01)); x1, y1 = bez(max(0, p - 0.01))
            dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1
            pts.append((x - dy / L * 26 * off, y + dx / L * 26 * off))
        sline(c, pts, 8)
    # one duck on its way down
    x, y = bez(0.42)
    sduck(c, x + 34, y - 10, 0.62, 1, 1.05)
    for k in range(3):
        sline(c, [(x - 60 - 10 * k, y - 190 + 34 * k), (x - 60 - 10 * k, y - 130 + 34 * k)], 6, 0.6)
    # two ducks, swapping places
    sduck(c, 1570, 960, 0.78, 1)
    sduck(c, 1780, 960, 0.78, -1)
    for (y0, d) in ((790, 1), (1060, -1)):
        pts = [(1675 + 110 * d * math.cos(math.pi * (1 - i / 10)), y0 - d * 40 * math.sin(math.pi * i / 10)) for i in range(11)]
        sline(c, pts, 8)
        ex, ey = pts[-1]
        sline(c, [(ex - 26 * d, ey - 16 * d), (ex, ey + 4 * d), (ex + 10 * d, ey - 28 * d)], 8)


def sad_king(c, t, tear_gone):
    """The newest drawing: the crowned shadow from the freezer, all alone, crying icicles."""
    DK = hexc("#0B1A22")
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    glow_at(c, KING[0], KING[1], 560, 0.7 + 0.2 * math.sin(t * 2))
    c.save(); c.translate(*KING); c.scale(1.12, 1.12)

    def st(w=9, a=0.95):
        c.set_source_rgba(*ICY, a); c.set_line_width(w); c.stroke()
    # hunched body
    c.move_to(-235, 290); c.curve_to(-250, 60, -170, -50, -80, -60); c.line_to(80, -60)
    c.curve_to(170, -50, 250, 60, 235, 290); c.close_path()
    c.set_source_rgb(*DK); c.fill_preserve(); st()
    # knees, hugged by two arms
    for sg in (-1, 1):
        c.move_to(sg * 12, 290); c.curve_to(sg * 10, 130, sg * 60, 100, sg * 95, 130); c.curve_to(sg * 130, 160, sg * 130, 230, sg * 130, 290)
        c.close_path(); c.set_source_rgb(*DK); c.fill_preserve(); st(8)
    c.move_to(-190, 80); c.curve_to(-170, 190, -60, 215, 40, 200); st(26); c.move_to(-190, 80); c.curve_to(-170, 190, -60, 215, 40, 200)
    c.set_source_rgb(*DK); c.set_line_width(12); c.stroke()
    c.move_to(190, 80); c.curve_to(170, 190, 60, 225, -40, 222); st(26); c.move_to(190, 80); c.curve_to(170, 190, 60, 225, -40, 222)
    c.set_source_rgb(*DK); c.set_line_width(12); c.stroke()
    # head, drooping
    c.save(); c.translate(0, -90); c.rotate(0.07)
    c.save(); c.scale(140, 125); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*DK); c.fill_preserve(); st()
    pts = [(-112, -84), (-135, -210), (-72, -140), (-40, -255), (0, -150), (40, -255), (72, -140), (135, -210), (112, -84)]
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.curve_to(60, -120, -60, -120, *pts[0]); c.close_path(); c.set_source_rgb(*DK); c.fill_preserve(); st()
    # big sad eyes with slit pupils, brows tilted up in the middle
    for sg in (-1, 1):
        c.save(); c.translate(sg * 52, -4); c.scale(34, 36); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.82, 0.95, 1, 1); c.fill()
        ellipse(c, sg * 52, 10, 6, 20, DK, stroke=False)
        c.move_to(sg * 22, -66); c.line_to(sg * 92, -38); st(10)
    c.move_to(-34, 78); c.curve_to(-16, 52, 16, 52, 34, 78); st(9)
    # icicle tears
    for j, (tx, ty, ln) in enumerate([(-62, 40, 62), (-40, 36, 40), (60, 40, 70), (38, 36, 36)]):
        if j == 0 and tear_gone:
            continue
        c.move_to(tx - 11, ty); c.line_to(tx + 11, ty); c.line_to(tx, ty + ln); c.close_path()
        c.set_source_rgba(*hexc("#E7F5FF"), 1); c.fill()
    c.restore()
    if t < T_RIP:
        c.restore(); return
    # a heap of fallen tears on either side
    for sg in (-1, 1):
        for j in range(5):
            c.save(); c.translate(sg * (262 + 30 * (j % 3)), 262 - 26 * (j // 3)); c.rotate(sg * (0.6 + 0.5 * (j % 2)) + math.pi / 2 * (j % 2))
            c.move_to(-9, 0); c.line_to(9, 0); c.line_to(0, 62); c.close_path(); c.set_source_rgba(*hexc("#D0EBFF"), 0.9); c.fill(); c.restore()
    sline(c, [(-310, 310), (310, 310)], 8)
    c.restore()


def last_leaf(c, t):
    """One big lettuce leaf covering the newest drawing; Wilt pulls it down."""
    p = seg(t, T_RIP, T_RIP + 0.55)
    if p >= 1:
        return
    x, y = KING[0], 440 + 1500 * p * p
    c.save(); c.translate(x, y); c.rotate(0.5 * p + 0.015 * math.sin(t * 3))
    n = 120
    for k in range(n + 1):
        a = 2 * math.pi * k / n
        ca, sa = math.cos(a), math.sin(a)
        rf = 1 + 0.022 * math.cos(20 * a) * (sa > -0.75)
        px = math.copysign(abs(ca) ** 0.62, ca) * 400 * rf * (1.0 if sa > 0 else 1 + 0.12 * sa)
        py = 395 + math.copysign(abs(sa) ** 0.75, sa) * 425 * rf
        (c.line_to if k else c.move_to)(px, py)
    c.close_path()
    c.set_source_rgb(*PALE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.set_source_rgb(*hexc("#F1F3C2")); c.set_line_width(22); c.move_to(0, 10); c.curve_to(10, 300, -10, 500, 0, 760); c.stroke()
    c.set_source_rgb(*PALE_D); c.set_line_width(6)
    for vy in range(120, 720, 110):
        c.move_to(-8, vy + 60); c.line_to(-230, vy); c.move_to(8, vy + 60); c.line_to(230, vy); c.stroke()
    c.restore()
    if t < T_RIP:
        ellipse(c, x, 440, 20, 20, TWIG, lw=6)


# ---------------- drawer set ----------------
def drawer_bg25(c):
    g = cairo.LinearGradient(0, -300, 0, 1900)
    g.add_color_stop_rgb(0, *hexc("#1B3331")); g.add_color_stop_rgb(0.5, *hexc("#26453F")); g.add_color_stop_rgb(1, *hexc("#122523"))
    c.rectangle(0, -900, 4000, 3400); c.set_source(g); c.fill()
    c.set_source_rgba(1, 1, 1, 0.045); c.set_line_width(26)
    for i in range(0, 42):
        c.move_to(i * 90 + 20, -900); c.line_to(i * 90 + 20, FL); c.stroke()
    rg = cairo.RadialGradient(1500, 200, 40, 1500, 200, 1300)
    rg.add_color_stop_rgba(0, 0.75, 0.95, 1.0, 0.28); rg.add_color_stop_rgba(1, 0.75, 0.95, 1.0, 0.0)
    c.rectangle(0, -900, 4000, 3400); c.set_source(rg); c.fill()


def drawer_floor(c):
    c.rectangle(0, FL - 14, 4000, 900); c.set_source_rgb(*hexc("#1B3532")); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(6); c.move_to(0, FL - 14); c.line_to(4000, FL - 14); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.05); c.set_line_width(10)       # drawer-floor ridges
    for k in range(6):
        y = FL + 40 + 26 * k + 9 * k * k
        c.move_to(0, y); c.line_to(4000, y); c.stroke()


# ---------------- drawer acting ----------------
def stroll(t, t0, t1, a, b, lift=20):
    p = seg(t, t0, t1)
    return lerp(a, b, ease(p)), (abs(math.sin((t - t0) * 10)) * lift if 0 < p < 1 else 0.0)


def fall(t, t1, d=0.35):
    return lerp(500, FL, seg(t, t1 - d, t1) ** 2)


def d_wilt(t):
    """(x, kw)"""
    if t < T_PULL:
        x, lift = stroll(t, T_WALK, T_PULL, 1010, 1000, 8)
        return x, dict(ang=lerp(0.5, -0.2, ease(seg(t, T_WALK, T_PULL))), twig=True, look=(1, -0.2), mood="shy", blush=0.3)
    if t < T_OPEN:
        p = ease(seg(t, T_PULL, T_OPEN))
        return lerp(1000, WI_X - 60, p), dict(ang=-0.2 + 0.05 * math.sin(t * 12), twig=True, look=(1, -0.2), mood="shy", blush=0.3)
    if t < T_FB + 0.4:
        return lerp(WI_X - 60, WI_X, ease(seg(t, T_OPEN, T_OPEN + 0.4))), \
            dict(ang=lerp(-0.2, -2.0, ease(seg(t, T_OPEN, T_OPEN + 0.5))) + 0.06 * math.sin(t * 7), twig=True, look=(-1, -0.4), mood="shy", blush=0.4)
    if t < T_SIGH:
        sh = "shock" if T_FAINT <= t < T_PPOP else "shy"
        return WI_X, dict(ang=-1.2, twig=True, look=(-1, 0), mood=sh, blush=0.3)
    if t < T_WTO:
        return WI_X, dict(ang=lerp(-1.2, 0.5, ease(seg(t, T_SIGH, T_WTO))), look=(0, 1), mood="sad", sq=1 - 0.08 * math.sin(math.pi * seg(t, T_SIGH, T_WTO)))
    x, lift = stroll(t, T_WTO, T_RIP - 0.1, WI_X, 2800, 14)
    ang = lerp(0.5, -2.4, ease(seg(t, T_RIP - 0.35, T_RIP)))
    if t >= T_RIP:
        ang = lerp(-2.4, -3.2, ease(seg(t, T_RIP, T_RIP + 0.25)))
    if t >= T_SEEK:
        ang = lerp(-3.2, -2.5, ease(seg(t, T_SEEK, T_SEEK + 0.4)))
    return x, dict(ang=ang, twig=t >= T_SEEK, look=(-1, -0.6), mood="sad", sq=1 - lift / 200)


def d_dill(t):
    """(x, y, kw)"""
    if t < LANDS[1] - 0.35:
        return None
    if t < LANDS[1]:
        return DI_X + 60, fall(t, LANDS[1]), dict(mood="frozen", look=(0, 1), arm="reach", rot=-0.3)
    x, lift = stroll(t, 7.9, 8.4, DI_X + 60, DI_X, 14)
    kw = dict(mood="smug", look=(1, 0), arm="down")
    if t >= T_OPEN:
        kw = dict(mood="shocked", look=(1, -0.6), arm="point" if T_SEEDUCK <= t < HL[0] else "down")
    if t >= HL[0]:
        kw = dict(mood="frozen", look=(1, -1), arm="down")
    if t >= T_BACK:
        kw = dict(mood="frozen", look=(0, 0), arm="down")
    if t >= T_LOOK1:
        kw = dict(mood="frozen", look=(1, 0), arm="down")
    if t >= T_GASP:
        kw = dict(mood="shocked", look=(1, 0), arm="reach", shake=3)
    if t >= T_FAINT:
        kw = dict(mood="shocked", look=(1, 0.6), arm="down")
    if t >= T_CLIMB:
        kw = dict(mood="shocked", look=(0.8, -1), arm="down")
    if t >= T_SLEND:
        kw = dict(mood="smug", look=(1, 0), arm="cross" if t >= T_STILL else "down")
    if t >= T_GIGGLE:
        kw = dict(mood="proud", look=(1, -0.4), arm="down")
    if t >= T_WTO:
        x, lift = stroll(t, T_WTO, T_SEEK + 0.1, DI_X, 2130)
        kw = dict(mood="smug", look=(1, 0), arm="down")
        if t >= T_SEEK:
            kw = dict(mood="shocked", look=(1, -1), arm="down")
        if t >= T_QUIET:
            kw = dict(mood="sad", look=(1, -0.8), arm="down")
        if t >= T_TEAR:
            kw = dict(mood="shocked", look=(1, 0.3), arm="down", shake=2 if t >= T_TINK else 0)
    return x, FL - lift, kw


def d_crumb(t):
    """(x, y, kw)"""
    if t < LANDS[2] - 0.35:
        return None
    if t < LANDS[2]:
        return CR_X + 20, fall(t, LANDS[2]), dict(mood="scared", look=(0, 1), rot=0.3)
    kw = dict(mood="worried", look=(1, 0))
    if t >= T_OPEN:
        kw = dict(mood="scared", look=(1, -0.4))
    if t >= HL[0]:
        kw = dict(mood="worried", look=(0.7, -1))
    if t >= T_BACK:
        kw = dict(mood="scared", look=(0, 0))
    if t >= T_LOOK1:
        kw = dict(mood="scared", look=(-1, 0))
    if t >= T_LOOK2:
        kw = dict(mood="scared", look=(1, 0))
    if t >= T_GASP:
        kw = dict(mood="dizzy", look=(0, 0), rot=0.14 * math.sin((t - T_GASP) * 10))
    if T_FAINT <= t:
        p = seg(t, T_FAINT, T_FLAT)
        up = ease(seg(t, T_SLIDE + 0.1, T_SLEND))
        r = math.pi / 2 * p * p * (1 - up)
        kw = dict(mood="dizzy" if up < 1 else "sheepish", look=(1, 0), rot=r)
        if t < T_WTO:
            if t >= T_STILL:
                kw["mood"] = "worried"
            if t >= T_GIGGLE:
                kw = dict(mood="sheepish", look=(1, -0.3), arm="wave" if t > T_PLAND else "down")
            k = r / (math.pi / 2)
            return CR_X - 30 * k, FL - 84 * k, kw
    if t >= T_WTO:
        x, lift = stroll(t, T_WTO, T_SEEK, CR_X, 2280)
        kw = dict(mood="worried", look=(1, -0.6))
        if t >= T_SEEK:
            kw = dict(mood="scared", look=(0.8, -1))
        if t >= T_QUIET:
            kw = dict(mood="worried", look=(0.8, -0.8))
        if t >= T_TEAR:
            kw = dict(mood="scared", look=(1, 0.4), shake=3 if t >= T_TINK else 0)
        return x, FL - lift, kw
    return CR_X, FL, kw


def d_peep(t):
    """(x, y, kw, layer) layer: 0 behind Crumb, 1 in front."""
    if t < LANDS[2] - 0.2:
        return None
    if t < LANDS[2] + 0.25:
        return PE_X, lerp(700, FL, seg(t, LANDS[2] - 0.2, LANDS[2] + 0.25)), dict(mood="happy", wings="flap", flap_t=t), 1
    kw = dict(mood="happy", look=(1, -0.4), face=0.5)
    if t >= T_OPEN:
        kw = dict(mood="shock", look=(1, -0.4), face=0.5)
    if t >= HL[0]:
        kw = dict(mood="shock" if t < HL[2] else "happy", look=(0.4, -1), face=0.2)
    if t >= T_BACK:
        kw = dict(mood="happy", look=(1, 0), face=0.6)
    if t >= T_GASP:
        kw = dict(mood="shock", look=(-1, -1), face=-0.5)
    if t >= T_FAINT + 0.3:
        kw = dict(mood="sneeze", face=0.0, sq=lerp(1, 0.55, seg(t, T_FAINT + 0.3, T_FLAT)))
    if T_PPOP <= t < T_SLIDE + 0.1:       # pops out on top of Crumb
        p = seg(t, T_PPOP, T_PPOP + 0.4)
        y = lerp(FL, FL - 180, p) - 150 * math.sin(math.pi * p)
        return PE_X - 20, y, dict(mood="chirp" if t < T_CLIMB else "happy", wings="flap" if p < 1 else "down", flap_t=t, face=0.3,
                                  look=(0.6, -1 if t > T_CLIMB else 0)), 1
    if T_SLIDE + 0.1 <= t < T_PGO:
        p = seg(t, T_SLIDE + 0.1, T_SLEND - 0.2)
        y = lerp(FL - 180, FL, p * p)
        return PE_X, y, dict(mood="happy" if t < T_GIGGLE else "proud", look=(1, -0.2), face=0.6), 1
    if T_PGO <= t < T_PTOP:
        p = seg(t, T_PGO, T_PTOP)
        x, y = hop((PE_X, FL), (SL[0][0], SL[0][1]), ease_out(p), 120)
        return x, y, dict(mood="happy", wings="flap", flap_t=t), 1
    if T_PTOP <= t < T_PEND:
        p = seg(t, T_PTOP, T_PEND) ** 1.4
        x, y = bez(p)
        return x, y + 30, dict(mood="chirp", wings="flap", flap_t=t, rot=-0.5 * math.sin(math.pi * p)), 1
    if t >= T_PEND:
        p = seg(t, T_PEND, T_PLAND)
        tgt = (DK_X + 8, FL - 262 * DUCK_S + 10)
        x, y = hop((SL[3][0], SL[3][1] + 30), tgt, p, 130)
        sq = lerp(0.7, 1.0, back_out(seg(t, T_PLAND, T_PLAND + 0.25))) if t >= T_PLAND else 1.0
        return x, y, dict(mood="chirp" if p < 1 else "proud", wings="flap" if p < 1 else "salute", flap_t=t, sq=sq,
                          rot=2 * math.pi * p if p < 1 else 0.0), 1
    if T_FLAT <= t < T_PPOP:
        return None                          # squashed flat under Crumb
    return PE_X, FL, kw, 0 if T_FAINT <= t else 1


def d_squeak(t):
    """(x, y, kw)"""
    if t < LANDS[0] - 0.35:
        return None
    if t < LANDS[0]:
        return 1440, fall(t, LANDS[0]), dict(eyes="shut", beak=1.0)
    ph = abs(math.sin((t - LANDS[0]) * 8))
    y = FL - 42 * ph
    kw = dict(look=(0.3, -0.2), eyes="open", beak=0.6 * ph)
    if t < T_PULL:
        x, _ = stroll(t, T_WALK, T_WALK + 0.7, 1440, 1560)
        return x, y, kw
    if t < T_OPEN:                       # hops along with the opening curtain
        return lerp(1560, SQ_X, ease(seg(t, T_PULL + 0.2, T_OPEN))), FL - 80 * ph, dict(kw, look=(1, -0.2))
    if t < T_FB + 0.4:
        return SQ_X, y, dict(look=(-0.6, -1 if t > HL[0] else 0), eyes="open" if t < HL[2] else "shut", beak=0.6 * ph)
    if t < T_CLIMB:
        if t < T_LOOK3:
            return SQ_X, FL - 22 * ph, dict(look=(-0.8, 0), eyes="open")
        if t < T_LOOK3 + 0.6:
            return SQ_X, FL, dict(look=(-1, 0), eyes="wink", beak=0.4)
        return SQ_X, y, dict(look=(-1, 0), eyes="open", beak=0.5 * ph)
    if t < T_TOP:
        p = seg(t, T_CLIMB, T_TOP)
        x, yy = hop((SQ_X, FL), SL[0], ease_out(p), 260)
        return x, yy, dict(eyes="shut", beak=1.0, rot=-0.3 * math.sin(math.pi * p))
    if t < T_SLIDE:
        return SL[0][0], SL[0][1], dict(look=(0.5, 1), eyes="wide", sq=0.85)
    if t < T_SLEND:
        p = seg(t, T_SLIDE, T_SLEND) ** 1.5
        x, yy = bez(p)
        return x, yy + 30, dict(eyes="wide", look=(0.5, 0.5), beak=1.0, rot=-0.45 * math.sin(math.pi * p))
    if t < T_SQLAND:
        p = seg(t, T_SLEND, T_SQLAND)
        x, yy = hop((SL[3][0], SL[3][1] + 30), (SQ_X + 25, FL), p, 260)
        x, yy = spun(x, yy, 2 * math.pi * p)
        return x, yy, dict(eyes="shut", beak=1.0, rot=2 * math.pi * p)
    if t < T_STILL:
        return SQ_X + 25, FL, dict(eyes="open", sq=lerp(0.75, 1, back_out(seg(t, T_SQLAND, T_STILL))))
    if t < T_GIGGLE:                     # perfectly still, just like the Duck (almost)
        k = seg(t, T_GAZE + 0.2, T_GIGGLE)
        return SQ_X + 25 + 3 * k * math.sin(t * 60), FL, dict(eyes="open", look=(0, 0), rot=0.0)
    if t < T_WTO:
        ph = abs(math.sin((t - T_GIGGLE) * 10))
        return SQ_X + 25, FL - 70 * ph, dict(eyes="shut", beak=ph)
    # bounces along after Wilt... and stops dead
    p = seg(t, T_WTO + 0.1, T_SEEK)
    x = lerp(SQ_X + 25, KING[0] + 20, p)
    if t < T_SEEK:
        return x, FL - 110 * abs(math.sin(p * 3 * math.pi)), dict(look=(1, 0), eyes="open", beak=0.5)
    if t < T_QUIET:
        return x, FL, dict(look=(0, -1), eyes="wide", tilt=0.0)
    return x, FL, dict(look=(-0.1, -1 if t < T_TEAR + 0.3 else 0.6), eyes="open", tilt=0.14 * ease(seg(t, T_QUIET, T_QUIET + 0.5)), sq=0.95)


def tear_xy(t):
    p = seg(t, T_TEAR, T_TINK)
    x0, y0 = KING[0] - 72, KING[1] - 56
    return lerp(x0, KING[0] - 130 + 5, p), lerp(y0, FL + 14, p * p)


def drawer_scene(c, t):
    drawer_bg25(c)
    mural25(c, t)
    sad_king(c, t, t >= T_TEAR)
    last_leaf(c, t)
    drawer_floor(c)
    # the Duck: already behind the curtain. Nobody saw it leave the throne.
    gz = 1.9 * ease(seg(t, T_GAZE, T_GAZE + 0.35))
    o = ease(seg(t, T_PULL, T_OPEN))
    c.save()
    if o < 1:
        c.rectangle(0, 0, lerp(1140, 1860, o), 2400); c.clip()
    clean_duck(c, DK_X, FL, tilt=0.0, gaze=gz, s=DUCK_S, sparkle_t=t if T_OPEN <= t < T_OPEN + 1.4 else None)
    c.restore()
    curtain(c, o, sway=math.sin(t * 3) * (0.3 if o < 1 else 0.1))

    wx, wkw = d_wilt(t)
    wilt11(c, wx, FL, **wkw)
    pe = d_peep(t)
    if pe and pe[3] == 0:
        fat_peep(c, pe[0], pe[1], FAT, **pe[2])
    ds = d_dill(t)
    if ds:
        draw_dill_full(c, t, ds[0], ds[1], ds[2], "stand", 1.0)
    cs = d_crumb(t)
    if cs:
        crumb_bitten(c, cs[0], cs[1], 1.0, **cs[2])
    sq = d_squeak(t)
    if sq:
        squeak_duck(c, sq[0], sq[1], SQ_S, t=t, **sq[2])
    if pe and pe[3] == 1:
        fat_peep(c, pe[0], pe[1], FAT, **pe[2])

    # ---- the tear that falls out of the drawing ----
    if T_TEAR <= t < T_TINK:
        x, y = tear_xy(t)
        c.save(); c.translate(x, y); c.scale(1.5, 1.5)
        c.move_to(-13, -60); c.line_to(13, -60); c.line_to(0, 0); c.close_path()
        c.set_source_rgb(*hexc("#D0EBFF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
    if t >= T_TINK:
        x, y = tear_xy(T_TINK)
        q = back_out(seg(t, T_TINK, T_TINK + 0.35))
        ellipse(c, x, y + 4, 130 * max(q, 0.05), 22 * max(q, 0.05), hexc("#D0EBFF"), lw=4)
        for k, (dx, h, r) in enumerate([(-70, 60, -0.45), (-34, 95, -0.2), (4, 135, 0.0), (42, 90, 0.22), (76, 55, 0.5)]):
            c.save(); c.translate(x + dx, y + 4); c.rotate(r); c.scale(1, S(q))
            c.move_to(-17, 0); c.line_to(17, 0); c.line_to(0, -h); c.close_path()
            c.set_source_rgb(*hexc("#E7F5FF" if k % 2 else "#A5D8FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            c.restore()
        if t < T_TINK + 0.6:
            star(c, x + 10, y - 150, 60 * math.sin(math.pi * seg(t, T_TINK, T_TINK + 0.6)), t * 4, (1, 1, 1))
        for j in range(3):               # everyone's breath turns to clouds
            bx = (ds[0] + 60, cs[0] + 60, sq[0] + 50)[j]; by = FL - (200, 130, 150)[j]
            u = ((t - T_TINK) * 1.2 + j / 3) % 1
            c.save(); c.translate(bx + 40 * u, by - 30 * u); c.scale(14 + 18 * u, 10 + 12 * u); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.92, 0.98, 1, 0.7 * (1 - u)); c.fill()
    # dizzy stars while Crumb is out cold
    if T_FLAT <= t < T_PPOP:
        for j in range(4):
            a = t * 5 + j * math.pi / 2
            star(c, CR_X + 190 + 80 * math.cos(a), FL - 250 + 22 * math.sin(a), 15, a, GOLD)

    # ---- words ----
    for k, t0 in enumerate(LANDS):
        word(c, t, ("boing", "THUD", "oof")[k], (1440, DI_X + 70, CR_X + 60)[k], FL - (330, 400, 420)[k], 54, (1, 1, 1), t0, t0 + 0.4, 0.08)
    word(c, t, "fwshhh", 1480, 1180, 60, LEAFY, T_PULL + 0.1, T_OPEN, -0.05)
    word(c, t, "?!", DI_X + 70, FL - 400, 100, RED, T_SEEDUCK, HL[0], 0.06)
    word(c, t, "OOOOH", 1300, FL - 390, 64, (1, 1, 1), HL[0] + 0.1, HL[2], -0.05)
    word(c, t, "!", DI_X + 70, FL - 380, 90, GOLD, HL[2], T_FB + 0.2, 0.08)
    word(c, t, "...", (DI_X + CR_X) / 2, FL - 380, 80, (1, 1, 1), T_LOOK1, T_LOOK2, 0.0)
    word(c, t, "?", DK_X, FL - 400, 100, (1, 1, 1), T_LOOK2, T_LOOK3, -0.06)
    word(c, t, "?", SQ_X + 10, FL - 330, 100, YEL, T_LOOK3, T_GASP, 0.06)
    word(c, t, "GASP!", (DI_X + CR_X) / 2 + 50, FL - 440, 100, (1, 1, 1), T_GASP, T_FAINT, -0.05)
    word(c, t, "THUD!", CR_X + 110, FL - 300, 90, (1, 1, 1), T_FLAT, T_FLAT + 0.5, -0.06)
    word(c, t, "mmf!", PE_X + 60, FL - 190, 44, YEL, T_FLAT + 0.25, T_PPOP, 0.08)
    word(c, t, "peep!", PE_X - 210, FL - 400, 60, YEL, T_PPOP + 0.1, T_PPOP + 0.6, 0.06)
    word(c, t, "squeak!", 1500, 560, 60, YEL, T_CLIMB + 0.1, T_SLIDE, -0.06)
    word(c, t, "WHEEEEE!", 1600, 760, 96, YEL, T_SLIDE + 0.05, T_SQLAND, 0.06)
    word(c, t, "plonk", SQ_X - 40, FL - 360, 60, (1, 1, 1), T_SQLAND, T_STILL + 0.2, 0.06)
    word(c, t, "...", (DK_X + SQ_X) / 2 + 10, FL - 420, 90, (1, 1, 1), T_STILL + 0.25, T_GIGGLE, 0.0)
    for k in range(4):
        b = T_GIGGLE + 0.3 * k
        word(c, t, "squeak!", SQ_X - 20 + (40 if k % 2 else -40), FL - 380 - 20 * k, 54, YEL, b, b + 0.28, 0.1 if k % 2 else -0.1)
    word(c, t, "PEEEEP!", 1560, 760, 84, hexc("#FFF3BF"), T_PTOP, T_PLAND, 0.06)
    word(c, t, "boop", DK_X + 150, FL - 520, 60, (1, 1, 1), T_PLAND, T_SIGH + 0.2, 0.1)
    word(c, t, "sigh...", WI_X - 40, FL - 400, 56, LEAFY, T_SIGH, T_SIGH + 0.7, -0.05)
    word(c, t, "riiip", KING[0] + 60, 520, 70, LEAFY, T_RIP, T_RIP + 0.4, 0.08)
    word(c, t, "squeak...?", KING[0] + 30, FL - 270, 50, YEL, T_QUIET + 0.1, T_TEAR, 0.0)
    word(c, t, "TINK!", KING[0] - 150, FL - 260, 90, ICY, T_TINK, T_TINK + 0.45, -0.08)


DRAWER_KEYS = [(T_CUT, 1260, 1170, 1.25), (T_PULL, 1280, 1150, 1.25), (T_OPEN, 1520, 1010, 1.05), (HL[0], 1520, 1000, 1.05),
               (HL[1], 1420, 980, 1.25), (HL[2], 1570, 960, 1.35), (T_FB + 0.3, 1660, 1010, 1.9)]
DRAWER_KEYS2 = [(T_BACK, 1210, 1330, 1.9), (T_LOOK2 - 0.1, 1210, 1330, 1.95), (T_LOOK2 + 0.25, 1640, 1330, 2.0), (T_LOOK3 - 0.1, 1650, 1330, 2.0),
                (T_LOOK3 + 0.2, 1800, 1330, 2.1), (T_GASP - 0.1, 1800, 1330, 2.1), (T_GASP + 0.1, 1270, 1310, 1.75),
                (T_FLAT, 1330, 1320, 1.75), (T_CLIMB, 1370, 1310, 1.7), (T_TOP, 1480, 1030, 1.08), (T_SLEND, 1490, 1060, 1.1),
                (T_SQLAND + 0.1, 1735, 1320, 1.9), (T_GIGGLE, 1740, 1320, 2.1), (T_PGO, 1640, 1260, 1.5), (T_PTOP, 1500, 1040, 1.1),
                (T_PLAND, 1640, 1200, 1.45), (T_SIGH, 1760, 1230, 1.5), (T_WTO, 1860, 1230, 1.5), (T_RIP, 2460, 1060, 1.12),
                (T_SEEK + 0.2, 2470, 1050, 1.12), (T_QUIET, 2480, 1050, 1.15), (T_TEAR, 2480, 880, 1.55), (T_TINK, 2400, 1220, 1.42),
                (DUNS[0], 2400, 1220, 1.42), (DUNS[1], 2480, 1000, 1.25), (END_T, 2480, 880, 1.6)]


# ---------------- C: the sepia flashback (the dark fridge of Ep 4) ----------------
WX5, WY5 = wall_pos(5)
EGGTOP = (WX5, WY5 - 130)
#  (duck spot (x, y, s, turn), Squeak spot (x, y, s)) after each blink
SPOTS = [((830, TOP, 1.1, 0.0), (600, TOP, 1.0)),
         ((830, TOP, 1.1, 0.0), (*EGGTOP, 0.85)),
         ((*EGGTOP, 0.85, 1.0), (830, TOP, 1.0)),
         ((300, FLOOR, 1.0, 1.0), (170, TOP - 370, 0.85)),
         ((170, TOP - 370, 0.85, 1.0), (300, FLOOR, 0.95)),
         ((420, FLOOR, 1.15, 0.0), (110, FLOOR - 490, 0.95))]


def spot_i(t):
    return sum(1 for b in BLINKS if t >= b + BLINK_D / 2)


def flash_scene(c, t):
    fridge_bg(c, 0.0)
    ceiling(c, 0.3); ceiling_vent(c, 0.3)
    home = t >= F_HOME + BLINK_D / 2
    i = spot_i(t)
    dk, sk = SPOTS[i]
    # --- the Duck ---
    def the_duck():
        turn = dk[3]
        duck(c, dk[0], dk[1], turn=turn, s=dk[2])
    if not home:
        egg_wall(c, t, 6, 0.08)
    else:
        for (x, r, top) in ((760, 0.5, True), (900, -0.4, False), (640, 0.1, False), (1000, 0.2, True)):
            shell(c, x, FLOOR - 24, 0.8, r, top)
    the_duck()
    # --- Squeak ---
    if t < F_POP:
        pass
    elif t < F_DROP:          # hangs upside down out of the vent
        k = back_out(seg(t, F_POP, F_POP + 0.3))
        c.save(); c.rectangle(-100, 118, W + 200, 1000); c.clip()
        lx = -1 if F_LOOKS[0] <= t < F_LOOKS[1] else (1 if t >= F_LOOKS[1] else 0)
        squeak_duck(c, VENT_X, lerp(-150, 60, k), 1.15, rot=math.pi + 0.06 * math.sin(t * 6), look=(-lx, 0.3), eyes="wide" if lx == 0 else "open", t=t)
        c.restore()
    elif t < F_LAND:
        p = seg(t, F_DROP, F_LAND)
        c.save(); c.rectangle(-100, 118, W + 200, 2000); c.clip()
        rr = math.pi * (1 - min(1, p * 1.3))
        fx, fy = spun(lerp(VENT_X, 600, p), lerp(260, TOP, p * p), rr)
        squeak_duck(c, fx, fy, 1.0, rot=rr, eyes="shut", t=t)
        c.restore()
    else:
        x, y, s = sk
        kw = dict(look=(0, 0), eyes="open")
        if i == 0:
            kw = dict(look=(1, 0), eyes="wink" if t >= F_WINK else "open", sq=lerp(0.7, 1, back_out(seg(t, F_LAND, F_LAND + 0.25))))
        if i == 3:
            kw = dict(look=(1, 1), eyes="shut", sq=1)
        if home:
            kw = dict(look=(1, 0.6), eyes="open")
            if t >= F_WAVE:
                kw = dict(look=(0, 0), eyes="wink", beak=0.4, rot=0.14 * math.sin((t - F_WAVE) * 16))
            if t >= F_ZIP:
                p = seg(t, F_ZIP, F_ZIP + 0.4)
                x, y = lerp(x, VENT_X, p), lerp(y, -100, p * p); kw = dict(eyes="shut", beak=1.0, rot=0.5 * p)
        squeak_duck(c, x, y, s, t=t, **kw)
    # --- Crumb, crowned, hiding behind his egg wall; or Dill, home at last ---
    if not home:
        ck = dict(mood="scared", look=(1, 0), shake=2)
        if i == 0:
            ck["look"] = (1, 0)
        elif i == 1:
            ck["look"] = (-1, 0)
        elif i == 2:
            ck["look"] = (-0.6, -0.8)
        else:
            ck["look"] = (1, -0.2)
        crumb(c, 500, FLOOR, crown_on=True, **ck)
        toothpick_spear(c, 560, FLOOR - 90, -0.35)
    else:
        if t < F_SEE:
            dill(c, 660, FLOOR, mood="proud", look=(1, 0), arm="up")
        else:
            y = FLOOR - 70 * math.sin(math.pi * seg(t, F_SEE, F_SEE + 0.3))
            dill(c, 660, y, mood="shocked", look=(-1, 0.2), arm="up", crown_on=True, shake=2)
    # --- lights out: two pairs of eyes hop about ---
    b = blink_k(t)
    if b is not None:
        j = [q for q, bb in enumerate(BLINKS) if bb <= t < bb + BLINK_D][0]
        c.rectangle(-600, -600, 2400, 3400); c.set_source_rgb(0.04, 0.03, 0.02); c.fill()
        for who in (0, 1):
            a, e = SPOTS[j][who], SPOTS[j + 1][who]
            x, y = hop((a[0], a[1] - 150), (e[0], e[1] - 150), ease(b), 90 if (a[:2] != e[:2]) else 0)
            for ex in (-24, 24):
                ellipse(c, x + ex, y, 18, 21, (1, 1, 1), stroke=False); ellipse(c, x + ex + 3, y, 8, 10, (0, 0, 0), stroke=False)
    # words
    word(c, t, "creeeak", VENT_X + 10, 560, 60, (1, 1, 1), F_POP + 0.05, F_LOOKS[0] + 0.3, -0.05)
    word(c, t, "plip", 600, TOP - 290, 60, (1, 1, 1), F_LAND, F_LAND + 0.35, 0.08)
    word(c, t, "?", 500, FLOOR - 420, 110, (1, 1, 1), BLINKS[0] + 0.6, BLINKS[1], 0.08)
    word(c, t, "??", 500, FLOOR - 420, 120, (1, 1, 1), BLINKS[1] + 0.4, BLINKS[2], -0.08)
    word(c, t, "?!", 640, FLOOR - 420, 130, (1, 1, 1), F_SEE, F_SEE + 1.0, 0.08)
    word(c, t, "zip!", 330, 900, 80, (1, 1, 1), F_ZIP, F_ZIP + 0.5, -0.1)


FLASH_KEYS = [(T_FB, 620, 560, 1.3), (F_POP, 600, 500, 1.35), (F_DROP, 640, 480, 1.5), (F_LAND, 700, 600, 1.65), (BLINKS[0], 710, 600, 1.75)]
FLASH_KEYS2 = [(BLINKS[0] + BLINK_D / 2, 620, 1000, 1.18), (BLINKS[2], 600, 980, 1.14), (F_HOME, 520, 900, 1.08)]
FLASH_KEYS3 = [(F_HOME + BLINK_D / 2, 392, 1130, 1.42), (F_WAVE, 392, 1130, 1.45), (F_ZIP, 400, 1080, 1.4), (T_BACK, 400, 1060, 1.4)]


def sepia(c, t):
    """Old-film look: everything goes brown, with a vignette and scratches."""
    c.save(); c.identity_matrix()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 0.93, 0.75, 0.16); c.fill()
    c.set_operator(cairo.OPERATOR_HSL_COLOR); c.rectangle(0, 0, W, H); c.set_source_rgb(0.78, 0.58, 0.34); c.fill()
    c.set_operator(cairo.OPERATOR_OVER)
    g = cairo.RadialGradient(W / 2, H / 2, 520, W / 2, H / 2, 1150)
    g.add_color_stop_rgba(0, 0.12, 0.06, 0.02, 0); g.add_color_stop_rgba(1, 0.12, 0.06, 0.02, 0.9)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    rnd = random.Random(int(t * 12))
    for _ in range(3):
        x = rnd.uniform(0, W); c.move_to(x, 0); c.line_to(x + rnd.uniform(-10, 10), H)
        c.set_source_rgba(1, 0.95, 0.8, 0.16); c.set_line_width(2); c.stroke()
    for _ in range(6):
        c.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 5), 0, 7); c.set_source_rgba(1, 0.95, 0.8, 0.35); c.fill()
    c.restore()


# ---------------- frame ----------------
def camera(t):
    """(which, cx, cy, z)"""
    if t < T_CUT:
        which, (cx, cy, z) = "shelf", keyed(SHELF_KEYS, t)
    elif t < T_FB:
        which, (cx, cy, z) = "drawer", keyed(DRAWER_KEYS, t)
        cy -= 90
    elif t < T_BACK:
        k = FLASH_KEYS if t < FLASH_KEYS2[0][0] else FLASH_KEYS2 if t < FLASH_KEYS3[0][0] else FLASH_KEYS3
        which, (cx, cy, z) = "flash", keyed(k, t)
    else:
        which, (cx, cy, z) = "drawer", keyed(DRAWER_KEYS2, t)
        cy -= 80 * (1 - ease(seg(t, T_RIP, T_SEEK)))
    for (t0, q0, d) in [(T_SQIN, 7, 0.2), (T_DIIN, 10, 0.25), (T_CRIN, 8, 0.2), (LANDS[1], 10, 0.25), (T_FLAT, 14, 0.3), (T_GASP, 8, 0.2),
                        (T_TINK, 8, 0.25), (DUNS[0], 8, 0.2), (DUNS[1], 8, 0.2)]:
        if t0 <= t < t0 + d:
            q = q0 * (1 - seg(t, t0, t0 + d)); cx += random.uniform(-q, q); cy += random.uniform(-q, q)
    return which, cx, cy, z


def frame(c, t):
    if t < T_START:
        title_card(c, t)
        if t > 1.7:
            iris(c, W / 2, H / 2, lerp(1200, 0, ease(seg(t, 1.7, 2.0))))
        return
    if t >= END_T:
        end_card(c, t, END_T); return
    random.seed(int(t * 30))
    which, cx, cy, Z = camera(t)
    c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.translate(-cx, -cy)
    {"shelf": shelf_scene, "drawer": drawer_scene, "flash": flash_scene}[which](c, t)
    c.restore()
    if which == "flash":
        sepia(c, t)
    if t < T_START + 0.3:
        iris(c, W / 2, H / 2, lerp(0, 1300, ease(seg(t, T_START, T_START + 0.3))))
    # memory dissolves: a warm flash in and out
    for tc, col in ((T_CUT, (1, 1, 1)), (T_FB, (1, 0.92, 0.72)), (T_BACK, (1, 0.92, 0.72))):
        d = 0.15 if tc == T_CUT else 0.35
        if abs(t - tc) < d:
            a = 1 - abs(t - tc) / d
            c.rectangle(0, 0, W, H); c.set_source_rgba(*col, a * (0.5 if tc == T_CUT else 1.0)); c.fill()
    for d in DUNS:
        if d <= t < d + 0.12:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.3, 0.6, 1.0, 0.18); c.fill()
    if t >= END_T - 0.4:
        ex = W / 2 + (KING[0] - cx) * Z
        ey = H / 2 + (KING[1] - 105 - cy) * Z
        iris(c, ex, ey, lerp(1200, 0, ease(seg(t, END_T - 0.4, END_T))))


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
