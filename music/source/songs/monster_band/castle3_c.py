"""Monster Band 静音城堡 3（Boss）「钟敲十二下之前」C 版：「Before the Twelfth Chime」 — 120 BPM, G minor, 4/4, 78 bars (~2:42).

2026-11-16, written by hand (not the _castle / _town generators; see city2_c). The castle's great clock is about to
strike twelve, and the Silent King waits. A spooky galop:

  * THE PENDULUM: tick-tock on every beat from the first bar to the last; the bass and the left hand of an upright
    piano go oom-pah (low note on 1 and 3, chord on 2 and 4), plucked cellos with the low notes.
  * Verse: a low clarinet (chalumeau) creeping. Chorus: xylophone + flute - and the xylophone rattles like bones at
    the end of each phrase. A xylophone 'dance of the bones' solo.
  * TWELVE CHIMES: before the duel the band stops and real hand chimes strike twelve (every two beats, 6 bars).
  * THE BOSS DUEL (S.boss_bar): call bars = bassoon + clarinet staccato, long bass, kick 1 & 3 only (and the clock);
    answer bars = the band on every beat. The victory chorus ends in G MAJOR.
  * No brass, no sax, no GM. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   clock + two chimes + the piano's oom-pah from bar 2
  4-11   verse      1   low clarinet
  12-15  pre        1   flute + xylophone climb, snare grows
  16-23  chorus     2   xylophone + flute hook, bones at phrase ends
  24-31  verse2     1   + flute answers
  32-35  pre2       1
  36-43  chorus2    2
  44-51  dance      1   the dance of the bones: xylophone solo
  52-57  chime      0   the band stops: twelve chimes over the clock
  58-65  boss       2   call / answer
  66-73  victory    2   the chorus, last chord G major
  74-76  tag        2   C - D - G
  77     end        2   G held, the clock's last tick

Run:  python3 render.py monster_band/castle3_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._castle import clock, cello_pizz
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, tr

F.EP = 'piano'
BPM = 120
VERSE_CH = ['Gm', 'D7', 'Gm', 'D7', 'Cm', 'Gm', 'D7', 'Gm']
CHORUS_CH = ['Eb', 'Bb', 'Cm', 'D7', 'Eb', 'Cm', 'D7', 'Gm']
PLAN = ([('intro', c) for c in ['Gm', 'Gm', 'Cm', 'D7']] + [('verse', c) for c in VERSE_CH] + [('pre', c) for c in ['Cm', 'D7', 'Cm', 'D7']]
        + [('chorus', c) for c in CHORUS_CH] + [('verse2', c) for c in VERSE_CH] + [('pre2', c) for c in ['Cm', 'D7', 'Cm', 'D7']]
        + [('chorus2', c) for c in CHORUS_CH] + [('dance', c) for c in VERSE_CH]
        + [('chime', c) for c in ['Gm', 'Gm', 'Cm', 'Cm', 'D7', 'D7']]
        + [('boss', c) for c in ['Gm', 'Gm', 'Cm', 'Cm', 'Eb', 'Eb', 'D7', 'D7']]
        + [('victory', c) for c in CHORUS_CH[:7] + ['G']] + [('tag', c) for c in ['C', 'D', 'G']] + [('end', 'G')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2, 'dance': 1, 'chime': 0,
         'boss': 2, 'victory': 2, 'tag': 2, 'end': 2}
LEAD = {'verse': 'clar', 'verse2': 'clar', 'pre': 'flute', 'pre2': 'flute', 'chorus': 'flute', 'chorus2': 'flute',
        'victory': 'flute', 'tag': 'flute', 'dance': 'xylo', 'chime': 'chimes'}
N = len(PLAN)
assert N == 78, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
RENDER['shelf'] = (6000, 3.0)      # v2: air -30.9
S = Song('castle3-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Before the Twelfth Chime')
S.boss_bar = SEC.index('boss')
P = Pen(S, 19116)
F.add_band(S, P)
S.dyn[0] = -2.0
S.part('stride', I.upright_piano(), db=-6, pan=-0.12, verb=0.24, hp=50, peq=[(800, -2, 0.9)])
S.part('vc_pizz', cello_pizz(), db=-4, pan=-0.2, verb=0.2, hp=40)
S.part('clock', clock(), db=-12, pan=0.25, verb=0.14)
S.part('xylo', I.xylophone(), db=-11, pan=0.28, verb=0.24, lp=7500, peq=[(3000, -3, 1.0)])
S.part('chimes', I.hand_chimes(), db=-6, pan=0, verb=0.5)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
P.feel.update(stride='pluck', vc_pizz='pluck', clock='tight', xylo='pluck', chimes='pluck')
n = P.n

VERSE = ['G3:1 Bb3:.5 A3:.5 G3:2', 'F#3:1 A3:.5 G3:.5 F#3:2', 'G3:.5 A3:.5 Bb3:.5 C4:.5 D4:2', 'C4:1 Bb3:1 A3:2',
         'Eb4:1 G4:.5 F4:.5 Eb4:2', 'D4:1 Bb3:1 G3:2', 'A3:.5 C4:.5 F#4:.5 A4:.5 D4:2', 'G3:3 -:1']
V2_ANS = {1: '-:2 D6:.5 C6:.5 A5:1', 3: '-:2 F#5:.5 A5:.5 C6:1', 5: '-:2 G6:.5 D6:.5 Bb5:1', 7: '-:3 D6:.5 G6:.5'}
PRE = ['C5:.5 Eb5:.5 G5:.5 C6:.5 B5:.5 C6:.5 G5:1', 'D5:.5 F#5:.5 A5:.5 D6:.5 C#6:.5 D6:.5 A5:1',
       'Eb5:.5 G5:.5 C6:.5 Eb6:.5 D6:.5 Eb6:.5 C6:1', 'F#5:1 A5:1 C6:1 D6:1']
HOOK = ['G5:.5 Bb5:.5 Eb6:1 D6:.5 C6:.5 Bb5:1', 'F5:.5 Bb5:.5 D6:1 C6:.5 Bb5:.5 F5:1', 'Eb5:.5 G5:.5 C6:1 Bb5:.5 G5:.5 Eb5:1',
        'F#5:1 A5:1 C6:1 D6:1', 'G5:.5 Bb5:.5 Eb6:1 F6:.5 Eb6:.5 D6:1', 'C6:.5 Bb5:.5 G5:.5 Eb5:.5 G5:2',
        'A5:.5 F#5:.5 D5:.5 F#5:.5 A5:1 C6:1', 'Bb5:2 G5:2']
BONES = '-:3 D6:.25 C6:.25 Bb5:.25 A5:.25'                  # the rattle at a phrase end
DANCE = 'G5:.25 Bb5:.25 D6:.25 G6:.25 F#6:.5 D6:.5 Bb5:.5 G5:.5 D5:1'
SHIFT = {'Gm': 0, 'D7': -5, 'Cm': 5}
CALL = {'Gm': 'G2:.5 -:.5 Bb2:.5 -:.5 D3:1 -:1', 'Cm': 'C3:.5 -:.5 Eb3:.5 -:.5 G3:1 -:1', 'Eb': 'Eb3:.5 -:.5 G3:.5 -:.5 Bb3:1 -:1',
        'D7': 'D3:.5 -:.5 F#3:.5 -:.5 A3:1 -:1'}
TAG = ['E6:.5 C6:.5 G5:1 E5:2', 'F#6:.5 D6:.5 A5:1 F#5:2', 'G6:3 -:1']
check_bars(VERSE + list(V2_ANS.values()) + PRE + HOOK + [BONES, DANCE] + list(CALL.values()) + TAG)


def oompah(b, sym, v=0):
    r = root(sym, lo=31)
    f = r + 7 if r + 7 <= 43 else r - 5
    ev = []
    for k in range(4):
        if k % 2 == 0:
            low = r if k == 0 else f
            ev += [(k, .45, low, clip(80 + v)), (k, .45, low + 12, clip(70 + v))]
        else:
            ev += [(k + i * .005, .35, x, clip(62 + v - i)) for i, x in enumerate(voice(sym, 53))]
    P.raw('stride', ev, b)
    P.raw('vc_pizz', [(0, .8, r + 12, clip(74 + v)), (2, .8, f + 12, clip(66 + v))], b)
    P.raw('bass', [(0, .9, r, clip(84 + v)), (2, .9, f, clip(74 + v))], b)


def tick(b, v=0):
    P.raw('clock', [(k, .25, 'tick' if k % 2 == 0 else 'tock', clip(72 + v)) for k in range(4)], b)


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    if kind == 'galop':
        ev += [(0, .5, 'kick', clip(104 + v)), (2, .5, 'kick', clip(92 + v)), (1, .5, 'snare', clip(92 + v)), (3, .5, 'snare', clip(96 + v))]
        ev += [(j * .5, .25, 'hh', clip((58 if j % 2 == 0 else 34) + v)) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'light':
        ev += [(0, .5, 'kick', clip(94 + v)), (2, .5, 'kick', clip(82 + v)), (1, .5, 'side', clip(84 + v)), (3, .5, 'side', clip(88 + v))]
    elif kind == 'pre':
        ev += [(0, .5, 'kick', clip(98 + v)), (2, .5, 'kick', clip(88 + v))]
        ev += [(j * .5, .25, 'snare', clip(38 + pos * 12 + j * 2 + (12 if j in (2, 6) else 0) + v)) for j in range(8)]
    elif kind == 'call':
        ev += [(0, .5, 'kick', clip(100 + v)), (2, .5, 'kick', clip(90 + v))]
    elif kind == 'answer':
        ev += [(k, .5, 'kick', clip((108, 94, 102, 94)[k] + v)) for k in range(4)] + [(1, .5, 'snare', clip(98 + v)), (3, .5, 'snare', clip(102 + v))]
        ev += [(j * .5, .25, 'hh', clip((70 if j % 2 == 0 else 40) + v)) for j in range(8) if not (fill and j >= 6)]
    if fill:
        ev += [(3.25, .25, 'snare', clip(74 + v)), (3.5, .25, 'tom_hi', clip(86 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ================================================================== the song
for i in range(4):                       # intro: the clock, two chimes, the oom-pah from bar 2
    tick(i, -4 + i * 2)
    if i < 2:
        P.raw('chimes', [(0, 4, n('G4'), 70)], i)
    else:
        oompah(i, CH[i], -10)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        tick(b, v - 6)
        oompah(b, CH[b], v - 4)
        kit(b, 'light', i % 4, v=v, fill=i == 7)
        wind(P, 'clar', VERSE[i], b, clip(72 + v))
        if answers and i in answers:
            P.add('xylo', answers[i], b, vel=clip(64 + v))


def pre(b0, v=0):
    for i in range(4):
        b = b0 + i
        tick(b, v - 6)
        oompah(b, CH[b], v - 4 + i * 2)
        kit(b, 'pre', i, v=v)
        wind(P, 'flute', PRE[i], b, clip(68 + v + i * 4), octave=-1)
        P.add('xylo', PRE[i], b, vel=clip(60 + v + i * 4))


def chorus(b0, v=0, major_end=False):
    for i in range(8):
        b = b0 + i
        tick(b, v - 4)
        oompah(b, CH[b], v)
        kit(b, 'galop', i % 4, v=v, crash=(100 + v) if i in (0, 4) else 0, fill=i == 7 and not major_end)
        h = HOOK[i] if not (major_end and i == 7) else 'B5:2 G5:2'
        P.add('xylo', h, b, vel=clip(80 + v))
        wind(P, 'flute', h, b, clip(80 + v), octave=-1)
        wind(P, 'clar', h, b, clip(64 + v), octave=-2)
        if i in (3, 7) and not (major_end and i == 7):
            P.add('xylo', BONES, b, vel=clip(70 + v))


verse(4)
pre(12)
chorus(16)
verse(24, V2_ANS, v=2)
pre(32, v=2)
chorus(36, v=3)
for i in range(8):                       # the dance of the bones
    b = 44 + i
    tick(b, -2)
    oompah(b, CH[b], 0)
    kit(b, 'galop', i % 4, v=-4, fill=i == 7)
    P.add('xylo', tr(P, DANCE, SHIFT[CH[b]]), b, vel=80 + (i // 4) * 4)
for i in range(6):                       # twelve chimes: one every two beats
    b = 52 + i
    tick(b, -2)
    P.raw('chimes', [(0, 2, n('G4'), 76 + i * 2), (2, 2, n('G4'), 74 + i * 2)], b)
    P.raw('bass', [(0, 3.8, root(CH[b], lo=31), 60 + i * 2)], b)
    if i >= 4:
        P.add('bsn_s', CALL[CH[b] if CH[b] in CALL else 'Gm'], b, vel=64 + (i - 4) * 6, octave=-1)
for q in range(4):                       # BOSS: call / answer
    c, a = 58 + 2 * q, 59 + 2 * q
    sym = CH[c]
    tick(c, 0)
    kit(c, 'call', v=q * 2, crash=104)
    P.raw('bass', [(0, 3.6, root(sym, lo=31), 88 + q * 2)], c)
    keys(P, c, sym, 0, 3.8, 56 + q * 3, lo=50, part='stride')
    P.add('bsn_s', CALL[sym], c, vel=84 + q * 3)
    P.add('clar_s', CALL[sym], c, vel=74 + q * 3, octave=2)
    tick(a, 2)
    kit(a, 'answer', v=4 + q * 2, fill=q == 3)
    oompah(a, sym, 4 + q * 2)
chorus(66, v=6, major_end=True)
for i in range(3):                       # tag: C - D - G
    b = 74 + i
    tick(b, 2)
    oompah(b, CH[b], 8)
    kit(b, 'galop', i, v=6, crash=108 if i == 0 else 0)
    P.add('xylo', TAG[i], b, vel=86)
    wind(P, 'flute', TAG[i], b, 90, octave=-1)
    wind(P, 'clar', TAG[i], b, 72, octave=-2)
# end: G held, the clock's last tick
P.raw('drums', [(0, .5, 'kick', 110), (0, 1, 'crash', 104)], 77)
P.raw('bass', [(0, 4, root('G', lo=31), 88)], 77)
P.raw('stride', [(k * .03, 4, x, 76) for k, x in enumerate([31, 43] + voice('G', 55))], 77)
P.add('xylo', 'G5:.25 B5:.25 D6:.25 G6:3.25', 77, vel=80)
wind(P, 'flute', 'G5:4', 77, 84)
P.raw('chimes', [(0, 4, n('D5'), 66)], 77)
P.raw('clock', [(2, .25, 'tick', 70)], 77)

F.arch(S, ['clar', 'clar_s'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'xylo'], 24, 32, 4, depth=8)
F.arch(S, ['xylo'], 44, 52, 4, depth=8)
for a, b in ((16, 24), (36, 44), (66, 74)):
    F.arch(S, ['xylo', 'flute', 'flute_s', 'clar', 'clar_s'], a, b, 4, depth=7)
F.hairpin(S, ['chimes', 'bass'], 52, 58, 0, 10)
let_ring(S, N - 1, 7.0, skip=('drums', 'clock'))
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
