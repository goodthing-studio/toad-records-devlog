"""Monster Band 泡泡海底 4（番外）「狂欢节的暗号」：「Carnival Cipher」 — 96 BPM, E minor, 4/4 (samba feel, straight 16ths).

Written in the spirit of the level's old licensed track (Kevin MacLeod's Carnivale Intrigue: 95 BPM, minor key, a
samba-ish groove of percussion, bass, organ and horns, a little mysterious, with a pile of street drummers coming in
heavy later on). Our own tunes and form: a secret carnival under the sea - an agogo bell and the vibes whisper the
password, the flute sneaks a minor tune, the horns answer with the hook, and in the second half the street drummers
(surdos, caixa, tamborim, agogo, ganza, whistle) take over.

  bars   section    lvl  intensity  what happens
  0-3    intro       0   .4         the password: agogo pattern, vibes cipher motif, soft surdo on 2 & 4
  4-11   groove      1   .5         samba bass, percussive organ, surdos, ganza, hats + rim
  12-19  A1          1   .55 -> .6  flute tune (minor, sneaky)
  20-27  B1          2   .85        horn hook (trumpet + trombone + flute), caixa 16ths
  28-31  inter       1   .55        organ riff
  32-39  A2          1   .6 -> .65  muted trumpet tune, flute answers
  40-47  B2          2   .9
  48-51  whisper     0   .4 -> .5   only the password: agogo, vibes, surdo
  52-59  batucada    2   .95        the street drummers: surdos on every beat, caixa, tamborim, whistle calls,
                                    bass ostinato, organ stabs
  60-67  B3          2   1.0        the hook over the full batucada
  68-70  outro       1   .6 -> .45
  71     end         2

Run:  python3 render.py monster_band/sea4_a
"""
import glob, os
from engine import Song, midi, GMH, Kit, Sampler, one_shots, LIBS
import instruments as I
import master
import rooms
from songs.monster_band._sea import Sea, latin_kit
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 96
VAMP = ['Em7', 'A7', 'Em7', 'B7']
A = ['Em7', 'A7', 'Em7', 'A7', 'Cmaj7', 'B7', 'Em7', 'F#m7b5 B7']
B = ['Am7', 'D7', 'Gmaj7', 'Cmaj7', 'Am7', 'B7', 'Em7', 'B7']
BAT = ['Em7', 'Em7', 'A7', 'A7', 'Em7', 'Em7', 'B7', 'B7']
F = Form([('intro', VAMP), ('groove', VAMP * 2), ('A1', A), ('B1', B), ('inter', VAMP), ('A2', A), ('B2', B),
          ('whisper', VAMP), ('bat', BAT), ('B3', B), ('outro', VAMP[:3]), ('end', ['Em7'])],
         levels={'intro': 0, 'groove': 1, 'A1': 1, 'B1': 2, 'inter': 1, 'A2': 1, 'B2': 2, 'whisper': 0, 'bat': 2,
                 'B3': 2, 'outro': 1, 'end': 2},
         ramps={'intro': (.4, .4), 'groove': (.5, .5), 'A1': (.55, .6), 'B1': (.85, .85), 'inter': (.55, .55),
                'A2': (.6, .65), 'B2': (.9, .9), 'whisper': (.4, .5), 'bat': (.95, .95), 'B3': (1.0, 1.0),
                'outro': (.6, .45), 'end': (.9, .9)})
N = F.N
assert N == 72, N

A_MEL = ['B4:.5 E5:.5 G5:.75 F#5:.25 E5:.5 D5:.5 B4:1', '-:.5 C#5:.5 E5:.5 G5:.5 F#5:1.5 -:.5',
         'B4:.5 E5:.5 G5:.75 A5:.25 B5:.5 A5:.5 G5:1', 'E5:.5 F#5:.5 G5:.5 E5:.5 C#5:1.5 -:.5',
         'G5:.5 C6:.5 B5:.75 G5:.25 E5:.5 G5:.5 B5:1', 'A5:.5 F#5:.5 D#5:.5 F#5:.5 B4:1.5 -:.5',
         'E5:.5 G5:.5 B5:.75 A5:.25 G5:.5 F#5:.5 E5:1', 'A5:.5 C6:.5 E5:.5 A5:.5 D#5:1 F#5:1']
