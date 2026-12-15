"""Sound for FRIDGE KINGDOM Ep41 "The Kitchen Floor" (variant A: title card first)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep4_audio import clonk
from ep5_audio import violin_tremolo, click
from ep6_audio import clang, march
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep13_audio import creak
from ep18_audio import scream
from ep19_audio import wonder
from ep20_audio import skid
from ep21_audio import cheerful
from ep33_audio import wheee
from ep36_audio import squelch, giggle, bubble_pops
from ep39_audio import fwump, awww
from audio import SR, midi, place, plink, whoosh, thud, boing, sweep, sting, ding, pop
import ep41 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(41)


def glug(mix, a, b, gain=0.35):
    at = a
    while at < b:
        place(mix, sweep(midi(50 + rng.integers(0, 6)), midi(43), 0.12, vib=0) * 0.5, at, gain)
        at += 0.16 + 0.05 * rng.random()


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # ---- title card ----
    place(mix, E.fanfare(), 0.2, 0.35)
    place(mix, wheee(0.9), 0.6, 0.25)
    # ---- on the sleeve; they look down; let go ----
    place(mix, whoosh(1.0), 2.0, 0.2)
    place(mix, sting(), V.T_LOOK, 0.4)
    place(mix, E.gib(1, 46, spread=1, syl=0.25, bright=0.3), V.T_LOOK + 0.35, 0.5)          # gulp
    place(mix, scream(1.1, 64), V.T_LETGO, 0.5)
    place(mix, sweep(midi(84), midi(60), 1.3, vib=4, vdepth=0.02) * 0.25, V.T_LETGO, 0.8)  # falling whistle
    place(mix, E.gib(1, 82, spread=1, syl=0.2, bright=0.6), V.FALL["ch"][0] - 0.2, 0.5)    # eep!
    # ---- landings ----
    place(mix, boing(), V.FALL["di"][1], 0.9); place(mix, thud(), V.FALL["di"][1], 0.5)
    place(mix, boing(), V.FALL["pe"][1], 0.8); place(mix, peep(), V.FALL["pe"][1] + 0.05, 0.4)
    place(mix, E.squeak(0.3), V.FALL["sq"][1], 0.5)
    place(mix, fwump(), V.T_CATCH, 0.8)
    awww(V.T_MELT + 0.1, mix, 0.8)
    place(mix, plink(midi(88)), V.T_MELT + 0.3, 0.3)
    # ---- the enormous kitchen ----
    wonder(V.PULL[0] + 0.3, mix, 0.3)
    place(mix, E.choir(1.6), V.PULL[1] - 0.8, 0.25)
    place(mix, thud(), V.SLIP_IN[1], 0.5)                                    # the slipper sets down
    place(mix, clonk(), V.T_PRESS, 0.7)
    place(mix, whoosh(0.9), V.HAND_DN[0], 0.3)
    place(mix, fwump(), V.BAG_FALL[1] - 0.05, 0.8)
    place(mix, clang(), V.T_SLAM, 1.0)
    place(mix, sting(), V.T_SLAM + 0.15, 0.25)
    place(mix, E.gib(2, 52, spread=3, syl=0.12, bright=0.5), V.T_POINT, 0.7)   # Dill: there!
    place(mix, whoosh(0.7), V.PAN[0], 0.45)
    place(mix, dun(43), V.PAN[1], 0.6)
    # ---- the march ----
    march(V.MARCH1[0], V.MARCH1[1], mix, 0.3)
    place(mix, sweep(midi(48), midi(52), 0.6) * 0.2, V.T_DTURN[0], 0.5)       # the Duck: creeeak
    place(mix, E.squeak(0.25), V.T_DTURN[1], 0.25)
    place(mix, sweep(midi(79), midi(86), 0.3) * 0.3, V.T_BOW - 0.2, 0.5)      # floor crumb: ooh!
    place(mix, plink(midi(91)), V.T_BOW + 0.1, 0.35)
    place(mix, shimmer(0.7), V.T_CMELT, 0.3)
    place(mix, E.gib(1, 48, spread=1, syl=0.22, bright=0.4), V.T_HMPH, 0.7)   # hmph!
    place(mix, plink(midi(91)), V.T_BOW2 + 0.1, 0.35)
    march(V.MARCH2[0], V.MARCH2[1], mix, 0.3)
    # ---- Sudsy ----
    place(mix, sweep(midi(76), midi(84), 0.25) * 0.4, V.T_SPOT, 0.5)
    place(mix, giggle(), V.T_GIG, 0.5)
    place(mix, boing(), V.BUMP[0], 0.4)
    place(mix, clonk(), V.TIP[1], 0.8); place(mix, thud(), V.TIP[1], 0.4)
    glug(mix, V.POUR[0], 24.6)
    place(mix, boing(), V.SUD_ON[0], 0.35)
    place(mix, wheee(1.6, 600, 1400), V.SUD_DOWN[0] - 0.2, 0.7)
    bubble_pops(V.SUD_DOWN[0], V.T_SQUELCH, mix)
    place(mix, squelch(), V.T_SQUELCH, 1.0)
    place(mix, gasp(), V.T_EEK, 0.6)
    place(mix, giggle(84), V.T_HIII, 0.6)
    for k, nm in enumerate(("di", "ch", "pe")):
        place(mix, boing(), V.HOPS[nm][0], 0.35)
        place(mix, E.gib(1, (52, 66, 72)[k], spread=1, syl=0.1, bright=0.6), V.HOPS[nm][0], 0.4)
    # ---- the ride ----
    cheerful(V.RIDE[0], V.T_SKID, mix, 0.24)
    place(mix, whoosh(1.2), V.RIDE[0], 0.3)
    place(mix, wheee(1.4), V.RIDE[0] + 0.4, 0.4)
    place(mix, sweep(midi(60), midi(84), 0.4, vib=0) * 0.35, V.SPIN[0], 0.6)
    place(mix, sweep(midi(84), midi(60), 0.4, vib=0) * 0.35, V.SPIN[0] + 0.4, 0.6)
    bubble_pops(V.RIDE[0], V.T_SKID, mix, rate=0.3, gain=0.18)
    place(mix, skid(0.7), V.T_SKID, 0.9)
    # ---- the bin ----
    for nm in ("pe", "ch", "di"):
        place(mix, pop(), V.HOPS_OFF[nm][1], 0.3)
    place(mix, violin_tremolo(V.T_CLICK - V.T_UP + 0.2, 62), V.T_UP, 0.12)
    place(mix, click(), V.T_CLICK, 1.0)
    place(mix, clonk(), V.T_CLICK + 0.02, 0.4)
    place(mix, sweep(midi(70), midi(74), 0.3) * 0.3, V.T_CLICK + 0.3, 0.4)    # ?
    place(mix, creak(1.6), V.LID2[0], 0.9)
    place(mix, violin_tremolo(V.DUNS[0] - V.LID2[0], 58), V.LID2[0], 0.18)
    place(mix, gasp(), V.LID2[0] + 0.3, 0.5)
    place(mix, shimmer(1.0), V.T_EYES, 0.3)
    place(mix, sweep(midi(43), midi(41), 1.2, vib=3, vdepth=0.02) * 0.3, V.T_EYES, 0.8)
    place(mix, plink(midi(96)), V.T_BLINK, 0.3)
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
