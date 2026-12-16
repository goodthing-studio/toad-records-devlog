"""Monster Band 泡泡海底 3（Boss）「最深处的灯」：「Lantern in the Deep」 — 100 BPM, D minor, 4/4, straight 8ths.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Sunday Dub: 102 BPM, a sneaky-but-cool dub
reggae of guitar, drums, bass and organ - a fat round bass, guitar chops, a one-drop beat, the same cool energy all
the way). Our own riffs, tunes and form: down where the sunlight ends, an anglerfish's lantern glows. Reggae
one-drop (kick + rim on 3, guitar skank and organ on 2 and 4, bass on 1: every beat has its sound), dub echoes
written out as notes, a muted trumpet far away. The Boss duel (8 bars): the anglerfish growls low (trombone +
bass + organ), the band answers high (flute + vibes + trumpet), steppers kick on every beat. Then the victory chorus.

  bars   section   lvl  intensity   what happens
  0-3    intro      0   .4 -> .45   dub bass alone, vibes pings with echoes, rim ticks
  4-11   groove     1   .5          one-drop, skank, organ, dub bass, shaker
  12-19  A1         1   .55 -> .6   low flute tune, each phrase end echoes away
  20-27  B1         2   .85         steppers, muted trumpet + flute hook, vibes an octave up
  28-31  dub        0   .4          drop-out: bass, rim and echoes only
  32-39  A2         1   .6 -> .65   vibes tune, sneaky violin pizzicato, flute echoes
  40-47  B2         2   .9
  48-51  deep       0   .4 -> .5    the lantern appears: bass, vibes pings, rim
  52-53  build      1   .6 -> .85   snare 8ths -> 16ths
  54-61  BOSS       2   1.0         growl (trombone + bass + organ) / answer (flute + vibes + trumpet), steppers
  62-69  victory    2   .95         the hook again, everybody
  70-73  outro      1   .5 -> .35   dub fade
  74     end        1

Run:  python3 render.py monster_band/sea3_a
"""
from engine import Song, midi, GMH
import instruments as I
import master
import rooms
from songs.monster_band._sea import Sea, latin_kit
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 100
LOOP = ['Dm7', 'Gm7', 'Dm7', 'Gm7']
A = ['Dm7', 'Gm7', 'Dm7', 'Gm7', 'Bbmaj7', 'C', 'Dm7', 'A7']
B = ['Bbmaj7', 'C', 'Am7', 'Dm7', 'Bbmaj7', 'C', 'Gm7', 'A7']
BOSS = ['Dm', 'Dm', 'Bb', 'Bb', 'Gm', 'Gm', 'A7', 'A7']
F = Form([('intro', LOOP), ('groove', LOOP * 2), ('A1', A), ('B1', B), ('dub', LOOP), ('A2', A), ('B2', B),
          ('deep', LOOP), ('build', ['A7', 'A7']), ('boss', BOSS), ('victory', B), ('outro', LOOP), ('end', ['Dm7'])],
         levels={'intro': 0, 'groove': 1, 'A1': 1, 'B1': 2, 'dub': 0, 'A2': 1, 'B2': 2, 'deep': 0, 'build': 1, 'boss': 2,
                 'victory': 2, 'outro': 1, 'end': 1},
         ramps={'intro': (.4, .45), 'groove': (.5, .5), 'A1': (.55, .6), 'B1': (.85, .85), 'dub': (.4, .4),
                'A2': (.6, .65), 'B2': (.9, .9), 'deep': (.4, .5), 'build': (.6, .85), 'boss': (1.0, 1.0),
                'victory': (.95, .95), 'outro': (.5, .35), 'end': (.4, .4)})
N = F.N
assert N == 75, N

A_MEL = ['-:1 A4:.5 C5:.5 D5:1 -:1', 'F5:.5 D5:.5 C5:.5 Bb4:.5 A4:1 -:1', '-:1 A4:.5 C5:.5 D5:.5 F5:.5 E5:1',
         'D5:.5 Bb4:.5 G4:1 -:2', '-:1 F5:.5 G5:.5 A5:1 F5:1', 'G5:.5 E5:.5 C5:1 D5:.5 E5:.5 -:1',
         'F5:1 E5:.5 D5:.5 C5:.5 A4:.5 -:1', 'C#5:.5 E5:.5 G5:.5 E5:.5 A4:1 -:1']
