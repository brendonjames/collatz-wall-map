# Build 410: Key 2D. The twisted operator ring is real and clean, but it scores the same as Key 2.0's carry tax at best, and its two-time norm gets C2 wrong

Folder: `skewring410/` (`scripts/`, `raw/`, `SKEWRING_KEY2D_SPEC.md`, this file). Read-only dependencies: `skewspec356/` (ring definitions, controls), `key2audit400/` (the carry tax τ_m*, its table to m = 22, the 24-check scoreboard), `mirrorodd373/` (B32P's letters), `harness294/`, `partypooper367/`.

Scripts (`scripts/`):
- `p0_skewring410.py`: the eleven operator engines and the exchange relations → `raw/P0_identities.txt`.
- `e1_commutator410.py`: word rank, commutators, adjoint defect, carry derivation, doubling commutator → `raw/E1_commutators.txt`.
- `relaytree410.c`: the exact branch tree of the pinned relay to depth 30 (2³¹ nodes, 58 s) → `raw/E2_relaytree_m30.txt`.
- `e2_window410.py`: the two-time carry cost over every n ≤ 2²⁰, thirteen systems → `raw/E2_window_2p20.txt`, `raw/E2_window_oddcore_m100.txt`.
- `e2_lowweight410.py`: forward and backward low-weight searches with no window → `raw/E2_lowweight_*.txt`.
- `e2_spectrum410.py`: the one-sided norm, eigenstates, and the Δ_m brackets → `raw/E2_spectrum.txt`.
- `skewring_key2d.py --verify`: 24 exact assertions → `raw/key2d_verify.txt`.

Words. A *letter* is one branch of a machine, written as an operator on basis states |n⟩. A *word* is a product of letters. The *y-chart* of the B₃,₂ pinned relay is the one Build 400 used: y ≡ 3 (mod 8) ↦ (9y + 5)/8 and y ≡ 7 (mod 8) ↦ (9y + 9)/8, with ghosts −5 and −9. The *z-chart* is the brief's: z = y + 7, letters (9z ∓ 2)/8 on z ≡ 2, 6 (mod 8). The *two-time carry cost* is Δ_m = min{S₂(n) + S₂(L^m n)}. The brief's symmetrized norm is ‖L^m‖_sym = ρ^{Δ_m}, so "the norm → 0" means "Δ_m → ∞".

## The short version

Brendon, I built Mutation D exactly as specified: letters as operators, a vacuum projector, the twisted exchange law, commutators, the adjoint defect, the carry derivation, and both weighted norms. The algebra is genuinely there, and it's pretty. Every letter is a partial injection, and sliding a letter past a base-8 digit kills 7 digits of 8 and swaps base 8 for base 9 plus a fixed carry. But when I ran it through the gauntlet it came out like this:

1. **The non-commutative structure doesn't separate anything (PROVED).**
   - The relay's letters are orthogonal partial injections: disjoint domains and disjoint ranges, so L_a* L_b = 0 and L_a L_b* = 0.
   - The words form a free semigroup with no linear relations.
   - The commutator [L₋, L₊] never cancels and lives on 1/32 of the integers.
   - All of that is **equally true on TWIN98, on the 3/2 relay and on B32P**. B32P even has the *identical* adjoint defect densities (1/4 and 2/9). The skew structure is a feature of every relay, not a fingerprint of the empty cell.
2. **The one-sided weighted norm is infinite at every m ≥ 1 (PROVED), exactly as you suspected.**
   - Every word ending in L₋ has its image class prime to 3.
   - 2 reaches every such class mod 9^m.
   - So some n with huge weight lands on a pure power of 2. At m = 1 the preimages of 2^K have weights 5, 8, 11, 14, … climbing without bound.
3. **The two-time norm fixes that, and on the target it decays: Δ_m ≥ τ_m* + 3 for m ≥ 6 (PROVED decomposition plus an exact tree to m = 30).**
   - Exact values: Δ₁, Δ₂, Δ₃, Δ₅ = 3, 6, 6, 9.
   - Brackets to m = 30: [25, 51] at m = 30.
   - So the target's symmetrized norm goes to zero **at least as fast as 400's carry tax grows**.
4. **But the two-time norm also decays on C2, where every orbit is eternal (MEASURED + HEURISTIC). That's the jam.**
   - On the full 3/2 relay, every odd u ≥ 3 lives forever. Yet the windowed Δ climbs from 4 to 12 by m = 40, and the low-weight search puts it at about 52 by m = 200.
   - TWIN98 climbs too, but slowly: from 3 to somewhere between 8 and 15 by m = 200.
   - The reason is simple. An eternal orbit's own output weight grows, because the numbers grow. So penalising the output side punishes *survival itself*.
   - Scoreboard: Key 1 0/4, the two-time norm **3/4** (it gets C2 wrong), 400's input-only carry tax **4/4**.
5. **How it differs from 400's τ_m (the coordinator's question).**
   - τ_m* is the *input half* of Δ_m: Δ_m = min over branches of [S₂(r) + μ], where μ ≥ 1 is the cheapest output weight on that branch.
   - The input half alone already certifies everything the two-time norm can (K2.1: τ_m* → ∞ ⇔ no eternal positive orbit).
   - The output half adds about 3 to 29 bits on the target, and it adds unbounded growth on the eternal controls. It brings no new information, only noise and a false positive.
