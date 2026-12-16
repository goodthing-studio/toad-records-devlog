"""Monster Band 玩具小镇 2「傍晚的屋顶」候选 B：「烟囱追逐」 — 116 BPM, C dorian -> E-flat major chorus, 4/4.

The other road for the dusk rooftops: a chase over the chimneys. A riff tune like city1_b but pushier - bass and
muted guitar run one chase riff in unison, xylophone and tenor sax trade phrases, the chorus opens into E-flat
with claps and a trumpet + tenor hook; cowbell break; the last chorus a whole tone up (F).
Same players (songs/monster_band/_town.py) and the same form as city1_b (65 bars).

Run:  python3 render.py monster_band/city2_b
"""
from engine import Song, midi, seq
import instruments as I
import master
from songs.monster_band._town import Band, bass_root

BPM = 116
VERSE = ['Cm7', 'Cm7', 'F9', 'F9', 'Cm7', 'Abmaj7', 'Bb7', 'G7#9']
CHORUS = ['Abmaj7', 'Bb', 'Gm7', 'Cm7', 'Fm7', 'Bb7', 'Eb', 'Eb']
UP = ['Bbmaj7', 'C', 'Am7', 'Dm7', 'Gm7', 'C7', 'F', 'F']
PLAN = ([('intro', 'Cm7')] * 4 + [('verse', c) for c in VERSE] + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE] + [('chorus', c) for c in CHORUS] + [('break', c) for c in ['Cm7', 'F9'] * 4]
        + [('chorus', c) for c in CHORUS] + [('up', c) for c in UP] + [('outro', 'Cm7')] * 4 + [('end', 'Cm7')])
LEVEL = {'intro': 0, 'verse': 1, 'verse2': 1, 'chorus': 2, 'break': 0, 'up': 2, 'outro': 1, 'end': 2}
N = len(PLAN)
assert N == 65, N
RAMP = {'intro': (.2, .4, 4), 'verse': (.5, .56, 8), 'verse2': (.56, .62, 8), 'chorus': (.86, .92, 8),
        'break': (.2, .75, 8), 'up': (1.0, 1.0, 8), 'outro': (.8, .5, 4), 'end': (.9, .9, 1)}


def intensity(k):
    s = PLAN[k][0]
    st = max(j for j in range(k + 1) if PLAN[j][0] == s and (j == 0 or PLAN[j - 1][0] != s))
    a, b, n = RAMP[s]
    return a + (b - a) * ((k - st) / max(1, n - 1))


RIFF = 'C2:.5 -:.25 C3:.25 Bb2:.25 -:.25 G2:.5 Bb2:.25 C3:.25 -:.5 Eb2:.25 E2:.25 -:.5'   # on C; moved with the chord
XYL = ['G5:.5 -:.5 Eb5:.5 G5:.5 C6:1 -:1', '-:4', 'A5:.5 -:.5 F5:.5 A5:.5 C6:.5 Eb6:.5 -:1', '-:4', 'G5:.5 C6:.5 Eb6:.5 G6:.5 -:1 Eb6:1', '-:4', 'D6:.5 Bb5:.5 Ab5:.5 F5:.5 D5:1 -:1', '-:4']
SAX = ['-:4', '-:.5 Bb3:.25 C4:.25 Eb4:.5 C4:.5 Bb3:.5 G3:.5 C4:1', '-:4', '-:.5 Eb4:.25 F4:.25 A4:.5 F4:.5 Eb4:.5 C4:.5 F4:1', '-:4', '-:.5 Ab3:.5 C4:.5 Eb4:.5 G4:1 Eb4:1', '-:4', 'F4:.5 G4:.5 F4:.5 D4:.5 B3:1 -:1']
HOOK = ['C6:1 Eb6:.5 C6:.5 Ab5:1 -:.5 Bb5:.5', 'D6:1 F6:.5 D6:.5 Bb5:1.5 -:.5', 'Bb5:.5 D6:.5 G6:1 F6:.5 D6:.5 Bb5:1', 'C6:1.5 Eb6:.5 G5:2', 'Ab5:.5 C6:.5 F6:1 Eb6:.5 C6:.5 Ab5:1', 'Bb5:.5 D6:.5 F6:.5 Ab6:.5 G6:1 F6:1', 'G6:1 F6:.5 Eb6:.5 Bb5:.5 C6:.5 Eb6:1', 'Eb6:3 -:1']
LICKS = ['-:2 G5:.25 Bb5:.25 C6:.5 Bb5:.5 G5:.5', '-:4', '-:2 C6:.25 Eb6:.25 F6:.5 Eb6:.5 C6:.5', '-:4']

