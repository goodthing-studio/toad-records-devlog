"""Monster Band 沉睡雪山 4（番外）「雪地里的合唱」C 版：「Snowfield Choir」 — 84 BPM, E-flat major -> F, 4/4, 57 bars (~2:51).

2026-11-16, written by hand (not the _snow / _town generators; see city2_c). The snow monsters sing in the snowfield at
night - a slow gospel that keeps building:

  * GOSPEL: hand claps on 2 & 4, loud (the whole snowfield claps), tambourine with them; the piano plays gospel
    chords in 8ths with a bass-octave on 1; a real pipe organ (VSCO quiet manual) holds the chords underneath.
  * THE CHOIR is the woodwinds: flute on top, clarinet a third under, bassoon on the bass line - all sustained,
    like voices. The piano's right hand sings the verse alone first.
  * It builds: verse 1 is piano + organ + claps only; drums come in at the chorus; the bridge climbs; the SHOUT
    CHORUS is a whole tone up (F), everything at once; a tag; the final chord held long.
  * No brass, no sax, no GM voices. All CC0 / public domain.

  bars   section   lvl
  0-3    intro      0   piano alone (gospel chords), organ from bar 2
  4-11   verse      1   piano tune, organ, claps on 2 & 4, bass
  12-19  chorus     2   the woodwind choir sings the hook, drums in (sticks, backbeat)
  20-27  verse2     1   piano + flute answering, tambourine
  28-35  chorus2    2
  36-43  bridge     1   climbing: claps on every beat in the last two bars
  44-51  shout      2   key change to F: the hook, everything
  52-55  tag        2   the hook's last line twice, slower in feel (long notes)
  56     end        2   F held, the organ rings

Run:  python3 render.py monster_band/night4_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring, tr, diatonic

F.EP = 'piano'
BPM = 84
VERSE_CH = ['Eb', 'Ab/Eb', 'Eb', 'Bb7', 'Cm7', 'Ab', 'Bb7sus', 'Bb7']
CHORUS_CH = ['Ab', 'Bb', 'Gm7', 'Cm7', 'Fm7', 'Bb7', 'Eb', 'Eb']
SHOUT_CH = ['Bb', 'C', 'Am7', 'Dm7', 'Gm7', 'C7', 'F', 'F']
PLAN = ([('intro', c) for c in ['Eb', 'Ab', 'Eb', 'Bb7']] + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('bridge', c) for c in ['Ab', 'Bb', 'Cm7', 'Cm7', 'Ab', 'Bb', 'C7sus', 'C7']]
        + [('shout', c) for c in SHOUT_CH] + [('tag', c) for c in ['Gm7', 'C7', 'F', 'F']] + [('end', 'F')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'bridge': 1, 'shout': 2, 'tag': 2, 'end': 2}
LEAD = {'verse': 'pmel', 'verse2': 'pmel', 'chorus': 'flute', 'chorus2': 'flute', 'shout': 'flute', 'tag': 'flute',
        'bridge': 'flute'}
N = len(PLAN)
assert N == 57, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
EB = (3, 5, 7, 8, 10, 0, 2)
FMAJ = (5, 7, 9, 10, 0, 2, 4)

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night4-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Snowfield Choir')
P = Pen(S, 12116)
F.add_band(S, P)
S.dyn[0] = -2.0
S.part('pmel', I.grand_piano(), db=-7, pan=-0.06, verb=0.32, hp=110, peq=[(800, -2, 0.9)])
S.part('organ', I.organ_quiet(), db=-13, pan=0.1, verb=0.4, hp=90, peq=[(1000, -3, 0.8)])
S.part('bass', I.upright_bass(), db=0, pan=0, verb=0.06, hp=35)
S.part('bsn', I.orch('bassoon', 'sus'), db=-9, pan=0.15, verb=0.3, hp=50)
S.part('clap', I.vcsl_perc(), db=-14, pan=-0.15, verb=0.22)
P.feel.update(pmel='pluck', organ='lead', bsn='lead', clap='tight')
n = P.n

# ------------------------------------------------------------------ melodies (E-flat; the shout chorus in F)
HOOK = ['C5:1 Eb5:1 Ab5:2',                    # Ab    "we sing" - long notes, like voices
        'F5:1 D5:1 Bb4:2',                     # Bb
        'D5:1.5 Eb5:.5 F5:1 G5:1',             # Gm7
        'G5:3 -:1',                            # Cm7
        'Ab5:1 G5:1 F5:1 Eb5:1',               # Fm7
        'D5:1 F5:1 Bb5:2',                     # Bb7
        'G5:1.5 F5:.5 Eb5:2',                  # Eb
        '-:2 Bb4:.5 C5:.5 Eb5:1']              # Eb  pickup
VERSE = ['G4:1 Bb4:1 Eb5:2', 'Eb5:1 C5:.5 Ab4:.5 Eb4:2', 'G4:1 Bb4:.5 Eb5:.5 G5:2', 'F5:2 D5:2',
         'Eb5:1 G5:1 C5:2', 'C5:1 Eb5:.5 C5:.5 Ab4:2', 'Bb4:1 Eb5:1 F5:2', 'D5:2 -:2']
V2_ANS = {1: '-:2 C6:.5 Ab5:.5 Eb5:1', 3: '-:2 F5:.5 Ab5:.5 D6:1', 5: '-:2 Eb6:.5 C6:.5 Ab5:1', 7: '-:2 Bb5:.5 C6:.5 D6:1'}
BRIDGE = ['C5:2 Eb5:2', 'D5:2 F5:2', 'Eb5:2 G5:2', 'G5:2 Bb5:2', 'Ab5:2 C6:2', 'Bb5:2 D6:2', 'C6:2 Bb5:2', 'E5:1 G5:1 Bb5:1 C6:1']
check_bars(HOOK + VERSE + list(V2_ANS.values()) + BRIDGE)


def gospel_piano(b, sym, v=0):
    """Gospel 8ths: bass octave on 1, the chord on every 8th, accents on 2 and 4."""
    r = root(sym, lo=36)
    P.raw('piano', [(0, 1.0, r, clip(70 + v)), (0, 1.0, r + 12, clip(62 + v))], b)
    for j in range(8):
        keys(P, b, sym, j * .5, .45, (66 if j in (2, 6) else 56 if j % 2 == 0 else 44) + v, lo=55, part='piano')


def organ(b, sym, v=0):
    P.raw('organ', [(0, 3.9, x, clip(56 + v)) for x in voice(sym, 55)], b)


def claps(b, v=0, every=False):
    beats = (0, 1, 2, 3) if every else (1, 3)
    P.raw('clap', [(k, .5, 'clap', clip((86 if k in (1, 3) else 70) + v + P.r.randint(-3, 3))) for k in beats], b)


def tamb(b, v=0):
    P.raw('perc', [(k, .5, 'tamb', clip((74 if k in (1, 3) else 52) + v)) for k in range(4)], b)


def kit(b, pos=0, v=0, crash=0, fill=False):
    ev = [(0, .5, 'kick', clip(100 + v)), (2, .5, 'kick', clip(90 + v)), (1, .5, 'snare', clip(96 + v)), (3, .5, 'snare', clip(100 + v))]
    ev += [(j * .5, .25, 'hh', clip((62 if j % 2 == 0 else 36) + v + P.r.randint(-3, 3))) for j in range(8) if not (fill and j >= 6)]
    if pos == 3 and not fill:
        ev.append((3.5, .5, 'kick', clip(70 + v)))
    if fill:
        ev += [(3, .25, 'snare', clip(84 + v)), (3.25, .25, 'snare', clip(70 + v)), (3.5, .25, 'tom_hi', clip(88 + v)), (3.75, .25, 'tom_lo', clip(96 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def bass(b, sym, v=0, walk=False):
    r = root(sym, lo=31)
    if walk:
        P.raw('bass', [(0, .9, r, clip(90 + v)), (1, .9, r + 7, clip(72 + v)), (2, .9, r + 12, clip(82 + v)), (3, .9, r + 7, clip(70 + v))], b)
    else:
        P.raw('bass', [(0, 1.8, r, clip(84 + v)), (2, 1.8, r + 7, clip(72 + v))], b)


def choir(b, mel, scale, v=0):
    """The woodwind choir: flute on the tune, clarinet a third under, bassoon on the chord's root."""
    wind(P, 'flute', mel, b, clip(80 + v))
    wind(P, 'clar', diatonic(P, mel, -2, scale), b, clip(68 + v))
    P.raw('bsn', [(0, 3.6, root(CH[b], lo=40), clip(60 + v))], b)


