"""Monster Band 沉睡雪山 3（Boss）「小屋的灯还亮着」C 版：「Cabin Light Samba」 — 98 BPM, B minor, 4/4, 68 bars (~2:47).

2026-11-16, written by hand (not the _snow / _town generators; see city2_c). One window in the snowed-in village is
still lit: inside, the snow band plays a bossa nova, and the mountain's boss is listening.

  * BOSSA NOVA: kick on 1, the '&' of 2, 3 and the '&' of 4 ("DUM . dum DUM . dum"), a cross-stick clave across
    two bars (1, &2, 4 | 2, &3), shaker 8ths with the accent on the beat. The bass answers the kick.
  * The clean jazz guitar comps the syncopations; the flute sings the verse; the chorus hook has the anticipations
    of a bossa tune (each phrase starts on the '&' before the beat), flute + vibes, clarinet a sixth under.
  * THE BOSS DUEL (S.boss_bar): call bars = bassoon + clarinet staccato, long bass, kick on 1 & 3 only;
    answer bars = the band on every beat. The victory chorus ends in B MAJOR (the light wins).
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   guitar + shaker, the clave starts
  4-11   verse      1   flute tune, bossa groove
  12-19  chorus     2   flute + vibes hook, clarinet under, full groove
  20-27  verse2     1   + vibes answers
  28-35  chorus2    2
  36-43  ride       1   jazz guitar solo
  44-47  break      0   the boss appears (bassoon)
  48-55  boss       2   call / answer
  56-63  victory    2   the chorus, last chord B major
  64-66  tag        2   E - F#7 - B
  67     end        2   B6/9 held

Run:  python3 render.py monster_band/night3_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 98
VERSE_CH = ['Bm7', 'E7', 'Am7', 'D7', 'Gmaj7', 'C#m7b5', 'F#7', 'Bm7']
CHORUS_CH = ['Gmaj7', 'F#7', 'Bm7', 'E7', 'Em7', 'A7', 'Dmaj7', 'F#7']
PLAN = ([('intro', c) for c in ['Bm7', 'Bm7', 'Gmaj7', 'F#7']] + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH] + [('ride', c) for c in VERSE_CH]
        + [('break', c) for c in ['Bm7', 'Gmaj7', 'Em7', 'F#7']]
        + [('boss', c) for c in ['Bm7', 'Bm7', 'Em7', 'Em7', 'Gmaj7', 'Gmaj7', 'F#7', 'F#7']]
        + [('victory', c) for c in CHORUS_CH[:7] + ['B']] + [('tag', c) for c in ['E', 'F#7', 'B']] + [('end', 'B6')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'ride': 1, 'break': 0, 'boss': 2, 'victory': 2,
         'tag': 2, 'end': 2}
LEAD = {'verse': 'flute', 'verse2': 'flute', 'chorus': 'flute', 'chorus2': 'flute', 'victory': 'flute', 'tag': 'flute',
        'ride': 'gtr_m'}
N = len(PLAN)
assert N == 68, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night3-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Cabin Light Samba')
S.boss_bar = SEC.index('boss')
P = Pen(S, 11116)
F.add_band(S, P)
S.dyn[0] = -2.0
S.part('bass', I.upright_bass(), db=0, pan=0, verb=0.06, hp=35)
S.parts['vibes']['db'] = -10      # v2: vibes were 42 % of 0.5-2 kHz
S.parts['gtr_c']['db'] = -13      # v2: four-note chords, four per bar: thick
n = P.n

# ------------------------------------------------------------------ melodies (B minor)
VERSE = ['B4:1.5 D5:.5 F#5:2', 'G#5:1 F#5:.5 E5:.5 D5:2', 'A4:1.5 C5:.5 E5:2', 'F#5:1 E5:.5 D5:.5 C5:2',
         'B4:1 D5:1 F#5:1 A5:1', 'G5:1.5 E5:.5 C#5:2', 'A#4:1 C#5:1 E5:1 F#5:1', 'D5:3 -:1']
V2_ANS = {1: '-:2 B5:.5 G#5:.5 E5:1', 3: '-:2 A5:.5 F#5:.5 C5:1', 5: '-:2 B5:.5 G5:.5 E5:1', 7: '-:3 C#5:.5 F#5:.5'}
HOOK = ['-:.5 B4:.5 D5:.5 F#5:1.5 E5:1', 'E5:1.5 C#5:.5 A#4:2', '-:.5 D5:.5 F#5:.5 A5:1.5 G5:1', 'G#5:1.5 E5:.5 D5:2',
        '-:.5 G5:.5 B5:.5 D6:1.5 C#6:1', 'C#6:1.5 A5:.5 G5:2', 'F#5:.5 E5:.5 D5:.5 C#5:.5 D5:2', 'C#5:2 -:2']
RIDE = ['B4:.5 D5:.5 F#5:.5 A5:.5 F#5:1 D5:1', 'G#4:.5 B4:.5 D5:.5 E5:.5 D5:1 B4:1', 'A4:.5 C5:.5 E5:.5 G5:.5 E5:1 C5:1',
        'F#5:.5 E5:.5 D5:.5 C5:.5 A4:2', 'B4:.5 D5:.5 F#5:.5 B5:.5 A5:1 F#5:1', 'G5:.5 E5:.5 C#5:.5 B4:.5 C#5:2',
        'A#4:.5 C#5:.5 E5:.5 F#5:.5 E5:1 C#5:1', 'B4:2 -:2']
CALL = {'Bm7': 'B3:1.5 D4:.5 F#4:2', 'Em7': 'E3:1.5 G3:.5 B3:2', 'Gmaj7': 'G3:1.5 B3:.5 D4:2', 'F#7': 'F#3:1.5 A#3:.5 C#4:2'}
TAG = ['G#5:1.5 E5:1.5 B4:1', 'A#5:1.5 F#5:1.5 C#5:1', 'B5:3 -:1']
check_bars(VERSE + list(V2_ANS.values()) + HOOK + RIDE + list(CALL.values()) + TAG)


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    r = P.r
    if kind in ('bossa', 'bossa_soft'):  # kick 1, &2, 3, &4; cross-stick clave over two bars
        kv = 0 if kind == 'bossa' else -12
        ev += [(0, .5, 'kick', clip(100 + v + kv)), (1.5, .5, 'kick', clip(60 + v + kv)), (2, .5, 'kick', clip(92 + v + kv)), (3.5, .5, 'kick', clip(58 + v + kv))]   # v2: the '&'s were as heavy as the beats (blind test 28 ms off)
        clave = (0, 1.5, 3) if b % 2 == 0 else (1, 2.5)
        ev += [(c, .25, 'side', clip((86 if c in (0, 1, 3) else 76) + v)) for c in clave]
        ev += [(j * .5, .25, 'hh', clip((58 if j % 2 == 0 else 34) + v + kv + r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
        if kind == 'bossa':
            ev += [(1, .5, 'snare', clip(60 + v)), (3, .5, 'snare', clip(64 + v))]   # a soft backbeat under the clave
    elif kind == 'call':
        ev += [(0, .5, 'kick', clip(100 + v)), (2, .5, 'kick', clip(90 + v))] + [(k, .25, 'hh_foot', clip(62 + v)) for k in range(4)]
    elif kind == 'answer':
        ev += [(k, .5, 'kick', clip((108, 94, 102, 94)[k] + v)) for k in range(4)] + [(1, .5, 'snare', clip(98 + v)), (3, .5, 'snare', clip(102 + v))]
        ev += [(j * .5, .25, 'hh', clip((70 if j % 2 == 0 else 40) + v)) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'break':
        ev += [(0, .5, 'kick', clip(86 + v))] + [(j * .5, .25, 'hh', clip((46 if j % 2 == 0 else 26) + v)) for j in range(8)]
    if fill:
        ev += [(3.25, .25, 'snare', clip(72 + v)), (3.5, .25, 'tom_hi', clip(84 + v)), (3.75, .25, 'tom_lo', clip(94 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def shaker(b, v=0):
    P.raw('perc', [(j * .5, .25, 'shk_dn' if j % 2 == 0 else 'shk_up', clip((58 if j % 2 == 0 else 34) + v + P.r.randint(-3, 3))) for j in range(8)], b)


def bass(b, sym, kind, v=0):
    r = root(sym, lo=28)
    if kind == 'bossa':                  # with the kick: root on 1, fifth on the '&' of 2 and on 3, root on the '&' of 4
        P.raw('bass', [(0, 1.4, r, clip(94 + v)), (1.5, .45, r + 7, clip(56 + v)), (2, 1.4, r + 7, clip(84 + v)), (3.5, .45, r, clip(54 + v))], b)
    elif kind == 'beats':
        P.raw('bass', [(k, .8, r + (12 if k % 2 else 0), clip((94 if k == 0 else 82) + v)) for k in range(4)], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(78 + v))], b)


def comp(b, sym, v=0, beats=False):
    vs = voice(sym, 55)
    pos = (0, 1, 2, 3) if beats else ((0.5, 1.5, 2.25, 3.0) if b % 2 == 0 else (0.5, 1.25, 2.5, 3.5))
    for k in pos:
        P.raw('gtr_c', [(k + i * .008, .4, x, clip((64 if k in (0, 2) else 56) + v + P.r.randint(-3, 3))) for i, x in enumerate(vs)], b)


# ================================================================== the song
for i in range(4):                       # intro: guitar and shaker, the clave from bar 2
    b = i
    comp(b, CH[b], -4)
    shaker(b, -8 + i * 2)
    if i >= 2:
        P.raw('drums', [(c, .25, 'side', 80) for c in ((0, 1.5, 3) if b % 2 == 0 else (1, 2.5))], b)
        bass(b, CH[b], 'bossa', -12)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        kit(b, 'bossa_soft', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], 'bossa', v)
        comp(b, CH[b], v)
        shaker(b, v - 4)
        wind(P, 'flute', VERSE[i], b, clip(68 + v))
        if answers and i in answers:
            P.add('vibes', answers[i], b, vel=46)


def chorus(b0, v=0, major_end=False):
    for i in range(8):
        b = b0 + i
        kit(b, 'bossa', i % 4, v=v, crash=(98 + v) if i in (0, 4) else 0, fill=i == 7 and not major_end)
        bass(b, CH[b], 'bossa', v + 4)
        comp(b, CH[b], v + 2)
        shaker(b, v)
        h = HOOK[i] if not (major_end and i == 7) else 'D#5:.5 F#5:.5 B5:3'
        wind(P, 'flute', h, b, clip(82 + v))
        P.add('vibes', h, b, vel=46)
        wind(P, 'clar', h, b, clip(64 + v), octave=-1)
        keys(P, b, CH[b], 0, 1.6, 52 + v, lo=52, part='piano')


verse(4)
chorus(12)
verse(20, V2_ANS, v=2)
chorus(28, v=3)
for i in range(8):                       # the guitar solo
    b = 36 + i
    kit(b, 'bossa', i % 4, v=-4, fill=i == 7)
    bass(b, CH[b], 'bossa', 0)
    comp(b, CH[b], -6)
    shaker(b, -4)
    P.add('gtr_m', RIDE[i], b, vel=76 + (i // 4) * 4)
    P.add('gtr_m', RIDE[i], b, vel=54 + (i // 4) * 4, octave=-1)
for i in range(4):                       # break: the boss appears
    b = 44 + i
    kit(b, 'break', v=-2)
    bass(b, CH[b], 'long', -14)
    keys(P, b, CH[b], 0, 3.8, 48, lo=52, part='piano', roll=.03)
    if i >= 2:
        P.add('bsn_s', CALL[CH[b] if CH[b] in CALL else 'Bm7'], b, vel=62 + (i - 2) * 6, octave=-1)
P.raw('drums', [(2 + j * .25, .25, 'snare', 34 + j * 9) for j in range(8)], 47)
for q in range(4):                       # BOSS: call / answer
    c, a = 48 + 2 * q, 49 + 2 * q
    sym = CH[c]
    kit(c, 'call', v=q * 2, crash=102)
    bass(c, sym, 'long', q * 2)
    keys(P, c, sym, 0, 3.8, 56 + q * 3, lo=50, part='piano')
    P.add('bsn_s', CALL[sym], c, vel=84 + q * 3, octave=-1)
    P.add('clar_s', CALL[sym], c, vel=74 + q * 3, octave=1)
    kit(a, 'answer', v=4 + q * 2, fill=q == 3)
    bass(a, sym, 'beats', 4 + q * 2)
    comp(a, sym, q * 2, beats=True)
chorus(56, v=6, major_end=True)
for i in range(3):                       # tag: E - F#7 - B
    b = 64 + i
    kit(b, 'bossa', i, v=6, crash=108 if i == 0 else 0)
    bass(b, CH[b], 'bossa', 8)
    comp(b, CH[b], 6)
    shaker(b, 4)
    wind(P, 'flute', TAG[i], b, 90)
    P.add('vibes', TAG[i], b, vel=48)
    wind(P, 'clar', TAG[i], b, 72, octave=-1)
# end: B6/9 held
P.raw('drums', [(0, .5, 'kick', 108), (0, 1, 'crash', 104)], 67)
P.raw('bass', [(0, 4, root('B', lo=28), 90)], 67)
keys(P, 67, 'B6', 0, 4, 80, lo=55, top=True, part='piano', roll=.03)
P.raw('gtr_c', [(k * .02, 4, x, 66) for k, x in enumerate(voice('B6', 55) + [n('C#5')])], 67)
wind(P, 'flute', 'F#5:4', 67, 84)
P.raw('vibes', [(k * .03, 4, x, 46) for k, x in enumerate([n('D#5'), n('G#5'), n('B5'), n('C#6')])], 67)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['flute', 'flute_s'], 4, 12, 4, depth=8)
F.arch(S, ['flute', 'flute_s', 'vibes'], 20, 28, 4, depth=8)
F.arch(S, ['gtr_m'], 36, 44, 4, depth=8)
for a, b in ((12, 20), (28, 36), (56, 64)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'piano', 'gtr_c'], a, b, 4, depth=7)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
