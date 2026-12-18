# Build 439 — widthphase439: the closed-tube drip is a resonance, not a phase

Harvests Build 392. Read-only deps: `closeddrip392/`, `reposync411/`, `harness294/`.

## What came out of the shop

1. **The 2.2302 is one gap-2 pattern sum (PROVED).** The 392 drip formula collapses under the no-11 rule:

   **c_closed / c_open = 62/27 − (2/9)·Σ_{g_s = g_{s+2} = 1} (2/3)^(s+2).**

   The sum runs over places where the greedy digits of 1 have the pattern 1?1. There are only 9 such places below 600 (s = 1, 15, 52, 224, 233, 341, 513, 538, 551), so the first term already gives 542/243 = 2.23045. All the 1-point and 2-point sums are pinned: Σ g_s (2/3)^s = 1 is just the greedy expansion of 1 talking. The whole number lives in one 3-point pattern.

2. **The width sweep has no critical width. It has resonances (PROVED for 1/3 < w < 1/2, MEASURED beyond).** On base 3/2, closing the tube changes the class count **only** when an edge of the live window lands *exactly* on a death threshold:
   - **Generic widths:** S_closed(n) = S_open(n) for every n. That holds at 2/5, 4/9, 12/25, 0.52, 0.56, 7/12 and 3/5, so c_closed/c_open = 1.
   - **Resonant widths:** the ratio is finite and bigger than 1.
     - w = 35/81 gives 1.38028, and w = 13/27 gives 1.46557. These were predicted from the 1/3-hitting rule *before* they were run.
     - w = 1/2 gives 2.23023, through the bottom edge landing on 1/2.
     - w = 5/9 gives 1.6466, and w = 2/3 gives ≈ 1.17.
   - **The one unbounded case is the degenerate edge w = 1/3.** There the open tube holds a single word (all zeros). The closed one holds n + 1, so the ratio grows linearly. That's the only place the drip y_w is unbounded.
   - The "transition" you were hunting is a dust of resonant widths inside a sea of exact equality.

3. **The no-11 lemma's real edge is w = 1/2, not 5/9 (PROVED + checked).** On the main window alone, a second 1 needs (3w − 1)/2 > 1/3, which is w > 5/9. But for any w > 1/2, a letter 1 also leaves a second piece one integer below, with fractions [1/2, w). Its bottom, at 1/2 > 1/3, takes a 1 at once. Open words with "11" show up at every w > 1/2 we tried (538 of them already at w = 0.55, n ≤ 14) and never at w = 1/2.

4. **Other ratios, width 1/2 (MEASURED).** The bottom edge 0 lands on −ε/q, whose fraction is 1/2 only when q is even.
   - **5/3** (q odd): closed = open exactly, for every n ≤ 16.
   - **5/4, 7/4, 9/8** (q even): the ratio climbs and its increments shrink geometrically. 5/4 reaches 1.648 (increments 0.0047 → 0.0021), 7/4 reaches 1.145, and 9/8 reaches 1.265. They look bounded, but the limits are HEURISTIC at these depths. When q ≥ 4, a point can have more than one surviving carry, so there is no single universal point word U any more. The point populations branch.

---

## P0. The ratio as pattern sums (`scripts/p0_439.py`, `raw/P0_patterns.txt`)

Write [P]_n = 1 when the pattern P of greedy letters ends at position n (l_n = g_n, with l_0 = l_{−1} = 0). 392's law y(n) = α(n) + β₂(n−1) + β₃(n−1) reads

  y(n) = [1]_n + [10]_n + [101]_n + [100]_n + [101]_{n−1}.

**No 11 in g** (392, PROVED) means a 1 is always followed by a 0. So:
- [10]_n = [1]_{n−1};
- [100]_n + [101]_n = [10]_{n−1} = [1]_{n−2}.

Hence, with S_P(z) = Σ_n [P]_n zⁿ:

  **Y(z) = (1 + z + z²)·S₁(z) + z·S₁₀₁(z).**

**S₁(2/3) = 1 exactly.** The greedy top runs b → (3b − g)/2 from b = 1/2, and b stays bounded. Unroll it: 1/2 = (1/3)Σ g_s (2/3)^(s−1). So Y(2/3) = 19/9 + (2/3)·S₁₀₁(2/3), and c_closed/c_open = 3 − Y(2/3)/3 = 62/27 − (2/9)·S₁₀₁(2/3).

Checks:
- The pattern formula equals 392's automaton drip on all 201 values n ≤ 200.
- The 2-point collapse holds on 600 of 600.
- S₁₀₁(2/3) = 0.297311255832988.
- 62/27 − (2/9)·S₁₀₁ agrees with 392's 70-digit ratio to the 55 decimals of the stored string.

---

