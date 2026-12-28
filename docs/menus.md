# Menus and screens that can be reached

Genuine by the owner's rule: each one is reached normally in at least one mode, AES or MVS.

| Screen | How to reach it | Code | Tag |
|---|---|---|---|
| Option: LEVEL, CONTINUE, SOUND TEST (12 tunes and SOUND STOP) | AES only: Start on the title. `$8746` sends the MVS to `$1BDB0` instead. Up/Down line, Left/Right value, A to start | `$2900`, `$298C`, `$2A2A` | C, forced (AES flag written on the MVS driver) |
| Pilot manual (how to play) | After the option screen, or after Start on MVS when the soft DIP "how to play" is on; A skips it | `$1BDB0`, `$1BFE0` | C |
| Load from the memory card | After the pilot manual, with a card inserted: round and stage, LOAD OK? YES/NO | `$1C778` | C (code run with a card, not forced) |
| Save on the memory card | After the game over, with a card inserted: SAVE OK? YES/NO | `$1C9F8` | C (code run with a card, not forced) |
| PAUSE | In play, Select (bits 1 and 3 of `BIOS_STATCHANGE`), again to go on; the manual gives this button. Select did not reach the game in runs with the MVS system ROM: probably AES only | `$8488`-`$84B8`, `$265C` | code C, button W (manual), text C forced |
| Soft DIP settings: player, bonus, bonus rate, difficulty, continue, credit display, how to play, demo sound | Menu of the MVS system ROM | list at `$000188` | W |

The pilot manual is shown in Japanese when the country of the machine is Japan, else in English (`$1C162`) (C, seen in MAME with a Japanese system ROM).

## Options

From the Japanese AES manual (NGH-024, SNK), compared with the code.

| Option | Values | First value | Effect |
|---|---|---|---|
| LEVEL | EASY, NORMAL, HARD, MVS | NORMAL | difficulty according to the manual, which places MVS between NORMAL and HARD. **None in the program** (C) |
| CONTINUE | 0 to 3 | 1 | number of continues, for both players (`$2B3E`) (C) |
| SOUND TEST | 12 tunes, SOUND STOP | SOUND STOP | plays a tune (C) |

LEVEL stays in `$104146`, a variable of the game state that is overwritten later, and no code reads it as a level. The difficulty (`Game_UpdateDifficulty`,
`$3820`) comes from the soft DIP `$10FD8C`, which nothing in the program writes. Three MAME runs with LEVEL forced to EASY, HARD and MVS had the same
difficulty rank, 3, and the same soft DIP, 3 (C, forced: AES flag written on the MVS driver).

## Controls

From the manual, checked in the code (C) except the pause.

| Control | In play |
|---|---|
| Lever | moves the ship and turns the unit, to the side opposite to the lever |
| A | shot; held, fills the gauge that launches the unit |
| B | fixes the unit in its place, or frees it |
| C, D | nothing |
| Start | starts the game, or joins it |
| Select | pause |
