# Format of the tunes

Read in the driver (`m1/m1.asm`) and checked by `tools/music.py`, which walks every tune to its end without meeting a byte that the format does not allow (C). The tunes are listed in [music_table.md](music_table.md).

## Header of a tune

`MusicTable` (`$33D4`) gives the address of each code from `$20` on. `MusicBanks` (`$2B40`) says if the tune is in the second position of the ROM windows: addresses `$8000` and up are then `$8000` further in the ROM.

| Offset | Size | Content |
|---|---|---|
| 0 | 1 | first byte, not used by the walk |
| 1 | 11 words | address of each track: 4 FM, 6 ADPCM-A, 1 ADPCM-B |
| 23 | 1 | tempo: timer B of the YM2610, one tick = (256 - tempo) x 288 microseconds |
| 24 | 3 | level of the FM, ADPCM-A and ADPCM-B tracks |
| 27 | 11 x 2 | for each track: bit 0 = the track is on |

## Bytes of a track

- `$00` to `$30`: a length in ticks (after `$00` the length is the next byte), then a level byte and a note byte. Bit 6 of the level byte = rest, bit 7 = new note, neither = the note goes on (tied).
- `$31` to `$5F`: the commands below.
- `$80` and up: choice of the instrument, followed by up to three bytes with bit 7 set. On the ADPCM-A tracks the note is the number of a record of `EffectBank18`.

"Used" = found on a track of a tune of this game.

| Byte | Command | Bytes that follow | Used |
|---|---|---:|---|
| `$31` | repeat | 1 | yes |
| `$32` | repeat | 1 | yes |
| `$33` | tempo | 1 | yes |
| `$34` | end of repeat | 0 | yes |
| `$35` | call | 2 | yes |
| `$36` | return | 0 | yes |
| `$37` | timer A | 2 |  |
| `$38` | end of repeat | 0 | yes |
| `$39` | jump | 2 | yes |
| `$3A` | transpose | 1 |  |
| `$3B` | ADPCM-A effect | 1 |  |
| `$3D` | gate | 1 | yes |
| `$3F` | fade | 1 | yes |
| `$40` | end of tune | 0 | yes |
| `$41` | halt | 0 |  |
| `$42` | restart track | 0 | yes |
| `$43` | ADPCM-B effect | 1 |  |
| `$44` | side | 1 | yes |
| `$45` | clear $FC41 | 0 |  |
| `$46` | ADPCM-B sample | 1 | yes |
| `$47` | other tune | 1 | yes |
| `$4B` | ADPCM-B vibrato | 8 |  |
| `$4C` | ADPCM-B vibrato on | 1 |  |
| `$4D` | clear effect channels | 0 |  |
| `$4E` | LFO | 1 | yes |
| `$4F` | vibrato off | 1 |  |
| `$50` | chip register | 2 |  |
| `$51` | SSG mixer | 1 |  |
| `$52` | ADPCM-B vibrato on, effects | 1 |  |
| `$53` | SSG envelope | 3 |  |
| `$54` | SSG effect | 1 |  |
| `$55` | end of SSG effect | 0 |  |
| `$56` | volume | 1 |  |
| `$57` | ADPCM-B volume slide | 5 |  |
| `$58` | ADPCM-B mode | 1 |  |
| `$59` | stop ADPCM-B | 0 |  |
| `$5A` | end of small sequence | 0 |  |
| `$5B` | ADPCM-B slide on | 1 |  |
| `$5C` | ADPCM-B slide on, effects | 1 |  |
| `$5D` | ADPCM-B vibrato on, effects | 1 |  |
| `$5E` | fade speed | 1 |  |
| `$5F` | SSG slide | 1 |  |
