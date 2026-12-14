# Build 392: the closed-tube drip, cracked

Folder: `closeddrip392/`. Scripts in `scripts/`, every printed number in `raw/`.

## Headline

Your chalkboard move was right, and it goes all the way. The leftover drip `y(n) = R(Deficit)(n) = n + 1 - x(n)` is not a statistic and not a conjecture. It is a **three-letter local readout of the greedy word**:

```
y(n) = alpha(n) + beta2(n-1) + beta3(n-1),     with  l_s = g_s (the greedy digits of 1),  l_0 = l_{-1} = 0

alpha(s) = [l_s = 1] + [l_{s-1} l_s = 10] + [l_{s-2} l_{s-1} l_s = 101]
beta2(s) = [l_{s-1} l_s = 10] * [g_{s+1} = 0]
beta3(s) = [l_{s-2} l_{s-1} l_s = 101]
```

From that, `y(n) ∈ {0, 1, 2}` for **every** n is **PROVED** with a five-line case split, and the condition Build 360 hung its 8 digits on is gone. So `c_closed` is now **PROVED** to 70 decimals:

```
c_closed = 3.4591830565470626238955725952317445865307756763717119273187865211407961...
c_open   = 1.5510451884476980917398850568327420638330696181178858210882586373804522...
c_closed / c_open = 3 - Y(2/3)/3 = 2.2302271283334100994575157126805814290616406947320103908...
```

Two independent enclosures agree on all 70 decimals: exact rationals and `mpmath.iv`. The new box sits inside Build 360's CONDITIONAL bracket `[3.4591830518, 3.4591830615]`.

There is one YES-AND correction to the brief. Every point branch does follow ONE universal infinite word, exactly as you guessed. But that word is not the greedy word read in class letters. The point's own carries are the greedy word `g`. The class letters it needs are `U = g XOR parity(d)`, where `d` is the integer gap between the point and the class's formal integer part. Read `u*` as "the class word" and the counts break on 48 of 51 levels (lethal control C2a). Read it as `U` and every count matches Build 360 exactly.

## P0: premise checks

| check | result | tag |
|---|---|---|
| Class ↔ carry word is a bijection (Build 334), so `S_open(n)` and `S_closed(n)` are word counts | used throughout; per-word brute force agrees (H4) | PROVED (334) / COMPUTER-ASSISTED n ≤ 14 |
| Word automaton reproduces Build 360's `S_open`, `S_closed` for r = 0..50 | 0 mismatches each; `S_closed(50) = 2205649498` | COMPUTER-ASSISTED |
| `P(n) = Σ_{j<n} S_open(j)`, counting (class, point) pairs | True on 0..1500 | PROVED (below) + checked |
| `R(S_open)(n) = 1` | True on 0..1500 | PROVED (renewal) |
| `y(n) := R(Deficit)(n) = n + 1 - x(n)`, with `Deficit = S_open + P - S_closed` | True on 0..1500 | PROVED (linearity) |
| `inc(0..50)` rebuilt from the automaton | `101012211011111110122111111011211101121011211101111`, identical to 360 | COMPUTER-ASSISTED |
| Index convention | 360's string starts at m = 0 (`inc(0) = x(0) = 1`). So the brief's "zeros at 2, 4, 10, ..." are string positions, which are m = 1, 3, 9, ... | resolved |
| **P0.1: can two point branches share one class?** | **Yes**, and that is the whole deficit. Two points sit in one class for the age patterns {0, 2} (open window alive, last letters `101`), and in two dead-window states {0, 2} and {0, 3}, each lasting exactly one step. Points never merge into one point: within a class, distinct ages stay distinct. | PROVED |

So `P(n)` is the right count of (class, point) pairs. The brief's worry was really whether pairs collapse onto the same *class*. They do, but only in those three tiny patterns. That is why y stays bounded.

## E1: the exact law, from first principles

### The machine on one word

Fix a carry word `ε_0 ε_1 ...`. The class's formal integer part runs `k → (3k + ε)/2`. A real point `k + δ` runs `δ → (3δ - ε)/2`, and it is in the tube when `δ mod 1 ∈ [0, 1/2]` (closed) or `[0, 1/2)` (open).

