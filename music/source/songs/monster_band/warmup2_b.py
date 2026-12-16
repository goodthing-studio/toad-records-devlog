"""Monster Band 热身 2（快一点）候选 B：「小火车」 — 116 BPM, D major, 4/4, straight.

A toy train: light sixteenth hats chug along, a cowbell "ding" on every beat, a bassoon playing a cheeky staccato
tune in the verse and a flute taking the chorus. Kick 1 & 3, snare 2 & 4 stay the loudest things.

  bars   section   level  instruments
  0-1    count-in    0    cowbell on every beat (the train bell), then kick + chugging hats
  2-9    A           1    drums, cowbell, upright bass, piano on 2 & 4, bassoon staccato melody
  10-17  B           2    + flute melody, glockenspiel on the strong notes (quiet), shaker
  18-25  A'          1    bassoon melody + flute holding the top, tambourine 2 & 4
  26-29  B'          2    last four bars of B
  30-31  ending      2    "toot toot" stabs, final hit

CC0 recordings: Virtuosity Drums, VCSL cowbell / shaker / tambourine, VSCO-2 upright bass / bassoon / flute / glock,
Salamander piano. Run:  python3 render.py monster_band/warmup2_b
"""
from engine import Song, midi, humanize
import instruments as I
from songs.monster_band._kids import bass_root, voicing, mel

BPM = 116
SECTION = ['count'] * 2 + ['A'] * 8 + ['B'] * 8 + ['A2'] * 8 + ['B2'] * 4 + ['end'] * 2
LEVEL = {'count': 0, 'A': 1, 'B': 2, 'A2': 1, 'B2': 2, 'end': 2}
A_CH = ['D', 'G', 'A', 'D', 'Bm', 'G', 'A', 'D']
B_CH = ['G', 'A', 'F#m', 'Bm', 'G', 'A', 'D', 'D']
CHORDS = ['-', '-'] + A_CH + B_CH + A_CH + B_CH[4:] + ['D', 'D']
assert len(SECTION) == len(CHORDS) == 32

# bassoon (sounds as written): cheeky, mostly on the beat, short notes
A_MEL = ['D3:.5 -:.5 F#3:.5 -:.5 A3:1 F#3:1', 'G3:.5 -:.5 B3:.5 -:.5 D4:1 B3:1', 'A3:.5 B3:.5 C#4:.5 B3:.5 A3:1 E3:1',
         'D3:1 F#3:1 D3:1 -:1', 'B2:.5 -:.5 D3:.5 -:.5 F#3:1 B3:1', 'G3:1 A3:.5 G3:.5 F#3:1 D3:1',
         'E3:.5 F#3:.5 G3:.5 A3:.5 B3:1 C#4:1', 'D4:3 -:1']
B_MEL = ['B5:1 A5:1 G5:1 D5:1', 'C#6:1 B5:1 A5:1 E5:1', 'F#5:1 A5:1 C#6:1 A5:1', 'B5:1.5 A5:.5 F#5:2',
         'G5:1 B5:1 D6:1 B5:1', 'A5:1 C#6:1 E6:1 C#6:1', 'D6:1 A5:1 F#5:1 A5:1', 'D6:3 -:1']
A2_TOP = ['A5:4', 'B5:4', 'C#6:2 A5:2', 'A5:4', 'F#5:4', 'G5:4', 'E5:2 G5:2', 'F#5:4']

S = Song('warmup-2b', BPM, 4, len(SECTION), [LEVEL[s] for s in SECTION], lead=0.3, tail=3.0, title='Toy Train')
S.dyn = {0: -5.0, 1: -3.5, 2: 0.0}
S.part('drums', I.virtuosity_kit(), db=-1, verb=0.06)
S.part('bell', I.vcsl_perc(), db=-14, pan=0.35, verb=0.12, peq=[(3000, -4, 1)])
S.part('perc', I.vcsl_perc(), db=-11, pan=-0.3, verb=0.1)
S.part('bass', I.upright_bass(), db=-2, verb=0.05, hp=35)
S.part('piano', I.grand_piano(), db=-9, pan=-0.25, verb=0.14, hp=140)
S.part('bsn', I.orch('bassoon', 'stac'), db=-3, pan=0.12, verb=0.18, hp=70)
S.part('bsn_l', I.orch('bassoon', 'sus'), db=-4, pan=0.12, verb=0.18, hp=70)
S.part('flute', I.orch('flute', 'sus'), db=-6, pan=0.05, verb=0.22, hp=220)
S.part('glock', I.glock(), db=-18, pan=0.3, verb=0.25, lp=6000)


