"""Monster Band 风格试写：放克（Funk）A 版，没有号类 — 104 BPM, E (E9 vamp, chorus C#m7-F#9 ... A9-B9-E9), 4/4, 73 bars (~2:48).

2026-11-16. The user: every song needs a STYLE you can name in 5 seconds (not a scene), all of them fairy-tale,
light and with a strong beat (unity-port/Docs/music-styles.md, 30 songs, 6 per world). This is the first style test.
It is also an A/B on brass: this file has none; style_funk_horns.py is the SAME song (same notes, same random
stream) plus a soft harmon trumpet and trombone that only punctuate. The user decides by ear whether horns stay.
The user also remembers that the licensed funk tracks we used had no big horn feel: funk lives in the rhythm
section (16th guitar, clav, bass locked to the kick), so A has to be funky on its own.

  * THE GROOVE (signature, every bar of the song): kick on 1, the 'a' of 2 and 3 ("咚 · · · | · · · 咚 | 咚"),
    snare hard on 2 & 4 with ghost notes around it, 16th hats accented on the beat; the bass locked to the kick
    with octave pops and muted ghosts. Beat 1 is always the heaviest thing in the bar.
  * THE CLAV RIFF (first thing you hear): chord stabs on 1 and 3, single-note chanks in between, on a clavinet.
  * THE HOOK (chorus): a syncopated 16th tune on clean guitar in octaves with a glockenspiel twinkling an octave
    up (the fairy-tale part); bars 2 and 4 leave a gap the clav answers (and, in B, the horns).
  * Fairy-tale sprinkle: the intro winds up (glockenspiel climbing), claps for kids in the breakdown, cowbell
    under the clav solo.
  * Instruments: Virtuosity kit, black-and-blue electric bass (+ ghosts), black-and-green guitars (muted 16ths,
    clean chanks, clean octave melody), GM clavinet played note by note (GMH; no CC0 clav recording yet, VCSL's
    Clavisynth is not downloaded), grand piano (chorus only), VSCO glockenspiel, VCSL tambourine / claps / cowbell.
    No flute, no clarinet, no brass, no sax. Everything CC0 / public domain except the GM bank (GeneralUser GS,
    free for any use).

  bars   section     lvl  what happens
  0-3    intro        0   clav riff alone; glock winds up; hats from bar 2, bass from bar 2, snare pickup
  4-7    groove       1   THE groove + clav riff + muted guitar 16ths
  8-15   verse        1   clean guitar melody (single line), glock answers; lighter kit
  16-23  chorus       2   hook: guitar octaves + glock; piano; claps 2 & 4; tambourine 8ths; clav answers bars 2 / 4
  24-27  inter        1   groove, clav riff louder
  28-35  verse2       1   melody varied, clav answers
  36-43  chorus2      2   hook again, bigger
  44-51  solo         1   clav solo over the vamp, cowbell on every beat
  52-55  breakdown    0   kick + bass + claps (everybody clap), clav riff soft
  56-59  build        1   snare 8ths -> 16ths, bass 8ths
  60-67  chorus3      2   hook, the biggest
  68-70  tag          2   the hook's last bars again
  71     hits         2   three band hits
  72     end          2   E9 rings

Run:  python3 render.py monster_band/style_funk --out out/monster_band
"""
from engine import Song, GMH
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, keys
from songs.monster_band._hand import let_ring, check_bars, clip
import instruments as I

