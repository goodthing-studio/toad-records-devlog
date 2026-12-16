"""Monster Band 第 2 世界第 3 关（30 首新结构）：中国风庙会（Chinese Temple Fair）— 112 BPM, D 五声大调, 4/4, 76 bars (~2:43).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：锣鼓经“咚锵咚锵 / 咚咚锵”堂鼓（taiko don/dok）、小钹（crash_s）、小锣（gong_p）、梆子（wood_hi/lo）每拍稳落地。
  * 标志乐器：越南筝代古筝（I.dan_tranh()）+ 吹奏呼吸感竹笛（flute vibrato+scoop）+ 陶笛（ocarina()）；遵守仓内规约不用合成感强的二胡。
  * 童话点缀：陶笛 + 钟琴清脆灵动（第 1 小节就出场）。
"""
from engine import Song, midi
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc, ocarina

F.EP = 'piano'
BPM = 112
SEC_A = ['D', 'D', 'A', 'D', 'G', 'D', 'A', 'D']
SEC_B = ['G', 'D', 'Bm', 'A', 'G', 'A', 'D', 'D']
PRE = ['Em', 'A', 'G', 'A']
PLAN = ([('intro', c) for c in ['D', 'A', 'G', 'D']]
        + [('verse', c) for c in SEC_A]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in SEC_B]
        + [('verse2', c) for c in SEC_A]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in SEC_B]
        + [('ride', c) for c in SEC_A]
        + [('break', c) for c in ['G', 'A', 'G', 'A']]
        + [('chorus3', c) for c in SEC_B]
        + [('tag', c) for c in ['G', 'A', 'D', 'D']]
        + [('hits', 'D'), ('end', 'D')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest3-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Lantern Fair Parade')
P = Pen(S, 2303)
S.part('drums', I.virtuosity_kit(room=0.20), db=-3, pan=0, verb=0.14)
S.part('taiko', I.taiko_kit(), db=-2, pan=0, verb=0.22)
S.part('perc', hand_perc(), db=-8, pan=0.25, verb=0.20, lp=8500, peq=[(3400, -3, 1.0)])
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('zheng', I.dan_tranh(), db=-4, pan=-0.26, verb=0.24, hp=180, lp=9000)
S.part('dizi', I.orch('flute', 'sus', vibrato=(10, 5.1, 0.28), scoop=(45, 0.20)), db=-3, pan=0.08, verb=0.28,
       hp=220, lp=7800, peq=[(2800, -2, 1.0)])
S.part('oca', ocarina(), db=-6, pan=0.22, verb=0.28, hp=250, lp=7200)
S.part('glock', I.glock(), db=-15, pan=0.32, verb=0.26, lp=9000)
S.dyn[0] = -4.0
S.dyn[1] = -3.0
P.feel.update(bass='pluck', zheng='pluck', dizi='lead', oca='lead', glock='lead')

INTRO_Z = ['D5:.5 E5:.5 F#5:.5 A5:.5 B5:1 A5:1', 'A5:.5 B5:.5 D6:.5 B5:.5 A5:1 F#5:1',
           'B5:.5 A5:.5 F#5:.5 E5:.5 D5:1 E5:1', 'F#5:.5 E5:.5 D5:.5 B4:.5 D5:1 -:1']
VERSE_Z = [
    'D5:1 F#5:.5 A5:.5 B5:1 A5:1', 'F#5:.5 E5:.5 D5:.5 E5:.5 F#5:1 -:1',
    'A5:1 E5:.5 F#5:.5 A5:1 B5:1', 'D6:.5 B5:.5 A5:.5 F#5:.5 D5:1 -:1',
    'B5:1 G5:.5 A5:.5 B5:1 D6:1', 'A5:.5 F#5:.5 D5:.5 E5:.5 F#5:1 -:1',
    'E5:.5 F#5:.5 A5:.5 B5:.5 A5:1 E5:1', 'D5:.5 F#5:.5 A5:.5 D6:.5 D5:1 -:1',
]
PRE_M = ['E5:1 B5:1 A5:1 F#5:1', 'E5:.5 F#5:.5 A5:1 B5:1 A5:1',
         'B5:1 D6:1 B5:1 A5:1', 'A5:.5 B5:.5 D6:1 E6:1 A5:1']
CHORUS_D = [
    'B5:1 D6:1 B5:.5 A5:.5 F#5:1', 'A5:1 F#5:.5 E5:.5 D5:1 -:1',
    'F#5:1 B5:.5 A5:.5 F#5:1 E5:1', 'A5:.5 B5:.5 D6:1 A5:1 -:1',
    'B5:.5 D6:.5 E6:1 D6:.5 B5:.5 A5:1', 'E6:1 D6:.5 B5:.5 A5:1 F#5:1',
    'D5:.5 E5:.5 F#5:.5 A5:.5 D6:1 A5:1', 'B5:.5 A5:.5 F#5:.5 E5:.5 D5:1 -:1',
]
check_bars(INTRO_Z + VERSE_Z + PRE_M + CHORUS_D)

PENTA = {'D': ('D4', 'F#4', 'A4', 'D5', 'F#5'), 'A': ('A3', 'E4', 'A4', 'B4', 'E5'),
         'G': ('G3', 'D4', 'G4', 'B4', 'D5'), 'Bm': ('B3', 'F#4', 'B4', 'D5', 'F#5'),
         'Em': ('E4', 'B4', 'E5', 'F#5', 'A5')}


def zheng_arp(b, sym, v=74):
    ns = [midi(x) for x in PENTA.get(sym, PENTA['D'])]
    pts = [ns[0], ns[2], ns[3], ns[4], ns[3], ns[2], ns[1], ns[3]]
    P.raw('zheng', [(i * .5, .45, pts[i], clip(v - (0 if i % 2 == 0 else 8))) for i in range(8)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 110), (t, .35, 'snare', 100)], b)
            P.raw('taiko', [(t, .5, 'don', 112)], b)
            P.raw('perc', [(t, .8, 'crash_s', 68)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 110), (0, .8, 'crash', 84)], b)
        P.raw('taiko', [(0, .9, 'don', 112)], b)
        P.raw('perc', [(0, 4.0, 'gong_p', 72)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 90)], b)
        P.raw('zheng', [(k * .05, 4.0 - k * .05, midi(x), 84) for k, x in enumerate(PENTA['D'])], b)
        P.raw('glock', [(0, 3.0, midi('D6'), 80)], b)
        continue

    if lv == 0:
        P.raw('perc', [(i, .2, 'wood_hi' if i in (1, 3) else 'wood_lo', 82 if i == 0 else 72) for i in range(4)], b)
        P.raw('taiko', [(0, .4, 'don', 88), (2, .4, 'dok', 80)], b)
        P.raw('drums', [(0, .3, 'kick', 82), (1, .2, 'side', 76), (2, .3, 'kick', 74), (3, .2, 'side', 76)], b)
        if b == 0:
            P.raw('perc', [(0, 2.5, 'gong_p', 62)], b)
        if s == 'intro':
            P.add('zheng', INTRO_Z[b], b, vel=82)
            P.add('oca', INTRO_Z[b], b, vel=68)
        elif b == SEC.index('break') + 3:
            P.raw('taiko', [(2.5, .25, 'shime', 72), (3, .25, 'shime', 80), (3.5, .25, 'shime', 88), (3.75, .2, 'don', 96)], b)
        continue

    # Level 1 & 2: 锣鼓经 + straight 4/4 beat
    P.raw('taiko', [(0, .45, 'don', 100 + 8 * (lv - 1)), (1, .3, 'ka', 78), (2, .45, 'dok', 90), (3, .3, 'ka', 80)], b)
    P.raw('perc', [(i, .22, 'wood_hi' if i in (1, 3) else 'wood_lo', 82) for i in range(4)], b)
    if lv == 2:
        P.raw('perc', [(1, .4, 'crash_s', 62), (3, .4, 'crash_s', 60)], b)
        if b % 4 == 0:
            P.raw('perc', [(0, 2.5, 'gong_p', 68)], b)
    P.raw('drums', [(0, .4, 'kick', 98 + 6 * lv), (2, .4, 'kick', 88 + 6 * lv),
                    (1, .3, 'snare', 92 + 4 * lv), (3, .3, 'snare', 94 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 54 if i % 2 == 0 else 34)], b)

    P.raw('bass', [(0, .85, root(c, 36), 86 + 6 * (lv - 1)), (2, .8, root(c, 36) + 7, 74 + 4 * (lv - 1))], b)
    zheng_arp(b, c, 74 + 6 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('oca', VERSE_Z[idx], b, vel=82 if s == 'verse' else 88)
        P.raw('glock', [(3, .25, midi(PENTA.get(c, PENTA['D'])[-1]), 64)], b)
    elif s in ('pre', 'pre2'):
        P.add('dizi', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2', 'chorus3'):
        idx = b - SEC.index(s)
        P.add('dizi', CHORUS_D[idx], b, vel=88 + (4 if s == 'chorus3' else 0))
        P.add('oca', CHORUS_D[idx], b, vel=68)
        P.add('glock', CHORUS_D[idx], b, vel=62)
    elif s == 'ride':
        idx = b - SEC.index(s)
        P.add('oca' if idx < 4 else 'dizi', VERSE_Z[idx], b, vel=86)
    elif s == 'tag':
        idx = b - SEC.index(s)
        P.add('dizi', CHORUS_D[(4 + idx) % 8], b, vel=88)
        P.add('glock', CHORUS_D[(4 + idx) % 8], b, vel=66)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：中国风庙会：打 = 太鼓"咚"，跳 = 钹"锵"；锣鼓经"咚 咚咚 锵"。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('taiko', 'don'), ('taiko', 'dok'), ('taiko', 'ka'), ('drums', 'kick')],
              'F': [('perc', 'crash_s'), ('taiko', 'ka')]}
