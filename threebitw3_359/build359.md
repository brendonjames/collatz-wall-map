# Build 359: Three-bit weight 3 is closed for every exponent: 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ only for 13, 37 and 273

**Headline.** For 0 ≤ i < j < k and 0 ≤ a < b < c, the equation 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ has exactly three solutions in all of ℕ⁶:

| value | powers of 2 | powers of 3 | branch |
|---|---|---|---|
| **13** | 1 + 4 + 8 | 1 + 3 + 9 | a = 0 (from 12 = 3 + 9) |
| **37** | 1 + 4 + 32 | 1 + 9 + 27 | a = 0 (from 36 = 9 + 27) |
| **273** | 1 + 16 + 256 | 3 + 27 + 243 | a ≥ 1, all odd exponents |

**PROVED** (pins, the a = 0 branch, the ghost reduction) + **COMPUTER-ASSISTED** (536,887,296 cells, all dead in 1.5 s; 17 exact lens slices, all closed in under a second). The 2³² cells Build 333 feared never showed up. The parity pins cut the grid to odd pairs, and the cells died almost entirely at one prime.

**One correction to the brief, and it matters.** For a ≥ 1, the mod-3 pin forces **j and k both EVEN**, not both odd: 1 + (−1)ʲ + (−1)ᵏ ≡ 0 (mod 3) needs 1 + 1 + 1. The census agrees: 273 = 1 + 2⁴ + 2⁸. With j even, the mod-8 split is:
- j = 2: one odd exponent among a, b, c;
- j ≥ 4: all three odd.

The j ≥ 4 case is the one the ghost pin needs, and it goes through unchanged. The planted controls had to use even j as well: j = 26 and 34 instead of the brief's 25 and 33, because an odd j can't occur in this branch.