**The open window.** Its live set is always `[0, b)` with `b ∈ (0, 1/2]`, starting at `b = 1/2`.
- Letter 0: `b → min(3b/2, 1/2)`.
- Letter 1: `b → (3b - 1)/2`, which is alive iff `b > 1/3`. The value `b = 1/3` never occurs, because b is always dyadic.

**Greedy word.** From `b = 1/2`, take letter 1 whenever `b > 1/3`, else letter 0. That gives `g = 1010000010010010100000000010000001000010...`, the greedy expansion of 1 in base 3/2.

**Lemma 1 (no `11` in g). PROVED.** If `b ∈ (1/3, 1/2]` then `(3b - 1)/2 ∈ (0, 1/4]`, which is below 1/3, so the next letter is 0.

**Lemma 2 (open words are blocks). PROVED.** Along an open-alive word, b follows the greedy orbit until the word departs from g:
- A 0 where g has 1: since `b > 1/3`, we get `3b/2 > 1/2`, so b clips back to 1/2. That is a *reset*.
- A 1 where g has 0: since `b < 1/3`, the window dies.

So every open word is (blocks `g_1 ... g_{j-1} 0` with `g_j = 1`), then a greedy prefix of length s. That gives `S_open(n) = 1 + Σ_{g_j = 1} S_open(n - j)`, Build 360's renewal, rebuilt from nothing.

**Corollary (open words have no `11`). PROVED.** A 1 in an open word only appears where g has a 1, and it is never a reset. Two adjacent 1s would put `11` into g. Also, the letter before a reset 0 is always 0 or the start of the word. That is why the boundary letters are `l_0 = l_{-1} = 0`.

**Births.** When the window is alive and the letter is 1, the left edge 0 lands at `-1/2`, which is fraction exactly 1/2 of the integer one below. That is a point, sitting at gap `d = 1` below the class's formal integer.

**Lemma 3 (one universal word). PROVED.** A point at fraction f must take its own carry `e = 1` if `3f > 1`, else `e = 0`; f is dyadic, so never 1/3. Then `f → (3f - e)/2`. From `f = 1/2` this is *exactly* the greedy rule, so the point's own carries are `g`. Its gap evolves as `d → (3d + ε - e)/2`, and the class letter it can survive is `ε = e XOR (d mod 2)`. Every point, born anywhere, reads the same infinite word:

```
U = 011110000001110111000110101001...   (class letters after birth)
g = 101000001001001010000000001000...   (the point's own carries)
```

A point never dies on its own: exactly one of the two children keeps it. That is 360's "points never die", now with the reason attached.

### Why the drip stays shallow

`U` starts `0, 1, 1`. A point that reaches age 3 has made its class read `1 0 1 1` since its birth. That contains `11`, so **the open window of that class is already dead** (Corollary).

In an open-alive class, the live points therefore have ages in {0, 1, 2}, fixed by the last three letters of the current greedy block:
- age 0 if the last letter is `1`
- age 1 if the last two are `10`
- age 2 if the last three are `101`

That count is `alpha(s)`, with s the position in the current block. (`11` is impossible, so ages 0 and 1 never coexist.)

When the window dies, it dies at a 1 where g has 0. That letter also gives birth (age 0). The surviving older points must read `U[r] = 1`:
- The age-0 point needs `U[0] = 0`, so it dies.
- The age-1 point (pattern `10`) survives as age 2, giving the state {0, 2}. That is `beta2`, which needs `g_{s+1} = 0`.
- The age-2 point (pattern `101`) survives as age 3, giving {0, 3}. That is `beta3`, and `g_{s+1} = 0` is automatic after a 1.

Next step, {0, 2} needs `U[0] = 0` and `U[2] = 1` at once, and {0, 3} needs `U[0] = 0` and `U[3] = 1` at once. Impossible, so each double state lives exactly one step. After that the class holds a single point forever, which adds nothing to the deficit.

### The formula (PROVED)

