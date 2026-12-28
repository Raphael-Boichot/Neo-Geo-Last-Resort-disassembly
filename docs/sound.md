# Sound: who asks for what

Driver: "Ver 2.0a by MAKOTO.03/04/05 to SK" (M1 ROM, source in `m1/m1.asm`, names in `m1/names.csv`). The tunes are in [music_table.md](music_table.md),
their format in [music.md](music.md), the samples in `m1/samples.csv`. The same list for programs is [sound_commands.csv](sound_commands.csv).

## How a sound is asked for

- `Sound_Queue` (`$BECA`) takes the code in `d0`. A code asked twice in one frame is kept once. `Sound_Update` (`$BF1E`) sends one byte a call to `$320000` (written at `$BF90`) (C).
- When the high byte is not 0, two bytes are sent: `$18nn` plays effect nn, `$14nn` stops it, `$0Ann` fades the music at speed nn (C).
- `Sound_QueueByX` (`$363A2`) chooses among three codes by the place of the object: `d1` at x < `$58`, `d2` at x >= `$D8`, `d0` between them (C).
  This is how the effects are heard on the left, in the middle or on the right.
- Codes `$C0` to `$FF` are short names of effects: `EffectNumbers` (`$5472` of the M1 ROM) gives the number (C).
- The system ROM sends `$01`, `$02` and `$03`. `$02` plays tune `$5F`, the jingle of its NEO GEO logo (C, seen).
- With command `$15` the driver sends random numbers to the 68000 until `$16`. This game never asks for it (C).

"Seen" = sent during at least one of 26 MAME runs: attract mode, four bots, and runs forced to start in each stage. "In the code" = found in the 68000 program, not sent in these runs.
"Asked at" gives the address of the call in the 68000 program. What each code is for was read in the code around the call (C), the sounds were not listened to.

## System commands

| Code | Request | Asked at | Use |
|---|---|---|---|
| `$01` | seen | system ROM | shutdown of the sound program |
| `$02` | seen | system ROM $C1802E | NEO GEO logo: plays tune $5F |
| `$03` | seen | system ROM | restart of the sound program |
| `$04` | seen | `$2910` `$3024` `$BEB6` | stop everything: option screen, end of the demo, start of the program |
| `$06` | seen | `$19D38` `$1A15A` `$1ABB8` | stops the effects and refuses new ones, before a new screen: continue, game over, READY |
| `$07` | seen | `$2990` `$2BDA` `$BEC0` | accepts music and effects again: start of the program, option screen, stage load |
| `$09` | seen | `$19D5A` `$1A184` `$1AC02` | accepts effects again, just before the tune of the screen |
| `$0D` | seen | `$3176` `$36D6` `$1BDD2` | clears the state of the effect channels: end of stage, How to Play |
| `$0F` | seen | `$116C` | ends the count of the stage bonus (SSG effect $68) |
| `$0A20` | seen | `$BA24` `$CB10` `$CD32` | fade, fast: before a boss of stage 4 or 5 |
| `$0A30` | seen | `$36CC` `$C038` `$1AFC8` | fade: before the boss of stage 3, end of stage, ending |
| `$0A40` | seen | `$2B1A` `$C6DA` `$1ABAE` | fade: before the boss of stage 1, READY; first entry of the sound test list |

## Tunes

The tunes of the continue screen, the SNK logo and the game over screen exist twice. The game tests bit 3 of `$3C0006` (1 on a 50 Hz machine) and asks for `$51`, `$50`, `$52` instead of `$36`, `$37`, `$39` (C).
`$51` has the notes of `$36` with a slower timer; `$50` and `$52` have other note lengths (C). The stage tunes come from the stage records (offset `$26`), the sound test of the option screen asks for 12 of them (`$2B1A`).

