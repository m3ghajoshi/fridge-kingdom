"""Sound for FRIDGE KINGDOM Ep30 "Grandma's Letters" (variant B: cold open)."""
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
from ep10_audio import tik
from ep11_audio import ooh
from ep13_audio import tok, tinkle
from ep14_audio import pat, crackle
from ep15_audio import sniff, chatter
from ep22_audio import quick_squeak
from ep25_audio import music_box, projector
from ep29_audio import wobble, hic
from audio import SR, midi, place, plink, pluck, whoosh, thud, pop, boing, bonk, marimba, tarr, lowpass, sting
import ep30 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(30)


def rustle(d=0.7):
    t = tarr(d)
    n = rng.standard_normal(len(t)); n = n - lowpass(n, 0.3)
    env = (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t))) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.1)
    return n * env * 0.35


def tender(start, end, mix, gain=0.22):
    """A soft, warm little tune for the pat-pat."""
    mel = [72, 76, 79, 77, 76, 74, 72, 0, 74, 77, 81, 79, 77, 76, 74, 0]
    at, i = start, 0
    while at < end:
        m = mel[i % len(mel)]
        if m:
            place(mix, marimba(midi(m), 0.5), at, gain)
        if i % 4 == 0:
            place(mix, pluck(midi(48 + (5 if (i // 8) % 2 else 0)), 0.5, 0.3), at, gain * 0.8)
        at += 0.27; i += 1


def build(path):
    mix = np.zeros(N)
    # --- cold open: the sob, the tear ---
    place(mix, wobble(1.4, 50), 0.0, 0.9)
    place(mix, violin_tremolo(3.0, 57), 0.0, 0.3)
    place(mix, hic(), 1.35, 0.7)
    place(mix, whoosh(0.6) * 0.4, V.T_TEAR[0] + 0.2, 0.4)
    place(mix, tinkle(), V.T_SHATTER, 1.0); place(mix, plink(midi(96)), V.T_SHATTER, 0.5); place(mix, plink(midi(91)), V.T_SHATTER + 0.06, 0.4)
    place(mix, sniff(0.6), V.T_SNIFF, 1.0)
    # --- ahem; the letters ---
    place(mix, E.gib(2, 52, spread=2, syl=0.14, bright=0.4), V.T_AHEM[0] - 0.1, 0.55)   # ahem
    for a in V.T_AHEM:
        place(mix, tok(), a, 0.9)
    for k in range(4):
        place(mix, pluck(midi(60), 0.06, 0.8), V.T_STEP[0] + 0.2 * k, 0.25)
    place(mix, rustle(0.8), V.T_PULL[0], 0.9)
    place(mix, shimmer(0.8), V.T_PULL[1], 0.4); place(mix, plink(midi(84)), V.T_PULL[1], 0.3)
    place(mix, E.gib(1, 46, spread=1, syl=0.25, bright=0.2), V.T_PULL[1] + 0.1, 0.4)     # King: oh?
    place(mix, rustle(0.4), V.T_FAN[0], 0.6)
    place(mix, whoosh(0.6) * 0.5, V.T_ZOOM[0], 0.4)
    place(mix, shimmer(1.2), V.T_ZOOM[1], 0.35)
    place(mix, whoosh(0.7), V.T_RIP1, 0.4); place(mix, shimmer(0.7), V.T_RIP1 + 0.1, 0.5)
    # --- flashback ---
    place(mix, projector(V.T_BACK - V.FB0), V.FB0, 0.7)
    music_box(V.FB0 + 0.1, V.MB[0], mix, 0.18)
    _, _, toks, tiks = V.taps_at(V.FB0)
    for a in toks:
        place(mix, tok(), a, 0.75)
    for a in tiks:
        place(mix, tik(), a, 0.7)
    place(mix, quick_squeak(0.2, 900), V.FB_DUCK, 0.35)
    place(mix, E.gib(3, 70, spread=4, syl=0.1, bright=0.5), V.FB_TIK2[-1] + 0.2, 0.4)   # hee hee
    place(mix, E.gib(3, 52, spread=3, syl=0.12, bright=0.3), V.FB_TIK2[-1] + 0.3, 0.4)  # ho ho
    place(mix, whoosh(1.3) * 0.4, V.FB_LETTER[0], 0.3)
    place(mix, ooh(1.0), V.FB_LETTER[1], 0.35)
    for k, m in enumerate(V.MB):
        place(mix, whoosh(0.3) * 0.5, m, 0.3)
        place(mix, plink(midi(79 + 2 * k)), m + 0.05, 0.3)
        place(mix, marimba(midi(60 + 2 * k), 0.4), m, 0.25)
    place(mix, whoosh(0.7), V.T_RIP2, 0.4); place(mix, shimmer(0.7), V.T_RIP2 + 0.1, 0.5)
    # --- back now: the pyramid ---
    place(mix, sniff(0.5), V.T_BACK + 0.1, 0.6)
    for a in V.T_SUMMON:
        place(mix, tok(), a, 0.9)
    for k in range(8):
        place(mix, thud(), V.T_RUN[0] + 0.13 * k, 0.25); place(mix, marimba(midi(55 + (k % 4) * 2), 0.12), V.T_RUN[0] + 0.13 * k, 0.3)
    for k in range(2):
        place(mix, boing(), V.T_TOPROW[0] + 0.15 * k + 0.2, 0.35)
    place(mix, E.gib(2, 66, spread=3, syl=0.08), V.T_TOPROW[0], 0.4)                       # hup hup
    for a, b in V.T_CLIMB:
        place(mix, pluck(midi(67), 0.08, 0.7), b, 0.4)
    place(mix, boing(), V.T_SPRING, 0.9)
    place(mix, whoosh(0.5), V.T_SPRING + 0.05, 0.5)
    place(mix, bonk(), V.T_BONK, 1.4); place(mix, thud(), V.T_BONK, 0.6)
    for k in range(4):
        place(mix, plink(midi(88 + 3 * (k % 2))), V.T_BONK + 0.15 + 0.1 * k, 0.25)
    place(mix, thud(), V.T_CATCH, 0.6); place(mix, pop(), V.T_CATCH, 0.3)
    place(mix, E.gib(1, 44, spread=1, syl=0.35, bright=0.2), V.T_LIFT[0] + 0.2, 0.4)      # King: ...huh?
    for b in V.T_BLINKS:
        place(mix, plink(midi(76)), b, 0.3)
    # --- pat pat ---
    tender(V.T_PATS[0] - 0.2, V.T_LOOK - 0.1, mix, 0.2)
    for a in V.T_PATS:
        place(mix, pat(), a + 0.1, 1.0); place(mix, tok(), a + 0.1, 0.25)
    place(mix, sniff(0.5), V.T_PATS[3] + 0.3, 0.7)
    place(mix, E.gib(2, 48, spread=2, syl=0.2, bright=0.3), V.T_SMILE + 0.1, 0.4)         # heh
    place(mix, shimmer(0.8), V.T_SMILE, 0.3)
    place(mix, ooh(1.1), V.T_AWW, 0.5); place(mix, E.gib(4, 76, spread=2, syl=0.14, bright=0.1), V.T_AWW, 0.4)
    place(mix, crackle(0.5), V.T_FROST, 0.5)
    place(mix, chatter(0.7), V.T_BRRR, 0.5)
    # --- Squeak is HIS ---
    place(mix, drone(V.END_T - V.T_LOOK), V.T_LOOK, 0.6)
    place(mix, whoosh(0.5), V.T_POINT[0], 0.5)
    place(mix, quick_squeak(0.3, 1250), V.T_SQ + 0.1, 0.9)
    place(mix, sting(), V.T_STING, 1.0)
    place(mix, whoosh(0.5), V.T_SELF[0], 0.5)
    place(mix, E.gib(1, 40, spread=1, syl=0.3, bright=0.3), V.T_NOD[0], 0.7)               # HMF
    place(mix, thud(), V.T_NOD[0] + 0.15, 0.4); place(mix, thud(), V.T_NOD[0] + 0.5, 0.4)
    place(mix, gasp(), V.T_GASP, 1.0); place(mix, gasp(), V.T_GASP + 0.05, 0.6); place(mix, peep(), V.T_GASP + 0.1, 0.4)
    place(mix, quick_squeak(0.2, 1400), V.T_GASP + 0.3, 0.5)
    place(mix, violin_tremolo(1.4, 50), V.T_PUSH, 0.4)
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
