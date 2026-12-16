"""Monster Band 静音城堡 1「门外的月亮」：「Moon at the Gate」 — 116 BPM, F major (trio in B-flat), 4/4, straight 8ths.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Merry Go Slower: a comic, playful ragtime
for solo piano at 119 BPM - a strong tune over heavy stride bass chords, a middle part of quick finger-work
running up and down the keys, the opening tune back at the end and a flourish to finish). Our own rag: the band
tiptoes up to the castle gate under the moon. Ragtime form (intro, A, B, A, trio, break, A, coda); the piano
leads, the castle's little band joins in strain by strain.

  bars   section     lvl  intensity  what happens
  0-3    intro        0   .2 -> .3   pendulum clock, celesta moon, piano octaves walking up to the dominant
  4-19   A strain     1   .5 -> .6   ragtime piano alone (stride + syncopated tune); tuba joins on bar 12
  20-35  B strain     2   .8 -> .88  D minor, the bats: runs up and down, xylophone flutters, snare, pizzicato
  36-43  A (half)     1   .6         the tune again, clarinet a third below
  44-51  trio 1       1   .5 -> .6   B-flat, a singing tune, pizzicato after-beats, clock ticking
  52-59  trio 2       2   .85 -> .9  the trio tune big: xylophone octave, press rolls, tuba
  60-63  moon break   0   .25 -> .4  stop-time: clock, celesta, soft bass - holding our breath at the gate
  64-79  A last       2   1.0        everyone, xylophone on the tune
  80-82  coda         2   1.0        the flourish: a run up the keys
  83     end          2              stab

CC0 recordings (Salamander grand, VSCO tuba / clarinet / pizzicato, VCSL xylophone / woodblock, Virtuosity kit)
plus GM celesta through GMH.  Run:  python3 render.py monster_band/castle1_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._castle import Castle, clock, celesta

BPM = 116
INTRO = ['F', 'D7', 'G7', 'C7']
A = ['F', 'D7', 'Gm', 'C7', 'F', 'F7', 'Bb', 'Bbm6', 'F', 'D7', 'G7', 'C7', 'F A7', 'Dm F7', 'Bb C7', 'F']
B = ['Dm', 'A7', 'Dm', 'A7', 'Dm', 'Gm', 'A7', 'Dm A7', 'Bb', 'F', 'G7', 'C7', 'Dm', 'Gm C7', 'F', 'C7']
TRIO = ['Bb', 'Bb', 'F7', 'F7', 'F7', 'F7', 'Bb', 'Bb7', 'Eb', 'Ebm6', 'Bb', 'G7', 'C7', 'F7', 'Bb', 'F7']
MOON = ['Bb', 'Gm7', 'C7sus', 'C7']
CODA = ['F', 'Bb Bbm6', 'F C7']
PLAN = ([('intro', c) for c in INTRO] + [('A', c) for c in A] + [('B', c) for c in B] + [('Ahalf', c) for c in A[8:]]
        + [('trio1', c) for c in TRIO[:8]] + [('trio2', c) for c in TRIO[8:]] + [('moon', c) for c in MOON]
        + [('Alast', c) for c in A] + [('coda', c) for c in CODA] + [('end', 'F')])
LEVEL = {'intro': 0, 'A': 1, 'B': 2, 'Ahalf': 1, 'trio1': 1, 'trio2': 2, 'moon': 0, 'Alast': 2, 'coda': 2, 'end': 2}
RAMP = {'intro': (.2, .3), 'A': (.5, .62), 'B': (.8, .88), 'Ahalf': (.6, .6), 'trio1': (.5, .6), 'trio2': (.85, .9),
        'moon': (.25, .4), 'Alast': (1.0, 1.0), 'coda': (1.0, 1.0), 'end': (1.0, 1.0)}
N = len(PLAN)
assert N == 84, N


def start_of(k):
    s = PLAN[k][0]
    while k > 0 and PLAN[k - 1][0] == s:
        k -= 1
    return k


def intensity(k):
    s = PLAN[k][0]
    a, b = RAMP[s]
    st = start_of(k)
    n = 1
    while st + n < N and PLAN[st + n][0] == s:
        n += 1
    return a + (b - a) * ((k - st) / max(1, n - 1))


INTRO_RH = ['A4:.5 C5:1 A4:.5 F4:2', 'F#4:.5 A4:1 C5:.5 D5:2', 'B4:.5 D5:1 F5:.5 G5:2',
            'E5:.5 D5:.5 C5:.5 Bb4:.5 G4:.5 E4:.5 C4:1']
A_RH = ['A4:.5 C5:1 A4:.5 F5:.5 E5:.5 F5:1', 'F#5:.5 A5:1 F#5:.5 D5:.5 C5:.5 A4:1',
        'G4:.5 Bb4:1 D5:.5 G5:1 F5:.5 D5:.5', 'E5:.5 G5:1 E5:.5 C5:1 -:1',
        'A4:.5 C5:1 A4:.5 F5:.5 G5:.5 A5:1', 'C6:.5 A5:1 F5:.5 Eb5:1 C5:1',
        'D5:.5 F5:1 D5:.5 Bb4:.5 C5:.5 D5:1', 'Db5:.5 F5:1 Db5:.5 G5:2',
        'A5:.5 C6:1 A5:.5 F5:.5 E5:.5 F5:1', 'F#5:.5 A5:1 C6:.5 D6:1 C6:.5 A5:.5',
        'B5:.5 D6:1 B5:.5 G5:.5 F5:.5 D5:1', 'E5:.5 G5:.5 Bb5:.5 G5:.5 E5:.5 C5:.5 Bb4:.5 G4:.5',
        'A4:.5 C5:1 F5:.5 C#5:.5 E5:1 G5:.5', 'F5:.5 A5:1 F5:.5 Eb5:.5 C5:1 A4:.5',
        'D5:.5 F5:.5 Bb5:1 E5:.5 G5:.5 Bb5:1', 'A5:1 F5:.5 C5:.5 F4:1 -:1']
B_RH = ['D5:.5 E5:.5 F5:.5 A5:.5 D6:1 A5:.5 F5:.5', 'E5:.5 C#5:.5 E5:.5 G5:.5 A5:1 -:1',
        'F5:.5 G5:.5 A5:.5 D6:.5 F6:1 D6:.5 A5:.5', 'G5:.25 A5:.25 G5:.25 F5:.25 E5:.5 C#5:.5 A4:1 -:1',
        'A4:.5 D5:.5 F5:.5 A5:.5 C6:.5 A5:.5 F5:.5 D5:.5', 'Bb4:.5 D5:.5 G5:.5 Bb5:.5 D6:1 Bb5:.5 G5:.5',
        'C#6:.5 Bb5:.5 A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 C#5:.5', 'D5:1 F5:.5 A5:.5 E5:1 -:1',
        'D6:.5 C6:.5 Bb5:.5 F5:.5 D5:1 F5:1', 'C6:.5 A5:.5 F5:.5 C5:.5 A4:1 C5:1',
        'B4:.5 D5:.5 F5:.5 G5:.5 B5:1 G5:.5 F5:.5', 'E5:.25 F5:.25 G5:.25 A5:.25 Bb5:.5 G5:.5 E5:.5 C5:.5 Bb4:1',
        'A5:.5 F5:1 A5:.5 D6:1 A5:.5 F5:.5', 'G5:.5 Bb5:.5 D6:.5 Bb5:.5 E5:.5 G5:.5 Bb5:.5 C6:.5',
        'A5:.5 C6:.5 F6:.5 C6:.5 A5:.5 F5:.5 C5:.5 A4:.5', 'G4:.5 Bb4:.5 C5:.5 E5:.5 G5:.5 Bb5:.5 C6:1']
FLUTTER = {3: '-:2 A6:.25 G6:.25 F6:.25 E6:.25 C#6:.25 E6:.25 A6:.5',     # bats: xylophone bursts in the B strain
           7: '-:2 E6:.25 F6:.25 G6:.25 A6:.25 C#7:.5 -:.5',
           11: '-:2 C6:.25 D6:.25 E6:.25 F6:.25 G6:.25 Bb6:.25 C7:.5',
           15: '-:2 C6:.25 E6:.25 G6:.25 Bb6:.25 C7:.5 -:.5'}
TRIO_RH = ['D5:1.5 F5:.5 D5:1 Bb4:1', 'C5:.5 D5:1 F5:.5 Bb5:2', 'A5:1.5 G5:.5 F5:1 Eb5:1', 'C5:.5 Eb5:1 F5:.5 A5:2',
           'C6:1.5 A5:.5 F5:1 Eb5:1', 'D5:.5 Eb5:1 F5:.5 C5:2', 'D5:1.5 F5:.5 Bb5:1 D6:1', 'C6:.5 Bb5:1 Ab5:.5 F5:2',
           'G5:1.5 Bb5:.5 G5:1 Eb5:1', 'Gb5:1.5 Bb5:.5 Gb5:1 C5:1', 'F5:.5 D5:1 Bb4:.5 D5:1 F5:1', 'B4:.5 D5:1 F5:.5 G5:2',
           'E5:1.5 G5:.5 Bb5:1 G5:1', 'A5:.5 C6:1 A5:.5 Eb5:2', 'D5:.5 F5:.5 Bb5:1 F5:1 D5:1', 'C5:.5 Eb5:.5 F5:.5 A5:.5 C6:2']
MOON_CEL = ['D6:1 F6:1 Bb6:2', 'D6:1 G6:1 Bb6:2', 'C6:1 F6:1 G6:2', 'E6:1 G6:1 Bb6:1 C7:1']
CODA_RH = ['A5:.5 C6:1 A5:.5 F6:1 C6:1', 'D6:.5 F6:.5 Bb5:1 Db6:.5 F6:.5 Bb5:1',
           'F4:.25 A4:.25 C5:.25 F5:.25 A5:.25 C6:.25 F6:.5 E6:.5 G5:.5 Bb5:.5 C6:.5']

S = Song('castle1-a', BPM, 4, N, [LEVEL[s] for s, _ in PLAN], lead=0.3, tail=4.0, title='Moon at the Gate')
S.dyn = {0: -4.0, 1: -2.0, 2: 0.0}
IR = rooms.blend(rooms.ir('French 18th Century Salon'), rooms.ir('St Nicolaes Church', predelay=0.016), 0.35)
RENDER = {'master': master.chain(glue=1.6, tape=0.3, warmth=2.0, air=2.0, width=1.05, mid=-3)}
S.part('piano', I.grand_piano(), db=-2, pan=-0.05, verb=0.16, hp=40, peq=[(900, -2, 0.9)])
S.part('tuba', I.orch('tuba', 'stac'), db=-6, pan=0.1, verb=0.2, hp=30)
S.part('drums', I.virtuosity_kit(), db=-6, verb=0.12)
S.part('clock', clock(), db=-9, pan=0.2, verb=0.3)
S.part('cel', celesta(), db=-9, pan=0.3, verb=0.42, peq=[(3000, -3, 1)])
S.part('xylo', I.xylophone(), db=-10, pan=0.28, verb=0.22, lp=7500, peq=[(3000, -3, 1)])
S.part('pizz', I.violins_pizz(), db=-11, pan=-0.3, verb=0.28, peq=[(3000, -2, 1.0)])
S.part('clar', I.orch('clarinet', 'sus'), db=-9, pan=-0.2, verb=0.3, hp=150)
S.part('clar_s', I.orch('clarinet', 'stac'), db=-12, pan=-0.2, verb=0.3, hp=150)

P = Castle(S, seed=523, key_pc=5)
F_MAJ = [(5 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
D_MIN = [(2 + x) % 12 for x in (0, 2, 3, 5, 7, 9, 10)]
BB_MAJ = [(10 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]

for k, (sec, ch) in enumerate(PLAN):
    nsec = PLAN[k + 1][0] if k + 1 < N else None
    x = intensity(k)
    i = k - start_of(k)
    last_of_sec = nsec != sec
    P.scale = BB_MAJ if sec.startswith('trio') else (D_MIN if sec == 'B' else F_MAJ)
    full = sec in ('B', 'trio2', 'Alast', 'coda')
    # ---------------- left hand (+ tuba)
    if sec in ('intro', 'moon'):
        P.stride(k, ch, x, kind='soft')
    elif sec == 'end':
        P.stride(k, ch, x, kind='end', tuba='tuba')
    else:
        tuba = 'tuba' if full or (sec == 'A' and i >= 8) or sec == 'Ahalf' else None
        P.stride(k, ch, x, tuba=tuba)
    # ---------------- right hand
    if sec == 'intro':
        P.rh('piano', INTRO_RH[i], k, base=62, inten=x, octave=True)
    elif sec in ('A', 'Alast'):
        notes = P.rh('piano', A_RH[i], k, base=84, inten=x)
        if sec == 'Alast':
            S.add('xylo', [(t + P.ms(3) + P.jit(3), d, p + 12, min(96, v - 10)) for t, d, p, v in notes], bar=k)
    elif sec == 'Ahalf':
        notes = P.rh('piano', A_RH[8 + i], k, base=82, inten=x, octave=False, third=True)
        S.add('clar', [(t + P.ms(8) + P.jit(4), d * .9, p - 12, min(92, v - 10)) for t, d, p, v in notes if d >= 1], bar=k)
        S.add('clar_s', [(t + P.ms(8) + P.jit(4), d * .9, p - 12, min(90, v - 10)) for t, d, p, v in notes if d < 1], bar=k)
    elif sec == 'B':
        notes = P.rh('piano', B_RH[i], k, base=88, inten=x, octave=(i % 4 != 3))
        if i < 8 and i % 4 != 3:
            S.add('xylo', [(t + P.ms(2) + P.jit(3), d, p + 12, min(92, v - 14)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
        if i in FLUTTER:
            P.music_box('xylo', FLUTTER[i], k, base=84, inten=x)
    elif sec.startswith('trio'):
        notes = P.rh('piano', TRIO_RH[(0 if sec == 'trio1' else 8) + i], k, base=78 if sec == 'trio1' else 90, inten=x,
                     octave=(sec == 'trio2'), third=(sec == 'trio1'))
        if sec == 'trio1':
            counter = ['-:2 F4:1 D4:1', '-:2 Bb3:1 D4:1', '-:2 A3:1 C4:1', '-:2 Eb4:1 C4:1',
                       '-:2 F4:1 A4:1', '-:2 C4:1 A3:1', '-:2 F4:1 D4:1', '-:2 Ab4:1 F4:1'][i]
            P.line('clar', counter, k, base=70, inten=x, late_ms=12, breath=False)
        else:
            S.add('xylo', [(t + P.ms(3) + P.jit(3), d, p + 12, min(94, v - 12)) for t, d, p, v in notes if d <= 1], bar=k)
    elif sec == 'moon':
        P.music_box('cel', MOON_CEL[i], k, base=74, inten=x)
    elif sec == 'coda':
        P.rh('piano', CODA_RH[i], k, base=94, inten=x, octave=(i < 2))
        if i == 2:
            S.add('xylo', [(2 + j * .25 + P.jit(2), .25, p, 90) for j, p in enumerate((midi('F6'), midi('A6'), midi('C7'), midi('F7')))], bar=k)
    elif sec == 'end':
        S.add('piano', [(P.ms(3), 2.5, midi(p), 104) for p in ('A4', 'C5', 'F5', 'A5', 'C6', 'F6')], bar=k)
        S.add('xylo', [(0, 1, midi('F6'), 92)], bar=k)
    # ---------------- colour: clock, celesta, pizz, drums
    if sec in ('intro', 'moon'):
        P.clock(k, x)
        if sec == 'intro':
            P.music_box('cel', ['F6:2 A6:2', 'F#6:2 A6:2', 'G6:2 B6:2', 'G6:1 E6:1 C6:2'][i], k, base=66, inten=x)
    if sec == 'trio1':
        P.clock(k, x, every=2)
        P.pizz(k, ch, x)
    if sec in ('B', 'trio2', 'Alast'):
        P.pizz(k, ch, x)
    if sec in ('B', 'Alast', 'coda'):
        P.drums(k, 'march', x, fill=last_of_sec or i % 8 == 7)
    elif sec == 'trio2':
        P.drums(k, 'press' if i % 2 == 1 else 'march', x, fill=last_of_sec)
    elif sec == 'end':
        P.drums(k, 'end', x)
    if sec == 'A' and i == 15:
        P.drums(k, 'march', x * 0.7, fill=True)

CAP = {'piano': 110, 'tuba': 90, 'xylo': 92, 'drums': 104, 'cel': 84}
for _n, _c in CAP.items():
    S.parts[_n]['notes'] = [(t, d, p, min(_c, v)) for t, d, p, v in S.parts[_n]['notes']]
