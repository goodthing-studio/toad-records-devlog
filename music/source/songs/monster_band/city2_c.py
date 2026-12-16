"""Monster Band 玩具小镇 2「傍晚的屋顶」C 版：「屋顶黄昏」 — 108 BPM, G major, 4/4, 73 bars (~2:47).

2026-11-16, written by hand (NOT the _town Band generator; city2_a and city2_b both are). The user on A: "和第 1 关
的歌差不多，这首歌本身很散". A was the _town template (same form as city 1, same chords one key up, generated drums /
bass / keys) with alto sax and trumpets (my rule since 11-09: no brass, no sax). C is a song first:

  * ONE HOOK, heard in the first 10 seconds (vibes, intro) and sung by flute + marimba in every chorus.
    Its rhythm cell "da-da · da-da-da · da" (8ths with a rest on the '&' of 1 and on 3) is also the verse melody's
    cell and the interlude guitar riff: the whole song speaks one rhythmic idea.
  * ONE GROOVE that is the song's signature: kick on 1, 3 and the '&' of 3 ("咚 · 咚咚"), snare + clap on 2 and 4,
    the bass locked to the kick note for note. Changes are by phrase position only (pickup on bar 4, fill on bar 8).
  * Pop form with a real lift: chorus on IV-V-iii-vi ("4536"), a bridge that builds, the last chorus a whole
    step up (G -> A).
  * No brass, no sax, no bowed low strings. Flute / clarinet / marimba / vibes / piano / guitars / electric bass /
    Virtuosity kit (sticks) / VCSL tambourine, shaker, claps. All CC0 / public domain (no credits).

  bars   section    lvl  what happens
  0-3    intro       0   vibes play the hook (bars 1-4) over soft piano; hat foot; kick from bar 2; snare pickup
  4-7    groove      1   THE groove + bass, guitar riff in the hook's rhythm, tambourine on 2 & 4
  8-15   verse       1   clarinet melody (call), marimba answers; light groove (cross-stick 2 & 4)
  16-23  chorus      2   flute + marimba hook, full groove, claps, tambourine 8ths, piano push on the '&' of 2
  24-27  inter       1   groove, guitar riff again (a breath between the two halves)
  28-35  verse2      1   clarinet, varied; flute answers; shaker
  36-43  chorus2     2   hook + clarinet an octave under from bar 40
  44-51  solo        1   v2: the clean guitar plays the hook's cell over the verse chords (the song was 2:29)
  52-55  bridge      0   new chords, vibes melody, kick on 1, claps 2 & 4, long bass
  56-59  build       1   flute takes the bridge line, kick 1 & 3, snare 8ths -> 16ths, bass 8ths
  60-67  chorus3     2   KEY CHANGE to A: hook + clarinet + marimba, the biggest
  68-71  tag         2   the hook's last three bars once more, then three band hits
  72     end         2   A6, flute holds the tonic

Run:  python3 render.py monster_band/city2_c
"""
from engine import Song
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import let_ring

