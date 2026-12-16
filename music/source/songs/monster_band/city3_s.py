"""Monster Band 风格：50 年代摇滚乐（rock 'n' roll）— 玩具小镇第 3 关 — 112 BPM, G major, 4/4 STRAIGHT 8ths, 82 bars (~2:56).

2026-11-16, the 30-song plan (unity-port/Docs/music-styles.md): every level has a style you can name in 5 seconds,
fairy-tale, light, strong beat. Written the way style_funk.py was (user: "对了"): the player's part is written into
the song (PLAYER / PLAYER_HARD), the song's drums catch every player hit (_hand.catch) and the 2 & 4 backbeat is a
rimshot in its own part (_hand.backbeat, user: "节奏感不强" -> fixed that way on the funk).

What makes it rock 'n' roll (heard in the first bar):
  * THE PIANO POUND: an upright piano hammering chords in straight 8ths (on-beat louder), left-hand octave roots;
    the intro is four bars of it on the V chord, crescendo, like the band is revving up.
  * 12-BAR BLUES form for verses, choruses and the solo (I I I I7 | IV IV I I | V IV I V), boogie bass: the double
    bass walks root-3-5-6 / b7-6-5-3 in quarter notes, the clean guitar chugs the 5-6 boogie in 8ths.
  * The backbeat: rimshot on 2 & 4 + hand claps in the choruses; straight 8th hats; kick 1 & 3.
  * STOP-TIME break (bars 64-67): the band hits beat 1 only, the guitar answers in the gaps - the 50s trick.
  * Lead: the VERSE is a low twangy single-line guitar (not the funk's octaves); the CHORUS hook is the piano's right
    hand in octaves, a xylophone on the same notes (the fairy-tale sparkle), soft horns (harmon trumpet + trombone,
    as in style_funk_horns.py, capped at 92) only stab in the hook's gaps and on the final hits.
  * No flute / clarinet lead, no sax, no bowed strings. All CC0 / public domain.

  bars   section    lvl  what happens
  0-3    intro       0   piano 8ths on D7 alone, claps from bar 1, kick from bar 2, snare pickup in bar 3
  4-15   verse       1   12-bar blues: twangy guitar tune, piano 8ths soft, boogie bass, guitar chug, hats 8ths
  16-27  chorus      2   12-bar: piano hook (octaves) + xylophone, claps 2 & 4, tambourine, horn stabs in the gaps
  28-39  verse2      1   tune varied, xylophone answers
  40-51  chorus2     2   hook, bigger
  52-63  solo        1   guitar solo (double stops), piano pounds
  64-67  break       0   stop-time: hits on 1, guitar licks in the gaps, claps keep 2 & 4; snare pickup
  68-79  chorus3     2   hook, the biggest
  80     hits        2   three band hits
  81     end         2   G6 rings

Run:  python3 render.py monster_band/style_rocknroll --out out/monster_band
"""
from engine import Song
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, tr, catch, backbeat, by_section
import instruments as I

