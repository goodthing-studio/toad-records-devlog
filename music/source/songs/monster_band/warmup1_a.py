"""Monster Band 热身 1（两个键）候选 A：「学步进行曲」 — 104 BPM, C major, 4/4, straight.

The tutorial stage: the player only jumps. Every beat has to be obvious, like counting while learning to walk:
kick on 1 & 3, snare on 2 & 4, upright bass on 1 & 3, piano on 2 & 4 (oom-pah), melody mostly on the beat.

  bars   section   level  instruments
  0-1    count-in    0    cross-stick on every beat (bar 0), then kick + hats (bar 1)
  2-9    A           1    drums, upright bass, piano oom-pah, marimba melody
  10-17  B           2    + flute melody, shaker, glock doubling the top notes (quiet)
  18-25  A'          1    marimba melody + flute counter-line an octave down, tambourine on 2 & 4
  26-27  ending      2    four stabs on the beat, then the final hit

All instruments are CC0 recordings (Virtuosity Drums, VSCO-2 upright bass / flute / glock, Salamander piano,
marimba). Run:  python3 render.py monster_band/warmup1_a
"""
from engine import Song, seq, midi, humanize
import instruments as I

BPM = 104
SECTION = ['count'] * 2 + ['A'] * 8 + ['B'] * 8 + ['A2'] * 8 + ['end'] * 2
LEVEL = {'count': 0, 'A': 1, 'B': 2, 'A2': 1, 'end': 2}
A_CH = ['C', 'F', 'G', 'C', 'Am', 'F', 'G', 'C']
B_CH = ['F', 'G', 'Em', 'Am', 'F', 'G', 'C', 'C']
CHORDS = ['-', '-'] + A_CH + B_CH + A_CH + ['C', 'C']
assert len(SECTION) == len(CHORDS) == 28

ROOT = {'C': 'C2', 'F': 'F2', 'G': 'G2', 'Am': 'A1', 'Em': 'E2'}
FIFTH = {'C': 'G2', 'F': 'C3', 'G': 'D3', 'Am': 'E2', 'Em': 'B2'}
VOICE = {'C': ['E3', 'G3', 'C4'], 'F': ['F3', 'A3', 'C4'], 'G': ['D3', 'G3', 'B3'], 'Am': ['E3', 'A3', 'C4'],
         'Em': ['E3', 'G3', 'B3']}

A_MEL = ['E5:1 G5:1 E5:1 C5:1', 'F5:1 A5:1 F5:1 C5:1', 'D5:1 G5:1 B4:1 D5:1', 'C5:2 -:1 G4:1',
         'A4:1 C5:1 E5:1 A5:1', 'A5:1 G5:1 F5:1 A4:1', 'B4:1 D5:1 G5:.5 F5:.5 D5:1', 'C5:3 -:1']
B_MEL = ['A5:.5 G5:.5 F5:1 C5:1 F5:1', 'B5:.5 A5:.5 G5:1 D5:1 G5:1', 'G5:1 E5:.5 G5:.5 B5:1 G5:1', 'A5:1.5 G5:.5 E5:2',
         'F5:.5 G5:.5 A5:1 C6:1 A5:1', 'G5:.5 A5:.5 B5:1 D6:1 B5:1', 'C6:1 G5:1 E5:1 G5:1', 'C6:3 -:1']
# A': a slow counter-line under the marimba (half notes, on the beat)
A2_CTR = ['G4:2 E4:2', 'A4:2 F4:2', 'B4:2 G4:2', 'E4:4', 'C5:2 A4:2', 'C5:2 A4:2', 'D5:2 B4:2', 'C5:4']

S = Song('warmup-1a', BPM, 4, len(SECTION), [LEVEL[s] for s in SECTION], lead=0.3, tail=3.0,
         title='Little Steps March')
S.dyn = {0: -5.0, 1: -3.5, 2: 0.0}   # B (level 2) clearly bigger than A
S.part('drums', I.virtuosity_kit(), db=-1, verb=0.06)
S.part('bass', I.upright_bass(), db=-2, verb=0.05, hp=35)
S.part('piano', I.grand_piano(), db=-8, pan=-0.25, verb=0.14, hp=140)
S.part('mar', I.marimba(), db=-3, pan=0.15, verb=0.16, hp=160)
S.part('flute', I.orch('flute', 'sus'), db=-6, pan=0.1, verb=0.22, hp=220)
S.part('flute_s', I.orch('flute', 'stac'), db=-6, pan=0.1, verb=0.22, hp=220)
S.part('glock', I.glock(), db=-17, pan=0.3, verb=0.25, lp=6000)
S.part('perc', I.vcsl_perc(), db=-11, pan=-0.3, verb=0.1)


