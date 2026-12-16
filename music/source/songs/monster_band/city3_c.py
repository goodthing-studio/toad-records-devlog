"""Monster Band 玩具小镇 3（终章）「灯全亮了的游乐场」C 版：「霓虹游乐场」 — 116 BPM, A minor, 4/4, 76 bars (~2:41).

2026-11-16, written by hand (not the _town generator; see city2_c). The finale of the town, with the 8-bar BOSS
DUEL. Its own identity, different from city 1 (toy march) and city 2 (soul-pop):

  * DISCO drive: kick on every beat, open hat on every '&', snare + clap on 2 & 4; the bass jumps octaves in
    8ths. The fair's lights are all on and nothing stops.
  * Minor key, a carousel tune: the intro is a carousel melody on vibes; the verse is the clarinet tiptoeing in
    staccato (someone sneaking through the fair at night); the chorus hook is a bright 8th-note figure on
    xylophone with the flute an octave under ("ta-ta-ta TAA-ta TAA").
  * The BOSS DUEL (S.boss_bar): two-bar call and response x4, the shape the game's boss uses. Call bars: the
    Clockwork Conductor's command - bassoon + clarinet staccato, long bass, only kick on 1 & 3 and the hat foot,
    so the boss's own sounds have room. Answer bars: the whole band on the beat, piano on every beat, so any
    pattern the player answers with lands on something.
  * Victory: the chorus once more, ending on A MAJOR (the last chord turns bright: the town is saved).
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl  what happens
  0-3    intro      0   carousel tune on vibes, hats ticking, swelling; snare roll into bar 4
  4-11   verse      1   clarinet tiptoe (staccato), four-on-the-floor kick, 16th hats, cross-stick 2 & 4
  12-15  pre        1   flute + clarinet climb in 8ths, snare 8ths growing
  16-23  chorus     2   xylophone + flute hook, full disco
  24-31  verse2     1   clarinet, the marimba answers
  32-35  pre        1
  36-43  chorus2    2   hook + clarinet low an octave under the flute
  44-51  ride       1   v2: the carousel tune on xylophone + flute over the verse chords, the band turning
  52-55  break      0   kick on 1, hats; the conductor appears (bassoon), roll into the duel
  56-63  boss       2   call (even bars) / answer (odd bars)
  64-71  victory    2   the chorus, everything, last chord A major
  72-74  tag        2   the hook's opening once more, in A major colours
  75     end        2   A major, crash

Run:  python3 render.py monster_band/city3_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 116
CHORUS = ['F', 'G', 'Em', 'Am', 'F', 'G', 'E7', 'Am']
PLAN = ([('intro', c) for c in ['Am', 'Am', 'F', 'E']]
        + [('verse', c) for c in ['Am', 'Am', 'F', 'G', 'Am', 'Am', 'F', 'G']]
        + [('pre', c) for c in ['Dm', 'Em', 'F', 'E7']]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in ['Am', 'Am', 'F', 'G', 'Am', 'Am', 'F', 'G']]
        + [('pre2', c) for c in ['Dm', 'Em', 'F', 'E7']]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in ['Am', 'Am', 'F', 'G', 'Am', 'Am', 'F', 'G']]
        + [('break', c) for c in ['Am', 'F', 'Dm', 'E']]
        + [('boss', c) for c in ['Am', 'Am', 'F', 'F', 'Dm', 'Dm', 'E', 'E']]
        + [('victory', c) for c in CHORUS[:7] + ['A']]
        + [('tag', c) for c in ['F', 'G', 'A']]
        + [('end', 'A')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2, 'ride': 1, 'break': 0, 'boss': 2,
         'victory': 2, 'tag': 2, 'end': 2}
N = len(PLAN)
assert N == 76, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('city3-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Neon Fairground')  # v2: tail 4 s faded the last chord's room away
S.boss_bar = SEC.index('boss')           # written into the grid: the game puts the boss duel here
P = Pen(S, 3116)
F.add_band(S, P)
S.dyn[0] = -3.0
S.part('xylo', I.xylophone(), db=-11, pan=0.24, verb=0.22, lp=7500, peq=[(3000, -3, 1.0)])
S.part('clap', I.vcsl_perc(), db=-19, pan=-0.2, verb=0.16)
S.parts['vibes']['db'] = -6
S.parts['gtr']['db'] = -18
P.feel.update(xylo='pluck', clap='tight')
n = P.n

# ------------------------------------------------------------------ melodies (A minor)
CAROUSEL = ['E5:1 A5:1 C6:1 B5:1', 'A5:2 E5:2', 'F5:1 A5:1 C6:1 A5:1', 'G#5:2 B5:2']
VERSE = ['A4:.5 -:.5 C5:.5 -:.5 E5:.5 D5:.5 C5:1', 'B4:.5 -:.5 A4:.5 -:.5 G4:1 A4:1',
         'A4:.5 -:.5 C5:.5 -:.5 F5:.5 E5:.5 D5:1', 'D5:1 B4:1 G4:2',
         'A4:.5 -:.5 C5:.5 -:.5 E5:.5 D5:.5 C5:1', 'B4:.5 -:.5 C5:.5 -:.5 D5:1 E5:1',
         'A5:.5 -:.5 G5:.5 -:.5 F5:.5 E5:.5 D5:1', 'E5:2 D5:2']
V2_ANS = {1: '-:2 E6:.5 C6:.5 B5:.5 A5:.5', 3: '-:2 D6:.5 B5:.5 G5:.5 D5:.5', 5: '-:2 E6:.5 C6:.5 B5:.5 A5:.5',
          7: '-:2 G5:.5 B5:.5 D6:.5 E6:.5'}       # marimba answers (verse 2)
PRE = ['D5:.5 E5:.5 F5:.5 A5:.5 D5:.5 E5:.5 F5:.5 A5:.5', 'E5:.5 G5:.5 B5:.5 G5:.5 E5:.5 G5:.5 B5:.5 G5:.5',
       'F5:.5 A5:.5 C6:.5 A5:.5 F5:.5 A5:.5 C6:.5 A5:.5', 'G#5:1 B5:1 D6:1 E6:1']
HOOK = ['A5:.5 G5:.5 A5:.5 C6:1 A5:.5 G5:1',      # F     ta-ta-ta TAA-ta TAA
        'B5:.5 A5:.5 B5:.5 D6:1 B5:.5 G5:1',      # G     the same, a step up
        'G5:.5 E5:.5 G5:.5 B5:1 G5:.5 E5:1',      # Em
        'A5:3 -:1',                               # Am
        'A5:.5 G5:.5 A5:.5 C6:1 A5:.5 G5:1',      # F
        'B5:.5 A5:.5 B5:.5 D6:1 E6:.5 D6:1',      # G     the top
        'G#5:1 B5:1 D6:1 G#5:1',                  # E7
        'A5:2 -:2']                               # Am
CALL = {'Am': 'A3:.5 -:.5 A3:.5 -:.5 C4:.5 B3:.5 A3:1', 'F': 'F3:.5 -:.5 F3:.5 -:.5 A3:.5 G3:.5 F3:1',
        'Dm': 'D3:.5 -:.5 D3:.5 -:.5 F3:.5 E3:.5 D3:1', 'E': 'E3:.5 -:.5 G#3:.5 -:.5 B3:.5 D4:.5 E4:1'}
# the carousel ride (bars 44-51, v2: the song was 2:25): the intro's carousel tune, now over the verse chords with the band
RIDE = ['E5:1 A5:1 C6:1 B5:1', 'A5:2 E5:2', 'F5:1 A5:1 C6:1 A5:1', 'G5:1 B5:1 D6:2',
        'E6:1 C6:1 A5:1 E5:1', 'A5:1 B5:1 C6:2', 'C6:1 A5:1 F5:1 A5:1', 'B5:1 D6:1 G5:2']
TAG = ['A5:.5 G5:.5 A5:.5 C6:1 A5:.5 G5:1', 'B5:.5 A5:.5 B5:.5 D6:1 E6:.5 D6:1', 'C#6:2 E6:2']
check_bars(RIDE + CAROUSEL + VERSE + list(V2_ANS.values()) + PRE + HOOK + list(CALL.values()) + TAG)


# ------------------------------------------------------------------ drums
def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    r = P.r
    ev = []
    if kind == 'disco':                  # kick on every beat, open hat on every '&', snare 2 & 4
        ev += [(k, .5, 'kick', clip((110, 96, 104, 96)[k] + v)) for k in range(4)]
        ev += [(1, .5, 'snare', clip(100 + v)), (3, .5, 'snare', clip(104 + v))]
        for k in range(4):
            if fill and k == 3:
                continue
            ev.append((k, .25, 'hh', clip(72 + v + r.randint(-3, 3))))
            ev.append((k + .5, .5, 'hh_open', clip((40 if k != 3 or pos != 3 else 52) + v + r.randint(-3, 3))))   # v1 70: the '&'s were as loud as the beats (pulse 1.01)
    elif kind == 'verse':                # the same floor, softer; 16th hats tick like the fair's machinery
        ev += [(k, .5, 'kick', clip((96, 80, 90, 80)[k] + v)) for k in range(4)]
        ev += [(1, .5, 'side', clip(90 + v)), (3, .5, 'side', clip(94 + v))]
        for j in range(16):
            if fill and j >= 12:
                continue
            ev.append((j * .25, .25, 'hh', clip((60 if j % 4 == 0 else 44 if j % 2 == 0 else 26) + v + r.randint(-3, 3))))
    elif kind == 'pre':                  # floor + snare 8ths growing over the 4 bars
        ev += [(k, .5, 'kick', clip((100, 88, 96, 88)[k] + v)) for k in range(4)]
        ev += [(j * .5, .25, 'snare', clip(40 + pos * 12 + j * 2 + (14 if j in (2, 6) else 0) + v)) for j in range(8)]
        ev += [(j * .5, .25, 'hh', clip(56 + v + r.randint(-3, 3))) for j in range(8)]
    elif kind == 'call':                 # the boss speaks: only kick 1 & 3 and the hat foot under it
        ev += [(0, .5, 'kick', clip(100 + v)), (2, .5, 'kick', clip(90 + v))]
        ev += [(k, .25, 'hh_foot', clip(62 + v)) for k in range(4)]
    elif kind == 'break':
        ev.append((0, .5, 'kick', clip(90 + v)))
        ev += [(j * .5, .25, 'hh', clip((50 if j % 2 == 0 else 30) + v + r.randint(-3, 3))) for j in range(8)]
        if pos == 3:
            ev += [(2 + j * .25, .25, 'snare', clip(34 + j * 9)) for j in range(8)]
    if fill:                             # a 16th snare run on beat 4 (the snare on 4 stays the loudest)
        ev += [(3.25, .25, 'snare', clip(70 + v)), (3.5, .25, 'snare', clip(80 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ------------------------------------------------------------------ bass
def bass(b, sym, nxt, kind, pos=0, v=0):
    r = root(sym)
    if kind == 'octave':                 # disco octaves in 8ths: root on the beat, octave on the '&'
        ev = [(j * .5, .4 if j % 2 == 0 else .3, r + (12 if j % 2 else 0), clip((104 if j % 2 == 0 else 64) + v)) for j in range(8)]
        if pos == 3 and nxt:
            ev[-1] = (3.5, .4, root(nxt) - 1, clip(78 + v))
        P.raw('bass', ev, b)
    elif kind == 'tiptoe':               # verse: short notes on the beats, the octave on the '&' of 2 and of 4
        P.raw('bass', [(0, .4, r, clip(90 + v)), (1, .4, r, clip(78 + v)), (1.5, .3, r + 12, clip(68 + v)),
                       (2, .4, r, clip(86 + v)), (3, .4, r, clip(78 + v)), (3.5, .3, r + 12, clip(66 + v))], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(84 + v))], b)


def comp(b, sym, kind, v=0):
    if kind == 'disco':                  # piano 'chunk' on every '&', muted guitar 16ths
        for k in range(4):              # v2: a chord ON the beat too (stronger), the '&' chunk softer
            keys(P, b, sym, k, .3, (80 if k == 0 else 70) + v, lo=57, top=k == 0, part='piano')
            keys(P, b, sym, k + .5, .25, 54 + v, lo=60, part='piano')
        top2 = voice(sym, 64)[-2:]
        P.raw('gtr', [(j * .25, .15, x, clip((46 if j % 4 == 2 else 30 + P.r.randint(0, 8)) + v)) for j in range(16) if j % 4 != 0
                      for x in top2], b)
    elif kind == 'verse':                # low staccato chords on 1 and 3: tiptoe
        keys(P, b, sym, 0, .35, 66 + v, lo=50, part='piano')
        keys(P, b, sym, 2, .35, 60 + v, lo=50, part='piano')
    elif kind == 'pre':
        for j in range(8):
            keys(P, b, sym, j * .5, .3, 54 + j * 2 + v, lo=57, part='piano')
    elif kind == 'beats':                # the boss answer bars: a chord on every beat
        for k in range(4):
            keys(P, b, sym, k, .4, (92 if k == 0 else 80) + v, lo=57, top=k == 0, part='piano')
    elif kind == 'long':
        keys(P, b, sym, 0, 3.8, 52 + v, part='piano', roll=.03)


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


def claps(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(78 + v)), (3, .5, 'clap', clip(82 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro 0-3: the carousel
    b = i
    P.add('vibes', CAROUSEL[i], b, vel=46)
    keys(P, b, CH[b], 0, 3.8, 46 + i * 5, part='piano', roll=.03)
    P.raw('drums', [(j * .5, .25, 'hh', clip((46 if j % 2 == 0 else 28) + i * 4)) for j in range(8)], b)
    if i >= 1:
        P.raw('bass', [(0, 3.5, root(CH[b]), 58 + i * 5)], b)
    if i >= 2:
        P.raw('drums', [(0, .5, 'kick', 84 + i * 6), (2, .5, 'kick', 74 + i * 6)], b)
P.raw('drums', [(2 + j * .25, .25, 'snare', 32 + j * 9) for j in range(8)], 3)


def verse(b0, answers=None):
    for i in range(8):
        b = b0 + i
        kit(b, 'verse', i % 4, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'tiptoe', i % 4)
        comp(b, CH[b], 'verse')
        wind(P, 'clar', VERSE[i], b, 70 if i < 4 else 76)
        if answers and i in answers:
            P.add('marimba', answers[i], b, vel=66)


def pre(b0):
    for i in range(4):
        b = b0 + i
        kit(b, 'pre', i)
        bass(b, CH[b], nxt_of(b), 'octave', i, v=-10 + i * 3)
        comp(b, CH[b], 'pre', v=i * 4)
        wind(P, 'flute', PRE[i], b, 70 + i * 5, octave=-1)
        wind(P, 'clar', PRE[i], b, 66 + i * 5, octave=-1)


def chorus(b0, v=0, low_clar=False, last_major=False):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'disco', i % 4, v=v, crash=(104 + v) if i in (0, 4) else 0, fill=i == 7 and not last_major)
        bass(b, sym, nxt_of(b), 'octave', i % 4, v=v)
        comp(b, sym, 'disco', v=v)
        claps(b, v)
        P.raw('perc', [(j * .5, .25, 'tamb', clip((64 if j % 2 == 0 else 40) + v + P.r.randint(-3, 3))) for j in range(8)], b)   # accent ON the beat
        h = HOOK[i] if not (last_major and i == 7) else 'A5:2 C#6:1 E6:1'
        P.add('xylo', h, b, vel=clip(78 + v))
        wind(P, 'flute', h, b, clip(84 + v), octave=-1)
        if low_clar:
            wind(P, 'clar', h, b, clip(70 + v), octave=-2)
        if i == 3:                       # the hook rests on beat 4: the marimba fills it
            P.add('marimba', '-:3 E5:.5 G5:.5', b, vel=clip(70 + v))


verse(4)
pre(12)
chorus(16)
verse(24, V2_ANS)
pre(32)
chorus(36, v=3, low_clar=True)

for i in range(8):                       # ride 44-51 (v2): the carousel tune with the whole fair turning under it
    b = 44 + i
    kit(b, 'verse', i % 4, v=4, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 'octave', i % 4, v=-8)
    comp(b, CH[b], 'verse', v=4)
    P.add('xylo', RIDE[i], b, vel=74 + (i // 4) * 4)
    wind(P, 'flute', RIDE[i], b, 72 + (i // 4) * 4, octave=-1)
    P.add('marimba', ' '.join(f'{x}:.5' for x in ['A4', 'E5', 'C5', 'E5'] * 2) if CH[b] == 'Am' else
          ' '.join(f'{x}:.5' for x in (['F4', 'C5', 'A4', 'C5'] if CH[b] == 'F' else ['G4', 'D5', 'B4', 'D5']) * 2), b, vel=56)

for i in range(4):                       # break 52-55: the conductor appears
    b = 52 + i
    kit(b, 'break', i)
    bass(b, CH[b], nxt_of(b), 'long', v=-16)
    comp(b, CH[b], 'long')
    P.add('vibes', CAROUSEL[i], b, vel=40)
    if i >= 2:
        P.add('bsn_s', CALL[CH[b] if CH[b] in CALL else 'Am'], b, vel=62 + (i - 2) * 6, octave=-1)

for q in range(4):                       # BOSS 56-63: call / answer
    c, a = 56 + 2 * q, 57 + 2 * q
    sym = CH[c]
    kit(c, 'call', v=q * 2, crash=104)
    P.raw('bass', [(0, 3.6, root(sym), 88 + q * 2)], c)
    keys(P, c, sym, 0, 3.8, 56 + q * 3, lo=50, part='piano')
    P.add('bsn_s', CALL[sym], c, vel=84 + q * 3, octave=-1)
    P.add('clar_s', CALL[sym], c, vel=74 + q * 3, octave=1)
    kit(a, 'disco', 1 if q < 3 else 3, v=4 + q * 2, fill=q == 3)
    bass(a, sym, CH[a + 1] if a + 1 < N else None, 'octave', 3 if q == 3 else 1, v=4 + q * 2)
    comp(a, sym, 'beats', v=q * 2)
    claps(a, 4 + q * 2)

chorus(64, v=6, low_clar=True, last_major=True)

for i in range(3):                       # tag 72-74
    b = 72 + i
    kit(b, 'disco', i, v=6, crash=110 if i == 0 else 0)
    bass(b, CH[b], nxt_of(b), 'octave', i, v=6)
    comp(b, CH[b], 'disco', v=6)
    claps(b, 6)
    P.add('xylo', TAG[i], b, vel=84)
    wind(P, 'flute', TAG[i], b, 92, octave=-1)
    wind(P, 'clar', TAG[i], b, 76, octave=-2)
# end 75: A major, a crash, the band's last hit
P.raw('drums', [(0, .5, 'kick', 116), (0, .5, 'snare', 104), (0, 1, 'crash', 112)], 75)
P.raw('bass', [(0, 3.5, root('A'), 104)], 75)
keys(P, 75, 'A', 0, 3.8, 92, lo=57, top=True, part='piano', roll=.02)
P.add('xylo', 'A5:.5 C#6:.5 E6:.5 A6:2.5', 75, vel=80)
wind(P, 'flute', 'A5:3.5 -:.5', 75, 90, octave=-1)
wind(P, 'clar', 'E5:3.5 -:.5', 75, 78, octave=-1)
P.raw('vibes', [(k * .03, 4, x, 48) for k, x in enumerate([n('E5'), n('A5'), n('C#6')])], 75)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['clar', 'clar_s', 'piano'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'marimba', 'piano'], 24, 32, 4, depth=8)
F.arch(S, ['xylo', 'flute', 'flute_s'], 44, 52, 4, depth=8)
for a, b in ((16, 24), (36, 44), (64, 72)):
    F.arch(S, ['xylo', 'flute', 'flute_s', 'clar', 'clar_s', 'piano', 'gtr'], a, b, 4, depth=7)
F.hairpin(S, ['drums', 'bass', 'piano', 'flute', 'flute_s', 'clar', 'clar_s'], 12, 16, -6, 6)
F.hairpin(S, ['drums', 'bass', 'piano', 'flute', 'flute_s', 'clar', 'clar_s'], 32, 36, -4, 6)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)                 # v2: the last chord is held like a real ending, not let go after one bar
F.finish(S)
