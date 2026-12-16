"""Monster Band 热身 1（两个键）候选 B：「拍手儿歌」 — 100 BPM, G major, 4/4, straight.

Different feel from A (the march): a clap-along. A soft kick on every beat ("four on the floor") and hand claps on
2 & 4, so every beat the player might jump on has a sound; plucked strings answer on 2 & 4.

  bars   section   level  instruments
  0-1    count-in    0    claps on every beat (bar 0), kick + claps (bar 1)
  2-9    A           1    kick, claps, upright bass, string pizzicato, vibraphone melody
  10-17  B           2    + clarinet melody (vibraphone doubles an octave down), shaker, hats
  18-23  A'          1    vibraphone melody + clarinet holding long notes underneath (6 bars, shortened)
  24-25  ending      2    four stabs, final hit

CC0 recordings: Virtuosity Drums, VCSL claps / shaker, VSCO-2 upright bass / violin pizzicato / clarinet, vibraphone.
Run:  python3 render.py monster_band/warmup1_b
"""
from engine import Song, seq, midi, humanize
import instruments as I

BPM = 100
SECTION = ['count'] * 2 + ['A'] * 8 + ['B'] * 8 + ['A2'] * 6 + ['end'] * 2
LEVEL = {'count': 0, 'A': 1, 'B': 2, 'A2': 1, 'end': 2}
A_CH = ['G', 'C', 'D', 'G', 'Em', 'C', 'D', 'G']
B_CH = ['C', 'D', 'Bm', 'Em', 'C', 'D', 'G', 'G']
A2_CH = ['G', 'C', 'Em', 'C', 'D', 'G']
CHORDS = ['-', '-'] + A_CH + B_CH + A2_CH + ['G', 'G']
assert len(SECTION) == len(CHORDS) == 26

ROOT = {'G': 'G1', 'C': 'C2', 'D': 'D2', 'Em': 'E2', 'Bm': 'B1'}
FIFTH = {'G': 'D2', 'C': 'G2', 'D': 'A2', 'Em': 'B2', 'Bm': 'F#2'}
VOICE = {'G': ['G4', 'B4', 'D5'], 'C': ['G4', 'C5', 'E5'], 'D': ['F#4', 'A4', 'D5'], 'Em': ['G4', 'B4', 'E5'],
         'Bm': ['F#4', 'B4', 'D5']}

A_MEL = ['B4:.5 D5:.5 G5:1 D5:1 B4:1', 'C5:.5 E5:.5 G5:1 E5:1 C5:1', 'D5:1 F#5:1 A5:1 F#5:1', 'G5:2 D5:1 -:1',
         'E5:.5 G5:.5 B5:1 G5:1 E5:1', 'E5:1 C5:1 E5:1 G5:1', 'F#5:1 A5:1 D5:.5 E5:.5 F#5:1', 'G5:3 -:1']
B_MEL = ['E5:1 E5:.5 F#5:.5 G5:1 E5:1', 'F#5:1 F#5:.5 G5:.5 A5:1 F#5:1', 'D5:1 F#5:1 B5:1 A5:1', 'G5:1.5 F#5:.5 E5:2',
         'C5:.5 D5:.5 E5:1 G5:1 C6:1', 'B5:1 A5:1 F#5:1 D5:1', 'G5:1 B5:1 D6:1 B5:1', 'G5:3 -:1']
A2_IDX = [0, 1, 4, 5, 6, 7]            # which A bars the shortened A' uses (matches A2_CH)
A2_LONG = ['B4:4', 'C5:4', 'B4:4', 'C5:4', 'A4:4', 'B4:4']

S = Song('warmup-1b', BPM, 4, len(SECTION), [LEVEL[s] for s in SECTION], lead=0.3, tail=3.0,
         title='Clap Along')
S.dyn = {0: -5.0, 1: -3.5, 2: 0.0}
S.part('drums', I.virtuosity_kit(), db=-2, verb=0.06)
S.part('perc', I.vcsl_perc(), db=-8, pan=0.0, verb=0.12, peq=[(3200, -4, 0.9)])   # claps: bright, keep them out of 2-5 kHz
S.part('bass', I.upright_bass(), db=-2, verb=0.05, hp=35)
S.part('pizz', I.violins_pizz(), db=-9, pan=-0.3, verb=0.18, hp=200)
S.part('vib', I.vibraphone(), db=-4, pan=0.15, verb=0.2, hp=160, peq=[(3000, -2, 1)])
S.part('clar', I.orch('clarinet', 'sus'), db=-6, pan=0.05, verb=0.22, hp=180)
S.part('clar_s', I.orch('clarinet', 'stac'), db=-6, pan=0.05, verb=0.22, hp=180)


