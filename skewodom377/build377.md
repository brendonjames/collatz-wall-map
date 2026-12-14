# Build 377: the +1 skew odometer, and the boundary of the half tube comes down to one 2-adic number

Folder: `skewodom377/` (`scripts/`, `raw/`, this file).

**Synced from disk:**
- `skewadic347/` (build347.md and `skewadic347.py`): the rings, the chart T, the carry identity σ(ξ ⊕ η) = σξ ⊕ ση ⊕ T(c), the prefix counts of Z and Z̄, the greedy expansion of 3/2 and the ladder (8101, 38).
- `skewcarry348/build348.md`.
- `halftube334/build334.md`: the open and closed sweeps (to 10¹⁷ and 10¹⁶), S_open and S_closed for r ≤ 28, the closed champion 139 at 9,850,069,454,682,037, and point branches.
- `mahlerz321/build321.md`.
- `harness294/MASTER_BRIEF_278_376.md`, the newest brief on disk.

**Scripts**

| File | What it does |
|---|---|
| `odom377.py` | Everything: the rings, the +1 carry transducer (integer carry on constant-slope rings, affine state on 3x+1), reachable-state sets, g* and the boundary count, m* by exact triangular decoding, the three tube semantics, and the integer sweeps. Modes P0, E1, E2, CTRL. |
| `pointbranch377.py` | Follows the exact closed survivor set of one cell and reads off its point branch. |

**Raw:** `P0.txt`, `E1.txt`, `E2.txt`, `E2_pointbranch_334champion.txt`, `CTRL.txt`, `CTRL_harness_selftest.txt`.

**Words.**
- The ring M̂⁺_{3/2} is ℤ₂ seen through the chart T: digit ε_t = x_t mod 2, step x_{t+1} = ⌈3x_t/2⌉.
- ⊕ is ordinary addition carried across the chart.
- Z̄ is the set of strings whose every tail sum Σ_s ε_{t+s}(2/3)ˢ is ≤ 3/2. Z is the same set with < 3/2.
- The *tail* r_t is that sum. In the half-tube picture, δ_t = r_t/3 is the offset of the real point ξ_t = x_t + δ_t, which satisfies ξ_{t+1} = (3/2)ξ_t.

---

## The short version

1. **Adding 1 is a carry machine whose state is a single integer, and on 3/2 it obeys your two-line law exactly (PROVED, plus 0 mismatches in 50,000 random checks per ring).**
   - Put k_t = (x+1)_t − x_t. Then the output digit is (ε_t + k_t) mod 2, and k_{t+1} = ⌈3k_t/2⌉ on input 0, ⌊3k_t/2⌋ on input 1.
   - The same derivation works on every constant-slope ring: k_{t+1} = (p·k_t + e(out) − e(ε_t))/q. I checked 5/4, the 9/8 relay, the 9/8 ceiling and plain ℤ₂.
   - **3x+1 has no integer carry at all.** Its state is an affine map y_t = 3^D·x_t + b, where D is how many more odd steps x + 1 has taken than x. That also checks out with 0 mismatches.

2. **The reachable carry states are a whole interval, and its right end is the ⌈3x/2⌉ orbit of 1 (PROVED; checked to t = 30).**
   - From k₀ = 1, the set of carries reachable in t digits is exactly {1, 2, …, M_t}, where M₀ = 1 and M_{t+1} = ⌈3M_t/2⌉. That gives 1, 2, 3, 5, 8, 12, 18, 27, 41, 62, … and **311,072 states at t = 30**.
   - Each state k computes η ↦ η ⊕ T(k). On input 0^∞ it outputs T(k), and T is injective, so all states are different. **No finite automaton computes +1 here.**
   - 5/4 and the 9/8 ceiling ring behave the same way: [1, M_t] with M_{t+1} = ⌈5M_t/4⌉ or ⌈9M_t/8⌉. Plain ℤ₂ stays at 2 states forever, and 4/2 collapses to 1.

3. **The boundary of the half-tube set is one string and its prefixes (PROVED).** There is exactly one string g* in Z̄ whose head tail is exactly 3/2, and every boundary string is w g* for a finite word w.
   - The reason: the tail r_s of g* has denominator exactly 2^(s+1), so it is never 1, and 1 is the only tail value that leaves a choice of digit.
   - The boundary words w are counted exactly: 1, 1, 1, 2, 3, 4, 6, 9, 13, 20, … and they grow by 3/2 per digit. At n = 40 the ratio count/(3/2)ⁿ is 0.517016, which matches 334's renewal constant divided by 3 (1.5510452/3 = 0.5170151) to 6 digits (MEASURED).

