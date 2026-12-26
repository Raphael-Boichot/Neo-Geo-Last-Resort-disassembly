# Intake of Last Resort

Written by `tools/intake.py`. SHA-1 of every input: `roms.sha1` (`make roms-check`). The dumps match the list of MAME (W).

## MVS cartridge (MAME `lresort`)

| ROM | Size | SHA-1 |
|---|---|---|
| `024-p1.p1` | 512 KB | `3a1817c427185ea1b44fe52f009c00b0a9007c85` |
| `024-s1.s1` | 128 KB | `9ec305007bdb356e9f8f279beae5e2bcb3f2cf7b` |
| `024-m1.m1` | 128 KB | `ab6c6ba7737e68d2420a0617719c6d4c89039c45` |
| `024-v1.v1` | 1024 KB | `e4609ecbcc1c820758f229da5145f51285b50555` |
| `024-v2.v2` | 1024 KB | `8cb7e8e69892b19d318978370dbc510d51b06a69` |
| `024-c1.c1` | 1024 KB | `8de2643a618272f8aa1c705363edb007f4a5f5b7` |
| `024-c2.c2` | 1024 KB | `d0c9c7a9dde9ce175fb243d33ec11fa719d0158c` |
| `024-c3.c3` | 512 KB | `bbe6141da28b0db7bf5cf321d69b7e613e2414d7` |
| `024-c4.c4` | 512 KB | `e916dec5bb5462eb9ae9711f08c7388937abb980` |

- Header: NGH `$0024`, backup RAM at `$108042`, soft DIPs Japan `$000188`, USA `$000188`, Europe `$000188`.
- Entries: USER $0083DE, PLAYER_START $008386, DEMO_END $008384, COIN_SOUND $00837A.
- The program is used up to `$07FE65`, then filled with `$FF`.
- Sound driver: Ver 2.0a by MAKOTO.03/04/05 to SK.

## To check

- nothing
