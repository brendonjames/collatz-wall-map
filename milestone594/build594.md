# Build 594: milestone. The clean gate over 416..593, ATLAS 1–593, and the lootbox

**Short version: the queue is closed. All thirty builds, 565 through 594, passed their exit gates in order. Then the master gate re-ran the whole executable record live: every per-build verifier from 416 to 593 (177 per-build suites), all eleven Key referees up through Key 7.2, the atlas checker, the Volume 4 suites, and a name scan of all 45 markdown files in 552..594. That came to 4,687 live checks, all green, all run on a scratch copy bound over the project path inside a private mount namespace. Afterwards the real tree was hashed again file by file: 0 bytes and 0 timestamps changed, 0 files new, 0 missing. Four doctored archive files turned their suites red, the comparer caught a one-byte edit and a timestamp-only touch, and the Key 7.2 fault test caught 4/4. ATLAS 1–593 carries all 55 earlier theorem entries word for word, adds 14, and updates the open-sentence chapter. The score stays at strict 5/7, workshop 6/7, and there is no 6/7 claim.**

Verifier: `raw/verify.txt` (0 FAIL). Gate record: `raw/gate594/` (`E2_clean_gate.txt` is the summary, `gate/` holds every suite's output). Queue log: `raw/queue_log.txt`.

Folder: `milestone594/`. Read-only deps: the whole archive (the gate reads all of it), `milestone551/` (the gate, atlas and Key 7.1 it derives from). Nothing outside this folder was written. The gate's scratch lived in `/tmp/b594_cg` and was deleted, along with every other `/tmp` entry it made.

| file | what it is |
|---|---|
| `scripts/make_gate594.py` | Writes `clean_gate594.py` from 551's gate by anchored text replacements, each one marked G594. |
| `scripts/clean_gate594.py` | The gate. |
| `scripts/make_atlas594.py` | Writes `ATLAS_1_593.md` from `ATLAS_1_550.md` by anchored edits. |
| `scripts/make_lootbox594.py` | Writes `LOOTBOX_594.md`. Check counts are read from each build's own `verify.txt`, and the gate line from the gate record. |
| `scripts/verify594.py` | Checks the gate record, the atlas, the lootbox, the queue log and /tmp hygiene. |
| `ATLAS_1_593.md`, `LOOTBOX_594.md` | The deliverables. |
| `raw/gate594/` | The passing gate (run 3). |
| `raw/gate594_run1/`, `raw/gate594_run1_console.txt` | The first gate run, kept as found: 4,713 / 4,716, real tree untouched, faults 4/4. |

---

## How the gate keeps the archive untouched

Same design as 472 → 503 → 542 → 551:

- **A.** Hash every file outside `milestone594/` (SHA-256, size, mtime_ns).
- **B.** Copy the whole tree to `/tmp/b594_cg/pf` with 32 parallel readers, then confirm the copy is byte-identical to the snapshot.
- **C.** Run every suite inside `unshare -m`, with the copy bind-mounted over the project path, so even absolute paths and `raw/verify.txt` rewrites land in the copy.
- **D.** Hash the real tree again and compare.
- **E.** Fault injection on the copy only.

`unshare -m` worked directly here, since the container runs as root, so the `unshare -rm` fallback wasn't needed.

## What run 1 taught (and what changed, all marked G594)

Run 1 came back at 4,713 / 4,716. The real tree was untouched and all faults were caught, but four suites were red. None of the four was a broken result. Each one needed something from its own era:

1. **528** calls a prebuilt `/tmp/sieve528`. Earlier gates found it lying around in `/tmp`, but this session's `/tmp` started clean. The gate now builds it from `sevenbitw3_528/scripts/sieve528.c`, and the regression against 486's archived output matches line for line.
2. **543** checks that every brief except its own is in the 542 snapshot. That stopped being true the moment 551 added its own brief.
3. **551** checks that nothing new exists outside 544–551 since its own gate. That stopped being true the moment 552 started, and again when uploads and a wheel file landed at the top level.
4. **585**'s live resume test (a capped run, then a resumed run, with the node totals adding up) tripped under the gate's 3-way parallel load. It passes when run alone.

The fixes:

- **The era stage.** Before the main stage, on the untouched copy, the gate moves everything newer than 551's own snapshot aside inside the scratch area: the 43 later build folders and 11 loose files. It then runs 551 against the archive exactly as it stood at 551's gate. For 543 it also hides the 551 brief. Then it moves everything back and checks the count. Result: 551 17/17, 543 18/18. The real tree isn't involved at any point, because all the renames happen inside `/tmp/b594_cg`.
- **The early stage** now also runs 592 and 593 on the untouched copy, because both read other builds' `verify.txt` files, which the extended tier rewrites in the copy.
- **One serial re-run** for any suite that fails in the pool. Both results are recorded, and the re-run's verdict stands. In run 3: one suite, 585, went 23/24 in the pool (its live capped-then-resumed search) and 24/24 on the serial re-run.
- **Prerequisites:** `/tmp/b575_w/leafjoin575.so` (575) and `/tmp/sieve528` (528) are built, and the scratch-dir scan stops at 564, because the queue's own verifiers make and clean their own `/tmp/bN_*`.
- **Hygiene:** every `/tmp` entry the gate creates is removed at the end. That was 132 entries in run 3, with 0 left.

Run 2 was aborted inside its era stage once 551 showed the loose top-level files. Nothing had run in the main stage, and its scratch was deleted by hand.

## The run-3 numbers

| tier | suites | checks |
|---|---|---|
| `Volume 4 seven suites` | 1 | 230 / 230 |
| `key3ghost412/scripts/key3_round1.py --verify` | 1 | 27 / 27 |
| `key3wave413/scripts/key3_round2.py --verify` | 1 | 30 / 30 |
| `key3lca414/scripts/key3_round3.py --verify` | 1 | 30 / 30 |
| `key3golden415/scripts/key3_round4.py --verify` | 1 | 29 / 29 |
| `key4synthesis419/scripts/key4_arena.py --verify` | 1 | 37 / 37 |
| `key5arena450/scripts/key5_arena.py --verify --full` | 1 | 58 / 58 |
| `key6milestone500/scripts/key6_arena.py --verify --full` | 1 | 122 / 122 |
| `key61arena513/scripts/key61_arena.py --verify --full` | 1 | 153 / 153 |
| `key7arena521/scripts/key7_arena.py --verify --full` | 1 | 197 / 197 |
| `milestone551/scripts/key71_arena.py --verify --full` | 1 | 222 / 222 |
| `milestone551/scripts/atlas_verify551.py` | 1 | 129 / 129 |
| `key72arena593/scripts/key72_arena.py --verify --full` | 1 | 288 / 288 |
| `namescan411 over 45 .md files in 552..594` | 1 | 45 / 45 |
| per-build verifiers 416..593 (early, era and extended stages) | 177 | 3,090 / 3,090 |
| **total** | **191** | **4,687 / 4,687** |

**`CLEAN GATE: 4687 / 4687 live checks, all suites pass; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4 -> PASSED  (2346 s)`**

## ATLAS 1–593 and the lootbox

- `ATLAS_1_593.md` is version 2.2. All 55 theorem entries of version 2.1 (Chapters I–V) are carried word for word. It adds 14 entries (II.12–II.16, III.13–III.16, IV.11–IV.12, V.13–V.15), six freshness rows, rewrites of VI.4, VI.7, VI.9, VI.10 and VI.11 where the queue moved them, and the new open sentences VI.12 (τ_90) and VI.13 (leftover sweeps). The verifier checks the word-for-word carry, that every pointer exists, and twelve pinned numbers against their origin reports.
- `LOOTBOX_594.md` has the eight trophies, a row per build with its own verifier count (537 PASS, 0 FAIL across 565..593), the gate line, the score and the handoff list.

## Honest tag table

| claim | status |
|---|---|
| 4,687 live checks across 416..593 + referees, all green | COMPUTER-ASSISTED (gate run 3) |
| real tree untouched (0 bytes, 0 timestamps) | COMPUTER-ASSISTED (SHA-256 + mtime_ns, before/after) |
| 4/4 archive faults caught, comparer self-test OK, Key 7.2 fault test 4/4 | COMPUTER-ASSISTED |
| score strict 5/7, workshop 6/7 | unchanged; no 6/7 claim |
| Lock 5a, Lock 5b all-K laws; the empty cell | OPEN |
