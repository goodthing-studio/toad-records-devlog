"""Minimal SoundFont 2 player in numpy (no fluidsynth needed).

Covers what melodic GM presets in GeneralUser GS rely on: preset/instrument zones with key and
velocity ranges, global zones, sample loops (modes 1 and 3), root key / tuning, the DAHDSR volume
envelope (incl. key-number scaling of hold/decay), initial attenuation, pan, a static low-pass from
initialFilterFc plus the default velocity->cutoff modulator, and velocity->attenuation (squared).
Not modelled: modulation envelope/LFOs (an optional fixed vibrato stands in), chorus/reverb sends (we add our own reverb),
custom modulators.
"""
import struct
from functools import lru_cache
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
G = dict(startAddrsOffset=0, endAddrsOffset=1, startloopAddrsOffset=2, endloopAddrsOffset=3, startAddrsCoarseOffset=4,
         initialFilterFc=8, initialFilterQ=9, endAddrsCoarseOffset=12, pan=17, delayVolEnv=33, attackVolEnv=34,
         holdVolEnv=35, decayVolEnv=36, sustainVolEnv=37, releaseVolEnv=38, keynumToVolEnvHold=39,
         keynumToVolEnvDecay=40, instrument=41, keyRange=43, velRange=44, startloopAddrsCoarseOffset=45,
         initialAttenuation=48, endloopAddrsCoarseOffset=50, coarseTune=51, fineTune=52, sampleID=53,
         sampleModes=54, scaleTuning=56, overridingRootKey=58)
DEFAULTS = {8: 13500, 9: 0, 17: 0, 33: -12000, 34: -12000, 35: -12000, 36: -12000, 37: 0, 38: -12000, 39: 0, 40: 0,
            48: 0, 51: 0, 52: 0, 54: 0, 56: 100, 58: -1, 0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 12: 0, 45: 0, 50: 0}
RANGE = (43, 44)
ADDITIVE_IN_PRESET = {8, 9, 17, 33, 34, 35, 36, 37, 38, 39, 40, 48, 51, 52, 56}


class SoundFont:
    def __init__(self, path):
        data = open(path, 'rb').read()
        self.chunks = {}
        self._walk(data, 12, len(data))
        self.smpl = np.frombuffer(self.chunks['smpl'], '<i2')
        self.phdr = [struct.unpack_from('<20sHHHIII', self.chunks['phdr'], i) for i in range(0, len(self.chunks['phdr']), 38)]
        self.pbag = [struct.unpack_from('<HH', self.chunks['pbag'], i) for i in range(0, len(self.chunks['pbag']), 4)]
        self.pgen = [struct.unpack_from('<Hh', self.chunks['pgen'], i) for i in range(0, len(self.chunks['pgen']), 4)]
        self.pgen_r = [struct.unpack_from('<HBB', self.chunks['pgen'], i) for i in range(0, len(self.chunks['pgen']), 4)]
        self.inst = [struct.unpack_from('<20sH', self.chunks['inst'], i) for i in range(0, len(self.chunks['inst']), 22)]
        self.ibag = [struct.unpack_from('<HH', self.chunks['ibag'], i) for i in range(0, len(self.chunks['ibag']), 4)]
        self.igen = [struct.unpack_from('<Hh', self.chunks['igen'], i) for i in range(0, len(self.chunks['igen']), 4)]
        self.igen_r = [struct.unpack_from('<HBB', self.chunks['igen'], i) for i in range(0, len(self.chunks['igen']), 4)]
        self.shdr = [struct.unpack_from('<20sIIIIIBbHH', self.chunks['shdr'], i) for i in range(0, len(self.chunks['shdr']), 46)]

    def _walk(self, d, a, b):
        while a + 8 <= b:
            cid = d[a:a + 4].decode('latin1')
            size = struct.unpack_from('<I', d, a + 4)[0]
            if cid == 'LIST':
                self._walk(d, a + 12, a + 8 + size)
            else:
                self.chunks[cid.strip()] = d[a + 8:a + 8 + size]
            a += 8 + size + (size & 1)

    def _zones(self, bags, gens, gens_r, b0, b1, terminal):
        zones, glob = [], None
        for z in range(b0, b1):
            g0, g1 = bags[z][0], bags[z + 1][0]
            gen = {}
            for k in range(g0, g1):
                op, amt = gens[k]
                if op in RANGE:
                    gen[op] = (gens_r[k][1], gens_r[k][2])
                else:
                    gen[op] = amt
            if terminal in gen:
                zones.append(gen)
            elif z == b0:
                glob = gen
        return glob or {}, zones

    def preset_names(self):
        return {(h[2], h[1]): h[0].split(b'\0')[0].decode('latin1') for h in self.phdr[:-1]}

    @lru_cache(maxsize=256)
    def voices(self, bank, program):
        """List of (key range, vel range, generator dict, sample header) for a preset."""
        idx = next(i for i, h in enumerate(self.phdr[:-1]) if h[1] == program and h[2] == bank)
        pg, pz = self._zones(self.pbag, self.pgen, self.pgen_r, self.phdr[idx][3], self.phdr[idx + 1][3], 41)
        out = []
        for z in pz:
            pzone = dict(pg)
            pzone.update(z)
            ii = pzone[41]
            ig, iz = self._zones(self.ibag, self.igen, self.igen_r, self.inst[ii][1], self.inst[ii + 1][1], 53)
            for zz in iz:
                gen = dict(DEFAULTS)
                gen.update(ig)
                gen.update(zz)
                for op, v in pzone.items():
                    if op in ADDITIVE_IN_PRESET:
                        gen[op] = gen.get(op, DEFAULTS.get(op, 0)) + v
                kr = _isect(zz.get(43, ig.get(43, (0, 127))), pzone.get(43, (0, 127)))
                vr = _isect(zz.get(44, ig.get(44, (0, 127))), pzone.get(44, (0, 127)))
                if kr and vr:
                    out.append((kr, vr, gen, self.shdr[gen[53]]))
        return out


