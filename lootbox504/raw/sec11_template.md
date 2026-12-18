## 11. Addendum: Builds 475–504 (the Build-500 milestone campaign, written at Build 504)

This section is new at Build 504. Sections 0–10 above are carried forward verbatim from `MASTER_BRIEF_278_474.md`, which is kept on disk unchanged, as are the 278–410 and 278–444 briefs. Every line below was read off the build's own report, and every number carries its status tag. **The headline is unchanged: no build broke the wall.** The empty cell still holds the same two aperiodic statements: no unbounded family of 2ⁿ ∈ 𝒞₃ (#406), and "every B₃,₂ relay from a positive integer is finite". What changed is that both half-locks of the seam are now built from exact gears (Key 6.0), the #406 weight floor reached 52 for every n, the campaign has a 40-entry atlas, the seam preprint has a version 2, and the clean gate now reaches build 502.

### 11.1 Catalog entries, one per build

- **475, the switch refund.** Every K-letter word owns one class mod 2^(3K−1), r_w = 9^−(K−1)(3·8^(K−1) − C_w), and the switch law v₂(9^ℓu + (e′ − e)/4) = 3·(next run) makes every word cost exactly 3K − 1 bits (PROVED). The size refund is a fair 3-bit digit coin, P(zero) = 1/4, blind to switches (MEASURED). The (+5, +17) relay's 1.66 slope was a mirage: to K = 46 it sits at about 2.06 (COMPUTER-ASSISTED).
- **476, horizon-free block factor.** With the height H fixed, the ghost's worst 8-block factor is set by H alone (0.15, 0.35, 0.51, 0.78, 0.83 for H = 8..18), so 445's contraction was a horizon effect (COMPUTER-ASSISTED). Honest B₃,₂ stays ≤ 0.502 / 0.223 at H = 18, d ≤ 10, but drifts up with depth at fixed H (MEASURED).
- **477, the ρ⁴ shot bound.** shot ≤ 2(max|D − D̄|/g_j)/√N_d with N_d = Z_d(ρ²)²/Z_d(ρ⁴) (PROVED), true on all 774 archived points; it decays ×0.88 per level on B₃,₂ and sits flat on the ghost (COMPUTER-ASSISTED). Cutting the top four trunk levels removes about two-thirds of the cross terms (MEASURED). The age prefactor grows, 20–400× at j ≥ 4.
- **478, pre-seam caps.** Size cap k_max(d) from the exact ladder (PROVED); exhaustive caps ≤ 8 to weight 28 and ≤ 16 at weight 46 (COMPUTER-ASSISTED); over all optimal inputs m = 35..78 the longest pre-seam zero run is 10, not 8. τ_m\* independently re-certified for m = 79..82 (50, 50, 50, 51); m = 83..86 ran out of the cap.
- **479, the projected switch cube.** F_K = {r₀ + Σε_jD_j}, D_j = −(e₇ − e₃)8^j9^(−(j+1)) (PROVED); the ghost shadows are the unique closest pair at gap |e₇ − e₃| (COMPUTER-ASSISTED, K ≤ 23); bulk gaps grow at (8/3)^K (MEASURED).
- **480, the seam checkpoint.** `seam55_check.py`: 48/48 with `--full`, in about 1.5 s of wall time.
- **481, the blind ray from the side.** The 3-adic lens never goes blind: the normalized window hits every unit class mod 3^t exactly once (PROVED). Every a ≡ 0 (mod 1458) up to 2.9 trillion dies (COMPUTER-ASSISTED).
- **482, weight 52 closed.** All 9,323 open L = 72 cells are certified at threshold 52 in about 21 minutes: **wt₃(2ⁿ) ≥ 52 for every n > 8** (COMPUTER-ASSISTED).
- **483, shadow ray ≥ 18.** The moduli {72, 84, 96, 108, 120, 144} have pairwise gcd ≥ 12, so the one-residue lemma runs to k = 12 and the ray loses 16 and 17 zeros (COMPUTER-ASSISTED).
- **484, co-weight 12 leaves.** Profiled, not sped up: shared tables cost 4.5 s of a quarter hour. 0 leaves finished; the job is priced (MEASURED).
- **485, the deep board.** Below 10¹², only 65537 and 1492993 have 2¹⁰ in the 3-clock and a 2-clock dividing 2⁹·3⁶ (COMPUTER-ASSISTED). Every other deep prime needs a ×5 or ×17 lift.
- **486, six bits against three trits.** The full stage A dies in 158 s; the a = 0 branch is exactly {739, 811, 2191, 2215, 8749, 4,785,157}; stage B forces g, h ≤ 17 (COMPUTER-ASSISTED).
- **487, the reach polynomials.** R₃,₁(n) = 1 + n(n² − 2n − 4)/2 and the 8,193 polynomial hold for every even n ≥ 8, by a finite carry machine (PROVED + COMPUTER-ASSISTED); all 30 masked polynomials with r ≤ 5 too. The 641 lock cuts the join 68.9× (MEASURED).
- **488, the all-d overlap window.** F_{d+1} ≤ 0.970415·λ₊^(d+1) on the window for every d ≥ 7, and a third-period twin (PROVED, rigorous cells). The generic part of the period is OPEN, so 0.897791 stands and 0.8927645 is CONDITIONAL.
- **489, the high half by FFT.** ρ_k exact to k = 14 (COMPUTER-ASSISTED); every ℓ¹ grouping still loses.
- **490, the largest gap by hand.** The largest-gap formula δ_{k−1} − (r − 1)δ_k needs no computer step (PROVED), so 461's floor is a theorem; w_min(2ⁿ) ≥ 9 for every n = 65..84 (COMPUTER-ASSISTED); the dips at 70, 72, 78, 80 are OPEN.
- **491, the (971, 1539) door.** No positive integer lands on it or any later rung (PROVED + COMPUTER-ASSISTED); the age-48 hazard rise is an integer-only effect (PROVED, MEASURED at 10⁹).
- **492, the greedy rise.** g is never eventually periodic (PROVED); 9,511 forbidden gaps re-derived to 199,600 (COMPUTER-ASSISTED); a 30× fatter window for the infinitely-many-forbidden-gaps conditional (PROVED reduction).
- **493, weight 24.** The on-chain birth law is a one-line closure (PROVED); no local remaining-bit bound is sound (COMPUTER-ASSISTED); the incumbent 275 is unbeaten on 40.9% of weight 24 (COMPUTER-ASSISTED, partial).
- **494, open growth above q/2.** 2.0656 (5/4), 3.3428 (7/4), 4.00616 (9/8), each > q/2 (PROVED + COMPUTER-ASSISTED); one piece per word on 5/4 and 9/8, S_closed/S_open ≤ 1 + 2n/q (PROVED). Finiteness of c_closed/c_open stays CONDITIONAL.
- **495, the swap gap everywhere.** d₀ ≥ 3 by size on 45–80% of all slices forever (PROVED), exactly on every slice to L = 5000, and no new cycles to L = 50 (COMPUTER-ASSISTED).
- **496, three mirror machines.** 9/8, 5/4, 7/4 each have one free mod-4 dial; 2^(B−1) − 1 odd tanks on all three (PROVED); counts to B = 36; the near-integer trigger is not supported (ρ = +0.21, p = 0.96, MEASURED).
- **497, the streaming beam.** W = 131,072 reaches L(150) = 23,379 with 79 new certified floors K = 42..150 (COMPUTER-ASSISTED); memory targets NOT MET (852 MB). Cone census Tmax(66) = 61 (COMPUTER-ASSISTED); B = 67..72 priced.
- **498, the kin lattice.** D ≠ 0 for every word pair, so no merge behind the kin wall (PROVED). Word-pair bound 0.32–0.38 (p = 5) and 0.42–0.54 (p = 7) against A\* = 0.8465 (COMPUTER-ASSISTED); 15x+1 foliage grows but its weighted means don't beat 7x+1's (MEASURED).
- **499, the exact grid.** A deterministic pair operator, honestly short of its target (0.9172 at N = 32 against 0.9422, MEASURED). 19 more decade-18 slices: bounds stay T_cell ≥ 137, T\* ≥ 134 (COMPUTER-ASSISTED); deep cells sit far from the minimum gap (0.137 vs 0.386, MEASURED).
- **500, Key 6.0.** `KEY6_SPEC.md` and `key6_arena.py`: 114/114 in 0.7 s CPU, 122/122 with `--full`. The score stays strict 5/7, workshop 6/7; both open sentences restated sharply.
- **501, the atlas.** `ATLAS_1_500.md`: 40 PROVED / COMPUTER-ASSISTED results in five chapters, every pinned constant found verbatim in its origin report; checker 66/66.
- **502, the seam preprint v2.** `BI_ENDED_CARRY_SEAM_v2.tex` / `.md` = v1 + 16 anchored edits, author Brendon James Thomson, concept DOI 10.5281/zenodo.25303789, v1 10.5281/zenodo.25303790; 17/17. No TeX engine in the container, so no PDF.
- **503, the clean gate to 502.** `clean_gate503.py` is 472's gate with its folder pattern widened (472's `4[1-7]\d` silently skips 480–502). Result: **{GATE_TOT}/{GATE_EXP} live checks across {GATE_SUITES} suites, {GATE_FILES} archive files re-hashed, 0 changed / 0 new / 0 missing**, three fault injections caught (COMPUTER-ASSISTED).
- **504, loot box.** This brief, `LOOTBOX_504.md`, the git-readiness audit and the SHA-256 manifest for Zenodo v2, and the combined write-ups 475–504.

