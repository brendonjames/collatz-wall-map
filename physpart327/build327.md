# Build 327: The partition function in physical carry space. The coin forgets the weight, the cloud carries the mass, and no fixed look-ahead can close it

Folder: `physpart327/`.
- `scripts/gibbs327.c` is the exact relay-tree scanner. It uses int128 images and has three modes:
  - HIST: counts n[m][w][c];
  - MK: max M_k;
  - DESERT: free-desert census.
- It covers five machines: B₃,₂ ("B32"), the positive-ghost control ("B32P", (9y − 7)/8), B₅,₂ ("B52"), B₅ and B₅,₃ ("B53", Build 307's long relay).
- `scripts/physpart327.py` does the exact identity check with Fractions, plus the Gibbs tables.
- `scripts/desert327.py` handles the zero-desert witnesses.
- `scripts/controls327.py` covers the ghosts and the halving wire.
- `scripts/mkbrief327.py` is the master-brief patcher.
- Raw output is in `raw/`:
  - P0.txt, E1_gibbs.txt, E1_MK.txt, E1_desert.txt, CTRL.txt, E2_selftests.txt;
  - the histogram files h_*.txt, mk_*.txt and desert_*.txt.

Everything dynamic is exact:
- Integer trees in int128, with overflow margins checked: 9²⁶, 25²⁴ and 125¹⁶·15·125 all fit.
- The identity is checked with rational arithmetic.
- Floats appear only in the printed tables of ratios and entropies.

---

## The short version

**1. Your one-step law is right, and it's exact (PROVED, then checked with 0 failures on five machines).**
- Every node in the relay tree has exactly two children. Their appended octal digits are c and c + 4, where c = (3 − z_m) mod 4 is the coin.
- So the two children together carry ρ^S₂(c) + ρ^(S₂(c)+1) = (1 + ρ)·ρ^S₂(c).
- Summing over the level gives Z_(m+1)(ρ) = (1 + ρ)·Σ_σ ρ^(S₂(r_W(σ)) + S₂(c_m(σ))).
- The step ratio is (1 + ρ) times the Gibbs average of ρ^S₂(c). That is the whole law: one line, no approximation.

**2. At ρ = ½ the Gibbs-weighted coin is uniform (MEASURED to m = 26, which is 6.7·10⁷ words).**
- The low-weight words do *not* tilt the next coin toward the free one. At m = 26 the coin law is (0.2509, 0.2502, 0.2498, 0.2491).
- E[ρ^S₂(c)] = 0.5632, against 9/16 = 0.5625.
- The step ratio averages 0.8428 over m = 10…26 and 0.8446 over m = 14…26, against 27/32 = 0.84375.
- Z_m/(27/32)ᵐ sits at 0.141 from m = 12 to m = 26. That is your reading exactly: Build 315's constant isn't a coincidence of a few lucky paths, it is the coin forgetting the past.

**3. The mass is a bulk cloud, not a rogue path (MEASURED).**
- The Gibbs entropy at ρ = ½ grows linearly: e^H = 1.5·10⁶ effective paths at m = 26, or about 1.73 per step.
- The positive-ghost control behaves completely differently:
  - Z_m(½) holds near 0.45 and the step ratio sits near 1.
  - At ρ = ½ the cloud stalls at e^H ≈ 87, with the per-step rate falling (1.19 at m = 26). The lone ghost path r = 7 carries 27% of everything.
  - Cool to ρ = ¼ and the control collapses: the ghost carries 73%, e^H ≈ 2.5 and falling, and p(0) ≈ 0.73.
- So your contrast is right, with one correction on the premise. At ρ = ½ the ghost doesn't take 100% of the measure: p₀ hovers at 0.36–0.45, not 1, because the ghost's own low-weight neighbourhood shares the weight. It is a *cloud that stops growing*, and it only shrinks to a near point mass when you cool it.

**4. The fixed-k zero-desert lemma is PROVED.** For every fixed horizon k and every ρ ∈ (0, 1), sup_m max_σ M_k(σ; ρ) ≥ 1.
- At k = 1 it is trivial: every node with coin c = 0 has a free child, so max_σ M_1 = 1 + ρ at every depth. That is exactly what the scanner shows: 1.500, 1.250 and 1.600 at ρ = ½, ¼ and 0.6, for every m.
- For general k, Build 300's steered slice N = 2^(3m+2) − 9 is a depth-(m+1) node whose own integer relays ℓ − 1 more steps at zero cost, and steering makes ℓ as large as you like.
- **No bounded-look-ahead worst-case contraction can prove Z_m → 0.** The decay is an averaging effect, and a proof has to average.

**5. Something new at ρ = ¼: cooling *does* bias the coin (MEASURED).**
- On B₃,₂ at ρ = ¼ the coin law never settles to uniform. It swings between, say, (0.14, 0.29, 0.39, 0.18) at m = 13 and (0.24, 0.31, 0.22, 0.23) at m = 23.
- The step ratio averages 0.457–0.465 against the uniform-coin value 125/256 = 0.488.
- So Z/DC drifts *down*, by about 5–6% per step (0.0057 at m = 12, 0.0025 at m = 26).
- That direction is the good one: cooler words pay more. But it means "the coin forgets the weight" is a warm-measure fact, not a law at every temperature.

**6. E2 is done.**
- `harness294/MASTER_BRIEF_278_327.md` is written (362 lines; the 50-build campaign, with catalog entries 51 and 52 added).
- `blindspot_harness.py --selftest` → **SELFTEST PASSED**.
- `universal_seam.py --verify` → **VERIFY PASSED: 30 of 30 checks**.
- `BLINDSPOT_CHALLENGE.md` is resynced to Build 327, because the #406 floors moved:
  - weight ≥ 18 (325);
  - co-weight ≤ D − 9 (324);
  - R = 4 is down to one ghost equation (324).
- Rung 3a didn't move (0.925936, confirmed in 326). The old copy is saved as `raw/BLINDSPOT_CHALLENGE_pre327.md`.

---

## P0. Premise checks

### P0.1 The one-step law (PROVED)

Take a node σ at depth m, with residue r = r_W(σ) < 8ᵐ and exact image z = R^m(r). Its children are r + t·8ᵐ for the t ∈ {0…7} with z + t·9ᵐ ≡ 3 mod 4. Since 9ᵐ ≡ 1 mod 4, that condition reads t ≡ 3 − z mod 4. So the admissible t are exactly c and c + 4, with c = (3 − z) mod 4 ∈ {0, 1, 2, 3}.

Because c < 4, S₂(c + 4) = S₂(c) + 1, and so:

  ρ^S₂(r + c·8ᵐ) + ρ^S₂(r + (c+4)·8ᵐ) = ρ^S₂(r)·(1 + ρ)·ρ^S₂(c).

Sum over the level:

  **Z_(m+1)(ρ) = (1 + ρ)·Σ_σ ρ^(S₂(r_W σ) + S₂(c_m σ)),  so  Z_(m+1)/Z_m = (1 + ρ)·E_Gibbs[ρ^S₂(c)].** ∎

The same two-line proof works on every machine in the gauntlet. Only b (bits per step) and the coin range change:

| machine | step | b | children | coin range | uniform-coin ratio at ρ = ½ |
|---|---|---|---|---|---|
| B₃,₂ | (9y+5)/8, (9y+9)/8 while y ≡ 3 mod 4 | 3 | c, c+4 | 0…3 | (3/2)(9/16) = 27/32 |
| positive ghost | (9y+5)/8, (9y−7)/8 | 3 | c, c+4 | 0…3 | 27/32 (if the coin were uniform) |
| B₅,₂ | (25y+5)/8, (25y+1)/8 | 3 | c, c+4 | 0…3 | 27/32 |
| B₅ | (5y+1)/4, (5y+3)/4 while y odd | 2 | c, c+2 | 0, 1 | (3/2)(3/4) = 9/8 |
| B₅,₃ long | (125y+39)/16, (125y+47)/16 while three odd (5z+1)/2 steps | 4 | c, c+8 | 0…7 | 2(3/4)⁴ = 81/128 |

The exact check (`raw/P0.txt`) uses rational arithmetic at ρ ∈ {½, ¼, ⅓} over every level. It found **0 failures** on all five machines: B₃,₂ and the ghost control to m = 26, B₅,₂ to 24, B₅ to 28 and B₅,₃ to 16. The B₅,₃ machine was checked against Build 307's capped map on [−5000, 200000) before use. Its long class is y ≡ 5 mod 8 (residues 5 and 13 mod 16).

### P0.2 What the premise got right and where it slipped

| brief says | what's true | status |
|---|---|---|
| Uniform coin ⇒ step ratio (1/4)(1+ρ)³ = 27/32 at ρ = ½ | yes: (1+ρ)·¼(1 + 2ρ + ρ²) = (1+ρ)³/4 | PROVED (arithmetic) |
| Z_m(½)/(27/32)ᵐ → 0.1408 constant forces the ratio → 27/32 and the Gibbs average of ρ^S₂(c) → 9/16 | yes, and measured directly: 0.5632 at m = 26 | MEASURED |
| Positive ghost: p_m(0) → 1, ratio → 1 | **The ratio is right** (≈ 1.0; Z_m(½) ≈ 0.45–0.49). **p(0) → 1 is wrong at ρ = ½**: p(0) stays at 0.36–0.45, and the ghost path carries 26–28%. It *is* nearly right at ρ = ¼: p(0) ≈ 0.73, ghost share 0.73. | MEASURED |
| Z_m(½) ≥ 1/8 on the ghost control | yes: the path r = 7, 7·(8⁰), … has weight 3 forever, so Z_m ≥ ρ³ | PROVED |
| The k-step lemma follows from Build 300 | yes, but the node is at depth m + 1, not m, and its desert is ℓ − 1, not ℓ (see E1.1) | PROVED |

---

## E1.2 The Gibbs coin law and the bulk cloud (MEASURED, exact counts)

How the table works:
- The scanner records, for every depth m, the exact count of nodes with weight w and coin c.
- Everything below is a finite sum over those integers.
- **H** is the Shannon entropy of the Gibbs measure, H = ln Z − ⟨w⟩ ln ρ. **e^H** is the effective number of paths carrying Z.

### B₃,₂ at ρ = ½

| m | Z_m | Z_(m+1)/Z_m | Z_m/(27/32)ᵐ | Gibbs coin law (p₀, p₁, p₂, p₃) | E[ρ^S₂(c)] | e^H | (e^H)^(1/m) | s_min |
|---|---|---|---|---|---|---|---|---|
| 4 | 8.79e−2 | 0.875 | 0.173 | (0.289, 0.289, 0.178, 0.244) | 0.583 | 11 | 1.82 | 6 |
| 8 | 3.55e−2 | 0.825 | 0.138 | (0.226, 0.247, 0.277, 0.251) | 0.550 | 110 | 1.80 | 9 |
| 12 | 1.81e−2 | 0.850 | 0.139 | (0.244, 0.265, 0.271, 0.221) | 0.567 | 877 | 1.76 | 11 |
| 16 | 9.30e−3 | 0.848 | 0.141 | (0.253, 0.247, 0.255, 0.245) | 0.565 | 7,692 | 1.75 | 14 |
| 20 | 4.71e−3 | 0.842 | 0.141 | (0.247, 0.252, 0.252, 0.249) | 0.561 | 64,840 | 1.74 | 17 |
| 22 | 3.36e−3 | 0.845 | 0.141 | (0.251, 0.251, 0.251, 0.248) | 0.563 | 1.84e5 | 1.73 | 18 |
| 24 | 2.40e−3 | 0.845 | 0.141 | (0.252, 0.247, 0.251, 0.250) | 0.564 | 5.19e5 | 1.73 | 19 |
| 26 | 1.71e−3 | — | 0.141 | (0.251, 0.250, 0.250, 0.249) | 0.563 | 1.50e6 | 1.728 | 20 |

How to read it:
- From m ≈ 16 on, the coin law is uniform to within about ±0.005. That is the size of the level-to-level noise, which shrinks as m grows: the largest deviation from ¼ is 0.009 at m = 20 and 0.0035 at m = 23.
- The Gibbs measure leans hard toward low weight: ⟨w⟩/m = 1.14 bits per step against 1.5 for uniform words. Even so, it cannot see the next coin.
- Think of it this way. The coin is (3 − z_m) mod 4, which reads two bits of the image z_m = R^m(r). The weight is a sum over r's *own* digits. The image's low bits are a scrambled function of all of r: each step multiplies by 9 and divides by 8, which mixes every digit into the low end. So "having few one-bits" and "what z_m is mod 4" behave like independent things. That is the physical-space face of Build 305's mirror law, and it survives the exponential tilt.
- The entropy rate e^(H/m) ≈ 1.73 is not 2 (the uniform tree), because the tilt does concentrate on lighter words. But it is still exponential. The weight is spread over millions of paths, so no single seed carries Z.

**ρ = ¼ (colder) is a different story:**

| m | Z_m | ratio | Z_m/DC | coin law | E[ρ^S₂(c)] | e^H | (e^H)^(1/m) |
|---|---|---|---|---|---|---|---|
| 12 | 1.05e−6 | 0.465 | 0.0057 | (0.191, 0.424, 0.271, 0.114) | 0.372 | 62 | 1.41 |
| 16 | 3.99e−8 | 0.437 | 0.0038 | (0.214, 0.208, 0.256, 0.322) | 0.350 | 347 | 1.44 |
| 20 | 1.67e−9 | 0.500 | 0.0028 | (0.257, 0.259, 0.256, 0.229) | 0.400 | 1,423 | 1.44 |
| 24 | 1.04e−10 | 0.458 | 0.0031 | (0.217, 0.193, 0.344, 0.246) | 0.366 | 1,855 | 1.37 |
| 26 | 2.02e−11 | — | 0.0025 | (0.243, 0.285, 0.235, 0.238) | 0.387 | 4,664 | 1.38 |

Here DC = (125/256)ᵐ. At this temperature the Gibbs measure is a few thousand paths near the bottom shell:
- Z_26 is about 22 copies of ρ^s_min = 4⁻²⁰.
- The coin is visibly biased toward the *expensive* side: E[ρ^S₂(c)] averages about 0.37, below the uniform 0.3906.
- Z/DC sinks about 6% per step (geometric mean of the ratio 0.457 over m = 10…26).

The heuristic reading (HEURISTIC): as ρ → 0 the ratio becomes ρ^(Δs_min). That is controlled by how s_min climbs (about 0.77 per step here), not by the coin law. ρ = ¼ is already partway into that frozen regime. So the "uniform coin" fact belongs to the warm phase. It is the warm phase that Build 315's conditional uses, since its bounded ratio is needed at one ρ.

### The gauntlet side by side (ρ = ½, deepest level)

| machine | depth | Z_m | ratio (late) | Z/DC | coin law | e^H, per step | s_min | verdict |
|---|---|---|---|---|---|---|---|---|
| **B₃,₂** | 26 | 1.71e−3 | 0.844 (27/32) | 0.141 | uniform on 4 | 1.5e6, 1.73 | 20 | decays, bulk cloud |
| B₅,₂ | 24 | 2.72e−3 | 0.843 (27/32) | 0.161 | uniform on 4 | 5.6e5, 1.735 | 19 | same physics as B₃,₂ (same b, same coin) |
| B₅ | 28 | 9.92 | 1.125 (9/8) | 0.367 | uniform on 2 | 1.1e7, 1.787 | 9 | **grows**: DC > 1, as it must for a supercritical relay |
| B₅,₃ long | 16 | 1.95e−4 | 0.63–0.65 (81/128) | 0.29 | ≈ uniform on 8 (0.10–0.14 each) | 4.2e3, 1.69 | 19 | decays, bulk cloud |
| **positive ghost** | 26 | 0.454 | ≈ 1.0 | 37.7 and climbing | biased, p₀ ≈ 0.36–0.45 | 87, 1.19 ↓ | 3 | **stalls**: one ghost path plus a cloud that stops growing |

The meter separates the cases correctly:
- On all four honest machines the coin is uniform under the Gibbs measure, and Z/DC is flat.
  - B₅ grows only because its DC rate 9/8 is above 1. Each B₅ step reads 2 bits for one relay letter, so a 2-letter tree at cost ½ per bit is supercritical. Its ratio still matches DC exactly, so the coin is still uniform.
- On the ghost machine Z/DC blows up like (32/27)ᵐ, and the entropy rate dies.

### The ghost control in detail (ρ = ½ and ¼)

| m | Z_m(½) | ghost share ρ³/Z (½) | e^H (½) | Z_m(¼) | ghost share (¼) | e^H (¼) | p₀ (¼) |
|---|---|---|---|---|---|---|---|
| 6 | 0.399 | 0.313 | 13.7 | — | 0.684 | — | — |
| 10 | 0.408 | 0.307 | 28.5 | — | 0.725 | — | — |
| 14 | 0.442 | 0.283 | 43.3 | — | 0.700 | — | — |
| 18 | 0.447 | 0.280 | 63.3 | — | 0.728 | — | — |
| 22 | 0.487 | 0.257 | 71.4 | 0.0226 | 0.691 | 3.0 | 0.737 |
| 26 | 0.454 | 0.275 | 86.6 | 0.0215 | 0.728 | 2.5 | 0.731 |

At ρ = ½ the cloud around the ghost still grows, but sub-exponentially: the per-step rate falls from 1.89 to 1.19. At ρ = ¼ it has collapsed. That is the "single rogue path" picture you predicted, and it is what Z looks like when there *is* an infinite cheap relay.

---

## E1.1 The fixed-k zero-desert obstruction lemma (PROVED)

**Setup.** For a node σ at depth m, M_k(σ; ρ) = Σ over depth-(m+k) descendants τ of ρ^(S₂(r_W(στ)) − S₂(r_W(σ))). If max_σ M_k < 1 held at some (k, ρ) for all large m, then Z_(m+k) ≤ μ·Z_m with μ < 1, and Z_m → 0.

**Lemma.** For every k ≥ 1 and every ρ ∈ (0, 1): sup_m max_σ M_k(σ; ρ) ≥ 1. In fact, at k = 1 we have max_σ M_1 = 1 + ρ at every depth m ≥ 2.

**Proof.**
1. *Free paths.* Let σ be a node at depth j with integer r = r_W(σ), and suppose the integer r itself keeps relaying for d more steps beyond j. Then at each of those steps t = 0 is admissible, because the image z of r + 0 is r's own image. So the child r + 0·8^j = r is in the tree. Its weight increment is S₂(0) = 0. Following t = 0 for d steps gives one depth-(j+d) descendant with Δw = 0, so M_k(σ) ≥ ρ⁰ = 1 for every k ≤ d.
2. *k = 1.* A node has a free child exactly when its coin is c = 0, and then its two children cost ρ⁰ + ρ¹ = 1 + ρ. Coin 0 occurs at every depth m ≥ 2, because step 3 below supplies, at every depth m + 1 ≥ 2, a node with desert ℓ − 1 ≥ 1. (Depth 1 has only the nodes 3 and 7, with coins 2 and 3.) Since M_1 = (1 + ρ)ρ^S₂(c) ≤ 1 + ρ always, max_σ M_1 = 1 + ρ exactly at every depth m ≥ 2.
3. *Every k.* Use Build 300's slice N_m = 2^(3m+2) − 9.
   - **Riding the ghost.** N_m rides the ghost −9 for m steps. Each step of (9y+9)/8 keeps agreement with −9, and y = −9 + 8^i·t maps to −9 + 9·8^(i−1)·t.
   - **Overrun.** Then it hands off to the seam integer 4·9ᵐ − 9, whose relay overruns by ℓ ≥ 2 steps. Build 300 proved ℓ ≥ 2 always (x ≡ 27 mod 32 forces two long steps), so N_m relays m + ℓ ≥ m + 1 steps.
   - **It is a tree node.** N_m < 8^(m+1), so N_m is its own canonical residue at depth m + 1: it is a node of the tree.
   - **Desert.** Its integer relays (m + ℓ) − (m + 1) = ℓ − 1 further steps. By step 1, M_k(N_m) ≥ 1 for every k ≤ ℓ − 1.
   - **Steering.** Build 300 proved the steering law: post-seam overrun ℓ = n has density exactly 3·4^−(n−1) among m. So for every k some m has ℓ ≥ k + 1. ∎

**Checks** (`raw/E1_desert.txt`, `raw/desert_B32.txt`):

The witness slice, scanned for m ≤ 3000. Each record is a relay length of m + ℓ, which gives a node at depth m + 1 with a free desert of ℓ − 1:

| m | relay of N_m | desert at depth m + 1 |
|---|---|---|
| 1 | 3 | 1 |
| 7 | 10 | 2 |
| 24 | 29 | 4 |
| 295 | 301 | 5 |
| 704 | 711 | 6 |

The record m's spread out by about ×4 per extra step, just as density 3·4^−(n−1) predicts.

- **Census cross-check.** For every witness with depth ≤ 22, its desert appears in the C census at that depth: 21 of 21.
- **Exact M_k at the witnesses, with Fractions:** M_1(N_1; ½) = 3/2 and M_2(N_7; ½) = 9/4, both ≥ 1.
- **Full census of free deserts on B₃,₂.** The longest desert at each depth climbs steadily: 3 at m = 6, 6 at m = 9, 8 at m = 11, 10 at m = 20, 11 at m = 21 and 22. Read through the lemma, that gives max_σ M_k ≥ 1 for every k ≤ 11 already at m = 21 (COMPUTER-ASSISTED).
- **On the positive ghost the desert is infinite at every depth.** The node 7 never stops relaying, because the scanner hits its 63-step cap. That is the control's signature again.

**The measured worst case is well above 1, not just at 1.** (`raw/E1_MK.txt`; max over depth-m nodes of M_k at ρ = ½.)

| k | m = 2 | m = 4 | m = 6 | m = 8 | m = 10 | m = 12 | m = 14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.500 | 1.500 | 1.500 | 1.500 | 1.500 | 1.500 | 1.500 |
| 2 | 0.562 | 1.125 | 2.250 | 2.250 | 2.250 | 2.250 | 2.250 |
| 4 | 0.375 | 0.820 | 1.714 | 2.297 | 2.566 | 3.281 | 3.656 |
| 8 | 0.185 | 0.465 | 0.753 | 1.210 | 1.864 | 3.548 | 3.448 |
| 12 | 0.094 | 0.226 | 0.403 | 0.560 | 0.710 | 1.848 | 2.423 |

How to read it:
- For every k, the worst case climbs through 1 as m grows, and keeps going.
- At ρ = ¼ it is the same story, only later: k = 12 is still 0.41 at m = 14, and k = 4 reached 1.97.
- On the ghost control the worst case is pinned from the start (M_k ≈ 2–3.4 at ρ = ½ for every m), because the ghost path is a desert of infinite length.

**What the lemma says, in plain terms.** "Find a horizon k and a contraction factor μ < 1 that works for every prefix" is dead, for the same reason Build 292's sublinear potentials were dead. Deep in the tree there are always prefixes that coast for free as long as you like, and they are the steered seam integers. Z_m → 0 can only be won by averaging over prefixes, which is exactly what the Gibbs coin law shows is happening. Otherwise it needs a horizon k that grows with m. The lemma also tells you which averaging to aim at: the coin under the Gibbs measure at a *warm* ρ, where it is measured uniform. A bound of the form "E_Gibbs[ρ^S₂(c)] ≤ 9/16 + ε_m with Σε_m < ∞" would give Z_m ≤ C·(27/32)ᵐ, and with it Build 315's conditional Rung 4 statement. That is the precise thing to prove now (OPEN).

---

## Controls (`raw/CTRL.txt`)

| control | what it does to the meter | result |
|---|---|---|
| **Positive ghost** (9y − 7)/8 | Z_m(½) ≥ ρ³ = 1/8 forever; ratio ≈ 1; Z/DC climbs like (32/27)ᵐ (37.7 at m = 26); e^H stalls (87); at ρ = ¼ it collapses onto the ghost (73%, e^H ≈ 2.5); infinite free desert at every depth | **caught**: the cloud-vs-ghost contrast is real |
| **Negative ghosts −5, −9** | the node 8ᵐ − 5 (resp. 8ᵐ − 9) has weight exactly 3m − 1 (for −9 at m = 1: node 7, weight 3); its coin is c = 3 at every step, and the ghost always continues through the *expensive* child c + 4 = 7 (cost 3); checked for m = 1…26 | each contributes ρ^(3m−1) (3·10⁻²³ at m = 26 against Z = 1.7·10⁻³): **invisible to Z** in physical space, the opposite of the Fourier picture where moving the ghost to 0 made it ρ⁰ |
| **B₅** | supercritical relay (ratio 9/8 > 1) | Z grows, coin uniform on {0, 1}, ratio = DC: **the coin law doesn't fake decay** |
| **B₅,₂** | same coin structure as B₃,₂ | Z/DC = 0.161, coin uniform: same physics |
| **B₅,₃** (Build 307's long relay, b = 4) | 2 children of 16 (c, c + 8), uniform ratio 81/128 | identity exact (0 failures), coin ≈ uniform on 8 by m = 14, Z/DC ≈ 0.29 flat |
| **Halving wire** | no odd letter, no admissible relay digit | Z_m = 0 for m ≥ 1; the identity reads 0 = (1 + ρ)·0; silent, as it should be |

The ghost row is the punchline. In Fourier space, Build 315 had to *keep* the −5 phase, because the triangle bound moved the ghost onto 0, where it costs nothing. In physical space the ghost is never moved. It sits at 8ᵐ − 5 with weight 3m − 1, it always takes the expensive coin, and it fades like ρ^(3m). The physical picture never has the phase-erasure problem, so nothing has to be "protected".

---

## E2. The 50-build master brief

- **`harness294/MASTER_BRIEF_278_327.md`** (362 lines) was generated by `scripts/mkbrief327.py` from 278_325. It adds:
  - the Build 326 and 327 entries to the opening summary;
  - scoreboard updates to Rung 3a (326, unchanged at 0.925936, CONDITIONAL 0.8491 on the interval hypothesis) and to s_min (327: the Gibbs law and the zero-desert lemma);
  - catalog entries **51** (completion at its own square root buys nothing) and **52** (no bounded-horizon worst case closes the partition function);
  - Audit 269 tally lines A, C, D and the empty cell;
  - directory rows for 326 and 327;
  - the shipping-status table, and a closing paragraph for the 50 builds.
- It supersedes 278_325, which is kept on disk unchanged.
- **Self-tests** (`raw/E2_selftests.txt`):
  - `python3 -I harness294/blindspot_harness.py --selftest` → **SELFTEST PASSED**;
  - `python3 -I xray322/universal_seam.py --verify` (run from `xray322/`) → **VERIFY PASSED: 30 of 30 checks**.
- **`BLINDSPOT_CHALLENGE.md` resynced to Build 327.** The #406 floors moved since its last sync at 320:
  - Rung 3(b) now asks for weight 18 (16 closed in 325), co-weight s = 9 (8 closed in 324), or the R = 4 ghost equation (324).
  - The do-not-resubmit list gains the bounded-horizon M_k step (327).
  - Rung 3a is unchanged, since 326 confirmed 0.925936.
  - The pre-sync copy is saved as `harness294/raw/BLINDSPOT_CHALLENGE_pre327.md`.

---

## Verdict

### 1. The exact Gibbs evolution law and the fixed-k zero-desert obstruction lemma (PROVED)

- Z_(m+1)(ρ)/Z_m(ρ) = (1 + ρ)·E_Gibbs[ρ^S₂(c_m)], exactly. Each node's two children are c and c + 4. The law holds with 0 failures on five machines, out to 6.7·10⁷ words.
- For every fixed k and every ρ, sup_m max_σ M_k(σ; ρ) ≥ 1:
  - k = 1 is immediate (max M_1 = 1 + ρ at every depth);
  - every k follows from Build 300's steered slice, which gives free deserts of every length at depth m + 1.
- No bounded-look-ahead worst-case contraction can close Z_m → 0. That is the physical-space twin of Build 292's sublinear-window barrier.

### 2. Gibbs coin law and the bulk cloud to m = 26 (MEASURED)

- On B₃,₂ at ρ = ½ the Gibbs coin is uniform: (0.2509, 0.2502, 0.2498, 0.2491) at m = 26.
- The ratio is 27/32 to three decimals, and Z/DC = 0.141, flat from m = 12 to 26.
- The mass is a cloud of e^H = 1.5·10⁶ paths, growing about 1.73 per step.
- The positive-ghost control stalls (Z ≈ 0.45, ratio ≈ 1, e^H ≈ 87, falling per-step rate) and collapses at ρ = ¼ (ghost share 73%, e^H ≈ 2.5).
- The negative ghosts always pay the expensive coin and vanish like ρ^(3m−1).
- At ρ = ¼ the honest coin is *not* uniform (expensive-biased, Z/DC down about 6% per step). The uniform-coin fact belongs to the warm phase.

### 3. Audit 269 placement

| finding | status | Audit 269 class | ghost-proof? | breaks the wall? |
|---|---|---|---|---|
| One-step Gibbs law Z_(m+1) = (1+ρ)Σρ^(S₂r + S₂c) | PROVED | A (digit-level, local) | yes (physical space keeps the shift) | No |
| Identity on five machines, m ≤ 26 / 28 / 24 / 16 | COMPUTER-ASSISTED | D (finite window) | — | No |
| Fixed-k zero-desert lemma sup_m max_σ M_k ≥ 1 | PROVED | A (meta no-go on a tool class: bounded-horizon worst-case steps) | — | No |
| max M_1 = 1 + ρ at every depth; deserts ≥ 11 by m = 21 | PROVED / COMPUTER-ASSISTED | A / D | — | No |
| Witness slice records (m = 1, 7, 24, 295, 704) | COMPUTER-ASSISTED | D | — | No |
| Gibbs coin uniform at ρ = ½ (m ≤ 26), ratio 27/32, Z/DC = 0.141 | MEASURED | C (statistics) | yes (the ghost control breaks it) | No |
| Bulk cloud e^H ≈ 1.73^m vs ghost stall / collapse | MEASURED | C | yes | No |
| Cold-phase coin bias at ρ = ¼, Z/DC drift | MEASURED | C | — | No |
| Frozen-regime reading (ratio → ρ^Δs_min as ρ → 0) | HEURISTIC | C | — | No |
| Negative ghosts take the expensive coin, weight 3m − 1 | PROVED (checked m ≤ 26) | A | — | No |
| "Gibbs coin bias summable at one warm ρ ⇒ Z_m ≤ C(27/32)ᵐ ⇒ s_min → ∞" | CONDITIONAL (the hypothesis is OPEN) | — | — | would clear Rung 4 |
| MASTER_BRIEF_278_327 + self-tests + challenge sync | — | infrastructure | — | — |

### Final 50-build standing benchmarks (278 → 327)

| benchmark | standing | status |
|---|---|---|
| Rung 3a character-sum rate | **0.925936 per trit** (301); Route B CONDITIONAL 0.8491 on the interval hypothesis max_α Σ_(A∈P_k)|Q·G|² ≤ C·12^k (326) | PROVED / CONDITIONAL |
| #406 weight floor | **wt₃(2ⁿ) ≥ 18** for n > 8 (325) | COMPUTER-ASSISTED |
| #406 co-weight ceiling | **wt₃(2ⁿ) ≤ D − 9** (324) | COMPUTER-ASSISTED |
| #406 run count | **R ≥ 4; R = 4 reduced to one two-pair ghost equation** (324); R ≥ 5 CONDITIONAL on it | COMPUTER-ASSISTED / OPEN |
| #406 annihilator floor | A_Q ≥ 13 on counterexamples (290) | COMPUTER-ASSISTED |
| #406 direct scan | none for 8 < n ≤ 10¹¹ (306) | COMPUTER-ASSISTED |
| Weight-2 identity | closed for all exponents (320) | PROVED |
| B₃,₂ relay weight floor | weight ≤ 49 ⇒ ≤ 78 long steps (319); s_min → ∞ ⟺ no infinite positive relay (293) | COMPUTER-ASSISTED / PROVED |
| Relay partition function | Z_m(½) ≈ 0.141·(27/32)ᵐ to m = 26; exact one-step Gibbs law; uniform warm coin; bounded-horizon steps provably dead (327) | PROVED / MEASURED |
| Critical relay tube | empty on [6, 262144] apart from the record holdout cells (307/317) | COMPUTER-ASSISTED |
| Base-6 window potentials | dead for every radius r and every W (323) | PROVED |
| Universal seam schema | 30/30 checks, 7 walls (322) | COMPUTER-ASSISTED |
| **Wall break** | **No.** The empty cell is still empty after 50 builds. | — |

`MASTER_BRIEF_278_327.md` is saved at `harness294/MASTER_BRIEF_278_327.md` and verified: the harness self-test passed and the seam verify passed 30 of 30.

---

## Where this leaves the partition-function route

Your instinct to stay in physical space paid off. The ghost that wrecked every Fourier bound is harmless here: it pays the most expensive coin at every step and fades like ρ^(3m). What's left is one clean, honest target. The exact law says the whole decay of Z_m is the Gibbs average of one coin, and at ρ = ½ that average is measured uniform to three decimals over 26 levels.

So the thing to build is a **mixing bound for the coin under the tilted measure**. Something like this: the image z_m mod 4 decorrelates from the weight of the prefix fast enough that |E_Gibbs[ρ^S₂(c)] − 9/16| is summable in m.

The zero-desert lemma says that bound can't come from looking at prefixes one at a time. It has to come from the fact that the seam-steered coasting prefixes are exponentially rare under the Gibbs weight. That rarity is exactly the density 3·4^−(n−1) that Build 300 computed.

Cooling to ρ = ¼ shows the coin bias appear and push the right way (expensive-biased). A proof at a warm ρ is enough for Build 315's conditional, so the cold phase is a bonus, not a requirement.
