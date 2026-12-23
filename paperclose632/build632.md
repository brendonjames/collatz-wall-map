# Build 632: the lattice constant drops to 0.750337, three-bit weight 4 with one odd trit is closed, and Key 7.5 (paper-close capstone)

**Short version.** 630's atlas left three loose ends on the bench: the Rung 3a lattice constant was stuck at 0.898210 because the m = 5..8 pieces had never been redone at 622's precision; the three-bit weight-4 family with exactly one odd trit exponent (o = 1) was pinned mod 8 and mod 2^12 but not closed; and the referee stopped at Key 7.4. This build welds all three shut.

- **κ(d) ≤ 0.750337 for every d ≥ 10, and ≤ 0.749427 for every d ≥ 21 (COMPUTER-ASSISTED, outward-rounded).** A new C kernel recomputes every small lattice piece m = 2..8, shift by shift and branch pair by branch pair. The m = 5..8 pieces fall from 600's 0.898 to **0.643484 / 0.639693 / 0.637903 / 0.637023**. Every piece m = 2..9 now sits under 0.7371, so the constant is set by the m ≥ 10 tail piece that 622 already certified. Before trusting a single new number, the kernel was made to reproduce 622's certified m = 2, 3, 4 caps (it does, to a relative +4·10⁻¹⁴, always on the safe side), and made to *fail* when the window copy s = 0 is let back in (it does: that shift caps at 1.1169, never below 1).
- **Three-bit weight 4, o = 1, is closed on all of ℕ⁷ (COMPUTER-ASSISTED, exact integers).** The equation 2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d, with i ≤ j ≤ k, a ≤ b ≤ c ≤ d and exactly one of a, b, c, d odd, has **exactly 6 solutions**: 6 (twice), 14, 22, 38, 262. The new lever is a mod-3 count of zero exponents that splits the family into two lean equations, each of which a single-slice 2-adic plus wheel sieve kills outright: 0 survivors out of 32,768 and 536,887,296 cells, while 8 out of 8 planted fake solutions survive and 8 out of 8 nudged plants die.
- **Key 7.5 referee: 415/415 (`--full`), faults 4/4. Showcase: 19/19 headlines GREEN in about 4 s, 0 archive files touched.**

The Key 7.x strict score stays **5/7**. Nothing here closes a lock: κ is a rate in a bound, and the o = 1 family is one tile of the #406 floor. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `paperclose632/`. Read-only deps:
- `rungalattice622/` (the certified m = 2..4 caps, the m = 9 and m ≥ 10 pieces, its setup block and interval tables)
- `wholeline529/` (the window envelope the setup re-derives), `rung3aclose545/` (the prefactor assembly) and `alldoverlap488/` (the window piece)
- `threebitw4all625/` and `threebitw4_close548/` (the mod-8 pin and the mod 2^12 table this build re-derives from scratch)
- `capstone5b_631/` (sealed; read for Layer 10), `key74arena629/`, `harness294/`, `reposync411/`

Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. C was compiled and run only in `/tmp/b632_w` (deleted at the gate). Nothing was committed.

| file | what it does |
|---|---|
| `scripts/lattice632.c` | The lattice kernel: for one m, every allowed shift s, both push depths r0 = 8, 11, then every branch pair. Upward rounding throughout. |
| `scripts/lattice632.py` | 622's setup block (cells, top eigenvector g, certified λ). `dump` writes the cell file for the kernel; `assemble` runs the regression, the control, the independent interval check and the κ assembly. |
| `scripts/sieve632.c` | The single-slice 2-adic + wheel sieve for one zero-count slice. |
| `scripts/sieve632.py` | P1, P2, P3, the box, both sieve slices, the planted and nudged controls, the genuine-solution check. |
| `scripts/key75_arena.py` | Key 7.5: imports Key 7.4 read-only, runs every Key 7.4 layer, adds Layer 10 (K75-*), four planted faults, score and timing. |
| `scripts/showcase_verify632.py` | One-screen read-only showcase of the whole archive's headlines, under 30 s. |
| `scripts/verify632.py` | Fresh-code verifier with planted faults. Writes `raw/verify.txt` and the referee and showcase transcripts. |
| `raw/lattice632_m{2..8}.txt`, `raw/lattice632_m{2,3,4}_ctrl.txt` | Raw kernel output: per-shift caps (S lines), pair values (P lines), the piece cap (CAP line). |
| `raw/E1_lattice632.*`, `raw/E2_o1_closure.*` | Stage A and Stage B reports. |
| `raw/K75_full.txt`, `raw/K75_faults.txt`, `raw/showcase.txt`, `raw/verify.txt`, `raw/exitgate.txt` | Transcripts. |