F.EP = 'piano'                      # no Wurlitzer (CC-BY): the 'ep' part stays empty, the piano does the keys
BPM = 108
PLAN = ([('intro', 'Cmaj7'), ('intro', 'D'), ('intro', 'Bm7'), ('intro', 'Em7')]
        + [('groove', c) for c in ['G', 'Em7', 'Am7', 'D7']]
        + [('verse', c) for c in ['G', 'Em7', 'Am7', 'D7', 'G', 'Em7', 'Am7', 'D7sus']]
        + [('chorus', c) for c in ['Cmaj7', 'D', 'Bm7', 'Em7', 'Am7', 'D', 'G', 'G']]
        + [('inter', c) for c in ['G', 'Em7', 'Am7', 'D7']]
        + [('verse2', c) for c in ['G', 'Em7', 'Am7', 'D7', 'G', 'Em7', 'Am7', 'D7sus']]
        + [('chorus2', c) for c in ['Cmaj7', 'D', 'Bm7', 'Em7', 'Am7', 'D', 'G', 'G']]
        + [('solo', c) for c in ['G', 'Em7', 'Am7', 'D7', 'G', 'Em7', 'Am7', 'D7sus']]
        + [('bridge', c) for c in ['Em7', 'Bm7', 'Cmaj7', 'G/B']]
        + [('build', c) for c in ['Am7', 'Bm7', 'Cmaj7', 'E7sus']]
        + [('chorus3', c) for c in ['Dmaj7', 'E', 'C#m7', 'F#m7', 'Bm7', 'E', 'A', 'A']]
        + [('tag', c) for c in ['Bm7', 'E', 'A', 'A']]
        + [('end', 'A6')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'chorus2': 2, 'solo': 1, 'bridge': 0,
         'build': 1, 'chorus3': 2, 'tag': 2, 'end': 2}
N = len(PLAN)
assert N == 73, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5       # the game's songs sit at -16 ... -18
S = Song('city2-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Rooftop Dusk')  # v2: tail 4 s faded the last chord's room away
P = Pen(S, 2116)
F.add_band(S, P)
S.part('clap', F.I.vcsl_perc(), db=-19, pan=-0.2, verb=0.16)   # own part: claps must not set the tambourine's level
S.dyn[0] = -3.0                     # v1 measured the quiet bars 9.5 dB under the verse (target 5-7)
S.parts['gtr']['db'] = -18          # v1: the muted guitar on the '&'s was 30 % of the 2-5 kHz band (harsh 12.5, town songs 8-10)
S.parts['vibes']['db'] = -6         # vibes stay under velocity 50 (soft-mallet top layer clicks), the level comes from the fader
P.feel['clap'] = 'tight'
n = P.n

# ------------------------------------------------------------------ the hook (chorus bars 1-8, key of G)
HOOK = ['E5:.5 G5:.5 -:.5 G5:.5 E5:.5 D5:.5 -:.5 B4:.5',     # Cmaj7   da-da · da-da-da · da
        'D5:1 A4:.5 B4:.5 -:2',                               # D       (the marimba answers in the gap)
        'D5:.5 F#5:.5 -:.5 F#5:.5 D5:.5 B4:.5 -:.5 A4:.5',   # Bm7     same cell, a third lower
        'B4:1.5 G4:.5 E5:2',                                  # Em7
        'E5:.5 G5:.5 -:.5 G5:.5 E5:.5 D5:.5 -:.5 C5:.5',     # Am7     the cell again
        'D5:.5 E5:.5 F#5:1 A5:1 F#5:1',                       # D       the climb: the song's high point
        'G5:2 D5:.5 B4:.5 G4:1',                              # G       home
        '-:2 D5:.5 E5:.5 G5:.5 A5:.5']                        # G       pickup into what comes next
HOOK_ANSWER = '-:2 F#5:.5 E5:.5 D5:.5 A4:.5'                  # marimba / clarinet in the hook's bar-2 gap
# the verse speaks the hook's cell, lower and calmer (clarinet)
VMEL = ['B4:.5 D5:.5 -:.5 B4:.5 A4:1 G4:1', 'E4:1.5 G4:.5 -:2', 'C5:.5 E5:.5 -:.5 C5:.5 B4:1 A4:1', 'F#4:1.5 A4:.5 -:2',
        'B4:.5 D5:.5 -:.5 B4:.5 A4:1 G4:.5 A4:.5', 'B4:1 G4:.5 E4:.5 -:2', 'A4:.5 C5:.5 E5:.5 D5:.5 C5:1 A4:1', 'D5:3 -:1']
VMEL2 = ['B4:.5 D5:.5 -:.5 B4:.5 A4:.5 G4:.5 A4:1', 'E4:1.5 G4:.5 -:2', 'C5:.5 E5:.5 -:.5 C5:.5 B4:.5 A4:.5 B4:1',
         'F#4:1.5 A4:.5 -:2', 'B4:.5 D5:.5 -:.5 D5:.5 E5:1 D5:1', 'B4:1 G4:.5 E4:.5 -:2',
         'A4:.5 C5:.5 E5:.5 G5:.5 F#5:1 E5:.5 D5:.5', 'D5:2 -:2']
# the guitar solo (bars 44-51, v2 2026-11-16: the song was 2:29, I wanted 2-3 minutes that sound complete):
# the hook's cell again, now the guitar's, climbing over the verse chords
SOLO = ['B4:.5 D5:.5 -:.5 G5:.5 F#5:.5 G5:.5 -:.5 D5:.5', 'E5:1.5 D5:.5 B4:1 G4:1', 'C5:.5 E5:.5 -:.5 A5:.5 G5:.5 A5:.5 -:.5 E5:.5',
        'F#5:1.5 E5:.5 D5:1 C5:1', 'D5:.5 G5:.5 -:.5 B5:.5 A5:.5 G5:.5 -:.5 D5:.5', 'E5:.5 G5:.5 B5:1 A5:.5 G5:.5 E5:1',
        'A5:.5 G5:.5 E5:.5 C5:.5 D5:1 E5:1', 'D5:2 -:2']
VANS = {1: '-:2 G5:.5 E5:.5 D5:.5 B4:.5', 3: '-:2 F#5:.5 E5:.5 D5:.5 C5:.5', 5: '-:2 G5:.5 E5:.5 D5:.5 B4:.5',
        7: '-:2 G5:.5 E5:.5 D5:.5 A4:.5'}
RIFF = {'G': 'G4:.5 B4:.5 -:.5 D5:.5 -:2', 'Em7': 'E4:.5 G4:.5 -:.5 B4:.5 -:2', 'Am7': 'A4:.5 C5:.5 -:.5 E5:.5 -:2',
        'D7': 'F#4:.5 A4:.5 -:.5 C5:.5 -:2'}                  # the hook's cell on the guitar
BRIDGE = ['B4:2 E5:2', 'D5:2 F#5:1 D5:1', 'E5:3 G5:1', 'D5:4', 'C5:2 E5:1 A5:1', 'F#5:2 D5:2', 'G5:2 E5:2', 'E5:1 A5:1 B5:2']
for mel in SOLO + HOOK + VMEL + VMEL2 + list(VANS.values()) + list(RIFF.values()) + BRIDGE + [HOOK_ANSWER]:
    assert abs(sum(float(t.rsplit(':', 1)[1].rstrip('!?*')) for t in mel.split()) - 4) < 1e-9, mel

NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


def tr(mel, semis):
    """Transpose a melody string (the key change)."""
    if not semis:
        return mel
    out = []
    for tok in mel.split():
        name, dur = tok.rsplit(':', 1)
        if name == '-':
            out.append(tok)
            continue
        m = n(name) + semis
        out.append(f'{NAMES[m % 12]}{m // 12 - 1}:{dur}')
    return ' '.join(out)


def clip(v):
    return max(1, min(127, int(round(v))))


# ------------------------------------------------------------------ drums: the groove, written out
def kit(b, kind, pos, v=0, crash=0, fill=False):
    r = P.r
    ev = []

    def hat(s, vel, a='hh'):
        ev.append((s / 4, .25, a, clip(vel + v + r.randint(-3, 3))))

    def kick(s, vel):
        ev.append((s / 4, .5, 'kick', clip(vel + v)))
    if kind == 'main':                  # 咚 · 咚咚 : kick 1, 3, '&' of 3; snare 2 & 4 hard
        kick(0, 112); kick(8, 98); kick(10, 90)
        if pos == 3 and not fill:
            kick(14, 80)                # phrase end: a pickup into the next ONE
        ev += [(1, .5, 'snare', clip(104 + v)), (3, .5, 'snare', clip(108 + v))]
        if pos in (1, 3):
            ev += [(1.75, .25, 'snare', r.randint(16, 26)), (3.75, .25, 'snare', r.randint(12, 22))]
        for j in range(8):
            if fill and j >= 6:
                continue
            if pos == 3 and j == 7 and not fill:
                hat(14, 72, 'hh_open')
            else:
                hat(j * 2, 84 if j == 0 else 74 if j % 2 == 0 else 50)
    elif kind == 'verse':               # same skeleton, lighter: cross-stick on 2 & 4
        kick(0, 100); kick(8, 86)
        if pos % 2 == 1:
            kick(10, 76)
        if pos == 3 and not fill:
            kick(14, 66)
        ev += [(1, .5, 'side', clip(92 + v)), (3, .5, 'side', clip(96 + v))]
        for j in range(8):
            if fill and j >= 6:
                continue
            hat(j * 2, 68 if j % 2 == 0 else 40)
    elif kind == 'bridge':              # kick on 1 only, hat foot on 2 & 4 under the claps
        kick(0, 88 if pos % 2 == 0 else 80)
        ev += [(1, .25, 'hh_foot', clip(60 + v)), (3, .25, 'hh_foot', clip(64 + v))]
    elif kind == 'build':               # kick 1 & 3, snare 8ths (bars 0-1) then 16ths (bars 2-3), growing
        kick(0, 96); kick(8, 88)
        step = .5 if pos < 2 else .25
        k = int(round(4 / step))
        for j in range(k):
            ev.append((j * step, .25, 'snare', clip(38 + pos * 14 + 14 * j / k + v)))
    if fill:                            # bar 8 of a section: snare, tom, tom after the backbeat on 4
        ev += [(3.25, .25, 'snare', clip(74 + v)), (3.5, .25, 'tom_hi', clip(90 + v)), (3.75, .25, 'tom_lo', clip(98 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ------------------------------------------------------------------ bass: locked to the kick
def bass(b, sym, nxt, kind, pos=0, v=0):
    r = root(sym)
    appr = root(nxt) - 1 if nxt else r
    if kind == 'main':
        P.raw('bass', [(0, 1.3, r, clip(104 + v)), (2, .4, r, clip(92 + v)), (2.5, .4, r + 12, clip(86 + v))], b)
        if pos == 3:
            P.raw('bass', [(3, .45, r + 7, clip(82 + v))], b)
        P.raw('ghost', [(3.5, .2, appr, 48)], b)                  # a short muted approach: it must not eat THE ONE
    elif kind == 'verse':
        P.raw('bass', [(0, 1.3, r, clip(86 + v)), (2, .45 if pos % 2 else .9, r, clip(76 + v))], b)
        if pos % 2 == 1:
            P.raw('bass', [(2.5, .4, r + 12, clip(70 + v))], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.6, r, clip(66 + v))], b)
    elif kind == 'eighths':             # the build: the bass pumps 8ths on the root
        P.raw('bass', [(j * .5, .4, r + (12 if j % 2 else 0), clip(70 + pos * 6 + (8 if j % 2 == 0 else 0) + v))
                       for j in range(8)], b)


# ------------------------------------------------------------------ keys and guitars
def comp(b, sym, kind, v=0):
    if kind == 'main':                  # 1 long, '&' of 2 push (the chorus lift), '&' of 3 short
        keys(P, b, sym, 0, .9, 84 + v, lo=57, top=True, part='piano', roll=.008)
        keys(P, b, sym, 1.5, .4, 72 + v, lo=57, part='piano')
        keys(P, b, sym, 2.5, .35, 62 + v, lo=57, part='piano')
        for k in (1, 3):                # guitar chuck on 2 & 4: the backbeat in the middle of the band
            P.raw('gtr_c', [(k + i * .008, .24, x, clip(76 + v + P.r.randint(-3, 3)))
                            for i, x in enumerate(voice(sym, 60)[-3:])], b)
        top2 = voice(sym, 64)[-2:]      # muted guitar on the '&'s, soft
        P.raw('gtr', [(j + .5, .2, x, clip(52 + v + P.r.randint(-5, 5))) for j in range(4) for x in top2], b)
    elif kind == 'verse':
        keys(P, b, sym, 0, 1.8, 64 + v, part='piano', roll=.012)
        keys(P, b, sym, 2, 1.4, 54 + v, part='piano')
        for k in (1, 3):
            P.raw('gtr_c', [(k + i * .008, .24, x, clip(70 + v + P.r.randint(-3, 3)))
                            for i, x in enumerate(voice(sym, 60)[-3:])], b)
    elif kind == 'long':
        keys(P, b, sym, 0, 3.8, 46 + v, part='piano', roll=.03)


def tamb(b, kind, v=0):
    if kind == 'eighths':
        P.raw('perc', [(j * .5, .25, 'tamb', clip((70 if j in (2, 6) else 50 if j % 2 else 42) + v + P.r.randint(-3, 3)))
                       for j in range(8)], b)
    else:
        P.raw('perc', [(1, .5, 'tamb', clip(66 + v)), (3, .5, 'tamb', clip(70 + v))], b)


def clap(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(78 + v + P.r.randint(-3, 3))), (3, .5, 'clap', clip(82 + v + P.r.randint(-3, 3)))], b)


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ================================================================== the song
# intro 0-3: the hook on vibes, piano, hat foot; kick from bar 2; snare pickup into the groove
for i in range(4):
    b = i
    P.add('vibes', HOOK[i], b, vel=44 + i * 2)
    keys(P, b, CH[b], 0, 3.8, 52 + i * 4, part='piano', roll=.03)
    P.raw('drums', [(k, .25, 'hh_foot', 56 + (8 if k == 0 else 0) + i * 3) for k in range(4)], b)
    if i >= 1:
        P.raw('bass', [(0, 3.5, root(CH[b]), 54 + i * 4)], b)
    if i >= 2:
        P.raw('drums', [(0, .5, 'kick', 84 + i * 4)], b)
