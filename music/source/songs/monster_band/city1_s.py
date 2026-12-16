"""Monster Band 玩具小镇第 1 关（30 首新结构）：摩城灵魂乐（Motown） — 104 BPM, C major (last chorus up to D-flat),
4/4, 70 bars (~2:47).

2026-11-16. The FIRST level of the game: the clearest beat of all 30 songs. Style first (unity-port/Docs/music-styles.md):
you must hear Motown in five seconds.

  * THE MOTOWN BEAT (every bar of the song): the snare on ALL FOUR beats (1 and 3 soft, 2 and 4 a hard rimshot),
    a tambourine on every beat, the kick on 1 and 3, a piano pounding quarter-note chords, a clean guitar chank on
    2 and 4. Every beat has a sound; beat 1 (kick + snare + piano + bass root) is the heaviest.
  * THE BASS sings: a melodic electric bass, root on 1, then the fifth / octave / third walking in eighths with a
    short chromatic approach into the next bar (short, so it never eats THE ONE).
  * THE HOOK: a piano melody in octaves, high (Motown's bright piano), doubled by soft vibes; its rhythm is
    "DAA da-da DAA DAA" (quarter notes on the beat), the simplest of the 30 hooks. Bars 4 and 8 leave a gap the
    horns answer (harmon trumpet + trombone, short and far back: I approved soft horns on the funk test).
  * Fairy-tale: a harp glissando opens the song and sweeps into every chorus; vibes twinkle the answers.
  * No flute, no clarinet, no sax, no bowed strings. All CC0 / public domain (no credits).

  bars   section    lvl  what happens
  0-3    intro       0   harp sweep; the Motown beat soft (snare x4, tambourine x4), bass; vibes preview from bar 2
  4-11   verse       1   piano melody (single line), vibes answer; snare x4 lighter, piano quarters soft
  12-15  pre         1   Dm7 Em7 F G7 climbing, piano melody up; drum fill into the chorus; harp sweep
  16-23  chorus      2   hook: piano octaves + vibes; horns answer bars 4 / 8; claps 2 & 4; tambourine 8ths
  24-27  inter       1   the beat + the bass riff; vibes
  28-35  verse2      1   melody varied
  36-39  pre2        1
  40-47  chorus2     2   hook, horns punch on the chorus downbeats too
  48-51  break       0   stop-time: snare on every beat, claps, bass on 1 - everybody clap
  52-55  bridge      1   Am Em F A-flat7: vibes melody, side stick; A-flat7 pivots up a half step
  56-63  chorus3     2   KEY CHANGE to D-flat: the hook, the biggest
  64-67  tag         2   the hook's last four bars again
  68     hits        2   three band hits
  69     end         2   D-flat 6/9 rings

Run:  python3 render.py monster_band/style_motown --out out/monster_band
"""
from engine import Song
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, keys, tones, near
from songs.monster_band._hand import let_ring, check_bars, clip, tr, catch, backbeat, by_section
import instruments as I

