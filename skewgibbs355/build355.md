# Build 355: the binary-weight potential on the skew shift. It has infinite memory, the bulk still decays at 27/32, and the worst case is still dead

Folder: `skewgibbs355/`. The script is `scripts/skewgibbs355.py`, raw output is in `raw/`, and this file is the write-up.

**Synced from disk first:**
- `skewgalois354/`;
- `skewduality352/` (the brief's `skewseam352/` doesn't exist);
- `physpart327/`: its build doc, `gibbs327.c` (the machine definitions B32 and B32P) and `desert327.py`;
- `pingpongtree319/`, `cantor89_315/`, `harness294/`.

All tree data uses exact integers. The partition functions are summed in floating point from exact integer weights.

---

## The short version

1. **Your variation discovery is right, on both rings (PROVED + MEASURED).**
   - **Ceiling ring.** The integer with skew word 1 0^∞ is **−1/3**: 0 maps to 1 and then to 0 forever, and k₁ = 0 forces k₀ = −1/3. Its binary digits are 1010101…, which is infinite weight.
     - So flipping the oldest skew digit, with everything after it held at 0, flips the binary bit b_m at **every even depth m**.
     - With random later digits, the flip changes b_m in **66% of words at m = 8, 16, 32, 64 and 128**. That's a flat line, with no decay.
   - **Relay.** Flipping the oldest letter changes the current coin c_m in **40–48% of words**, from m = 4 to m = 32, again with no decay.

   The pulled-back weight potential has **infinite range** on the skew shift. The standard "summable variation ⇒ spectral gap" route never gets started.

2. **Finite-memory transfer matrices still capture the bulk exactly (MEASURED).**
   - **B₃,₂ at ρ = 1/2.** I built λ₁(A_k) from relay trees pooled over m = 14..17. It runs **0.8468 → 0.8500 for k = 0..10**, flat to within 0.4%, against 27/32 = 0.84375. The last ten letters carry essentially no information about the next coin's cost. The direct step ratios over m = 10..17 average 0.843.
   - **Positive-ghost control B32P.** λ₁(A_k) → **1.0001** at ρ = 1/2 and **1.0000** at ρ = 1/4. The ghost context (L′)¹⁰ carries **28%** (ρ = 1/2) and **72%** (ρ = 1/4) of the weighted mass, with local growth exactly 1 + ρ, because its coin is always the free one.

   So A_k separates the two machines immediately, **already at k = 0** (0.847 vs 1.003). The memory window doesn't do the separating. The ghost does.

3. **The half-tube partition function over odd k₀, exact to m = 28.**
   - Z(1/2) grows about **1.14× per step** (prediction 9/8).
   - Z(1/3) creeps up about **1.04× per step**, close to critical.
   - Z(1/4) is nearly flat: **0.0817 → 0.0736 over m = 10..28**, about 0.994 per step. The independent-bit model predicts 15/16.
   - Z(1/8) decays at 0.927.

   So the critical ρ sits a little *below* 1/3. Low-weight odd cores are over-represented in the tube compared with independent bits.

4. **The odd minimum weight climbs, slowly (MEASURED).** s_min^odd(m) = 1, 2, 3, 4, first reached at m = 1, 4, 10, 22, and still 4 at m = 28. The minimizers are the small champions themselves: 5, 9, 13, 265, 53, **149**. The steps come at roughly doubling depths, which suggests about log₂m growth.

   The implication s_min^odd → ∞ ⟹ no positive survivor is PROVED. An even k₀ = 2ᴮu rides B free zeros and then becomes the odd 3ᴮu, so odd cores are all that matter. But the converse isn't automatic, and **s_min^odd → ∞ is really a statement about sparse integers**: for each K, odd integers of popcount ≤ K have bounded half-tube depth.

5. **E2: every fixed-horizon worst-case bound is the zero-desert quantity, so it's dead (PROVED).** sup_α (L^k 1)(α) is literally max_σ M_k(σ; ρ), and 327 proved that ≥ 1 at every k. The A_k numbers are *averages* and work fine. The infinite range in P0 is why no off-the-shelf theorem upgrades the average into a proof.

**Wall break: No.** The picture is now complete on three levels:
- the potential remembers forever;
- the bulk forgets anyway (27/32);
- the worst case is pinned at 1 by steered deserts.

