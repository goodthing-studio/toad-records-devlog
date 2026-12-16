"""Tiny offline "DAW" for our games (music-studio; started in Cat-Tower-404 (an earlier game of mine), merged with monster-band's additions 2026-11-07).

A song script builds note lists per part (in beats), names an instrument for each
part, and calls `render(song)`. Two kinds of instrument:

  * Sampler  - real recordings (VSCO-2 CE / VCSL, CC0) mapped by file name,
               pitch-shifted to the nearest recorded note, round-robin, velocity layers.
  * GM       - a preset of GeneralUser GS (sf2) rendered by fluidsynth
               (taiko, shamisen, shakuhachi, koto, music box, celesta...).

Every part becomes a stereo stem; stems are level-matched, panned, sent to a
convolution reverb (synthetic hall IR), summed, gain-staged to -14 LUFS with a
peak limiter, and written as mp3 + the beat-grid json the game reads (exact
beat times, since we know them; same format as demo/tools/grid.js).
"""
import json, os, re, subprocess, glob, tempfile, struct, hashlib, shutil
from functools import lru_cache
import numpy as np
import scipy.io.wavfile as wavfile
from scipy.signal import fftconvolve, butter, sosfilt

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
LIBS = os.environ.get('MUSIC_STUDIO_LIBS', os.path.join(HERE, 'libs'))
SF2 = os.path.join(LIBS, 'GeneralUser-GS.sf2')
CACHE = os.path.join(HERE, '.cache')
os.makedirs(CACHE, exist_ok=True)

NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def midi(name):
    """'C4' -> 60, 'F#3' -> 54, 'Bb2' -> 46. Ints pass through."""
    if isinstance(name, (int, np.integer)):
        return int(name)
    m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', name)
    if not m:
        raise ValueError(name)
    n = NOTE[m[1]] + {'#': 1, 'b': -1, '': 0}[m[2]]
    return n + 12 * (int(m[3]) + 1)


def seq(text, start=0.0, vel=90, oct_shift=0):
    """Mini notation: 'D5:1 Eb5:.5 -:.5 [D4,A4]:2'  ->  [(beat, dur, pitch, vel)].
    '-' is a rest, [..] a chord, '!' after the duration accents (+18 vel), '?' softens (-20)."""
    out, t = [], start
    for tok in text.split():
        p, d = tok.rsplit(':', 1)
        v = vel
        while d and d[-1] in '!?':
            v += 18 if d[-1] == '!' else -20
            d = d[:-1]
        d = float(d)
        if p != '-':
            ps = p[1:-1].split(',') if p.startswith('[') else [p]
            for q in ps:
                out.append((t, d, midi(q) + 12 * oct_shift, max(1, min(127, v))))
        t += d
    return out, t


# ----------------------------------------------------------------------------- samples

def _read(path):
    if not path.lower().endswith('.wav'):
        # FLAC / AIFF / OGG (Karoryfer, Virtuosity, FreePats ship FLAC): soundfile = libsndfile
        # (pip3 install --user soundfile); 24-bit WAVs scipy can't read go this way too
        import soundfile
        x, sr = soundfile.read(path, dtype='float32', always_2d=True)
    else:
        try:
            sr, x = wavfile.read(path)
        except ValueError:
            import soundfile
            x, sr = soundfile.read(path, dtype='float32', always_2d=True)
    if x.dtype == np.int16:
        x = x.astype(np.float32) / 32768
    elif x.dtype == np.int32:
        x = x.astype(np.float32) / 2147483648
    elif x.dtype == np.uint8:
        x = (x.astype(np.float32) - 128) / 128
    else:
        x = x.astype(np.float32)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    elif x.shape[1] == 1:
        x = np.repeat(x, 2, 1)
    x = x[:, :2]
    # trim leading silence (keep 1.5 ms before onset) so notes land on the beat
    a = np.abs(x).max(1)
    pk = a.max() + 1e-9
    on = int(np.argmax(a > pk * 0.02))
    on = max(0, on - int(sr * 0.0015))
    return sr, x[on:]


USED = set()   # every sample file loaded since the last clear (render.py checks it against credits.py)


@lru_cache(maxsize=4096)
def _load(path):
    return _read(path)


def load(path):
    USED.add(path)
    return _load(path)


load.cache_clear = _load.cache_clear


class Region:
    def __init__(self, path, root, layer=0, rr=0):
        self.path, self.root, self.layer, self.rr = path, root, layer, rr


