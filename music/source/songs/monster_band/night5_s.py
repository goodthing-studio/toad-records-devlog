"""Monster Band 第 4 世界第 5 关（Boss，30 首新结构）：快板福音（Up-tempo Gospel Boss）— 116 BPM, D minor 主歌 -> D major 胜利, 4/4, 77 bars (~2:45).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：2 & 4 重拍手（clap）+ 铃鼓（tambourine）每拍摇响 + 福音踏实底鼓/钢琴律动。
  * 标志乐器：福音钢琴三和弦柱式推动（grand_piano）+ 电风琴短点呼应（GMH(16) + organ_quiet）+ 电贝斯。
  * Boss 对决（S.boss_bar = 56）：福音经典的“一唱一答（Call & Response）”做 8 小节 Boss 对决；胜利段转入晴朗大调 D major + 管钟欢庆！
  * 童话点缀：管钟（tubular_bells()）+ 钟琴。
"""
from engine import Song, GMH
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc, tubular_bells

F.EP = 'piano'
BPM = 116
VERSE = ['Dm7', 'G7', 'Gm7', 'A7', 'Dm7', 'F', 'Bb', 'A7']
PRE = ['Gm7', 'C7', 'Fmaj7', 'A7']
CHORUS = ['Bb', 'C', 'F', 'Dm7', 'Gm7', 'A7', 'Dm7', 'A7']
VICTORY = ['G', 'A', 'D', 'Bm7', 'Em7', 'A7', 'D', 'D']
PLAN = ([('intro', c) for c in ['Dm7', 'Bb', 'Gm7', 'A7']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['Gm7', 'C7', 'F', 'A7']]
        + [('boss', c) for c in ['Dm7', 'Dm7', 'Bb', 'Bb', 'Gm7', 'Gm7', 'A7', 'A7']]
        + [('victory', c) for c in VICTORY]
        + [('tag', c) for c in ['Em7', 'A7', 'D']]
        + [('hits', 'D'), ('end', 'D')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'boss': 2, 'victory': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 77, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night5-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Mountain Choir Gospel Boss')
S.boss_bar = SEC.index('boss')
P = Pen(S, 4505)
S.part('drums', I.virtuosity_kit(room=0.22), db=-1, pan=0, verb=0.14)
S.part('bosscall', I.virtuosity_kit(room=0.24), db=-2, pan=0, verb=0.12)
S.part('perc', hand_perc(), db=-8, pan=0.26, verb=0.18)
S.part('clap', hand_perc(), db=-10, pan=-0.22, verb=0.18)
S.part('bass', I.electric_bass(), db=-2, pan=0, verb=0.06, hp=35, lp=1500)
S.part('piano', I.grand_piano(), db=-4, pan=-0.16, verb=0.24, hp=160)
S.part('organ', GMH(16, bright=(900, 4800), release=0.25, seed=45), db=-5, pan=0.22, verb=0.26, hp=180, lp=6500)
S.part('tbell', tubular_bells(), db=-9, pan=0.28, verb=0.32, lp=8500)
S.dyn[0] = -4.2
S.dyn[1] = -3.2
P.feel.update(bass='pluck', piano='pluck', organ='lead', tbell='lead')

INTRO_P = ['D5:.5 F5:.5 A5:1 F5:1 D5:1', 'Bb4:.5 D5:.5 F5:1 Bb5:1 F5:1',
           'G5:.5 Bb5:.5 D6:1 C6:1 Bb5:1', 'A5:.5 G5:.5 E5:1 C#5:1 -:1']
VERSE_P = [
    'F5:1 A5:.5 D6:.5 C6:1 A5:1', 'B5:1 G5:.5 D5:.5 G5:1 B5:1',
    'G5:1 Bb5:.5 D6:.5 C6:1 Bb5:1', 'A5:.5 G5:.5 E5:1 C#5:1 -:1',
    'D6:1 A5:.5 F5:.5 A5:1 D6:1', 'C6:1 A5:.5 F5:.5 A5:1 C6:1',
    'Bb5:.5 D6:.5 F5:1 D5:1 Bb4:1', 'A5:.5 C#6:.5 E6:1 A5:1 -:1',
]
PRE_M = ['G5:1 Bb5:.5 D6:.5 Bb5:1 G5:1', 'E5:1 G5:.5 Bb5:.5 C6:1 G5:1',
         'A5:1 F5:.5 C5:.5 F5:1 A5:1', 'A5:.5 G5:.5 E5:1 C#5:1 A4:1']
CHORUS_M = [
    'Bb5:1 D6:.5 F6:.5 D6:1 Bb5:1', 'C6:1 G5:.5 E5:.5 G5:1 C6:1',
    'A5:1 F5:.5 C5:.5 F5:1 A5:1', 'F5:.5 A5:.5 D6:1 A5:1 -:1',
    'G5:1 Bb5:.5 D6:.5 Bb5:1 G5:1', 'A5:.5 G5:.5 E5:1 C#5:1 A4:1',
    'D5:.5 F5:.5 A5:.5 D6:.5 A5:1 F5:1', 'E5:.5 G5:.5 A5:1 C#6:1 -:1',
]
VICTORY_M = [
    'G5:1 B5:.5 D6:.5 B5:1 G5:1', 'A5:.5 C#6:.5 E6:1 C#6:1 A5:1',
    'F#5:1 A5:.5 D6:.5 A5:1 F#5:1', 'B5:.5 F#5:.5 D5:1 F#5:1 B5:1',
    'E5:.5 G5:.5 B5:1 E6:1 B5:1', 'A5:.5 C#6:.5 E6:1 C#6:1 A5:1',
    'D5:.5 F#5:.5 A5:.5 D6:.5 A5:1 F#5:1', 'D5:.5 F#5:.5 A5:1 D6:1 -:1',
]
check_bars(INTRO_P + VERSE_P + PRE_M + CHORUS_M + VICTORY_M)

CALLS = [
    [(0, 'tom_lo', 112), (2, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1.5, 'tom_lo', 100), (2, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1, 'tom_hi', 108), (2, 'tom_lo', 110), (3, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1, 'tom_hi', 108), (1.5, 'tom_hi', 100), (2, 'tom_lo', 112), (3, 'tom_hi', 114)],
]
ANSWERS = ['J...J...', 'J..JJ...', 'J.F.J.F.', 'J.FFJ.F.']


def gospel_comp(b, sym, lv):
    vo = voice(sym, 60)
    for t in (0, 1, 2, 2.5, 3):
        P.raw('piano', [(t, .35, x, 72 + 6 * (lv - 1)) for x in vo], b)
    P.raw('organ', [(0, .4, x, 74) for x in vo] + [(2, .4, x, 70) for x in vo], b)


def boss_section(b):
    k = b - SEC.index('boss')
    c = CH[b]
    P.raw('bass', [(0, 3.6, root(c, 36), 88)], b)
    if k % 2 == 0:
        P.raw('drums', [(i, .18, 'hh_foot', 56 if i == 0 else 44) for i in range(4)], b)
        P.raw('organ', [(0, 2.5, x, 64) for x in voice(c, 60)], b)
        for t, art, vel in CALLS[k // 2]:
            P.raw('bosscall', [(t, .4, art, vel)], b)
    else:
        P.raw('drums', [(i, .35, 'kick', 110 if i in (0, 2) else 94) for i in range(4)], b)
        P.raw('clap', [(1, .2, 'clap', 92), (3, .2, 'clap', 94)], b)
        P.raw('perc', [(i, .22, 'tamb', 82) for i in range(4)], b)
        gospel_comp(b, c, 2)
        for t, art, vel in CALLS[k // 2]:
            P.raw('drums', [(t, .38, 'kick' if art == 'tom_lo' else 'snare', vel)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('clap', [(t, .2, 'clap', 92)], b)
            P.raw('bass', [(t, .45, root(c, 36), 96)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 88)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 4.0, x, 86) for x in voice(c, 60)], b)
        P.raw('tbell', [(0, 4.0, root(c, 60), 86)], b)
        continue
    if s == 'boss':
        boss_section(b)
        continue

    if lv == 0:
        P.raw('clap', [(1, .2, 'clap', 82), (3, .2, 'clap', 84)], b)
        P.raw('perc', [(i, .22, 'tamb', 70 if i in (1, 3) else 52) for i in range(4)], b)
        P.raw('drums', [(0, .35, 'kick', 84), (2, .35, 'kick', 78), (1, .2, 'side', 74), (3, .2, 'side', 76)], b)
        if s == 'intro':
            P.add('piano', INTRO_P[b], b, vel=80)
        elif b == SEC.index('break') + 3:
            P.raw('bosscall', [(2 + k * .5, .3, 'tom_lo' if k < 2 else 'tom_hi', 82 + 8 * k) for k in range(4)], b)
        continue

    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 60 if i % 2 == 0 else 38)], b)
    P.raw('clap', [(1, .2, 'clap', 84 + 6 * (lv - 1)), (3, .2, 'clap', 86 + 6 * (lv - 1))], b)
    P.raw('perc', [(i, .22, 'tamb', 74 + 6 * (lv - 1) if i in (1, 3) else 56) for i in range(4)], b)
    r = root(c, 36)
    P.raw('bass', [(0, .7, r, 92), (1.5, .45, r + 7, 78), (2, .7, r, 86), (3, .5, r + 7, 78)], b)
    gospel_comp(b, c, lv)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('piano', VERSE_P[idx], b, vel=88)
        if idx % 2 == 1:
            P.raw('organ', [(3, .4, voice(c, 68)[-1], 76)], b)
    elif s in ('pre', 'pre2'):
        P.add('organ', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('piano', CHORUS_M[idx], b, vel=90)
        P.add('organ', CHORUS_M[idx], b, vel=80)
        if idx % 2 == 0:
            P.raw('tbell', [(0, 2.0, root(c, 60), 74)], b)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('organ' if idx < 4 else 'piano', VERSE_P[idx], b, vel=86)
    elif s == 'victory':
        idx = b - SEC.index('victory')
        P.add('piano', VICTORY_M[idx], b, vel=92)
        P.add('organ', VICTORY_M[idx], b, vel=82)
        if idx in (0, 2, 6):
            P.raw('tbell', [(0, 2.0, root(c, 60), 80)], b)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('piano', VICTORY_M[(4 + idx) % 8], b, vel=90)
        P.raw('tbell', [(0, 2.0, root(c, 60), 80)], b)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：快板福音（Boss）：1、3 拍底鼓，2、4 拍拍手，句尾往前推一下。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('clap', 'clap'), ('perc', 'tamb')],
              'F': [('clap', 'clap'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J.J.J.F.', 'J.F.J.JJ', 'J.J.J.F.', 'J.J.F...'],
    'pre': ['J.JJJ.F.', 'J.JJJ.J.', 'J.JJJ.F.', 'J.JJF...'],
    'chorus': ['J.JJJ.JJ', 'J.J.J.JJ', 'J.JJJ.JJ', 'J.J.F...'],
    'boss': ['J.J.J.F.'],
}
_CHORUS_HARD = ['JJJJJ.JJ', 'J.JJJ.JJ', 'JJJJJ.JJ', 'J.JJF...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'verse2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'ride': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'victory': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'tag': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus': ['J.J.F...J...F...', 'J...F...J...F...', 'J.J.F...J...F...', 'J...F...F.......', 'J.J.F...J...F...', 'J...F...J...F...', 'J.J.F...J...F...', 'J...F...F.......'],
    'verse2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus2': ['J.J.F...J...F...', 'J...F...J...F...', 'J.J.F...J...F...', 'J...F...F.......', 'J.J.F...J...F...', 'J...F...J...F...', 'J.J.F...J...F...', 'J...F...F.......'],
    'ride': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'victory': ['J.J.F...J...F...', 'J...F...J...F...', 'J.J.F...J...F...', 'J...F...F.......', 'J.J.F...J...F...', 'J...F...J...F...', 'J.J.F...J...F...', 'J...F...F.......'],
    'tag': ['J.J.F...J...F...', 'J...F...J...F...', 'J.J.F...J...F...'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {12: 'banner', 24: 'banner', 39: 'box', 44: 'trench'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
