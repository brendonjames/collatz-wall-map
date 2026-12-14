# Build 364: The radical-height oracle stress test

Folder: `radheight364/`. Scripts in `scripts/`, raw outputs in `raw/`.

Throughout, the **radical-height inequality** is the oracle the brief grants for free, `RH-Strong`:

  for coprime positive A + B = C,  C ≤ K_ε · rad(ABC)^(1+ε).

Its **quality** is q(A, B, C) = log C / log rad(ABC). The oracle says q ≤ 1 + ε, up to finitely many exceptions for each ε.

---

## The short version

**What the oracle kills (CONDITIONAL on the oracle).** It kills exactly the slices where the radical is *frozen* while the height grows.
- **R = 1 / co-weight 0:** 2^(n+1) + 1 = 3^D. Here rad(ABC) = 6 for every n, so 3^D ≤ K_ε·6^(1+ε). Done, in three lines.
- **Any fixed gap:** 2ʲ − 3ᵇ = d gives rad ≤ 6·rad(d). For d = 5 that is 30, which kills everything past 32 − 27.

**What it can't touch (PROVED mechanism, COMPUTER-ASSISTED census).** As soon as two exponents grow independently, the radical carries a whole free number with it, and q falls back to ≈ 1 or below.
- **Weight-2, both gaps growing.** 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ reduces to 1 + 2ᵐ = 3ᵃ(1 + 3ᶜ)/2ⁱ. The radical of 1 + 2ᵐ is all of 1 + 2ᵐ except a square part I bound by hand. So q → 1 and the oracle is blind. Your "surprise" is real.
- **Four terms with two growing gaps:** q = 0.34 to 0.45 on 40 random identities. Not even close to 1.
- **#406 splits of 2ⁿ:** all three splits, n ≤ 250, 730 numbers fully factored. Every split drifts to q → 1:
  - Split 1, 1 + (2ⁿ − 1): max 1.137;
  - Split 2, the 3-adic cut: max 1.276;
  - Split 3, top overshoot: max 1.273.
  - The excess above 1 is a square part worth O(log n) bits against n bits of height, so it dies like 1/n.
- **Being in C₃ adds no pressure.** M_k = 3ᵏ + 1 (digits 1 0…0 1) has q < 1 at every prime k I could factor (34 of 39, max 0.998). It is PROVED that q ≤ 1 there whenever 3ᵏ + 1 has no repeated odd prime.

**Trajectories (MEASURED, with an exact ceiling formula).** Every finite prefix of a relay is a genuine identity p^U z₀ + C_t = q^K z_t. The radical keeps roughly C_t·z_t, so q → 1/(2 − (K log q)/(U log p)):

| orbit | ceiling (formula) | measured, late prefixes |
|---|---|---|
| C2 eternal (3, 2), u₀ = 3 (lives forever) | **0.7304** | **0.737** (t = 81–100, all factored) |
| 5x+1 divergent seed 7 | 0.843 (K/t = 1.89) | **0.833** (94/100 factored) |
| 3x+1 champion x₀ = 12,235,060,455 | none (descends) | 0.836 (119/120 factored) |
| B₃,₂ weight-48 champion (78 steps) | **0.9491** (asymptotic) | 0.636 (the 227-bit seed still dominates at t = 78) |
| B₃,₂ steered slice 2⁶² − 9 | 0.9491 | 0.598 |
| 5x+1 cycle 13 (laps) | = 1 | 125 + 3 = 128 at **1.427**, then the laps settle near 1 |

**The meta-theorem (PROVED, and it really is three lines).** If the oracle is true, it holds on *every* true identity. The C2 orbit of 3 and the 5x+1 orbit of 7 are true identities at every step. So no true inequality on triples can ever be what forbids an orbit from going on forever. To bite, an orbit would have to push q above 1 + ε forever, which means z₀·C_t·z_t collapsing onto powerful numbers. On every orbit above, the radical keeps 45–80% of the full product's logarithm.

---

## P0. Positive controls: where the oracle wins (`raw/P0.txt`)

### P0.1a R = 1 closes in three lines (PROVED given the oracle; CONDITIONAL)

