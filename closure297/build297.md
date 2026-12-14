# Build 297: Three cracks welded shut. The lone equation dies to a 4-prime relay, weight 12 closes all the way down, and co-weight reaches s = 5

## Bottom line

1. **533·2ⁿ − 7099·3ᵐ = −6865 has no solution past its anchor (18, 9). This is PROVED: a hand-checkable 4-prime certificate, found by computer.** Your anchor subtraction was exactly the right move. It turns the equation into two rigid valuation pins: v₃(u) = 8 and v₂(v) = 16. A relay of four primes (17 → 241 → 39367 → 196831) then forces v₃(u) ≥ 9. **So A_Q(W₃(2ⁿ)) ≥ 9 for every n ≥ 26, unconditionally.** The CONDITIONAL tag from Build 290 is gone.

2. **#406 weight 12 is closed (COMPUTER-ASSISTED).** All 7 open leaves from Build 290 are dead, and the merged tree passes a complete coverage walk with zero uncovered branches. Because the base-3 digit sum of 2ⁿ is always even, **every counterexample 2ⁿ ∈ 𝒞₃ with n > 8 now has wt₃(2ⁿ) ≥ 14.** Two new tools made it work, and they are the real story of this build:
   - **Folding the infinite tail onto a clock.** The empty leaf has no single "deepest" level. I showed that its certificate depends only on j mod 144, so 144 runs cover every depth at once.
   - **A coset lens that ignores how messy the 2-clock is.** This finally kills the anchor shadows: the ghosts of 2¹⁸ and 2²⁴ that had been haunting the shallow leaves since Build 287.

3. **Base-5 {0,1} weight 8 is closed (COMPUTER-ASSISTED).** Both last leaves, (1,) and (1,3), die to the 5-adic lens ladder you asked for. The controls: 12 of 12 planted solutions survive, the cold-cache reruns agree, and brute force to n = 5000 finds only n = 0.

4. **Co-weight s = 5 is closed. s = 6 is OPEN: it ran out of budget (COMPUTER-ASSISTED + OPEN).** So **wt₃(2ⁿ) ≤ D − 6 for every counterexample n > 8** (it was D − 5). The s = 6 run went 58 minutes without finishing and wrote no verdict. I'm not claiming D − 7.

**Standing benchmarks after 297:**

| Benchmark | Before | After 297 |
|---|---|---|
| A_Q(W₃(2ⁿ)) | ≥ 9 for 26 ≤ n ≤ 600, CONDITIONAL beyond | ≥ 9 for all n ≥ 26 (PROVED certificate + COMPUTER-ASSISTED order sweep) |
| #406 weight floor | ≥ 12 | ≥ 14 |
| co-weight ceiling | D − 5 | D − 6 |
| base-5 weight 8 | 2 open leaves | closed |

---

## P0. Premise checks (`raw/P0.txt`)

- **P0.1 (PROVED, exact):**
  - 533 = 13·41 and 7099 = 31·229, both prime to 6.
  - 533·2¹⁸ − 7099·3⁹ = −6865.
  - A direct search over n < 400 and m < 260 finds only (18, 9).
  - The two pins hold, and both valuation laws were asserted on every exponent below 400:
    - **3-adic pin.** v₃(2ᵘ − 1) = 9. That forces u even and v₃(u) = 8, so 13122 | u and 3⁹ ∤ u.
    - **2-adic pin.** v₂(3ᵛ − 1) = 18. That forces v even and v₂(v) = 16, so 65536 | v and 2¹⁷ ∤ v.
- **P0.2:** The weight-12 state loads cleanly: 115 rows from 287 and 26 from 290, for 141 distinct dead nodes. The exact 7 open nodes are (18, ()), (2, (1,)), (2, (2,)), (2, (1,2)), (3, (3,)), (4, (4,)) and (5, (5,)).
- **P0.3:** The 5-adic lens ladder has **57 primes**. They are the primes ℓ ≤ 10¹² whose 2-clock is 2ᵃ5ᵇ. Each has both clocks recomputed; for example 641 (2-clock 64), 62501 (5-clock 15625, depth 6) and 2031251 (depth 7).

---

## E1. The lone equation, killed by a relay (`raw/E1_cascade.txt`)

**How the relay works.** Subtract the anchor and you get 533·2¹⁸(2ᵘ − 1) = 7099·3⁹(3ᵛ − 1). Any prime ℓ outside {13, 41, 31, 229} must divide both sides or neither. "ℓ divides 3ᵛ − 1" means ℓ's 3-clock divides v. "ℓ divides 2ᵘ − 1" means ℓ's 2-clock divides u. So every prime is a little transfer valve. Knowledge about v flows into u, and back.

