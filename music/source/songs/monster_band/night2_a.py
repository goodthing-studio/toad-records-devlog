"""Monster Band 沉睡雪山 2「极光在摇摆」：「Aurora Sway」 — 98 BPM, G major, 4/4, straight 8ths.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Fuzzball Parade: 98 BPM, major key, a
bouncy, bright groove of cellos, violas and drums - short bowed strings chugging, beat 1 leaning, an even, happy
energy). Our own tunes and form: the northern lights sway over the sleeping mountain. The cello section sings the
verse, violins take the chorus, violas chop 2 and 4 with a bounce on the & of 4, a plucked bass walks, brushes in the
verses and sticks in the choruses; vibraphone and glockenspiel shimmer like the aurora.

  bars   section   lvl  intensity   what happens
  0-3    intro      0   .35 -> .4   aurora shimmer (vibes + glock), soft violin pad, brush pulse
  4-7    groove     1   .5          plucked bass, viola chops, brushes
  8-15   A1         1   .55 -> .6   cellos sing the tune
  16-23  B1         2   .85         violins sing, violas a third below, sticks + tambourine-free bright kit
  24-27  inter      1   .55         pizzicato dance
  28-35  C          1   .6 -> .7    vibraphone tune over new changes, cellos hold long notes
  36-43  A2         1   .6 -> .65   cellos again, vibes answer
  44-51  B2         2   .9
  52-57  sway       0   .35 -> .45  the aurora sways: pads, vibes arpeggios, soft brush pulse
  58-59  build      1   .55 -> .8
  60-67  B3         2   1.0         everyone, glock on the tune
  68-71  outro      1   .5 -> .3
  72     end        1

CC0 recordings (VSCO string sections, Meatbass, Big Rusty drums, VCSL vibes, VSCO glock).
Run:  python3 render.py monster_band/night2_a
"""
import os
from engine import Song, midi, Sampler
import instruments as I
import master
import rooms
from songs.monster_band._snow import Snow
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 98
LOOP = ['G', 'Em7', 'C', 'D7']
A = ['G', 'G Bm', 'C', 'C D', 'G', 'Em7', 'Am7', 'D7']
B = ['C', 'D', 'Bm7', 'Em7', 'C', 'D', 'G Em7', 'Am7 D7']
C = ['Em7', 'Bm7', 'C', 'G', 'Am7', 'Bm7', 'C', 'D7sus D7']
SWAY = ['Cmaj7', 'Bm7', 'Am7', 'G', 'Cmaj7', 'D7sus']
F = Form([('intro', LOOP), ('groove', LOOP), ('A1', A), ('B1', B), ('inter', LOOP), ('C', C), ('A2', A), ('B2', B),
          ('sway', SWAY), ('build', ['D7sus', 'D7']), ('B3', B), ('outro', LOOP), ('end', ['G'])],
         levels={'intro': 0, 'groove': 1, 'A1': 1, 'B1': 2, 'inter': 1, 'C': 1, 'A2': 1, 'B2': 2, 'sway': 0, 'build': 1,
                 'B3': 2, 'outro': 1, 'end': 1},
         ramps={'intro': (.35, .4), 'groove': (.5, .5), 'A1': (.55, .6), 'B1': (.85, .85), 'inter': (.55, .55),
                'C': (.6, .7), 'A2': (.6, .65), 'B2': (.9, .9), 'sway': (.35, .45), 'build': (.55, .8), 'B3': (1.0, 1.0),
                'outro': (.5, .3), 'end': (.4, .4)})
N = F.N
assert N == 73, N

A_MEL = ['B3:.75 A3:.25 G3:.5 B3:.5 D4:1 B3:1', 'C4:.5 B3:.5 A3:.5 G3:.5 F#3:1 D3:1',
         'E3:.75 G3:.25 C4:.5 E4:.5 D4:1 C4:1', 'B3:.5 C4:.5 E4:1 D4:1.5 -:.5',
         'B3:.75 A3:.25 G3:.5 B3:.5 D4:.5 G4:.5 F#4:.5 E4:.5', 'D4:1 B3:.5 G3:.5 E3:1 G3:1',
         'A3:.5 C4:.5 E4:.5 G4:.5 F#4:.5 E4:.5 C4:1', 'D4:1.5 C4:.5 A3:1 F#3:1']
