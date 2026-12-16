"""Render songs.  usage: python3 render.py <project>/<song> [more...] [--out <folder>]      e.g.  monster_band/parade_soft

A song is songs/<project>/<song>.py and defines S (an engine.Song). Optional in the module:
  IR      a reverb impulse (engine.hall_ir(...)) instead of the default hall
  RENDER  dict of extra engine.render() arguments for this song, e.g. {'shelf': (8000, 2.5)}
  OUT     output folder for this song only (overrides project.json "out")

songs/<project>/project.json (optional) sets defaults for the whole project:
  {"out": "<game folder> folder>",   where the mp3 + json land (default out/<project>/)
   "target_lufs": -16.5,                         loudness of the game's other songs
   "reference": ["<game folder> songs folder>"],   what compare.py measures against
   "stems": "flac",                              stems as 16-bit FLAC instead of 32-bit float WAV (5-10x smaller)
   "wav": true}                                  also write <id>.wav, the lossless master (for engines that compress themselves)

Writes <out>/<id>.mp3 + <id>.json (exact beat grid) and stems to .cache/stems/<id>/.
If the song used a library listed in credits.py (CC-BY), also <id>.credits.txt with the lines the game must show.
"""
import importlib
import json
import os
import sys
import warnings

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E  # noqa: E402
import credits  # noqa: E402

if len(sys.argv) < 2:
    sys.exit(__doc__)
ARGS = sys.argv[1:]
OUT_OVERRIDE = None
if '--out' in ARGS:          # render somewhere else (a staging folder to listen to before the game gets the files)
    i = ARGS.index('--out')
    OUT_OVERRIDE = os.path.expanduser(ARGS[i + 1])
    ARGS = ARGS[:i] + ARGS[i + 2:]
GUIDE_OVERRIDE = None
if '--guide-db' in ARGS:     # 2026-11-30: override project.json player_guide.db for this run: -10 = scheme B (quiet guide), -200 = scheme A (the player's drums removed from the song)
    i = ARGS.index('--guide-db')
    GUIDE_OVERRIDE = float(ARGS[i + 1])
    ARGS = ARGS[:i] + ARGS[i + 2:]
for arg in ARGS:
    parts = arg.replace('.py', '').replace('songs/', '').strip('/').split('/')
    if len(parts) != 2:
        sys.exit(f'{arg}: expected <project>/<song>')
    proj, name = parts
    cfg_path = os.path.join(HERE, 'songs', proj, 'project.json')
    cfg = json.load(open(cfg_path)) if os.path.exists(cfg_path) else {}
    mod = importlib.import_module(f'songs.{proj}.{name}')
    o = getattr(mod, 'OUT', None)
    o = o if isinstance(o, str) else None          # a song may have its own OUT (e.g. a list of notes): not a folder
    out = OUT_OVERRIDE or os.path.expanduser(o or cfg.get('out', os.path.join(HERE, 'out', proj)))
    S = mod.S
    E.USED.clear()
    pg = cfg.get('player_guide')              # 2026-11-30 scheme B: the player's drums sit pg["db"] dB down in <id>.mp3 (see _hand.mark_player)
    if pg and GUIDE_OVERRIDE is not None: pg = dict(pg, db=GUIDE_OVERRIDE)
    if pg and S.id.endswith(pg.get('suffix', '-s')) and hasattr(mod, 'PLAYER') and getattr(mod, 'GUIDE', True):
        sys.path.insert(0, os.path.expanduser(pg['tools']))
        import make_written as MW
        from songs.monster_band._hand import mark_player
        print(f"{S.id}: player guide {pg['db']} dB, {mark_player(S, MW.player_marks(mod), pg['db'])} drum hits tagged")
    kw = {'target_lufs': cfg.get('target_lufs', -14.0), 'stems_fmt': cfg.get('stems', 'wav')}
    kw.update(getattr(mod, 'RENDER', {}))
    r = E.render(S, os.path.normpath(out), stems_dir=os.path.join(E.CACHE, 'stems', S.id),
                 verb_ir=getattr(mod, 'IR', None), **kw)
    if cfg.get('wav'):
        # the lossless master next to the mp3 (16-bit, dithered): a game engine that compresses audio itself (Unity ->
        # Vorbis) should start from this, not from the mp3 - a second lossy pass, and Unity's mp3 decode plays 51 ms late
        import subprocess
        for suf in ('', '.full'):             # .full = the version with the player's drums at full level (only when player_guide is on)
            src = os.path.join(E.CACHE, S.id + suf + '.wav')
            if suf and not (pg and os.path.exists(src) and r.get('full_mp3')): continue
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-c:a', 'pcm_s16le',
                            '-dither_method', 'triangular', os.path.join(os.path.normpath(out), S.id + suf + '.wav')], check=True)
    g = S.grid()
    cred = os.path.join(os.path.normpath(out), S.id + '.credits.txt')
    lines = credits.needed(E.USED, E.LIBS)
    if lines:
        open(cred, 'w').write('\n'.join(lines) + '\n')
        print(f'!! {S.id} uses libraries that need a credit line in the game -> {cred}')
        for ln in lines:
            print('   ' + ln)
    elif os.path.exists(cred):
        os.remove(cred)
    print(json.dumps({k: v for k, v in r.items() if k != 'stem_ref_db'}), '| bars', S.nbars, 'bpm', S.bpm,
          'meter', S.meter, '| sections', [(s['barIndex'], s['level']) for s in g['sections']])