6. **Bonus: 400's carry-tax table extended from m = 22 to m = 30, exact.**
   - τ₂₅* = 20 and τ₃₀* = 22.
   - The excess over a random-residue model holds at about +4 to +6 from m = 15 to 30. So the excess is flat, not growing.
7. **Two premise corrections.**
   - The brief's TWIN98 exchange offset ⌈9r/8⌉ is wrong at r = 1, 2, 3. The true offset is ⌊(9r + 4)/8⌋.
   - The brief's literal vacuum (n ≥ 1) in the z-chart **does not remove the ghost**: −5 sits at z = 2 > 0, and |2⟩ is an exact eigenstate. Positivity has to be imposed in the y-chart (y ≥ 1 ⇔ z ≥ 8).

The one Key 2D property that does score 4/4 is **local nilpotency**: L_pin kills every finite vector eventually. That is literally the empty-cell statement rewritten. The operator ring gives the conjecture a lovely new costume, but it doesn't lend it any leverage.

---

## P0. Engines and the twisted exchange law (`raw/P0_identities.txt`, all 11 checks PASS)

### P0.1 The engines (COMPUTER-ASSISTED on [1, 10000])

| system | domain density | letters' domains overlap? | letters' ranges overlap? | total map injective? |
|---|---|---|---|---|
| B₃,₂ relay, y-chart | 1/4 | no | no | yes |
| B₃,₂ relay, z-chart | 1/4 | no | no | yes |
| 3x+1 (x/2, (3x+1)/2) | 1 | no | **yes** | no |
| 3/2 ceiling ring | 1 | no | no | yes |
| C1 (n ↦ 2n) | 1 | — | — | yes |
| C2 TWIN98 (8 letters) | 1 | no | no | yes |
| C2 full (3u ± 1)/2 relay | 1/2 (odd u) | no | no | yes |
| C3 relay, vacuum off | 1/4 | no | no | yes |
| C4 B32P | 1/4 | no | no | yes |
| C4 B₅ full | 1 | no | **yes** | no |
| C4 5x+1 | 1 | no | **yes** | no |

The first sorting already shows up here. Every *relay* (no halving letter) is a family of orthogonal partial injections. Every machine *with* a halving letter merges orbits, so its letters' ranges collide.

### P0.2 TWIN98 against the pinned relay (PROVED)

- **TWIN98 is total.** Every z ≥ 1 (not just z ≥ 4) has exactly one live letter, and the sum operator is |z⟩ ↦ |⌊(9z + 4)/8⌋⟩.
- **Pinning to d ∈ {−2, +2} kills 6 of the 8 residues** (z ≡ 0, 1, 3, 4, 5, 7). That's the brief's premise, confirmed.

### P0.3 The twisted exchange law (PROVED, checked on every n ≤ 10,000)

L_e ∘ B₍₈,r₎|n⟩ = L_e|8n + r⟩ = |(9(8n + r) + d_e)/8⟩ = |9n + (9r + d_e)/8⟩. That's nonzero only when 9r + d_e ≡ 0 (mod 8). So:

| chart | letter | the one surviving digit r | offset | relation |
|---|---|---|---|---|
| z | L₋₂ | 2 | (18 − 2)/8 = 2 | L₋₂ ∘ B₍₈,2₎ = τ₂ ∘ M₉ |
| z | L₊₂ | 6 | (54 + 2)/8 = 7 | L₊₂ ∘ B₍₈,6₎ = τ₇ ∘ M₉ |
| y | L₋ | 3 | (27 + 5)/8 = 4 | τ₄ ∘ M₉ |
| y | L₊ | 7 | (63 + 9)/8 = 9 | τ₉ ∘ M₉ |
| B32P | L₊ | 7 | (63 − 7)/8 = 7 | τ₇ ∘ M₉ |