F.EP = 'piano'
BPM = 104
VAMP = ['E9', 'E9', 'A9', 'A9', 'E9', 'E9', 'F#m7', 'B9sus']
CHORUS = ['C#m7', 'F#9', 'C#m7', 'F#9', 'A9', 'B9', 'E9', 'E9']
PLAN = ([('intro', c) for c in ['E9', 'E9', 'E9', 'E9']]
        + [('groove', c) for c in ['E9', 'E9', 'A9', 'B9sus']]
        + [('verse', c) for c in VAMP]
        + [('chorus', c) for c in CHORUS]
        + [('inter', c) for c in ['E9', 'E9', 'A9', 'B9sus']]
        + [('verse2', c) for c in VAMP]
        + [('chorus2', c) for c in CHORUS]
        + [('solo', c) for c in VAMP]
        + [('breakdown', c) for c in ['E9', 'E9', 'E9', 'E9']]
        + [('build', c) for c in ['A9', 'A9', 'B9sus', 'B9sus']]
        + [('chorus3', c) for c in CHORUS]
        + [('tag', c) for c in ['A9', 'B9', 'E9']]
        + [('hits', 'E9'), ('end', 'E9')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'chorus2': 2, 'solo': 1,
         'breakdown': 0, 'build': 1, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 73, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
LEAD = {'intro': 'clav', 'groove': 'clav', 'verse': 'gtr_m', 'chorus': 'gtr_m', 'inter': 'clav', 'verse2': 'gtr_m',
        'chorus2': 'gtr_m', 'solo': 'clav_lead', 'breakdown': 'clav', 'build': 'drums', 'chorus3': 'gtr_m',
        'tag': 'gtr_m', 'hits': 'drums', 'end': 'gtr_m'}

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('style-funk', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Wind-up Funk')
P = Pen(S, 1116)
F.add_band(S, P)
S.dyn[0] = -3.0
S.part('clav', GMH(7, bright=(1500, 7500), release=0.12), db=-11, pan=-0.30, verb=0.14, hp=170,
       peq=[(1000, -2, 1.0), (3200, -3, 1.0)])
S.part('clav_lead', GMH(7, bright=(1800, 8000), release=0.15), db=-8, pan=-0.05, verb=0.22, hp=170,
       peq=[(1000, -2, 1.0), (3200, -3, 1.0)])
S.part('glock', I.glock(), db=-17, pan=0.32, verb=0.30, lp=9000, peq=[(3000, -3, 1.0)])
S.part('clap', I.vcsl_perc(), db=-18, pan=-0.2, verb=0.16)
S.parts['gtr']['db'] = -18
for k in ('clav', 'clap'):
    P.feel[k] = 'tight'
n = P.n

# ------------------------------------------------------------------ tunes (one bar per string)
HOOK = ['G#4:.5 B4:.25 C#5:.25 -:.5 B4:.5 C#5:.5 E5:.5 -:1',       # C#m7
        'E5:.25 F#5:.5 E5:.25 C#5:.5 B4:.5 -:2',                    # F#9    gap: the answer
        'G#4:.5 B4:.25 C#5:.25 -:.5 B4:.5 C#5:.5 G#5:.5 -:1',       # C#m7   same, ends higher
        'F#5:.25 G#5:.5 F#5:.25 E5:.5 C#5:.5 -:2',                  # F#9    gap
        'A4:.5 C#5:.5 E5:.5 G#5:1 F#5:.5 E5:.5 -:.5',               # A9     the climb
        'B4:.5 D#5:.5 F#5:.5 A5:1 G#5:.5 F#5:1',                    # B9
        'G#5:1.5 E5:.5 F#5:.5 E5:.5 -:1',                           # E9     home
        '-:2 B4:.5 C#5:.5 E5:.5 F#5:.5']                            # E9     pickup
ANSWER = {1: '-:2 E5:.5 -:.25 E5:.25 C#5:.5 B4:.5', 3: '-:2 G#5:.5 -:.25 G#5:.25 F#5:.5 E5:.5'}
VMEL = ['B4:.5 -:.25 B4:.25 D5:.5 E5:.5 -:2', 'D5:.25 E5:.5 D5:.25 B4:.5 G#4:.5 -:2',
        'C#5:.5 -:.25 C#5:.25 E5:.5 F#5:.5 -:2', 'G5:.25 F#5:.5 E5:.25 C#5:.5 A4:.5 -:2',
        'B4:.5 -:.25 B4:.25 D5:.5 E5:.5 G#5:.5 E5:.5 -:1', 'F#5:.5 E5:.5 D5:.5 B4:.5 -:2',
        'A4:.5 C#5:.5 E5:.5 F#5:.5 -:.5 E5:.5 C#5:1', 'B4:3 -:1']
VMEL2 = VMEL[:4] + ['E5:.5 -:.25 E5:.25 G#5:.5 B5:.5 G#5:.5 E5:.5 -:1', 'F#5:.25 G#5:.5 F#5:.25 E5:.5 D5:.5 -:2',
                    'A4:.5 C#5:.5 E5:.5 A5:.5 -:.5 G#5:.5 F#5:1', 'F#5:2 E5:1 -:1']
VANS = {'E9': '-:2 G#4:.25 B4:.25 -:.25 D5:.25 E5:.5 -:.5', 'A9': '-:2 C#5:.25 E5:.25 -:.25 G5:.25 A5:.5 -:.5'}
SOLO = ['E5:.25 E5:.25 -:.25 G5:.25 -:.25 G#5:.25 B5:.5 -:.5 B5:.25 A5:.25 G#5:.5 E5:.5',
        'D5:.5 E5:.25 D5:.25 B4:.5 -:.5 B4:.25 D5:.25 E5:.5 -:1',
        'A5:.25 A5:.25 -:.25 C6:.25 -:.25 C#6:.25 E6:.5 -:.5 E6:.25 D6:.25 C#6:.5 A5:.5',
        'G5:.5 A5:.25 G5:.25 E5:.5 -:.5 E5:.25 G5:.25 A5:.5 -:1',
        'B5:.25 B5:.25 B5:.25 -:.25 B5:.25 B5:.25 -:.25 G#5:.25 B5:.5 G#5:.5 E5:.5 D5:.5',
        'E5:.25 G#5:.25 B5:.25 E6:.25 -:.5 D6:.5 B5:.5 G#5:.5 E5:1',
        'F#5:.5 A5:.5 C#6:.5 E6:.5 C#6:.5 A5:.5 F#5:1',
        'E6:.5 C#6:.25 E6:.25 -:.5 B5:.5 A5:.5 F#5:.5 -:1']
WINDUP = ['-:2 E5:.5 G#5:.5 B5:.5 D6:.5', '-:2 E5:.25 G#5:.25 B5:.25 D6:.25 E6:1',
          'E5:.25 G#5:.25 B5:.25 D6:.25 E6:.25 G#6:.25 -:.5 -:2', 'B5:.25 D6:.25 E6:.25 G#6:.25 B6:1 -:2']
check_bars(HOOK + VMEL + VMEL2 + SOLO + WINDUP + list(ANSWER.values()) + list(VANS.values()))


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ------------------------------------------------------------------ drums: the funk groove, written out
def kit(b, kind, pos, v=0, crash=0, fill=False):
    r = P.r
    ev = []

    def at(s, d, a, vel):
        ev.append((s / 4, d, a, clip(vel + v)))

    def hats16(top, mid, low, skip=()):
        for s in range(16):
            if s in skip:
                continue
            vel = top if s % 4 == 0 else mid if s % 2 == 0 else low
            at(s, .25, 'hh', vel + r.randint(-3, 3))
    if kind == 'main':                  # kick 1, 'a' of 2, 3 ; snare 2 & 4 hard ; ghosts around them
        at(0, .5, 'kick', 114); at(7, .5, 'kick', 80); at(8, .5, 'kick', 100)
        if pos == 1:
            at(10, .5, 'kick', 72)
        if pos == 3 and not fill:
            at(14, .5, 'kick', 82)
        at(4, .5, 'snare', 106); at(12, .5, 'snare', 110)
        for s in ((6, 9, 15) if pos % 2 == 0 else (3, 10, 14)):
            if not (fill and s >= 12):
                at(s, .25, 'snare', r.randint(14, 24))
        hats16(84, 64, 38, skip=range(12, 16) if fill else (14,) if pos == 3 else ())
        if pos == 3 and not fill:
            at(14, .5, 'hh_open', 66)
    elif kind == 'verse':               # same skeleton, lighter
        at(0, .5, 'kick', 102); at(8, .5, 'kick', 88)
        if pos % 2 == 1:
            at(7, .5, 'kick', 68)
        at(4, .5, 'snare', 92); at(12, .5, 'snare', 96)
        for s in ((6, 15) if pos % 2 == 0 else (10,)):
            at(s, .25, 'snare', r.randint(12, 20))
        hats16(72, 54, 30, skip=range(12, 16) if fill else ())
    elif kind == 'break':               # kick 1 & 3, hat foot 2 & 4: the claps carry the backbeat
        at(0, .5, 'kick', 96); at(8, .5, 'kick', 84)
        at(4, .25, 'hh_foot', 62); at(12, .25, 'hh_foot', 66)
    elif kind == 'build':
        at(0, .5, 'kick', 96); at(8, .5, 'kick', 88)
        step = 2 if pos < 2 else 1
        k = 16 // step
        for j in range(k):
            at(j * step, .25, 'snare', 38 + pos * 14 + 14 * j / k)
    if fill:                            # snare, toms after the backbeat on 4
        at(13, .25, 'snare', 76); at(14, .25, 'tom_hi', 92); at(15, .25, 'tom_lo', 100)
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ------------------------------------------------------------------ bass: locked to the kick, octave pops
def bass(b, sym, nxt, kind, pos=0, v=0):
    r = root(sym)
    appr = root(nxt) - 1 if nxt else r
    if kind == 'main':
        ev = [(0, .45, r, 108), (.5, .15, r + 12, 82), (1.75, .2, r + 10, 74), (2, .4, r, 98),
              (2.75, .2, r + 7, 78), (3, .2, r + 10, 84), (3.5, .15, r + 12, 72)]
        if pos == 1:
            ev[2] = (1.5, .15, r + 12, 76)
        P.raw('bass', [(t, d, x, clip(vv + v)) for t, d, x, vv in ev], b)
        P.raw('ghost', [(.75, .15, r, 42), (3.75, .15, appr, 44)], b)
    elif kind == 'verse':
        P.raw('bass', [(0, .6, r, clip(92 + v)), (1.75, .2, r + 10, clip(66 + v)), (2, .45, r, clip(84 + v)),
                       (2.75, .2, r + 7, clip(68 + v))], b)
        if pos % 2 == 1:
            P.raw('bass', [(3.5, .15, r + 12, clip(62 + v))], b)
        P.raw('ghost', [(3.75, .15, appr, 40)], b)
    elif kind == 'long':
        P.raw('bass', [(0, .5, r, clip(92 + v)), (2, 1.5, r, clip(74 + v))], b)
    elif kind == 'eighths':
        P.raw('bass', [(j * .5, .4, r + (12 if j % 2 else 0), clip(72 + pos * 6 + (8 if j % 2 == 0 else 0) + v))
                       for j in range(8)], b)


# ------------------------------------------------------------------ clav riff, guitars, keys
def clav(b, sym, v=0, part='clav'):
    """The riff: chord on 1 and 3 (the beat), single-note chanks on the 'e' / 'a' around them."""
    ch = voice(sym, 60)[-3:]
    top, mid = ch[-1], ch[-2]
    ev = [(0, .22, x, 92) for x in ch] + [(.75, .12, mid, 58), (1.5, .12, top, 64), (2.25, .12, mid, 56)]
    ev += [(2, .22, x, 84) for x in ch] + [(2.75, .12, mid, 58), (3.5, .12, top, 66)]
    P.raw(part, [(t, d, x, clip(vv + v + P.r.randint(-3, 3))) for t, d, x, vv in ev], b)


def gtr16(b, sym, v=0):
    """Muted guitar: chanks on 2 & 4 and soft scratches on the '&'s."""
    two = voice(sym, 64)[-2:]
    ev = [(1, .2, x, 70) for x in two] + [(3, .2, x, 72) for x in two]
    ev += [(s, .15, x, 50) for s in (.5, 1.5, 2.5, 3.5) for x in two]
    P.raw('gtr', [(t, d, x, clip(vv + v + P.r.randint(-4, 4))) for t, d, x, vv in ev], b)


def piano(b, sym, v=0):
    keys(P, b, sym, 0, .9, 74 + v, lo=57, top=True, part='piano', roll=.008)
    keys(P, b, sym, 2.5, .35, 60 + v, lo=57, part='piano')


def tamb(b, v=0):
    P.raw('perc', [(j * .5, .25, 'tamb', clip((64 if j % 2 == 0 else 40) + (6 if j == 0 else 0) + v + P.r.randint(-3, 3)))
                   for j in range(8)], b)


def clap(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(78 + v + P.r.randint(-3, 3))), (3, .5, 'clap', clip(82 + v + P.r.randint(-3, 3)))], b)


def cowbell(b, v=0):
    P.raw('perc', [(k, .5, 'cowbell', clip((78 if k == 0 else 62) + v)) for k in range(4)], b)


def melody(b, mel, v, octaves=False):
    P.add('gtr_m', mel, b, vel=v)
    if octaves:
        P.add('gtr_m', mel, b, vel=v - 18, octave=-1)


# ================================================================== the song
for i in range(4):                      # intro 0-3: the clav alone, the glockenspiel winds the toy up
    b = i
    clav(b, CH[b], v=-4 + i * 2)        # v2: at -14 the first two bars measured 16 dB under the verse (-38 dB)
    P.add('glock', WINDUP[i], b, vel=62 + i * 4)
    P.raw('drums', [(0, .5, 'kick', 84 + i * 3), (1, .25, 'hh_foot', 52), (3, .25, 'hh_foot', 56)], b)
    if i >= 2:
        P.raw('drums', [(k * .5, .25, 'hh', 50 + (14 if k % 2 == 0 else 0) + i * 3) for k in range(8)], b)
        bass(b, CH[b], nxt_of(b), 'verse', i, v=-12)
P.raw('drums', [(2 + j * .25, .25, 'snare', 30 + j * 9) for j in range(8)], 3)

for i in range(4):                      # groove 4-7
    b = 4 + i
    kit(b, 'main', i, v=-6, crash=96 if i == 0 else 0, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'main', i, v=-6)
    clav(b, CH[b])
    gtr16(b, CH[b], v=-4)


def verse(b0, mel, answers):
    for i in range(8):
        b = b0 + i
        kit(b, 'verse', i % 4, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'verse', i % 4)
        clav(b, CH[b], v=-12)
        gtr16(b, CH[b], v=-10)
        melody(b, mel[i], 70 if i < 4 else 76)
        if i in (0, 2) and answers == 'glock':
            P.add('glock', VANS[CH[b]], b, vel=60, octave=1)
        if i in (1, 3) and answers == 'clav':
            P.add('clav_lead', VANS[CH[b]], b, vel=72)


def chorus(b0, big=0):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'main', i % 4, v=big, crash=(104 + big) if i in (0, 4) else 0, fill=i == 7)
        bass(b, sym, nxt_of(b), 'main', i % 4, v=big)
        clav(b, sym, v=-4 + big)
        gtr16(b, sym, v=big)
        piano(b, sym, v=-6 + big)
        tamb(b, v=big)
        clap(b, v=big)
        melody(b, HOOK[i], 84 + big, octaves=True)
        P.add('glock', HOOK[i], b, vel=58 + big, octave=1)
        if i in ANSWER:
            P.add('clav_lead', ANSWER[i], b, vel=78 + big)


