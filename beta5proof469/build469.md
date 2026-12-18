# Build 469 — beta5proof469: the kin wall, the load-square tail test, and 15x+1's carry coins

Folder: `beta5proof469/`. Read-only deps: `beta5merge443/`, `adjmerge402/`, `fixtree434/`, `reposync411/`, `harness294/`. Nothing outside this folder was written. Python was run with `-I -B` throughout.

## The short version

1. **The leftover 13–19% merge suppression from 443 has a culprit: the kin wall.** Two residues that want to merge share an ancestor some j steps back. The merge test turns into one fixed integer D that doesn't depend on that ancestor at all, and D is too small to be a nonzero multiple of p^k when the shared ancestor is recent. Behind the wall, a merge needs an exact integer coincidence. We found zero merges behind it at depths 18 and 21 for p = 3, 5, 7, against 39–89 near-miss pairs sitting there. Just in front of the wall the merge rate is crushed to roughly a tenth. The identity is PROVED; the counts are MEASURED.
2. **Cousins and siblings are dead ends as explanations.** Siblings never compete at all. Cousins always differ by exactly −1/4 mod p^k, so they never merge (PROVED, and checked on 1.16 million cousin pairs). They're far too few to matter, though.
3. **The mod p³ lens soaks up a bit more** (p = 3: 0.90 → 0.92, p = 5: 0.88 → 0.92 over depth 22). The leftover shrinks as depth grows, which is what a kin wall predicts, since a smaller share of pairs is "recent kin" in a deeper tree (MEASURED).
4. **Load-square tail test for lim β₅ = 2.** The unconditional per-slot bound min(n_E, n_O) is hopeless: its tail sum diverges. The pair-correlation bound M_t(k) ≤ A·m_k·m_{k−1}/N_k closes the tail from t₀ = 32 for any A ≤ **A\* = 0.8465** (p = 5). For p = 7 it closes even at A = 1. The measured A sits at 0.13–0.20 and falls with t, so the margin is 4–6×. That makes **lim β₅ = 2 CONDITIONAL on one clean hypothesis**, and the hypothesis has a lot of room.
5. **15x+1 E2:**
   - The two-generation carry law is deterministic. It depends only on (Y mod 8, m^U mod 8) and is identical for m = 3, 7, 15, 31 (PROVED by finite enumeration, 0 violations on every splitter to depth 192).
   - There are no new rational lines with word length up to 32: only 0 and the two known families for each m (COMPUTER-ASSISTED).
   - The carry coins *are* loaded, with a surplus of Y ≡ 0 mod 8. But the load is the same size for 7x+1 as for 15x+1 past depth 96.
   - So neither a deeper carry bias nor a longer line explains 15's runaway survival. The question narrows and stays OPEN.

---

## E1a. Lenses: mod p, p², p³, and cousins (`scripts/e1_469.py` part A, `raw/CTRL_A20.txt`, `raw/E1_A22.txt`)

The engine is 443's slot dynamics in exact int64 numpy. At step t → t+1, slot k receives two streams:
- E = c/2 mod p^k from slot k;
- O = (p c′ + 1)/2 mod p^k from slot k − 1.

A merge is a value that shows up in both streams. Equivalently, it's a pair (c, c′) at level t with **c ≡ p c′ + 1 (mod p^k)**.

**Control.** At depth 20 we reproduce 443's numbers exactly: 29,742 and 11,829 merges, cell ratios 0.6024 and 0.3148, mod-p ratios 0.7482 and 0.6212 (verify C1). One fix was needed for the finer lenses: when a slot is too small for a lens, it falls back to the finest lens that fits rather than to the plain cell count. That's why our mod p² column is a hair higher than 443's.

Depth 22, actual ÷ predicted, all levels:

| p | cell | mod p | mod p² | mod p³ | last level, mod p³ |
|---|---|---|---|---|---|
| 3 | 0.614 | 0.766 | 0.900 | **0.922** | 0.937 |
| 5 | 0.322 | 0.640 | 0.880 | **0.922** | 0.942 |
| 7 | 0.440 | 0.631 | 0.845 | 0.802 | 0.826 |

