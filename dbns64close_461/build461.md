# Build 461: the gap theorem closes 442's floor, and the w_min table is exact to n = 64

**Folder:** `dbns64close_461/`. **Read-only deps:** `dbns64_442/` (engine `wmin442.c`, the w_min table, the φ(g) floor lemma), `harness294/`, `reposync411/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/p0_461.py` | P0: the cross identity, the largest-gap formula against brute-force sorting, the inequality N·g < r + 2 on every N ≤ 10⁶ and on sampled cells out to q ≈ 10⁵⁴, and the corollary floor against 442's certified table |
| `scripts/wmin461.c` | E1: 442's exact w_min engine, split across 4 OpenMP threads over the first unit choice (dynamic schedule, per-thread node counters and witness slots, a shared stop flag, a wall-clock cap) |
| `scripts/verify461.py` | writes `raw/verify.txt` (8/8) |

**Raw files:** `P0.txt`, `E1_regress_61.txt`, `E1_wmin_63.txt`, `E1_wmin_64.txt`, `verify.txt`, `harness.txt`, `namescan.txt`.

## Short version

1. **442's "floor is log₂m minus the log of the local partial quotient" is now a theorem.** The key inequality is N·g < r + 2 for the largest circular gap g of N points, where N = r·q_k + q_(k−1) + s. That is sharper than the a_(k+1) + 2 the queue asked for, because r ≤ a_(k+1). (PROVED, given the largest-gap formula, which is checked against brute force.)
2. **The corollary, in closed form:** one greedy step removes at least φ ≥ log₂m − log₂(a_(k+1) + 2) − 0.136 bits. With 460's certified bound a ≤ 59,599 on every quotient up to index 25,384, that gives **φ ≥ log₂m − 16.00 for every m out to about 10¹³⁰⁰⁰ bits** (PROVED + COMPUTER-ASSISTED via 460's certificate).
3. **The table is exact through n = 64.** **w_min(2⁶³) = 10 and w_min(2⁶⁴) = 10** (COMPUTER-ASSISTED).
   - For each, the exhaustive 8-unit search is refuted: 861M nodes for 63 and 937M for 64.
   - A 9-unit witness is found instantly.
4. **E2: no second dip at 64.** w_min(2⁶⁴) = 10 = w_min(2⁶¹). The only dip in 1..64 is still n = 62 (9 terms between two 10s at 61 and 63).

## P0. The gap theorem (`raw/P0.txt`)

**Setup.** Write δ_k = |q_k·α − p_k| for the convergents of α = log₂3, and a_(k+1) for the next partial quotient. Take N points {iα}, 0 ≤ i < N, with N = r·q_k + q_(k−1) + s, where 1 ≤ r ≤ a_(k+1) and 0 ≤ s < q_k. Then the largest circular gap is g = δ_(k−1) − (r − 1)·δ_k.
- This gap formula was checked against brute-force sorting: 0 mismatches for every N from 3 to 3000, and 0 mismatches at six spot values up to N = 10⁶ (COMPUTER-ASSISTED).

**The inequality N·g < r + 2 (PROVED).** The steps:
- **The two raw ingredients.**
  - The recursion δ_(k−1) = a_(k+1)·δ_k + δ_(k+1).
  - The cross identity q_(k+1)·δ_k + q_k·δ_(k+1) = 1. Its error is 4.8·10⁻⁴⁶ at 50 digits over k < 80, which is just a sanity check: the identity itself is exact.
- **Rewrite the gap.** With a = a_(k+1), g = (a − r + 1)·δ_k + δ_(k+1).
- **Bound N.** Since s < q_k, N < (r + 1)·q_k + q_(k−1).
- **Name the pieces.** Let u = q_k·δ_k, v = q_(k−1)·δ_k and x = q_(k−1)/q_k < 1. The cross identity gives q_k·δ_(k+1) = 1 − a·u − v, which is positive, and q_(k−1)·δ_(k+1) = x·(1 − a·u − v).
- **Expand.**

  N·g < (r + 1)(a − r + 1)·u + (r + 1)(1 − a·u − v) + (a − r + 1)·v + x(1 − a·u − v).

- **Use x < 1** on the last term and collect:

  N·g < (r + 2) − u·(r² + a − 1) + v·(a − 2r − 1).

- **The last two terms are negative in both cases.**
  - If a ≤ 2r + 1, the v-term is ≤ 0 and the u-term is strictly negative.
  - If a > 2r + 1, then v < u (because x < 1), so v·(a − 2r − 1) < u·(a − 2r − 1) ≤ u·(r² + a − 1).
  - Either way, **N·g < r + 2**. ∎

**Checks.**
- A random test of the expanded algebra on 20,000 random (a, r, x, α) tuples: 0 failures (in `verify.txt`).
- Exhaustively over every N ≤ 10⁶, across 49 (k, r) cells: 0 violations. The worst N·g/(r + 2) is 0.8747.
- On sampled cells out to q ≈ 10⁵⁴: 0 violations, worst 0.9365. So the bound is within about 7% of tight in the worst cell seen.

