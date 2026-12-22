# Write-ups for builds 544–551, in order

Each build's own report (`buildNNN.md`), copied verbatim from its folder. Builds 544–550 are the eight-build heavyweight run (the calendar, Rung 3a, co-weight 12, the n = 70 dip, three-bit weight 4, weight 54 and the 47 cell, seven-bit weight 3); 551 is Key 7.1, the atlas to 550, the clean gate and this bundle.

## Contents

- Build 544: `calendarzero544/`
- Build 545: `rung3aclose545/`
- Build 546: `coweight12close_546/`
- Build 547: `dip70_72_547/`
- Build 548: `threebitw4_close548/`
- Build 549: `floors54_c_549/`
- Build 550: `sevenbit_241_550/`
- Build 551: `milestone551/`


---

# Build 544: the zero-sum calendar is a theorem for every j ≥ 2, and the exact ladder now runs to K = 72. On the way, the re-checker caught a real bug in 520's engine

Folder: `calendarzero544/` (`scripts/`, `raw/`, this file).

**Read-only deps used:** `calendarproof517/` (the kernel, its period theorem, its halving lemma), `mitm3way520/` (the packed join, its ladder), `relaysweep519/` (the gap classes), `key7arena521/` (context), `reposync411/`, `harness294/`. Nothing outside `calendarzero544/` was written. C went into `/tmp`, and Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/cal544.c` | 517's sibling kernel, verbatim, plus the paired map Φ_β. `exh`: every cell and every phase. `rand`: random pairs. `ctrl`: wrong maps. |
| `scripts/mitm544.c` | 520's packed join, ported to 4 limbs (256 bits, good to K = 85), **with the prefetch-ring fix** (below). |
| `scripts/ladder544.py` | Driver. It re-checks every corner in big integers and reads the ladder out of a deep window. |
| `scripts/complete544.py` | An independent sorted-list meet-in-the-middle in plain Python. It lists every corner and compares the set with the engine's. |
| `scripts/verify544.py` | `raw/verify.txt` |

---

## 1. The calendar: PROVED for every j ≥ 2

### Where 517 left it

517 proved two things. The period divides 8^j. The halving lemma folds the mod-32 calendar down to the mod-4 one. So Σ_period D^(5) = Σ_period D^(2), and the whole zero-sum statement had shrunk to the coin level: "summed over every cell u and every phase h, the two siblings' leaf coins collide exactly a quarter of the time." That was checked for j = 2, 3, 4 and left OPEN for general j.

The halving lemma stalled at b = 2 for a clean reason. It shifted the phase alone, h ↦ h + 2^β. That moves sibling 0's starting point by c₀·2^β. With β = 3j − 1, after j steps of ÷8 the shift lands at bit −1. In other words, it reaches the last letter, and the bookkeeping breaks.

### The fix: move u and h together

Your idea, and it works. Define, on cells u mod 2^(3j) and phases h ≡ 1 mod 8:

> **Φ_β(u, h) = (u − c₀·2^β, h + 2^β),** with c₀ = (3 − u) mod 4.

Sibling q starts at u + t_q·h with t₀ = c₀ and t₁ = c₀ + 4. Under Φ_β:

- **Sibling 0 moves by −c₀·2^β + c₀·2^β = 0.** Its starting point doesn't move at all.
- **Sibling 1 moves by 4·2^β = 2^(β+2).**

This only works if Φ_β stays inside the game. For that we need β ≥ 3, so that h stays ≡ 1 mod 8 and u mod 4 doesn't change (so c₀ and the two starting coins don't change either). Then Φ_β is a bijection of (cells × phases), with inverse (u + c₀2^β, h − 2^β).

Now push everything through the tree, using the same bookkeeping as 517. Each step is y ↦ (9y + e)/8 (or 25y), so a shift δ that's a multiple of 8 on the way in comes out as exactly 9δ/8. Coins read bits 0–1, and letters read bit 2.

**(a) β = 3j − 1 (the b = 2 → 1 step).**
1. **Sibling 1, level 0:** shift 2^(3j+1). After k steps it sits at bit 3j + 1 − 3k ≥ 4 for every k ≤ j − 1, so no coin or letter sees it. At the leaf (k = j) it lands at bit 1: **+2 mod 4**.
2. **Deeper levels, both siblings:** the phase at level i is hP^i, so it changes by 2^β·P^i, and a node there moves by t_i·2^β·P^i. That's at bit 3j − 1 ≥ 5 when it's added, and at bit 3j − 1 − 3k on the way down. It reaches the leaf at bit **3i − 1 ≥ 2**: it never touches a coin or letter, and it's invisible mod 4.
3. **So** sibling 0's leaf histogram mod 4 is unchanged, and sibling 1's is rotated by 2. Fold the two together:

> D^(2)(u, h) + D^(2)(Φ(u, h)) = 4Σ_r s₀[r]·(s₁[r] + s₁[r + 2]) − 2·tot₀·tot₁ = **2·D^(1)(u, h)**.

**(b) β = 3j − 2 (the b = 1 → 0 step).**
1. **Sibling 1, level 0:** shift 2^(3j). It's at bit ≥ 3 at every level and at **bit 0 at the leaf: +1 mod 2**.
2. **Deeper levels:** they land at bit **3i − 2 ≥ 1**, so the leaf parity can't see them.
3. **So** sibling 0's parities are unchanged, and sibling 1's even and odd masses swap:

> D^(1)(u, h) + D^(1)(Φ(u, h)) = 2·tot₀·(s₁[0] + s₁[1]) − 2·tot₀·tot₁ = **0, pair by pair.**

There's one bit of hygiene: reducing u − c₀2^β back into [0, 2^(3j)) adds a multiple of 2^(3j) to *both* siblings. That lands at leaf bit 0 as a common shift, and a common shift can't change a collision count (517's period bookkeeping again).

**Sum over a period.** Φ is a bijection, so Σ D^(2)(Φ) = Σ D^(2), and (a) gives Σ D^(2) = Σ D^(1). Then (b) gives Σ D^(1) = −Σ D^(1), so it's 0. With 517's halving lemma:

> **THEOREM (PROVED, every j ≥ 2, B₃,₂, B₅,₂ and B32P):** Σ over one period of D_j^(b) = 0 for b = 1, 2, 3, 4, 5. In particular the age-j sibling collision excess mod 32 sums to zero over every full calendar period.

**Why j = 1 is the exception, and it's the only one.** At j = 1 the two shifts are 2^2 and 2^1, and both are < 8, so either one knocks h off 1 mod 8. There's no legal partner phase, and the ±800 is what's left over. The theorem's boundary sits exactly on the archived data.

### Checks (`raw/P0_pairs.txt`, `raw/CTRL_wrongmaps.txt`)

- **Exhaustive, j = 2, 3, 4, all three machines: 51,130,368 pairs.** Sibling 0's histogram is unchanged, sibling 1's is rotated or swapped exactly as claimed, and both identities hold. The full-period sums at b = 1 and b = 2 are 0. **0 failures.** (COMPUTER-ASSISTED)
- **Random, j = 5, 6, 7: 1.8M pairs, 0 failures.** The verifier repeats the histogram claims in an independent pure-Python kernel.
- **Lethal controls.**
  - Shift h alone (517's move): both identities fail on 30–80% of pairs.
  - Wrong u-sign at β = 3j − 2: fails on every pair.
  - Swap the two β's: fails.
  - At j = 1, every sample leaves the phase set.

  One control that *didn't* bite is worth saying out loud. At β = 3j − 1 the u-sign doesn't matter after reduction mod 2^(3j), because 2c₀·2^(3j−1) ≡ 0. That's a real identity, not a loophole.

## 2. The ladder

### A bug in 520's engine, caught by a duplicate

The first deep-window run at K = 64 died on my driver's new assertion: **the same corner came back twice.** I traced it to 520's prefetch ring. The ring had PF = 32 slots. At step g it wrote entry g into slot g mod 32, and then *in the same step* read slot (g − 32) mod 32 for the join. But that's the same slot, so it read the entry it had just written.

- **Entries 0–31 of every chunk were never joined.**
- The last 32 entries were joined twice.
- It's harmless while a chunk streams ≤ 32 sums, which is why every small-K test passed.

An independent plain-Python join (`complete544.py`) settles it (`raw/E2_completeness.txt`):

| K | reference corners | 520 engine | fixed 544 engine |
|---|---|---|---|
| 30 | 307 | 307 | 307 |
| 36 | 271 | **140 distinct, 131 missing, wrong minimum** | 271, exact |
| 40 | 244 | 222 distinct, 22 missing | 244, exact |

The fix is two lines: a ring of 64 slots, written at g mod 64 and read at (g − 32) mod 64.

**Did the bug corrupt the archive?** At K = 63–64 a chunk streams 2^21 sums, so only 1 in 65,536 low sums was skipped. That's unlikely to hide the record, but unlikely isn't certified. Rerun with the fixed engine: **m₆₃ and m₆₄ are exactly 520's values.** 508 and 511, which supplied K ≤ 62, have no ring, and the regression rows match them too. **So no archived rung changes. What changes is that K = 63, 64 are now certified by a correct engine.**

### The deep window: one run, many rungs

Free-running K steps depends only on y mod 2^(3K−1). So the corners of F_K below 2^B are **exactly** the positive integers below 2^B that free-run at least K steps. Run the join with a wide window, B ≈ 2K + 18, which gives about 262,000 corners. Then the rest of the ladder falls out for free:

> **m_K′ = the least listed corner with free run ≥ K′,** certified for every K′ whose record shows up below 2^B.

It's 520's "m₆₃ = r₂(62)" observation, turned into a tool.

| run | window | corners | wall | rungs it certifies |
|---|---|---|---|---|
| K = 56 (Hh 27) | 2^130 | 262,878 | 10 s | 56 … 66 |
| K = 60 (Hh 29) | 2^138 | 263,197 | 51 s | 60 … 69 |
| K = 62 (Hh 29) | 2^142 | 262,899 | 134 s | 62 … 70 |
| K = 63 (Hh 29) | 2^144 | 261,968 | 340 s | 63 … 72 |
| K = 64 (Hh 29) | 2^146 | 262,070 | 585 s | 64 … 72 |
| **K = 65 (Hh 29, 4 limbs, n = 194 bits)** | 2^148 | 261,528 | 1,128 s | 65 … 72 |

(Hh = 29 instead of 30 halves the table, so it can share the box with Build 546. The cost is twice the stream.) **All six runs agree on every rung they share, and every corner was re-checked in Python big integers.**

### The new rungs (COMPUTER-ASSISTED, exact)

| K | m_K | log₂ m_K | notes |
|---|---|---|---|
| 65 | 729,342,016,079,174,942,456,632,590,827,201,315,035 | 129.10 | = r₂(64) |
| 66 | 1,062,893,634,961,858,802,775,365,419,768,030,529,303 | 129.64 | |
| 67 | 49,198,829,513,910,004,931,697,978,277,847,861,559,287 | 135.18 | free-runs 69 |
| 68 | same | | |
| 69 | same | | |
| 70 | 2,180,552,576,395,048,121,350,146,046,823,160,328,310,523 | 140.65 | |
| 71 | 8,449,389,247,459,291,323,266,991,217,345,804,193,846,807 | 142.60 | free-runs 72 |
| **72** | same | **142.60** | |

> **Every positive y < m₇₃ coasts at most 72 free steps, and m₇₃ > 2^148.** No corner of F₆₅ below 2^148 free-runs 73.

- **Slope:** log₂ m_K ≈ 1.988·K over K = 20..72. It's still 2.
- **Over-delivery:** new over-delivering rungs at K = 67, 68 and 71. The lemma r₍₂₎(K) ≤ step(m_K) holds on all of them.
- **A triple over-delivery at 67.** m₆₇ free-runs 69, so it's the record for three rungs in a row. The gap from m₆₆ to m₆₇ is 2^5.5, the biggest single jump on the whole ladder.

### The 519 follow-up: one cube, three labellings (PROVED + checked)

The generators are D_t = −(e₇ − e₃)·8^t·9^(−(t+1)), so a relay with gap g = 4u has generators exactly u times the gap-4 ones. Starting point included, **F_K(5, 5 + 4u) = { u·(y + 5) − 5 : y ∈ F_K(5, 9) } mod 2^(3K−1).** It's the same cube, relabelled by an affine map. The verifier checks the set equality for u = 3, 5 and K = 2..12. But multiplying by 3 or 5 scrambles the order mod 2^n, so the record doesn't go to the record: the image of the gap-4 record ranks 3rd to 14th. **So there's one cube, but three genuinely different ladders.** The equal slopes come from the shared cube. The different m_K come from the labelling.

## 3. Status ledger

| claim | tag |
|---|---|
| Paired map Φ_β is a bijection of (cells × phases ≡ 1 mod 8) for β ≥ 3 | PROVED |
| D^(2) + D^(2)∘Φ_(3j−1) = 2D^(1), and D^(1) + D^(1)∘Φ_(3j−2) = 0, pair by pair, every j ≥ 2 | PROVED; 0 failures on 52.9M pairs |
| **All-j ≥ 2 zero-sum calendar (b = 1..5), B₃,₂ / B₅,₂ / B32P** | **PROVED** (OPEN → PROVED) |
| j = 1 exception (±800) = no legal paired shift (β < 3) | PROVED |
| 520's prefetch ring skipped the first 32 low sums of every chunk | COMPUTER-ASSISTED (independent join) |
| m₆₃, m₆₄ unchanged under the fixed engine | COMPUTER-ASSISTED |
| Exact m_K for K = 65..72; m₇₃ > 2^148 | COMPUTER-ASSISTED |
| Slope 1.988 over K = 20..72 | MEASURED |
| Gap-4u cube = affine image of gap-4 cube; records not preserved | PROVED (algebra) + checked |
| Slope exactly 2 for all K | OPEN |

## 4. Next welds

- **The calendar is closed, so the shot bound is the open piece of Lock 5b.** 517's ρ⁴ spread lemma (the uniform RMS is within 3.3× of the truth on B₃,₂ but fails on the ghost) is now the only thing between the calendar and a usable all-j shot bound.
- **The ladder.** At Hh = 30 on an empty box the K = 66 window (2^150) is about 20 minutes, and it would certify through about K = 74. The three-list split from 520 is still the way to buy several rungs at once.

---

# Build 545: Rung 3a, Piece 2 is closed on the whole line. The last lattice sliver caps at 0.9097, and the global rate drops to 0.8927645 for every primitive h

**Folder:** `rung3aclose545/` · **Read-only deps:** `wholeline529/` (its envelope script, rerun into this folder's `raw/`), `alldoverlap488/`, `overlap458/` (the chain and its caps), `fibercancel339/` (chain inputs), `thetaridge403/` (lib403, imported by the chain), `allones426/` (context), `reposync411/`, `harness294/` · **Verify:** `python3 -I -B rung3aclose545/scripts/verify545.py` → `raw/verify.txt`

## The short version

- **The unrolling identity is PROVED, and it's one induction.** If y is in the window [−1, 0] and you add s·3^r to it, the first r steps of the ridge recursion can't tell the difference. The weights only read the position mod 3, and s·3^(r−t) is a multiple of 3 at every step t < r. So
  > R_d(y + s·3^r) = Σ over the 2^r window paths σ of W_σ(y) · R_(d−r)(y_σ + s),

  with the **same** path weights W_σ(y) as the window itself, and every endpoint y_σ back in the window. The shift just rides down the tree untouched until it surfaces as a plain integer s at the bottom. Checked on 5,000 random (d, r, s, w) tuples with exact rational arguments: worst relative error 3.5·10⁻¹⁶.
- **The lattice sliver is closed for every d ≥ 10 (COMPUTER-ASSISTED, rigorous cells):**
  > **F_(d+1)(θ; u) ≤ 0.909686·λ₊^(d+1)** for every θ ∈ [−1, 0] + 3⁹ℤ outside window + 3^dℤ, both slides u = 1, 2.
- **Put the four pieces together and Piece 2 is done.** For every d ≥ 10 and every θ in the period, T_(d+1)[exact d] ≤ 0.970415·λ₊^(d+1). The window (488) is still the worst piece, and every other piece now sits under it.
- **The chain fires.** With every depth group capped below λ₊, the deep tail stops running at 339's rate:
  > **V_m ≤ 1.2852·λ₊^m for every m, so M_s(h) ≤ 2.5705·(λ₊/4)^⌊s/2⌋: 0.8927645 per trit, for 100% of primitive h.** No ℓ(β) cutoff anywhere. (PROVED, computer-assisted rigorous cells; same chain inputs as 458.)

That replaces 339's 0.897791 as the global Rung 3a rate.

## Why 529's "obvious fix" failed, and what changes here

529 already tried to unroll and stopped. Its plan was to compare the surfaced copy with the window one point at a time: find a c with G(z + s) ≤ c·g(z) for every z in the window, then use L g ≤ λ₊g on the path sum. It needs c × 1.117 < 1, so c < 0.895. But the edge kills that. At z = −1 and s = 1 the surfaced point is 0, which is the window's own edge, so G(z + s) = g(0) and c is about 1. That's an honest wall for a **pointwise** comparison.

Here's the move. Don't compare pointwise. Push the comparison through the operator first.

Write Ĝ(z) for the worst surfaced value: the max over every s ≢ 0 mod 3 of G((z + s) mod 3⁹). It's a function on the window. The identity says the lattice copy is bounded by L^r Ĝ, and L is a positive operator. So the question is how fast L^r Ĝ falls under λ₊^r·g, and that's a question about the **whole** function, not its worst point.

- At r = 0 the ratio Ĝ/g is 1.0013 at the edges, so the naive comparison fails, exactly as 529 found.
- **One step later it's 0.8466.** The edge point z = 0 has children 0 (weight 2) and −⅔ (weight 1). The surfaced copy at −⅔ is far off-window, where Ĝ is around 0.5, while g(−⅔) is near the top of the window. So one step dilutes the edge with a much smaller neighbour. That's the "after one window step the other branch drops deep off-window" picture, and it's right.
- After that it keeps sliding down to a limit near 0.8142, which is basically the ν-weighted average of Ĝ/g, not its worst point.

| r | 0 | 1 | 2 | 3 | 5 | 9 | 12 |
|---|---|---|---|---|---|---|---|
| c_r = max L^rĜ / (λ₊^r g) | 1.00133 | 0.84662 | 0.82247 | 0.81582 | 0.81483 | **0.81423** | 0.81422 |

The sequence can only go down. If L^(r₀)Ĝ ≤ c·λ₊^(r₀)·g, then one more application of L keeps the shape and adds one factor of λ₊. That's the same push lemma 488 used, run on a different function.

So a lattice point needs at least r ≥ 9 unrolled steps (its residue mod 3⁹ is in the window), and c_9 = 0.814230. Times the envelope's window constant 1.116950 gives **0.909455**.

## The bookkeeping that makes it all-d

Take θ = w + s·3^r with w in the window, 3 ∤ s and 9 ≤ r ≤ d − 1. Here's how each case falls out.

1. **Both copies of the defect unroll the same way.** The a-copy is R_d(w/3 + s·3^(r−1)). The b-copy is R_d((w − 2)/3 + (s − u·3^(d−r))·3^(r−1)), and since d − r ≥ 1 the new multiplier is still ≡ s mod 3, so it's not divisible by 3. That covers the queue's worry about r = d − 1, where the slide is at the same scale as the lattice shift. The slide just changes s by a multiple of 3, and it never makes s divisible by 3. **No special case is needed.**
2. **So F_(d+1)(θ; u) ≤ (L^r H_m)(w), with m = d + 1 − r ≥ 2,** where H_m(z) is the sup of R_m(z + s) over every s ≢ 0 mod 3.
3. **m ≥ 9:** 529's envelope gives H_m ≤ β·λ₊^(m−9)·Ĝ. Cap: 1.116950 × c_9 = **0.909455**.
4. **m = 2..8:** the envelope doesn't apply below its seed depth, so H_m is computed straight from interval path products over every s mod 3^m. Then it's pushed 9 steps the same way. The caps are 0.909686 (m = 2), 0.900864, 0.898732, 0.898210, 0.898078, 0.898042, and 0.898028 (m = 8).
5. **κ_lat = max = 0.909686,** set by m = 2. That's the case where the lattice shift is two trits below the period: r = d − 1.

r = d is 488's translates, and r ≥ d + 1 is the window itself. Residues off the window mod 3⁹ are 529's cap. So every θ is in exactly one of the four pieces.

## The chain (`raw/E2_chain.txt`, `scripts/chain545.py`)

`chain545.py` is 458's chain, copied unchanged with its output paths redirected here. It reproduces 458's ℓ(β) ≤ 18 theorem line for line (0.892206) and its old global section. One block is added at the end:

- **Every depth group d ≥ 19 now has a cap** κ·λ₊^(d+1) with κ = 0.970415. So it chains at τ_d = κ^(1/(d+1))·λ₊ < λ₊, using its fiber length d + 1.
- **Its constant C_d** is computed exactly the way 458's `gconst` does it, for d = 19..400. Past 400 it's bounded analytically: C_d ≤ 4A/(κ²λ₊)·q^d, with q = 2·3.2241/λ₊² = 0.6344. The geometric cohort sum converges. The verifier checks that the analytic bound sits above every computed C_d.
- **The not-yet-split ridge base** at level m has mass ≤ 2^m, which is 458's own tail input.
- **Total:** V_m ≤ (Σ_(d≤18) C_d + Σ_(d≥19) C_d + 1)·λ₊^m = **1.2852·λ₊^m**.

The 458 groups contribute 0.2845, and all the deep groups together only 7·10⁻⁴. Asymptotically the bound is just λ₊^m times a constant. The 339 bound B_m is tighter for m < 296, and the new one wins from there on.

## Lethal controls

| control | result |
|---|---|
| Let s ≡ 0 mod 3 back in. That includes s = 0, the window itself, which is the ridge with no defect. | cap **1.117188**, NOT closed. The machinery refuses to cap the ridge, as it must. (`raw/CTRL_all_s.txt`) |
| Naive unrolling with a shift that isn't a multiple of 3 at step 1 | identity fails on 500/500 tuples |
| Pointwise truth at 600 random lattice points, d = 10..12 (exact recursion) | max F/λ₊^(d+1) = 0.736, under the 0.9097 cap |
| Envelope rebuilt from 529's script | β, λ₊ and the 0.922337 cap reproduce 529's archived certificate exactly |

The measured truth (0.736) sits well under the certificate (0.910). The slack is the envelope's ~12% overshoot on the off-window part, which 529 already noted. It doesn't matter here: anything under 1 closes the chain.

## Claims

| claim | tag |
|---|---|
| Unrolling identity R_d(w + s·3^r) = Σ_σ W_σ(w)·R_(d−r)(w_σ + s) | PROVED; 5,000 exact-argument checks |
| c_r(Ĝ) is non-increasing in r (push lemma) | PROVED; the computed sequence agrees |
| Lattice sliver: F_(d+1) ≤ 0.909686·λ₊^(d+1) for all d ≥ 10, u = 1, 2 | COMPUTER-ASSISTED (rigorous cells, outward rounding) |
| T_(d+1)[exact d] ≤ 0.970415·λ₊^(d+1) for every d ≥ 10 (with 488, 529) | PROVED (computer-assisted) |
| Global: V_m ≤ 1.2852·λ₊^m, M_s(h) ≤ 2.5705·(λ₊/4)^⌊s/2⌋, rate 0.8927645 per trit for 100% of primitive h | PROVED (computer-assisted; chain inputs from 339/458) |
| The edge failure of the pointwise comparison (Ĝ/g = 1.0013 at r = 0) | COMPUTER-ASSISTED; it's why 529 stopped |
| Measured lattice truth ≈ 0.74 of λ₊^(d+1) | MEASURED (d = 10..12) |

**What this does not touch.** The rate is still λ₊, the ridge's own eigenvalue, so this is the ceiling, not a step below it. It's a uniform bound on how unit sums decay. It says nothing about any single orbit. The wall stays where it was.

## Files

- `scripts/lattice545.py`: E1, the lattice certificate (and the `all_s` control).
- `scripts/p0_545.py`: P0, the identity checks, the control, and the pointwise lattice values.
- `scripts/chain545.py`: E2, 458's chain plus the all-d block.
- `scripts/verify545.py`
- `raw/env_k9_d9.{txt,json}` and `_Goff.npy`: 529's envelope, rebuilt by its own script.
- `raw/E1_lattice_k9.{txt,json}`, `raw/CTRL_all_s.{txt,json}`, `raw/P0_unroll.txt`, `raw/E2_chain.{txt,json}`, `raw/E2_chain_458part.json`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.

---

# Build 546: the hot leaf (3, [3]) won't crack in one sitting. The checkpointed tree driver is built and regressed, and the leaf stays OPEN

Folder: `coweight12close_546/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `coweight12c_524/` (its node engine `leaves524.py` and the compiled join, imported with bytecode off), plus everything 524 itself imports, `reposync411/` and `harness294/`. Nothing outside this folder was written.

