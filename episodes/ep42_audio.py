"""Sound for FRIDGE KINGDOM Ep42 "The Bin" (variant B: cold open)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo
from ep6_audio import clang
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep12_audio import flaps
from ep13_audio import creak
from ep15_audio import sniff
from ep16_audio import slide_whistle
from ep18_audio import scream
from ep30_audio import rustle
from ep36_audio import giggle, bubble_pops
from ep39_audio import fwump, awww
from audio import SR, tarr, midi, place, plink, pluck, whoosh, thud, boing, sweep, sting, pop, bonk, lowpass
import ep42 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(42)


def brush(d=0.18):
    t = tarr(d)
    n = rng.standard_normal(len(t)); n = n - lowpass(n, 0.4)
    return n * np.exp(-t * 18) * 0.5


def upright_bass(f, d=0.32):
    t = tarr(d)
    return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 6) * np.minimum(1, t / 0.01)


def swing(start, end, mix, gain=0.3, root=43):
    """A sly walking bass + brushes + muted piano stabs: Slip's theme."""
    beat = 0.4
    walk = [0, 4, 7, 9, 10, 9, 7, 4]
    k = 0
    at = start
    while at < end:
        place(mix, upright_bass(midi(root + walk[k % 8])), at, gain)
        place(mix, brush(), at, gain * 0.5)
        place(mix, brush(0.08), at + beat * 0.66, gain * 0.35)        # swung "and"
        if k % 2 == 1:
            for m in (root + 24 + 4, root + 24 + 10, root + 24 + 14):   # a cheeky 9th-chord stab
                place(mix, pluck(midi(m), 0.18, 0.4), at + beat * 0.66, gain * 0.25)
        at += beat
        k += 1


def jazzy_sting(at, mix, gain=0.5):
    for j, m in enumerate((67, 70, 74, 77, 81)):
        place(mix, pluck(midi(m), 0.5, 0.6), at + j * 0.05, gain * 0.5)
    place(mix, upright_bass(midi(43), 0.6), at, gain)
    place(mix, E.crash(), at + 0.3, gain * 0.25)


def fwip():
    a = sweep(midi(76), midi(96), 0.16, vib=0) * 0.5
    b = rustle(0.15) * 0.6
    n = min(len(a), len(b))
    return a[:n] + b[:n]


