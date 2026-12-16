"""Monster Band 糖果森林 2「糖棒变甜的午后」：「Candy Cane Afternoon」 — 102 BPM, D major, 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Life of Riley: 102 BPM, a cheery mid-tempo
tune of glockenspiel, ukulele, guitar and percussion, bright and relaxed, backbeats 2 and 4 leaning, and a long
quiet stretch in the middle). Our own tunes and form: a lazy sugary afternoon - glockenspiel + marimba sing the
tune, the flute takes the chorus, and in the middle everybody takes a nap in the sun.

  bars   section    lvl  intensity  what happens
  0-3    intro       1   .45        uke + guitar arpeggios + soft claps on 2 & 4
  4-11   A1          1   .5 -> .55  glock + marimba tune, side-stick groove
  12-19  B1          2   .8 -> .85  flute tune, glock sparkles, kit on the snare, tambourine
  20-23  interlude   1   .55        guitar lick doubled by marimba
  24-35  nap         0   .3 -> .4   sleepy: guitar arpeggios, soft uke, a lazy low flute tune, clave dew drops
  36-43  A2          1   .6         the tune again, clarinet answers
  44-51  B2          2   .9
  52-55  stop-time   0   .45        claps, stabs on 1, a clave on 3: hold it...
  56-63  B3          2   1.0        everyone, flute + clarinet in thirds, glock on every note
  64-67  interlude   1   .6
  68-71  outro       1   .5 -> .3
  72     end         1

Run:  python3 render.py monster_band/forest2_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._forest import Forest, hand_perc, uke
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 102
LOOP = ['Dmaj7', 'Gmaj7', 'Em7', 'A7']
A = ['Dmaj7', 'Gmaj7', 'F#m7 Bm7', 'Em7 A7', 'Dmaj7', 'Gmaj7', 'Em7 A7', 'D A7']
B = ['Gmaj7 A', 'F#m7 Bm7', 'Em7 A7', 'Dmaj7 D7', 'Gmaj7 A', 'F#m7 B7', 'Em7 A7', 'D']
NAP = ['Gmaj7', 'F#m7', 'Em7', 'Dmaj7'] * 2 + ['Gmaj7', 'F#m7', 'Em7', 'Em7 A7']
STOP = ['D', 'G', 'Em7', 'A7']
F = Form([('intro', LOOP), ('A1', A), ('B1', B), ('inter', LOOP), ('nap', NAP), ('A2', A), ('B2', B), ('stop', STOP),
          ('B3', B), ('inter2', LOOP), ('outro', LOOP), ('end', ['D'])],
         levels={'intro': 1, 'A1': 1, 'B1': 2, 'inter': 1, 'nap': 0, 'A2': 1, 'B2': 2, 'stop': 0, 'B3': 2, 'inter2': 1,
                 'outro': 1, 'end': 1},
         ramps={'intro': (.45, .45), 'A1': (.5, .55), 'B1': (.8, .85), 'inter': (.55, .55), 'nap': (.3, .4),
                'A2': (.6, .6), 'B2': (.9, .9), 'stop': (.45, .45), 'B3': (1.0, 1.0), 'inter2': (.6, .6),
                'outro': (.5, .3), 'end': (.4, .4)})
N = F.N
assert N == 73, N

A_MEL = ['F#5:.5 A5:.5 -:.5 F#5:.5 E5:.5 D5:.5 A4:1', 'B4:.5 D5:.5 -:.5 B4:.5 A4:.5 G4:.5 D5:1',
         'C#5:.5 E5:.5 A5:1 F#5:.5 D5:.5 B4:1', 'E5:1 G5:.5 B5:.5 A5:.5 G5:.5 E5:1',
         'F#5:.5 A5:.5 -:.5 F#5:.5 A5:.5 C#6:.5 D6:1', 'B5:.5 G5:.5 -:.5 D5:.5 G5:.5 A5:.5 B5:1',
         'G5:.5 F#5:.5 E5:.5 D5:.5 C#5:.5 E5:.5 A5:1', 'D5:1.5 -:.5 -:1 A4:.5 C#5:.5']
A2_ANSWER = {1: '-:3 G4:.5 A4:.5', 3: '-:3 C#5:.5 E5:.5', 7: '-:1.5 F#4:.5 A4:.5 D5:.5 -:1'}
B_MEL = ['D6:1 B5:.5 D6:.5 E6:1 C#6:1', 'A5:.5 C#6:.5 E6:1 D6:.5 B5:.5 F#5:1', 'G5:.5 B5:.5 E6:1 C#6:.5 A5:.5 G5:1',
         'F#5:1.5 A5:.5 C6:1 -:1', 'D6:1 B5:.5 D6:.5 E6:.5 F#6:.5 E6:1', 'C#6:.5 A5:.5 F#5:1 D#6:1 B5:1',
         'E6:.5 D6:.5 B5:.5 G5:.5 A5:.5 C#6:.5 E6:1', 'D6:2 -:2']
NAP_MEL = ['B4:2 A4:1 F#4:1', 'A4:3 -:1', 'G4:1 B4:1 D5:2', 'C#5:2 A4:2',
           'D5:2 B4:1 A4:1', 'C#5:3 -:1', 'B4:1 D5:1 E5:2', 'F#5:2 E5:2',
           'B5:2 A5:1 F#5:1', 'E5:3 -:1', 'D5:1 E5:1 G5:2', 'A5:2 -:2']
RIFF = ['D5:.5 F#5:.5 A5:.5 C#6:.5 A5:.5 F#5:.5 E5:.5 F#5:.5', 'G5:.5 B5:.5 D6:.5 F#6:.5 D6:.5 B5:.5 A5:.5 B5:.5',
        'E5:.5 G5:.5 B5:.5 D6:.5 B5:.5 G5:.5 F#5:.5 G5:.5', 'A5:.5 G5:.5 E5:.5 C#5:.5 A4:1 -:1']
check_bars(A_MEL, B_MEL, NAP_MEL, RIFF, A2_ANSWER)

S = Song('forest2-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.0, title='Candy Cane Afternoon')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Musikvereinsaal', predelay=0.012), 0.5)
RENDER = {'master': master.chain(glue=1.6, tape=0.2, warmth=2.0, air=2.5, width=1.06, mid=-3)}
W_EQ = [(1000, -2, 1), (2800, -3, 1)]
S.part('drums', I.virtuosity_kit(), db=-1, verb=0.08)
S.part('bass', I.upright_bass(), db=-1, verb=0.05, hp=35)
S.part('uke', uke(), db=-10, pan=-0.3, verb=0.14, hp=200, lp=6500, peq=[(1000, -2, 1), (2600, -3, 1)])
S.part('gtr', I.guitar('clean', body='black'), db=-10, pan=0.35, verb=0.18, hp=160, peq=[(2600, -2, 1)])
S.part('flute', I.orch('flute', 'sus'), db=-5, pan=0.12, verb=0.24, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-8, pan=0.12, verb=0.24, hp=250, peq=[(1000, -2, 1)])
S.part('clar', I.orch('clarinet', 'sus'), db=-8, pan=-0.14, verb=0.24, hp=150, peq=W_EQ)
S.part('clar_s', I.orch('clarinet', 'stac'), db=-11, pan=-0.14, verb=0.24, hp=150, peq=W_EQ)
S.part('glock', I.glock(), db=-15, pan=0.25, verb=0.3, lp=5500, peq=[(3000, -4, 1)])
S.part('marimba', I.marimba(), db=-6, pan=0.2, verb=0.16, hp=120)
S.part('vib', I.vibraphone(), db=-10, pan=-0.22, verb=0.3, hp=180, peq=[(900, -2, 1)])
S.part('perc', hand_perc(), db=-14, pan=0.35, verb=0.1)
S.part('clap', hand_perc(), db=-17, pan=-0.1, verb=0.14)
S.part('tick', hand_perc(), db=-12, pan=-0.25, verb=0.16)

B_ = Forest(S, seed=227, key_pc=2)

for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'B3')
    # ---------------- drums & percussion
    if sec == 'nap':
        B_.drums(k, 'sleepy', x)
        B_.perc(k, 'tick', x, part='tick')
    elif sec == 'stop':
        S.add('drums', [(0, .25, 'kick', B_.vel('drums', 96, x)), (0, .25, 'crash', 70)] if i == 0 else
              [(0, .25, 'kick', B_.vel('drums', 92, x))], bar=k)
        S.add('tick', [(2, .25, 'clave', B_.vel('tick', 72, x))], bar=k)
        B_.claps(k, x, double=(i == 3))
        if i == 3:
            S.add('drums', [(3 + j * .25, .25, 'snare', 60 + 10 * j) for j in range(4)], bar=k)
    elif sec == 'end':
        B_.drums(k, 'hit', x)
    elif big:
        B_.drums(k, 'chorus', x, fill=last_of_sec or i == 3, crash=first or i == 4)
        B_.perc(k, 'chorus', x)
        B_.claps(k, x, double=(i % 4 == 3))
    else:
        B_.drums(k, 'verse', x, fill=last_of_sec or (i == 7 and sec in ('A1', 'A2')), crash=first and sec in ('A1', 'A2'))
        B_.perc(k, 'shaker8' if sec != 'A2' else 'shaker16', x)
        if sec in ('intro', 'A1', 'A2'):
            B_.claps(k, x * 0.7)
    # ---------------- bass
    if sec == 'nap':
        B_.bass(k, ch, nxt, 'sleepy', x)
    elif sec == 'stop':
        S.add('bass', [(0, .6, midi({'D': 'D2', 'G': 'G2', 'Em7': 'E2', 'A7': 'A1'}[ch]), B_.vel('bass', 88, x))], bar=k)
    elif sec == 'end':
        B_.bass(k, ch, None, 'end', x)
    else:
        B_.bass(k, ch, nxt if nsec else None, 'chorus' if big else 'verse', x)
    # ---------------- uke + guitar
    if sec == 'stop':
        B_.uke_bar(k, ch, 'onebeat', x)
    elif sec == 'nap':
        B_.uke_bar(k, ch, 'sleepy', x)
    elif sec == 'end':
        B_.uke_bar(k, ch, 'onebeat', x)
    else:
        B_.uke_bar(k, ch, 'chorus' if big else ('island' if k % 2 == 0 else 'island2'), x)
    if sec in ('intro', 'A1', 'A2', 'nap', 'inter', 'inter2', 'outro'):
        B_.guitar_arp(k, ch, x, base=58 if sec == 'nap' else 64,
                      shape=(0, 1, 2, 3, 2, 1, 2, 1) if k % 2 == 0 else (0, 2, 1, 3, 2, 3, 1, 2))
    # ---------------- tunes
    if sec in ('A1', 'A2'):
        notes = B_.line('marimba', A_MEL[i], k, base=72, inten=x, late_ms=2, breath=False, cap=84, played=True)
        S.add('glock', [(t + B_.jit(3), d, p, min(80, v - 6)) for t, d, p, v in notes], bar=k)
        if sec == 'A2' and i in A2_ANSWER:
            B_.line('clar', A2_ANSWER[i], k, base=66, inten=x, late_ms=12, breath=False, stac_part='clar_s')
    if big:
        notes = B_.line('flute', B_MEL[i], k, base=78, inten=x, late_ms=8, scoop=.2, stac_part='flute_s', played=True)
        S.add('glock', [(t + B_.jit(3), d, p, min(84, v - 12)) for t, d, p, v in notes
                        if (t % 1) == 0 or sec == 'B3'], bar=k)
        if sec == 'B3':
            harm = B_.harmonize(notes)
            S.add('clar', [(t + B_.ms(7) + B_.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d > .5], bar=k)
            S.add('clar_s', [(t + B_.ms(7) + B_.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d <= .5], bar=k)
    if sec == 'nap':
        B_.line('flute', NAP_MEL[i], k, base=74, inten=x, late_ms=14, breath=(i % 4 == 3))
        if i % 4 == 0:
            B_.music_box('vib', ['B5:4', 'D6:4', 'F#6:4'][i // 4], k, base=56, inten=x)
    if sec in ('inter', 'inter2'):
        notes = B_.line('gtr', RIFF[i], k, base=80, inten=x, late_ms=3, breath=False)
        B_.mallet('marimba', RIFF[i], k, base=66, inten=x, oct=-1)
    if sec == 'outro' and i < 2:
        B_.music_box('glock', ['F#6:1 A6:1 D6:2', 'B5:1 D6:1 G6:2'][i], k, base=66, inten=x)
    if sec == 'end':
        for p, part, v in (('D6', 'flute', 76), ('F#5', 'clar', 70), ('D6', 'glock', 70), ('A5', 'vib', 66)):
            S.add(part, [(0, 3, midi(p), v)], bar=k)

ring(S, ['vib'])
cap(S, {'drums': 112, 'bass': 110, 'flute': 104, 'flute_s': 100, 'uke': 104, 'perc': 100, 'clap': 104, 'clar': 100,
        'clar_s': 98, 'marimba': 84, 'gtr': 100})