| file | what it does |
|---|---|
| `scripts/tree546.py` | The checkpointed split-tree driver. It appends every finished node to `raw/<tag>.jsonl` the moment it returns, and a restart never searches a finished node again. |
| `scripts/verify546.py` | 8 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `raw/reg_10_45.jsonl`, `raw/reg_10_45.log` | Regression run on node (10, [4, 5]) and its resume. |
| `raw/tree3_s12.log` | The (3, [3]) attempt, including the line recording that I stopped it. |

---

## What happened, straight

The queue wanted the three hot leaves (3, [3]), (2, [2]) and (1, [1]) at co-weight 12, each one split bit by bit until every terminal node is dead. I started with (3, [3]), the coolest of the three.

**Its root node never came back.** I started it at 23:54:54 UTC with a 4,200 s deadline. The deadline is only checked between nodes, and the root is one node, so the deadline never got a chance to fire. I stopped it by hand at 01:31 UTC, after about 5,800 s of wall time, with **0 nodes finished**. The core was shared with up to eleven other threads for most of that time, so the honest statement is this: the root needs **more than about 1.6 hours of one shared core**, and I don't know how much more. (MEASURED, lower bound only)

**For scale:** 524's hardest finished node, the root of (4, [4]), took 335 s. Moving down one bit, from leaf 4 to leaf 3, costs at least a factor of 17.