The pins say u is divisible by exactly 3⁸ (times something prime to 3), and v by exactly 2¹⁶. I swept every prime below 2·10⁶ (148,927 primes, 1 second) and let knowledge slosh back and forth until something overflowed. The pruned certificate needs only 4 valves:

| Step | Prime ℓ | Known clock | Forces |
|---|---|---|---|
| 1 | 17 | 3-clock 16 divides v | 2-clock 8 divides u |
| 2 | 241 | 2-clock 24 divides u | 3-clock 120 divides v, so 3 | v |
| 3 | 39367 | 2-clock 2187 = 3⁷ divides u | 3-clock 39366 = 2·3⁹ divides v, so 3⁹ | v |
| 4 | 196831 | 3-clock 196830 = 2·3⁹·5 divides v (2 and 5 from step 2, 3⁹ from step 3) | 2-clock 98415 = 3⁹·5 divides u |

Step 4 puts **3⁹ | u**, against the pin v₃(u) = 8. **Contradiction.**

Every input is accounted for:
- Step 1 uses 16 | v, from the 2-adic pin.
- Step 2 uses 8 | u (step 1) and 3 | u (the 3-adic pin).
- Step 3 uses 3⁷ | u (the pin gives 3⁸).
- Step 4 uses 2·5 | v (step 2) and 3⁹ | v (step 3).

Each clock is one modular exponentiation you can check by hand, and the script recomputed all of them from scratch. The unpruned sweep used 160 transfers; the 4-line table is the whole certificate.

**Status: PROVED** (an exact finite certificate; the computer found it and every step re-checks). Combined with Build 290's 617,001 closed triples, **A_Q(W₃(2ⁿ)) ≥ 9 holds for all n ≥ 26.** Bucket D, a fixed-size description.

---

## E2. Weight 12 closes (`raw/w12_297_*`, `raw/tail297*`, `raw/kill297_s2k.*`, `raw/verify297.txt`)

### E2a. The easy shallow subtrees

Refining (1,), (1,2), (3,), (4,) and (5,) to level 6 and hitting them with the small-base fibers, from L = 36 → 108 up through L = 54 → 1458, killed them outright:

| Subtree | Dead rows | Time |
|---|---|---|
| (1,) | 16 | 36 s |
| (1,2) | 15 | 102 s |
| (3,) | 8 | 440 s |
| (4,) + (5,) | 6 | 738 s |

All COMPUTER-ASSISTED.

### E2b. The empty leaf: folding infinity onto a clock of 144

This was the wall from 287 and 290. "No small exponent up to level k" is a whole infinite family. Refining it just peels off one level at a time, forever. My run took it to level 20 and **the same single survivor showed up at every level.** That's the signature of something structural, not bad luck.

**The fold.** Any solution with smallest positive exponent j lives in the leaf (j, [j]): K = 1 + 3ʲ, with 10 free exponents above j. The lens I used has:
- base L = 48 with the 9 primes 5, 7, 13, 17, 73, 97, 193, 577 and 769;
- the 2⁶ place;
- extras 37 and 19, lifting to 144.

That lens sees j in exactly three ways:
- 3ʲ mod each prime, which depends only on j mod (its 3-clock), and those all divide 144;
- 3ʲ mod 64, which has period 16, also dividing 144;
- the forced n-class. Leaf (j,[j]) forces n to be divisible by exactly 3^(j−1). Every lens prime's 2-clock carries at most 3², so for j ≥ 4 the lens just reads "n ≡ 0 mod 9", the same for every j.

**So the whole certificate for (j, [j]) depends only on j mod 144.** One run per residue covers all j at once. I checked that numerically as well: identical survivor statistics at j, j + 144 and j + 288 for five residues (V4).

**Stage 1.** 130 of the 144 residues die outright. The other 14 (3–7, 9–11, 57–59 and 99–101) each keep exactly one survivor.

**Who is the ghost?** I decoded it. The exponent multiset is {3, 4, 4, 5, 6, 6, 7, 7, 9, 10, 11} with n ≡ 18 mod 128. That's **2¹⁸ = 1 + 3³ + 2·3⁴ + 3⁵ + 2·3⁶ + 2·3⁷ + 3⁹ + 3¹⁰ + 3¹¹**: Build 287's n = 18 anchor, with its 2-digits split into repeated exponents and slid up the 144-clock. It's a genuine relaxed identity, which is why no finite pile of 3-smooth lens primes can see through it. It needs 2ⁿ ≡ 2¹⁸ at every lens prime, and 18 ≡ 0 mod 9 keeps it consistent with the tail's "n ≡ 0 mod 3^(j−1)" as long as no lens prime's 2-clock carries 3³.

