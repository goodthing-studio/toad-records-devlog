"""Monster Band 第 3 世界第 6 关（番外，30 首新结构）：昆比亚（Cumbia）— 98 BPM, A minor / C major, 4/4, 66 bars (~2:48).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：“嚓—嚓嚓”真实刮瓜（guiro + guiro_s）与反拍吉他和弦 + 康加敲拍。
  * 标志乐器：簧风琴代用手风琴（GMH(21) 手风琴音色 + organ_quiet 低混质感）+ 低音提琴 + 刮瓜。
  * 童话点缀：马林巴（I.marimba()）珠串呼应。
"""
from engine import Song, GMH
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 98
VERSE = ['Am', 'G', 'Am', 'G', 'Am', 'F', 'E7', 'Am']
CHORUS = ['C', 'G', 'Dm', 'Am', 'F', 'C', 'E7', 'Am']
PRE = ['F', 'C', 'Dm', 'E7']
PLAN = ([('intro', c) for c in ['Am', 'G', 'E7', 'Am']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['F', 'E7', 'Am', 'E7']]
        + [('chorus3', c) for c in CHORUS]
        + [('tag', c) for c in ['F', 'E7', 'A', 'A']]
        + [('hits', 'A'), ('end', 'A')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea6-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Deep Sea Cumbia')
P = Pen(S, 3606)
S.part('drums', I.virtuosity_kit(room=0.18), db=-2, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-6, pan=0.22, verb=0.18, hp=100)
S.part('clap', hand_perc(), db=-14, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-1, pan=0, verb=0.06, hp=35)
S.part('gtr', I.nylon_guitar(), db=-6, pan=-0.28, verb=0.22, hp=180, lp=7800)
S.part('acc', GMH(21, bright=(800, 4600), release=0.20, seed=36), db=-5, pan=0.08, verb=0.24,
       hp=180, lp=6200, peq=[(2200, -2.5, 1.0)])
S.part('marimba', I.marimba(), db=-6, pan=0.26, verb=0.24, lp=8000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', gtr='pluck', acc='lead', marimba='lead')

INTRO_A = ['A5:.5 C6:.5 E6:1 C6:1 A5:1', 'G5:.5 B5:.5 D6:1 B5:1 G5:1',
           'G#5:.5 B5:.5 E6:1 D6:1 B5:1', 'A5:.5 C6:.5 E6:1 A5:1 -:1']
VERSE_A = [
    'E5:1 A5:.5 B5:.5 C6:1 A5:1', 'D5:1 G5:.5 A5:.5 B5:1 G5:1',
    'E5:1 A5:.5 C6:.5 B5:1 A5:1', 'G5:.5 B5:.5 D6:1 B5:1 G5:1',
    'A5:1 C6:.5 B5:.5 A5:1 E5:1', 'F5:1 A5:.5 C6:.5 A5:1 F5:1',
    'E5:.5 G#5:.5 B5:1 D6:1 B5:1', 'A5:.5 E5:.5 C5:1 A4:1 -:1',
]
PRE_M = ['F5:1 A5:.5 C6:.5 A5:1 F5:1', 'G5:1 E5:.5 C5:.5 E5:1 G5:1',
         'D5:1 F5:.5 A5:.5 F5:1 D5:1', 'E5:.5 G#5:.5 B5:1 E6:1 B5:1']
CHORUS_M = [
    'E5:1 G5:.5 C6:.5 G5:1 E5:1', 'D5:1 G5:.5 B5:.5 G5:1 D5:1',
    'F5:1 A5:.5 D6:.5 C6:1 A5:1', 'E5:.5 A5:.5 C6:1 A5:1 -:1',
    'F5:1 A5:.5 C6:.5 A5:1 F5:1', 'E5:1 G5:.5 C6:.5 G5:1 E5:1',
    'E5:.5 G#5:.5 B5:1 E6:1 B5:1', 'A5:.5 C6:.5 E6:1 A5:1 -:1',
]
check_bars(INTRO_A + VERSE_A + PRE_M + CHORUS_M)


def cumbia_groove(b, sym, lv):
    # Signature "cha - cha-cha" guiro + offbeat nylon guitar + cumbia bass (1, 2&, 4)
    for t in (0, 1, 2, 3):
        P.raw('perc', [(t, .35, 'guiro', 82 if t in (0, 2) else 72)], b)
    for t in (0.5, 1.5, 2.5, 3.5):
        P.raw('perc', [(t, .20, 'guiro_s', 70)], b)
    P.raw('perc', [(0, .3, 'conga', 64), (1, .25, 'slap', 86), (2, .3, 'conga', 66), (3.5, .3, 'tumba', 80)], b)
    if lv == 2:
        P.raw('perc', [(i, .22, 'cowbell', 74 if i in (0, 2) else 62) for i in range(4)], b)
        P.raw('clap', [(1, .2, 'clap', 76), (3, .2, 'clap', 78)], b)
    r = root(sym, 36)
    vo = voice(sym, 55)
    P.raw('bass', [(0, .7, r, 92), (1.5, .45, r + 4 if 'm' not in sym else r + 3, 76), (2, .65, r + 7, 84), (3, .55, r + 7, 74)], b)
    for t in (0.5, 1.5, 2.5, 3.5):
        P.raw('gtr', [(t, .22, x, 68 + 6 * (lv - 1)) for x in vo], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('acc', [(t, .35, x, 84) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('acc', [(0, 3.8, x, 80) for x in voice(c, 60)], b)
        P.raw('marimba', [(0, 3.0, root(c, 72) + 12, 84)], b)
        continue

    if lv == 0:
        P.raw('perc', [(i, .3, 'guiro', 74) for i in range(4)] + [(i + .5, .18, 'guiro_s', 62) for i in range(4)], b)
        P.raw('drums', [(0, .35, 'kick', 84), (1, .2, 'side', 74), (2, .35, 'kick', 78), (3, .2, 'side', 76)], b)
        if s == 'intro':
            P.add('acc', INTRO_A[b], b, vel=82)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    cumbia_groove(b, c, lv)
    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('acc', VERSE_A[idx], b, vel=86)
        if idx % 2 == 1:
            P.raw('marimba', [(3, .3, voice(c, 72)[-1], 68)], b)
    elif s in ('pre', 'pre2'):
        P.add('marimba', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2', 'chorus3'):
        idx = b - SEC.index(s)
        P.add('acc', CHORUS_M[idx], b, vel=88 + (4 if s == 'chorus3' else 0))
        P.add('marimba', CHORUS_M[idx], b, vel=76)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('marimba' if idx < 4 else 'acc', VERSE_A[idx], b, vel=84)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('marimba', CHORUS_M[(4 + idx) % 8], b, vel=86)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：昆比亚：康加打"咚—嗒、咚嗒"，跳在刮瓜上。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'conga'), ('perc', 'slap'), ('perc', 'tumba'), ('drums', 'kick')],
              'F': [('snare', 'rim')]}   # 12-01：刮瓜去掉——0.67 s 的长刮擦，按键声抬响后像怪叫（试玩反馈），还留在歌里当装饰
_PATS = {
    'verse': ['J...J...J.J.....', 'J...F...J.J.....', 'J...J...J.J.....', 'J...J...F.......'],
    'pre': ['J...J.J.J.J.....', 'J...F...J.J.....', 'J...J.J.J.J.....', 'J...J.J.F.......'],
    'chorus': ['J...J.J.J.J.F...', 'J...J...J.J.F...', 'J...J.J.J.J.F...', 'J...J...F.......'],
}
_CHORUS_HARD = ['J...J.J.J.J.J.J.', 'J...J.J.J.J.F...', 'J...J.J.J.J.J.J.', 'J...J.J.F.......']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......'],
    'pre': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......'],
    'chorus': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'verse2': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......'],
    'pre2': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......'],
    'chorus2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'ride': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'tag': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......'],
    'pre': ['J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......'],
    'chorus': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...F.......', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...F.......'],
    'verse2': ['J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......'],
    'pre2': ['J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......'],
    'chorus2': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...F.......', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...F.......'],
    'ride': ['J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...J.J.J...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...F.......', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...F.......'],
    'tag': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...F.......'],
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