P.raw('drums', [(2 + j * .25, .25, 'snare', 30 + j * 9) for j in range(8)], 3)

# groove 4-7
for i in range(4):
    b = 4 + i
    kit(b, 'main', i, v=-6, crash=96 if i == 0 else 0)
    bass(b, CH[b], nxt_of(b), 'main', i, v=-6)
    comp(b, CH[b], 'main', v=-10)
    tamb(b, 'backbeat', v=-4)
    P.add('gtr_m', RIFF[CH[b]], b, vel=70)


def verse(b0, mel, answers, ans_part, shaker):
    for i in range(8):
        b = b0 + i
        kit(b, 'verse', i % 4, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'verse', i % 4)
        comp(b, CH[b], 'verse')
        wind(P, 'clar', mel[i], b, 66 if i < 4 else 72)
        if i in answers:
            if ans_part == 'marimba':
                P.add('marimba', answers[i], b, vel=64)
            else:
                wind(P, 'flute', answers[i], b, 62)
        if shaker:
            F.shaker(P, b, v=-8, n=8)
        tamb(b, 'backbeat', v=-10)


def chorus(b0, semis=0, big=0, clar_from=99):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'main', i % 4, v=big, crash=(104 + big) if i in (0, 4) else 0, fill=i == 7)
        bass(b, sym, nxt_of(b), 'main', i % 4, v=big)
        comp(b, sym, 'main', v=big)
        tamb(b, 'eighths', v=big)
        clap(b, v=big)
        h = tr(HOOK[i], semis)
        wind(P, 'flute', h, b, 86 + big)
        P.add('marimba', h, b, vel=72 + big)
        if i >= clar_from:
            wind(P, 'clar', h, b, 76 + big, octave=-1)
        if i == 1:
            P.add('marimba', tr(HOOK_ANSWER, semis), b, vel=66 + big)
            if clar_from < 99:
                wind(P, 'clar', tr(HOOK_ANSWER, semis), b, 70 + big)


