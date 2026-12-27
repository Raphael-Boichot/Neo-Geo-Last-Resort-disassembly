# Names of the game

Names and facts from the GameFAQs guide by SubSane, v0.9 (2005): https://gamefaqs.gamespot.com/neo/582041-last-resort/faqs/38168
(the site cannot be read by the tools; the owner gave the text). No text of the guide is copied. C: also checked in the code or in the graphics.

## Stages and bosses

The stage names are the guide's, not official ones: the game only shows a number. The guide describes the bosses and gives no names, so the source keeps the number.

| Stage | Name in the guide | Boss, as described | Routine | Tag |
|---|---|---|---|---|
| 1 | City Wasteland | damaged metal skeleton robot, comes out of a crater | `Stage1Boss_Start` | I |
| 2 | Flooded Wasteland | floating heap of scrap with a flamethrower | `Stage2Boss_Start` | I |
| 3 | Cave Lair | large yellow robot, two phases | `Stage3Boss_Start` | I |
| 4 | Volcano Lair | machine that extends, with green eyes | `Stage4Boss_Start` | I |
| 5 | Outer Space | large alien with a laser in its mouth | `Stage5Boss_Start` | I |

The code agrees for stage 2: shots splash on water at a fixed height in this stage only (`$19A2`). The order of the stages is the one of `$37C3E` (C).

## Items

The letters were read on the tiles of the items (C).

| Letter | Effect | Item | Weapon |
|---|---|---|---|
| L | laser | `Item_Laser` | `PlayerLaser`, bit 5 of the ship flags |
| H | several missiles that turn towards enemies | `Item_HMissile` | `PlayerHMissile`, bit 4 |
| G | two missiles, one above and one below the ship | `Item_GMissile` | `PlayerGMissile`, bit 6; its explosions above and below were seen in a forced run |
| S | one more speed level | `Item_SpeedUp` | |
| Z | one less speed level | `Item_SpeedDown` | |

L, H and G change between red and blue (`Item_SwapColor`). They also give the unit, then a weapon level, 4 at most (`$60` of the player).

## Unit

The guide calls it the orb; the pilot manual of the game calls it the unit, and the source keeps this name.

- Launched after a charge with A: the blue one rebounds on the walls (`$997C`), the red one rolls along them (`$9D56`) (C, read in the code).
- B fixes it in its place or frees it (C).
- POW is the gauge of the charge (`Gauge_Draw`) (C).
