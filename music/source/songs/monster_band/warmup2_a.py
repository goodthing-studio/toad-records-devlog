"""Monster Band 热身 2（快一点）候选 A：「小跑步」 — 112 BPM, F major, 4/4, straight.

The second warm-up adds "hit" (snap-plants) to "jump", so the music gets a little busier than warm-up 1:
the xylophone runs in eighths, the bass walks in quarters, but kick 1 & 3 / snare 2 & 4 stay loud and plain.

  bars   section   level  instruments
  0-1    count-in    0    hats on every beat, then kick + hats
  2-9    A           1    drums, upright bass walking, piano on 2 & 4, xylophone melody
  10-17  B           2    + clarinet melody (xylophone an octave below), shaker, crash at the top
  18-25  A'          1    xylophone + clarinet answering with long notes, tambourine 2 & 4
  26-29  B'          2    last four bars of B
  30-31  ending      2    four stabs, final hit

CC0 recordings: Virtuosity Drums, VSCO-2 upright bass / clarinet, Salamander piano, VCSL xylophone / shaker.
Run:  python3 render.py monster_band/warmup2_a
"""
from engine import Song, midi, humanize
import instruments as I
from songs.monster_band._kids import bass_root, voicing, mel

BPM = 112
SECTION = ['count'] * 2 + ['A'] * 8 + ['B'] * 8 + ['A2'] * 8 + ['B2'] * 4 + ['end'] * 2
LEVEL = {'count': 0, 'A': 1, 'B': 2, 'A2': 1, 'B2': 2, 'end': 2}
A_CH = ['F', 'Bb', 'C', 'F', 'Dm', 'Bb', 'C', 'F']
B_CH = ['Bb', 'C', 'Am', 'Dm', 'Bb', 'C', 'F', 'F']
CHORDS = ['-', '-'] + A_CH + B_CH + A_CH + B_CH[4:] + ['F', 'F']
assert len(SECTION) == len(CHORDS) == 32

A_MEL = ['C5:.5 F5:.5 A5:.5 F5:.5 C5:1 F5:1', 'D5:.5 F5:.5 Bb5:.5 F5:.5 D5:1 F5:1', 'E5:.5 G5:.5 C6:.5 G5:.5 E5:1 C5:1',
         'F5:1 A5:1 F5:1 -:1', 'D5:.5 F5:.5 A5:.5 F5:.5 D6:1 A5:1', 'Bb5:1 A5:.5 G5:.5 F5:1 D5:1',
         'C5:.5 D5:.5 E5:.5 F5:.5 G5:1 E5:1', 'F5:3 -:1']
B_MEL = ['F5:1 Bb5:1 A5:1 G5:1', 'E5:1 G5:1 C6:1 Bb5:1', 'A5:1.5 G5:.5 E5:1 C5:1', 'D5:1 F5:1 A5:2',
         'Bb5:1 A5:1 G5:1 F5:1', 'G5:1 A5:1 Bb5:1 G5:1', 'A5:1 C6:1 A5:1 F5:1', 'F5:3 -:1']
A2_ANS = ['-:2 A4:2', '-:2 Bb4:2', '-:2 G4:2', '-:2 A4:2', '-:2 F4:2', '-:2 D5:2', '-:2 C5:2', 'A4:4']
WALK = (0, 4, 7, 9)      # bass: root, 3rd, 5th, 6th - a happy walk on the beat

S = Song('warmup-2a', BPM, 4, len(SECTION), [LEVEL[s] for s in SECTION], lead=0.3, tail=3.0, title='Little Jog')
S.dyn = {0: -5.0, 1: -3.5, 2: 0.0}
S.part('drums', I.virtuosity_kit(), db=-1, verb=0.06)
S.part('perc', I.vcsl_perc(), db=-11, pan=-0.3, verb=0.1)
S.part('bass', I.upright_bass(), db=-2, verb=0.05, hp=35)
S.part('piano', I.grand_piano(), db=-9, pan=-0.25, verb=0.14, hp=140)
S.part('xylo', I.xylophone(), db=-6, pan=0.2, verb=0.16, hp=200, lp=7500, peq=[(3000, -3, 1)])
S.part('clar', I.orch('clarinet', 'sus'), db=-5, pan=0.05, verb=0.22, hp=180)


