"""Libraries that need a credit line in the game, and the line to use.

Rule (user, 2026-11-07): prefer CC0 / public domain (no credit needed). Use a CC-BY library only when nothing
CC0 does the job, list it here, and render.py writes <id>.credits.txt next to any song that used it.
Keys are folder names under libs/.
"""
ATTRIBUTION = {
    'GregSullivan-EPianos': 'Electric pianos (Wurlitzer EP200, Yamaha CP80, Hohner Pianet T) sampled by Greg Sullivan '
                            '(sullivang.net), CC BY 3.0 https://creativecommons.org/licenses/by/3.0/ '
                            '- SFZ mapping by kinwie / sfzinstruments',
}

# GM soundfont: GeneralUser GS allows any use in music, no credit required (libs/GeneralUser-GS-LICENSE.txt).
# Salamander Grand Piano V3: archive.org lists CC BY 3.0, but the author put all his sampled instruments in the
# public domain on 2022-03-04 (https://rytmenpinne.wordpress.com/2022/03/04/good-news-everyone/): no credit needed.


def needed(paths, libs_root):
    """Credit lines needed for a set of absolute sample paths."""
    import os
    out = []
    for lib, line in ATTRIBUTION.items():
        root = os.path.join(libs_root, lib) + os.sep
        if any(p.startswith(root) for p in paths):
            out.append(line)
    return out
