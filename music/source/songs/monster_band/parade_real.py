"""'Monster Parade' C: the same funk tune as parade.py (A), played on real multi-velocity recordings, all CC0
(no credit line needed). This is the style the GM soundfont did worst (A was harsh and "electronic").

  drums    Virtuosity Drums (light jazz-club kit; close + overhead + room mics; snare 36 strengths)
  bass     Black And Blue Basses 'dark black' (4 dynamics x 4 rr) + its muted ghost notes
  keys     Salamander grand piano (16 layers; public domain)
  guitar   Black And Green Guitars, muted staccato (chorus chicken-scratch)
  horns    verse 1: Weresax alto sax; verse 2: VSCO-2 trumpet with harmon mute;
           chorus: section = trumpet + alto sax in unison, trombone an octave below (all VSCO-2 / Weresax),
           written an octave lower than A (A's brass sat at F5-C6: shrill)
  perc     VCSL small shaker (down / up strokes), tambourine, claps

Run:  python3 render.py monster_band/parade_real
"""
from engine import Song, seq, midi, humanize
import instruments as I
from songs.monster_band.parade import BPM, FORM, SECTION, LEVEL, ROOTS, VOICE, VERSE_MEL, CHORUS_MEL

S = Song('monster-parade-real', BPM, 4, len(FORM), [LEVEL[s] for s in SECTION], lead=0.3, tail=3.0,
         title='Monster Parade (real band)')

S.part('drums', I.virtuosity_kit(), db=0, verb=0.06)
S.part('bass', I.electric_bass(), db=-1, verb=0.02, hp=30)
S.part('ghost', I.electric_bass(ghost=True), db=-8, verb=0.02, hp=30)
S.part('keys', I.grand_piano(), db=-7, pan=-0.3, verb=0.16, hp=120)
S.part('gtr', I.guitar('muted'), db=-11, pan=0.45, verb=0.08, hp=150)
S.part('sax', I.alto_sax(), db=-3, pan=0.1, verb=0.18, hp=180)
S.part('mute_tpt', I.orch('trumpet', 'harmon'), db=-3, pan=0.1, verb=0.2, hp=200)
S.part('tpt', I.orch('trumpet', 'sus'), db=-4, pan=-0.12, verb=0.2, hp=200)
S.part('tpt_s', I.orch('trumpet', 'stac'), db=-4, pan=-0.12, verb=0.2, hp=200)
S.part('bone', I.orch('trombone', 'sus'), db=-6, pan=0.18, verb=0.2, hp=90)
S.part('bone_s', I.orch('trombone', 'stac'), db=-6, pan=0.18, verb=0.2, hp=90)
S.part('alto2', I.alto_sax(), db=-7, pan=0.25, verb=0.18, hp=180)
S.part('perc', I.vcsl_perc(), db=-9, pan=0.3, verb=0.1)


def drum_bar(sec, k):
    n = []
    if sec == 'end':
        return [(0, 1, 'kick', 118), (0, 1, 'crash', 100)]
    if sec == 'intro':
        n += [(t, .25, 'kick', 100) for t in (0, 2, 2.5)]
        n += [(i * .5, .25, 'hh', 70 if i % 2 == 0 else 48) for i in range(8)]
        if k == 1:
            n += [(3, .25, 'snare', 70), (3.25, .25, 'snare', 82), (3.5, .25, 'snare', 96), (3.75, .25, 'snare', 110)]
        return n
    n += [(0, .25, 'kick', 116), (0.75, .25, 'kick', 72), (2, .25, 'kick', 98), (2.5, .25, 'kick', 64)]
    back = 'side' if sec == 'break' else 'snare'
    n += [(1, .25, back, 104), (3, .25, back, 108)]
    if sec != 'break':
        n += [(1.75, .25, 'snare', 28), (3.25, .25, 'snare', 24), (2.75, .25, 'snare', 20)]   # ghost notes
    for i in range(16):
        t = i * .25
        if sec in ('chorus', 'last') and i == 14:
            n.append((t, .25, 'hh_half', 78))
        elif sec != 'break' or i % 2 == 0:
            n.append((t, .25, 'hh', (82 if i % 4 == 0 else 64) if i % 2 == 0 else 40))
    if k % 8 == 6 and sec in ('chorus', 'last', 'verse', 'verse2'):
        n.append((0, 1, 'crash', 88))
    return n


def bass_bar(chord, sec):
    r = midi(ROOTS[chord])
    seven = 11 if 'maj7' in chord else 10
    if sec == 'end':
        return [(0, 1.5, r, 112)], []
    pat = [(0, .7, 0, 112), (1.5, .45, 7, 88), (2, .45, 12, 92), (2.75, .2, 12, 80), (3, .45, 7, 88),
           (3.5, .45, 5 if seven == 10 else 4, 80)]
    ghosts = [(.75, .2, 0, 70), (2.5, .2, 12, 60)]
    return [(t, d, r + iv, v) for t, d, iv, v in pat], [(t, d, r + iv, v) for t, d, iv, v in ghosts]


