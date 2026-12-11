"""Sound for FRIDGE KINGDOM Ep33 "The Hand Meets the King" (variant A: title card first)."""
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
from ep10_audio import sigh, cork_pop
from ep14_audio import crackle
from ep15_audio import chatter, sniff
from ep17_audio import tick
from ep19_audio import shatter
from ep22_audio import quick_squeak, crack
from ep30_audio import tender
from ep31_audio import drip, sad_tune
from audio import SR, midi, place, plink, pluck, whoosh, thud, pop, boing, bonk, marimba, tarr, sweep, sting
import ep33 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(33)


def creak(d=0.5):
    t = tarr(d)
    f = 90 + 40 * np.sin(2 * np.pi * 3 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sign(np.sin(ph)) * 0.4 + np.sin(ph * 3) * 0.3
    return s * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.1) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))


def wheee(d=1.2, f0=700, f1=1500):
    t = tarr(d)
    f = f0 + (f1 - f0) * np.sin(np.pi * t / d * 0.5)
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.04 * np.sin(2 * np.pi * 7 * t))) / SR
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.2) * 0.35


def harp_up(start, mix, gain=0.3):
    for k, m in enumerate((72, 76, 79, 84, 88)):
        place(mix, pluck(midi(m), 0.5, 0.7), start + 0.07 * k, gain)


