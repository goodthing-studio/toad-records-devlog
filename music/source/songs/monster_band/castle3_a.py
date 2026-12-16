"""Monster Band 静音城堡 3（Boss）「钟敲十二下之前」：「Before the Twelfth Chime」 — 122 BPM, G minor, 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Batty McFaddin (slower): 125 BPM, a quirky,
bouncy minor-key piano piece, a little off-key on purpose, with a few different feels in the middle). Our own tunes
and form: the castle's great clock is about to strike midnight. A quirky ragtime piano in G minor (little chromatic
"wrong-note" grace notes), then a tango, a music-box interlude in B-flat, and a hush in which the clock strikes
exactly twelve - and the Clock itself comes alive for the Boss duel (8 bars): it stomps (tuba + bells + piano low
octaves), the band answers with quick runs (piano + xylophone + clarinet), two bars each. Then the tango again.

  bars   section   lvl  intensity   what happens
  0-3    intro      0   .35 -> .4   pendulum clock, celesta, piano creeping down chromatically
  4-11   A1         1   .55         quirky piano tune over stride, tuba from bar 8
  12-19  B1         2   .85         tango: habanera bass, piano octaves + xylophone, snare
  20-27  A2         1   .6          clarinet takes the tune, piano comps, pizzicato
  28-35  C          1   .65 -> .75  B-flat music box: xylophone + celesta, pizzicato, clock
  36-43  B2         2   .9
  44-51  A3         1   .65         piano tune again, bassoon answers
  52-59  hush       0   .35 -> .5   the clock strikes twelve (bars 1-4 once, bars 5-8 twice), ticking, soft bass
  60-61  build      1   .6 -> .85
  62-69  BOSS       2   1.0         the Clock stomps (tuba + bells + low piano) / the band runs (piano + xylophone + clarinet)
  70-77  victory    2   .95         the tango, everyone
  78-81  outro      1   .5 -> .3
  82     end        2

Run:  python3 render.py monster_band/castle3_a
"""
from engine import Song, midi, GMH
import instruments as I
import master
import rooms
from songs.monster_band._castle import Castle, clock, celesta, cello_pizz
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 122
LOOP = ['Gm', 'D7', 'Gm', 'D7']
A = ['Gm', 'D7', 'Gm', 'D7', 'Cm', 'Gm', 'A7 D7', 'Gm']
B = ['Gm', 'Gm', 'Cm', 'Cm', 'D7', 'D7', 'Gm', 'D7']
C = ['Bb', 'F7', 'Bb', 'Eb', 'Bb', 'Gm', 'C7', 'F7']
BOSS = ['Gm', 'Gm', 'Eb', 'Eb', 'Cm', 'Cm', 'D7', 'D7']
HUSH = ['Gm', 'Eb', 'Cm', 'D7'] * 2
F = Form([('intro', LOOP), ('A1', A), ('B1', B), ('A2', A), ('C', C), ('B2', B), ('A3', A), ('hush', HUSH),
          ('build', ['D7', 'D7']), ('boss', BOSS), ('victory', B), ('outro', LOOP), ('end', ['Gm'])],
         levels={'intro': 0, 'A1': 1, 'B1': 2, 'A2': 1, 'C': 1, 'B2': 2, 'A3': 1, 'hush': 0, 'build': 1, 'boss': 2,
                 'victory': 2, 'outro': 1, 'end': 2},
         ramps={'intro': (.35, .4), 'A1': (.55, .55), 'B1': (.85, .85), 'A2': (.6, .6), 'C': (.65, .75), 'B2': (.9, .9),
                'A3': (.65, .65), 'hush': (.35, .5), 'build': (.6, .85), 'boss': (1.0, 1.0), 'victory': (.95, .95),
                'outro': (.5, .3), 'end': (.8, .8)})
N = F.N
assert N == 83, N

INTRO_RH = ['D6:1 C#6:1 C6:1 B5:1', 'Bb5:1 A5:1 Ab5:1 G5:1', 'F#5:1 F5:1 E5:1 Eb5:1', 'D5:.5 F#5:.5 A5:.5 C6:.5 D6:1 -:1']
A_MEL = ['G4:.5 Bb4:.5 D5:.5 C#5:.25 D5:.25 G5:1 D5:1', 'F#5:.5 A5:.5 C6:.5 B5:.25 C6:.25 A5:1 F#5:1',
         'Bb5:.5 A5:.5 G5:.5 F#5:.25 G5:.25 D5:1 Bb4:1', 'C5:.5 Eb5:.5 D5:.5 C5:.5 A4:1 F#4:1',
         'C5:.5 Eb5:.5 G5:.5 F#5:.25 G5:.25 C6:1 G5:1', 'Bb5:.5 G5:.5 D5:.5 C#5:.25 D5:.25 Bb4:1 G4:1',
         'C#5:.5 E5:.5 G5:.5 E5:.5 F#5:.5 A5:.5 C6:.5 A5:.5', 'G5:1 D5:.5 Bb4:.5 G4:1 -:1']
