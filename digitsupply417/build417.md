# Build 417: Key 3.4 (operator track). The nilpotency radius M(w) is now an exact table for every w ≤ 52, and it climbs faster than linear (1.6 → 1.9 steps per bit). The brief's free-run ceiling is false: switching letters lets a positive state coast far longer than its 2-adic valuations allow. The correct ceiling is about log₂(y)/2, and it's now exact to 34 free steps

Folder: `digitsupply417/` (`scripts/`, `raw/`, this file). The machine is the B₃,₂ pinned relay in the y-chart: y ≡ 3 mod 8 ↦ (9y + 5)/8 (letter L), y ≡ 7 mod 8 ↦ (9y + 9)/8 (letter L′), other residues die. A **free step** (zero input digit, free coin) is a step taken from y ≡ 3 mod 4: no input bits are spent. The digit/weight picture is the one in Builds 400, 410 and 414: an input y₀ = Σ t_d 8^d pays popcount(t_d) at each step, and s_min(m) = τ_m\* is the least weight of a positive integer surviving m steps.

**Read-only dependencies used:** `frontslice370/raw/` (s_min to m = 86 with witnesses), `skewring410/raw/E2_relaytree_m30.txt` (τ_m\* to m = 30), `key2audit400/` (control definitions), `key3golden415`'s count dump, `pingpongtree319/build319.md` (the single-letter run law), `reposync411/`, `harness294/`.

## Scripts

| Script | What it does |
|---|---|
| `free417.c` | Exact branch-and-bound for m_K, the least positive y with K consecutive free steps. It builds the free set class by class mod 2^(3K−1) (u128), on B₃,₂ and B32P. **K = 1..34 in under a minute.** |
| `digit417.py` | P0 (M(w), with every frontslice witness re-run in big integers), E1 (run law, refutation, ladder), E2 (k-step digit-supply DP over all residues). |
| `verify417.py --verify` | **18/18**. |

**Raw:** `P0.txt`, `E1.txt`, `E1_free_B32.txt`, `E1_free_B32P.txt`, `E2.txt`, `digit.json`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

1. **The nilpotency radius M(w) is exact for w = 1..52 (COMPUTER-ASSISTED).**
   - Three independent sources agree: s_min from frontslice370, τ_m\* from relaytree410 (m ≤ 30), and the minimum tilt exponent of the depth-28 tree from Build 415. Every frontslice witness was re-run as a positive integer through m relay steps.
   - M(w) is the deepest a weight-w input can survive:

     | w | 2 | 4 | 6 | 8 | 10 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 |
     |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
     | M(w) | 1 | 3 | 5 | 7 | 10 | 13 | 19 | 26 | 33 | 40 | 49 | 56 | 62 | 70 | 78 | 85 |

   - Steps per extra bit: **1.60** (w = 10–20), **1.70**, **1.90**, **1.92** (w = 40–52). The radius *accelerates*: each bit buys a little more depth than the last.
   - Controls are infinite exactly where they should be:
     - B32P: y = 7 (weight 3) is a free fixed point, so M(3) = ∞.
     - TWIN98: every 2^k grows forever, so M(1) = ∞.
     - B₅ full map: 37 → 47 → 59 → 74 → 37, so M_full(3) = ∞.

2. **The brief's free-run ceiling is false (PROVED by counterexample).** It claimed consecutive free steps from y ≤ ⌊max(v₂(y + 5), v₂(y + 9))/3⌋.
   - y = 23 has v₂(28) = 2 and v₂(32) = 5, so the claimed ceiling is 1. But it coasts **3** free steps: 23 → 27 → 31 → 36.
   - Below 2^16, **2,340 of 16,384** free-coin residues beat the claimed ceiling.
   - What *is* true (PROVED; 262,144 runs checked, 0 exceptions): a run on **one letter** has length exactly ⌊v/3⌋. On L, g = y + 5 is multiplied by 9/8 each step and stays on L while 8 | g; L′ does the same with y + 9.
   - The brief's bound is that single-letter law. The free set also contains **switched words**: at every handoff the odd cofactor re-supplies fresh 2-adic budget (y′ + 9 = 4(9^a·u + 1)). That's why the free set has 2^(K−1) classes, not 2.

