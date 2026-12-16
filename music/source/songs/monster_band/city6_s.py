"""Monster Band 风格试写：童话嘻哈（boom-bap）— 玩具小镇第 6 关（番外）— 90 BPM, C major, 4/4, 61 bars (~2:43 + ring).

2026-11-16, 30 songs / one named style each (unity-port/Docs/music-styles.md). Fairy-tale, light, strong beat.
  * THE BEAT (heard from bar 1, ~3 s in): a fat boom-bap kick on 1 and the '&' of 3 (plus the 'a' of 2 every other
    bar), a heavy snare + clap on 2 & 4, straight 8th hats with loose velocities. Beat 1 is always the heaviest.
    Kit: Big Rusty Drums (the punchy one, CC0), close mics + a little overhead, almost dry.
  * THE LOOP: a music box ostinato on every beat over soft piano chord stabs (on 1 and the '&' of 2, like a
    chopped sample), a round finger bass locked to the kick.
  * THE HOOK (chorus): a bouncy music-box tune (the fairy-tale part), a glockenspiel an octave up in the last
    chorus; a soft harmon trumpet answers in bars 2 and 4 (soft brass accents: my "B 版好，留号").
  * "Scratch" chops: stutters of the music box / piano (repeated 16th / 32nd notes, octave flips) at phrase ends and
    in the break. No vocals, no downloads, no flute / clarinet lead, no sax, no bowed strings.
  * Player's part written with the song (PLAYER / PLAYER_HARD, Cat Tower method); catch() + backbeat().

  bars   section     lvl  what happens
  0      intro        0   music box loop alone, a chop at the end
  1-3    intro        0   the beat drops (kick + snare + hats), bass from bar 2
  4-11   verse        1   piano melody (chopped phrases), music box loop, piano stabs, beat
  12-19  hook         2   music box hook, trumpet answers, claps on 2 & 4, crash
  20-23  break        1   beat + bass + chops of the hook (scratch)
  24-31  verse2       1   piano melody varied, up an octave at the end
  32-39  hook2        2   hook again, bigger
  40-43  breakdown    0   music box + bass, kick on 1 only; the beat comes back in bar 43
  44-47  build        1   beat back, snare 8ths in the last bar
  48-55  hook3        2   hook + glockenspiel octave, the biggest
  56-59  outro        1   the loop and the beat, chops
  60     end          2   Cmaj9 rings

Run:  python3 render.py monster_band/style_hiphop --out out/monster_band
"""
from engine import Song
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root, keys
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, by_section
import instruments as I

F.EP = 'piano'
BPM = 90
VERSE_CH = ['Fmaj7', 'Em7', 'Dm7', 'Cmaj7'] * 2
HOOK_CH = ['Fmaj7', 'G', 'Em7', 'Am7', 'Dm7', 'G', 'C', 'C']
PLAN = ([('intro', c) for c in ['Fmaj7', 'Em7', 'Dm7', 'Cmaj7']]
        + [('verse', c) for c in VERSE_CH]
        + [('hook', c) for c in HOOK_CH]
        + [('break', c) for c in ['Fmaj7', 'Em7', 'Dm7', 'G']]
        + [('verse2', c) for c in VERSE_CH]
        + [('hook2', c) for c in HOOK_CH]
        + [('breakdown', c) for c in ['Fmaj7', 'Em7', 'Dm7', 'G']]
        + [('build', c) for c in ['Fmaj7', 'Em7', 'Dm7', 'G']]
        + [('hook3', c) for c in HOOK_CH]
        + [('outro', c) for c in ['Fmaj7', 'Em7', 'Dm7', 'G']]
        + [('end', 'Cmaj7')])
LEVEL = {'intro': 0, 'verse': 1, 'hook': 2, 'break': 1, 'verse2': 1, 'hook2': 2, 'breakdown': 0, 'build': 1,
         'hook3': 2, 'outro': 1, 'end': 2}
