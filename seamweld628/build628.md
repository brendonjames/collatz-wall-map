# Build 628: the seam weld over 592..627. One exact auditor, eleven sections, and faults planted in a copy of the archive

**Short version.** 592's auditor covered 552..591. This build writes its successor, `seamweld628.py`. It's one self-contained file that re-derives the load-bearing facts of Builds 592..627 with Python integers and Fractions only. It reads the archive and never writes to it. Run over the live archive, every one of its eleven sections passes. The verifier then builds a scratch copy of the archive: symlinks to every build, plus a tampered copy of one build at a time. It plants three faults there, and the auditor catches each one in the section it belongs to. (COMPUTER-ASSISTED)

Folder: `seamweld628/`. Read-only deps: every build 592..627 (raw records only), `reposync411/`, `harness294/`. Nothing in C. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. The scratch overlay lived in `/tmp/b628_verify` and is deleted. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/seamweld628.py` | The auditor. |
| `scripts/verify628.py` | Runs the auditor, then the overlay faults. |
| `raw/E1_seamweld628.txt` | The auditor's own log over the live archive, with the section-by-section count. |

## The eleven sections

1. **τ ladder witnesses (602, 627).** The coin-rule digits are re-derived, then the weight and the exact free run are checked in fresh big integers.
2. **The weight-54 chain 549 → 577 → 578 → 610 → 615 → 626.** One contiguous checkpoint: every batch cleared at 54, and the running total re-added.
3. **Seven-bit weight 3 (611..614).** The 57-solution census re-summed, the stage split, and the E/F positive controls.
4. **The K = 25 half tube (536, 587, 599, 616, 617, 618).** One cover of the 4,255 roots with no root twice, the exact weight-25 total, and the maximum 279.
5. **Negative decade 17 (619).** Every slice histogram sums to its cell count, with 0 overflow and Tmax equal to the top entry.
6. **w_min(2ⁿ) (586, 598, 620).** The ledgers cover every first term once, and every witness re-sums to 2ⁿ.
7. **Rung 3a pieces (600, 622).** κ is assembled again from the stored caps.
8. **Eight-term reach (623).** The polynomials are checked against their stored counts, along with the mirror law and a fresh brute force at n = 8.
9. **Cycles (589, 624).** Every slice line is parsed and checked for exact D and for no primitive cycle, plus the 13/17 control.
10. **Three-bit weight 4 (580, 625).** The census re-summed, the mod 8 pin, and the 580 regression.
11. **The ledger.** Every build 592..627 has a verify.txt with 0 FAIL, and every build 601..627 has an exit gate that says GATE PASS.

## The overlay faults

Planting faults in the real archive is off the table: earlier builds are sealed. So the verifier makes `/tmp/b628_verify`, which holds a symlink to every build folder except the one being tampered with, plus a real copy of that one, plus a copy of the auditor. Then it runs the auditor there:

- **Fault 1:** one cell is added to a decade-17 histogram in 619's copy. The auditor fails, in section 5.
- **Fault 2:** one term of 620's n = 78 ten-unit witness is nudged from 2^a to 2^(a+1). It fails in section 6.
- **Fault 3:** 625's verify.txt is rewritten to say 1 FAIL. It fails in section 11.

The overlay is deleted after each run, and the live archive is only ever read.

## Honest tag table

| claim | status |
|---|---|
| every section of the auditor passes over 592..627 | COMPUTER-ASSISTED |
| the auditor catches the three overlay faults, each in its own section | COMPUTER-ASSISTED |
| the auditor covers everything that matters in 592..627 | not claimed; it covers the load-bearing records listed above |
| 6/7 | not claimed |
