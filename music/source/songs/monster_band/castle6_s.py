"""Monster Band 第 5 世界第 6 关（番外 · 全游压轴，30 首新结构）：马戏团进行曲（Circus March Finale）— 126 BPM, Bb major -> Eb major Trio, 4/4, 80 bars (~2:38).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：小军鼓滚奏进拍 + 马戏团欢快“嘭嚓嘭嚓”进行曲！
  * 标志乐器：破例短大号低音（tuba stac，lp=1200 Hz，vel <= 84）+ 短笛亮色高跳（flute_st + glock 高八度）+ 手铃（hand_chimes）+ 碰钹（crash_s）。
  * 童话点缀：弹音锯/Flexatone（flex）滑稽亮音与木琴（I.xylophone()）马戏团滚奏欢庆回家！
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 126
STRAIN_A = ['Bb', 'F7', 'Bb', 'F7', 'Gm', 'Cm7', 'F7', 'Bb']
TRIO = ['Eb', 'Eb', 'Bb7', 'Eb', 'Ab', 'Eb', 'Bb7', 'Eb']
PRE = ['Cm7', 'F7', 'Dm7', 'F7']
PLAN = ([('intro', c) for c in ['F7', 'F7', 'Bb', 'F7']]
        + [('verse', c) for c in STRAIN_A]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in TRIO]
        + [('verse2', c) for c in STRAIN_A]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in TRIO]
        + [('ride', c) for c in STRAIN_A]
        + [('ride2', c) for c in TRIO]
        + [('break', c) for c in ['Ab', 'Bb7', 'Eb', 'Bb7']]
        + [('chorus3', c) for c in TRIO]
        + [('tag', c) for c in ['Ab', 'Bb7', 'Eb', 'Eb']]
        + [('hits', 'Eb'), ('end', 'Eb')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'ride2': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 78, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('castle6-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Grand Finale Circus')
P = Pen(S, 5606)
S.part('drums', I.virtuosity_kit(room=0.20), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-8, pan=0.25, verb=0.18, hp=140, lp=8500)
S.part('clap', hand_perc(), db=-13, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('tuba', I.orch('tuba', 'stac'), db=-12, pan=0.10, verb=0.22, hp=35, lp=1200)
S.part('piano', I.upright_piano(), db=-5, pan=-0.20, verb=0.20, hp=160)
S.part('picc', I.orch('flute', 'stac'), db=-4, pan=0.08, verb=0.26, hp=250, lp=8200, peq=[(2800, -2, 1.0)])
S.part('xylo', I.xylophone(), db=-4, pan=-0.10, verb=0.22, lp=9200)
S.part('glock', I.glock(), db=-12, pan=0.30, verb=0.26, lp=9200)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', tuba='pluck', piano='pluck', picc='lead', xylo='lead', glock='lead')

INTRO_X = ['C6:.5 A5:.5 F5:.5 C5:.5 A4:1 F4:1', 'F5:.5 A5:.5 C6:.5 A5:.5 F5:1 C5:1',
           'Bb5:.5 F5:.5 D5:.5 F5:.5 Bb5:1 F5:1', 'F5:1 G5:1 A5:1 C6:1']
STRAIN_M = [
    'Bb5:.5 D6:.5 F6:1 D6:1 Bb5:1', 'A5:.5 C6:.5 F6:1 C6:1 A5:1',
    'Bb5:.5 F5:.5 D5:1 F5:1 Bb5:1', 'A5:.5 G5:.5 F5:1 C5:1 -:1',
    'G5:.5 Bb5:.5 D6:1 Bb5:1 G5:1', 'C5:.5 Eb5:.5 G5:1 C6:1 G5:1',
    'A5:.5 C6:.5 F6:1 C6:1 A5:1', 'Bb5:.5 F5:.5 D5:1 Bb4:1 -:1',
]
PRE_M = ['C5:1 Eb5:.5 G5:.5 C6:1 G5:1', 'A5:1 F5:.5 C5:.5 F5:1 A5:1',
         'F5:1 D5:.5 A4:.5 D5:1 F5:1', 'C6:1 A5:.5 F5:.5 C5:1 -:1']
TRIO_M = [
    'G5:1 Bb5:.5 Eb6:.5 Bb5:1 G5:1', 'Eb5:.5 G5:.5 Bb5:1 Eb6:1 G5:1',
    'F5:1 Ab5:.5 D6:.5 Bb5:1 F5:1', 'G5:.5 Bb5:.5 Eb6:1 Bb5:1 G5:1',
    'C6:1 Ab5:.5 Eb5:.5 Ab5:1 C6:1', 'Bb5:.5 G5:.5 Eb5:1 Bb4:1 Eb5:1',
    'F5:.5 Ab5:.5 Bb5:1 D6:1 Bb5:1', 'Eb5:.5 G5:.5 Bb5:1 Eb6:1 -:1',
]
check_bars(INTRO_X + STRAIN_M + PRE_M + TRIO_M)


def march_oompah(b, sym, lv):
    r = root(sym, 36)
    vo = voice(sym, 58)
    P.raw('bass', [(0, .5, r, 92), (2, .5, r + 7, 84)], b)
    P.raw('tuba', [(0, .35, r, 80), (2, .35, r + 7, 74)], b)
    P.raw('piano', [(1, .28, x, 72 + 6 * (lv - 1)) for x in vo] + [(3, .28, x, 72 + 6 * (lv - 1)) for x in vo], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('perc', [(t, .5, 'crash_s', 74)], b)
            P.raw('bass', [(t, .45, root(c, 36), 96)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 88)], b)
        P.raw('perc', [(0, 1.2, 'flex', 76)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 4.0, x, 86) for x in voice(c, 58)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 86)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 84), (2, .35, 'kick', 78)] + [(i * .25, .18, 'snare', 56 + 3 * (i % 4)) for i in range(16)], b)
        if s == 'intro':
            P.add('xylo', INTRO_X[b], b, vel=84)
            if b == 0:
                P.raw('perc', [(0, 1.0, 'flex', 72)], b)
        elif b == SEC.index('break') + 3:
            P.raw('perc', [(3, .8, 'flex', 74)], b)
        continue

    march_oompah(b, c, lv)
    P.raw('drums', [(0, .4, 'kick', 104 + 4 * lv), (2, .4, 'kick', 94 + 4 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 80), (3, .2, 'clap', 82)], b)
        if b % 4 == 0:
            P.raw('perc', [(0, .6, 'crash_s', 64)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('xylo', STRAIN_M[idx], b, vel=90)
        P.add('picc', STRAIN_M[idx], b, vel=76)
    elif s in ('pre', 'pre2'):
        P.add('xylo', PRE_M[b - SEC.index(s)], b, vel=86)
        P.add('glock', PRE_M[b - SEC.index(s)], b, vel=72)
    elif s in ('chorus', 'chorus2', 'chorus3'):
        idx = b - SEC.index(s)
        P.add('picc', TRIO_M[idx], b, vel=86)
        P.add('xylo', TRIO_M[idx], b, vel=88)
        P.add('glock', TRIO_M[idx], b, vel=74)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('xylo', STRAIN_M[idx], b, vel=88)
    elif s == 'ride2':
        idx = b - SEC.index('ride2')
        P.add('picc', TRIO_M[idx], b, vel=84)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('xylo', TRIO_M[(4 + idx) % 8], b, vel=92)
        P.add('glock', TRIO_M[(4 + idx) % 8], b, vel=78)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：马戏团进行曲（终章）：嘭嚓的进行曲，跳在军鼓上（126 BPM，普通不连八分）。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('drums', 'side')],
              'F': [('snare', 'rim'), ('drums', 'snare'), ('perc', 'crash_s')]}
_PATS = {
    'verse': ['J.J.J.F.', 'J...J.J.', 'J.J.J.F.', 'J.J.F...'],
    'pre': ['J.J.J.F.', 'J.J.J.J.', 'J.J.J.F.', 'F...J...'],
    'chorus': ['J.J.J.F.', 'J..J..F.', 'J.J.J.F.', 'F...J.J.'],
}
_CHORUS_HARD = ['J.JJJ.JJ', 'J.JJ.JJ.', 'J.JJJ.JJ', 'F...J.J.']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J.......J...F...', 'J...F...J.......', 'J...F...F.......', 'J...F.......F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'pre': ['J...F...J.......', 'J...F.......F...', 'J...F.......F...', 'F.......J.......'],
    'chorus': ['J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'F.......J.......', 'J...F...J.......', 'J.....J.....F...', 'J...F.......F...', 'F.......J.......'],
    'verse2': ['J...F.......F...', 'J.......J...F...', 'J...F...J.......', 'J...F...F.......', 'J...F.......F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'pre2': ['J...F...J.......', 'J...F.......F...', 'J...F.......F...', 'F.......J.......'],
    'chorus2': ['J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'F.......J.......', 'J...F...J.......', 'J.....J.....F...', 'J...F.......F...', 'F.......J.......'],
    'ride': ['J...F.......F...', 'J.......J...F...', 'J...F...J.......', 'J...F...F.......', 'J...F.......F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'ride2': ['J...F.......F...', 'J.......J...F...', 'J...F...J.......', 'J...F...F.......', 'J...F.......F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'F.......J.......', 'J...F...J.......', 'J.....J.....F...', 'J...F.......F...', 'F.......J.......'],
    'tag': ['J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'F.......J.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'F...J...J.......'],
    'chorus': ['J...F...J...F...', 'J...J.J...J.F...', 'J...F...J...F...', 'F.......J.......', 'J...F...J...J.J.', 'J...J.J...J.F...', 'J...F...J...F...', 'F.......J.......'],
    'verse2': ['J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'F...J...J.......'],
    'chorus2': ['J...F...J...F...', 'J...J.J...J.F...', 'J...F...J...F...', 'F.......J.......', 'J...F...J...J.J.', 'J...J.J...J.F...', 'J...F...J...F...', 'F.......J.......'],
    'ride': ['J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'ride2': ['J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...J...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F...J...F...', 'J...J.J...J.F...', 'J...F...J...F...', 'F.......J.......', 'J...F...J...J.J.', 'J...J.J...J.F...', 'J...F...J...F...', 'F.......J.......'],
    'tag': ['J...F...J...F...', 'J...J.J...J.F...', 'J...F...J...F...', 'F.......J.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 31: 'box', 36: 'trench', 44: 'windup', 56: 'banner', 68: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