def chuckle(mix, at, gain=0.5):
    for j in range(3):
        place(mix, E.gib(1, 50 - j, spread=1, syl=0.1, bright=0.4), at + j * 0.2, gain)


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # ---- cold open: tumbling in ----
    place(mix, scream(0.9, 62), 0.0, 0.45)
    place(mix, sweep(midi(84), midi(60), 2.2, vib=4, vdepth=0.02) * 0.22, 0.0, 0.7)        # falling whistle
    place(mix, E.gib(1, 80, spread=1, syl=0.2, bright=0.6), V.FALLS["ch"][0] + 0.2, 0.45)  # eep
    for nm in ("di", "ch", "pe"):
        place(mix, fwump(), V.FALLS[nm][1], 0.8)
    place(mix, peep(), V.FALLS["pe"][1] + 0.05, 0.35)
    place(mix, E.squeak(0.25), V.FALLS["pe"][1] + 0.1, 0.3)
    place(mix, fwump(), V.FALLS["su"][1], 1.0); place(mix, thud(), V.FALLS["su"][1], 0.8)
    bubble_pops(V.FALLS["su"][1], V.FALLS["su"][1] + 1.2, mix)
    # ---- the coffee filter ----
    place(mix, rustle(1.0), V.RUSTLE[0], 0.7)
    place(mix, pop(), V.POP_C[0] + 0.05, 0.8)
    place(mix, pop(), V.POP_W[0] + 0.05, 0.6)
    place(mix, sting(), V.T_SEE, 0.4)
    place(mix, E.gib(3, 64, spread=4, syl=0.1, bright=0.6), V.T_SEE + 0.1, 0.5)
    # ---- the hug ----
    place(mix, peep(), V.PEEP_HOP[1], 0.5)
    awww(V.HUG[0] + 0.4, mix, 0.9)
    for j in range(4):
        place(mix, plink(midi(84 + 3 * j)), V.HUG[0] + 0.3 + 0.35 * j, 0.25)
    place(mix, sweep(midi(60), midi(66), 0.25) * 0.3, V.T_PAT + 0.2, 0.4)
    place(mix, E.gib(1, 48, spread=1, syl=0.22, bright=0.4), V.T_HMPH, 0.6)               # hmph
    place(mix, sniff(0.5), V.T_TEAR + 0.1, 0.6)
    place(mix, shimmer(1.0), V.HUG[0] + 1.0, 0.2)
    # ---- Slip ----
    jazzy_sting(V.T_PEEK, mix, 0.55)
    place(mix, sting(), V.T_TURN, 0.3)
    swing(V.WALK[0], V.D_MARCH[0], mix, 0.32)
    place(mix, plink(midi(96)), V.TIP[0] + 0.35, 0.45)                                    # ting!
    place(mix, sweep(midi(55), midi(62), 0.4) * 0.15, V.NOD[0], 0.4)                       # the Duck nods
    place(mix, E.squeak(0.2), V.NOD[1] - 0.1, 0.2)
    for j, m in enumerate((67, 71, 74, 79)):                                               # ta-daaa
        place(mix, pluck(midi(m), 0.6, 0.6), V.WIDE[0] + 0.2 + j * 0.08, 0.35)
    place(mix, E.gib(2, 70, spread=4, syl=0.15, bright=0.4), V.WIDE[0] + 0.6, 0.4)          # ooooh
    # ---- war ----
    place(mix, E.gib(2, 46, spread=2, syl=0.14, bright=0.5), V.T_GRR, 0.7)
    place(mix, E.gib(2, 56, spread=5, syl=0.12, bright=0.7), V.T_HYA, 0.7)
    place(mix, sweep(midi(55), midi(48), 0.3) * 0.3, V.ARM_FLOOR[1] - 0.1, 0.4)            # flop.
    for nm, ts in V.SLIPS.items():
        place(mix, fwip(), ts, 0.9)
        place(mix, bonk(), ts + V.FALL_D, 0.8)
        place(mix, E.gib(1, dict(di=58, cr=62, ch=78)[nm], spread=1, syl=0.12, bright=0.6), ts + 0.05, 0.4)
    place(mix, E.gib(1, 80, spread=1, syl=0.15, bright=0.6), V.H_RUN[0], 0.4)              # eep
    for j in range(6):
        place(mix, plink(midi(91 + (j % 3) * 2)), 18.0 + j * 0.55, 0.15)                   # cartoon stars
    chuckle(mix, V.T_HEH, 0.6)
    swing(V.T_HEH, V.HELP[1], mix, 0.2, root=45)
    place(mix, boing(), V.HELP[0] + 0.2, 0.4)
    for j in range(3):
        place(mix, pop(), V.HELP[0] + 0.5 + 0.12 * j, 0.3)
    # ---- way up there ----
    place(mix, whoosh(0.9), V.TILT[0], 0.4)
    place(mix, E.choir(1.0), V.TILT[1] - 0.4, 0.15)
    place(mix, sweep(midi(64), midi(52), 0.7) * 0.25, V.TILT[1] + 0.1, 0.4)                 # "uh-oh"
    place(mix, whoosh(0.7), V.TILT_BACK[0], 0.3)
    flaps(mix, V.FLY[0], V.FLY[1], gain=0.5)
    place(mix, slide_whistle(midi(86), midi(58), V.DROP[1] - V.DROP[0] + 0.1), V.DROP[0] - 0.05, 0.5)
    place(mix, fwump(), V.DROP[1], 0.7)
    # ---- Slip knows Wilt ----
    place(mix, sweep(midi(70), midi(74), 0.25) * 0.3, V.T_NOTICE, 0.4)
    place(mix, sting(), V.T_DOUBLE, 0.3)
    place(mix, whoosh(0.6), V.SLIDE[0], 0.35)
    place(mix, violin_tremolo(V.T_GASP - V.SQUINT[0], 64), V.SQUINT[0], 0.12)
    place(mix, E.gib(3, 44, spread=2, syl=0.2, bright=0.3), V.SQUINT[0] + 0.2, 0.4)        # hmmm
    place(mix, gasp(), V.T_GASP, 0.9)
    place(mix, sting(), V.T_GASP + 0.02, 0.6)
    place(mix, pop(), V.HATPOP[0], 0.5)
    place(mix, thud(), V.HATPOP[1], 0.3)
    for j in range(3):
        place(mix, sweep(midi(70 + 2 * j), midi(76 + 2 * j), 0.25) * 0.25, V.T_Q + 0.12 * j, 0.4)
    # ---- the lid ----
    place(mix, creak(0.7), V.LIDFALL[0], 0.9)
    place(mix, clang(), V.T_SLAM, 1.1); place(mix, thud(), V.T_SLAM, 0.8)
    place(mix, violin_tremolo(V.DUNS[0] - V.T_SLAM - 0.3, 58), V.T_SLAM + 0.3, 0.15)
    place(mix, plink(midi(96)), V.T_WBLINK, 0.3)
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    hum = E.hum() * 0.2
    hum[int(V.T_SLAM * SR):] *= 0.3
    mix += hum
    out = np.tanh(mix * 1.1)
    out = sosfiltfilt(butter(4, 11000, fs=SR, output="sos"), out)
    out = out / np.max(np.abs(out)) * 0.7
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


if __name__ == "__main__":
    build(sys.argv[1])
