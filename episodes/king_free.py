"""The Ice King, free of the vent: upright, full body (Ep 33+).

king_up(c, x, y, s, t, **f) draws him with his stick feet at (x, y). Units match ep31.king31 (each ice-pop bar is
172 wide), so at s = KS (1.15) he is the same size as when he hung from the vent. About 830 units tall with crown.
"""
import math
import cairo
from ep1 import ellipse, rrect, lerp, INK, S, hexc
from ep29 import king_crown, KING_B, KING_M, GLOW

WHITE = (1, 1, 1)
STICK = hexc("#E9C46A")
NOSE_Y = -500
CHEST_Y = -330          # where he hugs things
TOP_Y = -740            # top of his head (crown band)


def default_face():
    return dict(look=(0.0, 0.0), slit=0.0, squeeze=0.0, blink=0.0, smile=0.0, oh=0.0, wob=0.0, brow=0.0,
                tear=0.0, frown=0.0, blush=0.0)


def _arm(c, sx, sy, hx, hy, col, wave=0.0, t=0.0):
    """Arm from shoulder (sx, sy) to hand (hx, hy): an ice-pop-blue tube with a round mitten and 3 icicle fingers."""
    mx, my = (sx + hx) / 2, (sy + hy) / 2 + 30
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, cc in ((46, INK), (32, col)):
        c.set_source_rgb(*cc); c.set_line_width(lw)
        c.move_to(sx, sy); c.curve_to(mx, my, mx, my, hx, hy); c.stroke()
    a = math.atan2(hy - my, hx - mx) + wave
    c.save(); c.translate(hx, hy); c.rotate(a)
    for k in (-1, 0, 1):
        c.save(); c.rotate(0.45 * k)
        c.move_to(20, -11); c.line_to(78 - 10 * abs(k), 0); c.line_to(20, 11); c.close_path()
        c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.restore()
    ellipse(c, 0, 0, 34, 32, col, lw=6)
    c.restore()


