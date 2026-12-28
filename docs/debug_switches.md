# Debug switches

RAM bytes and DIP switches that the finished game tests and never sets. Menus are in [menus.md](menus.md), button codes in [codes.md](codes.md).

Owner's rule: hidden means reachable in neither mode, AES or MVS. What one mode shows normally is genuine and is in menus.md: the option screen with
its sound test (AES), the pause, the memory card. Everything on this page was sorted by this rule on 2026-12-27.

**None found in the cartridge version.** What was looked at:

| Address | Bit | Tested at | Effect (read in the code) | Forced run | Tag |
|---|---|---|---|---|---|
| `$100000`, `$100001` | all | nowhere | Not a switch in this game: first bytes of the object list (routine address of the first object). | `probe 100001`: crashes, frozen or mixed screens, as expected from a changed routine address | C, forced |
| `$300001` | all | nowhere | The game never reads the DIP switches of the board by an absolute address. | | C |

The flags `$108027` bit 5 (demo running), `$108029` bit 1 (player 2 in the game) and bit 5 (pause) are ordinary state, set by the game itself (C).

The other lines of parts 1 and 1b of `build/hidden.md` are written through registers: scores (`$108018`, `$10801C`), places in the ranking
(`$108038`, `$108039`) and the low byte of a counter (`$108026` bit 0) (I). `$108A08` and `$108A14` belong to the security code `$358`-`$3D0` (address at `$182`),
which the system ROM compares with its own copy and the game never runs: they are not RAM of the game (W, note of kit version 5).

## Hidden: development code left in the ROM, that nothing calls

Reachable in neither mode.

| Address | What the code does | Seen | Tag |
|---|---|---|---|
| `$26C8`-`$2833` | **Sound code test**: "SOUND TEST" and a 4-digit hexadecimal code. Up/Down change the digit, Left/Right choose it, B sends the code to the sound routine `$BECA`, D loads a preset from `$282C`. The table of its 8 buttons is at `$280C`. | yes: address written in the main state `$104104`; the digits change | C, forced |
| `$3046`-`$309D` | **Demo recorder**, the reverse of the player at `$309E`: writes the four pad bytes of each frame, 1200 frames, in recording `$108096` & 3 (`$2A8C8`, `$2BB88`, `$2CE48`, `$2E108`). These are ROM addresses: it needs the program in RAM. It also writes `MCT ` at `$2A0000`. | no | I |
| `$C488`-`$C4FB` | **Program copier**: when RAM answers at `$280000` and `MCT ` is not at `$2A0000`, copies the cartridge program to `$280000`-`$2FFFFF` and replaces this routine by `nop` in the copy. A tool for a development board. | no | I |
| `$4C64` | `Lamella_UnusedGroup`: a complete object with no reference in the ROM. It creates a group of the enemy Lamella, with its drawings; the game uses another routine for this (`Lamella_SpawnGroup`). | no | I |
| `$57C6`-`$5820` | A complete object with its number table (`$57A6`) and no reference in the ROM: at regular intervals it creates the object `$1526E`. | no | ? |

## Hidden: removed development menu

The option screen (`$2900`) shows 3 lines, but its data was made for 7. The limits at `$2F6F2` are 4, 4, 13, 2, 2, 5, 3 and the values at `$2F66E` go on after
the 13 sound lines (12 tunes and SOUND STOP) with DEATH OFF/ON, RAP 1-2, STAGE 1-5, AREA 1-3 (labels at `$2F402`-`$2F41E`). The code still clears the 7 choices (`$2950`-`$2974`),
but `$2A7E`-`$2A9A` keeps the cursor on the first 3 lines, and nothing reads the last 4 choices (C for the data, I for the purpose).
"CONFIGRATION MODE", STAGE and AREA at `$2A785` are texts of another removed screen: nothing loads them (C). GAME OVER, GAME START and CONTINUE
follow them (`$2A7A0`-`$2A7D9`) and nothing loads them either: the game draws these screens another way (C).

The variables behind it still work: `$107DF6` stage, `$107DF8` area, `$107DFA` loop ("RAP", a lap). Stage 2 was started by writing 1 in `$107DF6` (C, forced);
stages 1 to 5 and the second loop were all started this way for the coverage runs (C, forced); the area is read in the code (I). No code was found for DEATH.

The soft DIP text "demo no. 0 1 2 3" (`$000188` table) is also a remainder: its entry in the list of settings is 0, so the system ROM does not show it (I).

## Hidden: unused stage

The table of stages (`$37C3E`) has 5 entries, but a sixth record stands at `$37DFA`, between those of stages 2 and 3, and nothing points to it (C).
It uses the ground of stage 3 (`$695E6`) for its three layers, has three areas with the routines `$C840`, `$C95C` and `$CA0C`, and only two objects in its
spawn lists (`$33892`, `$338A2`). It starts and scrolls when the entry of stage 2 is changed to `$37DFA`: the ground of stage 3 going up and down
on a black background, almost empty (C, forced: `ROMPOKES=37C44=7D,37C45=FA`, stage 2 chosen). An abandoned stage or a scrolling test (?).

## Hidden: sounds and pictures that the game never uses

Found in step 9, reachable in neither mode. The proofs and the full lists are in [sound.md](sound.md) and [graphics.md](graphics.md).

- Tunes `$4B` and `$53`: a second last stage clear and a second ending (C).
- Sample `152A-153E`, that no record holds, and 7 samples whose effects nothing asks for (C).
- Effects `$1885` to `$1887` of the unused Lamella group `$4C64`: the sound program has them turned off (C).
- 1,184 sprite tiles that nothing draws, among them a rolling ball, a two-legged robot, two swirling balls that part, a small creature with a curled tail, an armoured vehicle and a piece of a city (C).
- 230 picture records without a pointer, among them three animations of dust or water (C, I for the use).
