# Build 369: the ridge has an address. Splitting β by where its ridge root sits beats 0.89276 on 94% of the board, and the last 6% is exactly where μ = 2 can live

Folder: `thetacouple369/` (`scripts/`, `raw/`, this file).

**Scripts:**

| Script | What it does |
|---|---|
| `tsup339.c` | 339's rigorous cell engine for T_n(μ), copied unchanged. Compiled with OpenMP; the per-μ dumps are `raw/T6_dump_N64.txt` and `raw/T8_dump_N64.txt`. |
| `p0_defect369.py` | Groups the rigorous per-μ bounds by ridge depth d(μ) = v₃(μ² − 4). |
| `p0_shell369.py`, `p0_class369.py` | Exact V_m, split by base shells and by the ridge-root class of β. |
| `e1_class369.py` | The class-split chain (the theorem). |
| `quad369.py`, `quadall369.py` | The quadratic-fiber scans at m = 3k. |
| `pinfft369.py` | 339's all-α pinned-pool engine, plus moments of the cross part. |
| `ivcheck369.py` | Interval enclosures of the new argmax cells. |
| `ctrl369.py` | Controls. |
| `lib339.py`, `certify339.py`, `prune339.py` | Copied from 339 for the shared helpers. |

**Synced:** `fibercancel339/` (`build339.md` and all scripts), `postnikov301/build301.md` (Step 1, where β comes from), `darkunits326/`, and the 339 sync of `harness294/`.

---

## Bottom line

1. **The μ-freezing premise is right, and it is a theorem about the route, not about the truth (P0.1, PROVED).**
   - On the numbers ≡ 1 mod 3, squaring and fourth powers are one-to-one mod 3^r. That's because that group has odd order 3^(r−1).
   - So for each unit β there is exactly **one** class ρ_r(β) mod 3^r (≡ 1 mod 3) with β·a⁻² ≡ ±2. I call it the *ridge root*.
   - A base a sits on the ridge to depth r exactly when a ≡ ρ_r mod 3^r.
   - Any recursion whose fiber reads μ mod 3^n with n fixed charges every descendant of the ridge cylinder the full ridge fiber T_n(2). So its rate can't go below T_n(2)^(1/n) ≥ 3.18809, which is 0.89276 per trit. The ceiling lives exactly on the β whose ridge root keeps landing in the {0,1}-digit set.

2. **Where the ridge actually is (P0.2, COMPUTER-ASSISTED, m = 4…16).** The maximizing β never has a ridge base at all. At every m from 4 to 10, all 2^(j−1) bases of the argmax β sit at ridge depth exactly 1. Its ridge root falls out of the {0,1}-digit set at the second trit (root ≡ 7 mod 9). The adversary isn't pinning μ = 2. It is avoiding it.

3. **New proved rates on almost all of the board (E1, PROVED with rigorous cell numerics plus interval cross-check).** Let ℓ(β) be the last trit at which the ridge root ρ_r(β) still lies in C_r. Then every base has ridge depth at most ℓ(β), so its 8-trit fiber is capped by the best μ of that depth.
   - The class is fixed by β mod 3⁸, so it is inherited down the recursion, and the chain V^ℓ_m ≤ T₈[≤ℓ]·V^ℓ_(m−8) closes on its own.
   - The results, for every s ≥ 16 and every primitive h whose β lies in the class:

     | class | share of β mod 3⁸ | bound | per trit |
     |---|---|---|---|
     | **ℓ = 1** | 33.3 % | **M_s ≤ 0.4107 · 0.783489^⌊s/2⌋** | **0.885149** |
     | **ℓ ≤ 6** | 91.2 % | **M_s ≤ 0.4089 · 0.783921^⌊s/2⌋** | **0.885393** |
     | **ℓ ≤ 7** | 94.15 % | **M_s ≤ 0.3667 · 0.794664^⌊s/2⌋** | **0.891439** |

   - All three are below the 0.8927615 ceiling, and also below 339's proved 0.897791.
   - The remaining class **ℓ ≥ 8** (256 of 4374 classes, 5.85 %) is exactly where a μ ≡ ±2 mod 3⁸ base can occur. There the proved rate stays at 339's 0.897791.