F.EP = 'piano'
BPM = 104
VERSE = ['C', 'Am', 'F', 'G', 'C', 'Am', 'Dm7', 'G7']
PRE = ['Dm7', 'Em7', 'F', 'G7']
CHORUS = ['F', 'G', 'C', 'Am', 'F', 'G', 'C', 'C']
UP = ['Gb', 'Ab', 'Db', 'Bbm', 'Gb', 'Ab', 'Db', 'Db']          # the chorus a half step up
PLAN = ([('intro', c) for c in ['C', 'Am', 'F', 'G']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('inter', c) for c in ['C', 'Am', 'F', 'G']]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('break', c) for c in ['C', 'C', 'C', 'C']]
        + [('bridge', c) for c in ['Am', 'Em', 'F', 'Ab7']]
        + [('chorus3', c) for c in UP]
        + [('tag', c) for c in UP[4:]]
        + [('hits', 'Db'), ('end', 'Db69')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'pre2': 1, 'chorus2': 2, 'break': 0,
         'bridge': 1, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
LEAD = {'intro': 'vibes', 'verse': 'pmel', 'pre': 'pmel', 'chorus': 'pmel', 'inter': 'vibes', 'verse2': 'pmel',
        'pre2': 'pmel', 'chorus2': 'pmel', 'break': 'drums', 'bridge': 'vibes', 'chorus3': 'pmel', 'tag': 'pmel',
        'hits': 'drums', 'end': 'pmel'}

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('city1-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Toy Town Motown')
P = Pen(S, 1016)
F.add_band(S, P)
S.dyn[0] = -5.5                     # v2: at -3 the intro / break sat only 3.1 dB under the verse (target 5-7)
S.parts['piano']['db'] = -10        # v2: the quarter-note piano filled the mids (mid -9.7)
S.part('pmel', I.grand_piano(), db=-6, pan=0.06, verb=0.26, hp=180, peq=[(800, -2, 0.9), (3200, -2, 1.0)])
S.part('harp', I.harp(), db=-13, pan=-0.30, verb=0.36, hp=150)
S.part('clap', I.vcsl_perc(), db=-20, pan=-0.2, verb=0.16)
S.part('tpt', I.orch('trumpet', 'harmon'), db=-15, pan=0.30, verb=0.34, hp=300, lp=4500, peq=[(2400, -6, 1.2), (1000, -2, 1.0)])
S.part('tbn', I.orch('trombone', 'stac'), db=-16, pan=-0.22, verb=0.30, hp=90, lp=3000, peq=[(1000, -2, 1.0)])
S.parts['vibes']['db'] = -7
for k in ('clap',):
    P.feel[k] = 'tight'
for k in ('tpt', 'tbn'):
    P.feel[k] = 'lead'
n = P.n

# ------------------------------------------------------------------ tunes (one bar per string, key of C)
HOOK = ['C5:1 A4:.5 C5:.5 D5:1 C5:1',          # F    DAA da-da DAA DAA
        'B4:1 G4:.5 B4:.5 D5:2',               # G
        'E5:1 C5:.5 E5:.5 G5:1 E5:1',          # C    the same cell, higher
        'A5:2 -:2',                            # Am   long: the horns answer
        'C5:1 A4:.5 C5:.5 F5:1 E5:1',          # F
        'D5:1 B4:.5 D5:.5 G5:1 F5:1',          # G
        'E5:3 D5:.5 C5:.5',                    # C    home
        'C5:2 -:2']                            # C    the horns pick up into what comes next
ANSWER = {3: '-:2 E5:.5 C5:.5 A4:.5 C5:.5', 7: '-:2 G4:.5 A4:.5 C5:.5 D5:.5'}
VMEL = ['E4:1 G4:1 C5:1.5 -:.5', 'A4:.5 G4:.5 E4:1 -:2', 'F4:1 A4:1 C5:1.5 -:.5', 'D5:.5 C5:.5 B4:1 -:2',
        'E4:1 G4:1 C5:1 E5:1', 'D5:.5 C5:.5 A4:1 -:2', 'F4:1 A4:1 D5:1 C5:1', 'B4:2 -:2']
VMEL2 = VMEL[:4] + ['G4:1 C5:1 E5:1 G5:1', 'F5:.5 E5:.5 C5:1 -:2', 'A4:1 D5:1 F5:1 E5:1', 'D5:2 -:2']
VANS = {1: '-:2 C5:.5 E5:.5 G5:1', 3: '-:2 B4:.5 D5:.5 G5:1', 5: '-:2 E5:.5 C5:.5 A4:1'}
PREMEL = ['D5:1 F5:1 A5:2', 'E5:1 G5:1 B5:2', 'F5:1 A5:1 C6:1 A5:1', 'G5:2 F5:1 D5:1']
BRIDGE = ['C5:2 E5:2', 'B4:2 G4:2', 'A4:2 C5:1 F5:1', 'Eb5:2 C5:2']
PREVIEW = ['E5:1 C5:.5 E5:.5 G5:1 E5:1', 'D5:1 B4:.5 D5:.5 G5:2']
check_bars(HOOK + VMEL + VMEL2 + PREMEL + BRIDGE + PREVIEW + list(ANSWER.values()) + list(VANS.values()))


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


def third(sym, r):
    return near(tones(sym)[1], r + 4)


# ------------------------------------------------------------------ drums: the Motown beat
def kit(b, kind, pos, v=0, crash=0, fill=False):
    ev = []

    def at(s, d, a, vel):
        ev.append((s / 4, d, a, clip(vel + v + (P.r.randint(-2, 2) if a == 'hh' else 0))))
    if kind == 'main':                  # kick 1 & 3, snare on all four (2 & 4 hard -> rimshot), light 8th hats
        at(0, .5, 'kick', 112); at(8, .5, 'kick', 100)
        if pos in (1, 3) and not fill:
            at(6, .5, 'kick', 74)
        for s, vel in ((0, 78), (4, 106), (8, 80), (12, 108)):
            at(s, .5, 'snare', vel)
        for s in range(0, 16, 2):
            if fill and s >= 12:
                continue
            at(s, .25, 'hh', 56 if s % 4 == 0 else 38)
        if pos == 3 and not fill:
            at(14, .5, 'hh_open', 58)
    elif kind == 'verse':
        at(0, .5, 'kick', 104); at(8, .5, 'kick', 92)
        for s, vel in ((0, 66), (4, 98), (8, 68), (12, 100)):
            at(s, .5, 'snare', vel)
        for s in range(0, 16, 2):
            if fill and s >= 12:
                continue
            at(s, .25, 'hh', 48 if s % 4 == 0 else 30)
    elif kind == 'break':               # stop-time: the snare alone on every beat, kick on 1
        at(0, .5, 'kick', 98)
        for s, vel in ((0, 60), (4, 94), (8, 62), (12, 96)):
            at(s, .5, 'snare', vel)
    elif kind == 'bridge':              # kick 1 & 3, side stick 2 & 4 (stays a side stick: under the rim level)
        at(0, .5, 'kick', 92); at(8, .5, 'kick', 80)
        at(4, .5, 'side', 84); at(12, .5, 'side', 88)
        for s in range(0, 16, 2):
            at(s, .25, 'hh', 44 if s % 4 == 0 else 28)
    if fill:                            # after the backbeat on 4: snare, high tom, low tom
        at(13, .25, 'snare', 76); at(14, .25, 'tom_hi', 92); at(15, .25, 'tom_lo', 100)
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ------------------------------------------------------------------ bass: the singing Motown bass
def bass(b, sym, nxt, kind, v=0):
    r = root(sym)
    appr = (root(nxt) - 1) if nxt else r
    if kind == 'main':
        ev = [(0, .9, r, 106), (1.5, .4, r + 7, 76), (2, .45, r + 12, 90), (2.5, .4, r + 7, 72), (3, .4, third(sym, r), 82),
              (3.5, .22, appr, 66)]
    elif kind == 'verse':
        ev = [(0, .9, r, 96), (2, .9, r + 7, 80), (3.5, .22, appr, 62)]
    elif kind == 'break':
        ev = [(0, .8, r, 94)]
    elif kind == 'half':
        ev = [(0, 1.8, r, 88), (2, 1.6, r + 7, 74)]
    P.raw('bass', [(t, d, x, clip(vv + v)) for t, d, x, vv in ev], b)


# ------------------------------------------------------------------ piano, guitar, tambourine, claps, harp
def piano(b, sym, v=0):
    """Quarter-note chords on every beat: the Motown piano."""
    for k, vel in ((0, 80), (1, 66), (2, 72), (3, 66)):
        keys(P, b, sym, k, .42, vel + v, lo=55, part='piano', roll=.006 if k == 0 else 0)


def chank(b, sym, v=0):
    for k in (1, 3):
        P.raw('gtr_c', [(k + i * .008, .32, x, clip(74 + v + P.r.randint(-3, 3))) for i, x in enumerate(voice(sym, 60)[-3:])], b)


def tamb(b, eighths=False, v=0):
    if eighths:
        ev = [(j * .5, .25, 'tamb', (66 if j in (2, 6) else 62) if j % 2 == 0 else 36) for j in range(8)]
    else:
        ev = [(k, .25, 'tamb', 66 if k in (1, 3) else 62) for k in range(4)]
    P.raw('perc', [(t, d, x, clip(vv + v + P.r.randint(-3, 3))) for t, d, x, vv in ev], b)


def clap(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(78 + v + P.r.randint(-3, 3))), (3, .5, 'clap', clip(82 + v + P.r.randint(-3, 3)))], b)


