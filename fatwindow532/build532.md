# Build 532: the fat window's exact density, and the forbidden list to a million

**Folder:** `fatwindow532/` · **Read-only deps:** `greedyrise492/`, `detour17_463/`, `gapblock430/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B fatwindow532/scripts/verify532.py` → `raw/verify.txt` (13 checks)

## The setup, in one breath

Start at r₀ = 3/2. Write a 1 when r ≥ 1 and subtract it, then multiply by 3/2: r_{t+1} = (3/2)(r_t − g_t). That gives the greedy word g = 1010000010010010100000000010000001…

Every time g writes a 1, the remainder sits in [1, 3/2). Then come L zeros and the next 1. The queue's idea was to skip the zeros and look only from 1 to 1, the **return map**:

$$T_1(r) = (3/2)^{L+1}(r-1)\quad\text{on } I_L = [1 + (2/3)^{L+1},\ 1 + (2/3)^L).$$

The queue had already spotted the snag itself. I₁ = [13/9, 3/2) only reaches [1, 9/8), while every I_L with L ≥ 2 stretches onto the whole [1, 3/2). So the map is all full branches except for one stubby one.

## P0: the exact invariant density

### The 2-piece guess, tested to destruction

The queue proposed a density that is constant c₁ on [1, 9/8) and c₂ on [9/8, 3/2). On [1, 9/8) that almost works. Every preimage branch lands wholly in one piece, so the transfer of a 2-piece function is constant there. On [9/8, 3/2) it breaks:

- The L = 5 branch sends y to 1 + (2/3)⁶y.
- That point crosses 9/8 exactly at y = (3/2)⁶/8 = **729/512**.
- So the c₁-weight arriving at y jumps there: it's 0.2634 at y = 1.30 and 0.1756 at y = 1.45.

**No 2-piece constant density is invariant.** (PROVED by that one computation; verify re-checks it.)

The new breakpoint 729/512 then has its own preimages, and the cut list never closes up.

### Following the breakpoints, the real density

Watch where the breakpoints go: 3/2 → 9/8 → 729/512 → 5859/4096 → 47601/32768 → …

**That's g's own orbit.** T₁(3/2) = (9/4)(1/2) = 9/8, T₁(9/8) = 729/512, and so on. The breakpoints of the density are exactly the remainders g carries at its 1s. That points straight at the answer.

**Claim (PROVED).** On the full range [0, 3/2), the density

$$h(y) = \sum_{t\ge 0} (2/3)^t\,[\,y < r_t\,]$$

is invariant for the full map F(r) = (3/2)(r − g(r)). Its restriction to [1, 3/2) is invariant for T₁. Only the t with g_t = 1 contribute there, because r_t ≥ 1 exactly at the 1s.

**Proof, from scratch.** Push a single step function s_c(y) = [y < c] through F. The transfer operator averages over the two preimages, 2y/3 (a 0-step) and 1 + 2y/3 (a 1-step, allowed only when y < 3/4), each with weight 2/3:

- **If c < 1:** only the 0-preimage can land below c, and it does when y < 3c/2. So s_c ↦ (2/3)·s_{F(c)}.
- **If c > 1:** the 0-preimage always lands below c, since 2y/3 < 1 < c. The 1-preimage lands below c when y < (3/2)(c − 1) = F(c). So s_c ↦ (2/3)(1 + s_{F(c)}).

Apply this to h term by term, with c = r_t. Every term moves one step down the orbit, and every 1-term also drops a constant:

$$Ph = \sum_t (2/3)^{t+1} s_{r_{t+1}} + \Big(\sum_{t:\,g_t=1} (2/3)^{t+1}\Big)\cdot 1.$$

That bracket is (2/3)·Σ g_t(2/3)^t = (2/3)·r₀ = (2/3)(3/2) = **1**, by the tail formula r₀ = Σ g_t(2/3)^t. So Ph = 1 + Σ_{t≥1}(2/3)^t s_{r_t} = h, because the t = 0 term of h is s_{3/2} = 1.