F.EP = 'piano'
BPM = 112
BLUES = ['G', 'G', 'G', 'G7', 'C7', 'C7', 'G', 'G', 'D7', 'C7', 'G', 'D7']
CHO = ['C7', 'C7', 'G', 'G', 'C7', 'C7', 'G', 'G', 'D7', 'C7', 'G', 'G']
PLAN = ([('intro', 'D7')] * 4 + [('verse', c) for c in BLUES] + [('chorus', c) for c in CHO]
        + [('verse2', c) for c in BLUES] + [('chorus2', c) for c in CHO] + [('solo', c) for c in BLUES]
        + [('break', c) for c in ['G', 'G', 'G', 'D7']] + [('chorus3', c) for c in CHO] + [('hits', 'G'), ('end', 'G6')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'solo': 1, 'break': 0, 'chorus3': 2,
         'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 82, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
LEAD = {'intro': 'pchord', 'verse': 'gtr_m', 'chorus': 'pmel', 'verse2': 'gtr_m', 'chorus2': 'pmel', 'solo': 'gtr_m',
        'break': 'gtr_m', 'chorus3': 'pmel', 'hits': 'drums', 'end': 'pmel'}

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('city3-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Toy Jukebox Rock')
P = Pen(S, 3116)
F.add_band(S, P)
S.dyn[0] = -3.0
S.dyn[1] = -3.5                     # v2: v1 had the choruses only 1.9 dB over the verses (target 3-4)
S.part('pchord', I.upright_piano(), db=-11, pan=-0.18, verb=0.20, hp=140, peq=[(800, -3, 0.9), (3200, -2, 1.0)])
S.part('pmel', I.upright_piano(), db=-7, pan=0.05, verb=0.24, hp=150, peq=[(900, -2, 0.9), (3200, -2, 1.0)])
S.part('ubass', I.upright_bass(), db=-0.5, pan=0, verb=0.06, hp=35)
S.part('xylo', I.xylophone('Medium'), db=-15, pan=0.30, verb=0.24, hp=300, peq=[(3000, -3, 1.0)])
S.part('clap', I.vcsl_perc(), db=-17, pan=-0.2, verb=0.16)
S.part('tpt', I.orch('trumpet', 'harmon'), db=-15, pan=0.30, verb=0.34, hp=300, lp=4500, peq=[(2400, -6, 1.2), (1000, -2, 1.0)])
S.part('tbn', I.orch('trombone', 'stac'), db=-16, pan=-0.22, verb=0.30, hp=90, lp=3000, peq=[(1000, -2, 1.0)])
S.part('gtr_c', I.guitar('clean', release=0), db=-15, pan=0.40, verb=0.20, hp=120, peq=[(800, -2, 1.0), (3200, -2, 1.0)])
# v2: the boogie chug's 8th notes each fired the finger-off noise: clicks.py found 48 spikes at the note ends
for k in ('clap',):
    P.feel[k] = 'tight'
P.feel['tpt'] = 'lead'
P.feel['tbn'] = 'lead'
n = P.n

# ------------------------------------------------------------------ tunes (one bar per string)
VMEL = ['B3:.5 D4:.5 E4:.5 G4:.5 -:.5 E4:.5 G4:1', 'A4:.5 G4:.5 E4:.5 D4:.5 B3:1 -:1',
        'B3:.5 D4:.5 E4:.5 G4:.5 -:.5 B4:.5 A4:.5 G4:.5', 'F4:1 E4:.5 D4:.5 -:2',
        'E4:.5 G4:.5 A4:.5 C5:.5 -:.5 A4:.5 C5:1', 'D5:.5 C5:.5 A4:.5 G4:.5 E4:1 -:1',
        'B3:.5 D4:.5 E4:.5 G4:.5 -:.5 E4:.5 G4:1', 'A4:.5 G4:.5 E4:.5 D4:.5 B3:1 -:1',
        'A4:1 F#4:.5 A4:.5 C5:1 A4:1', 'G4:1 E4:.5 G4:.5 A#4:1 G4:1',
        'B4:.5 A4:.5 G4:.5 E4:.5 D4:1 B3:1', 'C4:.5 B3:.5 A3:.5 F#3:.5 D3:1 -:1']
VMEL2 = VMEL[:8] + ['A4:.5 A4:.5 F#4:.5 A4:.5 C5:1 D5:1', 'A#4:1 G4:.5 E4:.5 G4:1 E4:1',
                    'D4:.5 E4:.5 G4:.5 B4:.5 A4:1 G4:1', 'F#4:.5 A4:.5 C5:.5 A4:.5 D4:1 -:1']
VANS = {1: '-:2 G5:.25 A5:.25 B5:.5 D6:1', 5: '-:2 C6:.25 D6:.25 E6:.5 G6:1', 7: '-:2 G5:.25 A5:.25 B5:.5 D6:1'}
HOOK = ['E5:.5 G5:.5 E5:.5 G5:.5 A5:1 G5:1', 'E5:.5 G5:.5 E5:.5 C5:.5 -:2',
        'D5:.5 G5:.5 D5:.5 G5:.5 B5:1 A5:1', 'G5:.5 E5:.5 D5:.5 B4:.5 -:2',
        'E5:.5 G5:.5 E5:.5 G5:.5 A5:1 G5:1', 'E5:.5 G5:.5 A5:.5 A#5:.5 A5:1 G5:1',
        'B5:1.5 A5:.5 G5:1 E5:1', 'D5:2 -:2',
        'F#5:.5 A5:.5 F#5:.5 A5:.5 C6:1 A5:1', 'G5:.5 A#5:.5 G5:.5 E5:.5 G5:1 E5:1',
        'D5:.5 E5:.5 G5:1 B5:1 G5:1', 'G5:2 -:1 D5:.5 E5:.5']
SOLO = ['D5:.5 D5:.5 D5:.5 D5:.5 E5:.5 D5:.5 B4:1', 'G5:.5 G5:.5 A#5:.5 B5:.5 G5:1 -:1',
        'D5:.5 D5:.5 D5:.5 D5:.5 E5:.5 G5:.5 E5:.5 D5:.5', 'F5:1 E5:.5 D5:.5 B4:1 G4:1',
        'G5:.5 G5:.5 G5:.5 G5:.5 A5:.5 G5:.5 E5:1', 'A#5:.5 A5:.5 G5:.5 E5:.5 C5:1 -:1',
        'D5:.5 D5:.5 D5:.5 D5:.5 E5:.5 D5:.5 B4:1', 'G4:.5 A4:.5 A#4:.5 B4:.5 D5:1 -:1',
        'A5:.5 A5:.5 A5:.5 A5:.5 C6:.5 A5:.5 F#5:1', 'G5:.5 G5:.5 G5:.5 G5:.5 A#5:.5 G5:.5 E5:1',
        'D5:.5 B4:.5 G4:.5 B4:.5 D5:.5 G5:.5 B5:1', 'A5:1 F#5:.5 D5:.5 C5:1 A4:1']
DOUBLE = {0, 2, 4, 6, 8, 9}                 # solo bars played as double stops (a fourth under)
BREAK_LICK = ['-:1 B4:.5 D5:.5 E5:.5 G5:.5 E5:1', '-:1 A#4:.5 B4:.5 D5:1 B4:1',
              '-:1 G4:.5 A4:.5 A#4:.5 B4:.5 D5:1', '-:2 -:2']
check_bars(VMEL + VMEL2 + HOOK + SOLO + BREAK_LICK + list(VANS.values()))


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


def pcs(sym):
    r, iv, _ = F.parse(sym)
    return r, iv


# ------------------------------------------------------------------ drums: straight 8ths, kick 1 & 3, snare 2 & 4
def kit(b, kind, pos, v=0, crash=0, fill=None):
    r = P.r
    ev = []

    def at(beat, d, a, vel):
        ev.append((beat, d, a, clip(vel + v)))
    if kind in ('main', 'verse'):
        big = kind == 'main'
        at(0, .5, 'kick', 112 if big else 104); at(2, .5, 'kick', 98 if big else 90)
        if pos % 2 == 1:
            at(2.5, .5, 'kick', 74 if big else 68)
        at(1, .5, 'snare', 108 if big else 100); at(3, .5, 'snare', 112 if big else 102)
        for j in range(8):
            if fill and j * .5 >= fill[0]:
                continue
            at(j * .5, .25, 'hh_34' if (big and j % 2 == 1) else 'hh', (82 if j % 2 == 0 else 54 if big else 46) + r.randint(-3, 3))
    elif kind == 'break':                   # stop-time: the hit on 1 only (crash + kick + snare), hat foot 2 & 4
        at(0, .5, 'kick', 112); at(0, .5, 'snare', 104)
        at(1, .25, 'hh_foot', 60); at(3, .25, 'hh_foot', 64)
    if fill:                                 # toms down the kit: (from beat, [(beat, art, vel)])
        for beat, a, vel in fill[1]:
            at(beat, .25, a, vel)
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


FILL_SHORT = (3.0, [(3.0, 'tom_hi', 84), (3.25, 'tom_hi', 76), (3.5, 'tom_lo', 92), (3.75, 'tom_lo', 86)])
FILL_LONG = (2.5, [(2.5, 'tom_hi', 86), (2.75, 'tom_hi', 76), (3.0, 'tom_lo', 92), (3.25, 'tom_lo', 84),
                   (3.5, 'tom_lo', 96), (3.75, 'tom_lo', 90)])


# ------------------------------------------------------------------ bass: the boogie walk (quarters)
def ubass(b, sym, kind='walk', v=0):
    r, iv = pcs(sym)
    lo = root(sym, 31)                      # G1 .. F#2
    up = [0, 4, 7, 9] if b % 2 == 0 else [10, 9, 7, 4]
    if kind == 'walk':
        P.raw('ubass', [(k, .85, lo + up[k], clip((100 if k == 0 else 86 if k == 2 else 80) + v)) for k in range(4)], b)
    elif kind == 'hit':
        P.raw('ubass', [(0, .6, lo, clip(100 + v))], b)
    elif kind == 'pedal':
        P.raw('ubass', [(0, .8, lo, clip(86 + v)), (2, .8, lo, clip(76 + v))], b)


# ------------------------------------------------------------------ piano pound, guitar chug
def pound(b, sym, v=0, upto=4.0):
    """Right-hand chords in straight 8ths (on-beat louder), left-hand root octave on 1 and 3."""
    ch = voice(sym, 60)[-3:]
    ev = []
    for j in range(8):
        t = j * .5
        if t >= upto:
            break
        ev += [(t + k * .004, .32, x, clip((80 if j % 2 == 0 else 60) + (6 if j == 0 else 0) + v)) for k, x in enumerate(ch)]
    lo = root(sym, 43)
    ev += [(0, .9, lo, clip(84 + v)), (0, .9, lo - 12, clip(76 + v))]
    if upto > 2:
        ev += [(2, .9, lo, clip(76 + v)), (2, .9, lo - 12, clip(68 + v))]
    P.raw('pchord', ev, b)


def chug(b, sym, v=0):
    """The boogie on the guitar: root + 5th / root + 6th (b7 on the 4th) in 8ths."""
    r, iv = pcs(sym)
    lo = 40 + (r - 40) % 12                 # E2 .. D#3
    tops = [7, 7, 9, 9, 7, 7, 10, 9] if b % 2 else [7, 7, 9, 9, 7, 7, 9, 9]
    ev = []
    for j, top in enumerate(tops):
        vel = clip((74 if j % 2 == 0 else 54) + v + P.r.randint(-3, 3))
        ev += [(j * .5, .3, lo, vel), (j * .5 + .006, .3, lo + top, vel - 4)]
    P.raw('gtr_c', ev, b)


def clap(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(80 + v + P.r.randint(-3, 3))), (3, .5, 'clap', clip(84 + v + P.r.randint(-3, 3)))], b)


