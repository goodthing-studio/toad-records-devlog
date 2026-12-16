"""Shared writing for the Cat Tower dark-fairy-tale chapter: the band (add_band) and the waltz / toy-march players (Waltz).

v5 (2026-11-09). The user dislikes every horn sound and long bowed cellos, and found the old mix harsh
("像照片曝光过度"). The v4 fairy songs had: horn pads, tuba / trombone lanes, cellos + contrabass bowed under
every bar (81 % of a song), violins bowing the B melodies loud above D6, and GM celesta / music box as the lead
(measured as the harshest stems of the whole game). So:
  * NO brass. Horn pads -> violas in their SOFT layer (velocity < 64) + a low clarinet inner voice. Tuba / trombone
    Boss lanes -> bassoon staccato + plucked bass (low), clarinet staccato + marimba (mid).
  * NO bowed cello / contrabass at all. The low end is a plucked upright bass (Meatbass, 4 layers) left to ring
    under the bar and cello pizzicato on ONE; a lament bass that has to sing is a soft bassoon.
  * The tunes are played on real instruments: soft-mallet vibraphone, grand piano, harp, flute (with a player's
    delayed vibrato), clarinet. Music box / celesta (GM, one recorded dynamic) stay only as a quiet, dark double
    on top - the colour of the chapter, never the loudest thing.
  * Violins never carry a melody up high any more; where they play they are an octave lower in the soft layer.
  * Nothing loops: Waltz.oompah / pulse / harp / march take the bar's place in its 4-bar phrase (pos) and the
    phrase number (var) and change voicings, ghost taps, pickups and the last beat of the phrase. ONE is always
    low (drum + cello pizz + bass), two and three are always there and light - the chart may use any beat.

Measured on the first v5 renders (2026-11-09) and built into the helpers:
  * A plucked bass + cello pizz on ONE made ONE so strong that two / three fell to 0.15-0.35 of it (beatpos.py
    'loud'; v4 had 0.3-0.6). oompah() therefore plays the violin pizzicato chords only 6-9 under ONE and the part
    sits at -6 dB; pulse() taps 58-76; march() snare 68-72 on two / three. Result 0.4-0.55 in the full sections.
  * Short vibraphone notes click at the damper: ring() lets every note sound 4 beats (pedal down).
  * Without violins and GM celesta up high compare.py's air fell to -32: the songs ask look('fairy', shelf=SHELF).
  * A quiet section played by one instrument (piano alone, vibraphone alone) comes out 11-14 dB under the full
    sections once terrace() has also softened it: give it a harp and a bass note per bar, terrace level 0 by -4..-6
    only and keep S.dyn[0] near -1 (match girl; the snow queen's mirror hall went too far the other way, see song).

Velocity layers of what the chapter plays (write quiet sections in the bottom ones):
  vibraphone (soft mallets)  < 64 | 64+           piano (Salamander)  16 layers, 1-26 ... 112+
  flute / clarinet legato    < 43 | 43-85 | 86+   bassoon             < 64 | 64+
  violas / violins / pizz    < 64 | 64+           marimba             < 43 | 43-85 | 86+ (capped at 84: the top clacks)
  upright bass               1-32 | 33-64 | 65-96 | 97+     harp, glock, chimes, organ: one layer
"""
import os
from engine import Sampler, Kit, GMH, one_shots, midi
import instruments as I
from songs import _play as play
from songs.cat_tower_404._deep import bells, glass, waves

_CY = 'VCSL-flat/Clash_Cymbals_1/cymbal_crash1_'
# look('fairy', shelf=F.SHELF). Without violins and GM celesta up high the first v5 renders came out darker than
# every reference song (pres -21.5..-24.7, air -30..-32.7; licensed songs: pres -10..-19, air -18..-27). "Not harsh"
# must not become "muffled" (docs/songwriting.md, the monster-band lesson): a shelf from 5.5 kHz, no 3.3 kHz master
# dip (add_band sets S.master_presence = 0), and the music box / celesta a little closer (-13 -> -10.5 dB, still dark).
SHELF = (5500, 3.5)


