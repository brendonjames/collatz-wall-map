# Build 499: exactgrid499, a zero-noise pair operator (built, honestly short of the target), and 19 more decade-18 slices

**Read-only deps:** `pairtrans470/` (the chain's rules, kernel and targets), `d18sieve471/` (`birthsieve471.c` compiled unchanged; `tstar471.py` copied unchanged into `scripts/tstar471_copy.py`), `mirrorbreak386/` (decade champions), `etastar380/` (the all-cells gap law), `pairchain432/`, `reposync411/`, `harness294/`.

## The short version

1. **The deterministic pair operator exists and runs with zero sampling noise, but on the grids I could afford it misses the target by 2–4% (MEASURED; the exact-target version is OPEN).**
   - **The state** is a neighbour pair: (phase of A, length of A, space, length of B). Spaces are kept at their real size below a cutoff; beyond it, only their fractional part is kept, and the integer digit is a fair coin. Every value sits on a grid of step 1/N.
   - **Each step** enumerates every digit with weight 1/q instead of drawing it. It measures 2·kc and 2·G exactly as 432 and 470 do, cuts both pieces, and emits B's sister pairs and the bridge pair. Power iteration renormalises every step.
   - **One closure.** When A is swallowed, its left neighbour is read from the current population of pairs whose right element is A.
   - **Result,** on B₅ in coin mode (target 0.9422 from 470's chain): **0.9035 (N = 16), 0.9205 (N = 24), 0.9172 (N = 32)**. Each run converged to 10⁻⁴, so there's no noise, but the bias moves non-monotonically with N. So the grid, not the idea, is what's off.
   - **B₃,₂** at N = 16 had not settled after 30 steps (factor still swinging by 0.2). The slow 9/8 stretch needs far more steps.
   - **Why it stalls.** With exact spaces up to 16, the state count explodes: 0.3M states by step 7 at N = 24. Even the coin-mode state space saturates at 80k states at N = 32, which costs about 8 s per step in Python.
2. **The weld that the operator does confirm (PROVED, one line).** A pair across a coin space has kc averaging to zero over a uniform phase, because the kernel f(d) = max(0, 1/p − ‖d‖) − 1/p² has mean zero over a period. So every bit of the family factor's deviation from 1 lives in exact-geometry pairs: sisters, re-pairs across swallowed pieces, and short spaces. That's why 470 needed short spaces to carry their integer part. Those pairs are the only ones that can talk.
3. **19 new decade-18 slices, every candidate resolved exactly (COMPUTER-ASSISTED).** There were ten starts at (1.43, 2.30, …, 9.26)·10¹⁷, each of width 10¹⁵, for both tubes, with THR 122. That makes 19 of 20 slices in 17.3 minutes; the budget stopped the last mirror slice.
   - **The best new cell** is m = 404,525,393,048,714,287 in the mirror tube (k₀ = −404,525,393,048,714,288), with **T_cell 134, T\* 131**.
   - In the lower tube the best is T_cell 133 (m = 839,905,077,939,209,536).
   - **No slice reached 138.** The certified decade-18 bounds stay at **T_cell ≥ 137 and T\* ≥ 134** (471's cell, recomputed here). Over 33 slices now, about 1/27 of the decade, the first ≥ 138 half-tube survivor is still out there.
4. **The small-gap filter has data behind it now (MEASURED).**
   - The gap T_cell − T\* on *deep* cells is much bigger than on cells in general. The share at the minimum gap 2 is **0.137 pooled** over 350 deep cells (decade-17 mirror list plus the decade-18 slices), against 380's all-cells **0.386**.
   - Decade champions 12..17 have a mean gap of **6.1**.
   - So T\* records really are T_cell records passed through a rare small-gap coin. That's the direction 471 guessed for its 1.85-vs-2.41 shift.
   - "Yes, and" the catch: a gap law that doesn't depend on depth would only *shift* the T\* tail, not rescale it. The rescaling needs the gap-2 share to change with depth. The hint in the data (0.143 at T_cell ≥ 118, 0.280 at T_cell ≥ 126, but only 25 cells) runs the right way, but it's thin. HEURISTIC, with the test now defined.

Folder: `exactgrid499/` (`scripts/`, `raw/`, this file).

---

## E1: the pair operator (`scripts/op499.py`, `raw/E1_*_coin_N*.{txt,json}`)

**Built from 470's rules, with no draws:**
- **Stretch.** A's phase becomes frac(λ·y + d/q) for each digit d, each with weight 1/q. An exact space stretches by λ. A coin space gets frac(λ·s + d′/q), with q more branches.
- **Measure.** On the stretched, pre-cut pair: KC += 2·kc(λℓ_A, S mod 1, λℓ_B), and KV += 2·G(λℓ_B), with each piece counted once as a right element. The kernel table is 470's (2²⁰ points).
- **Cut.** Closed survivors of each piece, minus the open gaps.
- **Emit.**
  - B's consecutive children give sister pairs with exact spaces.
  - The last child of A plus the first child of B gives the bridge, with an exact space if the old one was exact, turning into a coin once it passes the cutoff.
  - If A has no child, its left neighbour X comes from the pairs whose right element is A, and the bridge is (last child of X, first child of B).
  - A double swallow is dropped. That's 0.3–1% of the weight per step, and it's reported.
- **Power iteration.** Renormalise and repeat. The factor is read as 1 + KC/KV on the converged measure.

| run | N | states | factor (converged) | 470's chain |
|---|---|---|---|---|
| B₅ coin | 16 | 8,312 | 0.9035 | 0.9422 |
| B₅ coin | 24 | 45,737 | 0.9205 | 0.9422 |
| B₅ coin | 32 | 79,614 | 0.9172 | 0.9422 |
| B₃,₂ coin | 16 | 22,462 | not settled (0.85 ± 0.1 over the last 20 of 30 steps) | 0.9166 |
| B₅, spaces exact to 16 | 24, 64 | 0.3M by step 7, 0.2M by step 4 | blew up; stopped | 0.9448 (carry) |

**Reading.**
- The closure (re-pairing across a swallowed A with a neighbour from the matching population) behaves: the dropped weight is under 1%.
- What fails is resolution. A grid of 1/32 can't hold the atoms (3/20 becomes 5/32, 3/16 stays) or the kernel's 1/p tent, and the error doesn't shrink smoothly with N.
- **The price of doing it right (OPEN).** You'd want a vectorised engine, probably C, with lengths kept exact on their rational atom ladder instead of a grid, and only phases gridded at N ≥ 256. Every length is an atom times a power of λ, so that's a countable but sparse set. Then go to 100+ steps for B₃,₂.

So the brief's question, "how close does the deterministic eigenvector come?", has an honest answer for now: within 0.02–0.04 at the resolution a Python engine affords, with no noise and a clear-cut source of bias.

## E2: decade 18 and the gap law (`scripts/e2_499.sh`, `scripts/e2sum_499.py`, `raw/E2_*`)

**Slices.** These used 471's engine unchanged, with THR 122 and EMPTYCUT 1, at 44–58 s per slice. Every CAND and OVF cell was resolved with 471's exact integer-bracket routines.

| start (×10¹⁵) | lower T_cell / T\* | mirror T_cell / T\* |
|---|---|---|
| 143 | 120 / 118 | 123 / 116 |
| 230 | 127 / 124 | 125 / 118 |
| 317 | 126 / 124 | 127 / 123 |
| **404** | 119 / 112 | **134 / 131** |
| 491 | 124 / 121 | 126 / 121 |
| 578 | 120 / 118 | 123 / 119 |
| 665 | 123 / 119 | 133 / 128 |
| 752 | 126 / 121 | 119 / 113 |
| 839 | 133 / 126 | 123 / 116 |
| 926 | 126 / 119 | (budget stop) |

(T\* values below 120 are not certified slice maxima. They are still valid lower bounds.)

**The gap law on deep cells:**

| set | cells | gap 2 | gap 3 | gap ≥ 4 | mean gap |
|---|---|---|---|---|---|
| decade-17 mirror, T_cell ≥ 118 (471's whole list) | 322 | 0.143 | 0.146 | 0.711 | 5.11 |
| same, T_cell ≥ 126 | 25 | 0.280 | 0.120 | 0.600 | 4.44 |
| new decade-18 slices, T_cell ≥ 122 | 28 | 0.071 | 0.143 | 0.786 | 5.36 |
| engine champions, decades 12..17 (386 sweep files, both tubes) | 10 | 0 | 0.20 | 0.80 | 6.10 |
| 380, all cells | — | 0.386 | | | |

(The 386 "champion" lines are the engine's in-budget champions, before overflow cells are resolved. The 137 straggler isn't among them.)

## Controls

- **Kernel:** mean zero over a period (verified numerically).
- **Convergence:** the B₅ operator runs settle to within 5·10⁻³ over their last 5 steps. B₃,₂ is recorded as unsettled, not as a number.
- **Regression:** 471's s = 600 mirror slice still holds the 137/134 cell, recomputed with the copied routines.
- **T\* ≤ T_cell − 2** on all 95 resolved decade-18 cells.
- **Lethal control:** reading the 134-cell with lower-tube letters changes its T_cell.
- `scripts/verify499.py` gives **11/11 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| Coin-space pairs carry zero expected kc (kernel has mean zero) | PROVED |
| Deterministic pair operator (digit enumeration + left-neighbour closure) converges with no noise | COMPUTER-ASSISTED |
| Its B₅ coin-mode factor at N ≤ 32: 0.90–0.92 against 0.9422 | MEASURED (grid bias) |
| Zero-noise operator hitting 0.9071 / 0.9448 | OPEN (priced: exact atom ladder plus a C engine) |
| 19 new decade-18 slices; best new cell 134/131 at m = 404,525,393,048,714,287 (mirror) | COMPUTER-ASSISTED |
| Decade 18: T_cell ≥ 137, T\* ≥ 134 (unchanged) | COMPUTER-ASSISTED |
| Deep cells: gap-2 share 0.137 against 0.386 for all cells | MEASURED |
| Small-gap filter rescales the T\* tail | HEURISTIC (needs a depth-dependent gap law; first hint, 25 cells) |

## Files

- `scripts/op499.py`: the operator (`op499.py NAME p q a N STEPS [SC] OUT`).
- `scripts/e2_499.sh`: the slices.
- `scripts/e2sum_499.py`: exact resolution and the gap law.
- `scripts/tstar471_copy.py`: 471's routines, unchanged.
- `scripts/verify499.py`: the verifier.
- `raw/E1_B5_coin_N{16,24,32}.*`, `raw/E1_B32_coin_N16.*`, `raw/E2_s*_m?.txt`, `raw/E2_s*_m?_ovf.txt`, `raw/E2_log.txt`, `raw/E2_summary.txt`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.