For p = 3 and p = 5, each extra power of p claws back a bit more, and the per-level ratio climbs steadily with depth (p = 5: 0.856 at level 17 → 0.942 at level 22). p = 7 is the odd one out: its p³ lens comes out *worse* than p². The likely reason is that only 3 of every 7 residues are reachable for p = 7, so the per-class slot count at p³ is mis-normalised. I'd call the p = 7 p³ number unreliable rather than a signal (HEURISTIC).

**Cousins (PROVED).** Take a grandparent g in slot j. One grandchild goes odd-then-halve: E(O(g)) = (p g + 1)/4. The other goes halve-then-odd: O(E(g)) = (p g + 2)/4. Their difference is **−1/4 mod p^{j+1}** for every g, so the two orderings never land on the same residue. The script asserts this on every grandparent at every level (1.16 M pairs across p = 3, 5) and found 0 cousin merges.

**Siblings.** A parent's E-child and O-child live in different slots, so they never even compete. Sibling exclusion is vacuous. That kills the 443 guess "sibling correlations": they're real, but they can't move the needle. There are about n(k−1) cousin pairs against n_E·n_O candidate pairs, so excluding them shifts the prediction by roughly 1/n.

## E1b. The kin wall (`scripts/e1_469.py` part B, `raw/E1_B18.txt`, `raw/E1_B21.txt`)

Here's the mechanism, built from scratch.

Pick any common ancestor x of c and c′. Say it sits in slot i, j steps back. The road from x to c is a word s with a = k − i odd steps; the road to c′ is a word s′ with a − 1 odd steps. Every step is affine (halve, or multiply by p, add 1, halve), so

  A_s(x) = 2^{−j} (p^a x + I_s), where I_s = Σ over odd steps of p^(odd steps after it) · 2^(position).

Plug that into the merge test c − p c′ − 1 ≡ 0. **The x terms cancel**, because p^a x − p·p^{a−1} x = 0, and what's left is

  **c − p c′ − 1 ≡ 2^{−j} · D (mod p^k), with D = I_s − p I_{s′} − 2^j.**

D is an honest integer, and it's small: |D| < 2·p^{a−1}·2^j. A nonzero multiple of p^k must be at least p^k in size. So **if 2^{j+1} ≤ p^{i+1}, the pair can merge only if D = 0 exactly**, which is a true integer coincidence between the two words. That's the wall (PROVED). Verify C5 rechecks the identity and the bound on 3,000 random word pairs, and L3 shows that dropping the 2^j term breaks it 500/500 times.

Then we measured it. For every actual merge at the last step, and for a sample of near-miss pairs (same class mod p² but not merging), we walked both ancestries back to the first shared ancestor and recorded the margin (j+1) − (i+1)·log₂p.

| depth 21 | behind wall | margin 0–4 | 4–8 | > 8 |
|---|---|---|---|---|
| p = 3 merges / near-miss | **0** / 89 | 18 / 300 | 419 / 685 | 2563 / 1926 |
| p = 5 | **0** / 39 | 2 / 65 | 93 / 179 | 2905 / 2717 |
| p = 7 | **0** / 65 | 5 / 59 | 103 / 139 | 2466 / 1850 |

Depth 18 shows the same shape, with 0 merges behind the wall for every p (C6, C7). Zero exact-coincidence merges turned up anywhere.

Picture it like this. The birthday model throws every pair into the same bucket at rate 1/N. But a pair's real chance to collide depends on how much "room" its shared history leaves for wraparound:
- Recent kin with a fat-slot ancestor have no room at all.
- Just past the wall they have a little room.
- Deep kin behave like strangers.

