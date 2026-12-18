# Build 435: where the 9/8 relay's noise comes from, kick memory, and the B₅ centre bias

Folder: `tankdisp435/`. Read-only deps: `discrepancy383/`, `nineadic393/`, `defectmeter361/`, `windowtube330/`, `reposync411/`, `harness294/`. Nothing in 1–414 was written to.

## The short version

1. **The relay's E[Z²] = 4.84 isn't a constant of the machine. It's three loud boxes.** I re-ran every legal tape for B = 10..30 and reproduced 383's numbers: 173 cells, mean Z +0.457, E[Z²] 4.805. Then I broke them down by box:
   - B = 23, 24 and 25 carry **74.7% of ΣZ²**, with per-box E[Z²] of 9.7, 30.9 and 19.5.
   - Remove them and the other 142 cells sit at **E[Z²] = 1.48, mean Z −0.10**. Remove B = 26 too and it's 1.19.
   - So "the relay is 4× over-dispersed" was a window that happened to contain a resonance (MEASURED).
2. **The tank residue law isn't lumpy in general. It's super-smooth, except for one integer.** Across all residues mod 8ᵏ (k = 1..5), the dispersion index of the tank C_B is mostly 0.0–1.0: tanks fill residue classes *more* evenly than random throws would. The mod-4 law is exactly **tot/4 + (x_B + 1, −x_B, −x_B, x_B − 1)** on every B = 10..30. One signed integer x_B per box governs it. Legality of the first ringdown step is "C_B ≡ 3 mod 4", so Z at r = 1 is just (x_B − 1)/√V.
   - x_B wanders as a small walk (35, 11, 12, …, −140, 24, −36) and then **jumps to 24,660 at B = 25**, which is 4.3·√2ᴮ. The 0.3% tilt toward residues {0, 3} mod 4 pushes Z(r = 1) to +8.5.
   - The same pattern, smaller, is what makes the mean Z positive (+0.46). The pattern is exact (PROVED-by-count on 21 boxes); why x_B jumps at 25 is OPEN.
3. **The 1/4 child-chaining factor is real, and it's the floor.** A survivor of n + 1 steps has a child surviving n. With continuation 1/4, chains have cluster index (1 + 1/4)/(1 − 1/4) = **5/3**. Deep relay cells (r ≥ 8, away from the resonance) give E[Z²] = **1.60** (and 1.49 at r ≥ 10). That's chain clustering, nothing more. B₅ chains (continuation 1/2) would give 3. B₅'s deep cells measure 1.74–1.82, still held down by lattice regularity, and its shallow cells (r ≤ 5) are strongly *under*-dispersed (E[Z²] 0.0–0.5).
4. **The kicks have no memory (MEASURED).**
   - Along ξ\*\*\*'s 23,318 kicks, Corr(1[k_t = 0], 1[k_(t+s) = 0]) stays inside the ±0.013 null band at 59 of 60 lags. Zero-run tails match (1/4)^(r−1): χ² = 2.94 on 6 dof.
   - On B₅, 393's 60 "pooled" orbits turn out to come in triples from the same cell that share ~137 of their ~199 kicks. Taking one orbit per cell, short lags (s ≤ 15) are clean. There is a mild excess at long lags (9 of 60 outside the band, ~3 expected) and in the run tail (runs ≥ 7: 0.019 vs 0.0156; χ² 15.7 on 6 dof). That's the centre bias showing up as occasional long rides, not lag-1 memory.
5. **The centre bias has a closed form: the one-step look-ahead law (MEASURED fit, HEURISTIC model).**

   **P(k | D_t = x) = ρ(r·x + k) / Σ_j ρ(r·x + j)**, with ρ the stationary density of D, r = 9/8 or 5/4, and j over the kick alphabet.

   The kick lands the next defect where the stationary density says it should be.
   - **B₃,₂**: the kick lattice (−3..3) is fine compared with ρ's spread, so Σ_j ρ(x + j) ≈ 1 (measured 0.92–1.05). Then **P(k = 0 | x) ≈ ρ(9x/8)**. The middle is flat because ρ is flat there: ρ(0) = **0.275**, against the measured plateau of 0.27–0.28. That's the "flat 0.278", explained.
   - **B₅**: ρ lives on |D| < 1.45, narrower than the lattice spacing scaled by 5/4. Near x = 0, the k = ±1 landings fall into ρ's thin tails, so P(0 | 0) = ρ(0)/(ρ(−1) + ρ(0) + ρ(1)) is pushed up. The prediction is **0.65–0.72** in the centre bins against measured 0.67–0.73, and 0.37–0.42 at the shoulders against 0.38–0.45. The Brier score drops from 0.250 (constant) to 0.221.
   - The model under-predicts at the extreme edges, where my histogram ρ is too coarse.

