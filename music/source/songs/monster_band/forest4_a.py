"""Monster Band 糖果森林 4（番外）「放克的糖块」：「Candy Chunk Funk」 — 114 BPM, E mixolydian (chorus in A / E major), 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Funky Chunk: 115 BPM, a very clean, bright
funk - bass, electric piano, drums, guitar, synth and horns - steady party energy start to finish). Our own riffs,
changes and form, played by the candy-forest band: flute + clarinet are the horn section (stabs and unison
lines), marimba comps like a clavinet, a muted guitar chicken-scratches, electric bass with dead notes, a funk kit
(the toy-town grooves from _town.Band), glockenspiel sprinkles on the hook.

  bars   section    lvl  intensity  what happens
  0-3    intro       1   .45        muted guitar + hats + claps, a count and a fill
  4-7    groove      1   .5         kit + bass + marimba comping + clean guitar stabs
  8-15   A1          1   .55 -> .6  the woodwind horn line (flute + clarinet unison, staccato)
  16-23  B1          2   .85        the hook: flute, clarinet a third below, glock; scratch guitar, tambourine
  24-27  interlude   1   .55        marimba plays the horn line
  28-35  A2          1   .6 -> .65  horn line + glock
  36-43  B2          2   .9
  44-49  breakdown   0   .3 -> .5   kick + side-stick, bass, claps, marimba
  50-51  build       1   .6 -> .8
  52-59  flute solo  1   .65 -> .85
  60-67  B3          2   1.0
  68-71  outro       1   .6 -> .45
  72-73  tag         2   .95        stabs
  74     end         2

Run:  python3 render.py monster_band/forest4_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._forest import Forest, hand_perc
from songs.monster_band._town import Band, PC
from songs.monster_band._plan import Form, cap, check_bars

BPM = 114
VAMP = ['E9', 'A9', 'E9', 'A9']
A = ['E9', 'A9', 'E9', 'A9', 'E9', 'A9', 'F#m7', 'B7sus B7']
B = ['Amaj7', 'G#m7', 'F#m7', 'E9', 'Amaj7', 'G#m7 C#7', 'F#m7 B7', 'E9']
F = Form([('intro', VAMP), ('groove', VAMP), ('A1', A), ('B1', B), ('inter', VAMP), ('A2', A), ('B2', B),
          ('break', ['E9', 'A9'] * 3), ('build', ['B7sus', 'B7']), ('solo', VAMP * 2), ('B3', B), ('outro', VAMP),
          ('tag', ['E9', 'E9']), ('end', ['E9'])],
         levels={'intro': 1, 'groove': 1, 'A1': 1, 'B1': 2, 'inter': 1, 'A2': 1, 'B2': 2, 'break': 0, 'build': 1,
                 'solo': 1, 'B3': 2, 'outro': 1, 'tag': 2, 'end': 2},
         ramps={'intro': (.45, .45), 'groove': (.5, .5), 'A1': (.55, .6), 'B1': (.85, .85), 'inter': (.55, .55),
                'A2': (.6, .65), 'B2': (.9, .9), 'break': (.3, .5), 'build': (.6, .8), 'solo': (.65, .85),
                'B3': (1.0, 1.0), 'outro': (.6, .45), 'tag': (.95, .95), 'end': (.95, .95)})
N = F.N
assert N == 75, N

A_MEL = ['E5:.25 -:.25 G#5:.25 B5:.5 -:.25 D6:.25 -:.25 B5:.5 G#5:.25 E5:.25 -:1',
         '-:.5 C#6:.25 B5:.25 A5:.5 G5:.25 E5:.25 -:.5 G5:.5 A5:1',
         'E5:.25 -:.25 G#5:.25 B5:.5 -:.25 D6:.25 E6:.25 F#6:.5 E6:.25 D6:.25 B5:1',
         'C#6:.5 B5:.25 A5:.25 G5:.5 E5:.5 -:2',
         'E5:.25 -:.25 G#5:.25 B5:.5 -:.25 D6:.25 -:.25 B5:.5 G#5:.25 E5:.25 -:1',
         '-:.5 C#6:.25 B5:.25 A5:.5 B5:.25 C#6:.25 E6:.5 C#6:.5 B5:1',
         'A5:.5 F#5:.25 E5:.25 C#5:.5 E5:.5 F#5:1 A5:1',
         'E6:.5 D#6:.5 B5:.5 A5:.5 F#5:.5 D#5:.5 B4:1']
B_MEL = ['C#6:.5 E6:.5 -:.5 C#6:.5 B5:.5 A5:.5 G#5:1', 'B5:.5 D#6:.5 -:.5 B5:.5 G#5:.5 F#5:.5 G#5:1',
         'A5:.5 C#6:.5 -:.5 A5:.5 G#5:.5 F#5:.5 E5:1', 'G#5:1.5 F#5:.5 E5:.5 D5:.5 B4:1',
         'C#6:.5 E6:.5 -:.5 C#6:.5 B5:.5 A5:.5 G#5:1', 'B5:.5 D#6:.5 G#5:1 F5:.5 G#5:.5 B5:1',
         'A5:.5 C#6:.5 F#6:1 D#6:.5 B5:.5 A5:1', 'G#5:2 -:2']
SOLO = ['B4:.5 D5:.5 E5:.5 G#5:.5 B5:.5 G#5:.5 F#5:.5 E5:.5', 'C#5:.5 E5:.5 G5:.5 B5:.5 A5:1 -:1',
        '-:.5 E5:.25 F#5:.25 G#5:.5 B5:.5 D6:.5 B5:.5 G#5:.5 F#5:.5', 'E5:.5 G5:.5 A5:.5 C#6:.5 B5:.5 A5:.5 G5:.5 E5:.5',
        'B5:.25 C#6:.25 D6:.5 E6:1 D6:.5 B5:.5 G#5:1', 'A5:.5 B5:.5 C#6:.5 E6:.5 G6:1 E6:1',
        'D6:.5 B5:.5 G#5:.5 E5:.5 F#5:.5 G#5:.5 B5:.5 D6:.5', 'E6:2 -:2']
check_bars(A_MEL, B_MEL, SOLO)

S = Song('forest4-a', BPM, 4, N, F.level_list(), lead=0.3, tail=3.5, title='Candy Chunk Funk')
S.dyn = {0: -2.0, 1: -2.0, 2: 0.0}
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Musikvereinsaal', predelay=0.012), 0.45)
RENDER = {'master': master.chain(glue=1.7, tape=0.25, warmth=2.5, air=2.5, width=1.06, mid=-3)}
W_EQ = [(1000, -2, 1), (2800, -3, 1)]
S.part('drums', I.virtuosity_kit(), db=0, verb=0.07)
S.part('bass', I.electric_bass(), db=-1, verb=0.02, hp=30)
S.part('ghost', I.electric_bass(ghost=True), db=-8, verb=0.02, hp=30)
S.part('keys', I.marimba(), db=-7, pan=-0.3, verb=0.14, hp=140)
S.part('gtr', I.guitar('muted'), db=-12, pan=0.45, verb=0.08, hp=150)
S.part('gtr_c', I.guitar('clean'), db=-13, pan=0.4, verb=0.12, hp=150)
S.part('flute', I.orch('flute', 'sus'), db=-5, pan=0.12, verb=0.22, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-8, pan=0.12, verb=0.22, hp=250, peq=[(1000, -2, 1)])
S.part('clar', I.orch('clarinet', 'sus'), db=-8, pan=-0.14, verb=0.22, hp=150, peq=W_EQ)
S.part('clar_s', I.orch('clarinet', 'stac'), db=-11, pan=-0.14, verb=0.22, hp=150, peq=W_EQ)
S.part('glock', I.glock(), db=-16, pan=0.3, verb=0.3, lp=5500, peq=[(3000, -4, 1)])
S.part('perc', hand_perc(), db=-14, pan=-0.3, verb=0.1)
S.part('clap', hand_perc(), db=-16, pan=0.1, verb=0.12)

P = Forest(S, seed=443, key_pc=4)
E_MIX = [(4 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 10)]
E_MAJ = [(4 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]

for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'B3')
    # ---------------- drums (the toy-town funk drummer) + percussion
    if sec == 'intro':
        Band.drums(P, k, 'count' if i == 3 else 'groove', x * (0.6 if i < 3 else 1), fill=(i == 3))
    elif sec == 'break':
        Band.drums(P, k, 'break', x)
        S.add('drums', [(2 + P.jit(2), .25, 'kick', P.vel('drums', 78, x))], bar=k)   # v1: beat 3 was silent here
    elif sec == 'build':
        Band.drums(P, k, 'build', x)
    elif sec == 'tag':
        Band.drums(P, k, 'tag', x)
    elif sec == 'end':
        Band.drums(P, k, 'hit', x)
    else:
        kind = 'chorus' if big else ('verse' if sec in ('A1', 'A2', 'solo') else 'groove')
        Band.drums(P, k, kind, x, fill=last_of_sec or i % 8 == 7, crash=first and sec not in ('outro',),
                   open_hat=(i % 4 == 3 and not last_of_sec))
    if big:
        P.perc(k, 'chorus', x)
    elif sec in ('A2', 'solo'):
        P.perc(k, 'shaker16', x)
    if sec in ('intro', 'break', 'build') or big:
        P.claps(k, x, double=(i % 4 == 3))
    # ---------------- rhythm section
    if sec == 'intro':
        Band.guitar(P, k, ch, 'chorus', x * 0.7)
        continue
    bkind = {'break': 'break', 'build': 'build', 'tag': 'tag', 'end': 'end'}.get(sec, 'chorus' if big else 'verse')
    c1, n1 = ch.split()[0], (nxt.split()[0] if nxt else None)
    marks = {pt: len(S.parts[pt]['notes']) for pt in ('bass', 'ghost', 'keys', 'gtr', 'gtr_c')}
    Band.bass(P, k, c1, n1, bkind, x)
    kkind = {'groove': 'verse', 'A1': 'verse', 'A2': 'verse', 'inter': 'verse', 'solo': 'verse', 'outro': 'verse',
             'B1': 'chorus', 'B2': 'chorus', 'B3': 'chorus', 'break': 'break', 'build': 'pre', 'tag': 'tag', 'end': 'end'}[sec]
    Band.keys(P, k, c1, n1, kkind, x)
    if big or sec == 'build':
        Band.guitar(P, k, c1, 'chorus', x)
    elif sec not in ('break', 'tag', 'end'):
        Band.guitar(P, k, c1, 'verse', x, part='gtr_c')
    if len(ch.split()) == 2:      # two chords in the bar: the band moves (in parallel) to the second on beat 3
        c2 = ch.split()[1]
        sh = (PC[c2[:2] if len(c2) > 1 and c2[1] in '#b' else c2[:1]] - PC[c1[:2] if len(c1) > 1 and c1[1] in '#b' else c1[:1]]) % 12
        sh = sh - 12 if sh > 6 else sh
        for pt, m in marks.items():
            S.parts[pt]['notes'][m:] = [(t, d, p + sh if t >= k * 4 + 1.95 and not isinstance(p, str) else p, v)
                                        for t, d, p, v in S.parts[pt]['notes'][m:]]
    # ---------------- the horn section (flute + clarinet)
    if sec in ('A1', 'A2'):
        P.scale = E_MIX
        notes = P.line('flute', A_MEL[i], k, base=74, inten=x, late_ms=4, breath=False, stac_part='flute_s', played=True)
        S.add('clar_s', [(t + P.ms(5) + P.jit(3), d * .9, p - 12, max(1, v - 6)) for t, d, p, v in notes if d <= .5], bar=k)
        S.add('clar', [(t + P.ms(5) + P.jit(3), d * .9, p - 12, max(1, v - 6)) for t, d, p, v in notes if d > .5], bar=k)
        if sec == 'A2':
            S.add('glock', [(t + P.jit(3), d, p, min(80, v - 12)) for t, d, p, v in notes if d >= .5], bar=k)
    if sec == 'inter':
        P.mallet('keys', A_MEL[i], k, base=74, inten=x, oct=-1)
    if big:
        P.scale = E_MAJ
        notes = P.line('flute', B_MEL[i], k, base=80, inten=x, late_ms=5, scoop=.2, stac_part='flute_s', played=True)
        harm = P.harmonize(notes)
        S.add('clar', [(t + P.ms(7) + P.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d > .5], bar=k)
        S.add('clar_s', [(t + P.ms(7) + P.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d <= .5], bar=k)
        S.add('glock', [(t + P.jit(3), d, p, min(84, v - 12)) for t, d, p, v in notes if (t % 1) == 0 or sec == 'B3'], bar=k)
    if sec == 'solo':
        P.line('flute', SOLO[i], k, base=72 + 3 * i, inten=x, late_ms=6, scoop=.25, stac_part='flute_s')
        if i % 2 == 1:      # the clarinet backs the solo with soft pads
            S.add('clar', [(P.ms(15), 3.6, midi(p), P.vel('clar', 56, x)) for p in ('G4',)], bar=k)
    if sec == 'break' and i % 2 == 1:
        P.mallet('keys', '-:2 E5:.25 G5:.25 A5:.5 B5:1', k, base=62, inten=x)
    if sec == 'tag':
        hits = [(0, .5), (1.5, .4), (2.5, 1.2)] if i == 0 else [(0, .4), (.75, .4), (1.5, 2)]
        for t, d in hits:
            for p, part in (('B5', 'flute'), ('G#5', 'clar'), ('D5', 'clar')):
                S.add(part if d > .5 else part + '_s', [(t + P.ms(4), d, midi(p), 90)], bar=k)
    if sec == 'end':
        for p, part, v in (('E6', 'flute', 88), ('B5', 'clar', 82), ('G#5', 'clar', 80), ('E7', 'glock', 76)):
            S.add(part, [(0, 2.5, midi(p), v)], bar=k)

cap(S, {'drums': 116, 'bass': 112, 'flute': 104, 'flute_s': 100, 'perc': 100, 'clap': 104, 'clar': 100, 'clar_s': 98,
        'keys': 84, 'gtr': 104, 'gtr_c': 100})
