"""Monster Band 糖果森林 2「糖棒变甜的午后」C 版：「Candy Cane Afternoon」 — 102 BPM, D major, 4/4, 69 bars (~2:48).

2026-11-16, written by hand (not the _forest / _town generators; see city2_c). A sugary afternoon, kids' clapping game:

  * THE CANDY RIFF: the marimba plays a little figure on every beat - a long note and two short ones
    ("DAA-di-di", chord tones) - the striped candy cane. It opens the song alone.
  * THE CLAPPING GAME: claps on 2 and 4 AND on the '&' of 4 ("clap ... clap-clap"), a roll at phrase ends.
  * THE HOOK: up-and-down stripes ("da-di da-di DAA"), flute with the clarinet a third under (sweet, in parallel).
  * Verse: marimba + clarinet together; nylon guitar 'chucks' on 2 & 4; plucked double bass bouncing on the '&'s.
  * A CLAP BREAK: drums + claps + bass, flute and marimba trade two-bar licks. Then a short quiet bridge, the last
    chorus, and an 8-bar tag on the hook's ending.
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   the candy riff alone; claps join in bar 2
  4-7    groove     1   + drums, bass, guitar
  8-15   verse      1   marimba + clarinet tune
  16-23  chorus     2   flute + clarinet in thirds, marimba riff, tambourine on the beat
  24-31  verse2     1   + shaker, flute answers
  32-39  chorus2    2
  40-47  claps      1   the clap break: flute calls, marimba answers
  48-51  bridge     0   vibes, flute long notes, claps only on 2 & 4 softly
  52-59  chorus3    2   everything
  60-67  tag        2   the hook's second half twice; the last four bars get lighter
  68     end        2   D chord held

Run:  python3 render.py monster_band/forest2_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._forest import hand_perc
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, diatonic

F.EP = 'piano'
BPM = 102
VERSE_CH = ['D', 'Bm', 'G', 'A', 'D', 'Bm', 'G', 'A']
CHORUS_CH = ['Em7', 'A', 'D', 'Bm', 'Em7', 'A', 'D', 'D']
PLAN = ([('intro', c) for c in ['D', 'Bm', 'G', 'A']] + [('groove', c) for c in ['D', 'Bm', 'G', 'A']]
        + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('claps', c) for c in VERSE_CH] + [('bridge', c) for c in ['Bm', 'G', 'Em7', 'A']]
        + [('chorus3', c) for c in CHORUS_CH] + [('tag', c) for c in ['Em7', 'A', 'D', 'D', 'Em7', 'A', 'D', 'D']]
        + [('end', 'D')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'claps': 1, 'bridge': 0,
         'chorus3': 2, 'tag': 2, 'end': 2}
# which part sings in each section (the rhythm prototype's melody-led chart follows it; None = no tune, use the groove)
LEAD = {'verse': 'clar', 'verse2': 'clar', 'chorus': 'flute', 'chorus2': 'flute', 'chorus3': 'flute', 'tag': 'flute',
        'claps': ('flute', 'marimba'), 'bridge': 'flute', 'groove': None}
N = len(PLAN)
assert N == 69, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
D_MAJ = (2, 4, 6, 7, 9, 11, 1)

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest2-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Candy Cane Afternoon')
P = Pen(S, 6116)
F.add_band(S, P)
S.dyn[0] = -0.5                     # v1: the quiet bars (riff alone, bridge) were 11 dB under the verse
S.part('nylon', I.nylon_guitar(), db=-9, pan=0.3, verb=0.2, hp=120, peq=[(900, -2, 1.0)])
S.part('bass', I.upright_bass(), db=0, pan=0, verb=0.06, hp=35)
S.part('hp', hand_perc(), db=-15, pan=0.28, verb=0.14)
S.part('clap', I.vcsl_perc(), db=-17, pan=-0.22, verb=0.16)
S.parts['vibes']['db'] = -7
S.parts['marimba']['db'] = -10
P.feel.update(nylon='pluck', hp='tight', clap='tight')
n = P.n

# ------------------------------------------------------------------ melodies (D major)
HOOK = ['G5:.5 E5:.5 G5:.5 B5:.5 A5:2',               # Em7   da-di da-di DAA (the stripes)
        'A5:.5 G5:.5 E5:.5 C#5:.5 E5:2',              # A
        'F#5:.5 D5:.5 F#5:.5 A5:.5 B5:1 A5:1',        # D
        'F#5:2 D5:2',                                 # Bm
        'G5:.5 E5:.5 G5:.5 B5:.5 D6:1 B5:1',          # Em7
        'C#6:.5 B5:.5 A5:.5 G5:.5 E5:1 C#5:1',        # A
        'D5:.5 F#5:.5 A5:1 D6:2',                     # D
        '-:2 A4:.5 B4:.5 D5:.5 E5:.5']                # D     pickup
VERSE = ['A4:.5 -:.5 F#4:.5 A4:.5 D5:1 -:1', 'B4:.5 -:.5 D5:.5 B4:.5 F#4:1 -:1',
         'G4:.5 -:.5 B4:.5 D5:.5 G5:1 F#5:.5 E5:.5', 'E5:2 -:2',
         'A4:.5 -:.5 F#4:.5 A4:.5 D5:1 E5:1', 'F#5:.5 -:.5 D5:.5 B4:.5 D5:1 -:1',
         'B4:.5 D5:.5 G5:.5 F#5:.5 E5:.5 D5:.5 B4:1', 'C#5:2 -:2']
V_ANS = {1: '-:3 A5:.5 B5:.5', 3: '-:2 A5:.5 G5:.5 E5:.5 C#5:.5', 5: '-:3 F#5:.5 A5:.5', 7: '-:2 E5:.5 F#5:.5 G5:.5 A5:.5'}
CALL = ['A5:.5 F#5:.5 A5:.5 D6:.5 -:2', '-:2 F#5:.5 D5:.5 B4:.5 F#4:.5',
        'B5:.5 G5:.5 B5:.5 D6:.5 -:2', '-:2 E5:.5 C#5:.5 A4:.5 E4:.5']
BRIDGE = ['F#5:2 D5:2', 'D5:2 B4:2', 'E5:2 G5:2', 'A5:2 C#6:2']
check_bars(HOOK + VERSE + list(V_ANS.values()) + CALL + BRIDGE)


# ------------------------------------------------------------------ the candy riff, the clapping game
def candy(b, sym, v=0, beats=(0, 1, 2, 3)):
    t = voice(sym, 67)
    ev = []
    for k in beats:                      # DAA-di-di on every beat: the long note is the beat
        ev += [(k, .5, t[0], clip(66 + v + (6 if k == 0 else 0))), (k + .5, .25, t[1], clip(48 + v)), (k + .75, .25, t[2 % len(t)], clip(50 + v))]
    P.raw('marimba', ev, b)


def claps(b, pos=0, v=0):
    ev = [(1, .5, 'clap', clip(82 + v)), (3, .5, 'clap', clip(86 + v))]
    if pos == 3:
        ev += [(2.5, .25, 'clap', clip(64 + v)), (3.25, .25, 'clap', clip(62 + v)), (3.5, .25, 'clap', clip(70 + v))]
    else:
        ev.append((3.5, .25, 'clap', clip(66 + v)))
    P.raw('clap', ev, b)


def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    ev = []
    r = P.r
    if kind == 'light':
        ev += [(0, .5, 'kick', clip(98 + v)), (2, .5, 'kick', clip(86 + v)), (1, .5, 'side', clip(86 + v)), (3, .5, 'side', clip(90 + v))]
        ev += [(j * .5, .25, 'hh', clip((60 if j % 2 == 0 else 34) + v + r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'full':
        ev += [(0, .5, 'kick', clip(106 + v)), (2, .5, 'kick', clip(94 + v)), (1, .5, 'snare', clip(84 + v)), (3, .5, 'snare', clip(88 + v))]
        if pos % 2 == 1:
            ev.append((1.5, .5, 'kick', clip(74 + v)))
        ev += [(j * .5, .25, 'hh', clip((70 if j % 2 == 0 else 44) + v + r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
    elif kind == 'foot':
        ev += [(0, .5, 'kick', clip(80 + v)), (1, .25, 'hh_foot', clip(56 + v)), (3, .25, 'hh_foot', clip(60 + v))]
    if fill:
        ev += [(3.25, .25, 'snare', clip(74 + v)), (3.5, .25, 'tom_hi', clip(84 + v)), (3.75, .25, 'tom_lo', clip(94 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def bass(b, sym, kind, v=0):
    r = root(sym, lo=31)
    if kind == 'bounce':                 # root on 1 and 3, the fifth bouncing on the '&' of 2 and of 4
        P.raw('bass', [(0, .9, r, clip(90 + v)), (1.5, .4, r + 7, clip(70 + v)), (2, .9, r, clip(84 + v)), (3.5, .4, r + 7, clip(68 + v))], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(64 + v))], b)


def chuck(b, sym, v=0):
    """Nylon guitar strums on 2 and 4."""
    vs = voice(sym, 57)
    P.raw('nylon', [(k + i * .012, .35, x, clip(66 + v - i * 2)) for k in (1, 3) for i, x in enumerate(vs)], b)


# ================================================================== the song
for i in range(4):                       # intro: the candy riff alone, claps from bar 2
    candy(i, CH[i], v=4 + i * 2)
    if i >= 2:
        claps(i, i, v=-14)
for i in range(4):                       # groove
    b = 4 + i
    candy(b, CH[b], v=-2)
    kit(b, 'light', i, v=-2, crash=92 if i == 0 else 0, fill=i == 3)
    bass(b, CH[b], 'bounce', -4)
    chuck(b, CH[b], -4)
    claps(b, i, v=-8)


def verse(b0, answers=None, shaker=False, v=0):
    for i in range(8):
        b = b0 + i
        kit(b, 'light', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], 'bounce', v)
        chuck(b, CH[b], v)
        P.add('marimba', VERSE[i], b, vel=clip(70 + v))
        wind(P, 'clar', VERSE[i], b, clip(64 + v))
        claps(b, i % 4, v=v - 10)
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, clip(60 + v))
        if shaker:
            P.raw('hp', [(j * .5, .25, 'shk_dn' if j % 2 == 0 else 'shk_up', clip((56 if j % 2 == 0 else 34) + v)) for j in range(8)], b)


def chorus(b0, v=0, bars=range(8), riff=True):
    for i in bars:
        b = b0 + (i - bars[0])
        kit(b, 'full', i % 4, v=v, crash=(102 + v) if i in (0, 4) else 0, fill=i == 7)
        bass(b, CH[b], 'bounce', v + 4)
        chuck(b, CH[b], v)
        claps(b, i % 4, v=v - 4)
        P.raw('hp', [(k, .5, 'tamb', clip((70 if k in (1, 3) else 56) + v)) for k in range(4)], b)   # tambourine ON the beats
        wind(P, 'flute', HOOK[i], b, clip(84 + v))
        wind(P, 'clar', diatonic(P, HOOK[i], -2, D_MAJ), b, clip(70 + v), octave=-1)
        if riff:
            candy(b, CH[b], v=v - 8, beats=(0, 2))
        keys(P, b, CH[b], 0, 1.6, 54 + v, part='piano', roll=.02)


verse(8)
chorus(16)
verse(24, V_ANS, shaker=True, v=2)
chorus(32, v=3)
for i in range(8):                       # the clap break
    b = 40 + i
    kit(b, 'full' if i >= 4 else 'light', i % 4, v=-4, fill=i == 7)
    bass(b, CH[b], 'bounce', 0)
    claps(b, i % 4, v=0)
    if i % 2 == 0:
        wind(P, 'flute', CALL[(i // 2) % 2 * 2], b, 78)
    else:
        P.add('marimba', CALL[(i // 2) % 2 * 2 + 1], b, vel=74)
        if i >= 4:
            wind(P, 'clar', CALL[(i // 2) % 2 * 2 + 1], b, 66)
for i in range(4):                       # bridge: quiet
    b = 48 + i
    kit(b, 'foot', v=-4)
    bass(b, CH[b], 'long')
    keys(P, b, CH[b], 0, 3.8, 58, part='piano', roll=.03)
    P.add('vibes', BRIDGE[i], b, vel=48)
    wind(P, 'flute', BRIDGE[i], b, 56 + i * 4)
    P.raw('clap', [(1, .5, 'clap', 54), (3, .5, 'clap', 58)], b)
P.raw('drums', [(2 + j * .25, .25, 'snare', 36 + j * 9) for j in range(8)], 51)
chorus(52, v=6)
for i in range(8):                       # tag: the hook's second half twice, the last four bars lighter
    b = 60 + i
    k = 4 + i % 4
    lighter = i >= 4
    kit(b, 'light' if lighter else 'full', i % 4, v=6 - (i - 3) * 3 if lighter else 6, crash=106 if i == 0 else 0)
    bass(b, CH[b], 'bounce', 4 if not lighter else -2 - (i - 4) * 2)
    chuck(b, CH[b], 0 if not lighter else -6)
    claps(b, i % 4, v=0 if not lighter else -10)
    wind(P, 'flute', HOOK[k], b, 86 if not lighter else 74 - (i - 4) * 3)
    wind(P, 'clar', diatonic(P, HOOK[k], -2, D_MAJ), b, 72 if not lighter else 62, octave=-1)
    candy(b, CH[b], v=-6 if not lighter else -4, beats=(0, 1, 2, 3) if lighter else (0, 2))
# end: the D chord, held; one last candy note
P.raw('drums', [(0, .5, 'kick', 100), (0, 1, 'crash', 96)], 68)
P.raw('bass', [(0, 4, root('D', lo=31), 84)], 68)
keys(P, 68, 'D', 0, 4, 70, lo=57, top=True, part='piano', roll=.03)
P.raw('nylon', [(k * .04, 4, x, 60) for k, x in enumerate(voice('D', 50) + voice('D', 62))], 68)
wind(P, 'flute', 'D6:4', 68, 74)
wind(P, 'clar', 'A5:4', 68, 60, octave=-1)
P.add('marimba', 'D5:.5 F#5:.25 A5:.25 D6:3', 68, vel=66)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['clar', 'clar_s', 'marimba'], 8, 16, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'marimba', 'flute', 'flute_s'], 24, 32, 4, depth=8)
for a, b in ((16, 24), (32, 40), (52, 60)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'piano'], a, b, 4, depth=7)
F.hairpin(S, ['flute', 'flute_s', 'drums', 'bass', 'piano', 'vibes'], 48, 52, -2, 8)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
