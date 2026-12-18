# KEY 7.0: spec sheet (Build 521)

Key 7.0 doesn't add a lock either. It takes Key 6.1 and bolts on everything that came off the bench in Builds 514–520. The referee is `scripts/key7_arena.py --verify`. It imports Key 6.1's arena read-only as layers 1–4 (148 checks: Key 6.1's 150 minus its own score line and time bar, since this file re-scores and re-times the whole run), adds 45 of its own, and runs **193 checks in about 0.7 s of CPU time**. `--full` adds the harness selftest, two name scans and a bytecode scan, for 197.

**The score doesn't move: strict 5/7, workshop 6/7, the same as Key 5.0, 6.0 and 6.1.** This round proved real sentences:
- the period theorem and the halving lemma for every calendar level j;
- the slack-factor drain theorem;
- the over-delivery bound r₍₂₎ ≤ step(m_K);
- the general carry identity and the letter-swap conjugacy for every relay;
- the v₂(e₇ − e₃) = 2 law.

It also pushed two certificates a long way. τ_m* is now independently certified for every m ≤ 86, and the exact ladder reaches K = 64 (every y < m₆₅ ≈ 5.9·10³⁸ coasts ≤ 64 free steps). None of it closes an all-K or all-d sentence, and the two open sentences are the same ones Key 6.1 named, just sharper.

## The machines (unchanged)

- **Relays:**
  - y ≡ 3 mod 8 ↦ (9y + e₃)/8 is letter L.
  - y ≡ 7 mod 8 ↦ (9y + e₇)/8 is letter L′.
  - B₃,₂ = (+5, +9) is the main relay. B32P = (+5, −7) is the ghost, with its free fixed point 7.
- **Free steps:** a step from y ≡ 3 mod 4 is free. F_K is the projected cube of 2^(K−1) corners mod 2^(3K−1), and m_K is its bottom.
- **The digit tree:** node image z, coin c = (3 − z) mod 4, digits t ∈ {c, c + 4}, child image step(z + t·9^d), weight x^(popcount t). τ_m* is the cheapest depth-m path.

## Lock 5a, Key 7.0 edition

| part | statement | tag | arena |
|---|---|---|---|
| Key 6.1 parts | ladder to 62, forward certifier, mirror cube, carry identity, hull census, all-s floor, anti-shadow | as in Key 6.1 | K61:K61-5a-* |
| **Exact ladder to K = 64** (520) | m₆₃ ≈ 2^124.94 and m₆₄ = 587,507,621,545,368,527,364,556,461,891,517,415,415 ≈ 2^128.79. A packed 8-byte bucket join is 5.9× faster than 511's: K = 62 now takes 2.6 min instead of 15.3. Fit slope 1.994 over K = 20..64. | COMPUTER-ASSISTED | K7-5a-11, -12, -13, L6 |
| **Over-delivery bound** (520) | One free step lowers the free-run length by exactly 1. So when m_K over-delivers, step(m_K) ∈ F_K, which gives r₍₂₎(K) ≤ step(m_K) < (9/8)(m_K + 1). Equality holds on 15 of the 17 over-delivering rungs K ≤ 64; at K = 12 and 36 step(m_K) = r₍₃₎. | **PROVED** + COMPUTER-ASSISTED table | K7-5a-14, -15, L3 |
| Three-place product and compression wall (515) | 9(8/9)^M · 8^(−M) · 9^(M−1) = 1. A start whose least denominator compresses by δ > δ* = 1 − log 8/log 9 ≈ 0.0536 can't run forever. The records sit at δ ≈ 0.5, paid for by N ≈ 4^K. | PROVED | K7-5a-1, L7 |
| Pinning count (515) | Exactly 2^m starts below 8^m free-run m steps (two per corner class). | PROVED + live m ≤ 5 | K7-5a-2 |
| Gate rate and structured words (515) | Each extra free step passes 1/4 of pinned starts. Balanced, substitution, folding and pair-parity words reach the same least corners as coin flips, within 0.12 bits/step. | MEASURED | K7-5a-3, -4 |
| **v₂(e₇ − e₃) = 2** (519) | Integer preservation forces e₃ ≡ 5 and e₇ ≡ 1 mod 8, so e₇ − e₃ ≡ 4 mod 8. Also D_t/8^t ≡ 4 mod 8 on every relay. | **PROVED** + live (36 relays; t < 13 on 6) | K7-5a-5, -6, L4 |
| **General carry identity** (519) | y_t + e₃ = 9^t(r − S_t)/8^t on every relay. | **PROVED** + live on 3 relays | K7-5a-7 |
| **Letter-swap conjugacy** (519) | y ↦ y + 4 carries (e₃, e₇) onto (e₇ − 4, e₃ − 4). So (5, 1) = (5, 9) + 4 and (13, 1) = (5, 17) + 4, rung for rung through K = 54. | **PROVED** + COMPUTER-ASSISTED | K7-5a-8, -9 |
| Five-relay ladders (519) | Three genuine (+,+) classes to K = 54, with slopes 1.965 / 2.051 / 2.016. | COMPUTER-ASSISTED | K7-5a-10 |
| The open sentence | **Slope 2 for every K**, now relay-independent. Equivalently (Key 6.1's form), the hull lemma: a rational 2-adic value of Φ forces an eventually periodic switch word. | OPEN | — |

**Where 5a is stuck, in one line:** every new theorem charges for structure (runs, periods, compressed denominators, over-delivery), and the records keep refusing to have any. Their least corners sit exactly where fair coins would put them.

## Lock 5b, Key 7.0 edition

| part | statement | tag | arena |
|---|---|---|---|
| Key 6.1 parts | horizon-free identity, occupancy separator, step certificates, bridge, drain recursion, injection constant | as in Key 6.1 | K61:K61-5b-* |
| **Slack-factor drain theorem** (514) | If c_r ≤ Cθ^r and the per-step ratio is ≥ γ, then π_d(F_r) ≤ Cx/(γ − θ/4)·(θ/4)^r for every d, whenever θ < θ* = 4γ. The unconditional γ is (1 + x)x² (coin 3, at the root). The real tail γ (d ≥ 10) is 0.395 / 0.527, which gives θ* = 1.58 / 2.11. | **PROVED** theorem + COMPUTER-ASSISTED tail | K7-5b-1, -2 |
| Ghost injection (514) | B32P's c_max grows exactly ×4 per shell, so θ = 4 > θ*. | COMPUTER-ASSISTED | K7-5b-4 |
| Profile radius (514) | Cell imbalance TV ≤ δ* = 0.0754 certifies growth. B₃,₂ is inside for d = 16..26. B32P stays ≥ 0.5 at every depth. | PROVED implication + COMPUTER-ASSISTED | K7-5b-3 |
| **τ_m* certified for every m ≤ 86** (516) | UNSAT(83, 51), SAT(85, 52), UNSAT(86, 52) and SAT(86, 53), plus "a prefix of a survivor is a survivor", give τ_83..86 = 52, 52, 52, 53. Together with 478 (m ≤ 82), **every m = 1..86 is independently certified.** Key 6.1's last caveat is gone. | COMPUTER-ASSISTED | K7-5b-5, -6, -7, L1, L2 |
| Survival-conditioned run cap (516) | Over all survivors of weight ≤ τ_m* + δ, m = 35..70, the longest pre-seam zero run is 10 / 10 / 12 (δ = 0 / 1 / 2). Without the survival condition, budget 46 allows 16. | COMPUTER-ASSISTED | K7-5b-8 |
| Transposition table (516) | 0 cuts. The exact horizon leaves nothing for a memo table to deduplicate. | MEASURED | — |
| **Period theorem and halving lemma** (517) | D_j(u; h + s·2^(3+3j)) = D_j(u; h) for every j ≥ 1, so the calendar period divides 8^j. Also D^(b)(h) + D^(b)(h + 2^(3j+b−3)) = 2D^(b−1)(h) for b ≥ 3, so Σ_period D^(5) = Σ_period D^(2). | **PROVED** + live j = 2 | K7-5b-9 |
| Calendar sums (517) | 0 for j = 2, 3, 4 at every b, on all three machines. ±800 only at j = 1. | COMPUTER-ASSISTED, exact | K7-5b-10 |
| Stratified ρ⁴ shot bound (517) | Valid at 246/246 points. | COMPUTER-ASSISTED | K7-5b-11 |
| Fuel gauge (518) | Fuel drops by one per free step, and the ghost has infinite fuel. The fuel-state transfer bound is < 1 on all 36 cases, but it never beats the run-length state by more than 0.02. The worst gap either way is 0.042, at (B₃,₂, ρ = 4/7, k = 8, H = 18). That's a slightly wider gap than 518's text says ("within 0.03"); the conclusion, no separation, is unchanged. | PROVED (gauge) + COMPUTER-ASSISTED | K7-5b-12, -13 |
| Height-derivative separator (518) | R_H(d) is ≤ 1.43 / 1.20 on the honest machines and ≥ 1.44 / 1.73 on B32P, at every d = 0..10. | COMPUTER-ASSISTED | K7-5b-14, L5 |
| The open sentence | **A depth-uniform bound on the injection constant**. In 514's form: θ < θ* uniformly, i.e. the tilted mass on bad cells stays below 4γ at every depth. In 517's form: the coin-level calendar sum is 0 for every j ≥ 2 (reduced to a mod-4 sibling collision rate of exactly 1/4). | OPEN | — |

**Where 5b is stuck, in one line:** 514, 517 and 518 each reduced the uniform shell law to one landing statement mod a small power of 2: cell imbalance under 0.0754, a mod-4 collision rate of 1/4, and a bounded fuel gauge. Each one is measured true on B₃,₂ and false on the ghost, and none is proved for every depth.

## Per-build verifiers (514–520)

| build | verifier | arena |
|---|---|---|
| 514 injection bound | 19/19 | K7-V-514 |
| 515 cube complexity | 27/27 | K7-V-515 |
| 516 τ gap | 19/19 | K7-V-516 |
| 517 calendar proof | 15/15 | K7-V-517 |
| 518 fuel transfer | 13/13 | K7-V-518 |
| 519 relay sweep | 14/14 | K7-V-519 |
| 520 packed join | 20/20 | K7-V-520 |

## The seven locks (score)

| Lock | Key 7.0 answer | strict | workshop |
|---|---|---|---|
| 1–4 (C1–C4) | unchanged | 4 | 4 |
| 5a | ladder to 64, over-delivery bound, relay-universal invariants; slope 2 for all K OPEN | 0 | ½ |
| 5b | drain theorem, period theorem, τ_m* to 86; uniform injection OPEN | 0 | ½ |
| 6 | sign-quadrant law | 1 | 1 |
| **total** | | **5/7** | **6/7** |

`K7-SCORE` asserts that Key 7.0's row equals Key 6.1's. Moving either half-lock to 1 needs one of the two OPEN sentences proved for every K or every d, and no build in 514–520 did that.

## How to run

```
python3 -I -B key7arena521/scripts/key7_arena.py --verify          # 193 checks, ~0.7 s CPU
python3 -I -B key7arena521/scripts/key7_arena.py --verify --full   # + selftest, name scans, .pyc scan = 197
```

The referee writes nothing. `scripts/verify521.py` runs it, plus the build's own checks, and writes `raw/verify.txt`.
