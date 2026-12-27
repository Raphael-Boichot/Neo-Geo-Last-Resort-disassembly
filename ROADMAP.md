# Roadmap

Levels: see [SKILL.md](SKILL.md). `done` only when the test holds in full.

| ROM | L0 | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|---|
| P (68000) | done | partial: data not typed | done: 23,948 instructions, no unresolved jump, 90.9 % seen in 27 MAME runs (20 forced), none outside the trace | partial: 224 of 2,859 labels named (main routines) | partial: 96 RAM addresses named | | |
| M1 (Z80) | not started: driver "Ver 2.0a by MAKOTO", which the kit does not read yet | | | | | | |
| S1, C (graphics) | not started | | | | | | |
| V (samples) | not started | | | | | | |
| Neo Geo CD | waits for the owner's go | | | | | | |

## Left on purpose

Closed subjects and what remains in each, one line each (stop rule of SKILL.md).

- Steps 1 to 5 of the kit are done, kit version 5 is in place and the features are sorted by the owner's hidden rule (2026-12-27). Step 6: the coordinator
  compares the games from `last-resort-step6.zip`; kit version 5 brings the shared names it found. Step 7, first part (2026-12-27): hidden features, main loop, game
  states, pads, player, unit, items and the most-called routines are named. The rest waits for the owner's order; small labels stay automatic.
- Trace: 2,169 instructions never ran. 59 are new since kit version 4 and were not watched yet: the security code `$358`-`$3D0`, which the game never runs, and the object `$57C6`. 45 of their entries have no caller (library routines, the tools of docs/debug_switches.md,
  `$C840` and `$C95C` of the unused stage, objects such as `$4C64`). The rest are rare branches. The empty routines (`rts`) at
  `$CE2E`-`$CE5A`, `$A93C`, `$D85A` have no reference and stay as data.
- Until step 5, 15 number tables were read as code by the speculative pass (about 180 instructions): now `data` hints. The first count, 24,063, was too high.
- The coverage runs `card` and `forced_aes_card` save on their card image: delete `build/cover_card*.neo` before running them again, or the first save is not seen.
- Hidden features: the Select button of the pause was read, not seen.
- Names: 224 routines, 95 RAM addresses with a use in the source. Eight data names (demo recordings, stage table, option tables) are in `symbols/rom_names.csv` but show in
  the source only when the data is typed (step 8). Items, weapons, stages and bosses follow
  the GameFAQs guide (docs/game_terms.md). It gives no names to the bosses, so they keep the number of their stage. The other enemies are not named. The five boss fights end by themselves after 7200 frames (`Boss_Timer`).
- The LEVEL choice of the option screen seems to have no effect (docs/menus.md): read in the code, not tried in MAME.
