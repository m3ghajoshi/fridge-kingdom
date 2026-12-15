"""Sound for FRIDGE KINGDOM Ep40 "The Rescue Plan" (variant B: cold open)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo
from ep6_audio import clang, march
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep10_audio import tik
from ep11_audio import scratch
from ep13_audio import tok
from ep18_audio import footstep
from ep24_audio import big_squeak
from ep33_audio import wheee
from ep36_audio import inhale
from ep39_audio import thunk
from audio import SR, midi, place, plink, whoosh, thud, boing, sweep, sting, ding, lowpass
import ep40 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(40)


def huh(at, mix, g=1.0):
    for k, m in enumerate((55, 62, 67)):
        place(mix, sweep(midi(m), midi(m + 5), 0.35, vib=3, vdepth=0.02) * 0.3, at + 0.08 * k, g)


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # ---- cold open: CLANG! CLANG! ----
    for b in V.BANGS:
        place(mix, clang(), b, 1.0)
        place(mix, sting(), b, 0.15)
    place(mix, E.gib(2, 48, spread=3, syl=0.12, bright=0.5), 1.3, 0.55)          # Dill: rally!
    march(V.T_GATHER[0], V.T_GATHER[1] + 0.2, mix, 0.3)
    place(mix, sweep(midi(76), midi(84), 0.25) * 0.4, V.T_CHIP_IDEA, 0.5)       # Chip: !
    at = V.T_CHIP_UP[0]
    while at < V.T_CHIP_UP[1]:
        place(mix, scratch(0.06), at, 0.35); at += 0.12
    # ---- the plan ----
    mix += E.bouncy(V.T_DI_TO[0], V.T_HUH, base=55, gain=0.14)
    at = V.DRAW[0]
    while at < V.DRAW[1]:
        place(mix, sweep(midi(88 + rng.integers(0, 5)), midi(92), 0.12, vib=0) * 0.25, at, 0.6)   # squeaky sword-scratch
        at += 0.22 + 0.1 * rng.random()
    place(mix, plink(midi(84)), V.DRAW[1] + 0.05, 0.4); place(mix, plink(midi(91)), V.DRAW[1] + 0.17, 0.4)
    huh(V.T_HUH, mix, 1.0)
    place(mix, E.gib(1, 50, spread=1, syl=0.2, bright=0.4), V.T_HMPH, 0.7)
    # ---- Chip and the King's help ----
    place(mix, tik(), V.TIKS[0], 0.8); place(mix, tik(), V.TIKS[1], 0.8)
    place(mix, wheee(0.7), V.T_SLIDE[0], 0.7)
    place(mix, whoosh(0.7), V.T_SKID[0], 0.4)
    for k in range(5):
        place(mix, boing(), V.T_SKID[0] + 0.1 + 0.08 * k, 0.15)
    place(mix, plink(midi(86)), V.T_TADA, 0.5); place(mix, plink(midi(93)), V.T_TADA + 0.12, 0.5)
    place(mix, sweep(midi(70), midi(82), 0.4) * 0.4, V.T_GRAB, 0.5)               # ooh!
    place(mix, sweep(midi(60), midi(52), 0.5, vib=8, vdepth=0.05) * 0.3, V.T_HOIST[1], 0.5)
    place(mix, thud(), V.T_TOPPLE[1], 1.0)
    place(mix, E.crash(), V.T_TOPPLE[1], 0.2)
    place(mix, tik(), V.T_FIST[0], 0.5)
    place(mix, ding(), V.T_THUMB, 0.45)
    place(mix, shimmer(0.8), V.T_THUMB + 0.1, 0.35)
    # ---- Grandma's idea ----
    place(mix, tok(), V.T_TOK[0], 0.8); place(mix, tok(), V.T_TOK[0] + 0.35, 0.8)
    place(mix, ding(), V.T_BULB, 0.7)
    place(mix, shimmer(1.4), V.T_THINK[0], 0.3)
    place(mix, E.squeak(0.3), V.T_THINK[0] + 0.6, 0.35)
    place(mix, sting(), V.T_TURN, 0.3)
    place(mix, E.squeak(0.25), V.T_PROUD + 0.1, 0.4)
    # ---- line up; the big breath ----
    mix += E.bouncy(V.T_RUN[0], V.T_RUN[1] + 0.3, base=62, gain=0.16)
    place(mix, E.drumroll(V.T_SQUEAK - V.INHALE[0]), V.INHALE[0], 0.5)
    place(mix, inhale(V.T_SQUEAK - V.INHALE[0] - 0.2), V.INHALE[0], 0.9)
    place(mix, sweep(midi(55), midi(79), V.T_SQUEAK - V.INHALE[0], vib=2, vdepth=0.01) * 0.12, V.INHALE[0], 1.0)
    # ---- SQUEEEEAK ----
    place(mix, big_squeak(0.8), V.T_SQUEAK, 1.2)
    place(mix, E.crash(), V.T_SQUEAK, 0.3)
    for k, th in enumerate(V.THMPS):
        place(mix, footstep(), th, 1.3 + 0.2 * k)
        place(mix, thud(), th, 0.3)
    place(mix, violin_tremolo(V.SHOT_OUT[0] - V.THMPS[0], 62), V.THMPS[0], 0.15)
    # ---- the door; the Duck ----
    place(mix, thunk(), V.T_DOOR[0], 0.4)
    place(mix, E.choir(2.2), V.T_DOOR[0] + 0.1, 0.55)
    place(mix, E.gib(3, 60, spread=2, syl=0.08, bright=0.3), V.SHOT_OUT[0] + 0.15, 0.25)   # mmf mmf
    place(mix, sweep(midi(48), midi(52), 0.6) * 0.2, V.T_DTURN[0], 0.5)                    # creeeak
    place(mix, E.squeak(0.25), V.T_DTURN[1], 0.3)
    place(mix, E.choir(1.5), V.T_LIT, 0.35)
    # ---- the Hand and the leaps ----
    place(mix, whoosh(1.2), V.HAND_IN[0], 0.5)
    for k, nm in enumerate(("di", "pe", "sq", "ch")):
        a = V.LEAPS[nm][0]
        place(mix, E.gib(1, (52, 72, 80, 66)[k], spread=1, syl=0.1, bright=0.6), a, 0.55)
        place(mix, boing(), a, 0.35)
    place(mix, peep(), V.LEAPS["pe"][0] + 0.05, 0.4)
    place(mix, E.squeak(0.2), V.LEAPS["sq"][0], 0.4)
    place(mix, whoosh(1.5), V.RISE[0], 0.35)
    place(mix, E.fanfare(), V.LEAPS["ch"][1], 0.25)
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
