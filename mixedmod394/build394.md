# Build 394: the 2-part sink on 3^m·(3^L − 1)

Folder: `mixedmod394/`. Scripts in `scripts/`, every printed number in `raw/`.

Synced from disk:
- `oddwrap362/` (build, `lp362.py`, used for reference; the LP here uses HiGHS and then an exact rational re-check);
- `basedichotomy336/` (the v₂ lemma);
- `cyclotail341/` (carry-drop);
- `carryjump371/` (the floor ≥ 46, the zero-residue fix, the 2⁸ shadow);
- `padicsml296/` (fake 3-adic roots);
- `harness294/`.

𝒞₃ = numbers with base-3 digits in {0, 1}. The question throughout is 2ⁿ ∈ 𝒞₃ with n > 8.

## Headline

1. **The sink is real and the threshold is exactly as you computed (PROVED).**
   - For even L, v₂(3^L − 1) = v₂(L) + 2, and for odd L it is 1. So 2⁹ = 512 divides 3^L − 1 exactly when 128 | L.
   - At L = 128 the classes of the three anchors 1, 4 and 256 are evicted. Their rays (n ≡ c mod the odd order, n ≥ 9) land on new residues, with digit sums 126, 118 and **132** instead of 1, 2 and 4.
   - The 2⁸ ray lands on exactly **256 + (3¹²⁸ − 1)/2**, which is 122 ones followed by `211222`.