def cello_pizz():
    """VSCO cello pizz without the three takes that have a string slap recorded ~25 ms after the pluck."""
    bad = ('pizzT_C3_v2_RR1', 'pizzT_C3_v1_RR2', 'pizzT_B1_v1_RR2')
    regs = [r for r in I.cellos_pizz().regions if not os.path.basename(r.path).startswith(bad)]
    return Sampler(regs, kind='oneshot', ring=2.2, vel_curve=1.3)


def cymbal():
    """Orchestral clash cymbals, the soft takes only (pp / mp / mf)."""
    files = [(_CY + f'{l}{r}.wav', l, r) for l, r in (('pp', 1), ('pp', 2), ('mp', 1), ('mp', 2), ('mf', 1), ('mf', 2))]
    return Kit({'crash': (Sampler(one_shots(files, layers=['pp', 'mp', 'mf']), ring=3.5, vel_curve=1.2), 0)})


# name: (factory(seed), mix settings, Pen feel)
PARTS = {
    'perc': (lambda s: I.waltz_kit(), dict(db=-5, pan=0.05, verb=0.22), 'tight'),
    'drums': (lambda s: I.big_rusty_kit('sticks', oh=0.5), dict(db=-5, pan=0.05, verb=0.2), 'tight'),
    'cymbal': (lambda s: cymbal(), dict(db=-13, pan=-0.15, verb=0.3, lp=9500, peq=[(3500, -3, 1.0)]), 'tight'),
    'tri': (lambda s: I.vcsl_perc(), dict(db=-14, pan=0.3, verb=0.36, lp=11000), 'tight'),
    'timpani': (lambda s: GMH(47, bright=(500, 3600), release=1.5, seed=s + 3), dict(db=-7, pan=0, verb=0.3), 'tight'),
    'bass': (lambda s: I.upright_bass(), dict(db=-1, pan=0, verb=0.08, hp=30), 'pluck'),
    'vc_pizz': (lambda s: cello_pizz(), dict(db=-4, pan=-0.05, verb=0.2), 'pluck'),
    'vln_pizz': (lambda s: I.violins_pizz(), dict(db=-6, pan=0.3, verb=0.26, peq=[(3000, -2, 1.0)]), 'pluck'),
    'harp': (lambda s: I.harp(), dict(db=-5, pan=-0.4, verb=0.32), 'pluck'),
    'piano': (lambda s: I.grand_piano(), dict(db=-6, pan=-0.1, verb=0.3, hp=70, peq=[(900, -2, 0.9)]), 'pluck'),
    'vibes': (lambda s: I.vibraphone('Soft'), dict(db=-5, pan=0.2, verb=0.34, peq=[(1000, -2, 0.9), (3000, -2, 1.0)]), 'pluck'),
    'marimba': (lambda s: I.marimba(), dict(db=-7, pan=0.3, verb=0.26, peq=[(900, -2, 0.9)]), 'pluck'),
    'xylo': (lambda s: I.xylophone('Soft'), dict(db=-10, pan=-0.25, verb=0.3, lp=8000, peq=[(3200, -2, 1.0)]), 'pluck'),
    'musicbox': (lambda s: GMH(10, bright=(1200, 4200), release=1.2, seed=s + 1),
                 dict(db=-10.5, pan=0.25, verb=0.42, lp=5000, peq=[(3000, -4, 1.0)]), 'pluck'),
    'celesta': (lambda s: GMH(8, bright=(1100, 4500), release=1.0, seed=s + 2),
                dict(db=-10.5, pan=-0.2, verb=0.42, lp=6000, peq=[(3000, -3, 1.0)]), 'pluck'),
    'flute': (lambda s: I.orch('flute', 'sus', vibrato=(10, 5.1, 0.30)),
              dict(db=-4, pan=0.12, verb=0.34, peq=[(1000, -1.5, 0.9), (2800, -2, 1.0)], lp=8000), 'lead'),
    'flute_st': (lambda s: I.orch('flute', 'stac'), dict(db=-8, pan=0.15, verb=0.3, peq=[(2800, -2, 1.0)], lp=8000), 'pluck'),
    'clar': (lambda s: I.orch('clarinet', 'sus'), dict(db=-6, pan=-0.2, verb=0.36, hp=120, peq=[(900, -2, 0.9), (2600, -2, 1.0)]), 'lead'),
    'clar_st': (lambda s: I.orch('clarinet', 'stac'), dict(db=-7, pan=-0.2, verb=0.3, hp=120, peq=[(900, -2, 0.9)]), 'pluck'),
    'bsn': (lambda s: I.orch('bassoon', 'sus'), dict(db=-8, pan=0.2, verb=0.3, peq=[(700, -2, 0.9)]), 'lead'),
    'bsn_st': (lambda s: I.orch('bassoon', 'stac'), dict(db=-8, pan=0.2, verb=0.26), 'pluck'),
    'violas': (lambda s: I.violas_sus(), dict(db=-11, pan=0.25, verb=0.4, peq=[(3000, -2, 0.9)]), 'bow'),
    'violins': (lambda s: I.violins_sus(), dict(db=-11, pan=-0.2, verb=0.42, peq=[(3200, -4, 0.9), (6500, -3, 0.7)], lp=9000), 'bow'),
    'organ': (lambda s: I.organ_quiet(), dict(db=-8, pan=0, verb=0.45), 'bow'),
    'glock': (lambda s: I.glock(), dict(db=-16, pan=0.15, verb=0.4, lp=6000), 'pluck'),
    'chimes': (lambda s: I.hand_chimes(), dict(db=-12, pan=-0.3, verb=0.45, lp=6500), 'pluck'),
    'bells': (lambda s: bells(), dict(db=-11, pan=-0.3, verb=0.5, lp=7000), 'pluck'),
    'glass': (lambda s: glass(), dict(db=-13, pan=0.35, verb=0.5, lp=6000), 'bow'),
    'wind': (lambda s: waves(), dict(db=-13, pan=0, verb=0.3, hp=300, lp=5000, width=1.5), 'bow'),
}


