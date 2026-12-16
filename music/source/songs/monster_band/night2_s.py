"""Monster Band 第 4 世界第 2 关（30 首新结构）：波萨诺瓦（Bossa Nova）— 100 BPM, F major, 4/4, 70 bars (~2:54).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：鼓边（side / clave）3-2 克拉维节奏 + 沙锤持续八分 + 柔和直拍底鼓 1/3 与波萨贝斯根音-五度交替。
  * 标志乐器：尼龙吉他（I.nylon_guitar()）指弹和弦 + 温暖长笛主旋律（I.orch('flute', 'sus')）。
  * 童话点缀：颤音琴（I.vibraphone()）暖色轻声。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 100
VERSE = ['Fmaj7', 'Fmaj7', 'G7', 'G7', 'Gm7', 'C7', 'Fmaj7', 'C7']
CHORUS = ['Bbmaj7', 'Eb7', 'Am7', 'D7', 'Gm7', 'C7', 'Fmaj7', 'C7']
PRE = ['Dm7', 'G7', 'Gm7', 'C7']
CHORUS_UP = ['Bmaj7', 'E7', 'Bbm7', 'Eb7', 'G#m7', 'C#7', 'F#maj7', 'F#maj7']
PLAN = ([('intro', c) for c in ['Fmaj7', 'Gm7', 'C7', 'Fmaj7']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['Bbmaj7', 'C7', 'Fmaj7', 'C#7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['G#m7', 'C#7', 'F#maj7', 'F#maj7']]
        + [('hits', 'F#'), ('end', 'F#')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('night2-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Aurora Bossa Sway')
P = Pen(S, 4202)
S.part('drums', I.virtuosity_kit(room=0.18), db=-2, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-8, pan=0.25, verb=0.18, hp=140)
S.part('bass', I.upright_bass(), db=-1, pan=0, verb=0.06, hp=35)
S.part('nylon', I.nylon_guitar(), db=-4, pan=-0.26, verb=0.24, hp=140, lp=8200)
S.part('flute', I.orch('flute', 'sus', vibrato=(8, 4.6, 0.24), scoop=(30, 0.16)), db=-3, pan=0.10, verb=0.28,
       hp=220, lp=7800, peq=[(2800, -2, 1.0)])
S.part('vibes', I.vibraphone(), db=-7, pan=0.26, verb=0.28, hp=220, lp=7800)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', nylon='pluck', flute='lead', vibes='lead')

INTRO_V = ['A5:1.5 G5:1.5 E5:1', 'G5:1.5 F5:1.5 D5:1', 'E5:1.5 G5:1.5 Bb5:1', 'A5:1 F5:1 C5:1 -:1']
VERSE_F = [
    'A5:1.5 G5:.5 F5:1 C5:1', 'E5:1.5 F5:.5 G5:1 -:1',
    'F5:1.5 E5:.5 D5:1 B4:1', 'D5:1.5 F5:.5 G5:1 -:1',
    'Bb5:1.5 A5:.5 G5:1 D5:1', 'G5:1.5 F5:.5 E5:1 C5:1',
    'F5:1 A5:1 G5:1 E5:1', 'F5:1 C5:1 A4:1 -:1',
]
PRE_M = ['F5:1 A5:1 C6:1 A5:1', 'G5:1 B5:1 D6:1 B5:1',
         'Bb5:1 G5:1 D5:1 G5:1', 'G5:1 Bb5:1 C6:1 -:1']
CHORUS_M = [
    'D6:1.5 C6:.5 Bb5:1 F5:1', 'G5:1.5 Bb5:.5 Eb6:1 Bb5:1',
    'C6:1.5 Bb5:.5 A5:1 E5:1', 'F#5:1.5 A5:.5 D6:1 A5:1',
    'Bb5:1.5 A5:.5 G5:1 D5:1', 'E5:1.5 G5:.5 C6:1 G5:1',
    'A5:1 C6:1 F5:1 A5:1', 'G5:1 E5:1 C5:1 -:1',
]
check_bars(INTRO_V + VERSE_F + PRE_M + CHORUS_M)


def bossa_gtr(b, sym, v=72):
    vo = voice(sym, 55)
    # 3-2 Bossa nova comp rhythm: pinch on 0, chord on 1.5, pinch on 3.0
    P.raw('nylon', [(0, .6, vo[0], v)] + [(0, .5, x, v - 6) for x in vo[1:]]
          + [(1.5, .45, x, v - 4) for x in vo]
          + [(3.0, .6, x, v - 8) for x in vo], b)


def bossa_clave(b, lv):
    # Even-bar 3 (0, 1.5, 3.0), odd-bar 2 (1.0, 2.0) on clave + crisp side-stick
    ts = (0, 1.5, 3.0) if b % 2 == 0 else (1.0, 2.0)
    for t in ts:
        P.raw('perc', [(t, .22, 'clave', 76 + 6 * (lv - 1))], b)
    for i in range(8):
        P.raw('perc', [(i * .5, .15, 'shk_d' if i % 2 == 0 else 'shk_u', 58 if i % 2 == 0 else 36)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 108), (t, .35, 'snare', 98)], b)
            P.raw('bass', [(t, .45, root(c, 36), 92)], b)
            P.raw('nylon', [(t, .35, x, 84) for x in voice(c, 58)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 106), (0, .8, 'crash', 80)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 90)], b)
        P.raw('nylon', [(0, 3.8, x, 80) for x in voice(c, 58)], b)
        P.raw('vibes', [(0, 3.5, root(c, 72) + 12, 78)], b)
        continue

    bossa_clave(b, max(1, lv))
    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 82), (2, .35, 'kick', 76), (1, .2, 'side', 72), (3, .2, 'side', 74)], b)
        bossa_gtr(b, c, 68)
        if s == 'intro':
            P.add('vibes', INTRO_V[b], b, vel=76)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 78), (3.5, .2, 'snare', 86), (3.75, .2, 'snare', 94)], b)
        continue

    P.raw('drums', [(0, .45, 'kick', 114 + 4 * lv), (1.5, .3, 'kick', 70), (2, .35, 'kick', 80 + 4 * lv),
                    (1, .3, 'snare', 84 + 4 * lv), (3, .3, 'snare', 86 + 4 * lv)], b)
    if b % 4 == 0:
        P.raw('drums', [(0, .6, 'crash', 66)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 56 if i % 2 == 0 else 32)], b)
    r = root(c, 36)
    P.raw('bass', [(0, 1.4, r, 98), (1.5, .45, r + 7, 72), (2, 1.4, r + 7, 76), (3.5, .45, r, 70)], b)
    bossa_gtr(b, c, 72 + 6 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('flute', VERSE_F[idx], b, vel=84)
        if idx % 2 == 1:
            P.raw('vibes', [(3, .45, voice(c, 68)[-1], 62)], b)
    elif s in ('pre', 'pre2'):
        P.add('flute', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('flute', CHORUS_M[idx], b, vel=88)
        P.add('vibes', CHORUS_M[idx], b, vel=70)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('vibes' if idx < 4 else 'flute', VERSE_F[idx], b, vel=82)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('flute', tr(P, CHORUS_M[idx], 1), b, vel=90)
        P.add('vibes', tr(P, CHORUS_M[idx], 1), b, vel=74)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('vibes', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=82)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：波萨诺瓦：鼓边打克拉维（1、1a、2&、3&、4a）。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'side'), ('perc', 'clave'), ('snare', 'rim'), ('drums', 'kick')],
              'F': [('snare', 'rim'), ('perc', 'clave')]}
_PATS = {
    'verse': ['J..J..J.........', 'J.....J...F.....', 'J..J..J.........', 'J.....J...F.....'],
    'pre': ['J..J..J...J.....', 'J..J..J...J.....', 'J..J..J...J.....', 'J..J..J...F.....'],
    'chorus': ['J..J..J...J..J..', 'J..J..J...F.....', 'J..J..F...J..J..', 'J.....J...F.....'],
}
_CHORUS_HARD = ['J..J..J..JJ..J..', 'J..J..J..JF.....', 'J..J..J..JJ..J..', 'J..J..J...F.....']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'verse': ['J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....'],
    'pre': ['J.....J.........', 'J.....J.........', 'J.....J.........', 'J.....J...F.....'],
    'chorus': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'verse2': ['J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....'],
    'pre2': ['J.....J.........', 'J.....J.........', 'J.....J.........', 'J.....J...F.....'],
    'chorus2': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'ride': ['J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....'],
    'break': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'chorus3': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'tag': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'verse': ['J.....J.J.......', 'J.....J.J.F.....', 'J...J.J.J...F...', 'J.....J.J.F.....', 'J.....J.J...F...', 'J.....J.J.F.....', 'J...J.J.J...F...', 'J...J.J...F.....'],
    'pre': ['J...J.J.....F...', 'J...J.J.....J...', 'J...J.J.....F...', 'J.....J.J.F.....'],
    'chorus': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'verse2': ['J.....J.J.......', 'J.....J.J.F.....', 'J...J.J.J...F...', 'J.....J.J.F.....', 'J.....J.J...F...', 'J.....J.J.F.....', 'J...J.J.J...F...', 'J...J.J...F.....'],
    'pre2': ['J...J.J.....F...', 'J...J.J.....J...', 'J...J.J.....J...', 'J.....J.J.F.....'],
    'chorus2': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'ride': ['J.....J.J.......', 'J.....J.J.F.....', 'J...J.J.J...J...', 'J.....J.J.F.....', 'J.....J.J...J...', 'J.....J.J.F.....', 'J...J.J.J...J...', 'J...J.J...F.....'],
    'break': ['J...............', 'J...............', 'J.......F.......', 'J.......F...F...'],
    'chorus3': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....', 'J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'tag': ['J.....J.........', 'J.....J...F.....', 'J.....F.........', 'J.....J...F.....'],
    'hits': ['J.....J.....F...'],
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
