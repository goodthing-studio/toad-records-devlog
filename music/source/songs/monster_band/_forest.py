"""Candy-forest acoustic band for Monster Band's forest stages (2026-11-09): the players, not just the notes.

The world's sound: a small acoustic band in a meadow - a strummed nylon "ukulele" (GM nylon guitar played note by
note through GMH and voiced high and re-entrant like a uke: no CC0 ukulele recording in the library yet), real
flute and clarinet (VSCO), glockenspiel sparkles, marimba, a plucked upright bass, a light stick kit and a lot of
small hand percussion (shaker, woodblock, tambourine, claps, triangle, cabasa, bell tree).

Same idea as `_town.Band`: every player plays a bar from the section kind, the chord(s) and the bar's intensity
(0..1, a continuous curve the song draws), with its own drift, phrase arches and groove micro-timing.
A bar may have two chords ('F Bb' = two beats each).

Beat clarity for the game: kick on 1 (and 3), side-stick / snare / claps on 2 and 4 in every groove bar; quiet
sections keep a soft woodblock or shaker on every beat.
"""
import random
from engine import seq, midi, Kit, Sampler, GMH, one_shots
import instruments as I
from songs.monster_band._town import Band, parse, PC
from songs.monster_band._plan import PlayedLine

VP = 'virtuosity-drums/Samples/perc/mid/'


def hand_perc():
    """Virtuosity Drums hand percussion (CC0), mid mic: woodblock-like claves, cabasa, bell tree, triangle,
    agogo, guiro, plus the VCSL shaker / tambourine / clap kit."""
    import glob, os
    from engine import LIBS
    def grab(folder, pat, layer_rx=None):
        fs = sorted(glob.glob(os.path.join(LIBS, VP + folder, pat)))
        out = []
        for i, f in enumerate(fs):
            rel = os.path.relpath(f, LIBS)
            lay = 'a'
            if layer_rx:
                import re
                m = re.search(layer_rx, os.path.basename(f))
                lay = m[1] if m else 'a'
            out.append((rel, lay, i))
        return out
    sm = lambda files, ring, vc=1.0: Sampler(one_shots(files), ring=ring, vel_curve=vc)
    base = I.vcsl_perc()
    arts = dict(base.arts)
    arts.update({
        'clave': (sm(grab('claves', '*.wav', r'_v(\d)_'), 0.5), 0),
        'cabasa': (sm(grab('cabasa', '*.wav', r'_v(\d)_'), 0.5), 0),
        'belltree': (sm(grab('belltree', '*.wav'), 2.5), 0),
        'agogo_hi': (sm(grab('agogo', 'Agogo_High*.wav', r'_v(\d)_'), 1.0), 0),
        'agogo_lo': (sm(grab('agogo', 'Agogo_Low*.wav', r'_v(\d)_'), 1.0), 0),
        'guiro': (sm(grab('guiro', 'Guiro_Med*.wav'), 0.6), 0),
        'guiro_f': (sm(grab('guiro', 'Guiro_Fast*.wav'), 0.4), 0),
        'vibraslap': (sm(grab('vibraslap', '*.wav'), 1.5), 0),
        'tri_v': (sm(grab('triangle', 'Triangle1_Hit_v*.wav', r'_v(\d)_'), 3.0), 0),
    })
    return Kit(arts)


def uke():
    """Nylon-string GM guitar, rendered note by note: soft strokes darker, a little ring after the stroke."""
    return GMH(24, bright=(1400, 6000), release=0.35, seed=24)


def chords_of(spec):
    """'F Bb' -> [('F', 0, 2), ('Bb', 2, 2)];  'F' -> [('F', 0, 4)]"""
    cs = spec.split()
    n = len(cs)
    return [(c, i * 4 / n, 4 / n) for i, c in enumerate(cs)]


def transpose_chord(name, semis):
    if not semis:
        return name
    r = name[:2] if len(name) > 1 and name[1] in '#b' else name[:1]
    q = name[len(r):]
    names = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
    return names[(PC[r] + semis) % 12] + q


