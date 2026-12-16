"""Room reverbs from impulse responses (libs/voxengo-imreverbs, see libs/LIBRARY.md).

A song uses one with  `IR = rooms.ir('Musikvereinsaal')`  (render.py passes a module-level IR to engine.render),
or blends two:  `IR = rooms.blend(rooms.ir('Nice Drum Room'), rooms.ir('St Nicolaes Church'), 0.6)`.
The result is scaled like engine.hall_ir (unit energy), so a part's `verb=` send means the same as before.

    python3 rooms.py            lists every room with its measured RT60 (Schroeder) and early-reflection share

Which room for what (Cat Tower 404, 2026-11-08):
  wooden / indoor dojo, small band   'Nice Drum Room', 'Small Drum Room', 'Masonic Lodge'
  concert / orchestral               'Musikvereinsaal', 'Scala Milan Opera Hall'
  fairy-tale parlour, music box      'French 18th Century Salon'
  church, organ, cold and big        'St Nicolaes Church', 'Derlon Sanctuary'
  tomb, cave, deep sea               'Small Prehistoric Cave', 'Bottle Hall', 'Large Bottle Hall'
"""
import os
import glob
from functools import lru_cache
import numpy as np
from scipy.signal import resample_poly, butter, sosfilt
import engine as E

DIR = os.path.join(E.LIBS, 'voxengo-imreverbs')


@lru_cache(maxsize=64)
def _load(name):
    sr, x = E._read(os.path.join(DIR, name + '.wav'))
    if sr != E.SR:
        x = resample_poly(x, E.SR, sr, axis=0).astype(np.float32)
    return x


def ir(name, predelay=0.0, length=None, damp_hz=None):
    """Stereo IR at engine.SR, unit energy. predelay in s; length trims (with a fade) in s;
    damp_hz low-passes the tail (a darker room)."""
    x = _load(name).copy()
    # the files start with a little silence: drop it so predelay means what it says
    a = np.abs(x).max(1)
    on = int(np.argmax(a > a.max() * 0.01))
    x = x[max(0, on - 16):]
    if length:
        n = min(len(x), int(length * E.SR))
        x = x[:n]
        f = min(n, int(0.3 * E.SR))
        x[-f:] *= np.linspace(1, 0, f)[:, None] ** 2
    if damp_hz:
        x = sosfilt(butter(2, damp_hz, 'low', fs=E.SR, output='sos'), x, axis=0).astype(np.float32)
    if predelay:
        x = np.concatenate([np.zeros((int(predelay * E.SR), 2), np.float32), x])
    return (x / np.sqrt((x ** 2).sum() / 2)).astype(np.float32)


def blend(a, b, mix=0.5):
    n = max(len(a), len(b))
    pa = np.zeros((n, 2), np.float32)
    pb = np.zeros((n, 2), np.float32)
    pa[:len(a)] = a
    pb[:len(b)] = b
    y = np.sqrt(1 - mix) * pa + np.sqrt(mix) * pb
    return (y / np.sqrt((y ** 2).sum() / 2)).astype(np.float32)


def rt60(x):
    e = (x ** 2).sum(1)[::-1].cumsum()[::-1]
    db = 10 * np.log10(e / e[0] + 1e-12)
    i5, i25 = np.argmax(db < -5), np.argmax(db < -25)
    return 3 * (i25 - i5) / E.SR if i25 > i5 else float('nan')


if __name__ == '__main__':
    for p in sorted(glob.glob(os.path.join(DIR, '*.wav'))):
        name = os.path.basename(p)[:-4]
        x = ir(name)
        early = (x[:int(0.08 * E.SR)] ** 2).sum() / (x ** 2).sum()
        print(f'{name:32s} RT60 {rt60(x):5.2f} s   length {len(x) / E.SR:5.2f} s   first 80 ms {early * 100:4.0f}% of energy')