# ================================================================== the song
for i in range(4):                       # intro: piano alone, organ from bar 2
    gospel_piano(i, CH[i], v=4 + i * 2)      # v2: the piano-alone intro was 9.8 dB under the verse
    organ(i, CH[i], -10 + i * 2)
P.add('pmel', '-:2 Bb4:.5 C5:.5 Eb5:1', 3, vel=60)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        gospel_piano(b, CH[b], v - 4)
        organ(b, CH[b], v - 4)
        claps(b, v - 4)
        bass(b, CH[b], v - 2)
        P.add('pmel', VERSE[i], b, vel=clip(70 + v))
        if answers:
            tamb(b, v - 8)
            if i in answers:
                wind(P, 'flute', answers[i], b, clip(62 + v))


def chorus(b0, ch, scale, semis=0, v=0):
    for i in range(8):
        b = b0 + i
        kit(b, i % 4, v=v, crash=(100 + v) if i in (0, 4) else 0, fill=i == 7)
        gospel_piano(b, ch[i], v)
        organ(b, ch[i], v)
        claps(b, v)
        tamb(b, v - 4)
        bass(b, ch[i], v + 2, walk=True)
        choir(b, tr(P, HOOK[i], semis), scale, v)


verse(4)
chorus(12, CHORUS_CH, EB)
verse(20, V2_ANS, v=2)
chorus(28, CHORUS_CH, EB, v=3)
for i in range(8):                       # bridge: climbing
    b = 36 + i
    kit(b, i % 4, v=-8 + i * 2, fill=i == 7)
    gospel_piano(b, CH[b], -4 + i * 2)
    organ(b, CH[b], -4 + i)
    claps(b, -4 + i * 2, every=i >= 6)
    bass(b, CH[b], -2 + i, walk=i >= 4)
    choir(b, BRIDGE[i], EB if i < 6 else FMAJ, -10 + i * 3)