4. **That last 6 % is gaining (MEASURED).** The best ℓ ≥ 8 value as a share of the global V_m climbs 0.656, 0.691, 0.737, 0.742, 0.785, 0.798, 0.823, 0.843, 0.875 over m = 8…16. It is still below the off-ridge classes at every m I can compute exactly, but it is closing in. So the honest one-liner is: **0.89276 is beaten unconditionally on 94 % of β, and the global rate is now held up by one explicit family of 256 classes.**

5. **The quadratic fiber is the coupling that kills the ridge (E1, MEASURED).** At m = 3k the inverse picks up the term +3^(2k)·ν·A′², with ν = μ·a⁻¹ a unit.
   - On the ridge μ = 2 at k = 4, that curvature drops the 8-trit fiber sup from 11,920 to at most 7,428 over every realizable ν: a rate of 3.047 against 3.232.
   - Over **all** units μ and every realizable ν at k = 3, the 6-trit sup is 931.6, against 1172.7 linear. That is 0.8839 per trit.
   - It doesn't chain on its own. The quadratic term is present only for base sizes j ∈ [k, 2k), so a chain would need Q at ever larger k. It's the right mechanism, but closing it for all s is OPEN.

6. **Fourth moment of the pinned pool (E2, COMPUTER-ASSISTED, all units α).** The cross part O = E − 12^k/6 has mean exactly 0. Its root-mean-square, relative to the diagonal, *falls*: 0.228, 0.232, 0.204, 0.157, 0.127, 0.092 over k = 2…7, and **0.071 at k = 8** (all 9,565,938 units, 27 min). So the typical cross fluctuation is dying relative to the diagonal. Only the extreme tail grows, and the kurtosis climbs from 2.0 to about 4.1 and then levels off (4.02 at k = 7, 4.11 at k = 8). Read with 339's max table, the 12^k diagonal is the bulk and the max is a thin tail.

**Rung 3a after 369:**
- The global proved rate is still **0.897791** (339).
- New, PROVED: **0.891439 on every β outside the 256 ridge-root classes mod 3⁸**, and **0.885149** on the commonest third.
- The route's ceiling, 0.89276, is now known to live entirely inside those 256 classes.

---

## P0. Premise checks

### P0.1 μ-freezing and the ridge root (PROVED, plus the defect table)

**Lemma A (ridge root).** Let U₁(r) be the units ≡ 1 mod 3, taken mod 3^r. It is a cyclic group of order 3^(r−1), generated by 4. Since gcd(4, 3^(r−1)) = 1, the map x ↦ x⁴ is a bijection on U₁(r), and so is x ↦ x².

For a unit β, β²/4 ≡ 1 mod 3, so there is exactly one ρ_r(β) ∈ U₁(r) with ρ⁴ ≡ β²/4. These roots are compatible: ρ_(r+1) ≡ ρ_r mod 3^r.

**Lemma B (depth).** For a base a ∈ C_j, put μ_a = β·a⁻². Its ridge depth is

d(a) := v₃(μ_a² − 4) = v₃(β² − 4a⁴).

So d(a) ≥ r ⇔ a⁴ ≡ β²/4 mod 3^r ⇔ a ≡ ρ_r(β) mod 3^r, because a ≡ 1 mod 3. In words: **at most one class mod 3^r carries depth ≥ r.**

The brief's version, "β·a⁻² ≡ ±2 has at most one solution a ≡ 1 mod 3", is the same statement. Exactly one of ±β/2 is ≡ 1 mod 3, and it has exactly one square root in U₁.