4. **Whether any integer ever touches the boundary is the question "is m* an integer?", for one explicit 2-adic number m* (PROVED). Computed to 4,096 bits, m* isn't an integer of size below 2⁴⁰⁹² (COMPUTER-ASSISTED).**
   - Here m* = T⁻¹(g*) is the unique 2-adic integer whose ⌈3x/2⌉ parity string is g*. An integer orbit lies on the boundary ⟺ it passes through m*.
   - m* is odd, its popcount is 2,054 of 4,096 bits, and its top run of equal bits is 3 long. An integer below 2^K in absolute value has all bits from K up equal, so m* would have to exceed 2⁴⁰⁹² in size.
   - Separately, no positive integer below 10¹⁶ is even in Z̄ (334's closed sweep), and no negative integer down to −2²⁴ is: the longest-lived one, −2,747,123, lasts 62 steps.

5. **The 334 / 347 paradox goes away, and the closed half-tube problem turns out to be the open one plus m* (PROVED; COMPUTER-ASSISTED for every count).**
   - 347's Z and Z̄ have **identical** prefix counts for every n. A tail of w0^∞ is N/3^L and can never equal 3/2. These counts equal 334's S_open.
   - 334's closed counts are bigger: S_closed = 1, 2, 4, 7, 12, 21, 35, 55, 85, 130, 197, 297, 447, reproduced here exactly. **Every one of the extra classes survives only as a single point, 246 of 246 at r = 12.**
   - Those points are what 334 called point branches. A real point hits an odd integer k, then a half-integer m + ½ with m = (3k − 1)/2. Floor rounding keeps it; the ⌈3x/2⌉ chart reads δ = −½ and drops it. From then on it lives exactly as long as T(m) agrees with g*.
   - So **the closed tube has an eternal survivor ⟺ the open tube does, or m* is a positive integer.**
   - 334's closed champion is one of these. The cell 9,850,069,454,682,037 has a point branch born at t = 134 whose m shares 3 digits with g*. I re-derived its closed life of 139 exactly: 134 + 1 + 3 + 1.

---

## P0. The +1 skew odometer

### P0.1 The carry law (PROVED; `raw/P0.txt`)

**Derivation on 3/2.** Let y = x + 1 and k_t = y_t − x_t, so k₀ = 1. The parity of y_t is ε_t + k_t mod 2.
- **x_t even** (ε_t = 0). Then y_t has parity k_t mod 2, and y_{t+1} = (3y_t + (k_t mod 2))/2. Subtracting x_{t+1} = 3x_t/2 gives **k_{t+1} = (3k_t + (k_t mod 2))/2 = ⌈3k_t/2⌉**.
- **x_t odd** (ε_t = 1). Then y_t has parity 1 − (k_t mod 2), and y_{t+1} = (3y_t + 1 − (k_t mod 2))/2. Subtracting x_{t+1} = (3x_t + 1)/2 gives **k_{t+1} = (3k_t − (k_t mod 2))/2 = ⌊3k_t/2⌋**.

The output digit is ε′_t = (ε_t + k_t) mod 2. Your arithmetic in the brief is right as written.

**Every constant-slope ring, in one line.** Write S(x) = (p·x + e(ε))/q. Then

  out_t = (ε_t + k_t) mod q,  k_{t+1} = (p·k_t + e(out_t) − e(ε_t))/q.

This is 347's carry identity run forwards with one summand frozen at T(k). The tables e(ε + j) − e(ε) for 5/4 and the 9/8 relay are in the raw file. They are bounded (|·| ≤ 3 and ≤ 9), so the carry grows like (p/q)ᵗ, never faster.

**3x+1 is different in kind.** Here the slope depends on the digit. When x_t and y_t have different parities, y_{t+1} − x_{t+1} = x_t + (3k_t + 1)/2, which contains x_t itself. So the carry is not a function of the digits read so far. What *is* a finite description is the affine relation y_t = a·x_t + b, with a = 3^D a power of 3 (D can be negative) and b a 2-adic integer:

  out = (a·ε + b) mod 2, a′ = a·s(out)/s(ε), b′ = (s(out)·(b − a·ε/s(ε)) + out)/2, with s(0) = 1, s(1) = 3.

| ring | +1 transducer vs direct encoding of x + 1 (50,000 random \|x\| < 10⁴⁰, 128 digits) | largest carry seen by t = 128 |
|---|---|---|
| 3/2⁺ | **0 mismatches** | 5.6·10²² |
| 5/4 | **0** | 6.8·10¹² |
| 9/8 relay | **0** | 1.8·10⁷ |
| 9/8 ceiling | **0** | 1.7·10⁷ |
| plain ℤ₂ (x′ = (x − ε)/2) | **0** | 1 |
| 3x+1 (affine state) | **0**; identity y_t = 3^D x_t + b holds on 2,000 orbits × 60 steps | — |

The closed-form 3/2 law (⌈3k/2⌉ on 0, ⌊3k/2⌋ on 1) agrees with the general formula on every k ∈ [−500, 500].

### P0.2 The state graph (PROVED; counts COMPUTER-ASSISTED to t = 30)

**What your brief got right, and one small fix.**
- k = 1 is the only recurrent state. On input 1 it stays at 1, flipping 1 → 0, which is T(−1) = 1^∞ ↦ T(0) = 0^∞.
- Once k ≥ 2, both ⌈3k/2⌉ and ⌊3k/2⌋ exceed k, so the carry climbs forever and never repeats.
- The collision example in the brief (⌊9/2⌋ = 4 against ⌈6/2⌉ = 3) isn't a collision. The real merges are simpler. **From an even k both inputs lead to the same state 3k/2. From an odd k they lead to (3k ± 1)/2. Images of different k never overlap.**

**Theorem (the reachable set is an interval).** For a ceiling ring x′ = ⌈px/q⌉ with 1 < p/q < 2, the carries reachable from k₀ = 1 in t digits are exactly {1, …, M_t} with M_{t+1} = ⌈p·M_t/q⌉.

*Proof.*
- For the ceiling map, ⌈p(x + k)/q⌉ − ⌈px/q⌉ is ⌊pk/q⌋ or ⌈pk/q⌉, and as x mod q varies both values occur.
- The image of {1, …, M} is therefore the union of the sets {⌊pk/q⌋, ⌈pk/q⌉}.
- Consecutive k move these by at most ⌈p/q⌉ = 2, and each set has width 1 when pk/q isn't an integer. So the union has no holes.
- It starts at ⌊p/q⌋ = 1 and ends at ⌈pM/q⌉. ∎

| ring | \|K_t\|, t = 0 … 12 | t = 30 | shape |
|---|---|---|---|
| 3/2⁺ | 1 2 3 5 8 12 18 27 41 62 93 140 210 | **311,072** | [1, M_t], M_{t+1} = ⌈3M_t/2⌉ ✓ every t ≤ 30 |
| 5/4 | 1 2 3 4 5 7 9 12 15 19 24 30 38 | 2,169 | [1, M_t], M_{t+1} = ⌈5M_t/4⌉ |
| 9/8 ceiling | 1 2 3 4 5 6 7 8 9 11 13 15 17 | 175 | [1, M_t], M_{t+1} = ⌈9M_t/8⌉ |
| 9/8 relay | 1 3 4 5 6 7 8 10 12 14 16 19 22 | 204 | [0, M_t]: the relay's offsets e(3) = 5, e(7) = 9 let the carry reach 0 |
| plain ℤ₂ | 1 2 2 2 2 … | 2 | {0, 1}: the 2-state odometer |
| 4/2 control | 1 1 1 1 … | 1 | k = 2ᵗ, even forever, so it flips nothing after digit 0 |
| 3x+1 | 1 2 4 7 12 20 33 54 87 138 214 333 517 | 45,943 at t = 22 | affine states; lags D between −22 and +20; growth ≈ 1.57 per digit |

One small surprise: the 3/2 count 1, 2, 3, 5, 8, 12, 18, 27, **41**, 62, … looks like 347's half-tube prefix count 2, 3, 5, 8, 12, 18, 27, **40**, 60, … but parts from it at 41 against 40. Both grow by 3/2 per step, for different reasons. One is the ceiling orbit of 1, and the other is the renewal count driven by the edge word.

**Every state is different (PROVED).** After any prefix that leaves carry k, the rest of the output is σᵗ(ξ) ⊕ T(k), because (x + 1)_t = x_t + k_t. So state k *is* the map η ↦ η ⊕ T(k). On η = T(0) = 0^∞ it prints T(k), and T is a bijection, so different k are different maps. Checked: 210 states at t = 12 on 3/2 give 210 distinct outputs on 0^∞, each equal to T(k), and likewise on 5/4 and the 9/8 relay. **So x ↦ x + 1 needs infinitely many states on every skew ring here,** against 2 on plain ℤ₂. The 3x+1 states (3^D, b) are infinitely many as well.

This is the dual of 347's locality trade, made exact. In plain binary the shift mixes every bit while +1 is a 2-state machine. In the skew chart the shift is free, and +1 costs a counter that grows like (3/2)ᵗ.

---

## E1. The boundary of Z̄ (`raw/E1.txt`)

### E1.1 One boundary tail (PROVED)

Suppose a string in Z̄ has head tail exactly 3/2. Run the tail forward: r₀ = 3/2 and r_{s+1} = (3/2)(r_s − ε_s), and each r_s has to stay in [0, 3/2].
- If r_s < 1, then ε_s = 1 would make r_{s+1} negative, so **ε_s = 0 is forced**.
- If r_s > 1, then ε_s = 0 would make r_{s+1} = (3/2)r_s > 3/2, so **ε_s = 1 is forced**.
- Only r_s = 1 leaves a choice.

Now r_s·2^(s+1) = 3^(s+1) − Σ_{j<s} ε_j·3^(s−j)·2^(j+1), which is odd minus even, so it is odd. **So r_s has denominator exactly 2^(s+1) and is never 1.** The string is forced digit by digit. It is the greedy base-3/2 expansion of 3/2:

g* = 101000001001001010000000001000000100001000000100100101000000000001000100100000001001000001000010000001000100010000010010…

Checked exactly to s = 4,096: every r_s has denominator 2^(s+1), none equals 1, and all lie in [0.00115, 3/2 − 0.00018] for s ≥ 1. The 1-density of g* is 804/4096 = 0.196.

**Your hand trace is right.** In δ = r/3 units it gives δ = 1/2, 1/4, 3/8, 1/16, 3/32, 9/64, 27/128, 81/256, 243/512, and then a forced 1 at s = 8. Your mid-brief puzzle (why δ₃ = 1/16 when frac(27/16) = 11/16) is answered below, in the bridge.

**Boundary structure (PROVED).** A string in Z̄ \ Z has some tail exactly 3/2, so from that point on it is g*. Therefore **∂Z = Z̄ \ Z = {w g* : w g* ∈ Z̄}**. The word w must end in 0, because a 1 in front of a head tail of 3/2 makes the tail 1 + 1 = 2.

**Counting the boundary words.** Build w backwards from state 3/2, using 347's rule that prepending d sends r to d + (2/3)r. The counts are

1, 1, 1, 2, 3, 4, 6, 9, 13, 20, 30, 44, 67, 101, 150, 226, 340, 509, 764, 1147, 1719, … , 223,060 at n = 32.

The growth ratio is 1.500003 at n = 40, and count/(3/2)ⁿ = 0.517016. That's 334's half-tube constant c = 1.5510452 divided by 3, to 6 digits (MEASURED; I haven't derived the factor 1/3). So the boundary is countable, but it has as many words per length as Z̄ does, up to that factor.

### E1.2 The bridge to integers (PROVED)

For an integer m with ⌈3x/2⌉ orbit m_s and digits ε_s = m_s mod 2, put δ_s = (1/3)·Σ_j ε_{s+j}(2/3)^j. Then m_s + δ_s = (3/2)ˢ(m + δ₀) exactly. This is 334's identity, and it is checked below on a 4,096-bit stand-in.

- **T(m) = g* ⟺ δ₀ = 1/2.** Then ξ = m + 1/2 = (2m + 1)/2 is a half-integer whose multiples (3/2)ˢξ keep fractional part r_s/3 ∈ (0, 1/2) for every s ≥ 1. In other words, **η = (6m + 3)/4 lives in the strict half-open tube forever.** m must be odd, because g* starts with 1.
- **Your δ₃ puzzle.** frac((3/2)ˢ·(1/2)) is the orbit of m = 0, whose parities are all 0 and not g*. The δ recursion in g* assumes the integer parts have *g*'s* parities. The two agree only if the integer is m*, which is why your trace of 3/2 = 1 + 1/2 died at step 4.
- **An integer orbit touches the boundary ⟺ it passes through m*.** If T(x₀) = w g*, then x_{|w|} is an integer whose string is g*, so it is m*.

### E1.3 m* to 4,096 bits (COMPUTER-ASSISTED)

I decoded m* = T⁻¹(g*) by 347's triangular lift, mod 2⁴⁰⁹⁶, and it re-encodes to g* exactly.

- m* mod 2²⁵⁶ = `0xcfeb906c8d2ca6ded85c80c84b171a4aa81a09759faea17a86e4cad317a8da09`.
- m* is odd, as the bridge needs.
- Its popcounts are 30/64, 123/256, 523/1024, 1,034/2048 and 2,054/4096, so the bits look like fair coins. The longest constant run anywhere is 12 ones, starting at bit 258.
- **The top run of equal bits is 3 long (bits 4093–4095).** A nonnegative integer below 2^K has every bit from K up equal to 0, and a negative one above −2^K has every bit from K up equal to 1. So **if m* is an integer, |m*| ≥ 2⁴⁰⁹².** More bits would push this further at essentially no cost.
- **Bridge check.** The integer x = m* mod 2⁴⁰⁹⁶ shares g*'s first 4,096 digits. For it, frac((3/2)ˢ(x + 1/2)) = r_s/3 ∈ (0, 1/2) exactly, for s = 1 … 1,499.

**What this does and doesn't settle.**
- PROVED: ∂Z ∩ T(ℤ) is empty ⟺ m* ∉ ℤ.
- COMPUTER-ASSISTED: no integer orbit passes through m* at a point of absolute value below 2⁴⁰⁹².
- COMPUTER-ASSISTED, separately: no positive integer below 10¹⁶ is in Z̄ at all, by 334's closed sweep, which is a superset (see E2). No negative integer in [−2²⁴, −1] is in Z̄; the longest-lived is −2,747,123, at 62 steps.
- **OPEN:** whether m* is an integer. A positive orbit starting small could still grow into m* after many steps (x_t ≈ (3/2)ᵗx₀ reaches 2⁴⁰⁹² after about 7,000 steps), and ruling that out is the half-tube problem itself.

---

## E2. Why 334's closed counts differ and 347's don't (`raw/E2.txt`, `raw/E2_pointbranch_334champion.txt`)

### E2.1 Z and Z̄ have the same prefix counts at every length (PROVED)

A word w extends into Z (or Z̄) ⟺ w0^∞ is in it, since zeros only lower tails. The tails of w0^∞ are N/3^L, never 3/2. So the strict and closed conditions agree on every finite word.

The counts are 1, 2, 3, 5, 8, 12, 18, 27, 40, 60, 90, 134, 201, …, 26,111 at n = 24 and 58,750 at n = 26, and they are identical for both sets. These are exactly 334's S_open. (The brief's "S_open(26) = 26,111 × 2.25" lands on 58,750 because the count grows by 3/2 per digit.)

### E2.2 Three tubes on the same cells (COMPUTER-ASSISTED, exact rationals, r ≤ 12)

| r | open: frac ∈ [0, ½) | closed: frac ∈ [0, ½] (floor) | chart: δ ∈ [0, ½] with k ↦ ⌈3k/2⌉ | closed-only classes that are single points |
|---|---|---|---|---|
| 2 | 3 | 4 | 3 | 1 of 1 |
| 4 | 8 | 12 | 8 | 4 of 4 |
| 6 | 18 | 35 | 18 | 17 of 17 |
| 8 | 40 | 85 | 40 | 45 of 45 |
| 10 | 90 | 197 | 90 | 107 of 107 |
| 12 | 201 | 447 | 201 | **246 of 246** |

The open and closed columns reproduce 334's S_open and S_closed exactly. **The chart column (Z̄ read through ⌈3x/2⌉) equals the open column.** Every class that the closed tube adds survives only as a single exact point.

### E2.3 What a point branch is (PROVED)

334 put it as "born when ε = 1 and A = 0", and your E2 guess is right.
- Suppose a surviving real point hits an exact integer ξ_t = k with k odd.
- Then (3/2)k = (k_{t+1} − 1) + 1/2, where k_{t+1} = ⌈3k/2⌉. Examples: 3 ↦ 9/2, floor 4, chart 5; and 5 ↦ 15/2, floor 7, chart 8.
- Floor rounding keeps the point, with fractional part exactly 1/2. The ⌈3x/2⌉ chart reads δ = −1/2 and kills it.
- So at a half-integer the chart's integer jumps one above ⌊ξ⌋, and that one jump is the whole gap between the two worlds.

**After birth, the point is a half-integer rider.** Put m = (3k − 1)/2. By E1.2, the point survives exactly as long as T(m) agrees with g*.

**Theorem (closed = open + m*).** A positive real ξ survives the closed half tube forever ⟺ it survives the open one forever, or some step of its orbit is m* + 1/2 with m* a positive integer.

*Proof.*
- If frac((3/2)ᵗξ) is never 1/2, every closed condition is an open one.
- If it is 1/2 at some step s, then (3/2)ˢξ = m + 1/2 with m = ⌊·⌋, and the remaining conditions say T(m) = g* (E1.1), so m = m*. Positivity makes m ≥ 1.
- Conversely, m* + 1/2 itself is a closed survivor, lying in cell m*. ∎

**So the closed half-tube problem is the open one plus a single 2-adic number,** and that number is not an integer of size below 2⁴⁰⁹².

### E2.4 The closed champion, re-derived (COMPUTER-ASSISTED)

334's closed record is 139 at cell 9,850,069,454,682,037 (open: 137). I followed the cell's exact closed survivor set with `pointbranch377.py`:
- Its last survivor is a point branch born at **t = 134**, from the odd integer k = 3,887,478,554,772,194,466,068,343,008,137,235,191,713.
- Its m = (3k − 1)/2 shares **3** digits with g*.
- Life = 134 + 1 + 3 + 1 = **139**, matching 334.

So every extra step a closed record gains over its open neighbour is a digit of agreement between some integer and m*. The closed-tube records are a slow, accidental 2-adic search for m*.

---

## Controls (`raw/P0.txt`, `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

| control | must show | result |
|---|---|---|
| plain ℤ₂ +1 odometer | 2 states, carries {0, 1} | **\|K_t\| = 2 for every t ≥ 1**; 0 mismatches |
| C1 4/2 | finite-state collapse | 2 distinct 12-digit strings over 4,096 integers; carry 1, 2, 4, …, 4096 flips nothing after digit 0; \|K_t\| = 1 |
| 5/4 (B₅) +1 odometer | exact transducer | 0 mismatches; reachable states [1, M_t] with M_{t+1} = ⌈5M_t/4⌉ |
| 9/8 (B₃,₂) relay +1 odometer | exact transducer | 0 mismatches; [0, M_t], 204 states at t = 30 |
| m* 4,096-bit check | not a small integer | top equal run 3 bits, so \|m*\| ≥ 2⁴⁰⁹² if integer |
| 347 ladder | same runs | 1, 4, 53, 149, 8101 die at 4, 12, 25, 29, 39. That is 347's runs (3, 11, 24, 28, 38) + 1, because here the death step is counted where the interval empties. |
| 334 counts | S_open, S_closed | reproduced exactly for r ≤ 12; closed champion life 139 reproduced |
| negative integers | none in Z̄ | none in [−2²⁴, −1]; longest life 62 at −2,747,123 |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

---

## Status ledger

| Result | Tag |
|---|---|
| +1 carry law on 3/2: ⌈3k/2⌉ on 0, ⌊3k/2⌋ on 1, output (ε + k) mod 2; general constant-slope law k′ = (pk + e(out) − e(ε))/q | **PROVED**; 0 / 50,000 mismatches per ring (**COMPUTER-ASSISTED**) |
| 3x+1 +1 map has affine state (3^D, b), not an integer carry | **PROVED**; 0 / 50,000 mismatches |
| Reachable carries on a ceiling ring = [1, M_t], M_{t+1} = ⌈pM_t/q⌉ | **PROVED**; checked t ≤ 30 on 3/2, 5/4, 9/8 ceiling |
| Every carry state is a distinct map η ↦ η ⊕ T(k); +1 is not finite-state on any skew ring here | **PROVED** |
| g* is the unique string in Z̄ with head tail 3/2; r_s has denominator 2^(s+1) | **PROVED**; checked to s = 4,096 |
| ∂Z = {w g*}, w ending in 0; boundary word counts ~ 0.517·(3/2)ⁿ | **PROVED** (structure); counts **COMPUTER-ASSISTED**; constant = c/3 **MEASURED** |
| T(m) = g* ⟺ (6m + 3)/4 rides the strict half tube forever | **PROVED** |
| ∂Z ∩ T(ℤ) = ∅ ⟺ m* ∉ ℤ | **PROVED** |
| m* is not an integer of absolute value below 2⁴⁰⁹² | **COMPUTER-ASSISTED** |
| No integer in [−2²⁴, −1] or [1, 10¹⁶) lies in Z̄ | **COMPUTER-ASSISTED** (334 for the positive range) |
| Z and Z̄ have identical prefix counts at every length | **PROVED** |
| 334's closed-only classes are single points (246 of 246 at r = 12) | **COMPUTER-ASSISTED** |
| Closed half tube eternal ⟺ open eternal or m* ∈ ℤ_{≥1} | **PROVED** |
| 334's closed champion 139 = point branch at t = 134 sharing 3 digits with g* | **COMPUTER-ASSISTED** |
| Whether m* is an integer | **OPEN** |

## Audit 269 table (Build 377)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | +1 carry transducers on every ring, the interval theorem for reachable carries, infinitely many distinct residual maps, affine state on 3x+1 (PROVED). The boundary set {w g*}, the m* bridge, Z and Z̄ having equal counts, and closed = open + m* (PROVED). |
| **B** (heights and size) | m* is not an integer of size < 2⁴⁰⁹² (COMPUTER-ASSISTED). |
| **C** (statistics) | Boundary word counts grow like 0.517·(3/2)ⁿ (MEASURED constant); 3x+1 transducer states grow ≈ 1.57 per digit (MEASURED). |
| **D** (finite window) | 334's counts and closed champion reproduced exactly; no negative integer down to −2²⁴ in Z̄. |
| **Closure axis** | Plain ℤ₂ 2-state; 4/2 collapse to 1 state; B₅ and B₃,₂ odometers exact. |
| **Empty cell** | **Still empty, but the closed-versus-open distinction is now fully accounted for.** The two half-tube problems differ by exactly one point, m*, and that point is 2-adically random-looking to 4,096 bits. The open problem itself is untouched. |

## Standing benchmarks after 377

| Benchmark | Before | Now |
|---|---|---|
| +1 in skew coordinates | carry table for ⊕ of two strings (347) | **explicit integer-carry transducer**, reachable states = [1, ⌈3/2⌉-orbit of 1], provably not finite-state |
| Half-tube boundary | "strict set not closed" (347) | **∂Z = {w g*}**, one tail, counted |
| Closed vs open half tube | S_closed ≈ 2.23·S_open, unexplained (334) | **closed = open + m***; every closed-only class is a point branch riding g* |
| m* | — | 4,096 bits; not an integer below 2⁴⁰⁹² |
| Wall break | No | **No** |

## What I'd weld next

- **Push m* to 10⁶ bits.** The triangular decode is O(N²) in bit work but trivially incremental: each new bit costs one multiply by 3⁻¹ mod 2^N. A million bits would make "|m*| ≥ 2^(10⁶)" the closed-tube floor for any integer sitting on the boundary at time 0.
- **Is m* rational?** A rational 2-adic number has an eventually periodic bit string. Testing for periods up to, say, 10⁵ in a million bits is cheap, and a rational m* would mean T(m*) = g* is periodic in the integer-orbit sense, which the real side could then rule out.
- **The 1/3 in the boundary constant.** Boundary words of length n come out at (c/3)(3/2)ⁿ to 6 digits. The renewal argument of 334 should give it in closed form: a boundary word is an admissible word followed by "0" and a forced tail of value 1.
- **The +1 transducer as a measuring stick.** The carry k_t after t digits is the exact amount by which x + 1's orbit has pulled ahead of x's. Its distribution over random x (it lives in [1, M_t] ~ (3/2)ᵗ) is a clean statistic of how fast the chart forgets an offset, and a natural input to the shared-digit covariance question from 375.