def add_band(S, P, use, seed=1, **over):
    """Add the named parts (keys of PARTS) to the song. over = {part: {mix setting: value}} for one song."""
    S.master_presence = 0.0
    for name in use:
        make, mix, feel = PARTS[name]
        mix = dict(mix)
        mix.update(over.get(name, {}))
        S.part(name, make(seed), **mix)
        P.feel[name] = feel


def bars3(*lists):
    """Every bar written as text must hold exactly 3 beats."""
    for lst in lists:
        for m in (lst.values() if isinstance(lst, dict) else lst):
            assert abs(sum(float(t.rsplit(':', 1)[1].rstrip('!?')) for t in m.split()) - 3) < 1e-9, m


def first(text):
    """The first sounding note name of a bar of melody text."""
    for tok in text.split():
        nm = tok.split(':')[0]
        if nm != '-':
            return nm.strip('[]').split(',')[-1]
    return None


def fit(x, lo, hi):
    while x < lo:
        x += 12
    while x >= hi:
        x -= 12
    return x


def ring(S, parts, beats=4.0):
    """Vibraphone / chimes are played with the pedal down: no note is damped before `beats` (a short note's
    damper is a 'tock' that clicks.py finds at the note end)."""
    for p in parts:
        if p in S.parts:
            S.parts[p]['notes'] = [(t, max(d, beats), x, v) for t, d, x, v in S.parts[p]['notes']]


