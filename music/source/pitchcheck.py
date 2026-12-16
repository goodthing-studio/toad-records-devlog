"""Check a sample library's note naming against the actual pitch (libraries disagree on which octave C4 is).

usage: python3 pitchcheck.py <folder under libs/> [regex with a (?P<note>..) group] [max files]
       python3 pitchcheck.py <file.sfz under libs/> [max zones]      (checks each zone's pitch_keycenter)
   e.g. python3 pitchcheck.py "VSCO-2-CE/Brass/Trumpet" "_(?P<note>[A-G]#?\\d)_"
Prints, per file, the note in the name, the pitch heard, and the offset in semitones; then the typical offset.
A typical offset of +12 means the files are named an octave low: use note_regions(..., transpose=12).
"""
import glob
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E  # noqa: E402


def f0(x, sr):
    """Fundamental via a (log) harmonic product spectrum over 0.05-0.5 s after the attack (25-4500 Hz).
    If the chosen bin is nearly empty while a strong peak exists (bells, glock), take the strongest peak.
    Calibrated 2026-11-07: VSCO glock / violin sus / cello pizz +12, VSCO harp 0 (as instruments.py has them)."""
    m = x.mean(1)
    seg = m[int(0.05 * sr):int(0.5 * sr)]
    if len(seg) < 4096:
        seg = m[:int(0.5 * sr)]
    if len(seg) < 1024:
        return None
    seg = (seg - seg.mean()) * np.hanning(len(seg))
    n = 1 << 17
    mag = np.abs(np.fft.rfft(seg, n))
    mag /= mag.max() + 1e-12
    fr = np.fft.rfftfreq(n, 1 / sr)
    lo, hi = np.searchsorted(fr, 25), np.searchsorted(fr, 4500)
    lg = np.log(mag + 1e-4)
    H = 4
    score = np.zeros(hi - lo)
    for h in range(1, H + 1):
        idx = np.arange(lo, hi) * h
        ok = idx < len(lg)
        score[ok] += lg[idx[ok]] * (1.0 if h == 1 else 0.7)
    k = lo + int(np.argmax(score))
    # the fundamental bin itself must carry real energy (avoids sub-harmonic picks on bells / glock)
    peak = lo + int(np.argmax(mag[lo:hi]))
    if mag[k] < 0.05 and mag[peak] > 0.3:
        k = peak
    return float(fr[k])


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    if folder.endswith('.sfz'):
        import sfz
        zs = sfz.regions(folder)
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 12
        offs = []
        for z in zs[::max(1, len(zs) // limit)][:limit]:
            sr, x = E._read(z.path)
            hz = f0(x, sr)
            if not hz:
                continue
            heard = 69 + 12 * np.log2(hz / 440)
            off = heard - z.root - z.tune
            offs.append(off)
            print(f'{os.path.basename(z.path)[:40]:40s} root {z.root:3d} vel {z.lovel:3d}-{z.hivel:<3d} heard {hz:7.1f} Hz = {heard:6.1f}  offset {off:+6.1f}')
        med = float(np.median(offs))
        print(f'\ntypical offset {med:+.1f} semitones' + ('  (SFZ mapping is right)' if abs(med) < 0.6 else '  <- check'))
        return
    rx = re.compile(sys.argv[2] if len(sys.argv) > 2 else r'(?P<note>[A-G]#?b?-?\d)')
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    files = sorted(f for ext in ('wav', 'flac', 'aif', 'aiff')
                   for f in glob.glob(os.path.join(E.LIBS, folder, '**', '*.' + ext), recursive=True))
    named = []
    for f in files:
        m = rx.search(os.path.basename(f))
        if m:
            named.append((f, m.group('note')))
    if not named:
        sys.exit(f'no files matching {rx.pattern} under {folder}')
    step = max(1, len(named) // limit)
    offs = []
    for f, note in named[::step][:limit]:
        sr, x = E._read(f)
        hz = f0(x, sr)
        if not hz:
            continue
        heard = 69 + 12 * np.log2(hz / 440)
        want = E.midi(note.replace('b', 'b') if not re.match(r'[A-G]b', note) else note)
        off = heard - want
        offs.append(off)
        print(f'{os.path.basename(f)[:48]:48s} name {note:4s} ({want:3d})  heard {hz:7.1f} Hz = {heard:6.1f}  offset {off:+6.1f}')
    if offs:
        med = float(np.median(offs))
        print(f'\ntypical offset {med:+.1f} semitones -> transpose={int(round(med / 12) * 12)}'
              + ('' if abs(med - round(med / 12) * 12) < 0.6 else '   (not a whole octave: check tuning / the regex)'))


if __name__ == '__main__':
    main()
