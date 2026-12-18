## 12. Addendum: Builds 505–543 (two closures, Keys 6.1 and 7.0, the harvest builds, the atlas v2, the seam preprint v3, written at Build 543)

This section is new at Build 543. Sections 0–11 above are carried forward verbatim from `MASTER_BRIEF_278_504.md`, which is kept on disk unchanged, as is `MASTER_BRIEF_278_507.md` (whose own section 12 covered 505–507 and is superseded, not edited, by this one). Every line below was read off the build's own report, and every number carries its status tag. **The headline is unchanged: no build broke the wall.** The empty cell holds the same two aperiodic statements: no unbounded family of 2ⁿ ∈ 𝒞₃ (#406), and "every B₃,₂ relay from a positive integer is finite". What changed:

- two finite windows closed outright (weight 24, six-bit weight 3);
- the carry tax τ\* is certified for every m ≤ 86;
- both half-locks are down to one sentence each (Keys 6.1 and 7.0);
- the atlas grew to fifty entries;
- the seam preprint has a version 3;
- the clean gate now reaches build 541.

### 12.1 Catalog entries, one per build

- **505, weight 24 closed.** H_max(24) = 275 over all of ℕ, with 557,408,600,212 nodes and runner-up 267 (PROVED + COMPUTER-ASSISTED). 18/18.
- **506, six-bit weight 3 closed.** Exactly the 22 census values, largest 4,785,157 (PROVED + COMPUTER-ASSISTED). Stages C, D and E fall; the 38 stragglers are ghosts of exact small identities. 40/40.
- **507, the version-2 release.** The gate to 506 reads 1,947/1,947 across 98 suites (COMPUTER-ASSISTED). The release paper, `ATLAS_1_506.md`, the PDF and the supplement zip ship. 25/25.
- **508, the triangular join.** The exact free-run ladder runs K = 44 → 60, and the slope fit is 1.997·K over K = 20..60 (COMPUTER-ASSISTED). The two ends of the (9, 8) clamp describe one set. 20/20.
- **509, the k-step identity.** The N_eff identity holds as a polynomial identity on every node of the depth-30 tree, with a fiber exactly 2^(3k−1) wide (PROVED + COMPUTER-ASSISTED). The honest separator is shell occupancy (MEASURED). 21/21.
- **510, the relay is the carry.** (S_t − r)/8^t = −9^(−t)·(y_t + 5): the carry automaton and the free run are one machine (PROVED). 23/23.
- **511, the all-s floor.** Every fixed number of switches costs exponentially many bits, and the anti-periodic-shadow theorem holds (PROVED). The join reaches K = 62, and there are 30 eternal rationals in [−9, −5] (COMPUTER-ASSISTED). 26/26.
- **512, the drain recursion.** Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r) on every (d, r) of the depth-30 tree (PROVED + COMPUTER-ASSISTED). The injection constant is below 4 on B₃,₂ and 10²² on the ghost. 27/27.
- **513, Key 6.1.** 505–512 are folded into one referee: 150/150 (153 with `--full`). The score is strict 5/7, workshop 6/7. 17/17.
- **514, the slack factor.** θ\* = 4γ (PROVED). The 8-cell certificate reduces to one condition, cell imbalance under 0.0754 (COMPUTER-ASSISTED). 19/19.
- **515, the cube complexity.** The three-place product is exactly 1, and the compression lemma holds past δ\* = 1 − log 8 / log 9 ≈ 0.0536 (PROVED). Structured words are no harder to start than coin flips (MEASURED). 27/27.
- **516, τ\* to 86.** τ_83 = τ_84 = τ_85 = 52 and τ_86 = 53, so every τ_m\*, m = 1..86, has its own certificate (COMPUTER-ASSISTED). 19/19.
- **517, the calendar period.** D_j(u; h) has period 2^(3+3j) in the phase, cell by cell, on all three machines (PROVED). The zero sum reduces to the coin-level calendar (PROVED reduction; OPEN for all j). 15/15.
- **518, the fuel gauge.** Fuel drops by exactly one per free step (PROVED), but the gauge does not separate the machines; the ∂Q/∂H separator does (MEASURED). 13/13.
- **519, relay-universal invariants.** e₃ ≡ 5 and e₇ ≡ 1 mod 8, so v₂(e₇ − e₃) = 2 on every integer-preserving 9/8 relay, with 2^(K−1) corners (PROVED). The five (+,+) classes are three. 14/14.
- **520, the ladder to K = 64.** m₆₄ ≈ 2^128.79 (COMPUTER-ASSISTED). The over-delivery bound is a theorem; equality holds on 15 of 17 rungs (PROVED / COMPUTER-ASSISTED). 20/20.
- **521, Key 7.0.** 193/193 (197 with `--full`). The score holds; each open sentence is now one landing statement. 10/10.
- **522, weight 54 priced.** 1,450 of 30,465 cells are certified ≥ 54, including the 665 weakest (COMPUTER-ASSISTED). The full run is a 6-hour job (OPEN, priced). 14/14.
- **523, ray ≥ 19 zeros.** The sum-set sieve kills all 307 families in 25 seconds (COMPUTER-ASSISTED). 20 zeros is OPEN. 14/14.
- **524, co-weight 12 top leaves.** All 19 leaves j = 4..22 are closed by a C hash join (COMPUTER-ASSISTED). 14/14.
- **525, the four-level lifter.** No R = 5 solution on a ≡ 0 (mod 1458) with a ≤ 1.866·10¹³ (COMPUTER-ASSISTED). The a ≡ 1152 class is priced (OPEN). 14/14.
- **526, ×17 lenses.** Lifted twins are invisible to every lens; two fixed-i states die at ≤ 5 copies (COMPUTER-ASSISTED). Weight 10 stays OPEN. 17/17.
- **527, the three-lens join.** Stage A at K = 14 is dead; K = 16 is covered on 7 of 64 chunks (COMPUTER-ASSISTED, partial). 12/12.
- **528, seven bits.** 57 solutions for k ≤ 220; the r = 6 reach polynomial holds (PROVED, automaton); stage A is OPEN. 16/16.
- **529, the whole line.** sup R_d ≤ 1.116950·λ₊^d for d ≥ 9 (COMPUTER-ASSISTED). Piece 2 is narrowed to the lattice copies (CONDITIONAL). 14/14.
- **530, the eighth moment.** Σ|G_t|⁴ = 3^(k−1)6^(k−1) exactly (PROVED). The diagonal is reduced to one number (OPEN). 15/15.
- **531, n = 69.** w_min(2^69) ≥ 10, and the three-gap statement is proved by hand (PROVED + COMPUTER-ASSISTED). The second dip at 70 is OPEN. 15/15.
- **532, the fat window.** The density is exact; the forbidden list is exact to 10⁶ (47,393 values) (PROVED + COMPUTER-ASSISTED). 13/13.
- **533, next ladders.** (306, 485) is the unique landing with ε < 0.0046 to N = 80,000; the pre-seam level-1 hazard is 1/8 (PROVED + COMPUTER-ASSISTED). 16/16.
- **534, anchored twins.** Every birth has an anchored twin, and the closed/open ratio comes down to one share (PROVED reduction; CONDITIONAL). 12/12.
- **535, the swap strip.** Pinned at both ends; for |k| = 1, gap ≤ mL + 8U (PROVED). The strip is clean to L = 25,000, with no primitive cycles at L = 51..60 (COMPUTER-ASSISTED). |k| = 1 for every L is CONDITIONAL. 16/16.
- **536, weight 25.** A sound chain pruning bound walks 2.35% of leaves; the incumbent is 279, and the champions' root is closed at 279 (COMPUTER-ASSISTED, partial). 15/15.
- **537, the 262k beam.** Pool-free selection at W = 262,144 lands on L(150) = 23,379 exactly again: L(150) gains per doubling are 61, 115, 0, and the seeds are identical from K = 136 on. 15 new floors K = 28..135 are certified (COMPUTER-ASSISTED). {B537_TREE} Peak RSS 1,066 MB (the 950 MB target was not met). {V537}.
- **538, kin wall to t = 26.** Bound/B469 stays at 0.351–0.373 (p = 5) (COMPUTER-ASSISTED). The lineage chain is supercritical for 15x+1 (ρ = 1.00379) and subcritical for 3x+1 (0.99726) (MEASURED). 17/17.
- **539, the atom ladder.** The exact ladder is not sparse (MEASURED failure). The finer grid gives B₅ 0.93319 at N = 64 (gap 0.0090) and settles B₃,₂ at 0.89201 (MEASURED). 20 more decade-18 slices: bounds stay 137 / 134, for 53 slices in all (COMPUTER-ASSISTED). 21/21.
- **540, the atlas v2.** `ATLAS_1_540.md`: fifty entries, a freshness table with 5 supersedes rows, and Chapter VI with 8 open sentences; checker 107/107.
- **541, the seam preprint v3.** `BI_ENDED_CARRY_SEAM_v3.tex` / `.md` is v2 plus 19 anchored edits and 4 fills, with author Brendon James Thomson, concept DOI 10.5281/zenodo.25303789 and v1 10.5281/zenodo.25303790. There's no TeX engine in the container, so no PDF. {V541}.
- **542, the clean gate to 541.** `clean_gate542.py` widens 503's `4\d\d|50\d` (which stops at 509) to `4\d\d|5\d\d` adds the Key 6.1 and 7.0 referees with `--full`, and fixes two gate-side traps: a counter that misread six 508+ verifiers, and the 503 and 507 self-audits, which now run first on the untouched copy. Result: **{G542_TOT}/{G542_EXP} live checks across {G542_SUITES} suites, {G542_FILES} archive files re-hashed, 0 changed / 0 new / 0 missing**, with four fault injections caught (COMPUTER-ASSISTED). {V542}.
- **543, loot box.** This brief, `LOOTBOX_543.md`, `WRITEUPS_505_543.md`, the git-readiness audit and the SHA-256 manifest for a Zenodo v3 upload. {V543}.