Checks: `scripts/verify435.py` → 11/11 (`raw/verify.txt`). Harness selftest passed. Lethal controls C1–C4 all passed (`raw/CTRL.txt`).

---

## P0. The tank residue law (`scripts/tankres435.c`, `scripts/p0ana435.py`, `raw/P0_analysis.txt`)

**The engine.** It is 383's transducer, rebuilt with residue output. The DFS runs over every legal tape (2ᴮ of them), and at each depth B in [10, 30] it records the tank C_B mod q⁵ and its ringdown on blank tape. It is exact in u128, and B = 10..30 takes 30 s on 4 threads per relay. Its ringdown histograms match 383's engine bin for bin for B = 10..24 (C1), and brute force over every m < q^B for small B (C2).

### P0.1 Reproduction (MEASURED)

| relay | cells (V ≥ 5) | mean Z | E[Z²] | 383 |
|---|---|---|---|---|
| 9/8 | 173 | +0.457 | **4.805** | 171, +0.48, 4.84 |
| B₅ | 357 | −0.022 | **1.212** | 351, −0.02, 1.23 |

(The cell counts differ by 2–6 through the V ≥ 5 edge.)

### P0.2 Where the 4.8 lives (MEASURED)

E[Z²] by box, 9/8 relay:

| B | 10 | 11–17 | 18–22 | **23** | **24** | **25** | 26 | 27–30 |
|---|---|---|---|---|---|---|---|---|
| E[Z²] | 2.7 | 0.1–1.5 | 1.2–2.5 | **9.7** | **30.9** | **19.5** | 5.0 | 0.5–2.3 |

- Without B = 23–25: 142 cells, E[Z²] = **1.48**. Without B = 23–26: 131 cells, **1.19**.
- By depth r, the excess sits at r = 4–6 (E[Z²] 7.2–8.8), and those are exactly the resonant boxes' cells.
- B₅ has no such box. Its biggest single box is 3.9 (B = 19), and removing B = 23–25 *raises* its average slightly (1.38).

### P0.3 The residue law itself (MEASURED; mod-4 pattern exact)

Dispersion index across residues mod 8ᵏ (1 = independent throws), 9/8 relay:

| B | k = 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 12 | 0.32 | 0.61 | 0.74 | 1.02 | 0.95 |
| 20 | 0.00 | 0.10 | 0.20 | 0.51 | 0.83 |
| 24 | 0.00 | **3.26** | 0.88 | **4.94** | 1.84 |
| **25** | **36.25** | **9.53** | 2.01 | 1.03 | 0.71 |
| 30 | 0.01 | 0.01 | 0.02 | 0.07 | 0.34 |

- **The tanks are smoother than random**, often by a factor of 10–100 at low k. The brief's picture of tank residues "clumping" is backwards for almost every B. What actually happens is that the smooth law gets a coherent *tilt* in a few boxes.
- **The tilt is one integer.** On every B = 10..30, the counts of C_B mod 4 = 0, 1, 2, 3 are exactly tot/4 + (x_B + 1, −x_B, −x_B, x_B − 1).

| B | 10 | 14 | 19 | 22 | 24 | **25** | 26 | 27 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|
| x_B | 35 | 2 | −107 | −140 | −36 | **24,660** | 5,371 | 2,212 | −5,716 | −1,939 |
| x_B/√2ᴮ | +1.09 | +0.02 | −0.15 | −0.07 | −0.01 | **+4.26** | +0.66 | +0.19 | −0.25 | −0.06 |

- The first ringdown step is legal iff C_B ≡ 3 mod 4, so N_(B+1) − V = x_B − 1 exactly. The resonance at B = 25 then echoes down the deeper residues: k = 2 at 9.5, and B = 24's k = 2 and k = 4. It decays over the next few boxes (x_26/√2ᴮ = 0.66, x_27 = 0.19).
- **Why 25?** I don't know (OPEN). One clue: on the order of 2⁻¹⁰ of all tapes tilt the same way at once. That looks like a family of tapes whose tanks share a long low-digit prefix, which is a carry-chain coincidence in 9ᴮ mod 8ᵏ. The best next probe is to list the tapes that make up x_25.

