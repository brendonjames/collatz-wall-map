# Build 500: Key 6.0. Five hundred builds in, the key gets a new engine and the same score. Strict 5/7, workshop 6/7, one referee, 114/114 in 0.68 s of CPU

Folder: `key6milestone500/` (`scripts/`, `raw/`, `KEY6_SPEC.md`, this file). This is the milestone build. It takes the whole Key lineage, from Key 1.0's "every cylinder is a point" to Key 5.0's sign-quadrant law, and welds Builds 475–479 into the two half-locks. Then it scores every key side by side, honestly.

**Read-only deps used:**

- `key5arena450/`, imported as layer 1. It pulls in `key4synthesis419/` by itself.
- `seamcheck480/`, imported as layer 2.
- `cofactor475/`, `horizonfree476/`, `rho4shot477/`, `freecap8_478/` and `aperiodic479/` (raw files).
- `freecarry447/` (the exact ladder).
- `fast108_482/`, `ray16_483/` and `twobit10board_485/` (side-track flags).
- `reposync411/` and `harness294/`.

Nothing outside `key6milestone500/` was written.

| file | what it does |
|---|---|
| `KEY6_SPEC.md` | The spec sheet: lineage, seven locks, the rebuilt 5a and 5b, the two sharpened open sentences, the scoreboard. |
| `scripts/key6_arena.py` | The Key 6.0 referee. `--verify` gives 114 checks, `--full` gives 122. It writes only to stdout. |
| `scripts/verify500.py` | Runs the arena in both modes, scores it per layer, and runs a lethal control on the arena itself. Writes `raw/verify.txt` and `raw/key6_full.txt`. |
| `raw/key6_fast.txt` | A full transcript of one `--verify` run. |

---

## The short version

1. **The referee is three layers deep and costs under a second (COMPUTER-ASSISTED).**

   | layer | where it comes from | checks |
   |---|---|---|
   | 1 | Key 5.0 arena: Locks 1–4, the Key 4.0/5.0 halves of 5a and 5b, and Lock 6 | 53 |
   | 2 | the 480 seam: S475..S479 and six seam lethals | 36 |
   | 3 | new Key 6.0 checks: 6 on 5a, 9 on 5b, 3 side-track flags, 5 lethals, the scoreboard and the CPU bar | 25 |
   | **total** | | **114/114, 0.68 s CPU** (wall time about 2.2 s, mostly mount reads) |

   `--full` adds the harness selftest, the five per-build verifier files and name scans on both reports, for 122/122. The queue asked for at least 68 checks under 1.5 s. We're at 114 checks and 0.68 s.

2. **Lock 5a now runs on three exact gears (PROVED).**
   - **The lattice identity:** 8^K·y_K = 9^K·y₀ + C_w, replayed on all 254 classes of F_K, K = 2..8.
   - **The switch refund:** v₂(9^ℓ·u + (e′ − e)/4) = 3·(next run). It's checked live on **every switch of every start below 2^16** on B₃,₂, 2,732 of them, plus all 549 switches inside the gap-12 ladder records.
   - **Ghost repulsion:** the shadows of −5 and −9 are the only pair at gap 4 in F_K, and each one solves 9^K·u + C_w = 8^K·u.

   On top of those, the K = 44 floor is replayed live. Its neighbour m₄₄ − 8, in the same letter class, dies before 44 steps.

3. **Lock 5b now runs on the horizon-free factor (PROVED bookkeeping, COMPUTER-ASSISTED tables).**
   - The ghost's block factor climbs with the height H alone (0.15 → 0.83), so 445's apparent contraction was a horizon artifact.
   - The honest B₃,₂ stays at ≤ 0.502 at H = 18 across depths 0..10.
   - The ρ⁴ ball count N_d, rebuilt exactly with fractions, grows ×1.49 per level.
   - The size cap and the exhaustive caps are rebuilt or replayed.
   - τ_m\* has an independent certificate to m = 82, and the archive covers m = 83..86 with a caveat printed next to it.

4. **The score doesn't move, and that's the honest answer.** Key 6.0 is strict 5/7, workshop 6/7, exactly like Key 5.0. Neither open sentence closed:
   - **5a:** there's still no proof against an aperiodic eternal free run.
   - **5b:** at fixed H, the honest machine's worst node *drifts up* with depth (0.03 → 0.45 at H = 12), so no depth-uniform bound is in hand.

   What Key 6.0 buys is that both sentences are now stated in terms of objects we can compute exactly. 5a becomes a chain of 2-adic coincidences priced by a fair 1/4 coin. 5b becomes a tail bound on lopsided nodes that has to beat the 2^d count.

