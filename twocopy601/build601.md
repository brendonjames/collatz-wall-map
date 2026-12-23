# Build 601: the proportional tail and the two-copy weld (Lock 5b)

**Short version.** Two pieces, one welded statement.

- **The proportional tail is PROVED, and the crossover is tighter than the one-step guess.** Build 595 held the tail width fixed (L0 = 8), so every "bulk" stratum it kept could be a stub with a handful of wave steps. Here the cut scales with depth: keep s0 ≤ θ·d. With one-step multipliers the tail share decays to 0 for every θ above **θ\* = 2 ln(1/x) / (3 ln(1/x) + ln(1 + x)) = 0.61492** (x = 16/49), so a proportional cut at 0.62·d works, and every kept stratum runs at least 0.38·d − 1 wave steps. Because (q, q − 1) can't keep hitting the heaviest digits on consecutive steps, exact **k-step block multipliers** over every (carry mod 8^k, clock 9^s mod 8^k) state push the crossover down: **0.61492 (k = 1, 2), 0.60211 (k = 3), 0.57911 (k = 4), 0.54384 (k = 5)** on B₃,₂. So with k = 5, a cut at 0.56·d already has an exponentially vanishing tail, and every kept stratum runs at least 0.44·d − 1 steps.
- **The two-copy split is an exact identity, and the cross piece is small but not sign-definite.** E_d = Σ share²·E(s0) + 2 Σ share·share′·X(s0, s0′), exact at every d = 4..37. On B₃,₂ the cross piece is almost entirely the (1, 2) pair, and it's a correction of either sign: |cross| / E_d is at most 0.88 from d = 19 on, and under 0.35 at d = 31..37. A 4-thread two-copy audit to d = 34 splits X(1, 2) by the first step where the two copies read different switch bits. Pairs that read the same bits to the end, and pairs that only split late, carry almost nothing. All of the cross term comes from splits in the first two-thirds of the run, with heavy cancellation between neighbouring split steps (net/gross down to 0.04 at d = 33).
- **The welded statement (PROVED):** √E_d ≤ Σ share(s0)·√E(s0 | d), the triangle inequality on the vectors share·(P − U). It sits between E_d and 595's convex bound at every depth, and it's 1.3–1.7× sharper than the convex bound at d = 32–37.