def gliss(b, beat, sym, v=0):
    """A harp sweep up through the chord, two octaves in one beat."""
    pcs = tones(sym)[:3]
    xs = sorted(m for m in range(60, 85) if m % 12 in pcs)[:9]
    P.raw('harp', [(beat + i * .11, 1.2, x, clip(46 + i * 3 + v)) for i, x in enumerate(xs)], b)


def melody(b, mel, v, octaves=False, vibes=False):
    P.add('pmel', mel, b, vel=v)
    if octaves:
        P.add('pmel', mel, b, vel=v - 16, octave=-1)
    if vibes:
        P.add('vibes', mel, b, vel=46)


def stab(b, beat, sym, v, dur=.3):
    hi = voice(sym, 64)[-2:]
    P.raw('tpt', [(beat, dur, x, clip(v - (0 if k else 4))) for k, x in enumerate(hi)], b)
    P.raw('tbn', [(beat, dur, voice(sym, 50)[0], clip(v - 6))], b)


def answer(b, mel, v):
    P.add('tpt', mel, b, vel=v)
    P.add('tbn', mel, b, vel=v - 8, octave=-1)


# ================================================================== the song
gliss(0, 0, 'C')
for i in range(4):                      # intro 0-3: the beat soft, the bass, vibes preview from bar 2
    b = i
    kit(b, 'verse', i, v=-14 + i * 3, fill=i == 3)
    tamb(b, v=-10 + i * 2)
    bass(b, CH[b], nxt_of(b), 'verse', v=-10 + i * 2)
    if i >= 2:
        P.add('vibes', PREVIEW[i - 2], b, vel=46)
        keys(P, b, CH[b], 0, 3.6, 52, part='piano', roll=.02)
