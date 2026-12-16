"""Monster Band 风格试写：80 年代合成器流行（synth-pop）— 玩具小镇第 4 关 — 114 BPM, F major (last chorus up to G),
4/4 straight, 81 bars (~2:56).

2026-11-16, the third of the 30 "one style per level" songs (unity-port/Docs/music-styles.md). The user's default taste
says "no 8-bit / synths", but they approved this style in the table, so this is the WARM side of 80s synth-pop: a
toy town glowing at night. Soft detuned saws through a low-pass that opens a little on each note (an analog
polysynth), never a bare square wave; no chiptune bleeps.

  * THE SYNTHS are made here, not sampled (no CC0 synth recording in libs/, and GM synths are one dead layer):
    `Synth` below is a tiny subtractive synth in numpy - band-limited (polyBLEP) saw / square oscillators, detuned
    voices split left / right (the chorus width of a Juno), a 12 dB low-pass whose cutoff follows velocity and an
    envelope that closes fast (the "pluck"), an ADSR, delayed vibrato on the lead. Four voices: an 8th-note bass, a
    16th-note arpeggio, a slow pad, a lead.
  * THE GROOVE (first 5 seconds): four-on-the-floor kick, straight 8th synth bass on the root, the 16th arpeggio,
    the 2 & 4 backbeat as a rimshot (`_hand.backbeat`) with hand claps on top in the chorus.
  * THE HOOK (chorus): a singable synth lead, a real glockenspiel twinkling an octave up (the fairy-tale part); the
    glockenspiel answers in the hook's gaps. The last chorus goes up a whole step (F -> G), the 80s way.
  * Drums: Virtuosity kit (CC0), VCSL claps (CC0), VSCO glockenspiel (CC0). No flute / clarinet, no brass, no sax,
    no bowed strings. No credits needed.

  bars   section     lvl  what happens
  0-3    intro        0   arp alone + soft four-on-the-floor kick, bass from bar 1, hats + pad from bar 2, glock
  4-7    groove       1   THE groove: kick 4, rimshot 2 & 4, hats, bass 8ths, arp, pad
  8-15   verse        1   synth lead (low, calm), arp lighter
  16-19  pre          1   rising long notes (D E F G) over Gm7 Am7 Bbmaj7 C, snare 8ths in the last bar
  20-27  chorus       2   hook: lead + glock, claps, pad up
  28-31  inter        1   groove + glock riff
  32-39  verse2       1   lead varied
  40-43  pre2         1
  44-51  chorus2      2
  52-59  solo         1   lead solo over the verse chords
  60-63  breakdown    0   pad, arp, kick on 1, glock melody
  64-67  build        1   kick 4 again, snare 8ths -> 16ths, chords climb to D7sus (V of G)
  68-75  chorus3      2   hook in G, the biggest
  76-79  tag          2   the hook's last bars, then three band hits
  80     end          2   G6/9 rings

Run:  python3 render.py monster_band/style_synthpop --out out/monster_band
"""
import numpy as np
from scipy.signal import butter, sosfilt
from engine import Song, SR
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, tr, catch, backbeat, by_section
import instruments as I


# ================================================================== a small warm subtractive synth
def _blep(t, dt):
    y = np.zeros_like(t)
    a = t < dt
    x = t[a] / dt[a]
    y[a] = x + x - x * x - 1
    b = t > 1 - dt
    x = (t[b] - 1) / dt[b]
    y[b] = x * x + x + x + 1
    return y


