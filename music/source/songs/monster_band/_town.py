"""Toy-town funk band for Monster Band's city stages: the players, not just the notes.

Each player (drums, bass, keys, guitar, horns, lead, music box) plays a bar from: the section kind, the chord and the
next chord, and the bar's *intensity* (0..1, a continuous curve the song file draws - crescendos into choruses,
a sudden drop at the breakdown, a slow build back). What makes it sound played rather than pasted:

  * dynamics follow the intensity curve AND the phrase (a 2-bar arch, the end of a phrase relaxes),
    and every part drifts a little on its own;
  * groove micro-timing (ms, never enough to move the beat the game judges): snare backbeat lays back, off-beat
    hats push, bass sits just behind the kick, horns lean late in verses and lock in on stabs;
  * variation: the drummer rotates grooves and never plays the same fill twice in a row, ghost-note density
    follows the intensity; the bassist approaches the next chord chromatically, pops octaves, leaves space when
    the song is quiet; the keys voice-lead and anticipate the next chord;
  * articulation: short horn notes use the staccato recordings, long ones the sustained ones; some long notes
    get a scoop from below; the last note of a phrase is shortened for a breath.

Beat clarity for the game: kick on 1, snare (or claps / side-stick) on 2 and 4 in every groove section.
"""
import random
from engine import seq, midi

PC = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8,
      'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
QUAL = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'm7': (0, 3, 7, 10), 'maj7': (0, 4, 7, 11),
        'm9': (0, 3, 7, 10, 14), '9': (0, 4, 7, 10, 14), '13': (0, 4, 10, 14, 21), '7#9': (0, 4, 10, 15),
        '7sus': (0, 5, 7, 10), '6': (0, 4, 7, 9), 'm6': (0, 3, 7, 9), 'add9': (0, 4, 7, 14), 'sus': (0, 5, 7)}


def parse(name):
    r = name[:2] if len(name) > 1 and name[1] in '#b' else name[:1]
    return PC[r], QUAL[name[len(r):]]


def bass_root(name, lo=28):
    """Root between E1 (28) and D#2."""
    pc, _ = parse(name)
    p = lo + ((pc - lo) % 12)
    return p


