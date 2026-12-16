"""Find clicks / pops in rendered stems: isolated spikes in the >7 kHz band that stand far above
their neighbourhood. usage: python3 tools/music/clicks.py tools/music/.cache/stems/<id>"""
import sys, glob, os, numpy as np, scipy.io.wavfile as w
from scipy.signal import butter, sosfilt
from scipy.ndimage import median_filter
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.wav')) + glob.glob(os.path.join(sys.argv[1], '*.flac'))):
    if f.endswith('.flac'):
        import soundfile
        x, sr = soundfile.read(f, dtype='float32', always_2d=True)
    else:
        sr, x = w.read(f)
    m = x.mean(1)
    h = np.abs(sosfilt(butter(4, 7000, 'high', fs=sr, output='sos'), m))
    blk = 64; k = len(h) // blk
    e = h[:k * blk].reshape(k, blk).max(1)
    # a click jumps far above what came before AND falls back right away; an instrument attack stays up
    med = lambda a, n: median_filter(a, size=n) + 1e-6
    before = np.roll(med(e, 101), 52)       # ~70 ms window ending just before i
    after = np.roll(med(e, 31), -18)        # ~3-45 ms after i
    hits = np.where((e > 12 * before) & (e > 8 * after) & (e > np.abs(m).max() * 0.02))[0]
    print(f'{os.path.basename(f):14s} spikes {len(hits):4d}', ' '.join(f'{i*blk/sr:.2f}s' for i in hits[:8]))
