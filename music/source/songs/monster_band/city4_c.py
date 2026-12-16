"""Monster Band 玩具小镇 4（番外）「电台里的最后一首歌」C 版 — 94 BPM, B-flat major, 4/4, 65 bars (~2:47).

2026-11-16, written by hand (not the _town generator; see city2_c). Mochi the singer hid in the town's radio
station and recorded the last song before the sound was stolen. Its own identity, different from the other three
town songs:

  * HALF-TIME SOUL: the snare only on beat 3 (cross-stick in the verses), the kick on 1, the '&' of 2 and the '&'
    of 3, 16th hats soft. Laid back, a slow nod - the only town song that breathes like this.
  * THE RADIO: the intro comes out of a small radio (piano and guitar through a narrow band-pass, ~500-2800 Hz,
    'radio_p' / 'radio_g'); on bar 4 the band steps out of the speaker into the room, full range. The outro
    goes back into the radio: the station signs off.
  * The singer is a clean electric guitar with its octave (soft jazz-guitar octaves) in the verses; the chorus
    hook is guitar + soft vibes, the clarinet sings a low harmony; a falling IV-iii-ii-V chorus (not city 2's 4536).
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl  what happens
  0-3    radio      0   piano + guitar in the radio, the verse tune, a hat ticking
  4-7    groove     1   out of the radio: the half-time groove, bass, piano
  8-15   verse      1   guitar sings, vibes answer
  16-23  chorus     2   guitar + vibes hook, clarinet harmony, snare on 3 + claps
  24-31  verse2     1   guitar, the clarinet answers
  32-39  chorus2    2   hook, a step louder
  40-47  bridge     1   clarinet long notes, new chords, the groove thins and grows back
  48-59  chorus3    2   the hook, then four more bars to land home
  60-63  outro      0   back into the radio: the verse's first phrase, fading
  64     end        0   the radio's last chord

Run:  python3 render.py monster_band/city4_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 94
VERSE_CH = ['Bbmaj7', 'Gm7', 'Cm7', 'F7', 'Bbmaj7', 'Gm7', 'Cm7', 'F7']
CHORUS_CH = ['Ebmaj7', 'Dm7', 'Cm7', 'F7', 'Ebmaj7', 'Dm7', 'Cm7', 'F7']
PLAN = ([('radio', c) for c in ['Bbmaj7', 'Gm7', 'Cm7', 'F7']]
        + [('groove', c) for c in ['Bbmaj7', 'Gm7', 'Cm7', 'F7']]
        + [('verse', c) for c in VERSE_CH]
        + [('chorus', c) for c in CHORUS_CH]
        + [('verse2', c) for c in VERSE_CH]
        + [('chorus2', c) for c in CHORUS_CH]
        + [('bridge', c) for c in ['Gm7', 'Cm7', 'F7', 'Bbmaj7', 'Ebmaj7', 'Am7b5', 'D7', 'F7sus']]
        + [('chorus3', c) for c in CHORUS_CH + ['Gm7', 'C7', 'Cm7', 'F7']]
        + [('outro', c) for c in ['Bbmaj7', 'Gm7', 'Cm7', 'F7']]
        + [('end', 'Bbmaj7')])
LEVEL = {'radio': 0, 'groove': 1, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'bridge': 1, 'chorus3': 2,
         'outro': 0, 'end': 0}
N = len(PLAN)
assert N == 65, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('city4-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title="The Radio's Last Song")  # v2: a longer ring-out
P = Pen(S, 4116)
F.add_band(S, P)
S.dyn[0] = -3.0
# the radio: a narrow band, a little peak where small speakers ring, almost no room
S.part('radio_p', I.grand_piano(), db=-2, pan=0, verb=0.04, hp=520, lp=2800, peq=[(1400, 1.5, 1.2)])   # v1 -6: the radio bars were 10 dB under the verse
S.part('radio_g', I.guitar('clean'), db=-2, pan=0, verb=0.04, hp=520, lp=2800, peq=[(1400, 1.5, 1.2)])
S.part('radio_h', I.virtuosity_kit(), db=-12, pan=0, verb=0.02, hp=900, lp=4000)
S.part('clap', I.vcsl_perc(), db=-19, pan=-0.2, verb=0.18)
S.parts['vibes']['db'] = -10      # v2: vibes were 36 % of the 0.5-2 kHz band (pedal down, every chorus)
S.parts['piano']['db'] = -10       # v1 mid -9.3: piano, guitar octaves and clarinet all in 0.5-2 kHz
S.parts['clar']['db'] = -10
P.feel.update(radio_p='pluck', radio_g='pluck', radio_h='tight', clap='tight')
n = P.n

# ------------------------------------------------------------------ melodies (B-flat major)
VERSE = ['-:.5 D5:.5 F5:.5 D5:1 C5:.5 Bb4:1', 'G4:1.5 Bb4:.5 D5:2', '-:.5 Eb5:.5 G5:.5 Eb5:1 D5:.5 C5:1', 'A4:2 -:2',
         '-:.5 D5:.5 F5:.5 A5:1 G5:.5 F5:1', 'D5:1 Bb4:1 G4:2', 'Eb5:.5 D5:.5 C5:.5 Bb4:.5 C5:1 Eb5:1', 'F5:3 -:1']
V_ANS = {3: '-:2 C6:.5 A5:.5 F5:.5 Eb5:.5', 7: '-:3 F5:.5 G5:.5'}             # vibes (verse 1)
V2_ANS = {1: '-:2 F5:.5 G5:.5 Bb5:1', 3: '-:2 C5:.5 Eb5:.5 F5:.5 A5:.5', 5: '-:2 Bb4:.5 D5:.5 G5:1',
          7: '-:3 F4:.5 G4:.5'}                                               # clarinet (verse 2)
HOOK = ['G5:1.5 F5:.5 D5:1 Bb4:1',           # Ebmaj7   a long fall
        'F5:1.5 Eb5:.5 C5:1 A4:1',           # Dm7      the same, a step down
        'Eb5:1.5 D5:.5 Bb4:1 G4:1',          # Cm7      and down again
        'A4:1 C5:1 F5:2',                    # F7       and the turn upward
        'G5:1.5 F5:.5 D5:1 Bb4:1',           # Ebmaj7
        'F5:1.5 Eb5:.5 C5:1 A4:1',           # Dm7
        'Eb5:.5 D5:.5 C5:.5 Bb4:.5 C5:1 Eb5:1',   # Cm7
        'D5:1 C5:1 A4:1 F4:1']               # F7
HOOK_EXT = ['Bb4:.5 C5:.5 D5:1 G5:2', 'E5:1 G5:1 Bb5:1 G5:1', 'Eb5:1.5 D5:.5 C5:1 Bb4:1', 'A4:1 C5:1 Eb5:1 F5:1']
HARM = ['Bb4:2 G4:2', 'A4:2 F4:2', 'G4:2 Eb4:2', 'Eb4:2 F4:2', 'Bb4:2 G4:2', 'A4:2 F4:2', 'G4:2 Eb4:2', 'F4:2 Eb4:2']
BRIDGE = ['D5:4', 'Eb5:2 G5:2', 'F5:4', 'D5:4', 'G5:3 F5:1', 'Eb5:4', 'F#5:2 A5:2', 'F5:2 Eb5:2']
check_bars(VERSE + list(V_ANS.values()) + list(V2_ANS.values()) + HOOK + HOOK_EXT + HARM + BRIDGE)


# ------------------------------------------------------------------ drums: half-time
def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    r = P.r
    ev = []

    def hats16(top):
        for j in range(16):
            if fill and j >= 12:
                continue
            ev.append((j * .25, .25, 'hh', clip((top if j % 4 == 0 else top - 14 if j % 2 == 0 else top - 34 + r.randint(0, 8)) + v)))
    if kind in ('half', 'halfx'):        # kick 1, '&' of 2, '&' of 3; the snare ONLY on 3 (cross-stick in 'halfx')
        ev += [(0, .5, 'kick', clip(108 + v)), (1.5, .5, 'kick', clip(84 + v)), (2.5, .5, 'kick', clip(78 + v))]
        if pos == 3 and not fill:
            ev.append((3.75, .25, 'kick', clip(70 + v)))
        if kind == 'half':
            ev.append((2, .5, 'snare', clip(108 + v)))
            ev += [(3.25, .25, 'snare', r.randint(14, 24)), (1.25, .25, 'snare', r.randint(10, 20))]
        else:
            ev.append((2, .5, 'side', clip(98 + v)))
        hats16(70 if kind == 'half' else 60)
    elif kind == 'thin':                 # bridge: kick 1 and the snare on 3, hat foot
        ev += [(0, .5, 'kick', clip(96 + v)), (2, .5, 'side', clip(88 + v))]
        ev += [(k, .25, 'hh_foot', clip(56 + v)) for k in (1, 3)]
    if fill:                             # after the snare on 3: a lazy drag of toms into the next ONE
        ev += [(3, .25, 'snare', clip(70 + v)), (3.5, .25, 'tom_hi', clip(84 + v)), (3.75, .25, 'tom_lo', clip(94 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ------------------------------------------------------------------ bass: on the kick, a soul line
def bass(b, sym, nxt, kind, pos=0, v=0):
    r = root(sym)
    if kind == 'soul':
        P.raw('bass', [(0, 1.2, r, clip(100 + v)), (1.5, .45, r + 7, clip(80 + v)), (2.5, .9, r + 12, clip(84 + v))], b)
        if nxt:
            P.raw('ghost', [(3.5, .2, root(nxt) - 1 if pos % 2 else root(nxt) + 2, 44)], b)
    elif kind == 'long':
        P.raw('bass', [(0, 2.8, r, clip(78 + v)), (3, .8, r + 7, clip(64 + v))], b)


def comp(b, sym, kind, v=0):
    if kind == 'soul':                   # piano on 1 (long) and the '&' of 2 (a soft push), guitar chuck on 3
        keys(P, b, sym, 0, 1.4, 72 + v, lo=55, part='piano', roll=.014)
        keys(P, b, sym, 1.5, .5, 56 + v, lo=55, part='piano')
        P.raw('gtr_c', [(2 + i * .01, .3, x, clip(66 + v + P.r.randint(-3, 3))) for i, x in enumerate(voice(sym, 60)[-3:])], b)
    elif kind == 'long':
        keys(P, b, sym, 0, 3.8, 58 + v, lo=55, part='piano', roll=.03)


def guitar_sing(b, mel, v, part='gtr_m'):
    P.add(part, mel, b, vel=clip(v))
    P.add(part, mel, b, vel=clip(v - 24), octave=-1)


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ================================================================== the song
for i in range(4):                       # radio 0-3: the song comes out of a small speaker
    b = i
    keys(P, b, CH[b], 0, 1.4, 60, lo=55, part='radio_p', roll=.014)
    keys(P, b, CH[b], 2, 1.4, 52, lo=55, part='radio_p')
    guitar_sing(b, VERSE[i], 68, part='radio_g')
    P.raw('radio_h', [(j * .5, .25, 'hh', 60 if j % 2 == 0 else 40) for j in range(8)] + [(2, .5, 'side', 74)], b)
P.raw('drums', [(3 + j * .25, .25, 'snare', 40 + j * 12) for j in range(4)], 3)     # out of the speaker

for i in range(4):                       # groove 4-7
    b = 4 + i
    kit(b, 'half', i, v=-4, crash=94 if i == 0 else 0)
    bass(b, CH[b], nxt_of(b), 'soul', i, v=-4)
    comp(b, CH[b], 'soul', v=-6)
    P.add('vibes', ['-:2 D5:.5 F5:.5 A5:1', '-:2 Bb4:.5 D5:.5 F5:1', '-:2 Eb5:.5 G5:.5 Bb5:1', '-:2 C5:.5 Eb5:.5 A5:1'][i], b, vel=44)


def verse(b0, answers, ans_part, v=0):
    for i in range(8):
        b = b0 + i
        kit(b, 'halfx', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'soul', i % 4, v=v)
        comp(b, CH[b], 'soul', v=v)
        guitar_sing(b, VERSE[i], 72 + v)
        if i in answers:
            if ans_part == 'vibes':
                P.add('vibes', answers[i], b, vel=48)
            else:
                wind(P, 'clar', answers[i], b, 62 + v)
        if ans_part == 'clar':
            F.shaker(P, b, v=-10, n=8)


def chorus(b0, nbars=8, v=0):
    for i in range(nbars):
        b = b0 + i
        kit(b, 'half', i % 4, v=v, crash=(100 + v) if i in (0, 4, 8) else 0, fill=i == nbars - 1)
        bass(b, CH[b], nxt_of(b), 'soul', i % 4, v=v)
        comp(b, CH[b], 'soul', v=v + 4)
        P.raw('clap', [(2, .5, 'clap', clip(80 + v))], b)
        P.raw('perc', [(1, .5, 'tamb', clip(56 + v)), (3, .5, 'tamb', clip(64 + v))], b)
        h = HOOK[i] if i < 8 else HOOK_EXT[i - 8]
        guitar_sing(b, h, 78 + v)
        P.add('vibes', h, b, vel=46)
        if i < 8:
            wind(P, 'clar', HARM[i], b, clip(60 + v))


verse(8, V_ANS, 'vibes')
chorus(16)
verse(24, V2_ANS, 'clar', v=2)
chorus(32, v=4)

for i in range(8):                       # bridge 40-47: thin, then the groove grows back
    b = 40 + i
    if i < 4:
        kit(b, 'thin', i)
        bass(b, CH[b], nxt_of(b), 'long')
        comp(b, CH[b], 'long')
    else:
        kit(b, 'halfx' if i < 6 else 'half', i - 4, v=-6 + (i - 4) * 3, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'soul', i - 4, v=-6 + (i - 4) * 3)
        comp(b, CH[b], 'soul', v=-4 + (i - 4) * 2)
    wind(P, 'clar', BRIDGE[i], b, 60 + i * 3)
    P.add('vibes', BRIDGE[i], b, vel=40, octave=1) if i in (3, 7) else None

chorus(48, nbars=12, v=6)

for i in range(4):                       # outro 60-63: back into the radio, the station signs off
    b = 60 + i
    keys(P, b, CH[b], 0, 1.4, 58 - i * 4, lo=55, part='radio_p', roll=.014)
    keys(P, b, CH[b], 2, 1.4, 50 - i * 4, lo=55, part='radio_p')
    guitar_sing(b, VERSE[i], 66 - i * 4, part='radio_g')
    P.raw('radio_h', [(j * .5, .25, 'hh', (56 if j % 2 == 0 else 36) - i * 4) for j in range(8)] + [(2, .5, 'side', 70 - i * 4)], b)
keys(P, 64, 'Bbmaj7', 0, 3.8, 50, lo=55, part='radio_p', roll=.04)
P.add('radio_g', 'D5:4', 64, vel=50)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['gtr_m', 'piano', 'vibes'], 8, 16, 4, depth=8)
F.arch(S, ['gtr_m', 'piano', 'clar', 'clar_s'], 24, 32, 4, depth=8)
for a, b in ((16, 24), (32, 40), (48, 60)):
    F.arch(S, ['gtr_m', 'clar', 'clar_s', 'piano'], a, b, 4, depth=7)
F.hairpin(S, ['clar', 'piano', 'drums', 'bass'], 44, 48, -4, 6)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)                 # v2: the last chord is held like a real ending, not let go after one bar
F.finish(S)