class Sampler:
    """kind: 'oneshot' (rings out, optional damping at note end) or 'sustain' (held, looped, released)."""

    def __init__(self, regions, kind='oneshot', release=0.25, attack=0.0, ring=6.0,
                 vel_curve=1.6, tune=0, max_shift=7, damp=None, layers=None, vibrato=None, scoop=None):
        """vibrato=(cents, hz, delay s): a player's delayed vibrato on held notes of a 'sustain' instrument recorded
        without one (VSCO flute susNV standing in for a shakuhachi / ney): it starts after the delay, blooms over
        ~0.35 s, is deeper on long notes, and every note gets its own depth, rate and phase; the level breathes
        with it a little. Notes shorter than ~0.45 s stay straight.
        scoop=(cents, share): that share of the notes (the longer ones first) start below pitch and slide up in
        ~70 ms, like a breath attack on a bamboo flute. Both are off by default (2026-11-09)."""
        self.regions = regions
        self.kind, self.release, self.attack, self.ring = kind, release, attack, ring
        self.vel_curve, self.tune, self.max_shift, self.damp = vel_curve, tune, max_shift, damp
        self.nlayers = layers or (max(r.layer for r in regions) + 1)
        self.vibrato, self.scoop = vibrato, scoop
        self._rr = {}

    def pick(self, note, vel):
        layer = min(self.nlayers - 1, int(vel / 128 * self.nlayers))
        roots = sorted({r.root for r in self.regions}, key=lambda r: (abs(r - note), r < note))
        root = roots[0]
        cands = [r for r in self.regions if r.root == root]
        layers = sorted({r.layer for r in cands}, key=lambda l: abs(l - layer))
        cands = [r for r in cands if r.layer == layers[0]]
        k = (root, layers[0])
        i = self._rr.get(k, 0)
        self._rr[k] = i + 1
        return cands[i % len(cands)]

    def gain_of(self, reg, vel):
        """Linear gain of one note: the velocity curve, times the region's own volume (SFZ volume=) when it has one.
        amp_veltrack (0-1 on the region) blends the velocity curve with a flat 1.0: a library whose layers already
        carry the loudness says 0 there, and velocity then only picks the recording."""
        vt = getattr(reg, 'veltrack', 1.0)
        return ((1 - vt) + vt * (vel / 127) ** self.vel_curve) * getattr(reg, 'gain', 1.0)

    def render(self, notes, total, cuts=None):
        """notes: (t s, dur s, note, vel[, extra gain]). cuts: optional list (one per note) of times in seconds at
        which that note is choked (a hi-hat foot closing an open hat): it fades out over 40 ms from there."""
        out = np.zeros((total, 2), np.float32)
        rng = np.random.default_rng(len(notes))
        vrng = np.random.default_rng(len(notes) + 7919)   # its own stream: turning vibrato on changes nothing else
        for i, nt in enumerate(notes):
            t, dur, note, vel = nt[:4]
            extra = nt[4] if len(nt) > 4 else 1.0
            reg = self.pick(note, vel)
            sr, x = load(reg.path)
            cents = rng.normal(0, 2.5) + getattr(reg, 'cents', 0.0)   # players are never exactly in tune;
            ratio = 2 ** ((note + self.tune - reg.root + cents / 100) / 12) * sr / SR   # + the sample's own correction
            if self.kind == 'sustain':
                n = int((dur + self.release) * SR)
            else:
                ring = self.ring if self.damp is None else min(self.ring, dur * self.damp + 0.25)
                n = int(min(len(x) / ratio, ring * SR))
            if cuts is not None and cuts[i] is not None and cuts[i] > t:
                n = max(16, min(n, int((cuts[i] - t + 0.04) * SR)))    # the 50 ms end fade below closes it
            bend = trem = None
            if self.kind == 'sustain' and n > 64 and (self.vibrato or self.scoop):
                tt = np.arange(n) / SR
                bend = np.zeros(n)
                if self.vibrato and dur > 0.45:
                    c, hz, d0 = self.vibrato
                    depth = c * vrng.uniform(0.6, 1.15) * min(1.0, 0.45 + dur / 2.2)
                    ramp = np.clip((tt - d0 * vrng.uniform(0.8, 1.3)) / 0.35, 0, 1)
                    wob = ramp * np.sin(2 * np.pi * hz * vrng.uniform(0.93, 1.07) * tt + vrng.uniform(0, 2 * np.pi))
                    bend += depth * wob
                    trem = (1 + 0.045 * wob).astype(np.float32)
                if self.scoop and dur > 0.3 and vrng.random() < self.scoop[1] * min(1.5, 0.5 + dur):
                    bend -= self.scoop[0] * vrng.uniform(0.6, 1.1) * np.clip(1 - tt / 0.07, 0, 1) ** 1.5
                if not bend.any():
                    bend = None
            if bend is None:
                need = int(n * ratio) + 4
                if need > len(x):
                    x = _extend(x, need, sr)
                y = resample(x[:need + 4], ratio, n)
            else:
                step = ratio * 2 ** (bend / 1200)
                pos = np.concatenate([[0.0], np.cumsum(step)[:-1]])
                need = int(pos[-1]) + 8
                if need > len(x):
                    x = _extend(x, need, sr)
                y = resample(x[:need + 4], ratio, n, pos=pos)
            env = np.ones(n, np.float32)
            if trem is not None:
                env *= trem
            att = self.attack
            if self.kind == 'sustain':
                # soft notes are bowed/blown in more slowly
                att = max(att, 0.02 + 0.14 * (1 - vel / 127) ** 1.5)
            if att:
                a = min(n, int(att * SR))
                env[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
            if self.kind == 'sustain':
                r0 = int(dur * SR)
                if dur > 0.5:
                    # a gentle swell and ease-off inside each held note (what a bow or breath does)
                    ph = np.clip(np.arange(r0) / max(1, r0), 0, 1)
                    peak = rng.uniform(0.35, 0.6)
                    arc = np.where(ph < peak, ph / peak, 1 - (ph - peak) / (1 - peak) * 0.55)
                    env[:r0] *= (0.82 + 0.22 * arc).astype(np.float32)
                r = n - r0
                if r > 0:
                    env[r0:] = env[max(0, r0 - 1)] * np.linspace(1, 0, r) ** 2   # release from where the note is (no step after the swell)
            else:
                f = int(SR * 0.05)
                env[-f:] *= np.linspace(1, 0, min(f, n))
                if self.damp is not None:
                    d0 = int(dur * self.damp * SR)
                    if d0 < n:
                        env[d0:] *= np.exp(-np.arange(n - d0) / (SR * 0.06))
            g = self.gain_of(reg, vel) * extra * 10 ** (rng.normal(0, 0.6) / 20)
            p = int(round(t * SR))
            if p >= total:
                continue
            m = min(n, total - p)
            out[p:p + m] += y[:m] * (env[:m, None] * g)
        return out


def resample(x, ratio, n, pos=None):
    """Read n output samples stepping `ratio` source samples each: 4-point Hermite interpolation,
    with an anti-alias low-pass on the source when pitching up (linear interpolation + aliasing
    is a big part of the 'cheap sampler' fizz). pos: explicit read positions (a pitch that moves inside
    the note: vibrato, scoop) instead of the even steps; ratio then only sets the anti-alias filter."""
    if ratio > 1.02:
        x = sosfilt(butter(8, min(0.98, 0.92 / ratio), output='sos'), x, axis=0).astype(np.float32)
    mono = x.ndim == 1
    if mono:
        x = x[:, None]
    xp = np.concatenate([x[:1], x, x[-1:], x[-1:]])
    if pos is None:
        pos = np.arange(n) * ratio
    i = np.minimum(pos.astype(np.int64), len(x) - 1)
    f = (pos - i).astype(np.float32)[:, None]
    xm1, x0, x1, x2 = xp[i], xp[i + 1], xp[i + 2], xp[i + 3]
    c1 = 0.5 * (x1 - xm1)
    c2 = xm1 - 2.5 * x0 + 2 * x1 - 0.5 * x2
    c3 = 0.5 * (x2 - xm1) + 1.5 * (x0 - x1)
    y = ((c3 * f + c2) * f + c1) * f + x0
    return y[:, 0] if mono else y


def peaking(x, f0, gain_db, q=1.0):
    """RBJ peaking EQ."""
    A = 10 ** (gain_db / 40)
    w = 2 * np.pi * f0 / SR
    al = np.sin(w) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w), 1 - al * A])
    a = np.array([1 + al / A, -2 * np.cos(w), 1 - al / A])
    sos = np.concatenate([b / a[0], a / a[0]])[None, :]
    return sosfilt(sos, x, axis=0).astype(np.float32)