Your picture is exactly right: the letter **eats one base-8 digit, refuses the other seven, changes the base to 9, and kicks out a carry**.

- **It stacks.** A word of length k keeps exactly one block of k base-8 digits and acts as τ_{R_W} ∘ M₉ᵏ on everything above it (5,970 checks, 0 failures). That's 400's lift law, now written as an operator identity.
- **TWIN98 keeps every digit.** Σ_e L_e ∘ B₍₈,r₎ = τ_{c(r)} ∘ M₉ for every r, with c(r) = ⌊(9r + 4)/8⌋ = (0, 1, 2, 3, 5, 6, 7, 8). The brief wrote ⌈9r/8⌉ = (0, 2, 3, 4, 5, 6, 7, 8), which is off by one at r = 1, 2, 3. Note the skipped 4: TWIN98's image misses the class 4 mod 9. That is its whole adjoint defect.
- **C1 never changes base.** L = M₂ is literally B₂, so L ∘ B₍₄,r₎ = B₍₈,2r₎, [L, B₂] = 0, and the carry derivation is identically zero.

### P0.4 Where the vacuum has to sit (PROVED)

- **Vacuum off** (negatives allowed): the eigenvalue-1 basis states of the pinned relay in [−200, 200] are exactly |−5⟩ and |−9⟩. **Vacuum on** (y ≥ 1): none in [1, 100,000].
- **The catch.** In the brief's z-chart, the vacuum n ≥ 1 does **not** remove the ghost. −5 is z = 2, and L₋₂|2⟩ = |(18 − 2)/8⟩ = |2⟩ is an exact positive eigenstate. Only z ≥ 8 (that is, y ≥ 1) removes it. The −9 ghost is z = −2, so that one is removed either way.
- So "finite positive integer states" isn't a chart-free notion. Positivity has to be declared in the chart where 0 is the real floor of the problem.

### P0.5 C4's periodic spans (PROVED by direct orbit)

- B32P: 7 ↦ (63 − 7)/8 = 7, an exact eigenstate.
- B₅: [31, 39, 49, 62], [37, 47, 59, 74], [61, 77, 97, 122] are 4-cycles.
- 5x+1: [13, 33, 83, 208, 104, 52, 26] and [17, 43, 108, 54, 27, 68, 34] are 7-cycles.

---

## E1. The non-commutative structure (`raw/E1_commutators.txt`)

### E1.1 Words are free, and the window shows the death (PROVED + MEASURED)

**Freeness (PROVED).** Suppose Σ c_W W = 0 is a finite relation. Take a longest word W* with c ≠ 0 and pick any n in its domain.
- On n, exactly one word of each length is nonzero: the prefixes of n's own itinerary.
- They send n to y₁ < y₂ < … (every live step increases y, since (9y + 5)/8 > y for y > −5 and (9y + 9)/8 > y for y > −9).
- So the images are distinct basis states, and c_{W*} = 0. That's a contradiction.

So the relay generates a **free** semigroup with no linear relations at all. Checked: distinct words of length m ≤ 10 have distinct domain classes mod 8^m.

**Truncated rank** (number of length-m words W with P_N W P_N ≠ 0):

| m | N = 2¹⁰ | 2¹² | 2¹⁴ | 2¹⁶ |
|---|---|---|---|---|
| 1–3 | 2, 4, 8 | 2, 4, 8 | 2, 4, 8 | 2, 4, 8 |
| 4 | 3 | 11 | 16 | 16 |
| 5 | 1 | 3 | 8 | **32** |
| 6 | 0 | 0 | 1 | 7 |
| 7 | 0 | 0 | 0 | 1 |
| 8 | 0 | 0 | 0 | 0 (one word alive, image above N) |
| ≥ 9 | 0 | 0 | 0 | 0 |

Full rank 2^m holds exactly while 8^m is comfortably below N, then it collapses. Inside [1, 2¹⁶] every state dies within **8** steps. That's the window version of local nilpotency (E3).

### E1.2 The cross-commutator never cancels (PROVED)