**Lemma C (freezing).** A ≡ a₀ mod 3^r ⇒ β·A⁻² ≡ β·a₀⁻² mod 3^r. So every descendant of a ridge cylinder stays on the ridge to depth r. With the fiber reading only μ mod 3^n, the bound V_(j+n) ≤ Σ_a |G_j|·T_n(μ_a mod 3^n) gives the ridge cylinder the growth factor T_n(2) at every step. The top eigenvalue of that bound is T_n(2), and T_n(2)^(1/n) decreases to 3.18809. **No fixed-n fiber recursion beats 0.89276 on the β whose ridge root stays in the {0,1}-digit set** (PROVED, meta).

**Defect table (`raw/P0_1_defect_n6_n8.txt`).** These are rigorous per-μ cell bounds, at N = 64, sup over θ, grouped by depth:

| n = 8: depth d | #μ | max T₈(μ) | ratio to ridge | per trit |
|---|---|---|---|---|
| 1 | 2916 | 9305.59 (μ = 1) | 0.775 | **0.88515** |
| 2 | 972 | 7327.34 | 0.610 | 0.87203 |
| 3 | 324 | 7342.35 | 0.612 | 0.87214 |
| 4 | 108 | 7916.35 | 0.659 | 0.87625 |
| 5 | 36 | 8512.86 | 0.709 | 0.88024 |
| 6 | 12 | 9346.68 (μ = 1460) | 0.779 | 0.88539 |
| 7 | 4 | 10421.94 (μ = 2185) | 0.868 | **0.89144** |
| 8 (ridge) | 2 | 12004.60 (μ = 2) | 1 | 0.89935 |

At n = 6 the shape is the same, with ratios 0.819, 0.710, 0.737, 0.787, 0.871 for d = 1…5.

**The penalty is U-shaped in the depth.** It is largest in the middle (d = 2, 3, about 0.61). At d = 1 it costs 0.78. One trit short of the ridge (d = n − 1) costs only 0.87. And the d = 1 penalty *grows* with n: 0.819 at n = 6, 0.775 at n = 8. Every off-ridge row at n = 8 is already below 0.89276.

The argmax cells of the three class maxima (μ = 1, 1460, 2185) are enclosed by mpmath intervals at 9305.58835, 9346.68248 and 10421.94401. Each is at or below the float bound (`raw/IVCHECK369.txt`).

### P0.2 Where V_m's mass sits (`raw/P0_2_shells_4_10.json`, `raw/P0_2_classes_*.json`)

**Shells.** At the maximizing β for m = 4…10, **every base sits at depth exactly 1**, with 100 % of the mass. The ridge root mod 3^n is 7, 16, 16, 43, 43, 205, 205, and none of these are {0,1}-digit classes. The rate V_m^(1/m) is 2.370, 2.465, 2.513, 2.553, 2.571, 2.583, 2.589 (per trit 0.770 → 0.805).

**Classes.** Split all units β by ℓ(β), using β mod 3⁸ (`e1_class369.py` base values; m = 16 from `ctrl369.py`):

| m | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| best ℓ ≥ 8 / best overall | 0.656 | 0.691 | 0.737 | 0.742 | 0.785 | 0.798 | 0.823 | 0.843 | 0.875 |

At every m the overall argmax has ℓ = 1. The classes ℓ = 2…7 sit at 0.5–0.8 of the top.

---

## E1. Beating 0.89276

### E1.1 The class-split chain (PROVED; `raw/E1_class_chain.json`)

**Theorem.** Fix L ≤ 7 and let τ_L = (max over μ of depth ≤ L of T₈(μ))^(1/8), with the depth computed mod 3⁸. For every s ≥ 16 and every primitive h whose Step-1 unit β = β(h) has ℓ(β) ≤ L,

M_s(h) ≤ 2C_L·(τ_L/4)^⌊s/2⌋.