## E1. Widths on base 3/2 (`scripts/tube439.py`, `scripts/e1_439.py`, `raw/E1_widths.txt`)

**The engine.** Each class is its letter word. Its live set is a finite union of intervals and isolated points in the offset δ. The integer part is kept, so a piece one integer below is a neighbour's point riding this word. Each step is δ → (3δ − ε)/2, intersected with ∪_d [d, d+w) or [d, d+w].
- A piece's next r steps depend only on δ mod 2^r, so memo keys reduce mod 2^r. Planting the wrong modulus breaks the counts (C4b).
- It reproduces 392's automaton exactly to n = 30 (C1).
- It matches memo-free brute force on 12 cases (C2).

| w | N | S_open(N) | S_closed(N) | S_closed/S_open (last values) | open growth | type |
|---|---|---|---|---|---|---|
| 1/3 | 40 | 1 | 41 | 33 → 41 (= n + 1) | 1.000 | degenerate, **unbounded** |
| 2/5 | 40 | 182,666 | 182,666 | 1 | 1.333 | closed = open |
| 35/81 | 40 | 571,388 | 788,673 | 1.38028 | 1.380 | resonant |
| 4/9 | 40 | 1,668,438 | same | 1 | 1.415 | closed = open |
| 12/25 | 40 | 5,736,961 | same | 1 | 1.466 | closed = open |
| 13/27 | 40 | 5,736,961 | 8,407,924 | 1.46557 | 1.466 | resonant |
| 1/2 | 40 | 17,150,425 | 38,249,323 | 2.23023 | 1.500 | resonant |
| 0.52 | 30 | 1,944,924 | same | 1 | 1.572 | closed = open |
| 5/9 | 30 | 8,972,477 | 14,774,126 | 1.6466 | 1.669 | resonant |
| 0.56 | 26 | 2,630,575 | same | 1 | 1.703 | closed = open |
| 7/12 | 22 | 1,124,114 | same | 1 | 1.831 | closed = open |
| 3/5 | 22 | 1,651,658 | same | 1 | 1.888 | closed = open |
| 2/3 | 18 | 176,220 | 207,196 | 1.15 → 1.18 | 1.95 | resonant (ratio still settling) |

Fun side fact: 12/25 and 13/27 have the *same* open count at every n checked. Both windows are just under 1/2 and read the same open language up to n = 40. The only difference is that 13/27's top hits 1/3 exactly.

### The resonance law for 1/3 < w < 1/2 (PROVED, checked exactly)

Below w = 1/2, the open live set is one window [0, b), starting at b = w. Letter 0 sends b → min(3b/2, w). Letter 1 is legal iff b > 1/3, and sends b → (3b − 1)/2. The closed set is [0, b], and four facts show it differs from the open set at exactly one kind of moment:

- **The bottom edge never adds anything.** It maps to −ε/2, whose fraction 1/2 is outside [0, w].
- **The extra top point never adds anything on its own.** The closed top b is just the closed end of the same interval, and it is outside the tube only where the open window is too.
- **The only event where the open window dies but the closed one doesn't is reading 1 at b = 1/3 exactly.** Then [0, 1/3] maps to [−1/2, 0], whose only point in the tube is {0}.
- **That point is the class's own integer.** It survives letter 0 forever (0 → 0), and it dies on letter 1, because −1/2 is not in the tube. So it adds exactly one word per later step.

Therefore

  **S_closed(n) = S_open(n) + Σ_{t<n} E(t),  E(t) = #(open words at step t with top exactly 1/3).**

- E is either identically 0, giving closed = open, or it grows at the open rate, giving a finite ratio above 1.
- A width is **resonant iff its top orbit ever hits 1/3.** Running backward from 1/3 (pre-images 2b/3 and (2b+1)/3, kept inside (1/3, 1/2)) gives the resonant widths 13/27 (→ 2/9 → 1/3), 35/81 (→ 4/27 → 2/9 → 1/3), and so on: a countable set.
- w = 1/3 is the corner where the start itself sits on the threshold *and* the open tube has only one word, so the ratio grows like n + 1.
- The law matches the engine exactly at 13/27, 35/81, 12/25, 2/5, 4/9, 0.45 and 0.4, for n ≤ 40.
- Nudging a resonant width by 10⁻⁶ kills the effect (C4a).

w = 1/2 is the bottom-edge resonance: −1/2 lands exactly on the closed endpoint. That is 392's point births. 5/9 and 2/3 are resonances of the two-piece regime above 1/2. This build has their counts but not their laws.

### The no-11 edge

