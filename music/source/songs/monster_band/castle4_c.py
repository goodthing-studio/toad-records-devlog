"""Monster Band 静音城堡 4（番外）「回家的路」C 版：「The Road Home」 — 126 BPM, G major -> A, 4/4, 81 bars (~2:40).

2026-11-16, written by hand (not the _castle / _town generators; see city2_c). The last song of the game: the band
rides home through every world it saved. A happy galop:

  * THE GALOP: snare 8ths like hooves and wheels (2 and 4 accented), kick on 1 and 3, an upright piano oom-pah,
    plucked violins on 2 and 4. A whistle like a little train at the start and before the last key change.
  * Clarinet sings the verse; the chorus is flute + clarinet in thirds ("da-da DAA da-da DAA").
  * THE MEMORIES (bars 37-44): the road passes the other worlds and each one waves - the town's soul-pop cell
    (city 2), the meadow's yawn (forest 1), the cabin's lullaby (night 1), the reef's arpeggio (sea 2), the toy's
    "do-re-MI SOL MI" (city 1) - each quoted for a bar in this song's key, on the instrument that sang it there.
  * A quiet bridge (almost home), then the chorus a whole tone up (A) twice, the second time everything; a coda
    of band hits; the last chord rings.
  * No brass, no sax, no GM. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   the train whistle, hooves (snare 8ths soft), piano from bar 2
  4-7    groove     1   the galop, bass, pizzicato
  8-15   verse      1   clarinet, flute answers
  16-23  chorus     2   flute + clarinet thirds
  24-27  inter      1   piano + pizzicato
  28-35  verse2     1   clarinet + xylophone sparkles
  36-43  chorus2    2
  44-51  memories   1   the other worlds wave, one bar each
  52-59  bridge     0   almost home: vibes, flute long notes; the hooves come back in the last two bars
  60-67  chorus3    2   in A
  68-75  home       2   in A, everything
  76-79  coda       2   band hits
  80     end        2   A held

Run:  python3 render.py monster_band/castle4_c
"""
import glob, os
from engine import Song, Kit, Sampler, one_shots, LIBS
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, tr, diatonic

F.EP = 'piano'
BPM = 126
VERSE_CH = ['G', 'C', 'D7', 'G', 'Em', 'Am', 'D7', 'G']
CHORUS_CH = ['C', 'G', 'D', 'G', 'C', 'G', 'A7', 'D7']
UP_CH = ['D', 'A', 'E', 'A', 'D', 'A', 'B7', 'E7']
PLAN = ([('intro', c) for c in ['G', 'G', 'C', 'D7']] + [('groove', c) for c in ['G', 'C', 'D7', 'G']]
        + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH] + [('inter', c) for c in ['G', 'C', 'D7', 'G']]
        + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('memories', c) for c in ['C', 'C', 'C', 'D', 'Em', 'Am', 'D', 'D7']]
        + [('bridge', c) for c in ['Em', 'C', 'G', 'D', 'Em', 'C', 'Asus', 'A7']]
        + [('chorus3', c) for c in UP_CH] + [('home', c) for c in UP_CH] + [('coda', c) for c in ['D', 'E7', 'A', 'A']] + [('end', 'A')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'chorus2': 2, 'memories': 1, 'bridge': 0,
         'chorus3': 2, 'home': 2, 'coda': 2, 'end': 2}
LEAD = {'verse': 'clar', 'verse2': 'clar', 'chorus': 'flute', 'chorus2': 'flute', 'chorus3': 'flute', 'home': 'flute',
        'memories': ('flute', 'marimba', 'pmel', 'xylo', 'clar'), 'bridge': 'flute', 'groove': None, 'inter': None}