### 12.2 Benchmark upgrades, 505–543

| Benchmark | Before | After (build) | Tag |
|---|---|---|---|
| half tube K = 24 | 275 on 40.9% (493) | **H_max(24) = 275 on all of ℕ** (505) | PROVED + C-A |
| half tube K = 25 | — | incumbent 279; champions' root closed (536) | C-A (partial) |
| six bits, three trits | stages A, B dead (486) | **exactly 22 values** (506) | PROVED + C-A |
| τ_m\* certified | m ≤ 82, one certifier for 83..86 (478) | **every m ≤ 86** (516) | C-A |
| free-run ladder | K = 46 (475) | **K = 64**, m₆₄ ≈ 2^128.79 (508, 511, 520) | C-A |
| 2⁸ shadow ray | ≥ 18 zeros (483) | **≥ 19 zeros** (523) | C-A |
| weight 54 | — | 1,450 / 30,465 cells (522) | OPEN (priced) |
| co-weight 12 top leaves | priced (484) | **all 19 closed** (524) | C-A |
| R = 5 ray a ≡ 0 mod 1458 | ≤ 2.9·10¹² (481) | **≤ 1.866·10¹³** (525) | C-A |
| w_min(2^69) | ≥ 9 (490) | **≥ 10** (531) | C-A |
| forbidden gaps exact | to 199,600 (492) | **to 10⁶, 47,393 values** (532) | C-A |
| swap strip | L ≤ 5000 (495) | **L ≤ 25,000**; cycles to L = 60 (535) | C-A |
| Emax floors | 79 new, L(150) = 23,379 (497) | **15 more**, L(150) = 23,379 (537) | C-A |
| decade-18 slices | 33 (499) | **53** (539) | C-A |
| live gate | 1,947/1,947 (507) | **{G542_TOT}/{G542_EXP}** (542) | C-A |