## Why the hot leaves are hot (HEURISTIC)

Every single-zero leaf (j, [j]) carries the same 11 free zeros, split 6 + 5 across the two sides of the join. So the base join has the same shape at j = 3 as at j = 4. What changes is how much of n the leaf pins:

- the target for the leaf is fixed mod 3^(j+1);
- so the n-classes the base sees are fixed mod a discrete log of that size;
- one bit lower means a 3× coarser pin, so more base hits fall through to the slow Python descent.

That matches what we saw: at leaf 4 the descent got 5,013 base rows and 6481 killed 4,882 of them; at leaf 3 the descent is still chewing. If you want to rebuild the leaf engine, the place to dig is that descent. The C join is not the bottleneck; at (10, [4, 5]) it is 28.7 s of 34.4 s, but at the hot leaves the rows multiply after the join.

## The driver works, and it's regressed

- **Node (10, [4, 5]) through the 546 driver** gives exactly 524's archived record: dead, base 1,464, 64 classes, kills {6481: 1,394, 282429005041: 12,400,290}. verify546 also recomputes it live. (COMPUTER-ASSISTED)
- **Resume:** run the same tag again and the log says "resumed 1 finished nodes", then nothing is searched. (COMPUTER-ASSISTED)

So when someone gives the hot leaves a long unattended run, a restart costs nothing that already finished. That's the one thing this build actually delivers.

## Next move

Give (3, [3]) a dedicated, uncontended multi-hour slot with the driver as it stands. Better still, first port the row descent to C; it's where the leaf-3 time goes. Leaves (2, [2]) and (1, [1]) are strictly hotter and were not started.

## Claim tags

| claim | tag |
|---|---|
| Driver reproduces 524's node (10, [4, 5]) exactly, live and archived | COMPUTER-ASSISTED |
| Checkpoint/resume never repeats a finished node | COMPUTER-ASSISTED |
| Root of (3, [3]) needs more than about 5,800 s of one shared core | MEASURED (lower bound) |
| Why the hot leaves are hot (coarser n pin, so more rows into the descent) | HEURISTIC |
| Co-weight 12 leaves (3, [3]), (2, [2]), (1, [1]) | **OPEN** |
| Global wt₃(2ⁿ) ≤ D − 13 | **OPEN** (needs all three hot leaves) |

