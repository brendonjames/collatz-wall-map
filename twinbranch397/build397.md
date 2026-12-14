# Build 397: the soft-landing spike and the anatomy of the eternal twin

Folder: `twinbranch397/` (`scripts/`, `raw/`). Synced from `partypooper367/` (gauntlet, name scan), `frobmod366/scripts/lib366.py` (the twin, B₃,₂, C2 and contractive maps; imported read-only), `radheight364/scripts/radlib364.py` (exact radicals), the 319/366 champion seed, and `harness294/`.

## The headline

1. **27's landing has no square at all (PROVED).** 2⁷⁰ − 3⁴⁴ = 195,820,718,533,800,070,543 = 7 · 41 · 163 · 9,837,019 · 425,525,537. That is squarefree. So the brief's premise "find the squared prime that pushed 27 over 1" is false: there isn't one. 27 crossed q = 1 by **landing softly**.

2. **The exact criterion (PROVED).** For a landing identity 3^a + B = 2^K (x₀ = 3^m, a = U + m), rad(ABC) = 6·rad(B), so

  **q > 1 ⟺ Sq(B) > 6B/2^K = 6(1 − ρ)**, where Sq(B) = B/rad(B) and ρ = 3^a/2^K.

   Here 1/ρ = ∏ over the odd values visited of (1 + 1/(3x)). This is an exact Fraction identity, checked. So with squarefree B:

  **q > 1 ⟺ ∏ (1 + 1/(3x_t)) < 6/5 ⟺ the landing gap K − a·log₂3 is under log₂(6/5) = 0.263 bits.**

   27's drift product is 1.19885, just under 1.2. That gives 6(1 − ρ) = 0.99520 < 1 = Sq, and q = 1.000099. The brief's "q > 1 ⟺ Sq > 6" is only a sufficient condition. It says 27 should have failed.