| class | T₈ cap | τ | C | per trit |
|---|---|---|---|---|
| ℓ = 1 | 9305.588363 | 3.133957 | 0.20533 | 0.885149 |
| ℓ ≤ 6 | 9346.682490 | 3.135683 | 0.20443 | 0.885393 |
| ℓ ≤ 7 | 10421.944016 | 3.178656 | 0.18333 | 0.891439 |

*Proof.*
1. Start from 301's Step 1: M_s(h) ≤ 2·Σ_(A∈C_m) |G_m(βA⁻¹)|/4^m, with m = ⌊s/2⌋.
2. For j ≥ 8, the 339 affine fiber (Lemmas 1–2 of 339) gives Σ_(A∈C_(j+8)) |G| = Σ_(a∈C_j) |G_j(βa⁻¹)|·F₈(θ_a; μ_a) ≤ Σ_a |G_j(βa⁻¹)|·T₈(μ_a mod 3⁸).
3. By Lemma B, d(a) ≥ r forces a ≡ ρ_r mod 3^r, and a mod 3^r ∈ C_r, so ρ_r ∈ C_r. Hence d(a) ≤ ℓ(β) ≤ L, and T₈(μ_a) ≤ τ_L⁸.
4. ℓ depends only on β mod 3⁸, so β mod 3^j is in the same class, and V^L_(j+8) ≤ τ_L⁸·V^L_j.
5. The base values V^L_m for m = 8…15 are exact. They come from the discrete-log transform, re-summed directly at each class argmax, with a ×(1 + 10⁻⁷) margin.
6. For m ≥ 24, B_m/τ^m ≤ B_(m−8)/τ^(m−8), so C is the max over m = 8…23. ∎

**Soundness on real data (`raw/CTRL369.txt`, C3).** The exact class maxima at m = 16 are 4,994,072.8 for all three classes, against the chain bounds 17.8 M, 17.9 M and 19.9 M. The step holds with a ratio of 0.25–0.28. On data, the depth lemma (C4) has 0 violations over 300 random β and all 512 bases at j = 10.

**What this does and doesn't say.** It is a per-class theorem. The global sup over h still includes the ℓ ≥ 8 classes, and there the best fixed-n recursion is the ridge (Lemma C). So **the global proved rate stays 0.897791**. What changes is the map: the 0.89276 ceiling is now confined to 256 explicit classes of β mod 3⁸ (5.85 %), and everything else is proved strictly below it.

### E1.2 The quadratic fiber (MEASURED, `raw/E1_quadratic_*.json*`)

At m = 3k, with base a ∈ C_k and top A′ ∈ D_(2k):

βA⁻¹ ≡ βa⁻¹ − 3^k·μ·A′ + 3^(2k)·ν·A′² (mod 3^(3k)), with μ = βa⁻² and ν = βa⁻³ = μ·a⁻¹.

The cubic term vanishes because 3j ≥ j + 2k.

| k (fiber 2k) | linear sup, μ = 2 | quadratic sup, μ = 2, realizable ν | quadratic sup, all μ, realizable ν | per trit (all μ) |
|---|---|---|---|---|
| 2 (4) | 115.34 (rate 3.277) | 87.73 (3.060) | 101.61 (3.175) | 0.8909 |
| 3 (6) | 1172.70 (3.247) | 813.31 (3.055) | **931.57 (3.125)** | **0.8839** |
| 4 (8) | 11919.51 (3.232) | **7427.96 (3.047)** | not scanned | (0.8728 on the ridge) |

These are float grid scans: N = 64, 64, 16 cells per unit θ. They are lower estimates of the sup, so they're MEASURED, not rigorous bounds.

The A′² curvature does what the brief predicted. With ν a unit, the carry ν·A₁² ≡ ±1 mod 3 knocks the balanced-ternary ridge out of lockstep. On μ = 2 it costs 38 % of the fiber at k = 4.