The boundary case c = 1 never happens: r_t = N_t/2^(t+1) with N_t odd (492's lemma), so r_t ≠ 1. Restricting to [1, 3/2) gives the T₁-invariant density: the induced map preserves the restricted measure. ∎

**Numerically:** with the truncation t ≤ 160, |Ph − h| ≤ 3.5·10⁻²⁹ and |P₁h − h| ≤ 1.4·10⁻²⁸ at 40 random rational points each. Both sit right at the truncation tail of 1.3·10⁻²⁸. An exact-rational check of the one-step lemma at 720 points passes too. (COMPUTER-ASSISTED check of a PROVED identity)

### The picture

The density is a staircase. It steps down at each 1-remainder of g, and the step at r_t has height (2/3)^t. So **the greedy word of 3/2 is written into the shape of its own invariant density.**

The answer to the queue's "2-adic property" question falls out of this:

- The steps sit at dyadic rationals N_t/2^(t+1) with N_t odd.
- So every step is at a new point (492's odd-numerator lemma).
- So the staircase has infinitely many distinct steps and never closes into a finite pattern.

The density isn't any finite-piece step function. That's exactly why the 2-piece guess, or any k-piece guess, has to fail. (PROVED, as a corollary of the two lemmas)

## E1: what the density predicts, against what g does

Treat g's 1s as if they were spread according to this density. That's a typicality assumption: g's orbit is the orbit of the density's own corner, so it's special, and that it behaves typically is HEURISTIC. Then everything 492 measured becomes a prediction. Compare at 10⁶ letters (`raw/P0_T1_density.txt`, `raw/E2_forbidden_1e6.txt`):

| quantity | predicted by h | measured on g (10⁶ letters) | 492's figure (2·10⁵) |
|---|---|---|---|
| density of 1s | **0.199447** | 0.199278 | 0.1993 |
| share of 1s followed by exactly 2 zeros | 0.268180 | 0.268581 | |
| share with L = 1 / 3 / 4 / 5 | 0.0961 / 0.1799 / 0.1199 / 0.1085 | 0.0947 / 0.1798 / 0.1212 / 0.1087 | |
| two-zero share of F | **0.8449** | **0.8452** | 0.8413 |
| seeded share of F (classes 11 and 14) | **0.0545** | **0.0548** | 0.0569 |
| forbidden gaps per letter | **0.047384** | **0.047393** | 0.047650 |

At 10⁶ the mechanism shares and the forbidden rate match **to four digits**. The density of 1s matches to three; the gap of 1.7·10⁻⁴ is within sampling noise for correlated 1s at this length. 492's 5.69% at 2·10⁵ was a small-sample high. The million-letter count lands on the density's 5.45%. (MEASURED agreement; the prediction itself is exact given the density)

The lethal control is the uniform density on [1, 3/2), the queue's first guess. It predicts a two-zero share of 0.8865 and a 1-density of 0.2143, and it misses on both. (verify)

What this says about your "fat window": the 1s of g aren't just visiting [4/3, 13/9) often. They do it at **exactly the rate the staircase density assigns it**: 0.2007 of all 1s, against 0.2007 measured. The window gets its share, no more and no less.

## E2: the forbidden list to 1,000,000

`scripts/e2_532.py` runs 492's engine (463's interval rule), loaded read-only from its source text, on g's first 10⁶ + 1 letters. g's integers are exact (gmpy2). Precision is dynamic: each remainder is boxed to 256 bits, and any undecided interval test is redone at 4096 bits for that remainder only. **Pass 1 left 0 undecided tests**, so pass 2 had nothing to do.

- **|F ∩ [1, 10⁶]| = 47,393.** That's the gap 1, plus 47,392 gaps from the rule. It agrees exactly with 463's list on [2, 199600]. (COMPUTER-ASSISTED)
- By run class: L₁ = 2: 40,056; 8: 4,603; 11: 1,978; 14: 619; 16: 133; 26: 3.
- **A new partial class, L = 33**, turns up past 2·10⁵, with covered share 0.4491. g has no run of exactly 33 below 10⁶ (its records are 32 and 37), so it adds nothing yet.
- Seeding classes are still only 11 and 14. The gaps that could seed longer classes (49, 52, 66, …) are never reached by a run.
- By decade, the seeded share settles at 0.054–0.057 and the two-zero share at 0.84–0.85.

The full list is in `raw/E2_forbidden_1e6.json` (key `F`).

## Claims

| Claim | Tag |
|---|---|
| No 2-piece constant density is T₁-invariant; the cut at 729/512 breaks it | PROVED |
| h = Σ(2/3)^t[y < r_t] is invariant for the full map; its restriction is T₁-invariant | PROVED |
| The density's jumps sit exactly on g's 1-remainders; there are infinitely many, all distinct | PROVED (with 492's odd-numerator lemma) |
| Invariance holds to the truncation tail numerically | COMPUTER-ASSISTED |
| Density predicts F's mechanism shares and rate to four digits at 10⁶ | MEASURED agreement |
| g's 1s are distributed by h (typicality of the corner orbit) | HEURISTIC / OPEN |
| F ∩ [1, 10⁶] exact: 47,393 values, 0 undecided tests | COMPUTER-ASSISTED |
| Infinitely many forbidden gaps | OPEN (it would follow from typicality: the fat window has positive h-mass 0.2007) |

## Files

- `scripts/t1map532.py`, `scripts/e2_532.py`, `scripts/verify532.py`
- `raw/P0_T1_density.{txt,json}`, `raw/E2_forbidden_1e6.{txt,json}`
