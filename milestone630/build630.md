# Build 630: milestone. Atlas 2.4, the 601–630 lootbox, and a clean gate over 416..629 with one honest red light

**Short version.** Thirty builds ran back to back. Every one of 601..629 passed its own exit gate: verifier at 0 FAIL with planted faults, name scan clean, harness self-test, Key 7.3, a clean `/tmp`, and 0 bytes and 0 timestamps changed in any earlier build. Across 601..629 the verifiers recorded **520 PASS, 0 FAIL**. This build closes the queue with four things:

- **`ATLAS_1_629.md`, version 2.4.** All 64 entries of 2.3 are carried word for word, with 19 new ones. Every new entry's pinned number is traced to its origin build's own report. The freshness table, the one table and Chapter VI are updated.
- **`LOOTBOX_630.md`.** Ten trophies, one row per build with its verifier count read from that build's own `raw/verify.txt`, what didn't land, and the handoff.
- **`scripts/clean_gate630.py`.** The master gate, widened to 416..629. Key 7.4 joins the core tier and its fault test, and every per-build verifier 601..627 runs live.
- **`raw/queue_log.txt`.** The queue's log: its start and the GATE PASS line of every build 601..629. This build's own exit-gate record is its `raw/exitgate.txt`.

Folder: `milestone630/`. Read-only deps: the whole archive. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. The gate's scratch went to `/tmp/b630_cg`, which the gate deleted itself. Nothing was committed.

## The clean gate (`scripts/clean_gate630.py`)

`scripts/make_gate630.py` writes the gate from 600's by literal replacements, each asserted and marked G630:
- the range goes to 629, and the scratch root becomes `/tmp/b630_cg`;
- Key 7.4 joins the core tier, and its `--fault-test` joins the fault-injection stage;
- the name scan covers 552..630;
- 594, 600, 628 and 629 run first in the early stage, because each one reads other builds' stored records;
- the era pattern takes the 6NN folders;
- the extended tier's folder pattern takes the 6NN folders too. My first draft missed this, and the gate would have skipped every 601..627 verifier. I caught it before the first run.
- A key referee whose only `[FAIL]` lines are its CPU-time checks passes as a logged timing deviation. That's the same rule the per-build gates used. In the final run no referee needed it: Key 7.3 went 322/322 and Key 7.4 went 417/417.

**The record (run 2):**

`CLEAN GATE: 6183 / 6184 live checks, SUITE FAILURES; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4, Key 7.3 fault test 4/4, Key 7.4 fault test 4/4 -> NOT PASSED  (3062 s)`

**It says NOT PASSED, and here is exactly why.** Of 229 suites, 228 pass. The one red is **507's verifier at 24/25**. Its check V25 demands that every file of builds 1–506 match 507's own snapshot, byte for byte and timestamp for timestamp. One file doesn't: `key2audit400/raw/scoreboard_verify.txt`. That's the timing log the Key 2 scoreboard rewrites, with fresh per-check timings, every time the Volume 4 runner starts. Here's what `scripts/drift630.py` found and stored in `raw/drift630.json`:
- the file was rewritten at **2026-12-22 02:24:03 UTC**;
- this queue started at **02:29:22 UTC**, so the rewrite came first;
- its size is unchanged (5,448 bytes);
- the queue's own start snapshot already holds exactly the current version.

So no build in 601..630 touched it. Every per-build exit gate checked 0 changes against that snapshot. The only way to turn 507 green would be to edit build 400 or 507, and earlier builds are off limits. **So it stays red in the record, and the 630 verifier accepts the gate only as a logged deviation.** It does that only while 507's V25 is the sole red light, `scoreboard_verify.txt` is its only flag, and the file still matches the queue-start version. A planted second red suite breaks the acceptance.

**Run 1 is kept too** (`raw/gate630_run1/`). The container restarted mid-queue and lost the Python packages gmpy2 and scipy. Six old verifiers (441, 492, 532, 533, 535, 589) died on imports or on their own missing scratch, and Key 7.3 counted 322 checks against the 320 that 600 had recorded. Those two extra checks are the name scans of `LOOTBOX_600.md` and `build600.md`, which didn't exist yet when 600's gate ran. I reinstalled the packages, set the Key 7.3 expectation to 322, and ran it again. Run 1 also left the real tree untouched and caught every fault.

## The atlas, version 2.4

The 19 new entries are II.19–II.25, III.19–III.24, IV.14–IV.15 and V.18–V.21, with tags PROVED or COMPUTER-ASSISTED only. The weight-54 total (11,000) is read from 626's batch ledger, and the τ₉₂ cone count (12,883) from 627's checkpoint. Chapter VI now asks about H_max(26), co-weight 13's last four leaves, τ₉₂, nine units at n = 78, and the leftover sweeps.

## Checks (verifier, `raw/verify.txt`)

- **The atlas:**
  - the 64 old entries are carried word for word;
  - the 19 new ones are well formed, with allowed tags and existing pointers;
  - all 16 pinned numbers sit both in their entry and in the origin report;
  - the weight-54 total is re-added from the ledger;
  - the freshness table, Chapter VI and the one table are updated.
- **The lootbox:** 29 rows, each equal to that build's verify.txt, all at 0 FAIL. The clean-gate line is quoted. The score is strict 5/7, workshop 6/7, with no 6/7 claim.
- **The clean gate:** the record as above, with the 507 deviation re-checked against the live file. Key 7.4 and every per-build verifier 601..629 are in the inner log.
- **Live:** Key 7.4's fault test catches 4/4.
- Every 601..629 exit gate says GATE PASS, the queue log has every GATE PASS line, and `/tmp` has no build scratch.
- **Planted faults:**
  - a lootbox count nudged by one;
  - IV.15 retagged MEASURED;
  - V.18's node count nudged;
  - a dead reproduce pointer;
  - a second red suite.

  Each one is rejected.

## Score

Strict **5/7**, workshop **6/7**, unchanged. **No 6/7 claim.**

## Honest tag table

| claim | status |
|---|---|
| every build 601..629 passed its exit gate, 520 PASS / 0 FAIL | COMPUTER-ASSISTED |
| clean gate: real tree untouched, all fault tests caught, 228 of 229 suites green | COMPUTER-ASSISTED |
| the one red suite (507 V25) flags a file rewritten before this queue began | COMPUTER-ASSISTED (timestamps and snapshots in `raw/drift630.json`) |
| the clean gate PASSED as its own rule states | **no**: NOT PASSED, accepted here only as a logged deviation |
| 6/7 | not claimed |
