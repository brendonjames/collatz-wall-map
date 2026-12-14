# Build 403: the ridge cylinder never leaks, so the kill shot has to come from the fiber length. Splitting by exact depth pushes a sub-ceiling rate down to ℓ ≤ 10, and the {0,2} phase turns out to be a one-base effect

Folder: `thetaridge403/` (`scripts/`, `raw/`, this file).

**Scripts:**

| Script | What it does |
|---|---|
| `lib403.py` | Ridge root ρ_r(β) (lifted trit by trit), the {0,1}-digit test, ℓ(β), exact depth d(a), exact-reduced fiber values. Uses `lib339.py` (copied unchanged). |
| `p0_403.py` | P0: the class census, the counting lemma, frozen depths, the θ audit, the two-step window, the spray identity. |
| `tsup403.c` | 339's rigorous cell engine with a μ list and an optional θ mask. Regression against 369's dump is bit for bit. |
| `run_depth403.sh`, `run_depth403b.sh` | The one-trit-past-the-ridge fibers T_(d+1)[exact depth d], d = 2…11. |
| `mask403.py` | Cell masks for the {0,2}-phase sets. |
| `e1_real403.py` | Realized fibers on real β, and the mass split at the best in-class β. |
| `chain403.py` | The depth-split chain: per-class theorems and the global bound. |
| `ctrl403.py` | Controls, including interval enclosures of the new argmax cells. |

**Raw:** `P0.txt`, `E1_depth_exact.txt`, `E1_pinned.txt`, `E1_real.txt/.json`, `E2_chain.txt/.json`, `CTRL.txt`, `harness.txt`.

**Synced:** `thetacouple369/build369.md` (and its dumps), `fibercancel339/build339.md`, `lib339.py`, `tsup339.c`, `raw/E1_Tn_rigorous.txt`, `raw/E1_T10_N256.txt`, `raw/E1_certify.json`.

**The brief reached me cut off.** It stops mid-sentence in the two-step spray paragraph ("at most …"). Everything before that is answered below. If there was a third execution step after it, I didn't see it.

---

## The short version

1. **The denominator audit lands on the brief's warning (P0.1, PROVED).** θ_a = (βa⁻¹ mod 3^m)/3^j is a real number in [0, 3ⁿ).
   - Its integer part is the top n trits of βa⁻¹ and its fraction is the bottom j trits.
   - On a base of depth d, βa⁻¹ agrees with ±2a in **exactly the bottom min(d, m) trits**. That held in 1078 of 1078 checks.
   - The trits that get pinned first are the *least* significant ones of the fraction. The fraction is pinned to ±2a/3^j only when d ≥ j. The whole θ is pinned only when d ≥ m = j + n.
   - At each level there is **at most one base** (a = ρ_j) with d ≥ j. So the {0,2}-phase exclusion is real, but it lives on one base per level.

2. **The 1/128 count is exact, and the 2×2 transfer is diagonal (P0.2, PROVED).**
   - #{a ∈ C_j : d(a) ≥ r} = 2^(j−r)·[ρ_r ∈ C_r]. All 16,128 checks pass (every one of the 256 classes, j = 8…13).
   - Depth is frozen under lifting, with 0 failures in 3000 checks. So no mass ever moves between the ridge cylinder and the off-ridge bases, and the coupled matrix is diagonal. The ridge block grows at whatever cap its fiber gets.
   - With 8-trit fibers that cap is T₈(2). **The kill shot as written gives a constant (1/128), not a rate.** That is 339's fixed-projection no-go again.
   - On real data the ridge bases are 0.78% of the count but carry 11% → 20% of the mass at the best in-class β (m = 10…14), and that share is climbing.

