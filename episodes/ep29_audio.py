"""Sound for FRIDGE KINGDOM Ep29 "The Visitor" (variant A: title card first)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo, drone
from ep6_audio import clang
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun, rumble
from ep13_audio import creak
from ep14_audio import crackle
from ep15_audio import chatter
from ep16_audio import slide_whistle
from ep18_audio import minor_choir, wind
from ep20_audio import inhale, skid
from ep22_audio import quick_squeak, crack, tiptoe_music
from ep26_audio import strain
from ep27_audio import groan
from audio import SR, midi, place, plink, pluck, whoosh, thud, pop, boing, bonk, marimba, tarr, lowpass, sting
import ep29 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(29)


def rattle(d):
    out = np.zeros(int(SR * d) + SR)
    at = 0.0
    while at < d:
        t = tarr(0.05)
        s = sum(np.sin(2 * np.pi * f * t) for f in (900, 1430, 2210)) * np.exp(-t * 60)
        place(out, s * 0.3, at, float(rng.uniform(0.5, 1.0)))
        at += float(rng.uniform(0.05, 0.09))
    return out


def sputter():
    """The fanfare runs out of breath: a falling raspberry."""
    t = tarr(0.6)
    f = 220 - 120 * t / 0.6
    ph = 2 * np.pi * np.cumsum(f) / SR
    buzz = np.sign(np.sin(ph)) * 0.3 + rng.standard_normal(len(t)) * 0.15
    return lowpass(buzz, 0.3) * np.minimum(1, t / 0.02) * np.exp(-t * 3)


def wobble(d, base=62):
    """A huge, low, quivering voice: is it winding up to a roar, or a sob?"""
    t = tarr(d)
    vib = 1 + 0.06 * np.sin(2 * np.pi * 7 * t) * np.minimum(1, t / 0.6)
    f = midi(base) * (1 + 0.25 * t / d) * vib
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(np.sin(k * ph) / k ** 1.3 for k in range(1, 6))
    env = np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.2)
    return s * env * 0.35


def hic():
    t = tarr(0.18)
    f = midi(55) * (1 + 0.6 * t / 0.18)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.sin(np.pi * t / 0.18) * 0.6


def build(path):
    mix = np.zeros(N)
    # --- title ---
    place(mix, E.fanfare(), 0.1, 1.0)
    place(mix, plink(midi(88)), 0.4, 0.2); place(mix, plink(midi(91)), 0.7, 0.2)
    for k in range(4):
        place(mix, quick_squeak(0.12, 1200 + 80 * k, 0.6), 0.25 + 0.43 * k, 0.25)
    # --- the grille ---
    place(mix, drone(V.T_GASP - V.T_START), V.T_START, 0.8)
    place(mix, wind(V.T_GASP), V.T_START, 0.3)
    place(mix, rumble(1.2), V.T_START, 1.0); place(mix, groan(1.2), V.T_START + 0.1, 0.5)
    place(mix, rattle(V.T_RATTLE[1] - V.T_RATTLE[0]), V.T_RATTLE[0], 0.9)
    place(mix, clang(), V.T_POP, 1.0); place(mix, pop(), V.T_POP, 0.5)
    place(mix, slide_whistle(1300, 400, 0.5) * 0.5, V.T_POP + 0.05, 0.45)
    place(mix, clang(), V.T_LAND, 0.8); place(mix, boing(), V.T_LAND + 0.05, 0.5)
    place(mix, E.gib(2, 50, spread=3, syl=0.14, bright=0.3), V.T_LAND + 0.2, 0.4)
    for k in range(7):
        place(mix, pluck(midi(60), 0.06, 0.8), V.T_HOBBLE[0] + 0.19 * k, 0.25)       # cane taps as she hobbles off
    # --- he comes down ---
    place(mix, crackle(1.0), V.T_CROWN, 0.8); place(mix, creak(0.9), V.T_CROWN + 0.1, 0.5)
    place(mix, violin_tremolo(3.5, 50), V.T_CROWN + 0.3, 0.35)
    place(mix, shimmer(0.8), 6.4, 0.35); place(mix, crackle(0.8), 6.9, 0.7); place(mix, creak(0.7), 7.0, 0.5)
    place(mix, crackle(0.6), 8.2, 0.7); place(mix, groan(0.9), 8.3, 0.4)
    place(mix, thud(), V.T_STUCK, 1.3); place(mix, crack(), V.T_STUCK, 0.9); place(mix, bonk(), V.T_STUCK + 0.03, 0.5)
    for k in range(6):
        place(mix, plink(midi(84 + 3 * (k % 3))), V.T_STUCK + 0.25 + 0.08 * k, 0.25)  # ice bits tinkling down
    place(mix, pop(), V.T_ARMS, 0.7); place(mix, pop(), V.T_ARMS + 0.1, 0.7)
    for g in V.GRUNTS:
        strain(mix, g, 0.6, 40, 0.8); place(mix, creak(0.5), g + 0.1, 0.5)
    place(mix, minor_choir(2.0), V.T_GASP - 0.3, 0.35)
    place(mix, gasp(), V.T_GASP, 1.0); place(mix, gasp(), V.T_GASP + 0.06, 0.6)
    place(mix, peep(), V.T_GASP + 0.08, 0.5); place(mix, quick_squeak(0.2, 1300), V.T_GASP + 0.1, 0.5)
    place(mix, chatter(0.8), V.T_GASP + 0.25, 0.4)
    # --- everyone hides ---
    place(mix, E.gib(5, 64, spread=8, syl=0.06, bright=0.8), V.T_HIDE[0], 0.5)
    for k in range(10):
        place(mix, pluck(midi(62 + (k % 3) * 2), 0.06, 0.6), V.T_HIDE[0] + 0.12 * k, 0.35)
    place(mix, whoosh(0.5), V.T_HIDE[0] + 0.2, 0.4); place(mix, boing(), V.T_HIDE[1] - 0.1, 0.3)
    place(mix, E.gib(1, 55, spread=1, syl=0.22, bright=0.3), V.T_ALONE + 0.3, 0.45)
    place(mix, E.gib(2, 50, spread=2, syl=0.1, bright=0.2), V.T_ALONE + 0.5, 0.35)            # brrr
    for k in range(4):
        place(mix, thud(), V.T_MARCH[0] + 0.1 + 0.25 * k, 0.35); place(mix, marimba(midi(48 + 2 * k), 0.15), V.T_MARCH[0] + 0.1 + 0.25 * k, 0.35)
    place(mix, E.gib(3, 62, spread=5, syl=0.14, bright=0.9), V.T_WAR, 0.7)                    # HYAAAA
    place(mix, E.twang(), V.T_WAR + 0.05, 0.3)
    place(mix, E.fanfare()[: int(SR * 0.62)], V.T_FANFARE, 0.8)
    place(mix, sputter(), V.T_FANFARE + 0.65, 0.8)
    place(mix, plink(midi(76)), V.T_BLINK + 0.05, 0.3); place(mix, plink(midi(76)), V.T_BLINK + 0.25, 0.25)
    # --- the breath ---
    place(mix, inhale(V.T_INHALE[1] - V.T_INHALE[0]), V.T_INHALE[0], 1.0)
    place(mix, E.gib(1, 58, spread=1, syl=0.2, bright=0.4), V.T_INHALE[0] + 0.3, 0.35)      # Dill: uh-oh
    place(mix, whoosh(1.4), V.T_BLOW[0], 1.0); place(mix, wind(1.4), V.T_BLOW[0], 0.8)
    place(mix, crackle(0.6), V.T_FREEZE[0], 1.0); place(mix, crack(), V.T_FREEZE[0] + 0.3, 0.7)
    place(mix, shimmer(1.0), V.T_FREEZE[1], 0.4)
    # the Duck, on the statue
    place(mix, quick_squeak(0.25, 760), V.T_DUCKM + 0.35, 0.45)
    # --- the search ---
    place(mix, drone(V.T_OPEN[0] - V.T_BEAM), V.T_BEAM, 0.7)
    place(mix, shimmer(0.8), V.T_BEAM, 0.5)
    tiptoe_music(V.T_BEAM + 0.2, V.T_SQPOP - 0.1, mix, 0.2)
    place(mix, E.gib(1, 74, spread=1, syl=0.08), V.T_BEAM + 0.6, 0.35)                         # eep
    place(mix, E.gib(2, 56, spread=2, syl=0.12, bright=0.3), 25.9, 0.35)                       # sheepish heh-heh
    place(mix, quick_squeak(0.35, 1300), V.T_SQPOP + 0.15, 1.0)
    place(mix, sting(), V.T_SNAP, 0.9); place(mix, peep(), V.T_SNAP + 0.2, 0.3)
    place(mix, shimmer(0.6), V.T_WIDE + 0.2, 0.4)
    # --- roar... or sob? ---
    place(mix, inhale(1.4), V.T_OPEN[0], 1.1); place(mix, violin_tremolo(2.4, 57), V.T_OPEN[0], 0.35)
    place(mix, wobble(1.8, 50), V.T_SCRUNCH, 0.9)
    place(mix, hic(), V.T_HIC, 0.8)
    place(mix, wobble(1.6, 53), V.T_HIC + 0.35, 0.7)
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