### 11.2 Benchmark upgrades, 475–504

| Benchmark | Before | After (build) | Tag |
|---|---|---|---|
| #406 weight floor wt₃(2ⁿ) | ≥ 50, ≥ 52 on 250 cells (452) | **≥ 52 for every n > 8** (482) | COMPUTER-ASSISTED |
| 2⁸ shadow ray | ≥ 16 zeros (453) | **≥ 18 zeros** (483) | COMPUTER-ASSISTED |
| co-weight D − 13 global | leaf tree open (453) | priced, not sped up (484) | OPEN |
| six-bit, three-trit | 22 values, stage A open (457) | a = 0 closed, stage A and B dead (486) | COMPUTER-ASSISTED |
| signed reach polynomials | measured to n = 30 (456) | every even n (487) | PROVED + C-A |
| Rung 3a window | numeric (458) | ≤ 0.970415·λ₊^(d+1), every d ≥ 7 (488) | PROVED |
| exact w_min(2ⁿ) | n ≤ 64 (461) | ≥ 9 for n = 65..84 (490) | COMPUTER-ASSISTED |
| largest-gap formula | measured input (461) | hand proof (490) | PROVED |
| half tube K = 24 | — | 275 unbeaten on 40.9% (493) | C-A (partial) |
| open growth on p/q tubes | conditional (465) | > q/2 on 5/4, 7/4, 9/8 (494) | PROVED + C-A |
| swap gap d₀ ≥ 3 | 120 slices (466) | 45–80% of all slices forever; every slice to L = 5000 (495) | PROVED + C-A |
| odd tanks 2^(B−1) − 1 | B₅ (430) | 9/8, 5/4, 7/4 (496) | PROVED |
| beam / Emax(150) | 23,051 (431) | **23,379** at W = 131,072 (497) | COMPUTER-ASSISTED |
| B₃,₂ cone census | B ≤ 64 (468) | Tmax(66) = 61 (497) | COMPUTER-ASSISTED |
| decade-18 slices | 14 (471) | 33 (499) | COMPUTER-ASSISTED (partial) |
| τ_m\* independent horizon | m ≤ 78 (449) | m ≤ 82 (478) | COMPUTER-ASSISTED |
| (+5, +17) ladder | 1.66 slope (448) | to K = 46, slope ≈ 2.06 (475) | COMPUTER-ASSISTED |
| Key score | Key 5.0: 5/7 (450) | Key 6.0: 5/7, rebuilt half-locks (500) | PROVED (count) |
| live gate | 1,285/1,285 (474) | **{GATE_TOT}/{GATE_EXP}** (503) | COMPUTER-ASSISTED |

