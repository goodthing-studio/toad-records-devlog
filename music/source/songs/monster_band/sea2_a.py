"""Monster Band 泡泡海底 2「珊瑚在打拍子」：「Coral Clap-Along」 — 86 BPM, C major, 4/4, straight 8ths.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Chee Zee Beach: 85 BPM, major key, a light,
breezy, slightly funny island tune of marimba, guitar, steel drum and hand percussion, off-beat guitar chops,
backbeat 2 leaning, an even energy all the way). Our own calypso: the coral reef claps along - steel pan and marimba
sing, the guitar chops the &s, congas and claves click like little corals; in the middle the reef answers the
claves with claps (call and response).

  bars   section    lvl  intensity  what happens
  0-3    intro       0   .4 -> .45  steel pan alone on the hook, claves, soft congas
  4-7    groove      1   .5         kit (kick 1 & 3, rim 2 & 4) + calypso bass + guitar chops + congas + shaker
  8-15   A1          1   .55        steel pan tune
  16-23  B1          2   .85        the clap-along hook: marimba + steel pan in thirds, claps, cowbell, tambourine
  24-31  A2          1   .6         flute takes the tune, steel pan answers, vibes bubbles
  32-39  B2          2   .9
  40-43  coral break 0   .45        claves call, claps answer, bass on 1, soft congas
  44-51  bridge      1   .65 -> .8  marimba sails over A minor - E minor - F - C, flute pads
  52-59  B3          2   1.0        everyone, flute on top
  60-62  outro       1   .55 -> .4
  63     end         1

Run:  python3 render.py monster_band/sea2_a
"""
from engine import Song, midi, GMH
import instruments as I
import master
import rooms
from songs.monster_band._sea import Sea, latin_kit
from songs.monster_band._forest import hand_perc
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 86
LOOP = ['C', 'F', 'G7', 'C']
A = ['C', 'C F', 'G7', 'G7 C', 'C', 'C7 F', 'G7', 'C']
B = ['F', 'C', 'G7', 'C', 'F', 'C Am', 'Dm7 G7', 'C']
BRIDGE = ['Am', 'Em', 'F', 'C', 'Dm7', 'G7', 'Em7 A7', 'Dm7 G7']
F = Form([('intro', LOOP), ('groove', LOOP), ('A1', A), ('B1', B), ('A2', A), ('B2', B), ('coral', LOOP),
          ('bridge', BRIDGE), ('B3', B), ('outro', LOOP[:3]), ('end', ['C'])],
         levels={'intro': 0, 'groove': 1, 'A1': 1, 'B1': 2, 'A2': 1, 'B2': 2, 'coral': 0, 'bridge': 1, 'B3': 2,
                 'outro': 1, 'end': 1},
         ramps={'intro': (.4, .45), 'groove': (.5, .5), 'A1': (.55, .55), 'B1': (.85, .85), 'A2': (.6, .6),
                'B2': (.9, .9), 'coral': (.45, .45), 'bridge': (.65, .8), 'B3': (1.0, 1.0), 'outro': (.55, .4),
                'end': (.45, .45)})
N = F.N
assert N == 64, N

A_MEL = ['E5:.5 G5:.5 -:.25 G5:.25 A5:.5 G5:.5 E5:.5 C5:1', 'D5:.5 E5:.5 -:.25 F5:.25 A5:.5 C6:1 A5:1',
         'B5:.5 A5:.5 -:.25 G5:.25 F5:.5 D5:1 B4:1', 'D5:.5 F5:.5 -:.25 E5:.25 D5:.5 C5:2',
         'E5:.5 G5:.5 -:.25 G5:.25 C6:.5 B5:.5 G5:.5 E5:1', 'Bb5:.5 G5:.5 -:.25 E5:.25 C5:.5 A5:1 F5:1',
         'G5:.5 F5:.5 -:.25 E5:.25 D5:.5 B4:.5 D5:.5 F5:1', 'E5:1.5 -:.5 -:1 A4:.5 C5:.5']
