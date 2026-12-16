"""Monster Band 糖果森林 1「还没睡醒的草地」：「Sleepy Meadow」 — 100 BPM, F major (last chorus up to G), 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Glitter Blast: 100 BPM, major key, ukulele +
flutes + glockenspiel + bass + cute hand percussion, bouncy strums that lean on the &s, a flat busy energy with one
quiet drop two thirds in). Our own tune, chords and form; what we borrow is the instrumentation and the feel.
The meadow is still half asleep: the song yawns at the start, wakes up, dozes off again in the breakdown, then
wakes up for good (the last chorus jumps up a whole step).

  bars   section    lvl  intensity   what happens
  0-3    intro       0   .15 -> .3   glock + vibes lullaby, sleepy uke, clave "dew drops" on every beat, flute yawns
  4-7    groove      1   .45         kit + upright bass + island strum + shaker: the meadow gets up
  8-15   verse 1     1   .5 -> .58   flute melody
  16-19  pre         1   .6 -> .85   flute + clarinet climb, kit to snare, crescendo
  20-27  chorus 1    2   .85 -> .9   flute hook, clarinet a third below, glock sparkles, claps + tambourine
  28-31  interlude   1   .55 -> .5   marimba riff, glock answers
  32-39  verse 2     1   .55 -> .62  clarinet melody, flute answers, marimba broken chords, 16th shaker
  40-43  pre         1   .65 -> .9
  44-51  chorus 2    2   .9          + glock on the hook
  52-57  breakdown   0   .2 -> .3    dozing off again: the intro lullaby, kick on 1 + pedal hats, flute yawn
  58-59  build       1   .5 -> .8    waking up: snare 8ths -> 16ths, 8th strums, claps
  60-67  last chorus 2   1.0         up a whole step (G), everything on
  68-71  outro       1   .6 -> .35   interlude riff in G, thinning out, one last yawn
  72     end         1

CC0 recordings (VSCO flute / clarinet / glock, VCSL marimba / vibes / percussion, Meatbass, Virtuosity Drums) plus
the GM nylon guitar through GMH for the ukulele.  Run:  python3 render.py monster_band/forest1_a
"""
from engine import Song, midi, seq
import instruments as I
import master
import rooms
from songs.monster_band._forest import Forest, hand_perc, uke

BPM = 100
LOOP = ['F Bb', 'F C', 'F Bb', 'Gm7 C7']
VERSE = ['F Bb', 'F C', 'Dm Bb', 'Gm7 C7', 'F Bb', 'Am7 D7', 'Gm7 C7', 'F C7']
PRE = ['Dm7', 'Gm7', 'Bb Bbm6', 'C7sus C7']
CHORUS = ['Bb C', 'Am7 Dm7', 'Gm7 C7', 'F F7', 'Bb C', 'Am7 D7', 'Gm7 C7', 'F']
SLEEP = ['Fmaj7', 'Bbmaj7', 'Fmaj7', 'Bbmaj7', 'Gm7', 'C7sus']
PLAN = ([('intro', c) for c in LOOP] + [('groove', c) for c in LOOP] + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE] + [('chorus', c) for c in CHORUS] + [('inter', c) for c in LOOP]
        + [('verse2', c) for c in VERSE] + [('pre', c) for c in PRE] + [('chorus', c) for c in CHORUS]
        + [('break', c) for c in SLEEP] + [('build', 'C7sus'), ('build', 'C7')] + [('last', c) for c in CHORUS]
        + [('outro', c) for c in LOOP] + [('end', 'F')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'pre': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'break': 0,
         'build': 1, 'last': 2, 'outro': 1, 'end': 1}
N = len(PLAN)
assert N == 73, N
UP = {'build', 'last', 'outro', 'end'}          # sections played a whole step up (G major)
RAMP = {'intro': (.3, .4), 'groove': (.45, .45), 'verse': (.5, .58), 'pre': (.6, .85), 'chorus': (.85, .9),
        'inter': (.55, .5), 'verse2': (.55, .62), 'break': (.3, .4), 'build': (.5, .8), 'last': (1.0, 1.0),
        'outro': (.6, .35), 'end': (.4, .4)}