A proof has to be an averaging argument that copes with infinite memory.

---

## P0. Infinite range (`raw/P0.txt`)

### P0.1 Ceiling ring (PROVED + MEASURED)

On M̂_{3/2}⁺, each new skew digit ε_m fixes one new binary bit b_m = ε_m ⊕ P_m(b₀..b_{m−1}). The potential is φ_m = b_m·log ρ.

- **The witness.** T⁻¹(1 0^∞) = −1/3, because (3k + 1)/2 = 0 forces k = −1/3. Mod 2⁶⁴ it equals 6148914691236517205, and its bits are 1010…10. T⁻¹(0^∞) = 0 has all bits 0. Two skew words that differ only in the oldest digit therefore give **different b_m for every even m**, so var_m(φ) = |log ρ| for every m. **PROVED.**
- **Typical words.** For 2,000 random contexts per m, flipping ε₀ changes b_m in:

| m | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| fraction | 0.745 | 0.661 | 0.667 | 0.660 | 0.664 | 0.661 |

It settles at about **2/3**, not 0.

### P0.2 B₃,₂ relay (MEASURED)

I built the residue for a random letter string, flipped the first letter, rebuilt, and compared the current coin c_m = (3 − R^m(r)) mod 4:

| m | 4 | 8 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|---|
| coin changes | 0.404 | 0.430 | 0.468 | 0.465 | 0.453 | 0.482 |

There's no decay. Mechanically, ε_t depends on the bits up to t (it's triangular), while the coin reads the *top* carry of an integer of size about 9ᵐ. A low bit flipped at t = 0 propagates through every multiplication by 9.

**Consequence.** Bounded-variation spectral theory for the skew-shift transfer operator doesn't apply. That's not because the operator lacks a gap. It's because the hypothesis that would *give* one automatically fails.

---

## E1. Finite-memory transfer matrices (`raw/E1.txt`)

**Construction.** I grew the relay tree exactly to m = 18 (2¹⁸ nodes), each node weighted ρ^{S₂(r)}. At depths m = 14..17, for every node, I recorded its last k letters (the context), its weight, and the weight ρ^{S₂(t)} carried into each child letter. Then:

  A_k[s, s′] = (Σ over nodes with context s of weight × child cost into letter a) / (Σ over the same nodes of weight), with s′ = s[1:]a.

The leading eigenvalue is the growth rate that a k-memory model of the cost predicts.

| machine | ρ | λ₁(A_k), k = 0, 2, 4, 6, 8, 10 | direct step ratios, m = 10..17 |
|---|---|---|---|
| B₃,₂ | 1/2 | 0.8468, 0.8468, 0.8469, 0.8477, 0.8488, **0.8500** | 0.827–0.850, mean 0.843 |
| B₃,₂ | 1/4 | 0.4453, 0.4475, 0.4532, 0.4738, 0.5052, 0.5771 | 0.395–0.483, mean 0.444 |
| B32P | 1/2 | 1.0025, 1.0077, 1.0085, 1.0032, 1.0008, **1.0001** | 0.974–1.039 |
| B32P | 1/4 | 0.9902, 0.9999, 1.0002, 1.0000, 1.0000, **1.0000** | 0.962–1.038 |

**Reading it.**
- **B₃,₂ at ρ = 1/2.** Flat at about 0.847 for every k. That's 327's "the coin forgets the weight", seen at every memory depth up to 10: conditioning on ten letters of history doesn't move the coin's cost.
- **B₃,₂ at ρ = 1/4.** The eigenvalue drifts upward with k, 0.445 → 0.577, and |λ₂/λ₁| → 0.999. At k = 10 there are 1,024 contexts sharing a weight dominated by very few low-weight nodes, so the large-k numbers are fitting noise in rare contexts. The trustworthy values are k ≤ 4, at 0.445–0.453. That matches 327's finding that cooling biases the coin, and that the step ratio at ρ = 1/4 (0.444 here) sits below the uniform-coin value 0.488.
- **B32P.** It's at 1 from k = 0. The context (L′)¹⁰ holds **28.3%** of the weight at ρ = 1/2 and **71.8%** at ρ = 1/4, matching 327's 27% and 73%. Its local growth is exactly 1.4999 and 1.2500 = 1 + ρ: on the ghost path the coin is always 0, so both children cost ρ⁰ and ρ¹.

