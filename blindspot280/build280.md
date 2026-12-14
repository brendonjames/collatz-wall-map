# Build 280 (blindspot): the R₀⁺ barrier, the 2-adic face of #406, and the weight ladder

**Bottom line.**

1. **#406 weight 4 is closed for every n (E2, COMPUTER-ASSISTED; no imported bounds).** The equation 2ⁿ = 1 + 3ᵃ + 3ᵇ + 3ᶜ with 1 ≤ a < b < c has exactly one solution: **n = 8, (a,b,c) = (1,2,5)**. The proof splits on v₃(n). Everything in it is a valuation at 2 or 3, or a congruence at one of the primes 7, 19, 73, 757, 193 and 257. Two finite residue tables are checked by machine. Real size enters only as "n > 8 ⇒ c > 5" and "n > 6 ⇒ c > 3". So any 2ⁿ in 𝒞₃ with n > 8 now has **weight ≥ 6**.
2. **Your 65537 cascade on 2ⁿ − 13 = 3ᶜ is correct, with one slip that doesn't matter (E2.2).** Step 2 should read v₂(c−5) = **6**, not 5, because v₂(3ʲ−1) = 2 + v₂(j) for even j. The contradiction still fires. **65537 isn't needed:** the chain 193 → 257 already gives 2⁸ | j. The equation also has a second solution you didn't list, (n,c) = (4,1), which is harmless for weight 4.
3. **The fracture sits exactly between w = 4 and w = 6 (E2.6, MEASURED/COMPUTER-ASSISTED).** The cascade needs one free power on each side of the anchor identity. Weight 6 produces slices with two free 3-powers, and their 2-adic valuation is no longer pinned. Both cheap prime kills that finished w = 4 fail at w = 6: the 133 lemma has 10,800 survivors and the 7/73 clash has 5,832. Five weight-6 "anchors" with repeated exponents exist below n = 30, and each one passes every congruence at primes ≥ 5.
4. **R₀⁺ Barrier Theorem (E1, PROVED).** Every claim in P0.1 holds. Inside them is one clean law: **T^k(c + h) = T^k(c) + (3^u/2^k)·h**. The constant term runs the ordinary integer orbit, and the infinite part only gets rescaled. So the runaways of R₀⁺ are exactly integers whose orbits have 3^u/2^k unbounded, wearing a positive infinite coat. Your gem is true and proved: **every negative cycle has 3^u > 2^k.** Each one spawns infinitely many positive runaways. B₃ stays bounded on R₀⁺ but never terminates, and so does the plain halving wire.
5. **The axiom R₀⁺ lacks is a weld between the 2-adic place and real size (E1.2, PROVED lemma).** The weld: *a nonzero number's 2-adic valuation is at most its bit length.* In R₀, t is divisible by every 2ᵏ. The **Periodic-Word Exit Lemma** shows that an orbit can shadow a periodic word (a cycle's letters) for exactly v₂(x − x_w) letters. So the weld kills every runaway of the closed kind, and what's left is the aperiodic empty cell. The same weld is what turns 2ⁿ | f(3) into f(3) = 2ⁿ for #406. **Both problems weld their two places in the same spot.**
6. **E3 (MEASURED).** The 2-adic constraint alone dies at K*(n) ≈ d ≈ 0.63n: the slope is 0.635 for n = 9…58. The survivor counts follow 2^(d−1−K) almost to the unit. In base 5 it dies at ≈ 0.40n, and in base 4 it never dies. A solution needs an extra n − d ≈ 0.37n bits of 2-adic coincidence, and only real size can supply those. Your "c_{d+1} barely reaches 2^(n−d−1)" holds on only 36.9% of n. **On the other 63.1%, #406 dies by size alone.**

**Standing wall:** loop floor **10,781,274 ups** and #406 count **2N^(log₃2)**, both unchanged. **Not a wall break.** W4 is a pointwise all-n theorem, but its object has a fixed-size description (four exponents), so it lands in Bucket D on the closed side, not in the empty cell. What did move is the **#406 weight floor: any counterexample has weight ≥ 6.**

Folder: `blindspot280/`. Script: `scripts/blindspot280.py`. Run `python3 -I scripts/blindspot280.py <P0|E1|E2|E3|CTRL|ALL>` from `blindspot280/` (numpy only for E3; ALL takes about 1.5 min). Output: `raw/P0.txt`, `raw/E1.txt`, `raw/E2.txt`, `raw/E3.txt`, `raw/CTRL.txt`, `raw/all280.txt`. Every `assert` is a checked claim. All arithmetic is exact: Python integers, `Fraction`, and for E3 uint64 residues mod 2⁶⁴ (only the low ≤ 64 bits are ever read).

Status tags as in Volume 4: **PROVED** (argument written here), **COMPUTER-ASSISTED** (argument + exhaustive exact computation), **MEASURED**, **CONDITIONAL**, **HEURISTIC**.

Vocabulary, mapped once and then used plainly: *lift laws* = the brief's LTE (how the 2- or 3-valuation of xᵐ − 1 grows with m); *binomial-weight sums H_i* = the brief's Hasse derivatives at X = 1; *own-place size reading* = the fact that v₂(2ⁿ) = n is a statement about the size of n.

---

## P0. Premise checks

