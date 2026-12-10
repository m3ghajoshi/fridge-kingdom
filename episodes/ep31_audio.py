"""Sound for FRIDGE KINGDOM Ep31 "The Lonely King" (variant A: title card first)."""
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
from ep11_audio import ooh
from ep13_audio import tinkle
from ep14_audio import crackle
from ep15_audio import sniff, chatter
from ep19_audio import warm_breath, shatter
from ep21_audio import splash
from ep22_audio import quick_squeak, tiptoe_music
from ep25_audio import music_box
from ep12_audio import flaps
from audio import SR, midi, place, plink, pluck, whoosh, thud, pop, boing, marimba, tarr, lowpass, sting
import ep31 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(31)


def drip():
    t = tarr(0.18)
    f = 900 + 1400 * t / 0.18
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 28) * 0.8


def mop(d=0.25):
    t = tarr(d)
    n = rng.standard_normal(len(t)); n = n - lowpass(n, 0.25)
    return n * np.sin(np.pi * t / d) * 0.3


def wail(d=0.9, base=74):
    t = tarr(d)
    f = midi(base) * (1 + 0.04 * np.sin(2 * np.pi * 7 * t)) * (1 - 0.15 * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.2) * 0.4


def sad_tune(start, end, mix, gain=0.2):
    mel = [69, 72, 76, 74, 72, 71, 69, 0, 67, 69, 71, 72, 71, 69, 68, 0]
    at, i = start, 0
    while at < end:
        m = mel[i % len(mel)]
        if m:
            place(mix, marimba(midi(m), 0.6), at, gain)
        if i % 4 == 0:
            place(mix, pluck(midi(45 + (3 if (i // 8) % 2 else 0)), 0.8, 0.2), at, gain * 0.8)
        at += 0.3; i += 1


def build(path):
    mix = np.zeros(N)
    # --- title ---
    place(mix, E.fanfare(), 0.05, 0.5)
    place(mix, shimmer(1.0), 0.6, 0.3)
    # --- the sigh; the tear ---
    place(mix, sigh(40), V.T_SIGH, 0.9)
    place(mix, violin_tremolo(1.6, 57), V.T_SIGH, 0.25)
    place(mix, whoosh(0.5) * 0.4, V.T_TEAR[0] + 0.1, 0.35)
    place(mix, tinkle(), V.T_TEAR[1], 1.0); place(mix, plink(midi(96)), V.T_TEAR[1], 0.5)
    for k in range(3):
        place(mix, pop(), V.T_PUFFS[0] + 0.15 * k, 0.25)
    place(mix, whoosh(0.6), V.T_INTO[0], 0.5); place(mix, shimmer(0.8), V.T_INTO[0] + 0.1, 0.5)
    # --- the memory ---
    music_box(V.M_ALONE, V.M_DOOR, mix, 0.18)
    place(mix, sigh(38), V.M_ALONE + 0.3, 0.7)
    for k in range(4):
        place(mix, thud(), V.M_ALONE + 0.4 + 0.3 * k, 0.12)
    place(mix, E.choir(1.0), V.M_DOOR, 0.4)
    place(mix, whoosh(0.4), V.M_DROP[0], 0.4)
    place(mix, boing(), V.M_DROP[1], 0.8); place(mix, quick_squeak(0.25, 1100), V.M_DROP[1] + 0.05, 0.7)
    place(mix, E.gib(1, 50, spread=1, syl=0.25, bright=0.3), V.M_SEE, 0.5)                  # oh!
    mix += E.bouncy(V.M_PLAY[0], V.M_FLY[0], base=64, gain=0.25)
    for k in range(4):
        place(mix, boing(), V.M_PLAY[0] + 0.475 * (k + 1) - 0.05, 0.35)
        place(mix, quick_squeak(0.18, 1150 + 100 * (k % 2)), V.M_PLAY[0] + 0.475 * k + 0.05, 0.5)
    place(mix, E.gib(5, 52, spread=3, syl=0.11, bright=0.3), V.M_PLAY[0] + 0.3, 0.45)        # ho ho ho
    place(mix, whoosh(0.5), V.M_FLY[0], 0.5)
    place(mix, splash(0.6), V.M_SPLOOSH, 0.9)
    place(mix, crackle(0.4), V.M_FREEZE[0], 0.8)
    place(mix, E.gib(1, 44, spread=1, syl=0.3, bright=0.2), V.M_FREEZE[1], 0.5)              # nooo
    for k, s0 in enumerate(V.M_SEARCH):
        place(mix, whoosh(0.25) * 0.5, s0, 0.3)
        place(mix, E.gib(1, 48 - 2 * k, spread=1, syl=0.22, bright=0.2), s0 + 0.1, 0.4)        # hmm?
        place(mix, marimba(midi(64 - 3 * k), 0.5), s0, 0.25)
    place(mix, pop(), V.T_POP[0] + 0.15, 0.8); place(mix, whoosh(0.4), V.T_POP[0], 0.4)
    # --- everyone sniffles ---
    sad_tune(V.T_POP[1], V.T_HUG, mix, 0.18)
    place(mix, sniff(0.5), V.T_SNIFF, 0.9); place(mix, sniff(0.5), V.T_SNIFF + 0.4, 0.7)
    place(mix, wail(0.9, 76), V.T_CHIP[0], 0.8)
    for k in range(4):
        place(mix, drip(), V.T_CHIP[0] + 0.6 + 0.15 * k, 0.4)
    for k in range(4):
        place(mix, mop(), V.T_MOP[0] + 0.22 * k, 0.8)
    # --- Squeak's hug; the freeze; Peep's breath ---
    for a, b in V.T_SQ_HOPS:
        place(mix, boing(), b - 0.02, 0.6)
    place(mix, quick_squeak(0.3, 1250), V.T_HUG, 1.0)
    place(mix, ooh(1.0), V.T_HUG + 0.1, 0.4)
    place(mix, E.gib(2, 46, spread=2, syl=0.2, bright=0.2), V.T_CUP[1], 0.5)                 # awww
    place(mix, shimmer(0.6), V.T_CUP[1], 0.3)
    place(mix, crackle(0.5), V.T_FREEZE[0], 1.0); place(mix, plink(midi(91)), V.T_FREEZE[1], 0.4)
    place(mix, E.gib(1, 42, spread=1, syl=0.3, bright=0.2), V.T_OOPS, 0.6)                   # oops
    flaps(mix, V.T_FLY_UP[0], V.T_FLY_DN[1], rate=0.09, gain=0.25)
    place(mix, peep(), V.T_FLY_UP[0] + 0.1, 0.5)
    place(mix, warm_breath(V.T_BREATH[1] - V.T_BREATH[0]), V.T_BREATH[0], 0.8)
    for k in range(5):
        place(mix, drip(), V.T_THAW[0] + 0.18 * k, 0.35)
    place(mix, quick_squeak(0.25, 1300), V.T_SHAKE, 1.0)
    place(mix, warm_breath(V.T_BREATH2[1] - V.T_BREATH2[0]), V.T_BREATH2[0], 0.8)
    place(mix, shatter(), V.T_SHATTER, 1.0); place(mix, thud(), V.T_SHATTER, 0.4)
    place(mix, chatter(0.7), V.T_BRR, 0.6)
    # --- the sneaky yoink ---
    place(mix, plink(midi(100)), V.T_GLEAM, 0.6); place(mix, shimmer(0.5), V.T_GLEAM, 0.3)
    place(mix, E.gib(3, 58, spread=2, syl=0.1, bright=0.4), V.T_GRIN, 0.5)                   # heh heh heh
    tiptoe_music(V.T_GRIN, V.T_JUMP[0], mix, 0.25)
    for k in range(6):
        place(mix, pluck(midi(76), 0.06, 0.9), V.T_TIPTOE[0] + 0.28 * k, 0.25)
    place(mix, boing(), V.T_JUMP[0], 0.5)
    place(mix, whoosh(0.3), V.T_YOINK - 0.05, 0.6); place(mix, pop(), V.T_YOINK, 1.0)
    place(mix, plink(midi(88)), V.T_YOINK + 0.05, 0.5)
    place(mix, thud(), V.T_LAND[1], 0.5)
    place(mix, gasp(), V.T_GASP, 0.9); place(mix, gasp(), V.T_GASP + 0.05, 0.5)
    place(mix, E.fanfare(), V.T_PROUD, 0.25)
    # --- the melt ---
    place(mix, drip(), V.T_DRIP1 + 0.45, 1.0)
    place(mix, drip(), V.T_DRIP2 + 0.45, 1.0)
    place(mix, drone(V.END_T - V.T_DRIP2), V.T_DRIP2, 0.6)
    place(mix, E.gib(1, 44, spread=1, syl=0.35, bright=0.2), V.T_DRIP1 + 0.3, 0.5)           # huh?
    rnd = np.random.default_rng(7)
    at = V.T_MELT[0]
    while at < V.DUNS[0]:
        place(mix, drip(), at + 0.45, 0.6 + 0.3 * rnd.random())
        at += 0.33
    place(mix, violin_tremolo(V.DUNS[0] - V.T_MELT[0], 52), V.T_MELT[0], 0.3)
    place(mix, E.splat(), V.T_SPLAT, 0.8)
    place(mix, E.gib(2, 40, spread=2, syl=0.3, bright=0.2), V.T_MELT[0] + 2.4, 0.5)         # uh-oh
    place(mix, plink(midi(84)), V.T_DUCK, 0.3)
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
