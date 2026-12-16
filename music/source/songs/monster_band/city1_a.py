"""Monster Band 玩具小镇 1「发条刚上好的清晨」候选 A：「上发条的清晨」 — 100 BPM, D dorian -> F major chorus, 4/4.

A wind-up toy town waking up: a music box and a ticking key, then the band clicks in like a toy whose spring
has just been wound. Funk, but morning-light: alto sax in verse 1, muted trumpet answering in verse 2,
the whole horn section on the chorus hook.

  bars   section   lvl  intensity  what happens
  0-3    intro      0   .15 -> .3  music box motif + vibes; rim ticks (the key winding); bar 3 count + fill
  4-7    groove     1   .45        drums + bass + guitar stabs: the toy starts walking
  8-15   verse 1    1   .5 -> .55  alto sax melody (call), guitar answers (response)
  16-19  pre        1   .6 -> .85  horns climb a sequence, crescendo, snare roll into the chorus
  20-27  chorus 1   2   .85 -> .9  horn section hook (tpt + alto 3rd below + trombone), chicken-scratch guitar, tambourine
  28-29  post       1   .55        breath: bass + drums, music box reprise
  30-37  verse 2    1   .55 -> .6  harmon trumpet takes the melody, varied; shaker
  38-41  pre        1   .65 -> .9
  42-49  chorus 2   2   .9
  50-57  breakdown  0   .2 -> .7   side-stick, bass, claps, music box; hats come back, then a snare build
  58-65  last       2   1.0        full band + glockenspiel doubling the hook
  66-67  tag        2   .95        stabs, then the toy winds down on the last chord
  68     end        2

CC0 recordings only. Run:  python3 render.py monster_band/city1_a
"""
from engine import Song, midi
import instruments as I
import master
from songs.monster_band._town import Band

BPM = 100
VERSE = ['Dm9', 'G13', 'Dm9', 'G13', 'Dm9', 'G13', 'Bbmaj7', 'A7#9']
PRE = ['Gm7', 'Am7', 'Bbmaj7', 'C7sus']
CHORUS = ['Fmaj7', 'Bbmaj7', 'Am7', 'Dm7', 'Gm7', 'C7', 'Fmaj7', 'A7#9']
PLAN = ([('intro', 'Dm9')] * 4 + [('groove', c) for c in ['Dm9', 'G13'] * 2] + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE] + [('chorus', c) for c in CHORUS] + [('post', 'Dm9'), ('post', 'G13')]
        + [('verse2', c) for c in VERSE] + [('pre', c) for c in PRE] + [('chorus', c) for c in CHORUS]
        + [('break', c) for c in ['Dm9', 'G13'] * 4] + [('last', c) for c in CHORUS] + [('tag', 'Dm9'), ('tag', 'Dm9'), ('end', 'Dm9')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'verse2': 1, 'pre': 1, 'chorus': 2, 'post': 1, 'break': 0, 'last': 2, 'tag': 2, 'end': 2}
N = len(PLAN)
assert N == 69, N


def intensity(k):
    s = PLAN[k][0]
    i = k - max(j for j in range(k + 1) if PLAN[j][0] == s and (j == 0 or PLAN[j - 1][0] != s))
    ramp = {'intro': (.15, .3, 4), 'groove': (.45, .45, 4), 'verse': (.5, .55, 8), 'verse2': (.55, .62, 8),
            'pre': (.6, .88, 4), 'chorus': (.86, .92, 8), 'post': (.55, .5, 2), 'break': (.18, .72, 8),
            'last': (1.0, 1.0, 8), 'tag': (.95, .9, 2), 'end': (.9, .9, 1)}[s]
    a, b, n = ramp
    return a + (b - a) * (i / max(1, n - 1))


