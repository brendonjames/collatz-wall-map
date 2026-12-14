# Build MASTER_BRIEF_278_367.md from MASTER_BRIEF_278_360.md (kept unchanged). Adds Builds 361-367.
import re
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_360.md').read()
def sub(old, new, count=1):
    global src
    assert src.count(old) >= 1, old[:70]
    src = src.replace(old, new, count)
sub('# Campaign document: Builds 278–360, the 83-build campaign', '# Campaign document: Builds 278–367, the 90-build campaign')
sub("and 357–360 are read from `twobit69_357/build357.md`, `multibinge358/build358.md`, `threebitw3_359/build359.md` and `rationaltube360/build360.md`.",
    "357–360 are read from `twobit69_357/build357.md`, `multibinge358/build358.md`, `threebitw3_359/build359.md` and `rationaltube360/build360.md`; 361–367 are read from `defectmeter361/build361.md`, `oddwrap362/build362.md`, `runfive363/build363.md`, `radheight364/build364.md`, `projprox365/build365.md`, `frobmod366/build366.md` and `partypooper367/build367.md`.")
sub("This file supersedes `MASTER_BRIEF_278_356.md`,", "This file supersedes `MASTER_BRIEF_278_360.md`, `MASTER_BRIEF_278_356.md`,")
sub("339, 345, 356 and 360.)", "339, 345, 356, 360 and 367.)")
anchor = "(PROVED renewal)."
i = src.index(anchor, src.index('- Build 360 took')) + len(anchor)
src = src[:i] + """
- Build 361 made the integrality defect D a meter: before a relay stops, **D_t = (8/9)^(m−t)·Δ exactly, so |D₀| ≤ 4·(8/9)^m** (PROVED, a ceiling, not a floor); a zero of D anywhere is a rational ancestor with denominator 9ᵗ; the stopped integer's exact shadow jumps from 0 to a nonzero integer in one step; no floor on |D₀|/(8/9)^m exists (Δ density ≈ 0.24 at 0, MEASURED).
- Build 362 closed both bolts on window potentials: **odd bases, every r and W: a halving machine forces Ψ_B ≡ 0** (PROVED, 336's conditional removed), so window-plus-length potentials are dead in every base that is not a power of 2; **for B = 2^k the invariant windows are exactly base-2^gcd(W,k) window sums, nullity (2^gcd(W,k) − 1)·B^(r−1)** (PROVED).
- Build 363 gave R = 4 a hand-checkable 7-prime two-clock certificate ({13, 97, 193, 769} at E = 768 force a ≡ 0 mod 384; {17, 257, 641} at E = 1280 forbid 128 | a; COMPUTER-ASSISTED, both sides minimal) and found that **R = 5 has an exact local witness at E = 3840, the triple half-turn c ≡ 1920**, which first dies at E = 13,056 (prime 26113); base-5 R = 5 closes.
- Builds 364–366 ran four arithmetic-geometry oracles against the seam. **Radical height (364):** it closes R = 1 (rad 6) and fixed gaps (rad 30) but the #406 splits drift to q → 1 and every relay identity tends to log p/log(p²/q) < 1. **Projective proximity (365):** at {2,3}-unit points m_S + h_K = +1·h exactly, and positive greedy decompositions give h/w → ∞ (PROVED), so no bound linear in w closes #406. **Rank-2 modification bundles (366):** every B₃,₂ orbit is a literal prefix of an eternal full-alphabet 9/8 twin, so no multiplicative datum of its history predicts its death (PROVED); the curve ratio sits on a proved floor whose limit 6/(2 − κ) is below 6.
- Build 367 packaged 364–366 as `partypooper367/ARITHMETIC_GEOMETRY_GAUNTLET.md` with the standard-library grader `partypooper367/shtuka_gauntlet.py --verify` (20 checks). Corrections recorded there: the C2 constants are 0.730423 / 4.382536 and the 5/4 constants 0.878235 / 5.269412; the 3x+1 orbit of 27 lands on an identity with q = 1.000099, so "every trajectory identity has q < 1" is false by a hair (it is inside 1 + ε)."""+ src[i:]
row = '| **Cone binges on B₃,₂ / B₅** (358) |'
j = src.index(row); k = src.index('\n', j)
src = src[:k + 1] + """| **Defect meter** (361) | — | — | **D_t = (8/9)^(m−t)Δ before the stop, \\|D₀\\| ≤ 4(8/9)^m; no floor (Δ density 0.24 at 0); 319 record's afterlife alive at +5,000 steps** | PROVED + MEASURED |
| **Window potentials, all bases** (362) | — | — | **dead in every non-2-power base (odd bases unconditional); power-of-2 nullity (2^gcd(W,k) − 1)B^(r−1)** | PROVED |
| **#406 R = 4 / R = 5** (363) | — | — | **R = 4: 7-prime two-clock certificate; R = 5: exact local witness at E = 3840 (c ≡ 1920), dies first at E = 13,056; base-5 R = 5 closed** | COMPUTER-ASSISTED + PROVED |
| **Arithmetic-geometry oracles** (364–367) | — | — | **radical height closes R = 1 and fixed gaps only; relay ceilings 0.9491 / 5.6947 (B₃,₂), 0.7304 / 4.3825 (C2), all < 1 / < 6; proximity: h/w → ∞ on non-degenerate {2,3} points (n/w = 16.0 at n = 10⁵); bundles: B₃,₂ champion is a prefix of an eternal twin; grader 20/20** | PROVED + COMPUTER-ASSISTED + MEASURED |
""" + src[k + 1:]
cat = src.index('80. **Infinite-range variation and even cores (355, PROVED).**'); k = src.index('\n', cat)
src = src[:k + 1] + """
81. **The defect is a ceiling, not a floor (361, PROVED).** Before a stop the defect is the shadow error shrunk by (8/9) per step, so a long relay makes its phantoms look integral; Δ = 0 is allowed for every stopping residue, so no lower bound on |D₀| exists.

82. **Window potentials are dead in every base that is not a power of 2 (362, PROVED).** Odd lengths give a fixed 2-part sink, even lengths give room, and the splice closes; in base 2^k the survivors are exactly the coarser block sums.

83. **Two small clocks beat one big one (363, COMPUTER-ASSISTED).** R = 4 dies on 7 primes split across E = 768 and E = 1280; R = 5 survives E = 3840 because three pairs can each carry half of 1024 (the triple half-turn), so the 2-adic side alone cannot kill it.

84. **The radical-height door (364, PROVED reductions + MEASURED census).** A frozen radical (R = 1, fixed gaps) closes; every growing family drifts to q → 1, and relay identities tend to log p/log(p²/q) < 1, a value eternal controls (C2: 0.7304) share. Any true triple inequality holds on C2 and 5x+1 forever (truth immunity).

85. **The dimension wall (365, PROVED).** At {2,3}-unit points the projective proximity inequality is exactly (1 − ε)h ≤ C(w); positivity makes every positive decomposition non-degenerate, and greedy decompositions use o(n) terms, so C(w)/w → ∞ is forced. No bound linear in w can close #406.

86. **Multiplicative bundles are blind to the sliver (366, PROVED).** Every B₃,₂ orbit is a literal prefix of an eternal full-alphabet 9/8 orbit, so leg support, determinant valuations, integrality, slope sign and every function of the trajectory triples are identical up to the death step. One step of survival is the exact-valuation lattice v₂(z) = 1; k ≥ 2 steps is a union of 2ᵏ cosets that is not a lattice. The curve ratio obeys a proved floor with limit 6/(2 − κ) < 6, and the contractive death identity is a 3/2 expansion read backwards.

87. **The gauntlet (367, COMPUTER-ASSISTED grader).** `shtuka_gauntlet.py --verify` checks the four oracles' wins (R = 1, fixed gap, fixed w, contraction) and their four blind spots (splits at q ≈ 1, relay ceilings below the walls, h/w → ∞, the eternal twin) in 20 standard-library checks.
""" + src[k + 1:]
sub('## 4. Audit 269 tally, Builds 278–360', '## 4. Audit 269 tally, Builds 278–367')
chk = '*Checked against the files:*'
j = src.index(chk)
src = src[:j] + """**Builds 361–367 by bucket.**

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | defect ceiling and 9ᵗ-denominator handoff (361); window potentials dead in all non-2-power bases, 2-power nullity (362); triple half-turn mechanism (363); truth immunity, frozen-radical closures (364); proximity identity m_S + h_K = h, positivity ⇒ non-degenerate, greedy w(n) = o(n) (365); integrality equivalence, eternal twin, blindness corollary, curve-ratio floor and its limit < 6, time reversal of contractive identities (366) |
| **B** (heights and size) | relay quality ceilings 1/(2 − κ) and ratio floors 6/(2 − κ) (364, 366); h/w → ∞ (365) |
| **C** (statistics) | Δ density 0.24 at 0 (361); #406 split census q → 1, n ≤ 250 (364); n/w(n) to 10⁵ (365); trajectory curve ratios on 9 orbits (366) |
| **D** (finite window) | R = 4 certificate, R = 5 witness at 3840, first kill at 13,056 (363); fixed-w heights stop at n = 8, 12 (365); 2ᵏ of 8ᵏ survivors, twin to t = 500 (366); grader 20/20 (367) |
| **Empty cell** | **Still empty.** Four oracles granted for free (radical height, curve ratio, projective proximity, modification bundles) close only finite slices; the open question is now pinned to one number per step: whether a positive integer keeps v₂(z_t) = 1 forever under z ↦ (9z ± 2)/8 (366). |

""" + src[j:]
sub('## 5. Where everything lives (278–360)', '## 5. Where everything lives (278–367)')
r = '| 360 | `rationaltube360/` |'; j = src.index(r); k = src.index('\n', j)
src = src[:k + 1] + """| 361 | `defectmeter361/` | `build361.md` (`scripts/lib361.py`, `scripts/p0_361.py`, `scripts/e1_361.py`, `scripts/e2_361.py`, `scripts/ctrl361.py`) |
| 362 | `oddwrap362/` | `build362.md` (`scripts/p0_362.py`, `scripts/lp362.py`, `scripts/drains362.py`, `scripts/null362.py`) |
| 363 | `runfive363/` | `build363.md` |
| 364 | `radheight364/` | `build364.md` (`scripts/radlib364.py`, `scripts/p0_364.py`, `scripts/e1_364.py`, `scripts/e2_364.py`) |
| 365 | `projprox365/` | `build365.md` (`scripts/p0_365.py`, `scripts/witness365.py`, `scripts/verify365.py`, `scripts/ctrl365.py`) |
| 366 | `frobmod366/` | `build366.md` (`scripts/lib366.py`, `scripts/model366.py`, `scripts/frob_audit366.py`, `scripts/fit366.py`, `scripts/blind366.py`, `scripts/ctrl366.py`) |
| 367 | `partypooper367/` | `build367.md`, `ARITHMETIC_GEOMETRY_GAUNTLET.md`, `shtuka_gauntlet.py` (`scripts/p0_367.py`, `scripts/mkcerts367.py`, `scripts/gauntlet_body.py`, `scripts/assemble367.py`, `scripts/mkbrief367.py`, `scripts/namescan367.py`); this file |
""" + src[k + 1:]
sub("| `MASTER_BRIEF_278_360.md` | this file (Build 360); supersedes 278_356 and every earlier brief (all kept on disk unchanged) |",
    "| `MASTER_BRIEF_278_367.md` | this file (Build 367); supersedes 278_360 and every earlier brief (all kept on disk unchanged) |\n| `../partypooper367/shtuka_gauntlet.py` | `python3 -I shtuka_gauntlet.py --verify` → **VERIFY PASSED: 20 of 20 checks** (standard library only, factor certificates re-verified at run time); `--audit` prints the oracle scorecard |")
