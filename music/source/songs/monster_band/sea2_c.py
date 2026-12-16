"""Monster Band 泡泡海底 2「珊瑚在打拍子」C 版：「Coral Clap-Along」 — 104 BPM, C major, 4/4, 73 bars (~2:51).

2026-11-16, written by hand (not the _sea / _town generators; see city2_c). The whole reef claps along - a soca:

  * THE CLAP-ALONG: the crowd claps on every beat (2 and 4 the loudest), from the first bar to the last.
  * SOCA DRIVE: kick on every beat, snare on 2 & 4, an electric bass that bounces; a clean guitar strums the
    calypso pattern (down, down-up, up-down-up); the marimba plays offbeat chords like a steel pan.
  * The hook on marimba + flute: arpeggio up, a held top note ("C5 F5 A5 F5 C6-"), sunny. The verse is the
    'pan' (marimba with the vibes on top). A steel-band break (marimba solo), a call-and-answer jam with the crowd.
  * No brass, no sax, no GM steel drum. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   claps + guitar strum
  4-7    groove     1   + drums, bass, pan chords
  8-15   verse      1   marimba + vibes tune
  16-23  chorus     2   flute + marimba hook, clarinet a third under
  24-31  verse2     1   + flute answers
  32-39  chorus2    2
  40-47  pan        1   marimba solo (the steel band)
  48-55  jam        2   flute calls, marimba answers, the crowd claps louder
  56-59  bridge     0   claps + vibes + guitar only
  60-67  chorus3    2
  68-71  tag        2   the last line twice
  72     end        2   C held

Run:  python3 render.py monster_band/sea2_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, diatonic

F.EP = 'piano'
BPM = 104
VERSE_CH = ['C', 'F', 'G', 'C', 'Am', 'F', 'G', 'G']
CHORUS_CH = ['F', 'G', 'Em', 'Am', 'F', 'G', 'C', 'C']
JAM_CH = ['F', 'G', 'C', 'Am', 'F', 'G', 'C', 'C']
PLAN = ([('intro', c) for c in ['C', 'F', 'G', 'C']] + [('groove', c) for c in ['C', 'F', 'G', 'C']]
        + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH] + [('verse2', c) for c in VERSE_CH]
        + [('chorus2', c) for c in CHORUS_CH] + [('pan', c) for c in VERSE_CH] + [('jam', c) for c in JAM_CH]
        + [('bridge', c) for c in ['Dm7', 'G7', 'Em7', 'Am7']] + [('chorus3', c) for c in CHORUS_CH]
        + [('tag', c) for c in ['F', 'G', 'C', 'C']] + [('end', 'C')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'pan': 1, 'jam': 2, 'bridge': 0,
         'chorus3': 2, 'tag': 2, 'end': 2}
LEAD = {'verse': 'marimba', 'verse2': 'marimba', 'chorus': 'flute', 'chorus2': 'flute', 'chorus3': 'flute', 'tag': 'flute',
        'pan': 'marimba', 'jam': ('flute', 'marimba'), 'bridge': 'vibes', 'groove': None}
N = len(PLAN)
assert N == 73, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
C_MAJ = (0, 2, 4, 5, 7, 9, 11)

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea2-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Coral Clap-Along')
P = Pen(S, 14116)
F.add_band(S, P)
S.dyn[0] = 0.0                      # v2: the claps + strum intro was 8.3 dB under the verse
S.part('clap', I.vcsl_perc(), db=-15, pan=-0.2, verb=0.18)
S.part('pan', I.marimba(), db=-14, pan=0.32, verb=0.2, hp=200)          # the offbeat 'steel pan' chords
S.parts['gtr_c']['db'] = -11
S.parts['vibes']['db'] = -9
P.feel.update(clap='tight', pan='pluck')
n = P.n

HOOK = ['C5:.5 F5:.5 A5:.5 F5:.5 C6:1.5 A5:.5', 'B5:1 G5:.5 D5:.5 G5:2', 'G5:.5 E5:.5 B4:.5 E5:.5 G5:1.5 B5:.5', 'A5:3 -:1',
        'C6:.5 A5:.5 F5:.5 A5:.5 C6:1.5 D6:.5', 'B5:1 D6:.5 B5:.5 G5:2', 'E5:.5 G5:.5 C6:.5 G5:.5 E5:1 D5:1', 'C5:2 -:2']
VERSE = ['E5:1 G5:.5 E5:.5 C5:2', 'F5:1 A5:.5 F5:.5 C5:2', 'D5:.5 E5:.5 F5:.5 G5:.5 B5:2', 'C6:3 -:1',
         'A5:1 C6:.5 A5:.5 E5:2', 'F5:1 A5:.5 C6:.5 A5:2', 'G5:.5 F5:.5 E5:.5 D5:.5 B4:2', 'D5:3 -:1']
V2_ANS = {1: '-:2 C6:.5 A5:.5 F5:1', 3: '-:2 G5:.5 E5:.5 C5:1', 5: '-:2 F6:.5 C6:.5 A5:1', 7: '-:2 B5:.5 C6:.5 D6:1'}
PAN = ['C6:.5 G5:.5 E5:.5 G5:.5 C6:1 D6:1', 'F5:.5 A5:.5 C6:.5 A5:.5 F5:1 E5:1', 'D5:.5 G5:.5 B5:.5 D6:.5 F6:1 D6:1', 'E6:2 C6:2',
       'A5:.5 C6:.5 E6:.5 C6:.5 A5:1 G5:1', 'F5:.5 A5:.5 C6:.5 F6:.5 E6:1 C6:1', 'D6:.5 B5:.5 G5:.5 F5:.5 D5:1 B4:1', 'G5:2 -:2']
CALL = 'A5:.5 C6:.5 -:.5 A5:.5 G5:2'
ANSWER = '-:2 E5:.5 G5:.5 C6:1'
BRIDGE = ['F5:2 A5:2', 'F5:2 B4:2', 'G5:2 B5:2', 'C6:2 E6:2']
check_bars(HOOK + VERSE + list(V2_ANS.values()) + PAN + [CALL, ANSWER] + BRIDGE)


def claps(b, v=0):                       # the crowd: every beat, 2 and 4 the loudest
    P.raw('clap', [(k, .5, 'clap', clip((84 if k in (1, 3) else 64) + v + P.r.randint(-3, 3))) for k in range(4)], b)


def strum(b, sym, v=0):                  # calypso: down, down-up, up-down-up
    vs = voice(sym, 55) + [voice(sym, 64)[-1]]
    for t, down, vv in ((0, True, 72), (1, True, 60), (1.5, False, 50), (2.5, False, 52), (3, True, 64), (3.5, False, 50)):
        seq = vs if down else vs[::-1]
        P.raw('gtr_c', [(t + i * .012, .3, x, clip(vv + v - i)) for i, x in enumerate(seq)], b)


def pan(b, sym, v=0):                    # steel-pan offbeat chords
    t = voice(sym, 67)[-2:]
    P.raw('pan', [(k + .5 + i * .01, .3, x, clip((58 if k % 2 else 52) + v)) for k in range(4) for i, x in enumerate(t)], b)


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    if kind == 'soca':
        ev += [(k, .5, 'kick', clip((112, 88, 92, 88)[k] + v)) for k in range(4)]   # v2: THE ONE heavier (blind test read bar 3 as the downbeat) + [(1, .5, 'snare', clip(94 + v)), (3, .5, 'snare', clip(98 + v))]
        ev += [(j * .5, .25, 'hh', clip((64 if j % 2 == 0 else 40) + v + P.r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'light':
        ev += [(0, .5, 'kick', clip(92 + v)), (2, .5, 'kick', clip(82 + v)), (1, .5, 'side', clip(84 + v)), (3, .5, 'side', clip(88 + v))]
        ev += [(j * .5, .25, 'hh', clip((54 if j % 2 == 0 else 32) + v)) for j in range(8) if not (fill and j >= 6)]
    if fill:
        ev += [(3.25, .25, 'snare', clip(76 + v)), (3.5, .25, 'tom_hi', clip(86 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def bass(b, sym, v=0):
    r = root(sym)
    P.raw('bass', [(0, 1.4, r, clip(106 + v)), (1.5, .4, r + 7, clip(74 + v)), (2, .9, r + 12, clip(86 + v)), (3, .4, r + 7, clip(76 + v)),
                   (3.5, .4, r, clip(70 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro: claps + strum
    claps(i, -4 + i * 3)
    strum(i, CH[i], 2 + i * 2)
for i in range(4):                       # groove
    b = 4 + i
    claps(b, -6)
    strum(b, CH[b], -2)
    kit(b, 'soca', i, v=-4, crash=96 if i == 0 else 0, fill=i == 3)
    bass(b, CH[b], -4)
    pan(b, CH[b], -2)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        claps(b, v - 8)
        strum(b, CH[b], v - 2)
        kit(b, 'light', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], v - 2)
        P.add('marimba', VERSE[i], b, vel=clip(74 + v))
        P.add('vibes', VERSE[i], b, vel=44)
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, clip(62 + v))


def chorus(b0, v=0, bars=range(8)):
    for k, i in enumerate(bars):
        b = b0 + k
        claps(b, v)
        strum(b, CH[b], v)
        kit(b, 'soca', i % 4, v=v, crash=(100 + v) if i in (0, 4) else 0, fill=i == 7)
        bass(b, CH[b], v + 2)
        pan(b, CH[b], v)
        wind(P, 'flute', HOOK[i], b, clip(84 + v))
        P.add('marimba', HOOK[i], b, vel=clip(70 + v), octave=-1)
        wind(P, 'clar', diatonic(P, HOOK[i], -2, C_MAJ), b, clip(64 + v), octave=-1)


verse(8)
chorus(16)
verse(24, V2_ANS, v=2)
chorus(32, v=3)
for i in range(8):                       # the steel band: marimba solo
    b = 40 + i
    claps(b, -4)
    strum(b, CH[b], -4)
    kit(b, 'soca', i % 4, v=-6, fill=i == 7)
    bass(b, CH[b], -2)
    P.add('marimba', PAN[i], b, vel=78 + (i // 4) * 4)
for i in range(8):                       # the jam: flute calls, marimba answers, louder claps
    b = 48 + i
    claps(b, 4)
    strum(b, CH[b], 2)
    kit(b, 'soca', i % 4, v=2, crash=102 if i == 0 else 0, fill=i == 7)
    bass(b, CH[b], 4)
    pan(b, CH[b], 0)
    if i % 2 == 0:
        wind(P, 'flute', CALL, b, 86)
    else:
        P.add('marimba', ANSWER, b, vel=80)
        wind(P, 'clar', ANSWER, b, 66, octave=-1)
for i in range(4):                       # bridge: claps + vibes + guitar
    b = 56 + i
    claps(b, -10)
    strum(b, CH[b], -8)
    P.raw('bass', [(0, 3.6, root(CH[b]), 64)], b)
    P.add('vibes', BRIDGE[i], b, vel=48)
    wind(P, 'flute', BRIDGE[i], b, 58 + i * 4)
P.raw('drums', [(2 + j * .25, .25, 'snare', 36 + j * 9) for j in range(8)], 59)
chorus(60, v=6)
chorus(68, v=6, bars=range(4, 8))       # tag: the last line twice
# end: C held, one last clap
P.raw('drums', [(0, .5, 'kick', 108), (0, 1, 'crash', 104)], 72)
P.raw('clap', [(0, .5, 'clap', 90)], 72)
P.raw('bass', [(0, 4, root('C'), 96)], 72)
keys(P, 72, 'C', 0, 4, 76, lo=55, top=True, part='piano', roll=.03)
P.raw('gtr_c', [(k * .02, 4, x, 68) for k, x in enumerate(voice('C', 55) + voice('C', 64))], 72)
wind(P, 'flute', 'C6:4', 72, 80)
P.add('marimba', 'C5:.25 E5:.25 G5:.25 C6:3.25', 72, vel=74)

F.arch(S, ['marimba', 'vibes'], 8, 16, 4, depth=8)
F.arch(S, ['marimba', 'flute', 'flute_s'], 24, 32, 4, depth=8)
F.arch(S, ['marimba'], 40, 48, 4, depth=8)
for a, b in ((16, 24), (32, 40), (60, 68)):
    F.arch(S, ['flute', 'flute_s', 'marimba', 'clar', 'clar_s'], a, b, 4, depth=7)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
