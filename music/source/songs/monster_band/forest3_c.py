"""Monster Band 糖果森林 3（Boss）「萤火虫出来跳舞了」C 版：「Firefly Dance」 — 118 BPM, A minor, 4/4, 76 bars (~2:41).

2026-11-16, written by hand (not the _forest / _town generators; see city2_c). Night in the candy forest, the fireflies
dance, the forest's boss waits in the clearing. Its own identity:

  * THE TRESILLO: kick and bass on 3+3+2 ("DUM - - DUM - - DUM -", beats 1, the '&' of 2, 4) under claps on 2 & 4:
    a dance that leans forward. Fireflies blink on the glockenspiel at random 16ths.
  * Spanish-tinged minor: the verse is the Andalusian cadence (Am G F E) with a real nylon guitar singing the tune;
    the chorus (Dm Am E7 Am / F G E7 Am) has the hook on flute + glockenspiel in the tresillo's own rhythm
    ("TAA - TAA - ta").
  * THE BOSS DUEL (S.boss_bar): call bars = bassoon + clarinet staccato in the tresillo (long bass, kick on 1
    and 3 only); answer bars = the band on every beat. Victory chorus ends in A MAJOR.
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   fireflies (glock) + guitar arpeggio, the tresillo on the bass from bar 2
  4-11   verse      1   nylon guitar tune over the Andalusian cadence
  12-15  pre        1   clarinet climbs, snare grows
  16-23  chorus     2   flute + glock hook, marimba, guitar strums the tresillo
  24-31  verse2     1   guitar, the flute answers
  32-35  pre2       1
  36-43  chorus2    2   + clarinet low
  44-51  ride       1   the guitar dances alone over the cadence
  52-55  break      0   the boss appears (bassoon)
  56-63  boss       2   call / answer
  64-71  victory    2   the chorus, last chord A major
  72-74  tag        2   D - E - A
  75     end        2   A held

Run:  python3 render.py monster_band/forest3_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._forest import hand_perc
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 118
VERSE_CH = ['Am', 'G', 'F', 'E', 'Am', 'G', 'F', 'E']
CHORUS_CH = ['Dm', 'Am', 'E7', 'Am', 'F', 'G', 'E7', 'Am']
PLAN = ([('intro', c) for c in ['Am', 'Am', 'Am', 'E']] + [('verse', c) for c in VERSE_CH]
        + [('pre', c) for c in ['Dm', 'E', 'Dm', 'E']] + [('chorus', c) for c in CHORUS_CH]
        + [('verse2', c) for c in VERSE_CH] + [('pre2', c) for c in ['Dm', 'E', 'Dm', 'E']] + [('chorus2', c) for c in CHORUS_CH]
        + [('ride', c) for c in VERSE_CH] + [('break', c) for c in ['Am', 'F', 'Dm', 'E']]
        + [('boss', c) for c in ['Am', 'Am', 'Dm', 'Dm', 'F', 'F', 'E', 'E']]
        + [('victory', c) for c in CHORUS_CH[:7] + ['A']] + [('tag', c) for c in ['D', 'E', 'A']] + [('end', 'A')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2, 'ride': 1, 'break': 0,
         'boss': 2, 'victory': 2, 'tag': 2, 'end': 2}
# which part sings in each section (the rhythm prototype's melody-led chart follows it; None = no tune, use the groove)
LEAD = {'verse': 'nylon', 'verse2': 'nylon', 'ride': 'nylon', 'pre': 'clar', 'pre2': 'clar', 'chorus': 'flute',
        'chorus2': 'flute', 'victory': 'flute', 'tag': 'flute'}
N = len(PLAN)
assert N == 76, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest3-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Firefly Dance')
S.boss_bar = SEC.index('boss')
P = Pen(S, 7116)
F.add_band(S, P)
S.dyn[0] = -3.0
S.part('nylon', I.nylon_guitar(), db=-4, pan=-0.12, verb=0.2, hp=80, peq=[(900, -2, 1.0)])        # the tune
S.part('strum', I.nylon_guitar(), db=-11, pan=0.32, verb=0.2, hp=120, peq=[(900, -2, 1.0)])       # the strums
S.part('bass', I.upright_bass(), db=0, pan=0, verb=0.06, hp=35)
S.part('hp', hand_perc(), db=-15, pan=0.28, verb=0.14)
S.part('clap', I.vcsl_perc(), db=-17, pan=-0.22, verb=0.16)
S.part('glock', I.glock(), db=-18, pan=0.34, verb=0.34, lp=6500, peq=[(3000, -4, 1.0)])
S.parts['vibes']['db'] = -7
P.feel.update(nylon='pluck', strum='pluck', hp='tight', clap='tight', glock='pluck')
n = P.n

# ------------------------------------------------------------------ melodies (A minor)
VERSE = ['E5:.5 F5:.5 E5:.5 D5:.5 C5:1 B4:1', 'D5:.5 E5:.5 D5:.5 C5:.5 B4:1 A4:1', 'C5:.5 D5:.5 C5:.5 B4:.5 A4:2',
         'G#4:1 B4:1 E5:2', 'A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 C5:.5 B4:1', 'B4:.5 C5:.5 D5:1 G5:2',
         'A5:1 G5:.5 F5:.5 E5:1 D5:1', 'E5:3 -:1']
V_ANS = {1: '-:2 B5:.5 A5:.5 G5:1', 3: '-:2 B5:.5 G#5:.5 E5:1', 5: '-:2 D6:.5 B5:.5 G5:1', 7: '-:3 E5:.5 G#5:.5'}
PRE = ['D5:.5 F5:.5 A5:.5 D6:.5 A5:.5 F5:.5 D5:1', 'E5:.5 G#5:.5 B5:.5 E6:.5 B5:.5 G#5:.5 E5:1',
       'F5:.5 A5:.5 D6:.5 F6:.5 D6:.5 A5:.5 F5:1', 'G#5:1 B5:1 D6:1 E6:1']
HOOK = ['A5:1.5 F5:1.5 D5:1',                    # Dm    TAA - TAA - ta (the tresillo, sung)
        'E5:1.5 C5:1.5 A4:1',                    # Am
        'G#4:.5 B4:.5 D5:.5 E5:.5 G#5:1 B5:1',   # E7
        'A5:3 -:1',                              # Am
        'C6:1.5 A5:1.5 F5:1',                    # F
        'D6:1.5 B5:1.5 G5:1',                    # G
        'E6:.5 D6:.5 B5:.5 G#5:.5 E5:1 D5:1',    # E7
        'C5:.5 E5:.5 A5:3']                      # Am
RIDE = ['A4:.5 C5:.5 E5:.5 A5:.5 G5:.5 E5:.5 C5:1', 'B4:.5 D5:.5 G5:.5 B5:.5 A5:.5 G5:.5 D5:1',
        'A4:.5 C5:.5 F5:.5 A5:.5 G5:.5 F5:.5 C5:1', 'B4:.5 G#4:.5 E4:.5 G#4:.5 B4:2',
        'E5:.5 A5:.5 C6:.5 A5:.5 E5:.5 C5:.5 A4:1', 'D5:.5 G5:.5 B5:.5 G5:.5 D5:.5 B4:.5 G4:1',
        'C5:.5 F5:.5 A5:.5 F5:.5 C5:.5 A4:.5 F4:1', 'E4:.5 G#4:.5 B4:.5 E5:.5 G#5:2']
CALL = {'Am': 'A3:1.5 C4:1.5 E4:1', 'Dm': 'D3:1.5 F3:1.5 A3:1', 'F': 'F3:1.5 A3:1.5 C4:1', 'E': 'E3:1.5 G#3:1.5 B3:1'}
TAG = ['F#5:1.5 D5:1.5 A4:1', 'G#5:1.5 E5:1.5 B4:1', 'A5:3 -:1']
check_bars(VERSE + list(V_ANS.values()) + PRE + HOOK + RIDE + list(CALL.values()) + TAG)


# ------------------------------------------------------------------ the tresillo
def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    r = P.r
    if kind in ('dance', 'light'):       # kick 3+3+2, claps / snare 2 & 4
        kv = 0 if kind == 'dance' else -10
        ev += [(0, .5, 'kick', clip(108 + v + kv)), (1.5, .5, 'kick', clip(92 + v + kv)), (3, .5, 'kick', clip(96 + v + kv))]
        ev += [(1, .5, 'snare' if kind == 'dance' else 'side', clip(90 + v)), (3, .5, 'snare' if kind == 'dance' else 'side', clip(94 + v))]
        ev += [(j * .5, .25, 'hh', clip((66 if j % 2 == 0 else 38) + v + kv + r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'call':                 # the boss speaks
        ev += [(0, .5, 'kick', clip(100 + v)), (2, .5, 'kick', clip(90 + v))] + [(k, .25, 'hh_foot', clip(62 + v)) for k in range(4)]
    elif kind == 'answer':               # the band on every beat
        ev += [(k, .5, 'kick', clip((110, 96, 104, 96)[k] + v)) for k in range(4)] + [(1, .5, 'snare', clip(98 + v)), (3, .5, 'snare', clip(102 + v))]
        ev += [(j * .5, .25, 'hh', clip((70 if j % 2 == 0 else 40) + v)) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'pre':
        ev += [(0, .5, 'kick', clip(100 + v)), (1.5, .5, 'kick', clip(86 + v)), (3, .5, 'kick', clip(90 + v))]
        ev += [(j * .5, .25, 'snare', clip(36 + pos * 12 + j * 2 + (12 if j in (2, 6) else 0) + v)) for j in range(8)]
    elif kind == 'break':
        ev += [(0, .5, 'kick', clip(88 + v))] + [(j * .5, .25, 'hh', clip((46 if j % 2 == 0 else 26) + v)) for j in range(8)]
    if fill:
        ev += [(3.25, .25, 'snare', clip(74 + v)), (3.5, .25, 'tom_hi', clip(86 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def bass(b, sym, kind, v=0):
    r = root(sym, lo=28)
    if kind == 'tres':
        P.raw('bass', [(0, 1.3, r, clip(92 + v)), (1.5, 1.3, r + 7, clip(80 + v)), (3, .9, r + 12, clip(84 + v))], b)
    elif kind == 'beats':
        P.raw('bass', [(k, .8, r + (12 if k % 2 else 0), clip((94 if k == 0 else 82) + v)) for k in range(4)], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(80 + v))], b)


def strum(b, sym, kind='tres', v=0):
    vs = voice(sym, 52) + voice(sym, 64)[-2:]
    beats = (0, 1.5, 3) if kind == 'tres' else (0, 1, 2, 3)
    for k in beats:
        down = k in (0, 3, 1, 2)
        P.raw('strum', [(k + i * .014, .45, x, clip((70 if k == 0 else 60) + v - i)) for i, x in enumerate(vs if down else vs[::-1])], b)


def fireflies(b, sym, k=2, v=0):
    t = voice(sym, 79)
    for _ in range(k):
        s = P.r.choice([1, 3, 5, 6, 7, 9, 11, 13, 14, 15])
        P.raw('glock', [(s / 4, .5, P.r.choice(t), clip(44 + v + P.r.randint(-4, 4)))], b)


def handp(b, v=0):
    P.raw('hp', [(1, .5, 'tamb', clip(66 + v)), (3, .5, 'tamb', clip(70 + v))]
          + [(j * .25, .25, 'cabasa', clip((44 if j % 4 == 0 else 24) + v)) for j in range(16)], b)


def claps(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(80 + v)), (3, .5, 'clap', clip(84 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro: fireflies and the guitar
    b = i
    fireflies(b, CH[b], 3, v=-2)
    P.raw('nylon', [(j * .5, .6, x, clip(56 + i * 3 + (8 if j % 3 == 0 else 0))) for j, x in
                    enumerate((voice(CH[b], 57) * 3)[:8])], b)
    if i >= 2:
        bass(b, CH[b], 'tres', -16 + i * 3)
P.raw('drums', [(2 + j * .25, .25, 'snare', 34 + j * 9) for j in range(8)], 3)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        kit(b, 'light', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], 'tres', v)
        keys(P, b, CH[b], 0, 1.4, 54 + v, part='piano', roll=.02)
        keys(P, b, CH[b], 1.5, 1.4, 48 + v, part='piano')
        P.add('nylon', VERSE[i], b, vel=clip(76 + v))
        claps(b, v - 12)
        if i % 2 == 1:
            fireflies(b, CH[b], 1, v - 6)
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, clip(60 + v), octave=-1)


def pre(b0, v=0):
    for i in range(4):
        b = b0 + i
        kit(b, 'pre', i, v=v)
        bass(b, CH[b], 'tres', v - 6 + i * 3)
        strum(b, CH[b], 'tres', v - 8 + i * 3)
        wind(P, 'clar', PRE[i], b, 64 + i * 5, octave=-1)


def chorus(b0, v=0, low=False, major_end=False):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'dance', i % 4, v=v, crash=(102 + v) if i in (0, 4) else 0, fill=i == 7 and not major_end)
        bass(b, sym, 'tres', v + 4)
        strum(b, sym, 'tres', v)
        claps(b, v)
        handp(b, v - 4)
        h = HOOK[i] if not (major_end and i == 7) else 'C#5:.5 E5:.5 A5:3'
        wind(P, 'flute', h, b, clip(84 + v), octave=-1)
        P.add('glock', h, b, vel=clip(50 + v), octave=1)    # the glock's recordings start at G5
        P.add('marimba', h, b, vel=clip(62 + v), octave=-1)
        if low:
            wind(P, 'clar', h, b, clip(66 + v), octave=-2)
        fireflies(b, sym, 1, v - 4)


verse(4)
pre(12)
chorus(16)
verse(24, V_ANS, v=2)
pre(32, v=2)
chorus(36, v=3, low=True)
for i in range(8):                       # ride: the guitar dances alone
    b = 44 + i
    kit(b, 'dance', i % 4, v=-6, fill=i == 7)
    bass(b, CH[b], 'tres', -2)
    strum(b, CH[b], 'tres', -10)
    claps(b, -6)
    P.add('nylon', RIDE[i], b, vel=78 + (i // 4) * 4)
for i in range(4):                       # break: the boss appears
    b = 52 + i
    kit(b, 'break', v=-2)
    bass(b, CH[b], 'long', -14)
    keys(P, b, CH[b], 0, 3.8, 48, part='piano', roll=.03)
    fireflies(b, CH[b], 2, -6)
    if i >= 2:
        P.add('bsn_s', CALL[CH[b] if CH[b] in CALL else 'Am'], b, vel=62 + (i - 2) * 6, octave=-1)
P.raw('drums', [(2 + j * .25, .25, 'snare', 34 + j * 9) for j in range(8)], 55)
for q in range(4):                       # BOSS: call / answer
    c, a = 56 + 2 * q, 57 + 2 * q
    sym = CH[c]
    kit(c, 'call', v=q * 2, crash=104)
    bass(c, sym, 'long', q * 2)
    keys(P, c, sym, 0, 3.8, 56 + q * 3, lo=50, part='piano')
    P.add('bsn_s', CALL[sym], c, vel=84 + q * 3, octave=-1)
    P.add('clar_s', CALL[sym], c, vel=74 + q * 3, octave=1)
    kit(a, 'answer', v=4 + q * 2, fill=q == 3)
    bass(a, sym, 'beats', 4 + q * 2)
    strum(a, sym, 'beats', q * 2)
    claps(a, 4 + q * 2)
chorus(64, v=6, low=True, major_end=True)
for i in range(3):                       # tag: D - E - A (A major)
    b = 72 + i
    kit(b, 'dance', i, v=6, crash=110 if i == 0 else 0)
    bass(b, CH[b], 'tres', 8)
    strum(b, CH[b], 'tres', 6)
    claps(b, 6)
    wind(P, 'flute', TAG[i], b, 92, octave=-1)
    P.add('glock', TAG[i], b, vel=58, octave=1)
    wind(P, 'clar', TAG[i], b, 74, octave=-2)
# end: A major, held
P.raw('drums', [(0, .5, 'kick', 116), (0, .5, 'snare', 100), (0, 1, 'crash', 112)], 75)
P.raw('bass', [(0, 4, root('A', lo=28), 92)], 75)
keys(P, 75, 'A', 0, 4, 88, lo=57, top=True, part='piano', roll=.02)
P.raw('strum', [(k * .02, 4, x, 72) for k, x in enumerate(voice('A', 52) + voice('A', 64))], 75)
wind(P, 'flute', 'A5:4', 75, 88, octave=-1)
P.add('glock', 'A5:.5 C#6:.5 E6:3', 75, vel=56)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['nylon', 'piano'], 4, 12, 4, depth=8)
F.arch(S, ['nylon', 'piano', 'flute', 'flute_s'], 24, 32, 4, depth=8)
F.arch(S, ['nylon'], 44, 52, 4, depth=8)
for a, b in ((16, 24), (36, 44), (64, 72)):
    F.arch(S, ['flute', 'flute_s', 'marimba', 'clar', 'clar_s', 'strum'], a, b, 4, depth=7)
F.hairpin(S, ['drums', 'bass', 'strum', 'clar', 'clar_s'], 12, 16, -6, 6)
F.hairpin(S, ['drums', 'bass', 'strum', 'clar', 'clar_s'], 32, 36, -4, 6)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
