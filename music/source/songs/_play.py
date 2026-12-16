"""Performance pass: what a band does to written notes AFTER the notes are right (2026-11-09, Cat Tower 404 pass).

Pen (songs/_util.py) gives every note a metric accent, a phrase arch and a few ms of scatter while it is written.
What it cannot know is the form: where the piece is quiet, where it builds, which chords are rolled, where a
drummer would change the pattern. These functions work on a finished Song (S.parts[name]['notes'], notes as
(beat, dur, pitch, vel)) and are called at the END of a song module, loudest-level effects last:

    terrace(S, {0: -16, 1: -6, 2: +4})         sections are PLAYED softer / harder (other recordings, other tone),
                                               not just turned down by the mix; crescendo into a louder section
    hairpin(S, ['flute'], 44, 48, -8, +10)     one crescendo / diminuendo over bars [a, b)
    arch(S, ['flute', 'koto'], 12, 20)         each 4-bar phrase grows to ~60 % and relaxes at its end
    squeeze(S, 'violins', 38, 62)              keep a part inside chosen recorded layers (soft bowing = round tone)
    cap(S, ['marimba'], 84)                    never reach a library's hard top layer
    strum(S, ['harp', 'koto'], ms=18)          chords are rolled low to high like a hand does, top note sings
    breathe(S, 'flute')                        a wind player lifts before a rest and cannot hold forever
    grace(S, 'flute', scale, share=.2)         a few grace notes before long accented notes, from the scale
    report(S)                                  velocity range per part after all this (run it once per song)

All of them only change velocity, length and a few ms of onset: the beat grid the game reads is untouched.
Lengths (breathe's lift / longest, grace's length and min_dur) are in the song's BEATS: in a 7/8 song a beat is an
eighth note, so pass about three times the 4/4 values there.
The rule they serve: a recorded instrument has a different TONE at each dynamic. A song whose velocities sit in
one layer has one tone all the way through, however much the mix fader moves ("力度写死 = 音色写死").
"""
import math
import random


def clip(v):
    return max(1, min(127, int(round(v))))


def _names(S, parts):
    if isinstance(parts, str):
        parts = [parts]
    return [p for p in parts if p in S.parts and S.parts[p]['notes']]


def _each(S, parts, fn, a=None, b=None):
    """fn(t, d, x, v, pos_in_bars) -> new note (or None to drop it) for notes starting in bars [a, b)."""
    m = S.meter
    for p in _names(S, parts):
        out = []
        for t, d, x, v in S.parts[p]['notes']:
            pos = (t + 0.02) / m
            if (a is None or pos >= a) and (b is None or pos < b):
                r = fn(t, d, x, v, pos)
                if r is not None:
                    out.append(r)
            else:
                out.append((t, d, x, v))
        S.parts[p]['notes'] = out


def hairpin(S, parts, a, b, v0, v1, power=1.0):
    """Velocity ramp over bars [a, b): +v0 at bar a growing (or falling) to +v1 at bar b."""
    _each(S, parts, lambda t, d, x, v, pos: (t, d, x, clip(v + v0 + (v1 - v0) * ((pos - a) / (b - a)) ** power)), a, b)


def arch(S, parts, a, b, plen=4, depth=8):
    """Every plen-bar phrase in bars [a, b) breathes: starts a little under, grows to about 60 % of the phrase
    and relaxes at its end (the last two beats lose another depth / 2)."""
    m = S.meter

    def fn(t, d, x, v, pos):
        ph = ((pos - a) % plen) / plen
        dv = depth * (math.sin(math.pi * ph ** 1.3) - 0.35)
        tail = (ph - (1 - 2 / (plen * m))) / (2 / (plen * m))
        if tail > 0:
            dv -= depth * 0.5 * tail
        return t, d, x, clip(v + dv)
    _each(S, parts, fn, a, b)


def cap(S, parts, top, a=None, b=None):
    _each(S, parts, lambda t, d, x, v, pos: (t, d, x, min(top, v)), a, b)


def shift(S, parts, dv, a=None, b=None):
    _each(S, parts, lambda t, d, x, v, pos: (t, d, x, clip(v + dv)), a, b)


def squeeze(S, parts, lo, hi, a=None, b=None):
    """Map a part's velocities (its own 5th-95th percentile inside [a, b)) into [lo, hi], keeping the shape.
    Use it to put a part into the recorded layers you want: VSCO section strings have two (< 64 soft bow, round;
    >= 64 hard bow, bright) - a pad belongs in the first."""
    m = S.meter
    for p in _names(S, parts):
        vs = sorted(v for t, d, x, v in S.parts[p]['notes']
                    if (a is None or (t + .02) / m >= a) and (b is None or (t + .02) / m < b))
        if not vs:
            continue
        p5, p95 = vs[int(len(vs) * 0.05)], vs[min(len(vs) - 1, int(len(vs) * 0.95))]
        span = max(1, p95 - p5)
        _each(S, p, lambda t, d, x, v, pos: (t, d, x, clip(lo + (v - p5) / span * (hi - lo))), a, b)


