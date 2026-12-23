# Build 631: the joint (top digit, weight) window operator on strata 1 and 2, and the k = 6 tail crossover (Lock 5b capstone)

**Short version.** 601 ended on one concrete question: put the k-step machinery on the joint law of (top digit, weight) inside the two shallow single-start waves, and see whether it contracts. This build ran that question all the way down, and the answer is a clean wall with an unexpected crack in it.

- **The tail crossover drops below one half (PROVED given exact tables).** Exact k = 6 block multipliers over all 2^33 = 8,589,934,592 window states give **θ\*_6 = 0.49341** on B₃,₂ (0.39155 on B32P). So a proportional cut at d/2 already has an exponentially vanishing tail, and every stratum it keeps runs at least d/2 − 1 wave steps. The k = 1..5 tables match 601 bit for bit.
- **The one-digit wall is real for k ≤ 6, and it dies at exactly k = 7 (PROVED).** A window state whose 2^k leaves all land on one top digit has E_k = 7, the maximum. An exact backward lifting shows such states exist on B₃,₂ for k = 1..6 (64, 440, 2,736, 15,408, 64,944, 51,896 of them) and for **no k ≥ 7**. On B32P they die already at k = 3.
- **They're reachable inside each stratum (PROVED by explicit words).** For every k = 1..6, a switch word that starts with the stratum-1 switch (and another with the stratum-2 switch) lands on a one-digit window. The longest words have 262,139 switches. Every one is re-walked with exact integers, leaf by leaf.
- **The crack doesn't help (COMPUTER-ASSISTED).** Past k = 7 there's no exact 7 any more, but the worst window stays at **E_k ≥ 6.9997 through k = 10**. Worst-case window energy is also PROVED non-increasing in k, so it can never get worse, but it isn't getting meaningfully better either. And here's the clincher: the worst-case window ranks the machines **backwards**. B32P, the ghost machine whose stratum-1 energy sits at 3.8–5.8 forever, has *better* worst windows (6.68 at k = 9) than B₃,₂, whose real stratum-1 energy is 3·10⁻⁴.

That's **No-Go Wall #9 (Atlas I.11 candidate): the finite-memory carry-truncation wall on fixed strata.** No operator that only reads the carry mod 8^(k+1) and the clock can prove E(1 | d) → 0 or E(2 | d) → 0. A proof has to read where the mass sits in the full base-9 register, and that register grows with d.

No 6/7 claim. Lock 5b is still OPEN, and the Key 7.x strict score stays 5/7. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `capstone5b_631/`. Read-only deps:
- `twocopy601/` (the k ≤ 5 tables, `kstep601.c`)
- `borrowweld595/` (the corner tables `corner_B32_D37.txt.gz`, `corner_B32P_D37.txt.gz`)
- `carrytransducer562/` and `bibase563/` (the all-q = 1 window witnesses and their full-cube reachability)
- `reposync411/`, `harness294/`, `key74arena629/`

Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. C was compiled and run only in `/tmp/b631_w` (deleted at the gate). Nothing was committed.

| file | what it does |
|---|---|
| `scripts/kstep631.c` | Exact k = 1..6 block multipliers by backward DP with one-step lookahead, one clock column at a time (54 s and 65 s on 4 threads). |
| `scripts/joint631.c` | The joint window operator on every state: the set of end digits (mask mode) or the exact weight vector v_k(q) (energy mode). |
| `scripts/onedigit631.py` | Exact backward lifting of the one-digit window states, k = 1 up to the first empty level. |
| `scripts/witness631.py` | Seeded search for in-stratum switch words that land on a one-digit window, with an exact leaf re-walk. |
| `scripts/reach631.c` | Every word of stratum 1 or 2 to depth 33: which carry residues mod 8^m get reached. |
| `scripts/energy631.py` | The monotone-theorem check and the exact backward beam past the one-digit wall. |
| `scripts/p631.py` | All analysis. Writes `raw/A.*` and `raw/B.*`. |
| `scripts/verify631.py` | Fresh-code verifier with planted faults. Writes `raw/verify.txt`. |
| `raw/kstep_c6.txt` | M_k, m_k and their argmax / argmin states, both machines, k = 1..6. |
| `raw/onedigit_*.json`, `raw/witness_k*_s*.json`, `raw/reach_*.txt`, `raw/energy_*.txt`, `raw/beam_*.json` | The raw runs. |