N = len(PLAN)
assert N == 61, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]
LEAD = {'intro': 'mbox', 'verse': 'pmel', 'hook': 'mbox', 'break': 'mbox', 'verse2': 'pmel', 'hook2': 'mbox',
        'breakdown': 'mbox', 'build': 'drums', 'hook3': 'mbox', 'outro': 'mbox', 'end': 'piano'}

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('city6-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Toybox Boom-Bap')
P = Pen(S, 6116)
F.add_band(S, P)
S.dyn[0] = -3.0
S.part('drums', I.big_rusty_kit(oh=0.35), db=0, pan=0, verb=0.06)          # punchier than the jazz-club kit
S.part('bass', I.electric_bass(), db=0.5, pan=0, verb=0.02, hp=30, lp=1600, peq=[(900, -3, 1.0)])   # round
S.part('mbox', I.gm('music_box'), db=-9, pan=0.18, verb=0.30, hp=300, lp=5500, peq=[(3000, -4, 1.0)])
S.part('mbox_chop', I.gm('music_box'), db=-12, pan=-0.25, verb=0.20, hp=300, lp=5000, peq=[(3000, -4, 1.0)])
S.part('pmel', I.grand_piano(), db=-7, pan=-0.08, verb=0.26, hp=180, lp=7000, peq=[(800, -2, 1.0), (3200, -2, 1.0)])
S.part('glock', I.glock(), db=-17, pan=0.32, verb=0.30, lp=9000, peq=[(3000, -3, 1.0)])
S.part('clap', I.vcsl_perc(), db=-17, pan=0, verb=0.12)
S.part('tpt', I.orch('trumpet', 'harmon'), db=-15, pan=0.30, verb=0.34, hp=300, lp=4500,
       peq=[(2400, -6, 1.2), (1000, -2, 1.0)])
S.parts['piano']['db'] = -10
S.parts['piano']['lp'] = 5500
for k in ('clap', 'mbox_chop'):
    P.feel[k] = 'tight'
P.feel['tpt'] = 'lead'
n = P.n

# ------------------------------------------------------------------ tunes (one bar per string)
HOOK = ['A5:.5 C6:.5 -:.5 A5:.25 G5:.25 E5:1 -:1',          # Fmaj7   da-da · da-da DAA
        'D5:.5 G5:.5 -:.5 B5:.5 A5:1 -:1',                  # G       gap: the trumpet answers
        'G5:.5 B5:.5 -:.5 G5:.25 E5:.25 D5:1 -:1',          # Em7     same cell
        'C5:.5 E5:.5 -:.5 G5:.5 A5:1 -:1',                  # Am7     gap
        'F5:.5 A5:.5 C6:.5 A5:.5 G5:1 F5:.5 E5:.5',         # Dm7     the run
        'D5:.5 G5:.5 B5:.5 D6:.5 C6:1 B5:1',                # G       the climb
        'C6:1.5 G5:.5 E5:1 -:1',                            # C       home
        '-:2 E5:.5 F5:.5 G5:.5 A5:.5']                      # C       pickup
ANSWER = {1: '-:3 B4:.25 D5:.25 G5:.5', 3: '-:3 C5:.25 E5:.25 A5:.5'}
VMEL = ['A4:.5 C5:.5 E5:.5 -:.5 C5:.5 A4:.5 -:1', 'G4:.5 B4:.5 D5:.5 -:.5 B4:1 -:1',
        'F4:.5 A4:.5 C5:.5 -:.5 E5:.5 D5:.5 -:1', 'E5:1.5 D5:.5 C5:.5 B4:.5 -:1',
        'A4:.5 C5:.5 F5:.5 -:.5 E5:.5 C5:.5 -:1', 'G4:.5 B4:.5 E5:.5 -:.5 D5:1 -:1',
        'F4:.5 A4:.5 D5:.5 F5:.5 E5:.5 D5:.5 C5:1', 'G4:2 -:2']
