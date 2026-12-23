# Build 634: Build 400's script stops writing into the archive, and the gate keeps a ledger of approved edits

**Short version.** The trap behind 630's red light is gone. Build 400's Key 2 scoreboard had the project folder's address built in and rewrote an archived timing log on every run. With the owner's approval, that one script was edited on 2026-12-23. The gate over builds 416..633 knows about the edit by its exact bytes, and passes.

`CLEAN GATE: 6679 / 6681 live checks, no unexplained red, 2 logged deviations (630, 507); real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4, Key 7.3 fault test 4/4, Key 7.4 fault test 4/4, Key 7.5 fault test 4/4, date-only rule faults 9/9 -> PASSED  (3063 s)`

## The edit

One file in a sealed build changed: `key2audit400/scripts/key2_scoreboard.py`.

- **It finds its own folder.** Imports and data come from wherever the script sits. A copy of the archive now reads itself, where before it reached into the project folder.
- **A check run writes nothing.** The timing log is written only when the script is given `--write-log`. So the 230-check runner can't overwrite it, even when it's started inside the project folder.

None of the 24 checks changed. The original is kept in `raw/key2_scoreboard_before_edit.txt` and the change in `raw/key2_scoreboard_edit.diff`. A live run in the project folder passed 24/24 and left the log alone, bytes and date.

## The ledger

507's check V25 wants builds 1–506 byte-identical to its own snapshot, so any edit there turns it red, approved or not. The gate now holds a ledger with one entry: the script's path, the SHA-256 507 recorded, and the SHA-256 after the edit. A changed file counts as approved only if both match. Any other bytes in that file, or a change in any file not on the ledger, stay a red light.

507's one red check is therefore logged with two named causes: the log's date (Build 633) and this edit. 630's is logged for the same reason as in 633. Both keep their true counts, so the total is two short of full.

The gate plants 633's faults again, plus a new one: the edited script with a single extra byte. Its nine rule checks all came out right.

## The rest of the run

- **Coverage:** 234 suites, with 633's own checker among them for the first time (13/13).
- **The log stays put.** The full 230-check runner, started inside the project folder, passes 230/230 and leaves the log alone, bytes and date. `scripts/verify634.py` runs that live. The gate's own list of files rewritten in its copy can't show this: the log and the script are both on it, because the planted faults change them and put them back.
- **One retry, the same one as in 633.** 585's live stop-and-resume test read 23/24 while sharing the machine, then 24/24 when run alone. Both results are kept in `raw/gate634/gate/`.

## Still loose

Two other scripts in Build 400, `e2_tax400.py` and `naive_key2_check.py`, also have the project folder's address built in. The 230-check runner doesn't start them, so they weren't part of this edit. Run by hand, from any copy, they would overwrite their own saved results in the project folder (`E2_tax.json`, `E2_tax.txt` and `P0_naive.txt`).

Folder: `approvededit634/`. `scripts/make_gate634.py` writes `scripts/clean_gate634.py` from 633's gate by literal replacements, each asserted and marked G634. `scripts/verify634.py` checks this build.