The 13–19% shortfall is the near-miss mass sitting at margin ≤ 8, roughly 9–35% of near misses depending on p, merging at a fraction of the stranger rate. As depth grows, a smaller share of pairs is recent kin, so the shortfall should fade. That matches the climbing per-level ratios in E1a (MEASURED trend; the exact accounting is HEURISTIC because the near-miss sample isn't weighted by true pair counts).

A side note on the deepest bin: pairs whose shared ancestor is right at the root also merge a little below the stranger rate (p = 5, depth 21: 709 of 3000 merges vs 890 of 3000 near misses at j = 20). The root sits in slot 0 and everything starts from the single value 0, so those pairs are tied together too. I'd call it a second, softer wall (MEASURED, cause HEURISTIC).

## P0. Load-square bound and the tail test (`scripts/load469.py`, `raw/P0_load.txt`)

The bookkeeping is exact: U(t+1) = 2U(t) − M_t. So

  U(t)/2^t = 1 − Σ_{s<t} M_s / 2^{s+1}.

If the tail from some t₀ sums to less than U(t₀)/2^{t₀}, then U(t)/2^t has a positive floor. Since β(t) = 2 − M_t/U(t), we get β → 2 as soon as M_t/2^t → 0.

**Per-slot bounds:**
- **Trivial (PROVED):** M_t(k) ≤ min(n_E, n_O) ≤ min(m_k, m_{k−1}), with m_k = min(C(t,k), N_k) and N_k = 4·5^{k−1} admissible values. Its normalised tail is about ½ per step, so it **diverges**. On its own it proves nothing (C11 is the lethal control: this bound must fail and does).
- **Load-square (CONDITIONAL):** M_t(k) ≤ A·m_k·m_{k−1}/N_k, still capped by the trivial bound. In overloaded slots (C(t,k) ≥ N_k) this is automatically ≤ N_k. The binding slots sit at the crossing k ≈ x*·t, where C(t,k) ≈ 5^k:
  - p = 5: x* = 0.42335 and H(x*) = 0.98298, so B(t) ~ poly·2^{0.983 t} and μ₅(t) = B/2^t ~ **0.98827^t**.
  - p = 7: μ₇ ~ 0.93830^t.

The tail test from the last exact level:

| p, t₀ | U(t₀)/2^{t₀} | trivial tail | load-square tail, A = 1 | A = 0.5 | largest A that closes |
|---|---|---|---|---|---|
| 5, 32 | 0.7848 | diverges (≈ 2925 by s = 6000) | 0.927 (fails) | 0.464 (closes) | **A\* = 0.8465** |
| 7, 31 | 0.7843 | diverges | 0.0506 (closes) | 0.0253 | ≥ 1 |

The measured correlation constant, M_t over the A = 1 load-square bound, never exceeds 0.20 for t ≥ 16 and keeps falling:
- p = 5: 0.198 → 0.129 at t = 31;
- p = 7: 0.157 → 0.086.

That's 4–6× under A\*. The kin wall from E1b is exactly the kind of thing that pushes it *down*.

**What this proves and what it doesn't:**
- PROVED: the bookkeeping, the trivial bound, the B(t) computation (rechecked exactly in C9), and the tail sums.
- **lim β₅ = 2 is CONDITIONAL** on one statement: Σ_{s≥32} M_s/2^{s+1} ≤ 0.8465 · Σ B(s)/2^{s+1}. The simplest sufficient form is "the merge count in each slot never exceeds 0.85× the load-square count from t = 32 on."
- For p = 7 the same statement with A = 1 suffices.
- The missing piece to make it unconditional is a pair-correlation inequality slot by slot. The kin-wall identity is the natural tool, because it turns every merge into a word-pair coincidence D ≡ 0 mod p^k, and counting those is a lattice-point problem rather than a probability guess (OPEN).

## E2. 15x+1: one carry bit deeper (`scripts/e2_469.py`, `scripts/e2b_469.py`, `raw/E2_carry.txt`, `raw/E2_weighted.txt`)

The engine is 434's self-encoding tree in exact big ints, run to depth 192 for m = 3, 7, 15, 31.

**The two-generation law (PROVED by finite enumeration; 0 violations on every splitter).** Take a splitting node (Y even). Which of its four grandchild lifts split is fixed by **(Y mod 8, m^U mod 8)**. We checked all 16 states with 64 × 4 lifts each, and none came out non-constant. Then we checked every splitter in all four trees to depth 192 and found 0 mismatches (C12). Lethal control L2 corrupts one table entry and gets caught 1,915 times on the real tree.

The table is the same for every m ≡ 3 mod 4, since m^U mod 8 is 1 for even U and m mod 8 for odd U. Splitting grandchildren per splitter:

| Y mod 8 | 0 | 2 | 4 | 6 |
|---|---|---|---|---|
| U even | 3 | 0 | 1 | 0 |
| U odd | 1 | 2 | 1 | 0 |

With fair coins (each residue ¼), both rows average to exactly 1 per generation: critical, as 434 said. **The 15 ≡ −1 mod 16 structure does not enter at this depth.** m^U mod 8 can't tell 7 from 15 from 31.

**The coins are loaded (MEASURED).** Y ≡ 0 mod 8 is over-represented among splitters for every m. That's the state that births 3 splitting grandchildren on even U. Weighting the table by the measured shares gives the two-generation mean:

| depth 160–191 | U even | U odd |
|---|---|---|
| 3x+1 | 1.031 | 1.030 |
| 7x+1 | 1.049 | 1.002 |
| 15x+1 | 1.042 | 1.005 |
| 31x+1 | 1.051 | 1.008 |

There is a mild, slowly fading supercritical push of 3–5% per two generations, and it's the *same size* for 7 and 15. Early on, 15 and 31 are more loaded: their depth 0–31 even-U share of Y ≡ 0 is 0.45 vs 0.35 for 3. That gives them a head start, and per-level splitter growth over depths 16–48 is 1.098 for 15 vs 1.083 for 7. By depths 96–192 the per-level growth is 1.0178 vs 1.0174, nearly identical.

**No longer lines (COMPUTER-ASSISTED).** Every alive node at depth 96 was tested for an eventually periodic expansion with |v| + |w| ≤ 32, and each candidate was checked exactly as a rational point over 384 parities. Every m returns exactly {0, −1/(2^{j−1}−1), (2^{j−1}−1)/(2^j−1)} times powers of 2 (C13). That covers word lengths 25–32 completely, and nothing new shows up. Lethal control L1: the fake lines 1/5 for m = 3 and 1/7 for m = 15 are rejected, and the true 7/15 is accepted.

**Verdict for 15x+1.** The extra survival that 434 saw (a·share 6.8 at age 128) is not a two-generation carry rule, and not a hidden line of period ≤ 32. Two things are left:
- a longer-memory bias, at three or more generations, where m^U mod 16 finally separates 7 (period 2) from 15 (±1);
- the head-start effect: 15's early overshoot plants more fresh subtrees near its lines, and a critical tree keeps the memory of a bigger seed for a long time.

The second is cheaper to test: rerun 434's age-survival table with subtrees seeded at matched depth. Both stay OPEN.

---

## Claims

| Claim | Tag |
|---|---|
| Cousins differ by −1/4 mod p^k, never merge; siblings never compete | PROVED |
| Kin-wall identity c − pc′ − 1 ≡ 2^{−j}D, \|D\| < 2p^{a−1}2^j; behind the wall only D = 0 merges | PROVED |
| 0 merges behind the wall (depths 18, 21; p = 3, 5, 7); merges depleted near the wall | MEASURED |
| Kin wall is the source of the 13–19% shortfall | MEASURED mechanism, HEURISTIC accounting |
| mod p³ lens: 0.92 (p = 3, 5) at depth 22, rising with depth | MEASURED |
| Trivial per-slot bound diverges | PROVED |
| Load-square tail closes from t₀ = 32 for A ≤ 0.8465 (p = 5), A ≤ 1 (p = 7) | COMPUTER-ASSISTED |
| lim β₅ = 2 | CONDITIONAL on the slot correlation bound A ≤ 0.85 |
| Measured A ≤ 0.20 and falling (t ≥ 16) | MEASURED |
| Two-generation law depends only on (Y mod 8, m^U mod 8), same for all m ≡ 3 mod 4 | PROVED |
| No rational self-encoding line beyond the two families, \|v\|+\|w\| ≤ 32, m = 3, 7, 15, 31 | COMPUTER-ASSISTED |
| Carry coins loaded toward Y ≡ 0 mod 8, same size for 7 and 15 at depth ≥ 96 | MEASURED |
| Source of 15x+1's survival excess | OPEN (narrowed) |
| Unconditional slot correlation bound | OPEN |

## Files

| File | What |
|---|---|
| `scripts/e1_469.py` | A: lenses to mod p³, cousin algebra; B: kin depth and wall margin |
| `scripts/load469.py` | load-square bound, μ exponent, tail tests, A\* |
| `scripts/e2_469.py` | two-generation law, carry shares, line hunt to \|v\|+\|w\| ≤ 32 |
| `scripts/e2b_469.py` | law weighted by measured shares |
| `scripts/verify469.py` | 13 checks + 3 lethal controls → `raw/verify.txt` (16/16 PASS) |
| `raw/harness.txt` | harness selftest, PASSED |
