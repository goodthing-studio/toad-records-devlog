"""Monster Band 第 3 世界第 2 关（30 首新结构）：恰恰恰（Cha-Cha）— 108 BPM, C major, 4/4, 72 bars (~2:46).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：每拍牛铃（cowbell 1,2,3,4）+ 4 与 4& “恰—恰—恰”快刮瓜/沙锤 + 康加 2 拍拍击与 4/4& 开放敲。
  * 标志乐器：古巴钢琴蒙图诺（montuno 八分分解）+ 长笛（charanga 传统主力）+ 康加 + 真实刮瓜（guiro/guiro_s）。
  * 童话点缀：颤音琴“海底泡泡”（I.vibraphone() 轻量气泡分解）。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 108
MONT = ['C', 'F', 'G7', 'C', 'C', 'F', 'G7', 'C']
CHORUS = ['Dm7', 'G7', 'Em7', 'Am7', 'Dm7', 'G7', 'C', 'G7']
PRE = ['Fmaj7', 'G7', 'Em7', 'A7']
CHORUS_UP = ['Ebm7', 'Ab7', 'Fm7', 'Bbm7', 'Ebm7', 'Ab7', 'Db', 'Ab7']
PLAN = ([('intro', c) for c in ['C', 'F', 'G7', 'C']]
        + [('verse', c) for c in MONT]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in MONT]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in MONT]
        + [('break', c) for c in ['F', 'G7', 'C', 'Ab7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['Gb', 'Ab7', 'Db', 'Db']]
        + [('hits', 'Db'), ('end', 'Db')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea2-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Bubble Cha-Cha')
P = Pen(S, 3202)
S.part('drums', I.virtuosity_kit(room=0.18), db=-2, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-6, pan=0.22, verb=0.18, hp=90)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('piano', I.grand_piano(), db=-5, pan=-0.20, verb=0.22, hp=180)
S.part('flute', I.orch('flute', 'sus', vibrato=(8, 4.8, 0.25), scoop=(30, 0.16)), db=-3, pan=0.10, verb=0.28,
       hp=220, lp=7800, peq=[(2800, -2, 1.0)])
S.part('vibes', I.vibraphone(), db=-9, pan=-0.30, verb=0.28, hp=240, lp=7800)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', piano='pluck', flute='lead', vibes='lead')

INTRO_F = ['C5:.5 E5:.5 G5:1 E5:1 C5:1', 'F5:.5 A5:.5 C6:1 A5:1 F5:1',
           'G5:.5 B5:.5 D6:1 B5:1 G5:1', 'C6:1 G5:.5 E5:.5 C5:1 -:1']
VERSE_F = [
    'G5:1 E5:.5 C5:.5 E5:1 G5:1', 'A5:1 F5:.5 C5:.5 F5:1 A5:1',
    'B5:1 G5:.5 D5:.5 F5:1 G5:1', 'E5:.5 G5:.5 C6:1 G5:1 -:1',
    'C6:1 G5:.5 E5:.5 G5:1 C6:1', 'D6:1 A5:.5 F5:.5 A5:1 C6:1',
    'B5:.5 D6:.5 G5:1 F5:.5 D5:.5 B4:1', 'C5:.5 E5:.5 G5:1 C5:1 -:1',
]
PRE_M = ['A5:1 F5:.5 C5:.5 F5:1 A5:1', 'B5:1 G5:.5 D5:.5 G5:1 B5:1',
         'G5:1 E5:.5 B4:.5 E5:1 G5:1', 'A5:1 E5:.5 C#5:.5 E5:1 A5:1']
CHORUS_M = [
    'F5:1 A5:.5 C6:.5 A5:1 F5:1', 'G5:.5 B5:.5 D6:1 B5:1 G5:1',
    'G5:1 E5:.5 B4:.5 E5:1 G5:1', 'E5:.5 A5:.5 C6:1 A5:1 -:1',
    'F5:.5 A5:.5 D6:1 C6:1 A5:1', 'B5:.5 G5:.5 D5:1 G5:1 B5:1',
    'C6:.5 G5:.5 E5:.5 G5:.5 C6:1 G5:1', 'D6:.5 B5:.5 G5:.5 F5:.5 D5:1 -:1',
]
check_bars(INTRO_F + VERSE_F + PRE_M + CHORUS_M)


def montuno(b, sym, v=74):
    vo = voice(sym, 60)
    r, mid, hi = vo[0], vo[1], vo[-1]
    # Classic 8th-note cha-cha piano montuno (locked tight to beats)
    pts = [(0, r), (.5, mid), (1.0, hi), (1.5, mid), (2.0, r + 12), (2.5, hi), (3.0, mid), (3.5, hi)]
    P.raw('piano', [(t, .38, p, clip(v if t in (0, 2) else v - 8)) for t, p in pts], b)


def chacha_perc(b, lv):
    for i in range(4):
        P.raw('perc', [(i, .22, 'cowbell', 84 if i in (0, 2) else 72)], b)
    # "Cha-cha-cha" on 3&, 4, 4& via fast/med guiro + long stroke on 1, 2
    P.raw('perc', [(0, .4, 'guiro', 76), (1, .4, 'guiro', 72), (2, .4, 'guiro', 76),
                   (2.5, .25, 'guiro_s', 68), (3, .22, 'guiro_s', 78), (3.5, .22, 'guiro_s', 74)], b)
    P.raw('perc', [(0, .3, 'conga', 62), (1, .25, 'slap', 92), (2, .3, 'conga', 66),
                   (3, .3, 'conga', 84), (3.5, .3, 'tumba', 80)], b)
    if lv == 2:
        P.raw('perc', [(1, .2, 'clap', 76), (3, .2, 'clap', 78)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 110), (t, .35, 'snare', 100)], b)
            P.raw('perc', [(t, .25, 'cowbell', 92)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('piano', [(t, .35, x, 86) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 110), (0, .8, 'crash', 84)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 3.8, x, 82) for x in voice(c, 60)], b)
        P.raw('vibes', [(0, .3, root(c, 72), 78), (.5, .3, root(c, 72) + 4, 76), (1.0, 2.8, root(c, 72) + 7, 82)], b)
        continue

    if lv == 0:
        P.raw('perc', [(i, .22, 'cowbell', 76 if i in (0, 2) else 62) for i in range(4)]
              + [(0, .35, 'guiro', 70), (2, .35, 'guiro', 70), (3, .22, 'guiro_s', 70), (3.5, .22, 'guiro_s', 66)], b)
        P.raw('drums', [(0, .3, 'kick', 84), (1, .2, 'side', 74), (2, .3, 'kick', 76), (3, .2, 'side', 76)], b)
        montuno(b, c, 68)
        if s == 'intro':
            P.add('flute', INTRO_F[b], b, vel=78)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    chacha_perc(b, lv)
    P.raw('drums', [(0, .4, 'kick', 100 + 6 * lv), (2, .4, 'kick', 90 + 6 * lv),
                    (1, .3, 'snare', 92 + 4 * lv), (3, .3, 'snare', 94 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 56 if i % 2 == 0 else 36)], b)
    r = root(c, 36)
    P.raw('bass', [(0, .6, r, 90 + 4 * (lv - 1)), (1.5, .5, r + 7, 80), (2.5, .5, r + 12, 82), (3, .5, r + 7, 76)], b)
    montuno(b, c, 74 + 6 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('flute', VERSE_F[idx], b, vel=84)
        if idx % 2 == 1:
            vo = voice(c, 72)
            P.raw('vibes', [(3, .4, vo[0], 62), (3.5, .4, vo[-1], 58)], b)
    elif s in ('pre', 'pre2'):
        P.add('flute', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('flute', CHORUS_M[idx], b, vel=90)
        P.add('vibes', CHORUS_M[idx], b, vel=64)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('vibes' if idx < 4 else 'flute', VERSE_F[idx], b, vel=82)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('flute', tr(P, CHORUS_M[idx], 1), b, vel=92)
        P.add('vibes', tr(P, CHORUS_M[idx], 1), b, vel=68)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('flute', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=88)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：恰恰：第 4 拍、4&、下一小节 1 拍"恰—恰—恰"，康加打，刮瓜跳。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'conga'), ('perc', 'tumba'), ('perc', 'slap'), ('perc', 'cowbell'), ('drums', 'kick')],
              'F': [('snare', 'rim')]}   # 12-01：刮瓜去掉——0.67 s 的长刮擦，按键声抬响后像怪叫（试玩反馈），还留在歌里当装饰
_PATS = {
    'verse': ['J.......J...J.J.', 'J...F...J...J.J.', 'J.......J...J.J.', 'J.......F.......'],
    'pre': ['J...J...J...J.J.', 'J...F...J...J.J.', 'J...J...J...J.J.', 'J...J...F.......'],
    'chorus': ['J...F...J...J.J.', 'J...J...F.......', 'J...J...J...J.J.', 'J...J...J...F...'],
}
_CHORUS_HARD = ['J...J.J.J...J.J.', 'J...J.J.F.......', 'J...J.J.J...J.J.', 'J...J.J.J...F...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J.......F.......', 'J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J.......F.......'],
    'pre': ['J...F.......F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus': ['J...F.......F...', 'J...F...F.......', 'J.......J...F...', 'J...F...J.......', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F...J.......'],
    'verse2': ['J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J.......F.......', 'J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J.......F.......'],
    'pre2': ['J...F.......F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus2': ['J...F.......F...', 'J...F...F.......', 'J.......J...F...', 'J...F...J.......', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F...J.......'],
    'ride': ['J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J.......F.......', 'J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J.......F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J...F...F.......', 'J.......J...F...', 'J...F...J.......', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F...J.......'],
    'tag': ['J...F.......F...', 'J...F...F.......', 'J.......J...F...', 'J...F...J.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...J...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...J...F.......', 'J...J...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...J...F.......'],
    'pre': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus': ['J...F...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J.......'],
    'verse2': ['J...J...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...J...F.......', 'J...J...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...J...F.......'],
    'pre2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus2': ['J...F...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J.......'],
    'ride': ['J...J...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...J...F.......', 'J...J...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...J...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J.......'],
    'tag': ['J...F...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...F...J.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 44: 'trench', 56: 'banner', 63: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
