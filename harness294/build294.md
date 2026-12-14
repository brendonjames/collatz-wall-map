# Build 294: The blindspot harness, the five-rung challenge, and the 278–294 master brief

**Bottom line.**

1. **`blindspot_harness.py` is written and its self-test passes, 32 of 32 (PROVED as a program property; output in `raw/selftest294.txt`).**
   - It is 338 lines, standard library only, and every dynamic check is exact integer arithmetic. It runs in under a second.
   - **Every dead candidate class the brief listed is killed, with an explicit integer witness and a bucket tag:**
     - pure log₂ at W = 1;
     - four of Build 281's fixed-window ghost potentials, with mixed-sign coefficients;
     - four random cross-base (log₂, S₂, S₉) potentials;
     - four random tropical max-of-3 potentials;
     - √S₂, ln(1 + S₂), and v₂(y+5)²/(S₂+1) at W = ⌈log₂log₂y⌉.
   - **The valid controls pass:** log₂ on the halving wire, log₂ on B₃'s return map, and log₂ at W = ⌈1.05·log₂y⌉ on B₃,₂ across the whole finite battery.
   - **Every #406 control passes:**
     - an exact filter is graded sound;
     - three unsound filters are caught by a true member, the base-4 family, and a planted c·2ⁿ solution respectively;
     - a 16-prime congruence sieve is shown unable to close weights 4, 6 and 8 by an explicit lifted anchor;
     - adding the own place (mod 8) is recognized;
     - the 2²⁴ shadow and the anchors 2⁴, 2⁶ and 2⁸ are asserted;
     - the greedy {2,3} cascade is asserted super-increasing at (K, N) = (4, 300), (6, 600) and (8, 1200).

2. **The coverage map is the most useful new output.** It shows which witness family kills which class *independently*. Three things stand out:
   - **The Build 292 state-collision cycle kills every F-of-tanks candidate on its own.** It catches log₂, the ghost windows, cross-base and √S₂ alike, rebuilt each time for the candidate's own window. It is the master witness for the sublinear regime.
   - **The ghost windows survive the drains** (positive v₂(y+5) weight pays for the L-run) **but die to recharge and doubling.** That's Build 281's picture exactly.
   - **log₂ at W = ⌈0.5·log₂y⌉ survives every structured family and dies only to the s_min seeds and the exhaustive range.** So the families built from ghosts and gadgets are all "short-window" weapons. What kills the log-window regime is genuinely aperiodic seeds. That's the empty cell showing through in the test suite.

3. **`BLINDSPOT_CHALLENGE.md` is written:** five rungs, each with expected content, standard wrong answers and grading rules.
   - **Rung 1:** five flawed proofs, each with its named killer: the drain or the cycle, the anchors, the unchained drain, the greedy cascade, and the critical tube.
   - **Rung 2:** the borrow law with its 2 − b boundary leak, and the weight equivalence.
   - **Rung 3:** beat 0.9306 per trit, or close #406 weight 12 or co-weight 5 with a certificate.
   - **Rung 4:** any unbounded floor (s_min, wt₃(2ⁿ), or A_Q).
   - **Rung 5:** the tube or a log-window certificate.
   - Each rung carries the controls an answer must survive.

4. **`MASTER_BRIEF_278_294.md` is written.** It updates the 291 brief with Builds 292–294:
   - the arbitrary-F no-go;
   - the log-window phase map;
   - the weight equivalence;
   - s_min exact to m = 70, with weight ≤ 44 ⇒ ≤ 70 long steps;
   - the harness.

   It also adds a folder-and-report index for every build from 278 to 294.

**Standing wall: unchanged. No wall break.** This build packages results; it proves no new mathematics.

---

Folder: `harness294/`.
- `blindspot_harness.py` (run `python3 -I blindspot_harness.py --selftest`)
- `BLINDSPOT_CHALLENGE.md`
- `MASTER_BRIEF_278_294.md`
- `raw/selftest294.txt`

## P0. Checks on the brief

| Claim | Verdict |
|---|---|
| Harness under 450 lines, stdlib only, `--selftest` | **Yes:** 338 lines; imports only math, sys and random. |
| "Pure log₂ at W = 1" dies | **Yes:** drain 2³⁰ − 5, ΔΦ = +0.170 (one L-step). |
| Ghost potentials, cross-base, tropical, concave all die | **Yes:** all 15 instances. The first kill is usually the −5 drain, because it runs first. The coverage map shows the independent kills. |
| log₂ at W = ⌈1.05·log₂y⌉ passes | **Yes**, on the full battery plus the exhaustive range [2¹⁰, 2¹⁶). Separately, every y ∈ [2¹⁰, 2²⁰) passes at c = 1.05. The single c = 1.0 failure is y = 16151 (Build 292). |
| "5x+1 / B₅ false-positive detector" | Implemented as `KILLED_BY_B5_CONTROL`. It fires if a candidate also passes 5x+1's −1 drain and [2¹⁰, 2¹³). It did not fire on the valid B₃,₂ survivor, which correctly fails on 5x+1. |
| R₀⁺ runaway filter (t − 5, t − 9 symbolic) | Implemented as finite high-bit drains 2ᴺ − 5 and 2ᴺ − 9 up to N = 3000, as the brief allowed. These are the same words the polynomials t − 5 and t − 9 run. |
| Base-4 survival, planted c·2ⁿ, 2²⁴ shadow, five weight-6 anchors, Build 287 generator | **All asserted.** The anchor enumerator finds 11 weight-6 repeated-exponent anchors with n ≤ 8, so "five" is a lower count. |
| Greedy step "shaves K + 2 bits" | The harness asserts the safe bound of ≥ K bits per step. Build 287 recorded K + 2 at its own tuned parameters. |

## Self-test scorecard

| Group | Tests | Passed |
|---|---|---|
| Calibration (halving, B₃) | 2 | 2 |
| Dead candidates killed | 15 | 15 |
| Survivor passes | 1 | 1 |
| #406 filter controls | 4 | 4 |
| Congruence-sieve anchors and own place | 4 | 4 |
| Shadow, anchors, cascades | 5 | 5 |
| Coverage map (informational) | 6 rows | — |
| **Total** | **31 graded + 1 survivor** | **32 / 32, 0 false positives, 0 false negatives** |

## Audit 269 summary for 294

| Item | Status | Bucket |
|---|---|---|
| Harness verdicts | COMPUTER-ASSISTED (finite batteries) | Kills inherit their witnesses' buckets: drains, recharges and cycles are A; seeds and range are D |
| `PASS_IN_RANGE` | Never a proof | D |
| Coverage map: structured families can't reach the log-window regime | MEASURED | Points at the empty cell |

### Standing benchmarks after 294

These are unchanged from 293:
- loop floor 10,781,274 ups;
- #406 weight ≥ 12, co-weight ≤ D − 5, A_Q ≥ 13 (≥ 9 for 26 ≤ n ≤ 600);
- relay tube empty on [6, 4096];
- weight ≤ 44 ⇒ ≤ 70 long steps, with s_min exact to m = 70;
- every F(S₂, odd tanks) dead below log₂y/160;
- the log-window threshold c ≈ 1.0–1.05.

**Wall break: No.**