---

## How the arena is wired, and why it imports instead of copying

Key 5.0's arena already imports Key 4.0's arena, so the chain now reads Key 4 → Key 5 → the seam → Key 6. Every layer runs the *original* code from its own build folder, read-only, with bytecode writing off. That's deliberate:

- **Copying rots.** If someone later "fixes" a check in `key5arena450/`, a copied version here would quietly disagree with it. An import means there's one source of truth.
- **A failure upstream is a failure here.** If any file in 445–479 that the arena reads changes, the Key 6 score drops.
- **The CPU is cheap.** Layer 1 costs about 0.56 s, layer 2 about 0.1 s, and layer 3 about 0.02 s, because its live sweeps are small exact loops.

Two small pieces of wiring:

- The Key 4.0 arena has a wall-clock timing check (A37) that the network mount can miss. Key 5.0 already excluded it in favour of a CPU bar, and Key 6.0 does the same (K6-TIME).
- The seam's own `archive()` step, which re-runs the Key 5.0 arena as a subprocess, would double-count layer 1. So the arena calls it only in `--full` mode, with the subprocess part off.

## Layer 3 in detail

### Lock 5a (6 checks)

| id | type | what |
|---|---|---|
| K6-5a-1 | live | lattice identity on all 254 classes of F_K, K = 2..8 |
| K6-5a-2 | live | ghost shadows are the unique gap-4 pair at K = 3, 5, 7, 9; both solve the fixed-word identity exactly |
| K6-5a-3 | live | switch-refund law on all 2,732 switches of every B₃,₂ start below 2^16 |
| K6-5a-4 | live | the same law on the 549 switches of the gap-12 ladder records K = 8..46 |
| K6-5a-5 | live | m₄₄ free-runs ≥ 44 steps, m₄₄ − 8 doesn't, ladder non-decreasing |
| K6-5a-6 | live | ladder slope over K = 8..44 is 2.062 |

When I first wrote the refund law, I wasn't sure the *first* run of a start obeyed "y + e = 4·8^ℓ·u with u odd", since a start isn't the output of a switch. It does, on every start tested. The reason is the same one that makes it work everywhere else: the run stops exactly when the next letter's residue test fails, and that's a statement about the bits of y + e, not about where y came from.

### Lock 5b (9 checks)

| id | type | what |
|---|---|---|
| K6-5b-1 | stored 476 | ghost Q₈ at depth 8 climbs strictly in H: 0.15, 0.35, 0.51, 0.78, 0.83 |
| K6-5b-2 | stored 476 | honest B₃,₂, H = 18, k = 8: max 0.502 (ρ = ½), 0.223 (ρ = 4/7), depths 0..10 |
| K6-5b-3 | stored 476 | the honest catch: fixed H = 12 drift 0.03 → 0.21 → 0.45 (keeps 5b OPEN on purpose) |
| K6-5b-4 | live exact | N_d = Z_d(ρ²)²/Z_d(ρ⁴) grows ×1.49 per level on average, d = 3..9 |
| K6-5b-5 | stored 477 | shot ≤ ρ⁴ bound on all 774 points |
| K6-5b-6 | live | size cap k_max(d) rebuilt from the exact ladder, equal to stored for d = 0..30 |
| K6-5b-7 | stored 478 | exhaustive caps: ≤ 8 to weight 28, 16 at weight 46, cap/W in [0.33, 0.37] |
| K6-5b-8 | stored + live | τ certificates for m = 79..82 replayed (survival and weight) |
| K6-5b-9 | flag | m = 83..86 rests on the archive's certifier only |

K6-5b-3 is a check that *passes when the news is bad*. I put it in on purpose. If somebody later reran 476 and the drift vanished, that would be great news, but it would also mean the archive had changed under us. Either way the referee should notice.

One surprise from K6-5b-4: the per-level growth of N_d is lumpy at small depth (×2.95, ×0.73, ×2.79, ×0.93, ×1.53, ×1.30 for d = 3..9). The ball count actually *drops* at two steps. 477's ×1.30 is a fit over d = 10..20, where it has settled. So the check asks for the geometric mean (×1.49) and for N₉ > N₆ > N₃, not for a step-by-step increase. A step-by-step increase is false at this depth (MEASURED).