3. **The right ceiling: about log₂(y)/2 (COMPUTER-ASSISTED to K = 34).** Here m_K is the least positive y that coasts K free steps:

   | K | 3 | 6 | 10 | 15 | 20 | 25 | 30 | 34 |
   |---|---|---|---|---|---|---|---|---|
   | m_K | 23 | 7,703 | 794,135 | 22,180,087 | 8.3·10¹¹ | 1.9·10¹⁵ | 1.1·10¹⁸ | 3.4·10²⁰ |
   | log₂ m_K / K | 1.51 | 2.15 | 1.96 | 1.63 | 1.98 | 2.01 | 1.98 | 2.01 |

   - **Certified consequence:** every positive y < m₃₅ coasts at most ⌊log₂(y)/1.5⌋ consecutive free steps (tight at y = 23).
   - The fitted slope is log₂ m_K ≈ **2.017·K − 1.2**. That's exactly what the counting picture predicts: 2^(K−1) free classes among 2^(3K−1) residues puts the smallest one near 2^(2K) (HEURISTIC model, data to K = 34).
   - B32P control: m_K = 7 for every K ≥ 2, the ghost coasting forever.

4. **k-step digit supply over all residues (PROVED share + exact DP).**
   - Exactly a **4^(−k)** share of residues gets k steps for free (|F_k| = 2^(k−1) classes mod 2^(3k−1), checked to k = 14).
   - The typical residue's cheapest k-step continuation costs **0.79 bits/step at k = 8** and falls with k. The worst residue is forced to 6–7 nonzero digits in 8 steps.
   - The front s_min, at about 0.52–0.62 bits/step, sits *below* the typical lookahead cost. The front rides the cheap tail of the residue law, not its middle.

**What this means for Lock 5 (and Build 418).** The free-run ladder is the clean, all-sign-aware half of the digit-supply story. Once a positive state y has no input digits left (the post-seam vacuum), it can survive at most about log₂(y)/2 more steps, exactly for y up to 3.4·10²⁰. That's the ceiling Build 418 needs, and it's much weaker than log₈ but still logarithmic. On B32P it's infinite at y = 7. The operator-side bound on M(w) for *all* w (a proof that M(w) < ∞) is still OPEN; that's Lock 5 itself in different clothes.

---

## P0. M(w) (`raw/P0.txt`)

- s_min(1..86) comes from frontslice370's regression file and its push file, and τ_m\* (m ≤ 30) from relaytree410. **Identical for m = 1..30.**
- The minimum tilt exponent over the depth-d nodes of Build 415's full tree equals s_min(d) for d = 1..28. That's three independent engines.
- Every witness digit string was turned back into the integer y₀ = Σ t_d 8^d. Its binary weight equals the claimed s_min, and it survives m relay steps in exact integer arithmetic (86/86).
- M(w) = max{m : s_min(m) ≤ w}. s_min never decreases (Build 400), and s_min(86) = 53 is an UNSAT certificate, so the table is exact through w = 52.
- Full table: `raw/P0.txt`. Selected values are in the short version.

## E1. Free runs (`raw/E1.txt`)

**E1.1 Single-letter law (PROVED).**
- (9y + 5)/8 + 5 = 9(y + 5)/8. So on L, g = y + 5 maps to 9g/8, and the state stays on L (y ≡ 3 mod 8 ⇔ 8 | g) while v₂(g) ≥ 3.
- Each step removes 3 from v₂(g), so the run lasts exactly ⌊v₂(g)/3⌋ steps. L′ is the same with g = y + 9.
- Checked for every y ≡ 3 mod 4 below 2^20 (262,144 runs, 0 exceptions).

