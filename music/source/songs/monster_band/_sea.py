"""Bubble-sea Latin band for Monster Band's sea stages (2026-11-09).

The world's sound: a small Cuban / Caribbean band under water - piano montuno, a plucked "baby bass" (Meatbass
upright), real hand percussion from the Virtuosity Drums library (congas + tumba, bongos, guiro, claves, cowbell,
shaker - all CC0), a charanga front line (flute + violin section, VSCO) and vibraphone "bubbles".

Every player plays a bar from the section kind, the chord and the bar's intensity (0..1), with its own drift and
micro-timing (`_town.Band` helpers). Beat clarity for the game: the bass and the guiro's long stroke land on 1,
the conga slap on 2, guiro on every beat, the cowbell on every beat in the loud sections.
"""
import glob, os, re
from engine import seq, midi, Kit, Sampler, one_shots, LIBS
import instruments as I
from songs.monster_band._plan import PlayedLine
from songs.monster_band._town import Band, parse, QUAL

QUAL.setdefault('m7b5', (0, 3, 6, 10))
QUAL.setdefault('maj9', (0, 4, 7, 11, 14))
QUAL.setdefault('7b9', (0, 4, 7, 10, 13))
VP = 'virtuosity-drums/Samples/perc/mid/'


def latin_kit():
    """Hand percussion, mid mic. Articulations:
    conga (open, 3 layers) | slap (muted high conga, 2 layers) | tumba (low, open, 4 layers)
    bongo_hi / bongo_lo | guiro (long stroke) / guiro_s (short) | clave | cowbell | shk_d / shk_u | agogo_hi / agogo_lo"""
    def grab(folder, pat, layer_rx=None, order=None):
        fs = sorted(glob.glob(os.path.join(LIBS, VP + folder, pat)))
        out = []
        for i, f in enumerate(fs):
            lay = 'a'
            if layer_rx:
                m = re.search(layer_rx, os.path.basename(f))
                lay = m[1] if m else 'a'
            out.append((os.path.relpath(f, LIBS), lay, i))
        if not out:
            raise FileNotFoundError(folder + pat)
        return one_shots(out, order)
    sm = lambda regs, ring, vc=0.9: Sampler(regs, ring=ring, vel_curve=vc)
    return Kit({
        'conga': (sm(grab('conga', 'Conga_22_HitN_*.wav', r'HitN_(\d+)_', ['1', '51', '101']), 1.2), 0),
        'slap': (sm(grab('conga', 'Conga_17_HitHM1_*.wav', r'HitHM1_(\d+)_', ['1', '71']), 0.6), 0),
        'tumba': (sm(grab('tumba', 'Tumba_24_*.wav', r'HitN_(\d+)_', ['1', '41', '71', '101']), 1.4), 0),
        'bongo_hi': (sm(grab('bongoh', '*.wav', r'_v(\d)_'), 0.6), 0),
        'bongo_lo': (sm(grab('bongol', '*.wav', r'_v(\d)_'), 0.7), 0),
        'guiro': (sm(grab('guiro', 'Guiro_Med*.wav'), 0.7), 0),
        'guiro_s': (sm(grab('guiro', 'Guiro_Fast*.wav'), 0.4), 0),
        'clave': (sm(grab('claves', '*.wav', r'_v(\d)_'), 0.5), 0),
        'cowbell': (sm(grab('cowbell', '*.wav', r'_v(\d)_'), 0.9), 0),
        'shk_d': (sm(grab('shaker', '*Shake1D*.wav'), 0.4), 0),
        'shk_u': (sm(grab('shaker', '*Shake1U*.wav'), 0.4), 0),
        'agogo_hi': (sm(grab('agogo', 'Agogo_High*.wav', r'_v(\d)_'), 1.0), 0),
        'agogo_lo': (sm(grab('agogo', 'Agogo_Low*.wav', r'_v(\d)_'), 1.0), 0),
        'vibraslap': (sm(grab('vibraslap', '*.wav', r'_(\d+)_\d+_rr'), 1.5), 0),
    })


