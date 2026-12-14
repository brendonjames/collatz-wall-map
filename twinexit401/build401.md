# Build 401: the twin boundary. Real size can't see the exit; only the mod-8 lottery can

Folder: `twinexit401/` (`scripts/`, `raw/`). Read-only dependencies: `twinbranch397/` (Ξ, offset band, fixed box), `threeswitch335/` (tube defect D_t), `frobmod366/` (TWIN98, the 227-bit champion), `key2audit400/` (tax table), `harness294/`, `partypooper367/`.

## The short version

1. **Your P0.1 catch is right, and it is the whole story (PROVED).** The two ±2 letter maps send [−2, 2] onto [−2, 14/9] and [−14/9, 2]. Those overlap on a middle stretch of width 28/9, and their union is the full interval. So the {−2, +2} limit-set shadow is all of [−2, 2]. There are no gaps and no measure to lose. Every real number has ±2 expansions, (16/9)^k of them at depth k on average (PROVED). A point near the middle has about 300,000 at depth 20.
2. **So every exit is purely 8-adic.** The real constant Ξ(z₀) never forbids a ±2 continuation. On all 21 champions, and on 1996 of 2000 random seeds, the integer relay's own word keeps going as a *real* ±2 fibre past the exact step where 8-divisibility kills it. The twin's real point outlives the integer exit in the (4/9, 5/9) tube too, typically by about 19 steps (up to 64 on the 25-bit champion).
3. **The exit census below 2³⁰ is exact (COMPUTER-ASSISTED, 2.5 s in C).**
   - Seeds: 268,435,454 pinned seeds, with 0 disagreements between twin exit and relay length.
   - Exit times follow (3/4)(1/4)^(k−1) exactly. That is PROVED as a cylinder count wherever 8^k fits in the range.
   - The champion is z₀ = 22,180,094 (y₀ = 22,180,087) with 15 relay steps. That is the same number 400 found as the cheapest depth-15 cylinder.
4. **After the exit, re-entry is a fair coin with no memory (MEASURED).** I ran 2,020 orbits for 10,000 steps each and recorded 3.79 million re-entry bursts.
   - P(pinned → pinned) = 0.24993 and P(free → pinned) = 0.24995.
   - Burst lengths match (3/4)(1/4)^(k−1) to within 0.1% for k ≤ 4.
   - The continuation odds after k steps sit at 0.250 ± 0.003 for k ≤ 5.
   - All eight letters come up 1/8 of the time each.
5. **Three corrections:**
   - The bracket constant is C = 4 with Δ_t ∈ [−3, 4] (397). The brief's [−32/9, 4] mixes in 335's *defect* window, which is a different object.
   - The B₅ cycles 31, 37, 61 *do* exit the pinned residues, at step 3 each, because their cycles use a halving. That is the same fix as in 400.
   - The Δ–D identity (below) only lives as long as the twin's real point stays in the tube. It always leaves eventually: in the sample, 1864 of 1998 decided cases leave after the exit.

## P0. The overlap trap (`scripts/e2_401.py`, first block → `raw/E2_champions.txt`)

**P0.1 (PROVED).** Write the tail of a pinned stretch as Δ = (1/9)Σ_j (8/9)^j d_j with d_j = ±2. One letter acts as f_d(Δ) = d/9 + (8/9)Δ, and:

- f₋₂([−2, 2]) = [−2, 14/9]
- f₊₂([−2, 2]) = [−14/9, 2]

They overlap on [−14/9, 14/9] and their union is [−2, 2]. A compact set equal to the union of its images is the limit set, so 𝓛_{±2} = [−2, 2]. The covering works exactly when the ratio is ≥ 1/2. Here it is 8/9, far past that. At ratio 1/2 (the 4:2 control C1) the two images just touch.

**P0.2 (PROVED + exact counts).** The 2^k depth-k reach intervals have total length 2^k·4·(8/9)^k = 4(16/9)^k, so a point has (16/9)^k expansions on average. Exact counts of ±2 words of length 4, 8, 12, 16, 20 reaching sample points:

| point | k = 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|
| +0.1375 | 16 | 231 | 2740 | 29,303 | 300,768 |
| −0.1631 | 16 | 228 | 2707 | 28,921 | 296,586 |
| +1.5324 | 5 | 12 | 46 | 232 | 1535 |
| −1.5648 | 4 | 9 | 37 | 178 | 1134 |
| (16/9)^k | 10 | 100 | 997 | 9955 | 99,437 |

Points near the middle have about three times the average, and points near the edges far fewer. Only the two endpoints ±2 have a unique expansion, and those are the ghost tails L^∞ and l^∞.

**P0.3 (PROVED, bracket).** z_t = Ξ(9/8)^t − Δ_t with Δ_t = (1/9)Σ_j (8/9)^j d_{t+j}. Because d ∈ [−3, 4] and (1/9)Σ(8/9)^j = 1, Δ_t ∈ [−3, 4] and |z_t − Ξ(9/8)^t| ≤ 4. On a pinned stretch the partial sums stay in [−2, 2].