### P0.4 Chains are the floor (MEASURED)

| cells | relay 9/8 | B₅ |
|---|---|---|
| chain cluster index (1 + p)/(1 − p) | 5/3 = 1.667 | 3.000 |
| r ≥ 8 | **1.60** | 1.74 |
| r ≥ 10 | **1.49** | 1.82 |
| r = 1..5 | 3.8–8.8 (resonance) | 0.00–0.52 |

**Verdict on the brief's question.** Tank clumping times 1/4 chaining does make the 4.84, but not the way the brief pictured it. The chains contribute a steady ≈ 5/3. The rest is one resonant tilt of the mod-4 law, at B ≈ 23–26, that the window 10–30 happened to include. Over a different window the relay would read ≈ 1.2–1.6.

## E1. Kick memory (`scripts/e1_435.py`, `raw/E1_memory.txt`, `raw/E1_kicks_*.txt`)

393's exact kick definition (lib393 imported read-only), along ξ\*\*\* (B₃,₂, 23,318 kicks) and the pooled B₅ phantoms. These are 393's 60 orbits, with the same seeds and cells, and P(k = 0) = 0.4992 as in 393.

| sequence | kicks | lags outside the 2-sd band (of 60) | short lags s ≤ 10 | zero-run tail vs geometric |
|---|---|---|---|---|
| ξ\*\*\* | 23,318 | 1 (s = 20, −0.017) | all \|c\| ≤ 0.009 | 0.2434, 0.0597, 0.0134 vs 0.25, 0.0625, 0.0156; χ² 2.94 / 6 dof |
| B₅, all 60 | 11,940 | 17 | clean | χ² 29.7 / 6 dof |
| B₅, one per cell | 3,980 | 9 (all at s ≥ 16) | all \|c\| ≤ 0.022 | runs ≥ 7: 0.019 vs 0.0156; χ² 15.7 / 6 dof |

- **The 60 B₅ orbits aren't 60 samples.** They come in triples from the same cell, sharing on average 137 of ~199 leading kicks. That duplication was inflating both the lag excess and the fat tail, so per-cell is the honest view.
- **ξ\*\*\* is memoryless to the limit of 23k kicks.** That's the "fair 1/4 coin" of 393, now with lags to 60.
- **B₅ has no short memory either, but its long runs come a bit too often.** That's the centre bias: once D is near 0, the look-ahead law keeps choosing k = 0. It's a state effect (through D), not a memory in the kick string itself.

## E2. The look-ahead law (`scripts/e2_435.py`, `raw/E2_lookahead.txt`)

**The idea.** Given D_t = x, the kick k decides where D_(t+1) = r·x + k lands. If the future is "fresh," the landing point should be weighted by the stationary density there, which gives P(k | x) ∝ ρ(r·x + k). I estimated ρ by histogram on half of each orbit and tested on the other half (cross-fitted, both ways).

**B₃,₂ (ξ\*\*\*):**

| D bin | −1.85 | −1.44 | −1.03 | −0.62 | −0.21 | +0.21 | +0.62 | +1.03 | +1.44 | +1.85 |
|---|---|---|---|---|---|---|---|---|---|---|
| measured | 0.154 | 0.234 | 0.284 | 0.266 | 0.282 | 0.277 | 0.271 | 0.282 | 0.232 | 0.161 |
| look-ahead | 0.079 | 0.182 | 0.266 | 0.277 | 0.279 | 0.275 | 0.276 | 0.270 | 0.191 | 0.088 |

**Why the middle is flat at 0.278 (PROVED inside the model).** With seven kicks spaced 1 apart and ρ spread over |D| < 3.3, Σ_j ρ(x + j) is a periodisation of a smooth density. It sits between 0.92 and 1.05 (measured), so P(0 | x) ≈ ρ(9x/8). ρ is flat across the middle at **0.275**, and that's the plateau. The average 1/4 is "0.275 in the bulk, falling to 0 at the window edges." 361's density value at 0 and 393's plateau are the same number.

**B₅ (one orbit per cell):**

| D bin | −0.82 | −0.64 | −0.45 | −0.27 | −0.09 | +0.09 | +0.27 | +0.45 | +0.64 | +0.82 |
|---|---|---|---|---|---|---|---|---|---|---|
| measured | 0.320 | 0.320 | 0.453 | **0.733** | **0.669** | **0.707** | **0.694** | 0.383 | 0.332 | 0.340 |
| look-ahead | 0.238 | 0.290 | 0.421 | **0.718** | **0.672** | **0.654** | **0.685** | 0.368 | 0.225 | 0.187 |