def tamb(b, v=0):
    P.raw('perc', [(j * .5, .25, 'tamb', clip((66 if j % 2 == 0 else 38) + (6 if j == 0 else 0) + v + P.r.randint(-3, 3)))
                   for j in range(8)], b)


def stab(b, beat, sym, vv, dur=.3):
    hi = voice(sym, 64)[-2:]
    P.raw('tpt', [(beat, dur, x, clip(vv - (0 if k else 4))) for k, x in enumerate(hi)], b)
    P.raw('tbn', [(beat, dur, voice(sym, 50)[0], clip(vv - 6))], b)


# ================================================================== the song
for i in range(4):                          # intro 0-3: the piano revs up on D7
    b = i
    pound(b, 'D7', v=-14 + i * 5)
    if i >= 1:
        clap(b, v=-12 + i * 3)
    if i >= 2:
        P.raw('drums', [(0, .5, 'kick', 92 + i * 4), (2, .5, 'kick', 82 + i * 4)], b)
        ubass(b, 'D7', 'pedal', v=-6)
P.raw('drums', [(2 + j * .25, .25, 'snare', 34 + j * 9) for j in range(8)], 3)
P.raw('xylo', [(2.5 + k * .125, .2, x, 56 + k * 4) for k, x in enumerate([n('D5'), n('F#5'), n('A5'), n('C6')])], 3)


