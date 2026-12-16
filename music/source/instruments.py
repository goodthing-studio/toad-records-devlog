"""Instrument presets. Root-note naming checked by pitch detection (2026-11-07):
VSCO-2 strings, glockenspiel and VCSL Dan Tranh name notes one octave low (their C3 = MIDI 60),
so they get transpose=+12. VSCO harp and VCSL hand chimes use C4 = 60.
VSCO organ files are numbered: Man3Quiet_NNN -> MIDI NNN-86.
"""
import os, re, glob
from engine import Sampler, Kit, GM, Region, note_regions, one_shots, LIBS, midi

VS = 'VSCO-2-CE/'
VC = 'VCSL/'
NOTE_RX = r'_(?P<note>[A-G]#?-?\d)_(?P<layer>v\d)(?:_(?:rr|RR)?(?P<rr>\d))?'


# ---- VSCO-2 CE strings (real section recordings, CC0)
def violins_sus():
    return Sampler(note_regions(VS + 'Strings/Violin Section/susVib', NOTE_RX, transpose=12),
                   kind='sustain', release=0.45, attack=0.04, vel_curve=1.2)


def violas_sus():
    return Sampler(note_regions(VS + 'Strings/Viola Section/susvib', NOTE_RX, transpose=12),
                   kind='sustain', release=0.45, attack=0.04, vel_curve=1.2)


def cellos_sus():
    return Sampler(note_regions(VS + 'Strings/Cello Section/susvib', r'susvib_(?P<note>[A-G]#?\d)_(?P<layer>v\d)_(?P<rr>\d)',
                                transpose=12), kind='sustain', release=0.5, attack=0.05, vel_curve=1.2)


def contrabass_sus():
    return Sampler(note_regions(VS + 'Strings/Solo Contrabass/SusNV', NOTE_RX, transpose=12),
                   kind='sustain', release=0.5, attack=0.03, vel_curve=1.2)


def violins_pizz():
    return Sampler(note_regions(VS + 'Strings/Violin Section/Pizz', NOTE_RX, transpose=12),
                   kind='oneshot', ring=1.6, vel_curve=1.3)


def cellos_pizz():
    return Sampler(note_regions(VS + 'Strings/Cello Section/pizzT', r'pizzT_(?P<note>[A-G]#?\d)_(?P<layer>v\d)_RR(?P<rr>\d)',
                                transpose=12), kind='oneshot', ring=2.2, vel_curve=1.3)


def harp():
    return Sampler(note_regions(VS + 'Strings/Harp', r'KSHarp_(?P<note>[A-G]#?\d)_(?P<layer>[a-z]+)',
                                layer_order=['mf', 'mp', 'f']), kind='oneshot', ring=5.0, vel_curve=1.4, layers=1)


def organ_quiet():
    regs = []
    for f in sorted(glob.glob(os.path.join(LIBS, VS, 'Keys/Organ/Quiet/NT5_Man3Quiet_*.wav'))):
        n = int(re.search(r'_(\d{3})_', f)[1]) - 86
        regs.append(Region(f, n))
    return Sampler(regs, kind='sustain', release=0.6, attack=0.06, vel_curve=0.8)


def glock():
    return Sampler(note_regions(VS + 'Percussion/Glock', r'glock_medium_(?P<note>[A-G]#?\d)', transpose=12),
                   kind='oneshot', ring=3.0, vel_curve=1.5)


# ---- VCSL (CC0)
def dan_tranh():
    """Vietnamese 16-string zither, plucked; closest real recording to a koto we have."""
    regs = note_regions(VC + 'Chordophones/Zithers/Dan Tranh/Normal', r'^(?P<note>[A-G]#?\d)_(?P<layer>mf|f|ff)_(?P<rr>\d)',
                        layer_order=['mf', 'f', 'ff'], transpose=12)
    return Sampler(regs, kind='oneshot', ring=3.5, vel_curve=1.3)


def dan_tranh_trem():
    regs = note_regions(VC + 'Chordophones/Zithers/Dan Tranh/Tremolo', r'^(?P<note>[A-G]#?\d)_Trem_(?P<rr>\d)', transpose=12)
    return Sampler(regs, kind='sustain', release=0.3, vel_curve=1.2)