sub("(re-run in 322, 325, 327, 329, 332, 335, 340, 345, 356 and 360)", "(re-run in 322, 325, 327, 329, 332, 335, 340, 345, 356, 360 and 367)")
sub("**resynced to Build 356**:", "**resynced to Build 367** (sync note for 361–367 appended after the 356 note); earlier:")
src = src.rstrip('\n') + """

Builds 361–367 turned the arithmetic-geometry toolbox on the seam, and it bounced. The defect became a meter with a proved ceiling and no floor (361); window potentials died in every base but powers of 2 (362); R = 4 got a seven-prime certificate and R = 5 a local witness that survives the 3840 clock (363). Then four oracles were granted for free. A radical-height bound closes the frozen slices and nothing else, because every growing family sits at q ≈ 1 and every relay identity tends to a value below 1 that eternal controls share (364). The projective proximity bound collapses to a pure height bound whose constant must grow faster than the dimension, because positive {2,3} decompositions use o(n) terms (365). And the rank-2 modification picture is blind outright: every B₃,₂ orbit is the prefix of an eternal twin with identical multiplicative data, and what kills it is an exact 2-adic depth pinned at 1, a union of cosets rather than a lattice (366). Build 367 packages all of it as a twenty-check grader. The empty cell is still empty after 90 builds.
"""
t = re.sub(r'`[^`]*`', '', src)
bad = [n for n in ('Collatz', 'Fermat', 'Mahler', 'Erdős', 'Erdos', 'Cantor', 'Gibbs', 'Mersenne', 'Lyapunov', 'Terras', 'Lagarias', 'Markov', 'Hensel', 'Baker',
                   'Frobenius', 'Szpiro', 'Frey', 'Arakelov', 'shtuka', 'Shtuka') if n in t]
assert not bad, bad
open(H + 'MASTER_BRIEF_278_367.md', 'w').write(src)
print('wrote MASTER_BRIEF_278_367.md', len(src), 'chars; name scan clean')
