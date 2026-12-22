# Build 600: the Milestone 600 strike. The eighth moment closes, the 545 prefactor is squeezed dry, Key 7.3 holds, and the clean gate runs 416..599 without touching a byte

**Short version.**

- **The eighth moment in closed form** (PROVED). Over a unit class mod 3^k, the sum of |G|⁸ is C_k = 3^(k−1)(a_k − b_k), where (a, b) runs the 2×2 step (a, b) → (70a + 112b, 8a + 29b) from (1, 0). So a_(k+1) = 99·a_k − 1134·a_(k−1), C_(k+1) = 297·C_k − 10206·C_(k−1) (minimal order 2), and a_k = (1/2 + (41/1170)√65)·r₊^(k−1) + (1/2 − (41/1170)√65)·r₋^(k−1) with r± = (99 ± 9√65)/2, exactly in Q(√65). The rows to k = 10 are re-derived a second way by folding the full polynomial, and the archived rows of 590 (k ≤ 11) match.
- **The 545 prefactor, pushed and found spent** (COMPUTER-ASSISTED, MEASURED gain). Unrolling the window operator 9 → 12 extra trits moves the per-depth constant from 0.909686 (d = 10) to 0.909677 (from d = 20 on). That's a gain of 9·10⁻⁶. The m = 2 piece of the lattice sets the constant, and pushing barely moves it. So that route is spent, and the record says so instead of dressing it up.
- **Key 7.3** keeps all 278 content checks of Key 7.2 and adds layer 8 for 593..599: the corner law, the off-ray kill and the threshold-45 sweep, the hot-leaf cover of co-weight 12, the nine-unit ledgers, the τ₉₀ checkpoint and the K = 25 coverage, the eighth moment, and the verifier and exit-gate records. **320/320 in full mode, and its four planted faults are all caught.**
- **The clean gate over 416..599.** **5189 / 5189 live checks pass across every verifier 416..599 and every Key referee up to 7.3, the real archive is untouched (0 bytes, 0 timestamps across 11,252 files), and all eight planted faults are caught** (4 archive injections, the Key 7.2 and Key 7.3 fault tests, plus the comparer self-test). It took three runs to get there, and both failures are written down below.
- **ATLAS 1–599** (version 2.3, 7 new entries) and **LOOTBOX 600** are written by scripts from the builds' own records.

**Score: strict 5/7, workshop 6/7, unchanged. No 6/7 claim.** Not one link of Lock 5a or 5b became an all-K law in this strike. Everything new is a finite certificate (co-weight 12, D − 45, w_min at 74..76, the cone and root checkpoints) or a closed form (the eighth moment), and the lethal controls C1–C4 were rejected at every exit gate.

