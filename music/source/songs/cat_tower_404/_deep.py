"""Shared Cthulhu-chapter writing (Cat Tower 404): deep-sea instruments and odd-meter rhythm.

Odd meters: a bar is split into GROUPS of 2 and 3 beats (e.g. 7/8 = (2, 2, 3), 5/4 = (3, 2)). The first beat of
each group is a strong hit, every other beat a soft one - every beat a chart might use is audible, and the
grouping is what the player feels. For 7/8 the song's 'beat' is the eighth note (meter 7, bpm = eighths per minute).
The ONE is three drums at once and clearly the biggest hit of the bar: an odd meter can only be played along with
when the ONE is unmistakable.

v5 (2026-11-09). The user dislikes every horn sound and long bowed cellos, and the old chapter measured duller
than every reference song (air -35..-40) while its low end was one long bowed drone. So:
  * NO brass (tuba, trombones, horns are gone). Who does their work now:
      trombone / horn chant, low tune     clarinet in its low register (dark, warm) + soft bassoon an octave below
      horn / violin melody on top         flute (a player's delayed vibrato) over the clarinet, harp or vibraphone
                                          plucking the attacks
      trombone / horn chords              choir + organ (already there), violas in their SOFT layer (< 64)
      tuba weight, Boss low lane          staccato bassoon, plucked upright bass, a low grand-piano octave, timpani
      trombone stabs, Boss middle lane    staccato clarinet + marimba
  * NO bowed low strings (the 'bass' and 'cellos' pads sounded through 40-90 % of every song). The dark floor is
    now PLUCKED and STRUCK: upright bass on the group heads (rings between them), cello pizzicato on every beat,
    a low piano octave on big downbeats, timpani, gong - and one HELD thing only: the organ pedal ('pedal', soft,
    low-passed, re-struck every bar). Between the plucks there is air; nothing drags.
  * Violins never carry the tune (bowed loud above D5 = the harsh band): soft inner lines only (cap 62).
  * Light for the dark: harp, soft vibraphone, tubular bells, rubbed glasses, a mallet roll on a suspended
    cymbal swelling into the big downbeats (a wave breaking), the ocean drum with its hiss (6-11 kHz) brought
    out. Deep sea is dark, not a blanket. (Measured on stems: harp, vibraphone and glass have almost nothing above
    6 kHz; the chapter's air comes from waves, cymbal, gong, bells and the frame-drum strokes.)
  * Nothing loops: Odd.drums / Odd.pizz / Odd.bass take the bar's place in its 4-bar phrase (pos) and whether it
    is the first or second phrase of a period (alt): soft strokes change hand (open / muted), ghosts move, the
    4th bar ends with a pickup into the next ONE. The heads never move.
    Measured (beatpos.py 'loud', ONE = 1.00) after the first v5 renders: the other heads 0.4-0.9, the soft beats
    0.15-0.3 in the tune sections and about 0.1 in the level-0 passages - the same picture as v4 (0.05-0.3).

Velocity = which recording (write quiet sections in the bottom layers, see docs/songwriting.md):
  cello pizzicato   < 64 soft pluck | 64+ hard pluck          upright bass   1-32 | 33-64 | 65-96 | 97-127
  clarinet, flute   < 43 | 43-85 | 86+ (flute's soft layer is very weak: tunes 56+)
  bassoon, violas, violins, vibraphone   < 64 | 64+           tubular bells  < 32 | 32-63 | 64-95 | 96+
  grand piano       16 layers                                 harp, organ, glass, hand chimes   one layer
  big drum 'don'    5 layers (ff from 103)   'dok' 4 layers   frame drums 'hira' / 'shime'   < 64 | 64+
finish() plays the form afterwards (terrace: level 0 -7, level 1 -5, level 2 +3 velocity steps; the mix itself
only adds -0.5 / -1 / 0 dB: the quiet sections are thin by writing - with -10 and -2.5 dB deep tide's came out
9.6 dB under the loud ones, with -7 and -1.5 the cabin's and the lighthouse's were still 9 dB under).

Measured on the v5 renders (compare.py; v4 in brackets): air -31.1 .. -31.9 (-29.9 .. -39.7), pres -19.5 .. -21.3,
mid -10.2 .. -12.0, plr 14.8 .. 15.1 (12.4 .. 13.8), 'one' 1.73 .. 1.85 (1.56 .. 2.13), energy below 250 Hz about
75 % (76 .. 81 %). Lessons: the ocean drum is mostly 0.5-5 kHz, so its part is tilted (+4 dB around 8 kHz, low-pass
12 kHz) instead of turned up; the cymbal's soft single stroke has nothing above 6 kHz, only the roll does; a
plucked bass on every group head pulls 'one' down (heads are 20 below the ONE now); glass notes must stay within
G#4-F6 (the four recordings are D#5, F#5, A#5, D6).

bells(), glass(), gong(), waves() are also imported by the ghost chapter (_ghost.py): do not change them.
"""
import os
from engine import Sampler, Kit, GMH, Region, note_regions, one_shots, LIBS, midi
import instruments as I
from songs import _play as play

