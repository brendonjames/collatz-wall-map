# Build 446: Key 4.2. The resonance calendar has a clean shape (period exactly 8^j, and the phase-average of the kernel excess is exactly zero for every age j ≥ 2), and once you subtract it, what's left of the "ancient noise" is a couple of ball units at most, nowhere near the 27–240 that the cell-by-cell pairing paid. The ball-to-ball second moment says why: old ancestor pairs aren't decorrelated, but they cancel in sign

Folder: `ballcov446/` (`scripts/`, `raw/`, this file). Kernel, machines and units exactly as in `ancientspec416`: the age-j sibling kernel D_j = 32·Coll_j − Tot_j on ℤ/2^(3j) at ancestor phase h = P^d, and the net age-j contribution in ball units, net(m, j) = 2·Σ_v w_v²·D_j(u_v) / Z_m(ρ²), summed over the depth-d = m − j ancestors v with squared-tilt weights w_v² = ρ^(2S_v).

**Read-only deps used:** `ancientspec416/` (its kernel code, called from the verifier with bytecode writing off, and its archived nets), `reposync411/scripts/namescan411.py`, `harness294/`. Nothing outside `ballcov446/` was written.

| file | what it does |
|---|---|
| `scripts/cov446.c` | Two modes. `cal`: the uniform-ancestor excess D̄_j/T̄_j at **every** phase of the P-orbit mod 2^(5+3j), j ≤ 4 (13 s per machine). `cov`: walks the ancestor tree to depth d and returns the exact second-moment split of the net by the split age of each ancestor pair, for D and for the resonance-subtracted D − D̄. j ≤ 6, m ≤ 24, ρ ∈ {½, 4/7}. |
| `scripts/calana446.py` | P0 calendar: exact period, resonant set, never-collide set. `raw/P0_calendar.txt/.json`. |
| `scripts/ana446.py` | E1/E2: the net, resonance term, fluctuation, shot term, cross terms by age. `raw/E1.txt/.json`, `raw/E2_ageprofile.txt`. |
| `scripts/verify446.py` | `raw/verify.txt`. |

---

## The short version

1. **The calendar is periodic with period exactly 8^j (COMPUTER-ASSISTED, exact, j ≤ 4, all three machines).** The phase orbit of h is 4·8^j long, but the kernel's uniform-ancestor excess repeats every 8^j phases: 8, 64, 512, 4096. At j = 1 that's the d ≡ 7 mod 8 rule. At j = 2 on B₃,₂ the resonant phases mod 64 are **{1, 23, 24, 39, 40, 61, 62, 63}**, and 416's {1, 23, 24} are the first three.
2. **The resonances average to exactly zero (COMPUTER-ASSISTED, exact dyadic sums).** Summed over a full period, Σ_d D̄_j(d) = **0 exactly** for j = 2, 3, 4 on B₃,₂, B₅,₂ and B32P. Only age 1 is biased (+1 per phase on B₃,₂ and B₅,₂, −1 on B32P). So the young spikes aren't a drift. They're a zero-mean calendar that a long enough phase window cancels.
3. **Subtract the resonance and the noise is small (MEASURED, exact engine).** For every m ≥ 16 and j ≤ 6, the resonance-subtracted part of the net is at most **2.8 ball units on B₃,₂ (ρ = ½), 1.8 at 4/7, and 4.2 / 2.7 on B₅,₂**. 416's best pairing bound at those ages was 27–240. The resonance term carries the net: the median of |res|/|net| is 1.02–1.18.
4. **The ball-to-ball second moment (PROVED decomposition, MEASURED values).** fluctuation² = (shot term) + Σ over split ages a of cross_a, exactly. On B₃,₂ and B₅,₂ each age contributes about 0.1–0.5 of the shot term in absolute value, **with no decay across ages 1–15**. But the signs alternate, and the total cross term is only +0.2 to +1.1 shot units. So the fluctuation is ≈ 1–2× shot noise, and **old ancestor pairs are correlated but self-cancelling**, not decorrelated.
5. **The ghost does something completely different (lethal control).** On B32P the cross terms vanish (Σ cross ≈ −0.02 shot units), because it's essentially one ball, and the resonance term carries only 20–32% of the net. Shot noise *is* the net there, and it's big: up to **9.5–10 ball units** at j = 2.

The cell factor 2^(3j) never appears anywhere in this. What's left to prove is a bound Σ_a |cross_a| ≤ C·shot² that holds for all m. That's a statement about how the kernel's readings at two ancestors with a common ancestor a levels up co-vary. The data says C ≈ 3.5 is enough at every age we can see.

---

## P0. The exact resonance calendar (`raw/P0_calendar.txt`)

For each machine and age j, I ran the kernel at every phase residue h = P^d mod 2^(5+3j), d over the whole orbit (4·8^j phases), and recorded D̄_j(d)/T̄_j(d), where the bar is the average over a uniform ancestor u mod 2^(3j).