| Code | Request | Asked at | Use |
|---|---|---|---|
| `$20` | seen | `$2B26` `$2B4C` `$8734` | silence: SOUND STOP of the option screen, start of player 1 |
| `$25` | seen | `$2B1A` `$10F44` | boss of stage 2 |
| `$2B` | seen | `$2B1A` `$2D50` | music of stage 2 |
| `$2C` | seen | `$2B1A` `$2D50` | music of stage 1 |
| `$32` | seen | `$2B1A` `$2D50` | music of stage 3 |
| `$33` | seen | `$2B1A` `$2D50` | music of stage 4 |
| `$34` | seen | `$2B1A` `$2D50` | music of stage 5 |
| `$35` | seen | tune $46 | ending: started by tune $46 when it ends |
| `$36` | seen | `$19D60` | continue screen, 60 Hz machine |
| `$37` | seen | `$C164` | SNK logo, 60 Hz machine |
| `$39` | seen | `$1A1FE` | game over, 60 Hz machine |
| `$40` | seen | `$2B1A` `$C6FE` | boss of stage 1 |
| `$41` | seen | `$2B1A` `$C05C` | boss of stage 3 |
| `$42` | seen | `$2B1A` `$CB4E` | boss of stage 4 |
| `$43` | seen | `$2B1A` `$CD4E` | stage 5, first boss (scroll position $B00) |
| `$44` | seen | `$2B1A` `$CDA8` | stage 5, last boss (scroll position $EE0) |
| `$45` | seen | `$322C` | stage clear |
| `$46` | seen | `$323E` | last stage clear, then the ending ($35) |
| `$4B` | nobody | none | unused: copy of $46 that starts $53 |
| `$50` | in the code | `$C17A` | SNK logo, 50 Hz machine |
| `$51` | in the code | `$19D76` | continue screen, 50 Hz machine |
| `$52` | in the code | `$1A214` | game over, 50 Hz machine |
| `$53` | nobody | tune $4B only | unused: second version of the ending $35 |
| `$55` | seen | `$2B1A` `$1CC70` | ranking and memory card screens |
| `$5F` | seen | command $02 | jingle of the NEO GEO logo of the system ROM |

## SSG effects

| Code | Request | Asked at | Use |
|---|---|---|---|
| `$61` | seen | `$9332` `$9332` `$9332` | weapon item taken |
| `$62` | seen | `$1BA8A` `$1BBE2` | ending: text |
| `$63` | seen | `$1BB62` | ending: letters of the text |
| `$64` | seen | `$139C` | unit fixed in its place or freed (B), one of the two states |
| `$65` | seen | `$13AE` | unit fixed in its place or freed (B), the other state |
| `$66` | seen | `$1BC1E` | ending: end of the text |
| `$67` | in the code | `$2682` | pause |
| `$68` | seen | `$108E` | stage bonus being counted |
| `$69` | in the code | `$A87C` | extra life (score) |
| `$6A` | seen | `$2A76` `$2ABE` `$3657A` | cursor: option screen, name entry |
| `$6B` | seen | `$3659C` | letter chosen in the name entry |
| `$7F` | seen | `$837A` | coin, sent by the coin routine itself, not by the queue |

## Effects (ADPCM-A samples)

Codes of one byte first, then those sent with `$18`. "Stages" = stages where the runs heard it.

