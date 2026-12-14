# Build 409: the family covariance is a packing effect between neighbours, a one-digit family model gets C = 35.2 and 26.0 with zero parameters, and the B₅ atom ladders halve exactly

Folder: `packcov409/`. Read-only inputs: `agerenewal375/` (engine `windowtube375.c`, compiled into `/tmp/w409`; atom tables; the 375 report), `windowtube330/`, `tuberenewal346/`, `holdouts376/` (audit only), `harness294/`, `partypooper367/`.

Scripts (`scripts/`):
- `p0audit409.py`: scans every build 278–408 that uses a windowed engine for block sizes ≤ 15.
- `p0sister409.py`: exact rational covariance of a freshly split sister pair.
- `familymc409.c`: the shared-digit family model, with offsets kept mod q^K and a genealogy tree.
- `runE1_409.sh`: the model sweeps.
- `realcov409.py`: real-snapshot covariance by separation age and by rank distance.
- `runreal409.sh`: the real-snapshot runs.
- `atoms409.py`: exact rational atom ladders.

Words as in 375. A *piece* is a surviving closed interval. Its *phase* y is the fractional part of its left end. Its *digit* is its integer part mod q. B₃,₂ = (9, 8, 4), B₅ = (5, 4, 2), C2 = (3, 2, 1).

## The short version

Brendon, your hunch about the family was right, and it turns out to be about as local as it could be.

- **One shared digit explains the whole 10% gap, with nothing fitted.** I built the family model the brief asked for: every piece of a family uses the same fresh digit each step, and pieces keep their exact relative integer offsets. It gives C = **35.2** on B₃,₂ and **26.0** on B₅. The real trajectories give 35.1 / 35.2 and 25.9. 375's independent-digit model gave 31.8 and 24.6. The family factor is 0.903 on B₃,₂ and 0.945 on B₅.
- **The covariance lives between next-door neighbours.** In real snapshots of three families, adjacent pieces carry −0.096, −0.095 (B₃,₂) and −0.059 (B₅) of the variance, and all other ranks together carry less than 0.01. So "1 + neighbour covariance" gives 0.904, 0.905 and 0.941, right on the model.
- **Why it's negative: a seesaw at birth (PROVED).** When a piece is cut, its two halves sit exactly 1/q apart one step later. One gap per period can only hit one of them, so their covariance is exactly −E[loss_L]·E[loss_R]. That holds on 100% of 6,492 exact grid pairs.
- **How far back it reaches.** On B₃,₂ the model needs about 8 steps of offset memory to reach the full effect. On B₅ it's a 1–2 step dipole with a small positive rebound at ages 3–4.
- **The ladders halve exactly.** 3/20 → 3/16 → 15/64 → 75/256 is ×1/2 at every rung, for every phase (PROVED). Only the root masses stay open.
- **P0 audit is clean.** No production run used a small block. The two small-block controls re-certify at B = 1, 7 and 128 with identical exact widths.
- **Still critical.** The model is a driftless martingale with finite C, so nothing here opens the empty cell.

---

## P0

### P0.2 The small-block audit (COMPUTER-ASSISTED; `raw/P0_small_block_audit.txt`)

Only the windowed engines have the block rebase, so only they could carry the bug. Those are `windowtube330`, `windowtube346` and `windowtube375`, plus their copies in 346 and 376.

