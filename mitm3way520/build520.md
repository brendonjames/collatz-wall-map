# Build 520: Lock 5a. The exact B₃,₂ free-run ladder now reaches K = 64. A packed 8-byte table with prefetched lookups makes the join 5.9× faster than 511's: K = 62 drops from 15.3 minutes to 2.6, K = 63 takes 4.6 and K = 64 takes 7.6. The over-delivery pattern is now a small theorem: r₍₂₎ ≤ step(m_K) on every over-delivering rung, with equality on 15 of the 17

Folder: `mitm3way520/` (`scripts/`, `raw/`, this file). The relay is the B₃,₂ y-chart: y ≡ 3 mod 8 ↦ (9y + 5)/8, y ≡ 7 mod 8 ↦ (9y + 9)/8, and a step is free when y ≡ 3 mod 4. m_K is the least positive y with K consecutive free steps. It's the bottom corner of the projected cube

> F_K = {(−5 + Σ_(t=0..K−2) ε_t·D_t) mod 2^(3K−1)},  D_t = −4·8^t·9^(−(t+1)).

**Read-only deps used:** `cubemitm508/` (its engine, compiled unchanged into `/tmp` for the timing comparison; its ladder K = 20..60), `hullseries511/` (K = 61, 62 and its 886 s timing), `hypercarry510/` (the small ladder K = 2..29), `aperiodic479/` (the cube law; context only), `reposync411/`, `harness294/`. Nothing outside `mitm3way520/` was written. C went into `/tmp`, and Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/mitm520.c` | The packed bucketed join (below). |
| `scripts/ladder520.py` | The driver. It feeds the generators to the engine and re-checks every returned corner in Python big integers. Each corner must be the cube corner of its switch mask, and the integer must really free-run K steps with that letter word. |
| `scripts/e2_520.py` | E2: merges every archived ladder, recomputes K = 1..22 from scratch, and checks the over-delivery structure and the next-rung ranks. |
| `scripts/verify520.py` | Writes `raw/verify.txt`. |
| `raw/E1_regression.txt` | K = 56, 60, 61, 62 against 508 and 511. |
| `raw/E1_push.txt` | K = 63, 64, and the K = 65 attempt (see the bottom). |
| `raw/E2.txt`, `raw/E2.json` | The over-delivery table, the next-rung ranks and the fit. |

---

## 1. The engine: why 8 bytes beat the 12 we planned (engineering, MEASURED)

The queue pitched 12-byte entries (u64 key + u32 mask) so that 2^29 entries would fit. Pushing the same idea one notch further gets every entry down to **8 bytes**, and the table can go to **2^30**. Here are the three moves.

1. **A coarser key is still exact.** The join only needs a *monotone* key. q(x) = top 58 bits of the n-bit residue is monotone, so scanning the q-window of every low sum can't miss its partner. A coarser key just lets in a few more near-misses, and the full 192-bit re-check already throws those away. In practice there were 52 candidates for 36 hits at K = 63, so the extra cost is nothing.
2. **The bucket stores half the key for free.** The top 28 bits of q pick one of 2^28 buckets, so they don't need storing. What's left is 30 bits of q plus the 30-bit high-switch mask, which is **60 bits in one u64**. The cost is 2^30 × 8 B = 8 GiB plus 1 GiB of bucket offsets.
3. **No sort scratch.** The first pass over the high cube (in Gray order) only counts bucket sizes. The second pass scatters each entry straight into its slot. Then each tiny bucket (≤ 21 entries) gets an insertion sort. Peak memory is the table itself. The radix sort in 508/511 needed a second copy of everything.

On the streaming side, I keep T = −a mod 2^n directly, so each Gray step is one 3-limb add or subtract. Each lookup is prefetched 32 sums ahead: the bucket offset at 32 ahead, and the bucket's entries at 16 ahead. On a cache-resident table (K = 40, Hh = 12, one thread) the stream runs **3.5× faster** than 508's: 3.6 s against 12.7 s for 2^27 low sums. The two engines return exactly the same hit sets.

Here's the result. 511 had to use Hh = 28 at K = 62 and stream 2^33 low sums. Here Hh = 30, so it's 2^31, and each one is cheaper.

| K | Hh | streamed 2^L | build | join | total | 508/511 total |
|---|---|---|---|---|---|---|
| 56 | 27 | 2^28 | 6 s | 12 s | 18 s | 34 s (join only) |
| 60 | 29 | 2^30 | 24 s | 51 s | 75 s | 492 s |
| 61 | 30 | 2^30 | 55 s | 56 s | 111 s | 466 s |
| 62 | 30 | 2^31 | 52 s | 104 s | 156 s | **915 s** |
| **63** | 30 | 2^32 | 53 s | 220 s | **274 s** | (out of reach) |
| **64** | 30 | 2^33 | 52 s | 405 s | **457 s** | (out of reach) |

**Regression is exact.** m_K matches 508 and 511 at K = 56, 60, 61 and 62, and so do r₍₂₎ and r₍₃₎ wherever both runs used the same window.

## 2. The ladder to K = 64 (COMPUTER-ASSISTED, exact)

> **m₆₃ = 40,692,728,330,184,593,396,325,618,975,263,162,363 ≈ 2^124.94** (log₂ m/K = 1.983). It free-runs exactly 63 steps.
>
> **m₆₄ = 587,507,621,545,368,527,364,556,461,891,517,415,415 ≈ 2^128.79** (log₂ m/K = 2.012). It free-runs exactly 64 steps.

So **every positive y < m₆₅ coasts at most 64 free steps**, and m₆₅ > 5.87·10³⁸. The certified ceiling has crossed 2^128.

- **m₆₃ was already sitting in 511's output.** It's r₍₂₎ of K = 62, the second-lowest corner of F₆₂. That's no accident: anything that free-runs 63 steps also free-runs 62, so m₆₃ has to be a corner of F₆₂. The new run found it independently, and the two runs agree.
- **The fit over K = 20..64 is log₂ m_K ≈ 1.994·K + 0.08.** That's slope 2 again, now over 45 consecutive rungs.
- Both records' switch words are in the raw file. The verifier rebuilds each one as a cube corner from its word, then walks it forward 63 or 64 steps in exact integers.

## 3. E2: the over-delivery structure (PROVED mechanism + COMPUTER-ASSISTED table)

I merged every ladder on disk with the new rows, giving all K = 1..64. The rows for K = 1..22 were also recomputed from scratch by listing every one of the 2^(K−1) corners, and they agree. Then I looked at every rung where the record **over-delivers**, meaning m_K free-runs more than K steps, so m_K = m_(K+1).

**The lemma (PROVED, one line).** One free step lowers the free-run length by exactly one: freerun(step(y)) = freerun(y) − 1 whenever y is free. So if m_K free-runs at least K + 1 steps, then step(m_K) free-runs at least K. That makes step(m_K) a member of the same set m_K is the minimum of. Since it's larger than m_K, it gives a ceiling on the second-smallest member:

> **r₍₂₎(K) ≤ step(m_K) ≤ (9/8)·m_K + 9/8 on every over-delivering rung.**

**The table (COMPUTER-ASSISTED).** There are 17 over-delivering rungs in K = 1..64: K = 2, 4, 12, 13, 14, 16, 17, 18, 22, 27, 34, 36, 45, 48, 52, 54, 59.
- On **15 of 17**, r₍₂₎ is *exactly* step(m_K). The second corner is just the record seen one step later.
- On the 2 exceptions, **K = 12 and K = 36**, step(m_K) is r₍₃₎. In each case exactly one unrelated corner slipped into the gap (m_K, 9m_K/8].
- So 508's reading ("8/9 cases") holds up on the full table. The equality is the typical case, and the inequality is the theorem.

**A side observation (MEASURED, not explained).** Every rung of F_(K+1) is also a corner of F_K, so I asked where m_(K+1) ranks among F_K's corners. It's the same record 17 times, r₍₂₎ 10 times, r₍₃₎ 11 times and deeper 25 times (K = 1..63). If "does the record survive one more step" were a fair coin, rank 1 would show up about half the time, but it shows up 27% of the time. My hunch is mechanical. m_K is tiny next to the 2^(3K−1) modulus, so its two bits that decide step K + 1 aren't random: they're forced by the corner with zeros above it. That's HEURISTIC until someone computes the bias exactly.

## 4. Lethal controls

- **B32P**, the ghost relay (+5, −7): 7 free-runs 500 steps, so the ghost cube's bottom corner is 7 at every K, and its ladder is flat. The engine finds this, as 508 showed, and it's checked live here.
- m₆₃ − 4 fails before 63 steps, while m₆₃ + 2^188 (same corner mod 2^188) still free-runs ≥ 63. The record is a point, and the cube condition is exactly mod 2^(3K−1).
- Shift the generator exponent by one (9^(−t) instead of 9^(−(t+1))) and the K = 63 record word lands on a residue that doesn't free-run 63 steps. So the corner identity isn't a coding coincidence.

## 5. Claims

| claim | tag |
|---|---|
| Coarse monotone keys + bucket-implied prefix keep the join exhaustive; every candidate is re-checked exactly | PROVED (by construction) |
| Packed engine = 508/511 on K = 56, 60, 61, 62; identical hit sets on K = 40 | COMPUTER-ASSISTED |
| Join speed-up 5.9× at K = 62 (915 s → 156 s); 3.5× per low sum on a cache-resident table | MEASURED |
| m₆₃ ≈ 2^124.94 and m₆₄ ≈ 2^128.79; every y < m₆₅ coasts ≤ 64 | COMPUTER-ASSISTED |
| m₆₃ = r₍₂₎(62) | COMPUTER-ASSISTED |
| Fit log₂ m_K ≈ 1.994 K + 0.08 over K = 20..64 | MEASURED |
| r₍₂₎(K) ≤ step(m_K) on every over-delivering rung | PROVED |
| equality on 15 of 17 rungs, K ≤ 64; the exceptions K = 12, 36 have step(m_K) = r₍₃₎ | COMPUTER-ASSISTED |
| next rung = same record on only 27% of rungs (fair coin would give 50%) | MEASURED; mechanism HEURISTIC |
| slope 2 for every K | OPEN |

## 6. K = 65: the re-checker caught an engine limit (a good failure)

I gave K = 65 a separate attempt after K = 64 finished. It ran its full ~20 minutes, and then the Python driver **refused the output**: the returned corners weren't cube corners of their own switch masks. The cause is simple. At K = 65 the cube lives mod 2^(3K−1) = 2^194, and the engine (like 508's) does its arithmetic in three 64-bit limbs, which is 192 bits. So **K = 64 is the last rung either engine can represent**, and the 191-bit cube there fits with one bit to spare. No K = 65 claim is made. The traceback is in `raw/E1_K65_attempt_traceback.txt`, and there's a note at the bottom of `raw/E1_push.txt`.

That's the double-check doing its job. Nothing reaches the ladder table unless the big-integer re-check signs off on it.

**Next steps, in order:**
1. **A 4-limb build.** Switching `N3` to four limbs costs about 25% per add. At the measured rate, K = 65 would be roughly 15–17 minutes and K = 66 about 30.
2. **The three-list split.** Cut the streamed half into two stored lists and merge them in key order, so the stream becomes a merge. That's the version of "three-way" that buys several rungs at once, rather than one per doubling.
