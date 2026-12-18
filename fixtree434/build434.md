# Build 434: the self-encoding tree, its odd heart, and where the drop rule leaks

Folder: `fixtree434/`. Read-only deps: `blocksieve382/`, `skewduality352/`, `skewcarry348/`, `reposync411/`, `harness294/`. Nothing in 1–414 was written to.

The object, rebuilt from scratch. Take the mx+1 map T(y) = (my + 1)/2 for odd y and y/2 for even y. Write down x's parity word d₀d₁d₂…, where d_t is the parity of Tᵗ(x), and read that word back as a binary number π(x). A **self-encoding** point is an x whose parity word *is* x. At depth n, those are the residues with π_n(x) ≡ x mod 2ⁿ. Fix(π_n) counts them.

## The short version

1. **The tree is binary in the harshest way: every node either splits or dies (PROVED).** Adding 2ⁿ to x adds m^U to Tⁿ(x), and m^U is odd. So bit n of π(x + b·2ⁿ) is parity(Tⁿx) ⊕ b. If Tⁿx is even, both children are self-encoding; if it's odd, neither is. There is never exactly one child.
2. **Your (carry, U mod 2) hunch is exactly the right state, and it gives a clean pairing law (PROVED).** Take a splitting node with y = bit 1 of Tⁿx. Its child 0 splits iff y = 0. Its child 1 splits iff y ⊕ [U odd] = 0 when m ≡ 3 mod 4, and iff y ⊕ 1 = 0 when m ≡ 1 mod 4. So:
   - for m ≡ 3 mod 4, an odd-U node has exactly one splitting child, and an even-U node has both or neither;
   - for m ≡ 1 mod 4, every node has exactly one splitting child, which re-derives 382's frozen Fix = 2 in one line.
   The parity rule held on every node to depth 128 with 0 violations.
3. **Everything lives in the odd tree (PROVED).** π(2x) = 2π(x), so x is self-encoding iff x/2 is. That gives **Fix(π_n) = 1 + Σ_{j≤n} O_j**, where O_j counts odd self-encoding residues mod 2ʲ. If the odd tree dies, Fix freezes and 0 is the only self-encoding point.
4. **The odd tree lives forever only for m = 2ʲ − 1 (COMPUTER-ASSISTED for all odd m ≤ 63).** The survivors are m = 3, 7, 15, 31, 63, still alive at depth 400. Every other m dies:
   - 5, 9, 13, 17 die at depth 2;
   - 11, 27, 43, 59 die at 4;
   - 19 dies at **82**, after 1185 odd nodes, so its Fix freezes at **1186**;
   - 35 dies at 51, freezing at 734.
   For those machines this is an exact proof that **0 is the only self-encoding 2-adic point**. 382's "19x+1 grows slowly" was the front half of a tree that dies at depth 82.
5. **Rational self-encoding points beyond 0 and −2ᵏ: yes, there's a second family, 2ᵏ/3 (PROVED).** 1/3 reads its own word: odd, then onto the trivial cycle 1 → 2 → 1. For every m = 2ʲ − 1 there are exactly two odd rational cores, by exhaustive search over all words with preperiod + period ≤ 24, which is 7.7·10⁸ words per machine:
   - **c = −1/(2ʲ⁻¹ − 1)**, word (1 0ʲ⁻²)^∞: −1 for 3x+1, −1/3 for 7x+1, −1/7 for 15x+1;
   - **d = (2ʲ⁻¹ − 1)/(2ʲ − 1)**: 1/3, 3/7, 7/15. One odd step lands d on the integer 2ʲ⁻², which halves to 1 and then rides the machine's own trivial cycle 1 → 2ʲ⁻¹ → … → 1.
   For 3x+1, the complete list up to that word length is **{0} ∪ {−2ᵏ} ∪ {2ᵏ/3}**. Both families are proved for every j.
