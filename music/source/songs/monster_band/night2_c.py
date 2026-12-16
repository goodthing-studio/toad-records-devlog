"""Monster Band 沉睡雪山 2「极光在摇摆」C 版：「Aurora Sway」 — 100 BPM, G major, 4/4, 69 bars (~2:52).

2026-11-16, written by hand (not the _snow / _town generators; see city2_c). The northern lights sway over the
sleeping mountain:

  * PIZZICATO: plucked violins chug 8th notes on the chord, plucked cellos on 1 and 3 (the cleaned Cat-Tower
    cello pizz, no slap samples) - the song's heartbeat. No bowed strings.
  * THE AURORA: soft vibes arpeggios rising and falling (pedal down), glockenspiel sparkles high up.
  * THE HOOK sways: short-LONG-short-LONG ("B4:.5 E5:1 G5:.5 B5:2"), clarinet with the flute an octave up.
  * Drums with sticks on the RIDE (a 'ting' on every beat), soft kick 1 & 3, cross-stick 2 & 4.
  * A flute solo; an 'aurora' interlude where the drums nearly stop and the lights take over; the last chorus.
  * No brass, no sax, no bowed strings. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   vibes aurora + pizzicato
  4-11   verse      1   clarinet tune, ride + cross-stick, pizz chug
  12-19  chorus     2   clarinet + flute hook, full kit, cello pizz on 1 & 3
  20-23  inter      1   the pizzicato alone with the ride
  24-31  verse2     1   + flute answers
  32-39  chorus2    2
  40-47  solo       1   flute solo over the verse changes
  48-55  aurora     0   the lights: vibes, glock, clarinet long notes; ride only; the last 4 bars grow
  56-63  chorus3    2   everything
  64-67  outro      0   pizzicato + vibes fading
  68     end        0   Gmaj9 held

Run:  python3 render.py monster_band/night2_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.cat_tower_404._fairy import cello_pizz
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 100
VERSE_CH = ['G', 'Em7', 'Am7', 'D7', 'G', 'Bm7', 'C', 'D7sus']
CHORUS_CH = ['Em', 'C', 'G', 'D', 'Em', 'C', 'Am7', 'D7']
PLAN = ([('intro', c) for c in ['G', 'Em7', 'C', 'D']] + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('inter', c) for c in ['G', 'Em7', 'C', 'D']] + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('solo', c) for c in VERSE_CH] + [('aurora', c) for c in ['Cmaj7', 'Bm7', 'Am7', 'G', 'Cmaj7', 'Bm7', 'Am7', 'D7sus']]
        + [('chorus3', c) for c in CHORUS_CH] + [('outro', c) for c in ['G', 'Em7', 'C', 'G']] + [('end', 'Gmaj9')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'chorus2': 2, 'solo': 1, 'aurora': 0, 'chorus3': 2,
         'outro': 0, 'end': 0}
LEAD = {'verse': 'clar', 'verse2': 'clar', 'chorus': 'clar', 'chorus2': 'clar', 'chorus3': 'clar', 'solo': 'flute',
        'aurora': 'clar', 'inter': None}
N = len(PLAN)
assert N == 69, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night2-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Aurora Sway')
P = Pen(S, 10116)
F.add_band(S, P)
S.dyn[0] = -5.0                     # v2: the aurora / intro bars were only 2.3 dB under the verse
S.part('vn_pizz', I.violins_pizz(), db=-9, pan=0.3, verb=0.24, hp=200)
S.part('vc_pizz', cello_pizz(), db=-5, pan=-0.2, verb=0.2, hp=40)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('glock', I.glock(), db=-19, pan=0.34, verb=0.36, lp=6500, peq=[(3000, -4, 1.0)])
S.parts['vibes']['db'] = -8
S.parts['clar']['db'] = -10
P.feel.update(vn_pizz='pluck', vc_pizz='pluck', glock='pluck')
n = P.n

# ------------------------------------------------------------------ melodies (G major)
HOOK = ['B4:.5 E5:1 G5:.5 B5:2', 'G5:.5 E5:1 C5:.5 G4:2', 'D5:.5 G5:1 B5:.5 D6:2', 'C6:.5 A5:1 F#5:.5 D5:2',
        'B4:.5 E5:1 G5:.5 A5:1 B5:1', 'C6:.5 B5:1 G5:.5 E5:2', 'E5:.5 G5:1 C6:.5 B5:1 A5:1', 'F#5:2 -:2']
VERSE = ['B4:1 D5:.5 B4:.5 G4:2', 'G4:1 B4:.5 G4:.5 E4:2', 'C5:1 E5:.5 C5:.5 A4:2', 'F#4:2 A4:1 C5:1',
         'B4:1 D5:.5 G5:.5 F#5:1 D5:1', 'D5:1 F#5:.5 D5:.5 B4:2', 'E5:1 G5:.5 E5:.5 C5:1 E5:1', 'D5:3 -:1']
V2_ANS = {1: '-:2 B5:.5 G5:.5 E5:1', 3: '-:2 A5:.5 F#5:.5 D5:1', 5: '-:2 F#5:.5 D5:.5 B4:1', 7: '-:3 A5:.5 B5:.5'}
SOLO = ['D5:.5 G5:.5 B5:.5 D6:.5 B5:1 G5:1', 'E5:.5 G5:.5 B5:.5 E6:.5 D6:1 B5:1', 'C6:.5 A5:.5 E5:.5 C5:.5 E5:1 A5:1',
        'F#5:.5 A5:.5 C6:.5 D6:.5 C6:1 A5:1', 'B5:.5 G5:.5 D5:.5 B4:.5 D5:1 G5:1', 'F#5:.5 D5:.5 B4:.5 F#4:.5 B4:1 D5:1',
        'E5:.5 G5:.5 C6:.5 G5:.5 E5:1 C5:1', 'D5:2 -:2']
AURORA = ['E5:4', 'D5:2 F#5:2', 'E5:2 C5:2', 'B4:4', 'G5:4', 'F#5:2 D5:2', 'E5:2 G5:2', 'A5:2 C6:2']
check_bars(HOOK + VERSE + list(V2_ANS.values()) + SOLO + AURORA)


def ride(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    if kind in ('ride', 'full'):         # a ting on every beat (the 'e' of 2 and 4 too, softly: the jazz ride without swing)
        ev += [(k, .5, 'ride', clip((70 if k % 2 == 0 else 62) + v + P.r.randint(-3, 3))) for k in range(4)]
        ev += [(0, .5, 'kick', clip((86 if kind == 'ride' else 102) + v)), (2, .5, 'kick', clip((76 if kind == 'ride' else 92) + v))]
        ev += [(1, .5, 'side' if kind == 'ride' else 'snare', clip((88 if kind == 'ride' else 90) + v)),
               (3, .5, 'side' if kind == 'ride' else 'snare', clip((92 if kind == 'ride' else 94) + v))]
        ev += [(1, .25, 'hh_foot', clip(56 + v)), (3, .25, 'hh_foot', clip(60 + v))]
        if pos == 3 and not fill:
            ev.append((3.5, .5, 'kick', clip(66 + v)))
    elif kind == 'only':
        ev += [(k, .5, 'ride', clip((56 if k % 2 == 0 else 48) + v)) for k in range(4)] + [(0, .5, 'kick', clip(70 + v))]
    if fill:
        ev += [(3.25, .25, 'snare', clip(70 + v)), (3.5, .25, 'tom_hi', clip(80 + v)), (3.75, .25, 'tom_lo', clip(90 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def pizz(b, sym, v=0, cello=True):
    t = voice(sym, 62)
    P.raw('vn_pizz', [(j * .5, .4, t[j % len(t)] + (12 if j in (3, 7) else 0), clip((70 if j % 2 == 0 else 54) + v + P.r.randint(-3, 3)))
                      for j in range(8)], b)
    if cello:
        r = root(sym, lo=36)
        P.raw('vc_pizz', [(0, 1.5, r, clip(80 + v)), (2, 1.5, r + 7 if r + 7 < 50 else r - 5, clip(70 + v))], b)


def aurora(b, sym, v=0, up=True):
    t = sorted(set(x for x in voice(sym, 64) + voice(sym, 76)))
    seq = t if up else t[::-1]
    P.raw('vibes', [(j * .5, 1.0, seq[j % len(seq)], clip(40 + v + (4 if j % 4 == 0 else 0))) for j in range(8)], b)


def bass(b, sym, kind, v=0):
    r = root(sym, lo=31)
    if kind == 'two':
        P.raw('bass', [(0, 1.8, r, clip(80 + v)), (2, 1.8, r + 7, clip(70 + v))], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(62 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro: the aurora and the plucks
    aurora(i, CH[i], v=2, up=i % 2 == 0)
    pizz(i, CH[i], v=-10 + i * 3, cello=i >= 2)
    if i >= 2:
        P.raw('glock', [(1.5 + i * .5, .5, voice(CH[i], 79)[-1], 44)], i)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        ride(b, 'ride', i % 4, v=v, fill=i == 7)
        pizz(b, CH[b], v - 4)
        bass(b, CH[b], 'two', v - 6)
        wind(P, 'clar', VERSE[i], b, clip(66 + v))
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, clip(60 + v))
        if i % 4 == 0:
            aurora(b, CH[b], -6, up=True)


def chorus(b0, v=0):
    for i in range(8):
        b = b0 + i
        ride(b, 'full', i % 4, v=v, crash=(100 + v) if i in (0, 4) else 0, fill=i == 7)
        pizz(b, CH[b], v)
        bass(b, CH[b], 'two', v - 2)
        wind(P, 'clar', HOOK[i], b, clip(72 + v), octave=-1)    # v2: the clarinet sang it up to D6 and the flute to D7: pres -12.9
        wind(P, 'flute', HOOK[i], b, clip(76 + v))
        keys(P, b, CH[b], 0, 1.8, 54 + v, part='piano', roll=.02)
        if i % 2 == 1:
            P.raw('glock', [(3.5, .5, voice(CH[b], 79)[-1], clip(46 + v))], b)


verse(4)
chorus(12)
for i in range(4):                       # inter: the pizzicato with the ride
    b = 20 + i
    ride(b, 'ride', i, v=-4, fill=i == 3)
    pizz(b, CH[b], 2)
    bass(b, CH[b], 'two', -6)
    aurora(b, CH[b], -4, up=i % 2 == 0)
verse(24, V2_ANS, v=2)
chorus(32, v=3)
for i in range(8):                       # flute solo
    b = 40 + i
    ride(b, 'ride', i % 4, v=0, fill=i == 7)
    pizz(b, CH[b], -2)
    bass(b, CH[b], 'two', -4)
    wind(P, 'flute', SOLO[i], b, 74 + (i // 4) * 4)
for i in range(8):                       # the aurora: the lights take over, then the band grows back
    b = 48 + i
    grow = max(0, i - 4)
    ride(b, 'only' if i < 6 else 'ride', i % 4, v=-6 + grow * 4, fill=i == 7)
    aurora(b, CH[b], 2, up=i % 2 == 0)
    bass(b, CH[b], 'long', -4 + grow * 3)
    wind(P, 'clar', AURORA[i], b, 56 + i * 2)
    if i >= 4:
        pizz(b, CH[b], -10 + grow * 4, cello=i >= 6)
    P.raw('glock', [(0.5 + (i % 3), .5, voice(CH[b], 79)[-1 - i % 2], 42)], b)
chorus(56, v=6)
for i in range(4):                       # outro
    b = 64 + i
    pizz(b, CH[b], -6 - i * 4, cello=i < 2)
    aurora(b, CH[b], -2 - i * 2, up=i % 2 == 0)
    if i < 2:
        ride(b, 'only', v=-8 - i * 4)
wind(P, 'clar', 'B4:.5 E5:1 G5:.5 B5:2', 64, 60)
wind(P, 'clar', 'D5:4', 66, 52)
# end: Gmaj9 held
keys(P, 68, 'Gmaj9', 0, 4, 50, lo=50, part='piano', roll=.04)
P.raw('vc_pizz', [(0, 3, root('G', lo=36), 66)], 68)
P.raw('bass', [(0, 4, root('G', lo=31), 58)], 68)
P.raw('vibes', [(k * .05, 4, x, 44) for k, x in enumerate([n('B4'), n('D5'), n('F#5'), n('A5'), n('D6')])], 68)
wind(P, 'flute', 'D6:4', 68, 60)
P.raw('glock', [(1, 1, n('B6'), 40)], 68)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['clar', 'clar_s'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'flute', 'flute_s'], 24, 32, 4, depth=8)
F.arch(S, ['flute', 'flute_s'], 40, 48, 4, depth=8)
for a, b in ((12, 20), (32, 40), (56, 64)):
    F.arch(S, ['clar', 'clar_s', 'flute', 'flute_s', 'vn_pizz', 'piano'], a, b, 4, depth=7)
F.hairpin(S, ['drums', 'bass', 'vn_pizz', 'vc_pizz', 'clar'], 52, 56, -2, 8)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