No 6/7 claim. Lock 5b is still OPEN. The open piece is now a bound on √E(1 | d) and √E(2 | d), the two shallow single-start waves, at every depth. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `twocopy601/`. Read-only deps: `borrowweld595/` (the corner tables `corner_B32_D37.txt.gz`, `corner_B32P_D37.txt.gz` and the first-switch weight law), `borrowwave567/` (the carry recursion), `reposync411/`, `harness294/`, `milestone600/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C was compiled and run only in `/tmp/b601_w` (deleted at the gate), and nothing was committed.

| file | what it does |
|---|---|
| `scripts/kstep601.py` | Exact k-step block multipliers in Python (k ≤ 3), the first version. |
| `scripts/kstep601.c` | The same in C with exact u128 numerators over 49^(3k), used for k = 1..5 (134M states at k = 5). |
| `scripts/twocopy601.c` | The two-copy audit: walks stratum 1 and stratum 2 on one shared clock and splits X(1, 2 | d) by first-disagreement step. |
| `scripts/p601.py` | All analysis. Writes `raw/A.*` (tail), `raw/B.*` (two-copy split), `raw/C.*` (audit profile). |
| `scripts/verify601.py` | Fresh-code verifier, writes `raw/verify.txt`. |
| `raw/kstep_c.txt` | M_k, m_k and their argmax / argmin states, both machines, k = 1..5. |
| `raw/twocopy_<M>_D34.txt` | The audit split for every d = 3..34. |

---

## A1. The setup (from 595, PROVED there)

A corner of depth d is a switch word e_1 … e_(d−1). s0 is the step of the first switch. Before it nothing happens. The first switch writes a fixed digit, so the corner's weight starts at x^c(s0), with c(1) = 2 and c(s0) = 3s0 − 2 after that on B₃,₂ (c(1) = 1 and 3s0 − 3 on B32P). After it, each step's weight is just x^pop(Q), so the weight of a stratum is x^c(s0) times a product of step factors.

## A2. The proportional tail (PROVED)

Write Mup(n) for any upper bound on the total weight of n free steps, and Mlow(n) for any lower bound. Then:

  share(s0 | d) ≤ x^c(s0) · Mup(d − 1 − s0) / (x^c(1) · Mlow(d − 2)).

With one-step factors, Mup(n) = (1 + x)^n and Mlow(n) = (x²(1 + x))^n. Taking logs, the bound for stratum s0 shrinks like exp(−d·[(s0/d)·(3 ln(1/x) + ln(1 + x)) − 2 ln(1/x)]). That's negative exactly when s0/d is above

  **θ\* = 2 ln(1/x) / (3 ln(1/x) + ln(1 + x)) = 0.61492**  (so α = 1 − θ\* = 0.38508).

Summing the geometric tail over s0 > θ·d gives share(s0 > θd) ≤ C(θ)·exp(−γ(θ)·d) for every θ > θ\*. At θ = 0.62, γ = 0.0185 per unit of depth, which is slow but genuinely exponential. Every stratum the cut keeps (s0 ≤ 0.62·d) runs at least d − 1 − ⌊0.62d⌋ ≥ 0.38·d − 1 wave steps, so the bulk is no longer allowed to be a stub.

**The sharper crossover.** The heaviest single step (both children cheap) happens at q = 1, where the two digits are 1 and 0. The lightest happens at q = 7. But the carry decides the next q, and the carry can't keep landing on the heaviest state. So I priced k steps at a time. For every carry residue B mod 8^k and every clock factor 9^s mod 8^k (these decide the next k digits exactly), I summed x^(Σ pop Q) over all 2^k switch strings. The max over all states is M_k and the min is m_k. Both are valid for any block, because the true states are a subset. Then Mup(n) = M_k^⌊n/k⌋·M_1^(n mod k), and the same for Mlow.

| machine | k | M_k^(1/k) | m_k^(1/k) | crossover θ\*_k | α = 1 − θ\*_k |
|---|---|---|---|---|---|
| B₃,₂ | 1 | 1.326531 | 0.141438 | 0.61492 | 0.38508 |
| B₃,₂ | 2 | 1.326531 | 0.141438 | 0.61492 | 0.38508 |
| B₃,₂ | 3 | 1.302150 | 0.147100 | 0.60211 | 0.39789 |
| B₃,₂ | 4 | 1.265263 | 0.157955 | 0.57911 | 0.42089 |
| B₃,₂ | **5** | **1.220102** | **0.176344** | **0.54384** | **0.45616** |
| B32P | 1 | 1.106622 | 0.213244 | 0.47604 | 0.52396 |
| B32P | 5 | 1.081472 | 0.269773 | 0.40410 | 0.59590 |

A few things worth noticing:

- **k = 2 buys nothing.** The carry state B ≡ −1 (mod 64) repeats the best step twice in a row, so M_2 = M_1². The gain starts at k = 3. It's still growing at k = 5, so the true crossover is below 0.544.
- **The argmax state is always B ≡ −1 (mod 8^k)** on B₃,₂ (B = 7, 63, 511, 4095, 32767). That's the top of the carry range, the "all digits 7" register, which is the register the first switch writes. So the heaviest stretch is the start of every wave, and it can only last a few steps.
- At θ = 0.56 with k = 5 blocks, the bound decays like exp(−0.0575·d), three times faster than the one-step bound at 0.62.

I checked the theorem's inequalities exactly against 595's tables at every d = 10..37, on both machines, at θ = 0.62 (k = 1) and θ = 0.56 / 0.42 (k = 5). Every stratum weight sits under its block bound, Z_d sits over its lower bound, and the tail share sits under the bound. The bound is far from tight (exact tail 3.6·10⁻²⁵ against a bound of 0.10 at d = 37), because the lower bound on Z_d follows a single worst path.

## A3. What the proportional cut keeps (COMPUTER-ASSISTED, exact)

The worst kept stratum under the k = 5 cut (s0 ≤ ⌊0.5438·d⌋) on B₃,₂:

| d | cut | max E(s0 \| d) | at s0 | E(1 \| d) |
|---|---|---|---|---|
| 16 | 8 | 2.874 | 8 | 0.114 |
| 19 | 10 | 3.056 | 9 | 8.4·10⁻³ |
| 25 | 13 | 0.629 | 13 | 1.1·10⁻² |
| 31 | 16 | 0.436 | 16 | 9.2·10⁻⁴ |
| 34 | 18 | 1.027 | 17 | 1.5·10⁻³ |
| 37 | 20 | 0.212 | 17 | 3.2·10⁻⁴ |

So the proportional cut doesn't make every kept stratum uniform. Strata near the cut still have energies of order 0.2–3. But their wave lengths now grow with d, and the worst kept energy at d ≥ 35 (0.21–0.58) is well below 595's fixed-width worst bulk (0.65–1.81). The lopsided strata sit right at the cut, where the waves are shortest. On B32P the worst kept stratum is always s0 = 1, with energy 3.8–5.8, which is the ghost corner, as it should be.

## B1. The two-copy split (PROVED identity, exact check)

Write P_s for the top-state law of stratum s, U for uniform on Z/8 and share_s for the stratum's mass. Then P = Σ share_s P_s, and 8·Σ (P − U)² = E_d. Expanding the square:

  **E_d = Σ_s share_s²·E(s) + 2 Σ_(s<t) share_s share_t·X(s, t),  with X(s, t) = 8·⟨P_s − U, P_t − U⟩.**

It's exact at every d = 4..37 on both machines. On B₃,₂:

| d | E_d | self part | cross part | the (1, 2) cross term | corr(1, 2) |
|---|---|---|---|---|---|
| 16 | 6.27·10⁻² | 5.32·10⁻² | +9.6·10⁻³ | +9.1·10⁻³ | +0.23 |
| 22 | 8.22·10⁻³ | 8.12·10⁻³ | +1.0·10⁻⁴ | +2.6·10⁻⁴ | +0.04 |
| 28 | 3.00·10⁻³ | 2.71·10⁻³ | +2.8·10⁻⁴ | +3.3·10⁻⁴ | +0.12 |
| 34 | 9.03·10⁻⁴ | 1.21·10⁻³ | −3.0·10⁻⁴ | −3.2·10⁻⁴ | −0.28 |
| 37 | 6.82·10⁻⁴ | 9.18·10⁻⁴ | −2.4·10⁻⁴ | −2.3·10⁻⁴ | −0.40 |

Here corr(1, 2) = X(1, 2) / √(E(1)·E(2)) is the cosine of the angle between the two strata's bias vectors. It wanders between −0.64 and +0.82 over d = 10..37, with no settled sign. So **the two shallow strata are not pushing in opposite directions**, and there's no cancellation law to lean on. The cross part is just bounded by the self parts.

**The welded inequality.** The angle bound |X(s, t)| ≤ √(E(s)·E(t)) gives, summed over all pairs,

  **√E_d ≤ Σ_s share_s·√E(s | d)** (PROVED: it's the triangle inequality for the vectors share_s·(P_s − U)).

The squared right side sits under 595's convex bound Σ share·E(s) (the square of a weighted mean is at most the weighted mean of the squares). On the tables, at d = 16, 24, 32, 36 and 37, the triangle bound is 9.6·10⁻², 2.3·10⁻², 6.1·10⁻³, 5.3·10⁻⁴ and 1.6·10⁻³. That's 1.02×, 1.04×, 1.28×, 1.65× and 1.44× tighter than the convex bound. On B32P all three numbers coincide, because one stratum holds all the mass.

## B2. The two-copy audit: where the cross term is made (MEASURED, exact totals checked)

Copy A is stratum 1 (switch at step 1, step 2 free). Copy B is stratum 2 (switch at step 2). From step 3 on, both read switch bits on the same clock. Every pair of corners either reads identical bits all the way to depth d ("agree"), or first disagrees at some step s\*. The engine adds up (8·[q_A = q_B] − 1)·weight_A·weight_B over all pairs, split by s\*. The total is X(1, 2 | d), which the verifier checks against the exact table value at every d ≤ 34 (relative error below 10⁻⁸). It also checks every printed piece of the split (printed to 7 digits) against an exact brute-force pair enumeration at d = 6, 8, 10 and 11.

B₃,₂, split into first, middle and last third of the possible split steps:

| d | X(1, 2) | agree | first third | middle third | last third | net / gross |
|---|---|---|---|---|---|---|
| 16 | +2.0·10⁻² | −1.3·10⁻⁴ | +2.6·10⁻² | −4.4·10⁻³ | −9.6·10⁻⁴ | 0.33 |
| 24 | +3.9·10⁻³ | −3.1·10⁻⁷ | +1.7·10⁻³ | +2.1·10⁻³ | +6.7·10⁻⁷ | 0.60 |
| 28 | +6.8·10⁻⁴ | −3.7·10⁻⁸ | +2.0·10⁻⁴ | +4.8·10⁻⁴ | −7.6·10⁻⁷ | 0.19 |
| 32 | +2.3·10⁻⁴ | −7.5·10⁻¹⁰ | +3.3·10⁻⁴ | −9.3·10⁻⁵ | −1.2·10⁻⁷ | 0.05 |
| 33 | +1.2·10⁻⁴ | −3.3·10⁻¹⁰ | +2.1·10⁻⁴ | −9.6·10⁻⁵ | +3.2·10⁻⁹ | 0.04 |
| 34 | −6.7·10⁻⁴ | −1.3·10⁻¹⁰ | −6.8·10⁻⁴ | +3.7·10⁻⁶ | +1.0·10⁻⁸ | 0.50 |

"net / gross" is |X| divided by the sum of the absolute values of all the pieces. Three things come out of it:

1. **Late splits are worth nothing.** Pairs that agree to the end, or split in the last third, carry under 10⁻⁶ at d ≥ 24. That's the opposite of a "the copies drift apart late" picture. A pair that reads the same bits for a long time is a rare pair in the weighted measure, because two specific long words are rarely both heavy.
2. **Early splits carry the whole cross term, and they cancel each other.** The pieces from neighbouring split steps have opposite signs, and the net is 4–60% of the gross. So early disagreement does feed the wave different digits, and it does cancel, but the leftover has no fixed sign.
3. **B32P is the opposite.** There the first-third piece is the whole cross term and the net/gross ratio sits at 0.77–0.99: no cancellation at all. That matters little, because stratum 2 holds a share of about 10⁻¹⁰ there. The trap is entirely in stratum 1's self energy.

## Where it broke

The prompt hoped the cross-stratum piece would turn out to be a strongly negative, priced cancellation that the 1/9 law could carry. It isn't. The cross term is a correction (at most 0.88·E_d from d = 19 on, and under 0.35·E_d at d = 31..37), and it comes from early disagreements that cancel among themselves. But its sign wanders, so it can't be banked as a saving. What survives is the proved triangle bound. With it, the whole Lock 5b corner question reduces to the self energies of the two shallowest strata. They carry 98.6% of the mass, and from d = 20 on their square-root energies are tiny: √E(1 | 37) = 0.018 and √E(2 | 37) = 0.066.

## Honest tag table

| claim | status |
|---|---|
| proportional tail: share(s0 > θd) → 0 exponentially for every θ > 0.61492 (one-step factors) | PROVED |
| k-step block multipliers M_k, m_k, k = 1..5, both machines | COMPUTER-ASSISTED (exact u128, cross-checked by a fresh Python DP for k ≤ 3, argmax / argmin states and 300 random states for k = 4, 5) |
| sharper crossover 0.54384 with k = 5 blocks (B₃,₂), 0.40410 (B32P) | PROVED given the k-step tables |
| theorem bounds hold against the exact tables at every d = 10..37 | COMPUTER-ASSISTED (exact) |
| kept strata under the proportional cut are not all uniform (max energy 0.2–3.1) | COMPUTER-ASSISTED (exact) |
| two-copy identity E_d = self + cross | PROVED (+ exact check d = 4..37) |
| triangle bound √E_d ≤ Σ share·√E(s0), sharper than the convex bound | PROVED (+ check d = 4..37) |
| (1, 2) cross term carries almost all of the cross part on B₃,₂; corr(1, 2) has no fixed sign | COMPUTER-ASSISTED (exact) |
| first-disagreement profile of X(1, 2), d ≤ 34 | MEASURED (long double; totals match exact values to 10⁻⁸) |
| a bound on E(1 \| d), E(2 \| d) at every depth | OPEN |
| 6/7 | not claimed |

## Next weld

Everything now points at two single-start waves: the 7-register of stratum 1 and the (7, 8) register of stratum 2. Each is a fixed starting state run through the borrow wave for d − 2 or d − 3 steps. A bound on their top-state energies that decays with d would close the corner side outright, through the triangle bound plus the proved proportional tail. The k-step machinery from A2 is the natural tool, but applied to the joint law of (top digit, weight) instead of the weight alone.