3. **Your irony is real, just with a different engine.** For seeds that are pure powers of 3, the seed vanishes from the radical. Then the only thing that matters is how close the landing pair (a, K) sits to a {2, 3} collision. That closeness is set by the small odd numbers the orbit visits on the way down (73% of 27's log-drift comes from its 8 smallest odd values). In 26 of 36 distinct landing triples from 3^m (m ≤ 300) the orbit lands softly enough for q > 1 with no square needed. **3^62 lands on 3³⁰⁶ + B = 2⁴⁸⁵**, which is exactly the lower mediant (306, 485) of log₂3 from Build 396. It drops onto 2¹⁰ from 341 and skips 5 entirely: 6(1 − ρ) = 0.0061, so q ≥ 1.0154 with no factoring at all.

4. **The twin's real shadow is strictly increasing (PROVED structure, COMPUTER-ASSISTED certificate).** Inversions are impossible: the map is strictly increasing, and the gap between neighbouring orbits can only stay put or grow. Ξ(z₀) = Ξ(z₀ + 1) would need that gap to stay ≤ 7 forever, which means the orbit avoids a letter set forever, a relay-type survival condition. For z₀ = 4..500 every neighbour pair escapes within 63 steps, and Ξ is certified strictly increasing (50-digit enclosures).

5. **The offset band is [−3, 4], not [−3.375, 4.5] (PROVED).** Each letter carries weight (8/9)^j/9, not (8/9)^j/8. The band is width 7, so a single real constant does not pin z_t by rounding: round(Ξ·(9/8)^t) = z_t on only 85 to 88 of 200 steps.

## P0. Premise checks

### P0.1 27's landing (`raw/P01_27.txt`) (PROVED, exact)

- 3x+1 from 27: U = 41 odd steps, K = 70 halvings. The identity 3⁴¹·27 + C = 2⁷⁰ holds exactly, with C = 2⁷⁰ − 3⁴⁴.
- C = 7 · 41 · 163 · 9837019 · 425525537, **squarefree**. rad(ABC) = 6·rad(C) = 1,174,924,311,202,800,423,258. q = 1.00009918393.
- ρ = 3⁴⁴/2⁷⁰ = 0.834133; 6(1 − ρ) = 0.995200. Sq(C) = 1 > 0.9952, so q > 1 ✓.
- 1/ρ = ∏ over 27's 41 odd values of (1 + 1/(3x)) = 1.198849 (exact Fraction identity). The last odd value is 5, and the smallest five visited are 5, 23, 27, 31 and 35.
- σ (the 2-adically reduced curve ratio) = 5.8048.

**The general equivalence (PROVED).** For x₀ = 3^m converging to 1 the triple is 3^a + B = 2^K, with a = U + m, B = 2^K − 3^a odd and prime to 3, so gcd = 1. Then

  q > 1 ⟺ 2^K > 6·rad(B) ⟺ B/rad(B) > 6B/2^K.

For general x₀ the seed's radical prime to 6 joins in: q > 1 ⟺ Sq(B) > 6·rad′(x₀)·B/2^K. That is why non-smooth seeds rarely make it.

**The brief's one-line criterion, corrected (PROVED).**
- p² | B with p ≥ 7 gives Sq ≥ 7 > 6 > 6(1 − ρ), so q > 1. True, but rarely needed.
- 5² | B (Sq ≥ 5) is enough whenever ρ > 1/6. In the census ρ never fell below 0.80 (6(1 − ρ) ≤ 1.1993), so any repeated odd prime at all decides it.
- **The criterion that actually fires is free: 6(1 − ρ) < 1 ⟹ q > 1, no factoring at all.** It also gives the certified bound q ≥ K·log 2 / log(6B).

### P0.2 The twin's fixed-point box (`raw/P02_twin.txt`) (PROVED, checked on |z| ≤ 10⁵)

Let f(z) = (9z + d)/8 with d ≡ −z mod 8 and d ∈ {−3, …, 4}.
- **Fix(f) = {−4, −3, −2, −1, 0, 1, 2, 3}.** f(z) = z ⟺ d = −z, and −z lies in the letter range exactly for z ∈ [−4, 3].
- **f(z) > z for z ≥ 4 and f(z) < z for z ≤ −5.** We have f(z) − z = (z + d)/8, and z + d ≡ 0 mod 8. So z ≥ 4 forces z + d ≥ 8, and z ≤ −5 forces z + d ≤ −8.
- **f is strictly increasing.** f(z + 1) − f(z) = (9 + d′ − d)/8 ≥ 2/8, and it is an integer, so it is at least 1.
- **The difference walk (the key lemma).** For 1 ≤ e ≤ 7, f(z + e) − f(z) ∈ {e, e + 1}, and it steps up exactly when d(z) ≤ e − 4. For e ≥ 8 it is at least e + 1, so it grows geometrically after that. Checked exhaustively on residues.
- **Letters are a bijection.** z₀ mod 8^k ↔ letter words of length k (checked k ≤ 4, and PROVED by induction, since 9 is invertible mod 8). So for a uniformly random residue the letters are independent and uniform on {−3, …, 4}. Frequencies of 1/8 and v₂ = 1 bursts geometric with ratio 1/4 are PROVED in that sense.
- **Ghosts:** f(2) = 2 and f(−2) = −2, with B₃,₂ letters −2 and +2 there (centred y = −5, −9). Both are fixed points of both maps.

## E1. The landing census

### E1.1 x₀ = 3^m, m = 1..300 (`raw/E1_pow3.*`, `raw/E1_pow3_summary.txt`)

I factored B fully where possible (45 values of m ≤ 80 at 5 s each). Everywhere else I used the free threshold, plus a square screen p² | B for p < 10⁵.

| verdict | count over m |
|---|---|
| q > 1 for free (6(1 − ρ) < 1) | **259** |
| q > 1 by a square part (m = 15: 5² with threshold 1.052) | 1 |
| q < 1 (full factorization) | 17 |
| q < 1 unless a prime ≥ 10⁵ has its square in B | 23 |

**260/300 by seed, and 26/36 by distinct triple.** The brief guessed about 35%. The landing triple depends only on (a, K), and orbits merge, so the 300 seeds give just 36 distinct triples. One class covers 66 seeds between 193 and 274, and 3¹⁹ lands on exactly 27's triple. Of the 26 distinct q > 1 triples, **25 need no square at all**.

Other findings:
- Squares do appear: 5² at m = 15, 31² at m = 22, and 11² across a merge class m = 127–137. But only m = 15 needs one.
- Highest q among fully factored: **1.049297 at m = 4** (3¹⁰ + 6487 = 2¹⁶, with B = 13·499 squarefree, threshold 0.594). Highest σ: **6.0634 at m = 22**, the only curve ratio above 6 in the factored set.
- **The last odd value before the final power of 2 is 5 for 296 of 300 seeds**, and 341 for the other 4. That 5 alone costs a factor 16/15, which leaves room only for a drift of 1.2/1.0667 = 1.125 from everything else. Landing via 341 → 1024 costs only 1.001, so q > 1 is nearly automatic. That is m = 62's lower-mediant landing.

### E1.2 General seeds 2 ≤ x₀ ≤ 5000 (`raw/E1_general.txt`) (COMPUTER-ASSISTED, every B factored)

- 12 seeds are powers of 2. They have U = 0 and B = 0, so there is no triple: this is the base-4 commensurable control, correctly refused.
- **q > 1 on 89 seeds**, of which 60 are free and 29 come from squares. 4898 have q < 1, all by full factorization.
- **Smooth seeds 2^a·3^b: 33 of 45 have q > 1. Every other seed: 56 of 4942.** That is the "seed vanishes from the radical" effect, measured: a 73% hit rate against 1.1%.
- The non-smooth winners lean on squares in the seed (75 = 3·5², 605 = 5·11², 1323 = 3³·7²) or on one-step drops onto a power of 2. For example 1365 = (4⁶ − 1)/3 gives 3·1365 + 1 = 4096 directly.

### E1.3 B₃,₂ from y₀ = 3^m, m = 1..60, to the first hit of {1, 7, 9} (`raw/E1_b32_pow3.txt`)

- Landing on 1: 24 with q > 1 (4 of them by the free bound), 2 with q < 1, 4 unresolved.
- Landing on 9: 16 with q > 1. The gcd 9 is divided out, so it is the same {2, 3} shape.
- Landing on 7: 5 with q > 1, 6 with q < 1, 3 unresolved. Here 7 enters the radical, so fewer get over.
- So the same soft-landing effect holds on B₃,₂ (MEASURED).

## E2. The twin's long-time anatomy (`raw/E2_stats.txt`, `raw/E2_xi.txt`)

**Letters and bursts (MEASURED, matching the PROVED residue law):**

| orbit | steps | letter frequencies (−3 … 4) | bursts of v₂ = 1: share of length 1 / 2 / 3 / 4 (law 0.750 / 0.188 / 0.047 / 0.012) |
|---|---|---|---|
| champion (227-bit seed) | 10,000 | 0.125 0.122 0.119 0.127 0.120 0.129 0.133 0.125 | 0.763 / 0.182 / 0.041 / 0.010; the opening burst is the full 78-step B₃,₂ life |
| 500 random seeds in [4, 2000] | 2,000,000 | 0.1252 0.1248 0.1252 0.1252 0.1253 0.1244 0.1248 0.1251 | 0.749 / 0.188 / 0.047 / 0.012; longest 9 |

From the champion, B₃,₂ runs 78 steps with letters identical to the twin's. At step 78 the twin's letter is +1, outside {−2, +2}, and B₃,₂ dies there. **B₃,₂'s life is exactly the first-hitting time of a letter outside {−2, +2} on the twin** (PROVED, by definition of the two letter rules).

**The real shadow Ξ(z₀) = lim (8/9)^t z_t = z₀ + Σ (8/9)^s d_s/9.**
- Enclosures from T = 1000 steps: Ξ ∈ (8/9)^T [z_T − 3, z_T + 4], width below 5·10⁻⁵¹.
- Values: Ξ(4) = 5.19544896392362185906460915572195169945, Ξ(5) = 5.84488008441407459144768530018719566188, Ξ(100) = 100.911775879662626967…, Ξ(500) = 500.929246686100617056….
- **Strictly increasing on 4..501, certified. No inversions and no ties.**
- Why no inversion can ever happen (PROVED): by the difference walk, the gap e_t between the orbits of z₀ and z₀ + 1 never decreases. Then (Ξ(z₀ + 1) − Ξ(z₀))·(9/8)^t = e_t + (offset difference), with offsets in [−3, 4]. So Ξ(z₀ + 1) ≥ Ξ(z₀) always, with **equality ⟺ e_t ≤ 7 forever**. That would need the orbit of z₀ to see at most six "step-up" letters in its whole infinite life. It is a relay-type survival condition, and it is OPEN whether any z₀ ≥ 4 satisfies it.
- Measured: every neighbour gap escapes past 7 within **63 steps** (worst z₀ = 93; mean 22). The smallest certified gap is Ξ(94) − Ξ(93) = 0.0045.
- **The rounding rule fails.** Offsets observed on t < 200 lie in [−0.92, 2.30], mean about 0.5 (the mean letter is 1/2). round(Ξ·(9/8)^t) = z_t on only 85 to 88 of 200 steps. A width-7 band can't pin an integer the way ⌈3k/2⌉'s width-below-1 band did. The twin needs its residue data, not just its real constant.

## Controls (`raw/CTRL_*`)

| control | result |
|---|---|
| C1, base 4 / x₀ = 2^a | U = 0, B = 0, no triple, refused (12 seeds); gauntlet C1 ✓ |
| C2, the (3, 2) relay | Fix = {−1, +1}; map strictly increasing; Ξ_C2 strictly increasing on odd u₀ = 3..999 (certified) ✓ |
| C3, ghosts z = ±2 | fixed on the twin and on B₃,₂ ✓ |
| 5x+1 cycles 13, 17 | lap 125 + 3 = 128 meets the same criterion (Sq = 1 > 10B/2^K = 0.234), q = 1.4266 ✓ |
| 5x+1 seed 7 (growing) | q = 0.645, 0.716, 0.777, 0.814 at t = 10–40, below 1 with no landing ✓ |
| contractive (2, 3) | fixed points {−1, 0, 1}; all \|z₀\| ≤ 10⁴ reach one within 22 steps ✓ |
| `shtuka_gauntlet.py --verify` | VERIFY PASSED, 20 of 20 ✓ |
| `blindspot_harness.py --selftest` | 32 [ok], SELFTEST PASSED ✓ |
| name scan | clean ✓ |

## Audit 269 placement

| result | tag | bucket |
|---|---|---|
| 2⁷⁰ − 3⁴⁴ squarefree; 27's q > 1 comes from drift product 1.19885 < 6/5 | PROVED (exact) | A |
| q_landing > 1 ⟺ Sq(B) > 6(1 − ρ); free test 6(1 − ρ) < 1 | PROVED | A |
| Brief's "q > 1 ⟺ Sq > 6" is only sufficient (27 is a counterexample) | PROVED | A |
| 3^m census: 260/300 seeds, 26/36 distinct triples, 25 of them square-free | COMPUTER-ASSISTED | B |
| 3^62 lands on the (306, 485) lower mediant | COMPUTER-ASSISTED | B |
| Smooth seeds 33/45 vs others 56/4942 | COMPUTER-ASSISTED | C |
| Twin: Fix = [−4, 3], monotone, strictly increasing map, difference walk, letter bijection | PROVED | A |
| Offset band [−3, 4] | PROVED | A |
| Ξ non-decreasing always; equality ⟺ eternal gap ≤ 7 | PROVED | A |
| Ξ strictly increasing on 4..501 | COMPUTER-ASSISTED (certified enclosures) | B |
| Letter frequencies and burst law on individual orbits | MEASURED | C |
| Whether any z₀ ≥ 4 has Ξ(z₀) = Ξ(z₀ + 1) | OPEN | D |

## Status ledger

- **PROVED:** the landing criterion and its free form; 27's mechanism; the twin's fixed box, monotonicity, difference walk, offset band and letter bijection; Ξ monotone.
- **COMPUTER-ASSISTED:** the 3^m census; the general census to 5000 (all factored); Ξ certified increasing on 4..501.
- **MEASURED:** letter and burst statistics; the B₃,₂ landing census; the failure of the rounding rule.
- **OPEN:** Ξ injectivity in general (equivalent to an eternal "few step-ups" relay); whether q_landing(3^m) > 1 has a limiting frequency.

## What I'd weld next

1. **Landing as a relay.** "q_landing > 1" is the event that the last few odd values contribute less than a 6/5 drift. Build the backward tree from 1 (5 ← 3, 13 ← 26 …) and price each branch's drift. That gives an exact density for soft landings among all seeds, instead of a sample.
2. **The Ξ-tie question as a tube.** Ξ(z₀) = Ξ(z₀ + 1) ⟺ the twin orbit sees at most six step-up letters forever. That is a sliver condition of the same shape as B₃,₂'s survival, at a different alphabet. Run it in the tube engine. It ties the twin's real shadow straight back to the main extinction question.
3. **Mediant landings.** m = 62 landed on (306, 485). Search 3^m (and 2^a·3^b) seeds for landings on the next lower mediants, (971, 1539) and up. Those are the maximum-quality landings available.