| Code | Request | Asked at | Stages | Use |
|---|---|---|---|---|
| `$C0` | seen | `$1770` |  | normal shot of the ship (left) |
| `$C1` | seen | `$1770` |  | normal shot of the ship (middle) |
| `$C2` | seen | `$1770` |  | normal shot of the ship (right) |
| `$C3` | in the code | `$1CD8` |  | laser, weapon levels 1 and 2 (left) |
| `$C4` | seen | `$1CD8` |  | laser, weapon levels 1 and 2 (middle) |
| `$C5` | in the code | `$1CD8` |  | laser, weapon levels 1 and 2 (right) |
| `$C6` | in the code | `$1CD8` |  | laser, weapon level 3 (left) |
| `$C7` | in the code | `$1CD8` |  | laser, weapon level 3 (middle) |
| `$C8` | in the code | `$1CD8` |  | laser, weapon level 3 (right) |
| `$C9` | in the code | `$1CD8` |  | laser, weapon level 4 (left) |
| `$CA` | seen | `$1CD8` |  | laser, weapon level 4 (middle) |
| `$CB` | in the code | `$1CD8` |  | laser, weapon level 4 (right) |
| `$CC` | seen | `$1A84` |  | H missiles, three sets by weapon level (left) |
| `$CD` | seen | `$1A84` |  | H missiles, three sets by weapon level (middle) |
| `$CE` | seen | `$1A84` |  | H missiles, three sets by weapon level (right) |
| `$CF` | in the code | `$1A84` |  | H missiles, three sets by weapon level (left) |
| `$D0` | in the code | `$1A84` |  | H missiles, three sets by weapon level (middle) |
| `$D1` | seen | `$1A84` |  | H missiles, three sets by weapon level (right) |
| `$D2` | seen | `$1A84` |  | H missiles, three sets by weapon level (left) |
| `$D3` | in the code | `$1A84` |  | H missiles, three sets by weapon level (middle) |
| `$D4` | in the code | `$1A84` |  | H missiles, three sets by weapon level (right) |
| `$D5` | seen | `$2394` |  | G missiles (left) |
| `$D6` | seen | `$2394` |  | G missiles (middle) |
| `$D7` | seen | `$2394` |  | G missiles (right) |
| `$D8` | seen | `$A0C4` |  | unit launched (left) |
| `$D9` | seen | `$A0C4` |  | unit launched (middle) |
| `$DA` | in the code | `$A0C4` |  | unit launched (right) |
| `$DB` | seen | `$14FD4` |  | small explosion or hit, objects and bosses (left) |
| `$DC` | seen | `$14FD4` |  | small explosion or hit, objects and bosses (middle) |
| `$DD` | seen | `$14FD4` |  | small explosion or hit, objects and bosses (right) |
| `$DE` | seen | `$ACEC` |  | object destroyed (left) |
| `$DF` | seen | `$ACEC` |  | object destroyed (middle) |
| `$E0` | seen | `$ACEC` |  | object destroyed (right) |
| `$E1` | seen | `$ADC6` `$AEC4` `$AF0E` |  | explosions |
| `$E2` | in the code | `$ADC6` `$16396` |  | explosions |
| `$E3` | in the code | `$ADC6` `$16396` |  | explosions |
| `$E4` | seen | `$1A9D6` |  | ship launch sequence, first part |
| `$E5` | seen | `$1A9F4` |  | ship launch sequence, second part |
| `$E6` | seen | `$11656` |  | boss of stage 2 |
| `$E7` | seen | `$AD54` `$10268` |  | explosion, second kind (left) |
| `$E8` | seen | `$AD54` `$10268` |  | explosion, second kind (middle) |
| `$E9` | seen | `$AD54` `$10268` |  | explosion, second kind (right) |
| `$EA` | seen | `$1490` |  | charge of the unit |
| `$EB` | seen | `$99EE` `$9A12` `$9A36` |  | shot of the unit |
| `$EC` | seen | `$1A01E` |  | continue screen: number |
| `$ED` | seen | `$1D66C` |  | large text of the attract mode and stages |
| `$EE` | seen | `$1D676` |  | large text of the attract mode and stages |
| `$1818` | seen | `$EA2` | 1, 2, 3, 4, 5 | player 1 enters |
| `$1819` | seen | `$EBE` | 1, 2, 3, 4, 5 | player 2 enters |
| `$1822` | seen | `$18948` | 3 | enemies, bosses or objects |
| `$1823` | seen | `$18948` | 3 | enemies, bosses or objects |
| `$182B` | seen | `$1B880` | 5 | ending |
| `$182E` | seen | `$5DE2` | 1 | enemies, bosses or objects |
| `$1872` | seen | `$9258` | 2, 4, 5 | speed item S (left) |
| `$1873` | seen | `$9258` | 1, 3, 4, 5 | speed item S (middle) |
| `$1874` | seen | `$9258` | 2 | speed item S (right) |
| `$1875` | in the code | `$92F2` |  | speed item Z (left) |
| `$1876` | seen | `$92F2` | 2, 4 | speed item Z (middle) |
| `$1877` | seen | `$92F2` | 3 | speed item Z (right) |
| `$187A` | in the code | `$1A760` |  | ship launch sequence |
| `$1884` | seen | `$419E` | 1 | POW gauge full |
| `$1885` | in the code | `$4D38` `$4E62` `$4F70` |  | unused Lamella group $4C64 (left): the driver refuses this number |
| `$1886` | in the code | `$4D38` `$4E62` `$4F70` |  | unused Lamella group $4C64 (middle): the driver refuses this number |
| `$1887` | in the code | `$4D38` `$4E62` `$4F70` |  | unused Lamella group $4C64 (right): the driver refuses this number |
| `$1888` | seen | `$5656` | 2 | enemies, bosses or objects |
| `$1889` | seen | `$1564A` | 1 | enemies, bosses or objects |
| `$188A` | seen | `$62B0` | 1 | enemies, bosses or objects |
| `$188B` | seen | `$C708` | 1 | boss of stage 1 comes in |
| `$188C` | seen | `$1053E` | 2 | enemies, bosses or objects |
| `$188D` | seen | `$149BE` | 2 | enemies, bosses or objects |
| `$188E` | in the code | `$1A806` |  | ship launch sequence |
| `$188F` | seen | `$1AB58` |  | READY screen |
| `$1891` | seen | `$11A04` `$11A80` `$15B22` | 1, 2 | enemies, bosses or objects |
| `$1892` | seen | `$12078` | 2 | enemies, bosses or objects |
| `$1893` | seen | `$15F3C` `$15FE2` `$16224` | 3 | enemies, bosses or objects |
| `$1894` | seen | `$16C5A` `$17392` | 3 | enemies, bosses or objects |
| `$1895` | seen | `$198BC` | 3 | enemies, bosses or objects |
| `$1896` | seen | `$196DE` | 3 | enemies, bosses or objects |
| `$1897` | seen | `$19802` | 3 | enemies, bosses or objects |
| `$1898` | seen | `$122D0` `$17A02` `$17B86` | 3, 5 | enemies, bosses or objects |
| `$1899` | seen | `$18290` | 3 | enemies, bosses or objects |
| `$189A` | seen | `$183CA` | 3 | enemies, bosses or objects |
| `$189B` | seen | `$18414` | 3 | enemies, bosses or objects |
| `$189C` | seen | `$DC1C` | 4 | enemies, bosses or objects |
| `$189D` | seen | `$EFAE` | 4 | enemies, bosses or objects |
| `$189E` | in the code | `$1AB6A` |  | READY screen |
| `$189F` | seen | `$ED20` | 4 | enemies, bosses or objects |
| `$18A0` | seen | `$F4C2` `$F59C` | 4 | enemies, bosses or objects |
| `$18A1` | seen | `$7648` | 5 | enemies, bosses or objects |
| `$18A2` | seen | `$7E62` | 5 | enemies, bosses or objects |
| `$18A3` | seen | `$8BD0` | 5 | enemies, bosses or objects |
| `$18A4` | seen | `$69C8` `$6B64` | 5 | enemies, bosses or objects |
| `$18A5` | seen | `$14C08` `$14C56` | 2 | enemies, bosses or objects |
| `$18A6` | seen | `$1A3C6` | 2 | game over screen |
| `$18A7` | seen | `$1A3DC` | 2 | game over screen |
| `$18A8` | seen | `$159CA` | 1 | enemies, bosses or objects |
| `$18A9` | seen | `$66B4` | 1 | enemies, bosses or objects |
| `$18AB` | seen | `$10664` | 2 | enemies, bosses or objects |
| `$18AC` | seen | `$1131C` | 2 | enemies, bosses or objects |
| `$18AD` | seen | `$16DC6` | 3 | enemies, bosses or objects |
| `$18AE` | seen | `$19BE0` | 3 | enemies, bosses or objects |
| `$18AF` | seen | `$186BE` | 3 | enemies, bosses or objects |
| `$18B0` | seen | `$192A2` | 3 | enemies, bosses or objects |
| `$18B1` | seen | `$18948` | 3 | enemies, bosses or objects |
| `$18B2` | seen | `$DDB4` | 4 | enemies, bosses or objects |
| `$18B3` | seen | `$EB78` | 4 | enemies, bosses or objects |
| `$18B4` | seen | `$D45A` | 4 | enemies, bosses or objects |
| `$18B5` | seen | `$FAF8` | 4 | enemies, bosses or objects |
| `$18B7` | seen | `$F7EE` | 4 | enemies, bosses or objects |
| `$18B8` | seen | `$128D0` `$12A0C` | 5 | enemies, bosses or objects |
| `$18B9` | seen | `$12DAE` | 5 | enemies, bosses or objects |
| `$18BA` | seen | `$13DBC` | 5 | enemies, bosses or objects |
| `$18BB` | seen | `$7218` | 5 | enemies, bosses or objects |
| `$18BC` | seen | `$145E8` | 5 | enemies, bosses or objects |
| `$18BD` | seen | `$10C16` | 2, 3 | enemies, bosses or objects |
| `$18BE` | seen | `$7880` `$167E8` `$16844` | 3, 5 | enemies, bosses or objects |
| `$18C0` | seen | `$8C7C` | 5 | enemies, bosses or objects |
| `$18C1` | seen | `$13818` | 5 | enemies, bosses or objects |
| `$18C5` | seen | `$8160` | 5 | enemies, bosses or objects |
| `$18C7` | seen | `$13092` | 5 | enemies, bosses or objects |
| `$18C8` | seen | `$14504` | 5 | enemies, bosses or objects |
| `$18C9` | seen | `$14218` | 5 | enemies, bosses or objects |
| `$18CA` | seen | `$158E` | 1, 2, 3, 4, 5 | ship destroyed |
| `$18CB` | seen | `$193B0` | 3 | enemies, bosses or objects |
| `$18CC` | seen | `$E940` | 4 | enemies, bosses or objects |
| `$18CD` | seen | `$12942` | 5 | enemies, bosses or objects |
| `$18CE` | seen | `$8C6A` | 5 | enemies, bosses or objects |
| `$18CF` | seen | `$14334` | 5 | enemies, bosses or objects |
| `$18D0` | seen | `$5A0E` `$122F2` | 1, 5 | enemies, bosses or objects |
| `$18D1` | seen | `$17BB6` `$17C9C` | 3 | enemies, bosses or objects |
| `$18D2` | seen | `$55A2` | 2 | enemies, bosses or objects |
| `$18D3` | seen | `$14176` | 5 | enemies, bosses or objects |
| `$18D5` | seen | `$F2BC` `$1961A` | 3, 4 | enemies, bosses or objects |
| `$18D6` | seen | `$15D3C` | 1 | enemies, bosses or objects |
| `$18D7` | seen | `$60EE` | 1 | enemies, bosses or objects |
| `$18D8` | seen | `$122C6` `$179F8` `$17B7C` | 3, 5 | enemies, bosses or objects |
| `$18D9` | seen | `$E5E4` | 4 | enemies, bosses or objects |
| `$18DA` | seen | `$E45A` | 4 | enemies, bosses or objects |
| `$18DB` | seen | `$6328` | 1 | enemies, bosses or objects |
| `$18DC` | seen | `$6974` `$6B16` | 5 | enemies, bosses or objects |
| `$18DD` | seen | `$EE7C` | 4 | enemies, bosses or objects |
| `$18DE` | seen | `$14C56` `$16FA2` `$16FF6` | 2, 3 | enemies, bosses or objects |
| `$18DF` | seen | `$14C08` `$14C56` | 2 | enemies, bosses or objects |
| `$18E0` | seen | `$D558` | 4 | enemies, bosses or objects |
| `$18E2` | seen | `$1C31A` |  | How to Play screen |
| `$18E3` | seen | `$1C2FE` |  | How to Play screen |
| `$18E4` | seen | `$1C348` |  | How to Play screen |

