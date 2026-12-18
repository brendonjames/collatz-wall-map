# KEY 6.0: spec sheet (Build 500)

Key 6.0 doesn't add a lock. It takes Key 5.0's seven locks and rebuilds what the two half-locks (5a and 5b) are made of, using the parts that came off the bench in Builds 475–479. The referee is `scripts/key6_arena.py --verify`. It runs **114 checks in 0.68 s of CPU time**, and `--full` adds the harness selftest, the five per-build verifier files and two name scans, for 122.

The honest headline is that **the score doesn't move: strict 5/7, workshop 6/7, the same as Key 5.0.** What moved is the inside of each half-lock. Every "½" now sits on an exact identity plus a measured law, where before it sat on a table. The two open sentences are sharper too, because Key 6.0 can say *where* each one is stuck.

## The machines (unchanged)

- **The (e₃, e₇) relay family:**
  - y ≡ 3 mod 8 ↦ (9y + e₃)/8 is letter L.
  - y ≡ 7 mod 8 ↦ (9y + e₇)/8 is letter L′.
  - We need e₃ ≡ 5 and e₇ ≡ 1 mod 8. Every other residue kills the relay.
- **The named relays:**
  - B₃,₂ = (+5, +9) is the main one.
  - Its letter-swapped twin is (+5, +1).
  - The gap-12 relay is (+5, +17).
  - The ghost control B32P = (+5, −7) has a positive free fixed point at 7.
- **Free steps:** a step from y ≡ 3 mod 4 is **free**, because it needs no new input digit. F_K is the set of the 2^(K−1) classes mod 2^(3K−1) that survive K free steps, and m_K is its least positive element.

## The lineage, one line per key

| Key | The idea in one line | What it could see |
|---|---|---|
| 1.0 | Every cylinder shrinks to a 2-adic point. Use that point as the coordinate. | It can't tell a real machine from a ghost machine, because every machine has points. |
| 2-naive | Score a cylinder by how thin it is: 2^m live classes out of q^m. | Only C1's collapse. |
| 2D | A two-time norm: thinness at two depths at once. | Three of the four controls. It misses C2. |
| 2.0 | **Carry tax:** τ_m = the fewest input bits a positive start needs to survive m steps. Bounded tax ⇔ an eternal positive point. | All four controls (C1–C4). |
| 3.0–3.3 | The wave track: a tilted digit tree, landing tables, sibling collisions, the golden window. | The first half of the pre-seam lock (5b). |
| 3.4 | The operator track: digit supply, nilpotency radius, the free-run ladder m_K. | The first half of the post-seam lock (5a). |
| 4.0 | A weld of 3.x and 3.4, plus the post-seam identity L − n = freerun(y_n). | 4 + ½ + ½ (+ ½ on Lock 6 for B₃,₂ alone). |
| 5.0 | Adds Lock 6, the sign-quadrant law: periodic fixed points live in [−e_max, −e_min]. | Lock 6 is PROVED. |
| **6.0** | Rebuilds 5a and 5b from exact parts (475–479), checked in one seam (480). | The same score. Two sharper open sentences. |

## The seven locks, Key 6.0 edition

| Lock | What it asks | Key 6.0 answer | Tag |
|---|---|---|---|
| 1 (C1) | 4^k with digits {0, 1} | bounded tax 1 | PROVED |
| 2 (C2) | TWIN98 2^k, and the 3/2 relay at u = 3 | bounded and eternal | PROVED |
| 3 (C3) | the ghosts −5 and −9 | tax 3m − 1, unbounded | PROVED |
| 4 (C4) | B32P's 7, B₅, and the 5x+1 cycles | bounded | PROVED |
| 5a | Post-seam: can a positive start coast forever on zeros? | Lattice identity, word bijection, switch refund (all PROVED); ghost repulsion (PROVED + COMPUTER-ASSISTED); floors m_K exact to K = 44 (B₃,₂) and K = 46 (gap 12). The aperiodic case is OPEN. | ½ |
| 5b | Pre-seam: does the wave contract at every depth? | Sliding-height block factor (PROVED bookkeeping, COMPUTER-ASSISTED tables); the ρ⁴ shot bound (PROVED); the size cap k_max(d) (PROVED); exhaustive caps to weight 46; τ_m\* independent to m = 82 and archive to 86. Depth-uniformity is OPEN. | ½ |
| 6 | Does the sign of the offsets separate real machines from ghosts? | The hull law, negative-offset ghosts, the (9/8)^t sandwich, shift conjugacy | PROVED |

## Lock 5a, rebuilt (Builds 475, 479)

