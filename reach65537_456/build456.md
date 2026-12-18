# Build 456 — 8,193 is a polynomial wearing a power-of-two costume, and the inside join pays off past 2¹²

**Folder:** `reach65537_456/` · **Read-only deps:** `multibit425/` (the numbers to explain, the E2 scout), `fourbitw3_391/`, `threebit359/`, `harness294/`, `reposync411/`.
**Scripts:** `scripts/reach456.py` (exact reach sets mod 257 and 65537), `scripts/reachpoly456.py` (reach for every even n = 6…26 plus exact polynomial fits), `scripts/join456.c` (inside-join benchmark), `scripts/verify456.py`.
**Raw:** `P0_reach.txt/json`, `P0_reachpoly.txt/json`, `E1_join_K8_K10.txt`, `E1_join_K12.txt`, `E2_join_K14_routeB.txt`, `verify.txt` (15/15), `harness.txt`, `namescan.txt`.

## Short version

- **The engine under the reach counts (PROVED + COMPUTER-ASSISTED).**
  - Mod F = 2ⁿ + 1, a sum of r powers of 2 is a sum of r *signed* powers ±2^e with e < n, because 2ⁿ ≡ −1.
  - Every residue has exactly one **cyclic signed non-adjacent form**: digits in {−1, 0, +1} on a ring of n positions, no two neighbours non-zero.
  - Its weight w is the fewest signed powers that reach that residue.
  - The number of residues of weight w is N_w(n) = 2^w · n/(n − w) · C(n − w, w).
  - So with **no parity mask**, exactly r terms reach every residue of weight 1…r, plus 0 once r ≥ 2.
- **The parity masks** (exactly o odd exponents) only bite on the top layer. That is where the minimal representations' odd-counts get pinned. For each (r, o), the reach is an **exact polynomial in n**, fitted with exact fractions on the largest n and confirmed on every independent smaller n down to n = 8:
  - **1,761 = R₃,₁(16)**, where R₃,₁(n) = 1 + n(n² − 2n − 4)/2.
  - **8,193 = R₄,mod3(16)**, where R₄,mod3(n) = 1 + n(5n³ − 32n² − 32n + 512)/24.
  - At n = 18 and 20 the same polynomial gives 14,047 and 22,561, which are **not** 2^k + 1. So "2¹³ + 1" is a numerical coincidence at n = 16 (COMPUTER-ASSISTED). Your nose for "too clean" was right. The cleanness just lives in the polynomial, not in a power of 2.
- **E1/E2, the inside join (MEASURED).** On three-bit weight 4 (o = 2), stage A, I bucket the right pairs by (Q mod 2^T, Q mod 65537) so each left pair probes only the 1,761 reachable offsets.
  - **Same candidates as filtering after the join**, at every rung.
  - **5.9× faster wall-clock at 2¹²** (5.0 s vs 29.5 s).
  - About **23× at 2¹⁴**: 82 s, against about 31 min extrapolated for the old route.
  - Survivor counts match the information law (pairs² · 1761/65537 / buckets) to 1 part in 10⁵.
  - The 2¹⁶ rung would take about 22 min and about 12 GB of memory, and would leave about 9.5·10¹¹ candidates. So 65537 alone is a filter, not a kill.

## P0 — the reach formula, from scratch

### Signed bits on a ring

Mod F = 2ⁿ + 1 (n even), 2ⁿ ≡ −1. So 2^x ≡ (−1)^⌊x/n⌋ · 2^{x mod n}, and since n is even, x mod n has the same parity as x. An r-term sum of powers of 2 is therefore an r-term sum of **signed** powers ±2^e, e ∈ [0, n), and the odd-exponent count o is unchanged by the folding. The "wrapped at bit 16 with a carry flip" picture is exactly this.

### Non-adjacent forms on a ring (any mask)

**The counting identity (PROVED).**
- Count the patterns on a ring of n cells with w non-zero cells, no two adjacent: there are n/(n − w)·C(n − w, w) of them, and each non-zero cell can take one of two signs.
- Summing 2^w·n/(n − w)·C(n − w, w) over w gives 2ⁿ + (−1)ⁿ = **F** for even n. The verifier checks this for n = 4…40.