VI = 'VCSL/Idiophones/Struck Idiophones/'
SC = 'VCSL-flat/Suspended_Cymbal_1/susCymb1_'
SWELL = {'swell2': 1.70, 'swell4': 3.30}       # seconds from the start of the recorded crescendo to its peak


def gong():
    g = one_shots([(VI + 'Gong 2/hit_light1.mp3', 'a', 0), (VI + 'Gong 2/hit_light2.mp3', 'a', 1),
                   (VI + 'Gong 2/hit_full1.mp3', 'b', 0)], layers=['a', 'b'])
    return Kit({'gong': (Sampler(g, ring=7.0, vel_curve=1.2), 0)})


def glass():
    """Wine glasses rubbed (VCSL): the eerie sustained 'singing' tone."""
    regs = note_regions('VCSL-flat/Wine_Glasses/Sustains/Slow', r'glass\d_(?P<note>[A-G]#?\d)_Slow_(?P<rr>\d)', transpose=12)   # pitchcheck: +12
    return Sampler(regs, kind='sustain', attack=0.4, release=1.5, vel_curve=1.0)


def bells():
    regs = note_regions(VI + 'Tubular Bells 1', r'chimes_(?P<note>[A-G]#?\d)_(?P<layer>pp|p|f|ff)_rr(?P<rr>\d)',
                        layer_order=['pp', 'p', 'f', 'ff'], transpose=12)
    return Sampler(regs, kind='oneshot', ring=6.0, vel_curve=1.2)


def waves():
    regs = [Region(os.path.join(LIBS, f'VCSL-flat/Ocean_Drum/OceanDrum_Sus_{k}_Mid.flac'), 60) for k in (1, 2)]
    return Sampler(regs, kind='sustain', attack=1.5, release=2.5, vel_curve=1.0)


def cello_pizz():
    """VSCO cello pizz without the three takes that have a string slap recorded ~25 ms after the pluck
    (docs/songwriting.md, found in huayu_parasite): the neighbouring samples are re-pitched instead."""
    bad = ('pizzT_C3_v2_RR1', 'pizzT_C3_v1_RR2', 'pizzT_B1_v1_RR2')
    regs = [r for r in I.cellos_pizz().regions if not os.path.basename(r.path).startswith(bad)]
    return Sampler(regs, kind='oneshot', ring=2.2, vel_curve=1.3)


def cymbal():
    """Suspended cymbal, soft mallets (VCSL): 'soft' = one stroke left to ring (pp / mp / f), 'swell2' / 'swell4' =
    a recorded mallet-roll crescendo of about 2 / 4 seconds (Odd.swell() starts it so that it peaks on a downbeat)."""
    hit = one_shots([(SC + 'hit_pp1.wav', 'a', 0), (SC + 'hit_mp1.wav', 'b', 0), (SC + 'hit_f1.wav', 'c', 0)], layers=['a', 'b', 'c'])
    return Kit({'soft': (Sampler(hit, ring=7.0, vel_curve=1.0), 0),
                'swell2': (Sampler(one_shots([(SC + 'cresc_2s.wav', 'a', 0)]), ring=8.0, vel_curve=1.2), 0),
                'swell4': (Sampler(one_shots([(SC + 'cresc_4s.wav', 'a', 0)]), ring=9.0, vel_curve=1.2), 0)})