class Synth:
    """notes (t s, dur s, midi, vel) -> stereo. wave 'saw' | 'square' | 'mix'; voices detuned by `detune` cents and
    split left / right; cut = low-pass cutoff (Hz) at velocity 127 with the envelope closed; the filter opens to
    cut * env_cut at the note start and closes with time constant fdecay; ADSR; vib = (cents, Hz, delay s)."""

    def __init__(self, wave='saw', voices=2, detune=8, cut=1200, env_cut=2.5, fdecay=0.2, attack=0.005, decay=0.3,
                 sustain=0.6, release=0.15, sub=0.0, vib=(0, 5.5, 0.3), seed=1):
        self.__dict__.update(dict(wave=wave, voices=voices, detune=detune, cut=cut, env_cut=env_cut, fdecay=fdecay,
                                  attack=attack, decay=decay, sustain=sustain, release=release, sub=sub, vib=vib))
        self.rng = np.random.default_rng(seed)
        self.kind = 'synth'

    def _osc(self, f, n, t):
        cents, hz, d0 = self.vib
        bend = 1.0
        if cents:
            ramp = np.clip((t - d0) / 0.4, 0, 1)
            bend = 2 ** (cents * ramp * np.sin(2 * np.pi * hz * t) / 1200)
        out = []
        for k in range(self.voices):
            det = (k - (self.voices - 1) / 2) * self.detune if self.voices > 1 else 0
            fr = f * 2 ** (det / 1200) * bend * np.ones(n)
            dt = np.minimum(fr / SR, 0.45)
            ph = (np.cumsum(dt) + self.rng.random()) % 1.0
            saw = 2 * ph - 1 - _blep(ph, dt)
            if self.wave == 'saw':
                w = saw
            else:
                sq = np.where(ph < 0.5, 1.0, -1.0) + _blep(ph, dt) - _blep((ph + 0.5) % 1.0, dt)
                w = sq if self.wave == 'square' else 0.6 * saw + 0.4 * sq
            out.append(w)
        return out

    def render(self, notes, total):
        out = np.zeros((total, 2), np.float32)
        for t0, dur, note, vel in notes:
            f = 440.0 * 2 ** ((note - 69) / 12)
            n = int((dur + self.release + 0.02) * SR)
            t = np.arange(n) / SR
            vs = self._osc(f, n, t)
            left = sum(vs[0::2]) / max(1, len(vs[0::2]))
            right = sum(vs[1::2]) / max(1, len(vs[1::2])) if self.voices > 1 else left
            if self.sub:
                s = self.sub * np.sin(2 * np.pi * f / 2 * t)
                left, right = left + s, right + s
            vv = vel / 127
            lo = min(16000, self.cut * (0.45 + 0.55 * vv))
            hi = min(17000, lo * self.env_cut)
            fenv = np.exp(-t / self.fdecay)
            ys = []
            for ch in (left, right):
                dark = sosfilt(butter(2, lo, fs=SR, output='sos'), ch)
                bright = sosfilt(butter(2, hi, fs=SR, output='sos'), ch)
                ys.append(dark + fenv * (bright - dark))
            env = np.ones(n)
            a = max(1, int(self.attack * SR))
            env[:a] = np.linspace(0, 1, a)
            dec = (t >= self.attack)
            env[dec] = self.sustain + (1 - self.sustain) * np.exp(-(t[dec] - self.attack) / max(self.decay, 1e-3))
            r0 = int(dur * SR)
            if r0 < n:
                lvl = env[min(r0, n - 1)]
                env[r0:] = lvl * np.exp(-(t[r0:] - dur) / max(self.release / 3, 1e-3))
            env[-int(0.005 * SR):] *= np.linspace(1, 0, int(0.005 * SR))
            g = vv ** 1.4 * 0.5
            p = int(round(t0 * SR))
            m = min(n, total - p)
            if m <= 0:
                continue
            out[p:p + m, 0] += (ys[0][:m] * env[:m] * g).astype(np.float32)
            out[p:p + m, 1] += (ys[1][:m] * env[:m] * g).astype(np.float32)
        return out


