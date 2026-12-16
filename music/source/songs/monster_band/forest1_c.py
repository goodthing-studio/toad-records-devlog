"""Monster Band 糖果森林 1「还没睡醒的草地」C 版：「Sleepy Meadow」 — 98 BPM, F major, 4/4, 69 bars (~2:55).

2026-11-16, written by hand (not the _forest / _town generators; see city2_c). The meadow is still yawning:

  * THE GUITAR is the clock: a real nylon-string guitar (FreePats, CC0) Travis-picks the whole song - the thumb on
    every beat (root / fifth), the fingers on the '&'s. The beat never disappears, even when the drums do.
  * THE HOOK is a yawn and a stretch: long-short-LONG ("F5:1.5 G5:.5 A5:2"), flute, every chorus; the marimba
    and a soft glockenspiel catch the long notes (morning light).
  * Verse: a sleepy low clarinet, long notes. Drums only wake up gradually: hat foot -> cross-stick -> sticks.
  * The forest band: upright bass pluck, hand percussion (claves, cabasa, shaker, tambourine on the BEAT), light kit.
  * Form: intro (guitar alone) / verse / chorus / interlude / verse / chorus / marimba solo / a nap (bridge) /
    the last chorus / the meadow falls asleep again (outro) / held chord.
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   guitar alone, the flute's first yawn in bar 2
  4-11   verse      1   clarinet, cross-stick 2 & 4, shaker
  12-19  chorus     2   flute hook + marimba, sticks, tambourine on 2 & 4, claves pickup
  20-23  inter      1   the guitar plays the yawn
  24-31  verse2     1   clarinet, the flute answers
  32-39  chorus2    2   hook + clarinet a third under
  40-47  solo       1   the marimba plays around the hook over the verse chords
  48-51  nap        0   bridge: drums stop, vibes + clarinet, guitar keeps the time
  52-55  wake       1   the drums come back one by one
  56-63  chorus3    2   everything, glockenspiel on the long notes
  64-67  outro      0   back to the guitar alone, the last yawn
  68     end        0   F chord held

Run:  python3 render.py monster_band/forest1_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys, parse
from songs.monster_band._forest import hand_perc
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, diatonic

F.EP = 'piano'
BPM = 98
VERSE_CH = ['F', 'Am7', 'Bb', 'C', 'Dm', 'Bb', 'Gm7', 'C7sus']
CHORUS_CH = ['Bb', 'C', 'Am7', 'Dm', 'Gm7', 'C', 'F', 'F']
PLAN = ([('intro', c) for c in ['F', 'Bb', 'F', 'C']]
        + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('inter', c) for c in ['F', 'Bb', 'F', 'C']]
        + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('solo', c) for c in VERSE_CH]
        + [('nap', c) for c in ['Dm', 'Bb', 'F/A', 'Gm7']] + [('wake', c) for c in ['Dm', 'Bb', 'C', 'C7']]
        + [('chorus3', c) for c in CHORUS_CH]
        + [('outro', c) for c in ['F', 'Bb', 'F', 'F']] + [('end', 'F')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'chorus2': 2, 'solo': 1, 'nap': 0, 'wake': 1,
         'chorus3': 2, 'outro': 0, 'end': 0}
# which part sings in each section (the rhythm prototype's melody-led chart follows it; None = no tune, use the groove)
LEAD = {'verse': 'clar', 'verse2': 'clar', 'chorus': 'flute', 'chorus2': 'flute', 'chorus3': 'flute', 'solo': 'marimba',
        'nap': 'clar', 'wake': 'clar', 'inter': None}
N = len(PLAN)
assert N == 69, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
F_MAJ = (5, 7, 9, 10, 0, 2, 4)

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest1-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Sleepy Meadow')
P = Pen(S, 5116)
F.add_band(S, P)
S.dyn[0] = -4.5                     # v1: quiet bars only 4.3 dB under the verse (target 5-7)
S.part('nylon', I.nylon_guitar(), db=-5, pan=-0.18, verb=0.22, hp=70, peq=[(900, -2, 1.0)])
S.part('bass', I.upright_bass(), db=0, pan=0, verb=0.06, hp=35)            # the forest's bass: a plucked double bass
S.part('hp', hand_perc(), db=-15, pan=0.28, verb=0.14)
S.part('glock', I.glock(), db=-19, pan=0.3, verb=0.3, lp=6000, peq=[(3000, -4, 1.0)])
S.parts['vibes']['db'] = -7
P.feel.update(nylon='pluck', hp='tight', glock='pluck')
n = P.n

# ------------------------------------------------------------------ melodies (F major)
HOOK = ['F5:1.5 G5:.5 A5:2',                     # Bb    the yawn: long-short-LONG
        'G5:.5 F5:.5 E5:.5 C5:.5 G5:2',          # C
        'E5:1.5 F5:.5 G5:2',                     # Am7   the yawn again, lower
        'F5:.5 E5:.5 D5:.5 A4:.5 D5:2',          # Dm
        'D5:1.5 F5:.5 Bb5:2',                    # Gm7   the biggest stretch
        'A5:.5 G5:.5 E5:.5 C5:.5 E5:1 G5:1',     # C
        'F5:3 -:1',                              # F
        '-:2 C5:.5 D5:.5 E5:.5 G5:.5']           # F     pickup
VERSE = ['A4:2 C5:1 A4:1', 'G4:2 E4:2', 'F4:1 A4:1 D5:1 C5:1', 'G4:3 -:1',
         'A4:1.5 F4:.5 D4:2', 'F4:1 G4:1 Bb4:2', 'Bb4:1.5 A4:.5 G4:2', 'C5:2 -:2']
V_ANS = {1: '-:2 C6:.5 A5:.5 G5:1', 3: '-:3 E5:.5 G5:.5', 5: '-:2 F5:.5 D5:.5 Bb4:1', 7: '-:2 G5:.5 A5:.5 Bb5:.5 C6:.5'}
SOLO = ['C5:.5 F5:.5 A5:.5 C6:.5 A5:1 F5:1', 'E5:.5 G5:.5 C6:.5 E6:.5 C6:2', 'D5:.5 F5:.5 Bb5:.5 D6:.5 Bb5:1 F5:1',
        'C6:.5 Bb5:.5 G5:.5 E5:.5 C5:2', 'D5:.5 F5:.5 A5:.5 D6:.5 A5:1 F5:1', 'D5:.5 F5:.5 Bb5:.5 F5:.5 D5:2',
        'Bb4:.5 D5:.5 G5:.5 Bb5:.5 A5:1 G5:1', 'F5:1 E5:1 C5:2']
NAP = ['A4:4', 'F4:2 D4:2', 'C5:3 A4:1', 'Bb4:4', 'A4:2 D5:2', 'D5:2 F5:2', 'E5:2 G5:2', 'G5:2 Bb5:2']
check_bars(HOOK + VERSE + list(V_ANS.values()) + SOLO + NAP)


# ------------------------------------------------------------------ the guitar: Travis picking (the song's clock)
def travis(b, sym, v=0, roll=False):
    r, iv, sl = parse(sym)
    bass_r = 40 + (r - 40) % 12 if sl is None else 40 + (sl - 40) % 12          # E2..D#3
    fifth = bass_r + 7 if bass_r + 7 <= 52 else bass_r - 5
    top = voice(sym, 60)[-2:]                                                    # two upper chord tones
    ev = []
    for k in range(4):
        ev.append((k, .9, bass_r if k % 2 == 0 else fifth, clip((72 if k == 0 else 62) + v + P.r.randint(-3, 3))))
        ev.append((k + .5, .45, top[(k + 1) % 2], clip(48 + v + P.r.randint(-4, 4))))
        if k in (0, 2) and roll:
            ev.append((k, .9, top[k // 2 % 2] + 12, clip(44 + v)))
    P.raw('nylon', ev, b)


# ------------------------------------------------------------------ drums and percussion
def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    r = P.r
    if kind == 'foot':                   # just the hat foot on 2 & 4
        ev += [(1, .25, 'hh_foot', clip(58 + v)), (3, .25, 'hh_foot', clip(62 + v))]
    elif kind == 'light':                # kick 1, cross-stick 2 & 4, 8th hats soft
        ev += [(0, .5, 'kick', clip(96 + v)), (1, .5, 'side', clip(90 + v)), (3, .5, 'side', clip(94 + v))]
        if pos % 2 == 1:
            ev.append((2.5, .5, 'kick', clip(70 + v)))
        ev += [(j * .5, .25, 'hh', clip((56 if j % 2 == 0 else 32) + v + r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'sticks':               # kick 1 & 3, snare 2 & 4 (gentle), 8th hats
        ev += [(0, .5, 'kick', clip(104 + v)), (2, .5, 'kick', clip(92 + v)), (1, .5, 'snare', clip(88 + v)), (3, .5, 'snare', clip(92 + v))]
        if pos == 3 and not fill:
            ev.append((3.5, .5, 'kick', clip(72 + v)))
        ev += [(j * .5, .25, 'hh', clip((70 if j % 2 == 0 else 42) + v + r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
    if fill:
        ev += [(3, .25, 'snare', clip(80 + v)), (3.5, .25, 'tom_hi', clip(84 + v)), (3.75, .25, 'tom_lo', clip(92 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def perc(b, kind, v=0):
    if kind == 'shaker':                 # 8ths, the accent ON the beat (never the '&': lesson of city 3)
        P.raw('hp', [(j * .5, .25, 'shk_dn' if j % 2 == 0 else 'shk_up', clip((58 if j % 2 == 0 else 36) + v + P.r.randint(-3, 3))) for j in range(8)], b)
    elif kind == 'chorus':               # tambourine 2 & 4, claves on the '&' of 4 (a pickup into the ONE), cabasa 8ths soft
        P.raw('hp', [(1, .5, 'tamb', clip(68 + v)), (3, .5, 'tamb', clip(72 + v)), (3.5, .25, 'clave', clip(60 + v))]
              + [(j * .5, .25, 'cabasa', clip((44 if j % 2 == 0 else 28) + v)) for j in range(8)], b)


def bass(b, sym, nxt, kind, v=0):
    r = root(sym, lo=28)
    if kind == 'two':                    # on 1 and 3 (root, fifth), like the guitar's thumb
        f = r + 7
        P.raw('bass', [(0, 1.6, r, clip(80 + v)), (2, 1.4, f, clip(70 + v))], b)
    elif kind == 'walk':                 # chorus: root on 1, a step on 2, fifth on 3, a step toward the next chord on 4
        nr = root(nxt, lo=28) if nxt else r
        P.raw('bass', [(0, .9, r, clip(88 + v)), (1, .9, r + 4 if 'm' not in sym.split('/')[0] else r + 3, clip(70 + v)),
                       (2, .9, r + 7, clip(80 + v)), (3, .9, nr - 1 if nr - 1 > r else nr + 2, clip(70 + v))], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(62 + v))], b)


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ================================================================== the song
for i in range(4):                       # intro: the guitar alone
    travis(i, CH[i], v=-6 + i * 2)
wind(P, 'flute', 'F5:1.5 G5:.5 A5:2', 2, 56)        # the first yawn
wind(P, 'flute', 'G5:1 E5:1 C5:2', 3, 52)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        travis(b, CH[b], v=v)
        kit(b, 'light', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'two', v)
        perc(b, 'shaker', v - 6)
        wind(P, 'clar', VERSE[i], b, 60 + v + (6 if i >= 4 else 0))
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, 58 + v)


def chorus(b0, v=0, harm=False, glock=False):
    for i in range(8):
        b = b0 + i
        travis(b, CH[b], v=v + 4, roll=True)
        kit(b, 'sticks', i % 4, v=v, crash=(100 + v) if i in (0, 4) else 0, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'walk', v)
        perc(b, 'chorus', v)
        wind(P, 'flute', HOOK[i], b, clip(82 + v))
        P.add('marimba', HOOK[i], b, vel=clip(64 + v), octave=-1)
        keys(P, b, CH[b], 0, 1.8, 56 + v, part='piano', roll=.02)
        if harm:
            wind(P, 'clar', diatonic(P, HOOK[i], -2, F_MAJ), b, clip(66 + v), octave=-1)
        if glock and i in (0, 2, 4, 6):
            P.add('glock', '-:2 ' + HOOK[i].split()[-1], b, vel=56)     # morning light on the long notes


verse(4)
chorus(12)
for i in range(4):                       # inter: the guitar plays the yawn
    b = 20 + i
    travis(b, CH[b], v=-2)
    kit(b, 'light', i, v=-4, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'two', -4)
    perc(b, 'shaker', -8)
    P.add('nylon', ['C5:1.5 D5:.5 F5:2', 'D5:1.5 F5:.5 Bb5:2', 'A5:1.5 G5:.5 F5:2', 'E5:1 G5:1 C6:2'][i], b, vel=66)
verse(24, V_ANS, v=2)
chorus(32, v=3, harm=True)
for i in range(8):                       # solo: the marimba plays around the hook
    b = 40 + i
    travis(b, CH[b], v=0)
    kit(b, 'sticks', i % 4, v=-8, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 'two', 0)
    perc(b, 'shaker', -4)
    P.add('marimba', SOLO[i], b, vel=72 + (i // 4) * 4)
for i in range(8):                       # nap (quiet) and wake
    b = 48 + i
    travis(b, CH[b], v=-8 + max(0, i - 4) * 3)
    if i < 4:
        kit(b, 'foot')
        bass(b, CH[b], nxt_of(b), 'long')
        P.add('vibes', NAP[i], b, vel=44, octave=1)
        wind(P, 'clar', NAP[i], b, 54)
    else:
        kit(b, ['foot', 'light', 'light', 'sticks'][i - 4], i - 4, v=-8 + (i - 4) * 4, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'two', -6 + (i - 4) * 3)
        perc(b, 'shaker', -10 + (i - 4) * 3)
        wind(P, 'clar', NAP[i], b, 58 + (i - 4) * 4)
        wind(P, 'flute', NAP[i], b, 54 + (i - 4) * 5, octave=1)
chorus(56, v=6, harm=True, glock=True)
for i in range(4):                       # outro: the meadow falls asleep
    b = 64 + i
    travis(b, CH[b], v=-4 - i * 3)
    if i == 0:
        kit(b, 'light', 0, v=-10)
        bass(b, CH[b], nxt_of(b), 'two', -8)
    if i == 1:
        kit(b, 'foot', v=-6)
wind(P, 'flute', 'F5:1.5 G5:.5 A5:2', 64, 62)        # one more yawn
wind(P, 'flute', 'G5:1.5 F5:.5 D5:2', 65, 58)
wind(P, 'flute', 'C5:4', 66, 52)
P.add('glock', 'A5:2 -:2', 66, vel=46)
# end: the F chord, held
travis(68, 'F', v=-10)
P.raw('nylon', [(k * .05, 4, x, 54) for k, x in enumerate([41, 48, 53, 57, 60, 65])], 68)
P.raw('bass', [(0, 4, root('F', lo=28), 60)], 68)
wind(P, 'flute', 'A5:4', 68, 56)
wind(P, 'clar', 'F4:4', 68, 50)
P.raw('vibes', [(k * .03, 4, x, 42) for k, x in enumerate([n('A5'), n('C6'), n('F6')])], 68)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['clar', 'clar_s', 'nylon'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'flute', 'flute_s', 'nylon'], 24, 32, 4, depth=8)
for a, b in ((12, 20), (32, 40), (56, 64)):
    F.arch(S, ['flute', 'flute_s', 'marimba', 'clar', 'clar_s', 'piano'], a, b, 4, depth=7)
F.arch(S, ['marimba'], 40, 48, 4, depth=8)
F.hairpin(S, ['drums', 'bass', 'nylon', 'clar', 'clar_s', 'flute', 'flute_s'], 52, 56, -4, 6)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]   # the top layer slaps
F.finish(S)
