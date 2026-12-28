# Undocumented: hidden features and unused material

What the cartridge holds and no player can reach, on AES or on MVS. This page is the summary; the proofs are in the linked pages.
What one of the two machines shows normally (option screen and sound test, pause, memory card, pilot manual) is genuine: see [menus.md](menus.md).

Tags: C checked, I inferred, ? guess. "Forced" means that MAME was made to run it by writing in its memory.

## Hidden features

| What | State | Tag | Details |
|---|---|---|---|
| Sound code test: plays any sound from its 4-digit code | works when forced | C | [debug_switches.md](debug_switches.md) |
| Four removed lines of the option screen: DEATH, RAP, STAGE, AREA | texts and values are there, nothing shows them; the variables of the stage and of the loop still work | C | [debug_switches.md](debug_switches.md) |
| Stage without an entry in the table of stages, almost empty | starts and scrolls when forced | C | [debug_switches.md](debug_switches.md) |
| Demo recorder and copier of the program to a development board | never called, read in the code | I | [debug_switches.md](debug_switches.md) |
| Two objects that nothing creates: a group of the enemy Lamella, and one that makes another object at regular intervals | read in the code | I | [debug_switches.md](debug_switches.md) |
| Debug switches | none found | C | [debug_switches.md](debug_switches.md) |
| Button codes | none found | I | [codes.md](codes.md) |

## Unused graphics

1,184 tiles that nothing draws and 230 pictures that nothing points to: lists in [graphics.md](graphics.md).

![Unused graphics, assembled](pictures/unused_colour.png)

The pictures are drawn outside the game, on a flat background. No palette is certain: "inferred" and "guessed" are written on the sheet.
The tiles in the order of the ROM, in grey, are on the [raw sheet](pictures/unused_raw.png).

## Unused sounds

Two tunes (`$4B`, `$53`), one sample that no record holds and seven that nothing plays, and three effects of the unused Lamella group that the sound
program refuses: lists in [sound.md](sound.md). Tune `$5F` is the jingle of the NEO GEO logo, asked for by the system ROM: it is genuine.

## Left-over data

- An option that does nothing: LEVEL on the AES option screen ([menus.md](menus.md)).
- Texts of a removed screen, "CONFIGRATION MODE" ([debug_switches.md](debug_switches.md)).
- An alphabet behind the tunes of the sound program ([sound.md](sound.md)).

## Where it was looked for

Every routine without a caller, every RAM byte that is tested and never written, every table that looks like a button code, every tile and picture record, every
sound number and sample. Runs in MAME alone never decided that something is unused.
