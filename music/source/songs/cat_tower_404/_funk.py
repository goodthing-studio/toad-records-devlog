"""Shared 404-chapter writing (Cat Tower 404, the apartment prologue), v2 2026-11-08: a warm soul / funk band
with NO brass. The user, after hearing v1: trumpets, trombones, tubas, every horn sound is harsh; no long bowed
cello; and "the dynamics are dead" - v1 wrote everything at velocity 66-96, so the soft recordings of our
multi-layer libraries were never heard and every instrument kept one tone all song.

  drums    Virtuosity Drums (sticks, light jazz-club kit) + Swirly Drums (brushes) for the quiet parts
  bass     Black And Blue 'dark black' electric bass + its muted ghost notes
  ep       Wurlitzer EP200 (Greg Sullivan, CC BY 3.0 -> render.py writes <id>.credits.txt); no CC0 EP exists yet
  piano    Salamander grand (public domain)
  guitar   Black And Green hollow-body: muted 'chicken scratch', clean chords (gtr_c), clean melody guitar (gtr_m)
  winds    VSCO-2 flute and clarinet, legato (flute / clar) and staccato (flute_s / clar_s); a little bassoon
           staccato (bsn_s) under the section hits. wind() sends short notes before a rest to the staccato
           recording, the rest to the legato one: articulation changes inside a line, like a player's tongue.
  mallets  VCSL soft-mallet vibraphone, marimba
  perc     VCSL shaker, tambourine, claps, triangle

DYNAMICS. Velocity picks the recording, not just the volume: write it across the WHOLE range below, quiet
passages in the bottom layers (a rounder, darker tone), choruses and accents in the top ones.
  library            layers (velocity)                                  quiet   verse   chorus  accent
  Wurlitzer          1-37 | 38-65 | 66-89 | 90-127                      25-45   50-75   72-100  105-118
  electric bass      1-40 | 41-70 | 71-100 | 101-127 (ghost 1-63|64-)   35-60   62-92   85-112  112-124
  clean guitar       1-42 | 43-84 | 85-127                              30-45   45-75   70-95
  flute / clarinet   legato <43 | 43-85 | 86+ ; flute stac 4 layers      30-55   50-80   75-100  100-112
  vibes / bassoon    <64 | 64+       marimba <43 | 43-85 | 86+
  Virtuosity kick    1-31 | 32-63 | 64-95 | 96-127; snare 36 hits sorted by strength (ghosts 10-30)
  Swirly (brushes)   6-22 layers per drum (hat foot 6)
Then hairpin() (crescendo / diminuendo over a passage) and arch() (each phrase grows to ~60 % and relaxes at
its end) shape what was written. Grooves change inside a phrase: kit_bar(pos=...) moves ghost notes, kick
pickups and open hats bar by bar and ends phrases with a fill; nothing is a copied bar.

Chords are symbols ('Fmaj7', 'Em7', 'C7sus', 'Bbm6', 'C/Bb'); voice() gives the keys voicing, root() the bass
note. The beats the chart uses always carry the low end (kick + bass) or a backbeat.
"""
import math
import sfz
import instruments as I
import master
import rooms

EP = 'wurli'

PC = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8,
      'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
QUAL = {'': [0, 4, 7], 'm': [0, 3, 7], 'maj7': [0, 4, 7, 11], 'maj9': [0, 4, 11, 14], '6': [0, 4, 7, 9],
        'm6': [0, 3, 7, 9], '69': [0, 4, 9, 14], '7': [0, 4, 7, 10], '9': [0, 4, 10, 14], '13': [0, 4, 10, 21],
        'm7': [0, 3, 7, 10], 'm9': [0, 3, 10, 14], 'm11': [0, 3, 10, 17], '7sus': [0, 5, 7, 10], '9sus': [0, 5, 10, 14],
        'm7b5': [0, 3, 6, 10], 'dim7': [0, 3, 6, 9], 'dim': [0, 3, 6], '7b9': [0, 4, 10, 13], '7#9': [0, 4, 10, 15],
        'aug': [0, 4, 8], '7#5': [0, 4, 8, 10], 'mmaj7': [0, 3, 7, 11], 'add9': [0, 4, 7, 14], 'sus': [0, 5, 7],
        'maj7#11': [0, 4, 11, 18]}