2. **But the sink alone barely moves the floor (PROVED).** The sink only evicts classes c < v. The rays of 2⁹, 2¹⁰, 2¹³, … are untouched, and S₃(2⁹) = S₃(2¹⁰) = S₃(2¹³) = 8. So **W(L) = min_(n≥9) S₃(2ⁿ mod 3^L − 1) ≤ 8 for every L not divisible by 4096** (v ≤ 13). Even for absurdly deep sinks the cap grows only with v ≈ log₂ L: it is 10 up to v = 24 and 26 at v = 40, while L ≥ 2^(v−2). Full sweeps give W(8) = W(16) = W(32) = W(36) = **4**.
   - Every minimum sits on a small-power ray: 2⁵ (L = 8), 2⁶ (L = 16), 2⁴ (L = 36), 2⁸ (L = 32).
   - At L = 32 the minimum off the 2⁸ ray is 6, on the 2⁷ ray.

   The cyclic modulus 3^L − 1 is blind to "this power of 2 is small". Only the 3^m factor (371's K_c) can see that, and it is what kills the small-power rays. With m = 13 only c = 186 and 332 survive below 400.

3. **On the product modulus the sink does exactly one job, and it's a trade (PROVED, exact).** In 3¹³·(3^L − 1) the anchor rays have K_c ∈ 𝒞₃, so the 3^m part can't touch them.
   - Without a sink, an anchor ray's rest is ≡ 0, which forces the all-2s representative and floor wt(K) + 2L. That was 371's fix; at L = 72 the 2⁸ ray has floor 148.
   - The sink at L = 128 replaces that with the all-1s pattern, so the floor is **132**: lower, not higher.
   - **What it buys is distinguishability.** On the 2⁸ ray, 2ⁿ mod 3¹²⁸ − 1 is 256 + (3¹²⁸ − 1)/2, not 256. So at this modulus the map can finally tell 2ⁿ apart from "2⁸ padded with zeros". That indistinguishability was the 2⁸ shadow that cost 371 an order closure and an L = 78 lift.

4. **S₃ is the exact answer, and no window functional of any radius can beat it (PROVED, LP-confirmed).**
   - The residues reachable by 𝒞₃ numbers of weight ≤ w are *exactly* {X : S₃(X) ≤ w}.
   - So any functional whatsoever can separate the 2-orbit from weight-w folds iff min_orbit S₃ > w.
   - Exact LPs at L = 6, 8 and 10, radius 1 and radius 2, recover S₃. The best radius-2 functional is S₃ plus a telescoping term f(a) − f(b), which sums to 0 around the cycle. The kernel is exactly 2-dimensional, and the separation thresholds are identical character for character.

## P0

### P0.1 The sink law (PROVED; `raw/P0.txt`)

3^(2^t) − 1 = (3 − 1)(3 + 1)(3² + 1)(3⁴ + 1)⋯(3^(2^(t−1)) + 1), and every 3^(2^j) + 1 with j ≥ 1 is 2 mod 4. So v₂ = 1 + 2 + (t − 1) = t + 2.

For L = 2^a·(odd), the odd part contributes nothing, so v₂ = a + 2. For odd L it is 1. This was checked for t ≤ 12 and for every even L ≤ 400.

**The anchors' rays (exact CRT residue X_c ≡ 0 mod 2^v, ≡ 2^c mod the odd part):**

| L | v | ray of 1 | ray of 4 | ray of 256 |
|---|---|---|---|---|
| 8 | 5 | evicted, S₃ = 8 | evicted, 6 | stays, 4 |
| 16 | 6 | 16 | 14 | stays, 4 |
| 32 | 7 | 32 | 26 | stays, 4 |
| 64 | 8 | 64 | 60 | stays, 4 |
| **128** | **9** | **126** | **118** | **evicted, 132** |
| 256 | 10 | 254 | 252 | 256 |
| 36 / 72 / 108 | 4 / 5 / 4 | 28 / 64 / 82 | 36 / 38 / 108 | stays, 4 |

The brief's v values, 6/7/8/9 at L = 16/32/64/128, are all right. Combining lengths only helps through v₂(L), so lcm(32, 72) = 288 gives v = 7, and you need 128 | L (for example L = 1152) for v = 9. Again as the brief said.

### P0.2 Surjectivity and the min-weight law (PROVED; `raw/P0.txt`)

- **Upper bound.** For X ∈ [1, 3^L − 1], N(X) = Σ_(d_i≥1) 3^i + Σ_(d_i=2) 3^(i+L) is in 𝒞₃, has weight S₃(X), and is ≡ X. So 𝒞₃ hits every residue. 1000 random X at each of L = 16, 32, 64, 128 gave 0 failures.
- **Lower bound (carry-drop).** Fold any N ∈ 𝒞₃ into column sums mod L and carry cyclically. Each carry costs 2 and nothing ever vanishes, so you end at the unique representative in [1, M]. Hence wt(N) ≥ S₃(rep), with the same parity.
- **The zero class.** It has representative M = 22…2, so its min weight is **2L**, not 0. That is 371's fix in one line.
- **Exhaustive DP (L = 3…8).** Every residue is hit, min weight equals S₃ with 0 mismatches, and the zero class costs 2L every time.
- **Product modulus.** The image of 𝒞₃ in ℤ/3^m(3^L − 1) is exactly (𝒞₃ mod 3^m) × ℤ/(3^L − 1), and the min weight is wt(K) + S₃(rep Y) with Y = (X − K)·3^(−m). This was exhaustive on five (m, L) pairs: image sizes 104, 640, 968, 1280 and 5824 all equal 2^m·(3^L − 1), with 0 formula mismatches.
- **So the brief's "no congruence or window functional on the product modulus can ever rule out unbounded weight" is PROVED.** Wall 3 holds on product moduli too.

## E1: the floors (`raw/E1_sweeps.txt`, `raw/E1_product_floors.txt`)

**Orders (exact factorizations of 3^L − 1):**

| L | v | odd part | ord of 2 on the odd part |
|---|---|---|---|
| 16 | 6 | 5·17·41·193 | 480 |
| 32 | 7 | … · 21523361 | 64,570,080 |
| 64 | 8 | … · 926510094425921 | 1.39·10¹⁵ |
| 128 | 9 | … · 1716841910146256242328924544641 | 1.29·10³⁰ |
| 36 | 4 | 5·7·13·19·37·73·757·530713 | 265,356 |
| 72 | 5 | (adds 41·6481·282429005041) | **70,607,251,260** (= 371's o₇₂, matches) |
| 108 | 4 | (adds 109·433·8209·19441·19927·150094634909578633) | 3.08·10¹⁹ |

So the trade-off is as the brief guessed. L = 2^t brings huge new primes (the cyclotomic pieces at 3^(2^j) + 1), so the cycle explodes. 3-smooth L keeps it manageable but has a shallow sink.

**Full sweeps (C, exact):**

| L | cycle | W(L) = min S₃ | where | min off the 2⁸ ray | bottom of histogram |
|---|---|---|---|---|---|
| 8 | 20 | 4 | 2⁵ ray | 4 | 4: 3, 6: 4 |
| 16 | 480 | 4 | 2⁶ ray | 4 | 4: 2, 6: 2, 8: 8 |
| 36 | 265,356 | 4 | 2⁴ ray | 4 | 4: 4, 6: 1, 8: 3 |
| 32 | 64,570,080 | 4 | 2⁸ ray | 6 (2⁷ ray) | 4: 1, 6: 1, 8: 10, 10: 53 |

**The cap.** The rays of 2⁹ = 200222₃ and 2¹⁰ = 1101221₃ (S₃ = 8) survive every sink with v ≤ 10, and 2¹³ (also 8) survives up to v = 13. So **W(L) ≤ 8 for every L not divisible by 4096**, sink or not (PROVED by exhibiting the rays). In general W(L) ≤ min_(c ≥ max(9,v)) S₃(2^c): 10 for v ≤ 24, 18 at v = 30, 26 at v = 40. Random sampling shows where the bulk sits (MEASURED, 200,000 random n each):

| L | 64 | 72 | 128 |
|---|---|---|---|
| mean S₃ | 64.0 | 72.0 | 128.0 |
| min seen | 34 | 42 | 88 |

The bulk is huge. The floor is pinned by a handful of small-power rays.

**Product floors with m = 13 (exact, per ray, valid for every n > 8 on the ray):**

| ray | L = 72 (v = 5) | L = 128 (v = 9) | L = 256 (v = 10) |
|---|---|---|---|
| c = 0 (anchor 1) | 64 (evicted) | 128 (evicted) | 256 (evicted) |
| c = 2 (anchor 4) | 38 (evicted) | 126 (evicted) | 254 (evicted) |
| c = 8 (anchor 256) | **148** (zero rest → 2L) | **132** (evicted → all-1s) | 260 (evicted → all-1s) |
| c = 186 (survives 3¹³) | 78 | 118 | 118 |
| c = 332 (survives 3¹³) | 82 | 128 | 196 |

That is the honest reading of the brief's idea:
- The 3^m factor does the killing.
- The sink only reshapes the three anchor rays.
- On the 2⁸ ray it trades "rest ≡ 0, floor 2L, indistinguishable from padded 2⁸" for "rest = (3^L − 1)/2·3^(−m), floor about L, distinguishable".

For **weight**, 371's zero-residue route is already stronger. For anything that needs to *see* the residue, like 371's mirror co-weight map, the sink is exactly what removes the blind spot.

**The full map at L = 128 is not computable here.** The cycle has 1.3·10³⁰ points, against 371's 7·10¹⁰ at L = 72. So W(128) over all classes, combined with 3¹³, is OPEN. Every class reachable by a small power or an anchor is settled above.

## E2: radius-2 windows vs S₃ (`raw/E2_window_lp.txt`)

**Theorem (PROVED).** Let R_w = residues of 𝒞₃ numbers of weight ≤ w. By P0.2, R_w = {X : S₃(X) ≤ w}.
- If some orbit point has S₃ ≤ w, then it is in R_w, and no functional of any kind can be ≥ 0 on R_w and < 0 there.
- If no orbit point has S₃ ≤ w, then the radius-1 functional w + ½ − S₃ separates.

So separability is decided by S₃ alone, at every radius. Similarly, the best valid weight lower bound ψ ≤ minweight is S₃ itself, so every valid window functional is dominated by it.

**Exact LP check.** HiGHS solved the LPs. Every optimum was re-checked in exact rationals over all residues, and infeasibility was certified by an explicit orbit point.

| L | orbit | radius | best min-over-orbit lower bound | maximal ψ | ψ ≡ S₃? | kernel dim | separable at w = |
|---|---|---|---|---|---|---|---|
| 6 | 12 | 1 / 2 | 4 / 4 | (0,1,2) / S₃ + telescoping | yes / yes | 0 / 2 | 0–3 / 0–3 |
| 8 | 20 | 1 / 2 | 4 / 4 | (0,1,2) / (0,0,0,1,1,1,2,2,2) | yes / yes | 0 / 2 | 0–3 / 0–3 |
| 10 | 660 | 1 / 2 | 4 / 4 | (0,1,2) / S₃ + telescoping | yes / yes | 0 / 2 | 0–3 / 0–3 |

**The characterization.** A radius-2 cyclic window functional is determined as a function by its 9 weights modulo the 2-dimensional space of telescoping terms f(a) − f(b). Among those, the unique maximal valid weight bound is S₃. So **S₃ is the unique carry-respecting window functional in base 3, up to telescoping terms (PROVED: the theorem gives maximality, and the kernel computation shows the telescoping freedom is all there is at radius 2).** Radius 2 adds nothing.

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`, `raw/CTRL_seam.txt`)

| control | result |
|---|---|
| **C1, base 4** | 4^L − 1 is odd, so there's no sink there. The sink is 4^m itself, and 4^k ∈ 𝒞₄ for all k ≤ 200 sit **inside** it. Min S₄ on the 2-orbit is 1 for L = 4, 5, 6, 8. A sink is not an obstruction by itself; infinitely many true solutions survive every one |
| anchors 1, 4, 256 | never over-bounded (0 of 24 checks across L = 8…256, m = 13) |
| fake 3-adic roots | classes mod 2·3^(m−1) with 2^c mod 3^m ∈ 𝒞₃ number exactly 2^(m−1) for m = 2…12 (2, 8, 32, 128, 512, 2048): the 3-adic side never runs dry |
| planted N ∈ 𝒞₃ | 3000 plants, **1004 of them divisible by 512**, so they sit in the L = 128 sink. The product floor at L = 16, 72, 128 is above the true weight **0** times, and tight 5047 times. The sink never evicts a genuine 𝒞₃ number that is a multiple of 512 |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |
| `universal_seam.py --verify` | VERIFY PASSED: 45 of 45 |

## Audit 269

| result | tag | bucket |
|---|---|---|
| v₂(3^L − 1) = v₂(L) + 2 (even L), 1 (odd L); 512 \| 3^L − 1 ⟺ 128 \| L | PROVED | A |
| Anchor-ray residues at L = 128: 126 / 118 / 132; the 2⁸ ray = 256 + (3¹²⁸ − 1)/2 | PROVED (exact) | A |
| 𝒞₃ surjects onto ℤ/(3^L − 1) and onto (𝒞₃ mod 3^m) × ℤ/(3^L − 1); min weight = S₃ (2L on the zero class), wt(K) + S₃(Y) on products | PROVED + exhaustive | A |
| W(L) ≤ 8 for every L with 4096 ∤ L (small-power rays), ≤ min_(c≥v) S₃(2^c) always; W = 4 at L = 8, 16, 32, 36 | PROVED / COMPUTER-ASSISTED | A / D |
| Product floors on anchor and surviving small-power rays, m = 13, L = 72 / 128 / 256 | COMPUTER-ASSISTED (exact) | D |
| Sink lowers the 2⁸-ray weight floor (148 → 132) but removes its indistinguishability | PROVED | Closure axis |
| Separability by any functional ⟺ min_orbit S₃ > w; radius 2 = S₃ + telescoping | PROVED + exact LP | A |
| Bulk S₃ ≈ L on the orbit (sampled) | MEASURED | C |
| Full product map at L = 128 | OPEN (1.3·10³⁰ classes) | D |
| 2ⁿ ∈ 𝒞₃ for some n > 8 | OPEN | Empty cell |

## Status ledger after 394

| statement | status |
|---|---|
| sink depth | v₂(L) + 2 (PROVED) |
| sink alone | cyclic floor ≤ 8 unless 4096 \| L, and ≤ min_(c≥v) S₃(2^c) always (PROVED) |
| product modulus | surjective onto (low 0/1 trits) × everything (PROVED): no congruence obstruction at any weight |
| window functionals | S₃ is the unique optimum up to telescoping terms (PROVED) |
| weight floor wt₃(2ⁿ) | ≥ 46 for n > 8 (371, unchanged) |
| 2⁸ shadow | removed as a blind spot at L = 128 (PROVED); floor there 132 |

## What I'd weld next

1. **Run 371's mirror co-weight map at L = 128, on the 2⁸ ray only.** That ray is a single class mod lcm(2·3¹², ord₁₂₈). Its residue is now known exactly, so the co-weight computation that needed an order closure in 371 becomes a direct evaluation. That is where the sink actually pays.
2. **Hybrid lengths.** L = 128·9 = 1152 has v = 9 *and* the 3-smooth primes that keep part of the cycle small. The question is whether the small-order part of 3¹¹⁵² − 1 alone already carries the sink. If a sub-modulus 2⁹·(small odd part) works, the anchor rays can be handled with a cycle of manageable size.
3. **Stop asking 3^L − 1 for floors above 8 on its own.** The cap is structural: it grows only like the digit sums of the first powers of 2 above the sink depth. Every future floor has to pair a cyclic modulus with a 3^m low end, so the design question becomes how to choose the pair (m, L) to maximize the minimum over *surviving* classes per unit of computation.

## Files

- `scripts/lib394.py`: trits, S₃, the N(X) lift, the CRT shadow
- `scripts/p0_394.py` → `raw/P0.txt`
- `scripts/sweep394.c` → `raw/E1_sweeps.txt`
- `scripts/e1b_394.py` → `raw/E1_product_floors.txt`
- `scripts/e2_394.py` → `raw/E2_window_lp.txt`
- `scripts/ctrl394.py` → `raw/CTRL.txt`; `raw/CTRL_harness_selftest.txt`, `raw/CTRL_seam.txt`
