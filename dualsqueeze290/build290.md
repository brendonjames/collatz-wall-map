# Build 290: The dual #406 squeeze: canonical triples, annihilator floors 13 (and 9), and the first co-weight ceiling

**Bottom line.**

1. **Every #406 counterexample now has annihilator order ≥ 13 (COMPUTER-ASSISTED; was ≥ 11).** I closed every {0,1} shape of rational recurrence complexity 11 and 12 for every n. That's 1,837,812 + 4,951,585 shapes, which reduce to 231,854 + 590,120 genuinely new canonical equations. Every one is dead, and every certificate was re-checked by Build 284's independent `verify_cert`. Zero open.

2. **Your canonical-triple normalization is right, and it collapses the work 4.8–5.2× (P0.1, COMPUTER-ASSISTED).** Divide (3^p − 1)·2ⁿ − E·3^m = F by the common gcd, then push powers of 2 into n and powers of 3 into m. At order 10, Build 284's 659,601 shapes become **137,149 canonical triples**. Build 284 had already merged exact duplicates down to 243,742, so the genuinely new saving is 1.78× over that. A canonical certificate "no solution with n′ ≥ J, m′ ≥ K" covers every shape that maps to it, because n′ = n + u ≥ n and m′ = m + v ≥ m. That's why the rest of E1 is sound.

