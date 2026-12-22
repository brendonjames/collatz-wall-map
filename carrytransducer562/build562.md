# Build 562: carry transducer (Lock 5a ↔ 5b, rung 1)

**Short version: the bit-desert equivalence is PROVED, and the prefix tree behind it is a real, exact object. But it is not yet a new all-d floor, and the carry envelope at rung 1 hits the same wall as everything else.**

Here is what holds.

- **The equivalence (PROVED).** "No positive start free-runs for ever" ⟺ m_K → ∞ ⟺ C(e) < ∞ for every e ⟺ τ_d* → ∞. There is no growth-rate assumption anywhere. The proof is a finite-branching prefix tree of low-weight starts.
- **The tree (COMPUTER-ASSISTED).** I built it exactly to weight 28 (1.2 million nodes at the last level). It reproduces the certified τ_d* table at every d = 1..40, using no lookahead tables and no budgeted search. It also gives an any-size statement: **no positive start of binary weight ≤ 28 free-runs more than 40 steps.**
- **The carry transducer (PROVED).** It writes the W-cube corner one octal digit at a time with a carry that lives in [0, 1). Build 557's top digit is just −B_d mod 8. The weight law holds with a small correction (c(1) = 2, not 1). On B32P the ghost corner is the all-ones word, sitting at weight 1 on digit 5 at every depth.

And here is what does not hold.

- **The all-d floor is not new.** Because τ_d* never decreases, the archive's τ_86* = 53 already gives τ_d* ≥ 53 for every d ≥ 86. The tree's floor at weight 28 is weaker than that.
- **Worst-case carry envelopes are stuck at 1 (PROVED, by witnesses).** For the rung-1 F_1 mass, at k = 1, 2, 3 there is a carry residue that sends every leaf of the k-step window to the one digit with ψ = 1.
- **The measured F_1 mass behaves.** At x = ρ² = 16/49 it sits in [0.226, 0.261] for d = 16..28, against the target 0.5686, but that is MEASURED and not PROVED.

No 6/7 claim. The verifier gives **24 PASS, 0 FAIL** (`raw/verify.txt`).

---

## Stage A0: what the referee actually asks

The scoring rows in `milestone551/scripts/key71_arena.py` (inherited from `key7arena521/KEY7_SPEC.md`) say:

- **Lock 5a:** "ladder to 64, over-delivery bound, relay-universal invariants; **slope 2 for all K OPEN**". The 7.1 row adds "ladder to 72; all-K slope 2 … still open".
- **Lock 5b:** "drain theorem, period theorem, τ_m* to 86; **uniform injection OPEN**". The sentence underneath, from Build 514, is "θ < θ* and γ_tail ≥ θ/4 **for all d**, i.e. the uniform shell law".

Both are workshop ½ today. The verifier checks that these sentences are quoted verbatim.

One thing to keep straight: Lock 5a asks for **slope 2**, meaning log2 m_K ≥ 2K − c for every K. That is much stronger than m_K → ∞. The equivalence below links the qualitative statements only.

## Stage A: the bit desert

### The weight identity and the cube condition (PROVED)

- T = 4W0 − 5 = 3 + 4(W0 − 2). The 3 = 0b11 sits below bit 2, so S_2(T) = 2 + S_2(W0 − 2), with no carry possible. Checked W0 = 2..199,999 and 20,000 random W0 < 2^200.
- freerun(T) ≥ K depends only on T mod 2^(3K−1), because step s reads y_s mod 8. Exhaustive for K = 1..6.

### The prefix lemma (PROVED)

Write T = 3 + Σ_(i=1..r) 2^(a_i+2) with a_1 < … < a_r. Let T^(j) be the first j bits (T^(0) = 3), and suppose freerun(T) ≥ d.

T − T^(j) is divisible by 2^(a_(j+1)+2). With K = min(d, ⌊(a_(j+1)+3)/3⌋) we get 3K − 1 ≤ a_(j+1) + 2. So T^(j) ≡ T mod 2^(3K−1), and freerun(T^(j)) ≥ K. That means one of two things:

- **either** freerun(T^(j)) ≥ d already, so a lighter start does the job;
- **or** a_(j+1) ≤ 3·freerun(T^(j)) − 1.

Two small fixes to the hand calculation in the prompt (yes-and, the idea is exactly right):

- The cap is **3F − 1**, not 3F − 2. ⌊(a+3)/3⌋ ≤ F ⟺ a ≤ 3F − 1. The cap is hit exactly on 324,516 of the 676,308 prefix steps checked below 2^22, so it is sharp. For example, T = 27 has a = (0, 2), and T^(1) = 7 has freerun 1, so a_2 = 2 = 3·1 − 1.
- **freerun(7) = 1, not 2.** 7 → 9, and 9 ≡ 1 mod 4.

So at weight 3 nothing dies yet. The desert opens a little later than the hand sketch said, but it does open.

Audit: every T ≡ 3 mod 4 below 2^22, every prefix with smaller free run (676,308 prefix steps), gives 0 violations.

### The equivalence (PROVED)

The following are equivalent on B₃,₂:

