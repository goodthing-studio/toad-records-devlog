"""Monster Band 静音城堡 2「烛光里的大厅」：「Candlelit Caper」 — 124 BPM, D minor / F major (trio in B-flat), 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Mischief Maker: 125 BPM, a bouncy, driving,
comic court dance of virginal (a small harpsichord), dulcimer, bass, drums and xylophone, every beat even, the
sections swapping loud and soft every eight bars or so). Our own tunes and form: the monsters sneak through the
candle-lit hall. Harpsichord with a busy broken-octave left hand, plucked psaltery as the dulcimer, xylophone,
pizzicato, a tiptoeing bassoon, clarinet in the trio, upright bass and a light stick kit, the pendulum clock.

  bars   section   lvl  intensity   what happens
  0-3    intro      1   .5          harpsichord alone on the sneaky tune's figure, clock ticks
  4-11   A1         1   .55         harpsichord tune, bass, rim + hats, pizzicato after-beats
  12-19  B1         2   .85         xylophone + psaltery tune (F major), full kit, bassoon bass line
  20-23  tiptoe     0   .4          bassoon staccato on the beats, pizzicato, clock: sneaking past the guards
  24-31  A2         1   .6          the psaltery takes the tune, harpsichord comps
  32-39  B2         2   .9
  40-47  trio       1   .6 -> .7    B-flat march: clarinet tune, harpsichord oom-pah, snare on 2 and 4
  48-55  trio big   2   .9          the trio tune on xylophone + clarinet + psaltery, press rolls
  56-59  tiptoe     0   .45
  60-67  A3         1   .7          xylophone tune, harpsichord doubling
  68-75  B3         2   1.0         everyone
  76-79  outro      1   .55 -> .4
  80     end        1

Run:  python3 render.py monster_band/castle2_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._castle import Castle, clock, harpsichord, dulcimer, cello_pizz
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 124
LOOP = ['Dm', 'A7', 'Dm', 'A7']
A = ['Dm', 'A7', 'Dm', 'A7', 'Dm', 'Gm', 'Dm A7', 'Dm']
B = ['F', 'C7', 'F', 'C7', 'Bb', 'F', 'G7 C7', 'F']
TRIO = ['Bb', 'F7', 'F7', 'Bb', 'Bb', 'Eb', 'F7', 'Bb']
TIP = ['Gm', 'A7', 'Dm', 'A7']
F = Form([('intro', LOOP), ('A1', A), ('B1', B), ('tip', TIP), ('A2', A), ('B2', B), ('trio', TRIO), ('trio2', TRIO),
          ('tip2', TIP), ('A3', A), ('B3', B), ('outro', LOOP), ('end', ['Dm'])],
         levels={'intro': 1, 'A1': 1, 'B1': 2, 'tip': 0, 'A2': 1, 'B2': 2, 'trio': 1, 'trio2': 2, 'tip2': 0, 'A3': 1,
                 'B3': 2, 'outro': 1, 'end': 1},
         ramps={'intro': (.5, .5), 'A1': (.55, .55), 'B1': (.85, .85), 'tip': (.4, .4), 'A2': (.6, .6), 'B2': (.9, .9),
                'trio': (.6, .7), 'trio2': (.9, .9), 'tip2': (.45, .45), 'A3': (.7, .7), 'B3': (1.0, 1.0),
                'outro': (.55, .4), 'end': (.5, .5)})
N = F.N
assert N == 81, N

A_MEL = ['D5:.5 F5:.5 A5:.5 F5:.5 D5:.5 -:.5 A4:1', 'C#5:.5 E5:.5 G5:.5 E5:.5 C#5:.5 -:.5 A4:1',
         'D5:.5 F5:.5 A5:.5 D6:.5 C6:.5 A5:.5 F5:1', 'E5:.5 G5:.5 F5:.5 E5:.5 C#5:1 -:1',
         'A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 E5:.5 F5:1', 'G5:.5 Bb5:.5 D6:.5 Bb5:.5 G5:.5 D5:.5 Bb4:1',
         'A4:.5 D5:.5 F5:.5 A5:.5 G5:.5 E5:.5 C#5:.5 E5:.5', 'D5:1 A4:.5 D4:.5 -:2']
B_MEL = ['C5:.5 F5:.5 A5:1 G5:.5 F5:.5 C5:1', 'Bb4:.5 E5:.5 G5:1 F5:.5 E5:.5 C5:1', 'A5:.5 C6:.5 F6:1 E6:.5 D6:.5 C6:1',
         'Bb5:.5 G5:.5 E5:.5 C5:.5 D5:.5 E5:.5 G5:1', 'D6:.5 Bb5:.5 F5:1 D6:.5 C6:.5 Bb5:1', 'A5:.5 F5:.5 C5:1 A5:.5 G5:.5 F5:1',
         'B5:.5 G5:.5 D5:.5 F5:.5 E5:.5 G5:.5 Bb5:.5 C6:.5', 'A5:1 F5:1 -:2']
TRIO_MEL = ['F4:1 Bb4:1 D5:1.5 C5:.5', 'Eb5:1 C5:1 A4:2', 'F4:1 A4:1 C5:1.5 Eb5:.5', 'D5:2 Bb4:2',
            'F5:1 D5:1 Bb4:1.5 D5:.5', 'G5:1 Eb5:1 Bb4:1 G4:1', 'A4:.5 C5:.5 Eb5:.5 F5:.5 A5:1 Eb5:1', 'Bb4:2 -:2']
TIPTOE = ['G2:.5 -:.5 Bb2:.5 -:.5 D3:.5 -:.5 Bb2:.5 -:.5', 'A2:.5 -:.5 C#3:.5 -:.5 E3:.5 -:.5 G3:.5 -:.5',
          'D3:.5 -:.5 F3:.5 -:.5 A3:.5 -:.5 F3:.5 -:.5', 'E3:.5 -:.5 C#3:.5 -:.5 A2:.5 -:.5 -:1']
check_bars(A_MEL, B_MEL, TRIO_MEL, TIPTOE)

S = Song('castle2-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.0, title='Candlelit Caper')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -2.0
IR = rooms.blend(rooms.ir('French 18th Century Salon'), rooms.ir('St Nicolaes Church', predelay=0.016), 0.35)
RENDER = {'master': master.chain(glue=1.6, tape=0.3, warmth=2.0, air=2.0, width=1.06, mid=-3)}
S.part('drums', I.virtuosity_kit(), db=-5, verb=0.12)
S.part('bass', I.upright_bass(), db=-1, verb=0.06, hp=35)
S.part('harpsi', harpsichord(), db=-7, pan=-0.2, verb=0.22, hp=150, lp=7000, peq=[(2800, -3, 1)])
S.part('dulc', dulcimer(), db=-8, pan=0.3, verb=0.24, hp=200, peq=[(3000, -3, 1)])
S.part('xylo', I.xylophone(), db=-11, pan=0.25, verb=0.22, lp=7500, peq=[(3000, -3, 1)])
S.part('pizz', I.violins_pizz(), db=-12, pan=-0.3, verb=0.28, peq=[(3000, -2, 1.0)])
S.part('cpizz', cello_pizz(), db=-8, pan=-0.1, verb=0.25, hp=60)
S.part('bsn', I.orch('bassoon', 'stac'), db=-6, pan=0.12, verb=0.24, hp=50)
S.part('clar', I.orch('clarinet', 'sus'), db=-8, pan=-0.2, verb=0.28, hp=150, peq=[(2800, -3, 1)])
S.part('clar_s', I.orch('clarinet', 'stac'), db=-11, pan=-0.2, verb=0.28, hp=150, peq=[(2800, -3, 1)])
S.part('clock', clock(), db=-10, pan=0.2, verb=0.3)

P = Castle(S, seed=1151, key_pc=2)
D_MIN = [(2 + x) % 12 for x in (0, 2, 3, 5, 7, 9, 10)]
F_MAJ = [(5 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
BB_MAJ = [(10 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]


def broken_lh(k, spec, x, part='harpsi', oompah=False):
    """Harpsichord left hand: broken octaves in 8ths (A/B), or oom-pah (trio)."""
    cs = spec.split()
    n = []
    for j in range(8):
        t = j * .5
        c = cs[-1] if t >= 2 else cs[0]
        pc, iv = parse(c)
        r = 41 + ((pc - 41) % 12)                       # F2..E3
        if oompah:
            if j % 2 == 0:
                p, v = (r if j % 4 == 0 else r + 7 - (12 if r + 7 > 52 else 0)), 72
                n.append((t + P.ms(2) + P.jit(3), .45, p, P.vel(part, v, x, .4)))
            else:
                for q in sorted({53 + ((pc + w - 53) % 12) for w in iv[:3]}):
                    n.append((t + P.ms(3) + P.jit(3), .3, q, P.vel(part, 56, x, .4)))
            continue
        p = r if j % 2 == 0 else r + 12
        if j in (2, 6):
            p = r + 7 if r + 7 <= 52 else r - 5
        n.append((t + P.ms(2) + P.jit(3), .45, p, P.vel(part, 70 if (t % 1) == 0 else 54, x, .4)))
    S.add(part, n, bar=k)


def bass(k, spec, nxt, x):
    cs = spec.split()
    def r(c):
        pc, _ = parse(c)
        return 31 + ((pc - 31) % 12)
    pat = [(0, r(cs[0]), .6, 96), (1, r(cs[0]) + 7, .5, 76), (2, r(cs[-1]), .6, 90), (3, r(cs[-1]) + 7, .5, 74)]
    if nxt:
        rn = r(nxt.split()[0])
        pat[-1] = (3, rn + (2 if rn + 2 <= 50 else -1), .5, 72)
    S.add('bass', [(t + P.ms(2) + P.jit(3), d, p if p <= 50 else p - 12, P.vel('bass', v, x, .4)) for t, p, d, v in pat], bar=k)


def kit(k, x, kind='light', fill=False, crash=False):
    n = []
    h = lambda t, a, v, ms=0, sd=2.0: n.append((t + P.ms(ms) + P.jit(sd), .25, a, P.vel('drums', v, x, .4)))
    if kind == 'light':
        h(0, 'kick', 80); h(2, 'kick', 70)
        h(1, 'rim', 76, 2); h(3, 'rim', 80, 2)
        for j in range(8):
            h(j * .5, 'hh', 58 if j % 2 == 0 else 38, -1 if j % 2 else 0, 1.5)
    elif kind == 'full':
        h(0, 'kick', 96); h(2, 'kick', 84); h(2.5, 'kick', 60)
        h(1, 'snare', 90, 2); h(3, 'snare', 96, 2)
        for j in range(8):
            h(j * .5, 'ride', 70 if j % 2 == 0 else 50, -1 if j % 2 else 0, 1.5)
    elif kind == 'march':
        h(0, 'kick', 88); h(2, 'kick', 80)
        h(1, 'snare', 84, 2); h(3, 'buzz' if k % 2 else 'snare', 84, 2)
    if crash:
        h(0, 'crash', 82)
    if fill:
        n = [q for q in n if q[0] < 2.9 or q[2] == 'kick']
        for t, v in ((3, 66), (3.25, 72), (3.5, 82), (3.75, 90)):
            h(t, 'snare', v, 2)
    S.add('drums', n, bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'B3', 'trio2')
    P.scale = BB_MAJ if sec.startswith('trio') else (F_MAJ if sec.startswith('B') else D_MIN)
    # ---------------- drums, clock
    if sec in ('intro', 'tip', 'tip2'):
        P.clock(k, x)
        if sec == 'intro' and i == 3:
            kit(k, x * .7, kind='light', fill=True)
    elif sec == 'end':
        S.add('drums', [(0, .25, 'kick', 100), (0, .25, 'crash', 84)], bar=k)
    elif sec in ('trio', 'trio2'):
        kit(k, x, kind='march', fill=last_of_sec, crash=first)
        if sec == 'trio':
            P.clock(k, x * .8, every=2)
    else:
        kit(k, x, kind='full' if big else 'light', fill=last_of_sec or i == 7, crash=first and sec != 'outro')
    # ---------------- bass + harpsichord left hand + pizz
    if sec in ('tip', 'tip2'):
        P.line('bsn', TIPTOE[i], k, base=82, inten=x, late_ms=2, breath=False)
        pc, iv = parse(ch)
        S.add('cpizz', [(b + P.jit(2), .3, 43 + ((pc - 43) % 12) + (7 if b % 2 else 0), P.vel('cpizz', 72 if b % 2 == 0 else 62, x)) for b in range(4)], bar=k)
    elif sec == 'end':
        S.add('bass', [(0, 2.5, midi('D2'), 100)], bar=k)
        S.add('harpsi', [(P.ms(j * 12), 2.5, midi(p), 90) for j, p in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'D5'))], bar=k)
    elif sec == 'intro':
        broken_lh(k, ch, x)
    else:
        bass(k, ch, nxt, x)
        broken_lh(k, ch, x, oompah=sec.startswith('trio'))
        if big or sec in ('A1', 'A2', 'A3'):
            P.pizz(k, ch, x)
        if sec.startswith('B'):     # the bassoon doubles the bass line an octave up, staccato
            pc1, _ = parse(ch.split()[0])
            pc2, _ = parse(ch.split()[-1])
            r1, r2 = 43 + ((pc1 - 43) % 12), 43 + ((pc2 - 43) % 12)
            S.add('bsn', [(t + P.ms(4) + P.jit(3), .4, p, P.vel('bsn', v, x)) for t, p, v in
                          ((0, r1, 80), (1, r1 + 7 if r1 + 7 <= 57 else r1 - 5, 66), (2, r2, 76), (3, r2 + 7 if r2 + 7 <= 57 else r2 - 5, 64))], bar=k)
    # ---------------- tunes
    if sec == 'intro':
        P.rh('harpsi', A_MEL[i] if i < 3 else 'D5:1 A4:.5 D4:.5 -:2', k, base=72, inten=x, octave=False)
    if sec == 'A1':
        P.rh('harpsi', A_MEL[i], k, base=84, inten=x, octave=False)
    if sec == 'A2':
        P.rh('dulc', A_MEL[i], k, base=86, inten=x, octave=False)
        P.rh('harpsi', A_MEL[i], k, base=60, inten=x, octave=False, third=True)
    if sec == 'A3':
        notes = P.rh('xylo', A_MEL[i], k, base=84, inten=x, octave=False)
        P.rh('harpsi', A_MEL[i], k, base=74, inten=x, octave=False)
    if sec.startswith('B'):
        P.rh('xylo', B_MEL[i], k, base=82, inten=x, octave=False, cap=94)
        P.rh('dulc', B_MEL[i], k, base=84, inten=x, octave=False, third=True)
        if sec == 'B3':
            P.rh('harpsi', B_MEL[i], k, base=80, inten=x, octave=False)
    if sec == 'trio':
        P.line('clar', TRIO_MEL[i], k, base=72, inten=x, late_ms=10, stac_part='clar_s')
    if sec == 'trio2':
        P.line('clar', TRIO_MEL[i], k, base=84, inten=x, late_ms=8, stac_part='clar_s')
        P.rh('xylo', TRIO_MEL[i], k, base=82, inten=x, octave=False, oct=1, cap=94)
        P.rh('dulc', TRIO_MEL[i], k, base=80, inten=x, octave=False, oct=1)
    if sec == 'outro':
        P.rh('harpsi', A_MEL[i], k, base=70, inten=x, octave=False)
    if sec == 'end':
        S.add('xylo', [(0, 1, midi('D6'), 90)], bar=k)

cap(S, {'drums': 106, 'bass': 108, 'harpsi': 100, 'dulc': 100, 'xylo': 94, 'pizz': 88, 'cpizz': 92, 'bsn': 96,
        'clar': 96, 'clar_s': 94, 'clock': 84})
