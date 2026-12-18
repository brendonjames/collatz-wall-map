# Build 479: Spatial discrepancy of F_K. The surviving classes form a squashed cube. The only close pair is the two ghost shadows. Everything else spreads out at the cube's own rate, (8/3)^K

Folder: `aperiodic479/` (`scripts/`, `raw/`, this file). The setup is the relay family y ≡ 3 mod 8 ↦ (9y + e3)/8 (letter L), y ≡ 7 mod 8 ↦ (9y + e7)/8 (letter L′). F_K is the set of 2^(K−1) classes mod 2^(3K−1) whose members survive K free steps. I ran four relays side by side:

- B32 (+5, +9);
- its letter-swapped twin (+5, +1);
- gap12 (+5, +17);
- the ghost control B32P (+5, −7), which has a positive fixed point at 7.

**Read-only deps used:** `freecarry447/` and `signalign448/` (definitions of F_K and the free-run ladder), `reposync411/` (namescan) and `harness294/` (selftest). Nothing outside `aperiodic479/` was written.

| file | what it does |
|---|---|
| `scripts/fkspace479.c` | Builds F_K exactly for K = 2..23 (up to 4.2 million classes, 128-bit). For each K it sorts the classes and writes: the lower tail r_(1..16); the overall min gap; the circular gap; which pair achieves it; the branch level of that pair; the bulk min gap (with the top shadow pair cut out); counts below 2^(2K+c) for c = −2..4; and an initial-run check. Runs in about 4 s per relay. |
| `scripts/cube479.py` | The squashed-cube law and the ghost lattice identity, both done exactly in Python integers (`raw/cube.txt`, `raw/cube.json`). |
| `scripts/ana479.py` | Fits and tables (`raw/E1.txt`, `raw/ana.json`). |
| `scripts/verify479.py` | 24 checks, including an independent Python rebuild of F_K for K ≤ 12 (`raw/verify.txt`: 24 PASS / 0 FAIL). |

---

## The short version

1. **F_K is a projected hypercube (PROVED, and checked on 11/11 K for 4 relays).** Every surviving class is

   > r = r_0 + Σ_(j=1..K−1) ε_j·D_j  mod 2^(3K−1),  ε_j ∈ {0, 1},  D_j = −(e7 − e3)·8^j·9^(−(j+1)).

   Here r_0 is the all-L word's class and ε_j says whether letter j got switched. The reason is that the word's accumulated constant C_w is *linear in its letters*. Switching letter j shifts C_w by (e7 − e3)·(power of 9)·(power of 8). Solving 9^K·u ≡ −C_w then moves u by exactly D_j. That's why the K − 1 binary switches give you a cube, flattened down onto the circle mod 2^(3K−1). One extra fact falls out: the generators sum to −(e7 − e3) mod 8^(K−1). So the "everything switched" corner sits on the other ghost.

2. **The two ghost shadows are the only close pair (COMPUTER-ASSISTED, K = 2..23).** The overall min gap is exactly |e7 − e3| at every K: 4 for B32 and (+5, +1), 12 for gap12. It's always the same pair. Those are the classes of −e3 and −e7, i.e. the integer shadows of the two negative fixed points, sitting near the top of [0, 2^(3K−1)). They're the cube corners "no switches" and "all switches" (see 1). This is the queue's "repel from the negative hull" hunch turned inside out. The negative hull doesn't just repel. It *plants a pair of points right next to each other at the top of the range*, and that's the one place where F_K bunches.

3. **The bulk spreads at the cube rate (MEASURED).** Cut out that top pair and the smallest remaining gap grows like

   | relay | bulk min-gap slope (log₂ per K) | cube prediction log₂(8/3) |
   |---|---|---|
   | B32 | 1.457 | 1.415 |
   | gap12 | 1.438 | 1.415 |

   Not 2 (which would be full Archimedean repulsion of every pair), and not 1. Here's where 8/3 comes from. A difference of two cube points is Σ δ_j·D_j with δ_j ∈ {−1, 0, +1}. There are about 3^(K−1) distinct difference vectors, all landing on a circle of size 2^(3K−1). So the closest one sits near 8^K / 3^K = (8/3)^K. The smallest bulk gap shows up **at least 7 times** at K = 23 (21,792,143,612 for B32, 18,755,680,948 for gap12). That's what you'd expect if gaps are set by *difference vectors*, since one vector serves many pairs.

