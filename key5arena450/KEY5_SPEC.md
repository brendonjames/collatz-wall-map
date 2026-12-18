# KEY 5.0 — spec sheet

Key 5.0 takes Key 4.0's six locks, hardens 5a and 5b with Builds 445–449, and adds a seventh lock: the **sign-quadrant law** from Build 448. Referee: `scripts/key5_arena.py --verify` (55 checks, 0.74 s of CPU time; `--full` adds the harness and the name scans).

## The machines

- **The (e₃, e₇) relay family:** y ≡ 3 mod 8 ↦ (9y + e₃)/8 (letter L), y ≡ 7 mod 8 ↦ (9y + e₇)/8 (letter L′), with e₃ ≡ 5 and e₇ ≡ 1 mod 8. Every other residue kills the relay.
- B₃,₂ = (+5, +9). The control B32P = (+5, −7). B₅,₂ uses 25 in place of 9.
- A **free step** is a step from y ≡ 3 mod 4. It needs no new input digit.

## The seven locks

| Lock | What it asks | Key 5.0 answer | Tag |
|---|---|---|---|
| 1 (C1) | 4^k, digits {0, 1} | bounded tax 1 | PROVED |
| 2 (C2) | TWIN98 2^k; the 3/2 relay at u = 3 | bounded, eternal | PROVED |
| 3 (C3) | ghosts −5, −9 | tax 3m − 1, unbounded | PROVED |
| 4 (C4) | B32P 7, B₅ and 5x+1 cycles | bounded | PROVED |
| 5a | post-seam: can a positive start coast forever on zeros? | L − n = freerun(y_n) (PROVED); no eternal free run on an eventually periodic word (PROVED); ≤ s switches forces y₀ + 9 ≥ (8/9)^(K−ℓ)·8^ℓ, ℓ = ⌈K/(s+1)⌉ (PROVED); m_K exact to K = 44, freerun(y) ≤ log₂y/1.5 for y < m₄₅ ≈ 2^88.3 (COMPUTER-ASSISTED). Open: an aperiodic, infinitely-switching eternal free run | ½ |
| 5b | pre-seam: does the wave contract at every depth? | k-block split certifies N_eff(28) ≥ 21,199 at ρ = 4/7 (445); resonance calendar of period 8^j with zero phase sum, and leftover noise O(1) ball units (446); τ_m\* independently certified to m = 78 (449). Open: any all-depth bound | ½ |
| **6 (new)** | does the sign of the offsets separate real machines from ghost machines? | **Hull law:** every periodic-word fixed point lies in [−e_max, −e_min]. (++) relays have no positive periodic orbit and every orbit diverges at (9/8)^t; any negative offset e gives the positive free fixed point −e. 30/30 relays in the sweep split exactly on this line | **PROVED** (periodic separation) + COMPUTER-ASSISTED (sweep) |

## Lock 5a in one paragraph

After the last input digit, every step must be free (identity from 418). A free run follows a letter word. The set of 2-adic starts that follow a word forever is one point. If the word is periodic, that point is the composite's fixed point, which sits in [−9, −5]. So a positive integer can only coast forever on an **aperiodic** word, and it must switch letters infinitely often: with s switches, some single-letter run has length ≥ K/(s+1), which costs y₀ ≥ about 8^(K/(s+1)). The ladder m_K (least start with K free steps) is exact to K = 44 and still sits at 2.0 bits per step. The records' letter runs are geometric(½): each switch hands back about one fresh bit, and that's where "2 bits per step" comes from.

## Lock 5b in one paragraph

Unrolling the collision recursion k levels gives P(root) = Σ_{|u|=k} W(u)²·P(u) exactly. A block bound only charges a node for how unequal its 2^k grandchildren are. At k = 8 the worst node factor on B₃,₂ is ≤ 0.50 (ρ = ½) and ≤ 0.22 (4/7) at depths ≤ 20, against 0.995 for a single step. The squared-tilt surplus of +0.3 per level is ρ⁴ starvation: the real coins bill cheap runs, and Z(ρ⁴) falls 40% below fair coins. In the age-j sibling kernel, the resonance calendar has exact period 8^j and averages to zero, it carries the whole net on the real machines, and what remains is 1–2× shot noise. The 2^(3j) cell factor never appears.

## Lock 6 in one paragraph

The backward letter maps g_e(y) = (8y − e)/9 pull toward −e, so both of them preserve the interval between −e₃ and −e₇. Every composite fixed point lives there. Both offsets positive means the interval is negative, and then (9/8)^t(y₀ + e_min) − e_min ≤ y_t ≤ (9/8)^t(y₀ + e_max) − e_max forces divergence. A negative offset e puts −e in its own letter class as a free fixed point. Relays with the same gap e₇ − e₃ are integer shifts of each other.

## Scoreboard (strict = PROVED only; workshop gives ½ for a finite certificate)

| Key | Locks 1–4 | 5a | 5b | 6 | strict | workshop |
|---|---|---|---|---|---|---|
| 1.0 | 0/4 | 0 | 0 | 0 | 0/7 | 0/7 |
| 2.0 | 4/4 | 0 | 0 | 0 | 4/7 | 4/7 |
| 3.0–3.3 | 4/4 | 0 | ½ | 0 | 4/7 | 4.5/7 |
| 4.0 | 4/4 | ½ | ½ | ½ (B₃,₂ only) | 4/7 | 5.5/7 |
| **5.0** | 4/4 | ½ | ½ | **1** | **5/7** | **6/7** |

## The two open sentences

1. **5a:** no positive integer free-runs forever on B₃,₂ along an aperiodic word with infinitely many switches.
2. **5b:** a depth-uniform bound: sup over depths and horizons of the worst 8-block factor < 1, or Σ_a |cross_a| ≤ C·shot² for every m.
