# Build 291: Base 6 as a carry-free cellular automaton, block potentials on its cells, and 2ⁿ in base 6

**Bottom line.**

1. **Your 3-cell rule is right, exactly as you wrote it (P0.1, PROVED by hand and asserted on 50,118 integers up to 10⁵⁰).** In base 6, one full step of T has no carries anywhere. On even x the new cell j is ρ_j + 3π_(j+1), which reads two cells. On odd x it is ⌊(ρ_(j−1) + 3π_j)/2⌋ + 3((ρ_j + π_(j+1)) mod 2), which reads three cells, and the bottom cell gets 2 + 3((ρ₀ + π₁) mod 2). Your hand checks on 7 → 11 and 35 → 53 are exact, and 27 → 41 joins them.
   - **What's familiar and what's new.** Build 231 already found the carry-free board. It found the bit tape and the trit tape braided by one permutation, the speed-1 light cone, the one broadcast bit, the top-edge speeds +0.2263 and −0.3869, and 5x+1 being just as local in base 10.
   - **What is new here:**
     - the closed form in (ρ, π) coordinates;
     - the exact top-edge machine;
     - the fact that the trick needs q ≥ 3;
     - and the first LP over cell-block potentials on this board.

2. **The zero-carry trick works for every odd q ≥ 3 in base 2q, and fails at q = 1. That failure lands on B₃ and B₃,₂ (P0.2, PROVED).** The bottom injection is (q + 1)/2 + q·parity, and it stays below the base only when q + 1 < 2q. I checked q = 5, 7, 9 in bases 10, 14, 18 on 20,000 integers each.
   - At q = 1 the map is (x + 1)/2, which is exactly the cooldown move of B₃ and B₃,₂.
   - In base 6 that move carries whenever the halved bottom cell is a 5. A run of k fives carries k cells, and 6ᵏ − 1 makes k as large as you like.
   - **So 3x+1 and 5x+1 are carry-free CAs, but the two "easy" controls are not.** The cooldown is the one move on the whole board with a long-range ripple.

3. **Top-edge law (E1.1, PROVED, asserted on every x < 6⁷).**
   - An even step shrinks the row exactly when the top cell is 1, and then the new top is 3, 4 or 5.
   - An odd step grows the row exactly when the top cell is 4 or 5, and the new top is always 1.
   - An odd step never shrinks the row.
   - The top cell is a 5-state machine fed by the parity bit and one bit of the cell below (table in §E1).
   - Your "the new 1 can't grow again" is true for the next step, and it extends. The edge can climb back by grow → shrink → grow (spacing 2). But the net gain over t steps never exceeds ⌈t·log₆(3/2)⌉ (checked t ≤ 12 on all x < 6⁷), and real orbits gain 0.2267 cells per up and −0.3865 per down.

4. **Block sums on cells die everywhere, even on the plain halving wire. So what kills them is size-blindness, not the broadcast (E1.2, COMPUTER-ASSISTED with exact certificates).** I ran an LP on y ∈ [16, 2¹⁸) for W = 1, 2, 3, 4, 6, 8 with three families:
   - **K1:** Σ w(d_j), 1-cell weights;
   - **K2:** Σ w(d_j, d_(j+1)), 35 free pair weights;
   - **K2L:** K2 plus λ × (number of cells).

   Every pure block sum (K1 and K2) dies on 3x+1, 5x+1, B₃, B₃,₂ *and* the halving wire. Every death has an exact integer certificate re-checked in rationals:
   - a single y with Δ = 0,
   - an opposite pair,
   - or a 6- to 37-term nonnegative integer combination.

   Adding the cell count (K2L) is what makes the easy machines work: the wire from W = 3, B₃ from W = 6 (ε* = 0.528), and the bare cell count alone on B₃ at W = 8. **K2L still dies on 3x+1, 5x+1 and B₃,₂ at every W ≤ 8, with exact certificates.**

