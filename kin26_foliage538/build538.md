# Build 538: the kin-wall bound stays at a third of the budget all the way to t = 26, and 15x+1's foliage runs on a supercritical lineage chain

**Folder:** `kin26_foliage538/`. **Read-only deps:** `kinlattice498/` (the definitions, the j ≤ 18 tables and the E2 tree, used for regression), `beta5merge443/` (U(t) to t = 32), `beta5proof469/` (A\* = 0.8465 and the load-square count B469), `fixtree434/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/kin538.c` | P0/E1: exact slot simulation (unsigned 128-bit residues), the exact word-pair histogram W / W\*_{j,a}(p^k) for every j ≤ J (sort-and-merge per (a, k) cell, 4 threads), and the bound rows |
| `scripts/e2_538.py` | E2: 498's foliage tree, plus the parent-to-child state matrix along foliage splitters, its spectral radius, and the chain's prediction of the mean foliage size |
| `scripts/verify538.py` | 17 checks |

Runs:
- `kin538 5 26 26` took 407 s on 2 threads. Slots went to depth 27, where U = 107,208,247 residues, and the words went to j = 26 (2^26 of them).
- `kin538 7 24 24` took 71 s.
- `e2_538.py m 320 96 300 96 160` for m = 3, 7, 15, 31 took about 30–90 s each.

## P0: the C engine reproduces 498 exactly

On t ≤ 18 the C engine gives the same actual merges, word-pair bound and B469 as 498's Python at every t, for p = 5 and p = 7. Every one of 498's W / W\* cells for j ≤ 18 comes out identical. U(t) equals 443's counts at every t ≤ 27 (p = 5) and t ≤ 25 (p = 7). So the new numbers below are the old machine running further, not a different machine.

## E1: the bound, t = 19..26 (`raw/E1_kin_p5_T26_J26.txt`, `raw/E1_kin_p7_T24_J24.txt`)

The bound is still 498's theorem: M_t(k) ≤ Σ_j Σ_a m_{k−a}(t−j)·W\*_{j,a}(p^k), capped per slot by the trivial min(m_k, m_{k−1}). It is now evaluated exactly to t = 26.

**p = 5:**

| t | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---|---|---|---|---|---|---|---|
| actual merges M_t | 5,466 | 10,211 | 19,111 | 35,789 | 66,938 | 125,777 | 235,919 | 444,711 |
| word-pair bound | 10,937 | 22,103 | 39,505 | 86,225 | 147,487 | 300,111 | 573,848 | 1,074,351 |
| B469(t) | 31,150.1 | 59,245.5 | 111,654.8 | 233,158.5 | 411,985.3 | 835,777.1 | 1,569,148.7 | 3,012,466.4 |
| **bound / B469** | **0.351** | **0.373** | **0.354** | **0.370** | **0.358** | **0.359** | **0.366** | **0.357** |

**p = 7**, t = 19..24: bound/B469 = **0.466, 0.432, 0.395, 0.440, 0.437, 0.380**.

**Reading (COMPUTER-ASSISTED numbers, MEASURED trend).** For p = 5 the ratio sat at 0.32–0.38 for t = 10..18 (498). It now sits at **0.351–0.373 for t = 19..26**, with no drift. Eight more levels, a factor of 150 in the number of merges, and the bound is still about 2.3× under A\* = 0.8465.

The overcount (bound/actual) creeps from about 1.9 to about 2.4. That's the dedup loss 498 named: one value, several ancestries. It grows slowly, but the load-square budget grows faster, so the ratio that matters stays flat.

p = 7 is noisier (0.38–0.47) and also flat.

**The gap, re-priced.** 498 said t ≥ 32 needs W\* to j = 32 and slot loads to depth 32. This engine does j = 26 in about 7 minutes on 2 threads, and the cost doubles per j (2^j words, sorted once per cell). So **j = 32 is about 64 × 7 minutes ≈ 7.5 hours on 2 threads, or about 3.5 hours on 4**, with about 80 GB of word residues at 128 bits. That is too much memory for this box as written. A 64-bit residue path (5^33 > 2^64, so it needs the top cells split) or streaming the words by first-letter class would bring it in.

So **lim β₅ = 2 stays CONDITIONAL on bound/B(t) ≤ 0.8465 for t ≥ 32**. The evidence for the condition is now 17 consecutive levels at about 0.36.

## E2: is 15x+1's fat foliage a lineage effect? (`raw/E2_m{3,7,15,31}.{txt,json}`)