A2_ANSWER = {1: '-:3 B5:.5 A5:.5', 3: '-:3 C#6:.5 E6:.5', 5: '-:3 D#6:.5 F#6:.5'}
B_MEL = ['C6:.5 C6:.5 -:.5 B5:.5 A5:.5 E5:.5 -:1', 'F#5:.5 A5:.5 -:.5 C6:.5 B5:.5 A5:.5 F#5:1',
         'B5:.5 B5:.5 -:.5 A5:.5 G5:.5 D5:.5 -:1', 'E5:.5 G5:.5 B5:.5 E6:1 D6:.5 B5:1',
         'C6:.5 C6:.5 -:.5 B5:.5 A5:.5 C6:.5 -:.5 E6:.5', 'D#6:1 C6:.5 B5:.5 A5:.5 F#5:.5 D#5:1',
         'E5:.5 G5:.5 B5:.5 D6:.5 E6:1 B5:1', 'A5:.5 F#5:.5 D#5:.5 F#5:.5 B5:2']
CIPHER = ['E6:.25 G6:.25 B6:.5 -:1 F#6:.25 E6:.25 -:1.5', '-:2 C#6:.25 E6:.25 G6:.5 -:1',
          'E6:.25 G6:.25 B6:.5 -:1 A6:.25 G6:.25 -:1.5', '-:2 D#6:.25 F#6:.25 A6:.5 -:1']
RIFF = ['E4:.75 G4:.25 -:.5 B4:.5 D5:.5 B4:.5 -:1', 'C#5:.75 E5:.25 -:.5 G4:.5 A4:1 -:1',
        'E4:.75 G4:.25 -:.5 B4:.5 E5:.5 D5:.5 -:1', 'D#5:.75 F#5:.25 -:.5 A4:.5 B4:1 -:1']
check_bars(A_MEL, A2_ANSWER, B_MEL, CIPHER, RIFF)

