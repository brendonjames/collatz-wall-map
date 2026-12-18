# Build 419 — Key 4.0 synthesis and the six-lock referee

**Result:** the referee passes 37/37 in under a second, and 40/40 with `--full`. Key 4.0 clears locks 1–4 outright and gets half credit on both new locks. That puts it at 4/6 strict and 5/6 workshop, alone at the top of the scoreboard. The spec sheet is `KEY4_SPEC.md`.

## What got welded

| Piece | From | What it contributes |
|---|---|---|
| Lethal controls C1–C4 | 400, 410, 412 | which keys tell bounded from unbounded tax |
| Wave track (Keys 3.0–3.3) | 412–415 | exact step law, θ₃, golden window, certified contraction and growth horizons |
| Collision kernel | 416 | the reason the wave certificates don't extend: fiber sums never vanish |
| Operator track (Key 3.4) | 417 | s_min = τ*, M(w) to w = 52, the free-run ladder m_K to K = 34 |
| Post-seam | 418 | the exact identity L − n = freerun(y_n) |

## The referee: `scripts/key4_arena.py --verify`

**Locks 1–4** (A01–A08, all live):
- 4^k has digits {0,1}.
- TWIN98 climbs from every z ≥ 4 and uses all eight letters on 2^k.
- The 3/2 relay keeps u = 3 alive.
- −5 and −9 are fixed, and 8^m − 5 has weight 3m − 1.
- 7 is fixed on B32P; the B5 cycle 37 → 47 → 59 → 74 and the 5x+1 cycles 13 and 17 close.
- All 2046 periodic words of length ≤ 10 land in [−9, −5].

**Lock 5a** (A09–A17):

| Check | Result | Tag |
|---|---|---|
| Digit-feed identity | 788 random cases | PROVED, exercised |
| L − n = freerun(y_n) | 400 fresh seam-reaching seeds, built digit by digit; overruns 0–6, mean 0.35 | PROVED |
| Ladder ceiling | holds on every seed | COMPUTER-ASSISTED, y < m₃₅ |
| Champion X | n = 76, L = 78, overrun 2 | |
| Ladder m_K | free_len(m_K) ≥ K live, m_K ≥ 2^(1.5K) | |
| y = 23 | coasts 3 free steps, refuting the log₈ ceiling | |
| B32P control | 7 coasts past a 5000-step cap | |

**Lock 5b** (A18–A31):

| Check | Result | Tag |
|---|---|---|
| θ₃ values | five exact values, plus the closed form | live |
| Step law | 40 random exact instances | live |
| Golden window | edges bracketed to 10⁻⁶ in exact rationals; membership of ½, 9/16, 4/7, 11/19 | live |
| Rank-7 constants | 5/9 and 19/81 | live |
| Horizons | 415 horizons, 9/16 refutation, B32P zeros, split certificate ≤ 118 | stored |
| Kernel wall | the 416 fiber/pairing wall | stored |
| Digit supply | 417 M(52) = 85 and the s_min table | stored |
| Weight floor | no y < 2^18 below s_min(m) survives m steps, m ≤ 6 | live, fresh |

**Scoreboard** (A32–A36): reads the 400, 410 and 412 scoreboards and the six verifier logs from 413–418, then builds the table. A37 is the timer. `--full` adds A38 (harness selftest) and A39–A40 (name scans on both reports).

## Scoreboard

| Key | 1–4 | 5a | 5b | strict | workshop |
|---|---|---|---|---|---|
| 1.0 | 0/4 | 0 | 0 | 0/6 | 0/6 |
| 2-naive | 1/4 | 0 | 0 | 1/6 | 1/6 |
| 2D | 3/4 | 0 | 0 | 3/6 | 3/6 |
| 2.0 | 4/4 | 0 | 0 | 4/6 | 4/6 |
| 3.0–3.3 | 4/4 | 0 | ½ | 4/6 | 4.5/6 |
| 4.0 | 4/4 | ½ | ½ | 4/6 | 5/6 |

## Honest read

- **Lock 5a.** This is the cleaner of the two new locks. The identity is a one-line lift and it is exact (PROVED). The only thing between it and a full clear is the statement "no positive integer free-runs forever on B32" (OPEN).
  - Below m₃₅ (about 2^68) it is certified, and the overrun is at most log₂(y)/1.5 (COMPUTER-ASSISTED).
  - The fitted ladder slope is about 2 bits per free step (HEURISTIC).
  - That target is much smaller than the original problem: a single residue condition (y ≡ 3 mod 4) along a growing orbit.
- **Lock 5b.** Every horizon is finite (COMPUTER-ASSISTED to depth 27). Two attempts at an all-depth certificate (subtree split, fiber cancellation) were refuted in 415 and 416.
- **Strict score: 4/6 for every key from 2.0 on.** The new key earns its place through what it pins down, not through a strict win.

## Files

- `scripts/key4_arena.py`: the referee.
- `raw/verify.txt`: the `--full` output.
- `KEY4_SPEC.md`: the spec sheet.
- Inputs were only read. Bytecode is off, and nothing was written outside this folder.
