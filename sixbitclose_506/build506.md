# Build 506: stages C, D and E fall, and six-bit weight 3 is closed across ℕ⁹ with exactly the 22 census values

**Folder:** `sixbitclose_506/`. **Read-only deps:** `sixbit480_486/` (the welded sieve `sieve486.c`, the refiner `refine486.py`, the closed a = 0 branch, stages A and B), `sixbitw3_457/` (the census and pins), `multibit425/` (the lens-on-slices pattern), `twobit318/` (the weight-3 lens `lens318.py`), `reposync411/`, `harness294/`. Nothing outside this folder was written. Binaries were compiled into `/home/user/work/bin` and temp dirs, and every Python run used `-I -B`.

The equation on the bench:

  1 + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  0 < g < h < i < j < k,  a < b < c.

Read it as a number with exactly six binary ones whose ternary digits are three ones and the rest zeros. 457 proved the bottom bit is 2⁰, and 486 closed the a = 0 branch and showed that a ≥ 1 forces g ≤ 17 and h ≤ 17. This build finishes the job.

## Scripts

| script | what it does |
|---|---|
| `scripts/pins506.py` | shared helpers: the mod 8 pin (cell parity), the mod 3 pin (free odd-count mask), job lines, the census reader |
| `scripts/p0_506.py` | P0: the pin table, the census check, and 56 planted controls (r = 3 and r = 2 free powers, every branch) with lethal nudges |
| `scripts/stagesCD506.py` | stage C (136 slices, three free bits ≥ 18) and stage D (680 slices, two free bits ≥ 18) through `sieve486.c` in batch mode; every post-23041 state goes to `refine486.py` |
| `scripts/stageE506.py` | stage E (2,380 slices, one free bit ≥ 18) through `lens318.py`, imported read-only; plus the direct box k ≤ 17 |
| `scripts/ghosts506.py` | anatomy of every state that got through 23041: which exact integer identity it is the shadow of, and why it got that far |
| `scripts/crosspairs506.py` | belt and braces: the 31 stage C slices with g ∈ {1, 2} rerun on all pairs of every parity |
| `scripts/verify506.py` | the verifier |

`sieve486.c`, `refine486.py` and `lens318.py` are used exactly as 486 and 318 left them. They are compiled or imported from their read-only folders and are not copied or edited.

## Short version

- **Six-bit weight 3 is CLOSED across ℕ⁹ (PROVED + COMPUTER-ASSISTED).** The complete solution set is exactly the **22 census values**: 16 with a ≥ 1 and 6 with a = 0. The largest is 4,785,157. Nothing else exists anywhere.
- **Stage C (136 slices, three free bits ≥ 18): all dead, so i ≤ 17.** The sieve ran 73.0 billion cells. Three triples got through 23041, and the refiner killed all three with prime **25601**.
- **Stage D (680 slices, two free bits ≥ 18): all dead, so j ≤ 17.** The sieve ran 365.1 billion cells. Twelve slices left 29 states past 23041, and the refiner killed all of them with primes **61441** or **40961**.
- **Stage E (2,380 slices, one free bit ≥ 18) plus the box k ≤ 17.** Every Stage E slice was certified by 318's weight-3 lens with **0 open leaves**, in 15 s. The only solution with k ≥ 18 is **533,637** = 1 + 2² + 2⁷ + 2¹⁰ + 2¹³ + 2¹⁹ = 3² + 3⁷ + 3¹². The box k ≤ 17 holds exactly the other 20 values.
- **Two premises in the brief did not hold as stated, and the build reports them as found.**
  1. "Stage C has no ghosts and dies cleanly." It does die, but not cleanly. Its three stragglers are **ghosts**: each is the shadow of an exact small identity, such as 1 + 2¹⁰ + 2¹³ + 2¹² + 2¹⁵ + 2¹⁷ = 177,153 = **3 + 3 + 3¹¹**. All 38 post-23041 states of stages C and D are such shadows. Two of them are genuine census solutions (196,833 and 6,669) seen with their top bits standing in for the free bits.
  2. "Check the mod 8 pins when i = 2" cannot apply. Since 1 ≤ g < h < i, i is at least 3, and only g and h ever touch LHS mod 8.

  The brief's census fact checks out. No census solution has i ≥ 18, or even j ≥ 18 with a ≥ 1.
