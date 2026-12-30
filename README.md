# Neo Geo Last Resort disassembly, MVS and NGCD versions
## Work in progress

_Disclaimer: No original SNK copyrighted material is included in this repository. The GNU General Public License v3.0 applies exclusively to the disassembly methods, tools, and original interpretations or reconstructions of the code logic provided for explanatory and educational purposes. It does not grant any rights over the original SNK intellectual property._

This is part of a disassembly series of games I've been grinding for years on AES, MVS or NGCD. I know them sufficiently to guide the disassembly. The entry point was the [disassembly of the Neo Geo sp-s2 MVS bios](https://github.com/Raphael-Boichot/Neo-Geo-sp-s2-bios-disassembly), which is generic enough to understand low level interactions of game with the various bioses of the system. All the games disassembled here have a special significance for me, the list is closed, there won't be any other game I will put effort on. The series comprises:
- [disassembly of NGH-005 Magician Lord](https://github.com/Raphael-Boichot/Neo-Geo-Magician-Lord-disassembly) (my beloved first AES game, punish me more!)
- [disassembly of NGH-010 Cyber Lip](https://github.com/Raphael-Boichot/Neo-Geo-Cyber-Lip-disassembly) (the first Neo Geo AES game I ever played)
- [disassembly of NGH-014 Mutation Nation](https://github.com/Raphael-Boichot/Neo-Geo-Mutation-Nation-disassembly) (my first NGCD game)
- [disassembly of NGH-024 Last Resort](https://github.com/Raphael-Boichot/Neo-Geo-Last-Resort-disassembly) (game that I consider as one on the best shmup of all times, grinded on MVS and NGCD)
- [disassembly of NGH-032 Robo Army](https://github.com/Raphael-Boichot/Neo-Geo-Robo-Army-disassembly) (my second AES game, grinded on AES and arcade)
- [disassembly of NGH-037 Crossed Swords](https://github.com/Raphael-Boichot/Neo-Geo-Crossed-Swords-disassembly) (grinded on NGCD and MVS late after SNK's fall)
- [disassembly of NGH-039 King of the Monsters 2](https://github.com/Raphael-Boichot/Neo-Geo-King-of-the-Monsters-2-disassembly) (my guilty pleasure grinded in arcade with sister)
- [disassembly of NGH-040 Sengoku 2](https://github.com/Raphael-Boichot/Neo-Geo-Sengoku-2-disassembly) (my prefered game of the series, grinded on all existing supports)
- [disassembly of NGH-089 Pulstar](https://github.com/Raphael-Boichot/Neo-Geo-Pulstar-disassembly) (my second NGCG game, finished in hard mode)

That's it. As you can see, most are early releases prior to the VS fighting mania and some may have not aged very well from a 2026 gameplay point of view. But I still consider these games as very representative of the golden era of video games / 2D pixel art.

## Concerning Last Resort specifically
I've never owned this game but it always fascinated me. It was always expensive and impossible to find whatever the support, even at the time it was on market. On the other hand, I've grinded it on different supports: MVS ([161-in-1 bootleg](https://github.com/Raphael-Boichot/Teardown-of-Neo-Geo-MVS-repros-and-converts)), genuine arcade, and NGCD ([original NeoCD SD Loader](https://www.furrtek.org/sdloader/)). Staring at the bootscreen animation in attract mode is still an activity I consider as valuable in 2026. I'm very bad at this game. As far as I remind, I never passed level 2 without cheating. I like playing it with the Unibios invicibility cheat. I know, I don't deserve your mercy.

## What is in this repository
Last Resort is a horizontal shooter by SNK for the Neo Geo (NGH-024). This repository turns the ROMs of its cartridge, the same for MVS and AES, back into commented source code that rebuilds every ROM byte for byte: the 68000 program, the Z80 sound program, the letters, the sprites and the samples. The Neo Geo CD version has not been started.

No ROM, image or sample of the game is included. You need your own dump of the cartridge (MAME set `lresort`).

| Folder | Content |
|---|---|
| `src/` | the 68000 program, one file for each subject |
| `m1/` | the Z80 sound program and its tables |
| `symbols/` | names of routines, memory and hardware, layout of the data |
| `docs/` | what was found, one page for each subject |
| `tools/` | the programs that write the source, rebuild the ROMs and check them |

## How to rebuild
You need Python 3 with numpy and Pillow, the GNU assembler for the 68000 (package `binutils-m68k-linux-gnu`) and `z80asm`. Put the ROMs of the cartridge in `roms/mvs/`, with the names written in [docs/intake.md](docs/intake.md), then:

- `make roms-check` compares your ROMs with the expected ones;
- `make source check` writes the source of the program, assembles it and compares the result with the original;
- `make m1-source m1-check gfx-source gfx-check samples-source samples-check` does the same for the sound program, the graphics and the samples.

[HOW_TO_DISASSEMBLE.md](HOW_TO_DISASSEMBLE.md) explains the method and [SKILL.md](SKILL.md) gives its rules.

## What is hidden in the game
The cartridge keeps a sound test for developers, four removed lines of the option screen, an almost empty stage without an entry, two tunes that never play, and pictures that nothing draws. All of it is on one page with its pictures: [docs/undocumented.md](docs/undocumented.md).

## The other pages
- Genuine features: [menus, options and controls](docs/menus.md), [button codes](docs/codes.md) (none found)
- Hidden features: [debug switches and development code](docs/debug_switches.md)
- Names of stages, enemies, items and weapons: [docs/game_terms.md](docs/game_terms.md)
- Sound: [effects and samples](docs/sound.md), [format of the music](docs/music.md), [table of the tunes](docs/music_table.md)
- [Graphics](docs/graphics.md)
- [Elements of gameplay and trivia](docs/gameplay_and_trivia.md)

## What is not done
- About 270 of the 7,515 labels have a real name: main routines, tables, and the enemies that the manual names. The others are automatic.
- A tenth of the program was never seen running in MAME.
- The Neo Geo CD version.

The state of each part, with its proof, is in [ROADMAP.md](ROADMAP.md).