**The identity with 335's defect (PROVED algebra).** Read x_t = Ξ(9/8)^t/8 as a tube point with sides σ_s, cell n_t and tube tail τ_t = (1/9)Σ(8/9)^j·2σ_{t+j}. Then

  D_t = [z_t − (8n_t + 4 + 2σ_t)] + Δ_t − τ_t.

Wherever the real point sits in the relay's own cell and on its own side (the typical case on the prefix), the bracket vanishes and D_t = E_t := (1/9)Σ_{s≥t}(8/9)^{s−t}(d_s − 2σ_s). The defect is exactly the discounted mismatch between the twin's letters and the tube's sides. Every term before the exit is 0, so E_t = (8/9)^(T_exit − t)·E_{T_exit} on the prefix. The integer orbit's whole defect is born at the exit and seen backwards, shrunk by 8/9 per step.

**Why this kills real-size proofs.** Ξ(z₀) can be anything in z₀ + [−2, 2], and the real ±2 dynamics will follow it forever. What the integers add is one bit per step that no real number carries: is 9z_t ± 2 divisible by 8? Equivalently, is z_t ≡ 2 or 6 mod 8? The relay dies the first time z_t lands in {0, 1, 3, 4, 5, 7} mod 8. That is an 8-adic event, and real geometry can't see it.

## E1. The exit census (`scripts/twinexit.c` → `raw/E1_exit_2p30.txt`; `scripts/burst401.py` → `raw/E1_bursts.txt`)

**Exit times, all z₀ ∈ [8, 2³⁰) with z₀ ≡ 2, 6 mod 8:**

| τ_exit | count | (3/4)(1/4)^(k−1) × seeds |
|---|---|---|
| 1 | 201,326,591 | 201,326,590.5 |
| 2 | 50,331,648 | 50,331,647.6 |
| 3 | 12,582,912 | exact |
| … | … | exact through k = 9 (3072) |
| 10 | 733 | 768 |
| 13 | 15 | 12 |
| 15 | **1** | 0.75 |

- Seeds and agreement: 268,435,454 seeds, and the twin exit and the relay length of y₀ = z₀ − 7 agree on every one.
- Why the law is exact: τ_exit ≥ k ⟺ z₀ lies in one of 2^k classes mod 8^k (the lift law of 400). So the counts are exact powers of 4 until 8^k outgrows the range.
- Top 20 champions: 22,180,094 (15); then 24,952,606, 357,687,778, 555,590,114 and 929,917,182 (14 each); then 15 seeds with 13.

**Re-entry bursts (2,020 orbits × 10,000 steps, exact integers up to 1,728 bits):**

| burst length k | observed share | coin model (3/4)(1/4)^(k−1) | ratio |
|---|---|---|---|
| 1 | 0.750233 | 0.750000 | 1.0003 |
| 2 | 0.187278 | 0.187500 | 0.9988 |
| 3 | 0.046842 | 0.046875 | 0.9993 |
| 4 | 0.011713 | 0.011719 | 0.9995 |
| 5 | 0.002967 | 0.002930 | 1.013 |
| 6 | 0.000737 | 0.000732 | 1.007 |

- The longest re-entry burst is 11.
- Memory: P(continue | lasted k) = 0.2498, 0.2502, 0.2505, 0.2516, 0.2469, 0.2422 for k = 1..6, and the last two are within counting noise.
- P(pinned at t + 1) is 0.24993 after a pinned step and 0.24995 after a free one.

There is no residue memory at all, and the mechanism is PROVED. z_{t+1} mod 8 is a bijective function of the three bits of z_t just above its residue, so a uniform state mod 64 makes the next residue uniform. The orbit keeps feeding fresh bits upward, at log₂(9/8) per step, and the coin law is what you get when those bits are uniform.

## E2. The real constant and its real fibres (`raw/E2_champions.txt`, `raw/E2_sample.txt`)

For each champion, Ξ is enclosed from T = 1300 exact twin steps, width 2.2·10⁻⁶⁶. All 60 digits are in the json.

| z₀ | τ_exit (exit letter) | Ξ(z₀) (first digits) | Δ₀ | Δ at exit | real ±2 words extending the prefix, k = 4, 8, 12, 16 | tube gap step |
|---|---|---|---|---|---|---|
| 22,180,094 | 15 (−1) | 22180094.178579204914774549… | +0.179 | +0.615 | 15, 163, 1591, 15561 | 64 |
| 24,952,606 | 14 (−1) | 24952605.950901605529121368… | −0.049 | +0.615 | 15, 163, 1591, 15561 | 63 |
| 555,590,114 | 14 (4) | 555590113.888166276766128092… | −0.112 | +1.299 | 6, 33, 172, 1141 | 46 |
| 194,952,990 | 13 (4) | 194952990.026020374266872467… | +0.026 | +1.773 | 1, 3, 7, 22 | 78 |
| 377,061,602 | 13 (−3) | 377061601.511631291810988237… | −0.488 | +1.039 | 11, 74, 512, 4114 | 13 |
| 227-bit relay champion | 78 (1) | …383927553.238158251573084704… | −0.762 | +0.416 | 16, 201, 2177, 22406 | 90 |

(All 21 rows are in `raw/E2_champions.txt`.)

