"""Sound for FRIDGE KINGDOM Ep28 "The Claw in the Vent" (variant B: cold open)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo, drone
from ep7_audio import gasp, peep
from ep8_audio import shimmer, dun, rumble
from ep9_audio import gulp
from ep10_audio import whistle, tik
from ep13_audio import tok, creak
from ep15_audio import chatter, sniff
from ep16_audio import slide_whistle, skate
from ep18_audio import minor_choir, wind, scream
from ep20_audio import skid, chase
from ep22_audio import quick_squeak, muffled, crack, tiptoe_music
from ep24_audio import tick
from ep26_audio import strain
from ep27_audio import groan
from audio import SR, midi, place, plink, pluck, sweep, whoosh, thud, pop, ding, boing, bonk, marimba, tarr
import ep28 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N


def rip(d=0.6):
    """Fabric tearing: crackly band-passed noise with a rising buzz."""
    t = tarr(d)
    rng = np.random.default_rng(28)
    n = rng.standard_normal(len(t))
    gate = (rng.random(len(t)) < 0.35).astype(float)
    k = np.ones(40) / 40
    gate = np.convolve(gate, k, mode="same")
    buzz = np.sin(2 * np.pi * (180 + 500 * t / d) * t)
    s = (n * gate + 0.3 * buzz * gate) * np.minimum(1, t / 0.02) * np.exp(-t * 2.5)
    return s * 0.9


def build(path):
    mix = np.zeros(N)
    # --- cold open: the claw gropes ---
    place(mix, drone(V.T_GRAB + 0.5), 0.0, 1.0)
    place(mix, wind(V.T_TUG), 0.0, 0.3)
    place(mix, groan(2.2), 0.0, 0.5)
    place(mix, creak(1.1), 0.15, 0.5)
    for k in range(4):
        place(mix, plink(midi(62 + 3 * (k % 2))), 1.15 + 0.18 * k, 0.3)            # pat pat on the Duck's cap
    place(mix, violin_tremolo(2.0, 55), 1.6, 0.35)
    place(mix, whoosh(0.9), V.T_DOWN[0], 0.55); place(mix, creak(0.9), V.T_DOWN[0] + 0.2, 0.45)
    place(mix, gasp(), V.T_GASP, 0.8); place(mix, E.gib(3, 56, spread=6, syl=0.07, bright=0.7), V.T_GASP + 0.05, 0.4)
    place(mix, peep(), V.T_GASP + 0.1, 0.4); place(mix, chatter(0.7), V.T_GASP + 0.2, 0.45)
    place(mix, sniff(0.55), 3.6, 0.7); place(mix, sniff(0.55), 4.0, 0.6)
    place(mix, quick_squeak(0.22, 1150), V.T_TURN + 0.05, 0.55)
    # --- hide Squeak ---
    tiptoe_music(V.T_FLING[1], V.T_GRAB - 0.1, mix, 0.2)
    place(mix, whoosh(0.35), V.T_FLING[0], 0.5); place(mix, muffled(0.3), V.T_FLING[1], 0.8)
    place(mix, sniff(0.55), 5.2, 0.7); place(mix, sniff(0.5), 5.55, 0.6)
    place(mix, muffled(0.35), V.T_SQ1, 1.1); place(mix, quick_squeak(0.2, 900), V.T_SQ1, 0.35)
    place(mix, E.gib(2, 52, spread=4, syl=0.08, bright=0.7), V.T_DASH[0], 0.45); place(mix, whoosh(0.3), V.T_DASH[0], 0.4)
    place(mix, boing(), V.T_HOPB[0], 0.35)
    place(mix, thud(), V.T_WHUMP, 1.3); place(mix, bonk(), V.T_WHUMP, 0.5); place(mix, crack(), V.T_WHUMP + 0.02, 0.5)
    place(mix, sniff(0.5), 6.8, 0.6)
    place(mix, quick_squeak(0.3, 1050), V.T_SQ2, 0.8); place(mix, creak(0.4), V.T_SQ2 + 0.15, 0.4)
    place(mix, whoosh(0.35), 7.35, 0.4)
    whistle(V.T_OUT[1] + 0.1, mix); whistle(V.T_OUT[1] + 1.0, mix)
    place(mix, tick(1500), 8.55, 0.6); place(mix, tick(1150), 9.0, 0.6)
    place(mix, quick_squeak(0.35, 1300), V.T_SQ3, 1.0)
    place(mix, gulp(), V.T_SQ3 + 0.4, 0.6)
    # --- YOINK ---
    place(mix, crack(), V.T_GRAB, 0.6); place(mix, pop(), V.T_GRAB + 0.02, 0.5)
    place(mix, slide_whistle(400, 1500, 0.7) * 0.5, V.T_YOINK[0], 0.6); place(mix, whoosh(0.6), V.T_YOINK[0], 0.5)
    place(mix, scream(1.3, 62), 10.8, 0.55)
    place(mix, gasp(), V.T_SEE, 0.6)
    for k in range(5):
        place(mix, pluck(midi(60 + 2 * (k % 2)), 0.07, 0.5), V.T_RUN[0] + 0.1 * k, 0.4)
    place(mix, E.gib(1, 60, spread=1, syl=0.2), V.T_JUMP[0] + 0.15, 0.55); place(mix, boing(), V.T_JUMP[0], 0.3)
    place(mix, peep(), V.T_PEEP[0] + 0.1, 0.6)
    for k, a in enumerate(V.TK):
        place(mix, marimba(midi(55 + 2 * k), 0.2), a + 0.4, 0.5); place(mix, E.gib(1, 72 + k, spread=1, syl=0.1), a + 0.42, 0.35)
    place(mix, skate(0.5), V.T_CHIP[0], 0.6); place(mix, quick_squeak(0.15, 1500), V.T_CHIP[1] - 0.1, 0.3)
    # --- tug-of-war ---
    chase(V.T_TUG, V.T_RIP, mix, 0.2)
    for a, b in ((16.3, 17.3), (19.6, 21.1), (22.2, V.T_RIP)):
        strain(mix, a, b - a, 48, 0.8)
        place(mix, E.gib(4, 50, spread=3, syl=0.18, bright=0.8), a + 0.05, 0.45)
    for a in (15.2, 18.6, 21.1):
        place(mix, groan(1.0), a, 0.5); place(mix, skid(0.5), a + 0.1, 0.45); place(mix, creak(0.7), a + 0.2, 0.45)
    for a in (16.6, 19.9, 22.6):
        place(mix, quick_squeak(0.3, 1200), a, 0.7)
    place(mix, violin_tremolo(1.8, 62), 22.2, 0.4)
    # --- RIIIP ---
    place(mix, rip(0.7), V.T_RIP, 1.3)
    place(mix, slide_whistle(1500, 400, 0.5) * 0.5, V.T_RIP + 0.05, 0.5)
    place(mix, scream(0.5, 70), V.T_RIP + 0.05, 0.35)
    for k, g in enumerate((1.2, 1.0, 0.8, 0.7)):
        place(mix, thud(), V.T_HEAP + 0.08 * k, g)
    place(mix, quick_squeak(0.35, 1250), V.T_SQLAND, 0.8); place(mix, boing(), V.T_SQLAND, 0.3)
    place(mix, shimmer(0.8), V.T_HEAP + 0.4, 0.25)
    # the claw retreats with the parka
    place(mix, whoosh(1.2), 25.6, 0.5); place(mix, groan(1.6), 25.4, 0.45)
    place(mix, E.hiss(0.5), 26.4, 0.6); place(mix, creak(0.5), 26.7, 0.5)
    # the Duck's one motion
    place(mix, quick_squeak(0.25, 760), V.T_DUCKM + 0.35, 0.45)
    # --- Grandma ---
    place(mix, E.gib(1, 52, spread=1, syl=0.18, bright=0.3), 28.3, 0.4)
    for k in range(6):
        place(mix, tok() * 0.4, V.T_HOBBLE[0] + 0.22 * k, 0.45)                    # cane on the shelf
    place(mix, boing(), V.T_SPRING, 0.8); place(mix, slide_whistle(500, 1300, 0.3) * 0.5, V.T_SPRING, 0.4)
    place(mix, E.twang(), V.T_HOOK, 0.4)
    for a in V.TOKS:
        place(mix, tok(), a, 0.9)
    place(mix, drone(V.END_T - 32.4), 32.4, 0.8)
    for a in V.TIKS:
        place(mix, tik(), a, 0.9); place(mix, plink(midi(96)), a, 0.15)
    place(mix, shimmer(1.2), V.TIKS[0], 0.3)
    place(mix, E.gib(1, 48, spread=1, syl=0.28, bright=0.2), V.T_NOD[0] + 0.1, 0.45)
    place(mix, E.gib(1, 46, spread=1, syl=0.28, bright=0.2), V.T_NOD[0] + 0.5, 0.4)
    place(mix, minor_choir(2.0), V.T_BUB, 0.35); place(mix, pop(), V.T_BUB, 0.4)
    place(mix, gasp(), V.T_GANG + 0.05, 0.9); place(mix, gasp(), V.T_GANG + 0.1, 0.6)
    place(mix, quick_squeak(0.2, 1300), V.T_GANG + 0.12, 0.4); place(mix, peep(), V.T_GANG + 0.15, 0.4)
    place(mix, rumble(1.2), V.T_RUMBLE, 1.0); place(mix, groan(1.3), V.T_RUMBLE, 0.7)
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
