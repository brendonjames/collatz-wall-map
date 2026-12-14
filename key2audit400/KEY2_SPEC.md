# Key 2.0: the bi-ended pinned carry-tax space (Build 400)

*Every statement carries its tag. Check ids refer to `key2audit400/scripts/key2_scoreboard.py --verify` (S01–S24) and `naive_key2_check.py` (P0 a–c). Exact integers throughout.*

## 1. The object

A **pinned relay** is one letter-restricted branch of a skew ring. Here are the two run in this build:

| relay | ratio | letters | ghosts |
|---|---|---|---|
| B₃,₂ | 9/8 | y ≡ 3 mod 8 ↦ (9y + 5)/8, y ≡ 7 ↦ (9y + 9)/8; centred z = y + 7 gives z ↦ (9z ∓ 2)/8 | −5, −9 |
| B₅ | 5/4 | y ≡ 3 mod 4 ↦ (5y + 1)/4, y ≡ 1 ↦ (5y + 3)/4 | −1, −3 |

**Depth-m cylinders (PROVED).** Lifting is one line: T^m(r + q^m j) = T^m(r) + p^m j. So each live class mod q^m has exactly one child per letter, and there are 2^m live classes. The same 2-child law runs the #406 tree, one level shifted: 2^(m−1) live n-classes mod 2·3^(m−1) (S19).

**The three ends of a cylinder C_m(ω):**
1. **Its past shadow η₋(ω):** the q-adic point the cylinder shrinks to. This is Key 1's coordinate.
2. **Its thinness:** the count 2^m against q^m. This is Key 2-naive's score.
3. **Its carry tax** τ_m(ω) = min{S₂(y₀) : y₀ ≥ 1, y₀ ∈ C_m(ω)}. For q a power of 2 this is exactly S₂(r_m(ω)), the digit sum of the class representative in [1, q^m), because adding q^m·t only adds bits above (PROVED). For #406 the analogue is the ternary digit sum.

**Score:** τ_m* = min over live cylinders of τ_m(ω).

## 2. Theorems

**K2.0 (monotone tax), PROVED.** A child's residue is its parent's plus q^m·j, so its low bits are the parent's: τ_{m+1}(child) ≥ τ_m(parent), and τ_m* is non-decreasing. [S15, S11]

**K2.1 (bounded tax ⇔ eternal positive point), PROVED for cylinder-closed targets with no trivial positive eternal point.**

- (⇒) If y₀ ≥ 1 is eternal, it lies in one cylinder at every depth, so τ_m* ≤ S₂(y₀).
- (⇐) Suppose τ_m* ≤ B for all m, with witnesses y_m. The positive integers of weight ≤ B are closed in ℤ₂: a 2-adic limit of sets of at most B bit positions is again such a set. So a subsequence converges to some y* ≥ 0 of weight ≤ B. The eternal set is an intersection of closed cylinder unions, so it contains y*. y* = 0 is excluded because 0 is not a relay residue. So y* is a positive eternal point.

This applies to the B₃,₂ pinned relay. Every periodic word of length ≤ 12 lands in [−9, −5], and all periodic points are ≤ 0 (349), so its trivial set among positives is empty. [S14, S16]

**K2.1′ (the trivial-shadow dichotomy), PROVED.** If the target has a positive trivial eternal point y_T, its shadows y_T + q^K·w keep the tax bounded whether or not a nontrivial point exists. Example: #406's n = 8 has shadows n = 8 + 2·3^(m−1) with 2ⁿ ≡ 256 mod 3^m and S₃(n) = 6 for every m ≥ 3. [S17]

So on targets with a trivial point, Key 2.0 must be run with the trivial cylinders removed. Bounded tax then means one of two things:
- a nontrivial eternal point exists, or
- bounded-weight survivors peel off the trivial point ever later.

**K2.1″ (real-size cones), HEURISTIC scope.** The 3x+1 excursion cone and the 3/2 half tube are not cylinder-closed: survival depends on real size. For example, 2^B rides B free steps with weight 1 and converges to 0 in ℤ₂ (S21). There K2.1 is only usable on odd cores, which is 355's s_min^odd.

## 3. Lethal controls under Key 2.0

| control | τ_m* | verdict | truth | check |
|---|---|---|---|---|
| C1 base 4 / 4:2 | 1 (4^k) for all m | bounded | eternal positives exist | S01, S02 |
| C2 TWIN98 | 1 (z₀ = 2^k, k ≥ 2): every z ≥ 4 increases, no tuning | bounded | eternal | S03, S04 |
| C2 full 3/2 relay | 2 (u₀ = 3) | bounded | eternal | S05 |
| C3 ghosts −5, −9 | **3m − 1** (S₂(8^m − 5) = S₂(8^m − 9) = 3m − 1, PROVED); the heaviest branch at every m ≥ 2 | unbounded | no positive point | S06–S09 |
| C4 B₅ (with halving), floor cone | ≤ 3 (cycle 37, 47, 59, 74) | bounded | positive cycles 31, 37, 61 | S10 |
| C4 5x+1, floor cone | ≤ 2 (cycle 17) | bounded | positive cycles 13, 17 | S12 |
| C4 5x+1, strict cone | ≤ 3 to m = 20,000 (seed 7) | bounded so far | divergence of 7 is OPEN | S13 |

All four are separated correctly: **4/4** (S23). Key 1 scores 0/4. Key 2-naive scores 1/4: only C1's collapse shows up as thinness (S24, P0).

## 4. Targets

| target | Key 2.0 reading | tag |
|---|---|---|
| B₃,₂ pinned relay | τ_m* = 2, 4, 4, 6, 6, 8, 8, 9, 10, 10, 11, 11, 12, 13, 14, 14, 15, 16, 16, 17, 17, 18 (m = 1..22, all 2^m branches); champion caps τ₇₈* ≤ 48 | COMPUTER-ASSISTED |
| B₃,₂ excursion cone | weight ≤ 28 ⇒ drop within 106 returns (344) | COMPUTER-ASSISTED (imported) |
| 3x+1 excursion cone | weight ≤ 12 ⇒ drop within 1242 steps (345): τ_m* ≥ 13 for m ≥ 1242 | COMPUTER-ASSISTED (imported) |
| 3/2 half tube, odd core | s_min^odd = 1, 2, 3, 4 first at m = 1, 4, 10, 22 (355) | MEASURED (imported) |
| #406 | trivial shadow of n = 8 bounds the input tax (K2.1′); output weight wt₃(2ⁿ) ≥ 46 for n > 8 (371) | COMPUTER-ASSISTED (imported) |

## 5. What Key 2.0 does not do

It separates the controls by turning "is there a positive point?" into "does the cheapest positive entry into depth m cost unboundedly many bits?". That is a restatement, PROVED equivalent where K2.1 applies. **Proving τ_m* → ∞ for any target is OPEN.** The random-residue model (2^m branches among 2^(3m) residues) predicts τ_m* ≈ 0.522·m for B₃,₂ and ≈ 0.220·m for B₅'s pure relay (HEURISTIC). The measured values sit above that at m ≤ 22: 18 and 8.