S = Song('sea4-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.0, title='Carnival Cipher')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -2.5
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Scala Milan Opera Hall', predelay=0.014), 0.42)
RENDER = {'master': master.chain(glue=1.7, tape=0.3, warmth=2.5, air=2.0, width=1.06, mid=-3)}
HORN_EQ = [(900, -4, 0.7), (2600, -3, 1)]


def whistle():
    fs = sorted(glob.glob(os.path.join(LIBS, 'virtuosity-drums/Samples/perc/mid/whistle/*.wav')))
    short = [(os.path.relpath(f, LIBS), 'a', i) for i, f in enumerate(fs) if 'Short' in f]
    long_ = [(os.path.relpath(f, LIBS), 'a', i) for i, f in enumerate(fs) if 'Long' in f]
    return Kit({'apito': (Sampler(one_shots(short), ring=0.6, vel_curve=1.0), 0),
                'apito_long': (Sampler(one_shots(long_), ring=1.5, vel_curve=1.0), 0)})


S.part('drums', I.virtuosity_kit(), db=-4, verb=0.08)
S.part('surdo', I.taiko_kit(), db=-4, pan=0, verb=0.12, hp=35)
S.part('bass', I.electric_bass(), db=-1, verb=0.02, hp=30)
S.part('organ', GMH(17, bright=(1000, 5000), release=0.25, seed=17), db=-12, pan=-0.3, verb=0.2, hp=160, peq=[(1000, -2, 1)])
S.part('tpt', I.orch('trumpet', 'sus'), db=-9, pan=0.15, verb=0.22, hp=220, peq=HORN_EQ)
S.part('tpt_s', I.orch('trumpet', 'stac'), db=-9, pan=0.15, verb=0.22, hp=220, peq=HORN_EQ)
S.part('mute', I.orch('trumpet', 'harmon'), db=-13, pan=0.1, verb=0.35, hp=250, peq=[(2400, -5, 1)])
S.part('bone_s', I.orch('trombone', 'stac'), db=-10, pan=-0.15, verb=0.22, hp=90, peq=HORN_EQ)
S.part('flute', I.orch('flute', 'sus'), db=-6, pan=0.05, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-9, pan=0.05, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('vib', I.vibraphone(), db=-9, pan=0.3, verb=0.38, hp=180, peq=[(900, -2, 1)])
S.part('perc', latin_kit(), db=-10, pan=0.3, verb=0.1)
S.part('perc2', latin_kit(), db=-15, pan=-0.35, verb=0.1, peq=[(3500, -3, 1)])
S.part('bell', latin_kit(), db=-14, pan=-0.2, verb=0.14)
S.part('apito', whistle(), db=-20, pan=0.25, verb=0.3, lp=6000)

P = Sea(S, seed=741, key_pc=4, minor=True)
E_MIN = [(4 + x) % 12 for x in (0, 2, 3, 5, 7, 9, 10)]
P.scale = E_MIN


def hit(part, k, items, x, spread=.4):
    S.add(part, [(t + P.jit(2), .25, a, P.vel(part, v, x, spread)) for t, a, v in items], bar=k)


def surdos(k, x, full=False):
    """Surdo 1 (low 'don') on 2 and 4 - the samba's marking beat; surdo 2 ('dok') on 1 and 3; a 3rd-surdo
    pickup in the full batucada."""
    items = [(0, 'dok', 74), (1, 'don', 92), (2, 'dok', 70), (3, 'don', 96)]
    if full:
        items += [(1.75, 'dok', 58), (2.5, 'dok', 62), (3.5, 'dok', 56)]
    hit('surdo', k, items, x)


def agogo(k, x):
    hit('bell', k, [(0, 'agogo_lo', 84), (.5, 'agogo_hi', 60), (1, 'agogo_hi', 70), (1.75, 'agogo_lo', 56),
                    (2, 'agogo_hi', 78), (2.5, 'agogo_hi', 58), (3, 'agogo_lo', 74), (3.5, 'agogo_hi', 56)], x)


def caixa(k, x, soft=False):
    acc = {0: 84, 1: 70, 2: 80, 3: 72}
    items = []
    for j in range(16):
        t = j * .25
        v = acc[int(t)] if (t % 1) == 0 else (54 if (t % 1) == .5 else 34)
        items.append((t, 'snare', v - (14 if soft else 0)))
    hit('drums', k, items, x)


def kit_light(k, x, fill=False, crash=False):
    items = [(1, 'side', 84), (3, 'side', 88)] + [(j * .5, 'hh', 62 if j % 2 == 0 else 40) for j in range(8)]
    if crash:
        items.append((0, 'crash', 76))
    if fill:
        items = [q for q in items if q[0] < 2.9] + [(3, 'tom_hi', 72), (3.25, 'tom_hi', 66), (3.5, 'tom_lo', 80), (3.75, 'tom_lo', 76)]
    hit('drums', k, items, x)


def tamborim(k, x):
    hit('perc', k, [(0, 'slap', 86), (.5, 'slap', 62), (.75, 'slap', 70), (1.5, 'slap', 64), (2, 'slap', 84),
                    (2.75, 'slap', 66), (3, 'slap', 80), (3.5, 'slap', 62)], x)


def samba_bass(k, chord, nxt, x):
    pc, iv = parse(chord.split()[0])
    r = 28 + ((pc - 28) % 12)
    pc2, _ = parse(chord.split()[-1])
    r2 = 28 + ((pc2 - 28) % 12)
    five = lambda q: q + 7 if q + 7 <= 47 else q - 5
    n = [(0, r, .6, 96), (.75, r, .2, 60), (1, five(r), .6, 84), (1.75, five(r), .2, 58),
         (2, r2, .6, 92), (2.75, r2, .2, 60), (3, five(r2), .6, 84)]
    if nxt:
        pn, _ = parse(nxt.split()[0])
        rn = 28 + ((pn - 28) % 12)
        n.append((3.75, rn + 1 if rn + 1 <= 47 else rn - 1, .2, 62))
    S.add('bass', [(t + P.ms(2) + P.jit(3), d, p, P.vel('bass', v, x, .4)) for t, p, d, v in n], bar=k)


def organ(k, chord, x, stabs=False):
    cs = chord.split()
    out = []
    pat = [(0, .6, 72), (1.5, .35, 58), (2.5, .35, 62), (3.25, .5, 56)] if not stabs else [(0, .4, 86), (1.5, .3, 70), (2, .4, 82)]
    for t, d, v in pat:
        c = cs[-1] if t >= 2 else cs[0]
        pc, iv = parse(c)
        for p in sorted({60 + ((pc + q - 60) % 12) for q in iv[1:4]}):
            out.append((t + P.ms(4) + P.jit(3), d, p, P.vel('organ', v, x, .35)))
    S.add('organ', out, bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'B3')
    batu = sec in ('bat', 'B3')
    # ---------------- percussion
    if sec in ('intro', 'whisper'):
        agogo(k, x)
        hit('surdo', k, [(1, 'don', 70), (3, 'don', 74)], x)
        P.shaker(k, x * 0.8)
    elif sec == 'end':
        hit('surdo', k, [(0, 'don', 110), (0, 'dok', 100)], x)
        hit('drums', k, [(0, 'crash', 90), (0, 'snare', 100)], x)
        hit('apito', k, [(0, 'apito_long', 90)], x)
    else:
        surdos(k, x, full=batu)
        P.shaker(k, x, sixteenth=True)
        agogo(k, x) if (sec in ('groove', 'inter') or batu) else None
        if big or batu:
            caixa(k, x, soft=sec == 'B1')
            if batu:
                tamborim(k, x)
            if first or (batu and i % 4 == 0):
                hit('drums', k, [(0, 'crash', 84)], x)
        else:
            kit_light(k, x, fill=last_of_sec, crash=first and sec in ('A1', 'A2'))
        if sec == 'bat' and i % 2 == 1:      # the leader's whistle calls the next phrase
            hit('apito', k, [(3, 'apito', 86), (3.5, 'apito', 80)], x)
        if sec == 'bat' and i == 0:
            hit('apito', k, [(0, 'apito_long', 92)], x)
    # ---------------- bass + organ
    if sec in ('intro', 'whisper'):
        if sec == 'intro' and i == 3:
            S.add('bass', [(3.5, .4, midi('B1'), P.vel('bass', 72, x))], bar=k)
        if sec == 'whisper':
            S.add('bass', [(0, 1.6, 28 + ((parse(ch)[0] - 28) % 12), P.vel('bass', 80, x))], bar=k)
    elif sec == 'end':
        S.add('bass', [(0, 3, midi('E1'), 100)], bar=k)
        S.add('organ', [(0, 3, midi(p), 86) for p in ('G4', 'B4', 'D5', 'E5')], bar=k)
    else:
        samba_bass(k, ch, nxt, x)
        organ(k, ch, x, stabs=(sec == 'bat'))
    # ---------------- tunes
    if sec in ('intro', 'whisper'):
        P.line('vib', CIPHER[i % 4], k, base=74, inten=x, late_ms=2, breath=False)
    if sec == 'A1':
        P.line('flute', A_MEL[i], k, base=74, inten=x, late_ms=8, scoop=.25, stac_part='flute_s')
    if sec == 'A2':
        P.line('mute', A_MEL[i], k, base=76, inten=x, late_ms=10, scoop=.3, cap=90)
        if i in A2_ANSWER:
            P.line('flute', A2_ANSWER[i], k, base=70, inten=x, late_ms=10, breath=False, stac_part='flute_s')
    if sec == 'inter':
        P.line('organ', RIFF[i], k, base=82, inten=x, late_ms=3, breath=False)
    if big:
        notes = P.line('tpt', B_MEL[i], k, base=76, inten=x, late_ms=5, scoop=.2, stac_part='tpt_s', cap=90, played=True)
        S.add('bone_s', [(t + P.ms(6) + P.jit(3), d * .9, p - 12, min(90, v - 6)) for t, d, p, v in notes], bar=k)
        S.add('flute_s' if True else 'flute', [(t + P.ms(8) + P.jit(4), d * .9, p, min(96, v + 2)) for t, d, p, v in notes if d <= .5], bar=k)
        S.add('flute', [(t + P.ms(8) + P.jit(4), d * .9, p, min(98, v + 4)) for t, d, p, v in notes if d > .5], bar=k)
    if sec == 'bat' and i % 2 == 0:
        P.line('vib', CIPHER[(i // 2) % 4], k, base=86, inten=x, late_ms=2, breath=False)

ring(S, ['vib'])
cap(S, {'drums': 108, 'surdo': 110, 'bass': 110, 'organ': 92, 'tpt': 90, 'tpt_s': 90, 'mute': 90, 'bone_s': 90,
        'flute': 100, 'flute_s': 98, 'vib': 92, 'perc': 104, 'perc2': 96, 'bell': 96, 'apito': 96})