def parse(sym):
    head, _, slash = sym.partition('/')
    r = head[:2] if len(head) > 1 and head[1] in 'b#' else head[:1]
    q = head[len(r):]
    return PC[r], QUAL[q], (PC[slash] if slash else None)


def root(sym, lo=28):
    """Bass note (MIDI) in [lo, lo + 12): the slash bass if there is one."""
    r, _, sl = parse(sym)
    pc = r if sl is None else sl
    return lo + (pc - lo) % 12


def voice(sym, lo=53, top=None):
    """Close keys voicing in [lo, lo + 14): chord tones above the root (rootless when there are four or more),
    sorted. top=True adds the highest tone an octave up (for a brighter chorus)."""
    r, iv, _ = parse(sym)
    tones = iv[1:] if len(iv) >= 4 else iv
    out = sorted(lo + (r + i - lo) % 12 for i in tones)
    for k in range(1, len(out)):                    # spread a semitone cluster: lift the upper note an octave
        if out[k] - out[k - 1] == 1:
            out[k] += 12
    out = sorted(out)
    if top:
        out.append(out[0] + 12)
    return out


def tones(sym):
    r, iv, _ = parse(sym)
    return [(r + i) % 12 for i in iv]


def near(pc, ref):
    """MIDI note of pitch class pc nearest to ref."""
    d = (pc - ref) % 12
    return ref + d if d <= 6 else ref + d - 12


MARIMBA_TOP = 84   # the marimba's loudest recording (86+) is a hard 'clack': stay in the middle layer
TARGET_LUFS = -16.0  # v3: the licensed funk songs in the game sit at -11.5 ... -20.5 (median about -16.8); at -14 the
                     # limiter flattened every peak and the mix felt 'over-exposed'


def look():
    """The 404 room and mastering, v3 (2026-11-08, after "too harsh, too exposed, like an over-exposed photo"):
    a little more hall behind the small room (depth), gentle glue, light tape, no high shelf, -16 LUFS."""
    ir = rooms.blend(rooms.ir('Small Drum Room'), rooms.ir('Scala Milan Opera Hall', predelay=0.014), 0.42)
    chain = master.chain(glue=1.5, tape=0.2, warmth=0.8, air=0.0, width=1.06)

    def run(mix):      # a wide, shallow dip around 1 kHz: measured, the band that made v2 'boxy and in your face'
        import engine as E
        return chain(E.peaking(mix, 1000, -2.5, 0.7))
    return ir, {'master': run, 'target_lufs': TARGET_LUFS, 'shelf': (8000, 1.5)}


def finish(S):
    """Last step of every 404 song: keep the marimba out of its hard layer."""
    if 'marimba' in S.parts:
        S.parts['marimba']['notes'] = [(t, d, x, min(MARIMBA_TOP, v)) for t, d, x, v in S.parts['marimba']['notes']]


def clip(v):
    return max(1, min(127, int(round(v))))


def ep():
    if EP == 'piano':
        return I.grand_piano()
    return sfz.sfz_sampler('GregSullivan-EPianos/Wurlitzer EP200/Wurlitzer EP200.sfz', kind='oneshot', ring=4.0,
                           damp=1.1, vel_curve=0.6)


