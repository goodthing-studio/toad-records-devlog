"""Monster Band 第 3 世界第 4 关（30 首新结构）：雷鬼（Steppers Reggae）— 100 BPM, G major, 4/4, 70 bars (~2:54).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：每拍实踩底鼓（steppers 1,2,3,4）+ 2/4 击框声 + 反拍电风琴/干净吉他双切音。
  * 标志乐器：反拍干净电吉他 + 短点风琴气泡（organ_quiet 短促八分+切分气泡）+ 深厚电贝斯稳线。
  * 童话点缀：钟琴（I.glock()）珊瑚铃音与高音回响。
"""
from engine import Song, GMH
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 100
VERSE = ['G', 'G', 'Em', 'Em', 'C', 'D', 'G', 'D']
CHORUS = ['C', 'D', 'G', 'Em', 'Am7', 'D', 'G', 'G']
PRE = ['Am7', 'D', 'Bm7', 'Em7']
CHORUS_UP = ['Db', 'Eb', 'Ab', 'Fm', 'Bbm7', 'Eb', 'Ab', 'Ab']
PLAN = ([('intro', c) for c in ['G', 'C', 'D', 'G']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['C', 'D', 'G', 'Eb']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['Db', 'Eb', 'Ab', 'Ab']]
        + [('hits', 'Ab'), ('end', 'Ab')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea4-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Deep Steppers Organ')
P = Pen(S, 3404)
S.part('drums', I.virtuosity_kit(room=0.20), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-10, pan=0.25, verb=0.18)
S.part('clap', hand_perc(), db=-15, pan=-0.22, verb=0.14)
S.part('bass', I.electric_bass(), db=-1, pan=0, verb=0.06, hp=35, lp=1200)
S.part('gtr', I.guitar_fsbs(), db=-5, pan=-0.30, verb=0.22, hp=220, lp=7800)
S.part('organ', GMH(16, bright=(900, 4800), release=0.12, seed=34), db=-5, pan=0.24, verb=0.22,
       hp=220, lp=6500, peq=[(2600, -2, 1.0)])
S.part('glock', I.glock(), db=-12, pan=-0.12, verb=0.26, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', gtr='pluck', organ='pluck', glock='lead')

INTRO_G = ['B5:.5 D6:.5 G5:1 B5:1 D6:1', 'G5:.5 B5:.5 D6:1 B5:1 G5:1',
           'A5:.5 F#5:.5 D5:1 F#5:1 A5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1']
VERSE_O = [
    'B4:1 D5:.5 G5:.5 D5:1 B4:1', 'D5:.5 B4:.5 G4:1 B4:1 D5:1',
    'E5:1 G5:.5 B5:.5 G5:1 E5:1', 'G5:.5 E5:.5 B4:1 E5:1 -:1',
    'E5:1 G5:.5 C6:.5 G5:1 E5:1', 'F#5:.5 A5:.5 D6:1 A5:1 F#5:1',
    'G5:.5 B5:.5 D6:1 B5:1 G5:1', 'A5:.5 F#5:.5 D5:1 F#5:1 -:1',
]
PRE_M = ['C5:1 E5:.5 A5:.5 G5:1 E5:1', 'F#5:1 A5:.5 D6:.5 A5:1 F#5:1',
         'D5:1 F#5:.5 B5:.5 A5:1 F#5:1', 'E5:.5 G5:.5 B5:1 E6:1 B5:1']
CHORUS_M = [
    'E5:1 G5:.5 C6:.5 G5:1 E5:1', 'F#5:.5 A5:.5 D6:1 A5:1 F#5:1',
    'B5:1 G5:.5 D5:.5 G5:1 B5:1', 'G5:.5 B5:.5 E6:1 B5:1 -:1',
    'C6:1 A5:.5 E5:.5 A5:1 C6:1', 'D6:.5 A5:.5 F#5:1 A5:1 D6:1',
    'B5:.5 D6:.5 G6:1 D6:1 B5:1', 'G5:.5 B5:.5 D6:1 G5:1 -:1',
]
check_bars(INTRO_G + VERSE_O + PRE_M + CHORUS_M)


def reggae_chop(b, sym, v=74):
    vo = voice(sym, 60)
    for t in (0.5, 1.5, 2.5, 3.5):
        P.raw('gtr', [(t, .16, x, clip(v)) for x in vo], b)
    for t in (0.25, 0.5, 1.25, 1.5, 2.25, 2.5, 3.25, 3.5):
        P.raw('organ', [(t, .14, x, clip(v - (4 if t * 4 % 2 == 0 else 14))) for x in vo[:3]], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .5, root(c, 36), 96)], b)
            P.raw('organ', [(t, .3, x, 86) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('organ', [(0, 3.8, x, 80) for x in voice(c, 60)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 82)], b)
        continue

    if lv == 0:
        P.raw('drums', [(i, .35, 'kick', 86 if i in (0, 2) else 76) for i in range(4)] + [(1, .2, 'side', 76), (3, .2, 'side', 78)], b)
        reggae_chop(b, c, 66)
        if s == 'intro':
            P.add('glock', INTRO_G[b], b, vel=72)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    P.raw('drums', [(i, .4, 'kick', 106 + 4 * lv if i in (0, 2) else 96 + 4 * lv) for i in range(4)]
          + [(1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 60 if i % 2 == 0 else 38)], b)
    P.raw('perc', [(i, .22, 'shk_d', 64 if i % 2 == 0 else 48) for i in range(4)] + [(1, .2, 'clave', 72), (3, .2, 'clave', 74)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 78), (3, .2, 'clap', 80)], b)
    r = root(c, 36)
    P.raw('bass', [(0, .7, r, 94), (1.5, .5, r + 7, 82), (2, .7, r, 88), (3, .5, r + 4, 78)], b)
    reggae_chop(b, c, 74 + 6 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('organ', VERSE_O[idx], b, vel=84)
        if idx % 2 == 1:
            P.raw('glock', [(3, .3, voice(c, 72)[-1], 68)], b)
    elif s in ('pre', 'pre2'):
        P.add('glock', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('organ', CHORUS_M[idx], b, vel=88)
        P.add('glock', CHORUS_M[idx], b, vel=72)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('glock' if idx < 4 else 'organ', VERSE_O[idx], b, vel=84)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('organ', tr(P, CHORUS_M[idx], 1), b, vel=90)
        P.add('glock', tr(P, CHORUS_M[idx], 1), b, vel=76)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('glock', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=82)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：雷鬼 steppers：每拍底鼓往前踩，反拍偶尔补一下，跳在第 3 拍（one drop）。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('drums', 'side'), ('perc', 'clave')],
              'F': [('snare', 'rim'), ('perc', 'clave'), ('clap', 'clap')]}
_PATS = {
    'verse': ['J.J.J.F.', 'J.J.J.JJ', 'J.J.J.F.', 'J.J.F...'],
    'pre': ['J.J.J.F.', 'J.J.J.JJ', 'J.J.J.F.', 'J.JJF...'],
    'chorus': ['J.J.JJF.', 'J.J.J.JJ', 'J.J.JJF.', 'J.J.F...'],
}
_CHORUS_HARD = ['J.JJJ.JJ', 'J.JJJ.JJ', 'J.JJJ.JJ', 'J.JJF...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'verse2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'ride': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'tag': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus': ['J...F...J.J.F...', 'J...F...J...F...', 'J...F...J.J.F...', 'J...F...F.......', 'J...F...J.J.F...', 'J...F...J...F...', 'J...F...J.J.F...', 'J...F...F.......'],
    'verse2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus2': ['J...F...J.J.F...', 'J...F...J...F...', 'J...F...J.J.F...', 'J...F...F.......', 'J...F...J.J.F...', 'J...F...J...F...', 'J...F...J.J.F...', 'J...F...F.......'],
    'ride': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F...J.J.F...', 'J...F...J...F...', 'J...F...J.J.F...', 'J...F...F.......', 'J...F...J.J.F...', 'J...F...J...F...', 'J...F...J.J.F...', 'J...F...F.......'],
    'tag': ['J...F...J.J.F...', 'J...F...J...F...', 'J...F...J.J.F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 44: 'trench', 56: 'banner', 63: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
