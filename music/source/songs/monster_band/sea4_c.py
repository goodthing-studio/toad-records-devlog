"""Monster Band 泡泡海底 4（番外）「狂欢节的暗号」C 版：「Carnival Cipher」 — 100 BPM, E minor, 4/4, 69 bars (~2:52).

2026-11-16, written by hand (not the _sea / _town generators; see city2_c). A secret carnival under the sea - samba:

  * THE BATUCADA: surdo (big drum) open and loud on 2 and 4, muted on 1 and 3; the caixa (snare) in 16ths with its
    accents on the beats; tamborim, agogo bells (high-low), ganza shaker; the whistle calls each new section.
  * THE CIPHER: a three-note password motif ("dit-dit-DAA", E-E-B) on vibes, heard first alone, then hidden inside
    the hook. Verse: clarinet; chorus: flute + clarinet; two drum breaks where only the batucada and the whistle play.
  * An electric bass on the surdo (the sea's other songs have the double bass).
  * No brass, no sax. All CC0 / public domain.

  bars   section     lvl
  0-3    intro        0   the password (vibes) + agogo, surdo from bar 2
  4-11   verse        1   clarinet, batucada light
  12-19  chorus       2   flute + clarinet hook, full batucada
  20-27  batucada     2   the drummers alone, whistle calls, the cipher on vibes
  28-35  verse2       1   + flute answers
  36-43  chorus2      2
  44-47  whisper      0   only the password: agogo, vibes, surdo soft
  48-55  chorus3      2
  56-63  batucada2    2   the drummers + the hook on top
  64-67  tag          2   the cipher three times, the last one held
  68     end          2   Em held, one surdo hit

Run:  python3 render.py monster_band/sea4_c
"""
import glob, os
from engine import Song, Kit, Sampler, one_shots, LIBS
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._sea import latin_kit
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 100
VERSE_CH = ['Em', 'Am', 'B7', 'Em', 'C', 'Am', 'B7', 'Em']
CHORUS_CH = ['Am', 'D', 'G', 'C', 'Am', 'B7', 'Em', 'Em']
PLAN = ([('intro', c) for c in ['Em', 'Em', 'Am', 'B7']] + [('verse', c) for c in VERSE_CH] + [('chorus', c) for c in CHORUS_CH]
        + [('batucada', c) for c in VERSE_CH] + [('verse2', c) for c in VERSE_CH] + [('chorus2', c) for c in CHORUS_CH]
        + [('whisper', c) for c in ['Em', 'Am', 'Em', 'B7']] + [('chorus3', c) for c in CHORUS_CH]
        + [('batucada2', c) for c in CHORUS_CH] + [('tag', c) for c in ['Am', 'B7', 'Em', 'Em']] + [('end', 'Em')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'batucada': 2, 'verse2': 1, 'chorus2': 2, 'whisper': 0, 'chorus3': 2,
         'batucada2': 2, 'tag': 2, 'end': 2}
LEAD = {'verse': 'clar', 'verse2': 'clar', 'chorus': 'flute', 'chorus2': 'flute', 'chorus3': 'flute', 'batucada2': 'flute',
        'batucada': None, 'tag': 'vibes', 'whisper': 'vibes'}
N = len(PLAN)
assert N == 69, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea4-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Carnival Cipher')
P = Pen(S, 16116)
F.add_band(S, P)
S.dyn[0] = -1.0


def whistle():
    fs = sorted(glob.glob(os.path.join(LIBS, 'virtuosity-drums/Samples/perc/mid/whistle/*.wav')))
    short = [(os.path.relpath(f, LIBS), 'a', i) for i, f in enumerate(fs) if 'Short' in f]
    long_ = [(os.path.relpath(f, LIBS), 'a', i) for i, f in enumerate(fs) if 'Long' in f]
    return Kit({'apito': (Sampler(one_shots(short), ring=0.6, vel_curve=1.0), 0),
                'apito_long': (Sampler(one_shots(long_), ring=1.5, vel_curve=1.0), 0)})


S.part('surdo', I.taiko_kit(), db=-3, pan=0, verb=0.12, hp=35)
S.part('lat', latin_kit(), db=-12, pan=0.28, verb=0.12)
S.part('apito', whistle(), db=-20, pan=0.15, verb=0.2)
S.parts['vibes']['db'] = -7
P.feel.update(surdo='tight', lat='tight', apito='tight')
n = P.n

CIPHER = 'E5:.25 E5:.25 -:.5 B5:1 -:2'
HOOK = ['A5:.5 C6:.5 -:.5 E6:.5 D6:1 C6:1', 'F#5:.5 A5:.5 -:.5 D6:.5 C6:1 A5:1', 'G5:.5 B5:.5 -:.5 D6:.5 B5:1 G5:1', 'E5:2 G5:2',
        'A5:.5 C6:.5 -:.5 E6:.5 F6:1 E6:1', 'D#6:.5 F#5:.5 -:.5 A5:.5 B5:2', 'G5:.5 F#5:.5 E5:1 B4:2', 'E5:.25 E5:.25 -:.5 B5:3']
VERSE = ['B4:1.5 C5:.5 B4:1 G4:1', 'A4:1.5 B4:.5 C5:2', 'D#5:1 F#5:1 A5:1 F#5:1', 'E5:3 -:1',
         'G5:1.5 F#5:.5 E5:1 C5:1', 'C5:1.5 B4:.5 A4:2', 'B4:.5 C5:.5 D#5:.5 F#5:.5 A5:2', 'G5:2 E5:2']
V2_ANS = {1: '-:2 E6:.5 C6:.5 A5:1', 3: '-:2 E5:.25 E5:.25 -:.5 B5:1', 5: '-:2 C6:.5 A5:.5 E5:1', 7: '-:2 B5:.5 G5:.5 E5:1'}
check_bars([CIPHER] + HOOK + VERSE + list(V2_ANS.values()))


def batucada(b, pos=0, v=0, light=False, crash=0, fill=False):
    r = P.r
    # surdo: muted on 1 and 3, open and loud on 2 and 4 (the samba's heartbeat)
    P.raw('surdo', [(0, .5, 'dok', clip(86 + v)), (1, 1, 'don', clip(102 + v)), (2, .5, 'dok', clip(62 + v)), (3, 1, 'don', clip(96 + v))], b)   # v2: beat 1 firmer
    ev = []
    if not light:                        # caixa: 16ths, the accent on the beat
        ev += [(j * .25, .25, 'snare', clip((76 if j % 4 == 0 else 34 + r.randint(0, 8)) + v)) for j in range(16) if not (fill and j >= 12)]
    else:
        ev += [(1, .5, 'side', clip(80 + v)), (3, .5, 'side', clip(84 + v))]
    ev += [(0, .5, 'kick', clip(108 + v)), (2, .5, 'kick', clip(80 + v))]
    if fill:
        ev += [(3 + j * .25, .25, 'snare', clip(70 + j * 10 + v)) for j in range(4)]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)
    lat = [(k, .25, 'agogo_hi' if k % 2 == 0 else 'agogo_lo', clip((66 if k % 2 == 0 else 56) + v)) for k in range(4)]
    lat += [(t, .25, 'clave', clip(50 + v)) for t in ((.5, 1.25, 2.5, 3.25) if not light else ())]       # tamborim
    lat += [(j * .25, .25, 'shk_d' if j % 2 == 0 else 'shk_u', clip((50 if j % 4 == 0 else 26) + v)) for j in range(16)]
    P.raw('lat', lat, b)