### 12.3 Audit 269 placement, 505–543

| Bucket | What landed |
|---|---|
| **A** (local / meta) | the relay-carry identity (510); all-s floor and anti-shadow (511); drain recursion (512); slack factor (514); compression wall (515); calendar period (517); fuel monotonicity (518); relay-universal invariants (519); over-delivery bound (520); three-gap by hand (531); fat-window invariance (532); anchored twins (534); double valuation pin (535); sound chain bound (536) |
| **B** (heights) | landing uniqueness to N = 80,000 (533); |k| = 1 strip, conditional (535) |
| **C** (statistics) | shell occupancy (509, 512); structured words (515); pair-locked moments (530); lineage chain (538); grid operator (539); gap-law depth trend (539) |
| **D** (finite window) | weight 24 (505); six-bit weight 3 (506); τ\* to 86 (516); ladder to 64 (520); weight 54 priced (522); ray 19 (523); co-weight 12 leaves (524); R = 5 ray (525); ×17 lenses (526); K = 14 stage A (527); seven bits (528); w_min(2^69) (531); forbidden to 10⁶ (532); strip to 25,000 (535); weight 25 root (536); 15 floors and B = 67 (537); kin wall to t = 26 (538); 20 slices (539) |
| **Executable** | release v2 (507); Key 6.1 (513); Key 7.0 (521); atlas v2 (540); preprint v3 (541); gate to 541 (542); this loot box (543) |
| **Empty cell** | Untouched |

### 12.4 Executable state at Build 543

- `key61arena513/scripts/key61_arena.py --verify --full`: 153/153. `key7arena521/scripts/key7_arena.py --verify --full`: 197/197.
- `atlasv2_540/scripts/atlas_verify540.py`: 107/107.
- `cleangate542/scripts/clean_gate542.py OUTDIR 541`: {G542_TOT}/{G542_EXP} live checks across {G542_SUITES} suites in {G542_SEC} s; archive untouched. The record is `cleangate542/raw/gate542/`.
- Every folder 514–543 carries `raw/harness.txt` (SELFTEST PASSED) and `raw/namescan.txt` (NAME SCAN CLEAN).

### 12.5 Where 505–543 live

| Build | Folder | Main artefact |
|---|---|---|
{WHERE_ROWS}
