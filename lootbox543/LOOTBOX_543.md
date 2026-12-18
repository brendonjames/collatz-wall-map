# LOOTBOX 543: what Builds 505–543 dropped on the bench

Thirty-nine builds, two pages. Every line is tagged, and every number is in its build's own report. The wall is still standing. What's piled up in front of it is a lot more exact.

## BOX 1: NEW PROVED THEOREMS AND CLOSURES (505–543)

- **H_max(24) = 275 over all of ℕ.** 557,408,600,212 nodes, every one walked (505, PROVED + C-A).
- **Six bits against three trits: exactly 22 values.** The largest is 4,785,157 (506, PROVED + C-A).
- **The relay is the carry.** (S_t − r)/8^t = −9^(−t)(y_t + 5). The carry automaton and the forward free run are one machine (510, PROVED).
- **Switches cost bits, always.** Each fixed number of switches costs exponentially many bits (511, PROVED).
- **Drain recursion.** Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r) on every node (512, PROVED + C-A).
- **Slack threshold θ\* = 4γ** (514), **compression wall δ\* ≈ 0.0536** (515), **calendar period 2^(3+3j)** (517), **fuel drops by exactly one per free step** (518). All PROVED.
- **One invariant for every 9/8 relay.** v₂(e₇ − e₃) = 2, with 2^(K−1) corners (519, PROVED).
- **τ_m\* certified for every m ≤ 86** (516, C-A). **The free-run ladder reaches K = 64** (520, C-A).
- **Two-ended pin on the swap strip.** For |k| = 1, gap ≤ mL + 8U (535, PROVED). Clean to L = 25,000 (C-A).
- **Exact fat-window density**, and the forbidden list is exact to 10⁶ (532, PROVED + C-A). **Three gaps by hand** (531, PROVED).

## BOX 2: KEY 6.0 → KEY 7.0 SEAM SCOREBOARD

| Key | strict | workshop | referee | what moved |
|---|---|---|---|---|
| 6.0 | 5/7 | 6/7 | 114 (122 full) | lattice identity, switch refund, size cap |
| 6.1 | 5/7 | 6/7 | 150 (153 full) | all-s floor, anti-shadow, drain recursion |
| **7.0** | **5/7** | **6/7** | **193 (197 full)** | period, slack factor, over-delivery, relay invariants; τ\* to 86; ladder to 64 |

The score doesn't move, because no build proved an all-K or all-depth sentence. The sentences did shrink:

- **5a:** slope 2 for every K. This is the same sentence on every relay (519).
- **5b:** one landing statement mod a small power of 2. It comes in three equivalent costumes: cell imbalance < 0.0754, a zero coin calendar, and a bounded fuel gauge. All three are measured true on B₃,₂ and false on the ghost (OPEN).

## BOX 3: UPDATED #406, HALF-TUBE, CONE AND BEAM BENCHMARKS

| benchmark | now | tag |
|---|---|---|
| 2⁸ shadow ray | **≥ 19 zeros** (523); 20 is OPEN | C-A |
| weight 54 | 1,450 / 30,465 cells, all 665 weakest (522) | OPEN, priced at 6 h |
| co-weight 12 top leaves | all 19 closed (524) | C-A |
| R = 5 ray, a ≡ 0 mod 1458 | clean to 1.866·10¹³ (525) | C-A |
| half tube K = 25 | incumbent 279, champions' root closed (536) | C-A partial |
| decade 18 | 53 slices; T_cell ≥ 137, T\* ≥ 134 (539) | C-A partial |
| Emax(150) | 23,379, now hit at two widths; 15 new floors K = 28..135 (537) | C-A |
| cone census | Tmax(67) = 61, exact, against T\*(67) = 60.26 (537) | C-A |
| w_min(2^69) | ≥ 10 (531) | C-A |

## BOX 4: SURPRISES AND PLOT TWISTS

- **Doubling the beam bought exactly zero at K = 150.** W = 262,144 finds the very same seeds as W = 131,072 from K = 136 on. The gains per doubling ran 61, 115, 0. Width has stopped being the bottleneck; the scoring rule is (537).
- **The exact atom ladder isn't sparse.** 17,490 distinct lengths by step 4. Gridding finer was the better bet: B₅ gets to within 0.009 of its target (539).
- **15x+1 runs on a supercritical lineage chain** (ρ = 1.00379), while the lineage-free chain sits at exactly 1 for every m. All the excess lives in memory (538).
- **The deepest decade cells drift toward the minimum gap.** The gap-2 share runs 0.24 → 0.40 as T_cell climbs (539).
- **Lifted twins are invisible to every lens** (526). The ×17 lenses read t, but they can't close weight 10.
- **(+5, +1) is (+5, +9) plus 4**, exactly, at every K to 54. Five relay classes are really three (519).

## BOX 5: ZENODO V3 UPLOAD NOTE, AND THE TOP 3 FRONTIER TARGETS

**Upload.** The files are `seampaper_v3_541/BI_ENDED_CARRY_SEAM_v3.tex` and `.md`, author Brendon James Thomson, as a new version under concept DOI 10.5281/zenodo.25303789 (v1 is 10.5281/zenodo.25303790).

- The manifest is `lootbox543/raw/E3_zenodo_v3_manifest.txt` (SHA-256).
- The gate record is `cleangate542/raw/gate542/`: **2,996/2,996** live checks, archive untouched.
- No PDF was built here (no TeX engine); compile it where TeX is present, as 507 did.
- Nothing was committed or pushed. The chaptered commands are in `lootbox543/raw/P0_git_ready_505_543.txt`.

**Targets.**

1. **Weight 54 for every n.** It's a priced 6-hour job (522), and the last #406 floor in reach.
2. **The 5b landing statement at one more depth**, by hand. The calendar route (517) is the shortest: prove the coin-level sum is zero at j = 5.
3. **A new beam score, not a wider beam.** 537 shows width is saturated; a lineage-aware score is the next lever on Emax.
