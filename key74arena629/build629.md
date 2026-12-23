# Build 629: Key 7.4. The referee grows layer 9 for 601..628, keeps Key 7.3 whole, and catches four new lethal faults

**Short version.** `key74_arena.py` imports Key 7.3 read-only, which imports 7.2 and so on down. It re-runs every check those layers make. Then it adds **layer 9**, for the queue's new facts:

- K74-TAU: τ₉₀ = τ₉₁ = 56 (602) and 627's checkpoint, with the witnesses re-derived on the coin rule;
- K74-WT54: the weight-54 chain 577 → 578 → 610 → 615 → 626, as one contiguous checkpoint;
- K74-SEVEN: the seven-bit census and the E/F positive control;
- K74-K25: the K = 25 cover over six builds;
- K74-LAT: κ assembled from 622's caps and 600's;
- K74-REACH: the r = 8 reach polynomials and the mirror law;
- K74-W4: three-bit weight 4;
- K74-V / K74-G: the verifier and exit-gate record of every build 601..628.

Four new lethal mutations run in place. Each must be caught by the check it targets, and all four are. Key 7.3's own wall-clock check is replaced by one timing of the whole run, K74-TIME. The referee writes nothing anywhere. (COMPUTER-ASSISTED)

Folder: `key74arena629/`. Read-only deps:
- `milestone600/` (Key 7.3), and through it Keys 6.0..7.2
- every build 601..628 (raw records only)
- `reposync411/` and `harness294/`

Nothing in C. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/key74_arena.py` | The referee. Usage: `--verify`, `--verify --full` (adds the harness self-test, a name scan of every .md in 601..629 and a .pyc scan), `--fault-test`. |
| `scripts/verify629.py` | Verifier. |
| `raw/K74_full.txt` | The `--verify --full` transcript. |
| `raw/K74_faults.txt` | The `--fault-test` transcript. |
| `raw/K74_count.json` | The pass count that 630's clean gate expects. |
| `raw/K74_deviations.txt` | Every wall-clock failure, with its text, or "none". |

## The four lethal faults

| tag | what is planted | what catches it |
|---|---|---|
| K74-L1 | one middle batch dropped from the weight-54 chain | the contiguity check |
| K74-L2 | a 616 root listed twice | the K = 25 cover's duplicate test |
| K74-L3 | one r = 8 reach coefficient nudged by 1 | the polynomial no longer meets its stored counts |
| K74-L4 | an o = 1 census line with its smallest 2-exponent moved to 3 | the re-sum and the mod 8 pin |

## About the clock checks

The inherited Key 7.1 layer has a CPU-time check (K71-TIME, under 1.5 s), and on this shared box it reads about 2 s. That's a speed check, not a correctness check. So the verifier counts a `[FAIL]` line against the referee unless it's a K7x-TIME line, and it writes every such line, word for word, to `raw/K74_deviations.txt`. Nothing is hidden. The per-build exit gates used the same rule all queue long.

## Honest tag table

| claim | status |
|---|---|
| Key 7.4 `--verify --full` passes every correctness check (count in `raw/K74_count.json`) | COMPUTER-ASSISTED |
| the four lethal faults are caught by the checks they target | COMPUTER-ASSISTED |
| the referee writes nothing (every file outside this build is unchanged in size and mtime across both runs) | COMPUTER-ASSISTED |
| score | strict 5/7, workshop 6/7, unchanged; no 6/7 claim |