verse(8, VMEL, {k: VANS[k] for k in (1, 3, 5)}, 'marimba', shaker=False)
chorus(16)

for i in range(4):                      # inter 24-27
    b = 24 + i
    kit(b, 'main', i, v=-8, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'main', i, v=-8)
    comp(b, CH[b], 'main', v=-12)
    tamb(b, 'backbeat', v=-6)
    P.add('gtr_m', RIFF[CH[b]], b, vel=72)
    P.add('gtr_m', RIFF[CH[b]], b, vel=54, octave=-1)

verse(28, VMEL2, VANS, 'flute', shaker=True)
chorus(36, big=3, clar_from=4)

for i in range(8):                      # solo 44-51: the clean guitar takes the hook's cell for a ride (v2)
    b = 44 + i
    kit(b, 'main', i % 4, v=-3, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 'main', i % 4, v=-3)
    comp(b, CH[b], 'main', v=-8)
    tamb(b, 'backbeat', v=-4)
    P.add('gtr_m', SOLO[i], b, vel=78 + (i // 4) * 4)
    P.add('gtr_m', SOLO[i], b, vel=58 + (i // 4) * 4, octave=-1)
    if i in (1, 5):
        P.add('marimba', '-:2 G5:.5 E5:.5 D5:.5 B4:.5', b, vel=60)

for i in range(8):                      # bridge 52-55 (quiet) and build 56-59
    b = 52 + i
    if i < 4:
        kit(b, 'bridge', i)
        bass(b, CH[b], nxt_of(b), 'long')
        comp(b, CH[b], 'long')
        clap(b, v=-14)
        P.add('vibes', BRIDGE[i], b, vel=46 + i)
    else:
        kit(b, 'build', i - 4)
        bass(b, CH[b], nxt_of(b), 'eighths', i - 4)
        comp(b, CH[b], 'verse', v=-4 + (i - 4) * 4)
        clap(b, v=-10 + (i - 4) * 4)
        wind(P, 'flute', BRIDGE[i], b, 64 + (i - 4) * 7)
        P.add('vibes', BRIDGE[i], b, vel=50, octave=-1)

chorus(60, semis=2, big=6, clar_from=0)

for i in range(3):                      # tag 68-70: the hook's last three bars (in A) once more
    b = 68 + i
    k = 4 + i
    kit(b, 'main', i, v=6, crash=110 if i == 0 else 0)
    bass(b, CH[b], nxt_of(b), 'main', i, v=6)
    comp(b, CH[b], 'main', v=6)
    tamb(b, 'eighths', v=6)
    clap(b, v=6)
    h = tr(HOOK[k], 2)
    wind(P, 'flute', h, b, 94)
    wind(P, 'clar', h, b, 82, octave=-1)
    P.add('marimba', h, b, vel=80)
# bar 71: three band hits (1, the '&' of 2, 4) - the hook's own accents
for beat, vv in ((0, 100), (1.5, 104), (3, 112)):
    P.raw('drums', [(beat, .5, 'kick', min(127, vv + 10)), (beat, .5, 'snare', vv)], 71)
    P.raw('bass', [(beat, .4, root('A'), vv)], 71)
    keys(P, 71, 'A', beat, .35, vv - 10, lo=57, top=True, part='piano')
    P.raw('clap', [(beat, .5, 'clap', vv - 16)], 71)
P.raw('drums', [(3, 1, 'crash', 112)], 71)
wind(P, 'flute', 'A5:.5 -:1 C#6:.5 -:1 E6:.5 -:.5', 71, 92)
# bar 72: the last chord rings
P.raw('drums', [(0, 1, 'crash', 108), (0, .5, 'kick', 112)], 72)
P.raw('bass', [(0, 3.5, root('A'), 100)], 72)
keys(P, 72, 'A6', 0, 3.8, 90, lo=57, top=True, part='piano', roll=.02)
wind(P, 'flute', 'A5:3.5 -:.5', 72, 88)
wind(P, 'clar', 'A4:3.5 -:.5', 72, 78)
P.raw('vibes', [(k * .03, 4, x, 48) for k, x in enumerate([n('E5'), n('F#5'), n('A5'), n('C#6')])], 72)

# ------------------------------------------------------------------ phrasing: what a band does to the written notes
F.arch(S, ['clar', 'clar_s', 'marimba', 'piano'], 8, 16, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'flute', 'flute_s', 'piano'], 28, 36, 4, depth=8)
for a, b in ((16, 24), (36, 44), (60, 68)):
    F.arch(S, ['gtr_m'], 44, 52, 4, depth=8) if a == 16 else None
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'marimba', 'piano', 'gtr'], a, b, 4, depth=7)
F.hairpin(S, ['drums', 'bass', 'piano', 'flute', 'flute_s', 'clap'], 56, 60, -6, 8)     # the build
F.hairpin(S, ['clar', 'clar_s', 'piano', 'drums'], 32, 36, 0, 6)                         # verse 2 leans into chorus 2
from songs.cat_tower_404._fairy import ring
ring(S, ['vibes'], 2.0)
S.parts['vibes']['notes'] = [(t, d, x, min(v, 50)) for t, d, x, v in S.parts['vibes']['notes']]
let_ring(S, N - 1, 7.0)                 # v2: the last chord is held like a real ending, not let go after one bar
F.finish(S)