class Band:
    def __init__(self, S, seed=7, key_scale=(0, 2, 3, 5, 7, 9, 10), key_pc=2):
        self.S, self.r = S, random.Random(seed)
        self.spb = S.spb
        self.drift = {}
        self.scale = [(key_pc + x) % 12 for x in key_scale]
        self.prev_voicing = None
        self.last_fill = -1
        self.groove_i = 0

    # ---------------- helpers
    def ms(self, x):
        return x / 1000.0 / self.spb

    def jit(self, sd_ms):
        return self.ms(self.r.gauss(0, sd_ms))

    def dv(self, part, sd=1.8):
        d = self.drift.get(part, 0.0) * 0.85 + self.r.gauss(0, sd)
        d = max(-8, min(8, d))
        self.drift[part] = d
        return d

    def vel(self, part, v, inten, spread=0.45):
        """Written velocity -> played: louder with intensity, own drift, small scatter."""
        out = v * (1 - spread / 2 + spread * inten) + self.dv(part) + self.r.gauss(0, 2.5)
        return int(max(1, min(127, round(out))))

    def add(self, part, notes, bar):
        self.S.add(part, notes, bar=bar)

    # ---------------- drums
    FILLS = [
        [(3, 'snare', 70), (3.25, 'snare', 78), (3.5, 'snare', 88), (3.75, 'snare', 100)],
        [(2.5, 'snare', 76), (3, 'tom_hi', 92), (3.25, 'tom_hi', 84), (3.5, 'tom_lo', 96), (3.75, 'tom_lo', 90)],
        [(3, 'flam', 96), (3.5, 'snare', 84), (3.75, 'tom_lo', 100)],
        [(2.75, 'snare', 70), (3.25, 'snare', 82), (3.5, 'tom_hi', 92), (3.75, 'tom_lo', 102)],
        [(3, 'snare', 104), (3, 'kick', 100), (3.5, 'snare', 98), (3.5, 'kick', 96), (3.75, 'snare', 108), (3.75, 'kick', 104)],
        [(2, 'tom_hi', 86), (2.5, 'tom_hi', 80), (3, 'tom_lo', 94), (3.5, 'tom_lo', 90), (3.75, 'snare', 100)],
    ]
    GROOVES = [  # kick positions, extra snare ghosts (beats) - 16th-note funk patterns
        ((0, 0.75, 2, 2.5), (1.75, 3.25)),
        ((0, 0.75, 2.25, 2.5), (0.5, 1.75, 3.75)),
        ((0, 1.5, 2, 2.75), (1.25, 2.25, 3.5)),
        ((0, 0.75, 1.5, 2.5), (1.75, 3.25, 3.75)),
    ]

    def drums(self, k, kind, inten, fill=False, crash=False, open_hat=False, part='drums'):
        n = []
        def hit(t, name, v, ms=0.0, sd=2.0):
            n.append((t + self.ms(ms) + self.jit(sd), .25, name, self.vel(part, v, inten)))
        if kind == 'tick':           # the wind-up key: rim ticks speeding up
            for t in (0, 1, 2, 2.5, 3, 3.5, 3.75):
                hit(t, 'rim', 46 + 6 * t)
        elif kind == 'count':
            for b in range(4):
                hit(b, 'kick', 96)
            for i in range(8):
                hit(i * .5, 'hh', 66 if i % 2 == 0 else 40, -3 if i % 2 else 0)
        elif kind in ('groove', 'verse', 'pre', 'chorus', 'last'):
            kicks, ghosts = self.GROOVES[self.groove_i % len(self.GROOVES)]
            if kind in ('chorus', 'last') and k % 2 == 1:
                kicks = tuple(sorted(set(kicks) | {3.5}))
            for t in kicks:
                hit(t, 'kick', 114 if t == 0 else (100 if t == 2 else 82))
            hit(1, 'snare', 104, ms=4)
            hit(3, 'snare', 108, ms=4)   # lays back a little (7 ms measured 10-11 ms blind beat error; 4 keeps the feel)
            dens = 0.35 + 0.6 * inten
            for t in ghosts:
                if self.r.random() < dens:
                    hit(t, 'snare', 26 + self.r.randint(0, 10), ms=3)
            hat = 'hh_34' if kind in ('chorus', 'last') and inten > 0.8 else 'hh'
            for i in range(16):
                t = i * .25
                if open_hat and t == 3.5:
                    hit(t, 'hh_open', 74, -2)
                    continue
                if open_hat and t == 3.75:
                    continue
                if kind == 'verse' and i % 2 == 1 and inten < 0.5:
                    continue                                   # quieter verse: 8th hats
                acc = 84 if i % 4 == 0 else (66 if i % 4 == 2 else 40 + self.r.randint(0, 8))
                hit(t, hat, acc, ms=-2 if i % 2 else 0, sd=1.5)
            if kind == 'pre':
                hit(0, 'hh_foot', 50)
            self.groove_i += 1 if k % 2 == 1 else 0
        elif kind == 'break':        # side-stick on 2 & 4, kick on 1, pedal hat
            hit(0, 'kick', 100)
            hit(1, 'side', 92, ms=6)
            hit(3, 'side', 96, ms=6)
            for b in range(4):
                hit(b + .5, 'hh_foot', 46)
            if inten > 0.35:
                hit(2.5, 'kick', 76)
            if inten > 0.55:
                for i in range(8):
                    hit(i * .5, 'hh', 58 if i % 2 == 0 else 36, -3 if i % 2 else 0)
        elif kind == 'build':        # the last bars of the breakdown: snare 8ths then 16ths, crescendo
            hit(0, 'kick', 104)
            steps = 8 if inten < 0.75 else 16
            for i in range(steps):
                t = i * 4 / steps
                hit(t, 'snare', 50 + 50 * (i / steps) * (0.6 + 0.4 * inten), ms=2)
            fill = False
        elif kind == 'hit':          # band stab on 1
            hit(0, 'kick', 120)
            hit(0, 'crash', 104)
        elif kind == 'tag':
            for t in (0, 1.5, 2.5):
                hit(t, 'kick', 110)
                hit(t, 'snare', 96)
            hit(0, 'crash', 100)
        if crash:
            hit(0, 'crash', 96)
        if fill:
            choices = [i for i in range(len(self.FILLS)) if i != self.last_fill]
            fi = self.r.choice(choices)
            self.last_fill = fi
            start = min(t for t, _, _ in self.FILLS[fi])
            n = [x for x in n if x[0] < start - 0.05 or (x[2] == 'kick' and x[0] < start + 0.05)]   # the groove stops where the fill starts
            for t, name, v in self.FILLS[fi]:
                hit(t, name, v)
        self.add(part, n, k)

    # ---------------- bass
    PATS = [
        [(0, 0, .7, 112), (0.75, 0, .2, -1), (1.5, 12, .25, 92), (2, 0, .45, 100), (2.75, 7, .2, 80), (3, 10, .4, 86), (3.5, 12, .25, 90)],
        [(0, 0, .45, 112), (0.5, 0, .2, -1), (0.75, 12, .2, 95), (1.5, 7, .4, 88), (2, 0, .7, 104), (3, 10, .3, 86), (3.25, 12, .2, 88), (3.5, 7, .3, 84)],
        [(0, 0, .9, 110), (1.75, 12, .2, 90), (2.25, -1 + 1, .2, -1), (2.5, 0, .4, 96), (3.5, 7, .4, 86)],
        [(0, 0, .3, 114), (0.25, 0, .2, -1), (0.75, 0, .3, 96), (1.5, 12, .2, 96), (1.75, 10, .2, 84), (2, 7, .45, 96), (3, 0, .3, 92), (3.5, 3, .25, 84)],
    ]

    def bass(self, k, chord, nxt, kind, inten, part='bass', ghost_part='ghost'):
        r = bass_root(chord)
        main, gh = [], []
        def note(t, p, d, v, ms=3):
            main.append((t + self.ms(ms) + self.jit(3), d * (0.9 + 0.1 * self.r.random()), p, self.vel(part, v, inten, .35)))
        if kind == 'break':
            note(0, r, 1.6, 100)
            if inten > 0.3:
                note(2.5, r, .4, 82)
            if inten > 0.6:
                note(3.5, r + 12, .25, 86)
        elif kind == 'build':
            for i in range(8):
                note(i * .5, r if i % 2 == 0 else r + 12, .3, 84 + 3 * i)
        elif kind in ('hit', 'tag'):
            note(0, r, 1.5, 116)
        elif kind == 'end':
            note(0, r, 2.5, 116)
        else:
            pat = self.PATS[(k + (1 if kind in ('chorus', 'last') else 0)) % len(self.PATS)]
            if inten < 0.45:
                pat = self.PATS[2]
            for t, iv, d, v in pat:
                if v < 0:      # dead note
                    gh.append((t + self.ms(3) + self.jit(3), .15, r + max(iv, 0), self.vel(ghost_part, 70, inten)))
                    continue
                note(t, r + iv, d, v)
            if nxt and nxt != chord:   # chromatic approach into the next root on the last 8th
                nr = bass_root(nxt)
                tgt = nr if abs(nr - r) <= 7 else (nr - 12 if nr > r else nr + 12)
                main = [x for x in main if x[0] < 3.45]
                note(3.5, tgt + (1 if self.r.random() < 0.5 else -1), .35, 92)
        self.add(part, main, k)
        if gh:
            self.add(ghost_part, gh, k)

    # ---------------- keys
    def voicing(self, chord, lo=52, hi=74):
        pc, iv = parse(chord)
        tones = [(pc + x) % 12 for x in (iv[1:] if len(iv) >= 4 else iv)]   # rootless when we can
        center = sum(self.prev_voicing) / len(self.prev_voicing) if self.prev_voicing else 62
        out = []
        for t in tones:
            cands = [p for p in range(lo, hi + 1) if p % 12 == t]
            out.append(min(cands, key=lambda p: abs(p - center)))
        out = sorted(set(out))
        self.prev_voicing = out
        return out

    def keys(self, k, chord, nxt, kind, inten, part='keys'):
        v = self.voicing(chord)
        n = []
        def stab(t, d, vel, vc=None):
            for i, p in enumerate(vc or v):
                n.append((t + self.ms(5) + self.jit(5) + i * self.ms(4), d, p, self.vel(part, vel - 4 * (i == 0), inten, .4)))
        if kind in ('verse', 'groove'):
            pat = [(0, .3, 74), (1.5, .25, 62), (2.75, .2, 58), (3.5, .3, 66)] if k % 2 == 0 else \
                  [(0.5, .25, 66), (1.75, .2, 58), (2.5, .5, 70)]
            for t, d, vv in pat:
                stab(t, d, vv)
        elif kind in ('pre',):
            for b in range(4):
                stab(b, .45, 60 + 8 * b)
        elif kind in ('chorus', 'last'):
            stab(0, .9, 84)
            stab(1.5, .4, 66)
            stab(2.5, .8, 76)
            if nxt and nxt != chord:
                saved = self.prev_voicing
                stab(3.75, .4, 80, self.voicing(nxt))           # push into the next bar
                self.prev_voicing = saved
        elif kind == 'break':
            stab(0, 3.5, 52)
        elif kind in ('hit', 'tag', 'end'):
            stab(0, 2.5 if kind == 'end' else .6, 96)
        self.add(part, n, k)

    # ---------------- guitar
    def guitar(self, k, chord, kind, inten, part='gtr'):
        top = [p + 12 for p in (self.prev_voicing or self.voicing(chord))[-2:]]
        n = []
        if kind in ('chorus', 'last'):
            acc = {2: 104, 6: 96, 10: 104, 14: 96}
            for i in range(16):
                v = acc.get(i, 46 + self.r.randint(0, 12))
                for p in top:
                    n.append((i * .25 + self.ms(-2 if i % 2 else 0) + self.jit(2.5), .1, p, self.vel(part, v, inten, .3)))
        elif kind == 'verse' and inten > 0.3:
            for t in (1.75, 3.75):
                for p in top:
                    n.append((t + self.jit(3), .12, p, self.vel(part, 92, inten, .3)))
        self.add(part, n, k)

    # ---------------- melody players
    def line(self, part, text, k, base=82, inten=0.5, oct=0, late_ms=8, phrase_bars=2, cap=127, scoop=None,
             breath=True, stac_part=None):
        """A melody bar: phrase arch, syncopation accents, breath at the phrase end, optional scoops,
        and (if stac_part) short notes go to the staccato recording."""
        notes, ln = seq(text, vel=base, oct_shift=oct)
        assert abs(ln - self.S.meter) < 1e-6, (text, ln)
        ph = (k % phrase_bars) / phrase_bars
        long_, short = [], []
        for i, (t, d, p, v) in enumerate(notes):
            pos = ph + t / (self.S.meter * phrase_bars)
            arch = 6 * (1 - (2 * pos - 1.1) ** 2)
            synco = 4 if (t % 1) in (0.25, 0.75) or ((t % 1) == 0.5 and d >= .5) else 0
            vv = self.vel(part, v + arch + synco, inten, .35)
            vv = min(vv, cap)
            dd = d * 0.92
            if breath and i == len(notes) - 1 and (k % phrase_bars) == phrase_bars - 1:
                dd = d * 0.7
            tt = t + self.ms(late_ms) + self.jit(5)
            if scoop and d >= 1 and self.r.random() < scoop:
                (short if stac_part else long_).append((tt - 0.07, 0.07, p - 1, max(1, vv - 18)))
            (short if stac_part and d <= .5 else long_).append((tt, dd, p, vv))
        self.add(part, long_, k)
        if stac_part and short:
            self.add(stac_part, short, k)
        return notes

    def harmonize(self, notes, below=True):
        """Diatonic third below (or above) each melody note in the key scale."""
        out = []
        for t, d, p, v in notes:
            q = p - 3 if below else p + 3
            while q % 12 not in self.scale:
                q += -1 if below else 1
            if abs(q - p) < 3:
                q = q - 1 if below else q + 1
            out.append((t, d, q, v))
        return out

    def music_box(self, part, text, k, base=70, inten=0.3, oct=0):
        notes, ln = seq(text, vel=base, oct_shift=oct)
        assert abs(ln - self.S.meter) < 1e-6, (text, ln)
        self.add(part, [(t + self.jit(3), d, p, self.vel(part, v, inten, .3)) for t, d, p, v in notes], k)
