# Build 343: Tilted coin mixing, and the coin-to-coin law under the weight-tilted measure

Folder: `coinmix343/`. Synced from `physpart327/` (scanner, tables), `walshcoin305/` (mirror law, subset-sum residue formula), `cantor89_315/`, `harness294/MASTER_BRIEF_278_329.md`.

Throughout, "the tilted measure" means the brief's `Gibbs` measure: each depth-m node σ of the relay tree carries weight ρ^S₂(r_W(σ)). X_m = 2p₀ − p₃ is the brief's quantity.

## The short version

**1. Your threshold is exactly right and it is a clean lemma (PROVED).** E_tilt[ρ^S₂(c)] = ρ + (1−ρ)p₀ − ρ(1−ρ)p₃, so at ρ = ½ the step ratio is **Z_(m+1)/Z_m = ¾ + (3/8)·X_m**, exactly. That makes ratio < 1 ⟺ X_m < 2/3. If X_m ≤ 2/3 − δ from some m₀ on, then Z_m ≤ Z_(m₀)·(1 − 3δ/8)^(m−m₀), and since a single lightest node already contributes 2^(−s_min), **s_min(m) ≥ (m − m₀)·log₂(1/(1 − 3δ/8)) − log₂ Z_(m₀)**. With Build 293's equivalence, that empties the B₃,₂ relay cell. The identity ratio = ¾ + (3/8)X was checked in exact rationals at every level m ≤ 32 on B₃,₂, the ghost control and B₅,₂: 0 failures.

**2. On B₃,₂ the condition holds at every level measured, with a lot of room (MEASURED, exact counts, m ≤ 32 = 4.3·10⁹ words).** sup over all m ≤ 32 of X_m at ρ = ½ is **0.397** (at m = 8); from m = 16 on, X sits in **0.238–0.260**, averaging 0.2502. The margin to 2/3 is never smaller than 0.27. Even sharper: the "mirror-odd" piece d = p₀ − p₃ (see 4) never exceeds **0.076**, and d < 1/9 alone would be enough. At m = 32 the tilted coin law is (0.2502, 0.2499, 0.2503, 0.2497).

**3. The ghost control sits on the boundary, just as you predicted (PROVED lower side, MEASURED convergence).** On the positive-ghost machine, Z_m(½) ≥ ρ³ forever, and that alone forces the *running average* of X_j to be ≥ 2/3 − (8/3)·ln(Z₁/Z_m)/(m−1) (from ln x ≤ x − 1). Measured: the average over m = 16..31 is **0.684**, and the overshoot above 2/3 is exactly what you'd expect from the cloud's slow growth (Z goes 0.44 → 0.49; average log-ratio +0.006). X itself does *not* converge: it swings 0.57–0.85 level to level. So 2/3 is the sharp boundary *for the average*, not pointwise. One correction to the brief's arithmetic: 2(0.40) − 0.13 is not what you get on the ghost machine, because p₃ there is 0.11–0.16 and p₀ is 0.36–0.48 depending on m; the honest number is the average, 0.684 → 2/3.

**4. The coin at depth m is a deterministic function of 5 bits (PROVED + exhaustively checked), and the whole mixing question collapses to "is z mod 32 balanced inside its mod-4 class?".** c_m is fixed by (z_(m−1) mod 32, which child s, m mod 4): 256 table entries, zero exceptions across 4.3·10⁹ nodes on each machine. For fixed (z mod 4, s), the 8 upper patterns of z mod 32 map **2-to-1 onto the four coins**. So if bits 2–4 of z_(m−1) are balanced under the tilted measure, the next coin is *exactly* uniform. Measured: the tilted law of z_m mod 256 is within total-variation **0.005** of uniform at m = 32 on B₃,₂ (mod 64: 0.003, mod 16: 0.002, mod 4: 0.0004), while on the ghost control the single class z ≡ 7 mod 256 carries **26%** at ρ = ½ and **72%** at ρ = ¼.

