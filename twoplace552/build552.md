# Build 552: Lock 5a. Every theorem in the two-place kernel package is true, including the H₀ split and the window collapse, and the collapse really does use positivity (B32P passes only because its W stands still). But the hypothesis that switches the collapse on is a disguised periodicity condition: whenever a word's windows are full rank, the H₀ lattice is forced to carry one vector of length at least 9^L, so "V₀ is spanned below 8^L" fails. It fails on all 196 full-rank long words, on TWIN98, and on every record. The lock stays shut, and now we know the exact shape of the door

Folder: `twoplace552/` (`scripts/`, `raw/`, this file).

**Read-only deps used:** `cubemitm508/`, `hullseries511/` and `calendarzero544/` (the record minimizers m_K for K = 20..72), `hypercarry510/` and `cubecomplexity515/` (the series chart and the 2-bit gate picture), `milestone551/` (Key 7.1, run read-only at the exit gate), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `twoplace552/` was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, and nothing was committed or pushed.

| file | what it does |
|---|---|
| `scripts/twoplace552.py` | Stages `P0` (the theorems, checked exactly), `E1` (every record, every (m, L)), `E2` (200 long words, m up to 250), `G` (the counterfeit-twin gauntlet). One JSON and one text checkpoint per stage in `raw/`, plus `raw/E2_partial.json` written word by word. |
| `scripts/verify552.py` | `raw/verify.txt`. It re-checks the stored results and adds fresh checks with its own exact nullspace code (no basis reduction at all), the harness selftest and the name scan. |

**About exactness.** Every identity, every kernel vector and every rank here is checked in Python `int` or `Fraction`. The one thing I didn't write from scratch is the integral basis reduction: it's the `fpylll` routine, which uses floating point inside. So I never trust its output. Every vector it hands back is re-checked exactly: it's in the kernel, the vectors are independent (rank mod a 61-bit prime equals the count), and the count equals the full kernel dimension. That certifies the basis exactly, whatever happened inside. The prompt asked for a C helper in `/tmp`, but the kernels were fast enough in Python (the slowest word took 68 s), so this build has no C.

---

## 1. The W-chart (PROVED, and checked on 206,000 starts)

On B₃,₂ put W_t = (y_t + 5)/4, so y_t = 4W_t − 5 and N = 9W₀ = 9(y₀ + 5)/4.