---

# Build 547: nine units can't make 2^69 − 1. w_min(2^69) = 11, so the dip at n = 70 is certified, and w_min = 10 at n = 65–68, 70 and 72

Folder: `dip70_72_547/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `dip70close_531/` (`wmin531.c`, the base of the engine), `dbnsdip490/` (its 9-unit witnesses and the 461/490 lineage), `reposync411/` and `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/wmin547.c` | 531's exact engine plus three marked changes (task log, resume, second table off) and a bitset breadth-first table builder. |
| `scripts/run547.sh`, `scripts/run547b.sh` | The exact command lines that produced every raw file. |
| `scripts/verify547.py` | 19 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `raw/P0_table_regression.txt` | Queue builder vs bitset builder, same checksum, and the table sizes. |
| `raw/P0_bench_n69_k8.txt` | The same refutation on three table sizes. |
| `raw/P0_regression.txt`, `raw/P0_lethal.txt` | The archived outcomes at n = 53, 61–64, and the unsound-table control. |
| `raw/E1_n69_k9.txt`, `raw/E1_n69_k9_tasks.txt`, `raw/E1_n69_k10_witness.txt` | The nine-unit refutation at n = 69, its per-first-term ledger, and the ten-unit witness. |
| `raw/E2_k8_refutations.txt` | Eight units refuted at n = 65, 66, 67, 68, 70, 72, each with its nine-unit witness. |
| `raw/E2_n71_k9.txt`, `raw/E2_n71_k9_tasks.txt` | The n = 71 nine-unit attempt (see below). |

---

## The picture

We're writing 2ⁿ − 1 as a sum of k terms 2^a·3^b (call them units) and asking for the smallest k. Then w_min(2ⁿ) = k + 1, because the "+1" closes 2ⁿ − 1 back up to 2ⁿ. A **dip** is a place where w_min goes *down* as n goes up. Earlier builds found a 9-unit witness at n = 70 but could only say 9 ≤ units ≤ 10 at n = 69. If 9 units are impossible at 69, then 69 needs 10 and 70 needs only 9: a real dip.

The engine is a depth-first search with one big pruning trick. Every node has a remainder R still to be written, and a table says the fewest nonzero units that can hit R modulo M = 2^A·3^B. If that's more than the units we have left, the whole branch is dead. A REFUTED verdict means every branch was walked or cut by that sound table. A WITNESS is an actual sum that we re-add in big integers.

## P0: a bigger table, built 40× faster

The queue asked for a 2¹⁵·3⁸ table (215 M entries). I went one step bigger, to 2¹⁶·3⁸ = 429,981,696 entries, because the build turned out to be cheap once the builder was fixed.

**The builder.** 531 built the table with a plain queue, one residue at a time. I rebuilt it as a bitset sweep: the frontier at cost c is a bitset, and each unit u shifts and ORs it into the cost-(c+1) set. Same breadth-first layers, much better memory traffic.

| table | queue builder | bitset builder | same table? |
|---|---|---|---|
| 2¹²·3⁶ at n = 53 | 1.8 s | 0.2 s | fnv64 f884505304b24c1f both |
| 2¹²·3⁶ at n = 69 | 2.6 s | 0.2 s | fnv64 1371acd5bab4d260 both |
| 2¹⁴·3⁷ at n = 69 | 120.3 s | 3.1 s | fnv64 6fc83e1137cf45e7 both |
| 2¹⁵·3⁸ | — | 46 s | cost histogram 1:737 2:192,322 3:17,977,167 4:184,003,424 5:12,817,197 |
| 2¹⁶·3⁸ | — | 100 s | cost histogram 1:770 2:217,679 3:23,888,637 4:351,389,261 5:54,485,348 |

(COMPUTER-ASSISTED; the 39× speedup at 2¹⁴·3⁷ is MEASURED.)

**What the bigger table buys** on the same job, eight units at n = 69:

| table | nodes | wall |
|---|---|---|
| 2¹⁴·3⁷ (531's) | 1,379,211,920, exactly 531's count | 90.7 s (contended) |
| 2¹⁵·3⁸ | 928,368,405 | 22.6 s |
| 2¹⁶·3⁸ | 720,024,398 | 14.9 s |

So the queue's 215 MB table cuts the tree by a third, and one more doubling cuts another fifth. (MEASURED)

**Regression with the big table:** n = 53, 61, 62, 63, 64 give exactly the archived outcomes (7|8, 8|9, 7|8, 8|9, 8|9 = refuted | witness), and every witness re-adds to 2ⁿ in big integers. **Lethal control:** raise every nonzero table cost by one, which makes the table unsound, and the engine "refutes" 8 units at n = 53, where a witness exists. The table really is what's doing the cutting, and an unsound one gets caught. (COMPUTER-ASSISTED)

## E1: nine units at n = 69, REFUTED

```
n 69 k 9 REFUTED nodes 45233502874  cutM1 43719589168  (1571.2 s)
```

That's 45.2 billion nodes, 96.7% of them cut by the table, in 26 minutes on a shared 4-core box. The task ledger lists **137 first terms**, each searched to the end, and their node counts add up to the total exactly. Since each first term is logged only when its whole subtree is done, the ledger is also a restart point: a crash halfway would have kept every finished first term. (COMPUTER-ASSISTED)

With the ten-unit witness at n = 69 (re-added in big integers), that gives:

> **w_min(2^69) = 11 exactly** (COMPUTER-ASSISTED), and with the nine-unit witness at n = 70, **w_min(2^70) = 10**. The dip 11 → 10 at n = 69 → 70 is certified.

## E2: w_min = 10 at n = 65, 66, 67, 68, 70, 72

| n | 8 units | wall | 9-unit witness |
|---|---|---|---|
| 65 | REFUTED (649,744,718 nodes) | 20.6 s | yes |
| 66 | REFUTED (1,015,662,221) | 115.5 s | yes |
| 67 | REFUTED (816,291,238) | 26.5 s | yes |
| 68 | REFUTED (948,307,791) | 59.7 s | yes |
| 70 | REFUTED (1,366,095,402) | 89.7 s | yes |
| 72 | REFUTED (1,693,626,006) | 557.9 s | yes |

Every witness re-adds to 2ⁿ in big integers. So **w_min(2ⁿ) = 10 for n = 65, 66, 67, 68, 70, 72.** (COMPUTER-ASSISTED; walls are MEASURED on a box running three other builds.)

**n = 71, nine units: OPEN, and resumable.** The run hit its 2,400 s cap after 55.1 billion nodes with **56 first terms finished** and logged in `raw/E2_n71_k9_tasks.txt` (n = 69 needed 137 in all, so this is likely somewhat under half). A restart with the same task log skips those 56 and carries on; the REFUTED line only prints once every first term is logged. The same run found a **ten-unit witness** at n = 71 (re-added in big integers), so w_min(2^71) ≤ 11. (CAPPED run: MEASURED; the witness: COMPUTER-ASSISTED)

## So the w_min line from 64 to 72 reads

| n | 64 | 65 | 66 | 67 | 68 | 69 | 70 | 71 | 72 |
|---|---|---|---|---|---|---|---|---|---|
| w_min | 10 | 10 | 10 | 10 | 10 | **11** | 10 | ≤ 11 (9 units open) | 10 |

n = 69 is the odd one out: the only n in 64–72 so far that needs eleven. A guess worth testing later (HEURISTIC): 2⁶⁹ − 1 is hard because it has no cheap 3-adic structure near the top, so the greedy-ish big first terms leave remainders the table can't cut. The task ledger has the per-first-term node counts if you want to see where the work went.

## Claim tags

| claim | tag |
|---|---|
| Bitset builder gives byte-identical tables (3 sizes, fnv64) | COMPUTER-ASSISTED |
| Bitset builder 39× faster at 2¹⁴·3⁷ | MEASURED |
| Regression n = 53, 61–64 with the 2¹⁶·3⁸ table; lethal control | COMPUTER-ASSISTED |
| w_min(2^69) = 11 | COMPUTER-ASSISTED |
| w_min(2^70) = 10, the dip at 70 | COMPUTER-ASSISTED |
| w_min(2ⁿ) = 10 for n = 65–68, 72 | COMPUTER-ASSISTED |
| w_min(2^71) ≤ 11 (ten-unit witness) | COMPUTER-ASSISTED |
| w_min(2^71) exactly | OPEN (nine units: 56 first terms done, resumable) |
| Why 69 is hard | HEURISTIC |

---

# Build 548: all 64 chunks of K = 16 are joined, and every one of the 1,944 three-lens survivors dies to the 480 wheel. Three-bit weight 4, stage A, is dead at K = 16

Folder: `threebitw4_close548/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `threebitw4_k16_527/` (`streamjoin527.c`, the base of the engine, and `refine527.py`, run as is), `nafpoly487/` (the J3 reach set and the plants), `reach65537_456/` (through 487), `reposync411/`, `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/streamjoin548.c` | 527's segmented join with four marked speed changes and no change to what is counted (below). |
| `scripts/run548.sh` | All 64 chunks, one process per chunk, resumable: a chunk with a CHUNK line is skipped on rerun. |
| `scripts/verify548.py` | 17 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `raw/E1_K12_regress.txt`, `raw/E1_K14_regress.txt`, `raw/E1_K14_surv.txt` | Regressions against 487 / 527. |
| `raw/CTRL_plant1_K10.txt`, `raw/CTRL_plant2_K12.txt` | The two planted quadruples. |
| `raw/E1_K16_chunks_all.txt`, `raw/E1_K16_surv_all.txt` | One CHUNK line per chunk; every three-lens survivor as (a, c, b, d). |
| `raw/E2_refine_K16_all.txt` | 527's 480-wheel refiner on every survivor, with its genuine-identity control. |

