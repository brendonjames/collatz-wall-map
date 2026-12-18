# LOOTBOX 474: the seam campaign, builds 445–474

Thirty builds, run one at a time. Every number below replays live in one command: **1,285/1,285 checks across 64 suites, PASSED**, and the archive is byte-for-byte untouched (7,660 files re-hashed: 0 changed, 0 new, 0 missing). **Headline: the wall still stands.** The empty cell is now pinned to one place, the seam, and we've written it up.

---

## BOX 1 — NEW PERMANENT THEOREMS AND BOSSES KILLED (445–474)

| Loot | What it says | Build | Tag |
|---|---|---|---|
| **Sign-quadrant law** | Every periodic-word fixed point sits in [−e_max, −e_min]. On B₃,₂ only the ghosts −5 and −9 run a periodic word forever. | 448 | PROVED |
| **No periodic free run** | No positive integer coasts forever on an eventually periodic word. s switches cost about 8^(K/(s+1)). | 447 | PROVED |
| **k-block identity** | P(v) = Σ (W_u/W_v)²·P(u), exact at any depth. It kills the 0.995 outlier: worst 8-block factor ≤ 0.502. | 445 | PROVED + C-A |
| **Mod-4 tank law** | C_B mod 4 counts = 2^(B−2) + (x+1, −x, −x, x−1) for every B ≥ 2, via the mirror z ↦ −14 − z. | 467 | PROVED |
| **Gap theorem** | One greedy {2,3} step removes ≥ log₂m − 16.00 bits, out to 10¹³⁰⁰⁰ bits. | 461 | PROVED + C-A |
| **Log-oracle constant** | Q_free ≈ 0.2188663·a_(k+1). Odd k is the positive-cycle side. **C₀ ≥ 13,044.40.** | 460 | PROVED + C-A |
| **Detour law** | lifetime ≤ L_q + 4, sharp. The old "≤ 17" dies at q = 3344. | 463 | PROVED |
| **One chain of births** | Every newborn half-tube cell lies on one chain, and C(½) = 3/M in closed form. | 464 | PROVED + C-A |
| **Bite birth** | A cell is born biting iff λ < 1 − 1/p. | 470 | PROVED |
| **Cousins never merge** | Their difference is −1/4, forever. | 469 | PROVED |
| **Four seam no-gos** | Congruences, ring enlargement, real shadows and cycle sizes are each blind to the seam. | 473 | PROVED |
| **Bosses down** | H_max(23) = 258 (100%) · w_min(2ⁿ) exact to 64 · m_K to K = 44 · τ\* to 78, twice · shadow ray ≥ 16 zeros · co-weight-12 tail 432/432 · decade-17 mirror T\* = 135 | 464, 461, 447, 449, 453, 471 | C-A |

## BOX 2 — KEY 4.0 → KEY 5.0 SEAM SCOREBOARD

| Lock | Key 4.0 | Key 5.0 | What moved it |
|---|---|---|---|
| 1–4 lethal controls (C1, TWIN98, ghosts, B32P/B₅/5x+1) | 4/4 | 4/4 | carry tax still separates all four |
| 5a post-seam (free runs) | ½ | ½ | **m_K ladder** to K = 44 (log₂m_K/K ≈ 2.0); periodic and bounded-switch runs dead |
| 5b pre-seam (wave contraction) | ½ | ½ | **k-block split** 0.502 / 0.223; **ball covariance**: calendar period 8^j, phase sum 0, leftover ≤ 2.8 balls; **carry-tax horizon** τ\* to m = 78, two engines |
| 6 sign alignment | ½ | **1** | **sign-quadrant law**, 30/30 relays split on the line |
| **score** | 4/6 strict | **5/7 strict, 6/7 workshop** | referee 58/58 in 1.2 s |

The two open sentences are the two ends of the seam. **5a:** no aperiodic, infinitely-switching eternal free run. **5b:** a depth-uniform block bound below 1.

## BOX 3 — UPDATED #406, HALF-TUBE, CONE AND RUNG 3a BENCHMARKS