# ================================================================== the plan
BPM = 114
VERSE_CH = ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'Gm', 'C']
CHORUS = ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'C']
CHORUS_G = ['G', 'D', 'Em', 'C', 'G', 'D', 'C', 'D']
PRE = ['Gm7', 'Am7', 'Bbmaj7', 'C']
PLAN = ([('intro', c) for c in ['F', 'C', 'Dm', 'Bb']]
        + [('groove', c) for c in ['F', 'C', 'Dm', 'Bb']]
        + [('verse', c) for c in VERSE_CH]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('inter', c) for c in ['F', 'C', 'Dm', 'Bb']]
        + [('verse2', c) for c in VERSE_CH]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('solo', c) for c in VERSE_CH]
        + [('breakdown', c) for c in ['Dm', 'Bb', 'F', 'C']]
        + [('build', c) for c in ['Am7', 'Bm7', 'Cmaj7', 'D7sus']]
        + [('chorus3', c) for c in CHORUS_G]
        + [('tag', c) for c in ['G', 'D', 'C', 'G']]
        + [('end', 'G69')])
LEVEL = {'intro': 0, 'groove': 1, 'verse': 1, 'pre': 1, 'chorus': 2, 'inter': 1, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'solo': 1, 'breakdown': 0, 'build': 1, 'chorus3': 2, 'tag': 2, 'end': 2}
N = len(PLAN)
assert N == 81, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
LEAD = {'intro': 'arp', 'groove': 'arp', 'verse': 'lead', 'pre': 'lead', 'chorus': 'lead', 'inter': 'glock',
        'verse2': 'lead', 'pre2': 'lead', 'chorus2': 'lead', 'solo': 'lead', 'breakdown': 'glock', 'build': 'drums',
        'chorus3': 'lead', 'tag': 'lead', 'end': 'lead'}

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('city4-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Toy Town Neon')
P = Pen(S, 1416)
F.add_band(S, P)
S.dyn[0] = -4.5                     # v2: at -3 the quiet bars sat only 4.1 dB under the verse (target 5-7)
S.dyn[1] = -3.2                     # v2: verse vs chorus was 2.6 dB (target 3-4)
S.part('sbass', Synth('mix', voices=1, cut=520, env_cut=3.2, fdecay=0.09, attack=0.003, decay=0.18, sustain=0.65,
                      release=0.05, sub=0.55, seed=3), db=-1, pan=0, verb=0.02, hp=32, peq=[(900, -2, 1.0)])
S.part('arp', Synth('saw', voices=2, detune=7, cut=1500, env_cut=2.6, fdecay=0.07, attack=0.002, decay=0.12,
                    sustain=0.25, release=0.10, seed=5), db=-15, pan=0.0, verb=0.30, hp=260, lp=6500,
       peq=[(1000, -2, 1.0), (3200, -3, 1.0)])
S.part('pad', Synth('saw', voices=4, detune=14, cut=1100, env_cut=1.3, fdecay=0.9, attack=0.32, decay=0.6,
                    sustain=0.85, release=0.8, seed=7), db=-15, pan=0, verb=0.40, hp=180, lp=4500, peq=[(900, -2.5, 0.9)])
S.part('lead', Synth('mix', voices=2, detune=5, cut=1700, env_cut=2.0, fdecay=0.22, attack=0.015, decay=0.35,
                     sustain=0.75, release=0.22, vib=(14, 5.4, 0.28), seed=9), db=-8, pan=0.05, verb=0.32, hp=200,
       lp=7000, peq=[(1000, -2, 1.0), (3000, -3, 1.0)])
S.part('glock', I.glock(), db=-17, pan=0.30, verb=0.32, lp=9000, peq=[(3000, -3, 1.0)])
S.part('clap', I.vcsl_perc(), db=-19, pan=-0.15, verb=0.18)
for k, f in (('sbass', 'tight'), ('arp', 'tight'), ('pad', 'pluck'), ('lead', 'lead'), ('clap', 'tight')):
    P.feel[k] = f
n = P.n