chorus(44, SHOUT_CH, FMAJ, semis=2, v=8)
TAG = ['F5:2 A5:2', 'G5:2 E5:2', 'A5:4', 'F5:4']
for i in range(4):                       # tag
    b = 52 + i
    kit(b, i, v=6 - i * 3, crash=104 if i == 0 else 0)
    gospel_piano(b, CH[b], 4 - i * 2)
    organ(b, CH[b], 4)
    claps(b, 4 - i * 3)
    bass(b, CH[b], 4)
    choir(b, TAG[i], FMAJ, 6 - i * 2)
# end: F held, the organ rings
P.raw('drums', [(0, .5, 'kick', 104), (0, 1, 'crash', 100)], 56)
P.raw('bass', [(0, 4, root('F', lo=29), 80)], 56)
keys(P, 56, 'F', 0, 4, 80, lo=53, top=True, part='piano', roll=.04)
organ(56, 'F', 6)
wind(P, 'flute', 'A5:4', 56, 82)
wind(P, 'clar', 'F5:4', 56, 70)
P.raw('bsn', [(0, 4, root('F', lo=40), 64)], 56)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['pmel', 'piano'], 4, 12, 4, depth=8)
F.arch(S, ['pmel', 'flute', 'flute_s'], 20, 28, 4, depth=8)
for a, b in ((12, 20), (28, 36), (44, 52)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'piano'], a, b, 4, depth=6)
let_ring(S, N - 1, 7.0)
S.parts['bass']['notes'] = [(t, d, x, min(v, 96)) for t, d, x, v in S.parts['bass']['notes']]
F.finish(S)
