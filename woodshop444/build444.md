# Build 444 — woodshop444: master gate, Master Brief 278–444, and the loot box

Folder: `woodshop444/`. Read-only deps: every folder from 278 to 443. One authorized new file outside this folder: `harness294/MASTER_BRIEF_278_444.md`. `MASTER_BRIEF_278_410.md` is untouched.

Scripts:
- `scripts/namescan444.py`: the name audit.
- `scripts/gate444.py`: the master verifier gate.
- `scripts/verify444.py`: this build's verifier.

## The short version

1. **P0, name audit: clean.** `namescan411.py` was run on all 36 new reports (`build412.md` … `build444.md`, `KEY4_SPEC.md`, `LOOTBOX_444.md`, `MASTER_BRIEF_278_444.md`). **0 hits** (`raw/P0_namescan.txt`).
2. **E1, master verifier gate: 721 / 721 checks across 33 suites, PASSED** (`raw/E1_gate.txt`, per-suite logs in `raw/gate/`).
   - **The queue's core gate: 383 / 383.**
     - The seven Volume 4 suites give 230.
     - `key3_round1` gives 27, `key3_round2` 30 and `key3_round3` 30.
     - `key3_round4` (415) gives 29, and `key4_arena --verify` (419) gives 37.
   - **Extended tier: every per-build verifier from 416 to 443, run live: 27 suites, 338 / 338.** Each build's archived `raw/verify.txt` is restored byte for byte after its live run, and the live outputs sit in `raw/gate/`.
   - **Side effect, stated plainly.** Some suites rewrite their own log files whenever they run. The same scripts regenerate them, the same checks pass, and only the timing fields can differ:
     - in folders up to 414: `key2audit400/raw/scoreboard_verify.txt` (a baseline suite, as at Build 411) and five logs in `key3lca414/raw/` (`harness`, `namescan`, `lca_B32`, `lca_B32P`, `lca_B52`, from `key3_round3.py --verify`);
     - in this mill: `coweight12_422/raw/E1_raysieve_3144960.json`, `pairchain432/raw/P0_kernel.txt` and `tankdisp435/raw/{P0_analysis, E2_lookahead}.txt`.
     No bytecode was written anywhere, and no report or script outside `woodshop444/` changed.
   - Honest footnote: `key4_arena` has a wall-clock check (A37: core referee under 2 s). In a separate cold first run on the network mount it took 2.40 s (36/37). Warm re-runs pass 37/37 in 0.13–0.93 s. The gate allows one warm re-run for that timer only, and keeps the cold log if it happens.
3. **E2, the documents.**
   - `harness294/MASTER_BRIEF_278_444.md` carries 278–410 forward verbatim. It adds **section 9** for Builds 411–444: one catalog line per build, the benchmark upgrades, the Audit 269 placement, the executable state, and the folder map.
   - `woodshop444/LOOTBOX_444.md` is the 2-page, 3-minute summary in five boxes.

## Controls
- **Gate fault injection.** A doctored copy of one suite's output (a single PASS turned to FAIL) must make the gate parser fail. Checked in `verify444.py`.
- **Name audit fault injection.** A scratch report containing a forbidden eponym must be flagged by `namescan411.py`. Checked in `verify444.py`, using a temporary file only.
- `harness294/blindspot_harness.py --selftest`: SELFTEST PASSED (`raw/CTRL_harness_selftest.txt`).
- **Archive safety.** A sweep for `__pycache__` or `.pyc` newer than this mill's start finds nothing. The one incident of the run (a cache file written into `closeddrip392/scripts/` during Build 439) was deleted the same session.

## Claim tags
| claim | tag |
|---|---|
| 721 / 721 live checks, 33 suites | COMPUTER-ASSISTED (re-runnable: `python3 -I -B woodshop444/scripts/gate444.py OUT`) |
| 0 eponym hits on 36 reports | COMPUTER-ASSISTED |
| the brief and the loot box summarise the builds' own tags; nothing re-graded | — |
