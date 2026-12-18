# Build 447: Key 4.3 (Lock 5a). The exact free-run ladder now goes to K = 44, and log₂ m_K/K is still parked at 2.0. Two new proved floors: no positive integer can free-run forever on any eventually periodic letter word, and any free run with a bounded number of letter switches costs an exponentially large start. So an eternal free run, if one existed, would need infinitely many switches with no repeating pattern

Folder: `freecarry447/` (`scripts/`, `raw/`, this file). The machine is 417's B₃,₂ relay in the y-chart: letter L is y ≡ 3 mod 8 ↦ (9y + 5)/8, letter L′ is y ≡ 7 mod 8 ↦ (9y + 9)/8, and a step is *free* when y ≡ 3 mod 4. m_K is the least positive y with K consecutive free steps.

**Read-only deps used:** `digitsupply417/` (its ladder K ≤ 34 and engine design), `postseam418/` (the "no positive integer free-runs forever" reduction), `reposync411/`, `harness294/`. Nothing outside `freecarry447/` was written.

| file | what it does |
|---|---|
| `scripts/freecarry447.c` | `ladder`: exact branch-and-bound for m_K, OpenMP on 4 threads. `switch`: exact minimum y over all K-letter words with exactly s switches, K ≤ 24. |
| `scripts/p0e2_447.py` | P0 checks (periodic words, switch floors) and E2 anatomy of the records. Writes `raw/P0.txt`, `raw/E2.txt`, `raw/p0e2.json`. |
| `scripts/verify447.py` | `raw/verify.txt`. |

---

## The short version

1. **Ladder to K = 44 (COMPUTER-ASSISTED, exact).** I didn't need 256-bit integers in the end. Every candidate that can still beat the incumbent is a real integer below 2^127, so its free steps run exactly in 128 bits, and the class modulus 2^(3k−1) never has to be stored once it passes the incumbent. Once 2^(3k−1) is bigger than the gap to the incumbent, the only descendant that can still win is the class representative itself, so I just test it ("leaf shortcut"). The engine reproduces 417's K = 1..34 exactly and does K = 34 in 1.9 s instead of about a minute.

   | K | 35 | 36 | 38 | 40 | 42 | 43 | **44** |
   |---|---|---|---|---|---|---|---|
   | m_K | 3.45·10²⁰ | 1.38·10²² | 5.48·10²² | 2.42·10²⁴ | 2.18·10²⁵ | 1.50·10²⁶ | **3.77·10²⁶** |
   | log₂ m_K / K | 1.96 | 2.04 | 1.99 | 2.03 | 2.00 | 2.02 | **2.006** |

   - m₄₄ = 377,116,958,760,730,747,068,258,043.
   - K = 44 took 140 s and 1.09·10⁹ nodes. K = 45 started at about 6.5 minutes and was stopped by my wall-clock cap, so **the certified ladder ends at K = 44**.
   - Fit over K = 10..44: **log₂ m_K ≈ 2.076·K − 2.75**. The slope is still right at 2.
   - **Certified consequence:** every positive y < m₄₅ coasts at most ⌊log₂(y)/1.5⌋ free steps. That now covers every y up to 3.77·10²⁶, against 3.4·10²⁰ before.

2. **Periodic words can't carry a positive integer forever (PROVED).** Fix a letter word w of length p and compose its p steps. You get an affine map y ↦ (9^p·y + C_w)/8^p with C_w > 0. Its fixed point y\*_w = −C_w/(9^p − 8^p) is **negative**, and in fact it lies in [−9, −5]. (The backward maps (8y − 5)/9 and (8y − 9)/9 both send [−9, −5] into itself, so the backward composite's fixed point lives there.) Each step pins 3 more 2-adic bits, so the set of y that follow w forever is a single 2-adic point. 9^p − 8^p is odd, so y\*_w is a 2-adic integer, and it follows w forever. Therefore the only number following wᵗ forever is y\*_w < 0. No positive integer does, and neither does anything whose word is *eventually* periodic. Checked exactly for all 8,190 words with p ≤ 12, over 1–3 periods each (32,760/32,760).