# ------------------------------------------------------------------ tunes (one bar per string)
HOOK = ['A4:.5 C5:.5 -:.25 C5:.25 D5:.5 C5:1 A4:1',          # F     "na-na · na-NA na"
        'G4:.5 A4:.5 G4:1 -:2',                              # C     gap: the glock answers
        'A4:.5 C5:.5 -:.25 C5:.25 D5:.5 F5:1 E5:1',          # Dm
        'D5:1.5 C5:.5 A4:1 -:1',                             # Bb
        'A4:.5 C5:.5 -:.25 C5:.25 D5:.5 C5:1 F5:1',          # F
        'G5:1 E5:.5 C5:.5 D5:1 E5:1',                        # C     the high point
        'F5:1.5 D5:.5 C5:1 Bb4:.5 A4:.5',                    # Bb
        'G4:2 -:1 A4:.5 C5:.5']                              # C     pickup
ANSWER = '-:2 C6:.5 E6:.5 G6:1'
VMEL = ['D4:.5 F4:.5 A4:.5 -:.5 A4:.5 G4:.5 F4:1', 'F4:1.5 D4:.5 -:2', 'C4:.5 F4:.5 A4:.5 -:.5 A4:.5 C5:.5 A4:1',
        'G4:2 -:2', 'D4:.5 F4:.5 A4:.5 -:.5 D5:.5 C5:.5 A4:1', 'Bb4:1 A4:.5 F4:.5 D4:1 -:1',
        'G4:.5 Bb4:.5 D5:.5 -:.5 C5:.5 Bb4:.5 A4:.5 G4:.5', 'G4:2 E4:1 -:1']
VMEL2 = VMEL[:4] + ['F4:.5 A4:.5 D5:.5 -:.5 F5:.5 E5:.5 D5:1', 'D5:1 C5:.5 Bb4:.5 F4:1 -:1',
                    'G4:.5 Bb4:.5 D5:.5 F5:.5 E5:.5 D5:.5 C5:1', 'C5:2 -:2']
PREMEL = ['D5:3 -:1', 'E5:3 -:1', 'F5:3 -:1', 'G5:2 E5:1 -:1']
SOLO = ['D5:.25 F5:.25 A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 -:1', 'F5:1 D5:.5 Bb4:.5 C5:1 D5:1',
        'C5:.25 F5:.25 A5:.5 G5:.5 F5:.5 C6:1 A5:1', 'G5:1.5 E5:.5 G5:1 C6:1',
        'A5:.5 F5:.5 D5:.5 F5:.5 A5:.5 D6:.5 C6:1', 'Bb5:1 A5:.5 F5:.5 D5:1 F5:1',
        'G5:.25 A5:.25 Bb5:.5 D6:.5 C6:.5 Bb5:.5 A5:.5 G5:1', 'E5:1 G5:1 C6:2']
GLOCK_BD = ['A5:1 C6:1 D6:2', 'D6:1 C6:1 Bb5:2', 'A5:1 C6:1 F6:2', 'E6:2 -:2']
GLOCK_RIFF = ['-:2 A5:.5 C6:.5 F6:1', '-:2 G5:.5 C6:.5 E6:1', '-:2 A5:.5 D6:.5 F6:1', '-:2 F5:.5 Bb5:.5 D6:1']
check_bars(HOOK + VMEL + VMEL2 + PREMEL + SOLO + GLOCK_BD + GLOCK_RIFF + [ANSWER])


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ------------------------------------------------------------------ drums
def kit(b, kind, pos, v=0, crash=0, fill=False):
    r = P.r
    ev = []

    def at(s, d, a, vel):
        ev.append((s / 4, d, a, clip(vel + v)))
    if kind in ('four', 'verse'):
        big = kind == 'four'
        for k, kv in enumerate((114, 98, 104, 98) if big else (104, 88, 94, 88)):
            at(k * 4, .5, 'kick', kv)
        at(4, .5, 'snare', 106 if big else 96); at(12, .5, 'snare', 110 if big else 98)
        for s in range(0, 16, 2):
            if fill and s >= 12:
                continue
            if big and s % 4 == 2 and pos == 3 and s == 14:
                at(s, .5, 'hh_open', 60)
                continue
            at(s, .25, 'hh', (66 if s % 4 == 0 else 54) - (0 if big else 8) + r.randint(-3, 3))
        if big:
            for s in (1, 5, 9, 13):
                if not (fill and s >= 12):
                    at(s + 2, .25, 'hh', 30 + r.randint(-3, 3))
    elif kind == 'quiet':
        at(0, .5, 'kick', 96)
        at(4, .25, 'hh_foot', 52); at(12, .25, 'hh_foot', 56)
    elif kind == 'intro':
        for k in range(4):
            at(k * 4, .5, 'kick', (90 if k == 0 else 76) + pos * 4)
        if pos >= 2:
            for s in range(0, 16, 2):
                at(s, .25, 'hh', (58 if s % 4 == 0 else 46) + r.randint(-3, 3))
    elif kind == 'build':
        for k in range(4):
            at(k * 4, .5, 'kick', 100 if k == 0 else 90)
        step = 2 if pos < 2 else 1
        kk = 16 // step
        for j in range(kk):
            at(j * step, .25, 'snare', 40 + pos * 13 + 14 * j / kk)
    if fill:
        at(12, .25, 'snare', 80); at(13, .25, 'tom_hi', 90); at(14, .25, 'tom_lo', 96); at(15, .25, 'tom_lo', 100)
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