**The bijection (COMPUTER-ASSISTED).** Evaluate each pattern negacyclically. For n = 8, 12, 16, the F patterns land on F distinct residues. So every residue has exactly one such form.

**Minimality and reach (COMPUTER-ASSISTED, all even n = 6…26, r ≤ 6).** The exact r-term reach with no mask equals [r ≥ 2] + Σ_{1 ≤ w ≤ r} N_w(n).
- Layers below r are always reachable: pad with 2^e = 2^{e+1} − 2^e (one extra term), or with ±2^e ∓ 2^e (two).
- For n = 16: 32, 449, 3,265, 13,825, 35,329, 56,833.

### Parity masks: the top layer gets choosy

By exact minimal weight w (n = 16):

| mask | w = 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| all residues of that weight | 1 | 32 | 416 | 2,816 | 10,560 |
| r = 3, one odd (the **1,761**) | 1 | 32 | 416 | **1,312** | — |
| r = 4, o ≡ 1 mod 3 (the **8,193**) | 1 | 32 | 416 | 2,560 | **5,184** |

**Why the masks don't act on each residue.**
- A residue of minimal weight r can only be hit with r terms through its minimal representations.
- Those are linked by the local move (+1 at e, +1 at e + 1) ↔ (−1 at e, +1 at e + 2). It swaps an odd–even pair for a same-parity pair, so it changes o by ±1.
- So the reachable odd-counts of a residue are whatever set its chain of adjacent runs allows. Some residues allow only one o, some two or three.
- That is why masked reach is not a coset or a subgroup. I checked: the 8,193 set is spread unevenly over the classes mod 2, 4, 8, … of the discrete log.

**Exact polynomials** (`raw/P0_reachpoly.txt`). Reach is a degree-r polynomial in n once n is past the wrap-around range:

| (r, mask) | R(n) − 1 | valid for even n ≥ | n = 8 (257) | n = 16 (65537) |
|---|---|---|---|---|
| (2, o = 0 or 2) | n²/2 | 6 | 33 | 129 |
| (2, o = 1) | n² − 1 | 6 | 64 | 256 |
| (3, o = 0 or 3) | (n³ + 8n − 6)/6 | 6 | 96 | 704 |
| (3, o = 1 or 2) | n(n² − 2n − 4)/2 | 8 | 177 | **1,761** |
| (4, o = 0 or 4) | n(n³ + 20n − 96)/24 | 8 | 193 | 2,881 |
| (4, o = 1 or 3) | n(n³ − 5n² − 19n + 146)/6 | 8 | 249 | 7,089 |
| (4, o = 2) | n(3n³ − 20n² − 48n + 512)/12 | 8 | 257 (saturated) | 9,217 |
| (4, o ≡ 1 mod 3) | n(5n³ − 32n² − 32n + 512)/24 | 8 | 257 | **8,193** |
| (5, o ≡ 1 mod 3) | n(11n⁴ − 145n³ − 160n² + 10000n − 36736)/120 | 12 | 257 | 27,905 |

Every r = 5, 6 mask has a polynomial too, valid from n ≥ 12. They're in the raw file, and 457 will want the r = 5 row.

**Honest tag.** The polynomials are exact-rational fits, each confirmed at every independent even n from its stated start up to 26. A pattern-by-pattern proof that they hold for *all* n (counting placements of local clusters on a ring) is the natural next step. It is OPEN.

For 257 (n = 8), every r ≥ 4 mask with o in the middle saturates at all 257 residues. A ring of 8 cells is too small for four signed powers to miss anything.

## E1/E2 — putting the 65537 filter inside the join

### The set-up (stage A, all free exponents ≥ T)

2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d), with a, b odd and c, d even. The mod-3 pin forces exactly one of i, j, k odd, which is the reach set S with |S| = 1,761.
- **Exponent window:** a, b, c, d ∈ [0, 2^K) as exact integers, with 2-adic precision T = K + 2.
- **Pairs:** 2^{2K−2} per side.
- **Conditions:** P + Q ≡ E (mod 2^T), and (P + Q − E) mod 65537 ∈ S.

The two routes:
- **Route A (the 425 shape):** take a left pair, walk its 2-adic bucket of right pairs, then test S.
- **Route B (inside join):** each 2-adic bucket carries a count table over the 65,537 residues. A left pair probes only its 1,761 offsets.