The brief predicted λ₁ climbing 0.89 → 0.94 → 0.98 on B32P as k grows. It doesn't climb. The ghost dominates the pooled weighted measure at depth 14–17 from the start, so even k = 0 sees growth 1. **The separation is a fact about the measure, not about the memory window.**

### E1h. The half-tube partition function over odd cores (`raw/E1h.txt`)

Z_m(ρ) = Σ ρ^{S₂(k₀)} over odd legal residues k₀ < 2ᵐ, built exactly with the residue tree.

| m | # odd | Z(1/2) | Z(1/3) | Z(1/4) | Z(1/8) | s_min^odd | minimizer |
|---|---|---|---|---|---|---|---|
| 4 | 3 | 0.625 | 0.259 | 0.141 | 0.0332 | 2 | 5 |
| 10 | 30 | 1.234 | 0.240 | 0.0817 | 0.00753 | 3 | 13 |
| 16 | 340 | 2.845 | 0.331 | 0.0905 | 0.00632 | 3 | 265 |
| 22 | 3870 | 6.513 | 0.436 | 0.0892 | 0.00342 | **4** | 53 |
| 28 | 44063 | **13.46** | **0.481** | **0.0736** | **0.00191** | 4 | **149** |

**Rates over m = 10..28** (geometric mean per step), against the independent-bit prediction ((1 + ρ)/2)·(3/2):

| ρ | measured | predicted |
|---|---|---|
| 1/2 | 1.142 | 1.125 |
| 1/3 | 1.039 | 1.000 |
| 1/4 | 0.994 | 0.9375 |
| 1/8 | 0.927 | 0.844 |

At every ρ the tube keeps more low-weight mass than independent bits would. Survival in the half tube **correlates with low binary weight of k₀**. That makes sense: legal skew words are zero-heavy (no "11"), and zero digits come cheaply from sparse cores. So the critical ρ_c is a bit below 1/3, and Z(1/4) is still essentially flat at m = 28. **"Z_m(1/4) → 0" is not established here.**

**The minimizers are the small champions.** A residue r < 2ᵐ with weight s that's legal at depth m is just the integer r surviving m digits. So s_min^odd(m) is the smallest popcount among odd integers below 2ᵐ that survive m digits. The minimizers 5, 9, 13, 265, 53, 149 are exactly 321's early champions and their kin. The weight histogram at m = 28 has mean 13.8 (about m/2), with four residues of weight 4.

**E2 claim (PROVED).** If some positive integer k survives forever, write k = 2ᴮu with u odd. After B free zero digits it becomes 3ᴮu, which is odd and also survives forever: the tail rule is inherited by shifts, and C1 shows depth(2ᴮ) = B + depth(3ᴮ) exactly. Its residues then keep weight ≤ S₂(3ᴮu) at every depth. So **s_min^odd(m) → ∞ ⟹ no positive survivor.** The converse would need every popcount class to have bounded depth, which is a sparse-integer statement and strictly stronger. 352 found odd popcount-4 integers surviving to depth 35 and popcount-5 beyond 40. Measured growth: s_min reaches 2, 3, 4 at m = 4, 10, 22, roughly doubling each time.

---

## E2. Why the three facts fit together (PROVED)

1. **Worst case.** Starting from a node σ, the k-step transfer sum is (L_φᵏ1)(σ) = Σ over k-step descendants of ρ^{weight added} = M_k(σ; ρ), which is 327's quantity. So "sup_α (L_φᵏ1)(α) < 1 for some k" says exactly "max_σ M_k < 1". 327 proved sup_m max_σ M_k ≥ 1 for every fixed k, using steered zero-cost deserts. C4 re-checks the slice N = 2^{3m+2} − 9: it relays 4, 6, 11, 19 steps at m = 2, 4, 8, 16. **Dead for every k.**
2. **Infinite memory (P0).** There's no finite k at which the potential stops depending on the past, so there's no finite-state model that is exact. The usual escape (bounded variation ⇒ the operator acts like a finite-state one up to small errors) is shut.
3. **Bulk (E1).** Averaged over the weighted measure, the next coin's cost is independent of the last ten letters (0.847 at every k). The decay 27/32 is an *average* over a cloud that forgets. That's an averaging fact without a worst-case counterpart.