# ------------------------------------------------------------------ synths
def sbass(b, sym, kind, pos=0, v=0):
    r = root(sym, lo=29)
    if kind == 'eighths':
        ev = [(j * .5, .38, r, (102 if j == 0 else 92 if j % 2 == 0 else 72)) for j in range(8)]
        if pos == 3:
            ev[6] = (3, .38, r + 7, 88); ev[7] = (3.5, .38, r + 12, 80)
    elif kind == 'verse':
        ev = [(j * .5, .38, r, (94 if j == 0 else 82 if j % 2 == 0 else 64)) for j in range(8)]
    elif kind == 'long':
        ev = [(0, 3.6, r, 80)]
    elif kind == 'intro':
        ev = [(j * .5, .38, r, (90 if j == 0 else 78 if j % 2 == 0 else 58)) for j in range(8)]
    P.raw('sbass', [(t, d, x, clip(vv + v)) for t, d, x, vv in ev], b)


ARP_ORDER = [0, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3]


def arp(b, sym, v=0, lo=60, rate=16):
    ch = voice(sym, lo)
    tones = (ch + [x + 12 for x in ch])[:5]
    ev = []
    for s in range(0, 16, 16 // rate):
        acc = 76 if s % 4 == 0 else 62 if s % 2 == 0 else 50
        ev.append((s / 4, .22, tones[ARP_ORDER[s] % len(tones)], clip(acc + v + P.r.randint(-3, 3))))
    P.raw('arp', ev, b)


def pad(b, sym, v=0):
    P.raw('pad', [(k * .01, 3.9, x, clip(66 + v)) for k, x in enumerate(voice(sym, 55))], b)


def clap(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(80 + v + P.r.randint(-3, 3))), (3, .5, 'clap', clip(84 + v + P.r.randint(-3, 3)))], b)


# ================================================================== the song
for i in range(4):                      # intro 0-3
    b = i
    kit(b, 'intro', i)
    arp(b, CH[b], v=-12 + i * 3)
    if i >= 1:
        sbass(b, CH[b], 'intro', i, v=-10 + i * 3)
    if i >= 2:
        pad(b, CH[b], v=-12)
    if i in (1, 3):
        P.add('glock', GLOCK_RIFF[i], b, vel=58)
P.raw('drums', [(3 + j * .25, .25, 'snare', 34 + j * 12) for j in range(4)], 3)

for i in range(4):                      # groove 4-7
    b = 4 + i
    kit(b, 'four', i, v=-4, crash=96 if i == 0 else 0, fill=i == 3)
    sbass(b, CH[b], 'eighths', i, v=-4)
    arp(b, CH[b], v=-2)
    pad(b, CH[b], v=-8)