**Why it doesn't close the all-s problem.** In V_(j+2k) the quadratic term 3^(2j)·a⁻³·A′² is nonzero mod 3^(j+2k) only for j < 2k, and the cubic term needs j ≥ k. So the quadratic fiber exists only for j ∈ [k, 2k), which is a finite range of m for each k. A chain to all m needs Q at growing k (k ≈ m/3.5). I didn't find a submultiplicative closure that keeps the curvature. The obvious one, Q_(2k) ≤ T_k·T_k, throws it away. OPEN.

### E1.3 The θ side of the coupling (an observation, HEURISTIC)

On the deep ridge (μ_a ≡ 2 to many trits), θ_a = (βa⁻¹ mod 3^m)/3^j ≡ 2a/3^j mod 1. Since a ∈ C_j has trits in {0, 1}, 2a has trits in {0, 2}. So θ_a mod 1 is a {0, 2}-digit number, never near the ridge shift −½ = …111.₃. The worst fiber needs μ = 2 *and* θ = −½, and the arithmetic of a ↦ (μ_a, θ_a) forbids both at once. That is the coupling the sup over θ throws away. Turning it into a bound needs a θ-restricted fiber sup on the ridge class, which is the natural next step for the last 256 classes.

---

## E2. The pinned pool's fourth moment (`raw/E2_moments_k2_7.jsonl`, `raw/E2_moments_k8.jsonl`)