def _extend(x, need, sr):
    """Loop the steady middle of a sustained sample with equal-power crossfades."""
    L = len(x)
    a, b = int(L * 0.3), int(L * 0.85)
    xf = min(int(sr * 0.25), (b - a) // 3)
    seg = x[a:b]
    out = [x[:b]]
    have = b
    fade_in = np.sqrt(np.linspace(0, 1, xf))[:, None]
    fade_out = np.sqrt(np.linspace(1, 0, xf))[:, None]
    while have < need:
        prev = out[-1]
        tail = prev[-xf:] * fade_out + seg[:xf] * fade_in
        out[-1] = prev[:-xf]
        out.append(np.concatenate([tail, seg[xf:]]))
        have += len(seg) - xf
    return np.concatenate(out)


def note_regions(folder, pattern, layer_order=None, transpose=0):
    """Build regions from file names. `pattern` is a regex with groups note / layer / rr."""
    regs = []
    files = sorted(f for ext in ('wav', 'flac', 'aif', 'aiff') for f in glob.glob(os.path.join(LIBS, folder, '**', '*.' + ext), recursive=True))
    rx = re.compile(pattern)
    for f in files:
        m = rx.search(os.path.basename(f))
        if not m:
            continue
        g = m.groupdict()
        root = midi(g['note']) + transpose if 'note' in g and g['note'] else 0
        lay = g.get('layer') or ''
        rr = int(g['rr']) if g.get('rr') else 0
        regs.append((f, root, lay, rr))
    if not regs:
        raise FileNotFoundError(folder + ' ' + pattern)
    labels = layer_order or sorted({r[2] for r in regs})
    return [Region(f, root, labels.index(lay) if lay in labels else 0, rr) for f, root, lay, rr in regs]


class Kit:
    """Unpitched instrument: articulation name -> Sampler. Notes carry the articulation as 'pitch'."""

    def __init__(self, arts, choke=()):
        """choke: groups of articulation names that cut each other, like a real hi-hat: any hit in the group
        (closed, foot, another open) closes whatever is still ringing from an earlier hit of the group."""
        self.arts = arts
        self.choke = [set(g) for g in choke]

    def render(self, notes, total):
        out = np.zeros((total, 2), np.float32)
        by = {}
        for n in notes:
            by.setdefault(n[2], []).append(n)
        for art, ns in by.items():
            s, semis = self.arts[art]
            ns = sorted(ns, key=lambda n: n[0])
            grp = next((g for g in self.choke if art in g), None)
            kw = {}
            if grp:
                hits = sorted(n[0] for n in notes if n[2] in grp)
                import bisect
                kw['cuts'] = [(hits[k] if k < len(hits) else None)
                              for k in (bisect.bisect_right(hits, t + 0.005) for t, *_ in ns)]
            out += s.render([(t, d, 60 + semis, v) for t, d, _, v in ns], total, **kw)
        return out


def one_shots(files, layers=None):
    """Unpitched sample set: list of (path, layer, rr) -> Sampler on root 60."""
    labels = layers or sorted({l for _, l, _ in files})
    regs = [Region(os.path.join(LIBS, p), 60, labels.index(l), rr) for p, l, rr in files]
    return regs


# ----------------------------------------------------------------------------- GM via fluidsynth

def _vlq(n):
    b = [n & 0x7F]
    n >>= 7
    while n:
        b.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(b))


