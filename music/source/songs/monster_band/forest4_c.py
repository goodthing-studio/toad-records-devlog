"""Monster Band 糖果森林 4（番外）「放克的糖块」C 版：「Candy Chunk Funk」 — 112 BPM, E mixolydian, 4/4, 73 bars (~2:42).

2026-11-16, written by hand (not the _forest / _town generators; see city2_c). The forest band plays funk on acoustic
instruments - the bonus stage:

  * THE CLAVI RIFF: the marimba plays a 16th-note funk riff like a clavinet ("E - - G# - A B - D - - B - A G# -"),
    moving with the chord. It opens the song alone and never stops.
  * FUNK DRUMS: kick on 1, the 'a' of 2 and the '&' of 3, a hard snare on 2 & 4 with ghost notes, 16th hats,
    cowbell ON the beat in the chorus. Nylon guitar 'chicken scratch' (muted chops) on the '&'s, soft.
  * The hook: flute + clarinet in octaves, short-short-rest-LONG stabs (A - D - E - E / A - D - B7sus - B7).
  * Form: riff intro, groove, verse (flute licks), chorus, verse, chorus, marimba solo, breakdown (call / answer
    flute <-> guitar), last chorus, vamp-out on the riff, three hits, an E9 that rings.
  * No brass, no sax. All CC0 / public domain.

  bars   section    lvl
  0-3    intro       0   the riff alone; hats from bar 2
  4-7    groove      1   + drums, bass, guitar chops
  8-15   verse       1   flute licks over the vamp
  16-23  chorus      2   the hook, cowbell, claps
  24-31  verse2      1   + clarinet answers
  32-39  chorus2     2
  40-47  solo        1   the marimba solos (pentatonic runs) over the vamp
  48-55  breakdown   1   bass + drums + claps; flute calls, guitar answers
  56-63  chorus3     2   everything
  64-71  vamp        2   the riff + the hook's first half twice, the last bars get lighter, three hits in bar 71
  72     end         2   E9 rings

Run:  python3 render.py monster_band/forest4_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._forest import hand_perc
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, tr

F.EP = 'piano'
BPM = 112
VERSE_CH = ['E7', 'E7', 'A7', 'A7', 'E7', 'E7', 'B7sus', 'B7']
CHORUS_CH = ['A', 'D', 'E7', 'E7', 'A', 'D', 'B7sus', 'B7']
PLAN = ([('intro', 'E7')] * 4 + [('groove', c) for c in ['E7', 'E7', 'A7', 'B7']]
        + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('solo', c) for c in VERSE_CH] + [('breakdown', c) for c in VERSE_CH]
        + [('chorus3', c) for c in CHORUS_CH] + [('vamp', c) for c in CHORUS_CH[:4] * 2] + [('end', 'E9')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'solo': 1, 'breakdown': 1,
         'chorus3': 2, 'vamp': 2, 'end': 2}
# which part sings in each section (the rhythm prototype's melody-led chart follows it; None = no tune, use the groove)
LEAD = {'verse': 'flute', 'verse2': 'flute', 'chorus': 'flute', 'chorus2': 'flute', 'chorus3': 'flute', 'vamp': 'flute',
        'solo': 'marimba', 'breakdown': ('flute', 'nyl_m'), 'groove': None}
N = len(PLAN)
assert N == 73, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest4-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Candy Chunk Funk')
P = Pen(S, 8116)
F.add_band(S, P)
S.dyn[0] = 0.0                      # v1: the riff-alone intro was 13 dB under the verse
S.part('nylon', I.nylon_guitar(ring=0.6), db=-12, pan=0.34, verb=0.14, hp=150, peq=[(900, -2, 1.0)])   # muted chops
S.part('nyl_m', I.nylon_guitar(), db=-6, pan=-0.2, verb=0.2, hp=90, peq=[(900, -2, 1.0)])             # the guitar's answers
S.part('bass', I.upright_bass(), db=1, pan=0, verb=0.05, hp=35)
S.part('hp', hand_perc(), db=-15, pan=0.28, verb=0.14)
S.part('clap', I.vcsl_perc(), db=-17, pan=-0.22, verb=0.16)
S.parts['marimba']['db'] = -9
P.feel.update(nylon='pluck', nyl_m='pluck', hp='tight', clap='tight')
n = P.n

RIFF = 'E4:.25 -:.5 G#4:.25 -:.25 A4:.25 B4:.25 -:.25 D5:.25 -:.5 B4:.25 -:.25 A4:.25 G#4:.25 -:.25'
SHIFT = {'E7': 0, 'E9': 0, 'A7': 5, 'A': 5, 'D': -2, 'B7sus': 7, 'B7': 7}
HOOK = ['E5:.25 -:.25 C#5:.25 E5:.25 -:.5 A5:.5 G5:1 E5:1',      # A
        'F#5:.25 -:.25 D5:.25 F#5:.25 -:.5 A5:.5 B5:1 A5:1',     # D
        'G#5:.5 B5:.5 -:.5 D6:.5 B5:.5 G#5:.5 E5:1',             # E7
        'E5:2 -:1 B4:.5 D5:.5',                                  # E7
        'E5:.25 -:.25 C#5:.25 E5:.25 -:.5 A5:.5 G5:1 E5:1',      # A
        'F#5:.25 -:.25 D5:.25 F#5:.25 -:.5 A5:.5 B5:1 A5:1',     # D
        'E5:.5 F#5:.5 A5:.5 B5:.5 -:.5 A5:.5 F#5:1',             # B7sus
        'D#5:1 F#5:1 A5:1 B5:1']                                 # B7
VERSE = ['B4:.5 D5:.5 E5:1 -:2', '-:2 G#5:.5 E5:.5 D5:.5 B4:.5', 'C#5:.5 E5:.5 G5:1 -:2', '-:2 A5:.5 G5:.5 E5:.5 C#5:.5',
         'B4:.5 D5:.5 E5:1 G#5:1 E5:1', 'D5:.5 B4:.5 G#4:.5 E4:.5 -:2', 'A4:.5 B4:.5 E5:1 F#5:1 A5:1', 'B5:2 -:2']
V2_ANS = {0: '-:2 G#4:.5 B4:.5 D5:1', 2: '-:2 C#5:.5 E5:.5 G5:1', 5: '-:2 E5:.5 G#5:.5 B5:1'}
SOLO = ['E5:.25 G5:.25 A5:.25 B5:.25 D6:.5 B5:.5 A5:.5 G5:.5 E5:1', 'G5:.25 A5:.25 G5:.25 E5:.25 D5:.5 E5:.5 G5:1 -:1',
        'A5:.25 C#6:.25 E6:.25 C#6:.25 A5:.5 G5:.5 E5:1 -:1', 'E6:.5 D6:.5 C#6:.5 A5:.5 G5:1 E5:1',
        'B5:.25 A5:.25 G5:.25 E5:.25 D5:.5 E5:.5 G5:.5 A5:.5 B5:1', 'D6:.5 B5:.5 A5:.5 G5:.5 E5:2',
        'F#5:.25 A5:.25 B5:.25 E6:.25 B5:.5 A5:.5 F#5:1 E5:1', 'D#5:.5 F#5:.5 A5:.5 B5:.5 D#6:2']
CALL = ['E5:.25 G5:.25 A5:.5 B5:1 -:2', '-:2 B4:.25 A4:.25 G4:.5 E4:1']
check_bars([RIFF] + HOOK + VERSE + list(V2_ANS.values()) + SOLO + CALL)


def riff(b, sym, v=0, only=None):
    m = tr(P, RIFF, SHIFT.get(sym, 0))
    P.add('marimba', m, b, vel=clip(70 + v))


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    r = P.r
    if kind == 'funk':
        ev += [(0, .5, 'kick', clip(110 + v)), (1.75, .25, 'kick', clip(84 + v)), (2.5, .5, 'kick', clip(92 + v))]
        ev += [(1, .5, 'snare', clip(102 + v)), (3, .5, 'snare', clip(106 + v))]
        ev += [(s, .25, 'snare', r.randint(14, 26)) for s in (0.75, 2.25, 3.75 if pos != 3 else 3.25)]
        for j in range(16):
            if fill and j >= 12:
                continue
            if pos == 3 and j == 14 and not fill:
                ev.append((3.5, .5, 'hh_open', clip(62 + v)))
                continue
            ev.append((j * .25, .25, 'hh', clip((74 if j % 4 == 0 else 54 if j % 2 == 0 else 28 + r.randint(0, 8)) + v)))
    elif kind == 'hats':
        ev += [(j * .5, .25, 'hh', clip((52 if j % 2 == 0 else 30) + v)) for j in range(8)]
    if fill:
        ev += [(3.25, .25, 'snare', clip(78 + v)), (3.5, .25, 'tom_hi', clip(88 + v)), (3.75, .25, 'tom_lo', clip(98 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def bass(b, sym, v=0):
    r = root(sym, lo=28)
    P.raw('bass', [(0, .45, r, clip(96 + v)), (0.75, .2, r, clip(52 + v)), (1.75, .2, r + 12, clip(72 + v)),
                   (2.5, .45, r + 7, clip(84 + v)), (3, .4, r + 10, clip(76 + v)), (3.5, .4, r + 12, clip(70 + v))], b)


def chops(b, sym, v=0):
    top = voice(sym, 62)[-3:]
    P.raw('nylon', [(k + .5 + i * .006, .12, x, clip(46 + v + P.r.randint(-4, 4))) for k in range(4) for i, x in enumerate(top)], b)


def claps(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(78 + v)), (3, .5, 'clap', clip(82 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro: the riff alone
    riff(i, 'E7', v=12 + i * 2)
    if i >= 2:
        kit(i, 'hats', v=-4 + i * 2)
        bass(i, 'E7', -14 + i * 3)        # v2: the riff alone was 10-13 dB under the verse (the marimba is capped at 84)
P.raw('drums', [(3 + j * .25, .25, 'snare', 50 + j * 12) for j in range(4)], 3)
for i in range(4):                       # groove
    b = 4 + i
    riff(b, CH[b], v=-2)
    kit(b, 'funk', i, v=-4, crash=94 if i == 0 else 0, fill=i == 3)
    bass(b, CH[b], -4)
    chops(b, CH[b], -4)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        riff(b, CH[b], v=v - 4)
        kit(b, 'funk', i % 4, v=v - 4, fill=i == 7)
        bass(b, CH[b], v)
        chops(b, CH[b], v)
        wind(P, 'flute', VERSE[i], b, clip(70 + v))
        if answers and i in answers:
            wind(P, 'clar', answers[i], b, clip(62 + v))


def chorus(b0, v=0):
    for i in range(8):
        b = b0 + i
        riff(b, CH[b], v=v - 8)
        kit(b, 'funk', i % 4, v=v, crash=(104 + v) if i in (0, 4) else 0, fill=i == 7)
        bass(b, CH[b], v + 4)
        chops(b, CH[b], v)
        claps(b, v)
        P.raw('hp', [(k, .25, 'cowbell', clip((72 if k == 0 else 60) + v)) for k in range(4)], b)   # cowbell ON the beat
        wind(P, 'flute', HOOK[i], b, clip(86 + v))
        wind(P, 'clar', HOOK[i], b, clip(72 + v), octave=-1)
        keys(P, b, CH[b], 0, .4, 66 + v, lo=57, top=True, part='piano')


verse(8)
chorus(16)
verse(24, V2_ANS, v=2)
chorus(32, v=3)
for i in range(8):                       # the marimba solo
    b = 40 + i
    kit(b, 'funk', i % 4, v=-4, fill=i == 7)
    bass(b, CH[b], 0)
    chops(b, CH[b], 2)
    P.add('marimba', SOLO[i], b, vel=76 + (i // 4) * 4)
    keys(P, b, CH[b], 0, 1.6, 52, part='piano')
for i in range(8):                       # breakdown: bass + drums + claps; flute calls, guitar answers
    b = 48 + i
    kit(b, 'funk', i % 4, v=-8 + i, fill=i == 7)
    bass(b, CH[b], -2 + i)
    claps(b, -6 + i)
    if i % 2 == 0:
        wind(P, 'flute', tr(P, CALL[0], SHIFT[CH[b]] if SHIFT[CH[b]] <= 5 else SHIFT[CH[b]] - 12), b, 76)
    else:
        P.add('nyl_m', tr(P, CALL[1], SHIFT[CH[b]] if SHIFT[CH[b]] <= 5 else SHIFT[CH[b]] - 12), b, vel=80)
chorus(56, v=6)
for i in range(8):                       # vamp-out
    b = 64 + i
    lighter = i >= 5
    riff(b, CH[b], v=-2 if not lighter else 0)
    if i < 7:
        kit(b, 'funk', i % 4, v=4 if not lighter else -4 - (i - 5) * 4, crash=106 if i == 0 else 0)
        bass(b, CH[b], 4 if not lighter else -4)
        chops(b, CH[b], 0)
        claps(b, 0 if not lighter else -10)
        wind(P, 'flute', HOOK[i % 4], b, 86 if not lighter else 74)
        wind(P, 'clar', HOOK[i % 4], b, 72 if not lighter else 62, octave=-1)
for beat, vv in ((0, 102), (1.5, 106), (3, 114)):    # bar 71: three hits
    P.raw('drums', [(beat, .5, 'kick', min(127, vv + 8)), (beat, .5, 'snare', vv)], 71)
    P.raw('bass', [(beat, .4, root('E7', lo=28), min(96, vv))], 71)
    keys(P, 71, 'E7', beat, .35, vv - 12, lo=57, top=True, part='piano')
    P.raw('clap', [(beat, .5, 'clap', vv - 18)], 71)
wind(P, 'flute', 'E5:.5 -:1 G#5:.5 -:1 B5:.5 -:.5', 71, 90)
# end: E9 rings
P.raw('drums', [(0, .5, 'kick', 112), (0, 1, 'crash', 108)], 72)
P.raw('bass', [(0, 4, root('E9', lo=28), 92)], 72)
keys(P, 72, 'E9', 0, 4, 84, lo=57, top=True, part='piano', roll=.02)
P.raw('nyl_m', [(k * .03, 4, x, 66) for k, x in enumerate([40, 47, 52, 56, 62, 66])], 72)
wind(P, 'flute', 'F#5:4', 72, 84)
wind(P, 'clar', 'D5:4', 72, 70)
P.add('marimba', 'E5:.25 G#5:.25 B5:.25 D6:.25 F#6:3', 72, vel=70)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['flute', 'flute_s', 'marimba'], 8, 16, 4, depth=8)
F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s'], 24, 32, 4, depth=8)
F.arch(S, ['marimba'], 40, 48, 4, depth=8)
for a, b in ((16, 24), (32, 40), (56, 64)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'piano'], a, b, 4, depth=7)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