class Sea(PlayedLine, Band):
    def __init__(self, S, seed=7, key_pc=7, minor=True):
        super().__init__(S, seed=seed, key_scale=(0, 2, 3, 5, 7, 9, 10) if minor else (0, 2, 4, 5, 7, 9, 11), key_pc=key_pc)
        self.top_prev = None

    SPREAD = 1.5     # dynamics: the section intensity moves velocities ~1.5x more than _town.Band (v1 sat in the top layers)

    def vel(self, part, v, inten, spread=0.45):
        return super().vel(part, v, inten, min(0.8, spread * self.SPREAD))

    def hit(self, n, part, t, name, v, inten, ms=0.0, sd=2.0, spread=.4):
        n.append((t + self.ms(ms) + self.jit(sd), .25, name, self.vel(part, v, inten, spread)))

    # ---------------- percussion section
    def congas(self, k, kind, inten, part='perc'):
        n = []
        h = lambda t, a, v, ms=0: self.hit(n, part, t, a, v, inten, ms)
        if kind == 'tumbao':           # heel-tip feel, slap on 2, open tones on 4 and 4& (tumba answers)
            h(0, 'conga', 44); h(.5, 'conga', 30)
            h(1, 'slap', 100, 2); h(1.5, 'conga', 30)
            h(2, 'conga', 46); h(2.5, 'conga', 32)
            h(3, 'conga', 88, 1); h(3.5, 'tumba', 78 if k % 2 else 72, 1)
            if inten > 0.8 and k % 2 == 1:
                h(3.75, 'conga', 70)
        elif kind == 'soft':           # breakdown / intro: just the open tones and the slap
            h(0, 'tumba', 66); h(1, 'slap', 80, 2)
            h(2, 'conga', 54); h(3, 'conga', 74); h(3.5, 'tumba', 56)
        elif kind == 'roll':           # into a big section
            for i in range(8):
                h(2 + i * .25, 'conga' if i % 2 == 0 else 'tumba', 60 + 5 * i)
        self.add(part, n, k)

    def bongos(self, k, inten, part='perc2'):
        """Martillo: eight strokes, the open hi tone on 1 and 3, low drum on the & of 4."""
        n = []
        for i in range(8):
            t = i * .5
            a = 'bongo_lo' if i == 7 else 'bongo_hi'
            v = 82 if i in (0, 4) else (66 if i == 7 else 40 + self.r.randint(0, 10))
            self.hit(n, part, t, a, v, inten, ms=-1 if i % 2 else 0)
            if inten > 0.85 and i in (3, 6) and self.r.random() < 0.5:
                self.hit(n, part, t + .25, 'bongo_hi', 36, inten)
        self.add(part, n, k)

    def guiro(self, k, inten, part='perc2', kind='full'):
        n = []
        if kind == 'full':      # long on 1 and 3, short on 2 and 4 (+ a flick on 4&): every beat has a scrape
            for t, a, v in ((0, 'guiro', 82), (1, 'guiro_s', 74), (2, 'guiro', 76), (3, 'guiro_s', 76), (3.5, 'guiro_s', 44)):
                self.hit(n, part, t, a, v, inten, sd=2.5)
        else:
            for t, a, v in ((0, 'guiro', 66), (2, 'guiro', 60)):
                self.hit(n, part, t, a, v, inten, sd=2.5)
        self.add(part, n, k)

    def clave(self, k, inten, part='clave', side=None):
        """Son clave 3-2 over two bars: 1, 2&, 4 | 2, 3."""
        side = side if side is not None else k % 2
        ts = (0, 1.5, 3) if side == 0 else (1, 2)
        n = []
        for t in ts:
            self.hit(n, part, t, 'clave', 88 if t in (0, 1) else (66 if t == 1.5 else 78), inten, sd=1.5, spread=.3)
        self.add(part, n, k)

    def cowbell(self, k, inten, part='bell'):
        """Bongocero's bell: quarters, mouth (accent) on 1 and 3, neck on 2 and 4, an & pickup now and then."""
        n = []
        for b in range(4):
            self.hit(n, part, b, 'cowbell', 96 if b % 2 == 0 else 70, inten, sd=1.5)
        if self.r.random() < 0.35 + 0.4 * inten:
            self.hit(n, part, 3.5, 'cowbell', 56, inten)
        self.add(part, n, k)

    def shaker(self, k, inten, part='perc2', sixteenth=False):
        n = []
        steps = 16 if sixteenth else 8
        for i in range(steps):
            t = i * 4 / steps
            v = 60 if (t % 1) == 0 else (48 if (t % .5) == 0 else 36)
            self.hit(n, part, t, 'shk_d' if i % 2 == 0 else 'shk_u', v, inten, ms=-1 if i % 2 else 0, sd=1.5)
        self.add(part, n, k)

    # ---------------- baby bass: root on 1 (the game needs it), the & of 2 and 3, anticipate the next chord on 4&
    def bass(self, k, chord, nxt, kind, inten, part='bass'):
        pc, iv = parse(chord.split()[0])
        r = 36 + ((pc - 36) % 12) if (pc - 36) % 12 < 7 else 24 + ((pc - 24) % 12)
        fifth = r + 7 if r + 7 <= 47 else r - 5
        n = []
        def note(t, p, d, v, ms=2):
            n.append((t + self.ms(ms) + self.jit(3), d * (0.88 + 0.1 * self.r.random()), p, self.vel(part, v, inten, .4)))
        if kind == 'soft':
            note(0, r, 1.6, 84)
            note(2, fifth, 1.4, 70)
        elif kind == 'end':
            note(0, r, 2.5, 104)
        else:
            note(0, r, .9, 94)
            note(1.5, fifth, .45, 62)          # the & of 2 lighter than the beats (v1: '&' read louder than 2 and 4)
            note(2, fifth, .9, 84)
            if len(chord.split()) == 2:      # second chord on beat 3
                pc2, _ = parse(chord.split()[1])
                r2 = 36 + ((pc2 - 36) % 12) if (pc2 - 36) % 12 < 7 else 24 + ((pc2 - 24) % 12)
                n[-1] = (n[-1][0], n[-1][1], r2, n[-1][3])
            if nxt:
                pn, _ = parse(nxt.split()[0])
                rn = 36 + ((pn - 36) % 12) if (pn - 36) % 12 < 7 else 24 + ((pn - 24) % 12)
                note(3.5, rn, .5, 72)          # the anticipation: tumbao
            else:
                note(3, r, .8, 84)
        self.add(part, n, k)

    # ---------------- piano montuno: octave top line on the even 8ths, inner dyad on the odd ones,
    # accents on the anticipations (2& and 4&)
    def montuno_voicing(self, chord):
        pc, iv = parse(chord)
        tones = sorted({(pc + x) % 12 for x in iv})
        lo, hi = 67, 79
        cands = sorted(p for p in range(lo, hi + 1) if p % 12 in tones)
        return cands

    def montuno(self, k, chord, nxt, inten, part='piano', kind='full'):
        cs = chord.split()
        n = []
        def at(t):
            return cs[1] if len(cs) == 2 and t >= 2 else cs[0]
        if kind == 'pads':
            vc = self.montuno_voicing(cs[0])
            for j, p in enumerate(vc[:4]):
                n.append((self.ms(4) + j * self.ms(6) + self.jit(3), 3.6, p - 12, self.vel(part, 52, inten, .3)))
            self.add(part, n, k)
            return
        shape = [0, 2, 1, 3, 2, 1, 3, 2] if k % 2 == 0 else [3, 1, 2, 0, 1, 2, 0, 1]
        for i in range(8):
            t = i * .5
            c = at(t)
            if i == 7 and nxt:
                c = nxt.split()[0]            # the 4& anticipates the next bar
            vc = self.montuno_voicing(c)
            acc = i in (3, 7)
            base = 64 if acc else (80 if i % 2 == 0 else 56)
            v = self.vel(part, base, inten, .45)
            tt = t + self.ms(3) + self.jit(4)
            if i % 2 == 0 or acc:
                top = vc[min(len(vc) - 1, 1 + shape[i])]
                n.append((tt, .42, top, v))
                n.append((tt + self.ms(2), .42, top - 12, max(1, v - 10)))
            else:
                for p in vc[:2]:
                    n.append((tt, .38, p - 12 if p > 72 else p, max(1, v - 6)))
        self.add(part, n, k)

    def bubbles(self, k, chord, inten, part='vib', oct=0):
        """Vibraphone bubbles: a quick rising arpeggio, a held top, two little ones later."""
        pc, iv = parse(chord.split()[0])
        tones = [(pc + x) % 12 for x in iv]
        base = 55 + ((pc - 55) % 12) + 12 * oct
        arp = sorted({base + ((t - base) % 12) for t in tones} | {base + 12 + ((t - base) % 12) for t in tones[:2]})
        n = []
        for j, p in enumerate(arp[:5]):
            n.append((j * .25 + self.jit(3), 1.5 if j == 4 else .5, p, self.vel(part, 50 + 6 * j, inten, .3)))
        hi = arp[-2:] if len(arp) >= 2 else arp
        for j, p in enumerate(hi):
            n.append((2.5 + j * .25 + self.jit(3), .8, p + 12, self.vel(part, 48 + 4 * j, inten, .3)))
        self.add(part, n, k)
