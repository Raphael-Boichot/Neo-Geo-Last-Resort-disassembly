# Menus and screens that can be reached

Genuine by the owner's rule: each one is reached normally in at least one mode, AES or MVS.

| Screen | How to reach it | Code | Tag |
|---|---|---|---|
| Option: LEVEL, CONTINUE, SOUND TEST (12 tunes and SOUND STOP) | AES only: Start on the title. `$8746` sends the MVS to `$1BDB0` instead. Up/Down line, Left/Right value, A to start | `$2900`, `$298C`, `$2A2A` | C, forced (AES flag written on the MVS driver) |
| Pilot manual (how to play) | After the option screen, or after Start on MVS when the soft DIP "how to play" is on; A skips it | `$1BDB0`, `$1BFE0` | C |
| Load from the memory card | After the pilot manual, with a card inserted: round and stage, LOAD OK? YES/NO | `$1C778` | C (code run with a card, not forced) |
| Save on the memory card | After the game over, with a card inserted: SAVE OK? YES/NO | `$1C9F8` | C (code run with a card, not forced) |
| PAUSE | In play, Select (bits 1 and 3 of `BIOS_STATCHANGE`), again to go on. Select did not reach the game in runs with the MVS system ROM: probably AES only | `$8488`-`$84B8`, `$265C` | code C, text C forced, button I |
| Soft DIP settings: player, bonus, bonus rate, difficulty, continue, credit display, how to play, demo sound | Menu of the MVS system ROM | list at `$000188` | W |

The LEVEL choice of the option screen seems to do nothing (I): the code keeps only CONTINUE (`$2B3E`) when A leaves the screen. LEVEL stays in `$104146`, a
variable of the game state that is overwritten later and never read as a level. The difficulty (`Game_UpdateDifficulty`, `$3820`) comes from the
soft DIP `$10FD8C`, and nothing in the program writes there. Not tried in MAME.