def write_midi(path, notes, bpm, program, bank=0, channel=0, cc=None, bends=None):
    """Single-track SMF type 0. notes: (beat, dur, pitch, vel). cc: [(beat, ctrl, val)]. bends: [(beat, -1..1)]"""
    tpq = 960
    ev = []
    ch = channel
    ev.append((0, 0, bytes([0xB0 | ch, 0, bank])))
    ev.append((0, 1, bytes([0xC0 | ch, program])))
    ev.append((0, 2, bytes([0xB0 | ch, 7, 127])))
    ev.append((0, 2, bytes([0xB0 | ch, 10, 64])))
    ev.append((0, 2, bytes([0xB0 | ch, 91, 0])))
    ev.append((0, 2, bytes([0xB0 | ch, 93, 0])))
    for (b, c, v) in (cc or []):
        ev.append((int(round(b * tpq)), 3, bytes([0xB0 | ch, c, v])))
    for (b, x) in (bends or []):
        val = int(8192 + max(-1, min(1, x)) * 8191)
        ev.append((int(round(b * tpq)), 3, bytes([0xE0 | ch, val & 0x7F, val >> 7])))
    for (t, d, p, v) in notes:
        on = int(round(t * tpq))
        off = max(on + 1, int(round((t + d) * tpq)) - 4)
        ev.append((on, 5, bytes([0x90 | ch, p, int(v)])))
        ev.append((off, 4, bytes([0x80 | ch, p, 0])))
    ev.sort(key=lambda e: (e[0], e[1]))
    tempo = int(60_000_000 / bpm)
    trk = bytearray(b'\x00\xFF\x51\x03' + tempo.to_bytes(3, 'big'))
    last = 0
    for t, _, data in ev:
        trk += _vlq(t - last) + data
        last = t
    trk += b'\x00\xFF\x2F\x00'
    with open(path, 'wb') as f:
        f.write(b'MThd' + struct.pack('>IHHH', 6, 0, 1, tpq))
        f.write(b'MTrk' + struct.pack('>I', len(trk)) + trk)


class GM:
    def __init__(self, program, bank=0, drums=False, transpose=0, cc=None, bends=None, vibrato=None, swell=False):
        if drums and bank == 0:
            bank = 128   # GM drum kits live in bank 128; the sf2.py path selects presets by bank only (fluidsynth used channel 10)
        self.program, self.bank, self.drums, self.transpose, self.vibrato = program, bank, drums, transpose, vibrato
        self.swell = swell
        self.cc, self.bends = cc, bends

    def render(self, notes, total, bpm):
        # Python SF2 player by default (it carries our vibrato / swell / anti-alias work and is what every
        # song so far was rendered with). fluidsynth only on request: MUSIC_SF2=fluidsynth.
        if os.environ.get('MUSIC_SF2') != 'fluidsynth' or not shutil.which('fluidsynth'):
            import sf2   # pure-python fallback player
            return sf2.Preset(sf2.load(SF2), self.program, self.bank, self.transpose, self.vibrato, self.swell).render(notes, total)
        ns = [(t * bpm / 60, d * bpm / 60, p + self.transpose, v) for t, d, p, v in notes]
        cc = [(t * bpm / 60, c, v) for t, c, v in (self.cc or [])]
        bends = [(t * bpm / 60, x) for t, x in (self.bends or [])]
        key = hashlib.md5(repr((self.program, self.bank, self.drums, ns, cc, bends, bpm)).encode()).hexdigest()[:16]
        wav = os.path.join(CACHE, f'gm_{key}.wav')
        if not os.path.exists(wav):
            mid = os.path.join(CACHE, f'gm_{key}.mid')
            write_midi(mid, ns, bpm, self.program, self.bank, 9 if self.drums else 0, cc, bends)
            subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.6', '-r', str(SR), '-O', 'float', '-T', 'wav',
                            '-o', 'synth.reverb.active=0', '-o', 'synth.chorus.active=0',
                            '-o', 'synth.polyphony=512', '-F', wav, SF2, mid],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        sr, x = wavfile.read(wav)
        x = x.astype(np.float32)
        if x.ndim == 1:
            x = np.stack([x, x], 1)
        out = np.zeros((total, 2), np.float32)
        m = min(total, len(x))
        out[:m] = x[:m]
        return out