### 11.3 Audit 269 placement, 475–504

| Bucket | What landed |
|---|---|
| **A** (local / meta) | word bijection and switch refund (475); horizon-free bookkeeping (476); ρ⁴ shot bound (477); size cap (478); switch cube (479); 3-adic window bijection (481); carry-machine polynomials (487); window theorem and twin (488); largest-gap hand proof (490); never-periodic g (492); on-chain birth law (493); relabelling and one-piece lemmas (494); size lemma for the swap gap (495); minus-one law on three machines (496); D ≠ 0 behind the kin wall (498) |
| **B** (heights) | the (971, 1539) door (491); deep-board prime hunt to 10¹² (485) |
| **C** (statistics) | fair digit coin (475); depth drift (476); trunk split (477); 641 lock (487); 5.7% self-feeding (492); near-integer trigger trial (496); foliage means (498); pair operator (499) |
| **D** (finite window) | weight 52 for every n (482); ray 16–17 (483); six-bit stages (486); w_min brackets 65..84 (490); K = 24 partial (493); L = 5000 strip (495); cone to B = 66, 79 floors (497); decade-18 slices (499); τ\* to 82 (478) |
| **Executable** | seam checkpoint (480); Key 6.0 arena (500); atlas checker (501); v2 preprint checks (502); clean gate to 502 (503); this loot box (504) |
| **Empty cell** | Untouched |

### 11.4 Executable state at Build 504

- `key6milestone500/scripts/key6_arena.py --verify`: 114/114 in about 0.7 s of CPU; `--full`: 122/122.
- `hundreds501/scripts/atlas_verify501.py`: 66/66.
- `seampaper_v2_502/scripts/verify502.py`: 17/17.
- `cleangate503/scripts/clean_gate503.py OUTDIR 502`: {GATE_TOT}/{GATE_EXP} live checks across {GATE_SUITES} suites; archive untouched.
- Every folder 475–504 carries `raw/harness.txt` (SELFTEST PASSED) and `raw/namescan.txt` (NAME SCAN CLEAN).

### 11.5 Where 475–504 live

| Build | Folder | Main artefact |
|---|---|---|
{WHERE_ROWS}
