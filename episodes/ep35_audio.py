"""Sound for FRIDGE KINGDOM Ep35 "The Treaty" (variant A: title card first)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import drone, violin_tremolo
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep9_audio import gulp
from ep10_audio import tik, sigh
from ep11_audio import harp, ooh, scratch
from ep14_audio import crackle
from ep15_audio import sniff
from ep16_audio import slide_whistle
from ep20_audio import skid
from ep21_audio import cheerful
from ep22_audio import quick_squeak
from ep32_audio import fsss
from ep33_audio import wheee
from audio import SR, midi, place, plink, pluck, whoosh, thud, pop, boing, marimba, sweep, sting, ding, tarr
import ep35 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(35)


def record_scratch():
    t = tarr(0.35)
    n = rng.standard_normal(len(t))
    f = 1400 * np.exp(-t * 6) + 200
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * 0.5 + n * 0.3) * np.exp(-t * 7) * 0.8


def toot(base=76):
    """a tiny icy trumpet: two short bright notes."""
    out = np.zeros(int(SR * 0.6))
    for k, m in enumerate((base, base + 7)):
        t = tarr(0.2)
        f = midi(m)
        s = np.sign(np.sin(2 * np.pi * f * t)) * 0.3 + np.sin(2 * np.pi * f * 2 * t) * 0.3
        place(out, s * np.minimum(1, t / 0.01) * np.exp(-t * 6), 0.22 * k, 0.6)
    return out


def party(start, end, gain=0.3):
    """party music: bouncy groove with a kick on every beat (BEAT)."""
    out = np.zeros(N)
    out += E.bouncy(start, end, base=62, gain=gain)
    at = start
    while at < end:
        t = tarr(0.15)
        place(out, np.sin(2 * np.pi * (120 * np.exp(-t * 20) + 45) * t) * np.exp(-t * 18), at, gain * 1.6)
        at += V.BEAT
    return out


def build(path):
    mix = np.zeros(N)
    # --- title card ---
    place(mix, E.fanfare(), 0.1, 0.35)
    place(mix, whoosh(0.6), 0.2, 0.3)
    place(mix, plink(midi(96)), 0.86, 0.7); place(mix, ding(), 0.86, 0.4)
    place(mix, shimmer(1.0), 0.9, 0.3)
    # --- B: Chip arrives ---
    for t0 in V.TIKS:
        place(mix, tik(), t0, 1.0)
    place(mix, toot(), V.T_TOOT, 0.7)
    place(mix, crackle(V.T_GROW[1] - V.T_GROW[0] + 0.1), V.T_GROW[0], 0.8)
    place(mix, sweep(midi(84), midi(60), 0.6) * 0.3, V.T_GROW[0], 0.3)
    place(mix, wheee(1.0, 800, 1500), V.T_SLIDE[0] + 0.05, 0.55)
    place(mix, slide_whistle(1600, 500, 1.0) * 0.4, V.T_SLIDE[0], 0.4)
    place(mix, skid(0.6), V.T_SKID[0], 0.7)
    place(mix, pop(), V.T_BUMP, 0.8)
    place(mix, quick_squeak(0.18, 1000), V.T_BUMP + 0.02, 0.3)
    place(mix, E.gib(1, 76, spread=1, syl=0.15, bright=0.5), V.T_BUMP + 0.1, 0.5)   # eep
    place(mix, E.fanfare(), V.T_TADA, 0.4)
    place(mix, shimmer(1.0), V.T_TADA, 0.3)
    place(mix, ooh(1.4), V.T_TADA + 0.3, 0.7)
    place(mix, peep(), V.T_TADA + 0.3, 0.6)
    harp(V.T_BOW[0], mix, notes=(72, 76, 79, 84), step=0.12, gain=0.25)
    # --- C: the gift ---
    harp(V.T_GIFT, mix, gain=0.3)
    place(mix, shimmer(1.2), V.T_GIFT, 0.35)
    place(mix, gasp(), V.T_GASP, 0.9)
    place(mix, boing(), V.T_HOP[0], 0.5)
    place(mix, plink(midi(91)), V.T_ON, 0.8)
    place(mix, E.fanfare(), V.T_PROUD, 0.35)
    place(mix, sniff(0.5), V.T_SNIFF, 0.8)
    for k, m in enumerate((67, 72, 76, 79)):
        place(mix, marimba(midi(m), 0.5), V.T_PROUD + 0.2 + 0.18 * k, 0.25)
    place(mix, E.gib(1, 50, spread=1, syl=0.22, bright=0.3), V.T_NODS[0], 0.5)          # mm.
    place(mix, E.gib(1, 55, spread=1, syl=0.22, bright=0.3), V.T_NODS[0] + 0.5, 0.5)    # mm!
    place(mix, thud(), V.T_NODS[0] + 0.05, 0.25); place(mix, thud(), V.T_NODS[0] + 0.55, 0.25)
    # --- D: the party ---
    mix += party(V.SHOT_D, V.T_STOP)
    mix += party(V.T_RESUME, V.SHOT_E + 0.2)
    for k in range(10):
        place(mix, quick_squeak(0.12, 1150 + 40 * (k % 3)), V.SHOT_D + V.BEAT * (2 * k + 1), 0.25)
    place(mix, shimmer(0.8), V.T_EYE[0], 0.35)
    place(mix, sweep(midi(43), midi(48), 0.5, vib=4) * 0.4, V.T_EYE[1], 0.35)            # a deep icy "hm?"
    place(mix, ding(), V.T_WINK, 0.5); place(mix, plink(midi(100)), V.T_WINK + 0.05, 0.5)
    place(mix, E.squeak(0.25), V.T_DBOB, 0.6)
    place(mix, record_scratch(), V.T_STOP, 0.9)
    place(mix, gasp(), V.T_STOP + 0.15, 0.5)
    place(mix, peep(), V.T_RESUME - 0.2, 0.5)
    # --- E: the treaty ---
    for k in range(5):
        place(mix, thud(), V.T_MARCH[0] + 0.2 * k, 0.3)
    place(mix, fsss(0.9), V.T_BREATH[0], 0.6)
    place(mix, shimmer(1.0), V.T_REVEAL[0], 0.4)
    place(mix, drone(1.6), V.T_FINGER[0], 0.25)
    place(mix, sweep(midi(55), midi(50), 0.9, vib=3) * 0.3, V.T_FINGER[0], 0.3)
    place(mix, plink(midi(100)), V.T_TINK, 1.0); place(mix, ding(), V.T_TINK, 0.6)
    place(mix, shimmer(1.2), V.T_TINK + 0.05, 0.5)
    for k in range(5):
        place(mix, E.gib(2, 64 + 3 * k, spread=3, syl=0.12, bright=0.5), V.T_CHEER + 0.05 * k, 0.35)
    place(mix, E.fanfare(), V.T_CHEER, 0.35)
    cheerful(V.T_CHEER + 0.3, V.SHOT_F - 0.2, mix, 0.2)
    # --- F: the drawer (party muffled above) ---
    place(mix, whoosh(0.6), V.SHOT_F - 0.3, 0.4)
    muff = np.zeros(N)
    cheerful(V.SHOT_F, V.T_PAN[0] + 0.5, muff, 0.25)
    muff = sosfiltfilt(butter(2, 500, fs=SR, output="sos"), muff)
    tt = np.arange(N) / SR
    muff *= np.clip((V.T_PAN[0] + 0.5 - tt) / 1.0, 0, 1)
    mix += muff
    place(mix, drone(V.T_PAN[0] - V.SHOT_F), V.SHOT_F, 0.2)
    at = V.T_SCRATCH[0]
    while at < V.T_SCRATCH[1]:
        place(mix, scratch(0.12), at, 1.0)
        at += 0.15
    place(mix, sigh(52), V.T_SIGH, 0.6)
    # --- G: the drawing ---
    place(mix, whoosh(1.2), V.T_PAN[0], 0.3)
    place(mix, sting(), V.T_REVEAL_D, 0.8)
    place(mix, violin_tremolo(V.DUNS[0] - V.T_REVEAL_D, 62), V.T_REVEAL_D, 0.25)
    place(mix, gulp(), V.T_GULP, 1.0)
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
