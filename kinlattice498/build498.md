# Build 498: kinlattice498, counting kin-wall word pairs, and 15x+1's foliage at matched depth

**Read-only deps:** `beta5proof469/` (the kin-wall identity, A\* = 0.8465, the load-square normalization B(t)), `beta5merge443/` (U(t) for regression), `fixtree434/` (the self-encoding tree and its lines), `reposync411/`, `harness294/`.

## The short version

1. **The wall is solid: no merge can ever happen behind it (PROVED).** 469 measured zero merges behind the kin wall. The reason is that D = I_s − p·I_{s′} − 2^j is **never zero**:
   - p·I_{s′} + 2^j is exactly the I-value of the word s′ with one extra odd letter stuck on at position j.
   - An I-value read with a fixed number of odd letters gives back its odd positions uniquely. Its lowest set bit is the first odd position; peel that term off and repeat.
   - So D = 0 would force s and s′1 to have the same odd positions. One of them has an odd letter at position j and the other doesn't.

   So behind the wall, where |D| < p^k, nothing merges, ever. Machine check: zero coincidences over all word pairs to j = 14, and I is injective to j = 12.
2. **The kin lattice gives a rigorous merge bound you can compute (PROVED inequality, COMPUTER-ASSISTED numbers).**
   - **The bound.** Walk every merging pair back to its most recent common ancestor x. The two words then start with different letters, and the merge test is D ≡ 0 mod p^k with x gone. So
     M_t(k) ≤ Σ_j Σ_a m_{k−a}(t−j) · W\*_{j,a}(p^k),
     where W\* counts word pairs whose first letters differ and that pass the test.
   - **The count.** W and W\* were computed exactly for every j ≤ 18, every a, and every k, for p = 5 and 7. With the exact slot loads m_i(s), the bound is **complete for t ≤ 18**.
   - **Result.** In 469's tail-test units (the load-square count B(t)), the bound comes out to **A_wp(t) = 0.32–0.38 for p = 5** (t = 10..18), with no upward drift. That's **2.2× under A\* = 0.8465**. For p = 7 it's 0.42–0.54, under 1.
   - The bound overcounts the true merges by 1.4–2.0× (p = 5) and 2–3× (p = 7), because a value with several ancestries gets counted once per route.
3. **The uniform word-pair law holds with C = 1 against the admissible count, for p = 5 (MEASURED, j ≤ 18).** Over every (j, a, k), W_{j,a}(p^k) ≤ 1.001 · C(j,a)C(j,a−1)/N_k, where N_k = ord₂(p)·p^(k−1) is the admissible count. Against the raw p^k the constant is 5/4 = p/ord₂(p), which is just the admissible density. For p = 7 the constant is 1.31 against N_k (3.05 against p^k). The maxima sit in thin cells (W ≤ 10). In well-filled cells the ratio averages 0.20 (p = 5) and 0.27 (p = 7), which is the kin wall again.
4. **So lim β₅ = 2 is now CONDITIONAL on a purely combinatorial statement.** The statement is "the word-pair bound stays under 0.8465·B(t) for t ≥ 32". The earlier condition was a statement about a correlation constant. This one is a finite lattice-point count at each t. It's measured at 0.32–0.38 and flat through t = 18. Going from t = 18 to t = 32 needs the W tables to j = 32 and the slot loads to depth 32. That's the honest gap (OPEN, priced below).
5. **15x+1, test (a): the head start is not the cause (MEASURED).** Seed the foliage subtrees at matched depths j = 96..160 only, and the excess stays put:

   | a·P(alive at age a), matched roots | a = 8 | 16 | 32 | 64 | **128** |
   |---|---|---|---|---|---|
   | 3x+1 | 1.60 | 1.68 | 2.40 | 1.99 | 0.96 |
   | 7x+1 | 1.80 | 1.91 | 2.19 | 2.72 | 3.01 |
   | **15x+1** | 2.03 | 3.07 | 3.88 | 4.29 | **5.94** |
   | 31x+1 | 1.93 | 2.40 | 3.74 | 4.26 | 5.02 |

   The mean size of a 15x+1 foliage subtree **grows** with age, from 1.59 at a = 4 to 3.68 at a = 128. 3x+1's shrinks (1.23 → 0.76), and 7x+1's stays flat at about 1.4–1.6. So 15's foliage is genuinely fatter, not just seeded earlier.
6. **Two new structural facts fell out (MEASURED + PROVED).**
   - **Grace periods.** A root that falls off a line can't die for a while. Every m = 3, 7, 15, 31 root alive at age 1 is still alive at age **1, 3, 4, 5** respectively. Bigger m buys a longer guaranteed ride.
   - **The three-generation law (PROVED by enumeration on 256 lifts per state).** The number of splitting great-grandchildren of a splitter is fixed by **(Y mod 16, m^U mod 16)**, for every m. Its fair-coin mean is **exactly 1** in every m^U mod 16 class, including 15's {1, 15} against 7's {1, 7}. Lethal control: (Y mod 8, m^U mod 8) does *not* fix it (4 of 8 states vary for m = 15).
