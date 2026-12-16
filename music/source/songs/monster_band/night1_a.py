"""Monster Band 沉睡雪山 1「呼噜声里的黄昏」：「Snoring Dusk」 — 100 BPM, D minor, 4/4, straight 8ths.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Jazz Brunch: 100 BPM, a relaxed minor-key
jazz combo - electric piano, organ, guitar, bass, drums - beats 1 and 3 leaning, light straight 8ths, an even,
cafe-calm energy). Our own tunes, changes and form: dusk in a snowed-in cabin, the monsters dozing by the stove.
A small jazz band (brushes, upright bass, piano, hollow-body guitar, vibes, tenor sax) and a bassoon that snores.

  bars   section    lvl  intensity   what happens
  0-3    intro       0   .15 -> .3   piano alone on soft chords, the bassoon snores, a sleigh-bell shimmer; brush stir
  4-7    groove      1   .4          brushes + bass 2-feel + piano + guitar on 2 & 4
  8-15   A1          1   .45 -> .55  tenor sax tune
  16-23  B1          2   .75 -> .8   sax + vibes an octave up, walking bass, brush on the ride
  24-31  A2          1   .5 -> .55   vibes take the tune, sax answers low
  32-39  solo        1   .55 -> .75  piano solo, building
  40-47  B2          2   .8 -> .88
  48-53  snooze      0   .2 -> .25   everyone nods off: bass long notes, brush stir, snores, glock snowflakes
  54-55  build       1   .5 -> .75   someone wakes with a start: brush snare 8ths -> 16ths
  56-63  A3          1   .65 -> .7   sax tune, vibes doubling
  64-71  B3          2   1.0         everybody, guitar doubles the tune
  72-75  outro       1   .5 -> .3    back to the intro, a last snore
  76-77  tag         1   .4          vibes and piano wind down
  78     end         1

CC0 recordings only.  Run:  python3 render.py monster_band/night1_a
"""
from engine import Song, midi
import instruments as I
import master
import rooms
from songs.monster_band._snow import Snow

BPM = 100
A = ['Dm9', 'Dm9', 'Gm9', 'C13', 'Fmaj7', 'Bbmaj7', 'Em7b5', 'A7']
B = ['Bbmaj7', 'A7', 'Dm9', 'G13', 'Gm9', 'C13', 'Fmaj7', 'A7sus A7']
LOOP = ['Dm9', 'Gm9', 'Dm9', 'A7sus A7']
SNOOZE = ['Dm9', 'Bbmaj7', 'Dm9', 'Bbmaj7', 'Gm9', 'A7sus']
PLAN = ([('intro', c) for c in LOOP] + [('groove', c) for c in LOOP] + [('A1', c) for c in A] + [('B1', c) for c in B]
        + [('A2', c) for c in A] + [('solo', c) for c in A] + [('B2', c) for c in B] + [('snooze', c) for c in SNOOZE]
        + [('build', 'A7sus'), ('build', 'A7')] + [('A3', c) for c in A] + [('B3', c) for c in B]
        + [('outro', c) for c in LOOP] + [('tag', 'Gm9'), ('tag', 'A7sus A7'), ('end', 'Dm9')])
LEVEL = {'intro': 0, 'groove': 1, 'A1': 1, 'B1': 2, 'A2': 1, 'solo': 1, 'B2': 2, 'snooze': 0, 'build': 1, 'A3': 1,
         'B3': 2, 'outro': 1, 'tag': 1, 'end': 1}
RAMP = {'intro': (.3, .4), 'groove': (.4, .4), 'A1': (.45, .55), 'B1': (.75, .8), 'A2': (.5, .55), 'solo': (.55, .75),
        'B2': (.8, .88), 'snooze': (.3, .35), 'build': (.5, .75), 'A3': (.65, .7), 'B3': (1.0, 1.0), 'outro': (.5, .3),
        'tag': (.4, .4), 'end': (.4, .4)}
N = len(PLAN)
assert N == 79, N


def start_of(k):
    s = PLAN[k][0]
    while k > 0 and PLAN[k - 1][0] == s:
        k -= 1
    return k


