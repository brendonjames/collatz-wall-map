# Build 580: three-bit weight 4, stage B. Below 2¹⁴ the shape equation has exactly 22 solutions, all tiny, all living where every power of 2 is small

**Short version.** 548 killed stage A of the three-bit weight-4 shape at K = 16. That's the part where all three powers of 2 are big (exponent ≥ T = K + 2). What it left is a promise: any solution has its smallest 2-exponent below T. This build goes after that leftover, "stage B", from scratch, and closes it completely in the window K = 14.

- **The engine is 548's join with one marked change.** The 2-adic target can now be any number, not just 0.
- **I split stage B by how many 2-exponents are small** (below T): s = 1, 2 or 3. A mod 8 pin, proved by hand, wipes out most of the small parts before any work is done.
- **The result at K = 14 (T = 16).** 13 one-small joins plus 92 two-small joins ran: 2.3·10¹¹ probes, 1.6·10⁸ survivors past 641, and **24 three-lens survivors, every one of which fails the exact big-integer check**. So neither join path has a solution. The box where all three 2-exponents are below 16 holds exactly **22 solutions**.
- **Combined with 527's stage A at K = 14:** the shape equation 3^a + 3^c + 3^b + 3^d = 2^i + 2^j + 2^k (a, b odd; c, d even; i ≤ j ≤ k with exactly one odd) **has exactly 22 solutions with every trit exponent below 2¹⁴ = 16,384** (COMPUTER-ASSISTED). The biggest is 4,384 = 3⁷ + 1 + 3⁷ + 9 = 2⁵ + 2⁸ + 2¹². An independent brute force over every exponent below 30 finds exactly the same 22.

The full statement across ℕ stays OPEN. The next rung, stage B at K = 16, is priced below at about 2.5 hours.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `threebitw4_580/`. Read-only deps:
- `threebitw4_close548/` for the engine
- `threebitw4_k16_527/` for stage A at K = 14 and the 480-wheel result
- `nafpoly487/` for the J3 residues
- `reposync411/`, `harness294/`

