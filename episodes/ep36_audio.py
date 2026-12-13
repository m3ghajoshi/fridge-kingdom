"""Sound for FRIDGE KINGDOM Ep36 "Wilt's Warning" (variant B: cold open)."""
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
from ep10_audio import sigh
from ep15_audio import sniff
from ep18_audio import footstep
from ep22_audio import quick_squeak
from ep35_audio import record_scratch, party
from audio import SR, midi, place, plink, whoosh, thud, pop, boing, sweep, sting, ding, tarr, bonk, lowpass
import ep35_audio
import ep36 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
ep35_audio.N = N
rng = np.random.default_rng(36)


def huff():
    t = tarr(0.22)
    n = lowpass(rng.standard_normal(len(t)), 0.25)
    return n * np.sin(np.pi * t / 0.22) * 0.6


def big_sigh(d=1.0):
    """Wilt's enormous sigh: a falling voice over a gust of wind."""
    t = tarr(d)
    f = midi(52) * (1.15 - 0.35 * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.sin(np.pi * np.minimum(1, t / d)) ** 0.6
    n = lowpass(rng.standard_normal(len(t)), 0.35)
    return (np.sin(ph) * 0.4 + 0.2 * np.sin(2 * ph)) * env + n * env * 0.8


def inhale(d=0.9):
    t = tarr(d)
    n = lowpass(rng.standard_normal(len(t)), 0.3)
    return n * (t / d) ** 1.5 * 0.6


def scrub(d=0.16):
    t = tarr(d)
    n = rng.standard_normal(len(t))
    n = n - lowpass(n, 0.1)
    return n * np.sin(np.pi * t / d) * 0.5


def rubber_squeak(d=0.25, f0=900):
    t = tarr(d)
    f = f0 * (1 + 0.25 * np.sin(2 * np.pi * 7 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.sin(np.pi * t / d) * 0.5


def squelch():
    t = tarr(0.35)
    f = 260 * np.exp(-t * 5) + 90
    ph = 2 * np.pi * np.cumsum(f) / SR
    n = lowpass(rng.standard_normal(len(t)), 0.15)
    return (np.sin(ph) * 0.5 + n * 0.6) * np.exp(-t * 7)


def giggle(base=79):
    out = np.zeros(int(SR * 1.0))
    for k in range(5):
        place(out, sweep(midi(base - k), midi(base - k - 3), 0.12, vib=9, vdepth=0.04) * 0.5, 0.15 * k, 1.0)
    return out


def bubble_pops(start, end, mix, rate=0.22, gain=0.25):
    at = start
    k = 0
    while at < end:
        place(mix, plink(midi(88 + (k * 5) % 12)) * 0.5, at, gain)
        at += rate * (0.7 + 0.6 * ((k * 37) % 10) / 10)
        k += 1


def laugh():
    out = np.zeros(int(SR * 1.8))
    for k in range(6):
        place(out, E.gib(1, 55 - (k % 2) * 2, spread=1, syl=0.16, bright=0.5), 0.27 * k, 0.8)
    return out


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # --- party, until the record scratch ---
    mix += party(0.0, V.T_STOP, gain=0.28)
    for k in range(18):
        at = -0.25 + V.BEAT * (2 * k + 1)
        if 0 < at < V.T_STOP and not (V.T_SQ[0] - 0.2 < at < V.T_SQ_BACK[1]):
            place(mix, quick_squeak(0.12, 1150 + 40 * (k % 3)), at, 0.2)
    # --- Wilt arrives ---
    place(mix, thud(), V.T_SLAP, 0.8)
    place(mix, E.splat(), V.T_SLAP, 0.4)
    place(mix, whoosh(0.5), V.T_HAUL[0], 0.3)
    place(mix, thud(), V.T_HAUL[1], 0.5)
    for k in range(4):
        place(mix, huff(), V.T_PANT[0] + 0.23 * k, 0.7)
    place(mix, E.gib(1, 60, spread=2, syl=0.16, bright=0.4), V.T_PSST[0], 0.6)
    place(mix, E.gib(1, 64, spread=2, syl=0.18, bright=0.5), V.T_PSST[0] + 0.45, 0.7)
    place(mix, quick_squeak(0.2, 1300), V.T_SQ[0], 0.5)
    for k in range(2):
        place(mix, boing(), V.T_BOING[0] + 0.4 * k, 0.7)
        place(mix, quick_squeak(0.14, 1200), V.T_BOING[0] + 0.4 * k + 0.05, 0.35)
    place(mix, bonk(), V.T_BONK_D, 0.6)
    place(mix, E.gib(1, 52, spread=1, syl=0.12, bright=0.3), V.T_BONK_D + 0.15, 0.4)
    place(mix, E.gib(1, 50, spread=1, syl=0.2, bright=0.3), V.T_CONF + 0.3, 0.5)          # pfft
    # --- the sigh, the music stops ---
    place(mix, inhale(V.T_INHALE[1] - V.T_INHALE[0]), V.T_INHALE[0], 0.8)
    place(mix, big_sigh(1.1), V.T_SIGH, 1.0)
    place(mix, record_scratch(), V.T_STOP, 0.9)
    place(mix, gasp(), V.T_STOP + 0.25, 0.4)
    # --- the mime ---
    at = V.T_SCRUB[0]
    while at < V.T_SCRUB[1]:
        place(mix, scrub(), at, 0.7)
        at += 0.23
    bubble_pops(V.T_SCRUB[0] + 0.2, V.T_CARD[1], mix)
    place(mix, whoosh(0.4), V.T_CARD[0], 0.3)
    place(mix, sting(), V.T_CARD[1], 0.6)
    place(mix, violin_tremolo(1.0, 62), V.T_CARD[1], 0.2)
    place(mix, gasp(), V.T_GASP, 1.0)
    place(mix, peep(), V.T_GASP + 0.1, 0.4)
    # --- Dill laughs, Grandma bonks ---
    place(mix, laugh(), V.T_LAUGH[0], 0.8)
    place(mix, shimmer(0.6), V.T_LAUGH[0] + 0.7, 0.3)
    place(mix, whoosh(0.4), V.T_WIND[0] + 0.1, 0.35)
    place(mix, bonk(), V.T_BONK, 1.0)
    place(mix, E.gib(1, 47, spread=1, syl=0.22, bright=0.3), V.T_BONK + 0.3, 0.5)           # ow
    # --- the Duck turns, everyone looks ---
    place(mix, sweep(midi(50), midi(53), 1.1, vib=2, vdepth=0.01) * 0.25, V.T_DUCK[0], 0.4)  # creak
    place(mix, E.squeak(0.2), V.T_DUCK[1], 0.25)
    place(mix, whoosh(0.5), V.T_LOOK, 0.2)
    # --- THMP THMP THMP, the door ---
    for k, s0 in enumerate(V.STEPS):
        place(mix, footstep(), s0, 1.0 + 0.15 * k)
    for k in range(4):
        place(mix, E.gib(2, 60 + 4 * k, spread=4, syl=0.08, bright=0.6), V.STEPS[1] + 0.1 + 0.08 * k, 0.25)
    place(mix, E.choir(2.6), V.T_OPEN[0], 0.8)
    place(mix, whoosh(0.8), V.T_OPEN[0], 0.4)
    # --- the glove and Sudsy ---
    place(mix, whoosh(1.2), V.T_HAND[0], 0.35)
    for k in range(3):
        place(mix, squelch(), V.T_HAND[1] - 0.6 + 0.5 * k, 0.4)
    place(mix, rubber_squeak(0.22, 950), V.T_SQUEAK_G, 0.8)
    place(mix, rubber_squeak(0.22, 820), V.T_SQUEAK_G + 0.3, 0.8)
    bubble_pops(V.T_HAND[0] + 0.5, V.END_T - 0.3, mix, rate=0.35, gain=0.18)
    place(mix, pop(), V.T_EYES, 0.8)
    place(mix, ding(), V.T_EYES + 0.05, 0.3)
    place(mix, shimmer(0.6), V.T_GRIN, 0.35)
    place(mix, giggle(), V.T_GIGGLE, 0.8)
    place(mix, sniff(0.4), V.T_DOWN + 0.2, 0.3)
    place(mix, violin_tremolo(V.DUNS[0] - V.T_DOWN, 62), V.T_DOWN, 0.22)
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