def build(path):
    mix = np.zeros(N)
    # --- title ---
    place(mix, E.fanfare(), 0.05, 0.45)
    place(mix, chatter(1.6), 0.3, 0.25)
    # --- the grab and the pull ---
    place(mix, violin_tremolo(V.T_POP - V.T_TITLE, 55), V.T_TITLE, 0.3)
    place(mix, thud(), V.T_GRIP[0] + 0.15, 0.5)
    place(mix, E.gib(1, 40, spread=1, syl=0.3, bright=0.2), V.T_GRIP[0] + 0.1, 0.6)        # the King: !
    place(mix, E.gib(1, 74, spread=1, syl=0.12, bright=0.4), V.T_CHIP[0], 0.45)            # Chip: eep!
    place(mix, boing(), V.T_GRAN[0], 0.5)
    place(mix, thud(), V.T_GRAN[1], 0.3)
    for k in range(8):
        place(mix, drip(), V.T_TITLE + 0.3 + 0.28 * k, 0.4)
    place(mix, E.gib(1, 36, spread=1, syl=0.45, bright=0.2), V.T_TUG1[0], 0.7)             # HNNG
    place(mix, creak(0.45), V.T_TUG1[0], 0.35)
    place(mix, E.gib(1, 34, spread=1, syl=0.7, bright=0.2), V.T_TUG2[0], 0.8)              # HNNNNNG
    place(mix, creak(0.7), V.T_TUG2[0] + 0.1, 0.45)
    place(mix, sweep(midi(43), midi(55), 0.8, vib=14, vdepth=0.05) * 0.4, V.T_TUG2[0], 0.5)
    place(mix, cork_pop(), V.T_POP, 1.0); place(mix, pop(), V.T_POP, 0.6)
    place(mix, whoosh(0.6), V.T_POP, 0.6)
    place(mix, shatter(), V.T_POP + 0.05, 0.5)
    place(mix, E.gib(2, 40, spread=3, syl=0.25, bright=0.3), V.T_POP + 0.15, 0.6)          # waaah
    place(mix, quick_squeak(0.25, 1100), V.T_SQFLY[0] + 0.3, 0.8)
    place(mix, boing(), V.T_SQFLY[1], 0.6)
    place(mix, whoosh(0.8), V.T_OUT[0] + 0.2, 0.4)
    place(mix, gasp(), V.T_GASP_A, 0.9); place(mix, gasp(), V.T_GASP_A + 0.07, 0.6)
    # --- outside: held up to the light ---
    place(mix, E.choir(2.2), V.SHOT_B, 0.6)
    place(mix, shimmer(1.5), V.SHOT_B + 0.2, 0.35)
    place(mix, chatter(V.T_LIFT[0] - V.SHOT_B - 0.6), V.SHOT_B + 0.6, 0.35)               # teeth chattering
    for k in range(10):
        place(mix, drip(), V.SHOT_B + 0.5 + 0.45 * k + 0.1 * rng.random(), 0.35)
    for k in range(4):
        place(mix, marimba(midi(60 + (k % 2) * 3), 0.3), V.T_TURN[0] + 0.45 * k, 0.25)
    place(mix, E.gib(1, 44, spread=2, syl=0.25, bright=0.2), V.T_TURN[0] + 0.4, 0.4)       # brrr
    place(mix, sweep(midi(50), midi(38), 0.35) * 0.6, V.T_GULP, 0.6)                       # gulp
    place(mix, drone(V.SHOT_C - V.T_LIFT[0]), V.T_LIFT[0], 0.5)
    place(mix, violin_tremolo(V.SHOT_C - V.T_LIFT[0], 60), V.T_LIFT[0], 0.3)
    place(mix, sting(), V.T_LIFT[0] + 0.15, 0.4)
    place(mix, E.gib(3, 46, spread=2, syl=0.25, bright=0.2), V.T_LIFT[0] + 1.0, 0.5)       # nooo
    # --- the Duck squeaks ---
    place(mix, quick_squeak(0.4, 900), V.T_SQUEAK, 1.0)
    place(mix, sting(), V.T_SQUEAK + 0.2, 0.35)
    # --- the Hand stops ---
    place(mix, thud(), V.SHOT_D, 0.5)
    place(mix, marimba(midi(71), 0.4), V.T_STOP_Q, 0.4)
    place(mix, whoosh(0.5), V.T_LOWER[0], 0.3)
    place(mix, whoosh(0.5), V.SHOT_D2, 0.35)
    place(mix, tick(), V.T_TILT[0] + 0.1, 0.6); place(mix, tick(), V.T_TILT[1] + 0.1, 0.6)
    place(mix, marimba(midi(74), 0.4), V.T_TILT[1], 0.35)
    place(mix, quick_squeak(0.22, 1150), V.T_SEE + 0.1, 0.7)                                # squeak?
    place(mix, sniff(0.55), V.T_SEE + 0.5, 0.7)
    sad_tune(V.T_SEE, V.T_HEART, mix, 0.12)
    harp_up(V.T_HEART, mix, 0.35)
    place(mix, shimmer(0.8), V.T_HEART, 0.35)
    place(mix, whoosh(0.5), V.T_UP[0], 0.4)
    # --- the freezer ---
    place(mix, whoosh(0.7), V.SHOT_E, 0.3)
    place(mix, whoosh(1.2), V.T_FOPEN[0], 0.6)
    place(mix, shimmer(1.0), V.T_FOPEN[0] + 0.2, 0.3)
    place(mix, thud(), V.T_LET, 0.3)
    place(mix, sigh(38), V.T_AHH, 0.9)                                                       # ahhh
    place(mix, crackle(0.6), V.T_AHH, 0.3)
    place(mix, whoosh(0.4), V.T_E_DOWN[0], 0.3)
    place(mix, whoosh(0.4), V.T_E_REACH[0], 0.3)
    place(mix, quick_squeak(0.2, 1200), V.T_PINCH, 0.8)
    place(mix, quick_squeak(0.18, 1250), V.T_PINCH + 0.35, 0.5)
    place(mix, whoosh(0.3), V.T_DROP, 0.3)
    place(mix, plink(midi(84)), V.T_PLINK, 0.8); place(mix, boing(), V.T_PLINK, 0.35)
    place(mix, thud(), V.T_FCLOSE[1], 1.0)
    place(mix, thud(), V.T_MCLOSE[1], 0.7)
    # --- inside the freezer ---
    tender(V.SHOT_F + 0.1, V.T_FROZE[0], mix, 0.2)
    place(mix, E.gib(2, 43, spread=2, syl=0.2, bright=0.3), V.T_HOHO, 0.7)                 # ho ho!
    place(mix, quick_squeak(0.2, 1150), V.T_HOP_IN[0], 0.7)
    place(mix, boing(), V.T_HOP_IN[0], 0.3)
    place(mix, shimmer(0.6), V.T_HOP_IN[1], 0.3)
    place(mix, crackle(0.5), V.T_FROZE[0], 0.8)
    place(mix, plink(midi(91)), V.T_FROZE[1], 0.4)
    place(mix, E.gib(2, 44, spread=1, syl=0.18, bright=0.2), V.T_OOPS, 0.6)                # oops
    place(mix, sweep(midi(55), midi(48), 0.6, vib=5, vdepth=0.02) * 0.4, V.T_OOPS + 0.1, 0.4)
    place(mix, thud(), V.T_SET[1], 0.3)
    for k in range(3):
        place(mix, thud(), V.T_WALK[0] + 0.23 * k, 0.2)
    sad_tune(V.T_WALK[0], V.CRACKS[0], mix, 0.18)
    place(mix, E.gib(2, 47, spread=1, syl=0.3, bright=0.2), V.T_WAVE[0] + 0.2, 0.45)       # bye bye
    place(mix, sniff(0.55), V.T_SNIFF, 0.8)
    for c0 in V.CRACKS:
        place(mix, crack(), c0, 0.9)
    place(mix, shatter(), V.T_SMASH, 1.0)
    place(mix, quick_squeak(0.2, 1200), V.T_SMASH + 0.15, 0.8)
    place(mix, bonk(), V.T_BONK, 0.9)
    place(mix, wheee(1.3, 800, 1600), V.T_BONK + 0.05, 0.6)
    place(mix, E.gib(1, 40, spread=1, syl=0.3, bright=0.3), V.T_LOOKDN + 0.05, 0.6)        # ?!
    # --- the fridge: Squeak comes flying out of the vent ---
    place(mix, whoosh(1.0), V.SHOT_G, 0.5)
    place(mix, wheee(1.8, 1500, 900), V.T_FALL[0], 0.6)
    place(mix, peep(), V.T_FALL[0] + 0.5, 0.6); place(mix, peep(), V.T_FALL[0] + 0.75, 0.5)
    place(mix, violin_tremolo(V.DUNS[0] - V.T_FALL[0], 62), V.T_FALL[0], 0.25)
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