3. **Bounded switches force an exponential start (PROVED floor + exact minima).**
   - A run of ℓ steps on one letter needs 8^ℓ | (y_i + 5) or 8^ℓ | (y_i + 9), so y_i + 9 ≥ 8^ℓ.
   - Along any free run, y_i + 9 ≤ (9/8)^i·(y₀ + 9).
   - With at most s switches some run has ℓ ≥ ⌈K/(s+1)⌉, which gives

   > **y₀ + 9 ≥ (8/9)^(K−ℓ)·8^ℓ, with ℓ = ⌈K/(s + 1)⌉.**

   So for every fixed s, log₂ y₀ ≥ K·(3/(s+1) − (s/(s+1))·0.170) − O(1). That's exponential in K for every s ≤ 17. For s = 0 it's exact: the minimum is **8^K − 9**.
   - The exact minima (all 2^K words, K ≤ 24) beat the floor by a lot. With at most 1, 2, 3, 4 or 6 switches the true minimum grows 2.9, 2.5, 2.6, 2.7 and 2.4 bits per step, against the unrestricted 2.0. The floor is never violated (300/300 points).
   - **Corollary:** an eternal positive free run must switch letters infinitely often, and never settle into a period. Every "easy" eternal pattern is now dead.

4. **Handoff anatomy (MEASURED).** The record minimisers switch letters about **0.48 times per step**. Their run lengths are almost exactly geometric with ratio ½ (209, 114, 40, 23, 10, 7, 4, 2, 1, 1 for lengths 1–10, K ≥ 20), so the mean run is 1.96. That's what fair 2-adic digits give you: after a switch, the new letter's budget v₂(y′ + e) is "8 | g, then 64 | g, then …" with a fresh fair coin each time, so a run of ℓ costs 3ℓ pinned bits. That's the arithmetic behind "no more than 2 free steps per bit". Each step pins 3 bits, the value only grows 0.17 bits, and each switch refunds about one bit of freedom through the fresh cofactor 9^a·u + 1. 3 − 1 ≈ 2 bits per step is exactly the slope.

---

## E1 details (`raw/E1_ladder_K1_34.txt`, `raw/E1_ladder_K35plus.txt`)

Node counts grow about ×1.5 per K (2.6·10⁷ at K = 35, 1.09·10⁹ at K = 44). Pushing to K = 46 would take about 6 more minutes of 4-core time per K. The cap is recorded in the raw file.

Some records repeat: m₃₄ = m₃₅ and m₃₆ = m₃₇. A record often over-delivers by a step, as m₃₆ does with 37 free steps.

## E2 details (`raw/E2.txt`)

| K | switches | runs |
|---|---|---|
| 24 | 12 | 2 3 1 2 1 2 **5** 1 1 2 2 1 1 |
| 38 | 14 | **9** 1 1 1 1 2 3 2 1 1 **8** 1 1 1 5 |
| 44 | 21 | 2 1 2 6 1 2 1 1 1 1 1 4 1 1 2 1 1 2 3 1 1 **8** |

Long runs do happen (a 9-run inside m₃₈), but a long run costs 3 bits per step up front, and the records only afford one or two of them.

## Verifier (`raw/verify.txt`)

It checks: the 417 agreement for K ≤ 34; that the ladder reaches K = 44; every record re-run in big integers; monotonicity; a brute-force minimum over y < 2^21; the slopes at K = 40 and 44; P0a (8,190 words); P0b (300 points); the zero-switch minimum 8^K − 9; and the lethal control. **B32P's L′ letter is (9y − 7)/8, whose fixed point is +7, so its 7 free-runs forever.** That's exactly where the sign condition in the periodic-word proof fails. Plus the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| m_K exact for K ≤ 44; every y < m₄₅ ≈ 3.8·10²⁶ (cap: K = 45 not finished) coasts ≤ log₂(y)/1.5 free steps | COMPUTER-ASSISTED |
| log₂ m_K ≈ 2.08K − 2.75 (K = 10..44) | MEASURED |
| No positive integer free-runs forever on an eventually periodic word | **PROVED** |
| Free run with ≤ s switches: y₀ + 9 ≥ (8/9)^(K−ℓ)·8^ℓ, ℓ = ⌈K/(s+1)⌉; s = 0 exact 8^K − 9 | **PROVED** + exact minima K ≤ 24 |
| An eternal positive free run needs infinitely many, aperiodic switches | **PROVED** (corollary) |
| Run lengths of records are geometric(½); each switch refunds about one bit | MEASURED |
| m_K → ∞ (no eternal positive free run at all) | OPEN |

## What I'd weld next

1. **Turn the geometric(½) runs into a counting bound.** A run of length ℓ after a switch needs v₂(9^a·u + 1) ≥ 3ℓ − O(1). If the cofactor's low bits are a "fresh" function of the earlier bits, the number of K-step words below 2^(cK) can be counted directly. That would turn the 2.0 slope into a theorem.
2. **Lock 5a for Build 450:** the new pieces are the periodic-word theorem and the bounded-switch floor. What remains is exactly the aperiodic infinitely-switching case.
