"""Monster Band 沉睡雪山 4（番外）「雪地里的合唱」：「Snowfield Choir」 — 84 BPM, E-flat major (shout chorus in F), 4/4.

Written in the spirit of the level's old licensed track (Kevin MacLeod's Angel Share: 85 BPM, major key, gospel - drums,
bass, guitar and a choir - it starts slow and keeps building to a joyful peak; beat 1 leans). Our own tune, changes and
form: the snow monsters sing in the snowfield at night. Gospel piano and organ, a choir (GM voices played note by note
through GMH, the library has no real choir), bass, drums that grow from a cross-stick to a full backbeat, claps on 2
and 4, sleigh bells for the snow; a quiet a-cappella moment, then the shout chorus a whole step up.

  bars   section   lvl  intensity   what happens
  0-3    intro      0   .3 -> .35   piano + organ, sleigh bells, kick on 1, pedal hat on 2 and 4
  4-11   verse 1    1   .45 -> .5   the choir hums the tune ("oo"), piano, bass, cross-stick
  12-19  verse 2    1   .55 -> .65  the choir sings it ("ah"), guitar, the kit comes in
  20-27  chorus 1   2   .8 -> .85   three-part choir, full band, claps
  28-31  inter      1   .55         gospel piano licks
  32-39  verse 3    1   .6 -> .7    tenor sax takes the verse, the choir answers
  40-47  chorus 2   2   .9
  48-51  quiet      0   .35 -> .45  choir and organ alone, a soft kick and claps keep the beat
  52-59  shout      2   1.0         a whole step up (F): everyone, the choir an octave wider
  60-63  outro      1   .6 -> .35
  64     end        1

Run:  python3 render.py monster_band/night4_a
"""
from engine import Song, midi, GMH
import instruments as I
import master
import rooms
from songs.monster_band._snow import Snow
from songs.monster_band._forest import transpose_chord
from songs.monster_band._town import parse
from songs.monster_band._plan import Form, cap, ring, check_bars

BPM = 84
LOOP = ['Ebmaj7', 'Abmaj7', 'Ebmaj7', 'Bb7sus Bb7']
VERSE = ['Ebmaj7', 'Abmaj7', 'Gm7 Cm7', 'Fm7 Bb7', 'Ebmaj7', 'Abmaj7', 'Fm7 Bb7', 'Eb']
CHORUS = ['Ab Bb', 'Gm7 Cm7', 'Fm7 Bb7', 'Eb Eb7', 'Ab Bb', 'Gm7 C7', 'Fm7 Bb7', 'Eb']
F = Form([('intro', LOOP), ('v1', VERSE), ('v2', VERSE), ('c1', CHORUS), ('inter', ['Eb', 'Ab', 'Eb', 'Bb7']),
          ('v3', VERSE), ('c2', CHORUS), ('quiet', ['Ab', 'Gm7', 'Fm7', 'C7sus C7']), ('shout', CHORUS),
          ('outro', LOOP), ('end', ['Eb'])],
         levels={'intro': 0, 'v1': 1, 'v2': 1, 'c1': 2, 'inter': 1, 'v3': 1, 'c2': 2, 'quiet': 0, 'shout': 2, 'outro': 1,
                 'end': 1},
         ramps={'intro': (.3, .35), 'v1': (.45, .5), 'v2': (.55, .65), 'c1': (.8, .85), 'inter': (.55, .55),
                'v3': (.6, .7), 'c2': (.9, .9), 'quiet': (.35, .45), 'shout': (1.0, 1.0), 'outro': (.6, .35),
                'end': (.4, .4)})
N = F.N
assert N == 65, N
UP = {'shout', 'outro', 'end'}       # a whole step up

V_MEL = ['G4:1 Bb4:1 Eb5:1.5 D5:.5', 'C5:1.5 Bb4:.5 Ab4:1 G4:1', 'Bb4:1 D5:1 Eb5:1 G4:1', 'Ab4:1 C5:1 Bb4:2',
         'G4:1 Bb4:1 Eb5:1 F5:1', 'Eb5:1.5 C5:.5 Ab4:1 C5:1', 'Ab4:1 F4:1 D5:1 C5:.5 Bb4:.5', 'Eb5:2 -:2']