VMEL2 = VMEL[:4] + ['C5:.5 F5:.5 A5:.5 -:.5 G5:.5 E5:.5 -:1', 'B4:.5 D5:.5 G5:.5 -:.5 F5:1 -:1',
                    'A4:.5 D5:.5 F5:.5 A5:.5 G5:.5 F5:.5 E5:1', 'E5:2 -:2']
check_bars(HOOK + VMEL + VMEL2 + list(ANSWER.values()))


def nxt_of(b):
    return CH[b + 1] if b + 1 < N else None


# ------------------------------------------------------------------ drums: boom-bap, written out
def kit(b, kind, pos, v=0, crash=0, fill=False):
    r = P.r
    ev = []

    def at(s, d, a, vel):
        ev.append((s / 4, d, a, clip(vel + v)))

    def hats(top, low, skip=()):
        for s in range(0, 16, 2):
            if s in skip:
                continue
            at(s, .25, 'hh', (top if s % 4 == 0 else low) + r.randint(-5, 5))     # loose: wider velocity scatter
    if kind in ('main', 'verse'):
        big = kind == 'main'
        at(0, .5, 'kick', 116 if big else 108)
        at(10, .5, 'kick', 100 if big else 94)
        if pos % 2 == 1:
            at(7, .5, 'kick', 76 if big else 70)
        if pos == 3 and not fill:
            at(15, .5, 'kick', 74)
        at(4, .5, 'snare', 112 if big else 104)
        at(12, .5, 'snare', 116 if big else 108)
        if big and pos == 1:
            at(14, .25, 'snare', r.randint(18, 26))
        hats(80 if big else 72, 54 if big else 46, skip=(14,) if fill or pos == 3 else ())
        if pos == 3 and not fill:
            at(14, .5, 'hh_open', 64)
    elif kind == 'break':
        at(0, .5, 'kick', 96)
        at(4, .25, 'hh_foot', 60); at(12, .25, 'hh_foot', 64)
    elif kind == 'build':
        at(0, .5, 'kick', 104); at(10, .5, 'kick', 92)
        if pos < 3:
            at(4, .5, 'snare', 98); at(12, .5, 'snare', 104)
            hats(66 + pos * 4, 42 + pos * 4)
        else:
            for j in range(8):
                at(j * 2, .25, 'snare', 50 + j * 7)
    if fill:
        at(14, .25, 'snare', 72); at(15, .25, 'snare', 88)
    if crash:
        ev.append((0, 1, 'crash', clip(crash)))
    P.raw('drums', ev, b)


def bass(b, sym, nxt, kind, pos=0, v=0):
    r = root(sym)
    appr = root(nxt) - 1 if nxt else r
    if kind == 'main':
        ev = [(0, 1.3, r, 104), (2.5, 1.0, r, 92)]
        if pos % 2 == 1:
            ev.append((1.75, .5, r + 7, 76))
        P.raw('bass', [(t, d, x, clip(vv + v)) for t, d, x, vv in ev], b)
        if pos == 3:
            P.raw('ghost', [(3.75, .15, appr, 44)], b)
    elif kind == 'long':
        P.raw('bass', [(0, 3.5, r, clip(84 + v))], b)


def loop(b, sym, v=0):
    """The music box ostinato: one chord tone on every beat (top, mid, low, mid)."""
    ch = voice(sym, 72)[-3:]
    P.raw('mbox', [(k, .9, ch[i], clip((54 if k == 0 else 46) + v)) for k, i in enumerate((2, 1, 0, 1))], b)


def stabs(b, sym, v=0):
    keys(P, b, sym, 0, .9, 64 + v, lo=55, part='piano', roll=.01)
    keys(P, b, sym, 1.5, .5, 56 + v, lo=55, part='piano')


def clap(b, v=0):
    P.raw('clap', [(1, .5, 'clap', clip(80 + v + P.r.randint(-3, 3))), (3, .5, 'clap', clip(84 + v + P.r.randint(-3, 3)))], b)