### Side-track flags (3 checks)

The weight-52 floor (482), the shadow-ray floor of 18 (483) and the two deep-board primes (485). For 485, both primes are re-checked live: p ≡ 1 mod 1024, 2^(2⁹·3⁶) ≡ 1 mod p, and 2¹⁰ divides the 3-clock. I got that last one wrong on the first pass: I tested "3 is a non-residue", which is a different and stronger condition, and 1492993 fails it, because its 3-clock is 2¹⁰·3⁶ while p − 1 = 2¹¹·3⁶. The right test raises 3 to the odd part of p − 1 times 2⁹.

### Lethals (5 checks)

- **K6-L1:** C_w off by one breaks the lattice identity.
- **K6-L2:** a refund law claiming one extra bit gets rejected on 25 switches below 4096.
- **K6-L3:** feeding the ghost's table into the honest bar (< 0.55) fails it.
- **K6-L4:** deleting the lowest set digit of the m = 82 witness kills it before step 82.
- **K6-L5:** m₄₄ + 8¹⁰ doesn't free-run 44 steps.

`verify500.py` also runs a lethal on the arena itself. A copy with one wrong class count (255 instead of 254) has to exit non-zero at 113/114, and it does.

## The lineage scoreboard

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

The 3.4 row is my reading (HEURISTIC), since earlier sheets never scored 3.4 on its own. Rows 1.0–2.0 come from the six-lock sheet, with Lock 6 set to 0.

The flat line from 5.0 to 6.0 is what 500 builds of honesty look like. The scoreboard counts *proofs*. Builds 475–479 produced a lot of proofs, but they're proofs of the gears (the identity, the refund, the size cap, the shot bound), not of the two sentences the gears are supposed to drive. I'd rather show a flat line than invent a "¾".

## Claims and tags

| claim | tag |
|---|---|
| 8^K·y_K = 9^K·y₀ + C_w, word ↔ class bijection | PROVED |
| switch refund v₂(9^ℓ·u + (e′ − e)/4) = 3·(next run); every word costs 3K − 1 bits | PROVED (live-checked on 3,281 switches) |
| ghost shadows are the unique gap-\|e₇ − e₃\| pair of F_K | PROVED identity, COMPUTER-ASSISTED K ≤ 23 |
| bulk gaps grow at (8/3)^K | MEASURED |
| m_K exact to K = 44 (B₃,₂), K = 46 (gap 12) | COMPUTER-ASSISTED |
| horizon-free Q_k(v; H): ghost pinned by H, honest ≤ 0.502 at H = 18, d ≤ 10 | COMPUTER-ASSISTED |
| honest depth drift at fixed H | MEASURED |
| ρ⁴ shot bound | PROVED |
| N_d growth ×1.49 per level (d = 3..9), lumpy | COMPUTER-ASSISTED (exact fractions) |
| size cap k_max(d) | PROVED |
| pre-seam caps ≤ 16 for weight ≤ 46 | COMPUTER-ASSISTED |
| τ_m\* to m = 82 independent, 83..86 archive only | COMPUTER-ASSISTED |
| Key 6.0 = strict 5/7, workshop 6/7 | PROVED (as a count of PROVED locks) |
| no aperiodic eternal free run on B₃,₂ | OPEN |
| depth-uniform block factor < 1 | OPEN |
| 3.4 row of the scoreboard | HEURISTIC |

## What I'd try next

1. **5a: price the coincidence chain.** The refund law turns an eternal run into an infinite sequence of exact valuations. Each long valuation costs a fair 1/4 coin flip per zero digit. A "no edge-landing forever" proof would need the coin flips to be *forced* rather than random. So the place to look is whether the cube's generators D_j have a 2-adic independence that forbids infinitely many coincidences.
2. **5b: a tail bound on lopsided nodes.** The drift at fixed H is a max over 2^d nodes. We need a count of nodes with Q ≥ θ that grows more slowly than the contraction the other nodes give. The ρ⁴ ball count is the natural candidate if its age prefactor can be tamed, for example by bounding the *typical* deviation instead of the worst one.
3. **Push τ independent past 82.** This needs the meet-in-the-middle certifier 478 sketched.
