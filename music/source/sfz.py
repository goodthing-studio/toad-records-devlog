"""Read SFZ instrument files into engine samplers (Karoryfer, Virtuosity, FreePats, sfzinstruments ports).

Covers what these libraries use for picking a recording: <control> default_path, <global>/<master>/<group>/<region>
inheritance, #define $VAR, #include, sample, key / lokey / hikey / pitch_keycenter, lovel / hivel,
seq_length / seq_position and lorand / hirand (round robin), trigger (release-trigger regions are skipped),
volume (dB), tune (cents), transpose, and sw_last / sw_lokey keyswitches (pick an articulation by passing
keyswitch=<key>). Envelopes, filters and CC modulation are not read: the engine applies its own.

Played (2026-11-08; before that these were parsed but never reached the sound):
  volume=       per-region level (libraries balance their layers and key ranges with it: Wurlitzer -3 to -6 dB)
  tune=         per-sample tuning correction in cents (Wurlitzer -2 to -12, Salamander up to 38). |tune| > 100 is
                a deliberate re-pitch in a drum map and stays ignored, like transpose= (the presets were pitch-checked
                without it)
  amp_veltrack=0 velocity does not change the level (the layers carry the loudness, velocity only picks one);
                other values are left to the preset's vel_curve
  trigger=release regions, when a sampler is given release=<zones>: the key-off / string-release noise, played at
                the note end, softer the longer the note was held (rt_decay= dB per second)

    from sfz import sfz_sampler, sfz_kit
    bass = sfz_sampler('Meatbass/Programs/meatbass.sfz', kind='oneshot', ring=2.5)
    kit = sfz_kit({'kick': 'virtuosity-drums/Programs/mappings/room/kick_snoff_map.sfz', ...})

Paths are relative to engine.LIBS. Layered libraries carry the loudness in the recordings themselves, so the
samplers here default to a gentle vel_curve (0.6) instead of the engine's 1.6.
"""
import os
import re

import numpy as np

import engine as E

_NOTE = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}


def _key(v):
    v = v.strip()
    if v.startswith('$'):        # key variable defined in a keymap we did not include (drum mappings): unknown
        return 60
    if re.fullmatch(r'-?\d+', v):
        return int(v)
    m = re.fullmatch(r'([a-gA-G])([#b]?)(-?\d)', v)
    if not m:
        raise ValueError(v)
    return _NOTE[m[1].lower()] + {'#': 1, 'b': -1, '': 0}[m[2]] + 12 * (int(m[3]) + 1)


def _tokens(path, defines, depth=0):
    """Expand #include / #define and strip comments; yield ('header', name) and ('op', key, value)."""
    if depth > 8:
        return
    base = os.path.dirname(path)
    text = open(path, encoding='utf-8', errors='replace').read()
    text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
    for line in text.splitlines():
        line = line.split('//')[0]
        m = re.match(r'\s*#define\s+(\$\w+)\s+(.*\S)', line)
        if m:
            defines[m[1]] = m[2].strip()
            continue
        m = re.match(r'\s*#include\s+"([^"]+)"', line)
        if m:
            inc = m[1]
            for k in sorted(defines, key=len, reverse=True):
                inc = inc.replace(k, defines[k])
            yield from _tokens(os.path.join(base, inc), defines, depth + 1)
            continue
        for k in sorted(defines, key=len, reverse=True):
            line = line.replace(k, defines[k])
        # headers and opcodes can share a line; sample= values may contain spaces (up to the next opcode)
        for part in re.split(r'(<\w+>)', line):
            part = part.strip()
            if not part:
                continue
            if part.startswith('<'):
                yield ('header', part[1:-1])
                continue
            for m in re.finditer(r'(\w+)=(.*?)(?=\s+\w+=|$)', part):
                yield ('op', m[1], m[2].strip())


class Zone:
    __slots__ = ('path', 'lokey', 'hikey', 'root', 'lovel', 'hivel', 'seq', 'seq_len', 'lorand', 'hirand',
                 'gain', 'tune', 'sw', 'ops')


