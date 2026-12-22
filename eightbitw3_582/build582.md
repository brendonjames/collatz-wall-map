# Build 582: eight-bit weight 3, the a = 0 branch. Six solutions in the box, stages A and B dead, and stage C dead except for one ghost family no lock can see

**Short version.** I took the a = 0 machinery from the seven-bit build (550) up one bit:

  1 + 2^f₁ + … + 2^f₇ = 3^a + 3^b + 3^c, with a = 0.

As before, one bit must be 2⁰. Strip it and you get **seven bits = 3^b + 3^c**.

- **The box (every bit ≤ 23): exactly 6 solutions.**
  - 6,571 = 1 + 3² + 3⁸
  - 19,685 = 1 + 1 + 3⁹
  - 19,765 = 1 + 3⁴ + 3⁹
  - 59,779 = 1 + 3⁶ + 3¹⁰
  - 590,491 = 1 + 3¹⁰ + 3¹²
  - 1,594,405 = 1 + 3⁴ + 3¹³

  An independent census with no pins at all agrees exactly: every 1 + 3^b + 3^c with b ≤ c ≤ 60 that has eight 1-bits is one of these six.
- **Stage A (six free bits ≥ 24) and stage B (five free): dead**, on both the b ≥ 1 pass and the b = 0 pass.
- **Stage C (four free): all 441 slices are dead, except one slice, F = {2, 10, 16}.** That slice keeps 384 state lines (192 distinct states). Every one is a **ghost**: a shadow of the five-bit identity 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁷ + 3¹⁴ with one bit split into smaller ones. The trits are shifted by multiples of 2¹⁶ that no lock on the board can see.
- **I couldn't kill the ghosts in this build.** The cheap teeth that killed 581's ghosts are blind here: 0 of 192 die, while the controls behave. 550's deep-2 primes can see the trit shift, but they need about 32,768 lifts *per bit*, and with four free bits that's a 2³⁰ × 2³⁰ join per state. So **stage C stays OPEN on this one slice**, and stages D, E, F are OPEN too.

What's proved: **with a = 0, any solution outside the six has at most three bits ≥ 24, or it sits in the ghost slice {2, 10, 16} with exactly four.** That's COMPUTER-ASSISTED.

The a ≥ 1 branch needs seven free bits at stage A, and the sieve's tuples stop at six. It wasn't attempted and stays OPEN.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `eightbitw3_582/`. Read-only deps:
- `sevenbit_241_550/` for the sieve and the a = 0 method
- `sixbit480_486/` and `sixbitclose_506/` for the pins and the ghost lineage
- `reposync411/`, `harness294/`