def drums(sec, k):
    if sec == 'count':
        if k == 0:
            return [(b, .25, 'side', 92 if b == 0 else 78) for b in range(4)]
        return [(b, .25, 'kick', 96) for b in range(4)] + [(i * .5, .25, 'hh', 60 if i % 2 == 0 else 40) for i in range(8)]
    if sec == 'end':
        if k == 26:
            return [(b, .25, 'kick', 110) for b in range(4)] + [(b, .25, 'snare', 84) for b in range(4)]
        return [(0, 1, 'kick', 118), (0, 1, 'crash', 96)]
    n = [(0, .25, 'kick', 112), (2, .25, 'kick', 104), (1, .25, 'snare', 88), (3, .25, 'snare', 92)]
    n += [(i * .5, .25, 'hh', (70 if i % 2 == 0 else 46)) for i in range(8)]
    if sec == 'B' and k % 8 == 2:
        n.append((0, 1, 'crash', 80))
    if k in (9, 17, 25):   # little fill into the next section: snare on 4-and
        n.append((3.5, .25, 'snare', 70))
    return n


for k, (sec, ch) in enumerate(zip(SECTION, CHORDS)):
    S.add('drums', drums(sec, k), bar=k)
    if sec == 'B':
        S.add('perc', [(i * .5, .25, 'shk_dn' if i % 2 == 0 else 'shk_up', 70 if i % 2 == 0 else 50) for i in range(8)], bar=k)
    if sec == 'A2':
        S.add('perc', [(1, .25, 'tamb', 80), (3, .25, 'tamb', 84)], bar=k)
    if ch == '-':
        continue
    if sec == 'end':
        if k == 26:
            S.add('bass', [(b, .5, midi(ROOT['C']) + (0, 4, 7, 12)[b], 100) for b in range(4)], bar=k)
            S.add('piano', [(b, .4, midi(p), 90) for b in range(4) for p in VOICE['C']], bar=k)
            S.add('mar', [(b, .5, midi(x), 96) for b, x in enumerate(['C5', 'E5', 'G5', 'C6'])], bar=k)
        else:
            S.add('bass', [(0, 2, midi('C2'), 112)], bar=k)
            S.add('piano', [(0, 3, midi(p), 100) for p in VOICE['C'] + ['E4', 'G4']], bar=k)
            S.add('mar', [(0, 2, midi('C6'), 100), (0, 2, midi('E5'), 90)], bar=k)
            S.add('flute', [(0, 2, midi('C6'), 84)], bar=k)
            S.add('glock', [(0, 2, midi('C6'), 70)], bar=k)
        continue
    S.add('bass', [(0, .9, midi(ROOT[ch]), 104), (2, .9, midi(FIFTH[ch]), 92)], bar=k)
    S.add('piano', [(b, .35, midi(p), 70 if b == 1 else 66) for b in (1, 3) for p in VOICE[ch]], bar=k)
    i = (k - 2) % 8
    if sec in ('A', 'A2'):
        notes, ln = seq(A_MEL[i], vel=84); assert abs(ln - 4) < 1e-6
        S.add('mar', notes, bar=k)
    if sec == 'A2':
        notes, ln = seq(A2_CTR[i], vel=66); assert abs(ln - 4) < 1e-6
        S.add('flute', notes, bar=k)
    if sec == 'B':
        notes, ln = seq(B_MEL[i], vel=80); assert abs(ln - 4) < 1e-6
        S.add('flute_s', [n for n in notes if n[1] <= .5], bar=k)
        S.add('flute', [n for n in notes if n[1] > .5], bar=k)
        S.add('mar', [(t, d, p - 12, v - 10) for t, d, p, v in notes], bar=k)   # marimba an octave below
        S.add('glock', [(t, d, p, v - 20) for t, d, p, v in notes if t in (0, 2)], bar=k)

HUMAN = {
    'drums': dict(time_ms=2.5, vel=4, seed=11), 'perc': dict(time_ms=3, vel=6, seed=12),
    'bass': dict(time_ms=4, vel=5, accent={0: 6}, legato=(0.85, 1.0), seed=13),
    'piano': dict(time_ms=6, vel=5, seed=14),
    'mar': dict(time_ms=5, vel=5, phrase=8, seed=15),
    'flute': dict(time_ms=8, late_ms=6, vel=4, phrase=8, legato=(0.9, 1.0), seed=16),
    'flute_s': dict(time_ms=8, late_ms=5, vel=5, phrase=8, seed=17),
    'glock': dict(time_ms=4, vel=4, seed=18),
}
for name, kw in HUMAN.items():
    p = S.parts[name]
    p['notes'][:] = humanize(p['notes'], BPM, **kw)
