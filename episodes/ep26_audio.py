"""Sound for FRIDGE KINGDOM Ep26 "Copycats" (variant B: cold open)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
import ep1_audio as E
import ep5_audio as A5
from ep5_audio import violin_tremolo
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun
from ep10_audio import sigh, squish, cork_pop
from ep11_audio import harp
from ep12_audio import flaps
from ep13_audio import creak
from ep14_audio import crackle
from ep15_audio import chatter, squeaky
from ep16_audio import slide_whistle, skate
from ep18_audio import minor_choir, wind
from ep21_audio import splash, cheerful
from ep22_audio import quick_squeak, muffled, crack
from audio import SR, midi, place, plink, pluck, sweep, whoosh, thud, pop, ding, boing, bonk
import ep26 as V

DUR = V.DUR
N = int(SR * DUR)
for m in (E, A5):
    m.N = N


def copy_tune(mix, start, end, gain=0.24):
    """A cheeky call-and-answer: a pluck phrase, then the same phrase on plinks, an octave up."""
    phrase = [60, 64, 67, 64, 69, 67, 64, 62]
    bass = [36, 43, 41, 43]
    at, i = start, 0
    while at < end:
        n = phrase[(i % 8)] + (0, 5, 7, 0)[(i // 16) % 4]
        if (i // 8) % 2 == 0:
            place(mix, pluck(midi(n), 0.22, 0.6), at, gain)
        else:
            place(mix, plink(midi(n + 12)), at, gain * 0.85)
        if i % 4 == 0:
            place(mix, pluck(midi(bass[(i // 8) % 4] + 12), 0.3, 0.3), at, gain * 1.2)
        at += 0.125; i += 1


def strain(mix, at, d, base, gain):
    place(mix, sweep(midi(base), midi(base + 7), d, vib=14, vdepth=0.05) * 0.4, at, gain)
    place(mix, creak(d), at, gain)


def build(path):
    mix = np.zeros(N)
    # --- cold open: the copy game ---
    flaps(mix, 0.0, 0.9, gain=0.5); flaps(mix, 0.45, 1.35, gain=0.35)
    place(mix, peep(), 0.1, 0.6); place(mix, quick_squeak(0.15, 1200), 0.55, 0.45)
    place(mix, boing(), 1.05, 0.5); place(mix, peep(), 1.1, 0.5)
    place(mix, boing(), 1.47, 0.4); place(mix, quick_squeak(0.18, 1150), 1.52, 0.45)
    place(mix, slide_whistle(600, 1300, 0.4) * 0.5, 1.85, 0.4); place(mix, slide_whistle(700, 1500, 0.4) * 0.5, 2.27, 0.35)
    place(mix, ding(), V.T_STARS[0], 0.6); place(mix, shimmer(1.0), V.T_STARS[0], 0.4)
    place(mix, ding(), V.T_STARS[0] + 0.45, 0.45)
    copy_tune(mix, 0.0, 2.9, 0.16)
    # --- everything twice ---
    copy_tune(mix, V.T_GO, 15.8, 0.22)
    for j, l in enumerate((0.0, V.LAP)):
        g = 1 - 0.15 * j
        voice = (lambda: peep()) if j == 0 else (lambda: quick_squeak(0.2, 1150))
        place(mix, boing(), V.T_GO + l, 0.45 * g)
        place(mix, skate(0.8), V.T_SLIDE[0] + l, 0.6 * g)
        place(mix, slide_whistle(1400, 600, 0.85) * 0.5, V.T_SLIDE[0] + l, 0.4 * g)
        place(mix, pop(), V.T_BOOP + l, 0.6 * g); place(mix, E.squeak(0.15), V.T_BOOP + l, 0.25)
        place(mix, whoosh(0.8), V.T_BOOP + l + 0.1, 0.35)
        place(mix, boing(), V.T_JB + l, 0.8 * g); place(mix, voice(), V.T_JB + l + 0.1, 0.5)
        place(mix, thud(), V.T_HEAD + l, 0.5)
        place(mix, sweep(500, 900, 0.8, vib=17, vdepth=0.15) * 0.35, V.T_HEAD + l + 0.05, 0.4)
        place(mix, voice(), V.T_HEAD + l + 0.4, 0.45)
    place(mix, E.gib(3, 50, spread=5, syl=0.1, bright=0.6), V.T_HEAD + 0.2, 0.45)
    place(mix, E.gib(3, 54, spread=6, syl=0.09, bright=0.7), V.T_HEAD + V.LAP + 0.2, 0.45)
    place(mix, slide_whistle(700, 250, 0.35) * 0.5, V.T_FALL1, 0.4)
    place(mix, thud(), V.T_FALL1 + 0.32, 1.0); place(mix, E.gib(1, 43, spread=1, syl=0.2, bright=0.3), V.T_FALL1 + 0.34, 0.6)
    for i, b in enumerate(V.TRAMP[1:]):
        if b < 12.7:
            place(mix, boing(), b, 0.42)
            place(mix, peep() if i % 2 else quick_squeak(0.15, 1250), b + 0.12, 0.35)
    # mopping
    for k in range(6):
        place(mix, squeaky(), 11.7 + 0.2 * k, 0.35)
    # bowling Dill over, prints everywhere
    for l in (0.0, V.L2):
        for k in range(7):
            place(mix, pluck(midi(79 + (k % 2) * 4), 0.06, 0.5), V.T_RUN1[0] + l + 0.1 * k, 0.35)
        place(mix, boing(), V.T_ONCR + l, 0.5); place(mix, squish(0.2), V.T_ONCR + l, 0.6)
        place(mix, peep() if l == 0 else quick_squeak(0.2, 1200), V.T_ONCR + l + 0.1, 0.45)
    place(mix, bonk(), V.T_HIT2, 0.9); place(mix, E.gib(2, 48, spread=3, syl=0.12, bright=0.5), V.T_HIT2 + 0.05, 0.5)
    place(mix, thud(), V.T_HIT2 + 0.6, 0.9)
    # Crumb alone
    place(mix, sigh(), V.T_SAD[0] + 0.2, 0.6)
    for m, at, d in ((76, 0.1, 0.6), (74, 0.65, 0.4), (72, 1.0, 0.95)):
        place(mix, violin_tremolo(d, m), V.T_SAD[0] + at, 0.5)
    place(mix, ding(), V.T_SPOT + 0.05, 0.5); place(mix, peep(), V.T_SPOT + 0.25, 0.6)
    # into the carton
    for l in (0.0, V.L3):
        for k in range(7):
            place(mix, pluck(midi(76 + (k % 2) * 4), 0.06, 0.5), V.T_RUN3[0] + l + 0.11 * k, 0.35)
        place(mix, whoosh(0.4), V.T_RUN3[1] + l, 0.4)
    place(mix, squish(0.4), V.T_IN, 1.0); place(mix, splash(0.4), V.T_IN, 0.4)
    place(mix, squish(0.5), V.T_IN2, 1.1); place(mix, bonk(), V.T_IN2, 0.5); place(mix, splash(0.5), V.T_IN2, 0.45)
    t = V.T_IN2 + 0.75
    k = 0
    while t < V.T_POP - 0.6:
        place(mix, muffled(0.25), t, 0.6 if t < 22 else 0.35); t += 0.42; k += 1
    place(mix, gasp(), V.T_CRUMBGO[0] - 0.2, 0.6)
    for a, b in (V.T_CRUMBGO, V.T_DGO, V.T_CHGO):
        for k in range(6):
            place(mix, pluck(midi(62 + (k % 2) * 3), 0.07, 0.4), a + (b - a) * k / 6, 0.35)
    ends = list(V.HEAVES[1:]) + [V.T_POP]
    for i, (a, b) in enumerate(zip(V.HEAVES, ends)):
        strain(mix, a, min(b - a, 1.1), 45 + 3 * i, 0.4 + 0.1 * i)
        place(mix, E.gib(1, 46 + 3 * i, spread=1, syl=min(0.8, b - a - 0.1), bright=0.4), a + 0.05, 0.4 + 0.06 * i)
    place(mix, E.drumroll(V.T_POP - V.HEAVES[2]), V.HEAVES[2], 0.35)
    # POP!
    place(mix, cork_pop(), V.T_POP, 1.3); place(mix, splash(0.7), V.T_POP, 0.7)
    place(mix, slide_whistle(500, 1600, 0.35) * 0.5, V.T_POP + 0.05, 0.4); place(mix, slide_whistle(1600, 400, 0.35) * 0.5, V.T_POP + 0.4, 0.4)
    for k in range(4):
        place(mix, thud(), V.T_LAND - 0.15 + 0.08 * k, 0.9)
    place(mix, quick_squeak(0.3, 900), V.T_LAND + 0.1, 0.5)
    # the hug
    place(mix, peep(), V.T_HUG[0], 0.7)
    harp(V.T_HUG[0] + 0.15, mix)
    place(mix, shimmer(1.2), V.T_HUG[1], 0.35)
    place(mix, quick_squeak(0.2, 1000), V.T_HUG2[0], 0.5)
    place(mix, E.gib(1, 69, spread=1, syl=0.8, bright=0.3), V.T_HUG2[1] + 0.1, 0.4)
    cheerful(V.T_HUG[1] + 0.7, V.T_COLD - 0.5, mix, 0.16)
    # the Duck nods
    place(mix, E.squeak(0.3), V.T_NOD[0] + 0.25, 0.6)
    # cold
    place(mix, wind(END - V.T_COLD), V.T_COLD, 0.5)
    place(mix, chatter(0.9), V.T_COLD + 0.2, 0.5)
    place(mix, minor_choir(2.4), V.T_LOOKUP, 0.35)
    place(mix, crackle(V.T_ICE[1] - V.T_ICE[0]), V.T_ICE[0], 0.9)
    for k in range(7):
        place(mix, crack(), V.T_ICE[0] + (V.T_ICE[1] - V.T_ICE[0]) * k / 7, 0.4 + 0.05 * k)
    place(mix, thud(), V.T_ICE[1] - 0.1, 1.2); place(mix, crack(), V.T_ICE[1] - 0.1, 0.8)
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    mix += E.hum() * 0.2
    out = np.tanh(mix * 1.1)
    out = out / np.max(np.abs(out)) * 0.82
    tt = np.arange(N) / SR
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


END = V.END_T

if __name__ == "__main__":
    build(sys.argv[1])
