"""Sound for FRIDGE KINGDOM Ep37 "Sudsy" (variant A: title card first)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep4_audio import trombone
from ep5_audio import violin_tremolo
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep30_audio import rustle
from ep36_audio import scrub, rubber_squeak, squelch, giggle, bubble_pops
from audio import SR, midi, place, plink, whoosh, thud, pop, boing, sweep, sting, ding, tarr, lowpass
import ep37 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(37)


def ping():
    out = plink(midi(96)) * 0.6
    place(out, plink(midi(103)) * 0.4, 0.04, 1.0)
    return out


def zoom():
    t = tarr(0.5)
    f = 300 + 1500 * (t / 0.5)
    ph = 2 * np.pi * np.cumsum(f) / SR
    n = lowpass(rng.standard_normal(len(t)), 0.4)
    return (np.sin(ph) * 0.2 + n * 0.7) * np.sin(np.pi * t / 0.5)


def whump():
    return thud() * 0.9 + lowpass(rng.standard_normal(int(SR * 0.3)), 0.05) * np.exp(-np.arange(int(SR * 0.3)) / SR * 12) * 1.5


def scrubs(mix, a, b, gain=0.6, rate=0.18):
    at = a
    while at < b:
        place(mix, scrub(), at, gain)
        at += rate


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # title card: bubbly fanfare
    place(mix, E.fanfare(), 0.1, 0.5)
    bubble_pops(0.3, 1.9, mix, rate=0.15, gain=0.2)
    scrubs(mix, 1.2, 1.6, 0.5)
    # cleaning-day bouncy tune under the spree
    mix += E.bouncy(V.SHOT_C, V.SHOT_E2, base=62, gain=0.18)
    mix += E.bouncy(V.SHOT_F, V.SHOT_G, base=60, gain=0.14)
    # --- the glove sets Sudsy down ---
    place(mix, rubber_squeak(0.25, 900), 2.1, 0.5)
    place(mix, squelch(), V.T_LAND, 1.0)
    place(mix, gasp(), V.T_LAND + 0.1, 0.5)
    for k in range(2):
        place(mix, boing(), V.T_BOUNCE[0] + 0.3 * k, 0.4)
    place(mix, giggle(84), V.T_HI[0], 0.8)
    bubble_pops(V.T_LAND, V.T_ZOOM, mix, rate=0.2, gain=0.18)
    place(mix, zoom(), V.T_ZOOM, 0.9)
    for k in range(5):
        place(mix, E.gib(1, 66 + 3 * k, spread=3, syl=0.07, bright=0.6), V.T_ZOOM + 0.05 * k, 0.25)
    place(mix, plink(midi(84)), V.T_BLINK[0] + 0.1, 0.3)
    place(mix, plink(midi(84)), V.T_BLINK[0] + 0.35, 0.3)
    place(mix, sweep(midi(72), midi(79), 0.3, vib=4, vdepth=0.02) * 0.4, V.T_BLINK[0] + 0.2, 0.5)
    # the jar: chattering teeth / trembling
    for k in range(8):
        place(mix, E.gib(1, 70, spread=1, syl=0.05, bright=0.8), V.SHOT_B + 0.15 * k, 0.12)
    # --- the spree ---
    place(mix, boing(), V.C_HOP1[0], 0.3)
    scrubs(mix, *V.C_SCR1)
    place(mix, boing(), V.C_HOP2[0], 0.4)
    scrubs(mix, *V.C_SCR2)
    for at in (7.55, 7.85, 8.45, 8.75):
        place(mix, ping(), at, 0.5)
    place(mix, boing(), V.C_JUMP[0], 0.8)
    scrubs(mix, *V.C_RIDE, rate=0.2)
    for k in range(5):
        place(mix, ping(), V.C_RIDE[0] + 0.3 + 0.27 * k, 0.4)
    place(mix, giggle(86), V.C_SLIDE[0], 0.6)
    place(mix, whoosh(1.0), V.C_SLIDE[0], 0.4)
    for k in range(5):
        place(mix, ping(), V.C_SLIDE[0] + 0.15 + 0.2 * k, 0.35)
    place(mix, ping(), V.C_SKID[0], 0.5)
    # --- Dill stands still ---
    place(mix, E.gib(1, 50, spread=1, syl=0.18, bright=0.4), V.T_POSE, 0.6)            # hmph
    place(mix, sting(), V.T_NOTICE, 0.35)
    place(mix, boing(), V.D_HOP[0], 0.5)
    scrubs(mix, *V.D_SCRUB, gain=0.8, rate=0.14)
    bubble_pops(V.D_SCRUB[0], V.D_SCRUB[1], mix, rate=0.16, gain=0.2)
    place(mix, E.gib(3, 58, spread=6, syl=0.07, bright=0.5), V.D_SCRUB[0] + 0.4, 0.4)
    place(mix, rubber_squeak(0.35, 1400), V.T_SHINE, 0.8)
    place(mix, shimmer(0.8), V.T_SHINE, 0.4)
    place(mix, pop(), V.T_POP, 0.6)
    place(mix, plink(midi(91)), V.T_CLINK, 0.7)
    place(mix, plink(midi(86)), V.T_CLINK + 0.12, 0.4)
    place(mix, rubber_squeak(0.2, 1300), 18.1, 0.4)
    # --- the treaty ---
    place(mix, sweep(midi(76), midi(83), 0.4, vib=5, vdepth=0.02) * 0.5, V.T_OOH, 0.6)
    place(mix, boing(), V.E_JUMP[0], 0.7)
    at = V.E_SCRUB[0]
    k = 0
    while at < V.E_SCRUB[1]:
        place(mix, rubber_squeak(0.18, 1100 + 120 * (k % 3)), at, 0.45)
        at += 0.28; k += 1
    scrubs(mix, *V.E_SCRUB, gain=0.4, rate=0.2)
    place(mix, whoosh(0.5), V.E_DROP[0], 0.3)
    place(mix, squelch(), V.E_DROP[1], 0.5)
    trombone(V.T_TROMBONE, mix)
    place(mix, E.gib(1, 48, spread=1, syl=0.3, bright=0.3), V.T_TROMBONE + 0.6, 0.3)
    # --- the bag ---
    place(mix, whoosh(0.4), V.T_BAG[0], 0.4)
    place(mix, whump(), V.T_BAG[1], 1.0)
    place(mix, rustle(0.6), V.T_BAG[1], 0.8)
    for b, g in ((V.G1, 0.7), (V.G2, 0.7)):
        place(mix, whoosh(0.5), b[0], 0.25)
        place(mix, rubber_squeak(0.2, 850), b[1], 0.5)
        place(mix, rustle(0.5), b[3] + 0.3, g)
    place(mix, plink(midi(79)), V.G2[3] + 0.35, 0.4)
    place(mix, whoosh(0.5), V.SHOT_F2, 0.25)
    place(mix, whump(), V.T_WHUMP3, 0.9)
    place(mix, rustle(0.5), V.T_WHUMP3, 0.7)
    place(mix, E.squeak(0.2), V.SHOT_F3 + 0.15, 0.25)
    place(mix, sweep(midi(64), midi(70), 0.35, vib=3, vdepth=0.02) * 0.4, V.SHOT_F3 + 0.45, 0.5)   # ...?
    # --- to the edge, into the drawer ---
    place(mix, boing(), V.G_HOP[0], 0.5)
    place(mix, ding(), V.T_WIDE, 0.4)
    place(mix, sweep(midi(84), midi(60), 0.6, vib=2, vdepth=0.01) * 0.5, V.T_WHIP[0], 0.6)
    place(mix, whoosh(0.6), V.T_WHIP[0], 0.6)
    place(mix, squelch(), V.H_DROP[1], 1.0)
    place(mix, violin_tremolo(V.DUNS[0] - V.T_OOOH, 62), V.T_OOOH, 0.22)
    place(mix, sweep(midi(74), midi(86), 0.8, vib=6, vdepth=0.03) * 0.5, V.T_OOOH, 0.6)
    place(mix, shimmer(0.8), V.T_OOOH, 0.35)
    place(mix, gasp(), V.SHOT_I + 0.12, 1.1)
    place(mix, sting(), V.SHOT_I + 0.15, 0.5)
    place(mix, giggle(84), V.J_SCOOT[0] + 0.1, 0.8)
    bubble_pops(V.SHOT_H, V.END_T - 0.3, mix, rate=0.3, gain=0.15)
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
