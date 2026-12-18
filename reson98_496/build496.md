# Build 496: reson98_496, three mirror machines, one free dial each, and the near-integer trigger put on trial

**Read-only deps:** `parkfree467/` (the tank DFS rule and its raw tables, used for regression), `tankdisp435/`, `gapblock430/` (the B₅ map T(4a + r) = 5a + r + 1 and its mirror), `reposync411/`, `harness294/`.

## The short version

1. **7/4 gets its mirror machine, and it is forced (PROVED).** Write the 7/4 map as T(4a + r) = 7a + f(r) with letters r ∈ {1, 3}. Ask it to keep B₅'s two negative fixed points, −3 and −1. That pins f = (4, 6), i.e. T(4a + r) = 7a + r + 3, and then the mirror z ↦ −4 − z comes for free. It commutes with T and swaps the letters. The B₅-style shift f(r) = r + 1 on 7/4 has no letter-swapping mirror at all (checked for every c ≡ 0 mod 4 in [−400, 400]).
2. **One law for all three machines (PROVED, then checked to B = 36).** Every machine here has the same skeleton: a mirror φ(z) = c − z, two negative fixed points that the mirror swaps, generic tapes paired as m ↔ q^B + c − m with tanks C ↔ p^B + c − C, and the two constant tapes as the only edge tapes, with tanks p^B + e. Squeeze that through mod 4 and you get, with h = 2^(B−2):

   | machine | box | (n₀, n₁, n₂, n₃) − h | free channel |
   |---|---|---|---|
   | 9/8 (c = −14) | every B ≥ 2 | (x + 1, −x, −x, x − 1) | (+, −, −, +) |
   | 5/4 (c = −4) | every B ≥ 2 | (y + 1, y, −y, −y − 1) | (+, +, −, −) |
   | 7/4 (c = −4) | B even | (y + 1, y, −y, −y − 1) | (+, +, −, −) |
   | 7/4 (c = −4) | **B odd** | (y + 1, −y − 1, −y, y) | (+, −, −, +) |

   The 7/4 law **flips its shape with the parity of B**, because 7^B ≡ (−1)^B mod 4 decides whether the mirror pairs residues 0↔1, 2↔3 or 0↔3, 1↔2. Each machine and box has exactly **one free dial**. The other two mod-4 channels are pinned by the mirror.
3. **The minus-one law is universal here (PROVED).** All three machines have exactly **2^(B−1) − 1 odd tanks** at every B ≥ 2, not just B₅. The reason is that K = p^B + c is always odd (so every generic pair holds one odd tank), and both edge tanks p^B + e are even.
4. **Yes, and, on the brief's B₅ hunch.** It's right that B₅'s parity channel can only resonate as cancelling prefix splits. But that's true of **every** pinned channel on all three machines, and B₅ still has a free channel, bit 1 of the tank, which can surge globally. Exact counts to B = 36 say it never does. The largest free tilt for B ≥ 11 is |y|/√2^B = 0.12 (B = 14). The cancelling parity splits on B₅ peak at 2.25 coin units (B = 20, prefixes 11 vs 33).
5. **9/8 at B = 25 is still the only global surge on any of the three machines (COMPUTER-ASSISTED, B = 11..36).** Next loudest in a free channel is 7/4 at B = 23 (+0.75·√2^B).
6. **The near-integer trigger does not survive the other two machines (MEASURED).** Rank correlation between the prefix-tilt spread σ_prefix(B) and ‖(p/q)^B‖ runs the *wrong* way on 5/4 (+0.28) and 7/4 (+0.36), and is flat on 9/8 (+0.06). Pooled over 69 boxes it is +0.21, with one-sided p = 0.96. The loudest 5/4 and 7/4 boxes sit near **half-integers**, not integers: (5/4)^22 = 135.525 and (7/4)^28 = 6,383,595.549. The nearest-integer 5/4 box, B = 28 with ‖(5/4)^28‖ = 0.012, is dead quiet (σ = 0.05). What does predict loudness is plain size: on every machine, σ_prefix falls with B (rank −0.58 to −0.63).

