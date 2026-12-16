"""Monster Band 第 5 世界第 1 关（30 首新结构）：拉格泰姆（Ragtime）— 110 BPM, C major, 4/4, 70 bars (~2:39).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：左手跨步低音（1/3 低音、2/4 和弦交替）配立式钢琴切分旋律与轻快军鼓/木鱼。
  * 标志乐器：立式钢琴（I.upright_piano()）经典 Joplin 式切分，低音提琴稳托根五音。
  * 童话点缀：木琴（I.xylophone()）与客厅钟摆滴答（wood_hi/wood_lo）。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 110
PART_A = ['C', 'G7', 'C', 'A7', 'Dm7', 'G7', 'C', 'G7']
PART_B = ['F', 'F#dim7', 'C', 'A7', 'Dm7', 'G7', 'C', 'C']
PRE = ['F', 'C', 'D7', 'G7']
PART_B_UP = ['F#', 'Gdim7', 'C#', 'Bb7', 'Ebm7', 'G#7', 'C#', 'C#']
PLAN = ([('intro', c) for c in ['C', 'A7', 'Dm7', 'G7']]
        + [('verse', c) for c in PART_A]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in PART_B]
        + [('verse2', c) for c in PART_A]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in PART_B]
        + [('ride', c) for c in PART_A]
        + [('break', c) for c in ['F', 'G7', 'C', 'G#7']]
        + [('chorus3', c) for c in PART_B_UP]
        + [('tag', c) for c in ['Ebm7', 'G#7', 'C#', 'C#']]
        + [('hits', 'C#'), ('end', 'C#')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('castle1-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Clockwork Parlour Rag')
P = Pen(S, 5101)
S.part('drums', I.virtuosity_kit(room=0.18), db=-2, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-9, pan=0.26, verb=0.16, hp=140)
S.part('clap', hand_perc(), db=-14, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('piano', I.upright_piano(), db=-3, pan=-0.06, verb=0.22, hp=75)
S.part('xylo', I.xylophone(), db=-7, pan=0.22, verb=0.24, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', piano='pluck', xylo='lead')

INTRO_P = ['E5:.5 G5:.5 C6:.5 A5:.5 G5:1 E5:1', 'G5:.5 E5:.5 C#5:.5 E5:.5 A5:1 G5:1',
           'F5:.5 A5:.5 D6:.5 C6:.5 A5:1 F5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1']
RAG_A = [
    'E5:.5 G5:.5 C6:.5 E5:.5 G5:.5 C6:.5 E5:1', 'F5:.5 G5:.5 B5:.5 D6:.5 B5:1 G5:1',
    'E5:.5 G5:.5 C6:.5 B5:.5 A5:1 G5:1', 'E5:.5 G5:.5 A5:.5 C#6:.5 A5:1 E5:1',
    'F5:.5 A5:.5 D6:.5 C6:.5 A5:1 F5:1', 'D5:.5 G5:.5 B5:.5 D6:.5 G5:1 F5:1',
    'E5:.5 C5:.5 G4:.5 C5:.5 E5:1 G5:1', 'D5:.5 G5:.5 B5:1 G5:1 -:1',
]
PRE_M = ['F5:1 A5:.5 C6:.5 A5:1 F5:1', 'E5:1 G5:.5 C6:.5 G5:1 E5:1',
         'F#5:1 A5:.5 D6:.5 A5:1 F#5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1']
RAG_B = [
    'C6:.5 A5:.5 F5:.5 A5:.5 C6:1 A5:1', 'C6:.5 A5:.5 F#5:.5 A5:.5 C6:1 Eb6:1',
    'E6:.5 C6:.5 G5:.5 E5:.5 G5:1 C6:1', 'G5:.5 E5:.5 C#5:.5 E5:.5 A5:1 E5:1',
    'D5:.5 F5:.5 A5:.5 D6:.5 C6:1 A5:1', 'B5:.5 G5:.5 D5:.5 F5:.5 B5:1 G5:1',
    'E5:.5 G5:.5 C6:.5 E6:.5 C6:1 G5:1', 'C6:1 G5:1 E5:1 -:1',
]
check_bars(INTRO_P + RAG_A + PRE_M + RAG_B)


def stride_lh(b, sym, v=74):
    r = root(sym, 36)
    vo = voice(sym, 55)
    P.raw('piano', [(0, .4, r, v), (0, .4, r + 12, v - 8),
                    (2, .4, r + 7, v - 4), (2, .4, r - 5 if r >= 41 else r + 7, v - 10)], b)
    for t in (1, 3):
        P.raw('piano', [(t, .28, x, clip(v - 10)) for x in vo[:3]], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 110), (t, .35, 'snare', 100)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('piano', [(t, .35, x, 86) for x in voice(c, 58)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 110), (0, .8, 'crash', 84)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 4.0, x, 84) for x in voice(c, 58)], b)
        P.raw('xylo', [(0, 3.0, root(c, 72) + 12, 84)], b)
        continue

    P.raw('perc', [(i, .18, 'wood_hi' if i % 2 == 0 else 'wood_lo', 74 if i in (0, 2) else 62) for i in range(4)], b)
    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 82), (2, .35, 'kick', 76), (1, .2, 'side', 74), (3, .2, 'side', 76)], b)
        stride_lh(b, c, 66)
        if s == 'intro':
            P.add('piano', INTRO_P[b], b, vel=82)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 80), (3.5, .2, 'snare', 88), (3.75, .2, 'snare', 96)], b)
        continue

    P.raw('drums', [(0, .4, 'kick', 100 + 6 * lv), (2, .4, 'kick', 90 + 6 * lv),
                    (1, .3, 'snare', 92 + 4 * lv), (3, .3, 'snare', 94 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 56 if i % 2 == 0 else 36)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 76), (3, .2, 'clap', 78)], b)
    r = root(c, 36)
    P.raw('bass', [(0, .7, r, 90), (2, .7, r + 7, 82)], b)
    stride_lh(b, c, 72 + 6 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('piano', RAG_A[idx], b, vel=88)
        if idx % 2 == 1:
            P.raw('xylo', [(3, .25, voice(c, 72)[-1], 68)], b)
    elif s in ('pre', 'pre2'):
        P.add('piano', PRE_M[b - SEC.index(s)], b, vel=86)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('piano', RAG_B[idx], b, vel=90)
        P.add('xylo', RAG_B[idx], b, vel=72)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('xylo' if idx < 4 else 'piano', RAG_A[idx], b, vel=86)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('piano', tr(P, RAG_B[idx], 1), b, vel=92)
        P.add('xylo', tr(P, RAG_B[idx], 1), b, vel=76)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('piano', tr(P, RAG_B[(4 + idx) % 8], 1), b, vel=90)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：拉格泰姆：打在木鱼上，3-3-2 的切分（1、2&、4）。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'wood_lo'), ('perc', 'wood_hi'), ('drums', 'kick')],
              'F': [('snare', 'rim'), ('clap', 'clap')]}
_PATS = {
    'verse': ['J...J..J', 'J..J..J.', 'J...J..J', 'J...F...'],
    'pre': ['J..J..F.', 'J..J..J.', 'J..J..F.', 'J..JF...'],
    'chorus': ['J..J..F.', 'J..J..JJ', 'J..J..F.', 'J.J.F...'],
}
_CHORUS_HARD = ['J..JJ.J.J..JJ.JJ', 'J..JJ.J.J..J..JJ', 'J..JJ.J.J..JJ.JJ', 'J...J...F.......']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J.......J.......', 'J.....J.....F...', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.....J.....F...', 'J.......J.......', 'J.......F.......'],
    'pre': ['J...........F...', 'J.....J.....F...', 'J...........F...', 'J.......F.......'],
    'chorus': ['J.....J.....F...', 'J...........F...', 'J...........F...', 'J...F...F.......', 'J.....J.....F...', 'J.....J.....F...', 'J.....J.....F...', 'J...F...F.......'],
    'verse2': ['J.......J.......', 'J.....J.....F...', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.....J.....F...', 'J.......J.......', 'J.......F.......'],
    'pre2': ['J...........F...', 'J.....J.....F...', 'J...........F...', 'J.......F.......'],
    'chorus2': ['J.....J.....F...', 'J...........F...', 'J...........F...', 'J...F...F.......', 'J.....J.....F...', 'J.....J.....F...', 'J.....J.....F...', 'J...F...F.......'],
    'ride': ['J.......J.......', 'J.....J.....F...', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.....J.....F...', 'J.......J.......', 'J.......F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.....J.....F...', 'J...........F...', 'J...........F...', 'J...F...F.......', 'J.....J.....F...', 'J.....J.....F...', 'J.....J.....F...', 'J...F...F.......'],
    'tag': ['J.....J.....F...', 'J...........F...', 'J...........F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...J.J.', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J...F.......', 'J...F...J...J.J.', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J...F.......'],
    'pre': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J.J.F.......'],
    'chorus': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...F.......'],
    'verse2': ['J...F...J...J.J.', 'J...J.J.J...F...', 'J...J...J...J...', 'J...J...F.......', 'J...J...J...J.J.', 'J...J.J.J...F...', 'J...J...J...J...', 'J...J...F.......'],
    'pre2': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J...J...F...', 'J...J.J.F.......'],
    'chorus2': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...F.......'],
    'ride': ['J...J...J...J.J.', 'J...J.J.J...F...', 'J...J...J...J...', 'J...J...F.......', 'J...J...J...J.J.', 'J...J.J.J...F...', 'J...J...J...J...', 'J...J...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...F.......'],
    'tag': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J...J...F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 44: 'windup', 48: 'banner'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