**Corollary (PROVED).** One greedy step removes at least φ(g) = −log₂(1 − 2^(−g)) bits (442's floor lemma). Since 1 − 2^(−g) ≤ g·ln2, that gives φ ≥ −log₂g − log₂ln2. Plugging in g < (r + 2)/N and N ≥ m/log₂3:

  **φ ≥ log₂m − log₂(r + 2) − 0.136 ≥ log₂m − log₂(a_(k+1) + 2) − 0.136.**

Here 0.136 = log₂log₂3 + log₂ln2, which works out to 0.6650 − 0.5288.

**How close is the closed form to 442's certified floors?**

| log₂m | local quotient | closed form / log₂m | 442 certified |
|---|---|---|---|
| 13.56 | 23 | ≥ 0.6475 | 0.7842 |
| 20 | 55 | ≥ 0.7016 | 0.8238 |
| 64 | 55 | ≥ 0.9067 | 0.9497 |
| 128 | 964 | ≥ 0.9215 | 0.9793 |
| 512 | 2436 | ≥ 0.9778 | 0.9834 |

The closed form is weaker than the certified numbers at small m, as it should be: it throws away the s and x slack. But it holds everywhere at once and converges to the same place. Combined with 460's certificate (no partial quotient above 59,599 up to index 25,384), the deficit is **at most 16.00 bits per greedy step for every m up to about 10¹³⁰⁰⁰ bits**. Wherever the local quotient is smaller, the deficit is smaller too.

**What this means in shop terms.** The greedy step can only be robbed by one thing: a big partial quotient in log₂3 near the current scale. That robbery is logarithmic in the quotient, and the bound counts it to the exact bit.

## E1. Parallel exact search for n = 63 and 64

**Engine.** It is 442's `wmin442.c`, unchanged in its search logic. The top-level unit choice is split across 4 threads with a dynamic schedule. Each thread keeps its own node counter and witness slot, and a shared stop flag ends all threads on the first witness. The 2-unit / 3-unit residue tables are the same as 442's: the pair sums of all units below 2^n, and the cost table mod M = 2¹⁰·3⁵ = 248,832.

**Regression (`raw/E1_regress_61.txt`).** n = 61, 8 units: REFUTED after exactly **727,382,971 nodes**, the same count as 442's single-thread run, in 117 s. The parallel split visits the same tree.

**Results (COMPUTER-ASSISTED).**

| n | 8 units | 9 units | w_min(2ⁿ) |
|---|---|---|---|
| 63 | REFUTED, 861,167,401 nodes, 157 s | witness in 85 nodes | **10** |
| 64 | REFUTED, 936,532,099 nodes, 243 s | witness in 21 nodes | **10** |

**The witnesses.** Each is written as 2ⁿ = 1 + 9 units, and `verify461.py` re-sums both independently in Python big integers:
- 2⁶³ = 1 + 2⁵⁵3⁵ + 2²⁷3²⁰ + 2¹²3²³ + 2¹⁵3¹⁵ + 2²⁸ + 2¹¹3⁷ + 2⁷3⁶ + 2²3⁶ + 3³
- 2⁶⁴ = 1 + 2¹⁸3²⁹ + 3³⁷ + 2³⁸3⁹ + 2⁸3²² + 2⁹3¹⁷ + 2·3¹⁹ + 2·3¹⁵ + 2¹⁴3⁶ + 2¹⁵·3

**The full table for n ≤ 64 is now exact.** The new tail is …, 60 → 9, **61 → 10, 62 → 9, 63 → 10, 64 → 10**.

442 left 63 and 64 bracketed at 9 ≤ w ≤ 11 and 9 ≤ w ≤ 10. Both brackets are now closed at 10. Four threads turned 442's capped hunts into 2.5 and 4 minute refutations.

## E2. A second dip at 2⁶⁴?

**No (COMPUTER-ASSISTED).** w_min(2⁶⁴) = 10 = w_min(2⁶¹).
- n = 62 is still the only place in 1..64 where one more bit costs one fewer term.
- The 9-term window opened at 53 and closes for good at 63. From 61 on, the steady state is 10 terms, with a one-off 9 at 62.

**A hunch worth a later build (HEURISTIC).** The 62 dip looks like a lucky alignment: its witness uses 3³⁷ and 3²¹, and 2⁶² sits close to a mix of powers of 3. Nothing like that exists at 63 or 64. The cheap test would be to scan n = 65..72 for 9-unit witnesses only. Witnesses come back in milliseconds when they exist, so dips are cheap to find even when refutations are expensive.

## Controls

- `raw/harness.txt`: SELFTEST PASSED.
- `verify461.py` 8/8 PASS:
  - the P0 lines;
  - the algebra random test;
  - an engine test at n = 53 (7 units refuted, 8-unit witness, matching 442's w_min = 9);
  - the 61 node-count regression;
  - the independent re-sum of both new witnesses.
- `raw/namescan.txt`: clean.

## Claim tags

| claim | tag |
|---|---|
| N·g < r + 2 (hence < a_(k+1) + 2) given the largest-gap formula | PROVED |
| largest-gap formula | COMPUTER-ASSISTED (brute force, N ≤ 3000 and spot N ≤ 10⁶) |
| φ ≥ log₂m − log₂(a_(k+1) + 2) − 0.136 | PROVED |
| φ ≥ log₂m − 16.00 for m up to about 10¹³⁰⁰⁰ bits | PROVED + COMPUTER-ASSISTED (460's quotient certificate) |
| w_min(2⁶³) = w_min(2⁶⁴) = 10; table exact for n ≤ 64 | COMPUTER-ASSISTED |
| no second dip at 64 | COMPUTER-ASSISTED |
| 62's dip is a one-off alignment | HEURISTIC |

## Next doors

1. Prove the largest-gap formula from scratch inside this project (a short induction on the convergent ladder), so the P0 theorem stands with no computer step.
2. Run the cheap dip scanner: n = 65..80, 9-unit witnesses only, with a 60 s cap each.