Folder: `reson98_496/` (`scripts/`, `raw/`, this file).

---

## P0: the mirror laws, shop version (`scripts/machines496.py`, `scripts/p0_496.py`, `raw/P0_mirror.txt`)

**The machines.** Each one reads the lowest base-q digit d of z (only two letters are legal), drops it, multiplies what's left by p, and adds f(d):

- 9/8: q = 8, letters {3, 7}, f = (4, 9). This is 467's rule.
- 5/4: q = 4, letters {1, 3}, f = (2, 4). This is 430's T(4a + r) = 5a + r + 1.
- 7/4: q = 4, letters {1, 3}, f = (4, 6). This is new: T(4a + r) = 7a + r + 3.

**Why 7/4 must be (4, 6).** A fixed point on letter 1 means 4a + 1 = 7a + f(1). Putting it at −3 (a = −1) gives f(1) = 4. A fixed point on letter 3 at −1 (a = −1) gives f(3) = 6. That's the whole choice.

**The mirror.** For φ(z) = c − z to swap the letters on a q = 4 machine you need c ≡ 0 mod 4. Then c − (4a + r) = 4(c/4 − a − 1) + (4 − r), and asking T(φz) = c − T(z) collapses to one equation:

  f(1) + f(3) = p − c(p − 4)/4.

B₅: 2 + 4 = 5 + 1 ✓ at c = −4. 7/4: 4 + 6 = 7 + 3 ✓ at c = −4. So 7/4 shares B₅'s mirror exactly, and the mirror swaps the two fixed points (−4 − (−3) = −1).

**The pairing** works the same as in 430 and 467:
- **Shift rule.** Adding q^B·j to a start adds p^B·j to the tank.
- **Generic tapes.** A tape with start m ≤ q^B + c − 1 has its mirror tape at start q^B + c − m, with tank p^B + c − C.
- **Edge tapes.** Starts inside (q^B + c, q^B) follow a B-step tape only if they shadow a negative fixed point. On every machine those are exactly the two constant tapes, with tanks p^B + e.

So n_r − n_(K−r) = Σ_e ([r ≡ p^B + e] − [r ≡ e]) mod M, for any modulus M, with K = p^B + c. The mod-4 table above is the M = 4 shadow.

**Checks (all PASS).**
- Commutation and letter swap on every |z| ≤ 20,000.
- Mirror start and mirror tank of every tape, B = 2..14.
- The two edge tapes are exactly the constant tapes.
- The mod-4 law and the general-M law for M = 8, 12, 16, 25, 49 and 81.
- Brute force over every m < q^B (B ≤ 6 for 9/8, B ≤ 9 for 5/4 and 7/4) equals the DFS tape list.
- The odd count is 2^(B−1) − 1 on every machine.

## E1: exact counts and prefix splits to B = 36 (`scripts/tank496.c`, `scripts/e1_496.py`, `raw/E1_*`)

**The engine.** It is 467's DFS with the machine as a parameter. It carries the tank of the minimal start and p^t, forces each next base-q digit of the start from the next letter, and tallies C mod 4 at every depth and per 12-digit prefix. Exact in u128. 2^37 nodes per machine, **230 s each on 4 threads**. On 9/8 it reproduces 467's counts and its full 4,096-prefix table bit for bit for B ≤ 36.

**Three characters of the tank mod 4.** Each prefix gets three tilts:
- par = (+, −, +, −) is the parity of the tank;
- bit1 = (+, +, −, −) is the tank's second bit;
- prod = (+, −, −, +) is their product.

The mirror sends each prefix to its complement (every letter swapped). The **free channel** gives equal tilts on complementary prefixes. The **two pinned channels** give opposite tilts, so globally they cancel except for the two constant prefixes, where the edge tapes sit. This was checked on the whole 4,096-prefix table for every B = 12..36 and every machine, with zero exceptions outside the constant prefixes.

