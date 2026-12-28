# Roadmap

Levels: see [SKILL.md](SKILL.md). `done` only when the test holds in full.

| ROM | L0 | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|---|
| P (68000) | done | done: every data block after the header is typed (773 rows), except 50 bytes listed below; `make relocate` plays like the original | done: 23,948 instructions, no unresolved jump, 90.9 % seen in 27 MAME runs (20 forced), none outside the trace | partial: 267 of 7,515 labels named (main routines and tables; typing the data gave 4,656 more labels) | partial: 96 RAM addresses named | | |
| M1 (Z80) | done | done: tunes walked to their end, format in docs/music.md | done: 5,225 instructions, 83 not referenced | partial: 98 of 527 labels named (every command, the tables, the music commands) | not started | | |
| S1, C (graphics) | done: C1 to C4 and S1 rebuilt | done for the sprites: pictures, maps and animated tiles counted, 1,184 tiles nobody draws, shown on two sheets (docs/graphics.md) | | | | | |
| V (samples) | done: V1 and V2 rebuilt | done: 192 samples in m1/samples.csv, 1 without a record | | | | | |
| Neo Geo CD | waits for the owner's go | | | | | | |

## Left on purpose

Closed subjects and what remains in each, one line each (stop rule of SKILL.md).

- Steps 1 to 5 of the kit are done, kit version 9 is in place and the features are sorted by the owner's hidden rule (2026-12-27). Step 6: the coordinator
  compares the games from `last-resort-step6.zip`; kit version 5 brings the shared names it found. Step 7, first part (2026-12-27): hidden features, main loop, game
  states, pads, player, unit, items and the most-called routines are named. The rest waits for the owner's order; small labels stay automatic.
- Trace: 2,169 instructions never ran. 59 are new since kit version 4 and were not watched yet: the security code `$358`-`$3D0`, which the game never runs, and the object `$57C6`. 45 of their entries have no caller (library routines, the tools of docs/debug_switches.md,
  `$C840` and `$C95C` of the unused stage, objects such as `Lamella_UnusedGroup`). The rest are rare branches. The empty routines (`rts`) at
  `$CE2E`-`$CE5A`, `$A93C`, `$D85A` have no reference and stay as data.
- Until step 5, 15 number tables were read as code by the speculative pass (about 180 instructions): now `data` hints. The first count, 24,063, was too high.
- The coverage runs `card` and `forced_aes_card` save on their card image: delete `build/cover_card*.neo` before running them again, or the first save is not seen.
- Hidden features: the Select button of the pause was read and is in the manual, but was not seen in MAME.
- Names: 234 routines and 33 tables, 95 RAM addresses with a use in the source, in the style of kit version 6. Items, weapons, stages and bosses follow
  the GameFAQs guide (docs/game_terms.md). The Japanese AES manual names five enemies and the first boss, and these names are in the source. The other bosses keep the number of their stage and the other enemies are not named. The five boss fights end by themselves after 7200 frames (`wBossTimer`).
- The LEVEL choice of the option screen has no effect, though the manual says that it sets the difficulty (docs/menus.md): read in the code and tried in MAME.
- Data (step 8, 2026-12-27): 398,922 bytes described in `symbols/data_layout.csv`, blank tiles included; the record kinds of this game (pictures, texts, lists that
  end with $FFFFFFFF) are in `tools/layout_game.py`. Pointers are `p` cells of the layout, so `symbols/pointers.csv` stays empty. Immediates follow `pointer_fields` of
  game.json; the exceptions are the `number` and `address` hints.
- Data left raw, 50 bytes: `$522A`-`$5233` (two instructions after a jump, never reached), `$BE90` (a filling `nop`), the empty routines `$CE2E`-`$CE33`, `$CE3E`-`$CE5B`, `$D85A`.
- Typed by its shape, no reader found (tag ?): `$28C0`, `$6BBA`, `$147E0`, `$1D2C8`, `$2A274`, `$376CA`, `$4D040`. The texts in the header are still written by the automatic pass.
- Relocation: `make relocate` moves the 24 modules after the header by 16 bytes or more. That program and the original were compared in MAME, one picture every 100 or 300 frames:
  attract mode with its demos, one bot game, and 17 of the runs of game.json (five stages, second loop, AES mode, memory card). 1,429 pictures, no different pixel. No sound was compared, and the
  hidden sound test and the demo recorder were not run in the moved program. Only 410 bytes are free at the end of the ROM: a module after `$4B000` can grow by that much in all.
- Sound (step 9, 2026-12-28): every request of the 68000 is in docs/sound_commands.csv, 189 of 218 seen in 26 MAME runs. The sounds were not listened to; what a code is for comes from the code that asks for it.
  76 effects of enemies and bosses are only described by the address that asks for them and the stage where they were heard.
- Step 9 with kit version 8 needed no change of a kit file; its notes are in version 9 (2026-12-28), which was installed with no change to the results. `VoiceSequenceTable` had to be named in `m1/names.csv`, or `sample_table.py` read the table of ADPCM-B records two records too far and put 60 samples inside a false one.
  Command $02 plays the jingle of the NEO GEO logo (tune $5F), sent by the system ROM (`$C1802E`). Same driver in Robo Army and Mutation Nation.
- `make doubtful` (2026-12-28): the 30 immediates it asks to read are all addresses; the reason of each is in tools/hints.txt.
- Unused graphics (step 10, 2026-12-28): two sheets in docs/pictures. How the curved arms `29D6-2A0A` fit together was not found, and no palette of the sheets is certain.
- `tools/mame_tiles.lua` was changed in step 10: it threw away the tiles of the scrolling layers, because this game leaves `$F0` in the high bits of the tile number. Those MAME runs were done again.
- The relocated program was rebuilt with kit versions 8 and 9 but not played again in MAME.