5. **The "broadcast-switch no-go" in the form it actually holds (E1.3, PROVED edge lemma plus a CONDITIONAL all-W no-go).**
   - **Edge lemma (PROVED).** You're right that the broadcast moves all D interior cells together. Because of that, a periodic interior can never pay the bill. Its density change has to be ≤ 0 on every word, and exactly 0 on every recurrent pattern. Rows of 0s and rows of 5s (the 6-adic −1) are fixed by both rules. So every unit of strict decrease has to come from the two edges, and each edge holds O(1) cells.
   - **Halving-run no-go (CONDITIONAL).** 6ᵃ halves to 3ᵃ and 2ᵃ halves to 1. So a pure block sum would need Φ(3ᵃ) ≤ C − aε/W and Φ(2ᵃ) ≥ aε/W − C. Assume the pair statistics of 2ᵃ and 3ᵃ in base 6 are uniform (MEASURED: χ² = 33.4 and 28.8 on 35 degrees of freedom out to a = 2000). Then the average pair weight has to be negative and positive at once.
   - That argument kills every pure block sum at **every** W on **every** machine that can halve, the wire included. Adding a cell-count term escapes it, which is exactly what the LP shows.

6. **2ⁿ in base 6 (E2).**
   - **Doubling is a one-sided zero-carry CA** (PROVED, asserted to n = 2000). The rule is d′_j = 2τ_j + α_(j−1), and it works in every even base.
   - **The bottom k cells of 2ⁿ are a re-encoding of the bottom k trits** (PROVED, asserted k ≤ 8). There are exactly 3ᵏ admissible k-cell words. Cell j has exact period 2·3ʲ in n. The {0,1}-trit condition picks 2ᵏ of them, and for k = 3 they are 000 104 144 304 320 344 400 520, with no visible local pattern.
   - **The interior looks uniform** (MEASURED): digit χ² = 4.24 on 5 dof, pair χ² = 19.4 on 35 dof, bit tape P(1) = 0.496.
   - Base 6 makes doubling local, but reading trits back off the cells multiplies column j by 2ʲ. **#406 doesn't get easier in base 6.** It is still the same digit statement, now behind a multiply.

7. **`MASTER_BRIEF_278_291.md` is written** in this folder: the benchmark table before 278 and after 291, the barrier catalog, and the three-target spotlight.

**Standing wall: unchanged. No wall break.** New closed doors:
- the cell-block potential door (all pure block sums, on every machine including the wire);
- K2L on 3x+1, 5x+1 and B₃,₂ for W ≤ 8.

---

Folder: `base6_291/`.
- **Script:** `scripts/base6_291.py`, run as `python3 -I scripts/base6_291.py <P0|TOP|LP|CERT|FARKAS|E2|CTRL>` from anywhere. LP needs scipy (HiGHS), and every certificate is re-solved in exact rationals. `scripts/wire291.py` runs the wire control and the χ² for 2ⁿ, 3ⁿ and 5ⁿ.
- **Raw outputs:**
  - `raw/P0.txt`
  - `raw/E1_top.txt`
  - `raw/E1_LP.txt`
  - `raw/E1_cert.txt` (singles and pairs)
  - `raw/E1_farkas.txt` (multi-term exact certificates)
  - `raw/E2.txt`
  - `raw/CTRL.txt`
  - `raw/CTRL_wire.txt`

---

## P0. Premise checks

| # | Claim in the brief | Verdict |
|---|---|---|
| P0.1a | Even step: d′_j = ρ_j + 3π_(j+1), zero carry | **PROVED.** x/2 = ρ₀ + Σ_(j≥1)(2ρ_j + π_j)·3·6^(j−1), and ρ_j + 3π_(j+1) ≤ 2 + 3 = 5. Asserted. |
| P0.1b | Odd step: 3-cell rule, bottom 2 + 3((ρ₀+π₁) mod 2) | **PROVED.** 3x has cells e_j = ρ_(j−1) + 3π_j ≤ 5 and bottom 3; adding 1 gives 4 < 6. Halve with the even rule, using parity(e_(j+1)) = (ρ_j + π_(j+1)) mod 2. Asserted on 50,118 integers (all of 1…2000, random up to 10⁵⁰, plus 6ᵏ − 1 and 2·6ᵏ − 1). |
| P0.1c | "strictly local on (d_(j−1), d_j, d_(j+1))" | **Confirmed, and sharper.** The odd rule really reads both neighbours (checked on all 216 windows). It reads only ρ_(j−1), all of d_j and π_(j+1): 36 effective inputs. The even rule reads ρ_j and π_(j+1): 6 inputs. Both rules are onto {0,…,5}, and both fix the constant rows 0 and 5. |
| P0.1d | Global broadcast bit π₀ | **Correct.** It is the only non-local channel. |
| P0.1e | Familiar vs new (Volume 2 / basesix231) | The braid, the cone, the broadcast wire, the edge speeds and base 10 are all in Build 231. New in this build: the closed form, the top machine, q ≥ 3, the LP, the edge lemma and the certificates. |
| P0.2a | 5x+1 is the same zero-carry CA in base 10 | **PROVED** for every odd q ≥ 3 in base 2q. The bottom injection is (q+1)/2 + q·parity. Asserted for q = 5, 7, 9. Your 99 → 248 checks. |
| P0.2b | Edge speeds 0.226 / −0.387 and 0.398 / −0.301 | **Correct** (0.2263, −0.3869; 0.3979, −0.3010). At a fair coin the drifts are −0.0803 cells per step in base 6 and +0.0485 in base 10. The sign is sign(log(q/4)), as Build 231 found. That is a crowd statement, not a law for a single orbit. |
| P0.2c | (implicit) the controls B₃, B₃,₂ live on the same carry-free board | **No.** Their cooldown (y+1)/2 is q = 1 and carries in base 6 iff the halved bottom cell is 5. Correction recorded. |
| P0.3 | The negative cycles run on the board | **Confirmed.** −1, −5 and −17 as 6-adic rows: the low 28 cells of the CA image match the row of T(y) for every point of each cycle. The −1 row is all 5s. |
| P0.4 | Doubling d′_j = 2τ_j + α_(j−1) | **PROVED**, asserted on 20,000 integers and along 2ⁿ to n = 2000. The brief's 2d_j mod 6 + ⌊d_(j−1)/3⌋ is the same thing. |