# measured 2026-12-01 (autocorrelation, median of 0.2 s windows from 0.25 s on), cents off the file's note.
# ab6_sus_rr2 reads -98: probably a G5 played as G#5 -- left alone (outside the +-40 window), avoid G#5.
ERHU_SUS_CENTS = {'a5_sus_rr1': 11, 'a5_sus_rr2': 8, 'a6_sus_rr1': 21, 'a6_sus_rr2': 34, 'ab5_sus_rr1': -9,
                  'ab5_sus_rr2': -12, 'ab6_sus_rr1': -4, 'ab6_sus_rr2': -98, 'b5_sus_rr1': 7, 'b5_sus_rr2': 4,
                  'bb5_sus_rr1': 5, 'bb5_sus_rr2': 7, 'c6_sus_rr1': 7, 'c6_sus_rr2': 0, 'd5_sus_rr1': -22,
                  'd5_sus_rr2': -16, 'd6_sus_rr1': 9, 'd6_sus_rr2': 5, 'db6_sus_rr1': -9, 'db6_sus_rr2': -12,
                  'e5_sus_rr1': 7, 'e5_sus_rr2': 3, 'e6_sus_rr1': -7, 'e6_sus_rr2': -6, 'eb5_sus_rr1': -2,
                  'eb5_sus_rr2': -17, 'eb6_sus_rr1': -3, 'eb6_sus_rr2': -7, 'f5_sus_rr1': 12, 'f5_sus_rr2': 13,
                  'f6_sus_rr1': 12, 'f6_sus_rr2': 21, 'g5_sus_rr1': 0, 'g5_sus_rr2': -4, 'g6_sus_rr1': -11,
                  'g6_sus_rr2': -5, 'gb5_sus_rr1': -3, 'gb5_sus_rr2': -6, 'gb6_sus_rr1': -16, 'gb6_sus_rr2': 20}


def erhu(art='sus'):
    """Erhu (libs/erhu-aliexpress, CC0), close-miked stereo, 2 round robins, no velocity layers.
    The files are named one octave high: erhu_a5 = 441 Hz = A4, erhu_d5 = D4 (checked by pitch detection
    2026-12-01). Range D4-G5, the open D string up. art: 'sus' long bow (vibrato is in the recording),
    'st' short bow, 'stac' staccato (3 rr)."""
    regs = []
    for f in sorted(glob.glob(os.path.join(LIBS, 'erhu-aliexpress/Samples', art, '*.wav'))):
        m = re.search(r'erhu_([a-g]b?)(\d)_[a-z]+_rr(\d)', os.path.basename(f))
        if m:
            r = Region(f, midi(m[1][0].upper() + m[1][1:] + str(int(m[2]) - 1)), 0, int(m[3]))
            off = ERHU_SUS_CENTS.get(os.path.basename(f)[5:-4], 0) if art == 'sus' else 0
            if 8 <= abs(off) <= 40:          # the cheap erhu's own tuning (median over the vibrato); pull it in
                r.cents = -off
            regs.append(r)
    if art == 'sus':
        return Sampler(regs, kind='sustain', release=0.09, attack=0.03, vel_curve=1.1)   # one string, one note: short tail
    return Sampler(regs, kind='oneshot', ring=0.9, vel_curve=1.3)


def wood_perc():
    """Wood for a Chinese band (VCSL, CC0): 'wb' woodblock click (pp / mp / f, the 梆子 of the band) and the
    slit drum 'log_hi' / 'log_lo' (a warm 木鱼-like knock, 3 layers)."""
    W, L = 'VCSL/Idiophones/Struck Idiophones/Woodblock/', 'VCSL-flat/Slit_Drum/'
    wb = one_shots([(W + f'wood_click_pp_rr{r}.wav', 'pp', r) for r in (1, 2, 3)] + [(W + 'wood_click_mp.wav', 'mp', 0)]
                   + [(W + f'wood_click_f_rr{r}.wav', 'f', r) for r in (1, 2)], ['pp', 'mp', 'f'])
    log = lambda k: one_shots([(L + f'LogDrum{k}_MedM_v{v}_rr1_Sum.wav', f'v{v}', 0) for v in (1, 2, 3)])
    sm = lambda regs, ring: Sampler(regs, ring=ring, vel_curve=1.0)
    return Kit({'wb': (sm(wb, 0.35), 0), 'log_hi': (sm(log('Hi'), 0.6), 0), 'log_lo': (sm(log('Lo'), 0.8), 0)})


def hand_chimes():
    regs = note_regions(VC + 'Idiophones/Struck Idiophones/Hand Chimes', r'sus_(?P<note>[A-G]#?\d)_r0(?P<rr>\d)_main')
    return Sampler(regs, kind='oneshot', ring=4.0, vel_curve=1.5, attack=0.003)


BD2 = VC + 'Membranophones/Struck Membranophones/Bass Drum 2/'
BD1 = VC + 'Membranophones/Struck Membranophones/Bass Drum 1/'
FD = VC + 'Membranophones/Struck Membranophones/Frame Drum/'
WB = VC + 'Idiophones/Struck Idiophones/Woodblock/'