def regions(sfz_rel, include_release=False, base=None):
    """All playable regions of an .sfz (path relative to engine.LIBS) as Zone objects.
    base: folder (relative to LIBS) that sample= paths are relative to, when the file is a mapping meant to be
    #included from a program elsewhere (Big Rusty / Virtuosity mappings resolve '../Samples' from Programs/)."""
    path = os.path.join(E.LIBS, sfz_rel)
    base = os.path.join(E.LIBS, base) if base else os.path.dirname(path)
    defines, levels = {}, {'control': {}, 'global': {}, 'master': {}, 'group': {}}
    cur, out = None, []
    order = ['control', 'global', 'master', 'group', 'region']

    def flush(r):
        if r is None or 'sample' not in r:
            return
        if r.get('trigger', 'attack') in ('release', 'release_key') and not include_release:
            return
        z = Zone()
        dp = r.get('default_path', '')
        z.path = os.path.normpath(os.path.join(base, dp, r['sample'].replace('\\', '/')))
        if 'key' in r:
            z.lokey = z.hikey = z.root = _key(r['key'])
        else:
            z.lokey = _key(r.get('lokey', '0'))
            z.hikey = _key(r.get('hikey', '127'))
            # SFZ default: pitch_keycenter=60 (NOT the lowest key). Libraries leave it out exactly where the
            # recording is a C4: Salamander C4 on keys 59-61, Meatbass c4 on 59-65, Black And Green c5 on 58 / 59.
            # Until 2026-11-12 this fell back to lokey and those keys played a semitone (or two) sharp.
            z.root = 60
        if 'pitch_keycenter' in r:
            z.root = _key(r['pitch_keycenter'])
        z.lovel, z.hivel = int(r.get('lovel', 1)), int(r.get('hivel', 127))
        z.seq, z.seq_len = int(r.get('seq_position', 1)), int(r.get('seq_length', 1))
        z.lorand, z.hirand = float(r.get('lorand', 0)), float(r.get('hirand', 1))
        z.gain = 10 ** (float(r.get('volume', 0)) / 20)
        z.tune = float(r.get('tune', 0)) / 100 + float(r.get('transpose', 0))
        z.sw = _key(r['sw_last']) if 'sw_last' in r else None
        z.ops = r
        out.append(z)

    for tok in _tokens(path, defines):
        if tok[0] == 'header':
            name = tok[1]
            if cur is not None:
                flush(cur)
                cur = None
            if name == 'region':
                cur = {}
                for lv in order[:-1]:
                    cur.update(levels[lv])
            elif name in levels:
                levels[name] = {}
                for lv in order[order.index(name) + 1:-1]:   # a new header resets the levels below it
                    levels[lv] = {}
                levels['_cur'] = name
            else:                                            # <curve>, <effect>, <midi>...: not ours
                levels['_ignore'] = {}
                levels['_cur'] = '_ignore'
        else:
            _, k, v = tok
            if cur is not None:
                cur[k] = v
            else:
                lv = levels.get('_cur', 'global')
                levels[lv][k] = v
    flush(cur)
    return [z for z in out if os.path.exists(z.path)]


def _perform(reg, z):
    """Hand a zone's own level / tuning / velocity tracking to the engine region it plays from."""
    ops = getattr(z, 'ops', None) or {}
    reg.gain = getattr(z, 'gain', 1.0)
    c = float(ops.get('tune', 0))
    reg.cents = c if abs(c) <= 100 else 0.0
    if 'amp_veltrack' in ops and float(ops['amp_veltrack']) == 0:
        reg.veltrack = 0.0     # only 'velocity must not change the level' is honoured: elsewhere our gentle
                               # vel_curve already stands in for the library's own velocity curve


def release_zones(sfz_rel, base=None):
    """Only the trigger=release regions of an .sfz (key-off noises), or every region of a release-only map."""
    zs = regions(sfz_rel, include_release=True, base=base)
    rel = [z for z in zs if z.ops.get('trigger', 'attack') in ('release', 'release_key')]
    return rel or zs


