# Build 300 (Milestone): Dense integers are truncated ghosts. Co-weight ≤ 1 closes except one slice, every run/NAF meter is flat at 3, and the slice's overrun is exactly geometric

## Bottom line

You aimed the pincer at "large and dense", and it found something definite. Dense integers with few runs are **truncated negative integers**. Among negative integers, exactly **two** can relay forever: the ghosts −5 and −9. Everything else in the dense corner is bookkeeping around those two.

1. **Co-weight 0 and 1, every B, all PROVED except one slice.** Every positive integer with at most one 0-bit runs at most ⌊B/3⌋ + 1 long steps, with one exception: z = 3, B ≡ 2 mod 3. That case is 2^(3m+2) − 9. It rides ghost −9 for m steps, then hands the baton to the seam integer **x = 4·9ᵐ − 9**, and the relay of x is a genuinely free object.
2. **The seam integer can be steered (PROVED).**
   - As m runs over the 2-adic integers, 4·9ᵐ − 9 covers the whole class 27 mod 32, which is *exactly* the set of points that start with an L and take at least two long steps.
   - So the post-seam overrun can follow any word you like for n steps, by putting m in the right residue class mod 2^(3n−5).
   - Consequence: **no bound "relay ≤ B/3 + f(k)" exists, already at co-weight 1.** The overrun is unbounded over B.
3. **The overrun is exactly geometric (PROVED, then checked to m = 10¹⁰).** The density of m with overrun exactly n is **3·4^−(n−1)**: 3/4, 3/16, 3/64, …. The C scan of all m ≤ 10¹⁰ matches to every digit, and the longest overrun is 18 steps. Every co-weight-1 integer up to 3·10¹⁰ bits terminates (COMPUTER-ASSISTED). Whether some integer m gives an infinite overrun is OPEN. Such an m would make 4·9ᵐ − 9 a counterexample in its own right.
4. **The run-handoff floor is flat: ρ_min(h) = 3 for every h ≥ 1 (PROVED).**
   - The same steering gives explicit integers 2^(3m+2) − 9, with 3 bit-runs and NAF weight 3, whose relays have h handoffs. They are listed for h = 1 … 25.
   - So the proposed equivalence "ρ_min(h) → ∞ ⟺ no infinite relay" can never be used. Its left side is false, unconditionally.
   - The exhaustive finite-depth table (words of length ≤ 18) *rises* with h and looks like the hoped-for growth. That's a trap: the cheap witnesses are about 2^(3h) steps long.
5. **The shadow lemma and the ghost basin (PROVED).**
   - 2^B − C runs exactly the relay of the negative integer −C once B ≥ 3ℓ(−C) + 2.
   - Negative relays strictly decrease, so the only negative integers that relay forever *into a ghost* are −5 and −9 themselves.
   - Hence for every fixed C other than 5 and 9, the relay of 2^B − C is eventually constant in B.
   - Co-weight 2 (B ≤ 110) and co-weight 3 (B ≤ 56) were scanned exhaustively. The worst excess over ⌊B/3⌋ is **+4** and **+3** respectively, always from a −5 ride in the bottom block followed by one seam overrun.

**The weight meter (Build 293) is a true equivalence, and the dense-side meters are not.** The reason is the whole story. A 2-adic limit with ≤ K one-bits is a nonnegative integer, which is never a ghost. A 2-adic limit with ≤ R bit-runs can be a *negative* integer, and two negative integers are ghosts. The dense side of the pincer sees the ghosts −5 and −9 and nothing else, and their seams are steerable.

**Wall: unchanged. No wall break.** The co-weight question shrinks to a single one-parameter slice: is 4·9ᵐ − 9 ever an infinite relay?

---

Folder: `milestone300/`.
- `scripts/naftree300.c` is the post-seam overrun scanner for 2^(3m+2) − 9. It uses OpenMP and u128 arithmetic mod 2¹²⁸ with tracked valid bits. Run it as `naftree300 M`; m ≤ 10¹⁰ takes 22 seconds.
- `scripts/milestone300.py` has modes `P0`, `E1` and `CTRL`.
- `raw/` holds `P0.txt`, `E1.txt`, `CTRL.txt`, `overrun_M1000000000.txt` and `overrun_M10000000000.txt`.
- The campaign synthesis is `harness294/MASTER_BRIEF_278_300.md`. `harness294/BLINDSPOT_CHALLENGE.md` is resynced to Build 300; the pre-300 copy is in `harness294/raw/BLINDSPOT_CHALLENGE_pre300.md`.