| w | main-window bound (3w − 1)/2 vs 1/3 | open words with a first "11", n ≤ 14 |
|---|---|---|
| 1/2 | 0.25 ≤ 1/3 | **0** |
| 0.55 | 0.325 ≤ 1/3 | 538 |
| 5/9 | 1/3 ≤ 1/3 | 546 |
| 0.56 | 0.34 > 1/3 | 592 |
| 3/5, 2/3 | > 1/3 | 609 |

The main-window bound alone would put the edge at 5/9. The counts show 11 appearing just above 1/2. That comes from the second piece [1/2, w), which a letter 1 creates the moment w > 1/2. So the "no 11 point-death lemma" holds exactly for w ≤ 1/2.

---

## E2. Other ratios at width 1/2 (`scripts/e2_439.py`, `raw/E2_ratios.txt`)

| p/q | N | S_open(N) | S_closed(N) | ratio at N | last ratio increments | open growth |
|---|---|---|---|---|---|---|
| 3/2 | 24 | 26,111 | 58,225 | 2.2299 | +0.0004, +0.0000, +0.0004, +0.0004 | 1.500 |
| 5/4 | 16 | 8,159,220 | 13,445,958 | 1.6479 | +0.0047, +0.0037, +0.0028, +0.0021 | 2.516 |
| 5/3 | 16 | 8,396,264 | same | **1 exactly** | 0 | 2.673 |
| 7/4 | 12 | 5,119,426 | 5,860,267 | 1.1447 | +0.0063, +0.0039, +0.0021, +0.0014 | 3.497 |
| 9/8 | 9 | 3,963,781 | 5,012,609 | 1.2646 | +0.0109, +0.0071, +0.0053, +0.0045 | 4.810 |

- **Odd q has no bottom resonance.** −ε/q never has fraction 1/2, and 5/3 shows closed = open exactly. Its top orbit does not hit its own threshold either, at least as far as n = 16 shows.
- **Even q resonates at ε = q/2.** The ratios look convergent: the increments fall by a factor of about 0.75 per step for 5/4 and 7/4. The limits (≈ 1.655, ≈ 1.147, ≈ 1.28) are HEURISTIC.
- **The universal point word does not carry over.** A point at fraction f survives under carry e iff (pf − e)/q lands in the tube, a window of length q/2 in e. For q = 2 that window holds exactly one e (392's uniqueness). For q ≥ 4 it can hold two, so points branch. Whether y stays bounded then is OPEN, with the data leaning bounded.

---

## Controls (`scripts/ctrl439.py` → `raw/CTRL.txt`; selftest → `raw/CTRL_harness_selftest.txt`)

| control | result |
|---|---|
| C1 engine vs 392 automaton | S_open and S_closed identical, n ≤ 30 |
| C2 memo-free brute force | 12 of 12 cases identical (13/27, 1/2, 5/9, 0.56 open and closed to n = 11; 5/4, 5/3 to n = 7) |
| C3 P0 identity | pattern formula = 392 drip on n ≤ 200; ratio to 54 decimals |
| C4a lethal: off resonance | 13/27 + 10⁻⁶ and 1/2 − 10⁻⁶ give closed = open ✓ |
| C4b lethal: wrong memo modulus | reducing mod 2^(r−1) changes the closed counts ✓ |
| C4c lethal: drop β₃ | breaks agreement with 392 at 3 positions ✓ |
| harness294 selftest | SELFTEST PASSED |

## Claim ledger

| claim | tag |
|---|---|
| c_closed/c_open = 62/27 − (2/9)·S₁₀₁(2/3), with S₁(2/3) = 1 | PROVED (+ 55-decimal check) |
| 1/3 < w < 1/2: S_closed = S_open + Σ E(t); resonant iff the top orbit hits 1/3 | PROVED (+ exact match at 7 widths, n ≤ 40) |
| ratios at 35/81, 13/27, 1/2, 5/9, 2/3; closed = open at the generic widths listed | COMPUTER-ASSISTED (finite n) |
| w = 1/3: open = 1 word, closed = n + 1 (the only unbounded drip seen) | PROVED (direct) + checked |
| no-11 holds iff w ≤ 1/2 | PROVED (second piece) + counts |
| 5/3 closed = open; 5/4, 7/4, 9/8 ratios bounded | COMPUTER-ASSISTED to N / HEURISTIC limits |
| laws for the resonances above 1/2 and for even q ≥ 4 | OPEN |

## Files

| file | what |
|---|---|
| `scripts/p0_439.py` | pattern-sum identity → `raw/P0_patterns.txt` |
| `scripts/tube439.py` | exact width/ratio class counter (library) |
| `scripts/e1_439.py` | width sweep, resonance law, no-11 counts → `raw/E1_widths.txt` |
| `scripts/e2_439.py` | other ratios → `raw/E2_ratios.txt` |
| `scripts/ctrl439.py`, `scripts/verify439.py` | controls, build gate |