**The killer: prime 6481.** Its 3-clock is 24, which divides 48, so it reads the base residues exactly with no lift freedom to hide behind. Its 2-clock is 810 = 2·3⁴·5. On the tail, n ≡ 0 mod 81, so 2ⁿ mod 6481 can only take a handful of values, and the ghost needs 2¹⁸, with 18 ≢ 0 mod 81. Every one of the 14 residues dies, checked at two representatives each (28 of 28).

Build 285's machinery would never have offered 6481, because its 2-clock has a factor 5 the class bookkeeping can't track. The fix: you don't need to track it. Leave n mod 5 free and the allowed values of 2ⁿ form a small coset.

**Two dead ends, recorded honestly.** Lifting the 14 residues with extras 163 and 3889 at Lx = 1296 (`tail297c`) did nothing. With 27 lift choices per exponent the sum can hit any target mod those primes, so the n-clash was drowned out. The lesson: a ghost-killing prime has to have a short 3-clock, so the exponent slack can't absorb the clash.

**Status: COMPUTER-ASSISTED.** The empty tail is closed for every j ≥ 21, and levels 19–20 died directly.

### E2c. The (2,) subtree: the coset lens

(2,) was the last subtree standing. The old driver chewed on it for 50 minutes, down to (19, [2, 6, 15]), with 5 survivors that wouldn't die under any plan. Same disease: those are shadows of the **2²⁴ anchor**. 2²⁴ has base-3 digits 1010001010211101, with 1s at trits 0, 2, 6, 8 and 2s and 1s at 10–15. Their n-clock agrees with the leaf's forced clock up to 3⁷, deeper than any lens prime's 2-clock can see.

**The coset lens, the new engine of this build (`scripts/kill297.py`).** Take every prime factor G of 3¹⁴⁴ − 1 that the lens isn't already using: 41, 757, 6481, 530713, 1418632417, 282429005041 and 56227703611393. Their 3-clocks all divide 144, so after the exact 48 → 144 lift every 3^(e_i) mod G is known. On a leaf at level k, n is known mod 2^A·3ᵏ. So 2ⁿ mod G is pinned to the coset 2^(n₀)·⟨2^M⟩, where M = gcd(2^A·3ᵏ, 2-clock of G).

Here's the trick that makes messy 2-clocks harmless. The nonzero residues mod G form one single cycle, so a subgroup is pinned down entirely by its size. That makes "T is in the coset" equivalent to one power check: (T·2^(−n₀))^(2-clock/M) ≡ 1 mod G. One modular exponentiation per lift, with no discrete logs and no smoothness requirement.

The star is **G = 282429005041**. Its 3-clock is only 72, but its 2-clock is 2·3¹²·33215. That reads n's 3-adic clock to 12 trits, far past the 3⁷ that the 2²⁴ shadow fakes.

**Result: the entire (2,) subtree dies in 91 seconds, with 9 certificates.**
- (19, [2, 6, 15]), the old driver's nemesis, died in 1 s: 5 base survivors, 8 lifts, all killed by 282429005041.
- The workhorses were 757 (3-clock 9, 2-clock 756 = 4·3³·7), 530713 (3-clock 36, 2-clock carries 3⁶) and 282429005041.

### E2d. Verification (`scripts/verify297.py`, `raw/verify297.txt`)

| Check | Result |
|---|---|
| **V1 coverage** | Walked the full refinement tree from the root, over certificates from 287, 290 and 297, the folded tail, and the coset-lens rows. 198 certificates used: 115 from 287, 26 from 290, 57 from 297. **0 uncovered branches. COMPLETE.** |
| **V2 cold reruns** | 3 random 297 fiber certificates rerun in a fresh process: all still dead. Every coset-lens certificate rerun cold: 9 of 9 dead. |
| **V3 planted c·2ⁿ, old lens** | 2 of 2 survive, as they must. |
| **V3 planted c·2ⁿ, coset lens** | Plants at levels 6, 8 and 10 of the (2,) branch: 3 of 3 survive. The coset primes kill dozens of fake lifts but never the planted one. |
| **V4 period** | The 144-fold is consistent: 5 residues give identical statistics at three representatives each. |

The 2-adic step assumes n ≥ 7. Small n is covered by the shadow census: no 2ⁿ with n ≤ 300 has base-3 digits in {0,1} and weight 12.

**Status: COMPUTER-ASSISTED. #406 weight 12 is closed, so wt₃(2ⁿ) ≥ 14 for every counterexample n > 8.**

---

## E2'. Base-5 weight 8 (`raw/E2c_base5_w8.*`)

Leaves (1,) and (1,3) at level 10 both die. Each uses base L = 25 (4 primes, 2²⁷) plus the 5-adic lenses [160001, 4001, 41] at Lx = 5000. Each had 1 base survivor and 0 lifts.