Here's the whole post-seam picture as one machine with three moving parts.

**1. The lattice identity (PROVED).** Compose K letter steps with offsets e₀, …, e_(K−1). Then

> 8^K·y_K = 9^K·y₀ + C_w, where C_w = Σ_t e_t·8^t·9^(K−1−t).

C_w is *linear in the letters*. Every class in F_K follows exactly one word, and every word owns exactly one class:

> r_w = 9^−(K−1)·(3·8^(K−1) − C_w) mod 2^(3K−1).

The arena replays the identity on all 254 classes of F_K for K = 2..8 (K6-5a-1). The lethal K6-L1 shows that C_w off by one breaks it.

**2. The switch refund (PROVED).** Inside a one-letter run of length ℓ on offset e, the run's start satisfies y + e = 4·8^ℓ·u with u odd. At the switch to offset e′:

> v₂(9^ℓ·u + (e′ − e)/4) = 3·(length of the next run).

Going into the final, cut-off run you only get ≥ 3ℓ′ − 2. Because u is odd and the shift (e′ − e)/4 is odd, the left side is automatically even. So one run's stop bit pays the first zero of the next run, and every word costs exactly 3K − 1 bits however many times it switches.

- The arena checks this law live on all 2,732 switches of every start below 2^16 on B₃,₂ (K6-5a-3).
- It also checks all 549 switches inside the gap-12 ladder records, K = 8..46 (K6-5a-4).
- Shifting the law by one bit gets rejected (K6-L2).

**3. Ghost repulsion (PROVED identity, COMPUTER-ASSISTED gaps).** F_K is a projected switch cube, r = r₀ + Σ ε_j·D_j. Its two closest points are always the shadows of the ghosts −5 and −9, at gap exactly |e₇ − e₃| = 4. Each one solves 9^K·u + C_w = 8^K·u with u its own image. Every other pair of classes is farther apart. Across the bulk the gaps grow at the cube's own rate (8/3)^K (MEASURED slope 1.457 against log₂(8/3) = 1.415).

**What sits on top.**

- The floor m₄₄ = 377,116,958,760,730,747,068,258,043 on B₃,₂ is replayed live (K6-5a-5). The B₃,₂ ladder slope is 2.06 bits per step. 475 explains that number as a fair 3-bit digit coin: three bits come back for every terminal zero digit, at P(zero) = 1/4.
- The (+5, +17) relay's "1.66" turned out to be a mirage. Pushed to K = 46 its ladder sits on slope 2.06 as well.

**The open sentence, sharpened.** "No positive integer free-runs forever on B₃,₂" is now the following statement about the switch cube:

> No positive integer below 2^(3K−1) other than a ghost shadow sits within distance r₀ of a cube vertex, for every K.

The run lengths are pinned by the refund valuations. So an eternal run would need an infinite chain of exact 2-adic coincidences 9^ℓ·u ≡ −(e′ − e)/4 mod 2^(3ℓ′). We have identities for every link in that chain and a fair-coin law for how often a link is long. We have no proof that the coin can't land on its edge forever.

## Lock 5b, rebuilt (Builds 476, 477, 478)

**1. Horizon-free block factor (PROVED bookkeeping, COMPUTER-ASSISTED).** Give every node v the same height H below it:

> Q_k(v; H) = Σ over the 2^k descendants u, k levels down, of (ρ^(S_u − S_v)·Z_(H−k)(u)/Z_H(v))².

- **The ghost is pinned by H, not by depth.** B32P's worst factor at depth 8 is 0.15, 0.35, 0.51, 0.78 and 0.83 for H = 8, 10, 12, 16 and 18 (K6-5b-1). 445's "0.97 → 0.17 at deep d" was the horizon all along, not contraction.
- **The honest machine holds the bar.** B₃,₂ at H = 18, k = 8 stays at ≤ 0.502 (ρ = ½) and ≤ 0.223 (ρ = 4/7) at every depth 0..10 (K6-5b-2).
- **The honest catch.** At fixed H = 12, B₃,₂'s worst node drifts *up* with depth, 0.03 → 0.21 → 0.45 at d = 2, 8, 16 (K6-5b-3). That's an extreme-value effect, since we're maxing over 2^d nodes. It's exactly why depth-uniformity is still open.

**2. The ρ⁴ shot bound (PROVED).**

> shot ≤ 2·(max_u |D − D̄| / g_j) / √N_d, with N_d = Z_d(ρ²)²/Z_d(ρ⁴) the squared-tilt ball count.