class Forest(PlayedLine, Band):
    def __init__(self, S, seed=7, key_pc=5):
        super().__init__(S, seed=seed, key_scale=(0, 2, 4, 5, 7, 9, 11), key_pc=key_pc)
        self.uke_prev = None

    SPREAD = 1.5     # dynamics: the section intensity moves velocities ~1.5x more than _town.Band (v1 sat in the top layers)

    def vel(self, part, v, inten, spread=0.45):
        return super().vel(part, v, inten, min(0.8, spread * self.SPREAD))

    # ---------------- drums: a light stick kit, never heavy
    FILL_S = [
        [(3, 'tom_hi', 70), (3.25, 'tom_hi', 64), (3.5, 'tom_lo', 76), (3.75, 'tom_lo', 72)],
        [(3, 'snare', 58), (3.25, 'snare', 64), (3.5, 'snare', 72), (3.75, 'snare', 80)],
        [(3.5, 'flam', 72), (3.75, 'tom_lo', 70)],
        [(2.5, 'side', 70), (3, 'tom_hi', 70), (3.5, 'tom_lo', 76)],
    ]

    def drums(self, k, kind, inten, fill=False, crash=False, part='drums'):
        n = []
        def hit(t, name, v, ms=0.0, sd=2.0):
            n.append((t + self.ms(ms) + self.jit(sd), .25, name, self.vel(part, v, inten)))
        if kind == 'verse':        # side-stick backbeat, 8th hats, kick 1 and 3 with a skip
            hit(0, 'kick', 100)
            hit(2, 'kick', 86)
            if self.r.random() < 0.5 + 0.4 * inten:
                hit(2.5 if k % 2 else 1.5, 'kick', 64)
            hit(1, 'side', 96, ms=3)
            hit(3, 'side', 100, ms=3)
            for i in range(8):
                hit(i * .5, 'hh', 64 if i % 2 == 0 else 42 + self.r.randint(0, 8), ms=-2 if i % 2 else 0, sd=1.5)
        elif kind in ('chorus', 'pre'):   # snare backbeat, a bouncier kick, 16th hats that breathe with the phrase
            for t, v in ((0, 108), (1.75, 70), (2, 94), (2.5, 74)) if k % 2 == 0 else ((0, 108), (0.75, 68), (2, 94), (3.5, 70)):
                hit(t, 'kick', v)
            hit(1, 'snare', 98, ms=3)
            hit(3, 'snare', 104, ms=3)
            if self.r.random() < 0.6:
                hit(3.75 if k % 2 else 1.75, 'snare', 30 + self.r.randint(0, 8), ms=2)
            steps = 16 if kind == 'chorus' and inten > 0.8 else 8
            for i in range(steps):
                t = i * 4 / steps
                acc = 74 if (t % 1) == 0 else (56 if (t % 1) == 0.5 else 36 + self.r.randint(0, 8))
                hit(t, 'hh', acc, ms=-2 if (t % 1) else 0, sd=1.5)
            if kind == 'pre':
                hit(0, 'hh_foot', 46)
        elif kind == 'sleepy':     # just a kick on one and a soft pedal hat on the beats
            hit(0, 'kick', 72)
            for b in (1, 2, 3):
                hit(b, 'hh_foot', 40)
        elif kind == 'build':      # waking up: snare 8ths then 16ths
            hit(0, 'kick', 96)
            steps = 8 if inten < 0.7 else 16
            for i in range(steps):
                hit(i * 4 / steps, 'snare', 40 + 56 * (i / steps) * (0.6 + 0.4 * inten), ms=2)
            fill = False
        elif kind == 'hit':
            hit(0, 'kick', 110)
            hit(0, 'crash', 90)
        if crash:
            hit(0, 'crash', 84)
        if fill:
            fi = self.r.choice([i for i in range(len(self.FILL_S)) if i != self.last_fill])
            self.last_fill = fi
            start = min(t for t, _, _ in self.FILL_S[fi])
            n = [x for x in n if x[0] < start - 0.05 or x[2] in ('kick',) and x[0] < start + .05]
            for t, name, v in self.FILL_S[fi]:
                hit(t, name, v)
        self.add(part, n, k)

    # ---------------- small percussion
    def perc(self, k, kind, inten, part='perc'):
        n = []
        def hit(t, name, v, ms=0.0, sd=2.0):
            n.append((t + self.ms(ms) + self.jit(sd), .25, name, self.vel(part, v, inten, .4)))
        if kind in ('shaker16', 'chorus'):
            for i in range(16):
                hit(i * .25, 'shk_dn' if i % 2 == 0 else 'shk_up', 64 if i % 4 == 0 else (52 if i % 2 == 0 else 40), ms=-1 if i % 2 else 0)
        if kind == 'shaker8':
            for i in range(8):
                hit(i * .5, 'shk_dn' if i % 2 == 0 else 'shk_up', 58 if i % 2 == 0 else 40)
        if kind == 'chorus':
            hit(1, 'tamb', 86, ms=4)
            hit(3, 'tamb', 90, ms=4)
        if kind == 'tick':        # dew drops: a soft clave on every beat, a cabasa breath on the & of 4
            for b in range(4):
                hit(b, 'clave', 54 if b else 66)
            hit(3.5, 'cabasa', 40)
        self.add(part, n, k)

    def claps(self, k, inten, part='clap', double=False):
        n = [(1 + self.ms(4) + self.jit(3), .25, 'clap', self.vel(part, 90, inten, .3)),
             (3 + self.ms(4) + self.jit(3), .25, 'clap', self.vel(part, 94, inten, .3))]
        if double:
            n.append((3.75 + self.ms(3) + self.jit(3), .25, 'clap', self.vel(part, 60, inten, .3)))
        self.add(part, n, k)

    # ---------------- upright bass: bouncy roots and fifths, leading tones into the next chord
    def bass(self, k, spec, nxt, kind, inten, part='bass', tr=0):
        cs = [(transpose_chord(c, tr), t, d) for c, t, d in chords_of(spec)]
        n = []
        def note(t, p, d, v, ms=3):
            n.append((t + self.ms(ms) + self.jit(3), d * (0.88 + 0.1 * self.r.random()), p, self.vel(part, v, inten, .4)))
        def root(c):
            pc, _ = parse(c)
            return 36 + ((pc - 36) % 12) if (pc - 36) % 12 < 8 else 24 + ((pc - 24) % 12)
        if kind == 'sleepy':
            note(0, root(cs[0][0]), 3.5, 70)
        elif kind == 'end':
            note(0, root(cs[0][0]), 3.0, 96)
        elif kind == 'build':
            r = root(cs[0][0])
            for i in range(8):
                note(i * .5, r if i % 2 == 0 else r + 12, .3, 70 + 4 * i)
        else:
            for j, (c, t0, d0) in enumerate(cs):
                r = root(c)
                pc, iv = parse(c)
                fifth = r + 7
                if d0 >= 4:
                    pat = [(0, r, .9, 90), (1.5, r + 12, .3, 64), (2, fifth, .9, 80), (3, r, .4, 70), (3.5, fifth - 12 if fifth - 12 >= 28 else fifth, .3, 64)]
                else:
                    pat = [(0, r, .8, 90 if t0 == 0 else 82), (1, fifth, .4, 68)] if kind != 'chorus' else \
                          [(0, r, .7, 90 if t0 == 0 else 84), (.75, r + 12, .2, 58), (1, fifth, .45, 72)]
                for t, p, d, v in pat:
                    note(t0 + t, p, d, v)
            if nxt:
                nc = transpose_chord(nxt.split()[0], tr)
                nr = root(nc)
                last = n[-1]
                if nr != root(cs[-1][0]) and last[0] >= 3.4:   # walk into the next root from a step away
                    n[-1] = (last[0], last[1], nr + (2 if self.r.random() < 0.5 else -1), last[3])
        self.add(part, n, k)

    # ---------------- ukulele: re-entrant high voicings, island strum, accents on the &s
    def uke_voicing(self, chord, tr=0):
        pc, iv = parse(transpose_chord(chord, tr))
        tones = [(pc + x) % 12 for x in iv[:4]]
        lo, hi = 62, 79
        center = sum(self.uke_prev) / len(self.uke_prev) if self.uke_prev else 70
        out = []
        for t in tones:
            cands = [p for p in range(lo, hi + 1) if p % 12 == t]
            out.append(min(cands, key=lambda p: abs(p - center)))
        out = sorted(set(out))
        while len(out) < 4:
            out.append(out[0] + 12 if out[0] + 12 <= hi + 3 else out[-1] - 12)
            out = sorted(set(out))
        self.uke_prev = out
        return out

    STRUMS = {   # (beat, down?, vel)
        'island': [(0, 1, 86), (1, 1, 70), (1.5, 0, 78), (2.5, 0, 80), (3, 1, 72), (3.5, 0, 76)],
        'island2': [(0, 1, 86), (1, 1, 68), (1.5, 0, 76), (2, 1, 70), (2.5, 0, 82), (3.5, 0, 74)],
        'chorus': [(0, 1, 92), (.5, 0, 60), (1, 1, 74), (1.5, 0, 82), (2, 1, 80), (2.5, 0, 84), (3, 1, 76), (3.5, 0, 82)],
        'sleepy': [(0, 1, 56), (2, 1, 46)],
        'onebeat': [(0, 1, 60)],
        'eighths': [(i * .5, i % 2 == 0, 62 + 3 * i) for i in range(8)],
    }

    def uke_bar(self, k, spec, kind, inten, part='uke', tr=0):
        cs = chords_of(spec)
        pat = self.STRUMS[kind]
        n = []
        for t, down, v in pat:
            c = next(c for c, t0, d0 in reversed(cs) if t >= t0 - 1e-6)
            vc = self.uke_voicing(c, tr)
            strings = vc if down else list(reversed(vc))[:3]
            spread = self.ms(11 if down else 8)
            vv = self.vel(part, v, inten, .45)
            dur = .45 if kind != 'sleepy' else 1.6
            for i, p in enumerate(strings):
                n.append((t + i * spread + self.ms(2) + self.jit(3), dur, p, max(1, vv - (5 if i == 0 and down else 0) - 2 * i * (not down))))
        self.add(part, n, k)

    # ---------------- marimba / glock helpers with caps (marimba's top layer is a hard 'click')
    def mallet(self, part, text, k, base=70, inten=0.5, oct=0, cap=84, late_ms=2, semis=0):
        notes, ln = seq(text, vel=base, oct_shift=oct)
        assert abs(ln - self.S.meter) < 1e-6, (text, ln)
        out = []
        for t, d, p, v in notes:
            acc = 6 if (t % 1) == 0 else (-4 if (t % .5) else 0)
            out.append((t + self.ms(late_ms) + self.jit(3), d, p + semis, min(cap, self.vel(part, v + acc, inten, .35))))
        self.add(part, out, k)
        return [(t, d, p + semis, v) for t, d, p, v in notes]

    def music_box(self, part, text, k, base=70, inten=0.3, oct=0, semis=0):
        notes, ln = seq(text, vel=base, oct_shift=oct)
        assert abs(ln - self.S.meter) < 1e-6, (text, ln)
        self.add(part, [(t + self.jit(3), d, p + semis, self.vel(part, v, inten, .3)) for t, d, p, v in notes], k)


    # ---------------- clean electric guitar: 8th-note arpeggios from the chord (the "afternoon" guitar)
    def guitar_arp(self, k, spec, inten, part='gtr', tr=0, base=62, shape=(0, 1, 2, 3, 2, 1, 2, 1)):
        cs = chords_of(spec)
        n = []
        for i, j in enumerate(shape):
            t = i * .5
            c = next(c for c, t0, d0 in reversed(cs) if t >= t0 - 1e-6)
            pc, iv = parse(transpose_chord(c, tr))
            tones = sorted({55 + ((pc + x - 55) % 12) for x in iv[:4]})
            while len(tones) < 4:
                tones.append(tones[len(tones) - 3] + 12)
            p = tones[min(j, len(tones) - 1)]
            acc = 8 if i % 2 == 0 else 0
            n.append((t + self.ms(3) + self.jit(4), .9, p, self.vel(part, base + acc, inten, .4)))
        self.add(part, n, k)