---

## A. The k = 6 block multipliers (COMPUTER-ASSISTED, exact)

The setup is 601's. After the first switch a corner's weight is x^c(s0) times a product of step factors x^pop(Q), with x = 16/49. A block of k steps starting from carry B and clock c = 9^s is priced by summing x^(Σ pop Q) over its 2^k switch strings. That number depends only on (B mod 8^k, c mod 8^k). M_k and m_k are the max and min over every state.

At k = 6 there are 262,144 carries and 32,768 clocks, so 2^33 states. Walking 64 leaves for each one is wasteful. Instead the DP takes one step and looks the rest up in the level below:

  N_k(B, c) = Σ_e 16^p · 49^(3−p) · N_(k−1)(B′, 9c),  N_0 = 1,

where N_k = value · 49^(3k) is an exact integer (u128 is enough, since 49^18 < 2^113). One clock column at a time, every level's table is tiny.

| machine | k | M_k^(1/k) | m_k^(1/k) | θ\*_k | kept strata run at least |
|---|---|---|---|---|---|
| B₃,₂ | 5 | 1.220102 | 0.176344 | 0.54384 | 0.456·d − 1 steps |
| B₃,₂ | **6** | **1.187444** | **0.208111** | **0.49341** | **0.507·d − 1 steps** |
| B32P | 5 | 1.081472 | 0.269773 | 0.40410 | 0.596·d − 1 steps |
| B32P | 6 | 1.072702 | 0.280272 | 0.39155 | 0.608·d − 1 steps |

Here's how it was checked:

- k = 1..5 come out of the same run and match `twocopy601/raw/kstep_c.txt` bit for bit, numerators and argmax / argmin states, on both machines.
- At k = 6, the argmax and argmin states were re-walked over all 64 leaves by fresh big-integer code. 500 random states sit inside [m_6, M_6]. Four full clock columns (262,144 carries each) were rebuilt by an independent Python DP, and the argmax / argmin columns hit M_6 / m_6 exactly.

The argmax is again B = 8^6 − 1, the all-7 register the first switch writes. The heavy start of every wave still can't last, and k = 6 is the first block length where that pushes the crossover under one half.

The theorem's inequalities hold exactly against 595's tables at every d = 10..37 with k = 6 blocks at θ = 1/2. That covers every stratum weight under its block bound, Z_d over its lower bound, and the tail share under the bound. The bound decays like exp(−0.0233·d) at θ = 1/2, which is slow because θ\*_6 sits so close to 1/2. At the depths we have it's still loose: the exact tail is 3.6·10⁻²² at d = 37, against a bound above 1. It's a valid all-d statement, not yet a sharp one.

## B1. Reachability inside one stratum

**The residue count (COMPUTER-ASSISTED, d ≤ 33).** Stratum 1 forces e_1 = 1, so it starts from the register B_2 = 8 = (8)_9. Stratum 2 forces e_1 = 0, e_2 = 1, so it starts from B_3 = 71 = (7, 8)_9. Every word of each stratum was walked to depth 33 with exact u128 carries. For each depth, the run marks which residues B_d mod 8^m get hit.

| m | B₃,₂ s0 = 1 | B₃,₂ s0 = 2 | B32P s0 = 1 | B32P s0 = 2 |
|---|---|---|---|---|
| 2 | d = 10 | 11 | 11 | 11 |
| 4 | 18 | 18 | 18 | 19 |
| 6 | 24 | 25 | 24 | 25 |
| 8 | 31 | 31 | 30 | 32 |

