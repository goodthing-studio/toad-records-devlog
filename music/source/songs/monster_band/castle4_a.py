"""Monster Band 静音城堡 4（番外）「回家的路」：「The Road Home」 — 126 BPM, G major, 4/4, straight 8ths.

Written in the spirit of the level's old licensed track (Kevin MacLeod's On My Way: 126 BPM, major key, a bright,
calm, steady groove of bass, guitar, flutes, clarinets, vibraphone and drums that stays out of the way and fades at
the end). Our own tunes and form: the band walks home from the castle at dawn. A clean guitar picking 8ths, flutes and
clarinets in close harmony, vibes, a light pop kit, and the castle's woodwinds (bassoon) and celesta waving goodbye.

  bars   section    lvl  intensity   what happens
  0-7    intro       1   .45        guitar arpeggios + vibes, kick on 1 and 3, pedal hats
  8-15   A1          1   .55        flute tune, clarinets hold soft chords, side-stick groove
  16-23  B1          2   .8         flute + clarinet hook in thirds, snare backbeat, shaker
  24-31  A2          1   .6         vibes tune, flute counter-line
  32-39  B2          2   .85
  40-47  bridge      0   .4 -> .5   calm: guitar, vibes arpeggios, clarinet long notes, soft pulse
  48-55  woodwinds   1   .6 -> .75  clarinet, flute and bassoon as a little choir, new tune
  56-63  B3          2   .95
  64-71  B4          2   1.0        celesta sparkles on top, glock on the hook
  72-79  outro       1   .55 -> .3  back to the intro, fading home
  80     end         1

Run:  python3 render.py monster_band/castle4_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._castle import Castle, celesta
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 126
LOOP = ['Gmaj7', 'Cmaj7', 'Em7', 'D7sus D7']
A = ['G', 'Bm7', 'Cmaj7', 'D', 'G', 'Em7', 'Am7', 'D7']
B = ['Cmaj7', 'D', 'Bm7', 'Em7', 'Am7', 'D', 'G Em7', 'Am7 D7']
BRIDGE = ['Cmaj7', 'Bm7', 'Am7', 'Gmaj7', 'Cmaj7', 'Bm7', 'Am7', 'D7sus']
WW = ['Em7', 'Cmaj7', 'G', 'D', 'Em7', 'Cmaj7', 'Am7', 'D7']
F = Form([('intro', LOOP * 2), ('A1', A), ('B1', B), ('A2', A), ('B2', B), ('bridge', BRIDGE), ('ww', WW), ('B3', B),
          ('B4', B), ('outro', LOOP * 2), ('end', ['G'])],
         levels={'intro': 1, 'A1': 1, 'B1': 2, 'A2': 1, 'B2': 2, 'bridge': 0, 'ww': 1, 'B3': 2, 'B4': 2, 'outro': 1, 'end': 1},
         ramps={'intro': (.45, .45), 'A1': (.55, .55), 'B1': (.8, .8), 'A2': (.6, .6), 'B2': (.85, .85),
                'bridge': (.4, .5), 'ww': (.6, .75), 'B3': (.95, .95), 'B4': (1.0, 1.0), 'outro': (.55, .3),
                'end': (.35, .35)})
N = F.N
assert N == 81, N

A_MEL = ['B4:.5 D5:.5 G5:1 F#5:.5 G5:.5 D5:1', 'F#5:1 D5:.5 B4:.5 A4:2', 'G4:.5 C5:.5 E5:1 D5:.5 E5:.5 B4:1',
         'A4:1.5 F#4:.5 D5:2', 'B4:.5 D5:.5 G5:1 A5:.5 B5:.5 G5:1', 'B5:1 G5:.5 E5:.5 D5:2',
         'C5:.5 E5:.5 A5:1 G5:.5 E5:.5 C5:1', 'D5:1.5 C5:.5 A4:1 F#4:1']
A2_COUNTER = {1: '-:2 D6:1 C#6:1', 3: '-:2 F#6:1 E6:1', 5: '-:2 B5:1 A5:1', 7: '-:2 C6:1 A5:1'}
B_MEL = ['E5:.5 G5:.5 B5:1 A5:.5 G5:.5 E5:1', 'F#5:.5 A5:.5 D6:1 C6:.5 A5:.5 F#5:1', 'D5:.5 F#5:.5 B5:1 A5:.5 F#5:.5 D5:1',
         'E5:1.5 G5:.5 B5:2', 'C6:.5 B5:.5 A5:1 E5:.5 G5:.5 A5:1', 'D6:1 A5:.5 F#5:.5 A5:2',
         'B5:.5 A5:.5 G5:1 E5:.5 F#5:.5 G5:1', 'A5:1 C6:1 A5:.5 F#5:.5 D5:1']
WW_MEL = ['G4:1 B4:1 E5:2', 'E5:1 D5:1 B4:2', 'D5:1.5 B4:.5 G4:1 B4:1', 'A4:2 F#4:2',
          'G4:1 B4:1 E5:1 F#5:1', 'G5:1.5 E5:.5 C5:2', 'A4:1 C5:1 E5:1 G5:1', 'F#5:2 -:2']
check_bars(A_MEL, A2_COUNTER, B_MEL, WW_MEL)

S = Song('castle4-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.5, title='The Road Home')
S.dyn = {0: -4.5, 1: -2.0, 2: 0.0}   # v1: the bridge was as loud as level 1
S.master_presence = -2.0
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Musikvereinsaal', predelay=0.012), 0.45)
RENDER = {'master': master.chain(glue=1.5, tape=0.25, warmth=2.0, air=2.0, width=1.07, mid=-3)}
W_EQ = [(1000, -2, 1), (2800, -3, 1)]
S.part('drums', I.virtuosity_kit(), db=-3, verb=0.1)
S.part('bass', I.electric_bass(), db=-1, verb=0.03, hp=30)
S.part('gtr', I.guitar('clean', body='green'), db=-9, pan=-0.3, verb=0.18, hp=150, peq=[(2600, -2, 1)])
S.part('flute', I.orch('flute', 'sus'), db=-5, pan=0.12, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-8, pan=0.12, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('clar', I.orch('clarinet', 'sus'), db=-7, pan=-0.12, verb=0.26, hp=150, peq=W_EQ)
S.part('clar_s', I.orch('clarinet', 'stac'), db=-10, pan=-0.12, verb=0.26, hp=150, peq=W_EQ)
S.part('pads', I.orch('clarinet', 'sus'), db=-14, pan=-0.3, verb=0.35, hp=150, peq=W_EQ)
S.part('bsn', I.orch('bassoon', 'sus'), db=-8, pan=0.2, verb=0.26, hp=50)
S.part('vib', I.vibraphone(), db=-8, pan=0.28, verb=0.3, hp=180, peq=[(900, -2, 1)])
S.part('cel', celesta(), db=-12, pan=0.3, verb=0.4, peq=[(3000, -3, 1)])
S.part('glock', I.glock(), db=-18, pan=-0.3, verb=0.35, lp=5500, peq=[(3000, -4, 1)])
S.part('perc', I.vcsl_perc(), db=-15, pan=-0.3, verb=0.1)

P = Castle(S, seed=1367, key_pc=7)
G_MAJ = [(7 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
P.scale = G_MAJ


def kit(k, kind, x, fill=False, crash=False):
    n = []
    h = lambda t, a, v, ms=0, sd=2.0: n.append((t + P.ms(ms) + P.jit(sd), .25, a, P.vel('drums', v, x, .4)))
    if kind == 'soft':
        h(0, 'kick', 80); h(2, 'kick', 74); h(1, 'side', 72, 1); h(3, 'side', 76, 1)   # v1: foot hats alone, beats 2 and 4 read 0.2
    elif kind == 'A':
        h(0, 'kick', 92); h(2, 'kick', 88)
        h(1, 'side', 92, 1); h(3, 'side', 96, 1)
        for j in range(8):
            h(j * .5, 'hh', 62 if j % 2 == 0 else 40, -1 if j % 2 else 0, 1.5)
    elif kind == 'B':
        h(0, 'kick', 100); h(2, 'kick', 96)
        if k % 2:
            h(2.5, 'kick', 64)
        h(1, 'snare', 96, 1); h(3, 'snare', 100, 1)   # v1 blind beat error 16 ms
        for j in range(8):
            h(j * .5, 'hh', 70 if j % 2 == 0 else 48, -1 if j % 2 else 0, 1.5)
    if crash:
        h(0, 'crash', 82)
    if fill:
        n = [q for q in n if q[0] < 2.9 or q[2] == 'kick']
        for t, a, v in ((3, 'tom_hi', 74), (3.25, 'tom_hi', 70), (3.5, 'tom_lo', 84), (3.75, 'tom_lo', 80)):
            h(t, a, v)
    S.add('drums', n, bar=k)


def arps(k, spec, x, base=62):
    cs = spec.split()
    n = []
    shape = (0, 2, 1, 3, 2, 1, 3, 2) if k % 2 == 0 else (0, 1, 2, 3, 1, 2, 3, 1)
    for j, s in enumerate(shape):
        t = j * .5
        c = cs[-1] if t >= 2 else cs[0]
        pc, iv = parse(c)
        tones = sorted({55 + ((pc + q - 55) % 12) for q in iv[:4]})
        while len(tones) < 4:
            tones.append(tones[len(tones) - 3] + 12)
        n.append((t + P.ms(3) + P.jit(4), .9, tones[s], P.vel('gtr', base + (8 if j % 2 == 0 else 0), x, .4)))
    S.add('gtr', n, bar=k)


def bass(k, spec, nxt, x):
    cs = spec.split()
    def r(c):
        pc, _ = parse(c)
        return 31 + ((pc - 31) % 12)
    pat = [(0, r(cs[0]), .9, 96), (1.5, r(cs[0]), .4, 66), (2, r(cs[-1]), .9, 92), (3, r(cs[-1]) + 7, .45, 72)]
    if nxt:
        rn = r(nxt.split()[0])
        pat.append((3.5, rn + (2 if rn + 2 <= 50 else -1), .4, 66))
    S.add('bass', [(t + P.ms(2) + P.jit(3), d, p if p <= 50 else p - 12, P.vel('bass', v, x, .4)) for t, p, d, v in pat], bar=k)


def pads(k, spec, x, v=52):
    pc, iv = parse(spec.split()[0])
    S.add('pads', [(P.ms(15) + j * P.ms(20), 3.8, p, P.vel('pads', v, x, .3))
                   for j, p in enumerate(sorted({60 + ((pc + q - 60) % 12) for q in iv[1:3]}))], bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'B3', 'B4')
    # ---------------- drums & shaker
    if sec in ('intro', 'bridge', 'outro'):
        kit(k, 'soft', x, fill=(sec == 'intro' and i == 7))
    elif sec == 'end':
        S.add('drums', [(0, .25, 'kick', 90), (0, .25, 'crash', 76)], bar=k)
    else:
        kit(k, 'B' if big else 'A', x, fill=last_of_sec or i == 7, crash=first)
    if big or sec == 'ww':
        S.add('perc', [(j * .5 + P.jit(2), .25, 'shk_dn' if j % 2 == 0 else 'shk_up', P.vel('perc', 62 if j % 2 == 0 else 44, x)) for j in range(8)], bar=k)
    # ---------------- bass + guitar + pads
    if sec == 'end':
        S.add('bass', [(0, 3, midi('G1'), 92)], bar=k)
        S.add('gtr', [(P.ms(j * 10), 3, midi(p), 76) for j, p in enumerate(('G3', 'D4', 'G4', 'B4', 'D5'))], bar=k)
    else:
        if sec in ('bridge',):
            pc, _ = parse(ch.split()[0])
            S.add('bass', [(0, 1.8, 31 + ((pc - 31) % 12), P.vel('bass', 80, x)), (2, 1.8, 31 + ((pc - 31) % 12) + 7, P.vel('bass', 66, x))], bar=k)
        elif not (sec == 'intro' and i < 4) and not (sec == 'outro' and i >= 6):
            bass(k, ch, nxt, x)
        arps(k, ch, x, base=58 if sec in ('bridge', 'outro') else 64)
        if sec in ('A1', 'bridge'):
            pads(k, ch, x)
    # ---------------- tunes
    if sec in ('intro', 'outro') and i % 2 == 1:
        pc, iv = parse(ch.split()[0])
        S.add('vib', [(j * .5 + P.jit(3), 1.0, 67 + ((pc + iv[j % len(iv)] - 67) % 12) + (12 if j >= 3 else 0), P.vel('vib', 58 + 4 * j, x, .3)) for j in range(5)], bar=k)
    if sec == 'A1':
        P.line('flute', A_MEL[i], k, base=72, inten=x, late_ms=8, scoop=.2, stac_part='flute_s')
    if sec == 'A2':
        P.line('vib', A_MEL[i], k, base=78, inten=x, late_ms=2, breath=False, oct=1)
        if i in A2_COUNTER:
            P.line('flute', A2_COUNTER[i], k, base=66, inten=x, late_ms=10, breath=False)
    if big:
        notes = P.line('flute', B_MEL[i], k, base=76, inten=x, late_ms=6, scoop=.2, stac_part='flute_s', played=True)
        harm = P.harmonize(notes)
        S.add('clar', [(t + P.ms(8) + P.jit(4), d * .92, p, max(1, v - 6)) for t, d, p, v in harm if d > .5], bar=k)
        S.add('clar_s', [(t + P.ms(8) + P.jit(4), d * .9, p, max(1, v - 6)) for t, d, p, v in harm if d <= .5], bar=k)
        if sec in ('B2', 'B3', 'B4'):
            S.add('vib', [(t + P.jit(3), d, p, min(86, v - 10)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
        if sec == 'B4':
            S.add('glock', [(t + P.jit(3), d, p + 12, min(80, v - 16)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
            P.music_box('cel', ['G6:.5 B6:.5 D7:1 -:2', '-:2 F#6:.5 A6:.5 D7:1'][i % 2], k, base=64, inten=x)
    if sec == 'bridge':
        pc, iv = parse(ch.split()[0])
        S.add('vib', [(j * .5 + P.jit(3), 1.2, 67 + ((pc + iv[j % len(iv)] - 67) % 12) + (12 if j >= 4 else 0), P.vel('vib', 54 + 3 * j, x, .3)) for j in range(8)], bar=k)
    if sec == 'ww':
        notes = P.line('clar', WW_MEL[i], k, base=72 + 2 * i, inten=x, late_ms=12, played=True)
        S.add('flute', [(t + P.ms(14) + P.jit(4), d * .95, p, max(1, v - 10)) for t, d, p, v in P.harmonize(notes, below=False)], bar=k)   # a third above
        pc, _ = parse(ch)
        S.add('bsn', [(P.ms(10), 1.8, 43 + ((pc - 43) % 12), P.vel('bsn', 70, x)), (2 + P.ms(10), 1.8, 43 + ((pc - 43) % 12) + 7, P.vel('bsn', 62, x))], bar=k)
    if sec == 'end':
        for p, part, v in (('G5', 'flute', 72), ('D5', 'clar', 68), ('B5', 'vib', 66), ('G6', 'cel', 60)):
            S.add(part, [(0, 3, midi(p), v)], bar=k)

ring(S, ['vib'], 2.0)   # v1: dampers still ticked at 1 beat
cap(S, {'drums': 108, 'bass': 108, 'gtr': 96, 'flute': 100, 'flute_s': 98, 'clar': 98, 'clar_s': 96, 'pads': 70,
        'bsn': 86, 'vib': 92, 'cel': 80, 'glock': 76, 'perc': 90})
