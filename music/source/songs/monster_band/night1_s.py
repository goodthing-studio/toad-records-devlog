"""Monster Band 第 4 世界第 1 关（30 首新结构）：雪橇流行（Wall of Sound Sleigh Pop）— 104 BPM, G major, 4/4, 70 bars (~2:47).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：“咚——咚哒”经典 60 年代流行节奏 + 每个八分音符都闪亮的雪橇铃（sleigh）与 2/4 响板/拍手。
  * 标志乐器：雪橇铃、响板（castanet）、温暖大钢琴和弦（grand_piano）、钟琴。
  * 童话点缀：钟琴（I.glock()）冬夜星光与雪橇铃声海。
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
VERSE = ['G', 'G', 'Em', 'Em', 'C', 'C', 'D7', 'D7']
CHORUS = ['G', 'Em', 'C', 'D7', 'G', 'Em', 'C', 'D7']
PRE = ['Am7', 'D7', 'Bm7', 'D7']
CHORUS_UP = ['Ab', 'Fm', 'Db', 'Eb7', 'Ab', 'Fm', 'Db', 'Eb7']
PLAN = ([('intro', c) for c in ['G', 'Em', 'C', 'D7']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['C', 'D7', 'G', 'Eb7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['Db', 'Eb7', 'Ab', 'Ab']]
        + [('hits', 'Ab'), ('end', 'Ab')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night1-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Sleigh Bell Dusk')
P = Pen(S, 4101)
S.part('drums', I.virtuosity_kit(room=0.22), db=-1, pan=0, verb=0.16)
S.part('perc', hand_perc(), db=-8, pan=0.24, verb=0.20, hp=140)
S.part('clap', hand_perc(), db=-13, pan=-0.22, verb=0.18)
S.part('bass', I.electric_bass(), db=-2, pan=0, verb=0.06, hp=35, lp=1400)
S.part('piano', I.grand_piano(), db=-4, pan=-0.12, verb=0.26, hp=160)
S.part('vibes', I.vibraphone(), db=-7, pan=0.22, verb=0.28, hp=220, lp=8200)
S.part('glock', I.glock(), db=-10, pan=0.06, verb=0.28, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', piano='pluck', vibes='lead', glock='lead')

INTRO_G = ['B5:.5 D6:.5 G6:1 D6:1 B5:1', 'G5:.5 B5:.5 E6:1 B5:1 G5:1',
           'E5:.5 G5:.5 C6:1 G5:1 E5:1', 'F#5:.5 A5:.5 D6:1 A5:1 -:1']
VERSE_P = [
    'B4:1 D5:1 G5:1 D5:1', 'B4:.5 D5:.5 G5:1 D5:1 -:1',
    'G4:1 B4:1 E5:1 B4:1', 'G4:.5 B4:.5 E5:1 B4:1 -:1',
    'C5:1 E5:1 G5:1 E5:1', 'C5:.5 E5:.5 G5:1 E5:1 -:1',
    'D5:1 F#5:1 A5:1 F#5:1', 'D5:.5 F#5:.5 A5:1 F#5:1 -:1',
]
PRE_M = ['C5:1 E5:.5 A5:.5 G5:1 E5:1', 'F#5:1 A5:.5 D6:.5 A5:1 F#5:1',
         'D5:1 F#5:.5 B5:.5 A5:1 F#5:1', 'F#5:.5 A5:.5 D6:1 A5:1 -:1']
CHORUS_M = [
    'G5:1 B5:.5 D6:.5 B5:1 G5:1', 'E5:1 G5:.5 B5:.5 G5:1 E5:1',
    'C5:.5 E5:.5 G5:1 C6:1 G5:1', 'D5:.5 F#5:.5 A5:1 D6:1 A5:1',
    'G5:.5 B5:.5 D6:1 G6:1 D6:1', 'E5:.5 G5:.5 B5:1 E6:1 B5:1',
    'C5:.5 E5:.5 G5:1 C6:1 E6:1', 'D6:.5 A5:.5 F#5:1 D5:1 -:1',
]
check_bars(INTRO_G + VERSE_P + PRE_M + CHORUS_M)


def wall_drums(b, lv):
    # Classic 60s Wall-of-Sound pattern (kick 1, 2&, 4&, big 2/4 castanet+clap+snare)
    P.raw('drums', [(0, .45, 'kick', 108 + 4 * lv), (1.5, .35, 'kick', 90), (2, .35, 'kick', 92), (3.5, .35, 'kick', 88),
                    (1, .3, 'snare', 96 + 4 * lv), (3, .3, 'snare', 98 + 4 * lv)], b)
    for i in range(8):
        P.raw('perc', [(i * .5, .18, 'sleigh', 76 if i % 2 == 0 else 54)], b)
    P.raw('perc', [(1, .2, 'castanet', 82), (3, .2, 'castanet', 84), (1, .22, 'tamb', 70), (3, .22, 'tamb', 72)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 80), (3, .2, 'clap', 82)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('perc', [(t, .25, 'sleigh', 86)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('piano', [(t, .35, x, 86) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('perc', [(0, .6, 'sleigh', 86)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 3.8, x, 82) for x in voice(c, 60)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 84)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .4, 'kick', 88), (1.5, .3, 'kick', 74), (1, .25, 'side', 76), (3, .25, 'side', 78)], b)
        P.raw('perc', [(i * .5, .18, 'sleigh', 68 if i % 2 == 0 else 48) for i in range(8)]
              + [(1, .2, 'castanet', 70), (3, .2, 'castanet', 72)], b)
        P.raw('piano', [(i, .45, x, 64) for i in range(4) for x in voice(c, 58)], b)
        if s == 'intro':
            P.add('glock', INTRO_G[b], b, vel=74)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    wall_drums(b, lv)
    r = root(c, 36)
    P.raw('bass', [(0, .7, r, 92 + 4 * (lv - 1)), (1.5, .45, r, 78), (2, .65, r + 7, 84), (3, .5, r + 7, 78)], b)
    P.raw('piano', [(i, .45, x, 72 + 6 * (lv - 1)) for i in range(4) for x in voice(c, 58)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('vibes', VERSE_P[idx], b, vel=84)
        if idx % 2 == 1:
            P.raw('glock', [(3, .3, voice(c, 72)[-1], 68)], b)
    elif s in ('pre', 'pre2'):
        P.add('glock', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('glock', CHORUS_M[idx], b, vel=84)
        P.add('vibes', CHORUS_M[idx], b, vel=76)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('glock' if idx < 4 else 'vibes', VERSE_P[idx], b, vel=84)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('glock', tr(P, CHORUS_M[idx], 1), b, vel=88)
        P.add('vibes', tr(P, CHORUS_M[idx], 1), b, vel=80)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('glock', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=86)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：雪橇流行（墙之声）："咚——咚咚 哒"（底鼓 1、2&、3，第 4 拍跳）。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('drums', 'side'), ('perc', 'castanet')],
              'F': [('snare', 'rim'), ('clap', 'clap'), ('perc', 'castanet')]}
_PATS = {
    'verse': ['J..JJ.F.', 'J...J.F.', 'J..JJ.F.', 'J...J.J.'],
    'pre': ['J..JJ.F.', 'J..JJ.J.', 'J..JJ.F.', 'J.JJJ.F.'],
    'chorus': ['J..JJ.F.', 'J.JJJ.F.', 'J..JJ.F.', 'J.JJJ.JJ'],
}
_CHORUS_HARD = ['J..JJJF.', 'J.JJJJF.', 'J..JJJF.', 'J.JJJ.JJ']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......J.......', 'J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......J.......'],
    'pre': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J...F...J.......'],
    'chorus': ['J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J...F...J.......'],
    'verse2': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......J.......', 'J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......J.......'],
    'pre2': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J...F...J.......'],
    'chorus2': ['J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J...F...J.......'],
    'ride': ['J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......J.......', 'J.......J...F...', 'J.......J...F...', 'J.......J...F...', 'J.......J.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J...F...J.......', 'J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J...F...J.......'],
    'tag': ['J.......J...F...', 'J...F.......F...', 'J.......J...F...', 'J...F...J.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J.......'],
    'pre': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...J.......'],
    'chorus': ['J.....J.J...F...', 'J...F...J.J.F...', 'J.....J.J...F...', 'J...F...J.......', 'J.....J.J...F...', 'J...F...J.J.F...', 'J.....J.J...F...', 'J...F...J.......'],
    'verse2': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J.......'],
    'pre2': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...J.......'],
    'chorus2': ['J.....J.J...F...', 'J...F...J.J.F...', 'J.....J.J...F...', 'J...F...J.......', 'J.....J.J...F...', 'J...F...J.J.F...', 'J.....J.J...F...', 'J...F...J.......'],
    'ride': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.....J.J...F...', 'J...F...J.J.F...', 'J.....J.J...F...', 'J...F...J.......', 'J.....J.J...F...', 'J...F...J.J.F...', 'J.....J.J...F...', 'J...F...J.......'],
    'tag': ['J.....J.J...F...', 'J...F...J.J.F...', 'J.....J.J...F...', 'J...F...J.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 48: 'banner'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