Each entry is the first depth where **all** 8^m residues are reached. Every one of them stays fully reached at every later depth up to 33. So each stratum surjects onto Z/8^m from about d = 3m + 7 on. A stratum is just the whole cube with one or two columns spent, and the forced switch costs nothing 2-adically.

The all-d version ("for every m, every large d") is **OPEN**. The obvious induction loses one octal digit per step, because the new top digit of B mod 8^m is set by a digit the smaller register can't see. So a finite table can't close it.

**The witnesses that matter (PROVED by explicit words).** The B2 operator doesn't need all residues. It needs the bad window states, and those it gets. For each k = 1..6 and each stratum there's an explicit switch word whose window at step s is one-digit:

| k | window step s | clock 9^s mod 8^(k+1) | stratum 1: carry, digit | stratum 2: carry, digit |
|---|---|---|---|---|
| 1 | 8 | 1 | 3 → q = 4 | 20 → q = 1 |
| 2 | 64 | 1 | 355 → 6 | 483 → 4 |
| 3 | 510 | 2,225 | 1,742 → 7 | 3,797 → 1 |
| 4 | 4,093 | 23,913 | 32,727 → 1 | 17,810 → 7 |
| 5 | 32,764 | 133,729 | 223,986 → 1 | 133,198 → 4 |
| 6 | 262,140 | 1,444,449 | 1,260,039 → 3 | 1,042,347 → 7 |

The search walks one random in-stratum prefix with exact integers to step s − 40. Then it tries cheap random 39-bit suffixes, tracked mod 8^(40+k+1), and the winning word is re-walked in full. The k = 6 search needed 41 suffixes in stratum 1 and 5 in stratum 2. The one-digit states live on very few clocks (one clock mod 8^7 at k = 6), so their first depth is the clock's full period minus 2 or 4. That's why the words are long.

## B2. The joint (top digit, weight) window operator

For a window state (B mod 8^(k+1), clock P mod 8^(k+1)), the k-step joint vector is v_k(q) = Σ over the leaves ending at top digit q of x^(Σ pop Q). Its energy is E_k = 8·Σ (v_k(q)/W_k)² − 1, which sits in [0, 7]. E_k = 7 exactly when every leaf lands on one digit.

**The lifting theorem (PROVED).** A window of length k is the union of its two children's windows of length k − 1. So all of its leaves land on q **if and only if** both children's leaves all land on q. That gives an exact backward recursion. Solve 9B + e + P·Q = 8B′ (mod 8^(k+1)) for B and the clock lift, and keep the parents whose other child agrees. Once a level is empty, every longer level is empty.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| B₃,₂ one-digit states | 64 | 440 | 2,736 | 15,408 | 64,944 | 51,896 | **0** |
| B32P one-digit states | 64 | 168 | **0** | | | | |

These are exact for every k, with nothing sampled. The C kernel's mask mode, run over every one of the 8.6·10⁹ states at k = 5, gives the same counts. 562's q = 1 counts (8, 55, 342) reappear as one eighth of each B₃,₂ row. The counts come out exactly equal across the eight digits at every k. **So 562's "envelope stuck at exactly 1" holds for k ≤ 6 and is false for every k ≥ 7.**

**The monotone theorem (PROVED).** The parent's normalized law is a convex combination of its two children's laws, and 8·Σ P² − 1 is convex. So E_k(parent) ≤ max(E_(k−1)(child 0), E_(k−1)(child 1)), and max E_k never increases with k. It was checked on 900 random states per machine, with 0 violations.

**Past the wall (COMPUTER-ASSISTED, exact).** Exhaustive max and min over every state for k ≤ 5:

| k | B₃,₂ max E_k | B₃,₂ min E_k | B32P max E_k | B32P min E_k |
|---|---|---|---|---|
| 3 | 7 | 0.123 | 6.955 | 0.059 |
| 4 | 7 | **0 exactly** | 6.941 | **0 exactly** |
| 5 | 7 | 0 exactly | 6.928 | 2.8·10⁻⁵ |

