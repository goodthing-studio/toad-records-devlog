"""Monster Band 第 3 世界第 1 关（30 首新结构）：卡利普索（Calypso）— 104 BPM, F major, 4/4, 70 bars (~2:47).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：四踩底鼓（kick 1,2,3,4）+ 切分电贝斯（1, 2&, 4）+ 全场拍手与牛仔铃每拍稳落。
  * 标志乐器：钢鼓代用音色（马林巴 + 颤音琴高八度双层叠加敲出明亮金属木共振）+ 清音吉他轻切分。
  * 童话点缀：钟琴（glockenspiel）珊瑚铃音与马林巴双声部点缀。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 104
VERSE = ['F', 'Bb', 'C7', 'F', 'F', 'Bb', 'C7', 'F']
CHORUS = ['Bb', 'C7', 'F', 'Dm7', 'Gm7', 'C7', 'F', 'F']
PRE = ['Gm7', 'C7', 'Am7', 'C7']
CHORUS_UP = ['B', 'C#7', 'F#', 'D#m7', 'G#m7', 'C#7', 'F#', 'F#']
PLAN = ([('intro', c) for c in ['F', 'Bb', 'C7', 'F']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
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
S = Song('sea1-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Coral Pan Calypso')
P = Pen(S, 3101)
S.part('drums', I.virtuosity_kit(room=0.18), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-8, pan=0.25, verb=0.16, hp=100)
S.part('clap', hand_perc(), db=-13, pan=-0.22, verb=0.14)
S.part('bass', I.electric_bass(), db=-2, pan=0, verb=0.06, hp=35, lp=1500)
S.part('gtr', I.guitar_fsbs(), db=-9, pan=-0.30, verb=0.20, hp=220, lp=7800)
S.part('steel_m', I.marimba(), db=-3, pan=0.08, verb=0.22, hp=200, lp=9000)
S.part('steel_v', I.vibraphone(), db=-7, pan=-0.10, verb=0.24, hp=260, lp=8500)
S.part('glock', I.glock(), db=-14, pan=0.32, verb=0.26, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', gtr='pluck', steel_m='lead', steel_v='lead', glock='lead')

INTRO_S = ['F5:.5 A5:.5 C6:1 A5:.5 F5:.5 C5:1', 'Bb5:.5 D6:.5 F6:1 D6:.5 Bb5:.5 F5:1',
           'G5:.5 Bb5:.5 C6:.5 E6:.5 C6:1 G5:1', 'F5:.5 A5:.5 C6:.5 F6:.5 C6:1 -:1']
VERSE_S = [
    'A5:.5 C6:1 A5:.5 F5:1 C5:1', 'Bb5:.5 D6:1 Bb5:.5 G5:1 D5:1',
    'G5:.5 Bb5:1 G5:.5 E5:1 C5:1', 'F5:.5 A5:.5 C6:.5 A5:.5 F5:1 -:1',
    'C6:.5 A5:.5 F5:1 A5:.5 C6:.5 F6:1', 'D6:.5 Bb5:.5 G5:1 Bb5:.5 D6:1 -:0.5',
    'C6:.5 Bb5:.5 G5:.5 E5:.5 C5:1 G5:1', 'A5:.5 F5:.5 C5:.5 A4:.5 F5:1 -:1',
]
PRE_M = ['G5:1 Bb5:.5 D6:.5 C6:1 Bb5:1', 'E5:1 G5:.5 Bb5:.5 C6:1 G5:1',
         'A5:1 C6:.5 E6:.5 C6:1 A5:1', 'G5:.5 Bb5:.5 C6:1 E6:1 C6:1']
CHORUS_M = [
    'D6:1 Bb5:.5 G5:.5 Bb5:1 D6:1', 'E6:.5 C6:.5 G5:1 E5:.5 G5:.5 C6:1',
    'C6:1 A5:.5 F5:.5 A5:1 C6:1', 'D6:.5 A5:.5 F5:1 D5:.5 F5:.5 A5:1',
    'Bb5:.5 G5:.5 D5:1 Bb4:.5 D5:.5 G5:1', 'C6:.5 Bb5:.5 G5:1 E5:.5 G5:.5 C6:1',
    'F5:.5 A5:.5 C6:.5 F6:.5 C6:1 A5:1', 'F5:.5 A5:.5 C6:1 F5:1 -:1',
]
check_bars(INTRO_S + VERSE_S + PRE_M + CHORUS_M)


def calypso_pan(b, mel, v, t=0):
    m = tr(P, mel, t) if t else mel
    P.add('steel_m', m, b, vel=v)
    P.add('steel_v', m, b, vel=clip(v - 14))


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('steel_m', [(t, .35, x, 88) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('steel_m', [(0, .3, root(c, 60), 86), (.5, .3, root(c, 60) + 7, 84), (1.0, 2.8, root(c, 60) + 12, 90)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 82)], b)
        continue

    if lv == 0:
        P.raw('drums', [(i, .35, 'kick', 84 if i in (0, 2) else 74) for i in range(4)] + [(1, .2, 'side', 76), (3, .2, 'side', 78)], b)
        P.raw('perc', [(i, .22, 'cowbell', 72 if i in (0, 2) else 56) for i in range(4)], b)
        calypso_pan(b, INTRO_S[b] if s == 'intro' else VERSE_S[b % 4], 76)
        if s == 'break' and b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    # Calypso groove: four-on-floor kick, crisp snare 2&4, shakers/cowbell/claps
    P.raw('drums', [(i, .4, 'kick', 104 + 4 * lv if i in (0, 2) else 94 + 4 * lv) for i in range(4)]
          + [(1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 38)], b)
    P.raw('perc', [(0, .25, 'cowbell', 78), (1.5, .22, 'cowbell', 66), (2, .25, 'cowbell', 74), (3, .22, 'cowbell', 70),
                   (0, .3, 'conga', 70), (1, .25, 'slap', 82), (2.5, .3, 'tumba', 76)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 80), (3, .2, 'clap', 82)], b)
        for i in range(8):
            P.raw('perc', [(i * .5, .15, 'shk_d' if i % 2 == 0 else 'shk_u', 64 if i % 2 == 0 else 40)], b)

    r = root(c, 36)
    P.raw('bass', [(0, .6, r, 92 + 4 * (lv - 1)), (1.5, .5, r + 7, 82), (2.5, .4, r + 12, 78), (3, .5, r + 7, 84)], b)
    vo = voice(c, 60)
    P.raw('gtr', [(.5, .22, x, 66 + 6 * (lv - 1)) for x in vo] + [(1.5, .22, x, 64) for x in vo]
          + [(2.5, .22, x, 68) for x in vo] + [(3.5, .22, x, 64) for x in vo], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        calypso_pan(b, VERSE_S[idx], 84)
        if idx % 2 == 1:
            P.raw('glock', [(3, .25, vo[-1] + 12, 66)], b)
    elif s in ('pre', 'pre2'):
        calypso_pan(b, PRE_M[b - SEC.index(s)], 84)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        calypso_pan(b, CHORUS_M[idx], 90)
        P.add('glock', CHORUS_M[idx], b, vel=64)
    elif s == 'ride':
        calypso_pan(b, VERSE_S[b - SEC.index('ride')], 86)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        calypso_pan(b, CHORUS_M[idx], 92, t=1)
        P.add('glock', tr(P, CHORUS_M[idx], 1), b, vel=68)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        calypso_pan(b, CHORUS_M[(4 + idx) % 8], 90, t=1)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：卡利普索：牛铃铃型（1、2&、3、4），康加补 2 和 3&。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'conga'), ('perc', 'tumba'), ('perc', 'slap'), ('perc', 'cowbell'), ('drums', 'kick')],
              'F': [('clap', 'clap'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J.....J.J...F...', 'J.....J.J...J...', 'J.....J.J...F...', 'J.....J.F.......'],
    'pre': ['J...J.J.J...F...', 'J...J.J.J...J...', 'J...J.J.J...F...', 'J...J.J.J...F...'],
    'chorus': ['J...J.J.J.J.F...', 'J...J.J.J...F...', 'J...J.J.J.J.F...', 'J.....J.F.......'],
}
_CHORUS_HARD = ['J...J.J.J.J.J.J.', 'J...J.J.J.J.F...', 'J...J.J.J.J.J.J.', 'J...J.J.F.......']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......', 'J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...J.......'],
    'chorus': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J.......F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J.......F.......'],
    'verse2': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......', 'J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...J.......'],
    'chorus2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J.......F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J.......F.......'],
    'ride': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......', 'J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J.......F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J.......F.......'],
    'tag': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J.......F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'pre': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.....'],
    'chorus': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...J.J.F.......', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...J.J.F.......'],
    'verse2': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'pre2': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.....'],
    'chorus2': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...J.J.F.......', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...J.J.F.......'],
    'ride': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...J.J.F.......', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...J.J.F.......'],
    'tag': ['J...F...J.J.F...', 'J...F...J.J.F...', 'J...F...J.J.F...', 'J...J.J.F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 35: 'box', 40: 'trench', 48: 'banner', 56: 'trench'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
