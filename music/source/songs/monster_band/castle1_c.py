"""Monster Band 静音城堡 1「门外的月亮」C 版：「Moon at the Gate」 — 112 BPM, F major (trio in B-flat), 4/4, 76 bars (~2:49).

2026-11-16, written by hand (not the _castle / _town generators; see city2_c). Moonlight at the castle gate - a rag.
The user likes ragtime piano, polka, the comic court feel and small comic woodwinds, never epic. The A version had a
tuba (brass) and GM harpsichord / celesta, and its drums were weak (-9 dB) with 33 s of intro without drums.

  * THE PIANO is the song: a real upright piano (VCSL Yamaha) plays stride - bass note on 1 and 3, chord on 2 and 4 -
    with a syncopated rag tune on top (the 3+3+2 of ragtime: dotted figures across the beat).
  * Rag form: A (twice) / B (the clarinet takes the tune) / A / TRIO in B-flat (psaltery + flute, then everyone) /
    a STOP-TIME break (the band only hits beat 1, the pendulum clock ticks every beat) / the last A / and the old
    comic ending "shave and a haircut ... two bits".
  * A light old-time kit from the first bar of A: soft kick 1 & 3, snare 2 & 4, a press roll at phrase ends.
    Plucked strings on 2 & 4 in the louder parts; the bassoon makes comments.
  * No brass, no sax, no GM. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   the clock, then the piano's vamp
  4-11   A          1   the rag tune, stride, light kit
  12-19  A2         2   again, louder, plucked strings, bassoon comments
  20-27  B          1   clarinet tune, piano stride
  28-35  B2         2   clarinet + flute, everything
  36-43  A3         1   the rag tune once more
  44-51  trio       1   B-flat: psaltery + flute, soft
  52-59  trio2      2   the trio tune, everyone
  60-63  stop       0   stop-time: hits on 1, the clock, piano breaks
  64-71  final      2   the rag tune, everything
  72-74  coda       2   shave and a haircut ... two bits
  75     end        2   F held

Run:  python3 render.py monster_band/castle1_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._castle import clock, dulcimer
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 112
A_CH = ['F', 'D7', 'G7', 'C7', 'F', 'D7', 'G7', 'C7']
A2_CH = ['F', 'D7', 'G7', 'C7', 'F', 'D7', 'C7', 'F']
B_CH = ['Bb', 'Bb', 'F', 'F', 'G7', 'G7', 'C7', 'C7']
T_CH = ['Bb', 'Eb', 'Bb', 'F7', 'Bb', 'Eb', 'F7', 'Bb']
PLAN = ([('intro', c) for c in ['F', 'F', 'C7', 'C7']] + [('A', c) for c in A_CH] + [('A2', c) for c in A2_CH]
        + [('B', c) for c in B_CH] + [('B2', c) for c in B_CH] + [('A3', c) for c in A2_CH]
        + [('trio', c) for c in T_CH] + [('trio2', c) for c in T_CH] + [('stop', 'C7')] * 4
        + [('final', c) for c in A2_CH] + [('coda', c) for c in ['F', 'C7', 'F']] + [('end', 'F')])
LEVEL = {'intro': 0, 'A': 1, 'A2': 2, 'B': 1, 'B2': 2, 'A3': 1, 'trio': 1, 'trio2': 2, 'stop': 0, 'final': 2, 'coda': 2, 'end': 2}
LEAD = {'A': 'rag', 'A2': 'rag', 'A3': 'rag', 'final': 'rag', 'B': 'clar', 'B2': 'clar', 'trio': 'flute', 'trio2': 'flute',
        'stop': 'rag'}
N = len(PLAN)
assert N == 76, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('castle1-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Moon at the Gate')
P = Pen(S, 17116)
F.add_band(S, P)
S.dyn[0] = -2.0
S.part('stride', I.upright_piano(), db=-8, pan=-0.12, verb=0.24, hp=50, peq=[(800, -2, 0.9)])   # the left hand
S.part('rag', I.upright_piano(), db=-4, pan=-0.05, verb=0.24, hp=120, peq=[(800, -2, 0.9)])     # the right hand
S.part('clock', clock(), db=-14, pan=0.3, verb=0.12)
S.part('dulc', dulcimer(), db=-9, pan=0.3, verb=0.3)
S.part('vn_pizz', I.violins_pizz(), db=-12, pan=0.35, verb=0.24, hp=200)
S.part('bass', I.upright_bass(), db=-3, pan=0, verb=0.06, hp=35)
S.parts['bsn_s']['db'] = -8
P.feel.update(stride='pluck', rag='pluck', clock='tight', dulc='pluck', vn_pizz='pluck')
n = P.n

A_MEL = ['C5:.5 A5:.75 G5:.75 F5:.5 A5:1 C6:.5', 'F#5:.5 A5:.75 D6:.75 C6:.5 A5:1 F#5:.5', 'G5:.5 B5:.75 D6:.75 F6:.5 E6:1 D6:.5',
         'C6:.75 Bb5:.75 G5:.5 E5:1 C5:1', 'C5:.5 A5:.75 G5:.75 F5:.5 A5:1 C6:.5', 'D6:.5 C6:.75 A5:.75 F#5:.5 D5:1 F#5:.5',
         'G5:.75 A5:.75 B5:.5 D6:1 F6:1', 'E6:1 C6:.5 G5:.5 E5:2']
A2_END = ['G5:.75 Bb5:.75 C6:.5 E6:1 G6:1', 'F6:2 -:2']          # A2's last two bars: C7 -> F (home)
B_MEL = ['D5:1.5 F5:.5 Bb5:2', 'A5:.5 Bb5:.5 C6:.5 Bb5:.5 F5:2', 'C5:1.5 F5:.5 A5:2', 'G5:.5 A5:.5 G5:.5 F5:.5 C5:2',
         'B4:1.5 D5:.5 G5:2', 'F5:.5 G5:.5 F5:.5 D5:.5 B4:2', 'C5:1 E5:1 G5:1 Bb5:1', 'C6:3 -:1']
B_ANS = {1: '-:2 D3:.5 F3:.5 Bb3:1', 3: '-:2 C3:.5 A2:.5 F2:1', 5: '-:2 F3:.5 D3:.5 B2:1', 7: '-:3 C3:.5 E3:.5'}   # the bassoon's comments
T_MEL = ['F5:2 D5:2', 'G5:2 Eb5:2', 'F5:1 D5:1 Bb4:2', 'C5:2 Eb5:2', 'D5:2 F5:2', 'G5:1 Bb5:1 G5:2', 'A5:1 C6:1 Eb5:2', 'D5:3 -:1']
STOP = ['G5:.25 A5:.25 Bb5:.25 B5:.25 C6:.5 -:2.5', '-:2 E5:.5 G5:.5 C6:.5 E6:.5', 'D6:.25 C6:.25 Bb5:.25 A5:.25 G5:.5 -:2.5',
        '-:2 C6:.5 Bb5:.5 G5:.5 E5:.5']
check_bars(A_MEL + A2_END + B_MEL + list(B_ANS.values()) + T_MEL + STOP)


def stride(b, sym, v=0, pattern=(0, 1, 2, 3)):
    """Left hand: a low bass note on 1 and 3 (root, then the fifth or an octave), the chord on 2 and 4."""
    r = root(sym, lo=31)
    f = r + 7 if r + 7 <= 43 else r - 5
    ev = []
    for k in pattern:
        if k % 2 == 0:
            low = r if k == 0 else f
            ev += [(k, .45, low, clip(80 + v)), (k, .45, low + 12, clip(70 + v))]
        else:
            ev += [(k + i * .005, .35, x, clip(62 + v - i)) for i, x in enumerate(voice(sym, 53))]
    P.raw('stride', ev, b)


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    if kind == 'old':                    # old-time kit: soft kick 1 & 3, snare 2 & 4, a press roll at phrase ends
        ev += [(0, .5, 'kick', clip(98 + v)), (2, .5, 'kick', clip(88 + v)), (1, .5, 'snare', clip(86 + v)), (3, .5, 'snare', clip(90 + v))]
        ev += [(j * .5, .25, 'hh', clip((52 if j % 2 == 0 else 30) + v)) for j in range(8) if not (fill and j >= 5)]
        if fill or pos == 3:
            ev.append((2.5, 1.0, 'buzz', clip(58 + v)))
    elif kind == 'hit':
        ev += [(0, .5, 'kick', clip(104 + v)), (0, .5, 'snare', clip(90 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def tick(b, v=0):
    P.raw('clock', [(k, .25, 'tick' if k % 2 == 0 else 'tock', clip(70 + v)) for k in range(4)], b)


def pizz(b, sym, v=0):
    t = voice(sym, 62)[-2:]
    P.raw('vn_pizz', [(k, .4, x, clip(64 + v)) for k in (1, 3) for x in t], b)


def bass(b, sym, v=0):
    r = root(sym, lo=31)
    P.raw('bass', [(0, .9, r, clip(84 + v)), (2, .9, r + 7 if r + 7 <= 43 else r - 5, clip(76 + v))], b)


def a_section(b0, chords, end=False, v=0, full=False):
    for i in range(8):
        b = b0 + i
        stride(b, chords[i], v)
        kit(b, 'old', i % 4, v=v, crash=(96 + v) if (full and i in (0, 4)) else 0, fill=i == 7)
        bass(b, chords[i], v - 4)
        mel = A2_END[i - 6] if end and i >= 6 else A_MEL[i]
        P.add('rag', mel, b, vel=clip(78 + v))
        if full:
            pizz(b, chords[i], v)
            P.add('xylo' if 'xylo' in S.parts else 'marimba', mel, b, vel=clip(60 + v))
            if i in (3, 7):
                P.add('bsn_s', '-:2 C3:.5 E3:.5 G3:1' if not end else '-:2 F2:.5 A2:.5 C3:1', b, vel=clip(70 + v))


# ================================================================== the song
for i in range(4):                       # intro: the clock, then the vamp
    tick(i, -4 + i * 2)
    if i >= 2:
        stride(i, CH[i], -6)
P.add('rag', '-:2 G5:.25 A5:.25 Bb5:.25 B5:.25 C6:1', 3, vel=70)
a_section(4, A_CH)
a_section(12, A2_CH, end=True, v=4, full=True)
for half, v in ((20, 0), (28, 4)):       # B: the clarinet's tune
    for i in range(8):
        b = half + i
        stride(b, CH[b], v - 4)
        kit(b, 'old', i % 4, v=v, crash=(96 + v) if (v and i == 0) else 0, fill=i == 7)
        bass(b, CH[b], v - 4)
        wind(P, 'clar', B_MEL[i], b, clip(72 + v))
        if v:
            wind(P, 'flute', B_MEL[i], b, clip(66 + v))          # v2: an octave up it reached C7 (44 % of 2-5 kHz)
            pizz(b, CH[b], v)
        if i in B_ANS:
            P.add('bsn_s', B_ANS[i], b, vel=clip(68 + v))
a_section(36, A2_CH, end=True, v=-2)
for half, v in ((44, -4), (52, 4)):      # trio in B-flat
    for i in range(8):
        b = half + i
        stride(b, CH[b], v - 6)
        bass(b, CH[b], v - 6)
        if v > 0:
            kit(b, 'old', i % 4, v=v, crash=100 if i == 0 else 0, fill=i == 7)
            pizz(b, CH[b], v)
            wind(P, 'clar', T_MEL[i], b, clip(66 + v), octave=-1)
        else:
            tick(b, -10)
        wind(P, 'flute', T_MEL[i], b, clip(70 + v))
        P.add('dulc', T_MEL[i], b, vel=clip(64 + v))
for i in range(4):                       # stop-time: hits on 1, the clock, the piano breaks
    b = 60 + i
    kit(b, 'hit', v=-2)
    P.raw('bass', [(0, .5, root('C7', lo=31), 86)], b)
    P.raw('stride', [(0, .5, x, 70) for x in voice('C7', 53)], b)
    tick(b, 0)
    P.add('rag', STOP[i], b, vel=76)
a_section(64, A2_CH, end=True, v=6, full=True)
# coda: shave and a haircut ... two bits
for b, hits, sym in ((72, (0, 1, 1.5, 2), 'F'), (73, (0, 1), 'C7'), (74, (0, 2), 'F')):
    for h in hits:
        P.raw('drums', [(h, .5, 'kick', 104), (h, .5, 'snare', 92)], b)
        P.raw('stride', [(h + i * .005, .4, x, 80) for i, x in enumerate([root(sym, lo=31)] + voice(sym, 53))], b)
        P.raw('bass', [(h, .4, root(sym, lo=31), 88)], b)
P.add('rag', 'C6:1 G5:.5 G5:.5 A5:1 G5:1', 72, vel=84)
P.add('rag', '-:2 B5:1 C6:1', 73, vel=86)
P.add('rag', '-:4', 74, vel=80)
wind(P, 'clar', 'C5:1 G4:.5 G4:.5 A4:1 G4:1', 72, 74)
wind(P, 'clar', '-:2 B4:1 C5:1', 73, 76)
# end: F held
P.raw('stride', [(k * .03, 4, x, 72) for k, x in enumerate([29, 41] + voice('F', 53))], 75)
P.add('rag', 'A5:.25 C6:.25 F6:3.5', 75, vel=74)
P.raw('bass', [(0, 4, root('F', lo=31), 70)], 75)
P.raw('drums', [(0, 1, 'crash', 90)], 75)
wind(P, 'flute', 'F5:4', 75, 70)

F.arch(S, ['rag'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s'], 20, 36, 4, depth=8)
F.arch(S, ['flute', 'flute_s', 'dulc'], 44, 60, 4, depth=8)
for a, b in ((12, 20), (64, 72)):
    F.arch(S, ['rag', 'marimba'], a, b, 4, depth=7)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