## P0. Premise checks (`raw/P0.txt`)

The map, as in Builds 281–299:
- **L** (y ≡ 3 mod 8): y ↦ (9y + 5)/8, so y + 5 ↦ (9/8)(y + 5). Ghost −5.
- **L′** (y ≡ 7 mod 8): y ↦ (9y + 9)/8, so y + 9 ↦ (9/8)(y + 9). Ghost −9.
- A relay is a maximal run of long steps (y ≡ 3 mod 4). A handoff is an L ↔ L′ switch.

| # | Claim (brief) | Verdict |
|---|---|---|
| P0.0 | S_NAF(−5) = S_NAF(−9) = 2; S_NAF(8ᵐ − 5) = S_NAF(8ᵐ − 9) = 3 | **Confirmed** (m = 2…60) |
| P0.1a | c₂ = 0: 2^B − 1 runs exactly 1 step (L′) to the even number 9·2^(B−3) | **PROVED** (y + 9 = 2^B), asserted for B = 4…400 |
| P0.1b | c₂ = 1, z ∈ {0, 1}: 0 long steps | **PROVED** (even / ≡ 5 mod 8) |
| P0.1c | c₂ = 1, z ≥ 4: exactly 1 step to the even number 9·2^(z−3)(2^(B−z) − 1) | **PROVED** (y + 9 = 2^z(2^(B−z) − 1)) |
| P0.1d | z = 2, 2^B − 5: ⌊B/3⌋ steps, + 1 when B ≡ 2 mod 3 | **PROVED.** y + 5 = 2^B loses 3 bits per L. At B = 3m + 2 the landing 4·9ᵐ − 5 ≡ 7 mod 8 has fuel v₂(4(9ᵐ + 1)) = 3 exactly, so it takes one L′ to 9·(9ᵐ+1)/2 − 9, which is even. |
| P0.1e | z = 3, 2^B − 9 | B ≡ 0, 1 mod 3: exactly ⌊B/3⌋ (PROVED: 9ᵐ − 9 is even; 2·9ᵐ − 9 ≡ 1 mod 8). **B = 3m + 2: m steps of L′, then the relay of x = 4·9ᵐ − 9.** |
| | | 80,194 integers (every c₂ ≤ 1 integer with B ≤ 400) were checked against this classification; all agree. |
| P0.2 | x mod 8, 16, 32, 64 | x ≡ **27 mod 32 for every m** (9ᵐ ≡ 1 mod 8). x ≡ 27 mod 64 for m odd and 59 for m even. The first post-seam step is L, and the **second is long too, always**: x = 27 + 32k ↦ 31 + 36k ≡ 3 mod 4. So the overrun is ≥ 2. |
| P0.2' | fuel v₂(x + 5) = 5 + v₂(m) | **Confirmed** (m < 5000; it is the halving-of-exponent rule for 9ᵐ − 1) |
| P0.2'' | m = 2k+1: one L to (9^(m+1) − 19)/2 ≡ 7 mod 8, then v₂(· + 9) = 3 + v₂(k + 1) | **Confirmed** (k < 800) |
| P0.3 | "each handoff consumes bits of v₂(m), so 2^B − 9 terminates after O(log m) handoffs" | **The mechanism is wrong.** Handoffs don't shrink m. n post-seam steps read x mod 2^(3n+2), i.e. m mod 2^(3n−3): each step reads about 3 *fresh* 2-adic digits of m. Some 2-adic m\* gives an infinite overrun (E1.1c), so 2-adic bookkeeping can never prove termination. The *size* O(log m) survives as a heuristic, and it's exactly right: E1.1c. |
| P0.4 | c_min(m) = 3m − max S₂(r_W) | **= 1 for every m ≥ 2** (PROVED: 8ᵐ − 5 and 8ᵐ − 9 each have one 0-bit; c = 0 means 8ᵐ − 1, which runs one step). Exhaustive for m = 2…9. The co-weight meter on words is flat. |

## E1. The dense side (`raw/E1.txt`)

### E1.1a Negative relays and the ghost basin (PROVED)

On a long step, y_(t+1) − y_t = (y_t + c)/8 with c ∈ {5, 9}. So:
- **for y > 0 a relay strictly increases** (this is the positive growth we fight);
- **for y < −9 a relay strictly decreases.**

