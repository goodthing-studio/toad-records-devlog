"""Self-check a rendered song: loudness / peaks, per-section level contrast, beat alignment,
downbeat strength, and the game's own beat tracker as a second opinion. Also writes a
spectrogram + waveform PNG (ffmpeg) next to the stems.

usage: python3 check.py <path>/<id>.mp3   (the <id>.json grid render.py wrote must sit next to it)
"""
import sys, os, json, subprocess, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E

mp3 = sys.argv[1]
sid = os.path.splitext(os.path.basename(mp3))[0]
g = json.load(open(os.path.splitext(mp3)[0] + '.json'))
meter = g.get('meter', 4)
SR = 22050
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ar', str(SR), '-f', 'f32le', '-'],
                     capture_output=True, check=True).stdout
st = np.frombuffer(raw, np.float32).reshape(-1, 2)
x = st.mean(1)   # ffmpeg's own -ac 1 sums without halving
I, tp, lra = E.lufs(mp3)
print(f'{sid}: {len(x)/SR:.1f}s  {I} LUFS  true peak {tp} dBFS  LRA {lra}  bpm {g["bpm"]}  meter {meter}  bars {len(g["bars"])-1}')
clip = int((np.abs(st) > 0.999).sum())
print('samples at full scale:', clip)

# per-bar RMS by level
db = []
for k in range(len(g['downbeats']) - 1):
    a, b = int(g['downbeats'][k] * SR), int(g['downbeats'][k + 1] * SR)
    db.append(20 * np.log10(np.sqrt((x[a:b] ** 2).mean()) + 1e-9))
lv = [b['level'] for b in g['bars']][:len(db)]
for L in (0, 1, 2):
    v = [d for d, l in zip(db, lv) if l == L]
    if v:
        print(f'  level {L}: {len(v):3d} bars, RMS {np.mean(v):6.1f} dB (min {min(v):.1f}, max {max(v):.1f})')
print('  bar RMS:', ' '.join(f'{d:.0f}' for d in db))

# onset envelope (spectral flux)
hop = 256
win = np.hanning(1024)
frames = np.lib.stride_tricks.sliding_window_view(np.pad(x, (512, 512)), 1024)[::hop] * win
S = np.log1p(30 * np.abs(np.fft.rfft(frames, axis=1)))
flux = np.maximum(0, np.diff(S, axis=0)).sum(1)
flux = np.concatenate([[0], flux])
fr = lambda t: int(round(t * SR / hop))
ft = hop / SR
beats = np.array(g['beats'])
beats = beats[beats < len(x) / SR - 1]
best = max(range(-12, 13), key=lambda lag: sum(flux[fr(t) + lag] for t in beats if 0 <= fr(t) + lag < len(flux)))
on = np.mean([flux[max(0, fr(t) - 1):fr(t) + 3].max() for t in beats])
off = np.mean([flux[max(0, fr(t + 30 / g['bpm']) - 1):fr(t + 30 / g['bpm']) + 3].max() for t in beats])
db_ = np.array(g['downbeats'][:-1])
dn = np.mean([flux[max(0, fr(t) - 1):fr(t) + 3].max() for t in db_])
print(f'  onset peak lag vs grid: {best * ft * 1000:+.0f} ms   flux on-beat/off-beat {on / off:.2f}   downbeat/beat {dn / on:.2f}')

# the game's analyzer, blind (no bpm hint), as a second opinion
tmp = os.path.join(E.CACHE, sid + '.auto.json')
args = ['node', os.path.join(HERE, 'grid.js'), mp3, tmp] + (['--meter', str(meter)] if meter != 4 else [])
out = subprocess.run(args, capture_output=True, text=True).stdout.strip()
a = json.load(open(tmp))
ab = np.array(a['beats'])
err = [np.min(np.abs(ab - t)) for t in beats]
print(f'  grid.js blind: {out.split(" →")[0]}   median |beat - mine| {np.median(err) * 1000:.0f} ms')
dd = np.array(a['downbeats'])
derr = [np.min(np.abs(dd - t)) for t in db_]
print(f'  grid.js downbeats within 60 ms of mine: {np.mean(np.array(derr) < 0.06) * 100:.0f}%')

png = os.path.join(E.CACHE, sid + '.png')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp3, '-filter_complex',
                '[0:a]aformat=channel_layouts=mono,showspectrumpic=s=1600x360:legend=0:scale=log:fscale=log[s];'
                '[0:a]aformat=channel_layouts=mono,showwavespic=s=1600x160:colors=0x88aaff[w];[s][w]vstack',
                '-frames:v', '1', png], check=True)
print('  picture:', png)
