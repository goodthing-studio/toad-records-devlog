"""Monster Band 静音城堡 2「烛光里的大厅」C 版：「Candlelit Caper」 — 116 BPM, D minor -> F, 4/4, 77 bars (~2:45).

2026-11-16, written by hand (not the _castle / _town generators; see city2_c). Sneaking through the candlelit hall:

  * TIPTOE: plucked cellos walk on every beat (the castle's own footsteps), a soft snare press roll on 2 and 4,
    the pendulum clock; the piano drops short chords on the '&'s like creaking floorboards.
  * THE BASSOON is the burglar: a staccato, half-chromatic sneaking line low down; the flute answers from above
    (a candle flickering). When the candles flare, the chorus turns to F major: flute + clarinet in thirds.
  * A quiet candle interlude (psaltery + vibes), and a CHASE at the end: bassoon, clarinet and flute in octaves
    running in 8ths over a snare in 8ths.
  * No brass, no sax, no GM. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   clock + cello footsteps
  4-11   sneak      1   bassoon line
  12-19  sneak2     1   + clarinet doubling, flute answers
  20-27  chorus     2   F major: flute + clarinet, everything
  28-31  inter      1   piano creaks alone with the footsteps
  32-39  sneak3     1   bassoon and flute trade bars
  40-47  chorus2    2
  48-55  candle     0   psaltery + vibes, footsteps soft; the last two bars grow
  56-63  chorus3    2
  64-71  chase      2   all the winds in octaves, snare 8ths
  72-75  coda       1   the footsteps tiptoe away
  76     end        1   Dm held, one last creak

Run:  python3 render.py monster_band/castle2_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._castle import clock, dulcimer, cello_pizz
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, diatonic

F.EP = 'piano'
BPM = 116
SNEAK_CH = ['Dm', 'A7', 'Dm', 'A7', 'Gm', 'Dm', 'E7', 'A7']
CHORUS_CH = ['F', 'C', 'Dm', 'Bb', 'Gm', 'A7', 'Dm', 'Dm']
PLAN = ([('intro', c) for c in ['Dm', 'A7', 'Dm', 'A7']] + [('sneak', c) for c in SNEAK_CH] + [('sneak2', c) for c in SNEAK_CH]
        + [('chorus', c) for c in CHORUS_CH] + [('inter', c) for c in ['Dm', 'A7', 'Dm', 'A7']] + [('sneak3', c) for c in SNEAK_CH]
        + [('chorus2', c) for c in CHORUS_CH] + [('candle', c) for c in ['Bb', 'F', 'Gm', 'A7', 'Bb', 'F', 'E7', 'A7']]
        + [('chorus3', c) for c in CHORUS_CH] + [('chase', c) for c in SNEAK_CH] + [('coda', c) for c in ['Dm', 'A7', 'Dm', 'Dm']]
        + [('end', 'Dm')])
LEVEL = {'intro': 0, 'sneak': 1, 'sneak2': 1, 'chorus': 2, 'inter': 1, 'sneak3': 1, 'chorus2': 2, 'candle': 0, 'chorus3': 2,
         'chase': 2, 'coda': 1, 'end': 1}
LEAD = {'sneak': 'bsn_s', 'sneak2': 'bsn_s', 'sneak3': ('bsn_s', 'flute'), 'chorus': 'flute', 'chorus2': 'flute',
        'chorus3': 'flute', 'chase': 'flute', 'candle': 'dulc', 'inter': None, 'coda': 'bsn_s'}
N = len(PLAN)
assert N == 77, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
F_MAJ = (5, 7, 9, 10, 0, 2, 4)

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
RENDER['shelf'] = (6000, 3.0)      # v2: air -30.1 (low instruments, no cymbals)
S = Song('castle2-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Candlelit Caper')
P = Pen(S, 18116)
F.add_band(S, P)
S.dyn[0] = -3.0
S.dyn[1] = 0.0                      # v2: the sneaking verses were 7.6 dB under the chorus (target 3-4)
S.part('vc_pizz', cello_pizz(), db=-2, pan=-0.15, verb=0.2, hp=40)
S.part('clock', clock(), db=-14, pan=0.3, verb=0.12)
S.part('dulc', dulcimer(), db=-8, pan=0.3, verb=0.32)
S.part('upiano', I.upright_piano(), db=-11, pan=0.1, verb=0.2, hp=120)
S.parts['bsn_s']['db'] = -3
S.parts['vibes']['db'] = -8
P.feel.update(vc_pizz='pluck', clock='tight', dulc='pluck', upiano='pluck')
n = P.n

SNEAK = ['D3:.5 -:.5 F3:.5 -:.5 A3:.5 G#3:.5 A3:1', 'C#3:.5 -:.5 E3:.5 -:.5 G3:.5 F3:.5 E3:1', 'D3:.5 -:.5 F3:.5 -:.5 A3:.5 Bb3:.5 A3:1',
         'G3:.5 F3:.5 E3:.5 D3:.5 C#3:2', 'G3:.5 -:.5 Bb3:.5 -:.5 D4:.5 C#4:.5 D4:1', 'F4:.5 E4:.5 D4:.5 A3:.5 F3:1 D3:1',
         'E3:.5 G#3:.5 B3:.5 D4:.5 E4:1 -:1', 'A3:.5 -:.5 A2:.5 -:.5 -:2']
FLICKER = {1: '-:2 A6:.25 G6:.25 E6:.5 -:1', 3: '-:2 E6:.5 C#6:.5 A5:1', 5: '-:2 F6:.25 E6:.25 D6:.5 -:1', 7: '-:2 E6:.5 G6:.5 A6:1'}
HOOK = ['A5:1 C6:.5 A5:.5 F5:2', 'G5:1 E5:.5 G5:.5 C6:2', 'F5:.5 E5:.5 D5:.5 F5:.5 A5:2', 'D6:3 -:1',
        'Bb5:1 G5:.5 Bb5:.5 D6:2', 'C#6:1 A5:.5 G5:.5 E5:2', 'F5:.5 A5:.5 D6:.5 A5:.5 F5:1 E5:1', 'D5:2 -:2']
CANDLE = ['D5:2 F5:2', 'C5:2 A4:2', 'Bb4:2 D5:2', 'C#5:2 E5:2', 'D5:1 F5:1 Bb5:2', 'A5:2 F5:2', 'G#5:2 B5:2', 'C#6:2 E6:2']
CHASE = ['D4:.5 E4:.5 F4:.5 G4:.5 A4:.5 G4:.5 F4:.5 E4:.5', 'C#4:.5 D4:.5 E4:.5 G4:.5 A4:1 -:1',
         'D4:.5 F4:.5 A4:.5 D5:.5 C5:.5 A4:.5 F4:.5 D4:.5', 'E4:.5 G4:.5 A4:.5 C#5:.5 E5:1 -:1',
         'G4:.5 A4:.5 Bb4:.5 C5:.5 D5:.5 C5:.5 Bb4:.5 A4:.5', 'F4:.5 E4:.5 D4:.5 E4:.5 F4:1 D4:1',
         'E4:.5 G#4:.5 B4:.5 D5:.5 E5:.5 D5:.5 B4:.5 G#4:.5', 'A4:1 E4:.5 C#4:.5 A3:1 -:1']
check_bars(SNEAK + list(FLICKER.values()) + HOOK + CANDLE + CHASE)


def steps(b, sym, v=0):                  # the cellos walk: root, fifth, octave, fifth - one per beat
    r = root(sym, lo=38)
    P.raw('vc_pizz', [(k, .8, (r, r + 7, r + 12, r + 7)[k], clip((78 if k == 0 else 64) + v)) for k in range(4)], b)


def creak(b, sym, v=0):                  # short piano chords on the '&' of 2 and of 4
    P.raw('upiano', [(k + .5 + i * .006, .25, x, clip(58 + v)) for k in (1, 3) for i, x in enumerate(voice(sym, 57))], b)


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    if kind == 'tiptoe':                 # kick 1 & 3 soft, press roll on 2 & 4 (short buzz)
        ev += [(0, .5, 'kick', clip(94 + v)), (2, .5, 'kick', clip(82 + v)), (1, .4, 'buzz', clip(64 + v)), (3, .4, 'buzz', clip(68 + v))]
        ev += [(1, .25, 'hh_foot', clip(52 + v)), (3, .25, 'hh_foot', clip(56 + v))]
    elif kind == 'full':
        ev += [(0, .5, 'kick', clip(104 + v)), (2, .5, 'kick', clip(92 + v)), (1, .5, 'snare', clip(92 + v)), (3, .5, 'snare', clip(96 + v))]
        ev += [(j * .5, .25, 'hh', clip((60 if j % 2 == 0 else 36) + v)) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'chase':                # snare 8ths, accent on the beat
        ev += [(0, .5, 'kick', clip(106 + v)), (2, .5, 'kick', clip(94 + v))]
        ev += [(j * .5, .25, 'snare', clip((86 if j % 2 == 0 else 50) + v)) for j in range(8) if not (fill and j >= 6)]
    if fill:
        ev += [(3, .25, 'snare', clip(80 + v)), (3.25, .25, 'tom_hi', clip(82 + v)), (3.5, .25, 'tom_hi', clip(86 + v)), (3.75, .25, 'tom_lo', clip(94 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def tick(b, v=0):
    P.raw('clock', [(k, .25, 'tick' if k % 2 == 0 else 'tock', clip(66 + v)) for k in range(4)], b)


def sneak(b0, i0=0, flute=False, clar=False, trade=False, v=0):
    for i in range(8):
        b = b0 + i
        steps(b, CH[b], v)
        creak(b, CH[b], v - 4)
        kit(b, 'tiptoe', i % 4, v=v, fill=i == 7)
        tick(b, v - 6)
        if trade and i % 2 == 1:
            wind(P, 'flute', diatonic(P, SNEAK[i], 14, (2, 4, 5, 7, 9, 10, 1)), b, clip(72 + v))
        else:
            P.add('bsn_s', SNEAK[i], b, vel=clip(80 + v))
            if clar:
                P.add('clar_s', SNEAK[i], b, vel=clip(64 + v), octave=1)
        if flute and i in FLICKER:
            P.add('flute_s', FLICKER[i], b, vel=clip(58 + v))


def chorus(b0, v=0):
    for i in range(8):
        b = b0 + i
        steps(b, CH[b], v + 4)
        kit(b, 'full', i % 4, v=v, crash=(98 + v) if i in (0, 4) else 0, fill=i == 7)
        keys(P, b, CH[b], 0, .9, 70 + v, lo=57, top=True, part='upiano')
        creak(b, CH[b], v)
        wind(P, 'flute', HOOK[i], b, clip(82 + v))
        wind(P, 'clar', diatonic(P, HOOK[i], -2, F_MAJ), b, clip(68 + v), octave=-1)
        P.raw('bass', [(0, .9, root(CH[b], lo=31), clip(84 + v)), (2, .9, root(CH[b], lo=31) + 7, clip(74 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro: clock + footsteps
    tick(i, -2)
    if i >= 1:
        steps(i, CH[i], -10 + i * 3)
sneak(4)
sneak(12, flute=True, clar=True, v=2)
chorus(20)
for i in range(4):                       # inter: the piano creaks alone with the footsteps
    b = 28 + i
    steps(b, CH[b], -2)
    kit(b, 'tiptoe', i, v=-4, fill=i == 3)
    P.raw('upiano', [(k * .5 + i2 * .006, .25, x, 60 + (8 if k % 2 else 0)) for k in range(8) for i2, x in enumerate(voice(CH[b], 60)[-2:])], b)
sneak(32, trade=True, v=2)
chorus(40, v=3)
for i in range(8):                       # candle: quiet, then the last bars grow
    b = 48 + i
    grow = max(0, i - 5)
    steps(b, CH[b], -12 + grow * 5)
    tick(b, -10)
    P.add('dulc', CANDLE[i], b, vel=66)
    P.add('vibes', CANDLE[i], b, vel=44)          # (vibes stop at E6)
    if i >= 6:
        kit(b, 'tiptoe', i - 4, v=-6 + grow * 4, fill=i == 7)
chorus(56, v=6)
for i in range(8):                       # the chase
    b = 64 + i
    steps(b, CH[b], 6)
    kit(b, 'chase', i % 4, v=4, crash=104 if i == 0 else 0, fill=i == 7)
    P.raw('bass', [(0, .9, root(CH[b], lo=31), 92), (2, .9, root(CH[b], lo=31) + 7, 82)], b)
    keys(P, b, CH[b], 0, .4, 76, lo=57, top=True, part='upiano')
    keys(P, b, CH[b], 2, .4, 70, lo=57, part='upiano')
    P.add('bsn_s', CHASE[i], b, vel=86, octave=-1)
    P.add('clar_s', CHASE[i], b, vel=76)
    P.add('flute_s', CHASE[i], b, vel=76, octave=1)
for i in range(4):                       # coda: the footsteps tiptoe away
    b = 72 + i
    steps(b, CH[b], -4 - i * 4)
    tick(b, -6 - i * 3)
    if i < 2:
        P.add('bsn_s', SNEAK[i], b, vel=70 - i * 8)
# end: Dm held, one last creak
P.raw('vc_pizz', [(0, 3, root('Dm', lo=38), 70)], 76)
keys(P, 76, 'Dm', 0, 4, 56, lo=50, part='upiano', roll=.04)
P.add('bsn_s', '-:2 A2:.5 -:.5 D2:1', 76, vel=74)
P.add('flute_s', '-:3 D6:.5 -:.5', 76, vel=56)

F.arch(S, ['bsn_s', 'clar_s', 'flute_s'], 4, 20, 4, depth=8)
F.arch(S, ['bsn_s', 'flute', 'flute_s'], 32, 40, 4, depth=8)
for a, b in ((20, 28), (40, 48), (56, 64)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'upiano'], a, b, 4, depth=7)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