gliss(3, 3, 'G', v=-4)


def verse(b0, mel):
    for i in range(8):
        b = b0 + i
        kit(b, 'verse', i % 4, crash=88 if i == 0 else 0)
        bass(b, CH[b], nxt_of(b), 'verse')
        piano(b, CH[b], v=-14)
        chank(b, CH[b], v=-6)
        tamb(b, v=-4)
        melody(b, mel[i], 72 if i < 4 else 76)
        if i in VANS:
            P.add('vibes', VANS[i], b, vel=48)


def pre(b0):
    for i in range(4):
        b = b0 + i
        kit(b, 'verse', i, v=i * 3, fill=i == 3)
        bass(b, CH[b], nxt_of(b), 'main', v=-8 + i * 3)
        piano(b, CH[b], v=-10 + i * 3)
        chank(b, CH[b], v=-4)
        tamb(b, eighths=i >= 2, v=-4)
        melody(b, PREMEL[i], 74 + i * 4)
    gliss(b0 + 3, 3, CH[b0 + 3], v=4)


def chorus(b0, semis=0, big=0, punch=False):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'main', i % 4, v=big, crash=(104 + big) if i in (0, 4) else 0, fill=i == 7)
        bass(b, sym, nxt_of(b), 'main', v=big)
        piano(b, sym, v=-6 + big)
        chank(b, sym, v=big)
        tamb(b, eighths=True, v=big)
        clap(b, v=big)
        melody(b, tr(P, HOOK[i], semis), 84 + big, octaves=True, vibes=True)
        if i in ANSWER:
            answer(b, tr(P, ANSWER[i], semis), 76 + big)
            P.add('vibes', tr(P, ANSWER[i], semis), b, vel=44, octave=1)
        if punch and i in (0, 4):
            stab(b, 0, sym, 80 + big, dur=.25)