def whistle_call(b, v=0):
    P.raw('apito', [(0, .25, 'apito', clip(70 + v)), (.5, .25, 'apito', clip(64 + v)), (1, 1, 'apito_long', clip(72 + v))], b)


def bass(b, sym, v=0):
    r = root(sym)
    P.raw('bass', [(0, .9, r, clip(102 + v)), (1, .9, r + 7, clip(90 + v)), (2, .45, r, clip(80 + v)), (3, .9, r + 12, clip(94 + v))], b)


def comp(b, sym, v=0):                   # piano samba comping: the '&'s pushed, short
    for t in (.5, 1.5, 2.25, 3.0, 3.5):
        keys(P, b, sym, t, .25, (60 if t in (.5, 2.25) else 50) + v, lo=57, part='piano')


# ================================================================== the song
for i in range(4):                       # intro: the password
    b = i
    P.add('vibes', CIPHER, b, vel=50)
    P.raw('lat', [(k, .25, 'agogo_hi' if k % 2 == 0 else 'agogo_lo', 58 + i * 3) for k in range(4)], b)
    if i >= 2:
        P.raw('surdo', [(1, 1, 'don', 84 + i * 4), (3, 1, 'don', 80 + i * 4)], b)
whistle_call(3, -4)


def verse(b0, answers=None, v=0):
    for i in range(8):
        b = b0 + i
        batucada(b, i % 4, v=v - 6, light=True, fill=i == 7)
        bass(b, CH[b], v - 2)
        comp(b, CH[b], v - 4)
        wind(P, 'clar', VERSE[i], b, clip(68 + v))
        if answers and i in answers:
            wind(P, 'flute', answers[i], b, clip(62 + v))


