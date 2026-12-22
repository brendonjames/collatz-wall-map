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
