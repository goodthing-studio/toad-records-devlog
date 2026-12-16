# Toad Records: 32 songs written as code

Every song in [Toad Records](https://apps.apple.com/app/id6842570123), a rhythm runner for iPhone and iPad, was written note by note in Python by an AI coding agent (Claude Code), with me directing, listening and asking for changes. The code is rendered with real instrument recordings (all CC0 / public domain), so it sounds like a band, not like MIDI.

- `tracks/`: the 32 songs as mp3 (CC BY 4.0), each with a beat map (`*.beats.json`: BPM and the time of every beat). See `TRACKLIST.md`.
- `source/`: the engine and the song files. Each song is one `.py` file.

## Why write songs as code

- **The beat map comes for free.** The song knows exactly where every beat is, so the game's charts come straight from it. No beat detection, no drift.
- **Every change is a text diff.** "Make the chorus brighter", "drop the brass", "add a break at bar 40" are edits an agent can make and you can review.
- **One style per song.** Motown, funk, ska, calypso, cha-cha, polka, tango, surf rock, a Chinese temple fair, bhangra, gospel... each with its own recipe in `source/docs/styles.md`.

The honest part: it sounds good, it does not sound professional. Getting there took many rounds of "this is harsh", "too electronic", "too muddy", "the drums don't swing".

## Render a song yourself

```bash
cd music/source
pip3 install numpy scipy        # plus ffmpeg on your PATH
# download the sample libraries listed in docs/LIBRARY.md into libs/
python3 render.py monster_band/city2_s
```

Output goes to `out/monster_band/` (mp3, wav and the beat map). `monster_band` is the game's working title.

Song ids: `city` = Toy Town, `forest` = Candy Forest, `sea` = Bubble Reef, `night` = Sleepy Peaks, `castle` = Silent Castle; `_s` files are the versions in the game (the 5th song of each world is the boss duet). Files starting with `_` are shared world kits and helpers.

## Credits

Code and songs: Good Thing Studio. Instrument recordings: Versilian Studios (VSCO-2 CE, VCSL), Karoryfer Samples, FreePats, Alexander Holm (Salamander Grand), S. Christian Collins (GeneralUser GS), Voxengo impulse responses. The docs in `source/docs/` are in Chinese (English translation welcome).