def chorus(b0, v=0, drummers=False):
    for i in range(8):
        b = b0 + i
        batucada(b, i % 4, v=v + (6 if drummers else 0), crash=(100 + v) if i in (0, 4) else 0, fill=i == 7)
        bass(b, CH[b], v + 2)
        comp(b, CH[b], v)
        wind(P, 'flute', HOOK[i], b, clip(82 + v), octave=-1)
        wind(P, 'clar', HOOK[i], b, clip(68 + v), octave=-1)
        P.add('vibes', HOOK[i], b, vel=44)
        if drummers and i in (0, 4):
            whistle_call(b, v - 4)


verse(4)
chorus(12)
for i in range(8):                       # the drummers alone
    b = 20 + i
    batucada(b, i % 4, v=4, crash=104 if i == 0 else 0, fill=i == 7)
    bass(b, CH[b], 0)
    if i in (0, 4):
        whistle_call(b)
    if i % 2 == 1:
        P.add('vibes', CIPHER, b, vel=50)
verse(28, V2_ANS, v=2)
chorus(36, v=3)
for i in range(4):                       # whisper: only the password
    b = 44 + i
    P.add('vibes', CIPHER, b, vel=50)
    P.raw('lat', [(k, .25, 'agogo_hi' if k % 2 == 0 else 'agogo_lo', 56) for k in range(4)], b)
    P.raw('surdo', [(1, 1, 'don', 78), (3, 1, 'don', 74)], b)
    keys(P, b, CH[b], 0, 3.8, 50, part='piano', roll=.03)
whistle_call(47, -2)
chorus(48, v=6)
chorus(56, v=6, drummers=True)
for i in range(4):                       # tag: the cipher three times, the last one held
    b = 64 + i
    batucada(b, i % 4, v=6 - i * 2, crash=106 if i == 0 else 0)
    bass(b, CH[b], 4)
    comp(b, CH[b], 4)
    P.add('vibes', CIPHER if i < 3 else 'E5:.25 E5:.25 -:.5 B5:3', b, vel=50)
    wind(P, 'flute', CIPHER if i < 3 else 'E5:.25 E5:.25 -:.5 B5:3', b, 86, octave=-1)
    wind(P, 'clar', CIPHER if i < 3 else 'E5:.25 E5:.25 -:.5 B5:3', b, 72, octave=-1)
# end: Em held, one surdo hit
P.raw('surdo', [(0, 2, 'don', 112)], 68)
P.raw('drums', [(0, 1, 'crash', 104)], 68)
P.raw('bass', [(0, 4, root('Em'), 96)], 68)
keys(P, 68, 'Em', 0, 4, 76, lo=55, top=True, part='piano', roll=.03)
wind(P, 'flute', 'B5:4', 68, 80, octave=-1)
wind(P, 'clar', 'E5:4', 68, 68, octave=-1)
whistle_call(68, 2)

F.arch(S, ['clar', 'clar_s', 'piano'], 4, 12, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'flute', 'flute_s'], 28, 36, 4, depth=8)
for a, b in ((12, 20), (36, 44), (48, 56), (56, 64)):
    F.arch(S, ['flute', 'flute_s', 'clar', 'clar_s', 'piano'], a, b, 4, depth=7)
pedal_vibes(S)
let_ring(S, N - 1, 7.0, skip=('drums', 'perc', 'clap', 'lat', 'surdo', 'apito'))
F.finish(S)