Folder: `milestone600/`. Read-only deps: `rung3amoment590/` (archived moment rows), `rung3aclose545/` (529's certified envelope, the lattice script this one extends), `key72arena593/` (imported read-only by Key 7.3, which pulls in Keys 7.1 down to 5.0), `milestone594/` (the clean gate this one is generated from, the 2.2 atlas), the 595..599 folders (their records), `reposync411/`, `harness294/`. The clean gate ran in `/tmp/b600_cg` (deleted by the gate itself). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. `harness294/MASTER_BRIEF_278_551.md` was not touched. Nothing was committed.

## 1. The eighth moment, from scratch (PROVED)

G(x) = Π_(s=2..k) (1 + e(x/3^s)), with e(y) = exp(2πi y). Take the eighth power of one factor's size:

|1 + e(y)|⁸ = (2 + e(y) + e(−y))⁴ = Σ_(ε=−4..4) C(8, 4 + ε)·e(εy),

so the weights are 1, 8, 28, 56, 70, 56, 28, 8, 1. Multiply over s, and |G(x)|⁸ is a sum over strings (ε₂, …, ε_k) of the weight product times e(x·m/3^k), with m = Σ ε_s·3^(k−s).

Now sum over a class x ≡ c mod 3 (c = 1 or 2), x mod 3^k. That kills every string except those with m ≡ 0 mod 3^(k−1). Since |m| ≤ 4·(3^(k−1) − 1)/2 < 2·3^(k−1), only m ∈ {0, +3^(k−1), −3^(k−1)} survive. Strings with m = 0 count with the factor 3^(k−1) (every x in the class), and strings with m = ±3^(k−1) count with 3^(k−1)·e(±c/3). The two of those add up to −1 times the same count, because e(1/3) + e(−1/3) = −1.

Counting those strings is a carry machine. Read the ε's from the lowest place up, carrying c ∈ {−1, 0, +1}. At each place you need ε + c_in = 3·c_out. Since |ε + c| ≤ 5 < 6, no carry ever reaches ±2, so three states are enough:

- from carry 0: ε = 0 stays at 0 (weight 70); ε = ±3 goes to ±1 (weight 8 each);
- from carry +1: ε = −1 goes to 0 (weight 56); ε = 2 stays at +1 (weight 28); ε = −4 goes to −1 (weight 1).

Carry −1 is the mirror image. Let a be the total weight ending at carry 0 and b the weight ending at +1 (the same as at −1, by ε → −ε). One place is the step

(a, b) → (70a + 56·2b, 8a + 28b + 1·b) = (70a + 112b, 8a + 29b), from (a, b) = (1, 0).

Ending at carry 0 means m = 0, and ending at ±1 means m = ±3^(k−1). So the class sum is **C_k = 3^(k−1)(a_k − b_k)**, the full sum is 3^k·a_k, and the zero class is 3^(k−1)(a_k + 2b_k).

The step matrix [[70, 112], [8, 29]] has trace 99 and determinant 2030 − 896 = 1134, and every 2×2 matrix satisfies its own characteristic equation, M² = 99M − 1134I. So a and b both obey x_(k+1) = 99x_k − 1134x_(k−1), and C, which carries one more factor of 3 per step, obeys C_(k+1) = 297C_k − 10206C_(k−1). The order can't drop to 1, because C₂² = 186² ≠ C₁·C₃ = 1·45036. The roots are (99 ± √(9801 − 4536))/2 = (99 ± 9√65)/2, and fitting a₁ = 1, a₂ = 70 gives the closed form above. The script checks it in exact Q(√65) arithmetic for k = 1..14.

**The ladder, and what it says about spikes.** Per-trit growth of the moment sums: 2 (second), 6 (fourth, 530), 13 + √79 ≈ 21.888 (sixth, 590), (99 + 9√65)/2 ≈ 85.780 (eighth). As a per-trit RMS of |G|: 2^(1/2) = 1.41421, 6^(1/4) = 1.56508, 21.888^(1/6) = 1.67251, 85.780^(1/8) = 1.74451. That keeps climbing, which is the spikes talking: the higher the moment, the more it's run by the rare x where all the factors line up. The carry traffic is exactly where they line up. Digits ±3 and ±4 let non-zero strings cancel, and the machine counts every such cancellation. (The counts are PROVED; the "spikes" reading is HEURISTIC.)

`raw/M.txt`, `raw/M.json`: the rows k = 1..14, the second derivation by folding P(z) = Π_s (z^(−d) + 2 + z^d)⁴ mod z^(3^k) − 1 for k ≤ 10 (all agree, and Σ P = 256^(k−1) as it must), and the regression against 590's archived rows.

## 2. The 545 prefactor, pushed (COMPUTER-ASSISTED; the gain is MEASURED)

545 closed the lattice part of Rung 3a with F_(d+1) ≤ 0.909686·λ^(d+1) for every d ≥ 10. The constant is a max over pieces: the big-m piece (m ≥ 9), bounded through 529's certified envelope, and the small pieces m = 2..8, bounded by exact interval path products. Each piece is pushed through r applications of the window operator L. Since L g ≤ λ g and L is positive, the cap can only improve as r grows.

`scripts/lattice600.py` is 545's script plus one block (B600) that pushes every piece to r = 12 and takes the max per depth d over the shifts a depth actually allows:

| | r = 9 | r = 10 | r = 11 | r = 12 |
|---|---|---|---|---|
| m = 2 piece | 0.909686 | 0.909683 | 0.909680 | 0.909677 |
| m = 3 piece | 0.900864 | 0.900861 | 0.900858 | 0.900855 |
| big-m piece | 0.909455 | 0.909449 | 0.909444 | 0.909439 |

So κ(10) = 0.909686 (545's number, reproduced), and once every small piece has r ≥ 12, that is from d = 20 on, **κ(d) ≤ 0.909677**. The m = 2 piece sets it at every r, and it drops by only 3·10⁻⁶ per trit. Unrolling more trits can't close the gap to the big-m piece's 0.90944 in any reasonable number of steps; a real improvement needs a sharper bound on H₂ itself. That's the honest answer the brief asked for. (`raw/P.txt`, `raw/P.json`, 439 s.)

## 3. Key 7.3 (`scripts/key73_arena.py`)

Built the same way as Key 7.2: it imports `key72_arena.py` read-only (which imports Key 7.1, and so on down), re-runs every Key 7.2 layer and keeps its checks under the prefix K72:, leaving out only Key 7.2's own wall-clock check, which one timing of the whole run replaces. Layer 8:

| checks | what is re-derived |
|---|---|
| K73-CORNER-1..4 | 595: the step factors 65/49 and 16640/117649 from x = 16/49; exact energy ≤ exact convex bound on all 72 depth rows; both corner runs at depth 37 with 0 bad rows; all 5 subtree runs stitch |
| K73-OFF-1..3 | 596: 34 + 98 = 132 classes, each 2,111,320,219 lifts, 0 survivors, least bound ≥ 48; 175 cells clean at threshold 45; D − 45 recorded |
| K73-SPINE-1..2 | 597: a live walk of the three hot leaves from their children over 575's and 597's checkpoints: 27 dead sub-cones, 0 open; D − 13 tagged COMPUTER-ASSISTED |
| K73-UNIT-1..2 | 598: the unit lists rebuilt in Python, each nine-unit ledger covers every first term once; the ten-unit witnesses re-sum to 2^74, 2^75, 2^76 |
| K73-TAU-1..2 | 599: the (90, 55) checkpoint grew with no witness; the K = 25 coverage as an exact fraction; 279 stands |
| K73-OCT-1..3 | 600: the 2×2 step re-derives all 14 rows; the Q(√65) closed form; the class-sum recurrence |
| K73-V-593..599, K73-G-595..599 | every verifier record 0 FAIL; every exit gate GATE PASS |
| K73-L1..L4 | planted faults: a threshold-45 cell flipped to SURVIVORS; the closed node (9, [3, 4]) deleted; one n = 76 ledger line dropped; a₁₀ + 1 in the octic table |

`--verify`: 312 checks in about 1.4 s of CPU. `--verify --full` adds the harness self-test, a name scan of every .md in 595..600 and a .pyc scan: **320/320**. `--fault-test`: **4/4 caught**.

## 4. The clean gate (`scripts/clean_gate600.py`)

`scripts/make_gate600.py` writes it from 594's gate by literal text replacements, each asserted to hit exactly once and marked G600: the default range goes to 599, the scratch root is `/tmp/b600_cg`, Key 7.3 joins the core tier with its fault test, the name scan covers 552..600, 594's own verifier moves to the early stage (it checks that no 5NN scratch exists in /tmp, which stops being true once the pooled verifiers start), and the era stage moves 552..600 aside.

The record (run 3):

`CLEAN GATE: 5189 / 5189 live checks, all suites pass; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4, Key 7.3 fault test 4/4 -> PASSED  (2645 s)`

**It took three runs, and the first two are kept.** Run 1 (`raw/gate600_run1/`) was stopped by hand: the container had restarted mid-strike and lost the Python packages sympy, mpmath, gmpy2 and scipy, so seven old verifiers (422, 453, 462, 532, 549, 579, 589) died on imports. I reinstalled them and started over. Run 2 (`raw/gate600_run2/`) left the archive untouched and caught every fault, but scored 5187 / 5189. That was a bug in my new gate, not in the archive. 594's checker compares its lootbox against 593's stored verifier count, and 593's own re-run inside the gate rewrites that file (16 checks in-gate against the 17 recorded, because its archive-diff check only runs when it's handed a diff file). 594 had run after 593, so it saw 16 against 17, and Key 7.3 then read 594's record as a FAIL. The fix moves 594 to the very front of the early stage, on the untouched copy. Run 3 is the record above. As at 594's gate, 585's live capped-then-resumed timing test tripped once under the 3-way pool and passed on its serial re-run; both results are logged.

The full log is in `raw/gate600/` (the outer log `E2_clean_gate.txt`, the inner log `gate/inner_gate.txt`, and one stdout file per suite).

## 5. The strike's per-build exit gates

Every build 595..599 passed the same gate before the next one started: its fresh verifier with 0 FAIL, the name scan of its report with 0 hits, the harness self-test, the Key 7.2 referee (279/279), no `/tmp/b<N>_*` left, no .pyc in the folder, and an archive diff of 0 new, 0 missing, 0 changed files (size and mtime) against the snapshot of 11,113 files taken before Build 595 wrote anything. On a pass the folder was sealed by SHA-256, and every later gate re-checked the seals: 0 mutated.

## Honest tag table

| claim | status |
|---|---|
| eighth-moment class sum C_k = 3^(k−1)(a_k − b_k), the 2×2 step, the order-2 recurrence, the closed form in Q(√65) | PROVED |
| the rows k = 1..14, the folded-polynomial agreement to k = 10, the match with 590 | COMPUTER-ASSISTED |
| higher moments are run by spikes | HEURISTIC |
| κ(d) ≤ 0.909677 for d ≥ 20 (545's lattice bound, pushed to r = 12) | COMPUTER-ASSISTED |
| the gain over 0.909686 is about 9·10⁻⁶, and pushing further is spent | MEASURED |
| Key 7.3: 320/320 full, 4/4 planted faults | COMPUTER-ASSISTED |
| clean gate over 416..599: all suites pass, real tree untouched | COMPUTER-ASSISTED |
| score strict 5/7, workshop 6/7 | unchanged; no 6/7 claim |
