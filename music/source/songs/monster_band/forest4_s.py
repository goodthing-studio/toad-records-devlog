"""Monster Band 第 2 世界第 4 关（30 首新结构）：非洲高地生活（Highlife）— 114 BPM, F major, 4/4, 72 bars (~2:38).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：两把干净电吉他交错对话（I.guitar_fsbs 左右声像）+ 牛铃（cowbell）铃型 + 康加（conga/slap/tumba）。
  * 标志乐器：干净电吉他 ×2 + 电贝斯 + 康加 + 牛铃。
  * 童话点缀：马林巴（I.marimba()）柔和颗粒旋律与亮色点缀。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 114
CYCLE = ['F', 'Bb', 'C', 'F', 'F', 'Bb', 'C7', 'F']
CHORUS = ['Bb', 'C', 'F', 'Dm', 'Gm7', 'C7', 'F', 'F']
PRE = ['Gm7', 'C7', 'Am7', 'D7']
CHORUS_UP = ['B', 'C#', 'F#', 'D#m', 'G#m7', 'C#7', 'F#', 'F#']
PLAN = ([('intro', c) for c in ['F', 'Bb', 'C', 'F']]
        + [('verse', c) for c in CYCLE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in CYCLE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in CYCLE]
        + [('break', c) for c in ['Bb', 'C7', 'F', 'C7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['B', 'C#7', 'F#', 'F#']]
        + [('hits', 'F#'), ('end', 'F#')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest4-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Sunbeam Highlife')
P = Pen(S, 2404)
S.part('drums', I.virtuosity_kit(room=0.18), db=-2, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-6, pan=0.22, verb=0.16, hp=80)
S.part('clap', hand_perc(), db=-14, pan=-0.20, verb=0.14)
S.part('bass', I.electric_bass(), db=-2, pan=0, verb=0.06, hp=35, lp=1500)
S.part('gtr1', I.guitar_fsbs(), db=-5, pan=-0.34, verb=0.22, hp=180, lp=7800, peq=[(2600, -2, 1.0)])
S.part('gtr2', I.guitar_fsbs(), db=-6, pan=0.34, verb=0.24, hp=200, lp=7500, peq=[(2800, -2, 1.0)])
S.part('marimba', I.marimba(), db=-6, pan=0.06, verb=0.24, lp=7500)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', gtr1='lead', gtr2='pluck', marimba='lead')

INTRO_G = ['A5:.5 F5:.5 C5:.5 A4:.5 F4:1 C5:1', 'Bb5:.5 G5:.5 D5:.5 Bb4:.5 D5:1 F5:1',
           'G5:.5 E5:.5 C5:.5 G4:.5 E5:1 C5:1', 'A5:.5 F5:.5 C5:.5 A4:.5 F5:1 -:1']
VERSE_G = [
    'F5:.5 A5:.5 C6:1 A5:.5 F5:.5 C5:1', 'Bb5:.5 G5:.5 D5:1 Bb4:.5 D5:.5 G5:1',
    'G5:.5 E5:.5 C5:.5 E5:.5 G5:1 C6:1', 'A5:.5 F5:.5 C5:.5 A4:.5 F4:1 -:1',
    'C6:.5 A5:.5 F5:1 C5:.5 F5:.5 A5:1', 'D6:.5 Bb5:.5 G5:1 D5:.5 G5:.5 Bb5:1',
    'E5:.5 G5:.5 Bb5:.5 C6:.5 G5:1 E5:1', 'F5:.5 A5:.5 C6:.5 A5:.5 F5:1 -:1',
]
PRE_M = ['G5:1 Bb5:.5 D6:.5 Bb5:1 G5:1', 'E5:1 G5:.5 C6:.5 Bb5:1 G5:1',
         'A5:1 C6:.5 E6:.5 C6:1 A5:1', 'F#5:1 A5:.5 D6:.5 C6:1 A5:1']
CHORUS_M = [
    'D6:.5 Bb5:.5 G5:1 F5:.5 Bb5:.5 D6:1', 'C6:.5 A5:.5 G5:.5 E5:.5 C5:1 G5:1',
    'A5:.5 F5:.5 C5:1 A4:.5 C5:.5 F5:1', 'D5:.5 F5:.5 A5:.5 D6:.5 A5:1 -:1',
    'G5:.5 Bb5:.5 D6:1 Bb5:.5 G5:.5 D5:1', 'E5:.5 G5:.5 Bb5:.5 C6:.5 G5:1 E5:1',
    'F5:.5 A5:.5 C6:.5 F6:.5 C6:1 A5:1', 'F5:.5 A5:.5 C6:1 A5:1 -:1',
]
check_bars(INTRO_G + VERSE_G + PRE_M + CHORUS_M)


def highlife_perc(b, lv):
    # Signature Highlife cowbell pattern + steady pulse on every beat + conga/slap
    for t in (0, 0.75, 1.5, 2, 3):
        P.raw('perc', [(t, .22, 'cowbell', 82 if t in (0, 2) else 72)], b)
    P.raw('perc', [(1, .2, 'cowbell', 60), (3, .2, 'cowbell', 64)], b)
    P.raw('perc', [(0, .3, 'conga', 62), (1, .25, 'slap', 92), (2, .3, 'conga', 66),
                   (3, .3, 'conga', 84), (3.5, .3, 'tumba', 80)], b)
    if lv == 2:
        for i in range(8):
            P.raw('perc', [(i * .5, .15, 'shk_d' if i % 2 == 0 else 'shk_u', 64 if i % 2 == 0 else 40)], b)


def gtr_interlock(b, sym, v=72):
    vo = voice(sym, 60)
    P.raw('gtr2', [(0, .4, vo[0], v - 6), (.5, .4, vo[1], v), (1.5, .4, vo[2], v - 2),
                   (2.0, .4, vo[0], v - 4), (2.5, .4, vo[-1], v), (3.5, .4, vo[1], v - 6)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 110), (t, .35, 'snare', 100)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('gtr1', [(t, .35, x, 86) for x in voice(c, 60)], b)
            P.raw('marimba', [(t, .35, x, 86) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 110), (0, .8, 'crash', 86)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('gtr1', [(0, 3.8, x, 80) for x in voice(c, 60)], b)
        P.raw('marimba', [(0, .3, root(c, 60), 82), (.5, .3, root(c, 60) + 7, 80), (1.0, 2.5, root(c, 60) + 12, 86)], b)
        continue

    if lv == 0:
        P.raw('perc', [(0, .25, 'cowbell', 76), (1.5, .22, 'cowbell', 66), (2, .25, 'cowbell', 72), (3, .22, 'cowbell', 68),
                       (1, .25, 'slap', 74), (3, .25, 'conga', 70)], b)
        P.raw('drums', [(0, .3, 'kick', 82), (1, .2, 'side', 72), (2, .3, 'kick', 74), (3, .2, 'side', 74)], b)
        gtr_interlock(b, c, 64)
        if s == 'intro':
            P.add('gtr1', INTRO_G[b], b, vel=76)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 80), (3.5, .2, 'snare', 88), (3.75, .2, 'snare', 96)], b)
        continue

    highlife_perc(b, lv)
    P.raw('drums', [(0, .4, 'kick', 100 + 6 * lv), (2, .4, 'kick', 90 + 6 * lv),
                    (1, .3, 'snare', 92 + 4 * lv), (3, .3, 'snare', 94 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 76), (3, .2, 'clap', 78)], b)

    r = root(c, 36)
    P.raw('bass', [(0, .6, r, 90), (1, .4, r + 4, 72), (1.5, .5, r + 7, 82),
                   (2, .6, r + 12, 84), (3, .45, r + 7, 78)], b)
    gtr_interlock(b, c, 70 + 8 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('gtr1', VERSE_G[idx], b, vel=82)
        if idx % 2 == 1:
            P.raw('marimba', [(3, .25, voice(c, 68)[-1], 68), (3.5, .25, voice(c, 68)[-2], 62)], b)
    elif s in ('pre', 'pre2'):
        P.add('marimba', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('gtr1', CHORUS_M[idx], b, vel=86)
        P.add('marimba', CHORUS_M[idx], b, vel=76)
    elif s == 'ride':
        idx = b - SEC.index(s)
        P.add('marimba' if idx < 4 else 'gtr1', VERSE_G[idx], b, vel=84)
    elif s == 'chorus3':
        idx = b - SEC.index(s)
        P.add('gtr1', tr(P, CHORUS_M[idx], 1), b, vel=90)
        P.add('marimba', tr(P, CHORUS_M[idx], 1), b, vel=80)
    elif s == 'tag':
        idx = b - SEC.index(s)
        P.add('marimba', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=84)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：非洲 Highlife：跟着牛铃铃型（1、1a、2&、3），康加收尾。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'conga'), ('perc', 'cowbell'), ('perc', 'tumba'), ('drums', 'kick')],
              'F': [('perc', 'slap'), ('clap', 'clap'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J..J..J.J.......', 'J..J..J.F...J...', 'J..J..J.J.......', 'J..J..J.F.......'],
    'pre': ['J..J..J.J...F...', 'J..J..J.F...J...', 'J..J..J.J...F...', 'J..J..J.J...F...'],
    'chorus': ['J..J..J.F...J.J.', 'J..J..J.J...F...', 'J..J..J.J...J.J.', 'J..J..J.F.......'],
}
_CHORUS_HARD = ['J..JJ.J.J...J.J.', 'J..JJ.J.J.J.F...', 'J..JJ.J.J...J.J.', 'J..JJ.J.F.......']
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通：每小节约 3 下、相邻两下 ≥ 0.75 拍（forest1–3 手写正拍骨架 + 副歌乐句 1 个切分；forest4–6 保留各自的 3-3-2 切分型、按歌里这一格的起音强度整形）。
# 困难：普通的每一下都在，再加歌里原来手写的困难型里「歌里真有起音」的反拍 / 补拍，八分连着 ≤ 3；每小节都写明（PLAYER_HARD_FULL）。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J..J....J.......', 'J.......F...F...', 'J..J....J.......', 'J.......F.......', 'J.......J.......', 'J.......F...F...', 'J.......J.......', 'J.......F.......'],
    'pre': ['J.......J...F...', 'J.......F...F...', 'J.......J...F...', 'J..J....J.......'],
    'chorus': ['J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......', 'J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'verse2': ['J..J....J.......', 'J.......F...F...', 'J..J....J.......', 'J.......F.......', 'J.......J.......', 'J.......F...F...', 'J.......J.......', 'J.......F.......'],
    'pre2': ['J.......J...F...', 'J.......F...F...', 'J.......J...F...', 'J..J....J.......'],
    'chorus2': ['J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......', 'J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'ride': ['J..J....J.......', 'J.......F...F...', 'J..J....J.......', 'J.......F.......', 'J.......J.......', 'J.......F...F...', 'J.......J.......', 'J.......F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......', 'J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'tag': ['J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J..J....J.......', 'J..J....F...F...', 'J..J....J.......', 'J..J....F.......', 'J..J....J.......', 'J..J....F...F...', 'J..J....J.......', 'J..J....F.......'],
    'pre': ['J..J....J...F...', 'J.......F...F...', 'J..J....J...F...', 'J..J....J.......'],
    'chorus': ['J.......F...F...', 'J.......J...F...', 'J..J....J...F...', 'J.......F.......', 'J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'verse2': ['J..J....J.......', 'J..J....F...F...', 'J..J....J.......', 'J..J....F.......', 'J..J....J.......', 'J..J....F...F...', 'J..J....J.......', 'J..J....F.......'],
    'pre2': ['J..J....J...F...', 'J.......F...F...', 'J..J....J...F...', 'J..J....J.......'],
    'chorus2': ['J.......F...F...', 'J.......J...F...', 'J..J....J...F...', 'J.......F.......', 'J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'ride': ['J..J....J.......', 'J..J....F...F...', 'J..J....J.......', 'J..J....F.......', 'J..J....J.......', 'J..J....F...F...', 'J..J....J.......', 'J..J....F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.......F...F...', 'J.......J...F...', 'J..J....J...F...', 'J.......F.......', 'J.......F...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'tag': ['J.......F...F...', 'J.......J...F...', 'J..J....J...F...', 'J.......F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 35: 'box', 44: 'banner'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
