"""Monster Band 第 2 世界第 1 关（30 首新结构）：乡村两步舞（Country Two-Step）— 104 BPM, D major, 4/4, 70 bars (~2:47).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：嘭—嚓两步舞节奏，低音提琴根音/五度交替（1, 3），底鼓 1/3、刷鼓军鼓 2/4 带八分沙锤“火车拍”律动。
  * 标志乐器：钢弦木吉他扫弦（I.guitar()）+ 高把位弹拨模拟班卓颗粒感 + 低音提琴，不再用长笛/单簧管当默认主旋律。
  * 童话点缀：木琴（xylophone）跳音装饰，第 1 小节就亮声。
  * 人声接口：第 3 人声友好中音区（D4-E5），段落 4/8 小节自然呼吸留白。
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
CHORUS = ['D', 'D', 'G', 'G', 'A7', 'A7', 'D', 'A7']
VERSE = ['D', 'D', 'G', 'D', 'G', 'D', 'A7', 'D']
PRE = ['Em7', 'A7', 'Em7', 'A7']
BRIDGE = ['G', 'G', 'D', 'D', 'E7', 'E7', 'A7', 'A7']
CHORUS_UP = ['Eb', 'Eb', 'Ab', 'Ab', 'Bb7', 'Bb7', 'Eb', 'Bb7']
PLAN = ([('intro', c) for c in ['D', 'G', 'A7', 'D']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in BRIDGE]
        + [('break', c) for c in ['G', 'A7', 'D', 'Bb7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['Ab', 'Bb7', 'Eb', 'Eb']]
        + [('hits', 'Eb'), ('end', 'Eb')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest1-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Candy Trail Two-Step')
P = Pen(S, 2101)
S.part('drums', I.virtuosity_kit(room=0.20), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-10, pan=0.25, verb=0.14)
S.part('clap', hand_perc(), db=-14, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('gtr', I.guitar(), db=-6, pan=-0.28, verb=0.18, hp=140, lp=8500)
S.part('banjo', I.dan_tranh(), db=-6, pan=0.30, verb=0.20, hp=260, lp=8500, peq=[(3200, -2, 1.0)])
S.part('piano', I.upright_piano(), db=-9, pan=-0.10, verb=0.20, hp=180)
S.part('xylo', I.xylophone(), db=-7, pan=0.12, verb=0.24, lp=9000, peq=[(3400, -2, 1.0)])
S.dyn[0] = -4.2
S.dyn[1] = -3.2
P.feel.update(bass='pluck', gtr='pluck', banjo='pluck', piano='pluck', xylo='lead')

INTRO_X = ['D5:.5 F#5:.5 A5:.5 F#5:.5 D5:1 A4:1', 'G5:.5 B5:.5 D6:.5 B5:.5 G5:1 D5:1',
           'E5:.5 G5:.5 A5:.5 C#6:.5 A5:1 E5:1', 'F#5:.5 A5:.5 D6:.5 F#5:.5 D5:1 -:1']
VERSE_BANJO = [
    'F#4:.5 A4:.5 D5:.5 F#5:.5 E5:.5 D5:.5 A4:1', 'F#4:.5 A4:.5 D5:1 E5:.5 F#5:.5 D5:1',
    'G4:.5 B4:.5 D5:.5 G5:.5 F#5:.5 D5:.5 B4:1', 'A4:.5 F#4:.5 D4:.5 F#4:.5 A4:1 -:1',
    'G4:.5 B4:.5 D5:1 B4:.5 D5:.5 G5:1', 'F#5:.5 D5:.5 A4:.5 F#4:.5 D5:1 A4:1',
    'E4:.5 G4:.5 A4:.5 C#5:.5 E5:.5 C#5:.5 A4:1', 'D5:.5 A4:.5 F#4:.5 D4:.5 D4:1 -:1',
]
PRE_M = ['E5:1 G5:.5 B5:.5 G5:1 E5:1', 'C#5:1 E5:.5 A5:.5 G5:1 E5:1',
         'G5:1 E5:.5 B4:.5 D5:1 G5:1', 'A5:1 G5:.5 E5:.5 C#5:.5 E5:.5 A5:1']
CHORUS_M = [
    'F#5:1 A5:.5 B5:.5 A5:1 F#5:1', 'D5:.5 E5:.5 F#5:.5 A5:.5 D6:1 -:1',
    'B5:1 G5:.5 D5:.5 G5:1 B5:1', 'D6:.5 B5:.5 G5:.5 D5:.5 G5:1 -:1',
    'C#6:1 A5:.5 E5:.5 A5:1 C#6:1', 'E6:.5 C#6:.5 A5:.5 G5:.5 E5:1 -:1',
    'F#5:.5 A5:.5 D6:.5 B5:.5 A5:1 F#5:1', 'E5:.5 G5:.5 A5:.5 C#6:.5 A5:1 -:1',
]
BRIDGE_M = [
    'B5:.5 G5:.5 D5:.5 G5:.5 B5:1 G5:1', 'D6:.5 B5:.5 G5:.5 B5:.5 D6:1 -:1',
    'A5:.5 F#5:.5 D5:.5 F#5:.5 A5:1 F#5:1', 'D6:.5 A5:.5 F#5:.5 D5:.5 A4:1 -:1',
    'G#5:.5 B5:.5 E6:.5 D6:.5 B5:1 G#5:1', 'E5:.5 G#5:.5 B5:.5 D6:.5 B5:1 -:1',
    'A5:1 C#6:1 E6:1 G5:1', 'A5:.5 G5:.5 E5:.5 C#5:.5 A4:1 -:1',
]
check_bars(INTRO_X + VERSE_BANJO + PRE_M + CHORUS_M + BRIDGE_M)


def bass_two_step(b, sym, v=86):
    r = root(sym, 36)
    f = r - 5 if r >= 41 else r + 7
    P.raw('bass', [(0, .85, r, v), (2, .8, f, v - 10)], b)


def gtr_strum(b, sym, v=72, busy=False):
    vo = voice(sym, 52)
    P.raw('gtr', [(0, .35, vo[0], clip(v - 6))] + [(1 + k * .018, .28, x, clip(v - 2 * k)) for k, x in enumerate(vo)]
          + [(2, .35, vo[0], clip(v - 10))] + [(3 + k * .018, .28, x, clip(v - 2 * k)) for k, x in enumerate(vo)], b)
    if busy:
        P.raw('gtr', [(1.5, .18, x, clip(v - 16)) for x in vo[1:]] + [(3.5, .18, x, clip(v - 18)) for x in vo[1:]], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112 if t == 0 else 104), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 96)], b)
            P.raw('gtr', [(t, .3, x, 86) for x in voice(c, 55)], b)
            P.raw('piano', [(t, .35, x, 86) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 110), (0, .8, 'crash', 86)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 90)], b)
        P.raw('gtr', [(0, 3.8, x, 78) for x in voice(c, 55)], b)
        P.raw('banjo', [(0, .3, root(c, 60) + 12, 84), (0.5, .3, root(c, 60) + 16, 80),
                        (1.0, 3.0, root(c, 60) + 19, 86)], b)
        P.raw('xylo', [(0, 2.5, root(c, 72) + 12, 82)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 88), (2, .35, 'kick', 78), (1, .25, 'side', 84), (3, .25, 'side', 86)], b)
        P.raw('perc', [(i * .5, .18, 'shk_d' if i % 2 == 0 else 'shk_u', 56 if i % 2 == 0 else 36) for i in range(8)], b)
        if b >= 1 or s == 'break':
            bass_two_step(b, c, 74)
            gtr_strum(b, c, 62, False)
        if s == 'intro':
            P.add('xylo', INTRO_X[b], b, vel=76)
        elif s == 'break' and b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 78), (3.5, .2, 'snare', 88), (3.75, .2, 'snare', 96)], b)
        continue

    # Level 1 & 2: Two-step groove
    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 92 + 4 * lv), (3, .3, 'snare', 94 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 60 if i % 2 == 0 else 36)], b)
    for i in range(8):
        P.raw('perc', [(i * .5, .18, 'shk_d' if i % 2 == 0 else 'shk_u', (66 if i % 2 == 0 else 44) + 8 * (lv - 1))], b)
    if lv == 2:
        P.raw('clap', [(1, .2, 'clap', 78), (3, .2, 'clap', 80)], b)
        P.raw('perc', [(i, .22, 'tamb', 70 if i in (1, 3) else 50) for i in range(4)], b)

    bass_two_step(b, c, 82 + 6 * (lv - 1))
    gtr_strum(b, c, 68 + 8 * (lv - 1), busy=(lv == 2))
    if lv == 2:
        P.raw('piano', [(i, .35, x, 64 if i in (0, 2) else 72) for i in range(4) for x in voice(c, 58)], b)

    if s in ('verse', 'verse2'):
        idx = (b - SEC.index(s)) % 8
        P.add('banjo', VERSE_BANJO[idx], b, vel=76 if s == 'verse' else 82)
        if idx % 2 == 1:
            P.raw('xylo', [(3, .25, voice(c, 72)[-1], 68), (3.5, .25, voice(c, 72)[-2], 62)], b)
    elif s in ('pre', 'pre2'):
        idx = b - SEC.index(s)
        P.add('banjo', PRE_M[idx], b, vel=82)
        P.raw('xylo', [(0, .25, voice(c, 72)[-1], 70), (2, .25, voice(c, 72)[-2], 68)], b)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('xylo', CHORUS_M[idx], b, vel=82 + (4 if s == 'chorus2' else 0))
        P.add('banjo', CHORUS_M[idx], b, vel=72, octave=-1)
    elif s == 'ride':
        idx = b - SEC.index(s)
        P.add('banjo' if idx < 4 else 'xylo', BRIDGE_M[idx], b, vel=84)
    elif s == 'chorus3':
        idx = b - SEC.index(s)
        P.add('xylo', tr(P, CHORUS_M[idx], 1), b, vel=88)
        P.add('banjo', tr(P, CHORUS_M[idx], 1), b, vel=78, octave=-1)
    elif s == 'tag':
        idx = b - SEC.index(s)
        P.add('xylo', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=86)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：乡村两步舞：嘭（底鼓）—嚓（拍手），快—快—慢。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'side'), ('drums', 'kick')],
              'F': [('clap', 'clap'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J.F.J...', 'J.F.J..J', 'J.F.J...', 'J.J.F...'],
    'pre': ['J.J.J.F.', 'J.J.J.J.', 'J.J.J.F.', 'JJJJF...'],
    'chorus': ['J.F.J..J', 'J.F.J...', 'J.F.J..J', 'F...J..J'],
}
_CHORUS_HARD = ['J.F.JJ.J', 'J.F.JJJ.', 'J.F.JJ.J', 'F...JJ.J']
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通：每小节约 3 下、相邻两下 ≥ 0.75 拍（forest1–3 手写正拍骨架 + 副歌乐句 1 个切分；forest4–6 保留各自的 3-3-2 切分型、按歌里这一格的起音强度整形）。
# 困难：普通的每一下都在，再加歌里原来手写的困难型里「歌里真有起音」的反拍 / 补拍，八分连着 ≤ 3；每小节都写明（PLAYER_HARD_FULL）。（这首的反拍是摇摆的：歌自己的反拍落在拍间 0.60 处，谱面的格放不进去，所以不放反拍）
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J.......J.......', 'J...F...J.......', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J...F...J.......', 'J.......J.......', 'J...F...J...F...'],
    'pre': ['J...F...J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J...F...'],
    'chorus': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'verse2': ['J.......J.......', 'J...F...J.......', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J...F...J.......', 'J.......J.......', 'J...F...J...F...'],
    'pre2': ['J...F...J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J...F...'],
    'chorus2': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'ride': ['J.......J.......', 'J...F...J.......', 'J.......J.......', 'J...F...J...F...', 'J.......J.......', 'J...F...J.......', 'J.......J.......', 'J...F...J...F...'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...F...'],
    'chorus3': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'tag': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'hits': ['J.......J...F...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'verse': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J...F...'],
    'pre': ['J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J...F...'],
    'chorus': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'verse2': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J...F...'],
    'pre2': ['J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J...F...'],
    'chorus2': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'ride': ['J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J.......', 'J...F...J.......', 'J...F...J...F...'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...F...'],
    'chorus3': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'tag': ['J...F...J.......', 'J...F...J...F...', 'J...F...J.......', 'J...F...J...F...'],
    'hits': ['J.......J...F...'],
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