3. **The yes-and: let the fiber length follow the depth (E2, PROVED).** A base of exact depth d has μ ≡ ±2 mod 3^d but *not* mod 3^(d+1). A fiber of d + 1 trits sees that miss. With only 2 μ classes per depth (mirrors aside), the cap is cheap to certify. Every one is below the ceiling 3.18809:

   | d | n = d+1 | T_n[exact d] | ridge T_n(2) | ratio | per trit |
   |---|---|---|---|---|---|
   | 7 | 8 | 10,366.998 | 11,940.935 | 0.8682 | 0.891145 |
   | 8 | 9 | 33,034.004 | 38,068.859 | 0.8677 | 0.891299 |
   | 9 | 10 | 105,287.811 | 121,367.091 | 0.8675 | 0.891433 |
   | 10 | 11 | 336,217.017 | — | — | 0.891620 |
   
   Since every exact-depth group chains on its own:
   - **every β with ℓ(β) ≤ 10 gets M_s(h) ≤ 0.6880·0.794987^⌊s/2⌋, which is 0.891620 per trit.**
   - That moves the ceiling's hiding place from 5.85% of units (256 classes mod 3⁸) to **1.73%** (2¹¹ classes mod 3¹¹).
   - The d = 11 cap (n = 12, two μ classes) is still running, because CPU is shared with 399 and 405. I'll fold it in with the next post.

4. **The {0,2} phase, measured exactly (E1.B, COMPUTER-ASSISTED).** On the ridge μ = 2 at n = 8 and 10:
   - Pinning only the fraction (θ ∈ ℤ + {0,2}-digit set) cuts the sup by just **2%** (ratio 0.980). The peak slides to θ ≈ −1/3, whose fraction 0.2₃ *is* a {0,2} number.
   - Pinning the whole θ (θ ∈ [0,1], integer part 0) cuts it by **17.6%** (ratio 0.8235, per trit 3.1625 at n = 10, below the ceiling).
   - So the cut comes from the integer part, which only the single deepest base has.

5. **The coordinator's three notes all check out (P0.3, P0.4, PROVED).**
   - The quadratic term vanishes exactly when j + 2v₃(A′) ≥ 2n, so for j ≥ 2n always (3000 checks).
   - The linear spray θ_a − μA′ *is* the summation variable of F_n, so it is already priced into every fiber.
   - The worst β overall sits at depth 1, and the best in-class β is a single explicit point (item 6).

6. **New observation: the worst in-class β is β ≡ −1/2 (MEASURED, m = 10…14).** Its ridge root is −1/2 = 111…1₃, the all-ones point of the {0,1}-digit set, so ℓ = m: maximal depth. It reproduces 369's in-class shares 0.737, 0.742, 0.785, 0.798, 0.823 digit for digit.

**Rung 3a after 403:**
- Global proved rate is still **0.897791**. The deep tail, one cylinder per β, still carries 339's rate. Its constant shrank, and the global bound is ×0.12 of 339's for large s.
- The 0.89276 ceiling is now confined to the β whose ridge root stays a {0,1} number for 11 trits.
- The depth-split route on its own can at best *reach* the ceiling, not beat it (CONDITIONAL / HEURISTIC, below).

---

## P0. Premise checks (`raw/P0.txt`)

### P0.0 The class census

- There are 4374 units mod 3⁸, and 256 of them have ρ₈ ∈ C₈ (5.85%), matching 369.
- Each lift to the next trit keeps exactly 2/3 of them: 768 → 512, 2304 → 1024, 6912 → 2048, which is exactly (2/3)^(r−8).
- The count is clean: ρ ↦ β is 2-to-1 (±β) and C_r has 2^(r−1) elements, so 2^r classes mod 3^r have ℓ ≥ r.

### P0.1 The denominator audit (PROVED, plus 1078 exact checks)

The brief asked: is the constant phase (βa⁻¹ mod 3^m)/3^m or /3^(j+n)? Neither. 339's Lemma 2 defines **θ_a = (βa⁻¹ mod 3^m)/3^j**, with m = j + n, so θ_a ∈ [0, 3ⁿ) is real and both pieces matter:
- The **integer part** is the top n trits of βa⁻¹ mod 3^m. F_n is not invariant under integer shifts of θ, so these trits matter. The ridge peak sits at θ ≡ −1/2 mod 3ⁿ, i.e. integer part 22…2₃ and fraction ½ = 0.111…₃.
- The **fraction** is (βa⁻¹ mod 3^j)/3^j, the bottom j trits.