def blues_drums(b0, kind, v=0, crash_first=0):
    for i in range(12):
        b = b0 + i
        fill = FILL_LONG if i == 11 else FILL_SHORT if i in (3, 7) else None
        kit(b, kind, i % 4, v=v, crash=crash_first if i == 0 else 0, fill=fill)


def verse(b0, mel, answers):
    blues_drums(b0, 'verse', crash_first=92)
    for i in range(12):
        b = b0 + i
        ubass(b, CH[b])
        chug(b, CH[b], v=-6)
        pound(b, CH[b], v=-14)
        P.add('gtr_m', mel[i], b, vel=74 if i < 8 else 80)
        if answers and i in VANS:
            P.add('xylo', VANS[i], b, vel=60)


def chorus(b0, big=0):
    blues_drums(b0, 'main', v=big, crash_first=104 + big)
    for i in range(12):
        b = b0 + i
        sym = CH[b]
        ubass(b, sym, v=big)
        chug(b, sym, v=big - 2)
        pound(b, sym, v=-8 + big)
        clap(b, v=big)
        tamb(b, v=big - 2)
        P.add('pmel', HOOK[i], b, vel=84 + big)
        P.add('pmel', HOOK[i], b, vel=66 + big, octave=-1)
        P.add('xylo', HOOK[i], b, vel=62 + big)
        if i in (1, 3):                      # the hook's gap: horns answer
            stab(b, 2.5, sym, 74 + big, .25); stab(b, 3.5, sym, 80 + big, .35)
        if i == 7:
            stab(b, 2, 'G', 78 + big, .3); stab(b, 3, 'D7', 82 + big, .3)


