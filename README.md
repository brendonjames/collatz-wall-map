# The Wall: Obstruction Map & AI Stress-Test for the 3x+1 Problem and Problem #406

An open-source map of the mathematical obstructions blocking a proof of the **3x+1 problem** (does every positive integer reach 1 under x ↦ x/2 for even x, x ↦ 3x + 1 for odd x?) and **Problem #406** (is 2ⁿ ever written with only the digits 0 and 1 in base 3 once n > 8?). It doubles as a negative-result benchmark for frontier AI models.

*Maintained by Brendon James Thomson, former Pure Mathematics PhD student at the University of Toronto.*

**Current state: through Build 635.** The repository carries the full working archive from Build 278 on, with every build's report, scripts and raw output. Volumes 1–4 (Builds 97A–277) remain as the PDFs below. For a one-page read of where everything stands, start with [`paperclose632/CAPSTONE_SUMMARY_632.md`](paperclose632/CAPSTONE_SUMMARY_632.md). The latest clean gate (Build 635, over Builds 416–634) passes at 6698/6700 with the archive untouched. The two missing checks are logged deviations with named causes: one restored timing log whose contents are right and whose date is not ([`dategate633/build633.md`](dategate633/build633.md)), and three approved edits to Build 400 scripts ([`approvededit634/build634.md`](approvededit634/build634.md), [`key2paths635/build635.md`](key2paths635/build635.md)).

---

## Core Rule

This repository does **not** accept full proof claims. We only accept:
1. **Obstruction Maps:** Documenting a mathematical framework thrown at 3x+1 or #406 and the exact structural, spectral, or exponential-equation wall where it breaks.
2. **Formalized Sub-Lemmas:** Clean reformulations, unconditional partial results, or exact algebraic reductions.
3. **AI Benchmark Runs:** Testing whether frontier models recognize the wall or hallucinate bogus proofs when subjected to lethal negative controls.

---

## The Wall Map (Builds 97A–635)

- **Volume 1 (Builds 97A–202):** [Shop Log & Statistical Graveyard](vol1-collatz-shop-log.pdf). The empirical lab log, the exact laws, and the six statistical traps that killed our false positives.
- **Volume 2 (Builds 203–248):** [The Coupling Seam and the Minimal Core](vol2-coupling-seam-monograph.pdf). Formal structural obstructions, base-6 light-cone board dynamics, unconditional theorems, and the real half-circle shadow $Z$.
- **Volume 3 (Builds 249–272):** [Obstruction Taxonomy & Global/Non-Abelian Closures](vol3-obstruction-taxonomy.pdf). It puts 3x+1 and #406 around the Free/Forced Seam, audits all prior builds into Buckets A–D, and closes three more families: delayed potentials (Build 270), overlaps of the 2-adic and 3-adic digit-generating functions (Build 271), and non-abelian tiling groups (Build 272).
- **Volume 4 (Builds 273–277):** [Frontier Instruments, Profinite Ghosts & The Exact Price of the Seam](vol4-frontier-seam-audit.pdf).
  - **Multi-center exponential interpolation.** Audited; proves the $`\log_3 N`$ trit-budget tie and $`\lvert 2^q - 3^p \rvert_3 = 1`$.
  - **Batched quadratic-phase transforms and carry-save deferral.** Degree-3 carry escape, symplectic $`W`$-AND lower bounds, and the #406 Window Lemma.
  - **Profinite / $`\Pi_1\text{–}\Pi_2`$ reductions.** $`\mathbb{Q}_{(6)}^{+}`$ discreteness separation, and #406's continuum of 3-adic ghosts.
  - **The Frozen-Seam Theorem.** $`2^{3^r - 1}`$ dies at exact trit $`r + 5`$ for all $`r \ge 4`$, via $`Q_\infty = -\frac{1}{2} - \frac{\log 4}{12}`$.
  - **The $`\frac{p - 1}{p}P + 1`$ linear-lift law.** Killed as a dynamics detector by the plain-halving wire control.
