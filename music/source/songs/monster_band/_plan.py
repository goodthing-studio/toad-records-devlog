"""Song form helper for the Monster Band world songs (2026-11-09): sections, chords per bar, levels and a continuous
intensity curve (each section ramps from a to b over its bars).

    F = Form([('intro', LOOP), ('verse', VERSE), ...], levels={'intro': 0, ...}, ramps={'intro': (.3, .4), ...})
    for k, sec, ch, i, x in F:     # bar, section name, chord spec, bar index inside the section, intensity
"""


class Form:
    def __init__(self, sections, levels, ramps):
        self.plan = []
        for name, chords in sections:
            for c in chords:
                self.plan.append((name, c))
        self.levels, self.ramps = levels, ramps
        self.N = len(self.plan)

    def start_of(self, k):
        s = self.plan[k][0]
        while k > 0 and self.plan[k - 1][0] == s:
            k -= 1
        return k

    def length_of(self, k):
        a = self.start_of(k)
        b = a
        while b + 1 < self.N and self.plan[b + 1][0] == self.plan[k][0]:
            b += 1
        return b - a + 1

    def intensity(self, k):
        a, b = self.ramps[self.plan[k][0]]
        i, n = k - self.start_of(k), self.length_of(k)
        return a + (b - a) * (i / max(1, n - 1))

    def level_list(self):
        return [self.levels[s] for s, _ in self.plan]

    def first(self, name):
        return next(k for k, (s, _) in enumerate(self.plan) if s == name)

    def sec(self, k):
        return self.plan[k][0] if 0 <= k < self.N else None

    def chord(self, k):
        return self.plan[k][1] if 0 <= k < self.N else None

    def __iter__(self):
        for k, (s, c) in enumerate(self.plan):
            yield k, s, c, k - self.start_of(k), self.intensity(k)


def cap(S, caps):
    for n, c in caps.items():
        if n in S.parts:
            S.parts[n]['notes'] = [(t, d, p, min(c, v)) for t, d, p, v in S.parts[n]['notes']]


def ring(S, parts, at_least=1.0):
    """Let mallet instruments ring (pedal down): the damper cutting short notes leaves a tick (night1 v2)."""
    for n in parts:
        if n in S.parts:
            S.parts[n]['notes'] = [(t, max(d, at_least), p, v) for t, d, p, v in S.parts[n]['notes']]


def check_bars(*texts_lists, meter=4):
    from engine import seq
    for lst in texts_lists:
        for t in (lst.values() if isinstance(lst, dict) else lst):
            n, ln = seq(t)
            assert abs(ln - meter) < 1e-6, (t, ln)


class PlayedLine:
    """_town.Band.line plus a transposition (semis) and, with played=True, the notes as played (velocity after
    dynamics), so harmony / doubling parts follow the lead's dynamics instead of its written velocity.
    With semis=0 and played=False it is note for note the same as _town.Band.line (same random draws)."""

    def line(self, part, text, k, base=82, inten=0.5, oct=0, late_ms=8, phrase_bars=2, cap=127, scoop=None,
             breath=True, stac_part=None, semis=0, played=False):
        from engine import seq
        notes, ln = seq(text, vel=base, oct_shift=oct)
        assert abs(ln - self.S.meter) < 1e-6, (text, ln)
        notes = [(t, d, p + semis, v) for t, d, p, v in notes]
        ph = (k % phrase_bars) / phrase_bars
        long_, short, out = [], [], []
        for i, (t, d, p, v) in enumerate(notes):
            pos = ph + t / (self.S.meter * phrase_bars)
            arch = 6 * (1 - (2 * pos - 1.1) ** 2)
            synco = 4 if (t % 1) in (0.25, 0.75) or ((t % 1) == 0.5 and d >= .5) else 0
            vv = min(self.vel(part, v + arch + synco, inten, .35), cap)
            dd = d * 0.92
            if breath and i == len(notes) - 1 and (k % phrase_bars) == phrase_bars - 1:
                dd = d * 0.7
            tt = t + self.ms(late_ms) + self.jit(5)
            if scoop and d >= 1 and self.r.random() < scoop:
                (short if stac_part else long_).append((tt - 0.07, 0.07, p - 1, max(1, vv - 18)))
            (short if stac_part and d <= .5 else long_).append((tt, dd, p, vv))
            out.append((t, d, p, vv))
        self.add(part, long_, k)
        if stac_part and short:
            self.add(stac_part, short, k)
        return out if played else notes