3. **The co-weight equation is a great find, and it closes for s ≤ 4 (E3, COMPUTER-ASSISTED + PROVED for s = 0).** The equation 2^(n+1) + 1 + 2·Σ 3^(z_i) = 3^D describes every 2ⁿ that is all 1-trits except for s zeros. Solving it for small s, with the zeros anywhere at all, gives:
   - **s = 0:** only n = 0, 2 (PROVED by hand);
   - **s = 1:** nothing;
   - **s = 2:** only n = 8 (that's your 100111₃ check: 729 − 512 = 217 = 1 + 2·(27 + 81), exactly as you wrote);
   - **s = 3, 4:** nothing.

   **So any counterexample n > 8 has at least 5 zero trits: wt₃(2ⁿ) ≤ D − 5.** That's the archive's first co-weight ceiling, and it holds even when the zeros sit at completely aperiodic positions. It needed a new engine: a sumset sieve with coefficient 2 on the zeros and −1 on the top power, plus a lens lift. The only hard part was **2⁸ wearing disguises** (E3.3).

4. **Weight 12 is still not closed (E2, Case A).** I resumed Build 287's 33 open leaves with a smaller base (L = 54) and a lens lift, inside a 25-minute budget. **26 of the 33 leaves die, and 7 stay open (COMPUTER-ASSISTED partial).** The change that mattered was the *smaller* base. Build 287 used L = 162, and I switched to L = 54 (6 primes, 2³⁵, J = 3) with a lift to L = 162 (3 extra primes). Every one of the 26 deep leaves at levels 8–18 with 8, 9 or 10 free exponents died this way, in 3–270 s each. The 7 still open are:
   - (18, []) with 11 free exponents;
   - the six shallow leaves (1,), (2,), (1, 2), (3,), (4,), (5,) at levels 2–5. These are really whole unexplored subtrees: at depth ≤ 5 no lens is deep enough to use, and Build 287 never refined them.

   **The weight floor stays ≥ 12.** The remaining work is now one deep leaf plus a refinement of the shallow ones.

5. **A_Q(W₃(2ⁿ)) ≥ 9 for 26 ≤ n ≤ 600, and for every n ≥ 26 except possibly on one equation (COMPUTER-ASSISTED + one OPEN triple).** Order-8 {0,1,2} shapes: 10,629,330 at order 9 (counted), and 2,341,248 at order 8, which become 793,515 canonical triples. Of the 617,002 new at order 8, **617,001 close for n ≥ 18** (2-adic 286,905, 3-adic 103,109, sieve 226,987). One more, 65·2ⁿ − 2597·3^m = 443, closes after escalation (J = 20, K = 12). One stays open: **533·2ⁿ − 7099·3^m = −6865**. It has the genuine solution (n, m) = (18, 9), the low-complexity string of 2¹⁸, and it blocks the sieve exactly like an anchor. A direct exact rank check finds A_Q(W₃(2ⁿ)) ≤ 8 only for n ≤ 25. Short strings below that are trivially low, which is why the floor starts at 26.

6. **The base-5 control closes cleanly (COMPUTER-ASSISTED).** Every base-5 {0,1} shape up to order 8 is dead: 74,417 shapes, 17,600 canonical triples, 0 open. That matches the direct check, where n = 0 is the only 2ⁿ ≤ 2³⁰⁰⁰ with base-5 digits in {0,1}. Base 4 passes Q(X) = X at order 1, as you said: 4^j = 100…0₄.

**Standing wall.**
- Unchanged: loop floor 10,781,274 ups; #406 count ≤ 2N^(log₃2); weight floor ≥ 12.
- New: **counterexample A_Q ≥ 13** (was 11); **co-weight ≥ 5** (new axis); A_Q(W₃(2ⁿ)) ≥ 9 for 26 ≤ n ≤ 600 (beyond: conditional on one equation; was ≥ 8).
- **No wall break.** Every result has a fixed-size description (Bucket D). The empty cell is untouched.

Folder: `dualsqueeze290/`. Scripts in `scripts/`, run as `python3 -I scripts/<name>.py`:
- `dedup290.py count|close R q`: canonical triples (q = 2 for {0,1}, q = 3 for all digits).
- `close290.py R q worker nworkers`: closes the canonical triples that are new at order R, in parallel. Writes `raw/close_R*_q*_w*.json`.
- `coweight290.py`: the co-weight sieve, with a plain engine and the fibered `fiber_run`. `fib290.py s k` and `cw4b.py` are the exact runs used here.
- `base5_290.py R`: the base-5 control.
- `w12_290.py TL`: the weight-12 resume.

Raw output: `raw/E1_count_*.txt`, `raw/close_*.json`, `raw/E1_base5_R*.txt`, `raw/E3_coweight.txt`, `raw/w12_resume290.*`.

All arithmetic is exact: Python integers, plus numpy int64 with every modulus below 2⁶¹. Status tags as in Volume 4.

---

## P0. Premise checks

| # | Brief's claim | Verdict |
|---|---|---|
| P0.1 | Canonical triple (C₁*, E*, F̃): divide by g, absorb 2-powers into n and 3-powers into m | **Right**, and sound (see bottom line 2). |
| P0.1 | "how many distinct reduced equations among 659,601?" | **137,149** (4.81×). Build 284 had already merged exact duplicates to 243,742, so the canonical step adds **1.78×**. Order 11: 1,837,812 → 369,003 (4.98×). Order 12: 4,951,585 → 959,123 (5.16×). All digits, order 8: 2,341,248 → 793,515 (2.95×). |
| P0.1 | "a cyclic shift of π by one trit plus absorbing a trit gives the same triple" | **Right in effect**: shapes per canonical triple run 4.8–5.2 for {0,1}, which is the rotation and boundary-absorption multiplicity. |
| P0.1 | 0 mismatches against complexity284 | **Confirmed**: every order-≤ 10 canonical triple comes from shapes Build 284 already closed, and every new order-11/12 triple closes with a re-verified certificate. |
| P0.2 | Build 287's w = 12 state | **Case A**: 115 dead rows and 33 open leaves (`lens287/raw/w12_cert287.json`). E2 resumes from that file. |
| E3 | 2ⁿ = (3^(d+1) − 1)/2 − Σ 3^(z_i) ⟺ 2^(n+1) + 1 + 2Σ 3^(z_i) = 3^(d+1) | **Right.** With D = d + 1 free, every integer solution with distinct 1 ≤ z_i ≤ D − 2 *is* a {0,1} expansion of 2ⁿ with exactly s zeros. |
| E3 | n = 8 is s = 2 at z = 3, 4: 729 − 512 = 217 = 1 + 2·108 | **Exact.** |
| E3 | "s = 1 is already covered by A_Q ≤ 3" | True, and the co-weight sieve closes it independently. |
| E3 | "s generic zeros give annihilator order up to 2s + 1" | **Right and important**: two zeros at generic positions already have A_Q ≍ d/2, so the co-weight axis is genuinely **independent** of the complexity floor. That's why it's worth having. |
| E3 | 2^(n+1) ≡ −1 − 2Σ_{z_i ≤ k} 3^(z_i) (mod 3^(k+1)) pins n mod 2·3^k | **Right** (2 is a primitive root mod 3^(k+1)). Sharper: v₃(n + 1) = z₁ − 1 exactly, and z₁ ≥ 1 always. |

---

## E1. Annihilator floors

### E1.1 Counterexamples ({0,1} strings): A_Q ≥ 13 (COMPUTER-ASSISTED)

| order R | shapes | canonical triples | new at R | closed | kinds (2-adic / 3-adic / sieve) | max J, K | wall time |
|---|---|---|---|---|---|---|---|
| ≤ 10 | 659,601 | 137,149 | (Build 284) | all | — | 18, 10 | — |
| 11 | 1,837,812 | 369,003 | 231,854 | **231,854** | 86,585 / 72,934 / 72,335 | 18, 10 | 160 s × 3 workers |
| 12 | 4,951,585 | 959,123 | 590,120 | **590,120** | 201,757 / 193,158 / 195,205 | 18, 10 | 544 s × 3 workers |

Every shape closes for n ≥ 18. For 9 ≤ n < 18, direct inspection shows no 2ⁿ in 𝒞₃. Shapes with m below K have bounded value and fall into the same direct check. **Hence: if 2ⁿ ∈ 𝒞₃ with n > 8, no nonzero rational recurrence of order ≤ 12 describes its trit string, even allowing a free bottom block and a free top block. A_Q ≥ 13.**

### E1.2 Every 2ⁿ ({0,1,2} strings)

| order | shapes | canonical triples | new at order 8 | closed | open |
|---|---|---|---|---|---|
| ≤ 7 | (Build 284) | 176,513 | — | all (284) | 0 |
| 8 | 2,341,248 | 793,515 | 617,002 | 617,000 + 1 by escalation (J = 20, K = 12) | **1: 533·2ⁿ − 7099·3^m = −6865** |

- **Direct rank check** (F_p rank of the shift matrices, Build 284's `direct_floor`): A_Q(W₃(2ⁿ)) ≤ 8 exactly for n = 1…25 and for no n in 26…600 (`raw/E1_direct_floor8_n600.txt`).
- **The stubborn triple** has the integer solution (18, 9): 533·2¹⁸ = 139,722,752 = 7099·3⁹ − 6865. The sieve can't separate a hypothetical larger solution from it without primes ℓ whose ord_ℓ(2) has 3-part ≥ 3⁹ and whose ord_ℓ(3) has 2-part ≥ 2¹⁷. That's the anchor obstruction in its two-sided form.
- **Statement:** A_Q(W₃(2ⁿ)) ≥ 9 for all 26 ≤ n ≤ 600 (COMPUTER-ASSISTED). For n > 600 it is CONDITIONAL on 533·2ⁿ − 7099·3^m = −6865 having no solution beyond (18, 9).

### E1.3 Base-5 control (`raw/E1_base5_R8.txt`)

Same pipeline with base 3 → 5: a 5-adic class sieve (2 is a primitive root mod 5^K), and the 2-adic one with ord_{2^J}(5) = 2^(J−2).

| order | shapes | canonical | closed | open |
|---|---|---|---|---|
| ≤ 4 | 427 | 133 | 133 | 0 |
| ≤ 8 | 74,417 | 17,600 | 17,600 | 0 |

The base-5 analogue therefore has A_Q ≥ 9 on counterexamples, consistent with the direct fact that n = 0 is the only member up to 3000. Base 4 passes at A_Q = 1 (Q(X) = X), as it must, since 4^j really is {0,1}.

---

## E2. Weight 12, Case A (`raw/w12_resume290.txt`)

Resumed from `lens287/raw/w12_cert287.json`. The engine is Build 285's `fiber_run`: a base meet-in-the-middle at L_b = 54, then every base survivor lifted e → e + 54v to L_x = 162 against the primes with ord₃ | 162. The runs below have fewest free exponents first, and the two (6,)/(7,) leaves were run in a second pass (`raw/w12_resume290_b6/_b7.*`).

| leaves | free | result | time each |
|---|---|---|---|
| (6, 7, x) for x = 8…18 (11 leaves) | 8 | **all dead** (base survivors 0–1, lifted 0) | 3 s |
| (6, 7), (6, 9), (6, 10), (6, 11), (7, 9), (7, 10), (7, 11), (9, 10), (9, 11), (10, 11) at level 18 | 9 | **all dead** (1–4 survivors, lifted 0) | 25 s |
| (6), (7), (9), (10), (11) at level 18 | 10 | **all dead** (5–16 survivors, lifted 0) | 260–275 s |
| (1, 2) at level 2 | 9 | open: no usable lift at depth 2 | — |
| (1), (2), (3), (4), (5) at levels 2–5 | 10 | open: never refined (whole subtrees) | — |
| () at level 18 | 11 | open: the base stage (C(59, 6) ≈ 4.5·10⁷ half-sums × classes) did not finish in budget | — |

**Why L = 54 works where 162 stalled.** The base cost is C(L + h − 1, h), with h = ⌈r/2⌉. Going from 162 to 54 cuts that by about 3^h (243× at r = 10). The modulus loss (2³⁵ instead of 2⁶⁵) costs some extra survivors, but there are so few (≤ 16) that the cheap 3× lift cleans them all up.

**Soundness.** The engine and its planted-solution controls are Build 285's. Build 285 checked it with an opposite-split recheck, and Build 287 with 20/20 planted survivals. This build adds no new engine code on the weight side, only a new base choice. I did not re-run an independent recheck of these 26 rows, so they are COMPUTER-ASSISTED with the 285 engine's verification standing behind them.

**Next step for w = 12.** Refine the six shallow leaves to depth ≥ 8 (where depth-7/8 lenses 17497/52489 become usable) and run the same L = 54 → 162 fiber. Attack () at level 18 with r = 11 using L = 54 → 162 → 1458 three-stage lifting and an h = 5/6 split stored on disk.

---

## E3. The co-weight ceiling

### E3.1 s = 0 (PROVED)

2^(n+1) + 1 = 3^D. If D is odd, 3^D − 1 ≡ 2 (mod 4), so n + 1 = 1 and n = 0. If D = 2e, then (3^e − 1)(3^e + 1) = 2^(n+1). Both factors are powers of 2 that differ by 2, so they are 2 and 4: e = 1 and n = 2. ∎

### E3.2 The sieve (COMPUTER-ASSISTED; `scripts/coweight290.py`)

**Level k.** E is the set of zeros ≤ k, and r = s − |E| zeros lie above k. Fixing trits 0…k pins n mod 2·3^k. A real solution with D > k has n ≥ k·log₂3, so mod 2^J (J ≤ k·log₂3 + 1) the power 2^(n+1) vanishes. For each prime ℓ with ord_ℓ(2) = 2^a·3^b (b ≤ k) and ord_ℓ(3) | L, the free part 2·Σ 3^(x_i) − 3^D must hit a known target τ.

**Base stage.** Meet in the middle, L = 576, J = 8, primes 5, 73, 97, 193, 577, 769, 1153 (2⁶⁰). One side is 2·S_h. The other is 2·S_g − 3^D, which keeps the top power on the cheaper side. Every hitting (D, z-multiset) mod 576 is decoded.

**Lift stage.** Each exponent e → e + 576v (0 ≤ v < 81), giving Lx = 46,656 = 2⁶·3⁶. It is checked against lens primes 17497 (depth 7, ord₃ = 729), 487, 163, 1297 and 3889 by meet in the middle.

**Small cases.** Solutions with D ≤ k + 1 are enumerated directly.

| s | level | patterns | base survivors | lifted | small solutions | verdict |
|---|---|---|---|---|---|---|
| 1 | 8 | 9 | (plain engine: 0 alive) | — | none | **closed** |
| 2 | 10 | 56 | 8 | 0 | n = 8 | **closed: only n = 8** |
| 3 | 10 | 176 | 26 | 0 | none | **closed** |
| 4 | 10 | 386 | 430 | 1 → 0 with the depth-8 lens 52489 (ord₃ = 2187, Lx = 139,968) | none | **closed** |

Soundness:
- Exponents mod L lift to integers > k.
- Repeats are allowed (multiset relaxation).
- The top-trit condition z_i ≤ D − 2 is dropped.

All three only enlarge the candidate set. So "no target hit" means no solution with D > k.

### E3.3 Why it was hard: 2⁸ in disguise

Every base survivor was a copy of n = 8 with padded leading zeros. For example:
- 2⁸ = (3⁷ − 1)/2 − (3³ + 3⁴ + 3⁶), with "zeros" at 3, 4, 6;
- 2⁸ = (3⁸ − 1)/2 − (3³ + 3⁴ + 3⁶ + 3⁷).

These are exact integer identities whose top trit is a fake zero. They satisfy every congruence whose 3-adic depth is ≤ 6, because the pattern's low trits agree with 256 = 100111₃ through trit 6. Raising the 2-adic J doesn't help, because the lifts re-randomize a bit per exponent. **What kills them is a lens that reads trit 7 or 8.** 17497 has depth 7 at ord₃ 729, and 52489 has depth 8 at ord₃ 2187. This is Build 281's repeated-exponent anchor obstruction, met head-on and paid for exactly once per depth.

### E3.4 The ceiling, stated

**Theorem (COMPUTER-ASSISTED).** If 2ⁿ ∈ 𝒞₃ and n > 8, then its base-3 string has at least 5 zero trits: wt₃(2ⁿ) ≤ D − 5, where D is the trit length.

Together with the weight floor this gives the window 12 ≤ wt₃(2ⁿ) ≤ D − 5. The pincer squeezes from both ends: few ones is dead, few zeros is dead, few *structured* strings is dead (A_Q ≥ 13). What survives must be long, mixed and aperiodic, which is the empty cell.

---

## E4. The joint exclusion diagram (w, s, A_Q), for n > 8

| region | status | source |
|---|---|---|
| w ≤ 11 (any positions) | excluded, PROVED/COMPUTER-ASSISTED | Builds 280–285 + parity |
| w = 12 | partial: 33 open leaves | 287, 290 |
| s = D − w ≤ 4 (any positions) | **excluded** | **290 E3** |
| A_Q ≤ 12 (any w) | **excluded** | **290 E1** |
| A_Q ≥ 13, 12 ≤ w ≤ D − 5 | OPEN | the empty cell |

The three axes are logically independent. Low weight with generic positions has huge A_Q, and so does low co-weight. Low A_Q with mid weight (periodic strings) can have any w. So the diagram really is three separate walls, not one wall seen three ways.

---

## Gauntlet

| Control | Reading |
|---|---|
| **Base 4** | 4^j = 100…0₄ passes at A_Q = 1. The 2-adic/4-adic sieve can't kill it, correctly. |
| **Base 5 {0,1}** | Closes cleanly to order 8; direct n = 0 only. |
| **Planted solutions** | The co-weight sieve keeps n = 8 alive at s = 2 (a genuine solution) exactly until D ≤ k sends it to the small-case list, and it keeps every 2⁸ disguise alive until a lens of the right depth is added. It never kills a true identity. |
| **Small-anchor stepping** | The disguised anchors are 2⁸ with padded zeros at depth 6, 7 and 8. Each needs one deeper lens, the archive's anchor law. |
| **5x+1, −1/−5/−17, B₃, B₃,₂, halving, 76/5, 251/13** | n/a: no dynamics in this build. |

## Verdict and Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Canonical-triple dedup (4.8–5.2×) | COMPUTER-ASSISTED | tooling | — | No |
| Counterexample A_Q ≥ 13 | COMPUTER-ASSISTED | D | — | No |
| A_Q(W₃(2ⁿ)) ≥ 9 for 26 ≤ n ≤ 600 (beyond: conditional on one equation; was ≥ 8) | COMPUTER-ASSISTED | D | — | No |
| Base-5 A_Q ≥ 9 | COMPUTER-ASSISTED | D (control) | — | No |
| Co-weight s = 0 | PROVED | D | — | No |
| Co-weight s ≤ 4: wt₃(2ⁿ) ≤ D − 5 for n > 8 | COMPUTER-ASSISTED | D | — | No |
| Weight 12 | partial (Case A) | D | — | No |
| Unbounded weight / co-weight / complexity of 2ⁿ | OPEN | — | aperiodic | **The empty cell** |

### Standing benchmarks

| Benchmark | After Build 289 | After Build 290 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 weight floor | ≥ 12 | ≥ 12 (w = 12: 26 of 33 leaves dead, 7 open) |
| **#406 co-weight floor** | — | **≥ 5** (n > 8) |
| #406 annihilator floors | A_Q ≥ 11, A_Q(W₃(2ⁿ)) ≥ 8 | **A_Q ≥ 13**, ≥ 9 for 26 ≤ n ≤ 600 (beyond: conditional on one equation; was ≥ 8) |
| Base-5 control | — | A_Q ≥ 9, closed |
| Real relay tube | empty on [6, 4096] | unchanged |
| Wall break | No | **No** |

## Corrections recorded

1. The canonical collapse is 4.8× over shapes, but only 1.78× over Build 284's already-merged keys. The big saving had already been banked.
2. Co-weight needs the top power D treated as a free exponent with coefficient −1, and the multiset relaxation drops z ≤ D − 2. Both are sound, but they let 2⁸ in disguise survive until a deep lens is used.
3. Raising J doesn't kill the 2⁸ disguises. Only depth does.
