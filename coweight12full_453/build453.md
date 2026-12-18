# Build 453 — the shadow ray loses 14 and 15 zeros, and the co-weight 12 tail closes 432/432 in nine minutes

**Folder:** `coweight12full_453/` · **Read-only deps:** `coweight12_422/`, `shadowray399/` (cone, split engine, `one_co399`), `axes324/` (`eng324`), `carryjump371/` (`lib341.factor_3L`), `harness294/`, `reposync411/`.
**Scripts:**
- `scripts/cone453.py`: meet-in-the-middle cone, s = 5, 6.
- `scripts/raysieve453.py`: vectorised lens sieve.
- `scripts/tailbatch453.py`: batched tail, with equivalence and planted-control modes.
- `scripts/verify453.py`.

**Raw:**
- `E1_cone_s{4,5,6}_*.txt/json`
- `E1_raysieve_3144960_t{512,0}.txt/json`
- `E2_REP.txt`, `E2_EQUIV.txt`, `E2_PLANT.txt`
- `verify.txt` (29/29), `harness.txt`, `namescan.txt`

## Short version

1. **The 2⁸ shadow ray carries no power of 2 (n > 8) with 14 or 15 zeros below its top trit.** Together with 422's kill of 11, 12 and 13, every power of 2 on the ray has **at least 16 zeros**. This is COMPUTER-ASSISTED and leans on 399's ray setup, extended here.
2. **The pinning trick has a clean expiry date.** "Each upper zero has one residue for all eight moduli" holds exactly up to 6 upper zeros, which is |Z| = 15. It breaks at 7 upper zeros (PROVED). So the next rung needs a new idea, not just more CPU.
3. **The co-weight 12 tail is closed: 432 of 432 residues are dead** (COMPUTER-ASSISTED). Wall time was 517 s on 4 workers, against 422's estimated 2.4 hours.
   - **The trick:** the tail's free zero j only enters the stage-36 arithmetic mod 3-clocks dividing 36. So 36 representatives stand in for all 432.
   - **Kill pattern:** every one of them dies at stage 36, to 530713 alone or with 757 finishing.
4. **Still OPEN:** the co-weight 12 leaf tree (first zero j = 1…22). That means wt₃(2ⁿ) ≤ D − 13 is still not global.

## E1a — pushing the cone from 4 to 6 upper zeros

### The question

399 asked the following. Take a power 2ⁿ on the ray n ≡ 8 mod R with |Z| ≤ 9 + s zeros below its top trit. For each of the 8 moduli L ∈ {72, 78, 84, 90, 96, 108, 120, 144}, its 3^L − 1 residue must look like

  T = 256 + Q_e − X,  where X is a pile of s powers of 3, and e = D − 13 mod 2L.

T then has to pass every lens:
- the 2-part;
- for each odd prime p | 3^L − 1, the residue class T mod p has to lie in the coset that 2^R generates.

399 enumerated every (e, X) for s ≤ 4 by brute force. At L = 144 and s = 4 that is 5.4·10⁹ candidates and 223 s. One more zero multiplies the work by about 30, and two more by about 750. That wall is why the cone stopped at 13.

### The new engine: a key-lock split

Look at the lens primes whose coset has size 1. Each L has 6 to 11 of them, including 530713, 6481 and 757. For those primes the coset condition stops being a coset and becomes an equation:

  X ≡ Q_e (mod p).

Multiply as many of them as fit below 2⁶² into one key K. Then split the pile X = A + B:
- A is a pile of 3 tokens, sorted once by A mod K;
- B is the other s − 3 tokens;
- for each e and each B, one binary search for Q_e − B mod K.

Every pile of s tokens is some A + B, so the search is complete. Whatever the key lets through is then re-checked on 399's full lens list and finally tested exactly: is T ≡ 256 mod 3^L − 1?

**Regression:** at s = 4 it reproduces 399's survivors exactly, on all 8 moduli, in under a second each.

| s (|Z| ≤) | L = 144 ordered splits scanned | key candidates | lens survivors | off the exact ray | time |
|---|---|---|---|---|---|
| 4 (13) | 2.1·10¹⁰ | 1,812 | 3 | **0** | <1 s |
| 5 (14) | 1.5·10¹² | 11,120 | 5 | **0** | 1 s |
| 6 (15) | 7.4·10¹³ | 94,120 | 7 | **0** | 18 s |