The extremes were re-walked leaf by leaf with exact integers. From k = 4 on there are windows with a perfectly uniform top digit.

For k ≥ 7 on B₃,₂ an exhaustive sweep is out of reach (8^8 carries times 2^21 clocks). An exact backward beam climbs from the one-digit states through their parents instead. Every window is walked leaf by leaf, and the best 24 are kept per level:

| k | 7 | 8 | 9 | 10 |
|---|---|---|---|---|
| B₃,₂ worst window found | 6.9999996 | 6.999869 | 6.999827 | 6.999773 |
| B32P worst window found | 6.7016 | 6.6939 | 6.6759 | — |

These are explicit states, so they're lower bounds on max E_k. By the monotone theorem they also bound max E_j for every j ≤ k.

### Case 1 vs Case 2: what the operator says

**Case 1, contraction, fails.** In the worst case, restricting to reachable states doesn't help at k ≤ 6: the one-digit states are reachable inside both strata. Past k = 6 the exact 7 disappears, but the worst-case window stays within 2.3·10⁻⁴ of 7 through k = 10. There's no multi-block decay to bank.

**Case 2 holds in the sharpened form:**

> **No-Go Wall #9: the finite-memory carry-truncation wall on fixed strata.**
> (i) For every k ≤ 6 there are switch words inside stratum 1, and inside stratum 2, whose window state (B_s mod 8^(k+1), 9^s mod 8^(k+1)) sends all 2^k leaves to one top digit, so E_k = 7 there (PROVED, explicit words).
> (ii) For every k ≥ 7 no window state does that (PROVED, exact lifting), but the worst window energy over all states is non-increasing in k (PROVED) and is at least 6.9997 at every k ≤ 10 (COMPUTER-ASSISTED, explicit states).
> (iii) On these windows the worst case ranks the machines backwards: B32P's worst windows (6.68 at k = 9) are better mixed than B₃,₂'s, while B32P's true stratum-1 energy never falls below 3.8 and B₃,₂'s is 3.2·10⁻⁴ at d = 37 (COMPUTER-ASSISTED).

**Why this forces the full register.** E(1 | d) is a mixture of window laws: the law at depth d is the mass-weighted average, over the window states the stratum sits on at depth d − k, of their k-step laws. An argument that only reads the window state has to bound the mixture by its worst ingredient that's reachable.

- By (i), that worst ingredient is exactly 7 for k ≤ 6, at depths where the stratum really does sit on it.
- By (ii), it stays above 6.9997 through k = 10, and a bound like that can't move with d at all.
- By (iii), even the ranking is wrong, so no tuning of the window helps.

So the decay that the tables show (E(1 | d) from 0.24 at d = 12 to 3.2·10⁻⁴ at d = 37) lives in the **weights**: how little mass the bad windows carry. Those weights are set by the part of the register a window never reads, the d − 1 base-9 columns above 8^(k+1). That's full-register dispersion, and it's the only door left.

## B3. The character split of E(1 | d) and E(2 | d) (MEASURED, exact per depth)

E = Σ over the seven nonzero characters h of |P̂(h)|². It splits into three rational groups:
- the odd characters {1, 3, 5, 7}: 4·Σ_q P_q(P_q − P_(q+4));
- h = 4, the parity of q: (Σ_q (−1)^q P_q)²;
- the pair {2, 6}: 2·Σ P_q P_q′ cos(π(q − q′)/2).

The identity (odd + h = 4 + {2, 6} = E) is checked exactly at every d = 2..37 for E(1 | d), E(2 | d), E(3 | d) and E_d, on both machines.