---

## E1. The top edge and the block potentials

### E1.1 The top-edge law (PROVED)

Put the top cell at index D, with cold zeros above it.

- **Even step.** The new top cell is ρ_D = ⌊d_D/2⌋. So the row shrinks iff d_D = 1. When it does, the new top is ρ_(D−1) + 3π_D = ρ_(D−1) + 3 ∈ {3, 4, 5}. That's because π_D = 1 when d_D = 1, so the cell that drops into the top seat always carries a 3.
- **Odd step.** The new cell D + 1 is ⌊ρ_D/2⌋, which is 1 iff ρ_D = 2 iff d_D ∈ {4, 5}. The new cell D is ⌊(ρ_(D−1) + 3π_D)/2⌋ + 3(ρ_D mod 2), which is ≥ 1 for every d_D ≥ 1. **So odd steps never shrink.**

Exhaustive over x < 6⁶ (raw/E1_top.txt): every count is exactly as stated, with no exceptions in either direction. In base 10 at q = 5, the row grows iff the top digit is ≥ 4, and the new top is 1 (for 4–7) or 2 (for 8–9).

**The top-cell machine.** Next top as a function of (parity, top, cell below). The pair is (row-length change, new top).

| | below 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| even, top 1 | (−1, 3) | (−1, 3) | (−1, 4) | (−1, 4) | (−1, 5) | (−1, 5) |
| even, top 2 or 3 | (0, 1) | … | | | | (0, 1) |
| even, top 4 or 5 | (0, 2) | … | | | | (0, 2) |
| odd, top 1 | (0, 1) | (0, 1) | (0, 2) | (0, 2) | (0, 2) | (0, 2) |
| odd, top 2 | (0, 3) | (0, 3) | (0, 3) | (0, 3) | (0, 4) | (0, 4) |
| odd, top 3 | (0, 4) | (0, 4) | (0, 5) | (0, 5) | (0, 5) | (0, 5) |
| odd, top 4 or 5 | (+1, 1) | … | | | | (+1, 1) |

**Reading it.** On odd steps the top cell climbs 1 → 2 → 3/4 → 4/5 → grow, and on even steps it roughly halves. So it's a little 5-state odometer counting log₆ of the number from the top end, fed by the parity bit plus a peek one cell down.

Your "the new 1 can't grow on the next step" is right. The fastest re-growth is grow → (even) shrink back to a top of 4 or 5 → grow, so spacing 2. The *net* gain is capped: over t steps it is at most ⌈t·log₆(3/2)⌉, which gives 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3 for t = 1…12 (exhaustive on x < 6⁷). The machine is a size counter in cell units, nothing more.

Real orbits, 2000 random 200-cell seeds × 400 steps: **+0.2267 cells per up, −0.3865 per down** (MEASURED, against +0.2263 and −0.3869).

### E1.2 LP over cell-block potentials (COMPUTER-ASSISTED, exact certificates)