def king_up(c, x, y, s, t, arms=((-260, -250), (260, -250)), wave=(0.0, 0.0), melt=0.0, shiver=0.0, rot=0.0,
            crown=True, cape=True, sticks=True, hug=None, **face):
    """hug(c) draws something held against his chest, between his body and his arms."""
    f = default_face(); f.update(face)
    jx = shiver * 6 * math.sin(t * 60)
    c.save(); c.translate(x + jx, y); c.rotate(rot); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # ragged frost cape, behind
    if cape:
        c.move_to(-180, -640)
        c.curve_to(-250, -500, -260, -330, -250, -170)
        for k in range(13):
            c.line_to(-250 + 500 * k / 12, -170 + (34 if k % 2 else 0) + 6 * math.sin(t * 5 + k))
        c.curve_to(260, -330, 250, -500, 180, -640); c.close_path()
        c.set_source_rgb(0.95, 0.98, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # wooden stick legs
    if sticks:
        for sd in (-1, 1):
            rrect(c, 44 * sd - 17, -230, 34, 234, 14); c.set_source_rgb(*STICK); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
            c.set_source_rgba(0.6, 0.4, 0.15, 0.5); c.set_line_width(3)
            c.move_to(44 * sd - 4, -100); c.line_to(44 * sd - 4, -20); c.stroke()
    # the two fused bars
    for sx, col, ext in ((-84, KING_B, 0), (84, KING_M, -26)):
        col = tuple(lerp(a, b, 0.35 * min(1, melt)) for a, b in zip(col, (0.75, 0.9, 1.0)))
        top = -650 + ext
        c.move_to(sx - 86, -196); c.line_to(sx - 86, top)
        c.arc(sx, top, 86, math.pi, 0)
        c.line_to(sx + 86, -196); c.arc(sx, -196, 86, 0, math.pi); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.set_source_rgba(0.93, 0.98, 1, 0.85); c.set_line_width(10)
        c.move_to(sx - 64, -200); c.line_to(sx - 64, top + 4); c.stroke()
        c.set_line_width(6); c.new_path(); c.arc(sx, top, 64, math.pi * 1.08, math.pi * 1.38); c.stroke()
        if melt > 0.01:
            c.set_source_rgba(1, 1, 1, 0.7 * min(1, melt)); c.set_line_width(14)
            c.move_to(sx + 40, -560); c.line_to(sx + 40, -440); c.stroke()
    for (fx, fy) in ((-130, -560), (-40, -620), (120, -590), (150, -260), (-150, -240)):
        ellipse(c, fx, fy, 9, 7, (0.9, 0.97, 1), stroke=False)
    # crown (king_crown is drawn spikes-down; flip it)
    if crown:
        c.save(); c.translate(0, -724); c.scale(1, -1); king_crown(c, 1.0); c.restore()
    # brows
    for sd in (-1, 1):
        a = 0.28 * f["brow"] * sd
        c.save(); c.translate(80 * sd, -636); c.rotate(a)
        bl = [(-40, -2, 26, 20), (-12, 4, 30, 22), (18, 2, 30, 22), (44, -4, 22, 17)]
        for (bx, byy, rx, ry) in bl:
            ellipse(c, bx, byy, rx + 3, ry + 3, INK, stroke=False)
        for (bx, byy, rx, ry) in bl:
            ellipse(c, bx, byy, rx - 2, ry - 2, (0.96, 0.99, 1), stroke=False)
        c.restore()
    # eyes
    for sd in (-1, 1):
        ex, ey = 80 * sd, -566
        sq = f["squeeze"]
        if sq > 0.6:
            c.set_source_rgb(*INK); c.set_line_width(12)
            c.move_to(ex + 40 * sd, ey - 32); c.line_to(ex - 30 * sd, ey); c.line_to(ex + 40 * sd, ey + 32); c.stroke()
            continue
        if f["smile"] > 0.5 and f["blink"] < 0.1:
            c.set_source_rgb(*INK); c.set_line_width(11)
            c.new_path(); c.arc(ex, ey + 14, 44, math.pi * 1.15, math.pi * 1.85); c.stroke()
            continue
        oh = 44 * (1 - f["blink"])
        if oh < 4:
            c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(ex - 52, ey); c.line_to(ex + 52, ey); c.stroke()
            continue
        ellipse(c, ex, ey, 56, oh, (0.97, 1, 1), lw=7)
        lx, ly = f["look"]
        ix, iy = ex + 18 * lx, ey + min(oh - 26, 14) * ly
        ir = 32 if f["oh"] < 0.5 else lerp(32, 22, (f["oh"] - 0.5) * 2)
        ellipse(c, ix, iy, ir, max(4, min(ir, oh - 4)), GLOW, lw=4)
        pw = lerp(6, 18, f["slit"]) * ir / 32
        ellipse(c, ix, iy, pw, max(3, min(26 * ir / 32, oh - 8)), INK, stroke=False)
        ellipse(c, ix - 10, iy - 10, 6, 6, WHITE, stroke=False)
    # nose
    ellipse(c, 0, NOSE_Y, 34, 30, hexc("#A5D8FF"), lw=6)
    ellipse(c, -10, NOSE_Y - 8, 10, 8, WHITE, stroke=False)
    # cheeks
    if f["smile"] > 0.05 or f["blush"] > 0.05:
        k = max(f["smile"], f["blush"])
        for sd in (-1, 1):
            ellipse(c, 112 * sd, -470, 28, 15, hexc("#FFC9C9"), stroke=False)
            if k < 0.99:
                pass
    # mouth
    my = -430
    if f["smile"] > 0.05:
        k = f["smile"]
        c.set_source_rgb(*INK); c.set_line_width(10)
        c.move_to(-70, my - 10 * k); c.curve_to(-30, my + 30 * k, 30, my + 30 * k, 70, my - 10 * k); c.stroke()
    elif f["oh"] > 0.05:
        k = f["oh"]
        c.new_path()
        n = 20
        for j in range(n + 1):
            a = math.pi * 2 * j / n
            wob = 1 + f["wob"] * 0.12 * math.sin(a * 5 + t * 30)
            px, py = (14 + 16 * k) * math.cos(a) * wob, my + (10 + 18 * k) * math.sin(a) * wob
            c.line_to(px, py)
        c.close_path()
        c.set_source_rgb(*hexc("#0B1F3F")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    else:
        k = f["frown"]
        c.set_source_rgb(*INK); c.set_line_width(10)
        if f["wob"] > 0.05:
            c.move_to(-60, my + 8)
            for j in range(1, 13):
                c.line_to(-60 + 10 * j, my + 8 - 12 * k + 6 * math.sin(j * 1.6 + t * 25) * f["wob"])
            c.stroke()
        else:
            c.move_to(-60, my + 10 * k); c.curve_to(-25, my - 18 * k, 25, my - 18 * k, 60, my + 10 * k); c.stroke()
    # icicle beard, hanging down
    by = -392
    for j in range(9):
        bx = -150 + 300 * j / 8
        ln = (130, 170, 150, 200, 175, 200, 150, 170, 130)[j]
        c.move_to(bx - 22, by); c.line_to(bx + 4 * math.sin(j), by + ln); c.line_to(bx + 22, by); c.close_path()
        c.set_source_rgb(*hexc("#E7F5FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for j in range(7):
        ellipse(c, -132 + 44 * j, by - 4, 33, 21, INK, stroke=False)
    for j in range(7):
        ellipse(c, -132 + 44 * j, by - 4, 28, 16, (0.96, 0.99, 1), stroke=False)
    # melt drips running down his sides
    if melt > 0.05:
        for j, (sx2, sy2) in enumerate(((-178, -520), (176, -380), (-176, -300), (178, -560))):
            q = (t * 1.1 + j * 0.37) % 1
            c.save(); c.translate(sx2, sy2 + 120 * q)
            c.move_to(0, -24); c.curve_to(18, -2, 20, 18, 0, 24); c.curve_to(-20, 18, -18, -2, 0, -24); c.close_path()
            a = min(1, melt * 1.5) * (1 - q)
            c.set_source_rgba(0.78, 0.93, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
            c.restore()
    # tears
    if f["tear"] > 0.01:
        k = f["tear"]
        for sd in (-1, 1):
            tx, ty = 130 * sd, -540 + 50 * k
            c.save(); c.translate(tx, ty); c.scale(S(0.4 + 0.8 * k), S(0.4 + 0.8 * k))
            c.move_to(0, -30); c.curve_to(22, -4, 26, 22, 0, 30); c.curve_to(-26, 22, -22, -4, 0, -30); c.close_path()
            c.set_source_rgba(0.75, 0.92, 1, 0.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            ellipse(c, -6, 4, 6, 8, WHITE, stroke=False)
            c.restore()
    if hug is not None:
        hug(c)
    # arms (left = his right on screen-left)
    (lx, ly), (rx, ry) = arms
    _arm(c, -168, -400, lx, ly, KING_B, wave[0], t)
    _arm(c, 168, -400, rx, ry, KING_M, wave[1], t)
    c.restore()
