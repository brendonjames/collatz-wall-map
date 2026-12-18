# Build 542: the clean gate reaches build 541. 2,996 live checks across 135 suites, the archive untouched to the byte and the timestamp, and four planted faults all caught

Folder: `cleangate542/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `cleangate503/` (`clean_gate503.py`, the base of the derivation), every folder 1–541 (hashed, copied, and gated on the copy), `v2release507/` (its gate fixes, which this build had to redo; see below), `reposync411/`, `harness294/`. The gate's output went to `/tmp/gate542out` first and was copied into `raw/gate542/` only after the post-gate re-hash. Nothing outside `cleangate542/` was written.

| file | what it does |
|---|---|
| `scripts/make_gate542.py` | Derives `clean_gate542.py` from the read-only `clean_gate503.py` by **21 anchored edits**, each marked G542. Every anchor must occur the stated number of times, or the script stops. |
| `scripts/clean_gate542.py` | The gate: `clean_gate542.py OUTDIR [MAXBUILD]`, default 541. It needs root for `unshare -m`. |
| `scripts/verify542.py` | 16 checks on the gate's own record. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `raw/gate542/` | The passing run, run 3: snapshot, the inner gate log, every suite's output, `inner.json`. |
| `raw/gate542_run1/` | The first run, kept: archive untouched, 8 suites red, all eight on the gate's side. |

---

## The short version

1. **The regex note was right.** 503's folder pattern `4\d\d|50\d` stops at 509. Every one of the 32 folders 510–541 was invisible to it. The pattern is now `4\d\d|5\d\d`, in both the prerequisite scan and the extended tier. V4 checks that all 32 ran.

2. **Result (run 3): 2,996 / 2,996 live checks, 135 suites, all PASS.** The run re-hashed **9,402 archive files** before and after: **0 changed, 0 new, 0 missing**, on SHA-256, size and mtime_ns. There is no new bytecode. The run took 636 s (COMPUTER-ASSISTED).

3. **Four fault injections, all caught** (inside the copy only):
   - a doctored verifier;
   - a doctored 432 raw file;
   - a doctored 478 certificate;
   - **new:** a 516 certificate log with UNSAT(86, 52) flipped to "found yes", which turns the Key 7.0 referee red (192/193).

   The comparer self-test catches a one-byte edit and a timestamp-only touch.

4. **The core tier gained two referees with `--full`:** Key 6.1 at 153/153 and Key 7.0 at 197/197.

## Why it took three runs, and what was fixed in the gate (never in the verifiers)

**Run 1 (`raw/gate542_run1/`): 3,360 / 3,394, NOT PASSED. The archive was untouched and all four injections were caught.** Its total was inflated by the same misreads: 531 alone counted 461 checks instead of 15. All eight reds were gate-side:

| red suite | cause |
|---|---|
| 526, 530, 531, 532, 533, 534 | **Counter misreads.** These verifiers print one `[PASS] …` line per check and write their `N PASS, M FAIL` summary only into `raw/verify.txt`. The gate took the last "a/b" in stdout, which can be a number inside a check label. 533 read as "1/8" from "1/8" in a hazard label, and 531 as "442/461" from a table. Every check in all six printed PASS. |
| 503 | Its own V12 asks that `/tmp/cg472` not exist, and the gate's prerequisite scan creates it. 507 had already found and fixed this in its own gate. 503's gate, which 542 is derived from as the queue asked, didn't have the fix. |
| 507 | Its V25 asks that every file of 1–506 still match 507's own pre-run snapshot. Inside a gate that's only true before any other suite has rewritten a chatty `raw/verify.txt` in the copy. |

**The fixes (G542):**
- A suite's count is now the summary line it wrote into `raw/verify.txt` during this run, when there is one; otherwise the old rule applies.
- The two gate-auditing verifiers, 507 then 503, run first, on the untouched copy.

Run 2 showed that 503's early run rewrites `cleangate503/raw/verify.txt`, which 507 hashes. So 507 goes first. I stopped run 2 at that point. It was mine, it had only touched the copy, and I removed its scratch folders.

**Run 3 is the passing run.** V9 regenerates `clean_gate542.py` from 503's gate byte for byte. V11 is a lethal control for the counter: the Key 7.0 `--full` log must read 197/197, and a copy with one check knocked down must read lower.

## Checks (`scripts/verify542.py`, 16/16)

| id | what |
|---|---|
| V1 | the gate's verdict line reads PASSED |
| V2 | all suites pass; the total is at least 2,350 |
| V3 | every per-build verifier 416–541 that exists ran live |
| V4 | the 32 folders 510–541 all ran |
| V5 | Key 6.1 153/153 and Key 7.0 197/197 in the core tier |
| V6–V7 | 0 changed / new / missing; 0 new bytecode |
| V8 | four injections caught, and the comparer self-test |
| V9 | byte-identical regeneration from 503's gate (21 edits) |
| V10 | 503's pattern matches none of 510–541 |
| V11 | the counter lethal |
| V12 | `/tmp/cg542` removed |
| V13 | the snapshot excluded this folder and covered the whole archive |
| V14–V16 | harness self-test, name scan, no bytecode |

## Claims

| claim | tag |
|---|---|
| 2,996/2,996 live checks, 135 suites, all PASS | COMPUTER-ASSISTED |
| Archive 1–541 untouched: 0 changed, 0 new, 0 missing over 9,402 files | COMPUTER-ASSISTED |
| Four fault injections caught | COMPUTER-ASSISTED |
| Run 1's eight reds are gate-side, and every check behind them printed PASS | COMPUTER-ASSISTED (`raw/gate542_run1/`) |