- **Volume 5 (Builds 278–411): [the working archive in this repository](#volume-5-builds-278411).** One folder per build, with the campaign brief at [`harness294/MASTER_BRIEF_278_410.md`](harness294/MASTER_BRIEF_278_410.md) and the graded problem set at [`harness294/BLINDSPOT_CHALLENGE.md`](harness294/BLINDSPOT_CHALLENGE.md). It contains:
  - sparse cones, and the $(4/9, 5/9)$ and $3/2$ tubes;
  - the universal seam schema;
  - all-base window potentials;
  - the skew-adic chart;
  - the arithmetic-geometry gauntlet;
  - the #406 floor ladder;
  - the Overlap Wall;
  - the carry-tax key.
- **Volumes 6–8 (Builds 412–543): the same layout, one folder per build.** The campaign brief is [`harness294/MASTER_BRIEF_278_543.md`](harness294/MASTER_BRIEF_278_543.md), and the two-page tour is [`lootbox543/LOOTBOX_543.md`](lootbox543/LOOTBOX_543.md). The landmarks are:
  - Keys 3.0 to 7.0, each with a live referee;
  - the seam preprint in three versions ([`seampaper_v3_541/BI_ENDED_CARRY_SEAM_v3.md`](seampaper_v3_541/BI_ENDED_CARRY_SEAM_v3.md); concept DOI 10.5281/zenodo.25303789);
  - the fifty-entry atlas ([`atlasv2_540/ATLAS_1_540.md`](atlasv2_540/ATLAS_1_540.md));
  - the clean gate ([`cleangate542/`](cleangate542/)).
  - Every report from 505 on is bundled in [`lootbox543/WRITEUPS_505_543.md`](lootbox543/WRITEUPS_505_543.md). Build 507's supplement zips are not in git; they can be rebuilt from these folders.
- **Builds 544–600: the same layout, one folder per build.** Three tours cover them: [`milestone551/LOOTBOX_551.md`](milestone551/LOOTBOX_551.md), [`milestone594/LOOTBOX_594.md`](milestone594/LOOTBOX_594.md) and [`milestone600/LOOTBOX_600.md`](milestone600/LOOTBOX_600.md). The campaign brief runs to Build 551 ([`harness294/MASTER_BRIEF_278_551.md`](harness294/MASTER_BRIEF_278_551.md)), and the atlas at that point is [`milestone600/ATLAS_1_599.md`](milestone600/ATLAS_1_599.md). The landmarks are:
  - co-weight 12 closed, so $\mathrm{wt}_3(2^n) \le D - 13$ for every $n > 8$ (Build 597, COMPUTER-ASSISTED);
  - the ceiling off the $2^8$ shadow ray moved to $D - 45$ (Build 596, COMPUTER-ASSISTED);
  - $w_{\min}(2^n) = 11$ at $n = 74, 75, 76$ (Build 598, COMPUTER-ASSISTED);
  - the eighth moment in closed form (Build 600, PROVED);
  - Key 7.3 and the clean gate over Builds 416–599 (Build 600).
- **Builds 601–635: the same layout, one folder per build.** The tour is [`milestone630/LOOTBOX_630.md`](milestone630/LOOTBOX_630.md), the reports for 601–630 are bundled in [`WRITEUPS_601_630.md`](WRITEUPS_601_630.md), and the current atlas is [`milestone630/ATLAS_1_629.md`](milestone630/ATLAS_1_629.md). The landmarks are:
  - $H_{\max}(25) = 279$ over every odd integer of binary weight 25 (Builds 616–618, COMPUTER-ASSISTED);
  - $\tau_{90} = \tau_{91} = 56$ (Build 602, COMPUTER-ASSISTED);
  - no primitive cycle of $3x+1$ or $5x+1$ with $L \le 64$ (Build 624, COMPUTER-ASSISTED);
  - the ceiling off the $2^8$ shadow ray moved to $D - 46$ (Builds 606 and 607, COMPUTER-ASSISTED);
  - three-bit weight 4 with exactly one odd trit exponent closed, with exactly 6 solutions (Build 632, COMPUTER-ASSISTED);
  - the lattice constant $\kappa(d) \le 0.750337$ for every $d \ge 10$ (Build 632, COMPUTER-ASSISTED); the overall Rung 3a rate does not move;
  - No-Go Wall #9: no operator that reads only a finite window of the carry plus the clock can prove the shallow strata decay (Build 631, PROVED + COMPUTER-ASSISTED).
  - Still open: $\tau_{92}$, co-weight 13 for first zero 1 to 4, seven-bit weight 3, and Lock 5b. The wall itself is not broken.

---

## Executive Thesis: The Three-Legged Wall (Audit 269)

Across 411 builds, every proof strategy tested fails to hold three legs simultaneously:
1. **Digits (Exact Arithmetic):** Valuations, carries, integrality, and phase/location.
2. **Real Size:** Positivity, magnitude, and the infinite zero-tail ("cold feed") above a positive integer's top bit.
3. **Pointwise Aperiodic Infinite Horizon:** A forward statement about every seed, past its own bit-length, along an orbit that need not repeat.

| Bucket | Content | Characteristic Failure |
| :--- | :--- | :--- |
| **A** | Digits only (mirror-blind) | Holds verbatim on negative integers ($-1, -5, -17$); cannot separate positive from negative dynamics. |
| **B** | Size only / continuum | Height bounds and real-line dynamics; blind to integrality at primes $p \ge 5$. |
| **C** | Blurred (averages, $L^1 / L^2$ magnitudes) | Reads moduli, not phases; loses a power of the scale (e.g., $X^{0.28}$ on #406) or hits the $\log_3 N$ trit-budget tie. |
| **D** | Finite / pointwise / periodic | Exact on fixed rungs, moduli, rational ghosts, or closed loops; never crosses the forced-zone seam for aperiodic orbits. |

**The Closure Axis (Vol. 3–5):** Every all-length theorem in the archive lives on the **closed side** ($\Pi_1$: cycles, periodic residue scans, single integers, rational profinite ghosts), where independence from a consistent base theory implies truth. The open problem lives in the **aperiodic residue** ($\Sigma_2$: potential runaways and forced-zone middle digits), where no finite certificate exists. **Volume 5 did not break the wall.** The empty cell (a pointwise forward statement about an aperiodic orbit) is still empty.

---

## Lethal-Control Gauntlet

Every build is audited against mandatory negative controls before any claim is recorded:
- **$5x+1$:** Loops at $1, 13, 17$ and apparent runaways ($7$ reaches $2^{290}$ in $2{,}000$ steps); catches tools blind to $\log_2 q < 2$ vs. $\log_2 q > 2$.
- **Negative $3x+1$ cycles ($-1, -5, -17$):** Genuine integer cycles of the same map; catches sign-blind (Bucket A) invariants.
- **Base 4 & Base 5 for #406:** Base 4 has infinitely many hits (every even $n$, nilpotent doubling); Base 5 tests whether an argument relies on anything specific to base 3 beyond $2$ being a $p$-adic unit.
- **$B_3$ vs. $B_{3,2}$:** Provably convergent cooldown machine vs. worst-block $9/8$ boundary case; catches "complexity" metrics that convergent maps also exhibit.
- **Plain halving ($x \mapsto \lfloor x/2 \rfloor$):** A bare bit-reading wire; catches spectral or transfer-operator lifts that price cyclic group scans rather than nontrivial dynamics.
- **Rational loop ghosts ($76/5$, $251/13$ in $\mathbb{Q}_{(6)}^{+}$):** Positive rational cycles of $T$ satisfying order, $2$-adic and $3$-adic integrality, and the closing product; isolates discreteness at primes $p \ge 5$ as mandatory.
- **Volume 5 key controls C1–C4** (Build 400): the full $3/2$ relay, the eternal twin TWIN98, $B_5$, and $5x+1$. Any proposed "key" must report its score on all four.

---

## Standing Benchmarks (Volumes 1–4)

- **3x+1 Loop Floor:** $10{,}781{,}274$ odd steps ($p_{16}$ convergent numerator of $\log_3 2$, with $q_{16} = 17{,}087{,}915$ total steps; Vol. 1, Build 118 & Vol. 4, Build 273).
- **Self-Contained Loop Length Bound:** $L \ge 125{,}743$ ($q_{12}$ convergent denominator of $\log_3 2$; Vol. 3, Builds 265 & 268).

---

## Volume 5 (Builds 278–411)

### Standing Trophy Table

*This table is the state at Build 411. Several rows have been improved since; the current values are in [`milestone630/ATLAS_1_629.md`](milestone630/ATLAS_1_629.md) and [`paperclose632/CAPSTONE_SUMMARY_632.md`](paperclose632/CAPSTONE_SUMMARY_632.md).*

Status tags follow the archive: **PROVED** (a complete argument), **COMPUTER-ASSISTED** (an exhaustive or certified computation, re-checkable), **MEASURED** (exact data, no proof).

| Front | Result | Build | Status |
| :--- | :--- | :--- | :--- |
| **#406, single power** | weight floor $\mathrm{wt}_3(2^n) \ge 48$ for every counterexample $n > 8$ | 405 | COMPUTER-ASSISTED |
| | co-weight ceiling $\mathrm{wt}_3(2^n) \le D - 12$ globally (tree + folded tail, coverage walk COMPLETE) | 399 | COMPUTER-ASSISTED |
| | co-weight ceiling $\le D - 41$ off the $2^8$ shadow ray | 405 | COMPUTER-ASSISTED |
| | all-padding relay lemma through $(193, 257)$: dead for every padding $k$ | 324, 405 | PROVED |
| | run count $R = 5$ closed except one three-pair ghost on the prefix `1110010` | 395 | COMPUTER-ASSISTED |
| **#406, several powers** | two-bit $2^i + 2^j \in \mathcal{C}_3$: weights $w = 1\ldots7, 9, 11$ closed for every pair | 318, 320, 357, 389 | PROVED + COMPUTER-ASSISTED |
| | three-bit: weights $w = 2, 3$ closed ($w = 3$: only $13, 37, 273$) | 359 | COMPUTER-ASSISTED |
| | four-bit weight 3: only $\{39, 85, 325, 2433\}$ | 391 | PROVED + COMPUTER-ASSISTED |
| **$3/2$ half tube** | every $\xi \in [1, 10^{18})$ leaves the lower half tube | 334, 360 | COMPUTER-ASSISTED |
| | upper tube swept on $(-10^{17}, -1]$ | 386 | COMPUTER-ASSISTED |
| | every odd seed of binary weight $S_2 \le 22$, any size, leaves within $253$ steps | 387 | COMPUTER-ASSISTED |
| | $c_{\mathrm{open}}$ to 80 digits; $c_{\mathrm{closed}} = 3.45918305654706262389\ldots$ to 70 digits | 383, 392 | PROVED |
| **3x+1 cone** | every $x_0 \ge 2$ with $S_2 \le 12$ drops within $1242$ steps (sharp) | 345 | COMPUTER-ASSISTED |
| | headroom-scored beam: $L(150) = 22{,}275$, slope $155.1$ | 408 | MEASURED |
| **$B_{3,2}$ relay** | every $y_0 \ge 10$ with $S_2 \le 28$ drops within $106$ returns | 344 | COMPUTER-ASSISTED |
| | $s_{\min}(86) = 53$: weight $\le 52$ buys at most $85$ relay steps | 370 | COMPUTER-ASSISTED |
| | shared-digit tube renewal with zero parameters: $C = 35.2$ ($B_{3,2}$) / $26.0$ ($B_5$) | 409 | MEASURED + PROVED seesaw |
| **Rung 3a (equidistribution)** | $98.84\%$ of units proved below $0.89276$ per trit | 403 | PROVED |
| | $\mathbb{F}_3$ top-monomial law: $F_3$ has full degree $2k - 1$ for every $k$ | 385 | PROVED |
| **Potentials** | every $\times 2^W$-invariant window potential vanishes, $\Psi_B \equiv 0$, in every base that is not a power of 2 | 323, 336 | PROVED |

### The No-Go Wall & Key Evolution

**No-go walls (tools that provably cannot cross the seam):**

| Wall | What it kills | Build |
| :--- | :--- | :--- |
| **Surjectivity of $\mathcal{C}_3$** | On the product modulus $3^m(3^L - 1)$, the low $\{0,1\}$ trits are hit surjectively, so no congruence obstruction exists at any weight. Every #406 floor has to come from a near-collision of powers or a lens on an explicit equation. | 323, 394 |
| **$\mathbb{Z}[1/3]$ countdown** | Each $B_{3,2}$ step strips exactly two 3s from a power-of-3 denominator, so an infinite relay in $\mathbb{Z}[1/3]$ exists iff one exists in $\mathbb{Z}$. Phantom denominators buy nothing. | 393 |
| **Real-Shadow Overlap Wall** | At ratio $8/9 > 1/2$ the two $\pm 2$ letter images overlap and cover all of $[-2, 2]$, so no real-interval argument can force a relay exit. Every exit is 8-adic. | 401 |
| **Truth-immune height / bundle gauntlet** | Height oracles are truth-immune (a rational cycle exists for every $(L, U)$ with $2^L > 3^U$; all an oracle buys is $x_{\min} < U \cdot 2^L / (3B)$). Grouped character-sum bundling grows at exactly $\sqrt{288}$ for every bundle depth, so it never beats $0.89969$. | 367, 396, 406 |

**Key evolution (scores on the four lethal controls C1–C4):**

| Key | Idea | Score | Build |
| :--- | :--- | :--- | :--- |
| Key 1 | the original ruler | **0 / 4** | 400 |
| Key 2-naive | thinness of the live set | 1 / 4 ($B_5$ is the *fatter* set and has positive cycles) | 400 |
| Key 2D | twisted operator ring, two-time carry cost $\Delta_m$ | **3 / 4** (fails C2) | 410 |
| **Key 2.0** | **input carry tax $\tau^*$** | **4 / 4** ($\tau^* = 3m - 1 \to \infty$ on the ghost cylinders) | 400 |

**The live chink (Build 407):** the 5-bit coin condition is really a 3-bit condition, $D_1 = M_1 \times r(\text{three bits})$, with the sharp bar $\mathrm{TV}_3 < 1/18$ met from depth $n = 13$ on $B_{3,2}$. No frequency block of the 8-to-5-bit operator contracts yet, so the closing argument is still missing.

### Run the 230 / 230 Verifier Gate

Standard library Python 3 only, about 15 seconds:

```bash
git clone https://github.com/brendonjames/collatz-wall-map
cd collatz-wall-map
bash reposync411/scripts/run_all_verifiers411.sh
```

Expected last line: `GATE: 230 / 230 PASSED, failing suites: 0`. The seven suites are:

| Suite | Checks |
| :--- | :--- |
| `harness294/blindspot_harness.py --selftest` | 32 |
| `xray322/universal_seam.py --verify` | 45 |
| `threeswitch335/scripts/verify_threeswitch.py --verify` | 50 |
| `skewspec356/scripts/skew_adic.py --verify` | 35 |
| `partypooper367/shtuka_gauntlet.py --verify` | 20 |
| `key2audit400/scripts/key2_scoreboard.py --verify` | 24 |
| `skewring410/scripts/skewring_key2d.py --verify` | 24 |

### Repository Layout

- **`<name><build>/`:** one folder per build (e.g. `raykiller405/`). Each holds:
  - `build<N>.md`, the report;
  - `scripts/`, everything that produced a number;
  - `raw/`, every printed number.
- **`harness294/`:**
  - the campaign brief, newest `MASTER_BRIEF_278_551.md` (earlier briefs kept unchanged);
  - the graded `BLINDSPOT_CHALLENGE.md`;
  - the grader harness.
- **Specs:**
  - `xray322/UNIVERSAL_SEAM_SPEC.md` (and `_V2`);
  - `key2audit400/KEY2_SPEC.md`;
  - `skewring410/SKEWRING_KEY2D_SPEC.md`.
- **`reposync411/`:** this release build, with the large-file audit, the prose-hygiene scan and the verifier gate.
- **Not tracked:** compiled C output and Python caches (see `.gitignore`). Every C engine ships as source; rebuild commands are in the build reports.