7. **15x+1, test (b): the three-generation carry rule is not the cause either (MEASURED).** Weighting the three-generation law by the measured state shares gives 15x+1 a mean that is *at or below* 7x+1's in every depth band from 160 to 319 (for example 1.0240 against 1.0309 at depths 224–255). The mod-16 separation 469 hoped for is real, but it doesn't help 15. The fair mean is exactly 1 in each class, and the coin loads come out the same.

   **Verdict.** "Head start" and "three-generation carry bias" are both refuted. What's left is correlation *along lineages*: which states a 15x+1 foliage lineage visits in sequence, not the one-node marginals. A per-lineage state chain (the transition table of (Y mod 16, m^U mod 16) from parent to child along surviving paths) is the next tool (OPEN, narrowed again).

Folder: `kinlattice498/` (`scripts/`, `raw/`, this file).

---

## P0: why D is never zero (shop version)

Write a word's odd positions as q₁ < q₂ < … < q_a. Then

  I_s = p^(a−1)·2^(q₁) + p^(a−2)·2^(q₂) + … + 2^(q_a).

- The first term carries the lowest power of 2, and its coefficient p^(a−1) is odd. So the lowest set bit of I_s sits exactly at q₁.
- Subtract that term and you have the same shape with a − 1 terms. Repeat.
- So **given a, I_s determines every odd position.**

Now p·I_{s′} + 2^j, where s′ has a − 1 odd letters, has exactly the same shape with a terms and odd positions q′₁, …, q′_{a−1}, j. If D = 0, the two odd-position lists must agree. But s lives on positions 0..j−1, and the other list ends at j. That's impossible, so D ≠ 0 for every word pair. Since |D| < 2·p^(a−1)·2^j (469), a merge between kin whose wall margin is negative is impossible. ∎

## E1: the word-pair counts and the bound (`scripts/e1_498.py`, `raw/E1_kin_T19_J18.{txt,json}`)

**Slot simulation.** This is 443's dynamics in exact int64 to depth 19, for p = 5 and 7. U(t) matches 443's raw at every t ≤ 19. Each step records m_k(t), the distinct residues in slot k, and M_t(k), the merges at step t → t + 1.

**Word tables.** For j ≤ 18 there are 2^j words, each with its I-value and first letter. For each (j, a, k), W counts the pairs (s, s′) with I_s ≡ p I_{s′} + 2^j mod p^k, using two histograms. W\* restricts to first letters that differ. Cells behind the wall are 0, by P0. Verify cross-checks 280 cells by literally walking a random ancestor x through every word with the slot maps and counting c ≡ p c′ + 1. All 280 agree.