V3_ANSWER = {1: '-:2 C5:1 Eb5:1', 3: '-:2 D5:1 F5:1', 5: '-:2 Ab5:1 G5:1', 7: '-:2 G4:1 Bb4:1'}
C_MEL = ['Eb5:1 C5:1 D5:1 F5:1', 'G5:1.5 F5:.5 Eb5:1 G5:1', 'Ab5:1 F5:1 D5:1 Bb4:1', 'Eb5:2 Db5:1 G4:1',
         'C5:1 Eb5:1 F5:1 Bb5:1', 'Bb5:1.5 G5:.5 E5:1 G5:1', 'Ab5:1 G5:.5 F5:.5 D5:1 F5:1', 'Eb5:3 -:1']
LICK = ['Bb4:.25 C5:.25 Eb5:.5 G5:.5 F5:.25 Eb5:.25 C5:.5 Eb5:1 -:.5',
        'C5:.25 Eb5:.25 Ab5:.5 C6:.5 Bb5:.25 Ab5:.25 F5:.5 Ab5:1 -:.5',
        'G5:.25 Bb5:.25 Eb6:.5 Db6:.5 C6:.25 Bb5:.25 G5:.5 Eb5:1 -:.5',
        'D5:.25 F5:.25 Ab5:.5 F5:.5 D5:.5 Bb4:.5 F4:1 -:.5']
QUIET_MEL = ['C5:2 Eb5:2', 'D5:2 Bb4:2', 'C5:1 Ab4:1 F4:2', 'F4:1 G4:1 E4:2']
check_bars(V_MEL, V3_ANSWER, C_MEL, LICK, QUIET_MEL)

S = Song('night4-a', BPM, 4, N, F.level_list(), lead=0.3, tail=5.0, title='Snowfield Choir')
S.dyn = {0: -1.5, 1: -2.0, 2: 0.0}
S.master_presence = -2.5
IR = rooms.blend(rooms.ir('Masonic Lodge'), rooms.ir('St Nicolaes Church', predelay=0.016), 0.4)
RENDER = {'master': master.chain(glue=1.6, tape=0.3, warmth=2.5, air=2.0, width=1.08, mid=-3)}
S.part('drums', I.big_rusty_kit('sticks'), db=-3, verb=0.12, peq=[(3500, -3, 0.9)])
S.part('bass', I.electric_bass(), db=-1, verb=0.03, hp=30)
S.part('piano', I.grand_piano(), db=-5, pan=-0.2, verb=0.2, hp=90, peq=[(800, -2, 1)])
S.part('organ', GMH(16, bright=(700, 3800), release=0.4, seed=161), db=-13, pan=0.3, verb=0.3, hp=120, peq=[(1000, -2, 1)])
S.part('hum', GMH(53, bright=(600, 3200), breath=True, vibrato=6, release=0.9, seed=531), db=-6, pan=0.0, verb=0.4, hp=150)
S.part('sop', GMH(52, bright=(800, 4200), breath=True, vibrato=8, release=0.9, seed=521), db=-6.5, pan=0.12, verb=0.38, hp=180, peq=[(2800, -3, 1)])
S.part('alto', GMH(52, bright=(700, 3800), breath=True, vibrato=8, release=0.9, seed=522), db=-9.5, pan=-0.15, verb=0.38, hp=160, peq=[(2800, -3, 1)])
S.part('tenor', GMH(52, bright=(600, 3400), breath=True, vibrato=7, release=0.9, seed=523), db=-10.5, pan=0.25, verb=0.38, hp=110)
S.part('gtr', I.guitar('clean', body='black'), db=-12, pan=0.35, verb=0.15, hp=160)
S.part('sax', I.tenor_sax(), db=-5, pan=0.08, verb=0.26, hp=110, lp=7500, peq=[(1000, -2, 0.8), (2500, -6, 1)])
S.part('perc', I.vcsl_perc(), db=-16, pan=-0.25, verb=0.2)
S.part('clap', I.vcsl_perc(), db=-16, pan=0.05, verb=0.2)

