# Build 584: the seven-term reach counts, all ten rows proved for every even n

**Short version.** 487 built a carry machine that turns "fitted polynomial for the masked reach count" into "true for every even n", and it pushed that to r ≤ 5. This build bolts the same machine onto **r = 7**, the seven-power reach, and runs all ten rows: one for each exact odd count o = 0..7, plus the "any o" row and the "o ≡ 1 mod 3" row. **Every row closes.** Each one is now a degree-7 polynomial in n, PROVED (computer-assisted, exact integers) for every even n from its start.

Here R₇,ₒ(n) counts the residues v mod 2ⁿ + 1 that are a sum of seven powers of 2 with exactly o of the exponents odd. Each row is R(n) = 1 + num/den.

| row (o) | mask | min. machine K | holds for even n ≥ | R(16) | num / den |
|---|---|---|---|---|---|
| 0 | 1 | 134 | 12 | 36,641 | (2370528n − 946680n² + 145264n³ − 9030n⁴ + 112n⁵ + n⁷) / 5040 |
| 1 | 2 | 247 | 16 | 51,601 | (−1444656n + 576280n² − 95096n³ + 7300n⁴ − 104n⁵ − 20n⁶ + n⁷) / 720 |
| 2 | 4 | 703 | 16 | 60,497 | (−2429392n + 990888n² − 154176n³ + 9940n⁴ − 18n⁵ − 28n⁶ + n⁷) / 240 |
| 3 | 8 | 1259 | 16 | 63,601 | (−14407632n + 5933624n² − 908320n³ + 55760n⁴ + 62n⁵ − 154n⁶ + 5n⁷) / 720 |
| 4 | 16 | 1300 | 16 | 63,601 | same as row 3 |
| 5 | 32 | 761 | 16 | 60,497 | same as row 2 |
| 6 | 64 | 287 | 16 | 51,601 | same as row 1 |
| 7 | 128 | 198 | 12 | 36,641 | same as row 0 |
| any | 255 | 72 | 8 | 65,025 | (8548896n − 5039384n² + 1236872n³ − 162050n⁴ + 11984n⁵ − 476n⁶ + 8n⁷) / 315 |
| o ≡ 1 mod 3 | 146 | 1510 | 16 | 64,657 | (−74522064n + 37865520n² − 6493088n³ + 414960n⁴ + 2464n⁵ − 1365n⁶ + 43n⁷) / 5040 |

The starts are sharp: one step below each start, the polynomial misses the true count. It is off by −10 at n = 10 for rows 0 and 7, by 2 at n = 14 for rows 1–6 and the mod-3 row, and by −704 at n = 6 for the "any" row.

Things worth staring at:
- **The 65537 lock at r = 7 is nearly a dead door.** With any odd count, seven powers reach 65,025 of the 65,537 residues mod 2¹⁶ + 1, missing only 512 of them. The single-parity rows bite harder. Row 0 keeps 36,641, which is 56%.
- **The mod-3 row (o ∈ {1, 4, 7}) keeps 64,657.** That is 98.7% of the residues, so on its own it is almost no filter at n = 16.
- **The mirror law.** Row o and row 7 − o are the same polynomial. That isn't a coincidence of the fit. It is PROVED in a line below.