def verse(b0, mel):
    for i in range(8):
        b = b0 + i
        kit(b, 'verse', i % 4, fill=i == 7)
        sbass(b, CH[b], 'verse', i % 4)
        arp(b, CH[b], v=-14, rate=8)
        pad(b, CH[b], v=-10)
        P.add('lead', mel[i], b, vel=70 if i < 4 else 76)


def pre(b0):
    for i in range(4):
        b = b0 + i
        kit(b, 'verse', i, v=2 + i * 2, fill=False)
        if i == 3:
            P.raw('drums', [(2 + j * .5, .25, 'snare', 50 + j * 10) for j in range(4)], b)
        sbass(b, CH[b], 'eighths', i, v=-6 + i * 2)
        arp(b, CH[b], v=-8 + i * 3)
        pad(b, CH[b], v=-6 + i * 2)
        P.add('lead', PREMEL[i], b, vel=74 + i * 3)


def chorus(b0, semis=0, big=0):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'four', i % 4, v=big, crash=(104 + big) if i in (0, 4) else 0, fill=i == 7)
        sbass(b, sym, 'eighths', i % 4, v=big)
        arp(b, sym, v=-4 + big)
        pad(b, sym, v=-2 + big)
        clap(b, v=big)
        h = tr(P, HOOK[i], semis)
        P.add('lead', h, b, vel=86 + big)
        P.add('glock', h, b, vel=56 + big, octave=1)
        if i == 1:
            P.add('glock', tr(P, ANSWER, semis), b, vel=62 + big)


verse(8, VMEL)
pre(16)
chorus(20)
for i in range(4):                      # inter 28-31
    b = 28 + i
    kit(b, 'four', i, v=-4, fill=i == 3)
    sbass(b, CH[b], 'eighths', i, v=-4)
    arp(b, CH[b], v=0)
    pad(b, CH[b], v=-8)
    P.add('glock', GLOCK_RIFF[i], b, vel=66)