A2_ANSWER = {1: '-:3 F#5:.5 A5:.5', 3: '-:3 F#5:.5 G5:.5', 7: '-:2 A5:.5 C6:.5 D6:1'}
B_MEL = ['E5:1 G5:.5 E5:.5 C5:1 E5:1', 'F#5:1 A5:.5 F#5:.5 D5:1.5 -:.5', 'D5:.5 F#5:.5 A5:1 B5:.5 A5:.5 F#5:1',
         'G5:1.5 F#5:.5 E5:1 B4:1', 'E5:1 G5:.5 E5:.5 C6:1 B5:1', 'A5:1 F#5:.5 A5:.5 D6:1.5 -:.5',
         'B5:.5 A5:.5 G5:1 E5:.5 G5:.5 B5:1', 'A5:1 C6:1 F#5:1 D5:1']
C_MEL = ['G5:.5 B5:.5 E6:1 D6:.5 B5:.5 G5:1', 'F#5:.5 A5:.5 D6:1 B5:.5 A5:.5 F#5:1', 'E5:.5 G5:.5 C6:1 B5:.5 G5:.5 E5:1',
         'D5:1 G5:1 B5:2', 'C6:.5 B5:.5 A5:.5 E5:.5 G5:1 A5:1', 'D6:.5 B5:.5 F#5:.5 A5:.5 B5:2',
         'E6:.5 D6:.5 C6:.5 G5:.5 E5:1 G5:1', 'G5:1 A5:1 F#5:2']
check_bars(A_MEL, A2_ANSWER, B_MEL, C_MEL)


def cello_pizz():
    """VSCO cello pizz without the three takes with a recorded string slap (see docs/songwriting.md)."""
    bad = ('pizzT_C3_v2_RR1', 'pizzT_C3_v1_RR2', 'pizzT_B1_v1_RR2')
    regs = [r for r in I.cellos_pizz().regions if not os.path.basename(r.path).startswith(bad)]
    return Sampler(regs, kind='oneshot', ring=2.2, vel_curve=1.3)