def start_of(k):
    s = PLAN[k][0]
    while k > 0 and PLAN[k - 1][0] == s:
        k -= 1
    return k


def length_of(k):
    s, a = PLAN[k][0], start_of(k)
    b = a
    while b + 1 < N and PLAN[b + 1][0] == s:
        b += 1
    return b - a + 1


def intensity(k):
    s = PLAN[k][0]
    a, b = RAMP[s]
    i, n = k - start_of(k), length_of(k)
    return a + (b - a) * (i / max(1, n - 1))


VERSE_MEL = ['-:.5 C5:.25 D5:.25 F5:.5 A5:.5 G5:.25 F5:.25 D5:.5 F5:1', 'G5:.5 F5:.25 G5:.25 A5:.5 C6:.5 G5:1.5 -:.5',
             '-:.5 D5:.25 E5:.25 F5:.5 A5:.5 Bb5:.25 A5:.25 F5:.5 D5:1', 'E5:.5 F5:.5 G5:.5 Bb5:.5 A5:1 -:1',
             '-:.5 C6:.25 Bb5:.25 A5:.5 F5:.5 G5:.25 A5:.25 Bb5:.5 D6:1', 'C6:.5 A5:.25 G5:.25 E5:.5 C5:.5 F#5:1 -:1',
             'G5:.5 Bb5:.5 D6:.5 C6:.25 Bb5:.25 A5:.5 G5:.5 E5:1', 'F5:1.5 -:.5 C5:.25 D5:.25 F5:.25 G5:.25 A5:1']
VERSE2_MEL = ['-:.5 C5:.25 D5:.25 F5:.5 A5:.25 C6:.25 G5:.5 F5:.5 D5:1', 'G5:.5 F5:.25 G5:.25 A5:.5 C6:.5 E6:.5 C6:.5 G5:1',
              '-:.5 D5:.25 E5:.25 F5:.5 A5:.5 Bb5:.5 D6:.5 F5:1', 'E5:.5 F5:.5 G5:.5 Bb5:.25 A5:.25 G5:1 -:1',
              '-:.5 C6:.25 Bb5:.25 A5:.5 F5:.25 A5:.25 G5:.5 Bb5:.5 D6:1', 'C6:.5 A5:.25 G5:.25 E5:.5 C5:.5 D5:.5 F#5:.5 A5:1',
              'G5:.5 Bb5:.5 D6:.5 C6:.25 Bb5:.25 A5:.5 G5:.5 E5:.5 C5:.5', 'F5:2 -:2']
VERSE2_ANSWER = {3: '-:3 C6:.25 A5:.25 G5:.5', 7: '-:2 A5:.25 C6:.25 F6:.5 E6:.5 C6:.5'}
PRE_MEL = ['A5:.5 F5:.5 D5:.5 F5:.5 A5:.5 C6:1 -:.5', 'Bb5:.5 G5:.5 D5:.5 G5:.5 Bb5:.5 D6:1 -:.5',
           'D6:.5 C6:.5 Bb5:.5 F5:.5 Db6:.5 C6:.5 Bb5:.5 F5:.5', 'F5:.5 G5:.5 A5:.5 Bb5:.5 C6:1 E5:.5 G5:.5']
