"""Sound for FRIDGE KINGDOM Ep25 "The Duck in the Dark" (variant A: title card + fanfare)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
import ep1_audio as E
import ep5_audio as A5
import ep6_audio as A6
from ep4_audio import chord
from ep5_audio import violin_tremolo, drone, click, cricket_chirp
from ep6_audio import shhhk, wind, sad_violin
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep10_audio import sigh, icy, squish
from ep11_audio import harp, ooh, scratch
from ep13_audio import creak
from ep16_audio import slide_whistle
from ep18_audio import minor_choir
from ep22_audio import quick_squeak, crack
from ep24_audio import tinkle
from audio import SR, tarr, midi, place, plink, pluck, marimba, sweep, whoosh, thud, pop, ding, sting, boing, lowpass
import ep25 as V

DUR = V.DUR
N = int(SR * DUR)
for m in (E, A5, A6):
    m.N = N
rng = np.random.default_rng(2525)


def psst():
    t = tarr(0.32)
    n = rng.standard_normal(len(t)); n = n - lowpass(n, 0.5)
    return n * np.minimum(1, t / 0.02) * np.exp(-t * 7) * 0.5


def music_box(start, end, mix, gain=0.3):
    """Wind-up waltz for the old memory, with a sneaky pizzicato bass."""
    mel = [76, 0, 79, 83, 0, 81, 79, 0, 76, 74, 0, 71, 72, 0, 76, 79, 0, 78, 76, 0, 71, 69, 0, 0]
    bass = [52, 45, 47, 52]
    at, i = start, 0
    while at < end:
        m = mel[i % len(mel)]
        if m:
            place(mix, plink(midi(m)), at, gain)
        if i % 3 == 0:
            place(mix, pluck(midi(bass[(i // 6) % 4]), 0.3, 0.3), at, gain * 0.9)
        else:
            place(mix, pluck(midi(bass[(i // 6) % 4] + 12 + 3 * (i % 3 == 2)), 0.15, 0.3), at, gain * 0.35)
        at += 0.2; i += 1


def projector(d):
    """Soft film-projector flutter."""
    t = tarr(d)
    n = lowpass(rng.standard_normal(len(t)), 0.3)
    return n * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 11 * t))) * 0.12 * np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.3)


def giggles(mix, t0, t1, gain=0.5):
    k = 0
    while t0 < t1:
        place(mix, quick_squeak(0.14, 1000 + 120 * (k % 3)), t0, gain); t0 += 0.31; k += 1


def build(path):
    mix = np.zeros(N)
    place(mix, E.fanfare(), 0.1, 1.0)
    for k in range(4):
        place(mix, quick_squeak(0.1, 1100), 0.15 + 0.5 * k, 0.3)
    # shelf: uneasy hush, psst, everyone dives in
    place(mix, violin_tremolo(0.8, 60), 2.0, 0.45)
    place(mix, pop(), V.T_PSST, 0.6); place(mix, psst(), V.T_PSST + 0.12, 0.9); place(mix, psst(), V.T_PSST + 0.5, 0.7)
    place(mix, E.gib(2, 68, spread=4, syl=0.1), V.T_LOOKDOWN, 0.35)
    for k in range(3):
        place(mix, quick_squeak(0.12, 1150), V.T_LOOKDOWN + 0.2 + 0.35 * k, 0.35)
        place(mix, whoosh(0.3), V.WAVE[0] + 0.45 * k, 0.25)
    place(mix, E.gib(3, 64, spread=2, syl=0.12, bright=0.1), V.WAVE[0] + 0.4, 0.35)
    place(mix, slide_whistle(500, 1700, 0.6) * 0.5, V.T_SQGO, 0.5)
    place(mix, quick_squeak(0.5, 1200), V.T_SQGO, 0.5)
    for t0, g in ((V.T_SQIN, 0.8), (V.T_DIIN, 0.9), (V.T_CRIN, 0.8)):
        place(mix, shhhk(), t0, g); place(mix, thud(), t0 + 0.05, 0.4)
    place(mix, E.gib(4, 56, spread=4, syl=0.08, bright=0.8), V.T_DIGO, 0.4)
    place(mix, sweep(900, 400, 0.6, vib=14, vdepth=0.06) * 0.5, V.T_CRGO, 0.45)
    # drawer: land, curtain, the Duck is already there
    mix += wind(V.T_CUT, 9.5) * 0.4
    place(mix, boing(), V.LANDS[0], 0.5); place(mix, quick_squeak(0.15, 1000), V.LANDS[0], 0.4)
    place(mix, thud(), V.LANDS[1], 0.9); place(mix, thud(), V.LANDS[2], 0.6)
    place(mix, peep(), V.LANDS[2] + 0.25, 0.5)
    at = V.T_WALK
    while at < V.T_PULL:
        place(mix, plink(midi(74 + int(at * 7) % 6)), at, 0.18); at += 0.22
    place(mix, whoosh(1.1), V.T_PULL, 0.5)
    place(mix, sweep(220, 520, 1.1, vdepth=0) * 0.25, V.T_PULL, 0.4)
    place(mix, E.squeak(0.25), V.T_OPEN, 0.3)
    place(mix, sting() * 0.6, V.T_SEEDUCK, 0.5)
    place(mix, E.gib(3, 60, spread=6, syl=0.08, bright=0.8), V.T_SEEDUCK + 0.1, 0.45)
    harp(V.HL[0] - 0.2, mix)
    place(mix, ooh(1.7), V.HL[0] + 0.1, 0.9)
    place(mix, chord([60, 64, 67, 71], 3.0), V.HL[0], 0.45)
    for k, h in enumerate(V.HL):
        place(mix, ding(), h, 0.3); place(mix, marimba(midi(84 + 3 * k), 0.6), h + 0.1, 0.3)
    # into the memory
    harp(V.T_FB - 0.45, mix, notes=(88, 86, 83, 81, 79, 76, 74, 71, 69, 67, 64), step=0.07, gain=0.3)
    place(mix, projector(V.T_BACK - V.T_FB), V.T_FB, 1.0)
    music_box(V.T_FB + 0.4, V.F_SEE - 0.1, mix, 0.3)
    place(mix, creak(0.5), V.F_POP, 0.7)
    for t0 in V.F_LOOKS:
        place(mix, E.gib(1, 76, spread=1, syl=0.08), t0, 0.3)
    place(mix, sweep(1500, 600, 0.4, vdepth=0) * 0.4, V.F_DROP, 0.5)
    place(mix, boing(), V.F_LAND, 0.35); place(mix, quick_squeak(0.1, 1300), V.F_WINK, 0.4); place(mix, ding(), V.F_WINK + 0.05, 0.3)
    for k, b in enumerate(V.BLINKS):
        place(mix, click(), b, 1.0); place(mix, click(), b + V.BLINK_D - 0.03, 0.9)
        for j in range(3):
            place(mix, marimba(midi(72 + 2 * j + k), 0.12), b + 0.04 + 0.07 * j, 0.4)      # tiptoe-tiptoe
        place(mix, pop(), b + V.BLINK_D, 0.35)
    place(mix, E.gib(1, 70, spread=3, syl=0.14), V.BLINKS[0] + 0.6, 0.4)
    place(mix, E.gib(2, 73, spread=4, syl=0.1), V.BLINKS[1] + 0.4, 0.4)
    place(mix, sting(), V.F_SEE, 0.6)
    place(mix, E.gib(4, 60, spread=7, syl=0.07, bright=0.8), V.F_SEE + 0.1, 0.45)
    place(mix, quick_squeak(0.15, 1200), V.F_WAVE, 0.4); place(mix, quick_squeak(0.15, 1350), V.F_WAVE + 0.25, 0.4)
    place(mix, slide_whistle(600, 2200, 0.45) * 0.5, V.F_ZIP, 0.55)
    harp(V.T_BACK - 0.35, mix, notes=(64, 67, 71, 74, 76, 79, 83, 86), step=0.06, gain=0.28)
    # the penny drops
    place(mix, marimba(midi(60), 0.5), V.T_LOOK1, 0.5)
    place(mix, whoosh(0.3), V.T_LOOK2, 0.35); place(mix, marimba(midi(64), 0.5), V.T_LOOK2 + 0.2, 0.5)
    place(mix, whoosh(0.3), V.T_LOOK3, 0.35); place(mix, marimba(midi(67), 0.5), V.T_LOOK3 + 0.1, 0.5)
    place(mix, quick_squeak(0.15, 1200), V.T_LOOK3 + 0.25, 0.5)
    place(mix, gasp(), V.T_GASP, 1.0); place(mix, sting() * 0.7, V.T_GASP, 0.6)
    place(mix, sweep(900, 250, 0.5, vdepth=0) * 0.5, V.T_FAINT, 0.5)
    place(mix, thud(), V.T_FLAT, 1.1); place(mix, squish(0.25), V.T_FLAT, 0.5)
    place(mix, E.gib(1, 80, spread=1, syl=0.18, bright=0.05), V.T_FLAT + 0.28, 0.4)
    place(mix, pop(), V.T_PPOP, 0.8); place(mix, peep(), V.T_PPOP + 0.12, 0.7)
    # acting it out
    mix += E.bouncy(V.T_CLIMB, V.T_SQLAND, base=64, gain=0.2)
    place(mix, quick_squeak(0.3, 1100), V.T_CLIMB, 0.5); place(mix, whoosh(0.5), V.T_CLIMB, 0.35)
    place(mix, slide_whistle(1900, 500, 0.8) * 0.5, V.T_SLIDE, 0.6)
    place(mix, quick_squeak(0.7, 1250), V.T_SLIDE + 0.1, 0.5)
    place(mix, boing(), V.T_SLEND, 0.5); place(mix, thud() * 0.6, V.T_SQLAND, 0.7)
    place(mix, cricket_chirp(), V.T_STILL + 0.2, 0.4)
    place(mix, E.squeak(0.2), V.T_GAZE, 0.28)                         # the Duck's eyes slide
    giggles(mix, V.T_GIGGLE, V.T_WTO, 0.45)
    mix += E.bouncy(V.T_GIGGLE, V.T_SIGH - 0.1, base=67, gain=0.18)
    place(mix, whoosh(0.4), V.T_PGO, 0.3)
    place(mix, slide_whistle(2400, 800, 0.7) * 0.4, V.T_PTOP, 0.5)
    for k in range(4):
        place(mix, peep(), V.T_PTOP + 0.22 * k, 0.45)
    place(mix, pop(), V.T_PLAND, 0.7); place(mix, E.squeak(0.15), V.T_PLAND + 0.02, 0.3)
    # the newest drawing
    place(mix, sigh(52), V.T_SIGH, 0.9)
    for k in range(3):
        place(mix, quick_squeak(0.1, 1050), V.T_WTO + 0.15 + 0.43 * k, 0.35)
    for k in range(4):
        place(mix, scratch(0.14), V.T_RIP + 0.08 * k, 0.9)
    place(mix, whoosh(0.6), V.T_RIP, 0.45)
    place(mix, minor_choir(2.6), V.T_SEEK, 0.55)
    tmp = np.zeros(N); sad_violin(V.T_SEEK, tmp); tmp[int((V.T_TINK) * SR):] = 0; mix += tmp * 0.6
    place(mix, quick_squeak(0.35, 620), V.T_QUIET + 0.1, 0.45)
    place(mix, sweep(2200, 900, V.T_TINK - V.T_TEAR, vdepth=0) * 0.2, V.T_TEAR, 0.5)
    place(mix, tinkle(), V.T_TINK, 1.0); place(mix, crack(), V.T_TINK, 0.7); place(mix, shimmer(0.8), V.T_TINK, 0.5)
    place(mix, gasp(), V.T_TINK + 0.15, 0.5)
    tmp = np.zeros(N); place(tmp, icy(1.6), V.T_TINK, 0.5); mix += tmp
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    mix += E.hum() * 0.2
    out = np.tanh(mix * 1.1)
    out = out / np.max(np.abs(out)) * 0.82
    tt = np.arange(N) / SR
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


if __name__ == "__main__":
    build(sys.argv[1])