def chop(b, beat, notes, step=.25, v=70, part='mbox_chop'):
    """A 'scratch': the same short sound repeated fast, flipping octaves, getting louder (a turntable cut)."""
    P.raw(part, [(beat + k * step, step * .8, x, clip(v - 10 + 4 * k)) for k, x in enumerate(notes)], b)


# ================================================================== the song
loop(0, CH[0], v=18)                      # intro: the box alone, then the beat drops (v2: bar 0 was 18 dB under)
keys(P, 0, CH[0], 0, 3.8, 52, lo=55, part='piano', roll=.03)
chop(0, 3, [n('C6'), n('C5'), n('C6'), n('C5'), n('E6'), n('E5'), n('G6'), n('G5')], step=.125, v=66)
for i in range(1, 4):
    b = i
    loop(b, CH[b], v=2)
    kit(b, 'verse', i, v=-6 + i * 2, fill=i == 3)
    if i >= 2:
        bass(b, CH[b], nxt_of(b), 'main', i, v=-8)
    stabs(b, CH[b], v=-10 + i * 2)


def verse(b0, mel):
    for i in range(8):
        b = b0 + i
        kit(b, 'verse', i % 4, fill=i == 7)
        bass(b, CH[b], nxt_of(b), 'main', i % 4, v=-4)
        loop(b, CH[b])
        stabs(b, CH[b])
        P.add('pmel', mel[i], b, vel=72 if i < 4 else 78)
        if i in (3, 7):
            top = voice(CH[b], 72)[-1]
            chop(b, 3, [top, top - 12, top, top - 12], v=62)


def hook(b0, big=0, glock=False):
    for i in range(8):
        b = b0 + i
        sym = CH[b]
        kit(b, 'main', i % 4, v=big, crash=(104 + big) if i in (0, 4) else 0, fill=i == 7)
        bass(b, sym, nxt_of(b), 'main', i % 4, v=big)
        stabs(b, sym, v=4 + big)
        clap(b, v=big)
        P.add('mbox', HOOK[i], b, vel=82 + big)
        if glock:
            P.add('glock', HOOK[i], b, vel=60 + big, octave=1 if i in (3, 7) else 0)
        if i in ANSWER:
            P.add('tpt', ANSWER[i], b, vel=76 + big)


verse(4, VMEL)
hook(12)
for i in range(4):                        # break 20-23: the beat and the cuts
    b = 20 + i
    kit(b, 'main', i, v=-4, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'main', i, v=-4)
    h = HOOK[i * 2 % 8]
    first = [x for x in [n(t.split(':')[0]) for t in h.split() if t[0] != '-']][:2]
    chop(b, 0, [first[0], first[0] - 12] * 2, v=70)
    chop(b, 2, [first[1], first[1] + 12, first[1], first[1] + 12], step=.25, v=66)
    if i % 2 == 1:
        chop(b, 3.5, [first[0]] * 4, step=.125, v=60, part='mbox_chop')
    clap(b, v=-6)
verse(24, VMEL2)
hook(32, big=3)
for i in range(4):                        # breakdown 40-43
    b = 40 + i
    loop(b, CH[b], v=6)
    bass(b, CH[b], nxt_of(b), 'long', v=-6)
    if i < 3:
        P.raw('drums', [(0, .5, 'kick', 92), (1, .25, 'hh_foot', 58), (3, .25, 'hh_foot', 62)], b)
    else:
        kit(b, 'verse', 3, v=-6)
    if i == 3:
        chop(b, 2, [n('G5'), n('G6')] * 4, step=.25, v=60)
for i in range(4):                        # build 44-47
    b = 44 + i
    kit(b, 'build', i)
    bass(b, CH[b], nxt_of(b), 'main', i, v=-4 + i * 2)
    loop(b, CH[b], v=-2 + i * 2)
    stabs(b, CH[b], v=-6 + i * 3)
    clap(b, v=-12 + i * 4)