---

## The equation

Three-bit weight 4, stage A, with o = 2:

  2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d),  a, b odd, c, d even, exactly one of i, j, k odd,

with every trit exponent in the window [0, 2¹⁶). Pair (a, c) on the left with (b, d) on the right. Their 2-adic values have to cancel mod 2^18, and then three locks (65537, 641, 6700417) ask whether the sum can be three powers of 2 with the right parity. 527 built this as a chunked join over the 32,768 two-adic buckets. It covered chunks 0–6 before its cap.

## P0: what I changed, and what I didn't

The queue's plan was a disk partitioner: walk the 2³⁰ pairs once, write them into 64 chunk files, and stop re-walking them for every chunk. I profiled first, and it's aimed at the wrong cost. In a K = 16 chunk the two pair walks are 2 × 2³⁰ cheap additions. The join itself does **2.95·10¹⁰ probes and 1.48·10¹⁰ candidate checks** per chunk. So the walks are a few percent of the time, and a 13 GB partition would buy almost nothing. (MEASURED)

What I did instead, all inside the join, and none of it changes a single count:

1. **Both pair walks run on every thread**, with atomic bucket counters. The order inside a bucket changes, but the counting sort by residue mod 65537 makes every count order-free.
2. **The 641 lens without a division.** Inside a probe, x mod 65537 is already known: it's the offset being probed. The two primes are coprime, so x mod 65537·641 is in J2 exactly when x mod 641 is in a 641-bit mask A_s, built once per offset. The right pair stores its value mod 641 in a spare field. So the test is a subtraction and one bit lookup, with no 64-bit modulo and no random read into a 5 MB table.
3. **J3 membership by an open-addressing hash** instead of a binary search.
4. A run takes a chunk range and prints one CHUNK line per finished chunk. A crashed or killed run loses at most the chunk in flight, and the machine did restart once during this run.

**Regression (COMPUTER-ASSISTED, all exact):**

| test | result |
|---|---|
| K = 12 | 230,815,080 → 3,362,414 → **0**, as 487 / 527 |
| K = 14 | 14,771,998,052 → 214,426,198 → **48**, as 487 / 527, and the 48 survivors are the same (a, c, b, d) set as 527's |
| plants | both planted quadruples pass all three lenses, with every count equal to 527's plant runs |
| K = 16, chunks 0–6 | every CHUNK field equals 527's line (probes, all three lens counts, survivors) |

**Speed, honestly (MEASURED).** On a quiet box 527 did a chunk in 96–162 s on 3 threads. Here chunks took 60–261 s on 4 threads, depending on how many other heavyweight runs were sharing the box. The last six chunks ran with the box nearly free, at 60–63 s each. So with one extra thread, that's about 1.6× faster than 527's best chunk. The extra thread explains part of that and changes 2 and 3 the rest; these logs can't split the two.

## E1: the full K = 16 sweep

**64 / 64 chunks done**, buckets 0 … 32,767: 100% of stage A at K = 16.

| | total over 64 chunks | per chunk |
|---|---|---|
| probes | 1,890,859,352,064 | 2.95·10¹⁰ |
| after 65537 | 945,394,594,688 | 1.48·10¹⁰ |
| after 641 | 13,719,229,178 | 2.14·10⁸ |
| after 6700417 | **1,944** | 23–40 |

527's projection for the whole job was ≈ 1,900 three-lens survivors. The count came in at 1,944, so the lenses kept behaving like honest random filters right to the last bucket. Every survivor is printed as (a, c, b, d) with its value x mod N₃, and verify548 recomputes every x from scratch.

## E2: the 480 wheel

97, 414721 and 23041 have 2-clocks 48, 160 and 480, all dividing 480. 480 is even, so reducing an exponent mod 480 keeps its parity. So a survivor's V = 3^a + 3^c + 3^b + 3^d has to land, mod 97·414721·23041, in the set of 2^i + 2^j + 2^k with i, j, k mod 480 and exactly one of them odd. 527's `refine527.py` tests exactly that, and I ran it unchanged on all 1,944 survivors (1,944 distinct):

> **alive after the 480-wheel lenses: 0.** (COMPUTER-ASSISTED, `raw/E2_refine_K16_all.txt`)

**Lethal control:** all 30 genuine small identities with every exponent < 30, found by brute force, pass the 480-wheel test (30/30). So the wheel can't kill a real solution, and the survivors die because they aren't one.

> **Three-bit weight 4 (o = 2), stage A, is dead at K = 16 (COMPUTER-ASSISTED).** There's no solution with every trit exponent below 2¹⁶ in stage A's shape. K = 14 was 487's and 527's; K = 16 is now 64/64.

## Claim tags

| claim | tag |
|---|---|
| The four engine changes leave every count unchanged (K = 12, 14, plants, chunks 0–6) | COMPUTER-ASSISTED |
| The 641-mask test is equivalent to the J2 lookup (coprime moduli, remainder theorem) | PROVED |
| Disk partitioning would not speed this up much: the join, not the walks, is the cost | MEASURED |
| All 64 chunks: 1,944 three-lens survivors | COMPUTER-ASSISTED |
| Every survivor dies to the 480 wheel; genuine identities pass it | COMPUTER-ASSISTED |
| Three-bit weight 4, stage A, dead at K = 16 | COMPUTER-ASSISTED |
| Three-bit weight 4 for every K | OPEN |
| About 1.6× faster per chunk than 527 on a nearly free box (one more thread) | MEASURED |

---

# Build 549: the lone 47 won't break. It survives L = 108, 60 and 90 at threshold 48. Meanwhile an early-exit engine, regressed exactly, pushes weight 54 to 2,550 parent cells

