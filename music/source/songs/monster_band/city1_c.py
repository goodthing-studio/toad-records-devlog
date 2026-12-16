"""Monster Band 玩具小镇 1「发条刚上好的清晨」C 版：「上发条的清晨」 — 100 BPM, C major, 4/4, 65 bars (~2:41).

2026-11-16, written by hand (not the _town generator; see city2_c for why). The FIRST level of the game: the beat
has to be the clearest of all, so this one is a toy march-pop, not funk:

  * The groove is "咚 哒 咚 哒" (kick 1 & 3, snare 2 & 4) over an "oom-pah" bass (root on 1 & 3, fifth on 2 & 4):
    a wind-up toy walking. Piano chords on every beat in the chorus. Nothing is syncopated in the drums.
  * The hook is a stepwise "do-re-MI SOL MI" climb on xylophone (+ piano an octave under): a toy's tune.
    The verse is sung by a clean guitar (with its octave), and the xylophone answers at the ends of phrases.
  * The wind-up: the intro is a key being wound (cross-stick ticks on every beat, a rising piano arpeggio), the
    breakdown winds the toy up again (ticks, then a build), and the outro lets the spring run down (the band
    drops out bar by bar until one xylophone note is left).
  * No brass, no sax. All CC0 / public domain.

  bars   section   lvl  what happens
  0-3    intro      0   ticks on every beat, piano chords, xylophone hints the hook; bar 3: the winding arpeggio
  4-11   verse      1   guitar melody, light march (cross-stick), oom-pah bass, xylophone answers
  12-19  chorus     2   xylophone + piano hook, march (snare), claps, tambourine, piano on every beat
  20-27  verse2     1   guitar again, flute answers, shaker
  28-35  chorus2    2   hook, a step louder, clarinet an octave under from bar 32
  36-43  solo       1   v2: the clarinet sings the verse tune over the march, the xylophone answers
  44-47  break      0   ticks + claps + long bass; vibes sing the verse's first phrase
  48-51  wind       1   winding up: snare 8ths -> 16ths, bass 8ths, piano arpeggios climbing
  52-59  chorus3    2   the biggest: flute joins the xylophone
  60-63  outro      1   the spring runs down: groove, then lighter, then only ticks and the hook's first notes
  64     end        1   one chord, one xylophone note

Run:  python3 render.py monster_band/city1_c
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, wind, keys, parse
from songs.monster_band._hand import clip, check_bars, pedal_vibes, let_ring

F.EP = 'piano'
BPM = 100
PLAN = ([('intro', c) for c in ['C', 'C', 'F', 'G']]
        + [('verse', c) for c in ['C', 'F', 'C', 'G', 'Am', 'F', 'G', 'G']]
        + [('chorus', c) for c in ['C', 'G/B', 'Am', 'F', 'C', 'G', 'F', 'G']]
        + [('verse2', c) for c in ['C', 'F', 'C', 'G', 'Am', 'F', 'G', 'G']]
        + [('chorus2', c) for c in ['C', 'G/B', 'Am', 'F', 'C', 'G', 'F', 'G']]
        + [('solo', c) for c in ['C', 'F', 'C', 'G', 'Am', 'F', 'G', 'G']]
        + [('break', c) for c in ['Am', 'F', 'C', 'G']]
        + [('wind', c) for c in ['Am', 'F', 'G', 'G']]
        + [('chorus3', c) for c in ['C', 'G/B', 'Am', 'F', 'C', 'G', 'F', 'G']]
        + [('outro', c) for c in ['C', 'F', 'G', 'C']]
        + [('end', 'C')])
LEVEL = {'intro': 0, 'verse': 1, 'chorus': 2, 'verse2': 1, 'chorus2': 2, 'solo': 1, 'break': 0, 'wind': 1, 'chorus3': 2,
         'outro': 1, 'end': 1}
N = len(PLAN)
assert N == 65, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('city1-c', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Wind-Up Morning')  # v2: tail 4 s faded the last chord's room away
P = Pen(S, 1116)
F.add_band(S, P)
S.dyn[0] = -3.0
S.part('xylo', I.xylophone(), db=-11, pan=0.24, verb=0.22, lp=7500, peq=[(3000, -3, 1.0)])
S.part('pmel', I.grand_piano(), db=-11, pan=-0.1, verb=0.26, hp=120, peq=[(800, -2, 0.9)])
S.part('clap', I.vcsl_perc(), db=-19, pan=-0.2, verb=0.16)
S.parts['vibes']['db'] = -6
P.feel.update(xylo='pluck', pmel='pluck', clap='tight')
n = P.n

# ------------------------------------------------------------------ melodies (C major)
HOOK = ['C5:.5 D5:.5 E5:1 G5:1 E5:1',            # C     do-re-MI SOL MI
        'D5:.5 E5:.5 F5:1 D5:1 B4:1',            # G/B
        'C5:.5 D5:.5 E5:1 A5:1 G5:.5 E5:.5',     # Am
        'F5:1.5 E5:.5 C5:2',                     # F
        'C5:.5 D5:.5 E5:1 G5:1 C6:1',            # C     the climb goes one higher
        'B5:.5 A5:.5 G5:1 D5:1 G5:1',            # G
        'A5:.5 G5:.5 F5:1 E5:.5 D5:.5 C5:1',     # F
        'D5:2 -:1 G4:.5 G4:.5']                  # G     "ta-ta" pickup into the next ONE
VERSE = ['G4:.5 C5:.5 -:.5 E5:1 D5:.5 C5:1', 'A4:1.5 C5:.5 F5:1 E5:1', 'G4:.5 C5:.5 -:.5 E5:1 G5:.5 E5:1', 'D5:3 -:1',
         'A4:.5 C5:.5 -:.5 E5:1 D5:.5 C5:1', 'F4:.5 A4:.5 C5:1 A4:1 F4:1', 'G4:.5 B4:.5 D5:1 F5:1 D5:1', 'B4:2 -:2']
V_ANS = {3: '-:3 G5:.25 A5:.25 B5:.5', 7: '-:2 D5:.5 E5:.5 F5:.5 G5:.5'}   # the xylophone ends the guitar's phrases
V2_ANS = {3: '-:3 G5:.5 B5:.5', 7: '-:2 D5:.5 E5:.5 F5:.5 G5:.5'}
check_bars(HOOK + VERSE + list(V_ANS.values()) + list(V2_ANS.values()))


def fifth(sym):
    """The chord's own fifth as a bass note near its root (G/B -> D, not F#)."""
    r, _, _ = parse(sym)
    lo = root(sym)
    return lo + (r + 7 - lo) % 12