hook(48, big=6, glock=True)
for i in range(4):                        # outro 56-59
    b = 56 + i
    kit(b, 'verse', i, v=-4 - i * 2, fill=i == 3)
    bass(b, CH[b], nxt_of(b), 'main', i, v=-4 - i * 2)
    loop(b, CH[b], v=-2 - i * 2)
    stabs(b, CH[b], v=-6 - i * 2)
    if i in (1, 3):
        top = voice(CH[b], 72)[-1]
        chop(b, 3, [top, top - 12, top, top - 12], v=58)
# bar 60: the last chord rings
P.raw('drums', [(0, 1, 'crash', 104), (0, .5, 'kick', 112)], 60)
P.raw('bass', [(0, 3.5, root('C'), 96)], 60)
keys(P, 60, 'Cmaj7', 0, 3.8, 80, lo=55, top=True, part='piano', roll=.03)
P.raw('mbox', [(k * .12, 3, x, 60) for k, x in enumerate([n('C5'), n('E5'), n('G5'), n('B5'), n('D6')])], 60)
P.raw('tpt', [(0, 3.0, n('E5'), 66), (0, 3.0, n('G4'), 62)], 60)

# ------------------------------------------------------------------ phrasing
for a, b_ in ((4, 12), (24, 32)):
    F.arch(S, ['pmel'], a, b_, 4, depth=8)
for a, b_ in ((12, 20), (32, 40), (48, 56)):
    F.arch(S, ['mbox', 'glock', 'piano'], a, b_, 4, depth=7)
F.hairpin(S, ['drums', 'bass', 'clap'], 44, 48, -6, 6)
S.parts['tpt']['notes'] = [(t, d, x, min(v, 92)) for t, d, x, v in S.parts['tpt']['notes']]
let_ring(S, N - 1, 7.0)
F.finish(S)

# ================================================================== the player's part (Cat Tower method)
# J = hit (kick role), F = jump (snare role / long notes). 8 cells = 8ths, 16 = 16ths. A jump needs ~0.55 s of air at
# 90 BPM: the next note comes 1 beat later at the earliest (2 cells). Verse: the boom-bap itself (kick 1 and the '&'
# of 3, snare 2 and 4). Hook: the hook's rhythm plus the snare on 4; bars 2 / 4 end with the trumpet's answer.
VERSE_P = ['J.F..JF.', 'J.F..JF.', 'J.F.JJF.', 'J.F..JJJ']
HOOK_P = ['JJ.JF.F.', 'JJ.JF.JJ', 'JJ.JF.F.', 'JJ.JF.JJ', 'J.JJF.JJ', 'J.JJF.F.', 'F..JJ.F.', 'J...JJJJ']
HOOK_H = ['J.J.J.JJF...F...', 'J.J.J.J.F...JJJ.', 'J.J.J.JJF...F...', 'J.J.J.J.F...JJJ.',
          'J.J.J.J.F...J.JJ', 'J.J.J.JJF...F...', 'F.....J.J.J.F...', 'J.J.J...JJJJJJJJ']
PART = {}


def _put(b0, pats):
    for i, p in enumerate(pats):
        PART[b0 + i] = p