Folder: `nafreach7_584/`. Read-only deps: `nafpoly487/` (the machine builder `reachauto487.py`, imported and never written), `reposync411/`, `harness294/`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. No C was needed. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/reach7_584.py` | Builds the r = 7 carry machine for each row, minimises it, finds its order K, checks K + 8 consecutive n against the polynomial, and writes the proofs. |
| `scripts/verify584.py` | Fresh-code verifier. |
| `raw/E1_reach_r7.txt`, `raw/E1_reach_r7.json` | The ten proofs: machine sizes, K, window, polynomial, start, and sharpness. |
| `raw/verify.txt` | 13 PASS, 0 FAIL. |

## How the proof goes (raw mechanics)

1. **Fold.** Mod F = 2ⁿ + 1 with n even, 2^(x+n) = −2^x. Every power of 2 becomes a signed digit ±1 on one of n cells. The parity of its exponent is the parity of its cell, because n is even. A seven-term sum with o odd exponents becomes a signed-digit word with seven terms in total, o of them on odd cells.
2. **Carry ring.** A digit word is ≡ v mod F exactly when a chain of integer carries balances it cell by cell. The last carry wraps back into cell 0 with its sign flipped. That is 487's carry lemma, reused as is.
3. **Machine.** Read the cells two at a time (one even, one odd). The state holds the carry, the number of terms used so far, and how many of them were odd. That is a finite machine. Asking "can some word reach v?" means running a set of machine states at once (the subset machine), which has **91,457 states for every row**. Minimising it per row leaves K states, the K column in the table.
4. **Recurrence.** A machine with K states has a count that obeys a linear recurrence of order at most K in m = n/2. There is one subtlety. The count includes v ≡ −1, which the ring handles through its own indicator. That indicator is constant (True) from m = 1 or 2 onward, so it adds a fixed term and doesn't break the recurrence.
5. **Lock.** A polynomial of degree 7 also obeys a recurrence, of order 8. So the difference obeys a recurrence of order ≤ K + 8. If the difference is zero on K + 8 consecutive m, it is zero forever. The prover checks exactly K + 8 consecutive m from the start, all exact integers.

## The mirror law (PROVED)

Multiplying v by 2 is a bijection on residues mod F. It sends a term 2^x to 2^(x+1), so every exponent moves up by one. Because n is even, the fold keeps parity per cell, so every odd exponent becomes even and every even one becomes odd. A seven-term sum with o odd exponents becomes one with 7 − o. So R₇,ₒ(n) = R₇,₇₋ₒ(n) for every even n. The verifier also confirms this on the computed polynomials.

The same argument applies to the mod-3 row. Under the mirror, {1, 4, 7} goes to {6, 3, 0}, so the "o ≡ 0 mod 3" row has the same count as the mod-3 row. (The reach sets overlap between rows, so the rows don't add up to the "any" row.)

## Verifier (`scripts/verify584.py`, 13 PASS / 0 FAIL)

Independent checks:
- All ten rows are tagged PROVED in the stored JSON.
- Each polynomial reproduces the stored exact counts from n₀ to 40.
- A **brute force** (every multiset of seven exponents, folded, counted) at n = 8, 10 and 12 matches the machine count in all ten rows. For the "any" row it gives 257, 1025 and 4097: at those small n, seven powers reach **every** residue mod 2ⁿ + 1. n = 16 is the first even n where the door starts to close (512 residues missed).
- The mirror law holds on the polynomials.
- The mod-3 mask is 146 = 2¹ + 2⁴ + 2⁷.
- A **live re-proof** of the rows "any" and 7 from scratch reproduces K, the window and the polynomial.
- Every R(16) ≤ 65,537.
- Archive controls: the harness self-test (which carries the 4/2 relay and 5x+1) passes, 13 sits on a positive 5x+1 cycle, 3 is the twin relay's positive fixed point, −5 and −9 are fixed ghosts of B32, and 7 is B32P's positive fixed point. Namescan finds 0 hits, and there are 0 .pyc files.

## Tags

| claim | tag |
|---|---|
| All ten R₇ rows equal their polynomial for every even n ≥ start | PROVED (computer-assisted, exact) |
| Starts are sharp (miss one step below) | COMPUTER-ASSISTED |
| Mirror law R₇,ₒ = R₇,₇₋ₒ | PROVED |
| Brute-force agreement at n = 8, 10, 12 | COMPUTER-ASSISTED |
| r = 8 rows | OPEN (the subset machine grows; not attempted in budget) |
| Any 6/7 claim | none made |