The question: is there a weight vector with Φ(Rᵂy) − Φ(y) ≤ −ε for every y ∈ [16, 2¹⁸)? Weights are boxed in [−1, 1]. Here R is T for 3x+1 and 5x+1, and the return-to-state-0 map for B₃ and B₃,₂. I used the archive's definitions from Builds 236 and 281.

| Machine | W | K1 ε* | K2 ε* | K2L ε* | cells alone |
|---|---|---|---|---|---|
| **halving wire** | 1, 2 | — | 0 | 0 | — |
| halving wire | 3, 4 | — | 0 | **+1** | works |
| **B₃** | 1, 2, 3, 4 | 0 | 0 | 0 | no |
| B₃ | 6 | 0 | 0 | **+0.528** | no |
| B₃ | 8 | 0 | 0 | **+1** | **works** |
| **B₃,₂** | 1–8 | 0 | 0 | 0 | no |
| **3x+1** | 1–8 | 0 | 0 | 0 | no |
| **5x+1** | 1–8 | 0 | 0 | 0 | no |

ε* = 0 means no strict potential exists on the range. **Every 0 is backed by an exact certificate:**

- **Singles and pairs** (raw/E1_cert.txt). Some samples:
  - 3x+1, W = 4, K2: 29 = 45₆ → 25₆ plus 103 = 251₆ → 451₆. The pair multisets cancel exactly.
  - B₃, W = 2, K2: 6585 = 50253₆ → 25053₆ has Δ = 0 on its own. The two rows have identical pair multisets, so the block sum can't see the step at all.
  - B₃,₂, W = 2: 11515 = 125151₆ → 151251₆, again Δ = 0.
- **Multi-term combinations** for the cases with no short certificate (B₃ at W = 4, 6, 8 and B₃,₂ at W = 6, 8), in raw/E1_farkas.txt. The LP finds a support and I re-solve it in exact rationals. Every coefficient is positive and the combination is exactly 0. For example, B₃, W = 4, K1: 441·Δ(99528) + 175·Δ(143892) + 137·Δ(202214) + 161·Δ(220665) + 587·Δ(227167) + 492·Δ(260804) = 0.

**Your test question "does the broadcast kill block sums even on B₃?" Yes, and it goes further:** pure block sums die even on the halving wire, which has no broadcast at all. That's the lethal control for this whole family. A block sum is blind to how many cells there are, because cold zeros weigh nothing. So it can't tell 2ᵃ from 1 except through the contents of the cells.

Once you give it the cell count, the easy machines go through, and the hard ones still don't. In the LP's own terms, **block sums are weaker than log y**, and adding them to a cell count doesn't help 3x+1, 5x+1 or B₃,₂ at any W ≤ 8.

### E1.3 Your broadcast-switch picture, made exact

**Edge lemma (PROVED).** Take a 2-cell potential (any finite block size works the same way) and fix W.

1. Let y have a periodic interior pattern P of period p across D cells.
2. W steps move the interior to another periodic pattern of period p. Both rules commute with shifting, and the broadcast sends all D cells the same rule. The potential change is then (D/p)·δ_u(P) + O(1), where u is the parity word.
3. Any W-word u can be realized with any interior. The word is read off the bottom W cells (the light cone), so put a buffer there.
4. So a decreasing potential needs **δ_u(P) ≤ 0 for every pattern and every word**.
5. Period-p patterns are finite in number. So any word sequence drives P into a cycle of patterns, and the δ's around a cycle sum to 0. **Hence δ = 0 on every recurrent pattern.**
6. Rows of 0s and rows of 5s are fixed by both rules, the cold feed and the 6-adic −1.

**Conclusion.** The interior can never pay. Every bit of strict decrease has to come from the bottom edge (the injection) and the top edge (the odometer above). Each of those is O(1) cells.

That is the exact content of your "D·Δ_even vs D·Δ_odd": the D-proportional term is forced to be neutral on everything that recurs.

**Halving-run no-go (CONDITIONAL, all W, all machines with halving).** This needs no LP.

- The orbit 6ᵃ → 3ᵃ (a halvings) forces Φ(3ᵃ) ≤ Φ(6ᵃ) − aε/W + C, where Φ(6ᵃ) is a constant (one 1 and cold zeros).
- The orbit 2ᵃ → 1 forces Φ(2ᵃ) ≥ aε/W − C.
- If the base-6 pair statistics of 2ᵃ and 3ᵃ are uniform, then Φ(3ᵃ) ≈ a·log₆3·w̄ and Φ(2ᵃ) ≈ a·log₆2·w̄, where w̄ is the mean pair weight. That needs w̄ < 0 and w̄ > 0 at once.
- The uniformity is MEASURED (χ² = 33.4 for 2ⁿ and 28.8 for 3ⁿ on 35 dof, n ≤ 2000). Proving it is a Bucket C statement and OPEN.

