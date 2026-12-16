"""Small mechanical helpers for the hand-written monster-band songs (city*_c, 2026-11-16 on).

NOT a band / arranger: no grooves, no bass lines, no voicings live here, on purpose. The user rejected the _town
generator because every song it wrote sounded like the others ("和第 1 关的歌差不多"). Each song writes its own drums,
bass, comping and melodies; this file only has what is the same for every song by definition: note-name
transposition, velocity clipping, a check that every melody bar adds up to the meter, and pedal-down vibes.
"""

NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


def clip(v):
    return max(1, min(127, int(round(v))))


def tr(P, mel, semis):
    """Transpose a melody string by semis (a key change)."""
    if not semis:
        return mel
    out = []
    for tok in mel.split():
        name, dur = tok.rsplit(':', 1)
        if name == '-':
            out.append(tok)
            continue
        m = P.n(name) + semis
        out.append(f'{NAMES[m % 12]}{m // 12 - 1}:{dur}')
    return ' '.join(out)


def check_bars(mels, meter=4):
    """Every melody string must last exactly one bar."""
    for mel in mels:
        tot = sum(float(t.rsplit(':', 1)[1].rstrip('!?*')) for t in mel.split())
        assert abs(tot - meter) < 1e-9, (tot, mel)


def pedal_vibes(S, part='vibes', beats=2.0, top=50):
    """Vibes are played with the pedal down (a short note's damper 'tocks'), soft mallets under velocity 50
    (the top layer clicks; songwriting.md 第八节)."""
    if part in S.parts:
        S.parts[part]['notes'] = [(t, max(d, beats), x, min(v, top)) for t, d, x, v in S.parts[part]['notes']]


def let_ring(S, bar, beats=7.0, skip=('drums', 'brush', 'perc', 'clap', 'radio_h')):
    """The last chord of a song is held (a fermata): every note that starts in `bar` rings at least `beats`
    (the song's tail must be long enough: tail >= beats * spb - one bar). Drums keep their own lengths."""
    lo, hi = bar * S.meter - 0.05, (bar + 1) * S.meter
    for name, p in S.parts.items():
        if name in skip:
            continue
        p['notes'] = [(t, max(d, beats) if lo <= t < hi and not isinstance(x, str) else d, x, v) for t, d, x, v in p['notes']]


def diatonic(P, mel, steps, scale_pcs):
    """Move every note of a melody string by `steps` scale degrees (-2 = a third below, in the key).
    scale_pcs: the key's seven pitch classes, e.g. D major (2, 4, 6, 7, 9, 11, 1)."""
    pcs = sorted(scale_pcs)
    out = []
    for tok in mel.split():
        name, dur = tok.rsplit(':', 1)
        if name == '-':
            out.append(tok)
            continue
        m = P.n(name)
        # nearest scale tone at or below, then walk
        while m % 12 not in pcs:
            m -= 1
        k = steps
        while k:
            m += 1 if k > 0 else -1
            if m % 12 in pcs:
                k += -1 if k > 0 else 1
        out.append(f'{NAMES[m % 12]}{m // 12 - 1}:{dur}')
    return ' '.join(out)


# ---- the player's part (Cat Tower method, 2026-11-16; first used in style_funk.py, user: "对了")
# Every hit the player plays must be a real drum hit in the song: the listen page / game plays the song's own drum at
# that moment (make_written.py stores art + vel per note), never a sound picked at random from an F / J pool.
# catch() adds the kick (J) or snare (F) wherever the written part has a hit the song's drums do not.
CATCH = {'J': ('kick', 'tom_lo', 'tom_hi', 'side'), 'F': ('snare', 'rim', 'flam', 'side')}


def catch(S, player, soft=False, part='drums'):
    d = S.parts[part]['notes']
    for b, pat in player.items():
        k = 4 / len(pat)
        for i, c in enumerate(pat):
            if c not in 'JF':
                continue
            t = b * S.meter + i * k
            if any(abs(x[0] - t) < .06 and x[2] in CATCH[c] and x[3] >= 56 for x in d):
                continue
            on_beat = abs(t - round(t)) < 1e-6
            vj = (92 if on_beat else 84) - (16 if soft else 0)      # hard-only syncopations: a softer kick
            d.append((t, .5, 'kick' if c == 'J' else 'snare', vj if c == 'J' else 98))




def backbeat(S, art='rim', db=3.0, room=0.15, verb=0.05, min_vel=90):
    """The backbeat must CRACK (2026-11-16, user: "整个歌曲节奏感不强"). Measured on the funk (backbeat.py: how far
    each beat jumps out of the gap before it, 1.5-5 kHz, beats found from the downbeats): with a plain snare the
    stems mixed gave 15.9 dB on 2 & 4, no single instrument was to blame (muting any one gained <= 2 dB, drums +4 dB
    only 0.8 dB). Every strong snare (vel >= min_vel: the backbeat and the player's jumps) moves to its own part
    'snare', played as a RIMSHOT (stick on head and rim at once: the pop / funk backbeat), less room, +3 dB:
    stems 27.0 dB, the finished mp3 20.5 / 21.1 dB on beats 2 / 4 (licensed funk songs in the game: 14-41, most
    18-22; the hand-written city2_c without it: 13.7 / 16.0). The kick is untouched. Call it AFTER catch()."""
    import instruments as I
    d = S.parts['drums']['notes']
    back = [n for n in d if n[2] == 'snare' and n[3] >= min_vel]
    S.parts['drums']['notes'] = [n for n in d if not (n[2] == 'snare' and n[3] >= min_vel)]
    S.part('snare', I.virtuosity_kit(room=room), db=db, pan=0, verb=verb)
    S.parts['snare']['notes'] = [(t, du, art, v) for t, du, x, v in back]