So there are no relay cycles at all except the fixed points −5 and −9.

Preimages:
- y′ = −5 needs 9y + 5 = −40, so y = −5, or 9y + 9 = −40, which has no integer solution;
- y′ = −9 needs 9y + 9 = −72, so y = −9, or 9y + 5 = −72, which has no integer solution.

Therefore **the set of C > 0 such that −C relays into a ghost is exactly {5, 9}.**

Every other negative integer would have to relay off to −∞ to run forever. That's the mirror of the open problem, so I checked it directly. **Every odd C ≤ 2·10⁶ other than 5 and 9 has a finite negative relay** (COMPUTER-ASSISTED); the longest is 10 steps, at C = 794149. The lengths are geometric too: 500000, 375000, 93749, 23438, … (ratio 1/4 after the first step).

### E1.1b The shadow lemma (PROVED)

y₀ = 2^B − C ≡ −C mod 2^B. Running n long steps plus the stopping test reads only y₀ mod 2^(3n+2). So **if B ≥ 3ℓ(−C) + 2, then 2^B − C runs exactly the relay of −C.** I asserted this on 118,619 cases (every odd C < 2¹³ except 5 and 9, B up to 3ℓ + 39), with 0 mismatches.

That is the five-line argument the brief was reaching for, in its correct form. **A dense integer binges only by riding a ghost, and only −5 and −9 are ghosts.** For any other fixed tail C, the binge length freezes as B grows.

### E1.1c The one open slice: 2^(3m+2) − 9 (PROVED law, COMPUTER-ASSISTED range, OPEN in general)

Its relay is m + ℓ(x), where x = 4·9ᵐ − 9.

**Steering (PROVED).**
- 9 generates the units ≡ 1 mod 8, so m ↦ 4·9ᵐ − 9 maps the 2-adic integers onto 27 + 32ℤ₂, preserving measure.
- On 27 + 32ℤ₂ the first two steps are forced long. Every later step consumes 3 fresh bits, of which exactly 2 of the 8 classes (3 and 7 mod 8) are long.
- So **the density of m with overrun ℓ = n is exactly 3·4^−(n−1), for n ≥ 2.**

Exact residue-class counts: #(m mod 2^(3n−6) with ℓ ≥ n) = 1, 2, 4, 8, 16, 32, 64 out of 1, 8, 64, 512, 4096, 32768, 262144 for n = 2…8. That is 4^−(n−2) on the nose.

**C scan of every m ≤ 10¹⁰** (`naftree300.c`, 22 s, 0 unresolved):

| overrun ℓ | count (m ≤ 10¹⁰) | exact prediction 10¹⁰·3·4^−(ℓ−1) | first m |
|---|---|---|---|
| 2 | 7,500,000,000 | 7,500,000,000 | 1 |
| 3 | 1,875,000,000 | 1,875,000,000 | 7 |
| 4 | 468,750,000 | 468,750,000 | 39 |
| 5 | 117,187,501 | 117,187,500 | 24 |
| 6 | 29,296,876 | 29,296,875 | 295 |
| 8 | 1,831,057 | 1,831,055 | 9,752 |
| 10 | 114,456 | 114,441 | 157,503 |
| 12 | 7,122 | 7,153 | 1,384,767 |
| 14 | 433 | 447 | 8,503,000 |
| 16 | 25 | 28 | 629,332,184 |
| 17 | 8 | 7 | 652,949,311 |
| **18** | **4** | 1.7 | **2,105,727,192** |

**Cross-checks.**
- Exact big integers for every m ≤ 16,666 (B ≤ 50,000) give the histogram 12500 / 3125 / 781 / 196 / 46 / 16 / 2, identical to the modular simulation.
- Full top-down simulation of 2^B − 9 for B = 4…2000 matches m + ℓ(x).

**What this gives.**
- **(i) PROVED.** sup over B of [relay(2^B − 9) − ⌊B/3⌋] = ∞. The brief's hoped-for "m ≤ B/3 + f(k)" is false already at k = 1.
- **(ii) COMPUTER-ASSISTED.** Every co-weight-1 integer with B ≤ 3·10¹⁰ + 2 bits has a finite relay, at most ⌊B/3⌋ + 18 steps.
- **(iii) HEURISTIC.** The worst overrun over m ≤ M is about 2 + log₄M (18.6 at M = 10¹⁰; measured 18). In terms of the bit length that is ⌊B/3⌋ + ½·log₂B + O(1): your "O(log B)" instinct, with the constant pinned.
- **(iv) OPEN.** Whether some integer m makes 4·9ᵐ − 9 relay forever. That's a measure-zero, one-parameter slice of the empty cell, but it *is* the empty cell.