1. no positive integer free-runs for ever;
2. m_K → ∞;
3. C(e) < ∞ for every e;
4. τ_d* → ∞.

- **(1) ⟺ (2) ⟺ (3).** m_K never decreases. If it stays bounded, some y below the bound free-runs at least K steps for infinitely many K, which means for ever. Statement (3) is (2) read shell by shell.
- **(4) ⇒ (1).** If y ≥ 1 is eternal, then y mod 8^d (nonzero, since y ≡ 3 mod 4) survives depth d with weight ≤ S_2(y). So τ_d* stays bounded.
- **(1) ⇒ (4), via the prefix tree.**
  - Level 0 is the node 3. A node with last bit a and finite free run F has children at bits b with a < b ≤ 3F − 1.
  - If (1) holds, every F is finite, so every level is finite.
  - Let D_max(r) = the largest free run on levels 0..r. If a start of weight 2 + r free-runs F steps, apply the lemma with d = F. The first prefix that already reaches F (or T itself) is a tree node. So F ≤ D_max(r).
  - That means **τ_d* ≥ 3 + r for every d > D_max(r), at every size of start.** Since every node is itself a survivor, τ_d* = min{2 + j : some node on level j reaches d} exactly.

### The tree (COMPUTER-ASSISTED, exact integers)

| r | weight | nodes on level r | M(r) | D_max(r) |
|---|---|---|---|---|
| 0 | 2 | 1 | 1 | 1 |
| 2 | 4 | 3 | 3 | 3 |
| 6 | 8 | 33 | 7 | 7 |
| 10 | 12 | 246 | 13 | 13 |
| 14 | 16 | 2,037 | 19 | 19 |
| 18 | 20 | 17,564 | 26 | 26 |
| 22 | 24 | 145,705 | 33 | 33 |
| 24 | 26 | 423,245 | 37 | 37 |
| 26 | 28 | 1,226,427 | 40 | 40 |

The full table, with the smallest start reaching M(r) on every level, is in `raw/A.txt`. Some results:

- τ_d* read off the tree equals the 478/516 certified table at **every d = 1..40**. The verifier rebuilds the tree independently by depth-first search to level 18 and brute-forces τ_d for d ≤ 7.
- **Any-size statement:** no positive start of binary weight ≤ 28 free-runs more than 40 steps. So τ_d* ≥ 29 for every d > 40.
- **Growth:** the level sizes settle at **×1.70 per extra bit** from about r = 10 on. Depth per bit settles near 1.5. That is a weight-per-depth slope of about 0.7 at this range, drifting toward the 0.62 of τ_86* = 53.

**The honest comparison.** τ_d* is non-decreasing, so 516's τ_86* = 53 already gives τ_d* ≥ 53 for all d ≥ 86. A tree to weight 28 can't beat that. Reaching weight 53 would need about 1.70^25 ≈ 6·10⁵ times as many nodes as level 26, around 7·10¹¹ on the last level alone. So the "highest possible all-d floor" is still the archive's 53.

What the tree adds is a second, independent certifier and the reason the floor exists. Each level is finite **only because every node has finite free run**, and that is Lock 5a. The desert is a statement about the ladder, read through binary weight.

The coarse version, which uses the ceiling table instead of exact free runs (a_(j+1) ≤ 3C(e_j) − 1), runs off the table after 7 levels and is far looser: depth bounds 3, 5, 9, 15, 24, 37, 57. One shell ceiling per bit is too generous.

### Controls on the tree

- **B32P:** freerun(7) = ∞, so level 1 already has an infinite node and the tree explodes. τ^B32P = 3 at every depth (brute force d = 2..4).
- **B32P with the ghost and its halo class stripped (T ≢ 7 mod 512):** the cheapest depth-4 survivor still has weight 5, which is below B32's 6. Stripping the ghost does not restore the floor.
- **TWIN98:** 3 itself is a positive fixed point (step(3) = 3, weight 2), so the tree is infinite at level 0.
- **Ghosts −5 and −9:** negative, outside the tree.
- **B52:** the lemma and the equivalence are relay-universal. Nothing is claimed about which relay has finite C(e); that is the whole of Lock 5a.

## Stage B: the base-9 carry transducer

### The machine (PROVED; exhaustive check d = 2..14, 16,382 masks, 0 mismatches)

Start with B_1 = 0. Then for each step:

- Q_s = (−B_s − ε_(s−1)) mod 8
- B_(s+1) = (9B_s + ε_(s−1) + 9^s·Q_s)/8

Its properties:

- **Invariant:** Σ_(j<s) Q_j 8^(j−1) + Σ_(t≤s−2) ε_t 8^t/9^(t+1) = 8^(s−1)·B_s/9^(s−1). So w_d = Σ Q_s 8^(s−1) is the W-cube corner, written low digit first, and B is the carry.
- **[0, 1) carry:** with u_s = B_s/9^(s−1), we have u_(s+1) = (Q_s + u_s + ε 9^(−s))/8, so 0 ≤ B_s ≤ 9^(s−1) − 1. Read backwards, u_s ≈ 0.Q_(s−1)Q_(s−2)… in base 8. The carry's real-place position is the reversed digit string, and its 2-adic low digit is the next Q.
- **Top digit:** Build 557's q(w) = (−B_d) mod 8.
- **Zero-borrow weight law:** S_2(w − 2) = c(s0) + Σ_(s>s0) pop(Q_s), where s0 is the first 1.
  - c(s0) = 3s0 − 2 for s0 ≥ 2.
  - **c(1) = 2**, because 7 − 2 = 5 = 0b101. The prompt's 3s0 − 2 is one short there.