---

## A. The lattice pieces m = 5..8, redone in C

### What the bound is, from the ground up

Rung 3a's lattice term asks: take the cosine-product weight that sits on the residues mod 3^d, shift it by a non-window offset, and push it forward with the transfer operator L a few steps. How much does it shrink, per trit, compared to the top eigenvalue λ = 3.188113720? That ratio, maximised over everything, is κ(d), and the whole rate in 545 runs through it.

622 cut the shifts into pieces by their 3-adic size m (s ≠ 0 mod 3^m but s ≡ 0 mod 3^(m−1), roughly) and certified m = 2, 3, 4, m = 9 and the m ≥ 10 tail in Python with interval arithmetic. It never reached m = 5..8 at that precision, because the Python path product over 3^(m−1)·2 shifts and 2^m branch words per cell was too slow past m = 4. So the atlas floor stayed at 600's coarser 0.898 for those four pieces, and those four set κ.

### The re-organisation that made it fast

Here's the weld. For a shift s and a branch word ε = (ε_0, …, ε_(m−1)) ∈ {0, 1}^m, define the running offset

  A_0 = s, A_(t+1) = A_t − 2 ε_t 3^t.

The level-t argument of the cosine for a cell [cl, ch] is (cell + A_t)/3^t, and |cos(π y)| has period 1 in y. Since (A_t − ρ)/3^t is an integer whenever A_t ≡ ρ mod 3^t, **only A_t mod 3^t matters**. So instead of evaluating a cosine for every (shift, branch word, cell), the kernel tabulates once

  K_t[ρ](cell) = upper bound of |2 cos(π y)| over y ∈ [(cl + ρ)/3^t − W_t, (ch + ρ)/3^t + W_t],

for every level t ≤ m and every residue ρ mod 3^t, and then

  R_m(z + s) ≤ Σ_ε Π_(t=0..m−1) K_(t+1)[A_(t+1) mod 3^(t+1)](cell).

That's a table lookup per factor, no transcendental calls in the inner loop at all. The widening W_t = 10⁻¹³(1/3 + … + 1/3^(t−1)) + 4·10⁻¹⁵ swallows 622's own per-level widening plus the float error in forming the argument.

**Rounding, honestly.** The |2cos| table is built in round-to-nearest and then inflated with 622's margins (× (1 + 10⁻¹²) + 10⁻¹⁵). Every product, sum and push after that runs under upward rounding; all the quantities are positive, so upward rounding gives upper bounds. Every denominator (λ^r · min g) is rounded down. The per-shift ratio is c_s(r0) = max over cells of (L^r0 R_m(· + s)) / (λ^r0 g).

**Pairing.** As in 622, two shifts whose top trit differs, s and s' = s − u·3^(m−1) (u = 1, 2), share their branch mass, so the piece cap is a max over branch pairs of [a·c_s·gmaxA + b·c_s'·gmaxB] / λ^(m+1), again upward. A per-shift-only bound (no pairing) is also reported; it's 0.733–0.753, which would already beat 0.898 but not reach 0.75.

### Regression first, then the lethal control

Before m = 5..8 counted for anything:

| m | r0 | C kernel cap | 622 certified cap | relative difference |
|---|---|---|---|---|
| 2 | 8 | 0.737041935597 | 0.737041935597 | +2.65·10⁻¹⁴ |
| 2 | 11 | 0.736316780559 | 0.736316780559 | +2.79·10⁻¹⁴ |
| 3 | 8 | 0.674415720191 | 0.674415720191 | +3.67·10⁻¹⁴ |
| 3 | 11 | 0.673624421849 | 0.673624421849 | +3.77·10⁻¹⁴ |
| 4 | 8 | 0.652106275997 | 0.652106275997 | +4.60·10⁻¹⁴ |
| 4 | 11 | 0.651293763742 | 0.651293763742 | +4.70·10⁻¹⁴ |