N = len(PLAN)
assert N == 81, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
G_MAJ = (7, 9, 11, 0, 2, 4, 6)
A_MAJ = (9, 11, 1, 2, 4, 6, 8)

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
RENDER['shelf'] = (6000, 3.0)      # v2: air -30.4
S = Song('castle4-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='The Road Home')
P = Pen(S, 20116)
F.add_band(S, P)
S.dyn[0] = -4.5                     # v2: the bridge / intro were only 3 dB under the verse


def whistle():
    fs = sorted(glob.glob(os.path.join(LIBS, 'virtuosity-drums/Samples/perc/mid/whistle/*.wav')))
    long_ = [(os.path.relpath(f, LIBS), 'a', i) for i, f in enumerate(fs) if 'Long' in f]
    short = [(os.path.relpath(f, LIBS), 'a', i) for i, f in enumerate(fs) if 'Short' in f]
    return Kit({'toot': (Sampler(one_shots(short), ring=0.6, vel_curve=1.0), 0), 'tooot': (Sampler(one_shots(long_), ring=1.5, vel_curve=1.0), 0)})


S.part('stride', I.upright_piano(), db=-8, pan=-0.12, verb=0.24, hp=50, peq=[(800, -2, 0.9)])
S.part('pmel', I.grand_piano(), db=-8, pan=-0.05, verb=0.28, hp=110)
S.part('vn_pizz', I.violins_pizz(), db=-12, pan=0.35, verb=0.24, hp=200)
S.part('xylo', I.xylophone(), db=-13, pan=0.28, verb=0.24, lp=7500, peq=[(3000, -3, 1.0)])
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('train', whistle(), db=-20, pan=0.2, verb=0.3)
S.parts['vibes']['db'] = -8
P.feel.update(stride='pluck', pmel='pluck', vn_pizz='pluck', xylo='pluck', train='tight')
n = P.n

HOOK = ['E5:.5 G5:.5 C6:1 B5:.5 A5:.5 G5:1', 'D5:.5 G5:.5 B5:1 A5:.5 G5:.5 D5:1', 'F#5:.5 A5:.5 D6:1 C6:.5 A5:.5 F#5:1',
        'G5:3 -:1', 'E5:.5 G5:.5 C6:1 D6:.5 E6:.5 C6:1', 'B5:.5 A5:.5 G5:.5 D5:.5 G5:2', 'C#6:.5 B5:.5 A5:.5 G5:.5 E5:1 C#5:1',
        'D5:.5 F#5:.5 A5:.5 C6:.5 D6:2']
VERSE = ['B4:1 D5:1 G5:2', 'E5:1 C5:1 G4:2', 'F#4:.5 A4:.5 C5:.5 D5:.5 F#5:2', 'G5:3 -:1',
         'E5:1 G5:1 B5:2', 'A5:.5 G5:.5 E5:.5 C5:.5 A4:2', 'D5:.5 E5:.5 F#5:.5 A5:.5 C6:2', 'B5:3 -:1']
V_ANS = {1: '-:2 G5:.5 E5:.5 C5:1', 3: '-:2 D6:.5 B5:.5 G5:1', 5: '-:2 C6:.5 A5:.5 E5:1', 7: '-:2 D6:.5 E6:.5 F#6:1'}
MEMORIES = [('marimba', 'E5:.5 G5:.5 -:.5 G5:.5 E5:.5 D5:.5 -:.5 B4:.5'),     # the town at dusk (city 2)
            ('clar', 'G4:1 C5:1 E5:2'),
            ('flute', 'G5:1.5 A5:.5 B5:2'),                                     # the meadow's yawn (forest 1)
            ('flute', 'A5:.5 G5:.5 F#5:.5 D5:.5 A5:2'),
            ('pmel', 'B4:1 D5:.5 F#5:1.5 E5:1'),                                 # the cabin's lullaby (night 1)
            ('pmel', 'C5:1 E5:.5 A5:1.5 G5:1'),
            ('marimba', 'A4:.5 D5:.5 F#5:.5 D5:.5 A5:1.5 F#5:.5'),               # the reef's arpeggio (sea 2)
            ('xylo', 'D5:.5 E5:.5 F#5:1 A5:1 C6:1')]                             # the toy's do-re-MI SOL MI (city 1)
BRIDGE = ['B4:4', 'C5:2 E5:2', 'D5:2 B4:2', 'A4:2 F#5:2', 'G5:4', 'E5:2 G5:2', 'A5:2 D5:2', 'C#5:2 E5:2']
check_bars(HOOK + VERSE + list(V_ANS.values()) + [m for _, m in MEMORIES] + BRIDGE)


def galop(b, pos=0, v=0, crash=0, fill=False, soft=False):
    ev = [(0, .5, 'kick', clip((98 if soft else 106) + v)), (2, .5, 'kick', clip((86 if soft else 94) + v))]
    for j in range(8):                   # hooves: snare 8ths, 2 and 4 accented, 1 and 3 medium
        if fill and j >= 6:
            continue
        acc = 84 if j in (2, 6) else 64 if j in (0, 4) else 42
        ev.append((j * .5, .25, 'snare', clip(acc - (16 if soft else 0) + v + P.r.randint(-3, 3))))
    if fill:
        ev += [(3, .25, 'snare', clip(84 + v)), (3.25, .25, 'tom_hi', clip(84 + v)), (3.5, .25, 'tom_hi', clip(88 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def oompah(b, sym, v=0):
    r = root(sym, lo=31)
    f = r + 7 if r + 7 <= 43 else r - 5
    ev = []
    for k in range(4):
        if k % 2 == 0:
            low = r if k == 0 else f
            ev += [(k, .45, low, clip(78 + v)), (k, .45, low + 12, clip(68 + v))]
        else:
            ev += [(k + i * .005, .35, x, clip(60 + v - i)) for i, x in enumerate(voice(sym, 53))]
    P.raw('stride', ev, b)
    P.raw('bass', [(0, .9, r, clip(86 + v)), (2, .9, f, clip(76 + v))], b)


def pizz(b, sym, v=0):
    P.raw('vn_pizz', [(k, .4, x, clip(62 + v)) for k in (1, 3) for x in voice(sym, 62)[-2:]], b)


def toot(b, v=0):
    P.raw('train', [(0, .25, 'toot', clip(70 + v)), (.5, .25, 'toot', clip(64 + v)), (1, 1.5, 'tooot', clip(72 + v))], b)


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ================================================================== the song
for i in range(4):                       # intro: the train
    galop(i, i, v=-14 + i * 3, soft=True)
    if i >= 2:
        oompah(i, CH[i], -8)
toot(0, -2)
for i in range(4):                       # groove
    b = 4 + i
    galop(b, i, v=-4, crash=96 if i == 0 else 0, fill=i == 3)
    oompah(b, CH[b], -2)
    pizz(b, CH[b], -2)


def verse(b0, answers=None, sparkle=False, v=0):
    for i in range(8):
        b = b0 + i
        galop(b, i % 4, v=v - 4, soft=True, fill=i == 7)
        oompah(b, CH[b], v - 2)
        wind(P, 'clar', VERSE[i], b, clip(70 + v))
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, clip(62 + v))
        if sparkle and i % 2 == 1:
            P.raw('xylo', [(3.5, .5, voice(CH[b], 79)[-1], 56)], b)    # a sparkle at the end of the bar


def chorus(b0, ch, scale, semis=0, v=0):
    for i in range(8):
        b = b0 + i
        galop(b, i % 4, v=v, crash=(100 + v) if i in (0, 4) else 0, fill=i == 7)
        oompah(b, ch[i], v)
        pizz(b, ch[i], v)
        h = tr(P, HOOK[i], semis)
        wind(P, 'flute', h, b, clip(84 + v))
        wind(P, 'clar', diatonic(P, h, -2, scale), b, clip(70 + v))
        if v >= 6:
            P.add('xylo', h, b, vel=clip(64 + v))


verse(8, V_ANS)
chorus(16, CHORUS_CH, G_MAJ)
for i in range(4):                       # inter
    b = 24 + i
    galop(b, i, v=-6, soft=True, fill=i == 3)
    oompah(b, CH[b], 0)
    pizz(b, CH[b], 2)
verse(28, sparkle=True, v=2)
chorus(36, CHORUS_CH, G_MAJ, v=3)
for i, (part, mel) in enumerate(MEMORIES):   # the other worlds wave
    b = 44 + i
    galop(b, i % 4, v=-6, soft=True, fill=i == 7)
    oompah(b, CH[b], -4)
    if part in ('flute', 'clar'):
        wind(P, part, mel, b, 76)
    else:
        P.add(part, mel, b, vel=74)
for i in range(8):                       # bridge: almost home
    b = 52 + i
    if i < 6:
        keys(P, b, CH[b], 0, 3.8, 50, part='pmel', roll=.03)
        P.raw('bass', [(0, 3.6, root(CH[b], lo=31), 64)], b)
        P.add('vibes', BRIDGE[i], b, vel=46)
        wind(P, 'flute', BRIDGE[i], b, 58 + i * 3)
    else:
        galop(b, i - 4, v=-8 + (i - 6) * 6, fill=i == 7)
        oompah(b, CH[b], -4 + (i - 6) * 4)
        wind(P, 'flute', BRIDGE[i], b, 72)
toot(58, 0)
chorus(60, UP_CH, A_MAJ, semis=2, v=4)
chorus(68, UP_CH, A_MAJ, semis=2, v=8)
for b, hits, sym in ((76, (0, 2), 'D'), (77, (0, 2), 'E7'), (78, (0, 1, 1.5, 3), 'A'), (79, (0,), 'A')):   # coda
    for h in hits:
        P.raw('drums', [(h, .5, 'kick', 108), (h, .5, 'snare', 96)], b)
        P.raw('stride', [(h + i * .005, .4, x, 82) for i, x in enumerate([root(sym, lo=31)] + voice(sym, 53))], b)
        P.raw('bass', [(h, .4, root(sym, lo=31), 90)], b)
wind(P, 'flute', 'F#5:1 -:1 A5:1 -:1', 76, 88)
wind(P, 'flute', 'G#5:1 -:1 B5:1 -:1', 77, 90)
wind(P, 'flute', 'C#6:1 E6:.5 E6:.5 -:1 A5:1', 78, 92)
P.raw('drums', [(0, 1, 'crash', 108)], 79)
toot(79, 4)
# end: A held
P.raw('drums', [(0, .5, 'kick', 110), (0, 1, 'crash', 104)], 80)
P.raw('bass', [(0, 4, root('A', lo=31), 90)], 80)
P.raw('stride', [(k * .03, 4, x, 76) for k, x in enumerate([33, 45] + voice('A', 55))], 80)
wind(P, 'flute', 'A5:4', 80, 86)
wind(P, 'clar', 'E5:4', 80, 72)
P.add('xylo', 'A5:.25 C#6:.25 E6:.25 A6:3.25', 80, vel=72)

F.arch(S, ['clar', 'clar_s', 'flute', 'flute_s'], 8, 16, 4, depth=8)
F.arch(S, ['clar', 'clar_s'], 28, 36, 4, depth=8)
for a, b in ((16, 24), (36, 44), (60, 68), (68, 76)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'xylo'], a, b, 4, depth=7)
pedal_vibes(S)
let_ring(S, N - 1, 7.0, skip=('drums', 'train'))
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
