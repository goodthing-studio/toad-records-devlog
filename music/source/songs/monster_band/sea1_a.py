"""Monster Band 泡泡海底 1「阳光够到的地方」：「Sunbeam Shallows」 — 80 BPM, G minor (B theme in B-flat), 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Cuban Sandwich: 80 BPM, a relaxed Cuban
groove of piano montuno, bass and hand percussion, busy 16th-note texture but laid back, almost flat energy with one
quiet dip). Our own tune, chords and form: a slow son montuno in the shallow water where the sun still reaches.
The front line is a charanga (flute + violins); vibraphone "bubbles" float up between phrases.

  bars   section     lvl  intensity  what happens
  0-3    intro        0   .2 -> .35  vibes bubbles, guiro, soft congas; piano montuno sneaks in on bar 2, bass pickup
  4-7    groove       1   .5         montuno + baby bass tumbao + congas + bongos + guiro + son clave 3-2
  8-15   A theme      1   .55 -> .6  flute melody (G minor)
  16-23  B theme      2   .8 -> .85  violins + flute (B-flat major lift), cowbell on every beat, shaker 16ths
  24-31  A' theme     1   .55 -> .6  vibraphone melody, flute answers, violins hold soft pads
  32-39  B theme      2   .85 -> .9
  40-47  mambo        2   .95        flute riff calls / violin stabs answer, full percussion, conga roll into bar 48
  48-51  breakdown    0   .25 -> .4  just congas, bass and bubbles: deep blue for a moment
  52-59  B theme last 2   1.0        everybody, flute an octave up on the last four bars
  60-63  outro        1   .55 -> .35 montuno and bubbles drift away
  64     end          1              band stab + long chord

CC0 recordings only.  Run:  python3 render.py monster_band/sea1_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._sea import Sea, latin_kit

BPM = 80
VAMP = ['Gm7', 'C7', 'Gm7', 'C7']
A = ['Gm7', 'C7', 'Gm7', 'C7', 'Ebmaj7', 'D7', 'Gm7', 'D7']
BT = ['Cm7', 'F7', 'Bbmaj7', 'Ebmaj7', 'Am7b5', 'D7', 'Gm7', 'Gm7 D7']
MAMBO = ['Gm7', 'C7', 'Gm7', 'C7', 'Gm7', 'C7', 'Ebmaj7', 'D7']
DEEP = ['Gm7', 'C7', 'Gm7', 'D7']
PLAN = ([('intro', c) for c in VAMP] + [('groove', c) for c in VAMP] + [('A', c) for c in A] + [('B', c) for c in BT]
        + [('A2', c) for c in A] + [('B', c) for c in BT] + [('mambo', c) for c in MAMBO] + [('deep', c) for c in DEEP]
        + [('Blast', c) for c in BT] + [('outro', c) for c in VAMP] + [('end', 'Gm7')])
LEVEL = {'intro': 0, 'groove': 1, 'A': 1, 'B': 2, 'A2': 1, 'mambo': 2, 'deep': 0, 'Blast': 2, 'outro': 1, 'end': 1}
RAMP = {'intro': (.35, .45), 'groove': (.5, .5), 'A': (.55, .6), 'B': (.8, .86), 'A2': (.55, .6), 'mambo': (.95, .95),
        'deep': (.4, .5), 'Blast': (1.0, 1.0), 'outro': (.55, .35), 'end': (.5, .5)}
N = len(PLAN)
assert N == 65, N


def start_of(k):
    s = PLAN[k][0]
    while k > 0 and PLAN[k - 1][0] == s:
        k -= 1
    return k


def intensity(k):
    s = PLAN[k][0]
    a, b = RAMP[s]
    st = start_of(k)
    n = sum(1 for j in range(N) if PLAN[j][0] == s and start_of(j) == st)
    return a + (b - a) * ((k - st) / max(1, n - 1))


A_MEL = ['D5:.5 G5:.5 Bb5:.75 A5:.25 G5:.5 F5:.5 D5:1', '-:.5 E5:.5 G5:.5 Bb5:.5 A5:1.5 -:.5',
         'D5:.5 G5:.5 Bb5:.75 C6:.25 D6:.5 C6:.5 Bb5:1', 'A5:.75 G5:.25 E5:.5 G5:.5 C5:1.5 -:.5',
         'Bb4:.5 Eb5:.5 G5:.75 F5:.25 G5:.5 Bb5:.5 D6:1', 'C6:.5 A5:.5 F#5:.5 A5:.5 D5:1.5 -:.5',
         'G5:.5 Bb5:.5 D6:.75 C6:.25 Bb5:.5 A5:.5 G5:1', 'F#5:.75 G5:.25 A5:.5 C6:.5 Bb5:.5 A5:.5 -:1']
A_ANSWER = {1: '-:3 G5:.25 Bb5:.25 C6:.5', 3: '-:3 E5:.25 G5:.25 Bb5:.5', 5: '-:3.5 C6:.25 D6:.25',
            7: '-:3 D6:.25 C6:.25 A5:.5'}
B_MEL = ['G5:1 Eb5:.5 G5:.5 Bb5:1 C6:1', 'A5:1.5 F5:.5 Eb5:1 C5:1', 'D5:.5 F5:.5 Bb5:1 A5:.5 Bb5:.5 D6:1',
         'Eb6:1.5 D6:.5 Bb5:1 G5:1', 'C6:1 A5:.5 C6:.5 Eb6:1 D6:.5 C6:.5', 'A5:1.5 F#5:.5 D5:1 C6:1',
         'Bb5:1 G5:.5 Bb5:.5 D6:.75 C6:.25 Bb5:.5 A5:.5', 'G5:2 -:1 D5:.5 F#5:.5']
MAMBO_CALL = ['G5:.25 Bb5:.25 D6:.5 -:.5 D6:.25 C6:.25 Bb5:.5 G5:.5 -:1',
              'Bb5:.25 D6:.25 F6:.5 -:.5 F6:.25 Eb6:.25 D6:.5 Bb5:.5 -:1']
MAMBO_RESP = '[E5,Bb5]:.5 -:.5 [E5,Bb5]:.5 [G5,C6]:.5 -:1 [E5,Bb5]:.5 -:.5'
MAMBO_7 = '[Eb5,G5]:.5 -:.5 [Eb5,G5]:.5 [F5,Bb5]:.5 -:1 [G5,D6]:1'
MAMBO_8 = 'F#5:.5 A5:.5 C6:.5 D6:.5 Eb6:.5 D6:.5 C6:.5 A5:.5'

S = Song('sea1-a', BPM, 4, N, [LEVEL[s] for s, _ in PLAN], lead=0.3, tail=4.5, title='Sunbeam Shallows')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -3.0   # Cuban Sandwich is warm (pres -20): v2 sat at -14.9   # level 0 measured 10 dB under level 1 at -4: lifted
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Scala Milan Opera Hall', predelay=0.014), 0.45)
RENDER = {'master': master.chain(glue=1.6, tape=0.25, warmth=2.5, air=2.0, width=1.06, mid=-3)}
STR_EQ = [(2800, -7, 0.9), (6500, -3, 0.7)]   # violins owned 62% of 2-5 kHz in v1
S.part('piano', I.grand_piano(), db=-8, pan=-0.25, verb=0.16, hp=120, peq=[(800, -3, 1), (2800, -2, 1)])
S.part('bass', I.upright_bass(), db=-1, verb=0.04, hp=35)
S.part('perc', latin_kit(), db=-8, pan=0.3, verb=0.1)
S.part('perc2', latin_kit(), db=-15, pan=-0.35, verb=0.1, peq=[(3500, -3, 1)])
S.part('clave', latin_kit(), db=-16, pan=0.12, verb=0.12)
S.part('bell', latin_kit(), db=-16, pan=-0.15, verb=0.1)
S.part('flute', I.orch('flute', 'sus'), db=-5, pan=0.1, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-8, pan=0.1, verb=0.26, hp=250, peq=[(1000, -2, 1)])
S.part('vln', I.violins_sus(), db=-10, pan=-0.2, verb=0.32, hp=250, lp=7000, peq=STR_EQ)
S.part('vln_pad', I.violins_sus(), db=-13, pan=-0.3, verb=0.35, hp=250, lp=8000, peq=STR_EQ)
S.part('vib', I.vibraphone(), db=-9, pan=0.25, verb=0.3, hp=180, peq=[(900, -2, 1)])

B = Sea(S, seed=313, key_pc=7, minor=True)
G_MIN = [(7 + x) % 12 for x in (0, 2, 3, 5, 7, 9, 10)]
BB_MAJ = [(10 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]

for k, (sec, ch) in enumerate(PLAN):
    nxt = PLAN[k + 1][1] if k + 1 < N else None
    nsec = PLAN[k + 1][0] if k + 1 < N else None
    x = intensity(k)
    i = k - start_of(k)
    big = sec in ('B', 'mambo', 'Blast')
    # ---------------- percussion
    if sec in ('intro', 'deep'):
        B.congas(k, 'soft', x)
        B.guiro(k, x, kind='full' if sec == 'deep' or i >= 2 else 'soft')
        if sec == 'deep':
            B.clave(k, x)
    elif sec == 'end':
        S.add('perc', [(0, .25, 'conga', 96), (0, .25, 'tumba', 100)], bar=k)
        S.add('perc2', [(0, .25, 'guiro', 80)], bar=k)
        S.add('bell', [(0, .25, 'cowbell', 96)], bar=k)
    else:
        B.congas(k, 'tumbao', x)
        if nsec != sec and nsec in ('B', 'Blast', 'mambo', 'deep') or (sec == 'mambo' and i == 7):
            S.parts['perc']['notes'] = [nn for nn in S.parts['perc']['notes'] if not (nn[0] >= k * 4 + 2 - 0.05 and nn[0] < k * 4 + 4)]
            B.congas(k, 'roll', x)
        B.guiro(k, x)
        B.clave(k, x)
        if sec not in ('outro',):
            B.bongos(k, x)
        if big:
            B.cowbell(k, x)
            B.shaker(k, x, sixteenth=True)
        elif sec in ('A2',):
            B.shaker(k, x)
    # ---------------- bass + piano
    if sec == 'intro':
        if i == 3:
            S.add('bass', [(3.5 + B.ms(2), .5, midi('G2'), B.vel('bass', 84, x))], bar=k)
        if i >= 1:
            B.montuno(k, ch, nxt, x * (0.6 + 0.2 * i))
    elif sec == 'deep':
        B.bass(k, ch, nxt, 'soft', x)
        B.montuno(k, ch, nxt, x, kind='pads')
    elif sec == 'end':
        B.bass(k, ch, None, 'end', x)
        S.add('piano', [(0, 3, midi(p), 92) for p in ('G3', 'D4', 'F4', 'Bb4', 'D5', 'G5')], bar=k)
    else:
        B.bass(k, ch, nxt, 'full', x)
        B.montuno(k, ch, nxt, x)
    # ---------------- bubbles
    if sec in ('intro', 'deep', 'outro') or (sec == 'groove' and i % 2 == 1):
        B.bubbles(k, ch, x)
    # ---------------- melodies
    if sec == 'A':
        B.scale = G_MIN
        B.line('flute', A_MEL[i], k, base=76, inten=x, late_ms=10, scoop=.25, stac_part='flute_s')
    if sec == 'A2':
        B.line('vib', A_MEL[i], k, base=76, inten=x, late_ms=3, breath=False)
        if i in A_ANSWER:
            B.line('flute', A_ANSWER[i], k, base=72, inten=x, late_ms=12, breath=False, stac_part='flute_s')
        vc = B.montuno_voicing(ch.split()[0])
        S.add('vln_pad', [(B.ms(20), 3.8, p, B.vel('vln_pad', 58, x, .3)) for p in vc[1:3]], bar=k)
    if sec in ('B', 'Blast'):
        B.scale = BB_MAJ if i < 4 else G_MIN
        notes = B.line('vln', B_MEL[i], k, base=78, inten=x, late_ms=14, scoop=.2, breath=True)
        up = sec == 'Blast' and i >= 4
        S.add('flute', [(t + B.ms(9) + B.jit(4), d * .92, p + (12 if up and p <= 81 else 0), min(100, v - (4 if up else 8)))
                                              for t, d, p, v in notes if d > .5], bar=k)
        S.add('flute_s', [(t + B.ms(9) + B.jit(4), d * .9, p + (12 if up and p <= 81 else 0), min(98, v - 6))
                          for t, d, p, v in notes if d <= .5], bar=k)
        if sec == 'Blast':
            S.add('vib', [(t + B.jit(3), d, p - 12, min(90, v - 16)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
    if sec == 'mambo':
        if i in (6, 7):
            if i == 6:
                notes = B.line('vln', MAMBO_7, k, base=88, inten=x, late_ms=4, breath=False)
            else:
                B.line('flute', MAMBO_8, k, base=92, inten=x, late_ms=4, breath=False, stac_part='flute_s')
                B.line('vln', MAMBO_8, k, base=82, inten=x, late_ms=6, oct=-1, breath=False)
        elif i % 2 == 0:
            B.line('flute', MAMBO_CALL[(i // 2) % 2], k, base=92, inten=x, late_ms=4, breath=False, stac_part='flute_s')
        else:
            B.line('vln', MAMBO_RESP, k, base=88, inten=x, late_ms=4, breath=False)
    if sec == 'end':
        for p, part, v in (('G5', 'flute', 84), ('D5', 'vln', 80), ('Bb5', 'vln', 78), ('G6', 'vib', 70)):
            S.add(part, [(0, 3.2, midi(p), v)], bar=k)

for _p in ('vib',):     # let the vibes ring (pedal down): the damper cut short notes with a tick
    S.parts[_p]['notes'] = [(t, max(d, 1.0), p, v) for t, d, p, v in S.parts[_p]['notes']]
CAP = {'bell': 104, 'clave': 100, 'piano': 108, 'bass': 110, 'flute': 102, 'flute_s': 100, 'vln': 96, 'perc': 108, 'perc2': 100, 'vib': 96}
for _n, _c in CAP.items():
    S.parts[_n]['notes'] = [(t, d, p, min(_c, v)) for t, d, p, v in S.parts[_n]['notes']]