def add_band(S, P):
    S.dyn = {0: -5.0, 1: -2.5, 2: 0.0}
    S.master_presence = -0.5          # the 3.3 kHz dip: v3 is already darker than the reference songs there
    # v3 mix: v2 had 4-8 dB more 0.5-2 kHz than the game's licensed songs (keys, flute, clarinet and melody
    # guitar all in the same octave, all up front). The mid instruments step back and get more room; the
    # 'box' around 700-900 Hz is taken out of the keys; kick and bass carry more of the weight.
    S.part('drums', I.virtuosity_kit(), db=0, pan=0, verb=0.10)
    S.part('brush', I.swirly_kit(), db=-1, pan=0, verb=0.16)
    S.part('bass', I.electric_bass(), db=0.5, pan=0, verb=0.03, hp=30, peq=[(900, -2, 1.0)])
    S.part('ghost', I.electric_bass(ghost=True), db=-10, pan=0, verb=0.03, hp=30)
    S.part('ep', ep(), db=-7.5, pan=-0.24, verb=0.28, hp=140, peq=[(800, -3, 0.9), (3000, -2, 1.0)])
    S.part('piano', I.grand_piano(), db=-8, pan=-0.12, verb=0.28, hp=100, peq=[(800, -2.5, 0.9), (3200, -2, 1.0)])
    S.part('gtr', I.guitar('muted'), db=-15, pan=0.48, verb=0.12, hp=200, peq=[(1000, -2, 1.0), (3500, -3, 1.0)])
    S.part('gtr_c', I.guitar('clean'), db=-14, pan=0.40, verb=0.24, hp=160, peq=[(800, -2, 1.0), (3200, -2, 1.0)])
    S.part('gtr_m', I.guitar('clean'), db=-8.5, pan=0.16, verb=0.30, hp=140, peq=[(800, -2, 1.0), (3200, -2.5, 1.0)])
    # v5 (2026-11-09): the flute was recorded without vibrato; a soul flautist's held notes shimmer (delayed, gentle)
    S.part('flute', I.orch('flute', 'sus', vibrato=(8, 5.4, 0.32)), db=-8, pan=0.12, verb=0.38, hp=260,
           peq=[(1000, -2, 0.9), (3000, -2, 1.0)])
    S.part('flute_s', I.orch('flute', 'stac'), db=-11, pan=0.12, verb=0.32, hp=260, peq=[(1000, -2, 0.9), (3000, -2, 1.0)])
    S.part('clar', I.orch('clarinet', 'sus'), db=-8, pan=-0.12, verb=0.34, hp=160, peq=[(900, -2, 0.9), (2600, -2, 1.0)])
    S.part('clar_s', I.orch('clarinet', 'stac'), db=-11, pan=-0.12, verb=0.30, hp=160, peq=[(900, -2, 0.9), (2600, -2, 1.0)])
    S.part('bsn_s', I.orch('bassoon', 'stac'), db=-11, pan=0.22, verb=0.24, hp=60)
    S.part('vibes', I.vibraphone('Soft'), db=-9, pan=-0.35, verb=0.36)
    S.part('marimba', I.marimba(), db=-12, pan=0.30, verb=0.24, hp=120)
    S.part('perc', I.vcsl_perc(), db=-11, pan=0.3, verb=0.14)
    P.feel.update(flute='lead', clar='lead', bass='pluck', ghost='pluck', ep='pluck', piano='pluck', gtr='pluck',
                  gtr_c='pluck', gtr_m='pluck', flute_s='pluck', clar_s='pluck', bsn_s='pluck', vibes='pluck',
                  marimba='pluck', brush='tight', drums='tight', perc='tight')


# ------------------------------------------------------------------------------------------------- winds
def split_mel(mel):
    """(staccato line, legato line): a note of half a beat or less that is followed by a rest (or marked '*')
    goes to the staccato recording, every other note to the legato one; each line keeps the other's notes
    as rests, so both stay on the grid."""
    toks = mel.split()
    st, lg = [], []
    for i, tok in enumerate(toks):
        name, dur = tok.rsplit(':', 1)
        star = dur.endswith('*')
        dur = dur.rstrip('*')
        tok = f'{name}:{dur}'
        d = float(dur.rstrip('!?'))
        rest = f'-:{d:g}'
        nxt = toks[i + 1].split(':')[0] if i + 1 < len(toks) else '-'
        if name == '-':
            st.append(tok); lg.append(tok)
        elif star or (d <= 0.5 + 1e-9 and nxt == '-'):
            st.append(tok); lg.append(rest)
        else:
            st.append(rest); lg.append(tok)
    return ' '.join(st), ' '.join(lg)