Folder: `floors54_c_549/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `floors54_522/` (the 30,465 parent cells and its three chain logs), `fast108_482/` (`fastlift482.c`, `fast482.h`, `chain482.py`), `floors50_421/` (`coweight421.c` and its `E2_coweight108.txt`), `raykiller405/` (`cold405.h`), `cyclotail341/` (`lib341.py`, for the exact orders o_L), `reposync411/`, `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/fastlift549.c` | 482's lift engine with an early-exit digit sum (EARLY = 0 restores 482's arithmetic exactly). |
| `scripts/fast482_copy.h`, `scripts/cold405_copy.h` | Byte-for-byte copies of the archived headers. |
| `scripts/chain549.py` | 482's chain driver with its own work directory and log names. |
| `scripts/regress549.py` | Batch-by-batch comparison against 522's archived logs. |
| `scripts/coweight549.c` | 421's co-weight lifter plus extra moduli in any order, a class-sharing mode and a capped digit sum. |
| `scripts/verify549.py` | 17 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## P0: the lone 47 cell

**Where it comes from.** For powers 2ⁿ off the 2⁸ shadow ray, 421 bounded the co-weight (how many trits are *not* 1) cell by cell. For each n-cell and each position D of the top trit it takes the best bound from several moduli 3^L − 1, and the cell's floor is the minimum over the lifts and over D. All 176 straggler cells cleared 44. After L = 108, 175 of them sat at 53 or more, and one cell, (c, t) = (531,440, 62,157), sat at **47**. That one cell is the reason D − 48 off the ray is out of reach.

**The queue's plan: L = 120 and 144.** Those moduli are exactly factored (lib341), but the lift is the problem. A residue known mod M after L = 108 has to be split into F = lcm(M, o_L)/M pieces:

| next modulus | lifts per residue after L = 108 |
|---|---|
| L = 120 | 5,542,648,395,519,895 ≈ 5.5·10¹⁵ |
| L = 144 | 3,163,455,044,349,872 ≈ 3.2·10¹⁵ |

At our engine's rate that's on the order of a million core-years. So the route as written is shut. (COMPUTER-ASSISTED pricing, exact)

**What I did instead.** I took the whole chain to threshold 48 and asked which (n, D) pairs actually carry the 47.

1. **Regression.** `coweight549.c` at threshold 44 reproduces 421's line for this cell exactly: 0 survivors, minimum 47. (COMPUTER-ASSISTED)
2. **Class sharing.** The L = 108 bound depends on n only through n mod o₁₀₈. Residues that agree mod G = gcd(M, o₁₀₈) have lifts that run through the *same* 551,853 classes. So each class is scanned once, and residues are only looked at when some bound in the class drops under the threshold. At threshold 48 that turns **118,558 residues into 6,916 classes**. On a test with survivors, class mode and the per-residue mode give identical residue and D-pair counts at every stage. (COMPUTER-ASSISTED)
3. **Capped digit sum.** The bound is 13 − wt(K) + S₃(V), and S₃ is summed from the low chunk up. Once the partial sum reaches the threshold the answer is decided, so the rest is skipped. Survivors stay exact.

**Results at threshold 48:**

| stage | residues in | residues out | D-pairs | min joint |
|---|---|---|---|---|
| L = 108 (class mode) | 118,558 | **14** | 18 | 47 |
| L = 60 (525,041 lifts each) | 14 | 909,104 | 1,348,704 | — |
| L = 90 (59,225 lifts each, class mode) | 909,104 | **924** | 1,188 | **47** |

So **the 47 survives L = 108, 60 and 90 together.** After L = 90 the modulus is at 120 bits, and every next useful modulus overflows the 128-bit residue arithmetic: L = 66 needs 9.1 million more lifts, L = 120 needs 2.1 billion. (COMPUTER-ASSISTED)

**The small moduli are useless here.** L = 24, 26, 27, 36, 39 cost nothing (F = 1) and prune nothing. L = 30, 28, 22 lift and prune nothing either. L = 49 takes 14 residues × 1,421 lifts to 19,711 survivors; that kept almost all of them, and the run after it was killed for memory at L = 45. The reason is simple: an L-trit bound can't be much more than L + 13 − wt(K), and for L ≤ 52 that usually sits below 48.

**Reading it (HEURISTIC).** A minimum that sits at exactly 47 through three independent large moduli doesn't look like a random dip. It looks like a structural low point of this cell, a D position where the 2-adic shape of n forces the upper trits to agree with something sparse. If that's right, **D − 48 off the ray may simply be false on this cell**, and the honest target is D − 47. That's the next question: find the actual (n, D) pairs among the 924 and look at what they share.

## E1: the early-exit engine and the weight-54 push

**The shortcut.** We only care whether a lift has S₃(y) < 54. The digit sum is peeled off in base-3³⁶ chunks from the low end, and every chunk adds something ≥ 0. So as soon as wt(K) + partial ≥ T, the lift is certainly not a survivor and the remaining chunks are skipped. Survivors are exact; the per-residue minimum is exact below T and reported as T above it.

**Regression against 522, batch by batch:**

- parents 0..269 (27 batches, archived): survivors identical at every stage of every batch; min-hist identical below 54 and identical above 54 once 522's values are capped at 54. (COMPUTER-ASSISTED)
- verify549 reruns parents 0..9 live with both builds: EARLY = 0 matches 522 exactly, min-hist included; EARLY = 1 matches up to the cap.

**The push.** One run from parent 1,300 with batches of 50, a 55-minute wall budget and 4 threads, on a box that was also running three other builds the whole time:

- **22 batches, parents 1,300..2,399 (1,100 parents), every one CLEARED: 0 survivors at L = 108.** All of them are bound-48 cells, the band right after 522's weakest 665. (COMPUTER-ASSISTED)
- Wall time 3,373 s against a 3,300 s deadline (the deadline is checked between batches, so the last batch finished past it).
- Every batch's L = 108 stage left **0 survivors**, and its min-hist sits entirely at 54 or above: on this band, the deep lift clears with no slack to spare, just as 522 saw.
- The log keeps one line per batch plus each stage's survivor count and min-hist: `raw/E1_chain549_T54_from1300.txt`.

**Profiling, honestly (MEASURED).** On a quiet box 522 ran at 0.72 s per parent. Here the push ran at 3.07 s per parent, because three other builds shared the four cores for the whole hour. So this log doesn't measure the early exit's speedup; the regression shows it's exact, and the per-lift saving is the skipped top chunk on most L = 108 lifts.

> **Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of 2,550 parent cells: 522's 1,450 (sorted parents 0..1,299 and 20,000..20,149) plus the 1,100 here (sorted parents 1,300..2,399). **wt₃(2ⁿ) ≥ 54 for every n > 8 stays OPEN** with 27,915 parents unrun.

## Claim tags

| claim | tag |
|---|---|
| Early exit is exact (survivors identical, min-hist identical below T) | COMPUTER-ASSISTED |
| wt₃ ≥ 54 on 2,550 parent cells | COMPUTER-ASSISTED |
| wt₃(2ⁿ) ≥ 54 for every n > 8 | OPEN |
| L = 120 / 144 lifts priced at 5.5·10¹⁵ / 3.2·10¹⁵ per residue | COMPUTER-ASSISTED |
| The 47 survives L = 108, 60, 90 at threshold 48 (924 residues) | COMPUTER-ASSISTED |
| Off-ray co-weight below D − 47 | OPEN |
| The 47 is structural, so D − 48 may be false on this cell | HEURISTIC |

---

# Build 550: seven-bit weight 3. The a = 0 branch closes across ℕ⁹ at exactly the 18 census values, and stage A of the a ≥ 1 branch is empty: 241 takes its 536,887,296 cells to one state, and the free tooth 7 kills that one

Folder: `sevenbit_241_550/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `sevenbitw3_528/` (`sieve528.c`, `drive528.py`, the census and the STEP 128 / STEP 16 runs), `sixbit480_486/` (the a = 0 method and the four deep-2 primes), `sixbitclose_506/`, `nafpoly487/`, `reposync411/`, `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/sieve550.c` | 528's sieve with four marked changes: 241 as stage 6, STEP:OFFSET stripes, an E mod 241 argument, and an env switch that pins the cell b = 0. |
| `scripts/drive550.py` | 528's big-integer front end, pointed at sieve550 (plants and single runs). |
| `scripts/run550.sh` | Full stage A in 16 stripes, resumable. |
| `scripts/a0branch550.py` | The a = 0 branch: stages A–E through sieve550, and the exact box F. |
| `scripts/plants_a0_550.py` | Lethal control for the two-trit sieve path. |
| `scripts/ghost550.c` | Deep-2 ghost killer for one, two or three free bits, in C. |
| `scripts/runa0_550.sh` | The a = 0 command sequence (the stages were run in pieces; this is the same sequence in one script). |
| `scripts/straggler550.py` | Cheap-prime killer for the one stage-A state that got past 241. |
| `scripts/verify550.py` | 26 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## The equation

  1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  1 ≤ f < g < … < k,  0 ≤ a ≤ b ≤ c.

528 found 57 solutions with every bit ≤ 2²², and 18 of them have a = 0. Here we go after two complete statements: the whole a = 0 branch, and the whole stage A of the a ≥ 1 branch.

## Part 1: 241 is a free extra tooth

528 noticed that every state surviving its stage A samples died to the single prime 241. Here's why it costs nothing to weld in:

- 2 has order 24 mod 241, and 24 divides 480. A stage-A state already knows every bit exponent mod 480, so it knows them mod 24.
- 3 has order 120 mod 241, and 120 divides 135 · 2¹⁶ (the trit modulus at T = 18) and 135 · 2²² (at T = 24). So the state knows every trit exponent mod 120 too.

So the 241 test needs **no lift at all**: one sum of table lookups on each side and a comparison. (PROVED, by arithmetic; verify550 recomputes both orders.)

**Controls, live in verify550:**

- The four planted stage-A identities from 528 (genuine sums with six free bits ≥ 18, odd counts 2 and 5) all **survive 241 with their own state**, and all four die when E is nudged by 2²⁰⁰. (COMPUTER-ASSISTED)
- **STEP 128 regression:** every count through 23041 equals 528's run (4,210,688 cells, 3 states), and 241 takes it to **0 states**. (COMPUTER-ASSISTED)

## Part 2: full stage A, in 16 stripes

Stage A walks every cell (a, b) with a ≤ b < 2¹⁶, both odd. That's 32,768 · 32,769 / 2 = **536,887,296 cells**. I cut it into 16 stripes by (a >> 1) mod 16, so OFFSET 0 is exactly 528's STEP 16 sample.

| stripe (OFFSET) | stage-1 survivors | clock-480 cells | after 97 · 414721 | states after 23041 | after 241 |
|---|---|---|---|---|---|
| 0 | 27,242,278 | 10,886 | 4,421 | 48 | **0** |
| 1 | 27,245,389 | 9,862 | 3,964 | 57 | **0** |
| 2 | 27,238,893 | 7,791 | 3,311 | 52 | **0** |
| 3 | 27,238,404 | 7,905 | 2,906 | 38 | **0** |
| 4 | 27,238,598 | 9,340 | 3,837 | 68 | **0** |
| 5 | 27,234,437 | 8,131 | 3,164 | 24 | **0** |
| 6 | 27,229,823 | 7,647 | 3,127 | 42 | **0** |
| 7 | 27,234,196 | 8,477 | 3,439 | 34 | **0** |
| 8 | 27,231,400 | 10,095 | 4,036 | 49 | **0** |
| 9 | 27,224,218 | 11,040 | 4,304 | 92 | **3** |
| 10 | 27,228,991 | 7,327 | 3,052 | 43 | **0** |
| 11 | 27,223,927 | 8,489 | 3,202 | 21 | **0** |
| 12 | 27,223,131 | 7,652 | 3,159 | 48 | **0** |
| 13 | 27,222,531 | 8,792 | 3,464 | 72 | **0** |
| 14 | 27,225,143 | 8,765 | 3,573 | 39 | **0** |
| 15 | 27,216,059 | 9,315 | 3,543 | 59 | **0** |

**All 16 stripes finished. 241 kills all but one state.** Across the whole stage, 786 states got through 23041, and 241 killed 783 of them. The other three lines, all in stripe 9, are **one state** with its three trits listed in three orders:

  1 + 2^x₁ + … + 2^x₆ = 3^e₁ + 3^e₂ + 3^e₃, with x ≡ (142, 157, 218, 226, 326, 365) mod 480 and e ≡ (971991, 3541363, 6638067) mod 135·2¹⁶.

Stripe 0 reproduces 528's STEP 16 sample exactly (48 states through 23041).

### The straggler, and a second free tooth

241 was free because both of its clocks divide the state's clocks. So I went looking for more primes like that, and for ones that are nearly free. `straggler550.py` scans every prime below 3·10⁷ for primes where each bit has at most 8 lifts and each trit at most 8. It found a whole family, and **the cheapest ones are free outright: 7, 11, 13, 31 and 61**, with 2-clocks 3, 10, 12, 5, 60 (all dividing 480) and 3-clocks 6, 5, 3, 30, 10 (all dividing 135·2¹⁶). The sieve never used them. 528 picked its locks for the 2-adic buckets and the big clocks, and the small free teeth fell through the gaps.

