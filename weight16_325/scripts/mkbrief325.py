"""Patch MASTER_BRIEF_278_322.md -> MASTER_BRIEF_278_325.md (adds Builds 323, 324, 325).  Every number below was read from
invariance323/build323.md, axes324/build324.md and weight16_325/build325.md."""
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_322.md').read()
def rep(o, n, cnt=1):
    global src
    assert o in src, o[:90]; src = src.replace(o, n, cnt)
def line_append(prefix, add):
    global src
    L = src.split('\n')
    for k, l in enumerate(L):
        if l.startswith(prefix):
            L[k] = l.rstrip()[:-1].rstrip() + add + ' |'; src = '\n'.join(L); return
    raise AssertionError(prefix)

rep('# Campaign document: Builds 278–322, the 45-build campaign', '# Campaign document: Builds 278–325, the 48-build campaign')
rep("`mahlerz321/build321.md` and `xray322/build322.md` directly. All 45 reports are on disk (§5).",
    "`mahlerz321/build321.md`, `xray322/build322.md`, `invariance323/build323.md`, `axes324/build324.md` and `weight16_325/build325.md` directly. All 48 reports are on disk (§5).")
rep("It supersedes `MASTER_BRIEF_278_320.md`,", "It supersedes `MASTER_BRIEF_278_322.md`, `MASTER_BRIEF_278_320.md`,")
rep("(Checked again at 312, 314, 316, 318, 320 and 322.)", "(Checked again at 312, 314, 316, 318, 320, 322 and 325.)")
rep("- Build 300 aimed the dual pincer", """- Build 323 closed the last bolt of the base-6 potential program **for every window radius r and every W (PROVED)**: if Ψ(2^W x) = Ψ(x) for all x, then Ψ ≡ 0. The proof runs on two exact moves (Ψ(6x) = Ψ(x), and gap additivity below 6^(K−r+1)) plus one near-collision 0 < 2^M − 3^(M′) ≤ 3^(M′)/6^(2r−1), which exists because log 2/log 3 is irrational; it makes Ψ periodic below a bound, and the identity Ψ(6^r y + 1) = Ψ(y) + Ψ(1) forces the periodic part additive, hence 0. So K_rL collapses to λ·D₆ and is dead on 3x+1 and B₃,₂ at every r and W. The same theorem holds in every base 2q with q odd; it fails in bases 4, 8, 16 (controls), and base 5 is OPEN. The pair doing the work at r = 5 is 2^17087915 vs 3^10781274.
- Build 324 pushed two #406 axes. **Co-weight s = 8 is closed, so wt₃(2ⁿ) ≤ D − 9 for n > 8 (COMPUTER-ASSISTED)**: leaves j = 1..20 (44 nodes, 0 open) plus the tail j ≥ 21 folded onto j mod 432 (432/432 dead), hot and cold engines agreeing, 6/6 planted c ≠ 1 survivals; the real 2⁸ padded to D = 12 walks the tree alive until the relay lemma kills its lift. **That lemma is now PROVED for every padding at once: 3^D0(3ᵘ − 1) ≠ 2⁹(2ᵛ − 1) for every D0 ≥ 0, with only 193 and 257** (the exact v₂(u) = 7 feeds 193 directly). **Run count R = 4 in base 3 reduces to one explicit equation (COMPUTER-ASSISTED)**: everything dies except the two-pair ghost 2⁹(2ᵃ − 1) = 3^a3(3^c1 − 1) + 3^a4(3^c2 − 1) on the prefix 1110010, which no finite lens can kill (the 2⁸ residue class solves every congruence); exact 3-adic depth (2·3^(a3−1) | a), a size pin on the top exponent and one exact test per a leave 0 survivors among 2.8 million exponents (a3 ≤ 20), so runs₁ ≥ 5 is CONDITIONAL on that ghost. Base-5 {0,1} R = 4 closes completely (control); the planted 2423 tree found both real 4-run solutions 2423·2¹³ and 2423·2¹¹.
- Build 325 closed **#406 weight 16, so wt₃(2ⁿ) ≥ 18 for every counterexample n > 8 (COMPUTER-ASSISTED)**. The base runs at period 36 (exact primes 5, 7, 13, 19, 37, 73 and 2⁴, 29 bits; the briefed 2⁶⁴ base was a premise slip: 109 does not divide 3³⁶ − 1, and 757, 530713 have 2-clocks with factors 7 and 91, so they act as coset filters on the pairs, not as exact base primes). Then a lift to 72 under the 3¹² coset prime 282429005041. The empty tail folds onto j mod 72 (72/72 dead, every c = 1 pair killed by 757 alone, and independently by 530713 alone in the cold run); the shallow tree (63 level-6 patterns + 14 leaves (j, [j])) closes with 86 certificates; the coverage walk is complete with 0 uncovered branches; planted c ≠ 1 solutions survive 8/8; the relaxed anchors 2²⁰, 2²⁴, 2²⁶ survive until refinement passes their lowest 2-trit, where 282429005041 kills them. The shadow census to n ≤ 600 finds nothing with S₃(2ⁿ) ≤ 18 above n = 36; the 3¹⁸ prime was never needed.
- Build 300 aimed the dual pincer""")
rep("#406: weight ≥ 16, co-weight ≤ D − 8, run count R ≥ 4,", "#406: weight ≥ 18 (325), co-weight ≤ D − 9 (324), run count R ≥ 4 with R = 4 reduced to one two-pair ghost equation (324),")
rep("the whole catalog sorted into seven walls with witnesses (322).", "the whole catalog sorted into seven walls with witnesses (322); shift-invariant base-6 window sums vanish for every r and W, in every base 2q with q odd (323).")
rep("| Benchmark | Before 278 | After 288 | **After 322** | Status |", "| Benchmark | Before 278 | After 288 | **After 325** | Status |")
line_append('| **#406 weight floor**', ' **325: weight 16 closed ⇒ wt₃(2ⁿ) ≥ 18 (base period 36, coset prefilter 757/530713, lift to 72 under 282429005041; tail j mod 72 all dead; 86 tree certificates; coverage complete; planted and cold controls pass)**')
line_append('| **#406 co-weight ceiling**', ' **324: s = 8 closed ⇒ wt₃(2ⁿ) ≤ D − 9 (leaves j ≤ 20 + tail j mod 432; hot and cold agree); the padded-2⁸ lift is PROVED dead for every padding via 193, 257 alone**')
line_append('| **#406 run-count floor R**', ' **324: R = 4 in base 3 reduces to the single two-pair ghost 2⁹(2ᵃ − 1) = 3^a3(3^c1 − 1) + 3^a4(3^c2 − 1) (no solution for a3 ≤ 20, a ≤ 2·3^(a3−1)·3·10⁵; OPEN beyond), so R ≥ 5 is CONDITIONAL; base-5 R = 4 closed**')
line_append('| Shadow census', ' **325: to n ≤ 600, S₃(2ⁿ) ≤ 18 only for n ≤ 26 and n = 36; weight-16 anchors have their lowest 2 at trit ≤ 10**')
line_append('| **Cell-block potentials (base 6)**', ' **323: invariance ⇒ Ψ ≡ 0 PROVED for every r ≥ 1 and every W ≥ 1, so K_rL = λ·D₆ is dead on 3x+1 and B₃,₂ at every r and W; same in every base 2q, q odd; false in bases 4, 8, 16; base 5 OPEN**')
rep("\n15. **Cycle-sign theorem", """
48. **Shift invariance kills base-6 window sums outright (323, PROVED).** Two exact moves (×6 invariance and gap additivity) plus one near-collision of a power of 2 with a power of 3 make a ×2^W-invariant window sum periodic, and the identity Ψ(6^r y + 1) = Ψ(y) + Ψ(1) leaves only the zero function. It shuts the whole cell-block potential program at every radius and every W, in every base 2q with q odd; it is false in bases 4, 8 and 16, where the base is a power of 2 (the commensurable-base control).

49. **Local lenses cannot kill an anchored ghost (324, PROVED mechanism + COMPUTER-ASSISTED reduction).** On the R = 4 prefix 1110010 the residue class of 2⁸ is a true solution of every finite congruence, so no set of coset primes can close the two-pair equation. What bites is size (the top exponent is pinned by 3^T ∈ (X, 1.5X]) together with 3-adic closeness (one exact test per exponent a). That pinch, archimedean against 3-adic, is the same one the empty cell points at.

50. **The exact base is set by the 2-clock, not the 3-clock (325, MEASURED + PROVED premise check).** A prime helps the exact meet-in-the-middle only if its 2-clock is built from 2s and 3s; primes like 757 and 530713 whose 2-clocks carry 7 or 91 can only test cosets. At base period 36 that leaves 29 exact bits, yet weight 16 still closes in minutes, because on c = 1 the coset filters are structurally lethal (all pairs die to 757 alone) while planted c ≠ 1 pairs pass. Closing a weight level is cheap; reaching unbounded weight is the aperiodic statement and stays out of reach.

15. **Cycle-sign theorem""")
rep("| 322 | `xray322/` |", """| 323 | `invariance323/` | `build323.md` (`scripts/invariance323.py`: P0, PAIRS, LEMMAC, REPLAY, CTRL, RANK) |
| 324 | `axes324/` | `build324.md` (engine `scripts/eng324.py`, driver `scripts/axes324.py`, ghost box `scripts/ghost324.py`) |
| 325 | `weight16_325/` | `build325.md` (engine `scripts/w16engine.py`, driver `scripts/weight16_325.py`, census `scripts/census325.py`, coverage `scripts/verify325.py`, this patcher `scripts/mkbrief325.py`); this file is `harness294/MASTER_BRIEF_278_325.md` |
| 322 | `xray322/` |""")
rep("this patcher `scripts/mkbrief322.py`; this file is `harness294/MASTER_BRIEF_278_322.md` |", "patcher `scripts/mkbrief322.py`; `harness294/MASTER_BRIEF_278_322.md` |")
line_append('| **A** (local', '; base-6 invariance ⇒ 0 for every r, W (323); anchored-ghost lens wall, all-padding 2⁸ relay lemma (324); 2-clock rule for exact bases (325)')
line_append('| **D** (finite window', '; co-weight s = 8, R = 4 except one ghost, base-5 R = 4, ghost box to a3 ≤ 20 (324); weight 16 closed, shadow census to n ≤ 600 (325)')
line_append('| **Empty cell** |', ' **After 325: still empty.** The R = 4 ghost is the first object where every finite lens provably fails and only size plus 3-adic closeness can bite')
rep("## 4. Audit 269 tally, Builds 278–322", "## 4. Audit 269 tally, Builds 278–325")
rep("## 5. Where everything lives (278–322)", "## 5. Where everything lives (278–325)")
rep("| `MASTER_BRIEF_278_322.md` | this file; supersedes", "| `MASTER_BRIEF_278_325.md` | this file; supersedes 278_322,")
rep("**State of the empty cell after 45 builds.**", "**State of the empty cell after 48 builds.**")
src = src.rstrip('\n') + """

Builds 323–325 close a program and two finite rungs. Build 323 turned the base-6 invariance question into a theorem for every radius and every W, so the cell-block potential program is finished, dead everywhere it was aimed. Build 324 closed co-weight 8 and reduced run count 4 to one explicit two-pair equation that no finite lens can touch, because 2⁸'s own residue class solves every congruence; what is left there is a size-versus-3-adic pinch. Build 325 closed weight 16, so a counterexample now needs at least 18 one-trits, at least 9 zero-trits, and (outside one ghost) at least 5 runs. None of it reaches unbounded weight, which is still the empty cell.
"""
open(H + 'MASTER_BRIEF_278_325.md', 'w').write(src)
print('wrote', len(src), 'chars')