def wind(P, name, mel, bar, vel, octave=0, legato_only=False):
    """A wind line ('flute' / 'clar'): short detached notes on the staccato recording, the others legato."""
    if legato_only:
        P.add(name, mel.replace('*', ''), bar, vel=vel, octave=octave)
        return
    st, lg = split_mel(mel)
    if any(t.split(':')[0] != '-' for t in st.split()):
        P.add(name + '_s', st, bar, vel=vel + 4, octave=octave)
    if any(t.split(':')[0] != '-' for t in lg.split()):
        P.add(name, lg, bar, vel=vel, octave=octave)


def stab(P, bar, beat, sym, v=88, dur=.3, winds=True, marimba=True):
    """A section hit WITHOUT horns: keys chord, clean-guitar chord, flute + clarinet staccato on the top
    chord tones, bassoon an octave under, marimba on the top note."""
    vs = voice(sym, 62)
    P.raw('ep', [(beat + k * .006, dur + .15, x, v - 4) for k, x in enumerate(voice(sym, 57, top=True))], bar)
    P.raw('gtr_c', [(beat + k * .012, dur + .1, x, v - 10) for k, x in enumerate(voice(sym, 60)[-3:])], bar)
    if winds:
        P.raw('flute_s', [(beat, dur, vs[-1] + 12 if vs[-1] < 69 else vs[-1], v)], bar)
        P.raw('clar_s', [(beat, dur, vs[-2], v - 6)], bar)
        P.raw('bsn_s', [(beat, dur, vs[0] - 12, v - 8)], bar)
    if marimba:
        P.raw('marimba', [(beat, dur, vs[-1] + 12, min(MARIMBA_TOP, v - 12))], bar)


def hits(P, bar, beats, syms, v=96, dur=.35, kit='drums'):
    """Band stabs (kick + snare, bass, keys, guitar, winds, marimba) on given beats; syms = one chord per beat."""
    for b, sym in zip(beats, syms):
        P.raw(kit, [(b, .5, 'kick', clip(v + 16)), (b, .5, 'snare', clip(v))], bar)
        P.raw('bass', [(b, dur + .1, root(sym), clip(v + 8))], bar)
        stab(P, bar, b, sym, v=v, dur=dur)


# ---------------------------------------------------------------------------------------- shaping
def hairpin(S, parts, a, b, v0, v1, power=1.0):
    """Velocity ramp over bars [a, b): +v0 at bar a growing (or falling) to +v1 at bar b."""
    m = S.meter
    for p in parts:
        out = []
        for t, d, x, v in S.parts[p]['notes']:
            pos = t / m
            if a <= pos < b:
                r = ((pos - a) / (b - a)) ** power
                v = clip(v + v0 + (v1 - v0) * r)
            out.append((t, d, x, v))
        S.parts[p]['notes'] = out


def arch(S, parts, a, b, plen=4, depth=8):
    """Every plen-bar phrase in bars [a, b) breathes: it starts a little under, grows to about 60 % of the
    phrase and relaxes at its end (the last two beats lose another depth / 2)."""
    m = S.meter
    for p in parts:
        out = []
        for t, d, x, v in S.parts[p]['notes']:
            pos = t / m
            if a <= pos < b:
                ph = ((pos - a) % plen) / plen
                dv = depth * (math.sin(math.pi * ph ** 1.3) - 0.35)
                tail = (ph - (1 - 2 / (plen * m))) / (2 / (plen * m))
                if tail > 0:
                    dv -= depth * 0.5 * tail
                v = clip(v + dv)
            out.append((t, d, x, v))
        S.parts[p]['notes'] = out