6. **The growth is quadratic, not exponential (MEASURED).** 3x+1's Fix runs 798 at n = 32, 10,682 at 128, 56,752 at 256 and 152,966 at 384, which is ≈ n². The "doubling every 4 bits" was the early transient. The model is lines plus critical foliage:
   - there are 2n − 1 rational lines at depth n;
   - each line sheds a fresh subtree every level;
   - under fair fresh bits each subtree is critical, so it keeps expected size 1 and survives to age a with chance ≈ 2/a.
   That predicts Fix ≈ n². Data over model is 0.66–1.04 for 3x+1 and 0.73–1.37 for 7x+1, with large wobbles, as critical trees always have. The measured a·(survival share) is 1.5–2.4 for 3x+1 and 7x+1, close to the critical 2. **15x+1 breaks the model**: survival keeps climbing (a·share 4.6 → 6.8) and Fix runs 2.7× over the model (OPEN).
7. **Higher traces: every cycle of every chart has length a power of 2 (PROVED), so periods 3, 5, 6, 7, … simply don't exist.** Tr((M⁽ᵗ⁾)ᵏ) depends only on the 2-part of k. The zeta polynomial of each block is a product of (1 − z^(2ⁱ)) and (1 + z^(2ⁱ)) factors. 3x+1 and the divergent 7x+1 have nearly identical period-2, 4 and 8 counts at N = 20: 1960 vs 2012, 9992 vs 10016, 26608 vs 28880. **The zeta function can't tell convergence from divergence either** (MEASURED).
8. **The drop rule leaks only through a tiny exceptional set (PROVED structure + exact counts).** d_s(x) = 1[Tˢx < x] differs from its parity-only prediction r_s(x) = 1[m^U < 2ˢ] only on a finite set E_s of small x. So its mass on grades ≥ s is exactly 2⁻ᴺ(|E_s| − 2^(s−N)·Σ_r e_r²), which goes to 0.
   - For 3x+1, E_s is **{0, 1, 2} or {0, 1}** (zero and the trivial cycle) for every s ≤ 20 except s = 8. There 3⁵ = 243 sits close to 2⁸ = 256, and E_8 has 8 points up to 25.
   - 5x+1 has the same structure, with resonance blips at s = 7 (5³ = 125 vs 128: 23 points up to 208, which includes its 13-cycle) and s = 14.
   - C1 never drops, so it has zero leak.
   **The order "Tˢx < x" is residue-respecting except on the trivial cycle and near-resonances.** In the 2-adic limit, the grade calculus sees no sign at all.

Checks: `scripts/verify434.py` → 13/13 (`raw/verify.txt`). Harness selftest passed. Lethal controls C1–C4 all passed (`raw/CTRL.txt`).

---

## P0. The tree, its state, and its odd heart

### P0.1 Split or die (PROVED)

Take a self-encoding residue x mod 2ⁿ, using its least representative. Carry Y = Tⁿ(x) and U, the number of odd steps so far. For the two lifts x + b·2ⁿ, the first n parities are unchanged, and Tⁿ(x + b·2ⁿ) = Y + b·m^U. So bit n of the word is parity(Y) ⊕ b, and the lift is self-encoding iff that equals b, i.e. iff Y is even. **Both lifts survive or neither does.** Child b carries Y′ = T(Y + b·m^U) and U′ = U + b. That's the whole engine (`scripts/fixtree434.c`, u128, and `scripts/p0_434.py`, big ints).

### P0.2 The pairing law: (carry, U mod 2) (PROVED; 0 violations to depth 128)

Let Y = 2y′ at a splitting node, and let y = y′ mod 2 (the carry bit).
- Child 0: Y′ = y′, which splits iff y = 0.
- Child 1: Y′ = m·y′ + (m^(U+1) + 1)/2. Its parity is y ⊕ [(m^(U+1) + 1)/2 is odd], and (m^(U+1) + 1)/2 is odd iff m^(U+1) ≡ 1 mod 4.
  - m ≡ 1 mod 4: always. Child 1 splits iff y = 1, so **exactly one child splits, always**, and Fix stays at 2.
  - m ≡ 3 mod 4: iff U + 1 is even. So an **odd-U node has exactly one splitting child** and an **even-U node has two or none**.