| | mean share, d = 16..37: odd | h = 4 | {2, 6} | ln-slope per column (total) |
|---|---|---|---|---|
| B₃,₂ E(1 \| d) | 0.619 | 0.135 | 0.246 | −0.232 (×0.79 per column) |
| B₃,₂ E(2 \| d) | 0.557 | 0.108 | 0.335 | −0.180 (×0.84 per column) |
| B32P E(1 \| d) | 0.570 | 0.142 | 0.288 | −0.002 (flat) |
| reference: a single spike, or a bias spread evenly over all 7 characters | 4/7 = 0.571 | 1/7 = 0.143 | 2/7 = 0.286 | |

On B₃,₂ the per-group slopes over d = 16..37 are −0.26 (odd), −0.31 (h = 4) and −0.18 ({2, 6}) for E(1 | d). So the decay is broad, not carried by one family. The {2, 6} pair decays slowest, and it's the biggest piece at d = 34 and d = 37. The odd characters are the biggest piece at 17 of the 22 depths.

The answer to "do the odd characters or the parity govern the decay, and does that separate the machines?" is no. The shares are just the head-count of characters, 4 : 1 : 2. B32P sits on that profile to two digits at every depth, because its law is one frozen spike. B₃,₂ wanders around the same profile while the total decays. What separates the machines is the **size** of the bias, not its character shape. That's the same lesson as B2: the separating information is in the weights, not in any finite-memory shape.

## Where it broke

The hope was a genuine contraction: a joint (digit, weight) operator that, restricted to what stratum 1 and stratum 2 can actually reach, pushes the window energy below 7 and keeps pushing.

Half of that came true, and it's new. The exact all-one-digit states, the thing 562 used to pin the envelope at 1, **stop existing at k = 7**, and the worst window can only get better with k. But "better" means 6.9997 at k = 10. Meanwhile the B32P control shows the worst window isn't even measuring the right thing. A bounded-memory worst-case operator is the wrong instrument for Lock 5b.

What did move is the tail: θ\*_6 = 0.49341 puts the proportional cut under d/2.

## Honest tag table

| claim | status |
|---|---|
| k = 6 block multipliers M_6, m_6, both machines; k ≤ 5 identical to 601 | COMPUTER-ASSISTED (exact u128; independent Python leaf walks and column DPs) |
| θ\*_6 = 0.49341 (B₃,₂), 0.39155 (B32P); tail bound at θ = 1/2 holds against the tables, d = 10..37 | PROVED given the tables |
| strata 1 and 2 reach every residue mod 8^m from d ≈ 3m + 7 on, m ≤ 8 | COMPUTER-ASSISTED (d ≤ 33) |
| strata 1 and 2 surject onto Z/8^m for every m at every large d | OPEN |
| one-digit window states reachable inside stratum 1 and inside stratum 2, k = 1..6 | PROVED (explicit words, exact re-walk) |
| lifting theorem; monotone theorem (max E_k non-increasing) | PROVED |
| one-digit states exist exactly for k ≤ 6 (B₃,₂) and k ≤ 2 (B32P) | PROVED (exact lifting) + COMPUTER-ASSISTED counts |
| max E_k ≥ 6.9997 for k ≤ 10 (B₃,₂); B32P worst windows lower | COMPUTER-ASSISTED (explicit exact states) |
| No-Go Wall #9 (finite-memory carry-truncation wall on fixed strata), as stated in B2 | PROVED for (i), (ii) exactness and monotonicity; COMPUTER-ASSISTED for the 6.9997 floor and (iii) |
| E(1 \| d), E(2 \| d) character split; no character family governs the decay | MEASURED (exact per depth) |
| a bound on E(1 \| d), E(2 \| d) that decays with d | OPEN |
| Key 7.x strict score | stays 5/7 |

## Next weld

The window has told us all it can. Its worst case is pinned near 7, and its exact 7 dies at k = 7. The next object has to carry weight information from above the window. The concrete candidate is the pair (window state, the real-place position of the carry u = B/9^(d−1)). 563 measured that the past and future registers decouple as d grows. A proof would need that decoupling as an inequality: a bound on how much ρ²-mass can sit on a near-one-digit window, in terms of the register columns above it.
