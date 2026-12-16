"""Monster Band 第 3 世界第 5 关（Boss，30 首新结构）：桑巴（Samba）— 104 BPM, D minor 主歌 -> D major 胜利, 4/4, 77 bars (~2:59).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：苏尔多大鼓（taiko don/dok）2 & 4 拍重击 + 十六分小军鼓/坦伯林/沙锤 + 阿哥哥双铃（agogo_hi/lo）切分铃型。
  * 标志乐器：打击乐队（surdo + agogo + shaker + whistle 领队哨子）+ 尼龙吉他扫弦 + 钢琴和弦。
  * Boss 对决（S.boss_bar = 56）：领队哨子（whistle + bosscall）一呼、全打击乐队一应；胜利段转入晴朗 D 大调！
  * 童话点缀：马林巴（I.marimba()）闪亮双音。
"""
from engine import Song
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc

F.EP = 'piano'
BPM = 104
VERSE = ['Dm7', 'G7', 'Cmaj7', 'A7', 'Dm7', 'G7', 'C', 'A7']
PRE = ['Gm7', 'C7', 'Fmaj7', 'A7']
CHORUS = ['Dm7', 'G7', 'F', 'C', 'Bb', 'A7', 'Dm7', 'A7']
VICTORY = ['G', 'A7', 'D', 'Bm7', 'Em7', 'A7', 'D', 'D']
PLAN = ([('intro', c) for c in ['Dm7', 'G7', 'A7', 'Dm7']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['Gm7', 'C7', 'Fmaj7', 'A7']]
        + [('boss', c) for c in ['Dm7', 'Dm7', 'Bb', 'Bb', 'Gm7', 'Gm7', 'A7', 'A7']]
        + [('victory', c) for c in VICTORY]
        + [('tag', c) for c in ['Em7', 'A7', 'D']]
        + [('hits', 'D'), ('end', 'D')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'boss': 2, 'victory': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 77, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('sea5-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Carnival Whistle Boss')
S.boss_bar = SEC.index('boss')
P = Pen(S, 3505)
S.part('drums', I.virtuosity_kit(room=0.20), db=-2, pan=0, verb=0.14)
S.part('surdo', I.taiko_kit(), db=-1, pan=0, verb=0.18)
S.part('bosscall', hand_perc(), db=-4, pan=0, verb=0.16)
S.part('perc', hand_perc(), db=-6, pan=0.24, verb=0.18, hp=90)
S.part('clap', hand_perc(), db=-13, pan=-0.22, verb=0.16)
S.part('bass', I.upright_bass(), db=-2, pan=0, verb=0.06, hp=35)
S.part('nylon', I.nylon_guitar(), db=-5, pan=-0.24, verb=0.22, hp=140, lp=8500)
S.part('piano', I.grand_piano(), db=-6, pan=0.20, verb=0.22, hp=180)
S.part('marimba', I.marimba(), db=-6, pan=0.08, verb=0.24, lp=8500)
S.dyn[0] = -4.2
S.dyn[1] = -3.2
P.feel.update(bass='pluck', nylon='pluck', piano='pluck', marimba='lead')

INTRO_M = ['D5:.5 F5:.5 A5:1 F5:1 D5:1', 'G5:.5 B5:.5 D6:1 B5:1 G5:1',
           'A5:.5 G5:.5 E5:1 C#5:1 A4:1', 'D5:.5 F5:.5 A5:1 D6:1 -:1']
VERSE_M = [
    'A5:1 F5:.5 D5:.5 F5:1 A5:1', 'B5:1 G5:.5 D5:.5 G5:1 B5:1',
    'G5:1 E5:.5 C5:.5 E5:1 G5:1', 'E5:.5 G5:.5 A5:1 C#5:1 -:1',
    'D6:1 A5:.5 F5:.5 A5:1 D6:1', 'B5:1 G5:.5 D5:.5 G5:1 B5:1',
    'C6:.5 G5:.5 E5:.5 C5:.5 E5:1 G5:1', 'A5:.5 G5:.5 E5:.5 C#5:.5 A4:1 -:1',
]
PRE_M = ['G5:1 Bb5:.5 D6:.5 Bb5:1 G5:1', 'E5:1 G5:.5 Bb5:.5 C6:1 G5:1',
         'A5:1 F5:.5 C5:.5 F5:1 A5:1', 'A5:.5 G5:.5 E5:1 C#5:1 A4:1']
CHORUS_M = [
    'F5:1 A5:.5 D6:.5 A5:1 F5:1', 'G5:.5 B5:.5 D6:1 B5:1 G5:1',
    'C6:.5 A5:.5 F5:1 C5:.5 F5:.5 A5:1', 'G5:.5 E5:.5 C5:1 E5:1 G5:1',
    'Bb5:1 F5:.5 D5:.5 F5:1 Bb5:1', 'A5:.5 G5:.5 E5:1 C#5:1 A4:1',
    'D5:.5 F5:.5 A5:.5 D6:.5 A5:1 F5:1', 'E5:.5 G5:.5 A5:1 C#6:1 -:1',
]
VICTORY_M = [
    'G5:1 B5:.5 D6:.5 B5:1 G5:1', 'A5:.5 C#6:.5 E6:1 C#6:1 A5:1',
    'F#5:1 A5:.5 D6:.5 A5:1 F#5:1', 'B5:.5 F#5:.5 D5:1 F#5:1 B5:1',
    'E5:.5 G5:.5 B5:1 E6:1 B5:1', 'A5:.5 C#6:.5 E6:1 C#6:1 A5:1',
    'D5:.5 F#5:.5 A5:.5 D6:.5 A5:1 F#5:1', 'D5:.5 F#5:.5 A5:1 D6:1 -:1',
]
check_bars(INTRO_M + VERSE_M + PRE_M + CHORUS_M + VICTORY_M)

CALLS = [
    [(0, 'agogo_lo', 110), (2, 'agogo_hi', 110)],
    [(0, 'agogo_lo', 110), (1.5, 'agogo_lo', 98), (2, 'agogo_hi', 112)],
    [(0, 'agogo_lo', 110), (1, 'agogo_hi', 108), (2, 'agogo_lo', 110), (3, 'agogo_hi', 112)],
    [(0, 'agogo_lo', 110), (1, 'agogo_hi', 108), (1.5, 'agogo_hi', 100), (2, 'agogo_lo', 112), (3, 'agogo_hi', 114)],
]
ANSWERS = ['J...J...', 'J..JJ...', 'J.F.J.F.', 'J.FFJ.F.']


def samba_perc(b, lv):
    # Surdo 2 & 4 heavy, 1 muted
    P.raw('surdo', [(0, .3, 'dok', 78), (1, .45, 'don', 104 + 6 * (lv - 1)), (2, .3, 'dok', 78), (3, .45, 'don', 108 + 6 * (lv - 1))], b)
    for t, art, vel in ((0, 'agogo_hi', 82), (.75, 'agogo_lo', 74), (1.5, 'agogo_hi', 78), (2, 'agogo_lo', 82), (3, 'agogo_hi', 84), (3.5, 'agogo_lo', 72)):
        P.raw('perc', [(t, .25, art, vel)], b)
    for i in range(8):
        P.raw('perc', [(i * .5, .15, 'shk_d' if i % 2 == 0 else 'shk_u', 68 if i % 2 == 0 else 44)], b)
    if lv == 2:
        P.raw('perc', [(i, .22, 'tamb', 76 if i in (1, 3) else 56) for i in range(4)], b)
        P.raw('clap', [(1, .2, 'clap', 80), (3, .2, 'clap', 82)], b)


def boss_section(b):
    k = b - SEC.index('boss')
    c = CH[b]
    P.raw('bass', [(0, 3.6, root(c, 36), 88)], b)
    if k % 2 == 0:
        P.raw('drums', [(i, .18, 'hh_foot', 56 if i == 0 else 44) for i in range(4)], b)
        if k == 0:
            P.raw('bosscall', [(0, .4, 'whistle', 84)], b)
        for t, art, vel in CALLS[k // 2]:
            P.raw('bosscall', [(t, .35, art, vel)], b)
    else:
        P.raw('drums', [(i, .35, 'kick', 110 if i in (0, 2) else 94) for i in range(4)], b)
        samba_perc(b, 2)
        for t, art, vel in CALLS[k // 2]:
            P.raw('drums', [(t, .38, 'kick' if art == 'agogo_lo' else 'snare', vel)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('surdo', [(t, .5, 'don', 112)], b)
            P.raw('bass', [(t, .45, root(c, 36), 94)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 86)], b)
        P.raw('surdo', [(0, .9, 'don', 112)], b)
        P.raw('perc', [(0, .6, 'whistle', 78)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('marimba', [(0, 2.5, root(c, 72) + 12, 86)], b)
        continue
    if s == 'boss':
        boss_section(b)
        continue

    if lv == 0:
        P.raw('perc', [(0, .25, 'agogo_hi', 78), (1.5, .25, 'agogo_lo', 72), (2, .25, 'agogo_hi', 76), (3, .25, 'agogo_lo', 74)], b)
        if b == 0:
            P.raw('perc', [(0, .4, 'whistle', 74)], b)
        P.raw('surdo', [(1, .35, 'don', 86), (3, .35, 'don', 90)], b)
        P.raw('drums', [(0, .3, 'kick', 82), (1, .2, 'side', 74), (2, .3, 'kick', 76), (3, .2, 'side', 76)], b)
        if s == 'intro':
            P.add('marimba', INTRO_M[b], b, vel=82)
        elif b == SEC.index('break') + 3:
            P.raw('bosscall', [(0, .4, 'whistle', 80)] + [(2 + k * .5, .25, 'agogo_hi' if k % 2 else 'agogo_lo', 84 + 6 * k) for k in range(4)], b)
        continue

    samba_perc(b, lv)
    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    r = root(c, 36)
    P.raw('bass', [(0, .6, r, 92), (1.5, .4, r + 7, 80), (2, .6, r, 86), (3.5, .4, r + 7, 80)], b)
    vo = voice(c, 58)
    for t in (0, 0.75, 1.5, 2.5, 3.0):
        P.raw('nylon', [(t + k * .01, .24, x, 72 - 2 * k) for k, x in enumerate(vo)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('marimba', VERSE_M[idx], b, vel=86)
    elif s in ('pre', 'pre2'):
        P.add('piano', PRE_M[b - SEC.index(s)], b, vel=84)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('piano', CHORUS_M[idx], b, vel=86)
        P.add('marimba', CHORUS_M[idx], b, vel=78)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('piano' if idx < 4 else 'marimba', VERSE_M[idx], b, vel=84)
    elif s == 'victory':
        idx = b - SEC.index('victory')
        P.add('piano', VICTORY_M[idx], b, vel=90)
        P.add('marimba', VICTORY_M[idx], b, vel=82)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('piano', VICTORY_M[(4 + idx) % 8], b, vel=88)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：桑巴（Boss）：苏尔多大鼓每拍一下，副歌跟阿哥哥铃的切分。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('surdo', 'don'), ('surdo', 'dok'), ('perc', 'agogo_lo'), ('perc', 'agogo_hi'), ('drums', 'kick')],
              'F': [('clap', 'clap'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J...J...J...F...', 'J...F...J...F...', 'J...J...J...F...', 'J...J...F.......'],
    'pre': ['J..J..J.J...F...', 'J..J..J.F...J...', 'J..J..J.J...F...', 'J..J..J.F.......'],
    'chorus': ['J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...J.J.', 'J..J..J.F.......'],
    'boss': ['J...J...J...F...'],
}
_CHORUS_HARD = ['J..JJ.J.J...J.J.', 'J..JJ.J.J...F...', 'J..JJ.J.J.J.J.J.', 'J..JJ.J.F.......']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre': ['J.......J...F...', 'J.......F...F...', 'J.......J...F...', 'J..J....F.......'],
    'chorus': ['J..J....J...F...', 'J..J....J...F...', 'J..J....J...F...', 'J..J....F.......', 'J..J....J...F...', 'J..J....J...F...', 'J..J....J...F...', 'J..J....F.......'],
    'verse2': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'pre2': ['J.......J...F...', 'J.......F...F...', 'J.......J...F...', 'J..J....F.......'],
    'chorus2': ['J..J....J...F...', 'J..J....J...F...', 'J..J....J...F...', 'J..J....F.......', 'J..J....J...F...', 'J..J....J...F...', 'J..J....J...F...', 'J..J....F.......'],
    'ride': ['J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......', 'J...F.......F...', 'J...F.......F...', 'J...F.......F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'victory': ['J..J....J...F...', 'J..J....J...F...', 'J..J....J...F...', 'J..J....F.......', 'J..J....J...F...', 'J..J....J...F...', 'J..J....J...F...', 'J..J....F.......'],
    'tag': ['J..J....J...F...', 'J..J....J...F...', 'J..J....J...F...'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre': ['J...J.J.J...F...', 'J...J.J.F...F...', 'J...J.J.J...F...', 'J..J..J.F.......'],
    'chorus': ['J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.F.......', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.F.......'],
    'verse2': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'pre2': ['J...J.J.J...F...', 'J...J.J.F...F...', 'J...J.J.J...F...', 'J..J..J.F.......'],
    'chorus2': ['J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.F.......', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.F.......'],
    'ride': ['J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......', 'J...F...J...F...', 'J...F...J...F...', 'J...F...J...F...', 'J...F...F.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'victory': ['J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.F.......', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.F.......'],
    'tag': ['J..J..J.J...F...', 'J..J..J.J...F...', 'J..J..J.J...F...'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {12: 'banner', 24: 'banner', 39: 'box', 44: 'trench'}
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