Every difference is positive (the C bound is never looser on the unsafe side) and tiny. Same worst pairs as 622, too: (2, 8), (8, 26), (26, 80).

**The s = 0 control.** A bound that "closes" everything is worse than no bound. So the kernel ran a second time with s ≡ 0 mod 3 let back in, including s = 0, which is the window copy itself, the one thing the lattice bound must *not* shrink. The per-shift cap of s = 0 came out 1.116861 (m = 2), 1.116854 (m = 3), 1.116847 (m = 4): above 1 and just under the 1.116950 envelope ratio that 529 gives: not closed. The branch-paired control cap is 0.9689 at pairs (6, 0), (18, 0), (54, 0): the pairing can borrow mass from a real shift, but it never lands on (0, 0).

**Independent path.** For 9 sampled shifts of m = 5 and m = 6, 622's own numpy interval path product (copied verbatim, cosine by cosine, no residue tables) recomputed c_s. All 9 agree with the C kernel to a relative 9·10⁻¹⁴, C always on top. The pair caps for m = 2..7 were also re-assembled in numpy from the C per-shift numbers and agree.

### The pieces

| piece | shifts | r0 = 8 cap (every d ≥ 10) | worst pair | r0 = 11 cap (every d ≥ 21) | per-shift only | before |
|---|---|---|---|---|---|---|
| m = 2 | 6 | 0.737042 | (2, 8) | 0.736317 | 0.752942 | 0.737042 (622) |
| m = 3 | 18 | 0.674416 | (8, 26) | 0.673624 | 0.738201 | 0.674416 (622) |
| m = 4 | 54 | 0.652106 | (26, 80) | 0.651294 | 0.734639 | 0.652106 (622) |
| **m = 5** | 162 | **0.643484** | (1, 163) | 0.642666 | 0.733767 | 0.898210 (600) |
| **m = 6** | 486 | **0.639693** | (487, 1) | 0.638874 | 0.733552 | 0.898078 (600) |
| **m = 7** | 1,458 | **0.637903** | (1, 1459) | 0.637083 | 0.733495 | 0.898042 (600) |
| **m = 8** | 4,374 | **0.637023** | (4375, 1) | 0.636203 | 0.733478 | 0.898028 (600) |
| m = 9 | | 0.648618 | | 0.647727 | | 622 |
| m ≥ 10 | | **0.750337** | | **0.749427** | | 622 |

So **κ(d) ≤ 0.750337 for every d ≥ 10 and κ(d) ≤ 0.749427 for every d ≥ 21**, both set by the m ≥ 10 tail. The pieces m = 5..8 settle into a smooth slide toward ~0.637: once the shift's first nonzero trit is deep enough, the top of the branch tree just looks like m = ∞.

The worst pairs for m ≥ 5 have flipped to the (1, 1 + 2·3^(m−1)) shape, the smallest possible shift paired with its top-trit partner. That's the shift whose cosine weight is closest to the window copy, which is exactly the one you'd expect to be stubborn.

**Timing.** The kernel runs m = 7 in 39 s and m = 8 in 2 min 49 s, both push depths together; m ≤ 6 are quicker still. The cost grows like 6^m (3^(m−1) shifts times 2^m branch words), so m = 9 in C would be about 17 minutes; it isn't needed, because 622's m = 9 piece (0.648618) already sits under the m ≥ 10 cap.

### Carrying it into 545

545 assembles the rate 0.8927645 per trit from several pieces and their prefactors. The lattice constant enters only through the lattice term. In 545 the dominant term of that assembly is the window piece 0.970415 (from 488), not the lattice one: the lattice was already under the window piece at 0.898, and it's now further under. So **545's global prefactors 1.2852 and 2.5705 do not change**, and neither does the 0.8927645 rate. What changes is the slack: the lattice term is now 0.750337 against the window's 0.970415, so any future improvement of the rate has to come from the window piece. The lattice is no longer anywhere near the critical path.