class GMH(GM):
    """GM preset played note by note like a person would (monster-band, 2026-11-07).

    GeneralUser GS records one dynamic per instrument: a soft note is the loud recording turned down, so
    it stays just as bright (measured: clarinet centroid 581 Hz at velocity 40 and 110). Real players get
    darker and rounder when soft. Here every note is rendered alone and then shaped:
      bright=(lo, hi)  low-pass cutoff in Hz at velocity 0 / 127 (soft = dark)
      breath           wind / bow swell: starts a little under, blooms in ~90 ms, long notes ease off and swell
      scoop            cents below pitch at the start, sliding up in ~60 ms (players rarely hit dead centre)
      vibrato          cents of delayed vibrato on notes longer than ~0.35 s
      release          seconds rendered after note-off (ring / room tail)
    """

    def __init__(self, program, bank=0, bright=(1200, 9000), breath=False, scoop=0, vibrato=0, release=0.5,
                 transpose=0, seed=1):
        super().__init__(program, bank, False, transpose)
        self.bright, self.breath, self.scoop, self.vibrato, self.release, self.seed = \
            bright, breath, scoop, vibrato, release, seed

    def render(self, notes, total, bpm):
        cfg = (self.program, self.bank, self.bright, self.breath, self.scoop, self.vibrato, self.release, self.transpose,
               self.seed, [tuple(round(float(x), 5) for x in n) for n in notes])
        key = hashlib.md5(repr(cfg).encode()).hexdigest()[:16]
        cache = os.path.join(CACHE, f'gmh_{key}.npy')
        if os.path.exists(cache):
            x = np.load(cache)
        else:
            x = self._render(notes, total)
            np.save(cache, x)
        out = np.zeros((total, 2), np.float32)
        m = min(total, len(x))
        out[:m] = x[:m]
        return out

    def _render(self, notes, total):
        import tinysoundfont
        syn = tinysoundfont.Synth(samplerate=SR)
        sf = syn.sfload(SF2)
        syn.program_select(0, sf, self.bank, self.program)
        rng = np.random.default_rng(self.seed)
        out = np.zeros((total + int(self.release * SR) + SR, 2), np.float32)
        lo, hi = self.bright
        CH = 256
        for (t, dur, p, v) in notes:
            p = int(p) + self.transpose
            n_on, n_rel = max(1, int(dur * SR)), int(self.release * SR)
            bendy = self.scoop or (self.vibrato and dur > 0.35)
            syn.pitchbend(0, 8192)
            syn.noteon(0, p, int(v))
            if not bendy:
                y_on = np.frombuffer(syn.generate(n_on), np.float32).reshape(-1, 2)
            else:
                parts, rate, ph = [], 5.2 + rng.normal(0, 0.3), rng.uniform(0, 2 * np.pi)
                for i in range(0, n_on, CH):
                    s = i / SR
                    cents = 0.0
                    if self.scoop:
                        cents -= self.scoop * max(0.0, 1 - s / 0.06)
                    if self.vibrato and dur > 0.35 and s > 0.25:
                        depth = self.vibrato * min(1.0, (s - 0.25) / 0.3)
                        cents += depth * np.sin(2 * np.pi * rate * s + ph)
                    syn.pitchbend(0, int(8192 + cents / 200 * 8191))   # default bend range +-2 semitones
                    parts.append(np.frombuffer(syn.generate(min(CH, n_on - i)), np.float32).reshape(-1, 2))
                y_on = np.concatenate(parts)
            syn.noteoff(0, p)
            syn.pitchbend(0, 8192)
            y_rel = np.frombuffer(syn.generate(n_rel), np.float32).reshape(-1, 2) if n_rel else np.zeros((0, 2), np.float32)
            syn.sounds_off(0)
            y = np.concatenate([y_on, y_rel]).copy()
            f = min(len(y), int(0.008 * SR))      # the rendered tail is cut here: fade it so the cut can't click
            y[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
            # velocity -> brightness (2-pole low-pass, cutoff on a log scale)
            fc = lo * (hi / lo) ** ((v / 127) ** 1.3)
            if fc < SR * 0.45:
                y = sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), y, axis=0).astype(np.float32)
            if self.breath:
                n = len(y)
                tt = np.arange(n) / SR
                env = 0.72 + 0.28 * (1 - np.exp(-tt / 0.09))           # bloom
                if dur > 0.5:                                           # long note: ease off, then swell to the end
                    mid = np.clip((tt - 0.2) / max(0.1, dur - 0.2), 0, 1)
                    env *= 1 - 0.12 * np.sin(np.pi * mid) * (1 - mid) + 0.06 * mid
                y *= env[:, None].astype(np.float32)
            i0 = int(round(t * SR))
            if i0 >= len(out):
                continue
            m = min(len(y), len(out) - i0)
            out[i0:i0 + m] += y[:m]
        return out[:total]


def humanize(notes, bpm, time_ms=6.0, late_ms=0.0, vel=5.0, meter=4, accent=None, phrase=None, legato=None, seed=0):
    """Make a part sound played rather than typed. notes: [(beat, dur, pitch, vel)] in song beats.
      time_ms  random timing spread (sd); kept small on drums/bass so the beat grid the game uses stays true
      late_ms  laid-back feel (melody a hair behind the beat)
      vel      random velocity spread (sd)
      accent   dict position-in-bar -> velocity change, e.g. {0: +8, 2: +3, 'off8': -4, 'off16': -8}
      phrase   beats per phrase: velocity arcs up through the phrase and the last note settles
      legato   (min, max) fraction of written length actually held
    """
    rng = np.random.default_rng(seed)
    k = bpm / 60 / 1000
    out = []
    starts = sorted({n[0] for n in notes})
    for (t, d, p, v) in notes:
        dv = rng.normal(0, vel)
        if accent:
            pos = round(t % meter, 4)
            if pos in accent:
                dv += accent[pos]
            elif abs(pos * 2 - round(pos * 2)) < 1e-6:
                dv += accent.get('off8', 0)
            else:
                dv += accent.get('off16', 0)
        if phrase and not isinstance(p, str):
            x = (t % phrase) / phrase
            dv += 9 * np.sin(np.pi * min(1.0, x * 1.15)) - 4
            nxt = [s for s in starts if s > t + 1e-6]
            if not nxt or nxt[0] - (t + d) >= 0.99:                     # phrase end: a rest follows
                dv -= 6
        dt = float(np.clip(rng.normal(0, time_ms), -2.5 * time_ms, 2.5 * time_ms) + late_ms) * k
        if legato:
            d = d * rng.uniform(*legato)
        out.append((max(0.0, t + dt), d, p, int(np.clip(v + dv, 1, 127))))
    return out