CHORUS_MEL = ['D6:.75 C6:.25 -:.5 Bb5:.5 C6:.75 A5:.25 -:.5 G5:.5', 'A5:.5 C6:.5 E6:.5 D6:.5 -:.5 C6:.5 A5:1',
              'Bb5:.5 A5:.5 G5:.5 D5:.5 E5:.5 G5:.5 Bb5:.5 C6:.5', 'A5:1.5 -:.5 F5:.5 G5:.5 A5:.5 Eb6:.5',
              'D6:.75 C6:.25 -:.5 Bb5:.5 C6:.75 E6:.25 -:.5 G6:.5', 'E6:.5 C6:.5 A5:.5 E5:.5 -:.5 F#5:.5 A5:.5 C6:.5',
              'Bb5:.75 A5:.25 G5:.5 F5:.5 E5:.5 G5:.5 C6:.5 Bb5:.5', 'A5:1.5 G5:.25 F5:.25 F5:1 -:1']
LULLABY = ['C6:1 A5:1 F5:1.5 G5:.5', 'A5:1 F5:1 G5:2', 'C6:1 A5:1 D6:1.5 C6:.5', 'Bb5:1 G5:1 E5:1 C5:1',
           'C6:1 A5:1 E5:1.5 G5:.5', 'D6:1 A5:1 F5:2']
YAWN = ['-:1 C6:.5 F6:2.5', 'E6:.25 Eb6:.25 D6:.25 Db6:.25 C6:1 -:2']
RIFF = ['F5:.25 A5:.25 C6:.5 A5:.25 F5:.25 D6:.5 Bb5:.5 F5:.5 D5:.5 -:.5',
        'F5:.25 A5:.25 C6:.5 A5:.25 F5:.25 E5:.5 G5:.5 C6:.5 E6:.5 -:.5',
        'F5:.25 A5:.25 C6:.5 A5:.25 F5:.25 D6:.5 Bb5:.5 F5:.5 D5:.5 -:.5',
        'D6:.5 Bb5:.5 G5:.5 D5:.5 E5:.5 G5:.5 Bb5:.5 C6:.5']
RIFF_GLOCK = {1: '-:2 E6:.5 G6:.5 C7:1', 3: '-:2 E6:.5 G6:.5 Bb6:1'}
BROKEN = {   # verse-2 marimba: broken chords in 8ths (pattern by chord root, written for F major)
    'F': 'F4:.5 C5:.5 A4:.5 C5:.5', 'Bb': 'F4:.5 D5:.5 Bb4:.5 D5:.5', 'C': 'E4:.5 C5:.5 G4:.5 C5:.5',
    'Dm': 'F4:.5 D5:.5 A4:.5 D5:.5', 'Gm7': 'F4:.5 D5:.5 Bb4:.5 D5:.5', 'C7': 'E4:.5 Bb4:.5 G4:.5 C5:.5',
    'Am7': 'E4:.5 C5:.5 A4:.5 C5:.5', 'D7': 'F#4:.5 C5:.5 A4:.5 D5:.5'}

S = Song('forest1-a', BPM, 4, N, [LEVEL[s] for s, _ in PLAN], lead=0.3, tail=4.0, title='Sleepy Meadow')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}   # level 0 measured 10 dB under level 1 at -4: lifted
IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('Musikvereinsaal', predelay=0.012), 0.5)
RENDER = {'master': master.chain(glue=1.6, tape=0.2, warmth=2.0, air=2.5, width=1.06, mid=-3)}
S.part('drums', I.virtuosity_kit(), db=-1, verb=0.08)
S.part('bass', I.upright_bass(), db=-1, verb=0.05, hp=35)
S.part('uke', uke(), db=-9, pan=-0.3, verb=0.14, hp=200, lp=6500, peq=[(1000, -2, 1), (2600, -3, 1)])
S.part('flute', I.orch('flute', 'sus'), db=-5, pan=0.12, verb=0.24, hp=250, peq=[(1000, -2, 1)])
S.part('flute_s', I.orch('flute', 'stac'), db=-8, pan=0.12, verb=0.24, hp=250, peq=[(1000, -2, 1)])
S.part('clar', I.orch('clarinet', 'sus'), db=-8, pan=-0.14, verb=0.24, hp=150, peq=[(1000, -2, 1), (2800, -3, 1)])
S.part('clar_s', I.orch('clarinet', 'stac'), db=-11, pan=-0.14, verb=0.24, hp=150, peq=[(1000, -2, 1), (2800, -3, 1)])
S.part('glock', I.glock(), db=-17, pan=0.3, verb=0.32, lp=5500, peq=[(3000, -4, 1)])
S.part('vib', I.vibraphone(), db=-9, pan=-0.22, verb=0.3, hp=180)
S.part('marimba', I.marimba(), db=-7, pan=0.25, verb=0.16, hp=120)
S.part('perc', hand_perc(), db=-14, pan=0.35, verb=0.1)
S.part('clap', hand_perc(), db=-17, pan=-0.1, verb=0.14)
S.part('tick', hand_perc(), db=-12, pan=-0.25, verb=0.16)