S = Song('city2-b', BPM, 4, N, [LEVEL[s] for s, _ in PLAN], lead=0.3, tail=3.5, title='Chimney Chase')
S.dyn = {0: -4.5, 1: -2.5, 2: 0.0}
RENDER = {'master': master.chain(glue=1.8, tape=0.25, warmth=3.0, air=3.0, width=1.05, mid=-3)}   # body + air (tested on stems)
HORN_EQ = [(900, -5, 0.7)]
S.part('drums', I.virtuosity_kit(), db=0, verb=0.07)
S.part('bass', I.electric_bass(), db=-1, verb=0.02, hp=30)
S.part('ghost', I.electric_bass(ghost=True), db=-8, verb=0.02, hp=30)
S.part('riffg', I.guitar('muted'), db=-10, pan=0.4, verb=0.08, hp=140)
S.part('keys', I.grand_piano(), db=-8, peq=[(700, -3, 1)], pan=-0.3, verb=0.15, hp=120)
S.part('gtr', I.guitar('muted'), db=-13, pan=-0.45, verb=0.08, hp=150)
S.part('xyl', I.xylophone(), db=-8, pan=-0.2, verb=0.18, hp=200, lp=7500, peq=[(3000, -3, 1)])
S.part('ten', I.tenor_sax(), db=-6, peq=HORN_EQ, pan=0.15, verb=0.18, hp=120)
S.part('tpt', I.orch('trumpet', 'sus'), db=-7, peq=HORN_EQ, pan=-0.1, verb=0.2, hp=200)
S.part('tpt_s', I.orch('trumpet', 'stac'), db=-7, peq=HORN_EQ, pan=-0.1, verb=0.2, hp=200)
S.part('glk', I.glock(), db=-19, pan=0.3, verb=0.3, lp=5500, peq=[(3000, -4, 1)])
S.part('perc', I.vcsl_perc(), db=-10, pan=-0.25, verb=0.1)

