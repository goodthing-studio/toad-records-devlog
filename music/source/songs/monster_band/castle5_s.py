"""【12-05 我「都可以，接进游戏」：二阶段并回本文件（原来 77 小节 → 87）】Boss 8 小节后插「变身 2 小节（只剩低音、管钟、吸气上行）+ 二阶段 boss2 8 小节（出题更密、全队更满）」，歌长 +10 小节。

Monster Band 第 5 世界第 5 关（Boss，30 首新结构）：探戈对决（Tango Boss）— 122 BPM, E minor 主歌 -> E major 胜利, 4/4, 77 bars (~2:38).

风格规则（Docs/music-styles.md）：
  * 标志律动（从第 0 小节起）：探戈经典“咚—咚—咚—咚”重音行进 + 第 4 拍前切分（3.5）抢拍重音。
  * 标志乐器：班多钮手风琴代用音（GMH(21) + GMH(20) 厚实风箱）+ 大小提琴锐利拨弦（violins_pizz/cellos_pizz）+ 钢琴切分重音。
  * Boss 对决（S.boss_bar = 56）：探戈本身就是“对决舞”，用清晰呼应（bosscall 鼓桶呼 + 全队探戈切音答）对决 8 小节，胜利段转入晴朗 E 大调并响起午夜管钟敲十二下！
  * 童话点缀：管钟（tubular_bells()）钟楼报时。
"""
from engine import Song, GMH, midi
import instruments as I
from songs._util import Pen
from songs.cat_tower_404 import _funk as F
from songs.cat_tower_404._funk import voice, root
from songs.monster_band._hand import let_ring, check_bars, clip, catch, backbeat, player_bars, catch_kit, by_section
from songs.monster_band._world_kits import hand_perc, tubular_bells

F.EP = 'piano'
BPM = 122
VERSE = ['Em', 'Am', 'B7', 'Em', 'Em', 'Am', 'B7', 'Em']
PRE = ['Am', 'Em', 'C', 'B7']
CHORUS = ['Am', 'D7', 'G', 'C', 'F#m7b5', 'B7', 'Em', 'B7']
VICTORY = ['A', 'B7', 'E', 'C#m', 'F#m7', 'B7', 'E', 'E']
PLAN = ([('intro', c) for c in ['Em', 'Am', 'B7', 'Em']]
        + [('verse', c) for c in VERSE]
        + [('pre', c) for c in PRE]
        + [('chorus', c) for c in CHORUS]
        + [('verse2', c) for c in VERSE]
        + [('pre2', c) for c in PRE]
        + [('chorus2', c) for c in CHORUS]
        + [('ride', c) for c in VERSE]
        + [('break', c) for c in ['Am', 'C', 'F#m7b5', 'B7']]
        + [('boss', c) for c in ['Em', 'Em', 'C', 'C', 'Am', 'Am', 'B7', 'B7']]
        + [('morph', 'Em'), ('morph', 'B7')]
        + [('boss2', c) for c in ['Em', 'Em', 'C', 'C', 'Am', 'Am', 'B7', 'B7']]
        + [('victory', c) for c in VICTORY]
        + [('tag', c) for c in ['F#m7', 'B7', 'E']]
        + [('hits', 'E'), ('end', 'E')])
LEVEL = {'intro': 0, 'verse': 1, 'pre': 1, 'chorus': 2, 'verse2': 1, 'pre2': 1, 'chorus2': 2,
         'ride': 1, 'break': 0, 'boss': 2, 'morph': 0, 'boss2': 2, 'victory': 2, 'tag': 2, 'hits': 2, 'end': 2}
N = len(PLAN)
assert N == 87, N
SEC = [s for s, _ in PLAN]
CH = [c for _, c in PLAN]