_PATS = {
    'verse': ['J.J.J.F.', 'J.J.JJJ.', 'J.J.J.F.', 'J..JF...'],
    'pre': ['J.JJJ.F.', 'J.JJJ.J.', 'J.JJJ.F.', 'JJJ.F...'],
    'chorus': ['J.JJF...', 'J.JJF...', 'J.JJJ.JJ', 'JJJ.F...'],
}
_CHORUS_HARD = ['J.JJJ.JJ', 'JJJ.F...', 'J.JJJ.JJ', 'JJJJF...']
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通：每小节约 3 下、相邻两下 ≥ 0.75 拍（forest1–3 手写正拍骨架 + 副歌乐句 1 个切分；forest4–6 保留各自的 3-3-2 切分型、按歌里这一格的起音强度整形）。
# 困难：普通的每一下都在，再加歌里原来手写的困难型里「歌里真有起音」的反拍 / 补拍，八分连着 ≤ 3；每小节都写明（PLAYER_HARD_FULL）。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J.......J.......', 'J.......J...F...', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J.......J...F...', 'J.......J.......', 'J...F...J...F...'],
    'pre': ['J.......J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J...F...'],
    'chorus': ['J...F...J.......', 'J.....J.J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.....J.J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'verse2': ['J.......J.......', 'J.......J...F...', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J.......J...F...', 'J.......J.......', 'J...F...J...F...'],
    'pre2': ['J.......J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J...F...'],
    'chorus2': ['J...F...J.......', 'J.....J.J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.....J.J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'ride': ['J.......J.......', 'J.......J...F...', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J.......J...F...', 'J.......J.......', 'J...F...J...F...'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...F...'],
    'chorus3': ['J...F...J.......', 'J.....J.J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.....J.J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'tag': ['J...F...J.......', 'J.....J.J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J.......J.......', 'J.......J.J.F...', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J.......J.J.F...', 'J.......J.......', 'J...F...J...F...'],
    'pre': ['J.......J.......', 'J...F...J.......', 'J...F...J...F...', 'J.J.F...J...F...'],
    'chorus': ['J...F...J.......', 'J...J.J.J...F...', 'J...F...J.......', 'J.J.F...J...F...', 'J...F...J.......', 'J...J.J.J...F...', 'J...F...J.......', 'J.J.F...J...F...'],
    'verse2': ['J.......J.......', 'J.......J.J.F...', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J.......J.J.F...', 'J.......J.......', 'J...F...J...F...'],
    'pre2': ['J.......J.......', 'J...F...J.......', 'J...F...J...F...', 'J.J.F...J...F...'],
    'chorus2': ['J...F...J.......', 'J...J.J.J...F...', 'J...F...J.......', 'J.J.F...J...F...', 'J...F...J.......', 'J...J.J.J...F...', 'J...F...J.......', 'J.J.F...J...F...'],
    'ride': ['J.......J.......', 'J.......J.J.F...', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J.......J.J.F...', 'J.......J.......', 'J...F...J...F...'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...F...'],
    'chorus3': ['J...F...J.......', 'J...J.J.J...F...', 'J...F...J.......', 'J.J.F...J...F...', 'J...F...J.......', 'J...J.J.J...F...', 'J...F...J.......', 'J.J.F...J...F...'],
    'tag': ['J...F...J.......', 'J...J.J.J...F...', 'J...F...J.......', 'J.J.F...J...F...'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 44: 'banner', 59: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