def taiko_kit():
    """Japanese drum ensemble built from real concert bass drum + frame drums + woodblock, plus GM taiko
    layered on top in the song (see ninja song). Articulations:
      don  - big low hit (o-daiko)       ka  - rim/wood click
      shime- tight high drum (muted frame drum)   hira - open frame drum
    """
    bass = one_shots([(BD2 + 'bassdrum_hit_pp1.wav', 'a', 0), (BD2 + 'bassdrum_hit_pp2.wav', 'a', 1),
                      (BD2 + 'bassdrum_hit_mp1.wav', 'b', 0), (BD2 + 'bassdrum_hit_mp2.wav', 'b', 1),
                      (BD2 + 'bassdrum_hit_mf1.wav', 'c', 0), (BD2 + 'bassdrum_hit_mf2.wav', 'c', 1),
                      (BD2 + 'bassdrum_hit_f.wav', 'd', 0), (BD2 + 'bassdrum_hit_ff.wav', 'e', 0)])
    bd1 = one_shots([(BD1 + f'BDrumNew_hit_v{v}_rr{r}_Sum.wav', f'v{v}', r) for v in (2, 3, 5, 7) for r in (1, 2)])
    shime = one_shots([(FD + f'HDrumS_HitMuted_v{v}_rr{r}_Sum.wav', f'v{v}', r) for v in (2, 3) for r in (1, 2)])
    hira = one_shots([(FD + f'HDrumL_Hit_v{v}_rr{r}_Sum.wav', f'v{v}', r) for v in (2, 3) for r in (1, 2)])
    ka = one_shots([(WB + 'wood_click_pp_rr1.wav', 'a', 0), (WB + 'wood_click_pp_rr2.wav', 'a', 1),
                    (WB + 'wood_click_mp.wav', 'b', 0), (WB + 'wood_click_f_rr1.wav', 'c', 0),
                    (WB + 'wood_click_f_rr2.wav', 'c', 1), (WB + 'wood_click_ff.wav', 'd', 0)])
    return Kit({
        'don': (Sampler(bass, ring=2.4, vel_curve=1.4), 0),
        'dok': (Sampler(bd1, ring=1.2, vel_curve=1.4), 3),        # shorter, punchier low drum
        'shime': (Sampler(shime, ring=0.5, vel_curve=1.5), 4),     # pitched up: tight & high
        'hira': (Sampler(hira, ring=1.2, vel_curve=1.5), 0),
        'ka': (Sampler(ka, ring=0.4, vel_curve=1.5), 0),
    })


def waltz_kit():
    """Soft orchestral pulse for the waltzes: a low drum on ONE, brushed frame-drum taps on two and three."""
    boom = one_shots([(BD2 + 'bassdrum_hit_pp1.wav', 'a', 0), (BD2 + 'bassdrum_hit_pp2.wav', 'a', 1),
                      (BD2 + 'bassdrum_hit_mp1.wav', 'b', 0), (BD2 + 'bassdrum_hit_mp2.wav', 'b', 1)])
    frame = one_shots([(FD + f'HDrumL_Hit_v{v}_rr{r}_Sum.wav', f'v{v}', r) for v in (2, 3) for r in (1, 2)])
    tap = one_shots([(FD + f'HDrumS_HitMuted_v{v}_rr{r}_Sum.wav', f'v{v}', r) for v in (2, 3) for r in (1, 2)])
    hand = one_shots([(FD + 'HDrumL_Hand_rr1_Sum.wav', 'a', 0), (FD + 'HDrumS_Hand_v1_rr1_Sum.wav', 'a', 1)])
    return Kit({
        'boom': (Sampler(boom, ring=1.8, vel_curve=1.3), 0),
        'frame': (Sampler(frame, ring=0.9, vel_curve=1.4), 0),
        'tap': (Sampler(tap, ring=0.35, vel_curve=1.5), 0),
        'hand': (Sampler(hand, ring=0.4, vel_curve=1.5), 0),
    })


# ---- GeneralUser GS presets (GM program numbers are 0-based)
def gm(name, **kw):
    progs = dict(music_box=10, celesta=8, glockenspiel=9, harp=46, pizz=45, strings=48, slow_strings=49,
                 timpani=47, church_organ=19, reed_organ=20, shamisen=106, koto=107, shakuhachi=77, flute=73,
                 taiko=116, tubular_bells=14, contrabass=43, cello=42, choir=52, oboe=68, bassoon=70,
                 pan_flute=75, kalimba=108, tremolo_strings=44, harpsichord=6, vibes_gm=11)
    vib = dict(shakuhachi=(14, 5.2, 0.35), flute=(10, 5.5, 0.3), choir=(8, 5.0, 0.3), oboe=(10, 5.5, 0.3))
    if name in vib and 'vibrato' not in kw:
        kw['vibrato'] = vib[name]
    if name in ('shakuhachi', 'flute', 'choir', 'oboe', 'strings', 'slow_strings'):
        kw.setdefault('swell', True)
    return GM(progs[name], **kw)


