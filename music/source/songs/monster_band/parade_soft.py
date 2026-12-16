"""'Monster Parade' B: same tune and chords as parade.py, re-orchestrated soft and cute, and played by "people".

What changed against A (A was harsh: 2.5-5 kHz 6-11 dB above the game's songs, everything at one velocity):
  instruments  brass section / muted trumpet / tenor sax / muted guitar  ->  clarinet (verse 1), marimba (verse 2),
               flute + real violin pizzicato (chorus), real harp broken chords, real glockenspiel + real violins pad
               (last chorus); upright bass instead of finger bass; jazz kit with side-stick and shaker, no crash wash
  register     chorus doubling sits low enough not to whistle; velocities around 60-90 instead of 96-114
  playing      GMH: soft notes are darker, winds bloom and breathe, start a few cents under and get vibrato on
               long notes; humanize(): small timing spread (drums 3 ms, melody 9 ms and a little behind),
               velocity spread, beat-1 accents, phrases that rise and settle
  mix          master target -16.5 LUFS like the game's songs (A was -14 and squashed), high shelf +2.5 dB at 8 kHz (air, above the harsh band)
               (first try: shelf -3 dB at 4.5 kHz -> darker than every game song; clarinet / flute / Rhodes are dark
               instruments, so the air has to come from shaker / ride / harp / glock and the top shelf;
               melody and keys high-passed at 150-220 Hz so the low-mids don't get boxy)

Run:  python3 render.py monster_band/parade_soft
"""
from engine import Song, GM, GMH, Sampler, note_regions, seq, midi, humanize
from songs.monster_band.parade import BPM, FORM, SECTION, LEVEL, ROOTS, VOICE, VERSE_MEL, CHORUS_MEL

NOTE_RX = r'_(?P<note>[A-G]#?-?\d)_(?P<layer>v\d)(?:_(?:rr|RR)?(?P<rr>\d))?'
VS = 'VSCO-2-CE/'

song = Song('monster-parade-soft', BPM, 4, len(FORM), [LEVEL[s] for s in SECTION], lead=0.3, tail=3.0,
            title='Monster Parade (soft)')

# ---------------------------------------------------------------- band
song.part('drums', GM(32, bank=128, drums=True), db=0, verb=0.10)
song.part('bass', GMH(32, bright=(700, 6000), release=0.25, seed=2), db=-1, verb=0.03, hp=35)
song.part('keys', GMH(4, bright=(1800, 11000), release=0.9, seed=3), db=-7, pan=-0.25, verb=0.20, hp=150)
song.part('clar', GMH(71, bright=(2200, 13000), breath=True, scoop=14, vibrato=9, release=0.3, seed=4),
          db=-3, pan=0.12, verb=0.24, hp=220)
song.part('marimba', GMH(12, bright=(2500, 14000), release=1.0, seed=5), db=-3, pan=0.12, verb=0.22, hp=220)
song.part('flute', GMH(73, bright=(2600, 15000), breath=True, scoop=10, vibrato=11, release=0.35, seed=6),
          db=-3, pan=0.05, verb=0.26, hp=220)
song.part('pizz', Sampler(note_regions(VS + 'Strings/Violin Section/Pizz', NOTE_RX, transpose=12),
                          kind='oneshot', ring=1.6, vel_curve=1.3), db=-8, pan=-0.3, verb=0.25)
song.part('harp', Sampler(note_regions(VS + 'Strings/Harp', r'KSHarp_(?P<note>[A-G]#?\d)_(?P<layer>[a-z]+)',
                                       layer_order=['mp', 'mf', 'f']), kind='oneshot', ring=4.0, vel_curve=1.4),
          db=-9, pan=0.35, verb=0.30)
song.part('glock', Sampler(note_regions(VS + 'Percussion/Glock', r'glock_medium_(?P<note>[A-G]#?\d)', transpose=12),
                           kind='oneshot', ring=2.5, vel_curve=1.5), db=-14, pan=0.3, verb=0.32, lp=9000)
song.part('strings', Sampler(note_regions(VS + 'Strings/Violin Section/susVib', NOTE_RX, transpose=12),
                             kind='sustain', release=0.6, attack=0.12, vel_curve=1.2), db=-12, pan=-0.15, verb=0.35)

K, SS, S, HH, PH, CR, CL, SH, RIDE = 36, 37, 38, 42, 44, 49, 39, 70, 51


def drum_bar(sec, k):
    n = []
    if sec == 'end':
        return [(0, 1, K, 100), (0, 1, CR, 62)]
    if sec == 'intro':
        n += [(t, .25, K, 96) for t in (0, 2)] + [(i * .5, .25, HH, 50) for i in range(8)]
        if k == 1:
            n += [(3, .25, S, 60), (3.25, .25, S, 66), (3.5, .25, S, 74), (3.75, .25, S, 82)]
        return n
    n += [(0, .25, K, 104), (0.75, .25, K, 66), (2, .25, K, 84)]
    if sec in ('chorus', 'last'):
        n += [(1, .25, S, 82), (3, .25, S, 86), (1.75, .25, S, 30), (3.25, .25, S, 28)]
        n += [(i * .25, .25, SH, 48 if i % 2 else 62) for i in range(16)]         # soft shaker instead of hats
        n += [(i * .5, .25, RIDE, 56) for i in range(8)]
    else:
        n += [(1, .25, SS, 70), (3, .25, SS, 74)]                                 # side-stick: a woody click
        n += [(i * .5, .25, HH, 60 if i % 2 == 0 else 42) for i in range(8)]
    if sec == 'break':
        n += [(1, .25, CL, 62), (3, .25, CL, 66)]
    if k % 8 == 6 and sec in ('chorus', 'last'):
        n.append((0, 1, CR, 58))
    return n