def keys_bar(chord, sec):
    v = [midi(x) for x in VOICE[chord]]
    if sec == 'end':
        return [(0, 3, p, 96) for p in v]
    if sec in ('chorus', 'last'):
        pat = [(0, .9, 84), (1.5, .4, 66), (2.5, .9, 78), (3.75, .2, 60)]
    else:
        pat = [(0, .4, 78), (1.5, .35, 62), (2.75, .2, 56), (3.5, .35, 66)]
    return [(t, d, p, vel) for t, d, vel in pat for p in v]


def gtr_bar(chord):
    top = [midi(x) + 12 for x in VOICE[chord][-2:]]
    acc = {2: 104, 6: 98, 10: 104, 14: 98}
    return [(i * .25, .12, p, acc.get(i, 52)) for i in range(16) for p in top]


def perc_bar(sec):
    n = []
    if sec in ('chorus', 'last', 'verse2'):
        n += [(i * .25, .25, 'shk_dn' if i % 2 == 0 else 'shk_up', 78 if i % 4 == 0 else 58) for i in range(16)]
    if sec in ('chorus', 'last'):
        n += [(1, .25, 'tamb', 90), (3, .25, 'tamb', 94)]
    if sec == 'break':
        n += [(1, .25, 'clap', 96), (3, .25, 'clap', 100)]
    return n


verse_i = chorus_i = 0
for k, (chord, sec) in enumerate(zip(FORM, SECTION)):
    S.add('drums', drum_bar(sec, k), bar=k)
    S.add('perc', perc_bar(sec), bar=k)
    if chord == '-':
        continue
    b, g = bass_bar(chord, sec)
    S.add('bass', b, bar=k)
    S.add('ghost', g, bar=k)
    if sec != 'break':
        S.add('keys', keys_bar(chord, sec), bar=k)
    if sec in ('chorus', 'last'):
        S.add('gtr', gtr_bar(chord), bar=k)
    if sec in ('verse', 'verse2'):
        notes, length = seq(VERSE_MEL[verse_i % 8], vel=82)
        assert abs(length - 4) < 1e-6
        S.add('sax' if sec == 'verse' else 'mute_tpt', notes, bar=k)
        verse_i += 1
    if sec in ('chorus', 'last'):
        notes, length = seq(CHORUS_MEL[chorus_i % 8], vel=84, oct_shift=-1)   # an octave below A: warmer
        assert abs(length - 4) < 1e-6
        # cap at 92: the top dynamic layer (v4, vel >= 96) of the VSCO trombone / trumpet staccatos is a ff 'blat'
        # with a sharp pulse every period - real, but exactly the harshness we want to avoid
        notes = [(t, d, p, min(v, 92)) for t, d, p, v in notes]
        short = [n for n in notes if n[1] <= .5]
        long_ = [n for n in notes if n[1] > .5]
        S.add('tpt_s', short, bar=k)
        S.add('tpt', long_, bar=k)
        S.add('alto2', notes, bar=k)
        S.add('bone_s', [(t, d, p - 12, v - 6) for t, d, p, v in short], bar=k)
        S.add('bone', [(t, d, p - 12, v - 6) for t, d, p, v in long_], bar=k)
        chorus_i += 1
    if sec == 'end':
        for part, notes in (('tpt', ['D4', 'A4']), ('alto2', ['F4']), ('bone', ['D3', 'A3'])):
            S.add(part, [(0, 2, midi(x), 92) for x in notes], bar=k)

HUMAN = {
    'drums': dict(time_ms=2.5, vel=4, seed=31), 'perc': dict(time_ms=3, vel=6, seed=32),
    'bass': dict(time_ms=4, vel=5, accent={0: 6, 'off16': -4}, legato=(0.85, 1.0), seed=33),
    'ghost': dict(time_ms=4, vel=6, seed=34),
    'keys': dict(time_ms=6, vel=5, accent={0: 4}, legato=(0.85, 1.0), seed=35),
    'gtr': dict(time_ms=4, vel=6, seed=36),
    'sax': dict(time_ms=9, late_ms=6, vel=4, phrase=8, legato=(0.88, 1.0), seed=37),
    'mute_tpt': dict(time_ms=9, late_ms=6, vel=4, phrase=8, legato=(0.88, 1.0), seed=38),
    'tpt': dict(time_ms=7, late_ms=4, vel=4, phrase=8, legato=(0.9, 1.0), seed=39),
    'tpt_s': dict(time_ms=7, late_ms=4, vel=5, phrase=8, seed=40),
    'alto2': dict(time_ms=8, late_ms=5, vel=4, phrase=8, legato=(0.9, 1.0), seed=41),
    'bone': dict(time_ms=8, late_ms=6, vel=4, phrase=8, legato=(0.9, 1.0), seed=42),
    'bone_s': dict(time_ms=8, late_ms=6, vel=5, phrase=8, seed=43),
}
for name, kw in HUMAN.items():
    p = S.parts[name]
    p['notes'][:] = humanize(p['notes'], BPM, **kw)
