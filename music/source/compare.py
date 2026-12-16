"""Compare songs on brightness/harshness and pulse strength, against the licensed tracks already in a game.
usage: python3 compare.py <mp3 files or folders...>
Pulse columns need the <id>.json beat grid next to the mp3 (our renders have it; licensed tracks may not -> shown as -).

  pres   2-5 kHz against the 150 Hz-2 kHz body (harsh edge). NOTE: more midrange LOWERS pres - a boxy, over-full mix
         can look 'soft' here. Read it together with mid.
  air    6-11 kHz against the body
  mid    0.5-2 kHz share of ALL energy (dB). Cat Tower 404 v2 sat at -7 to -9 and sounded "over-exposed, in your
         face"; the game's licensed funk songs are at -9 to -19, most -11.5 to -16 (2026-11-08)
  plr    peak to loudness (dB): how much the peaks stand above the average; low = squashed. References 11.5-20
  harsh  how spiky 2-5 kHz is over time;  pulse  on-beat vs off-beat onsets;  one  downbeats vs other beats"""
import sys, os, json, glob, subprocess
import numpy as np
SR = 22050
files = []
for a in sys.argv[1:]:
    files += sorted(glob.glob(os.path.join(a, '*.mp3'))) if os.path.isdir(a) else [a]
if not files:
    sys.exit(__doc__)
print(f'{"song":26s} {"pres":>6s} {"air":>6s} {"mid":>6s} {"plr":>5s} {"harsh":>6s} {"pulse":>6s} {"one":>5s}')
for path in files:
    sid = os.path.basename(path)[:-4]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).mean(1)
    gp = path[:-4] + '.json'
    g = json.load(open(gp)) if os.path.exists(gp) else None
    g = g if isinstance(g, dict) and 'beats' in g else None   # a game's own prep json is not our grid
    n = 2048; hop = 1024
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * np.hanning(n)
    P = np.abs(np.fft.rfft(fr, axis=1)) ** 2
    f = np.fft.rfftfreq(n, 1 / SR)
    band = lambda a, b: P[:, (f >= a) & (f < b)].sum(1)
    body = band(150, 2000) + 1e-9
    loud = body > np.percentile(body, 30)
    pres = 10 * np.log10(band(2000, 5000)[loud].sum() / body[loud].sum())
    air = 10 * np.log10(band(6000, 11000)[loud].sum() / body[loud].sum())
    # harshness: how spiky the 2-5 kHz band is over time (95th pct vs median, dB)
    pr = band(2000, 5000)[loud] / body[loud]
    harsh = 10 * np.log10(np.percentile(pr, 95) / np.median(pr))
    mid = 10 * np.log10(band(500, 2000).sum() / P.sum())
    w4 = int(0.4 * SR); k4 = len(x) // w4
    r4 = np.sqrt((x[:k4 * w4].reshape(k4, w4) ** 2).mean(1))
    plr = 20 * np.log10(np.abs(x).max() / (np.percentile(r4[r4 > r4.max() * 0.05], 75) + 1e-9))
    if g is None:
        print(f'{sid:26s} {pres:6.1f} {air:6.1f} {mid:6.1f} {plr:5.1f} {harsh:6.1f} {"-":>6s} {"-":>5s}')
        continue
    # pulse: onset flux on beats vs between beats; 'one': downbeats vs other beats
    h2 = 256; w = np.hanning(1024)
    F = np.lib.stride_tricks.sliding_window_view(np.pad(x, (512, 512)), 1024)[::h2] * w
    S = np.log1p(30 * np.abs(np.fft.rfft(F, axis=1)))
    flux = np.concatenate([[0], np.maximum(0, np.diff(S, axis=0)).sum(1)])
    k = lambda t: flux[max(0, int(t * SR / h2) - 1): int(t * SR / h2) + 3].max()
    beats = [t for t in g['beats'] if t < len(x) / SR - 1]
    sp = 60 / g['bpm']
    on = np.mean([k(t) for t in beats]); off = np.mean([k(t + sp / 2) for t in beats])
    dn = np.mean([k(t) for t in g['downbeats'][:-1] if t < len(x) / SR - 1])
    print(f'{sid:26s} {pres:6.1f} {air:6.1f} {mid:6.1f} {plr:5.1f} {harsh:6.1f} {on / off:6.2f} {dn / on:5.2f}')
