# Graphics: what the ROMs hold and what nothing draws

`make gfx-source gfx-check` cuts the C and S1 ROMs into sheets and rebuilds them: C1 to C4 and S1 come out identical (C). The sheets are never committed.

## How the tiles are used

- 24,576 sprite tiles, 630 of them empty (one colour). Sprite tiles are asked for by 2,971 pictures (low 14 bits of the tile word, plus the first byte of the picture x 256) and by the maps of the two scrolling layers (low 14 bits + `$3000`) (C).
- In a map word, bits 15 and 14 turn on the automatic animation of the video chip, with the values at `$108006` and `$108008` (4 or 8 tiles). 4,464 tiles are drawn this way: water, fire, lights, rain (C).
- The words of the ending maps hold the tile number itself, without `$3000` (C).

The list below was made by taking all these tiles out of the ROM, and copies of used tiles too. It was then compared with 26 MAME runs that logged every tile sent to the video chip (21,622 tiles, and 9,569 of the 9,657 tiles of the maps):
none of them drew a tile of the list, except `5F00-5F3F`, the NEO GEO logo: the system ROM draws it at the start (seen at `$C18320`), with the tile bank `$5F` given at `$115` of the header, so it is left out (C).
The first log of these runs (kit version 8) had missed the tiles of the scrolling layers; the numbers above are those of the corrected tool.

## Hidden: pictures that nothing draws

1,184 sprite tiles, 151,552 bytes. Many are cut-off corners and rows of the backgrounds. The whole pictures are:

| Tiles | What it shows | Tag |
|---|---|---|
| `0010-0013`, `0018-001B`, `0020-0023` | small explosion or smoke, several steps | C, ? for the use |
| `0830-084E` (parts) | three cones that get narrower at the bottom, orange like the flame of an engine in a used palette | C, ? |
| `08FA-08FD`, `0906-091C` | winged shape that breaks into pieces, several steps | C, ? |
| `0972-0977`, `097A-0995`, `0998-099D` | **a ball with a bright band, 10 steps of its rotation**, 32 x 32 pixels | C, enemy or weapon never used (I) |
| `0B0A-0B3F` (parts) | **a small creature with a curled tail, 4 more drawings**; the used creature is beside it | C, ? |
| `0DE1-0DE8` | a disc that turns into a ring and breaks up, 16 x 16 pixels | C |
| `0FA0-0FAB` | **a long armoured vehicle or ship**, two drawings with their link | C, ? |
| `1BD3-1BDF` (parts) | **a two-legged robot seen from the front**, 32 x 48 pixels, with a lit cockpit beside it | C, ? |
| `1966-1969`, `1988-1993` | flames, one more height of the flames of the boss beside them, and thin arcs | C, ? |
| `29AA-2A0A` | **two balls with swirls that part from each other**: large drawings, then droplets | C, ? |
| `2F40-2F82` | **the same balls, first drawings**: one ball, two balls joining or parting, and small ones | C, ? |
| `2DB0-2DC2` | bent plates or shells | C, ? |
| `14E2-14E7` | small balls on a thread | C, ? |
| `4278-427B` | machine panel | C |
| `3820-3886` (parts) | wall of pipes and machines of a background | C |
| `3438-343F`, `3688-368F`, `30B1-30B7`, `50F2-50F6` | single rows of animated backgrounds | C |
| `42C0-4480` (parts) | ruined buildings on the horizon, cut-off parts | C |
| `4C80-4CAF`, `4BA8-4BB7` | more steps of the moving stars or sparks | C, ? |
| `4CE9-4D95` (parts), `4DB5-4DB9` | parts of a metal hull | C |
| `5418-543F` | **a piece of a city: high buildings with two round openings between them**, 128 x 80 pixels; it fits the colours of the city of stage 1 | C, I |

### Sheets

![Unused graphics, assembled](pictures/unused_colour.png)

`make unused` draws them outside the game from [unused_graphics.csv](../symbols/unused_graphics.csv) and `tools/unused_game.py`: a [raw sheet](pictures/unused_raw.png) of the tiles in the order of the ROM, in grey, and
a sheet of the assembled pictures with palettes. How the pieces fit was read on the drawings, as no map or picture record uses these tiles. No palette is certain (C is on the drawing, never on the colours):

- "inferred": the colour table of the scrolling layers (`$20000`) gives the number, or a used drawing of the same thing has this palette;
- "guessed": palette of a used tile beside it.

The sheets show 640 of the 1,184 tiles. The other 544 are single corners and cut-off edges.

### Pictures described in the program that nothing points to

230 of the 2,971 picture records have their address nowhere in the program. None of the tiles that only they use was seen in those MAME runs (C). The larger groups:

| Records | What it shows |
|---|---|
| `$3E8A0`-`$3EA88` | 36 pictures of 48 x 16 pixels, tiles `2ED6-2F3F`: three animations of 12 pictures of a low burst of dust or water that settles |
| `$41F64`-`$420C4` | 11 pictures of a splash of water, or of an explosion that scatters, up to 64 x 64 pixels; other records use the same tiles |
| `$3CE60`-`$3D050` | 12 pictures of 48 x 32 pixels, a round part of a machine that turns, in two directions |
| `$397DC`-`$3998E` | flashes, rings and small shots |
| `$48192`-`$485A4` | sparks (`14E8-14FA`) and wheels or rollers in single tiles |
| `$485E4` | a grey panel of 13 x 4 tiles with rounded corners, tiles `59BF-59CF` |
| `$35640`-`$356D0` | 16 small pictures, tiles `0008-0010` |

They are at the end of the two sheets: their layout comes from the record (C), their palettes are guessed.

A record without a pointer proves that nothing uses it by address; one of these could still be reached by a computed address, which was not found (I).

## Letters of the S1 ROM

Tiles `$000`-`$47F` hold the usual letters, colour bars and messages of the system ROM, in the S1 ROM of every cartridge. The game has its own sets from `$500` on.
These were never written by the game or the system ROM in those MAME runs, and no text or drawing call that asks for them was found (I):

| Tiles | What it shows |
|---|---|
| `$604-$66F` (most) | ten digits from 1 to 0 in several colours and shapes, one set after the other |

The other letters not seen (such as rare digits, `J`, `Q`, `X`, or the copyright lines at `$780` for other countries) belong to sets that the game uses. The runs used the European system ROM.

The katakana (`$CA6-$CDF`) are genuine: the pilot manual uses them on a Japanese machine (seen in MAME with a Japanese system ROM) (C).