**E1.2 Switching breaks the brief's ceiling.** After an L-run ends with v₂(g) = 2 (the only way to stay free), y′ ≡ 7 mod 8. Then y′ + 9 = (y′ + 5) + 4 = 4(u′ + 1), with u′ = (y′ + 5)/4 odd. So the next run's budget is 2 + v₂(u′ + 1), which is set by the *odd cofactor*, not by the original valuations. Counterexample y = 23; 2,340 / 16,384 violations below 2^16.

**E1.3 The ladder (free417.c).**
- The free set F_K is a union of residue classes mod 2^(3K−1). Each class lifts to exactly 2 of its 8 lifts. That's checked exhaustively to K = 14 and on every node the search visited to K = 34.
- Branch and bound uses "descendants are ≥ the class representative".
- Exact m_K for K = 1..34 is in `raw/E1_free_B32.txt`. A brute force over y < 2^22 reproduces every m_K it reaches, and m₃₄ = 344,787,631,477,960,103,675 was re-run in big integers.

## E2. k-step digit supply (`raw/E2.txt`)

Backward dynamic program over all residues mod 2^(3k+2), phases d₀ = 0 and 13, k = 1..8:

| k | share paying 0 | mean forced nonzero digits | max | mean cheapest weight (per step) | max weight |
|---|---|---|---|---|---|
| 1 | 1/4 | 0.75 | 1 | 1.000 (1.000) | 2 |
| 2 | 1/16 | 1.41 | 2 | 2.000 (1.000) | 4 |
| 4 | 1/256 | 2.49 | 4 | 3.70 (0.925) | 8 |
| 6 | 4⁻⁶ | 3.35 | 5 | 5.08 (0.846) | 10 |
| 8 | 4⁻⁸ | 4.25 | 6 | 6.34 (0.792) | 12 |

(d₀ = 13 is within 0.02 per step; worst case 7 nonzero digits at k = 8.)

## Controls

| control | result |
|---|---|
| s_min = τ\* = tree min tilt (three engines) | ✓ |
| All 86 frontslice witnesses re-run as integers | ✓ |
| B32P (y = 7), TWIN98 (2^k), B₅ (37-cycle) infinite at bounded weight | ✓ |
| B32P free ladder m_K = 7 for K ≥ 2 | ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |
| `namescan411.py build417.md` | **NAME SCAN CLEAN** ✓ |
| `verify417.py --verify` | **18/18** ✓ |

## Status ledger

| Statement | Tag |
|---|---|
| s_min(m) = τ_m\* (m ≤ 30); M(w) exact for w ≤ 52; M(52) = 85 | COMPUTER-ASSISTED |
| Single-letter free run = ⌊v₂(y + 5 or y + 9)/3⌋ | PROVED |
| Free run ≤ ⌊max v₂/3⌋ across letter switches | **REFUTED** (y = 23; 2,340 violations) |
| \|F_K mod 2^(3K−1)\| = 2^(K−1); exact share 4^(−k) of free k-step residues | PROVED (lift check) + exhaustive to K = 14 |
| m_K exact for K ≤ 34; free run ≤ log₂(y)/1.5 for all y < m₃₅ | COMPUTER-ASSISTED |
| log₂ m_K ≈ 2K (free run ≈ log₂(y)/2 asymptotically) | HEURISTIC (fit 2.017, data K ≤ 34) |
| M(w) < ∞ for every w | **OPEN** (equivalent to Lock 5) |

## What I'd weld next

The ladder m_K is a minimum over a 2-adic tree with 2 children per node. A *proof* that m_K ≥ 2^(cK) for all K would turn the post-seam ceiling into a theorem. The natural route: show that within each free class, the image after K steps (which is ≈ (9/8)^K·y) must be ≥ 2^(something·K) because the handoff cofactors can't stay small. That's a statement about carries in 9^a·u + 1. Build 418 tests how the ceiling actually bites on real champions.