class Waltz:
    """The accompaniment players of one song. CH = {chord name: (root note name, [three chord tones])}.
    pos = the bar's place in its 4-bar phrase (0-3), var = which phrase it is (changes the variation set)."""

    def __init__(self, S, P, CH, bar0=0):
        self.S, self.P, self.CH, self.bar0 = S, P, CH, bar0

    def where(self, bar, pos=None, var=None):
        k = bar - self.bar0
        return (k % 4 if pos is None else pos), ((k // 4) % 3 if var is None else var)

    def chord(self, ch):
        root, tones = self.CH[ch]
        return midi(root), [midi(t) for t in tones]

    def low(self, ch):
        """Bass register (plucked bass): E1 .. G2."""
        return fit(self.chord(ch)[0], 28, 44) if self.chord(ch)[0] > 43 else self.chord(ch)[0]

    # ------------------------------------------------------------------ ONE two three
    def oompah(self, bar, ch, v=82, pos=None, var=None, part='vln_pizz', bass=True, lo=62, hi=77, pizz=True):
        """ONE: cello pizzicato + plucked bass (rings under the bar). two, three: a light chord (violin pizzicato,
        or marimba with part='marimba'); the voicing moves through the phrase, the last bar walks on."""
        P = self.P
        pos, var = self.where(bar, pos, var)
        r, tones = self.chord(ch)
        b = self.low(ch)
        t = sorted(fit(x, lo, hi) for x in tones)
        c = fit(b + 12, 36, 55)
        pcs = {(x - r) % 12 for x in tones}
        third = 4 if 4 in pcs else 3 if 3 in pcs else 7
        fifth = 6 if 6 in pcs and 7 not in pcs else 7
        if pizz:
            ev = [(0, 1, c, v + 4)]
            if pos == 3:                                       # the last bar of a phrase walks on
                ev.append((2, .6, c + (fifth if var != 1 else third), v - 16))
            elif pos == 1 and var:
                ev.append((2, .6, c + (fifth if var == 1 else 12), v - 22))
            P.raw('vc_pizz', ev, bar)
        if bass:
            up = b + fifth if b + fifth <= 45 else b + fifth - 12
            ev = [(0, 2.5, b, v + 6)]
            if pos == 3:
                ev = [(0, 1.8, b, v + 6), (2, .8, up if var != 2 else b + third, v - 22)]
            elif pos == 1 and var:
                ev = [(0, 1.8, b, v + 6), (2, .8, b if var == 2 else up, v - 26)]
            elif pos == 2 and var == 1:
                ev = [(0, 1.4, b, v + 6), (1.5, .4, b, v - 34), (2, .8, b + third, v - 24)]
            P.raw('bass', ev, bar)
        pairs = {0: ((t[0], t[1]), (t[0], t[1])), 1: ((t[1], t[2]), (t[0], t[1])),
                 2: ((t[0], t[2]), (t[1], t[2])), 3: ((t[1], t[2]), (t[2],))}[(pos + (2 if var == 1 else 0)) % 4 if pos != 3 else 3]
        v2, v3 = v - 6, v - 9 + (4 if pos == 2 else 0)        # light, but the chart may put a note on either: they must speak
        ev = [(1, .5, x, v2) for x in pairs[0]] + [(2, .5, x, v3) for x in pairs[1]]
        if pos == 1 and var != 0:
            ev.append((2.5, .4, t[2], v - 30))                 # a light after-beat
        if pos == 2 and var == 2:
            ev.append((1.5, .4, t[1], v - 32))
        P.raw(part, ev, bar)

    # ghost strokes of the hand drummer: [pos][phrase number % 4] -> (stroke on two, stroke on three, extras (beat, art, vel))
    GHOST = {
        0: [('tap', 'tap', ()), ('tap', 'tap', ((0, 'hand', 40),)), ('tap', 'tap', ((2.5, 'tap', 26),)), ('tap', 'tap', ((1.5, 'tap', 24),))],
        1: [('tap', 'tap', ((2.5, 'tap', 30),)), ('tap', 'tap', ((1.5, 'tap', 30),)), ('hand', 'tap', ()),
            ('tap', 'tap', ((1.5, 'tap', 26), (2.5, 'tap', 32)))],
        2: [('hand', 'tap', ()), ('hand', 'tap', ((1.5, 'tap', 28),)), ('tap', 'hand', ()), ('tap', 'tap', ((.5, 'tap', 24), (2.5, 'tap', 28)))],
        3: [('tap', 'tap', ((2.5, 'tap', 40),)), ('tap', 'tap', ((1.5, 'tap', 34), (2.5, 'hand', 44))), ('tap', 'tap', ((2, 'frame', 42),)),
            ('tap', 'tap', ((2.5, 'tap', 36), (2.75, 'tap', 44)))],
    }

    def pulse(self, bar, lv, pos=None, var=None, part='perc'):
        """The hand-drum layer: a low drum on ONE, brushed taps on two and three, felt more than heard.
        lv 0 quiet / 1 normal / 2 full. Ghost taps and hand strokes move with the bar's place in the phrase and
        with the phrase number (GHOST): no two neighbouring bars are the same, ONE two three is always there."""
        k = bar - self.bar0
        pos = k % 4 if pos is None else pos
        var = (k // 4) % 4 if var is None else var
        two, three, extra = self.GHOST[pos][var]
        boom, v2, v3, g = ((60, 42, 46, .75), (80, 58, 62, 1.0), (98, 72, 76, 1.15))[lv]
        ev = [(0, 1, 'boom', boom), (1, .5, two, v2 + (3 if two == 'hand' else 0)),
              (2, .5, three, v3 + (5 if pos == 3 else 3 if three == 'hand' else 0))]
        if lv == 2:
            ev.append((0, 1, 'frame', 70))
        if lv or pos % 2:                                   # the quiet sections keep only half of the ghosts
            ev += [(bt, .5, art, int(vv * g)) for bt, art, vv in extra]
        self.P.raw(part, ev, bar)

    def dark_pulse(self, bar, boom=104, frame=76):
        """Blizzard / the match goes out: the screen shows nothing, the ears get every beat. Left exactly as the
        chart was built on it (v4): big drum + frame drum on ONE, firm tap + hand on two and three."""
        self.P.raw('perc', [(0, 1, 'boom', boom), (0, 1, 'frame', frame), (1, .5, 'tap', 94), (2, .5, 'tap', 98),
                            (1, .5, 'hand', 70), (2, .5, 'hand', 74)], bar)

    # ------------------------------------------------------------------ harp
    def harp(self, bar, ch, v=70, fig='arp', pos=None, var=None, part='harp', lo=55, hi=70):
        """arp: six 8ths over the bar, a different shape for each bar of the phrase (the last one falls).
        roll: a rolled chord on ONE that rings, with a small echo later in the bar on some bars.
        ost: the turning figure of the Red Shoes intro."""
        P = self.P
        pos, var = self.where(bar, pos, var)
        r, tones = self.chord(ch)
        t = sorted(fit(x, lo, hi) for x in tones)
        rr = fit(r, 40, 52)
        if fig == 'arp':
            shape = {0: [rr, t[0], t[1], t[2], t[0] + 12, t[2]], 1: [rr, t[1], t[2], t[0] + 12, t[2], t[1]],
                     2: [rr, t[0], t[2], t[1] + 12, t[0] + 12, t[2]], 3: [rr, t[2], t[0] + 12, t[2], t[1], t[0]]}[pos]
            if var == 1 and pos in (0, 2):
                shape[3], shape[4] = shape[4], shape[3] + (12 if shape[3] + 12 <= 84 else 0)
            ev = [(k * .5, 1.4, x, v - (0 if k == 0 else 6 if k % 2 == 0 else 11)) for k, x in enumerate(shape)]
            if var == 2 and pos == 1:
                ev = ev[:5]                                     # leaves the last 8th open
        elif fig == 'roll':
            ev = [(0, 2.6, x, v - (0 if k == 0 else 4)) for k, x in enumerate([rr, t[0], t[1], t[2]] + ([t[0] + 12] if pos % 2 == 0 else []))]
            if pos == 1:
                ev.append((2, 1, t[2] if var != 1 else t[1] + 12, v - 12))
            elif pos == 3:
                ev += [(2, .5, t[1], v - 12), (2.5, .5, t[2], v - 9)]
        else:                                                   # 'ost'
            shape = [t[0], t[2], t[1] + 12, t[2], t[1], t[2]]
            if pos == 1:
                shape[4], shape[5] = t[2], t[1]
            elif pos == 3:
                shape[2], shape[4] = t[0] + 12, t[1]
            elif pos == 2 and var:
                shape[3] = t[0] + 12
            ev = [(k * .5, .6, x, v - (0 if k == 0 else 6 if k % 2 == 0 else 11)) for k, x in enumerate(shape)]
        P.raw(part, ev, bar)

    # ------------------------------------------------------------------ held harmony without horns or cellos
    def pad(self, bar, ch, v=52, parts=('violas',), lo=55, hi=68, beats=3):
        """Soft held chord: violas (two notes, soft bow) and, if named, one clarinet / bassoon inner voice."""
        r, tones = self.chord(ch)
        t = sorted(fit(x, lo, hi) for x in tones)
        for p in parts:
            if p == 'violas':
                self.P.raw(p, [(0, beats, t[0], v), (0, beats, t[2] if t[2] - t[0] <= 9 else t[1], v - 2)], bar)
            elif p == 'violins':
                a, b2 = fit(t[1], 62, 74), fit(t[2], 62, 74)
                k = (bar - self.bar0) % 4
                line = [[(0, beats, a)], [(0, beats, b2)], [(0, 2, a), (2, beats - 2, b2)], [(0, 2, b2), (2, beats - 2, a)]][k]
                self.P.raw(p, [(bt, d, x, v) for bt, d, x in line] if beats >= 3 else [(0, beats, a, v)], bar)
            elif p == 'clar':
                self.P.raw(p, [(0, beats, fit(t[1], 52, 64), v)], bar)
            elif p == 'bsn':
                self.P.raw(p, [(0, beats, fit(r, 36, 48), v)], bar)
            elif p == 'organ':
                self.P.raw(p, [(0, beats, fit(r, 43, 55), v)] + [(0, beats, x, v - 4) for x in t], bar)

    def tune(self, voices, text, bar, vel=88, beat=0.0):
        """One bar of melody on several instruments: voices = [(part, octave shift, velocity change), ...]."""
        for part, octave, dv in voices:
            self.P.add(part, text, bar, beat, vel=vel + dv, octave=octave)

    # ------------------------------------------------------------------ the toy march (tin soldier, mouse king)
    # snare ghost strokes of the toy march: [pos][var] -> beats
    SNARE = {0: [(), (2.5,), (1.5,)], 1: [(1.5, 2.5), (2.5,), (.5,)], 2: [(1.5,), (.5, 1.5), (2.5, 2.75)], 3: [(2.5,), (), (1.5,)]}

    def march(self, bar, lv, pos=None, var=None, ruff=False, part='drums', kick=True, skip=()):
        """A march that has to waltz, on a real kit: snare on every beat (ONE strongest), kick on ONE.
        lv 0: kick + side stick only. Ghost strokes move with pos / var (SNARE; level 2 plays the next bar's set
        on top), a phrase ends with a drag or, with ruff=True, a six-stroke ruff into the next bar.
        skip = beats left out (a Boss lane sounds there)."""
        pos, var = self.where(bar, pos, var)
        if lv == 0:
            ev = [(0, .5, 'kick', 66), (1, .5, 'side', 54), (2, .5, 'side', 58)]
            if pos == 3:
                ev.append((2.5, .25, 'side', 32))
            elif pos == 1 and var:
                ev.append((1.5, .25, 'side', 28))
            elif pos == 2 and var == 2:
                ev.append((2.5, .25, 'side', 26))
        else:
            k = 1.0 if lv == 1 else 1.15
            ev = [(0, .5, 'snare', int(84 * k)), (1, .5, 'snare', int(68 * k)), (2, .5, 'snare', int(72 * k))]
            if kick:
                ev.append((0, .5, 'kick', int(74 * k)))
            gh = set(self.SNARE[pos][var])
            if lv == 2:
                gh |= set(self.SNARE[(pos + 1) % 4][(var + 1) % 3])
                if pos == 2 and kick:
                    ev.append((2, .5, 'kick', 62))
            if ruff:
                gh = {g for g in gh if g < 2}
                ev += [(2 + j / 6, .1, 'snare', 40 + j * 10) for j in range(1, 6)]
            elif pos == 3:
                gh -= {2.5}
                ev += [(2.75, .2, 'snare_ghost', 30), (2.875, .1, 'snare_ghost', 36)]        # a drag into the next bar
            ev += [(g, .25, 'snare_ghost', 26 + int(g * 3) + (4 if lv == 2 else 0)) for g in sorted(gh)]
        self.P.raw(part, [e for e in ev if e[0] not in skip], bar)


def perform(S, leads=(), winds=(), rolled=('harp',), shifts=None, scale=None, depth=6, a=0, b=None, soft=('violas', 'violins')):
    """The chapter's usual performance pass (songs/_play.py), in the order that matters: rolled chords, phrase
    arches on the tunes, the form (terrace), wind breaths, and the caps that keep parts in their soft recordings."""
    b = S.nbars if b is None else b
    play.strum(S, list(rolled), ms=16, seed=S.nbars)
    play.arch(S, list(leads), a, b, depth=depth)
    sc = {'perc': .5, 'drums': .5, 'cymbal': .3, 'timpani': .5, 'bass': .6, 'vc_pizz': .7, 'tri': .5, 'wind': 0, 'glass': .3}
    sc.update(scale or {})
    play.terrace(S, shifts or {0: -10, 1: -5, 2: 3}, scale=sc)
    play.breathe(S, list(winds))
    play.cap(S, list(soft), 62)
    play.cap(S, ['marimba'], 84)
    ring(S, ['vibes'], 4.0)
