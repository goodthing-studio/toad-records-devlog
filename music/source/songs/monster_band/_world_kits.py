"""Shared CC0 percussion & world-instrument kit builders for Monster Band's 30-song styles."""
import glob
import os
import re
from engine import LIBS, Kit, Region, Sampler, note_regions, one_shots
import instruments as I

VP = 'virtuosity-drums/Samples/perc/mid/'
VF = 'VCSL-flat/'


def _grab(rel_folder, pat='*.wav', layer_rx=None, order=None):
    fs = sorted(glob.glob(os.path.join(LIBS, rel_folder, pat)))
    out = []
    for i, f in enumerate(fs):
        lay = 'a'
        if layer_rx:
            m = re.search(layer_rx, os.path.basename(f))
            lay = m[1] if m else 'a'
        out.append((os.path.relpath(f, LIBS), lay, i))
    if not out:
        raise FileNotFoundError(os.path.join(rel_folder, pat))
    return one_shots(out, order)


def _sm(rel_folder, pat='*.wav', ring=0.8, vc=0.9, layer_rx=None, order=None):
    return Sampler(_grab(rel_folder, pat, layer_rx, order), ring=ring, vel_curve=vc)


def hand_perc():
    """Virtuosity Drums hand percussion + VCSL base perc + FreePats castanets/claves + sleighbells + whistle."""
    base = I.vcsl_perc()
    arts = dict(base.arts)
    arts.update({
        'conga': (_sm(VP + 'conga', 'Conga_22_HitN_*.wav', 1.2, 0.9, r'HitN_(\d+)_', ['1', '51', '101']), 0),
        'slap': (_sm(VP + 'conga', 'Conga_17_HitHM1_*.wav', 0.6, 0.9, r'HitHM1_(\d+)_', ['1', '71']), 0),
        'tumba': (_sm(VP + 'tumba', 'Tumba_24_*.wav', 1.4, 0.9, r'HitN_(\d+)_', ['1', '41', '71', '101']), 0),
        'bongo_hi': (_sm(VP + 'bongoh', '*.wav', 0.6, 0.9, r'_v(\d)_'), 0),
        'bongo_lo': (_sm(VP + 'bongol', '*.wav', 0.7, 0.9, r'_v(\d)_'), 0),
        'guiro': (_sm(VP + 'guiro', 'Guiro_Med*.wav', 0.7, 0.9), 0),
        'guiro_s': (_sm(VP + 'guiro', 'Guiro_Fast*.wav', 0.4, 0.9), 0),
        'clave': (_sm(VP + 'claves', '*.wav', 0.5, 0.9, r'_v(\d)_'), 0),
        'cowbell': (_sm(VP + 'cowbell', '*.wav', 0.9, 0.9, r'_v(\d)_'), 0),
        'shk_d': (_sm(VP + 'shaker', '*Shake1D*.wav', 0.4, 0.9), 0),
        'shk_u': (_sm(VP + 'shaker', '*Shake1U*.wav', 0.4, 0.9), 0),
        'cabasa': (_sm(VP + 'cabasa', '*.wav', 0.5, 0.9, r'_v(\d)_'), 0),
        'belltree': (_sm(VP + 'belltree', '*.wav', 2.5, 0.9), 0),
        'agogo_hi': (_sm(VP + 'agogo', 'Agogo_High*.wav', 1.0, 0.9, r'_v(\d)_'), 0),
        'agogo_lo': (_sm(VP + 'agogo', 'Agogo_Low*.wav', 1.0, 0.9, r'_v(\d)_'), 0),
        'vibraslap': (_sm(VP + 'vibraslap', '*.wav', 1.5, 0.9), 0),
        'sleigh': (_sm(VP + 'sleighbells', '*.wav', 0.9, 0.9), 0),
        'whistle': (_sm(VP + 'whistle', '*.wav', 0.8, 0.9), 0),
        'castanet': (_sm('freepats-world-percussion/samples/Castanets', '*.flac', 0.4, 1.0), 0),
        'fclave': (_sm('freepats-world-percussion/samples/Claves', '*.flac', 0.4, 1.0), 0),
        'wood_hi': (_sm(VF + 'Woodblock', 'wood_click*.wav', 0.35, 1.1), 5),
        'wood_lo': (_sm(VF + 'Woodblock', 'wood_click*.wav', 0.35, 1.1), -3),
        'slapstick': (_sm(VF + 'Slapstick', 'slapstick_rr*.wav', 0.4, 1.0), 0),
        'slap_soft': (_sm(VF + 'Slapstick', 'slapstick_quiet_rr*.wav', 0.35, 1.0), 0),
        'ratchet': (_sm(VF + 'Ratchet', 'Ratchet*_Slow*.wav', 1.1, 1.0), 0),
        'ratchet_f': (_sm(VF + 'Ratchet', 'Ratchet*_Fast*.wav', 0.8, 1.0), 0),
        'flex': (_sm(VF + 'Flexatone', 'flexatone[12].wav', 1.2, 1.0), 0),
        'nepbell': (_sm(VF + 'Hand_Bells_Nepalese', 'HB_*.wav', 1.5, 0.9), 0),
        'crash': (_sm(VF + 'Clash_Cymbals_1', 'cymbal_crash1_mp*.wav', 2.4, 0.9), 0),
        'crash_s': (_sm(VF + 'Clash_Cymbals_1', 'cymbal_crash1_short*.wav', 1.0, 0.9), 0),
        'gong': (_sm(VF + 'Gong_1', 'gong_mf.flac', 4.5, 0.9), 0),
        'gong_p': (_sm(VF + 'Gong_1', 'gong_p.flac', 3.5, 0.9), 0),
    })
    return Kit(arts)