verse(4, VMEL)
pre(12)
chorus(16)
for i in range(4):                      # inter 24-27
    b = 24 + i
    kit(b, 'main', i, v=-6, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'main', v=-2)
    piano(b, CH[b], v=-12)
    chank(b, CH[b], v=-4)
    tamb(b, v=-2)
    P.add('vibes', PREVIEW[i % 2] if i < 2 else VANS[1 if i == 2 else 3], b, vel=48)
verse(28, VMEL2)
pre(36)
chorus(40, big=3, punch=True)
for i in range(4):                      # break 48-51: stop-time, everybody clap
    b = 48 + i
    kit(b, 'break', i)
    bass(b, CH[b], nxt_of(b), 'break')
    clap(b, v=-2)
    tamb(b, v=-8)
    if i == 3:
        gliss(b, 2, 'C', v=-6)
for i in range(4):                      # bridge 52-55
    b = 52 + i
    kit(b, 'bridge', i, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'half')
    keys(P, b, CH[b], 0, 1.8, 64, part='piano', roll=.02)
    keys(P, b, CH[b], 2, 1.8, 58, part='piano')
    tamb(b, v=-10)
    P.add('vibes', BRIDGE[i], b, vel=48)
    P.add('pmel', BRIDGE[i], b, vel=60, octave=-1)
gliss(55, 3, 'Ab7', v=6)
chorus(56, semis=1, big=6, punch=True)
for i in range(4):                      # tag 64-67: the hook's last four bars, in D-flat
    b = 64 + i
    k = 4 + i
    kit(b, 'main', i, v=6, crash=110 if i == 0 else 0, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'main', v=6)
    piano(b, CH[b])
    chank(b, CH[b], v=6)
    tamb(b, eighths=True, v=6)
    clap(b, v=6)
    melody(b, tr(P, HOOK[k], 1), 92, octaves=True, vibes=True)
    if k in ANSWER:
        answer(b, tr(P, ANSWER[k], 1), 84)
for beat, vv in ((0, 100), (1.5, 104), (3, 112)):   # bar 68: three band hits (1, the '&' of 2, 4)
    P.raw('drums', [(beat, .5, 'kick', min(127, vv + 10)), (beat, .5, 'snare', vv)], 68)
    P.raw('bass', [(beat, .4, root('Db'), vv)], 68)
    keys(P, 68, 'Db', beat, .35, vv - 14, lo=57, top=True, part='piano')
    P.raw('clap', [(beat, .5, 'clap', vv - 16)], 68)
    stab(68, beat, 'Db', vv - 18, dur=.35)
P.raw('drums', [(3, 1, 'crash', 112)], 68)
P.raw('drums', [(0, 1, 'crash', 108), (0, .5, 'kick', 112)], 69)      # bar 69: the last chord rings
P.raw('bass', [(0, 3.5, root('Db'), 100)], 69)
keys(P, 69, 'Db69', 0, 3.8, 84, lo=57, top=True, part='piano', roll=.02)
P.raw('pmel', [(0, 3.5, n('Db5'), 86), (0, 3.5, n('Db4'), 70)], 69)
gliss(69, 0, 'Db', v=8)
P.raw('tpt', [(0, 3.0, n('Ab4'), 70), (0, 3.0, n('Db5'), 74)], 69)
P.raw('tbn', [(0, .6, n('Db3'), 72)], 69)

# ------------------------------------------------------------------ phrasing
for a, b in ((4, 12), (28, 36)):
    F.arch(S, ['pmel', 'piano'], a, b, 4, depth=8)
for a, b in ((16, 24), (40, 48), (56, 64)):
    F.arch(S, ['pmel', 'vibes', 'piano'], a, b, 4, depth=7)
