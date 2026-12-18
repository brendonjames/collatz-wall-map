# Build 448: Key 4.4. The sign-quadrant law holds as a theorem, not just a pattern: on every relay with both offsets positive, no positive integer can follow any periodic word forever and every orbit runs off at rate (9/8)^t. On every relay with a negative offset, that offset hands you a positive free fixed point on a plate. The 30-relay sweep splits 30/30 along exactly that line

Folder: `signalign448/` (`scripts/`, `raw/`, this file). The family is the relay y ≡ 3 mod 8 ↦ (9y + e₃)/8 (letter L), y ≡ 7 mod 8 ↦ (9y + e₇)/8 (letter L′), with e₃ ≡ 5 and e₇ ≡ 1 mod 8 so both steps land on integers. B₃,₂ is (+5, +9) and B32P is (+5, −7).

**Read-only deps used:** `key3golden415/` (N_eff(22) cross-check), `freecarry447/` and `digitsupply417/` (m₂₀ cross-check), `postseam418/` (the seam identity), `reposync411/`, `harness294/`. Nothing outside `signalign448/` was written.

| file | what it does |
|---|---|
| `scripts/sign448.c` | `tree`: the 415 tree to depth 22 for any (e₃, e₇). `ladder`: exact least positive y with K free steps, K ≤ 20. `ghost`: every positive y < 10⁵ whose free run cycles. |
| `scripts/sweep448.sh` | Runs all three on the 30-relay grid e₃ ∈ {−19, −11, −3, 5, 13, 21} × e₇ ∈ {−15, −7, 1, 9, 17}. 5 seconds. |
| `scripts/ana448.py` | E1 table, `raw/E1.txt/.json`. |
| `scripts/e2_448.py` | P0 checks and the E2 sandwich and seam census, `raw/E2.txt/.json`. |
| `scripts/verify448.py` | `raw/verify.txt`. |

---

## The short version

1. **Quad ++ is locked against periodic ghosts (PROVED).** Each letter's backward map g_e(y) = (8y − e)/9 pulls everything toward −e. So the interval [−max(e₃, e₇), −min(e₃, e₇)] is mapped into itself by both backward maps, and every periodic word's fixed point lives inside it. When both offsets are positive, that whole interval is negative. And as in 447, the set of 2-adic y following a word forever is a single point, namely that fixed point. So **no positive integer follows a periodic or eventually periodic word forever on any (++) relay.** Checked exactly: 61,380 / 61,380 periodic-word fixed points (30 relays, p ≤ 10) land in the interval.

2. **Quad ++ orbits run away (PROVED).** For any letter sequence and any start,

   > (9/8)^t·(y₀ + e_min) − e_min ≤ y_t ≤ (9/8)^t·(y₀ + e_max) − e_max.

   One step: (9y + e)/8 + e_min − (9/8)(y + e_min) = (e − e_min)/8 ≥ 0, and the same on the other side. So with e_min > 0 and y₀ ≥ 1, **y_t ≥ (9/8)^t·(1 + e_min) − e_min → ∞**. That's the "Ξ(y₀) > 0, diverge at (9/8)^t" statement in one line: the shadow is at least y₀ + e_min. Checked exactly on B₃,₂ at every surviving step of every y₀ < 2^16.

3. **Any negative offset is a ready-made ghost (PROVED).** If e₃ < 0, then y = −e₃ ≡ 3 mod 8 (because e₃ ≡ 5 mod 8) and (9y + e₃)/8 = y. It's a positive integer that free-runs forever. Same for e₇ < 0 with y = −e₇ ≡ 7 mod 8. That covers quadrants +−, −+ and −− completely. 27/27 negative offsets in the grid check out.

4. **The 30-relay sweep splits exactly on the sign line (COMPUTER-ASSISTED).**

   | quadrant | relays | with a positive free cycle | N_eff growth per level (n = 14..22) | free-ladder slope log₂ m₂₀ / 20 |
   |---|---|---|---|---|
   | **++** | 9 | **0** | **1.47–1.55** | **1.66–1.98** |
   | +− | 6 | 6 | 1.00–1.04 | 0.14–0.20 |
   | −+ | 9 | 9 | 1.00–1.04 | 0.08–0.21 |
   | −− | 6 | 6 | 1.01–1.03 | 0.08–0.20 |

   The law "N_eff grows and the ladder climbs **iff** there's no positive free cycle" holds on **30/30**. The only cycles found below 10⁵ are the forced fixed points −e. No relay produced any extra positive cycle.

5. **Shift conjugacy (PROVED, small but neat).** y ↦ y + c with 8 | c turns relay (e₃, e₇) into (e₃ − c, e₇ − c). So relays with the same gap e₇ − e₃ are the same machine, slid along the line. The sweep shows it: (5, 1), (13, 9) and (21, 17) have identical N_eff (26,670.2), and their m₂₀ drop by exactly 8 each time. The ++ relays come in five shift classes by gap (−20, −12, −4, +4, +12). The sign quadrant just says where 0 sits relative to the two letter fixed points.

