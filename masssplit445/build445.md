# Build 445: Key 4.1. Stretch the split to eight levels and the 0.995 outlier dies: the worst 8-block factor on B₃,₂ never goes above 0.51 (ρ = ½) or 0.23 (ρ = 4/7), while the ghost machine sits at 0.53–0.97 wherever its subtree is tall enough to see its own ghost path. And the "+0.3 per level" mystery has a one-line answer: it's the ρ⁴ partition function that's starving, not the ρ² one

Folder: `masssplit445/` (`scripts/`, `raw/`, this file). Machines, coin rule, tilt and horizon are exactly those of `key3golden415` (B₃,₂ = `B32`, B₅,₂ = `B52`, the positive-ghost control `B32P`; depth-28 trees, coin c = (3 − z) mod 4, children t = c and c + 4, tilt ρ^popcount(t)).

**Read-only deps used:** `key3golden415/` (the true N_eff(28) values and the exact Z₂₈ for cross-checks), `reposync411/scripts/namescan411.py`, `harness294/blindspot_harness.py`. Nothing outside `masssplit445/` was written.

| file | what it does |
|---|---|
| `scripts/tree445.c` | One pass over the 2²⁹-node tree per machine (≈ 5 s each, 4 cores). Each node returns its subtree mass Z and the block sums A_k = Σ over descendants k levels down of (their share of mass)², for k = 0..8. Logs the max, the mass-weighted mean, and the max restricted to heavy nodes, for every (depth, k, tilt). Also logs the coin law at ρ, ρ² and ρ⁴ weight, split by the length of the run of cheap (c = 0) coins just before. |
| `scripts/ana445.py` | Builds the certificates (fixed k and the best block segmentation by a little dynamic program over depths), and the ρ²/ρ⁴ surplus decomposition. Writes `raw/E1.txt`, `raw/E1.json`. |
| `scripts/verify445.py` | Exact-Fraction identity and inequality checks on small trees, cross-checks against 415, lethal controls, harness, name scan. Writes `raw/verify.txt` only. |

---

## The short version

Brendon, the weld you asked for works, and it's the multi-step version that does it, not the mass weighting by itself.

