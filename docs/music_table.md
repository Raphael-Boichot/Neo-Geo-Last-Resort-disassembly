# Tunes of the sound ROM

Written by `tools/music.py` (`make music`) from the M1 ROM; the format is explained in [music.md](music.md). No note is copied here.

"Asked by" says who requests the tune: `seen` = seen in a MAME run, `in the code` = found in the 68000 program.
The length is that of one pass, and "loops to" is the time where the tune starts again. Notes count one pass, tied notes left out.

| Code | Address | Asked by | Length | Ends with | Channels | FM notes | Drum hits | ADPCM-B notes | Instruments | Samples |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|
| `$20` | `$05533` | seen | 0 s | silence | none | 0 | 0 | 0 | 0 | 0 |
| `$25` | `$055A8` | seen | 148.6 s | loops to 10.6 s | FM 4, A 3, B | 444 | 964 | 34 | 4 | 9 |
| `$2B` | `$05B64` | seen | 151.3 s | loops to 8.0 s | FM 4, A 3, B | 1200 | 758 | 51 | 4 | 12 |
| `$2C` | `$06282` | seen | 112.8 s | loops to 7.5 s | FM 4, A 3, B | 1671 | 1488 | 60 | 6 | 17 |
| `$32` | `$06ACA` | seen | 87.6 s | loops to 9.7 s | FM 4, A 3, B | 874 | 855 | 58 | 2 | 8 |
| `$33` | `$071D5` | seen | 126.8 s | loops to 17.1 s | FM 4, A 3, B | 669 | 888 | 109 | 4 | 8 |
| `$34` | `$0796C` | seen | 75.8 s | loops to 1.2 s | FM 4, A 3, B | 1116 | 1208 | 45 | 6 | 19 |
| `$35` | `$08495` | seen | 3007.6 s | end of tune | FM 4, A 4, B | 1013 | 22129 | 62 | 5 | 13 |
| `$36` | `$09138` | seen | 15.0 s | end of tune | FM 4, B | 396 | 0 | 10 | 1 | 0 |
| `$37` | `$09440` | seen | 35.0 s | end of tune | FM 4, B | 50 | 0 | 5 | 5 | 0 |
| `$39` | `$092D4` | seen | 9.5 s | end of tune | FM 4, B | 52 | 0 | 6 | 1 | 0 |
| `$40` | `$098DB` | seen | 53.1 s | loops to 10.6 s | FM 4, A 3, B | 653 | 669 | 45 | 3 | 35 |
| `$41` | `$0A4E3` | seen | 59.2 s | loops to 11.3 s | FM 4, A 3, B | 802 | 670 | 73 | 3 | 28 |
| `$42` | `$0B522` | seen | 88.1 s | loops to 2.5 s | FM 4, A 3, B | 506 | 781 | 60 | 3 | 28 |
| `$43` | `$0C0A9` | seen | 26.5 s | loops to 0.0 s | FM 4, A 3, B | 707 | 283 | 30 | 2 | 17 |
| `$44` | `$0C855` | seen | 67.7 s | loops to 4.0 s | FM 4, A 3, B | 727 | 941 | 107 | 3 | 30 |
| `$45` | `$0DC91` | seen | 6.2 s | end of tune | FM 4, A 2, B | 132 | 26 | 9 | 1 | 5 |
| `$46` | `$0DE68` | seen | 7.9 s | starts tune `$35` | FM 4, A 3, B | 192 | 43 | 6 | 1 | 9 |
| `$4B` | `$10000` | nobody | 7.9 s | starts tune `$53` | FM 4, A 3, B | 192 | 43 | 6 | 1 | 9 |
| `$50` | `$102A2` | in the code | 36.5 s | end of tune | FM 4, B | 50 | 0 | 5 | 5 | 0 |
| `$51` | `$1074D` | in the code | 17.8 s | end of tune | FM 4, B | 396 | 0 | 10 | 1 | 0 |
| `$52` | `$108E9` | in the code | 10.5 s | end of tune | FM 4, B | 52 | 0 | 7 | 1 | 0 |
| `$53` | `$10A5D` | nobody | 3007.6 s | end of tune | FM 4, A 4, B | 1013 | 22129 | 62 | 5 | 13 |
| `$55` | `$0E10A` | seen | 21.5 s | loops to 0.2 s | FM 4, A 3, B | 167 | 72 | 23 | 2 | 7 |
| `$5F` | `$0E4E0` | seen | 7.1 s | end of tune | FM 4 | 144 | 0 | 0 | 2 | 0 |

## Bytes that no tune reads

The tunes read 43,253 different bytes from `$3494`. The rest of the ROM is:

- 12 endings of 4 bytes (a rest and "end of tune") behind a jump, that the player never reaches
- `$03494-$0445C`: 05 98 34 01 80 9f 44 02 02 9f 78 02 1e 78 02 1d
- `$09B06-$09B06`: empty ($42)
- `$09C7D-$09C7D`: empty ($42)
- `$09D38-$09D38`: empty ($40)
- `$09DF3-$09DF3`: empty ($42)
- `$0A003-$0A003`: empty ($42)
- `$0A1A8-$0A1A8`: empty ($42)
- `$0A34D-$0A34D`: empty ($40)
- `$0A4E2-$0A4E2`: empty ($40)
- `$0A735-$0A735`: empty ($42)
- `$0AB17-$0AB17`: empty ($42)
- `$0AC54-$0AC54`: empty ($40)
- `$0AD12-$0AD12`: empty ($42)
- `$0AF61-$0AF61`: empty ($42)
- `$0B0B6-$0B0B6`: empty ($42)
- `$0B2F4-$0B2F4`: empty ($40)
- `$0B521-$0B521`: empty ($42)
- `$0B76D-$0B76D`: empty ($42)
- `$0B887-$0B887`: empty ($42)
- `$0BAA2-$0BAA2`: empty ($42)
- `$0BB6B-$0BB6B`: empty ($42)
- `$0BC6F-$0BC6F`: empty ($42)
- `$0BD33-$0BD33`: empty ($42)
- `$0BF7C-$0BF7C`: empty ($42)
- `$0C0A8-$0C0A8`: empty ($42)
- `$0CC34-$0CC34`: empty ($42)
- `$0D008-$0D008`: empty ($42)
- `$0D23F-$0D23F`: empty ($42)
- `$0D3EC-$0D3EC`: empty ($42)
- `$0D599-$0D599`: empty ($42)
- `$0D660-$0D660`: empty ($42)
- `$0DA29-$0DA29`: empty ($42)
- `$0DC90-$0DC90`: empty ($42)
- `$0DD54-$0DD54`: empty ($40)
- `$0E779-$0FED9`: empty ($00)
- `$0FEDA-$0FEEE`: the text `ABCDEFGHOJKLMNOPQRSTU`
- `$0FEEF-$0FFFF`: empty ($FF)
- `$11700-$1FFFF`: empty ($FF)