# ------------------------------------------------------------------ drums
def kit(b, kind, pos=0, v=0, crash=0, fill=False):
    r = P.r
    ev = []

    def hats(top, low):
        for j in range(8):
            if fill and j >= 6:
                continue
            ev.append((j * .5, .25, 'hh', clip((top if j % 2 == 0 else low) + v + r.randint(-3, 3))))
    if kind == 'march':                  # 咚 哒 咚 哒: the plainest, clearest beat in the game
        ev += [(0, .5, 'kick', clip(108 + v)), (2, .5, 'kick', clip(96 + v)),
               (1, .5, 'snare', clip(98 + v)), (3, .5, 'snare', clip(102 + v))]
        if pos == 3 and not fill:
            ev.append((3.5, .5, 'kick', clip(76 + v)))
        hats(80, 50)
    elif kind == 'light':
        ev += [(0, .5, 'kick', clip(98 + v)), (2, .5, 'kick', clip(86 + v)),
               (1, .5, 'side', clip(92 + v)), (3, .5, 'side', clip(96 + v))]
        if pos == 3 and not fill:
            ev.append((3.5, .5, 'kick', clip(68 + v)))
        hats(64, 38)
    elif kind == 'tick':                 # the key being wound: a cross-stick on every beat
        ev += [(k, .25, 'side', clip((74 if k % 2 == 0 else 64) + v + r.randint(-2, 2))) for k in range(4)]
    elif kind == 'wind':                 # winding the toy up: kick 1 & 3, snare 8ths then 16ths, growing
        ev += [(0, .5, 'kick', clip(96 + v)), (2, .5, 'kick', clip(88 + v))]
        step = .5 if pos < 2 else .25
        k = int(round(4 / step))
        ev += [(j * step, .25, 'snare', clip(36 + pos * 14 + 16 * j / k + v)) for j in range(k)]
    if fill:                             # beat 4 stays a snare; the toms tumble after it into the next ONE
        ev += [(3.25, .25, 'tom_hi', clip(84 + v)), (3.5, .25, 'tom_hi', clip(90 + v)), (3.75, .25, 'tom_lo', clip(98 + v))]
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ------------------------------------------------------------------ bass: oom-pah
def bass(b, sym, nxt, kind, pos=0, v=0):
    r, f = root(sym), fifth(sym)
    if kind == 'oompah':
        P.raw('bass', [(0, .9, r, clip(100 + v)), (1, .45, f, clip(76 + v)), (2, .9, r, clip(94 + v)), (3, .45, f, clip(78 + v))], b)
        if pos == 3 and nxt:
            P.raw('ghost', [(3.5, .2, root(nxt) - 1, 46)], b)
    elif kind == 'light':
        P.raw('bass', [(0, 1.4, r, clip(86 + v)), (2, .9, f, clip(74 + v))], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.5, r, clip(66 + v))], b)
    elif kind == 'eighths':
        P.raw('bass', [(j * .5, .4, r, clip(68 + pos * 6 + (8 if j % 2 == 0 else 0) + v)) for j in range(8)], b)