# =============================================================================== added 2026-11-07 (monster-band session)
# Multi-velocity CC0 recordings from the full VCSL (libs/VCSL keeps the upstream folder layout).
# All of these name notes one octave low (pitchcheck.py: +12.0), hence transpose=12.
# Layered recordings carry the loudness themselves, so vel_curve stays gentle (0.8) instead of 1.6.
VC_I = VC + 'Idiophones/Struck Idiophones/'
VL_RX = r'_(?P<note>[A-G]#?-?\d)_(?P<layer>vl?\d)_rr(?P<rr>\d)'


def tenor_sax(style='Non-Vibrato'):
    """VCSL tenor sax (Brett): 'Non-Vibrato' (3 layers), 'Staccato' (2 layers, up to 7 rr). Sustained styles loop."""
    regs = note_regions(VC + 'Aerophones/Reed Aerophones/Tenor Saxophone/' + style, VL_RX, transpose=12)
    if style == 'Staccato':
        return Sampler(regs, kind='oneshot', ring=0.8, vel_curve=0.8)
    return Sampler(regs, kind='sustain', release=0.18, attack=0.015, vel_curve=0.8)


def vibraphone(mallets='Soft'):
    """VCSL vibes, 'Soft' or 'Hard' mallets, 2-3 layers."""
    regs = note_regions(VC_I + f'Vibraphone/{mallets} Mallets', r'_(?P<note>[A-G]#?\d)_(?P<layer>v\d)_rr(?P<rr>\d)', transpose=12)
    return Sampler(regs, kind='oneshot', ring=4.0, vel_curve=0.9, damp=1.6)


def marimba():
    """VCSL marimba, soft / med / loud."""
    regs = note_regions(VC_I + 'Marimba', r'_(?P<note>[A-G]#?\d)_(?P<layer>soft|med|loud)_(?P<rr>\d+)',
                        layer_order=['soft', 'med', 'loud'], transpose=12)
    return Sampler(regs, kind='oneshot', ring=2.2, vel_curve=0.8)


def xylophone(mallets='Medium'):
    """VCSL xylophone, 'Soft' / 'Medium' / 'Hard' mallets, pp / ff."""
    regs = note_regions(VC_I + f'Xylophone/{mallets} Mallets', r'_(?P<note>[A-G]#?\d)_(?P<layer>pp|ff)_(?P<rr>\d+)',
                        layer_order=['pp', 'ff'], transpose=12)
    return Sampler(regs, kind='oneshot', ring=1.5, vel_curve=0.9)


def upright_piano():
    """VCSL Yamaha upright, 3 layers x 2 rr, sampled every fifth (C and G). Damped at note end like a key release."""
    regs = note_regions(VC + 'Chordophones/Zithers/Upright Piano, Yamaha/Sustains', VL_RX, transpose=12)
    return Sampler(regs, kind='oneshot', ring=7.0, vel_curve=0.8, damp=1.0)


def vcsl_perc():
    """Real hand percussion (VCSL, CC0). Articulations:
      shk_dn / shk_up  small shaker, one stroke down / up (alternate them for 16ths)
      shk              large shaker hit        tamb  tambourine hit (2 layers)     sleigh  sleigh bells hit
      tri / tri_m      triangle open / muted   clap  handclap (6 rr)               cowbell / cowbell_m
    """
    S_ = VC_I
    one = lambda files, layers=None: one_shots(files, layers)
    shk_dn = one([(S_ + f'Shaker, Small/Mid_ShakerDouble_Down_rr{r}.wav', 'a', r) for r in (1, 2)])
    shk_up = one([(S_ + f'Shaker, Small/Mid_ShakerDouble_Up_rr{r}.wav', 'a', r) for r in (1, 2)])
    shk = one([(S_ + f'Shaker, Large/LShaker_Hit_rr{r}_Mid.wav', 'a', r) for r in (1, 2)])
    tamb = one([(S_ + f'Tambourine 1/Tamb1_Hit_v{v}_rr1_Mid.wav', f'v{v}', 0) for v in (1, 2)])
    sleigh = one([(S_ + f'Sleigh Bells/Sleighbells_Hit_rr{r}_Mid.wav', 'a', r) for r in (1, 2)])
    tri = one([(S_ + f'Triangles/Triangle1_Hit_v{v}_rr{r}_Mid.wav', f'v{v}', r) for v in (1, 2) for r in (1, 2)])
    tri_m = one([(S_ + f'Triangles/Triangle1_HitM_v1_rr{r}_Mid.wav', 'a', r) for r in (2, 4)])
    clap = one([(S_ + f'Claps/Clap_rr{r}.wav', 'a', r) for r in range(1, 7)])
    cow = one([(S_ + f'Cowbells/Cowbell1_Hit_v{v}_rr1_Mid.wav', f'v{v}', 0) for v in (2, 3, 4)])
    cow_m = one([(S_ + f'Cowbells/Cowbell1_Muted_v{v}_rr1_Mid.wav', f'v{v}', 0) for v in (2, 3)])
    sm = lambda regs, ring: Sampler(regs, ring=ring, vel_curve=1.0)
    return Kit({'shk_dn': (sm(shk_dn, 0.4), 0), 'shk_up': (sm(shk_up, 0.4), 0), 'shk': (sm(shk, 0.5), 0),
                'tamb': (sm(tamb, 0.8), 0), 'sleigh': (sm(sleigh, 1.2), 0), 'tri': (sm(tri, 3.0), 0),
                'tri_m': (sm(tri_m, 0.4), 0), 'clap': (sm(clap, 0.5), 0), 'cowbell': (sm(cow, 1.0), 0),
                'cowbell_m': (sm(cow_m, 0.4), 0)})