**5. The ±1-character covariance (E2): the identity is exact, and the barrier is phase-blindness again, one floor up (PROVED identity, MEASURED barrier).** X_tilt − X_unif = Cov_unif(f/E f, g) with f = ρ^S₂(r), g = 2·𝟙[c=0] − 𝟙[c=3], expanded over letter words {L, L′}^m. The product-of-norms bound needs sqrt(Var(f/Ef))·σ_g ≤ 5/12, but Var(f/Ef) = 2^m Z_m(ρ²)/Z_m(ρ)² − 1 grows exponentially (12 → 29 → 78 at m = 12, 16, 20, about ×1.28 per level), so it dies at once. Even the *phase-blind* sum Σ|F̂(S)Ĝ(S)| is 1.74 on B₃,₂ at m = 20, which is larger than the *actual* covariance on the ghost machine (0.51). So any bound that drops the signs of the character products cannot tell B₃,₂ from the ghost machine. The true covariance on B₃,₂ is −0.004: it's tiny because of sign cancellation across levels, not because any level is small.

**6. Two premise corrections.**
- The unweighted coin counts are **not** (2^(m−2) − 1, 2^(m−2), 2^(m−2), 2^(m−2) + 1). They are (N, M, M, N + 2) with N ≠ M − 1: at m = 20 they are (262185, 262102, 262102, 262187). Build 305 stated it right; the brief's specialisation isn't. What *is* exact is N₃ − N₀ = 2 and N₁ = N₂.
- The ghosts: the *number* −5 has coin (3 − (−5)) mod 4 = 0, but the *node* 8^m − 5 has image 9^m − 5 ≡ 0 mod 4, so its coin is **3**. Checked for m = 1..32 on both ghosts. The brief's second reading is the right one.

---

## P0. Premise checks

### P0.1 The threshold lemma (PROVED)

