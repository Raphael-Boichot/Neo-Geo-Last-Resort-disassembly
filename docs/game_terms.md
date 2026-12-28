# Names of the game

Names and facts from the GameFAQs guide by SubSane, v0.9 (2005): https://gamefaqs.gamespot.com/neo/582041-last-resort/faqs/38168
(the site cannot be read by the tools; the owner gave the text). Official names come from the Japanese AES manual of the game (NGH-024, SNK; a scan given by the owner, not in this repository).
No text of the guide or of the manual is copied. C: also checked in the code or in the graphics.

## Stages and bosses

The stage names are the guide's, not official ones: the game only shows a number. The guide describes the bosses and gives no names; the manual names only the first one, so the source keeps the number for the others.

| Stage | Name in the guide | Boss, as described | Routine | Tag |
|---|---|---|---|---|
| 1 | City Wasteland | **BRUCKEN** (manual): damaged metal skeleton robot, comes out of a crater | `Brucken_Start` | C |
| 2 | Flooded Wasteland | floating heap of scrap with a flamethrower | `Boss2_Start` | I |
| 3 | Cave Lair | large yellow robot, two phases | `Boss3_Start` | I |
| 4 | Volcano Lair | machine that extends, with green eyes | `Boss4_Start` | I |
| 5 | Outer Space | large alien with a laser in its mouth | `Boss5_Start` | I |

The code agrees for stage 2: shots splash on water at a fixed height in this stage only (`$19A2`). The order of the stages is the one of `$37C3E` (C).

## Enemies named in the manual

The names are written as printed there. The routines were found by comparing the drawings of the manual, the stage and the described behaviour with the pictures and the lists of objects of each stage.

| Name | Stage in the manual | What it is | Routine | Tag |
|---|---|---|---|---|
| LAMELLA | 1 | small figure that rushes at the ship | `Lamella_SpawnGroup` (stages 1, 3, 4, 5), `Lamella_SpawnSeries` (stages 2 and 5) | C |
| IRON CRAW | 1 | robot with two long arms, on the expressway | `IronCraw_Start` | C |
| BRUCKEN | 1 | the boss | `Brucken_Start` | C |
| GUSTAV | 2 | large machine that comes out of the water | `Gustav_Start` | C |
| METAL BEE | 4 | insects in formation that leave drops | `MetalBee_Start`, `MetalBee_Drop`; the same insect in all the stages: `MetalBee_StartOtherStages` (I) | C |
| RED BUG | 4 | shell with legs, on the floor or on the ceiling | `RedBug_Start` | C |

The other enemies have no known name.

## Items

The letters were read on the tiles of the items (C).

| Letter | Effect | Item | Weapon |
|---|---|---|---|
| L | laser | `Item_Laser` | `Player_Laser`, bit 5 of the ship flags |
| H | several missiles that turn towards enemies | `Item_HMissile` | `Player_HMissile`, bit 4 |
| G | two missiles, one above and one below the ship | `Item_GMissile` | `Player_GMissile`, bit 6; its explosions above and below were seen in a forced run |
| S | one more speed level | `Item_SpeedUp` | |
| reversed S | one less speed level (the guide reads the letter as a Z) | `Item_SpeedDown` | |

L, H and G change between red and blue (`Item_SwapColour`). They also give the unit, then a weapon level, 4 at most (`$60` of the player).

## Unit

The guide calls it the orb; the pilot manual of the game calls it the unit, and the source keeps this name.

- The ships are the TZ-024 and the YS-024 (manual).
- Launched after a charge with A. Blue, the **Return Unit** of the manual, rebounds on the walls (`$997C`); red, the **Ground Unit**, runs along them (`$9D56`) (C, read in the code).
- B fixes it in its place or frees it (C).
- POW is the gauge of the charge (`Player_DrawGauges`) (C).
