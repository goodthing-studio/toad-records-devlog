"""Monster Band 第 3 世界第 3 关（30 首新结构）：斯卡（Ska）— 112 BPM, Bb major, 4/4, 74 bars (~2:45).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：每个反拍（0.5, 1.5, 2.5, 3.5）清脆干净吉他 + 钢琴切音，配合行走电贝斯与稳健直拍底鼓/军鼓。
  * 标志乐器：反拍吉他 + 钢琴 + 破例短号/长号切点答句（vel <= 84, lp=3000-4500, 放远混响）。
  * 童话点缀：钟琴（I.glock()）海螺亮音。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, tr, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 112
VERSE = ['Bb', 'F', 'Gm', 'Eb', 'Bb', 'F', 'Bb', 'F7']
CHORUS = ['Eb', 'F', 'Bb', 'Gm', 'Cm7', 'F7', 'Bb', 'Bb']
PRE = ['Cm7', 'F7', 'Dm7', 'F7']
CHORUS_UP = ['E', 'F#', 'B', 'G#m', 'C#m7', 'F#7', 'B', 'B']
PLAN = ([('intro', c) for c in ['Bb', 'Eb', 'F7', 'Bb']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['Eb', 'F7', 'Bb', 'F#7']]
        + [('chorus3', c) for c in CHORUS_UP]
        + [('tag', c) for c in ['E', 'F#7', 'B', 'B']]
        + [('hits', 'B'), ('end', 'B')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'chorus3': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 70, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea3-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Kelp Alley Ska')
P = Pen(S, 3303)
S.part('drums', I.virtuosity_kit(room=0.18), db=-1, pan=0, verb=0.14)
S.part('perc', hand_perc(), db=-10, pan=0.25, verb=0.16)
S.part('clap', hand_perc(), db=-15, pan=-0.22, verb=0.14)
S.part('bass', I.electric_bass(), db=-2, pan=0, verb=0.06, hp=35, lp=1500)
S.part('gtr', I.guitar_fsbs(), db=-5, pan=-0.30, verb=0.20, hp=220, lp=8000)
S.part('piano', I.upright_piano(), db=-5, pan=0.24, verb=0.20, hp=220)
S.part('tpt', I.orch('trumpet', 'harmon'), db=-15, pan=0.32, verb=0.32, hp=300, lp=4400, peq=[(2400, -6, 1.2)])
S.part('tbn', I.orch('trombone', 'stac'), db=-16, pan=-0.26, verb=0.28, hp=90, lp=3000)
S.part('glock', I.glock(), db=-12, pan=0.14, verb=0.24, lp=9000)
S.dyn[0] = -4.2
S.dyn[1] = -3.0
P.feel.update(bass='pluck', gtr='pluck', piano='pluck', tpt='lead', tbn='lead', glock='lead')

INTRO_M = ['Bb5:.5 F5:.5 D5:1 Bb4:1 D5:1', 'G5:.5 Eb5:.5 Bb4:1 G4:1 Bb4:1',
           'A5:.5 F5:.5 C5:1 A4:1 F5:1', 'D5:.5 F5:.5 Bb5:1 F5:1 -:1']
VERSE_G = [
    'F5:1 D5:.5 Bb4:.5 D5:1 F5:1', 'C5:1 A4:.5 F4:.5 A4:1 C5:1',
    'D5:1 Bb4:.5 G4:.5 Bb4:1 D5:1', 'Eb5:.5 G5:.5 Bb5:1 G5:1 -:1',
    'Bb5:1 F5:.5 D5:.5 F5:1 Bb5:1', 'A5:1 F5:.5 C5:.5 A4:1 F5:1',
    'D5:.5 F5:.5 Bb5:1 F5:.5 D5:.5 Bb4:1', 'C5:.5 F5:.5 A5:1 F5:1 -:1',
]
PRE_M = ['G5:1 Eb5:.5 C5:.5 Eb5:1 G5:1', 'A5:1 F5:.5 C5:.5 F5:1 A5:1',
         'F5:1 D5:.5 A4:.5 D5:1 F5:1', 'C6:1 A5:.5 F5:.5 C5:1 A4:1']
CHORUS_M = [
    'G5:1 Bb5:.5 Eb6:.5 Bb5:1 G5:1', 'A5:1 C6:.5 F6:.5 C6:1 A5:1',
    'D6:1 Bb5:.5 F5:.5 Bb5:1 D6:1', 'Bb5:1 G5:.5 D5:.5 G5:1 Bb5:1',
    'G5:.5 Eb5:.5 C5:1 G5:.5 Bb5:.5 C6:1', 'A5:.5 F5:.5 C5:1 F5:1 A5:1',
    'D5:.5 F5:.5 Bb5:1 D6:.5 Bb5:.5 F5:1', 'Bb5:.5 F5:.5 D5:1 Bb4:1 -:1',
]
check_bars(INTRO_M + VERSE_G + PRE_M + CHORUS_M)


def ska_skank(b, sym, v=74):
    vo = voice(sym, 60)
    for t in (0.5, 1.5, 2.5, 3.5):
        P.raw('gtr', [(t, .18, x, clip(v)) for x in vo], b)
        P.raw('piano', [(t, .18, x, clip(v - 4)) for x in vo], b)


def horn_stab(b, sym, v=76):
    hi = voice(sym, 64)[-2:]
    lo = voice(sym, 48)[0]
    for t in (1.5, 3.5):
        P.raw('tpt', [(t, .22, x, clip(v)) for x in hi], b)
        P.raw('tbn', [(t, .22, lo, clip(v - 4))], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
            P.raw('piano', [(t, .3, x, 86) for x in voice(c, 60)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('piano', [(0, 3.8, x, 84) for x in voice(c, 60)], b)
        P.raw('glock', [(0, 3.0, root(c, 72) + 12, 82)], b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 84), (2, .35, 'kick', 78), (1, .25, 'side', 76), (3, .25, 'side', 78)], b)
        ska_skank(b, c, 66)
        if s == 'intro':
            P.add('glock', INTRO_M[b], b, vel=72)
        elif b == SEC.index('break') + 3:
            P.raw('drums', [(3, .2, 'snare', 82), (3.5, .2, 'snare', 90), (3.75, .2, 'snare', 98)], b)
        continue

    P.raw('drums', [(0, .45, 'kick', 114 + 4 * lv), (2, .35, 'kick', 82 + 4 * lv),
                    (1, .3, 'snare', 90 + 4 * lv), (3, .3, 'snare', 92 + 4 * lv)], b)
    if b % 4 == 0:
        P.raw('drums', [(0, .6, 'crash', 68)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 62 if i % 2 == 0 else 38)], b)
    if lv == 2:
        P.raw('perc', [(i, .22, 'tamb', 70 if i in (1, 3) else 64) for i in range(4)], b)
        P.raw('clap', [(1, .2, 'clap', 74), (3, .2, 'clap', 76)], b)
    r = root(c, 36)
    P.raw('bass', [(0, .75, r, 98), (1, .5, r + 4, 72), (2, .65, r + 7, 78), (3, .5, r + 4, 70)], b)
    P.raw('piano', [(0, .25, x, 72) for x in voice(c, 58)], b)
    ska_skank(b, c, 74 + 8 * (lv - 1))

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('glock', VERSE_G[idx], b, vel=76)
        if idx % 2 == 1:
            horn_stab(b, c, 72)
    elif s in ('pre', 'pre2'):
        P.add('glock', PRE_M[b - SEC.index(s)], b, vel=78)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('glock', CHORUS_M[idx], b, vel=82)
        P.add('piano', CHORUS_M[idx], b, vel=76, octave=-1)
        if idx % 2 == 0:
            horn_stab(b, c, 78)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('glock', VERSE_G[idx], b, vel=80)
        horn_stab(b, c, 76)
    elif s == 'chorus3':
        idx = b - SEC.index('chorus3')
        P.add('glock', tr(P, CHORUS_M[idx], 1), b, vel=86)
        P.add('piano', tr(P, CHORUS_M[idx], 1), b, vel=80, octave=-1)
        if idx % 2 == 0:
            horn_stab(b, c, 80)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('glock', tr(P, CHORUS_M[(4 + idx) % 8], 1), b, vel=84)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：斯卡：第 1 拍底鼓，其余打反拍（鼓边"嗒"跟着吉他切音）。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('drums', 'side'), ('snare', 'rim'), ('clap', 'clap')],
              'F': [('snare', 'rim'), ('clap', 'clap')]}
_PATS = {
    'verse': ['F..J.J.J', 'J..J.J.J', 'F..J.J.J', 'J..JF...'],
    'pre': ['J.JJ.J.J', 'J.JJ.J.J', 'J.JJ.J.J', 'J.J.F...'],
    'chorus': ['J.JJ.J.J', 'F..J.J.J', 'J.JJ.J.J', 'J.J.F...'],
}
_CHORUS_HARD = ['J.JJ.JJJ', 'J.JJ.J.J', 'J.JJ.JJJ', 'J.JJF...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['F.....J.........', 'J.....J...J.....', 'F.....J.........', 'J.......F.......', 'F.....J...J.....', 'J.....J...J.....', 'F.........J.....', 'J.......F.......'],
    'pre': ['J...F...........', 'J...F.....J.....', 'J...F.....J.....', 'J...F...F.......'],
    'chorus': ['J...F.....J.....', 'F.....J.........', 'J...F...........', 'J...F...F.......', 'J...F.....J.....', 'F.....J...J.....', 'J...F.....J.....', 'J...F...F.......'],
    'verse2': ['F.....J.........', 'J.....J...J.....', 'F.....J.........', 'J.......F.......', 'F.....J...J.....', 'J.....J...J.....', 'F.........J.....', 'J.......F.......'],
    'pre2': ['J...F...........', 'J...F.....J.....', 'J...F.....J.....', 'J...F...F.......'],
    'chorus2': ['J...F.....J.....', 'F.....J.........', 'J...F...........', 'J...F...F.......', 'J...F.....J.....', 'F.....J...J.....', 'J...F.....J.....', 'J...F...F.......'],
    'ride': ['F.....J.........', 'J.....J...J.....', 'F.....J.........', 'J.......F.......', 'F.....J...J.....', 'J.....J...J.....', 'F.........J.....', 'J.......F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.....J.....', 'F.....J.........', 'J...F...........', 'J...F...F.......', 'J...F.....J.....', 'F.....J...J.....', 'J...F.....J.....', 'J...F...F.......'],
    'tag': ['J...F.....J.....', 'F.....J.........', 'J...F...........', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['F...J.J.....J...', 'J...J.J...J.J...', 'F...J.J.....J...', 'J...J.J.F.......', 'F...J.J...J.J...', 'J...J.J...J.J...', 'F.....J.J.J.....', 'J...J.J.F.......'],
    'pre': ['J...F.....J.J...', 'J...F.....J.J...', 'J...F.....J.J...', 'J...F...F.......'],
    'chorus': ['J...F.....J.J...', 'F...J.J...J.....', 'J...F.....J.J...', 'J...F...F.......', 'J...F.....J.J...', 'F...J.J...J...J.', 'J...F.....J.J...', 'J...F...F.......'],
    'verse2': ['F...J.J.....J...', 'J...J.J...J.J...', 'F...J.J.....J...', 'J...J.J.F.......', 'F...J.J...J.J...', 'J...J.J...J.J...', 'F.....J.J.J.....', 'J...J.J.F.......'],
    'pre2': ['J...F.....J.J...', 'J...F.....J.J...', 'J...F.....J.J...', 'J...F...F.......'],
    'chorus2': ['J...F.....J.J...', 'F...J.J...J.....', 'J...F.....J.J...', 'J...F...F.......', 'J...F.....J.J...', 'F...J.J...J...J.', 'J...F.....J.J...', 'J...F...F.......'],
    'ride': ['F...J.J.....J...', 'J...J.J...J.J...', 'F...J.J.....J...', 'J...J.J.F.......', 'F...J.J...J.J...', 'J...J.J...J.J...', 'F.....J.J.J.....', 'J...J.J.F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'chorus3': ['J...F.....J.J...', 'F...J.J...J.....', 'J...F.....J.J...', 'J...F...F.......', 'J...F.....J.J...', 'F...J.J...J...J.', 'J...F.....J.J...', 'J...F...F.......'],
    'tag': ['J...F.....J.J...', 'F...J.J...J.....', 'J...F.....J.J...', 'J...F...F.......'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {24: 'banner', 39: 'box', 48: 'trench', 56: 'banner', 63: 'box'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