# VSCO-2 CE full brass / woodwinds (CC0). Same convention as the strings: named one octave low -> transpose=12
# (pitchcheck.py: +12.0 on every instrument; the lowest notes read +24 only because the detector catches the
# 2nd harmonic of a weak fundamental). Upright Nr1 uses C4 = 60.
VS_ART = {'trumpet': ('Brass/Trumpet', {'sus': 'sus', 'stac': 'stac', 'vib': 'susvib', 'harmon': 'harmonM-sus',
                                         'straight': 'straightM-sus'}),
          'trombone': ('Brass/Tenor Trombone', {'sus': 'sus', 'stac': 'stac', 'vib': 'vib'}),
          'horn': ('Brass/F Horn', {'sus': 'sus', 'stac': 'stac', 'mute': 'mute'}),
          'tuba': ('Brass/Tuba', {'sus': 'sus', 'stac': 'stac'}),
          'flute': ('Woodwinds/Flute', {'sus': 'susNV', 'vib': 'susvib', 'exp': 'expvib', 'stac': 'stac'}),
          'clarinet': ('Woodwinds/Clarinet', {'sus': 'susLong', 'stac': 'stac'}),
          'oboe': ('Woodwinds/Oboe', {'sus': 'Sus', 'vib': 'Vib', 'stac': 'Stacc'}),
          'bassoon': ('Woodwinds/Bassoon', {'sus': 'sus', 'vib': 'vib', 'stac': 'stac'})}


def orch(name, art='sus', **kw):
    """Real orchestral wind / brass from VSCO-2 CE: orch('trumpet', 'harmon'), orch('flute', 'stac'), ...
    Sustained articulations loop and release; short ones ring out. 2-5 dynamic layers, rr on the shorts."""
    folder, arts = VS_ART[name]
    regs = note_regions(VS + folder + '/' + arts[art], NOTE_RX, transpose=12)
    if art in ('stac',):
        kw.setdefault('ring', 1.2)
        return Sampler(regs, kind='oneshot', vel_curve=kw.pop('vel_curve', 0.8), **kw)
    kw.setdefault('release', 0.22)
    kw.setdefault('attack', 0.02)
    return Sampler(regs, kind='sustain', vel_curve=kw.pop('vel_curve', 0.8), **kw)


def upright_nr1():
    """VSCO-2 CE Upright Nr1 piano: pp / mf / f x 2 rr. C4 = 60 (no transpose)."""
    regs = note_regions(VS + 'Keys/Upright Nr1', r'_(?P<note>[A-G]#?\d)_(?P<layer>pp|mf|f)_RR(?P<rr>\d)',
                        layer_order=['pp', 'mf', 'f'])
    return Sampler(regs, kind='oneshot', ring=7.0, vel_curve=0.8, damp=1.0)


# ---- SFZ libraries (sfz.py reads the mappings; all CC0, Karoryfer / Versilian) ----------------------------
import sfz as _sfz


def upright_bass():
    """Meatbass (Karoryfer, CC0): 1958 double bass, pizzicato, 4 velocity layers x 4 rr. Body-knock noises dropped."""
    zs = [z for z in _sfz.regions('meatbass/Programs/pizz_basic_map.sfz') if not os.path.basename(z.path).startswith('perc')]
    return _sfz.SfzSampler(zs, kind='oneshot', ring=2.8, damp=1.3, vel_curve=0.7)


def alto_sax():
    """Weresax (Karoryfer, CC0): alto sax, piano + forte layers (condenser mic), 2 rr. Loops for long notes."""
    zs = _sfz.regions('weresax/Programs/alto_map_piano_condenser.sfz') + _sfz.regions('weresax/Programs/alto_map_forte_condenser.sfz')
    return _sfz.SfzSampler(zs, kind='sustain', release=0.2, attack=0.015, vel_curve=0.7)


