# Build 492: the forbidden set is mostly "two zeros, high remainder", self-feeding is a steady 5.7%, and g can never settle into a loop

**Folder:** `greedyrise492/`. **Read-only deps:** `detour17_463/` (the forbidden list to 199,600, the interval engine, the two-neighbour rule), `gapblock430/`, `closeddrip392/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/g492.py` | the greedy word g of 3/2 in exact integers: r_t = N_t/2^(t+1), N_(t+1) = 3(N_t − g_t·2^(t+1)); 10⁶ letters in 10.5 s, every letter exact |
| `scripts/decomp492.py` | sorts every forbidden gap ≤ 199,600 by mechanism, re-derives the whole forbidden list from the two-neighbour rule (463's interval engine, copied unchanged), and tallies each zero-run class |
| `scripts/ret492.py` | visits of g to I₁₁ (a 1 followed by exactly 11 zeros) and to I₁₄ over 10⁶ letters: return gaps, longest avoidance, block counts |
| `scripts/verify492.py` | regenerates everything in a temp folder and checks it (15 checks, including lethal controls) |

## Headlines

1. **g is never eventually periodic (PROVED, six lines, below).**
   - Every greedy remainder is r_t = N_t/2^(t+1) with N_t **odd**, so all the remainders are different.
   - A periodic tail would make them repeat.
   - The trap words of 463, like (1000)^∞, belong to starting values with an odd denominator. 3/2 has denominator 2, so it can't fall into one.
2. **The forbidden list is re-derived in full, to 199,600 (COMPUTER-ASSISTED).** The two-neighbour rule on exact intervals reproduces all 9,511 forbidden gaps in [2, 199600], with nothing missing and nothing extra. Every interval test is decided at 256 bits. 463 had checked this to 59,000.
3. **The share fed by earlier forbidden gaps is a steady 5.7%, not a takeover (MEASURED).**
   - The seeded regenerations (runs of exactly 11 or 14 zeros) make up 5.6–5.7% of F in every decade from 10³ up.
   - **84% of F is one mechanism:** a 1 at q with r_q ∈ [4/3, 13/9) (exactly two zeros follow), which forbids q + 4.
   - Classes 8, 16 and 26 make up the rest.
4. **A much fatter target for the "infinitely many forbidden gaps" conditional (PROVED reduction).** Infinitely many forbidden gaps follow if g has infinitely many 1s whose remainder lands in [4/3, 13/9). That window is 1/9 wide, about 30 times wider than I₁₁. g hits it about 8,000 times per 2·10⁵ letters.
5. **Visits to I₁₁ look memoryless (MEASURED, 10⁶ exact letters).**
   - 1,978 visits, with a mean return gap of 506 letters.
   - The coefficient of variation is 0.98, against 1 for memoryless returns.
   - The longest avoidance is 3,646 letters. Memoryless returns would give a maximum at least that large with probability 0.77.
   - The new zero-run records are 32 (at q = 385,574) and 37 (at q = 568,277).

## E2 first: g never loops (PROVED)

**Setup.** Start at r₀ = 3/2. Put g_t = 1 when r_t ≥ 1, then update r_(t+1) = (3/2)(r_t − g_t). Every r_t stays in [0, 3/2), and the tail sum gives

  r_t = Σ_(s ≥ t) g_s (2/3)^(s−t).

So r_t is a function of the tail g_t g_(t+1) … alone.

**The proof.**
1. Write r_t = N_t/2^(t+1). Then N₀ = 3 and N_(t+1) = 3·(N_t − g_t·2^(t+1)).
2. N₀ is odd. If N_t is odd, then N_t − g_t·2^(t+1) is odd minus even, which is odd, and three times it is odd. So **every N_t is odd**.
3. So r_t in lowest terms has denominator exactly 2^(t+1). Different t give different denominators, so **no two remainders are equal**.
4. Suppose g were eventually periodic: g_(s+p) = g_s for all s ≥ m. Then the tails at m and m + p are the same word.
5. By the tail formula, r_(m+p) = r_m, which contradicts step 3.
6. So g is not eventually periodic. ∎

**What made it work.** This is the "2-adic clash" the queue asked for, and it is all bookkeeping on the 2s. The start value 3/2 contributes a single 2 in the denominator. Each step adds exactly one more 2, because the ×3 never cancels a 2, and the subtracted letter is always even at that scale.

**Lethal control** (`verify492.py`). Start instead at the fixed point of the word 1000, r = (3/2)⁴/((3/2)⁴ − 1) = 81/65. The greedy word is then exactly (1000)^∞ for 200 letters. The proof does not apply, because 81/65 has an odd denominator and so has no 2-adic growth. That is the precise sense in which the proof "uses something specific about 3/2", as 463's no-go demanded.

**What it does not give.** A non-periodic word can still avoid I₁₁ forever. So the conditional "infinitely many runs of exactly 11" stays OPEN. The lemma kills the periodic traps, the only explicit avoiders 463 found, but not every avoider.

## P0/E1. Where the forbidden gaps come from (`raw/E1_decomp.txt`)

**The rule (463, PROVED).** Let p be a 1 of g, q₁ the previous 1, and L₁ the zeros between them. Then p + 1 is forbidden exactly when offset L₁ + 2 is not in the detour set J(r_(q₁)). There is a second clause when L₁ = 1, but class I₁ is fully covered, so in practice it never fires. Each zero-run class I_L has a covered share:

| L | 1, 3–7, 9, 10, 12, 13, 15, 17–25 | 2 | 8 | 11 | 14 | 16 | 26 |
|---|---|---|---|---|---|---|---|
| covered share | 1 | 1/4 | 0.3086 | 0 | 0 | 0.4630 | 0.5948 |

The partial classes have clean cut points (from the exact interval tree):
- I₂ = [35/27, 13/9) is covered only on [35/27, 4/3). So **a 1 with r_q ∈ [4/3, 13/9) forces the forbidden gap q + 4.**
- I₈ is covered only on [20195/19683, 6758/6561).

**Full re-derivation (COMPUTER-ASSISTED).**
- `decomp492.py` runs the rule on every 1 of g with p + 1 ≤ 199,600.
- It uses the exact interval endpoints and r_(q₁) boxed to 256 bits; zero tests were undecided.
- It predicts **9,511 forbidden gaps, the same set as 463's scan, with nothing missing and nothing extra.**
- So the finite partition (L₁, r_(q₁)) decides F completely on this range. The pair (r_(q₂), r_(q₁)) is never needed, because I₁ is fully covered.

**Mechanisms by decade.** Each row gives seeded / partial / base, with the seeded share.

| range | seeded | partial | base | seeded share |
|---|---|---|---|---|
| [10, 100) | 1 | 4 | 0 | 0.200 |
| [100, 1000) | 5 | 43 | 0 | 0.104 |
| [10³, 10⁴) | 26 | 392 | 0 | 0.062 |
| [10⁴, 10⁵) | 246 | 4,083 | 0 | 0.057 |
| [10⁵, 199,601) | 263 | 4,448 | 0 | 0.056 |
| **all** | **541** | **8,970** | **1 (the gap 1)** | **0.0569** |

**By run class** (runs of exactly L zeros ending at a 1 p with p + 1 ≤ 199,600):

| L₁ | runs | forbidden | rate | uncovered share | mechanism |
|---|---|---|---|---|---|
| 2 | 10,651 | **8,002** | 0.7513 | 0.7500 | partial |
| 8 | 1,358 | 940 | 0.6922 | 0.6914 | partial |
| 11 | 409 | 409 | 1 | 1 | seeded (12 ∈ F) |
| 14 | 132 | 132 | 1 | 1 | seeded (15 ∈ F) |
| 16 | 57 | 28 | 0.491 | 0.537 | partial |
| 26 | 1 | 0 | 0 | 0.405 | partial (one visit, landed covered) |
| all others | 28,192 | 0 | 0 | 0 | fully covered |

**Reading it.**
- **The self-feeding share has a fixed point, and it is small.** The seeded share falls from 20% in the first decade and settles at about 5.6%. It does not climb toward 1. Seeding needs runs of exactly 11 or 14, which are rare (about 1 in 100 and 1 in 300 of the 1s). The forbidden gaps that could seed longer runs (49, 52, 66, …) never get a chance below 2·10⁵, because g's runs top out at 26 there. So the regeneration map is a steady trickle, not the engine.
- **The engine is the two-zero class.** A run of exactly two zeros is the most common run g has (27% of its 1s). Three times out of four, the remainder sits in the uncovered upper part of I₂.
- **The rate matches the share** in every partial class (0.7513 against 3/4, and 0.6922 against 0.6914). That says r_(q₁) spreads evenly across each I_L (MEASURED).

**The fatter conditional (PROVED reduction).** If g has infinitely many 1s with remainder in [4/3, 13/9), then infinitely many integers are forbidden gaps. The window has width 1/9, and the I₁₁ route's window has width 0.0039. g visits the fat window at a rate of 0.04 per letter, against 0.002 for I₁₁. If anyone ever proves a "g keeps coming back" statement for the greedy remainder, this is the window to aim it at.

## E2. Return gaps to I₁₁ (`raw/E2_returns_1e6.txt`)

g is computed exactly to 10⁶ letters: 199,278 ones, density 0.1993. The list's sha256 prefix is recorded, and `verify492.py` regenerates it and re-checks the hash.

| | runs of exactly 11 | runs of exactly 14 |
|---|---|---|
| visits | 1,978 | 619 |
| mean return gap | 505.8 | 1,616.7 |
| median / 90% / 99% | 358 / 1,139 / 2,459 | 1,153 / 3,510 / 6,812 |
| longest avoidance | **3,646** (after q = 5,736) | 9,467 (after q = 620,488) |
| memoryless chance of a maximum this large | 0.77 | 0.83 |
| coefficient of variation | 0.983 | 0.900 |
| visits per 10⁵ letters | 208, 202, 196, 200, 179, 210, 205, 191, 195, 192 | 70, 62, 63, 62, 59, 67, 59, 65, 53, 59 |

**What the table says (MEASURED).**
- Returns to I₁₁ look like a memoryless clock with rate 1/506 per letter. The spread is right, the extremes are right, and the block counts are flat.
- Nothing in 10⁶ letters hints at g learning to dodge I₁₁. Per 1 of g, the visit rate is 0.0099. The plain width ratio |I₁₁|/|[1, 3/2)| is 0.0077, so I₁₁ is visited slightly more often than its width suggests.
- Each visit below 2·10⁵ was checked with an exact interval test that r_q really lies in I₁₁ (410 of 410).

**Zero-run records out to 10⁶.** The records sit at q = 2, 16, 53, 342, 3344, 3772, 13015, 23922, 35449, 61614, 67075, 154354, 171162, **385574 (32)** and **568277 (37)**. They keep growing at about log₁.₅ q, and 463's lifetime law turns each one into a longer detour.

## Verification

`python3 -I -B scripts/verify492.py` gives **15/15 PASS** (`raw/verify.txt`). The checks:
- g against 463's scan, a Fraction-only rebuild, and the 10⁶ hash;
- the odd-numerator lemma to t = 20,000, plus its induction step;
- the byte-for-byte reruns of both scans;
- the exact re-derivation of F;
- the mechanism totals and seeded-class completeness;
- the I₁₁ membership tests.

Lethal controls:
- the 81/65 start gives a periodic word, so the lemma genuinely needs the even denominator;
- calling every two-zero run forbidden would add 2,649 gaps that are in fact reachable.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| g (the greedy word of 3/2) is not eventually periodic; all its remainders are distinct | PROVED |
| the two-neighbour rule reproduces F exactly on [2, 199600] | COMPUTER-ASSISTED |
| (L₁, r_(q₁)) alone decides F on this range; the q₂ clause never fires | COMPUTER-ASSISTED (I₁ fully covered: 463 + exact tree) |
| I₂'s uncovered part is exactly [4/3, 13/9); a 1 there forces gap q + 4 | PROVED (exact interval tree) |
| infinitely many forbidden gaps ⇐ infinitely many 1s with r_q ∈ [4/3, 13/9) | PROVED reduction (CONDITIONAL theorem) |
| seeded share of F settles at 5.6–5.7%; 84% of F is the two-zero class | MEASURED (to 199,600) |
| partial-class forbid rates equal the uncovered shares | MEASURED |
| returns to I₁₁ look memoryless; longest avoidance 3,646 in 10⁶ letters | MEASURED |
| g visits I₁₁ (or [4/3, 13/9)) infinitely often | OPEN |

## Next doors

1. **Aim at the fat window.** Show that the greedy remainder at 1-positions can't avoid [4/3, 13/9) forever. A useful first lemma: any 1 whose remainder lies in [1, 4/3) is followed within a bounded number of letters by a 1 in [4/3, 3/2). That is a finite interval-tree computation, like 463's lifetime law. If it closes, the CONDITIONAL becomes PROVED.
2. **Push the decomposition past 2·10⁵.** Extending g is cheap; 10⁶ letters take 10 s. The cost is the forbidden list itself, which comes from 463's detour scan. With the rule now verified exactly, F to 10⁶ can be produced from the rule alone in seconds, and the seeded share watched for drift.