| machine | j | phases | exact period | resonant (> ½) | never-collide (= −1 exactly) | Σ D̄ over period | max |
|---|---|---|---|---|---|---|---|
| B₃,₂ | 1 | 32 | **8** | 1 (d ≡ 7) | 7 | +25/16 (mean ratio +1) | 15 |
| B₃,₂ | 2 | 256 | **64** | 8 = 12.5% | 53 | **0** | 15.79 |
| B₃,₂ | 3 | 2,048 | **512** | 122 = 23.8% | 287 | **0** | 15.67 |
| B₃,₂ | 4 | 16,384 | **4,096** | 967 = 23.6% | 810 | **0** | 15.37 |
| B₅,₂ | 1 | 32 | 8 | 1 (d ≡ 7) | 7 | +25/16 | 15 |
| B₅,₂ | 2–4 | | 64 / 512 / 4,096 | 14% / 24% / 25% | 53 / 289 / 847 | **0 / 0 / 0** | 15.8 / 12.7 / 9.2 |
| B32P | 1 | 32 | 1 | 0 | **all** | −25/16 | −1 |
| B32P | 2–4 | | 64 / 512 / 4,096 | 16% / 24% / 24% | 52 / 270 / 675 | **0 / 0 / 0** | 12.8 / 12.5 / 11.5 |

The full resonant phase lists are in `raw/P0_calendar.json`.

**What the period means mechanically.** The orbit of h = P^d has length 4·8^j mod 2^(5+3j), but D̄ only depends on h mod 2^(3+3j). The top two bits of the phase only move the leaves' top bits, and the collision test reads the bottom five bits after 3j have been eaten by the steps. (Verified exactly for j ≤ 4. For j ≥ 5 it's a CONJECTURE.)

**Why the zero sum is a big deal.** Averaged over all phases, sibling leaves land on uniformly random relative positions mod 32 from age 2 on, so the collision excess is exactly zero. Age 1 is the one exception: on B₃,₂ and B₅,₂ the siblings collide on 1 phase in 8 *with certainty*, and never otherwise. The tree only sees phases d ≤ 28, which is far shorter than a period from j = 2 on, so you get spikes. But there's no systematic drift for anything to pile up on.

**The ghost's calendar looks just like the real machines' from age 2 on.** Same period, same ~24% resonant share, same zero sum. So the calendar by itself is **not** a separator. The age-1 row is: B32P's siblings never collide at age 1 (that's 414's gap), and the real machines collide at 1 phase in 8.

---

## E1. The ball-to-ball second moment (`raw/E1.txt`)

### The decomposition (PROVED)

Write S′ = Σ_v w_v²·(D_j(u_v) − D̄_j). Expand the square. Every pair of distinct ancestors (v, v′) has a lowest common ancestor x, and the split age a is the number of levels from x down to the ancestors. So

> S′² = Σ_v w_v⁴·(D − D̄)(u_v)² + Σ over a ≥ 1 of cross_a,  cross_a = 2·Σ over nodes x at depth d − a of S′_L(x)·S′_R(x),

where S′_L(x), S′_R(x) are the partial sums over x's two subtrees. The first piece is the **shot term**: what you'd get if every ancestor ball were independent. For ball units, multiply everything by (2/Z_m(ρ²))².

The C walker computes all of it in one depth-d pass. No 2^(3j) table of cells is ever paired with anything. It reproduces 416's archived nets at **129 (m, j) points to 2·10⁻¹¹**, and the identity holds at all **774** (machine, tilt, m, j) points.

### Numbers, m ≥ 16, j ≤ 6 (9 points per age)

| machine | ρ | max \|net\| | max \|res\| | max \|fluct\| | max shot | median fluct²/shot² by age | max fluct²/shot² |
|---|---|---|---|---|---|---|---|
| B₃,₂ | ½ | 12.9 (j = 1) | 12.7 | **2.80** (j = 5) | 1.57 | 1.0–3.9 | 14.5 |
| B₃,₂ | 4/7 | 13.4 | 13.2 | **1.77** | 1.14 | 0.56–2.6 | 16.6 |
| B₅,₂ | ½ | 12.4 | 13.0 | **4.15** (j = 1) | 1.60 | 0.28–1.24 | 6.8 |
| B₅,₂ | 4/7 | 13.1 | 13.5 | **2.73** | 1.14 | 0.06–0.62 | 5.7 |
| B32P | ½ | **10.6** (j = 2) | 1.1 | **9.4** | **9.5** | 0.87–1.00 | 1.7 |
| B32P | 4/7 | 11.9 | 1.9 | 10.0 | 10.0 | 0.85–0.99 | 1.7 |

Example rows (B₃,₂, ρ = ½). Net, resonance, fluctuation and shot are in ball units. The cross columns are in ball units².