C ran only in `/tmp/b580_w` (the verifier uses `/tmp/b580_verify` and removes it). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/streamjoin580.c` | 548's engine. Its one change, marked in the header: `ET580` in the environment sets the 2-adic target. |
| `scripts/run580.py` | The stage-B driver: jobs, lens sets, exact decisions and the small box. |
| `scripts/verify580.py` | Fresh-code verifier. |
| `raw/E1_stageB_K14.{txt,json}` | The production run: every job's counts and the 22 solutions. |
| `raw/E1_stageB_K10.{txt,json}` | A small run the verifier reproduces live. |

---

## The shape, and where stage A leaves us

The equation is

  3^a + 3^c + 3^b + 3^d = 2^i + 2^j + 2^k,  a, b odd, c, d even, i ≤ j ≤ k, exactly one of i, j, k odd,

with every trit exponent in [0, 2^K). Group the trits as two pairs, P = 3^a + 3^c and Q = 3^b + 3^d. The join pairs P with Q on two kinds of lock:

- **2-adically:** P + Q mod 2^T is compared with the 2-side's low bits.
- **Through three locks that read exponents mod 64:** 65537, 641 and 6700417, all dividing 2⁶⁴ − 1.

Stage A assumes all of i, j, k ≥ T, so the 2-side is invisible mod 2^T and the target is 0. **Stage B is everything else.**

## The split, and the free pin (PROVED)

**The mod 8 pin.** A power of 3 is 3 mod 8 for an odd exponent and 1 for an even one. So each pair P, Q is 3 + 1 = 4 mod 8, and P + Q ≡ 0 mod 8 always. Any 2-exponent ≥ T vanishes mod 8, so the *small part*, the sum of the 2-powers below T, must itself be 0 mod 8. That kills a lot for free:

| s = # of small 2-exponents | small part | survives the pin when | jobs at T = 16 |
|---|---|---|---|
| 1 | 2^m | m ≥ 3 | 13 (m = 3..15) |
| 2 | 2^i + 2^j | i = j = 2, or 3 ≤ i ≤ j | 92 |
| 3 | everything | — | the box: all three 2-exponents < T |

**The parity rule** knocks out a few more for free. If both small exponents of an s = 2 job are odd, no third exponent can make "exactly one odd", so the lens set is empty. That happens in 28 of the 92 jobs.

**What each job does.**
- It sets the 2-adic target to the small part, mod 2^T.
- It hands the engine the lens set of every possible 2-side value mod N₃ = 65537 · 641 · 6700417. The big exponents are free, so each counts mod 64:
  - s = 1: 2^m + 2^j + 2^k for j ≤ k mod 64 under the parity rule (528 or 1,024 residues);
  - s = 2: 2^i + 2^j + 2^k for k mod 64 (32 residues, or none).
- Every three-lens survivor is then decided **exactly**. With V = P + Q in big integers, V minus the small part must be a sum of 3 − s powers of 2, each ≥ T, with the parity rule. No wheel and no sampling are involved.

**The box (s = 3).** Here V < 3 · 2^T, so every trit exponent satisfies 3^e < 3 · 2^16, i.e. e ≤ 11. Brute force over all of it.

## Controls (COMPUTER-ASSISTED)

- **The engine change is inert when unused.** With no `ET580`, the live K = 12 stage A gives 230,815,080 → 3,362,414 → 0, exactly 487 / 527 / 548. Plant mode ignores the variable, and 456's plant passes with 548's counts.
- **Conventions match.** This build's lens-set generator, run on the stage A shape, reproduces 487's 16,400 J3 residues exactly.
- **The join paths catch real solutions (lethal control).** At small K the threshold T is low, so genuine identities fall into the join jobs instead of the box:
  - K = 4: 7 found by s = 1 joins, 6 by s = 2;
  - K = 6: 2 by s = 1, 7 by s = 2;
  - K = 8: the s = 2 path finds 4,384 = 2⁵ + 2⁸ + 2¹².

  So the joins can see a real solution when one is there.
- **Brute force agrees.** Over every trit exponent below 30 and every i, j, k, there are 22 solutions, and the K = 14 list equals that set exactly. That also confirms none has i ≥ 16, consistent with stage A.

## E1. The K = 14 run

| path | jobs | probes | after 65537 | after 641 | after 6700417 | exact solutions | time |
|---|---|---|---|---|---|---|---|
| s = 1 | 13 | 1.64·10¹¹ | 2.05·10¹⁰ | 1.29·10⁸ | 24 | **0** | 201 s |
| s = 2 | 92 (28 empty by parity) | 6.87·10¹⁰ | 8.59·10⁹ | 2.68·10⁷ | 0 | **0** | 664 s |
| box s = 3 | trit exponents ≤ 11 | — | — | — | — | **22** | instant |

**The 24 three-lens survivors** of the s = 1 joins are random residue coincidences. Their count is what the lenses' densities predict, and the exact check kills every one.

**The 22 solutions**, as (a, c | b, d ; i, j, k) with the pairs in sorted order. Each value is listed once, though some values have two spellings:

| value | trits | powers of 2 |
|---|---|---|
| 16 | 3 + 1 + 3 + 9 | 4 + 4 + 8 |
| 40 | 3 + 1 + 27 + 9; also 3 + 9 + 27 + 1 | 4 + 4 + 32, and 8 + 16 + 16 |
| 64 | 27 + 1 + 27 + 9 | 16 + 16 + 32 |
| 88 | 3 + 1 + 3 + 81 | 8 + 16 + 64 |
| 112 | 3 + 1 + 27 + 81 (and 3 + 81 + 27 + 1) | 16 + 32 + 64 |
| 136 | 27 + 1 + 27 + 81 | 4 + 4 + 128, and 8 + 64 + 64 |
| 256 | 3 + 1 + 243 + 9 (and 3 + 9 + 243 + 1) | 64 + 64 + 128 |
| 280 | 27 + 1 + 243 + 9; also 27 + 9 + 243 + 1 | 8 + 16 + 256 |
| 328 | 3 + 1 + 243 + 81 (and 3 + 81 + 243 + 1) | 8 + 64 + 256 |
| 352 | 27 + 1 + 243 + 81; also 27 + 81 + 243 + 1 | 32 + 64 + 256 |
| 784 | 27 + 1 + 27 + 729 | 16 + 256 + 512 |
| 1,216 | 243 + 1 + 243 + 729 | 64 + 128 + 1024 |
| 4,384 | 2187 + 1 + 2187 + 9 | 32 + 256 + 4096 |

That is 13 distinct values and 22 spellings. `raw/E1_stageB_K14.txt` has all 22 lines with exact exponents.

**What the picture says.** Every solution is tiny, and every one has all three 2-exponents below 13. The joins, the part of stage B with even one big 2-exponent, are completely empty in the window. My read is that big 2-powers need the trit side to carry a matching long run of 2-adic cancellation, and the four trits only have two pairs to do it with. That's HEURISTIC, but it's what the counts look like: the survivors past 641 sit right at the random-filter rate, and nothing structured shows up.

## Where this goes next

- **Stage B at K = 16.** That plus 548's stage A would close the 2¹⁶ window. The joins scale by 16× (four times the pairs on each side, half the probes per bucket), so it's about 13 × 3.5 min + 92 × 1.9 min ≈ **2.5 hours** on this box. A natural next build.
- **Across ℕ.** The trit exponents have to be bounded first, and that needs a different idea from the windowed joins. It stays OPEN.

## Honest tag table

| claim | status |
|---|---|
| mod 8 pin: P + Q ≡ 0 mod 8, so the small part is 0 mod 8 | PROVED |
| s = 2 jobs with two odd small exponents are empty | PROVED (parity) |
| engine change inert when unused; conventions equal 487's J3 | COMPUTER-ASSISTED |
| join paths catch genuine solutions at K = 4, 6, 8 | COMPUTER-ASSISTED |
| K = 14 stage B: joins empty, box = 22 solutions | COMPUTER-ASSISTED |
| **shape equation: exactly 22 solutions with every trit exponent < 2¹⁴** (with 527's stage A) | COMPUTER-ASSISTED |
| big 2-exponents need long 2-adic cancellation the four trits can't supply | HEURISTIC |
| stage B at K = 16 | OPEN (priced at about 2.5 h) |
| three-bit weight 4 across ℕ | OPEN |
| 6/7 | not claimed |