# ----------------------------------------------------------------------------- mixing

def hall_ir(rt60=2.2, predelay=0.02, damp=0.5, seed=1, width=1.0):
    """Synthetic stereo hall: decorrelated noise, exponential decay, highs decay faster."""
    rng = np.random.default_rng(seed)
    n = int(rt60 * 1.2 * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2), np.float32)
    bands = [(None, 400, 1.0), (400, 2500, 0.85), (2500, None, damp)]
    for ch in range(2):
        noise = rng.standard_normal(n).astype(np.float32)
        acc = np.zeros(n, np.float32)
        for lo, hi, k in bands:
            if lo is None:
                sos = butter(2, hi, 'low', fs=SR, output='sos')
            elif hi is None:
                sos = butter(2, lo, 'high', fs=SR, output='sos')
            else:
                sos = butter(2, [lo, hi], 'band', fs=SR, output='sos')
            acc += sosfilt(sos, noise) * np.exp(-6.91 * t / (rt60 * k))
        out[:, ch] = acc
    # soft onset (diffusion build-up)
    out *= (1 - np.exp(-t / 0.012))[:, None]
    m = (out[:, 0] + out[:, 1]) / 2
    s = (out[:, 0] - out[:, 1]) / 2 * width
    out = np.stack([m + s, m - s], 1)
    pd = np.zeros((int(predelay * SR), 2), np.float32)
    out = np.concatenate([pd, out])
    return out / np.sqrt((out ** 2).sum() / 2)


def pan(x, p):
    """p in -1..1, constant power on a stereo stem."""
    a = (p + 1) * np.pi / 4
    return np.stack([x[:, 0] * np.cos(a) * 1.414, x[:, 1] * np.sin(a) * 1.414], 1)


def eq(x, hp=None, lp=None):
    if hp:
        x = sosfilt(butter(2, hp, 'high', fs=SR, output='sos'), x, axis=0)
    if lp:
        x = sosfilt(butter(2, lp, 'low', fs=SR, output='sos'), x, axis=0)
    return x.astype(np.float32)


def loud_ref(x):
    """Level of a stem where it plays loudest: 90th percentile of 400 ms RMS over active windows."""
    w = int(0.4 * SR)
    m = (x ** 2).mean(1)
    k = len(m) // w
    if k == 0:
        return 1e-9
    r = np.sqrt(m[:k * w].reshape(k, w).mean(1))
    r = r[r > r.max() * 0.05]
    return float(np.percentile(r, 90)) if len(r) else 1e-9


def limiter(x, ceiling_db=-1.2, release=0.08, look=0.005):
    c = 10 ** (ceiling_db / 20)
    peak = np.abs(x).max(1)
    la = int(look * SR)
    # lookahead peak hold
    from scipy.ndimage import maximum_filter1d
    held = maximum_filter1d(peak, size=2 * la + 1)
    g = np.minimum(1, c / np.maximum(held, 1e-9))
    # smooth: instant attack (already looked ahead), exponential release
    a = np.exp(-1 / (release * SR))
    from scipy.signal import lfilter
    # release smoothing of gain reduction via min-follower
    gs = g.copy()
    # one-pole on (1-g) going down fast / up slow
    red = 1 - g
    sm = lfilter([1 - a], [1, -a], red[::-1])[::-1]  # anticausal smear so reduction starts early
    sm = np.maximum(red, sm)
    sm = lfilter([1 - a], [1, -a], sm)
    sm = np.maximum(red, sm)
    gs = 1 - sm
    return (x * gs[:, None]).astype(np.float32)


