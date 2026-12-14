# Build 388: why sparse cores looked like they survive the half tube better, and far-bit steering to K = 150

Folder: `halfsteer388/` (`scripts/`, `raw/`, this file).

**Synced from disk:** `sparsehalf387/build387.md` and `scripts/sparsehalf387.c` (the exact H_max(K) to K = 22, nodes(K), the coin edge 11.949); `skewgibbs355/build355.md`, `scripts/skewgibbs355.py` and `raw/E1h.txt` (the Z_m(ρ) table and the rates 1.142 / 1.039 / 0.994 / 0.927); `halftube334/build334.md` and `scripts/champ334.py` (the cell rules, used here as the independent re-checker); the 345 steerer (`steer345.py`, the snapshot trick); and `harness294/MASTER_BRIEF_278_376.md`, which was the newest brief on disk.

---

## The short version

1. **Your one-step law is right, and the proof really is four lines (PROVED; 0 failures).** The key fact is the one you pointed at: in the half-open tube the bottom of every cell is pinned at 0, so digit 0 is legal at every node. That makes every node one of three kinds: both digits legal, only 0 legal with the free child giving 0, or only 0 legal with the paid child giving 0. Summing weights gives Z_{m+1}/Z_m = α(1 + ρ) + (1 − α)[ρ + (1 − ρ)q] exactly. I checked it as a **polynomial identity in ρ** at every depth m = 1..59, as 168 exact rational checks at six values of ρ, and by brute-force simulation of every odd r < 2¹⁴.

2. **The free child is the integer itself, and that turns q into a death meter (PROVED).** The free child of the node (r, m) is r again, one digit deeper. So a "forced, z odd" node is exactly an integer dying at that depth. That gives a second exact form, Z_{m+1} = (Z_m − deaths) + ρ·(births), and a summed identity that connects your partition function straight to 387's tree: **Σ_m Z_m(ρ) = Σ_K ρᴷ·nodes(K).**

3. **The 355 bias is real, but it's a constant prefactor, not a rate (MEASURED to m = 60, 5.7·10¹⁰ nodes).** I counted every class exactly to depth 60. Over m = 10..28, the window 355 used, the ρ = 1/4 rate is 0.9942 against 0.9375. Your **α channel carries most of it** (×1.049, against ×1.011 for the parity channel q). Over m = 28..59 both channels relax: α → 0.504, q → 0.502, and the rate drops to **0.9405 against 0.9375**. At ρ = 1 they are 0.5000 and 0.5000 to four places from m = 32 on.

4. **The whole surplus is one number: nodes(K) = 1.4802 × the independent-bit count (MEASURED, flat from K = 15 to 22).** The independent-bit model has exactly 4·3^(K−1) nodes of weight K. 387's exact counts divided by that read 0.75, 0.75, 1.00, 1.43, 1.47, and then **1.4802 flat to four places from K = 15 through K = 22**. The bias is a head start that weights 3–5 give the tree. After that, every new bit is a fair coin.