**So what a proof needs** is a bound on Σ_W ρ^{S₂(r_W)} that averages over the cloud, using the *mixing* of carries (what makes c_m look uniform). It can use neither worst-case contraction (killed by 1) nor finite-memory approximation (killed by 2). That's a precise job description, and it's exactly what 315's 27/32 tilt constant measures.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

- **Even vs odd cores.**
  - depth(2ᴮ) = 6, 15, 23, 43, 83, 163 at B = 5, 10, 20, 40, 80, 160, which is B + O(1).
  - depth(3ᴮ) at the same B is 1, 5, 3, 3, 3, 3.
  - S₂(3ᴮ) = 6, 9, 17, 28, 67, 124.

  So weight-1 even numbers ride free zeros and then die as odd cores of weight about (log₂3ᴮ)/2. Metering odd k₀ is the right move.
- **C2 (full alphabet):** Z_m(ρ) over odd k₀ < 2ᵐ = ρ(1 + ρ)^{m−1} exactly (ρ = 1/2, 1/4; m = 5, 10). With no slivering, nothing decays below ρ = 1.
- **B32P ghost:** 7 ↦ 7 exactly, and the path of 7 has weight 3 forever, so Z_m(ρ) ≥ ρ³ for every m. That's the floor the A_k eigenvalue = 1 sees.
- **Steered desert (Build 300):** N = 2^{3m+2} − 9 relays 4, 6, 11, 19 steps at m = 2, 4, 8, 16. Steering keeps buying zero-cost depth.
- **Harness:** `blindspot_harness.py --selftest` → **SELFTEST PASSED**.

B₅ and B₅,₂ weren't re-run here. Their weighted-coin tables are in `physpart327/raw/h_B5.txt` and `h_B52.txt`, and nothing in this build depends on them.

---

## Audit 269 table (Build 355)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | infinite-range variation on both rings (witness −1/3 with bits 1010…; PROVED); sup (L^k 1) = max M_k, dead by 327; s_min^odd → ∞ ⟹ no positive survivor; even cores reduce to odd cores (PROVED) |
| **B** (heights and size) | odd cores 3ᴮ carry weight about 0.79·B·(1/2) |
| **C** (statistics) | λ₁(A_k) = 0.847 flat in k ≤ 10 on B₃,₂ (27/32); B32P = 1.000; half-tube Z rates 1.142 / 1.039 / 0.994 / 0.927 at ρ = 1/2, 1/3, 1/4, 1/8, all above independent bits (MEASURED) |
| **D** (finite window) | relay trees to m = 18; half-tube residue trees to m = 28; s_min^odd = 4 at m = 22..28 (COMPUTER-ASSISTED) |
| **Closure axis** | C2 exact (1 + ρ) law; B32P ghost floor ρ³ |
| **Empty cell** | **Still empty.** New target: s_min^odd(m) → ∞ on the half tube, a sparse-integer statement (every popcount class has bounded depth) that would close it. |

## Standing benchmarks after 355

| Benchmark | Before | Now |
|---|---|---|
| Weight potential on the skew shift | — | **infinite range (PROVED), flip effect 2/3 and 0.45 forever** |
| B₃,₂ bulk decay | 27/32 (315, 327) | **same, and memory-independent to k = 10** |
| Ghost detection by A_k | — | **immediate (k = 0), via the measure** |
| Half-tube weight partition | — | **Z(1/4) flat to m = 28; ρ_c just below 1/3** |
| Half-tube odd minimum weight | — | **1, 2, 3, 4 at m = 1, 4, 10, 22** |
| Wall break | No | **No** |

## What I'd weld next

- **Sparse integers in the half tube, by popcount.** For each K, compute the supremum of depth over odd integers of popcount K, using the gap structure (2^{a₁} + … + 2^{a_K}, with the gaps as free parameters). With K fixed the search is over K − 1 gaps, and the depth should be governed by how 3/2 powers smear each isolated bit. If depth(K) is provably finite for each K, that's s_min → ∞, and the half tube closes.
- **Why low weight helps survival.** Z(1/4) is flat where independent bits predict decay at 15/16. Measure the correlation between S₂(k₀) and depth directly, using the residue tree at fixed m, and find the mechanism. My guess is that sparse k₀ keep x_t's low bits sparse for a while, which makes zero skew digits cheap.