B = Band(S, seed=404, key_scale=(0, 2, 3, 5, 7, 9, 10), key_pc=0)   # C dorian
G_MAJ = [(3 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]   # E-flat major (the hook's key)
A_MAJ = [(9 + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]


def riff(k, ch, x, thin=False):
    shift = (bass_root(ch) - bass_root('Cm7')) % 12
    shift = shift - 12 if shift > 6 else shift
    notes, _ = seq(RIFF, vel=100)
    for t, d, p, v in notes:
        if thin and t not in (0, 1.5):
            continue
        vv = B.vel('bass', v + (10 if t == 0 else 0), x, .35)
        S.add('bass', [(t + B.ms(3) + B.jit(3), d * .9, p + shift, vv)], bar=k)
        S.add('riffg', [(t + B.jit(3), min(d, .2), p + shift + 24, B.vel('riffg', v - 6, x, .35))], bar=k)


for k, (sec, ch) in enumerate(PLAN):
    nxt = PLAN[k + 1][1] if k + 1 < N else None
    nsec = PLAN[k + 1][0] if k + 1 < N else None
    x = intensity(k)
    first = k == 0 or PLAN[k - 1][0] != sec
    phrase_end = nsec != sec or k % 4 == 3
    # drums
    if sec == 'intro':
        B.drums(k, 'tick' if k < 2 else 'count', x, fill=(k == 3))
    elif sec == 'break':
        i = k - 36
        B.drums(k, 'build' if i >= 6 else 'break', x)
        if i < 6:
            S.add('perc', [(b + B.jit(2), .25, 'cowbell' if b % 2 == 0 else 'cowbell_m', B.vel('perc', 92 if b == 0 else 76, x)) for b in range(4)], bar=k)
    elif sec == 'end':
        B.drums(k, 'hit', x)
    else:
        kind = {'verse': 'verse', 'verse2': 'verse', 'chorus': 'chorus', 'up': 'last', 'outro': 'groove'}[sec]
        B.drums(k, kind, x, fill=phrase_end and (nsec != sec or k % 8 == 7), crash=first,
                open_hat=(k % 4 == 1))
    # percussion colour
    if sec in ('chorus', 'up'):
        S.add('perc', [(1 + B.ms(5), .25, 'clap', B.vel('perc', 94, x)), (3 + B.ms(5), .25, 'clap', B.vel('perc', 98, x))], bar=k)
    if sec == 'verse2' or sec == 'up':
        S.add('perc', [(i * .25 + B.jit(2), .25, 'shk_dn' if i % 2 == 0 else 'shk_up', B.vel('perc', 64 if i % 4 == 0 else 44, x)) for i in range(16)], bar=k)
    # rhythm section
    if sec in ('intro', 'verse', 'verse2', 'outro'):
        riff(k, ch, x, thin=(sec == 'outro' and k >= 62))
        if sec != 'intro':
            B.keys(k, ch, nxt, 'verse', x)
    elif sec == 'break':
        B.bass(k, ch, nxt, 'build' if k - 36 >= 6 else 'break', x)
        if k - 36 < 6:
            B.line('keys', LICKS[(k - 36) % 4], k, base=78, inten=x, late_ms=6, breath=False)
    elif sec == 'end':
        B.bass(k, ch, None, 'end', x)
        B.keys(k, ch, None, 'end', x)
    else:
        B.bass(k, ch, nxt, 'chorus', x)
        B.keys(k, ch, nxt, 'chorus', x)
        B.guitar(k, ch, 'chorus', x)
    # melodies
    if sec in ('verse', 'verse2'):
        i = (k - (4 if sec == 'verse' else 20)) % 8
        call, resp = (XYL, SAX) if sec == 'verse' else (SAX, XYL)
        if call[i] != '-:4':
            B.line('xyl' if call is XYL else 'ten', call[i], k, base=86 if call is XYL else 84, inten=x,
                   oct=0 if call is XYL else (0 if sec == 'verse' else 0), late_ms=4 if call is XYL else 9, scoop=.3)
        if resp[i] != '-:4':
            B.line('xyl' if resp is XYL else 'ten', resp[i], k, base=84, inten=x, late_ms=4 if resp is XYL else 10, scoop=.3)
    if sec in ('chorus', 'up'):
        i = (k - {12: 12, 28: 28, 44: 44, 52: 52}[max(s for s in (12, 28, 44, 52) if s <= k)]) % 8
        B.scale = G_MAJ   # the hook is written in G; the last chorus is lifted a whole tone at the end of the file
        notes = B.line('tpt', HOOK[i], k, base=84, inten=x, oct=-1, late_ms=4, cap=92, scoop=.25, stac_part='tpt_s')
        harm = B.harmonize(notes)
        S.add('ten', [(t + B.ms(7) + B.jit(4), d * .92, p - 12, min(96, v - 4)) for t, d, p, v in harm], bar=k)
        if sec == 'up':
            S.add('glk', [(t, d, p + 12, min(80, v - 18)) for t, d, p, v in notes if t in (0, 1, 2, 3)], bar=k)
    if sec == 'end':
        for p, part in ((midi('C5'), 'tpt'), (midi('Eb4'), 'ten'), (midi('C6'), 'glk'), (midi('G5'), 'xyl')):
            S.add(part, [(0, 2.5, p, 90)], bar=k)

# the last chorus is a whole tone up: transpose everything pitched in bars 52-59 (the plan already uses A chords
# for bass / keys / guitar; the melody lines were written in G, so lift them here)
lo, hi = 52 * 4, 60 * 4            # notes are stored in absolute beats
for part in ('tpt', 'tpt_s', 'ten', 'glk'):
    nn = S.parts[part]['notes']
    nn[:] = [(t, d, p + 2, v) if lo - 0.2 <= t < hi - 0.2 else (t, d, p, v) for t, d, p, v in nn]