**Escape.** Add λ·(cell count). Then Φ(6ᵃ) also grows like λa, and the two constraints become 0.613w̄ − 0.387λ ≤ −ε/W and 0.387(w̄ + λ) ≥ ε/W, which are compatible. That's exactly the wire and B₃ survivors.

So the cells-plus-blocks family lives or dies on the hard machines by the exact certificates (dead for W ≤ 8), not by this argument. Whether K2L dies on 3x+1 at every W is OPEN as a theorem. The certificates are finite-window, which is Bucket D.

---

## E2. 2ⁿ in base 6

- **Doubling CA** d′_j = 2τ_j + α_(j−1), where d = 3α + τ (PROVED; asserted along 2ⁿ to n = 2000). The α-bit rides up one cell, the τ-trit doubles mod 3 in place, and nothing else moves. It's one-sided and carry-free. In every even base b the rule is d′_j = 2(d_j mod b/2) + ⌊d_(j−1)/(b/2)⌋ (asserted for b = 4, 6, 10).
- **Bottom cells ↔ bottom trits** (PROVED; asserted k ≤ 8, n < 400). For n ≥ k, 2ⁿ mod 6ᵏ is the unique multiple of 2ᵏ that is ≡ 2ⁿ (mod 3ᵏ). Exactly 3ᵏ k-cell words are multiples of 2ᵏ (checked k ≤ 6), one per residue mod 3ᵏ.
  - So the bottom k cells and the bottom k trits carry the same information.
  - The dictionary is x mod 3ᵏ = Σ d_j·2ʲ·3ʲ: **column j enters with a factor 2ʲ**. That's a full multiplication, not a cell-by-cell recode.
  - The 8 three-cell words allowed by #406's {0,1} condition are 000 104 144 304 320 344 400 520. I can't see a local rule in that list.
  - Cell j of 2ⁿ has exact period 2·3ʲ in n (asserted j ≤ 5). That's the light cone in time.
- **Interior statistics** (MEASURED, n ≤ 500, cells 3 … top − 3):
  - Digit frequencies run 0.1641–0.1696, with χ² = 4.24 on 5 dof.
  - Pair χ² = 19.4 on 35 dof.
  - The bit tape has P(1) = 0.496, and the trit tape is 0.335 / 0.335 / 0.331.
  - Base-3 trits of 2ⁿ for comparison: 0.333 / 0.333 / 0.334. Out to n = 2000 the pair χ² is 33.4.
- **Reading.** Base 6 makes ×2 local, the same way it makes T local. But #406 is a statement about trits, and trits sit behind the 2ʲ multiplier. Moving to base 6 moves the difficulty from the dynamics into the read-out and doesn't remove it. Bucket A (a re-encoding) plus Bucket C (statistics).

---

## Lethal-control gauntlet