Folder: `threebitw3_359/`.
- **Scripts:** `scripts/jbound359.c` (the cell sieve), `scripts/slices359.py` (the slices, through Build 318's `lens318.py`, imported unchanged), `scripts/p0_359.py`, `scripts/clocks359.py`, `scripts/plant359.py`, `scripts/plantlens359.py`.
- **Output:** everything is in `raw/`.

---

## P0. Census, pins and the base-4 control (`raw/P0.txt`, `raw/P0_clocks.txt`)

### P0.1 The three census solutions (COMPUTER-ASSISTED)

- **Build 308's census** (k ≤ 5,000, `mahlerfunc308/raw/E1_b3_w3_5000.txt`) has 39 three-bit values with {0,1} ternary digits. Exactly three have ternary weight 3: **(0, 2, 3) = 13, (0, 2, 5) = 37, (0, 4, 8) = 273**.
- **My own census.** Every j < k ≤ 1,200 with i = 0 (filter on the low 40 ternary digits, then exact), plus every i < j < k ≤ 60 with no pin at all. It found the same three and nothing else.

### P0.1 The hand pins (PROVED)

1. **i = 0.** A sum of three odd numbers is odd, and 2ⁱ + 2ʲ + 2ᵏ is odd only when i = 0. So the equation is **1 + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ**.
2. **a = v₃(1 + 2ʲ + 2ᵏ).** The right side is 3ᵃ·(1 + 3^(b−a) + 3^(c−a)), and the bracket is ≡ 1 (mod 3).
3. **a = 0 ⟺ 2ʲ + 2ᵏ = 3ᵇ + 3ᶜ with 1 ≤ b < c.** That is Build 320's two-bit identity, proved by hand for all exponents: its only values are {10, 12, 36}.
   - 10 = 1 + 9 needs b = 0, which is excluded.
   - 12 = 4 + 8 = 3 + 9 gives **13**.
   - 36 = 4 + 32 = 9 + 27 gives **37**.

   **The a = 0 branch is exactly {13, 37}, in every exponent.**
4. **a ≥ 1 ⟹ j, k both even.** Mod 3, 1 + 2ʲ + 2ᵏ ≡ 1 + (−1)ʲ + (−1)ᵏ, which is 0 only when both are even. (The brief had both odd. Every row of the census shows even.)
5. **The mod-8 split** (3ˣ ≡ 1 for even x and 3 for odd x, so the right side is ≡ 3 + 2o, where o counts the odd exponents):
   - j = 2: 1 + 4 + 2ᵏ ≡ 5 (mod 8), so **o = 1**.
   - j ≥ 4: 1 + 2ʲ + 2ᵏ ≡ 1 (mod 8), so **o = 3: a, b, c all odd**. (273 has exponents 1, 3, 5.)

### P0.2 The base-4 control (PROVED + COMPUTER-ASSISTED)

**1 + 2ʲ + 2ᵏ = 4ᵃ + 4ᵇ + 4ᶜ really is an infinite family.** All 435 pairs with j, k even in [2, 60] work (C(30, 2) = 435), and every solution has a = 0. The proof fails on base 4 at exactly the two places it should:
- **the a = 0 step:** it reduces to 2ʲ + 2ᵏ = 4ᵇ + 4ᶜ, which is infinite, unlike {10, 12, 36} in base 3;
- **the ghost step:** 4 isn't a 2-adic unit, so 1 − 4ᵃ − 4ᵇ is not a power of 4 in the 2-adic integers, and there is no ghost exponent. (On base 4, a ≥ 1 is empty for a simpler reason: the right side is ≡ 0 mod 4 and the left side is odd.)

The control is live and lethal. Any proof that ignored gcd(2, 3) = 1 would also "prove" base 4 finite.

---

## E1. The uniform j-bound: j ≤ 17 whenever a ≥ 1 (`raw/E1_jbound.txt`, `scripts/jbound359.c`)

### The ghost pin, built from the ground up (PROVED)

Take a ≥ 1 and j ≥ 4, so a, b, c are all odd and j, k are even. Rearrange to

  3ᶜ − R = 2ʲ·(1 + 2ᵐ), where R = 1 − 3ᵃ − 3ᵇ and m = k − j ≥ 2 (even).

1. **R is a power of 3 in the 2-adic integers.** R ≡ 1 − 3 − 3 = −5 ≡ 3 (mod 8). The odd powers of 3 fill exactly the class 3 mod 8 among the 2-adic units, so **R = 3^γ for one odd 2-adic exponent γ = γ(a, b)**.
2. **j measures how close c is to γ.** 3ᶜ − 3^γ = 3^γ·(3^(c−γ) − 1). Here c − γ is even, and v₂(3ˣ − 1) = 2 + v₂(x) for even x. The bracket 1 + 2ᵐ is odd. So **j = 2 + v₂(c − γ)**.
3. **So j ≥ 18 pins c ≡ γ (mod 2¹⁶).**
4. **There are no rational ghosts.** R < 0 for all a, b ≥ 1, so 3ᶜ = R can never happen in the integers. Every surviving cell would have to be a genuine 2-adic near-miss.

### Reading the ghost through primes

For a prime p in which 3 has order dividing 2¹⁶, 3ᶜ mod p = 3^γ mod p is known once (a, b) mod 2¹⁶ is fixed. So

  ρ_p := 3ᵃ + 3ᵇ + 3^γ − 1 must equal 2ʲ·(1 + 2ᵐ) (mod p), with j and m even.

That gives one cell for each unordered pair of odd residues {a, b} mod 2¹⁶: **32,768·32,769/2 = 536,887,296 cells**. The parity pins already divided the brief's 2³² by 8.

**The primes.** Every p < 3·10⁷ with 3-order dividing 2¹⁶, orders computed from scratch: 5, 17, 41, 193, 257, 12289, 59393, 65537, 275201, 786433, 790529, 8972801, 21523361.
- Only seven are useful: a prime is only useful when ord_p(2)² is small next to p, so that 2ʲ(1 + 2ᵐ) misses most residues.
- **The workhorse is 65537:** with ord(2) = 32 and both exponents even, 2ʲ(1 + 2ᵐ) reaches only 129 of the 65,537 residues.

**Stage 2 (joint).** For a cell that survives every prime separately, I build the joint set of (j mod 13,920, m mod 13,920) by explicit lifting:
- 5, 17, 257 and 65537 share the clock 32;
- 41 lifts it to 160;
- 193 lifts it to 480;
- 59393 lifts it to 13,920.

### Result (COMPUTER-ASSISTED, 1.5 s on 3 threads)

| stage | cells killed | survivors |
|---|---|---|
| 65537 alone | 535,829,122 | |
| 257 | 914,320 | |
| 59393 | 127,807 | |
| 17 | 7,243 | |
| 5, 41, 193 | 0 | 8,804 survive every prime alone |
| **joint (j, m) across all seven** | **8,804** | **0** |

Every one of the 536,887,296 cells dies. The 2-adic log never failed (R ≡ 3 mod 8 in every cell, as proved).

> **For a ≥ 1, every solution has j ≤ 17**, and so j ∈ {2, 4, …, 16}. COMPUTER-ASSISTED.

---

## E2. Every slice with j ≤ 17 is closed (`raw/E2_slices.txt`, `scripts/slices359.py`)

Fix j. Then C = −(1 + 2ʲ) is a constant, and 2ᵏ = C + 3ᵃ + 3ᵇ + 3ᶜ is exactly Build 318's one-power weight-3 lens problem:
- a 3-adic tree over the low exponents;
- a 3-adic pin on k;
- a 2-adic pin on the free exponents;
- a meet-in-the-middle over residues mod 144 at the primes whose clocks fit.

I ran it for **every j from 1 to 17**, not just the even ones the bound needs, to cross-check the a = 0 branch independently of Build 320. The values k < max(6, j + 1) were checked directly.

| j | lens result (all k ≥ max(6, j + 1)) | direct small k | solutions |
|---|---|---|---|
| 1, 3, 5, 6, 7, 9–17 | 8 leaves certified, 0 open | none | none |
| 2 | 8 certified, 0 open | k = 3, 5 | **13, 37** |
| 4 | 13 certified, 0 open | none | **k = 8: 273 = 3 + 27 + 243** |
| 8 | 11 certified, 0 open | none | none |

The whole sweep runs in under a second. Every slice is closed for **all** k, and the union is {13, 37, 273}.

**The theorem.**
- The a = 0 branch is {13, 37} (Build 320, hand).
- The a ≥ 1 branch has j ≤ 17 (E1), and every such slice is closed (E2), leaving {273}.
- With i = 0 forced:

> **2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ (i < j < k, a < b < c) ⟺ the value is 13, 37 or 273.** PROVED + COMPUTER-ASSISTED.

---

## Controls

| control | result |
|---|---|
| **Planted j ≥ 18 identities in the cell sieve** (`raw/CTRL_plant_jbound.txt`). Offset E = 3ᵃ + 3ᵇ + 3ᶜ − 2ʲ − 2ᵏ, with (a, b, c, j, k) = (5, 41, 97, 26, 70), (13, 29, 100001, 34, 400), (1, 3, 70001, 18, 20), (131075, 7, 9, 40, 1000) | **4/4 planted cells survive.** For (5, 41, 97, 26, 70), the only 3 surviving cells are the 3 orderings of the planted triple, and the planted (j, m) = (26, 44) is in the joint state, next to its j ↔ k mirror (70, −44) |
| **Planted large-k solutions in the lens** (`raw/CTRL_plant_lens.txt`): 2⁹⁷ with exponents (3, 40, 61) and (0, 11, 59), and 2¹⁵¹ with (5, 77, 94) | **3/3 found** |
| **Recovery of the census** | 13, 37 and 273 all re-found by the slices at their exact (j, k) |
| **Base 4** | live infinite family (435 of 435 even pairs ≤ 60); the proof fails at the a = 0 step and has no ghost |
| **No rational ghosts** | R = 1 − 3ᵃ − 3ᵇ < 0 always (PROVED) |
| `blindspot_harness.py --selftest` (`raw/CTRL_harness_selftest.txt`) | **SELFTEST PASSED** |

---

## Multi-bit `#406` scoreboard

| statement | status |
|---|---|
| 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ ⟺ {10, 12, 36} | closed (320) |
| two-bit ternary weights 1–7 and 9 | closed (318, 331, 357); weight 4 = {40, 768, 1056, 2304}; others empty |
| two-bit ternary weight 8 | OPEN: tail closed, two digit-2 ghost families block the main side (357) |
| 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ ⟺ {28, 82, 84, 324} | closed (333) |
| **2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ ⟺ {13, 37, 273}** | **closed (359)** |
| base-5 two-bit w = 4, w = 5 | OPEN (333) |

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| i = 0; a = v₃(1 + 2ʲ + 2ᵏ); a ≥ 1 ⟹ j, k even (brief's "odd" corrected); mod-8 split o = 1 (j = 2) or o = 3 (j ≥ 4) | PROVED | A |
| a = 0 branch = {13, 37}, via Build 320 | PROVED | A |
| Ghost pin: R = 3^γ in ℤ₂, j = 2 + v₂(c − γ); no rational ghosts | PROVED | A |
| All 536,887,296 odd cells die (65537 does 99.8%); j ≤ 17 for a ≥ 1 | COMPUTER-ASSISTED | D |
| Slices j = 1..17 closed for all k | COMPUTER-ASSISTED | D |
| **2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ ⟺ {13, 37, 273}, all of ℕ⁶** | **PROVED + COMPUTER-ASSISTED** | **A / D** |
| Base-4 family live; proof breaks exactly at gcd(2, 4) ≠ 1 | PROVED | control |
| **Empty cell** | — | **Still empty** (fixed weight) |

## The cell-dimension line, revisited

Build 333 drew the line at "one free exponent on the pinned side". This problem has two (a and b) and still fell, for two reasons that are worth keeping:

1. **Parity pins shrink the cell space before any grid runs.** Odd-only residues cut 2³² down to 5.4·10⁸.
2. **One prime with a tiny 2-clock does almost all the work.** 65537 has 2-order 32, so 2ʲ(1 + 2ᵐ) hits only 129 residues out of 65,537, and a random cell survives with chance about 1/500. Two cell dimensions cost a factor of 2¹⁶ in cells. A prime that filters at 1/500 pays most of that back, and the joint clock-sharing pays the rest.

So the revised rule of thumb is: **cells grow like 2^(16·d), and one 65537-type filter shrinks them by about 2⁹.** At d = 2 that's affordable, and at d = 3 (2⁴⁸ cells, base-5 w = 4) it isn't, unless stronger filters turn up. The next candidates on the boundary are three-bit weight 4 and four-bit weight 3. Both have d = 2 after pins, if the parity split cooperates.