S = Song('night2-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.5, title='Aurora Sway')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -2.5
IR = rooms.blend(rooms.ir('Masonic Lodge'), rooms.ir('Musikvereinsaal', predelay=0.014), 0.45)
RENDER = {'master': master.chain(glue=1.5, tape=0.25, warmth=2.0, air=2.0, width=1.07, mid=-3)}
STR_EQ = [(2800, -5, 0.9), (6500, -3, 0.7)]
S.part('drums', I.big_rusty_kit('brushes'), db=-3, verb=0.1, peq=[(3500, -3, 0.9)])
S.part('sticks', I.big_rusty_kit('sticks'), db=-4, verb=0.1, peq=[(3500, -3, 0.9)])
S.part('bass', I.upright_bass(), db=-1, verb=0.05, hp=35)
S.part('cello', I.cellos_sus(), db=-3, pan=-0.15, verb=0.25, hp=60, peq=[(1000, -2, 0.8)])
S.part('cpizz', cello_pizz(), db=-6, pan=-0.2, verb=0.22, hp=60)
S.part('viola', I.violas_sus(), db=-9, pan=0.25, verb=0.22, hp=150, peq=STR_EQ)
S.part('vln', I.violins_sus(), db=-6, pan=0.15, verb=0.28, hp=220, lp=8000, peq=STR_EQ)
S.part('pad', I.violins_sus(), db=-16, pan=-0.3, verb=0.45, hp=300, lp=6500, peq=STR_EQ)
S.part('vpizz', I.violins_pizz(), db=-11, pan=0.3, verb=0.25, peq=[(3000, -3, 1)])
S.part('vib', I.vibraphone(), db=-8, pan=0.3, verb=0.35, hp=180, peq=[(900, -2, 1)])
S.part('glock', I.glock(), db=-18, pan=-0.3, verb=0.45, lp=5500, peq=[(3000, -4, 1)])

P = Snow(S, seed=829, key_pc=7, minor=False)
G_MAJ = [(7 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
P.scale = G_MAJ


def sticks(k, x, fill=False, crash=False):
    n = []
    h = lambda t, a, v, ms=0, sd=2.0: n.append((t + P.ms(ms) + P.jit(sd), .25, a, P.vel('sticks', v, x, .4)))
    h(0, 'kick', 100); h(2, 'kick', 88)
    if k % 2 == 1:
        h(2.5, 'kick', 66)
    h(1, 'snare', 96, 3); h(3, 'snare', 100, 3)
    for j in range(8):
        h(j * .5, 'hh', 72 if j % 2 == 0 else 46, -2 if j % 2 else 0, 1.5)
    if crash:
        h(0, 'crash', 84)
    if fill:
        n = [q for q in n if q[0] < 2.9 or q[2] == 'kick']
        for t, a, v in ((3, 'snare', 74), (3.25, 'tom_hi', 76), (3.5, 'tom_lo', 86), (3.75, 'tom_lo', 80)):
            h(t, a, v)
    S.add('sticks', n, bar=k)


def chops(k, spec, x, base=78):
    """Violas: short bows on 2 and 4 and a bounce on the & of 4."""
    cs = spec.split()
    n = []
    for t, v, d in ((1, base, .35), (3, base + 4, .35), (3.5, base - 14, .25)):
        c = cs[-1] if t >= 2 else cs[0]
        pc, iv = parse(c)
        for p in sorted({55 + ((pc + q - 55) % 12) for q in iv[:3]})[:3]:
            n.append((t + P.ms(4) + P.jit(3), d, p, P.vel('viola', v, x, .4)))
    S.add('viola', n, bar=k)


def pizz_bass(k, spec, nxt, x, walk=False):
    cs = spec.split()
    def r(c):
        pc, _ = parse(c)
        return 31 + ((pc - 31) % 12)
    r1, r2 = r(cs[0]), r(cs[-1])
    pat = [(0, r1, .9, 96), (1, r1 + 7, .5, 74), (2, r2, .9, 88), (3, r2 + 7 if not walk else r2 + 4, .5, 72)]
    if nxt:
        rn = r(nxt.split()[0])
        pat.append((3.5, rn + (1 if rn + 1 <= 50 else -1), .4, 66))
    S.add('bass', [(t + P.ms(3) + P.jit(3), d, p, P.vel('bass', v, x, .4)) for t, p, d, v in pat], bar=k)
    S.add('cpizz', [(t + P.ms(4) + P.jit(3), .4, p + 12, P.vel('cpizz', v - 12, x, .4)) for t, p, d, v in pat if (t % 1) == 0], bar=k)


def shimmer(k, spec, x, dense=False):
    cs = spec.split()
    pc, iv = parse(cs[0])
    tones = sorted({79 + ((pc + q - 79) % 12) for q in iv[:4]})
    nv, ng = [], []
    steps = (0, .5, 1, 1.5, 2, 2.5, 3, 3.5) if dense else (0, 1, 2, 3)
    for j, t in enumerate(steps):
        p = tones[j % len(tones)] + (12 if (j // len(tones)) % 2 else 0)
        nv.append((t + P.jit(3), 1.0, p - 12, P.vel('vib', 56 + (6 if (t % 1) == 0 else 0), x, .3)))
        if j % 3 == 0:
            ng.append((t + P.jit(3), 1.0, p, P.vel('glock', 58, x, .3)))
    S.add('vib', nv, bar=k)
    S.add('glock', ng, bar=k)


def pad(k, spec, x, part='pad', v=60):
    pc, iv = parse(spec.split()[0])
    S.add(part, [(P.ms(20) + j * P.ms(30), 3.9, p, P.vel(part, v, x, .3))
                 for j, p in enumerate(sorted({72 + ((pc + q - 72) % 12) for q in iv[1:4]}))], bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'B3')
    # ---------------- drums
    if sec in ('intro', 'sway'):
        P.drums(k, 'snooze', x)
    elif sec == 'build':
        P.drums(k, 'build', x)
    elif sec == 'end':
        P.drums(k, 'hit', x)
    elif big:
        sticks(k, x, fill=last_of_sec or i == 3, crash=first or i == 4)
    else:
        P.drums(k, 'A', x, fill=last_of_sec or i == 7, crash=first and sec in ('A1', 'A2', 'C'))
    # ---------------- bass + chops
    if sec in ('intro', 'sway'):
        if sec == 'sway' or i == 3:
            pc, _ = parse(ch.split()[0])
            S.add('bass', [(0, 3.4, 31 + ((pc - 31) % 12), P.vel('bass', 78, x))], bar=k)
    elif sec == 'end':
        S.add('bass', [(0, 3, midi('G1'), 96)], bar=k)
        S.add('cello', [(0, 3, midi(p), 80) for p in ('G2', 'D3', 'B3')], bar=k)
    elif sec == 'build':
        S.add('bass', [(j * .5 + P.jit(3), .4, midi('D2') + (12 if j % 2 else 0), P.vel('bass', 70 + 4 * j, x)) for j in range(8)], bar=k)
        chops(k, ch, x)
    else:
        pizz_bass(k, ch, nxt, x, walk=big)
        chops(k, ch, x, base=84 if big else 76)
    # ---------------- aurora
    if sec in ('intro', 'sway'):
        shimmer(k, ch, x, dense=(sec == 'sway' and i >= 2))
        pad(k, ch, x)
    elif sec == 'outro':
        shimmer(k, ch, x)
    elif big and i % 2 == 0:
        pad(k, ch, x, v=54)
    # ---------------- tunes
    if sec in ('A1', 'A2'):
        P.line('cello', A_MEL[i], k, base=70, inten=x, late_ms=14, breath=(i % 2 == 1), phrase_bars=2)
        if sec == 'A2' and i in A2_ANSWER:
            P.line('vib', A2_ANSWER[i], k, base=72, inten=x, late_ms=2, breath=False)
    if big:
        notes = P.line('vln', B_MEL[i], k, base=74, inten=x, late_ms=14, scoop=.2, played=True)
        harm = P.harmonize(notes)
        S.add('viola', [(t + P.ms(16) + P.jit(4), d * .92, p, max(1, v - 10)) for t, d, p, v in harm], bar=k)
        if sec == 'B3':
            S.add('glock', [(t + P.jit(3), d, p + 12, min(80, v - 14)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
            S.add('cello', [(t + P.ms(16) + P.jit(4), d * .92, p - 24, max(1, v - 14)) for t, d, p, v in notes if d >= 1], bar=k)
    if sec == 'C':
        P.line('vib', C_MEL[i], k, base=74 + 2 * i, inten=x, late_ms=2, breath=False)
        pc, iv = parse(ch.split()[0])
        S.add('cello', [(P.ms(20), 3.8, 43 + ((pc - 43) % 12), P.vel('cello', 58, x, .3))], bar=k)
    if sec == 'inter':
        pc, iv = parse(ch)
        S.add('vpizz', [(t + P.jit(3), .3, 67 + ((pc + iv[j % len(iv)] - 67) % 12) + (12 if j >= 4 else 0), P.vel('vpizz', 70 + (8 if (t % 1) == 0 else 0), x))
                        for j, t in enumerate((0, .5, 1, 1.5, 2, 2.5, 3, 3.5))], bar=k)
    if sec == 'end':
        S.add('vln', [(0, 3, midi(p), 70) for p in ('B5', 'D6')], bar=k)
        S.add('vib', [(0, 3, midi(p), 70) for p in ('G5', 'B5', 'D6')], bar=k)

ring(S, ['vib'])
cap(S, {'drums': 104, 'sticks': 108, 'bass': 108, 'cello': 100, 'cpizz': 96, 'viola': 92, 'vln': 96, 'pad': 70,
        'vpizz': 90, 'vib': 92, 'glock': 80})
