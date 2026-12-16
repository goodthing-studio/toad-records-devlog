"""Monster Band 沉睡雪山 1「呼噜声里的黄昏」C 版：「Snoring Dusk」 — 96 BPM, D minor, 4/4, 65 bars (~2:48).

2026-11-16, written by hand (not the _snow / _town generators; see city2_c). Dusk in a snowed-in cabin, the monsters
doze by the stove. A little jazz band, brushes, no horns:

  * BRUSHES: the brush circles ('stir') on every half bar, a brush slap on 2 & 4, the soft kick on 1 & 3. The
    upright bass plays two to the bar in the verse and walks in the chorus.
  * THE HOOK is a lullaby blues on the piano (right hand), the soft vibes doubling it in the chorus:
    long-short-LONG over the minor ii-V's ("D5:1 F5:.5 A5:1.5 G5:1").
  * THE SNORE: a bassoon answers the phrases - one long low note (breathing in) and three falling staccatos
    (breathing out). It has its own short break.
  * Verse 2: the clarinet takes the tune. A jazz-guitar solo. A quiet bridge by the stove. The last chorus with the
    flute; the outro falls asleep, one more snore, a held Dm9.
  * No brass, no sax, no bowed low strings. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   piano alone, the brushes start, a snore in bar 3
  4-11   verse      1   piano tune, brushes, bass in two
  12-19  chorus     2   piano + vibes hook, walking bass, guitar on 2 & 4, clarinet pad
  20-23  snore      1   the bassoon snores, the piano answers
  24-31  verse2     1   clarinet tune, piano answers
  32-39  chorus2    2
  40-47  solo       1   jazz guitar solo over the verse changes
  48-51  bridge     0   by the stove: vibes, piano, brush circles only
  52-59  chorus3    2   + flute
  60-63  outro      0   the piano alone again, the last snore
  64     end        0   Dm9 held

Run:  python3 render.py monster_band/night1_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 96
VERSE_CH = ['Dm7', 'Gm7', 'C7', 'Fmaj7', 'Bbmaj7', 'Em7b5', 'A7', 'Dm7']
CHORUS_CH = ['Bbmaj7', 'A7', 'Dm7', 'G7', 'Gm7', 'C7', 'Fmaj7', 'A7']
PLAN = ([('intro', c) for c in ['Dm7', 'Gm7', 'Dm7', 'A7']] + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('snore', c) for c in ['Dm7', 'Gm7', 'Dm7', 'A7']] + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('solo', c) for c in VERSE_CH] + [('bridge', c) for c in ['Gm7', 'A7', 'Dm7', 'Dm7']]
        + [('chorus3', c) for c in CHORUS_CH] + [('outro', c) for c in ['Dm7', 'Gm7', 'Dm7', 'Dm7']] + [('end', 'Dm9')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'snore': 1, 'verse2': 1, 'chorus2': 2, 'solo': 1, 'bridge': 0, 'chorus3': 2,
         'outro': 0, 'end': 0}
LEAD = {'verse': 'pmel', 'verse2': 'clar', 'chorus': 'pmel', 'chorus2': 'pmel', 'chorus3': 'pmel', 'solo': 'gtr_m',
        'snore': ('bsn', 'pmel'), 'bridge': 'vibes'}
N = len(PLAN)
assert N == 65, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night1-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Snoring Dusk')
P = Pen(S, 9116)
F.add_band(S, P)
S.dyn[0] = -2.0
S.part('pmel', I.grand_piano(), db=-7, pan=-0.08, verb=0.3, hp=110, peq=[(800, -2, 0.9)])
S.part('bass', I.upright_bass(), db=0, pan=0, verb=0.06, hp=35)
S.part('bsn', I.orch('bassoon', 'sus'), db=-7, pan=0.2, verb=0.24, hp=50)
S.parts['vibes']['db'] = -10      # v2: vibes were 38 % of 0.5-2 kHz (pedal down under the whole hook)
S.parts['brush']['db'] = -6       # v2: the brushes were 95 % of 2-5 kHz (pres -10.2; the other new songs -18 ... -20)
S.parts['brush']['lp'] = 7000
S.parts['brush']['peq'] = [(3500, -5, 0.9)]
P.feel.update(pmel='pluck', bsn='lead')
n = P.n

# ------------------------------------------------------------------ melodies (D minor)
HOOK = ['D5:1 F5:.5 A5:1.5 G5:1', 'E5:1 G5:.5 C#5:1.5 E5:1', 'F5:.5 E5:.5 D5:1 A4:2', 'B4:1 D5:1 F5:2',
        'Bb4:1 D5:.5 F5:1.5 E5:1', 'E5:1 G5:.5 Bb5:1.5 A5:1', 'A5:.5 G5:.5 F5:1 E5:1 C5:1', 'C#5:2 E5:1 -:1']
VERSE = ['A4:1.5 F4:.5 D5:2', 'D5:1 Bb4:1 G4:2', 'E4:.5 G4:.5 Bb4:1 C5:2', 'A4:3 -:1',
         'D5:1.5 C5:.5 Bb4:1 A4:1', 'G4:1 Bb4:1 D5:2', 'C#5:1.5 E5:.5 G5:1 E5:1', 'D5:3 -:1']
SNORE = 'D2:2 -:.5 A2:.5 F2:.5 D2:.5'                      # breathe in ... and out, three steps down
V2_ANS = {1: '-:2 F5:.5 D5:.5 Bb4:1', 3: '-:3 E5:.5 G5:.5', 5: '-:2 E5:.5 G5:.5 Bb5:1', 7: '-:2 A4:.5 C#5:.5 E5:1'}
SOLO = ['A4:.5 C5:.5 E5:.5 F5:.5 A5:1 G5:1', 'F5:.5 D5:.5 Bb4:.5 G4:.5 A4:1 Bb4:1', 'C5:.5 E5:.5 G5:.5 Bb5:.5 A5:1 G5:1',
        'F5:1.5 E5:.5 C5:2', 'D5:.5 F5:.5 A5:.5 C6:.5 Bb5:1 A5:1', 'G5:.5 E5:.5 Bb4:.5 D5:.5 C5:1 Bb4:1',
        'A4:.5 C#5:.5 E5:.5 G5:.5 F5:1 E5:1', 'D5:2 -:2']
BRIDGE = ['D5:2 Bb4:2', 'C#5:2 E5:2', 'F5:3 E5:1', 'D5:4']
check_bars(HOOK + VERSE + [SNORE] + list(V2_ANS.values()) + SOLO + BRIDGE)


def brushes(b, kind, pos=0, v=0, fill=False):
    ev = []
    if kind in ('two', 'walk'):          # brush circles every half bar, slap on 2 & 4, soft kick 1 & 3
        ev += [(0, 2, 'stir', clip(28 + v)), (2, 2, 'stir', clip(26 + v))]
        ev += [(1, .5, 'snare', clip((82 if kind == 'walk' else 74) + v)), (3, .5, 'snare', clip((86 if kind == 'walk' else 78) + v))]
        ev += [(0, .5, 'kick', clip(70 + v)), (2, .5, 'kick', clip(62 + v)), (1, .25, 'hh_foot', clip(54 + v)), (3, .25, 'hh_foot', clip(58 + v))]
        if kind == 'walk':
            ev += [(k + .5, .25, 'hh_tight', clip(30 + v)) for k in range(4)]
        if pos == 3 and not fill:
            ev.append((3.5, .25, 'edge', clip(52 + v)))
    elif kind == 'circles':
        ev += [(0, 2, 'stir', clip(32 + v)), (2, 2, 'stir', clip(30 + v)), (1, .25, 'hh_foot', clip(48 + v)), (3, .25, 'hh_foot', clip(52 + v))]
    if fill:
        ev += [(3, .25, 'snare', clip(70 + v)), (3.5, .25, 'tom_hi', clip(72 + v)), (3.75, .25, 'tom_lo', clip(78 + v))]
    P.raw('brush', ev, b)


def bass(b, sym, nxt, kind, v=0):
    r = root(sym, lo=28)
    f = r + 7
    if kind == 'two':
        P.raw('bass', [(0, 1.8, r, clip(80 + v)), (2, 1.8, f, clip(70 + v))], b)
    elif kind == 'walk':                 # root, third, fifth, a chromatic step into the next chord
        third = r + (3 if 'm' in sym.split('/')[0] else 4)
        nr = root(nxt, lo=28) if nxt else r
        app = nr + 1 if nr + 1 < r + 12 and abs(nr + 1 - f) > 1 else nr - 1
        P.raw('bass', [(0, .9, r, clip(88 + v)), (1, .9, third, clip(70 + v)), (2, .9, f, clip(80 + v)), (3, .9, app, clip(68 + v))], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(64 + v))], b)


def comp(b, sym, kind, v=0):
    if kind == 'jazz':                   # rootless piano chords on the '&' of 2 and of 4, soft; guitar on 2 & 4
        keys(P, b, sym, 1.5, .5, 56 + v, lo=52, part='piano')
        keys(P, b, sym, 3.5, .45, 50 + v, lo=52, part='piano')
        for k in (1, 3):
            P.raw('gtr_c', [(k + i * .01, .3, x, clip(60 + v + P.r.randint(-3, 3))) for i, x in enumerate(voice(sym, 57)[-3:])], b)
    elif kind == 'long':
        keys(P, b, sym, 0, 3.8, 46 + v, lo=52, part='piano', roll=.03)


def snore(b, v=0, beat=0):
    P.add('bsn', SNORE if beat == 0 else '-:2 ' + 'D2:1 A2:.25 F2:.25 D2:.5', b, vel=clip(70 + v))


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ================================================================== the song
for i in range(4):                       # intro: the piano alone, the brushes come in
    b = i
    keys(P, b, CH[b], 0, 3.6, 46 + i * 3, lo=52, part='piano', roll=.03)
    P.add('pmel', ['A4:1.5 F4:.5 D5:2', 'D5:1 Bb4:1 G4:2', 'F5:.5 E5:.5 D5:1 A4:2', 'C#5:2 E5:1 -:1'][i], b, vel=58 + i * 2)
    if i >= 1:
        brushes(b, 'circles', v=-6 + i * 3)
    if i >= 2:
        bass(b, CH[b], nxt_of(b), 'long', -6)
snore(3, v=-6)


def verse(b0, part='pmel', answers=None, v=0):
    for i in range(8):
        b = b0 + i
        brushes(b, 'two', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'two', v)
        comp(b, CH[b], 'jazz', v)
        if part == 'pmel':
            P.add('pmel', VERSE[i], b, vel=clip(66 + v))
        else:
            wind(P, 'clar', VERSE[i], b, clip(66 + v))
        if answers and i in answers:
            P.add('pmel', answers[i], b, vel=clip(58 + v))
        if i in (3, 7) and part == 'pmel':
            snore(b, v - 10, beat=2)


def chorus(b0, v=0, flute=False):
    for i in range(8):
        b = b0 + i
        brushes(b, 'walk', i % 4, v=v + 4, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'walk', v)
        comp(b, CH[b], 'jazz', v + 4)
        P.add('pmel', HOOK[i], b, vel=clip(74 + v))
        P.add('vibes', HOOK[i], b, vel=46)
        P.raw('clar', [(0, 3.8, voice(CH[b], 55)[0], clip(44 + v))], b)          # a soft low pad: the chord's lowest tone
        if flute:
            wind(P, 'flute', HOOK[i], b, clip(78 + v))


verse(4)
chorus(12)
for i in range(4):                       # the snore break
    b = 20 + i
    brushes(b, 'two', i, v=-2, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'two', -2)
    if i % 2 == 0:
        snore(b, 4)
    else:
        P.add('pmel', ['-:2 D5:.5 F5:.5 A5:1', '-:2 C#5:.5 E5:.5 G5:.5 A5:.5'][i // 2], b, vel=66)
        comp(b, CH[b], 'jazz', -2)
verse(24, 'clar', V2_ANS, v=2)
chorus(32, v=3)
for i in range(8):                       # jazz guitar solo
    b = 40 + i
    brushes(b, 'walk', i % 4, v=-2, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 'walk', -4)
    keys(P, b, CH[b], 1.5, .5, 54, lo=52, part='piano')
    keys(P, b, CH[b], 3.5, .45, 48, lo=52, part='piano')
    P.add('gtr_m', SOLO[i], b, vel=74 + (i // 4) * 4)
    P.add('gtr_m', SOLO[i], b, vel=52 + (i // 4) * 4, octave=-1)
for i in range(4):                       # bridge: by the stove
    b = 48 + i
    brushes(b, 'circles', v=-2)
    bass(b, CH[b], nxt_of(b), 'long')
    comp(b, CH[b], 'long')
    P.add('vibes', BRIDGE[i], b, vel=46)
    wind(P, 'clar', BRIDGE[i], b, 52 + i * 3, octave=-1)
P.raw('brush', [(2 + j * .25, .25, 'snare', 30 + j * 7) for j in range(8)], 51)
chorus(52, v=6, flute=True)
for i in range(4):                       # outro: falling asleep
    b = 60 + i
    keys(P, b, CH[b], 0, 3.6, 50 - i * 3, lo=52, part='piano', roll=.03)
    if i < 2:
        brushes(b, 'circles', v=-4 - i * 4)
        bass(b, CH[b], nxt_of(b), 'long', -4 - i * 4)
P.add('pmel', 'D5:1 F5:.5 A5:1.5 G5:1', 60, vel=62)
P.add('pmel', 'F5:.5 E5:.5 D5:1 A4:2', 61, vel=56)
snore(62, -2)
P.add('pmel', 'D5:4', 63, vel=50)
# end: Dm9 held
keys(P, 64, 'Dm9', 0, 4, 54, lo=50, part='piano', roll=.04)
P.raw('bass', [(0, 4, root('Dm9', lo=28), 62)], 64)
P.raw('vibes', [(k * .03, 4, x, 44) for k, x in enumerate([n('F5'), n('A5'), n('C6'), n('E6')])], 64)
P.add('bsn', 'D2:1 -:3', 64, vel=50)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['pmel', 'piano'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'pmel'], 24, 32, 4, depth=8)
F.arch(S, ['gtr_m'], 40, 48, 4, depth=8)
for a, b in ((12, 20), (32, 40), (52, 60)):
    F.arch(S, ['pmel', 'flute', 'flute_s', 'piano'], a, b, 4, depth=7)
F.hairpin(S, ['brush', 'bass', 'piano', 'clar'], 48, 52, -2, 8)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