A2_ANSWER = {3: '-:3 E6:.5 G6:.5', 7: '-:2 G5:.5 A5:.5 B5:.5 C6:.5'}
B_MEL = ['A5:.75 A5:.25 -:.5 A5:.5 C6:.5 A5:.5 F5:1', 'G5:.75 G5:.25 -:.5 G5:.5 E5:.5 C5:.5 E5:1',
         'F5:.75 F5:.25 -:.5 F5:.5 A5:.5 G5:.5 F5:.5 D5:.5', 'E5:2 -:1 G5:.5 A5:.5',
         'C6:.75 C6:.25 -:.5 C6:.5 D6:.5 C6:.5 A5:1', 'G5:.75 E5:.25 -:.5 C5:.5 E5:.5 A5:1 C6:.5',
         'D6:.5 C6:.5 A5:.5 F5:.5 G5:.5 B5:.5 D6:.5 F6:.5', 'E6:2 -:2']
BRIDGE_MEL = ['A4:.5 C5:.5 E5:.5 A5:.5 G5:.5 E5:.5 C5:1', 'B4:.5 E5:.5 G5:.5 B5:.5 A5:.5 G5:.5 E5:1',
              'F5:.5 A5:.5 C6:.5 A5:.5 G5:.5 F5:.5 E5:.5 F5:.5', 'E5:1.5 G5:.5 C6:2',
              'D5:.5 F5:.5 A5:.5 C6:.5 A5:.5 F5:.5 D5:1', 'B4:.5 D5:.5 F5:.5 G5:.5 B5:1 G5:1',
              'G5:.5 E5:.5 B4:.5 D5:.5 C#5:.5 E5:.5 G5:.5 A5:.5', 'F5:.5 D5:.5 A4:.5 C5:.5 B4:.5 D5:.5 F5:.5 G5:.5']
check_bars(A_MEL, A2_ANSWER, B_MEL, BRIDGE_MEL)

