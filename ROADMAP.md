# Roadmap

Levels: see [SKILL.md](SKILL.md). `done` only when the test holds in full.

| ROM | L0 | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|---|
| P (68000) | done | partial: data not typed | done: 23,889 instructions, no unresolved jump, 91.2 % seen in 27 MAME runs (20 forced), none outside the trace | not started | | | |
| M1 (Z80) | not started: driver "Ver 2.0a by MAKOTO", which the kit does not read yet | | | | | | |
| S1, C (graphics) | not started | | | | | | |
| V (samples) | not started | | | | | | |
| Neo Geo CD | waits for the owner's go | | | | | | |

## Left on purpose

Closed subjects and what remains in each, one line each (stop rule of SKILL.md).

- Steps 1 to 5 of the kit are done (2026-12-27). Next, on the owner's order: step 6.
- Trace: 2,110 instructions in 198 blocks never ran. 45 of their entries have no caller (library routines, the tools of docs/debug_switches.md,
  `$C840` and `$C95C` of the unused stage, objects such as `$4C64`). The rest are rare branches. The empty routines (`rts`) at
  `$CE2E`-`$CE5A`, `$5820`, `$A93C`, `$D85A` have no reference and stay as data.
- Until step 5, 15 number tables were read as code by the speculative pass (about 180 instructions): now `data` hints. The first count, 24,063, was too high.
- Hidden features: the Select button of the pause was read, not seen.