B_MEL = ['D5:.5 F5:.5 A5:1.5 G5:.5 F5:1', 'E5:.5 G5:.5 C6:1.5 Bb5:.5 G5:1', 'A5:.5 C6:.5 E6:1 D6:.5 C6:.5 A5:1',
         'F5:1 D5:.5 F5:.5 A5:2', 'D6:.5 C6:.5 A5:1 F5:.5 A5:.5 D6:1', 'E6:.5 D6:.5 C6:1 G5:.5 Bb5:.5 C6:1',
         'Bb5:.5 A5:.5 G5:.5 F5:.5 D5:.5 F5:.5 G5:1', 'A5:1.5 G5:.5 E5:.5 C#5:.5 A4:1']
GROWL = ['D3:.5 -:.5 D3:.5 F3:.5 -:.5 A3:.5 G#3:.5 A3:.5', 'Bb2:.5 -:.5 Bb2:.5 D3:.5 -:.5 F3:.5 E3:.5 F3:.5',
         'G2:.5 -:.5 G2:.5 Bb2:.5 -:.5 D3:.5 C#3:.5 D3:.5', 'A2:.5 -:.5 A2:.5 C#3:.5 -:.5 E3:.5 G3:.5 A3:.5']
ANSWER = ['A5:.25 A5:.25 D6:.5 -:.5 F6:.5 E6:.5 D6:.5 A5:1', 'F5:.25 F5:.25 Bb5:.5 -:.5 D6:.5 C6:.5 Bb5:.5 F5:1',
          'D5:.25 D5:.25 G5:.5 -:.5 Bb5:.5 A5:.5 G5:.5 D5:1', 'E5:.25 E5:.25 A5:.5 -:.5 C#6:.5 E6:.5 G6:.5 A6:1']
PINGS = ['-:1 A5:.5 -:2.5', '-:2 D6:.5 -:1.5', '-:1 F5:.5 -:1 C6:.5 -:1', '-:3 Bb5:1']
check_bars(A_MEL, B_MEL, GROWL, ANSWER, PINGS)

S = Song('sea3-a', BPM, 4, N, F.level_list(), lead=0.3, tail=5.0, title='Lantern in the Deep')
S.boss_bar = F.first('boss')
S.dyn = {0: -5.0, 1: -2.0, 2: 0.0}   # v1: the dub drop-outs (bass up front) sat only 1.4 dB under level 1
S.master_presence = -2.5
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Large Long Echo Hall', predelay=0.02), 0.4)
RENDER = {'master': master.chain(glue=1.6, tape=0.3, warmth=3.0, air=1.5, width=1.08, mid=-3)}
S.part('drums', I.virtuosity_kit(), db=-2, verb=0.1)
S.part('bass', I.electric_bass(), db=0, verb=0.02, hp=30, lp=1400)
S.part('skank', I.guitar('muted', body='black'), db=-11, pan=-0.35, verb=0.18, hp=200)
S.part('organ', GMH(16, bright=(900, 4500), release=0.25, seed=16), db=-13, pan=0.35, verb=0.25, hp=180, peq=[(1000, -2, 1)])
S.part('flute', I.orch('flute', 'sus'), db=-6, pan=0.1, verb=0.3, hp=220, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-9, pan=0.1, verb=0.3, hp=220, peq=[(1000, -2, 1)])
S.part('echo', I.orch('flute', 'stac'), db=-13, pan=-0.4, verb=0.6, hp=400, lp=5000)
S.part('tpt', I.orch('trumpet', 'harmon'), db=-13, pan=-0.12, verb=0.4, hp=250, peq=[(2400, -5, 1)])
S.part('bone', I.orch('trombone', 'stac'), db=-6, pan=0.12, verb=0.25, hp=60, peq=[(900, -3, 0.8)])
S.part('vib', I.vibraphone(), db=-8, pan=0.25, verb=0.4, hp=180, peq=[(900, -2, 1)])
S.part('vib_e', I.vibraphone(), db=-15, pan=-0.35, verb=0.6, hp=300)
S.part('pizz', I.violins_pizz(), db=-12, pan=-0.3, verb=0.3, peq=[(3000, -3, 1)])
S.part('perc2', latin_kit(), db=-15, pan=0.35, verb=0.1, peq=[(3500, -3, 1)])

