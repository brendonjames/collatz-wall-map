# Build 480: The pre-500 seam checkpoint. Five builds of new parts, one referee, 48/48 green in about a second and a half

Folder: `seamcheck480/` (`scripts/`, `raw/`, this file). This is a consolidation build, not a discovery build. Builds 475–479 each left behind a pile of identities, tables and certificates. Before Key 6.0 gets assembled in Build 500, all of that needs to sit in one place that can be re-run in a second and that *fails loudly* if anything upstream rots. That's what `seam55_check.py` is.

**Read-only deps used:** `cofactor475/`, `horizonfree476/`, `rho4shot477/`, `freecap8_478/`, `aperiodic479/`, `key5arena450/` (re-run under `--full`), `freecarry447/` (the free-run ladder for the size cap), `reposync411/` (namescan), `harness294/` (selftest). Nothing outside `seamcheck480/` was written.

| file | what it does |
|---|---|
| `scripts/seam55_check.py` | The referee. `--verify` runs 37 checks (live + stored). `--full` adds the Key 5.0 arena re-run and namescans on the five reports, for 48. Writes only to stdout. |
| `scripts/verify480.py` | Runs the referee in both modes and scores it per lock. Writes `raw/verify.txt` and `raw/seam55_full.txt`. |

---

## How the referee is built

It has three kinds of check, and I kept them separate on purpose:

- **Live** checks rebuild something from scratch in exact integer arithmetic. They don't trust any file.
- **Stored** checks read a raw file from an earlier build and test a property of it, such as an inequality that has to hold on every row.
- **Lethal** checks feed in a deliberately broken input and require the test to *reject* it. A check that can't fail is decoration, so these make sure the live tests have teeth.

Fast mode takes about 0.1 s of CPU and 1.5 s of wall time. Almost all of the wall time is reads off the network mount.

### Lock S475: word cost, cofactor law, gap-12 ladder (6 checks)

- **Live.** By brute force over every residue, K = 2..6 on all four relays:
  - each K-letter word costs exactly 3K − 1 bits;
  - there are 2^(K−1) classes mod 2^(3K−1);
  - shifting by the modulus keeps them alive;
  - no class is already decided at 3K − 2 bits.
- **Live.** Every one of the 46 gap-12 ladder entries really does free-run ≥ K steps under (+5, +17), and the ladder is monotone. For K ≤ 5 the entries match a brute-force minimum. The top rung, m₄₆ = 7,439,548,849,147,363,896,397,768,091, is replayed step by step. The slope over K ≥ 8, recomputed live, is **2.056**, so the old "1.66" stays dead.
- **Stored.** These hold on every word of 475's tables:
  - the closed form, the sibling-digit law and the branch law;
  - the switch cofactor law on 498 + 556 record switches;
  - the fair zero coin (0.24983, 0.24988).

### Lock S476: sliding-height Q_k (4 checks)

- On all 30 (relay, ρ, k, H) rows, the order **exact max ≤ run-conditioned transfer bound ≤ memoryless product** holds. That's the chain that makes the transfer bound a real bound.
- The B32 horizon numbers are pinned: H = 18, k = 8 gives 0.502 (ρ = ½) and 0.223 (ρ = 4/7).
- **Ghost control:** B32P at k = 8 *rises* from 0.575 to 0.858 as H goes 12 → 18. Q drops on B32 but stays above 0.8 on B32P, and the referee requires exactly that.

### Lock S477: ρ⁴ shot bound, trunk split, calendar (5 checks)

- **Live.** Z_d(ρ²) and Z_d(ρ⁴) on the B32 digit tree are rebuilt for d = 0..9 with exact fractions. They match the C run to 1e−12 relative (Z₁ = 5/64 and 17/4096).
- **Stored.** shot ≤ 2(maxdev/g_j)/√N_d at 774/774 points. The ball count grows ×1.301 per level, so the bound shrinks ×0.877 per level. Ghost B32P stays flat at ×1.001.
- **Stored.** A trunk cut at r₀ = 4 leaves pooled deep Σ|cross| = 1.001 shot units, with the worst point at 3.405.
- **Stored.** The age-j resonance calendar has period 8^j (32768 at age 5), and its phases sum to zero on all three relays.

### Lock S478: pre-seam zero runs and τ_m\* (8 checks)

