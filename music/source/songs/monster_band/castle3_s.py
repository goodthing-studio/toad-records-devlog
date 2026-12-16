"""Monster Band 第 5 世界第 3 关（30 首新结构）：间谍冲浪摇滚（Spy Surf Rock）— 116 BPM, E minor, 4/4, 72 bars (~2:36).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：一路向前冲的八分音符军鼓/镲片与经典半音下行间谍贝斯低音线。
  * 标志乐器：带大房间混响（verb=0.40）的清音电吉他高速轮拨（tremolo 16th）+ 跳跃电贝斯。
  * 童话点缀：滑稽拍板（slapstick）与震音木器（vibraslap）+ 钟琴（I.glock()）。
"""
from engine import Song, midi
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 116
VERSE = ['Em', 'Em', 'Am', 'Em', 'C', 'B7', 'Em', 'B7']
CHORUS = ['Am', 'Em', 'B7', 'Em', 'C', 'B7', 'Em', 'Em']
PRE = ['C', 'B7', 'Am', 'B7']
PLAN = ([('intro', c) for c in ['Em', 'C', 'B7', 'Em']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['C', 'B7', 'Am', 'B7']]
        + [('chorus3', c) for c in CHORUS]
        + [('tag', c) for c in ['C', 'B7', 'E', 'E']]
        + [('hits', 'E'), ('end', 'E')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('castle3-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Midnight Spy Surf')
P = Pen(S, 5303)
S.part('drums', I.virtuosity_kit(room=0.22), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-8, pan=0.26, verb=0.18, hp=140)
S.part('clap', hand_perc(), db=-14, pan=-0.22, verb=0.14)
S.part('bass', I.electric_bass(), db=-1, pan=0, verb=0.08, hp=35, lp=1600)
S.part('surf', I.guitar_fsbs(), db=-3, pan=0.06, verb=0.40, hp=180, lp=8500, peq=[(2600, -2, 1.0)])
S.part('piano', I.upright_piano(), db=-8, pan=-0.24, verb=0.22, hp=180)
S.part('glock', I.glock(), db=-12, pan=-0.30, verb=0.26, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', surf='lead', piano='pluck', glock='lead')

INTRO_S = ['E5:1 G5:1 B5:1 D#5:1', 'E5:1 G5:1 C6:1 G5:1', 'F#5:1 D#5:1 B4:1 F#5:1', 'E5:1 B4:1 G4:1 -:1']
VERSE_S = [
    'E5:.5 E5:.5 F#5:.5 G5:.5 F#5:1 E5:1', 'B5:.5 G5:.5 E5:.5 F#5:.5 G5:1 E5:1',
    'A5:.5 A5:.5 B5:.5 C6:.5 B5:1 A5:1', 'G5:.5 F#5:.5 E5:1 B4:1 -:1',
    'C6:.5 B5:.5 A5:.5 G5:.5 E5:1 C5:1', 'D#5:.5 F#5:.5 B5:.5 A5:.5 F#5:1 B4:1',
    'E5:.5 G5:.5 B5:1 E6:1 B5:1', 'B5:.5 A5:.5 F#5:1 D#5:1 -:1',
]
PRE_M = ['C6:1 G5:.5 E5:.5 G5:1 C6:1', 'B5:1 F#5:.5 D#5:.5 F#5:1 B5:1',
         'A5:1 E5:.5 C5:.5 E5:1 A5:1', 'B5:.5 D#6:.5 F#6:1 B5:1 -:1']
CHORUS_M = [
    'A5:1 C6:.5 E6:.5 C6:1 A5:1', 'G5:1 B5:.5 E6:.5 B5:1 G5:1',
    'F#5:.5 A5:.5 B5:1 D#6:1 B5:1', 'E6:.5 B5:.5 G5:1 E5:1 -:1',
    'C6:.5 G5:.5 E5:1 G5:1 C6:1', 'B5:.5 F#5:.5 D#5:1 F#5:1 B5:1',
    'E5:.5 G5:.5 B5:1 E6:.5 B5:.5 G5:1', 'E5:.5 G5:.5 B5:1 E5:1 -:1',
]
check_bars(INTRO_S + VERSE_S + PRE_M + CHORUS_M)


def spy_bass(b, sym, v=90):
    r = root(sym, 36)
    # Chromatic spy climb/drop in crisp 8ths
    pts = [(0, r), (.5, r), (1, r + 3 if 'm' in sym else r + 4), (1.5, r + 5),
           (2, r + 7), (2.5, r + 8 if 'm' in sym else r + 9), (3, r + 7), (3.5, r + 5)]
    P.raw('bass', [(t, .4, p, v if t in (0, 2) else v - 10) for t, p in pts], b)


def surf_pick(b, sym, v=78):
    r = root(sym, 52)
    # Rapid 16th-note tremolo surf ostinato on chord root
    P.raw('surf', [(i * .25, .20, r + (0 if i < 8 else 7), v - (12 if i % 2 else 0)) for i in range(16)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('surf', [(t, .35, x, 86) for x in voice(c, 55)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('perc', [(0, 1.5, 'vibraslap', 78)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('surf', [(0, 4.0, x, 82) for x in voice(c, 55)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 82)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 84), (2, .35, 'kick', 78), (1, .25, 'side', 76), (3, .25, 'side', 78)], b)
        P.raw('perc', [(3.5, .2, 'slapstick', 74)], b)
        if s == 'intro':
            P.add('surf', INTRO_S[b], b, vel=84)
            if b == 0:
                P.raw('perc', [(0, 1.2, 'vibraslap', 74)], b)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(i * .25, .18, 'snare', 60 + 4 * i) for i in range(16)], b)
        continue

    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'ride' if lv == 2 else 'hh', 66 if i % 2 == 0 else 44)], b)
    P.raw('perc', [(1, .2, 'slapstick', 74), (3, .2, 'slapstick', 76)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 78), (3, .2, 'clap', 80)], b)
    spy_bass(b, c, 90 + 4 * (lv - 1))
    P.raw('piano', [(0, .3, x, 70) for x in voice(c, 58)] + [(2, .3, x, 66) for x in voice(c, 58)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('surf', VERSE_S[idx], b, vel=86)
        if idx % 2 == 1:
            P.raw('glock', [(3, .3, voice(c, 72)[-1], 66)], b)
    elif s in ('pre', 'pre2'):
        surf_pick(b, c, 78)
        P.add('glock', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2', 'chorus3'):
        idx = b - SEC.index(s)
        P.add('surf', CHORUS_M[idx], b, vel=90)
        P.add('glock', CHORUS_M[idx], b, vel=72)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        if idx < 4:
            surf_pick(b, c, 82)
            P.add('glock', VERSE_S[idx], b, vel=80)
        else:
            P.add('surf', VERSE_S[idx], b, vel=88)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('surf', CHORUS_M[(4 + idx) % 8], b, vel=90)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：间谍冲浪摇滚：通鼓一直往前冲的"咚 咚咚"。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'tom_lo'), ('drums', 'tom_hi'), ('drums', 'kick')],
              'F': [('snare', 'rim'), ('perc', 'vibraslap')]}
_PATS = {
    'verse': ['J.JJJ.F.', 'F.JJJ.J.', 'J.JJJ.F.', 'F.JJF...'],
    'pre': ['J.JJJ.JJ', 'J.JJJ.JJ', 'J.JJJ.JJ', 'J.JJF...'],
    'chorus': ['J.JJJ.JJ', 'F.JJJ.JJ', 'J.JJJ.JJ', 'JJJ.F...'],
}
_CHORUS_HARD = ['JJJJJ.JJ', 'JJJJJ.JJ', 'JJJJJ.JJ', 'JJJ.F...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'F...F...F.......', 'J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'F...F...F.......'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus': ['J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'verse2': ['J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'F...F...F.......', 'J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'F...F...F.......'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus2': ['J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'ride': ['J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'F...F...F.......', 'J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'F...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'tag': ['J...F.......F...', 'F...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'F...F...J...F...', 'J...F...J...F...', 'F...F...F.......', 'J...F...J...F...', 'F...F...J...F...', 'J...F...J...F...', 'F...F...F.......'],
    'pre': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus': ['J.J.F...J...F...', 'F...F...J...F...', 'J.J.F...J...F...', 'J.J.F...F.......', 'J.J.F...J...F...', 'F...F...J...F...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'verse2': ['J...F...J...F...', 'F...F...J...F...', 'J...F...J...F...', 'F...F...F.......', 'J...F...J...F...', 'F...F...J...F...', 'J...F...J...F...', 'F...F...F.......'],
    'pre2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus2': ['J.J.F...J...F...', 'F...F...J...F...', 'J.J.F...J...F...', 'J.J.F...F.......', 'J.J.F...J...F...', 'F...F...J...F...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'ride': ['J...F...J...F...', 'F...F...J...F...', 'J...F...J...F...', 'F...F...F.......', 'J...F...J...F...', 'F...F...J...F...', 'J...F...J...F...', 'F...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.J.F...J...F...', 'F...F...J...F...', 'J.J.F...J...F...', 'J.J.F...F.......', 'J.J.F...J...F...', 'F...F...J...F...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'tag': ['J.J.F...J...F...', 'F...F...J...F...', 'J.J.F...J...F...', 'J.J.F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 32: 'trench', 39: 'box', 44: 'windup', 48: 'banner', 59: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