Your disjoint-domain observation is right, and it closes completely.
- L₋L₊|n⟩ ≠ 0 needs n ∈ dom L₊, and L₊L₋|n⟩ ≠ 0 needs n ∈ dom L₋. Those domains are disjoint, so **the two products are never both nonzero**.
- So [L₋, L₊] is a signed partial isometry: each column holds one ±1 or nothing.

| chart | L₋L₊ lives on | L₊L₋ lives on | support density | n < 2¹⁶ with both nonzero |
|---|---|---|---|---|
| y | 23 mod 64 | 27 mod 64 | 1/32 | 0 |
| z | 30 mod 64 | 34 mod 64 | 1/32 | 0 |
| B32P | 39 mod 64 | 27 mod 64 | 1/32 | 0 |

The brief's "one 64-class each" is confirmed. The C4 control B32P has exactly the same commutator shape.

### E1.3 Orthogonality and the adjoint defect (PROVED)

**The orthogonal-domain lemma, in full.**
- Disjoint domains give L_a L_b* = 0.
- Disjoint ranges give L_a* L_b = 0.
- Both hold for every relay. For the y-chart the ranges are 4 mod 9 (L₋) and 0 mod 9 (L₊). For the z-chart they're 2 and 7 mod 9.

**The adjoint defect** [L*, L] = L*L − LL* = P_dom − P_ran. It measures how far L is from being a bijection:

| system | domain density | range density | defect |
|---|---|---|---|
| target relay (y or z) | 1/4 | 2/9 | dies on 3/4, unreachable on 7/9 |
| **C4 B32P** | **1/4** | **2/9** | **identical** |
| C2 TWIN98 | 1 | 8/9 | total, misses 4 mod 9 |
| C2 3/2 relay | 1/2 | 1/3 | total on odd u |
| 3/2 ceiling ring | 1 | 2/3 | total |

The target and B32P are indistinguishable here. B32P has a positive fixed point, and the target (conjecturally) has none. **The adjoint defect cannot see positive eternal orbits.** It sees only densities, and densities are local data mod 8 and mod 9.

### E1.4 The carry derivation δ_e = L_e S₂op − S₂op L_e (MEASURED, every n ≤ 2²⁰ in each domain)

δ_e|n⟩ = (S₂(n) − S₂(L_e n))|L_e n⟩, so δ_e is L_e weighted by the bits a step destroys.

| letter | mean ΔS₂ per step | range |
|---|---|---|
| y-chart L₋ | −0.556 | −10 … +7 |
| y-chart L₊ | −1.556 | −18 … +7 |
| z-chart L₋₂ | **+0.444** | −9 … +9 |
| z-chart L₊₂ | −0.556 | −9 … +9 |
| B32P L₊ | −1.556 | −10 … +8 |
| C1 M₂ | **0 exactly** | 0 |

- **The carry derivation is chart-dependent.** The same letter (y-chart L₋ against z-chart L₋₂) has mean −0.556 in one chart and +0.444 in the other. That makes it a property of how we write the numbers, not of the dynamics.
- The negative means in the y-chart are the input tax at work. A domain of 3 or 7 mod 8 pre-loads 2 or 3 one-bits at the bottom, and the step spends them. Over m steps that pre-loading *is* τ_m*.
- C1 is the only system where δ ≡ 0. That one does separate: it is the cleanest algebraic statement of "commensurable".

### E1.5 The doubling commutator [L_e, B₂] (PROVED)

| letter | L_e B₂ lives on | B₂ L_e lives on | cancellations below 2¹⁶ |
|---|---|---|---|
| y-chart L₋ / L₊ | **nothing** (domains are odd) | 3, 11 / 7, 15 mod 16 | 0 |
| z-chart L₋₂ / L₊₂ | 1 mod 4 / 3 mod 4 | 2, 10 / 6, 14 mod 16 | 0 |
| C1 M₂ | everything | everything | **all** ([L, B₂] = 0) |

So the target's letters don't commute with doubling at all, while C1 commutes exactly. In the y-chart, L_e B₂ = 0 outright, because doubling lands you in an even class the relay never reads.

---

## E2. Norms, eigenstates and the two-time cost

### E2.1 The one-sided norm is infinite at every depth (PROVED; `raw/E2_spectrum.txt`)

Your "WAIT" was exactly right. ‖L^m‖_{ρ→ρ} = sup over n of ρ^{S₂(L^m n) − S₂(n)} blows up.