A3_ANSWER = {1: '-:3 D3:.5 F#3:.5', 3: '-:3 A2:.5 D3:.5', 5: '-:3 G2:.5 Bb2:.5', 7: '-:2.5 D3:.5 C3:.5 A2:.5'}
B_MEL = ['D5:1.5 Eb5:.5 D5:1 Bb4:1', 'G4:.75 A4:.25 Bb4:.5 C5:.5 D5:2', 'Eb5:1.5 F5:.5 Eb5:1 C5:1',
         'G4:.75 A4:.25 Bb4:.5 C5:.5 Eb5:2', 'F#5:1.5 G5:.5 F#5:1 D5:1', 'A4:.75 Bb4:.25 C5:.5 D5:.5 Eb5:1 F#5:1',
         'G5:1.5 F#5:.5 G5:.5 A5:.5 Bb5:1', 'A5:.75 G5:.25 F#5:.5 Eb5:.5 D5:2']
C_MEL = ['D6:.5 F6:.5 Bb6:1 A6:.5 F6:.5 D6:1', 'C6:.5 Eb6:.5 A6:1 G6:.5 F6:.5 Eb6:1',
         'D6:.5 F6:.5 Bb6:.5 D7:.5 C7:.5 Bb6:.5 F6:1', 'G6:1 Eb6:1 Bb5:2', 'F6:.5 D6:.5 Bb5:.5 D6:.5 F6:1 Bb6:1',
         'G6:.5 F6:.5 D6:.5 Bb5:.5 G5:1 D6:1', 'E6:.5 G6:.5 Bb6:.5 G6:.5 E6:.5 C6:.5 Bb5:1', 'A5:.5 C6:.5 Eb6:.5 F6:.5 A6:2']
STOMP = ['G2:1 D2:1 G2:.5 A2:.5 Bb2:1', 'Eb2:1 Bb1:1 Eb2:.5 F2:.5 G2:1', 'C2:1 G1:1 C2:.5 D2:.5 Eb2:1',
         'D2:1 A1:1 D2:.5 F#2:.5 A2:.5 C3:.5']
RUN = ['G5:.25 A5:.25 Bb5:.25 C6:.25 D6:.5 Bb5:.5 G5:.5 D5:.5 G5:1', 'Eb5:.25 F5:.25 G5:.25 Ab5:.25 Bb5:.5 G5:.5 Eb5:.5 Bb4:.5 Eb5:1',
       'C5:.25 D5:.25 Eb5:.25 F5:.25 G5:.5 Eb5:.5 C5:.5 G4:.5 C5:1', 'D5:.25 E5:.25 F#5:.25 G5:.25 A5:.5 C6:.5 D6:.5 F#6:.5 D6:1']
check_bars(INTRO_RH, A_MEL, A3_ANSWER, B_MEL, C_MEL, STOMP, RUN)

