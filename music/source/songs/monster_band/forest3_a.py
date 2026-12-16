"""Monster Band 糖果森林 3（Boss）「萤火虫出来跳舞了」：「Firefly Dance」 — 118 BPM, A major (duel in F# minor), 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Montauk Point: 118 BPM, major key, a simple
clean guitar + bass + drums combo, bright and bouncy, a quiet start, a long bright second half). Our own riff, tunes
and form: dusk in the candy forest, fireflies blink on (glockenspiel + vibes twinkles), a clean guitar riff gets the
band dancing - and the Firefly Queen challenges them to a duel (8 bars): she sings a spell (flute + clarinet +
glock), the band answers in unison (guitar + marimba + uke), two bars each. Then the victory chorus.

  bars   section   lvl  intensity  what happens
  0-7    intro      0   .35 -> .45 fireflies blink on, soft guitar chords, clave dew drops; fill into the groove
  8-15   A1         1   .5         the guitar riff + bass + kit + shaker
  16-23  A2         1   .55 -> .6  flute tune over the riff (riff steps back)
  24-31  B1         2   .85        chorus hook: flute, clarinet a third below, glock; claps + tambourine
  32-35  inter      1   .55        riff alone
  36-43  A3         1   .6         marimba tune, flute answers
  44-51  B2         2   .9
  52-55  hush       0   .4 -> .45  only the fireflies, bass and the clave: the Queen arrives
  56-57  build      1   .6 -> .85  snare 8ths -> 16ths
  58-65  BOSS       2   1.0        call (flute + clarinet + glock) / answer (guitar + marimba + uke), crash every 2 bars
  66-73  victory    2   .95        the chorus again, glock on every note
  74-77  outro      1   .55 -> .35 the riff, thinning out, fireflies
  78     end        1

Run:  python3 render.py monster_band/forest3_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._forest import Forest, hand_perc, uke, chords_of
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 118
LOOP = ['A', 'Dmaj7', 'F#m7', 'E7sus E7']
A = ['A', 'A D', 'F#m7', 'D E', 'A', 'A D', 'Bm7', 'D E']
B = ['D E', 'C#m7 F#m7', 'Bm7 E7', 'A A7', 'D E', 'C#m7 F#m', 'Bm7 E7', 'A']
BOSS = ['F#m', 'F#m', 'D', 'D', 'Bm', 'Bm', 'E7sus', 'E7']
HUSH = ['Dmaj7', 'C#m7', 'Bm7', 'E7sus']
F = Form([('intro', LOOP * 2), ('A1', A), ('A2', A), ('B1', B), ('inter', LOOP), ('A3', A), ('B2', B), ('hush', HUSH),
          ('build', ['E7sus', 'E7']), ('boss', BOSS), ('victory', B), ('outro', LOOP), ('end', ['A'])],
         levels={'intro': 0, 'A1': 1, 'A2': 1, 'B1': 2, 'inter': 1, 'A3': 1, 'B2': 2, 'hush': 0, 'build': 1, 'boss': 2,
                 'victory': 2, 'outro': 1, 'end': 1},
         ramps={'intro': (.35, .45), 'A1': (.5, .5), 'A2': (.55, .6), 'B1': (.85, .85), 'inter': (.55, .55),
                'A3': (.6, .6), 'B2': (.9, .9), 'hush': (.4, .45), 'build': (.6, .85), 'boss': (1.0, 1.0),
                'victory': (.95, .95), 'outro': (.55, .35), 'end': (.4, .4)})
N = F.N
assert N == 79, N

RIFF = {'A': 'A4:.5 C#5:.5 E5:.25 F#5:.25 E5:.5 C#5:.5 A4:.5 B4:.5 C#5:.5',
        'A D': 'A4:.5 C#5:.5 E5:.5 C#5:.5 D5:.5 F#5:.5 A5:.5 F#5:.5',
        'F#m7': 'F#4:.5 A4:.5 C#5:.25 E5:.25 C#5:.5 A4:.5 F#4:.5 E4:.5 F#4:.5',
        'D E': 'D5:.5 F#5:.5 A5:.5 F#5:.5 E5:.5 G#5:.5 B5:.5 G#5:.5',
        'Bm7': 'B4:.5 D5:.5 F#5:.25 A5:.25 F#5:.5 D5:.5 B4:.5 A4:.5 B4:.5',
        'Dmaj7': 'D5:.5 F#5:.5 A5:.25 C#6:.25 A5:.5 F#5:.5 D5:.5 E5:.5 F#5:.5',
        'E7sus E7': 'E5:.5 A5:.5 B5:.5 A5:.5 G#5:.5 B5:.5 D6:.5 B5:.5'}
TUNE = ['E5:1.5 C#5:.5 E5:1 A5:1', 'G#5:.5 A5:.5 F#5:1 -:.5 D5:.5 F#5:1', 'A5:1.5 F#5:.5 E5:1 C#5:1',
        'D5:1 F#5:1 E5:1.5 -:.5', 'E5:1.5 C#5:.5 E5:1 A5:.5 B5:.5', 'C#6:1 B5:.5 A5:.5 F#5:1 A5:1',
        'B5:1 A5:.5 F#5:.5 D5:1 F#5:1', 'E5:2 -:1 B4:.5 C#5:.5']
A3_ANSWER = {1: '-:3 A5:.5 C#6:.5', 3: '-:2.5 B5:.5 G#5:.5 E5:.5', 5: '-:3 C#6:.5 E6:.5', 7: '-:2 B5:.5 A5:.5 G#5:.5 E5:.5'}
HOOK = ['F#5:.5 A5:.5 -:.5 F#5:.5 G#5:.5 B5:.5 -:.5 G#5:.5', 'C#6:1 B5:.5 G#5:.5 A5:1 F#5:1',
        'D6:.5 C#6:.5 B5:.5 F#5:.5 G#5:.5 B5:.5 D6:.5 E6:.5', 'C#6:2 -:.5 E5:.5 G5:.5 A5:.5',
        'F#5:.5 A5:.5 -:.5 F#5:.5 G#5:.5 B5:.5 -:.5 E6:.5', 'E6:1 C#6:.5 B5:.5 A5:1 C#6:1',
        'D6:.5 B5:.5 F#5:.5 A5:.5 G#5:.5 B5:.5 E6:.5 D6:.5', 'C#6:2 -:2']
CALL = ['F#5:.25 A5:.25 C#6:.5 -:.5 C#6:.5 E6:.5 -:.5 F#6:1', 'D5:.25 F#5:.25 A5:.5 -:.5 A5:.5 C6:.5 -:.5 D6:1',
        'B4:.25 D5:.25 F#5:.5 -:.5 F#5:.5 A5:.5 -:.5 B5:1', 'E5:.25 E5:.25 A5:.5 -:.5 B5:.25 B5:.25 D6:.5 -:.5 E6:.5 -:.5']
ANSWER = ['F#4:.25 A4:.25 C#5:.5 -:.5 C#5:.5 E5:.5 -:.5 F#5:1', 'D4:.25 F#4:.25 A4:.5 -:.5 A4:.5 C5:.5 -:.5 D5:1',
          'B3:.25 D4:.25 F#4:.5 -:.5 F#4:.5 A4:.5 -:.5 B4:1', 'E4:.25 E4:.25 G#4:.5 -:.5 B4:.25 B4:.25 D5:.5 -:.5 E5:1']
check_bars(RIFF, TUNE, A3_ANSWER, HOOK, CALL, ANSWER)

S = Song('forest3-a', BPM, 4, N, F.level_list(), lead=0.3, tail=4.0, title='Firefly Dance')
S.boss_bar = F.first('boss')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Musikvereinsaal', predelay=0.012), 0.5)
RENDER = {'master': master.chain(glue=1.6, tape=0.2, warmth=2.0, air=2.5, width=1.06, mid=-3)}
W_EQ = [(1000, -2, 1), (2800, -3, 1)]
S.part('drums', I.virtuosity_kit(), db=-1, verb=0.08)
S.part('bass', I.electric_bass(), db=-1, verb=0.03, hp=30)
S.part('uke', uke(), db=-11, pan=-0.3, verb=0.14, hp=200, lp=6500, peq=[(1000, -2, 1), (2600, -3, 1)])
S.part('gtr', I.guitar('clean', body='green'), db=-6, pan=0.25, verb=0.16, hp=150, peq=[(2600, -2, 1)])
S.part('gtr_c', I.guitar('clean', body='black'), db=-12, pan=-0.35, verb=0.18, hp=160, peq=[(2600, -2, 1)])
S.part('flute', I.orch('flute', 'sus'), db=-5, pan=0.12, verb=0.24, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-8, pan=0.12, verb=0.24, hp=250, peq=[(1000, -2, 1)])
S.part('clar', I.orch('clarinet', 'sus'), db=-8, pan=-0.14, verb=0.24, hp=150, peq=W_EQ)
S.part('clar_s', I.orch('clarinet', 'stac'), db=-11, pan=-0.14, verb=0.24, hp=150, peq=W_EQ)
S.part('glock', I.glock(), db=-16, pan=0.3, verb=0.35, lp=5500, peq=[(3000, -4, 1)])
S.part('vib', I.vibraphone(), db=-10, pan=-0.25, verb=0.35, hp=180, peq=[(900, -2, 1)])
S.part('marimba', I.marimba(), db=-6, pan=0.2, verb=0.16, hp=120)
S.part('perc', hand_perc(), db=-14, pan=0.35, verb=0.1)
S.part('clap', hand_perc(), db=-17, pan=-0.1, verb=0.14)
S.part('tick', hand_perc(), db=-12, pan=-0.25, verb=0.16)

P = Forest(S, seed=331, key_pc=9)
A_MAJ = [(9 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
FS_MIN = [(6 + x) % 12 for x in (0, 2, 3, 5, 7, 8, 10)]


def fireflies(k, spec, x, density=0.5, part='glock'):
    """Twinkles: chord / pentatonic notes high up, on random 8ths, some doubled softly on the vibes."""
    cs = chords_of(spec)
    n, nv = [], []
    for j in range(8):
        if P.r.random() > density:
            continue
        t = j * .5
        c = next(c for c, t0, d0 in reversed(cs) if t >= t0 - 1e-6)
        pc, iv = parse(c)
        p = 84 + ((pc + P.r.choice(iv[:3]) - 84) % 12) + (12 if P.r.random() < 0.3 else 0)
        n.append((t + P.jit(4), 1.0, p, P.vel(part, 60 + P.r.randint(-8, 10), x, .3)))
        if P.r.random() < 0.35:
            nv.append((t + P.jit(4), 1.5, p - 12, P.vel('vib', 52, x, .3)))
    S.add(part, n, bar=k)
    S.add('vib', nv, bar=k)


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('B1', 'B2', 'victory', 'boss')
    P.scale = FS_MIN if sec == 'boss' else A_MAJ
    # ---------------- drums & percussion
    if sec in ('intro', 'hush'):
        P.drums(k, 'sleepy', x, fill=(sec == 'intro' and i == 7))
        P.perc(k, 'tick', x, part='tick')
    elif sec == 'build':
        P.drums(k, 'build', x)
        P.perc(k, 'shaker16', x)
        P.claps(k, x, double=(i == 1))
    elif sec == 'end':
        P.drums(k, 'hit', x)
    elif big:
        P.drums(k, 'chorus', x, fill=last_of_sec or (i == 3 and sec != 'boss'), crash=first or i == 4 or (sec == 'boss' and i % 2 == 0))
        P.perc(k, 'chorus', x)
        P.claps(k, x, double=(i % 4 == 3))
    else:
        P.drums(k, 'verse', x, fill=last_of_sec or i == 7, crash=first and sec != 'outro')
        P.perc(k, 'shaker16' if sec in ('A2', 'A3') else 'shaker8', x)
    # ---------------- bass
    if sec in ('intro', 'hush'):
        if sec == 'hush' or i >= 4:
            P.bass(k, ch, nxt, 'sleepy', x)
    elif sec == 'build':
        P.bass(k, ch, nxt, 'build', x)
    elif sec == 'end':
        P.bass(k, ch, None, 'end', x)
    else:
        P.bass(k, ch, nxt if nsec else None, 'chorus' if big else 'verse', x)
    # ---------------- uke / rhythm guitar
    if sec in ('intro', 'hush'):
        if sec == 'intro' and i >= 2:
            P.uke_bar(k, ch, 'sleepy', x)
        P.guitar_arp(k, ch, x, part='gtr_c', base=52, shape=(0, 2, 1, 3, 1, 2, 0, 2))
    elif sec == 'end':
        P.uke_bar(k, ch, 'onebeat', x)
    elif sec == 'build':
        P.uke_bar(k, ch, 'eighths', x)
    elif sec == 'boss':
        if i % 2 == 0:
            P.uke_bar(k, ch, 'island', x)
    else:
        P.uke_bar(k, ch, 'chorus' if big else ('island' if k % 2 == 0 else 'island2'), x)
    # ---------------- fireflies
    if sec in ('intro', 'hush'):
        fireflies(k, ch, x, density=0.45 if sec == 'intro' else 0.55)
    elif sec == 'outro':
        fireflies(k, ch, x, density=0.3)
    # ---------------- the riff
    if sec in ('A1', 'inter', 'outro') or (sec in ('A2', 'A3') and i % 2 == 0):
        P.mallet('gtr', RIFF[ch], k, base=80 if sec in ('A1', 'inter') else 68, inten=x, late_ms=3, cap=108)   # on-beats lead (v1: '&' as loud as 2 and 4)
    # ---------------- tunes
    if sec == 'A2':
        P.line('flute', TUNE[i], k, base=74, inten=x, late_ms=8, scoop=.2, stac_part='flute_s')
    if sec == 'A3':
        P.line('marimba', TUNE[i], k, base=74, inten=x, late_ms=2, breath=False, cap=84)
        if i in A3_ANSWER:
            P.line('flute', A3_ANSWER[i], k, base=68, inten=x, late_ms=10, breath=False, stac_part='flute_s')
    if sec in ('B1', 'B2', 'victory'):
        notes = P.line('flute', HOOK[i], k, base=80, inten=x, late_ms=6, scoop=.2, stac_part='flute_s', played=True)
        harm = P.harmonize(notes)
        S.add('clar', [(t + P.ms(7) + P.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d > .5], bar=k)
        S.add('clar_s', [(t + P.ms(7) + P.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d <= .5], bar=k)
        S.add('glock', [(t + P.jit(3), d, p, min(84, v - 12)) for t, d, p, v in notes
                        if (t % 1) == 0 or sec == 'victory'], bar=k)
    if sec == 'boss':
        if i % 2 == 0:      # the Queen's spell
            notes = P.line('flute', CALL[i // 2], k, base=88, inten=x, late_ms=3, breath=False, stac_part='flute_s', played=True)
            S.add('clar_s', [(t + P.ms(4), d, p - 12, min(96, v - 6)) for t, d, p, v in notes], bar=k)
            S.add('glock', [(t, d, p + 12, min(86, v - 10)) for t, d, p, v in notes], bar=k)
        else:               # the band answers in unison
            notes = P.line('gtr', ANSWER[i // 2], k, base=96, inten=x, late_ms=2, breath=False, played=True)
            P.mallet('marimba', ANSWER[i // 2], k, base=80, inten=x, oct=1)
            S.add('bass', [(t + P.ms(3), min(d, .45), p - 24 if p - 24 >= 28 else p - 12, min(108, v)) for t, d, p, v in notes
                           if (t % 1) == 0], bar=k)
    if sec == 'end':
        for p, part, v in (('A5', 'flute', 76), ('C#5', 'clar', 70), ('E6', 'glock', 70), ('A5', 'vib', 66)):
            S.add(part, [(0, 3, midi(p), v)], bar=k)
        S.add('gtr', [(P.ms(j * 9), 3, midi(p), 80) for j, p in enumerate(('A3', 'E4', 'A4', 'C#5', 'E5'))], bar=k)

ring(S, ['vib'])
cap(S, {'drums': 112, 'bass': 110, 'flute': 104, 'flute_s': 100, 'uke': 104, 'perc': 100, 'clap': 104, 'clar': 100,
        'clar_s': 98, 'marimba': 84, 'gtr': 104, 'gtr_c': 90})