def bass_bar(chord, sec):
    r = midi(ROOTS[chord])
    seven = 11 if 'maj7' in chord else 10
    if sec == 'end':
        return [(0, 1.5, r, 100)]
    pat = [(0, .7, 0, 100), (.75, .2, 0, 66), (1.5, .45, 7, 78), (2, .45, 12, 76),
           (2.5, .2, seven, 62), (2.75, .2, 12, 70), (3, .45, 7, 78), (3.5, .45, 5 if seven == 10 else 4, 70)]
    return [(t, d, r + iv, v) for t, d, iv, v in pat]


def keys_bar(chord, sec):
    v = [midi(x) for x in VOICE[chord]]
    if sec == 'end':
        return [(0, 3.5, p, 72) for p in v]
    if sec in ('chorus', 'last'):
        pat = [(0, 1.4, 66), (1.5, .45, 54), (2.5, 1.2, 60)]
    else:
        pat = [(0, .45, 64), (1.5, .4, 52), (2.75, .2, 46), (3.5, .4, 54)]
    return [(t, d, p, vel) for t, d, vel in pat for p in v]


def harp_bar(chord):
    v = [midi(x) + 12 for x in VOICE[chord]]
    order = [0, 1, 2, 3, 2, 1, 2, 3]
    return [(i * .5, .5, v[j], 70 if i % 2 == 0 else 58) for i, j in enumerate(order)]


verse_i = chorus_i = 0
for k, (chord, sec) in enumerate(zip(FORM, SECTION)):
    song.add('drums', drum_bar(sec, k), bar=k)
    if chord == '-':
        continue
    song.add('bass', bass_bar(chord, sec), bar=k)
    if sec != 'break':
        song.add('keys', keys_bar(chord, sec), bar=k)
    if sec in ('verse', 'verse2'):
        notes, _ = seq(VERSE_MEL[verse_i % 8], vel=80)
        song.add('clar' if sec == 'verse' else 'marimba', notes, bar=k)
        verse_i += 1
    if sec in ('chorus', 'last'):
        notes, _ = seq(CHORUS_MEL[chorus_i % 8], vel=78)
        notes = [(t, d, p, min(v, 92)) for t, d, p, v in notes]                     # accents, not shouts
        song.add('flute', notes, bar=k)
        song.add('pizz', [(t, min(d, .5), p - 12, v - 6) for t, d, p, v in notes], bar=k)
        song.add('harp', harp_bar(chord), bar=k)
        if sec == 'last':
            song.add('glock', [(t, d, p, v - 20) for t, d, p, v in notes], bar=k)
            song.add('strings', [(0, 4, midi(x) + 12, 60) for x in VOICE[chord][1:3]], bar=k)
        chorus_i += 1
    if sec == 'end':
        song.add('flute', [(0, 2.5, midi('D5'), 70)], bar=k)
        song.add('harp', [(i * .125, 2, midi(x), 66) for i, x in enumerate(('D4', 'F4', 'A4', 'C5', 'D5', 'F5', 'A5'))], bar=k)

# ---------------------------------------------------------------- human feel
HUMAN = {
    'drums':   dict(time_ms=3, vel=4, accent={0: 6, 2: 2, 'off16': -3}, seed=11),
    'bass':    dict(time_ms=4, vel=5, accent={0: 6, 'off16': -4}, legato=(0.85, 1.0), seed=12),
    'keys':    dict(time_ms=6, vel=5, accent={0: 4}, legato=(0.85, 1.0), seed=13),
    'clar':    dict(time_ms=9, late_ms=6, vel=4, phrase=8, legato=(0.88, 1.0), seed=14),
    'marimba': dict(time_ms=7, late_ms=4, vel=5, phrase=8, seed=15),
    'flute':   dict(time_ms=8, late_ms=5, vel=4, phrase=8, legato=(0.88, 1.0), seed=16),
    'pizz':    dict(time_ms=7, late_ms=3, vel=6, phrase=8, seed=17),
    'harp':    dict(time_ms=8, vel=7, accent={0: 6}, seed=18),
    'glock':   dict(time_ms=6, vel=5, seed=19),
    'strings': dict(time_ms=10, vel=3, seed=20),
}
for name, kw in HUMAN.items():
    p = song.parts[name]
    p['notes'][:] = humanize(p['notes'], BPM, **kw)

S = song
RENDER = {'shelf': (8000, 2.5)}
