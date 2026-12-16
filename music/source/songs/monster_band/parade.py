"""MIDI test song for monster-band: "Monster Parade" — funk / jazz-pop, 104 BPM, 4/4, straight 16ths.

Written note by note here, rendered with real-instrument samples:
  - GeneralUser GS (sf2, via fluidsynth): drum kit, fingered bass, Rhodes, muted guitar,
    tenor sax, muted trumpet, brass section
  - VSCO-2 CE glockenspiel (CC0 recording) for the sparkle in the last chorus

Version A of the first test (2026-11-07). The user found it harsh and mechanical -> see parade_soft.py.
Run:  python3 render.py monster_band/parade
"""
from engine import Song, GM, Sampler, note_regions, seq, midi

BPM = 104

# ---------------------------------------------------------------- form (one entry per bar)
# 0-1 drums | 2-5 groove | 6-13 verse (sax) | 14-21 chorus | 22-29 verse (trumpet) | 30-37 chorus
# 38-41 breakdown (drums + bass + claps) | 42-49 last chorus (+ glock) | 50 final hit
VERSE = ['Dm7', 'G7', 'Dm7', 'G7', 'Dm7', 'G7', 'Bbmaj7', 'A7']
CHORUS = ['Bbmaj7', 'C7', 'Am7', 'Dm7'] * 2
FORM = (['-'] * 2 + ['Dm7', 'G7'] * 2 + VERSE + CHORUS + VERSE + CHORUS
        + ['Dm7', 'G7'] * 2 + CHORUS + ['Dm7'])
SECTION = (['intro'] * 2 + ['groove'] * 4 + ['verse'] * 8 + ['chorus'] * 8 + ['verse2'] * 8 + ['chorus'] * 8
           + ['break'] * 4 + ['last'] * 8 + ['end'])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'verse2': 1, 'chorus': 2, 'break': 0, 'last': 2, 'end': 2}
assert len(FORM) == len(SECTION) == 51

ROOTS = {'Dm7': 'D2', 'G7': 'G2', 'Bbmaj7': 'Bb1', 'A7': 'A1', 'C7': 'C2', 'Am7': 'A1'}
VOICE = {  # Rhodes voicings, middle register, smooth leading
    'Dm7': ['F3', 'A3', 'C4', 'E4'], 'G7': ['F3', 'B3', 'D4', 'G4'], 'Bbmaj7': ['F3', 'A3', 'Bb3', 'D4'],
    'A7': ['G3', 'C#4', 'E4', 'A4'], 'C7': ['E3', 'Bb3', 'C4', 'G4'], 'Am7': ['G3', 'C4', 'E4', 'A4'],
}

song = Song('monster-parade', BPM, 4, len(FORM), [LEVEL[s] for s in SECTION], lead=0.3, tail=3.0,
            title='Monster Parade')

drums = GM(0, drums=True)
song.part('drums', drums, db=0, verb=0.08)
song.part('bass', GM(33), db=-1, verb=0.02, hp=35)
song.part('keys', GM(4), db=-6, pan=-0.25, verb=0.18)
song.part('gtr', GM(28), db=-10, pan=0.4, verb=0.10)
song.part('sax', GM(66), db=-3, pan=0.1, verb=0.20)
song.part('tpt', GM(59), db=-3, pan=0.1, verb=0.20)
song.part('brass', GM(61), db=-2, pan=-0.05, verb=0.22)
glock = Sampler(note_regions('VSCO-2-CE/Percussion/Glock', r'glock_medium_(?P<note>[A-G]#?\d)', transpose=12),
                kind='oneshot', ring=3.0, vel_curve=1.5)
song.part('glock', glock, db=-9, pan=0.3, verb=0.3)

K, S, HH, OH, CR, CL, TB = 36, 38, 42, 46, 49, 39, 54


def hits(pairs, note, vel):
    return [(t, 0.25, note, v) for t, v in ((p, vel) if not isinstance(p, tuple) else p for p in pairs)]


def drum_bar(sec, k):
    n = []
    if sec == 'end':
        return [(0, 1, K, 120), (0, 1, CR, 115)]
    if sec == 'intro':  # kick + hats only, then a snare fill into the band
        n += hits([0, 2, 2.5], K, 110)
        n += hits([i * 0.5 for i in range(8)], HH, 70)
        if k == 1:
            n += hits([(3, 90), (3.25, 70), (3.5, 100), (3.75, 115)], S, 0)
        return n
    n += hits([(0, 124), (0.75, 78), (2, 96), (2.5, 62)], K, 0)  # beat 1 clearly the heaviest (the analysis reads bar starts from it)
    if k % 4 == 2:
        n.append((0, 1, CR, 100))  # crash on every phrase start
    n += hits([(1, 112), (3, 115)], S, 0)
    n += hits([(1.75, 38), (3.25, 34)], S, 0)  # ghost notes
    for i in range(16):
        t = i * 0.25
        if sec in ('chorus', 'last') and i == 14:
            n.append((t, 0.25, OH, 80))
        elif i % 2 == 0:
            n.append((t, 0.25, HH, 92 if i % 4 == 0 else 72))
        elif sec != 'break':
            n.append((t, 0.25, HH, 45))
    if sec == 'break':
        n += hits([(1, 100), (3, 105)], CL, 0)
    if sec in ('chorus', 'last'):
        n += hits([(1, 70), (3, 70)], TB, 0)
    return n