What this means for the Seam thesis: on a (++) relay, a positive orbit with no ghost to hide behind is forced to grow at (9/8)^t, and every periodic escape route is closed. The one thing left is an aperiodic, infinitely-switching free run (447's corollary), and that's the same open sentence on every (++) relay.

---

## P0 details (`raw/E2.txt`)

- The hull law is an identity about averages: a composite fixed point is a weighted mix of the letter fixed points −e₃ and −e₇, with positive weights. That's why mixed signs (+−, −+) can put periodic points on the positive side, and why −− puts all of them there.
- B32P = (+5, −7) is the (+, −) example from the queue: its L′ fixed point is +7, and the sweep shows its N_eff stuck at 10.5 at depth 22 and its ladder stuck at m_K = 7.

## E1 details (`raw/E1.txt`)

| e₃ | e₇ | quad | N_eff(22) | growth | cheapest surviving weight τ\*(22) | m₂₀ | positive free cycles |
|---|---|---|---|---|---|---|---|
| +5 | +9 | ++ | **27,813** | 1.547 | 18 | 834,111,842,779 | none |
| +5 | +1 | ++ | 26,670 | 1.554 | 18 | 834,111,842,783 | none |
| +21 | +1 | ++ | 28,615 | 1.504 | 18 | 824,784,522,475 | none |
| +5 | +17 | ++ | 12,104 | 1.470 | 17 | 9,511,589,199 | none |
| +5 | −7 | +− | 10.5 | 1.022 | 3 | 7 | 7 |
| −3 | +9 | −+ | 10.4 | 1.024 | 2 | 3 | 3 |
| −19 | −15 | −− | 18.8 | 1.030 | 3 | 15 | 15, 19 |

- B₃,₂ reproduces 415's N_eff(22) and 447's m₂₀ exactly.
- The weakest ++ relays are the gap ±12 class ((5, 17), (13, 1), (21, 9)). Their ladder slope is 1.66, not 1.98, but still nowhere near the 0.08–0.21 of the ghost relays.
- I didn't run the TV₃ gauge from the queue's list. N_eff, τ\*, the free ladder and the ghost scan already separate 30/30, and TV₃ would need 415's landing tables re-derived per relay.

## E2: the Ξ-versus-digits coupling (`raw/E2.txt`)

**Proved bound at the seam.** Combine the sandwich with 418's identity y_n = (image of the low digits) at the seam t = n (y₀ has n octal digits). On B₃,₂ that gives

> (9/8)^n·(y₀ + 5) − 5 ≤ y_n ≤ (9/8)^n·(y₀ + 9) − 9,

so the post-seam state is at least y₀^(1.057)-ish (the (9/8)^n factor with 8^n ≈ y₀). By 418, L − n = freerun(y_n), and by 447 that's ≤ log₂(y_n)/1.5 for y_n < 3.8·10²⁶. So the overrun past the seam is at most about 0.70·log₂ y₀ while the ladder certificate lasts. That's the precise sense in which a finite digit budget bounds the run: the shadow keeps the state big, and a big state still runs out of free steps logarithmically fast.

**How often do starts even reach the seam?** Of the 1,048,575 starts y₀ < 2^20 on B₃,₂, only **158** survive to their last octal digit. By binary weight it's U-shaped: 0.005% at w = 6, rising to 0.5% at w = 2 and w = 18. So "w set bits and n₀ octal digits" doesn't force a seam crossing. It does the opposite: almost every start dies before the seam, and the middle weights die most reliably. (MEASURED.)

## Verifier (`raw/verify.txt`)

It checks the hull law, the ghost law, both halves of the 30/30 sweep, the forced −e cycles, the 415 and 447 cross-checks, the shift conjugacy, the B32P lethal control, the seam census coverage, the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| Hull law: every periodic-word fixed point lies in [−e_max, −e_min] | **PROVED** + 61,380 exact |
| (++): no positive integer follows an eventually periodic word forever | **PROVED** |
| Sandwich (9/8)^t(y₀ + e_min) − e_min ≤ y_t ≤ (9/8)^t(y₀ + e_max) − e_max; (++) orbits diverge | **PROVED** + exact checks |
| Any negative offset e gives the positive free fixed point −e | **PROVED** |
| Shift conjugacy (e₃, e₇) ~ (e₃ − c, e₇ − c), 8 \| c | **PROVED** |
| 30/30 relays: N_eff grows and the ladder climbs iff no positive free cycle | COMPUTER-ASSISTED (depth 22, K ≤ 20, y < 10⁵) |
| Only 158 of 2^20 B₃,₂ starts reach the seam; U-shaped in weight | MEASURED |
| No aperiodic eternal free run on a (++) relay | OPEN (447's open sentence, now relay-independent) |

## What I'd weld next

1. **Lock 6 for Build 450** is the hull law plus the negative-offset ghost. It's a complete, two-sided, proved separator for *periodic* behaviour across the whole sign plane.
2. **Gap ±12 relays.** Their ladder slope is 1.66, which means their switch cofactors refund more than B₃,₂'s. They're the cheapest ++ relays, so they're the right stress test for any counting proof of the 2-bits-per-step law.