**Free tilts (y_B, or x_B on 9/8), as a fraction of √2^B, selected boxes:**

| B | 14 | 15 | 20 | 22 | 23 | 24 | 25 | 28 | 34 | 35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9/8 | +0.016 | −0.039 | +0.041 | −0.068 | +0.008 | −0.009 | **+4.257** | +0.040 | −0.002 | −0.006 |
| 5/4 | +0.117 | +0.033 | −0.080 | −0.027 | −0.027 | −0.034 | −0.012 | +0.008 | −0.039 | −0.010 |
| 7/4 | −0.031 | +0.403 | +0.004 | −0.019 | **+0.752** | −0.164 | +0.024 | −0.120 | +0.001 | +0.026 |

**Cancelling (hidden) splits by 2-digit prefix,** where H₂ is the largest |prefix tilt| over the coin scale √2^(B−2):
- **9/8, B = 25:** H₂ = 16.5, and it lives in a **pinned** channel. The bit1 tilt by prefix 33, 37, 73, 77 is −47,852, +29,474, −29,474, +47,854. So the surge doesn't only tilt the free dial; it also drives a huge cancelling split in a channel that can't show globally.
- **9/8, B = 35:** 467's hidden resonance is reproduced in the free channel. Halved, it reads −52,433, +51,255, +51,255, −52,433. Small correction to 467's wording: the two sides are 52,433 and 51,255, not ±52,433. Their difference is exactly 2·x₃₅ = −2,356.
- **5/4 (B₅), parity channel:** the largest cancelling split is 2.25 coin units, at B = 20: −1,148 (prefix 11) vs +1,150 (prefix 33). 4-digit splits peak at 2.02, also at B = 20.
- **7/4, parity channel:** the largest cancelling split is 2.88 coin units, at B = 18 (−736, −654, +654, +738).

**Fine ripples that cancel at coarse scale.** The loudest σ at the 12-digit scale on any machine is **5/4 at B = 22, σ = 5.26 coin units**. Yet its 2-digit split is only 0.12. The tilt there is a fine-grained ripple that washes out after 4,096 → 4 merging. The 9/8 boxes B = 18–20 (σ ≈ 3.5–3.8, H₂ ≈ 0.1) are the same kind of thing, and so is 7/4 at B = 28 (σ = 1.89). B = 25 on 9/8 is the only box that is loud at **every** scale.

## E2: the near-integer trigger on trial (`raw/E2_corr.txt`)

For each machine and each B = 14..36, I took:
- σ_prefix(B): the spread of the free-channel tilt over the 4,096 twelve-digit prefixes, in coin units. I also took the pinned channels, and H₂.
- ‖(p/q)^B‖: the exact distance to the nearest integer, and to the nearest a/k with k ≤ 4.

I then ran Spearman rank correlation against a seeded 20,000-shuffle permutation test, one-sided (a real trigger means *small* distance goes with *big* σ, so negative rho).

| machine | σ_even vs ‖·‖ to ℤ | p (one-sided) | σ_even vs ‖·‖ to a/k | σ_even vs B (size control) |
|---|---|---|---|---|
| 9/8 | +0.059 | 0.61 | −0.141 (p = 0.26) | −0.580 |
| 5/4 | +0.280 | 0.90 | +0.146 (p = 0.75) | −0.623 |
| 7/4 | +0.358 | 0.95 | +0.018 (p = 0.54) | −0.630 |
| pooled (69 boxes) | +0.206 | 0.96 | | |

**Reading.**
- On 9/8, B = 25 is the nearest-integer box (‖·‖ = 0.0026) *and* the global surge. But the next nearest boxes, B = 23 (0.014) and B = 28 (0.056), are quiet (σ = 0.15 and 0.10).
- On 5/4, the nearest-integer box is B = 28, (5/4)^28 with ‖·‖ = 0.012, and it is the quietest kind of box (σ = 0.05, H₂ = 0.09). The loud ones are near half-integers or quarter points: B = 22 at 135.525, B = 16 at 35.527, B = 14 at 22.737, B = 20 at 86.736.
- On 7/4, the nearest-integer box is B = 19 (‖·‖ = 0.061), and it is quiet (σ = 0.10). The loud ones are B = 28 (frac 0.549), B = 17 (0.878) and B = 22 (0.596).
- What every machine agrees on is **size**: loudness falls with B, with medians around 0.5–0.66 for B ≤ 24 and 0.10–0.15 for B ≥ 25.