**Lemma (pin depth).** If d(a) = d then βa⁻¹ ≡ ±2a mod 3^min(d,m), and not to one more trit. *Proof.* βa⁻¹ = μ_a·a with μ_a ≡ ±2 mod 3^d exactly, and a is a unit. ∎

Your bottom-versus-top worry is exactly right. A depth-d pin fixes trits 0…d−1 of βa⁻¹, which are the *last* d trits of the fraction. The leading trits of the fraction (j−1, j−2, …) are free unless d ≥ j.

| bases sampled with | count | fraction pinned to ±2a/3^j | whole θ pinned |
|---|---|---|---|
| 8 ≤ d < j | 222 | 0 | 0 |
| j ≤ d < m | 856 | 856 | 0 |

The brief's case "r ≥ j + n" is right: then θ = 2a/3^j ∈ [0,1) for μ = +2, or 3ⁿ − 2a/3^j for μ = −2. But it holds for at most one base, a ≡ ρ_m.

### P0.2 Single-ridge-base counting (PROVED + exhaustive)

**Lemma.** For r ≤ j, #{a ∈ C_j : d(a) ≥ r} = 2^(j−r) if ρ_r ∈ C_r, else 0.

*Proof.* By 369's Lemma B, d(a) ≥ r ⇔ a ≡ ρ_r mod 3^r. If ρ_r ∈ C_r, that pins the bottom r trits and leaves j − r free {0,1} trits. Otherwise no {0,1}-digit number matches. ∎

The exhaustive check covered all 256 classes, j = 8…13, r = 1…j: 16,128 checks, 0 failures. So in a ridge-root class:
- exactly 1/128 of the bases have d ≥ 8;
- at most one has d ≥ j.

**Frozen depth (PROVED, 3000 checks).** If d(a) < j, every child a + 3^j A′ has the same exact depth. If d(a) ≥ j, every child has depth ≥ j.

**Consequence: the brief's E1 2×2 matrix is diagonal.** R_(j+8) ≤ T₈(2)·R_j and U_(j+8) ≤ T₈[≤7]·U_j, with no cross terms. The R block grows at 3.2353 per trit, so it eventually dominates. 1/128 is a constant out front, and it can't move the rate.

The moving horizon in the brief is right that only 1 of 256 children stays on ρ_(j+8). But the other 255 fall to depths j…j+7, all ≥ 8, so an 8-trit fiber still sees μ ≡ ±2 on every one of them. The moving horizon only pays if the *fiber* moves too, and that is E2.

### P0.3 The two-step window (coordinator note; PROVED, 3000 checks)

Modulo 3^(j+2n), A⁻¹ ≡ a⁻¹ − 3^j a⁻² A′ exactly when **j + 2v₃(A′) ≥ 2n**. For A′ ≢ 0 mod 3 that is just j ≥ 2n. So the brief's ν(A′)²/3^(2n−j) term is an integer, and contributes nothing, in the regime j ≥ 2n that its two-step formula uses. The curvature lives only at j < 2n, which is 369's window [k, 2k). The coordinator's note is correct.

### P0.4 The spray is already in the fiber (coordinator note; PROVED, 400 checks at 1.4·10⁻¹³)

Σ_(A′) |G_m(βA⁻¹)| = |G_j(c)|·F_n(θ_a; μ_a), with F_n(θ; μ) = Σ_(A′) f_n(θ − μA′).
- The child phases θ_a − μ_aA′ are exactly the points F_n sums over. On the ridge they are θ_a ∓ 2A′, which are the "{0,2}-trit shifts".
- So the linear spray is not new information. It is the fiber itself.
- Each child's next fraction is ((θ_a − μ_aA′) mod 3ⁿ)/3ⁿ. So pricing the spray over two generations is exactly the 2n-trit fiber T_2n(μ).
- On the ridge, 339 measured T_2n(2)^(1/2n) falling to 3.18809 through n = 20. The spray alone can't get under the ceiling.

### P0.5 Where the mass is (`raw/E1_real.txt`)

