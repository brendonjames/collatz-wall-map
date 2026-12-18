# Build 517: Lock 5b. Half of your calendar theorem is now a theorem for every age, and the other half got squeezed down to a much smaller piece. The period: D_j(u; h) doesn't change when the phase moves by 2^(3+3j), cell by cell, on all three machines. That's PROVED for all j, and it's why the period is 8^j. The zero sum: I can't close it by hand for all j yet, but I can prove that the mod-32 calendar sum equals the mod-16, mod-8 and mod-4 sums. So the whole zero-sum statement is exactly the coin-level (mod 4) calendar, and that one is zero for j = 2, 3, 4 and nonzero (±800) at j = 1, which is precisely the known exception. Shell stratification cuts the j = 6 shot bound's looseness from 167× to 50×. The uniform RMS sits within 3.3× of the truth on B₃,₂, but on B32P it undershoots, so it can't be a bound

Folder: `calendarproof517/` (`scripts/`, `raw/`, this file). The kernel is ballcov446/rho4shot477's, verbatim. For an ancestor cell u mod 2^(3j) at phase h = P^d, the two sibling children (digits c and c + 4) each grow j − 1 more levels. D_j(u; h) = 32·Σ_r side₀[r]·side₁[r] − tot₀·tot₁ is the collision excess of their landings mod 32, with weights 2^(−S) (ρ = ½). I write D^(b) for the same thing with collisions counted mod 2^b, so D = D^(5).

