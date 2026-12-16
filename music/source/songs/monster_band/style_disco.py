"""Monster Band 风格试写：迪斯科（Disco）A 版，没有弦乐 — 玩具小镇第 5 关（Boss）。118 BPM, E minor verse vamp /
G major chorus, 8-bar BOSS DUEL, victory ends in E MAJOR. 4/4, 77 bars (~2:43).

2026-11-16, the 30-song plan (unity-port/Docs/music-styles.md): every song a style you can name in 5 seconds, fairy-
tale, light, a strong beat. B (style_disco_strings.py) is the SAME song plus short string stabs and rises (a banned
instrument, A/B for me, like the funk's horns). Written the Cat Tower way: the player's part (PLAYER) is in the
song, the song's drums catch every hit (_hand.catch), the 2 & 4 snare is a rimshot (_hand.backbeat).

  * THE DISCO GROOVE (from bar 0): kick on EVERY beat, a light open hat on every '&' (closed again on the beat),
    rimshot on 2 & 4, the electric bass jumping octaves in 8ths (the low note on the beat is the loud one),
    cowbell on the beats, tambourine 8ths accented ON the beat (songwriting.md: off-beat accents pull the grid).
  * Chicken-scratch: muted guitar 16ths, clean guitar chops on 2 & 4; piano chords on every beat in the chorus.
  * THE HOOK (chorus): bright disco piano in octaves, high, with a glockenspiel (the disco-ball sparkle) an octave
    up; the verse tune is on vibes (soft mallets, pedal down); the ride section is a piano break over the vamp.
  * THE BOSS DUEL (S.boss_bar = 56): four rounds, call (even bar) / answer (odd bar). Call bars: the band holds
    (long bass, a soft piano chord, the hat foot on every beat as the only reference) and the boss plays its call
    on the toms ('bosscall' part: low tom = hit, high tom = jump), so the call is a sound you can copy and not a
    kick / rimshot. Answer bars: the whole band on every beat, the kick / rimshot catch the player's answer. The
    four calls grow: CALLS below. (If the game plays the boss's call itself, drop the 'bosscall' part.)
  * Victory: the chorus again, the last two bars turn to E MAJOR (B7 -> E): the town's lights come back on.
  * No flute / clarinet lead, no brass, no sax, no bowed strings (B adds short strings only). All CC0 / public domain.

  bars   section   lvl  what happens
  0-3    intro      0   kick on every beat (soft) + glock sparkle; bar 1 octave bass; bar 2 open hats + cowbell; roll
  4-11   verse      1   vibes tune over the Em7-A7 vamp; four-on-the-floor, rimshot 2 & 4, scratch guitar
  12-15  pre        1   climb: piano 8th chords, snare 8ths growing, bass 8ths
  16-23  chorus     2   piano-octave hook + glock; piano on every beat; claps, tambourine, cowbell
  24-31  verse2     1   vibes again, glock answers
  32-35  pre2       1
  36-43  chorus2    2   hook, bigger
  44-51  ride       1   piano break over the vamp, cowbell on every beat
  52-55  break      0   kick on 1, the hats; the boss's toms roll in
  56-63  boss       2   call / answer x4
  64-71  victory    2   the chorus; bars 69-71 B7 -> E major
  72-74  tag        2   the hook's last bars in E major colours
  75     hits       2   three band hits
  76     end        2   E major rings

Run:  python3 render.py monster_band/style_disco --out out/monster_band
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, keys
from songs.monster_band._hand import let_ring, check_bars, clip, pedal_vibes, catch, backbeat

F.EP = 'piano'
BPM = 118
VAMP = ['Em7', 'A7', 'Em7', 'A7', 'Em7', 'A7', 'Cmaj7', 'B7']
CHORUS = ['G', 'D/F#', 'Em7', 'Cmaj7', 'Am7', 'D', 'G', 'B7']
VICTORY = ['G', 'D/F#', 'Em7', 'Cmaj7', 'Am7', 'B7', 'E', 'E']
PRE = ['Am7', 'Bm7', 'Cmaj7', 'D']
PLAN = ([('intro', c) for c in ['Em7', 'Em7', 'A7', 'B7']]
        + [('verse', c) for c in VAMP]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VAMP]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VAMP]
        + [('break', c) for c in ['Em', 'C', 'Am', 'B7']]
        + [('boss', c) for c in ['Em', 'Em', 'C', 'C', 'Am', 'Am', 'B7', 'B7']]
        + [('victory', c) for c in VICTORY]
        + [('tag', c) for c in ['Am7', 'B7', 'E']]
        + [('hits', 'E'), ('end', 'E')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2, 'ride': 1, 'break': 0,
         'boss': 2, 'victory': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 77, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
LEAD = {'intro': 'glock', 'verse': 'vibes', 'pre': 'piano', 'chorus': 'pmel', 'verse2': 'vibes', 'pre2': 'piano',
        'chorus2': 'pmel', 'ride': 'pmel', 'break': 'bosscall', 'boss': 'bosscall', 'victory': 'pmel', 'tag': 'pmel',
        'hits': 'drums', 'end': 'pmel'}

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('style-disco', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Mirror-Ball Boss')
S.boss_bar = SEC.index('boss')
P = Pen(S, 1185)
F.add_band(S, P)
S.dyn[0] = -4.0
S.dyn[1] = -3.5                       # v2: v1 measured the verse only 2.3 dB under the chorus (target 3-4)
S.part('pmel', I.grand_piano(), db=-6, pan=0.06, verb=0.24, hp=200, peq=[(800, -2, 1.0), (3200, -2.5, 1.0)])
S.part('glock', I.glock(), db=-17, pan=0.32, verb=0.30, lp=9000, peq=[(3000, -3, 1.0)])
S.part('clap', I.vcsl_perc(), db=-18, pan=-0.2, verb=0.16)
S.part('bosscall', I.virtuosity_kit(room=0.25), db=-2, pan=0, verb=0.12)
S.parts['gtr']['db'] = -19
S.parts['vibes']['db'] = -5           # the verse tune: soft mallets stay under velocity 50, the level is the fader
S.parts['perc']['db'] = -15
for k in ('clap', 'bosscall'):
    P.feel[k] = 'tight'
n = P.n

# ------------------------------------------------------------------ tunes (one bar per string)
HOOK = ['D5:.5 G5:.5 -:.5 G5:.5 A5:.5 B5:1 G5:.5',          # G
        'A5:1.5 F#5:.5 D5:1 -:1',                           # D/F#
        'B4:.5 E5:.5 -:.5 E5:.5 F#5:.5 G5:1 E5:.5',         # Em7
        'G5:2 E5:1 -:1',                                    # Cmaj7
        'C5:.5 E5:.5 -:.5 E5:.5 G5:.5 A5:1 C6:.5',          # Am7
        'B5:1 A5:.5 F#5:.5 D5:1 -:1',                       # D
        'G5:1.5 D5:.5 E5:.5 G5:.5 -:1',                     # G
        '-:2 B4:.5 D#5:.5 F#5:.5 A5:.5']                    # B7 pickup
VHOOK = HOOK[:5] + ['B5:1 A5:.5 F#5:.5 D#5:1 -:1',         # B7
                    'G#5:1.5 E5:.5 F#5:.5 G#5:.5 -:1',     # E   major: the lights come back
                    'B5:2 -:.5 G#5:.5 B5:.5 E6:.5']        # E
VMEL = ['B4:.5 D5:.5 E5:1 -:2', 'C#5:.5 E5:.5 G5:.5 F#5:.5 E5:1 -:1', 'B4:.5 D5:.5 E5:.5 G5:.5 F#5:1 -:1',
        'E5:1.5 C#5:.5 A4:1 -:1', 'B4:.5 D5:.5 E5:1 -:2', 'C#5:.5 E5:.5 G5:.5 F#5:.5 E5:1 -:1',
        'E5:.5 G5:.5 B5:1 A5:.5 G5:.5 E5:1', 'D#5:2 F#5:1 -:1']
VANS = {0: '-:2 E6:.5 D6:.5 B5:.5 -:.5', 2: '-:2 G6:.5 F#6:.5 E6:.5 -:.5', 4: '-:2 E6:.5 D6:.5 B5:.5 -:.5'}
PREM = ['A4:1 C5:1 E5:1 G5:1', 'B4:1 D5:1 F#5:1 A5:1', 'C5:1 E5:1 G5:1 B5:1', 'D5:.5 E5:.5 F#5:.5 A5:.5 B5:.5 C6:.5 D6:1']
RIDE = ['E5:.5 G5:.5 B5:.5 G5:.5 E5:.5 G5:.5 B5:1', 'C#6:.5 B5:.5 A5:.5 G5:.5 E5:1 -:1',
        'E5:.5 G5:.5 B5:.5 D6:.5 E6:1 D6:.5 B5:.5', 'C#6:1 A5:.5 G5:.5 E5:1 -:1',
        'E5:.5 G5:.5 B5:.5 G5:.5 E5:.5 G5:.5 B5:1', 'C#6:.5 B5:.5 A5:.5 G5:.5 E5:1 -:1',
        'E6:.5 D6:.5 B5:.5 G5:.5 E5:.5 G5:.5 B5:1', 'A5:.5 F#5:.5 D#5:.5 B4:.5 -:2']
SPARKLE = ['-:2 B6:.5 G6:.5 E6:1', '-:2 E7:.5 B6:.5 G6:1', '-:2 C#7:.5 A6:.5 E6:1', 'D#7:.5 B6:.5 F#6:.5 D#6:.5 -:2']
check_bars(HOOK + VHOOK + VMEL + PREM + RIDE + SPARKLE + list(VANS.values()))

# the boss's four calls (8 cells = eighth notes; J = hit, F = jump): the player answers the same in the next bar
CALLS = ['J...J.F.', 'J.J.J.F.', 'JJ.JJ.F.', 'J.JJ.JF.']


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ------------------------------------------------------------------ drums
def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    r = P.r
    ev = []

    def at(beat, d, a, vel):
        ev.append((beat, d, a, clip(vel + v)))
    if kind in ('main', 'verse', 'answer'):
        big = kind != 'verse'
        for k in range(4):                                   # four on the floor, beat 1 the heaviest
            at(k, .5, 'kick', (114, 100, 106, 100)[k] - (0 if big else 8))
        at(1, .5, 'snare', 104 if big else 96); at(3, .5, 'snare', 108 if big else 98)
        for k in range(4):                                   # closed on the beat, a light open hat on the '&'
            at(k, .25, 'hh', (66 if k == 0 else 58) + r.randint(-3, 3))
            if not (fill and k == 3):
                at(k + .5, .5, 'hh_open', (50 if big else 42) + r.randint(-3, 3))
        if kind == 'verse':
            for k in range(4):
                at(k + .25, .25, 'hh', 30 + r.randint(0, 6)); at(k + .75, .25, 'hh', 28 + r.randint(0, 6))
    elif kind == 'pre':                                      # floor + snare 8ths growing over the 4 bars
        for k in range(4):
            at(k, .5, 'kick', (100, 88, 96, 88)[k])
        for j in range(8):
            at(j * .5, .25, 'snare', 40 + pos * 12 + j * 2 + (40 if j in (2, 6) else 0))
        for j in range(8):
            at(j * .5, .25, 'hh', 54 + r.randint(-3, 3))
    elif kind == 'call':                                     # the boss speaks: the hat foot is the only reference
        for k in range(4):
            at(k, .25, 'hh_foot', 60 + (6 if k == 0 else 0))
    elif kind == 'break':
        at(0, .5, 'kick', 92)
        for j in range(8):
            at(j * .5, .25, 'hh', (50 if j % 2 == 0 else 30) + r.randint(-3, 3))
    if fill:                                                 # 16ths on beat 4 after the rimshot
        at(3.25, .25, 'snare', 72); at(3.5, .25, 'tom_hi', 90); at(3.75, .25, 'tom_lo', 98)
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def bass(b, sym, nxt, kind, pos=0, v=0):
    r = root(sym)
    if kind == 'octave':                                     # disco octaves: the low note on the beat is the loud one
        ev = [(j * .5, .4 if j % 2 == 0 else .3, r + (12 if j % 2 else 0), (104 if j % 2 == 0 else 66)) for j in range(8)]
        if pos == 3 and nxt:
            ev[-1] = (3.5, .3, root(nxt) - 1, 74)
        P.raw('bass', [(t, d, x, clip(vv + v)) for t, d, x, vv in ev], b)
    elif kind == 'verse':                                    # lighter: the octave only on the '&' of 2 and 4
        P.raw('bass', [(0, .45, r, clip(96 + v)), (1, .4, r, clip(84 + v)), (1.5, .3, r + 12, clip(64 + v)),
                       (2, .45, r, clip(90 + v)), (3, .4, r, clip(82 + v)), (3.5, .3, r + 12, clip(62 + v))], b)
    elif kind == 'eighths':
        P.raw('bass', [(j * .5, .4, r, clip(70 + pos * 6 + (10 if j % 2 == 0 else 0) + v)) for j in range(8)], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(80 + v))], b)


def comp(b, sym, kind, v=0):
    top2 = voice(sym, 64)[-2:]
    if kind in ('disco', 'verse'):
        # chicken scratch: muted 16ths, accented on the beat; clean chops on 2 & 4
        P.raw('gtr', [(j * .25, .14, x, clip((52 if j % 4 == 0 else 30 + P.r.randint(0, 8)) + v)) for j in range(16) for x in top2], b)
        P.raw('gtr_c', [(k + i * .01, .22, x, clip(72 + v + P.r.randint(-3, 3))) for k in (1, 3) for i, x in enumerate(voice(sym, 60)[-3:])], b)
    if kind == 'disco':                                      # piano on every beat (the beat-1 chord brightest)
        for k in range(4):
            keys(P, b, sym, k, .3, (80 if k == 0 else 68) + v, lo=57, top=k == 0, part='piano')
    elif kind == 'verse':
        keys(P, b, sym, 0, .4, 64 + v, lo=55, part='piano')
        keys(P, b, sym, 2, .4, 58 + v, lo=55, part='piano')
    elif kind == 'pre':
        for j in range(8):
            keys(P, b, sym, j * .5, .3, 54 + j * 2 + (8 if j % 2 == 0 else 0) + v, lo=57, part='piano')
    elif kind == 'beats':                                    # boss answer bars: a chord on every beat
        for k in range(4):
            keys(P, b, sym, k, .4, (90 if k == 0 else 78) + v, lo=57, top=k == 0, part='piano')
    elif kind == 'long':
        keys(P, b, sym, 0, 3.8, 50 + v, part='piano', roll=.03)


def tamb(b, v=0):
    P.raw('perc', [(j * .5, .25, 'tamb', clip((64 if j % 2 == 0 else 40) + (6 if j == 0 else 0) + v + P.r.randint(-3, 3)))
                   for j in range(8)], b)


def cowbell(b, v=0):
    P.raw('perc', [(k, .5, 'cowbell', clip((76 if k == 0 else 60) + v)) for k in range(4)], b)


def claps(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(78 + v + P.r.randint(-3, 3))), (3, .5, 'clap', clip(82 + v + P.r.randint(-3, 3)))], b)


def hook(b, mel, v):
    P.add('pmel', mel, b, vel=v)
    P.add('pmel', mel, b, vel=v - 16, octave=-1)
    P.add('glock', mel, b, vel=58 + (v - 84) // 2, octave=1)


# ================================================================== the song
for i in range(4):                       # intro 0-3: the mirror ball starts turning
    b = i
    P.raw('drums', [(k, .5, 'kick', 86 + i * 4 + (8 if k == 0 else 0)) for k in range(4)], b)
    P.raw('drums', [(k, .25, 'hh', 48 + i * 3) for k in range(4)], b)
    P.add('glock', SPARKLE[i], b, vel=60 + i * 3)
    if i >= 1:
        bass(b, CH[b], nxt_of(b), 'octave', i, v=-22 + i * 4)
    if i >= 2:
        P.raw('drums', [(k + .5, .5, 'hh_open', 40 + i * 3) for k in range(4)], b)
        cowbell(b, v=-14)
P.raw('drums', [(2 + j * .25, .25, 'snare', 30 + j * 9) for j in range(8)], 3)


def verse(b0, answers):
    for i in range(8):
        b = b0 + i
        kit(b, 'verse', i % 4, crash=96 if i == 0 else 0, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'verse', i % 4)
        comp(b, CH[b], 'verse')
        P.add('vibes', VMEL[i], b, vel=48)
        if answers and i in VANS:
            P.add('glock', VANS[i], b, vel=58)


def pre(b0):
    for i in range(4):
        b = b0 + i
        kit(b, 'pre', i)
        bass(b, CH[b], nxt_of(b), 'eighths', i)
        comp(b, CH[b], 'pre', v=i * 3)
        P.add('vibes', PREM[i], b, vel=46)
        if i >= 2:
            claps(b, v=-10 + i * 3)


def chorus(b0, mel=HOOK, big=0):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'main', i % 4, v=big, crash=(104 + big) if i in (0, 4) else 0, fill=i == 7)
        bass(b, sym, nxt_of(b), 'octave', i % 4, v=big)
        comp(b, sym, 'disco', v=big)
        tamb(b, v=big)
        cowbell(b, v=-8 + big)
        claps(b, v=big)
        hook(b, mel[i], 84 + big)


verse(4, answers=False)
pre(12)
chorus(16)
verse(24, answers=True)
pre(32)
chorus(36, big=3)
for i in range(8):                       # ride 44-51: the piano break, cowbell on every beat
    b = 44 + i
    kit(b, 'main', i % 4, v=-4, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 'octave', i % 4, v=-4)
    comp(b, CH[b], 'verse', v=-2)
    cowbell(b, v=-2)
    P.add('pmel', RIDE[i], b, vel=78 + (i // 4) * 4)
for i in range(4):                       # break 52-55: the boss's toms roll in
    b = 52 + i
    kit(b, 'break', i)
    bass(b, CH[b], nxt_of(b), 'long', v=-8)
    comp(b, CH[b], 'long')
    P.raw('bosscall', [(k, .5, 'tom_lo', 58 + i * 8 + k * 2) for k in range(4)], b)
    if i == 3:
        P.raw('bosscall', [(2 + j * .25, .25, 'tom_hi' if j % 2 else 'tom_lo', 60 + j * 6) for j in range(8)], b)

for q in range(4):                       # BOSS 56-63: call / answer
    c, a = 56 + 2 * q, 57 + 2 * q
    kit(c, 'call', v=q * 2)
    P.raw('drums', [(0, 1, 'crash', 100 + q * 3)], c)
    bass(c, CH[c], nxt_of(c), 'long', v=q * 2)
    comp(c, CH[c], 'long', v=q * 2)
    k = 4 / len(CALLS[q])
    P.raw('bosscall', [(i * k, .5, 'tom_lo' if ch == 'J' else 'tom_hi', 104 if i == 0 else 96)
                       for i, ch in enumerate(CALLS[q]) if ch in 'JF'], c)
    kit(a, 'answer', v=q * 2, crash=100)
    bass(a, CH[a], nxt_of(a), 'octave', 3, v=q * 2)
    comp(a, CH[a], 'beats', v=q * 2)
    tamb(a, v=q * 2)
    claps(a, v=q * 2)

chorus(64, mel=VHOOK, big=6)
for i, (mel, sym) in enumerate(zip([HOOK[4], VHOOK[5], VHOOK[6]], ['Am7', 'B7', 'E'])):   # tag 72-74
    b = 72 + i
    kit(b, 'main', i, v=6, crash=110 if i == 0 else 0)
    bass(b, sym, nxt_of(b), 'octave', i, v=6)
    comp(b, sym, 'disco', v=6)
    tamb(b, v=6)
    claps(b, v=6)
    cowbell(b, v=-2)
    hook(b, mel, 92)
for beat, vv in ((0, 100), (1.5, 104), (3, 112)):   # bar 75: three band hits (1, the '&' of 2, 4)
    P.raw('drums', [(beat, .5, 'kick', min(127, vv + 10)), (beat, .5, 'snare', vv)], 75)
    P.raw('bass', [(beat, .4, root('E'), vv)], 75)
    keys(P, 75, 'E', beat, .35, vv - 14, lo=57, top=True, part='piano')
    P.raw('clap', [(beat, .5, 'clap', vv - 16)], 75)
P.raw('drums', [(3, 1, 'crash', 112)], 75)
P.raw('drums', [(0, 1, 'crash', 108), (0, .5, 'kick', 112)], 76)       # bar 76: E major rings
P.raw('bass', [(0, 3.5, root('E'), 100)], 76)
keys(P, 76, 'E', 0, 3.8, 84, lo=57, top=True, part='piano', roll=.02)
P.raw('pmel', [(0, 3.5, n('E5'), 84), (0, 3.5, n('G#5'), 76), (0, 3.5, n('B5'), 78), (0, 3.5, n('E6'), 80)], 76)
P.raw('glock', [(k * .06, 3, x, 62) for k, x in enumerate([n('E6'), n('G#6'), n('B6'), n('E7')])], 76)

# ------------------------------------------------------------------ phrasing
for a, b in ((4, 12), (24, 32)):
    F.arch(S, ['vibes'], a, b, 4, depth=8)
for a, b in ((16, 24), (36, 44), (64, 72)):
    F.arch(S, ['pmel', 'glock', 'piano'], a, b, 4, depth=7)
F.arch(S, ['pmel'], 44, 52, 4, depth=8)
F.hairpin(S, ['drums', 'bass', 'piano', 'clap'], 12, 16, -6, 6)
F.hairpin(S, ['drums', 'bass', 'piano', 'clap'], 32, 36, -6, 6)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)
F.finish(S)

# ================================================================== the player's part (the Cat Tower method)
# J = hit (the kick role), F = jump (the 2 & 4 rimshot and long notes; air 0.48 s at 118 BPM = under one beat).
# 8 cells = eighths, 16 = sixteenths (at 118 BPM a 16th is 0.127 s, under hard's 0.13 s gap: hard stays on 8ths
# with jumps). A A A' B per section; the chorus follows the hook; the boss bars: call = empty, answer = the call.
GROOVE = ['J.F.J.F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F.J.JJ']
VERSE = ['J.F...F.', 'J.F...F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F...F.', 'J.F...F.', 'J.F.J.F.', 'J.F.J.JJ']
PREP = ['J.J.J.J.', 'J.F.J.F.', 'JJJJJJJJ', 'JJJJJJF.']
CHORUS_P = ['J..JJF.J', 'F..JJ.J.', 'J..JJF.J', 'F...J.J.',     # the hook: da-da · da-da-DAA · da / its long notes
            'J..JJF.J', 'J.JJF.J.', 'F..JJJ..', 'J...JJJJ']
CHORUS_HARD = ['J.J.J.J.J.F...J.', 'F...J.J.J.J.J.J.', 'J.J.J.J.J.F...J.', 'F...J.J.J.J.J.J.',
               'J.J.J.J.J.F...J.', 'J.J.J.J.F...J.J.', 'F...J.J.J.J.J.J.', 'J.J.J.J.J.J.J.J.']
PART = {}


def _put(b0, pats):
    for i, p in enumerate(pats):
        PART[b0 + i] = p


_put(0, ['J.......', 'J.......', 'J...J...', 'J...J.JJ'])
_put(4, VERSE)
_put(12, PREP)
_put(16, CHORUS_P)
_put(24, VERSE)
_put(32, PREP)
_put(36, CHORUS_P)
_put(44, GROOVE + GROOVE)
_put(52, ['J.......', 'J.......', 'J...J...', 'J...J...'])
for q in range(4):
    PART[56 + 2 * q] = '........'
    PART[57 + 2 * q] = CALLS[q]
_put(64, CHORUS_P)
_put(72, CHORUS_P[4:7] + ['J..J..F.', 'J.......'])
PLAYER = dict(PART)
PLAYER_HARD = {b0 + i: p for b0 in (16, 36, 64) for i, p in enumerate(CHORUS_HARD)}
PLAYER_HARD.update({72 + i: p for i, p in enumerate(CHORUS_HARD[4:7])})
PLAYER_HARD.update({b: PART[b] for b in range(56, 64)})             # the duel: the answers are the calls
assert sorted(PLAYER) == list(range(N)), 'every bar needs a player pattern'

catch(S, PLAYER)
catch(S, PLAYER_HARD, soft=True)
backbeat(S)