4. **The lower tail starts near 2^(2K) and is lumpy (MEASURED).** The min element m_K = r_(1) fits log₂ ≈ 1.870·K + 0.33 for B32 and 1.725·K + 2.58 for gap12 (K ≥ 8). That's a bit under the 2K "uniform" guess. The tail's not uniform either. Below 2^(2K+c), for c = −2..4, there are on average:

   | | c = −2 | −1 | 0 | 1 | 2 | 3 | 4 |
   |---|---|---|---|---|---|---|---|
   | B32 | 0.83 | 1.33 | 1.92 | 3.42 | 5.42 | 10.17 | 18.00 |
   | gap12 | 1.00 | 1.33 | 2.25 | 3.33 | 6.17 | 9.67 | 18.58 |
   | uniform | 0.25 | 0.5 | 1 | 2 | 4 | 8 | 16 |

   So the low end is **over-full** by a factor of 2 to 4, and the excess fades as c grows. Mean r_(i)/(i·4^K) climbs from 0.46 at i = 1 to about 0.9 at i = 16 (B32). Read loosely: the cube's projection doesn't spread evenly, and it leaks a little extra mass towards the bottom. It doesn't leak *much*, though. Nothing gets below about 2^(1.7K).

5. **The ghost lattice identity (PROVED; checked on 4094/4094 words per relay, K ≤ 11).** For a K-letter word w, let y\*_w be the rational periodic point (9^K·y\* + C_w = 8^K·y\*). Then every u that follows w satisfies

   > 9^K·u + C_w = 8^K·u_K, so u_K = (9/8)^K·(u − y\*_w) + y\*_w and u ≡ y\*_w mod 8^K.

   Every y\*_w lies in the hull [min(−e), max(−e)] = [−9, −5] for B32. The least such u is exactly the least representative formula the C code uses.

6. **What the lattice identity can and can't do (PROVED, plus an honest gap).** The solutions (u, u_K) form one line of lattice points, (u_0 + 8^K·t, u_K0 + 9^K·t). Positivity of u_K only says u − y\*_w ≥ (8/9)^K·(1 − y\*_w). That's a *shrinking* margin, so the identity alone doesn't keep u away from the hull. The real distance comes from the congruence. y\*_w is a rational with odd denominator 9^K − 8^K, and its 2-adic residue mod 8^K is a scrambled number. The cube law (1) is exactly the statement of *how* it gets scrambled, one letter at a time. So "why is min F_K about 2^(2K)?" gets this answer: 2^(K−1) cube corners land mod 2^(3K−1), they're spread at least as well as a cube allows, and the only corners pinned near the hull are the two ghost shadows, which sit at the **top** of the range (as −e mod 2^(3K−1)), not the bottom.

7. **The initial-run law (congruence PROVED, size factor COMPUTER-ASSISTED, every class K ≤ 23).** Suppose a class's word starts with a run of a equal letters with constant e (a counted up to K − 1). Then r + e ≡ 0 mod 8^a. That's the ghost identity of 5 applied to the constant word, whose periodic point is exactly −e. On top of that, r + e ≥ 4·8^a, and the ratio (r + e)/8^a bottoms out at exactly 4.000. This is the queue's "u ≡ −5 mod 8^a ⇒ u ≥ 8^a − 5", sharpened by a factor of 4. So min(u + 5) over words opening with L, and min(u + 9) over words opening with L′, are both at least 4·8^a.

