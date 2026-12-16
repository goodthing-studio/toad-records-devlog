"""Monster Band 风格试写：迪斯科 B 版，加弦乐短奏 / 上滑 — the SAME song as style_disco.py (every note, the same
random stream; the player's part and catch / backbeat were done in A), plus a violin and a viola section that only
punctuate: a short stab on the chorus downbeats, two stabs in the hook's gap, and a quick rising run into the
choruses, into the victory and into the tag. Disco's string 'swoosh' and 'stab' - and a banned instrument (no bowed
strings), so I could A/B it (2026-11-16, like the funk's horns).

Kept soft (songwriting.md 第八节 / 第十节): the soft layer only (velocity <= 62 after phrasing, the 'warm colour'
layer), never a held line or a pad; violins EQ'd like the Cat Tower waltz (3.2 kHz -4, 6.5 kHz -3, low-pass 9.5 kHz),
back in the room. v2: -2 dB (v1 added 1.9 dB of 0.5-2 kHz, mid -8.6).

Run:  python3 render.py monster_band/style_disco_strings --out out/monster_band
"""
import instruments as I
from songs._util import Pen
from songs.cat_tower_404._funk import voice
from songs.monster_band import style_disco as A
from songs.monster_band._hand import by_section, catch

S = A.S
S.id = 'city5-s'
S.title = 'Mirror-Ball Boss (strings)'
S.part('vln', I.violins_sus(), db=-17, pan=0.28, verb=0.34, hp=300, lp=9500, peq=[(3200, -4, 0.9), (6500, -3, 0.7)])
S.part('vla', I.violas_sus(), db=-17, pan=-0.24, verb=0.32, hp=180, peq=[(900, -2, 1.0)])
H = Pen(S, 4418)                         # its own random stream: A's notes stay exactly as they are
H.feel['vln'] = 'bow'
H.feel['vla'] = 'bow'
n = H.n


def stab(b, beat, sym, v, dur=.25):
    H.raw('vln', [(beat, dur, x, v) for x in voice(sym, 67)[-2:]], b)
    H.raw('vla', [(beat, dur, x, v - 4) for x in voice(sym, 55)[-3:]], b)


def rise(b, names, v0=34, v1=62):
    """A one-beat run up an octave on beat 4 (eight 32nds), violins with the violas an octave under."""
    ps = [n(x) for x in names.split()]
    for k, p in enumerate(ps):
        v = int(v0 + (v1 - v0) * k / (len(ps) - 1))
        H.raw('vln', [(3 + k * .125, .16, p, v)], b)
        H.raw('vla', [(3 + k * .125, .16, p - 12, v - 4)], b)


for b0, big in ((16, 0), (36, 2), (64, 4)):
    for i in range(8):
        b = b0 + i
        if i in (0, 2, 4) or (b0 == 64 and i < 7):
            stab(b, 0, A.CH[b], 58 + big)
        if i == 3:                       # the hook's gap ('G5:2 E5:1 -:1'): two stabs answer it
            stab(b, 3, A.CH[b], 56 + big, dur=.2)
            stab(b, 3.5, A.CH[b], 60 + big, dur=.3)
RUNS = {15: 'D5 E5 F#5 G5 A5 B5 C#6 D6', 35: 'D5 E5 F#5 G5 A5 B5 C#6 D6',
        63: 'B4 C#5 D#5 E5 F#5 G#5 A5 B5', 71: 'E5 F#5 G#5 A5 B5 C#6 D#6 E6'}
for b, names in RUNS.items():
    rise(b, names)
for b, sym in ((72, 'Am7'), (73, 'B7'), (74, 'E')):
    stab(b, 0, sym, 60)
for beat in (0, 1.5, 3):                 # the three band hits
    stab(75, beat, 'E', 60, dur=.3)
H.raw('vln', [(0, .5, n('G#5'), 58), (0, .5, n('B5'), 58)], 76)
H.raw('vla', [(0, .5, n('E4'), 56)], 76)

for k in ('vln', 'vla'):                 # the soft layer only, after phrasing
    S.parts[k]['notes'] = [(t, d, x, min(v, 62)) for t, d, x, v in S.parts[k]['notes']]
SEC = A.SEC
# (旧写法：style_disco.py 里的 PLAYER 不再用；style_disco 里已 catch 过的旧点留在歌里，普通谱的点都是旧点的子集；困难里新增的反拍用 catch 补一声轻底鼓)
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通 = 正拍骨架 + 每个副歌乐句 1 个切分（只放在歌里真有重音的格）：每小节约 3 下、八分连着最多 3 下、每个乐句末尾留空拍。
# 困难 = 歌里手写的困难型按规则整形（每小节上限、八分连着 ≤ 3、不贴十六分、句尾第 4 拍留空），每个小节都写明（PLAYER_HARD_FULL：不再由机器补点）。
NEW_PLAYER = {
    'intro': ['J.......', 'J.......', 'J...J...', 'J...J...'],
    'verse': ['J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.'],
    'pre': ['J...J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus': ['J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.'],
    'verse2': ['J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.'],
    'pre2': ['J...J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus2': ['J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.'],
    'ride': ['J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.'],
    'break': ['J.......', 'J.......', 'J...J...', 'J...J...'],
    'boss': ['........', 'J...J.F.', '........', 'J.J.J.F.', '........', 'J...J.F.', '........', 'J.J.J.F.'],
    'victory': ['J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.'],
    'tag': ['J.F.J...', 'J.F.J.F.', 'J.F.J...'],
    'hits': ['J..J..F.'],
    'end': ['J.......'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...'],
    'pre': ['J.......J.......', 'J...F...J.J.....', 'J.J.F...J.J.F...', 'J.J.F...J.J.F...'],
    'chorus': ['J...F...J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...'],
    'verse2': ['J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...'],
    'pre2': ['J.......J.......', 'J...F...J.J.....', 'J.J.F...J.J.F...', 'J.J.F...J.J.F...'],
    'chorus2': ['J...F...J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...'],
    'ride': ['J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'boss': ['................', 'J.......J...F...', '................', 'J...J...J...F...', '................', 'J.......J...F...', '................', 'J...J...J...F...'],
    'victory': ['J...F...J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...'],
    'tag': ['J...F...J.......', 'J...F...J...F...', 'J.J.F...J.......'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {12: 'windup', 32: 'banner', 39: 'box', 44: 'windup', 48: 'banner'}
catch(S, PLAYER_HARD, soft=True)
LEAD = A.LEAD
