"""Sound for FRIDGE KINGDOM Ep39 "Into the Bag" (variant A: title card first)."""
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
from ep17_audio import tick
from ep30_audio import rustle
from ep31_audio import wail, sad_tune
from ep33_audio import creak
from ep36_audio import rubber_squeak, giggle, bubble_pops, big_sigh, squelch
from audio import SR, midi, place, plink, whoosh, thud, pop, boing, sweep, sting, ding, tarr, lowpass
import ep39 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(39)


def little_sniff(d=0.3):
    """A small, wet chick sniff."""
    t = tarr(d)
    n = rng.standard_normal(len(t))
    band = lowpass(n, 0.35) - lowpass(n, 0.08)
    env = np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.05)
    return band * env * 1.4


def fwump():
    out = thud() * 1.1
    n = len(out)
    out = out + lowpass(rng.standard_normal(n), 0.06) * np.exp(-np.arange(n) / SR * 14) * 0.9
    return out


def thunk():
    out = thud() * 1.4
    n = len(out)
    t = np.arange(n) / SR
    out = out + np.sin(2 * np.pi * 55 * t) * np.exp(-t * 9) * 0.8
    return out + lowpass(rng.standard_normal(n), 0.04) * np.exp(-t * 20) * 0.8


def patter(mix, a, b, gain=0.4, rate=0.11):
    at, k = a, 0
    while at < b:
        place(mix, tick() * (0.7 if k % 2 else 1.0), at, gain)
        at += rate; k += 1


def tick_tock(mix, a, b, gain=0.5):
    at, k = a, 0
    while at < b:
        t = tarr(0.07)
        f = 2000 if k % 2 == 0 else 1300
        place(mix, np.sin(2 * np.pi * f * t) * np.exp(-t * 80) * 0.6, at, gain)
        at += 0.5; k += 1