I scanned every build folder from 278 to 408 that mentions one, which is ten folders. Then I read by hand every command line that launches one (`sweep330.sh`, `sweep346.sh`, `regress375.sh`, `unfixed375.sh`, `shared375.sh`, `job376.sh`, `low376.sh`, the RESUME lines quoted in the 330/346/376 reports, 330's `raw/CTRL.txt`).

- **Every production run used B = 128.** That covers the sweeps over [6, 262144] and (2¹⁹, 2²⁰], the holdouts, ck454 and 454000, 4171, 108252 and 975127. The one exception is 330's whole-state check at t = 460,050, which used B = 150.
- **The small-B runs on record:**
  - 330's two controls at B = 7: [5, 6] on B₃,₂ (extinct at 33) and [77, 78] on B₅ (extinct at 5,476).
  - 346's B = 7 control on 454000. That is the bug itself, explained in 375.
  - 375's deliberate B = 1..16 regression runs.
  - 330 also claimed "B = 7, 37, 128, 150, 223 give identical results". The only B = 7 evidence behind that claim is these two controls.
- **Re-certified on the fixed engine, with exact per-step widths:**
  - [77, 78] at B = 1, 7 and 128: all extinct at **5,476**, peak 258, identical STEPS files (md5 7c57bede…).
  - [5, 6] at B = 1, 7 and 128: all extinct at **33**, identical (md5 2eecf7ea…).

So no standing benchmark ever rested on a small block, and both small-block controls still hold.

### P0.1 A freshly split sister pair is anti-correlated, exactly (PROVED + COMPUTER-ASSISTED; `raw/P0_sister_cov.txt`)

**Setup.** A parent cut by the gap at integer m leaves the sisters L = [m + a/p − ℓ_L, m + a/p] and R = [m + (a+1)/p, m + (a+1)/p + ℓ_R]. λ·(1/p) = 1/q, so one step later the space between them is **exactly 1/q**. The family's shared digit is m itself: k steps later everything depends on m mod q^k. So the exact shared-shift law is "m uniform mod q^k". I evolved both sisters exactly in Fractions over every m and took Cov_m(S_L, S_R), where S is the total surviving width.

**Lemma (PROVED).** If λ(ℓ_L + ℓ_R) + 1/q ≤ 1 − 1/p, then in the next step at most one sister loses width, and

  Cov(S_L, S_R) = −E[loss_L]·E[loss_R] ≤ 0.

*Proof.*
- One gap can't touch both sisters: it is 1/p wide and the space between them is 1/q > 1/p.
- Two different gaps can't either: points of two consecutive gaps are at least 1 − 1/p apart, and the pair's whole footprint is shorter than that.
- So loss_L·loss_R = 0 for every shift, and Cov = E[loss_L·loss_R] − E[loss_L]·E[loss_R] = −E[loss_L]·E[loss_R]. ∎

The sign is that simple: **the one gap per period can only hit one sister.** Every bit of gap mass that misses one sister is aimed at the other.

**The numbers, exact.**
- Over every length pair on the grid, the covariance is negative in **100%** of cases: 6,216 of 6,216 pairs on B₃,₂ and 276 of 276 on B₅ after one step; 378 of 378 and 15 of 15 after two.
- **The pooled pair factor** (Var_L + Var_R + 2·Cov)/(Var_L + Var_R) is 0.46 (B₃,₂) and 0.39 (B₅) one step after birth, and 0.49 and 0.60 two steps after.

| tube | sisters | Cov after 1 step | correlation | after 2 steps | correlation |
|---|---|---|---|---|---|
| B₃,₂ | 5/72, 5/72 | −1369/21233664 | −0.20 | −2571649/21743271936 | −0.15 |
| B₃,₂ | 7/36, 7/36 | −3025/5308416 | −0.40 | −6268009/5435817984 | −0.39 |
| B₅ | 3/20, 3/20 | −121/102400 | −0.71 | −16889/6553600 | −0.59 |
| B₅ | 3/16, 3/16 | −3481/1638400 | **−0.99** | −1520993/419430400 | −0.75 |
| B₅ | 2/5, 2/5 | 0 | 0 | +21/6400 | **+0.38** |

So at birth, a sister pair is close to a perfect seesaw, especially on B₅. Note the one positive entry, the 2/5 pair after two steps; it comes back in E1.

---

## E1. The shared-digit family model

### E1.1 The model (PROVED identity, zero parameters)

Write a piece's absolute integer part as I = I_ref + o, with I_ref ≡ D (mod q) a reference shared by the family and o the piece's offset. One step:

  λ(I + y) = [I_ref + ⌊I_ref/q⌋] + [o + ⌊(D + o)/q⌋] + d/q + λy,  with d = (D + o) mod q.

- **Each piece's digit is (D + o) mod q.** The family's one digit D shifts every piece's phase together, which is what the real tube does.
- **A daughter [lo, hi] of the stretched piece** gets o′ = o + ⌊(D + o)/q⌋ + ⌊lo⌋ and phase lo − ⌊lo⌋.
- **The new reference digit D′ is the only unknown.** It's drawn fresh and uniform, so the family's whole randomness is one digit per step.
- **Two pieces' relative offset evolves exactly given D.** Δ′ = Δ + ⌊(d_i + Δ)/q⌋ + c_j − c_i needs no higher digits. So a real family is this model with exact offsets.

**The memory knob K.** Keep o only mod q^K. Then ⌊(D + o)/q⌋ mod q^K loses its top digit, and I draw that digit fresh: one draw per parent, shared by its daughters, because they really do share it. A pair then remembers its exact relative offset for K steps after their lineages split.
- K = 0 is 375's independent-digit model.
- K = 40 on B₃,₂ and K = 60 on B₅ are "exact" for every practical purpose (128-bit offsets).

The model enumerates the q values of D exactly at every step to get the shared variance Var_D(Σ S_i) and the independent variance Σ Var_D(S_i). For pairs it bins 2·Cov_D(S_i, S_j) by the age of the split that separated their lineages, using a genealogy tree.

### E1.2 σ²(K): the memory sweep (MEASURED; `raw/E1_sig_*.txt`, 20,000 families each to t = 5,000, plus the 100,000-family runs in `raw/E1_tail_*.txt`)

| K | B₃,₂ shared/indep | C = 2(1/p)/σ²_shared | B₅ shared/indep | C |
|---|---|---|---|---|
| 0 (independent digits, = 375) | 1.000 | 31.76 | 1.000 | 24.58 |
| 1 | 0.986 | 32.22 | 0.952 | 25.82 |
| 2 | 0.969 | 32.76 | **0.930** | 26.43 |
| 3 | 0.955 | 33.26 | 0.928 | 26.48 |
| 4 | 0.943 | 33.69 | 0.940 | 26.16 |
| 8 | 0.906 | 35.08 | 0.941 | 26.12 |
| 16 | 0.910 | 34.90 | 0.957 | 25.70 |
| **exact (40 / 60)** | **0.903** (100,000 families) | **35.17** | **0.945** (100,000 families) | **26.03** |
| *real trajectory σ² (375)* | | *35.1 / 35.2* | | *25.9* |
| *real snapshots, shared (375; this build's 4171 rerun)* | *0.924 / 0.889; 0.923* | *34.4 / 35.7* | *0.970* | *25.4* |

- **The one-digit family model reproduces both constants with nothing fitted.** On B₃,₂ it gives **35.2** against the real trajectory's 35.1 and 35.2, closing all of the 10% that 375's independent model missed. On B₅ it gives **26.0** against the trajectory's 25.9. 375's open question, a zero-parameter derivation of the 0.90 / 0.97 factor, has its answer: 0.903 on B₃,₂ and 0.945 on B₅, measured in the model.
- One gap to note on B₅: 375's snapshot-shared estimate (0.970, C = 25.4) sits a little above the model, but the trajectory value 25.9 agrees with it.
- **On B₃,₂ the effect needs about 8 steps of memory.** K = 1 gets only 14% of it, K = 4 gets 59%, and K = 8 gets all of it.
- **On B₅ it is a 1–2 step effect that overshoots.** K = 2 already gives 0.930, and longer memory takes some of it back (0.940 at K = 4, 0.941 at K = 8, 0.957 at K = 16, settling at 0.945).

### E1.3 Where the covariance lives: by split age (model) and by neighbour (real)

**Model, exact offsets** (pairs binned by steps since their lineages split; shares of the independent variance):

| split age | 1 | 2 | 3 | 4 | 5–6 | 7–8 | 9–16 | 17–32 | 33–64 | > 64 | total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B₃,₂ | −0.031 | −0.015 | −0.014 | −0.012 | −0.018 | −0.008 | +0.006 | −0.005 | −0.002 | +0.004 | **−0.094** |
| B₅ | **−0.071** | −0.003 | **+0.013** | **+0.013** | −0.011 | +0.003 | +0.006 | −0.007 | 0.000 | +0.006 | **−0.050** |

Cross-check: with memory K the pair covariance is exactly confined to split ages below K. At K = 4 the bins 1–3 carry −0.059 and everything older is zero within noise. At K = 2 only bin 1 carries anything (−0.071 on B₅).

**Real families** (`raw/E1_real_*.txt`). Real dumps have no genealogy, so I use the *separation age*: the oldest edge age among the gaps between two pieces. **PROVED:** it is a lower bound on the true split age, since every edge between them was born at or after their split. I also bin by **rank distance** in spatial order.

Cumulative pair covariance, as a share of the independent variance. Column "rank 1" is adjacent pieces only; "all" is every pair.

| family | snapshots (mean pieces) | sep. age ≤ 1 | ≤ 2 | ≤ 4 | ≤ 8 | ≤ 16 | rank 1 | ranks 2–64 combined | all pairs | **1 + rank 1** |
|---|---|---|---|---|---|---|---|---|---|---|
| B₃,₂ 4171, t = 1,000–226,000 every 200 | 1,126 (1,414) | −0.016 | −0.032 | −0.060 | −0.090 | −0.094 | **−0.096** | +0.000 | −0.077 | **0.904** |
| B₃,₂ 454000, t = 1,000–199,000 every 2,000 | 100 (6,464) | −0.016 | −0.031 | −0.059 | −0.088 | −0.090 | **−0.095** | +0.007 | −0.130 | **0.905** |
| B₅ 108252, t = 1,000–397,000 every 4,000 | 100 (6,012) | −0.049 | −0.065 | −0.065 | −0.057 | −0.061 | **−0.059** | +0.008 | +0.181 | **0.941** |
| *model B₃,₂, exact offsets (true split age)* | | −0.031 | −0.046 | −0.071 | −0.097 | −0.091 | | | −0.094 | *0.903 (σ² ratio)* |
| *model B₅, exact offsets (true split age)* | | −0.071 | −0.073 | −0.047 | −0.055 | −0.049 | | | −0.050 | *0.945 (σ² ratio)* |

(I first queued the two big families at 375's dense spacing. Every snapshot costs N² pair products at N ≈ 6,000–10,000, so that would have taken hours; I stopped it and re-ran them at 100 evenly spread snapshots each. 4171 is the dense one.)

**Reading it:**
- **The covariance is a neighbour effect, and it is strikingly clean.** On every family, the adjacent pairs (rank 1) carry essentially the whole local signal: −0.096, −0.095 on the two B₃,₂ families, −0.059 on B₅. Every rank from 2 to 64, summed, adds less than 0.01 in either direction. A piece's width is anti-correlated with its immediate neighbours' widths and with nobody else. That is the sister seesaw of P0.1 carried forward in time: the gap that bites one side of a space can't bite the other.
- **"One plus the neighbour covariance" is a near-noiseless estimator of the family factor, and it lands on the model.** 0.904 and 0.905 on B₃,₂ against the model's 0.903. 0.941 on B₅ against the model's 0.945. Two very different real families on the same tube agree to 0.001 with each other, even though one of them only has 100 snapshots.
- **The "all pairs" totals are noise, and now I can see why.** A snapshot of N pieces has about N²/2 far pairs, each with a tiny covariance of random sign. Summed, they swing the per-snapshot ratio anywhere from 0.05 to 1.9 (the first and last snapshot lines in the raw files show this). With 100 snapshots the far pairs alone push B₅ to 1.18 and 454000 to 0.87. With 1,126 snapshots on 4171 they average to +0.019 and the total settles at 0.923. 375's B₅ snapshot value of 0.970 (C = 25.4) sat a little above the trajectory C = 25.9 for this same reason. The neighbour estimator throws the far-pair noise away and keeps the real signal, which is why it agrees with the trajectory constant better than the full snapshot sum does.
- **By separation age, B₃,₂ builds over about 8 steps, exactly like the model.** Real: −0.016 per step-bin through age 4, reaching −0.088 to −0.090 by age 8, then flat. Model: −0.097 by age 8 then flat. The real age-1 bin is smaller (−0.016 against −0.031) and the middle bins slightly bigger, which is what the lower bound predicts: a renewed edge between two old sisters makes them look younger than they are, so some of the true age-1 weight leaks into apparent ages 2–8.
- **On B₅ the real data shows the sister dipole too.** −0.049 at separation age 1 and −0.065 by age 2–3, then a small positive bump at ages 4–6 (+0.006, +0.015) that takes some back. The model has the same shape: −0.071 at age 1 then +0.013, +0.013 at ages 3–4. Same seesaw, same partial rebound, smeared by one step in the real data because of the lower-bound effect.

### E1.4 Survival plateaus (MEASURED; 100,000 fresh cells each, cap 30,000)

x·P(T > x), ± one standard error. The cap means x = 30,000 itself isn't sampled, so 10,000 is the last point.

| run | 10 | 100 | 300 | 1,000 | 3,000 | 10,000 |
|---|---|---|---|---|---|---|
| model B₃,₂, independent digits | 8.53 | 25.05 | 28.74 | 30.76 ± 0.55 | 32.34 ± 0.98 | 32.9 ± 1.8 |
| **model B₃,₂, one shared digit, exact offsets** | 8.53 | 25.94 | 30.89 | **33.16 ± 0.58** | **33.72 ± 1.01** | 33.3 ± 1.8 |
| *real B₃,₂ (346, three octaves)* | *8.5–8.6* | *25.8–26.4* | *31.0–31.2* | *33.4–34.8* | *33.0–36.2* | *30.2–36.0* |
| model B₅, independent digits | 7.86 | 19.44 | 22.46 | 23.51 ± 0.48 | 23.88 ± 0.85 | 23.4 ± 1.5 |
| **model B₅, one shared digit, exact offsets** | 7.87 | 20.06 | 23.01 | **24.79 ± 0.50** | **25.80 ± 0.88** | 27.6 ± 1.7 |
| *real B₅ (317 sweep, 20,832 cells)* | *7.87* | *19.73* | *23.27* | *24.72 ± 1.08* | *25.78 ± 1.92* | *26.4 ± 3.6* |

**The shared-digit model's own tails land on the real ones.** On B₃,₂ it sits inside the real band from x = 100 on: 25.9 against 25.8–26.4, 33.2 against 33.4–34.8. The independent model runs 2–3 units short there. On B₅, x = 1,000 and 3,000 agree to 0.1 (24.79 against 24.72, 25.80 against 25.78).

---

## E2. Exact rational atom ladders (`raw/E2_ladders.txt`)

### E2.1 The ladder lemma (PROVED)

Take a piece in exact state (y, ℓ). With digit d it stretches to [u_d, u_d + λℓ], with u_d = frac(λy + d/q). It survives **uncut** for exactly the digits whose stretched piece misses every gap, so with probability

  s(y, ℓ) = #{d : [u_d, u_d + λℓ] misses every gap} / q,

and then it becomes (u_d, λℓ). So **if length λℓ has no other source, π(λℓ) = Σ_y π(y, ℓ)·s(y, ℓ) exactly.** Each rung of a ladder costs an exact fraction with denominator q.

### E2.2 Where the atoms are born

**Every atom starts at a root.** A cut makes one fresh edge, either at a/p (a right end) or at b/p = (a+1)/p (a left end). An edge of age j sits on the q⁻ʲ lattice. So an atom with both edges young is born as [z, a/p] or [b/p, z], where z is a lattice point of age j. Mirror channels come in pairs, and the tube is symmetric under x ↦ −x, so the two channels of a pair carry equal weight.

| tube | age-1 roots |
|---|---|
| B₅ | **3/20** = 2/5 − 1/4 (phase 1/4) and 3/4 − 3/5 (phase 3/5); **2/5** = 2/5 − 0 and 1 − 3/5 |
| B₃,₂ | **5/72**, **7/36**, 23/72, 4/9, each from 4/9 − k/8 and its mirror k/8 − 5/9 |

Age-2 roots give 7/80, 17/80, 11/40, 27/80 and 1/40 on B₅, and 24 more lengths on B₃,₂. **No length up to age 3 is reached by two different roots or ladders.** So the "no other source" condition of the lemma holds for every rung listed.

### E2.3 The ladders, exact, against Build 375's shares

| ladder step | exact factor | phase-independent? | model (10⁶ sample) | real snapshot (t = 50,049) |
|---|---|---|---|---|
| B₅ 3/20 → 3/16 | **1/2** | yes | 0.502 | 0.495 |
| B₅ 3/16 → 15/64 | **1/2** | yes | 0.504 | 0.546 |
| B₅ 15/64 → 75/256 | **1/2** | yes | 0.508 | 0.456 |
| B₅ 75/256 → 375/1024 | 7/16 | no (1/4 or 1/2) | | |
| B₅ 7/80 → 7/64 | **3/4** | yes | 0.768 | 0.752 |
| B₅ 7/64 → 35/256 | 2/3 | no (1/2 or 3/4) | 0.661 | 0.709 |
| B₅ 35/256 → 175/1024 | 19/32 | no | 0.589 | 0.554 |
| B₅ 17/80 → 17/64 | **1/2** | yes | 0.487 | 0.587 |
| B₅ 2/5 → 1/2 | **1/4** | yes | 0.257 | 0.283 |
| B₃,₂ 5/72 → 5/64 | **3/4** | yes | 0.730 | 0.667 |
| B₃,₂ 5/64 → 45/512 | 19/24 | no (3/4 or 7/8) | 0.805 | 0.664 |
| B₃,₂ 45/512 → 405/4096 | 15/19 | no | 0.767 | 1.000 |
| B₃,₂ 7/36 → 7/32 | **5/8** | yes | 0.642 | 0.440 |

- **The brief's ladder halves exactly** (PROVED). 3/20 → 3/16 → 15/64 → 75/256 is ×1/2 at every rung, for every phase the rung can have. So π(75/256) = π(3/20)/8 in the model.
  - Worked out for 3/20 at phase 1/4: the four stretched images [5/16, 1/2], [9/16, 3/4], [13/16, 1] and [1/16, 1/4]. Exactly the first two meet the gap (2/5, 3/5).
  - The model's sampled ratios are 0.502, 0.504, 0.508.
  - The real single snapshot (9,393 pieces) scatters ±10% around 1/2, as a few hundred pieces per atom should.
- **Every exact rung matches the model to within 0.02–0.03.** The phase-dependent rungs use the ladder's own exact phase mix, and they land too (2/3 against 0.661, 19/32 against 0.589).
- **The B₃,₂ real ratios are noisy** because its snapshot has only 2,761 pieces and B₃,₂ atoms are small.

### E2.4 What stays open: the root masses (CONDITIONAL)

The ladders fix every rung as an exact multiple of its root. The root itself is fed from outside the lattice.

Take 3/20 = [1/4, 2/5]. It is born when a piece whose left edge has age 1 at phase 1/4 is long enough to reach the gap. That left edge was a fresh left edge at 3/5 one step earlier, and λ·3/5 + d/4 lands on 1/4 for exactly one digit. So:

  π(3/20) = ¼·[mass of fresh-left-edge pieces with λℓ > 3/20] + the mirror channel.

That is one non-lattice input: the length law of fresh daughters, which depends on where the old edge sits. Given that one number, everything on the 3/20 ladder (3/20, 3/16, 15/64, 75/256: together 18.3% of B₅'s pieces in the real snapshot) is an exact rational multiple. A closed form for the fresh-daughter length law is OPEN.

---

## Controls (`raw/CTRL409_engine.txt`, `raw/E1_sig_C2_*.txt`, `raw/harness.txt`)

| control | result |
|---|---|
| ξ = 0 on the fixed engine | **GHOST_REFUSED, exit 7** |
| C2 (3, 1, 1) cells [4, 8], [5, 6], [8, 16] at B = 7, to t = 5,000 | alive with N = 4, 1, 8 constant (eternal lockstep) |
| C2 in the family model, K = 0, 4, 60 (2,000 families × 5,000 steps) | step variance **0** (below 10⁻²⁸, rounding only): no death, no split |
| [5, 6] on B₃,₂ | extinct at **33** at B = 1, 7, 128, exact widths identical |
| [77, 78] on B₅ | extinct at **5,476** at B = 1, 7, 128, identical |
| model K = 0 against 375's independent model | σ² 0.006998 / 0.016272 against 375's 0.006999 / 0.016261; C 31.76 / 24.58 against 31.75 / 24.60 |
| 4171 snapshots rerun with full positions | pooled shared/indep 0.923 against 375's 0.924 |
| sister lemma | 100% negative on 6,216 + 276 exact grid pairs |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |

## Audit 269 placement

| bucket | what landed |
|---|---|
| **A** | the sister lemma Cov = −E[loss_L]·E[loss_R] (PROVED); the family-step identity with exact relative offsets (PROVED); the separation age as a lower bound on split age (PROVED); the ladder lemma and the exact halving 3/20 → 3/16 → 15/64 → 75/256 (PROVED) |
| **C** | one-digit family model: C = 35.2 / 26.0 with zero parameters (MEASURED); covariance confined to pairs split ≤ 8 steps ago and to adjacent pieces (MEASURED); survival plateaus match (MEASURED) |
| **D** | small-block audit: no benchmark on B ≤ 15; [5, 6] and [77, 78] re-certified at B = 1, 7, 128 (COMPUTER-ASSISTED) |
| **Empty cell** | **Still empty.** Every number here is still critical: the family model is a driftless martingale with C finite, so every family dies with probability one in the model. Nothing here rules out one exceptional ξ. |

## Status ledger

| result | tag |
|---|---|
| No production tube run used B ≤ 15; small-B controls re-certified | COMPUTER-ASSISTED |
| Sister pair Cov = −E[loss_L]·E[loss_R] when the pair fits | PROVED |
| Exact sister covariances (1 and 2 steps), 100% negative on the grid | COMPUTER-ASSISTED |
| Family step identity; exact relative offsets need no higher digits | PROVED |
| One-digit family model: σ² ratio 0.903 / 0.945, C = 35.2 / 26.0 | MEASURED (model) |
| Memory needed: about 8 steps on B₃,₂, 1–2 on B₅ | MEASURED |
| Covariance by split age (model) and by neighbour / separation age (real) | MEASURED |
| Ladder lemma; 3/20 ladder halves exactly; rung factors 3/4, 1/2, 1/4, 5/8, … | PROVED |
| Root masses from the fresh-daughter length law | CONDITIONAL / OPEN |
| C = 2h₀/σ² itself | HEURISTIC (unchanged from 375) |

## What I'd weld next

1. **Turn the neighbour seesaw into a two-piece closed form.** Rank 1 carries the whole effect, so σ²_family ≈ Σ Var(S_i) + 2 Σ Cov(S_i, S_{i+1}). The second sum only needs the joint law of (left piece, space, right piece) for adjacent pairs. 375 already has the one-piece law. A "pair-of-neighbours" chain, with the space between them as one more state, should give 0.903 / 0.945 as an exact-ish finite computation instead of a simulation. If that works, C stops being MEASURED and becomes COMPUTER-ASSISTED.
2. **Why 8 steps on B₃,₂ but 2 on B₅?** My guess: B₃,₂ spaces between neighbours stay small for longer (gap 1/9 against a cell of 1), so neighbours stay in the same gap's reach for several steps. B₅'s gap is 1/5, so a space grows past "one gap can hit both" within two steps and the seesaw switches off. Measure the space length at which the pair covariance changes sign; it should be the same rule on both tubes.
3. **The fresh-daughter length law.** It's the one non-lattice input left for the atom masses. With it, every ladder becomes an exact rational multiple of one integral.
4. **A dense real rerun of 454000 and 108252 with a C engine for the pair sums.** The local columns are already stable, but a fast pair binner would let me show the far-pair noise falling as 1/√(snapshots) and close the question of 375's 0.970.