At the best β inside the 256 classes (exact V_m by the discrete-log transform):

| m | best in-class β | share of global V_m | d ≥ 8 bases, share of count | d ≥ 8 bases, share of mass |
|---|---|---|---|---|
| 10 | 29,524 | 0.7372 | 0.00781 | 0.1125 |
| 11 | 88,573 | 0.7422 | 0.00781 | 0.1296 |
| 12 | 265,720 | 0.7854 | 0.00781 | 0.1456 |
| 13 | 797,161 | 0.7980 | 0.00781 | 0.1716 |
| 14 | 2,391,484 | 0.8234 | 0.00781 | 0.1981 |

- The share column reproduces 369's 0.737, 0.742, 0.785, 0.798, 0.823.
- **Every one of these β is (3^m − 1)/2 ≡ −1/2.** Its ridge root is ρ = −1/2 = 11…1₃, the largest {0,1}-digit number, so it sits on the ridge at every depth.
- The ridge bases punch 14× to 25× above their head count, and the ratio is climbing. The cylinder is the growing part.

---

## E1. The fibers the ridge bases actually get

### E1.A One trit past the ridge (`raw/E1_depth_exact.txt`; COMPUTER-ASSISTED, rigorous cells)

These are the exact depth-d classes mod 3^(d+1): μ ∈ {2 + 3^d, −2 + 3^d} and their negatives, which are mirror images under θ ↦ −θ. Cells use N = 256 for n ≤ 10 and N = 128 for n = 11, 12.

| d | n | T_n[exact d] | ridge T_n(2) | ratio | T^(1/n) | per trit |
|---|---|---|---|---|---|---|
| 2 | 3 | 32.262 | 36.194 | 0.8913 | 3.18343 | 0.892108 |
| 3 | 4 | 101.696 | 115.540 | 0.8802 | 3.17560 | 0.891010 |
| 4 | 5 | 322.048 | 368.468 | 0.8740 | 3.17383 | 0.890763 |
| 5 | 6 | 1,022.968 | 1,174.804 | 0.8708 | 3.17427 | 0.890824 |
| 6 | 7 | 3,255.030 | 3,745.460 | 0.8691 | 3.17536 | 0.890978 |
| 7 | 8 | 10,366.998 | 11,940.935 | 0.8682 | 3.17656 | 0.891145 |
| 8 | 9 | 33,034.004 | 38,068.859 | 0.8677 | 3.17766 | 0.891299 |
| 9 | 10 | 105,287.811 | 121,367.091 | 0.8675 | 3.17861 | 0.891433 |
| 10 | 11 | 336,217.017 | — | — | 3.17995 | 0.891620 |
| 11 | 12 | running | — | — | — | — |

**Every row is below 3.18809.** The ratio to the ridge settles at about 0.8675: one missed trit of μ costs a fixed 13% of the fiber, whatever the depth. The argmax cells for −2 + 3^d sit at θ ≈ 0.453, near +½, the mirror of the ridge's −½.

At d = 7 the N = 256 run gives 10,366.998, sharper than 369's N = 64 value of 10,421.944. The theorem still uses 369's 10,421.944, which covers every μ of depth ≤ 7.

Interval enclosures (mpmath, 30 digits) of the argmax cells for d = 7, 8, 9 sit below the cell bounds: 10,366.997588 ≤ 10,366.997598, 33,034.004377 ≤ 33,034.004411, and 105,287.811096 ≤ 105,287.811202.

### E1.B The {0,2} phase, rigorously (`raw/E1_pinned.txt`)

The 2K cover is the {0,2}-digit set at level 7, with masks kept as supersets.

| n | ridge T_n(2), all θ | θ ∈ ℤ + 2K (fraction pinned) | ratio | θ ∈ 2K ⊂ [0,1] (whole θ pinned) | ratio |
|---|---|---|---|---|---|
| 4 | 115.54 | 113.24 | 0.980 | 95.22 | 0.824 |
| 6 | 1,174.80 | 1,151.30 | 0.980 | 967.50 | 0.824 |
| 8 | 11,940.94 | 11,701.95 | 0.980 | 9,833.51 | 0.8235 |
| 10 | 121,367.09 | 118,938.07 | 0.980 | 99,947.03 | 0.8235 |