**Controls:**
- 12 of 12 planted solutions survive;
- 2 of 2 cold-cache reruns agree;
- brute force over n ≤ 5000 finds only n = 0.

**COMPUTER-ASSISTED: base-5 {0,1} weight 8 is closed.** This lethal control behaves exactly as a true base should: it dies cleanly.

---

## E3. Co-weight (`raw/E3_coweight_s*_k10.txt`)

The equation is 2^(n+1) + 1 + 2·Σᵢ₌₁ˢ 3^(zᵢ) = 3ᴰ. I used a base of 144, a stage-1 lift to 11664 (lens 17497, 139969, 487, 1459, 163), and stage-2 lifts with 52489, 209953 and 472393.

| s | Patterns | Base survivors | After stage 1 | After all stages | Time | Verdict |
|---|---|---|---|---|---|---|
| 4 | 386 | 46 | 1 | 0 | 11 s | CLOSED (re-confirms 290) |
| 5 | 638 | 343 | 2 | 0 | 138 s | **CLOSED** |
| 6 | — | — | — | — | > 3500 s | **OPEN (budget)** |

**So wt₃(2ⁿ) ≤ D − 6 for every counterexample n > 8 (COMPUTER-ASSISTED).**

**Next step for s = 6.** Port the coset lens over. The co-weight equation has the same structure, and the coset primes of 3¹⁴⁴ − 1 apply as-is, with the target −(2·2ⁿ + K_E) in place of 2ⁿ − K.

---

## Lethal controls

| Control | What it should do | Result |
|---|---|---|
| Base 5, {0,1}, weight 8 | die cleanly (the true answer is n = 0 only) | dies; brute force agrees to n = 5000 |
| Base 4 | survive trivially (4ʲ = 100…0₄, order 1) | unchanged from 290: passes |
| Planted c·2ⁿ, fiber lens | survive | 2 of 2 survive |
| Planted c·2ⁿ, coset lens | survive | 3 of 3 survive |
| Planted 5-adic | survive | 12 of 12 survive |
| Anchor stepping | the genuine anchors must be what refuses to die | yes: the only persistent survivors were the 2¹⁸ and 2²⁴ shadows, decoded explicitly |
| Cold cache | reruns agree | 3 of 3 fiber, 9 of 9 coset, 2 of 2 base-5 |

---

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| 533·2ⁿ − 7099·3ᵐ = −6865 has only (18, 9) | PROVED (4-prime certificate) | D | finite description | No |
| A_Q(W₃(2ⁿ)) ≥ 9 for all n ≥ 26 | COMPUTER-ASSISTED (290 sweep + this certificate) | D | finite description | No |
| #406 weight 12 closed ⇒ wt₃ ≥ 14 | COMPUTER-ASSISTED | D | finite window (with tail fold) | No |
| Empty-tail fold onto j mod 144 | PROVED (lens reads j only mod 144) + COMPUTER-ASSISTED (144 runs) | D | periodic | No |
| Coset lens (subgroup-power test) | PROVED (the mechanics) | method | — | — |
| Base-5 weight 8 closed | COMPUTER-ASSISTED | D | finite window | No |
| Co-weight s = 5 ⇒ wt₃ ≤ D − 6 | COMPUTER-ASSISTED | D | finite window | No |
| Co-weight s = 6 | OPEN (budget) | D | — | No |
| Unbounded-weight 2ⁿ ∈ 𝒞₃ | OPEN | — | aperiodic | **Still the empty cell** |

**No wall break.** Every closed item has a fixed-size description.

The tail fold is the most interesting new shape here. An infinite family of leaves collapsed onto a finite clock, because the lens can only "see" the depth j through periodic channels. That's a small taste of the kind of argument the empty cell would need, except there the depth enters non-periodically.

---

## Files

**`scripts/`:**
- `cascade297.py`: the E1 relay.
- `w12_297.py`: the weight-12 fiber driver.
- `tail297.py`: the 144-fold, stage 1.
- `tail297d.py`: the 6481 ghost killer.
- `tail297b.py`, `tail297c.py`: the abandoned lifts.
- `gk297.py`: the single-prime coset test.
- `kill297.py`: the coset lens driver.
- `base5_297.py`, `co297.py`, `verify297.py`.

**`raw/`:**
- `P0.txt`, `E1_cascade.txt`
- `w12_297_{s1,s12,s2,s3,s45,empty}.{json,txt}`
- `tail297_all.*`, `tail297d_all.*`, `kill297_s2k.*`
- `verify297.txt`, `E2c_base5_w8.*`, `E3_coweight_s{4,5}_k10.txt`
- the `log_*.txt` files