verse(4, VMEL, answers=False)
chorus(16)
verse(28, VMEL2, answers=True)
chorus(40, big=3)
blues_drums(52, 'main', v=-3, crash_first=100)
for i in range(12):                         # solo 52-63: the guitar's turn
    b = 52 + i
    ubass(b, CH[b], v=-2)
    pound(b, CH[b], v=-8)
    P.add('gtr_m', SOLO[i], b, vel=82 + (i // 4) * 3)
    if i in DOUBLE:
        P.add('gtr_m', tr(P, SOLO[i], -5), b, vel=66 + (i // 4) * 3)
for i in range(4):                          # break 64-67: stop-time
    b = 64 + i
    kit(b, 'break', i, crash=100 if i == 0 else 0)
    ubass(b, CH[b], 'hit')
    pound(b, CH[b], v=-2, upto=0.5)
    clap(b, v=-6)
    P.add('gtr_m', BREAK_LICK[i], b, vel=84)
P.raw('drums', [(2 + j * .25, .25, 'snare', 40 + j * 9) for j in range(8)], 67)
chorus(68, big=6)
for beat, vv in ((0, 100), (1.5, 104), (3, 112)):   # bar 80: three band hits (1, the '&' of 2, 4)
    P.raw('drums', [(beat, .5, 'kick', min(127, vv + 10)), (beat, .5, 'snare', vv)], 80)
    P.raw('ubass', [(beat, .4, root('G', 31), min(96, vv - 6))], 80)
    P.raw('pchord', [(beat, .4, x, vv - 14) for x in voice('G', 60)[-3:]], 80)
    P.raw('clap', [(beat, .5, 'clap', vv - 16)], 80)
    stab(80, beat, 'G', vv - 18, .35)
P.raw('drums', [(3, 1, 'crash', 112)], 80)
P.raw('drums', [(0, 1, 'crash', 108), (0, .5, 'kick', 112)], 81)      # bar 81: the last chord rings
P.raw('ubass', [(0, 3.5, root('G', 31), 94)], 81)
P.raw('pchord', [(k * .02, 3.8, x, 82) for k, x in enumerate(voice('G6', 57, top=True))] + [(0, 3.8, n('G2'), 80)], 81)
P.raw('pmel', [(0, 3.8, n('G5'), 84), (0, 3.8, n('G4'), 70)], 81)
P.raw('xylo', [(k * .06, 1.5, x, 62) for k, x in enumerate([n('G5'), n('B5'), n('D6'), n('G6')])], 81)
P.raw('tpt', [(0, 3.0, n('B4'), 70), (0, 3.0, n('E5'), 74)], 81)
P.raw('tbn', [(0, .6, n('G3'), 72)], 81)

# ------------------------------------------------------------------ phrasing
for a, b in ((4, 16), (28, 40)):
    F.arch(S, ['gtr_m'], a, b, 4, depth=8)
for a, b in ((16, 28), (40, 52), (68, 80)):
    F.arch(S, ['pmel', 'xylo'], a, b, 4, depth=7)
F.arch(S, ['gtr_m'], 52, 64, 4, depth=8)
F.hairpin(S, ['drums', 'pchord', 'clap'], 64, 68, -4, 6)

# ================================================================== the player's part (written with the song)
# J = hit (kick role), F = jump (rimshot backbeat, long notes); a jump needs ~0.51 s at 112 BPM -> next hit a whole
# beat later at the earliest. 8 cells = 8ths, 16 = 16ths (hard). A A A' B inside every 12-bar chorus of the blues.
VA, VA2, VB = 'J.F.J.F.', 'J.F.JJF.', 'J.F.J.JJ'
VERSE = [VA, VA, VA2, VB] * 3
CHORUS = ['J.JJF.F.', 'J.F..J.J', 'J.JJF.F.', 'J.F..J.J',      # hook 'da-da-da-da DAA DAA' / horns answer
          'J.JJF.F.', 'J.JJF.F.', 'F..JJ.F.', 'F...J.JJ',      # the climb, the long B, the held D + pickup
          'J.JJF.F.', 'JJJJF.F.', 'JJF.F.F.', 'F.....JJ']      # V, IV, three jumps home, held G + pickup
HVA, HVA2, HVB = 'J.J.F...J.JJF...', 'J.JJF...J.JJF...', 'J.J.F...J.J.JJJJ'
VERSE_HARD = [HVA, HVA, HVA2, HVB] * 3
H1, H2, H6 = 'J.JJJ.J.F...F...', 'J.J.F...J.JJJ.J.', 'JJJJJ.J.F...F...'
CHORUS_HARD = [H1, H2, H1, H2, H1, H6, 'F...J.JJJ...F...', 'F...J.J.J.JJJJJJ',
               H1, H6, 'JJJJF...F...F...', 'F...J.J.J.JJJJJJ']
# (旧写法已删：VERSE / CHORUS / VERSE_HARD / CHORUS_HARD 上面还在，已被下面 2026-11-30 的版本取代)
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通 = 正拍骨架 + 每个副歌乐句 1 个切分（只放在歌里真有重音的格）：每小节约 3 下、八分连着最多 3 下、每个乐句末尾留空拍。
# 困难 = 歌里手写的困难型按规则整形（每小节上限、八分连着 ≤ 3、不贴十六分、句尾第 4 拍留空），每个小节都写明（PLAYER_HARD_FULL：不再由机器补点）。
NEW_PLAYER = {
    'intro': ['J.......', 'J.......', 'J...J...', 'J...J...'],
    'verse': ['J...J...', 'J.F.J...', 'J...J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J...J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'chorus': ['J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'verse2': ['J...J...', 'J.F.J...', 'J...J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J...J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'chorus2': ['J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'solo': ['J...J...', 'J.F.J...', 'J...J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J...J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'break': ['J.......', 'J.......', 'J.......', 'J...J.F.'],
    'chorus3': ['J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'hits': ['J..J..F.'],
    'end': ['J.......'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J.J.....J.......', 'J.J.F...J.......', 'J.J.....J.J.....', 'J.J.F...J.J.F...', 'J...F...J.J.....', 'J.J.F...J.J.....', 'J.J.....J.J.....', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J.......', 'J.J.F...J.J.....', 'J.J.F...J.J.F...'],
    'chorus': ['J...F...J.......', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.J.F...J.J.....', 'J.J.F...J.......', 'J...F...J.J.F...'],
    'verse2': ['J.J.....J.......', 'J.J.F...J.......', 'J.J.....J.J.....', 'J.J.F...J.J.F...', 'J...F...J.J.....', 'J.J.F...J.J.....', 'J.J.....J.J.....', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J.......', 'J.J.F...J.J.....', 'J.J.F...J.J.F...'],
    'chorus2': ['J...F...J.......', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.J.F...J.J.....', 'J.J.F...J.......', 'J...F...J.J.F...'],
    'solo': ['J.J.....J.......', 'J.J.F...J.J.....', 'J.J.....J.J.....', 'J.J.F...J.J.F...', 'J.J.F...J.J.....', 'J.J.F...J.J.....', 'J.......J.J.....', 'J...F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J.J.....', 'J...F...J.J.....', 'J.J.F...J.J.F...'],
    'break': ['J...............', 'J...............', 'J...............', 'J.......J...F...'],
    'chorus3': ['J...F...J.......', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J.J.F...', 'J.J.F...J.......', 'J.J.F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.J.F...J.J.....', 'J.J.F...J.......', 'J...F...J.J.F...'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {28: 'banner', 43: 'box', 60: 'banner'}
assert sorted(PLAYER) == list(range(N)), 'every bar needs a player pattern'

catch(S, PLAYER)
catch(S, PLAYER_HARD, soft=True)
backbeat(S)
for k in ('tpt', 'tbn'):                    # brass cap after phrasing: the top layer blasts
    S.parts[k]['notes'] = [(t, d, x, min(v, 92)) for t, d, x, v in S.parts[k]['notes']]
S.parts['ubass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['ubass']['notes']]   # 97+ slaps
let_ring(S, N - 1, 7.0)
F.finish(S)