def awww(at, mix, g=1.0):
    for k, m in enumerate((62, 67, 71, 74, 79)):
        place(mix, sweep(midi(m + 2), midi(m - 3), 0.9, vib=6, vdepth=0.03) * 0.25, at + 0.04 * k, g)


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # ---- title card ----
    place(mix, E.fanfare(), 0.1, 0.5)
    place(mix, rustle(0.4), 1.0, 0.4)
    # ---- the glove holds Wilt up to the light ----
    place(mix, E.choir(2.6), V.T_TITLE, 0.55)
    place(mix, big_sigh(1.0), V.T_SIGH, 0.7)
    place(mix, sting(), V.SHOT_A2, 0.3)
    place(mix, E.gib(2, 60, spread=3, syl=0.12, bright=0.4), V.SHOT_A2 + 0.3, 0.4)
    place(mix, peep(), V.SHOT_A2 + 0.6, 0.3)
    for k in range(3):
        place(mix, plink(midi(79 - 3 * k)), V.T_WAVE[0] + 0.3 * k, 0.25)
    place(mix, E.gib(2, 58, spread=2, syl=0.28, bright=0.3), V.T_WAVE[0] + 0.1, 0.45)          # bye...
    sad_tune(V.SHOT_A3, V.SHOT_B1 + 0.3, mix, 0.12)
    # ---- into the bag ----
    place(mix, whoosh(1.2), V.CARRY[0], 0.35)
    place(mix, sting(), V.CARRY[1] - 0.1, 0.35)
    place(mix, violin_tremolo(V.T_LET - V.CARRY[1] + 0.2, 64), V.CARRY[1], 0.2)
    place(mix, rubber_squeak(0.2, 1100), V.T_LET, 0.6)
    place(mix, sweep(midi(84), midi(60), V.T_RUSTLE - V.T_LET) * 0.4, V.T_LET, 0.6)
    place(mix, rustle(0.8), V.T_RUSTLE, 1.0)
    place(mix, thud(), V.T_RUSTLE, 0.6)
    place(mix, gasp(), V.T_GASP, 1.2)
    place(mix, E.crash(), V.T_GASP, 0.15)
    place(mix, little_sniff(0.3), V.T_PEEK[1] + 0.1, 0.8)
    place(mix, little_sniff(0.25), V.T_PEEK[1] + 0.55, 0.6)
    # ---- Crumb decides ----
    place(mix, sting(), V.RUN[0], 0.35)
    patter(mix, V.RUN[0], V.RUN[1], 0.45)
    place(mix, sweep(midi(70), midi(74), 0.5, vib=12, vdepth=0.06) * 0.35, V.T_TEETER[0], 0.6)     # teeter
    tick_tock(mix, V.T_LOOKDN, V.CROUCH[0], 0.45)
    place(mix, violin_tremolo(V.JUMP[0] - V.T_LOOKDN, 60), V.T_LOOKDN, 0.16)
    place(mix, pop(), V.T_GRAB, 0.5)
    place(mix, E.gib(1, 46, spread=1, syl=0.32, bright=0.9), V.T_NO, 0.9)                     # NO!
    place(mix, E.gib(2, 44, spread=2, syl=0.14, bright=0.8), V.T_NO + 0.4, 0.5)
    place(mix, sweep(midi(67), midi(62), 0.8, vib=5, vdepth=0.02) * 0.3, V.T_LOOKBK + 0.1, 0.5)
    place(mix, plink(midi(76)), V.T_NOD, 0.35)
    place(mix, sweep(midi(55), midi(79), V.CROUCH[1] - V.CROUCH[0]) * 0.3, V.CROUCH[0], 0.5)
    place(mix, E.gib(1, 64, spread=1, syl=0.16, bright=0.8), V.JUMP[0], 0.8)                  # HUP!
    place(mix, boing(), V.JUMP[0], 0.6)
    place(mix, whoosh(1.0), V.JUMP[0] + 0.05, 0.4)
    place(mix, fwump(), V.JUMP[1], 1.0)
    place(mix, rustle(0.7), V.JUMP[1], 0.9)
    place(mix, pop(), V.T_POPUP[0] + 0.1, 0.5)
    place(mix, E.gib(2, 66, spread=3, syl=0.1, bright=0.5), V.T_POPUP[1], 0.35)
    awww(V.T_HUG + 0.1, mix, 0.8)
    # ---- Sudsy can't watch ----
    place(mix, squelch(), V.T_VISOR[0], 0.5)
    for k in range(4):
        place(mix, E.gib(3, 76, spread=2, syl=0.07, bright=0.7), V.T_VISOR[0] + 0.15 + 0.32 * k, 0.4)   # nonono
    bubble_pops(V.T_VISOR[0], V.SHOT_D3, mix, rate=0.15, gain=0.18)
    # ---- the Duck ----
    place(mix, creak(0.7), V.T_DTURN[0], 0.6)
    # ---- the knot ----
    place(mix, whoosh(0.7), V.GLOVE_DN[0], 0.35)
    place(mix, E.gib(1, 76, spread=1, syl=0.08, bright=0.9), V.T_DUCKDN[0] - 0.15, 0.6)       # eep!
    place(mix, E.gib(1, 64, spread=1, syl=0.08, bright=0.6), V.T_DUCKDN[0] - 0.05, 0.4)
    place(mix, rustle(V.GATHER[1] - V.GATHER[0] + 0.2), V.GATHER[0], 0.9)
    for k in range(4):
        place(mix, rubber_squeak(0.15, 800 + 150 * k), V.TWIST[0] + 0.17 * k, 0.6)
    place(mix, rubber_squeak(0.3, 1500), V.T_KNOT, 1.0)
    place(mix, whoosh(0.6), V.GLOVE_UP[0], 0.3)
    # ---- the door ----
    place(mix, sting(), V.DOOR[0] - 0.25, 0.4)
    place(mix, whoosh(V.DOOR[1] - V.DOOR[0] + 0.1), V.DOOR[0], 0.6)
    place(mix, thunk(), V.DOOR[1], 1.2)
    # ---- dark fridge: silence, then a sob ----
    place(mix, little_sniff(0.3), V.T_SNIFF, 0.9)
    place(mix, little_sniff(0.25), V.T_SNIFF + 1.0, 0.9)
    place(mix, little_sniff(0.2), V.T_SNIFF + 1.35, 0.7)
    place(mix, wail(0.9, 84), V.T_SNIFF + 1.75, 0.35)
    sad_tune(V.T_SNIFF + 0.3, V.T_SWORD[0] + 0.4, mix, 0.12)
    place(mix, violin_tremolo(V.DUNS[0] - V.T_SWORD[0], 55), V.T_SWORD[0], 0.25)
    place(mix, sweep(midi(43), midi(55), V.T_SWORD[1] - V.T_SWORD[0], vib=3, vdepth=0.01) * 0.3, V.T_SWORD[0], 0.6)
    place(mix, ding(), V.T_SWORD[1], 0.35)
    place(mix, shimmer(0.8), V.T_SWORD[1], 0.35)
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    hum = E.hum() * 0.2
    hum[int(V.SHOT_F * SR):int(V.T_SNIFF * SR)] *= 0.25          # the silence
    mix += hum
    out = np.tanh(mix * 1.1)
    out = sosfiltfilt(butter(4, 11000, fs=SR, output="sos"), out)
    out = out / np.max(np.abs(out)) * 0.7
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


if __name__ == "__main__":
    build(sys.argv[1])