F.hairpin(S, ['drums', 'bass', 'piano', 'pmel'], 12, 16, -4, 6)
F.hairpin(S, ['drums', 'bass', 'piano', 'pmel'], 36, 40, -2, 7)
for k in ('tpt', 'tbn'):                # brass cap after phrasing: the top layer blasts
    S.parts[k]['notes'] = [(t, d, x, min(v, 92)) for t, d, x, v in S.parts[k]['notes']]
from songs.cat_tower_404._fairy import ring  # noqa: E402
ring(S, ['vibes'], 2.0)
S.parts['vibes']['notes'] = [(t, d, x, min(v, 50)) for t, d, x, v in S.parts['vibes']['notes']]
let_ring(S, N - 1, 7.0)
F.finish(S)

# ================================================================== the player's part (written with the song)
# J = hit (the kick role: beats 1 and 3, the hook's extra notes), F = jump (ALWAYS the 2 & 4 backbeat rimshot in this
# song: the first level teaches "jump on the clap"). A jump needs a whole beat of air, so after an F the next note
# is a beat later at the earliest. Phrases A A A' B; the chorus adds the horns' answers (bars 4 and 8).
GROOVE = ['J.F.J.F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F.J.JJ']
VERSE_P = ['J.F.J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.JJ', 'J.F.J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.JJ']
PRE_P = ['J.F.J.F.', 'J.F.J.F.', 'J.F.J.F.', 'JJJJ..F.']
CHORUS_P = ['J.F.J.F.', 'J.F.J.F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F.J.F.', 'J.F.J.F.', 'J.F.J.F.', 'J.F.JJJJ']
# hard: eighths around the backbeat, sixteenth pickups (about 1.7x normal in the main sections)
VERSE_H = ['J.J.F...J...F...', 'J.J.F...J...F...', 'J.J.F...J.J.F...', 'J.J.F...J.JJJ.J.']
PRE_H = ['J.J.F...J.J.F...', 'J.J.F...J.J.F...', 'J.JJF...J.JJF...', 'JJJJJJJJ....F...']
CHORUS_H = ['J.JJF...J.JJF...', 'J.J.F...JJJ.F...', 'J.JJF...J.JJF...', 'J.J.F...J.J.J.J.',
            'J.JJF...J.JJF...', 'J.J.F...JJJ.F...', 'J.J.F...J.J.F...', 'J.J.F...JJJJJJJJ']
PART, HARD = {}, {}


def _put(d, b0, pats):
    for i, p in enumerate(pats):
        d[b0 + i] = p


_put(PART, 0, ['J.......', 'J...J...', 'J...J...', 'J...J.F.'])
for b0 in (4, 28):
    _put(PART, b0, VERSE_P); _put(HARD, b0, VERSE_H + VERSE_H)
for b0 in (12, 36):
    _put(PART, b0, PRE_P); _put(HARD, b0, PRE_H)
for b0 in (16, 40, 56):
    _put(PART, b0, CHORUS_P); _put(HARD, b0, CHORUS_H)