- **Sibling law:** flipping the last letter moves the top digit by d − 1 mod 8 when the last digit is ≥ 1, and by d − 2 when it is 0. This is 557's top-switch flip in carry language.
- **B32P:** Q_s = (3ε − B_s) mod 8 and B_(s+1) = (9B_s − 3ε + 9^s Q_s)/8. The carry stays in [0, 1). The ghost corner w = 3 is the all-ones word at every depth, at weight S_2(1) = 1 on top digit 5. That is 557's frozen q = 5 spike, now explained.

### Rung 1 without ρ⁴: the envelope (PROVED failure)

The rung-1 mass π^(x)(F_1) at x = ρ² = 16/49 is the weighted mean of ψ(q): ψ(0) = 1/(1+x), ψ(1) = 1, ψ(2) = x/(1+x), and 0 otherwise. With zero character energy, growth needs π < τ_1*(0) = 0.5686.

**The k-step envelope.** The last k digits of a corner depend only on B_(d−k) mod 8^(k+1) and the phase 9^(d−k) mod 8^(k+1). The maximum over carry residues of the window's ψ-average would be an all-d bound if it ever dropped below the target.

It doesn't:

| k | worst envelope | witness (phase, carry) | states sending all leaves to q = 1 |
|---|---|---|---|
| 1 | **1** | (1, 6) mod 64 | 8 of 512 |
| 2 | **1** | (1, 49) mod 512 | 55 of 32,768 |
| 3 | **1** | (2225, 10) mod 4096 | 342 of 2,097,152 |

The bad states are rare, but they exist at every k I tried. The mechanism is the sibling law: at d ≡ 1 or 2 mod 8 both children can share a top digit, and a run of carries landing on −B ≡ 1 stacks the whole window on q = 1.

This is the rung-1 face of Build 556's wall: a residue hugging the ghost looks like the ghost. A k-step window can't see past 8^(k+1), and the carry's real-place position is exactly what it throws away.

### What the real place does (MEASURED, exact per depth)

- The transducer rebuilds 557's weighted top-digit histograms exactly at every d = 2..16.
- π_d(F_1) matches Build 554's walked tree exactly (checked at d = 10, 14).
- Values from 557's histograms, d = 16..28: π ∈ **[0.2262, 0.2611]**. The largest value overall is d = 9 (0.4071), a depth ≡ 1 mod 8, exactly where the sibling law lets children coincide. The spike fades with depth (0.2366 at d = 17, 0.2262 at d = 25).
- The joint law at d = 18 of (the real-place interval of the carry, top digit q): P(q ∈ {0,1,2} | interval) ranges over 0.29..0.48 against the uniform 0.375. The interval tilts the top digit but never pins it.

So the rung-1 claim needs one sentence: **the 2-adic low digit of the carry stays only weakly coupled to its real-place position, uniformly in d.** It is MEASURED to d = 28 and not PROVED. Worst-case residue arguments cannot prove it, because the bad residues exist. A proof has to show that the real place keeps the carry away from them.

## Controls (verifier)

- **C1 (4/2) and 5x+1:** the harness selftest passes.
- **C2 (TWIN98):** has the positive fixed point 3, so τ = 2 for ever.
- **C3:** −5 and −9 are fixed and sit outside the tree.
- **C4:**
  - B32P full: freerun(7) = ∞.
  - B32P stripped: still below the B32 floor.
  - B52: no claim.

## What this buys toward 6/7

- Lock 5a ↔ 5b is now a theorem in its qualitative form: "no eternal positive orbit" and "τ_d* → ∞" are the same sentence. But the referee's 5a asks for slope 2, and 5b asks for the uniform shell law. Neither is touched.
- The rung-1 attack without ρ⁴ is now a clean single sentence: the carry decoupling. It is MEASURED, and worst-case envelopes are PROVED unable to get it.

**Score unchanged: strict 5/7.**

## Next weld

Make the envelope remember the real place. Carry (u_s interval at resolution 8^(−j), B_s mod 8^(k+1)) as the state. Then the bad residues have to be reached through intervals, and the question becomes whether the interval dynamics u → (Q + u)/8 can keep feeding them. That is a finite (8^j × 8^(k+1))-state operator at x = 16/49, with no squaring.

## Files

- `scripts/p562a.py`: lock sentences, equivalence audits, the prefix tree, and the coarse horizon. Output: `raw/A.txt`, `raw/A.json`.
- `scripts/p562b.py`: transducer identities, B32P, envelopes, and measured laws. Output: `raw/B.txt`, `raw/B.json`.
- `scripts/verify562.py`: verifier. Output: `raw/verify.txt`.
- `raw/exitgate.txt`: exit gate.