B = Forest(S, seed=211, key_pc=5)
F_MAJ = [(5 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
G_MAJ = [(7 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]


def melody(part, text, k, base, x, semis=0, stac=None, late=8, cap=127, scoop=None, breath=True):
    notes = B.line(part, text, k, base=base, inten=x, late_ms=late, cap=cap, scoop=scoop, breath=breath, stac_part=stac,
                   semis=semis)
    return notes


for k, (sec, ch) in enumerate(PLAN):
    nxt = PLAN[k + 1][1] if k + 1 < N else None
    nsec = PLAN[k + 1][0] if k + 1 < N else None
    x = intensity(k)
    i = k - start_of(k)
    first = i == 0
    tr = 2 if sec in UP else 0
    last_of_sec = nsec != sec
    B.scale = G_MAJ if tr else F_MAJ
    # ---------------- drums & percussion
    if sec in ('intro', 'break'):
        B.drums(k, 'sleepy', x, fill=(sec == 'intro' and k == 3))
        B.perc(k, 'tick', x, part='tick')
    elif sec == 'build':
        B.drums(k, 'build', x)
        B.perc(k, 'shaker16', x)
        B.claps(k, x, double=(i == 1))
    elif sec == 'end':
        B.drums(k, 'hit', x)
    elif sec in ('groove', 'verse', 'inter', 'outro'):
        B.drums(k, 'verse', x, fill=last_of_sec or (k % 8 == 7 and sec == 'verse'), crash=first and sec != 'outro')
        B.perc(k, 'shaker8', x)
    elif sec == 'verse2':
        B.drums(k, 'verse', x, fill=last_of_sec or k % 8 == 7, crash=first)
        B.perc(k, 'shaker16', x)
    elif sec == 'pre':
        B.drums(k, 'pre', x, fill=last_of_sec)
        B.perc(k, 'shaker16', x)
    elif sec in ('chorus', 'last'):
        B.drums(k, 'chorus', x, fill=last_of_sec or i == 3, crash=first or i == 4)
        B.perc(k, 'chorus', x)
        B.claps(k, x, double=(i % 4 == 3))
        if first:
            S.add('perc', [(0, .25, 'belltree', B.vel('perc', 70, x))], bar=k)
    if sec == 'outro' and i == 3:
        S.add('perc', [(3.5, .25, 'belltree', 60)], bar=k)
    # ---------------- bass
    bkind = {'intro': 'sleepy', 'break': 'sleepy', 'build': 'build', 'end': 'end'}.get(sec, 'chorus' if sec in ('chorus', 'last') else 'verse')
    if sec != 'intro' or k == 3:
        if sec == 'intro':
            S.add('bass', [(3.5 + B.ms(3), .4, midi('C2'), B.vel('bass', 74, x))], bar=k)   # pickup into the groove
        else:
            B.bass(k, ch, nxt if nsec else None, bkind, x, tr=tr)
    # ---------------- ukulele
    ukind = {'intro': 'sleepy', 'break': 'sleepy', 'build': 'eighths', 'end': 'onebeat',
             'chorus': 'chorus', 'last': 'chorus', 'pre': 'island2'}.get(sec, 'island' if k % 2 == 0 else 'island2')
    B.uke_bar(k, ch, ukind, x, tr=tr)
    # ---------------- lullaby (glock + vibes), the yawn
    if sec in ('intro', 'break'):
        txt = LULLABY[i % len(LULLABY)] if sec == 'break' else LULLABY[i]
        B.music_box('glock', txt, k, base=74, inten=x)
        B.music_box('vib', txt, k, base=64, inten=x, oct=-1)
    if sec == 'intro' and i < 2:
        melody('flute', YAWN[i], k, 80, x, late=14, breath=False)
    if sec == 'break' and i in (2, 3):
        melody('flute', YAWN[i - 2], k, 78, x, late=14, breath=False)
    if sec == 'outro' and i in (2, 3):
        melody('flute', YAWN[i - 2], k, 76, x, semis=tr, late=14, breath=False)
    # ---------------- melodies
    if sec == 'verse':
        melody('flute', VERSE_MEL[i], k, 74, x, stac='flute_s', scoop=.2)
    if sec == 'verse2':
        melody('clar', VERSE2_MEL[i], k, 74, x, stac='clar_s', late=10, scoop=.25)
        if i in VERSE2_ANSWER:
            melody('flute', VERSE2_ANSWER[i], k, 74, x, stac='flute_s', late=12, breath=False)
        root = ch.split()
        txt = ' '.join(BROKEN[c] for c in root) if len(root) == 2 else BROKEN[root[0]] + ' ' + BROKEN[root[0]]
        B.mallet('marimba', txt, k, base=60, inten=x)
    if sec == 'pre':
        notes = melody('flute', PRE_MEL[i], k, 72 + 3 * i, x, stac='flute_s', breath=False)
        S.add('clar', [(t + B.ms(6) + B.jit(4), d * .9, p - 12, min(100, v - 8)) for t, d, p, v in notes], bar=k)
    if sec in ('chorus', 'last'):
        notes = melody('flute', CHORUS_MEL[i], k, 80, x, semis=tr, stac='flute_s', scoop=.2)
        harm = B.harmonize(notes)
        S.add('clar', [(t + B.ms(7) + B.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d > .5], bar=k)
        S.add('clar_s', [(t + B.ms(7) + B.jit(4), d * .9, p, max(1, v - 8)) for t, d, p, v in harm if d <= .5], bar=k)
        late_ch = k >= 44
        if late_ch or i in (0, 4):    # glock sparkles: the hook's strong notes
            S.add('glock', [(t + B.jit(3), d, p + 12, min(84, v - 14)) for t, d, p, v in notes
                            if (t % 1) == 0 or (late_ch and (t % .5) == 0)], bar=k)
        if sec == 'last':
            B.mallet('marimba', CHORUS_MEL[i], k, base=66, inten=x, oct=-1, semis=tr)
    if sec in ('inter', 'outro'):
        B.mallet('marimba', RIFF[i], k, base=74, inten=x, semis=tr)
        if i in RIFF_GLOCK and sec == 'inter':
            B.music_box('glock', RIFF_GLOCK[i], k, base=70, inten=x)
    if sec == 'end':
        for p, part, v in (('G5', 'flute', 80), ('B4', 'clar', 74), ('G6', 'glock', 70), ('D5', 'vib', 70)):
            S.add(part, [(0, 3, midi(p), v)], bar=k)

# ---- ceilings: a light kit, a soft-spoken bass, no shrill flute (the top layers are the hard / edgy recordings)
CAP = {'drums': 112, 'bass': 110, 'flute': 104, 'flute_s': 100, 'uke': 104, 'perc': 100, 'clap': 104, 'clar': 100, 'clar_s': 98}
for _n, _c in CAP.items():
    S.parts[_n]['notes'] = [(t, d, p, min(_c, v)) for t, d, p, v in S.parts[_n]['notes']]
