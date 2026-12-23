# Build 633: the clean gate learns the difference between a wrong date and a wrong byte

**Short version.** The gate over builds 416..632 passes, with two red lights it can now explain. Both come from one harmless timing log. Nothing in builds 1–632 was edited to get there.

`CLEAN GATE: 6665 / 6667 live checks, no unexplained red, 2 logged deviations (630, 507); real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4, Key 7.3 fault test 4/4, Key 7.4 fault test 4/4, Key 7.5 fault test 4/4, date-only rule faults 8/8 -> PASSED  (2745 s)`

## What happened to the log

`key2audit400/raw/scoreboard_verify.txt` is the timing log the Key 2 scoreboard writes. Its script has the project folder's address built in, so running the 230-check runner from *any* copy of the archive writes into the real one. On 2026-12-22 at 02:24:03 UTC the GitHub sync did exactly that. Only timings changed, but 630's gate went red on it (507's check V25).

The original was then put back from 507's own zip. Its SHA-256 matches what 507 and 600 recorded. Its date doesn't: the project folder stamps a file with the time it was saved and ignores any date you set. That left two lights that no honest repair of the file could turn green:

- **507, V25.** It wants bytes *and* dates identical to its own snapshot. The bytes are right, the date is wrong.
- **630, the gate-record check.** It excused 507's red light only while the *rewritten* log was in place. With the original back, that excuse is out of date.

## The two rules

507 can't tell the two cases apart by itself. Its V25 line reads the same for a wrong date as for a wrong byte. So the gate re-hashes 507's whole snapshot on its own, before any suite runs.

**Date only (507).** The red light is logged instead of failing the gate only if all of these hold:
- V25 is the only failing check, and the count is exactly one short;
- no file in 507's snapshot is missing;
- every file that moved has the recorded SHA-256 and size;
- the files V25 names are the ones the gate found.

**Outdated excuse (630).** The red light is logged only if all of these hold:
- the gate-record check is the only failing one;
- 630's stored record is the one it describes: 507's V25 the only red suite, this log its only flag, tree untouched, every fault caught;
- the log now holds the SHA-256 that 507's and 600's snapshots both recorded.

A logged deviation keeps its true count. That's why the total is two short of full instead of being rounded up, and why the verdict line names both builds.

**What the date rule gives up.** It covers every file in 507's snapshot, not just this log. If some other file there is ever re-saved with identical contents, the gate will log it by name and pass. The date rule doesn't reach the gate's own before-and-after check of the real archive, which still demands 0 bytes and 0 timestamps changed.

## Making the rules fail on purpose

Eight checks run inside the gate, on the scratch copy, and all eight came out right: seven planted faults, plus one check that the copy was put back exactly.

- one digit of one timing changed, same file size, with 507 run live: rejected, contents changed;
- the log holding neither recorded version: 630's rule rejects it;
- the log deleted: rejected, missing;
- a second failing check in 507, and one in 630: both rejected;
- V25 naming a file the gate didn't find: rejected;
- a second red suite in 630's stored record: rejected.

## The rest of the run

- **Coverage:** 233 suites. Builds 631 and 632 and the Key 7.5 referee (415/415, planted faults 4/4) are in the gate for the first time.
- **One retry.** 585 read 23/24 while sharing the machine with two other verifiers, then 24/24 when run alone. The failing line was its live stop-and-resume test, which depends on timing. The gate has allowed one solo re-run since 594, and both results are kept in `raw/gate633/gate/`.
- **Expected counts:** the defaults for Key 7.3 and 7.4 are now the 322 and 417 that 630 recorded.

## Still loose

The Key 2 scoreboard still has the project folder's address built in. Running `reposync411/scripts/run_all_verifiers411.sh` outside a gate, even from a separate copy, will overwrite the log again. The new gate would then go red, because the contents would no longer match. Inside the gate it's safe, since the scratch copy stands in for the project folder.

Folder: `dategate633/`. `scripts/make_gate633.py` writes `scripts/clean_gate633.py` from 630's gate by literal replacements, each asserted and marked G633. `scripts/verify633.py` checks this build. Nothing was committed.
