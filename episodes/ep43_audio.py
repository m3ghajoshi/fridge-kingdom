"""Sound for FRIDGE KINGDOM Ep43 "Wilt's Secret" (variant A: title card first)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import ep1_audio as E
from ep5_audio import violin_tremolo
from ep7_audio import gasp
from ep8_audio import shimmer, dun
from ep10_audio import sigh
from ep12_audio import flaps
from ep13_audio import creak
from ep15_audio import sniff
from ep25_audio import music_box, projector
from ep30_audio import rustle
from ep36_audio import bubble_pops
from ep39_audio import fwump, awww
from ep42_audio import fwip, chuckle, jazzy_sting, brush, upright_bass
from audio import SR, tarr, midi, place, plink, pluck, whoosh, thud, sweep, sting, pop, bonk, lowpass
import ep43 as V

DUR = V.DUR
N = int(SR * DUR)
E.N = N
rng = np.random.default_rng(43)


def glow_hum(d):
    """A warm, rising hum as the helmet lights up."""
    t = tarr(d)
    f = 220 * (1 + 0.5 * np.minimum(1, t / 1.2))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * 0.5 + 0.3 * np.sin(1.5 * ph) + 0.2 * np.sin(2 * ph)
    return s * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.5) * (0.8 + 0.2 * np.sin(2 * np.pi * 5 * t))


def lurch():
    """A deep wrench: low thump + plastic stretch."""
    t = tarr(0.9)
    f = 55 * (1 - 0.3 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    low = np.sin(ph) * np.exp(-t * 4)
    crinkle = rustle(0.9)[:len(t)] * 0.7
    return low * 0.9 + crinkle


def scratch():
    t = tarr(0.12)
    n = rng.standard_normal(len(t)); n = n - lowpass(n, 0.3)
    return n * np.exp(-t * 25) * 0.5


def tender(start, end, mix, gain=0.2):
    """Slow warm pad chords for the hug."""
    chords = [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)]
    at, k = start, 0
    while at < end:
        d = min(1.5, end - at)
        t = tarr(d)
        env = np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.4)
        s = sum(np.sin(2 * np.pi * midi(m) * t) + 0.3 * np.sin(4 * np.pi * midi(m) * t) for m in chords[k % 4])
        place(mix, s * env / 3, at, gain)
        at += 1.5; k += 1


def build(path):
    mix = np.zeros(N)
    tt = np.arange(N) / SR
    # ---- title ----
    place(mix, E.fanfare(), 0.1, 0.55)
    # ---- dark ----
    place(mix, violin_tremolo(V.T_GLOW0 - V.T_TITLE, 57), V.T_TITLE, 0.08)
    for j in range(4):
        place(mix, plink(midi(88 - j)) * 0.5, 2.3 + j * 0.27, 0.12)        # blinks
    place(mix, glow_hum(2.2), V.T_GLOW0, 0.35)
    place(mix, shimmer(1.2), V.T_GLOW0 + 0.6, 0.3)
    place(mix, E.gib(3, 66, spread=3, syl=0.25, bright=0.35), V.T_OOH, 0.45)        # ooooh
    place(mix, E.gib(2, 50, spread=2, syl=0.12, bright=0.5), V.T_AHEM, 0.6)         # ahem
    place(mix, pop(), V.HAT_OFF[0] + 0.2, 0.3)
    place(mix, sweep(midi(64), midi(67), 0.25) * 0.3, V.T_ASK, 0.35)
    place(mix, sweep(midi(60), midi(57), 0.3) * 0.3, V.T_NOD0, 0.35)
    jazzy_sting(V.T_STORY, mix, 0.35)
    place(mix, whoosh(0.8), V.T_RIP1, 0.35)
    # ---- flashback ----
    place(mix, projector(V.FB1 - V.FB0), V.FB0, 0.9)
    music_box(V.FB0 + 0.1, V.FB_FWIP - 0.1, mix, 0.22)
    place(mix, whoosh(0.7), V.FB_DROP, 0.35)
    place(mix, sweep(midi(80), midi(62), V.FB_LAND - V.FB_DROP) * 0.2, V.FB_DROP, 0.5)
    place(mix, fwump(), V.FB_LAND, 0.8)
    place(mix, sniff(0.5), V.FB_LAND + 0.5, 0.5)
    for j in range(6):                                               # Slip's walk, brushed
        place(mix, upright_bass(midi(43 + [0, 4, 7, 9, 7, 4][j])), V.FB_SLIP_IN[0] + j * 0.2, 0.25)
        place(mix, brush(), V.FB_SLIP_IN[0] + j * 0.2, 0.15)
    place(mix, plink(midi(96)), V.FB_TIP[0] + 0.3, 0.4)
    place(mix, fwip(), V.FB_FWIP, 0.9)
    place(mix, bonk(), V.FB_BONK, 0.7)
    for j in range(4):
        place(mix, plink(midi(91 + (j % 2) * 3)), V.FB_BONK + 0.1 + j * 0.2, 0.12)
    place(mix, E.gib(3, 74, spread=5, syl=0.09, bright=0.5), V.FB_LAUGH[0] + 0.2, 0.45)   # hee hee
    chuckle(mix, V.FB_LAUGH[0] + 0.45, 0.45)
    music_box(V.FB_FRIENDS[0], V.CLIMB[1] + 0.9, mix, 0.24)
    place(mix, whoosh(0.4), V.FB_GO[0], 0.25)
    for j in range(20):
        place(mix, scratch(), V.CLIMB[0] + j * (V.CLIMB[1] - V.CLIMB[0]) / 20, 0.35)
    place(mix, sweep(midi(62), midi(70), 0.5) * 0.25, V.T_DUCKTURN, 0.35)
    place(mix, E.squeak(0.2), V.T_DUCKTURN + 0.45, 0.2)
    place(mix, E.gib(2, 60, spread=1, syl=0.25, bright=0.3), V.FB_WAVE[0] + 0.1, 0.4)    # bye...
    place(mix, whoosh(0.8), V.T_RIP2, 0.35)
    # ---- back in the glow ----
    place(mix, sigh(52), V.T_SIGH, 0.7)
    place(mix, shimmer(1.0), V.BUB[0], 0.25)
    for j in range(8):
        place(mix, scratch(), V.BUB[0] + 0.3 + j * 0.24, 0.2)
    place(mix, sting(), V.BUB[0] + 2.4, 0.3)
    place(mix, E.gib(3, 58, spread=1, syl=0.25, bright=0.35), V.T_OHH, 0.45)      # ohhh
    tender(V.HUG_WALK[0], V.T_LURCH - 0.1, mix, 0.18)
    awww(V.HUG[0] + 0.2, mix, 0.9)
    for j in range(4):
        place(mix, plink(midi(84 + 3 * j)), V.HUG[0] + 0.3 + 0.35 * j, 0.2)
    place(mix, sweep(midi(60), midi(66), 0.25) * 0.3, V.T_PAT + 0.2, 0.35)
    place(mix, plink(midi(100)), V.T_CHIPMELT + 0.2, 0.2)
    place(mix, sniff(0.5), V.T_HATDAB[0] + 0.4, 0.6)
    place(mix, sniff(0.35), V.T_PEEPDAB[0] + 0.3, 0.4)
    place(mix, E.gib(1, 48, spread=1, syl=0.22, bright=0.4), 26.2, 0.5)             # hmph
    place(mix, sniff(0.4), 27.5, 0.35)
    bubble_pops(V.HUG[0] + 0.5, V.T_LURCH - 0.2, mix)
    # ---- the lift ----
    place(mix, lurch(), V.T_LURCH, 1.0); place(mix, thud(), V.T_LURCH, 0.8)
    place(mix, sting(), V.T_LURCH + 0.05, 0.4)
    place(mix, E.gib(3, 70, spread=6, syl=0.1, bright=0.7), V.T_LURCH + 0.15, 0.5)
    place(mix, lurch(), V.T_LURCH2, 0.8)
    place(mix, E.gib(2, 64, spread=4, syl=0.14, bright=0.6), V.T_LURCH2 + 0.05, 0.5)   # whoa
    flaps(mix, V.T_LURCH, V.T_LURCH + 0.6, gain=0.35)
    place(mix, creak(0.7), V.LID_OPEN[0], 0.9)
    place(mix, E.choir(1.4), V.LID_OPEN[0] + 0.3, 0.18)
    place(mix, whoosh(2.2), V.RISE[0], 0.45)
    place(mix, sweep(midi(48), midi(60), 2.3, vib=3) * 0.25, V.RISE[0], 0.5)
    place(mix, gasp(), V.T_UP + 0.1, 0.7)
    place(mix, rustle(2.0), V.GATHER[0] + 0.3, 0.7)
    place(mix, rustle(1.0), V.GATHER[1] - 0.3, 0.6)
    place(mix, whoosh(1.2), 35.9, 0.3)
    place(mix, violin_tremolo(V.DUNS[0] - V.GATHER[0], 58), V.GATHER[0], 0.12)
    for k, d in enumerate(V.DUNS):
        place(mix, dun([43, 42][k]), d, 1.1)
    place(mix, E.squeak(0.35), V.END_T + 0.9, 0.5)
    hum = E.hum() * 0.15
    mix += hum
    out = np.tanh(mix * 1.1)
    out = sosfiltfilt(butter(4, 11000, fs=SR, output="sos"), out)
    out = out / np.max(np.abs(out)) * 0.7
    out *= np.clip((DUR - tt) / 0.4, 0, 1)
    wavfile.write(path, SR, (out * 32767).astype(np.int16))


if __name__ == "__main__":
    build(sys.argv[1])
