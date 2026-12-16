# Toad Records devlog: making a rhythm game with AI agents

[Toad Records](https://apps.apple.com/app/id6842570123) is a small rhythm runner for iPhone and iPad: tap left to jump, tap right to punch, and every obstacle sits on the beat. I made it solo in about two months with AI coding agents. It was not one click: 450+ commits, 15 test builds and tens of thousands of agent tool calls.

This repo shares the parts other people can use.

| Folder | What you get |
|---|---|
| [`music/`](music/) | 32 original songs (CC BY 4.0) + the engine that writes songs as Python code |
| [`skills/write-song/`](skills/write-song/) | A Claude Code skill that teaches an agent to write and check songs with that engine |
| [unity-devkit](https://github.com/goodthing-studio/unity-devkit) (separate repo) | `ud`: let an agent drive a Unity game from the command line (fake clock, timestamped input, screenshots, state) |

More is coming (rhythm-game feel checklist, agent review workflow, AI art cleanliness check, project board skill).

Code and text: MIT. Music: CC BY 4.0.