def intensity(k):
    s = PLAN[k][0]
    a, b = RAMP[s]
    st = start_of(k)
    n = 1
    while st + n < N and PLAN[st + n][0] == s:
        n += 1
    return a + (b - a) * ((k - st) / max(1, n - 1))


A_MEL = ['-:.5 A3:.5 D4:.5 E4:.5 F4:1 E4:.5 D4:.5', 'C4:.5 A3:.5 -:.5 C4:.5 D4:2',
         '-:.5 Bb3:.5 D4:.5 F4:.5 A4:1 G4:.5 F4:.5', 'E4:.5 D4:.5 -:.5 E4:.5 G4:1.5 -:.5',
         '-:.5 C4:.5 F4:.5 A4:.5 C5:.75 A4:.25 G4:.5 E4:.5', 'F4:1 D4:.5 F4:.5 A4:2',
         'G4:.5 Bb4:.5 D5:.5 C5:.5 Bb4:.5 G4:.5 E4:1', 'C#4:.5 E4:.5 G4:.5 Bb4:.5 A4:1.5 -:.5']
A3_MEL = ['-:.5 A3:.5 D4:.5 E4:.25 F4:.25 A4:1 E4:.5 D4:.5', 'C4:.5 A3:.5 -:.5 C4:.25 E4:.25 D4:2',
          '-:.5 Bb3:.5 D4:.5 F4:.5 A4:.5 Bb4:.5 G4:.5 F4:.5', 'E4:.5 D4:.5 -:.5 E4:.5 G4:.5 Bb4:1 -:.5',
          '-:.5 C4:.5 F4:.5 A4:.5 C5:.75 A4:.25 G4:.5 E4:.5', 'F4:1 D4:.5 F4:.5 A4:1.5 C5:.5',
          'Bb4:.5 G4:.5 D5:.5 C5:.5 Bb4:.5 G4:.5 E4:1', 'C#4:.5 E4:.5 G4:.5 Bb4:.5 A4:2']
A2_ANSWER = {1: '-:2.5 F3:.5 A3:.5 C4:.5', 5: '-:2.5 D4:.5 C4:.5 A3:.5', 7: '-:3 E3:.5 A3:.5'}
B_MEL = ['D5:1 C5:.5 D5:.5 F5:1.5 -:.5', 'E5:.75 C#5:.25 A4:.5 G4:.5 E4:1 -:1',
         '-:.5 D4:.5 F4:.5 A4:.5 C5:.5 E5:1 D5:.5', 'B4:1 A4:.5 B4:.5 E5:1.5 -:.5',
         'Bb4:1 A4:.5 Bb4:.5 D5:.75 F5:.25 -:1', 'E5:.5 D5:.5 C5:.5 Bb4:.5 A4:1 G4:1',
         'A4:.5 C5:.5 E5:.5 F5:.5 E5:.5 C5:.5 A4:1', 'D5:2 C#5:2']
SOLO = ['A4:.5 C5:.5 D5:.5 E5:.5 F5:.5 E5:.5 D5:.5 C5:.5', 'A4:.5 F4:.5 -:.5 E4:.25 F4:.25 A4:.5 C5:.5 E5:1',
        'D5:.5 Bb4:.5 A4:.5 G4:.5 F4:.5 A4:.5 Bb4:.5 D5:.5', 'E5:.5 G5:.5 F5:.25 E5:.25 D5:.5 Bb4:.5 A4:.5 G4:1',
        '-:.5 E5:.5 F5:.5 A5:.5 G5:.5 E5:.5 C5:.5 A4:.5', 'Bb4:.5 D5:.5 F5:.5 A5:.5 C6:1 A5:.5 F5:.5',
        'G5:.5 E5:.5 D5:.5 Bb4:.5 G4:.5 Bb4:.5 D5:.5 E5:.5', 'F5:.5 E5:.5 C#5:.5 Bb4:.5 A4:.5 G4:.5 E4:1']
FLAKES = ['A6:1 -:1 E6:.5 -:1.5', '-:1 D7:.5 -:.5 A6:1 -:1', 'F6:1 -:1.5 C7:.5 -:1', '-:2 E6:1 A6:1']

