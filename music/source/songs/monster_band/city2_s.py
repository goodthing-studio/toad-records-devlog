"""Monster Band 风格试写：放克 B 版，加号类点缀 — the SAME song as style_funk.py (every note, the same random
stream), plus two soft horns that only punctuate. A/B for me (2026-11-16): "号类可以做两个来测试对比，
我如果觉得还是很难听，我就不要".

How the horns are kept from being harsh (songwriting.md 第八节, 第十节):
  * harmon-muted trumpet (VSCO 'harmonM-sus', played short) + tenor trombone staccato an octave-ish under;
  * velocities 66-86, hard cap 92 after phrasing (the top layer 'blasts');
  * far back: low fader, more room, low-pass 4.5 / 3 kHz, the harmon's 2-2.75 kHz resonance cut 6 dB;
  * they never carry the tune: only the chorus answers (bars 2 / 4), a punch on the chorus landing, stabs at the
    end of solo phrases, and the final hits.

Run:  python3 render.py monster_band/style_funk_horns --out out/monster_band
"""
import instruments as I
from songs._util import Pen
from songs.cat_tower_404._funk import voice
from songs.monster_band import style_funk as A
from songs.monster_band._hand import clip, by_section, catch

S = A.S
S.id = 'city2-s'
S.title = 'Wind-up Funk (horns)'
S.part('tpt', I.orch('trumpet', 'harmon'), db=-15, pan=0.30, verb=0.34, hp=300, lp=4500,
       peq=[(2400, -6, 1.2), (1000, -2, 1.0)])
S.part('tbn', I.orch('trombone', 'stac'), db=-16, pan=-0.22, verb=0.30, hp=90, lp=3000, peq=[(1000, -2, 1.0)])
H = Pen(S, 7716)                        # its own random stream: A's notes stay exactly as they are
H.feel['tpt'] = 'lead'
H.feel['tbn'] = 'lead'
n = H.n


def stab(b, beat, sym, v, dur=.3):
    hi = voice(sym, 64)[-2:]            # two trumpets on the top chord tones
    H.raw('tpt', [(beat, dur, x, clip(v - (0 if k else 4))) for k, x in enumerate(hi)], b)
    H.raw('tbn', [(beat, dur, voice(sym, 50)[0], clip(v - 6))], b)


def answer(b, mel, v):
    """The chorus answer: trumpet on the tune, trombone a sixth-ish under (an octave under the line)."""
    H.add('tpt', mel, b, vel=v)
    H.add('tbn', mel, b, vel=v - 8, octave=-1)


for b0, big in ((16, 0), (36, 3), (60, 6)):
    for i in range(8):
        b = b0 + i
        if i in A.ANSWER:
            answer(b, A.ANSWER[i], 76 + big)
        if i in (0, 4):                 # a punch where the chorus lands (with the crash)
            stab(b, 0, A.CH[b], 80 + big, dur=.25)
        if i == 7:                      # the pickup bar: horns double the guitar's last four notes
            H.add('tpt', A.HOOK[7], b, vel=72 + big)
for i in (1, 3, 5, 7):                  # solo: a stab at the end of every second phrase bar
    b = 44 + i
    stab(b, 3, A.CH[b], 70 + i)
    stab(b, 3.5, A.CH[b], 76 + i, dur=.35)
for b, sym in ((68, 'A9'), (69, 'B9'), (70, 'E9')):   # tag: the punch on each bar
    stab(b, 0, sym, 84, dur=.3)
for beat, vv in ((0, 80), (1.5, 84), (3, 88)):       # the three band hits
    stab(71, beat, 'E9', vv, dur=.35)
H.raw('tpt', [(0, 3.0, n('B4'), 70), (0, 3.0, n('E5'), 74)], 72)
H.raw('tbn', [(0, .6, n('E3'), 72)], 72)

for k in ('tpt', 'tbn'):                # brass cap after phrasing: the top layer blasts
    S.parts[k]['notes'] = [(t, d, x, min(v, 92)) for t, d, x, v in S.parts[k]['notes']]