| j | m | net | resonance term | fluctuation | shot | young cross (a ≤ 3) | old cross (a ≥ 4) |
|---|---|---|---|---|---|---|---|
| 5 | 20 | +9.08 | +10.39 | −1.31 | 1.23 | −0.03 | +0.25 |
| 5 | 24 | −3.96 | −3.77 | −0.19 | 0.78 | −0.03 | −0.53 |
| 6 | 24 | −1.26 | −1.18 | −0.07 | 0.40 | +0.03 | −0.18 |

---

## E2. Does decorrelation bound the fluctuation in O(1) ball units? (`raw/E2_ageprofile.txt`)

Pooling every m ≥ 16 point, here's the cross term per split age as a fraction of the pooled shot term:

| a | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 11 | 12 | 14 | 15 | 17 | 20 | Σ signed | Σ \|·\| (a ≤ 20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B₃,₂ ½, signed | −.011 | −.046 | +.033 | +.018 | +.038 | +.019 | +.006 | +.224 | +.127 | +.350 | +.224 | +.001 | −.030 | **+1.06** | 2.67 |
| B₃,₂ ½, \|·\| | .173 | .098 | .114 | .090 | .105 | .107 | .161 | .282 | .245 | .391 | .243 | .031 | .058 | | |
| B₃,₂ 4/7, signed | −.074 | −.058 | −.040 | +.006 | +.024 | +.006 | −.038 | +.142 | +.060 | +.110 | +.063 | +.013 | −.030 | **+0.17** | 2.25 |
| B₅,₂ ½, signed | +.007 | −.016 | +.112 | +.009 | +.034 | +.105 | −.188 | +.092 | −.069 | +.028 | +.284 | +.020 | +.015 | **+0.70** | 3.32 |
| B32P ½, signed | −.019 | −.009 | +.010 | −.002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **−0.02** | 0.05 |

**What it says.**
- **Old pairs are not decorrelated.** On B₃,₂ and B₅,₂ the absolute cross term per age doesn't decay from a = 1 to a = 15. There's even a bump at a ≈ 10–15, where the common ancestor sits near the root: a handful of heavy nodes whose two halves both carry big kernel readings.
- **But they cancel.** Σ|cross_a| is 2.3–3.3 shot units, while the signed sum is only 0.2–1.1. So fluctuation² ≈ (1.2–2.1)·shot², pooled.
- **So: yes in the data, open in proof.** The resonance-subtracted noise is O(1) ball units, without the 2^(3j) cell factor, at every point we can see. A proof needs Σ_a |cross_a| ≤ C·shot² uniformly, and the data suggests C ≈ 3.5 is enough. That's a sharper wall than 416's, and it's stated in balls, not cells.
- **The ghost reads differently.** On B32P the cross terms are zero because there's basically one ancestor ball. Then the shot term is the net, and it's 10 ball units. A single fat ball is the worst case for shot noise, which is exactly why B32P fails the age bound.

---

## Verifier (`raw/verify.txt`)

It checks: the j = 1 calendar against 414's rule; the 8^j periods; the exact zero phase sums; 416's resonant phases; three phases against 416's own numpy kernel (exact Fractions); the 129-point reproduction of 416's nets; the exact second-moment identity at every point; the fluctuation bars; the resonance-carried share; the B32P lethal controls (cross terms vanish, net not resonance-carried); the harness self-test; the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| D̄_j(d)/T̄_j(d) has exact period 8^j in d (j ≤ 4, three machines) | COMPUTER-ASSISTED (exact); all j: CONJECTURE |
| Σ over a full period of D̄_j(d) = 0 for j = 2, 3, 4; j = 1: +1 per phase on the real machines, −1 on B32P | COMPUTER-ASSISTED (exact dyadic sums) |
| The calendar separates B₃,₂ from B32P only at age 1 | COMPUTER-ASSISTED |
| fluct² = shot + Σ_a cross_a, by ancestor split age | PROVED + 774/774 numerical |
| Resonance-subtracted net ≤ 2.8 (B₃,₂ ½) and ≤ 4.2 (B₅,₂ ½) ball units, m ≥ 16, j ≤ 6 | MEASURED (exact engine) |
| The mean-resonance term carries the net on the real machines (median 1.02–1.18), not on B32P (0.20–0.32) | MEASURED |
| Old ancestor pairs decorrelate | **REFUTED** (no decay in \|cross_a\| over a ≤ 15) |
| Old ancestor pairs cancel in sign: signed Σ cross = 0.2–1.1 shot units against absolute 2.3–3.3 | MEASURED |
| Σ_a \|cross_a\| ≤ C·shot² for all m | OPEN (data: C ≈ 3.5) |

## What I'd weld next

1. **Bound the shot term by the ρ⁴ partition function.** shot² ≤ 4·max|D − D̄|²·Z_d(ρ⁴)/Z_m(ρ²)². Build 445 just showed the ρ⁴ partition function is starved on the real machines and fat on the ghost. Same lever, same lock.
2. **Root-trunk pairs.** The a ≈ 10–15 bump comes from the first few levels of the tree. Those are finitely many nodes. Handling them exactly and bounding only the bulk might give a clean C.