**The bound against reality** (p = 5; B469 is 469's load-square count with m_k = min(C(t,k), N_k)):

| t | 10 | 12 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| actual merges M_t | 22 | 72 | 250 | 461 | 847 | 1,586 | 2,925 |
| word-pair bound | 34 | 118 | 419 | 870 | 1,468 | 3,153 | 5,550 |
| B469(t) | 92.8 | 352.4 | 1,208 | 2,297 | 4,270 | 8,909 | 15,619 |
| **bound / B469** | 0.366 | 0.335 | 0.347 | 0.379 | 0.344 | 0.354 | **0.355** |
| actual / B469 (469's "A") | 0.237 | 0.204 | 0.207 | 0.201 | 0.198 | 0.178 | 0.187 |

For p = 7 the bound over B469 runs 0.52, 0.51, 0.43, 0.46, 0.50, 0.43, 0.42 at t = 10, 12, 14, 15, 16, 17, 18.

**Reading.** The bound is a theorem at each t: it needs no probability model, only the exact counts. It sits at about **0.35·B(t)** for p = 5, and it doesn't creep up the way the per-slot load-square ratio does. If that holds from t = 32 on, the 469 tail closes with 2.4× to spare, and lim β₅ = 2 follows.

**The gap, priced (OPEN).** To make t ≥ 32 a theorem you need two things:
- W\*_{j,a}(5^k) for j ≤ 32. That's 2^32 words. It's feasible in C in about an hour with residue histograms per (a, k).
- The slot loads m_i(s) for s ≤ 32, which 443 already has as totals. You'd need the per-slot breakdown.

Beyond any finite t, you'd need an analytic bound on W\* with the wall built in. The measured uniform law W ≤ C(j,a)C(j,a−1)/N_k is the candidate. Plugged in naively, though, it loses the dedup that keeps the real bound at 0.35, because it sums over paths, not values. So the uniform law alone won't close it. What's needed is the word-pair count *and* the dedup, and that is the next theorem to build.

## E2: 15x+1's foliage (`scripts/e2_498.py`, `raw/E2_m{3,7,15,31}.{txt,json}`)

**Engine.** 434's tree in exact gmpy2 integers, to depth 320, for m = 3, 7, 15, 31.
- Line nodes are the residues of 0, 2^k·c and 2^k·d, with c = −1/(2^(j−1) − 1) and d = (2^(j−1) − 1)/(2^j − 1).
- Every other node is labelled by its foliage root.
- Each run takes 9–27 s.

**Matched depth.** Roots born at j = 96..160 (about 16,000 per m) are followed to age 128 or more. 434's early pool (j = 2..N/2) is reproduced alongside, at a·P(128) = 6.47 for 15. The matched pool gives 5.94, so the head start was worth about 8% of the excess, not the excess itself.

**Grace.** Every surviving root's first deaths come at ages 2, 4, 5 and 6 for m = 3, 7, 15, 31. That's a forced shadowing of the line that is about j levels long for m = 2^j − 1 (j ≥ 3). For m = 3 it's only 1 level. The grace inflates early a·P (for 15, the survival share is flat at 0.49 through a = 4). It doesn't explain the late growth, because a critical tree forgets a fixed delay.

**The three-generation law** has these rows (count of splitting great-grandchildren for Y mod 16 = 0, 2, …, 14):
- 3x+1, m^U ≡ 1: 5, 0, 1, 0, 1, 0, 1, 0
- 3x+1, m^U ≡ 3: 1, 3, 2, 0, 1, 1, 0, 0

The full tables are in `raw/E2_m*.txt`. Every class averages exactly 1 under fair coins.

**Weighted by the measured shares, per depth band** (three-generation mean, then measured S(n+3)/S(n)):

| band | 7x+1 law | 7x+1 measured | 15x+1 law | 15x+1 measured |
|---|---|---|---|---|
| 160–191 | 1.0371 | 1.0373 | 1.0360 | 1.0326 |
| 224–255 | 1.0309 | 1.0266 | 1.0240 | 1.0231 |
| 288–319 | 1.0173 | 1.0165 | 1.0158 | 1.0150 |

The law tracks the measured growth to about 0.005 for both machines, so the three-generation picture is *accurate*. It just shows 15 no faster than 7. The excess lives in the foliage specifically (mean subtree size 3.68 against 1.50 at a = 128), while the whole-tree growth is the same. **So 15's surviving lineages must visit favourable states in a correlated order** that one-node shares can't see (HEURISTIC, the next thing to measure).

## Controls

- **U(t) regression:** equals 443 for t ≤ 19, p = 5 and 7.
- **Direct-walk check of W:** 280 cells, 0 mismatches.
- **Injectivity of I:** checked for j ≤ 12.
- **Bound validity:** the word-pair bound ≥ the actual merges at every t ≤ 18, for both p.
- **434 reproduction:** the early pool reproduces 434's a·P climb for 15x+1 (6.47 at a = 128).
- **Lethal control:** the three-generation count is not a function of the mod-8 state.
- `scripts/verify498.py` gives **14/14 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| D = I_s − p I_{s′} − 2^j is never 0; no merge behind the kin wall, ever | PROVED |
| M_t(k) ≤ Σ_j Σ_a m_{k−a}(t−j) W\*_{j,a}(p^k) | PROVED |
| Exact W, W\* for j ≤ 18 (p = 5, 7); bound/B(t) = 0.32–0.38 (p = 5), 0.42–0.54 (p = 7), t = 10..18 | COMPUTER-ASSISTED |
| W ≤ 1.001·C(j,a)C(j,a−1)/N_k (p = 5), 1.31 (p = 7), j ≤ 18 | MEASURED |
| lim β₅ = 2 | CONDITIONAL on bound/B(t) ≤ 0.8465 for t ≥ 32 (measured 0.36, flat) |
| Word-pair bound for t ≥ 32 | OPEN (W\* to j = 32 is about an hour in C; the analytic form also needs dedup) |
| 15x+1 excess survives matched-depth seeding; foliage mean size grows (1.59 → 3.68) | MEASURED |
| Grace periods 1, 3, 4, 5 for m = 3, 7, 15, 31 | MEASURED |
| Three-generation law fixed by (Y mod 16, m^U mod 16), fair mean exactly 1 per class | PROVED (finite enumeration on lifts) |
| Three-generation carry bias doesn't favour 15 over 7 | MEASURED |
| Source of 15x+1's excess: lineage correlations | HEURISTIC; OPEN |

## Files

- `scripts/e1_498.py`: slot simulation, word tables, the bound and the uniform test (`e1_498.py 19 18`, 6 s).
- `scripts/e2_498.py`: the foliage tree, matched survival, grace, mean size, and the three-generation law (`e2_498.py m 320 96 160 raw/E2_mM`).
- `scripts/verify498.py`: the verifier.
- `raw/E1_kin_T19_J18.txt`, `raw/E1_kin_T19_J18.json`, `raw/E2_m{3,7,15,31}.txt`, `raw/E2_m{3,7,15,31}.json`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.
