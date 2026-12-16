"""Monster Band 第 5 世界第 2 关（30 首新结构）：查尔斯顿（Charleston）— 114 BPM, F major, 4/4, 74 bars (~2:36).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：“查——尔斯顿”经典 1 与 2& 附点切分重拍，配合直拍每拍底鼓与清脆拍手（2 & 4）。
  * 标志乐器：立式钢琴（I.upright_piano()）+ 拍手 + 弱音小号短点答句（破例：vel <= 82, lp=4400, 放远）。
  * 童话点缀：哨声（whistle）滑稽点缀与钟琴（I.glock()）。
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
VERSE = ['F', 'D7', 'Gm7', 'C7', 'F', 'D7', 'Gm7', 'C7']
CHORUS = ['Bb', 'Bdim7', 'F/C', 'D7', 'Gm7', 'C7', 'F', 'C7']
PRE = ['Gm7', 'C7', 'Am7', 'D7']
CHORUS_UP = ['B', 'Cdim7', 'F#/C#', 'D#7', 'G#m7', 'C#7', 'F#', 'F#']
PLAN = ([('intro', c) for c in ['F', 'D7', 'Gm7', 'C7']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['Bb', 'C7', 'F', 'C#7']]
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
S = Song('castle2-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Candlelight Charleston')
P = Pen(S, 5202)
S.part('drums', I.virtuosity_kit(room=0.18), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-8, pan=0.25, verb=0.16, hp=120)
S.part('clap', hand_perc(), db=-11, pan=-0.20, verb=0.16)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('piano', I.upright_piano(), db=-4, pan=-0.08, verb=0.22, hp=120)
S.part('tpt', I.orch('trumpet', 'harmon'), db=-14, pan=0.28, verb=0.30, hp=300, lp=4400, peq=[(2400, -6, 1.2)])
S.part('glock', I.glock(), db=-12, pan=-0.26, verb=0.24, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', piano='pluck', tpt='lead', glock='lead')

INTRO_P = ['F5:1.5 A5:.5 C6:1 A5:1', 'F#5:1.5 A5:.5 D6:1 C6:1',
           'G5:1.5 Bb5:.5 D6:1 Bb5:1', 'E5:.5 G5:.5 Bb5:1 C6:1 -:1']
VERSE_P = [
    'A5:1.5 C6:.5 F6:1 C6:1', 'F#5:1.5 A5:.5 D6:1 C6:1',
    'G5:1.5 Bb5:.5 D6:1 Bb5:1', 'G5:.5 Bb5:.5 C6:1 E6:1 -:1',
    'C6:1.5 A5:.5 F5:1 A5:1', 'A5:1.5 F#5:.5 D5:1 F#5:1',
    'Bb5:.5 G5:.5 D5:1 G5:1 Bb5:1', 'C6:.5 Bb5:.5 G5:1 E5:1 -:1',
]
PRE_M = ['G5:1.5 Bb5:.5 D6:1 Bb5:1', 'E5:1.5 G5:.5 C6:1 G5:1',
         'A5:1.5 C6:.5 E6:1 C6:1', 'F#5:.5 A5:.5 D6:1 C6:1 -:1']
CHORUS_M = [
    'D6:1.5 Bb5:.5 F5:1 Bb5:1', 'D6:1.5 B5:.5 F5:1 B5:1',
    'C6:1.5 A5:.5 F5:1 A5:1', 'F#5:1.5 A5:.5 D6:1 A5:1',
    'G5:1.5 Bb5:.5 D6:1 Bb5:1', 'E5:1.5 G5:.5 C6:1 G5:1',
    'F5:.5 A5:.5 C6:1 F6:1 C6:1', 'C6:.5 Bb5:.5 G5:1 E5:1 -:1',
]
check_bars(INTRO_P + VERSE_P + PRE_M + CHORUS_M)


def charleston_comp(b, sym, lv):
    vo = voice(sym, 58)
    # The iconic "Charles-TON" dotted pattern: beat 0 (1), beat 1.5 (2&)
    P.raw('piano', [(0, .4, x, 76 + 6 * (lv - 1)) for x in vo]
          + [(1.5, .45, x, 74 + 6 * (lv - 1)) for x in vo], b)
    r = root(sym, 36)
    P.raw('bass', [(0, .7, r, 92), (1.5, .5, r + 7, 82), (2, .6, r, 80), (3, .5, r + 7, 76)], b)
    P.raw('clap', [(1, .2, 'clap', 80), (1.5, .2, 'clap', 72), (3, .2, 'clap', 82)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('clap', [(t, .2, 'clap', 90)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('perc', [(0, .35, 'whistle', 76)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 4.0, x, 84) for x in voice(c, 58)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 84)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 84), (2, .35, 'kick', 78), (1, .25, 'side', 76), (3, .25, 'side', 78)], b)
        P.raw('clap', [(0, .2, 'clap', 76), (1.5, .2, 'clap', 78)], b)
        if s == 'intro':
            P.add('piano', INTRO_P[b], b, vel=82)
            if b == 3:
                P.raw('perc', [(3, .3, 'whistle', 72)], b)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    charleston_comp(b, c, lv)
    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('piano', VERSE_P[idx], b, vel=88)
        if idx % 2 == 1:
            P.raw('tpt', [(3, .22, voice(c, 67)[-1], 74)], b)
    elif s in ('pre', 'pre2'):
        P.add('glock', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('piano', CHORUS_M[idx], b, vel=90)
        P.add('glock', CHORUS_M[idx], b, vel=72)
        if idx % 2 == 0:
            P.raw('tpt', [(0, .25, x, 76) for x in voice(c, 67)[-2:]], b)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('glock' if idx < 4 else 'piano', VERSE_P[idx], b, vel=86)
        if idx == 7:
            P.raw('perc', [(3.5, .3, 'whistle', 74)], b)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('piano', tr(P, CHORUS_M[idx], 1), b, vel=92)
        P.add('glock', tr(P, CHORUS_M[idx], 1), b, vel=76)
        if idx % 2 == 0:
            P.raw('tpt', [(0, .25, x, 78) for x in voice(c, 67)[-2:]], b)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('piano', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=90)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：查尔斯顿："查——尔斯顿"（1、2&），拍手接后半。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('clap', 'clap'), ('drums', 'side')],
              'F': [('snare', 'rim'), ('clap', 'clap')]}
_PATS = {
    'verse': ['J..J....', 'J..J..F.', 'J..J....', 'J..J.F..'],
    'pre': ['J..J..F.', 'J..J..J.', 'J..J..F.', 'J..JF...'],
    'chorus': ['J..J.J.J', 'J..J..F.', 'J..J.J.J', 'J..JF...'],
}
_CHORUS_HARD = ['J..JJJ.J', 'J..JJ.J.', 'J..JJJ.J', 'J..JF...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'verse': ['J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.....J...F.....'],
    'pre': ['J.....J.....F...', 'J.....J.....F...', 'J.....J.....F...', 'J.......F.......'],
    'chorus': ['J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.......F.......', 'J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.......F.......'],
    'verse2': ['J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.....J...F.....'],
    'pre2': ['J.....J.....F...', 'J.....J.....F...', 'J.....J.....F...', 'J.......F.......'],
    'chorus2': ['J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.......F.......', 'J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.......F.......'],
    'ride': ['J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.....J...F.....'],
    'break': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'chorus3': ['J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.......F.......', 'J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.......F.......'],
    'tag': ['J.....J.........', 'J.....J.....F...', 'J.....J.........', 'J.......F.......'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'verse': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.F...F...', 'J.....J.J.F.....', 'J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.F...F...', 'J.....J.J.F.....'],
    'pre': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.F...F...', 'J...J.J.F.......'],
    'chorus': ['J.....J.J.J.....', 'J.....J.J...F...', 'J.....J.J.J.....', 'J.....J.F.......', 'J.....J.J.J.....', 'J.....J.J...F...', 'J.....J.J.J.....', 'J.....J.F.......'],
    'verse2': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.F...F...', 'J.....J.J.F.....', 'J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.F...F...', 'J.....J.J.F.....'],
    'pre2': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'chorus2': ['J.....J.J.J.....', 'J.....J.J...F...', 'J.....J.J.J.....', 'J.....J.F.......', 'J.....J.J.J.....', 'J.....J.J...F...', 'J.....J.J.J.....', 'J.....J.F.......'],
    'ride': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J.....J.J.F.....', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J.....J.J.F.....'],
    'break': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'chorus3': ['J.....J.J.J.....', 'J.....J.J...F...', 'J.....J.J.J.....', 'J.....J.F.......', 'J.....J.J.J.....', 'J.....J.J...F...', 'J.....J.J.J.....', 'J.....J.F.......'],
    'tag': ['J.....J.J.J.....', 'J.....J.J...F...', 'J.....J.J.J.....', 'J.....J.F.......'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {27: 'box', 32: 'banner', 36: 'trench', 44: 'windup', 48: 'banner'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