# ---- 2026-11-28: the 24 forest / sea / night / castle songs ----
# Their PLAYER used to be one copy-pasted template (J.F.J.F. in almost every bar, catch() then forced a kick on 1 & 3
# and a snare on 2 & 4 into every style). Each song now writes its own section patterns and names its own signature
# drum (KIT): the player's hit IS that drum (a dhol, a surdo, a slap-shoe, a cymbal...), and catch_kit() adds it to the
# song only where the song plays no drum at that moment.
DEFAULTS = {'intro': ['J.......', 'J.......', 'J...J...', 'J...J.J.'],
            'break': ['J.......', 'J.......', 'J...J...', 'J...J.J.'],
            'hits': ['J.....J.....J...'], 'end': ['J.......'], 'boss': ['J.J.J.J.']}
ALIAS = {'ride': 'verse', 'tag': 'chorus', 'victory': 'chorus'}


def player_bars(SEC, pats):
    """{section family: [bar patterns]} -> {bar: pattern}. A family is the section name without its digits (verse2 ->
    verse); its list repeats through every section of that family, so the same part of the song always asks for the
    same rhythm (A A A' B). Missing families fall back to ALIAS (ride -> verse, tag / victory -> chorus), then DEFAULTS."""
    out, k = {}, {}
    for b, s in enumerate(SEC):
        fam = s.rstrip('0123456789')
        lst = pats.get(fam) or pats.get(ALIAS.get(fam, '')) or DEFAULTS.get(fam)
        assert lst, f'no player pattern for section {s}'
        i = k.get(s, 0); k[s] = i + 1
        out[b] = lst[i % len(lst)]
    return out


def by_section(SEC, table):
    """{section name (verse2 ...): [bar patterns]} -> {bar: pattern}. Every section lists one pattern per bar (explicit, nothing inherited)."""
    out, k = {}, {}
    for b, s in enumerate(SEC):
        i = k.get(s, 0); k[s] = i + 1
        assert s in table and i < len(table[s]), (s, i)
        out[b] = table[s][i]
    return out


def catch_kit(S, player, kit, soft=False):
    """kit = {'J': [(part, art), ...], 'F': [...]}: the drums that count as the player's hit; the first one is added
    where none of them is already playing at that moment."""
    def real(part, art):   # 'snare' is made later by backbeat(): before that its rimshots are strong snares in 'drums'
        return ('drums', 'snare') if part == 'snare' and part not in S.parts else (part, art)
    kit = {c: [real(p, a) for p, a in kit[c]] for c in 'JF'}
    for c in 'JF':
        for part, _ in kit[c]:
            assert part in S.parts, (S.id, part)
    for b, pat in player.items():
        k = 4 / len(pat)
        for i, c in enumerate(pat):
            if c not in 'JF':
                continue
            t = b * S.meter + i * k
            ok = {(p, a) for p, a in kit[c]}
            here = [(p, x[2]) for p in {p for p, _ in kit[c]} | {'drums'}
                    for x in S.parts[p]['notes'] if abs(x[0] - t) < .06 and x[3] >= 56 and isinstance(x[2], str)]
            if any(h in ok for h in here):     # only the named drums count: the player's hit must BE this song's drum
                continue
            on_beat = abs(t - round(t)) < 1e-6
            part, art = kit[c][0]
            v = 98 if (part, art) == ('drums', 'snare') else (96 if on_beat else 86) - (14 if soft else 0)   # 98: backbeat() turns it into the rimshot
            S.parts[part]['notes'].append((t, .5, art, v))


# ---- 2026-11-30: the player's drums become a quiet GUIDE in the song (scheme B; Docs/feedback-2026-11-30-root-causes.md section 1)
# Why: catch() / PLAYER_KIT put the same drum under every player note, the game played the same drum again on the key press:
# two identical sounds at the same instant, the press changed the mix by +0.2 dB, and a miss sounded exactly like a hit.
# Now render.py (project.json "player_guide") finds, for every note of the written charts (easy / normal / hard), the song's own
# drum hit it points at (the SAME choice the game's press makes: make_written.drum_at3) and renders those hits as their own layer:
# <id>.mp3 has them `db` dB down (a gain, never a velocity: a velocity would switch the sample layer and change the timbre),
# <id>.full.mp3 / the stems keep them at full level (shop, menu, shop_loops.py). A hit = the drum is full; a miss = only the guide.
# Nothing to do in a song file: render.py calls this for every id that ends in project.json's "suffix" and has PLAYER.
# Switch off for one song with  GUIDE = False  in its module.
def mark_player(S, marks, db):
    """marks: [(part, art, beat)] from make_written.player_marks(module). Tags the song's drum notes (same part, same art, within
    0.06 beat of the player's beat) as the player layer: S.parts[part]['ply'] = {(round(beat, 4), art)}; S.guide_db = db."""
    n = 0
    for part, art, beat in marks:
        if part not in S.parts:
            continue
        keys = S.parts[part].setdefault('ply', set())
        for t, d, x, v in S.parts[part]['notes']:
            if x == art and abs(t - beat) < .06:
                keys.add((round(t, 4), x)); n += 1
    S.guide_db = db
    return n