**Proof.**
- Take any branch whose last letter is L₋. Its image class R mod 9^m is ≡ 4 (mod 9), so it is prime to 3.
- 2 has order 2·3^{2m−1} mod 9^m, so it hits every class prime to 3. I checked this for m ≤ 10; it follows from 2⁶ − 1 = 63 not being divisible by 27.
- So 2^K ≡ R (mod 9^m) for infinitely many K. The preimage n = r + 8^m·t with t = (2^K − R)/9^m lands exactly on L^m n = 2^K.
- S₂ is submultiplicative and 2^K − R has at least K − bitlen(R) one-bits, so S₂(t) ≥ (K − bitlen R)/S₂(9^m) → ∞.
- So S₂(n) − 1 → ∞, and the ratio is unbounded. ∎

Exhibits (every one verified by running the relay):

| m | branch | K: S₂(n) for the preimage n of 2^K |
|---|---|---|
| 1 | L₋ | 8: 5, 14: 8, 20: 11, 26: 14 |
| 2 | L₊L₋ | 20: 10, 74: 37, 128: 64, 182: 91 |
| 4 | L₋L₊L₊L₋ | 560: 280, 4934: 2467, … |
| 6 | L₋L₊L₊L₊L₊L₋ | 186212: 93218, … |

In the y-chart, words ending in L₊ land in multiples of 9 and can never hit a power of 2. So exactly half the branches carry the blow-up. In the z-chart both letters' images are prime to 3, so every branch does.

### E2.2 Eigenstates with the vacuum on and off (PROVED)

- **Vacuum off:** over all 8,190 words of length ≤ 12, the only integer periodic points are −5 and −9. Every periodic point is S/(8^k − 9^k) < 0.
- **Vacuum on:** L_pin^m v = v has no nonzero finite-support solution. Look at the largest state in the support of v: it moves strictly up, so it can't be matched.
- **C2:** TWIN98 kills nothing (L^m|z⟩ ≠ 0 forever). **C4:** B32P has |7⟩ as an eigenstate; B₅ and 5x+1 have invariant cycle spans (P0.5).

### E2.3 The two-time carry cost on the target (PROVED decomposition, COMPUTER-ASSISTED table)

**Decomposition.**
- On a depth-m branch, every survivor is n = r + 8^m t, with r < 8^m the branch residue, and its image is L^m n = R + 9^m t (lift law).
- Since r < 8^m, its bits don't touch 8^m t, so S₂(n) = S₂(r) + S₂(t). Therefore

  Δ_m = min over the 2^m branches of [ S₂(r) + μ ],  μ = min over t ≥ 0 of S₂(t) + S₂(R + 9^m t) ≥ 1.

- **S₂(r) is 400's tax.** Its minimum over branches is τ_m*. So **Δ_m ≥ τ_m* + 1 always**.
- **μ = 1 and μ = 2 are decidable exactly.** μ = 1 iff R is a power of 2 (t ≥ 1 already costs 2). μ = 2 iff S₂(R) = 2, or t = 2^a with R + 9^m 2^a = 2^b. Matching powers of 2 forces a = v₂(R), which leaves oddpart(R) + 9^m being a power of 2.
- **Every other branch costs ≥ S₂(r) + 3.** The branch tree (`relaytree410.c`, 2³¹ nodes in 58 s, u128 arithmetic) decides μ ≤ 2 on every branch to m = 30. From m = 6 on, no branch has μ ≤ 2, so Δ_m ≥ τ_m* + 3.

| m | τ_m* (400 to 22, new 23–30) | Δ_m bracket | t = 0 value | window ≤ 2²⁰ | z-chart t = 0 |
|---|---|---|---|---|---|
| 1 | 2 | **3** | 3 | 3 | 4 |
| 2 | 4 | **6** | 6 | 6 | 6 |
| 3 | 4 | **6** | 6 | 6 | 7 |
| 4 | 6 | [9, 10] | 10 | 10 | 8 |
| 5 | 6 | **9** | 9 | 9 | 10 |
| 6 | 8 | [11, 14] | 14 | 14 | 12 |
| 8 | 9 | [12, 19] | 19 | 19 | 12 |
| 10 | 10 | [13, 21] | 21 | 21 | 17 |
| 15 | 14 | [17, 30] | 30 | — | 17 |
| 20 | 17 | [20, 37] | 37 | — | 28 |
| 22 | 18 | [21, 39] | 39 | — | 29 |
| 25 | **20** | [23, 42] | 42 | — | 34 |
| 28 | **22** | [25, 50] | 50 | — | 35 |
| 30 | **22** | [25, 51] | 51 | — | 45 |