P = Sea(S, seed=631, key_pc=2, minor=True)
D_MIN = [(2 + x) % 12 for x in (0, 2, 3, 5, 7, 9, 10)]
P.scale = D_MIN


def drums(k, kind, x, fill=False, crash=False):
    n = []
    h = lambda t, a, v, ms=0, sd=2.0: n.append((t + P.ms(ms) + P.jit(sd), .25, a, P.vel('drums', v, x, .4)))
    if kind == 'onedrop':
        h(2, 'kick', 104); h(2, 'rim', 92, 3)
        for j in range(8):
            h(j * .5, 'hh', 70 if j % 2 == 0 else 42, -1 if j % 2 else 0, 1.5)
        if k % 4 == 3:
            h(3.5, 'hh_open', 56)
    elif kind == 'steppers':
        for b in range(4):
            h(b, 'kick', 100 if b % 2 == 0 else 92)
        h(2, 'rim', 96, 3)
        h(1, 'side', 70, 3); h(3, 'side', 74, 3)
        for j in range(16):
            h(j * .25, 'hh', 66 if j % 4 == 0 else (50 if j % 2 == 0 else 32), -1 if j % 2 else 0, 1.5)
    elif kind == 'dub':          # rim on 3, hats on the beats, a soft kick on 1 to keep the floor
        h(0, 'kick', 70); h(2, 'rim', 84, 3)
        for b in range(4):
            h(b, 'hh', 58)
    elif kind == 'build':
        h(0, 'kick', 92)
        steps = 8 if x < 0.7 else 16
        for j in range(steps):
            h(j * 4 / steps, 'snare', 40 + 56 * (j / steps), 2)
    elif kind == 'end':
        h(0, 'kick', 100); h(0, 'crash', 80)
    if crash:
        h(0, 'crash', 78)
    if fill:
        n = [q for q in n if q[0] < 2.9 or q[2] == 'kick']
        for t, a, v in ((3, 'tom_hi', 74), (3.5, 'tom_lo', 84), (3.75, 'tom_lo', 78)):
            h(t, a, v)
    S.add('drums', n, bar=k)


def dub_bass(k, chord, x, soft=False):
    pc, iv = parse(chord)
    r = 28 + ((pc - 28) % 12)
    third = 3 if 3 in iv else 4
    six = 10 if 10 in iv and 3 not in iv else (5 if 3 in iv else 9)
    pat = [(0, 0, 1.0, 100), (1.5, 0, .25, 68), (1.75, third, .25, 70), (2, 7, .5, 90), (2.5, six, .5, 74), (3, third, .5, 82)]
    n = [(t + P.ms(3) + P.jit(3), d, r + iv_, P.vel('bass', v - (14 if soft else 0), x, .4)) for t, iv_, d, v in pat]
    S.add('bass', n, bar=k)


def skank(k, chord, x, organ=True):
    pc, iv = parse(chord)
    vc = sorted({62 + ((pc + q - 62) % 12) for q in iv[:4]})[:3]
    n, o = [], []
    for b in (1, 3):
        vv = P.vel('skank', 86 if b == 3 else 82, x, .3)
        for j, p in enumerate(vc):
            n.append((b + P.ms(2) + j * P.ms(4) + P.jit(2), .2, p, vv))
        if organ:
            for p in vc:
                o.append((b + P.ms(4) + P.jit(3), .35, p - 12, P.vel('organ', 70, x, .3)))
    if organ:     # the bubble: soft 8ths in between
        for t in (.5, 1.5, 2.5, 3.5):
            for p in vc[:2]:
                o.append((t + P.ms(3) + P.jit(3), .2, p - 12, P.vel('organ', 42, x, .3)))
    S.add('skank', n, bar=k)
    S.add('organ', o, bar=k)


