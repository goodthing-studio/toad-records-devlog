"""Tonal balance: share of energy per band (dB rel. total), centroid, crest. Usage: tone.py file..."""
import sys, subprocess, numpy as np
BANDS = [(20, 250), (250, 1000), (1000, 2500), (2500, 5000), (5000, 10000), (10000, 20000)]
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
print(f"{'file':28s} " + ' '.join(f"{a//1000 if a>=1000 else a:>5}-{b//1000 if b>=1000 else b}{'k' if b>=1000 else ''}" for a, b in BANDS) + '  centroid  harsh(2.5-5k vs 250-1k)')
for f in sys.argv[1:]:
    x = load(f); n = 8192; w = np.hanning(n)
    segs = [x[i:i+n]*w for i in range(0, len(x)-n, n)]
    P = np.mean([np.abs(np.fft.rfft(s))**2 for s in segs], 0); fr = np.fft.rfftfreq(n, 1/44100)
    tot = P.sum(); e = [P[(fr>=a)&(fr<b)].sum() for a, b in BANDS]
    cen = (P*fr).sum()/tot
    print(f"{f.split('/')[-1][:28]:28s} " + ' '.join(f"{10*np.log10(v/tot):7.1f}" for v in e) + f"  {cen:7.0f}   {10*np.log10(e[3]/e[1]):6.1f} dB")
