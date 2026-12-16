---
name: write-song
description: Write original game music as code (notes + real instrument samples) with the music engine in music/source. Use when asked to compose, write or arrange a song, BGM, level music or a jingle, change the style of a song (cute, spooky, funk, Latin...), or make the music less harsh / more human; also when adding instrument sample libraries. Not for sound effects.
---

# Writing a song as code

The engine lives in `music/source/` of this repo (set `MUSIC_STUDIO_LIBS` if the sample libraries are elsewhere).

1. Read `docs/songwriting.md` (workflow, notation, instruments, human feel, mix targets, checklist, pitfalls) and the matching recipe in `docs/styles.md`. Check which instruments exist in `docs/LIBRARY.md`.
2. If the game has no folder yet, create `songs/<game>/` with `__init__.py` and `project.json` (`out` = where renders go, `target_lufs` = loudness of the game's existing songs, `reference` = folders to compare against). Measure the existing songs' loudness first.
3. Write the song as `songs/<game>/<song>.py` defining `S` (`engine.Song`). Start the file with a form table (bars, level 0/1/2, which instruments).
4. Render: `python3 render.py <game>/<song>`. This writes `<id>.mp3` and an exact beat map `<id>.json`. The game should use that beat map, not beat detection.
5. Check before anyone listens: `python3 check.py <mp3>`, `python3 compare.py <mp3> <reference folder>`, `python3 clicks.py .cache/stems/<id>`. Report the numbers, but a human ear decides; never call a song good from numbers alone.
6. New lessons go into `docs/songwriting.md`, new style recipes into `docs/styles.md`. If you change the engine, re-render every song.

Rules:
- Prefer CC0 / public-domain instruments. Use a CC-BY library only when nothing CC0 does the job; render.py then writes `<id>.credits.txt`, and that line must go into the game's credits.
- Sample libraries: CC0 / CC-BY / explicitly commercial-OK only. Register every library in `docs/LIBRARY.md`.
- Never use melodies from copyrighted songs.