VERSE_MEL = ['-:.5 A4:.5 C5:.5 D5:.25 F5:.75 D5:.5 C5:.5 A4:.5', 'B4:.5 -:.25 G4:.25 A4:1 -:2',
             '-:.5 A4:.5 C5:.5 D5:.25 F5:.75 G5:.5 F5:.5 D5:.5', 'E5:.75 D5:.25 B4:.5 G4:.5 A4:2',
             '-:.5 D5:.5 F5:.5 A5:.25 G5:.75 F5:.5 D5:.5 F5:.5', 'E5:1.5 D5:.5 B4:.5 G4:1.5',
             'F5:.5 D5:.5 Bb4:.5 A4:.5 Bb4:.5 D5:.5 F5:.5 A5:.5', 'G5:.75 F5:.25 E5:.5 C#5:.5 A4:1 -:1']
VERSE2_MEL = ['-:.5 A4:.25 B4:.25 C5:.5 D5:.25 F5:.75 D5:.5 C5:.5 A4:.5', 'B4:.5 -:.25 G4:.25 A4:1 -:2',
              '-:.5 A4:.5 C5:.5 D5:.25 F5:.25 G5:.5 A5:.5 G5:.5 F5:.5', 'E5:.75 D5:.25 B4:.5 G4:.5 A4:2',
              '-:.25 D5:.25 E5:.25 F5:.25 A5:.5 C6:.5 A5:.5 G5:.5 F5:.5 D5:.5', 'E5:1 F5:.5 E5:.5 D5:.5 B4:.5 G4:1',
              'F5:.5 D5:.5 Bb4:.5 A4:.5 Bb4:.5 D5:.5 F5:.5 Bb5:.5', 'A5:.75 G5:.25 E5:.5 C#5:.5 E5:1 -:1']
PRE_MEL = ['Bb4:.5 D5:.5 F5:.5 D5:.5 Bb4:.5 D5:.5 F5:1', 'C5:.5 E5:.5 G5:.5 E5:.5 C5:.5 E5:.5 G5:1',
           'D5:.5 F5:.5 A5:.5 F5:.5 D5:.5 F5:.5 A5:1', 'C5:.25 C5:.25 -:.5 C5:.25 C5:.25 -:.5 Bb4:.5 C5:.5 E5:.5 G5:.5']
CHORUS_MEL = ['A5:1 G5:.5 F5:.5 -:.5 C5:.5 F5:1', 'G5:.5 A5:.5 Bb5:.5 A5:.5 G5:1 F5:1',
              'E5:1 C5:.5 E5:.5 -:.5 G5:.5 A5:1', 'F5:1.5 E5:.5 D5:2',
              'Bb5:1 A5:.5 G5:.5 -:.5 D5:.5 G5:1', 'A5:.5 Bb5:.5 C6:.5 Bb5:.5 A5:1 G5:1',
              'A5:.5 G5:.5 F5:.5 C5:.5 F5:1 A5:1', 'G5:.75 F5:.25 E5:.5 C#5:.5 E5:1 -:1']
BOX = ['D6:.25 F6:.25 A6:.5 G6:.25 F6:.25 D6:.5 -:2', 'E6:.25 G6:.25 B6:.5 A6:.25 G6:.25 E6:.5 -:2']