def add_parts(S, P, seed=1):
    """The deep-sea ensemble. Plucked / struck low end in front, winds and choir behind it in the room, the bright
    things (harp, vibraphone, bells, glass, cymbal, waves) quiet but present."""
    S.part('drum', I.taiko_kit(), db=-1, pan=0, verb=0.3)
    S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.12, hp=30)
    S.part('vc_pizz', cello_pizz(), db=-4, pan=-0.2, verb=0.28)
    S.part('piano', I.grand_piano(), db=-8, pan=0.1, verb=0.35)
    S.part('pedal', I.organ_quiet(), db=-9, pan=0, verb=0.4, lp=700)
    S.part('organ', I.organ_quiet(), db=-8, pan=0, verb=0.5, hp=110, peq=[(900, -2, 0.8)])
    S.part('timpani', GMH(47, bright=(500, 4000), release=1.5, seed=seed + 1), db=-6, pan=0, verb=0.35)
    S.part('clar', I.orch('clarinet', 'sus'), db=-6, pan=-0.15, verb=0.4, hp=110, peq=[(900, -2, 0.9), (2600, -2, 1.0)])
    S.part('clar_st', I.orch('clarinet', 'stac'), db=-8, pan=-0.15, verb=0.34, hp=110, peq=[(900, -2, 0.9)])
    S.part('bsn', I.orch('bassoon', 'sus'), db=-9, pan=0.2, verb=0.36, peq=[(700, -2, 0.9)])
    S.part('bsn_st', I.orch('bassoon', 'stac'), db=-8, pan=0.2, verb=0.3)
    S.part('flute', I.orch('flute', 'sus', vibrato=(9, 4.9, 0.32)), db=-5, pan=0.15, verb=0.45,
           peq=[(1000, -1.5, 0.9), (2800, -2, 1.0)], lp=9000)
    S.part('violas', I.violas_sus(), db=-11, pan=0.3, verb=0.45, peq=[(3000, -2, 0.9)])
    S.part('violins', I.violins_sus(), db=-12, pan=-0.25, verb=0.45, peq=[(3200, -4, 0.9), (6500, -3, 0.7)], lp=9000)
    S.part('choir', GMH(52, bright=(900, 5000), breath=True, vibrato=8, release=0.9, seed=seed), db=-10, pan=0.1, verb=0.5, lp=7000)
    S.part('harp', I.harp(), db=-7, pan=-0.4, verb=0.4)
    S.part('vib', I.vibraphone('Soft'), db=-10, pan=0.4, verb=0.5)
    S.part('marimba', I.marimba(), db=-9, pan=0.3, verb=0.32)
    S.part('bells', bells(), db=-10, pan=-0.3, verb=0.5, lp=11000)
    S.part('glass', glass(), db=-13, pan=0.35, verb=0.5, lp=8000)
    S.part('waves', waves(), db=-14, pan=0, verb=0.3, hp=200, lp=12000, width=1.4, peq=[(8000, 4, 0.7)])   # the ocean drum is mostly 0.5-5 kHz: tilt it towards its hiss
    S.part('gong', gong(), db=-9, pan=-0.1, verb=0.45)
    S.part('cymbal', cymbal(), db=-12, pan=0.1, verb=0.4, hp=300, lp=12000, peq=[(3500, -3, 1.0)])
    P.feel.update(clar='lead', flute='lead', bsn='lead', choir='lead', timpani='pluck', organ='bow', pedal='bow',
                  clar_st='pluck', bsn_st='pluck', bass='pluck', piano='pluck', harp='pluck', vib='pluck',
                  marimba='pluck', vc_pizz='pluck', violas='bow', violins='bow', cymbal='tight', gong='tight')


def heads(groups):
    out, k = [], 0
    for g in groups:
        out.append(k)
        k += g
    return out


def tones(chord):
    """'[D3,F3,A3]' or 'D3 F3 A3' -> MIDI numbers, low to high."""
    return sorted(midi(x) for x in chord.strip('[]').replace(',', ' ').split())


def third(ch):
    """Semitones of the chord's third from a chord name: 'Cm' / 'F#m' -> 3, 'Db' / 'A7' -> 4."""
    return 3 if ch.rstrip('7').endswith('m') else 4