def drums(sec, k):
    if sec == 'count':
        return [] if k == 0 else [(b, .25, 'kick', 96) for b in range(4)] + [(i * .25, .2, 'hh', 58 if i % 4 == 0 else 34) for i in range(16)]
    if sec == 'end':
        if k == 30:
            return [(b, .25, 'kick', 110) for b in range(4)] + [(b, .25, 'snare', 84) for b in range(4)]
        return [(0, 1, 'kick', 118), (0, 1, 'crash', 96)]
    n = [(0, .25, 'kick', 112), (2, .25, 'kick', 104), (1, .25, 'snare', 90), (3, .25, 'snare', 94)]
    n += [(i * .25, .2, 'hh', 66 if i % 4 == 0 else (44 if i % 2 == 0 else 30)) for i in range(16)]   # the chug
    if k in (10, 26):
        n.append((0, 1, 'crash', 84))
    if k in (9, 17, 25):
        n += [(3, .25, 'tom_hi', 74), (3.5, .25, 'tom_lo', 80)]
    return n


for k, (sec, ch) in enumerate(zip(SECTION, CHORDS)):
    S.add('drums', drums(sec, k), bar=k)
    if sec != 'end' and not (sec == 'count' and k == 1):
        S.add('bell', [(b, .5, 'cowbell', 86 if b == 0 else 70) for b in range(4)], bar=k)
    if sec in ('B', 'B2'):
        S.add('perc', [(i * .5, .25, 'shk_dn' if i % 2 == 0 else 'shk_up', 72 if i % 2 == 0 else 52) for i in range(8)], bar=k)
    if sec == 'A2':
        S.add('perc', [(1, .25, 'tamb', 82), (3, .25, 'tamb', 86)], bar=k)
    if ch == '-':
        continue
    r = bass_root(ch, 2)
    if sec == 'end':
        if k == 30:   # toot - toot - toot - toot
            S.add('bass', [(b, .5, r + (0, 4, 7, 12)[b], 100) for b in range(4)], bar=k)
            S.add('piano', [(b, .4, p, 90) for b in range(4) for p in voicing('D', 'F#3', 'D5')], bar=k)
            S.add('flute', [(b, .4, midi(x), 88) for b, x in enumerate(['A5', 'A5', 'B5', 'C#6'])], bar=k)
        else:
            S.add('bass', [(0, 2, r, 112)], bar=k)
            S.add('piano', [(0, 3, p, 100) for p in voicing('D', 'D3', 'A4')], bar=k)
            S.add('flute', [(0, 2.5, midi('D6'), 88)], bar=k)
            S.add('bsn_l', [(0, 2.5, midi('D3'), 90)], bar=k)
            S.add('glock', [(0, 2, midi('D6'), 70)], bar=k)
        continue
    S.add('bass', [(0, .9, r, 104), (2, .9, r + 7 - (12 if r + 7 > midi('B2') else 0), 92)], bar=k)
    S.add('piano', [(b, .3, p, 70) for b in (1, 3) for p in voicing(ch, 'F#3', 'D5')], bar=k)
    if sec in ('A', 'A2'):
        mel(S, 'bsn', A_MEL[(k - 2) % 8], k, vel=86)
    if sec == 'A2':
        mel(S, 'flute', A2_TOP[k - 18], k, vel=58)
    if sec in ('B', 'B2'):
        i = (k - 10) if sec == 'B' else (k - 26 + 4)
        notes = mel(S, 'flute', B_MEL[i], k, vel=80)
        S.add('glock', [(t, d, p, v - 20) for t, d, p, v in notes if t in (0, 2)], bar=k)
        S.add('bsn_l', [(0, 2, bass_root(ch, 3), 62), (2, 2, bass_root(ch, 3) + 7, 58)], bar=k)

HUMAN = {
    'drums': dict(time_ms=2.5, vel=4, seed=51), 'bell': dict(time_ms=3, vel=4, seed=52), 'perc': dict(time_ms=3, vel=6, seed=53),
    'bass': dict(time_ms=4, vel=5, accent={0: 6}, legato=(0.85, 1.0), seed=54),
    'piano': dict(time_ms=6, vel=5, seed=55),
    'bsn': dict(time_ms=6, late_ms=3, vel=5, phrase=8, seed=56),
    'bsn_l': dict(time_ms=8, late_ms=5, vel=4, phrase=8, legato=(0.9, 1.0), seed=57),
    'flute': dict(time_ms=8, late_ms=6, vel=4, phrase=8, legato=(0.9, 1.0), seed=58),
    'glock': dict(time_ms=4, vel=4, seed=59),
}
for name, kw in HUMAN.items():
    p = S.parts[name]
    p['notes'][:] = humanize(p['notes'], BPM, **kw)