O_cross(α) = E_k(α) − 12^k/6, over every unit α (339's engine; all ±α pairs):

| k (s) | max E/12^k | mean O/D | rms O/D | kurtosis of O | fraction of α with O > D | time |
|---|---|---|---|---|---|---|
| 2 (5) | 0.22923 | 0 (−2·10⁻¹⁶) | 0.2282 | 2.02 | 0 | <1 s |
| 3 (8) | 0.27670 | 0 | 0.2321 | 3.09 | 0 | <1 s |
| 4 (11) | 0.27767 | 0 | 0.2042 | 2.65 | 0 | <1 s |
| 5 (14) | 0.31872 | 0 | 0.1568 | 3.74 | 0 | <1 s |
| 6 (17) | 0.31789 | 0 | 0.1268 | 3.61 | 0 | 1 s |
| 7 (20) | 0.38537 | 0 | 0.0920 | 4.02 | 5.7·10⁻⁶ | 29 s |
| 8 (23) | 0.35568 | 0 (−6·10⁻¹⁶) | 0.0709 | 4.11 | 8.4·10⁻⁷ | 1622 s |

The max column reproduces 339 (and 326) to every printed digit.

**Reading.**
- The L² size of the cross fluctuation, √M₂(O)/(12^k/6), **falls** by a factor of about 0.77 per level from k = 4.
- The worst-α ratio O/D rises (339: 0.38 → 1.31). Only a 10⁻⁵ sliver of α has O > D at k = 7.

So the 12^k law is carried by the diagonal for the bulk of α. The max is a thin, heavy tail: the kurtosis rises from 2 to 4.

A fourth-moment tail bound of the form #{α : |O| > tD} ≤ M₄/(t⁴D⁴) would need M₄/D⁴ to fall faster than 1/#α to control the max. It doesn't: it falls like rms⁴ times the kurtosis, roughly 0.35 per level against #α growing 9×. So the moment route can't certify the max by itself (MEASURED; the arithmetic is in the jsonl). The 12^k hypothesis stays CONDITIONAL.

---

## Controls (`raw/CTRL369.txt`)

| Control | Result |
|---|---|
| Flat-phase fiber μ = 0 | T_n = 4^n exactly at n = 4, 6, 8, so rate 1.000. The class lemma uses μ_a = βa⁻² being a unit, which is automatic in base 3. PASS |
| Base-4 commensurable | \|M_s^(4)\| = 1.000000 at the 2-adic resonant α (s = 4…10). x ↦ x⁴ on odd residues mod 4^r is 8-to-1, so there is no unique ridge root and the class split has nothing to stand on. PASS |
| Depth lemma on data | 0 violations of d(a) ≤ ℓ(β) (300 random β, j = 10). PASS |
| Chain step on exact data | exact V^L_16 ≤ T₈cap·V^L_8 for all three classes (ratio 0.25–0.28). PASS |
| Interval cross-check | the iv enclosures of the three new argmax cells are below the float bounds. PASS |
| Theorem vs truth (s = 2…16) | inherited: the new bounds use the same Step 1 and the same exact base values. The class maxima at m ≤ 15 are exact. PASS |
| `blindspot_harness.py --selftest` | SELFTEST PASSED (run this session) |

---

## Status ledger

| Statement | Tag |
|---|---|
| x ↦ x², x⁴ bijective on U₁(r); unique ridge root ρ_r(β); depth ≥ r ⇔ a ≡ ρ_r | PROVED |
| μ-freezing; no fixed-n fiber recursion beats T_n(2)^(1/n) on ridge-root classes | PROVED (meta) |
| Defect table T₈ by depth (U-shaped penalty) | COMPUTER-ASSISTED (rigorous cells + iv) |
| The argmax β has every base at depth 1 (m = 4…10) | COMPUTER-ASSISTED |
| **ℓ ≤ 7 classes: 0.891439 per trit; ℓ ≤ 6: 0.885393; ℓ = 1: 0.885149** | **PROVED** (computer-assisted rigorous numerics) |
| Global rate | unchanged at 0.897791 (339); the 0.89276 ceiling lives on the 256 ℓ ≥ 8 classes |
| The ℓ ≥ 8 share of V_m climbs 0.656 → 0.875 (m = 8…16) | MEASURED |
| Quadratic fiber kills the ridge (0.8839 per trit at n = 6, all μ) | MEASURED |
| Closing the quadratic coupling for all s | OPEN |
| θ_a has {0, 2} digits on the deep ridge, so it avoids −½ | PROVED (one line); its use as a bound is OPEN |
| rms O/D falls 0.23 → 0.07 (k = 2…8); mean O = 0 | COMPUTER-ASSISTED / PROVED (mean) |
| 12^k hypothesis ⇒ 0.8491 | CONDITIONAL (unchanged) |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Ridge-root lemma and depth lemma | PROVED | A (digit-level algebra) | — | No |
| Fixed-fiber No-Go on ridge classes | PROVED | C (meta) | — | No |
| Class-split rates 0.8851 / 0.8854 / 0.8914 | PROVED | C | — | No |
| Global Rung 3a rate | 0.897791 (unchanged) | C | — | No |
| Quadratic fiber, θ-coupling | MEASURED / HEURISTIC | C | finite window | No |
| Pinned-pool moments | COMPUTER-ASSISTED | C | finite window | No |

## Rung 3a benchmarks after 369

- **Global proved:** 0.897791 (339).
- **Proved off the ridge-root family (94.15 % of β mod 3⁸):** **0.891439**. On the largest third: **0.885149**.
- **Route ceiling 0.89276:** confined to 256 classes of β mod 3⁸.
- **Truth:** about 0.805 at m = 10, still creeping up.

## Where this points

The whole remaining gap is one family, the β whose ridge root stays in the {0,1}-digit set to 8 trits. On that family two couplings are proved to exist:
1. the A′² curvature at m = 3k;
2. the {0, 2}-digit θ.

The measured fiber with the curvature switched on is already at 3.047 on the ridge at n = 8.

So the next build should run the chain *only* on the 256 classes, with a fiber that keeps one of those couplings. The θ version looks more tractable: restrict the θ-sup to the cells that 2a/3^j can actually hit. That is a finite, rigorous cell computation, and if it lands below 3.18809 at n = 8 or 10, the global rate drops below 0.89276 outright.