8. **Letter-swap conjugacy (PROVED, checked every K).** The shift y ↦ y + 4 swaps the residues 3 and 7 mod 8 and sends (e3, e7) to (e7 − 4, e3 − 4). So (+5, +9) and (+5, +1) are the same relay viewed from 4 units over. Their tails differ by exactly +4 at every K. That's why the two rows in `raw/E1.txt` have identical fits.

9. **Lethal control (B32P, (+5, −7)).** Here a positive fixed point exists (y = 7), and every switch-cube statement still holds (1 and 5 pass on B32P too). But:
   - r_(1) = 7 for every K ≥ 3. The ghost lives *inside* [1, ∞), so the floor is gone.
   - The initial-run law fails, as it should.
   - Its smallest bulk gap is identical to gap12's at every K, because both have |e7 − e3| = 12 and generators D_j that agree up to sign. (The full gap multisets do differ, since a different r_0 lands the cube differently mod 2^(3K−1); Build 480 checks this.) The generators depend only on |e7 − e3|, and the ghost's position lives entirely in r_0.

   That's the cleanest possible separation: **spacing = the switch cube, floor = where r_0 sits.** If the setup had a bug that made the floor appear for free, B32P would show it. It doesn't.

---

## Status ledger

| claim | tag |
|---|---|
| F_K = projected cube r_0 + Σ ε_j·D_j, D_j = −(e7 − e3)·8^j·9^(−(j+1)) | PROVED (linearity of C_w in the letters); COMPUTER-ASSISTED check 11/11 K × 4 relays |
| Σ D_j ≡ −(e7 − e3) mod 8^(K−1); −e3 and −e7 classes are both in F_K | PROVED; checked |
| Overall min gap = \|e7 − e3\|, achieved by the two ghost shadows, K = 2..23 | COMPUTER-ASSISTED |
| Bulk min gap ~ 2^(1.46K) (B32), 2^(1.44K) (gap12), against cube count (8/3)^K | MEASURED; the 8/3 count argument is HEURISTIC |
| Smallest bulk gap repeats ≥ 7 times at K = 23 | COMPUTER-ASSISTED |
| m_K ≈ 2^(1.87K) (B32), 2^(1.73K) (gap12) | MEASURED |
| Low tail over-full by 2–4× relative to uniform | MEASURED |
| Ghost lattice identity, u ≡ y\*_w mod 8^K, y\*_w in hull | PROVED; checked 4094/4094 words × 4 relays |
| Lattice positivity alone gives only an (8/9)^K margin | PROVED (one line of algebra) |
| Initial-run law r + e ≡ 0 mod 8^a | PROVED |
| ... and r + e ≥ 4·8^a (ratio min exactly 4) | COMPUTER-ASSISTED (all classes K ≤ 23) |
| Letter-swap conjugacy y ↦ y + 4 | PROVED; checked |
| A proved lower bound min F_K ≥ 2^(cK) for some c > 0 | OPEN |

---

## Where it breaks, and the next welds

- **The thing still missing is a lower bound on the bottom of a projected cube.** We now know F_K exactly, as {r_0 + Σ ε_j·D_j} mod 2^(3K−1), with explicit generators. "How small can a subset sum of the D_j get, mod 2^(3K−1)?" is a clean, finite, purely 2-adic question. A meet-in-the-middle search on the generators (split the K − 1 switches in half, sort both halves, sweep) would hit K ≈ 40 in seconds. Then the slope 1.87 could be tested way past where the full enumeration dies.
- **Each D_j is 8^j times a unit.** So switch j only touches bits ≥ 3j. That's why the low bits of a class are decided by its *first* few letters (the initial-run law is the a-letter version of this). A carry-by-carry argument running up the bits, one letter per octal digit, is the natural route to a proved floor. It's 449's digit tree again, now with the cube's explicit generators.
- **Build 480 takes:** the cube law, the ghost identity, the min-gap = |e7 − e3| fact, the initial-run law and the B32P control as fast checks for `seam55_check.py`.