**7 kills the straggler on its own.** Mod 7, 1 + Σ2^x is 5 and Σ3^e is 1. There are no lifts, because the state already fixes every exponent mod 3 and mod 6. (PROVED by arithmetic, and recomputed live in verify550.)

**Lethal control:** 528's first genuine plant (3⁵ + 3⁴¹ + 3⁹⁷ − E = 2¹⁸ + 2¹⁹ + 2²⁵ + 2⁷⁰ + 2⁷² + 2¹⁰⁰) keeps exactly 1 tuple at 7, and it survives all 45 cheap primes the scan tried. With E nudged by 2²⁰⁰ it dies at 7. (COMPUTER-ASSISTED, `raw/E2_straggler.txt`)

> **Seven-bit weight 3, stage A is closed (COMPUTER-ASSISTED):** every solution with a ≥ 1 has f ≤ 17. All 536,887,296 cells are dead: 241 takes them to one state, and 7 takes that one to zero. Stage A was the 2-hour job 528 priced. The later stages, with fewer free bits, are the next build's, and the free teeth 7, 11, 13, 31, 61 should go into the sieve before then.

## Part 3: the a = 0 branch, closed

With a = 0 the right side is odd, so exactly one bit must be 2⁰. Strip it, and what's left is

  2^g + 2^h + 2^i + 2^j + 2^k + 2^l = 3^b + 3^c,  1 ≤ g < … < l,  0 ≤ b ≤ c.