BR = 'big-rusty-drums/Programs'


def big_rusty_kit(style='sticks', oh=0.6):
    """Big Rusty Drums (Karoryfer, CC0): close mic + overheads layered (oh = overhead level).
    Articulations (pitch = name in the notes):
      kick | snare, rim (rimshot), side (side stick), snare_ghost (= snare at low velocity, use vel 20-40)
      hh_tight, hh, hh_loose, hh_q (1/4 open), hh_half, hh_open, hh_foot | ride, ride_bell, crash | tom_hi, tom_lo
    style='brushes': snare / hh / ride / crash / toms use the brush recordings, plus 'stir' (brush swirl)."""
    m = lambda d, n: f'{BR}/mappings/{d}/{n}.sfz'
    two = lambda d, a, b, ring=None: {'maps': [m(d, a), m(d, b)], 'gains': [1.0, oh], **({'ring': ring} if ring else {})}
    b = style == 'brushes'
    arts = {
        'kick': two('kick_24', 'k_kick', 'k_oh', 1.2),
        'snare': two('snare_14', 'sn_brush_top' if b else 'sn_center_top', 'sn_brush_oh' if b else 'sn_center_oh', 1.0),
        'rim': two('snare_14', 'sn_rims_top', 'sn_rims_oh', 1.0),
        'side': two('snare_14', 'sn_ss_top', 'sn_ss_oh', 0.6),
        'hh_tight': two('hihat_14', 'ht_tc_brush_cl' if b else 'ht_tc_cl', 'ht_tc_brush_oh' if b else 'ht_tc_oh', 0.5),
        'hh': two('hihat_14', 'ht_cl_brush_cl' if b else 'ht_cl_cl', 'ht_cl_brush_oh' if b else 'ht_cl_oh', 0.6),
        'hh_loose': two('hihat_14', 'ht_lc_brush_cl' if b else 'ht_lc_cl', 'ht_lc_brush_oh' if b else 'ht_lc_oh', 0.9),
        'hh_q': two('hihat_14', 'ht_qo_brush_cl' if b else 'ht_qo_cl', 'ht_qo_brush_oh' if b else 'ht_qo_oh', 1.4),
        'hh_half': two('hihat_14', 'ht_ho_brush_cl' if b else 'ht_ho_cl', 'ht_ho_brush_oh' if b else 'ht_ho_oh', 2.0),
        'hh_open': two('hihat_14', 'ht_open_brush_cl' if b else 'ht_open_cl', 'ht_open_brush_oh' if b else 'ht_open_oh', 3.0),
        'hh_foot': two('hihat_14', 'ht_chik_cl', 'ht_chik_oh', 0.5),
        'ride': two('ride_22', 'rd_brush_cl' if b else 'rd_cl', 'rd_brush_oh' if b else 'rd_oh', 3.5),
        'ride_bell': two('ride_22', 'rd_bl_cl', 'rd_bl_oh', 3.0),
        'crash': two('crash_17', 'cr_brush_cl' if b else 'cr_cl', 'cr_brush_oh' if b else 'cr_oh', 4.5),
        'tom_hi': two('tom_14', 'tom_14_brush_cl' if b else 'tom_14_cl', 'tom_14_brush_oh' if b else 'tom_14_oh', 1.5),
        'tom_lo': two('tom_18', 'tom_18_brush_cl' if b else 'tom_18_cl', 'tom_18_brush_oh' if b else 'tom_18_oh', 2.0),
    }
    if b:
        arts['stir'] = two('snare_14', 'sn_stir1_top', 'sn_stir1_oh', 2.0)
    arts['snare_ghost'] = arts['snare']
    return _sfz.sfz_kit(arts, base=BR, vel_curve=0.5,
                        choke=[('hh_tight', 'hh', 'hh_loose', 'hh_q', 'hh_half', 'hh_open', 'hh_foot')])


VD = 'virtuosity-drums/Programs'