With y a fair coin, this is a two-type process with mean matrix [[½, ½], [½, ½]], whose top eigenvalue is exactly 1: **critical**. The early overshoot (the E-node split rate q_n = 0.83 at n = 5, 0.56 at n = 32) relaxes to **0.51** by n = 128 (`raw/P0_tree_m3.txt`). Fresh bits really are close to fair in the deep tree.

### P0.3 The odd tree (PROVED identity; COMPUTER-ASSISTED table, `raw/P0_oddtree.txt`)

π(2x) = 2π(x), because an even x reads 0 and then x/2's own word. So the self-encoding residues are 0 together with 2ᵏ times the odd ones, and Fix(π_n) = 1 + Σ_{j≤n} O_j (checked exactly, C2).

| m | odd tree | total odd nodes | Fix frozen at |
|---|---|---|---|
| 3, 7, 15, 31, 63 | alive at depth 400 | 167k–375k by depth 400 | — (grows) |
| 5, 9, 13, 17 | dies at depth 2 | 1 | 2 |
| 11, 27, 43, 59 | dies at 4 | 5 | 6 |
| 23, 55 | dies at 5 | 7 | 8 |
| 47 | dies at 6 | 9 | 10 |
| 39 | dies at 7 | 13 | 14 |
| 51 | dies at 8 | 15 | 16 |
| 35 | dies at 51 | 733 | 734 |
| **19** | **dies at 82** (widest 46 nodes at depth 42) | **1185** | **1186** |

A dead odd tree means no odd self-encoding residue at that depth, so no odd self-encoding 2-adic point exists. That is a finite, exact proof for each listed m. **The survivors are exactly the all-ones numbers 2ʲ − 1.** I don't have a proof that every other m dies; that's HEURISTIC (critical foliage with no line to feed it dies), and it held on all 14 non-all-ones machines.

### P0.4 The rational lines (PROVED; search COMPUTER-ASSISTED, `scripts/rat434.c`, `raw/P0_rational_m*.txt`)

**The search.** A rational self-encoding point has an eventually periodic word v·w^∞. It equals Q = int(v) + 2^|v|·int(w)/(1 − 2^|w|), and it is self-encoding iff its first |v| + |w| parities spell v·w and the orbit closes (T^(|v|+|w|)Q = T^|v|Q). The search tested every word pair with |v| + |w| ≤ 24 (771,751,938 per machine), in exact 128-bit numerators over the denominator 2^|w| − 1.

| m | rational self-encoding points (odd cores; each also gives 2ᵏ × core) |
|---|---|
| 3 | 0, **−1**, **1/3** |
| 7 | 0, −1/3, 3/7 |
| 15 | 0, −1/7, 7/15 |
| 5, 9, 11, 19 | 0 only |

**Both families, for every j ≥ 2, with m = 2ʲ − 1:**
- c = −1/(2ʲ⁻¹ − 1). Then T(c) = 2ʲ⁻²·c, and j − 2 halvings return to c. Its word is (1 0ʲ⁻²)^∞, and its binary expansion is Σ 2^((j−1)i) = 1/(1 − 2ʲ⁻¹) = c. ∎
- d = (2ʲ⁻¹ − 1)/(2ʲ − 1). Then T(d) = (m·d + 1)/2 = 2ʲ⁻², which halves to 1 and then cycles 1 → 2ʲ⁻¹ → … → 1. Its word is 1·0ʲ⁻²·(1 0ʲ⁻¹)^∞, whose value is 1 + 2ʲ⁻¹/(1 − 2ʲ) = d. ∎

