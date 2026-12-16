"""Silent-castle parlour band for Monster Band's castle stages (2026-11-09): funny, old-fashioned, a little spooky.

The world's sound (I like ragtime piano, polka, the comic court feel - harpsichord + xylophone - and
small comic woodwinds, never epic): a ragtime piano with a stride left hand at the centre, a tuba doubling the
bass, xylophone and celesta on top, pizzicato strings, clarinet and bassoon for the comic lines, a woodblock
pendulum clock, and a light old-time kit (soft kick with the tuba, snare / press roll on 2 and 4).

Stride gives every beat for free: bass note on 1 and 3, chord on 2 and 4.
"""
import os
from engine import seq, midi, Sampler, Kit, GMH, one_shots
import instruments as I
from songs.monster_band._plan import PlayedLine
from songs.monster_band._town import Band, parse, QUAL

QUAL.setdefault('m7b5', (0, 3, 6, 10))
QUAL.setdefault('dim7', (0, 3, 6, 9))
WB = 'VCSL/Idiophones/Struck Idiophones/Woodblock/'


def clock():
    """Pendulum clock: 'tick' (woodblock pitched up) and 'tock' (pitched down) - as in Cat Tower's ghost house."""
    ka = one_shots([(WB + 'wood_click_pp_rr1.wav', 'a', 0), (WB + 'wood_click_pp_rr2.wav', 'a', 1),
                    (WB + 'wood_click_mp.wav', 'b', 0), (WB + 'wood_click_f_rr1.wav', 'c', 0),
                    (WB + 'wood_click_f_rr2.wav', 'c', 1)])
    return Kit({'tick': (Sampler(ka, ring=0.3, vel_curve=1.3), 5), 'tock': (Sampler(ka, ring=0.35, vel_curve=1.3), -3)})


def celesta(seed=8):
    return GMH(8, bright=(1400, 6500), release=1.0, seed=seed)


def harpsichord(seed=6):
    return GMH(6, bright=(1500, 6500), release=0.5, seed=seed)