**The chain.** Take every foliage splitter (Y even) at depths 96..299. Give it the state s = (Y mod 16, m^U mod 16), which is 16 states for m = 7, 15, 31 and 32 for m = 3, and count how many of its two children are splitters, and in which state. That gives a mean matrix A[s][s′]. If foliage lineages had no memory beyond their current state, this multi-type chain would be the foliage: its spectral radius would be the growth per level, and v·A^(a−1)·1, with v the measured state mix of new roots, would predict the mean subtree size at age a.

**Results (3.5M to 11.3M parent splitters per m):**

| m | one-node mean (marginal) | **spectral radius ρ(A)** | lineage-free control ρ₀ | chain prediction, size at a = 128 | measured (498) |
|---|---|---|---|---|---|
| 3 | 0.99984 | **0.99726** | 1.00000 | 0.87 | 0.76 |
| 7 | 1.00305 | **0.99943** | 1.00000 | 1.38 | 1.50 |
| 15 | 1.00593 | **1.00379** | 1.00000 | **2.53** | **3.68** |
| 31 | 1.00576 | **1.00269** | 1.00000 | 2.26 | 1.80 |

1. **The order is the right one.** ρ is above 1 only for 15 and 31, below 1 for 7 and 3, and largest for 15. The 16-state lineage chain alone makes 15x+1's foliage **supercritical** (1.0038 per level) and 7x+1's subcritical (0.9994). That's the first mechanism in this sequence of builds that separates 15 from 7 in the right direction (MEASURED).
2. **The lethal control.** Keep every state's fertility but draw each child's state from the pooled child mix, so there is no lineage memory. The radius is then **exactly 1.00000** for all four m. That's the fair-coin balance 498 proved for the three-generation law, showing up again. So **every bit of the departure from 1 lives in which state follows which**, not in the one-node shares. That is exactly where 498's verdict pointed.
3. **How much of the excess it explains.** At age 128 the lineage-free chain predicts 1.27 for 15x+1, the state chain predicts 2.53, and the truth is 3.68. So one step of memory on the mod-16 state carries **about half** of the excess: (2.53 − 1.27)/(3.68 − 1.27) ≈ 0.52.
   - For 7x+1 the chain is right to within 0.12 (1.38 against 1.50).
   - For 31x+1 the chain overshoots (2.26 against 1.80). Its measured size bounces around (2.33 at a = 32, 1.88 at a = 64, 1.80 at a = 128), and 498's small-root noise is part of that.
   - The early ages match well: for 15x+1 the chain gives 1.59 at a = 4 (measured 1.59) and 1.66 at a = 16 (measured 1.92).

**Reading (HEURISTIC, with a clear next test).** The mod-16 state is a one-step memory. The other half of 15x+1's excess should be in longer memory: state at mod 32 or mod 64, or two-step transitions. The prediction is that refining the state (Y mod 32, m^U mod 32) moves the chain's a = 128 prediction from 2.53 toward 3.68 for 15, and leaves 7 near 1.5. That's cheap to run, at about four times the states.

## Verification

`python3 -I -B scripts/verify538.py` gives **17/17 PASS** (`raw/verify.txt`). It checks:
- that the C engine (recompiled in a temp dir) reproduces 498's rows and all W / W\* cells for j ≤ 18, for both p;
- U(t) against 443;
- that the bound is ≥ the actual merges at every t (a sanity check on a theorem);
- that every bound/B469 is under A\*;
- the E2 regression of the measured sizes against 498;
- the ρ ordering, the lethal control (ρ₀ = 1), and the 15-vs-7 prediction.

It also runs the harness selftest, the name scan and a .pyc check.

## Claim ledger

| claim | tag |
|---|---|
| C engine equals 498 (rows and every W / W\* cell for j ≤ 18; U(t) to 27) | COMPUTER-ASSISTED |
| word-pair bound / B469 = 0.351–0.373 for p = 5, t = 19..26; 0.38–0.47 for p = 7, t = 19..24 | COMPUTER-ASSISTED (exact counts) |
| the ratio stays flat | MEASURED |
| lim β₅ = 2 | CONDITIONAL on bound/B(t) ≤ 0.8465 for t ≥ 32 |
| j = 32 cost: about 3.5 h on 4 threads, memory-bound as written | MEASURED (extrapolated from j ≤ 26) |
| lineage chain radius ρ: 15 > 31 > 1 > 7 > 3 | MEASURED |
| without lineage memory ρ = 1 exactly for every m | COMPUTER-ASSISTED (matches the fair-coin balance) |
| one-step mod-16 memory explains about half of 15x+1's foliage excess | MEASURED |
| the rest is longer lineage memory | HEURISTIC |