For 3x+1, d = 1/3 is the trivial cycle {1, 2} read as a self-portrait. **The rational part of 3x+1's self-encoding set is {0} ∪ {−2ᵏ} ∪ {2ᵏ/3}**, complete for word length ≤ 24 (C4 also checks the lines to 200 bits, and 1/5 fails as it should).

### P0.5 Lines plus critical foliage (MEASURED, `scripts/lines434.py`, `raw/P0_lines_m*.txt`)

**The split.** I labelled every node by whether it sits on a rational line (2ᵏ·c, 2ᵏ·d or 0) and, if not, by the line node it fell off. There are 2n − 1 lines at depth n for 3x+1. Each line node sheds one fresh subtree per level, unless the shed child starts a new line. Under fair fresh bits each subtree keeps expected size 1, so **Fix(n) ≈ L(n) + Σ_{j≤n} R(j) ≈ n²**.

| 3x+1, n | 32 | 64 | 128 | 256 | 384 |
|---|---|---|---|---|---|
| Fix | 798 | 3,854 | 10,682 | 56,752 | 152,966 |
| lines + Σ roots | 964 | 3,972 | 16,132 | 65,028 | 146,692 |
| ratio | 0.83 | 0.97 | 0.66 | 0.87 | 1.04 |

**Survival of a fresh subtree to age a** (3x+1 to depth 384; a critical tree gives ≈ 2/a):

| a | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| alive share | 0.496 | 0.370 | 0.307 | 0.199 | 0.102 | 0.072 | 0.032 |
| a × share | 0.50 | 0.74 | 1.23 | 1.59 | 1.63 | 2.29 | 2.04 |

7x+1 behaves the same way (a·share 1.8–2.4, ratio 0.73–1.37). **15x+1 doesn't**: a·share climbs to 6.8 by a = 128, and Fix is 2.7× the model at n = 256. Something in 15's deeper carry bits (m ≡ 15 mod 16) is biasing the coins. That's OPEN and is the best lead for a third rational family or a non-critical correction.

**What this says about the "cloud."** If the foliage is critical, every foliage subtree eventually dies. Then the 3x+1 self-encoding set is countable: just 0, −2ᵏ and 2ᵏ/3, and the big Fix counts are transient foliage. That is HEURISTIC; the measured survival law supports it for 3 and 7.

## E1. Higher traces and zeta polynomials (`scripts/traces434.py`, `raw/E1_traces_N20.txt`)

**Every cycle has length 2ⁱ (PROVED).** Lifting starts from one cycle of length 1, and each step either keeps a cycle's length (split) or doubles it (double). So Per_k(π_t), the number of points with π^k(x) = x, equals Per_(2^v₂(k)), and there are **no primitive orbits of period 3, 5, 6, 7, 9, …** at any depth. The higher traces follow from the lifting rule:

  Tr((M⁽ᵗ⁾)ᵏ) = Σ_{ℓ | k} ℓ·(S_ℓ(t) + (−1)^(k/ℓ)·D_ℓ(t)) = Per_k(π_{t+1}) − Per_k(π_t),
  det(I − z·M⁽ᵗ⁾) = Π_split (1 − z^ℓ) · Π_doubled (1 + z^ℓ).

These checked with 0 mismatches against explicit 256×256 matrix powers for t < 8 and k ≤ 12, and against direct iteration of the permutation at N = 12 (C3).

**Period-k counts at N = 20, k = 1..12:**

| machine | Per_1 | Per_2 | Per_4 | Per_8 | primitive orbits of period 1, 2, 4, 8 |
|---|---|---|---|---|---|
| 3x+1 | 254 | 1,960 | 9,992 | 26,608 | 254, 853, 2,008, 2,077 |
| 7x+1 (diverges) | 350 | 2,012 | 10,016 | 28,880 | 350, 831, 2,001, 2,358 |
| 15x+1 (diverges) | 268 | 1,212 | 7,264 | 28,768 | 268, 472, 1,513, 2,688 |
| 5x+1 (diverges) | 2 | 432 | 752 | 1,376 | 2, 215, 80, 78 |

