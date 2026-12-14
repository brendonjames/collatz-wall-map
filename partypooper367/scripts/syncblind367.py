# Build 367: append the 361-367 sync note to harness294/BLINDSPOT_CHALLENGE.md (pre-367 copy in partypooper367/raw/).
P = '/mnt/project-files/harness294/BLINDSPOT_CHALLENGE.md'
src = open(P).read()
assert '## Sync note, Build 367' not in src
src = src.rstrip('\n') + """

---

## Sync note, Build 367

Nothing in Builds 357–367 changes a rung from open to closed. New for a grader:

- **Finite levels and certificates.** Two-bit #406 is empty at trit weights 6 and 9 for every exponent (357); three bits against three trits is exactly 13, 37, 273 (359); the 3/2 half tube is empty on [1, 10¹⁸) (360); R = 4 dies on a 7-prime two-clock certificate, and R = 5 survives the E = 3840 clock through the triple half-turn until E = 13,056 (363).
- **The relay trajectory ceiling.** Unrolling any expansive relay z ↦ (pz + d)/q gives an exact identity pᵗz₀ + Cₜ = qᵗzₜ. Its radical-height quality tends to log p/log(p²/q) and its curve discriminant ratio to 6 log p/log(p²/q): **0.9491 / 5.6947 on B₃,₂**, 0.7304 / 4.3825 on C2, 0.8782 / 5.2694 at ratio 5/4. Both are below the walls 1 and 6 for every p > q, and the ratio's value is a proved floor (364, 366).
- **The non-degenerate witness barrier.** Positive {2,3}-unit decompositions 2ⁿ = 1 + Σ 2ᵃ3ᵇ have no vanishing subsum (positivity) and use w(n) = o(n) terms (PROVED; measured w ≈ n/log n, n/w = 16.0 at n = 10⁵), so any projective proximity height bound must have C(w)/w → ∞ (365).
- **New automatic rejections** (graded A, dead on arrival):
  - a radical-height or curve-conductor inequality used as the closing step for an unbounded family (364: every growing family sits at q → 1 and eternal controls satisfy the same bounds);
  - a multi-term unit-equation or proximity bound with constants linear in the number of terms (365);
  - any invariant of the rank-2 lattice modification chain: leg support, determinant valuations, integrality, slope sign, or any function of the trajectory triples (366: every B₃,₂ orbit is a prefix of an eternal full-alphabet 9/8 twin with identical data);
  - the defect meter as a lower bound (361: it has a ceiling (8/9)^m and no floor);
  - window-plus-length potentials in any base that is not a power of 2 (362).
- **Executable checks.** `partypooper367/shtuka_gauntlet.py --verify` runs 20 checks (G1–G20: the four oracles' wins and their four blind spots) and `--audit` prints the oracle-versus-problem scorecard; `threeswitch335/scripts/verify_threeswitch.py --verify` runs 50.
"""
open(P, 'w').write(src)
print('appended sync note,', len(src), 'chars')