Tag: **COMPUTER-ASSISTED** (outward-rounded floats, regression- and control-checked) for every piece m = 2..8 and for κ ≤ 0.750337 / 0.749427; **PROVED** for the residue reformulation (it's a two-line periodicity argument).

---

## B. Three-bit weight 4 with one odd trit, closed on all of ℕ⁷

### The family

  2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d,  i ≤ j ≤ k, a ≤ b ≤ c ≤ d, exactly one of a, b, c, d odd.

This is one tile of the #406 floor: a power of two with three binary ones that also has base-3 digit sum 4 in its digit-1 form. 548 ran it to K = 16 and 625 pinned it mod 8 and mod 2^12. It was still open.

### P1: the mod-8 pin (PROVED)

3^even ≡ 1 and 3^odd ≡ 3 mod 8. One odd exponent makes the trit side 1 + 1 + 1 + 3 = 6 mod 8. Three powers of two summing to 6 mod 8 need their smallest exponent i ≤ 2. (Re-checked by brute force on exponents < 12.)

### P2: the mod 2^12 table (COMPUTER-ASSISTED, exact residues)

3 has order 1,024 mod 2^12. Three even exponents plus one odd hit exactly 512 residues mod 2^12. Now suppose k ≥ 12. If j ≥ 12 too, the bit side is 2^i mod 2^12, and if i ≥ 12 it's 0; neither pattern is in the table. If only k is big, the bit side is 2^i + 2^j mod 2^12, and of all pairs i ≤ j < 12 the table admits exactly one: **(i, j) = (1, 2)**. So every solution with k ≥ 12 is 3^a + 3^b + 3^c + 3^d = 6 + 2^k. (This is 625's table, re-derived here by fresh code and again in the verifier.)

### P3: count the zero exponents mod 3 (PROVED)

This is the new lever. 6 + 2^k ≡ 2^k ≡ (−1)^k mod 3, never 0. Let z0 be the number of trit exponents equal to 0. Any exponent ≥ 1 contributes 0 mod 3, so the trit side is z0 mod 3.

- One exponent is odd, so at least one is ≥ 1, so z0 ≤ 3.
- z0 = 0: trit side ≡ 0 mod 3. Dead.
- z0 = 3: trit side is 3 + 3^odd ≡ 0 mod 3. Dead.
- **z0 = 2:** 1 + 1 + 9^u + 3·9^v = 6 + 2^k, i.e. **9^u + 3·9^v = 4 + 2^k** (u ≥ 1, v ≥ 0). Reading it mod 3 forces k odd.
- **z0 = 1:** 1 + 9^u + 9^v + 3·9^w = 6 + 2^k, i.e. **9^u + 9^v + 3·9^w = 5 + 2^k** (1 ≤ u ≤ v, w ≥ 0). Forces k even.

The four-term exponential equation has collapsed into one three-term and one four-term equation with every exponent but one tied to 9. Side note: z0 = 2 with v = 0 is 9^u − 1 = 2^k, so (3^u − 1)(3^u + 1) = 2^k, two powers of two that differ by 2: only u = 1, k = 3 (value 14).

### The box (COMPUTER-ASSISTED)

Everything with k ≤ 17 is exhausted directly. The value is below 3·2^17 = 393,216 < 3^12, so every trit exponent is ≤ 11. Result:

| value | trit side | bit side |
|---|---|---|
| 6 | 3^0 + 3^0 + 3^0 + 3^1 | 2^0 + 2^0 + 2^2 |
| 6 | 3^0 + 3^0 + 3^0 + 3^1 | 2^1 + 2^1 + 2^1 |
| 14 | 3^0 + 3^0 + 3^1 + 3^2 | 2^1 + 2^2 + 2^3 |
| 22 | 3^0 + 3^1 + 3^2 + 3^2 | 2^1 + 2^2 + 2^4 |
| 38 | 3^0 + 3^0 + 3^2 + 3^3 | 2^1 + 2^2 + 2^5 |
| 262 | 3^0 + 3^2 + 3^2 + 3^5 | 2^1 + 2^2 + 2^8 |

Five of six are already of the (1, 2) shape the mod 2^12 table predicts for big k; the two 6's are the tiny-value coincidences.

### The sieve for k ≥ 18 (COMPUTER-ASSISTED, exact)

With k ≥ 18 the right side is E mod 2^18 (E = 4 or 5). That's the **2-adic lock**: 9 has order 2^15 mod 2^18, and once the free exponents are fixed mod 2^15 (the *cell*), the remaining one is pinned as an exact 9-logarithm mod 2^18 (a 2^18-entry lookup), or the cell dies.

