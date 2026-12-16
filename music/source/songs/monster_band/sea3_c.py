"""Monster Band 泡泡海底 3（Boss）「最深处的灯」C 版：「Lantern in the Deep」 — 100 BPM, D minor, 4/4, 68 bars (~2:49).

2026-11-16, written by hand (not the _sea / _town generators; see city2_c). Down where the sun does not reach, one
lantern swings; the sea's boss guards it. A dub:

  * STEPPERS: the kick on every beat (the A version was a one-drop and its intro had 43 s with no drums: I
    could not find the beat), a rimshot on 3, the guitar 'skank' on every '&', a deep, singing bass line.
  * WRITTEN ECHOES: the flute's phrases repeat themselves three-quarters of a beat later, softer and softer (dub
    delay, written as notes so the grid stays exact). The lantern: a glockenspiel glint now and then, vibes in echo.
  * THE BOSS DUEL (S.boss_bar): call bars = bassoon + clarinet staccato with their own echo, long bass, kick on 1
    and 3 only; answer bars = the band on every beat. The victory chorus ends in D MAJOR.
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   bass + vibes in echo, the lantern; kick from bar 2
  4-11   verse      1   clarinet low, steppers, skank
  12-19  chorus     2   flute hook with echoes, everything
  20-27  dub        1   the dub break: drums + bass, echoed fragments of the hook, the skank drops in and out
  28-35  verse2     1   + vibes answers
  36-43  chorus2    2
  44-47  break      0   the boss appears (bassoon)
  48-55  boss       2   call / answer
  56-63  victory    2   the chorus, last chord D major
  64-66  tag        2   G - A - D
  67     end        2   D held

Run:  python3 render.py monster_band/sea3_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys, parse
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 100
VERSE_CH = ['Dm', 'Gm', 'Dm', 'A7', 'Bb', 'C', 'Dm', 'Dm']
CHORUS_CH = ['Gm', 'Dm', 'Bb', 'A7', 'Gm', 'Dm', 'A7', 'Dm']
PLAN = ([('intro', c) for c in ['Dm', 'Dm', 'Gm', 'A7']] + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('dub', c) for c in VERSE_CH] + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('break', c) for c in ['Dm', 'Bb', 'Gm', 'A7']] + [('boss', c) for c in ['Dm', 'Dm', 'Gm', 'Gm', 'Bb', 'Bb', 'A7', 'A7']]
        + [('victory', c) for c in CHORUS_CH[:7] + ['D']] + [('tag', c) for c in ['G', 'A', 'D']] + [('end', 'D')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'dub': 1, 'verse2': 1, 'chorus2': 2, 'break': 0, 'boss': 2, 'victory': 2,
         'tag': 2, 'end': 2}
LEAD = {'verse': 'clar', 'verse2': 'clar', 'chorus': 'flute', 'chorus2': 'flute', 'victory': 'flute', 'tag': 'flute',
        'dub': 'flute'}
N = len(PLAN)
assert N == 68, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
RENDER['shelf'] = (6000, 3.5)      # v2: air -31.9, darker than every reference song (deep dub bass)
S = Song('sea3-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Lantern in the Deep')
S.boss_bar = SEC.index('boss')
P = Pen(S, 15116)
F.add_band(S, P)
S.dyn[0] = -3.5                     # v2: the deep intro / break were only 3.2 dB under the verse
S.part('echo', I.orch('flute', 'sus'), db=-11, pan=-0.3, verb=0.55, hp=300, lp=4500, peq=[(1000, -2, 0.9)])   # the dub delay
S.part('glock', I.glock(), db=-20, pan=0.35, verb=0.45, lp=6500, peq=[(3000, -4, 1.0)])
S.parts['vibes']['db'] = -8
S.parts['gtr_c']['db'] = -12
P.feel.update(glock='pluck')
n = P.n

HOOK = ['D5:1 F5:.5 G5:1.5 -:1', 'A5:1 F5:.5 D5:1.5 -:1', 'D5:.5 F5:.5 Bb5:1 A5:1 -:1', 'C#5:1 E5:1 A5:2',
        'Bb5:1 A5:.5 G5:1.5 -:1', 'F5:1 E5:.5 D5:1.5 -:1', 'E5:.5 G5:.5 A5:1 C#6:1 -:1', 'D6:2 -:2']
VERSE = ['A4:1.5 F4:.5 D4:2', 'G4:1 Bb4:1 D5:2', 'F4:1 A4:1 D5:2', 'C#5:2 E5:1 -:1',
         'D5:1.5 C5:.5 Bb4:2', 'E5:1 G5:1 C5:2', 'F5:1 E5:.5 D5:.5 A4:2', 'D5:3 -:1']
V2_ANS = {1: '-:2 D6:.5 Bb5:.5 G5:1', 3: '-:2 E6:.5 C#6:.5 A5:1', 5: '-:2 E6:.5 C6:.5 G5:1', 7: '-:2 F5:.5 A5:.5 D6:1'}
CALL = {'Dm': 'D3:1 -:.5 F3:.5 A3:2', 'Gm': 'G2:1 -:.5 Bb2:.5 D3:2', 'Bb': 'Bb2:1 -:.5 D3:.5 F3:2', 'A7': 'A2:1 -:.5 C#3:.5 E3:2'}
TAG = ['B5:1 A5:.5 G5:1.5 -:1', 'C#6:1 B5:.5 A5:1.5 -:1', 'D6:3 -:1']
check_bars(HOOK + VERSE + list(V2_ANS.values()) + list(CALL.values()) + TAG)


def echo(part, mel, b, vel, delay=.75, taps=(14, 26), octave=0, winds=False):
    """Dub delay, written: the phrase again `delay` beats later, softer each time (the grid never moves)."""
    if winds:
        wind(P, part, mel, b, vel, octave=octave)
    else:
        P.add(part, mel, b, vel=vel, octave=octave)
    for k, dv in enumerate(taps):
        P.add(part if not winds else 'echo', mel, b, beat=delay * (k + 1), vel=clip(vel - dv), octave=octave)   # v2: own part, so the chart follows the tune, not its echo


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    if kind == 'steppers':               # kick every beat, rimshot on 3, hats 8ths (open on the '&' of 4 at phrase ends)
        ev += [(k, .5, 'kick', clip((104, 88, 96, 88)[k] + v)) for k in range(4)] + [(2, .5, 'rim', clip(96 + v))]
        for j in range(8):
            if fill and j >= 6:
                continue
            if pos == 3 and j == 7 and not fill:
                ev.append((3.5, .5, 'hh_open', clip(58 + v)))
            else:
                ev.append((j * .5, .25, 'hh', clip((62 if j % 2 == 0 else 40) + v + P.r.randint(-3, 3))))
    elif kind == 'dub':                  # the dub: kick and rimshot, hats come and go
        ev += [(k, .5, 'kick', clip((100, 84, 92, 84)[k] + v)) for k in range(4)] + [(2, .5, 'rim', clip(92 + v))]
        if pos % 2 == 1:
            ev += [(j * .5, .25, 'hh', clip((56 if j % 2 == 0 else 34) + v)) for j in range(8)]
    elif kind == 'call':
        ev += [(0, .5, 'kick', clip(100 + v)), (2, .5, 'kick', clip(90 + v))] + [(k, .25, 'hh_foot', clip(62 + v)) for k in range(4)]
    elif kind == 'answer':
        ev += [(k, .5, 'kick', clip((108, 94, 102, 94)[k] + v)) for k in range(4)] + [(1, .5, 'snare', clip(98 + v)), (3, .5, 'snare', clip(102 + v))]
        ev += [(j * .5, .25, 'hh', clip((70 if j % 2 == 0 else 40) + v)) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'break':
        ev += [(0, .5, 'kick', clip(86 + v))] + [(j * .5, .25, 'hh', clip((44 if j % 2 == 0 else 24) + v)) for j in range(8)]
    if fill:
        ev += [(3.25, .25, 'rim', clip(76 + v)), (3.5, .25, 'tom_hi', clip(86 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def skank(b, sym, v=0):                  # guitar chop on every '&'
    t = voice(sym, 60)
    P.raw('gtr_c', [(k + .5 + i * .006, .2, x, clip((66 if k % 2 else 60) + v)) for k in range(4) for i, x in enumerate(t)], b)


def bass(b, sym, kind, v=0):
    r = root(sym, lo=26)
    rp, iv, _ = parse(sym)
    sev = r + (10 if (3 in iv or 10 in iv) else 12)
    if kind == 'dub':                    # a singing low line: root, fifth, the seventh, the fifth
        P.raw('bass', [(0, 1.4, r, clip(100 + v)), (1.5, .45, r + 7, clip(78 + v)), (2, .9, sev, clip(84 + v)), (3, .9, r + 7, clip(76 + v))], b)
    elif kind == 'beats':
        P.raw('bass', [(k, .8, r + (12 if k % 2 else 0), clip((96 if k == 0 else 84) + v)) for k in range(4)], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(84 + v))], b)


def lantern(b, sym, v=0):
    P.raw('glock', [(P.r.choice([.5, 1.5, 2.5, 3.5]), .5, voice(sym, 79)[-1], clip(42 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro: the deep
    b = i
    bass(b, CH[b], 'dub', -12 + i * 2)
    echo('vibes', ['D5:1 F5:.5 A5:2.5', '-:4', 'D5:1 G5:.5 Bb5:2.5', '-:4'][i], b, 48)
    lantern(b, CH[b])
    if i >= 2:
        P.raw('drums', [(k, .5, 'kick', 84) for k in range(4)], b)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        kit(b, 'steppers', i % 4, v=v - 6, fill=i == 7)
        bass(b, CH[b], 'dub', v)
        skank(b, CH[b], v - 4)
        wind(P, 'clar', VERSE[i], b, clip(66 + v))
        if answers and i in answers:
            echo('vibes', answers[i], b, 46, taps=(10,))
        if i % 4 == 2:
            lantern(b, CH[b])


def chorus(b0, v=0, major_end=False):
    for i in range(8):
        b = b0 + i
        kit(b, 'steppers', i % 4, v=v, crash=(100 + v) if i in (0, 4) else 0, fill=i == 7 and not major_end)
        bass(b, CH[b], 'dub', v + 4)
        skank(b, CH[b], v)
        h = HOOK[i] if not (major_end and i == 7) else 'D6:.5 F#5:.5 A5:3'
        echo('flute', h, b, clip(84 + v), winds=True)
        wind(P, 'clar', h, b, clip(64 + v), octave=-1)
        keys(P, b, CH[b], .5, .25, 58 + v, lo=57, part='piano')
        keys(P, b, CH[b], 2.5, .25, 58 + v, lo=57, part='piano')
        if i % 2 == 1:
            lantern(b, CH[b], v)


verse(4)
chorus(12)
for i in range(8):                       # the dub break: fragments of the hook in echo
    b = 20 + i
    kit(b, 'dub', i % 4, v=-4, fill=i == 7)
    bass(b, CH[b], 'dub', 2)
    if i % 2 == 1:
        skank(b, CH[b], -6)
    if i % 2 == 0:
        echo('flute', HOOK[i].split(' -:')[0] + ' -:' + str(4 - sum(float(t.rsplit(':', 1)[1]) for t in HOOK[i].split(' -:')[0].split())), b, 78,
             taps=(12, 22, 32), winds=True)
    lantern(b, CH[b], -4)
verse(28, V2_ANS, v=2)
chorus(36, v=3)
for i in range(4):                       # break: the boss appears
    b = 44 + i
    kit(b, 'break', v=-2)
    bass(b, CH[b], 'long', -14)
    keys(P, b, CH[b], 0, 3.8, 48, lo=50, part='piano', roll=.03)
    lantern(b, CH[b], 2)
    if i >= 2:
        P.add('bsn_s', CALL[CH[b] if CH[b] in CALL else 'Dm'], b, vel=62 + (i - 2) * 6)
P.raw('drums', [(2 + j * .25, .25, 'snare', 34 + j * 9) for j in range(8)], 47)
for q in range(4):                       # BOSS: call / answer
    c, a = 48 + 2 * q, 49 + 2 * q
    sym = CH[c]
    kit(c, 'call', v=q * 2, crash=102)
    bass(c, sym, 'long', q * 2)
    keys(P, c, sym, 0, 3.8, 56 + q * 3, lo=50, part='piano')
    echo('bsn_s', CALL[sym], c, 84 + q * 3, taps=(16,))
    P.add('clar_s', CALL[sym], c, vel=74 + q * 3, octave=1)
    kit(a, 'answer', v=4 + q * 2, fill=q == 3)
    bass(a, sym, 'beats', 4 + q * 2)
    for k in range(4):
        keys(P, a, sym, k, .4, (90 if k == 0 else 78) + q * 2, lo=57, top=k == 0, part='piano')
chorus(56, v=6, major_end=True)
for i in range(3):                       # tag: G - A - D
    b = 64 + i
    kit(b, 'steppers', i, v=6, crash=108 if i == 0 else 0)
    bass(b, CH[b], 'dub', 8)
    skank(b, CH[b], 4)
    echo('flute', TAG[i], b, 90, winds=True, taps=(14,))
    wind(P, 'clar', TAG[i], b, 72, octave=-1)
# end: D held, the lantern glints once more
P.raw('drums', [(0, .5, 'kick', 110), (0, 1, 'crash', 104)], 67)
P.raw('bass', [(0, 4, root('D', lo=26), 96)], 67)
keys(P, 67, 'D', 0, 4, 80, lo=55, top=True, part='piano', roll=.03)
wind(P, 'flute', 'A5:4', 67, 84)
wind(P, 'clar', 'F#5:4', 67, 70, octave=-1)
P.raw('vibes', [(k * .04, 4, x, 46) for k, x in enumerate([n('D5'), n('F#5'), n('A5'), n('D6')])], 67)
P.raw('glock', [(1.5, 1, n('A6'), 44)], 67)

F.arch(S, ['clar', 'clar_s'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'vibes'], 28, 36, 4, depth=8)
for a, b in ((12, 20), (36, 44), (56, 64)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'piano'], a, b, 4, depth=7)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
