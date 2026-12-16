"""Monster Band 第 4 世界第 4 关（30 首新结构）：异国情调爵士（Exotica Straight）— 108 BPM, Eb major, 4/4, 70 bars (~2:41).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：邦戈鼓（bongo_hi/bongo_lo）从头到尾稳健直拍律动 + 沙锤每拍直打 + 温暖大贝斯。
  * 标志乐器：踏板颤音琴主旋律（I.vibraphone()）+ 温暖大钢琴丛林和弦（grand_piano）。
  * 童话点缀：风铃串（belltree）+ 树铃火花，夜间温暖奇幻氛围。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, pedal_vibes, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 108
VERSE = ['Ebmaj7', 'Abmaj7', 'Fm7', 'Bb7', 'Ebmaj7', 'Cm7', 'Fm7', 'Bb7']
CHORUS = ['Abmaj7', 'Db7', 'Gm7', 'C7', 'Fm7', 'Bb7', 'Ebmaj7', 'Bb7']
PRE = ['Fm7', 'Bb7', 'Gm7', 'C7']
CHORUS_UP = ['Amaj7', 'D7', 'G#m7', 'C#7', 'F#m7', 'B7', 'Emaj7', 'Emaj7']
PLAN = ([('intro', c) for c in ['Ebmaj7', 'Abmaj7', 'Fm7', 'Bb7']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['Abmaj7', 'Bb7', 'Ebmaj7', 'B7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['F#m7', 'B7', 'Emaj7', 'Emaj7']]
        + [('hits', 'E'), ('end', 'E')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night4-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Snow Cabin Exotica')
P = Pen(S, 4404)
S.part('drums', I.virtuosity_kit(room=0.20), db=-2, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-6, pan=0.26, verb=0.22, hp=120)
S.part('bass', I.upright_bass(), db=-1, pan=0, verb=0.06, hp=35)
S.part('piano', I.grand_piano(), db=-5, pan=-0.24, verb=0.24, hp=160)
S.part('vibes', I.vibraphone(), db=-3, pan=0.06, verb=0.28, hp=200, lp=8200)
S.part('flute', I.orch('flute', 'sus', vibrato=(8, 4.6, 0.24)), db=-7, pan=-0.16, verb=0.30, hp=220, lp=7800)
S.part('glock', I.glock(), db=-13, pan=0.32, verb=0.28, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', piano='pluck', vibes='lead', flute='lead', glock='lead')

INTRO_V = ['G5:1 Bb5:.5 D6:.5 C6:1 Bb5:1', 'C6:1 Eb6:.5 G5:.5 Bb5:1 Ab5:1',
           'F5:1 Ab5:.5 C6:.5 Bb5:1 Ab5:1', 'G5:.5 Bb5:.5 D6:1 F5:1 -:1']
VERSE_V = [
    'G5:1 Bb5:.5 D6:.5 C6:1 Bb5:1', 'Ab5:1 C6:.5 Eb6:.5 C6:1 Ab5:1',
    'F5:1 Ab5:.5 C6:.5 Bb5:1 G5:1', 'F5:.5 Ab5:.5 Bb5:1 D5:1 -:1',
    'G5:1 Bb5:.5 Eb6:.5 D6:1 Bb5:1', 'C6:1 Eb6:.5 G6:.5 Eb6:1 C6:1',
    'Ab5:.5 C6:.5 F5:1 D5:.5 F5:.5 Bb5:1', 'G5:.5 Bb5:.5 Eb6:1 Bb5:1 -:1',
]
PRE_M = ['Ab5:1 C6:.5 Eb6:.5 C6:1 Ab5:1', 'Bb5:1 D6:.5 F6:.5 D6:1 Bb5:1',
         'Bb5:1 G5:.5 D5:.5 G5:1 Bb5:1', 'C6:1 G5:.5 E5:.5 G5:1 C6:1']
CHORUS_M = [
    'C6:1 Eb6:.5 G6:.5 Eb6:1 C6:1', 'Bb5:1 F5:.5 Db5:.5 F5:1 Bb5:1',
    'Bb5:1 G5:.5 D5:.5 G5:1 Bb5:1', 'G5:.5 Bb5:.5 E6:1 C6:1 -:1',
    'Ab5:1 C6:.5 Eb6:.5 C6:1 Ab5:1', 'D6:1 Bb5:.5 F5:.5 Bb5:1 D6:1',
    'Eb6:.5 Bb5:.5 G5:1 Eb5:.5 G5:.5 Bb5:1', 'F5:.5 Ab5:.5 Bb5:1 D6:1 -:1',
]
check_bars(INTRO_V + VERSE_V + PRE_M + CHORUS_M)


def bongo_groove(b, lv):
    # Straight 8ths Exotica bongos
    pts = [(0, 'bongo_lo', 86), (.5, 'bongo_hi', 66), (1.0, 'bongo_hi', 84), (1.5, 'bongo_lo', 68),
           (2.0, 'bongo_lo', 84), (2.5, 'bongo_hi', 68), (3.0, 'bongo_hi', 86), (3.5, 'bongo_lo', 74)]
    P.raw('perc', [(t, .22, art, v + 6 * (lv - 1)) for t, art, v in pts], b)
    for i in range(8):
        P.raw('perc', [(i * .5, .15, 'shk_d' if i % 2 == 0 else 'shk_u', 58 if i % 2 == 0 else 36)], b)
    if lv >= 1 and b % 4 == 0:
        P.raw('perc', [(0, 2.2, 'belltree', 64)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 110), (t, .35, 'snare', 100)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('piano', [(t, .35, x, 84) for x in voice(c, 58)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 110), (0, .8, 'crash', 82)], b)
        P.raw('perc', [(0, 2.5, 'belltree', 72)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 90)], b)
        P.raw('vibes', [(0, 3.8, root(c, 60) + 12, 82)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 80)], b)
        continue

    bongo_groove(b, max(1, lv))
    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 82), (2, .35, 'kick', 76), (1, .2, 'side', 74), (3, .2, 'side', 76)], b)
        P.raw('piano', [(0, 1.5, x, 62) for x in voice(c, 58)] + [(2, 1.5, x, 60) for x in voice(c, 58)], b)
        if s == 'intro':
            P.add('vibes', INTRO_V[b], b, vel=76)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 80), (3.5, .2, 'snare', 88), (3.75, .2, 'snare', 96)], b)
        continue

    P.raw('drums', [(0, .4, 'kick', 100 + 6 * lv), (2, .4, 'kick', 90 + 6 * lv),
                    (1, .3, 'snare', 92 + 4 * lv), (3, .3, 'snare', 94 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 56 if i % 2 == 0 else 36)], b)
    r = root(c, 36)
    P.raw('bass', [(0, 1.4, r, 92), (1.5, .45, r + 7, 74), (2, 1.4, r + 7, 84), (3, .5, r, 74)], b)
    vo = voice(c, 58)
    P.raw('piano', [(0, .4, x, 72) for x in vo] + [(1.5, .4, x, 68) for x in vo]
          + [(2.5, .4, x, 70) for x in vo] + [(3.5, .4, x, 66) for x in vo], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('vibes', VERSE_V[idx], b, vel=84)
        if idx % 2 == 1:
            P.raw('glock', [(3, .3, vo[-1] + 12, 66)], b)
    elif s in ('pre', 'pre2'):
        P.add('flute', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('vibes', CHORUS_M[idx], b, vel=88)
        P.add('flute', CHORUS_M[idx], b, vel=72)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('flute' if idx < 4 else 'vibes', VERSE_V[idx], b, vel=84)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('vibes', tr(P, CHORUS_M[idx], 1), b, vel=90)
        P.add('flute', tr(P, CHORUS_M[idx], 1), b, vel=76)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('vibes', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=84)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：异国情调爵士：跟着邦戈低音（1、2&、3、4&），跳在铃树上。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'bongo_lo'), ('perc', 'bongo_hi'), ('drums', 'kick')],
              'F': [('snare', 'rim')]}   # 11-30：铃树去掉——它是慢起的滑音，开头 50 ms 几乎没声音，按下去听不到那一下（还留在歌里当装饰）
_PATS = {
    'verse': ['J.....J.J.....J.', 'J.....J.F.....J.', 'J.....J.J.....J.', 'J.....J.F.......'],
    'pre': ['J...J.J.J.....J.', 'J...J.J.F.....J.', 'J...J.J.J.....J.', 'J...J.J.F.......'],
    'chorus': ['J.J...J.F.....J.', 'J.....J.J...F...', 'J.J...J.J.J...J.', 'J.....J.F.......'],
}
_CHORUS_HARD = ['J.J.J.J.J.J.J.J.', 'J.J.J.J.J...F...', 'J.J.J.J.J.J.J.J.', 'J.J.J.J.F.......']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......'],
    'pre': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......'],
    'chorus': ['J.......F.......', 'J.......J...F...', 'J.......J.......', 'J.......F.......', 'J.......F.......', 'J.......J...F...', 'J.......J.......', 'J.......F.......'],
    'verse2': ['J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......'],
    'pre2': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......'],
    'chorus2': ['J.......F.......', 'J.......J...F...', 'J.......J.......', 'J.......F.......', 'J.......F.......', 'J.......J...F...', 'J.......J.......', 'J.......F.......'],
    'ride': ['J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......', 'J.......J.......', 'J.......F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J.......F.......', 'J.......J...F...', 'J.......J.......', 'J.......F.......', 'J.......F.......', 'J.......J...F...', 'J.......J.......', 'J.......F.......'],
    'tag': ['J.......F.......', 'J.......J...F...', 'J.......J.......', 'J.......F.......'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...J.J.J...F...', 'J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.J...F...', 'J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'pre': ['J...F...J...F...', 'J...F...F...J...', 'J...F...J...J.J.', 'J...F...F.......'],
    'chorus': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.F...J.J.', 'J...J.J.J...F...', 'J...J.J.J...J.J.', 'J...J.J.F.......'],
    'verse2': ['J...J.J.J...F...', 'J...J.J.F...J...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.J...F...', 'J...J.J.F...J...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'pre2': ['J...F...J...F...', 'J...F...F...J...', 'J...F...J...J.J.', 'J...F...F.......'],
    'chorus2': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.F...J.J.', 'J...J.J.J...F...', 'J...J.J.J...J.J.', 'J...J.J.F.......'],
    'ride': ['J...J.J.J...F...', 'J...J.J.F...J...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.J...F...', 'J...J.J.F...J...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......', 'J...J.J.F...J.J.', 'J...J.J.J...F...', 'J...J.J.J...J.J.', 'J...J.J.F.......'],
    'tag': ['J...J.J.F...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.F.......'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 35: 'box', 40: 'trench', 48: 'windup', 56: 'banner'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