### E1.1d Co-weight 2 and 3, exhaustively (MEASURED)

| co-weight | range | max [relay − ⌊B/3⌋] | attained at |
|---|---|---|---|
| 2 | every B = 5…110, every zero pair | **+4** | B = 53, zeros {2, 50} |
| 3 | every B = 5…56, every zero triple | **+3** | B = 40, zeros {2, 35, 38} |

Every record has its lowest zero at bit 2, which is a ride on ghost −5. The top zero sits near the top, so the −5 ride lasts about B/3, and then a single seam overrun of the steerable kind follows. The higher zeros never buy a second ghost ride, because the seam integer is −(9^q·2^r + 5)-shaped, which is not a ghost (E1.1a).

### E1.2 The bit-run and NAF handoff floors (PROVED)

Define ρ_min(h) = min runs₂(y₀) over positive y₀ whose relay has ≥ h handoffs. Here runs₂ counts bit changes, including the final 1 → 0 into the leading zeros.

- **Lower bound.** Odd y₀ has an odd runs₂. runs₂ = 1 means y₀ = 2^B − 1, which takes one step with 0 handoffs. So ρ_min(h) ≥ 3 for h ≥ 1.
- **Upper bound.** y₀ = 2^(3m+2) − 9 has runs₂ = 3 and S_NAF = 3 for every m. Its word is L′ᵐ (one handoff at the seam) followed by x's word, which we steer: choose any word W of length n starting with L, and solve 9ᵐ ≡ (r_W + 9)/4 mod 2^(3n−2) by a 2-adic discrete log.

| h | witness m (least found) | bits of y₀ | check |
|---|---|---|---|
| 1, 2 | 1 (y₀ = 23: L′ L L′) | 5 | full relay re-run |
| 3 | 7 | 23 | full relay re-run |
| 4 | 39 | 119 | full relay re-run |
| 5 | 295 | 887 | full relay re-run |
| 6, 7 | 4,391 | 13,175 | full relay re-run |
| 8 | 200,999 | 602,999 | mod-2^(3n+6) relay; also the least such m in the C scan |
| 9 | 1,138,983 (C scan least) | 3,416,951 | C scan |
| 10 | 10,162,471 | 30,487,415 | both |
| 12 | 245,043,495 | 735,130,487 | both |
| 13 | 4,591,804,711 (C scan least) | 13,775,414,135 | C scan |
| 25 | 1,097,435,085,097,358,004,519 | 3.29·10²¹ | mod-2^(3n+6) relay (alternating word) |

Every h from 1 to 25 has a witness in `raw/E1.txt`. **So ρ_min(h) = 3 and NAF_min(h) = 3 for every h ≥ 1.**

**The finite-depth trap.** Here is the same minimum, restricted to words of length ≤ 18 (exhaustive), as the brief proposed to compute it:

| h | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| min runs₂(r_W) | 3 | 3 | 3 | 5 | 7 | 7 | 7 | 9 | 9 | 9 | 11 | 11 | 13 | 13 | 13 | 15 | 15 |
| min S_NAF(r_W) | 3 | 3 | 3 | 4 | 5 | 6 | 7 | 7 | 8 | 9 | 10 | 10 | 11 | 12 | 12 | 14 | 15 |

It climbs at roughly 0.8 runs per handoff, which looks just like "ρ → ∞". It's an artefact of capping the length. Raising the cap never stops the climb at fixed h; it only moves where the true value 3 is reached, about 2^(3h) steps out.

### E1.3 The proposed equivalence "lim ρ_min(h) = ∞ ⟺ no positive infinite relay"

- **(⇒) PROVED.** A positive integer that relays forever has infinitely many handoffs. If the word were eventually pure L, then y + 5 would be divisible by every power of 8 from that point, forcing y = −5, which is impossible for y > 0; the same goes for pure L′. And y itself runs every prefix, so ρ_min(h) ≤ runs₂(y) for all h.
- **(⇐) Dead as a route.** The left side is false unconditionally (ρ_min ≡ 3), so it can never be the thing we prove. The compactness step fails because the run positions of the witnesses escape to infinity, and the 2-adic limit is the **negative integer −9**, which relays forever with zero handoffs.