- z0 = 2: the cell is u mod 2^15, v is pinned. 32,768 cells.
- z0 = 1: the cell is the unordered pair {u, v} mod 2^15, w is pinned. 536,887,296 cells.

Then the **wheel locks**: primes p with ord_p(9) | 2^15, so the cell fixes the trit side mod p exactly, and 2^k ≡ (trit side − E) mod p either has no solution (cell dies) or fixes k mod ord_p(2). The locks are 65537 (ord 32), 257 (16), 17 (8), 5 (4), 41 (20), 193 (96). Together they pin k mod 480. A cell survives only if one residue of k mod 480 is consistent with all six.

| slice | cells | survivors | time |
|---|---|---|---|
| z0 = 2 | 32,768 | **0** | 0.0 s |
| z0 = 1 | 536,887,296 | **0** | 5.5 s |

Because the cells cover every residue class of the free exponents, zero survivors means zero solutions with k ≥ 18, in either slice.

### Controls, because a sieve that kills everything is suspicious

- **Plants.** 8 random genuine identities with k ≥ 18 were manufactured by choosing u, v, (w), k and *defining* E_plant = trit side − 2^k. Run with E_plant instead of E, the sieve must keep the planted cell with the right pinned exponent and the right k mod 480. **8/8 survived.**
- **Nudges.** Same plants with E_plant + 2^18: the 2-adic lock can't see the change but the wheel locks must. **8/8 planted cells died.**
- **Genuine.** The six real small solutions satisfy every wheel lock with their own k. **6/6.**
- **Fresh scans** (verifier): exact big-integer scans of the two split equations, z0 = 2 for every k < 1,200 and z0 = 1 for every k < 260, find only the in-box hits (k = 3, 4, 5, 8). A wider fresh brute force of the original equation, k ≤ 60 and trit exponents ≤ 38, finds exactly the same 6 solutions.

### The theorem

**Three-bit weight 4, o = 1 (COMPUTER-ASSISTED, all of ℕ⁷).** The equation has exactly 6 solutions, the ones in the table above. 625 showed the o = 0, 3, 4 shapes are pinned to one small bit each and that o = 2 is the big road. With o = 1 now shut, three-bit weight 4 has four shapes left open: o = 0, 2, 3, 4.

---

## C. Key 7.5, the showcase, and the verifier

**Key 7.5 (`scripts/key75_arena.py`).** It imports Key 7.4 read-only and runs every Key 7.4 layer in Key 7.4's own order, prefixed K74:. Layer 10 adds:

- K75-630-1/2: the 630 milestone gate and its one documented drift.
- K75-631-1..4: θ*_6 < 1/2 re-walked live from the stored numerators; the one-digit counts and their k = 1 brute force; the Wall #9 witness words re-walked with exact integers; the beam floors.
- K75-632-1..3: κ assembled; the k ≤ 17 box re-exhausted live; sieves, plants, nudges, genuine.
- K75-V/G-629..631: every verifier TOTAL line and exit-gate record.
- K75-L1..L4: four lethal mutations run in place (`--fault-test`), plus K75-SCORE (5/7) and K75-TIME.