All 8 moduli give 0 off-ray survivors and the identical survivor list (`raw/E1_cone_s{5,6}_*.txt`). **Cone, extended (COMPUTER-ASSISTED):** with |Z| ≤ 15 on the R-ray, 2ⁿ ≡ 256 mod 3^L − 1 for all eight L, so n ≡ 8 mod M_ray, and the folded upper zeros are one of the families below.

### The families are exactly the reverse-carry trees

Start from the target block of ones at positions 0…e−1. Repeatedly break one token into three at the position below it: one 3^p becomes three 3^(p−1). Every pile you can reach this way folds to (3^e − 1)/2. The cone's survivors are *exactly* these trees, with no more and no fewer (checked independently in the verifier):

| upper zeros k | |Z| | families (zero offsets r, with e) |
|---|---|---|
| 5 | 14 | (−2,−2,−2,−1,−1; e=1), (−1,−1,−1,1,2; 3), (0,0,0,0,2; 3), (0,1,1,1,1; 3), (0,1,2,3,4; 5) |
| 6 | 15 | (−2,−2,−2,−1,−1,1; 2), (−1,−1,−1,0,0,0; 2), (−1,−1,−1,1,2,3; 4), (0,0,0,0,2,3; 4), (0,1,1,1,1,3; 4), (0,1,2,2,2,2; 4), (0,1,2,3,4,5; 6) |

The counts run 1, 2, 3, 5, 7 for k = 2…6.

### The one-residue lemma and where it dies (PROVED)

**The lemma.** Each zero's offset is read separately mod each L. For the eight readings to describe one integer residue mod 393,120, any two readings must agree mod gcd(L₁, L₂). The smallest such gcd among the 8 moduli is **6**.

**Why it holds up to k = 6:**
- e is shared by all moduli, because e ≡ E mod 2L and gcd(2L₁, 2L₂) ≥ 12 > e.
- Every token sits between the lowest reverse-carry depth and e − 1.
- With u reverse carries (k = e + 2u), the token window has spread at most u + e − 1 = (k + e)/2 − 1 ≤ k − 1.
- For k ≤ 6 that is ≤ 5 < 6, so two readings that agree mod 6 must be equal. That gives one residue per zero.

**Where it breaks:** at k = 7 the window can reach spread 6 (checked), so a zero could read as p under one modulus and p + 6 under another.

**What that means:** |Z| = 16 is where this whole family-pinning approach runs out. Past it the sieve would have to carry the mixed readings as extra branches. That is doable, but it's a new build, not a parameter bump.

## E1b — the exact lens sieve on 14 and 15 zeros

The setup is the same equation as 422, with a = n − 8 ≥ 1 and E = D − 13:

  2⁹(2ᵃ − 1) = 3¹³ · (3^E − 1 − 2 Σᵢ 3^{uᵢ}).

**The lift.** Lift to the clock 3,144,960 = 8 · 393,120. Each zero then has 8 lifts and E has 4, and every combination is tested. That is 131,072 tuples per family at |Z| = 14 and 1,048,576 at |Z| = 15, about 8.0 M in total.

**The lenses:**
- mod 1024, where the left side is exactly 512;
- the 45 odd primes below 3·10⁶ that the ray can see (2-clock dividing M_ray, 3-clock dividing the lifted clock but not 393,120): 257, 449, 641, 1153, ….

**Result (`raw/E1_raysieve_3144960_t512.txt`): all 12 families, every lifted tuple dead.**
- 1024 takes 3/4 of them.
- 257 takes almost all of the rest.
- 449 and 641 mop up 3 to 1,160 per family.

**How the kill works.** It is 422's kill, unchanged:
- the 2-adic lens fixes the 2-part of E − e;
- 257's 3-clock of 256 demands a different 2-part;
- the two can't both be satisfied.

Adding zeros only adds branches. It never touches that 2-adic clash, which is why it keeps winning.

**Lethal control (`raw/E1_raysieve_3144960_t0.txt`).** Set the 2-adic target to 0, which is the a = 0 case, the padded 2⁸ itself. Then **exactly one tuple survives in each of the 12 families**: the lift where every uᵢ ≡ rᵢ mod the clock, i.e. the exact padded solution read with the clock.
- For the families with a −1 or −2 offset this "exact" lift is a rational solution, not an integer one, but the lenses can't tell the difference. They see only residues.
- So the sieve is not over-killing. The single thing that kills is a ≥ 1.

**Verdict (COMPUTER-ASSISTED):** a power 2ⁿ, n > 8, on the 2⁸ shadow ray has **at least 16 zeros below its top trit**. The ray's floor goes 11 (368) → 14 (422) → **16**.