IR, RENDER = F.look()
RENDER['target_lufs'] = -16.5
S = Song('castle5-s', BPM, 4, N, [LEVEL[s] for s in SEC], lead=0.3, tail=6.0, title='Midnight Clock Tango')
S.boss_bar = SEC.index('boss')
S.boss2_bar = SEC.index('boss2')
P = Pen(S, 5505)
S.part('drums', I.virtuosity_kit(room=0.20), db=-1, pan=0, verb=0.14)
S.part('bosscall', I.virtuosity_kit(room=0.24), db=-2, pan=0, verb=0.12)
S.part('perc', hand_perc(), db=-8, pan=0.24, verb=0.16, hp=140)
S.part('clap', hand_perc(), db=-13, pan=-0.22, verb=0.14)
S.part('bass', I.upright_bass(), db=-1, pan=0, verb=0.06, hp=35)
S.part('vpizz', I.violins_pizz(), db=-4, pan=-0.24, verb=0.20, hp=220)
S.part('cpizz', I.cellos_pizz(), db=-4, pan=0.20, verb=0.20, hp=90)
S.part('piano', I.grand_piano(), db=-4, pan=-0.12, verb=0.20, hp=140)
S.part('band', GMH(21, bright=(900, 4800), release=0.18, seed=55), db=-4, pan=0.08, verb=0.24,
       hp=160, lp=6600, peq=[(2400, -2.5, 1.0)])
S.part('tbell', tubular_bells(), db=-8, pan=0.30, verb=0.32, lp=8500)
S.dyn[0] = -4.2
S.dyn[1] = -3.2
P.feel.update(bass='pluck', vpizz='pluck', cpizz='pluck', piano='pluck', band='lead', tbell='lead')

INTRO_B = ['E5:1 G5:1 B5:1 D#5:1', 'E5:1 C6:1 A5:1 E5:1', 'F#5:1 D#5:1 B4:1 F#5:1', 'E5:1 B4:1 G4:1 -:1']
VERSE_B = [
    'E5:1 G5:.5 F#5:.5 E5:1 B4:1', 'C5:1 E5:.5 D5:.5 C5:1 A4:1',
    'B4:.5 D#5:.5 F#5:1 B5:1 F#5:1', 'G5:.5 F#5:.5 E5:1 B4:1 -:1',
    'B5:1 G5:.5 F#5:.5 E5:1 G5:1', 'A5:1 E5:.5 D5:.5 C5:1 E5:1',
    'F#5:.5 A5:.5 B5:1 D#6:1 B5:1', 'E5:.5 G5:.5 B5:1 E6:1 -:1',
]
PRE_M = ['C6:1 A5:.5 E5:.5 A5:1 C6:1', 'B5:1 G5:.5 E5:.5 G5:1 B5:1',
         'G5:1 E5:.5 C5:.5 E5:1 G5:1', 'F#5:.5 A5:.5 B5:1 D#6:1 -:1']
CHORUS_M = [
    'A5:1 C6:.5 E6:.5 C6:1 A5:1', 'F#5:1 A5:.5 D6:.5 C6:1 A5:1',
    'G5:1 B5:.5 D6:.5 B5:1 G5:1', 'E5:1 G5:.5 C6:.5 G5:1 E5:1',
    'F#5:1 A5:.5 C6:.5 A5:1 F#5:1', 'D#5:.5 F#5:.5 B5:1 A5:1 F#5:1',
    'E5:.5 G5:.5 B5:1 E6:1 B5:1', 'B5:.5 A5:.5 F#5:1 D#5:1 -:1',
]
VICTORY_M = [
    'A5:1 C#6:.5 E6:.5 C#6:1 A5:1', 'B5:.5 D#6:.5 F#6:1 D#6:1 B5:1',
    'G#5:1 B5:.5 E6:.5 B5:1 G#5:1', 'C#6:.5 G#5:.5 E5:1 G#5:1 C#6:1',
    'A5:.5 C#6:.5 F#6:1 E6:1 C#6:1', 'B5:.5 D#6:.5 F#6:1 B5:1 A5:1',
    'G#5:.5 B5:.5 E6:1 B5:1 G#5:1', 'E5:.5 G#5:.5 B5:1 E6:1 -:1',
]
check_bars(INTRO_B + VERSE_B + PRE_M + CHORUS_M + VICTORY_M)