Six bits against two trits. (Repeated trits are allowed, as in 528's census: 731 = 1 + … = 3⁰ + 3⁰ + 3⁶ is one of the 18.)

**Pins (PROVED by hand):**

- **g ∈ {1, 2}.** 3^b + 3^c = 3^b (1 + 3^(c−b)). The 2-part of 1 + 3^m is 2 when m is even and 4 when m is odd, and 3^b is odd. So the lowest bit is 2¹ or 2².
- **mod 3, b ≥ 1:** each 2^x is ±1 mod 3 (+1 for even x, −1 for odd), and the right side is 0 mod 3. Six terms of ±1 summing to 0 mod 3 means 6 − 2·#odd ≡ 0, so **#odd ∈ {0, 3, 6}**.
- **mod 3, b = 0:** the right side is 1 + 3^c ≡ 1, so 6 − 2·#odd ≡ 1, and **#odd ∈ {1, 4}**. The sieve's cells run over every b mod 2²², so b = 0 sits in the cell b ≡ 0. Because its odd-count pin is different, it gets its own pass with that one cell pinned.

**Threshold T = 24.** The 2-adic log runs mod 2²⁴ and the cells are b mod 2²². Every bit below 24 is either fixed in a slice or free above 23:

| stage | free bits (all ≥ 24) | slices (b ≥ 1 / b = 0) | states after 23041 | after 241 | wall (shared box) |
|---|---|---|---|---|---|
| A: h ≥ 24 | 5 | 2 / 2 | 0 / 0 | 0 / 0 | 8 s |
| B: h ≤ 23 < i | 4 | 43 / 43 | 0 / 0 | 0 / 0 | 87 s |
| C: i ≤ 23 < j | 3 | 441 / 441 | 256 / 0 | 256 / 0 | 320 s |
| D: j ≤ 23 < k | 2 | 2,870 / 2,870 | 512 / 0 | 512 / 0 | 2,450 s |
| E: k ≤ 23 < l | 1 | 9,505 / 8,680 | 512 / 0 | 512 / 0 | 7,119 s |
| F: every bit ≤ 23 | none, exact enumeration of 46,683 numbers | — | — | **18 hits** | instant |

**Box F finds exactly the 18 census solutions**, each re-added in big integers on both sides by verify550. Their odd counts obey the pins: {0, 3, 6} when b ≥ 1 and {1, 4} when b = 0. (COMPUTER-ASSISTED)

### The ghosts: shadows of four exact small identities

241 kills nothing in the a = 0 branch: every state that reaches it is a shadow of an exact identity, and those pass every lock by construction. Read a surviving state with each free bit at its residue mod 480, and the six bits add up **exactly** to a two-trit number. There are four such families.

1. **Split-bit shadows of a five-bit identity.** 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁷ + 3¹⁴ = 4,785,156. Split one bit into two equal halves (2¹⁹ = 2¹⁸ + 2¹⁸, or 2²² = 2²¹ + 2²¹) and you get the six-bit multisets {2, 10, 16, 18, 18, 22} and {2, 10, 16, 19, 21, 21}. They satisfy the equation exactly but aren't legal, because the bits must be distinct. The sieve can't tell, though: it works mod 480, where 18 + 480s and 18 + 480t are different numbers.
2. **Lifted shadows of two census solutions.** 531,523 = 1 + 2 + 2⁶ + 2¹⁰ + 2¹¹ + 2¹² + 2¹⁹ = 1 + 3⁴ + 3¹², and 531,469 = 1 + 2² + 2³ + 2¹⁰ + 2¹¹ + 2¹² + 2¹⁹ = 1 + 3³ + 3¹². They're genuine, with every bit ≤ 23, so box F counts them. Stage E asks instead for a top bit l ≥ 24 with l ≡ 19 mod 480, and the sieve sees the census identity sitting in that residue class.

The trit side is what hides all four. In every surviving state, the big trit is the census trit (14 or 12) shifted by 230,031,360 = 2¹⁷ · 1,755. Every lock we own reads trits through a 3-clock whose 2-part is at most 2¹⁶, so the shift is invisible to all of them. 241 can't see it either, because its 3-clock is 120.

The ghosts sit in these slices:
| stage | slice (fixed bits) | free residues mod 480 | states | family |
|---|---|---|---|---|
| C | 2, 10, 16 | 18, 18, 22 | 128 | split 2¹⁹ |
| C | 2, 10, 16 | 19, 21, 21 | 128 | split 2²² |
| D | 2, 10, 16, 18 | 18, 22 | 128 | split 2¹⁹ |
| D | 2, 10, 16, 22 | 18, 18 | 128 | split 2¹⁹ |
| D | 2, 10, 16, 19 | 21, 21 | 128 | split 2²² |
| D | 2, 10, 16, 21 | 19, 21 | 128 | split 2²² |
| E | 2, 10, 16, 18, 22 | 18 | 128 | split 2¹⁹ |
| E | 2, 10, 16, 19, 21 | 21 | 128 | split 2²² |
| E | 1, 6, 10, 11, 12 | 19 | 128 | census 531,523 lifted |
| E | 2, 3, 10, 11, 12 | 19 | 128 | census 531,469 lifted |

The b = 0 pass has **0 states** at every stage.

**The fix, as in 486: primes whose 3-clock carries more 2-power than the ghost agrees to.** The four from 486 are 377,487,361 (3-clock 2²¹·9), 754,974,721 (2²²·45), 155,189,249 (2²²) and 230,686,721 (2²²·5). 486 killed its ghosts in Python with one or two free bits. Here stage C has **three** free bits, and 377,487,361 lifts each free exponent 32,768 ways, so a three-bit state has 32,768³ = 3.5·10¹³ lifts. `ghost550.c` does it as a meet in the middle: a hash of the 32,768 values of the last bit, probed by the 32,768² pairs of the first two. Two more savings, both exact:

- states differing only in the order of their two trits are merged;
- when the first two free residues are equal, only u₁ ≥ u₀ is walked (they're interchangeable).

That brings it to about 18 s per three-bit state on one core. Two- and one-bit states take milliseconds.

**Result (COMPUTER-ASSISTED, `raw/E3_a0_ghosts.txt`):**

- **Stages C + D:** 384 distinct ghost states (768 states, with trit-order duplicates merged). **All dead**: 34 after one prime, 338 after two, 12 after three. Wall time 1,971.5 s on two shared threads.
- **Stage E:** 256 distinct states (512 merged). **All dead after the first prime**, 377,487,361. Wall time 0.2 s.
- **Plants: 8 of 8 alive.** These are the split-bit plants with one, two and three free bits, and the two lifted census identities with their own small exponents.

**Lethal control for the ghost killer:** the exact identities themselves (the census pair 531,469 and 531,523 at their own exponents, in stage E), and, 3⁷ + 3¹⁴ − (2² + 2¹⁰ + 2¹⁶) = 2¹⁸ + 2¹⁸ + 2²², and its one- and two-free-bit forms, are fed in as plants. Through 377,487,361 the three-bit plant keeps 46,706 lifts, the ghost next to it keeps 46,764, a perfectly random-looking count. At 754,974,721 the plant keeps exactly 1 lift, its own, and the ghost keeps 0. The plant then survives all four primes. So the killer can't kill a real solution, and the ghosts die because they aren't one. (COMPUTER-ASSISTED)

**Lethal control for the sieve path:** four planted two-trit identities with 5 and 3 free bits ≥ 24 (so they're legal inputs for stages A and C) survive every stage including 241 with their own state, and die when E is nudged by 2³⁰⁰. (COMPUTER-ASSISTED)

> **THEOREM (PROVED pins + COMPUTER-ASSISTED sieve, ghost killer and box).** With a = 0, the equation 1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c has **exactly the 18 census solutions** across all of ℕ⁹.
>
> Here is why. Stages A and B are empty. Every state of stages C, D and E dies to the deep-2 primes. The b = 0 pass is empty. And box F, where every bit is ≤ 23, holds exactly 18 solutions. The largest is 531,523 = 1 + 3⁴ + 3¹².

That closes the first of the two branches. Seven-bit weight 3 as a whole is still OPEN, because the a ≥ 1 branch has stages B onward left.

## Claim tags

| claim | tag |
|---|---|
| 241 needs no lift (orders 24 and 120 divide the state's clocks) | PROVED |
| 4/4 stage-A plants survive 241; 4/4 nudged die; STEP 128 regression 3 → 0 | COMPUTER-ASSISTED |
| Full stage A, all 16 stripes, 536,887,296 cells: 1 state after 241, 0 after 7 | COMPUTER-ASSISTED |
| 7, 11, 13, 31, 61 are free teeth (both clocks divide the state's clocks) | PROVED |
| Seven-bit stage A (six free bits ≥ 18, a ≥ 1) has no solution | COMPUTER-ASSISTED |
| a = 0 branch: exactly the 18 census solutions across ℕ⁹ | PROVED + COMPUTER-ASSISTED |
| 640 ghost states all dead to the deep-2 primes; 8/8 plants alive | COMPUTER-ASSISTED |
| Seven-bit weight 3, a ≥ 1, stages B onward | OPEN |
| a = 0 pins g ∈ {1, 2}, #odd ∈ {0, 3, 6} (b ≥ 1) or {1, 4} (b = 0) | PROVED |
| Box F: exactly the 18 census values | COMPUTER-ASSISTED |
| Every survivor of 241 in the a = 0 branch is a shadow of one of four exact small identities | COMPUTER-ASSISTED |
| Why the locks can't see those shadows (the trit shift is 2¹⁷ · 1,755; every lock's 3-clock has 2-part ≤ 2¹⁶) | PROVED (the 486 argument, unchanged) |

---

# Build 551: Key 7.1, the atlas to 550, and a clean gate over builds 416–550. The score holds at strict 5/7, workshop 6/7

Folder: `milestone551/`. Contents: `scripts/`, `raw/` and the files below. **The one authorized file outside it:** `harness294/MASTER_BRIEF_278_551.md`.

**Read-only deps used:** `key7arena521/` (imported read-only by the new referee), `atlasv2_540/` (the atlas and its checker, derived by anchored edits), `cleangate542/` (the gate, derived by anchored edits), `lootbox543/` (the brief and the write-up format), Builds 544–550, `reposync411/`, `harness294/`. Python ran as `python3 -I -B`. Nothing in 1–543 was written. Nothing was committed or pushed.

| file | what it is |
|---|---|
| `scripts/key71_arena.py` | Key 7.1: Key 7.0's referee, imported read-only, plus live checks of the calendar theorem and the K = 72 ladder, and the 544–550 records. |
| `ATLAS_1_550.md` | The atlas, version 2.1: 50 carried entries, five new ones, 9 freshness rows, 11 open sentences. |
| `scripts/make_atlas551.py`, `scripts/atlas551_text.py` | Rebuild the atlas from `atlasv2_540/ATLAS_1_540.md` by anchored edits. |
| `scripts/atlas_verify551.py` | 540's checker, derived by anchored edits (marked A551), plus five live checks and three lethals for the new entries. |
| `scripts/make_gate551.py` → `scripts/clean_gate551.py` | 542's gate with Key 7.1 and the atlas checker in the core tier, default MAXBUILD 550. |
| `raw/gate551/` | The gate record: before/after snapshots, the inner log, every suite's output. |
| `scripts/brief551.py`, `scripts/brief551_text.py` | Write `harness294/MASTER_BRIEF_278_551.md`. |
| `scripts/writeups551.py` → `WRITEUPS_544_551.md` | The eight reports, verbatim, in order. |
| `LOOTBOX_551.md` | Two pages, five boxes. |
| `scripts/verify551.py` | 17 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## Key 7.1

`key71_arena.py --verify` runs Key 7.0's whole referee first, imported read-only, and then adds its own layers:

- **The calendar, live.** On B₃,₂, for random cells and phases at j = 2, the paired map Φ_β keeps sibling 0 fixed and moves sibling 1 by 2^(β+2). Both identities hold pair by pair: D^(2) + D^(2)∘Φ = 2D^(1) at β = 3j − 1, and D^(1) + D^(1)∘Φ = 0 at β = 3j − 2.
- **The ladder, live.** m₆₅ … m₇₂ free-run exactly their rung counts, and m₆₄ survives the ring-bug fix.
- **The records.** Every 544–550 verifier is all-PASS. The flags read each build's own raw files: Rung 3a at 0.8927645, the n = 69 refutation, the 546 hot leaf recorded OPEN, 2,550 weight-54 cells, the K = 16 chunk count, the empty seven-bit stage A, and the 640 dead ghosts.
- **The lethals.** Shifting h alone, without the u move, breaks the identities. m₇₂ − 4 fails before 72 steps.

**Result: 216 checks (222 with `--full`), CPU about 1.0 s.** (COMPUTER-ASSISTED)

**The score stays strict 5/7, workshop 6/7.** That's the honest call. 544's theorem is a full-j sentence, but it sits inside Lock 5b. The zero-sum calendar is one of 5b's three costumes, and 5b also needs the shell law to hold uniformly in depth, which nobody has proved. Lock 5a needs slope 2 for every K, and the ladder to 72 is evidence (slope 1.988·K), not proof. (PROVED: the score rule)

## The atlas to 550

`ATLAS_1_550.md` keeps all fifty version-2 entries **word for word**. It adds five entries:

- **II.11** the zero-sum calendar for every j ≥ 2, with the K = 72 ladder (544, PROVED + C-A);
- **III.11** seven-bit weight 3: the a = 0 branch closed at 18 values, and stage A empty (550, PROVED + C-A);
- **III.12** three-bit weight 4, stage A dead at K = 16 (548, C-A);
- **V.11** Rung 3a at 0.8927645 for 100% of primitive h (545, PROVED + C-A);
- **V.12** the certified dip at n = 70, with w_min exact at 65–70 and 72 (547, C-A).

It also adds four freshness rows, rewrites VI.7 (seven-bit weight 3, now down to stages B onward of a ≥ 1), and adds VI.9 (the co-weight 12 hot leaves), VI.10 (weight 54 and the lone 47) and VI.11 (the third dip). Only PROVED and COMPUTER-ASSISTED results get an entry; everything partial went to Chapter VI.

**`atlas_verify551.py`: 129 checks, all PASS.** Every pinned constant is found in both the atlas and its origin report. All 50 version-2 entries are carried word for word, and so are 7 of the 8 old open sentences, with VI.7 rewritten. The live checks re-walk m₇₂ (exactly 72 free steps), test the paired map's phase and coin invariance for j = 2..5, re-add every dip witness in big integers, recompute the 0.8927645 root, and re-enumerate the seven-bit a = 0 box (18 values). The lethals: a wrong last digit of m₇₂ is rejected, a nudged witness fails, and j = 1 leaves the phase set. (COMPUTER-ASSISTED)

## The clean gate to 550

`clean_gate551.py` is 542's gate with two lines changed in what it runs: Key 7.1 (`--verify --full`) and the atlas checker join the core tier. Every verifier from 416 to 550 runs on a scratch copy of the whole project, bind-mounted over the real path inside a private mount namespace. The real tree is hashed before and after.

**Result: 3,509/3,509 live checks across 146 suites, every suite PASS, in 1,650 s.** (COMPUTER-ASSISTED, `raw/gate551/`)

- The core tier: Volume 4's seven suites (230), the Key 3 to Key 7.0 referees, **Key 7.1 222/222** and the **atlas checker 129/129**.
- The extended tier: every per-build verifier from 416 to 550, including the seven new ones (544: 23, 545: 18, 546: 8, 547: 19, 548: 17, 549: 17, 550: 26). 549's live rerun of parents 0..9 is the slow one, at 1,217 s.
- **Real tree untouched:** 9,837 archive files hashed before and after (9,854 copied, with this build's own folder), with 0 changed, 0 new and 0 missing, and 0 new .pyc.
- **Four fault injections caught:** a doctored verifier, a doctored 432 raw file, a doctored 478 certificate under Key 6.0, and a doctored 516 log under Key 7.0. Each one turned its suite red. The comparer also catches a one-byte edit and a timestamp-only touch.

**Run 1 failed, and here's why.** My anchored edit that added the atlas checker's empty flag list also commented out the line that names the flags, so the core tier crashed after 30 s with a NameError. The real tree stayed untouched (0/0/0), and that record is kept in `raw/gate551_run1/`. I fixed the edit in `make_gate551.py`, regenerated, and installed gmpy2, which 441 needs and the restarted container had lost. Run 2 is the record above.

## The brief, the loot box, the write-ups

- `harness294/MASTER_BRIEF_278_551.md` is the 278–543 brief carried verbatim (its title line excepted), plus section 13: one catalog line per build 544–551 with its verifier count, the benchmark upgrades, the Audit 269 placement, the executable state and where everything lives.
- `LOOTBOX_551.md` is two pages: closures, the scoreboard, benchmarks, surprises, and the gate with three targets.
- `WRITEUPS_544_551.md` is the eight reports, verbatim.

## Claim tags

| claim | tag |
|---|---|
| Key 7.1 referee: 222/222 with `--full` | COMPUTER-ASSISTED |
| Key 7.1 score strict 5/7, workshop 6/7 | PROVED (the score rule) |
| Atlas 1–550: every constant cross-checked, 129/129 | COMPUTER-ASSISTED |
| Clean gate 416–550: 3,509/3,509, archive untouched | COMPUTER-ASSISTED |
| The two empty-cell sentences | OPEN |
