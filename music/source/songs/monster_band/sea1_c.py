"""Monster Band 泡泡海底 1「阳光够到的地方」C 版：「Sunbeam Shallows」 — 92 BPM, G major, 4/4, 65 bars (~2:50).

2026-11-16, written by hand (not the _sea / _town generators; see city2_c). Shallow water, sun coming through - a Cuban
son. The A version was 80 BPM with no drum kit: I found it slow and without a beat. This one:

  * THE MONTUNO: the piano plays a syncopated two-handed figure on the chord all song (8ths, the '&' of 2 and of 4
    pushed), the identity of the song.
  * SON CLAVE 2-3 on claves; congas play the tumbao (heel-toe, slap on 2, open tones on 4 and its '&'); the guiro
    scrapes 8ths; a soft kick on 1 and 3 keeps the beat for the game; the cowbell (campana) ON the beat in the mambo.
  * The bass plays the tumbao but keeps the root on 1 and 3 (lesson of the A version: the anticipation on the '&' of
    4 alone made beat 1 disappear).
  * Verse: clarinet. Chorus: flute + marimba. The MAMBO: flute and marimba trade a riff, everything plays.
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   montuno + clave, congas from bar 2
  4-11   verse      1   clarinet, tumbao, guiro
  12-19  chorus     2   flute + marimba hook, kick 1 & 3, claps 2 & 4
  20-27  verse2     1   + flute answers
  28-35  chorus2    2
  36-43  mambo      2   flute / marimba riff, cowbell on the beat, everything
  44-47  bridge     0   sunbeams: vibes, conga, clave, piano held
  48-55  chorus3    2
  56-59  tag        2   the hook's last line twice
  60-63  coda       1   the montuno and the clave alone, thinning out
  64     end        1   G held

Run:  python3 render.py monster_band/sea1_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._sea import latin_kit
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 92
VERSE_CH = ['G', 'C', 'D7', 'G', 'Em', 'Am', 'D7', 'G']
CHORUS_CH = ['C', 'D', 'G', 'Em', 'C', 'D', 'G', 'G']
MAMBO_CH = ['G', 'C', 'D7', 'C', 'G', 'C', 'D7', 'D7']
PLAN = ([('intro', c) for c in ['G', 'C', 'D7', 'G']] + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH] + [('mambo', c) for c in MAMBO_CH]
        + [('bridge', c) for c in ['Em', 'C', 'Am', 'D7']] + [('chorus3', c) for c in CHORUS_CH]
        + [('tag', c) for c in ['C', 'D', 'G', 'G']] + [('coda', c) for c in ['G', 'C', 'D7', 'G']] + [('end', 'G')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'mambo': 2, 'bridge': 0, 'chorus3': 2, 'tag': 2,
         'coda': 1, 'end': 1}
LEAD = {'verse': 'clar', 'verse2': 'clar', 'chorus': 'flute', 'chorus2': 'flute', 'chorus3': 'flute', 'tag': 'flute',
        'mambo': ('flute', 'marimba'), 'bridge': 'vibes', 'coda': None}
N = len(PLAN)
assert N == 65, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea1-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Sunbeam Shallows')
P = Pen(S, 13116)
F.add_band(S, P)
S.dyn[0] = -2.0
S.part('bass', I.upright_bass(), db=0, pan=0, verb=0.06, hp=35)
S.part('lat', latin_kit(), db=-11, pan=0.25, verb=0.12)
S.part('clap', I.vcsl_perc(), db=-18, pan=-0.2, verb=0.16)
S.parts['vibes']['db'] = -8
S.parts['piano']['db'] = -9
P.feel.update(lat='tight', clap='tight')
n = P.n

HOOK = ['-:.5 E5:.5 G5:.5 A5:1 G5:.5 E5:1', 'F#5:1.5 A5:.5 D5:2', '-:.5 D5:.5 G5:.5 B5:1 A5:.5 G5:1', 'E5:3 -:1',
        '-:.5 C5:.5 E5:.5 G5:1 A5:.5 C6:1', 'B5:1 A5:1 F#5:1 D5:1', 'G5:1.5 F#5:.5 G5:2', '-:2 D5:.5 E5:.5 F#5:1']
VERSE = ['B4:1 D5:.5 B4:.5 G4:2', 'C5:1 E5:.5 C5:.5 G4:2', 'A4:1 C5:.5 F#4:.5 D4:2', 'G4:3 -:1',
         'E5:1 G5:.5 E5:.5 B4:2', 'C5:1 E5:.5 A5:.5 G5:2', 'F#5:1 E5:.5 D5:.5 C5:1 A4:1', 'G4:3 -:1']
V2_ANS = {1: '-:2 G5:.5 E5:.5 C6:1', 3: '-:2 B5:.5 G5:.5 D5:1', 5: '-:2 A5:.5 E5:.5 C6:1', 7: '-:2 D5:.5 E5:.5 F#5:1'}
MAMBO = ['G5:.5 B5:.5 -:.5 D6:.5 B5:.5 G5:.5 -:1', 'E5:.5 G5:.5 -:.5 C6:.5 G5:.5 E5:.5 -:1',
         'F#5:.5 A5:.5 -:.5 C6:.5 A5:.5 F#5:.5 -:1', 'E5:.5 G5:.5 -:.5 C6:.5 E6:1 -:1']
BRIDGE = ['B4:4', 'C5:2 E5:2', 'A4:2 C5:2', 'D5:2 F#5:2']
check_bars(HOOK + VERSE + list(V2_ANS.values()) + MAMBO + BRIDGE)


def montuno(b, sym, v=0):
    """Two hands on the chord in 8ths: the beat notes low and short, the '&' of 2 and of 4 pushed (accented)."""
    lo, hi = voice(sym, 55), voice(sym, 67)
    ev = []
    for j in range(8):
        t = j * .5
        accent = j == 3                     # v2: the '&' of 4 accent (with the bass anticipation and the tumba) made it sound like beat 1
        notes = hi if j % 2 else lo[-2:]
        vv = (70 if accent else 60 if j % 2 == 0 else 50) + v
        ev += [(t + i * .006, .35, x, clip(vv - i * 2)) for i, x in enumerate(notes)]
    P.raw('piano', ev, b)


def clave(b, v=0):                      # son clave 2-3: two hits in the even bar, three in the odd bar
    hits = (1, 2) if b % 2 == 0 else (0, 1.5, 3)
    P.raw('lat', [(h, .25, 'clave', clip(70 + v)) for h in hits], b)


def congas(b, v=0):                     # tumbao: heel-toe (soft) on 1 and 3, slap on 2, open tones on 4 and its '&'
    P.raw('lat', [(0, .25, 'conga', clip(36 + v)), (.5, .25, 'conga', clip(30 + v)), (1, .25, 'slap', clip(72 + v)),
                  (2, .25, 'conga', clip(36 + v)), (2.5, .25, 'conga', clip(30 + v)), (3, .5, 'conga', clip(72 + v)),
                  (3.5, .5, 'tumba', clip(58 + v)), (0, .5, 'tumba', clip(66 + v))], b)


def guiro(b, v=0):
    P.raw('lat', [(k, .5, 'guiro', clip(44 + v)) for k in range(4)] + [(k + .5, .25, 'guiro_s', clip(32 + v)) for k in range(4)], b)


def kit(b, v=0, crash=0, fill=False, claps=True):
    ev = [(0, .5, 'kick', clip(106 + v)), (2, .5, 'kick', clip(80 + v))]
    if fill:
        ev += [(3, .25, 'tom_hi', clip(80 + v)), (3.25, .25, 'tom_hi', clip(84 + v)), (3.5, .25, 'tom_lo', clip(90 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)
    if claps:
        P.raw('clap', [(1, .5, 'clap', clip(72 + v)), (3, .5, 'clap', clip(76 + v))], b)


def bass(b, sym, nxt, v=0):
    r = root(sym, lo=31)
    nr = root(nxt, lo=31) if nxt else r
    P.raw('bass', [(0, 1.4, r, clip(100 + v)), (1.5, .45, r + 7, clip(64 + v)), (2, .9, r, clip(76 + v)), (3.5, .45, nr, clip(54 + v))], b)


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ================================================================== the song
for i in range(4):                       # intro
    montuno(i, CH[i], -6 + i * 2)
    clave(i, -6)
    if i >= 2:
        congas(i, -6)
        bass(i, CH[i], nxt_of(i), -10)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        montuno(b, CH[b], v - 4)
        clave(b, v - 4)
        congas(b, v - 2)
        guiro(b, v - 4)
        kit(b, v - 8, fill=i == 7, claps=False)
        bass(b, CH[b], nxt_of(b), v)
        wind(P, 'clar', VERSE[i], b, clip(66 + v))
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, clip(62 + v))


def chorus(b0, v=0, bars=range(8)):
    for k, i in enumerate(bars):
        b = b0 + k
        montuno(b, CH[b], v)
        clave(b, v)
        congas(b, v + 2)
        guiro(b, v - 2)
        kit(b, v, crash=(96 + v) if i in (0, 4) else 0, fill=i == 7)
        bass(b, CH[b], nxt_of(b), v + 2)
        wind(P, 'flute', HOOK[i], b, clip(82 + v))
        P.add('marimba', HOOK[i], b, vel=clip(66 + v), octave=-1)


verse(4)
chorus(12)
verse(20, V2_ANS, v=2)
chorus(28, v=3)
for i in range(8):                       # mambo: the riff, cowbell on the beat, everything
    b = 36 + i
    montuno(b, CH[b], 4)
    clave(b, 4)
    congas(b, 6)
    guiro(b, 0)
    kit(b, 4, crash=104 if i in (0, 4) else 0, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 6)
    P.raw('lat', [(k, .25, 'cowbell', 74 if k == 0 else 62) for k in range(4)], b)
    m = MAMBO[i % 4]
    if i % 2 == 0:
        wind(P, 'flute', m, b, 86)
    else:
        P.add('marimba', m, b, vel=80, octave=-1)
    if i >= 4:
        wind(P, 'clar', m, b, 70, octave=-1)
for i in range(4):                       # bridge: sunbeams
    b = 44 + i
    keys(P, b, CH[b], 0, 3.8, 52, part='piano', roll=.03)
    clave(b, -10)
    congas(b, -12)
    P.raw('bass', [(0, 3.6, root(CH[b], lo=31), 66)], b)
    P.add('vibes', BRIDGE[i], b, vel=48)
    wind(P, 'flute', BRIDGE[i], b, 56 + i * 4, octave=1)
P.raw('drums', [(2 + j * .25, .25, 'snare', 34 + j * 9) for j in range(8)], 47)
chorus(48, v=6)
chorus(56, v=6, bars=range(4, 8))       # tag: the last line twice
for i in range(4):                       # coda: the montuno and the clave alone
    b = 60 + i
    montuno(b, CH[b], -2 - i * 3)
    clave(b, -4 - i * 2)
    if i < 2:
        congas(b, -6 - i * 4)
        bass(b, CH[b], nxt_of(b), -6 - i * 4)
# end: G held
P.raw('bass', [(0, 4, root('G', lo=31), 70)], 64)
keys(P, 64, 'G', 0, 4, 64, lo=55, top=True, part='piano', roll=.03)
P.raw('lat', [(0, .25, 'clave', 62), (0, .5, 'tumba', 66)], 64)
wind(P, 'flute', 'D6:4', 64, 66)
P.raw('vibes', [(k * .03, 4, x, 44) for k, x in enumerate([n('B4'), n('D5'), n('G5')])], 64)

F.arch(S, ['clar', 'clar_s', 'piano'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'flute', 'flute_s'], 20, 28, 4, depth=8)
for a, b in ((12, 20), (28, 36), (48, 56)):
    F.arch(S, ['flute', 'flute_s', 'marimba', 'piano'], a, b, 4, depth=7)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