E_tilt[ρ^S₂(c)] = p₀ + ρ(p₁ + p₂) + ρ²p₃ = p₀ + ρ(1 − p₀ − p₃) + ρ²p₃ = **ρ + (1−ρ)p₀ − ρ(1−ρ)p₃**. Times (1 + ρ) (Build 327's one-step law), the ratio is below 1 exactly when

  **p₀ − ρ·p₃ < (1 − ρ − ρ²) / ((1+ρ)(1−ρ))**,

which reads 2p₀ − p₃ < 2/3 at ρ = ½, p₀ − p₃/3 < 5/8 at ρ = ⅓, and p₀ − p₃/4 < 11/15 at ρ = ¼. The s_min consequence is in the summary. The identity was checked as an exact rational equality at every level (`raw/ANA_*.json`, field `identity_ok` and `exact_match`; 0 failures on B₃,₂, B32P, B₅,₂ at ρ ∈ {½, ⅓, ¼}, m ≤ 32).

A free algebra fact that turns out to matter: **X = ½(p₀ + p₃) + (3/2)(p₀ − p₃) ≤ ½ + (3/2)d**, with d = p₀ − p₃. So **d < 1/9 − ε alone implies X < 2/3 − (3/2)ε**. This holds on every machine.

### P0.2 The numbers

| machine | ρ | X at m = 32 | sup X, m ≥ 16 | sup X, all m ≤ 32 | sup d, m ≥ 12 | verdict |
|---|---|---|---|---|---|---|
| **B₃,₂** | ½ | 0.2507 | 0.260 | **0.397** | 0.023 | below 2/3 everywhere measured |
| B₃,₂ | ¼ | 0.240 | 0.347 | 0.637 (threshold there is 11/15 in Y-form; Y ≤ 0.20) | 0.077 | below |
| **ghost B32P** | ½ | 0.845 | 0.845 | 1.169 | 0.366 | running average 0.684 → 2/3 |
| ghost B32P | ¼ | 1.505 | 1.552 | 1.586 | 0.773 | collapsed onto the ghost |
| B₅,₂ | ½ | 0.250 | 0.275 | 1.057 (m = 4) | 0.045 | below after m = 8 |

The brief's "0.2509 on B₃,₂" is p₀ at m = 26 (327); X itself is ≈ 0.25, i.e. **5/12 below the boundary**, not 0.417 below (2/3 − 1/4 = 5/12 = 0.4167; same number, written two ways).

### P0.3 The ghost machine's boundary (PROVED lower bound, MEASURED approach)

With r_j = Z_(j+1)/Z_j = ¾ + (3/8)X_j and ln r ≤ r − 1:
  (3/8)·Σ_(j=1..m−1)(X_j − 2/3) ≥ ln(Z_m/Z₁).
On B32P, Z_m ≥ 1/8, so the running average of X is ≥ 2/3 − O(1/m). Checked at m = 8, 16, 24, 32 (`raw/E1_second.json`): average 0.708 / 0.708 / 0.700 / 0.696 against proved floors 0.685 / 0.697 / 0.693 / 0.689. On B₃,₂ the same identity gives floors far below (0.11 at m = 32) and the average sits at 0.18 including transients, 0.250 for m ≥ 16.

**Is 2/3 "the exact sharp phase boundary"?** Yes in this precise sense: any machine whose Z_m(½) stays bounded away from 0 and ∞ has running-average X → 2/3; any machine with Z_m(½) → 0 exponentially has running average bounded below 2/3. Pointwise, no: B32P's X swings 0.57–0.85 and never settles.

---

## E1. The coin-to-coin law (m ≤ 32, exact integer histograms)

**Engine.** `scripts/coinmix343.c` extends 327's scanner: unsigned 128-bit images mod 2^128 (each step consumes 3 bits, so ≥ 32 exact bits remain at m = 32; we need 11), OpenMP over depth-6 subtrees, 3 threads. It records for every node: (weight, coin), (parent coin, child choice s, coin), (parent image mod 32, s, coin), and (own image mod 256). **Sync:** its coin histograms equal 327's `raw/h_*.txt` line for line on all five machines (B₃,₂ to m = 26, B32P, B₅,₂, B₅ to 22, B₅,₃ to 16). 327's B₅,₃ convention stores coin 7 in the "no child" slot; the new engine separates them. Run times: m = 32 in about 65 s per machine.

### E1.1 Transition matrix (ρ = ½, m = 32): P(c_m | c_(m−1))

| from \ to | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| B₃,₂, c = 0 | **0.2503** | 0.2501 | 0.2500 | 0.2496 |
| B₃,₂, c = 1 | 0.2505 | 0.2502 | 0.2505 | 0.2488 |
| B₃,₂, c = 2 | 0.2494 | 0.2491 | 0.2508 | 0.2507 |
| B₃,₂, c = 3 | 0.2504 | 0.2500 | 0.2498 | 0.2497 |
| ghost, c = 0 | **0.569** | 0.059 | 0.280 | 0.092 |
| ghost, c = 2 | 0.300 | 0.068 | 0.562 | 0.070 |

On B₃,₂ the coin has **no one-step memory** to three decimals: P(0 | 0) = 0.2503. On the ghost machine P(0 | 0) = 0.57 at ρ = ½ and **0.79 at ρ = ¼**: that's the fixed point z = 7 (c = 0 → c = 0 forever on the free child). At ρ = ¼ B₃,₂ does show memory (rows deviate up to 0.32), matching 327's "cold coin is biased" finding: the diagonal is heavy (0.24/0.25/0.30/0.31), a mild stickiness, and X stays ≤ 0.35 anyway.

### E1.2 The 5-bit law (PROVED, checked exhaustively)

z_m = (9(z_(m−1) + t·9^(m−1)) + e)/8 with t = c_(m−1) + 4s and e ∈ {5, 9}. Its value mod 4 needs the numerator mod 32, i.e. z_(m−1) mod 32, t mod 32 and 9^(m−1) mod 32 (period 4 in m). So **c_m = F(z_(m−1) mod 32, s, m mod 4)**. Scanner: 256 occupied cells, each with exactly one coin, on all three machines at all depths ≤ 32.

**2-to-1 lemma.** Fix z_(m−1) mod 4 (which fixes c_(m−1)) and s. As the three bits above vary over 8 values, 9·z_(m−1) runs through the 8 residues of its class mod 32, so the numerator mod 32 hits each of {0, 8, 16, 24} exactly twice, i.e. each value of z_m mod 4 twice. Checked: 2-to-1 in every (m mod 4, class, s) cell.

Consequences:
- The child choice s is weighted by ρ^S₂(c+4s), which depends only on the class mod 4. So **the coin at depth m is exactly uniform whenever bits 2–4 of z_(m−1) are balanced inside each mod-4 class under the tilted measure.** That is the precise "finite-memory transition law" you asked for. Its memory is 3 bits deep per step: c_m is a function of z_(m−k) mod 2^(2+3k) and the k child choices.
- **Rung-4 sufficient condition in pattern form (PROVED implication).** p₀(m) ≤ max over cells of the tilted mass of the two upper-bit patterns that feed coin 0. So if no such pair carries ≥ 1/3 of its class's mass, X < 2/3. Measured on B₃,₂ at ρ = ½: the pair mass ranges 0.15–0.35 over m = 10..32 (max **0.348**, just above 1/3). So this crude version is *borderline* and doesn't close it alone; the averaging over cells is doing real work. On the ghost machine it reaches 0.82.

### E1.3 Is z_m mod 4^k equidistributed under the tilt? (ρ = ½)

Total-variation distance from uniform:

| m | mod 4 | mod 16 | mod 64 | mod 256 | heaviest class mod 256 |
|---|---|---|---|---|---|
| B₃,₂ 16 | 0.0073 | 0.019 | 0.068 | 0.126 | 0.0099 |
| B₃,₂ 24 | 0.0032 | 0.0064 | 0.012 | 0.026 | 0.0050 |
| B₃,₂ 32 | **0.0004** | **0.0024** | **0.0031** | **0.0051** | 0.0041 (uniform 0.0039) |
| ghost 32 | 0.311 | 0.414 | 0.507 | 0.664 | **z ≡ 7: 0.261** |
| ghost 32, ρ = ¼ | 0.506 | 0.820 | 0.894 | 0.951 | **z ≡ 7: 0.717** |
| B₅,₂ 32 | 0.0005 | 0.0018 | 0.0039 | 0.0055 | 0.0041 |

Yes: on B₃,₂ the tilted law of z_m mod 256 is flattening, with TV roughly halving every 4 levels from m = 16. B₅,₂ looks the same. The ghost machine spikes on 7, as predicted.

**Free relays carry exactly their residue share (MEASURED).** The residues z that relay k more steps on the free child are exactly 1/4^k of z mod 2^(3k+2) (PROVED by count: 8/32, 16/256, 32/2048, 64/16384). Their tilted mass at m = 32: **0.2502, 0.0623, 0.0156** for k = 1, 2, 3 (uniform: 0.25, 0.0625, 0.0156). The tilt does *not* steer mass toward coasting residues on B₃,₂. On the ghost machine: 0.48, 0.36, 0.26, the coasting cloud.

---

## E2. The ±1-character covariance

### E2.1 The identity (PROVED; exact-integer check)

For any g: E_tilt[g] − E_unif[g] = Cov_unif(f/E f, g), with f = ρ^S₂(r_W). Two lines: E_tilt[g] = E[fg]/E[f], and Cov(f/Ef, g) = E[fg]/E[f] − E[g]. The tilt factors over the 3m bits of r_W as f = ((1+ρ)/2)^(3m)·Π_i(1 + τ(−1)^(r_i)), τ = (1−ρ)/(1+ρ) (= 1/3 at ρ = ½). But r_W is a *carry-scrambled* function of the letters (Build 305: r_W = (8^m − 5 + Σσ_j A_(m,j)) mod 8^m), so in letter coordinates f is spread over all levels. Covariance from the ±1-character transform matched the exact-integer covariance to 1e−12 in all 18 runs (`raw/E2.txt`).

### E2.2 Where the mass sits (B₃,₂, ρ = ½, m = 20)

| level |S| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| tilt L² | 0.43 | 0.98 | 2.20 | 2.96 | 5.12 | 7.22 | 9.94 | 11.41 | 11.29 | 9.81 |
| coin L² | 0.000 | 0.000 | 0.001 | 0.000 | 0.025 | 0.007 | 0.225 | 0.027 | **0.485** | 0.023 |
| covariance | −0.0001 | 0.0000 | −0.0002 | 0.0000 | +0.0029 | −0.0017 | −0.0008 | −0.0009 | −0.0021 | +0.0009 |

- The tilt has L² mass 77.9 spread like a random function, peaking near level m/2.
- The coin's mass sits on **odd** levels (7, 9, 11, …). That's the mirror (E2.4).
- The per-level covariances are tiny and of both signs; their total is −0.004.

### E2.3 The barrier (MEASURED, with a proved growth mechanism)

| machine, m (ρ = ½) | true cov | product-of-norms bound | levelwise version | phase-blind Σ|F̂Ĝ| | room needed |
|---|---|---|---|---|---|
| B₃,₂, 12 | +0.015 | 3.81 | 3.10 | 1.17 | 0.4145 |
| B₃,₂, 16 | +0.011 | 5.88 | 4.76 | 1.56 | 0.4170 |
| B₃,₂, 20 | −0.004 | 9.62 | 7.70 | 1.74 | 0.4166 |
| ghost, 20 | **+0.508** | 355 | 294 | 86.8 | — |
| B₅,₂, 20 | +0.004 | 11.0 | 10.4 | 1.72 | 0.4167 |

- **Product-of-norms dies exponentially.** Var(f/Ef) = 2^m·Z_m(ρ²)/Z_m(ρ)² − 1. At the uniform-coin rates this grows like (2·(125/256)/(27/32)²)^m = 1.372^m; measured 1.28^m (Z_m(¼) decays a bit faster than its uniform rate). The coin's variance is fixed (≈ 1.19). So the bound passes 5/12 by m ≈ 3 and never comes back.
- **Phase-blind dies too, and more instructively.** Σ|F̂(S)Ĝ(S)| on B₃,₂ grows slowly (1.17 → 1.56 → 1.74) but is already 4× the room, and it **exceeds the ghost machine's real covariance (0.51)**. A bound of the form "sum of |tilt coefficient| × |coin coefficient|" therefore can't separate a ghostless machine from a ghosted one. That's Build 315's phase-blindness wall (entry 41) reappearing at the covariance level: the decay lives in the *signs* of the cross-products.
- **This is also the right reading of the zero-desert lemma.** The tilt and the coin are each "big", their overlap is small only by cancellation; any argument that bounds the overlap by sizes alone is looking at prefix-by-prefix information, which 327 proved can't close it.

### E2.4 The mirror split: the sharpest clean lemma

**Mirror weight reflection (PROVED; checked on every word at m = 12 and 16, 0 mismatches).** Build 305's mirror y ↦ −14 − y complements the word and sends the coin c ↦ 3 − c (except the two ghost words). On residues it sends r ↦ 8^m − 14 − r (or 2·8^m − 14 − r for the few r > 8^m − 14), so

  **S₂(r_mirror) = 3m − S₂(r + 13) = 3m − 3 − S₂(r) + κ(r)**, κ(r) = number of carries in r + 13.

The mirror reflects weight around 3m/2. A light word's mirror is heavy.

**Split (PROVED, algebra plus the mirror).** g = ½·𝟙[c ∈ {0,3}] + (3/2)·(𝟙[c=0] − 𝟙[c=3]). The first term is mirror-even (lives on even levels), the second mirror-odd (odd levels), which is why the coin's L² sits on odd levels. Under the tilt:

  X = ½q + (3/2)d,  q = p₀ + p₃,  d = p₀ − p₃,

and **d·Z_m = Σ over coin-0 words σ of [ρ^S₂(r_σ) − ρ^(3m − 3 − S₂(r_σ) + κ(r_σ))]** (ghost words aside): d is exactly the weight asymmetry between the coin-0 words and their mirrors.

Since q ≤ 1, **d ≤ 1/9 − ε ⟹ X ≤ 2/3 − (3/2)ε ⟹ s_min(m) ≥ αm − C.** Measured at ρ = ½: sup over all m ≤ 32 of d is **0.076** on B₃,₂ (0.023 for m ≥ 12, 0.0005 at m = 32); **0.37** on the ghost machine.

**Open target (the cleanest form this build can give).** Show that, under the weight-tilted measure at ρ = ½, coin-0 words and their mirrors carry weights balanced to within 1/9 of Z_m:

  Σ_(c(σ)=0) [2^(−S₂(r_σ)) − 2^(−(3m − 3 − S₂(r_σ) + κ(r_σ)))] ≤ (1/9 − ε)·Z_m(½).

It holds with d ≤ 0.076 at every level measured, it fails on the ghost machine, and it needs no mixing rate at all, only a fixed constant. It is OPEN.

---

## Controls (`raw/CTRL.txt`, plus E1 tables)

| control | what happens | verdict |
|---|---|---|
| **Positive ghost B32P** | X swings 0.57–0.85, running average 0.684 → 2/3 from above (proved floor holds); P(0 \| 0) = 0.57 / 0.79; z ≡ 7 mod 256 carries 26% / 72%; d = 0.37 ≫ 1/9 | **caught** at every level |
| **B₅** (b = 2) | threshold form p₀ < 1/3; measured p₀ = 0.4999, ratio 1.1249 (9/8) | threshold correctly **fails** (supercritical) |
| **B₅,₂** | no integer mirror; X = 0.2499, z mod 256 TV 0.0055, coin memoryless | same physics as B₃,₂ |
| **B₅,₃** (b = 4, coins 0..7) | ratio identity exact; coin ≈ uniform on 8 by m = 20 (ratio 0.6321 vs 81/128) | consistent |
| **Negative ghosts −5, −9** | node 8^m − g has image 9^m − g ≡ 0 mod 4, coin 3, for m = 1..32 (64 of 64) | they pay the expensive coin; invisible to Z |
| **Halving wire** | empty tree; 0 = (1 + ρ)·0 | silent |
| **`blindspot_harness.py --selftest`** | SELFTEST PASSED | pass |

---

## Status ledger and Audit 269 placement

| finding | status | Audit 269 class | breaks the wall? |
|---|---|---|---|
| Ratio = ¾ + (3/8)(2p₀ − p₃); threshold 2/3 (and its ρ-general form) | PROVED (exact on m ≤ 32) | A | No |
| sup X ≤ 2/3 − δ ⟹ s_min ≥ log₂(1/(1 − 3δ/8))·m − C | PROVED implication; hypothesis OPEN | A / CONDITIONAL | would clear Rung 4 |
| X ≤ ½ + (3/2)d, so d < 1/9 suffices | PROVED | A | — |
| B₃,₂: sup X = 0.397 (all m ≤ 32), 0.238–0.260 for m ≥ 16; sup d = 0.076 | MEASURED (exact counts, 4.3·10⁹ words) | C / D | No |
| Ghost machine: running average of X ≥ 2/3 − O(1/m) | PROVED | A | — |
| Ghost machine: average → 2/3 (0.684 at m ≤ 31), not pointwise | MEASURED | C | — |
| c_m = F(z_(m−1) mod 32, s, m mod 4), 2-to-1 on upper bits | PROVED + exhaustive check | A | No |
| Balanced bits 2–4 of z ⟹ exactly uniform next coin | PROVED | A | No |
| Tilted z mod 256 TV 0.005 at m = 32; coin memoryless at ρ = ½ | MEASURED | C | No |
| Free relays of length k: 4^−k of residues, tilted mass 4^−k | PROVED (count) / MEASURED (mass) | A / C | No |
| Covariance identity and character expansion | PROVED | A | No |
| Product-of-norms and phase-blind covariance bounds can't separate B₃,₂ from the ghost | MEASURED (growth mechanism PROVED) | A (meta no-go on a tool class) | No |
| Mirror weight reflection S₂(r′) = 3m − S₂(r + 13) | PROVED + checked m = 12, 16 | A | No |
| Mirror-odd balance d ≤ 1/9 − ε | OPEN | — | would clear Rung 4 |
| Brief's unweighted counts (2^(m−2) ± 1) | corrected: (N, M, M, N + 2), N₃ − N₀ = 2 | — | — |

### Standing benchmarks (unchanged this build except the relay partition-function line)

| benchmark | standing |
|---|---|
| Rung 3a character-sum rate | 0.897791 per trit PROVED (339); block-bound measurement 0.894 (342) |
| Relay partition function | exact one-step law (327); **ratio = ¾ + (3/8)(2p₀ − p₃), threshold 2/3; B₃,₂ sup 0.397 at m ≤ 32; mirror-odd target d < 1/9 (343)** |
| B₃,₂ relay weight floor | weight ≤ 49 ⇒ ≤ 78 long steps (319); s_min → ∞ ⟺ no infinite positive relay (293) |
| #406 floors | weight ≥ 18 (325), co-weight ≤ D − 9 (324), cyclotomic tail W ≥ 40 (341) |
| **Wall break** | **No.** The empty cell is still empty. |

---

## What I'd build next

The 5-bit law says the whole question is about how balanced three bits of the image are under the tilt, and the mirror says only the odd half of the coin matters. Those two fit together: the next build could push the 2-to-1 law one level deeper (coin at m from z_(m−2) mod 256 and two child choices) and ask whether the mirror-odd part of *that* finite map is contracting under the tilt, so that the 1/9 target becomes a statement about a fixed finite matrix plus a small error, rather than about all of z.

## Files

- `scripts/coinmix343.c`: scanner (HIST and WORDS modes)
- `scripts/ana343.py`: exact rational analysis per machine and ρ → `raw/ANA_*.json`, `raw/E1_tables.txt`
- `scripts/ana2_343.py`: running averages, transitions, 5-bit law, pattern mass, free relays → `raw/E1_second.json`, `raw/E1_second.txt`
- `scripts/e2_343.py`: covariance identity, character expansion, mirror checks → `raw/E2.txt`, `raw/E2.json`
- `raw/E2_mirror_split.txt`: d and q per machine
- `scripts/ctrl343.py`: controls → `raw/CTRL.txt`
- `raw/H_*.txt`: the exact histograms (B₃,₂, B32P, B₅,₂ to m = 32; B₅ to 28; B₅,₃ to 20)
