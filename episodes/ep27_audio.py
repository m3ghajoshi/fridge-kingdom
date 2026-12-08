"""Sound for FRIDGE KINGDOM Ep27 "The Big Chill" (variant A: title card first)."""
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
from ep11_audio import harp
from ep12_audio import flaps
from ep13_audio import creak, tinkle
from ep14_audio import crackle
from ep15_audio import chatter
from ep16_audio import waltz, slide_whistle, skate
from ep18_audio import minor_choir, wind, scream
from ep19_audio import shatter, warm_breath
from ep20_audio import skid
from ep21_audio import cheerful, wobble
from ep22_audio import quick_squeak, muffled, crack
from ep24_audio import tick
from audio import SR, midi, place, plink, pluck, sweep, whoosh, thud, pop, ding, boing, bonk, marimba, tarr
import ep27 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N


def tonk_ice():
    """A pickle landing on jello that no longer bounces: hard, glassy, flat."""
    t = tarr(0.35)
    s = np.sin(2 * np.pi * 620 * t) * np.exp(-t * 22) + 0.5 * np.sin(2 * np.pi * 1730 * t) * np.exp(-t * 16)
    return s + 0.8 * np.sin(2 * np.pi * 150 * t) * np.exp(-t * 18)


def groan(d):
    """Huge, slow ice under strain."""
    t = tarr(d)
    f = 52 + 16 * np.sin(2 * np.pi * 0.9 * t) + 5 * np.sin(2 * np.pi * 7 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.35 * np.sin(3.02 * ph)) * np.sin(np.pi * t / d) ** 0.5 * 0.6


