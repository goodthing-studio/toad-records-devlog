"""Monster Band 第 2 世界第 5 关（Boss，30 首新结构）：弗拉门戈伦巴（Flamenco Rumba）— 118 BPM, A 小调主歌 -> A 大调胜利, 4/4, 77 bars (~2:43).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：伦巴吉他扫弦 + 掌声（palmas/claps）+ 响板（castanets）+ 康加（conga/tumba）。
  * 标志乐器：尼龙古典吉他（I.nylon_guitar()）+ 响板（castanet）+ 康加 + 低音提琴。
  * Boss 对决（S.boss_bar = 56）：8 小节呼应（bosscall 鼓桶呼 + 全队答），胜利段转入光明 A 大调（F#m7 - E - A）。
  * 童话点缀：钟琴（I.glock()）“萤火光点”。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 118
VAMP = ['Am', 'G', 'F', 'E7', 'Am', 'G', 'F', 'E7']
PRE = ['Dm7', 'G', 'Cmaj7', 'E7']
CHORUS = ['Dm7', 'G', 'Cmaj7', 'F', 'Dm7', 'E7', 'Am', 'E7']
VICTORY = ['D', 'E', 'A', 'F#m', 'Bm7', 'E7', 'A', 'A']
PLAN = ([('intro', c) for c in ['Am', 'G', 'F', 'E7']]
        + [('verse', c) for c in VAMP]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VAMP]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VAMP]
        + [('break', c) for c in ['Am', 'F', 'Dm7', 'E7']]
        + [('boss', c) for c in ['Am', 'Am', 'F', 'F', 'Dm7', 'Dm7', 'E7', 'E7']]
        + [('victory', c) for c in VICTORY]
        + [('tag', c) for c in ['Bm7', 'E7', 'A']]
        + [('hits', 'A'), ('end', 'A')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'boss': 2, 'victory': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 77, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('forest5-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Firefly Flamenco Boss')
S.boss_bar = SEC.index('boss')
P = Pen(S, 2505)
S.part('drums', I.virtuosity_kit(room=0.20), db=-2, pan=0, verb=0.14)
S.part('bosscall', I.virtuosity_kit(room=0.24), db=-2, pan=0, verb=0.12)
S.part('perc', hand_perc(), db=-7, pan=0.24, verb=0.18, hp=100)
S.part('clap', hand_perc(), db=-13, pan=-0.22, verb=0.16)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('nylon', I.nylon_guitar(), db=-4, pan=-0.12, verb=0.24, hp=130, lp=8800, peq=[(2800, -2, 1.0)])
S.part('piano', I.grand_piano(), db=-9, pan=0.18, verb=0.22, hp=180)
S.part('glock', I.glock(), db=-15, pan=0.32, verb=0.28, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.2
P.feel.update(bass='pluck', nylon='lead', piano='pluck', glock='lead')

INTRO_N = ['E5:.5 A5:.5 G#5:.5 E5:.5 C5:1 A4:1', 'D5:.5 G5:.5 F#5:.5 D5:.5 B4:1 G4:1',
           'C5:.5 F5:.5 E5:.5 C5:.5 A4:1 F4:1', 'E5:.5 G#5:.5 B5:.5 D6:.5 B5:1 -:1']
VERSE_N = [
    'E5:1 A5:.5 B5:.5 C6:1 B5:1', 'D5:.5 G5:.5 B5:.5 A5:.5 G5:1 -:1',
    'C5:.5 F5:.5 A5:.5 G5:.5 F5:1 C5:1', 'E5:.5 G#5:.5 B5:.5 E6:.5 B5:1 -:1',
    'A5:1 C6:.5 B5:.5 A5:1 E5:1', 'G5:.5 B5:.5 D6:.5 C6:.5 B5:1 G5:1',
    'F5:.5 A5:.5 C6:.5 A5:.5 F5:1 D5:1', 'E5:.5 G#5:.5 B5:.5 D6:.5 E5:1 -:1',
]
PRE_M = ['F5:1 A5:.5 C6:.5 A5:1 F5:1', 'G5:1 B5:.5 D6:.5 B5:1 G5:1',
         'E5:1 G5:.5 C6:.5 B5:1 G5:1', 'E5:.5 G#5:.5 B5:1 E6:1 B5:1']
CHORUS_M = [
    'A5:1 F5:.5 D5:.5 A5:1 D6:1', 'B5:.5 G5:.5 D5:.5 G5:.5 B5:1 -:1',
    'C6:.5 G5:.5 E5:.5 G5:.5 C6:1 E6:1', 'C6:1 A5:.5 F5:.5 C5:1 A4:1',
    'D5:.5 F5:.5 A5:.5 D6:.5 A5:1 F5:1', 'E5:.5 G#5:.5 B5:.5 E6:.5 B5:1 -:1',
    'A5:.5 C6:.5 E6:.5 C6:.5 A5:1 E5:1', 'E5:.5 G#5:.5 B5:1 E6:1 -:1',
]
VICTORY_M = [
    'F#5:1 A5:.5 B5:.5 D6:1 A5:1', 'G#5:.5 B5:.5 E6:.5 D6:.5 B5:1 -:1',
    'A5:.5 C#6:.5 E6:.5 C#6:.5 A5:1 E5:1', 'F#5:.5 A5:.5 C#6:.5 F#5:.5 A5:1 -:1',
    'D5:.5 F#5:.5 A5:.5 D6:.5 B5:1 A5:1', 'G#5:.5 B5:.5 E6:.5 D6:.5 B5:1 -:1',
    'A5:.5 C#6:.5 E6:.5 A6:.5 E6:1 C#6:1', 'A5:.5 C#6:.5 E6:1 A6:1 -:1',
]
check_bars(INTRO_N + VERSE_N + PRE_M + CHORUS_M + VICTORY_M)

CALLS = [
    [(0, 'tom_lo', 112), (2, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1.5, 'tom_lo', 100), (2, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1, 'tom_hi', 108), (2, 'tom_lo', 110), (3, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1, 'tom_hi', 108), (1.5, 'tom_hi', 100), (2, 'tom_lo', 112), (3, 'tom_hi', 114)],
]
ANSWERS = ['J...J...', 'J..JJ...', 'J.F.J.F.', 'J.FFJ.F.']


def rumba_gtr(b, sym, v=74):
    vo = voice(sym, 55)
    for t, dur, dv in ((0, .35, 0), (.75, .25, -8), (1.5, .35, -2), (2.25, .25, -10), (3, .35, -4), (3.5, .25, -8)):
        P.raw('nylon', [(t + k * .014, dur, x, clip(v + dv - 2 * k)) for k, x in enumerate(vo)], b)


def boss_section(b):
    k = b - SEC.index('boss')
    c = CH[b]
    P.raw('bass', [(0, 3.6, root(c, 36), 88)], b)
    if k % 2 == 0:
        P.raw('drums', [(i, .18, 'hh_foot', 56 if i == 0 else 44) for i in range(4)], b)
        P.raw('piano', [(0, 3.0, x, 56) for x in voice(c, 55)], b)
        for t, art, vel in CALLS[k // 2]:
            P.raw('bosscall', [(t, .4, art, vel)], b)
    else:
        P.raw('drums', [(i, .35, 'kick', 110 if i in (0, 2) else 94) for i in range(4)], b)
        P.raw('perc', [(1, .2, 'castanet', 88), (3, .2, 'castanet', 90), (0, .3, 'conga', 86), (2, .3, 'tumba', 84)], b)
        P.raw('clap', [(1, .2, 'clap', 86), (3, .2, 'clap', 88)], b)
        rumba_gtr(b, c, 82)
        for t, art, vel in CALLS[k // 2]:
            P.raw('drums', [(t, .38, 'kick' if art == 'tom_lo' else 'snare', vel)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('clap', [(t, .2, 'clap', 88)], b)
            P.raw('perc', [(t, .2, 'castanet', 90)], b)
            P.raw('bass', [(t, .45, root(c, 36), 96)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 88)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('nylon', [(k * .04, 4.0 - k * .04, x, 86) for k, x in enumerate(voice(c, 55))], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 84)], b)
        continue
    if s == 'boss':
        boss_section(b)
        continue

    if lv == 0:
        P.raw('perc', [(0, .3, 'conga', 76), (1, .2, 'castanet', 76), (2, .3, 'tumba', 74), (3, .2, 'castanet', 78)], b)
        P.raw('drums', [(0, .3, 'kick', 82), (1, .2, 'side', 74), (2, .3, 'kick', 76), (3, .2, 'side', 76)], b)
        rumba_gtr(b, c, 66)
        if s == 'intro':
            P.add('glock', INTRO_N[b], b, vel=68)
        elif b == SEC.index('break') + 3:
            P.raw('bosscall', [(2 + k * .5, .3, 'tom_lo' if k < 2 else 'tom_hi', 82 + 8 * k) for k in range(4)], b)
        continue

    # Rumba groove (lv 1 & 2)
    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (1.5, .3, 'kick', 82), (2, .4, 'kick', 94 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)
    P.raw('perc', [(0, .3, 'conga', 74), (1, .2, 'castanet', 82), (1.5, .2, 'castanet', 64),
                   (2, .3, 'conga', 78), (3, .2, 'castanet', 86), (3.5, .3, 'tumba', 84)], b)
    P.raw('clap', [(1, .2, 'clap', 76 + 8 * (lv - 1)), (3, .2, 'clap', 78 + 8 * (lv - 1))], b)
    r = root(c, 36)
    P.raw('bass', [(0, .7, r, 90 + 4 * (lv - 1)), (1.5, .5, r + 7, 78), (2, .6, r + 12, 82), (3, .6, r + 7, 76)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('nylon', VERSE_N[idx], b, vel=86)
        if idx % 2 == 1:
            P.raw('glock', [(3, .25, voice(c, 72)[-1], 66)], b)
    elif s in ('pre', 'pre2'):
        rumba_gtr(b, c, 74)
        P.add('nylon', PRE_M[b - SEC.index(s)], b, vel=86)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        rumba_gtr(b, c, 76)
        P.add('nylon', CHORUS_M[idx], b, vel=90)
        P.add('glock', CHORUS_M[idx], b, vel=68)
    elif s == 'ride':
        idx = b - SEC.index(s)
        rumba_gtr(b, c, 78)
        P.raw('piano', [(i, .35, x, 72) for i in range(4) for x in voice(c, 60)], b)
        P.add('glock', VERSE_N[idx], b, vel=72)
    elif s == 'victory':
        idx = b - SEC.index(s)
        rumba_gtr(b, c, 82)
        P.add('nylon', VICTORY_M[idx], b, vel=94)
        P.add('glock', VICTORY_M[idx], b, vel=72)
    elif s == 'tag':
        idx = b - SEC.index(s)
        rumba_gtr(b, c, 82)
        P.add('nylon', VICTORY_M[(4 + idx) % 8], b, vel=92)
        P.add('glock', VICTORY_M[(4 + idx) % 8], b, vel=72)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：弗拉门戈伦巴（Boss）：康加 + 响板"嗒 嗒嗒"，跳 = 拍掌（palmas）。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('perc', 'conga'), ('perc', 'tumba'), ('perc', 'castanet'), ('drums', 'kick')],
              'F': [('clap', 'clap'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J...J.J.J.......', 'J...J.J.F...J...', 'J...J.J.J.......', 'J...J.J.F.......'],
    'pre': ['J...J.J.J...F...', 'J...J.J.F...J...', 'J...J.J.J...F...', 'J...J.J.J...F...'],
    'chorus': ['J...J.J.F...J.J.', 'J...J.J.J...F...', 'J...J.J.J...J.J.', 'J...J.J.F.......'],
    'boss': ['J...J...J...F...'],
}
_CHORUS_HARD = ['J.J.J.J.J...J.J.', 'J.J.J.J.J...F...', 'J.J.J.J.J...J.J.', 'J.J.J.J.F.......']
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通：每小节约 3 下、相邻两下 ≥ 0.75 拍（forest1–3 手写正拍骨架 + 副歌乐句 1 个切分；forest4–6 保留各自的 3-3-2 切分型、按歌里这一格的起音强度整形）。
# 困难：普通的每一下都在，再加歌里原来手写的困难型里「歌里真有起音」的反拍 / 补拍，八分连着 ≤ 3；每小节都写明（PLAYER_HARD_FULL）。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J.......F...F...', 'J...F...J.......', 'J...F...F.......'],
    'pre': ['J...F.......F...', 'J.......F...F...', 'J...F.......F...', 'J...F...J.......'],
    'chorus': ['J.......F...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'verse2': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J.......F...F...', 'J...F...J.......', 'J...F...F.......'],
    'pre2': ['J...F.......F...', 'J.......F...F...', 'J...F.......F...', 'J...F...J.......'],
    'chorus2': ['J.......F...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'ride': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J.......F...F...', 'J...F...J.......', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'victory': ['J.......F...F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J.......J...F...', 'J...F...F.......'],
    'tag': ['J.......F...F...', 'J...F.......F...', 'J...F.......F...'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J.......F...F...', 'J...F...J.......', 'J...F...F.......'],
    'pre': ['J...F.......F...', 'J.......F...F...', 'J...F.......F...', 'J...F...J.......'],
    'chorus': ['J.......F...F...', 'J.J.F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J.J.F.......F...', 'J.J.....J...F...', 'J.J.F...F.......'],
    'verse2': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J.......F...F...', 'J...F...J.......', 'J...F...F.......'],
    'pre2': ['J...F.......F...', 'J.......F...F...', 'J...F.......F...', 'J...F...J.......'],
    'chorus2': ['J.......F...F...', 'J.J.F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J.J.F.......F...', 'J.J.....J...F...', 'J.J.F...F.......'],
    'ride': ['J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J...F...F.......', 'J...F...J.......', 'J.......F...F...', 'J...F...J.......', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'victory': ['J.......F...F...', 'J.J.F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J.J.F.......F...', 'J.J.....J...F...', 'J.J.F...F.......'],
    'tag': ['J.......F...F...', 'J.J.F.......F...', 'J...F.......F...'],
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
