"""Humanising pen: turns written notes into something closer to a player.

Velocity (= loudness and, for layered samples, tone) is the sum of
  * the written velocity,
  * metric weight: beat 1 leans in, the other beats sit back, off-beats are lighter,
  * a phrase arch over 4 bars (grow into bar 3, relax at the end),
  * melodic contour: higher notes in a line get a little more,
  * a slow random drift per part (players don't hold one level) + a small per-note scatter.
Timing: rhythm parts stay within a few ms of the grid (the beat must not wobble); bowed and blown
lines lean a little late and loose, and legato lines overlap slightly. Tempo never changes.
"""
import random
import numpy as np
from engine import seq, midi, Sampler, Kit, GM

# feel: (timing scatter s, average lag s, legato overlap beats, duration scatter, drift sd)
FEELS = {
    'tight': (0.002, 0.000, 0.0, 0.00, 1.5),   # drums, timpani
    'pluck': (0.004, 0.000, 0.0, 0.10, 2.0),   # pizzicato, harp, koto, shamisen riffs, music box
    'lead':  (0.009, 0.006, 0.06, 0.05, 2.5),  # blown / sung lines (GM winds, choir)
    'bow':   (0.010, 0.014, 0.10, 0.04, 2.5),  # bowed strings, organ
}


class Pen:
    def __init__(self, song, seed=1, phrase=4):
        self.S = song
        self.r = random.Random(seed)
        self.phrase = phrase
        self.drift = {}
        self.feel = {}

    def feel_of(self, part):
        if part in self.feel:
            return self.feel[part]
        inst = self.S.parts[part]['inst']
        if isinstance(inst, Kit) or any(k in part for k in ('taiko', 'timp', 'drum', 'perc')):
            f = 'tight'
        elif isinstance(inst, Sampler):
            f = 'bow' if inst.kind == 'sustain' else 'pluck'
        elif isinstance(inst, GM):
            f = 'lead' if getattr(inst, 'swell', False) else 'pluck'
        else:
            f = 'pluck'
        self.feel[part] = f
        return f

    def hum(self, v, k=5):
        return max(1, min(127, v + self.r.randint(-k, k)))

    def _drift(self, part, sd):
        d = self.drift.get(part, 0.0) * 0.85 + self.r.gauss(0, sd)
        d = max(-9, min(9, d))
        self.drift[part] = d
        return d

    def _shape(self, part, bar, beat, v, pitch=None, mid=None, metric=True):
        m = self.S.meter
        f = FEELS[self.feel_of(part)]
        pos = beat % 1
        b = int(beat) % m
        acc = 0
        if metric:
            if pos > 0.01:
                acc = -6
            elif b == 0:
                acc = 5
            elif m == 4 and b == 2:
                acc = 1
            elif m == 5 and b == 3:
                acc = 2          # 3+2: the second group starts on beat 4
            else:
                acc = -3
        ph = ((bar + beat / m) % self.phrase) / self.phrase
        arch = 4.5 * np.sin(np.pi * ph ** 1.36) - 1.5      # peaks around 60% of the phrase
        cont = 0 if pitch is None or mid is None else max(-5, min(5, (pitch - mid) * 0.5))
        return int(round(v + acc + arch * 0.8 + cont + self._drift(part, f[4]) + self.r.gauss(0, 3)))

    def add(self, part, text, bar, beat=0.0, vel=90, octave=0, jitter=None, metric=True):
        notes, _ = seq(text, vel=vel, oct_shift=octave)
        if not notes:
            return
        jit, lag, leg, dsc, _ = FEELS[self.feel_of(part)]
        if jitter is not None:
            jit = jitter * self.S.spb
        spb = self.S.spb
        mid = float(np.median([p for _, _, p, _ in notes]))
        starts = sorted({t for t, _, _, _ in notes})
        out = []
        for t, d, p, v in notes:
            ab = beat + t                      # beat position from the bar start
            vv = self._shape(part, bar + int(ab // self.S.meter), ab % self.S.meter, v, p, mid, metric)
            dt = (self.r.gauss(lag, jit)) / spb
            nxt = [s for s in starts if s > t + 1e-6]
            dd = d * (1 - abs(self.r.gauss(0, dsc)))
            if leg and nxt and abs(nxt[0] - (t + d)) < 1e-6:
                dd = d + leg                   # slur into the next note
            out.append((t + dt, max(0.05, dd), p, max(1, min(127, vv))))
        self.S.add(part, out, bar, beat)

    def raw(self, part, notes, bar, beat=0.0, metric=False):
        """Explicit (beat, dur, pitch, vel) notes: keep the written accents, add drift + scatter only
        (and a few ms of timing for non-drum parts)."""
        jit = FEELS[self.feel_of(part)][0]
        out = []
        for t, d, p, v in notes:
            ab = beat + t
            vv = v if not isinstance(v, int) else self._shape(part, bar + int(ab // self.S.meter), ab % self.S.meter, v,
                                                               metric=metric) if metric else \
                max(1, min(127, int(round(v + self._drift(part, 1.5) + self.r.gauss(0, 3)))))
            out.append((t + self.r.gauss(0, jit) / self.S.spb, d, p, max(1, min(127, vv))))
        self.S.add(part, out, bar, beat)

    @staticmethod
    def n(name, o=0):
        return midi(name) + 12 * o