class SfzSampler(E.Sampler):
    """engine.Sampler that picks by the SFZ key range, velocity range, keyswitch and round robin."""

    def __init__(self, zones, keyswitch=None, release=None, release_gain=1.0, **kw):
        """release: zones of the library's release noises (trigger=release), release_gain: their level (0-1,
        what the library's release CC would set)."""
        kw.setdefault('vel_curve', 0.6)
        if isinstance(release, (int, float)):   # a number is the sustain release time (engine.Sampler), not release zones
            kw['release'], release = float(release), None   # (2026-11-08: alto_sax() passes release=0.2 and broke after 9a61c1e)
        if keyswitch is not None:
            zones = [z for z in zones if z.sw in (None, keyswitch)]
        if not zones:
            raise ValueError('no zones')
        self.zones = zones
        regs = [E.Region(z.path, z.root) for z in zones]
        for r, z in zip(regs, zones):
            _perform(r, z)
        super().__init__(regs, **kw)
        self._zone_of = {id(r): z for r, z in zip(regs, zones)}
        self._regs = regs
        self._rrs = {}
        self.rng = np.random.default_rng(len(zones))
        self.rel = None
        if release:
            self.rel = SfzSampler(release, kind='oneshot', ring=2.5, vel_curve=kw['vel_curve'])
            self.rel_gain = release_gain

    def render(self, notes, total, cuts=None):
        out = super().render(notes, total, cuts)
        if self.rel is None:
            return out
        rn = []
        for k, nt in enumerate(notes):
            t, dur, note, vel = nt[:4]
            vel = max(1, min(127, int(vel)))
            z = next((z for z in self.rel.zones if z.lokey <= note <= z.hikey and z.lovel <= vel <= z.hivel), None)
            if z is None:
                continue
            end = t + dur
            if cuts is not None and cuts[k] is not None:
                end = min(end, cuts[k])
            held = end - t
            g = self.rel_gain * 10 ** (-float((getattr(z, 'ops', None) or {}).get('rt_decay', 0)) * held / 20)
            rn.append((end, 0.5, note, vel, g * (nt[4] if len(nt) > 4 else 1.0)))
        if rn:
            out += self.rel.render(rn, total)
        return out

    def pick(self, note, vel):
        vel = max(1, min(127, int(vel)))
        cands = [r for r, z in zip(self._regs, self.zones) if z.lokey <= note <= z.hikey and z.lovel <= vel <= z.hivel]
        if not cands:   # outside the mapped keys: nearest root that has this velocity, else nearest root at all
            pool = [r for r, z in zip(self._regs, self.zones) if z.lovel <= vel <= z.hivel] or self._regs
            best = min(abs(r.root - note) for r in pool)
            cands = [r for r in pool if abs(r.root - note) == best]
        if len(cands) > 1:
            zs = [self._zone_of[id(r)] for r in cands]
            if any(z.seq_len > 1 for z in zs) or any(z.hirand - z.lorand < 1 for z in zs):
                k = (cands[0].root, zs[0].lovel)
                i = self._rrs.get(k, 0)
                self._rrs[k] = i + 1
                return cands[i % len(cands)]
            return cands[int(self.rng.integers(len(cands)))]
        return cands[0]


def sfz_sampler(sfz_rel, keyswitch=None, include_release=False, base=None, **kw):
    """A pitched instrument from an .sfz file. kw go to engine.Sampler (kind, ring, release, attack, ...)."""
    return SfzSampler(regions(sfz_rel, include_release, base), keyswitch=keyswitch, **kw)


class Layered:
    """Several samplers played together, e.g. the close and overhead mics of one drum (their round robins stay in
    step because every layer sees the same notes). gains: linear level per layer."""

    def __init__(self, samplers, gains=None):
        self.samplers, self.gains = samplers, gains or [1.0] * len(samplers)

    def render(self, notes, total, cuts=None):
        out = np.zeros((total, 2), np.float32)
        for s, g in zip(self.samplers, self.gains):
            out += (s.render(notes, total) if cuts is None else s.render(notes, total, cuts)) * g
        return out


def sfz_kit(arts, ring=2.5, base=None, choke=(), **kw):
    """Drum kit -> engine.Kit. arts: {'articulation': spec}. Notes carry the articulation name as pitch.
    choke: groups of articulation names that close each other (the hi-hat), see engine.Kit.
    spec: 'map.sfz' | ['close.sfz', 'oh.sfz'] (layered mics) | {'maps': [...], 'gains': [...], 'ring': s, 'semis': n}
    Each map's own key is ignored; recordings play at their recorded pitch (semis transposes)."""
    table = {}
    for name, spec in arts.items():
        if isinstance(spec, str):
            spec = {'maps': [spec]}
        elif isinstance(spec, (list, tuple)):
            spec = {'maps': list(spec)}
        samplers = []
        for rel in spec['maps']:
            zs = regions(rel, base=base)
            if not zs:
                raise FileNotFoundError(f'{name}: no samples found via {rel} (base {base})')
            for z in zs:                  # drums: one key, play every recording at its own pitch
                z.lokey, z.hikey, z.root = 0, 127, 60
            samplers.append(SfzSampler(zs, ring=spec.get('ring', ring), **kw))
        inst = samplers[0] if len(samplers) == 1 and 'gains' not in spec else Layered(samplers, spec.get('gains'))
        table[name] = (inst, spec.get('semis', 0))
    return E.Kit(table, choke=[[a for a in g if a in table] for g in choke])