S = Song('city1-a', BPM, 4, N, [LEVEL[s] for s, _ in PLAN], lead=0.3, tail=3.5, title='Wind-Up Morning')
S.dyn = {0: -4.5, 1: -2.5, 2: 0.0}
RENDER = {'master': master.chain(glue=1.8, tape=0.25, warmth=3.0, air=3.0, width=1.05, mid=-3)}   # body + air: horns are mid-heavy (tested on stems: mid -8.5 -> -11.7)
HORN_EQ = [(900, -5, 0.7)]
S.part('drums', I.virtuosity_kit(), db=0, verb=0.07)
S.part('bass', I.electric_bass(), db=-1, verb=0.02, hp=30)
S.part('ghost', I.electric_bass(ghost=True), db=-8, verb=0.02, hp=30)
S.part('keys', I.grand_piano(), db=-8, peq=[(700, -3, 1)], pan=-0.3, verb=0.15, hp=120)
S.part('gtr', I.guitar('muted'), db=-12, pan=0.45, verb=0.08, hp=150)
S.part('gtr_c', I.guitar('clean'), db=-13, pan=0.4, verb=0.12, hp=150)
S.part('sax', I.alto_sax(), db=-5, peq=HORN_EQ, pan=0.1, verb=0.18, hp=180)
S.part('mute', I.orch('trumpet', 'harmon'), db=-6, peq=HORN_EQ, pan=0.1, verb=0.2, hp=200)
S.part('tpt', I.orch('trumpet', 'sus'), db=-7, peq=HORN_EQ, pan=-0.12, verb=0.2, hp=200)
S.part('tpt_s', I.orch('trumpet', 'stac'), db=-7, peq=HORN_EQ, pan=-0.12, verb=0.2, hp=200)
S.part('alto2', I.alto_sax(), db=-10, peq=HORN_EQ, pan=0.25, verb=0.18, hp=180)
S.part('bone', I.orch('trombone', 'sus'), db=-9, peq=HORN_EQ, pan=0.18, verb=0.2, hp=90)
S.part('bone_s', I.orch('trombone', 'stac'), db=-9, peq=HORN_EQ, pan=0.18, verb=0.2, hp=90)
S.part('box', I.glock(), db=-16, pan=0.3, verb=0.3, lp=5500, peq=[(3000, -4, 1)])
S.part('vib', I.vibraphone(), db=-6, pan=-0.2, verb=0.25, hp=180)
S.part('perc', I.vcsl_perc(), db=-11, pan=-0.3, verb=0.1)

