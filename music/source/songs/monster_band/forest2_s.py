"""Monster Band 第 2 世界第 2 关（30 首新结构）：凯尔特里尔舞（Celtic Reel）— 110 BPM, G major, 4/4, 76 bars (~2:46).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：连续八分音符流动与框鼓（Frame Drum / Bodhran）1、3 拍重击，直拍每拍稳稳落地。
  * 标志乐器：无揉音长笛模拟锡口哨（flute stac + non-vib sus）+ 竖琴琶音（I.harp()）+ 框鼓（frame_drum()）。
  * 童话点缀：钟琴（I.glock()）精灵火花，与长笛一唱一和。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import frame_drum, hand_perc

F.EP = 'piano'
BPM = 110
PART_A = ['G', 'G', 'Em', 'D', 'G', 'C', 'D', 'G']
PART_B = ['Em', 'C', 'G', 'D', 'Em', 'C', 'Am', 'D']
PART_A_UP = ['A', 'A', 'F#m', 'E', 'A', 'D', 'E', 'A']
PLAN = ([('intro', c) for c in ['G', 'Em', 'C', 'D']]
        + [('verse', c) for c in PART_A]
        + [('pre', c) for c in ['Am', 'D', 'C', 'D']]
        + [('chorus', c) for c in PART_B]
        + [('verse2', c) for c in PART_A]
        + [('pre2', c) for c in ['Am', 'D', 'C', 'D']]
        + [('chorus2', c) for c in PART_B]
        + [('ride', c) for c in PART_A]
        + [('break', c) for c in ['Em', 'C', 'Am', 'D']]
        + [('chorus3', c) for c in PART_A_UP]
        + [('tag', c) for c in ['D', 'E', 'A', 'A']]
        + [('hits', 'A'), ('end', 'A')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest2-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Emerald Glade Reel')
P = Pen(S, 2202)
S.part('drums', I.virtuosity_kit(room=0.20), db=-2, pan=0, verb=0.14)
S.part('bodhran', frame_drum(), db=-3, pan=0.15, verb=0.18, hp=55)
S.part('perc', hand_perc(), db=-12, pan=-0.25, verb=0.16)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('harp', I.harp(), db=-4, pan=-0.28, verb=0.26, hp=140, lp=9000)
S.part('flute', I.orch('flute', 'sus'), db=-4, pan=0.06, verb=0.26, hp=220, lp=7500, peq=[(2800, -2, 1.0)])
S.part('flute_st', I.orch('flute', 'stac'), db=-5, pan=0.12, verb=0.22, hp=220, lp=7800)
S.part('glock', I.glock(), db=-14, pan=0.30, verb=0.26, lp=9000, peq=[(3000, -3, 1.0)])
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', harp='pluck', flute='lead', flute_st='lead', glock='lead')

INTRO_H = ['G4:.5 B4:.5 D5:.5 G5:.5 D5:.5 B4:.5 G4:1', 'E4:.5 G4:.5 B4:.5 E5:.5 B4:.5 G4:.5 E4:1',
           'C4:.5 E4:.5 G4:.5 C5:.5 E5:.5 C5:.5 G4:1', 'D4:.5 F#4:.5 A4:.5 D5:.5 A4:1 -:1']
REEL_A = [
    'G5:.5 A5:.5 B5:.5 G5:.5 A5:.5 B5:.5 D6:1', 'B5:.5 A5:.5 G5:.5 F#5:.5 G5:1 D5:1',
    'E5:.5 F#5:.5 G5:.5 E5:.5 G5:.5 B5:.5 E6:1', 'D6:.5 C6:.5 B5:.5 A5:.5 F#5:1 D5:1',
    'G5:.5 A5:.5 B5:.5 D6:.5 B5:.5 G5:.5 D5:1', 'E5:.5 G5:.5 C6:.5 B5:.5 A5:.5 G5:.5 E5:1',
    'F#5:.5 G5:.5 A5:.5 B5:.5 C6:.5 A5:.5 F#5:1', 'G5:.5 B5:.5 D6:.5 B5:.5 G5:1 -:1',
]
REEL_B = [
    'E5:.5 F#5:.5 G5:.5 A5:.5 B5:1 G5:1', 'C5:.5 D5:.5 E5:.5 G5:.5 C6:1 E5:1',
    'G5:.5 A5:.5 B5:.5 D6:.5 B5:1 G5:1', 'F#5:.5 G5:.5 A5:.5 D6:.5 A5:1 F#5:1',
    'E5:.5 G5:.5 B5:.5 E6:.5 D6:1 B5:1', 'C6:.5 B5:.5 A5:.5 G5:.5 E5:1 C5:1',
    'A4:.5 C5:.5 E5:.5 A5:.5 G5:.5 E5:.5 C5:1', 'D5:.5 F#5:.5 A5:.5 C6:.5 A5:1 -:1',
]
PRE_R = ['A4:.5 C5:.5 E5:.5 G5:.5 E5:1 C5:1', 'D5:.5 F#5:.5 A5:.5 C6:.5 A5:1 F#5:1',
         'E5:.5 G5:.5 C6:.5 B5:.5 G5:1 E5:1', 'D5:.5 F#5:.5 A5:.5 D6:.5 A5:1 -:1']
check_bars(INTRO_H + REEL_A + REEL_B + PRE_R)


def harp_reel(b, sym, v=72):
    vo = voice(sym, 52)
    r = vo[0] - 12
    pts = [r, vo[0], vo[1], vo[-1], r + 7, vo[1], vo[-1], vo[0]]
    P.raw('harp', [(i * .5, .45, pts[i], clip(v - (0 if i % 2 == 0 else 8))) for i in range(8)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 110), (t, .35, 'snare', 100)], b)
            P.raw('bodhran', [(t, .4, 'lo', 105)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('harp', [(t, .5, x, 86) for x in voice(c, 55)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 110), (0, .8, 'crash', 86)], b)
        P.raw('bodhran', [(0, .7, 'lo', 110)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 90)], b)
        P.raw('harp', [(k * .05, 4.0 - k * .05, x, 82) for k, x in enumerate(voice(c, 55))], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 82)], b)
        continue

    if lv == 0:
        P.raw('bodhran', [(0, .4, 'lo', 86), (1, .3, 'hi', 68), (2, .4, 'lo', 82), (3, .3, 'hi', 72), (3.5, .2, 'hi_m', 56)], b)
        P.raw('drums', [(0, .3, 'kick', 80), (1, .2, 'side', 74), (2, .3, 'kick', 74), (3, .2, 'side', 76)], b)
        harp_reel(b, c, 64)
        if s == 'intro':
            P.add('glock', INTRO_H[b], b, vel=68)
        elif b == SEC.index('break') + 3:
            P.raw('bodhran', [(3 + k * .25, .2, 'hi', 74 + 6 * k) for k in range(4)], b)
        continue

    P.raw('bodhran', [(0, .4, 'lo', 96 + 8 * (lv - 1)), (1, .3, 'hi', 76), (1.5, .2, 'hi_m', 54),
                      (2, .4, 'lo', 90 + 6 * (lv - 1)), (3, .3, 'hi', 80), (3.5, .2, 'hi', 62)], b)
    P.raw('drums', [(0, .4, 'kick', 98 + 6 * lv), (2, .4, 'kick', 88 + 6 * lv),
                    (1, .3, 'snare', 92 + 4 * lv), (3, .3, 'snare', 94 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)
    if lv == 2:
        P.raw('perc', [(i, .22, 'tamb', 74 if i in (1, 3) else 52) for i in range(4)], b)

    P.raw('bass', [(0, .85, root(c, 36), 86 + 6 * (lv - 1)), (2, .8, root(c, 36) + 7, 74 + 4 * (lv - 1))], b)
    harp_reel(b, c, 70 + 8 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('flute_st', REEL_A[idx], b, vel=82 if s == 'verse' else 88)
        if idx % 2 == 1:
            P.raw('glock', [(3, .3, voice(c, 72)[-1], 62), (3.5, .3, voice(c, 72)[-2], 56)], b)
    elif s in ('pre', 'pre2'):
        P.add('flute', PRE_R[b - SEC.index(s)], b, vel=80)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('flute', REEL_B[idx], b, vel=88)
        P.add('glock', REEL_B[idx], b, vel=64)
    elif s == 'ride':
        idx = b - SEC.index(s)
        P.add('glock' if idx < 4 else 'flute_st', REEL_A[idx], b, vel=82)
    elif s == 'chorus3':
        idx = b - SEC.index(s)
        P.add('flute', tr(P, REEL_A[idx], 2), b, vel=92)
        P.add('glock', tr(P, REEL_A[idx], 2), b, vel=68)
    elif s == 'tag':
        idx = b - SEC.index(s)
        P.add('flute', tr(P, REEL_A[(4 + idx) % 8], 2), b, vel=88)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：凯尔特里尔舞：跟着框鼓（低音 = 打，高音也打），一直往前滚的八分。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('bodhran', 'lo'), ('bodhran', 'hi'), ('drums', 'kick')],
              'F': [('bodhran', 'hi_m'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J...J.F.', 'J...F.J.', 'J...J.F.', 'J.J.F...'],
    'pre': ['J.J.J.F.', 'J.J.J.JJ', 'J.J.J.F.', 'J.JJF...'],
    'chorus': ['J.JJJ.F.', 'J.JJJ.JJ', 'J.JJJ.F.', 'J.JJF...'],
}
_CHORUS_HARD = ['J.JJJ.JJJ.JJJ.JJ', 'J.JJJ.JJJ.JJJ.J.', 'J.JJJ.JJJ.JJJ.JJ', 'J.JJJ.J.F.......']
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通：每小节约 3 下、相邻两下 ≥ 0.75 拍（forest1–3 手写正拍骨架 + 副歌乐句 1 个切分；forest4–6 保留各自的 3-3-2 切分型、按歌里这一格的起音强度整形）。
# 困难：普通的每一下都在，再加歌里原来手写的困难型里「歌里真有起音」的反拍 / 补拍，八分连着 ≤ 3；每小节都写明（PLAYER_HARD_FULL）。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'pre': ['J...F...J.......', 'J...F...J.......', 'J.......J...F...', 'J...F...J...F...'],
    'chorus': ['J...F...J.......', 'J...F...J...F...', 'J.....J.J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J.....J.J.......', 'J...F...J...F...'],
    'verse2': ['J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'pre2': ['J...F...J.......', 'J...F...J.......', 'J.......J...F...', 'J...F...J...F...'],
    'chorus2': ['J...F...J.......', 'J...F...J...F...', 'J.....J.J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J.....J.J.......', 'J...F...J...F...'],
    'ride': ['J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...F...'],
    'chorus3': ['J...F...J.......', 'J...F...J...F...', 'J.....J.J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J.....J.J.......', 'J...F...J...F...'],
    'tag': ['J...F...J.......', 'J...F...J...F...', 'J.....J.J.......', 'J...F...J...F...'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'pre': ['J...F...J.......', 'J...F...J.......', 'J.......J...F...', 'J...F...J...F...'],
    'chorus': ['J.J.F...J.J.....', 'J.J.F...J...F...', 'J...J.J.J..J....', 'J.J.F...J...F...', 'J.J.F...J.J.....', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'verse2': ['J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'pre2': ['J...F...J.......', 'J...F...J.......', 'J.......J...F...', 'J...F...J...F...'],
    'chorus2': ['J.J.F...J.J.....', 'J.J.F...J...F...', 'J...J.J.J..J....', 'J.J.F...J...F...', 'J.J.F...J.J.....', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'ride': ['J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...F...'],
    'chorus3': ['J.J.F...J.J.....', 'J.J.F...J...F...', 'J...J.J.J..J....', 'J.J.F...J...F...', 'J.J.F...J.J.....', 'J.J.F...J.J.F...', 'J...J.J.J.......', 'J.J.F...J...F...'],
    'tag': ['J.J.F...J.J.....', 'J.J.F...J...F...', 'J...J.J.J..J....', 'J.J.F...J...F...'],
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