_put(0, ['........', 'J...F...', 'J...F...', 'J.F..JF.'])
_put(4, VERSE_P + VERSE_P)
_put(12, HOOK_P)
_put(20, ['J.F..JF.', 'J.F..JF.', 'J.F.JJF.', 'J.F.J.JJ'])
_put(24, VERSE_P + VERSE_P)
_put(32, HOOK_P)
_put(40, ['J.......', 'J.......', 'J.....F.', 'J.F...F.'])
_put(44, ['J.F..JF.', 'J.F..JF.', 'J.F.J.F.', 'JJJJJJF.'])
_put(48, HOOK_P)
_put(56, VERSE_P)
_put(60, ['J.......'])
# (旧写法：上面的 PART / HOOK_H 已被下面 2026-11-30 的版本取代)
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通 = 正拍骨架 + 每个副歌乐句 1 个切分（只放在歌里真有重音的格）：每小节约 3 下、八分连着最多 3 下、每个乐句末尾留空拍。
# 困难 = 歌里手写的困难型按规则整形（每小节上限、八分连着 ≤ 3、不贴十六分、句尾第 4 拍留空），每个小节都写明（PLAYER_HARD_FULL：不再由机器补点）。
NEW_PLAYER = {
    'intro': ['........', 'J...F...', 'J...F...', 'J.F..JF.'],
    'verse': ['J.F.....', 'J.F..JF.', 'J.F.....', 'J.F.J.F.', 'J.F.....', 'J.F..JF.', 'J.F.....', 'J.F.J.F.'],
    'hook': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'break': ['J.F.....', 'J.F..JF.', 'J.F.....', 'J.F.J.F.'],
    'verse2': ['J.F.....', 'J.F..JF.', 'J.F.....', 'J.F.J.F.', 'J.F.....', 'J.F..JF.', 'J.F.....', 'J.F.J.F.'],
    'hook2': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'breakdown': ['J.......', 'J.......', 'J.....F.', 'J.F...F.'],
    'build': ['J.F.....', 'J.F..JF.', 'J.F.J...', 'J.F.J.F.'],
    'hook3': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'outro': ['J.F.....', 'J.F..JF.', 'J.F.....', 'J.F.J.F.'],
    'end': ['J.......'],
}
NEW_HARD = {
    'intro': ['................', 'J.......F.......', 'J.......F.......', 'J...F.....J.F...'],
    'verse': ['J...F...........', 'J...F.....J.F...', 'J...F...........', 'J...F...J.J.F...', 'J...F...........', 'J...F.....J.F...', 'J...F...........', 'J...F...J.J.F...'],
    'hook': ['J.J.F...J.......', 'J.J.F...J...F...', 'J...J.J.J.......', 'J.J.F...J...F...', 'J.J.F...J.......', 'J.J.F...J...F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'break': ['J...F...........', 'J...F.....J.F...', 'J...F...........', 'J...F...J...F...'],
    'verse2': ['J...F...........', 'J...F.....J.F...', 'J...F...........', 'J...F...J.J.F...', 'J...F...........', 'J...F.....J.F...', 'J...F...........', 'J...F...J.J.F...'],
    'hook2': ['J.J.F...J.......', 'J.J.F...J...F...', 'J...J.J.J.......', 'J.J.F...J...F...', 'J.J.F...J.......', 'J.J.F...J...F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'breakdown': ['J...............', 'J...............', 'J...........F...', 'J...F.......F...'],
    'build': ['J...F...........', 'J...F.....J.F...', 'J...F...J.J.....', 'J.J.F...J.J.F...'],
    'hook3': ['J.J.F...J.......', 'J.J.F...J...F...', 'J...J.J.J.......', 'J.J.F...J...F...', 'J.J.F...J.......', 'J.J.F...J...F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'outro': ['J...F...........', 'J...F.....J.F...', 'J...F...........', 'J...F...J.J.F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {8: 'windup', 23: 'box', 32: 'banner', 36: 'windup', 48: 'banner', 55: 'box'}
assert sorted(PLAYER) == list(range(N)), 'every bar needs a player pattern'

catch(S, PLAYER)
catch(S, PLAYER_HARD, soft=True)
backbeat(S, art='snare')                 # boom-bap: a fat snare on 2 & 4, its own part (measured with backbeat.py)
_sn = S.parts['snare']['notes']
# v2: the same kit as the rest of the drums; at +3 dB the fat snare was 72 % of 2-5 kHz and 48 % of 0.5-2 kHz
# (harsh 15.2, the licensed funk songs 7-12) while 2 & 4 jumped 25 / 29 dB: 0 dB and a 3.5 kHz dip keep it >= 18
S.part('snare', I.big_rusty_kit(oh=0.25), db=0, pan=0, verb=0.05, peq=[(3500, -3, 1.0), (900, -2, 1.0)])
S.parts['snare']['notes'] = _sn