B = Band(S, seed=101, key_scale=(0, 2, 3, 5, 7, 9, 10), key_pc=2)   # D dorian for the verse lines
F_MAJOR = [(5 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]

for k, (sec, ch) in enumerate(PLAN):
    nxt = PLAN[k + 1][1] if k + 1 < N else None
    nsec = PLAN[k + 1][0] if k + 1 < N else None
    x = intensity(k)
    first = k == 0 or PLAN[k - 1][0] != sec
    end_of_phrase = nsec != sec or (k + 1) % 4 == 0
    # ---- drums
    if sec == 'intro':
        B.drums(k, 'tick' if k < 3 else 'count', x, fill=(k == 3))
    elif sec == 'break':
        i = k - 50
        B.drums(k, 'build' if i >= 6 else 'break', x)
    elif sec in ('tag',):
        B.drums(k, 'tag', x)
    elif sec == 'end':
        B.drums(k, 'hit', x)
    else:
        kind = {'groove': 'groove', 'verse': 'verse', 'verse2': 'verse', 'pre': 'pre', 'chorus': 'chorus',
                'post': 'groove', 'last': 'last'}[sec]
        B.drums(k, kind, x, fill=end_of_phrase and nsec != sec or (k % 8 == 7 and sec in ('verse', 'verse2', 'chorus', 'last')),
                crash=first and sec in ('chorus', 'last', 'verse', 'verse2', 'groove'), open_hat=(k % 4 == 3 and not end_of_phrase))
    # ---- percussion colour
    if sec in ('chorus', 'last'):
        S.add('perc', [(1 + B.ms(6), .25, 'tamb', B.vel('perc', 88, x)), (3 + B.ms(6), .25, 'tamb', B.vel('perc', 92, x))], bar=k)
    if sec == 'verse2' or sec == 'last':
        S.add('perc', [(i * .25 + B.jit(2), .25, 'shk_dn' if i % 2 == 0 else 'shk_up', B.vel('perc', 66 if i % 4 == 0 else 46, x)) for i in range(16)], bar=k)
    if sec == 'break':
        S.add('perc', [(1 + B.ms(4), .25, 'clap', B.vel('perc', 92, x)), (3 + B.ms(4), .25, 'clap', B.vel('perc', 96, x))], bar=k)
    # ---- music box (the wind-up key)
    if sec == 'intro' or sec == 'post' or (sec == 'break' and k - 50 < 6):
        B.music_box('box', BOX[k % 2], k, base=72, inten=x)
        B.music_box('vib', BOX[k % 2], k, base=60, inten=x, oct=-1)
    if sec == 'intro':
        continue
    # ---- rhythm section
    bkind = {'groove': 'verse', 'verse': 'verse', 'verse2': 'verse', 'pre': 'pre', 'chorus': 'chorus', 'post': 'verse',
             'break': 'build' if sec == 'break' and k - 50 >= 6 else 'break', 'last': 'last', 'tag': 'tag', 'end': 'end'}[sec]
    B.bass(k, ch, nxt, bkind, x)
    if sec not in ('break',) or k - 50 >= 4:
        B.keys(k, ch, nxt, {'groove': 'verse', 'post': 'verse', 'verse2': 'verse', 'break': 'break'}.get(sec, sec), x)
    if sec in ('chorus', 'last'):
        B.guitar(k, ch, 'chorus', x)
    elif sec in ('groove', 'verse', 'verse2', 'post'):
        B.guitar(k, ch, 'verse', x, part='gtr_c')
    # ---- melodies
    if sec == 'verse':
        B.scale = [(2 + s) % 12 for s in (0, 2, 3, 5, 7, 9, 11)]
        B.line('sax', VERSE_MEL[(k - 8) % 8], k, base=84, inten=x, late_ms=9, scoop=.35)
    if sec == 'verse2':
        B.line('mute', VERSE2_MEL[(k - 30) % 8], k, base=86, inten=x, late_ms=10, scoop=.3)
        if (k - 30) % 2 == 1:   # the sax answers in the gaps, quietly
            B.line('alto2', '-:2 D5:.5 F5:.5 A5:1', k, base=62, inten=x, late_ms=12, breath=False)
    if sec == 'pre':
        i = (k - 16) % 4
        notes = B.line('tpt_s', PRE_MEL[i], k, base=78 + 4 * i, inten=x, oct=-1, late_ms=4, cap=92, breath=False)
        S.add('bone_s', [(t, d, p - 12, min(92, v - 8)) for t, d, p, v in notes], bar=k)
    if sec in ('chorus', 'last'):
        i = (k - (20 if sec == 'chorus' and k < 30 else 42 if sec == 'chorus' else 58)) % 8
        B.scale = F_MAJOR
        notes = B.line('tpt', CHORUS_MEL[i], k, base=86, inten=x, oct=-1, late_ms=4, cap=92, scoop=.25, stac_part='tpt_s')
        harm = B.harmonize(notes)
        S.add('alto2', [(t + B.ms(6) + B.jit(4), d * .92, p, min(90, v - 6)) for t, d, p, v in harm], bar=k)
        S.add('bone_s' if True else 'bone', [(t + B.ms(8) + B.jit(4), d * .9, p - 12, min(90, v - 10)) for t, d, p, v in notes if d <= .5], bar=k)
        S.add('bone', [(t + B.ms(8) + B.jit(4), d * .92, p - 12, min(90, v - 10)) for t, d, p, v in notes if d > .5], bar=k)
        if sec == 'last':
            S.add('box', [(t, d, p + 12, min(80, v - 20)) for t, d, p, v in notes if t in (0, 1, 2, 3)], bar=k)
    if sec == 'tag':
        hits = [(0, .5), (1.5, .4), (2.5, 1.2)] if k == 66 else [(0, 3)]
        for t, d in hits:
            for p, part in ((midi('A4'), 'tpt'), (midi('F4'), 'alto2'), (midi('D3'), 'bone')):
                S.add(part, [(t + B.ms(5), d, p, 90)], bar=k)
    if sec == 'end':
        for p, part in ((midi('D5'), 'tpt'), (midi('A4'), 'alto2'), (midi('D3'), 'bone'), (midi('D6'), 'box')):
            S.add(part, [(0, 2.5, p, 88)], bar=k)