## Commands that stop an effect

| Code | Request | Asked at | Use |
|---|---|---|---|
| `$1422` | seen | `$18A1C` `$18A2C` | stops effect $1822 of the same object |
| `$1423` | seen | `$18A1C` `$18A2C` | stops effect $1823 of the same object |
| `$1471` | seen | `$14E0` | stops the charge of the unit |
| `$1484` | seen | `$4274` `$467A` | stops effect $1884 (POW gauge full) |
| `$1489` | seen | `$1568A` `$157BA` `$157F6` | stops effect $1889 of the same object |
| `$148B` | seen | `$C77E` | stops effect $188B (boss of stage 1 comes in) |
| `$148D` | seen | `$14CE0` | stops effect $188D of the same object |
| `$1491` | seen | `$11A5C` | stops effect $1891 of the same object |
| `$1492` | in the code | `$12196` | stops effect $1892 of the same object |
| `$1493` | seen | `$15FAC` `$16084` `$162B0` | stops effect $1893 of the same object |
| `$1497` | seen | `$19820` `$1994A` | stops effect $1897 of the same object |
| `$149D` | seen | `$EFD8` `$F016` | stops effect $189D of the same object |
| `$149F` | seen | `$ED4A` `$ED8A` | stops effect $189F of the same object |
| `$14A0` | seen | `$F4E6` `$F5CA` | stops effect $18A0 of the same object |
| `$14B1` | seen | `$18A1C` `$18A2C` | stops effect $18B1 of the same object |
| `$14C0` | seen | `$8CD6` | stops effect $18C0 of the same object |
| `$14CC` | seen | `$E98E` `$E9B8` | stops effect $18CC of the same object |
| `$14D1` | seen | `$17C30` `$18ED4` | stops effect $18D1 of the same object |
| `$14D3` | seen | `$141AA` | stops effect $18D3 of the same object |
| `$14D4` | seen | `$19EFA` `$19F34` | continue screen: stops the number |
| `$14DC` | seen | `$69D2` `$6B6E` | stops effect $18DC of the same object |
| `$14E6` | seen | `$116A2` `$116D6` `$11858` | stops effect $18E6 of the same object |