def comp(b, sym, kind, v=0):
    if kind == 'march':                  # a chord on every beat, the first one longest
        for k, vv in enumerate((84, 62, 76, 64)):
            keys(P, b, sym, k, .8 if k == 0 else .35, vv + v, lo=57, top=k == 0, part='piano', roll=.006)
        for k in (1, 3):
            P.raw('gtr_c', [(k + i * .008, .24, x, clip(72 + v + P.r.randint(-3, 3))) for i, x in enumerate(voice(sym, 60)[-3:])], b)
    elif kind == 'light':
        keys(P, b, sym, 0, 1.8, 64 + v, part='piano', roll=.012)
        keys(P, b, sym, 2, 1.4, 54 + v, part='piano')
        for k in (1, 3):
            P.raw('gtr_c', [(k + i * .008, .24, x, clip(68 + v + P.r.randint(-3, 3))) for i, x in enumerate(voice(sym, 60)[-3:])], b)
    elif kind == 'long':
        keys(P, b, sym, 0, 3.8, 50 + v, part='piano', roll=.03)


def winding(b, sym, beat0, v):
    """The key being wound: a rising arpeggio in 16ths from beat0 to the end of the bar."""
    tones = sorted(set(x % 12 for x in voice(sym, 48, top=True)))
    seq, x = [], 48
    while len(seq) < int(round((4 - beat0) * 4)):
        x += 1
        if x % 12 in tones:
            seq.append(x)
    P.raw('pmel', [(beat0 + j * .25, .3, p, clip(v + j * 2)) for j, p in enumerate(seq)], b)


def hook_bar(b, i, v=0, flute=False, clar=False):
    P.add('xylo', HOOK[i], b, vel=clip(80 + v))
    P.add('pmel', HOOK[i], b, vel=clip(66 + v), octave=-1)
    if flute:
        wind(P, 'flute', HOOK[i], b, clip(84 + v))
    if clar:
        wind(P, 'clar', HOOK[i], b, clip(72 + v), octave=-1)


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ================================================================== the song
for i in range(4):                       # intro 0-3
    b = i
    kit(b, 'tick', v=i * 3)
    keys(P, b, CH[b], 0, 3.8, 50 + i * 4, part='piano', roll=.03)
    if i >= 1:
        P.raw('bass', [(0, 3.5, root(CH[b]), 56 + i * 4)], b)
    if i >= 2:
        P.raw('drums', [(0, .5, 'kick', 86 + i * 4)], b)
P.add('xylo', '-:2 C5:.5 D5:.5 E5:1', 1, vel=62)        # the hook's first three notes, a hint
P.add('xylo', '-:2 C5:.5 D5:.5 E5:1', 2, vel=66)
winding(3, 'G', 1.0, 54)


def verse(b0, answers, ans_part, shaker=False, v=0):
    for i in range(8):
        b = b0 + i
        kit(b, 'light', i % 4, v=v, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'light', i % 4, v=v)
        comp(b, CH[b], 'light', v=v)
        P.add('gtr_m', VERSE[i], b, vel=clip(70 + v))
        P.add('gtr_m', VERSE[i], b, vel=clip(52 + v), octave=-1)
        if i in answers:
            if ans_part == 'xylo':
                P.add('xylo', answers[i], b, vel=70)
            else:
                wind(P, 'flute', answers[i], b, 64)
        if shaker:
            F.shaker(P, b, v=-8, n=8)


def chorus(b0, v=0, flute=False, clar_from=99):
    for i in range(8):
        b = b0 + i
        kit(b, 'march', i % 4, v=v, crash=(102 + v) if i in (0, 4) else 0, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'oompah', i % 4, v=v)
        comp(b, CH[b], 'march', v=v)
        P.raw('perc', [(j * .5, .25, 'tamb', clip((68 if j in (2, 6) else 46 if j % 2 else 40) + v + P.r.randint(-3, 3)))
                       for j in range(8)], b)
        P.raw('clap', [(1, .5, 'clap', clip(76 + v)), (3, .5, 'clap', clip(80 + v))], b)
        hook_bar(b, i, v, flute=flute, clar=i >= clar_from)


verse(4, V_ANS, 'xylo')
chorus(12)
verse(20, V2_ANS, 'flute', shaker=True, v=2)
chorus(28, v=3, clar_from=4)