It reads as kernel size over the square root of the ball count. The arena rebuilds Z_d(ρ²) and Z_d(ρ⁴) exactly with fractions. N_d grows ×1.49 per level on average over d = 3..9 at ρ = ½, lumpy level by level (K6-5b-4). The bound holds on all 774 stored points (K6-5b-5). Cutting off the top four trunk levels removes about two-thirds of the ancestor cross terms. The catch is that the prefactor grows with the age j. At j ≥ 4 the bound is 20–400× the true shot noise.

**3. Pre-seam zero-run caps (PROVED size cap, COMPUTER-ASSISTED exhaustive caps).**

- **The size cap:** k_max(d) = max{k : m_k ≤ ⌊(9/8)^d·(8^d + 8)⌋ − 9}. It's 1, 3, 5, 5, 8, 9, 10, 15 at d = 1..8 and about 1.5·d after that. The arena rebuilds it live from the exact ladder (K6-5b-6).
- **The exhaustive caps:** walking the whole budget-W tree shows every positive input of binary weight ≤ 28 has pre-seam zero runs ≤ 8, and weight ≤ 46 has ≤ 16. The cap tracks W/3 (K6-5b-7).

**4. The τ horizon.** τ_m\* is independently certified for m = 79..82 at (50, 50, 50, 51). The arena replays the witnesses and checks their weights (K6-5b-8). For m = 83..86 Key 6.0 relies on the archive's own certifier alone, because 478 ran out of its time cap. So Key 6.0 quotes "1..86", with that caveat printed next to it (K6-5b-9).

**The open sentence, sharpened.** Over horizons, the ghost's block factor climbs to 1 and the honest one stays put. Over depths, the honest one creeps up. So the target is:

> sup over d of max_v Q₈(v; 18) < 1 on B₃,₂.

A proof needs a tail bound on lopsided nodes that beats the 2^d count. The ρ⁴ ball count is the natural tool, but its prefactor blows up with age.

## Side tracks flagged in the arena (not part of the seven locks)

These finished between Builds 480 and 499, and the arena keeps them from rotting:

- **The #406 weight floor (482):** all 9,323 open cells are certified ≥ 52 (COMPUTER-ASSISTED), so weight 52 is closed.
- **The 2⁸ shadow ray (483):** no power 2ⁿ with n > 8 on the ray has fewer than 18 zeros below its top trit (COMPUTER-ASSISTED).
- **The deep board (485):** below 10¹², only 65537 and 1492993 have 2¹⁰ in their 3-clock and a 2-clock dividing 2⁹·3⁶ (COMPUTER-ASSISTED). The arena re-checks the clock facts for both primes live.

## Scoreboard (strict counts PROVED only; workshop gives ½ for a finite certificate)

| Key | Locks 1–4 | 5a | 5b | 6 | strict | workshop |
|---|---|---|---|---|---|---|
| 1.0 | 0/4 | 0 | 0 | 0 | 0/7 | 0/7 |
| 2-naive | 1/4 | 0 | 0 | 0 | 1/7 | 1/7 |
| 2D | 3/4 | 0 | 0 | 0 | 3/7 | 3/7 |
| 2.0 | 4/4 | 0 | 0 | 0 | 4/7 | 4/7 |
| 3.0–3.3 | 4/4 | 0 | ½ | 0 | 4/7 | 4.5/7 |
| 3.4 | 4/4 | ½ | 0 | 0 | 4/7 | 4.5/7 |
| 4.0 | 4/4 | ½ | ½ | ½ | 4/7 | 5.5/7 |
| 5.0 | 4/4 | ½ | ½ | 1 | 5/7 | 6/7 |
| **6.0** | 4/4 | ½ | ½ | 1 | **5/7** | **6/7** |

The 3.4 row is my own reading, since the Key 4.0 sheet folded 3.4 into 4.0 and didn't score it separately (HEURISTIC). The free-run ladder is a finite certificate on 5a, and 3.4 had nothing on 5b. The 1.0–2.0 rows were scored on six locks in the Key 4.0 sheet. They're carried over here with Lock 6 at 0.

## Running it

```
python3 -I -B key6milestone500/scripts/key6_arena.py --verify          # 114/114, ~0.7 s CPU
python3 -I -B key6milestone500/scripts/key6_arena.py --verify --full   # 122/122, + harness, verifier files, name scans
python3 -I -B key6milestone500/scripts/verify500.py                    # writes raw/verify.txt, raw/key6_full.txt
```

The arena imports `key5arena450/scripts/key5_arena.py` (layer 1, which in turn imports `key4synthesis419/scripts/key4_arena.py`) and `seamcheck480/scripts/seam55_check.py` (layer 2). Both are read-only, with bytecode writing off. It writes nothing to disk.