class Castle(PlayedLine, Band):
    def __init__(self, S, seed=7, key_pc=5):
        super().__init__(S, seed=seed, key_scale=(0, 2, 4, 5, 7, 9, 11), key_pc=key_pc)

    SPREAD = 1.5     # dynamics: the section intensity moves velocities ~1.5x more than _town.Band (v1 sat in the top layers)

    def vel(self, part, v, inten, spread=0.45):
        return super().vel(part, v, inten, min(0.8, spread * self.SPREAD))

    # ---------------- the stride left hand
    def stride(self, k, chord, inten, part='piano', kind='stride', tuba=None):
        cs = chord.split()
        n = []
        tb = []
        def bassnote(t, c, alt=False, v=84):
            pc, iv = parse(c)
            r = 36 + ((pc - 36) % 12)            # C2..B2
            if r > 43:
                r -= 12                          # keep it under G2: a big low octave
            p = r + 7 if alt and r + 7 <= 45 else r
            vv = self.vel(part, v, inten, .45)
            tt = t + self.ms(2) + self.jit(3)
            n.append((tt, .8, p, vv))
            n.append((tt + self.ms(3), .8, p + 12, max(1, vv - 8)))
            tb.append((tt + self.ms(4), .6, p, vv))
        def chordhit(t, c, v=66):
            pc, iv = parse(c)
            tones = sorted({52 + ((pc + x - 52) % 12) for x in iv[:4]})   # E3..D#4
            vv = self.vel(part, v, inten, .45)
            for j, p in enumerate(tones[:4]):
                n.append((t + self.ms(4) + j * self.ms(2) + self.jit(3), .45, p, max(1, vv - 2 * j)))
        if kind == 'stride':
            c1, c2 = cs[0], cs[-1]
            bassnote(0, c1, v=86)
            chordhit(1, c1, 64)
            bassnote(2, c2, alt=(c1 == c2), v=78)
            chordhit(3, c2, 68)
        elif kind == 'soft':     # intro / moon break: bass on 1, a soft chord on 3
            bassnote(0, cs[0], v=60)
            chordhit(2, cs[-1], 48)
        elif kind == 'end':
            bassnote(0, cs[0], v=100)
            chordhit(0, cs[0], 92)
        self.add(part, n, k)
        if tuba:
            self.add(tuba, tb, k)

    def rh(self, part, text, k, base=80, inten=0.5, octave=True, third=False, late_ms=3, oct=0, cap=112):
        """Ragtime right hand: the tune, doubled an octave down on the strong notes (or a third below), with the
        syncopated (off-beat, long) notes leaned on."""
        notes, ln = seq(text, vel=base, oct_shift=oct)
        assert abs(ln - self.S.meter) < 1e-6, (text, ln)
        out = []
        for t, d, p, v in notes:
            synco = 8 if (t % 1) == 0.5 and d >= 1 else (4 if (t % 1) == 0 else -4)
            vv = min(cap, self.vel(part, v + synco, inten, .4))
            tt = t + self.ms(late_ms) + self.jit(4)
            out.append((tt, d * .9, p, vv))
            if octave and (d >= .5):
                out.append((tt + self.ms(2), d * .9, p - 12, max(1, vv - 14)))
            elif third:
                q = p - 3
                while q % 12 not in self.scale:
                    q -= 1
                out.append((tt + self.ms(2), d * .9, q, max(1, vv - 16)))
        self.add(part, out, k)
        return notes

    def drums(self, k, kind, inten, part='drums', fill=False):
        n = []
        def h(t, a, v, ms=0, sd=2.0):
            n.append((t + self.ms(ms) + self.jit(sd), .25, a, self.vel(part, v, inten, .4)))
        if kind == 'march':
            h(0, 'kick', 80); h(2, 'kick', 70)
            h(1, 'snare', 74, 2); h(3, 'snare', 80, 2)
            if self.r.random() < 0.5:
                h(3.5, 'snare', 40, 2)
        elif kind == 'press':                    # the old-time press roll on 4 into the next bar
            h(0, 'kick', 84); h(2, 'kick', 72)
            h(1, 'snare', 80, 2); h(3, 'buzz', 74, 2)
        elif kind == 'end':
            h(0, 'kick', 96); h(0, 'crash', 84)
        if fill:
            n = [x for x in n if x[0] < 2.9]
            for t, v in ((3, 66), (3.25, 72), (3.5, 80), (3.75, 88)):
                h(t, 'snare', v, 2)
        self.add(part, n, k)

    def clock(self, k, inten, part='clock', every=1):
        n = []
        for b in range(0, 4, every):
            n.append((b + self.jit(1.5), .25, 'tick' if b % 2 == 0 else 'tock', self.vel(part, 70 if b % 2 == 0 else 62, inten, .3)))
        self.add(part, n, k)

    def pizz(self, k, chord, inten, part='pizz'):
        """Pizzicato after-beats (the & of 2 and 4) - the sneaking-around colour."""
        cs = chord.split()
        n = []
        for t in (1.5, 3.5):
            c = cs[-1] if t > 2 else cs[0]
            pc, iv = parse(c)
            for j, x in enumerate(iv[:3]):
                p = 60 + ((pc + x - 60) % 12)
                n.append((t + self.ms(3) + self.jit(3), .3, p, self.vel(part, 66, inten, .35)))
        self.add(part, n, k)


def dulcimer():
    """Plucked psaltery (VCSL, CC0) - our hammered-dulcimer colour; transpose as in Cat Tower's _egypt.qanun()."""
    from engine import note_regions
    regs = note_regions('VCSL-flat/Psaltery_Bowed_and_Plucked/Pluck',
                        r'BowedPsaltery_(?P<note>[A-G]#?\d)_Main_Pluck_rr(?P<rr>\d)', transpose=12)
    return Sampler(regs, kind='oneshot', ring=3.0, vel_curve=1.2)


def cello_pizz():
    """VSCO cello pizz without the three takes with a recorded string slap (see docs/songwriting.md)."""
    bad = ('pizzT_C3_v2_RR1', 'pizzT_C3_v1_RR2', 'pizzT_B1_v1_RR2')
    regs = [r for r in I.cellos_pizz().regions if not os.path.basename(r.path).startswith(bad)]
    return Sampler(regs, kind='oneshot', ring=2.2, vel_curve=1.3)