C ran only in `/tmp/b582_w` (the verifier uses `/tmp/b582_verify` and removes it). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/sieve582.c` | 550's sieve, byte-for-byte. |
| `scripts/a0branch582.py` | 550's a = 0 driver widened by one bit: stages A..F (six down to one free bit) and the exact box. |
| `scripts/teeth582.py` | The cheap-teeth killer for two-trit states, with plants and nudges. |
| `scripts/verify582.py` | Fresh-code verifier. |
| `raw/E1_a0_branch.txt`, `raw/E1_a0_branch_b0.txt` | Stage logs, b ≥ 1 and b = 0. |
| `raw/E1_a0_states_*.txt` | Every state past 241 (only stage C, b ≥ 1, has any). |
| `raw/E2_teeth_C.txt` | The teeth on the 192 ghost states. |

---

## The pins (PROVED; re-derived by brute force in the verifier)

- **g ∈ {1, 2}.** 3^b + 3^c = 3^b(1 + 3^(c−b)). The 2-part of 1 + 3^m is 2 for even m and 4 for odd m, and 3^b is odd. So the lowest stripped bit is 2¹ or 2².
- **Mod 3, b ≥ 1.** The right side is 0 mod 3, and each 2^x is ±1. So 7 − 2·#odd ≡ 0 mod 3, which means **#odd ∈ {2, 5}**.
- **Mod 3, b = 0.** The right side is 1 + 3^c ≡ 1, so 7 − 2·#odd ≡ 1, which means **#odd ∈ {0, 3, 6}**. The sieve's cells run over every b mod 2²², so b = 0 sits in cell 0. It gets its own pass with that one cell pinned and its own mask.

Threshold T = 24, as in 550. The stages are named by how many of the seven bits (after g) are free, meaning ≥ 24.

## E1. Stages A, B, C (COMPUTER-ASSISTED)

| stage | free bits | slices (b ≥ 1 / b = 0) | cells (b ≥ 1) | stage-1 survivors | past 23041 | past 241 (b ≥ 1 / b = 0) | wall |
|---|---|---|---|---|---|---|---|
| A | 6 | 2 / 2 | 8.4·10⁶ | 5.1·10⁶ | 0 | **0 / 0** | 43 s |
| B | 5 | 43 / 43 | 1.8·10⁸ | 5.7·10⁷ | 0 | **0 / 0** | 52 s |
| C | 4 | 441 / 441 | 1.85·10⁹ | 1.75·10⁸ | 128 cells | **384 lines (one slice) / 0** | 238 s |

The verifier recomputes the slice lists from the pins. It re-runs stage A, the box and all three b = 0 passes live from a fresh compile, and gets identical lines.

**Lethal control (live).** Three planted exact identities, 3^b + 3^c − E = (6, 4 or 6 free bits ≥ 24), come out of 241 with their own state. Moved by 2³⁰⁰, they die.

## E2. The ghost slice {2, 10, 16}

All 384 lines sit in the slice with fixed bits 2, 10, 16. Their free residues mod 480 come in three patterns: (17, 17, 18, 22), (18, 18, 21, 21) and (19, 20, 20, 21). **Read them as plain exponents and add:**

> 2² + 2¹⁰ + 2¹⁶ + 2¹⁷ + 2¹⁷ + 2¹⁸ + 2²² = 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 2,187 + 4,782,969 = **3⁷ + 3¹⁴**

It's the same for all three patterns. 2¹⁹ is split as 2¹⁷ + 2¹⁷ + 2¹⁸; or 2¹⁹ + 2²² as 2¹⁸ + 2¹⁸ + 2²¹ + 2²¹; or as 2¹⁹ + 2²⁰ + 2²⁰ + 2²¹. This is 550's five-bit identity, the one behind its seven-bit stage C–E ghosts, now with one more split.

**The trit side is the disguise.** The 64 trit pairs are all ≡ (7, 14) mod 2¹⁶, and never exactly (7, 14). Each trit is shifted by a multiple of 2¹⁶ (2¹⁷ · 1,755 in the first state). Every lock in the sieve reads trits through a 3-clock whose 2-part is at most 2¹⁶, so it sees 7 and 14 and the identity holds exactly. The ghosts pass every lock because, as far as the locks can tell, they *are* the identity.

**Why the cheap teeth fail here** (`raw/E2_teeth_C.txt`). The cheap primes (≤ 8 lifts per bit and per trit) have 3-clocks dividing 135 · 2²², so they read the trit side no deeper than the sieve did. So 0 of 192 states die. The control shows that's blindness, not a bug: 3 genuine plants keep a tuple at every prime used, and 3 nudged plants die. In 581 the ghosts died because the shift there sat where 286,721's lift could reach it; here it doesn't.

**What would kill them.** Primes whose 3-clock carries 2²¹ or more, such as 550's 377,487,361 (3-clock 2²¹ · 9, no trit lift needed), read the real trit and break the identity. But their 2-clocks are huge (2²⁰ · 15), so each free bit has 32,768 lifts. 550's ghost killer did three free bits as a hash of 32,768 against 32,768² pairs, about 18 s per state. Four free bits makes that a 2³⁰ against 2³⁰ join per state, about 2·10⁴ times more. A smarter route is needed. The idea I'd try next (HEURISTIC): **fold the split.** A ghost with x₁ ≡ x₂ mod 480 can only be real if its two lifts differ, so 2^{x₁} + 2^{x₂} is a two-term sum with a known residue pair. Enumerate the lift *difference* first: a single orbit of 32,768, not two.

## Where the eight-bit a = 0 branch stands

| stage | free bits | slices | status |
|---|---|---|---|
| box | 0 | 128,877 numbers | **6 solutions** (= independent census to c ≤ 60) |
| A | 6 | 2 + 2 | dead |
| B | 5 | 43 + 43 | dead |
| C | 4 | 441 + 441 | dead except the ghost slice {2, 10, 16} (OPEN) |
| D | 3 | 2,870 ×2 | OPEN, about 25 min of sieve plus the 3-bit ghost killer |
| E, F | 2, 1 | ≈ 15,000 and 50,000 | OPEN (a lens path like 506's stage E is the right tool for F) |

## Honest tag table

| claim | status |
|---|---|
| pins g ∈ {1, 2}, odd counts {2, 5} / {0, 3, 6} | PROVED |
| box ≤ 23: exactly 6 solutions; independent census c ≤ 60 agrees | COMPUTER-ASSISTED |
| a = 0 stages A and B dead (both passes) | COMPUTER-ASSISTED |
| stage C: dead except slice {2, 10, 16}; b = 0 pass dead | COMPUTER-ASSISTED |
| the 192 ghost states are split shadows of 3⁷ + 3¹⁴ with a 2¹⁶-invisible trit shift | COMPUTER-ASSISTED (exact sums and residues) |
| cheap teeth are blind to them (and sound, by the plants) | COMPUTER-ASSISTED |
| fold-the-split ghost killer | HEURISTIC idea, not built |
| eight-bit weight 3, a = 0 complete; a ≥ 1 anything | OPEN |
| 6/7 | not claimed |