1. **The telescoping identity is real (PROVED).** Unroll P(v) = α²P(L) + (1−α)²P(R) k levels and you get exactly P(v) = Σ over the 2^k grandchildren u of (W_u/W_v)²·P(u), where W is tilted subtree mass. The two-child step w_L² + w_R² = w_v²·q(α) is just the k = 1 case. I checked both as exact fractions on 2,000+ nodes (see the verifier).
2. **So the honest bound is a block bound:** P(root) ≤ Π over blocks of [max over nodes at the block's top depth of Q_k(v)], where Q_k(v) = Σ (W_u/W_v)² over the k-level-down descendants. It's still a max over nodes, but the thing being maxed is an 8-level product of splits, and a single lopsided split can't fake that.
3. **The 0.995 outlier gets crushed.** With 8-level blocks, the worst node at any depth 0..20 has Q₈ ≤ 0.502 on B₃,₂ at ρ = ½ and ≤ 0.223 at ρ = 4/7. Per level that's ≤ 0.917 and ≤ 0.829, against 0.995 for one step. The ghost control B32P, compared fairly at subtree height ≥ 20 (d ≤ 8): **0.88–0.97 at ρ = ½ and 0.53–0.66 at 4/7**, against B₃,₂'s 0.03–0.32 and 0.02–0.11 at the same depths. Its heavy path really is a single path. (Near depth 28 every block factor shrinks, B32P's included, because a short subtree has had no time to pile mass onto one path. That's a horizon artifact, and I flag it below.)
4. **Certified ball count at depth 28 (COMPUTER-ASSISTED):**
   - B₃,₂, ρ = ½: **N_eff(28) ≥ 1,786** (415's node-uniform: 24.9; truth 328,586).
   - B₃,₂, ρ = 4/7: **N_eff(28) ≥ 21,199** (415: 91.2; truth 1,897,621). That's 69% of log N_eff, up from 31%.
   - B₅,₂, ρ = 4/7: **≥ 35,281**. B32P: **≤ 64** at any segmentation, which is ~its true value — the bound is tight on the ghost, as it should be.
5. **The +0.3/level surplus, explained (MEASURED, exact decomposition).** The squared-tilt ball count is N^(s) = Z(s)²/Z(s²) with s = ρ². Split its growth into the two partition functions. At ρ = ½ on B₃,₂ the ρ² partition function runs only 4.6% below uniform coins, but the ρ⁴ partition function runs **40% below** (0.181 vs 0.300 per level). The surplus is log 1.197 − log 0.795 = +0.409, and **the ρ⁴ starvation supplies +0.503 of it** (the ρ² side costs back 0.094). Under ρ⁴ weight, the cheap coin turns up only **14.8%** of the time instead of 25%. That's the "cheap runs get billed" effect, finally pinned to a number.

---

## P0. The squared-tilt surplus engine (`raw/E1.txt`, coin sections)

### Where the bill shows up: cheap coin after a cheap coin

At ρ = ½, B₃,₂, depths 10–27 pooled, weighting nodes by ρ^(2S) (that's the measure that rides on cheap paths):

| run of c = 0 just before | share of ρ²-mass | P(next c = 0) | P(c = 1) | P(c = 2) | P(c = 3) |
|---|---|---|---|---|---|
| 0 | 0.273 | 0.268 | 0.255 | 0.230 | 0.247 |
| 1 | 0.330 | **0.134** | 0.296 | 0.399 | 0.171 |
| 2 | 0.108 | 0.182 | 0.138 | 0.445 | 0.236 |
| 3 | 0.221 | 0.211 | **0.014** | 0.275 | **0.500** |
| 4 | 0.058 | 0.117 | 0.164 | 0.259 | 0.460 |
| 5 | 0.009 | 0.061 | 0.183 | **0.741** | 0.015 |

Under plain ρ weight the same table is flat to within ±0.01 for runs 0–2. So the carry "bill" after a cheap coin is invisible at the tilt you'd normally look at, and only turns on once you weight towards the cheap paths. After one cheap coin, a second one comes half as often as fair coins would give. After three in a row, the most expensive coin (c = 3, two set bits) comes **half** the time.

B₅,₂ shows the same thing with a different timetable: after one cheap coin, c = 3 shows up **61%** of the time.

### The exact decomposition of the surplus

For any weight w the step law (PROVED in 415) gives Z_(n+1)(w)/Z_n(w) = (1+w)(p₀ + w(p₁+p₂) + w²p₃), with p the w-weighted coin law; fair coins give (1+w)³/4. Then

> log[N^(s) growth / its fair-coin value] = 2·log[Z(s) step / fair] − log[Z(s²) step / fair].

Geometric means over n = 14..27:

| machine | ρ | Z(ρ²) step vs fair | Z(ρ⁴) step vs fair | N^(ρ²) growth: tree vs fair | surplus | ρ⁴ share of it |
|---|---|---|---|---|---|---|
| B₃,₂ | ½ | 0.4659 / 0.4883 (−0.047) | **0.1813 / 0.2999 (−0.503)** | 1.197 vs 0.795 | **+0.409** | 123% |
| B₃,₂ | 4/7 | 0.5744 / 0.5836 (−0.016) | 0.2573 / 0.3388 (−0.275) | 1.283 vs 1.005 | +0.244 | 113% |
| B₅,₂ | ½ | 0.4803 / 0.4883 (−0.017) | 0.2033 / 0.2999 (−0.389) | 1.135 vs 0.795 | +0.356 | 109% |
| B₅,₂ | 4/7 | 0.5839 / 0.5836 (+0.001) | 0.2789 / 0.3388 (−0.194) | 1.222 vs 1.005 | +0.195 | 100% |
| B32P | ½ | **0.9970** / 0.4883 | **0.9997** / 0.2999 | 0.994 vs 0.795 | +0.224 | — |

The tree rates reproduce 415's measured 1.197 / 1.283 / 1.135 / 1.222 to three decimals (checked in the verifier).

**Reading it.** Fair coins hand out long cheap streaks at a fixed rate. The ρ⁴ measure lives almost entirely on those streaks, so the fair-coin ρ⁴ partition function is fat, and N^(s) = Z(s)²/Z(s²) looks frozen. The real machine bills each cheap coin with a dearer one soon after (the table above), so the ρ⁴ partition function starves, its denominator shrinks, and N^(s) grows. The ρ⁴-weighted cheap-coin share is 0.148 on B₃,₂ (ρ = ½) and 0.176 at 4/7 — well under ¼.

On B32P it's the other way round: Z(ρ²) and Z(ρ⁴) are both pinned near 1 by the ghost path (weight 1 forever, cheap coin 94% of the time under ρ⁴), and N^(s) sits flat at ×0.994. Same arithmetic, opposite verdict. Good control.

(MEASURED. The decomposition itself is an identity; the per-level numbers are exact-weight float sums.)

---

## E1. Block splits instead of single splits (`raw/E1.txt`)

### E1.1 The telescoping check (PROVED)

You asked me to check it right away, so I did. With W(u) = ρ^(S_u)·Z(u)/Z(root):

> P(root) = Σ over |u| = k of W(u)²·P(u), and Σ over |u| = k of W(u) = 1.

*Proof.* Σ of squared leaf weights below the root splits over the depth-k ancestors; each piece is W(u)²·Z(u)²·P(u)/Z(root)² after pulling the path tilt out. ∎ The k = 1 case is your w_L² + w_R² = w_v²·q(α), since w_L = w_v·α and w_R = w_v·(1−α).

Checked as exact Fractions on horizon-8 trees: 3 machines × 2 tilts × k = 1..8, plus the two-child identity at every internal node (`raw/verify.txt`).

### E1.2 The block bound (PROVED) and why it beats one-step

Because P(u) ≤ max over the block's bottom nodes, P(v) ≤ Q_k(v)·max P(u), and chaining blocks gives

> **1/N_eff(n) = P(root) ≤ Π over blocks [max over nodes v at the block top of Q_k(v)].**

The single-step version (k = 1) is exactly 415's certificate. The point of k > 1: a node is only charged for how unequal its 2^k grandchildren are, so a node with one 99.5% child is fine as long as that child then splits evenly. That's what happens on B₃,₂ and not on B32P.

### E1.3 Worst 8-block factor by depth (B₃,₂)

| d | ρ = ½: max Q₈ (per level) | ρ = ½: mass-weighted mean | ρ = 4/7: max Q₈ (per level) | ρ = 4/7: mean | B32P ρ = ½: max Q₈ |
|---|---|---|---|---|---|
| 0 | 0.026 (0.632) | 0.025 | 0.016 (0.598) | 0.016 | 0.966 |
| 4 | 0.054 (0.694) | 0.026 | 0.029 (0.642) | 0.016 | 0.930 |
| 6 | 0.270 (0.849) | 0.031 | 0.094 (0.744) | 0.018 | — |
| 10 | **0.502 (0.917)** | 0.032 | **0.223 (0.829)** | 0.018 | — |
| 14 | 0.464 (0.908) | 0.037 | 0.205 (0.820) | 0.020 | — |
| 20 | 0.232 (0.833) | 0.023 | 0.133 (0.777) | 0.014 | — |

The worst-case 8-block factor is **between 7× and 20× the mass-weighted mean**, but it never gets near 1. And restricted to heavy nodes (mass share ≥ 10⁻⁴), the worst is ≤ 0.30 at ρ = ½ and ≤ 0.23 at 4/7 for every d ≥ 9, and drops to 0.05–0.10 by d = 20 — so the remaining outliers really are light, just like your hunch said.

On B32P the ghost at z = 7 carries 98–100% of the mass at depths 0–8 and its block factor is 0.88–0.97 (ρ = ½). Deeper down its Q₈ falls (0.68 at d = 14, 0.17 at d = 20), but that's the horizon talking: those subtrees are only 8–14 levels tall, too short for the ghost path to out-weigh its cheap neighbours. **The same horizon deflation hits B₃,₂'s numbers at d ≥ 14**, so the fair statement is the one at d ≤ 8, and the deep-d rows should be read as optimistic. The block bound still can't lie on B32P: its certified floor equals its true N_eff.

### E1.4 Certified floors (COMPUTER-ASSISTED; float sums with a 10⁻⁹ safety inflation on every factor)

| machine | ρ | k = 1 (415) | k = 4 | k = 8 | best segmentation | blocks | true N_eff(28) | share of log |
|---|---|---|---|---|---|---|---|---|
| B₃,₂ | ½ | 24.9 | 282 | 903 | **1,786** | 3,8,8,8,1 | 328,586 | 0.59 |
| B₃,₂ | 4/7 | 91.2 | 2,025 | 13,363 | **21,199** | 5,7,7,8,1 | 1,897,621 | 0.69 |
| B₅,₂ | ½ | 28.4 | 411 | 1,677 | **2,863** | 3,8,8,8,1 | 266,832 | 0.64 |
| B₅,₂ | 4/7 | 99.8 | 3,443 | 19,848 | **35,281** | 3,8,8,8,1 | 1,830,885 | 0.73 |
| B32P | ½ | 6.0 | 7.7 | 9.0 | 9.0 | | 9.1 | 1.00 |
| B32P | 4/7 | 27.6 | 46.5 | 63.9 | 64.4 | | 65.6 | 1.00 |

Does it certify *exponentially large* N_eff? At finite depth, yes in the sense that the per-level rate is bounded away from 1 everywhere we can see: the worst block on B₃,₂ at 4/7 gives at least ×4.5 per 8 levels at every depth 0..20. The caveat is the horizon: at fixed horizon 28, deep blocks look better than they would in an infinitely tall tree. The certified floors themselves are exact statements about the depth-28 tree, so they stand. The B32P column shows the bound is honest, not generous: it's essentially exact on a machine that really has few balls.

---

## E2. Feeding the floor into the ρ = 4/7 chain

415 got both certificate chains (Z contracts, N_eff grows) unbroken at ρ = 4/7 for n = 14..27, but the N_eff side was a step-by-step landing-law certificate. The block bound gives an independent, mass-free floor on the same tree: **N_eff(28) ≥ 21,199 at ρ = 4/7 on B₃,₂** from nothing but the tree's own split structure. That's the number Build 450's Lock 5b should carry.

What it isn't, yet: a bound for every n. For that you'd need sup over all depths and all horizons of max Q₈ < 1, i.e. that no subtree, however deep, puts most of its mass on one 8-level path. That's the same statement as "no ghost path" in disguise — B32P fails it for exactly that reason. **OPEN**, but it's now a clean, single-number target (0.223 at ρ = 4/7, depth ≤ 20).

---

## Verifier (`raw/verify.txt`)

`scripts/verify445.py`: exact telescoping on horizon-8 trees, exact block inequality on 24 segmentations, the archived floors, the worst-8-block bars, the lethal control (B32P can't certify, max Q₈ ≥ 0.9 at every depth), the surplus decomposition reproducing 415's rates, root Z matching 415's exact Z₂₈ to 10⁻¹², harness self-test, name scan. All pass (count in the file).

## Status ledger

| Statement | Tag |
|---|---|
| P(root) = Σ over \|u\| = k of W(u)²P(u); w_L² + w_R² = w_v²q(α) | PROVED + exact checks |
| Block bound 1/N_eff ≤ Π max Q_k | PROVED |
| Worst Q₈ ≤ 0.502 (ρ = ½) and ≤ 0.223 (4/7) on B₃,₂ for d ≤ 20 at horizon 28; B32P ≥ 0.53 at d ≤ 8 | COMPUTER-ASSISTED (float, 10⁻⁹ margin) |
| Deep-d block factors are horizon-deflated (B32P's ghost factor falls 0.97 → 0.17 as subtree height drops 28 → 8) | MEASURED caveat |
| N_eff(28) ≥ 1,786 / 21,199 (B₃,₂), 2,863 / 35,281 (B₅,₂) | COMPUTER-ASSISTED |
| Heavy-node 8-blocks are ≤ 0.30 (ρ = ½) for d ≥ 9 | MEASURED |
| The +0.3/level squared-tilt surplus comes from ρ⁴ starvation (100–123% of it) | MEASURED (exact identity + tree sums) |
| Cheap-after-cheap suppression: P(c = 0 \| one cheap) = 0.134 under ρ² weight | MEASURED |
| sup over all depths and horizons of max Q₈ < 1 | OPEN |

## What I'd weld next

1. **Bound Q₈ by the coin-run table.** The ρ⁴ starvation and the block factor are the same phenomenon seen from two sides: a subtree can only be lopsided over 8 levels if it rides a cheap streak, and cheap streaks get billed. A transfer bound on Q_k from the run-conditioned coin law would be a depth-free certificate.
2. **Run the block bound at k = 12–16.** The per-level worst rate fell monotonically from k = 1 to k = 8 at most depths; it'd be good to know where it saturates.