S = Song('night1-a', BPM, 4, N, [LEVEL[s] for s, _ in PLAN], lead=0.3, tail=4.5, title='Snoring Dusk')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -3.0   # Jazz Brunch is dark (pres -21): v2 sat at -15   # level 0 measured 10 dB under level 1 at -4: lifted
IR = rooms.blend(rooms.ir('Masonic Lodge'), rooms.ir('Musikvereinsaal', predelay=0.012), 0.4)
RENDER = {'master': master.chain(glue=1.5, tape=0.3, warmth=2.5, air=2.0, width=1.05, mid=-3)}
S.part('drums', I.big_rusty_kit('brushes'), db=-2, verb=0.1, peq=[(3500, -3, 0.9)])
S.part('bass', I.upright_bass(), db=-1, verb=0.05, hp=35)
S.part('piano', I.grand_piano(), db=-6, pan=-0.22, verb=0.18, hp=100, peq=[(800, -2, 1)])
S.part('solo', I.grand_piano(), db=-4, pan=-0.1, verb=0.18, hp=120, peq=[(800, -2, 1)])
S.part('gtr', I.guitar('clean', body='black'), db=-12, pan=0.35, verb=0.12, hp=150)
S.part('gtr_mel', I.guitar('clean', body='green'), db=-9, pan=0.3, verb=0.16, hp=150)
S.part('sax', I.tenor_sax(), db=-4, pan=0.08, verb=0.24, hp=110, lp=7500, peq=[(1000, -2, 0.8), (2500, -6, 1)])   # v1: sax owned 41% of 2-5 kHz
S.part('sax_s', I.tenor_sax('Staccato'), db=-7, pan=0.08, verb=0.24, hp=110, lp=7500, peq=[(1000, -2, 0.8), (2500, -4, 1)])
S.part('vib', I.vibraphone(), db=-9, pan=0.25, verb=0.3, hp=180, peq=[(900, -2, 1)])
S.part('bsn', I.orch('bassoon', 'sus'), db=-8, pan=-0.15, verb=0.25, hp=50)
S.part('bsn_s', I.orch('bassoon', 'stac'), db=-11, pan=-0.15, verb=0.25, hp=50)
S.part('glock', I.glock(), db=-19, pan=0.35, verb=0.4, lp=5500, peq=[(3000, -4, 1)])
S.part('bells', I.vcsl_perc(), db=-20, pan=-0.3, verb=0.3)

BAND = Snow(S, seed=417, key_pc=2, minor=True)
D_MIN = [(2 + x) % 12 for x in (0, 2, 3, 5, 7, 9, 10)]
BAND.scale = D_MIN