def terrace(S, shifts, parts=None, skip=(), ramp=1.0, scale=None, levels=None):
    """Play the form: shifts = {level: velocity change}, e.g. {0: -16, 1: -6, 2: +4}, applied to every note by the
    level of its bar (S.levels). Where the next section is louder, the last `ramp` bars before it crescendo
    towards its dynamic (ramp = the share of that bar, 0 = no crescendo; use hairpin() for longer builds); where
    it is softer the change is immediate (a band drops on the downbeat).
    scale = {part: factor} plays the form less (drums 0.5: a soft section still needs every beat audible) or
    more for single parts. skip = parts left alone (a clock that never changes, a Boss's call-and-response lanes).
    levels = another per-bar level list than S.levels: pass S.dyn_levels when the chart's levels calm down in the
    last bars but the band's final hits must stay loud (otherwise the ending is played softly).
    Then give the mix less to do: S.dyn = {0: -2, 1: -1, 2: 0} instead of the default -4 / -2 / 0, and read
    check.py's level 0 / 1 / 2 lines again."""
    lv = list(levels if levels is not None else S.levels)
    n = len(lv)
    scale = scale or {}

    def at(pos):
        k = min(n - 1, max(0, int(pos)))
        cur = shifts.get(lv[k], 0)
        if k + 1 < n and shifts.get(lv[k + 1], 0) > cur:
            f = pos - k                                    # 0..1 inside the last bar before a louder section
            r = max(0.0, (f - (1 - ramp)) / ramp) if 0 < ramp <= 1 else 0.0
            return cur + (shifts[lv[k + 1]] - cur) * r ** 1.5
        return cur
    names = [p for p in (parts or list(S.parts)) if p not in skip]
    for p in _names(S, names):
        k = scale.get(p, 1.0)
        _each(S, p, lambda t, d, x, v, pos: (t, d, x, clip(v + k * at(pos)) if isinstance(v, (int, float)) else v))


def strum(S, parts, ms=16, seed=1, min_notes=3, sing=3):
    """Roll chords: notes of one part written on the same beat (min_notes or more) are spread low to high over
    about `ms` per step (each roll a little different), the lowest stays on the beat, the top note gets +sing."""
    rnd = random.Random(seed)
    step0 = ms / 1000 * S.bpm / 60
    for p in _names(S, parts):
        ns = sorted(S.parts[p]['notes'], key=lambda n: n[0])
        out, i = [], 0
        while i < len(ns):
            j = i + 1
            while j < len(ns) and ns[j][0] - ns[i][0] < 0.04:
                j += 1
            grp = ns[i:j]
            if len(grp) >= min_notes:
                grp = sorted(grp, key=lambda n: n[2] if not isinstance(n[2], str) else 0)
                t0 = min(n[0] for n in grp)
                step = step0 * rnd.uniform(0.7, 1.25)
                for k, (t, d, x, v) in enumerate(grp):
                    out.append((t0 + k * step, max(0.05, d - k * step), x, clip(v + (sing if k == len(grp) - 1 else -k % 2))))
            else:
                out += grp
            i = j
        S.parts[p]['notes'] = out


def breathe(S, parts, lift=0.12, longest=6.0, soft_end=5):
    """Blown lines: the last note before a rest ends a little early and softer (the player lifts and breathes),
    and no note is held longer than `longest` beats without at least that lift."""
    for p in _names(S, parts):
        ns = sorted(S.parts[p]['notes'], key=lambda n: n[0])
        starts = [n[0] for n in ns]
        out = []
        for k, (t, d, x, v) in enumerate(ns):
            nxt = next((s for s in starts[k + 1:] if s > t + 0.05), None)
            gap = None if nxt is None else nxt - (t + d)
            if gap is None or gap >= 0.4:                      # phrase end
                d2 = max(0.2, d - lift) if d > 0.6 else d
                out.append((t, min(d2, longest), x, clip(v - soft_end)))
            else:
                out.append((t, min(d, longest), x, v))
        S.parts[p]['notes'] = out


def grace(S, parts, scale, share=0.2, seed=1, min_dur=1.0, length=0.12, a=None, b=None, vel=-14, above=None):
    """Grace notes: before some long notes (>= min_dur beats, `share` of them, never twice in a row) play the
    neighbouring scale tone quickly, starting `length` beats early - the little 'flick' wind and plucked players
    put before a note they want to sing. scale: pitch classes 0-11. above=True / False forces the neighbour's
    side (None: from below most of the time). The main note stays exactly where it was written."""
    rnd = random.Random(seed)
    sc = sorted(set(scale))

    def neighbour(x, up):
        for k in range(1, 4):
            y = x + k if up else x - k
            if y % 12 in sc:
                return y
        return x + (2 if up else -2)
    m = S.meter
    for p in _names(S, parts):
        ns = sorted(S.parts[p]['notes'], key=lambda n: n[0])
        out, last = [], False
        for (t, d, x, v) in ns:
            pos = (t + .02) / m
            inside = (a is None or pos >= a) and (b is None or pos < b)
            if inside and not isinstance(x, str) and d >= min_dur and not last and rnd.random() < share and t >= length:
                up = (rnd.random() < 0.3) if above is None else above
                out.append((t - length, length * 0.9, neighbour(x, up), clip(v + vel)))
                last = True
            else:
                last = False
            out.append((t, d, x, v))
        S.parts[p]['notes'] = out


def trim_overlap(S, parts):
    """A monophonic line: no note rings into the next one's start by more than a slur's worth (after grace())."""
    for p in _names(S, parts):
        ns = sorted(S.parts[p]['notes'], key=lambda n: n[0])
        out = []
        for k, (t, d, x, v) in enumerate(ns):
            if k + 1 < len(ns) and ns[k + 1][0] > t + 0.04:
                d = min(d, ns[k + 1][0] - t + 0.06)
            out.append((t, max(0.05, d), x, v))
        S.parts[p]['notes'] = out


def report(S, parts=None):
    """Velocity range per part after the performance pass (10th / 50th / 90th percentile)."""
    for p in _names(S, parts or list(S.parts)):
        vs = sorted(n[3] for n in S.parts[p]['notes'])
        q = lambda f: vs[min(len(vs) - 1, int(len(vs) * f))]
        print(f'{p:12s} n={len(vs):4d}  vel {vs[0]:3d}-{vs[-1]:3d}   p10 {q(.1):3d}  p50 {q(.5):3d}  p90 {q(.9):3d}')