Both ratios are flat in n, so each is a constant, not a rate. With the whole θ pinned the per-trit value at n = 10 is 99,947^(1/10) = 3.1625, below the ceiling. But only the single deepest base ever has the whole θ pinned.

Your geometric picture was right: {0,2} fractions avoid ½. The fiber's peak is broad, though, and 2/3 = 0.2₃ is a {0,2} number sitting 1/6 away from ½. The fraction-only sup just slides there and loses 2%.

### E1.C What real β see (`raw/E1_real.txt`, MEASURED)

These are random β in the 256 classes, every d ≥ 8 base, with the exact-reduced F₈(θ_a; μ_a):

| j | max realized F₈ / ridge cap | at depth |
|---|---|---|
| 8 | 0.378 | 8 |
| 9 | 0.528 | 8 |
| 10 | 0.717 | 9 |
| 11 | 0.589 | 8 |
| 12 | 0.636 | 10 |
| 13 | 0.636 | 9 |

The mean is about 0.17 at every j. Real ridge bases never get near the cap, because their θ is not at −½. But for d < j, nothing in the arithmetic stops θ from landing there. That is the gap between the data and anything provable from θ.

---

## E2. The depth-split chain (`raw/E2_chain.txt`)

**Theorem (PROVED, computer-assisted rigorous numerics).**
- Let L ≤ 10, and let h be primitive with ℓ(β(h)) ≤ L, read mod 3^(L+1).
- Then for every s, **M_s(h) ≤ 0.6880·0.794987^⌊s/2⌋, which is 0.891620 per trit.**
- Running the same proof with L ≤ 9 gives 0.6889·0.794664^⌊s/2⌋, which is 0.891439 per trit.