1. 2^(n+1) + 1 = 3^D is the coprime triple A = 1, B = 2^(n+1), C = 3^D.
2. rad(ABC) = rad(2·3) = 6, whatever n is.
3. The oracle gives 3^D ≤ K_ε·6^(1+ε), so D is bounded.

A fake solution at D would have quality D·log 3/log 6, which is 6.1 at D = 10 and 613 at D = 1000. The true solutions below 2⁴⁰⁰⁰ are 2 + 1 = 3 and 8 + 1 = 9, nothing else.

### P0.1b Fixed gaps (CONDITIONAL)

2ʲ − 3ᵇ = d, rewritten as d + 3ᵇ = 2ʲ, has rad ≤ 6·rad(d). For d = 5 that is rad = 30, so the oracle bounds j. The solutions with j < 3000 are exactly 8 − 3 and 32 − 27, the same anchor Build 320 used. This is the "fixed-gap" contrast in the seam spec's Theorem 4. Heights close a fixed gap; the oracle is just a heavier hammer for the same nail.

### P0.1c The surprise: weight 2 with both gaps growing slips through (PROVED)

**The reduction.** Take 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ with i < j and a < b. Factor it as 2ⁱ(1 + 2ᵐ) = 3ᵃ(1 + 3ᶜ). Both sides split into coprime pieces:
- 2ⁱ is the 2-part of 1 + 3ᶜ, which is 2 (c even) or 4 (c odd). So i ≤ 2.
- 3ᵃ is the 3-part of 1 + 2ᵐ, which is 1 + v₃(m) for odd m, and 0 for even m.

So the identity is 1 + 2ᵐ = C with C = 3ᵃ·(1 + 3ᶜ)/2ⁱ. Its natural triple is (1, 2ᵐ, 1 + 2ᵐ).

**Its quality tends to 1 (PROVED, up to "base-level squares").** Lifting by hand works for any odd prime r. If r divides 2^d + 1 or 2^d − 1, write y = 2^d ≡ ±1 mod r. Then (y^r ∓ 1)/(y ∓ 1) ≡ r mod r², so each extra factor r in the exponent adds exactly one r. A multiplier prime to r adds none, since the cofactor is ≡ (multiplier) mod r.

So the square part of 1 + 2ᵐ is at most (the part of m made of such r) × W(m), where W collects primes already squared at the base level, like 5² | 2¹⁰ + 1. Hence

  log(1 + 2ᵐ) − log rad(1 + 2ᵐ) ≤ log m + log W(m),

and q = 1 + O((log m + log W)/m).