def drums(sec, k):
    if sec == 'count':
        return [(b, .25, 'hh', 80) for b in range(4)] if k == 0 else \
            [(b, .25, 'kick', 96) for b in range(4)] + [(i * .5, .25, 'hh', 64 if i % 2 == 0 else 42) for i in range(8)]
    if sec == 'end':
        if k == 30:
            return [(b, .25, 'kick', 110) for b in range(4)] + [(b, .25, 'snare', 84) for b in range(4)]
        return [(0, 1, 'kick', 118), (0, 1, 'crash', 96)]
    n = [(0, .25, 'kick', 112), (2, .25, 'kick', 104), (1, .25, 'snare', 90), (3, .25, 'snare', 94)]
    n += [(i * .5, .25, 'hh', 72 if i % 2 == 0 else 46) for i in range(8)]
    if k in (10, 26):
        n.append((0, 1, 'crash', 84))
    if k in (9, 17, 25):
        n += [(3.5, .25, 'snare', 72), (3.75, .25, 'snare', 80)]
    return n


for k, (sec, ch) in enumerate(zip(SECTION, CHORDS)):
    S.add('drums', drums(sec, k), bar=k)
    if sec in ('B', 'B2'):
        S.add('perc', [(i * .5, .25, 'shk_dn' if i % 2 == 0 else 'shk_up', 72 if i % 2 == 0 else 52) for i in range(8)], bar=k)
    if sec == 'A2':
        S.add('perc', [(1, .25, 'tamb', 82), (3, .25, 'tamb', 86)], bar=k)
    if ch == '-':
        continue
    r = bass_root(ch, 2)
    if sec == 'end':
        if k == 30:
            S.add('bass', [(b, .5, r + (0, 4, 7, 12)[b], 100) for b in range(4)], bar=k)
            S.add('piano', [(b, .4, p, 90) for b in range(4) for p in voicing('F', 'F3', 'C5')], bar=k)
            S.add('xylo', [(b, .5, midi(x), 96) for b, x in enumerate(['F5', 'A5', 'C6', 'F6'])], bar=k)
        else:
            S.add('bass', [(0, 2, r, 112)], bar=k)
            S.add('piano', [(0, 3, p, 100) for p in voicing('F', 'F3', 'A4')], bar=k)
            S.add('xylo', [(0, 1, midi('F6'), 100)], bar=k)
            S.add('clar', [(0, 2.5, midi('A5'), 86)], bar=k)
        continue
    S.add('bass', [(b, .8, r + WALK[b] - (12 if WALK[b] > 7 and r > midi('D2') else 0), 104 if b == 0 else 88) for b in range(4)], bar=k)
    S.add('piano', [(b, .35, p, 70) for b in (1, 3) for p in voicing(ch, 'F3', 'D5')], bar=k)
    if sec in ('A', 'A2'):
        mel(S, 'xylo', A_MEL[(k - 2) % 8], k, vel=84)
    if sec == 'A2':
        mel(S, 'clar', A2_ANS[k - 18], k, vel=64)
    if sec in ('B', 'B2'):
        i = (k - 10) if sec == 'B' else (k - 26 + 4)
        notes = mel(S, 'clar', B_MEL[i], k, vel=82)
        S.add('xylo', [(t, d, p - 12, v - 12) for t, d, p, v in notes], bar=k)

HUMAN = {
    'drums': dict(time_ms=2.5, vel=4, seed=41), 'perc': dict(time_ms=3, vel=6, seed=42),
    'bass': dict(time_ms=4, vel=5, accent={0: 6}, legato=(0.85, 1.0), seed=43),
    'piano': dict(time_ms=6, vel=5, seed=44),
    'xylo': dict(time_ms=5, vel=5, phrase=8, seed=45),
    'clar': dict(time_ms=8, late_ms=6, vel=4, phrase=8, legato=(0.9, 1.0), seed=46),
}
for name, kw in HUMAN.items():
    p = S.parts[name]
    p['notes'][:] = humanize(p['notes'], BPM, **kw)