# ---------------------------------------------------------------------------------------- drums
def _hats16(P, accent='beat', top=90, v=0, skip=()):
    """16th closed hats. accent 'beat': quarters loud, '&' medium, 'e' / 'a' soft and uneven;
    'and': the '&' carries the accent."""
    ev = []
    for j in range(16):
        t = j * .25
        if any(abs(t - s) < 1e-6 for s in skip):
            continue
        if j % 4 == 0:
            vv = (top if j == 0 else top - 12) if accent == 'beat' else top - 26
        elif j % 2 == 0:
            vv = top - 30 if accent == 'beat' else top - 4
        else:
            vv = P.r.randint(18, 40)
        ev.append((t, .25, 'hh', vv + v))
    return ev


def _hats8(P, accent='beat', top=80, v=0, skip=()):
    ev = []
    for j in range(8):
        t = j * .5
        if any(abs(t - s) < 1e-6 for s in skip):
            continue
        if accent == 'beat':
            vv = top if j == 0 else top - 10 if j % 2 == 0 else top - 32 + P.r.randint(-4, 4)
        else:
            vv = top - 26 if j % 2 == 0 else top
        ev.append((t, .5, 'hh', vv + v))
    return ev


def _ghosts(P, ps, lo=12, hi=30):
    return [(p, .25, 'snare', P.r.randint(lo, hi)) for p in ps]