P = Snow(S, seed=1043, key_pc=3, minor=False)
EB = [(3 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]
FM = [(5 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]


def tr_spec(spec, semis):
    return ' '.join(transpose_chord(c, semis) for c in spec.split())


def kit(k, kind, x, fill=False, crash=False):
    n = []
    h = lambda t, a, v, ms=0, sd=2.0: n.append((t + P.ms(ms) + P.jit(sd), .25, a, P.vel('drums', v, x, .4)))
    if kind == 'soft':
        h(0, 'kick', 74); h(2, 'kick', 62); h(1, 'hh_foot', 56); h(3, 'hh_foot', 58)   # v1: beat 3 read 0.14
    elif kind == 'xstick':
        h(0, 'kick', 84); h(2, 'kick', 70)
        h(1, 'side', 86, 4); h(3, 'side', 90, 4)
        for j in range(8):
            h(j * .5, 'hh', 54 if j % 2 == 0 else 34, -2 if j % 2 else 0, 1.5)
    elif kind == 'full':
        h(0, 'kick', 100); h(2, 'kick', 86)
        if k % 2:
            h(1.5, 'kick', 60)
        h(1, 'snare', 98, 6); h(3, 'snare', 104, 6)       # gospel backbeat sits back
        for j in range(8):
            h(j * .5, 'ride' if kind == 'full' else 'hh', 72 if j % 2 == 0 else 50, -2 if j % 2 else 0, 1.5)
    if crash:
        h(0, 'crash', 86)
    if fill:
        n = [q for q in n if q[0] < 2.9 or q[2] == 'kick']
        for t, a, v in ((3, 'snare', 76), (3.25, 'snare', 80), (3.5, 'tom_hi', 88), (3.75, 'tom_lo', 92)):
            h(t, a, v)
    S.add('drums', n, bar=k)


def gospel_bass(k, spec, nxt, x):
    cs = spec.split()
    def r(c):
        pc, _ = parse(c)
        return 28 + ((pc - 28) % 12)
    r1, r2 = r(cs[0]), r(cs[-1])
    pat = [(0, r1, 1.4, 96), (1.5, r1 + 12 if r1 + 12 <= 50 else r1, .4, 64), (2, r2, 1.4, 88)]
    if nxt:
        rn = r(nxt.split()[0])
        pat.append((3.5, rn - 1 if rn - 1 >= 28 else rn + 1, .45, 70))
    S.add('bass', [(t + P.ms(4) + P.jit(3), d, p, P.vel('bass', v, x, .4)) for t, p, d, v in pat], bar=k)


def organ_pad(k, spec, x, v=60):
    cs = spec.split()
    out = []
    for j, c in enumerate(cs):
        pc, iv = parse(c)
        d = 4 / len(cs)
        for p in sorted({55 + ((pc + q - 55) % 12) for q in iv[:4]}):
            out.append((j * d + P.ms(8), d - .05, p, P.vel('organ', v, x, .35)))
    S.add('organ', out, bar=k)


def choir(k, text, x, semis=0, parts=('sop',), base=74, wide=False):
    notes = P.line('sop', text, k, base=base, inten=x, late_ms=16, semis=semis, breath=True, played=True)
    if 'alto' in parts:
        harm = P.harmonize(notes)
        S.add('alto', [(t + P.ms(20) + P.jit(5), d * .95, p, max(1, v - 8)) for t, d, p, v in harm], bar=k)
    if 'tenor' in parts:
        harm2 = P.harmonize(P.harmonize(notes))
        S.add('tenor', [(t + P.ms(22) + P.jit(5), d * .95, p - (12 if wide else 0), max(1, v - 10)) for t, d, p, v in harm2], bar=k)
    return notes


for k, sec, ch, i, x in F:
    nxt, nsec = F.chord(k + 1), F.sec(k + 1)
    tr = 2 if sec in UP else 0
    chs, nxs = tr_spec(ch, tr), (tr_spec(nxt, 2 if nsec in UP else 0) if nxt else None)
    first, last_of_sec = i == 0, nsec != sec
    big = sec in ('c1', 'c2', 'shout')
    P.scale = FM if tr else EB
    # ---------------- drums, claps, bells
    if sec in ('intro', 'v1', 'quiet'):
        kit(k, 'soft' if sec != 'v1' else 'xstick', x, fill=(sec == 'v1' and last_of_sec))
    elif sec == 'end':
        S.add('drums', [(0, .25, 'kick', 100), (0, .25, 'crash', 84)], bar=k)
    elif big or sec in ('v2', 'v3', 'inter', 'outro'):
        kit(k, 'full' if big or sec == 'v3' else 'xstick', x, fill=last_of_sec or (big and i == 3), crash=first or (big and i == 4))
    if big or sec == 'quiet':
        S.add('clap', [(1 + P.ms(6) + P.jit(2), .25, 'clap', P.vel('clap', 90, x, .3)),
                       (3 + P.ms(6) + P.jit(2), .25, 'clap', P.vel('clap', 94, x, .3))], bar=k)
    if sec in ('intro', 'outro', 'quiet') or (big and i % 4 == 0):
        S.add('perc', [(0, .25, 'sleigh', P.vel('perc', 66, x, .3))] + ([(2, .25, 'sleigh', P.vel('perc', 52, x, .3))] if sec == 'intro' else []), bar=k)
    if big:
        S.add('perc', [(j * .5 + P.jit(2), .25, 'tamb', P.vel('perc', 70 if j % 2 == 0 else 50, x, .3)) for j in range(8)], bar=k)
    # ---------------- bass, piano, organ, guitar
    if sec == 'end':
        S.add('bass', [(0, 3.5, midi('F1'), 96)], bar=k)
        S.add('piano', [(0, 3.5, midi(p), 86) for p in ('F2', 'C3', 'A3', 'C4', 'E4', 'F4')], bar=k)
        S.add('organ', [(0, 3.5, midi(p), 76) for p in ('A3', 'C4', 'F4')], bar=k)
    else:
        if sec not in ('intro', 'quiet'):
            gospel_bass(k, chs, nxs, x)
        elif sec == 'quiet':
            pc, _ = parse(chs.split()[0])
            S.add('bass', [(0, 3.6, 28 + ((pc - 28) % 12), P.vel('bass', 70, x))], bar=k)
        if sec in ('intro', 'v1', 'quiet'):
            P.comp(k, chs, nxs, 'held', x + 0.1)
        elif sec != 'inter':
            P.comp(k, chs, nxs, 'B' if big else 'A', x)
        organ_pad(k, chs, x, v=58 if not big else 70)
        if sec in ('v2', 'v3') or big:
            P.guitar24(k, chs, x)
    # ---------------- voices and tunes
    if sec == 'v1':
        notes = P.line('hum', V_MEL[i], k, base=70, inten=x, late_ms=16, breath=(i % 2 == 1), played=True)
    if sec == 'v2':
        choir(k, V_MEL[i], x, parts=('sop', 'alto'), base=72)
    if sec == 'v3':
        P.line('sax', V_MEL[i], k, base=62, inten=x, late_ms=12, scoop=.4)
        if i in V3_ANSWER:
            choir(k, V3_ANSWER[i], x, parts=('sop', 'alto'), base=66)
    if big:
        choir(k, C_MEL[i], x, semis=tr, parts=('sop', 'alto', 'tenor'), base=80, wide=(sec == 'shout'))
        if sec == 'shout':
            P.line('sax', C_MEL[i], k, base=74, inten=x, late_ms=10, semis=tr - 12)
    if sec == 'inter':
        notes = P.line('piano', LICK[i], k, base=84, inten=x, late_ms=3, breath=False, played=True)
        S.add('piano', [(t + P.ms(3), d, p - 12, max(1, v - 12)) for t, d, p, v in notes], bar=k)
        P.comp(k, chs, nxs, 'A', x * .8, lo=45, hi=60)
    if sec == 'quiet':
        choir(k, QUIET_MEL[i], x, parts=('sop', 'alto', 'tenor'), base=70)
    if sec == 'outro' and i < 2:
        P.line('hum', ['A4:2 C5:2', 'C5:2 A4:2'][i], k, base=66, inten=x, late_ms=16)
    if sec == 'end':
        for p, part, v in (('F5', 'sop', 80), ('C5', 'alto', 76), ('A4', 'tenor', 74), ('A4', 'sax', 70)):
            S.add(part, [(0, 3.5, midi(p), v)], bar=k)

cap(S, {'drums': 108, 'bass': 108, 'piano': 104, 'organ': 90, 'hum': 92, 'sop': 100, 'alto': 96, 'tenor': 94,
        'gtr': 96, 'sax': 96, 'perc': 90, 'clap': 104})
