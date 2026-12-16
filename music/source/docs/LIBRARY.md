# Sample libraries

The engine plays real instrument recordings. They are **not** in this repo (about 10 GB). Download them from the original sources into `music/source/libs/<folder>` (or point `MUSIC_STUDIO_LIBS` at your own folder). Folder names must match the table, because `instruments.py` uses them.

| Folder | What | License | Source |
|---|---|---|---|
| `VSCO-2-CE/` | Strings, harp, glockenspiel, brass, woodwinds, upright piano | CC0 | https://github.com/sgossner/VSCO-2-CE |
| `VCSL/` | Percussion, mallets (vibraphone, marimba, xylophone), saxes, Yamaha upright, hand drums | CC0 | https://github.com/sgossner/VCSL |
| `VCSL-flat/` | A flattened subset of VCSL (gongs, cymbals, bells, zither...) | CC0 | https://github.com/sgossner/VCSL |
| `big-rusty-drums/` | Drum kit: sticks, brushes, mallets | CC0 | https://github.com/sfzinstruments/karoryfer.big-rusty-drums |
| `virtuosity-drums/` | Jazz club kit, 6 mics | CC0 | https://github.com/sfzinstruments/virtuosity_drums |
| `swirly-drums/` | Brush kit | CC0 | https://github.com/sfzinstruments (Karoryfer Swirly Drums) |
| `meatbass/` | 1958 upright bass, pizz + arco | CC0 | https://github.com/sfzinstruments/karoryfer.meatbass |
| `black-and-blue-basses/` | 5-string electric bass | CC0 | https://github.com/sfzinstruments/karoryfer.black-and-blue-basses |
| `black-and-green-guitars/` | Two hollow-body electric guitars, incl. muted | CC0 | https://github.com/sfzinstruments/karoryfer.black-and-green-guitars |
| `shinyguitar/` | Steel-string archtop, acoustic part | CC0 | https://github.com/sfzinstruments/karoryfer.shinyguitar |
| `weresax/` | Alto sax | CC0 | https://github.com/sfzinstruments/karoryfer.weresax |
| `fsbs-clean-guitar/` | Clean electric guitar | CC0 | https://github.com/freepats/electric-guitar-FSBS-clean |
| `spanish-classical-guitar/` | Nylon guitar | CC0 | https://freepats.zenvoid.org/Guitar/acoustic-guitar.html |
| `freepats-button-accordion/` | Button accordion | CC0 | https://freepats.zenvoid.org/Organ/accordion.html |
| `freepats-world-percussion/` | Castanets, claves | CC0 | FreePats |
| `erhu-aliexpress/` | Erhu | CC0 | https://archive.org/details/sangeet-bank-v21-cc0 |
| `salamander-grand-v3/` | Yamaha C5 grand | Public domain (author's 2022 release) | https://archive.org/details/SalamanderGrandPianoV3 |
| `GeneralUser-GS.sf2` | General MIDI soundfont | Free for any music, incl. commercial (see its license) | https://schristiancollins.com/generaluser.php |
| `voxengo-imreverbs/` | Reverb impulse responses (convolution only) | Voxengo license: free use, no redistribution | https://www.voxengo.com/impulses/ |
| `GregSullivan-EPianos/` | Electric pianos | CC BY 3.0, credit needed (not used by these 32 songs) | https://github.com/sfzinstruments/GregSullivan.E-Pianos |

Notes:
- Some folders were trimmed to the instruments we use, and VCSL-flat has flattened folder names. If a preset can't find a file, check the path in `instruments.py`.
- Run `python3 pitchcheck.py` on any new library: several libraries name files an octave off.
- Reproducing a render bit-for-bit needs the same library versions; the released mp3s in `music/tracks/` are the reference.
