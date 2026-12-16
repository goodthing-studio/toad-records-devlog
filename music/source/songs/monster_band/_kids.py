"""Shared bits for Monster Band's warm-up / toy-town candidates: chord tables, a melody helper, an ending.
Every song keeps the beat obvious (the game puts notes on beats): kick on 1 & 3, snare or claps on 2 & 4."""
from engine import seq, midi

NOTE = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8,
        'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}


def chord(name):
    """'F', 'Dm', 'Bb', 'F#m', 'G7', 'Am7' -> (root pitch class, intervals)."""
    r = name[:2] if len(name) > 1 and name[1] in '#b' else name[:1]
    q = name[len(r):]
    iv = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'm7': (0, 3, 7, 10), 'maj7': (0, 4, 7, 11),
          '6': (0, 4, 7, 9), 'sus4': (0, 5, 7)}[q]
    return NOTE[r], iv


def bass_root(name, octave=2):
    pc, _ = chord(name)
    p = 12 * (octave + 1) + pc
    return p - 12 if p > midi('E2') + 2 else p          # keep roots between C2-ish and E2


def voicing(name, low='E3', high='D5'):
    """Close voicing of the chord between low and high, three or four notes."""
    pc, iv = chord(name)
    lo, hi = midi(low), midi(high)
    out = []
    p = lo
    while p <= hi and len(out) < len(iv):
        if (p - pc) % 12 in iv and all((p - q) % 12 != 0 for q in out):
            out.append(p)
        p += 1
    return out


def mel(S, part, text, bar, vel=82, shift=0, beats=4):
    notes, ln = seq(text, vel=vel)
    assert abs(ln - beats) < 1e-6, (text, ln)
    S.add(part, [(t, d, p + shift, v) for t, d, p, v in notes], bar=bar)
    return notes