CALLS = [
    [(0, 'tom_lo', 112), (2, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1.5, 'tom_lo', 100), (2, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1, 'tom_hi', 108), (2, 'tom_lo', 110), (3, 'tom_hi', 112)],
    [(0, 'tom_lo', 112), (1, 'tom_hi', 108), (1.5, 'tom_hi', 100), (2, 'tom_lo', 112), (3, 'tom_hi', 114)],
]
ANSWERS = ['J...J...', 'J..JJ...', 'J.F.J.F.', 'J.FFJ.F.']
# 二阶段（气球国王）：越打越凶（12-05 我：「变大第二形态 玩法什么的也没有变厉害啊？」→ 选「嘘」休止拍 + 吹风加速 + 越打越凶）
# 四句越来越长：5 → 5 → 7 → 9 下，最后一句上十六分；第 2–4 句各夹一个「嘘」（'shh'：出题时国王嘘一声 = 开镲「嚓」，回答时那一拍不能按）。
# 游戏里 Web.BossCall.cs BOSS_CALLS2 要和这里一致（x = 低，h = 高，s = 嘘）。
CALLS2 = [
    [(0, 'tom_lo', 114), (1, 'tom_hi', 108), (1.5, 'tom_hi', 102), (2, 'tom_lo', 112), (3, 'tom_hi', 114)],
    [(0, 'tom_lo', 114), (.5, 'tom_lo', 100), (1, 'tom_hi', 110), (2, 'tom_lo', 112), (2.5, 'shh', 96), (3, 'tom_hi', 114)],
    [(0, 'tom_lo', 114), (.5, 'tom_lo', 102), (1, 'tom_hi', 108), (1.5, 'shh', 96), (2, 'tom_lo', 112), (2.5, 'tom_lo', 102), (3, 'tom_hi', 110), (3.5, 'tom_hi', 114)],
    [(0, 'tom_lo', 114), (.25, 'tom_lo', 96), (.5, 'tom_hi', 106), (1, 'shh', 98), (1.5, 'tom_lo', 108), (2, 'tom_lo', 112), (2.25, 'tom_lo', 98), (2.5, 'tom_hi', 108), (3, 'tom_lo', 112), (3.5, 'tom_hi', 116)],
]
SHH = 'hh_open'


def answer2(calls):
    g = ['.'] * 16
    for t, art, _ in calls:
        if art != 'shh': g[int(t * 4)] = 'J' if art == 'tom_lo' else 'F'
    return ''.join(g)


BOSS2_PLAYER = [x for c in CALLS2 for x in ('................', answer2(c))]


def morph_section(b):
    # 变身：国王打开口袋把声音吞下去。第 1 小节只剩低音长音 + 管钟 + 心跳底鼓，手风琴从低往高半音爬（吸气）；第 2 小节桶鼓十六分渐强滚奏，B7 越拉越响，下一小节 boss2 落地。
    k = b - SEC.index('morph')
    c = CH[b]
    if k == 0:
        P.raw('bass', [(0, 4.0, root(c, 28 + 12), 84)], b)
        P.raw('tbell', [(0, 3.5, midi('E4'), 80)], b)
        P.raw('drums', [(0, .4, 'kick', 92), (2, .4, 'kick', 84)], b)
        P.raw('band', [(2 + i * .25, .24, midi('E4') + i, 60 + 3 * i) for i in range(8)], b)
    else:
        P.raw('bass', [(0, 4.0, root(c, 36), 90)], b)
        P.raw('band', [(0, 3.9, x, 70) for x in voice(c, 60)], b)
        P.raw('vpizz', [(i * .5, .2, x, 58 + 4 * i) for i in range(8) for x in voice(c, 64)[:1]], b)
        P.raw('bosscall', [(i * .25, .2, 'tom_lo' if i < 8 else 'tom_hi', 70 + 3 * i) for i in range(16)], b)