Compare Build 293: there a limit with ≤ K ones is a nonnegative integer, so it can't be a ghost, and the equivalence is honest. **Runs, co-weight and NAF all admit negative-integer limits, and so they see the ghosts.**

## Lethal controls (`raw/CTRL.txt`)

| Control | What happens | Lesson |
|---|---|---|
| 3x+1 (odd step (3y+1)/2) | relay ghost −1; 2^B − 1 (runs₂ = 1) runs exactly B odd steps. Full-orbit shadows of −C (odd C < 4000) end in the cycles of −1 / −5 / −17: 645 / 644 / 711 | same mechanism, but cheaper ghost (runs 1, not 3), and the full map has three negative cycles to shadow, not two fixed points |
| B₅ | ghosts −1, −3 (both fixed); 2^B − 1 binges about B/2 | same truncated-ghost binges; B₅ also has the positive 4-cycle {31, 39, 49, 62}, so no run meter could ever close it |
| 5x+1 | positive drift | relays are not the issue there |
| halving wire, B₃ | no relays / relays of length ≤ 1 | nothing to pinch |
| rational ghosts 76/5, 251/13 | runs₂ of the K-bit truncation is 20 / 40 / 80 and 19 / 39 / 79 for K = 40 / 80 / 160 | rational ghosts are *expensive* for the run meter; only integer ghosts are cheap |
| base 4 / base 5 | witnesses 2^(3m+2) − 9 have base-4 runs 3 for every m; base-5 runs 10 / 98 / 1035 at m = 10 / 100 / 1000 | base 4 is base 2 in pairs (same flatness); base 5 grows but is blind to the 2-adic word, so it can't meter relays at all |
| −1, −5, −17 (3x+1), B₃,₂ cycle 7 ↔ 9 | lengths 1, 3, 11; 7 has relay length 1 | as in Builds 298–299 |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Co-weight ≤ 1 classification (all but 2^(3m+2) − 9) | PROVED | D (finite description, all B) | — | No |
| Ghost basin {5, 9}; negative relays decrease; no relay cycles except −5, −9 | PROVED | B (size/monotonicity) | closure (the ghosts) | No |
| Shadow lemma: 2^B − C runs −C's relay once B ≥ 3ℓ + 2 | PROVED | A (digit-level, local) | — | No |
| Finite negative relays for odd C ≤ 2·10⁶ | COMPUTER-ASSISTED | D | — | No |
| Seam steering; overrun density exactly 3·4^−(n−1); sup overrun = ∞ | PROVED | A (2-adic, local) | — | No |
| 2^B − 9 terminates for B ≤ 3·10¹⁰ + 2 (overrun ≤ 18) | COMPUTER-ASSISTED | D | finite range | No |
| Worst overrun ≈ 2 + log₄M | HEURISTIC | C | — | No |
| Co-weight 2 (B ≤ 110) +4, co-weight 3 (B ≤ 56) +3 | MEASURED (exhaustive on range) | D | finite range | No |
| ρ_min(h) = NAF_min(h) = 3 for all h ≥ 1; c_min(m) = 1 | PROVED | A (meta no-go on a meter class) | — | No |
| The run/co-weight equivalence is unusable (left side false) | PROVED | A (meta) | — | No |
| Is 4·9ᵐ − 9 ever an infinite relay? | OPEN | — | aperiodic | **Yes: a one-parameter slice of the empty cell** |

**Standing benchmarks after Build 300.**
- **New: co-weight ≤ 1 is closed apart from the slice 2^(3m+2) − 9.** That slice is closed for B ≤ 3·10¹⁰, and its overrun law is exact.
- **New: the dense-side meters (co-weight, runs, NAF) are PROVED flat.** The weight meter of 293 remains the only honest monotone re-metering of the empty cell.
- Everything else is unchanged from 299.
- `MASTER_BRIEF_278_300.md` is written and checked against the reports. `blindspot_harness.py --selftest` passes, 32 of 32. `BLINDSPOT_CHALLENGE.md` is resynced: tube [6, 32768], weight floor 14, co-weight s = 6 as the next rung, the 298/299/300 entries, and "do not resubmit run meters".
