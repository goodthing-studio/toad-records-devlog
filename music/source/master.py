"""Mastering stage: what makes a mix sound 'finished' rather than 'rendered'.

Used through engine.render(master=...), e.g. in a song module:
    import master
    RENDER = {'master': master.chain(glue=2.0, tape=0.35, warmth=1.0, air=0.5, width=1.1)}

chain() returns a function mix -> mix, applied after the reverb and before the loudness / limiter stage:
  glue    bus compression ratio (1 = off). Slow-ish attack keeps drum hits, ~1.5-3 dB of gain reduction
          makes the instruments sit together ("one band in one room").
  tape    0..1 amount of parallel tape-style saturation (2x oversampled tanh): rounder peaks, warmer low-mids,
          soft added harmonics. 0.2-0.4 is subtle; above 0.6 it is an effect.
  warmth  dB of low-shelf at 180 Hz (body)          air  dB of high-shelf at 10 kHz (sheen; use small values)
  width   stereo width of everything above 250 Hz (1 = unchanged); the bass stays centred.
  match   path to a reference mp3/wav: matchering matches our spectrum and dynamics to it (strong; try it per song
          and compare with compare.py - it can undo de-harshing if the reference is brighter).
Needs pedalboard (pip, Spotify, GPL-3 tool - the songs we make are not affected by its license).
"""
import os
import sys
import tempfile
import numpy as np
from scipy.signal import resample_poly, butter, sosfilt
import engine as E


def _rms_db(x):
    w = int(0.4 * E.SR)
    m = (x ** 2).mean(1)
    k = len(m) // w
    r = np.sqrt(m[:k * w].reshape(k, w).mean(1))
    r = r[r > r.max() * 0.05]
    return 20 * np.log10(np.percentile(r, 75) + 1e-12)


def _shelf(x, hz, db, kind):
    if not db:
        return x
    sos = butter(1, hz, 'low' if kind == 'low' else 'high', fs=E.SR, output='sos')
    part = sosfilt(sos, x, axis=0)
    return (x + (10 ** (db / 20) - 1) * part).astype(np.float32)


def _tape(x, amount):
    if amount <= 0:
        return x
    up = resample_poly(x, 2, 1, axis=0)
    k = 1.0 + 2.5 * amount
    sat = np.tanh(k * up) / np.tanh(k)
    # tape rounds the very top a little and adds body: tilt the saturated copy only
    sat = _shelf(sat.astype(np.float32), 120, 1.0, 'low')
    sat = sosfilt(butter(1, 14000, 'low', fs=2 * E.SR, output='sos'), sat, axis=0)
    y = resample_poly(sat, 1, 2, axis=0)[:len(x)].astype(np.float32)
    return ((1 - 0.6 * amount) * x + 0.6 * amount * y).astype(np.float32)


def _width(x, w):
    if w == 1.0:
        return x
    m = (x[:, 0] + x[:, 1]) / 2
    s = (x[:, 0] - x[:, 1]) / 2
    s_hi = sosfilt(butter(2, 250, 'high', fs=E.SR, output='sos'), s)
    s = s + (w - 1) * s_hi
    return np.stack([m + s, m - s], 1).astype(np.float32)


def _glue(x, ratio):
    if ratio <= 1:
        return x
    from pedalboard import Pedalboard, Compressor
    board = Pedalboard([Compressor(threshold_db=-20.0, ratio=ratio, attack_ms=30.0, release_ms=220.0)])
    return board(x.T.copy(), E.SR).T.astype(np.float32)


def _match(x, ref):
    """matchering against a reference file. Its resampy import needs numba (won't build here); our audio is
    always 44.1 kHz, so a scipy stand-in is enough."""
    shim = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vendor', 'shims')
    if shim not in sys.path:
        sys.path.insert(0, shim)
    import matchering as mg
    import soundfile as sf
    d = tempfile.mkdtemp(dir=E.CACHE)
    src, out = os.path.join(d, 'target.wav'), os.path.join(d, 'out.wav')
    sf.write(src, x, E.SR, subtype='FLOAT')
    mg.log(lambda *a: None)
    mg.process(target=src, reference=os.path.expanduser(ref), results=[mg.pcm24(out)])
    y, _ = sf.read(out, dtype='float32')
    return y[:len(x)]


def chain(glue=2.0, tape=0.3, warmth=0.8, air=0.0, width=1.08, match=None, mid=0.0):
    """mid: broad cut (dB) around 1 kHz, Q 0.6. A full band (bass, horns, keys, guitar all at once) piles up
    0.5-2 kHz; -3 takes compare.py's mid from about -9.5 to -11.5 (2026-11-08, toy-town songs)."""
    def run(mix):
        x = mix * 10 ** ((-20 - _rms_db(mix)) / 20)      # a known level so thresholds mean the same for every song
        x = _glue(x, glue)
        x = _tape(x, tape)
        x = _shelf(x, 180, warmth, 'low')
        x = _shelf(x, 10000, air, 'high')
        if mid:
            x = E.peaking(x, 1000, mid, 0.6)
        x = _width(x, width)
        if match:
            x = _match(x, match)
        return x.astype(np.float32)
    return run
