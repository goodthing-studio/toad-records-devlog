"""Sleepy-mountain jazz combo for Monster Band's snow stages (2026-11-09).

The world's sound: a warm little jazz band in a snowed-in cabin - brushes (Big Rusty brush kit), plucked upright
bass (2-feel in the verses, walking in the choruses), grand piano comping with rootless voicings, a hollow-body
jazz guitar chopping 2 and 4, soft-mallet vibraphone, tenor sax on the tunes, and a bassoon that snores.
Straight 8ths (the game wants a straight grid), relaxed but always a sound on every beat.
"""
from engine import seq, midi
import instruments as I
from songs.monster_band._plan import PlayedLine
from songs.monster_band._town import Band, parse, QUAL

QUAL.setdefault('m7b5', (0, 3, 6, 10))
QUAL.setdefault('maj9', (0, 4, 7, 11, 14))
QUAL.setdefault('7b9', (0, 4, 7, 10, 13))
QUAL.setdefault('m11', (0, 3, 7, 10, 14, 17))


def root_in(chord, lo=28):
    pc, _ = parse(chord)
    return lo + ((pc - lo) % 12)


class Snow(PlayedLine, Band):
    def __init__(self, S, seed=7, key_pc=2, minor=True):
        super().__init__(S, seed=seed, key_scale=(0, 2, 3, 5, 7, 9, 10) if minor else (0, 2, 4, 5, 7, 9, 11), key_pc=key_pc)

    SPREAD = 1.5     # dynamics: the section intensity moves velocities ~1.5x more than _town.Band (v1 sat in the top layers)

    def vel(self, part, v, inten, spread=0.45):
        return super().vel(part, v, inten, min(0.8, spread * self.SPREAD))

    def hit(self, n, part, t, name, v, inten, ms=0.0, sd=2.0, spread=.4):
        n.append((t + self.ms(ms) + self.jit(sd), .25, name, self.vel(part, v, inten, spread)))

    # ---------------- brushes
    FILLS = [[(3, 'tom_hi', 64), (3.5, 'tom_lo', 70)],
             [(2.5, 'snare', 50), (3, 'snare', 62), (3.5, 'snare', 74), (3.75, 'snare', 66)],
             [(3, 'snare', 70), (3.25, 'tom_hi', 60), (3.5, 'tom_lo', 72)]]

    def drums(self, k, kind, inten, fill=False, crash=False, part='drums'):
        n = []
        h = lambda t, a, v, ms=0, sd=2.0: self.hit(n, part, t, a, v, inten, ms, sd)
        if kind == 'A':
            h(0, 'kick', 74); h(2, 'kick', 62)
            h(1, 'snare', 90, 4); h(3, 'snare', 94, 4)
            h(0, 'stir', 34); h(2, 'stir', 30)
            for i in range(8):
                h(i * .5, 'hh', 44 if i % 2 == 0 else 28 + self.r.randint(0, 6), -2 if i % 2 else 0, 1.5)
        elif kind == 'B':
            h(0, 'kick', 86); h(2, 'kick', 72)
            if self.r.random() < 0.4 + 0.4 * inten:
                h(2.5 if k % 2 else 3.5, 'kick', 52)
            h(1, 'snare', 92, 4); h(3, 'snare', 96, 4)
            for t in (1.5, 3.5):
                if self.r.random() < 0.5:
                    h(t, 'snare', 30 + self.r.randint(0, 8), 3)
            for i in range(8):
                h(i * .5, 'ride', 70 if i % 2 == 0 else 48 + self.r.randint(0, 6), -2 if i % 2 else 0, 1.5)
            h(1, 'hh_foot', 50); h(3, 'hh_foot', 52)
        elif kind == 'snooze':
            h(0, 'kick', 64); h(2, 'kick', 54)
            h(0, 'stir', 40); h(2, 'stir', 36)
            h(1, 'hh_foot', 50); h(3, 'hh_foot', 52)
        elif kind == 'build':
            h(0, 'kick', 80)
            steps = 8 if inten < 0.65 else 16
            for i in range(steps):
                h(i * 4 / steps, 'snare', 36 + 50 * (i / steps) * (0.6 + 0.4 * inten), 2)
            fill = False
        elif kind == 'hit':
            h(0, 'kick', 96); h(0, 'crash', 80)
        if crash:
            h(0, 'crash', 74)
        if fill:
            fi = self.r.choice([i for i in range(len(self.FILLS)) if i != self.last_fill])
            self.last_fill = fi
            start = min(t for t, _, _ in self.FILLS[fi])
            n = [x for x in n if x[0] < start - 0.05 or x[2] in ('kick', 'ride', 'hh_foot')]
            for t, a, v in self.FILLS[fi]:
                h(t, a, v)
        self.add(part, n, k)

    # ---------------- upright bass: 2-feel or walking
    def bass(self, k, chord, nxt, kind, inten, part='bass'):
        cs = chord.split()
        n = []
        def note(t, p, d, v, ms=3):
            n.append((t + self.ms(ms) + self.jit(3), d * (0.9 + 0.08 * self.r.random()), p, self.vel(part, v, inten, .4)))
        r = root_in(cs[0])
        pc, iv = parse(cs[0])
        nr = root_in(nxt.split()[0]) if nxt else r
        if kind == 'two':
            r2 = root_in(cs[1]) if len(cs) == 2 else r + (7 if r + 7 <= 45 else -5)
            note(0, r, 1.8, 96)
            note(2, r2, 1.4, 86)
            if self.r.random() < 0.5 + 0.3 * inten:
                ap = nr + (1 if self.r.random() < .5 else -1)
                note(3.5, ap if ap >= 28 else nr + 1, .4, 72)
                n[-2] = (n[-2][0], 1.35, n[-2][2], n[-2][3])
        elif kind == 'walk':
            tones = [r + x for x in iv if x < 12]
            third = tones[1]
            fifth = r + 7
            if len(cs) == 2:
                r2 = root_in(cs[1])
                line = [r, third, r2]
            else:
                line = [r, third if self.r.random() < .6 else r + 2, fifth]
            line = [p + 12 if p < 28 else (p - 12 if p > 50 else p) for p in line]
            tgt = min((nr + o for o in (-12, 0, 12)), key=lambda q: abs(q - line[2]))
            step = 1 if self.r.random() < 0.7 else 2
            app = tgt + step if line[2] > tgt else tgt - step
            line.append(app if 28 <= app <= 50 else tgt + (step if app < 28 else -step))
            for b, p in enumerate(line):
                note(b, p, .9, 98 if b == 0 else (84 if b == 2 else 78))
        elif kind == 'snooze':
            note(0, r, 3.6, 76)
        elif kind == 'end':
            note(0, r, 3.0, 92)
        self.add(part, n, k)

    # ---------------- piano comping
    COMP_A = [[(0, 1.4, 64), (2.5, .4, 54)], [(1.5, .5, 60), (3.5, .4, 52)],
              [(0, .9, 62), (1.5, .4, 56), (3, .9, 54)], [(.5, .4, 56), (2, 1.5, 60)]]
    COMP_B = [[(0, .8, 74), (1.5, .4, 64), (2.5, .4, 62), (3.5, .4, 66)], [(0, .4, 70), (1, .4, 60), (2.5, 1.2, 70)],
              [(0, 1.0, 72), (1.5, .4, 62), (3, .4, 64), (3.5, .4, 60)], [(.5, .4, 66), (1.5, .4, 62), (2, 1.0, 72), (3.5, .4, 66)]]

    def comp(self, k, chord, nxt, kind, inten, part='piano', lo=52, hi=74):
        cs = chord.split()
        pats = self.COMP_B if kind == 'B' else self.COMP_A
        pat = pats[self.r.randrange(len(pats))] if kind != 'held' else [(0, 3.6, 58)]
        n = []
        for t, d, v in pat:
            c = cs[1] if len(cs) == 2 and t >= 2 else cs[0]
            if t >= 3.5 and nxt:
                c = nxt.split()[0]
            vc = self.voicing(c, lo, hi)
            vv = self.vel(part, v, inten, .45)
            for j, p in enumerate(vc):
                n.append((t + self.ms(5) + j * self.ms(5) + self.jit(5), d, p, max(1, vv - 3 * (j == 0))))
        self.add(part, n, k)

    def guitar24(self, k, chord, inten, part='gtr'):
        cs = chord.split()
        n = []
        for b in (1, 3):
            c = cs[1] if len(cs) == 2 and b >= 2 else cs[0]
            pc, iv = parse(c)
            tones = sorted({55 + ((pc + x - 55) % 12) for x in iv[1:4]})[:3]
            v = self.vel(part, 82 if b == 3 else 78, inten, .3)
            for j, p in enumerate(tones):
                n.append((b + self.ms(3) + j * self.ms(7) + self.jit(2.5), .3, p, v))
        self.add(part, n, k)

    def snore(self, k, inten, deep=38, part='bsn', short='bsn_s', offset=0.0):
        """In (a low note swelling for two and a half beats) ... and a little three-note puff out."""
        self.add(part, [(offset + self.ms(10), 2.4, deep, self.vel(part, 62, inten, .3))], k)
        self.add(short, [(offset + 2.75 + j * .25 + self.jit(4), .2, p, self.vel(short, 58 - 6 * j, inten, .3))
                         for j, p in enumerate((deep + 3, deep + 1, deep - 2))], k)
