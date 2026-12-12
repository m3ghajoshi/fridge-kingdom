"""Sound for FRIDGE KINGDOM Ep34 "Two Kingdoms" (variant B: cold open)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo, drone
from ep6_audio import sad_violin
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep10_audio import tik
from ep12_audio import flaps
from ep15_audio import sniff
from ep17_audio import tick
from ep20_audio import heroic
from ep22_audio import quick_squeak
from ep30_audio import tender
from ep31_audio import drip, mop
from ep33_audio import wheee
from audio import SR, midi, place, plink, pluck, whoosh, thud, pop, boing, marimba, sweep, sting
import ep34 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(34)


def build(path):
    mix = np.zeros(N)
    # --- cold open: Squeak lands on Peep ---
    place(mix, wheee(0.6, 1200, 900), 0.0, 0.5)
    for k, b in enumerate(V.BOUNCES):
        place(mix, boing(), b, 0.8 - 0.2 * k)
        place(mix, quick_squeak(0.2, 1150 + 60 * k), b + 0.03, 0.6)
    place(mix, peep(), 1.0, 0.8); place(mix, peep(), 1.25, 0.7); place(mix, peep(), 1.5, 0.6)
    place(mix, shimmer(1.2), 0.6, 0.3)
    for k, m in enumerate((72, 76, 79, 84, 79, 84, 88)):
        place(mix, marimba(midi(m), 0.3), 0.5 + 0.22 * k, 0.3)
    # --- the lonely tiks ---
    place(mix, drone(V.SHOT_LOOK - V.SHOT_TIK + 0.3), V.SHOT_TIK, 0.35)
    for t0 in V.TIKS:
        place(mix, tik(), t0, 1.0)
        place(mix, whoosh(0.5), t0 + 0.05, 0.15)
    place(mix, pluck(midi(64), 1.2, 0.3), V.TIKS[0] + 0.5, 0.25)
    place(mix, pluck(midi(62), 1.2, 0.3), V.TIKS[1] + 0.5, 0.25)
    # --- tick-tock: Squeak looks back and forth ---
    for k, t0 in enumerate(V.LOOKS):
        place(mix, tick(), t0, 0.9)
        place(mix, marimba(midi(67 if k % 2 == 0 else 62), 0.35), t0, 0.35)
    place(mix, sweep(midi(60), midi(52), 0.7, vib=5, vdepth=0.02) * 0.4, V.T_DROOP, 0.45)
    place(mix, quick_squeak(0.3, 800), V.T_DROOP + 0.05, 0.35)
    # --- Chip steps forward ---
    place(mix, E.gib(1, 70, spread=1, syl=0.2, bright=0.4), V.T_STEP[0] + 0.1, 0.5)          # ahem
    place(mix, boing(), V.T_STEP[1] - 0.05, 0.4)
    heroic(V.T_PUFF, mix, 0.18)
    place(mix, E.gib(1, 76, spread=1, syl=0.18, bright=0.4), V.T_SELF[0] + 0.1, 0.6)         # me!
    place(mix, sweep(midi(72), midi(84), 0.3) * 0.4, V.T_UPPT[0], 0.35)
    place(mix, gasp(), V.T_GASP, 0.9); place(mix, gasp(), V.T_GASP + 0.06, 0.6)
    place(mix, E.gib(2, 60, spread=2, syl=0.14, bright=0.4), V.T_NO[0], 0.5)                  # nuh-uh
    for k in range(2):
        place(mix, boing(), V.T_NOD[0] + 0.2 + 0.4 * k, 0.3)
    place(mix, E.gib(2, 72, spread=1, syl=0.15, bright=0.4), V.T_NOD[0], 0.5)                 # mm-hm
    place(mix, E.gib(1, 48, spread=2, syl=0.35, bright=0.5), V.T_SALUTE, 0.6)                 # HYAAA
    place(mix, E.fanfare(), V.T_SALUTE + 0.1, 0.3)
    # --- goodbye ---
    sad_violin(V.SHOT_BYE + 0.2, mix)
    tender(V.SHOT_BYE + 2.0, V.T_TIE[1], mix, 0.12)
    for k in range(5):
        place(mix, drip(), V.T_HUG[0] + 0.7 + 0.3 * k, 0.5)
    for k in range(5):
        place(mix, mop(0.22), V.T_MOP[0] + 0.25 * k, 0.6)
    place(mix, sweep(midi(79), midi(84), 0.25) * 0.4, V.T_TIE[0] + 0.5, 0.3)
    place(mix, plink(midi(88)), V.T_TIE[0] + 0.55, 0.5)
    place(mix, sniff(0.55), V.T_SNIFF, 0.8)
    # --- the flight ---
    flaps(mix, V.T_SQ_OFF[0], V.T_GONE[1], rate=0.09, gain=0.3)
    place(mix, quick_squeak(0.2, 1200), V.T_SQ_OFF[0], 0.6)
    place(mix, peep(), V.T_UNDER[0] + 0.1, 0.6)
    place(mix, E.gib(1, 74, spread=1, syl=0.12, bright=0.4), V.T_HUP[0], 0.5)                 # hup
    place(mix, sweep(midi(60), midi(72), V.T_RISE[1] - V.T_RISE[0], vib=6, vdepth=0.03) * 0.25, V.T_RISE[0], 0.4)
    place(mix, E.gib(2, 72, spread=1, syl=0.22, bright=0.4), V.T_WAVE[0] + 0.1, 0.55)         # bye bye
    place(mix, whoosh(0.5), V.T_GONE[0], 0.5)
    place(mix, whoosh(0.9), V.T_GONE[0] + 0.2, 0.3)
    place(mix, shimmer(0.8), V.T_GONE[0] + 0.25, 0.3)
    # --- the long pause (near silence), then tik tik ---
    for t0 in V.TIKS2:
        place(mix, tik(), t0, 1.0)
    place(mix, shimmer(1.0), V.TIKS2[1] + 0.1, 0.35)
    place(mix, peep(), V.TIKS2[1] + 0.3, 0.5)
    place(mix, violin_tremolo(V.DUNS[0] - V.TIKS2[1], 62), V.TIKS2[1] + 0.1, 0.2)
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