def echoes(k, notes, part='echo', lag=.75, taps=2, drop=16):
    """Dub delay, written out: the last note of the bar repeats a dotted 8th later, quieter each time."""
    if not notes:
        return
    t, d, p, v = notes[-1]
    out = [(t + lag * j, .3, p, max(1, v - drop * j)) for j in range(1, taps + 1)]
    S.add(part, out, bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'victory', 'boss')
    # ---------------- drums & shaker
    if sec in ('intro', 'dub', 'deep'):
        drums(k, 'dub', x)
    elif sec == 'build':
        drums(k, 'build', x)
    elif sec == 'end':
        drums(k, 'end', x)
    else:
        drums(k, 'steppers' if big else 'onedrop', x, fill=last_of_sec or i == 7, crash=first or (sec == 'boss' and i % 2 == 0))
        P.shaker(k, x, sixteenth=big)
    # ---------------- bass / skank / organ
    if sec == 'end':
        S.add('bass', [(0, 3, midi('D2'), 96)], bar=k)
        S.add('organ', [(0, 3, midi(p), 70) for p in ('F3', 'A3', 'C4', 'E4')], bar=k)
    elif sec == 'build':
        S.add('bass', [(j * .5 + P.jit(3), .4, midi('A1') + (12 if j % 2 else 0), P.vel('bass', 72 + 4 * j, x)) for j in range(8)], bar=k)
    else:
        dub_bass(k, ch, x, soft=sec in ('intro',))
        if sec not in ('intro', 'dub', 'deep'):
            skank(k, ch, x, organ=sec not in ('A1',) or i >= 4)
        else:      # drop-outs keep a soft skank on 2 and 4 (v1 intro: beat 2 read 0.14)
            skank(k, ch, x * 0.7, organ=False)
    # ---------------- pings and echoes (the deep)
    if sec in ('intro', 'dub', 'deep', 'outro'):
        notes = P.line('vib', PINGS[i % 4], k, base=70, inten=x, late_ms=2, breath=False, played=True)
        echoes(k, notes, part='vib_e', taps=3, drop=12)
    # ---------------- tunes
    if sec == 'A1':
        notes = P.line('flute', A_MEL[i], k, base=72, inten=x, late_ms=10, scoop=.3, stac_part='flute_s', played=True)
        echoes(k, notes)
    if sec == 'A2':
        notes = P.line('vib', A_MEL[i], k, base=76, inten=x, late_ms=2, breath=False, played=True)
        echoes(k, notes)
        pc, iv = parse(ch)
        S.add('pizz', [(t + P.ms(3) + P.jit(3), .3, 67 + ((pc + iv[j % 3] - 67) % 12), P.vel('pizz', 64, x))
                       for j, t in enumerate((.5, 1.5, 2.5, 3.5))], bar=k)
    if sec in ('B1', 'B2', 'victory'):
        notes = P.line('tpt', B_MEL[i], k, base=74, inten=x, late_ms=12, scoop=.3, played=True, cap=90)
        S.add('flute', [(t + P.ms(8) + P.jit(4), d * .9, p, min(98, v + 4)) for t, d, p, v in notes if d > .5], bar=k)
        S.add('flute_s', [(t + P.ms(8) + P.jit(4), d * .9, p, min(96, v + 2)) for t, d, p, v in notes if d <= .5], bar=k)
        S.add('vib', [(t + P.jit(3), d, p + 12, min(84, v - 10)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
        echoes(k, notes)
    if sec == 'boss':
        if i % 2 == 0:      # the anglerfish growls
            notes = P.line('bone', GROWL[i // 2], k, base=88, inten=x, late_ms=2, breath=False, played=True, cap=92)
            S.add('organ', [(t + P.ms(3), d * .9, p + 12, min(90, v - 6)) for t, d, p, v in notes], bar=k)
        else:               # the band answers, high and bright
            notes = P.line('flute', ANSWER[i // 2], k, base=88, inten=x, late_ms=2, breath=False, stac_part='flute_s', played=True)
            S.add('vib', [(t + P.jit(2), d, p - 12, min(90, v)) for t, d, p, v in notes], bar=k)
            S.add('tpt', [(t + P.ms(4), d * .9, p - 12, min(88, v - 6)) for t, d, p, v in notes], bar=k)
    if sec == 'end':
        S.add('vib', [(0, 3, midi(p), 72) for p in ('A5', 'D6')], bar=k)
        S.add('vib_e', [(.75 * j, .5, midi('D6'), 70 - 12 * j) for j in range(1, 4)], bar=k)

ring(S, ['vib', 'vib_e'])
cap(S, {'drums': 110, 'bass': 110, 'flute': 100, 'flute_s': 98, 'echo': 84, 'tpt': 90, 'bone': 92, 'vib': 92,
        'skank': 100, 'organ': 92, 'perc2': 96, 'pizz': 86})