- **A bonus explanation for 486.** 486's "sticky" stage B triple in slice g = 10 (free exponents 12, 13, 15, 17 mod 480, killed only by 25601) is the same ghost: 1 + 2¹⁰ + 2¹² + 2¹³ + 2¹⁵ + 2¹⁷ = 177,153 = 3 + 3 + 3¹¹. That is why five primes in a row failed on it, and why it was 25601 that finally worked.

## P0: the pin table (`raw/P0.txt`)

**The mod 8 rule, from scratch.** A power of 3 is 1 mod 8 if its exponent is even and 3 mod 8 if it is odd. So with o₃ odd exponents among a, b, c, the right side is 3 + 2·o₃ mod 8: that is 3, 5, 7, 1 for o₃ = 0, 1, 2, 3. On the left, every bit from 2³ up vanishes mod 8, so LHS mod 8 is 1 + 2^g + 2^h, taken mod 8 (only bits 1 and 2 matter, and those can only be g and h). Each LHS residue picks exactly one o₃:

| slice shape | LHS mod 8 | o₃ | which cell parity | (g, h) pairs |
|---|---|---|---|---|
| g ≥ 3 | 1 | 3 (all odd) | odd pairs | 105 |
| g = 1, h ≥ 3 | 3 | 0 (all even) | even pairs | 15 |
| g = 2, h ≥ 3 | 5 | 1 (one odd, two even) | even pairs | 15 |
| (g, h) = (1, 2) | 7 | 2 (two odd, one even) | odd pairs | 1 |

This is exactly the brief's table. `verify506.py` re-derives it by brute force over all 136 (g, h) and all 8 parity patterns of (a, b, c).

**Why one parity class of cells is enough.** A cell is an unordered pair of two of the three trit exponents, taken mod 2¹⁶. The third exponent is forced by the 2-adic log mod 2¹⁸. The equation does not care which trit is called a, b or c, so a solution is caught by *any* cell built from two of its exponents.
- With o₃ = 3 or 2 there are always two odd exponents, so the odd pairs catch it.
- With o₃ = 0 or 1 there are always two even exponents, so the even pairs catch it.

So the "AND" branches in the brief (an odd-even cell with the forced ghost on the other side) are covered by symmetry. Each slice runs 2¹⁵ · (2¹⁵ + 1)/2 = **536,887,296** cells. To be safe anyway, `crosspairs506.py` reruns all 31 slices with g ∈ {1, 2} on **all 2,147,516,416 pairs of every parity** (see the cross-check below).