- **A t-search didn't move a single upper bound.** I tried t < 2¹² and every t of weight ≤ 3 below 2⁴⁸ on every branch with S₂(r) ≤ τ_m* + 2. The t = 0 representative always won.
- **The y- and z-charts disagree by up to 12 bits** (m = 8: 19 against 12). The two-time cost is not chart-invariant either. The input tax τ_m* is chart-free in the sense that matters (400's K2.1).
- **Bonus: the carry tax to m = 30.** τ_m* = 18, 19, 20, 20, 21, 22, 22, 22 for m = 23..30. Against a random-residue model (2^m live residues among 8^m, so the cheapest sits at the smallest w with 2^m·Σ_{i≤w} C(3m, i) ≥ 8^m), the excess τ_m* − model reads +3 to +5 from m = 8 to 27, then +6, +5, +5. **The excess is flat**, not growing. That answers 400's weld #1 at m = 30: so far the relay is exactly as thin in bits as chance plus a constant bottom-bit bias. That fits 400's mean-weight offset of +2.5.

### E2.4 The two-time norm across the gauntlet (MEASURED; `raw/E2_window_*.txt`, `raw/E2_lowweight_*.txt`)

Windowed Δ_m(2²⁰) (every n ≤ 2²⁰), plus the no-window low-weight upper bounds where they say more:

| system | m = 1 | 5 | 10 | 20 | 40 | 100 | 200 | verdict of "Δ bounded?" | truth |
|---|---|---|---|---|---|---|---|---|---|
| C1 n ↦ 2n | 2 | 2 | 2 | 2 | 2 | 2 | 2 | bounded | eternal ✓ |
| C3 ghost cylinder | ≥ 3m: 3 | 15 | 30 | 60 | 120 | … | … | → ∞ | no positive ✓ |
| C4 B32P | 3 | 6 | 6 | 6 | 6 | 6 | 6 | bounded | eternal ✓ |
| C4 B₅ odd-return | 4 | 5 | 5 | 4 | 5 | 5 | | bounded (31's cycle) | eternal ✓ |
| C4 5x+1 odd-core | 5 | 4 | 5 | 4 | 5 | 5 | | bounded (17's cycle) | eternal ✓ |
| **C2 3/2 relay** | 4 | 4 | 6 | 7 | **12** | **27** | **52** | **climbs** | **eternal ✗** |
| C2 TWIN98 | 3 | 3 | 2 | 4 | 4 | 8 | 14 | climbs slowly | eternal (✗ eventually) |
| target relay | 3 | 9 | [13, 21] | [20, 37] | dead in window | | | → ∞ (≥ τ* + 3) | ? |
| 3x+1, vacuum {1, 2, 4} cut | 2 | 2 | 2 | 3 (window) | 3 | | | **2 forever via 2^(m+3)** | trivial shadow |
| 3x+1 odd-core | 4 | 4 | 5 | 6 | 6 | 7 | | climbs very slowly | ? |

(The 3/2-relay entries past m = 40 come from the exact big-integer low-weight search. The numpy window drops overflowing orbits there, so I don't use it past 40.)

**Reading it:**
- **C1, C3, C4 behave as the brief hoped.** C1 sits at 2 forever, the ghosts pay ≥ 3m, and the C4 cycles hold their cost fixed (6, 10, 4).
- **C2 breaks the key.** On the full 3/2 relay every odd u ≥ 3 is eternal (356's L1), yet the cheapest two-time cost climbs about 0.26 bits per step. TWIN98 climbs about 0.05 per step. Why (HEURISTIC):
  - An eternal orbit's output grows by log₂(p/q) bits per step, and a random number's weight grows with its length.
  - For Δ_m to stay bounded, you'd need an infinite supply of (low-weight input, low-weight output) pairs m steps apart.
  - Counting pairs with total weight ≤ w gives an expected number like (m·log₂λ)^w·2^{−m·log₂λ}, which goes to 0 for any fixed w.
  - So **the output penalty punishes any growing orbit, eternal or not.**
- **The pre-loaded carry dump comes back through the halving letter.** With 3x+1's vacuum cut at {1, 2, 4}, n = 2^(m+3) survives m halvings at cost 1 + 1 = 2 for every m (PROVED). That's the same trivial shadow that 400's K2.1′ had to cut. The symmetrization only blocks it on relays, which have no halving letter.
- **Odd cores don't separate in the window.** 3x+1's odd-core cost creeps from 4 to 7 by m = 100. The 5x+1 and B₅ odd-cores sit at 4–6, held by their cycles. At window scale that's not a separation; it's the same number band.

---

## E3. Scoreboard and honest critique (`raw/key2d_verify.txt`: 24/24 PASS in 0.6 s)

| key | C1 commensurable | C2 eternal relays | C3 ghosts | C4 positive cycles | score |
|---|---|---|---|---|---|
| Key 1 (skew-adic completion, 356) | — | — | — | — | 0/4 (from 400) |
| Key 2-naive (thinness, 400) | | | | | 1/4 (from 400) |
| Key 2D: orthogonality, freeness, commutator shape, adjoint defect | same as target | same | same | **B32P identical** | 0/4 |
| Key 2D: carry derivation δ ≡ 0? | ✓ (only C1) | — | — | — | separates C1 only |
| Key 2D: one-sided norm | ∞ | ∞ | ∞ | ∞ | 0/4 (infinite everywhere) |
| **Key 2D: two-time norm ρ^{Δ_m}** | ✓ bounded | **✗ decays** | ✓ decays | ✓ bounded | **3/4** |
| Key 2D: local nilpotency of L_pin | ✓ | ✓ | ✓ | ✓ | 4/4, but it *is* the open statement |
| Key 2.0: carry tax τ_m* (400) | ✓ | ✓ | ✓ | ✓ | **4/4** |

**Where Mutation D genuinely turned the lock further than Key 1:**
- **It sees positivity.** Key 1's completion couldn't tell −5 from a positive integer near it. Key 2D's vacuum projector kills the ghost eigenstates, *if* it's placed in the right chart (P0.4). That's real progress on C3.
- **It turns "survival" into an algebraic statement** that is exactly equivalent to the target: L_pin is locally nilpotent ⇔ no eternal positive orbit. Because the letters are orthogonal partial injections, L_pin|y⟩ is always a single basis state, so nothing cancels and nilpotency is purely about orbits (PROVED).
- **It gives the cleanest derivation of 400's tax.** The exchange law L_e ∘ B₍₈,r₎ = [r = r_e]·τ ∘ M₉ says each step *reads and fixes one base-8 digit*, and the word law stacks those. The tax is the bit-weight of the digits the word forces you to pre-load.

**Where it still jams:**
- **The non-commutative structure is generic.** Every relay has orthogonal letters, a free word semigroup and a non-cancelling commutator. TWIN98 and B32P have it too, so the skew doesn't carry the arithmetic.
- **The symmetrized norm adds the wrong half.** Δ_m = (input tax) + (output cost). The input half is 400's τ_m*, which already scores 4/4. The output half grows on *every* expanding orbit, which is why C2 fails.
- **What stays OPEN:**
  - τ_m* → ∞ on the pinned relay (⇔ Δ_m → ∞ on the target ⇔ L_pin locally nilpotent ⇔ the empty cell's relay has no eternal positive orbit).
  - Also open: whether Δ_m → ∞ on TWIN98 and the 3/2 relay (an exponential-Diophantine finiteness), and the exact Δ_m for m ≥ 6 (needs μ = 3 decided).

**What Key 2.1 / Key 3 should mutate next:**
- **Drop the output side; keep the operator language.** Use the *input-weighted* norm ‖L^m P_w‖, where P_w projects onto inputs of weight ≤ w. Then "‖L^m P_w‖ = 0 for m > M(w)" is exactly "τ_m* > w". That's 400's tax as an operator statement, and it scores 4/4.
- **The question that would actually move the lock** is whether M(w) can be bounded by an algebraic argument. That would be the operator version of "the relay can't keep reading cheap digits": a bound on how many consecutive base-8 digit blocks a weight-w number can supply that all satisfy the exchange law's one-digit condition.

---

## Controls (`raw/P0_identities.txt`, `raw/key2d_verify.txt`, `raw/harness.txt`)

| control | result |
|---|---|
| 400's τ_m* table, m = 1..22, from a new C tree | identical at every m (2, 4, 4, 6, 6, 8, 8, 9, 10, 10, 11, 11, 12, 13, 14, 14, 15, 16, 16, 17, 17, 18) |
| TWIN98 totality, z ≤ 10,000 | one live letter per z ✓ |
| C1 [L, B₂] = 0 and δ ≡ 0 | ✓ (n < 2¹⁴; δ over 2²⁰ states) |
| C3 vacuum off / on | eigenstates {−9, −5} / none ✓ |
| C4 cycles | B32P 7, B₅ 31 / 37 / 61, 5x+1 13 / 17 ✓ |
| exchange law, lift law | every n ≤ 10,000 in three charts, plus 5,970 word checks, 0 failures |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |
| `namescan367.py` on both `.md` files and all scripts and raw files | NAME SCAN CLEAN |

## Audit 269 placement

| bucket | what landed |
|---|---|
| **A** (local / meta) | twisted exchange and lift laws as operator identities; orthogonal partial injections; word freeness; never-cancelling commutator; local nilpotency ⇔ target (all PROVED) |
| **B** (heights) | the one-sided norm is infinite (PROVED); Δ_m = min [S₂(r) + μ] with τ_m* the input half (PROVED); brackets to m = 30 |
| **C** (statistics) | carry derivation means, chart-dependent (MEASURED); C2's two-time cost climbs about 0.26 / 0.05 bits per step (MEASURED, HEURISTIC reason) |
| **D** (finite window) | τ_m* to m = 30; window [1, 2²⁰] for thirteen systems; every y ≤ 2¹⁶ dies within 8 steps |
| **Empty cell** | **Still empty.** Key 2D restates it as local nilpotency of L_pin and doesn't prove it. |

## Status ledger

| claim | tag |
|---|---|
| Exchange law L_e ∘ B₍₈,r₎ = [r = r_e] τ_c ∘ M₉ (both charts, B32P); lift law for words | PROVED (+ checked) |
| TWIN98 offset is ⌊(9r + 4)/8⌋, not ⌈9r/8⌉ | PROVED (premise corrected) |
| The vacuum n ≥ 1 in the z-chart keeps the ghost as \|2⟩; y ≥ 1 is needed | PROVED (premise corrected) |
| Relay letters are orthogonal partial injections; halving machines aren't | PROVED + COMPUTER-ASSISTED |
| Word freeness; [L₋, L₊] never cancels, density 1/32 | PROVED |
| Adjoint defect densities 1/4, 2/9 identical on target and B32P | PROVED |
| Carry derivation means (chart-dependent) | MEASURED |
| One-sided weighted norm infinite for every m ≥ 1 | PROVED |
| Only integer periodic points −5, −9 (words ≤ 12); no positive eigenvector | COMPUTER-ASSISTED / PROVED |
| Δ_m = min [S₂(r) + μ]; μ ≤ 2 decided exactly; Δ_m ≥ τ_m* + 3 (m ≥ 6) | PROVED |
| Δ₁,₂,₃,₅ = 3, 6, 6, 9; brackets to m = 30 | COMPUTER-ASSISTED |
| τ_m* for m = 23..30; flat excess over the random model | COMPUTER-ASSISTED / MEASURED |
| Two-time cost climbs on C2 | MEASURED (upper bounds) + HEURISTIC |
| 3x+1 with halving: Δ = 2 forever | PROVED |
| Two-time key 3/4, tax 4/4 | COMPUTER-ASSISTED (24/24) |
| τ_m* → ∞; Δ_m → ∞ on C2; exact Δ_m for m ≥ 6 | **OPEN** |

## What I'd weld next

1. **The input-weighted operator norm ‖L^m P_w‖.** It's 400's tax in operator dress and keeps the 4/4 score. The interesting quantity is M(w), the last depth at which a weight-w input survives. Measure M(w) for w ≤ 25 from the tree. If M(w) grows linearly in w with a stable slope, that slope is the exact "digits per bit" exchange rate of the relay.
2. **Decide μ = 3 exactly.** For the handful of minimal branches at each depth this means R + 9^m·2^a = 2^b + 2^c and R + 9^m(2^a + 2^b) = 2^c. Matching powers of 2 shrinks both to one free exponent each, and then a mod-9^m order argument might finish them. That turns the Δ_m brackets into exact values and settles how much of the "≥ τ* + 3" is real.
3. **A digit-supply lemma.** The exchange law says each relay step needs the *next* base-8 digit of the input to be one specific value given the carry. A weight-w integer has at most w nonzero bits, so it can feed only boundedly many "forced nonzero digit" demands. Count how many forced digits along a word must be nonzero: if every length-m word forces at least c·m nonzero base-8 digits, τ_m* ≥ c·m follows directly. That's the operator ring's best shot at the empty cell, and it uses exactly the structure this build exposed.
