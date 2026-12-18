# KEY 4.0 — spec sheet

Key 4.0 welds the wave track (Keys 3.0–3.3: tilted tree, landing tables, sibling collisions, golden window), the operator track (Key 3.4: digit supply `s_min`, nilpotency radius `M(w)`, free-run ladder `m_K`) and the post-seam work (418) into one key with **six locks**. Referee: `scripts/key4_arena.py --verify` (37 checks, under 1 s; `--full` adds the harness and name scans).

## The machines

- `B32`: y ≡ 3 mod 8 → (9y+5)/8, y ≡ 7 mod 8 → (9y+9)/8; every other residue kills the relay.
- `B32P` (control): the 7-branch is (9y−7)/8, so 7 is a positive free fixed point.
- `B52`: (25y+5)/8 and (25y+1)/8.
- A **free step** is a step from y ≡ 3 mod 4: it needs no new input digit. Free run = the number of consecutive free steps.

## What the key claims, lock by lock

| Lock | What it asks | Key 4.0 answer | Tag |
|---|---|---|---|
| 1 (C1) | 4^k, digits {0,1}: a bounded-tax eternal point | bounded tax 1 | PROVED |
| 2 (C2) | TWIN98 2^k and the 3/2 relay at u = 3 | bounded, eternal | PROVED |
| 3 (C3) | ghosts −5, −9 | tax 3m−1, unbounded | PROVED |
| 4 (C4) | B32P 7, B5 and 5x+1 cycles | bounded | PROVED |
| 5a | post-seam: can a positive start coast forever on zeros? | identity `L − n = freerun(y_n)` PROVED; ceiling `freerun(y) ≤ log2(y)/1.5` COMPUTER-ASSISTED for y < m₃₅ ≈ 2^68.2; all y OPEN | ½ |
| 5b | pre-seam: does the wave contract at every depth? | finite certified horizons only | ½ |

### Lock 5a in one paragraph (the post-seam vacuum)

Split y₀ = r + 8^d q. One step maps y + 8^d q to step(y) + 9·8^(d−1) q, because the high part doesn't touch the residue mod 8. So after d steps, **y_d = z_d + 9^d ⌊y₀/8^d⌋**, where z_d is the image of the low part. Once d reaches n, the number of octal digits, the feed is all zeros, and every later step must be free. That gives the exact identity **L − n = freerun(y_n)**. The free-run ladder m_K is the smallest start with free run at least K. It is certified exactly for K ≤ 34, and m_K ≥ 2^(1.5K) holds there. So the overrun past the seam is at most about half of log₂ y. On B32P the same identity reads ∞ at y = 7, so the lock is not vacuous.

What is still open: a positive integer whose free run never ends. Every rational periodic point sits in [−9, −5] (2046 words checked, closed form N/(8^K − 9^K) < 0), so such an integer would have to be an aperiodic, growing orbit stuck in 3 mod 4 forever. Nothing below m₃₅ does it.

### Lock 5b in one paragraph (the pre-seam wave)

- Exact step law: **Z_{n+1}/Z_n = ρ(1+ρ) + (1−ρ²)(p₀ − ρp₃)**.
- Contraction needs the landing law's TV₃ below **θ₃(ρ) = (X* − (1−ρ)/4)/(1+ρ)**, where X* = (1−ρ−ρ²)/(1−ρ²). Values: 5/36 at ½, 41/1452 at 4/7.
- Golden window: the squared tilt grows while the plain tilt contracts, for ρ ∈ (0.569787, 0.587401).
- Certified horizons on the B32 tree:

| What | Tilt | Depths certified |
|---|---|---|
| Z-contraction | ½ | n = 7..27 |
| N_eff growth | 4/7 and 11/19 | n = 14..27 |
| Digit-supply radius | — | M(w) exact to w = 52 (M(52) = 85) |

None of these certificates extends to all depths. The two routes tried for that both broke:
- The subtree-split certificate tops out at about 118 balls, against an N_eff of 2.6×10⁵ or more.
- Fiber cancellation in the split-age kernel fails: the sums never vanish, and the pairing bound is worse than the trivial 31 from age 5 on.

## Scoreboard (strict counts only PROVED; workshop gives ½ for finite certificates)

| Key | Locks 1–4 | 5a | 5b | strict | workshop |
|---|---|---|---|---|---|
| 1.0 | 0/4 | 0 | 0 | 0/6 | 0/6 |
| 2-naive | 1/4 | 0 | 0 | 1/6 | 1/6 |
| 2D (two-time norm) | 3/4 (fails C2) | 0 | 0 | 3/6 | 3/6 |
| 2.0 (carry tax) | 4/4 | 0 | 0 | 4/6 | 4/6 |
| 3.0 | 4/4 | 0 | ½ | 4/6 | 4.5/6 |
| 3.1 | 4/4 | 0 | ½ | 4/6 | 4.5/6 |
| 3.2 | 4/4 | 0 | ½ | 4/6 | 4.5/6 |
| 3.3 | 4/4 | 0 | ½ | 4/6 | 4.5/6 |
| **4.0** | 4/4 | ½ | ½ | **4/6** | **5/6** |

## The two holes, stated as sharp targets

1. **5a hole:** show that no positive y has an infinite free run on B32. Equivalently, the 2-adic set of eternal free points (2^(K−1) classes mod 2^(3K−1) at depth K) contains no positive integer.
2. **5b hole:** a contraction certificate that survives all depths. The measured rates are steady, but every certificate tried so far loses to N_eff growth.