def kit_bar(P, bar, style='funk', pos=0, v=0, fill=None, crash=0, kit='drums', accent='beat', open_and=False, backbeat=0):
    """One bar of sticks. pos = bar index inside its phrase (0-3): the groove changes bar by bar
      0  the plain groove (+ crash if given)
      1  ghost notes move, a kick pickup
      2  an open hat on the '&' of 2 or 4, another kick variation
      3  phrase end: a pickup fill on beat 4 (fill='snare' / 'toms' / 'flam' replaces beats 3-4 instead)
    style:
      funk   kick 1 (+ 'a' of 1, '&' of 3), snare 2 & 4 with ghost notes, 16th hats - THE ONE is the loudest hit
      pop    kick 1, 3 (+ pickups); snare 2 & 4; 8th hats
      light  kick 1 & 3, cross-stick 2 & 4, soft 8th hats
      disco  kick on every beat, snare 2 & 4, closed hat on the beat, OPEN hat on every '&' (open_and)
    v shifts every velocity; backbeat shifts the snare / cross-stick on 2 and 4 only (and the kick on 2 and 4 in disco),
    e.g. -10 when the claps already mark 2 and 4 and THE ONE must stay the strongest hit."""
    r = P.r
    ev = []
    if style == 'funk':
        ev += [(0, .5, 'kick', 122), (2, .5, 'kick', 98), (1, .5, 'snare', 94), (3, .5, 'snare', 94)]
        kick2 = [[(.75, 54), (2.5, 70)], [(.75, 50), (2.75, 66)], [(1.5, 62), (2.5, 74)], [(.75, 56), (2.5, 68)]][pos % 4]
        ev += [(t, .25, 'kick', vv) for t, vv in kick2]
        gh = [[1.75, 2.75, 3.25], [1.25, 1.75, 3.75], [2.25, 2.75, 3.25, 3.5], [1.75, 3.25]][pos % 4]
        ev += _ghosts(P, gh)
        skip = (1.5,) if pos % 4 == 2 else (3.5,) if pos % 4 == 3 else ()
        ev += _hats16(P, accent, 88, skip=skip)
        if pos % 4 == 2:
            ev.append((1.5, .5, 'hh_half', 66))
        if pos % 4 == 3 and not fill:
            ev += [(3.5, .5, 'hh_half', 72), (3.75, .25, 'snare', 64)]
    elif style == 'pop':
        ev += [(0, .5, 'kick', 120), (2, .5, 'kick', 100), (1, .5, 'snare', 92), (3, .5, 'snare', 98)]
        ev += [(t, .25, 'kick', vv) for t, vv in [[(1.5, 70)], [(2.5, 72)], [(1.5, 66), (3.5, 52)], [(2.5, 70)]][pos % 4]]
        ev += _ghosts(P, [[3.75], [1.75], [2.75, 3.25], []][pos % 4], 14, 28)
        ev += _hats8(P, accent, 78, skip=(3.5,) if pos % 4 == 3 else ())
        if pos % 4 == 1:
            ev.append((3.75, .25, 'hh', r.randint(26, 36)))
        if pos % 4 == 3 and not fill:
            ev += [(3.5, .5, 'hh_half', 70), (3.75, .25, 'snare', 58)]
    elif style == 'light':
        ev += [(0, .5, 'kick', 108), (2, .5, 'kick', 96), (1, .5, 'side', 92), (3, .5, 'side', 96)]
        ev += [(t, .25, 'kick', vv) for t, vv in [[], [(1.5, 50)], [(3.5, 46)], [(2.5, 52)]][pos % 4]]
        ev += [(3.75, .25, 'side', r.randint(22, 34))] if pos % 4 in (1, 2) else []
        ev += _hats8(P, accent, 60)
    elif style == 'disco':
        ev += [(k, .5, 'kick', 124 if k == 0 else 96) for k in range(4)]     # four on the floor, THE ONE far on top
        ev += [(1, .5, 'snare', 90), (3, .5, 'snare', 96)]
        ev += [(k, .25, 'hh', 56 if k == 0 else 44) for k in range(4)]
        if open_and:
            ev += [(k + .5, .5, 'hh_half', 90 if k in (1, 2) else 80) for k in range(4)]   # '&' of 2 / 3: the springs
        else:
            ev += [(k + .5, .5, 'hh', 50) for k in range(4)]
        ev += _ghosts(P, [[], [2.75], [1.75, 3.75], [2.25]][pos % 4], 14, 26)
        if pos % 4 == 1:
            ev += [(k + .25, .25, 'hh', r.randint(18, 30)) for k in (1, 3)]
    else:
        raise ValueError(style)
    if fill:
        ev = [e for e in ev if e[0] < 2 - 1e-6]
        if fill == 'snare':           # a real crescendo, 16ths from almost nothing to a full hit
            ev += [(2 + j * .25, .25, 'snare', 30 + j * 11) for j in range(8)] + [(2, .5, 'kick', 96)]
        elif fill == 'toms':
            ev += [(2, .5, 'tom_hi', 90), (2.5, .25, 'tom_hi', 72), (2.75, .25, 'tom_hi', 84), (3, .5, 'tom_lo', 98),
                   (3.5, .25, 'tom_lo', 92), (3.75, .25, 'snare', 108), (2, .5, 'kick', 100), (3, .5, 'kick', 96)]
        elif fill == 'flam':
            ev += [(2, .5, 'kick', 100), (2, .25, 'hh', 70), (2.5, .25, 'snare', 30), (2.75, .25, 'snare', 40),
                   (3, .5, 'flam', 104), (3, .5, 'kick', 96), (3.5, .25, 'snare', 50), (3.75, .25, 'snare', 70)]
        else:
            raise ValueError(fill)
    if crash:
        ev.append((0, 1, 'crash', crash))
    if backbeat:
        bb = lambda t, a: (a in ('snare', 'side') or (style == 'disco' and a == 'kick')) and \
            any(abs(t - x) < 1e-6 for x in (1, 3))
        ev = [(t, d, a, vv + backbeat if bb(t, a) else vv) for t, d, a, vv in ev]
    P.raw(kit, [(t, d, a, clip(vv + v)) for t, d, a, vv in ev], bar)