def bass_bar(chord, sec):
    r = midi(ROOTS[chord])
    seven = 11 if 'maj7' in chord else 10
    if sec == 'end':
        return [(0, 1.5, r, 118)]
    pat = [(0, .75, 0, 124), (.75, .25, 0, 78), (1.5, .5, 7, 90), (2, .5, 12, 88),
           (2.5, .25, seven, 80), (2.75, .25, 12, 92), (3, .5, 7, 96), (3.5, .5, 5 if seven == 10 else 4, 86)]
    return [(t, d, r + iv, v) for t, d, iv, v in pat]


def keys_bar(chord, sec):
    v = [midi(x) for x in VOICE[chord]]
    if sec == 'end':
        return [(0, 3, p, 100) for p in v]
    if sec in ('chorus', 'last'):
        pat = [(0, 1.25, 92), (1.5, .5, 78), (2.5, 1.25, 88), (3.75, .25, 70)]
    else:
        pat = [(0, .4, 90), (1.5, .4, 76), (2.75, .2, 70), (3.5, .4, 80)]
    return [(t, d, p, vel) for t, d, vel in pat for p in v]


def gtr_bar(chord):
    top = midi(VOICE[chord][-1]) + 12
    acc = {2: 100, 6: 95, 10: 100, 14: 95}
    return [(i * .25, .12, top, acc.get(i, 48)) for i in range(16)]


VERSE_MEL = [
    'A4:.5 -:.5 C5:.5 D5:.5 -:1 C5:.5 A4:.5',
    'B4:.75 G4:.75 -:.5 F4:.5 G4:.5 -:1',
    'A4:.5 -:.5 C5:.5 D5:.5 F5:.5 E5:.5 D5:.5 C5:.5',
    'D5:1.5 -:2.5',
    'A4:.5 -:.5 C5:.5 D5:.5 -:1 C5:.5 A4:.5',
    'B4:.5 D5:.5 F5:.5 E5:.5 D5:.5 B4:.5 -:1',
    'D5:.5 F5:.5 A5:1 G5:.5 F5:.5 -:1',
    'E5:1 C#5:1 A4:1 -:1',
]
CHORUS_MEL = [
    'F5:.5! F5:.5! -:.5 G5:.5 A5:1! -:1',
    'G5:.5! G5:.5! -:.5 A5:.5 Bb5:1! -:1',
    'A5:.5 G5:.5 E5:.5 C5:.5 -:.5 E5:.5 G5:1',
    'F5:1.5! D5:.5 -:2',
    'F5:.5! F5:.5! -:.5 G5:.5 A5:1! -:1',
    'G5:.5! G5:.5! -:.5 A5:.5 Bb5:1! -:1',
    'A5:.5 C6:.5 A5:.5 G5:.5 E5:.5 G5:.5 A5:1',
    'D5:2! -:2',
]

verse_i = chorus_i = 0
for k, (chord, sec) in enumerate(zip(FORM, SECTION)):
    song.add('drums', drum_bar(sec, k), bar=k)
    if chord == '-':
        continue
    song.add('bass', bass_bar(chord, sec), bar=k)
    if sec != 'break':
        song.add('keys', keys_bar(chord, sec), bar=k)
    if sec in ('chorus', 'last'):
        song.add('gtr', gtr_bar(chord), bar=k)
    if sec in ('verse', 'verse2'):
        notes, length = seq(VERSE_MEL[verse_i % 8], vel=96)
        assert abs(length - 4) < 1e-6, (sec, verse_i, length)
        song.add('sax' if sec == 'verse' else 'tpt', notes, bar=k)
        verse_i += 1
    if sec in ('chorus', 'last'):
        notes, length = seq(CHORUS_MEL[chorus_i % 8], vel=96)
        assert abs(length - 4) < 1e-6, (sec, chorus_i, length)
        song.add('brass', notes, bar=k)
        if sec == 'last':
            song.add('glock', [(t, d, p + 12 if p < midi('C6') else p, v - 25) for t, d, p, v in notes], bar=k)
        chorus_i += 1
    if sec == 'end':
        song.add('brass', [(0, 2, midi(x), 115) for x in ('D4', 'F4', 'A4', 'D5')], bar=k)

S = song
RENDER = {'target_lufs': -14.0}   # A was mastered louder than the game's songs; kept as it was for comparison