- **y_t ≡ 3 mod 4 ⟺ W_t is an integer.** That's just y_t + 5 ≡ 0 mod 4.
- **One more free step ⟺ W_t mod 8 ∈ {0, 7}.** A free y_t is 3 mod 8 (letter 0) or 7 mod 8 (letter 1). Its W is even or odd, so the letter is ε_t = W_t mod 2. The next y is (9y_t + 5 + 4ε_t)/8, and the next W is (9W_t + ε_t)/8. That's an integer exactly when 9W_t + ε_t ≡ 0 mod 8: W_t ≡ 0 if ε_t = 0, and W_t ≡ 7 if ε_t = 1.
- **So y₀ runs F free steps exactly when W₀ survives F − 1 integer W-steps.** The last free step still lands on an integer, y_F = (9W_(F−1) + ε_(F−1))/2 − 5, because 9W + ε is even when ε = W mod 2.
- **Positivity makes W climb.** 8(W_(t+1) − W_t) = W_t + ε_t, so from W₀ ≥ 2 (that's y₀ ≥ 3) every step goes strictly up.

Checks: every y ≡ 3 mod 4 below 400,000 plus 3,000 random 80-bit starts, on both B₃,₂ and B32P, 206,000 in all. The step counts, the identity y_t = 4W_t − 5, the letters, the last-step formula and the monotonicity all agree, with 0 mismatches (`raw/P0.txt`).

**The ghosts, side by side.** B32P = (+5, −7) in the same W has 8W′ = 9W − 3ε. It survives on W mod 8 ∈ {0, 3}, and the ghost y = 7 sits at W = 3 for ever, with letter −3. Rescale by −1/3 on that ray, Ŵ = −W/3, and you get Ŵ = −1 running (9(−1) + 1)/8 = −1. That's B₃,₂'s own recursion, word for word. B₃,₂'s negative ghosts do the same thing: y = −9 is W = −1 (all ones), and y = −5 is W = 0 (all zeros). **All three stand still. A positive B₃,₂ start can't stand still: it climbs by (W + ε)/8 every step.** Keep that in mind, because it's the one place positivity enters below.

## 2. Shift-divisibility on finite runs (PROVED)

Take m, L ≥ 1 and any integer run W₀, …, W_(m+L+1). Write the letters as d_t (d = ε on B₃,₂; the proof works for any letters, which is how the gauntlet runs TWIN98 and B₅,₂ through the same code). Let M = M_(L,m) be the L × (m + 1) anti-diagonal shift matrix, row i, column j holding d_(m+i−j), and let K be its integer kernel.

Put S_r(b) = Σ_j W_(m+r+1−j) b_j, so S₀ is the two-place kernel functional Λ̃(b).

> **Induction step.** 8S_r = Σ_j (9W_(m+r−j) + d_(m+r−j)) b_j = 9S_(r−1) + (row r of M)·b. On K the last term is 0, so 8S_r = 9S_(r−1). After L steps, **9^L Λ̃(b) = 8^L S_L(b)**. Both sides are integers and 9 is odd, so **8^L divides Λ̃(b).**

This holds on **finite** runs: it only needs W₀, …, W_(m+L+1) to be integers. The size side is one line: W_t + 1 ≤ (9/8)^t (W₀ + 1), so |Λ̃(b)| ≤ ((N + 9)/9)(9/8)^(m+1)‖b‖₁. The sharper weighted form is |Λ̃(b)| ≤ (N + 9)/8^(m+1) · Σ|b_j|8^j9^(m−j). Put them together:

> **Two-place crossover.** If ‖b‖₁ < H\*(m, L, N) = 8^(m+L+1)/((N + 9)·9^m), then Λ̃(b) = 0. With L = θm, log₂H\*/m tends to 3θ − log₂(9/8), which is positive exactly when θ > θ₀ = ln(9/8)/ln 8 = 0.056643.

The old normalization is the same object: Λ(b) = 9^m(A_B(8/9) − N·B(8/9)) = −8^(m+1)Λ̃(b), coordinate by coordinate.

**Checks (`raw/P0.txt`).** I took 200 random words, lifted each to its least start W₀ ≥ 2 (every finite word has one), and used m = 3..40 and L = 1..25. That's 1,409 reduced kernel vectors: the identity, the divisibility, both size bounds and the Λ = −8^(m+1)Λ̃ conversion all hold, with 0 failures. The divisibility is sharp, too: 734 of the nonzero values have 2-adic valuation exactly 3L.

## 3. The hidden hyperplane H₀ (PROVED, all four facts)

H₀ = {b : B(8/9) = 0} = {b : Σ b_j 8^j 9^(m−j) = 0}.

1. **Factorization.** b ∈ H₀ ⟺ B(x) = (9x − 8)Q(x) with Q in ℤ[x]. Over ℚ that's the factor theorem. The quotient has integer coefficients because 9x − 8 has coprime coefficients: synthetic division from the top, q_(m−1) = b_m/9, q_(s−1) = (b_s + 8q_s)/9, and the bottom check b₀ = −8q₀ forces every step to divide. *Checked both ways:* 300 random b(q) land in H₀, and every reduced basis vector of H₀ itself (m = 5, 12, 25, 40; 82 vectors) divides exactly.
2. **W₀ drops out inside H₀.** Λ̃(b(q)) = Σ_s q_s(9W_(m−s) − 8W_(m+1−s)) = −Σ_s q_s d_(m−s). The run is gone; only the word is left. *Checked on 1,800 (word, start, q) triples with three different starts per word.* Write g_i(q) = Σ_s q_s d_(m+i−s) for the word sums. Then K ∩ H₀ = V₀ is cut out by 9g_(i−1) = 8g_i for i = 1..L. So on V₀, g_L = (9/8)^L g₀, and g₀ is divisible by 8^L.
   - **Sharper than the prompt:** |g_L| ≤ ‖q‖₁·max|d|, so a nonzero g₀ forces **‖q‖₁ ≥ 9^L/max|d|**, which is 9^L on B₃,₂, not just 8^L. *(1,636 reduced V₀ vectors, 0 failures.)*
3. **No short vector in H₀.** Let j₀ be the lowest nonzero coordinate. Divide the defining sum by 8^(j₀) to get Σ b_j 8^(j−j₀) 9^(m−j) = 0, and read it mod 8: b_(j₀)·9^(m−j₀) ≡ 0, so 8 | b_(j₀). Hence **‖b‖_∞ ≥ 8 on H₀ \ {0}**. *Exhaustive over [−7, 7]^(m+1) for m = 1..4 (813,596 vectors): 0 hits. The verifier adds m = 5 (11.4 million): 0 hits.*
   - **Pigeonhole box count.** The 8^(m+1) vectors in {0..7}^(m+1) map to at most (7m + 8)^L values of Mb. If 8^(m+1) > (7m + 8)^L, two of them collide. Their difference b\* lies in K, has ‖b\*‖_∞ ≤ 7, and so lies outside H₀. *I ran the actual collision search on 40 words, and all 40 produced such a b\*.*
4. **The collapse.** V₀ is K cut by one hyperplane, so dim(K/V₀) ≤ 1. Suppose V₀ is spanned by vectors with ‖q‖₁ < 8^L (so Λ̃ = 0 on V₀ by fact 2), and some b\* ∈ K \ H₀ has ‖b\*‖₁ < H\* (so Λ̃(b\*) = 0 by section 2). Then Λ̃ vanishes on all of K. The kernel's annihilator is the row space, so (W_(m+1), …, W₁) is a rational combination of M's rows:
   - **Window representation:** W_t = Σ_(i=1..L) α_i d_(t+i−1) for t = 1..m + 1. On a positive B₃,₂ run, W strictly increases, so **every length-L window in [1, m+1] must be distinct.** A repeated window would give two equal W's. On the B32P ghost, α₁ = −1 (in the Ŵ chart) passes with nothing to contradict.
   - **Recurrence:** substitute into 8W_(t+1) = 9W_t + ε_t. You get Σ_k c_k ε_(t+k) = 0 for t = 1..m, with c₀ = 1 + 9α₁, c_k = 9α_(k+1) − 8α_k and c_L = −8α_L. **C(9/8) = Σ c_k(9/8)^k = 1**, because the α terms telescope away, so the relation is never trivial. *(500 random rational α, 0 failures.)*

Everything in sections 1–3 is **PROVED**, and the controls pass for the stated reason: ghosts stand still, positive runs climb.

## 4. Where it breaks: the V₀ hypothesis is a periodicity test in disguise (PROVED)

This is the build's main finding. Look at what the hypothesis "V₀ is spanned by vectors below 8^L" actually asks.

> **Lemma (PROVED).** If the window sums g₀, …, g_L are linearly independent (equivalently, the m × (L + 1) window matrix of the word has full rank L + 1), then g₀ is **not** in the span of the V₀ constraints {9g_(i−1) − 8g_i}.
>
> *Proof.* Suppose g₀ = Σ β_i(9g_(i−1) − 8g_i). Match coefficients using independence. The g_L coefficient gives β_L = 0. Then g_i for i = L−1 down to 1 gives 9β_(i+1) = 8β_i, so every β is 0. But the g₀ coefficient needs 9β₁ = 1. Contradiction. ∎
>
> **Consequence.** So g₀ isn't identically 0 on V₀, and some V₀ vector has g₀ ≠ 0. By fact 2 that vector has ‖q‖₁ ≥ 9^L. Every basis of V₀ must contain one such vector. **Full-rank windows ⇒ the V₀ hypothesis fails, for every machine and every N, positive or not.**

So the collapse in fact 4 can only switch on for words whose windows are rank-deficient, and that's already the recurrence it was supposed to *prove*. The chain of implications is really: (V₀ short) ⇒ (window rank-deficient) ⇒ (word satisfies a linear recurrence over [1, m + L]). Positivity then adds "and the L-windows are distinct". For a {0,1} word, satisfying a fixed linear recurrence at every scale is the eventually-periodic / rational-series condition. That's the hull lemma, Lock 5a's archived open sentence (Key 6.1, Builds 511/515), arriving by a new road.

What the package *does* prove cleanly is the periodic case: a word with rank-deficient windows and repeated L-windows, like any periodic word once m + 1 exceeds the period, can't be the word of a positive run whenever V₀ is short and b\* beats H\*. That reproves the old "no eternal positive run on a periodic word" floor (447) through the W-chart. B32P's all-ones word is exactly that case, and it survives only because its W never moves.

## 5. E1: the archive minimizers, K = 20..72 (COMPUTER-ASSISTED)

All 53 record minimizers from 508/511/544. For each one, every (m, L) with m + L + 1 within its run: that's 1,128 to 1,233 pairs with a nonzero kernel per deep record, and **536,739 reduced kernel vectors in all. The identity 9^L Λ̃ = 8^L S_L holds on every one of them** (`raw/E1.txt`).

**The quotient window is provably empty on every record.** Over every record and every (m, L) with a nonzero kernel, the largest H\* is 2^(−4.15) < 1/16. That's checked directly in exact integers, 8^(m+L+1) < (N + 9)·9^m, with no basis reduction involved. No nonzero integer vector can beat that, so μ_(∉H₀) < H\* is impossible on every record. The reduced bases agree: the best margin log₂(H\*/μ) over all records is −5.15, and on the deep records it sits at −44 to −59.

**Why (PROVED arithmetic).** A forced zero needs 8^(m+L+1) > (N + 9)·9^m. A nonzero kernel needs about L ≤ m, so m ≥ (S − 1)/2 where S = m + L + 1. Together they need S > (log₂(N + 10) − log₂9/2)/1.415, where 1.415 = 3 − log₂9/2. But the run only gives S ≤ F − 1. So the window opens only for a start that free-runs at **fewer than about 1.415 bits per step**. The ladder sits at about 2 (log₂ m_K ≥ 1.955K on 56..72), and the gate count (515) finds nothing below 1.5 at all. **The finite-run version of the attack lives exactly in the empty region.**

## 6. E2: long words to m = 250 (COMPUTER-ASSISTED)

There are 200 words: fair coins, balanced words (irrational-slope rotation), the bit-parity word, the pair-parity word and the folding word. Each has m ∈ {50, 100, 150, 250} and θ ∈ {0.06, 0.08, 0.10, 0.15, 0.20}, with two of each. Every kernel was certified exact. `raw/E2.txt` has the full table; here's the shape.

**max_s ‖q^(s)‖₁ against 8^L (and 9^L).** On all **196 full-rank-window words, the V₀ basis has exactly one long vector, and it sits just above 9^L.** Here log₂(q_max) − L·log₂9 is the excess:

| family | m = 50 | m = 100 | m = 150 | m = 250 | 2nd-longest (log₂), all m |
|---|---|---|---|---|---|
| coin | +0.3..+0.4 | +0.4..+1.1 | +0.4..+1.3 | +0.9..+1.4 | 2.0..6.9 |
| pair-parity | +0.4..+0.5 | +0.4..+1.0 | +0.5..+1.4 | +0.8..+1.6 | 2.3..6.9 |
| folding | +0.5..+1.1 | +0.5..+2.0 | +1.0..+2.4 | +1.4..+3.0 | 2.3..5.5 |
| bit-parity | +0.6..+1.7 | +0.6..+3.9 | +1.6..+4.9 | +2.9..+6.8 | 2.6..10.7 |
| balanced | +0.6..+1.1 | +1.3..+3.1 | +2.6..+4.2 | +2.9..+6.3 | 2.3..9.9 |

- So max‖q‖₁/8^L grows like (9/8)^L times a small factor, exactly as the lemma forces. Everything else in V₀ is tiny: the second-longest basis vector stays below 2^11, and below 8^L on 196/196.
- The 4 words with **rank-deficient** windows are all balanced words whose slope fell near a short rational. For them q_max is 2^27 to 2^94 *below* 9^L. They're the only words where the V₀ hypothesis holds (4/200), and the lemma says that's the only way it can.

**μ_(∉H₀) against H\*(m, L, N = 18)** (N = 18 is the smallest positive N):

- On the structured words μ = 2 (or 1). They repeat an L-window, and the difference of two unit vectors is in K and outside H₀.
- On coin words μ is 2^1.6 to 2^6, growing slowly with L. That's essentially the pigeonhole vector.
- H\*(N = 18) is 2^(3L − 0.17m − 4.75), from 2^(−1.2) up to 2^105.8. **μ < H\* holds on 160/200 words.** So the quotient half of the hypothesis is easy whenever θ clears θ₀ by a little, and it's the V₀ half that can never be met on a full-rank word.

## 7. The counterfeit-twin gauntlet (COMPUTER-ASSISTED)

| control | what happens | verdict |
|---|---|---|
| **C4: B32P ghost y = 7** (m up to 200, L up to 30) | identity exact, Λ̃ = 0 on every kernel vector, V₀ spanned by vectors of ℓ₁ = 2, window rank 1, windows all equal | passes the collapse with W constant: legal for a ghost, illegal for a climbing positive start |
| **C3: ghosts y = −9 and y = −5** | the same (window rank 1 and 0) | the same |
| **C2: TWIN98** (positive, eternal, strictly increasing; seeds 4, 98, 2^20 + 3) | identity and divisibility exact on every kernel vector. Windows full rank, and windows distinct at m ≥ 80. Λ̃ ≠ 0 on exactly one long direction (2^55 at m = 200, L = 30), and V₀ carries a vector at 2^94.6 ≥ 9^30/4 | **the lethal test, and it's consistent.** A positive eternal climbing orbit doesn't break the theorem, because its lattice is skewed in exactly the way the section 4 lemma predicts |
| **B₅,₂** (U = 17y + 5, 8U′ = 25U − 68ε; best start below 2^22 runs 11) | identity and divisibility exact | same algebra with 25 in place of 9 |
| C1 (4/2 relay), 5x+1 | no {0,1} W-relay of this shape | scored by the harness selftest |

TWIN98 is the control that matters. It's a positive eternal orbit that strictly climbs, which is exactly what an eternal positive B₃,₂ start would look like in this chart. The theorem doesn't contradict it, and the reason is the section 4 lemma: TWIN98's windows are full rank, so its V₀ is forced long, and the collapse never switches on. **Any proof of Lock 5a through this functional has to explain why B₃,₂'s word can't do what TWIN98's word does.** That's a statement about the word, not the run.

---

## Status ledger

| claim | tag |
|---|---|
| W-chart equivalence, the {0, 7} mod 8 survival rule, the last-step formula, strict climb from W₀ ≥ 2; ghosts constant | PROVED + checked on 206,000 starts |
| 8^L divides Λ̃(b) on every finite run of length ≥ m + L + 2; size bounds; crossover at θ₀ = 0.056643 | PROVED + 1,409 / 536,739 vectors |
| H₀ factorization, W₀-elimination, ‖q‖₁ ≥ 9^L for g₀ ≠ 0 on V₀, ‖b‖_∞ ≥ 8 on H₀, pigeonhole b\* | PROVED + exhaustive / sampled checks |
| Collapse: V₀ short and one short b\* ⇒ window representation + recurrence with C(9/8) = 1; distinct windows on positive runs | PROVED |
| **Full-rank windows ⇒ V₀ has a vector of ℓ₁ ≥ 9^L (the collapse's premise fails)** | **PROVED** + 196/196 long words, 60/60 random words |
| Records K = 20..72: H\* < 2^(−4.15) on every pair with a kernel, so the quotient window is empty | COMPUTER-ASSISTED (exact integers) |
| Long words: one V₀ direction at 9^L·2^(0.3..6.8), the rest below 2^11; μ < H\*(18) on 160/200 | COMPUTER-ASSISTED |
| Gauntlet: C4/C3 pass via constant W; TWIN98 consistent via the forced skew | COMPUTER-ASSISTED |
| Lock 5a | **OPEN.** The collapse reduces it to "an eternal positive word has rank-deficient windows at every scale", which is the hull lemma |

**Score: strict 5/7, workshop 6/7, unchanged.**

## What I'd weld next

- **The long direction is explicit.** It's the V₀ vector with g₀ ≠ 0, and it's essentially forced to be the (9/8)-geometric combination of the window sums. That makes the two-place functional a clean *detector*: on any word, Λ̃ restricted to K is zero on everything short and nonzero on one computable direction. The live question is whether that direction's Λ̃ value, which does depend on W₀, can be pinned by positivity. On TWIN98 it's nonzero and nothing breaks, so whatever pins it on B₃,₂ has to use the {0, 7} mod 8 gate, which TWIN98 doesn't have.
- **The 1.415-bits-per-step window** is a new crisp number. A finite-run version of any two-place argument only bites on starts that free-run at under 3 − log₂9/2 bits per step. Pairing that with the 515 gate count (nothing below 1.5) would turn "the attack is vacant on finite runs" into a full theorem, if the gate count ever becomes one.