def virtuosity_kit(oh=0.7, room=0.35):
    """Virtuosity Drums (Versilian + Karoryfer, CC0): a light, modern jazz-club kit, sticks only.
    Kick and snare use their own close mic + overheads + room; cymbals and toms overheads + room.
    The snare has 36 hits sorted by strength (one per velocity step) instead of round robins.
    Articulations: kick, snare, side (cross-stick), rim, snare_muted, buzz, flam | hh, hh_34, hh_half, hh_open,
    hh_foot, splash | ride, ride_bell, crash | tom_hi, tom_lo"""
    def at(art, close=None, ring=None):
        maps = ([f'{VD}/mappings/{close}/{art}_map.sfz'] if close else []) + \
               [f'{VD}/mappings/oh/{art}_map.sfz', f'{VD}/mappings/room/{art}_map.sfz']
        gains = ([1.0] if close else []) + [oh, room]
        return {'maps': maps, 'gains': gains, **({'ring': ring} if ring else {})}
    arts = {'kick': at('kick_snoff', 'kickmic', 1.2), 'snare': at('snare_center', 'snaremic', 1.0),
            'side': at('snare_crossstick', 'snaremic', 0.5), 'rim': at('snare_rimshot', 'snaremic', 1.0),
            'snare_muted': at('snare_muted', 'snaremic', 0.4), 'buzz': at('snare_buzz', 'snaremic', 1.0),
            'flam': at('snare_flam', 'snaremic', 1.0),
            'hh': at('hh_closed', None, 0.6), 'hh_34': at('hh_34', None, 1.0), 'hh_half': at('hh_half', None, 1.8),
            'hh_open': at('hh_open', None, 3.0), 'hh_foot': at('hh_pedal', None, 0.5), 'splash': at('hh_splash', None, 2.0),
            'ride': at('ride_ride', None, 3.5), 'ride_bell': at('ride_bell', None, 3.0), 'crash': at('crash_crash', None, 4.5),
            'tom_hi': at('htom_center', None, 1.5), 'tom_lo': at('ltom_center', None, 2.0)}
    return _sfz.sfz_kit(arts, base=VD, vel_curve=0.5, choke=[('hh', 'hh_34', 'hh_half', 'hh_open', 'hh_foot', 'splash')])


BB = 'black-and-blue-basses/Programs'


def electric_bass(ghost=False, release=0.1):
    """Black And Blue Basses, 'dark black' 5-string (Karoryfer, CC0): every semitone B0-E4 (concert pitch), 4 rr,
    4 dynamics p / mp / mf / f mapped to velocity 1-40 / 41-70 / 71-100 / 101-127.
    ghost=True: the muted ghost-note recordings (p / f) for funk 'dead' notes.
    release: level of the string-release noise at each note end (the library's 'Release' control; its recordings
    are as loud as the notes, so 0.1 = about 20 dB under the note). 0 turns it off."""
    if ghost:
        dyn = [('p', 1, 63), ('f', 64, 127)]
        maps = [(f'{BB}/maps/darkblack_ghost_{d}_map.sfz', lo, hi) for d, lo, hi in dyn]
    else:
        dyn = [('p', 1, 40), ('mp', 41, 70), ('mf', 71, 100), ('f', 101, 127)]
        maps = [(f'{BB}/maps/darkblack_reg_{d}_map.sfz', lo, hi) for d, lo, hi in dyn]
    def concert(z):
        # the maps follow bass notation (written an octave above sounding): pitchcheck heard every zone
        # exactly 12 semitones below its pitch_keycenter, so move the mapping down to concert pitch
        z.root -= 12
        z.lokey -= 12
        z.hikey -= 12
        return z
    rel = [concert(z) for z in _sfz.regions(f'{BB}/maps/darkblack_rel_map.sfz', base=BB)] if release and not ghost else None
    zs = []
    for path, lo, hi in maps:
        for z in _sfz.regions(path, base=BB):
            z.lovel, z.hivel = lo, hi
            zs.append(concert(z))
    return _sfz.SfzSampler(zs, kind='oneshot', ring=0.5 if ghost else 3.0, damp=1.15, vel_curve=0.6,
                           release=rel, release_gain=release)


def guitar(style='clean', body='green', release=0.14):
    """Black And Green Guitars (Karoryfer, CC0), hollow-body electrics: body 'green' (Gretsch-like) or 'black'.
    style 'clean': ordinary notes, 3 velocity layers x 4 rr, each note recorded on several strings (they rotate);
          'muted': staccato / palm-muted, 4 rr - the funk 'chicken scratch'.
    Feedback zones are left out. release: level of the finger-off noise at each clean note end (0.14 = about
    20 dB under the note; the library's own control is off by default). 0 turns it off."""
    prog = {('clean', 'green'): '04-green_twang', ('muted', 'green'): '05-green_staccato',
            ('clean', 'black'): '07-black_twang', ('muted', 'black'): '08-black_staccato'}[(style, body)]
    zs = [z for z in _sfz.regions(f'black-and-green-guitars/Programs/{prog}.sfz') if '/fb' not in z.path]
    if style == 'muted':
        return _sfz.SfzSampler(zs, kind='oneshot', ring=0.35, damp=1.0, vel_curve=0.7)
    rel = _sfz.release_zones(f'black-and-green-guitars/Programs/modules/maps_{body}/rel_tp.sfz',
                             base='black-and-green-guitars/Programs') if release else None
    return _sfz.SfzSampler(zs, kind='oneshot', ring=3.5, damp=1.2, vel_curve=0.7, release=rel, release_gain=release)