| # | Brief's claim | Verdict |
|---|---|---|
| 1a | R₀ is a commutative ring, ordered by leading coefficient, discretely ordered | **PROVED** and checked on 3000 random triples. Constant terms multiply (pq)(0) = p(0)q(0), so integrality is kept. Discreteness: if deg p ≥ 1 then 1 − p has the opposite leading sign. So 0 < p < 1 forces p to be constant, hence an integer, which is impossible. |
| 1b | Unique Euclidean division by every m ≥ 2 | **PROVED.** p = mq + r with q ∈ R₀ ⟺ q(0) = (p(0) − r)/m ∈ ℤ ⟺ r ≡ p(0) (mod m). So r is unique and **depends only on p(0)**. The infinite part h(t) = p − p(0) ∈ tℚ[t] is divisible by every m. Checked on 3000 random (p, m), m up to 65537. 76/5 and 251/13 are not in R₀. |
| 1c | No non-constant T-cycles (nor T₅-cycles) | **PROVED** via the structure law below: T^k(p) = p with h ≠ 0 forces 3^u = 2^k (or 5^u = 2^k) with k ≥ 1, and an odd number can't equal an even one. Checked on 400 random p × 60 steps. |
| 1d | T^k(t−1) = (3/2)^k t − 1, T^(3m)(t−5) = (9/8)^m t − 5, T^(11m)(t−17) = (2187/2048)^m t − 17 | **Confirmed exactly** for m = 1…40. |
| 1d | B₃ bounded on R₀⁺, leading coefficient ≤ (3^⌈k/2⌉/2^k)·c_d → 0, never reaches degree 0 | **PROVED** and checked on 300 random (p, s) × 200 steps. The degree is constant, the leading coefficient is exactly c_d·3^u/2^k with u ≤ ⌈k/2⌉, state-0 values strictly decrease, and every value is ≤ 2p. **Bounded, and never terminates.** The same holds for plain halving, which can't be proved to stop in R₀⁺ either (CTRL). |
| 2 | 2ⁿ ∈ 𝒞₃ ⟺ ∃ f ∈ {0,1}[X], deg ≤ d, f(0) = 1, 2ⁿ \| f(3) | **PROVED;** brute force for n ≤ 22 (all f); the size cap (3^(d+1)−1)/2 < 2^(n+1) is checked for n ≤ 5000. **Refinement:** f(0) = 1 is not a real hypothesis. Once f ≠ 0 and f(3) = 2ⁿ, 3 ∤ f(3) forces ε₀ = 1. The working hypothesis is **f ≠ 0**. n = 0 is fine (d = 0, f = 1). |
| 2 | Base 4 on the same equivalence | **Confirmed** (n ≤ 24, all f). With f(0) = 1 there are no solutions at all, since f(4) is odd. With f ≠ 0 the solutions are exactly f = X^(n/2) at even n and nothing at odd n (f(4) < 2^(n+1)/3 < 2ⁿ). The f(0) = 1 clause is precisely what base 4 can't satisfy. |
| 3 | Odd weights die for n ≥ 1 | **PROVED:** f(1) ≡ f(3) (mod 2). Digit sum of 2ⁿ checked even for n ≤ 3000. |
| 3 | w = 2 three-line proof | **PROVED** (E2.1 below, with the legs marked). |
| 3 | w = 4: f(−1) ≡ 0 (mod 4); mod 8 kills all-even; forces f(−1) = 0 | **PROVED** as a special case of a general law. **Parity law (n ≥ 3):** with o = number of odd exponents, **w + 2o ≡ 0 (mod 8)**, because 3^even ≡ 1 and 3^odd ≡ 3 (mod 8). For w = 4 that gives o = 2 (so f(−1) = 0). For w = 2 it is impossible (a third proof of w = 2). For w = 6, o ∈ {1, 5}; for w = 8, o ∈ {0, 4}. Checked: all 90 triples a<b<c ≤ 12 with 8 \| 1+3ᵃ+3ᵇ+3ᶜ have f(−1) = 0. |
| E1 | "3^T ≡ 0 mod 2^∞ violates gcd" | **Correct.** 3^T is odd. |
| E1 | "set 3^T ≡ −1 or −5 mod 2^∞" | **−1 is impossible:** 3^T ≡ 1 or 3 (mod 8) always, and −1 ≡ 7. **−5 is possible** (−5 ≡ 3 mod 8). It forces a *second climb* whose length is v₂(3^T + 5). That is the 3-term slice question v₂(3ᶜ + K) from E2, **not** #406 itself. "Identical to #406" overstates it: it's the same species, one level down. |
| E2 | Cascade on 2ⁿ − 13 = 3ᶜ | **Conclusion correct; one slip** (v₂(c−5) = 6, not 5); 65537 is not needed; second solution (4,1) missing. Full audit in E2.2. |
| E3 | "c_{d+1} just barely reaches 2^(n−d−1), within 1.5" | **True as a ratio:** max c_{d+1} / 2^(n−d−1) = 3^(d+1)/2^(n+1) ∈ [0.500, 1.499]. **But** it is ≥ 1 for only 1107 of n ≤ 3000 (36.9%). For the other 63.1%, even f = 11…1 falls short, and #406 fails by size alone. |

---

## E1. The R₀⁺ barrier and the axiom ladder above it

### E1.0 The structure law (PROVED)

Write p = c + h with c = p(0) ∈ ℤ and h ∈ tℚ[t]. By P0.1b, p's parity is c's parity. So

- p even: p/2 = c/2 + h/2;
- p odd: (3p+1)/2 = (3c+1)/2 + (3/2)h.

By induction:

$$T^k(c + h) = T^k_{\mathbb Z}(c) + \frac{3^{u_k}}{2^k}\,h,\qquad u_k = \#\{\text{odd steps among the first } k \text{ of } c\text{'s integer orbit}\}.$$

