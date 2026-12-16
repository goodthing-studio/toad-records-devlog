"""Monster Band 第 4 世界第 3 关（30 首新结构）：阿尔卑斯拍鞋舞（Alpine Schuhplattler）— 112 BPM, C major, 4/4, 70 bars (~2:36).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：嘭嚓嘭嚓（1/3 低音大号/低音提琴，2/4 手风琴短点）+ 拍腿拍鞋清脆木拍板（slapstick）+ 牛铃组铃声。
  * 标志乐器：牛铃组（cowbell + agogo_hi/lo）、手风琴（GMH(21)）、短促大号低音（破例，低通 1200 Hz，vel <= 82）。
  * 童话点缀：约德尔跳音短笛（flute_st 高低八度大跳装饰）。
"""
from engine import Song, GMH
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 112
VERSE = ['C', 'C', 'G7', 'C', 'C', 'F', 'G7', 'C']
CHORUS = ['F', 'G7', 'C', 'Am', 'Dm7', 'G7', 'C', 'G7']
PRE = ['F', 'C', 'D7', 'G7']
CHORUS_UP = ['F#', 'G#7', 'C#', 'Bbm', 'Ebm7', 'G#7', 'C#', 'C#']
PLAN = ([('intro', c) for c in ['C', 'F', 'G7', 'C']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['F', 'G7', 'C', 'Ab7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['F#', 'G#7', 'C#', 'C#']]
        + [('hits', 'C#'), ('end', 'C#')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night3-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Alpine Slap-Shoe Polka')
P = Pen(S, 4303)
S.part('drums', I.virtuosity_kit(room=0.18), db=-2, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-7, pan=0.24, verb=0.16, hp=120)
S.part('clap', hand_perc(), db=-14, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('tuba', I.orch('tuba', 'stac'), db=-13, pan=0.10, verb=0.22, hp=35, lp=1200)
S.part('acc', GMH(21, bright=(900, 4800), release=0.16, seed=43), db=-4, pan=-0.16, verb=0.22,
       hp=180, lp=6500, peq=[(2400, -2.5, 1.0)])
S.part('yodel', I.orch('flute', 'stac'), db=-6, pan=0.20, verb=0.24, hp=250, lp=7800)
S.part('glock', I.glock(), db=-13, pan=-0.28, verb=0.24, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', tuba='pluck', acc='lead', yodel='lead', glock='lead')

INTRO_Y = ['C5:.5 G5:.5 E5:.5 C6:.5 G5:1 E5:1', 'F5:.5 C6:.5 A5:.5 F5:.5 A5:1 F5:1',
           'G5:.5 D6:.5 B5:.5 G5:.5 D5:1 G5:1', 'E5:.5 G5:.5 C6:1 G5:1 -:1']
VERSE_A = [
    'E5:.5 G5:.5 C6:1 G5:1 E5:1', 'C5:.5 E5:.5 G5:1 E5:1 C5:1',
    'D5:.5 F5:.5 B5:1 G5:1 D5:1', 'E5:.5 G5:.5 C6:1 G5:1 -:1',
    'G5:.5 E5:.5 C5:1 E5:1 G5:1', 'A5:.5 F5:.5 C5:1 F5:1 A5:1',
    'B5:.5 G5:.5 D5:1 F5:1 D5:1', 'C5:.5 E5:.5 G5:1 C6:1 -:1',
]
PRE_M = ['A5:1 F5:.5 C5:.5 F5:1 A5:1', 'G5:1 E5:.5 C5:.5 E5:1 G5:1',
         'F#5:1 A5:.5 D6:.5 A5:1 F#5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1']
CHORUS_M = [
    'A5:1 F5:.5 C5:.5 F5:1 A5:1', 'B5:.5 G5:.5 D5:1 G5:1 B5:1',
    'C6:1 G5:.5 E5:.5 G5:1 C6:1', 'A5:1 E5:.5 C5:.5 E5:1 A5:1',
    'F5:.5 A5:.5 D6:1 C6:1 A5:1', 'G5:.5 B5:.5 D6:1 G5:1 F5:1',
    'E5:.5 G5:.5 C6:1 G5:1 E5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1',
]
check_bars(INTRO_Y + VERSE_A + PRE_M + CHORUS_M)


def oompah(b, sym, lv):
    r = root(sym, 36)
    vo = voice(sym, 58)
    P.raw('bass', [(0, .5, r, 92), (2, .5, r + 7, 84)], b)
    P.raw('tuba', [(0, .35, r, 78), (2, .35, r + 7, 70)], b)
    P.raw('acc', [(1, .28, x, 70 + 6 * (lv - 1)) for x in vo] + [(3, .28, x, 72 + 6 * (lv - 1)) for x in vo], b)
    P.raw('perc', [(1, .2, 'slapstick', 78 + 6 * (lv - 1)), (3, .2, 'slapstick', 80 + 6 * (lv - 1))], b)
    if lv == 2:
        P.raw('perc', [(1.5, .18, 'slap_soft', 68), (3.5, .18, 'slap_soft', 70)], b)
        P.raw('perc', [(0, .25, 'cowbell', 74), (1, .25, 'agogo_hi', 68), (2, .25, 'cowbell', 72), (3, .25, 'agogo_lo', 68)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('perc', [(t, .2, 'slapstick', 88)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('perc', [(0, .25, 'cowbell', 82)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('acc', [(0, 3.8, x, 82) for x in voice(c, 60)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 82)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 84), (2, .35, 'kick', 78), (1, .25, 'side', 74), (3, .25, 'side', 76)], b)
        P.raw('perc', [(1, .2, 'slapstick', 74), (3, .2, 'slapstick', 76), (0, .25, 'cowbell', 68), (2, .25, 'cowbell', 66)], b)
        if s == 'intro':
            P.add('yodel', INTRO_Y[b], b, vel=80)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    oompah(b, c, lv)
    P.raw('drums', [(0, .45, 'kick', 114 + 4 * lv), (2, .35, 'kick', 82 + 4 * lv),
                    (1, .3, 'snare', 88 + 4 * lv), (3, .3, 'snare', 90 + 4 * lv)], b)
    if b % 4 == 0:
        P.raw('drums', [(0, .6, 'crash', 68)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 34)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 70), (3, .2, 'clap', 72)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('acc', VERSE_A[idx], b, vel=86)
        if idx % 2 == 1:
            vo = voice(c, 72)
            P.raw('yodel', [(3, .2, vo[0], 74), (3.5, .2, vo[-1] + 12, 78)], b)
    elif s in ('pre', 'pre2'):
        P.add('yodel', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('acc', CHORUS_M[idx], b, vel=90)
        P.add('yodel', CHORUS_M[idx], b, vel=76)
        P.add('glock', CHORUS_M[idx], b, vel=64)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('yodel' if idx < 4 else 'acc', VERSE_A[idx], b, vel=84)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('acc', tr(P, CHORUS_M[idx], 1), b, vel=92)
        P.add('yodel', tr(P, CHORUS_M[idx], 1), b, vel=78)
        P.add('glock', tr(P, CHORUS_M[idx], 1), b, vel=68)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('yodel', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=84)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：阿尔卑斯拍鞋舞：打 = 拍鞋（Slapstick）"啪"，嘭嚓之上连拍。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'slapstick'), ('perc', 'slap_soft'), ('drums', 'kick')],
              'F': [('perc', 'cowbell'), ('snare', 'rim'), ('clap', 'clap')]}
_PATS = {
    'verse': ['J.JJJ.F.', 'J.F.J.F.', 'J.JJJ.F.', 'J.J.F...'],
    'pre': ['J.JJJ.JJ', 'J.JJJ.JJ', 'J.JJJ.JJ', 'JJJ.F...'],
    'chorus': ['JJJ.JJF.', 'J.J.JJF.', 'JJJ.JJF.', 'J.J.F...'],
}
_CHORUS_HARD = ['JJJ.JJJJ', 'J.JJJJJ.', 'JJJ.JJJJ', 'JJJ.F...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus': ['J...F...J.......', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J.......J...F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'verse2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus2': ['J...F...J.......', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J.......J...F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'ride': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F...J.......', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J.......J...F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'tag': ['J...F...J.......', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J.J.F...F.......'],
    'chorus': ['J.J.F...J.J.J...', 'J...F...J.J.F...', 'J.J.F...J.J.F...', 'J.J.F...F.......', 'J.J.J...J.J.F...', 'J...J...J.J.F...', 'J.J.F...J.J.F...', 'J.J.F...F.......'],
    'verse2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J.J.F...F.......'],
    'chorus2': ['J.J.F...J.J.J...', 'J...F...J.J.F...', 'J.J.F...J.J.F...', 'J.J.F...F.......', 'J.J.J...J.J.F...', 'J...J...J.J.F...', 'J.J.F...J.J.F...', 'J.J.F...F.......'],
    'ride': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.J.F...J.J.J...', 'J...F...J.J.F...', 'J.J.F...J.J.F...', 'J.J.F...F.......', 'J.J.J...J.J.F...', 'J...J...J.J.F...', 'J.J.F...J.J.F...', 'J.J.F...F.......'],
    'tag': ['J.J.F...J.J.J...', 'J...F...J.J.F...', 'J.J.F...J.J.F...', 'J.J.F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 32: 'trench', 39: 'box', 48: 'banner', 56: 'windup', 63: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
