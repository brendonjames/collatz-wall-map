# Build 509: Lock 5b. The k-step N_eff identity is exact, and it holds as a polynomial identity on every node of the depth-30 tree. The fiber is exactly 2^(3k−1) wide. Lock 5b's heavy cells really are Lock 5a's free-run shells, and the bad set of residues piles into F_r up to 75× above its share. But the honest separator is the shell occupancy, not the multiplier. Residue by residue, M_k on B₃,₂ and on the ghost are nearly the same function. What differs is how much squared-tilt mass the tree parks on deep F_r: ~0 for B₃,₂, and a near-flat 0.69–0.73 for B32P at every r ≤ 20

Folder: `multistepneff509/` (`scripts/`, `raw/`, this file). The machines, coin rule and tilt are exactly 445/476's:

- B₃,₂ = `B32`, B₅,₂ = `B52`, and the positive-ghost control `B32P`;
- node image z, coin c = (3 − z) mod 4;
- children t = c and c + 4, child image step(z + t·P^d);
- tilt w^popcount(t).

Z_d(w) is the tilted mass at depth d, N_eff(d) = Z_d(ρ)²/Z_d(ρ²), and π_d^(w) is the w-tilted law on the depth-d nodes. M_k(v; w) is the k-level subtree mass below v, measured relative to v.

**Read-only deps used:** `horizonfree476/` (Q₈(v; 12) to reproduce, the argmax question), `masssplit445/` and `key3golden415/` (definitions; the k = 1 certificate counts 4/27 and 14/27 to compare against), `key3wave413/` and `freecarry447/` (context only), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `multistepneff509/` was written.