def boss2_section(b):
    k = b - SEC.index('boss2')
    c = CH[b]
    calls = CALLS2[k // 2]
    hush = [t for t, art, _ in calls if art == 'shh'] if k % 2 == 1 else []
    P.raw('bass', [x for x in [(0, .45, root(c, 36), 96), (1, .4, root(c, 36) + 7, 84), (2, .45, root(c, 36), 92), (3, .4, root(c, 36) + 7, 84)] if not any(abs(x[0] - h) < .01 for h in hush)], b)
    if k == 0:
        P.raw('drums', [(0, 1.2, 'crash', 96)], b)
    for i in range(8):
        if not any(abs(i * .5 - h) < .01 for h in hush):
            P.raw('perc', [(i * .5, .15, 'castanet', 72 if i % 2 == 0 else 58)], b)
    if k % 2 == 0:
        # 出题小节：底鼓 1、3 拍顶着，弦乐颤一下长音，桶鼓出题
        P.raw('drums', [(0, .35, 'kick', 100), (2, .35, 'kick', 92)], b)
        P.raw('cpizz', [(i * .25, .2, root(c, 48), 60) for i in range(16)], b)
        P.raw('piano', [(0, .35, x, 76) for x in voice(c, 58)], b)
        for t, art, vel in calls:
            P.raw('bosscall', [(t, .4 if art != 'shh' else .5, SHH if art == 'shh' else art, vel)], b)
    else:
        # 回答小节：全队探戈切音 + 手风琴重音，鼓照着出题敲；「嘘」那一拍整队都停（只留一声轻轻的「嚓」），玩家也别按
        P.raw('drums', [(i, .35, 'kick', 112 if i in (0, 2) else 96) for i in range(4) if i not in hush], b)
        tango_marcato(b, c, 2, skip=hush)
        P.raw('band', [(t, .3, x, 88) for t, art, _ in calls if art != 'shh' for x in voice(c, 60)], b)
        for t, art, vel in calls:
            if art == 'shh': P.raw('drums', [(t, .4, SHH, 54)], b)
            else: P.raw('drums', [(t, .38, 'kick' if art == 'tom_lo' else 'snare', vel)], b)


def tango_marcato(b, sym, lv, skip=()):
    r = root(sym, 36)
    vo = voice(sym, 58)
    ok = lambda t: not any(abs(t - x) < .01 for x in skip)   # 二阶段「嘘」那一拍空着
    # 4 sharp tango beats + "and of 4" pickup accent
    for i in range(4):
        if not ok(i): continue
        P.raw('cpizz', [(i, .3, r + 12, 86 if i == 0 else 78)], b)
        P.raw('vpizz', [(i, .28, x, 76 if i == 0 else 68) for x in vo], b)
        P.raw('piano', [(i, .25, x, 78 if i == 0 else 70) for x in vo], b)
    if ok(3.5): P.raw('piano', [(3.5, .20, x, 82) for x in vo], b)
    P.raw('bass', [x for x in [(0, .45, r, 94), (1, .4, r + 7, 82), (2, .45, r, 88), (3, .35, r + 7, 82), (3.5, .25, r + 7, 88)] if ok(x[0])], b)


def boss_section(b):
    k = b - SEC.index('boss')
    c = CH[b]
    P.raw('bass', [(0, 3.6, root(c, 36), 88)], b)
    if k % 2 == 0:
        P.raw('drums', [(i, .18, 'hh_foot', 56 if i == 0 else 44) for i in range(4)], b)
        P.raw('piano', [(0, .35, x, 72) for x in voice(c, 58)], b)
        for t, art, vel in CALLS[k // 2]:
            P.raw('bosscall', [(t, .4, art, vel)], b)
    else:
        P.raw('drums', [(i, .35, 'kick', 110 if i in (0, 2) else 94) for i in range(4)], b)
        tango_marcato(b, c, 2)
        for t, art, vel in CALLS[k // 2]:
            P.raw('drums', [(t, .38, 'kick' if art == 'tom_lo' else 'snare', vel)], b)


for b in range(N):
    s, c = SEC[b], CH[b]
    lv = LEVEL[s]
    if s == 'hits':
        for t in (0, 1.5, 3):
            P.raw('drums', [(t, .4, 'kick', 112), (t, .35, 'snare', 102)], b)
            P.raw('bass', [(t, .45, root(c, 36), 96)], b)
            P.raw('tbell', [(t, 2.5, root(c, 60), 80)], b)
        continue
    if s == 'end':
        P.raw('drums', [(0, .6, 'kick', 112), (0, .8, 'crash', 88)], b)
        P.raw('bass', [(0, 4.0, root(c, 36), 92)], b)
        P.raw('band', [(0, 4.0, x, 84) for x in voice(c, 60)], b)
        P.raw('tbell', [(0, 4.0, midi('E4'), 86)], b)
        continue
    if s == 'boss':
        boss_section(b)
        continue
    if s == 'morph':
        morph_section(b)
        continue
    if s == 'boss2':
        boss2_section(b)
        continue

    if lv == 0:
        P.raw('drums', [(0, .35, 'kick', 86), (2, .35, 'kick', 80), (1, .25, 'side', 76), (3, .25, 'side', 78)], b)
        P.raw('cpizz', [(0, .3, root(c, 48), 80), (2, .3, root(c, 48) + 7, 74)], b)
        if s == 'intro':
            P.add('band', INTRO_B[b], b, vel=84)
        elif s == 'break':
            # Midnight clock tolls approaching 12 chimes
            P.raw('tbell', [(0, 2.0, midi('E4'), 74), (2, 2.0, midi('E4'), 74)], b)
            if b == SEC.index('break') + 3:
                P.raw('bosscall', [(2 + k * .5, .3, 'tom_lo' if k < 2 else 'tom_hi', 82 + 8 * k) for k in range(4)], b)
        continue

    tango_marcato(b, c, lv)
    P.raw('drums', [(0, .4, 'kick', 102 + 6 * lv), (2, .4, 'kick', 92 + 6 * lv),
                    (1, .3, 'snare', 94 + 4 * lv), (3, .3, 'snare', 96 + 4 * lv)], b)
    for i in range(8):
        P.raw('drums', [(i * .5, .15, 'hh', 58 if i % 2 == 0 else 36)], b)
    if lv == 2:
        P.raw('perc', [(1, .2, 'castanet', 76), (3, .2, 'castanet', 78)], b)

    if s in ('verse', 'verse2'):
        idx = b - SEC.index(s)
        P.add('band', VERSE_B[idx], b, vel=86)
    elif s in ('pre', 'pre2'):
        P.add('vpizz', PRE_M[b - SEC.index(s)], b, vel=82)
        P.add('band', PRE_M[b - SEC.index(s)], b, vel=82)
    elif s in ('chorus', 'chorus2'):
        idx = b - SEC.index(s)
        P.add('band', CHORUS_M[idx], b, vel=90)
        P.add('vpizz', CHORUS_M[idx], b, vel=78)
    elif s == 'ride':
        idx = b - SEC.index('ride')
        P.add('piano' if idx < 4 else 'band', VERSE_B[idx], b, vel=86)
    elif s == 'victory':
        idx = b - SEC.index('victory')
        P.add('band', VICTORY_M[idx], b, vel=92)
        P.add('piano', VICTORY_M[idx], b, vel=82)
        # Complete the 12 midnight chimes across victory chorus!
        P.raw('tbell', [(0, 2.0, midi('E4'), 78), (2, 2.0, midi('B3'), 74)] if idx < 4 else [(0, 2.0, midi('E4'), 80)], b)
    elif s == 'tag':
        idx = b - SEC.index('tag')
        P.add('band', VICTORY_M[(4 + idx) % 8], b, vel=92)

# 玩家声部（2026-11-28 重写；原来 24 首共用一个 J.F.J.F. 模板）：午夜探戈（Boss）：四拍 marcato，隔一小节换 3-3-2 的切分，跳在响板上。
# J = 打，F = 跳；8 格 = 八分，16 格 = 十六分。同一段落家族每次回来打同一组（_hand.player_bars）。
# PLAYER_KIT：玩家这一下就是这面鼓；歌里这一刻没有鼓时 catch_kit 补上第一个。
PLAYER_KIT = {'J': [('drums', 'kick'), ('drums', 'tom_lo'), ('perc', 'castanet')],
              'F': [('perc', 'castanet'), ('snare', 'rim')]}
_PATS = {
    'verse': ['J.J.J.F.', 'J..J..J.', 'J.J.J.F.', 'J..J..F.'],
    'pre': ['J..J..F.', 'J..J..J.', 'J..J..F.', 'J.J.F...'],
    'chorus': ['J..J..JJ', 'J.J.J.F.', 'J..J..JJ', 'J.J.F...'],
    'boss': ['J.J.J.F.'],
}
_CHORUS_HARD = ['J..JJ.JJ', 'J.JJJ.J.', 'J..JJ.JJ', 'J.JJF...']
# ---- 2026-11-30 重写（统筹会话；规则同森林 4–6，见 unity-port/Docs/feedback-2026-11-30-charts.md 第 5.1 / 10 节，脚本 monster-band-archive/2026-11-30/rest-song-sources/design_rest.py）----
# 普通：从这首 11-28 按曲风写的型整形：第 1 拍、2 / 4 拍的跳、第 3 拍，再按歌里这一格的起音强度挑它自己的切分；相邻两下 ≥ 0.75 拍（跨小节也算），每小节至少空 1 拍，乐句最后一小节第 4 拍留空。
# 困难：普通的每一下都在，再从这首的困难型里加（可以加在空拍上：弱起、空拍后接按），八分连着 ≤ 3，主歌每小节 ≤ 5、副歌 ≤ 6。J 太多（> 70% / 77%）时 2、4（再 3）拍的 J 改成跳。
NEW_PLAYER = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'J...............', 'J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'J...............'],
    'pre': ['J.....J.....F...', 'J.....J.....F...', 'J.....J.....F...', 'J...F...F.......'],
    'chorus': ['J.....J.....F...', 'J...F.......F...', 'J.....J.....F...', 'J...F...F.......', 'J.....J.....F...', 'J...F.......F...', 'J.....J.....F...', 'J...F...F.......'],
    'verse2': ['J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'J...............', 'J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'J...............'],
    'pre2': ['J.....J.....F...', 'J.....J.....F...', 'J.....J.....F...', 'J...F...F.......'],
    'chorus2': ['J.....J.....F...', 'J...F.......F...', 'J.....J.....F...', 'J...F...F.......', 'J.....J.....F...', 'J...F.......F...', 'J.....J.....F...', 'J...F...F.......'],
    'ride': ['J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'J...............', 'J...F.......F...', 'J.....J.....F...', 'J...F.......F...', 'J...............'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'morph': ['................', '................'],
    'boss2': BOSS2_PLAYER,
    'victory': ['J.....J.....F...', 'J...F.......F...', 'J.....J.....F...', 'J...F...F.......', 'J.....J.....F...', 'J...F.......F...', 'J.....J.....F...', 'J...F...F.......'],
    'tag': ['J.....J.....F...', 'J...F.......F...', 'J.....J.....F...'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'verse': ['J...F...J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J.J.J.......', 'J...F...J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J.J.J.......'],
    'pre': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...F.......'],
    'chorus': ['J.....J.J...F...', 'J...F...J...F...', 'J.....J.J...F...', 'J...F...F.......', 'J.....J.J...F...', 'J...F...J...F...', 'J.....J.J...F...', 'J...F...F.......'],
    'verse2': ['J...F...J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J.J.J.......', 'J...F...J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J.J.J.......'],
    'pre2': ['J...J.J.J...F...', 'J...J.J.J...F...', 'J...J.J.J...F...', 'J...F...F.......'],
    'chorus2': ['J.....J.J...F...', 'J...F...J...F...', 'J.....J.J...F...', 'J...F...F.......', 'J.....J.J...F...', 'J...F...J...F...', 'J.....J.J...F...', 'J...F...F.......'],
    'ride': ['J...F...J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J.J.J.......', 'J...F...J...F...', 'J...J.J.J...F...', 'J...F...J...F...', 'J...J.J.J.......'],
    'break': ['J...............', 'J...............', 'J.......J.......', 'J.......J...J...'],
    'boss': ['................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...', '................', 'J...J...J...F...'],
    'morph': ['................', '................'],
    'boss2': BOSS2_PLAYER,
    'victory': ['J.....J.J...F...', 'J...F...J...F...', 'J.....J.J...F...', 'J...F...F.......', 'J.....J.J...F...', 'J...F...J...F...', 'J.....J.J...F...', 'J...F...F.......'],
    'tag': ['J.....J.J...F...', 'J...F...J...F...', 'J.....J.J...F...'],
    'hits': ['J.....J.....J...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {12: 'banner', 24: 'banner', 39: 'box', 44: 'trench'}
# 12-06：普通档「J.....J.....F...」第 2 拍后半（1.5 拍）那一下，歌里只有 catch_kit 补的底鼓——它进了引导层，mp3 里压低 10 dB，
# 加上二阶段更响、整首按响度对齐后前面小 1–2 dB，chart_lint「歌里有起音」只剩 94%（< 97%，10 下没起音）。
# 这些小节补一个探戈哈巴涅拉的后半拍：低音 + 大提琴拨弦在 1.5 拍点一下（不在引导层，不会被压低）。
for b, pat in PLAYER.items():
    if SEC[b] in ('boss', 'morph', 'boss2', 'hits', 'end') or LEVEL[SEC[b]] == 0 or pat[6] != 'J':
        continue
    r = root(CH[b], 36)
    P.raw('bass', [(1.5, .3, r, 92)], b)
    P.raw('cpizz', [(1.5, .25, r + 12, 86)], b)
catch_kit(S, PLAYER, PLAYER_KIT)
catch_kit(S, PLAYER_HARD, PLAYER_KIT, soft=True)
backbeat(S)
let_ring(S, N - 1, 7.0)
F.finish(S)
