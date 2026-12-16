"""Monster Band 第 2 世界第 6 关（番外，30 首新结构）：印度旁格拉（Bhangra）— 116 BPM, G Mixolydian/Major, 4/4, 72 bars (~2:36).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：多尔鼓“咚—嗒咚”跳跃节奏（taiko don + darbuka doom/tak/pa 合奏）加清晰直拍底鼓每拍重击。
  * 标志乐器：多尔鼓代用组（taiko + darbuka）+ 单弦琴 tumbi 颗粒高音短音动机（高八度 dan_tranh 模拟单弦弹拨）。
  * 童话点缀：尼泊尔手摇铃（nepbell）与铜铃（hand_chimes）。
"""
from engine import Song, midi
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import darbuka, hand_perc

F.EP = 'piano'
BPM = 116
VAMP = ['G', 'G', 'F', 'G', 'G', 'F', 'C', 'G']
CHORUS = ['G', 'F', 'C', 'G', 'G', 'F', 'D', 'G']
PRE = ['C', 'F', 'D', 'D']
PLAN = ([('intro', c) for c in ['G', 'F', 'C', 'G']]
        + [('verse', c) for c in VAMP]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VAMP]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VAMP]
        + [('break', c) for c in ['F', 'C', 'D', 'G']]
        + [('chorus3', c) for c in CHORUS]
        + [('tag', c) for c in ['C', 'D', 'G', 'G']]
        + [('hits', 'G'), ('end', 'G')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest6-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Candy Bhangra Bounce')
P = Pen(S, 2606)
S.part('drums', I.virtuosity_kit(room=0.18), db=-2, pan=0, verb=0.14)
S.part('dhol', I.taiko_kit(), db=-1, pan=0, verb=0.18)
S.part('darb', darbuka(), db=-4, pan=0.18, verb=0.16, hp=140)
S.part('perc', hand_perc(), db=-10, pan=-0.22, verb=0.18)
S.part('bass', I.electric_bass(), db=-2, pan=0, verb=0.06, hp=35, lp=1400)
S.part('tumbi', I.dan_tranh(), db=-4, pan=-0.16, verb=0.20, hp=350, lp=8500, peq=[(3200, -2.5, 1.0)])
S.part('dizi', I.orch('flute', 'sus', vibrato=(8, 4.8, 0.25), scoop=(35, 0.18)), db=-4, pan=0.12, verb=0.26,
       hp=220, lp=7800, peq=[(2800, -2, 1.0)])
S.part('chimes', I.hand_chimes(), db=-12, pan=0.30, verb=0.32, lp=7000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', tumbi='pluck', dizi='lead', chimes='lead')

INTRO_T = ['D5:.5 D5:.5 F5:.5 D5:.5 G5:1 D5:1', 'C5:.5 C5:.5 D5:.5 F5:.5 G5:1 C5:1',
           'E5:.5 G5:.5 F5:.5 D5:.5 C5:1 E5:1', 'D5:.5 G5:.5 F5:.5 D5:.5 G5:1 -:1']
VERSE_D = [
    'G5:1 F5:.5 G5:.5 B5:1 D6:1', 'B5:.5 G5:.5 F5:.5 G5:.5 D5:1 -:1',
    'F5:1 E5:.5 D5:.5 C5:1 F5:1', 'G5:.5 B5:.5 D6:.5 B5:.5 G5:1 -:1',
    'D6:1 B5:.5 G5:.5 F5:1 G5:1', 'F5:.5 G5:.5 A5:.5 F5:.5 C5:1 -:1',
    'E5:1 G5:.5 A5:.5 C6:1 G5:1', 'B5:.5 A5:.5 G5:.5 F5:.5 G5:1 -:1',
]
PRE_M = ['C5:1 E5:.5 G5:.5 C6:1 G5:1', 'F5:1 A5:.5 C6:.5 A5:1 F5:1',
         'D5:1 F#5:.5 A5:.5 D6:1 A5:1', 'F#5:.5 A5:.5 D6:1 A5:1 -:1']
CHORUS_M = [
    'G5:.5 B5:.5 D6:1 B5:.5 G5:.5 D5:1', 'F5:.5 A5:.5 C6:1 A5:.5 F5:.5 C5:1',
    'E5:.5 G5:.5 C6:1 G5:.5 E5:.5 C5:1', 'D5:.5 G5:.5 B5:1 D6:1 -:1',
    'G5:.5 B5:.5 D6:1 G6:.5 D6:.5 B5:1', 'F5:.5 A5:.5 C6:.5 F6:.5 C6:1 A5:1',
    'F#5:.5 A5:.5 D6:1 A5:.5 F#5:.5 D5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1',
]
check_bars(INTRO_T + VERSE_D + PRE_M + CHORUS_M)


def tumbi_riff(b, sym, v=76):
    r = root(sym, 60)
    # Single-string tumbi ostinato in Mixolydian bounce (1, 1&, 2, 3, 3&, 4)
    hi = r + 7 if r + 7 <= 79 else r - 5
    pts = [(0, hi), (.5, hi), (.75, hi - 2), (1.0, hi), (1.5, hi + 2),
           (2.0, hi), (2.5, hi), (2.75, hi - 2), (3.0, hi), (3.5, r)]
    P.raw('tumbi', [(t, .22, p, clip(v if t in (0, 2) else v - 8)) for t, p in pts], b)


def dhol_groove(b, lv):
    # "dhina-dha" Bhangra bounce locked onto crisp 4/4 beats
    P.raw('dhol', [(0, .4, 'don', 102 + 8 * (lv - 1)), (1, .3, 'dok', 86), (1.75, .25, 'don', 76),
                   (2, .4, 'don', 96 + 6 * (lv - 1)), (3, .3, 'dok', 88), (3.75, .25, 'don', 78)], b)
    P.raw('darb', [(0, .3, 'doom', 84), (.5, .2, 'tak', 72), (.75, .2, 'pa', 66),
                   (1, .25, 'tak', 90), (2, .3, 'doom', 80), (2.5, .2, 'tak', 72),
                   (2.75, .2, 'pa', 68), (3, .25, 'tak', 92), (3.5, .2, 'pa', 74)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('dhol', [(t, .5, 'don', 114)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('dhol', [(0, .9, 'don', 114)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('tumbi', [(0, .25, midi('D6'), 84), (.5, .25, midi('F6'), 82), (1.0, 3.0, midi('G6'), 88)], b)
        P.raw('chimes', [(0, 3.5, midi('G5'), 82), (.1, 3.5, midi('D6'), 76)], b)
        continue

    if lv == 0:
        P.raw('dhol', [(0, .4, 'don', 90), (1, .3, 'dok', 78), (2, .4, 'don', 86), (3, .3, 'dok', 80)], b)
        P.raw('darb', [(i * .5, .2, 'tak' if i % 2 else 'doom', 74 if i % 2 == 0 else 64) for i in range(8)], b)
        P.raw('drums', [(0, .3, 'kick', 84), (1, .2, 'side', 74), (2, .3, 'kick', 78), (3, .2, 'side', 76)], b)
        if s == 'intro':
            P.add('tumbi', INTRO_T[b], b, vel=82)
            if b % 2 == 0:
                P.raw('perc', [(0, .4, 'nepbell', 68)], b)
        elif b == SEC.index('break') + 3:
            P.raw('darb', [(3 + k * .25, .2, 'tak', 78 + 6 * k) for k in range(4)], b)
        continue

    dhol_groove(b, lv)
    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)
    if lv == 2:
        P.raw('perc', [(1, .25, 'nepbell', 74), (3, .25, 'nepbell', 76), (0, .2, 'clap', 70), (2, .2, 'clap', 72)], b)
    tumbi_riff(b, c, 74 + 6 * (lv - 1))
    r = root(c, 36)
    P.raw('bass', [(0, .6, r, 92 + 4 * (lv - 1)), (1.75, .3, r + 7, 74), (2, .6, r, 86), (3.75, .3, r + 7, 74)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('dizi', VERSE_D[idx], b, vel=84)
        if idx % 2 == 1:
            P.raw('chimes', [(3, .5, midi('D6'), 72)], b)
    elif s in ('pre', 'pre2'):
        P.add('dizi', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2', 'chorus3'):
        idx = b - SEC.index(s)
        P.add('dizi', CHORUS_M[idx], b, vel=88 + (4 if s == 'chorus3' else 0))
        P.add('chimes', CHORUS_M[idx], b, vel=68)
    elif s == 'ride':
        idx = b - SEC.index(s)
        P.add('chimes' if idx < 4 else 'dizi', VERSE_D[idx], b, vel=82)
    elif s == 'tag':
        idx = b - SEC.index(s)
        P.add('dizi', CHORUS_M[(4 + idx) % 8], b, vel=88)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：印度旁格拉：多尔鼓"咚—嗒咚"，打 = 多尔低面，跳 = 多尔高面。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('dhol', 'don'), ('dhol', 'dok'), ('darb', 'doom'), ('drums', 'kick')],
              'F': [('dhol', 'dok'), ('darb', 'tak')]}
_PATS = {
    'verse': ['J...J..J....F...', 'J...J..J....J...', 'J...J..J....F...', 'J...J..J....F...'],
    'pre': ['J...J..J..J.F...', 'J...J..J..J.J...', 'J...J..J..J.F...', 'J...J..J....F...'],
    'chorus': ['J...J..J..J.F...', 'J...J..J....F...', 'J...J..J..J.F...', 'J...J..J....F...'],
}
_CHORUS_HARD = ['J.J.J..J..J.F...', 'J.J.J..J....F...', 'J.J.J..J..J.J.J.', 'J.J.J..J....F...']
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通：每小节约 3 下、相邻两下 ≥ 0.75 拍（forest1–3 手写正拍骨架 + 副歌乐句 1 个切分；forest4–6 保留各自的 3-3-2 切分型、按歌里这一格的起音强度整形）。
# 困难：普通的每一下都在，再加歌里原来手写的困难型里「歌里真有起音」的反拍 / 补拍，八分连着 ≤ 3；每小节都写明（PLAYER_HARD_FULL）。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'chorus': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'verse2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'chorus2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'ride': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'tag': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'chorus': ['J.J.F.......F...', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F...........', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F...........'],
    'verse2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'chorus2': ['J.J.F.......F...', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F...........', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F...........'],
    'ride': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...........'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.J.F.......F...', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F...........', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F...........'],
    'tag': ['J.J.F.......F...', 'J.J.F.......F...', 'J.J.F.......F...', 'J.J.F...........'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 44: 'banner'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
