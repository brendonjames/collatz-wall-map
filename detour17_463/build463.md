# Build 463: the "≤ 17" detour bound is really "zero run + 4", it breaks at q = 3344, and forbidden gaps feed themselves

**Folder:** `detour17_463/`. **Read-only deps:** `gapblock430/` (greedy word g, detour engine, forbidden list), `etastar380/` (rational census, lock theorem), `closeddrip392/`, `reposync411/`, `harness294/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/scan463.py` | exact g to 200,000 letters (integer remainders), every undershoot detour from r_q alone, the forbidden list, zero-run statistics |
| `scripts/tree463.py` | exact interval tree in r: per zero-run class I_L (`L` mode), or over all r ∈ [1, 3/2] cut at a depth (`depth` mode) |
| `scripts/rule463.py` | the two-neighbour forbidden rule, its check against the scan, coverage shares, periodic trap words |
| `scripts/eta463.py` | E2: the parity-band rule for N/B: the (0, 1) case, the lift construction, the census |
| `scripts/verify463.py` | writes `raw/verify.txt` (11/11) |

**Raw files:**
- E1: `E1_scan_2e5.txt/json`, `E1_life_by_L.txt`, `E1_offsets_d30.txt`, `E1_offsets_d400.txt`, `E1_rule.txt`
- E2: `E2_eta.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

1. **The detour depends on one number** (PROVED).
   - Every window obeys the same map r ↦ (3/2)(r − e), so windows never change order. The start window is always the lowest.
   - So at an undershoot at a 1-position q, the whole detour is fixed by r_q alone: R0 = (3/2)·r_q, with fresh windows at 3/2.
2. **The "≤ 17" was the longest zero run so far, plus 3.** The real law is **lifetime ≤ L_q + 4**, where L_q is the length of the zero run after the 1 at q (PROVED, for every q). The bound is sharp: it equals L + 3 or L + 4 on every run class L ≤ 150, computed exactly.
3. **So the uniform 17 is false.**
   - **q = 3344** follows a run of 15 zeros, and its detour crosses at offset **19** (COMPUTER-ASSISTED, exact).
   - By q = 171,162 (a run of 26 zeros) the lifetime is 30.
   - g's zero-run records grow steadily: 14, 15, 17, 18, 19, 21, 22, 24, 25, 26.
4. **Weld of the build: the forbidden rule is local, and it feeds itself.**
   - A gap p + 1 at a 1-position p depends only on the previous one or two 1s (PROVED from item 2). It matches the exact scan on 11,801 positions with 0 disagreements.
   - The offsets that *no* detour can ever produce are exactly {2} ∪ (forbidden gaps + 1): 13, 16, 50, 53, 67, 120, … (PROVED at r = 1; COMPUTER-ASSISTED for offsets ≤ 400).
   - So **every run of exactly 11 or 14 zeros between two 1s of g makes a new forbidden gap**: 12 and 15 regenerate themselves along g. More generally this holds for any run of length L with L + 1 forbidden (PROVED).
5. **Infinitely many forbidden Δ: CONDITIONAL, with a no-go.**
   - It follows as soon as g has infinitely many runs of exactly 11 zeros (MEASURED: 410 of them in 2·10⁵ letters, at a steady rate).
   - But a proof can't come from the greedy rules alone. Periodic greedy words like (1000)^∞ are **traps**: legal words where every 1 is covered and no gap is ever forbidden (COMPUTER-ASSISTED). The proof has to use something specific about g.
6. **E2: there is no lifetime ceiling for any odd denominator B** (PROVED by a lift lemma), and the queue's η ∈ (0, 1) version is degenerate (PROVED).
   - Constructive 64-step survivors exist for all 333 odd B ≤ 999 coprime to 6.
   - The plain census record is 47 steps, at 22313/805.

## P0. The one-number reduction

**Setup (430's).** The parity string e starts at T\*. Window u has remainder r, which starts at 3/2 and updates r ↦ (3/2)(r − e_t). It crosses when r ≤ 0. The start window must keep r < 3, or the string is dead. g is the greedy word: put a 1 whenever the start window's r ≥ 1.

**Order lemma (PROVED).** Every window uses the same affine map, so the difference between any two remainders just gets multiplied by 3/2 each step and never changes sign.
- Window u starts at 3/2 when the start window sits at r(u). Along g, r(u) < 3/2, so window u is above the start window forever.
- So **along g, and through any deviation, every older window sits at or above the start window**. The only windows that can sit lower are those started after the deviation. They all start at 3/2, and their minimum μ evolves as μ ↦ min((3/2)(μ − e), 3/2).

**Detour state (PROVED).** Undershooting at a 1-position q puts R0 = (3/2)·r_q and μ = 3/2. From then on:
- a 1 crosses iff min(R0, μ) ≤ 1;
- a 0 never crosses;
- the string is dead iff R0 ≥ 3.

So J(q) and the lifetime are functions of r_q ∈ [1, 3/2] alone.

The independent full multi-window engine (430's style) agrees with this one-number detour at all 78 one-positions q < 400. The lethal control, which forgets the fresh windows, breaks it.

**r = 1 is the original problem (PROVED).** At r_q = 1 the state is (3/2, 3/2), which is exactly the starting state of the whole gap problem, shifted one step. So J(1) = {Δ + 1 : Δ a possible gap}, and the detour at r = 1 never ends, because g itself rides it forever. As r_q → 1 the detour copies the whole gap problem for longer and longer.
- r_q = 1 never happens, because that would make 3/2 a finite sum of powers of 2/3.
- But r_q close to 1 is the same thing as a long run of zeros after q. That is where "≤ 17" goes to die.

## E1. The lifetime law and where 17 breaks

**Theorem (PROVED): lifetime(q) ≤ L_q + 4**, where L_q is the number of zeros after the 1 at q.
- **Where r_q sits.** A run of L zeros means r_q ∈ I_L = [1 + (2/3)^(L+1), 1 + (2/3)^L).
- **The excess.** Compare the detour at r_q with the detour at r = 1 on the same bits. The start window differs by exactly (3/2)^i·(r_q − 1) ≥ (3/2)^(i−L−1) before bit i.
- **The r = 1 start window can't go negative.** At r = 1 the start window behaves exactly like the fresh window born at bit 1, so it is ≥ μ. A detour that hasn't crossed has μ > 0, so that remainder is positive.
- **Forced death.** So R0 > (3/2)^(i−L−1), which reaches 3 once i − L − 1 ≥ 3. Every branch is dead before bit index L + 4, so every offset is ≤ L + 4. ∎

**Sharpness (COMPUTER-ASSISTED, exact interval trees on I_L, `raw/E1_life_by_L.txt`).** For every L = 1 … 150, the maximum lifetime on I_L is **L + 4 (103 of the L's) or L + 3 (47 of them)**. Each tree has under 500 nodes.

**The 17 was a zero-run record (COMPUTER-ASSISTED, exact scan of g to 200,000 letters, 8.9 min).**

| q | zero run after q | detour lifetime |
|---|---|---|
| 342 | 14 | 17 (430's max for q < 1200) |
| **3344** | **15** | **19, the first lifetime above 17** |
| 3772 | 17 | 21 |
| 13015 | 18 | 22 |
| 67075 | 24 | 27 |
| 171162 | 26 | **30** |

- The zero-run records come at q = 2, 16, 53, 342, 3344, 3772, 13015, 23922, 35449, 61614, 67075, 154354 and 171162. The lengths grow roughly like log₁.₅ q, which is what independent letters would give, so the detour lifetime is **unbounded along g** (HEURISTIC).
- Proving a uniform bound would mean bounding g's zero runs, and that is a statement about how close (3/2)^q·(3/2 − partial sum) can get to 1. OPEN, and probably false.
- The queue's "≤ 17 for all q" is FALSE as stated. The true uniform law is L_q + 4.

## E1. The forbidden rule is local, and it feeds itself

**Two-neighbour rule (PROVED from the lifetime law).** Let p be a 1 of g, q1 the previous 1, L1 the zeros between them, and q2 the 1 before q1.
- A detour from q can only reach p + 1 if p + 1 − q ≤ L_q + 4. Since g never has `11`, only q1 qualifies, plus q2 when L1 = 1.
- So **p + 1 is forbidden ⇔ (L1 + 2) ∉ J(r_q1), and, if L1 = 1, also (L2 + 4) ∉ J(r_q2)**.
- Checked against the exact scan at 11,801 one-positions: **0 disagreements** (`raw/E1_rule.txt`).

**Self-similar offsets (`raw/E1_offsets_d400.txt`).** Over every r ∈ [1, 3/2], cut at depth 400 (1249 nodes, exact), the crossing offsets that can **never** occur are:

  2, 13, 16, 50, 53, 67, 120, 162, 181, 184, 187, 190, 225, 245, 252, 306, 330, 333, 359, 395, 398.

That is {2} ∪ (the forbidden gaps ≤ 399) + 1, on the nose (COMPUTER-ASSISTED to 400). The r = 1 detour supplies all of G + 1 (PROVED), and no r > 1 adds anything new.

**What that buys (PROVED).** If p ends a zero run of length L ≥ 2 with L + 1 forbidden, then offset L + 2 is impossible for every r, so **p + 1 is forbidden**.
- Runs of exactly **11** zeros regenerate a copy of the forbidden 12, and runs of exactly **14** regenerate the forbidden 15.
- Exact coverage shares confirm it: the share of I_L where the previous 1 covers the next one is **0.0000 at L = 11 and L = 14**. It is 1.0000 at most other L, with partial shares at L = 2 (0.25), 8 (0.31), 16 (0.46) and 26 (0.59).
- So **F ⊇ {p + 1 : g has 1 0^L 1 ending at p, L + 1 ∈ F}**. The forbidden set seeds itself along g: 12 → every `1 0¹¹ 1`, and 49 → every `1 0⁴⁸ 1`, and so on.

**Infinitely many forbidden Δ.**
- **CONDITIONAL theorem:** if g contains infinitely many runs of exactly 11 zeros, or of exactly 14, or of any length in F − 1, then Δ omits infinitely many integers. PROVED given the hypothesis.
- **Evidence (MEASURED):** 410 runs of 11 and 132 runs of 14 in g's first 2·10⁵ letters, at a steady rate. The forbidden density holds at 4.5–5.4% in every range up to 10⁵ (9,512 forbidden ≤ 199,600). The largest gap between forbidden values is 224.
- **No-go for a purely local proof (COMPUTER-ASSISTED).** Run the same two-neighbour rule on the pure periodic greedy words (1 0^L)^∞, for the L where they are admissible. For L = 3 … 10, 12, 13 and 15 … 24 every 1 is covered, so those words never produce a forbidden gap. Only L = 2, 11 and 14 are forbidden every period.
  - So the greedy rules alone allow gap-free words. Any unconditional proof must use the fact that g is the expansion of 3/2 and not some other number.

## E2. Rationals with a fixed odd denominator (`raw/E2_eta.txt`)

**Rule.** For x_t = (3/2)^t·η, an even floor needs frac < 2/3 and an odd floor needs frac ≥ 1/3; that is, x_t mod 2 ∉ [2/3, 4/3).

**(a) The η ∈ (0, 1) version is degenerate (PROVED).** x_t climbs by a factor of 3/2. From below 2/3 it can never jump over [2/3, 1), so the lifetime is just the first t with x_t ≥ 2/3, for every A/(2^a·B). Checked on all A/(2^a·B) with a ≤ 5 for the first 60 B. So the interesting case is η > 1.

**(b) Lift lemma: no ceiling for any B (PROVED).**
- **The lift.** Adding 2^t·B to N changes x_t by 3^t, which is odd, and changes each earlier x_s by 3^s·2^(t−s), which is even. So the parity of ⌊x_t⌋ can be flipped without touching frac(x_t) or any earlier floor.
- **A legal choice always exists.** If frac < 1/3, even is legal. If frac ≥ 2/3, odd is legal. In between, both are.
- **Greedy lifting** therefore builds, for every odd B and every M, an N < 2^M·B + B with N/B surviving M steps.
- **Certificate:** all 333 odd B ≤ 999 coprime to 6 get a ≥ 64-step survivor, with 0 failures and numerators up to 74 bits. B = 5, 805 and 997 were rechecked independently in Fractions.
- This is 380's ghost lock in full generality. The odd part of the denominator never limits life, and the 2-adic digits of N do all the work.
- An eternal *2-adic* survivor exists for every B (the limit of the lifts). An eternal *rational* needs that 2-adic limit to be an honest positive integer: the same two-worlds problem as η\*(k₀). OPEN.

**(c) Plain census (COMPUTER-ASSISTED).** Every N/B in lowest terms with 1 ≤ N/B < 64, for all 333 B:
- The record is **47 steps at 22313/805**.
- Per-B maxima have a median of 25 and run from 5 to 47.
- With about 31,500 samples per median B, log₁.₅(31,500) ≈ 25.5. **Each step keeps two thirds** of a random point, which is the band rule's own odds.

## Controls

- `raw/harness.txt`: SELFTEST PASSED.
- `verify463.py` 11/11 PASS:
  - 430's list reproduced up to 3000;
  - the full multi-window engine equals the one-number detour;
  - the lifetime law on L ≤ 150;
  - the exact break at q = 3344 (J − q ends in …, 17, 19);
  - self-similar offsets = {2} ∪ (F + 1);
  - the rule with 0 disagreements;
  - zero coverage at L = 11 and 14;
  - all three E2 checks.
- **Lethal control:** forgetting the fresh windows breaks the reduction.
- `raw/namescan.txt`: clean.

## Claim tags

| claim | tag |
|---|---|
| order lemma; detour = function of r_q; J(1) = G + 1 | PROVED |
| lifetime ≤ L_q + 4 for every q | PROVED |
| max lifetime on I_L is L + 3 or L + 4, L ≤ 150 | COMPUTER-ASSISTED |
| uniform ≤ 17 bound | **FALSE** (q = 3344 gives 19, COMPUTER-ASSISTED) |
| detour lifetime unbounded along g | HEURISTIC (zero-run records grow like log₁.₅ q) |
| two-neighbour forbidden rule | PROVED; 0 disagreements on 11,801 positions |
| impossible offsets = {2} ∪ (F + 1) | PROVED (⊇) / COMPUTER-ASSISTED to 400 (=) |
| runs 1 0^L 1 with L + 1 ∈ F always forbid p + 1 (e.g. L = 11, 14) | PROVED |
| infinitely many forbidden Δ | CONDITIONAL on infinitely many runs of length 11 (or 14, …); MEASURED: 410 / 132 such runs |
| local rules alone can't force forbidden gaps (periodic traps) | COMPUTER-ASSISTED |
| η ∈ (0, 1) is degenerate; no lifetime ceiling for any odd B | PROVED |
| census record 47 at 22313/805 | COMPUTER-ASSISTED |

## Next doors

1. **Zero runs of g, head-on.** A run of exactly 11 zeros after q means r_q ∈ I_11, a window of width about 0.0034. Infinitely many visits is a statement about the orbit of 3/2 under the greedy map. Even a weak "no long avoidance" argument would close the conditional.
2. **The self-feeding map.** F ⊇ (runs with L + 1 ∈ F). Measure what share of F is regenerated this way at each scale. If it tends to 1, the forbidden set is essentially a fixed point of its own regeneration map.
