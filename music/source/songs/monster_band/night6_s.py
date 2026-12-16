"""Monster Band 第 4 世界第 6 关（番外，30 首新结构）：钢琴布吉（Piano Boogie Straight）— 120 BPM, C major, 4/4, 78 bars (~2:42).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：钢琴左手直拍八分音符滚动低音（C2-E2-G2-A2-Bb2-A2-G2-E2）每拍踏稳直拍，无摇摆偏移。
  * 标志乐器：立式酒吧钢琴（upright_piano）左手滚动 + 右手亮脆布吉切分，配低音提琴（upright_bass）。
  * 童话点缀：雪橇铃（sleigh）与木琴（xylophone）冬季星辉。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 120
VERSE = ['C', 'C', 'C', 'C7', 'F', 'F', 'C', 'C']
CHORUS = ['G7', 'F7', 'C', 'C7', 'F', 'G7', 'C', 'G7']
PRE = ['F7', 'F7', 'C', 'G7']
CHORUS_UP = ['Ab7', 'Gb7', 'Db', 'Db7', 'Gb', 'Ab7', 'Db', 'Db']
PLAN = ([('intro', c) for c in ['C', 'F', 'G7', 'C']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['F7', 'G7', 'C', 'Ab7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['Gb', 'Ab7', 'Db', 'Db']]
        + [('hits', 'Db'), ('end', 'Db')])
# Extra 8 bars ride -> let's keep standard 78 or 70? Wait: 78 bars @ 120 BPM = 312 beats = 156s + 6s = 162.3s (~2:42). Wait N is 70 here, let's add bridge2 (8 bars) = 78 bars!
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'ride2': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
PLAN = (PLAN[:52] + [('ride2', c) for c in ['G7', 'F', 'C', 'G7', 'C', 'F', 'G7', 'C']] + PLAN[52:])
N = len(PLAN)
assert N == 78, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night6-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Snowy Cabin Boogie')
P = Pen(S, 4606)
S.part('drums', I.virtuosity_kit(room=0.18), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-10, pan=0.26, verb=0.16, hp=140)
S.part('clap', hand_perc(), db=-14, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('piano', I.upright_piano(), db=-3, pan=-0.06, verb=0.22, hp=80)
S.part('xylo', I.xylophone(), db=-8, pan=0.24, verb=0.24, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', piano='pluck', xylo='lead')

INTRO_P = ['C5:.5 E5:.5 G5:.5 A5:.5 G5:1 E5:1', 'F5:.5 A5:.5 C6:1 A5:1 F5:1',
           'G5:.5 B5:.5 D6:1 B5:1 G5:1', 'E5:.5 G5:.5 C6:1 G5:1 -:1']
VERSE_P = [
    'E5:.5 G5:.5 C6:.5 A5:.5 G5:1 E5:1', 'G5:.5 E5:.5 C5:.5 D5:.5 E5:1 -:1',
    'E5:.5 G5:.5 C6:.5 A5:.5 G5:1 E5:1', 'Bb5:.5 G5:.5 E5:.5 D5:.5 C5:1 -:1',
    'A5:.5 C6:.5 F6:.5 D6:.5 C6:1 A5:1', 'F5:.5 A5:.5 C6:.5 A5:.5 F5:1 -:1',
    'G5:.5 E5:.5 C5:.5 D5:.5 E5:1 G5:1', 'C5:.5 E5:.5 G5:1 C6:1 -:1',
]
PRE_M = ['A5:1 C6:.5 Eb6:.5 C6:1 A5:1', 'F5:1 A5:.5 C6:.5 A5:1 F5:1',
         'E5:1 G5:.5 C6:.5 G5:1 E5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1']
CHORUS_M = [
    'D6:1 B5:.5 G5:.5 B5:1 D6:1', 'C6:1 A5:.5 F5:.5 A5:1 C6:1',
    'G5:1 E5:.5 C5:.5 E5:1 G5:1', 'Bb5:.5 G5:.5 E5:1 C5:1 -:1',
    'A5:.5 C6:.5 F6:1 C6:1 A5:1', 'B5:.5 D6:.5 G6:1 D6:1 B5:1',
    'C6:.5 G5:.5 E5:1 G5:1 C6:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1',
]
check_bars(INTRO_P + VERSE_P + PRE_M + CHORUS_M)


def boogie_lh(b, sym, v=76):
    r = root(sym, 36)
    # 8th-note rolling boogie bass: R - 3 - 5 - 6 - b7 - 6 - 5 - 3
    ivs = (0, 4, 7, 9, 10, 9, 7, 4)
    P.raw('piano', [(i * .5, .42, r + ivs[i], clip(v if i % 2 == 0 else v - 10)) for i in range(8)], b)
    P.raw('bass', [(0, .8, r, v + 8), (1, .7, r + 4, v - 2), (2, .8, r + 7, v + 4), (3, .7, r + 9, v - 2)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('piano', [(t, .35, x, 88) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('perc', [(0, .5, 'sleigh', 84)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 4.0, x, 86) for x in voice(c, 60)], b)
        P.raw('xylo', [(0, 3.0, root(c, 72) + 12, 84)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 84), (2, .35, 'kick', 78), (1, .25, 'side', 76), (3, .25, 'side', 78)], b)
        P.raw('perc', [(i, .20, 'sleigh', 68 if i in (0, 2) else 52) for i in range(4)], b)
        boogie_lh(b, c, 70)
        if s == 'intro':
            P.add('piano', INTRO_P[b], b, vel=82)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 60 if i % 2 == 0 else 38)], b)
    P.raw('perc', [(i, .20, 'sleigh', 72 if i in (1, 3) else 54) for i in range(4)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 80), (3, .2, 'clap', 82)], b)
    boogie_lh(b, c, 74 + 6 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('piano', VERSE_P[idx], b, vel=88)
        if idx % 2 == 1:
            P.raw('xylo', [(3, .25, voice(c, 72)[-1], 70)], b)
    elif s in ('pre', 'pre2'):
        P.add('piano', PRE_M[b - SEC.index(s)], b, vel=88)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('piano', CHORUS_M[idx], b, vel=92)
        P.add('xylo', CHORUS_M[idx], b, vel=72)
    elif s in ('ride', 'ride2'):
        idx = b - SEC.index(s)
        P.add('xylo' if s == 'ride' else 'piano', VERSE_P[idx], b, vel=86)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('piano', tr(P, CHORUS_M[idx], 1), b, vel=94)
        P.add('xylo', tr(P, CHORUS_M[idx], 1), b, vel=76)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('piano', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=92)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：钢琴布吉：左手每拍两下的滚动低音，打在"咚嗒"上。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('drums', 'side'), ('perc', 'sleigh')],
              'F': [('snare', 'rim'), ('drums', 'snare'), ('clap', 'clap')]}
_PATS = {
    'verse': ['J.J.J.F.', 'J.F.J.J.', 'J.J.J.F.', 'J.J.F...'],
    'pre': ['J.JJJ.F.', 'J.JJJ.J.', 'J.JJJ.F.', 'J.JJF...'],
    'chorus': ['J.JJJ.JJ', 'J.JJJ.F.', 'J.JJJ.JJ', 'JJJ.F...'],
}
_CHORUS_HARD = ['JJJJJ.JJ', 'J.JJJJJ.', 'JJJJJ.JJ', 'JJJ.F...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'chorus': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F...J.......', 'J...F.......F...', 'J...F...F.......'],
    'verse2': ['J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'chorus2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F...J.......', 'J...F.......F...', 'J...F...F.......'],
    'ride': ['J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'ride2': ['J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F...J.......', 'J...F.......F...', 'J...F...F.......'],
    'tag': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre': ['J...F...J...F...', 'J...F...J...F...', 'J...J.J.J...F...', 'J...F...F.......'],
    'chorus': ['J.J.F...J...F...', 'J...F...J.J.F...', 'J.J.F...J...F...', 'J.J.F...F.......', 'J.J.F...J...F...', 'J...F...J.J.J...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'verse2': ['J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre2': ['J...F...J...F...', 'J...F...J...F...', 'J...J.J.J...F...', 'J...F...F.......'],
    'chorus2': ['J.J.F...J...F...', 'J...F...J.J.F...', 'J.J.F...J...F...', 'J.J.F...F.......', 'J.J.F...J...F...', 'J...F...J.J.J...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'ride': ['J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'ride2': ['J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.J.F...J...F...', 'J...F...J.J.F...', 'J.J.F...J...F...', 'J.J.F...F.......', 'J.J.F...J...F...', 'J...F...J.J.J...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'tag': ['J.J.F...J...F...', 'J...F...J.J.F...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 44: 'trench', 52: 'windup', 56: 'banner', 67: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