def drums(sec, k):
    if sec == 'count':
        return [] if k == 0 else [(b, .25, 'kick', 92) for b in range(4)]
    if sec == 'end':
        if k == 24:
            return [(b, .25, 'kick', 110) for b in range(4)] + [(b, .25, 'snare', 80) for b in range(4)]
        return [(0, 1, 'kick', 116), (0, 1, 'crash', 92)]
    n = [(b, .25, 'kick', 96 if b in (0, 2) else 84) for b in range(4)]
    if sec == 'B':
        n += [(i * .5 + .5, .25, 'hh', 44) for i in range(0, 8, 2)]     # light hat on the "and"s
        if k == 10:
            n.append((0, 1, 'crash', 80))
    if k in (9, 17, 23):
        n += [(3, .25, 'tom_hi', 70), (3.5, .25, 'tom_lo', 76)]
    return n


def perc(sec, k):
    if sec == 'count':
        return [(b, .25, 'clap', 88 if b == 0 else 76) for b in range(4)] if k == 0 else [(1, .25, 'clap', 90), (3, .25, 'clap', 94)]
    if sec == 'end':
        return [(b, .25, 'clap', 96) for b in range(4)] if k == 24 else []
    n = [(1, .25, 'clap', 92), (3, .25, 'clap', 96)]
    if sec == 'B':
        n += [(i * .5, .25, 'shk_dn' if i % 2 == 0 else 'shk_up', 66 if i % 2 == 0 else 48) for i in range(8)]
    return n


for k, (sec, ch) in enumerate(zip(SECTION, CHORDS)):
    S.add('drums', drums(sec, k), bar=k)
    S.add('perc', perc(sec, k), bar=k)
    if ch == '-':
        continue
    if sec == 'end':
        if k == 24:
            S.add('bass', [(b, .5, midi('G1') + (0, 4, 7, 12)[b], 100) for b in range(4)], bar=k)
            S.add('pizz', [(b, .3, midi(p), 92) for b in range(4) for p in VOICE['G']], bar=k)
            S.add('vib', [(b, .5, midi(x), 96) for b, x in enumerate(['G5', 'B5', 'D6', 'G6'])], bar=k)
        else:
            S.add('bass', [(0, 2, midi('G1'), 112)], bar=k)
            S.add('pizz', [(0, .4, midi(p), 100) for p in VOICE['G'] + ['G5']], bar=k)
            S.add('vib', [(0, 3, midi('G6'), 96), (0, 3, midi('B5'), 86)], bar=k)
            S.add('clar', [(0, 2.5, midi('D5'), 84)], bar=k)
        continue
    S.add('bass', [(0, .9, midi(ROOT[ch]), 104), (2, .9, midi(FIFTH[ch]), 92)], bar=k)
    if sec == 'B' and k % 2 == 1:
        S.add('bass', [(3.5, .4, midi(ROOT[ch]) + 2, 70)], bar=k)   # a pickup note into the next bar
    S.add('pizz', [(b, .3, midi(p), 74) for b in (1, 3) for p in VOICE[ch]], bar=k)
    if sec == 'A':
        notes, ln = seq(A_MEL[k - 2], vel=84); assert abs(ln - 4) < 1e-6
        S.add('vib', notes, bar=k)
    if sec == 'A2':
        i = A2_IDX[k - 18]
        notes, ln = seq(A_MEL[i], vel=84); assert abs(ln - 4) < 1e-6
        S.add('vib', notes, bar=k)
        notes, ln = seq(A2_LONG[k - 18], vel=60); assert abs(ln - 4) < 1e-6
        S.add('clar', notes, bar=k)
    if sec == 'B':
        notes, ln = seq(B_MEL[k - 10], vel=82); assert abs(ln - 4) < 1e-6
        S.add('clar_s', [n for n in notes if n[1] <= .5], bar=k)
        S.add('clar', [n for n in notes if n[1] > .5], bar=k)
        S.add('vib', [(t, d, p - 12, v - 12) for t, d, p, v in notes], bar=k)

HUMAN = {
    'drums': dict(time_ms=2.5, vel=4, seed=21), 'perc': dict(time_ms=3, vel=6, seed=22),
    'bass': dict(time_ms=4, vel=5, accent={0: 6}, legato=(0.85, 1.0), seed=23),
    'pizz': dict(time_ms=6, vel=5, seed=24),
    'vib': dict(time_ms=5, vel=5, phrase=8, seed=25),
    'clar': dict(time_ms=8, late_ms=6, vel=4, phrase=8, legato=(0.9, 1.0), seed=26),
    'clar_s': dict(time_ms=8, late_ms=5, vel=5, phrase=8, seed=27),
}
for name, kw in HUMAN.items():
    p = S.parts[name]
    p['notes'][:] = humanize(p['notes'], BPM, **kw)