**The mod 3 rule.** 3^a + 3^b + 3^c ≡ 0 mod 3 when a ≥ 1. On the left, 2^x ≡ (−1)^x, so 1 + (#even bits) − (#odd bits) over the five non-zero bits must be ≡ 0. That forces the odd count to be **0 or 3**. With q odd fixed bits, the free odd count n must satisfy q + n ∈ {0, 3}; that is the sieve's MASK.

**Census check.** All 16 census values with a ≥ 1 obey the table, obey the mask, and have a cell of the chosen parity: **0 omissions**. A small surprise: every one of them has odd count exactly 3, never 0.

**Planted controls: 56/56 survive, and 56/56 lethal nudges die.** For each o₃ branch, each mask, each allowed free odd count, and both r = 3 and r = 2 free powers, the build plants an exact solution of `3^a + 3^b + 3^c − E = (free powers)` and runs it through `sieve486.c` in plant mode with the branch's cell parity. Half the plants are small, like 3⁴ + 3⁴³ + 3⁹⁸ − E = 2²¹ + 2³⁰. The other half are far out, with trits up to 3¹³¹⁰⁷⁴ and free bits past 5,000. Every plant comes out of 23041 with its own state. Moving E by 2²⁰⁰ kills every plant.

## E1: stage C (`raw/E1_stageC.txt`)

E = 1 + 2^g + 2^h, with three free bits i < j < k all ≥ 18. Batch runs: 106 slices on odd pairs (818 s) and 30 on even pairs (227 s), for **1,044 s** of sieve on 4 threads.

| | cells | stage-1 survivors | joint clock 32 | clock 480 | after 97 · 414721 | after 23041 |
|---|---|---|---|---|---|---|
| 136 slices | 73,016,672,256 | 1,161,730,104 | 95,250 | 12,664 | 26 | **9 states (3 triples)** |

The 3 triples sat in slices (10, 13), (1, 10) and (6, 7). `refine486.py` ran each one through 57601, 4801, 14401, 1153, 115201, 55201 and 43201, which all failed to kill, and then **25601** killed every one. 

> **Stage C theorem (COMPUTER-ASSISTED).** If a ≥ 1 and g < h ≤ 17, then i ≤ 17.

## E2: stage D (`raw/E2_stageD.txt`) and stage E (`raw/E2_stageE_box.txt`)

**Stage D.** E = 1 + 2^g + 2^h + 2^i, with two free bits j < k both ≥ 18. 470 slices ran on odd pairs (3,380 s) and 210 on even pairs (1,674 s), for **5,055 s** in total.

| | cells | stage-1 survivors | joint clock 32 | clock 480 | after 97 · 414721 | after 23041 |
|---|---|---|---|---|---|---|
| 680 slices | 365,083,361,280 | 127,378,134 | 41,289 | 1,565 | 34 | **29 states in 12 slices** |

All 29 died in the refiner, every one at 61441 (3-clock 30720 = 2¹¹ · 15) or 40961 (3-clock 40960 = 2¹³ · 5).

The brief's "rational ghosts" are slices where E itself is a sum of three powers of 3, so the free part would have to be 0. They exist: E = 39, 85, 325, 2433 in stage D (slices (1, 2, 5), (2, 4, 6), (2, 6, 8), (7, 8, 11)), and 13, 37, 273 in stage C. **None of them got past 23041.** No pair of powers of 2 can be 0 modulo every lock prime at once, so these die in the sieve like everything else.

> **Stage D theorem (COMPUTER-ASSISTED).** If a ≥ 1 and g < h < i ≤ 17, then j ≤ 17.

**Stage E.** Each of the 2,380 slices g < h < i < j ≤ 17 becomes one equation:

  2^k = C + 3^a + 3^b + 3^c,  C = −(1 + 2^g + 2^h + 2^i + 2^j),  k ≥ 18.

That equation goes straight into 318's lens, imported read-only, with the same call 425 used (start level 2, depth cap 40). The lens works 3-adic level by 3-adic level, pins k with 2 as a primitive root mod 3^(level+1), and kills leaves with its pinned and coset primes. It covers a ≥ 0, so it sees both branches.
- **2,380 slices, 19,650 certified leaves, 0 open, 15.3 s.**
- One solution: slice (2, 7, 10, 13) at k = 19 with trits (2, 7, 12), which is **533,637**. The lens found it without ever reading the census.
- Cross-check: re-sliced as (2, 7, 10, 19) with the free bit allowed down to 6, the lens finds the same number through k = 13. Moving slice (2, 7, 10, 13) by 2²⁰ makes it find nothing.

**The box k ≤ 17.** All C(17, 5) = 6,188 numbers 1 + 2^g + … + 2^k with k ≤ 17, checked exactly. It gives **20 weight-3 hits**: 15 with a ≥ 1 and 5 with a = 0. That is every census value except 533,637 (k = 19) and 4,785,157 (k = 22).

## The ghosts: what got through 23041, and why (`raw/E2_ghost_anatomy.txt`)

This is the most interesting thing the build turned up. Take each surviving state at face value: free exponents as the small numbers 0 to 479 that the state holds, then N = E + Σ 2^x, written in base 3. **All 38 states** (9 from stage C, 29 from stage D) turn out to be the shadow of an exact integer identity whose "free" bits are below 18:

| slice | identity | what's off |
|---|---|---|
| C (10, 13) | 1 + 2¹⁰ + 2¹³ + 2¹² + 2¹⁵ + 2¹⁷ = 177,153 = 3 + 3 + 3¹¹ | repeated trit |
| C (1, 10) | 1 + 2 + 2¹⁰ + 2¹¹ + 2¹² + 2¹⁹ = 531,459 = 3² + 3² + 3¹² | repeated trit |
| C (6, 7) | 1 + 2⁶ + 2⁷ + 2⁹ + 2⁹ + 2¹⁰ = 2,241 = 3³ + 3³ + 3⁷ | repeated trit and repeated bit |
| D (5, 6, 7) | 1 + 2⁵ + 2⁶ + 2⁷ + 2¹⁶ + 2¹⁷ = **196,833** = 3 + 3⁹ + 3¹¹ | **a genuine census solution** |
| D (2, 3, 9) | 1 + 2² + 2³ + 2⁹ + 2¹¹ + 2¹² = **6,669** = 3³ + 3⁴ + 3⁸ | **a genuine census solution** |
| D (1, 10, 11), (1, 6, 9), (3, 4, 8), (2, 5, 13), (2, 5, 14) | e.g. 531,459 = 3² + 3² + 3¹², 6,723 = 3⁴ + 3⁴ + 3⁸, 4,377 = 3 + 3⁷ + 3⁷, 32,805 = 3⁸ + 3⁸ + 3⁹ | repeated trit (in (3, 4, 8) and (2, 5, 14) also a repeated bit) |
| D (3, 5, 7), (8, 10, 11), (8, 10, 14), (2, 3, 6), (2, 8, 10) | e.g. 2ⁱ + 2ⁱ = 2^(i+1) with 2,217, 19,713, 65,613, 9,477 | repeated bit |

**The mechanism, by hand.** The sieve assumes every free bit is ≥ 18, so it forces the last trit exponent from 3^c ≡ E − 3^a − 3^b (mod 2¹⁸). For an identity whose free bits start at 2^m with m < 18, that congruence is wrong by about 2^m, so the forced exponent agrees with the true one only to some 2-adic depth (here 2⁹ to 2¹¹). The sieve also works on *multisets* of free exponents and lets two trit exponents share a residue, so a repeated digit is no obstacle to it.
- Every lock prime whose 3-clock carries a 2-part at or below that depth reads the ghost and the identity as the same thing, so it cannot tell them apart.
- 23041 reads 2⁸, 414721 reads 2⁹, and the refiner's first seven primes read at most 2⁸ (stage C) or 2⁹ (stage D).
- The killers are the first primes that look one level deeper: **25601** (3-clock 2¹⁰ · 25) for the stage C ghosts, which agree to 2⁹; **61441** (2¹¹ · 15) and **40961** (2¹³ · 5) for stage D, where some ghosts agree to 2¹⁰ or 2¹¹.

This is the same deep-2 ghost mechanism 486 found in the a = 0 branch, but coming from *below* the threshold rather than above it. The refiner's greedy choice found these primes by itself.

So the brief's reasoning ("no census hit has i ≥ 18, so stage C has no ghosts") was the right instinct pointed at the wrong ghosts. A genuine solution only leaves a ghost when its *free* bits sit below 18, and the real ghost supply is much richer than the census: every near-identity with a doubled digit counts.

## Belt and braces: all pairs for the 31 slices with g ∈ {1, 2} (`raw/E3_allpairs_C.txt`)

For the 31 slices whose pin is not "all odd" (g = 1 or g = 2), `crosspairs506.py` reran stage C on **every pair of every parity**, 2,147,516,416 cells per slice, 66.6 billion in total, in 632 s.
- 32.7 billion of those cells die at once with **no 2-adic log**: the target E − 3^a − 3^b is not a power of 3 mod 2¹⁸. That is the mod 8 pin enforcing itself, because powers of 3 are only ever 1 or 3 mod 8. Exactly 3/4 of the pairs die for g = 1 with h ≥ 3 and for g = 2, and 1/4 for (1, 2). The parity table above is the same statement made by hand.
- The rest: 41,017 joint survivors, 5,546 at clock 480, and 3 states past 23041. Those 3 are the same 531,459 = 3² + 3² + 3¹² ghost in slice (1, 10), now seen from all three of its cells, and the refiner kills them again.
- **Verdict: 31/31 dead.** Running the odd-even arrangements the brief asked for changes nothing, as the symmetry argument says it should.

## The closing theorem

Put it all together:
- f = 0 (457: the right side is odd).
- **a = 0:** exactly 739, 811, 2191, 2215, 8749 and 4,785,157 (486, closed in ℕ⁸).
- **a ≥ 1:**
  - g ≤ 17 (486, stage A);
  - h ≤ 17 (486, stage B);
  - **i ≤ 17 (stage C)**;
  - **j ≤ 17 (stage D)**;
  - with g < h < i < j ≤ 17 fixed, k ≥ 18 gives only **533,637** (stage E, lens);
  - k ≤ 17 gives the **15** box hits with a ≥ 1.

> **Theorem (PROVED + COMPUTER-ASSISTED).** The solutions of 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c with f < g < h < i < j < k and a < b < c in ℕ⁹ are exactly the 22 numbers
>
> 111, 739, 741, 811, 813, 819, 2191, 2199, 2215, 2277, 2439, 2457, 6669, 7299, 8749, 8757, 8775, 65691, 66339, 196833, 533637, 4785157.
>
> Sixteen have a ≥ 1, and six have a = 0. The largest is 4,785,157 = 2⁰ + 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁰ + 3⁷ + 3¹⁴.

The "PROVED" part is the reduction: the pins, the stage split, the symmetry that makes one cell parity complete, and the multiset meet-in-the-middle being complete (486). The "COMPUTER-ASSISTED" part is the finite sweeps: about 438 billion cells in stages C and D, 2,380 lens certificates, and 6,188 box numbers, all in exact modular or big-integer arithmetic.

## Verification

`python3 -I -B scripts/verify506.py` gives **40/40 PASS** (`raw/verify.txt`). It recompiles `sieve486.c` from 486's folder into a temp dir and checks:
- a byte-for-byte P0 rerun: the pin table, 0 census omissions, 56/56 plants and 56/56 lethal nudges;
- independent brute force over parities for the mod 8 and mod 3 rules, and that every parity pattern has a cell of the chosen parity;
- stages C and D: every slice ran exactly once with 536,887,296 cells and its pinned mask, every slice with states was refined, and every archived refinement says ALL DEAD (3 in C, 12 in D);
- the ghost anatomy rerun (38/38 explained), and that the only genuine values among the shadows are census values;
- the all-pairs cross-check (31/31 dead);
- byte-for-byte reruns of stage C slice (1, 2) and stage D slice (2, 7, 10);
- a rerun of stage E and the box (2,380 slices, 0 open, 533,637 in slice (2, 7, 10, 13));
- the a = 0 list from 486, the union giving exactly the 22 census values, and a big-integer recheck of all 22.

Lethal controls and controls:
- 56 nudged plants die;
- nudging slice (2, 7, 10, 13) by 2²⁰ removes 533,637 from the lens;
- re-slicing as (2, 7, 10, 19) finds it again through k = 13;
- a plant survives under its own mask and dies under the wrong one.

`harness294/blindspot_harness.py --selftest` passes (`raw/harness.txt`). The name scan is in `raw/namescan.txt`. No read-only folder was written to: `twobit318/scripts/__pycache__` still holds only its old file, and nothing under the dependency folders changed.

## Claim ledger

| claim | tag |
|---|---|
| mod 8 pin table (four slice shapes) and mod 3 mask; one cell parity class is complete by symmetry | PROVED (+ brute-force check over parities) |
| 16/16 a ≥ 1 census values obey the pins; 56/56 plants survive; 56/56 nudges die | COMPUTER-ASSISTED |
| stage C: 136 slices dead (3 triples need 25601), so i ≤ 17 | COMPUTER-ASSISTED |
| stage D: 680 slices dead (29 states need 61441 or 40961), so j ≤ 17 | COMPUTER-ASSISTED |
| stage E: 2,380 lens certificates, 0 open; only 533,637 at k ≥ 18 | COMPUTER-ASSISTED |
| box k ≤ 17: exactly 20 values | COMPUTER-ASSISTED (exact) |
| **six-bit weight 3 closed in ℕ⁹: exactly the 22 census values** | **PROVED + COMPUTER-ASSISTED** |
| every post-23041 state of C and D is the shadow of an exact identity with free bits below 18 (repeated digit, or a genuine census value) | COMPUTER-ASSISTED (38/38) |
| the ghost survives every lock whose 3-clock 2-part is at most its agreement depth; the first deeper prime kills it | PROVED for the mechanism (2-adic argument) + MEASURED (depths 2⁹–2¹¹, killers 25601 / 61441 / 40961) |
| 486's sticky g = 10 stage B triple is the shadow of 177,153 = 3 + 3 + 3¹¹ | COMPUTER-ASSISTED (exact identity, matching free residues) |

## Next doors

1. **Seven bits against three trits.** Same machine, one more free power. The ghost anatomy says what to expect: near-identities with a doubled digit will leave stragglers in every stage, so the refiner should seed its prime pool with primes whose 3-clock carries 2¹⁰ to 2¹³.
2. **Kill ghosts at the source.** Every straggler here could be predicted before the sweep by listing the small near-identities in each slice. A "ghost register" built from the box enumeration, extended to digit-2 identities, would let the sieve add the right deep prime up front instead of finding it in the refiner.