- **For all 21, Δ at the exit lies in [−2, 2], so the integer word continues as a real ±2 fibre (PROVED by P0.1).** Its real continuations then multiply like (16/9)^k. The one that comes closest to failing is 194,952,990, with Δ at exit = 1.773. It still has 22 continuations at k = 16.
- **Sample of 2000 random seeds:** 1996 continue as real fibres. Only 4 have Δ at exit outside [−2, 2], which happens when the post-exit letters (up to +4) pile up.
- **The twin's real point x_t = Ξ(9/8)^t/8 in the (4/9, 5/9) tube:**
  - It falls into the gap after the exit in 1864 of 1998 decided seeds, at the exit in 131, and before it in only 3.
  - Mean lag is 19.3 steps. On the 25-bit champion, the real point survives 49 steps past the integer death; on the 227-bit champion, 12.

The real shadow just doesn't notice when the integer is killed.

## E3. Lethal controls (`scripts/ctrl_401.py` → `raw/CTRL.txt`)

| control | what it shows | result |
|---|---|---|
| B₅ → its twin (z ↦ (5z + d)/4, d ∈ {−1, 0, 1, 2}) | exit law 2^(−(k−1)) exact below 2²⁰ (ratio 4/5 > 1/2: overlap too); twin increases for z ≥ 2 | ✓ |
| B₅ cycles 31, 37, 61 | exit the pinned residues at step 3 each (halving inside the cycle). The brief's "never exits" is false | corrected ✓ |
| C1 4:2 | ratio 1/2: the two letter images touch at one point, no overlap, no gap | boundary case ✓ |
| C2 3/2 relay | ratio 2/3 overlaps *and* every odd residue is legal: never exits (10,000 steps). The selector never bites | ✓ |
| C3 ghosts | z₀ = 2 and −2 (y = −5, −9) are twin fixed points with Ξ = 0; the whole box [−4, 3] is fixed | ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED | ✓ |
| `namescan367.py` | NAME SCAN CLEAN | ✓ |

The contrast with C2 is the cleanest picture. C2 and B₃,₂ both have overlapping real shadows. C2 never dies because every residue is legal. B₃,₂ dies because only 2 of 8 residues are, with fresh odds of 1/4 every step.

## Status ledger

| claim | tag |
|---|---|
| 𝓛_{±2} = [−2, 2] (overlap, no gaps) | PROVED |
| Average multiplicity (16/9)^k | PROVED |
| C = 4, Δ_t ∈ [−3, 4] | PROVED |
| D_t = discounted letter–side mismatch E_t (same cell and side); on the prefix E_t = (8/9)^(T−t) E_T | PROVED (algebra) |
| Exit law (3/4)(1/4)^(k−1), exact while 8^k fits | PROVED + COMPUTER-ASSISTED (2³⁰) |
| Champion below 2³⁰: 22,180,094, 15 steps | COMPUTER-ASSISTED |
| Re-entry is a memoryless 1-in-4 coin | MEASURED (mechanism PROVED for uniform high bits) |
| Integer prefix continues as a real fibre: 21/21 champions, 1996/2000 sample | COMPUTER-ASSISTED (certified intervals) |
| Some z₀ ≥ 8 never exits | **OPEN** (= B₃,₂ eternal relay) |

## Audit 269

| bucket | what landed |
|---|---|
| A (local / meta) | the Real-Shadow Overlap Wall: at ratio 8/9 > 1/2 the real ±2 set is the whole interval, so no real-interval argument can force an exit |
| B (heights) | Ξ enclosures to 10⁻⁶⁶ for 21 champions; C = 4 |
| C (statistics) | exit and re-entry laws 1-in-4 coin to 0.1%; letters 1/8 each |
| D (finite window) | 2³⁰ census; 10,000-step orbits |
| Closure axis | the twin's exit is an 8-adic congruence event; the real side is blind to it (shown on 21 + 2000 seeds) |
| **Empty cell** | **Still empty.** This build moves "every relay terminates" entirely onto the 8-adic side: it is "no z₀ ≥ 8 wins the 1-in-4 lottery forever". |

## What I'd weld next

1. **The lottery is fair, so attack its bits, not its odds.** Each step reads three fresh bits of z₀ (with carries). Surviving k steps means z₀ sits in one of 2^k classes mod 8^k, and 400 showed the cheapest such class costs about 0.5–0.8 bits per step. The eternal question is whether the classes' representatives can stay sparse forever, and that is 400's tax. The two builds are the same wall seen from the real side and from the 2-adic side.
2. **The defect is born at the exit.** On the prefix E_t = (8/9)^(T−t)·E_T, so the integer's whole "phantom-ness" sits in one number per exit. Census E_T over the 2³⁰ exits: if it equidistributes in its window, the real tube and the relay are statistically independent past the exit, which would explain why the tube outlives the relay by about 19 steps on average.
3. **The 4 seeds where the prefix does NOT continue as a real fibre** are where a run of +3/+4 letters right after the exit pushes Δ past 2. Those are the only places where real geometry sees the exit at all, and only after the fact. Worth a look at what their post-exit letters have in common.