def frame_drum():
    """Bodhran / Frame Drum kit for Celtic & folk styles."""
    return Kit({
        'lo': (_sm(VF + 'Frame_Drum', 'HDrumL_Hit_v*.wav', 0.9, 0.9), 0),
        'lo_m': (_sm(VF + 'Frame_Drum', 'HDrumL_HitMuted_v*.wav', 0.4, 0.9), 0),
        'hi': (_sm(VF + 'Frame_Drum', 'HDrumS_Hit_v*.wav', 0.7, 0.9), 0),
        'hi_m': (_sm(VF + 'Frame_Drum', 'HDrumS_HitMuted_v*.wav', 0.35, 0.9), 0),
    })


def darbuka():
    """Darbuka kit (VCSL) for Bhangra / world grooves."""
    db_rel = 'VCSL/Membranophones/Struck Membranophones/Darbuka'
    return Kit({
        'doom': (_sm(db_rel, 'Darbuka_1_hit_*.wav', 0.9, 0.9, r'_(vl\d)_'), 0),
        'tak': (_sm(db_rel, 'Darbuka_2_hit_*.wav', 0.45, 0.9, r'_(vl\d)_'), 0),
        'pa': (_sm(db_rel, 'Darbuka_3_hit_*.wav', 0.4, 0.9, r'_(vl\d)_'), 0),
        'rim': (_sm(db_rel, 'Darbuka_4_hit_*.wav', 0.35, 0.9, r'_(vl\d)_'), 0),
    })


def ocarina():
    """VCSL Ocarina sustain sampler for fairy-tale wind accents."""
    regs = note_regions(VF + 'Ocarina_Typical/Sustains/Sus', r'StdOcarina_Sus_(?P<note>[A-G]#?\d)\.wav')
    return Sampler(regs, kind='oneshot', ring=0.6, attack=0.015, vel_curve=0.8)


def tubular_bells():
    """VCSL Tubular Bells 1 for clock / gospel chimes."""
    regs = note_regions(VF + 'Tubular_Bells_1', r'chimes_(?P<note>[A-G]#?\d)_(?P<lay>p+|f+)_rr\d')
    return Sampler(regs, kind='oneshot', ring=4.5, damp=1.1, vel_curve=0.8)