The same holds for T₅ (multiplier 5^u/2^k) and for B₃ (multipliers 3/2, 1/2 and the cooling 1/2, driven by c's integer B₃ orbit with its state bit). Checked exactly on 400 random p for 60 steps.

**Reading.** R₀ is ℤ plus a part that every integer divides: an element that is "profinitely zero" but real-positive and infinite. Every congruence test sees only c, and the size sees only h. **R₀⁺ is the Profinite-Positivity Split from Volume 4 §4.3 built as an actual ring.** The local data of t − 1 is that of −1, a genuine negative cycle, while its sign is positive.

### E1.1 Theorem (R₀⁺ Aperiodic Separation; PROVED)

R₀⁺ satisfies: commutative ring arithmetic; a discrete order compatible with + and ×; unique division with remainder by every integer m ≥ 2; T, T₅, B₃ and halving well defined and positivity-preserving; no non-constant T- or T₅-cycles; and **every B₃ orbit bounded above**. Yet T has infinitely many unbounded orbits. Precisely:

**(i) Every negative cycle has 3^u > 2^k.** Let a T-cycle of integers have k steps, u odd steps, and odd members x_i. Multiply T(x)/x around the cycle: even steps give 1/2 and odd steps give (3 + 1/x_i)/2. The product is 1, so

$$\prod_{\text{odd } i}\Big(3 + \frac1{x_i}\Big) = 2^k.$$

A nonzero cycle has u ≥ 1 (an all-halving cycle is x = x/2^k, so x = 0). If the cycle is negative, put y_i = −x_i ≥ 1. Every factor is 3 − 1/y_i, which lies in [2, 3), so 2^k < 3^u. **∎** Conversely, a positive cycle has every factor > 3, so 3^u < 2^k. The sign of the cycle is exactly the sign of 3^u − 2^k. Checked on every integer cycle with |x| ≤ 10⁵: −1 (3/2), −5 (9/8), −17 (2187/2048), and {1,2} (3/4).

**(ii) Each one spawns runaways.** For c on a negative cycle and any h ∈ tℚ[t] with positive leading coefficient, the structure law gives T^(km)(c + h) = c + (3^u/2^k)^m h, which is unbounded. Different h give different orbits, so there are infinitely many independent runaways per cycle. The three known cycles give t − 1, t − 5, t − 17 and all their multiples and shifts in h.

**(iii) Classification.** For h ≠ 0, c + h is a T-runaway iff 3^(u_k)/2^k is unbounded along c's integer orbit. For every c checked (all integers enter {0}, {1,2}, {−1}, {−5} or {−17}), this means exactly: **c's integer orbit ends in a negative cycle.** The runaways of R₀⁺ are negative integers wearing a positive infinite coat.

**(iv) B₃ is bounded, not terminating.** B₃ never takes two ups in a row, so u_k ≤ ⌈k/2⌉ and the multiplier on h is ≤ 3^⌈k/2⌉/2^k: 3/2 at k = 1, ≤ 3/4 afterwards, tending to 0. The constant part runs an integer B₃ orbit, which is bounded (Build 235, both signs). So every iterate is ≤ (3/2)h + C: **bounded above.** But h never vanishes, so the orbit never reaches a constant and never enters {1,2} or {3,5}: **an infinite descent with no bottom.** R₀⁺ is not well ordered. Build 235's termination proof (step 3, "values ≥ 4 strictly decrease, so we reach {1,2,3}") uses well-ordering and dies here. Its boundedness half survives.

**Consequence (PROVED).** Any argument whose axioms all hold in R₀⁺ (ring identities, order, discreteness, division with remainder at every modulus, every congruence at every prime, no non-constant cycles, positivity, bounded-window descent of B₃ type) **cannot prove that 3x+1 orbits are bounded.** It can still prove that B₃ is bounded, exclude 76/5 and 251/13 (not elements), and exclude non-constant cycles. This is the brief's meta-theorem, now with a proof.

**5x+1 inside R₀⁺ (COMPUTER-ASSISTED).** The T₅ cycle −1 → −2 has 5/4 > 1, so t − 1 runs away. The positive cycles 1, 13, 17 have 5^u/2^k = 25/32, 125/128, 125/128 < 1 and contract (the product identity again: ∏(5 + 1/x_i) = 2^k > 5^u for positive cycles). t + 7 carries the multiplier 2^287.1 after 2000 steps (MEASURED; 7's integer orbit is already 291 bits). R₀⁺ predicts runaways for 5x+1 too, which is consistent with what's believed.

### E1.2 One rung up: what R₀⁺ is missing

**Why R₀⁺ has no cold feed.** In ℤ, the climb from 2^T − 1 lasts exactly T steps and lands on 3^T − 1 (checked T ≤ 199). The climb stops because 2^T − 1 − (−1) = 2^T has 2-adic valuation exactly T, a finite number. In R₀, t − 1 − (−1) = t has **infinite 2-adic valuation**: 2ᵏ | t for every k. The orbit never learns where its seed "ends".

**Periodic-Word Exit Lemma (PROVED; checked).** Let w be a loop word of length k with u ups, D = 2^k − 3^u (odd, prime to 3), loop point x_w = S_w/D. If the orbit of x follows w for m full periods, then

$$T^{km}(x) - x_w = (3^u/2^k)^m\,(x - x_w),\quad\text{so}\quad 2^{km} \mid 3^{um}\,(Dx - S_w),\ \text{hence}\ 2^{km}\mid Dx - S_w.$$

So **an orbit can follow a periodic word for at most v₂(Dx − S_w) letters.** For the D = ±1 loops (−1, −5) the bound is exact. Checked: x = x_w + 2^V·odd follows the −1, −5 and −17 words for exactly V letters (V < 40, four odd parts each).

**The weld.** In ℕ, a nonzero z has v₂(z) ≤ log₂|z|. Call this **the cold-feed axiom: 2-adic valuation is bounded by bit length.** It is false in R₀ (t), and it is exactly what the Exit Lemma needs. Add it, and every runaway that eventually rides a periodic word dies after at most log₂|Dx − S_w| letters. **That is every runaway on the closed side of Audit 269's closure axis.** What's left is runaways whose word is never eventually periodic: the empty cell.

**The ladder (PROVED rungs; the existence of nonstandard models at rung 3 is imported, CONDITIONAL on the standard construction, and is not used by any lemma here):**

| Rung | Structure | Axiom added | Kills | Still admits |
|---|---|---|---|---|
| 0 | ℚ₍₆₎⁺ | ring, order, 2- and 3-integrality, closure identity | — | ghost cycles 76/5, 251/13 (nothing in (0,1) is excluded) |
| 1 | **R₀⁺** | **discreteness** (nothing strictly between 0 and 1; division with remainder at every m) | ghost cycles, non-constant cycles | **periodic-word runaways** t − c for every negative cycle c; B₃ and halving bounded but non-terminating |
| 2 | any discretely ordered ring with an exponential where **v₂(z) ≤ log₂ z** | **cold feed: the 2-adic place is bounded by size** | every eventually-periodic runaway (Exit Lemma); climbs on 2^T − 1 end at step T | aperiodic forced-zone continuations: after the climb, 3^T − 1's low bits are 3^τ − 1 with τ = T's 2-adic image, a *fresh 2-adic seed* |
| 3 | ℕ | induction (well-order) | B₃ and halving now terminate | the conjecture itself |

**Faking the 2-adic tail of 3^T (PROVED; checked).** In a rung-2 structure, 3^T mod 2^j depends only on T mod 2^(j−2), because the order of 3 mod 2^j divides 2^(j−2). So the tail of 3^T is not free: it is 3^τ for τ the 2-adic image of T.

- 3^T ≡ 0 is impossible, because 3^T is odd.
- 3^T ≡ −1 is impossible, because 3^τ ≡ 1 or 3 (mod 8).
- 3^T ≡ −5 is possible. τ = log₃(−5) exists in ℤ₂, and T = 205,450,132,747 has 3^T ≡ −5 (mod 2⁴⁰).

After the climb, 3^T − 1 follows the integer orbit of −6 (−6, −3, −4, −2, −1, …) for exactly v₂(3^T + 5) = 40 letters. That's four letters down to −1 and then **a second climb on the −1 word.** Its length is how many 2-adic digits of T agree with a fixed 2-adic constant. That is the 2-adic version of Volume 4's ghost-truncation question, and it is the same kind of question as E2's slice equations v₂(3ᶜ + K) ≥ n.

**Bridge to #406 (PROVED, one line).** In E2/E3, the size cap f(3) < 2^(n+1) is what turns 2ⁿ | f(3) into f(3) = 2ⁿ. Restated: a positive integer with v₂ ≥ n and fewer than n + 2 bits must equal 2ⁿ. **That is the same cold-feed weld, read in the other direction.** Collatz uses it to cap how long an orbit can shadow a periodic word. #406 uses it to cap v₂(f(3)). Neither problem has any other place where 2-adic data and real size are welded.

---

## E2. The weight ladder

### E2.0 Search (COMPUTER-ASSISTED)

n = 0…5000, exact integers: 2ⁿ ∈ 𝒞₃ exactly for n = 0 (w=1), 2 (4 = 11₃, w=2) and 8 (256 = 100111₃, w=4). This covers every top exponent c ≤ 3154 (≥ 3000 as asked). **No weight-4 or weight-6 solution with 8 < n ≤ 5000.**

### E2.1 The free-zone pin and w = 2 (PROVED)

**Lift laws.** (i) v₃(2ᵐ − 1) = 0 for odd m and 1 + v₃(m) for even m. (ii) v₂(3ʲ − 1) = 1 for odd j and 2 + v₂(j) for even j.

*Proof.* (i) 2ᵐ ≡ (−1)ᵐ (mod 3). For m = 2k with k = 3ᵉk′ and 3 ∤ k′: 4^(k′) − 1 = 3·(4^(k′−1) + … + 1), and the bracket is ≡ k′ ≢ 0 (mod 3). Cubing z = 1 + 3ʳu (3 ∤ u, r ≥ 1) gives z³ − 1 = 3^(r+1)u(1 + 3ʳu + 3^(2r−1)u²), so each cube adds exactly one 3. (ii) For odd j, 3ʲ ≡ 3 (mod 8). For j = 2h: 9ʰ − 1 = 8·(9^(h−1) + … + 1), and the bracket is a sum of h odd terms. Squaring z = 1 + 2ʳu (r ≥ 3, u odd) gives z² − 1 = 2^(r+1)u(1 + 2^(r−1)u), so each square adds exactly one 2. So v₂(9ʰ − 1) = 3 + v₂(h) = 2 + v₂(j). ∎ Checked for m, j < 400.

**The pin.** If 2ⁿ ∈ 𝒞₃ with n ≥ 1 and w ≥ 2, write 2ⁿ = 1 + 3^(a₁)(1 + Σ 3^(a_i − a₁)). The bracket is ≡ 1 (mod 3), so **a₁ = v₃(2ⁿ − 1) = 1 + v₃(n), and n is even.** Writing n = 2·3^(a₁−1)·s, trit a₁ of 2ⁿ equals s mod 3. This uses 4^(3^(r−1)) = 1 + 3ʳw_r with w_r ≡ 1 (mod 3), which is proved by the cube step above, since w_(r+1) ≡ w_r. So **s ≡ 1 (mod 3)**. Checked for n ≤ 3000. The first free trit sits at height 1 + v₃(n) ≤ 1 + log₃ n: Audit 269's free zone, exactly.

**w = 2, three lines, with the legs marked.**
1. 2ⁿ = 1 + 3ᵃ ⇒ 2ⁿ ≡ 1 + 3ᵃ (mod 8). *(Digits at 2.)*
2. 1 + 3ᵃ ≡ 2 or 4 (mod 8), so v₂(1 + 3ᵃ) ≤ 2. *(Digits at 2.)*
3. v₂(2ⁿ) = n, so n ≤ 2. Since 1 + 3ᵃ ≥ 4, n = 2 and a = 1. *(Real size, twice: the own-place reading v₂(2ⁿ) = n, and positivity.)*

Second proof, at the 3-place: a = 1 + v₃(n) gives 3ᵃ ≤ 3n, so 2ⁿ ≤ 3n + 1 and n ≤ 3. Third proof: the parity law.

**Why w = 2 is easy, in one sentence.** The 2-adic "ghost exponent" log₃(−1) doesn't exist in ℤ₂ (−1 ≡ 7 mod 8 is not a power of 3), so v₂(1 + 3ᵃ) is bounded. The 3-adic ghost log₂(1) = 0 is an honest integer, so the 3-adic side pins a into the free zone. At w = 4, ghosts exist on both sides (E2.6), and that is what makes it work.

### E2.2 Your cascade on 2ⁿ − 13 = 3ᶜ: line-by-line audit

Anchor: 256 − 13 = 243. For n > 8, 3ᶜ = 2ⁿ − 13 > 243, so c > 5. Put m = n − 8 ≥ 1 and j = c − 5 ≥ 1. Then **2⁸(2ᵐ − 1) = 3⁵(3ʲ − 1).**

| Brief's step | Verdict |
|---|---|
| v₃ both sides: v₃(2ᵐ−1) = 5 ⇒ 162 \| m | **Correct.** m even, v₃(m) = 4 exactly. |
| 162 \| m ⇒ 19 \| 2ᵐ − 1 ⇒ 18 \| j; 9 \| j ⇒ 757 \| 3ʲ − 1 | **Correct** (ord₁₉(2) = ord₁₉(3) = 18; ord₇₅₇(3) = 9). Not needed. |
| v₂: v₂(3ʲ − 1) = 8, "3 + v₂(j) = 8 ⇒ v₂(j) = 5 ⇒ 32 \| j" | **Slip.** For even j, v₂(3ʲ − 1) = **2** + v₂(j). So **v₂(j) = 6**: 64 \| j, 128 ∤ j. (Your own n = 9 remark, "64 \| c − 5", had it right.) |
| 3⁴ + 1 = 2·41 ⇒ 20 \| m; 3⁸ + 1 = 2·17·193 ⇒ 96 \| m ⇒ 32 \| m | **Correct.** ord₄₁(2) = 20, ord₁₉₃(2) = 96 (2⁹⁶ ≡ 1, 2⁴⁸ ≢ 1, 2³² ≢ 1 mod 193). 3¹⁶ + 1 = 2·21523361 is correct arithmetic and unused. |
| 32 \| m ⇒ 65537 \| 2ᵐ − 1 ⇒ 2¹⁶ \| j, contradiction | **Correct.** 2¹⁶ ≡ −1 (mod 65537). 3 generates mod 65537: 3^32768 ≡ −1 (fifteen squarings), and the order is a power of 2 that doesn't divide 2¹⁵. With the corrected v₂(j) = 6 the contradiction still fires. |
| "only (8,5)" | **Missing (4,1):** 16 − 13 = 3. Harmless for w = 4 (c > b = 2). |

**The shortest chain (PROVED).** 64 \| j ⇒ 16 \| j ⇒ 193 \| 3ʲ − 1 (since 3⁸ ≡ −1 mod 193) ⇒ 96 \| m ⇒ 16 \| m ⇒ 257 \| 2¹⁶ − 1 \| 2ᵐ − 1 (since 2⁸ ≡ −1 mod 257) ⇒ ord₂₅₇(3) = 256 \| j (3¹²⁸ ≡ −1 mod 257) ⇒ 2⁸ \| j. That contradicts v₂(j) = 6. **The prime 257 = 2⁸ + 1 already does the job; 65537 is overkill.** The script's automatic engine finds the same ending (`raw/E2.txt`).

**Slice theorem K = 13 (PROVED).** 2ⁿ − 13 = 3ᶜ exactly for (n,c) = (4,1) and (8,5).

### E2.3 Theorem W4 (COMPUTER-ASSISTED: two finite residue tables; everything else by hand)

> **The equation 2ⁿ = 1 + 3ᵃ + 3ᵇ + 3ᶜ with 1 ≤ a < b < c has exactly one solution: n = 8, (a,b,c) = (1,2,5).**

*Proof.* By E2.1, n is even and a = 1 + v₃(n).

**Case I: 3 ∤ n (a = 1).** 2ⁿ − 4 = 3ᵇ(1 + 3^(c−b)), and the bracket is ≡ 1 (mod 3). So b = v₃(2ⁿ − 4) = v₃(2^(n−2) − 1) = 1 + v₃(n − 2), using n − 2 even and nonzero (n ≥ 6).
- *b ≥ 3.* Then 18 \| n − 2. Since 2³ ≡ 1 (mod 7) and 2⁹ = 512 ≡ 1 (mod 73), we get 2ⁿ ≡ 4 (mod 7·73). So 3ᵇ(1 + 3^(c−b)) ≡ 0, i.e. 3^(c−b) ≡ −1 mod 7 and mod 73. Mod 7, 3 has order 6 and −1 = 3³, so c − b ≡ 3 (mod 6): **odd.** Mod 73, 3⁶ = 729 ≡ −1 and 3 has order 12, so c − b ≡ 6 (mod 12): **even.** Clash.
- *b = 2.* 2ⁿ − 13 = 3ᶜ with c ≥ 3. By the K = 13 slice theorem, n = 8, c = 5. ✔

**Case II: v₃(n) = 1 (a = 2).** n = 6s with 3 ∤ s, so n ≡ 6 or 12 (mod 18), and 2¹⁸ ≡ 1 mod 7, 19 and 73.
- *Table 1 (COMPUTER-ASSISTED, 2 × 1296 cases).* Over all (b mod 36, c mod 36) (powers of 3 mod 7·19·73 have period 36), 1 + 9 + 3ᵇ + 3ᶜ ≡ 2ⁿ survives only for **n ≡ 6 (mod 18) with b ≡ c ≡ 3 (mod 36).** (n ≡ 12 is also excluded by s ≡ 1 mod 3.) The survivor is the shadow of the integer near-miss **64 = 1 + 9 + 27 + 27** (= 2101₃).
- Mod 757: 3⁹ ≡ 1, so 3ᵇ ≡ 3ᶜ ≡ 27 and 2ⁿ ≡ 64. ord₇₅₇(2) = 756 = 2²·3³·7 (checked: 2^(756/2), 2^(756/3), 2^(756/7) ≢ 1), so 27 \| n − 6. Also n ≠ 6 (3ᵇ + 3ᶜ ≥ 27 + 81 > 54). So v₃(2^(n−6) − 1) = 1 + v₃(n − 6) ≥ 4.
- Then 2ⁿ − 10 = 64(2^(n−6) − 1) + 54 has v₃ **exactly 3**. But 2ⁿ − 10 = 3ᵇ(1 + 3^(c−b)) has v₃ = b. So b = 3, and 2ⁿ − 37 = 3ᶜ with c ≥ 4.
- *Slice K = 37 (PROVED).* Anchor 64 − 37 = 27. For n > 6: 2⁶(2ᵐ − 1) = 3³(3ʲ − 1), so v₂(j) = 4, i.e. 16 \| j and 32 ∤ j. Same chain: 193 ⇒ 16 \| m ⇒ 257 ⇒ 2⁸ \| j. Contradiction. So the only solution is (6,3), which has c = b. **No solution.**

**Case III: 9 \| n (a ≥ 3).** Then 18 \| n, so 2ⁿ ≡ 1 mod 7 and mod 19. *Table 2 (COMPUTER-ASSISTED, 18³ triples):* **no sum of three powers of 3 is divisible by 133 = 7·19.** (Dividing by the smallest term, this is 324 pairs: 1 + 3^y + 3^z ≢ 0 mod 133.) But 2ⁿ − 1 = 3ᵃ + 3ᵇ + 3ᶜ. **No solution.** ∎

Cross-check: brute force n ≤ 3000 finds only n = 8. Every order and residue used is an `assert` in `raw/E2.txt`.

**Where real size enters:** only as "n > 8 ⇒ c > 5", "n > 6 ⇒ c > 3", "n ≠ 6", and b < c. And in disguise, through the own-place readings v₂(2⁸·(2ᵐ−1)) = 8 for m ≥ 1 and v₃(3⁵(3ʲ−1)) = 5 for j ≥ 1. Those say m ≠ 0 and j ≠ 0: **the anchor's exact valuations are how size gets in.**

**The certificate:** valuations at 2 and 3, plus the primes 7, 19, 73, 757, 193, 257. Nothing is imported.

### E2.4 The brief's Congruence-Obstruction Lemma

- **True, and trivial, at primes ≥ 5 alone (PROVED).** (8,1,2,5) satisfies every congruence mod any ℓ ∤ 6, and so do (8 + kL₂, 1, 2, 5 + jL₃) when L₂, L₃ are multiples of the relevant orders. Congruences prime to 6 can never separate a real solution from its lifts.
- **False once the 2-place is allowed (PROVED).** n ≥ 9 means 2⁹ \| 2ⁿ, so 512 \| 13 + 3ᶜ, which holds only for c ≡ 69 (mod 128). And 69 ≢ 5. The lift is cut by the 2-adic place, and Theorem W4 is a finite certificate. "Real size must enter to separate the anchor from its lifts" is right in spirit, and it enters as the **own-place valuation v₂(2ⁿ) = n**. That is the cold-feed weld from E1.2.

### E2.5 How far the cascade engine reaches (COMPUTER-ASSISTED + one PROVED lemma)

The engine (`cascade()` in the script) takes any anchor 2^(n0) − 3^(c0) = K > 0. It starts from the exact valuations v₃(m) = c0 − 1 and v₂(j) = n0 − 2, then passes divisibility back and forth through primes ℓ < 2·10⁵ (plus 65537): ord_ℓ(3) | j ⇒ ord_ℓ(2) | m, and vice versa.

**Certificate-size lemma (PROVED).** A contradiction needs v₂(D_j) > n0 − 2 or v₃(D_m) > c0 − 1. That means some prime ℓ with 2^(n0−1) | ℓ − 1 or 3^(c0) | ℓ − 1. **Every cascade certificate contains a prime larger than min(2^(n0−1), 3^(c0)).** The certificate grows exponentially with the anchor's height. That is real size coming back in through the size of the primes.

**Scan, all 496 anchors with n0 ≤ 40:**

| n0 | 3 | 4 | 5–17 | 18–40 |
|---|---|---|---|---|
| closed | 0/1 | 1/2 | **all** | 9 per row (the rows grow from 11 to 25 anchors) |

- The two failures at n0 = 3 and 4 are correct, because those slices have a second real solution: 2ⁿ − 3ᶜ = 5 at (3,1) and (5,3), and = 13 at (4,1) and (8,5).
- From n0 = 18 on, v₂(j) = 16, and no prime below 2·10⁵ has 2¹⁷ \| ℓ − 1. (The first is 786433 = 6·2¹⁷ + 1.) Those are stalls of the prime list, not counterexamples.
- The w = 4 proof only ever needed n0 = 8 and n0 = 6.

### E2.6 w = 6: where it stalls (MEASURED / COMPUTER-ASSISTED; nothing claimed beyond)

What still works at w = 6: the pin a₁ = 1 + v₃(n) with s ≡ 1 (mod 3), the parity law o ∈ {1, 5}, and the search (none for n ≤ 5000).

What breaks:

| w = 4 tool | w = 6 version | survivors |
|---|---|---|
| 133-lemma (Case III): three 3-powers never ≡ 0 mod 7·19 | five 3-powers ≡ 0 mod 133 | **10,800** ordered 5-tuples mod 18 (random model 14,207). With 7·19·73 (mod 36): **2,160** |
| 7/73 parity clash (Case I): 3^(c−b) ≡ −1 at both primes | 3^(e₂) + … + 3^(e₅) ≡ 0 mod 7·73 | **5,832** ordered 4-tuples mod 36 |
| single-anchor cascade | the slice e₂ = 2 is 2ⁿ − 13 = 3^(e₃) + 3^(e₄) + 3^(e₅) | anchor 2⁸ − 13 = 3·3⁴, with three free powers |

Counts of k-term zero sums mod 133 for k = 1…5: **0, 18, 0, 1422, 10800**. The k = 3 zero is the luck that w = 4 rode on.

**Anchors multiply.** Weight-4 near-misses (repeated exponents allowed, n ≤ 30) are 2⁴ = 1+3+3+9, 2⁶ = 1+9+27+27, and 2⁸ (real): three. Weight-6 near-misses are 2⁴ = 1+5·3, 2⁶ = 1+3·3+2·27, 2⁶ = 1+4·9+27, 2⁸ = 1+4·3+243, and 2⁸ = 1+3+9+3·81: five. Each one satisfies every congruence at every prime ≥ 5, so each needs its own exact-valuation cut.

**The mechanism (PROVED as a statement about the tool).** The cascade's engine is 2^(n0)(2ᵐ − 1) = 3^(c0)(3ʲ − 1), with **one free power on each side**, which pins v₂ of the right side and v₃ of the left exactly. With two free 3-powers the right side becomes 3^(b0)(3^(j₁) − 1) + 3^(c0)(3^(j₂) − 1), whose 2-adic valuation can be anything. **No starting valuation, no cascade.** w = 4 reduced, through its case tree, to slices with one free power. w = 6 doesn't.

**The exact fracture point.** Elementary valuation cascades close every #406 slice that reduces to *two terms with one free exponent each*. They stall at the first slice with *two free exponents on one side*. For #406 that happens first at weight 6.

---

## E3. The 2-adic carry chain and the extinction curve

**E3.1 (PROVED; checked on 300 random ε).** f(3) = Σ ε_j(1+2)ʲ = Σ_i 2ⁱH_i with H_i = Σ_j C(j,i)ε_j. The carry chain c₀ = 0, c_(i+1) = ⌊(H_i + c_i)/2⌋ reproduces the bits of f(3), and c_(d+1) = ⌊f(3)/2^(d+1)⌋ exactly. So 2ⁿ | f(3) ⟺ bits 0..d vanish and 2^(n−d−1) | c_(d+1). With the size cap this means **c_(d+1) = 2^(n−d−1) exactly.**

**E3.2 (PROVED + checked n ≤ 3000).** The largest possible c_(d+1) over all ε is ⌊(3^(d+1)−1)/2^(d+2)⌋, and its ratio to the target is 3^(d+1)/2^(n+1) ∈ [0.500, 1.499]. So the brief's "within a factor 1.5" is right. But the target is reachable only when (3^(d+1)−1)/2 ≥ 2ⁿ, i.e. when 2ⁿ ≤ 11…1₃. That happens for **1107 of 3000 n (36.9%)**. The condition is frac(nθ) ≤ 1 − θ, so the expected share is 1 − log₃2 = 0.3691, which matches. On the rest, #406 fails on the spot by real size: 2ⁿ is bigger than every 0/1 number of its length.

**E3.3 Extinction curve, base 3 (MEASURED, exact counts by meet-in-the-middle).** S(K) is the number of ε ∈ {0,1}^(d+1) with ε₀ = ε_d = 1 and f(3) ≡ 0 (mod 2^K), and K* is the last K with S > 0.

| n | 9 | 10 | 16 | 20 | 23 | 30 | 37 | 40 | 44 | 50 | 56 | 58 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d | 5 | 6 | 10 | 12 | 14 | 18 | 23 | 25 | 27 | 31 | 35 | 36 | 37 | 37 |
| K* | 8 | 4 | 10 | 10 | 16 | 14 | 25 | 24 | 28 | 35 | 35 | 37 | **47** | **47** |

(The full table for n = 9…60 is in `raw/E3.txt`.)

- **S(K) tracks 2^(d−1−K) to within a fraction of a percent.** At n = 59, K = 6: 1,073,750,050 against the model's 1,073,741,824.
- **K* − (d − 1) ranges from −3 to +11, mean +0.40.** The least-squares slope of K*(n) is 0.6811 over n = 9…60 and **0.6346** without n = 59, 60. Compare log₃2 = 0.6309.
- n = 9 reaches K* = 8 only because 256 itself has d = 5: the real solution bleeds in.
- **Record:** d = 37 reaches K* = 47 via f(3) = 4745·2⁴⁷ = 11110010110101101110101010110010110001₃. That's a 2⁻¹¹ event under the coin model. No structure is claimed.

**E3.4 Controls.**
- **Base 5** (ε₀ = ε_d = 1, n = 9…63 step 3): K*/n sits in 0.22…0.50, around log₅2 = 0.431 (MEASURED).
- **Base 4:** v₂(f(4)) = 2·min{j : ε_j = 1}. With ε₀ = 1, K* = 0. With only f ≠ 0, K* = 2d ≥ n − 1, and every even n survives to K = n. **No extinction (PROVED): the curve tells base 4 apart, so the control passes.**

**Reading.** Your prediction is confirmed: the 2-adic constraint alone dies near K ≈ d ≈ 0.63n, before K reaches n. But **K*(n) < n is exactly equivalent to n ∉ E** (for n ≥ 1, by P0.2). So the curve is a per-n restatement plus a coin model: Bucket C for the curve, D for each n. Its real content is the **margin n − K* ≈ 0.37n.** A solution needs that many extra 2-adic bits of coincidence, and the d + 1 free trits can't supply them. Only the size equality c_(d+1) = 2^(n−d−1) can. This is the 2-adic mirror of Volume 4's 3-adic offset requirement ("a solution needs offset ≈ 0.63n − r").

---

## Lethal-control gauntlet

| Control | E1 (R₀⁺ barrier, Exit Lemma) | E2 (W4, cascade) | E3 (extinction) |
|---|---|---|---|
| **5x+1** | R₀⁺ predicts runaways (the −1 cycle has 5/4 > 1; t + 7 has multiplier 2^287 at 2000 steps) and contraction on 1, 13, 17. Consistent: nothing false is proved. | n/a (no #406 analogue) | n/a |
| **Negative cycles −1, −5, −17** | **They generate the runaways.** The theorem proves they must have 3^u > 2^k. The Exit Lemma is exact on all three. Passes: nothing kills a real cycle. | The anchors play the role of "real cycles": every congruence at ℓ ≥ 5 passes them, as it should. | n/a |
| **B₃** | Bounded in R₀⁺ (PROVED), non-terminating. It correctly separates boundedness (rung 1) from termination (rung 3). | n/a | n/a |
| **Plain halving** | t + 5 halves forever without reaching 0, bounded. **R₀⁺ can't prove even the wire stops**, so termination is not a rung-1 property for any machine. Passes as a calibration. | n/a | n/a |
| **Base 4** | n/a | The W4 tools are 3-specific (the pin a₁ = 1 + v₃(n), orders of 3). In base 4, v₄(2ⁿ − 1) = 0 and there is no free zone. Nothing transfers. Not run as a separate base-4 weight ladder. | **No extinction** (PROVED). Passes. |
| **Base 5** | n/a | Weight ladder **not run** in base 5. | Extinction near log₅2 ≈ 0.43 (MEASURED). The tool sees the base. |
| **76/5, 251/13** | Not elements of R₀ (P0.1b): rung 1 sits above them. Cycles of period 5 and 8 in ℚ₍₆₎⁺ re-verified. | Analogue: congruences prime to 6 can't separate a real solution from its lifts (E2.4). Only the own-place valuations can. | n/a |

---

## Verdict and Audit 269 placement

### 1. The R₀⁺ barrier and the ladder

R₀⁺ satisfies every ring, order, discreteness and congruence axiom, together with "no non-constant cycles" and "B₃ bounded". Yet 3x+1 has infinitely many runaways in it, generated exactly by the negative cycles. All of those have 3^u > 2^k, and the proof is one line from the closure identity. The missing axiom is the cold-feed weld **v₂(z) ≤ log₂ z**. Adding it kills every eventually-periodic runaway (Exit Lemma) and leaves the aperiodic ones. So the axiom ladder lines up with Audit 269's closure axis exactly:

- discreteness kills closed ghosts at the real place;
- the cold-feed weld kills closed runaways at the 2-adic place;
- the empty cell is what's left.

### 2. Weight-ladder scorecard

| w | Status | How |
|---|---|---|
| 1 | n = 0 only. **PROVED** | odd weights die mod 2 for n ≥ 1 |
| 2 | n = 2 only. **PROVED** (three proofs) | v₂(1+3ᵃ) ≤ 2; or a = 1 + v₃(n) plus size; or the parity law |
| 3, 5, 7, … | none for n ≥ 1. **PROVED** | parity |
| **4** | **n = 8 only. COMPUTER-ASSISTED** (two finite tables) | case split on v₃(n); 7/73 clash; 133 lemma; 757 step; K = 13 and K = 37 slices die by 193 → 257 |
| 6 | **open.** None for n ≤ 5000 (COMPUTER-ASSISTED in range) | the 133 lemma and the 7/73 clash leave survivors; slices have two free powers; the cascade can't start |
| ≥ 8 | open | — |

**The exact stall:** the first slice with two free exponents on one side (E2.6).

### 3. Extinction curve

K*(n)/n → about 0.63 (MEASURED, slope 0.635 without the record). Base 5 sits near 0.43, and base 4 never goes extinct. The margin n − K* ≈ 0.37n is what real size has to supply.

### 4. Placement table

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Structure law T^k(c+h) = T^k(c) + (3^u/2^k)h; R₀⁺ Barrier Theorem | PROVED | **meta no-go**: a model of Digits (every congruence) + Size (order, discreteness) where boundedness fails | builds closed (periodic-word) runaways | No. It proves closed-side axioms can't reach boundedness. |
| Every negative cycle has 3^u > 2^k | PROVED | closure-assisted (like 268): sign + closure identity | closed | No |
| Periodic-Word Exit Lemma; cold-feed weld | PROVED | **A + B weld** (2-adic valuation vs bit length) | kills exactly the closed runaways | It **marks the boundary** of the empty cell: what survives the weld is aperiodic. |
| 3^T tail lemma (−1 impossible, −5 gives a second climb) | PROVED + checked | A | closed | No |
| Parity law w + 2o ≡ 0 (mod 8); pin a₁ = 1 + v₃(n), s ≡ 1 (mod 3) | PROVED | A (free zone) | all-n, but only reads the free zone | No |
| w = 2 | PROVED | D (fixed description) + own-place size | closed (v₂(1+3ᵃ) periodic in a) | No |
| **Theorem W4** | COMPUTER-ASSISTED | **D, extended by bounded description**: all-n and pointwise, but the object is four integers | closed in Audit 269's sense: a finite certificate covers every n | **No.** It is new for the archive, though: the first fixed-term-count kill on #406 beyond the trivial w = 2 with **no imported height bound**. Audit 269 Task 2 §2 named heights (an imported size bound) as the tool that beats a fixed term count; at four terms, congruences plus own-place valuations were enough. |
| Cascade certificate-size lemma | PROVED | D, with size in disguise (prime ≥ min(2^(n0−1), 3^(c0))) | closed | No |
| w = 6 stall map | MEASURED / COMPUTER-ASSISTED counts | D | — | No |
| Extinction curve K*(n) | MEASURED (exact per n) | C (coin model) + D (per n) | — | No |

### 5. Standing benchmarks

| Benchmark | Value | After this build |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 unconditional count | ≤ 2N^(log₃2) | unchanged |
| **#406 weight floor (new)** | any n > 8 with 2ⁿ ∈ 𝒞₃ has weight ≥ 6 | **new, COMPUTER-ASSISTED** |
| Wall break | — | **No** |

---

## Corrections recorded

1. Cascade step 2: v₂(c − 5) = **6**, not 5. The conclusion is unaffected.
2. 2ⁿ − 13 = 3ᶜ also has (4, 1).
3. 65537 is not needed; 257 = 2⁸ + 1 closes both slices.
4. 3^T ≡ −1 (mod 2^∞) is impossible (mod 8). −5 is possible and gives a second climb, which is a slice question, not #406 itself.
5. Congruence-Obstruction Lemma: true for primes ≥ 5 only. False with the 2-place, and W4 has a finite certificate.
6. "c_{d+1} barely reaches 2^(n−d−1)" holds on 36.9% of n. The other 63.1% die by size alone.
7. P0.2: f(0) = 1 is automatic given f ≠ 0; the operative hypothesis is f ≠ 0.
8. B₃ on R₀⁺ is bounded but **not** terminating. "B₃ is cracked" needs well-ordering (rung 3).

## On the bench

1. **w = 6 with a two-free-power cascade.** Is there an engine that pins v₂(3^(b0)(3^(j₁)−1) + 3^(c0)(3^(j₂)−1)) using a second congruence layer, for example forcing j₁ ≡ j₂ modulo a large 2-power first, which makes the sum factor? If that works, the ladder climbs one more rung.
2. **The weight floor as a function.** Does the case-split method give "weight ≥ W(n)" for some slowly growing W? Any unbounded W would be a genuinely new pointwise #406 statement, though still short of the cell.
3. **The cold-feed weld on B₃,₂.** Audit 269's one untested move was a size-aware potential with a delayed cap. The Exit Lemma is the exact closed-side version of a delayed cap. Running it on B₃,₂'s periodic worst words is the natural next test.
