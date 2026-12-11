"""Sound for FRIDGE KINGDOM Ep32 "Melting Majesty" (variant B: cold open)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo, drone
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep10_audio import sigh
from ep12_audio import flaps
from ep14_audio import crackle
from ep17_audio import cha_ching, tick
from ep18_audio import footstep, minor_choir
from ep19_audio import warm_breath
from ep22_audio import quick_squeak
from ep25_audio import psst
from ep27_audio import groan
from ep31_audio import drip, mop, sad_tune
from audio import SR, midi, place, plink, pluck, whoosh, thud, pop, boing, marimba, tarr, lowpass, sweep, sting
import ep32 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(32)


def clunk():
    t = tarr(0.35)
    s = np.sin(2 * np.pi * (180 + 60 * np.exp(-t * 20)) * t) * np.exp(-t * 14)
    s += 0.5 * np.sin(2 * np.pi * 1250 * t) * np.exp(-t * 30) + 0.3 * np.sin(2 * np.pi * 1880 * t) * np.exp(-t * 26)
    return s * 0.8


def fweet():
    t = tarr(0.4)
    f = 2200 + 500 * np.minimum(1, t / 0.08) - 300 * np.maximum(0, t - 0.3) / 0.1
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.02 * np.sin(2 * np.pi * 30 * t))) / SR
    return np.sin(ph) * np.minimum(1, t / 0.02) * np.minimum(1, (0.4 - t) / 0.05) * 0.5


def fan(d=0.25):
    t = tarr(d)
    n = rng.standard_normal(len(t)); n = lowpass(n, 0.12)
    return n * np.sin(np.pi * t / d) ** 2 * 1.2


def fsss(d=1.0):
    t = tarr(d)
    n = rng.standard_normal(len(t)); n = n - lowpass(n, 0.3)
    return n * np.minimum(1, t / 0.03) * np.exp(-t * 2.5) * 0.45


def montage_music(start, end, mix, gain=0.22):
    """Bouncy can-do montage loop."""
    bass = [48, 48, 55, 55, 53, 53, 55, 50]
    mel = [72, 76, 79, 76, 77, 76, 74, 79]
    at, i = start, 0
    while at < end - 0.05:
        place(mix, pluck(midi(bass[i % 8] - 12), 0.25, 0.3), at, gain * 1.1)
        place(mix, marimba(midi(mel[i % 8]), 0.25), at + 0.14, gain * 0.8)
        if i % 2 == 0:
            place(mix, thud(), at, gain * 0.4)
        at += 0.275; i += 1


def heat_wobble(d):
    t = tarr(d)
    return (np.sin(2 * np.pi * 110 * t + 3 * np.sin(2 * np.pi * 0.7 * t)) * 0.3 +
            np.sin(2 * np.pi * 165 * t + 2 * np.sin(2 * np.pi * 0.5 * t)) * 0.2) * np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.4)


def build(path):
    mix = np.zeros(N)
    # --- cold open: the King melting; Dill horrified ---
    place(mix, violin_tremolo(3.4, 57), 0.0, 0.25)
    for k in range(18):
        place(mix, drip(), 0.12 + 0.19 * k + 0.05 * rng.random(), 0.45 + 0.3 * rng.random())
    place(mix, E.gib(2, 40, spread=2, syl=0.3, bright=0.2), 0.4, 0.4)              # the King: uh-oh
    place(mix, drip(), V.T_PLIP, 1.0); place(mix, E.splat(), V.T_PLIP, 0.4)
    place(mix, E.gib(1, 62, spread=1, syl=0.2, bright=0.5), V.T_LOOK, 0.6)         # Dill: !!
    place(mix, sting(), V.T_LOOK, 0.35)
    for k in range(4):
        place(mix, pluck(midi(67 + 2 * k), 0.1, 0.8), V.T_RUN[0] + 0.16 * k, 0.3)
    place(mix, E.gib(1, 60, spread=1, syl=0.15, bright=0.5), V.T_JUMP[0], 0.6)       # HUP
    place(mix, boing(), V.T_JUMP[0], 0.4)
    place(mix, whoosh(0.4), V.T_JUMP[0] + 0.2, 0.5)
    place(mix, clunk(), V.T_CLUNK, 1.0); place(mix, plink(midi(88)), V.T_CLUNK + 0.03, 0.4)
    place(mix, thud(), V.T_BACK[1], 0.4)
    place(mix, sigh(40), V.T_AHH[0], 0.9)                                           # ahhh
    place(mix, shimmer(0.8), V.T_AHH[0], 0.3)
    place(mix, E.fanfare(), V.T_YAY, 0.3)
    place(mix, E.gib(2, 64, spread=3, syl=0.1, bright=0.6), V.T_YAY, 0.5)            # YAY
    place(mix, drip(), V.T_STILL + 0.45, 1.0)
    place(mix, sweep(midi(55), midi(48), 0.7, vib=5, vdepth=0.02) * 0.4, V.T_DOTS, 0.5)  # deflate
    place(mix, fweet(), V.T_WHISTLE, 1.0)
    place(mix, peep(), V.T_WHISTLE + 0.3, 0.5)
    # --- cooling montage ---
    montage_music(V.M[0], V.M_END, mix, 0.22)
    for t0 in V.M:
        place(mix, cha_ching(), t0, 0.35); place(mix, whoosh(0.25), t0, 0.3)
    flaps(mix, V.M[0] + 0.1, V.M[1] - 0.1, rate=0.08, gain=0.3)
    place(mix, peep(), V.M[0] + 0.2, 0.4)
    place(mix, E.gib(1, 44, spread=1, syl=0.4, bright=0.2), V.M[0] + 0.6, 0.5)      # ahh (King)
    for k in range(6):
        place(mix, fan(), V.M[1] + 0.15 + 0.32 * k, 0.6)
    place(mix, E.gib(1, 44, spread=1, syl=0.4, bright=0.2), V.M[1] + 0.6, 0.45)
    for k in range(5):
        place(mix, E.gib(1, 76 + k, spread=1, syl=0.06, bright=0.6), V.M[2] + 0.1 + 0.08 * k, 0.3)  # hup x5
    place(mix, whoosh(0.4), V.T_TOSS[0], 0.4)
    place(mix, plink(midi(84)), V.T_TOSS[1], 0.5)
    place(mix, crackle(0.5), V.T_TOSS[1] + 0.1, 0.5)                                  # tsss
    place(mix, E.gib(1, 44, spread=1, syl=0.4, bright=0.2), V.T_TOSS[1] + 0.2, 0.45)
    place(mix, E.gib(1, 70, spread=1, syl=0.15, bright=0.4), V.M[3] + 0.3, 0.4)       # Chip: hug!
    place(mix, shimmer(0.6), V.M[3] + 0.4, 0.3)
    for k in range(5):
        place(mix, drip(), V.T_CHIPMELT + 0.18 * k, 0.5)
    place(mix, E.gib(1, 72, spread=1, syl=0.2, bright=0.3), V.T_CHIPMELT, 0.35)       # eep
    # --- worn out; Wilt's idea ---
    place(mix, E.gib(4, 58, spread=2, syl=0.1, bright=0.3), V.T_PANT + 0.1, 0.35)     # pant pant
    place(mix, drip(), V.T_PANT + 0.4, 0.8)
    place(mix, psst(), V.T_PSST, 1.0)
    place(mix, boing(), V.T_WILT[0] + 0.1, 0.4)
    place(mix, plink(midi(91)), V.T_POINT, 0.5); place(mix, shimmer(0.7), V.T_POINT, 0.35)
    place(mix, sigh(46), V.T_POINT + 0.2, 0.4)
    place(mix, gasp(), V.T_SEE, 0.5)
    place(mix, E.gib(1, 60, spread=1, syl=0.15, bright=0.5), V.T_SHOVE[0], 0.6)       # HUP
    place(mix, E.gib(1, 56, spread=1, syl=0.5, bright=0.4), V.T_SHOVE[0] + 0.75, 0.6)  # HNNNG
    place(mix, sweep(midi(43), midi(55), 1.3, vib=12, vdepth=0.04) * 0.3, V.T_SHOVE[0], 0.5)  # stretchy arm
    place(mix, fsss(1.0), V.T_FSSH, 1.0); place(mix, crackle(0.6), V.T_FSSH, 0.6)
    place(mix, sigh(36), V.T_RELIEF[0] + 0.2, 1.0)                                    # ahhhh
    place(mix, shimmer(1.0), V.T_RELIEF[0], 0.3)
    sad_tune(V.T_RELIEF[0], V.STEPS[0] - 0.1, mix, 0.12)
    place(mix, drip(), V.T_LITTLE, 0.9)
    # --- footsteps; the door; warm air ---
    for s0 in V.STEPS:
        place(mix, footstep(), s0, 1.0)
    place(mix, gasp(), V.STEPS[0] + 0.15, 0.6)
    place(mix, E.choir(2.0), V.T_OPEN[0], 0.55)
    place(mix, whoosh(1.2), V.T_OPEN[0] + 0.2, 0.4)
    place(mix, heat_wobble(4.5), V.T_OPEN[0] + 0.3, 0.5)
    place(mix, groan(1.6), V.T_GROAN, 0.5)
    place(mix, E.gib(1, 38, spread=1, syl=1.2, bright=0.2), V.T_GROAN, 0.7)           # UUUUGH
    rnd = np.random.default_rng(9)
    at = V.T_OPEN[1]
    while at < V.DUNS[0]:
        place(mix, drip(), at, 0.35 + 0.3 * rnd.random())
        at += 0.16 + 0.1 * rnd.random()
    for k in range(4):
        place(mix, fan(0.18), V.T_GROAN + 1.0 + 0.22 * k, 0.4)
    # --- the Hand ---
    place(mix, minor_choir(2.5), V.T_HAND[0], 0.4)
    place(mix, drone(V.END_T - V.T_HAND[0]), V.T_HAND[0], 0.5)
    place(mix, tick(), V.T_HOVER[0] + 0.1, 0.8); place(mix, tick(), V.T_HOVER[0] + 0.75, 0.8)
    place(mix, marimba(midi(71), 0.4), V.T_Q, 0.3)
    place(mix, sting(), V.T_TURN, 0.6)
    place(mix, violin_tremolo(V.DUNS[0] - V.T_REACH[0], 55), V.T_REACH[0], 0.35)
    place(mix, gasp(), V.T_GASP, 0.9); place(mix, gasp(), V.T_GASP + 0.06, 0.5)
    place(mix, quick_squeak(0.3, 900), V.T_DUCK[0] + 0.35, 0.8)
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    mix += E.hum() * 0.2
    out = np.tanh(mix * 1.1)
    out = sosfiltfilt(butter(4, 11000, fs=SR, output="sos"), out)
    out = out / np.max(np.abs(out)) * 0.7
    tt = np.arange(N) / SR
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


if __name__ == "__main__":
    build(sys.argv[1])