| file | what it does |
|---|---|
| `scripts/common509.h` | Machine code shared by the C programs. Includes the residue-level k-step subtree polynomial. |
| `scripts/ident509.c` | Depth-30 tree (2³¹ nodes, about 5 s per machine). Builds the depth count polynomials C_d(x) and, for d ≤ 24 and k ≤ 6, the sum Σ_v x^(S_v)·M_k(z_v mod 2^(3k−1), P^d mod 2^(3k−1))(x), with M_k read from a table indexed **only** by the residue and the phase. |
| `scripts/tree509.c` | Depth-28 tree. (Its 15 MB per machine landing-weight dumps, `raw/tree_*.txt.W.bin`, aren't kept in the folder. `/tmp/tree509 B32 raw/tree_B32.txt` rebuilds them in about 4 s. The TV numbers they fed are stored in `raw/ana.json`.) Exact shell counts (depth, free-run length of z_v, popcount sum), landing weights mod 2^14 for TV, and 476's Q₈(v; 12) with the argmax node's free run and the best free run among its children and grandchildren. |
| `scripts/shells509.c` | M_k(u; w) for every residue u mod 2^(3k−1), split by free-run shell, k = 1..8. All 2^(3k−4) phases for k ≤ 5, and the 28 tree phases P^d for k = 6, 7. Also the E2 bad sets. |
| `scripts/fiber509.py` | The fiber law on true big-integer images (no masking), the minimality of the period, and the exact uniform mean. |
| `scripts/ana509.py` | Exact rational analysis: identity, occupancies, certificates, E2 tables, argmax anatomy (`raw/P0.txt`, `raw/E1.txt`, `raw/E2.txt`, `raw/ana.json`). |
| `scripts/verify509.py` | `raw/verify.txt`. |

---

## The short version

### 1. The identity is exact, and it's stronger than a ratio identity (PROVED; checked as polynomials)

Every depth-(d + k) node sits below exactly one depth-d node, so

> Z_(d+k)(w) = Σ_(v at depth d) w^(S_v)·M_k(v; w) = Z_d(w)·E_(π_d^(w))[M_k(·; w)].

Put w = ρ and w = ρ², divide, and you get your formula on the nose:

> N_eff(d + k)/N_eff(d) = (E_(π_d^(ρ))[M_k(ρ)])² / E_(π_d^(ρ²))[M_k(ρ²)].

It's one line of bookkeeping, and it doesn't care about horizons. You're right about that.

What I actually checked is stronger. I took M_k from a table indexed **only** by (z_v mod 2^(3k−1), phase P^d mod 2^(3k−1)) and summed it over the real depth-d nodes. Then I compared that with the real depth-(d + k) count polynomial, **coefficient by coefficient as integer polynomials in x**. It matches on **150/150 (d, k) pairs per machine** (d ≤ 24, k ≤ 6, so the tree runs to depth 30). That proves the fiber law on every node of the tree at once. The exact-rational N_eff ratio identity then holds on **300/300 checks per machine, with 0 violations**, at ρ = ½ and ρ = 4/7, on B₃,₂, B₅,₂ and B32P.

### 2. The fiber is exactly 2^(3k−1), and that's minimal (PROVED + checked)

Here's why M_k only sees z mod 2^(3k−1). One level reads the coin, which is z mod 4. It then needs the child image mod 2^(3(k−1)−1), and that takes z mod 2^(3k−1), because step divides by 8. The phase enters the same way. So the recursion carries the residue and the phase mod 2^(3k−1), and nothing else. That's your "save 3 bits, 8×" exactly: the queue's u mod 2^(2+3k) has 3 spare bits.

- **Checked on true integers:** 2,400/2,400 random (z, z + j·2^(3k−1)) pairs per machine, k = 1..6, depths 0..39, with no masking anywhere.
- **And it's minimal:** 2^(3k−2) is **not** a period. There's an explicit counterexample for every k = 1..6 on every machine.
- **The uniform mean is exact:** averaged over u mod 2^(3k−1), M_k(u; w) = ((1 + w)³/4)^k at every phase. Checked as exact fractions, k ≤ 4, 4 tilts, 6 phases.

### 3. Shells: where M_k(ρ²) is big (COMPUTER-ASSISTED, exact residue tables)

Split Z/2^(3k−1) into free-run shells S_r = F_r \ F_(r+1), where r is the free-run length of the residue u (capped at k). Here are max and mean of M_k(u; ¼) on each shell, taken over **every phase** (k = 5, B₃,₂; `raw/ana.json` has k = 1..7, both tilts, all machines):

| shell r | 0 | 1 | 2 | 3 | 4 | 5 = F₅ |
|---|---|---|---|---|---|---|
| residues | 25.2M | 6.3M | 1.6M | 393k | 98k | 33k |
| mean M₅(¼) | 0.013 | 0.040 | 0.101 | 0.226 | 0.482 | **1.556** |
| max M₅(¼) | 0.646 | 1.062 | 1.087 | 1.275 | 1.813 | **2.585** |

The mean climbs about ×2.2–3.2 per shell. **Your hunch is right on the mean.** A cheap streak from u *is* u's own free run (digit 0 at every level just runs the relay on z), so deep F_r cells are where M_k(ρ²) lives. The **max**, though, is not shell-tidy. Even shell 0 has residues with M₅(¼) = 0.65, from cheap streaks that start one level down. That's what kills a pure shell certificate at k ≥ 2 (point 5).

**The ghost has the same residue tables.** B32P's shell means agree with B₃,₂'s to within 10% at every k (k = 7: 0.0032 / 0.0095 / 0.024 / 0.054 / … on both). Its shell maxima are actually *lower*: 1.51 on F₇, against B₃,₂'s 2.20. **M_k doesn't know which machine it's on. The separator has to be in the occupancy.**

### 4. Occupancy is the separator (COMPUTER-ASSISTED, exact rationals on the depth-28 tree)

Here's the squared-tilt shell occupancy π_d^(ρ²)(F_r), the ρ²-mass on depth-d nodes whose image has free run ≥ r:

| d = 28 | r = 1 | 2 | 3 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|
| B₃,₂, ρ = ½ | 0.242 | 0.074 | 0.014 | 0.0034 | 0.0004 | 2·10⁻⁶ | ~0 |
| B₅,₂, ρ = ½ | 0.266 | 0.084 | 0.017 | 0.0053 | 0.0003 | ~0 | ~0 |
| **B32P, ρ = ½** | **0.778** | **0.731** | **0.731** | **0.731** | **0.731** | **0.731** | **0.731** |
| B32P, ρ = 4/7 | 0.702 | 0.627 | 0.627 | 0.627 | 0.627 | 0.627 | 0.627 |
| node fraction (unweighted) | 0.25 | 0.0625 | 0.016 | 0.0039 | 2.4·10⁻⁴ | 1.6·10⁻⁵ | 9·10⁻⁷ |

- **B₃,₂ tracks the plain node fraction (4^(−r)), with a small premium at r = 2–3.** The squared tilt does tilt towards cheap streaks, but the machine pays it back (445's "bill").
- **B32P parks a near-flat 0.69–0.73 (ρ = ½) or 0.57–0.63 (ρ = 4/7) on F_r, for every r up to the cap of 20 and every d from 10 to 28.** That's the y = 7 chain carrying most of the squared-tilt mass. Your number was 0.84. The measured plateau is 0.73 at ρ = ½ by d = 28. Same mechanism, slightly lower level.

### 5. Certificates for N_eff(d + k)/N_eff(d) > 1 (COMPUTER-ASSISTED)

The identity turns any upper bound on the denominator and lower bound on the numerator into a certificate. Using only the shell data:

> **Shell/shell:** num ≥ Σ_r π_d^(ρ)(S_r)·min_(S_r) M_k(ρ),  den ≤ Σ_r π_d^(ρ²)(S_r)·max_(S_r) M_k(ρ²).

Adding the landing-law TV on the numerator:

> **(TV, shell)/shell:** num ≥ ((1+ρ)³/4)^k − TV(ν_d^(ρ) mod 2^(3k−1), uniform)·(max M_k(ρ) − min M_k(ρ)).

Both use the exact phase P^d of the depth, and both are rigorous given the occupancies. The shell occupancies are exact rationals. The M_k extremes are exact polynomial values, carried in doubles with a 10⁻⁹ safety margin. Certificate: num²/den > 1 + 10⁻⁹. Here's what it buys on the depth-28 tree (d + k ≤ 28):

| B₃,₂ | k = 1 | k = 2 | k = 3 | k = 4..7 |
|---|---|---|---|---|
| ρ = ½, actual growth | 27/27 | 26/26 | 25/25 | all |
| ρ = ½, certified | **21/27** | 1/26 | 0/25 | 0 |
| ρ = 4/7, certified | **25/27** | **13/26** | 2/25 | 0 |
| 415's k = 1 count (TV₃ route) | 4/27 (½), 14/27 (4/7) | | | |

B₅,₂: 20/27 and 23/27 at k = 1, 12/26 at k = 2 (ρ = 4/7).

- **k = 1 jumps from 4/27 → 21/27 at ρ = ½, and from 14/27 → 25/27 at ρ = 4/7.** The reason is that the denominator stops being estimated. At k = 1, S₀ = {0, 1, 2} and S₁ = {3} mod 4, and the shell max is essentially exact, so the only rough input left is the TV on the numerator. Put plainly: **if you know π_d^(ρ²)(F₁) and the ρ-landing TV, you know N_eff grows.**
- **Multi-step certificates die fast.** At k ≥ 2 the shell max is far above the shell mean (0.65 vs 0.013 on S₀ at k = 5), so the denominator bound is 10–50× too big. The truth keeps growing ×1.36–1.65 per level at every k. The certificate just can't see it with shell-level data.
- **Lethal control (B32P): 0 false certifications.** The certificate fires on B32P only at shallow depth (2–5 transitions per (ρ, k)), and only where B32P's N_eff really is growing. Every certified transition there has a true ratio of at least ×1.33, before the ghost chain takes over. There's one d = 5 case, a 7-level jump of ×2.77 at ρ = 4/7. From d ≥ 6 on, where B32P's N_eff is flat (×0.94–1.04 per level), it certifies nothing. Note that B32P's N_eff at ρ = 4/7 does creep up ×1.02–1.04 per level, so "N_eff > 1" isn't a lethal-control test by itself at that tilt. The growth *rate* is: B₃,₂'s worst level is ×1.23 at 4/7, and the ghost's best deep level is ×1.04.

### 6. E2: the pointwise bad set (COMPUTER-ASSISTED, exact residue counts)

B_k = {u : M_k(u; ρ²) ≥ μ(ρ)²}, with μ(ρ) = ((1+ρ)³/4)^k the exact uniform mean:

| B₃,₂, ρ = ½ | k = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| \|B_k\| / 2^(3k−1) | 0.250 | 0.094 | 0.086–0.102 | 0.042–0.049 | 0.020–0.026 | 0.012–0.016 | 0.009–0.010 | **0.0044–0.0047** |

(ranges over the tree phases)

At ρ = 4/7 it shrinks much faster: |B₈|/2^23 = 0.00025–0.00028.

**And it sits on top of F_r.** Here's the share of B₈ that lies inside F_r, against F_r's own density 4^(−r):

| r | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| share of B₈ (ρ = ½) | 0.85 | 0.67 | 0.48 | 0.29 | 0.14 | 0.051 | 0.014 | 0.003 |
| density of F_r | 0.25 | 0.063 | 0.016 | 0.0039 | 0.00098 | 0.00024 | 6·10⁻⁵ | 1.5·10⁻⁵ |
| enrichment | 3.4× | 11× | 31× | **75×** | 147× | 210× | 230× | 200× |

At ρ = 4/7, 64% of B₈ sits inside F₄ (160×). **So the pointwise inequality M_k(u; ρ²) < μ(ρ)² holds for 99.5% of residues at k = 8 (99.97% at 4/7), and the exceptions are, overwhelmingly, the deep free-run cells.** That's Lock 5b's heavy set and Lock 5a's hypercube in one picture, as you guessed. The bad set looks the same on B32P (0.0043 at k = 8), which is point 3 again: residues don't know the machine, and the tree measure does.

### 7. The argmax nodes of 476's Q₈(v; 12) (COMPUTER-ASSISTED)

476's drift reproduces: max Q₈(v; 12) = 0.445 at d = 16, ρ = ½. Here's the free run of the argmax node, its best child and its best grandchild (B₃,₂, ρ = ½, d = 4..16):

| d | 7 | 9 | 10 | 11 | 14 | 16 | others |
|---|---|---|---|---|---|---|---|
| (node, best child, best grandchild) | (0, 0, 3) | (0, 0, **8**) | (0, **8**, 7) | (**8**, 7, 6) | (0, 3, 2) | (0, **4**, 3) | all ≤ 2 |

At depths 9, 10 and 11 the worst node is **the same lineage**, sitting two steps, one step and zero steps above a free-run-8 cell. Only 2.4·10⁻⁴ of depth-11 nodes have that. At d = 16 the worst node is one step above an F₄ cell. So in 6 of 13 depths the argmax is within two steps of an F₃-or-deeper cell. By chance, with 7 relatives each at density 4^(−3), you'd expect about 1 in 9. **Your hunch is right: the drift is needle-hunting, and the needles are free-run cells.** The identity in point 1 weights those needles by π_d^(ρ²)(F_r), which on B₃,₂ is about 4^(−r), instead of the weight 1 that a max over nodes gives them. On B32P the argmax is the eternal chain itself (free run ≥ 20) at every depth ≥ 3.

---

## Status ledger

| claim | tag |
|---|---|
| N_eff(d+k)/N_eff(d) = (E_ρ[M_k(ρ)])²/E_(ρ²)[M_k(ρ²)] | PROVED (one line) |
| Z_(d+k) = Σ_v x^(S_v)·M_k(z_v mod 2^(3k−1), phase) as integer polynomials, d ≤ 24, k ≤ 6 | COMPUTER-ASSISTED, exact (150/150 × 3 machines) |
| M_k depends only on (z mod 2^(3k−1), phase mod 2^(3k−1)); 2^(3k−2) is not a period | PROVED (recursion) + checked |
| Uniform mean of M_k(u; w) is ((1+w)³/4)^k | PROVED for k ≤ 4 exactly (exact fractions); the recursion gives it for every k |
| Shell means of M_k(ρ²) climb ×2–3 per shell; shell maxima are not shell-tidy | COMPUTER-ASSISTED |
| Residue-level M_k tables nearly identical on B₃,₂ and B32P | MEASURED |
| π_d^(ρ²)(F_r) ≈ 4^(−r) on B₃,₂; 0.69–0.73 (½), 0.57–0.63 (4/7) on B32P for all r ≤ 20, d = 10..28 | COMPUTER-ASSISTED (exact rationals) |
| (TV, shell)/shell certificate: k = 1 certifies 21/27 (½), 25/27 (4/7) on B₃,₂; k = 2: 13/26 (4/7) | COMPUTER-ASSISTED (doubles with 10⁻⁹ margin) |
| No false certifications; B32P certified only at d ≤ 5, where it really grows | COMPUTER-ASSISTED |
| \|B_k\| shrinks 0.25 → 0.0045 (k = 1 → 8, ρ = ½); B_k concentrates on F_r (75× at r = 4) | COMPUTER-ASSISTED |
| Argmax of Q₈(v; 12) within two steps of an F₃₊ cell at 6/13 depths | MEASURED |
| π_d^(ρ²)(F₁) and the ρ-landing TV stay in the certifying range for every d | OPEN |

---

## Where it breaks, and the next welds

- **The certificate wants occupancy, not shells.** On B₃,₂, π_d^(ρ²)(F_r) ≈ 4^(−r) is the whole story, and B32P breaks it with a flat plateau. A proof of "the squared-tilt mass on F_r decays like c·4^(−r), uniformly in d" would feed straight into the k = 1 certificate, which is already exact on the denominator side. The natural route is 447's own ladder. π_d^(ρ²)(F_r) only gets weight from depth-d integers whose image free-runs r steps. If cheap streaks are rare among integers (m_K ≈ 4^K), they're rare under the tilt unless the tilt finds a ghost. **That's the Lock 5a → Lock 5b handoff written as one inequality.**
- **For multi-step k, the shell max needs a better replacement.** The right replacement is the max of M_k(ρ²) over residues **weighted by their own squared-tilt mass**, not by their shell. That's just the next level of the identity. The honest cut is a two-level table: shell of u at depth d, and shell of its children.
- **Key 6 input:** the identity, the fiber law and the occupancy table are each a few lines to re-check. Wire π_d^(ρ²)(F₄) < 0.01 vs ≥ 0.57 in as the Lock 5b light. It separates B₃,₂/B₅,₂ from B32P by a factor of 100+ at every depth from 10 to 28.