for i in range(8):                       # solo 36-43 (v2): the clarinet sings the verse tune, the xylophone answers;
    b = 36 + i                           # the march keeps going under it (the song was 2:21, I wanted 2-3 minutes)
    kit(b, 'march', i % 4, v=-6, fill=i == 7)
    bass(b, CH[b], nxt_of(b), 'oompah', i % 4, v=-6)
    comp(b, CH[b], 'light', v=-2)
    wind(P, 'clar', VERSE[i], b, 70 + (i // 4) * 4)
    if i in (1, 3, 5, 7):
        P.add('xylo', ['-:2 G5:.5 E5:.5 C5:1', '-:3 G5:.25 A5:.25 B5:.5', '-:2 A5:.5 F5:.5 C5:1', '-:2 D5:.5 E5:.5 F5:.5 G5:.5'][i // 2], b, vel=68)
    P.raw('perc', [(1, .5, 'tamb', 60), (3, .5, 'tamb', 64)], b)

for i in range(4):                       # break 44-47: wound down, quiet
    b = 44 + i
    kit(b, 'tick', v=-6)
    P.raw('drums', [(0, .5, 'kick', 84)], b)
    bass(b, CH[b], nxt_of(b), 'long')
    comp(b, CH[b], 'long')
    P.raw('clap', [(1, .5, 'clap', 60), (3, .5, 'clap', 64)], b)
    P.add('vibes', VERSE[[4, 5, 0, 3][i]], b, vel=46)
for i in range(4):                       # wind 48-51: winding the toy up again
    b = 48 + i
    kit(b, 'wind', i)
    bass(b, CH[b], nxt_of(b), 'eighths', i)
    keys(P, b, CH[b], 0, 1.8, 58 + i * 6, part='piano', roll=.012)
    winding(b, CH[b], 2.0 if i < 3 else 0.0, 52 + i * 8)
    P.raw('clap', [(1, .5, 'clap', 64 + i * 4), (3, .5, 'clap', 68 + i * 4)], b)

chorus(52, v=6, flute=True, clar_from=0)

# outro 60-63: the spring runs down
kit(60, 'march', 0, v=-4, crash=100)
bass(60, 'C', 'F', 'oompah', 0, v=-4)
comp(60, 'C', 'march', v=-6)
hook_bar(60, 0, v=-6)
kit(61, 'light', 1, v=-8)
bass(61, 'F', 'G', 'light', 1, v=-8)
comp(61, 'F', 'light', v=-8)
P.add('xylo', 'A5:1 G5:1 F5:1 -:1', 61, vel=68)
kit(62, 'tick', v=-8)
P.raw('drums', [(0, .5, 'kick', 80)], 62)
bass(62, 'G', 'C', 'long', v=-4)
comp(62, 'G', 'long', v=-6)
P.add('xylo', 'D5:2 B4:2', 62, vel=62)
P.raw('drums', [(0, .25, 'side', 66), (2, .25, 'side', 58)], 63)        # the last two ticks, slower
P.raw('bass', [(0, 3.5, root('C'), 58)], 63)
keys(P, 63, 'C', 0, 3.8, 46, part='piano', roll=.04)
P.add('xylo', 'E5:1 D5:1 C5:2', 63, vel=58)
# end 64: one chord, one note
keys(P, 64, 'C', 0, 3.8, 52, lo=55, part='piano', roll=.05)
P.raw('bass', [(0, 3.5, root('C'), 62)], 64)
P.add('xylo', 'C6:2 -:2', 64, vel=60)
P.raw('vibes', [(.02 * k, 4, x, 44) for k, x in enumerate([n('E5'), n('G5'), n('C6')])], 64)

# ------------------------------------------------------------------ phrasing
F.arch(S, ['gtr_m', 'piano', 'xylo'], 4, 12, 4, depth=8)
F.arch(S, ['gtr_m', 'piano', 'flute', 'flute_s'], 20, 28, 4, depth=8)
F.arch(S, ['clar', 'clar_s', 'xylo'], 36, 44, 4, depth=8)
for a, b in ((12, 20), (28, 36), (52, 60)):
    F.arch(S, ['xylo', 'pmel', 'flute', 'flute_s', 'clar', 'clar_s', 'piano'], a, b, 4, depth=7)
F.hairpin(S, ['drums', 'bass', 'piano', 'pmel', 'clap'], 48, 52, -6, 8)
F.hairpin(S, ['xylo', 'pmel', 'piano', 'bass', 'drums'], 60, 65, 0, -10)
pedal_vibes(S)
let_ring(S, N - 1, 7.0)                 # v2: the last chord is held like a real ending, not let go after one bar
F.finish(S)