def nylon_guitar(ring=3.0):
    """FreePats Spanish classical guitar (CC0, 2008): nylon strings, one recording per semitone, one dynamic layer
    (velocity only scales the level). pitchcheck 2026-11-16: every key within +0.2 semitones (the detector calls the
    lowest few an octave high; the mapping is right). For folk / campfire / 'ukulele' parts voiced high."""
    return _sfz.sfz_sampler('spanish-classical-guitar/SpanishClassicalGuitar-20190618.sfz', kind='oneshot', ring=ring,
                            damp=1.2, vel_curve=0.9)


def guitar_fsbs():
    """FreePats FSBS clean electric guitar (CC0), bridge pickup: 2 velocities (soft / normal), one take per note."""
    return _sfz.sfz_sampler('fsbs-clean-guitar/EGuitarFSBS-clean bridge 20260807.sfz', kind='oneshot', ring=3.5,
                            damp=1.2, vel_curve=0.7)


def grand_piano():
    """Salamander Grand Piano V3 (Yamaha C5, Alexander Holm): 16 velocity layers, sampled every minor third.
    Public domain since 2022-03-04 (author's declaration, see libs/salamander-grand-v3/SOURCE.txt): no credit needed.
    Damped at note end like a key release; the string resonances the library plays at key-off are kept
    (release zones, rt_decay), pedal noises are left out."""
    zs = [z for z in _sfz.regions('salamander-grand-v3/SalamanderGrandPianoV3.sfz') if z.lokey >= 21]   # not the pedal noises (keys -1)
    rel = [z for z in _sfz.release_zones('salamander-grand-v3/SalamanderGrandPianoV3.sfz') if 'harm' in z.path]
    return _sfz.SfzSampler(zs, kind='oneshot', ring=8.0, damp=1.0, vel_curve=0.5, release=rel or None)


SW = 'swirly-drums/Programs'


def swirly_kit():
    """Swirly Drums (Karoryfer, CC0): a brush kit for ballads / cozy jazz (brushes only; marching kick).
    6-22 velocity layers, 4 random round robins. Articulations: kick | snare, edge, dig (brush dig),
    stir (swirl, hold it), flutter | hh_tight, hh, hh_loose, hh_half, hh_open, hh_foot | ride, crash | tom_hi, tom_lo"""
    m = lambda n: f'{SW}/mappings/{n}.sfz'
    arts = {'kick': {'maps': [m('kick')], 'ring': 1.2},
            'snare': {'maps': [m('snare_main_top'), m('snare_main_btm')], 'gains': [1.0, 0.45], 'ring': 1.0},
            'edge': {'maps': [m('snare_edge_top'), m('snare_edge_btm')], 'gains': [1.0, 0.45], 'ring': 1.0},
            'dig': {'maps': [m('snare_dig_top'), m('snare_dig_btm')], 'gains': [1.0, 0.45], 'ring': 1.2},
            'stir': {'maps': [m('snare_stir_on_notes')], 'ring': 4.0},
            'flutter': {'maps': [m('snare_flutter_on_notes')], 'ring': 2.0},
            'hh_tight': {'maps': [m('hat_tight')], 'ring': 0.5}, 'hh': {'maps': [m('hat_closed')], 'ring': 0.7},
            'hh_loose': {'maps': [m('hat_loose')], 'ring': 1.2}, 'hh_half': {'maps': [m('hat_half')], 'ring': 2.0},
            'hh_open': {'maps': [m('hat_open')], 'ring': 3.0}, 'hh_foot': {'maps': [m('hat_foot')], 'ring': 0.5},
            'ride': {'maps': [m('ride')], 'ring': 3.5}, 'crash': {'maps': [m('crash')], 'ring': 4.5},
            'tom_hi': {'maps': [m('tom_xmed')], 'ring': 1.5}, 'tom_lo': {'maps': [m('tom_floor')], 'ring': 2.0}}
    return _sfz.sfz_kit(arts, base=SW, vel_curve=0.5, choke=[('hh_tight', 'hh', 'hh_loose', 'hh_half', 'hh_open', 'hh_foot')])


def accordion(release=0.18):
    """FreePats Button Accordion HN (CC0, 2023): a Hohner accordion, one recording per note B3-G6 (17 notes, one
    dynamic layer: velocity only scales the level), held notes extended by the sampler. The SFZ's per-note tune=
    corrections are kept (the reeds are 7-38 cents flat as recorded). Added 2026-11-23 for Cat Tower's pirate chapter
    (the GM accordion through GMH sounded synthetic)."""
    return _sfz.sfz_sampler('freepats-button-accordion/PRESET Button Accordion HN tuned.sfz', kind='sustain',
                            release=release, attack=0.04, vel_curve=1.0)