for k, (sec, ch) in enumerate(PLAN):
    nxt = PLAN[k + 1][1] if k + 1 < N else None
    nsec = PLAN[k + 1][0] if k + 1 < N else None
    x = intensity(k)
    i = k - start_of(k)
    first = i == 0
    last_of_sec = nsec != sec
    big = sec in ('B1', 'B2', 'B3')
    # ---------------- drums
    if sec in ('intro',):      # a soft brush pulse so every beat is there from the start
        BAND.drums(k, 'snooze', x)
        if i == 3:
            S.add('drums', [(3.5, .25, 'snare', 46)], bar=k)
    elif sec in ('snooze',):
        BAND.drums(k, 'snooze', x)
    elif sec == 'build':
        BAND.drums(k, 'build', x)
    elif sec == 'end':
        BAND.drums(k, 'hit', x)
    elif sec in ('tag',):
        BAND.drums(k, 'snooze', x)
    else:
        BAND.drums(k, 'B' if big else 'A', x, fill=last_of_sec or (i % 8 == 7),
                   crash=first and sec in ('B1', 'B2', 'B3', 'A1', 'A3'))
    # ---------------- bass
    if sec == 'intro':
        if i == 3:
            S.add('bass', [(3 + BAND.ms(3), .9, midi('A1'), BAND.vel('bass', 70, x))], bar=k)
    elif sec in ('snooze',):
        BAND.bass(k, ch, nxt, 'snooze', x)
    elif sec == 'build':
        BAND.bass(k, ch, nxt, 'walk', x)
    elif sec == 'end':
        BAND.bass(k, ch, None, 'end', x)
    else:
        BAND.bass(k, ch, nxt, 'walk' if big or sec == 'solo' and i >= 4 else 'two', x)
    # ---------------- piano + guitar
    if sec in ('intro', 'outro', 'tag'):
        BAND.comp(k, ch, nxt, 'held', x + 0.1)
    elif sec == 'snooze':
        if i % 2 == 0:
            BAND.comp(k, ch, nxt, 'held', x)
    elif sec == 'solo':
        BAND.comp(k, ch, nxt, 'A', x * 0.8, lo=48, hi=64)
    elif sec != 'end':
        BAND.comp(k, ch, nxt, 'B' if big else 'A', x)
    if sec not in ('intro', 'snooze', 'tag', 'end', 'outro') or (sec == 'outro' and i < 2):
        BAND.guitar24(k, ch, x)
    # ---------------- colour: snores, bells, snowflakes
    if sec == 'intro' and i in (0, 2):
        BAND.snore(k, x, deep=midi('D2'))
    if sec == 'snooze' and i in (1, 3, 5):
        BAND.snore(k, x, deep=midi('D2') if i != 5 else midi('C2'))
    if sec == 'outro' and i == 2:
        BAND.snore(k, x, deep=midi('D2'))
    if sec in ('intro', 'outro') and i == 0:
        S.add('bells', [(0, .25, 'sleigh', 60), (2, .25, 'tri', 40)], bar=k)
    if sec == 'snooze':
        BAND.music_box('glock', FLAKES[i % 4], k, base=60, inten=x)
    # ---------------- tunes
    if sec == 'A1':
        BAND.line('sax', A_MEL[i], k, base=50, inten=x, late_ms=12, scoop=.4, stac_part='sax_s')
    if sec == 'A2':
        BAND.line('vib', A_MEL[i], k, base=80, inten=x, oct=1, late_ms=3, breath=False)
        if i in A2_ANSWER:
            BAND.line('sax', A2_ANSWER[i], k, base=50, inten=x, late_ms=14, breath=False, stac_part='sax_s')
    if sec == 'A3':
        notes = BAND.line('sax', A3_MEL[i], k, base=60, inten=x, late_ms=10, scoop=.4, stac_part='sax_s')
        S.add('vib', [(t + BAND.jit(3), d, p + 12, min(84, v - 14)) for t, d, p, v in notes if (t % 1) == 0], bar=k)
    if big:
        notes = BAND.line('sax', B_MEL[i], k, base=84, inten=x, late_ms=10, scoop=.3, stac_part='sax_s')
        S.add('vib', [(t + BAND.ms(2) + BAND.jit(3), d, p + 12, min(88, v - 12)) for t, d, p, v in notes], bar=k)
        if sec == 'B3':
            S.add('gtr_mel', [(t + BAND.ms(4) + BAND.jit(3), min(d, 1.0), p, min(96, v - 6)) for t, d, p, v in notes], bar=k)
    if sec == 'solo':
        BAND.line('solo', SOLO[i], k, base=74 + 3 * i, inten=x, late_ms=4, breath=(i % 2 == 1))
    if sec == 'tag':
        BAND.music_box('vib', ['G5:1 F5:1 D5:1 Bb4:1', 'A4:1 G4:1 E4:1 C#4:1'][i], k, base=72, inten=x)
    if sec == 'end':
        S.add('sax', [(0, 3.2, midi('D4'), 76)], bar=k)
        S.add('vib', [(0, 3, midi(p), 70) for p in ('F5', 'A5', 'E6')], bar=k)
        S.add('piano', [(0, 3.5, midi(p), 66) for p in ('D3', 'C4', 'E4', 'F4', 'A4')], bar=k)
        BAND.snore(k, 0.3, deep=midi('D2'), offset=0.5)

for _p in ('vib',):     # let the vibes ring (pedal down): the damper cut short notes with a tick
    S.parts[_p]['notes'] = [(t, max(d, 1.0), p, v) for t, d, p, v in S.parts[_p]['notes']]
CAP = {'drums': 104, 'bass': 108, 'sax': 100, 'sax_s': 96, 'vib': 92, 'piano': 96, 'solo': 104, 'bsn': 84, 'bsn_s': 80}
for _n, _c in CAP.items():
    S.parts[_n]['notes'] = [(t, d, p, min(_c, v)) for t, d, p, v in S.parts[_n]['notes']]