def brush_bar(P, bar, pos=0, v=0, kick=(0, 2), snare=(1, 3), stir=True, hats=True, foot=True):
    """One bar of brushes (Swirly kit): kick on `kick` beats, brush slaps on `snare` beats, a brush swirl held
    through every 2 bars, 8th hat taps (soft '&'), hat foot on 2 and 4. Varies with pos like kit_bar."""
    r = P.r
    ev = [(k, .5, 'kick', (104 if k == 0 else 88) + r.randint(-3, 3)) for k in kick]
    ev += [(s, .5, 'snare', (64 if s == 1 else 70) + r.randint(-4, 4)) for s in snare]
    if stir and pos % 2 == 0:
        ev.append((0, 8, 'stir', 44 + r.randint(-4, 4)))
    if hats:
        ev += [(j * .5, .5, 'hh', (52 if j % 2 == 0 else 26) + r.randint(-5, 5)) for j in range(8)]
    if foot:
        ev += [(k, .5, 'hh_foot', 56 + r.randint(-4, 4)) for k in (1, 3)]
    extra = [[], [(2.75, .25, 'edge', 30)], [(1.75, .25, 'edge', 26), (3.5, .25, 'snare', 34)],
             [(3, .5, 'dig', 74), (3.75, .25, 'edge', 40)]][pos % 4]
    ev += extra
    P.raw('brush', [(t, d, a, clip(vv + v)) for t, d, a, vv in ev], bar)


# ---------------------------------------------------------------------------------------- bass
def funk_bass(P, bar, chords, nxt, style='funk', v=0, pos=0):
    """chords: 1 or 2 symbols (beats 1 and 3). The note on beat 1 always starts from a quiet bass (the approach
    note before it is a short muted ghost), so the ONE has a clean, strong attack. pos 3 = phrase end: a
    walk-up fill instead of the plain figure on beat 4."""
    c1, c3 = chords[0], chords[-1]
    r1, r3 = root(c1), root(c3)
    end = pos % 4 == 3
    if style == 'funk':
        main = [(0, .7, r1, 116), (1.5, .35, r1 + 12, 76), (2, .5, r3, 98)]
        main += [(3, .25, r3 + 7, 84), (3.25, .25, r3 + 10, 74)] if end else [(3, .35, r3 + 7, 80)]
        gh = [[(.75, .2, r1, 60), (2.75, .2, r3 + 12, 52)], [(.75, .2, r1, 64), (1.25, .2, r1 + 12, 44)],
              [(.75, .2, r1, 58), (2.5, .2, r3 + 12, 56)], [(.75, .2, r1, 62)]][pos % 4]
        gh = gh + [(3.5, .25, root(nxt) - 1, 66)]
    elif style == 'pop':
        main = [(0, .9, r1, 114), (1.5, .4, r1 + 7, 80), (2, .9, r3, 98), (3.5, .4, r3 + 12, 78)]
        if end:
            main[-1:] = [(3, .4, r3 + 7, 82), (3.5, .4, r3 + 10, 76)]
        gh = [[(1, .2, r1 + 12, 52), (3, .2, r3, 48)], [(1, .2, r1 + 12, 48)], [(1, .2, r1 + 12, 54), (2.75, .2, r3, 46)],
              [(1, .2, r1 + 12, 50)]][pos % 4]
    elif style == 'light':
        main = [(0, 1.6, r1, 104), (2, 1.2, r3 if c3 != c1 else r1 + 7, 84)]
        gh = [(1.5, .3, r1 + 12, 40), (3.5, .25, root(nxt) - 1, 46)]
        if end:
            gh = [(1.5, .3, r1 + 12, 40), (3, .3, r1 + 10, 40), (3.5, .25, root(nxt) - 1, 50)]
    elif style == 'disco':     # octave bounce: root on the beat, octave on the '&'
        main = [(k, .4, r1 if k < 2 else r3, 118 if k == 0 else 92) for k in range(4)]
        main += [(k + .5, .3, (r1 if k < 2 else r3) + 12, 92 if k != 1 else 86) for k in range(4)]
        if end:
            main[-1] = (3.5, .3, root(nxt) + 11, 94)
        gh = []
    else:
        raise ValueError(style)
    P.raw('bass', [(t, d, p, clip(vv + v)) for t, d, p, vv in main], bar)
    if gh:
        P.raw('ghost', [(t, d, p, clip(vv + v)) for t, d, p, vv in gh], bar)