- **Live.** The proved size cap k_size(d) is recomputed from the exact free-run ladder: 1, 3, 5, 5, 8, 9, 10, 15 at d = 1..8. It agrees with the stored values through d = 30.
- **Live.** The exhaustive budget-tree walk is re-run in pure Python for W = 8..18. It reproduces 478's node counts exactly (38, 108, 314, 876, 2593, 7611) and its caps (2, 2, 3, 4, 6, 6).
- **Stored.** The exhaustive cap is monotone in W. It's ≤ 8 through W = 28 and reaches 16 at W = 46. No by-depth cap ever exceeds the proved size cap.
- **Stored.** Over *all* optimal inputs, m = 35..78, the longest pre-seam zero run is 10 (m = 58, 59).
- **Live.** The SAT witnesses for m = 81 (weight 50) and m = 82 (weight 51) are replayed bit by bit.
- **Stored.** τ₇₉..₈₂ = 50, 50, 50, 51, with every UNSAT leg OK, and it matches the archive incumbents.
- **Honesty check.** The queue asked for an "m = 86 independent τ_m\*". 478 didn't get there: its certifier hit the start deadline before m = 83, and it logged that as a CAP line. The referee asserts **horizon = 82** and asserts that the CAP line is present. So if someone later edits a file to claim 86 without new certificates, this check goes red. m = 83..86 stay OPEN.

### Lock S479: the switch cube and the ghost lattice (7 checks)

- **Live.** F_K equals the projected cube r₀ + Σ ε_j·D_j, K = 2..10, on all four relays, and the generators sum to −(e7 − e3) mod 8^(K−1).
- **Live.** The ghost lattice identity 9^K·u + C_w = 8^K·u_K holds, with u ≡ y\*_w mod 8^K and u_K = (9/8)^K·(u − y\*) + y\*. All 2040 words, K ≤ 8, on four relays; every y\* lies in the hull.
- **Live.** The overall min gap is exactly |e7 − e3|, and it's achieved *only* by the two ghost shadows −e3, −e7 mod 2^(3K−1), K = 3..12.
- **Live.** The initial-run law: r + e ≡ 0 mod 8^a and r + e ≥ 4·8^a.
- **Live.** Letter-swap conjugacy: F_K(+5, +1) = F_K(+5, +9) + 4.
- **Lethal.** On B32P, min F_K = 7 at every K, and its gap multiset is *not* gap12's. Even though the generators match, the ghost moves r₀, and that reshuffles where the cube lands.

  Small correction to 479's write-up, item 9: there I said the B32P *bulk* gaps equal gap12's. They do, in the sense the 479 verifier tested (the smallest bulk gap below the top shadow pair). But the full multisets of gaps differ, because r₀ is different and the cube gets reflected/shifted mod 2^(3K−1). I've worded this check to make the distinction explicit.
- **Stored.** The bulk min-gap slopes 1.457 / 1.457 / 1.438 / 1.438 sit on the cube count log₂(8/3) = 1.415.

### Lock L: lethal mutations (6 checks)

- A cube shifted by 8^(K−1) is rejected as F_K.
- Generators with the wrong 9-power fail the sum identity.
- m₄₆ − 8 and m₄₆ + 2 don't survive 46 gap-12 steps.
- Flipping one bit of the m = 81 witness kills it before step 81.
- The budget walk gives different answers at W = 12 and W = 14.
- A ghost-lattice u off by one breaks the identity.

### Lock A: archive integrity (5 + 6 checks)

- The five per-build verifiers read 16, 17, 28, 14 and 24 PASS, with 0 FAIL.
- Under `--full`:
  - the **Key 5.0 arena re-runs at 55/55**;
  - all five reports namescan clean.

---

## Score

| mode | checks | result |
|---|---|---|
| `seam55_check.py --verify` | 37 | 37/37 |
| `seam55_check.py --verify --full` | 48 | **48/48** |
| `verify480.py` | 12 | 12 PASS / 0 FAIL |

## Status ledger

| item | tag |
|---|---|
| Referee passes 48/48, including live replays of the cube law, the ghost identity, the budget walk, the size cap, Z_d, the ladder and the witnesses | COMPUTER-ASSISTED |
| Lethal mutations are all caught | COMPUTER-ASSISTED |
| Independent τ_m\* horizon is m = 82 (not 86) | COMPUTER-ASSISTED; 83..86 OPEN |
| Everything else inherits its tag from the build it came from (475–479 ledgers) | — |

## What Build 500 gets

`seam55_check.py` is shaped like `key5_arena.py`: same `check()` signature, stdout only, an `R` result list. So Key 6.0's arena can import it read-only and fold the S475–S479 locks in as "Lock 5a/5b upgrades" without re-running anything heavy. Here are the three items I'd flag for the Key 6.0 spec:

1. The τ horizon is **82**, and the spec should say so.
2. The "≤ 8 pre-seam run" from 449 is replaced by **≤ 10 over all optima to m = 78** and **≤ 16 for every input of weight ≤ 46**.
3. 479's cube law is the new lens on F_K. The missing piece, a proved floor on the bottom of the projected cube, is the open lock to name.