**Read-only deps used:** `rho4shot477/` (kernel, its bound rows and true shot values in `raw/ana.json`), `ballcov446/` (context: its calendar), `occupancylock512/` (its `tree512.c`, rebuilt into `/tmp`, for the ρ⁴ shell occupancies), `reposync411/`, `harness294/`. Nothing outside `calendarproof517/` was written. C went into `/tmp`. Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/cal517.c` | `period`: per-cell checks of the period theorem and the halving identity. `calsum`: exact full-period calendar sums at every modulus 2^b, b = 1..5. `shell`: max deviation per free-run shell and the uniform RMS. |
| `scripts/shell517.py` | E1/E2: stratified bound vs 477's bound vs truth (`raw/E1_E2_shell.txt/.json`). |
| `scripts/verify517.py` | `raw/verify.txt`, including a pure-Python re-implementation of the kernel. |

---

## The short version

### 1. P0(a): the period theorem (PROVED for every j ≥ 1, all three machines)

> **D_j(u; h + s·2^(3+3j)) = D_j(u; h) for every cell u, every phase h and every s.**

Here's why. Push the phase change through the tree by hand.

1. **The first step.** Sibling q starts at u + t_q·h, with t₀ = c and t₁ = c + 4. Moving h by s·2^(3+3j) moves sibling 0 by c·s·2^(3+3j) and sibling 1 by (c + 4)·s·2^(3+3j). That's the same amount mod 2^(5+3j), because the extra 4·s·2^(3+3j) = s·2^(5+3j) falls off the top. **Both siblings shift together.**
2. **Deeper digits.** At level i ≥ 1 the phase is h·P^i, and the image only matters mod 2^(5+3j−3i). The shift sits at bit 3 + 3j, which is at or above that for every i ≥ 1. So it vanishes.
3. **No coin ever sees it.** Each step multiplies the shift by 9/8 (or 25/8), the same for both letters, so after k steps it sits at bit 3 + 3j − 3k. At level j − 1 that's bit 6. Coins read bits 0 and 1, and letters read bit 2. Every path, every coin and every weight is unchanged.
4. **At the leaves** every landing of both siblings moves by the same amount mod 32. A common shift doesn't change Σ_r side₀[r]·side₁[r]. So D is unchanged.

The phase orbit h = P^d mod 2^(3+3j) has length exactly 2^(3j) = 8^j, so **the calendar's period divides 8^j for every j.** (Exactly 8^j was measured in 446/477 for j = 2..5.) Checked: 0 violations on 3,000 random (u, h, s) per machine and age, j = 2..6, and again in pure Python.

### 2. P0(b): the zero sum, reduced to the coin level (PROVED reduction; COMPUTER-ASSISTED base)

**The halving lemma (PROVED, every j ≥ 1, every b ≥ 3):**

> **D^(b)(u; h) + D^(b)(u; h + 2^(3j+b−3)) = 2·D^(b−1)(u; h).**

It's the same bookkeeping with a smaller shift β = 3j + b − 3. The common part c·2^β lands at bit b at level j − 1. That's ≥ 3, so no coin and no letter sees it, and at the leaves it's a common shift. The relative part, 4·2^β between the siblings, lands at leaf bit b − 1 times an odd number. Level-1 digits only matter below bit b + 3j − 3 = β, so they don't see it either. So the second phase looks at sibling 1's landings slid by half the modulus, and adding the two folds the mod-2^b collision count into a mod-2^(b−1) one.

Now sum over a full period. h ↦ h + 2^β is a bijection of the phase set (the units ≡ 1 mod 8 mod 2^(3+3j)), so the two sums on the left are equal:

> **Σ_period D^(5) = Σ_period D^(4) = Σ_period D^(3) = Σ_period D^(2).**

So your zero-sum theorem for all j is **exactly** the statement "the coin-level calendar Σ_(d, u) D_j^(2)(u; P^d) is 0." That's collisions of the two siblings' leaf coins (image mod 4), summed over every cell and every phase.

**Exact sums (COMPUTER-ASSISTED, integers, `raw/P0_calsums.txt`):**

| j | B₃,₂, b = 1 / 2 / 3 / 4 / 5 | B₅,₂ | B32P |
|---|---|---|---|
| **1** | 0 / **800 / 800 / 800 / 800** | 0 / 800 / … | 0 / **−800 / −800 / …** |
| 2 | 0 / 0 / 0 / 0 / 0 | all 0 | all 0 |
| 3 | all 0 | all 0 | all 0 |
| 4 | all 0 | all 0 | all 0 |

This is the reduction showing itself in the data. At j = 1 the calendar sum isn't zero, and it's the same nonzero number at b = 2, 3, 4, 5. The lemma says it has to be, and the whole obstruction lives at the coin level. At j = 1 the two siblings are a single step apart, and their coins are pinned by the opposite letters they start on. From j = 2 on, one free level in between randomises the coins, and the coin calendar is exactly balanced.

- **So the all-j zero sum is OPEN, but it's now a sentence about 4 residues instead of 32:** for j ≥ 2, over all cells and phases, the two siblings' leaf coins collide exactly 1/4 of the time (weighted). That's checked exactly for j = 2, 3, 4 here, and the full mod-32 version for j = 5 in Build 477.
- **j = 6 numerically:** the per-cell theorems (period and halving) are checked at j = 6. The full j = 6 sum is 2^18 phases × 2^18 cells × 64 leaves, about 4·10¹², and it didn't fit. Neither did the mod-4 sum, which costs the same.

### 3. E1/E2: the shell-stratified shot bound (COMPUTER-ASSISTED)

477's bound pulled out the single worst cell: shot ≤ 2·max_u|D − D̄|·√Z_d(ρ⁴)/Z_m(ρ²). The stratified version takes the worst cell **per free-run shell** of the depth-d image and weights it by that shell's exact ρ⁴ mass from the tree:

> shot ≤ 2·√(Σ_r Z_d(ρ⁴; S_r)·max_(u∈S_r)|D − D̄|²) / Z_m(ρ²).

It's a valid bound by the same one-line argument, and it holds at all 246 points (both machines). Medians, bound/true shot, ρ = ½:

| j | 1 | 2 | 3 | 4 | 5 | **6** |
|---|---|---|---|---|---|---|
| B₃,₂, 477 max bound | 1.9 | 7.6 | 16.9 | 36.3 | 83.2 | **167** |
| B₃,₂, **stratified** | 1.2 | 1.7 | 4.4 | 11.3 | 22.3 | **50** |
| B₃,₂, uniform RMS (not a bound) | 1.1 | 1.7 | 2.0 | 2.5 | 2.9 | **3.3** |
| B32P, max bound | 1.03 | 1.03 | 1.45 | 2.8 | 5.5 | 8.8 |
| B32P, stratified | 1.01 | 1.00 | 1.40 | 2.4 | 4.3 | 6.8 |
| **B32P, uniform RMS** | **0.61** | **0.37** | **0.23** | **0.22** | **0.22** | **0.17** |

- **Stratifying by shells buys 3.3× at j = 6** (167 → 50). It doesn't get under 5×. The worst cell inside the bulk shell r = 0 is still far worse than typical. The shells split mass by free run, but the bad cells aren't the long-free-run ones.
- **The uniform RMS is what you'd like the bound to be.** It's within 3.3× of the truth at every age on B₃,₂. **But it's not a bound.** On B32P it undershoots the real shot by 2.6× to 6×, because the ghost puts almost all its ρ⁴ mass on one cell, and that cell's deviation is far above the uniform average. **That's the lethal control earning its keep.** Any argument that replaces "worst cell" by "typical cell" has to prove the ρ⁴ mass is spread out, which is exactly what fails on the ghost.

---

## Status ledger

| claim | tag |
|---|---|
| Period theorem: D_j(u; h + s·2^(3+3j)) = D_j(u; h), every cell, every j ≥ 1, B₃,₂/B₅,₂/B32P | PROVED; 0 violations in 45,000 C samples + 300 Python |
| Calendar period divides 8^j for every j | PROVED (corollary) |
| Halving lemma D^(b)(h) + D^(b)(h + 2^(3j+b−3)) = 2D^(b−1)(h), b ≥ 3 | PROVED; checked j = 2..6 (b = 5) and j = 2, 3 (b = 3, 4, 5, Python) |
| Σ_period D^(5) = Σ_period D^(2) (zero sum ⟺ coin-level zero sum) | PROVED |
| Coin-level calendar sum = 0 for j = 2, 3, 4; = ±800 at j = 1 | COMPUTER-ASSISTED, exact integers |
| Zero sum for every j ≥ 2 | OPEN, reduced to the mod-4 sibling coin collision rate 1/4 |
| Stratified ρ⁴ shot bound valid at 246/246 points; j = 6 looseness 167× → 50× | COMPUTER-ASSISTED |
| Uniform RMS within 3.3× on B₃,₂ but undershoots 2.6–6× on B32P (not a bound) | MEASURED |

---

## Where it breaks, and the next welds

- **The coin-level calendar is the last piece of your theorem.** Both siblings' leaf coins are (image mod 4) after j steps, and they're built from the same ancestor u. The claim is that, averaged over u and over all phases h ≡ 1 mod 8, the two coin values collide with weighted rate exactly ¼ once j ≥ 2. A natural attack: at j = 2 the middle level adds one free digit with phase hP. Show that sweeping h makes that digit's contribution to each sibling's leaf coin uniform and independent. That's a 2-bit statement, and the j = 1 failure (±800) shows exactly what happens without the middle level.
- **For the shot bound, the next weld is a ρ⁴ spread lemma.** The uniform RMS is the right scale on B₃,₂. Turning it into a bound needs the ρ⁴ mass per cell to be at most a constant times uniform. That's a ρ⁴ version of Build 514's profile-cell TV sentence, and the ghost violates it by a factor of about 6.