# ---------------------------------------------------------------------------------------- keys + guitar
def keys(P, bar, sym, beat, dur, v, lo=55, roll=0.0, top=False, part='ep'):
    P.raw(part, [(beat + k * roll, dur, x, clip(v - (0 if k == 0 else 4))) for k, x in enumerate(voice(sym, lo, top))], bar)


def comp(P, bar, chords, style='funk', v=0, gtr=True, pos=0):
    """Keys + guitar comping that changes inside the phrase.
      funk   keys on 1 (long) / '&' of 2 (short, soft) / 3, a soft push on the 'a' of 4 every other bar;
             guitar 16th chicken-scratch between the beats, its accents move with pos
      light  keys on 1 and 3 (pos 2: a soft '&' of 4 answer); clean guitar 'chuck' on 2 and 4 (gtr=True)
      skank  keys and guitar ONLY on the '&'s (the off-beat chop), the '&' of 4 a little harder"""
    c1, c3 = chords[0], chords[-1]
    if style == 'funk':
        keys(P, bar, c1, 0, .9, 92 + v, lo=57, top=True)
        keys(P, bar, c1, 1.5, .35, 58 + v, lo=57)
        keys(P, bar, c3, 2, .9 if pos % 2 == 0 else .4, 80 + v, lo=57, top=pos % 4 != 1)
        if pos % 4 == 1:
            keys(P, bar, c3, 2.75, .2, 54 + v, lo=57)
        if gtr:
            acc = [(2, 6), (2, 7), (3, 6), (2, 5)][pos % 4]
            for c, t0 in ((c1, 0), (c3, 2)):
                top2 = voice(c, 64)[-2:]
                P.raw('gtr', [(t0 + j * .25, .2, x, (80 if j in acc else 40 + P.r.randint(-6, 6)) + v)
                              for j in (1, 2, 3, 5, 6, 7) for x in top2], bar)
    elif style == 'light':
        keys(P, bar, c1, 0, 1.8, 80 + v, roll=.012)
        keys(P, bar, c3, 2, 1.5, 66 + v)
        if pos % 4 == 2:
            keys(P, bar, c3, 3.5, .4, 44 + v)
        if gtr:          # the soul guitar 'chuck' on 2 and 4: a short muted-ish chord, the backbeat in the middle
            for k, c in ((1, c1), (3, c3)):
                P.raw('gtr_c', [(k + i * .008, .18, x, clip((74 if k == 3 else 70) + v + P.r.randint(-4, 4)))
                                for i, x in enumerate(voice(c, 60)[-3:])], bar)
    elif style == 'skank':
        for k in range(4):
            c = c1 if k < 2 else c3
            kv = (86 if k == 3 else 76) + v
            keys(P, bar, c, k + .5, .28, kv, lo=60)
            if gtr:
                P.raw('gtr', [(k + .5 + i * .006, .22, x, clip(kv + 6)) for i, x in enumerate(voice(c, 64)[-3:])], bar)
    else:
        raise ValueError(style)


def shaker(P, bar, v=0, accent='beat', n=16):
    """Shaker 16ths (or 8ths), alternating down / up strokes. accent 'beat' or 'and'."""
    step = 4 / n
    ev = []
    for j in range(n):
        t = j * step
        on_beat = abs(t % 1) < 1e-6
        on_and = abs(t % 1 - .5) < 1e-6
        if accent == 'beat':
            vv = 62 if on_beat else 44 if on_and else 28
        else:
            vv = 66 if on_and else 40 if on_beat else 26
        ev.append((t, .2, 'shk_dn' if j % 2 == 0 else 'shk_up', max(10, clip(vv + v + P.r.randint(-4, 4)))))
    P.raw('perc', ev, bar)