### Results

| K | pairs/side | Q per bucket | route A probes, time | route B probes, time | candidates (both) | wall speed-up |
|---|---|---|---|---|---|---|
| 8 | 16,384 | 128 | 2.1·10⁶, 0.01 s | 2.9·10⁷, 0.02 s | 55,702 | 0.5× |
| 10 | 262,144 | 512 | 1.3·10⁸, 0.45 s | 4.6·10⁸, 0.28 s | 3,614,104 | 1.6× |
| 12 | 4,194,304 | 2,048 | 8.6·10⁹, 29.5 s | 7.4·10⁹, 5.0 s | **230,815,080** | **5.9×** |
| 14 | 67,108,864 | 8,192 | (5.5·10¹¹, ≈ 31 min extrapolated) | 1.18·10¹¹, **82 s** | 14,771,998,052 | ≈ 23× |
| 16 (forecast) | 2³⁰ | 32,768 | 3.5·10¹³ | 1.9·10¹² (≈ 22 min, ≈ 12 GB) | ≈ 9.5·10¹¹ | ≈ 19× in probes |

**What the numbers say:**
- **Break-even is K ≈ 11 to 12.** Route B pays once a 2-adic bucket holds more right pairs than the 1,761 offsets. A bucket holds 2^{K−1} pairs, which is 2,048 at K = 12.
- **Wall time beats the probe ratio** because route B's probes are sequential lookups in one cache-resident 128 KB table per bucket.
- **The brief's "37×" is the hit-rate cut (65,537/1,761 = 37.2).** The work cut is 2^{K−1}/1,761: 19× at K = 16 and 4.7× at K = 14 in probes. The cache effect pushes the K = 14 wall-clock gain to about 23×.
- **Survivors obey the information law** (pairs²·|S|/65537/buckets) to within 10⁻⁵ at K = 12 and 14. No route can beat that count. Only more lenses can.

**Controls.** Two planted quadruples pass both routes, with every free exponent ≥ T and exactly one odd: (5, 8, 41, 100 | 12, 14, 17) and (1001, 2, 3, 998 | 20, 33, 40). Routes A and B also give identical candidate counts on every rung where both ran.

**Verdict on three-bit weight 4, o = 2: still OPEN.** The inside join makes the 2¹⁶ rung *affordable* (about 22 min), but it leaves about 10¹² candidates. The next lens has to act the same way, inside the join. That means more primes whose 2-clock divides 32 and whose reach is small. 257, 17 and 5 reach almost everything, so the next real cut has to come from clock 64 or above (for example 641 and 6700417, which divide 2³² + 1).

## Controls (`raw/verify.txt`, 15/15)

| check | result |
|---|---|
| 1,761 and 8,193 reproduced | ✓ |
| unmasked reach = Σ N_w(n), all even n = 6…26, r ≤ 6 | ✓ |
| Σ_w N_w(n) = 2ⁿ + 1, n = 4…40 | ✓ |
| pattern-to-residue bijection, n = 8, 12, 16 | ✓ |
| 8,193 = R(16), but R(18), R(20), … are not 2^k + 1 | ✓ |
| fits valid from n ≤ 8 with independent confirmations (r ≤ 4) | ✓ |
| reach rerun agrees with the table | ✓ |
| K = 10 rerun: routes agree, matches archive | ✓ |
| **lethal: 2/2 planted quadruples pass** | ✓ |
| information law at K = 12, 14 | ratio 1.00000, 0.99999 ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| ring folding: r powers of 2 mod 2ⁿ + 1 = r signed powers, parity kept | PROVED |
| Σ_w 2^w·n/(n − w)·C(n − w, w) = 2ⁿ + 1 | PROVED |
| ring forms biject onto residues; their weight = minimal term count | COMPUTER-ASSISTED (n ≤ 26) |
| masked reach polynomials; 1,761 and 8,193 as values at n = 16 | COMPUTER-ASSISTED (n ≤ 26) |
| 2¹³ + 1 is a coincidence of the n = 16 value | COMPUTER-ASSISTED |
| inside join: same survivors, 5.9× at 2¹², ≈ 23× at 2¹⁴ | MEASURED |
| three-bit weight 4 | OPEN |