verse(32, VMEL2)
pre(40)
chorus(44, big=3)
for i in range(8):                      # solo 52-59
    b = 52 + i
    kit(b, 'four', i % 4, v=-3, fill=i == 7)
    sbass(b, CH[b], 'eighths', i % 4, v=-3)
    arp(b, CH[b], v=-10, rate=8)
    pad(b, CH[b], v=-8)
    P.add('lead', SOLO[i], b, vel=80 + (i // 4) * 4)
for i in range(4):                      # breakdown 60-63
    b = 60 + i
    kit(b, 'quiet', i)
    sbass(b, CH[b], 'long')
    arp(b, CH[b], v=-10 - i)
    pad(b, CH[b], v=-4)
    P.add('glock', GLOCK_BD[i], b, vel=64)
for i in range(4):                      # build 64-67
    b = 64 + i
    kit(b, 'build', i)
    sbass(b, CH[b], 'eighths', i, v=-6 + i * 3)
    arp(b, CH[b], v=-8 + i * 4)
    pad(b, CH[b], v=-6 + i * 3)
    clap(b, v=-10 + i * 4)
chorus(68, semis=2, big=6)
for i in range(3):                      # tag 76-78: the hook's bars 5-7 in G
    b = 76 + i
    k = 4 + i
    kit(b, 'four', i, v=6, crash=110 if i == 0 else 0)
    sbass(b, CH[b], 'eighths', i, v=6)
    arp(b, CH[b], v=2)
    pad(b, CH[b], v=2)
    clap(b, v=6)
    h = tr(P, HOOK[k], 2)
    P.add('lead', h, b, vel=92)
    P.add('glock', h, b, vel=64, octave=1)
for beat, vv in ((0, 100), (1.5, 104), (3, 112)):   # bar 79: three band hits
    P.raw('drums', [(beat, .5, 'kick', min(127, vv + 10)), (beat, .5, 'snare', vv)], 79)
    P.raw('sbass', [(beat, .4, root('G', lo=29), vv)], 79)
    P.raw('pad', [(beat, .4, x, vv - 20) for x in voice('G', 55)], 79)
    P.raw('clap', [(beat, .5, 'clap', vv - 16)], 79)
P.raw('drums', [(3, 1, 'crash', 112)], 79)
P.raw('drums', [(0, 1, 'crash', 108), (0, .5, 'kick', 112)], 80)     # bar 80: the last chord rings
P.raw('sbass', [(0, 3.5, root('G', lo=29), 96)], 80)
P.raw('pad', [(k * .02, 3.8, x, 80) for k, x in enumerate(voice('G69', 55))], 80)
P.raw('lead', [(0, 3.5, n('G5'), 86)], 80)
P.raw('glock', [(k * .06, 3, x, 62) for k, x in enumerate([n('G6'), n('B6'), n('D7'), n('G7')])], 80)

# ------------------------------------------------------------------ phrasing
for a, b in ((8, 16), (32, 40)):
    F.arch(S, ['lead'], a, b, 4, depth=8)
for a, b in ((20, 28), (44, 52), (68, 76)):
    F.arch(S, ['lead', 'glock', 'pad'], a, b, 4, depth=7)
F.arch(S, ['lead'], 52, 60, 4, depth=8)
F.hairpin(S, ['drums', 'sbass', 'arp', 'clap'], 64, 68, -6, 8)
F.hairpin(S, ['lead', 'pad'], 16, 20, -4, 6)
F.hairpin(S, ['lead', 'pad'], 40, 44, -4, 6)
let_ring(S, N - 1, 7.0)

# ================================================================== the player's part (written with the song)
# J = hit (the four-on-the-floor kick), F = jump (the 2 & 4 rimshot, and the hook's long notes). At 114 BPM a jump
# needs ~0.50 s of air: after F nothing until the next beat. Phrases A A A' B; the chorus follows the hook.
GROOVE = ['J.F.J.F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F.J.JJ']
VERSE = ['J.F...F.', 'J.F...F.', 'J.F.J.F.', 'J.F.JJF.', 'J.F...F.', 'J.F...F.', 'J.F.J.F.', 'J.F.J.JJ']
PREP = ['J.J.J.J.', 'J.J.J.J.', 'J.F.J.F.', 'J.F.JJJJ']
CHORUS_P = ['JJ.JF.F.', 'JJF.JJJ.', 'JJ.JF.F.', 'J..JF.F.', 'JJ.JF.F.', 'J.JJF.F.', 'J..JF.JJ', 'J.F...JJ']
CHORUS_HARD = ['J.J.JJJ.F...F...', 'J.J.F...J.JJJ.J.', 'J.J.JJJ.F...F...', 'J.J.J.J.F...F...',
               'J.J.JJJ.F...F...', 'J.J.JJJ.F...F...', 'J.J.J.J.F...JJJJ', 'JJJ.F...J.JJJJJJ']
GROOVE_HARD = ['J.JJF...J.J.F...', 'J.JJF...J.J.F...', 'J.JJF...J.JJF...', 'J.JJF...J.JJJJJJ']
VERSE_HARD = ['J.J.F...J...F...', 'J.J.F...J...F...', 'J.JJF...J.J.F...', 'J.JJF...J.JJF...',
              'J.J.F...J...F...', 'J.J.F...J...F...', 'J.JJF...J.J.F...', 'J.JJF...J.JJJJJJ']
PART, HARD = {}, {}


def put(d, b0, pats):
    for i, p in enumerate(pats):
        d[b0 + i] = p


put(PART, 0, ['J...J...', 'J.J.J.J.', 'J.J.J.J.', 'J.F.J.F.'])
put(PART, 4, GROOVE)
put(PART, 8, VERSE)
put(PART, 16, PREP)
put(PART, 20, CHORUS_P)
put(PART, 28, GROOVE)
put(PART, 32, VERSE)
put(PART, 40, PREP)
put(PART, 44, CHORUS_P)
put(PART, 52, GROOVE + GROOVE)
put(PART, 60, ['J.......', 'J.......', 'J...F...', 'J...F...'])
put(PART, 64, ['J.J.J.J.', 'J.J.J.J.', 'JJJJJJJJ', 'JJJJJJF.'])
put(PART, 68, CHORUS_P)
put(PART, 76, CHORUS_P[4:7] + ['J..J..F.', 'J.......'])
for b0, pats in ((4, GROOVE_HARD), (8, VERSE_HARD), (20, CHORUS_HARD), (28, GROOVE_HARD), (32, VERSE_HARD),
                 (44, CHORUS_HARD), (52, GROOVE_HARD + GROOVE_HARD), (68, CHORUS_HARD), (76, CHORUS_HARD[4:7])):
    put(HARD, b0, pats)
# (旧写法：上面的 PART / HARD 已被下面 2026-11-30 的版本取代)
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通 = 正拍骨架 + 每个副歌乐句 1 个切分（只放在歌里真有重音的格）：每小节约 3 下、八分连着最多 3 下、每个乐句末尾留空拍。
# 困难 = 歌里手写的困难型按规则整形（每小节上限、八分连着 ≤ 3、不贴十六分、句尾第 4 拍留空），每个小节都写明（PLAYER_HARD_FULL：不再由机器补点）。
NEW_PLAYER = {
    'intro': ['J...J...', 'J...J...', 'J.F.J...', 'J.F.J.F.'],
    'groove': ['J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'verse': ['J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.'],
    'pre': ['J...J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'inter': ['J.F.J...', 'J.F.J...', 'J.F.J...', 'J.F.J.F.'],
    'verse2': ['J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.'],
    'pre2': ['J...J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus2': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'solo': ['J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.'],
    'breakdown': ['J.......', 'J.......', 'J...F...', 'J...F...'],
    'build': ['J...J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus3': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'tag': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J..J..F.'],
    'end': ['J.......'],
}
NEW_HARD = {
    'intro': ['J.......J.......', 'J.......J.......', 'J...F...J.......', 'J...F...J...F...'],
    'groove': ['J.J.F...J.J.....', 'J.J.F...J.J.....', 'J.J.F...J.J.....', 'J.J.F...J.J.F...'],
    'verse': ['J.J.F...........', 'J.J.F.......F...', 'J.J.F...........', 'J.J.F...J.J.F...', 'J.J.F...........', 'J.J.F.......F...', 'J.J.F...........', 'J.J.F...J.J.F...'],
    'pre': ['J.......J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.J.F...'],
    'chorus': ['J.J.F...J.......', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...', 'J.J.F...J.......', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'inter': ['J.J.F...J.J.....', 'J.J.F...J.J.....', 'J.J.F...J.J.....', 'J.J.F...J.J.F...'],
    'verse2': ['J.J.F...........', 'J.J.F.......F...', 'J.J.F...........', 'J.J.F...J.J.F...', 'J.J.F...........', 'J.J.F.......F...', 'J.J.F...........', 'J.J.F...J.J.F...'],
    'pre2': ['J.......J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.J.F...'],
    'chorus2': ['J.J.F...J.......', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...', 'J.J.F...J.......', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'solo': ['J.J.F...........', 'J.J.F.......F...', 'J.J.F...J.J.....', 'J.J.F...J.J.F...', 'J.J.F...........', 'J.J.F.......F...', 'J.J.F...J.J.....', 'J.J.F...J.J.F...'],
    'breakdown': ['J...............', 'J...............', 'J.......F.......', 'J.......F.......'],
    'build': ['J.......J.......', 'J...F...J.......', 'J.J.F...J.J.F...', 'J.J.F...J.J.F...'],
    'chorus3': ['J.J.F...J.......', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...', 'J.J.F...J.......', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'tag': ['J.J.F...J.......', 'J.J.F...J...F...', 'J...J.J.J.......', 'J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {28: 'banner', 35: 'box', 40: 'windup', 48: 'banner', 55: 'box', 64: 'windup'}
assert sorted(PLAYER) == list(range(N)), 'every bar needs a player pattern'

catch(S, PLAYER)
catch(S, PLAYER_HARD, soft=True)
backbeat(S)
F.finish(S)