*Proof.*
1. Start from 301's Step 1: M_s ≤ 2V_m(β)/4^m.
2. Split the bases of β by exact depth: a group d ≤ 7, and a group for each d = 8…L. No base has depth > L, because ρ_(L+1) ∉ C_(L+1).
3. Depth is frozen (P0.2), so each group is closed under lifting.
4. **Group d ≤ 7** uses 339's affine fiber with n = 8 and 369's cap T₈[≤7] = 10,421.944.
5. **Group d ≥ 8** uses n = d + 1. Every μ_a mod 3^(d+1) is one of the four exact-depth-d classes, so the fiber is ≤ T_(d+1)[exact d] (E1.A). The step j → j + d + 1 needs j ≥ d + 1, which holds as soon as the group exists.
6. The group born at level d + 1 is at most 2 bases (a ≡ ρ_d mod 3^d, with trit d not equal to ρ_(d+1)'s), so its mass there is ≤ 2^(d+2).
7. Base values for j ∈ [n, 2n) are min(B_j, 2^(d+2)·T(j − d − 1)). B_j is 339's bound, exact for j ≤ 15.
8. Sum the groups. The rate is the largest group τ, and the constant is checked over m ≤ 400. Each group term over τ_max^m is non-increasing, so the sup is attained in range. ∎

| group | fiber n | τ | per trit | C |
|---|---|---|---|---|
| d ≤ 7 | 8 | 3.178656 | 0.891439 | 0.1833 |
| d = 8 | 9 | 3.177655 | 0.891299 | 0.0358 |
| d = 9 | 10 | 3.178614 | 0.891433 | 0.0245 |
| d = 10 | 11 | 3.179948 | 0.891620 | 0.0153 |

**Soundness on data.** For group d = 8, one 9-trit step with exact sums on 12 random β (m = 18, 19), the max of W_(j+9)/(cap·W_j) is 0.277.

**What's left of the 256 classes:**

| theorem covers ℓ ≤ | uncovered: classes | share of units |
|---|---|---|
| 7 (369) | 256 mod 3⁸ | 5.85% |
| 8 | 512 mod 3⁹ | 3.90% |
| 9 | 1024 mod 3¹⁰ | 2.60% |
| **10** | **2048 mod 3¹¹** | **1.73%** |

**Global (every h; PROVED).** The same split with a deep tail, the bases of depth ≥ 11, gives V_m ≤ Σ_groups + tail_m. The tail is the subtree of *one* base born at level 11, so its mass is ≤ 2¹¹ there, chained with 339's caps.
- Against 339's bound the new global bound is never worse: ratio 1.00 up to m = 100, 0.44 at m = 200, 0.20 at m = 300, 0.127 at m = 500, and 0.1225 from m = 1000 on.
- The rate is still 0.897791, carried by that one cylinder. Only the constant moves.

### Why this route stops at the ceiling (CONDITIONAL / HEURISTIC)

The per-depth rates climb 0.89076 → 0.89162 from d = 4 to 10. The ratio to the ridge sits at 0.8675, and the ridge's own T_n(2)^(1/n) falls toward 3.18809 like 3.18809·1.12^(1/n). So τ_d ≈ 3.18809·(0.971)^(1/(d+1)): **below the ceiling at every depth, but tending to it.**

**CONDITIONAL.** Suppose T_(d+1)[exact d] ≤ 3.18809263^(d+1) for every d (measured for d = 2…10), and T_r(2) ≤ 1.2·3.18809263^r for every r (measured for r ≤ 20 in 339). Then:
- The depth-d group is born from ≤ 2 bases of mass ≤ 2^(d+1). Each group term is ≤ c·2^d·3.18809^(m−d).
- Σ_d (2/3.18809)^d converges, so **V_m = O(3.18809^m) for every β**, and the global rate would be the ceiling itself, 0.8927615 per trit. That beats 0.897791, but it doesn't go *below* 0.89276.

To go below the ceiling, you need a coupling that bites at every depth, and nothing here does:
- the whole-θ pin bites on one base;
- the curvature bites only at j < 2n;
- the depth penalty fades like 1/d.

---

## Controls (`raw/CTRL.txt`)

| control | result |
|---|---|
| Engine regression (n = 8, N = 64, μ = 2 and 2185) | 12,004.6045079402 and 10,421.9440156775: bit for bit with 369's dump ✓ |
| C1 base 2 (commensurable) | a⁴ ≡ 1 mod 2^r has 8 odd roots for r = 4…10, so there is no unique ridge root and the counting lemma has nothing to stand on ✓ |
| C2 full alphabet (all digits 0, 1, 2) | the ridge root always lies in the alphabet: ℓ = ∞ for 4374/4374 β, so the theorem covers 0%. The {0,1} restriction is what makes ℓ finite ✓ |
| C3 ghost (exact ridge μ = 2, depth ∞) | T_n(2)^(1/n) = 3.30786 … 3.22411 for n = 3…10, every one above 3.18809. No fiber length certifies the exact ridge, as it must ✓ |
| C4 flat phase μ = 0 | F_n = 4ⁿ exactly at n = 4, 6, 8 ✓ |
| C5 interval enclosures (d = 7, 8, 9 argmax cells) | all below the cell bounds ✓ |
| Chain step on exact data (group d = 8) | ratio ≤ 0.277 ✓ |
| Class census vs 369 | 256 classes; in-class shares 0.737 … 0.823, digit for digit ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |

---

## Status ledger

| Statement | Tag |
|---|---|
| θ_a = (βa⁻¹ mod 3^m)/3^j; βa⁻¹ ≡ ±2a in exactly the bottom min(d, m) trits | PROVED |
| Fraction pinned ⇔ d ≥ j; whole θ pinned ⇔ d ≥ j + n; at most one such base per level | PROVED |
| #{d ≥ r} = 2^(j−r)[ρ_r ∈ C_r]; depth frozen; 2×2 transfer diagonal | PROVED |
| Brief's E1 "kill shot" with fixed 8-trit fibers: a constant 1/128, not a rate | PROVED (no-go) |
| Quadratic term vanishes ⇔ j + 2v₃(A′) ≥ 2n | PROVED |
| Linear spray is the F_n summation itself; two-generation spray = T_2n | PROVED |
| T_(d+1)[exact d] < 3.18809^(d+1) for d = 2…10 | COMPUTER-ASSISTED (rigorous cells + interval checks) |
| {0,2} fraction pin: ×0.980; whole-θ pin: ×0.8235 (n = 4…10) | COMPUTER-ASSISTED |
| **ℓ(β) ≤ 10: 0.891620 per trit** (ℓ ≤ 9: 0.891439) | **PROVED** (computer-assisted rigorous numerics) |
| Global constant shrinks; global rate unchanged at 0.897791 | PROVED |
| Best in-class β is −1/2 (ridge root 11…1₃), m = 10…14 | MEASURED |
| Realized ridge fibers ≤ 0.72 of the cap | MEASURED |
| If every one-past-ridge cap stays under the ceiling, global rate = 0.8927615 | CONDITIONAL |
| A coupling that beats 0.89276 on the deep tail | OPEN |

## Audit 269 placement

| Result | Status | Bucket | Window | Empty cell? |
|---|---|---|---|---|
| θ pin-depth lemma, counting lemma, frozen depth | PROVED | A | all j | No |
| Fixed-fiber kill shot is a constant | PROVED (no-go) | C | — | No |
| One-past-ridge caps d ≤ 10 | COMPUTER-ASSISTED | C | finite d | No |
| Depth-split rate on ℓ ≤ 10 | PROVED | C | all s | No |
| Global rate | 0.897791 (unchanged) | C | — | No |
| Ceiling as the depth-split limit | CONDITIONAL | C | — | No |

## Rung 3a benchmarks after 403

- **Global proved:** 0.897791 (339). The constant is now ×0.12 for large s.
- **Proved below the 0.89276 ceiling:** 98.27% of β (ℓ ≤ 10), at 0.891620. On the largest third it is still 0.885149 (369).
- **Ceiling's hiding place:** the 2¹¹ classes of β mod 3¹¹ whose ridge root is a {0,1} number for 11 trits. The worst of them is β = −1/2.
- **Truth:** about 0.81.

## What I'd weld next

1. **Go straight at β = −1/2.** It is the in-class champion at every m we can compute, and its ridge root is the all-ones point. For that one β the whole tree is explicit (a ≡ −1/2 mod 3^d at depth d), so the deep tail is a concrete sum. If that sum grows below 3.18809, the tail constant becomes a tail rate.
2. **A one-trit defect lemma.** The ratio 0.8675 is flat from d = 6 to 9. A proof that the miss at trit d always costs a fixed factor, using the same cell argument on a factor-by-factor basis, would make the CONDITIONAL line a theorem and pin the global rate at the ceiling.
3. **Couple the whole-θ pin to the depth split.** The deepest base gets ×0.8235 from its pinned integer part, and its children inherit a partly pinned integer part for a few levels. A three-group chain (off-ridge, exact depth, pinned spine) is the honest version of the brief's two-step spray.

---

## Addendum (after posting): the d = 11 cap is in

The background run finished (`raw/E1_depth_exact.txt`, n = 12, N = 128):

| d | n | T_n[exact d] | T^(1/n) | per trit |
|---|---|---|---|---|
| 11 | 12 | 1,071,817.4015 (μ = −2 + 3¹¹; the other class gives 1,071,664.0589) | 3.180607 | 0.891713 |

It is still below 3.18809, so the theorem extends one more step (`raw/E2_chain.txt`, re-run).

**Every β with ℓ(β) ≤ 11 gets M_s(h) ≤ 0.6876·0.795152^⌊s/2⌋, which is 0.891713 per trit.**
- The ceiling's hiding place shrinks to the 2¹² classes of β mod 3¹², which is **1.16%** of units, so 98.84% are now proved below 0.89276.
- With the deep tail starting at depth 12, the global bound for large s drops to **0.070×** 339's. The global rate is unchanged.
- The per-depth rates keep creeping toward the ceiling (0.891620 → 0.891713), exactly as the CONDITIONAL section predicts.