def _isect(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return (lo, hi) if lo <= hi else None


def tc(v):
    return 2 ** (v / 1200)


class Preset:
    def __init__(self, sf, program, bank=0, transpose=0, vibrato=None, swell=False):
        """vibrato: (cents, hz, delay_s) applied to held notes - stands in for the preset's vibrato LFO."""
        self.sf, self.program, self.bank, self.transpose, self.vibrato = sf, program, bank, transpose, vibrato
        self.swell = swell
        self.v = sf.voices(bank, program)

    def render(self, notes, total):
        """notes: (start_s, dur_s, key, vel)"""
        out = np.zeros((total, 2), np.float32)
        for t, dur, key, vel in notes:
            key = int(key) + self.transpose
            for kr, vr, g, sh in self.v:
                if not (kr[0] <= key <= kr[1] and vr[0] <= vel <= vr[1]):
                    continue
                y = self._voice(g, sh, key, vel, dur)
                if y is None:
                    continue
                p = int(round(t * SR))
                if p >= total:
                    continue
                m = min(len(y), total - p)
                out[p:p + m] += y[:m]
        return out

    def _voice(self, g, sh, key, vel, dur):
        name, start, end, sl, el, srate, opitch, pcorr, link, stype = sh
        start += g[0] + 32768 * g[4]
        end += g[1] + 32768 * g[12]
        sl += g[2] + 32768 * g[45]
        el += g[3] + 32768 * g[50]
        root = g[58] if g[58] >= 0 else opitch
        cents = (key - root) * g[56] + g[51] * 100 + g[52] + pcorr
        ratio = 2 ** (cents / 1200) * srate / SR
        loop = g[54] in (1, 3) and el > sl + 8
        # envelope (seconds)
        delay = tc(g[33]) if g[33] > -12000 else 0
        att = tc(g[34]) if g[34] > -12000 else 0.001
        hold = tc(g[35] + (60 - key) * g[39]) if g[35] > -12000 else 0
        dec = tc(g[36] + (60 - key) * g[40]) if g[36] > -12000 else 0.001
        sus_db = -min(1000, max(0, g[37])) / 10
        rel = min(8.0, tc(g[38]) if g[38] > -12000 else 0.005)
        n_on = int(dur * SR)
        if not loop:
            n_max = int((end - start) / ratio)
            n_tot = min(n_max, n_on + int(rel * SR))
        else:
            n_tot = n_on + int(rel * SR)
        if n_tot <= 8:
            return None
        if self.vibrato:
            c, hz, d0 = self.vibrato
            tt0 = np.arange(n_tot) / SR
            depth = c * np.clip((tt0 - d0) / 0.3, 0, 1)
            pos = np.concatenate([[0], np.cumsum(ratio * 2 ** (depth * np.sin(2 * np.pi * hz * tt0) / 1200))[:-1]])
        else:
            pos = np.arange(n_tot) * ratio
        if loop:
            L0, L1 = sl - start, el - start
            over = pos >= L1
            pos[over] = L0 + np.mod(pos[over] - L0, L1 - L0)
        src = self.sf.smpl[start:end + 2].astype(np.float32) / 32768
        if ratio > 1.02:   # anti-alias before pitching up
            src = sosfilt(butter(8, min(0.98, 0.92 / ratio), output='sos'), src).astype(np.float32)
        sp = np.concatenate([src[:1], src, src[-1:], src[-1:]])
        i0 = np.minimum(pos.astype(np.int64), len(src) - 1)
        f = (pos - i0).astype(np.float32)
        xm1, x0, x1, x2 = sp[i0], sp[i0 + 1], sp[i0 + 2], sp[i0 + 3]
        y = (((0.5 * (x2 - xm1) + 1.5 * (x0 - x1)) * f + (xm1 - 2.5 * x0 + 2 * x1 - 0.5 * x2)) * f
             + 0.5 * (x1 - xm1)) * f + x0   # 4-point Hermite
        # DAHDS in dB, then release from wherever we are at note-off
        tt = np.arange(n_tot) / SR
        env_db = np.full(n_tot, -100.0, np.float32)
        a0, a1, h1 = delay, delay + att, delay + att + hold
        lin = np.zeros(n_tot, np.float32)
        m = (tt >= a0) & (tt < a1)
        lin[m] = (tt[m] - a0) / att
        m = (tt >= a1) & (tt < h1)
        lin[m] = 1
        m = tt >= h1
        # decay: 100 dB per `dec` seconds, floored at sustain
        ddb = np.maximum(sus_db, -100 * (tt[m] - h1) / dec)
        lin[m] = 10 ** (ddb / 20)
        if n_on < n_tot:
            lvl = max(lin[min(n_on, n_tot - 1)], 1e-5)
            r_db = 20 * np.log10(lvl) - 100 * (tt[n_on:] - tt[n_on]) / rel
            lin[n_on:] = 10 ** (np.maximum(r_db, -100) / 20)
        if self.swell and dur > 0.5 and n_on > 0:
            # breath / bow: a little swell and ease inside long notes
            ph = np.arange(n_on) / n_on
            pk = 0.35 + 0.25 * ((key * 7919) % 100) / 100
            arc = np.where(ph < pk, ph / pk, 1 - (ph - pk) / (1 - pk) * 0.55)
            lin[:n_on] *= (0.8 + 0.25 * arc).astype(np.float32)
            lin[n_on:] *= 0.8 + 0.25 * 0.45            # release continues from the eased level (no step)
        y *= lin
        # attenuation (EMU 0.4 factor as fluidsynth) + velocity curve
        gain = 10 ** (-(g[48] * 0.4) / 200) * (vel / 127) ** 2
        # filter: initialFc plus default velocity->cutoff (-2400 cents at vel 0)
        fc_cents = g[8] - 2400 * (1 - vel / 127)
        fc = 8.176 * 2 ** (fc_cents / 1200)
        if fc < SR * 0.45:
            y = sosfilt(butter(2, max(30, fc), 'low', fs=SR, output='sos'), y).astype(np.float32)
        p = max(-500, min(500, g[17])) / 1000
        a = (p + 0.5) * np.pi / 2
        return np.stack([y * np.cos(a), y * np.sin(a)], 1) * gain


@lru_cache(maxsize=2)
def load(path):
    return SoundFont(path)
