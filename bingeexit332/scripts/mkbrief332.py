"""Patch MASTER_BRIEF_278_329.md -> MASTER_BRIEF_278_331.md (adds Builds 330 and 331: the 54-build campaign 278-331).
Facts are copied from windowtube330/build330.md and twobitfold331/build331.md (both on disk)."""
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_329.md').read()
def rep(o, n):
    global src
    assert o in src, o[:90]; src = src.replace(o, n, 1)
def line_append(prefix, add):
    global src
    L = src.split('\n')
    for k, l in enumerate(L):
        if l.startswith(prefix): L[k] = l.rstrip()[:-1].rstrip() + add + ' |'; src = '\n'.join(L); return
    raise AssertionError(prefix)
rep('# Campaign document: Builds 278–329, the 52-build campaign', '# Campaign document: Builds 278–331, the 54-build campaign')
rep("`fastcone328/build328.md` and `collatzcone329/build329.md` directly. All 52 reports are on disk (§5).",
    "`fastcone328/build328.md`, `collatzcone329/build329.md`, `windowtube330/build330.md` and `twobitfold331/build331.md` directly. All 54 reports are on disk (§5).")
rep("It supersedes `MASTER_BRIEF_278_327.md`,", "It supersedes `MASTER_BRIEF_278_329.md`, `MASTER_BRIEF_278_327.md`,")
rep("(Checked again at 312, 314, 316, 318, 320, 322, 325, 327 and 329.)", "(Checked again at 312, 314, 316, 318, 320, 322, 325, 327, 329 and 331.)")
rep("- Build 328 fast-forwarded", """- Build 330 rebuilt the tube engine on an exact windowing identity (x = q^B·H + λ: for B steps every decision reads λ alone; PROVED for any (p, q, a)). It matches 317 bit for bit (cell 463 extinct at 226,797 with all per-step counts equal; the full 22,537-piece state of [122224, 122225] at t = 460,050 equal as exact rationals) at 8.4× the speed. **[122224, 122225] is alive past t = 1,000,000 (COMPUTER-ASSISTED)**, N(t) ≈ 0.0097·t^1.11, and its survivor hull **froze**: a staircase down to a window 10⁻⁹⁸⁴⁸ wide that did not move from t = 460k to 1M, so ξ\\*\\*\\* is known to about 9,850 digits. B₅'s holdouts all die (new B₅ record 527,616 at [108252, 108253]; B₅ empty on [4, 108253]); the B₃,₂ octave [262144, 524288] tops out at 274,227 with one holdout [454000, 454001].
- Build 331 closed two-bit weight 4 for every exponent pair: from 2ⁱ(1 + 2ᵐ) = Σ 3^aₖ the bottom exponent is pinned (a₁ = v₃(1 + 2ᵐ)), the gap m folds mod 7776 (7,753 of 7,760 classes die outright), and 2-adic/Fermat lifting through 257, 1153, 10369, 65537 plus a PROVED 3-power tail law finish the rest. **The only two-bit values of ternary weight 4 are 40, 768, 1056 and 2304 (COMPUTER-ASSISTED + PROVED pieces).** Weight 6 is empty for i ≤ 300; weight 6 with i ≥ 301 and weight 9 stay OPEN on cost.
- Build 328 fast-forwarded""")
rep("\n15. **Cycle-sign theorem", """
55. **A window that freezes is a point, not a set (330, MEASURED).** The tube's survivors at the record cell spread into tens of thousands of pieces, yet their hull in ξ stopped moving for half a million steps. The pieces are all shadows of one champion; the count grows like a power of t only because the window keeps slicing the same neighbourhood finer. Piece counts are not evidence for many survivors.

56. **Pin one exponent, fold the gap (331, PROVED + COMPUTER-ASSISTED).** In a two-term-equals-four-term {2,3} identity the 3-adic size of 1 + 2ᵐ fixes the bottom 3-power exactly, so the two-variable equation collapses to a one-multiplier three-power equation, and a finite fold over m mod 7776 plus 2-adic lifting closes it for all exponents. It works because the number of terms is fixed; it says nothing about unbounded weight.

15. **Cycle-sign theorem""")
rep("| 329 | `collatzcone329/` |", """| 330 | `windowtube330/` | `build330.md` (exact windowed tube engine `scripts/windowtube330.c`, checkpoint comparer `scripts/ckcompare330.py`, ξ pinning `scripts/pin330.py`, sweeper `scripts/sweep330.sh`) |
| 331 | `twobitfold331/` | `build331.md` (gap fold `scripts/fold331.c`, lifters `scripts/lift331.py`, `scripts/lifttail331.py`, classes `scripts/classes331.py`, planted controls `scripts/plant331.py`); patcher for this file is `bingeexit332/scripts/mkbrief332.py`; this file is `harness294/MASTER_BRIEF_278_331.md` |
| 329 | `collatzcone329/` |""")
rep("this patcher `scripts/mkbrief329.py`); this file is `harness294/MASTER_BRIEF_278_329.md` |", "patcher `scripts/mkbrief329.py`); `harness294/MASTER_BRIEF_278_329.md` |")
line_append('| **A** (local', '; exact windowing identity for tubes (330); bottom-exponent pin and gap fold for two-bit weight 4 (331)')
line_append('| **D** (finite window', '; holdout alive past t = 10⁶ with hull frozen at 10⁻⁹⁸⁴⁸, B₅ empty on [4, 108253], B₃,₂ octave to 524,288 (330); two-bit weight 4 closed for all (i, j), weight 6 for i ≤ 300 (331)')
line_append('| **Empty cell** |', ' **After 331: still empty**')
rep("## 4. Audit 269 tally, Builds 278–329", "## 4. Audit 269 tally, Builds 278–331")
rep("## 5. Where everything lives (278–329)", "## 5. Where everything lives (278–331)")
rep("| `MASTER_BRIEF_278_329.md` | this file; supersedes", "| `MASTER_BRIEF_278_331.md` | this file; supersedes 278_329,")
rep("| File | State (checked in Build 329) |", "| File | State (checked in Build 332) |")
rep("**SELFTEST PASSED** (re-run in 322, 325, 327 and 329)", "**SELFTEST PASSED** (re-run in 322, 325, 327, 329 and 332)")
rep("**State of the empty cell after 52 builds.**", "**State of the empty cell after 54 builds.**")
src = src.rstrip('\n') + """

Builds 330–331 sharpen two finite faces. Build 330 made the tube engine exact and fast enough to run the record cell past a million steps, and found that its tens of thousands of survivor pieces all sit inside one frozen window about 10⁻⁹⁸⁵⁰ wide: one champion, not a crowd. Build 331 closed two-bit weight 4 for every exponent by pinning the bottom 3-power and folding the gap, leaving 40, 768, 1056 and 2304 as the whole list. Neither reaches unbounded weight or an eternal relay. The empty cell is still empty after 54 builds.
"""
open(H + 'MASTER_BRIEF_278_331.md', 'w').write(src)
print('wrote MASTER_BRIEF_278_331.md', len(src), 'chars')