class Odd:
    """Rhythm in odd meters. groups like (2, 2, 3) or (3, 2); beat unit = the song's beat.
    pos = the bar's place in its 4-bar phrase (default bar % 4), alt = 0 / 1 first / second phrase of an 8-bar
    period (default (bar // 4) % 2). Sections of this chapter start on multiples of 4, so the defaults fit."""

    def __init__(self, P, groups):
        self.P, self.groups, self.heads, self.m = P, groups, heads(groups), sum(groups)
        self.soft = [b for b in range(self.m) if b not in self.heads]

    def _pos(self, bar, pos, alt):
        return (bar % 4 if pos is None else pos), ((bar // 4) % 2 if alt is None else alt)

    # ------------------------------------------------------------------ drums
    def drums(self, bar, lv, pos=None, alt=None, pickup=True, plain=False):
        """lv 0: DON on 1, open frame drum on the other heads, soft hand strokes in between.
        lv 1: the heads get the short low drum.  lv 2: heads doubled, tight high drum in between + off-beat ghosts.
        The first beat of every group is the strong hit and the ONE is three drums: that never changes. What a
        player changes through the phrase: which soft strokes are open or muted, where the ghost falls, and a
        pickup into the next ONE at the end of the 4th bar (pickup=False when the next bar must start from silence).
        plain=True: strokes on the beats only, no ghosts and no pickup (under a Boss round's answer, where every
        extra stroke could be taken for part of the rhythm to repeat)."""
        P, H, m = self.P, self.heads, self.m
        pos, alt = self._pos(bar, pos, alt)
        ev = [(0, .5, 'don', (100, 116, 124)[lv]), (0, .5, 'dok', (84, 104, 112)[lv]), (0, .5, 'hira', (70, 86, 86)[lv])]
        for h in H[1:]:
            if lv == 0:
                ev.append((h, .5, 'hira', 84))
            elif lv == 1:
                ev.append((h, .5, 'dok', 90))
            else:
                ev += [(h, .5, 'dok', 98), (h, .5, 'hira', 66)]
        for j, b in enumerate(self.soft):
            lean = 4 if (b + 1 in H or b + 1 == m) else -2          # the stroke before a head leans into it
            if lv < 2:
                muted = (j + pos + alt) % 3 == 1                    # the hand changes: open tone / muted tone
                ev.append((b, .5, 'shime' if muted else 'hira', (58, 64)[lv] + lean + (8 if muted else 0)))
            else:
                wood = (j + pos + alt) % 4 == 3
                ev.append((b, .5, 'ka' if wood else 'shime', 70 + lean - (8 if wood else 0)))
        last = pickup and pos == 3 and not plain
        if plain:
            pass
        elif lv == 2:                                                  # off-beat ghosts on the tight drum
            for b in range(m):
                t = b + .5
                if last and b == m - 1:
                    continue
                if pos == 1 and b in H:                              # 2nd bar: let the heads ring
                    continue
                v = 34 + (10 if (b + 1 in H and (pos + alt) % 2 == 0) else 0)
                if pos == 2:
                    v = 28 + int(16 * b / (m - 1))                   # 3rd bar: the ghosts grow through the bar
                ev.append((t, .25, 'shime', v))
        elif pos == 1:
            ev.append((H[-1] - .5, .25, 'hira', (26, 34)[lv]))       # a ghost before the last head
        elif pos == 2:
            h = H[1] + (.5 if alt == 0 else -.5)
            ev.append((h, .25, 'hira' if lv == 0 else 'dok', (26, 44)[lv]))
        if last:                                                     # pickup into the next ONE (far softer than it)
            ev.append((m - .5, .25, 'hira' if lv == 0 else 'dok', (32, 56, 74)[lv]))
        P.raw('drum', ev, bar)

    # ------------------------------------------------------------------ cello pizzicato
    def pizz(self, bar, root, v=84, b2=True, pos=None, third=3, part='vc_pizz', alt=None):
        """Cello pizzicato on every beat: the root on the group heads (the ONE strongest), chord tones in between
        that change with the bar's place in the phrase (fifth / third / octave). b2: the last beat of the 2nd and
        4th bar leans on the flat second above the root (the chapter's cold colour) - use it on the tonic."""
        n, H, m = self.P.n, self.heads, self.m
        pos, alt = self._pos(bar, pos, alt)
        r = n(root) if isinstance(root, str) else root
        fill = {0: (7, 7, 7), 1: (third, 7, third), 2: (7, 12, 7), 3: (12, 7, third)}[pos]
        if alt:                                   # the second phrase turns the figure round
            fill = {0: (7, third, 7), 1: (7, third, 12), 2: (12, 7, third), 3: (third, 12, 7)}[pos]
        ev, j = [], 0
        for b in range(m):
            if b in H:
                ev.append((b, .45, r, v + (10 if b == 0 else 0)))
            else:
                o = fill[j % 3]
                j += 1
                if b == m - 1 and b2 and pos in (1, 3):
                    o = 1
                ev.append((b, .45, r + o, v - 12 + (3 if o == 12 else 0)))
        self.P.raw(part, ev, bar)

    # ------------------------------------------------------------------ plucked bass
    def bass(self, bar, root, v=88, lv=1, pos=None, fifth=7):
        """Upright bass, plucked: the root on the ONE, left to ring up to the next head; lv >= 1 also plucks the
        other heads (softer; root, or the fifth in the 2nd / 4th bar); lv 2 answers the last head an octave up in
        the 3rd bar. Never a note just before the ONE: it has to come out of nothing to be heard as the ONE."""
        n, H, m = self.P.n, self.heads, self.m
        pos = bar % 4 if pos is None else pos
        r = n(root) if isinstance(root, str) else root
        ends = H[1:] + [m]
        ev = [(0, (ends[0] - 0) * (.98 if lv else 1.6), r, v)]
        if lv >= 1:
            for k, h in enumerate(H[1:]):
                o = fifth if (pos % 2 == 1 and k == len(H) - 2) else 0
                if lv == 2 and pos == 2 and k == len(H) - 2:
                    o = 12
                ev.append((h, (ends[k + 1] - h) * .92, r + o, v - 20 - (4 if o else 0)))
        self.P.raw('bass', [(t, d, x, min(v_, 102)) for t, d, x, v_ in ev], bar)

    def pedal(self, bar, root, v=60, octave=False, bars=1):
        """The one held thing: organ pedal, re-struck every bar (or every `bars`)."""
        r = self.P.n(root) if isinstance(root, str) else root
        if r < 29:                                # the organ's lowest recording is C2: stay within a fifth of it
            r += 12
        ev = [(0, self.m * bars - .15, r, v)] + ([(0, self.m * bars - .15, r + 12, v - 8)] if octave else [])
        self.P.raw('pedal', ev, bar)

    def low_piano(self, bar, root, v=84, beats=None):
        """A low grand-piano octave on the ONE, left to ring: the weight a tuba / bowed bass used to give."""
        r = self.P.n(root) if isinstance(root, str) else root
        while r > 40:
            r -= 12
        d = beats or self.m - .25
        self.P.raw('piano', [(0, d, r, v), (0, d, r + 12, v - 6)], bar)

    # ------------------------------------------------------------------ harp / vibraphone figures
    def arp(self, bar, chord, v=66, pos=None, part='harp', octave=0, heads_only=False):
        """One pluck per beat: up through the chord in the first group, turning in the others; where it turns
        depends on pos. heads_only: just the group heads (a slow toll)."""
        t = [x + 12 * octave for x in tones(chord)]
        t = t + [t[0] + 12, t[1] + 12]
        pos = bar % 4 if pos is None else pos
        shapes = {0: (0, 1, 2, 3, 2, 1, 2), 1: (0, 2, 3, 2, 1, 2, 3), 2: (1, 2, 3, 4, 3, 2, 1), 3: (0, 1, 2, 3, 4, 3, 2)}[pos]
        ev = []
        for b in range(self.m):
            if heads_only and b not in self.heads:
                continue
            ev.append((b, 1.6, t[shapes[b % 7]], v + (8 if b == 0 else 2 if b in self.heads else -6)))
        self.P.raw(part, ev, bar)

    def flow(self, bar, chord, v=62, pos=None, part='harp', octave=0):
        """Two plucks per beat, a wave through the chord: the on-beat notes clearly stronger than the off-beat ones."""
        t = [x + 12 * octave for x in tones(chord)]
        t = t + [t[0] + 12, t[1] + 12, t[2] + 12]
        pos = bar % 4 if pos is None else pos
        wave = {0: (0, 1, 2, 3, 4, 3, 2, 1), 1: (0, 2, 1, 3, 2, 4, 3, 2), 2: (1, 2, 3, 4, 5, 4, 3, 2), 3: (0, 1, 2, 3, 4, 5, 4, 3)}[pos]
        ev = []
        for k in range(self.m * 2):
            b = k / 2
            on = k % 2 == 0
            ev.append((b, 1.2, t[wave[k % 8]], v + ((10 if b == 0 else 5 if b in self.heads else 0) if on else -14)))
        self.P.raw(part, ev, bar)

    def drops(self, bar, notes, v=58, part='vib', beats=None):
        """A few single notes ('droplets') on chosen beats (default: the heads after the ONE), left to ring."""
        n = self.P.n
        beats = self.heads[1:] if beats is None else beats
        ev = [(b, 2.5, n(x) if isinstance(x, str) else x, v - 4 * k) for k, (b, x) in enumerate(zip(beats, notes))]
        self.P.raw(part, ev, bar)

    # ------------------------------------------------------------------ timpani, cymbal
    def roll(self, bar, start, note, v0=56, v1=100, step=.25, part='timpani'):
        """Timpani roll from beat `start` to the bar line, growing."""
        r = self.P.n(note) if isinstance(note, str) else note
        k = int(round((self.m - start) / step))
        self.P.raw(part, [(start + i * step, step, r, int(v0 + (v1 - v0) * i / max(1, k - 1))) for i in range(k)], bar)

    def swell(self, bar, v=70, long=False):
        """Suspended-cymbal mallet roll that peaks on the downbeat of `bar` (a wave breaking)."""
        art = 'swell4' if long else 'swell2'
        self.P.raw('cymbal', [(-SWELL[art] / self.P.S.spb, 4, art, v)], bar)

    def splash(self, bar, v=60, beat=0):
        self.P.raw('cymbal', [(beat, 4, 'soft', v)], bar)


def check(meter, *mels):
    for m in mels:
        for bar in m:
            assert abs(sum(float(t.rsplit(':', 1)[1].rstrip('!?')) for t in bar.split()) - meter) < 1e-9, bar


def ring(S, parts, beats):
    """Vibraphone and harp are played with the pedal / left to ring: no note shorter than `beats` (the VCSL
    vibraphone's damper clicks on short notes, docs/songwriting.md)."""
    for p in parts:
        if p in S.parts:
            S.parts[p]['notes'] = [(t, max(d, beats), x, v) for t, d, x, v in S.parts[p]['notes']]


def finish(S, tune=('flute', 'clar'), a=4, b=None, shifts=None, scale=None, skip=(), depth=6, dyn=None):
    """The performance pass every song of the chapter ends with (songs/_play.py): rolled harp / piano chords, the
    tune's 4-bar phrases breathe, the form is PLAYED (terrace, following S.dyn_levels where a song has them: an
    ending marked level 0 for the chart is still struck hard), winds lift before rests, strings stay in the soft
    bow, mallets never reach their hard top layer; then the mix only adds a little."""
    b = S.nbars if b is None else b
    play.strum(S, ['harp', 'piano'], ms=16, seed=S.nbars)
    play.arch(S, [p for p in tune if p not in skip], a, b, depth=depth)
    sc = {'drum': .5, 'bass': .6, 'vc_pizz': .7, 'timpani': .5, 'gong': .4, 'cymbal': .4, 'bells': .5, 'waves': .5,
          'glass': .5, 'organ': .6, 'pedal': .5, 'piano': .7}
    sc.update(scale or {})
    chart_levels = S.levels
    S.levels = list(S.dyn_levels or S.levels)
    play.terrace(S, shifts or {0: -7, 1: -5, 2: 3}, scale=sc, skip=skip)
    S.levels = chart_levels
    play.breathe(S, ['flute', 'clar', 'bsn'], lift=0.07 / S.spb, longest=4.8 / S.spb)
    play.cap(S, ['violas', 'violins'], 62)
    play.cap(S, ['marimba'], 84)
    ring(S, ['vib'], 1.3 / S.spb)
    S.dyn = dyn or {0: -0.5, 1: -1.0, 2: 0.0}