**Measured** (m ≤ 120, all factored): the max is q = 1.3176 at m = 9 (513 = 3³·19). Everything past m = 30 is below 1.08. Examples: m = 27 gives 1.16 and m = 81 gives 1.07, both because of 3^(1+v₃(m)). Above 1, but sliding down to 1. **So the oracle with any ε > 0 does not close weight 2.** It is closed by the valuation pin instead (Build 320's i ∈ {1, 2} and its own anchor relay). Height alone doesn't do it.

### P0.1d Four terms with two growing gaps: q ≈ 0.4 (MEASURED)

Take any 5-term identity X = 3^a₁(1 + 3ˣ + 3ʸ) + 2ⁱ(1 + 2ᵐ), grouped as A + B = C with A = 2ⁱ(1 + 2ᵐ) and B = 3^a₁(1 + 3ˣ + 3ʸ), then divided by the gcd. Now *both* A and B bring a full-size radical along, so rad(ABC) is about A·B·C, roughly C². On 40 random identities (sizes up to 2⁸⁰ and 3⁸⁰), all factored: **q ranges 0.342 to 0.450, mean 0.393.** Once two gaps grow, the oracle is not just blind. It is off by a factor of 2 in the exponent.

---

## E1. Every natural split of a #406 equation (`raw/E1_*.txt`, `.json`)

A #406 solution 2ⁿ = 1 + 3^e₁ + … + 3^e_(w−1) can be cut into a coprime triple three ways. The census runs all n ≤ 250 (not just solutions: the point is that 2ⁿ itself gives the oracle nothing to hold).

| split | triple | rad | factored | max q | q > 1 at | mean q (n ≥ 20) |
|---|---|---|---|---|---|---|
| 1: bottom 1 | 1 + (2ⁿ − 1) = 2ⁿ | 2·rad(2ⁿ − 1) | 245 / 250 | **1.137** (n = 18) | only n with a lifted square (6, 20, 21, 136, 155 …) | **0.997** |
| 2: 3-adic cut k = ⌊D/2⌋ | P_k + 3ᵏS_k = 2ⁿ, ÷ gcd | 6·rad(P_k)·rad(S_k) | 249 / 249 | **1.276** (n = 22) | about half of all n | **1.009** |
| 3: top overshoot | 3^(D−1) + R_n = 2ⁿ | 6·rad(R_n) | 236 / 250 | **1.273** (n = 8) | scattered | **0.991** |

**Split 1, PROVED structure.** By the lifting rule above, the square part of 2ⁿ − 1 is at most n_odd·W(n), where W(n) is the base-level squares (none known except at primes like 1093 and 3511 in general). So

  q₁(n) ≤ n log 2 / (n log 2 − log n − log W(n) + log 2).

It exceeds 1 only by O(log n / n), unless W(n) is exponentially large.
- For n = 2ᵏ: 2ⁿ − 1 is a product of numbers 2^(2^j) + 1. No odd prime divides n, so the square part is exactly W(n).
- For n = p prime: every prime factor of 2ᵖ − 1 has 2-order p and cannot be p itself, so again the square part is just W(n).

Every measured q > 1 case is an n where a prime r divides n and also has 2-order dividing n, so r² sneaks in by lifting: 3 for 6 | n, 5 for 20 | n, 7 for 21 | n, 17 for 136 | n, 31 for 155 | n. For n ≥ 200 the range is 0.995–1.022.

**Split 2 runs slightly hot (MEASURED, explained).** P_k is a uniform residue below 3ᵏ, so log(P_k/3ᵏ) averages −1. On top of that, P_k shares a power of 2 with 2ⁿ that gets divided out. So rad(ABC) ≈ 6·2ⁿ·(P_k/3ᵏ)/(2-part), and q − 1 ≈ (1 − log 6 + …)/(n log 2) fluctuates around +O(1/n). Mean 1.009 at n ≥ 20. For n ≥ 200 the range is 0.989–1.045. Still q → 1.

**Split 3 is the cleanest.** R_n is odd and prime to 3, so gcd = 1 automatically, as you said. R_n behaves like a random odd number, and q₃ hugs 1 from both sides. Mean 0.991. For n ≥ 200 the range is 0.991–1.020.

**The C₃ family with q ≤ 1 (PROVED, given no repeated odd prime; verified).** M_k = 3ᵏ + 1 is in C₃ (digits 1 0…0 1). Take k = p prime, p ≥ 5.
- Any prime r | 3ᵖ + 1 has 3-order dividing 2p, and r ≠ p because 3ᵖ + 1 ≡ 4 mod p. So no lifting occurs, and the only forced square is 4.
- Then rad(3ᵖ + 1) = (3ᵖ + 1)/2 / W, and rad(ABC) = 3·rad ≥ (3/2)(3ᵖ + 1)/W.
- So **q ≤ 1 iff W = 1.**
- All 34 factored primes p ≤ 180 have W = 1: q < 1 at every one, max 0.998.
- Over all k ≤ 180 (167 factored), q > 1 only at k ∈ {10, 21, 30, 50, …}, all non-prime with lifted squares, max 1.072.

Being a {0,1}-trit number puts no upward pressure on quality.

---

## E2. Trajectories (`raw/E2_*.txt`, `.json`)

### E2.0 The identity and its gcd (PROVED)

For a relay z ↦ (p z + h)/q^(k), unrolling t steps gives the exact identity

  p^U z₀ + C_t = q^K z_t,  C_(t+1) = p·C_t + h·q^(K_t),

which is asserted at every step (0 failures). The gcd g_t is not always 1. On the B₃,₂ champion it was 9 at t = 20, and on the 5x+1 cycle it is 13 every lap (the cycle value itself). Every triple is divided by its gcd before measuring.

### E2.1 The ceiling formula (HEURISTIC, with each step exact)

- A = p^U z₀ has radical p·rad(z₀), which is tiny.
- C' = q^K z_t has radical about z_t.
- C_t has radical about C_t ≈ p^U z₀.

So for fixed z₀ and t → ∞, if C_t and z_t are "squarefree-like",

  q_traj → log(p^U) / log(p^U · p^U/q^K) = 1 / (2 − (K log q)/(U log p)).

The only HEURISTIC step is that squarefree-like assumption. The algebra is exact.

| relay | K/U | ceiling | ×6 (curve discriminant over conductor, for 366/367) |
|---|---|---|---|
| C2 (3, 2) | 1 | **0.730423** | 4.382536 |
| B₃,₂ (9, 8) | 1 | **0.949122** | 5.694732 |
| B₅ (5, 4) | 1 | 0.878235 | 5.269412 |
| 5x+1 seed 7 | 1.89 measured | 0.843 | — |

Every expansive relay has log p/log(p²/q) < 1, because p²/q > p exactly when p > q. **The ceiling is below 1 for every expansive relay, B₃,₂ included.** It gets closest at 0.949, because 9/8 is so close to 1.

### E2.2 Measured

| orbit | prefixes factored | q_traj, late | max over all t |
|---|---|---|---|
| C2, u₀ = 3 (3 → 5 → 7 → 11 → 17 → 25 → 37 …) | 100 / 100 | 0.737 (t = 81–100), 0.7385 at t = 100 | 0.929 (t ≤ 5) |
| 5x+1, x₀ = 7 | 94 / 100 | 0.833 | 0.876 |
| 3x+1, x₀ = 12,235,060,455 | 119 / 120 | 0.836 | 0.849 |
| B₃,₂ weight-48 record (z₀ 227 bits, 78 steps) | 52 / 78 | 0.636 | 0.665 |
| B₃,₂ steered 2⁶² − 9 (m = 20) | 22 / 22 | 0.598 | 0.660 |
| 5x+1 cycle 13 | 30 / 30 | 0.89 (laps hover at 0.98–1.04) | **1.4266** (125 + 3 = 128) |
| 3x+1 weight-11 cone seed (519 bits) | — | not measured: the seed does not factor in 100 s | — |

Reading it:
- **C2 lands on its ceiling:** 0.737 against 0.7304, with the gap shrinking. This is an orbit that never dies, scoring far below 1.
- **5x+1 seed 7 matches its model:** 0.833 against 0.843. That is the divergent control, also far below 1.
- **B₃,₂ sits far *under* its ceiling at 78 steps.** Its 227-bit seed is still most of the height. With z₀ dominating, q ≈ (t log 9 + log z₀)/(2 log z₀ + …) ≈ 1/2. It climbs toward 0.949 only once 9ᵗ outgrows z₀.
- **The cycle is the only q > 1 entry.** 13 runs 3 odd steps and 7 halvings, giving 125·13 + 39 = 128·13, which is 125 + 3 = 128 after the gcd. rad = 30, q = 1.4266. A periodic orbit freezes A's and C's radicals to rad(5) and rad(2), exactly like the fixed-gap slices. That is why cycles live at q ≥ 1 and growing orbits at q < 1.

### E2.3 Truth immunity (PROVED)

**Theorem.** Let I be any inequality on coprime positive triples A + B = C that is *true*: the radical-height inequality with any constants, its effective forms, the curve discriminant-conductor bound on Y² = X(X − A)(X + B), anything.
1. Every finite prefix of every integer relay gives a true identity A_t + B_t = C_t (E2.0).
2. So I holds at every prefix of the C2 orbit of 3 and the 5x+1 orbit of 7, which are known to run forever (C2 by construction; 5x+1 seed 7 numerically divergent).
3. So I cannot, by itself, forbid a 3x+1 or B₃,₂ orbit from running forever. A proof that uses only I would apply word for word to C2. ∎

**The only escape.** I could still bite if a hypothetical runaway orbit were *forced* to have q_traj > 1 + ε along a whole sequence of t. By E2.1 that needs rad(z₀·C_t·z_t) to be much smaller than C_t, meaning z_t and C_t collapsing together onto powerful numbers. On every orbit above, log rad/log(ABC) stays between 0.35 and 0.81, nowhere near that collapse. And nothing in the dynamics pushes toward squares: the relay steps are affine maps with coefficients prime to everything but 2, 3, 5.

---

## Controls

| control | expectation | result |
|---|---|---|
| R = 1 (2^(n+1) + 1 = 3^D) | the oracle kills it | rad = 6 constant; only 3 and 9 ✓ (P0.1a) |
| fixed gap 2ʲ − 3ᵇ = 5 | the oracle kills it | rad = 30; only 8 − 3, 32 − 27 ✓ |
| C1, base 4: 4ᵐ is in C₄ for all m, infinitely many true solutions | the oracle must allow them | 1 + (4ᵐ − 1) = 4ᵐ is Split 1 at n = 2m: q → 1 ✓ |
| C2 eternal u₀ = 3 | lives forever, so q stays ≤ 1 + ε | 0.737 ✓ |
| 5x+1 divergent seed 7 | q < 1 | 0.833 ✓ |
| 5x+1 cycle 13 | a lap identity with frozen radicals | 125 + 3 = 128, q = 1.4266 ✓ |
| B₃,₂ steered slice 2^(3m+2) − 9 | q < 1 | 0.598 at m = 20 ✓ |
| identity assertion p^U z₀ + C_t = q^K z_t at every step | exact | 0 failures ✓ |
| `blindspot_harness.py --selftest` | passes | SELFTEST PASSED (`raw/CTRL_harness_selftest.txt`) ✓ |

The 5x+1 cycle 17 was not run separately. Its lap identity has the same frozen-radical shape as 13's.

## Audit 269 placement

| bucket | items |
|---|---|
| **A** (proved, every exponent) | the three-line R = 1 closure *given the oracle*; the lifting bound on the square parts of 2ᵐ ± 1; the weight-2 reduction; the C₃ family's q ≤ 1 ⟺ W = 1; the ceiling algebra; truth immunity |
| **B** (finite certificate) | none new |
| **C** (measured) | the split census to n = 250; trajectory qualities |
| **Conditional** | everything the oracle "kills": R = 1, fixed gaps |
| **Open** | the base-level square parts W(n) (whether a prime squared ever divides 2ᵈ − 1 or 3ᵈ + 1 on a large scale): irrelevant to the conclusion, since even huge W only helps the oracle on very special n |

## Status ledger

| claim | tag |
|---|---|
| The oracle closes R = 1 and every fixed gap | CONDITIONAL (on the oracle) |
| Weight 2 with both gaps growing has q = 1 + O(log m/m) | PROVED (lifting) + COMPUTER-ASSISTED (m ≤ 120) |
| Four terms, two growing gaps: q ≈ 0.39 | MEASURED |
| #406 splits 1, 2, 3 for n ≤ 250: q → 1, max 1.137 / 1.276 / 1.273 | COMPUTER-ASSISTED (exact factorizations) |
| M_p = 3ᵖ + 1: q ≤ 1 ⟺ no repeated odd prime; true for every factored prime p ≤ 180 | PROVED + COMPUTER-ASSISTED |
| Ceiling 1/(2 − K log q/(U log p)); < 1 for every expansive relay | algebra PROVED; the limit is HEURISTIC (squarefree-like) |
| C2 0.737, 5x+1 0.833, 3x+1 champion 0.836, B₃,₂ 0.636 / 0.598, cycle lap 1.4266 | MEASURED |
| Truth immunity of integer orbits | PROVED |

## Files

- Scripts: `radlib364.py` (exact radicals with a time budget), `p0_364.py`, `e1_364.py` (`split1`, `split2`, `split3`, `family`), `e2_364.py` (orbits `c2_u3`, `c5x1_7`, `c5x1_cycle13`, `c3x1_champ`, `b32_champ`, `b32_steered`; `c3x1_w11` defined but its seed doesn't factor).
- Raw: `P0.txt`, `E1_split1/2/3.txt` + `.json`, `E1_family.txt` + `.json`, `E2_<orbit>.txt` + `.json`, `CTRL_harness_selftest.txt`.
