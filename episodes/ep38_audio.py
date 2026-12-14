"""Sound for FRIDGE KINGDOM Ep38 "The Mural" (variant B: cold open)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep11_audio import scratch
from ep25_audio import music_box
from ep36_audio import scrub, rubber_squeak, squelch, giggle, bubble_pops, big_sigh
from audio import SR, midi, place, plink, whoosh, thud, pop, boing, sweep, sting, ding, tarr, lowpass
import ep38 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(38)


def ping():
    out = plink(midi(96)) * 0.6
    place(out, plink(midi(103)) * 0.4, 0.04, 1.0)
    return out


def thump():
    out = thud() * 1.0
    n = len(out)
    return out + lowpass(rng.standard_normal(n), 0.08) * np.exp(-np.arange(n) / SR * 18) * 0.8


def scrubs(mix, a, b, gain=0.6, rate=0.16):
    at = a
    while at < b:
        place(mix, scrub(), at, gain)
        at += rate


def awww(at, mix, g=1.0):
    for k, m in enumerate((62, 67, 71, 74, 79)):
        place(mix, sweep(midi(m + 2), midi(m - 3), 0.9, vib=6, vdepth=0.03) * 0.25, at + 0.04 * k, g)


def cheers(at, mix, g=1.0):
    for k, m in enumerate((50, 57, 62, 69, 74)):
        place(mix, E.gib(2, m, spread=5, syl=0.2, bright=0.7), at + 0.05 * k, 0.35 * g)
    place(mix, peep(), at + 0.2, 0.5 * g)


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # ---- cold open: bouncing in a cloud of bubbles ----
    mix += E.bouncy(0.0, V.T_SPLAT + 0.2, base=64, gain=0.16)
    for a, b, x0, x1, h in V.COLD:
        if a >= 0:
            place(mix, boing(), a, 0.55)
    place(mix, giggle(86), 0.2, 0.7)
    bubble_pops(0.0, 3.0, mix, rate=0.14, gain=0.2)
    place(mix, squelch(), V.T_SPLAT, 1.0)
    place(mix, E.splat(), V.T_SPLAT, 0.5)
    place(mix, boing(), V.T_UPWALL[0], 0.4)
    place(mix, sweep(midi(67), midi(76), 0.6, vib=4, vdepth=0.02) * 0.4, V.T_WINDUP0[0], 0.5)   # scrub...?
    # ---- the gang drops in ----
    for k in ("crumb", "pk0", "pk1", "pk2", "pk3", "pk4", "peep", "dill", "wilt"):
        g = 0.55 if k.startswith("pk") else 1.0
        place(mix, whoosh(0.35), V.LAND[k] - 0.35, 0.15 * g)
        place(mix, thump(), V.LAND[k], 0.9 * g)
    place(mix, sweep(midi(80), midi(70), 0.25) * 0.4, V.T_DROPBACK[0], 0.6)
    place(mix, E.gib(2, 64, spread=4, syl=0.08), V.LAND["crumb"] + 0.15, 0.4)
    place(mix, peep(), V.LAND["peep"] + 0.1, 0.4)
    # ---- the wall: drumroll ----
    place(mix, E.drumroll(V.HOPS[0][1] - V.SHOT_WALL - 0.1), V.SHOT_WALL + 0.1, 0.5)
    place(mix, E.gib(1, 50, spread=1, syl=0.2, bright=0.4), V.T_HMPH, 0.7)
    place(mix, sweep(midi(72), midi(79), 0.3, vib=4, vdepth=0.02) * 0.4, V.T_TILT, 0.6)       # ?
    place(mix, giggle(84), V.T_GRIN + 0.1, 0.9)
    bubble_pops(V.T_WIGGLE[0], V.T_WIGGLE[1], mix, rate=0.12, gain=0.2)
    # ---- the scrubbing ----
    mix += E.bouncy(V.HOPS[0][1], V.T_TO_WILT[1], base=66, gain=0.17)
    for name, th, ts, tp in V.HOPS:
        place(mix, boing(), th, 0.45)
        end = tp if tp else V.SWEEP[1]
        scrubs(mix, ts, end, 0.65, 0.13)
    for name in V.ORDER:
        place(mix, ping(), V.PING[name], 0.6 if not name.startswith("pk") else 0.45)
        place(mix, E.gib(1, 70 if name.startswith("pk") else 60, spread=4, syl=0.08), V.PING[name] + 0.1, 0.25)
    place(mix, rubber_squeak(0.35, 1400), V.PING["dill"], 0.8)
    place(mix, shimmer(0.8), V.PING["dill"], 0.35)
    bubble_pops(V.HOPS[0][2], V.T_TO_WILT[1], mix, rate=0.18, gain=0.16)
    # ---- the standoff ----
    place(mix, boing(), V.T_TO_WILT[0], 0.4)
    place(mix, sting(), V.T_SHIELD, 0.4)
    place(mix, violin_tremolo(V.T_OVER[0] - V.T_SHIELD, 64), V.T_SHIELD, 0.18)
    place(mix, E.gib(3, 60, spread=2, syl=0.05, bright=0.8), V.T_SQUEEZE, 0.2)
    place(mix, boing(), V.T_OVER[0], 0.85)
    place(mix, whoosh(0.5), V.T_OVER[0], 0.3)
    scrubs(mix, V.T_WIND[0], V.T_STOP, 0.45, 0.12)
    place(mix, sweep(midi(60), midi(72), 0.5) * 0.35, V.T_WIND[0], 0.5)
    # ---- the stop: music box ----
    place(mix, plink(midi(88)), V.T_STOP, 0.5)
    place(mix, shimmer(1.2), V.T_WIDE[0], 0.45)
    music_box(V.T_MBOX, V.T_SCOOT[0], mix, 0.32)
    place(mix, sweep(midi(74), midi(86), 0.9, vib=6, vdepth=0.03) * 0.45, 17.4, 0.6)          # ooooh
    place(mix, sweep(midi(62), midi(66), 0.4, vib=3, vdepth=0.02) * 0.35, 17.7, 0.4)          # Wilt: ?
    place(mix, squelch(), V.SLIDE[1], 0.4)
    place(mix, big_sigh(0.8), V.SLIDE[1] + 0.1, 0.35)
    place(mix, ding(), V.T_TWIG, 0.3)
    at = V.DRAWP[0]
    while at < V.DRAWP[1]:
        place(mix, scratch(0.1 + 0.08 * rng.random()), at, 0.6)
        at += 0.16 + 0.1 * rng.random()
    place(mix, plink(midi(84)), V.T_WAWAY[1], 0.4); place(mix, plink(midi(91)), V.T_WAWAY[1] + 0.12, 0.4)   # ta-da
    place(mix, boing(), V.T_SCOOT[0], 0.6)
    place(mix, squelch(), V.T_SCOOT[1], 0.5)
    # ---- blush + giant bubble ----
    place(mix, sweep(midi(70), midi(94), 1.1, vib=7, vdepth=0.03) * 0.35, V.BUBBLE[0], 0.6)
    place(mix, pop(), V.T_POP, 1.0)
    place(mix, plink(midi(96)), V.T_POP + 0.05, 0.4)
    awww(V.SHOT_AWW + 0.2, mix, 0.9)
    # ---- the Duck blinks ----
    place(mix, E.squeak(0.25), V.T_DBLINK + 0.02, 0.35)
    # ---- hug + hooray ----
    place(mix, boing(), V.T_HUGHOP[0], 0.4)
    place(mix, squelch(), V.T_HUGHOP[1], 0.5)
    cheers(V.T_HOORAY, mix, 1.0)
    place(mix, E.crash(), V.T_HOORAY, 0.3)
    mix += E.bouncy(V.T_HOORAY, V.T_LIGHT, base=62, gain=0.18)
    # ---- the light and the glove ----
    place(mix, E.choir(1.8), V.T_LIGHT, 0.5)
    place(mix, sting(), V.T_LOOKUP, 0.45)
    place(mix, whoosh(1.0), V.GLOVE_IN[0], 0.4)
    place(mix, rubber_squeak(0.35, 900), V.T_PINCH[0], 0.9)
    place(mix, violin_tremolo(V.DUNS[0] - V.LIFT[0], 62), V.LIFT[0], 0.2)
    place(mix, gasp(), V.T_GASP, 1.1)
    place(mix, boing(), V.T_JUMP[0], 0.5)
    place(mix, E.gib(1, 55, spread=1, syl=0.35, bright=0.3), 35.6, 0.3)
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    mix += E.hum() * 0.2
    out = np.tanh(mix * 1.1)
    out = sosfiltfilt(butter(4, 11000, fs=SR, output="sos"), out)
    out = out / np.max(np.abs(out)) * 0.7
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


if __name__ == "__main__":
    build(sys.argv[1])
