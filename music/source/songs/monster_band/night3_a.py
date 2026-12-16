"""Monster Band 沉睡雪山 3（Boss）「小屋的灯还亮着」：「Cabin Light Samba」 — 95 BPM, B minor (B part in D), 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Samba Isobel: 95 BPM, a minor-key jazz
samba of piano, bass and drums - classy, busy 16ths in the comping, a slightly lazy bass, an even, lively energy).
Our own tunes, changes and form: one window in the snowed-in village is still lit, and inside the snow band plays a
jazz samba - piano comping the partido-alto rhythm, plucked bass, sticks + cross-stick, tenor sax and vibes on the
tunes. The Boss (8 bars): a grumpy yeti growls low (bassoon + bass + piano left hand), the band answers bright
(sax + vibes + piano), two bars each; then the victory chorus.

  bars   section   lvl  intensity   what happens
  0-3    intro      0   .35 -> .4   piano alone on the samba comp, shaker
  4-7    groove     1   .5          trio: piano, bass, kick 1 & 3 + cross-stick + 16th hats
  8-15   A1         1   .55 -> .6   tenor sax tune
  16-23  B1         2   .85         piano tune in octaves (D major), vibes a third below, sax answers
  24-31  solo       1   .6 -> .75   vibes solo
  32-39  A2         1   .6 -> .65   sax again, piano fills
  40-47  B2         2   .9
  48-51  hush       0   .35 -> .45  the light flickers: piano, bass long notes, brush-soft kit, glock
  52-53  build      1   .6 -> .85
  54-61  BOSS       2   1.0         yeti growl (bassoon + bass + piano LH) / band answer (sax + vibes + piano)
  62-69  victory    2   .95
  70-73  outro      1   .5 -> .3
  74     end        1

Run:  python3 render.py monster_band/night3_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._snow import Snow
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 95
LOOP = ['Bm9', 'Em9', 'Bm9', 'F#7']
A = ['Bm9', 'Em9', 'C#m7b5 F#7', 'Bm9', 'Gmaj7', 'Em9', 'C#m7b5', 'F#7']
B = ['Dmaj7', 'Bm7', 'Em9', 'A7', 'Dmaj7', 'Gmaj7', 'C#m7b5', 'F#7']
BOSS = ['Bm', 'Bm', 'G', 'G', 'Em', 'Em', 'F#7', 'F#7']
F = Form([('intro', LOOP), ('groove', LOOP), ('A1', A), ('B1', B), ('solo', A), ('A2', A), ('B2', B), ('hush', LOOP),
          ('build', ['F#7', 'F#7']), ('boss', BOSS), ('victory', B), ('outro', LOOP), ('end', ['Bm9'])],
         levels={'intro': 0, 'groove': 1, 'A1': 1, 'B1': 2, 'solo': 1, 'A2': 1, 'B2': 2, 'hush': 0, 'build': 1, 'boss': 2,
                 'victory': 2, 'outro': 1, 'end': 1},
         ramps={'intro': (.35, .4), 'groove': (.5, .5), 'A1': (.55, .6), 'B1': (.85, .85), 'solo': (.6, .75),
                'A2': (.6, .65), 'B2': (.9, .9), 'hush': (.35, .45), 'build': (.6, .85), 'boss': (1.0, 1.0),
                'victory': (.95, .95), 'outro': (.5, .3), 'end': (.4, .4)})
N = F.N
assert N == 75, N

A_MEL = ['-:.5 F#4:.5 B4:.5 C#5:.5 D5:1.5 -:.5', 'B4:.5 G4:.5 F#4:.5 E4:.5 G4:1.5 -:.5',
         'E4:.5 G4:.5 B4:1 A#4:.5 C#5:.5 E5:1', 'D5:1 C#5:.5 B4:.5 F#4:2',
         '-:.5 D4:.5 G4:.5 B4:.5 F#5:1.5 -:.5', 'E5:.5 D5:.5 B4:.5 G4:.5 F#4:1 E4:1',
         'G4:.5 B4:.5 E5:1 D5:.5 C#5:.5 B4:1', 'A#4:1 C#5:.5 E5:.5 F#5:2']
A2_FILL = {1: '-:2.5 B5:.25 D6:.25 F#6:.5 E6:.5', 3: '-:2.5 F#5:.25 A5:.25 B5:1', 5: '-:3 G5:.25 B5:.25 D6:.5',
           7: '-:2.5 C#6:.25 E6:.25 F#6:1'}
B_MEL = ['F#5:1 A5:.5 C#6:.5 A5:1.5 -:.5', 'D5:1 F#5:.5 A5:.5 B5:2', 'G5:.5 B5:.5 D6:.5 F#6:.5 E6:1 B5:1',
         'C#6:1.5 B5:.5 G5:1 E5:1', 'F#5:.5 A5:.5 D6:.5 E6:.5 F#6:1 C#6:1', 'B5:1 D6:.5 B5:.5 F#5:1.5 -:.5',
         'E5:.5 G5:.5 B5:.5 D6:.5 C#6:1 G5:1', 'A#5:1.5 C#6:.5 F#5:2']
B_ANSWER = {1: '-:2.5 F#4:.5 A4:.5 B4:.5', 3: '-:3 E4:.5 G4:.5', 5: '-:2.5 D4:.5 F#4:.5 A4:.5', 7: '-:2 C#4:.5 E4:.5 F#4:1'}
SOLO = ['B4:.5 D5:.5 F#5:.5 A5:.5 C#6:.5 B5:.5 A5:.5 F#5:.5', 'G5:.5 E5:.5 B4:.5 D5:.5 F#5:1 E5:1',
        'E5:.5 G5:.5 B5:.5 G5:.5 A#5:.5 C#6:.5 E6:.5 C#6:.5', 'D6:.5 C#6:.5 B5:.5 F#5:.5 D5:1 -:1',
        '-:.5 B4:.5 D5:.5 F#5:.5 A5:.5 B5:.5 D6:1', 'B5:.5 G5:.5 F#5:.5 E5:.5 D5:.5 B4:.5 G4:1',
        'C#5:.5 E5:.5 G5:.5 B5:.5 D6:.5 B5:.5 G5:.5 E5:.5', 'A#5:.5 C#6:.5 E6:.5 F#6:.5 C#6:1 A#5:1']
GROWL = ['B2:.5 -:.5 B2:.5 D3:.5 -:.5 F#3:.5 F3:.5 F#3:.5', 'G2:.5 -:.5 G2:.5 B2:.5 -:.5 D3:.5 C#3:.5 D3:.5',
         'E2:.5 -:.5 E2:.5 G2:.5 -:.5 B2:.5 A#2:.5 B2:.5', 'F#2:.5 -:.5 F#2:.5 A#2:.5 -:.5 C#3:.5 E3:.5 F#3:.5']
ANSWER = ['F#5:.25 F#5:.25 B5:.5 -:.5 D6:.5 C#6:.5 B5:.5 F#5:1', 'D5:.25 D5:.25 G5:.5 -:.5 B5:.5 A5:.5 G5:.5 D5:1',
          'B4:.25 B4:.25 E5:.5 -:.5 G5:.5 F#5:.5 E5:.5 B4:1', 'C#5:.25 C#5:.25 F#5:.5 -:.5 A#5:.5 C#6:.5 E6:.5 F#6:1']
FLICKER = ['B6:1 -:1 F#6:.5 -:1.5', '-:1 E6:.5 -:1.5 G6:1', 'D6:1 -:1.5 C#7:.5 -:1', '-:2 A#6:1 F#6:1']
check_bars(A_MEL, A2_FILL, B_MEL, B_ANSWER, SOLO, GROWL, ANSWER, FLICKER)

S = Song('night3-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.5, title='Cabin Light Samba')
S.boss_bar = F.first('boss')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -3.0
IR = rooms.blend(rooms.ir('Masonic Lodge'), rooms.ir('Musikvereinsaal', predelay=0.012), 0.4)
RENDER = {'master': master.chain(glue=1.5, tape=0.3, warmth=2.5, air=2.0, width=1.05, mid=-3)}
SAX_EQ = [(1000, -2, 0.8), (2500, -6, 1)]
S.part('drums', I.big_rusty_kit('sticks'), db=-4, verb=0.1, peq=[(3500, -3, 0.9)])
S.part('bass', I.upright_bass(), db=-1, verb=0.05, hp=35)
S.part('piano', I.grand_piano(), db=-6, pan=-0.2, verb=0.18, hp=100, peq=[(800, -2, 1)])
S.part('pmel', I.grand_piano(), db=-4, pan=-0.05, verb=0.18, hp=120, peq=[(800, -2, 1)])
S.part('sax', I.tenor_sax(), db=-4, pan=0.08, verb=0.24, hp=110, lp=7500, peq=SAX_EQ)
S.part('sax_s', I.tenor_sax('Staccato'), db=-7, pan=0.08, verb=0.24, hp=110, lp=7500, peq=SAX_EQ)
S.part('vib', I.vibraphone(), db=-8, pan=0.28, verb=0.3, hp=180, peq=[(900, -2, 1)])
S.part('bsn', I.orch('bassoon', 'stac'), db=-5, pan=-0.12, verb=0.25, hp=50)
S.part('glock', I.glock(), db=-19, pan=0.35, verb=0.45, lp=5500, peq=[(3000, -4, 1)])
S.part('perc', I.vcsl_perc(), db=-16, pan=0.3, verb=0.12)

P = Snow(S, seed=937, key_pc=11, minor=True)
B_MIN = [(11 + x) % 12 for x in (0, 2, 3, 5, 7, 9, 10)]
D_MAJ = [(2 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]

COMP = [[(0, .4, 70), (.75, .25, 56), (1.5, .4, 64), (2.5, .4, 62), (3.25, .5, 58)],
        [(.5, .4, 60), (1.25, .25, 54), (2, .45, 70), (3, .4, 64), (3.5, .4, 56)]]


def samba_comp(k, spec, nxt, x, soft=False):
    cs = spec.split()
    n = []
    for t, d, v in COMP[k % 2]:
        c = cs[-1] if t >= 2 else cs[0]
        if t >= 3.25 and nxt:
            c = nxt.split()[0]
        vc = P.voicing(c, 52, 72)
        vv = P.vel('piano', v - (12 if soft else 0), x, .45)
        for j, p in enumerate(vc):
            n.append((t + P.ms(4) + j * P.ms(4) + P.jit(4), d, p, max(1, vv - 3 * (j == 0))))
    S.add('piano', n, bar=k)


def kit(k, x, fill=False, crash=False, soft=False):
    n = []
    h = lambda t, a, v, ms=0, sd=2.0: n.append((t + P.ms(ms) + P.jit(sd), .25, a, P.vel('drums', v - (16 if soft else 0), x, .4)))
    h(0, 'kick', 96); h(1, 'kick', 62); h(2, 'kick', 90); h(3, 'kick', 62)
    h(.75, 'kick', 46); h(2.75, 'kick', 46)
    for t in ((0, 1.5, 2.5) if k % 2 == 0 else (1, 2, 3.25)):        # cross-stick: a bossa / samba clave
        h(t, 'side', 84, 2)
    for j in range(16):
        t = j * .25
        h(t, 'hh', 62 if (t % 1) == 0 else (44 if (t % .5) == 0 else 28), -1 if j % 2 else 0, 1.5)
    h(1, 'hh_foot', 56); h(3, 'hh_foot', 58)
    if crash:
        h(0, 'crash', 80)
    if fill:
        n = [q for q in n if q[0] < 2.9 or q[2] == 'kick']
        for t, a, v in ((3, 'snare', 70), (3.25, 'snare', 76), (3.5, 'tom_hi', 82), (3.75, 'tom_lo', 86)):
            h(t, a, v)
    S.add('drums', n, bar=k)


def samba_bass(k, spec, nxt, x):
    cs = spec.split()
    def r(c):
        pc, _ = parse(c)
        return 28 + ((pc - 28) % 12)
    r1, r2 = r(cs[0]), r(cs[-1])
    five = lambda q: q + 7 if q + 7 <= 47 else q - 5
    pat = [(0, r1, 1.3, 96), (1.5, five(r1), .4, 66), (2, r2, 1.3, 90), (3.5, five(r2), .4, 64)]   # lazy: long 1 and 3
    if nxt:
        rn = r(nxt.split()[0])
        pat[-1] = (3.5, rn + (1 if rn + 1 <= 47 else -1), .4, 64)
    S.add('bass', [(t + P.ms(6) + P.jit(3), d, p, P.vel('bass', v, x, .4)) for t, p, d, v in pat], bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'victory', 'boss')
    P.scale = D_MAJ if sec in ('B1', 'B2', 'victory') else B_MIN
    # ---------------- drums & shaker
    if sec == 'intro':
        S.add('perc', [(j * .5 + P.jit(2), .25, 'shk_dn' if j % 2 == 0 else 'shk_up', P.vel('perc', 60 if j % 2 == 0 else 42, x)) for j in range(8)], bar=k)
        if i == 3:
            S.add('drums', [(3 + j * .25, .25, 'snare', P.vel('drums', 50 + 8 * j, x)) for j in range(4)], bar=k)
    elif sec == 'hush':
        kit(k, x, soft=True)
    elif sec == 'build':
        P.drums(k, 'build', x)
    elif sec == 'end':
        P.drums(k, 'hit', x)
    else:
        kit(k, x, fill=last_of_sec or i == 7, crash=first or (sec == 'boss' and i % 2 == 0))
        if big:
            S.add('perc', [(j * .25 + P.jit(2), .25, 'shk_dn' if j % 2 == 0 else 'shk_up',
                            P.vel('perc', 58 if j % 4 == 0 else (46 if j % 2 == 0 else 34), x)) for j in range(16)], bar=k)
    # ---------------- bass + piano
    if sec == 'intro':
        samba_comp(k, ch, nxt, x, soft=True)
        if i == 3:
            S.add('bass', [(3.5, .4, midi('F#1'), P.vel('bass', 72, x))], bar=k)
    elif sec == 'hush':
        pc, _ = parse(ch.split()[0])
        S.add('bass', [(0, 3.5, 28 + ((pc - 28) % 12), P.vel('bass', 80, x))], bar=k)
        P.comp(k, ch, nxt, 'held', x)
        P.music_box('glock', FLICKER[i], k, base=58, inten=x)
    elif sec == 'build':
        S.add('bass', [(j * .5 + P.jit(3), .4, midi('F#1') + (12 if j % 2 else 0), P.vel('bass', 72 + 4 * j, x)) for j in range(8)], bar=k)
        samba_comp(k, ch, nxt, x)
    elif sec == 'end':
        S.add('bass', [(0, 3, midi('B1'), 96)], bar=k)
        S.add('piano', [(0, 3.5, midi(p), 76) for p in ('B2', 'A3', 'C#4', 'D4', 'F#4')], bar=k)
    else:
        samba_bass(k, ch, nxt, x)
        if sec != 'boss':
            samba_comp(k, ch, nxt, x)
    # ---------------- tunes
    if sec == 'A1':
        P.line('sax', A_MEL[i], k, base=56, inten=x, late_ms=12, scoop=.4, stac_part='sax_s')
    if sec == 'A2':
        P.line('sax', A_MEL[i], k, base=64, inten=x, late_ms=10, scoop=.4, stac_part='sax_s')
        if i in A2_FILL:
            P.line('pmel', A2_FILL[i], k, base=70, inten=x, late_ms=3, breath=False)
    if sec in ('B1', 'B2', 'victory'):
        notes = P.line('pmel', B_MEL[i], k, base=76, inten=x, late_ms=4, played=True)
        S.add('pmel', [(t + P.ms(6) + P.jit(3), d * .9, p - 12, max(1, v - 12)) for t, d, p, v in notes], bar=k)
        harm = P.harmonize(notes)
        S.add('vib', [(t + P.ms(3) + P.jit(3), d, p, min(88, v - 8)) for t, d, p, v in harm], bar=k)
        if i in B_ANSWER:
            P.line('sax', B_ANSWER[i], k, base=80, inten=x, late_ms=10, breath=False, stac_part='sax_s')
    if sec == 'solo':
        P.line('vib', SOLO[i], k, base=72 + 3 * i, inten=x, late_ms=2, breath=False)
    if sec == 'boss':
        if i % 2 == 0:      # the yeti growls
            notes = P.line('bsn', GROWL[i // 2], k, base=90, inten=x, late_ms=2, breath=False, played=True)
            S.add('bass', [(t + P.ms(2), d, p - 12 if p - 12 >= 28 else p, min(110, v + 6)) for t, d, p, v in notes], bar=k)
            S.add('piano', [(t + P.ms(3), d, p, min(100, v)) for t, d, p, v in notes] +
                  [(t + P.ms(4), d, p + 12, min(96, v - 6)) for t, d, p, v in notes], bar=k)
        else:               # the band answers, bright
            notes = P.line('vib', ANSWER[i // 2], k, base=92, inten=x, late_ms=2, breath=False, played=True)
            S.add('sax_s', [(t + P.ms(4), d, p - 12, min(96, v)) for t, d, p, v in notes if d <= .5], bar=k)
            S.add('sax', [(t + P.ms(4), d, p - 12, min(100, v)) for t, d, p, v in notes if d > .5], bar=k)
            S.add('pmel', [(t + P.ms(3), d, p, min(104, v)) for t, d, p, v in notes], bar=k)
            samba_comp(k, ch, nxt, x)
    if sec == 'outro':
        P.music_box('glock', FLICKER[i], k, base=56, inten=x)
    if sec == 'end':
        S.add('sax', [(0, 3, midi('F#4'), 74)], bar=k)
        S.add('vib', [(0, 3, midi(p), 70) for p in ('D5', 'F#5', 'C#6')], bar=k)

ring(S, ['vib'], 2.0)   # v1: dampers still ticked at 1 beat
cap(S, {'drums': 106, 'bass': 108, 'piano': 100, 'pmel': 106, 'sax': 100, 'sax_s': 96, 'vib': 94, 'bsn': 96,
        'glock': 72, 'perc': 90})