_put(PART, 24, GROOVE); _put(HARD, 24, VERSE_H)
_put(PART, 48, ['J.......', 'J.......', 'J.......', 'J.F.J.F.']); _put(HARD, 48, ['J...F...J...F...'] * 4)
_put(PART, 52, ['J.F.....', 'J.F.....', 'J.F.....', 'J.F.J.F.']); _put(HARD, 52, ['J.J.F...J.J.F...'] * 4)
_put(PART, 64, CHORUS_P[4:]); _put(HARD, 64, CHORUS_H[4:])
_put(PART, 68, ['J..J..F.', 'J.......'])
# (旧写法：上面的 PART / HARD 已被下面 2026-11-30 的版本取代)
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通 = 正拍骨架 + 每个副歌乐句 1 个切分（只放在歌里真有重音的格）：每小节约 3 下、八分连着最多 3 下、每个乐句末尾留空拍。
# 困难 = 歌里手写的困难型按规则整形（每小节上限、八分连着 ≤ 3、不贴十六分、句尾第 4 拍留空），每个小节都写明（PLAYER_HARD_FULL：不再由机器补点）。
NEW_PLAYER = {
    'intro': ['J.......', 'J.......', 'J...J...', 'J...J...'],
    'verse': ['J...J...', 'J...J.F.', 'J...J...', 'J.F.J.F.', 'J...J...', 'J...J.F.', 'J...J...', 'J.F.J.F.'],
    'pre': ['J.F.J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus': ['J.F.J...', 'J..JJ.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J..JJ.F.', 'J.F.J...', 'J.F.J.F.'],
    'inter': ['J...J...', 'J...J.F.', 'J...J...', 'J.F.J...'],
    'verse2': ['J...J...', 'J...J.F.', 'J...J...', 'J.F.J.F.', 'J...J...', 'J...J.F.', 'J...J...', 'J.F.J.F.'],
    'pre2': ['J.F.J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus2': ['J.F.J...', 'J..JJ.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J..JJ.F.', 'J.F.J...', 'J.F.J.F.'],
    'break': ['J.......', 'J.......', 'J.......', 'J.F.J.F.'],
    'bridge': ['J.F.....', 'J.F.....', 'J.F.....', 'J.F.J.F.'],
    'chorus3': ['J.F.J...', 'J..JJ.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J..JJ.F.', 'J.F.J...', 'J.F.J.F.'],
    'tag': ['J.F.J...', 'J..JJ.F.', 'J.F.J...', 'J.F.J.F.'],
    'hits': ['J..J..F.'],
    'end': ['J.......'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J.......J.......', 'J.J.....J...F...', 'J.......J.J.....', 'J.J.F...J.J.F...', 'J.......J.......', 'J.J.....J...F...', 'J.......J.J.....', 'J.J.F...J.J.F...'],
    'pre': ['J...F...J.J.....', 'J...F...J.J.....', 'J...F...J.J.F...', 'J.J.F...J...F...'],
    'chorus': ['J.J.F...J.J.....', 'J.....J.J...F...', 'J...F...J.J.....', 'J...F...J.J.F...', 'J.J.F...J.J.....', 'J.....J.J...F...', 'J...F...J.J.....', 'J...F...J.J.F...'],
    'inter': ['J.J.....J.......', 'J.......J...F...', 'J.......J.J.....', 'J...F...J.......'],
    'verse2': ['J.......J.......', 'J.J.....J...F...', 'J.......J.J.....', 'J.J.F...J.J.F...', 'J.......J.......', 'J.J.....J...F...', 'J.......J.J.....', 'J.J.F...J.J.F...'],
    'pre2': ['J...F...J.J.....', 'J...F...J.J.....', 'J...F...J.J.F...', 'J.J.F...J...F...'],
    'chorus2': ['J.J.F...J.J.....', 'J.....J.J...F...', 'J...F...J.J.....', 'J...F...J.J.F...', 'J.J.F...J.J.....', 'J.....J.J...F...', 'J...F...J.J.....', 'J...F...J.J.F...'],
    'break': ['J...............', 'J...............', 'J...............', 'J...F...J...F...'],
    'bridge': ['J...F...........', 'J...F...........', 'J...F...........', 'J.J.F...J.J.F...'],
    'chorus3': ['J.J.F...J.J.....', 'J.....J.J...F...', 'J...F...J.J.....', 'J...F...J.J.F...', 'J.J.F...J.J.....', 'J.....J.J...F...', 'J...F...J.J.....', 'J...F...J.J.F...'],
    'tag': ['J.J.F...J.J.....', 'J.....J.J...F...', 'J...F...J.J.....', 'J...F...J.J.F...'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {}
assert sorted(PLAYER) == list(range(N)), 'every bar needs a player pattern'

catch(S, PLAYER)
catch(S, PLAYER_HARD, soft=True)
backbeat(S)
S.parts['snare']['db'] = -1.0           # v3: backbeat()'s +3 dB made the rimshot 81 % of 2-5 kHz, 62 % of the mids (2 / 4 jumped 31 dB,
                                        # the licensed funk 18-22): Motown already stacks claps + tambourine on 2 & 4