`Deficit(n)` = Σ over classes of (open indicator + #points − closed indicator). That is:
- Σ over open-alive classes of `alpha(s)`, plus
- Σ over dead classes with two points of 1.

Both are sums over open words of a function of the last-block position s (the dead pair is read off the open word one step earlier). The renewal operator R strips the block structure. In generating functions, the sum is `F(z)/(1 - D(z))` and R multiplies by `1 - D(z)`. So:

**y(n) = alpha(n) + beta2(n-1) + beta3(n-1).** PROVED. It matches the automaton with 0 mismatches on 0..1500, and the per-word brute force with 0 disagreements for n ≤ 14.

### Boundedness (PROVED)

- `alpha ≤ 2`, because `[l_s = 1]` and `[10]` are exclusive, and `[101]` forces `l_s = 1`.
- `beta2(n-1)` and `beta3(n-1)` are exclusive, because they need `l_{n-1} = 0` and `l_{n-1} = 1` respectively.
- If `beta3(n-1) = 1`: then `l_{n-1} = 1`, so `l_n = 0` (no 11), so `alpha(n) = 1` and `y = 2`.
- If `beta2(n-1) = 1`: then `l_n = g_n = 0` and `l_{n-1} = 0`, so `alpha(n) = 0` and `y = 1`.
- Otherwise `y = alpha ≤ 2`.

**Hence y(n) ∈ {0, 1, 2} for all n ≥ 0.** Since `x = n + 1 - y`, we also get `inc(m) ∈ {0, 1, 2}` for all m, which is exactly 360's open condition, discharged.

### Your 0/2 bookkeeping

This is exactly right as a telescoping fact: `#0s − #2s` on `1..m` equals `y(m)`. On m = 1..50, the zeros are at m = 1, 3, 9, 17, 27, 34, 39, 46 (8 of them) and the twos at 5, 6, 19, 20, 30, 37, 42 (7 of them).

The 8th two does *not* land right after 50: `inc(51) = 1`. The books stay open with `y(50) = y(51) = 1`, one unpaid zero carried. It gets repaid at the next return of y to 0. The real rule is stronger than "paid back eventually": the debt can never exceed 2.

`y` lives at 0 about 42% of the time, at 1 about 54%, and at 2 about 4% (MEASURED to n = 100000). The formula gives y(0..500) in 0.002 s and y(0..100000) in 4.6 s, with no enumeration at all.

## E2: certified constants (PROVED, exact arithmetic)

- `c_open = 1/((1 - z) z D'(z))` at `z = 2/3`. Truncate at 420 terms; the tail is bounded with `0 ≤ g_j ≤ 1`.
- `c_closed = c_open · (3 − Y(2/3)/3)`, with `Y(z) = Σ y(n) zⁿ`. The tail is bounded with `0 ≤ y ≤ 2`, which is now PROVED, not assumed.
- The exact-rational box for c_closed has width 1.67e−71; for c_open, 7.5e−72. The `mpmath.iv` box (separate code path, 90-digit intervals) gives identical first 70 decimals for both.
- Sanity: `Σ_{j ≤ 420} g_j (2/3)^j = 1 − 2.06e−75`, the greedy expansion of 1.
- S_closed rebuilt from the formula for y through the renewal equals 360 for every n ≤ 50, including `2205649498`.

## Controls

| control | result | verdict |
|---|---|---|
| c_open recovered by the same summator | 1.551045188447698091739885…, matches 360 and extends it to 70 digits | pass |
| `S_closed ≥ S_open`, and the gap equals point-only classes | True, n ≤ 300 | pass |
| H4 exact-half per-word cross-check: every word up to length 14, exact rational interval lists, closed and half-open endpoints | 0 disagreements; brute counts equal 360's for n ≤ 14 | pass |
| **Lethal C2a**: points read g (the naive "u* is the class word") | 48 of 51 S_closed levels wrong; S_open untouched | kills, as it must |
| **Lethal C2b**: points read the complement of U | 48 wrong | kills |
| **Lethal C2c**: formula with a term removed | drop beta2: 55 mismatches; drop beta3: 5; alpha only: 60 (on 0..300) | each term carries weight |
| `mpmath.iv` enclosure of c_closed | agrees with the rational box to 70 decimals | pass |
| `blindspot_harness.py --selftest` | SELFTEST PASSED | pass |
| `universal_seam.py --verify` | VERIFY PASSED: 45 of 45 | pass |
| Measured structure checks (C4) | max point age in open-alive classes = 2; multi-point dead states exactly {(0, 2), (0, 3)} (n < 300) | agrees with proof |

## Audit 269

| bucket | what lands there |
|---|---|
| A local/meta | Everything. The whole result is a three-letter local readout of one deterministic word. The structural lemmas (no `11`, block decomposition, universal word, one-step double states) are local facts about single steps. |
| B heights/size | b, f and d sizes enter only as "dyadic, never 1/3" and "gap parity". No growth bounds are needed. |
| C statistics | Only the frequencies 0.42/0.54/0.04 (MEASURED, descriptive). Nothing rests on them. |
| D finite window | None. The 420-term truncation is closed by PROVED tails. |
| Closure axis | Closed vs open endpoint: the left endpoint 0 hitting frac 1/2 is the entire difference, and it is handled exactly. |
| Empty cell | No CONDITIONAL left on c_closed. |

## Status ledger

| claim | tag |
|---|---|
| Open words = greedy blocks; `S_open` renewal | PROVED |
| No `11` in g, and none in open words | PROVED |
| Every point reads the universal word `U = g XOR parity(d)`; its own carries are g | PROVED |
| Live point ages ≤ 2 in open-alive classes; double dead states {0, 2}, {0, 3} last one step | PROVED |
| `y(n) = alpha(n) + beta2(n-1) + beta3(n-1)` | PROVED (+ 0 mismatches to 1500, H4 to 14) |
| `y(n) ∈ {0, 1, 2}`, hence `inc(m) ∈ {0, 1, 2}` for all m | PROVED |
| c_closed to 70 decimals | PROVED (exact rationals + independent interval check) |
| Value frequencies of y | MEASURED |
| Exact limiting frequencies of y (pattern densities of g) | OPEN |

## Standing benchmarks (half tube, base 3/2)

- c_open = 1.5510451884476980917398850568327420638330696181178858210882586373804522… (PROVED, 70 dp)
- c_closed = 3.4591830565470626238955725952317445865307756763717119273187865211407961… (**upgraded CONDITIONAL → PROVED**, 70 dp)
- ratio = 2.2302271283334100994575157126805814290616406947320103908… (PROVED)
- `S_closed(50) = 2205649498` (COMPUTER-ASSISTED, now also reproduced by the formula)

## What I'd weld next

1. **The ratio as a pure word constant.** `3 − Y(2/3)/3` is a fixed linear readout of g's 3-letter windows. Write `Y(2/3)` as sums of `g_s g_{s+2}`-type correlations of the greedy digits, and see if the closed/open ratio reduces to three numbers that only g knows.
2. **Other tube widths.** The machine here (window + universal point word + "no 11") should transfer to `[0, w]` for other w. The interesting question is where the no-`11` lemma fails, because that is where y could become unbounded. That would be a phase boundary between "closed costs a constant factor" and "closed costs a growing factor."
3. **Other ratios p/q.** The same build with the multiplier 3/2 swapped out. U becomes a different universal word, and the boundedness proof lives or dies on how fast U forces the window to die.

## Files

- `scripts/words392.py`: greedy word, universal point word, exact automaton
- `scripts/cclosed392.py`: E1/E2, counts, formula check, certified enclosures → `raw/E1_E2_cclosed.txt`
- `scripts/ctrl392.py`: monotonicity, lethal controls, interval cross-check → `raw/CTRL.txt`
- `scripts/h4_392.py`: per-word exact-half brute force → `raw/CTRL_H4.txt`
- `scripts/stats392.py`: fast y, frequencies, 0/2 bookkeeping → `raw/E1_stats.txt`
- `raw/CTRL_harness_selftest.txt`, `raw/CTRL_seam.txt`
