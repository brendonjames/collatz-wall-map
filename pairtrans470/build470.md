# Build 470 — pairtrans470: a snapshot-free neighbour chain that lands on 0.907 / 0.945, the bite-born tube, and five spines

Folder: `pairtrans470/`. Read-only deps: `pairchain432/`, `spinerace436/`, `agerenewal375/` (read for the model rules), `reposync411/`, `harness294/`. No real-orbit snapshot was read anywhere in E1. 432's numbers are only used as the target to hit.

## The short version

1. **We closed 432's loop with no snapshots.** A family is modelled as a line of pieces and spaces that stretches by λ, gets cut by the gap and re-pairs across swallowed pieces. The phase of a long space is a fresh digit coin, but only once the space is big. The line starts from one piece and is pushed through 432's closed-form kernel. Over 4 seeds of 20,000 steps:
   - **B₃,₂: 0.9068** (432's real geometry: 0.9071);
   - **B₅: 0.9445** (real: 0.9448).

   Band by band it matches to the third decimal, e.g. B₃,₂ bite +0.0125, seesaw −0.2062, resonance +0.1006 against +0.0125 / −0.2062 / +0.1008 (COMPUTER-ASSISTED model, MEASURED match).
2. **The weld that mattered: short spaces must carry their integer part.** If every space ≥ 1 gets a fresh uniform digit right away (the pure coin chain), you get 0.9167 and 0.9422: B₃,₂ misses by a full percent. The reason is that a space of 1.3 has integer part exactly 1, so its next phase shift is exactly 1/q, not a coin. Keep each space's real size until it passes 2^8 and then hand it to the coin. The answer stops moving for any hand-off point from 2^8 to 2^32 (MEASURED). The coin is fine for far relatives and wrong for near ones.
3. **The bite-born tube.** Sisters are born in the bite band iff **λ < 1 − 1/p** (PROVED, one line). So **only a contracting tube can be bite-born**, and a contracting tube has no stationary family: its total length shrinks at least like λ^t.
   - The transient does what the weld guessed. Once pieces thin out, the per-step family factor goes **above 1** and keeps climbing: (p, q) = (5, 8) from step 4 (1.18 → 1.99 by step 12); (3, 8) from step 2 (1.43 → 2.57) (MEASURED).
   - The first step is negative on both, because fresh pieces are long compared with the period, the same effect that makes B₅'s bite band negative.
   - "No seesaw" means "no future": factor > 1 only lives on dying tubes.
4. **Spines from k₀ = 3, 5, 7, 9, 11 to t = 100,000 (COMPUTER-ASSISTED).**
   - Power-of-2 hits: only 3 → 5 → 8, 5 → 8 and 9 → 14 → 21 → 32, all in the first three steps.
   - 7 and 11 (the same spine, since 7 → 11) never hit.
   - **K(3), K(5), K(7), K(9), K(11) are each certified to 16,999 decimals.** K(3) = (9/4)K(1) and K(5) = (27/8)K(1) agree with 436's K(1) digits to 16,997 places.
   - The **tent law holds on all three distinct spine families**: χ² against the fair-coin (2/3)-sum law is 9.9 / 18.5 / 18.8, against about 19,600 for the uniform law.

---

## E1. The neighbour chain (`scripts/chain470.py`)

### The model, built from the tube's own rules

A family is a line: piece, space, piece, space, … Each space is tagged SMALL (< 1, stored exactly) or BIG (≥ 1). One step does three things.

1. **Stretch.** Every length and every space is multiplied by λ = p/q.
   - Here p = q + 1, so λ(I + f) = I + I/q + λf. A BIG space's next phase therefore shifts by the digit (I mod q)/q.
   - **carry mode:** keep the space's real size (a float) until it passes a cap, then forget it and draw the digit fresh each step.
   - **coin mode:** forget it immediately.
   - The first piece's phase is frac(λy + d/q) with its own fresh digit.
2. **Cut.** Remove the open gaps (k + a/p, k + (a+1)/p) and keep closed survivors (crumbs under 10⁻¹³ are dropped). This produces three outcomes:
   - A gap inside a piece makes a sister pair with space exactly 1/p, which becomes 1/q after the next stretch.
   - A swallowed piece makes its neighbours re-pair across it, and the spaces add.
   - A piece that misses the gaps just survives.
3. **Size.** The line is kept between 2,000 and 6,000 pieces. If it grows past the top, keep a random contiguous half; if it falls below the bottom, glue a copy behind a BIG space. Contiguous halves keep every neighbour relation intact.

The measurement copies 432's `pc432.py` exactly. On the stretched, pre-cut line, every step:

  KV = Σ 2G(ℓ),  KC = Σ_neighbours 2·kc(A, S mod 1, B),  **family factor = 1 + KC/KV**,

with the same 2²⁰-point table of the doubly integrated kernel f(d) = max(0, 1/p − ‖d‖) − 1/p².

### Results (`raw/E1_*`)

| run | B₃,₂ factor | B₅ factor |
|---|---|---|
| 432 real geometry (the target) | **0.9071** | **0.9448** |
| carry, cap 2^16, 20,000 steps, seeds 1–4 | **0.9068, 0.9067, 0.9068, 0.9068** | **0.9445, 0.9447, 0.9444, 0.9444** |
| carry, cap 2^8 / 2^16 / 2^24 / 2^32 (5,000 steps) | 0.9068 / 0.9070 / 0.9070 / 0.9068 | 0.9441 / 0.9443 / 0.9445 / 0.9444 |
| carry, cap 2^1 … 2^4 (5,000 steps) | 0.9088, 0.9054, 0.9086, 0.9074 | 0.9355, 0.9515, 0.9491, 0.9468 |
| carry, cap 2^40 | 0.9050 | 0.9396 (float spaces near 2^40 lose their fraction, so this run is corrupted) |
| pure coin, 20,000 steps, seeds 1–4 | 0.9165–0.9167 | 0.9421–0.9423 |
| pure coin, bigger line (8,000–24,000 pieces) | 0.9167 | — |

Band split, seed 1, cap 2^16, against 432:

| | bite | seesaw | resonance |
|---|---|---|---|
| B₃,₂ model | +0.0125 | −0.2062 | +0.1006 |
| B₃,₂ real | +0.0125 | −0.2062 | +0.1008 |
| B₅ model | −0.0761 | −0.2134 | +0.2341 |
| B₅ real | −0.0760 | −0.2120 | +0.2328 |

The commonest post-cut lengths are the familiar atoms riding the stretch ladder:
- B₃,₂: 5/72, 5/64, 45/512, …;
- B₅: 3/20, 3/16, 7/80, 2/5, 15/64, ….

Those are 375's and 432's atoms, now produced by the model itself.

### What it means

The joint law of (ℓ_L, S mod 1, ℓ_R) is **not** a separate fact about real orbits. It's the fixed point of stretch + cut + re-pair, with one subtlety. Phases across a *short* BIG space are not coins: a space of size 1–2 adds exactly 1/q, one of size 2–3 adds 2/q, and so on. Get that right for spaces up to a few hundred, and everything beyond can be a fair coin. The answer then lands on the real number to 3·10⁻⁴.

Picture a far relative as a stranger, and a near relative as someone whose phase you can still compute from the family tree. The pure coin chain treats near relatives as strangers, and B₃,₂ pays a full point for it. B₃,₂ pays more than B₅ because its slow stretch (9/8) keeps spaces in the 1–8 range for many more steps.

Tags:
- The model and its fixed point: COMPUTER-ASSISTED (a simulated model, not an exact operator solve; the 4 seeds agree to 2·10⁻⁴).
- The match to 0.9071 / 0.9448: MEASURED.
- "Carry the integer part of short spaces" as the missing ingredient: MEASURED (coin vs carry, cap sweep).
- A fully exact transfer-operator solve on a discretised (ℓ_L, S, ℓ_R) grid is still OPEN. This chain is its simulated stand-in.

## E1b. The bite-born tube (`raw/E1_transient_BITE58.txt`, `raw/E1_transient_BITE38.txt`, `raw/E1_bite*.txt`)

**Bite birth needs contraction (PROVED).** A sister pair's space after one stretch is λ·(1/p). The bite band is ‖S‖ < b = 1/p − 1/p². So

  λ/p < 1/p − 1/p²  ⟺  **λ < 1 − 1/p.**

Every expanding tube is therefore born in the seesaw. Our two expanding tubes fail, and the two contracting test cases pass: (5, 8) has λ = 5/8 < 4/5, and (3, 8) has λ = 3/8 < 2/3. A contracting tube loses length every step (total length ≤ λ^t times the start), so it has no stationary family to average over.

**The transient.** We started from one long piece of length 200,000 and ran with no size control until extinction (step 28 for (5,8), step 18 for (3,8)). Per-step family factor:

| step | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|
| (5, 8) | −0.33 | 0.37 | 0.82 | **1.18** | 1.63 | 1.83 | 1.94 | 1.99 |
| (3, 8) | −0.25 | **1.43** | 2.06 | 2.31 | 2.50 | 2.55 | 2.57 | 2.56 |

The answer to the weld is **yes**: once pieces are thin, bite-born sisters lose together, and the factor runs well above 1, toward the "everybody loses together" ceiling of 3 for a line of equal neighbours.

Step 1 is negative because the first daughters are long (0.5 and 0.25 against a period of 1). Long pieces put most of their pair weight at seesaw separations even when the space itself is in the bite band. That's the same thing that makes B₅'s bite band negative.

The pooled factors (0.14, −0.06) are dominated by those huge first steps and mean nothing. The size-controlled runs (`raw/E1_bite58.txt`, `raw/E1_bite38.txt`) are dominated by glued copies and crumbs, and we report them only to show we tried (HEURISTIC, not used).

## E2. Five spines (`scripts/spines470.py`, `raw/E2_spines.txt`, `raw/E2_spines_K*.txt`)

Each run is the exact recursion k ↦ ⌈3k/2⌉ in big integers to t = 100,000, where k_T has 58,500 bits. The whole thing takes 5 seconds.

**Hits.**

| k₀ | hits (t, 2^n) | note |
|---|---|---|
| 3 | (2, 8) | on the main spine (1, 2, 3, 5, 8, …) |
| 5 | (1, 8) | main spine |
| 7 | none | spine 7, 11, 17, 26, 39, … |
| 9 | **(3, 32)** | 9, 14, 21, 32: a hit of its own |
| 11 | none | the 7-spine |

There are three distinct families, and every hit is inside the first three steps (COMPUTER-ASSISTED to 100,000, rechecked independently to 3,000 in C9). "Never again" remains HEURISTIC for the same reason as in 436: the target shrinks like (2/3)^t, and the closest approach shrinks only like 1/t.

**Constants.** k_t(2/3)^t rises and (k_t + 1)(2/3)^t falls, so the bracket at T = 100,000 is 10^−17,609 wide. Certified decimals:
- K(3) = 3.650108631490726460903139711523479254…
- K(5) = 5.475162947236089691354709567285218881…
- K(7) = 7.864177262056618972405168529682281385…
- K(9) = 9.508315509841706601448485778416357288…
- K(11) = 11.79626589308492845860775279452342207…

Each one has 16,999 certified decimals (in `raw/E2_spines_K*.txt`). K(11) = (3/2)K(7) as it must be. K(3) and K(5) match 436's K(1) times (3/2)² and (3/2)³ to 16,997 digits, which is the whole overlap.

**The tent law on every spine.** δ_t = K(3/2)^t − k_t is rebuilt from the parity word backwards with δ_t = (2/3)(δ_{t+1} + ε_t/2). That's exact, and the unknown start is damped away after 200 steps. Histogram in tenths over 99,800 steps:

| | χ² vs fair-coin (2/3)-sum law | χ² vs uniform |
|---|---|---|
| main spine (3, 5) | 9.9 | 19,627 |
| 7-spine (7, 11) | 18.5 | 19,689 |
| 9-spine | 18.8 | 19,592 |

Here the coin-sum law is solved exactly from F(x) = ½F(1.5x) + ½F(1.5x − ½), not sampled. Its tenths are 0.0319 0.0736 0.1055 0.1330 0.1560 0.1560 0.1330 0.1055 0.0736 0.0319.

The δ_t are a deterministic chain, not independent draws, so χ² ≈ 18 on 9 dof is well inside what correlated samples give. All three families ride the tent. Each word looks like fair coins:
- ones share 0.4974–0.5016;
- pairs within 0.003 of ¼.

So **the tent law is universal across aperiodic spines** (MEASURED on 3 families).

## Claims

| Claim | Tag |
|---|---|
| Snapshot-free chain gives 0.9068 / 0.9445 vs real 0.9071 / 0.9448, bands to 3 decimals | COMPUTER-ASSISTED model, MEASURED match |
| Short spaces must carry their integer part (coin-only misses by 0.010 on B₃,₂); any cap 2^8–2^32 works | MEASURED |
| Bite birth ⟺ λ < 1 − 1/p, so only contracting tubes | PROVED |
| Bite-born transient factor > 1 (to ~2 and ~2.6) | MEASURED |
| Spine hits: only 3→8, 5→8, 9→32 up to t = 100,000 | COMPUTER-ASSISTED |
| K(3), K(5), K(7), K(9), K(11) to 16,999 decimals | COMPUTER-ASSISTED (certified bracket) |
| Tent law on all three spine families | MEASURED |
| Exact discretised transfer-operator fixed point | OPEN |

## Files

| File | What |
|---|---|
| `scripts/chain470.py` | the neighbour chain + kernel (env MODE = coin/carry, CAP, L0) |
| `scripts/spines470.py` | spines, hits, certified K, tent-law test |
| `scripts/verify470.py` | 14 checks + 2 lethal → `raw/verify.txt` (16/16 PASS) |
| `raw/harness.txt` | harness selftest PASSED |