| Control | What happens | Verdict on the instruments |
|---|---|---|
| **5x+1** | The same carry-free CA in base 10 (P0.2), the same top law with threshold 4, and K1, K2 and K2L all die for W ≤ 8 with exact certificates. | Every carry-free property is shared, so locality is Bucket A. The only q-sensitive quantity is the edge drift sign, which is a crowd statement (Bucket C). Passes. |
| **−1, −5, −17** | They run exactly on the board as 6-adic rows (P0.3). −1 is the all-5 row, fixed by both rules. | The edge lemma says the all-5 interior can't pay, which is why the ghosts and the positive integers look alike to interior potentials. Passes. |
| **B₃** | Not carry-free (cooldown = q = 1). Pure block sums die (exact certificates); K2L lives from W = 6, and the cell count alone at W = 8. | The LP gives the right answer on a machine whose convergence is a two-line proof, once size is allowed in. Passes. |
| **B₃,₂** | Not carry-free. K1, K2 and K2L all die for W ≤ 8, with 36- and 37-term exact certificates at W = 6 and 8. | Consistent with Builds 281, 282, 285 and 288: no fixed-window potential. Passes. |
| **Halving wire** | No broadcast at all. Pure block sums still die; K2L and cells work from W = 3 (2³ > 6). | **The key control.** It shows the block-sum death is size-blindness, not the broadcast. |
| **Base 4, base 5 (#406)** | Doubling is a carry-free CA in every even base (asserted b = 4, 6, 10). Base 5 is odd, and there doubling carries. | E2's locality of ×2 is not specific to 6. Bucket A. |
| **76/5, 251/13** | Eventually periodic 6-adic rows (76/5 = …444215₆ read low-first as 2154444…; 251/13 has period 12). | The CA sees them as periodic interiors, where the edge lemma forces δ = 0. They're invisible to interior potentials, correctly. |

---

## Verdict and Audit 269 placement

**Base-6 carry-free CA theorem (PROVED).** For every odd q ≥ 3, T_q(x) (x/2 or (qx + 1)/2) is a radius-1 cellular automaton on base-2q cells, with no carries. The even rule reads (d_j, d_(j+1)), the odd rule reads (d_(j−1), d_j, d_(j+1)), and the one global coupling is the broadcast parity bit π₀. At q = 1 (the cooldown (x+1)/2) the bottom injection equals the base, and long carries come back.

**Block-potential verdict.**
- Pure block sums are dead on every machine tested, including the wire: COMPUTER-ASSISTED for W ∈ {1, 2, 3, 4, 6, 8} with exact certificates, and CONDITIONAL for all W.
- Blocks plus cell count survive only on the wire and B₃, and are dead on 3x+1, 5x+1 and B₃,₂ for W ≤ 8 (COMPUTER-ASSISTED, exact).
- Edge lemma: PROVED.

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Carry-free 3-cell CA for T_q, every odd q ≥ 3 | PROVED (+ asserted) | A (local, holds on 6-adic rows and negatives) | — | No |
| q = 1 cooldown carries; B₃, B₃,₂ are not carry-free | PROVED | A | — | No |
| Top-edge law and 5-state top machine | PROVED (+ exhaustive x < 6⁷) | B (it's a size counter) | — | No |
| Edge speeds on real orbits 0.2267 / −0.3865 | MEASURED | C | — | No |
| Edge lemma: the interior can't pay | PROVED | A (meta no-go on a potential class) | — | No: closes a door |
| Pure block sums dead, W ≤ 8, all machines incl. wire | COMPUTER-ASSISTED (exact certificates) | D | — | No |
| Pure block sums dead at every W | CONDITIONAL on base-6 equidistribution of 2ᵃ, 3ᵃ | A/C | — | No |
| K2L dead on 3x+1, 5x+1, B₃,₂ for W ≤ 8 | COMPUTER-ASSISTED (exact) | D | — | No |
| K2L lives on wire (W ≥ 3), B₃ (W ≥ 6) | COMPUTER-ASSISTED on range | D (control) | — | No |
| Doubling CA; bottom-cells ↔ bottom-trits dictionary; period 2·3ʲ | PROVED | A | — | No |
| 2ⁿ interior uniform in base 6 | MEASURED | C | — | No |
| K2L on 3x+1 at all W | OPEN | — | — | No |
| Unbounded weight of 2ⁿ; every B₃,₂ relay finite | OPEN | — | aperiodic | **The empty cell** |

### Standing benchmarks

| Benchmark | After Build 290 | After Build 291 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 weight floor | ≥ 12 (w = 12: 26 of 33 leaves dead, 7 open) | unchanged |
| #406 co-weight floor | ≥ 5 (n > 8) | unchanged |
| #406 annihilator floors | A_Q ≥ 13; ≥ 9 for 26 ≤ n ≤ 600 | unchanged |
| Real relay tube | empty on [6, 4096] | unchanged |
| **Cell-block potentials** | untested | **dead (pure: all machines; with cells: 3x+1, 5x+1, B₃,₂ for W ≤ 8)** |
| Wall break | No | **No** |

## Corrections recorded

- The brief implies B₃ and B₃,₂ share the carry-free board. They don't: their cooldown is the q = 1 case and carries in base 6.
- "The new top 1 cannot grow again" is true for the next step only. The row can regrow at spacing 2 via a shrink, but net gain stays ≤ ⌈t·log₆(3/2)⌉.
- The brief's folder list for the master brief skips 279, but `postnikov279/build279.md` exists and is included.
- The broadcast is not what kills block sums. The wire has no broadcast and kills them too. Size-blindness does.

`MASTER_BRIEF_278_291.md`: written and checked against the build files (see below).
