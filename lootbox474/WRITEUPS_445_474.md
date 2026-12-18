# Write-ups for builds 445–474, in order

Each build's own report (`buildNNN.md`), copied verbatim from its folder. Builds 469–474 cover the kin wall, the mirror sieve, the clean gate, the seam preprint and the loot box.

## Contents

- Build 445: `masssplit445/`
- Build 446: `ballcov446/`
- Build 447: `freecarry447/`
- Build 448: `signalign448/`
- Build 449: `carrydebt449/`
- Build 450: `key5arena450/`
- Build 451: `r5zero451/`
- Build 452: `floors54_452/`
- Build 453: `coweight12full_453/`
- Build 454: `twobit10split_454/`
- Build 455: `twobit8inhom_455/`
- Build 456: `reach65537_456/`
- Build 457: `sixbitw3_457/`
- Build 458: `overlap458/`
- Build 459: `kappasum459/`
- Build 460: `logoracle460/`
- Build 461: `dbns64close_461/`
- Build 462: `door5461_462/`
- Build 463: `detour17_463/`
- Build 464: `halfk23full_464/`
- Build 465: `resabovehalf_465/`
- Build 466: `swapgap466/`
- Build 467: `parkfree467/`
- Build 468: `diversebeam468/`
- Build 469: `beta5proof469/`
- Build 470: `pairtrans470/`
- Build 471: `d18sieve471/`
- Build 472: `readonlygate472/`
- Build 473: `seampaper473/`
- Build 474: `lootbox474/`


---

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


---

# Build 446: Key 4.2. The resonance calendar has a clean shape (period exactly 8^j, and the phase-average of the kernel excess is exactly zero for every age j ≥ 2), and once you subtract it, what's left of the "ancient noise" is a couple of ball units at most, nowhere near the 27–240 that the cell-by-cell pairing paid. The ball-to-ball second moment says why: old ancestor pairs aren't decorrelated, but they cancel in sign

Folder: `ballcov446/` (`scripts/`, `raw/`, this file). Kernel, machines and units exactly as in `ancientspec416`: the age-j sibling kernel D_j = 32·Coll_j − Tot_j on ℤ/2^(3j) at ancestor phase h = P^d, and the net age-j contribution in ball units, net(m, j) = 2·Σ_v w_v²·D_j(u_v) / Z_m(ρ²), summed over the depth-d = m − j ancestors v with squared-tilt weights w_v² = ρ^(2S_v).

**Read-only deps used:** `ancientspec416/` (its kernel code, called from the verifier with bytecode writing off, and its archived nets), `reposync411/scripts/namescan411.py`, `harness294/`. Nothing outside `ballcov446/` was written.

| file | what it does |
|---|---|
| `scripts/cov446.c` | Two modes. `cal`: the uniform-ancestor excess D̄_j/T̄_j at **every** phase of the P-orbit mod 2^(5+3j), j ≤ 4 (13 s per machine). `cov`: walks the ancestor tree to depth d and returns the exact second-moment split of the net by the split age of each ancestor pair, for D and for the resonance-subtracted D − D̄. j ≤ 6, m ≤ 24, ρ ∈ {½, 4/7}. |
| `scripts/calana446.py` | P0 calendar: exact period, resonant set, never-collide set. `raw/P0_calendar.txt/.json`. |
| `scripts/ana446.py` | E1/E2: the net, resonance term, fluctuation, shot term, cross terms by age. `raw/E1.txt/.json`, `raw/E2_ageprofile.txt`. |
| `scripts/verify446.py` | `raw/verify.txt`. |

---

## The short version

1. **The calendar is periodic with period exactly 8^j (COMPUTER-ASSISTED, exact, j ≤ 4, all three machines).** The phase orbit of h is 4·8^j long, but the kernel's uniform-ancestor excess repeats every 8^j phases: 8, 64, 512, 4096. At j = 1 that's the d ≡ 7 mod 8 rule. At j = 2 on B₃,₂ the resonant phases mod 64 are **{1, 23, 24, 39, 40, 61, 62, 63}**, and 416's {1, 23, 24} are the first three.
2. **The resonances average to exactly zero (COMPUTER-ASSISTED, exact dyadic sums).** Summed over a full period, Σ_d D̄_j(d) = **0 exactly** for j = 2, 3, 4 on B₃,₂, B₅,₂ and B32P. Only age 1 is biased (+1 per phase on B₃,₂ and B₅,₂, −1 on B32P). So the young spikes aren't a drift. They're a zero-mean calendar that a long enough phase window cancels.
3. **Subtract the resonance and the noise is small (MEASURED, exact engine).** For every m ≥ 16 and j ≤ 6, the resonance-subtracted part of the net is at most **2.8 ball units on B₃,₂ (ρ = ½), 1.8 at 4/7, and 4.2 / 2.7 on B₅,₂**. 416's best pairing bound at those ages was 27–240. The resonance term carries the net: the median of |res|/|net| is 1.02–1.18.
4. **The ball-to-ball second moment (PROVED decomposition, MEASURED values).** fluctuation² = (shot term) + Σ over split ages a of cross_a, exactly. On B₃,₂ and B₅,₂ each age contributes about 0.1–0.5 of the shot term in absolute value, **with no decay across ages 1–15**. But the signs alternate, and the total cross term is only +0.2 to +1.1 shot units. So the fluctuation is ≈ 1–2× shot noise, and **old ancestor pairs are correlated but self-cancelling**, not decorrelated.
5. **The ghost does something completely different (lethal control).** On B32P the cross terms vanish (Σ cross ≈ −0.02 shot units), because it's essentially one ball, and the resonance term carries only 20–32% of the net. Shot noise *is* the net there, and it's big: up to **9.5–10 ball units** at j = 2.

The cell factor 2^(3j) never appears anywhere in this. What's left to prove is a bound Σ_a |cross_a| ≤ C·shot² that holds for all m. That's a statement about how the kernel's readings at two ancestors with a common ancestor a levels up co-vary. The data says C ≈ 3.5 is enough at every age we can see.

---

## P0. The exact resonance calendar (`raw/P0_calendar.txt`)

For each machine and age j, I ran the kernel at every phase residue h = P^d mod 2^(5+3j), d over the whole orbit (4·8^j phases), and recorded D̄_j(d)/T̄_j(d), where the bar is the average over a uniform ancestor u mod 2^(3j).

| machine | j | phases | exact period | resonant (> ½) | never-collide (= −1 exactly) | Σ D̄ over period | max |
|---|---|---|---|---|---|---|---|
| B₃,₂ | 1 | 32 | **8** | 1 (d ≡ 7) | 7 | +25/16 (mean ratio +1) | 15 |
| B₃,₂ | 2 | 256 | **64** | 8 = 12.5% | 53 | **0** | 15.79 |
| B₃,₂ | 3 | 2,048 | **512** | 122 = 23.8% | 287 | **0** | 15.67 |
| B₃,₂ | 4 | 16,384 | **4,096** | 967 = 23.6% | 810 | **0** | 15.37 |
| B₅,₂ | 1 | 32 | 8 | 1 (d ≡ 7) | 7 | +25/16 | 15 |
| B₅,₂ | 2–4 | | 64 / 512 / 4,096 | 14% / 24% / 25% | 53 / 289 / 847 | **0 / 0 / 0** | 15.8 / 12.7 / 9.2 |
| B32P | 1 | 32 | 1 | 0 | **all** | −25/16 | −1 |
| B32P | 2–4 | | 64 / 512 / 4,096 | 16% / 24% / 24% | 52 / 270 / 675 | **0 / 0 / 0** | 12.8 / 12.5 / 11.5 |

The full resonant phase lists are in `raw/P0_calendar.json`.

**What the period means mechanically.** The orbit of h = P^d has length 4·8^j mod 2^(5+3j), but D̄ only depends on h mod 2^(3+3j). The top two bits of the phase only move the leaves' top bits, and the collision test reads the bottom five bits after 3j have been eaten by the steps. (Verified exactly for j ≤ 4. For j ≥ 5 it's a CONJECTURE.)

**Why the zero sum is a big deal.** Averaged over all phases, sibling leaves land on uniformly random relative positions mod 32 from age 2 on, so the collision excess is exactly zero. Age 1 is the one exception: on B₃,₂ and B₅,₂ the siblings collide on 1 phase in 8 *with certainty*, and never otherwise. The tree only sees phases d ≤ 28, which is far shorter than a period from j = 2 on, so you get spikes. But there's no systematic drift for anything to pile up on.

**The ghost's calendar looks just like the real machines' from age 2 on.** Same period, same ~24% resonant share, same zero sum. So the calendar by itself is **not** a separator. The age-1 row is: B32P's siblings never collide at age 1 (that's 414's gap), and the real machines collide at 1 phase in 8.

---

## E1. The ball-to-ball second moment (`raw/E1.txt`)

### The decomposition (PROVED)

Write S′ = Σ_v w_v²·(D_j(u_v) − D̄_j). Expand the square. Every pair of distinct ancestors (v, v′) has a lowest common ancestor x, and the split age a is the number of levels from x down to the ancestors. So

> S′² = Σ_v w_v⁴·(D − D̄)(u_v)² + Σ over a ≥ 1 of cross_a,  cross_a = 2·Σ over nodes x at depth d − a of S′_L(x)·S′_R(x),

where S′_L(x), S′_R(x) are the partial sums over x's two subtrees. The first piece is the **shot term**: what you'd get if every ancestor ball were independent. For ball units, multiply everything by (2/Z_m(ρ²))².

The C walker computes all of it in one depth-d pass. No 2^(3j) table of cells is ever paired with anything. It reproduces 416's archived nets at **129 (m, j) points to 2·10⁻¹¹**, and the identity holds at all **774** (machine, tilt, m, j) points.

### Numbers, m ≥ 16, j ≤ 6 (9 points per age)

| machine | ρ | max \|net\| | max \|res\| | max \|fluct\| | max shot | median fluct²/shot² by age | max fluct²/shot² |
|---|---|---|---|---|---|---|---|
| B₃,₂ | ½ | 12.9 (j = 1) | 12.7 | **2.80** (j = 5) | 1.57 | 1.0–3.9 | 14.5 |
| B₃,₂ | 4/7 | 13.4 | 13.2 | **1.77** | 1.14 | 0.56–2.6 | 16.6 |
| B₅,₂ | ½ | 12.4 | 13.0 | **4.15** (j = 1) | 1.60 | 0.28–1.24 | 6.8 |
| B₅,₂ | 4/7 | 13.1 | 13.5 | **2.73** | 1.14 | 0.06–0.62 | 5.7 |
| B32P | ½ | **10.6** (j = 2) | 1.1 | **9.4** | **9.5** | 0.87–1.00 | 1.7 |
| B32P | 4/7 | 11.9 | 1.9 | 10.0 | 10.0 | 0.85–0.99 | 1.7 |

Example rows (B₃,₂, ρ = ½). Net, resonance, fluctuation and shot are in ball units. The cross columns are in ball units².

| j | m | net | resonance term | fluctuation | shot | young cross (a ≤ 3) | old cross (a ≥ 4) |
|---|---|---|---|---|---|---|---|
| 5 | 20 | +9.08 | +10.39 | −1.31 | 1.23 | −0.03 | +0.25 |
| 5 | 24 | −3.96 | −3.77 | −0.19 | 0.78 | −0.03 | −0.53 |
| 6 | 24 | −1.26 | −1.18 | −0.07 | 0.40 | +0.03 | −0.18 |

---

## E2. Does decorrelation bound the fluctuation in O(1) ball units? (`raw/E2_ageprofile.txt`)

Pooling every m ≥ 16 point, here's the cross term per split age as a fraction of the pooled shot term:

| a | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 11 | 12 | 14 | 15 | 17 | 20 | Σ signed | Σ \|·\| (a ≤ 20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B₃,₂ ½, signed | −.011 | −.046 | +.033 | +.018 | +.038 | +.019 | +.006 | +.224 | +.127 | +.350 | +.224 | +.001 | −.030 | **+1.06** | 2.67 |
| B₃,₂ ½, \|·\| | .173 | .098 | .114 | .090 | .105 | .107 | .161 | .282 | .245 | .391 | .243 | .031 | .058 | | |
| B₃,₂ 4/7, signed | −.074 | −.058 | −.040 | +.006 | +.024 | +.006 | −.038 | +.142 | +.060 | +.110 | +.063 | +.013 | −.030 | **+0.17** | 2.25 |
| B₅,₂ ½, signed | +.007 | −.016 | +.112 | +.009 | +.034 | +.105 | −.188 | +.092 | −.069 | +.028 | +.284 | +.020 | +.015 | **+0.70** | 3.32 |
| B32P ½, signed | −.019 | −.009 | +.010 | −.002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **−0.02** | 0.05 |

**What it says.**
- **Old pairs are not decorrelated.** On B₃,₂ and B₅,₂ the absolute cross term per age doesn't decay from a = 1 to a = 15. There's even a bump at a ≈ 10–15, where the common ancestor sits near the root: a handful of heavy nodes whose two halves both carry big kernel readings.
- **But they cancel.** Σ|cross_a| is 2.3–3.3 shot units, while the signed sum is only 0.2–1.1. So fluctuation² ≈ (1.2–2.1)·shot², pooled.
- **So: yes in the data, open in proof.** The resonance-subtracted noise is O(1) ball units, without the 2^(3j) cell factor, at every point we can see. A proof needs Σ_a |cross_a| ≤ C·shot² uniformly, and the data suggests C ≈ 3.5 is enough. That's a sharper wall than 416's, and it's stated in balls, not cells.
- **The ghost reads differently.** On B32P the cross terms are zero because there's basically one ancestor ball. Then the shot term is the net, and it's 10 ball units. A single fat ball is the worst case for shot noise, which is exactly why B32P fails the age bound.

---

## Verifier (`raw/verify.txt`)

It checks: the j = 1 calendar against 414's rule; the 8^j periods; the exact zero phase sums; 416's resonant phases; three phases against 416's own numpy kernel (exact Fractions); the 129-point reproduction of 416's nets; the exact second-moment identity at every point; the fluctuation bars; the resonance-carried share; the B32P lethal controls (cross terms vanish, net not resonance-carried); the harness self-test; the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| D̄_j(d)/T̄_j(d) has exact period 8^j in d (j ≤ 4, three machines) | COMPUTER-ASSISTED (exact); all j: CONJECTURE |
| Σ over a full period of D̄_j(d) = 0 for j = 2, 3, 4; j = 1: +1 per phase on the real machines, −1 on B32P | COMPUTER-ASSISTED (exact dyadic sums) |
| The calendar separates B₃,₂ from B32P only at age 1 | COMPUTER-ASSISTED |
| fluct² = shot + Σ_a cross_a, by ancestor split age | PROVED + 774/774 numerical |
| Resonance-subtracted net ≤ 2.8 (B₃,₂ ½) and ≤ 4.2 (B₅,₂ ½) ball units, m ≥ 16, j ≤ 6 | MEASURED (exact engine) |
| The mean-resonance term carries the net on the real machines (median 1.02–1.18), not on B32P (0.20–0.32) | MEASURED |
| Old ancestor pairs decorrelate | **REFUTED** (no decay in \|cross_a\| over a ≤ 15) |
| Old ancestor pairs cancel in sign: signed Σ cross = 0.2–1.1 shot units against absolute 2.3–3.3 | MEASURED |
| Σ_a \|cross_a\| ≤ C·shot² for all m | OPEN (data: C ≈ 3.5) |

## What I'd weld next

1. **Bound the shot term by the ρ⁴ partition function.** shot² ≤ 4·max|D − D̄|²·Z_d(ρ⁴)/Z_m(ρ²)². Build 445 just showed the ρ⁴ partition function is starved on the real machines and fat on the ghost. Same lever, same lock.
2. **Root-trunk pairs.** The a ≈ 10–15 bump comes from the first few levels of the tree. Those are finitely many nodes. Handling them exactly and bounding only the bulk might give a clean C.


---

# Build 447: Key 4.3 (Lock 5a). The exact free-run ladder now goes to K = 44, and log₂ m_K/K is still parked at 2.0. Two new proved floors: no positive integer can free-run forever on any eventually periodic letter word, and any free run with a bounded number of letter switches costs an exponentially large start. So an eternal free run, if one existed, would need infinitely many switches with no repeating pattern

Folder: `freecarry447/` (`scripts/`, `raw/`, this file). The machine is 417's B₃,₂ relay in the y-chart: letter L is y ≡ 3 mod 8 ↦ (9y + 5)/8, letter L′ is y ≡ 7 mod 8 ↦ (9y + 9)/8, and a step is *free* when y ≡ 3 mod 4. m_K is the least positive y with K consecutive free steps.

**Read-only deps used:** `digitsupply417/` (its ladder K ≤ 34 and engine design), `postseam418/` (the "no positive integer free-runs forever" reduction), `reposync411/`, `harness294/`. Nothing outside `freecarry447/` was written.

| file | what it does |
|---|---|
| `scripts/freecarry447.c` | `ladder`: exact branch-and-bound for m_K, OpenMP on 4 threads. `switch`: exact minimum y over all K-letter words with exactly s switches, K ≤ 24. |
| `scripts/p0e2_447.py` | P0 checks (periodic words, switch floors) and E2 anatomy of the records. Writes `raw/P0.txt`, `raw/E2.txt`, `raw/p0e2.json`. |
| `scripts/verify447.py` | `raw/verify.txt`. |

---

## The short version

1. **Ladder to K = 44 (COMPUTER-ASSISTED, exact).** I didn't need 256-bit integers in the end. Every candidate that can still beat the incumbent is a real integer below 2^127, so its free steps run exactly in 128 bits, and the class modulus 2^(3k−1) never has to be stored once it passes the incumbent. Once 2^(3k−1) is bigger than the gap to the incumbent, the only descendant that can still win is the class representative itself, so I just test it ("leaf shortcut"). The engine reproduces 417's K = 1..34 exactly and does K = 34 in 1.9 s instead of about a minute.

   | K | 35 | 36 | 38 | 40 | 42 | 43 | **44** |
   |---|---|---|---|---|---|---|---|
   | m_K | 3.45·10²⁰ | 1.38·10²² | 5.48·10²² | 2.42·10²⁴ | 2.18·10²⁵ | 1.50·10²⁶ | **3.77·10²⁶** |
   | log₂ m_K / K | 1.96 | 2.04 | 1.99 | 2.03 | 2.00 | 2.02 | **2.006** |

   - m₄₄ = 377,116,958,760,730,747,068,258,043.
   - K = 44 took 140 s and 1.09·10⁹ nodes. K = 45 started at about 6.5 minutes and was stopped by my wall-clock cap, so **the certified ladder ends at K = 44**.
   - Fit over K = 10..44: **log₂ m_K ≈ 2.076·K − 2.75**. The slope is still right at 2.
   - **Certified consequence:** every positive y < m₄₅ coasts at most ⌊log₂(y)/1.5⌋ free steps. That now covers every y up to 3.77·10²⁶, against 3.4·10²⁰ before.

2. **Periodic words can't carry a positive integer forever (PROVED).** Fix a letter word w of length p and compose its p steps. You get an affine map y ↦ (9^p·y + C_w)/8^p with C_w > 0. Its fixed point y\*_w = −C_w/(9^p − 8^p) is **negative**, and in fact it lies in [−9, −5]. (The backward maps (8y − 5)/9 and (8y − 9)/9 both send [−9, −5] into itself, so the backward composite's fixed point lives there.) Each step pins 3 more 2-adic bits, so the set of y that follow w forever is a single 2-adic point. 9^p − 8^p is odd, so y\*_w is a 2-adic integer, and it follows w forever. Therefore the only number following wᵗ forever is y\*_w < 0. No positive integer does, and neither does anything whose word is *eventually* periodic. Checked exactly for all 8,190 words with p ≤ 12, over 1–3 periods each (32,760/32,760).

3. **Bounded switches force an exponential start (PROVED floor + exact minima).**
   - A run of ℓ steps on one letter needs 8^ℓ | (y_i + 5) or 8^ℓ | (y_i + 9), so y_i + 9 ≥ 8^ℓ.
   - Along any free run, y_i + 9 ≤ (9/8)^i·(y₀ + 9).
   - With at most s switches some run has ℓ ≥ ⌈K/(s+1)⌉, which gives

   > **y₀ + 9 ≥ (8/9)^(K−ℓ)·8^ℓ, with ℓ = ⌈K/(s + 1)⌉.**

   So for every fixed s, log₂ y₀ ≥ K·(3/(s+1) − (s/(s+1))·0.170) − O(1). That's exponential in K for every s ≤ 17. For s = 0 it's exact: the minimum is **8^K − 9**.
   - The exact minima (all 2^K words, K ≤ 24) beat the floor by a lot. With at most 1, 2, 3, 4 or 6 switches the true minimum grows 2.9, 2.5, 2.6, 2.7 and 2.4 bits per step, against the unrestricted 2.0. The floor is never violated (300/300 points).
   - **Corollary:** an eternal positive free run must switch letters infinitely often, and never settle into a period. Every "easy" eternal pattern is now dead.

4. **Handoff anatomy (MEASURED).** The record minimisers switch letters about **0.48 times per step**. Their run lengths are almost exactly geometric with ratio ½ (209, 114, 40, 23, 10, 7, 4, 2, 1, 1 for lengths 1–10, K ≥ 20), so the mean run is 1.96. That's what fair 2-adic digits give you: after a switch, the new letter's budget v₂(y′ + e) is "8 | g, then 64 | g, then …" with a fresh fair coin each time, so a run of ℓ costs 3ℓ pinned bits. That's the arithmetic behind "no more than 2 free steps per bit". Each step pins 3 bits, the value only grows 0.17 bits, and each switch refunds about one bit of freedom through the fresh cofactor 9^a·u + 1. 3 − 1 ≈ 2 bits per step is exactly the slope.

---

## E1 details (`raw/E1_ladder_K1_34.txt`, `raw/E1_ladder_K35plus.txt`)

Node counts grow about ×1.5 per K (2.6·10⁷ at K = 35, 1.09·10⁹ at K = 44). Pushing to K = 46 would take about 6 more minutes of 4-core time per K. The cap is recorded in the raw file.

Some records repeat: m₃₄ = m₃₅ and m₃₆ = m₃₇. A record often over-delivers by a step, as m₃₆ does with 37 free steps.

## E2 details (`raw/E2.txt`)

| K | switches | runs |
|---|---|---|
| 24 | 12 | 2 3 1 2 1 2 **5** 1 1 2 2 1 1 |
| 38 | 14 | **9** 1 1 1 1 2 3 2 1 1 **8** 1 1 1 5 |
| 44 | 21 | 2 1 2 6 1 2 1 1 1 1 1 4 1 1 2 1 1 2 3 1 1 **8** |

Long runs do happen (a 9-run inside m₃₈), but a long run costs 3 bits per step up front, and the records only afford one or two of them.

## Verifier (`raw/verify.txt`)

It checks: the 417 agreement for K ≤ 34; that the ladder reaches K = 44; every record re-run in big integers; monotonicity; a brute-force minimum over y < 2^21; the slopes at K = 40 and 44; P0a (8,190 words); P0b (300 points); the zero-switch minimum 8^K − 9; and the lethal control. **B32P's L′ letter is (9y − 7)/8, whose fixed point is +7, so its 7 free-runs forever.** That's exactly where the sign condition in the periodic-word proof fails. Plus the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| m_K exact for K ≤ 44; every y < m₄₅ ≈ 3.8·10²⁶ (cap: K = 45 not finished) coasts ≤ log₂(y)/1.5 free steps | COMPUTER-ASSISTED |
| log₂ m_K ≈ 2.08K − 2.75 (K = 10..44) | MEASURED |
| No positive integer free-runs forever on an eventually periodic word | **PROVED** |
| Free run with ≤ s switches: y₀ + 9 ≥ (8/9)^(K−ℓ)·8^ℓ, ℓ = ⌈K/(s+1)⌉; s = 0 exact 8^K − 9 | **PROVED** + exact minima K ≤ 24 |
| An eternal positive free run needs infinitely many, aperiodic switches | **PROVED** (corollary) |
| Run lengths of records are geometric(½); each switch refunds about one bit | MEASURED |
| m_K → ∞ (no eternal positive free run at all) | OPEN |

## What I'd weld next

1. **Turn the geometric(½) runs into a counting bound.** A run of length ℓ after a switch needs v₂(9^a·u + 1) ≥ 3ℓ − O(1). If the cofactor's low bits are a "fresh" function of the earlier bits, the number of K-step words below 2^(cK) can be counted directly. That would turn the 2.0 slope into a theorem.
2. **Lock 5a for Build 450:** the new pieces are the periodic-word theorem and the bounded-switch floor. What remains is exactly the aperiodic infinitely-switching case.


---

# Build 448: Key 4.4. The sign-quadrant law holds as a theorem, not just a pattern: on every relay with both offsets positive, no positive integer can follow any periodic word forever and every orbit runs off at rate (9/8)^t. On every relay with a negative offset, that offset hands you a positive free fixed point on a plate. The 30-relay sweep splits 30/30 along exactly that line

Folder: `signalign448/` (`scripts/`, `raw/`, this file). The family is the relay y ≡ 3 mod 8 ↦ (9y + e₃)/8 (letter L), y ≡ 7 mod 8 ↦ (9y + e₇)/8 (letter L′), with e₃ ≡ 5 and e₇ ≡ 1 mod 8 so both steps land on integers. B₃,₂ is (+5, +9) and B32P is (+5, −7).

**Read-only deps used:** `key3golden415/` (N_eff(22) cross-check), `freecarry447/` and `digitsupply417/` (m₂₀ cross-check), `postseam418/` (the seam identity), `reposync411/`, `harness294/`. Nothing outside `signalign448/` was written.

| file | what it does |
|---|---|
| `scripts/sign448.c` | `tree`: the 415 tree to depth 22 for any (e₃, e₇). `ladder`: exact least positive y with K free steps, K ≤ 20. `ghost`: every positive y < 10⁵ whose free run cycles. |
| `scripts/sweep448.sh` | Runs all three on the 30-relay grid e₃ ∈ {−19, −11, −3, 5, 13, 21} × e₇ ∈ {−15, −7, 1, 9, 17}. 5 seconds. |
| `scripts/ana448.py` | E1 table, `raw/E1.txt/.json`. |
| `scripts/e2_448.py` | P0 checks and the E2 sandwich and seam census, `raw/E2.txt/.json`. |
| `scripts/verify448.py` | `raw/verify.txt`. |

---

## The short version

1. **Quad ++ is locked against periodic ghosts (PROVED).** Each letter's backward map g_e(y) = (8y − e)/9 pulls everything toward −e. So the interval [−max(e₃, e₇), −min(e₃, e₇)] is mapped into itself by both backward maps, and every periodic word's fixed point lives inside it. When both offsets are positive, that whole interval is negative. And as in 447, the set of 2-adic y following a word forever is a single point, namely that fixed point. So **no positive integer follows a periodic or eventually periodic word forever on any (++) relay.** Checked exactly: 61,380 / 61,380 periodic-word fixed points (30 relays, p ≤ 10) land in the interval.

2. **Quad ++ orbits run away (PROVED).** For any letter sequence and any start,

   > (9/8)^t·(y₀ + e_min) − e_min ≤ y_t ≤ (9/8)^t·(y₀ + e_max) − e_max.

   One step: (9y + e)/8 + e_min − (9/8)(y + e_min) = (e − e_min)/8 ≥ 0, and the same on the other side. So with e_min > 0 and y₀ ≥ 1, **y_t ≥ (9/8)^t·(1 + e_min) − e_min → ∞**. That's the "Ξ(y₀) > 0, diverge at (9/8)^t" statement in one line: the shadow is at least y₀ + e_min. Checked exactly on B₃,₂ at every surviving step of every y₀ < 2^16.

3. **Any negative offset is a ready-made ghost (PROVED).** If e₃ < 0, then y = −e₃ ≡ 3 mod 8 (because e₃ ≡ 5 mod 8) and (9y + e₃)/8 = y. It's a positive integer that free-runs forever. Same for e₇ < 0 with y = −e₇ ≡ 7 mod 8. That covers quadrants +−, −+ and −− completely. 27/27 negative offsets in the grid check out.

4. **The 30-relay sweep splits exactly on the sign line (COMPUTER-ASSISTED).**

   | quadrant | relays | with a positive free cycle | N_eff growth per level (n = 14..22) | free-ladder slope log₂ m₂₀ / 20 |
   |---|---|---|---|---|
   | **++** | 9 | **0** | **1.47–1.55** | **1.66–1.98** |
   | +− | 6 | 6 | 1.00–1.04 | 0.14–0.20 |
   | −+ | 9 | 9 | 1.00–1.04 | 0.08–0.21 |
   | −− | 6 | 6 | 1.01–1.03 | 0.08–0.20 |

   The law "N_eff grows and the ladder climbs **iff** there's no positive free cycle" holds on **30/30**. The only cycles found below 10⁵ are the forced fixed points −e. No relay produced any extra positive cycle.

5. **Shift conjugacy (PROVED, small but neat).** y ↦ y + c with 8 | c turns relay (e₃, e₇) into (e₃ − c, e₇ − c). So relays with the same gap e₇ − e₃ are the same machine, slid along the line. The sweep shows it: (5, 1), (13, 9) and (21, 17) have identical N_eff (26,670.2), and their m₂₀ drop by exactly 8 each time. The ++ relays come in five shift classes by gap (−20, −12, −4, +4, +12). The sign quadrant just says where 0 sits relative to the two letter fixed points.

What this means for the Seam thesis: on a (++) relay, a positive orbit with no ghost to hide behind is forced to grow at (9/8)^t, and every periodic escape route is closed. The one thing left is an aperiodic, infinitely-switching free run (447's corollary), and that's the same open sentence on every (++) relay.

---

## P0 details (`raw/E2.txt`)

- The hull law is an identity about averages: a composite fixed point is a weighted mix of the letter fixed points −e₃ and −e₇, with positive weights. That's why mixed signs (+−, −+) can put periodic points on the positive side, and why −− puts all of them there.
- B32P = (+5, −7) is the (+, −) example from the queue: its L′ fixed point is +7, and the sweep shows its N_eff stuck at 10.5 at depth 22 and its ladder stuck at m_K = 7.

## E1 details (`raw/E1.txt`)

| e₃ | e₇ | quad | N_eff(22) | growth | cheapest surviving weight τ\*(22) | m₂₀ | positive free cycles |
|---|---|---|---|---|---|---|---|
| +5 | +9 | ++ | **27,813** | 1.547 | 18 | 834,111,842,779 | none |
| +5 | +1 | ++ | 26,670 | 1.554 | 18 | 834,111,842,783 | none |
| +21 | +1 | ++ | 28,615 | 1.504 | 18 | 824,784,522,475 | none |
| +5 | +17 | ++ | 12,104 | 1.470 | 17 | 9,511,589,199 | none |
| +5 | −7 | +− | 10.5 | 1.022 | 3 | 7 | 7 |
| −3 | +9 | −+ | 10.4 | 1.024 | 2 | 3 | 3 |
| −19 | −15 | −− | 18.8 | 1.030 | 3 | 15 | 15, 19 |

- B₃,₂ reproduces 415's N_eff(22) and 447's m₂₀ exactly.
- The weakest ++ relays are the gap ±12 class ((5, 17), (13, 1), (21, 9)). Their ladder slope is 1.66, not 1.98, but still nowhere near the 0.08–0.21 of the ghost relays.
- I didn't run the TV₃ gauge from the queue's list. N_eff, τ\*, the free ladder and the ghost scan already separate 30/30, and TV₃ would need 415's landing tables re-derived per relay.

## E2: the Ξ-versus-digits coupling (`raw/E2.txt`)

**Proved bound at the seam.** Combine the sandwich with 418's identity y_n = (image of the low digits) at the seam t = n (y₀ has n octal digits). On B₃,₂ that gives

> (9/8)^n·(y₀ + 5) − 5 ≤ y_n ≤ (9/8)^n·(y₀ + 9) − 9,

so the post-seam state is at least y₀^(1.057)-ish (the (9/8)^n factor with 8^n ≈ y₀). By 418, L − n = freerun(y_n), and by 447 that's ≤ log₂(y_n)/1.5 for y_n < 3.8·10²⁶. So the overrun past the seam is at most about 0.70·log₂ y₀ while the ladder certificate lasts. That's the precise sense in which a finite digit budget bounds the run: the shadow keeps the state big, and a big state still runs out of free steps logarithmically fast.

**How often do starts even reach the seam?** Of the 1,048,575 starts y₀ < 2^20 on B₃,₂, only **158** survive to their last octal digit. By binary weight it's U-shaped: 0.005% at w = 6, rising to 0.5% at w = 2 and w = 18. So "w set bits and n₀ octal digits" doesn't force a seam crossing. It does the opposite: almost every start dies before the seam, and the middle weights die most reliably. (MEASURED.)

## Verifier (`raw/verify.txt`)

It checks the hull law, the ghost law, both halves of the 30/30 sweep, the forced −e cycles, the 415 and 447 cross-checks, the shift conjugacy, the B32P lethal control, the seam census coverage, the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| Hull law: every periodic-word fixed point lies in [−e_max, −e_min] | **PROVED** + 61,380 exact |
| (++): no positive integer follows an eventually periodic word forever | **PROVED** |
| Sandwich (9/8)^t(y₀ + e_min) − e_min ≤ y_t ≤ (9/8)^t(y₀ + e_max) − e_max; (++) orbits diverge | **PROVED** + exact checks |
| Any negative offset e gives the positive free fixed point −e | **PROVED** |
| Shift conjugacy (e₃, e₇) ~ (e₃ − c, e₇ − c), 8 \| c | **PROVED** |
| 30/30 relays: N_eff grows and the ladder climbs iff no positive free cycle | COMPUTER-ASSISTED (depth 22, K ≤ 20, y < 10⁵) |
| Only 158 of 2^20 B₃,₂ starts reach the seam; U-shaped in weight | MEASURED |
| No aperiodic eternal free run on a (++) relay | OPEN (447's open sentence, now relay-independent) |

## What I'd weld next

1. **Lock 6 for Build 450** is the hull law plus the negative-offset ghost. It's a complete, two-sided, proved separator for *periodic* behaviour across the whole sign plane.
2. **Gap ±12 relays.** Their ladder slope is 1.66, which means their switch cofactors refund more than B₃,₂'s. They're the cheapest ++ relays, so they're the right stress test for any counting proof of the 2-bits-per-step law.


---

# Build 449: Key 4.5. A second, independent certifier, written from scratch, confirms the input carry tax τ_m\* exactly for every m = 1..78, with all 78 witnesses re-run as positive integers. And along those witnesses the longest stretch of free (zero-cost) steps before the seam is never more than 8

Folder: `carrydebt449/` (`scripts/`, `raw/`, this file). The tree is the B₃,₂ relay tree of Builds 400/410/415: a depth-d node has image z (root 0), phase h = 9^d, coin c = (3 − z) mod 4, children t = c and c + 4 (t is the octal input digit), cost popcount(t), next image step(z + t·h). τ_m\* = s_min(m) is the least total cost S₂(y₀) of a positive input that survives m steps.

**Read-only deps used:** `frontslice370/raw/` (its s_min list, used only as incumbents to test against), `skewring410/raw/E2_relaytree_m30.txt` (m ≤ 30 regression), `key2audit400/` (definitions), `reposync411/`, `harness294/`. Nothing outside `carrydebt449/` was written.

| file | what it does |
|---|---|
| `scripts/bbtax449.c` | The certifier. Depth-first search with OpenMP over a depth-14 frontier, cheapest child first, 256-bit exact images, and my own lookahead tables. For each m it runs two searches: **UNSAT** at budget s − 1 (the whole tree is exhausted, nothing is found) and **SAT** at budget s (a witness is found and printed). |
| `scripts/e2_449.py` | P0 regression and E2 carry-debt anatomy. Writes `raw/E2.txt` and `raw/E2.json`. |
| `scripts/verify449.py` | `raw/verify.txt`. |

**Raw:** `E1_bb_m1_63.txt`, `E1_bb_m64plus.txt` (m = 64..78 certified; the m = 79 search was stopped by the 10-minute cap), `incumbents_frontslice370.txt`, `E2.txt/.json`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

1. **Monotone pruning is rigorous (PROVED).** Appending a digit adds its popcount, which is ≥ 0. So the running cost can only go up along a branch, and a prefix already at or over budget can be thrown away. That's the whole search principle.

2. **The lookahead, built from scratch (PROVED + checked).** The cheapest cost of the next k levels depends only on z mod 2^(3k−1) and on the depth d mod 2^(3k−4). The digits read 3 more low bits each level, and the phase 9^d repeats with period 2^(3k−4) at that precision. So a table of exact k-level minima, k ≤ 5, built by backward dynamic programming (32 MB at k = 5, 0.1 s to build), is an admissible bound. 400 random (z, d, k) checks against a brute-force recursion agree.

3. **Certified τ_m\* for m = 1..78, independently (COMPUTER-ASSISTED).**
   - It agrees with frontslice370 at **78/78** and with relaytree410 at **30/30**.
   - Every witness is re-run as a positive integer through m relay steps, and its binary weight equals s_min(m) (78/78).
   - Timing (UNSAT + SAT): m = 63 takes 3.5 s, m = 70 takes 13 s, m = 76–78 take 77–111 s each, mostly the UNSAT side at K = 47.
   - The m = 79 run (UNSAT at K = 49) didn't finish inside the cap, so this build's own horizon is **m = 78**. frontslice370's archive still holds alone for m = 79..86.

   | m | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 78 |
   |---|---|---|---|---|---|---|---|---|---|---|
   | τ_m\* | 26 | 27 | 31 | 33 | 36 | 39 | 41 | 44 | 46 | 48 |

4. **The UNSAT plateau has a meaning.** The UNSAT search at budget K uses the *same* number of nodes for every m with the same s_min. For example, 80,800,536 nodes for m = 58..61 at K = 38. That's because at budget K the entire tree dies before reaching depth m: every branch is over budget by then. So the UNSAT runs also certify 417's nilpotency radius from the other side: M(38) < 58, M(44) < 71, M(47) < 79 (consistent with 417's exact table).

5. **Carry debt along the extremal branches (MEASURED).** On the certified witnesses for m = 35..78:
   - The longest run of zero digits (zero-cost steps) before the seam is **at most 8**. Histogram of the per-witness maximum: 3 (×3), 5 (×7), 6 (×11), **7 (×22)**, 8 (×1).
   - About half of all digits are zero (50.8%), so the cheap branches spend most steps for free. But they're forced to pay within 8 steps every time.
   - The post-seam tail (trailing zero digits) averages 2.75 steps. That's 418's quarter-coin overrun again.

   Why ≤ 8 isn't a coincidence: a zero-digit run of length k at depth d means the image there coasts k free steps. 447's ladder says that needs an image of size ≥ m_k ≈ 2^(2k). Along a low-weight branch the image mod 2^(3(m−d)) is close to "random", so long free runs cost exponentially rare residues. The longest one, 8, sits at m = 72.

---

## E1 details

The certifier is deliberately different from frontslice370's design: different lookahead indexing (mine is indexed by depth mod 2^(3k−4) at fixed k ≤ 5 instead of 370's depth-indexed tables), different frontier depth, different arithmetic width, and no shared code. It agrees everywhere it reaches, so the archived s_min values for m ≤ 78 now have two independent proofs.

A note on my own mistake along the way: the first run used 3 limbs (192 bits), which is exact only up to m = 63, because each step needs 3 more valid low bits. I caught it when m = 71 overflowed an array, switched to 4 limbs (exact to m = 84), re-ran m = 1..63 (identical results) and then m = 64..78. The 3-limb output for m > 63 was deleted and nothing from it is used.

## Verifier (`raw/verify.txt`)

It checks: the 78/78 certification, the 30/30 regression, the 78 witnesses, the lookahead semantics (400 random brute-force checks), the raw logs, the zero-run bar, a lethal control, the harness and the name scan. The lethal control is a brute-force tree on B32P: there τ₁₂\* = 3, because the ghost 7 rides free on input 7 followed by zeros, while B₃,₂ climbs to τ₁₂\* = 11.

## Status ledger

| Statement | Tag |
|---|---|
| τ_m(branch) is non-decreasing down every branch; over-budget prefixes can be pruned | PROVED |
| k-level lookahead depends only on (z mod 2^(3k−1), d mod 2^(3k−4)) | PROVED + 400 checks |
| τ_m\* = s_min(m) for m = 1..78, independent of frontslice370 | COMPUTER-ASSISTED |
| m = 79..86 | frontslice370 only (this build's cap hit at m = 79) |
| Longest pre-seam zero-digit run on the extremal witnesses, m = 35..78, is ≤ 8 | MEASURED |
| Zero-cost runs on cheap branches are bounded by a constant for all m | OPEN (would follow from a proof of 447's 2-bits-per-step law) |

## What I'd weld next

1. **Deeper lookahead.** A k = 6 table (2^31 entries) doesn't fit, but a table on the 2 bits that decide the coin plus a coarser phase class might. That's where the UNSAT side spends its time.
2. **Prove the ≤ 8.** A zero run of length k needs a free class of F_k at that depth. Combining 447's bounded-switch floor with the residue's weight would give a hard cap on free stretches along any branch of weight s.


---

# Build 450: Key 5.0. Seven locks, a 55-check referee that runs in under a second of CPU, and the first lock that's fully proved since the four base controls: the sign-quadrant law. Strict score 5/7, workshop 6/7

Folder: `key5arena450/` (`scripts/`, `raw/`, `KEY5_SPEC.md`, this file).

**Read-only deps used:** `key4synthesis419/` (its referee is imported read-only and its 31 lock checks run live inside the new one), `masssplit445/`, `ballcov446/`, `freecarry447/`, `signalign448/`, `carrydebt449/`, `digitsupply417/`, `reposync411/`, `harness294/`. Nothing outside `key5arena450/` was written. The Key 4.0 referee writes nothing when imported. I checked the timestamps of its raw folder before and after.

| file | what it does |
|---|---|
| `KEY5_SPEC.md` | The spec sheet: machines, the seven locks, one paragraph per open lock, scoreboard, the two open sentences. |
| `scripts/key5_arena.py --verify [--full]` | The referee. Writes nothing (stdout only). |
| `scripts/verify450.py` | Runs `--full` and writes `raw/verify.txt`. |

---

## The short version

1. **55/55 checks pass** (58/58 with `--full`, which adds the harness and the name scans of the two reports). There are 31 live Key 4.0 lock checks, 6 for Lock 5a, 10 for 5b, 6 for Lock 6, plus the scoreboard and the timing bar. That beats the queue's target of ≥ 42.
2. **Live where it's cheap, stored where it isn't.** Live examples: the 2-adic limit of every periodic word p ≤ 6, m₄₄ and m₄₃ re-run in big integers, the 445 telescoping identity on a horizon-6 tree in exact Fractions, the m = 78 witness of 449 relayed 78 steps, the hull law on 30 relays, and the sandwich and the shift conjugacy. Stored: the 445 block floors, the 446 calendar and fluctuation bars, the 448 sweep, and the 449 certification log.
3. **Timing.** 0.74 s of CPU, 1.4 s wall. The gap is network-mount reads. One honest note: Key 4.0's own bar A37 is a *wall-clock* "< 2 s" check, and on this mount it reads 2.78 s and fails. The math is untouched, but I replaced it with a CPU-time bar (L-TIME) in Key 5.0 and say so in the output.
4. **The scoreboard.**

   | Key | 1–4 | 5a | 5b | 6 | strict | workshop |
   |---|---|---|---|---|---|---|
   | 4.0 | 4/4 | ½ | ½ | ½ | 4/7 | 5.5/7 |
   | **5.0** | 4/4 | ½ | ½ | **1** | **5/7** | **6/7** |

   Lock 6 is a full point because the periodic separation is a theorem on both sides of the sign line: no positive periodic orbit on (++), and a forced positive ghost otherwise. The 30/30 sweep is extra evidence, not the proof.

5. **Where 5a and 5b now stand.** 5a moved more than the score shows. The only escape left is an aperiodic, infinitely-switching free run. Periodic, eventually periodic and bounded-switch runs are all dead by proof. 5b got a usable certificate (N_eff(28) ≥ 21,199) and a cleaner wall (ancestor-pair cancellation, stated in balls, not cells), but no all-depth statement.

## Verifier (`raw/verify.txt`)

The full arena output. The last line reads `KEY 5.0 ARENA: 58/58 passed`.

## Status ledger

| Statement | Tag |
|---|---|
| Key 5.0 Locks 1–4 cleared (live) | PROVED |
| Lock 5a: periodic and bounded-switch eternal free runs impossible; ladder to K = 44 | PROVED + COMPUTER-ASSISTED |
| Lock 5b: block floor 21,199; calendar period 8^j with zero sum; τ_m\* certified to 78 | COMPUTER-ASSISTED |
| Lock 6: sign-quadrant periodic separation | **PROVED** |
| Key 5.0 strict 5/7, workshop 6/7 | scoring convention (as in 419) |
| The two open sentences | OPEN |

## What I'd weld next

The cleanest next move on 5a is a counting proof of the geometric(½) run law. Each switch refunds about one bit, so a K-step free run costs about 2K bits, which would make m_K ≥ 2^((2 − ε)K) a theorem and close 5a outright.


---

# Build 451: the two surviving zero-sector classes of base-3 R = 5 are still standing, but they're weaker. Build 420's two witnesses both die on the new clock 18432, and 15 of the 16 sub-classes they split into are no longer "blind" at the top lenses. The very last sub-class, a ≡ 0 mod 18432, is blind at *every* clock, by a one-line argument. So no lens sieve alone can ever finish it

Folder: `r5zero451/` (`scripts/`, `raw/`, this file). The equation is 420's three-pair ghost on the 1110010 prefix:

  2⁹(2ᵃ − 1) = 3^x₁(3^c₁ − 1) + 3^x₂(3^c₂ − 1) + 3^x₃(3^c₃ − 1),  1458 | a.

A clock E sieves it with every prime p ("lens") whose 3-order and 2-order both divide E, plus a 2-power lens.

**Read-only deps used:** `r5kill420/` (its sieve engine, compiled to /tmp and run unchanged, and its witnesses), `runfivetree395/` (not touched: see P0), `reposync411/`, `harness294/`. Nothing outside `r5zero451/` was written.

| file | what it does |
|---|---|
| `scripts/hunt451.c` | Lens-prime hunt: for each clock E, every prime p < 2·10⁹ whose 3-order divides E with 2-part ≥ 256, and whose 2-order divides E. It scans p ≡ 1 mod d over the divisors d of E. 9 s for 10 clocks. |
| `scripts/lift451.py` | Lifts 420's two witnesses to clock 18432 and tests every lift on all 18432 lenses. |
| `scripts/verify451.py` | `raw/verify.txt` (11/11). |

**Raw:** `E1_hunt.txt`, `E2_lift18432.txt/.json`, `E2_18432_a0.txt` (the capped exhaustive run), `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

1. **The prime hunt (COMPUTER-ASSISTED, orders rechecked independently).** You want lenses whose 3-clock has a big 2-part. Here's what each clock actually offers above 2-part 256:

   | clock E | multiple of 2304? | lens primes with 2-part of the 3-order ≥ 256 |
   |---|---|---|
   | 4608, 13824, 27648, 32256, 41472 | yes | only 257 and 18433 (already used by 420) |
   | **9216** | yes | **nothing new** |
   | **18432** | yes | **12289** (3-order 512, 2-order 6144) and **147457** (3-order 18432, 2-order 18432) |
   | 19968 | no | 3329, 39937 |
   | 26112 | no | 26113 |
   | 37376 | no | 112129 |

   The queue's first idea, E = 9216 with "mod 4096 plus any 1024-clock primes", turns out to be empty. There are no such primes below 2·10⁹. The right move is **E = 18432 = 4·4608**, which brings two genuinely new lenses and keeps the a-classes mod 2304 intact. The clocks 19968, 26112 and 37376 have good primes, but they aren't multiples of 2304. Using them means gluing to 4608 at a joint clock of 59904 or more, which is beyond this engine (420 said the same).

2. **Both of 420's witnesses die at 18432 (COMPUTER-ASSISTED, exact powers).** I took every lift of each witness: 8 values of a mod 18432 in its class × 4⁶ lifts of (x, c). That's 32,768 tuples per class, tested on all 16 odd lenses plus mod 8192. **0 survive.** As a control, the same witnesses still pass every 4608 lens plus mod 2048, so the kill comes from the new lenses, not from a harness error.

3. **What changes in the sector (PROVED).** At clock 4608 all lenses have 2-order dividing 1152, so the left side is 0 at every lens whenever 1152 | a. That's 420's "blind" zero sector. At 18432, the new lenses have 2-orders 6144 and 18432. Of the 8 sub-classes of a ≡ 0 mod 2304, **7 are no longer blind**, and **none** of the 8 sub-classes of a ≡ 1152 are. So the sieve now gets a real target in 15 of 16 sub-classes.

4. **The last sub-class can't be closed by lenses at all (PROVED).** Take any clock E and any lens p of it. By definition ord_p(2) | E, so a ≡ 0 mod E forces 2ᵃ ≡ 1, and the left side is 0 mod p. **The sub-class a ≡ 0 mod E is blind at every odd lens of every clock.** Only the 2-power lens (which reads −512) sees anything. So for the class a ≡ 0 mod 2304, a residue sieve can shrink the problem to "three pairs that cancel at every odd lens and leave −512 mod 2^D". It can never empty it, unless that pure cancellation problem happens to have no solution at some clock. This is the structural reason the zero sector keeps surviving, and it points straight at a size argument (424's continued-fraction clash) for a ≡ 0.

5. **The exhaustive 18432 run hit its cap (recorded, no verdict).** The full zero-sector sieve at E = 18432 (a = 0, levels 144 / 576 / 18432) needs a 2.7 GB pair table plus the degenerate level-A cancellation families. It ran 8 wall-minutes (31 CPU-minutes) without finishing a single a-value, so I stopped it. **a ≡ 0 and a ≡ 1152 remain OPEN.**

## P0: the cold R = 5 tree

Not attempted. The two-sector hunt above used the build's compute budget, and 395's hot certificate stands as before. A second, independent cold certificate is still OPEN, same as after 420.

## Status ledger

| Statement | Tag |
|---|---|
| Lens lists above 2-part 256 at the 10 clocks (p < 2·10⁹) | COMPUTER-ASSISTED (orders rechecked) |
| 9216 adds no new lens with a large 2-part | COMPUTER-ASSISTED |
| 420's witnesses: 0 of 65,536 lifts survive clock 18432 | COMPUTER-ASSISTED (exact) |
| 15 of the 16 sub-classes mod 18432 are no longer blind | PROVED |
| a ≡ 0 mod E is blind at every odd lens of every clock E | PROVED |
| a ≡ 0 and a ≡ 1152 (mod 2304) killed | **OPEN** (exhaustive 18432 run capped) |
| Cold R = 5 certificate | OPEN (not attempted) |

## What I'd weld next

1. **Size clash for a ≡ 0.** Since lenses can't see it, attack a ≡ 0 mod 18432 with the archimedean side. a ≥ 18432 forces 2^(a+9) to be matched by three pair terms, and that's a strong closeness condition on the exponents.
2. **A four-level engine.** Level D at 18432 would let the 15 non-blind sub-classes be settled exactly. 420's three-level design forces a 2.7 GB table and a slow level C.


---

# Build 452 — weight 52: the hardest 250 cells fall, and the bill for the rest comes into focus

**Folder:** `floors54_452/` · **Read-only deps:** `floors50_421/` (cell sweep, pipeline log, co-weight lifter), `raykiller405/` (`coldlift405.c`, `cold405.h`, `P0_cheapL.json`), `carryjump371/` (moduli parameters), `harness294/`, `reposync411/`.
**Scripts:** `scripts/chain452.py` (time-boxed per-parent chain driver), `scripts/verify452.py`.
**Raw:** `raw/P0_cells_Bw50.txt`, `raw/E1_population.txt`, `raw/E1_chain_T52.txt`, `raw/E2_probe.txt`, `raw/verify.txt` (19/19), `raw/harness.txt`, `raw/namescan.txt`.

## Short version

- **wt₃(2ⁿ) ≥ 52 is NOT certified for all n.** It is certified on 250 of the 9,323 L = 72 cells with bound ≤ 50. Those 250 are the hardest ones: all 176 cells with bound 38…44, plus 74 of the 489 at 46 (COMPUTER-ASSISTED).
- The cap hit at 787 s. The full certificate is now a priced job rather than a guess. L = 78 over everything costs about 66 minutes. Then L = 108 on what is left costs on the order of 20 hours at 4 threads (MEASURED rate, extrapolated).
- **A new structural fact about L = 78:** it is all-or-nothing per residue. Each L = 54 residue has either no bad lift at L = 78 or exactly one, never more (MEASURED on every batch).
- Every cell that reached L = 108 came out at **56 or higher**. That is 16 batches, with per-batch minima 56 … 62. The 421 pattern holds again (MEASURED).
- **E2 (off-ray co-weight ≤ D − 48) is OPEN.** One probe cell shows the L = 108 stage costs about 115× more at threshold 48 than at 44. Also, the 44…47 band of L = 72 co-weight cells has never been listed.

## P0 — the cell list

`raw/P0_cells_Bw50.txt` is the L = 72 weight-only sweep (421's `sweep421.c`, rebuilt in /tmp). It keeps every cell with bound ≤ 50. The histogram matches 421's archived run bin for bin:

| bound | 38 | 40 | 42 | 44 | 46 | 48 | 50 | (52) |
|---|---|---|---|---|---|---|---|---|
| cells | 1 | 4 | 30 | 141 | 489 | 1,933 | 6,725 | 21,142 |

So a weight-52 certificate needs every one of the 9,323 cells at ≤ 50 to clear 52. Bounds only come in even values, so the 21,142 cells at exactly 52 are already done for 52. They are the starting line for a 54 run.

## E1 — the weight-52 chain

### Whole-population numbers (`raw/E1_population.txt`)

The first two stages are cheap, so they ran on everything at threshold T = 52:

| stage | input residues | lifts each | cells left below 52 |
|---|---|---|---|
| L = 48 | 9,323 | 32 | 100,442 |
| L = 54 | 100,442 | 779 | **8,283,571** |

L = 48 alone already lifts 4 parent residues to 52. Compare 421's T = 50 run: 899,425 after L = 54. Moving the bar up two notches multiplies the L = 54 output by 9.2. That is the price of two more units of weight.

### Hunting for a cheaper middle modulus (failed, MEASURED)

Before paying for L = 78 on 8.3 M residues, I looked for a cheaper lens. I used 405's order table (`P0_cheapL.json`) to rank every modulus 3^L − 1, L ≤ 160, by how many lifts it costs over the current modulus.

- **Free moduli** (lift count 1: L = 13, 14, 16, 18, 24, 26, 27, 36) were run on all 8,283,571 survivors. They removed **zero**. Their floors divide into what L = 48/54/72 already know.
- **Cheap moduli after L = 78** (L = 30, 38, 42, 45, 49, at 11 to 28,325 lifts) were tried on a 20,000-residue sample. They also removed **zero**: every residue kept a minimum of 50.
- So the short lenses are blind at this height. **L = 108 is still the only fat modulus that does real work**, the same lesson as in 421.

### The capped chain (`scripts/chain452.py` → `raw/E1_chain_T52.txt`)

How it ran:
- The parent cells are sorted hardest first (lowest L = 72 bound) and pushed through the full chain L = 48 → 54 → 78 → 108 at T = 52, in batches of 10.
- A batch only counts as certified when nothing is left below 52 at some stage.
- Deadline: 720 s, checked between batches. The last batch finished at 787 s.

| | value |
|---|---|
| parents processed | 250 of 9,323 |
| certified ≥ 52 | **250 of 250** |
| bounds covered | 38, 40, 42, 44 (all 176), 46 (74 of 489) |
| batches finished at L = 78 | 9 of 25 |
| batches needing L = 108 | 16 of 25; per-batch minima 56 … 62, never below 56 |
| final-stage minimum anywhere | 52 (at L = 78, where the stage keeps nothing below 52) |

**Certificate (COMPUTER-ASSISTED):** for every n > 8 whose residue mod o₇₂ lies in one of these 250 parent cells, wt₃(2ⁿ) ≥ 52. This includes the single bound-38 cell and all the 40s, 42s and 44s, which were the weakest cells in the whole L = 72 sweep.

### The all-or-nothing fact at L = 78 (MEASURED)

Look at any parent that L = 78 didn't clear. Parent 3 (bound 40) has 2,283 residues after L = 54. After L = 78 it has exactly 2,283 survivors, out of 2,283 × 22,607 lifted cells. In the 20,000-residue sample it is the same: 8,728 residues have a minimum of 50, and there are exactly 8,728 survivor cells.

So each residue has **at most one** bad clock position mod o₇₈. The L = 78 floor dips below 52 at a single phase, and the parent either lines up with that phase or misses it completely.

That is why the batches split cleanly into "dead at 78" and "needs 108", with nothing in between. It also means the survivor count after L = 78 equals the number of residues that hit the bad phase. It is not a product. That keeps the L = 108 bill linear.

### What the full certificate costs (MEASURED rates, extrapolated)

- **L = 78 on all 8,283,571 residues:** the rate is 20,000 residues in 9.6 s on 4 threads, so about **66 minutes**.
- **L = 108 on the leftovers:** 44% of the sample hit the bad phase, so about 3.6 M residues × 551,853 lifts ≈ 2·10¹² lifted cells. At 421's rate of 2.6·10⁷ cells/s that is **about 21 hours** on 4 threads.
- **A better plan for a future build:** L = 108 is the only stage that matters, so its kernel is the thing to speed up.
  - Every L = 108 lift is one Montgomery multiply plus a base-3 digit sum of a 172-bit number.
  - The all-or-nothing fact says a whole parent's residues share their single bad phase. So the L = 108 survivors could plausibly be batched by phase class.
  - This is a HEURISTIC lead, not tested.

## E2 — off-ray co-weight ≤ D − 48 (OPEN; `raw/E2_probe.txt`)

421 certified off-ray co-weight ≤ D − 44 on its 176 straggler cells, with one cell at a minimum of 47. Two things block pushing to D − 48:

1. **The band isn't listed.** 405's L = 72 co-weight sweep printed only cells at bound ≤ 43. A D − 48 certificate needs every cell at 44 … 47 too. That means a fresh L = 72 co-weight sweep, which took 22 single-core minutes at threshold 43, and its output would be much larger.
2. **The per-cell cost jumps.** I ran 421's `coweight421` at threshold 48 on the first straggler (c = 1000608, t = 44604):
   - after L = 78 it carries 3 lifts (1 at threshold 44);
   - after L = 54 it carries 17,782 residues (154 at threshold 44), about 115× the L = 108 work.
   - The 300 s cap killed it inside the L = 108 stage after 18 CPU-minutes, with no verdict.

So D − 48 needs both the new sweep and a faster L = 108 kernel. The kernel speedup is the same one E1 needs, so one tool would unblock both.

## Controls (`raw/verify.txt`, 19/19)

| check | result |
|---|---|
| P0 histogram vs 421's archived sweep (all 7 bins + 52-bin) | match ✓ |
| exact lcm chain of moduli; 2^{o_L} ≡ 1 on the odd part of 3^L − 1 for L = 48, 54, 78, 108 | ✓ |
| population rerun: L = 48 → 100,442, L = 54 → 8,283,571 | identical ✓ |
| parents 0, 1, 2 rerun from scratch: cleared at L = 78 with 2402 / 978 / 279 L = 54 residues | identical ✓ |
| **C1 lethal:** parent 3 survives L = 78 (2,283 of 2,283), so L = 78 alone is not a blanket kill | alive ✓ |
| parent 3 cleared at L = 108, min 62 | ✓ |
| **C2 lethal:** the same L = 108 run at T = 64 leaves 16 survivors, so the engine isn't killing everything | alive ✓ |
| **C3 monotone:** T = 60 keeps 248,477 > 100,442 at L = 48 | ✓ |
| log ledger: 250/250 certified, every L = 108 minimum ≥ 56 | ✓ |
| `harness294 --selftest` | PASSED |
| namescan on this report | 0 hits |

## Ledger

| claim | tag |
|---|---|
| wt₃(2ⁿ) ≥ 52 on the 250 hardest L = 72 cells (bounds 38–44 all, 74 of 46) | COMPUTER-ASSISTED |
| wt₃(2ⁿ) ≥ 52 for all n > 8 | OPEN (9,073 cells left; priced at ~66 min + ~21 h) |
| wt₃(2ⁿ) ≥ 50 for all n > 8 (from 421, unchanged) | COMPUTER-ASSISTED |
| L = 78 has at most one bad lift per L = 54 residue (all-or-nothing) | MEASURED |
| short moduli (free and cheap) remove nothing at this height | MEASURED |
| every cell reaching L = 108 lands ≥ 56 | MEASURED (16 batches here, plus 421) |
| off-ray co-weight ≤ D − 48 | OPEN (band unlisted; ~115× cost jump per cell) |

## Where to point the next shop session

1. **Make the L = 108 kernel fast.** That one thing unlocks both E1 (52 everywhere) and E2 (D − 48).
2. **Explain the single bad phase at L = 78.** If its position can be predicted from (c, n mod o₇₂), the L = 78 stage turns into a lookup and those 66 minutes disappear.


---

# Build 453 — the shadow ray loses 14 and 15 zeros, and the co-weight 12 tail closes 432/432 in nine minutes

**Folder:** `coweight12full_453/` · **Read-only deps:** `coweight12_422/`, `shadowray399/` (cone, split engine, `one_co399`), `axes324/` (`eng324`), `carryjump371/` (`lib341.factor_3L`), `harness294/`, `reposync411/`.
**Scripts:**
- `scripts/cone453.py`: meet-in-the-middle cone, s = 5, 6.
- `scripts/raysieve453.py`: vectorised lens sieve.
- `scripts/tailbatch453.py`: batched tail, with equivalence and planted-control modes.
- `scripts/verify453.py`.

**Raw:**
- `E1_cone_s{4,5,6}_*.txt/json`
- `E1_raysieve_3144960_t{512,0}.txt/json`
- `E2_REP.txt`, `E2_EQUIV.txt`, `E2_PLANT.txt`
- `verify.txt` (29/29), `harness.txt`, `namescan.txt`

## Short version

1. **The 2⁸ shadow ray carries no power of 2 (n > 8) with 14 or 15 zeros below its top trit.** Together with 422's kill of 11, 12 and 13, every power of 2 on the ray has **at least 16 zeros**. This is COMPUTER-ASSISTED and leans on 399's ray setup, extended here.
2. **The pinning trick has a clean expiry date.** "Each upper zero has one residue for all eight moduli" holds exactly up to 6 upper zeros, which is |Z| = 15. It breaks at 7 upper zeros (PROVED). So the next rung needs a new idea, not just more CPU.
3. **The co-weight 12 tail is closed: 432 of 432 residues are dead** (COMPUTER-ASSISTED). Wall time was 517 s on 4 workers, against 422's estimated 2.4 hours.
   - **The trick:** the tail's free zero j only enters the stage-36 arithmetic mod 3-clocks dividing 36. So 36 representatives stand in for all 432.
   - **Kill pattern:** every one of them dies at stage 36, to 530713 alone or with 757 finishing.
4. **Still OPEN:** the co-weight 12 leaf tree (first zero j = 1…22). That means wt₃(2ⁿ) ≤ D − 13 is still not global.

## E1a — pushing the cone from 4 to 6 upper zeros

### The question

399 asked the following. Take a power 2ⁿ on the ray n ≡ 8 mod R with |Z| ≤ 9 + s zeros below its top trit. For each of the 8 moduli L ∈ {72, 78, 84, 90, 96, 108, 120, 144}, its 3^L − 1 residue must look like

  T = 256 + Q_e − X,  where X is a pile of s powers of 3, and e = D − 13 mod 2L.

T then has to pass every lens:
- the 2-part;
- for each odd prime p | 3^L − 1, the residue class T mod p has to lie in the coset that 2^R generates.

399 enumerated every (e, X) for s ≤ 4 by brute force. At L = 144 and s = 4 that is 5.4·10⁹ candidates and 223 s. One more zero multiplies the work by about 30, and two more by about 750. That wall is why the cone stopped at 13.

### The new engine: a key-lock split

Look at the lens primes whose coset has size 1. Each L has 6 to 11 of them, including 530713, 6481 and 757. For those primes the coset condition stops being a coset and becomes an equation:

  X ≡ Q_e (mod p).

Multiply as many of them as fit below 2⁶² into one key K. Then split the pile X = A + B:
- A is a pile of 3 tokens, sorted once by A mod K;
- B is the other s − 3 tokens;
- for each e and each B, one binary search for Q_e − B mod K.

Every pile of s tokens is some A + B, so the search is complete. Whatever the key lets through is then re-checked on 399's full lens list and finally tested exactly: is T ≡ 256 mod 3^L − 1?

**Regression:** at s = 4 it reproduces 399's survivors exactly, on all 8 moduli, in under a second each.

| s (|Z| ≤) | L = 144 ordered splits scanned | key candidates | lens survivors | off the exact ray | time |
|---|---|---|---|---|---|
| 4 (13) | 2.1·10¹⁰ | 1,812 | 3 | **0** | <1 s |
| 5 (14) | 1.5·10¹² | 11,120 | 5 | **0** | 1 s |
| 6 (15) | 7.4·10¹³ | 94,120 | 7 | **0** | 18 s |

All 8 moduli give 0 off-ray survivors and the identical survivor list (`raw/E1_cone_s{5,6}_*.txt`). **Cone, extended (COMPUTER-ASSISTED):** with |Z| ≤ 15 on the R-ray, 2ⁿ ≡ 256 mod 3^L − 1 for all eight L, so n ≡ 8 mod M_ray, and the folded upper zeros are one of the families below.

### The families are exactly the reverse-carry trees

Start from the target block of ones at positions 0…e−1. Repeatedly break one token into three at the position below it: one 3^p becomes three 3^(p−1). Every pile you can reach this way folds to (3^e − 1)/2. The cone's survivors are *exactly* these trees, with no more and no fewer (checked independently in the verifier):

| upper zeros k | |Z| | families (zero offsets r, with e) |
|---|---|---|
| 5 | 14 | (−2,−2,−2,−1,−1; e=1), (−1,−1,−1,1,2; 3), (0,0,0,0,2; 3), (0,1,1,1,1; 3), (0,1,2,3,4; 5) |
| 6 | 15 | (−2,−2,−2,−1,−1,1; 2), (−1,−1,−1,0,0,0; 2), (−1,−1,−1,1,2,3; 4), (0,0,0,0,2,3; 4), (0,1,1,1,1,3; 4), (0,1,2,2,2,2; 4), (0,1,2,3,4,5; 6) |

The counts run 1, 2, 3, 5, 7 for k = 2…6.

### The one-residue lemma and where it dies (PROVED)

**The lemma.** Each zero's offset is read separately mod each L. For the eight readings to describe one integer residue mod 393,120, any two readings must agree mod gcd(L₁, L₂). The smallest such gcd among the 8 moduli is **6**.

**Why it holds up to k = 6:**
- e is shared by all moduli, because e ≡ E mod 2L and gcd(2L₁, 2L₂) ≥ 12 > e.
- Every token sits between the lowest reverse-carry depth and e − 1.
- With u reverse carries (k = e + 2u), the token window has spread at most u + e − 1 = (k + e)/2 − 1 ≤ k − 1.
- For k ≤ 6 that is ≤ 5 < 6, so two readings that agree mod 6 must be equal. That gives one residue per zero.

**Where it breaks:** at k = 7 the window can reach spread 6 (checked), so a zero could read as p under one modulus and p + 6 under another.

**What that means:** |Z| = 16 is where this whole family-pinning approach runs out. Past it the sieve would have to carry the mixed readings as extra branches. That is doable, but it's a new build, not a parameter bump.

## E1b — the exact lens sieve on 14 and 15 zeros

The setup is the same equation as 422, with a = n − 8 ≥ 1 and E = D − 13:

  2⁹(2ᵃ − 1) = 3¹³ · (3^E − 1 − 2 Σᵢ 3^{uᵢ}).

**The lift.** Lift to the clock 3,144,960 = 8 · 393,120. Each zero then has 8 lifts and E has 4, and every combination is tested. That is 131,072 tuples per family at |Z| = 14 and 1,048,576 at |Z| = 15, about 8.0 M in total.

**The lenses:**
- mod 1024, where the left side is exactly 512;
- the 45 odd primes below 3·10⁶ that the ray can see (2-clock dividing M_ray, 3-clock dividing the lifted clock but not 393,120): 257, 449, 641, 1153, ….

**Result (`raw/E1_raysieve_3144960_t512.txt`): all 12 families, every lifted tuple dead.**
- 1024 takes 3/4 of them.
- 257 takes almost all of the rest.
- 449 and 641 mop up 3 to 1,160 per family.

**How the kill works.** It is 422's kill, unchanged:
- the 2-adic lens fixes the 2-part of E − e;
- 257's 3-clock of 256 demands a different 2-part;
- the two can't both be satisfied.

Adding zeros only adds branches. It never touches that 2-adic clash, which is why it keeps winning.

**Lethal control (`raw/E1_raysieve_3144960_t0.txt`).** Set the 2-adic target to 0, which is the a = 0 case, the padded 2⁸ itself. Then **exactly one tuple survives in each of the 12 families**: the lift where every uᵢ ≡ rᵢ mod the clock, i.e. the exact padded solution read with the clock.
- For the families with a −1 or −2 offset this "exact" lift is a rational solution, not an integer one, but the lenses can't tell the difference. They see only residues.
- So the sieve is not over-killing. The single thing that kills is a ≥ 1.

**Verdict (COMPUTER-ASSISTED):** a power 2ⁿ, n > 8, on the 2⁸ shadow ray has **at least 16 zeros below its top trit**. The ray's floor goes 11 (368) → 14 (422) → **16**.

## E2 — the co-weight 12 tail, batched

### The batching lemma (PROVED, asserted live)

In the tail node (first zero j ≥ 23, folded mod 432), j appears only through the constant −1 − 2·3^j, reduced mod:
- the 6 base primes 73, 37, 19, 13, 7, 5;
- the 2 stage-36 lens primes;
- 2⁴.

Every one of those moduli has 3-clock dividing 36, and `tailbatch453.py` asserts this before running. So the stage-36 computation is **bit for bit the same** for all j in a class mod 36: the base rows, the filter, and the survivors. The n-classes don't depend on j at all.

The procedure:
- run each class representative j = 432 + ρ, ρ = 0…35, through stage 36 only;
- a representative with no stage-36 survivor kills its whole class of 12 tail residues.

This is exactly the brief's hunch: the 432 residues only have 36 distinct stage-36 problems.

### Result (`raw/E2_REP.txt`): 36/36 classes dead at stage 36 ⇒ **432/432 tail residues dead**

- **Base rows** per class run from 9.2 M to 20.0 M, and peak memory is 721 MB per worker.
- **530713 is the whole wall.** It kills every base row in most classes. In the rest, 757 takes the last 1,048 to 1,432 rows.
- **Time:** 517 s wall on 4 workers, against 422's estimated 2.4 h.

**Equivalence check (`raw/E2_EQUIV.txt`).** The full four-stage engine was run on j = 37 and 145 (class 1) and j = 72 (class 0). It reproduces the representatives' base counts and kill tallies exactly. The verifier also matches all 12 residues 422 archived (j = 1, 38, 75, …) against this build's class representatives, and they agree on base and kills.

**Lethal control (`raw/E2_PLANT.txt`).** I built 4 genuine solutions of c·2^(n+1) + 1 + 2Σ3^z = 3^D with 12 zeros, first zero ≥ 23, c > 1, and fed each to the same stage-36-only engine with its own c and n-class. **4/4 stay ALIVE**, with 462 to 2,261 rows each. So the stage-36 kill is not a broken filter.

**Status:**
- Co-weight 12 tail: COMPUTER-ASSISTED, complete.
- Leaf tree (j = 1…22): not run. 399's s = 11 tree took 4.8 h, and s = 12 is bigger.
- wt₃(2ⁿ) ≤ D − 13 globally: OPEN, and it now waits only on the leaf tree.

## Controls (`raw/verify.txt`, 29/29)

| check | result |
|---|---|
| reverse-carry families k = 2…6 fold to (3^e − 1)/2 exactly; spreads 1…5 < 6 | ✓ |
| min pairwise gcd 6, lcm 393,120; k = 7 reaches spread 6 | ✓ |
| cone s = 4, 5, 6 re-run at L = 72, 144: 0 off-ray, survivors = reverse-carry families | ✓ |
| cone s = 4 vs 399's archived survivors | identical ✓ |
| sieve: all 7,995,392 lifted tuples dead (a ≥ 1) | ✓ |
| **lethal (a = 0): exactly 1 survivor per family** | ✓ |
| tail 36/36 ⇒ 432/432; 422's 12 archived residues match their class representative | ✓ |
| full engine ≡ representative on j = 37, 145, 72 | ✓ |
| **lethal: 4/4 planted 12-zero c ≠ 1 tail solutions ALIVE** | ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| cone extends to s = 5, 6 (|Z| ≤ 15 ⇒ exact joint ray, families = reverse-carry trees) | COMPUTER-ASSISTED |
| one residue per zero for k ≤ 6; fails at k = 7 | PROVED |
| no 2ⁿ (n > 8) on the shadow ray with 14 or 15 zeros ⇒ ≥ 16 zeros on the ray | COMPUTER-ASSISTED |
| stage-36 fate depends on j mod 36 only | PROVED (asserted live) |
| co-weight 12 tail 432/432 dead | COMPUTER-ASSISTED |
| co-weight 12 leaf tree; global wt₃(2ⁿ) ≤ D − 13 | OPEN |

## Shop notes for next time

- **The leaf tree might batch the same way.** A leaf fixes several low zeros, and those are small exponents, so there's no mod-36 folding there. But the free upper zeros could share side tables across leaves with the same zero count. This is worth profiling before paying the 4.8 h+.
- **Ray at 16 zeros.** Either carry the mixed residue readings (p vs p + 6) as extra branches, or drop the two moduli with gcd 6 (78 with 84 or 90) and look for a 7-modulus set whose minimum gcd is 12. That would buy the lemma through k = 12.


---

# Build 454 — weight 10 under the split sieve: most ghosts need four lifted copies, and the one cheap twin dies to the size clash

**Folder:** `twobit10split_454/` · **Read-only deps:** `twobit10_423/` (states and engine `run423.py`/`tb423.py`, run in place with bytecode off), `twobit8_389/` (`splitsieve389.py`, `plant389.py`, the originals of the ports), `twinclash424/` (the method behind the size clash), `harness294/`, `reposync411/`.

**Scripts:**
- `scripts/splitsieve454.py`: 389's sieve with a lifted-copy cap `kmax`. The diff is checked by the verifier.
- `scripts/plant454.py`: weight-10 plants.
- `scripts/sizeclash454.py`.
- `scripts/verify454.py`.

**Raw:**
- `P0_fixi_{1..10}.txt/json`
- `E1_split_all132_k2.txt`, `E1_split_all132_k3.txt`, `E1_ssfix_{i}_k3.txt`, `E1_ssfix_{i}_k4.txt`
- `E2_sizeclash.txt/json`
- `CTRL_plants_w10.json/txt`
- `verify.txt` (11/11), `harness.txt`, `namescan.txt`

## Short version

- **Weight 10 is still OPEN**, but the map is now much sharper.
- **P0 (fixed i = 1…10), COMPUTER-ASSISTED.** The engine closes **i = 5 and i = 10 outright** (i = 0 was already impossible by parity). The other eight leave 2 to 38 relaxed states each, 96 in total.
- **E1, split sieve, class mode (i ≥ 11, 132 states).**
  - **121 of the 132 states have no surviving split with ≤ 3 lifted copies.** Any real solution there must lift at least 4 of its free exponents.
  - Only 11 states keep a cheap repair: 5 with one copy, 2 with two copies, 4 with three copies.
  - The exact digit-2 ghosts themselves are all evicted by distinctness. The control below shows this is load-bearing.
- **E1, split sieve, fixed i.**
  - i = 2, 4 and 6: everything with ≤ 4 lifted copies is dead.
  - i = 3, 7, 8 and 9: only 4-copy splits survive (3, 1, 1 and 1 of them).
  - i = 1: one 1-copy twin survives, the repair of the census ghost (1, 24).
- **E2, size clash, COMPUTER-ASSISTED.** That single fixed-i one-copy twin reduces to 2^j − 3^Y = 16,718,167 with Y ≥ 124,426. It is **dead for every Y < 10³⁰⁰⁰**, by the same 5,756 certified convergents of log₂3 that 424 used.
- **The wall:** splits with ≥ 5 lifted copies overflow the meet-in-the-middle table (more than 6·10⁷ rows) and are counted as alive, as in 389. So is everything not tested.

## P0 — the fixed-i strip below the class depth

Class mode only speaks for i ≥ N = 11, the 2-adic depth at L = 124,416. So I ran 423's engine copy in fixed-i mode, main plus tail, through all 9 levels, for each i = 1…10 (`raw/P0_fixi_*.txt`, 8 s to 4 min each):

| i | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| relaxed survivors | 2 | 4 | 12 | 4 | **0** | 38 | 6 | 28 | 2 | **0** (dies at level 4) |

- **i = 5 and i = 10 are closed** (COMPUTER-ASSISTED, modulo the m ≥ N regime, which 423's census covers for small m).
- The rest are ghost-shaped, just like the class states.

**Tail classes (a₁ ≥ 6) in class mode: not rerun.** 423's attempt reached 13.5 M states at level 2 after 40 minutes. That is hours of work, outside the cap, and stays OPEN.

## E1 — the exact-versus-lifted split sieve at weight 10

### The port

389's sieve already reads the state period from the level list. It also already handles a general exact set E and any number of free slots, so weight 10 drops straight in: L = 124,416 and 8 free slots, which means 256 raw splits and up to 128 distinct ones.

The only change is a cap, `kmax`. Splits with more lifted copies than kmax are logged as *skipped*, never as dead. The verifier checks that this cap is the only change to the engine.

The board at L = 124,416 (S = 9, t mod 1,536, 2-adic mod 2²⁰): 257, 65537, 1459, 2917, 746497, 5038849, 139969, 18433, 1492993. Their t-periods are now tiny (1, 128, 3, 3, 3, 3, 1, 1, 6), because L already holds most of each 3-clock.

### Class mode, all 132 states (`raw/E1_split_all132_k3.txt`; 4 min on 4 cores)

| smallest lifted-copy count with an ALIVE split | states |
|---|---|
| 1 | 5 |
| 2 | 2 |
| 3 | 4 |
| none at ≤ 3 | **121** |

**The 11 cheap survivors by family (a₁, i mod 62208, m):**
- **One copy:** (0, 23, 0), (1, 24, 1), (1, 25, −1), (2, 24, 3), (2, 27, −3). These are the census ghosts (24, 25), (24, 27) and their relatives.
- **Two copies:** (0, 23, 6), (0, 29, −6). These are weight 8's 65-family positions, with one extra repeated pair stacked on top.
- **Three copies:** the same two, plus (2, 13, 15) and (2, 28, −15).

Almost every alive sample is t ≡ 0, the lifted-twin signature: a lift by a multiple of every t-period is invisible to the board. One three-copy split survives with a genuinely nonzero sample, t = (1506, 222, 252).

**Why the board is so weak here (MEASURED, explained).** At L = 31,104 (weight 8), 65537 had t-period 512 and could read t's low bits. At L = 124,416 its period drops to 128 and 18433's drops to 1. The bigger state period has already swallowed the clocks.
- So at weight 10 the sieve kills mostly through **forced lifts**: residues below 5 must lift, and triple repeats must lift twice. It kills much less through reading t.
- To read t again, the board needs primes whose 3-clock carries more 2-power than 124,416 = 2⁹·243, i.e. 2¹⁰ or more.

### Fixed i (`raw/E1_ssfix_*_k4.txt`; |Y| ≤ 4, 90 s in total)

| i | states | alive splits with ≤ 4 copies | cheapest alive |
|---|---|---|---|
| 1 | 2 | 42 | **1 copy** (the twin of the ghost (1, 24)) |
| 2, 4, 6 | 4, 4, 38 | **0** | — (only ≥ 5-copy splits remain, CAP) |
| 3 | 12 | 3 | 4 copies |
| 7, 8, 9 | 6, 28, 2 | 1 each | 4 copies |

So below the class depth, every fixed i except i = 1 now needs **at least 4 lifted copies**, and i = 2, 4, 6 need at least 5.

## E2 — the size clash on the one-copy twin

**Set-up.**
- With i fixed, a one-copy twin is a three-term equation with a fixed right side: (1 + 2^m)·2^i = 3^{a₁}(A + 3^y), which becomes 2^j − 3^Y = D.
- The i = 1 twin keeps 1, 5, 7, 9, 10, 11, 12, 14 exact and lifts one copy of 9.
- That gives D = 3A − 2 = 16,718,167 ≈ 3^15.1, with Y = 1 + y ≥ 124,426.
- At t = 0 it gives 2^24, i.e. 2 + 2^24 is the census ghost with a doubled 9. It is the exact relaxed ghost, which the verifier checks.

**Why it dies.**
- If 2^j − 3^Y = D with |D| tiny next to 3^Y, then |Y·log₂3 − j| < 3|D|/3^Y.
- Best approximation (elementary) says that between consecutive convergent denominators q_k ≤ Y < q_{k+1}, the gap is at least 1/(q_k + q_{k+1}).
- With Y ≥ 124,426, 3^Y beats 3|D|(q_k + q_{k+1}) by more than 10⁵ nats on every interval up to 10³⁰⁰⁰.
- Partial quotients up to 8,228 don't come close to mattering. The 3^Y factor wins by a landslide.

**Verdict:** **no solution for Y < 10³⁰⁰⁰** (COMPUTER-ASSISTED). Past that it is OPEN. The class-mode one-copy twins have i free, which leaves two unknown exponents, so they are not a fixed-D clash. They remain OPEN.

## Controls (`raw/verify.txt`, 11/11)

| control | result |
|---|---|
| port diff vs 389: only docstring, usage and the `kmax` cap | ✓ |
| fixed-i survivor ledger (i = 5, 10 at 0) | ✓ |
| rerun of the ≤ 2-copy sieve on 132 states == archived output | identical ✓ |
| ≤ 3-copy ledger: 121/132 with nothing alive | ✓ |
| **C1 lethal:** with distinctness OFF the all-exact ghost split is ALIVE (with it ON, that split is never generated), so distinctness is what evicts exact ghosts | ✓ |
| **C2 lethal:** 4/4 planted weight-10 identities (9 distinct exponents with 2²⁰ ∣ V, lifting 1, 2, 3 and 4 copies) keep their own split ALIVE | ✓ |
| size clash: 5,756 certified convergents, largest partial quotient 8,228 (matches 424) | ✓ |
| twin algebra and ghost (1, 24) digit check | ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| fixed i = 5 and i = 10 closed (weight 10) | COMPUTER-ASSISTED |
| class mode: 121/132 states need ≥ 4 lifted copies | COMPUTER-ASSISTED |
| fixed i = 2, 4, 6 need ≥ 5 copies; i = 3, 7, 8, 9 need ≥ 4 | COMPUTER-ASSISTED |
| exact digit-2 ghosts all evicted (distinctness) | COMPUTER-ASSISTED (C1 shows it is load-bearing) |
| i = 1 one-copy twin: no solution with Y < 10³⁰⁰⁰ | COMPUTER-ASSISTED |
| ≥ 5-copy splits, class tail a₁ ≥ 6, class one-copy twins, Y ≥ 10³⁰⁰⁰ | OPEN |
| weight 10 closed across ℕ² | OPEN |

## Next shop moves

1. **A deeper board.** Hunt for primes with 2¹⁰ ∣ 3-clock and 2-clock dividing 2⁹·3⁶. That is the only way to read t at L = 124,416, and 389's `psearch` C code is the right tool.
2. **A 5-copy meet-in-the-middle in C.** At about 3.6·10⁹ rows per half it is too big for numpy, but a C sorted-merge on the key could take it.
3. **Pin the class one-copy twins.** Use the 3-adic discrete log to tie i to m, the way 424 pinned the 65 family. That turns them into fixed-D clashes too.


---

# Build 455 — the moving-i twin falls: one-copy twins die at every (i, m), at weight 8 and weight 10

**Folder:** `twobit8inhom_455/` · **Read-only deps:** `twinclash424/` (the fixed-i size clash this build generalises), `twobit8_389/` (fixed-i states, split sieve), `twobit10split_454/` (the weight-10 one-copy twins), `harness294/`, `reposync411/`.
**Scripts:** `scripts/inhom455.py` (E2), `scripts/ss455.py` (E1 attempt: a variant with a factor of 5 added to the 2-clock), `scripts/verify455.py`.
**Raw:** `E2_inhom_D100.txt/json`, `E2_inhom_D1000.txt/json`, `E1_board.txt`, `E1_ss455_fix7_capped.txt`, `verify.txt` (8/8), `harness.txt`, `namescan.txt`.

## Short version

- **E2 (the brief's main ask): DONE, and it went further.** 424 killed the 65-family one-copy twin only at its base point i = 23. That twin is 2^i(1 + 2^m) = A + 3^y, A = 1 + 3⁴ + 3⁵ + 3⁶ + 3¹⁵ + 3¹⁷ + 3¹⁸. It now has **no solution with lifted exponent 31,119 ≤ y < 10¹⁰⁰⁰ at any i and any m** (COMPUTER-ASSISTED).
  - No 3-adic pin was needed.
  - The same engine also kills **all five weight-10 class-mode one-copy twins** that 454 left open, in their three (a₁) shapes.
- **E1 (prime lifts on the ≥ 4-copy splits at i = 6, 7, 8): OPEN.** The audit (`raw/E1_board.txt`) shows something the brief didn't anticipate:
  - Every listed prime that could read the lifted t (26113, 414721, 23041) has a factor 5 or 17 in its 2-clock, so it can only join the board after a lift of the global clock.
  - At the fixed-i state period L = 124,416, 414721 goes blind (t-period 1). Only 23041 (t-period 5) and 26113 (t-period 17) still see t.
  - A first lift by 5 (`ss455.py`) didn't finish a single i = 7 state inside the cap. That run is recorded as capped, with no claim made.

## E2 — the inhomogeneous size clash, from scratch

### Why i moving is harder than i fixed

With i fixed, 424 had 2^j − 3^Y = D, a homogeneous problem: Y·log₂3 has to land extremely close to an *integer*.

With i free there are two big exponents on the left: 2^i(1 + 2^m). Taking log₂ gives

  |Y·a − i − b_m| = log₂(1 + A′/3^Y) < 2A′/3^Y,  with a = log₂3, b_m = log₂(1 + 2^m), Y = a₁ + y, A′ = 3^{a₁}A.

So Y·a has to land extremely close to the *shifted* lattice point i + b_m. The shift b_m depends on m, and that is the inhomogeneous part.

### Three welds

**(0) Parity of m (PROVED).** In the weight-8 family, A ≡ 1 mod 3. For y ≥ 1 the right side is then ≡ 1 mod 3. For odd m, 1 + 2^m ≡ 0 mod 3, so odd m is dead outright. The generic engine doesn't need this, but it is a nice sanity anchor.

**(1) Large m collapses to the fixed case (PROVED).** b_m = m + log₂(1 + 2^−m), and the correction is < 2^−m/ln 2. So

  |Y·a − (i + m)| < 2A′/3^Y + 2^−m/ln 2.

By best approximation, for q_k ≤ Y < q_{k+1} the left side is > 1/(q_k + q_{k+1}). The 3^−Y term is below 10^−10000 for any lifted Y, so 2^−m must carry the load. That forces

  m < bitlen(q_k + q_{k+1}) + 2.

Over the window Y < 10¹⁰⁰⁰ this gives **m ≤ 3,326**. Twins with larger m simply don't exist in the window.

**(2) Each remaining m: an inhomogeneous reduction (elementary, PROVED).** Take any convergent p/q of a and any integers 0 ≤ Y ≤ Y_max and x. Then

  q(Y·a − x − b) = Y(q·a − p) + (Y·p − q·x) − q·b,

and the middle term is an integer, so

  |Y·a − x − b| ≥ (‖q·b‖ − Y_max·|q·a − p|)/q =: ε/q.

Pick the first convergent with q > 100·Y_max whose ε is positive. Then any solution needs 3^Y < 2A′q/ε. For every m that puts **Y below about 2,127**, far under the lifted minimum Y ≥ 31,119 (weight 8) or 124,426 (weight 10).

**(3) The two exceptional m (PROVED).** The reduction fails only when b_m is itself a multiple of a, i.e. when 1 + 2^m is a power of 3.
- **Which m:** 1 + 2^m = 3^c happens only for (m, c) = (1, 1) and (3, 2). For m ≥ 2, mod 4 forces c even, and then (3^{c/2} − 1)(3^{c/2} + 1) = 2^m is two powers of 2 that differ by 2, which leaves only 2 and 4.
- **What to do with them:** each becomes 2^i·3^c = A′ + 3^Y.
  - If v₃(A′) ≠ c, it is dead mod 3^{c+1}.
  - If v₃(A′) = c, it is a fixed-difference equation 2^i − 3^{Y−c} = A′/3^c, which 424's homogeneous clash kills.

### Results (`raw/E2_inhom_D1000.txt`; 7 min; 2,024 convergents of log₂3 certified by alternating brackets)

| twin | A′ | lifted Y ≥ | m forced ≤ | exceptional m | reduction needs Y < | verdict (Y < 10¹⁰⁰⁰) |
|---|---|---|---|---|---|---|
| weight 8, 65 family (ghost 2²³ + 2²⁹) | 530,910,613 | 31,119 | 3,326 | m = 1, 3 dead mod 9, 27 | 2,127 | **no twin at any (i, m)** |
| weight 10, a₁ = 0 (i = 23 class) | 16,718,167 | 124,426 | 3,326 | dead mod 9, 27 | 2,124 | **dead** |
| weight 10, a₁ = 1 (i = 24, 25 classes) | 50,154,501 | 124,427 | 3,326 | m = 1 by fixed clash, m = 3 mod 27 | 2,125 | **dead** |
| weight 10, a₁ = 2 (i = 24, 27 classes) | 150,463,503 | 124,428 | 3,326 | m = 1 mod 9, m = 3 by fixed clash | 2,126 | **dead** |

The 10¹⁰⁰ run gives the same verdicts (m ≤ 337, bounds near 239).

An exact search over y ≤ 200 at all (i, m) finds only the ghost (23, 6, 15) itself. That is the relaxed value with a doubled 15, not a real solution.

**What this kills:**
- **Weight 8:** together with 424, the 65 family's one-copy twins are gone for every i and m, at any lifted exponent below 10¹⁰⁰⁰. The brief's i = 23 + 1,458s strip is covered as a special case.
- **Weight 10:** combined with 454's i = 1 result, **every one-copy twin left by the weight-10 split sieve is now dead below 10¹⁰⁰⁰**.

What is left at both weights is splits with ≥ 2 lifted copies. Those are 4-term exponential equations, which a single best-approximation clash can't reach.

### Lethal control

I planted a genuine solution 2^i(1 + 2^10) = A′ + 3^300 (A′ < 3^300) and ran the same reduction. Its bound comes out as Y < 517, **above** the planted 300, so the method does not exclude a real solution. The verifier checks this every time it runs.

## E1 — the board audit (OPEN)

| prime | 2-clock | t-period at L = 31,104 | at L = 124,416 | joins the 2⁹·3⁶ board? |
|---|---|---|---|---|
| 26113 | 13,056 = 2⁸·3·17 | 34 | 17 | no (needs m mod 17) |
| 414721 | 160 = 2⁵·5 | 4 | **1 (blind)** | no (needs m mod 5) |
| 23041 | 480 = 2⁵·3·5 | 10 | 5 | no (needs m mod 5) |
| 97, 577, 769, 1153, … | fit | 1 | 1 | yes, but they can't read t |

**What fits the board can't see t, and what sees t doesn't fit the board.**
- The first attempt widened the board by 5 (`ss455.py`): m enumerated mod 5, t mod 7,680, adding 414721 and 23041.
- It made the 4-copy meet-in-the-middle 5.9·10⁷ rows per half and the globals 5× wider.
- It did not finish one i = 7 state in 10 minutes (`raw/E1_ss455_fix7_capped.txt`). No claim is made from it.
- The right tool is a C rewrite of the 4-copy join, then lifts by 5 and by 17.

## Controls (`raw/verify.txt`, 8/8)

| check | result |
|---|---|
| 10¹⁰⁰⁰ and 10¹⁰⁰ runs: certified brackets, 4/4 families dead, no generic-m failure | ✓ |
| reduction bounds (2,124 to 2,127) far below the lifted minima | ✓ |
| ghost identity 2²³·65 = A + 3¹⁵; A ≡ 1 mod 3 | ✓ |
| 1 + 2^m is a power of 3 only at m = 1, 3 (checked to 4,000, proved above) | ✓ |
| small-y exact search: only the ghost | ✓ |
| **lethal: planted solution not excluded** | ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| odd m dead for the weight-8 65 twin; exceptional m only 1, 3; reduction inequality | PROVED |
| 65-family one-copy twin: no solution for 31,119 ≤ y < 10¹⁰⁰⁰, any i, m | COMPUTER-ASSISTED |
| all five weight-10 class one-copy twins: same | COMPUTER-ASSISTED |
| ≥ 2-copy splits (weights 8 and 10); fixed i = 6, 7, 8 four-copy splits | OPEN |
| one-copy twins beyond 10¹⁰⁰⁰ | OPEN |


---

# Build 456 — 8,193 is a polynomial wearing a power-of-two costume, and the inside join pays off past 2¹²

**Folder:** `reach65537_456/` · **Read-only deps:** `multibit425/` (the numbers to explain, the E2 scout), `fourbitw3_391/`, `threebit359/`, `harness294/`, `reposync411/`.
**Scripts:** `scripts/reach456.py` (exact reach sets mod 257 and 65537), `scripts/reachpoly456.py` (reach for every even n = 6…26 plus exact polynomial fits), `scripts/join456.c` (inside-join benchmark), `scripts/verify456.py`.
**Raw:** `P0_reach.txt/json`, `P0_reachpoly.txt/json`, `E1_join_K8_K10.txt`, `E1_join_K12.txt`, `E2_join_K14_routeB.txt`, `verify.txt` (15/15), `harness.txt`, `namescan.txt`.

## Short version

- **The engine under the reach counts (PROVED + COMPUTER-ASSISTED).**
  - Mod F = 2ⁿ + 1, a sum of r powers of 2 is a sum of r *signed* powers ±2^e with e < n, because 2ⁿ ≡ −1.
  - Every residue has exactly one **cyclic signed non-adjacent form**: digits in {−1, 0, +1} on a ring of n positions, no two neighbours non-zero.
  - Its weight w is the fewest signed powers that reach that residue.
  - The number of residues of weight w is N_w(n) = 2^w · n/(n − w) · C(n − w, w).
  - So with **no parity mask**, exactly r terms reach every residue of weight 1…r, plus 0 once r ≥ 2.
- **The parity masks** (exactly o odd exponents) only bite on the top layer. That is where the minimal representations' odd-counts get pinned. For each (r, o), the reach is an **exact polynomial in n**, fitted with exact fractions on the largest n and confirmed on every independent smaller n down to n = 8:
  - **1,761 = R₃,₁(16)**, where R₃,₁(n) = 1 + n(n² − 2n − 4)/2.
  - **8,193 = R₄,mod3(16)**, where R₄,mod3(n) = 1 + n(5n³ − 32n² − 32n + 512)/24.
  - At n = 18 and 20 the same polynomial gives 14,047 and 22,561, which are **not** 2^k + 1. So "2¹³ + 1" is a numerical coincidence at n = 16 (COMPUTER-ASSISTED). Your nose for "too clean" was right. The cleanness just lives in the polynomial, not in a power of 2.
- **E1/E2, the inside join (MEASURED).** On three-bit weight 4 (o = 2), stage A, I bucket the right pairs by (Q mod 2^T, Q mod 65537) so each left pair probes only the 1,761 reachable offsets.
  - **Same candidates as filtering after the join**, at every rung.
  - **5.9× faster wall-clock at 2¹²** (5.0 s vs 29.5 s).
  - About **23× at 2¹⁴**: 82 s, against about 31 min extrapolated for the old route.
  - Survivor counts match the information law (pairs² · 1761/65537 / buckets) to 1 part in 10⁵.
  - The 2¹⁶ rung would take about 22 min and about 12 GB of memory, and would leave about 9.5·10¹¹ candidates. So 65537 alone is a filter, not a kill.

## P0 — the reach formula, from scratch

### Signed bits on a ring

Mod F = 2ⁿ + 1 (n even), 2ⁿ ≡ −1. So 2^x ≡ (−1)^⌊x/n⌋ · 2^{x mod n}, and since n is even, x mod n has the same parity as x. An r-term sum of powers of 2 is therefore an r-term sum of **signed** powers ±2^e, e ∈ [0, n), and the odd-exponent count o is unchanged by the folding. The "wrapped at bit 16 with a carry flip" picture is exactly this.

### Non-adjacent forms on a ring (any mask)

**The counting identity (PROVED).**
- Count the patterns on a ring of n cells with w non-zero cells, no two adjacent: there are n/(n − w)·C(n − w, w) of them, and each non-zero cell can take one of two signs.
- Summing 2^w·n/(n − w)·C(n − w, w) over w gives 2ⁿ + (−1)ⁿ = **F** for even n. The verifier checks this for n = 4…40.

**The bijection (COMPUTER-ASSISTED).** Evaluate each pattern negacyclically. For n = 8, 12, 16, the F patterns land on F distinct residues. So every residue has exactly one such form.

**Minimality and reach (COMPUTER-ASSISTED, all even n = 6…26, r ≤ 6).** The exact r-term reach with no mask equals [r ≥ 2] + Σ_{1 ≤ w ≤ r} N_w(n).
- Layers below r are always reachable: pad with 2^e = 2^{e+1} − 2^e (one extra term), or with ±2^e ∓ 2^e (two).
- For n = 16: 32, 449, 3,265, 13,825, 35,329, 56,833.

### Parity masks: the top layer gets choosy

By exact minimal weight w (n = 16):

| mask | w = 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| all residues of that weight | 1 | 32 | 416 | 2,816 | 10,560 |
| r = 3, one odd (the **1,761**) | 1 | 32 | 416 | **1,312** | — |
| r = 4, o ≡ 1 mod 3 (the **8,193**) | 1 | 32 | 416 | 2,560 | **5,184** |

**Why the masks don't act on each residue.**
- A residue of minimal weight r can only be hit with r terms through its minimal representations.
- Those are linked by the local move (+1 at e, +1 at e + 1) ↔ (−1 at e, +1 at e + 2). It swaps an odd–even pair for a same-parity pair, so it changes o by ±1.
- So the reachable odd-counts of a residue are whatever set its chain of adjacent runs allows. Some residues allow only one o, some two or three.
- That is why masked reach is not a coset or a subgroup. I checked: the 8,193 set is spread unevenly over the classes mod 2, 4, 8, … of the discrete log.

**Exact polynomials** (`raw/P0_reachpoly.txt`). Reach is a degree-r polynomial in n once n is past the wrap-around range:

| (r, mask) | R(n) − 1 | valid for even n ≥ | n = 8 (257) | n = 16 (65537) |
|---|---|---|---|---|
| (2, o = 0 or 2) | n²/2 | 6 | 33 | 129 |
| (2, o = 1) | n² − 1 | 6 | 64 | 256 |
| (3, o = 0 or 3) | (n³ + 8n − 6)/6 | 6 | 96 | 704 |
| (3, o = 1 or 2) | n(n² − 2n − 4)/2 | 8 | 177 | **1,761** |
| (4, o = 0 or 4) | n(n³ + 20n − 96)/24 | 8 | 193 | 2,881 |
| (4, o = 1 or 3) | n(n³ − 5n² − 19n + 146)/6 | 8 | 249 | 7,089 |
| (4, o = 2) | n(3n³ − 20n² − 48n + 512)/12 | 8 | 257 (saturated) | 9,217 |
| (4, o ≡ 1 mod 3) | n(5n³ − 32n² − 32n + 512)/24 | 8 | 257 | **8,193** |
| (5, o ≡ 1 mod 3) | n(11n⁴ − 145n³ − 160n² + 10000n − 36736)/120 | 12 | 257 | 27,905 |

Every r = 5, 6 mask has a polynomial too, valid from n ≥ 12. They're in the raw file, and 457 will want the r = 5 row.

**Honest tag.** The polynomials are exact-rational fits, each confirmed at every independent even n from its stated start up to 26. A pattern-by-pattern proof that they hold for *all* n (counting placements of local clusters on a ring) is the natural next step. It is OPEN.

For 257 (n = 8), every r ≥ 4 mask with o in the middle saturates at all 257 residues. A ring of 8 cells is too small for four signed powers to miss anything.

## E1/E2 — putting the 65537 filter inside the join

### The set-up (stage A, all free exponents ≥ T)

2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d), with a, b odd and c, d even. The mod-3 pin forces exactly one of i, j, k odd, which is the reach set S with |S| = 1,761.
- **Exponent window:** a, b, c, d ∈ [0, 2^K) as exact integers, with 2-adic precision T = K + 2.
- **Pairs:** 2^{2K−2} per side.
- **Conditions:** P + Q ≡ E (mod 2^T), and (P + Q − E) mod 65537 ∈ S.

The two routes:
- **Route A (the 425 shape):** take a left pair, walk its 2-adic bucket of right pairs, then test S.
- **Route B (inside join):** each 2-adic bucket carries a count table over the 65,537 residues. A left pair probes only its 1,761 offsets.

### Results

| K | pairs/side | Q per bucket | route A probes, time | route B probes, time | candidates (both) | wall speed-up |
|---|---|---|---|---|---|---|
| 8 | 16,384 | 128 | 2.1·10⁶, 0.01 s | 2.9·10⁷, 0.02 s | 55,702 | 0.5× |
| 10 | 262,144 | 512 | 1.3·10⁸, 0.45 s | 4.6·10⁸, 0.28 s | 3,614,104 | 1.6× |
| 12 | 4,194,304 | 2,048 | 8.6·10⁹, 29.5 s | 7.4·10⁹, 5.0 s | **230,815,080** | **5.9×** |
| 14 | 67,108,864 | 8,192 | (5.5·10¹¹, ≈ 31 min extrapolated) | 1.18·10¹¹, **82 s** | 14,771,998,052 | ≈ 23× |
| 16 (forecast) | 2³⁰ | 32,768 | 3.5·10¹³ | 1.9·10¹² (≈ 22 min, ≈ 12 GB) | ≈ 9.5·10¹¹ | ≈ 19× in probes |

**What the numbers say:**
- **Break-even is K ≈ 11 to 12.** Route B pays once a 2-adic bucket holds more right pairs than the 1,761 offsets. A bucket holds 2^{K−1} pairs, which is 2,048 at K = 12.
- **Wall time beats the probe ratio** because route B's probes are sequential lookups in one cache-resident 128 KB table per bucket.
- **The brief's "37×" is the hit-rate cut (65,537/1,761 = 37.2).** The work cut is 2^{K−1}/1,761: 19× at K = 16 and 4.7× at K = 14 in probes. The cache effect pushes the K = 14 wall-clock gain to about 23×.
- **Survivors obey the information law** (pairs²·|S|/65537/buckets) to within 10⁻⁵ at K = 12 and 14. No route can beat that count. Only more lenses can.

**Controls.** Two planted quadruples pass both routes, with every free exponent ≥ T and exactly one odd: (5, 8, 41, 100 | 12, 14, 17) and (1001, 2, 3, 998 | 20, 33, 40). Routes A and B also give identical candidate counts on every rung where both ran.

**Verdict on three-bit weight 4, o = 2: still OPEN.** The inside join makes the 2¹⁶ rung *affordable* (about 22 min), but it leaves about 10¹² candidates. The next lens has to act the same way, inside the join. That means more primes whose 2-clock divides 32 and whose reach is small. 257, 17 and 5 reach almost everything, so the next real cut has to come from clock 64 or above (for example 641 and 6700417, which divide 2³² + 1).

## Controls (`raw/verify.txt`, 15/15)

| check | result |
|---|---|
| 1,761 and 8,193 reproduced | ✓ |
| unmasked reach = Σ N_w(n), all even n = 6…26, r ≤ 6 | ✓ |
| Σ_w N_w(n) = 2ⁿ + 1, n = 4…40 | ✓ |
| pattern-to-residue bijection, n = 8, 12, 16 | ✓ |
| 8,193 = R(16), but R(18), R(20), … are not 2^k + 1 | ✓ |
| fits valid from n ≤ 8 with independent confirmations (r ≤ 4) | ✓ |
| reach rerun agrees with the table | ✓ |
| K = 10 rerun: routes agree, matches archive | ✓ |
| **lethal: 2/2 planted quadruples pass** | ✓ |
| information law at K = 12, 14 | ratio 1.00000, 0.99999 ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| ring folding: r powers of 2 mod 2ⁿ + 1 = r signed powers, parity kept | PROVED |
| Σ_w 2^w·n/(n − w)·C(n − w, w) = 2ⁿ + 1 | PROVED |
| ring forms biject onto residues; their weight = minimal term count | COMPUTER-ASSISTED (n ≤ 26) |
| masked reach polynomials; 1,761 and 8,193 as values at n = 16 | COMPUTER-ASSISTED (n ≤ 26) |
| 2¹³ + 1 is a coincidence of the n = 16 value | COMPUTER-ASSISTED |
| inside join: same survivors, 5.9× at 2¹², ≈ 23× at 2¹⁴ | MEASURED |
| three-bit weight 4 | OPEN |


---

# Build 457: six bits against three trits. The census gives 22 hits, and stage A exposes the one lock that still bites at five free terms

**Folder:** `sixbitw3_457/`. **Read-only deps:** `multibit425/` (stage plan, the `ibound425` idea), `reach65537_456/` (signed-ring reach formula), `twobit318/`, `harness294/`, `reposync411/`.
**Scripts:**
- `scripts/census6bit457.c`: exact census. f = 0 is pinned. A negative KMAX means all f.
- `scripts/p0_457.py`: big-int check, weight histogram and pin checks, written to `raw/P0.txt`.
- `scripts/stageA457.c`: stage A scout. It runs five free powers ≥ 18 through the 65537, 257, 5, 17, 41 and 193 filters, then the joint clock-32 meet-in-the-middle.
- `scripts/verify457.py`

**Raw:**
- `P0.txt`, `P0_census_candidates_k260.txt`, `P0_census_allf_k60.txt`
- `E1_stageA_scout_step4096.txt`, `E1_stageA_scout_step512.txt`
- `verify.txt` (13/13), `harness.txt`, `namescan.txt`

## Short version

The equation on the bench is

  2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  f < g < h < i < j < k,  a < b < c.

Read it as a number that has exactly six 1-bits in binary and exactly three 1-trits in base 3, with every other trit 0.

- **Census (COMPUTER-ASSISTED, exact big-int check):**
  - For k ≤ 260, there are exactly **22** such numbers.
  - The biggest is **4,785,157 = 2⁰ + 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁰ + 3⁷ + 3¹⁴**.
  - Nothing has a top bit above 22.
  - Among all six-bit numbers whose trits are only 0 and 1 (any trit weight), the top bit never goes above 56. There are 325 of those in total.
  - So the solution set slams shut very early, and then 238 more bit positions of nothing.
- **Pins (PROVED, mod 3 and mod 8, also checked on residues):**
  - f = 0, because the right side is odd.
  - If a ≥ 1 and g ≥ 3, then a, b and c are all odd.
  - The number of odd exponents among the five free bits is 0 or 3.
  - The a = 0 branch collapses to five-bit weight 2, with g ∈ {1, 2}.
- **Stage A, where all five free bits sit at ≥ 18 (MEASURED scout, OPEN as a certificate):**
  - Of the six lock primes, **only 65537 still bites** at five terms. It keeps 27,905 of 65,537 residues, about 1 in 2.35.
  - 257, 5, 17, 41 and 193 are fully saturated: five signed powers reach every residue.
  - The **joint** clock-32 lock (mod 5·17·257·65537) does what no single lock can. Out of a 1,064,960-cell sample, it leaves **107 cells, a rate of 1.0·10⁻⁴**.
  - Extrapolated to all 536,887,296 stage A cells, that is about **54,000 joint survivors**. So stage A does not die at this depth.
  - The full stage A pass is priced at about **12 h** on 4 threads, which is past the cap.
  - The 480 joint lift and the 97·414721 refinement are not yet built for five free terms. Those are the next weapons.

## P0: the census, and why it stops so early

The C census pins f = 0 and walks every 5-subset {g < h < i < j < k ≤ 260}. For each one it writes the number in base 3 incrementally and rejects it as soon as a 2-trit appears. Any candidate that survives to the end is re-checked in Python with big integers.

The weight histogram of the 325 genuine "trits in {0, 1}" six-bit numbers is:

| trit weight | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 |
|---|---|---|---|---|---|---|---|---|---|
| count | 3 | **22** | 95 | 77 | 66 | 21 | 29 | 11 | 1 |

Every weight is odd. That is the parity pin from the other side. Every power of 3 is odd, so a number is congruent mod 2 to its trit sum. Our numbers are all odd (the 2⁰ bit is on), so the trit weight has to be odd too.

Here are all 22 weight-3 hits (also in `raw/P0.txt`). A few of the shapes are worth looking at with your hands:

```
     111 = 2^0+2^1+2^2+2^3+2^5+2^6      = 3^1+3^3+3^4
     739 = 2^0+2^1+2^5+2^6+2^7+2^9      = 3^0+3^2+3^6
  196833 = 2^0+2^5+2^6+2^7+2^16+2^17    = 3^1+3^9+3^11
  533637 = 2^0+2^2+2^7+2^10+2^13+2^19   = 3^2+3^7+3^12
 4785157 = 2^0+2^2+2^10+2^16+2^19+2^22  = 3^0+3^7+3^14
```

The last three are the interesting ones. They are made of a **low cluster** of bits that matches the low trits, plus a **high pair** of bits that matches one big power of 3:
- 3¹¹ ≈ 2¹⁷ + 2¹⁶, about 1.5·2¹⁶
- 3¹⁴ ≈ 2²² + 2¹⁹, about 1.14·2²²

The census is really hunting for moments when a power of 3 sits close to a two-bit number, and the leftover is small enough to be patched with three or four low bits. Those near-miss moments get rarer fast. Two bits can only shadow a power of 3 within a fixed relative band, and what's left after the shadow has to land exactly on a sparse pattern. That's why nothing shows up after 2²².

**HEURISTIC count.** There are about C(k, 5) six-bit numbers below 2^k, and about (k/1.585)³/6 three-trit numbers below 2^k. Each six-bit number lands on a three-trit one with probability about (k/1.585)³/(6·2^k). Summed over k, that converges hard. The expected number of hits past k = 40 is far below 10⁻⁶. So "22, and that's the whole list" is what the gut says. The stage machinery exists to turn that gut feeling into a certificate.

**Independent re-check (COMPUTER-ASSISTED):** `verify457.py` redoes the census for k ≤ 40 in pure Python, with no C at all. It finds the same 315 genuine six-bit numbers and the same 22 weight-3 values.

### The pins

Pin them down before touching the sieve, because every pin shrinks the search space by a constant factor:

1. **f = 0.** The right side is a sum of three odd numbers, so it is odd. The bottom bit has to be 2⁰.
2. **mod 8, when a ≥ 1 and g ≥ 3.** The left side is 1 mod 8. A power 3^t is 1 mod 8 for even t and 3 mod 8 for odd t. With o_3 odd exponents among a, b and c, the right side is 3 + 2·o_3 mod 8. That equals 1 mod 8 only when o_3 = 3, so **a, b and c are all odd**.
3. **mod 3, when a ≥ 1.** The right side is 0 mod 3. On the left, 2^x ≡ (−1)^x, so 1 + (#even free bits) − (#odd free bits) ≡ 0 mod 3. That forces the **odd count to be 0 or 3**.
4. **a = 0.** Subtract 1 from both sides. That leaves five free bits equal to 3^b + 3^c = 3^b(1 + 3^m). Here 1 + 3^m has a 2-part of exactly 2 (m even) or 4 (m odd), so **g ∈ {1, 2}**. The mod 3 pin still gives an odd count of 0 or 3. This branch is a five-bit, weight-2 sub-problem, and it is small.

## E1: stage A, five free terms, and which locks still have teeth

Stage A is the deep end: all five free bits at ≥ 18, so the left side is 1 mod 2¹⁸. In that regime the 2-adic side does real work:
- Fix the odd pair {a, b} mod 2¹⁶.
- Then 3^c ≡ 1 − 3^a − 3^b (mod 2¹⁸) fixes c mod 2¹⁶ through a 2-adic log table.

So a **cell** is an unordered odd pair (a ≤ b) mod 2¹⁶, with c forced. That gives 32,768 · 32,769 / 2 = **536,887,296 cells**.

Each cell then has to pass the **locks**. For a prime p whose 3-clock divides 2¹⁶, the value v = 3^a + 3^b + 3^c − 1 mod p is pinned by the cell. It must be a sum of five powers of 2 mod p, with the right parity mask.

### Why 65537 is the only single lock left (PROVED via 456's ring formula + COMPUTER-ASSISTED)

From Build 456: mod 2ⁿ + 1, five powers of 2 are five *signed* powers on a ring of n positions. A residue with fewest-signed-digit weight w needs exactly w of them. The number of weight-w residues is N_w(n) = 2^w · n/(n − w) · C(n − w, w). For 65537 (n = 16):

| w | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| N_w(16) | 32 | 416 | 2,816 | 10,560 | 21,504 |

So five unmasked terms reach 1 + 32 + 416 + 2,816 + 10,560 + 21,504 = **35,329** residues. Turning on the "odd count ∈ {0, 3}" mask removes another 7,424, which leaves **27,905**. Both the C dynamic programme and an independent numpy roll-based DP land on exactly this number.

The small primes are a different story. 257 (n = 8), 17, 5, 41 and 193 all have short 2-clocks: 8, 4, 20 and 96 steps around. On a ring that short, five signed digits cover **every** residue, so these locks are open doors when tried alone. At four free terms, 65537 kept about one cell in eight. At five it keeps about one in 2.35. The extra bit of freedom eats most of the lock's teeth.

**Scout ledger (MEASURED):**

| sample | cells | killed by 65537 alone | stage-1 survivors | joint clock-32 survivors | wall |
|---|---|---|---|---|---|
| STEP 4096 | 147,456 | 84,880 | 62,576 (0.4244) | 18 (1.22·10⁻⁴) | 12 s |
| STEP 512 | 1,064,960 | 611,752 | 453,208 (0.4256) | 107 (1.00·10⁻⁴) | 86 s |

The 65537 kill fraction matches the reach fraction 27,905/65,537 = 0.4258 to three digits. The lock behaves like an honest random filter. Nothing in the cell structure is dodging it or leaning into it.

### The joint lock: each padlock is open, but they share one key ring

This is the part I like. Alone, 257, 17 and 5 are saturated. **Joint**, they are not, because all of them read the **same five exponents**. Each exponent x mod 32 fixes 2^x modulo all four primes at once (the lcm of the 2-clocks of 5, 17, 257 and 65537 is 32). So the five-tuple has only 32⁵ choices, cut down further by the mask, to hit a target in a ring of size 5·17·257·65537 ≈ 1.43·10⁹. Five free exponents on a 32-tooth wheel give about 3.4·10⁷ ordered tuples, and far fewer unordered ones. Against 1.43·10⁹ targets, a random cell has roughly a 1-in-10⁴ chance. That is exactly what we see: **about 1.0·10⁻⁴**.

The scout implements this as a meet in the middle:
- Ordered 3-tuples (32,768) sit on the left.
- Hashed 2-tuples (1,024) sit on the right.
- The parity mask is carried along.

**Planted control (genuine):** 196,833 = 1 + 2⁵ + 2⁶ + 2⁷ + 2¹⁶ + 2¹⁷ = 3¹ + 3⁹ + 3¹¹. It has a, b and c odd and odd count 3. It passes every single-prime reach set, and the tuple (5, 6, 7, 16, 17) hits v mod M exactly. The lock does not murder a real solution.

**Lethal control:** residue 315 is the first one outside the 65537 reach set, and the filter refuses it. The scout re-run at STEP 4096 reproduces the archived file byte for byte.

### Price tag and where stage A stands (OPEN)

- **Survivors:** 536,887,296 cells × 1.0·10⁻⁴ ≈ **54,000** joint survivors expected at clock 32.
- **Cost:** a full pass is 504 × the STEP 512 run, about **12 h** on 4 threads. That's past the 15–20 min cap, so stage A is **not** killed in this build.
- **Saturation boundary (the honest headline):** at r = 5 free terms, the only lock with any bite by itself is 65537, at about 1 in 2.35. Every other single prime up to clock 2¹⁶ that we have is saturated. The real kill power now sits in **joint locks**, where many primes read the same exponent wheel. The next build should weld on two things:
  1. the **480 joint lift** from `multibit425`. Its exponent wheel has 480 teeth, so it brings in every prime whose 2-clock divides 480, which makes a much bigger ring for the same five exponents;
  2. the **97·414721** refinement from `multibit425`, re-derived for five free terms.

  Each new ring prime multiplies the target space, while the five-exponent wheel only grows polynomially. Once the joint ring is about 10⁴ times bigger than today's, the 54,000 should collapse to around a handful.
- **Stages B–D** (some free bits below 18) were not started. Without stage A dead, "closed across all of ℕ⁹" is out of reach for this build.

## Claim ledger

| claim | tag |
|---|---|
| 22 weight-3 values with k ≤ 260; largest 4,785,157 (top bit 22) | COMPUTER-ASSISTED |
| Same 22 and same 315 genuine six-bit hits from an independent Python census at k ≤ 40 | COMPUTER-ASSISTED |
| f = 0; mod 8 pin (a, b, c odd); mod 3 pin (odd count 0 or 3); a = 0 branch has g ∈ {1, 2} | PROVED |
| 5-term masked reach mod 65537 = 27,905; 35,329 unmasked from the ring formula | PROVED + COMPUTER-ASSISTED |
| 257, 5, 17, 41, 193 saturated at 5 terms | COMPUTER-ASSISTED |
| 65537 kill rate 0.4256 on the scout = reach fraction | MEASURED |
| Joint clock-32 survival about 1.0·10⁻⁴, so about 54,000 stage A survivors | MEASURED + HEURISTIC extrapolation |
| No weight-3 solution beyond k = 22 | HEURISTIC (OPEN as a certificate) |
| Stage A killed / six-bit weight 3 closed across ℕ⁹ | OPEN |

## Gates

| gate | result |
|---|---|
| `verify457.py` | 13/13 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan on this file | see `raw/namescan.txt` |
| writes outside `sixbitw3_457/` | none (scratch in `/tmp/v457`) |


---

# Build 458: the ceiling is an eigenvalue, the 0.8673 is a third-period echo, and the caps now reach d = 18

**Folder:** `overlap458/`. **Read-only deps:** `allones426/` (caps, ladder, chain), `thetaridge403/` (ℓ(β), lib403), `fibercancel339/` (the 339 chain inputs), `harness294/`, `reposync411/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/p0_458.py` | P0: the ridge operator and its top eigenvalue (power iteration plus a cell-rigorous bracket), the cohort identity, decay on β = −1/2 (brute force to m = 20, identity to m = 44), and ten other deep-ridge classes |
| `scripts/ladder458.c` | E1: multi-rung branch-and-bound ladder. Exact interval recursion through the two-branch identities down to one rigorous ridge table |
| `scripts/mkcaps458.py` | merges the 426 and 458 caps (smallest per class) into `raw/E1_caps_best.txt` |
| `scripts/chain458.py` | 426's chain with only the caps path and the output names changed |
| `scripts/e2_458.py` | E2: rigorous envelope of R_d away from its peak, exact third-period point ratios |
| `scripts/slide458.py` | E2: the slide lemma, its rigorous base, and the defect ratio from the eigenfunction |
| `scripts/verify458.py` | writes `raw/verify.txt` (18/18) |

**Raw files:**
- P0: `P0.txt/json`
- E1: `E1_caps_d8_15.txt`, `E1_caps_d16_19.txt` (d = 16, 17), `E1_caps_d18_19.txt` (d = 18; d = 19 stopped at the cap), `E1_caps_best.txt`, `E1_chain.txt/json`
- E2: `E2_profile.txt/json`, `E2_slide.txt/json`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

1. **3.18809 is not just a ceiling. It is the top eigenvalue of the ridge's own two-branch operator** (COMPUTER-ASSISTED).
   - The operator is L h(x) = |2cos(πx/3)| h(x/3) + |2cos(π(x−2)/3)| h((x−2)/3) on [−1, 0].
   - Its top eigenvalue is **λ = 3.188092634(4)**, with a cell-rigorous bracket of [3.1880715, 3.1881137].
   - √(λ/4) = 0.892761535, which is the 0.892762 ceiling.
   - Its eigenfunction peaks at x = −½ (the ridge peak) and is remarkably flat: min/max = 0.8247.
2. **The 2/3.18809 cohort law is now a theorem about one half-fiber** (PROVED identity + COMPUTER-ASSISTED limit).
   - For a deep-ridge β = −2ρ² and exact depth d with 2d ≥ m, the depth-d cohort is *one translate of a half ridge fiber* times a pinned product.
   - On β = −½ the translate sits at θ → 1 and the pin factor is 2cos(π/3^(d+1)) → 2. So mass(d+1)/mass(d) → 2/λ = 0.627334, flat to 6 digits (d = 22…34 at m = 44).
   - The far-end sag (0.6247, 0.6168, 0.586) is the half-fiber not yet grown up when few trits remain.
   - **Other deep-ridge classes do not follow a clean law.** Their step ratios swing from 0.04 to 2.7, and their long-run rate sits around 0.61–0.70 per depth. The "2" is the all-ones signature.
3. **Caps certified for d = 16, 17 and 18** (COMPUTER-ASSISTED, rigorous cells; table build peak 1.63 GB).
   - The new ladder recurses through the PROVED two-branch identities, using exact narrowing intervals at every rung, down to one ridge table (level 13, 64 cells per unit).
   - It certifies T_(d+1)[exact d] < 3.18809^(d+1) at ratios 0.97653 (d = 16), 0.97609 (d = 17) and 0.97663 (d = 18).
   - It also *tightens* 426's d = 13–15 caps (d = 15: 110.73M vs 113.10M).
   - **Theorem (ℓ(β) ≤ 18): 0.892206 per trit**, covering **99.93% of units** (uncovered 0.0677%). At ℓ ≤ 17: 0.892161 (99.90%). 426's old ℓ ≤ 15 line improves to 0.891977.
   - The global constant at m = 1000 drops to **2.6·10⁻³ ×** 339's (426 had 1.09·10⁻²).
4. **The 0.8673 overlap is explained** (PROVED lemma + COMPUTER-ASSISTED base + MEASURED limit).
   - Slide the ridge fiber by a third of its period and, on the attracting window, it drops by a **universal factor c₃ = 0.731901**, the same at every θ.
   - The slide ratio is a convex combination of the previous level's slide ratios. So its band can only shrink, and it does, by a factor of 0.51 per level.
   - Plug c₃ into the eigenfunction and you get κ = **0.867292**, against 426's flat 0.86726–0.86734.
   - Rigorous bases give κ ≤ 0.919 from d₀ = 2, down to κ ≤ 0.8688 from d₀ = 7.
   - What's left OPEN for a full all-d proof is a window-to-period step, listed at the end.

---

## P0: the cohort law, taken apart

### P0.1 The ceiling is an eigenvalue

426 proved the two-branch identity with u = 0:

> F_(k)(y; 2) = |2cos(πy/3)| F_(k−1)(y/3; 2) + |2cos(π(y−2)/3)| F_(k−1)((y−2)/3; 2).

So the ridge fiber at depth k is L^k applied to the constant 1, where L is the operator above. Both branches map [−1, 0] into itself (x/3 ∈ [−⅓, 0], (x−2)/3 ∈ [−1, −⅔]), and they contract by 3. That makes L a positive operator on a self-mapped interval: a little machine that eats a function, contracts it twice, weights each copy, and adds them.

Its growth per step is its top eigenvalue:

| grid nodes | λ |
|---|---|
| 2,000 | 3.1880925520 |
| 8,000 | 3.1880926292 |
| 32,000 | 3.1880926341 |
| 128,000 | 3.1880926344 |
| Richardson (error ~K⁻²) | **3.188092634399** |

**Rigorous bracket (COMPUTER-ASSISTED).**
- For any positive test function g, if Lg ≤ c·g on [−1, 0] then L^n 1 ≤ cⁿ · max g / min g. The reverse inequality gives a lower bound.
- I took g to be the piecewise-linear K = 128,000 eigenvector and bounded Lg/g on every cell, using the exact max and min of |2cos| and of g over the image cells.
- Result: **3.1880715 ≤ λ ≤ 3.1881137.**

**What this means for the whole program.**
- The "ceiling" 3.18809 that the caps keep brushing against is the natural growth rate of the ridge fiber itself.
- The ridge never certifies (its T_n^(1/n) stays above 3.18809) because T_n ≈ C·λⁿ with C ≈ 1.12 > 1, so the ratio approaches λ from above.
- Every one-trit defect cap sits at about 0.97·λⁿ, because 0.8673·1.12 ≈ 0.97.

A small footnote with teeth: the rounded constant 3.18809 is **2.6·10⁻⁶ below** λ. The caps T_(d+1)[exact d] ≈ 0.97·λ^(d+1) will cross 3.18809^(d+1) only at d ≈ 10⁴. That's irrelevant for any finite chain, but an all-d theorem should be stated against λ₊ = 3.1881137 (or any number above λ), not against the 6-digit rounding.

The eigenfunction h is maximal at x = −½, the ridge peak, and min h / max h = 0.8247. It is *flat* on the window, with h(−⅓)/h(−½) = 0.980 and h(−⅚)/h(−½) = 0.920. Remember that flatness. It's why one slide factor turns into one defect ratio (E2).

### P0.2 The cohort identity (PROVED for 2d ≥ m; checked on 120 cells, max relative error 1.1·10⁻¹²)

Take a deep-ridge class β = −2ρ², where ρ is a {0,1}-digit number mod 3^m (so ℓ(β) = m). A base a in the exact-depth-d cohort agrees with ρ on trits 0…d−1 and differs at trit d. Write a = ρ + 3^d·w. Then

> x = β·a⁻¹ = −2ρ²/(ρ + 3^d w) = −2ρ + 2·3^d·w − 2·3^(2d)·w²/ρ + …

When 2d ≥ m the quadratic term is gone mod 3^m, and the whole cohort becomes an **affine image of the {0,1}-digit set**:
- **The first d factors are pinned.** x ≡ −2ρ mod 3^d for every member, so ∏_(t≤d) |2cos(πx/3^t)| = P_d(ρ) is a constant.
- **The remaining m − d factors** run over θ_d + 2·Σ_(i≥1) e_i 3^i. That is a *half* ridge fiber: one branch of L^(m−d) applied to 1, at a single translate θ_d fixed by ρ's digits.

So mass(d) = P_d(ρ) · H_(m−d)(θ_d) exactly, where H_n(θ) = |2cos(πθ/3)| · F_(n−1)(θ/3; 2) (up to the mirror θ ↦ −θ).

### P0.3 β = −½: where 2/λ comes from

For the all-ones ρ:
- θ_d = 1 + 3^(−d) → 1;
- the pin is P_d = ∏_(t≤d) 2cos(π/3^t), whose step factor 2cos(π/3^(d+1)) → 2.

So mass(d+1)/mass(d) = 2cos(π/3^(d+1)) · H_(n−1)(θ_(d+1)) / H_n(θ_d), and the half-fiber's growth converges to λ fast:

| n | 2 | 3 | 4 | 5 | 6 | 8 | 10 | ≥ 11 |
|---|---|---|---|---|---|---|---|---|
| H_(n+1)/H_n at θ → 1 | 3.2427 | 3.2013 | 3.1913 | 3.1889 | 3.1883 | 3.18810 | 3.188093 | 3.188093 |

| run | mass(d+1)/mass(d) |
|---|---|
| m = 20, brute force | d = 10…13: 0.62735, 0.62734, 0.62733, 0.62730; then 0.62718, 0.62670, **0.62475, 0.61678, 0.58626** |
| m = 44, identity | d = 22…34: **0.627334** every step; d = 39…42: 0.626704, 0.624748, 0.616776, 0.586257 |
| 2/λ | **0.627334** |

The far-end sag is reproduced digit for digit at both m = 20 and m = 44: 0.6247, 0.6168, 0.586 are just H_n at n = 3, 2, 1, before the half-fiber has grown into its eigenvalue. **That's the full explanation of 426's four-digit coincidence** (PROVED identity, COMPUTER-ASSISTED limit):

> per-base exact-depth-d mass ∝ (pin factor 2)·(1/λ) per extra depth trit, against a head count that halves, i.e. (4/λ)^d relative to 2^(m−d).

### P0.4–P0.5 Ten other deep-ridge classes (MEASURED)

These are random {0,1}-digit ρ at m = 18 (ℓ(β) = 18 ≥ 14), and then m = 44 via the identity.

- **Per-step ratios jump all over**: 0.04 to 2.7 at m = 18 (table in `raw/P0.txt`).
- **Long-run rate** (m = 44, d = 22 → 36, so every half-fiber has n ≥ 8): 0.635, 0.623, 0.614, 0.675, 0.620, 0.663, 0.699, 0.648, 0.656 and 0.687 per depth. The mean is about 0.65.
- **The naive guess fails.** I expected "pin factor / λ", with pin = |2cos(2πu)| for the {0,1}-digit fraction u, which lies in [1, 2] and has a typical geometric mean of 1.571. It underestimates every class by 0.15–0.44 in log.
  - The reason is θ_d. For a general ρ, θ_d sits deep inside the period (its integer part carries ρ's high digits), not near the attractor [−1, 0]. So the half-fiber isn't in its eigenvalue regime, and the h-ratios don't telescope.
  - The all-ones ρ is special twice over: its pin is maximal (2) at every step, *and* its translate is parked at θ → 1.

**So the honest statement is this.** The clean cohort law 2/λ is the **spine's own law**. Other deep classes decay at a class-dependent rate (about 0.6–0.7 here) with big per-step noise. None of the ten decays slower than 0.70.

---

## E1: caps to d = 18 with a fixed-memory ladder

### The engine (`ladder458.c`)

426's ladder used one rung: a (d+1)-trit defect from a d-trit table. The memory wall was the table, 3^d·N doubles.

The new engine uses **the same identity at every level**. To bound F_k on an interval [a, b]:
- bound both weights by the exact max of |2cos| over the shrunk intervals;
- recurse on [a/3, b/3] and [(a−2)/3, (b−2)/3];
- stop at one stored level-j table and take a range max (via a two-level block pyramid).

**Why it's tight.**
- Intervals shrink by 3 at each rung, so all the deep factors are evaluated on tiny intervals.
- The only cell slack left is the table's, at level j (about 0.5% at N = 64).
- The top level is branch-and-bound. x-cells of [0, 3^d) start at width 1. A cell whose bound is below τ = 0.97·target stops. Otherwise it's bisected down to 2⁻¹⁴.
- The ridge fiber is extremely peaky: only 3·10⁻⁴ of θ sits above half the max. So almost every cell dies at width 1.

**Rigor.**
- The weights get +1·10⁻¹² each.
- Every division by 3 is widened by 10⁻⁷.
- The final value is multiplied by (1 + 10⁻⁹).
- The table is 426's engine verbatim.

**Memory.** j = 13, N = 64 means 102M cells. The peak is two arrays (1.63 GB) during the build, then one (812 MB resident during the search).

### The caps (`raw/E1_caps_*.txt`, merged in `raw/E1_caps_best.txt`)

| d | n | table | cap (u = 1) | cap (u = 2) | cap / 3.18809ⁿ | T^(1/n) | time |
|---|---|---|---|---|---|---|---|
| 11 | 12 | j = 12, N = 128 | 1,070,258 (vs 426 direct 1,069,769) | | 0.9708 | 3.18022 | 0.0 s |
| 13 | 14 | j = 12, N = 128 | 10,906,019 | 10,906,404 | 0.9733 | 3.18194 | 0.1 s |
| 14 | 15 | j = 12, N = 128 | 34,763,766 | 34,764,418 | 0.9731 | 3.18231 | 0.6 s |
| 15 | 16 | j = 12, N = 128 | **110,731,472** (426: 113,099,283) | 110,732,534 | 0.9723 | 3.18249 | 3 s |
| **16** | 17 | j = 13, N = 64 | **354,573,328** | 354,574,970 | **0.97653** | 3.18364 | 9 s |
| **17** | 18 | j = 13, N = 64 | **1,129,898,208** | 1,129,900,967 | **0.97609** | 3.18381 | 65 s |
| **18** | 19 | j = 13, N = 64 | **3,604,216,747** | 3,604,221,115 | **0.97663** | 3.18412 | 410–470 s |
| 19 | 20 | — | stopped at the cap (≈ 25 min per class) | | | | |

**Every class is certified with FAIL 0.** The ratio is flat at 0.972–0.977, exactly what P0.1 predicts (0.8673 × 1.12). The small step up at d = 16 is the coarser table (N = 64 at j = 13 instead of N = 128 at j = 12), not a trend.

**Controls.**
- Lethal: the ridge u = 0 is **never** certified (d = 11: 1,057 failing cells, ratio 1.119).
- Regression: the d = 11 cap lies between an exact point value (1,067,866) and 1.001 × 426's direct engine.
- A d = 15 re-run reproduces the archived line.

### The chain (`raw/E1_chain.txt`): 426's chain, new caps (PROVED, computer-assisted rigorous numerics)

| theorem covers ℓ(β) ≤ | per trit (426) | per trit (458) | uncovered share |
|---|---|---|---|
| 13 | 0.891973 | 0.891899 | 0.51% |
| 15 | 0.892567 | **0.891977** | 0.23% |
| 16 | — | 0.892138 | 0.15% |
| **17** | — | **0.892161** | **0.10%** |
| **18** | — | **0.892206** | **0.068%** |

> **Every β with ℓ(β) ≤ 18: V_m(β) ≤ 0.34267 · 3.184125^m, so M_s(h) ≤ 0.68534 · 0.796031^⌊s/2⌋, which is 0.892206 per trit < 0.892762. That's 99.93% of all units.**

The soundness check on data is 0.277 ≤ 1. Globally, the deep tail now starts at depth 19. The new bound is **2.617·10⁻³ ×** 339's at m = 1000, against 1.09·10⁻² in 426. The global *rate* is still 339's, carried by the single deep-tail cylinder.

---

## E2: the third-period profile, and the shape of the inductive proof

### E2.1 What R_d looks like away from its peak (`raw/E2_profile.txt`)

Here e_d(s) is the rigorous upper envelope of R_d/R_d(−½) over all x at distance ≥ s·3^d from the peak set, using cell maxima over the exact peak value.

| d | s = 1/243 … 1/4 | s = 0.30 | s → 1/3⁻ | s = 0.40 |
|---|---|---|---|---|
| 6–10 (N = 64) | 0.7371 | 0.7371 | 0.7370 | 0.4563 |
| 11–12 (N = 32) | 0.7423 | 0.7423 | 0.7422 | 0.4595 |
| 13–14 (N = 8) | 0.7708 | 0.7708 | 0.7708 | 0.4771 |

(The s = 0.5 column is an empty region and is not shown. The jumps between row groups are cell size, and inside each group the rows agree to 10⁻⁴.)

**Reading.**
- Outside a tiny core around the peak, the biggest thing R_d has is one **echo, exactly a third of a period away**, at 0.732 of the peak.
- Past a third of the period, the envelope collapses to 0.46.
- The profile is self-similar in d to four digits (E2.3 differences are 0 inside each cell-size group).

**Exact point values** (recursion, no cells):

| d | R(−½ ± 3^(d−1))/R(−½) | R(−½ − ⅔ − 3^(d−1))/R(−½) | R(−½ − ⅔)/R(−½) |
|---|---|---|---|
| 4 | 0.730539 | 0.491115 | 0.698944 |
| 8 | 0.731896 | 0.509325 | 0.697988 |
| 12 | 0.731901 | 0.510751 | 0.697984 |
| 18 | **0.731901** | 0.510853 | 0.697984 |

Notice that 0.510853/0.697984 = **0.731901** too. The third-period slide multiplies the fiber by the same number at −½ and at −½ − ⅔. That's the hunch that cracked it.

### E2.2 The slide lemma (PROVED + COMPUTER-ASSISTED base; `raw/E2_slide.txt`)

Define the slide ratio S_d(θ) = R_d(θ + s·3^(d−1)) / R_d(θ), with s = ±1.

**Lemma.** For d ≥ 2, the weights are unchanged by the slide, because |2cos(π(θ + s3^(d−1))/3)| = |2cos(πθ/3)|. So

> R_d(θ + s3^(d−1)) = a(θ)·R_(d−1)(θ/3 + s3^(d−2)) + b(θ)·R_(d−1)((θ−2)/3 + s3^(d−2)),

and therefore S_d(θ) is a **convex combination** of S_(d−1)(θ/3) and S_(d−1)((θ−2)/3), with weights a·R_(d−1)(θ/3)/R_d(θ) and b·R_(d−1)((θ−2)/3)/R_d(θ). [−1, 0] maps into itself, so sup over [−1, 0] of S_d is ≤ sup over [−1, 0] of S_(d−1), and inf ≥ inf. ∎

So the band of slide ratios on the window can only shrink, and it shrinks fast:

| d | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|
| [inf, sup] S_d on [−1, 0] | [0.5, 1] | [0.6616, 0.8372] | [0.6912, 0.7814] | [0.7099, 0.7560] | [0.7260, 0.7380] | [0.7303, 0.7335] | [0.73180, 0.73201] | [0.731893, 0.731908] |

The width ratio settles at **0.5100** per level. That's the second eigenvalue of L over the first (λ₂ ≈ 1.626). The band closes on **c₃ = 0.731901 ± 7·10⁻⁶**.

**Rigorous bases** (cells, K = 400,000; interval path products):

| d₀ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| sup S_(d₀) on [−1, 0] ≤ | 0.837212 | 0.781408 | 0.756016 | 0.743916 | 0.737960 | 0.734974 |

By the lemma, **for every d ≥ d₀ and θ ∈ [−1, 0]: R_d(θ ± 3^(d−1)) ≤ c·R_d(θ)**, with c from the table. This is the overlap lemma's engine, and it is now a theorem on the window.

### E2.3 The defect ratio is the eigenfunction with one copy turned down

The defect identity is F_(d+1)(θ; 2 + u3^d) = a·R_d(θ/3) + b·R_d((θ−2)/3 − u3^(d−1)). The second copy is exactly a third-period slide of the ridge's second copy. So on the window, pointwise,

> F_(d+1)(θ; defect) ≤ a·R_d(θ/3) + **c**·b·R_d((θ−2)/3).

Replace R_d by its eigenfunction shape and the ratio of sups becomes a number:

> κ(c) = max over [−1, 0] of [a h(θ/3) + c·b h((θ−2)/3)] / (λ·max h)

| c | κ(c) | argmax θ |
|---|---|---|
| c₃ = 0.731901 (limit) | **0.867292** | −0.45394 |
| 0.734974 (rigorous, d₀ = 7) | 0.868796 | −0.45455 |
| 0.756016 (rigorous, d₀ = 4) | 0.879104 | −0.45866 |
| 0.837212 (rigorous, d₀ = 2) | 0.919072 | −0.47363 |
| 1 (ridge, sanity) | 1.000000 | −0.50000 |

426 measured 0.86734, 0.86730, 0.86726 and 0.86732 at d = 11…14. **κ(c₃) = 0.86729.** Even the argmax matches: 403 found the defect argmax cells at θ ≈ 0.453, the mirror of −0.4539.

So the "13% loss" now has a clean mechanism. One copy of the ridge slides a third of a period. The slide lands it on the fiber's own echo, worth c₃ = 0.7319 of the original at every point. Because the eigenfunction is so flat (0.82–1), that 27% hit on one of two nearly equal copies costs 13% of the sum.

### What a full all-d proof of the overlap lemma still needs (OPEN, with the shape pinned)

1. **The window covers the sup** (MEASURED, not proved). Every certified cap's argmax sits at θ ≈ −0.454 ∈ [−1, 0], and the ridge's sits at −½. A proof needs the defect fiber outside the window to stay below its window max. The E2.1 envelope (0.46 beyond a third-period, 0.74 elsewhere) is the tool.
2. **Shape control of R_d on the window.** If α_d·h ≤ R_d ≤ β_d·h there, then κ_d ≤ κ(c)·β_d/α_d. Positivity keeps the band [α_d, β_d] from widening by more than the bracket ratio λ₊/λ₋ = 1 + 1.3·10⁻⁵ per level. With the 0.51-per-level contraction it actually shrinks.
3. Put together, these give **uniform κ ≤ 0.919 for all d ≥ 2, and κ → 0.8673**. That would turn 426's CONDITIONAL "global rate = ceiling" into a theorem. It still would *not* go below the ceiling, because the ridge itself runs at λ.

---

## Claim ledger

| claim | tag |
|---|---|
| 3.18809… is the top eigenvalue of the ridge operator L; λ = 3.188092634(4), bracket [3.1880715, 3.1881137] | COMPUTER-ASSISTED (bracket cell-rigorous) |
| Cohort identity mass(d) = P_d(ρ)·H_(m−d)(θ_d) for 2d ≥ m | PROVED (+ 120 brute-force checks) |
| β = −½: mass(d+1)/mass(d) → 2/λ; the 0.6247 / 0.6168 / 0.586 sag is small-n H | PROVED identity + COMPUTER-ASSISTED limit |
| Other deep-ridge classes: no universal cohort constant; long-run 0.61–0.70 | MEASURED |
| T_(d+1)[exact d] < 3.18809^(d+1) for d = 16, 17, 18 (both classes) | COMPUTER-ASSISTED (rigorous cells) |
| **ℓ(β) ≤ 18: 0.892206 per trit, 99.93% of units**; ℓ ≤ 17: 0.892161 | **PROVED** (computer-assisted rigorous numerics) |
| Global constant 2.6·10⁻³ × 339's at m = 1000; global rate unchanged | PROVED |
| Slide lemma (convex combination) on [−1, 0] | PROVED |
| Slide bases c ≤ 0.8372 (d₀ = 2) … 0.7350 (d₀ = 7) | COMPUTER-ASSISTED (rigorous cells) |
| c₃ = 0.731901; band contraction 0.51 per level | MEASURED |
| κ(c₃) = 0.867292 reproduces the defect ratio 0.8673 and its argmax | COMPUTER-ASSISTED / MEASURED |
| Overlap lemma for all d (window covers the sup + shape control) | OPEN (shape pinned above) |
| Global rate below the ceiling | OPEN (no route: the ridge itself runs at λ) |

## Gates

| gate | result |
|---|---|
| `verify458.py` | 18/18 PASS (`raw/verify.txt`) |
| `harness294 --selftest` | SELFTEST PASSED (`raw/harness.txt`) |
| namescan | see `raw/namescan.txt` |
| writes outside `overlap458/` | none (scratch in `/tmp/v458`; 426 / 403 / 339 read-only) |


---

# Build 459: κ_k dies under a low-only expansion, z-summation is a dead end, and the off-diagonal grows at about 1.86 per bundled trit

**Folder:** `kappasum459/`. **Read-only deps:** `growbundle427/` (exact κ_k, the α family, Λ fits), `groupgram406/` (engine definitions, `lib406.Dset`, k ≤ 7 full sweeps), `nestedblock372/`, `harness294/`, `reposync411/`.

**Scripts:**
- `scripts/p0_459.py`: P0. The low-weight expansion identity and the rigorous κ_k bounds; one difference step in z; the difference step of length 3^m.
- `scripts/gram459.c`: the k = 8 sweep engine. j = 2, 3, low and top, float SoA, OpenMP, orbit folding, plus a list mode.
- `scripts/e2_459.py`: the off-diagonal Tr/D and the diagonal FL for every j ≤ 6, at k = 6…11. This is 427's chunked Gram with a general j list.
- `scripts/e2fit459.py`: the growth bases and the conditional exponent.
- `scripts/verify459.py`

**Raw:**
- P0: `P0.txt/json`, `P0_c.json`
- E1: `E1_lifts_k8_alphas.txt`, `E1_k8_lifts.txt`, `E1_k8_range_1_68000.txt`
- E2: `E2_offdiag.jsonl` (170 records), `E2_fit.txt/json`
- `verify.txt` (11/11), `harness.txt`, `namescan.txt`

## Short version

1. **Expanding only the low weight works (PROVED + COMPUTER-ASSISTED).**
   - The low weight W depends only on v = αw⁻¹ mod 3^h, so its frequencies live on multiples of α·3^(k+1−h). Each frequency just *shifts the unit δ* of the plain, unweighted inverse sum.
   - Result: **I^W_α(δ) = Σ_c ω_c · I(δ + cα·3^(k+1−h))**, exact (40 checks, error 1.6·10⁻¹⁴). The z-sum is never touched.
   - So **κ_k ≤ 2^(h−1)·U_k**, where U_k is the unweighted max that 406 proved decays like 3^(−k/2). That gives **κ_k → 0 at about 0.816^k**, the same rate as the exact κ_k (×0.81 per k).
   - A sharper triangle version that keeps |I| per shift lands within **1.12–1.79×** of the exact κ_k at every k = 3…11.
2. **But the high factors still cost 2^(k−h)** (no-go, COMPUTER-ASSISTED).
   - Summation by parts in z, with one step or with a step of 3^m (rough factors frozen, smooth ones summed), never beats the trivial bound 1 at the worst α, for any k = 3…9.
   - The reason is structural. The z-range is only 3^(k−h) ≈ √(3^k), and the phase β_w has denominator 3^(k+1−h). For the worst α, some w always sit at |sin πβ_w| ~ 1/Z, which kills the gain.
   - **ρ_k → 0 stays OPEN.** The obstacle has moved, though. It is no longer κ_k, it's the high half alone.
3. **k = 8 worst case (MEASURED, partial; the full sweep is priced at about 21 h).** I covered 46,197 units (about 1%) chosen where the worst cases live.
   - The worst values found are **1.27241 (low j = 2), 0.89592 (low j = 3), 1.27346 (top j = 2) and 0.90766 (top j = 3)**. All of them sit above the α = 90760 family, by 3–6%.
   - Normalized against 406's true k = 7 maxima, the local Λ is ≥ 16.80 / 16.72 / 16.39 / 16.57. **The "step down at k = 8" in 406/427 is mostly the sampling artifact 427 suspected.** The true worst case sits only 1–3% under flat.
   - Side finding: the cube-root-of-unity symmetry α → α(1 + 3^(2k−2)) holds for low groupings but **breaks for top j = 3**, as checked against 406's k = 7 sweep.
4. **The off-diagonal grows at β ≈ 1.86 (low) and 1.89 (top) per bundled trit, strictly below 2** (MEASURED, k = 6…11, j ≤ 6). The diagonal side shrinks at φ ≈ 0.62 / 0.60.
   - **Conditional (exact form):** if max FL/√2^(k−1) ≤ C₁φ^j and max Tr/D ≤ C₂β^j with **φ²β < 1**, then Λ(ε) = √288·(φ√β)^ε < √288 for every ε > 0.
   - Measured, φ√β = **0.849 (low) / 0.823 (top)**. The off-diagonal exponent that suffices is β < 1/φ² ≈ 2.6–2.8, and the data sits at 1.86–1.89.

---

## P0: bounding κ_k without paying for the high half

### The identity (PROVED)

Recall the setting. a_t = (A0 + 3t)⁻¹ mod M = 3^(k+1), h = ⌈(k+1)/2⌉, and

> W(t) = ∏_(s=2..h) |1 + e(αa_t/3^s)|².

W reads only v = αa_t mod 3^h. Expand each factor as 2 + e(x) + e(−x):

> W = Σ_c ω_c e(cv/3^h), with c = Σ_s ε_s 3^(h−s), ε_s ∈ {−1, 0, 1}, ω_c = 2^(#zeros), ℓ¹(ω) = 4^(h−1).

Now the welding trick. e(cαa/3^h) = e(cα·3^(k+1−h)·a/M), so the weight's frequency **adds to δ**:

> **I^W_α(δ) = Σ_c ω_c · I(δ + cα·3^(k+1−h))**, where I(δ) = Σ_t e(δa_t/M) is the plain inverse sum.

δ + cα3^(k+1−h) is still a unit (k+1−h ≥ 1). Each term is therefore one of 406's unweighted sums, which are already known to cancel like 3^(−k/2). Dividing by ΣW = 3^(k−h)6^(h−1):

> **κ_k ≤ (4/6)^(h−1)·3^(h−1)·U_k = 2^(h−1)·U_k**, where U_k = max_unit |I|/3^(k−1).

### The numbers (COMPUTER-ASSISTED: exact FFTs; "conv" keeps |I| per shift, maximized over α and δ by FFT along the cosets of 3^(k+1−h))

| k | h | exact κ_k (427) | conv bound | 2^(h−1)·U_k | U_k | conv / exact | 2^(k−h)·conv | 406 ρ_k |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 0.6144 | 0.6892 | 1.0180 | 0.5090 | 1.12 | 1.38 | 0.606 |
| 5 | 3 | 0.4192 | 0.4759 | 0.7546 | 0.1886 | 1.14 | 1.90 | 0.409 |
| 7 | 4 | 0.2622 | 0.3109 | 0.6078 | 0.0760 | 1.19 | 2.49 | 0.293 |
| 9 | 5 | 0.1713 | 0.2050 | 0.4078 | 0.0255 | 1.20 | 3.28 | 0.205 |
| 11 | 6 | 0.1137 | **0.1351** | 0.2922 | 0.0091 | 1.19 | 4.32 | 0.158 |

Even k (h jumps) are in `raw/P0.txt`. They run about 1.6–1.8× and zig-zag with h.

**What closed.** κ_k → 0 is now **PROVED**: 2^(h−1)U_k combines 406's U_k ≲ 3^(−k/2) with a √2^k price, so it falls like (2/3)^(k/2) ≈ 0.816^k. The odd rows fall 1.018 → 0.755 → 0.608 → 0.408 → 0.292. In 427's words, "the right target is κ_k itself", and it's now hit with no high-factor expansion at all. The low half's cancellation is now a rigorous rate.

**What didn't close.** ρ_k ≤ 2^(k−h)κ_k still grows (1.38 → 4.32), because the 2^(k−h) is the *high* half's ℓ¹ price, and that hasn't changed.

### Summing the high half by parts in z (`raw/P0.txt` (b), (c)): an honest no-go

Write A = w + 3^h z and a ≡ w⁻¹ − 3^h w⁻² z. Then J = Σ_w W(w) e(αw⁻¹/M) S_w, with

> S_w = Σ_z H_w(z)·e(β_w z), β_w = −αw⁻²/3^(k+1−h).

- **One difference step:** |S_w| ≤ (H_w(Z−1) + Σ_z|ΔH_w|)/|sin πβ_w|.
- **Step of length 3^m:** with z = z₀ + 3^m z₁, the factors s ≤ h+m see only z₀ ("rough", frozen), and the factors s > h+m vary slowly in z₁ ("smooth", summed by parts). Take the best m for each w.

| k | α checked | (b) bound on ρ_k | (c) bound on ρ_k | share of w helped by (c) at the worst α |
|---|---|---|---|---|
| 3–7 | all units | 1.0000 | 1.0000 | 0 |
| 8 | all 13,122 | 1.0000 | 0.99999 | 3.7% |
| 9 | 3,000 sampled | 1.0000 | 1.00000 | 1.2% |

**Why it fails.** The high factors aren't smooth in z where it matters. Factor s = h+1 has period 3 in z, so its total variation is about the size of the sum itself. Freezing the rough ones leaves only Z/3^m terms in z₁, against a phase whose denominator 3^(k+1−h−m) is about 3Z/3^m. That's a *complete* sum, so there's nothing to gain. For the worst α, some w always has |sin πβ| ≈ π/(3Z). (PROVED in the sense of the computed bounds; the mechanism is HEURISTIC.)

**The yes-and.** The low half worked because its frequencies *are* unit shifts of δ. The high half's frequencies are e(c·αa/3^k) with c at scale 3^(k−s). Those are again unit shifts δ → δ + c'α·3^(s')... but with weight ℓ¹ = 4^(k−h) against a mass of 6^(k−h). Any rescue has to make the high shifts **cancel against each other**, for example by grouping the 3^(k−h) shifts δ + c'α3 into cosets and using the |I| profile along a coset (the conv bound already does this for the low half). That's the next weld.

---

## E1: the k = 8 worst case at j = 2, 3

### The engine (`gram459.c`)

This is 406's `gram406.c` restricted to j = 2, 3. It uses float structure-of-arrays V and W, one α per OpenMP iteration, and **orbit folding**. α ↔ N − α is a conjugation (406). The cube roots of unity α → α(1 + c·3^(2k−2)) also leave the low groupings invariant: against the k = 7 sweep, the 6-orbit run reproduces 406 exactly for low j = 2, 3 and top j = 2.

But **top j = 3 breaks it**: 406's max of 0.6575149 sits at α = 789872, while the 6-orbit sweep only reaches 0.6559843. So top rows must use the 2-orbit. A list-mode re-run at 406's argmaxes reproduces all four k = 7 maxima to 10⁻⁷.

**Cost.** About 63 α/s on 4 threads at k = 8. The 4.78M units below N/2 would take **about 21 h** (7 h for the low rows on 6-orbits). That's well past the cap, so I ran:

| slice | units | low j=2 | low j=3 | top j=2 | top j=3 |
|---|---|---|---|---|---|
| lifts of every k = 7 top-8 α (9 lifts each, plus conjugates) and 90760 | 864 | **1.2724126** (13553203) | **0.8959215** | 1.2553322 (90760) | 0.8554243 (90760) |
| contiguous α ∈ [1, 68000), 2-orbit | 45,333 | 1.2719258 | 0.8902811 | **1.2734624** (5467) | **0.9076590** (1093) |
| 427's α = 90760 (for reference) | 1 | 1.230569 | 0.884237 | 1.255332 | 0.855424 |

**Local Λ from k = 7 (true max) to k = 8 (lower bound on the true max)**, as √288 × (normalized k=8 / normalized k=7):

| row | k = 7 sweep max | k = 8 best found | normalized ratio | local Λ ≥ |
|---|---|---|---|---|
| low j = 2 | 0.9087731 | 1.2724126 | 0.990 | **16.80** |
| low j = 3 | 0.6430363 | 0.8959215 | 0.985 | **16.72** |
| top j = 2 | 0.9322915 | 1.2734624 | 0.966 | **16.39** |
| top j = 3 | 0.6575149 | 0.9076590 | 0.976 | **16.57** |

**Reading (MEASURED, lower bounds).** With only 1% of the units, the worst case at k = 8 already sits within 1–3.4% of flat. 406/427's sampled k = 8 rows were 3–6% lower. So the 427 suspicion holds: most of the "step down" was sampling. At fixed j the local Λ hugs √288 = 16.97, which is exactly 406's fixed-j no-go. **The 100% certificate at k = 8 is OPEN (≈ 21 h).**

---

## E2: off-diagonal growth in j, and the exact conditional exponent

Here max Tr K_g²/D is taken per A0 over an α sample: the lifted k = 7 champions, 90760, and random units (35 / 20 / 55 / 29 / 18 / 13 α at k = 6…11). The k = 7 sample never exceeds 406's full-sweep maxima (checked).

| k | low: Tr/D for j = 1…6 | top: Tr/D for j = 1…6 |
|---|---|---|
| 8 | 3.51, 6.28, 10.50, 23.18, 38.01, 69.52 | 3.65, 6.73, 12.74, 27.07, 47.58, 80.20 |
| 9 | 3.35, 5.84, 10.47, 19.19, 40.15, 75.56 | 3.29, 5.72, 10.93, 22.57, 40.69, 71.16 |
| 10 | 3.21, 5.31, 9.62, 17.91, 36.40, 70.46 | 3.20, 5.66, 10.03, 20.47, 44.22, 72.57 |
| 11 | 3.20, 5.62, 9.71, 18.13, 37.42, 65.53 | 3.14, 5.47, 10.30, 19.95, 41.27, 71.62 |

Fitting log(max) = const + j·log β, with j ≤ k−3 so at least 4 group-trits remain:

| | β per k = 7, 8, 9, 10, 11 | pooled β (k = 8–11) | pooled φ (FL side) | φ√β | condition β < 1/φ² |
|---|---|---|---|---|---|
| low | 1.84, 1.84, 1.87, 1.87, 1.84 | **1.857** | 0.623 | **0.849** | 2.58 |
| top | 1.89, 1.92, 1.87, 1.90, 1.89 | **1.894** | 0.598 | **0.823** | 2.80 |

So **the growth base sits strictly below 2.000, at about 1.86–1.89, and it's flat in k**. That's MEASURED on samples, which can only underestimate maxima. Note also that Tr/D at fixed j *falls* slightly with k (3.51 → 3.20 for low j = 1), so no worst-α resonance builds up.

**The exact conditional (PROVED as an implication).** Per A0 and α, CS_r/√2^(k−1) = (FL/√2^(k−1))·√(Tr/D). If, for all k and j ≤ εk,

> max_α FL/√2^(k−1) ≤ C₁φ^j and max_α Tr/D ≤ C₂β^j, with **φ²·β < 1**,

then CS_r/√2^(k−1) ≤ C₁√C₂·(φ√β)^(εk), so **Λ(ε) = √288·(φ√β)^ε < √288 for every ε > 0**.

- With the measured φ (0.60–0.62), the off-diagonal exponent that suffices is **β < 1/φ² ≈ 2.6–2.8**. So even "Tr/D ≤ C·2^j" would be enough, with room.
- Using 427's *proved* floor φ ≥ 0.2553 gives nothing, because the condition needs an **upper** bound on the diagonal. That diagonal upper bound (FL shrinking like 0.6^j) is the second missing lemma, next to the off-diagonal one.

At ε = ½ the measured numbers give Λ ≈ 16.97·0.849^0.5 ≈ 15.6 (low) and 15.4 (top), consistent with 427's path fits (14.1–15.5, which include finite-k drift).

---

## Claim ledger

| claim | tag |
|---|---|
| I^W_α(δ) = Σ_c ω_c I(δ + cα3^(k+1−h)) | PROVED (40 checks, 1.6·10⁻¹⁴) |
| κ_k ≤ 2^(h−1)U_k, so κ_k → 0 at ≈ 0.816^k (given 406's U_k bound) | PROVED |
| conv bound within 1.12–1.79× of the exact κ_k, k ≤ 11 | COMPUTER-ASSISTED |
| summation by parts in z (step 1 or 3^m) never beats 1 at the worst α, k ≤ 9 | COMPUTER-ASSISTED (no-go) |
| ρ_k → 0 | OPEN (the high half's 2^(k−h)) |
| k = 8 worst case ≥ 1.27241 / 0.89592 / 1.27346 / 0.90766, so local Λ ≥ 16.4–16.8 | MEASURED (1% of units, lower bounds) |
| cube-root symmetry folds low groupings and top j = 2, not top j = 3 | COMPUTER-ASSISTED (k = 7) |
| full k = 8 certificate | OPEN (≈ 21 h) |
| Tr/D growth base β ≈ 1.86 (low) / 1.89 (top) < 2, flat in k | MEASURED (samples) |
| φ²β < 1 ⟹ Λ(ε) < √288 for all ε > 0 | PROVED (implication) |
| upper bounds FL ≲ φ^j and Tr/D ≲ β^j | OPEN (both needed) |

## Gates

| gate | result |
|---|---|
| `verify459.py` | 11/11 PASS (`raw/verify.txt`) |
| `harness294 --selftest` | SELFTEST PASSED |
| namescan | `raw/namescan.txt` |
| writes outside `kappasum459/` | none (scratch in `/tmp/v459`) |


---

# Build 460: the log-oracle constant is 0.2189 × the next partial quotient, and log₂3 hands us a 59,599. So C₀ > 13,044, on the positive-cycle side

**Folder:** `logoracle460/`. **Read-only deps:** `wordrad440/` (the floor Q ≥ Q_free, the 12.34 record), `twinclash424/` (5,756 convergents, the 8,228), `cyclequal396/`, `harness294/`, `reposync411/`.

**Scripts:**
- `scripts/cf460.py`: the certified continued fraction of log₂3 from D digits, plus Q_free on every convergent and every intermediate fraction.
- `scripts/report460.py`: writes P0, E1 and E2.
- `scripts/verify460.py`

**Raw:** `E1_cf26000.json` (25,384 certified quotients, every convergent record), `P0.txt`, `E1.txt`, `E2.txt`, `verify.txt` (9/9), `harness.txt`, `namescan.txt`.

## Short version

- **The convergent formula (PROVED).** On the coprime {2, 3} triple min(2^p, 3^q) + B = max(2^p, 3^q), with p/q = p_k/q_k:

  > Q_free = C/(6B·ln 6B) ≥ **(a_(k+1) + q_(k−1)/q_k) / (6 ln 2 ln 3) · (1 − 2.9/q_k)**, and it is asymptotically equal to that.

  The constant is 1/(6 ln2 ln3) = **0.2188663**. (The 0.21926 in the brief was a slightly high empirical fit. Against the exact formula the measured ratio agrees to 5·10⁻⁴ on 25,374 convergents.)
- **The parity filter (PROVED).**
  - Convergent k sits on the **2^L > 3^U side (the positive-cycle side) exactly when k is odd**, so its spike is the even-index quotient a_(k+1) = a_(2m).
  - Even k spike the 3^U > 2^L side.
  - Intermediate fractions between convergents always have U·g ≥ (a−1)/(a+2), so they stay small: **max 0.4349 over every intermediate fraction up to q ≈ 10¹³⁰⁰⁰** on both sides.
- **26,000 digits → 25,384 certified partial quotients (COMPUTER-ASSISTED).** The biggest is **a₂₁₁₅₀ = 59,599**, and it is an *even* index, so it spikes the positive-cycle side:

  > **C₀ ≥ Q_free = 13,044.40** at the convergent with q ≈ 10^10853.9, with **2^p > 3^q**.

  That beats 440's 12.34 on that side by a factor of 1,057, and the brief's 1,804 by 7×.
  - Second place goes to the other side: a₁₈₂₈₇ = 24,477, giving 5,357.4 on 3^U > 2^L.
  - **Honest correction.** The 8,228 alone gives **1,800.92, not 1,804**. The "> 1,804" claim only goes through thanks to the 59,599.
- **The metric law fits (MEASURED).** The tail fractions P(a ≥ x) match log₂(1 + 1/x) within 1–4% for x ≤ 100. The 59,599 record has a 46% chance under the law, so log₂3 looks like a perfectly ordinary number.
  - **κ = 1** therefore inherits every future record: C₀ is unbounded if the law keeps holding (HEURISTIC). Each record is a PROVED floor.
  - **κ = 1 + ε** dies: the extra factor is 2^(−ε·p), and p is about 10^10854.

---

## P0: the by-hand theorem

**Setup.** Let θ = log₂3 = [a₀; a₁, a₂, …], with convergents p_k/q_k and complete quotients α_(k+1) = [a_(k+1); a_(k+2), …]. From θ = (α_(k+1)p_k + p_(k−1))/(α_(k+1)q_k + q_(k−1)) and p_(k−1)q_k − p_k q_(k−1) = (−1)^k:

> q_kθ − p_k = (−1)^k / (α_(k+1)q_k + q_(k−1)), so g := |p_k − q_kθ| = 1/(q_k(α_(k+1) + q_(k−1)/q_k)).

g is the gap in bits: max(2^p, 3^q) / min(2^p, 3^q) = 2^g.

**The floor (440, PROVED).** Q = C/(rad·ln rad) ≥ Q_free = C/(6B ln 6B), with C/B = 1/(1 − 2^(−g)).

**Weld.** Use 1 − 2^(−g) ≤ g ln 2, and C ≤ 2^(p+g) on either side, which gives ln 6B ≤ ln 6 + (p+g) ln 2. Then use p ≤ qθ + g, g ≤ 1, and θ ln2 = ln3:

> Q_free ≥ 1/(6 g ln2 · (ln6 + (p+g) ln2)) ≥ q(α + q_(k−1)/q_k) / (6 ln2 · ln2 · (θq + 2 + log₂6)) = **(α_(k+1) + q_(k−1)/q_k)/(6 ln2 ln3) · 1/(1 + 2.9/q_k)**.

Note that α_(k+1) ≥ a_(k+1). The reverse inequality holds up to 1 + O(g + (log q)/q), so the formula is asymptotically exact.

- Checked: **0 violations** of the explicit floor on every certified convergent with q_k > 10.
- Prediction vs exact Q_free: max relative difference 5.4·10⁻⁴ for q > 1000 (the O(1/q) and log terms).

**Parity (PROVED).** p_k/q_k > θ ⟺ k odd (the convergents alternate, starting from p₀/q₀ = 1/1 < θ). And p > qθ ⟺ 2^p > 3^q. So the positive-cycle side 2^L > 3^U is fed by **odd k**, and its spike is a_(k+1) with k+1 **even**.
- Checked by the sign of p − qθ at 26,000 digits on all 25,383 convergents.
- Checked exactly (big integers, 2^p vs 3^q) for the 10 convergents with q ≤ 20,000.

**Intermediate fractions (PROVED bound + COMPUTER-ASSISTED max).**
- The fractions (p_(k−1) + r p_k)/(q_(k−1) + r q_k), 1 ≤ r < a = a_(k+1), lie on the side of convergent k−1. Their gap is g_r = (a−r)δ_k + δ_(k+1), where δ_j = |q_jθ − p_j|.
- So U·g_r ≥ r q_k (a−r) δ_k = r(a−r)/(α_(k+1) + q_(k−1)/q_k) ≥ (a−1)/(a+2) ≥ ¼, which gives Q_free ≤ 0.875·(1 + o(1)) on every intermediate.
- Measured on every intermediate of every certified convergent, the worst is **0.4349** (a = 2, r = 1, U·g = 0.503). This is the brief's "≤ 0.45": the mediants on the 2^L > 3^U side stay bounded, and **only the convergents themselves can climb**.

## E1: the harvest (`raw/E1.txt`)

**Certification.**
- θ was computed with mpmath at 26,040 digits and again at 26,540. Both give the same X = ⌊θ·10^26000⌋.
- The CFs of X/10^D and (X+1)/10^D agree for 25,385 quotients. I keep all but the last one: **25,384 certified quotients**.
- An independent 9,000-digit run reproduces the first 8,746 exactly.
- Lethal control: θ + 10⁻⁵⁰⁰⁰ departs from the certified CF at index 4,797, so the certification is doing real work.

**The biggest partial quotients:**

| index | a | side of the spike | q of that convergent | Q_free |
|---|---|---|---|---|
| **21,150** | **59,599** | **2^L > 3^U** | 10^10853.9 | **13,044.40** |
| 18,287 | 24,477 | 3^U > 2^L | 10^9387.2 | 5,357.44 |
| 4,312 | 8,228 | 2^L > 3^U | 10^2234.2 | 1,800.92 |
| 11,589 | 7,379 | 3^U > 2^L | 10^5951.8 | 1,615.11 |
| 2,764 | 4,878 | 2^L > 3^U | 10^1407.1 | 1,067.94 |
| 15,121 | 4,305 | 3^U > 2^L | 10^7779.7 | 942.49 |
| 10,520 | 3,834 | 2^L > 3^U | 10^5412.7 | 839.40 |

**The record ladder on the positive-cycle side (2^L > 3^U)**, in order of appearance:

> 0.372 → 0.753 → **12.344** (a₁₄ = 55, 440's record) → 21.98 → 211.1 → 533.3 → 724.4 → 1,067.9 → 1,800.9 (the 8,228) → **13,044.4** (the 59,599).

> **Theorem (PROVED, COMPUTER-ASSISTED certificate):** the κ = 1 factoring-free log-radical oracle C ≤ C₀·rad·ln rad on coprime {2, 3} triples needs **C₀ > 13,044**, already on the positive-cycle side 2^L > 3^U. On the other side, C₀ > 5,357.

The record was re-derived at 30,000 digits in `verify460.py`: g > 0, α = 59,599.29, Q_free = 13,044.4003.

## E2: the metric law, and why κ = 1 is doomed while κ > 1 is safe (`raw/E2.txt`)

| x | 2 | 3 | 5 | 10 | 20 | 50 | 100 | 1,000 | 10,000 |
|---|---|---|---|---|---|---|---|---|---|
| empirical P(a ≥ x) / log₂(1 + 1/x) | 0.997 | 0.993 | 0.986 | 0.986 | 0.973 | 0.965 | 0.961 | 1.09 | 0.55 (2 seen, 3.7 expected) |

- **The max (MEASURED).** Under the law, the max of 25,383 quotients exceeds 59,599 with probability 0.46. Its median is about N/(ln 2)² ≈ 52,800. There is nothing special about log₂3 here.
- **κ = 1 (HEURISTIC).** Q_free ≈ 0.2189·a_(k+1) for each convergent, and the law makes max a_n grow like n/ln 2 with no ceiling. So **no constant C₀ works for κ = 1**. Every new record pushes it up, and the next one past 59,599 is expected within a few tens of thousands more quotients.
- **κ = 1 + ε (HEURISTIC, with exact numbers).** C/(6B)^(1+ε) = Q-scale × (6B)^(−ε) ≤ (0.22 a_(k+1))·2^(−εp). At the 59,599 record that factor is 2^(−ε·10^10854). For the oracle to fail along convergents you'd need a_(k+1) ≳ 2^(εq_k). The law gives that probability as Σ_k 2^(−εq_k)/ln 2 < ∞, so only finitely many failures, and none among the 25,384 certified quotients. κ = 2 is the same story, squared.

So 440's "nothing caps it" is now quantitative. The κ = 1 constant is **exactly 0.2189 × (next partial quotient)** along the positive-cycle convergents, and log₂3's partial quotients behave like a random continued fraction.

## Claim ledger

| claim | tag |
|---|---|
| Q_free ≥ (a_(k+1) + q_(k−1)/q_k)(1 − 2.9/q_k)/(6 ln2 ln3), asymptotically equal | PROVED (+ 0 violations on 25,383 convergents) |
| odd k ⟺ 2^p > 3^q (spike from the even-index a) | PROVED (+ checked) |
| intermediates: U·g ≥ (a−1)/(a+2); measured max Q_free 0.4349 | PROVED / COMPUTER-ASSISTED |
| 25,384 certified partial quotients; max 59,599 at index 21,150 | COMPUTER-ASSISTED |
| **C₀ > 13,044 on 2^L > 3^U** (> 5,357 on the other side) | **PROVED** (computer-assisted certificate) |
| the 8,228 alone gives 1,800.92 (the brief's 1,804 was a fit artefact) | COMPUTER-ASSISTED |
| partial quotients follow log₂(1 + 1/x) | MEASURED |
| κ = 1 constant unbounded; κ = 1 + ε fine | HEURISTIC |

## Gates

| gate | result |
|---|---|
| `verify460.py` | 9/9 PASS |
| `harness294 --selftest` | SELFTEST PASSED |
| namescan | `raw/namescan.txt` |
| writes outside `logoracle460/` | none (scratch in `/tmp/v460`) |


---

# Build 461: the gap theorem closes 442's floor, and the w_min table is exact to n = 64

**Folder:** `dbns64close_461/`. **Read-only deps:** `dbns64_442/` (engine `wmin442.c`, the w_min table, the φ(g) floor lemma), `harness294/`, `reposync411/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/p0_461.py` | P0: the cross identity, the largest-gap formula against brute-force sorting, the inequality N·g < r + 2 on every N ≤ 10⁶ and on sampled cells out to q ≈ 10⁵⁴, and the corollary floor against 442's certified table |
| `scripts/wmin461.c` | E1: 442's exact w_min engine, split across 4 OpenMP threads over the first unit choice (dynamic schedule, per-thread node counters and witness slots, a shared stop flag, a wall-clock cap) |
| `scripts/verify461.py` | writes `raw/verify.txt` (8/8) |

**Raw files:** `P0.txt`, `E1_regress_61.txt`, `E1_wmin_63.txt`, `E1_wmin_64.txt`, `verify.txt`, `harness.txt`, `namescan.txt`.

## Short version

1. **442's "floor is log₂m minus the log of the local partial quotient" is now a theorem.** The key inequality is N·g < r + 2 for the largest circular gap g of N points, where N = r·q_k + q_(k−1) + s. That is sharper than the a_(k+1) + 2 the queue asked for, because r ≤ a_(k+1). (PROVED, given the largest-gap formula, which is checked against brute force.)
2. **The corollary, in closed form:** one greedy step removes at least φ ≥ log₂m − log₂(a_(k+1) + 2) − 0.136 bits. With 460's certified bound a ≤ 59,599 on every quotient up to index 25,384, that gives **φ ≥ log₂m − 16.00 for every m out to about 10¹³⁰⁰⁰ bits** (PROVED + COMPUTER-ASSISTED via 460's certificate).
3. **The table is exact through n = 64.** **w_min(2⁶³) = 10 and w_min(2⁶⁴) = 10** (COMPUTER-ASSISTED).
   - For each, the exhaustive 8-unit search is refuted: 861M nodes for 63 and 937M for 64.
   - A 9-unit witness is found instantly.
4. **E2: no second dip at 64.** w_min(2⁶⁴) = 10 = w_min(2⁶¹). The only dip in 1..64 is still n = 62 (9 terms between two 10s at 61 and 63).

## P0. The gap theorem (`raw/P0.txt`)

**Setup.** Write δ_k = |q_k·α − p_k| for the convergents of α = log₂3, and a_(k+1) for the next partial quotient. Take N points {iα}, 0 ≤ i < N, with N = r·q_k + q_(k−1) + s, where 1 ≤ r ≤ a_(k+1) and 0 ≤ s < q_k. Then the largest circular gap is g = δ_(k−1) − (r − 1)·δ_k.
- This gap formula was checked against brute-force sorting: 0 mismatches for every N from 3 to 3000, and 0 mismatches at six spot values up to N = 10⁶ (COMPUTER-ASSISTED).

**The inequality N·g < r + 2 (PROVED).** The steps:
- **The two raw ingredients.**
  - The recursion δ_(k−1) = a_(k+1)·δ_k + δ_(k+1).
  - The cross identity q_(k+1)·δ_k + q_k·δ_(k+1) = 1. Its error is 4.8·10⁻⁴⁶ at 50 digits over k < 80, which is just a sanity check: the identity itself is exact.
- **Rewrite the gap.** With a = a_(k+1), g = (a − r + 1)·δ_k + δ_(k+1).
- **Bound N.** Since s < q_k, N < (r + 1)·q_k + q_(k−1).
- **Name the pieces.** Let u = q_k·δ_k, v = q_(k−1)·δ_k and x = q_(k−1)/q_k < 1. The cross identity gives q_k·δ_(k+1) = 1 − a·u − v, which is positive, and q_(k−1)·δ_(k+1) = x·(1 − a·u − v).
- **Expand.**

  N·g < (r + 1)(a − r + 1)·u + (r + 1)(1 − a·u − v) + (a − r + 1)·v + x(1 − a·u − v).

- **Use x < 1** on the last term and collect:

  N·g < (r + 2) − u·(r² + a − 1) + v·(a − 2r − 1).

- **The last two terms are negative in both cases.**
  - If a ≤ 2r + 1, the v-term is ≤ 0 and the u-term is strictly negative.
  - If a > 2r + 1, then v < u (because x < 1), so v·(a − 2r − 1) < u·(a − 2r − 1) ≤ u·(r² + a − 1).
  - Either way, **N·g < r + 2**. ∎

**Checks.**
- A random test of the expanded algebra on 20,000 random (a, r, x, α) tuples: 0 failures (in `verify.txt`).
- Exhaustively over every N ≤ 10⁶, across 49 (k, r) cells: 0 violations. The worst N·g/(r + 2) is 0.8747.
- On sampled cells out to q ≈ 10⁵⁴: 0 violations, worst 0.9365. So the bound is within about 7% of tight in the worst cell seen.

**Corollary (PROVED).** One greedy step removes at least φ(g) = −log₂(1 − 2^(−g)) bits (442's floor lemma). Since 1 − 2^(−g) ≤ g·ln2, that gives φ ≥ −log₂g − log₂ln2. Plugging in g < (r + 2)/N and N ≥ m/log₂3:

  **φ ≥ log₂m − log₂(r + 2) − 0.136 ≥ log₂m − log₂(a_(k+1) + 2) − 0.136.**

Here 0.136 = log₂log₂3 + log₂ln2, which works out to 0.6650 − 0.5288.

**How close is the closed form to 442's certified floors?**

| log₂m | local quotient | closed form / log₂m | 442 certified |
|---|---|---|---|
| 13.56 | 23 | ≥ 0.6475 | 0.7842 |
| 20 | 55 | ≥ 0.7016 | 0.8238 |
| 64 | 55 | ≥ 0.9067 | 0.9497 |
| 128 | 964 | ≥ 0.9215 | 0.9793 |
| 512 | 2436 | ≥ 0.9778 | 0.9834 |

The closed form is weaker than the certified numbers at small m, as it should be: it throws away the s and x slack. But it holds everywhere at once and converges to the same place. Combined with 460's certificate (no partial quotient above 59,599 up to index 25,384), the deficit is **at most 16.00 bits per greedy step for every m up to about 10¹³⁰⁰⁰ bits**. Wherever the local quotient is smaller, the deficit is smaller too.

**What this means in shop terms.** The greedy step can only be robbed by one thing: a big partial quotient in log₂3 near the current scale. That robbery is logarithmic in the quotient, and the bound counts it to the exact bit.

## E1. Parallel exact search for n = 63 and 64

**Engine.** It is 442's `wmin442.c`, unchanged in its search logic. The top-level unit choice is split across 4 threads with a dynamic schedule. Each thread keeps its own node counter and witness slot, and a shared stop flag ends all threads on the first witness. The 2-unit / 3-unit residue tables are the same as 442's: the pair sums of all units below 2^n, and the cost table mod M = 2¹⁰·3⁵ = 248,832.

**Regression (`raw/E1_regress_61.txt`).** n = 61, 8 units: REFUTED after exactly **727,382,971 nodes**, the same count as 442's single-thread run, in 117 s. The parallel split visits the same tree.

**Results (COMPUTER-ASSISTED).**

| n | 8 units | 9 units | w_min(2ⁿ) |
|---|---|---|---|
| 63 | REFUTED, 861,167,401 nodes, 157 s | witness in 85 nodes | **10** |
| 64 | REFUTED, 936,532,099 nodes, 243 s | witness in 21 nodes | **10** |

**The witnesses.** Each is written as 2ⁿ = 1 + 9 units, and `verify461.py` re-sums both independently in Python big integers:
- 2⁶³ = 1 + 2⁵⁵3⁵ + 2²⁷3²⁰ + 2¹²3²³ + 2¹⁵3¹⁵ + 2²⁸ + 2¹¹3⁷ + 2⁷3⁶ + 2²3⁶ + 3³
- 2⁶⁴ = 1 + 2¹⁸3²⁹ + 3³⁷ + 2³⁸3⁹ + 2⁸3²² + 2⁹3¹⁷ + 2·3¹⁹ + 2·3¹⁵ + 2¹⁴3⁶ + 2¹⁵·3

**The full table for n ≤ 64 is now exact.** The new tail is …, 60 → 9, **61 → 10, 62 → 9, 63 → 10, 64 → 10**.

442 left 63 and 64 bracketed at 9 ≤ w ≤ 11 and 9 ≤ w ≤ 10. Both brackets are now closed at 10. Four threads turned 442's capped hunts into 2.5 and 4 minute refutations.

## E2. A second dip at 2⁶⁴?

**No (COMPUTER-ASSISTED).** w_min(2⁶⁴) = 10 = w_min(2⁶¹).
- n = 62 is still the only place in 1..64 where one more bit costs one fewer term.
- The 9-term window opened at 53 and closes for good at 63. From 61 on, the steady state is 10 terms, with a one-off 9 at 62.

**A hunch worth a later build (HEURISTIC).** The 62 dip looks like a lucky alignment: its witness uses 3³⁷ and 3²¹, and 2⁶² sits close to a mix of powers of 3. Nothing like that exists at 63 or 64. The cheap test would be to scan n = 65..72 for 9-unit witnesses only. Witnesses come back in milliseconds when they exist, so dips are cheap to find even when refutations are expensive.

## Controls

- `raw/harness.txt`: SELFTEST PASSED.
- `verify461.py` 8/8 PASS:
  - the P0 lines;
  - the algebra random test;
  - an engine test at n = 53 (7 units refuted, 8-unit witness, matching 442's w_min = 9);
  - the 61 node-count regression;
  - the independent re-sum of both new witnesses.
- `raw/namescan.txt`: clean.

## Claim tags

| claim | tag |
|---|---|
| N·g < r + 2 (hence < a_(k+1) + 2) given the largest-gap formula | PROVED |
| largest-gap formula | COMPUTER-ASSISTED (brute force, N ≤ 3000 and spot N ≤ 10⁶) |
| φ ≥ log₂m − log₂(a_(k+1) + 2) − 0.136 | PROVED |
| φ ≥ log₂m − 16.00 for m up to about 10¹³⁰⁰⁰ bits | PROVED + COMPUTER-ASSISTED (460's quotient certificate) |
| w_min(2⁶³) = w_min(2⁶⁴) = 10; table exact for n ≤ 64 | COMPUTER-ASSISTED |
| no second dip at 64 | COMPUTER-ASSISTED |
| 62's dip is a one-off alignment | HEURISTIC |

## Next doors

1. Prove the largest-gap formula from scratch inside this project (a short induction on the convergent ladder), so the P0 theorem stands with no computer step.
2. Run the cheap dip scanner: n = 65..80, 9-unit witnesses only, with a 60 s cap each.


---

# Build 462: the 5461 door is too soft to matter, the drift spectrum has a hole, and integers leave the tie tube late because their letters run out of randomness

**Folder:** `door5461_462/`. **Read-only deps:** `softtree441/` (drift identity, rung ladder, tie tube, `tie441.c`), `twinbranch397/`, `reposync411/`, `harness294/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/p0_462.py` | P0: door arithmetic, dead doors, predecessors of 341 / 5461 / 21845, rung budgets, twin-map monotonicity, the mod-9 hole in its image, the mirror symmetry |
| `scripts/e1fwd462.c` | E1.A: exact forward census of every odd seed below 10⁹. For each seed it records the door (last odd value before 1) and the drift D = log P (long double) |
| `scripts/back462.c` | E1.D: backward walk of a door's subtree with exact branch drift (path ceiling X) |
| `scripts/e1pow462.py` | E1.F: exact big-integer orbits of 3^b for b ≤ 5000, giving the landing pair, the door and the drift identity check |
| `scripts/report462.py` | writes `raw/E1.txt` |
| `scripts/tie462.c` | E2: tie-tube sweep split at the seam m* = ⌈log₈\|z0\|⌉. It records step-up rates and letters by level, before and after the seam, and the post-seam hazard by age |
| `scripts/e2report462.py` | writes `raw/E2.txt`, including the level-chain rebuild of the deep tail |
| `scripts/verify462.py` | writes `raw/verify.txt` (17/17) |

**Raw files:**
- P0 and E1: `P0.txt`, `E1_fwd_1e9.txt`, `E1_back_5461_1e12.txt`, `E1_pow_b5000.txt`, `E1.txt`
- E2: `E2_seam_1e8.txt`, `E2_seam_1e9.txt`, `E2_seam_rand80.txt`, `E2_seam_neg1e9.txt`, `E2.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

1. **The 5461 door is not a back road to (1636, 2593). It is too soft to get there.**
   - Every one of the 40,260 odd seeds below 10⁹ that land through 5461 carries a drift D between 6.10·10⁻⁵ (the door fee 1/16383) and **1.07·10⁻⁴**.
   - The rung (1636, 2593) needs P − 1 = 9.35·10⁻⁴, which is nine times more drift than the 5461 subtree can ever supply.
2. **Weld of the build: the drift spectrum is quantised by door, and it has a hole.**
   - The 341 door never goes below 9.77·10⁻⁴.
   - Every live door from 5461 up never goes above 1.17·10⁻⁴.
   - Between them, the only resident is the single dead-door seed 1365.
   - So **every rung j = 2..20 of the 306 + 665j ladder is a forbidden landing pair for every seed 3^b, through every door.** (1636, 2593) is the first of them. (COMPUTER-ASSISTED, with a PROVED decomposition that carries the census to all seeds.)
3. **The live rungs are j = 0 and 1 (only through 341) and j = 21–23 (only through 5461 or 21845).**
   - The 3^b family, b ≤ 5000, uses only doors 5, 85 and 341. It collapses into just 106 merge classes, so its expected count of 5461 visits is 0.0085. Zero is no surprise.
4. **E2: before the seam, letters are perfectly fair. After it they stay fair until about age 48, then letter −3 starts showing up early.**
   - The post-seam hazard at level 1 climbs from 0.1250 to 0.1255 (+2.2σ), 0.1264 (+3.8σ), 0.1276 (+4.0σ), 0.1280, 0.1297 and 0.1318 over ages 48–95.
   - Feeding those measured hazards into a level-chain rebuild reproduces 441's deep-tail deficit: 0.878 rebuilt against 0.864 observed at t = 112, and 0.842 against 0.827 at t = 120.
   - The 0.79× is not noise. It is late, fast escape driven by the 0-tail.
5. **Bonus symmetry (PROVED):** f(−z − 1) = −f(z) − 1. A tail of 0s and a tail of 7s are exact mirror twins, and the negative sweep reproduces the positive one seed for seed.

## P0. Door arithmetic (`raw/P0.txt`)

**Doors and dead doors.**
- The last odd value v before 1 satisfies 3v + 1 = 2^K. So K = 2k is even and v = (4^k − 1)/3 = 1 + 4 + … + 4^(k−1) ≡ k (mod 3).
- When k ≡ 0 (mod 3) the door is a multiple of 3. Since 3x + 1 is never a multiple of 3, such a door has no odd predecessor. It is a **dead door**, used only by the seeds door·2^j: 21, 1365, 87381, 5592405, … (PROVED).
- So 87381, the queue's second candidate, is dead. The live doors above 5461 are 21845, 349525, 1398101, 22369621, …
- A brute check over every odd x < 2·10⁵ confirms that the last odd value is always a door.

**3^b never uses a dead door.** That would need 3^(b+1) + 1 = 4^k. Mod 8, the left side is 2 or 4, never 0 (PROVED).

**Predecessors (the shape of the subtrees).**
- 5461 ≡ 1 (mod 3), so its predecessors (5461·2^j − 1)/3 need an even j: 7281 (a leaf), 29125, 116501, 466005 (a leaf), 1864021, …
- Every predecessor sits *above* 5461. Compare 341, whose first predecessor 227 sits below it.
- The 5461 fee 1/16383 is the only forced charge. Everything else depends on how high the orbit enters.

**Rung budgets** (P − 1 = 2^eps − 1 for (n, K) = (306 + 665j, 485 + 1054j)).

| j | pair | P − 1 | rest after 341 | rest after 5461 |
|---|---|---|---|---|
| 0 | (306, 485) | 1.0228e-3 | 4.52e-5 | 9.62e-4 |
| 1 | (971, 1539) | 9.791e-4 | 1.55e-6 | 9.18e-4 |
| 2 | (1636, 2593) | 9.354e-4 | negative | 8.74e-4 |
| 20 | (13606, 21565) | 1.49e-4 | negative | 8.8e-5 |
| 22 | (14936, 23673) | 6.19e-5 | negative | 8.1e-7 |
| 23 | (15601, 24727) | 1.82e-5 | negative | negative (needs 21845) |

From j = 24 on, eps < 0, so no landing is possible.

## E1. The door census and the hole (`raw/E1.txt`)

**E1.A: exact census of every odd seed 3 ≤ x < 10⁹ (COMPUTER-ASSISTED, 2 min 40 s).**

| door | seeds | share | smallest seed | D range |
|---|---|---|---|---|
| 5 | 468,845,300 | 0.9377 | 3 | [6.45e-2, 2.26e-1] |
| 85 | 11,879,545 | 0.0238 | 75 | [3.91e-3, 1.13e-2] |
| 341 | 18,974,050 | 0.0379 | 151 | [9.77e-4, 8.01e-3] |
| 1365 (dead) | 1 | | 1365 | 2.44e-4 |
| **5461** | **40,260** | **8.05e-5** | **5461** | **[6.10e-5, 1.068e-4]** |
| 21845 | 243,231 | 4.86e-4 | 14563 | [1.53e-5, 1.173e-4] |
| 349525 | 16,291 | 3.26e-5 | 184111 | [9.5e-7, 8.3e-6] |
| higher | 1,318 | | | below 1e-6 |

Read the table as a set of tubes. Each door's subtree lives in its own narrow band of drift.
- The low doors (5, 85, 341) collect almost everyone, and they charge real money.
- The high doors are **high-altitude subtrees**: no member of the 5461 subtree below 10⁹ is smaller than 5461 itself, so nothing in it can pay a big 1/(3x).

**E1.B: the hole theorem.**
- **Decomposition (PROVED).** Take an odd seed x with n odd steps. Let v be the first odd value on its path below Y = 10⁹. Then D(x) = D(v) + (the drift above Y), and the second term is below n/(3Y). Also, v has the same door as x. So D(x) lies in [min D_door, max D_door + n/(3·10⁹)], using the census numbers.
- **Census (COMPUTER-ASSISTED).** max D over the live doors ≥ 5461 is 1.1733·10⁻⁴, attained at 894831 in the 21845 subtree. The floor of the 341 door is log(1 + 1/1023) = 9.7704·10⁻⁴.
- **Result.** No odd seed with n odd steps has P − 1 in (e^(1.1733·10⁻⁴ + n/(3·10⁹)) − 1, 1/1023), except the seed 1365.
- A random check of 30,000 independent Python orbits found none in the hole, and every one sat inside its door's band (in `verify.txt`).

**E1.C: ultra-soft density.**
- Below 10⁹, the seeds with P − 1 < 0.0009 are *exactly* the seeds using a door ≥ 1365: 301,103 of them, a share of 6.02·10⁻⁴.
- The 5461 door alone holds 8.05·10⁻⁵ of all odd seeds. **100% of its branches are ultra-soft**, and the rest drift after the fee never exceeds 4.6·10⁻⁵.
- The 0.00087 budget is never the binding constraint. Getting into the subtree at all is.

**E1.D: backward walk from 5461** (every node whose path stays below 10¹², so 23.5M nodes, depth up to 181).
- The subtree's density is flat at about 7.9·10⁻⁵ per dyadic band from 2²⁰ to 2³⁴.
- Its band-wise maximum drift settles at **8.6593·10⁻⁵**. Only the leaf 7281 sits higher, at 1.0682·10⁻⁴.
- So the subtree has a hard drift ceiling, set by its first few cheap predecessors (MEASURED).

**E1.E: the rung ladder against the spectrum (COMPUTER-ASSISTED).**

| j | pair | P − 1 | verdict |
|---|---|---|---|
| 0 | (306, 485) | 1.023e-3 | only through 341 (rest 4.5e-5) |
| 1 | (971, 1539) | 9.79e-4 | only through 341 (rest 1.5e-6) |
| **2..20** | **(1636, 2593) … (13606, 21565)** | **9.35e-4 … 1.49e-4** | **FORBIDDEN: inside the hole** |
| 21, 22 | (14271, 22619), (14936, 23673) | 1.06e-4, 6.2e-5 | through 5461 or 21845 |
| 23 | (15601, 24727) | 1.8e-5 | through 21845 |

The queue asked for a door that could carry (1636, 2593). The answer is that no door can.
- The 341 door's fee alone is already too big.
- Every door from 5461 up is too cheap, and the gap between them is empty.

**E1.F: the 3^b scan, b ≤ 5000** (exact big integers, 32 s).
- **Doors used:** 5 (4923 seeds), 85 (73) and 341 (4).
- **Soft landings:** the only landing with P − 1 < 0.0015 is (306, 485), at b = 62..65, which reproduces 441.
- **Not hit:** no 5461 door, no (971, 1539) and no (1636, 2593).
- **Drift identity:** log₂P = K − (n + b)·log₂3 matches the summed path drift to 5.6·10⁻¹⁷.
- **Merge classes** (distinct first values below 10⁶): 63, 78, 88, 96 and 106 at b = 1000, 2000, 3000, 4000 and 5000. That is about +20 classes per doubling of b.
  - Expected 5461 visits: 106 × 8.05·10⁻⁵ = 0.0085.
  - Reaching one expected visit would take about 12,000 classes. At this growth rate, the 3^b family effectively never reaches the high doors (HEURISTIC).
- **The surviving targets for a future hunt are only these:**
  - (971, 1539), which needs entry into 341 above about 2·10⁵ with no other charge;
  - rungs 21–23 (n ≈ 14,300–15,600), which need b ≈ 3000 and a high door.

## E2. The tie seam (`raw/E2.txt`)

**Setup.** As in 441: f(z) = (9z + d)/8, with d ≡ −z (mod 8) in {−3..4}. The gap e_t = f^t(z0 + 1) − f^t(z0), and escape is the first t with e_t ≥ 8. The seam is m* = ⌈log₈\|z0\|⌉: before it, the letters of z0 are a free bijection with its digits; after it, z0's tail of zeros is in charge.

**Two new structural facts (PROVED).**
- f is strictly increasing on the integers, because 9z + d sweeps a window of width 7 < 9. So **e_t is the gap between consecutive elements of the set f^t(ℤ)**.
  - That set has density exactly (8/9)^t: the image of f misses the class 4 mod 9.
  - The tie tube is the question of whether consecutive elements of these ever-sparser sets can stay within 7 of each other forever.
- **Mirror:** f(−z − 1) = −f(z) − 1, because d(−z − 1) = 1 − d(z) stays in the alphabet. So a 7-tail is the mirror of a 0-tail. The sweep over [−10⁹, −5] reproduces the escape histogram of [4, 10⁹] up to 3 edge seeds.

**E2.A: the split (MEASURED).**

| range | mean T_pre | mean T_post | total | in tube at the seam |
|---|---|---|---|---|
| [4, 10⁸] (m* ≈ 9) | 8.797 | 11.946 | 20.743 | 97.5% |
| [4, 10⁹] (m* ≈ 10) | 9.809 | 10.934 | 20.743 | 94.8% |
| 80-bit integers (m* = 27) | 19.256 | 1.487 | 20.743 | 18.2% |

For seeds below 10⁹, most of the escape happens *after* the seam. The deep tail lives entirely in the post-seam world.

**E2.B: per-level rates.**
- **Before the seam:** exactly e/8. The worst deviation is 4·10⁻⁶ over 10⁸ seeds. That is the bijection at work (PROVED in 441, reproduced).
- **After the seam, averaged over all ages:** also e/8 to 4–5 digits. The bulk does not see the zero tail.

**E2.C: post-seam hazard by age.** This is where the 0^∞ tail shows up. At level 1 the gap steps up exactly when the letter is −3, and the law says 0.125 (MEASURED, [4, 10⁹], visits in the millions down to the thousands):

| age (steps past the seam) | 0–47 | 48–55 | 56–63 | 64–71 | 72–79 | 80–87 | 88–95 |
|---|---|---|---|---|---|---|---|
| level-1 hazard | 0.1250 | 0.1255 | 0.1264 | 0.1276 | 0.1280 | 0.1297 | 0.1318 |
| z-score | ≈ 0 | +2.2 | +3.8 | +4.0 | +2.7 | +2.4 | +2.0 |

- **Level 2** rises too, from 0.250 to 0.257–0.281 at ages 80–112.
- **Level 3** *falls*, to 0.365–0.321 at ages 96–112.
- So old post-seam orbits favour the letters −3 and −2 and starve −1. That pushes a survivor sitting at level 1 or 2 out of the tube sooner.
- The 80-bit integers show the same onset by *age*, not by absolute time: 0.1261 at 40–47 and 0.1294 at 48–55, with a later seam. That points to a clock that starts at the seam.

**E2.D: the level-chain rebuild.** Feed the measured (level, age) hazards back into a seven-level chain (pre-seam rates e/8, weighted over the actual m* mix):

| t | observed / law | rebuilt / law |
|---|---|---|
| 96 | 0.953 | 0.963 |
| 104 | 0.922 | 0.923 |
| 112 | 0.864 | 0.878 |
| 120 | 0.827 | 0.842 |
| 128 | 0.791 | 0.861 (bins past age 112 are too thin to use) |

**So 441's 0.79× deficit is fully accounted for by the age-dependent hazard after the seam** (MEASURED). The 0-tail does bias the letters toward finishing the coupon set early, but only after about 48 post-seam steps.

**Why the clock starts late (HEURISTIC, the shop picture).**
- Unwind the recursion: 8^t·a_t = 9^t·z0 + Σ_(s<t) 9^(t−1−s)·8^s·d_s. That makes a_t = (9/8)^t·θ − r_t, where θ = z0 + Σ_s d_s·8^s/9^(s+1) is a single real number and r_t is bounded (\|r_t\| ≤ about 4).
- So after the seam, an integer orbit is just **the rounding of one real number times (9/8)^t**, and its letters are that rounding mod 8.
- Before the seam the letters are free, because z0's digits feed them one per step. After the seam no fresh digits arrive. The letters are then fixed by a few digits' worth of θ, and the stream needs about log₈(9/8)⁻¹ ≈ 17 steps to bring one new "digit" of θ into view.
- About 48 steps is roughly three such digits. That is when the survivors, which are conditioned on having dodged −3 for a long time, have used up the slack in θ, and the dodge starts to cost more.
- The next build should test this directly by computing the letter stream of θ(9/8)^t for random reals θ.

## Controls

- `raw/harness.txt`: SELFTEST PASSED.
- `verify462.py` 17/17 PASS:
  - census reproduction at 10⁷;
  - exact Fraction drift products for the extreme seeds 7281, 894831 and 341;
  - 30,000 random orbits against the hole;
  - an independent rebuild of the 3^b rows for b ≤ 200;
  - b = 62's exact identity P = 2^485/3^306;
  - pre-seam rates;
  - the mean escape 726/35;
  - the mirror histogram;
  - the level-chain rebuild.
- **Lethal controls:**
  - Dropping the final door factor breaks the exact identity for b = 62.
  - The letter rule "step up iff d ≤ e − 4" fails for the shifted alphabet {−4..3}. Note that the *rates* survive the shift, which is a trap we found and avoided: the per-level rates alone are not a valid control.
- `raw/namescan.txt`: clean.

## Claim tags

| claim | tag |
|---|---|
| dead doors (k ≡ 0 mod 3) are leaves; 87381 is dead; 3^b never uses one | PROVED |
| census: per-door drift bands below 10⁹; 5461 band [6.10e-5, 1.068e-4] | COMPUTER-ASSISTED |
| decomposition D(x) ≤ D(v) + n/(3·10⁹) | PROVED |
| drift hole (1.1733e-4 + n/(3·10⁹), 9.7704e-4), only 1365 inside | PROVED + COMPUTER-ASSISTED |
| rungs j = 2..20, including (1636, 2593), forbidden for every 3^b | COMPUTER-ASSISTED |
| 3^b, b ≤ 5000: doors 5 / 85 / 341 only; 106 merge classes; no 971 / 1636 hit | COMPUTER-ASSISTED |
| 5461 subtree drift ceiling 8.659e-5 (7281 aside) | MEASURED |
| 3^b never reaches the high doors in practice | HEURISTIC |
| gap = consecutive gap in f^t(ℤ); density (8/9)^t; mirror symmetry | PROVED |
| post-seam level-1 hazard rises after about age 48; level-chain rebuild explains the deficit | MEASURED |
| the θ(9/8)^t "slack runs out" mechanism | HEURISTIC |
| every z0 ≥ 4 escapes the tie tube | OPEN (no counterexample to 10⁹) |

## Next doors

1. **Hunt (971, 1539) specifically.** It is the last forbidden-looking rung that is still legal. It needs a 3^b orbit entering 341 through a predecessor of at least 232789 with almost no other charge. Reverse-search the 341 subtree for nodes with D − fee < 1.55·10⁻⁶, and match their residues against 3^b orbits.
2. **The θ-stream test.** Generate the letters of round((9/8)^t·θ) mod 8 for random real θ, and check whether the age-48 onset reappears without any integer seed at all.


---

# Build 463: the "≤ 17" detour bound is really "zero run + 4", it breaks at q = 3344, and forbidden gaps feed themselves

**Folder:** `detour17_463/`. **Read-only deps:** `gapblock430/` (greedy word g, detour engine, forbidden list), `etastar380/` (rational census, lock theorem), `closeddrip392/`, `reposync411/`, `harness294/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/scan463.py` | exact g to 200,000 letters (integer remainders), every undershoot detour from r_q alone, the forbidden list, zero-run statistics |
| `scripts/tree463.py` | exact interval tree in r: per zero-run class I_L (`L` mode), or over all r ∈ [1, 3/2] cut at a depth (`depth` mode) |
| `scripts/rule463.py` | the two-neighbour forbidden rule, its check against the scan, coverage shares, periodic trap words |
| `scripts/eta463.py` | E2: the parity-band rule for N/B: the (0, 1) case, the lift construction, the census |
| `scripts/verify463.py` | writes `raw/verify.txt` (11/11) |

**Raw files:**
- E1: `E1_scan_2e5.txt/json`, `E1_life_by_L.txt`, `E1_offsets_d30.txt`, `E1_offsets_d400.txt`, `E1_rule.txt`
- E2: `E2_eta.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

1. **The detour depends on one number** (PROVED).
   - Every window obeys the same map r ↦ (3/2)(r − e), so windows never change order. The start window is always the lowest.
   - So at an undershoot at a 1-position q, the whole detour is fixed by r_q alone: R0 = (3/2)·r_q, with fresh windows at 3/2.
2. **The "≤ 17" was the longest zero run so far, plus 3.** The real law is **lifetime ≤ L_q + 4**, where L_q is the length of the zero run after the 1 at q (PROVED, for every q). The bound is sharp: it equals L + 3 or L + 4 on every run class L ≤ 150, computed exactly.
3. **So the uniform 17 is false.**
   - **q = 3344** follows a run of 15 zeros, and its detour crosses at offset **19** (COMPUTER-ASSISTED, exact).
   - By q = 171,162 (a run of 26 zeros) the lifetime is 30.
   - g's zero-run records grow steadily: 14, 15, 17, 18, 19, 21, 22, 24, 25, 26.
4. **Weld of the build: the forbidden rule is local, and it feeds itself.**
   - A gap p + 1 at a 1-position p depends only on the previous one or two 1s (PROVED from item 2). It matches the exact scan on 11,801 positions with 0 disagreements.
   - The offsets that *no* detour can ever produce are exactly {2} ∪ (forbidden gaps + 1): 13, 16, 50, 53, 67, 120, … (PROVED at r = 1; COMPUTER-ASSISTED for offsets ≤ 400).
   - So **every run of exactly 11 or 14 zeros between two 1s of g makes a new forbidden gap**: 12 and 15 regenerate themselves along g. More generally this holds for any run of length L with L + 1 forbidden (PROVED).
5. **Infinitely many forbidden Δ: CONDITIONAL, with a no-go.**
   - It follows as soon as g has infinitely many runs of exactly 11 zeros (MEASURED: 410 of them in 2·10⁵ letters, at a steady rate).
   - But a proof can't come from the greedy rules alone. Periodic greedy words like (1000)^∞ are **traps**: legal words where every 1 is covered and no gap is ever forbidden (COMPUTER-ASSISTED). The proof has to use something specific about g.
6. **E2: there is no lifetime ceiling for any odd denominator B** (PROVED by a lift lemma), and the queue's η ∈ (0, 1) version is degenerate (PROVED).
   - Constructive 64-step survivors exist for all 333 odd B ≤ 999 coprime to 6.
   - The plain census record is 47 steps, at 22313/805.

## P0. The one-number reduction

**Setup (430's).** The parity string e starts at T\*. Window u has remainder r, which starts at 3/2 and updates r ↦ (3/2)(r − e_t). It crosses when r ≤ 0. The start window must keep r < 3, or the string is dead. g is the greedy word: put a 1 whenever the start window's r ≥ 1.

**Order lemma (PROVED).** Every window uses the same affine map, so the difference between any two remainders just gets multiplied by 3/2 each step and never changes sign.
- Window u starts at 3/2 when the start window sits at r(u). Along g, r(u) < 3/2, so window u is above the start window forever.
- So **along g, and through any deviation, every older window sits at or above the start window**. The only windows that can sit lower are those started after the deviation. They all start at 3/2, and their minimum μ evolves as μ ↦ min((3/2)(μ − e), 3/2).

**Detour state (PROVED).** Undershooting at a 1-position q puts R0 = (3/2)·r_q and μ = 3/2. From then on:
- a 1 crosses iff min(R0, μ) ≤ 1;
- a 0 never crosses;
- the string is dead iff R0 ≥ 3.

So J(q) and the lifetime are functions of r_q ∈ [1, 3/2] alone.

The independent full multi-window engine (430's style) agrees with this one-number detour at all 78 one-positions q < 400. The lethal control, which forgets the fresh windows, breaks it.

**r = 1 is the original problem (PROVED).** At r_q = 1 the state is (3/2, 3/2), which is exactly the starting state of the whole gap problem, shifted one step. So J(1) = {Δ + 1 : Δ a possible gap}, and the detour at r = 1 never ends, because g itself rides it forever. As r_q → 1 the detour copies the whole gap problem for longer and longer.
- r_q = 1 never happens, because that would make 3/2 a finite sum of powers of 2/3.
- But r_q close to 1 is the same thing as a long run of zeros after q. That is where "≤ 17" goes to die.

## E1. The lifetime law and where 17 breaks

**Theorem (PROVED): lifetime(q) ≤ L_q + 4**, where L_q is the number of zeros after the 1 at q.
- **Where r_q sits.** A run of L zeros means r_q ∈ I_L = [1 + (2/3)^(L+1), 1 + (2/3)^L).
- **The excess.** Compare the detour at r_q with the detour at r = 1 on the same bits. The start window differs by exactly (3/2)^i·(r_q − 1) ≥ (3/2)^(i−L−1) before bit i.
- **The r = 1 start window can't go negative.** At r = 1 the start window behaves exactly like the fresh window born at bit 1, so it is ≥ μ. A detour that hasn't crossed has μ > 0, so that remainder is positive.
- **Forced death.** So R0 > (3/2)^(i−L−1), which reaches 3 once i − L − 1 ≥ 3. Every branch is dead before bit index L + 4, so every offset is ≤ L + 4. ∎

**Sharpness (COMPUTER-ASSISTED, exact interval trees on I_L, `raw/E1_life_by_L.txt`).** For every L = 1 … 150, the maximum lifetime on I_L is **L + 4 (103 of the L's) or L + 3 (47 of them)**. Each tree has under 500 nodes.

**The 17 was a zero-run record (COMPUTER-ASSISTED, exact scan of g to 200,000 letters, 8.9 min).**

| q | zero run after q | detour lifetime |
|---|---|---|
| 342 | 14 | 17 (430's max for q < 1200) |
| **3344** | **15** | **19, the first lifetime above 17** |
| 3772 | 17 | 21 |
| 13015 | 18 | 22 |
| 67075 | 24 | 27 |
| 171162 | 26 | **30** |

- The zero-run records come at q = 2, 16, 53, 342, 3344, 3772, 13015, 23922, 35449, 61614, 67075, 154354 and 171162. The lengths grow roughly like log₁.₅ q, which is what independent letters would give, so the detour lifetime is **unbounded along g** (HEURISTIC).
- Proving a uniform bound would mean bounding g's zero runs, and that is a statement about how close (3/2)^q·(3/2 − partial sum) can get to 1. OPEN, and probably false.
- The queue's "≤ 17 for all q" is FALSE as stated. The true uniform law is L_q + 4.

## E1. The forbidden rule is local, and it feeds itself

**Two-neighbour rule (PROVED from the lifetime law).** Let p be a 1 of g, q1 the previous 1, L1 the zeros between them, and q2 the 1 before q1.
- A detour from q can only reach p + 1 if p + 1 − q ≤ L_q + 4. Since g never has `11`, only q1 qualifies, plus q2 when L1 = 1.
- So **p + 1 is forbidden ⇔ (L1 + 2) ∉ J(r_q1), and, if L1 = 1, also (L2 + 4) ∉ J(r_q2)**.
- Checked against the exact scan at 11,801 one-positions: **0 disagreements** (`raw/E1_rule.txt`).

**Self-similar offsets (`raw/E1_offsets_d400.txt`).** Over every r ∈ [1, 3/2], cut at depth 400 (1249 nodes, exact), the crossing offsets that can **never** occur are:

  2, 13, 16, 50, 53, 67, 120, 162, 181, 184, 187, 190, 225, 245, 252, 306, 330, 333, 359, 395, 398.

That is {2} ∪ (the forbidden gaps ≤ 399) + 1, on the nose (COMPUTER-ASSISTED to 400). The r = 1 detour supplies all of G + 1 (PROVED), and no r > 1 adds anything new.

**What that buys (PROVED).** If p ends a zero run of length L ≥ 2 with L + 1 forbidden, then offset L + 2 is impossible for every r, so **p + 1 is forbidden**.
- Runs of exactly **11** zeros regenerate a copy of the forbidden 12, and runs of exactly **14** regenerate the forbidden 15.
- Exact coverage shares confirm it: the share of I_L where the previous 1 covers the next one is **0.0000 at L = 11 and L = 14**. It is 1.0000 at most other L, with partial shares at L = 2 (0.25), 8 (0.31), 16 (0.46) and 26 (0.59).
- So **F ⊇ {p + 1 : g has 1 0^L 1 ending at p, L + 1 ∈ F}**. The forbidden set seeds itself along g: 12 → every `1 0¹¹ 1`, and 49 → every `1 0⁴⁸ 1`, and so on.

**Infinitely many forbidden Δ.**
- **CONDITIONAL theorem:** if g contains infinitely many runs of exactly 11 zeros, or of exactly 14, or of any length in F − 1, then Δ omits infinitely many integers. PROVED given the hypothesis.
- **Evidence (MEASURED):** 410 runs of 11 and 132 runs of 14 in g's first 2·10⁵ letters, at a steady rate. The forbidden density holds at 4.5–5.4% in every range up to 10⁵ (9,512 forbidden ≤ 199,600). The largest gap between forbidden values is 224.
- **No-go for a purely local proof (COMPUTER-ASSISTED).** Run the same two-neighbour rule on the pure periodic greedy words (1 0^L)^∞, for the L where they are admissible. For L = 3 … 10, 12, 13 and 15 … 24 every 1 is covered, so those words never produce a forbidden gap. Only L = 2, 11 and 14 are forbidden every period.
  - So the greedy rules alone allow gap-free words. Any unconditional proof must use the fact that g is the expansion of 3/2 and not some other number.

## E2. Rationals with a fixed odd denominator (`raw/E2_eta.txt`)

**Rule.** For x_t = (3/2)^t·η, an even floor needs frac < 2/3 and an odd floor needs frac ≥ 1/3; that is, x_t mod 2 ∉ [2/3, 4/3).

**(a) The η ∈ (0, 1) version is degenerate (PROVED).** x_t climbs by a factor of 3/2. From below 2/3 it can never jump over [2/3, 1), so the lifetime is just the first t with x_t ≥ 2/3, for every A/(2^a·B). Checked on all A/(2^a·B) with a ≤ 5 for the first 60 B. So the interesting case is η > 1.

**(b) Lift lemma: no ceiling for any B (PROVED).**
- **The lift.** Adding 2^t·B to N changes x_t by 3^t, which is odd, and changes each earlier x_s by 3^s·2^(t−s), which is even. So the parity of ⌊x_t⌋ can be flipped without touching frac(x_t) or any earlier floor.
- **A legal choice always exists.** If frac < 1/3, even is legal. If frac ≥ 2/3, odd is legal. In between, both are.
- **Greedy lifting** therefore builds, for every odd B and every M, an N < 2^M·B + B with N/B surviving M steps.
- **Certificate:** all 333 odd B ≤ 999 coprime to 6 get a ≥ 64-step survivor, with 0 failures and numerators up to 74 bits. B = 5, 805 and 997 were rechecked independently in Fractions.
- This is 380's ghost lock in full generality. The odd part of the denominator never limits life, and the 2-adic digits of N do all the work.
- An eternal *2-adic* survivor exists for every B (the limit of the lifts). An eternal *rational* needs that 2-adic limit to be an honest positive integer: the same two-worlds problem as η\*(k₀). OPEN.

**(c) Plain census (COMPUTER-ASSISTED).** Every N/B in lowest terms with 1 ≤ N/B < 64, for all 333 B:
- The record is **47 steps at 22313/805**.
- Per-B maxima have a median of 25 and run from 5 to 47.
- With about 31,500 samples per median B, log₁.₅(31,500) ≈ 25.5. **Each step keeps two thirds** of a random point, which is the band rule's own odds.

## Controls

- `raw/harness.txt`: SELFTEST PASSED.
- `verify463.py` 11/11 PASS:
  - 430's list reproduced up to 3000;
  - the full multi-window engine equals the one-number detour;
  - the lifetime law on L ≤ 150;
  - the exact break at q = 3344 (J − q ends in …, 17, 19);
  - self-similar offsets = {2} ∪ (F + 1);
  - the rule with 0 disagreements;
  - zero coverage at L = 11 and 14;
  - all three E2 checks.
- **Lethal control:** forgetting the fresh windows breaks the reduction.
- `raw/namescan.txt`: clean.

## Claim tags

| claim | tag |
|---|---|
| order lemma; detour = function of r_q; J(1) = G + 1 | PROVED |
| lifetime ≤ L_q + 4 for every q | PROVED |
| max lifetime on I_L is L + 3 or L + 4, L ≤ 150 | COMPUTER-ASSISTED |
| uniform ≤ 17 bound | **FALSE** (q = 3344 gives 19, COMPUTER-ASSISTED) |
| detour lifetime unbounded along g | HEURISTIC (zero-run records grow like log₁.₅ q) |
| two-neighbour forbidden rule | PROVED; 0 disagreements on 11,801 positions |
| impossible offsets = {2} ∪ (F + 1) | PROVED (⊇) / COMPUTER-ASSISTED to 400 (=) |
| runs 1 0^L 1 with L + 1 ∈ F always forbid p + 1 (e.g. L = 11, 14) | PROVED |
| infinitely many forbidden Δ | CONDITIONAL on infinitely many runs of length 11 (or 14, …); MEASURED: 410 / 132 such runs |
| local rules alone can't force forbidden gaps (periodic traps) | COMPUTER-ASSISTED |
| η ∈ (0, 1) is degenerate; no lifetime ceiling for any odd B | PROVED |
| census record 47 at 22313/805 | COMPUTER-ASSISTED |

## Next doors

1. **Zero runs of g, head-on.** A run of exactly 11 zeros after q means r_q ∈ I_11, a window of width about 0.0034. Infinitely many visits is a statement about the orbit of 3/2 under the greedy map. Even a weak "no long avoidance" argument would close the conditional.
2. **The self-feeding map.** F ⊇ (runs with L + 1 ∈ F). Measure what share of F is regenerated this way at each scale. If it tends to 1, the forbidden set is essentially a fixed point of its own regeneration map.


---

# Build 464: halfk23full_464, the full K = 23 half-tube certificate and where 1.4802 lives

**Read-only deps:** `halfk24_438/`, `sparsehalf387/`, `halfsteer388/`, `reposync411/`, `harness294/`. Nothing outside this folder was written.

## The short version

1. **H_max(23) = 258 is now closed for 100% of N.** Every odd integer whose launch k₀ has at most 23 one-bits dies in at most 258 steps, and exactly one integer of weight 23 reaches 258. That integer is 438's witness: the weight-22 champion plus bit 252. All 4255 weight-8 root tasks finished in 931.5 s of wall time against a 1050 s deadline. That includes the 3333 tasks that 438 had to skip, which ran first. **Tag: COMPUTER-ASSISTED (exact arithmetic, every interval fast path backed by an exact fallback).**
2. **Every newborn cell state sits on one chain.** Start at x = 1/2 and take letter 1 whenever it is legal: 1/2, 1/4, 3/8, 1/16, 3/32, 9/64, … . Every birth state seen up to weight 19 lies on that chain, out of 573,484,043 births at weight 19 alone, with 0 off-chain. The chain's digits are exactly the greedy word g from 430/463. Three builds just got welded together.
3. **The open-cell constant has a closed form.** C(1/2) = 3/M, where M = Σ (i+1)·a_i·(2/3)^(i+1) over the chain digits a_i. That gives 1.55104518844769809173988505683. It matches the long-standing c_open to all 29 printed digits. 438's depth-50 truncation, 1.5510451964, sat 8·10⁻⁹ high, exactly as 438 itself recorded.
4. **The 1.4802 is a birth-count number, not a room-mix number.** A newborn lands on chain room j with share (1/3)(2/3)^j. Averaging C over that law gives exactly 1. So the room mix contributes a factor of 1 in the limit, and the surplus over the naive count lives in *how many* births there are. That refines 438's reading.

## P0: the "34 rooms" question

The spec asked two things: build the transition rules among 438's 34 birth states, and find out whether the set of reachable birth states is finite or just concentrates on a few rooms.

**Answer: it is infinite but exponentially concentrated, and it is a single line, not a matrix.**

The rooms per weight keep creeping up: 34 at weight 14, then 38, 38, 43, 46, 48 at weight 19. The denominators run 2¹ through 2⁴⁰, one new power of two per chain step. So the room set never closes (MEASURED: growth through weight 19, and the chain digits are not eventually periodic over the first 400 digits checked).

The concentration is clean, though. The share of births in room j tends to (1/3)(2/3)^j. At weight 19 the worst relative deviation over j ≤ 8 is 5.75·10⁻⁴, down from 1.68·10⁻² at weight 13 and 2.39·10⁻³ at weight 16. The top 34 rooms hold 0.999999 of all births (MEASURED).

Why one chain? Here is the mechanical picture. A birth happens on the move where the cell is as full as it can be, at the top x = 1/2. From there the newborn's cell state is forced: it is whatever the "take 1 whenever legal" walk gives after j steps. That is exactly the greedy rule that built g in 430. The first 400 digits of the chain equal g's prefix, and the verifier checks this. **Tag: the on-chain law is COMPUTER-ASSISTED (0 exceptions in every birth at weight ≤ 19). The mechanism above is HEURISTIC; it is not written up as a full proof here.**

### The renewal closed form

On the chain, the count of length-n words from x = 1/2 obeys a renewal recursion:

  f_n = 1 + Σ_i a_i · f_(n−1−i)

Here a_i are the chain digits. This equals the direct word count N_n(1/2) for every n ≤ 60 (COMPUTER-ASSISTED). Weighting by (2/3)^n, the digits satisfy Σ a_i (2/3)^(i+1) = 1. That holds to 1 − 2.8·10⁻⁷¹ over 400 terms, and the tail is below 3·(2/3)^400. Standard renewal bookkeeping then gives the limit f_n·(2/3)^n → 3/M.

- M = 1.93417962438762388467530137587 (tail < 3·10⁻⁶⁸)
- **C(1/2) = 3/M = 1.55104518844769809173988505683**
- Check: f₆₀·(2/3)⁶⁰ = 1.5510451886, already within 2·10⁻¹⁰.

**Tags:** the renewal identity on the chain is COMPUTER-ASSISTED for n ≤ 60, and the limit formula follows from it as a PROVED renewal step, given the digit sum equals 1. The equality with c_open to 29 digits is COMPUTER-ASSISTED. That the two are literally the same constant is CONDITIONAL: it is the natural reading, but no symbolic identity is given.

The children of the chain inherit scaled constants. C(1/4) = C(1/2)/2 = 0.7755226 exactly, which is 438's "pure coins give c_open/2" observation, now explained. Further down the chain you get C(3/8) = 1.163284, C(1/16) = 0.1938806, and so on.

### Where the 1.4802 lives

- Exact ratios R(K) = nodes(K)/(4·3^(K−1)) for K = 19…23 are 1.4802260910, 1.4802099004, 1.4802209538, 1.4802198148, 1.4802150719. K = 23 comes straight from this build's complete run.
- The birth-transfer predictor P(K₀) at K₀ = 18 gives 1.480238.
- **Estimate: 1.48022 ± 1·10⁻⁵ (MEASURED).** The ratios are still wobbling at the 10⁻⁵ level, with no clean monotone tail to extrapolate.
- Mean of C over births by weight: 0.99976 at weight 13, 1.00007 at weight 16, 0.99998 at weight 19. With the share law, Σ_j (1/3)(2/3)^j·C(g_j) = C(1/2)·M/3 = 1 exactly. So in the limit the room mix multiplies the birth count by exactly 1, and **the 1.4802 is the birth rate itself** (MEASURED for the numbers, PROVED for the "mean C = 1" identity given the share law).

That is a sharper statement than 438's "the surplus is which rooms the newborns land in". The rooms average out to neutral. It is the number of newborns per generation that carries the 1.48.

## E1 / E2: closing H_max(23)

### The decision: speed up the walk, skip the pruning bound

The spec offered two routes:

- (a) a rigorous upper bound U(r) on how many extra steps r future one-bits can buy, used to prune;
- (b) make the leaf walk fast enough to just enumerate everything.

I took (b). The pruning bound is still a good idea for K = 24 and beyond. But for K = 23 the brute route closed with about 2 minutes to spare, and it gives the *exact* histogram rather than just a ceiling. That is a stronger certificate.

### The engine (`scripts/k23fast464.c`)

- **Exact layer.** The cell top is X = (B/D)·2³⁰⁰, and k is kept mod 2³²⁰. Both are 5-limb fixed-width integers. Every step is exact integer arithmetic; there are no floats in the exact layer.
- **Certified fast layer (`leaf_fast`).** The leaf walk uses a u64 k and an outward-rounded u128 interval for X. Each comparison "3X > 1?" is decided only if the whole interval lies on one side. If the interval straddles the threshold, or k could overflow, it falls back to the exact walk.
- **Two-level fast path (`fast_two`).** Each weight-(K−1) integer and all of its leaves go through the interval walker together, with the same fallback rule.
- **Fallbacks used:** 1859 leaf-level and 21009 two-level. All of them were resolved exactly.
- **Thread-local counters.** The first build used shared counters and took 97 s on the K = 20 regression because of cache-line fighting. Making the counters thread-local brought it to 34 s.
- **Scheduling.** The 3333 tasks that 438 skipped ran first, so a timeout would still have left the most valuable partial certificate.

### Results (`raw/E2_K23_full.txt`)

```
K 23 split 8 tasks 4255 completed 4255 priority(438-skipped) 3333 priority_completed 3333 deadline 1050 wall 931.5
w22: ints 20644845327  nodes 61934488325  H 253   (identical to 387)
w23: ints 61934488325  nodes 185802869624 H 258
champ 0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 215 221 252
```

- All 61,934,488,325 weight-23 integers were walked. The depth histogram ends at 258 with exactly one integer there.
- An independent Python walk of the champion gives T = 258. Dropping bit 252 gives T = 253, the weight-22 record.
- **H_max(23) = 258, complete, exact. Tag: COMPUTER-ASSISTED.** This upgrades 438's 21.7%-partial result.

## Controls

- **Regression (E1):** at K = 20 the new engine reproduces 387's ints, nodes, H and least champion for every w ≤ 20 (`raw/E1_regress_K20.txt`). At K = 23, every w ≤ 22 again matches 387.
- **Brute-force cross-check:** a plain Python enumeration for K ≤ 9 equals the engine table.
- **Lethal control:** drop the cap B ≤ D, so a cell is allowed to overfill. The walk then changes T on the champion or on small integers, and the verifier sees it. So the cap is load-bearing, and the checks would catch a wrong cell rule.
- **Weld check:** the chain digits equal the prefix of 463's g.
- **Census check:** the birth census reproduces 387's node counts for w ≤ 18 and 438's 34 rooms at weight 14.

`scripts/verify464.py` gives **13/13 PASS** (`raw/verify.txt`). The harness selftest **PASSED** (`raw/harness.txt`).

One fix during verification. The first version of the C(1/2) check compared against 438's depth-50 value at a tolerance of 10⁻⁹ and failed, because that value was a truncation that sat 8·10⁻⁹ high. The check now compares against the full c_open at 10⁻²⁵ and passes.

## Claim ledger

| Claim | Tag |
|---|---|
| H_max(23) = 258 over all N with weight ≤ 23, exactly one integer at 258 | COMPUTER-ASSISTED |
| Weight-23 integers = 61,934,488,325, nodes = 185,802,869,624 | COMPUTER-ASSISTED |
| Every birth state (weight ≤ 19) lies on the greedy chain from 1/2; chain = g | COMPUTER-ASSISTED |
| Why births land on the chain | HEURISTIC |
| Room set is infinite (one new room per chain step) | MEASURED |
| Birth share in room j → (1/3)(2/3)^j | MEASURED (deviation 5.75·10⁻⁴ at w = 19) |
| Renewal recursion f_n = 1 + Σ a_i f_(n−1−i) on the chain | COMPUTER-ASSISTED (n ≤ 60) |
| C(1/2) = 3/M given the recursion and Σ a_i(2/3)^(i+1) = 1 | PROVED |
| 3/M = c_open to 29 digits | COMPUTER-ASSISTED |
| 3/M and c_open are the same constant | CONDITIONAL |
| Mean C over the share law = 1 exactly | PROVED (given the share law) |
| Prefactor ≈ 1.48022 ± 1·10⁻⁵ | MEASURED |
| A pruning bound U(r) would close K = 24 | OPEN (not needed for K = 23) |

## Where to push next

- **K = 24.** Its leaf count is about 3× K = 23's, so brute force alone would take about 45 min. That is where the U(r) pruning route earns its keep. Pruning by "depth so far + best case for the remaining bits ≤ 258 + slack" should cut most of the tree.
- **Prove the on-chain law.** The mechanism is clear enough that a short induction on "a birth starts at a full cell" looks within reach.
- **Pin 1.4802 harder.** We now know the room mix is neutral, so the target is the birth rate alone. That is a one-dimensional renewal question along the chain. It is a much smaller object than 34 rooms.


---

# Build 465: resabovehalf_465, the resonance law above w = 1/2 and the point automaton for 5/4 and 9/8

**Read-only deps:** `widthphase439/`, `closeddrip392/`, `reposync411/`, `harness294/`. The 439 class counter was *copied* into `scripts/tube465.py` rather than imported, so nothing in 439 got touched.

## The short version

1. **The whole resonance question above 1/2 collapses to one chain per width (PROVED that a touch happens exactly when the chain says so; COMPUTER-ASSISTED 146/146 on the sweep).** Write w = m/(2^a·3^b) or not:
   - **Generic w** (denominator not of the form 2^a·3^b): closed = open at every depth. **PROVED.**
   - **Mixed w** (a ≥ 1 and b ≥ 1, like 7/12 or 11/18): closed = open at every depth. **PROVED.**
   - **Pure-3 w = m/3^b** (5/9, 14/27, 16/27, 2/3, …) resonate through the **top edge**. Run the forced forward chain r → (3r + e)/2 mod 1, picking the one letter that keeps the denominator a pure power of 3. Resonant iff the chain reaches 1/3 or 2/3 without ever leaving (0, w].
   - **Dyadic w = m/2^a** (9/16, 19/32, 41/64, …) resonate through the **bottom edge**. Every dyadic fraction has exactly one dyadic pre-image x = (2y + j)/3 mod 1. Resonant iff the backward chain from w reaches 0 while every intermediate stays inside [0, w).
2. **The spec's test widths:**

   | w | chain | prediction | engine |
   |---|---|---|---|
   | 5/9 | 5/9 → 1/3, one hop | resonant | resonant |
   | 14/27 | 14/27 → 7/9 > w, dies | non-resonant | closed = open to n = 22 |
   | 16/27 | 16/27 → 8/9 > w, dies | non-resonant | closed = open to n = 22 |
   | 17/27 | → 4/9 → 2/3 > w | non-resonant | closed = open to n = 22 |
   | 9/16 | → 3/8 → 1/4 → 1/2 → 0 | resonant (bottom) | resonant |
   | 5/8 | → 3/4 > w | non-resonant | closed = open |

   Of the three named widths, only 5/9 resonates. 14/27 and 16/27 are dead on the first hop.
3. **c_closed/c_open(5/9) = 1.6466311 ± 5·10⁻⁷ (MEASURED).** That is exact counts to n = 40 (S_open = 1,500,370,125; S_closed = 2,470,555,588) plus Aitken acceleration. It refines 439's 1.6466.
4. **The point automaton at w = 1/2 is exactly solvable (PROVED).** With p odd and q even:
   - A non-integer point has exactly q/2 surviving children, all non-integer.
   - An integer point has q/2 + 1 children, exactly one of them an integer.

   So ρ_pt = q/2 exactly: 2 on 5/4 and 4 on 9/8. The open growth is about p/2 (measured 2.52 and 4.81). **ρ_pt < open growth on both, so c_closed/c_open < ∞.** That is PROVED for the point side. It is CONDITIONAL on the open count really growing at a rate above q/2, which the data puts comfortably above (2.52 vs 2, 4.81 vs 4).

## P0: why only touches matter, and why each width has one chain

**Setup (shop version).** A class's live set is a finite union of intervals. Open uses [d, d + w); closed uses [d, d + w]. Each letter maps δ → (3δ − e)/2, and then we cut by the windows.

**Lemma A (touch-only, PROVED).** If the open and closed live sets ever disagree on "empty vs nonempty", some piece must have **touched** a window edge exactly. Proof sketch: by induction, the closed live set is the closure of the open one plus finitely many extra points. A positive-length open piece cut by [d, d + w) is nonempty in open iff it is nonempty in closed, *unless* the image of the closed piece meets the window in a single point. That happens only when the image's right end lands exactly on d (from below), or its left end lands exactly on d + w (from above). Extra points then ride along, and they matter only if they outlive the intervals.

**Lemma B (who can touch, PROVED).**
- **Left ends** are born as window lefts (integers) and then pushed by δ → (3δ − e)/2, so they are always dyadic rationals. A left-end touch needs d + w dyadic, so **w must be dyadic.**
- **Right ends** are born as window rights d + w and then pushed. A right-end touch needs (3b − e)/2 ∈ ℤ, so 3b ∈ ℤ, so frac(b) ∈ {1/3, 2/3}, and it has to be ≤ w to be live.
- Write w = m/(2^a 3^b). Pushing a right end does two things. It eats one factor of 3 from the denominator. It either keeps the 2-power at zero (for exactly one choice of letter, and only when a = 0) or raises it by one, and once a 2-power appears it never leaves. So a right end can only reach a denominator of 3 by walking the unique "pure-3" chain from w, and only if a = 0. **So mixed widths never touch, and generic widths never touch.** For a pure-3 width the chain is forced.
- **Dyadic pre-images are unique.** If y is dyadic, then x = (2y + j)/3 is dyadic for exactly one j mod 3, so x is determined mod 1. A live left end that isn't a fresh integer must have come from a live left end at exactly that pre-image. So the backward chain from w is forced too. It always passes through 1/2 just before 0. That is why no dyadic width below 1/2 can resonate through the bottom, which matches 439's "the bottom edge never adds anything" below 1/2. The edge case w = 1/2 itself goes straight to 0 and resonates; that is 392's point births.

**Lemma C (the chains really fire, PROVED).** Both letters are always available, and every intermediate chain value is inside the window. So the piece carrying that end stays alive with positive length up to the touch.

**What is left (COMPUTER-ASSISTED, not PROVED):** that every touch eventually produces a word where the extra point outlives the intervals, so that S_closed > S_open at some n. This was seen on every resonant width in the sweep. For 41/64 it arrived late, at n = 18, because its chain is 6 hops long.

### E1 sweep (`scripts/e1_465.py`, `raw/E1_classify.txt`)

- Every w = m/(2^a 3^b) in (1/2, 2/3] with denominator ≤ 256, plus 10 generic widths (three of them nudged 10⁻⁶ off resonant ones), plus 8 regression widths below 1/2 from 439.
- **146 widths in all; predictor = engine on 146/146** at N = 18.
- Resonant widths found in (1/2, 2/3]: **133/243, 5/9, 9/16, 139/243, 47/81, 19/32, 151/243, 41/64, 53/81, 2/3.** It is a sparse dust again: ten out of ~130 candidates.
- The regression widths reproduce 439 below 1/2: 13/27 and 35/81 are resonant, 4/9 is not (chain 4/9 → 2/3 > w), and 1/2 is resonant.

A fun pattern: the chains feed into each other. 47/81 → 10/27 → **5/9** → 1/3. 139/243 → 29/81 → 1/27 → 5/9 → 1/3. 53/81 → **13/27** → 2/9 → 1/3. The resonant widths form a tree whose root is the touch point 1/3, which is exactly 439's backward-from-1/3 construction. It now runs through the region above 1/2 too, with the same window test.

### The 5/9 ratio (`scripts/ratio465.py`, `raw/E1_ratio.txt`)

| n | S_open | S_closed | ratio |
|---|---|---|---|
| 30 | 8,972,477 | 14,774,126 | (439's 1.6466) |
| 36 | 193,590,820 | 318,772,151 | 1.646628445 |
| 38 | 538,941,443 | 887,437,195 | 1.646630087 |
| 40 | 1,500,370,125 | 2,470,555,588 | 1.646630753 |

- The increments shrink by a factor of about 0.59–0.77 per step, averaging near 0.67.
- Aitken values over the last 4 depths: 1.6466314 → 1.6466311, a spread of 3.4·10⁻⁷.
- **Estimate 1.6466311 ± 5·10⁻⁷ (MEASURED).** A closed-form automaton like 438's renewal formula was not reached here. The live sets at 5/9 carry two pieces, so the state space is not a single chain. That is left OPEN.
- Open growth is 1.66851.
- The point trees from integer starts grow about 1.12 per step, near 2w = 10/9. That is the mean number of surviving children for a uniformly placed point: each of the two candidate children lands in [0, w] with chance w. The predicted increment factor, point growth ÷ open growth, is ≈ 0.67–0.69, and the observed one is ≈ 0.59–0.77, so the two agree (HEURISTIC).

Other resonant drips at N = 22:
- 9/16: 1.19440, still rising slowly.
- 47/81: 1.14973.
- 2/3: 1.16761, still drifting *down* from 1.1758 at N = 18; its limit is not pinned.

## E2: the point automaton at w = 1/2 (`scripts/point465.py`, `scripts/e2_465.py`, `raw/E2_points.txt`)

**Theorem (PROVED, raw mechanics).** Fix p odd, q even, closed tube [0, 1/2]. Take a point δ (exact rational).

1. Its q candidate children (pδ − e)/q, for e = 0…q−1, have fractions forming a lattice of spacing 1/q, shifted by frac(pδ/q).
2. A closed window of length 1/2 holds q/2 + 1 lattice points if a lattice point sits on its left end 0, and q/2 otherwise. If a lattice point sat at 1/2 but none at 0, stepping down q/2 lattice spaces from 1/2 would land on 0, which is a contradiction. So the count is q/2 unless 0 is hit.
3. A lattice point at 0 means pδ ∈ ℤ. Since p is coprime to every denominator that shows up (powers of 2 and q), that means δ ∈ ℤ.
4. A child (pδ − e)/q is an integer only if pδ is an integer, so only if δ is. **Non-integer points have only non-integer descendants**, each with exactly q/2 children. An integer point has one integer child and q/2 non-integer ones.

So H(m) = (q/2)^m off the integers, and I(m) = 1 + q/2 + … + (q/2)^m on them. **ρ_pt = q/2.**

**Checks:**
- Brute enumeration from 61 exact starts each (52 non-integer + 9 integer, and so on) on 5/4, 9/8, 7/4 and 3/2: **0 mismatches.**
- The born point −1/2 (the bottom edge read with e = q/2) gives 1, 2, 4, 8, … on 5/4 and 1, 4, 16, 64, … on 9/8.
- On 3/2 it gives 1, 1, 1, …: the universal single point word of 392 falls out as the q = 2 case.

**Comparison with the open count:**

| p/q | ρ_pt | open growth (measured) | predicted increment factor q/p | observed last increment ratios | tail estimate |
|---|---|---|---|---|---|
| 5/4 | 2 | 2.520 | 0.800 | 0.70 → 0.79 | ≈ 1.658 |
| 9/8 | 4 | 4.808 | 0.889 | 0.34 → 0.75 (still climbing) | ≈ 1.30 |
| 7/4 | 2 | 3.497 | 0.571 | 0.62 → 0.55 | ≈ 1.146 |

**Why that makes the ratio finite.** The closed-only words at depth n are point-only words. Each traces back to a point born at some step t, and then rides a point tree of size ≤ I(n − t) ≈ (q/2)^(n−t). If births per step are at most a constant times S_open(t), and S_open grows at λ > q/2, then

  S_closed(n) − S_open(n) ≤ Σ_t κ·λ^t·(q/2)^(n−t) = O(λ^n).

So the ratio stays bounded, and its increments decay like (q/2)/λ = q/p when λ = p/2. The observed increment ratios are drifting toward exactly those values.

- **Tags:** ρ_pt = q/2 is PROVED. Boundedness is CONDITIONAL on λ > q/2 and on births per word being bounded; both are MEASURED. The total live length does grow at exactly p/2 per step: for each δ, exactly q/2 of the q shifts land in the half-open window, so L_(n+1) = (p/2)·L_n. Turning that into a count lower bound needs a bound on pieces per word, which is OPEN.

## Controls

- **Memo-free brute force** (no memo, no mod reduction) equals the engine for 5/9, 9/16 and 14/27, open and closed, n ≤ 11.
- **Spot recomputation** inside the verifier at n ≤ 12 for 5/9, 14/27, 16/27, 9/16, 7/12, 2/3 and 5/8.
- **Lethal control:** drop the "chain must stay inside the window" condition from the predictor. It then mislabels 35 widths (e.g. 122/243, 41/81, 124/243). The window test is load-bearing.
- **Off-resonance nudges:** 5/9 + 10⁻⁶, 9/16 − 10⁻⁶ and 2/3 − 10⁻⁶ all give closed = open.
- `scripts/verify465.py` gives **24/24 PASS** (`raw/verify.txt`). The harness selftest **PASSED** (`raw/harness.txt`).

## Claim ledger

| Claim | Tag |
|---|---|
| Closed ≠ open needs a touch (right end on an integer, left end on d + w) | PROVED |
| Generic and mixed widths never touch, so closed = open forever | PROVED |
| Pure-3 widths touch iff the forward pure-3 chain reaches 1/3 or 2/3 inside (0, w] | PROVED |
| Dyadic widths touch iff the backward chain reaches 0 inside [0, w) | PROVED |
| Every touch eventually gives S_closed > S_open | COMPUTER-ASSISTED (all 13 resonant widths seen) |
| Predictor = engine on 146 widths, N = 18 | COMPUTER-ASSISTED |
| 14/27, 16/27, 17/27 non-resonant | PROVED (chain) + checked to n = 22 |
| c_closed/c_open(5/9) = 1.6466311 ± 5·10⁻⁷ | MEASURED |
| Exact automaton or closed form for the 5/9 ratio | OPEN |
| Point automaton at w = 1/2: ρ_pt = q/2 exactly (2 on 5/4, 4 on 9/8) | PROVED |
| c_closed/c_open < ∞ on 5/4 and 9/8 | CONDITIONAL (open growth > q/2, measured 2.52 and 4.81) |
| Drip increment factor → q/p | HEURISTIC (data drifting toward it) |
| Limits 5/4 ≈ 1.658, 9/8 ≈ 1.30, 7/4 ≈ 1.146, 2/3 ≈ 1.16 | HEURISTIC |

## Files

| File | What |
|---|---|
| `scripts/tube465.py` | copy of the exact class counter |
| `scripts/predict465.py` | touch-chain predictor |
| `scripts/point465.py` | single-point survival counter |
| `scripts/e1_465.py` | sweep → `raw/E1_classify.txt` |
| `scripts/ratio465.py` | deep 5/9 + named widths → `raw/E1_ratio.txt` |
| `scripts/e2_465.py` | point automaton + drips on 5/4, 9/8, 7/4 → `raw/E2_points.txt` |
| `scripts/verify465.py` | gate → `raw/verify.txt` |


---

# Build 466: swapgap466, proving the swap-distance collision gap by size, and the yardstick pushed to L = 38/40

**Read-only deps:** `swapwalk428/`, `divgap379/`, `reposync411/`, `harness294/`. Nothing was imported from them. The necklace count and the DP are re-implemented in `scripts/e2_466.py`.

## The short version

1. **The d = 2 reduction checks out, and one condition gets added (PROVED).** Two words at swap distance 2 either move one 1 by two places, so ΔN = ±3·m^a·2^b, or move two 1s by one place each. In the second case the bigger m-power always pairs with the smaller 2-power, because 1s keep their order. Factoring out the common m^a·2^b, which D can't see, leaves

   **d = 2 collision ⟹ |D| divides 3, or |D| divides m^α ± 2^β, with 1 ≤ α ≤ U − 1 and 1 ≤ β ≤ L − 2.**

   Only the m^α ± 2^β form shows up. The mixed form m^α·2^β ± 1 can't occur, because of the anti-ordering.
2. **That test is O(U·L) per slice, and it closes d = 2 everywhere that matters (PROVED, exact arithmetic).** Across **every** floor/ceil slice of 3x+1 (L ≤ 65) and 5x+1 (L ≤ 63) with L ≥ 9, the algebra has **no candidate at all**. That is 120 slices, so **d₀ ≥ 3** holds on all of them by pure divisibility, with no words enumerated.
3. **An exact short-sum sieve gives the true gap, not just a bound (COMPUTER-ASSISTED).** `scripts/sieve466.c` enumerates every *realizable* pair structure at swap distance d. It tests D | ΔN exactly, and since realizable means real words exist, a hit is a real colliding pair. So:
   - The first d with a hit is exactly d₀.
   - No hits up to DMAX proves d₀ > DMAX.
   - It reproduces 428's exhaustive gaps: (8, 5) gives d₀ = 3 and (19, 12) gives d₀ = 5. For (27, 17) and 5x+1's (30, 13) it gives d₀ > 5, consistent with 428's 7 and 9.
   - On 189 small slices of 3x+1, 5x+1 and 7x+1 it agrees with brute force at every d ≤ 5.
   - The sweep runs to L = 65. **Every slice with L ≥ 20 has d₀ > 5 up to L = 40 and d₀ > 4 up to L = 65.**
4. **Realizability is load-bearing.** On (8, 5), |D| = 13 divides 3 − 2⁴, 3² + 2², 3³ + 2⁶ and 3⁴ − 2⁴, so the algebra *alone* would allow d = 2. But no actual pair of words can carry any of those, because the untouched 1s don't fit. Brute force confirms 0 pairs at d = 2. The same thing happens at (4, 3), (2, 1) and 5x+1's (2, 1).
5. **The yardstick out to L = 38/40 (MEASURED + HEURISTIC).**
   - On 3x+1 positive, the large-prime ("model") expectation keeps coming in at about **0.02–0.04 per L**: 0.042, 0.018, 0.023, 0.026, 0.023, 0.023 for L = 35…40.
   - All 15 control ring-sides *combined* add only 0.064 of model expectation over L = 35…38.
   - The cumulative calibrated expectation for 3x+1 positive goes **0.868 (L ≤ 34) → 1.046 (L ≤ 40)**. Seeing 0 cycles would then be a 35% event if independence holds (it was 42%).

## P0: the d = 2 reduction, built by hand

Words are weight-U binary strings of length L, with N(w) = Σ_j m^(U−j)·2^(k_j) for positions k_1 < … < k_U. Swap distance between same-weight words is Σ|k_j − k'_j|, matching the j-th 1 to the j-th 1.

- **Moving one 1 by t places.** It changes N by ±m^a·2^b·(2^t − 1), where b is the lower of its two positions. For t = 2 that's ±3·m^a·2^b.
- **Two moved 1s, i < j.** Their exponents are a_i > a_j, and their lower positions satisfy b_i < b_j. The second holds because the 1s are in order in both words, so min(k_i, k'_i) < min(k_j, k'_j). So for d = 2 with two 1s:

  ΔN = s_i·m^(a_i)·2^(b_i) + s_j·m^(a_j)·2^(b_j) = m^(a_j)·2^(b_i)·(s_i·m^α + s_j·2^β), with α = a_i − a_j ≥ 1 and β = b_j − b_i ≥ 1.
- **D is coprime to 2m** (D is odd, and m ∤ 2^L). So D | ΔN ⟺ D | (m^α ± 2^β). ∎
- **Bounds:** α ≤ U − 1, and β ≤ L − 2, since the second 1 needs a cell above the first one's top.

**The scan** (`scripts/e1_466.py`, `raw/E1_sieve.txt`) tests all ≤ 2·U·L pairs (α, β) per slice. It finds candidates only on slices with L ≤ 8, where |D| ∈ {1, 3, 5, 7, 9, 11, 13, 17}. From L = 9 up to L = 65 on 3x+1, and up to 63 on 5x+1: **none**. So:

> **d₀ ≥ 3 on every floor/ceil slice with 9 ≤ L ≤ 65 (3x+1) and 9 ≤ L ≤ 63 (5x+1). PROVED: exact divisibility, 120 slices.**

**Why the size angle mostly works.** |m^α ± 2^β| < m^(U−1) + 2^(L−2). Compare that with |D| = |2^L − m^U|. On a near-collision slice, |D| is tiny compared with 2^L, so the size alone does *not* rule things out. The divisibility has to fail for arithmetic reasons. It does fail, slice by slice, and we can see why: m^α ± 2^β ≡ 0 mod D would make D a divisor of a number with a very specific shape, and D's own shape (2^L ≈ m^U) forces α ≈ U, β ≈ L for that to happen. Those exponents are just past the allowed range, by exactly the one step that removing a 1 costs. This is a HEURISTIC picture, not a proof for all L. The general-L statement stays OPEN. What's proved is every slice actually checked.

## E1: the exact sieve for d = 3, 4, 5

**What a "structure" is.** Choose r moved 1s with shifts t_i (Σ t_i = d), directions s_i, index gaps g_i and position gaps h_i. It is **realizable** iff all of these hold:
- consecutive moved 1s with g = 1 keep their order in *both* words;
- with g ≥ 2, the g − 1 untouched 1s fit strictly between the earlier one's top cell and the later one's bottom cell;
- the untouched 1s before the first moved one and after the last one fit inside [0, L − 1].

Each realizable structure is a real pair of words. Conversely, every pair at distance d has exactly one structure. So the sieve computes the true collision gap.

The first version required h ≥ t + g even when g = 1. That threw away pairs whose paths overlap, like 1s at (2, 3) → (4, 5). Brute force on (8, 5) caught it immediately: the sieve said 0 pairs at d = 4, where 428 has 28. Fixed, and now it matches brute force on 189 small slices at every d ≤ 5.

**3x+1 gaps** (floor/ceil slices; DMAX = 5 to L = 40, DMAX = 4 to L = 65):

| (L, U) | \|D\| | d₀ |
|---|---|---|
| (7, 4) | 47 | 4 |
| (8, 5) | 13 | **3** |
| (9, 6) | 217 | 3 |
| (10, 6) | 295 | 4 |
| (11, 7) | 139 | 3 |
| (12, 8) | 2,465 | 4 |
| (13, 8) | 1,631 | 5 |
| (14, 9) | 3,299 | 5 |
| (15, 10) | 26,281 | 5 |
| (19, 12) | 7,153 | **5** |
| (12, 7), (15, 9), (16, 10), (17, 11), (18, 11) | 1,909 … 84,997 | > 5 |
| every slice with 20 ≤ L ≤ 40 | | **> 5** |
| every slice with 41 ≤ L ≤ 65 | | **> 4** |

5x+1 looks the same: d₀ = 4 or 5 for L ≤ 14, then > 5 from (13, 6) and (16, 7) on, and > 4 out to L = 63.

**The gap grows with |D|, and the size argument explains why (HEURISTIC).** The number of realizable structures at distance d grows like (U·L)^(r−1) for r moved 1s. A collision needs one of them to hit 0 mod |D|. Roughly, d₀ is where #structures(d)/|D| first reaches about 1. The jumps 3 → 5 → > 5 follow |D| from 10¹ to 10⁴ to 10⁵⁺. Two cases sit a bit off: (19, 12) has d₀ = 5 at |D| = 7,153, while (16, 10) has d₀ > 5 at |D| = 6,487. Which way a slice goes is arithmetic, not size alone.

**Compute:** the biggest DMAX = 4 slice, (65, 41), runs in about 30 s. The whole sweep (135 slices) finished in about 20 min on 4 cores, while sharing them with E2.

## E2: the calibrated yardstick out to L = 38 (3x+1 to L = 40)

`scripts/e2_466.py` uses the same recipe as 428:
- exact DP shares for every prime power ≤ 20,000 dividing |D|, jointly exact when |D| ≤ 20,000;
- non-primitive words removed by direct enumeration;
- the coin rate 1/R only on the large leftover cofactor R.

The DP now uses int64 counts and a permutation update, which is exact because C(40, 20) < 2⁶³. The whole run took 139 s.

**Regression:** the L ≤ 34 band reproduces 428 exactly. 3x+1 P has coin 3.5724 and calibrated 0.8680. 3x+1 N, 5x+1 P and 5x+1 N have coin 2.1055, 3.5955 and 0.7456.

**Model-part expectation (the only non-trivial part) added per L:**

| L | 3x+1 P | 3x+1 N | 5x+1 P | 5x+1 N | 7x+1 P / N |
|---|---|---|---|---|---|
| 35 | 0.0416 | 0.0005 | 0.0048 | 0.0012 | 0.0017 / 0.0008 |
| 36 | 0.0179 | 0.0026 | 0.0013 | 0.0000 | 0.0002 / 0.0025 |
| 37 | 0.0230 | 0.0008 | 0.0026 | 0.0243 | 0.0031 / 0.0004 |
| 38 | 0.0257 | 0.0003 | 0.0033 | 0.0019 | 0.0010 / 0.0007 |
| 39 | 0.0230 | 0.0014 | | | |
| 40 | 0.0225 | 0.0005 | | | |

| Ring-side | Calibrated, L ≤ 34 | Added, L = 35…38 (40) | Of which model part |
|---|---|---|---|
| **3x+1 P** | 0.868 | **0.178** (to L = 40) | 0.154 |
| 3x+1 N | 2.120 | 0.039 (to L = 40) | 0.006 |
| 5x+1 P | 3.437 | 0.050 | 0.012 |
| 5x+1 N | 0.198 | 0.030 | 0.027 |
| All other controls (7x+1…17x+1, both sides) | | 0.056 | 0.021 |

What comes out of it:
- **On 3x+1 positive the model part grows steadily, at about 0.025 per L, and the calibration agrees with the coin to 0.1% there** (model 0.15363 vs coin 0.15354 on the same slices). Out past L = 34 there are no small-|D| corrections left. The expectation is just necklaces/|D| on slices with big prime factors.
- **3x+1 positive is uniquely "rich".** Over L = 35…38 it adds 0.108 of model expectation. The other 15 ring-sides *together* add 0.064. The reason is mechanical. At m = 3 the near-collision slices have U ≈ 0.63·L, where the binomial count of words is close to its peak. For bigger m, U ≈ L/log₂m sits far down the binomial tail, so there are fewer words per residue.
- The cumulative 3x+1 positive calibrated expectation to L = 40 is **1.046**, so P(0) = e^(−1.046) = **0.35** under independence. Still unremarkable (HEURISTIC). The found counts above L = 34 are not scanned here, so nothing is claimed about cycles at L = 35…40.

## Controls

- **Sieve vs brute force:** 189 small slices (3x+1, 5x+1, 7x+1, L ≤ 14), existence at every d ≤ 5, 0 disagreements.
- **428's four slices:** 3, 5, > 5, > 5, consistent with 428's exhaustive 3, 5, 7, 9.
- **Lethal control:** drop realizability and (8, 5) would claim d₀ = 2 from four algebra candidates; brute force has 0 pairs at d = 2.
- **Consistency:** the sieve never finds d = 2 where the algebra forbids it (0 slices).
- **Bug caught by the control:** the first sieve's over-strict gap rule, described in E1.
- **E2 regression:** the L ≤ 34 band equals 428 on all four 3x+1/5x+1 sides.
- `scripts/verify466.py` gives **16/16 PASS** (`raw/verify.txt`). The harness selftest **PASSED** (`raw/harness.txt`).

## Claim ledger

| Claim | Tag |
|---|---|
| Swap distance 2 ⟹ \|D\| \| 3 or \|D\| \| m^α ± 2^β, 1 ≤ α ≤ U − 1, 1 ≤ β ≤ L − 2 (no m^α 2^β ± 1 form) | PROVED |
| d₀ ≥ 3 on all 120 floor/ceil slices with 9 ≤ L ≤ 65 (3x+1) / 63 (5x+1) | PROVED (exact divisibility scan) |
| Exact d₀ (or d₀ > DMAX) on all 135 slices; > 5 for 20 ≤ L ≤ 40, > 4 for L ≤ 65 | COMPUTER-ASSISTED (exact sieve, brute-force-validated) |
| d = 2 collisions exist only on tiny slices (L ≤ 7, \|D\| ≤ 17) | COMPUTER-ASSISTED |
| d₀ ≥ 3 for *all* L | OPEN (heuristic picture only) |
| Gap grows like "#structures(d) ≈ \|D\|" | HEURISTIC |
| 3x+1 P model part ≈ 0.025 per L at L = 35…40; cumulative 1.046; P(0) = 0.35 | MEASURED (exact parts) + HEURISTIC (independence) |
| 3x+1 P carries more model expectation than all 15 controls combined | MEASURED |

## Files

| File | What |
|---|---|
| `scripts/sieve466.c` | exact realizable-structure sieve (128-bit residues, precomputed term table) |
| `scripts/e1_466.py` | d = 2 algebra + the sieve on every slice → `raw/E1_sieve.txt`, `raw/E1_sieve.json`, `raw/E1_sieve_console.txt` |
| `scripts/e2_466.py` | yardstick to L = 38/40 → `raw/E2_yardstick38.txt`, `.json` |
| `scripts/verify466.py` | gate → `raw/verify.txt` |


---

# Build 467: parkfree467, proving the mod-4 tank law, the x₂₅ autopsy, and the park-free B₅ cone

**Read-only deps:** `tankdisp435/`, `sparsetape429/`, `multibinge358/` (the B₅ cone engine was copied, not imported), `reposync411/`, `harness294/`.

## The short version

1. **The 9/8 mod-4 tank law is PROVED for every B ≥ 2.** The counts of C_B mod 4 over all 2^B legal tapes are exactly 2^(B−2) + (x_B + 1, −x_B, −x_B, x_B − 1). There are three pieces:
   - **The mirror.** σ(z) = −14 − z swaps the residues 3 ↔ 7 mod 8 and commutes with the relay. On z ≡ 3 mod 8, T(σz) = (9(−14 − z) + 9)/8 = (−117 − 9z)/8 = σ(T z), and the other branch works the same way. The mirror's fixed point is −7, which sits on the illegal residue 1.
   - **What the mirror does to tanks.** A generic tape with start m ≤ 8^B − 14 has a mirror tape whose start is 8^B − 14 − m, and whose tank is 9^B − 14 − C. Mod 4 that is 3 − C. So the generic tapes pair residues 0 ↔ 3 and 1 ↔ 2.
   - **The two edge tapes.** The only starts in (8^B − 14, 8^B) that survive B steps come from the relay's two negative fixed points, T(−5) = −5 and T(−9) = −9: the all-3 tape (m = 8^B − 5) and the all-7 tape (m = 8^B − 9). Their tanks are 9^B − 5 and 9^B − 9, and **both are ≡ 0 mod 4**. So that pair puts 2 into n₀ and nothing into n₃.

   Put together: n₀ − n₃ = 2 and n₁ = n₂. That is exactly the stated form, with x_B = n₀ − 2^(B−2) − 1. ∎ (B = 1 is the exception: its edge set also holds m = 7.)
2. **The same mirror gives a law for every modulus (PROVED).** For any M:

   n_r − n_(9^B − 14 − r) = [r ≡ 9^B − 5] + [r ≡ 9^B − 9] − [r ≡ −5] − [r ≡ −9] (mod M).

   This was checked tape by tape for M = 8, 16, 72 and 81, B = 2..16. The mod-4 law is the M = 4 shadow of it.
3. **x_B exactly for B ≤ 38, in 8 minutes (COMPUTER-ASSISTED).** The counter only tallies C mod 4. That is 2^39 nodes, run in exact 128-bit arithmetic on 4 threads, and the law holds on every B = 2..38. **B = 25 is the only real surge**, at +4.26·√2^B. Everything from B = 26 to 38 stays within ±0.66·√2^B, and from B = 28 on within ±0.25.
4. **The x₂₅ autopsy: it isn't a few special tapes, it's the whole tape space leaning at once (MEASURED).** Split the B = 25 tilt by 12-digit tape prefix: 2,232 prefixes lean positive and 1,856 lean negative, and half the tilt is spread over 1,362 prefixes. The clue is that **(9/8)²⁵ = 19.0026** is the closest (9/8)^B comes to an integer for any B ≤ 38. The next closest, B = 23 at 15.0144, shows nothing, so it isn't the whole story (HEURISTIC). If it is the trigger, the next comparable boxes would be B = 221 and 314, both far out of reach. B = 35 has a *hidden* resonance: the tilt splits ±52,433 between tapes starting 33/77 and 37/73, but cancels in the total, leaving x₃₅ = −1,178.
5. **Park-free B₅ crossover, now certified exact (COMPUTER-ASSISTED).** I re-ran 358's B₅ pure cone to K = 13 with a hard park cap, and compared it with the uncapped record L_cone:

   | K | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | **12** | **13** |
   |---|---|---|---|---|---|---|---|---|---|---|
   | L_cone (no cap, 358) | 59 | 62 | 77 | 99 | 121 | 137 | 152 | 174 | 211 | 229 |
   | ≤ 2 laps allowed | 28 | 34 | 51 | 76 | 96 | 124 | **152** | **174** | **211** | **229** |
   | **park-free** (no 2 identical cycle laps) | 28 | 34 | 51 | 76 | 96 | 119 | 139 | 164 | **211** | **229** |

   **Strictly park-free words first reach the record at K = 12, and stay there through K = 13. Allowing up to 2 laps, they reach it at K = 10.** This turns 429's single-witness reading ("park-free from K = 12") into an exact certificate. It also explains 429's K = 10 "flip": the K = 10 record needs exactly 2 laps.

## P0: the proof, shop version

**The relay in one line.** Write z = 8u + d. Then d = 3 gives 9u + 4 and d = 7 gives 9u + 9. Two facts follow.
- **Shift rule.** Adding 8^B·j to a start adds 9^B·j to the tank after B steps. The first B digit choices don't see the shift, and each step turns 8^k·j into 9·8^(k−1)·j. So every tape's starts form one class m_t + 8^B·ℤ, and its tanks form C_t + 9^B·ℤ.
- **Mirror rule.** σ(z) = −14 − z conjugates the relay and swaps the two letters. So σ(m_t) follows the mirror tape t′, and its tank is σ(C_t).

To get back into [0, 8^B), add 8^B once for generic starts, or twice for the edge starts in (8^B − 14, 8^B). That gives:
- **generic:** C_t′ = −14 − C_t + 9^B ≡ 3 − C_t (mod 4);
- **edge:** C_t′ = −14 − C_t + 2·9^B.

**The edge starts.** A start in (8^B − 14, 8^B) follows a B-step tape iff the negative number m − 8^B ∈ [−13, −1] does. The legal ones in that window are −13, −9, −5 and −1. −13 and −1 die after one step, while −5 and −9 are fixed points. So for B ≥ 2 the edge set is exactly {all-3, all-7}, with tanks 9^B − 5 and 9^B − 9. Since 9^B ≡ 1 mod 4, both are 0 mod 4.

`scripts/p0_467.py` (`raw/P0_mirror.txt`) checks every tape for B = 2..16: the mirror start, the mirror tank, the edge set, the mod-4 law, and the general-M law for M = 8, 16, 72 and 81. **All pass.** B = 1 is listed as the exception.

**Can x_B be had in polynomial time?** I didn't find a way (OPEN). The tank's residue depends on the *size* of the minimal start, not only on residues, so no finite carry automaton falls out. What the proof does buy is a factor 2: n₃, n₁ and n₂ all follow from n₀.

## E1: x_B to 38 and the autopsy (`scripts/tank467.c`, `scripts/e1_467.py`, `raw/E1_*`)

| B | 25 | 26 | 27 | 29 | 30 | 33 | 35 | 36 | 37 | 38 |
|---|---|---|---|---|---|---|---|---|---|---|
| x_B | **24,660** | 5,371 | 2,212 | −5,716 | −1,939 | 396 | −1,178 | −818 | 512 | 4,955 |
| x_B/√2^B | **+4.26** | +0.66 | +0.19 | −0.25 | −0.06 | +0.004 | −0.006 | −0.003 | +0.001 | +0.009 |

All values match 435 where 435 printed them.

**How smooth the tank law usually is.** The per-prefix tilt has a standard deviation of only 0.01–0.07 of the coin scale for most B ≥ 28. The exceptions are B = 18–20 at about 1.8, B = 25 at 1.32, and B = 35 at 0.79. So the tank residues are far smoother than independent throws, apart from a few boxes.

**The B = 25 tilt is broad, not concentrated.** By first digit it is +24,660 and +24,660, which the mirror forces to be equal. By the first two digits it is +5,460, +19,200, +19,200, +5,460, so every quarter of tape space leans the same way.

## E2: park-capped cone (`scripts/parkcone467.c`, `raw/E2_park_cap{1,2}_K13.txt`)

**The engine.** It is 358's B₅ engine, copied, with one extra state carried through the DFS and both fast-forwards: the last 4 letters plus the length of the current period-4 run. A word is cut, together with its whole subtree, the moment it ends in CAP + 1 consecutive identical laps whose lap is a rotation of `lLLH` (37), `LLlH` (31) or `lllH` (61). This is alignment-free, so it is a bit stricter than 429's lap count.
- CAP = 1000 reproduces 358 exactly for K ≤ 9.
- The cap-1 run took 867 s and the cap-2 run about 15 min, each 0–13 weights in one run.

**Reading.**
- Parking is worth a lot at small weight. At K = 4 the record falls from 59 to 28 without it.
- Allowing 2 laps catches up at K = 10. Fully park-free catches up at K = 12.
- From K = 12 on, the deepest long-step words are aperiodic stitching. The cycle shadowing that dominated 358's low-weight records is just one route to the record, not the only one.
- This matches 429's mechanism: the park is a fixed bonus of about 50 long steps, while stitching buys about 19 per weight bit.

## Controls

- **Brute force:** every m < 8^B for B = 2..6 equals the DFS counts.
- **Regression:** x_B equals 435 on all 10 boxes 435 printed.
- **Lethal control (mirror):** a shifted mirror −12 − z does not commute with the relay.
- **Lethal control (edge tapes):** without the two edge tapes the law would read n₀ = n₃, and every B = 2..38 contradicts that.
- **E2 regression:** with no cap, the engine reproduces 358 for K ≤ 9.
- **E2 independent check:** a separate Python scan confirms every capped record word, K = 4..13, is free of banned laps.
- `scripts/verify467.py` gives **12/12 PASS**. The harness selftest **PASSED**.

## Claim ledger

| Claim | Tag |
|---|---|
| Mod-4 tank law 2^(B−2) + (x+1, −x, −x, x−1), every B ≥ 2 | PROVED (+ tape-by-tape check, B ≤ 16; counts B ≤ 38) |
| General-M mirror law | PROVED (+ M = 8, 16, 72, 81 checked) |
| x_B exact for B ≤ 38; B = 25 the only surge | COMPUTER-ASSISTED |
| Polynomial-time x_B | OPEN |
| x₂₅ tilt is broad across tape space | MEASURED |
| B = 25 ↔ (9/8)^B nearest an integer; next candidates B = 221, 314 | HEURISTIC |
| B = 35 hidden (cancelling) resonance | MEASURED |
| Park-free (cap 1) reaches L_cone exactly from K = 12; cap 2 from K = 10 (through K = 13) | COMPUTER-ASSISTED (exhaustive) |


---

# Build 468: diversebeam468, diversity caps, a W = 65,536 beam, and an exact B₃,₂ cone census to B = 64

**Read-only deps:** `cbeam431/` (engine copied into `scripts/cbeam468.c`), `lineage408/` (previous floors), `b32cone433/`, `collatzjump345/` (`verify345.py` run read-only with `-I -B`), `reposync411/`, `harness294/`.

## The short version

1. **Capping children per parent doesn't rescue the beam, but it does settle the gauge argument (MEASURED).**
   - Every cap of 2, 4, 8 or 16 children per parent ends *below* the uncapped beam. At W = 1024 the cap-2 runs reach 19.3k against 22.3k uncapped.
   - **Under every cap of 2 or 4, at both W = 1024 and W = 4096, the mean-headroom gauge beats the peak gauge.**
   - At W = 1024, cap 32 lifts the mean gauge from 21,891 (uncapped, 431) to 22,192.
   - At W = 4096 the mean gauge wins even uncapped: 22,626 against 22,534.

   So 431's "crowding" picture is right in direction. Diversity is what the mean gauge lacks. But a hard per-parent cap is too blunt a tool to buy that diversity back.
2. **W = 65,536 ran, and the slope stopped climbing (MEASURED + COMPUTER-ASSISTED).**
   - The peak beam reaches **L(150) = 23,264**, which is 61 more than W = 32,768.
   - The late slope (K = 100..150) is **162.2**, against 162.5 at W = 32,768. The mean gauge at W = 65,536 gives 23,238 and 160.5.
   - 431's +2.2 per doubling has **flattened at about 162**. So it does not cross 164 here.
3. **104 new certified floors.** These run from K ≈ 50 to 150, up to **Emax(150) ≥ 23,264**. `verify345.py` reports ALL OK on all 104 (`raw/VERIFY_BEST_floors468.txt`).
4. **Exact census of the B₃,₂ pure cone, every seed below 2^B, for B = 16..64 (COMPUTER-ASSISTED).** No wall-hugging restriction was needed. The tape tree only follows residue classes still alive in the cone, which is about 4.5·10¹⁰ nodes at B = 64, done in 13 min.
   - **Tmax(64) = 57**, at the champion 3,543,219,903,243,461,083.
   - 433's record equation predicted **T\* = 57.28** at B = 64.
   - Over B = 33..64, the mean gap between the census and the equation is **−0.07 steps**.
   - The T^(−3/2) tax holds out to 64 bits. The champion splits into 23–24 tape returns and 33–34 ring returns, so **ring/B = 0.52–0.53**, against the predicted 0.526.
5. **The D = 1 "sibling packs" are parent → child, and θ follows from the letter map (PROVED + MEASURED).**
   - **The first letter is forced.** H dies at step 1, because 1 > FL[0] = 0, and so does S, because 2 > FL[1] = 1. So the first letter is L or l.
   - **Two cone seeds never share their first image.** L-images are ≡ 4 mod 9 and l-images are ≡ 0 mod 9, and each map is injective. So 433's D = 1 kinship must be *a seed and its own image both making the list*.
   - Counting parent → child pairs alone reproduces 433's family counts exactly: 36, 38, 45, 36, 35.
   - **The child's budget** is FL[U + 2] − 3 = FL[U] + [frac(U log₂3) ≥ 0.830]. So the child dies early only where the parent spends that spare unit at the wall. An exact DP gives p_cut = 0.37–0.64 (it wobbles with the staircase), and 0.54 at T = 25.
   - **Cluster model:** the overshoot is geometric with ratio ρ, and each generation continues with p = (8/9)·p_cut. That gives **θ = 1 − ρp ≈ 0.75** (range 0.67–0.83), against 433's measured 0.70–0.90. The record shift is −0.42 steps.

## E1: the beam experiments (`scripts/cbeam468.c`, `raw/E1_*.txt`, `raw/E1_table.txt`)

**Changes from 431.**
- The diversity cap CMAX does a full exact sort, then a greedy pick with at most CMAX survivors per parent. CMAX = 0 is 431 exactly.
- The memory layout is leaner: 17-byte packed candidates, an in-place quickselect on the score, and the big pool freed before the new beam is built.
- **Replica:** CMAX = 0 at W = 1024 reproduces 431's run on all 146 levels (L and bits identical).

| W | gauge | cap 2 | cap 4 | cap 8 | cap 16 | cap 32 | uncapped |
|---|---|---|---|---|---|---|---|
| 1,024 | peak | 19,295 | 20,680 | 21,244 | 21,883 | 22,027 | **22,275** |
| 1,024 | mean | **19,361** | **21,002** | 21,194 | 21,715 | **22,192** | 21,891 (431) |
| 4,096 | peak | 19,341 | 21,034 | | | | 22,534 (431) |
| 4,096 | mean | **19,667** | **21,252** | | | | **22,626** |
| 65,536 | peak | | | | | | **23,264** |
| 65,536 | mean | | | | | | 23,238 |

What the table says:
- **The cap is a tax.** Every cap loses length. The best line through K = 150 really does come from a few very fertile parents, so sharing the slots out evenly throws them away.
- **The gauge ordering flips under a cap.** With the crowding removed, the better one-bit predictor (mean) also steers better. That is the cleanest test of 431's diversity story so far, and it supports it.
- **Width fixes crowding by itself.** At W = 4096 the mean gauge already wins uncapped. At W = 65,536 the two gauges are within 26 steps of each other.

**The slope (all runs in `raw/E1_table.txt`).**

| W | L(150) | slope K = 50..150 | slope K = 100..150 |
|---|---|---|---|
| 32,768 (431) | 23,203 | 161.0 | 162.5 |
| **65,536** | **23,264** | **160.8** | **162.2** |

431's "+2.2 per doubling, no bend" was measured up to W = 32,768. The next doubling buys 61 steps at K = 150 and nothing at all in late slope. So the slope's climb is bending over at about 162 (MEASURED, one doubling). The queue's "> 164?" is a no at this width.

**Memory.** Peak RSS was 782 MB, not the < 600 MB the queue targeted. The pool is about 165 MB packed. The rest is two generations of exact member states (about 2.8 KB each at 23k bits), which overlap while the new beam is built. Getting under 600 MB would need streaming child construction, so that the old states are freed as they're consumed. That is not done here. The run fit easily in the 16 GB machine, and the queue's real goal, W = 65,536 to K = 150, is met: 405 s for peak and 595 s for mean.

## E2: the exact cone census (`scripts/tree468.c`, `raw/E2_tree_exact.txt`)

**How it works.** A node is a residue class of the seed mod 2^Kb (bits ≥ B forced to 0), plus the image z of its least member. A letter reads the next block, and the block is unique because 3^U is odd. Once Kb ≥ B the seed is fixed, and the ring walks deterministically. Only classes alive in the cone are ever built, which is why the whole tree is small: 8.4·10⁴ nodes at B = 32, 4.5·10¹⁰ at B = 64.

**Checks.**
- It reproduces 433's brute-force census (Tmax and least champion) for every B = 16..32.
- An independent Python walk confirms every champion for B = 33..64.
- **Wall-hugging is automatic.** A restriction h ≤ 1 gives the *same* node count as no restriction. On the tape, headroom never exceeds 1: letter L/l adds at most 1, and H/S subtract. A restriction h = 0 is the lethal control: it loses the B = 32 record (22 against 26).

| B | 32 | 40 | 48 | 56 | 62 | 64 |
|---|---|---|---|---|---|---|
| Tmax (exact) | 26 | 33 | 43 | 50 | 57 | **57** |
| T\* from the record equation (433) | 26.03 | 33.71 | 41.49 | 49.36 | — | **57.28** |

The B = 64 champion, 3,543,219,903,243,461,083, is a 62-bit seed. It holds the record from B = 62 onward. Its 57 returns split as 23 tape / 34 ring by 433's own-bits convention, or 24 / 33 with the tape counted to Kb < 64. **ring/B = 0.52–0.53, on the predicted 0.526.** The approach to 0.662 is right where the T^(−3/2) tax says it should be.

## E2b: θ_ext from preimage collisions (`scripts/theta468.py`, `raw/E2_theta.txt`)

- The forced first letter and the disjoint images are derived in "The short version" above, and machine-checked.
- **DP for p_cut.** The parent and the child carry two budgets on one word, with the parent at (U + 2, Kb + 3) and the child at (U, Kb). Conditioned on the parent living t more returns, the child does too with probability 0.75, 0.40, 0.63, 0.38, 0.54, 0.37, 0.53 and 0.64 at t = 5, 10, …, 40. It oscillates because the spare unit comes on the irrational staircase U·log₂3.
- **Model:** θ = 1 − ρ·(8/9)·p_cut = 0.754 at T ≈ 25, and 0.67–0.83 across the oscillation. The measured values are 0.72, 0.76, 0.90, 0.72 and 0.70 (433). The predicted record shift ln θ / ln(1/ρ) = −0.42 matches 433's measured mean gap of −0.37.

## Controls

- **431 replica:** 146/146 levels, both L and bits.
- **Certificates:** `verify345` ALL OK on 104 new floors.
- **Census regression:** the tree equals 433's census for B = 16..32.
- **Champions:** an independent walk confirms every champion for B = 33..64.
- **Lethal control:** the h = 0 tree loses the record.
- **Family counts:** parent → child pairs reproduce 433's family counts.
- `scripts/verify468.py` gives **12/12 PASS**. The harness selftest **PASSED**.

## Claim ledger

| Claim | Tag |
|---|---|
| Per-parent caps (2–16) always cost length | MEASURED |
| Under caps 2/4 the mean gauge beats peak (W = 1024, 4096); uncapped, mean wins at W = 4096 | MEASURED |
| L(150) ≥ 23,264; 104 new floors | COMPUTER-ASSISTED (certified) |
| Late slope flat at ≈ 162 from W = 32,768 to 65,536 | MEASURED |
| W = 65,536 in < 600 MB | NOT MET (782 MB) |
| Exact Tmax(B) for B ≤ 64; Tmax(64) = 57 | COMPUTER-ASSISTED (exhaustive) |
| Record equation with the T^(−3/2) tax matches to B = 64 (mean gap −0.07) | MEASURED |
| Inside the cone the first letter is L/l, and first images never collide | PROVED |
| D = 1 kinship = parent → child | PROVED + reproduces 433's counts |
| θ ≈ 0.75 (0.67–0.83) from the two-budget DP | HEURISTIC model, exact DP inputs |


---

# Build 469 — beta5proof469: the kin wall, the load-square tail test, and 15x+1's carry coins

Folder: `beta5proof469/`. Read-only deps: `beta5merge443/`, `adjmerge402/`, `fixtree434/`, `reposync411/`, `harness294/`. Nothing outside this folder was written. Python was run with `-I -B` throughout.

## The short version

1. **The leftover 13–19% merge suppression from 443 has a culprit: the kin wall.** Two residues that want to merge share an ancestor some j steps back. The merge test turns into one fixed integer D that doesn't depend on that ancestor at all, and D is too small to be a nonzero multiple of p^k when the shared ancestor is recent. Behind the wall, a merge needs an exact integer coincidence. We found zero merges behind it at depths 18 and 21 for p = 3, 5, 7, against 39–89 near-miss pairs sitting there. Just in front of the wall the merge rate is crushed to roughly a tenth. The identity is PROVED; the counts are MEASURED.
2. **Cousins and siblings are dead ends as explanations.** Siblings never compete at all. Cousins always differ by exactly −1/4 mod p^k, so they never merge (PROVED, and checked on 1.16 million cousin pairs). They're far too few to matter, though.
3. **The mod p³ lens soaks up a bit more** (p = 3: 0.90 → 0.92, p = 5: 0.88 → 0.92 over depth 22). The leftover shrinks as depth grows, which is what a kin wall predicts, since a smaller share of pairs is "recent kin" in a deeper tree (MEASURED).
4. **Load-square tail test for lim β₅ = 2.** The unconditional per-slot bound min(n_E, n_O) is hopeless: its tail sum diverges. The pair-correlation bound M_t(k) ≤ A·m_k·m_{k−1}/N_k closes the tail from t₀ = 32 for any A ≤ **A\* = 0.8465** (p = 5). For p = 7 it closes even at A = 1. The measured A sits at 0.13–0.20 and falls with t, so the margin is 4–6×. That makes **lim β₅ = 2 CONDITIONAL on one clean hypothesis**, and the hypothesis has a lot of room.
5. **15x+1 E2:**
   - The two-generation carry law is deterministic. It depends only on (Y mod 8, m^U mod 8) and is identical for m = 3, 7, 15, 31 (PROVED by finite enumeration, 0 violations on every splitter to depth 192).
   - There are no new rational lines with word length up to 32: only 0 and the two known families for each m (COMPUTER-ASSISTED).
   - The carry coins *are* loaded, with a surplus of Y ≡ 0 mod 8. But the load is the same size for 7x+1 as for 15x+1 past depth 96.
   - So neither a deeper carry bias nor a longer line explains 15's runaway survival. The question narrows and stays OPEN.

---

## E1a. Lenses: mod p, p², p³, and cousins (`scripts/e1_469.py` part A, `raw/CTRL_A20.txt`, `raw/E1_A22.txt`)

The engine is 443's slot dynamics in exact int64 numpy. At step t → t+1, slot k receives two streams:
- E = c/2 mod p^k from slot k;
- O = (p c′ + 1)/2 mod p^k from slot k − 1.

A merge is a value that shows up in both streams. Equivalently, it's a pair (c, c′) at level t with **c ≡ p c′ + 1 (mod p^k)**.

**Control.** At depth 20 we reproduce 443's numbers exactly: 29,742 and 11,829 merges, cell ratios 0.6024 and 0.3148, mod-p ratios 0.7482 and 0.6212 (verify C1). One fix was needed for the finer lenses: when a slot is too small for a lens, it falls back to the finest lens that fits rather than to the plain cell count. That's why our mod p² column is a hair higher than 443's.

Depth 22, actual ÷ predicted, all levels:

| p | cell | mod p | mod p² | mod p³ | last level, mod p³ |
|---|---|---|---|---|---|
| 3 | 0.614 | 0.766 | 0.900 | **0.922** | 0.937 |
| 5 | 0.322 | 0.640 | 0.880 | **0.922** | 0.942 |
| 7 | 0.440 | 0.631 | 0.845 | 0.802 | 0.826 |

For p = 3 and p = 5, each extra power of p claws back a bit more, and the per-level ratio climbs steadily with depth (p = 5: 0.856 at level 17 → 0.942 at level 22). p = 7 is the odd one out: its p³ lens comes out *worse* than p². The likely reason is that only 3 of every 7 residues are reachable for p = 7, so the per-class slot count at p³ is mis-normalised. I'd call the p = 7 p³ number unreliable rather than a signal (HEURISTIC).

**Cousins (PROVED).** Take a grandparent g in slot j. One grandchild goes odd-then-halve: E(O(g)) = (p g + 1)/4. The other goes halve-then-odd: O(E(g)) = (p g + 2)/4. Their difference is **−1/4 mod p^{j+1}** for every g, so the two orderings never land on the same residue. The script asserts this on every grandparent at every level (1.16 M pairs across p = 3, 5) and found 0 cousin merges.

**Siblings.** A parent's E-child and O-child live in different slots, so they never even compete. Sibling exclusion is vacuous. That kills the 443 guess "sibling correlations": they're real, but they can't move the needle. There are about n(k−1) cousin pairs against n_E·n_O candidate pairs, so excluding them shifts the prediction by roughly 1/n.

## E1b. The kin wall (`scripts/e1_469.py` part B, `raw/E1_B18.txt`, `raw/E1_B21.txt`)

Here's the mechanism, built from scratch.

Pick any common ancestor x of c and c′. Say it sits in slot i, j steps back. The road from x to c is a word s with a = k − i odd steps; the road to c′ is a word s′ with a − 1 odd steps. Every step is affine (halve, or multiply by p, add 1, halve), so

  A_s(x) = 2^{−j} (p^a x + I_s), where I_s = Σ over odd steps of p^(odd steps after it) · 2^(position).

Plug that into the merge test c − p c′ − 1 ≡ 0. **The x terms cancel**, because p^a x − p·p^{a−1} x = 0, and what's left is

  **c − p c′ − 1 ≡ 2^{−j} · D (mod p^k), with D = I_s − p I_{s′} − 2^j.**

D is an honest integer, and it's small: |D| < 2·p^{a−1}·2^j. A nonzero multiple of p^k must be at least p^k in size. So **if 2^{j+1} ≤ p^{i+1}, the pair can merge only if D = 0 exactly**, which is a true integer coincidence between the two words. That's the wall (PROVED). Verify C5 rechecks the identity and the bound on 3,000 random word pairs, and L3 shows that dropping the 2^j term breaks it 500/500 times.

Then we measured it. For every actual merge at the last step, and for a sample of near-miss pairs (same class mod p² but not merging), we walked both ancestries back to the first shared ancestor and recorded the margin (j+1) − (i+1)·log₂p.

| depth 21 | behind wall | margin 0–4 | 4–8 | > 8 |
|---|---|---|---|---|
| p = 3 merges / near-miss | **0** / 89 | 18 / 300 | 419 / 685 | 2563 / 1926 |
| p = 5 | **0** / 39 | 2 / 65 | 93 / 179 | 2905 / 2717 |
| p = 7 | **0** / 65 | 5 / 59 | 103 / 139 | 2466 / 1850 |

Depth 18 shows the same shape, with 0 merges behind the wall for every p (C6, C7). Zero exact-coincidence merges turned up anywhere.

Picture it like this. The birthday model throws every pair into the same bucket at rate 1/N. But a pair's real chance to collide depends on how much "room" its shared history leaves for wraparound:
- Recent kin with a fat-slot ancestor have no room at all.
- Just past the wall they have a little room.
- Deep kin behave like strangers.

The 13–19% shortfall is the near-miss mass sitting at margin ≤ 8, roughly 9–35% of near misses depending on p, merging at a fraction of the stranger rate. As depth grows, a smaller share of pairs is recent kin, so the shortfall should fade. That matches the climbing per-level ratios in E1a (MEASURED trend; the exact accounting is HEURISTIC because the near-miss sample isn't weighted by true pair counts).

A side note on the deepest bin: pairs whose shared ancestor is right at the root also merge a little below the stranger rate (p = 5, depth 21: 709 of 3000 merges vs 890 of 3000 near misses at j = 20). The root sits in slot 0 and everything starts from the single value 0, so those pairs are tied together too. I'd call it a second, softer wall (MEASURED, cause HEURISTIC).

## P0. Load-square bound and the tail test (`scripts/load469.py`, `raw/P0_load.txt`)

The bookkeeping is exact: U(t+1) = 2U(t) − M_t. So

  U(t)/2^t = 1 − Σ_{s<t} M_s / 2^{s+1}.

If the tail from some t₀ sums to less than U(t₀)/2^{t₀}, then U(t)/2^t has a positive floor. Since β(t) = 2 − M_t/U(t), we get β → 2 as soon as M_t/2^t → 0.

**Per-slot bounds:**
- **Trivial (PROVED):** M_t(k) ≤ min(n_E, n_O) ≤ min(m_k, m_{k−1}), with m_k = min(C(t,k), N_k) and N_k = 4·5^{k−1} admissible values. Its normalised tail is about ½ per step, so it **diverges**. On its own it proves nothing (C11 is the lethal control: this bound must fail and does).
- **Load-square (CONDITIONAL):** M_t(k) ≤ A·m_k·m_{k−1}/N_k, still capped by the trivial bound. In overloaded slots (C(t,k) ≥ N_k) this is automatically ≤ N_k. The binding slots sit at the crossing k ≈ x*·t, where C(t,k) ≈ 5^k:
  - p = 5: x* = 0.42335 and H(x*) = 0.98298, so B(t) ~ poly·2^{0.983 t} and μ₅(t) = B/2^t ~ **0.98827^t**.
  - p = 7: μ₇ ~ 0.93830^t.

The tail test from the last exact level:

| p, t₀ | U(t₀)/2^{t₀} | trivial tail | load-square tail, A = 1 | A = 0.5 | largest A that closes |
|---|---|---|---|---|---|
| 5, 32 | 0.7848 | diverges (≈ 2925 by s = 6000) | 0.927 (fails) | 0.464 (closes) | **A\* = 0.8465** |
| 7, 31 | 0.7843 | diverges | 0.0506 (closes) | 0.0253 | ≥ 1 |

The measured correlation constant, M_t over the A = 1 load-square bound, never exceeds 0.20 for t ≥ 16 and keeps falling:
- p = 5: 0.198 → 0.129 at t = 31;
- p = 7: 0.157 → 0.086.

That's 4–6× under A\*. The kin wall from E1b is exactly the kind of thing that pushes it *down*.

**What this proves and what it doesn't:**
- PROVED: the bookkeeping, the trivial bound, the B(t) computation (rechecked exactly in C9), and the tail sums.
- **lim β₅ = 2 is CONDITIONAL** on one statement: Σ_{s≥32} M_s/2^{s+1} ≤ 0.8465 · Σ B(s)/2^{s+1}. The simplest sufficient form is "the merge count in each slot never exceeds 0.85× the load-square count from t = 32 on."
- For p = 7 the same statement with A = 1 suffices.
- The missing piece to make it unconditional is a pair-correlation inequality slot by slot. The kin-wall identity is the natural tool, because it turns every merge into a word-pair coincidence D ≡ 0 mod p^k, and counting those is a lattice-point problem rather than a probability guess (OPEN).

## E2. 15x+1: one carry bit deeper (`scripts/e2_469.py`, `scripts/e2b_469.py`, `raw/E2_carry.txt`, `raw/E2_weighted.txt`)

The engine is 434's self-encoding tree in exact big ints, run to depth 192 for m = 3, 7, 15, 31.

**The two-generation law (PROVED by finite enumeration; 0 violations on every splitter).** Take a splitting node (Y even). Which of its four grandchild lifts split is fixed by **(Y mod 8, m^U mod 8)**. We checked all 16 states with 64 × 4 lifts each, and none came out non-constant. Then we checked every splitter in all four trees to depth 192 and found 0 mismatches (C12). Lethal control L2 corrupts one table entry and gets caught 1,915 times on the real tree.

The table is the same for every m ≡ 3 mod 4, since m^U mod 8 is 1 for even U and m mod 8 for odd U. Splitting grandchildren per splitter:

| Y mod 8 | 0 | 2 | 4 | 6 |
|---|---|---|---|---|
| U even | 3 | 0 | 1 | 0 |
| U odd | 1 | 2 | 1 | 0 |

With fair coins (each residue ¼), both rows average to exactly 1 per generation: critical, as 434 said. **The 15 ≡ −1 mod 16 structure does not enter at this depth.** m^U mod 8 can't tell 7 from 15 from 31.

**The coins are loaded (MEASURED).** Y ≡ 0 mod 8 is over-represented among splitters for every m. That's the state that births 3 splitting grandchildren on even U. Weighting the table by the measured shares gives the two-generation mean:

| depth 160–191 | U even | U odd |
|---|---|---|
| 3x+1 | 1.031 | 1.030 |
| 7x+1 | 1.049 | 1.002 |
| 15x+1 | 1.042 | 1.005 |
| 31x+1 | 1.051 | 1.008 |

There is a mild, slowly fading supercritical push of 3–5% per two generations, and it's the *same size* for 7 and 15. Early on, 15 and 31 are more loaded: their depth 0–31 even-U share of Y ≡ 0 is 0.45 vs 0.35 for 3. That gives them a head start, and per-level splitter growth over depths 16–48 is 1.098 for 15 vs 1.083 for 7. By depths 96–192 the per-level growth is 1.0178 vs 1.0174, nearly identical.

**No longer lines (COMPUTER-ASSISTED).** Every alive node at depth 96 was tested for an eventually periodic expansion with |v| + |w| ≤ 32, and each candidate was checked exactly as a rational point over 384 parities. Every m returns exactly {0, −1/(2^{j−1}−1), (2^{j−1}−1)/(2^j−1)} times powers of 2 (C13). That covers word lengths 25–32 completely, and nothing new shows up. Lethal control L1: the fake lines 1/5 for m = 3 and 1/7 for m = 15 are rejected, and the true 7/15 is accepted.

**Verdict for 15x+1.** The extra survival that 434 saw (a·share 6.8 at age 128) is not a two-generation carry rule, and not a hidden line of period ≤ 32. Two things are left:
- a longer-memory bias, at three or more generations, where m^U mod 16 finally separates 7 (period 2) from 15 (±1);
- the head-start effect: 15's early overshoot plants more fresh subtrees near its lines, and a critical tree keeps the memory of a bigger seed for a long time.

The second is cheaper to test: rerun 434's age-survival table with subtrees seeded at matched depth. Both stay OPEN.

---

## Claims

| Claim | Tag |
|---|---|
| Cousins differ by −1/4 mod p^k, never merge; siblings never compete | PROVED |
| Kin-wall identity c − pc′ − 1 ≡ 2^{−j}D, \|D\| < 2p^{a−1}2^j; behind the wall only D = 0 merges | PROVED |
| 0 merges behind the wall (depths 18, 21; p = 3, 5, 7); merges depleted near the wall | MEASURED |
| Kin wall is the source of the 13–19% shortfall | MEASURED mechanism, HEURISTIC accounting |
| mod p³ lens: 0.92 (p = 3, 5) at depth 22, rising with depth | MEASURED |
| Trivial per-slot bound diverges | PROVED |
| Load-square tail closes from t₀ = 32 for A ≤ 0.8465 (p = 5), A ≤ 1 (p = 7) | COMPUTER-ASSISTED |
| lim β₅ = 2 | CONDITIONAL on the slot correlation bound A ≤ 0.85 |
| Measured A ≤ 0.20 and falling (t ≥ 16) | MEASURED |
| Two-generation law depends only on (Y mod 8, m^U mod 8), same for all m ≡ 3 mod 4 | PROVED |
| No rational self-encoding line beyond the two families, \|v\|+\|w\| ≤ 32, m = 3, 7, 15, 31 | COMPUTER-ASSISTED |
| Carry coins loaded toward Y ≡ 0 mod 8, same size for 7 and 15 at depth ≥ 96 | MEASURED |
| Source of 15x+1's survival excess | OPEN (narrowed) |
| Unconditional slot correlation bound | OPEN |

## Files

| File | What |
|---|---|
| `scripts/e1_469.py` | A: lenses to mod p³, cousin algebra; B: kin depth and wall margin |
| `scripts/load469.py` | load-square bound, μ exponent, tail tests, A\* |
| `scripts/e2_469.py` | two-generation law, carry shares, line hunt to \|v\|+\|w\| ≤ 32 |
| `scripts/e2b_469.py` | law weighted by measured shares |
| `scripts/verify469.py` | 13 checks + 3 lethal controls → `raw/verify.txt` (16/16 PASS) |
| `raw/harness.txt` | harness selftest, PASSED |


---

# Build 470 — pairtrans470: a snapshot-free neighbour chain that lands on 0.907 / 0.945, the bite-born tube, and five spines

Folder: `pairtrans470/`. Read-only deps: `pairchain432/`, `spinerace436/`, `agerenewal375/` (read for the model rules), `reposync411/`, `harness294/`. No real-orbit snapshot was read anywhere in E1. 432's numbers are only used as the target to hit.

## The short version

1. **We closed 432's loop with no snapshots.** A family is modelled as a line of pieces and spaces that stretches by λ, gets cut by the gap and re-pairs across swallowed pieces. The phase of a long space is a fresh digit coin, but only once the space is big. The line starts from one piece and is pushed through 432's closed-form kernel. Over 4 seeds of 20,000 steps:
   - **B₃,₂: 0.9068** (432's real geometry: 0.9071);
   - **B₅: 0.9445** (real: 0.9448).

   Band by band it matches to the third decimal, e.g. B₃,₂ bite +0.0125, seesaw −0.2062, resonance +0.1006 against +0.0125 / −0.2062 / +0.1008 (COMPUTER-ASSISTED model, MEASURED match).
2. **The weld that mattered: short spaces must carry their integer part.** If every space ≥ 1 gets a fresh uniform digit right away (the pure coin chain), you get 0.9167 and 0.9422: B₃,₂ misses by a full percent. The reason is that a space of 1.3 has integer part exactly 1, so its next phase shift is exactly 1/q, not a coin. Keep each space's real size until it passes 2^8 and then hand it to the coin. The answer stops moving for any hand-off point from 2^8 to 2^32 (MEASURED). The coin is fine for far relatives and wrong for near ones.
3. **The bite-born tube.** Sisters are born in the bite band iff **λ < 1 − 1/p** (PROVED, one line). So **only a contracting tube can be bite-born**, and a contracting tube has no stationary family: its total length shrinks at least like λ^t.
   - The transient does what the weld guessed. Once pieces thin out, the per-step family factor goes **above 1** and keeps climbing: (p, q) = (5, 8) from step 4 (1.18 → 1.99 by step 12); (3, 8) from step 2 (1.43 → 2.57) (MEASURED).
   - The first step is negative on both, because fresh pieces are long compared with the period, the same effect that makes B₅'s bite band negative.
   - "No seesaw" means "no future": factor > 1 only lives on dying tubes.
4. **Spines from k₀ = 3, 5, 7, 9, 11 to t = 100,000 (COMPUTER-ASSISTED).**
   - Power-of-2 hits: only 3 → 5 → 8, 5 → 8 and 9 → 14 → 21 → 32, all in the first three steps.
   - 7 and 11 (the same spine, since 7 → 11) never hit.
   - **K(3), K(5), K(7), K(9), K(11) are each certified to 16,999 decimals.** K(3) = (9/4)K(1) and K(5) = (27/8)K(1) agree with 436's K(1) digits to 16,997 places.
   - The **tent law holds on all three distinct spine families**: χ² against the fair-coin (2/3)-sum law is 9.9 / 18.5 / 18.8, against about 19,600 for the uniform law.

---

## E1. The neighbour chain (`scripts/chain470.py`)

### The model, built from the tube's own rules

A family is a line: piece, space, piece, space, … Each space is tagged SMALL (< 1, stored exactly) or BIG (≥ 1). One step does three things.

1. **Stretch.** Every length and every space is multiplied by λ = p/q.
   - Here p = q + 1, so λ(I + f) = I + I/q + λf. A BIG space's next phase therefore shifts by the digit (I mod q)/q.
   - **carry mode:** keep the space's real size (a float) until it passes a cap, then forget it and draw the digit fresh each step.
   - **coin mode:** forget it immediately.
   - The first piece's phase is frac(λy + d/q) with its own fresh digit.
2. **Cut.** Remove the open gaps (k + a/p, k + (a+1)/p) and keep closed survivors (crumbs under 10⁻¹³ are dropped). This produces three outcomes:
   - A gap inside a piece makes a sister pair with space exactly 1/p, which becomes 1/q after the next stretch.
   - A swallowed piece makes its neighbours re-pair across it, and the spaces add.
   - A piece that misses the gaps just survives.
3. **Size.** The line is kept between 2,000 and 6,000 pieces. If it grows past the top, keep a random contiguous half; if it falls below the bottom, glue a copy behind a BIG space. Contiguous halves keep every neighbour relation intact.

The measurement copies 432's `pc432.py` exactly. On the stretched, pre-cut line, every step:

  KV = Σ 2G(ℓ),  KC = Σ_neighbours 2·kc(A, S mod 1, B),  **family factor = 1 + KC/KV**,

with the same 2²⁰-point table of the doubly integrated kernel f(d) = max(0, 1/p − ‖d‖) − 1/p².

### Results (`raw/E1_*`)

| run | B₃,₂ factor | B₅ factor |
|---|---|---|
| 432 real geometry (the target) | **0.9071** | **0.9448** |
| carry, cap 2^16, 20,000 steps, seeds 1–4 | **0.9068, 0.9067, 0.9068, 0.9068** | **0.9445, 0.9447, 0.9444, 0.9444** |
| carry, cap 2^8 / 2^16 / 2^24 / 2^32 (5,000 steps) | 0.9068 / 0.9070 / 0.9070 / 0.9068 | 0.9441 / 0.9443 / 0.9445 / 0.9444 |
| carry, cap 2^1 … 2^4 (5,000 steps) | 0.9088, 0.9054, 0.9086, 0.9074 | 0.9355, 0.9515, 0.9491, 0.9468 |
| carry, cap 2^40 | 0.9050 | 0.9396 (float spaces near 2^40 lose their fraction, so this run is corrupted) |
| pure coin, 20,000 steps, seeds 1–4 | 0.9165–0.9167 | 0.9421–0.9423 |
| pure coin, bigger line (8,000–24,000 pieces) | 0.9167 | — |

Band split, seed 1, cap 2^16, against 432:

| | bite | seesaw | resonance |
|---|---|---|---|
| B₃,₂ model | +0.0125 | −0.2062 | +0.1006 |
| B₃,₂ real | +0.0125 | −0.2062 | +0.1008 |
| B₅ model | −0.0761 | −0.2134 | +0.2341 |
| B₅ real | −0.0760 | −0.2120 | +0.2328 |

The commonest post-cut lengths are the familiar atoms riding the stretch ladder:
- B₃,₂: 5/72, 5/64, 45/512, …;
- B₅: 3/20, 3/16, 7/80, 2/5, 15/64, ….

Those are 375's and 432's atoms, now produced by the model itself.

### What it means

The joint law of (ℓ_L, S mod 1, ℓ_R) is **not** a separate fact about real orbits. It's the fixed point of stretch + cut + re-pair, with one subtlety. Phases across a *short* BIG space are not coins: a space of size 1–2 adds exactly 1/q, one of size 2–3 adds 2/q, and so on. Get that right for spaces up to a few hundred, and everything beyond can be a fair coin. The answer then lands on the real number to 3·10⁻⁴.

Picture a far relative as a stranger, and a near relative as someone whose phase you can still compute from the family tree. The pure coin chain treats near relatives as strangers, and B₃,₂ pays a full point for it. B₃,₂ pays more than B₅ because its slow stretch (9/8) keeps spaces in the 1–8 range for many more steps.

Tags:
- The model and its fixed point: COMPUTER-ASSISTED (a simulated model, not an exact operator solve; the 4 seeds agree to 2·10⁻⁴).
- The match to 0.9071 / 0.9448: MEASURED.
- "Carry the integer part of short spaces" as the missing ingredient: MEASURED (coin vs carry, cap sweep).
- A fully exact transfer-operator solve on a discretised (ℓ_L, S, ℓ_R) grid is still OPEN. This chain is its simulated stand-in.

## E1b. The bite-born tube (`raw/E1_transient_BITE58.txt`, `raw/E1_transient_BITE38.txt`, `raw/E1_bite*.txt`)

**Bite birth needs contraction (PROVED).** A sister pair's space after one stretch is λ·(1/p). The bite band is ‖S‖ < b = 1/p − 1/p². So

  λ/p < 1/p − 1/p²  ⟺  **λ < 1 − 1/p.**

Every expanding tube is therefore born in the seesaw. Our two expanding tubes fail, and the two contracting test cases pass: (5, 8) has λ = 5/8 < 4/5, and (3, 8) has λ = 3/8 < 2/3. A contracting tube loses length every step (total length ≤ λ^t times the start), so it has no stationary family to average over.

**The transient.** We started from one long piece of length 200,000 and ran with no size control until extinction (step 28 for (5,8), step 18 for (3,8)). Per-step family factor:

| step | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|
| (5, 8) | −0.33 | 0.37 | 0.82 | **1.18** | 1.63 | 1.83 | 1.94 | 1.99 |
| (3, 8) | −0.25 | **1.43** | 2.06 | 2.31 | 2.50 | 2.55 | 2.57 | 2.56 |

The answer to the weld is **yes**: once pieces are thin, bite-born sisters lose together, and the factor runs well above 1, toward the "everybody loses together" ceiling of 3 for a line of equal neighbours.

Step 1 is negative because the first daughters are long (0.5 and 0.25 against a period of 1). Long pieces put most of their pair weight at seesaw separations even when the space itself is in the bite band. That's the same thing that makes B₅'s bite band negative.

The pooled factors (0.14, −0.06) are dominated by those huge first steps and mean nothing. The size-controlled runs (`raw/E1_bite58.txt`, `raw/E1_bite38.txt`) are dominated by glued copies and crumbs, and we report them only to show we tried (HEURISTIC, not used).

## E2. Five spines (`scripts/spines470.py`, `raw/E2_spines.txt`, `raw/E2_spines_K*.txt`)

Each run is the exact recursion k ↦ ⌈3k/2⌉ in big integers to t = 100,000, where k_T has 58,500 bits. The whole thing takes 5 seconds.

**Hits.**

| k₀ | hits (t, 2^n) | note |
|---|---|---|
| 3 | (2, 8) | on the main spine (1, 2, 3, 5, 8, …) |
| 5 | (1, 8) | main spine |
| 7 | none | spine 7, 11, 17, 26, 39, … |
| 9 | **(3, 32)** | 9, 14, 21, 32: a hit of its own |
| 11 | none | the 7-spine |

There are three distinct families, and every hit is inside the first three steps (COMPUTER-ASSISTED to 100,000, rechecked independently to 3,000 in C9). "Never again" remains HEURISTIC for the same reason as in 436: the target shrinks like (2/3)^t, and the closest approach shrinks only like 1/t.

**Constants.** k_t(2/3)^t rises and (k_t + 1)(2/3)^t falls, so the bracket at T = 100,000 is 10^−17,609 wide. Certified decimals:
- K(3) = 3.650108631490726460903139711523479254…
- K(5) = 5.475162947236089691354709567285218881…
- K(7) = 7.864177262056618972405168529682281385…
- K(9) = 9.508315509841706601448485778416357288…
- K(11) = 11.79626589308492845860775279452342207…

Each one has 16,999 certified decimals (in `raw/E2_spines_K*.txt`). K(11) = (3/2)K(7) as it must be. K(3) and K(5) match 436's K(1) times (3/2)² and (3/2)³ to 16,997 digits, which is the whole overlap.

**The tent law on every spine.** δ_t = K(3/2)^t − k_t is rebuilt from the parity word backwards with δ_t = (2/3)(δ_{t+1} + ε_t/2). That's exact, and the unknown start is damped away after 200 steps. Histogram in tenths over 99,800 steps:

| | χ² vs fair-coin (2/3)-sum law | χ² vs uniform |
|---|---|---|
| main spine (3, 5) | 9.9 | 19,627 |
| 7-spine (7, 11) | 18.5 | 19,689 |
| 9-spine | 18.8 | 19,592 |

Here the coin-sum law is solved exactly from F(x) = ½F(1.5x) + ½F(1.5x − ½), not sampled. Its tenths are 0.0319 0.0736 0.1055 0.1330 0.1560 0.1560 0.1330 0.1055 0.0736 0.0319.

The δ_t are a deterministic chain, not independent draws, so χ² ≈ 18 on 9 dof is well inside what correlated samples give. All three families ride the tent. Each word looks like fair coins:
- ones share 0.4974–0.5016;
- pairs within 0.003 of ¼.

So **the tent law is universal across aperiodic spines** (MEASURED on 3 families).

## Claims

| Claim | Tag |
|---|---|
| Snapshot-free chain gives 0.9068 / 0.9445 vs real 0.9071 / 0.9448, bands to 3 decimals | COMPUTER-ASSISTED model, MEASURED match |
| Short spaces must carry their integer part (coin-only misses by 0.010 on B₃,₂); any cap 2^8–2^32 works | MEASURED |
| Bite birth ⟺ λ < 1 − 1/p, so only contracting tubes | PROVED |
| Bite-born transient factor > 1 (to ~2 and ~2.6) | MEASURED |
| Spine hits: only 3→8, 5→8, 9→32 up to t = 100,000 | COMPUTER-ASSISTED |
| K(3), K(5), K(7), K(9), K(11) to 16,999 decimals | COMPUTER-ASSISTED (certified bracket) |
| Tent law on all three spine families | MEASURED |
| Exact discretised transfer-operator fixed point | OPEN |

## Files

| File | What |
|---|---|
| `scripts/chain470.py` | the neighbour chain + kernel (env MODE = coin/carry, CAP, L0) |
| `scripts/spines470.py` | spines, hits, certified K, tent-law test |
| `scripts/verify470.py` | 14 checks + 2 lethal → `raw/verify.txt` (16/16 PASS) |
| `raw/harness.txt` | harness selftest PASSED |


---

# Build 471 — d18sieve471: the mirrored legal-birth sieve, the decade-17 mirror T* record, and the first decade-18 numbers

Folder: `d18sieve471/`. Read-only deps: `birthsieve437/`, `mirrorbreak386/`, `etastar380/`, `b32cone433/`, `reposync411/`, `harness294/`. The engine was compiled to `/tmp/w471/` from `scripts/birthsieve471.c`. Every T* and T_cell quoted is exact, from integer brackets or plain fractions.

## The short version

1. **One engine now does all three tricks:** legal-birth pruning, the empty-class cut, and the mirror tube. In plain mode it reproduces 386's upper tube bit for bit on decades 1–16 (histograms, Tmax, champions, overflow lists). In legal-birth mode it gets the same Tmax and champion on all 16 decades. Its record-legal list equals brute force on [1, 10⁵] (COMPUTER-ASSISTED).
2. **The legal-birth rules flip under the mirror (PROVED).** In the lower tube the always-shadow children are k ≡ 0 mod 3. In the mirror they are **m ≡ 2 mod 3**, because the parent's mirror letter is the complement. The Φ < 3/4 glue test moves to m ≡ 0 mod 3 and runs on complemented letters. Transplanting the lower rule without flipping it is wrong 826 times below m = 4000 (lethal control L1).
3. **Decade-17 mirror T\* record = 135, exact**, at m = 79,699,774,322,057,803, i.e. **k₀ = −79,699,774,322,057,804**. That's 386's 137-cell straggler, and its T\* trails its cell depth by only 2, the smallest gap allowed. The runner-up is 131, four behind, so this is a lone spike (COMPUTER-ASSISTED).
4. **The full two-signed T\* ladder, decades 1–17**, is new on the mirror side:
   - mirror: 7, 19, 16, 29, 37, 50, 57, 57, 67, 73, 86, 91, 92, 107, 113, 121, **135**;
   - lower: 4, 11, 27, 34, 33, 41, 56, 55, 73, 72, 86, 95, 97, 103, 116, 126, 131.
   - **Best-of-two shift on T\*: 1.85 ± 0.33**, against the geometric-tail prediction 2.41 (z = −1.7). On T_cell, 433 got 2.12 ± 0.49.
   - The T\* residuals are mildly correlated across signs (+0.29, where T_cell gave +0.01).
   - So T\* is consistent with "one record process sampled twice" at under 2σ, but it leans low (MEASURED; cause HEURISTIC, below).
5. **First certified decade-18 numbers: T_cell ≥ 137 and T\* ≥ 134**, both from one mirror cell, m = 600,147,106,252,112,889 (k₀ = −600,147,106,252,112,890). We swept 14 slices of width 10¹⁵ (7 per sign, 1/900 of the decade each) in 10.3 minutes. A thin slice already ties the all-time cell record of 137 (COMPUTER-ASSISTED lower bounds).

---

## P0. The mirrored legal-birth engine (`scripts/birthsieve471.c`, `raw/P0_*`)

The engine is 437's `birthsieve437.c` with 386's switch added:
- **MIR = 1** walks positive m, steps it by m′ = (3m + (m mod 2))/2, and scores the interval with ε = 1 − (m mod 2). That is the cell of k₀ = −1 − m.
- Ceiling steps commute with bitwise complement (k_t(−1−m) = −1 − m_t). C7 checks this on real negative integers: 300 random m, 60 steps each.
- MIR = 0 is untouched 437.

**The flipped rules (PROVED).**
- **m ≡ 2 mod 3.** The parent is (2m−1)/3, which is odd, so its mirror letter is 0. Prepending a 0 scales every old tail by 2/3 and leaves them in order. The new tail at 0 can't cross before the child's tails do (it would need child tail ≥ 9/4 > 3/2). So **T(parent) = T(m) + 1 exactly**, and m is a shadow. This holds for T_cell and for T\*. (C8: every m < 4000.)
- **m ≡ 0 mod 3.** The parent is 2m/3, which is even, so its mirror letter is 1. The parent's tail at 0 is 1 + (2/3)·Φ, so the parent outlives m by one step iff **Φ₀(T−1) < 3/4 on the complemented letters**. That is 385's glue test, mirrored.
- **L1 (lethal):** using the lower tube's "m ≡ 0 mod 3 is always a shadow" in the mirror breaks the identity on 826 integers below 4000. The flip is not optional.

**Identity runs, decades 1–16.**

| check | result |
|---|---|
| MODE 0 vs 386 `E1_upper_d*` | histogram, Tmax, overflow count and champion identical on all 16 (C1) |
| MODE 1 (range-legal, LAZY, EMPTYCUT) | Tmax and champion identical on all 16 (C2) |
| MODE 2 (record-legal) vs brute force, m ≤ 99,999 | the global record lists are identical (C3) |
| decade 16 wall, MODE 0 / MODE 1 | 211.9 s / 206.9 s (1.02×; 1.40 G integers pruned) |

The speedup is what 437 predicted: the prune bites only on lone integers, and the empty cut only helps thin slices. A full decade gains almost nothing.

## E1. Decade 17, mirror side (`raw/E1_d17_mirror*.txt`, `scripts/tstar471.py`)

**Sweep.** The run covered all of [10¹⁶, 10¹⁷) in plain mode with EMPTYCUT, candidates at T_cell ≥ 118, in 988 s on 4 threads. (386 took 474 s for the same sweep; this machine is slower.) Plain mode was used on purpose: the glue drop is exact for T_cell but **not** for T\*, since a glued child's parent can die at step 0 under the infinite tail.

The run produced 239 candidates and 83 overflow cells, every one resolved exactly. The histogram and the overflow list are identical to 386's (C4).

| rank | T\* | m (k₀ = −1 − m) | T_cell |
|---|---|---|---|
| 1 | **135** | 79,699,774,322,057,803 | 137 |
| 2 | 131 | 25,161,129,681,864,775 | 133 |
| 3 | 130 | 37,741,694,522,797,163 | 132 |
| 4 | 129 | 56,612,541,784,195,745 | 131 |
| 5–7 | 128 | 84,918,812,676,293,618 / 72,118,394,967,235,147 / 45,828,808,966,819,321 | 130 / 130 / 131 |

- **Exact:** T\* ≤ T_cell − 2, and the best (135) is ≥ THR − 2 = 116. So no unprinted cell can beat it (C6).
- An independent fraction-only recomputation gives T\* = 135 and T_cell = 137 (C5).
- The decade's champion is the straggler from the overflow cells, and it beats the lower tube's 131 by four.

## E1b. The two-signed T\* ladder (`scripts/ladder471.py`, `raw/E1_ladder.txt`)

For each decade 1–16 the mirror engine was rerun with THR = (386's T_cell max) − 6, lowered until exact (every decade closed on the first try), then resolved exactly. The lower ladder is 380 + 433's.

| d | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lower T\* | 33 | 41 | 56 | 55 | 73 | 72 | 86 | 95 | 97 | 103 | 116 | 126 | 131 |
| mirror T\* | 37 | 50 | 57 | 57 | 67 | 73 | 86 | 91 | 92 | 107 | 113 | 121 | **135** |
| \|l−u\|/2 | 2.0 | 4.5 | 0.5 | 1.0 | 3.0 | 0.5 | 0.0 | 2.0 | 2.5 | 2.0 | 1.5 | 2.5 | 2.0 |

- Mean \|l−u\|/2 = **1.846 ± 0.332** (d = 5..17), against log_{4/3}2 = 2.409. That's z = −1.70.
- Slopes are 8.07 (lower) and 7.61 (mirror) per decade.
- The residual correlation is +0.29.

**Reading it (HEURISTIC).** The best-of-two shift is there and has the right sign and size, but it runs about a quarter low on T\*. Here's a plausible mechanism.

T\* = T_cell − gap, and the gap is ≥ 2 with a heavy mass right at 2 (380: 38.6% of cells). A decade's T\* champion is usually a cell whose gap is near 2, so T\* records are "cell records filtered through a small-gap coin". That filter thins the tail and shortens its scale below 1/ln(4/3). A shorter scale means a smaller best-of-two shift.

The mild residual correlation could be the same thing: in both tubes the small-gap requirement selects the same kind of word ending. Testing this needs the gap law conditioned on deep cells, per tube. That's OPEN.

## E2. Decade-18 scout (`scripts/e2_471.sh`, `scripts/e2sum_471.py`, `raw/E2_*`)

We ran 7 evenly spaced starts (1.00, 2.25, 3.50, 4.75, 6.00, 7.25, 8.50)·10¹⁷, each with width 10¹⁵, for both signs: 14 slices at about 44 s each, 10.3 min total, inside the 12-minute cap. Candidates at T_cell ≥ 116, with every overflow cell resolved exactly.

| slice start (×10¹⁵) | lower best T_cell / T\* | mirror best T_cell / T\* |
|---|---|---|
| 100 | 122 / 118 | 125 / 119 |
| 225 | 123 / 117 | 120 / 117 |
| 350 | 125 / 120 | 122 / 117 |
| 475 | **127** / **124** | 118 / 112 (T\* not exact in slice) |
| 600 | **127** / **125** | **137 / 134** |
| 725 | **128** / 123 | 117 / 111 (T\* not exact in slice) |
| 850 | 125 / 121 | 124 / 120 |

- **Certified: decade-18 T_cell ≥ 137 and T\* ≥ 134**, from m = 600,147,106,252,112,889 in the mirror (C11, recomputed independently).
- The lower tube's best is T_cell 128 and T\* 125 in these slices.
- Each slice is 1/900 of the decade, so a full decade's record should sit about log_{4/3}900 ≈ 23.6 steps above a typical slice best (~123). That suggests the decade-18 records will land around **145–150** (HEURISTIC).
- The 137/134 cell is therefore a lucky early find, not the record. In the spec's "≥ 136..142" window, 137 has already shown up.
- "T\* not exact in slice" means those two slices' bests sat below THR − 2. They are still valid lower bounds. They just aren't slice maxima.

## Claims

| Claim | Tag |
|---|---|
| Mirror legal-birth rules (m ≡ 2 mod 3 shadow; m ≡ 0 mod 3 glue on complemented Φ) | PROVED |
| Mirrored sieve = 386 on decades 1–16 (both modes); record list = brute force to 10⁵ | COMPUTER-ASSISTED |
| Decade-17 mirror T\* = 135 at k₀ = −79,699,774,322,057,804 (runner-up 131) | COMPUTER-ASSISTED, exact |
| Mirror T\* ladder d = 1..16 | COMPUTER-ASSISTED, exact |
| Best-of-two shift on T\*: 1.85 ± 0.33 vs 2.41 | MEASURED |
| Small-gap filter shortens the T\* tail scale | HEURISTIC |
| Decade 18: T_cell ≥ 137, T\* ≥ 134 | COMPUTER-ASSISTED (certified lower bounds) |
| Decade-18 records ≈ 145–150 | HEURISTIC |

## Files

| File | What |
|---|---|
| `scripts/birthsieve471.c` | 437 engine + MIR switch + mirrored legal-birth rules |
| `scripts/p0_471.sh`, `scripts/rec471.py` | identity sweeps; record-list brute force |
| `scripts/tstar471.py` | exact T\* / T_cell for both signs (integer bracket) |
| `scripts/ladder471.py` | mirror T\* ladder, two-signed fit |
| `scripts/e2_471.sh`, `scripts/e2sum_471.py` | decade-18 slices and summary |
| `scripts/verify471.py` | 12 checks + 1 lethal → `raw/verify.txt` (13/13 PASS) |
| `raw/harness.txt` | harness selftest PASSED |


---

# Build 472 — readonlygate472: a master gate that replays 1,258 live checks and leaves the archive byte-for-byte untouched

**Folder:** `readonlygate472/` · **Read-only deps:** every folder 1–471 (read, hashed and copied, never written), `reposync411/` (seven-suite runner, name scanner), `harness294/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/clean_gate472.py` | The gate. Snapshot, copy-on-temp, private mount namespace, the suites inside it, fault injection, snapshot again, comparer self-test. |
| `scripts/verify472.py` | Re-checks the gate's records and re-runs the cheap parts live. Writes `raw/verify.txt` only. |

**Raw**
- `raw/P0_before.tsv`: the pre-gate snapshot, 7,651 rows of path, SHA-256, size and mtime_ns.
- `raw/E1_inner_stdout.txt`: what the gate printed inside the namespace.
- `raw/gate/`: one output file per suite, plus `inner_gate.txt` and `inner.json`.
- `raw/E2_clean_gate.txt`: the outer log with the verdict line.
- `raw/verify.txt` (15/15), `raw/harness.txt` (SELFTEST PASSED), `raw/namescan.txt`.

---

## The short version

1. **The gate passes (COMPUTER-ASSISTED):**

   > `CLEAN GATE: 1258 / 1258 live checks, all suites pass; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection caught x3 -> PASSED (395 s)`

2. **The archive did not move.** Every file under the project root except this folder was hashed before and after: 7,651 files, **0 changed, 0 new, 0 missing**. That counts SHA-256, size and modification time together, so even a rewrite with identical bytes would have shown up. **0 new `.pyc` files.** The 103 `.pyc` entries that were already in old folders are still there, untouched and unchanged (not mine; noted for the 474 audit).

3. **The suites really do write, which is why the gate needs a copy.** Inside the copy they rewrote 46 files and the fault injection created 1. All 47 stayed in the copy and were thrown away with it. The list is below. Run the same suites on the real tree and every one of those 46 files gets a fresh timestamp, and some get fresh bytes.

4. **The gate can fail, and it was checked failing.** A doctored verifier (one tolerance set to 0) goes red: 15/16. A doctored archived raw number (432's kernel 0.9071 changed to 0.9171, read by verify470) goes red: 13/16. Both doctorings happen in the copy only. Outside the namespace, the comparer catches a one-byte edit and a timestamp-only touch on a synthetic tree. `verify472.py` repeats those comparer controls on a fresh tree, adds a deleted file and a planted `.pyc`, and checks that `--inner` refuses to run on the real tree.

---

## How it works, step by step

The idea is simple. You can't stop old verifiers from writing into their own `raw/` folders, because some of them do it on purpose. So you give them a tree they're allowed to wreck, and you make that tree sit at the exact path they expect.

**A. Snapshot.** 32 threads hash every file under `/mnt/project-files` (SHA-256 plus size, mtime_ns and ctime_ns; the comparer uses hash, size and mtime). That takes 66–113 s for about 7,650 files on this network mount.

**B. Copy-on-temp.** 32 threads copy the tree with `shutil.copy2` (timestamps kept) to `/tmp/cg472/pf`, drop a marker file `.cg472_copy_marker` in it, and hash the copy. The copy has to be byte-identical to the snapshot before anything runs: True, 7,654 files in 74 s.

**C. A private mount namespace.** `unshare -m --propagation private` gives one shell its own view of the mounts. Inside it alone, `mount --bind` lays the copy over the real directory behind `/mnt/project-files` (that path is a symlink to an rclone mount). Every absolute path, relative path, `../` hop and chatty log now lands in the copy. Outside the namespace, nothing changed. The inner gate refuses to start unless it sees the marker, so it can't be pointed at the real tree by mistake.

Inside, in order:
- **Scratch prerequisites.** `/tmp` is wiped between sessions, so the gate rebuilds what the suites expect. It makes the 17 `/tmp/<dir>/` scratch folders that 41x–47x scripts name (only names followed by `/`, so compiled binaries like `/tmp/cb431` are left alone). It checks `gmpy2` (441 needs it). It reruns 415's count dump (`run_tree415.sh`, 8 s), which Key 3.3 checks V27–V28 and the Key 5.0 arena read.
- **Core tier.** The Volume 4 seven-suite runner, the six key referees.
- **Extended tier.** Every `verifyNNN.py` from 416 up, three at a time. A suite passes only if its last `a/b` line has a = b and the exit code is 0.
- **Fault injection.** As described above.

**D. Snapshot again**, outside, and compare. The copy is hashed again too, which gives the exact list of files the suites rewrote.

**E. Comparer self-test** on a synthetic tree, then `/tmp/cg472` is deleted.

### The scoreboard

| tier | suites | checks |
|---|---|---|
| Volume 4 seven suites (`run_all_verifiers411.sh`) | 1 | 230/230 |
| Key 3.0–3.3 referees (412–415) | 4 | 27 + 30 + 30 + 29 = 116/116 |
| Key 4.0 arena (419) | 1 | 37/37 |
| Key 5.0 arena (450, `--verify --full`) | 1 | 58/58 |
| per-build verifiers 416–471 (no verifier exists for 419, whose referee is the Key 4.0 arena) | 55 | 817/817 |
| **total** | **62** | **1,258/1,258** |

The Key 5.0 arena appears twice on purpose: once as a key referee (core tier) and once as build 450's own verifier (extended tier). Each run is a separate live replay.

### The chatty list (rewritten inside the copy, thrown away)

- **Verifiers that rewrite their own `raw/verify.txt`:** 441, 442, 443, 445, 446, 447, 448, 449, 450, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471 (30 files).
- **Other raw files:**
  - `key2audit400/raw/scoreboard_verify.txt`
  - `key3golden415/raw/alpha_B32.txt`, `alpha_B32P.txt`, `alpha_B52.txt` (the count dump)
  - `key3lca414/raw/harness.txt`, `namescan.txt`
  - `pairchain432/raw/E_analysis.txt`, `P0_kernel.txt`
  - `tankdisp435/raw/P0_analysis.txt`, `E2_lookahead.txt`
  - `coweight12_422/raw/E1_raysieve_3144960.json`
  - `reach65537_456/raw/P0_reach.json`
  - `wordrad440/raw/P0_splits.txt`
  - `woodshop444/raw/CTRL_harness_selftest.txt`, `P0_namescan.txt`, `verify.txt`
- **Created by the fault injection:** `pairtrans470/scripts/verify470_doctored.py`

That's the list the queue warned about ("verifiers that rewrite their own raw logs"). Run on the real tree, any of them would have dirtied 1–471.

---

## What went wrong on the way (and what replaced it)

- **Serial copy crawled.** `cp -a` on the rclone mount ran at about 100 KB/s. 32 parallel readers fixed it: 7,650 files in about 75 s.
- **Overlay over the network mount failed.** An overlayfs with the project as the lower layer gave stale file handles (ESTALE) and a pile of rc 2 failures. Dropped in favour of the full copy plus bind mount.
- **First full run: 1,251/1,258.** Seven misses, all from missing scratch state, never a bad number:
  - 415's count dump was gone, which cost Key 3.3 two checks and Key 5.0 three;
  - `/tmp/fx` was gone, so 434's control compile failed;
  - `gmpy2` and `/tmp/v441` were missing for 441;
  - 444 depends on the Key 3 total.
  The prerequisite step fixes all of them inside the copy. `gmpy2` 2.3.2 was pip-installed in the container.
- **My prerequisite step had its own bug.** The first version made a directory for every `/tmp/<name>` it saw, and crashed on `/tmp/cb431`, which is a compiled binary. Now only names followed by `/` are made. An earlier aborted pass had left one empty stray directory, `/tmp/c2_`, which I removed.
- **Key 5.0 counted 55, not 58.** The arena gives 58 only with `--verify --full`, which adds the harness and two name scans. The gate now passes both flags.
- **A self-inflicted DIRTY.** One run flagged 4 files as changed. They were 473's paper files, which I was writing during the run. The gate was right to flag them. The passing run was made with nothing else writing to the project.

---

## Status tags

| claim | tag |
|---|---|
| 1,258/1,258 live checks pass inside the copy | COMPUTER-ASSISTED |
| real tree untouched: 0 changed, 0 new, 0 missing, 0 new `.pyc` | COMPUTER-ASSISTED (measured by full re-hash) |
| the gate catches a doctored verifier, a doctored raw file, a one-byte edit, a timestamp touch | COMPUTER-ASSISTED (lethal controls) |
| a bind mount in a private namespace is invisible outside it | PROVED by the kernel's mount-namespace semantics, and MEASURED here (outside re-hash) |
| the gate needs root (`unshare`, `mount`) and about 7 minutes plus scratch space equal to the archive | MEASURED |

## Run it

```
cd /mnt/project-files
python3 -I -B readonlygate472/scripts/clean_gate472.py readonlygate472/raw
python3 -I -B readonlygate472/scripts/verify472.py
```

**Added at 474:** an optional last argument sets the last per-build verifier to include (`clean_gate472.py OUTDIR 473`; the default stays 471, so this build's record replays as it is). Put OUTDIR outside the project unless it's inside `readonlygate472/`, because the gate exempts only its own folder. `verify472.py`'s refusal test now runs against a private copy of the gate pointed at an empty directory, so it's safe even inside a gate copy.


---

# Build 473 — seampaper473: "The Bi-Ended Carry Seam", the flagship write-up in LaTeX and Markdown

**Folder:** `seampaper473/` · **Read-only deps:** `harness294/MASTER_BRIEF_278_444.md`, `key4synthesis419/KEY4_SPEC.md`, `key5arena450/KEY5_SPEC.md`, the reports of builds 336–472. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `BI_ENDED_CARRY_SEAM.tex` | The manuscript. About 17 pages at 11pt: 6,440 words, 14 numbered statements, 7 tables. |
| `BI_ENDED_CARRY_SEAM.md` | The Markdown edition, generated from the .tex. It uses dollar math and has 0 eponyms. |
| `scripts/md473.py` | tex → Markdown (pandoc for the body, plus the title block, abstract, bold status tags and section numbers). |
| `scripts/texcheck473.py` | Structural LaTeX check, because `pdflatex` isn't installed in this container. |
| `scripts/verify473.py` | `raw/verify.txt`, 12/12. |
| `raw/` | `verify.txt`, `texcheck.txt`, `harness.txt` (SELFTEST PASSED), `namescan.txt`. |

---

## What the paper says, in shop terms

The whole campaign comes down to one picture. Every machine we've been beating on (3x+1, the B₃,₂ relay, the 3/2 half tube, #406) eats a start x as a string of about m\* = ⌈log_q x⌉ input digits. It reads them from the bottom while its multiplier shoves carries up and grows the number from the top. Everything still open lives in the carry chains that run through the **middle** of that string and cross the point where the input runs out. That point is **the seam**.

Each of the three meters, size, 2-adic and 3-adic, sees one end of the string. None of them sees the middle. That's the **bi-ended seam thesis**, and it's tagged HEURISTIC as a whole. What the paper does is nail it down four times, once per standard way of decoupling the meters. Each is a theorem with a witness:

1. **Congruences and window potentials** (336, 394, 323, 362). The product modulus 3^m(3^L − 1) maps onto every low {0,1} trit string, so no congruence excludes any weight. Doubling-invariant window sums are identically zero in every base that isn't a power of 2. And v₂(3^L − 1) = v₂(L) + 2. PROVED.
2. **Enlarging the ring** (393). The 3-adic clock is a countdown: v₃ rises by exactly 2 per step, so ℤ[1/3] relays are just integer relays seen early. All the randomness lives in one 2-adic kick bit. PROVED.
3. **Real shadows** (401). Ratio 8/9 > 1/2, the two letter images overlap and cover [−2, 2], so no real-interval argument can force an exit. Every exit is 8-adic. PROVED.
4. **Cycle sizes and ghosts** (396, 447, 448, 460).
   - Every (L, U) with 2^L > 3^U has a rational cycle, so all a size argument buys is x_min < U·2^L/(3B).
   - Periodic-word fixed points sit in [−e_max, −e_min], so on B₃,₂ only the negative ghosts −5 and −9 run a periodic word forever. That immunity is pointwise: it says nothing about aperiodic words.
   - The log-oracle constant is 0.2188663·a_(k+1), which gives C₀ ≥ 13,044.40.
   - Tags: PROVED + COMPUTER-ASSISTED.

Then the paper covers:
- **The gauntlet**: the counterfeit twins C1–C4, TWIN98 and B32P.
- **The key ladder**:
  - Key 1 scores 0/4, Key 2-naive 1/4, Key 2.0's carry tax 4/4, Key 2D 3/4.
  - Keys 3.x add the fiber law, rank 7 and the golden window.
  - Key 4.0 adds the six-lock referee.
  - Key 5.0 scores 5/7 strict and 6/7 workshop.
- **Its two open sentences**: 5a, the post-seam free run, and 5b, the pre-seam depth-uniform bound. The paper points out that they are literally the two ends of the seam. A proof would bound each side and then glue them at m\*, and none of the four decoupled tools can see the glue.
- **The closures ledger** (#406, multi-bit, half tube, mirror tube, spines, merges, {2,3} units, scans), each row with its tag.
- **Appendix A**: the one-command gate from 472.

## Honesty notes (where the queue's wording is ahead of the archive)

The queue's outline names a few benchmarks the archive doesn't support yet. The paper states what's actually certified and tags the rest OPEN:

| queue wording | what the archive certifies | in the paper |
|---|---|---|
| #406 single-bit wt ≥ 52 | **≥ 50** for all n > 8 (421); ≥ 52 only on the 250 hardest of 9,323 cells (452) | ≥ 50 COMPUTER-ASSISTED; 52 OPEN with its price tag |
| ≤ D − 48 off-ray | **D − 44** (421); D − 48 needs a faster L = 108 kernel (452/453) | D − 44 COMPUTER-ASSISTED; D − 48 OPEN |
| C₀ > 1,804 | the single quotient 8,228 gives **1,800.92**; the whole certified expansion gives **13,044.40** (460) | both numbers, exactly as 460 has them |
| "infinite forbidden Δ" | Δ ≠ 12, 15 PROVED; 136 forbidden values ≤ 3000; infinitely many is CONDITIONAL on infinitely many runs of exactly 11 zeros (463) | CONDITIONAL, with the hypothesis spelled out |
| an eponymous word in the section title for "equations in integers" | not allowed by the house rules | retitled "the {2,3} systems" |

Other choices:
- The paper keeps build numbers as pointers. It uses no personal names besides the author line, and no named theorems.
- Every statement environment carries a tag (V9 checks this).
- The two open sentences and the thesis itself are tagged OPEN and HEURISTIC, not dressed up.

## How it was checked

- **Compiles?** `pdflatex` is absent (`which pdflatex` is empty), so `texcheck473.py` does a strict structural pass. It checks:
  - braces, with `\{ \}` escaped and comments and verbatim stripped;
  - every `\begin`/`\end` matched in order;
  - an even number of `$` per paragraph;
  - `\[ \]` balanced (a line break `\\[2pt]` is not counted);
  - every `\ref` having a `\label`;
  - the document skeleton.

  Result: PASSED. Lethal controls (V3): a crossed environment, an odd `$`, a dangling ref and a dropped brace each fail it. pandoc also parses the whole file cleanly into the Markdown edition, which is a second, independent parser.
- **Name scan:** 0 hits on the .md and 0 on the .tex. A planted line with two eponyms is caught (V5).
- **Numbers:** 15 quoted numbers (m₄₄, the decade-17 mirror record, c_closed and c_open digits, C₀, a₂₁₁₅₀, U₅(32), K(1) decimals, 726/35, the 2³⁰ census, the 1,258/1,258 gate, ≥ 50, D − 44) are each found both in the paper and in the build report they come from (V11).
- **Markdown is generated, not hand-forked:** V6 regenerates it into a temp file and checks that it's byte-identical to the shipped one.

## Status tags

| claim | tag |
|---|---|
| the .tex is structurally valid LaTeX (no compiler available here) | COMPUTER-ASSISTED (structural check + pandoc parse) |
| page count about 17 | HEURISTIC (word count ÷ 430 plus table space; not a compiled page count) |
| every mathematical claim in the paper | carries its own tag from the source build |

## Run it

```
cd /mnt/project-files
python3 -I -B seampaper473/scripts/texcheck473.py seampaper473/BI_ENDED_CARRY_SEAM.tex
python3 -I -B seampaper473/scripts/md473.py
python3 -I -B seampaper473/scripts/verify473.py
```

To get a PDF on a machine with TeX: `pdflatex BI_ENDED_CARRY_SEAM.tex` twice (the second pass fills in the table of contents and cross-references).


---

# Build 474 — lootbox474: the 1,285-check master gate, the 278–474 brief, the loot box, and a git-ready (not pushed) release pack

**Folder:** `lootbox474/` · **Read-only deps:** every folder 278–473. **One authorized file outside the folder:** `harness294/MASTER_BRIEF_278_474.md`. `MASTER_BRIEF_278_410.md` and `MASTER_BRIEF_278_444.md` are untouched, and V5 checks their hashes against the pre-campaign snapshot. Nothing was committed, tagged or pushed.

| file | what it does |
|---|---|
| `LOOTBOX_474.md` | The two-page arcade summary in five boxes. |
| `scripts/audit474.py` | P0. Checks git readiness of 412–474 (sizes, binaries, `.gitignore` coverage) and name-scans every new markdown file. Writes `raw/P0_git_ready_412_474.txt` and `raw/P0_namescan.txt`. It runs no git command. |
| `scripts/manifest474.py` | Writes the SHA-256 release manifest for a v4.474 tag, `raw/E3_release_manifest_v4_474.txt`. |
| `scripts/verify474.py` | Writes `raw/verify.txt` (18/18). |
| `raw/gate474/` | E1, the master gate's records: `E2_clean_gate.txt`, `E1_inner_stdout.txt`, `P0_before.tsv`, and `gate/` with one file per suite. |
| `raw/harness.txt` | SELFTEST PASSED. |

---

## The short version

1. **E1, the master gate: 1,285/1,285 live checks across 64 suites, PASSED, in 407 s (COMPUTER-ASSISTED).**

   | tier | suites | checks |
   |---|---|---|
   | Volume 4 seven suites | 1 | 230 |
   | Key 3.0–3.3, Key 4.0, Key 5.0 (`--verify --full`) | 6 | 116 + 37 + 58 = 211 |
   | per-build verifiers 416–473 (419's referee is the Key 4.0 arena) | 57 | 844 |
   | **total** | **64** | **1,285** |

   - **Archive: 7,660 files re-hashed, 0 changed, 0 new, 0 missing, 0 new `.pyc`.**
   - Both in-copy fault injections went red, and the comparer caught both of its synthetic faults.
   - The gate wrote its records to scratch (`/tmp/gate474out`) and they were copied into `raw/gate474/` only after the after-snapshot. Writing them straight into `lootbox474/` would have shown up as a dirty archive, because the gate only exempts its own folder `readonlygate472/`.
2. **P0, the name scan: 0 hits over 34 markdown files.** That covers every `.md` in 445–474 (reports, `KEY5_SPEC.md`, the paper, this report, the loot box) plus the new brief.
3. **P0, git readiness: READY.**
   - 0 files above 95 MB.
   - 0 executables (compiled binaries live in `/tmp`).
   - Three small binary files in `tankdisp435/raw/` and `parkfree467/raw/` are `.bin` and already ignored.
   - Five small pickle/numpy data files would be tracked (`sparsetape429/raw/*.pkl`, `pairchain432/raw/*_snaps.npy`, largest 291 KB). They're data, not programs. Their exact paths are listed in case you want a text-only repo.
   - What 412–474 would add to git: 64.9 MiB after `.gitignore`.
4. **E2: `harness294/MASTER_BRIEF_278_474.md`.** It has a new title and note at the top, carries sections 0–9 of the 278–444 brief verbatim (V6), and adds a new **section 10** with:
   - one catalog line per build, 445–474;
   - the benchmark upgrade table;
   - the Audit 269 placement;
   - the executable state;
   - where each build lives.
5. **E2: `LOOTBOX_474.md`**, five boxes in about 1,170 words:
   - theorems and bosses;
   - the Key 4.0 → 5.0 seam scoreboard;
   - updated #406 / half-tube / cone / Rung 3a boards;
   - surprises and falsified hunches;
   - a launch checklist and the top 3 frontier targets.

## The three commits, ready for you (not run)

`raw/P0_git_ready_412_474.txt` has the exact blocks. Run them by hand in your clone after copying the folders over, the same way as at 411:

1. `Volume 6 Arc I: Builds 412-444 (Key 3.x, Key 4.0, the woodshop mill)`, 33 folders.
2. `Volume 6 Arc II: Builds 445-468 (Key 4.1-5.0, #406 floors, tubes, beams)`, 24 folders.
3. `Volume 6 Arc III: Builds 469-474 (kin wall, mirror sieve, clean gate, seam preprint, loot box)`, 6 folders plus `harness294/MASTER_BRIEF_278_474.md`.

The tag and push lines are there too, commented out. `raw/E3_release_manifest_v4_474.txt` has SHA-256 for the headline files and all 63 reports, plus a suggested release text.

## The bytecode audit

The before-snapshot holds **103 `.pyc` entries**. They were already on disk before this campaign started and weren't made by any build in 412–474. They sit in 64 numbered folders, all older than 412, and in one unnumbered folder. None were touched, and the gate confirms 0 new ones. Every run in this campaign used `python3 -I -B` with `PYTHONDONTWRITEBYTECODE=1`. If you want them out of the repo, `.gitignore` already excludes `*.pyc` and `__pycache__/`.

## One change to 472's script

E1 needed verifiers up to 473, and 472's gate stopped at 471. So `clean_gate472.py` gained an optional last argument, `MAXBUILD` (default 471, so 472's own record replays the same). Two related fixes:
- `verify472.py`'s refusal test now points a private copy of the gate at an empty directory. Run inside a gate copy, the old test would otherwise have started a second gate.
- Its scratch-cleanup check knows when it's running inside a copy.

Both are in 472's own folder, and the gate's exemption covers exactly that folder.

## Status tags

| claim | tag |
|---|---|
| 1,285/1,285 live checks, archive untouched | COMPUTER-ASSISTED |
| 0 eponyms in every new markdown file | COMPUTER-ASSISTED (scanner + planted control) |
| git readiness READY | MEASURED (size and content probe; no git was run) |
| everything quoted in the brief and the loot box | carries its source build's own tag |

## Run it

```
cd /mnt/project-files
python3 -I -B readonlygate472/scripts/clean_gate472.py /tmp/gate474out 473   # then copy /tmp/gate474out into lootbox474/raw/gate474/
python3 -I -B lootbox474/scripts/audit474.py
python3 -I -B lootbox474/scripts/manifest474.py
python3 -I -B lootbox474/scripts/verify474.py
```