def lufs(path_or_x):
    if not isinstance(path_or_x, str):
        fd, tmp = tempfile.mkstemp(suffix='.wav', dir=CACHE)   # unique: several renders may run at once
        os.close(fd)
        wavfile.write(tmp, SR, path_or_x.astype(np.float32))
        try:
            return lufs(tmp)
        finally:
            os.remove(tmp)
    r = subprocess.run(['ffmpeg', '-nostats', '-hide_banner', '-i', path_or_x, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    lra = float(re.findall(r'LRA:\s+(-?[\d.]+) LU', r)[-1])
    return I, tp, lra


# ----------------------------------------------------------------------------- song

class Song:
    def __init__(self, sid, bpm, meter, bars, levels, lead=0.3, tail=4.0, title=''):
        self.id, self.bpm, self.meter, self.nbars = sid, bpm, meter, bars
        self.levels = levels          # list of level per bar (0/1/2)
        self.lead, self.tail, self.title = lead, tail, title
        self.parts = {}               # name -> dict(inst, notes, db, pan, verb, hp, lp)
        self.dyn = {0: -4.0, 1: -2.0, 2: 0.0}   # whole-mix level per section level (dB): the "conductor"
        self.dyn_levels = None        # optional per-bar override of which level the dynamics follow
        self.master_presence = -1.5   # dB at 3.3 kHz on the whole mix
        self.spb = 60 / bpm
        self.guide_db = None          # 2026-11-30: set by render.py (project.json player_guide) -> the player's drums sit this many dB down in <id>.mp3

    def beat_t(self, b):
        return self.lead + b * self.spb

    def bar_t(self, k):
        return self.beat_t(k * self.meter)

    def part(self, name, inst, db=0, pan=0, verb=0.15, hp=None, lp=None, width=1.0, peq=None):
        """peq: [(freq, gain_db, q)] peaking EQ bands, e.g. [(3200, -4, 0.9)] to take the edge off."""
        self.parts[name] = dict(inst=inst, notes=[], db=db, pan=pan, verb=verb, hp=hp, lp=lp, width=width, peq=peq or [])
        return self.parts[name]['notes']

    def add(self, name, notes, bar=0, beat=0.0):
        """notes in beats relative to bar/beat."""
        off = bar * self.meter + beat
        self.parts[name]['notes'].extend((t + off, d, p, v) for t, d, p, v in notes)

    # --- output
    def grid(self):
        nb = self.nbars * self.meter + self.meter   # one extra bar of beats for the ending
        beats = [round(self.beat_t(b), 4) for b in range(nb + 1)]
        downs = [round(self.bar_t(k), 4) for k in range(self.nbars + 1)]
        lv = list(self.levels) + [self.levels[-1]]
        bars = [{'t': downs[k], 'level': int(lv[k])} for k in range(len(downs))]
        sections = []
        for k, b in enumerate(bars):
            if not sections or sections[-1]['level'] != b['level']:
                sections.append({'t': b['t'], 'level': b['level'], 'barIndex': k})
        g = {'bpm': self.bpm}
        if self.meter != 4:
            g['meter'] = self.meter
        g.update(beats=beats, downbeats=downs, bars=bars, sections=sections)
        # the song's climax (2026-11-19): bars [a, b) - the game plays the cats' drums a step louder there and warms the room
        cl = getattr(self, 'climax', None)
        if cl is not None:
            g['climax'] = {'bar': int(cl[0]), 'end': int(cl[1]), 't': downs[int(cl[0])], 'tEnd': downs[min(int(cl[1]), len(downs) - 1)]}
        bb = getattr(self, 'boss_bar', None)   # the bar the game's boss fight starts on (8 bars), when the song has a duel
        if bb is not None:
            g['boss'] = {'bar': int(bb), 't': downs[int(bb)]}
        b2 = getattr(self, 'boss2_bar', None)  # 2026-12-05: a second boss phase (monster_band castle5: 2 morph bars after the first 8, then 8 more); the game replaces the player part there too
        if b2 is not None:
            g['boss2'] = {'bar': int(b2), 't': downs[int(b2)]}
        return g


def section_gain(song, total):
    """Whole-mix level that follows the section levels like a conductor: going louder is a crescendo
    over the last bar before the new section; going softer eases down over half a beat after its downbeat."""
    lv = list(song.dyn_levels or song.levels)
    t = np.arange(total) / SR
    db = np.full(total, song.dyn[lv[0]], np.float32)
    bar = song.spb * song.meter
    for k in range(1, len(lv)):
        step = song.dyn[lv[k]] - song.dyn[lv[k - 1]]
        if step == 0:
            continue
        e = song.bar_t(k)
        a, b = (e - bar, e - 0.02) if step > 0 else (e, e + song.spb * 0.5)
        r = np.clip((t - a) / (b - a), 0, 1)
        db += step * (r ** 1.6 if step > 0 else np.sin(r * np.pi / 2))
    return 10 ** (db / 20)


def render(song, out_dir, stems_dir=None, verb_ir=None, master_db=0.0, target_lufs=-14.0, shelf=None, master=None,
           stems_fmt='wav'):
    """shelf=(hz, db): gentle master high shelf, e.g. (8000, +2.5) for air or (4500, -3) to take the edge off.
    master: optional function mix -> mix run before the loudness / limiter stage (see master.py: glue, tape, width).
    stems_fmt: 'wav' (32-bit float, about 20 MB per part per minute: 80 songs filled 92 GB) or 'flac' (16-bit,
    5-10x smaller; clicks.py and audit.py read both). A project picks it in project.json: {"stems": "flac"}."""
    total = int((song.bar_t(song.nbars) + song.tail) * SR)
    if stems_dir and os.path.isdir(stems_dir):     # stems of parts this song no longer has would be read as if current
        for f in glob.glob(os.path.join(stems_dir, '*.wav')) + glob.glob(os.path.join(stems_dir, '*.flac')):
            os.remove(f)
    ir = verb_ir if verb_ir is not None else hall_ir()
    dry = np.zeros((total, 2), np.float32)
    send = np.zeros((total, 2), np.float32)
    # 2026-11-30 player guide (scheme B, see _hand.mark_player): the drum notes the player plays (p['ply'] = {(beat, art)}) are
    # rendered as their own layer; the game's song has them guide_db lower (a gain, not a velocity: a velocity would switch the
    # sample layer and change the timbre), `<id>.full.*` keeps them at full level (shop, menu, shop_loops stems).
    guide = getattr(song, 'guide_db', None)
    ply_on = guide is not None and any(p.get('ply') for p in song.parts.values())
    dryg = np.zeros((total, 2), np.float32) if ply_on else None
    sendg = np.zeros((total, 2), np.float32) if ply_on else None
    gg = 10 ** (guide / 20) if ply_on else 1.0
    info = {}

    def chain(p, ns):
        inst = p['inst']
        x = inst.render(ns, total, song.bpm) if isinstance(inst, GM) else inst.render(ns, total)
        x = eq(x, p['hp'], p['lp'])
        for f0, gdb, q in p['peq']:
            x = peaking(x, f0, gdb, q)
        return x

    def finish(p, x, ref):
        x = x * (0.1 / max(ref, 1e-9)) * 10 ** (p['db'] / 20)
        if p['width'] != 1.0:
            m = (x[:, 0] + x[:, 1]) / 2
            s = (x[:, 0] - x[:, 1]) / 2 * p['width']
            x = np.stack([m + s, m - s], 1)
        return pan(x, p['pan'])

    for name, p in song.parts.items():
        if not p['notes']:
            continue
        ns = [(song.beat_t(t), d * song.spb, int(pt) if not isinstance(pt, str) else pt, v)
              for t, d, pt, v in p['notes']]
        keys = p.get('ply') if ply_on else None
        xg = None
        if keys:
            isply = [(round(t, 4), pt) in keys for t, d, pt, v in p['notes']]
            xr = chain(p, [n for n, f in zip(ns, isply) if not f])
            xp = chain(p, [n for n, f in zip(ns, isply) if f])
            x = xr + xp                                   # filters and the pan are linear, the stem level (ref) comes from the full part
            ref = loud_ref(x)
            xg = finish(p, xr + xp * gg, ref)
            x = finish(p, x, ref)
        else:
            x = chain(p, ns)
            ref = loud_ref(x)
            x = finish(p, x, ref)
        info[name] = round(20 * np.log10(ref + 1e-12), 1)
        if stems_dir:
            os.makedirs(stems_dir, exist_ok=True)
            if stems_fmt == 'flac':
                import soundfile
                pk = float(np.abs(x).max())
                soundfile.write(os.path.join(stems_dir, name + '.flac'), x / pk * 0.98 if pk > 0.98 else x, SR, subtype='PCM_16')
            else:
                wavfile.write(os.path.join(stems_dir, name + '.wav'), SR, x)
        dry += x
        send += x * p['verb']
        if ply_on:
            xg = x if xg is None else xg
            dryg += xg
            sendg += xg * p['verb']

    def bus(dry_, send_):
        wet = fftconvolve(send_, ir, axes=0)[:total].astype(np.float32)
        mix = (dry_ + wet * 0.5) * section_gain(song, total)[:, None]
        mix = eq(mix, hp=28)
        if shelf:
            hpart = sosfilt(butter(1, shelf[0], 'high', fs=SR, output='sos'), mix, axis=0)
            mix = (mix + (10 ** (shelf[1] / 20) - 1) * hpart).astype(np.float32)
        mix = peaking(mix, 3300, song.master_presence, 0.8)   # a touch less 'presence' = less edge
        if master:
            mix = master(mix)
        return mix

    def encode(mix, wav, mp3):
        wavfile.write(wav, SR, mix)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-codec:a', 'libmp3lame', '-b:a', '192k', mp3], check=True)
        I, tp, lra = lufs(mp3)
        # true-peak guard (2026-11-07): sharp real drum / brass transients overshoot between samples and in the mp3
        # encode (a real-kit song came out at -0.3 dBTP). Only songs above -1.0 dBTP are touched: re-limit lower, re-encode.
        ceil = -1.5
        for _ in range(3):
            if tp <= -1.0:
                break
            ceil -= tp + 1.2
            mix = limiter(mix, ceil)
            wavfile.write(wav, SR, mix)
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-codec:a', 'libmp3lame', '-b:a', '192k', mp3], check=True)
            I, tp, lra = lufs(mp3)
        return I, tp, lra

    mix = bus(dry, send)
    # gain stage to target loudness, limit, re-check
    gains = []
    for _ in range(3):
        I, tp, _ = lufs(mix)
        gains.append(10 ** ((target_lufs - I) / 20))
        mix = mix * gains[-1]
        mix = limiter(mix, -1.5)
    mixg = None
    if ply_on:                                  # the guide version gets exactly the same gains: the same song minus the player's drums
        mixg = bus(dryg, sendg)
        for g in gains:
            mixg = limiter(mixg * g, -1.5)
    # fade the tail
    f = int(SR * 1.5)
    for m_ in (mix, mixg):
        if m_ is not None:
            m_[-f:] *= np.linspace(1, 0, f)[:, None] ** 2
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, song.id + '.json'), 'w') as fjs:
        json.dump(song.grid(), fjs)
    main = mixg if ply_on else mix
    I, tp, lra = encode(main, os.path.join(CACHE, song.id + '.wav'), os.path.join(out_dir, song.id + '.mp3'))
    r = dict(mp3=os.path.join(out_dir, song.id + '.mp3'), lufs=I, true_peak=tp, lra=lra, seconds=round(total / SR, 1), stem_ref_db=info)
    if ply_on:
        fI, ftp, _ = encode(mix, os.path.join(CACHE, song.id + '.full.wav'), os.path.join(out_dir, song.id + '.full.mp3'))
        json.dump({'guide_db': guide}, open(os.path.join(CACHE, song.id + '.guide.json'), 'w'))   # read by monster-band Tools/press_gain.py
        r.update(guide_db=guide, full_mp3=os.path.join(out_dir, song.id + '.full.mp3'), full_lufs=fI, full_true_peak=ftp)
    else:
        for ext in ('.full.wav',):             # no guide this time: an old full version would be read as current
            q = os.path.join(CACHE, song.id + ext)
            if os.path.exists(q):
                os.remove(q)
    return r