| Board | Now | Was |
|---|---|---|
| #406 weight floor | **≥ 50** for all n > 8; **≥ 52 on the 250 hardest cells** (rest priced at about 21 CPU-hours) | ≥ 50 |
| #406 co-weight | ≤ D − 12 global; ≤ D − 44 off-ray; co-weight-12 tail 432/432 dead | same + tail sampled |
| 2⁸ shadow ray | **≥ 16 zeros** below the top trit | ≥ 14 |
| one-copy lifted twins | dead at every (i, m), weights 8 and 10, to 10¹⁰⁰⁰ | base points only |
| half tube | H_max(23) = 258 at 100%; c_open = 3/M; resonance = one chain per width | 21.7% |
| mirror tube | decade-17 T\* = 135; ladder 7 … 135; decade 18 ≥ 134 (partial) | — |
| B₃,₂ cone | exact census to B = 64; mean-gauge beam 22,626 at W = 4096 | 22,534 |
| Rung 3a | ceiling = √(λ/4), λ = 3.188092634(4), the ridge operator's top eigenvalue | 0.89276 numeric |
| {2,3} units | w_min(2⁶³) = w_min(2⁶⁴) = 10; only dip in 1..64 is n = 62 | to 62 |

## BOX 4 — SURPRISES AND FALSIFIED HUNCHES

- **"Lens sieves will finish the run-count zero sector."** Falsified: a ≡ 0 mod 18432 is blind at every clock (451).
- **"The 5461 door is a back road to (1636, 2593)."** Falsified: it's nine times too soft (462).
- **"z-summation will crack κ_k."** Dead end. The high factors still cost 2^(k−h) (459).
- **"Per-parent caps restore beam diversity."** No. Every cap loses to uncapped, but under caps the mean gauge beats the peak gauge (468).
- **"The pinning trick runs forever."** It expires at exactly 7 upper zeros (453).
- **Surprise:** 8,193 is a polynomial wearing a power-of-two costume (456).
- **Surprise:** the 0.8673 was a third-period echo, and the 0.89276 ceiling is an honest eigenvalue (458).
- **Surprise:** the old verifiers quietly rewrite 46 files every time they run. Without 472's copy-and-bind gate, every replay would dirty the archive.

## BOX 5 — PREPRINT + DOI LAUNCH CHECKLIST, AND TOP 3 FRONTIER TARGETS

**Launch checklist (all by hand. Nothing was pushed, tagged or uploaded):**
1. [ ] Compile `seampaper473/BI_ENDED_CARRY_SEAM.tex` with `pdflatex` twice on a machine with TeX. The structural check passed here, but there's no compiler in this container. Eyeball the 7 tables.
2. [ ] Read `lootbox474/raw/P0_git_ready_412_474.txt`. Verdict READY: 0 executables and 0 files above 95 MB. 5 small pickle/numpy data files are fine to track or ignore.
3. [ ] Run its three chaptered `git add` / `git commit` blocks in your clone (412–444, 445–468, 469–474 + `MASTER_BRIEF_278_474.md`).
4. [ ] Optional: `git tag -a v4.474`, push, then archive the tagged release for a DOI. Put the DOI in the .tex title block.
5. [ ] Before any upload, re-run `python3 -I -B readonlygate472/scripts/clean_gate472.py <outdir outside the project> 473` and confirm PASSED (it read 1,285/1,285 at 474).

**Top 3 frontier targets:**
1. **Weight 52 for every n.** About 66 min at L = 78 plus about 20 h at L = 108. It's a priced job, not a research problem. A faster L = 108 kernel would also open D − 48 off-ray.
2. **Lock 5b, depth-uniform.** Prove sup over depths of the worst 8-block factor < 1. The calendar subtraction (446) says the noise is O(1) balls, and the proof has to make that uniform.
3. **The seam glue.** Bound how many digits a carry chain can carry across m\* from the pre-seam side to the post-seam side. None of the four decoupled tools sees it (473). That's the actual wall.