verse(8, VMEL, 'glock')
chorus(16)
for i in range(4):                      # inter 24-27
    b = 24 + i
    kit(b, 'main', i, v=-4, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'main', i, v=-4)
    clav(b, CH[b], v=4)
    gtr16(b, CH[b], v=-2)
verse(28, VMEL2, 'clav')
chorus(36, big=3)
for i in range(8):                      # solo 44-51: the clav takes a ride, cowbell on every beat
    b = 44 + i
    kit(b, 'main', i % 4, v=-3, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 'main', i % 4, v=-3)
    gtr16(b, CH[b], v=-4)
    cowbell(b, v=-6)
    P.add('clav_lead', SOLO[i], b, vel=80 + (i // 4) * 4)
for i in range(4):                      # breakdown 52-55: kick, bass, everybody clap
    b = 52 + i
    kit(b, 'break', i)
    bass(b, CH[b], nxt_of(b), 'long', i, v=-6)
    clap(b, v=-2)
    clav(b, CH[b], v=-16 + i * 2)
    if i == 3:
        P.add('glock', WINDUP[3], b, vel=60)
for i in range(4):                      # build 56-59
    b = 56 + i
    kit(b, 'build', i)
    bass(b, CH[b], nxt_of(b), 'eighths', i)
    clav(b, CH[b], v=-8 + i * 4)
    clap(b, v=-10 + i * 4)
chorus(60, big=6)
for i in range(3):                      # tag 68-70: the hook's last three bars
    b = 68 + i
    k = 4 + i
    kit(b, 'main', i, v=6, crash=110 if i == 0 else 0)
    bass(b, CH[b], nxt_of(b), 'main', i, v=6)
    clav(b, CH[b], v=2)
    gtr16(b, CH[b], v=6)
    piano(b, CH[b])
    tamb(b, v=6)
    clap(b, v=6)
    melody(b, HOOK[k], 92, octaves=True)
    P.add('glock', HOOK[k], b, vel=66, octave=1)
for beat, vv in ((0, 100), (1.5, 104), (3, 112)):   # bar 71: three band hits (1, the '&' of 2, 4)
    P.raw('drums', [(beat, .5, 'kick', min(127, vv + 10)), (beat, .5, 'snare', vv)], 71)
    P.raw('bass', [(beat, .4, root('E9'), vv)], 71)
    keys(P, 71, 'E9', beat, .35, vv - 14, lo=57, top=True, part='piano')
    P.raw('clav', [(beat, .25, x, vv - 10) for x in voice('E9', 60)[-3:]], 71)
    P.raw('clap', [(beat, .5, 'clap', vv - 16)], 71)
P.raw('drums', [(3, 1, 'crash', 112)], 71)
P.raw('drums', [(0, 1, 'crash', 108), (0, .5, 'kick', 112)], 72)      # bar 72: the last chord rings
P.raw('bass', [(0, 3.5, root('E9'), 100)], 72)
keys(P, 72, 'E9', 0, 3.8, 84, lo=57, top=True, part='piano', roll=.02)
P.raw('gtr_m', [(0, 3.5, n('E5'), 84), (0, 3.5, n('E4'), 66)], 72)
P.raw('glock', [(k * .06, 3, x, 62) for k, x in enumerate([n('E6'), n('G#6'), n('B6'), n('E7')])], 72)

# ------------------------------------------------------------------ phrasing
for a, b in ((8, 16), (28, 36)):
    F.arch(S, ['gtr_m', 'clav'], a, b, 4, depth=8)
for a, b in ((16, 24), (36, 44), (60, 68)):
    F.arch(S, ['gtr_m', 'glock', 'piano', 'clav'], a, b, 4, depth=7)
F.arch(S, ['clav_lead'], 44, 52, 4, depth=8)
F.hairpin(S, ['drums', 'bass', 'clav', 'clap'], 56, 60, -6, 8)
F.hairpin(S, ['gtr_m', 'drums'], 32, 36, 0, 6)
let_ring(S, N - 1, 7.0)
F.finish(S)

# ================================================================== the player's part (Cat Tower method, 2026-11-16)
# The player is the band's drummer: this part IS the level's chart, written with the song instead of derived from it.
# J = hit (kick / rim role, the low drum), F = jump (snare role and long notes; a jump needs ~0.54 s of air at 104 BPM,
# so the next note comes a whole beat later at the earliest). One string per bar: 8 cells = eighth notes,
# 16 cells = sixteenths (hard only). Phrases are A A A' B: the same section always gets the same pattern.
# The chorus follows the HOOK's rhythm (what a listener hums) and the horns' answer in bars 2 / 4.
GROOVE = ['J.F.J.F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F.J.JJ']                     # kick 1 & 3, snare 2 & 4; B: kick 4 & 4&
VERSE = ['J.F...F.', 'J.F...F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F...F.', 'J.F...F.', 'J.F.J.F.', 'J.F.J.JJ']
CHORUS = ['JJ.JJF..', 'J.J.F.JJ', 'JJ.JJF..', 'J.J.F.JJ',                   # hook 'da-da-da · da-da-DAA' / horns answer
          'JJJF.JJ.', 'JJJF.JF.', 'F..JJJ..', 'J...JJJJ']                    # the climb, home (a jump on the long note), pickup
CHORUS_HARD = ['J.JJ..J.J.F...J.', 'JJ.JJ.J.F...J.J.', 'J.JJ..J.J.F...J.', 'JJ.JJ.J.F...J.J.',
               'J.J.J.F...J.J.J.', 'J.J.J.F...J.F...', 'F.....J.J.J.J.J.', 'J.J.J...JJJJJJJJ']
PART = {}


def _put(b0, pats, hard=None):
    for i, p in enumerate(pats):
        PART[b0 + i] = p


_put(0, ['J.......', 'J.......', 'J...J...', 'J...J.J.'])
_put(4, GROOVE)
_put(8, VERSE)
_put(16, CHORUS)
_put(24, GROOVE)
_put(28, VERSE)
_put(36, CHORUS)
_put(44, GROOVE + GROOVE)
_put(52, ['J.....F.', 'J.....F.', 'J.....F.', 'J.F.J.F.'])
_put(56, ['J...J...', 'J.J.J.J.', 'JJJJJJJJ', 'JJJJJJF.'])
_put(60, CHORUS)
_put(68, CHORUS[4:7] + ['J..J..F.', 'J.......'])
PLAYER = dict(PART)
PLAYER_HARD = {b0 + i: p for b0 in (16, 36, 60) for i, p in enumerate(CHORUS_HARD)}
PLAYER_HARD.update({68 + i: p for i, p in enumerate(CHORUS_HARD[4:7])})
assert sorted(PLAYER) == list(range(N)), 'every bar needs a player pattern'


# ------------------------------------------------------------------ the song's drums catch the player's part
# 2026-11-16 v2: every hit the player plays is a real drum hit in the song (the sound the player hears IS the song's
# drum, not a sound picked at random). Where the normal part has a hit the groove does not (the chorus follows the
# hook, so the kick and snare now catch the hook's accents, as a funk drummer does), the hit is added here.
from songs.monster_band._hand import catch, backbeat  # noqa: E402  (moved to _hand.py 2026-11-16, used by every new song)


catch(S, PLAYER)
catch(S, PLAYER_HARD, soft=True)
backbeat(S)                             # v3: the 2 & 4 rimshot, its own part (user: 节奏感不强)