The top-block (t = 19) zeta factors have the same profile for 3x+1 and 7x+1. Split factors run up to z¹²⁸, doubled factors up to z^16384–z^32768, and the counts are of the same size at each power: 813 vs 834 at (1 − z⁴), 851 vs 913 at (1 + z⁸), 563 vs 686 at (1 + z³²). **The mod-4 split from 382 is the only thing the zeta function sees.** 3x+1 sits with the divergent 7x+1 and 15x+1, and 5x+1 is the odd one out. Convergence isn't written in the cycle structure of the chart (MEASURED).

## E2. Drop-rule leakage (`scripts/drop434.py`, `scripts/dropset434.py`, `raw/E2_drop.txt`, `raw/E2_dropset.txt`)

**The setup.** d_s(x) = 1[Tˢ(x) < x] on the integers [0, 2ᴺ). The grade of a character w_S is S's top bit. A function of x mod 2ˢ lives on grades < s.

**The structure (PROVED).** On a residue class mod 2ˢ, Tˢ(x) = (m^U·x + c)/2ˢ with c ≥ 0 fixed. If m^U ≥ 2ˢ there's never a drop, which agrees with r_s = 0. If m^U < 2ˢ there's a drop iff x > c/(2ˢ − m^U). So d_s = r_s − 1_{E_s}, where E_s is the set of x in drop-predicted classes with x ≤ c/(2ˢ − m^U), finite per class. The grade-≥ s mass of d_s is that of 1_{E_s}:

  **leak(N)·2ᴺ = |E_s| − 2^(s−N)·Σ_r (#E_s ∩ class r)²**

For example, s = 8 and N = 14 give 8 − 8/64 = 7.875, measured 7.875. All of the 60 (machine, s, N) rows obey it, and computing the leak from d_s or from 1_{E_s} gives identical numbers.

**The exceptional set, exactly, for every x (no cap):**

| s | 1–7 | 8 | 9–20 |
|---|---|---|---|
| 3x+1: \|E_s\| (max x) | 1–3 (≤ 2) | **8 (25)** | 2 or 3 (≤ 2) |

- For 3x+1, E_s is 0 plus whatever of the trivial cycle {1, 2} hasn't come back below itself. The single blip at s = 8 is the near-resonance 3⁵/2⁸ = 0.949.
- For 5x+1, |E_s| ∈ {1, 4, 6} except at the near-resonances s = 7 (5³/2⁷ = 0.977: 23 points up to 208, which carries the 13 → 33 → 83 → 208 cycle) and s = 14 (5⁶/2¹⁴ = 0.954: 25 points up to 448).

**Verdict.** The Archimedean drop rule is residue-respecting except on a tiny, explicitly known set: zero, the small cycles, and near-resonance shadows where m^U/2ˢ ≈ 1. Its cross-grade leakage dies like 2⁻ᴺ. The sign information that the block calculus can't see is concentrated exactly there, on the cycles. That's a clean statement of the wall: **positivity only talks through the cycles and the near-misses of m^U against 2ˢ** (PROVED structure; E_s sizes COMPUTER-ASSISTED for s ≤ 20).

## Lethal controls (`scripts/ctrl434.py`, `raw/CTRL.txt`: ALL PASS)

| control | what would kill it | result |
|---|---|---|
| C1 | u128 C engine disagrees with the big-int Python engine | Fix(π_n), n ≤ 32, m = 3, 7, 11, 15, 19: 0 mismatches |
| C2 | tree disagrees with a brute-force chart scan, or Fix ≠ 1 + ΣO_j | N = 8, 12, 16 on five machines; identity n ≤ 16: 0 mismatches |
| C3 | trace rule disagrees with explicit matrices or direct iteration | 256×256 M = HQH, Tr((M_t)^k) for t < 8 and k ≤ 12: 0 mismatches, off-block entries exactly 0; Per_k at N = 12: 0 mismatches |
| C4 | claimed lines not self-encoding, or a non-line passes | c, d and 4c verified to 200 bits for m = 3, 7, 15, 31, 63; 1/5 under 3x+1 fails |

## Claim ledger

| claim | tag |
|---|---|
| Split-or-die lifting | PROVED |
| (carry, U mod 2) pairing law; m ≡ 1 mod 4 → Fix = 2 | PROVED (0 violations to n = 128) |
| Fix(π_n) = 1 + Σ O_j | PROVED |
| Odd tree dies for every non-all-ones odd m ≤ 63 (depths and freeze values) ⇒ only 0 is self-encoding | COMPUTER-ASSISTED (exact) |
| Odd tree infinite for m = 2ʲ − 1; cores c and d | PROVED |
| No other rational self-encoding points with word length ≤ 24 (m = 3, 5, 7, 9, 11, 15, 19) | COMPUTER-ASSISTED |
| Fix ≈ n² for 3x+1 and 7x+1; foliage survival ≈ 2/a | MEASURED |
| Self-encoding set of 3x+1 is countable ({0, −2ᵏ, 2ᵏ/3}) | HEURISTIC |
| 15x+1 foliage is super-critical | MEASURED; cause OPEN |
| Every non-all-ones m eventually loses its odd tree | HEURISTIC |
| All chart cycles have length 2ⁱ; traces/zeta via lifting | PROVED |
| 3x+1 vs 7x+1 period-2ⁱ counts within ~10% for i = 1, 2, 3 (Fix itself differs: 254 vs 350) | MEASURED |
| Drop rule = parity prediction minus finite E_s; exact leak formula | PROVED |
| E_s for s ≤ 20 (3x+1: {0, 1, 2} except the s = 8 blip) | COMPUTER-ASSISTED |

## What I'd weld next

1. **Why 15x+1's coins are loaded.** Extend the pairing law to the next carry bit (Y mod 8 and m^U mod 8). For m ≡ 15 mod 16 it may pair grandchildren the way U mod 2 pairs children.
2. **The resonance table.** E_s blips exactly where m^U/2ˢ is close to 1. List the next 3x+1 blips (s = 27, 46, …) and check |E_s| against c/(2ˢ − 3^U) directly. That's the drop rule's whole sign-sensitive content, in one table.
3. **Self-encoding meets the cone.** The odd tree is a walk that keeps parity(Y) even every other step. Its line d = 1/3 is the trivial cycle. A self-encoding version of the 433 cone census would ask how long a seed can read itself before Y's carry breaks the pairing.

## Files

| file | what |
|---|---|
| `scripts/fixtree434.c` | u128 tree engine (Fix, splitters by U parity), N ≤ 32 |
| `scripts/p0_434.py` | big-int tree engine, pairing-rule check, q_n, growth slopes |
| `scripts/oddtree434.py` | odd tree for m = 3..63: death depth, size, freeze value |
| `scripts/rat434.c` | exhaustive rational self-encoding search |
| `scripts/lines434.py` | lines vs foliage, model, survival by age |
| `scripts/traces434.py` | block traces, Per_k, zeta factors, primitive orbits |
| `scripts/drop434.py`, `scripts/dropset434.py` | drop-rule spectrum and leak; exact E_s |
| `scripts/ctrl434.py`, `scripts/verify434.py` | controls; live re-check |
| `raw/P0_C_N32_m*.txt`, `raw/P0_tree_m3.txt`, `raw/P0_tree_m7.txt`, `raw/P0_oddtree.txt`, `raw/P0_rational_m*.txt`, `raw/P0_lines_m*.txt`, `raw/E1_traces_N20.txt`, `raw/E2_drop.txt`, `raw/E2_dropset.txt`, `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`, `raw/verify.txt` | outputs |