S = Song('sea2-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.0, title='Coral Clap-Along')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -2.5
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Scala Milan Opera Hall', predelay=0.014), 0.45)
RENDER = {'master': master.chain(glue=1.6, tape=0.25, warmth=2.5, air=2.0, width=1.06, mid=-3)}
S.part('drums', I.virtuosity_kit(), db=-3, verb=0.08)
S.part('bass', I.electric_bass(), db=-1, verb=0.03, hp=30)
S.part('gtr', I.guitar('clean', body='black'), db=-12, pan=-0.35, verb=0.12, hp=180, peq=[(2600, -3, 1)])
S.part('steel', GMH(114, bright=(1500, 6500), release=0.8, seed=114), db=-6, pan=0.2, verb=0.24, hp=200, peq=[(2800, -3, 1)])
S.part('marimba', I.marimba(), db=-6, pan=-0.15, verb=0.18, hp=120)
S.part('flute', I.orch('flute', 'sus'), db=-6, pan=0.1, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-9, pan=0.1, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('vib', I.vibraphone(), db=-10, pan=0.3, verb=0.32, hp=180, peq=[(900, -2, 1)])
S.part('perc', latin_kit(), db=-9, pan=0.3, verb=0.1)
S.part('perc2', latin_kit(), db=-15, pan=-0.35, verb=0.1, peq=[(3500, -3, 1)])
S.part('clave', latin_kit(), db=-14, pan=0.12, verb=0.14)
S.part('bell', latin_kit(), db=-17, pan=-0.15, verb=0.1)
S.part('clap', hand_perc(), db=-15, pan=-0.05, verb=0.16)

P = Sea(S, seed=521, key_pc=0, minor=False)
C_MAJ = [(x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
P.scale = C_MAJ


def kit(k, x, big=False, fill=False, crash=False):
    n = []
    h = lambda t, a, v, ms=0, sd=2.0: n.append((t + P.ms(ms) + P.jit(sd), .25, a, P.vel('drums', v, x, .4)))
    h(0, 'kick', 96); h(2, 'kick', 84)
    if big and k % 2 == 1:
        h(3.5, 'kick', 62)
    h(1, 'rim' if big else 'side', 88 if big else 92, 3); h(3, 'rim' if big else 'side', 92 if big else 96, 3)
    for j in range(8):
        h(j * .5, 'hh_34' if big and j % 2 else 'hh', 66 if j % 2 == 0 else 54, -2 if j % 2 else 0, 1.5)
    if crash:
        h(0, 'crash', 80)
    if fill:
        n = [q for q in n if q[0] < 2.9 or q[2] == 'kick']
        for t, a, v in ((3, 'tom_hi', 72), (3.25, 'tom_hi', 66), (3.5, 'tom_lo', 80), (3.75, 'tom_lo', 74)):
            h(t, a, v)
    S.add('drums', n, bar=k)


def calypso_bass(k, spec, nxt, x):
    cs = spec.split()
    def root(c):
        pc, _ = parse(c)
        return 28 + ((pc - 28) % 12)
    r1, r2 = root(cs[0]), root(cs[-1])
    n = []
    def note(t, p, d, v):
        n.append((t + P.ms(2) + P.jit(3), d, p, P.vel('bass', v, x, .4)))
    note(0, r1, .75, 92)
    note(1.5, r1 + 7, .4, 64)
    note(2, r2, .75, 84)
    note(3, r2 + 12 if r2 + 12 <= 50 else r2, .4, 70)
    if nxt:
        rn = root(nxt.split()[0])
        note(3.5, rn - 1 if rn - 1 >= 28 else rn + 1, .4, 62)
    S.add('bass', n, bar=k)


def chops(k, spec, x, base=66):
    """Calypso guitar: down on 1, chops on the &s (lighter than the kick/rim on the beats)."""
    cs = spec.split()
    n = []
    for t, down, v in ((0, 1, base + 4), (.5, 0, base - 10), (1.5, 0, base), (2, 1, base - 4), (2.5, 0, base - 8), (3.5, 0, base)):
        c = cs[-1] if t >= 2 else cs[0]
        pc, iv = parse(c)
        vc = sorted({55 + ((pc + q - 55) % 12) for q in iv[:3]} | {67 + ((pc - 67) % 12)})
        strings = vc if down else list(reversed(vc))[:3]
        vv = P.vel('gtr', v, x, .35)
        for j, p in enumerate(strings):
            n.append((t + j * P.ms(8) + P.ms(3) + P.jit(3), .2, p, max(1, vv - 2 * j)))
    S.add('gtr', n, bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'B3')
    # ---------------- percussion
    if sec == 'intro':
        P.congas(k, 'soft', x)
        P.clave(k, x)
    elif sec == 'coral':     # claves call (bar 1, 3), claps answer (bar 2, 4)
        P.congas(k, 'soft', x)
        if i % 2 == 0:
            S.add('clave', [(t + P.jit(1.5), .25, 'clave', P.vel('clave', v, x, .3)) for t, v in ((0, 96), (1, 84), (1.5, 76), (2, 88), (3, 92))], bar=k)
        else:
            S.add('clap', [(t + P.jit(2), .25, 'clap', P.vel('clap', v, x, .3)) for t, v in ((0, 92), (1, 86), (1.5, 78), (2, 90), (3, 96), (3.5, 70))], bar=k)
        S.add('drums', [(0, .25, 'kick', P.vel('drums', 88, x))], bar=k)
    elif sec == 'end':
        S.add('drums', [(0, .25, 'kick', 100), (0, .25, 'crash', 80)], bar=k)
        S.add('perc', [(0, .25, 'conga', 90)], bar=k)
    else:
        kit(k, x, big=big, fill=last_of_sec or i == 7, crash=first and sec != 'outro')
        P.congas(k, 'tumbao', x)
        P.shaker(k, x, sixteenth=big or sec == 'bridge')
        if sec != 'outro':
            P.clave(k, x)
        if big:
            P.cowbell(k, x)
            S.add('clap', [(1 + P.ms(3) + P.jit(2), .25, 'clap', P.vel('clap', 92, x, .3)),
                           (3 + P.ms(3) + P.jit(2), .25, 'clap', P.vel('clap', 96, x, .3))], bar=k)
            S.add('perc2', [(t, .25, 'guiro_s', P.vel('perc2', 60, x)) for t in (1, 3)], bar=k)
    # ---------------- bass + guitar
    if sec == 'intro':
        if i == 3:
            S.add('bass', [(3.5, .4, midi('G1'), P.vel('bass', 70, x))], bar=k)
    elif sec == 'coral':
        pc, _ = parse(ch)
        S.add('bass', [(0, 1.2, 28 + ((pc - 28) % 12), P.vel('bass', 88, x))], bar=k)
    elif sec == 'end':
        S.add('bass', [(0, 3, midi('C2'), 96)], bar=k)
    else:
        calypso_bass(k, ch, nxt, x)
        chops(k, ch, x, base=72 if big else 64)
    # ---------------- tunes
    if sec == 'intro':
        P.line('steel', B_MEL[i], k, base=64, inten=x, late_ms=3, breath=False)
    if sec == 'A1':
        P.line('steel', A_MEL[i], k, base=76, inten=x, late_ms=3, breath=False)
    if sec == 'A2':
        P.line('flute', A_MEL[i], k, base=74, inten=x, late_ms=8, scoop=.2, stac_part='flute_s')
        if i in A2_ANSWER:
            P.line('steel', A2_ANSWER[i], k, base=68, inten=x, late_ms=3, breath=False)
        if i % 2 == 1:
            P.bubbles(k, ch, x * 0.8)
    if big:
        notes = P.line('marimba', B_MEL[i], k, base=74, inten=x, late_ms=2, breath=False, cap=84, played=True)
        harm = P.harmonize(notes)
        S.add('steel', [(t + P.ms(4) + P.jit(3), d * .9, p, max(1, min(100, v + 4))) for t, d, p, v in harm], bar=k)
        if sec == 'B3':
            S.add('flute', [(t + P.ms(8) + P.jit(4), d * .9, p, min(100, v + 6)) for t, d, p, v in notes if d > .5], bar=k)
            S.add('flute_s', [(t + P.ms(8) + P.jit(4), d * .9, p, min(98, v + 4)) for t, d, p, v in notes if d <= .5], bar=k)
    if sec == 'bridge':
        P.line('marimba', BRIDGE_MEL[i], k, base=72 + 2 * i, inten=x, late_ms=2, breath=False, cap=84)
        pc, iv = parse(ch.split()[0])
        S.add('flute', [(P.ms(20), 3.6, 72 + ((pc + iv[1] - 72) % 12), P.vel('flute', 60, x, .3))], bar=k)
    if sec == 'outro':
        P.bubbles(k, ch, x)
        P.line('steel', ['E5:.5 G5:.5 -:.25 G5:.25 A5:.5 G5:.5 E5:.5 C5:1', 'A5:2 F5:2', 'G5:2 B5:1 D6:1'][i], k,
               base=66, inten=x, late_ms=3, breath=False)
    if sec == 'end':
        for p, part, v in (('C6', 'steel', 84), ('E5', 'marimba', 80), ('G5', 'vib', 70), ('C6', 'flute', 76)):
            S.add(part, [(0, 3, midi(p), v)], bar=k)

ring(S, ['vib'])
cap(S, {'drums': 110, 'bass': 110, 'flute': 100, 'flute_s': 98, 'perc': 106, 'perc2': 96, 'clave': 100, 'bell': 100,
        'marimba': 84, 'steel': 100, 'clap': 104, 'gtr': 96})