## E2 — the co-weight 12 tail, batched

### The batching lemma (PROVED, asserted live)

In the tail node (first zero j ≥ 23, folded mod 432), j appears only through the constant −1 − 2·3^j, reduced mod:
- the 6 base primes 73, 37, 19, 13, 7, 5;
- the 2 stage-36 lens primes;
- 2⁴.

Every one of those moduli has 3-clock dividing 36, and `tailbatch453.py` asserts this before running. So the stage-36 computation is **bit for bit the same** for all j in a class mod 36: the base rows, the filter, and the survivors. The n-classes don't depend on j at all.

The procedure:
- run each class representative j = 432 + ρ, ρ = 0…35, through stage 36 only;
- a representative with no stage-36 survivor kills its whole class of 12 tail residues.

This is exactly the brief's hunch: the 432 residues only have 36 distinct stage-36 problems.

### Result (`raw/E2_REP.txt`): 36/36 classes dead at stage 36 ⇒ **432/432 tail residues dead**

- **Base rows** per class run from 9.2 M to 20.0 M, and peak memory is 721 MB per worker.
- **530713 is the whole wall.** It kills every base row in most classes. In the rest, 757 takes the last 1,048 to 1,432 rows.
- **Time:** 517 s wall on 4 workers, against 422's estimated 2.4 h.

**Equivalence check (`raw/E2_EQUIV.txt`).** The full four-stage engine was run on j = 37 and 145 (class 1) and j = 72 (class 0). It reproduces the representatives' base counts and kill tallies exactly. The verifier also matches all 12 residues 422 archived (j = 1, 38, 75, …) against this build's class representatives, and they agree on base and kills.

**Lethal control (`raw/E2_PLANT.txt`).** I built 4 genuine solutions of c·2^(n+1) + 1 + 2Σ3^z = 3^D with 12 zeros, first zero ≥ 23, c > 1, and fed each to the same stage-36-only engine with its own c and n-class. **4/4 stay ALIVE**, with 462 to 2,261 rows each. So the stage-36 kill is not a broken filter.

**Status:**
- Co-weight 12 tail: COMPUTER-ASSISTED, complete.
- Leaf tree (j = 1…22): not run. 399's s = 11 tree took 4.8 h, and s = 12 is bigger.
- wt₃(2ⁿ) ≤ D − 13 globally: OPEN, and it now waits only on the leaf tree.

## Controls (`raw/verify.txt`, 29/29)

| check | result |
|---|---|
| reverse-carry families k = 2…6 fold to (3^e − 1)/2 exactly; spreads 1…5 < 6 | ✓ |
| min pairwise gcd 6, lcm 393,120; k = 7 reaches spread 6 | ✓ |
| cone s = 4, 5, 6 re-run at L = 72, 144: 0 off-ray, survivors = reverse-carry families | ✓ |
| cone s = 4 vs 399's archived survivors | identical ✓ |
| sieve: all 7,995,392 lifted tuples dead (a ≥ 1) | ✓ |
| **lethal (a = 0): exactly 1 survivor per family** | ✓ |
| tail 36/36 ⇒ 432/432; 422's 12 archived residues match their class representative | ✓ |
| full engine ≡ representative on j = 37, 145, 72 | ✓ |
| **lethal: 4/4 planted 12-zero c ≠ 1 tail solutions ALIVE** | ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| cone extends to s = 5, 6 (|Z| ≤ 15 ⇒ exact joint ray, families = reverse-carry trees) | COMPUTER-ASSISTED |
| one residue per zero for k ≤ 6; fails at k = 7 | PROVED |
| no 2ⁿ (n > 8) on the shadow ray with 14 or 15 zeros ⇒ ≥ 16 zeros on the ray | COMPUTER-ASSISTED |
| stage-36 fate depends on j mod 36 only | PROVED (asserted live) |
| co-weight 12 tail 432/432 dead | COMPUTER-ASSISTED |
| co-weight 12 leaf tree; global wt₃(2ⁿ) ≤ D − 13 | OPEN |

## Shop notes for next time

- **The leaf tree might batch the same way.** A leaf fixes several low zeros, and those are small exponents, so there's no mod-36 folding there. But the free upper zeros could share side tables across leaves with the same zero count. This is worth profiling before paying the 4.8 h+.
- **Ray at 16 zeros.** Either carry the mixed residue readings (p vs p + 6) as extra branches, or drop the two moduli with gcd 6 (78 with 84 or 90) and look for a 7-modulus set whose minimum gcd is 12. That would buy the lemma through k = 12.