SEC = A.SEC
# (旧写法：style_funk.py 里的 PLAYER 不再用；style_funk 里已 catch 过的旧点留在歌里，普通谱的点都是旧点的子集；困难里新增的反拍用 catch 补一声轻底鼓)
# ---- 2026-11-30 重写（试玩：谱面太密、太乱）----
# 普通 = 正拍骨架 + 每个副歌乐句 1 个切分（只放在歌里真有重音的格）：每小节约 3 下、八分连着最多 3 下、每个乐句末尾留空拍。
# 困难 = 歌里手写的困难型按规则整形（每小节上限、八分连着 ≤ 3、不贴十六分、句尾第 4 拍留空），每个小节都写明（PLAYER_HARD_FULL：不再由机器补点）。
NEW_PLAYER = {
    'intro': ['J.......', 'J.......', 'J...J...', 'J...J...'],
    'groove': ['J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.'],
    'verse': ['J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.'],
    'chorus': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'inter': ['J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.'],
    'verse2': ['J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.....', 'J.F.J.F.'],
    'chorus2': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'solo': ['J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.', 'J.F.....', 'J.F...F.', 'J.F.J...', 'J.F.J.F.'],
    'breakdown': ['J.....F.', 'J.....F.', 'J.....F.', 'J.F.J.F.'],
    'build': ['J...J...', 'J.F.J...', 'J.F.J.F.', 'J.F.J.F.'],
    'chorus3': ['J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.', 'J.F.J...', 'J.F.J.F.', 'J..JJ...', 'J.F.J.F.'],
    'tag': ['J.F.J...', 'J.F.J.F.', 'J..JJ...'],
    'hits': ['J..J..F.'],
    'end': ['J.......'],
}
NEW_HARD = {
    'intro': ['J...............', 'J...............', 'J.......J.......', 'J.......J.......'],
    'groove': ['J...F...........', 'J...F.......F...', 'J...F...........', 'J...F...J...F...'],
    'verse': ['J...F...........', 'J...F.......F...', 'J...F...........', 'J...F...J.J.F...', 'J...F...........', 'J...F.......F...', 'J...F...........', 'J...F...J.J.F...'],
    'chorus': ['J.J.F...J.......', 'J...F...J...F...', 'J.J...J.J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...', 'J.J...J.J.......', 'J...F...J...F...'],
    'inter': ['J...F...........', 'J...F.......F...', 'J...F...........', 'J...F...J...F...'],
    'verse2': ['J...F...........', 'J...F.......F...', 'J...F...........', 'J...F...J.J.F...', 'J...F...........', 'J...F.......F...', 'J...F...........', 'J...F...J.J.F...'],
    'chorus2': ['J.J.F...J.......', 'J...F...J...F...', 'J.J...J.J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...', 'J.J...J.J.......', 'J...F...J...F...'],
    'solo': ['J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...', 'J...F...........', 'J...F.......F...', 'J...F...J.......', 'J...F...J...F...'],
    'breakdown': ['J...........F...', 'J...........F...', 'J...........F...', 'J...F...J...F...'],
    'build': ['J.......J.......', 'J...F...J.......', 'J...F...J.J.F...', 'J.J.F...J.J.F...'],
    'chorus3': ['J.J.F...J.......', 'J...F...J...F...', 'J.J...J.J.......', 'J...F...J...F...', 'J.J.F...J.......', 'J...F...J...F...', 'J.J...J.J.......', 'J...F...J...F...'],
    'tag': ['J.J.F...J.......', 'J...F...J...F...', 'J.J...J.J.......'],
    'hits': ['J.....J.....F...'],
    'end': ['J...............'],
}
PLAYER = by_section(SEC, NEW_PLAYER)
PLAYER_HARD = by_section(SEC, NEW_HARD)
PLAYER_HARD_FULL = True
# 按住类（2026-12-01，unity-port/Tools/holds.py 的设计器按规则挑的，可以手改）：{小节: 种类}，小节号同 PLAYER。
# banner 横幅 / windup 发条 / trench 坑道（两小节）在乐句第 1 拍按下；box 鼓箱 = 这一小节前三拍的音符变成橙点。里面响的都是谱上这几下（歌里的鼓）。
PLAYER_HOLDS = {20: 'banner', 39: 'box', 56: 'banner'}
catch(S, PLAYER_HARD, soft=True)