5. **So ρ_c = 1/3, the same as independent bits (CONDITIONAL on 387's growth ratio 3).** With nodes(K) ≈ 1.48·4·3^(K−1), the sum Σ_m Z_m(ρ) converges for every ρ < 1/3. So **Z_m(1/4) → 0**, and the "flat Z(1/4)" was the prefactor working its way through. The measured rate at ρ = 1/3 over m = 48..60 is 1.0012.

6. **Far-bit steering matches the exact ladder and certifies H_max(K) ≥ L_half(K) to K = 150 (COMPUTER-ASSISTED).** The snapshot beam reproduces all 22 of 387's exact H_max values from W = 1024. At W = 65,536 it reaches **L_half(150) = 1724**. All 1,200 witnesses from eight runs were re-run through 334's own engine, with **0 failures**.

7. **The slope climbs with beam width toward the coin edge (MEASURED).** Over K = 30..150 the slope is 10.53, 10.79, 11.15, 11.13, 11.32 and **11.61 steps per bit** for W = 64 … 65,536, against the edge 1/c\* = 11.949. Since (α, q) → (1/2, 1/2), the "tail-cooled" edge from P0 is the same 11.949.

---

## P0. The one-step law (`scripts/halfcount388.c`, `scripts/p0_388.py`, `raw/P0.txt`, `raw/P0_counts_m60.txt`)

### Setup, in the cell language

I used 334's half-open cell rules, the same ones 387 ran. A node is (r, m): r odd, r < 2ᵐ, and the first m skew digits of r legal. It carries two numbers:
- z = k_m(r), the integer r's own transducer value after m steps;
- the cell top B, with the cell [0, B/D) and D = 2^(m+1).

The bottom A is always 0, because ε = 0 keeps it at max(0, 0) and ε = 1 gives max(−D, 0) = 0. That's the whole reason digit 0 is always legal: A′ = 0 < B′ whenever B′ > 0, and ε = 0 gives B′ = min(3B, D) > 0. Digit 1 is legal iff 3B > D, which means the cell's relative height x = B/D is above 1/3.

The children are r + b·2ᵐ, with b = 0 free and b = 1 paid (weight +1). By the template lemma, the child's k at step m is z + b·3ᵐ, so its digit is ε = (z + b) mod 2 (3ᵐ is odd). **The free child's digit is z mod 2, and the paid child's digit is the other one.**

### The proof (PROVED)

Split the depth-m nodes by what the cell allows:
- **P1 (both digits legal), share α.** Both children live and contribute ρ^S₂(r)·(1 + ρ), whatever z's parity is.
- **E (only 0 legal, z even).** The free child gives 0 and lives; the paid child gives 1 and dies. The contribution is ρ^S₂(r)·1.
- **O (only 0 legal, z odd).** The free child gives 1 and dies; the paid child gives 0 and lives. The contribution is ρ^S₂(r)·ρ.

Every node at depth m + 1 has exactly one parent. So Z_{m+1} = (1 + ρ)P1 + E + ρO. Dividing by Z_m = P1 + E + O, with α = P1/Z_m and q = E/(E + O), gives

  **Z_{m+1}/Z_m = α(1 + ρ) + (1 − α)[ρ + (1 − ρ)q].**

Your sanity line is right too: at α = q = 1/2 this is (3/4)(1 + ρ), which is 9/8, 1 and 15/16 at ρ = 1/2, 1/3 and 1/4.

### The free child is the integer (PROVED)

This is the piece I'd underline. The free child of (r, m) is r itself, now at depth m + 1. So:
- an **O-node is exactly an integer dying**: r's own next digit is 1, and 1 is illegal there, so T(r) − 1 = m;
- a paid child is a **birth**: the new integer r + 2ᵐ with top bit m.

That gives the continuation/birth form **Z_{m+1} = (Z_m − O_m) + ρ(P1_m + O_m)**. In words, the old integers that survive, plus the new integers that are born alive. A birth is alive exactly when its parent node was P1 or O. Summing over all depths, each odd integer r contributes ρ^S₂(r) once for every depth in (topbit(r), T(r) − 1], so

  **Σ_m Z_m(ρ) = Σ_K ρᴷ·nodes(K),**

where nodes(K) is 387's node count. I checked this directly: the depth sums of my class counts equal 387's nodes(K) = 3, 9, 36, 154, 477 for K ≤ 5, the weights whose whole tree sits above depth 60.

### Checks (all exact integers or rationals)

| Check | Result |
|---|---|
| C cell engine vs a separate Python tree that uses the tail-sum rule (no cells), every (m, w, class) count, m ≤ 22 | 0 mismatches |
| #odd(m) vs 355's E1h column, m ≤ 28 | identical (1, 1, 2, 3, 4, 6, … 44,063) |
| Polynomial identity Z_{m+1} = (1 + ρ)P1 + E + ρO, coefficient by coefficient, m = 1..59 | 0 failures |
| Exact rational ratio law at ρ ∈ {1, 1/2, 1/3, 1/4, 1/8, 1/16}, m = 1..28 | 168 checks, 0 failures |
| Continuation/birth form at ρ = 1/4, m = 1..59 | 0 failures |
| Brute force: every odd r < 2¹⁴ simulated directly, classes read off the two children, m ≤ 12, six ρ (`raw/CTRL.txt`) | 72 checks, 0 failures |

The C engine walks all 5.7·10¹⁰ nodes to m = 60 (1.9·10¹⁰ at depth 60 alone) in 128 s on 4 threads. The state fits in 128 bits to m = 70.

### Where the 0.994 came from: α or q? (MEASURED)

Per-step factors were split into an α part and a q part, taking the symmetric average of both orders, then geometric means over a window (`raw/P0.txt`):

| ρ | window | measured | independent | mean α | mean q | α part | q part |
|---|---|---|---|---|---|---|---|
| 1/2 | 10..28 | 1.1419 | 1.1250 | 0.519 | 0.510 | ×1.0128 | ×1.0023 |
| 1/2 | 28..59 | 1.1249 | 1.1250 | 0.500 | 0.499 | ×1.0001 | ×0.9998 |
| 1/3 | 10..28 | 1.0395 | 1.0000 | 0.548 | 0.522 | ×1.0319 | ×1.0073 |
| 1/3 | 28..59 | 1.0008 | 1.0000 | 0.502 | 0.499 | ×1.0013 | ×0.9995 |
| **1/4** | **10..28** | **0.9942** | **0.9375** | **0.574** | **0.527** | **×1.0488** | **×1.0111** |
| **1/4** | **28..59** | **0.9405** | **0.9375** | **0.504** | **0.502** | **×1.0026** | **×1.0006** |
| 1/8 | 10..28 | 0.9267 | 0.8438 | 0.629 | 0.537 | ×1.0813 | ×1.0157 |
| 1/8 | 28..59 | 0.8538 | 0.8438 | 0.509 | 0.525 | ×1.0032 | ×1.0087 |

So in the 355 window your **tail-cooling channel (α > 1/2) carries about 80% of the gap**, and the parity channel about 20%. Your guess α ≈ 0.59 was close: the window mean is 0.574. But both channels fade as m grows. By m ≈ 30 the ρ = 1/4 rate is within 0.3% of 15/16. The parity story (z ≡ 0 vs 2 mod 4 after a 0 digit) is real arithmetic, but in bulk it averages out: the window means of q over m = 28..59 are within 0.003 of 1/2 at every ρ ≥ 1/4, even though single depths still swing at ρ = 1/4 (q = 0.35 at m = 32, 0.64 at m = 36) because few low-weight nodes carry the weight there.

### The mechanism: small weights are "roomy", large weights are fair (MEASURED + HEURISTIC)

So why does the window 10..28 see α > 1/2? Pool the nodes by weight (`raw/P0_weightpools.txt`, exact DFS):

| K | nodes | α | α given last digit 0 | α given last digit 1 | mean room x = B/D |
|---|---|---|---|---|---|
| 1 | 3 | 0.333 | 1.000 | 0 | 0.229 |
| 2 | 9 | 0.333 | 0.429 | 0 | 0.300 |
| 3 | 36 | **0.667** | **0.923** | 0 | **0.388** |
| 4 | 154 | **0.591** | **0.910** | 0 | **0.351** |
| 5 | 477 | 0.482 | 0.740 | 0 | 0.314 |
| 6 | 1,409 | 0.509 | 0.756 | 0 | 0.324 |
| 8 | 13,017 | 0.505 | 0.756 | 0 | 0.324 |

Two exact facts frame it:
- **After a 1 digit, 1 is never legal (PROVED).** x′ = (3x − 1)/2 ≤ 1/4 < 1/3. That's the "no 11" rule in cell language, and it's why α given last digit 1 is 0 in every row.
- **After a 0 digit, 1 is legal about 3/4 of the time in bulk.** This settles at 0.756 from K = 6 on.

The **weight-3 and weight-4 populations are hot**. Their cells have more room (x̄ 0.39 against 0.32), and after a 0 digit they accept 1 about 92% of the time. Here's the heuristic reason. A weight-3 node at depth m exists only if a 3-bit integer has survived that long on its own free path. Every forced node on that path was a coin flip for its life. So the long-lived few are the ones whose cells stayed roomy, and that selection tilts toward α-rich paths. For large K the births keep refilling the pool with typical cells, and the tilt is gone.

At ρ = 1/4 and m ≤ 28, the ρ-weighted mass sits at weight ≈ m·ρ/(1 + ρ) ≤ 5.6. **That is exactly the hot band.** As m grows, the dominant weight moves into the fair zone. So the 355 window measured the hot band, not the asymptotic coin.

### The prefactor, made exact (MEASURED, flat to four places)

The independent-bit model's node count is exact: Σ_m ρ(3(1 + ρ)/4)^(m−1) = 4ρ/(1 − 3ρ), so nodes_ind(K) = 4·3^(K−1). Against 387's exact counts:

| K | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 15 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nodes(K) / 4·3^(K−1) | 0.750 | 0.750 | 1.000 | 1.426 | 1.472 | 1.450 | 1.488 | 1.479 | 1.483 | **1.4802** | **1.4802** | **1.4802** | **1.4802** |

The ratio locks at **1.4802** from K = 15 on. The same thing shows up in the depth profile. N[m][w] / N_ind[m][w] at fixed c = w/m is roughly constant in m: about 1.9–2.0 at c = 0.2 for m = 20, 30, 40, 50, 60, and about 0.33–0.39 at c = 0.7. That's a reshaped profile with the **same exponential rate**.

### ρ_c and the decay of Z_m(1/4)

- **PROVED:** Σ_m Z_m(ρ) = Σ_K ρᴷ·nodes(K).
- **MEASURED (387):** nodes(K)/nodes(K − 1) → 3.000, and nodes(K) = 1.4802·4·3^(K−1) for 15 ≤ K ≤ 22.
- **CONDITIONAL on that growth holding for every K:** Σ_m Z_m(ρ) < ∞ for ρ < 1/3, so **Z_m(1/4) → 0**, and the critical point is **ρ_c = 1/3**, the same as for independent bits.

Measured per-step rates over m = 48..60 match: 0.9425 (ρ = 1/4), 0.9771 (0.30), 0.9915 (0.32), **1.0012 (1/3)**, 1.0061 (0.34). Build 355's "just below 1/3" was the prefactor in transit.

**Small ρ is a different regime (HEURISTIC, OPEN).** Below ρ_f = c\*/(1 − c\*) = 0.0913 the sum should freeze onto the sparse frontier s_min(m) ≈ c\*·m, giving a rate ρ^(c\*) instead of (3/4)(1 + ρ). This holds if the true count exponent equals the independent one for c ≥ c\* and is −∞ below. At m ≤ 60 the measured small-ρ rates are still above both predictions (0.835 at ρ = 1/16 against 0.793), because the frontier holds only a handful of nodes. Closing this needs deeper counts.

### The B₃,₂ contrast (`raw/CTRL.txt`)

On the B₃,₂ relay tree the free child is legal iff z_m ≡ 3 or 7 mod 8, two classes out of eight. Its ρ-weighted share is 0.24–0.28 at ρ = 1 for m ≤ 12, and swings between 0.19 and 0.40 at ρ = 1/4, because few nodes carry the weight there. On the half tube the matching share is α + (1 − α)q, which tends to **3/4**. Both machines end up with fair coins in bulk. The half tube's 355 surplus and B₃,₂'s ρ = 1/4 swings are both small-population effects at low weight.

---

## E1. Far-bit beam steering (`scripts/halfsteer388.py`, `scripts/analyze388.py`, `raw/E1_W*.txt`, `raw/E1s_W*.txt`, `raw/E1_analysis.txt`)

### The engine

A beam member is an odd x of weight K with its top bit tb, its cell depth T and one snapshot: the exact (k, B) after tb + 1 steps. Its children are x + 2ᵃ for a ∈ [tb + 1, T − 1]. A child with a ≥ T dies exactly when x does, so those are never useful.

Each child starts from the parent's state at step a with k ← k + 3ᵃ and the same cell. This is the template lemma, the half-tube twin of 345's snapshot trick. The parent is advanced one step at a time from its snapshot, so no member is ever replayed from step 0.

The children of all members are pooled, duplicates removed, and the top W by T kept (ties go to the smaller integer). A second score, "slack", adds (T − 1 − tb)/2 to reward room for far bits. In effect this is 387's exact tree cut to W members per weight.

### Benchmark against the exact ladder (COMPUTER-ASSISTED)

| W (score) | exact H_max hit, K = 1..22 | worst shortfall |
|---|---|---|
| 64 (T) | 15 / 22 | 19 steps (K = 22: 234 vs 253) |
| 256 (T) | 21 / 22 | 1 step (K = 13: 133 vs 134) |
| **1024 (T)** | **22 / 22** | 0 |
| 4096, 16384, 65536 (T) | 22 / 22 | 0 |
| 1024, 4096 (slack) | 22 / 22 | 0 |

So a beam of 1,024 already finds every exhaustive champion that 387 needed 9.3·10¹⁰ nodes to certify, in 0.2 s.

### K = 150 (COMPUTER-ASSISTED)

Every witness of every run, 8 runs × 150 weights = **1,200 integers**, was certified three ways:
- odd, with popcount exactly K;
- cell depth recomputed by **334's own `run(k0, closed=False)`**, an independent code path (0 failures);
- for the W = 1024 witnesses with K ≤ 40, recomputed a third time by the cell-free tail-sum rule (0 failures).

Best certified lower bounds, max over all runs (`raw/E1_analysis.txt`):

| K | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 | 110 | 120 | 130 | 140 | 150 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H_max(K) ≥ | 114 | 222 | 336 | 442 | 559 | 683 | 797 | 926 | 1024 | 1134 | 1256 | 1382 | 1492 | 1607 | **1724** |

Every row from K = 1 to 150 is in the raw file. The K = 150 witness from W = 65,536 has bits 0, 2, 4, 5, 24, 37, 61, 70, 75, 90, …, 1652, 1696 (all listed in `raw/E1_W65536.txt`).

**Stem coalescence (MEASURED).** Every witness with K ≥ 6, in every run, starts with 387's stem {0, 2, 4, 5, 24, 37}. In the W = 65,536 run the K = 100 and K = 150 witnesses share their first 53 bits. The beam keeps converging on a common ancestor, as a selected branching population should.

### Slope against width (MEASURED; extrapolation HEURISTIC)

| W | slope, K = 30..150 | slope, K = 75..150 | L(150) |
|---|---|---|---|
| 64 | 10.531 | 10.619 | 1568 |
| 256 | 10.794 | 10.865 | 1613 |
| 1024 | 11.147 | 11.180 | 1660 |
| 4096 | 11.130 | 11.065 | 1674 |
| 16384 | 11.315 | 11.229 | 1702 |
| **65536** | **11.608** | **11.600** | **1724** |

For reference, the exact ladder (387, K ≤ 22) runs at 11.73 steps per bit, and the coin edge is **1/c\* = 11.949**, where H₂(c\*) = log₂(4/3).

**Why the edge is 11.949.** In the node tree, each node has on average 3/4 free children (same weight) and 3/4 paid children (weight +1). That's the P0 law at α = q = 1/2, and P0 shows the real tree has exactly those coins in bulk. So the deepest node of weight ≤ K sits near depth K/c\*, where the count of weight-cm nodes, C(m, cm)(3/4)ᵐ, stops growing.

A finite beam loses speed to finite-population effects. The fit slope(W) = v − C/(ln W)² gives v = 11.55. W = 65,536 already beats that, so the fit form isn't adequate at these widths. The honest statement is **the beam speed climbs monotonically (up to noise) with W, has reached 11.61, and is consistent with approaching 11.949 from below.**

---

## E2. Cross-instance price table and MASTER_BRIEF

### Sparse-weight price table (steps per bit of input weight)

| Machine | coin edge (first-moment) | measured | source |
|---|---|---|---|
| B₃,₂ pure relay, s_min(m) | 1.92 steps per bit (c_step = 0.52186) | exact front to m = 86 | prior builds (quoted in the brief), 370 |
| B₃,₂ full excursion, e_min(m) | 5.44 returns per bit (c_e\* = 0.18383) | — | prior builds (quoted in the brief) |
| **3/2 half tube, odd cores** | **11.949** (H₂(c\*) = log₂(4/3)) | **11.73 exact (K ≤ 22, 387); 11.61 beam (K = 30..150, 388)** | 387, 388 |
| 3x+1 full excursion | 178.15 | 151.5 beam slope; Emax(150) ≥ 22,153 | 374 |

The four machines share one shape. Each price is a **first-moment edge**: the weight density c where the entropy of placing cm bits among m slots exactly pays for the machine's survival loss per step. Writing h for the binary entropy, the half tube pays log₂(4/3) per step, so h(c\*) = log₂(4/3). 381 found the same shape on the 3x+1 cone, with loss 1 − h(log₃2). The half tube is the only one where the measured and exact values sit within 2–3% of the edge, and P0 explains why: its coins are fair in bulk, with no persistent tilt to drag the speed.

### Verifiers (all passed)

| Verifier | Result |
|---|---|
| `harness294/blindspot_harness.py --selftest` | **32 / 32**, SELFTEST PASSED |
| `xray322/universal_seam.py --verify` | **45 / 45**, VERIFY PASSED (2.6 s) |
| `skewspec356/scripts/skew_adic.py --verify` | **35 / 35**, VERIFY PASSED (1.6 s) |

That's 112 of 112 checks (`raw/CTRL_harness_selftest.txt`, `raw/CTRL_universal_seam_verify.txt`, `raw/CTRL_skew_adic_verify.txt`). All three were run with bytecode writing off, so nothing was dropped into other builds' folders.

### MASTER_BRIEF

I wrote a new **`harness294/MASTER_BRIEF_278_388.md`** (166 KB) and left `MASTER_BRIEF_278_376.md` untouched. The new file:
- retitles the document to Builds 278–388;
- adds bullets for 377–388 after the 376 bullet;
- adds 11 benchmark rows (377 … 388) and moves the wall line to "still no, after 388";
- adds closing paragraphs for 371–376 and 377–388, and a section 7 with Audit 269 placement and folders for 377–388.

It was produced by `scripts/mb388.py` and is **name-scan clean**.

---

## Controls (`scripts/ctrl388.py`, `raw/CTRL.txt`)

| Control | Expectation | Result |
|---|---|---|
| **C2 critical odd relay** (every odd u stays odd) | the beam's K = 2 life is infinite | seed 1 and all 299 children 1 + 2ᵃ hit the 300-step cap: the steerer reports only what the rule allows |
| **Even 2ᴮ** | T(2ᴮ) = B + T(3ᴮ), weight 1 rides free zeros | B = 0..200, 500, 1000: 0 failures (for example, T(2¹⁰⁰⁰) = 1004) |
| **B₃,₂ uniform coin** | free-child share ≈ 1/4 | 0.24–0.28 at ρ = 1 (m ≤ 12); small-population swings at ρ = 1/4 |
| **Exact identity** | one-step law by direct simulation | 72 / 72 (odd r < 2¹⁴, six ρ, m ≤ 12) |
| **Cross-engine** | C cells = tail-sum tree | 0 mismatches, m ≤ 22, every class and weight |
| **Witness re-check** | 334 engine | 1,200 / 1,200 |
| **Verifiers** | 32 + 45 + 35 | 112 / 112 |

---

## Status ledger

| Claim | Tag |
|---|---|
| One-step law Z_{m+1}/Z_m = α(1 + ρ) + (1 − α)[ρ + (1 − ρ)q] for every m and ρ | **PROVED** (+ 0 failures, polynomial to m = 59) |
| Digit 0 always legal; after a 1, digit 1 is illegal (x′ ≤ 1/4) | **PROVED** |
| O-nodes are integer deaths; Z_{m+1} = (Z_m − O) + ρ(P1 + O) | **PROVED** |
| Σ_m Z_m(ρ) = Σ_K ρᴷ nodes(K) | **PROVED** (+ checked K ≤ 5) |
| Class counts N[m][w][class] to m = 60 | **COMPUTER-ASSISTED** |
| (α_m, q_m) → (1/2, 1/2); the 355 gap is ×1.049 α, ×1.011 q in m = 10..28, and ×1.003 / ×1.001 in 28..59 | **MEASURED** |
| nodes(K) = 1.4802·4·3^(K−1), flat for K = 15..22 | **MEASURED** (from 387's exact counts) |
| Small-weight pools are roomy because of survivor selection | **HEURISTIC** |
| Z_m(1/4) → 0 and ρ_c = 1/3 | **CONDITIONAL** on nodes(K) = O(3ᴷ) for every K |
| Frozen-edge rate ρ^(c\*) below ρ = 0.0913 | **HEURISTIC / OPEN** |
| Beam = exact H_max for K ≤ 22 at W ≥ 1024 | **COMPUTER-ASSISTED** |
| H_max(K) ≥ L_half(K) for K ≤ 150; H_max(150) ≥ 1724 | **COMPUTER-ASSISTED** (1,200 witnesses, two engines) |
| Beam slope 11.61 at W = 65,536, climbing toward 11.949 | **MEASURED**; limit **HEURISTIC** |
| Whether every H_max(K) is finite (equivalently, no eternal integer cell) | **OPEN** |

## Audit 269 table (Build 388)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | the one-step law, the death/birth form, the summed identity Σ_m Z_m = Σ_K ρᴷ nodes(K), "no 11" in cell language (PROVED) |
| **B** (heights and size) | lower bounds only: H_max(K) ≥ L_half(K) for K ≤ 150 (sparse integers of size up to 2¹⁶⁹⁷ that live 1,724 steps). No new upper bounds. |
| **C** (statistics) | fair coins in bulk, (α, q) → 1/2; the bias is a prefactor 1.4802; ρ_c = 1/3 (CONDITIONAL); beam slopes against the 11.949 edge |
| **D** (finite window) | exact class counts to m = 60 (5.7·10¹⁰ nodes); 1,200 certified witnesses |
| **Closure axis** | C2: the same beam on the critical relay never closes; the half tube's closing comes only from the 3/4 survival, which P0 now shows is a fair coin at every scale we can see |
| **Empty cell** | **Still empty.** An eternal integer cell needs some weight K\* with H_max(K\*) = ∞. 387 rules out K\* ≤ 22. 388 shows the weight distribution has no hidden tilt that would favour sparse survivors at large scale. The obstruction is exactly the coin edge: a survivor must carry about one bit per 12 steps. |

## Standing benchmarks after 388

| Benchmark | Before | Now |
|---|---|---|
| Half-tube weight rate at ρ = 1/4 | 0.994 (m = 10..28, 355) | **0.9405 (m = 28..59)**, against 15/16 |
| Half-tube ρ_c | "just below 1/3" (355) | **1/3** (CONDITIONAL), rate 1.0012 at m = 48..60 |
| Half-tube node prefactor | — | **1.4802 × 4·3^(K−1)** |
| H_max(K), certified lower bounds | exact to K = 22 (387) | **≥ L_half(K) to K = 150; H_max(150) ≥ 1724** |
| Half-tube steering slope | 11.73 (exact, K ≤ 22) | **11.61 (beam, K = 30..150)**, edge 11.949 |

## What I'd weld next

- **Exact K = 23–26 with the beam as an oracle.** The beam at W = 1024 already lands on every exact champion. Seeding 387's engine with the beam's L_half(K) as a pruning floor (depth ≥ L − c) could push the exhaustive ladder several rungs further for the same node budget.
- **The 1.4802 constant from first principles.** It's a fixed number set by weights ≤ 5, and it ought to come out of a finite transfer computation over the first few cells. The ratio flattens at K ≈ 12, so a small cell-state matrix should reproduce it to four places.
- **The frozen edge.** Push the class counts to m ≈ 80 with a weight cap (only w ≤ 0.15m matters there) to see whether small-ρ rates settle on ρ^(c\*).
- **A smarter beam.** Rank by T plus the expected number of descendants (a one-step lookahead through the snapshot) instead of by T alone. The W-scan suggests the missing 0.3 steps per bit is selection noise, not structure.

---

## Files

| File | What it does |
|---|---|
| `scripts/halfcount388.c` | Exact class counts N[m][w][class] on the odd-core residue tree, 128-bit state, OpenMP. `halfcount 60 22` |
| `scripts/p0_388.py` | Cross-check against a tail-sum tree; polynomial, rational and birth/death identities; α and q tables; gap attribution; rate curve; summed identity |
| `scripts/weightpools388.py` | Node pools by weight; profile against independent bits; frozen-edge comparison |
| `scripts/halfsteer388.py` | The snapshot beam. `halfsteer388.py W KTOP {T, slack} OUT` |
| `scripts/analyze388.py` | Benchmark, certification (334 engine + tail-sum rule), best bounds, slopes, width fit |
| `scripts/ctrl388.py` | C2, even 2ᴮ, B₃,₂ contrast, brute-force identity |
| `scripts/mb388.py` | Writes `harness294/MASTER_BRIEF_278_388.md` from the 376 brief |
| `raw/P0.txt`, `raw/P0_weightpools.txt`, `raw/P0_counts_m60.txt` | P0 outputs and the full exact count table |
| `raw/E1_W{64,256,1024,4096,16384,65536}.txt`, `raw/E1s_W{1024,4096}.txt` | Every beam run, with witness bit lists for every K |
| `raw/E1_analysis.txt` | Benchmark, certification, bounds, slopes |
| `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`, `raw/CTRL_universal_seam_verify.txt`, `raw/CTRL_skew_adic_verify.txt` | Controls and verifiers |