## What nothing asks for

Checked against every call of `Sound_Queue` and `Sound_QueueByX` in the 68000 program, every table they read, the coin routine, the tunes and the five small sequences of the driver (C).
The left-over sound code test (`$2756`, see [debug_switches.md](debug_switches.md)) could send any code, but nothing opens it.

### Tunes

- `$4B` and `$53`: a second copy of the last stage clear (`$46`) and of the ending (`$35`). `$4B` starts `$53` as `$46` starts `$35`. The notes are the same but for a few lengths and one ADPCM-B note, and the tempo is the same.
  They stand next to the tunes for 50 Hz machines (`$50` to `$52`), so they were probably meant for them; the routine that asks for `$46` (`$323A`) has no 50 Hz test (C for the data, I for the purpose).

### Effects refused by the driver

- `$1885`, `$1886`, `$1887`: asked for by the unused Lamella group `$4C64` only, at `$4D38`, `$4E62`, `$4F70`. `EffectBank18Allowed` has these three numbers off, so the driver would ignore them. Their sample is `148A-14A8` (C).

### Effects that no code, tune or sequence uses

The numbers are those of `EffectBank18`; the samples are units of 256 bytes in the V ROMs.

| Effect | Sample | Note |
|---|---|---|
| `$29` | `01F7-01FF` | allowed by the driver |
| `$78` `$79` | `085C-0886` | left and right versions, allowed |
| `$90` | `0800-082E` | allowed |
| `$AA` | `112A-1157` | allowed; same sample as `$2E` and `$B9` |
| `$BF` | `0E00-0E3B` | allowed; same sample as `$BD`, `$BE`, `$C1` |
| `$C6` | `1752-176D` | allowed; same sample as `$96` and `$9C` |
| `$E1` | `146B-1489` | allowed |
| `$E5` | `02A1-02DF` | same sample as `$7A` and `$8E` |
| `$00` | `0955-097B` | code `$EF`, played whole by nothing |
| `$01` `$02` `$03` `$06` `$08` `$09` `$0C` `$21` `$28` `$3C` `$49` `$4D` `$55` `$B6` | see `m1/samples.csv` | instruments of the tunes that no tune plays |
| `$2C` `$2D` `$2F` `$E7` to `$EE` | blocks of 128 KB | the developers' test of the whole ROM, as B14 to B17 for ADPCM-B |
| `$E6` | `0000-0000` | empty record, allowed |

### Samples

Parts of the V ROMs that only these effects would play, so that the game never plays them (64,256 bytes, overlaps with played samples taken out) (C):

- whole samples: `01DD-01ED`, `0584-05A5`, `0621-0641`, `0800-082E`, `085C-0886`, `146B-1489`, and `148A-14A8` of the unused Lamella group;
- the ends of longer records whose beginning is played: `01FF`, `041E-042B`.

One sample has no record at all: **`152A-153E`** (5,376 bytes, 0.58 s as ADPCM-A). It decodes cleanly: a low sound around 170 Hz that dies away, like a drum or a bass note (measured, not listened to) (C for the place, I for the kind).
The other places without a record (`15F5-15FF`, `19FE-19FF`, `1DCE-1DFF`) are empty. All 14 real ADPCM-B samples are used by tunes. `$19`, the command for ADPCM-B effects, accepts no number in this game: its bitmap is empty (C).

### Other left-overs in the M1 ROM

- The text `ABCDEFGHOJKLMNOPQRSTU` at `$0FEDA`, behind the tunes: nothing reads it (C).
- `VoiceNumbersOld` (`$50C2`): an older table of ADPCM-B numbers, read only by a routine that nothing calls (`$07BA`) (C).