**Verdict.** As a *law*, "(p/q)^B near an integer triggers the carry tank" has no support beyond the single 9/8 B = 25 event (MEASURED). As a *one-off*, B = 25 is still special: it's loud at every scale, and it's the only global surge in 78 boxes (B = 11..36) over three machines. So the coincidence stays on the books as HEURISTIC with one witness. "Yes, and" for the next swing: the half-integer clustering on 5/4 is four boxes out of 23. It is suggestive, I didn't pre-register it, and it would need its own test.

## Controls

- **Regression:** the 9/8 counts and the 4,096-prefix table for B ≤ 36 equal 467's raw bit for bit.
- **Independent engine:** a Python forced-digit DFS (`machines496.py`) equals the C engine's counts on all three machines for B = 2..14, and its prefix tables for B = 12..14.
- **Brute force:** every m < q^B for small B equals the DFS tape list.
- **Lethal control (no mirror):** the 7/4 map with f = (2, 6) breaks the closed form on 7 out of 7 boxes, B = 6..12. The B₅-style shift f = r + 1 on 7/4 has no letter-swapping mirror.
- **Lethal control (channels):** the complement symmetry of the prefix tilts fails nowhere except the two constant prefixes. A wrong channel assignment would fail everywhere.
- `scripts/verify496.py` gives **13/13 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| 7/4 map T(4a + r) = 7a + r + 3 is forced by the fixed points −3, −1, and has the mirror −4 − z | PROVED (+ checked on \|z\| ≤ 20,000) |
| Mod-4 laws for 9/8, 5/4, 7/4 (7/4 alternates with B parity); general-M mirror law | PROVED (+ every tape B ≤ 14; counts B ≤ 36) |
| Odd-tank count 2^(B−1) − 1 on all three machines | PROVED (+ B ≤ 36) |
| Pinned channels can only resonate as cancelling prefix splits; free channel symmetric on complementary prefixes | PROVED (+ every prefix, B = 12..36) |
| Exact counts and 12-digit prefix tables for all three machines, B ≤ 36 | COMPUTER-ASSISTED |
| 9/8 B = 25 is the only global surge (> √2^B) on any machine, B = 11..36 | COMPUTER-ASSISTED |
| 9/8 B = 25 also drives a 16.5-coin cancelling split in the pinned bit1 channel | COMPUTER-ASSISTED |
| B₅ parity splits peak at 2.25 coin units (B = 20); 7/4 at 2.88 (B = 18) | COMPUTER-ASSISTED |
| σ_prefix does not track ‖(p/q)^B‖ on any machine; it tracks B | MEASURED |
| B = 25's near-integer coincidence as a cause | HEURISTIC (one witness) |
| Loud B₅ boxes cluster near half- and quarter-points | HEURISTIC (post hoc, 4 boxes) |
| A polynomial-time formula for the free tilt | OPEN |

## Files

- `scripts/machines496.py`: the three machines and the exact Python tape engine.
- `scripts/p0_496.py`: the mirror proofs' checks.
- `scripts/tank496.c`: the parametrized u128 counter (`gcc -O3 -fopenmp`).
- `scripts/e1_496.py`: the tilt analysis and the E2 correlation.
- `scripts/verify496.py`: the verifier.
- `raw/P0_mirror.txt`, `raw/E1_m{98,54,74}_counts.txt`, `raw/E1_m{98,54,74}_prefix.bin`, `raw/E1_tilts.txt`, `raw/E1_hidden.txt`, `raw/E2_corr.txt`, `raw/E1_summary.json`, `raw/E1_times.txt`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.
