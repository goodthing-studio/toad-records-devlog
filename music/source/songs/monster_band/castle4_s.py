"""Monster Band 第 5 世界第 4 关（30 首新结构）：骷髅舞（小调加洛普 Danse Macabre Galop）— 120 BPM, D minor, 4/4, 78 bars (~2:42).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：疾走加洛普“嘭嚓嘭嚓”（1/3 低音，2/4 拨弦齐奏 + 轻脆响棒/砂轮）。
  * 标志乐器：木琴“骨头咔嗒”主旋律（I.xylophone()）+ 大小提琴拨弦（violins_pizz / cellos_pizz）+ 滑稽巴松跳音（bassoon stac）。
  * 童话点缀：齿木棘轮（ratchet）咕噜声与钟琴（I.glock()）骷髅跳舞奇幻色。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 120
VERSE = ['Dm', 'Dm', 'A7', 'Dm', 'Gm', 'Dm', 'A7', 'Dm']
CHORUS = ['F', 'C', 'Dm', 'A7', 'Bb', 'F', 'A7', 'Dm']
PRE = ['Gm', 'Dm', 'E7', 'A7']
PLAN = ([('intro', c) for c in ['Dm', 'Bb', 'A7', 'Dm']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('ride2', c) for c in VERSE]
        + [('break', c) for c in ['Gm', 'A7', 'Dm', 'A7']]
        + [('chorus3', c) for c in CHORUS]
        + [('tag', c) for c in ['Bb', 'A7', 'D', 'D']]
        + [('hits', 'D'), ('end', 'D')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'ride2': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 78, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('castle4-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Skeleton Bones Galop')
P = Pen(S, 5404)
S.part('drums', I.virtuosity_kit(room=0.18), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-8, pan=0.25, verb=0.16, hp=140)
S.part('clap', hand_perc(), db=-14, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('vpizz', I.violins_pizz(), db=-5, pan=0.20, verb=0.22, hp=220)
S.part('cpizz', I.cellos_pizz(), db=-5, pan=-0.20, verb=0.22, hp=90)
S.part('bsn', I.orch('bassoon', 'stac'), db=-6, pan=-0.12, verb=0.22, hp=70, lp=4000)
S.part('xylo', I.xylophone(), db=-3, pan=0.06, verb=0.22, lp=9200)
S.part('glock', I.glock(), db=-13, pan=0.32, verb=0.24, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', vpizz='pluck', cpizz='pluck', bsn='pluck', xylo='lead', glock='lead')

INTRO_X = ['A5:.5 F5:.5 D5:.5 F5:.5 A5:1 D6:1', 'Bb5:.5 G5:.5 D5:.5 G5:.5 Bb5:1 F5:1',
           'A5:.5 G5:.5 E5:.5 C#5:.5 A4:1 E5:1', 'D5:.5 F5:.5 A5:.5 D6:.5 D5:1 -:1']
BONES_A = [
    'D5:.5 F5:.5 A5:.5 F5:.5 D5:.5 A4:.5 D5:1', 'F5:.5 A5:.5 D6:.5 C6:.5 Bb5:.5 A5:.5 F5:1',
    'E5:.5 G5:.5 A5:.5 C#6:.5 A5:.5 G5:.5 E5:1', 'D5:.5 F5:.5 A5:1 D5:1 -:1',
    'G5:.5 Bb5:.5 D6:.5 Bb5:.5 G5:1 D5:1', 'A5:.5 F5:.5 D5:.5 F5:.5 A5:1 F5:1',
    'E5:.5 A5:.5 C#6:.5 A5:.5 G5:.5 E5:.5 A4:1', 'D5:.5 F5:.5 A5:1 D6:1 -:1',
]
PRE_M = ['G5:1 Bb5:.5 D6:.5 Bb5:1 G5:1', 'F5:1 A5:.5 D6:.5 A5:1 F5:1',
         'E5:1 G#5:.5 B5:.5 E6:1 B5:1', 'A5:.5 C#6:.5 E6:1 A5:1 -:1']
CHORUS_M = [
    'F5:.5 A5:.5 C6:.5 F6:.5 C6:1 A5:1', 'G5:.5 C6:.5 E6:.5 C6:.5 G5:1 E5:1',
    'D5:.5 F5:.5 A5:.5 D6:.5 A5:1 F5:1', 'E5:.5 A5:.5 C#6:.5 E6:.5 A5:1 E5:1',
    'F5:.5 Bb5:.5 D6:.5 Bb5:.5 F5:1 D5:1', 'C5:.5 F5:.5 A5:.5 C6:.5 A5:1 F5:1',
    'E5:.5 G5:.5 A5:.5 C#6:.5 E6:1 A5:1', 'D5:.5 F5:.5 A5:1 D6:1 -:1',
]
check_bars(INTRO_X + BONES_A + PRE_M + CHORUS_M)


def galop_pizz(b, sym, lv):
    r = root(sym, 36)
    vo = voice(sym, 55)
    P.raw('cpizz', [(0, .4, r + 12, 84), (2, .4, r + 19, 78)], b)
    P.raw('vpizz', [(t, .25, x, 72 + 6 * (lv - 1)) for t in (1, 3) for x in vo], b)
    if lv == 2:
        P.raw('vpizz', [(t, .2, x, 60) for t in (.5, 1.5, 2.5, 3.5) for x in vo[:2]], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('xylo', [(t, .35, x, 88) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('perc', [(0, .9, 'ratchet', 76)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('xylo', [(0, 3.0, root(c, 72) + 12, 86)], b)
        P.raw('cpizz', [(0, 2.0, root(c, 48), 86)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 92), (2, .35, 'kick', 70), (1, .25, 'side', 76), (3, .25, 'side', 78)], b)
        P.raw('perc', [(3, .5, 'ratchet', 70)] if b % 4 == 3 else [(1, .2, 'wood_hi', 72), (3, .2, 'wood_lo', 72)], b)
        galop_pizz(b, c, 1)
        if s == 'intro':
            P.add('xylo', INTRO_X[b], b, vel=84)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    galop_pizz(b, c, lv)
    P.raw('drums', [(0, .4, 'kick', 112 + 4 * lv), (2, .4, 'kick', 80 + 4 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    if b % 4 == 0:
        P.raw('drums', [(0, .7, 'crash', 68)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 78), (3, .2, 'clap', 80)], b)
        if b % 4 == 3:
            P.raw('perc', [(3.5, .4, 'ratchet_f', 74)], b)
    r = root(c, 36)
    P.raw('bass', [(0, .5, r, 100), (2, .5, r + 7, 74)], b)
    P.raw('bsn', [(0, .3, r + 12, 80), (.5, .25, r + 15 if 'm' in c else r + 16, 72),
                  (1, .3, r + 19, 76), (2, .3, r + 12, 78), (3, .3, r + 19, 76)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('xylo', BONES_A[idx], b, vel=90)
        if idx % 2 == 1:
            P.raw('glock', [(3, .3, voice(c, 72)[-1], 68)], b)
    elif s in ('pre', 'pre2'):
        P.add('bsn', PRE_M[b - SEC.index(s)], b, vel=84, octave=-1)
        P.add('xylo', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2', 'chorus3'):
        idx = b - SEC.index(s)
        P.add('xylo', CHORUS_M[idx], b, vel=92)
        P.add('glock', CHORUS_M[idx], b, vel=72)
    elif s in ('ride', 'ride2'):
        idx = b - SEC.index(s)
        P.add('bsn' if s == 'ride' else 'xylo', BONES_A[idx], b, vel=86, octave=(-1 if s == 'ride' else 0))
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('xylo', CHORUS_M[(4 + idx) % 8], b, vel=92)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：骷髅加洛普：打 = 木鱼"骨头"嘭嚓，跳 = 摇响器"咔啦啦"。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'wood_hi'), ('perc', 'wood_lo'), ('drums', 'kick')],
              'F': [('snare', 'rim')]}   # 12-02：棘轮去掉——17 下跳放的是棘轮，像齿轮（试玩反馈），还留在歌里当装饰
_PATS = {
    'verse': ['J.J.J.F.', 'J.F.J.JJ', 'J.J.J.F.', 'J.J.F...'],
    'pre': ['J.JJJ.F.', 'J.JJJ.J.', 'J.JJJ.F.', 'J.JJF...'],
    'chorus': ['J.JJJ.JJ', 'J.F.J.JJ', 'J.JJJ.JJ', 'J.J.F...'],
}
_CHORUS_HARD = ['JJJJJ.JJ', 'J.JJJ.JJ', 'JJJJJ.JJ', 'J.JJF...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J.......J...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'pre': ['J.......J...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus': ['J...F.......F...', 'J.......J...F...', 'J.......J...F...', 'J...F...F.......', 'J.......J...F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'verse2': ['J.......J...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'pre2': ['J.......J...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'chorus2': ['J...F.......F...', 'J.......J...F...', 'J.......J...F...', 'J...F...F.......', 'J.......J...F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'ride': ['J.......J...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'ride2': ['J.......J...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.......F...', 'J.......J...F...', 'J.......J...F...', 'J...F...F.......', 'J.......J...F...', 'J.......J...F...', 'J...F.......F...', 'J...F...F.......'],
    'tag': ['J...F.......F...', 'J.......J...F...', 'J.......J...F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...J...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......'],
    'pre': ['J...J.J.J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus': ['J.J.F...J...F...', 'J...J.J.J...F...', 'J.J.J...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J.J.F...J...F...', 'J...F...F.......'],
    'verse2': ['J...J...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......'],
    'pre2': ['J...J.J.J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'chorus2': ['J.J.F...J...F...', 'J...J.J.J...F...', 'J.J.J...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J.J.F...J...F...', 'J...F...F.......'],
    'ride': ['J...J...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......'],
    'ride2': ['J...J...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.J.F...J...F...', 'J...J.J.J...F...', 'J.J.J...J...F...', 'J...F...F.......', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J.J.F...J...F...', 'J...F...F.......'],
    'tag': ['J.J.F...J...F...', 'J...J.J.J...F...', 'J.J.J...J...F...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 44: 'trench', 52: 'windup', 56: 'banner', 67: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
