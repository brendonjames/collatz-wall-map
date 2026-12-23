# Build 612: seven-bit stage C, tranche 2: 9 more slices dead, 27 of 136 in all

**Short version.** I picked stage C up at slice 18, where 611 stopped, and ran the same engine on the same driver. Slices 18 to 26 are all dead. Those are the pairs (f, g) = (2, 5) through (2, 13). **27 of the 136 stage-C slices are now dead (COMPUTER-ASSISTED). The other 109 are OPEN.** None of the nine slices let a single state past 241, so this tranche never needed the cheap teeth.

The brief asked for all 136. That didn't fit. One slice costs 4.5 to 5.5 minutes on two threads, because the L = 120 weight-54 push holds the other two cores. So a 48-minute tranche covers nine slices. Finishing stage C at this rate is about 9 more hours of two-thread time, or about 5 on four threads (MEASURED rate, extrapolated). Stage D (three free bits, 680 slices) would be about 5 times that again with this engine, and that's why 613 needs the dedicated low-dimension sieve the brief describes.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `sevenbitC2_612/`. Read-only deps:
- `sevenbitC1_611/` (its 18 slices, its driver and its plant script)
- `sevenbitw3_581/` (sieve)
- `reposync411/`, `harness294/`

C ran only in `/tmp/b612_w` and `/tmp/b612_verify`, both deleted before the gate. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/sieve612.c` | Byte copy of 581's sieve. |
| `scripts/stageC612.py` | 611's driver. Only the first docstring line differs, and the verifier checks that. |
| `scripts/plants612.py` | Byte copy of 611's plant control. |
| `scripts/verify612.py` | 611's verifier. The ledger is 611's 18 slices joined to this build's 9. |
| `raw/stageC.jsonl` | Slices 18 to 26, one JSON line each. |
| `raw/E1_stageC_log.txt` | Run log. The run was stopped mid-slice-27, and that partial slice isn't counted. |
| `raw/CTRL_plants612.txt` | Lethal control, 7 of 7 both ways. |
| `raw/A.json` | Done and open slices. |

## Slices in this tranche

| slice | (f, g) | E | MASK | CP | states past 241 | time (s) |
|---|---|---|---|---|---|---|
| 18 | (2, 5) | 37 | 18 | 0 | 0 | 284 |
| 19 | (2, 6) | 69 | 4 | 0 | 0 | 324 |
| 20 | (2, 7) | 133 | 18 | 0 | 0 | 316 |
| 21 | (2, 8) | 261 | 4 | 0 | 0 | 303 |
| 22 | (2, 9) | 517 | 18 | 0 | 0 | 273 |
| 23 | (2, 10) | 1029 | 4 | 0 | 0 | 275 |
| 24 | (2, 11) | 2053 | 18 | 0 | 0 | 281 |
| 25 | (2, 12) | 4101 | 4 | 0 | 0 | 336 |
| 26 | (2, 13) | 8197 | 18 | 0 | 0 | 294 |

The MASK flips between 18 and 4 with the parity of g. MASK 18 means free odd counts 1 or 4; MASK 4 means exactly 2. That's the mod-3 pin at work: q, the number of odd bits among f and g, is 0 or 1 here, and the free odd count n has to bring q + n to 2 or 5. Every slice of the f = 2 row has E ≡ 5 mod 8. So o₃ = 1, exactly one odd trit, and the cells are even pairs (CP = 0).

So far, the only slice that ever got anything past 241 is (1, 10), in 611. Across 27 slices that's 9 states, and 286721 killed all of them.

## Honest tag table

| claim | status |
|---|---|
| stage C slices 0 to 26 (611 + 612) have no solution with a ≥ 1 | COMPUTER-ASSISTED |
| stage C slices 27 to 135 | OPEN |
| seven-bit weight 3, a ≥ 1, globally | OPEN |
| rest of stage C about 5 h on four threads | MEASURED rate, extrapolated |