def build(path):
    mix = np.zeros(N)
    place(mix, E.fanfare(), 0.1, 1.0)
    place(mix, shimmer(1.2), 0.8, 0.4)
    for k in range(4):
        place(mix, skate(0.35), 0.15 + 0.45 * k, 0.4)
    place(mix, wind(V.T_LINE - 2), 2.0, 0.4)
    place(mix, wind(V.END_T - V.T_DUCKM), V.T_DUCKM, 0.45)
    # everything freezes
    place(mix, chatter(0.9), 2.1, 0.7)
    place(mix, E.gib(3, 58, spread=3, syl=0.1, bright=0.3), 2.2, 0.35)
    place(mix, crackle(4.6), 2.95, 0.7)
    place(mix, violin_tremolo(1.8, 57), 3.0, 0.35); place(mix, violin_tremolo(1.6, 60), 4.8, 0.35)
    for k in range(9):
        place(mix, plink(midi(72 + 2 * k)), V.T_BEARD[0] + 0.1 * k, 0.3)
    place(mix, crack(), V.T_DUCK[0], 0.7); place(mix, tonk_ice(), V.T_DUCK[0] + 0.1, 0.6); place(mix, ding(), V.T_DUCK[1] + 0.15, 0.4)
    for at, m in ((5.15, 50), (5.5, 62)):
        place(mix, boing(), at, 0.35); place(mix, E.gib(1, m, spread=2, syl=0.15), at, 0.4)
    place(mix, boing(), 5.8, 0.3); place(mix, quick_squeak(0.25, 1250), 5.82, 0.5)
    place(mix, wobble(0.9), V.T_WOB, 0.7)
    place(mix, crack(), V.T_JFREEZE, 1.0); place(mix, tonk_ice(), V.T_JFREEZE, 0.7); place(mix, tinkle(), V.T_JFREEZE + 0.2, 0.5)
    # Dill freezes mid-shout
    place(mix, E.gib(5, 50, spread=5, syl=0.08, bright=0.7), 7.95, 0.4)
    place(mix, sweep(midi(52), midi(62), V.T_FREEZE[0] - V.T_SHOUT, vib=9, vdepth=0.05) * 0.5, V.T_SHOUT, 0.6)
    place(mix, E.gib(1, 55, spread=1, syl=0.55, bright=0.8), V.T_SHOUT, 0.8)
    place(mix, crackle(0.5), V.T_FREEZE[0], 1.1); place(mix, crack(), V.T_FREEZE[0] + 0.02, 1.0)
    place(mix, gasp(), V.T_SEE, 0.6)
    place(mix, whoosh(0.3), V.T_HUG[0], 0.4); place(mix, thud(), V.T_HUG[1], 0.4)
    place(mix, warm_breath(1.5), V.T_BREATH[0], 1.0); place(mix, peep(), V.T_BREATH[0], 0.4)
    place(mix, sweep(400, 900, 1.5, vib=8, vdepth=0.03) * 0.25, V.T_BREATH[0], 0.5)
    for k in range(3):
        place(mix, quick_squeak(0.12, 1000), 11.0 + 0.5 * k, 0.25); place(mix, crack(), V.T_CRACK + 0.14 * k, 0.5)
    place(mix, shatter(), V.T_FREE, 1.2); place(mix, crack(), V.T_FREE, 1.0)
    place(mix, chatter(1.0), V.T_FREE + 0.45, 0.8); place(mix, peep(), 13.3, 0.5)
    # the pickles: march, hop, TONK
    for k in range(6):
        place(mix, marimba(midi(48 if k % 2 == 0 else 55), 0.2), V.T_LINE + 0.1 * k, 0.45)
    place(mix, E.gib(1, 70, spread=1, syl=0.14), V.TJ[0] - 0.35, 0.5)
    for i, (a, b) in enumerate(zip(V.TJ, V.TL)):
        place(mix, slide_whistle(1300, 600, 0.38) * 0.5, a, 0.4)
        place(mix, tonk_ice(), b, 1.1); place(mix, bonk(), b, 0.45)
        place(mix, skid(0.5), b + 0.3, 0.45)
        place(mix, sweep(700 + 60 * i, 1100 + 70 * i, 1.1, vib=9, vdepth=0.12) * 0.25, b + 0.5, 0.45)
    place(mix, scream(1.0, 72), 17.3, 0.45); place(mix, scream(1.0, 67), 17.4, 0.35)
    for k in range(5):
        place(mix, skate(0.4), 16.6 + 0.3 * k, 0.45)
    # everyone rushes, everyone slips
    place(mix, E.gib(4, 54, spread=5, syl=0.08, bright=0.7), V.T_RUSH, 0.45)
    for k in range(7):
        place(mix, pluck(midi(60 + 3 * (k % 2)), 0.07, 0.5), V.T_RUSH + 0.08 * k, 0.45)
    place(mix, slide_whistle(500, 1500, 0.35) * 0.5, V.T_SLIP, 0.5)
    for k, g in enumerate((1.0, 0.9, 0.7)):
        place(mix, thud(), V.T_SLIP + 0.3 + 0.12 * k, g)
    place(mix, quick_squeak(0.35, 900), V.T_SLIP + 0.6, 0.5); flaps(mix, V.T_SLIP + 0.1, V.T_EDGE, gain=0.3)
    # the edge, and how deep it is
    place(mix, creak(0.9), V.T_EDGE, 0.5); place(mix, violin_tremolo(1.2, 63), V.T_EDGE, 0.45)
    place(mix, peep() * 0.6, V.T_EDGE + 0.1, 0.4)
    place(mix, slide_whistle(1500, 250, 0.75) * 0.5, V.T_CHUNK, 0.5); place(mix, plink(midi(91)), V.T_CHUNK + 0.75, 0.45)
    # Chip's moment
    place(mix, gasp(), V.T_CHIP, 0.4); place(mix, ding(), V.T_CHIP + 0.62, 0.8); harp(V.T_CHIP + 0.5, mix)
    waltz(V.T_SKATE, V.T_OVER - 0.05, mix, 0.4)
    k = V.T_SKATE
    while k < V.T_OVER:
        place(mix, skate(0.45), k, 0.5); k += 0.38
    for n, j in enumerate((4, 3, 2, 1)):
        place(mix, plink(midi(79 + 4 * n)), V.TC[j], 0.8); place(mix, ding(), V.TC[j], 0.4)
        place(mix, E.gib(2, 74 + n, spread=3, syl=0.08), V.TC[j] + 0.1, 0.4); place(mix, whoosh(0.35), V.TC[j], 0.3)
    # the littlest one goes over (the music stops dead)
    place(mix, gasp(), V.T_OVER + 0.02, 0.6); place(mix, scream(0.65, 79), V.T_OVER + 0.1, 0.45)
    place(mix, slide_whistle(1400, 500, 0.6) * 0.5, V.T_OVER + 0.1, 0.4); place(mix, skid(0.5), V.T_OVER + 0.25, 0.7)
    place(mix, boing(), V.T_GRAB, 0.9); place(mix, plink(midi(96)), V.T_GRAB, 0.9); place(mix, shimmer(0.8), V.T_GRAB, 0.4)
    place(mix, creak(0.8), V.T_GRAB + 0.1, 0.5)
    place(mix, slide_whistle(400, 1500, 0.5) * 0.5, V.T_HUP, 0.6); place(mix, E.gib(1, 60, spread=1, syl=0.2), V.T_HUP, 0.6)
    place(mix, pop(), V.T_ONHEAD, 0.8); place(mix, E.gib(2, 78, spread=3, syl=0.08), V.T_ONHEAD + 0.08, 0.4)
    waltz(V.T_HUP + 0.2, V.T_STOP, mix, 0.36); place(mix, skate(0.8), V.T_HOME, 0.8)
    # cheers
    def cheers(at, g):
        for k, m in enumerate((50, 57, 62, 69, 74)):
            place(mix, E.gib(2, m, spread=5, syl=0.22, bright=0.7), at + 0.05 * k, 0.35 * g)
        place(mix, peep(), at + 0.2, 0.5 * g); place(mix, quick_squeak(0.25, 1200), at + 0.35, 0.4 * g)
    cheers(V.T_STOP, 1.0); place(mix, E.crash(), V.T_STOP, 0.35)
    cheerful(V.T_STOP, V.T_HOLD - 0.1, mix, 0.24)
    # ... is he going to melt?
    for k in range(4):
        place(mix, tick(1500 if k % 2 == 0 else 1150), V.T_HOLD + 0.25 + 0.3 * k, 0.6)
    for a in (30.55, 30.8):
        place(mix, plink(midi(93)), a, 0.5)
    place(mix, ding(), V.T_DING, 1.0); place(mix, shimmer(1.2), V.T_DING, 0.6); cheers(V.T_DING + 0.1, 1.0)
    cheerful(V.T_DING + 0.1, V.T_DUCKM - 0.2, mix, 0.24)
    # the Duck, in its ice
    place(mix, creak(0.4), V.T_DUCKM + 0.2, 0.35); place(mix, muffled(0.35), V.T_DUCKM + 0.35, 1.0)
    # the vent
    place(mix, minor_choir(2.6), V.T_DUCKM + 0.6, 0.35)
    place(mix, groan(1.7), V.T_VENT, 0.6)
    for k in range(3):
        a = V.T_VENT + 0.35 + 0.4 * k
        place(mix, crack(), a, 0.8 + 0.2 * k); place(mix, thud(), a, 0.8 + 0.2 * k)
    place(mix, shatter(), V.T_BREAK, 1.5); place(mix, E.crash(), V.T_BREAK, 0.6); place(mix, thud(), V.T_BREAK, 1.4)
    for k in range(4):
        place(mix, creak(0.35), V.T_FING[0] + 0.16 * k, 0.7); place(mix, crack(), V.T_FING[0] + 0.16 * k, 0.5)
    place(mix, groan(2.6), V.T_FING[0] + 0.3, 0.7)
    for k in range(4):
        place(mix, plink(midi(60 + (k * 5) % 7)), 35.8 + 0.17 * k, 0.35)
    place(mix, chatter(0.8), V.T_BELOW, 0.6); place(mix, quick_squeak(0.35, 820), V.T_BELOW + 0.55, 0.7)
    place(mix, creak(0.4), V.T_LAST, 0.8)
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    mix += E.hum() * 0.2
    out = np.tanh(mix * 1.1)
    out = sosfiltfilt(butter(4, 11000, fs=SR, output="sos"), out)     # tames ice-crack transients (AAC overshoot)
    out = out / np.max(np.abs(out)) * 0.7
    tt = np.arange(N) / SR
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


if __name__ == "__main__":
    build(sys.argv[1])
