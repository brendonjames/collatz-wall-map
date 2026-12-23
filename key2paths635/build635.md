# Build 635: the last two Build 400 scripts stop writing into the archive

**Short version.** Build 634 fixed one Build 400 script that rewrote archived files from any copy. Two more had the same address built in: `e2_tax400.py` and `naive_key2_check.py`. With the owner's approval, both were edited the same way on 2026-12-23. No script in Build 400 has the project folder's address in it any more, and the gate over builds 416..634 passes with all three edits on its ledger.

`CLEAN GATE: 6698 / 6700 live checks, no unexplained red, 2 logged deviations (630, 507); real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4, Key 7.3 fault test 4/4, Key 7.4 fault test 4/4, Key 7.5 fault test 4/4, date-only rule faults 9/9 -> PASSED  (2975 s)`

## The edits

- **Each script finds its own folder**, so a copy of the archive reads and writes only itself.
- **A plain run saves nothing.** Results are saved only with `--write-log`. `e2_tax400.py` still takes its optional depth number, with or without that flag.

The math is unchanged. Both scripts print their archived results again, timings aside, and `E2_tax.json` came out byte-identical when saved in a scratch copy. The originals and the diffs are in `raw/`.

## The gate

The ledger now has three entries, each with the SHA-256 that 507 recorded and the SHA-256 after the edit. The extra-byte fault is planted in each of the three files in turn, and each one is rejected. 507's one red check is logged with four files named: the timing log (date only) and the three edited scripts (exact approved bytes). 630's is logged for the same reason as in 633. Both keep their true counts.

235 suites ran, with 634's checker among them for the first time (18/18). 585's live stop-and-resume test again read 23/24 while sharing the machine and 24/24 when run alone, the same as in 633's and 634's gates. Both results are kept in `raw/gate635/gate/`.

Folder: `key2paths635/`. `scripts/make_gate635.py` writes `scripts/clean_gate635.py` from 634's gate by literal replacements, each asserted and marked G635. `scripts/verify635.py` checks this build.