S = Song('castle3-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.5, title='Before the Twelfth Chime')
S.boss_bar = F.first('boss')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
IR = rooms.blend(rooms.ir('French 18th Century Salon'), rooms.ir('St Nicolaes Church', predelay=0.016), 0.4)
RENDER = {'master': master.chain(glue=1.6, tape=0.3, warmth=2.0, air=2.0, width=1.05, mid=-3)}
S.part('piano', I.grand_piano(), db=-2, pan=-0.05, verb=0.16, hp=40, peq=[(900, -2, 0.9)])
S.part('tuba', I.orch('tuba', 'stac'), db=-6, pan=0.1, verb=0.2, hp=30)
S.part('bass', I.upright_bass(), db=-3, verb=0.06, hp=35)
S.part('drums', I.virtuosity_kit(), db=-6, verb=0.12)
S.part('clock', clock(), db=-9, pan=0.2, verb=0.3)
S.part('bells', GMH(14, bright=(1200, 5000), release=2.5, seed=14), db=-11, pan=-0.15, verb=0.5, peq=[(3000, -3, 1)])
S.part('cel', celesta(), db=-10, pan=0.3, verb=0.42, peq=[(3000, -3, 1)])
S.part('xylo', I.xylophone(), db=-10, pan=0.28, verb=0.22, lp=7500, peq=[(3000, -3, 1)])
S.part('pizz', I.violins_pizz(), db=-12, pan=-0.3, verb=0.28, peq=[(3000, -2, 1.0)])
S.part('clar', I.orch('clarinet', 'sus'), db=-8, pan=-0.2, verb=0.28, hp=150, peq=[(2800, -3, 1)])
S.part('clar_s', I.orch('clarinet', 'stac'), db=-11, pan=-0.2, verb=0.28, hp=150, peq=[(2800, -3, 1)])
S.part('bsn', I.orch('bassoon', 'stac'), db=-6, pan=0.15, verb=0.24, hp=50)

P = Castle(S, seed=1259, key_pc=7)
G_MIN = [(7 + x) % 12 for x in (0, 2, 3, 5, 7, 8, 10)]
BB_MAJ = [(10 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]


def habanera(k, chord, nxt, x):
    pc, _ = parse(chord)
    r = 31 + ((pc - 31) % 12)
    f = r + 7 if r + 7 <= 47 else r - 5
    pat = [(0, r, .7, 96), (.75, f, .25, 64), (1, f, .45, 80), (1.5, r, .45, 62),
           (2, r, .7, 92), (2.75, f, .25, 62), (3, f, .45, 78), (3.5, r + 12 if r + 12 <= 50 else r, .45, 62)]
    S.add('bass', [(t + P.ms(2) + P.jit(3), d, p, P.vel('bass', v, x, .4)) for t, p, d, v in pat], bar=k)
    S.add('tuba', [(t + P.ms(4), .5, p, P.vel('tuba', v - 4, x, .4)) for t, p, d, v in pat if t in (0, 2)], bar=k)
    # piano: marcato chords on every beat, accent on 1 and 4& (the tango push)
    tones = sorted({55 + ((pc + q - 55) % 12) for q in parse(chord)[1][:3]})
    S.add('piano', [(b + P.ms(3) + j * P.ms(2) + P.jit(3), .3, p, P.vel('piano', 74 if b == 0 else 58, x, .4))
                    for b in range(4) for j, p in enumerate(tones)], bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    tango = sec in ('B1', 'B2', 'victory')
    P.scale = BB_MAJ if sec == 'C' else G_MIN
    # ---------------- clock, drums
    if sec in ('intro', 'hush', 'outro'):
        P.clock(k, x)
    if sec == 'C':
        P.clock(k, x * .8, every=2)
    if tango:
        P.drums(k, 'press' if i % 2 else 'march', x, fill=last_of_sec)
        if first:
            S.add('drums', [(0, .25, 'crash', P.vel('drums', 84, x))], bar=k)
    elif sec == 'boss':
        P.drums(k, 'march', x, fill=(i == 7))
        if i % 2 == 0:
            S.add('drums', [(0, .25, 'crash', P.vel('drums', 86, x))], bar=k)
    elif sec in ('A1', 'A2', 'A3') and i == 7:
        P.drums(k, 'march', x * .7, fill=True)
    elif sec == 'build':
        S.add('drums', [(0, .25, 'kick', P.vel('drums', 90, x))] +
              [(j * (.5 if i == 0 else .25), .25, 'snare', P.vel('drums', 44 + (6 if i == 0 else 3) * j, x)) for j in range(8 if i == 0 else 16)], bar=k)
    elif sec == 'end':
        P.drums(k, 'end', x)
    # ---------------- left hand / bass
    if sec in ('intro', 'hush'):
        P.stride(k, ch, x, kind='soft')
        if sec == 'hush':
            pc, _ = parse(ch)
            S.add('bass', [(0, 1.6, 31 + ((pc - 31) % 12), P.vel('bass', 76, x)), (2, 1.4, 31 + ((pc - 31) % 12) + 7, P.vel('bass', 64, x))], bar=k)
    elif tango:
        habanera(k, ch, nxt, x)
    elif sec == 'boss':
        if i % 2 == 1:
            P.stride(k, ch, x)
    elif sec == 'build':
        S.add('bass', [(j * .5 + P.jit(3), .4, midi('D2') + (12 if j % 2 else 0), P.vel('bass', 72 + 4 * j, x)) for j in range(8)], bar=k)
    elif sec == 'end':
        P.stride(k, ch, x, kind='end', tuba='tuba')
    elif sec == 'C':
        pc, _ = parse(ch)
        S.add('bass', [(b + P.ms(2) + P.jit(3), .4, 31 + ((pc - 31) % 12) + (7 if b % 2 else 0), P.vel('bass', 82 if b % 2 == 0 else 66, x)) for b in range(4)], bar=k)
        P.pizz(k, ch, x)
    else:
        P.stride(k, ch, x, tuba='tuba' if (sec != 'A1' or i >= 4) else None)
        if sec == 'A2':
            P.pizz(k, ch, x)
    # ---------------- tunes
    if sec == 'intro':
        P.rh('piano', INTRO_RH[i], k, base=62, inten=x, octave=False)
        P.music_box('cel', ['G6:2 D6:2', 'F#6:2 D6:2', 'G6:2 Eb6:2', 'F#6:1 A6:1 C7:2'][i], k, base=60, inten=x)
    if sec in ('A1', 'A3'):
        P.rh('piano', A_MEL[i], k, base=84, inten=x)
        if sec == 'A3' and i in A3_ANSWER:
            P.line('bsn', A3_ANSWER[i], k, base=82, inten=x, late_ms=4, breath=False)
    if sec == 'A2':
        P.line('clar', A_MEL[i], k, base=74, inten=x, late_ms=10, stac_part='clar_s')
    if tango:
        notes = P.rh('piano', B_MEL[i], k, base=88, inten=x)
        S.add('xylo', [(t + P.ms(3) + P.jit(3), d, p + 12, min(94, v - 12)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
        if sec == 'victory':
            P.line('clar', B_MEL[i], k, base=82, inten=x, late_ms=8, stac_part='clar_s')
    if sec == 'C':
        P.rh('xylo', C_MEL[i], k, base=80, inten=x, octave=False, oct=-1, cap=92)
        P.music_box('cel', C_MEL[i], k, base=66, inten=x, oct=-1)
    if sec == 'hush':     # twelve strikes: once a bar for four bars, then twice a bar
        pc, iv = parse(ch)
        strikes = (0,) if i < 4 else (0, 2)
        S.add('bells', [(t, 3 if len(strikes) == 1 else 1.8, midi('G4') if j % 2 == 0 else midi('D5'), P.vel('bells', 80 + 2 * i, x, .3))
                        for j, t in enumerate(strikes)], bar=k)
    if sec == 'boss':
        if i % 2 == 0:      # the Clock stomps
            notes = P.line('tuba', STOMP[i // 2], k, base=88, inten=x, late_ms=2, breath=False, played=True, cap=90)
            S.add('piano', [(t + P.ms(3), d * .8, p + 12, min(104, v + 6)) for t, d, p, v in notes] +
                  [(t + P.ms(4), d * .8, p + 24, min(100, v)) for t, d, p, v in notes], bar=k)
            pc, iv = parse(ch)
            S.add('bells', [(0, 1.8, 67 + ((pc - 67) % 12), P.vel('bells', 92, x, .3)), (2, 1.8, 67 + ((pc + 7 - 67) % 12), P.vel('bells', 86, x, .3))], bar=k)
        else:               # the band runs
            notes = P.rh('piano', RUN[i // 2], k, base=92, inten=x, octave=True)
            S.add('xylo', [(t + P.ms(2) + P.jit(2), d, p + 12, min(94, v - 8)) for t, d, p, v in notes], bar=k)
            S.add('clar_s', [(t + P.ms(4) + P.jit(2), d, p - 12, min(94, v - 6)) for t, d, p, v in notes], bar=k)
    if sec == 'outro':
        P.rh('piano', ['G5:1 D5:1 Bb4:1 G4:1', 'F#4:1 A4:1 C5:1 D5:1', 'G4:1 Bb4:1 D5:2', 'C#5:1 C5:1 B4:1 Bb4:1'][i], k, base=64, inten=x, octave=False)
    if sec == 'end':
        S.add('bells', [(0, 3, midi('G4'), 96)], bar=k)
        S.add('xylo', [(0, 1, midi('G6'), 90)], bar=k)
        S.add('clar', [(0, 2.5, midi('D5'), 86)], bar=k)

cap(S, {'piano': 110, 'tuba': 90, 'bass': 108, 'drums': 104, 'clock': 84, 'bells': 96, 'cel': 84, 'xylo': 94,
        'pizz': 88, 'clar': 96, 'clar_s': 94, 'bsn': 96})
