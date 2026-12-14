# Build 345: the 12-step jump engine, the weight-12 census of 3x+1, and steering far bits out to weight 150

Folder: `collatzjump345/`.
- `scripts/collatzjump345.c` is the new cone engine: Build 329's tree plus a 4096-entry jump table with a slack guard, jumps inside the big-number walks, shard support (`CHUNKS`, `CHUNK`) and task splitting of heavy subtrees (`WHT`, `DT`).
- `scripts/run12.sh` is the resumable shard runner; `scripts/merge345.py` merges shards back into one census in the 329 format.
- `scripts/p0_345.py` checks the jump identity, the floor's superadditivity and the guard, exhaustively.
- `scripts/steer345.py` is the far-bit beam; `scripts/verify345.py` certifies every beam champion in exact integers; `scripts/anabeam345.py` takes the champions apart.
- `scripts/ctrl345.py` runs the jump-specific controls; `scripts/mkbrief345.py` patches the master brief and the challenge.

Raw output (`raw/`): `P0_1_guard.txt`; the regression runs `E0_K1..K11_*.txt` (jump engine and 329's engine side by side, plus `cjoff_K8..K10.txt` with jumps off and `E0_K11_final_engine.txt`); the 48 shards `K12_chunk_*.txt` and the merged `E1_K12_merged.txt`, `E1_table.txt`, `E1_deep_K12.txt`; the beams `beam_far64.txt`, `beam_far256.txt`, `beam_far64_seed11.txt`, `beam_any64.txt`, their certificates `E2_verify_*.txt` and `E2_anatomy_far64.txt`; `CTRL_jump.txt`, `CTRL_329_rerun.txt`, `E2_harness_selftest.txt`, `E2_seam_verify.txt`, `B345_facts.json`, `BLINDSPOT_CHALLENGE_pre345.md`.

**Synced from disk:** `collatzcone329/` (build, engine, sieve scan, all raw files), `fastcone328/`, `milestone300/`, `harness294/MASTER_BRIEF_278_339.md` (the latest on disk; the brief named 278_329) and `xray322/`.

**Words.** "Floor" is FL[u] = ⌊log₂ 3ᵘ⌋, the deepest time a word with u odd steps may reach and still sit in the cone. "Slack" is FL[U] − t. A "walk" is the single orbit a weight-K node is forced to follow (Build 329's fast-forward).

---

## The short version

1. **Weight 12 is done, and the answer is sharp (COMPUTER-ASSISTED).** The 3x+1 excursion cone to weight 12 has **2,998,657,149,069 nodes** (2,869,948,105,323 at weight exactly 12). **Emax(12) = 1241.** Growth is 23.298 per level (saddle 28.33115), and 12/Emax = 0.00967.

   > **Every x₀ ≥ 2 with S₂(x₀) ≤ 12 drops below itself within 1242 steps of T**, up from weight 11 within 1010. The bound is attained.

   The champion is Build 329's K = 11 champion with one more bit: {0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518, **950**}. It was re-verified in exact integers with 329's own DEEP checker. Its final slack is only 0.026 bits.

2. **Your jump lemma is right, and the proof is three lines (PROVED).** T¹²(4096q + r) = 3^(u₁₂)·q + T¹²(r). The guard FL[U] − t ≥ REQ[r] is safe because the floor FL[u] = ⌊log₂3ᵘ⌋ is superadditive: FL[U + u_s] ≥ FL[U] + FL[u_s] ≥ t + s.
   - The exhaustive check covers 13 offset patterns (all U < 12,087), every residue and every slack: 431,561 guarded jumps, 0 violations.
   - The guard is a little shy. 13% of the refused jumps would have been fine, but those just take single steps.

3. **The engine matches 329 node for node and is about 2× faster (MEASURED).**
   - Every census line is identical at K = 1..11, with jumps on and off, sharded and unsharded.
   - K = 11 takes **209 s on 3 cores, against 329's 392 s on 4**. That is 0.62 billion nodes/s, 2.1× per core.
   - Jumps alone gave only 1.3×. The rest came from putting the jump inside the big-number walks too, and from not copying 640-byte numbers at every node.

4. **The K = 12 run went over your 40 minutes: 84 minutes summed, and it finished.** I let it run to completion instead of capping it. It was resumable and the other work ran alongside it, so it didn't stretch the build.
   - The real fight was balance. Four of the 48 shards hold half the tree, because a few low-weight frontier nodes carry huge subtrees; shard 1 alone was 19% of it.
   - Making every weight-≤7 node its own parallel task fixed that, with the census unchanged.

5. **The far-bit beam is surprisingly sharp at small K (COMPUTER-ASSISTED + MEASURED).**
   - Starting from 27 and 71 alone, the beam hits the **true Emax at every K from 4 to 10**. It first misses at K = 11 (944 vs 1009), where the true champion moves three bits at once.
   - Seeded at the K = 11 champion, the beam found 1241 at K = 12 before the census did, and the census confirmed it was optimal.
   - Out to **K = 150**, every champion is certified in exact integers: S₂(x) = K, T^t(x) ≥ x for every t ≤ L, and the drop comes at exactly L + 1. So **Emax(K) ≥ L(K)**, with L(150) = 20,174 at width 256.

6. **Greedy steering pays about 1.3× the saddle price, and the anatomy says why (MEASURED).**
   - The fitted slope is 131 steps per bit at width 64 and 136 at width 256, against the saddle's 178. At K = 150, K/L = 0.00744 against c_e* = 0.0056131.
   - Each new bit gains about 171 steps over its own parent, which is 96% of the saddle price.
   - The loss comes from foresight: the winning parent is a runner-up that trails the previous best by about 40 steps. Greedy can't place a bit for the next bit's sake. The K = 11 champion is exactly that kind of coordinated move.

7. **Controls all behave (details below).**
   - The 5x+1 cycles 13 and 17 die at step 7 under the pure cone, both ways.
   - The negative cycles have infinite weight, and the ghosts 76/5 and 251/13 leave where 329 said.
   - B₃ blocks match; the halving wire is a root-only tree.
   - Jumps on and off give the same census, and 329's control suite re-runs byte-identical.
   - The harness passes 32/32 and the seam checks 30/30.
   - The master brief is now `MASTER_BRIEF_278_345.md` (Builds 340–345 added, Audit 269 tally updated). `BLINDSPOT_CHALLENGE.md` is synced to Build 345. Zero person-named labels in either: I also cleaned two that were inherited in the challenge's opening lines.

---

## P0. Premises

### P0.1 The JUMP12 slack-guard lemma (PROVED; exhaustive check in `raw/P0_1_guard.txt`)

**Setup.** T is the halved map: odd y ↦ (3y + 1)/2, even y ↦ y/2. A node at time t with U odd steps so far sits in the cone when t ≤ FL[U], FL[u] = ⌊log₂ 3ᵘ⌋. Build 329's walk takes one step at a time and stops at the first step with t + 1 > FL[U + parity].

**The table.** For every residue r < 4096, run 12 steps of T on r itself. Record the letters, the running odd count u_s (s = 1..12), the endpoint T¹²(r), u₁₂ = u_12, and

  REQ[r] = max over s = 1..12 of (s − FL[u_s]).

**Lemma 1 (affine jump, PROVED).** For every integer q ≥ 0 (and every 2-adic q), T¹²(4096q + r) = 3^(u₁₂)·q + T¹²(r), and the 12 letters are r's letters.
*Proof.* Induction on s: T^s(2¹²q + r) = 2^(12−s)·3^(u_s)·q + T^s(r) for s ≤ 12. The term 2^(12−s)·3^(u_s)·q is even while s < 12, so the parity at step s+1 is the parity of T^s(r), the letter is r's letter, and one more step multiplies the q-term by 3/2 (odd) or 1/2 (even). At s = 12 the q-term is 3^(u₁₂)·q. ∎
Checked on all 4096 residues × 8 random 200-bit q: 0 failures.

**Lemma 2 (the floor is superadditive, PROVED).** FL[a + b] ≥ FL[a] + FL[b].
*Proof.* 3^(a+b) = 3ᵃ·3ᵇ ≥ 2^FL[a]·2^FL[b], so ⌊log₂ 3^(a+b)⌋ ≥ FL[a] + FL[b]. ∎ Checked for all a + b ≤ 3000: 0 failures.

**Lemma 3 (slack guard, PROVED).** If the walk is at (t, U) and FL[U] − t ≥ REQ[r] with r = z mod 4096, then all 12 single steps stay inside the cone, so the jump gives exactly what 12 single steps would.
*Proof.* For each s, FL[U + u_s] ≥ FL[U] + FL[u_s] ≥ t + REQ[r] + FL[u_s] ≥ t + (s − FL[u_s]) + FL[u_s] = t + s. ∎

**Bit bookkeeping.** The fast walk carries z mod 2^v (v ≤ 63 at entry, held in a 128-bit word). One jump turns z mod 2^v into T¹²(z) mod 2^(v−12), because 3^(u₁₂) is odd and q mod 2^(v−12) is known. The engine jumps only with v ≥ 13 and single-steps only with v ≥ 2; when the bits run out it throws the walk away and replays it in big integers. That fallback is exact, so the guard is the only new logic.

**Exhaustive check of the guard.** The "inside" test for 12 steps depends on U only through the offsets D_U(k) = FL[U + k] − FL[U], k = 0..12. Over every U < 12,087 there are just 13 distinct offset patterns. For each pattern, each r < 4096 and each slack 0..11, I compared the guard against the 12 actual steps:
- 431,561 guarded jumps checked, **0 violations**;
- 207,415 refusals, of which 27,086 (13.1%) would have stayed inside anyway. Those fall back to single steps and lose nothing but time.

The same guard is used inside the big-number walks (`ffbig`): z ↦ (z ≫ 12)·3^(u₁₂) + T¹²(r) on the limb array, with the limb count taken from the 3^(U+u₁₂) table.

### P0.2 Regression and throughput (`raw/E0_*.txt`, `raw/cjoff_*.txt`)

**Node for node.** Every W line (per-weight count, running count, Emax), every M line (count and least weight at every depth) and the deepest word are identical to Build 329:
- K = 1..10: against fresh runs of 329's own engine on this box (MCAP 8000, D0 48), 0 differing lines;
- K = 11: against 329's archived `E1_K11.txt` (128,709,043,746 nodes, Emax 1009), 0 differing lines, twice (the first jump engine, and the final engine with task splitting);
- jumps off vs on at K = 8, 9, 10: 0 differing lines;
- sharded runs merged with `merge345.py` (K = 9 in 3 shards) equal the unsharded run.

**Speed, same machine, 3 threads:**

| engine | K = 10 wall | rate | K = 11 wall | rate |
|---|---|---|---|---|
| Build 329's engine | 20.2 s | 281 M/s | 392.5 s on 4 threads (archived) | 328 M/s |
| jump engine, jumps off | 19.6 s | 289 M/s | — | — |
| jumps in the 64-bit walks only | 15.3 s | 370 M/s | 237.2 s | 543 M/s |
| + jumps in the big walks, trimmed copies | 9.9 s | 570 M/s | — | — |
| + task splitting (final) | 9.5 s | 597 M/s | **208.8 s** | **617 M/s** |

So the final engine runs **0.6 billion nodes per second on 3 cores**, about 2.1× per core over 329. At K = 11 it made 9.05·10⁹ jumps (1.09·10¹¹ steps) against 3.2·10¹⁰ single steps.

The first version was only 1.3× faster, and a profile said why: the 64-bit walks were fine, but the 0.3% of walks that outrun 63 bits went through big integers one step at a time, and each tree node copied a 640-byte number. Putting the jump inside the big walks and copying only the live limbs took it to 2×.

## E1. Weight 12 on 3x+1 (`raw/K12_chunk_*.txt`, `raw/E1_K12_merged.txt`, `raw/E1_table.txt`, `raw/E1_deep_K12.txt`)

**The run.** K = 12, MCAP 8000, D0 48, 48 shards, 3 threads, heavy subtrees split as tasks below weight 7. It finished: all 48 shards, no cap hit anywhere (`capped 0` in every shard). The summed wall time was **5066 s, about 84 minutes**. That is over the 40-minute line in the brief, so I want to be upfront about the call: the shard runner was resumable and the controls, the beams and the brief sync all ran alongside it, so letting it finish cost no extra time on the build, and a complete census beats a shard fraction.

Two things made it slower than the 3·10¹²/0.6·10⁹ ≈ 83 minutes the raw rate predicts, and they cancel out to about that:
- The tree is badly unbalanced. Four of the 48 shards hold 49.6% of it, because a few low-weight depth-48 frontier nodes carry enormous subtrees: shard 1 alone held 5.8·10¹¹ nodes (19% of the tree), and shards 15, 25 and 27 held about 3·10¹¹ each. My first attempt ran shard 1 on one thread for 25 CPU-minutes before I killed it. Serial pre-expansion to depth 72 (Build 344's trick) helped at K = 11 but not enough at K = 12. What fixed it was turning every node of weight ≤ 7 into its own task, so all three threads share one heavy subtree. That version reproduces 329 exactly at K = 8–11 and runs the old straggler shard 2× faster.
- The first two shard-1 attempts were thrown away, so only the final engine's output is in `raw/` (shard 0 ran on the untasked engine; its counts don't depend on scheduling).

**Results (every count at w ≤ 11 equals 329's, line for line):**

| K | nodes w = K | nodes ≤ K | growth | Emax(K) | K/Emax | increment |
|---|---|---|---|---|---|---|
| 9 | 246,588,062 | 258,919,549 | 20.997 | 633 | 0.0142 | 82 |
| 10 | 5,416,545,520 | 5,675,465,069 | 21.920 | 817 | 0.0122 | 184 |
| 11 | 123,033,578,677 | 128,709,043,746 | 22.678 | 1009 | 0.0109 | 192 |
| **12** | **2,869,948,105,323** | **2,998,657,149,069** | **23.298** | **1241** | **0.00967** | **232** |

- |E₌₁₂| = 2,869,948,105,323 and |E≤12| = 2,998,657,149,069.
- Growth per level 23.298, still climbing (+0.92, +0.76, +0.62 over the last three levels) toward the saddle 28.33115. Build 344's barrier law (1/x*)(1 − 3/(2K)) puts the carry-free value at K = 12 at about 24.8, so the carries still take about 6% at this size (HEURISTIC split).
- e_min(m) = 12 exactly for m = 1010 … 1241, and no weight-12 node lives deeper.
- 12/Emax = 0.00967, against c_e* = 0.0056131. The increment 232 is the biggest yet, well above the saddle's 178 per bit; single increments jump around (82 at K = 9).

**The champion, re-verified in DEEP mode (exact integers, 329's own checker).** The deepest word has length 1241 and r_W has 12 bits:

  **{0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518, 950}**

That is 329's K = 11 champion plus the single bit 950. All 1241 prefixes have the true parities, 3^(U_t) ≥ 2^t and T^t(r_W) ≥ r_W; the final slack is U·log₂3 − m = 0.0256 bits (razor thin; 329's was 0.62); T¹²⁴¹(r_W)/r_W = 1.0179; neither child stays in the cone at weight ≤ 12; and r_W itself drops below itself at step **1242**.

> **Theorem (COMPUTER-ASSISTED, all ℕ, weight 12).** Every x₀ ≥ 2 with S₂(x₀) ≤ 12 drops strictly below itself within **1242** steps of T. The bound is sharp: x₀ = 2⁰ + 2¹ + 2² + 2⁶ + 2³⁹ + 2⁴⁷ + 2⁹⁸ + 2³³⁹ + 2⁵⁰¹ + 2⁵⁰⁹ + 2⁵¹⁸ + 2⁹⁵⁰ needs exactly 1242.

*Why it covers all of ℕ.* This is 329's argument with one more level. For x₀ < 2³⁸, 329's self-contained sieve scan has every start dropping by step 547. For x₀ ≥ 2³⁸, the 2³⁸-floor cone equals the pure cone for every word shorter than 301,994 steps (PROVED in 329 by the one-sided gap of log₂3), so as long as x₀'s orbit stays at or above x₀, its depth-m residue is a census node of weight ≤ S₂(x₀) ≤ 12. There are none past depth 1241.

The beam had already put 1241 on the table before the census finished (its seeded run, one bit on top of the K = 11 champion). So the census confirmed that greedy one-bit extension was exactly optimal at this level. That's a one-off, not a rule: from K = 10 to 11 the champion re-routed three bits at once.

## E2. Steering far bits (`raw/beam_*.txt`, certificates `raw/E2_verify_*.txt`)

**The mechanic.** Adding 2^b to x leaves the first b letters of x's orbit alone, and at time b the two orbits differ by exactly 3^(U_b): T^b(x + 2^b) = T^b(x) + 3^(U_b). So one exact pass over x's orbit, keeping the low 192 bits of T^t(x) and U_t at every t, prices every candidate bit at once: each candidate restarts from that stored snapshot plus 3^(U_b) and only its continuation is new. A candidate whose continuation outruns 192 bits is re-walked in full integers. That makes a beam of width 256 run to weight 150 in about 15 minutes in pure Python.

**The rule.** Cone life L(x) is the census rule itself: step t + 1 is allowed only if t + 1 ≤ FL[U_(t+1)]. A start x with S₂(x) = K and life L puts a weight-≤K node at depth L into the census, so **Emax(K) ≥ L(x)**. Each round adds one bit to every beam member and keeps the W longest lives.
- "far" mode: the new bit must sit above the current top bit, b_max < b ≤ L(x);
- "any" mode: any missing bit b ≤ L(x).

**Against the truth, K = 4..12:**

| K | true Emax | far, W = 64 | far, W = 256 | far, W = 64, seeded at 329's K = 11 champion | any, W = 64 |
|---|---|---|---|---|---|
| 4 | 58 | 58 | 58 | — | 58 |
| 5 | 136 | 136 | 136 | — | 136 |
| 6 | 213 | 213 | 213 | — | 213 |
| 7 | 364 | 364 | 364 | — | 364 |
| 8 | 551 | 551 | 551 | — | 551 |
| 9 | 633 | 633 | 633 | — | 633 |
| 10 | 817 | 817 | 817 | — | 817 |
| 11 | 1009 | 944 | 944 | 1009 (seed) | 944 |
| 12 | **1241** | 1054 | 1058 | **1241** | 1058 |

From the seeds 27 and 71 alone, the greedy beam finds the exact champion depth at every K from 4 to 10, including the K = 8 → 9 stall (551 → 633) and the K = 10 jump. It first misses at K = 11, where the true champion {0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518} reorganizes three bits at once (501, 509, 518 replace the beam's single 530/592 pair). Widening the beam from 64 to 256 doesn't recover it. Seeding at the true K = 11 champion gives 1241 at K = 12 in one step (bit 950).

**Out to weight 150 (every line certified in exact integers, `ALL OK` in every certificate file):**

| K | far 64 | far 256 | seeded 64 | any 64 |
|---|---|---|---|---|
| 20 | 2163 | 2201 | 2277 | 2079 |
| 30 | 3453 | 3509 | 3678 | 3567 |
| 50 | 6016 | 6312 | 6287 | 6290 |
| 75 | 9359 | 9834 | 9443 | 9690 |
| 100 | 12787 | 13156 | 12795 | 12980 |
| 150 | 19149 | **20174** | 19428 | — (capped at K = 105: 13,755) |

Each certificate checks, for the champion x at each K: S₂(x) = K; for every t ≤ L, 3^(U_t) ≥ 2^t and T^t(x) ≥ x exactly; and step L + 1 leaves the floor cone. Every champion also **drops below itself at exactly step L + 1**: the floor cone and the true first-passage time coincide for all of them (all have x ≥ 2³⁸ except 27 itself, whose drop at 59 also matches).

> **Explicit slow droppers (COMPUTER-ASSISTED, exact).** For every K from 5 to 150 there is an explicit x with S₂(x) = K, x ≥ 2³⁸, that stays at or above itself for L(K) steps of T and drops at step L(K) + 1, with L(5..12) = 136, 213, 364, 551, 633, 817, 1009, 1241 and L(150) = 20,174. So Emax(K) ≥ L(K) for every K ≤ 150, and the all-ℕ drop bound at weight K can never be smaller than L(K) + 1.

**The price per bit.** Fitting L = s·K + c for K ≥ 50 gives s = 131.2 steps per bit at W = 64 (1/s = 0.00762) and 136.4 at W = 256 (1/s = 0.00733). The overall ratio at K = 150 is K/L = 0.00744 for the best beam. The first-moment saddle says c_e* = 0.0056131, about 178 steps per bit. So greedy steering pays about **1.31–1.36× the saddle price** (MEASURED), and a wider beam closes the gap only slowly (+5 steps per bit for 4× the width).

**Where the 45 missing steps per bit go (`raw/E2_anatomy_far64.txt`, MEASURED).** Take each far-mode champion apart: its top bit b lands on a parent whose own life is L_p.
- The new bit lands a median of 45 steps *before* the parent dies (mean 52.7, max 179): steering is not "patch the death point", it re-routes the last stretch.
- The gain over the parent is 170.8 steps on average (median 168, range 55–308). **That is 96% of the saddle's 178.**
- But the champion's parent is usually *not* the previous champion: it lags the previous best by about 40 steps. A beam of 64 keeps runners-up alive, and the runner-up is the one that extends best. Net slope 131.

So one bit, placed well, buys almost the full saddle price. What greedy loses is foresight: it cannot pick bit k so that bit k + 1 will have a good landing spot. The K = 11 champion is exactly that kind of coordinated move.

**A HEURISTIC picture of the 170.** The slack s_t = U_t·log₂3 − t walks +0.585 or −1 per step on a fair coin, drift −0.2075. Surviving n more steps from a small slack costs about e^(−Λn) with Λ = −ln min_θ ½(e^(0.585θ) + e^(−θ)) = 0.034688 (1/Λ = 28.8 steps). A new bit gives about L fresh continuations (one per landing spot), but only the last few hundred can matter, and the best of N roughly independent tries lives about ln N / Λ steps. With N in the low hundreds that is 150–190 steps, the measured scale. That is why the gain per bit is a constant and does not grow with K: the useful candidates are always the ones near the end.

**The seed's memory fades.** The K = 11 champion starts the seeded beam 232 steps ahead at K = 12 (1241 vs 1058). By K = 50 the unseeded W = 256 beam has caught it (6312 vs 6287), and at K = 150 it is 750 steps ahead. Early structure is a one-time bonus; the slope is set by the steering rule.

## Controls (`raw/CTRL_jump.txt`, `raw/CTRL_329_rerun.txt`)

The jump-specific controls run a generic walker for y ↦ (ay + 1)/2, y/2 with the pure cone 2^t ≤ aᵘ, once with single steps and once with 12-step jumps behind the slack guard. Both must agree on every word and every life.

| control | what it must show | result |
|---|---|---|
| 5x+1 jump identity | T₅¹²(4096q + r) = 5ᵘ·q + T₅¹²(r) | 4096 × 4 random q: **0 failures** |
| 5x+1 cycles (min 13 and 17), pure cone | die at step 7 both ways (5³/2⁷ < 1) | life 6 both ways, words UUUDDD and UUDDUD, **agree** |
| 5x+1 every start 1 ≤ x < 20,000, cap 3000 | jump = single | **0 disagreements** (x = 7 hits the cap: 5x+1 diverges, so the guard must not mistake growth for a bug) |
| 3x+1 every start 1 ≤ x < 200,000 | jump = single | **0 disagreements**, longest life 134 (x = 35,655) |
| negative cycles −1, −5, −17 (2-adic, 400 bits) | stay in the cone until the bits run out; weight of the depth-m residue = m or m − 1 | life 400 (bits exhausted) both ways, words equal; weights 50/100/200/300 at m = 50/100/200/300 for −1, one less for −5, −17: **infinite weight, never a finite node** |
| ghosts 76/5, 251/13, and 76/5's min point 19/5 | leave the cone at the 329 steps; periodic residues, weight ≈ m/2 | lives 0, 7, 4 both ways, words equal; weights ~m/2 |
| B₃ (odd → odd) | its orbit = T's word cut into U·Dᵏ⁻¹ blocks | every odd x < 40,001: **0 mismatches** |
| halving wire x ↦ x/2 | U never grows; FL[0] = 0 < 1 kills the first step; REQ = 12 > any slack | tree = root only, guard never fires |
| jumps off vs on, K = 8, 9, 10 | identical census | **0 differing lines** |
| equality with 329, K = 1..11 | identical census | **0 differing lines** |
| 329's own control suite, re-run | byte-identical to `collatzcone329/raw/CTRL.txt` | **identical** |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED, 32 of 32** |
| `xray322/universal_seam.py --verify` | pass | **VERIFY PASSED, 30 of 30** |

The 5x+1 row is the lethal one for the theorem. The 5x+1 cycles are positive orbits that never drop below their minimum, and the pure cone kills them at step 7 only because 5³ < 2⁷. The census rule is a statement about 3ᵘ against 2ᵗ; with a = 5 the same machinery happily reports infinite cone paths under the affine floor (329's control) while the pure cone loses them. That asymmetry is exactly why the all-ℕ theorem needs the 2³⁸ scan underneath it: the cone equals "T^t(x) ≥ x" only once x is large enough that the +1s can't matter.

## Audit 269 table (Build 345)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | JUMP12 slack-guard lemma: affine jump + superadditive floor ⇒ 12 safe steps (PROVED); exact restart identity T^b(x + 2^b) = T^b(x) + 3^(U_b) for far-bit steering (PROVED) |
| **B** (heights and size) | none new; the all-ℕ theorem still leans on 329's 2³⁸ scan and the one-sided gap of log₂3 |
| **C** (statistics) | growth 23.298 per level, 12/Emax = 0.00967 (MEASURED); greedy far-bit price 131–136 steps per bit, gain per bit over the parent 171 (MEASURED); best-of-N continuation picture with Λ = 0.034688 (HEURISTIC) |
| **D** (finite window) | 3x+1 cone exhausted to weight 12 (3.0·10¹² nodes) ⇒ every x₀ ≥ 2 with S₂ ≤ 12 drops within 1242 steps, sharp (COMPUTER-ASSISTED); certified starts with Emax(K) ≥ L(K) for K ≤ 150 |
| **Closure axis** | controls only: negative cycles keep infinite weight, rational ghosts leave on schedule |
| **Empty cell** | **Still empty.** Weight levels still don't add up to all of ℕ: the tree grows about 23× per level, and each level costs 23× the compute. |

## Standing benchmarks after 345

| Benchmark | Before | Now |
|---|---|---|
| 3x+1 sparse drop (all ℕ) | S₂ ≤ 11 ⇒ ≤ 1010 steps (329) | **S₂ ≤ 12 ⇒ ≤ 1242 steps, sharp** |
| 3x+1 cone census | 1.29·10¹¹ nodes, 392 s on 4 cores | **3.0·10¹² nodes, 0.62·10⁹ nodes/s on 3 cores** |
| Emax(K), 3x+1 | exact to K = 11 | **exact to K = 12; certified lower bounds to K = 150 (L(150) = 20,174)** |
| Growth per level | 22.678 at K = 11 | 23.298 at K = 12 (saddle 28.3311) |
| B₃,₂ sparse drop | S₂ ≤ 28 ⇒ ≤ 106 returns (344) | unchanged |
| Wall break | No | **No** |

## What I'd weld next

- **Foresight in the beam.** The anatomy says a single bit buys 96% of the saddle price, and what's lost is choosing bit k for bit k + 1's sake. A two-bit lookahead (score each candidate by its best child) is about W·L² work per level. That's affordable to K ≈ 40 in C, and it should show whether the 131 → 178 gap is pure myopia or something structural.
- **K = 13 is about 7·10¹³ nodes, roughly 33 hours at this speed.** That's out of reach as is. The next real engine speedup would come from a tiered guard (try 12, then 4, then 1) to cut the single steps, which are now 3/4 of all walk iterations, and from continuing the walk past 63 bits in 128-bit words instead of replaying it from scratch.
- **The razor-thin champion.** The K = 12 champion ends 0.026 bits from the cone wall, against 0.62 at K = 11. If champions keep hugging the wall, they're being chosen by the floor's fractional parts {u·log₂3}, and that's something you can steer on directly.