`--verify`: 406/406 in 1.3 s CPU. `--verify --full`: 415/415 (`--full` adds the name scan of this build's two .md files, so it read 413/413 before they were written). `--fault-test`: 4/4.

**Showcase (`scripts/showcase_verify632.py`).** Read-only. It snapshots the archive's size and modification time, runs the referee with `--full` and `--fault-test`, maps the six showcase sections onto referee tags, adds a live check per new headline (2^n has a base-3 digit 2 for n = 9..3000; the six o = 1 solutions re-summed; κ re-assembled; θ*_6 recomputed), and confirms 0 archive changes. Result: **19/19 headlines GREEN, 415/415, faults 4/4, 0 changes, about 4 s.**

**Verifier (`scripts/verify632.py`).** 18 checks, fresh code: V1 regression, V2 control, V3 every pair cap re-folded from the raw pair lines, V4 κ re-assembled, V5 stored flags, V6 P1 brute, V7 P2 from scratch, V8 box plus the k ≤ 60 brute force, V9 exact split scans, V10 sieve records, V11 lock periods, V12–V14 referee and showcase. Planted faults F1 (m = 8 cap shaved by 1 ppm), F2 (a fake seventh solution 518), F3 (the m ≥ 10 piece lowered), F4 (a fake closure of s = 0) are all caught. **18 PASS, 0 FAIL, about 9 s.**

One honest note on timing: the inherited Key 7.1 check K71-TIME asks for under 1.5 s of CPU for the Key 7.1 layers, and on this shared box those layers take 1.2 to 1.5 s, so it flips about one run in four (Key 7.4 run alone does the same). Key 7.5 follows the rule milestone630's clean gate already wrote down: an inherited CPU-time line that misses (K71-TIME..K73-TIME) is kept, printed with its measured value, and counted on a `TIMING DEVIATIONS` line, but it is not allowed to fail the referee. It can never hide a content check, and Key 7.5's own K75-TIME ceiling stays hard. The runs recorded in `raw/` logged 0 deviations.

One honest note on counts: the brief quoted Key 7.4 at 417 checks; what `key74_arena.py --verify` actually runs here is 386/386, and Key 7.5's 406 / 413 are on top of that number.

---

## Where it broke

Nothing broke in a way that cost a result, but two things pushed back.

The lattice kernel's first worry was that a residue table might be *too* good: the cheaper an upper bound gets, the easier it is to drop a factor and still print a pretty number. That's why the regression on 622 and the s = 0 control were run before any m ≥ 5 number was read. The control is the real referee: if the residue trick were silently losing a branch, s = 0 would have "closed", and it didn't.

On the sieve side, a 2-adic lock alone pins one exponent but leaves k free. It takes the wheel primes to tie k down, and those only work because each one has ord_p(9) dividing 2^15. That's a narrow club (65537, 257, 17, 5, 41, 193), and it happened to be big enough here. For the other shapes the mod-3 split won't bite in quite the same way (the zero count lands on different values), so each will need its own look.

## Honest tag table

| claim | status |
|---|---|
| residue reformulation of the interval path product | PROVED |
| m = 2, 3, 4 C caps reproduce 622 (relative +3..5·10⁻¹⁴, safe side) | COMPUTER-ASSISTED |
| s = 0 control stays ≥ 1.116 (not closed), pairs never (0, 0) | COMPUTER-ASSISTED |
| m = 5..8 pieces ≤ 0.643484 (r0 = 8) | COMPUTER-ASSISTED (outward-rounded) |
| κ(d) ≤ 0.750337 for every d ≥ 10; ≤ 0.749427 for every d ≥ 21 | COMPUTER-ASSISTED (pieces m = 2..8 here, m = 9 and m ≥ 10 from 622) |
| 545 prefactors 1.2852 / 2.5705 and the 0.8927645 rate unchanged | PROVED given 545's assembly (window piece dominates) |
| P1 (mod 8) and P3 (zero-count split) | PROVED |
| P2 (mod 2^12: only (i, j) = (1, 2) for k ≥ 12) | COMPUTER-ASSISTED (exact residues) |
| box k ≤ 17: exactly 6 solutions | COMPUTER-ASSISTED (exhaustive) |
| k ≥ 18: 0 solutions in either slice | COMPUTER-ASSISTED (exact sieve, positive controls) |
| three-bit weight 4, o = 1: exactly 6 solutions on all of ℕ⁷ | COMPUTER-ASSISTED |
| three-bit weight 4, o = 0, 2, 3, 4 | OPEN (untouched here) |
| Key 7.5 415/415 (`--full`), faults 4/4; showcase 19/19 in about 4 s | COMPUTER-ASSISTED |
| Key 7.x strict score | stays 5/7 |

## Next weld

The lattice term is done as a bottleneck: 0.750337 against the window's 0.970415. If the 0.8927645 rate is going to move, it has to be the window piece, which means re-opening 488's window envelope with the same residue-table trick. The window copy s = 0 is exactly the shift the control showed to be stubborn at 1.1169, so the honest version of that question is: how much of that 1.1169 is real, and how much is the envelope's slack?

On #406, the zero-count split should be tried on o = 0, 3 and 4 next, the other shapes where 625 pinned one bit. For o = 3 the trit side is 1 + 3 + 3 + 3 = 10 ≡ 2 mod 8 and the zero count can only be 0 or 1, so mod 3 already separates the two cases. Worth a P3-style split of its own before reaching for a bigger sieve.