**Why B₅ is peaked.** ρ lives on |D| < 1.45 and is ≈ 0.445 in the middle. For x near 0, the landings 5x/4 ± 1 sit out at ±1, where ρ is thin. So P(0 | 0) = ρ(0)/(ρ(−1) + ρ(0) + ρ(1)) ≈ 0.7. The periodisation here swings 0.56–1.56, nowhere near 1. That's the whole difference between the two machines. **The centre bias is the narrow defect window meeting a unit kick lattice.** At the shoulders (x ≈ ±0.45), 5x/4 ∓ 1 lands back near the middle, the competing kick wins, and P(0) drops to 0.37–0.45.

**Fit quality.**
- B₅ Brier score: 0.2211 for the model vs 0.2500 for the constant.
- B₃,₂: 0.1862 vs 0.1874. That's a small gain, as it should be, since the bulk is flat.
- C4: shuffling D against the kicks removes the gain (0.1939 vs 0.1874).
- The model's misses are at the outer edge bins, where the 200-bin histogram can't resolve ρ's drop.

## Lethal controls (`scripts/ctrl435.py`, `raw/CTRL.txt`: ALL PASS)

| control | what would kill it | result |
|---|---|---|
| C1 | tank engine disagrees with 383's engine | ringdown histograms B = 10..24, both relays: 0 mismatching boxes |
| C2 | DFS residue law wrong | brute force over every m < q^B (relay B = 5, 6; B₅ B = 8, 9): residues mod q⁵ and ringdowns identical |
| C3 | memory detector blind or trigger-happy | shuffled kicks: 1/60 lags out; planted sticky chain: lag-1 +0.079 vs band 0.013, caught |
| C4 | look-ahead "fit" is an artefact | shuffled D: no gain over the constant |

## Claim ledger

| claim | tag |
|---|---|
| 383's E[Z²] reproduced (4.805 / 1.212) | COMPUTER-ASSISTED |
| 75% of the relay's ΣZ² sits in B = 23–25; without them E[Z²] = 1.48 | MEASURED |
| Tank law mod 8ᵏ smoother than random for most B | MEASURED |
| Mod-4 tank law = tot/4 + (x+1, −x, −x, x−1), B = 10..30 | COMPUTER-ASSISTED (exact counts); general proof OPEN |
| x_25 = 24,660 resonance; cause | MEASURED; OPEN |
| Chain floor 5/3 (relay) matches deep cells 1.5–1.6 | MEASURED |
| No kick memory on ξ\*\*\* to lag 60; geometric runs | MEASURED |
| B₅ long-run excess is a state (D) effect, not memory | MEASURED + HEURISTIC |
| Look-ahead law P(k \| x) ∝ ρ(rx + k) | HEURISTIC model, MEASURED fit |
| B₃,₂ plateau = ρ(0) via periodisation ≈ 1 | PROVED given the model; numbers MEASURED |

## What I'd weld next

1. **Dissect x_25.** List the tapes behind the B = 25 tilt and look for the shared low-digit prefix. If it's a carry coincidence in 9ᴮ mod 8ᵏ, the next resonant boxes can be predicted in advance.
2. **A proof of the mod-4 identity.** (x + 1, −x, −x, x − 1) smells like the relay mirror (d ↦ 2 − d mod 8) acting on the tank. It may also be the relay's version of B₅'s "2^(B−1) − 1" identity from 383.
3. **Look-ahead with a real ρ.** Use 361's exact defect density, not a histogram, and push the B₅ model out to the edges. The peak value 0.7 should then come out in closed form.

## Files

| file | what |
|---|---|
| `scripts/tankres435.c` | all-tapes DFS: tank residues mod q⁵ and ringdowns per B |
| `scripts/p0ana435.py` | reproduction, E[Z²] decomposition, dispersion, mod-4 law |
| `scripts/e1_435.py` | kick sequences, autocorrelation to lag 60, run tails |
| `scripts/e2_435.py` | look-ahead law, cross-fitted |
| `scripts/ctrl435.py`, `scripts/verify435.py` | controls; live re-check |
| `raw/P0_relay9_res.bin`, `raw/P0_b5_res.bin`, `raw/P0_*_ring.txt`, `raw/P0_analysis.txt`, `raw/E1_*`, `raw/E2_lookahead.txt`, `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`, `raw/verify.txt` | outputs |
