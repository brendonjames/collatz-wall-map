# Build 487: the 1,761 and 8,193 polynomials hold for every even n (proved with a carry machine), and the 641 lock cuts the join by 69×

**Folder:** `nafpoly487/`. **Read-only deps:** `reach65537_456/` (the fitted polynomials, the join code, the plants), `multibit425/`, `reposync411/`, `harness294/`.

**Scripts:**
- `scripts/reachauto487.py`: builds the carry automaton, determinises and minimises it, and gives exact path counts.
- `scripts/proof487.py`: turns every 456 polynomial with r ≤ 5 into an all-n statement.
- `scripts/cluster487.py`: the flip-chain hand model for R₃,₁.
- `scripts/jsets487.py`: clock-64 reach sets mod 641, mod 6700417, and jointly.
- `scripts/join487.c`: 456's inside join with the 641 and 6700417 lenses welded on.
- `scripts/verify487.py`

**Raw:**
- `P0_proof_r5.txt` and `.json`
- `P0_cluster_r3.txt`
- `E2_jsets.txt`, `E2_J3_residues.txt`
- `E2_join_K12.txt`, `E2_join_K14.txt`, `E2_plant1_K10.txt`, `E2_plant2_K12.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

- **PROVED (computer-assisted, exact integers, every even n):**
  - R₃,₁(n) = 1 + n(n² − 2n − 4)/2 for every even n ≥ 8. That gives **1,761** at n = 16.
  - R₄,mod3(n) = 1 + n(5n³ − 32n² − 32n + 512)/24 for every even n ≥ 8. That gives **8,193** at n = 16.
  - Both starting points are sharp: at n = 6 the true counts are 63 and 65, while the polynomials give 61 and 63.
- **Bonus:** every one of 456's **30 masked-reach polynomials with r ≤ 5** is proved for all even n from its start. That includes **27,905**, the r = 5 lock 486 just used to kill six-bit stage A. Several rows turn out to hold from n = 2 or 4, earlier than 456 could check.
- **How:** "is v a sum of r powers of 2 mod 2ⁿ + 1 with this many odd exponents?" is answered by a **finite machine reading v's binary digits two at a time**, with the carries as its state.
  - Finite machine means the count obeys a fixed linear recurrence in n.
  - A recurrence of known order that matches a polynomial on that many consecutive n matches it **forever**.
  - The machines are small: 63 states for R₃,₁ and 165 for R₄,mod3.
- **The hand picture (flip chains):** for R₃,₁, the weight-3 residues that one odd exponent can reach are exactly those whose three-term **flip class** contains a one-odd shape. The flip is 2^x + 2^(x+1) ⇄ 2^(x+2) − 2^x. The count is n(n² − 6n + 4)/2, which matches the exact count at every even n from 8 to 30. One flip can set up the next one, which is the chain. Leaving out the chained flips loses exactly n patterns.
- **E2, the 641 lock (MEASURED):**
  - Alone, 641 is an open door: three one-odd powers reach **all 641 residues**.
  - **Jointly with 65537** (one clock-64 wheel feeding both locks), it keeps 16,384 of 42 million residues, a **68.9× cut**.
  - Adding 6700417 (the other factor of 2³² + 1) makes the cut **4.6·10⁸×**.
  - In the real join, the counts go:
    - K = 12: 230,815,080 → **3,362,414** → **0**;
    - K = 14: 14,771,998,052 → **214,426,198** → **48**.
  - 456's K = 16 forecast of 9.5·10¹¹ candidates drops to **about 1.4·10¹⁰** with 641, and to **about 2–3·10³** with 6700417 as well.

## P0 + E1: the proof

### Folding (from 456, kept)

Mod F = 2ⁿ + 1 with n even, 2^(x+n) = −2^x. So a term 2^x is a **signed** power at position x mod n. Its parity is the parity of that position, because n is even. An r-term sum with o odd exponents is a signed-digit word on n cells: the total count of terms is r, and the terms on odd cells number o.

### The carry lemma (PROVED)

> For integers d₀, …, d_{n−1}: Σ dᵢ2ⁱ ≡ 0 (mod 2ⁿ + 1) **iff** there are integers c₀, …, c_{n−1} with d₀ = 2c₀ + c_{n−1} and dᵢ = 2cᵢ − c_{i−1} for i ≥ 1.

**If.** Plug in and telescope:

  Σ dᵢ2ⁱ = Σ cᵢ2^(i+1) − Σ_{i≥1} c_{i−1}2ⁱ + c_{n−1} = c_{n−1}(2ⁿ + 1).

**Only if.** Say Σ dᵢ2ⁱ = k(2ⁿ + 1). Put Sᵢ = Σ_{j≤i} dⱼ2ʲ − k. Then S_{n−1} = k·2ⁿ, so Sᵢ = S_{n−1} − Σ_{j>i} dⱼ2ʲ is divisible by 2^(i+1). Set cᵢ = Sᵢ / 2^(i+1). Then:
- dᵢ2ⁱ = Sᵢ − S_{i−1} gives dᵢ = 2cᵢ − c_{i−1};
- S₀ = d₀ − k gives d₀ = 2c₀ + k;
- c_{n−1} = k.

It is a carry ring with a twist where it closes: the carry leaves position n − 1 and re-enters position 0 with its sign flipped.

**Bounds.** Take dᵢ = (plus terms at i) − (minus terms at i) − bᵢ, where b is the n-bit binary word of the target v ∈ [0, 2ⁿ). Then:
- |dᵢ| ≤ r + 1;
- |k| ≤ r, because |Σ dᵢ2ⁱ| < (r + 1)·2ⁿ;
- cᵢ = (dᵢ + c_{i−1})/2 never leaves [−(r + 1), r + 1].

### The machine

"v is reachable" holds iff some choice of terms and carries closes the ring. Read v's bits two at a time, as an even cell then an odd cell, so the parity is built into the step. The state is (k, carry, terms used so far, odd terms used so far):
- start at carry −k;
- accept when the carry returns to k, exactly r terms are used, and the odd count is allowed by the mask.

All of these are bounded, so this is a **finite nondeterministic machine**.
- Determinise it: 967 subset states for r = 3, 3,758 for r = 4 and 12,481 for r = 5.
- Drop states that can never accept, then minimise. **R₃,₁ needs 63 states and R₄,mod3 needs 165.**

Each residue in [0, 2ⁿ) has exactly one n-bit word, so the count of reachable residues equals the count of accepted words, plus one for the residue 2ⁿ ≡ −1. Negation keeps every mask, so −1 is reachable exactly when 1 is. The machine checks 1's word, and that indicator is eventually constant.

### From the machine to all n (PROVED, computer-assisted)

The accepted-word count is A(m) = s·Mᵐ·acc, where n = 2m and M is the K × K transition count matrix.
- Every M satisfies its own characteristic polynomial, so A obeys a linear recurrence of order K that holds from m = 0.
- A polynomial of degree r in n obeys (x − 1)^(r+1).
- So the difference D(m) = A(m) − (P(2m) − 1) obeys a recurrence of order K + r + 1 with leading coefficient 1.
- If D vanishes on K + r + 1 consecutive m ≥ m₀, the recurrence carries the zero forward forever.

The script computes A(m) exactly with Python integers past that window.

| (r, mask) | minimal states K | window needed | **proved for all even n ≥** | 456 checked from | value at n = 16 |
|---|---|---|---|---|---|
| (3, one odd), R₃,₁ | 63 | 67 | **8** | 8 | **1,761** |
| (3, mod-3 pin: o = 2) | 69 | 73 | 8 | 8 | 1,761 |
| (4, mod-3 pin: o ∈ {1, 4}), R₄,mod3 | 165 | 170 | **8** | 8 | **8,193** |
| (4, any o) | 39 | 44 | 6 | 6 | 13,825 |
| (5, mod-3 pin: o ∈ {0, 3}), the **27,905** of 486 | 453 | 459 | 12 | 12 | 27,905 |
| all 30 rows with r ≤ 5 | 6 – 453 | — | each from its start (2 to 12) | — | `raw/P0_proof_r5.txt` |

**ALL PROVED: True.** No start is later than 456's check point, and several are earlier. For example, (2, o = 1) gives n² + 1 for every even n ≥ 2.

**A labelling note.** For 456's "mod3" mask, the pin comes from 1 + (r − o) − o ≡ 0 (mod 3), so o ≡ 2(r + 1) mod 3. That gives:
- r = 2: o = 0;
- r = 3: o = 2, which has the same count as o = 1 by doubling, the **1,761**;
- r = 4: o ∈ {1, 4}, the **8,193**;
- r = 5: o ∈ {0, 3}, the 457/486 mask.

I first coded "o ≡ 1 mod 3" for every r. The r = 2 row then failed the proof, because the label had meant something else all along. The machine caught it.

**Independent cross-checks (`verify487.py`, 15/15):**
- The carry lemma is tested both ways on 3,000 random vectors.
- The machine counts equal brute-force reach in 103 (r, mask, n) cases.
- A fresh machine is re-proved for both headline rows inside the verifier.

### The hand picture: flip chains (COMPUTER-ASSISTED for n ≤ 30)

Why is it n(n² − 2n − 4)/2? Split by the minimal signed weight w of the residue. Each residue has one cyclic non-adjacent signed form; 456 counted those, and they total exactly F.
- w = 0: 1 (0 = 2^x + 2^x + 2^(x+1+n), with one odd).
- w = 1: all 2n.
- w = 2: all 2n(n − 3).
- **w = 3:** three terms means exactly the minimal shapes. These are tied together by one local move:

  2^x + 2^(x+1) ⇄ 2^(x+2) + 2^(x+n)   (that is, (+,+) adjacent ⇄ (−, ·, +) two apart)

  The left side has exactly one odd exponent. The right side has two of x's parity. So one flip moves o by ±1.

A weight-3 residue is reachable with exactly one odd exponent iff its **flip class** contains a one-odd shape. The count is **n(n² − 6n + 4)/2**, and 1 + 2n + 2n(n − 3) + n(n² − 6n + 4)/2 = R₃,₁(n). This matches at every even n from 8 to 30 (`raw/P0_cluster_r3.txt`).

The chains matter. Take 2¹ + 2³ − 2⁵. Flipping the (3, 5) pair gives 2¹ − 2³ − 2⁴, which has two odd exponents. That flip creates a new opposite-sign pair at (1, 3), and flipping it gives −2¹ − 2² − 2⁴, which has one odd exponent. A model that allows only one flip, straight from the non-adjacent form, comes up exactly **n short** at every n. The largest flip class has size 3, so chains are short, but they are real. The machine proof covers all of this without needing the hand classification to be complete.

## E2: the 641 lock inside the 3-bit weight 4 join

2³² + 1 = 641 · 6700417. Both primes have 2-clock **64**. So the exponents mod 64 drive 65537 (2-clock 32), 641 and 6700417 at once, and 2⁶⁴ ≡ 1 mod N₃ = (2¹⁶ + 1)(2³² + 1).

| set: three powers 2^x, x mod 64, exactly one odd | size | density |
|---|---|---|
| ordered-free multisets | 16,896 | — |
| mod 65537 alone | 1,761 | 2.69·10⁻² |
| mod 641 alone | **641 (all)** | 1 |
| mod 6700417 alone | 15,297 | 2.28·10⁻³ |
| **joint mod 65537 · 641** | 16,384 | 3.90·10⁻⁴, **68.9×** below 65537 alone |
| **joint mod 65537 · 641 · 6700417** | 16,400 | 5.83·10⁻¹¹, **4.6·10⁸×** below |

This is the same lesson as 457 and 486, in a new place. Alone, 641 can't say no to anything. But the wheel that has to satisfy 641 is the **same** wheel that has to satisfy 65537. So jointly the two locks share one key ring, and the 16,896 tuples can only cover a sliver of the 42-million-residue product ring.

**The join (`join487.c`).** It is 456's route B (each left pair probes the 1,761 offsets inside its 2-adic bucket), except that the right pairs in a bucket are counting-sorted by residue mod 65537. That way every 65537 candidate is actually visited and pushed through the next two lenses.

| K | after 65537 (456 regression) | after 641 | cut | after 6700417 | info-law forecast | wall |
|---|---|---|---|---|---|---|
| 10 | 3,614,104 ✓ | 52,596 | 68.7× | — | — | 0.2 s |
| 12 | 230,815,080 ✓ | **3,362,414** | 68.6× | **0** | 0.5 | 3.8 s |
| 14 | 14,771,998,052 ✓ | **214,426,198** | 68.9× | **48** | 32 | 123 s |
| 16 (forecast) | 9.5·10¹¹ | **≈ 1.4·10¹⁰** | 68.9× | **≈ 2–3·10³** | 2,060 | ≈ 35 min, but ≈ 24 GB at this table layout (not run) |

**Notes:**
- The 641 cut matches the density ratio to three digits. The lens behaves like an honest random filter.
- The 48 at K = 14 come as 24 mirrored pairs, (P, Q) and (Q, P), and sit 1.5× above the information-law estimate. They are small-number noise or mild correlation. They are not genuine solutions: free exponents ≥ 16 with a < 2¹⁴ would need exact equality, and these are only residue matches.
- **Controls:** both of 456's planted quadruples pass all three lenses:
  - (5, 8, 41, 100 | 12, 14, 17) at K = 10, where its free exponents clear T = 12;
  - (1001, 2, 3, 998 | 20, 33, 40) at K = 12.

  At K = 12, the first plant fails, correctly, because its free exponent 12 is below T = 14.

**What it buys.** The K = 16 rung of three-bit weight 4 used to promise about 10¹² candidates. Now it promises a few thousand, small enough for the 97 · 414721-style refinement to finish by hand-sized work. The block is memory: 2³⁰ pairs per side at 24 bytes each. Streaming the left side, plus 32-bit residues mod 641 and 6700417 in place of a 64-bit N₃ value, would bring it to about 10 GB. That is the next build's engineering.

## Claim ledger

| claim | tag |
|---|---|
| Carry lemma (negacyclic carry ring) and its bounds | PROVED |
| Reach machine accepts exactly the reachable residues | PROVED (from the lemma) + COMPUTER-ASSISTED cross-check (103 brute-force cases) |
| R₃,₁(n) = 1 + n(n² − 2n − 4)/2 for all even n ≥ 8; R₄,mod3(n) = 1 + n(5n³ − 32n² − 32n + 512)/24 for all even n ≥ 8 | **PROVED (computer-assisted, exact recurrence bound)** |
| All 30 r ≤ 5 rows of 456, including 27,905 | PROVED (computer-assisted) |
| Starts are sharp at n = 6 for both headline rows | COMPUTER-ASSISTED |
| Flip-chain model gives n(n² − 6n + 4)/2 weight-3 hits | COMPUTER-ASSISTED for n = 8…30 (the machine proof is the all-n one) |
| 641 saturated alone; joint 16,384 / 42,009,217; with 6700417, 16,400 / 2.8·10¹⁴ | COMPUTER-ASSISTED |
| Join cuts: 68.6× and 68.9×; 0 and 48 left at K = 12, 14 | MEASURED |
| K = 16 forecast ≈ 1.4·10¹⁰ (641) and ≈ 2–3·10³ (both) | HEURISTIC |
| r = 6 rows; K = 16 three-lens join | OPEN (r = 6 needs about 50k subset states; K = 16 needs the memory rework) |

## Gates

| gate | result |
|---|---|
| `verify487.py` | 15/15 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan | see `raw/namescan.txt` |
| writes outside `nafpoly487/` | none (scratch in `/tmp/v487`) |
