# Build 312: The carry wrap. Pure base-6 window potentials die at every W, and K_rL collapses to a cell count

Folder: `carrymix312/`. Scripts in `scripts/`, outputs in `raw/`. The campaign document is `harness294/MASTER_BRIEF_278_312.md`.

Synced from disk before starting: `fullcollatz298/build298.md` (multiplicative blindness, the K1/K2/K2L certificate engine), `postseam299/build299.md` (the 1.0314 threshold), `clockchain310/build310.md` and `cosetsieve311/build311.md`. Build 298's engine (`fullcollatz298.run_family`, the exact cutting-plane Farkas search) is imported unchanged; nothing in it was edited.

## The short version

1. **Your instinct that carries mixing blocks is the key was right, and it closes completely.** Multiply m stacked copies of a length-L base-6 block b by 2^W. The carry that falls off the top of each copy lands in the bottom of the next one, and the very top carry wraps around as a single −q at the bottom. Exactly:

   **2^W · R_m(b) = q · 6^(Lm) + R_m(s) − q, where 2^W·b = q·(6^L − 1) + s.**

   R_m(b) means "m copies of b, end to end". So halving that number W times turns m copies of s into m copies of b, plus O(1) junk at the two ends. That is the "count that changes proportionally to m in one window" the brief asked for.

2. **Theorem (PROVED, every W ≥ 1, every window radius r, any real weights).** No pure window potential Ψ (a weighted count of length-r digit windows on the base-6 board) can certify any machine on which 2^W·x ↦ x is a legal W-step move for all large x. That includes the halving wire, 3x+1, B₃,₂ and the B₃ control. The proof is ten lines and is written out in E1a below.

3. **With a cell count, K_rL = λ·D₆ + Ψ.** The same seeds force the window part to be ×2^W-invariant. On every radius I could check (r = 1, 2 for every W ≤ 40; r = 3 for every W ≤ 16), invariance forces Ψ to vanish up to telescoping weights that are identically zero on integers (COMPUTER-ASSISTED; all W is OPEN). So K_rL is just λ·D₆, and that is **PROVED dead** on 3x+1 (seed 6ᴺ − 1) and on B₃,₂ (the −5 drain), and **valid** on the wire (W ≥ 3) and on B₃ (W ≥ 6). The pattern is exactly right: whatever a base-6 potential certifies, it certifies by reading size.

4. **The LP run-outs agree.** K2L is dead with exact re-verified certificates for every W ≤ 20 on 3x+1 and on B₃,₂, and K3L (215 weights plus cell count) is dead on 3x+1 for W = 1–6. One twist worth telling: on B₃,₂ at W = 15–20 the LP first reported K2L as surviving. It wasn't. The seed pool was missing exactly the seeds the theorem says matter. Adding 2^W·R_m(b) and the −5/−9 drains killed every window in zero rounds.

5. **Build 298's certificates were this theorem all along.** Decoding them (P0) shows repdigit chains like 1333…32 → 444…4 → 222…21 → … Those are the carry-wrap cycle of ×2^W mod 5 acting on the digits 1–4, plus a handful of generic seeds that soak up the edges.

6. **One correction to the brief, said gently.** The brief guessed that a kill *must* use floor-halving with a nonzero remainder, because v₂ − v₃ survives exact division. Exact division is enough: every repdigit seed in Build 298's wire certificates divides exactly (2 × 29476522629431114386636 = 58953045258862228773272). P = v₂ − v₃ survives every multiplicative move, but it isn't a block sum at all: it doesn't add up over blocks. The proof never needs P to fail on a single seed. It uses block additivity plus the wrap. The brief's small observation, that P rises on ⌊3/2⌋ = 1, is correct; it just isn't the mechanism.

**Standing after 312:**

| Benchmark | Before | After 312 |
|---|---|---|
| pure base-6 window potentials | dead W ≤ 12 (exact certificates); all W CONDITIONAL on the hull hypothesis (298) | **dead at every W and every radius, unconditionally (PROVED)** |
| K2L on 3x+1 / B₃,₂ | dead W ≤ 12 | **dead W ≤ 20** (exact certificates, 32 seeds each) |
| K3L on 3x+1 | untested | **dead W = 1–6** (181–182 seeds) |
| K_rL in general | open | **reduces to λ·D₆ wherever invariance ⇒ Ψ ≡ 0** (COMPUTER-ASSISTED r ≤ 3); λ·D₆ PROVED dead on 3x+1 and B₃,₂ |

---

## P0. Premise checks (`raw/P0_decode298.txt`, `scripts/p0_312.py`)

**P0.1 Build 298's wire K1 certificates, decoded.** I re-ran Build 298's own engine for W = 1–12 and printed each certificate seed in base 6, before and after W halvings, with its 1-cell count change and its exact integer weight. W = 1 looks like this (full table in raw):

| seed (base 6) | after 1 halving | Δ counts of digits 1..5 | weight |
|---|---|---|---|
| 20343 | 10151 | [3, −1, −2, −1, 1] | 189923 |
| 50525 | 23242 | [0, 2, 1, 1, −3] | 65662 |
| 120353241532220212 | 40154420544110104 | [1, −6, −3, 5, 0] | 24501 |
| 1 333…333 2 | 444…444 | [−1, −1, −28, 29, 0] | 7658 |
| 1 444…444 3 | 5 222…222 1 | [0, 27, −1, −28, 1] | 7063 |
| 3 111…111 04 | 1 333…333 2 | [−26, 1, 27, −1, 0] | 22562 |

The weighted digit changes sum to exactly zero, as a Farkas certificate must.

Here is what the three repdigit rows are doing. In base 6 with blocks of length L = 1, N = 6 − 1 = 5, so ×2 acts on the single digits 1–4 mod 5:

- 4 → 3 (since 2·4 = 8 = 1·5 + 3, so q = 1, s = 3);
- 3 → 1 (2·3 = 6 = 1·5 + 1);
- 1 → 2 (no carry);
- 2 → 4 (no carry).

Plug b = 4 into the wrap: 2·R_m(4) = 1·6^m + R_m(3) − 1, which in digits is **1 333…33 2**. Halving it gives 444…4. That is exactly row 4. Rows 5 and 6 are the same cycle one step along. Every W from 1 to 12 shows the same skeleton: 3 repdigit seeds walking one ×2^W cycle mod 5, plus 3 short generic seeds whose only job is to pay for the O(1) edge digits. That's why the certificate size never grows with W. The general-W template was the cycle itself.

**P0.2 Build 298's 3x+1 K1L certificates.** These have 7 seeds. The repdigit part is the same wrap cycle, and the cell-count part is killed by seeds of the shape 2^W·u − 1. Exactly, T^W(2^W·u − 1) = 3^W·u − 1 (checked in `raw/CYC.txt`, identity iii), so the number grows by a factor (3/2)^W and gains cells. That is the "drain" that makes any λ > 0 lose.

**P0.3 Identities, exactly (`raw/CYC.txt`).** On 3000 random cases (W ≤ 20, L ≤ 12, m ≤ 9, any b):
- (i) the wrap identity holds;
- (ii) ⌊(2^W R_m(b) + q)/2^W⌋ = R_m(b), with digits [q][R_m(s)];
- (iii) T^W(2^W u − 1) = 3^W u − 1.

All three are exact. The window counts of R_m(b) are m times the cyclic counts of b, plus a boundary error that does **not** depend on m: at most 0 / 3 / 6 windows for r = 1 / 2 / 3. And ×2^W permutes [1, N − 1] because N = 6^L − 1 is odd.

---

## E1a. The theorem

**Setup.** The base-6 board writes x in digits. A window potential of radius r is Ψ(x) = Σ_k w_k·#(window k in x), summed over nonzero length-r digit strings k, with the edges padded by zeros so that every digit sits in r windows. A potential certifies a machine f at step W if Ψ(f^W(y)) ≤ Ψ(y) − ε for every large y, with some ε > 0.

**Hypothesis on the machine.** For every large x, the seed y = 2^W·x is legal and f^W(y) = x. On the wire, 3x+1, B₃,₂, B₃, 5x+1, B₅ and B₅,₃ this holds: every intermediate value is even, and every one of these machines halves even numbers.

**Proof.**

1. **Seeds.** Take any block b of length L, N = 6^L − 1, and 2^W·b = qN + s. The seed y = 2^W·R_m(b) is legal and lands on R_m(b). By the wrap identity, y is [q] followed by R_m(s) − q.
2. **Count the windows.** #(k in R_m(b)) = m·cyc_k(b) + O(1), and #(k in y) = m·cyc_k(s) + O(1), where cyc_k counts windows cyclically around the block. The O(1) depends on b, s, q, W, but not on m.
3. **Let m grow.** The certificate demands m·(Ψ_cyc(b) − Ψ_cyc(s)) + O(1) ≤ −ε for every m. So **Ψ_cyc(b) ≤ Ψ_cyc(2^W b mod N)**.
4. **Close the cycle.** ×2^W permutes the nonzero residues mod N, so b, 2^W b, 4^W b, … returns to b. Adding the inequalities around the cycle gives 0 ≤ 0, so each one is an equality: **Ψ_cyc is ×2^W-invariant on blocks of every length**.
5. **Pad.** Take any integer x and choose L bigger than its digit count plus W plus r. Then 2^W·x < N, so q = 0 and s = 2^W x, and the block is just x with leading zeros. Its cyclic window count is exactly the zero-padded count of x. So **Ψ(2^W x) = Ψ(x) for every positive integer x**.
6. **Contradiction.** The seed 2^W x ↦ x needs Ψ(x) ≤ Ψ(2^W x) − ε = Ψ(x) − ε. That's impossible. ∎

**What's actually going on.** Step 4 is where the carries do their work. A cycle of ×2^W mod N always contains blocks that throw a carry, and the wrap identity is what lets a carried block still count as "m copies". Without the wrap you only get the multiplicative moves, and those are the moves v₂ − v₃ can dodge. With it, the board sees that ×2^W is just a reshuffle of residues, so any window count must be blind to it. A potential that's blind to ×2^W can't pay for dividing by 2^W.

**With a cell count (K_rL).** Steps 1–4 still go through, because the number of cells changes by a bounded amount that doesn't grow with m. So Ψ_cyc is ×2^W-invariant, and step 5 gives Ψ(2^W x) = Ψ(x). Now the seed 2^W x ↦ x only asks λ·(cells lost) ≥ ε. That's pure size.

To say the window part contributes *nothing* on other moves, I need invariance ⇒ Ψ ≡ 0 up to weights that cancel on every integer. That's a linear-algebra statement per (r, W). `raw/RANK.txt` checks it:

| radius | window weights | rank on integers (the rest telescope to 0) | invariance forces Ψ ≡ 0 for |
|---|---|---|---|
| 1 | 5 | 5 | every W ≤ 40 |
| 2 | 35 | 30 | every W ≤ 40 |
| 3 | 215 | 180 | every W ≤ 16 |

Invariance under ×2^W and ×3^W together gives the same ranks. **Status: COMPUTER-ASSISTED for those (r, W); all W OPEN.** I'd bet on it, because ×2^W has long orbits on every residue ring, but I haven't proved it.

**Then λ·D₆ itself:**

| Machine | λ·D₆ at window W | Why | Status |
|---|---|---|---|
| 3x+1 | dead, every W | 6ᴺ − 1 = 2^W u − 1 runs to 3^W u − 1, gaining about W·log₆(3/2) cells | PROVED |
| B₃,₂ | dead, every W | seeds 2^a − 5 ride the −5 ghost for about a/3 returns, growing by 9/8 each time | PROVED |
| wire | valid for W ≥ 3 | 2³ = 8 > 6, so three halvings always remove at least one base-6 cell | PROVED |
| B₃ control | valid for W ≥ 6 | net shrink per return beats one cell per W = 6 window | MEASURED (sampling, 0 violations) |

---

## E1b. LP run-outs (`raw/E1b_*.txt`, `.json`; `scripts/runlp312.py`, `scripts/runlp312b.py`)

This is Build 298's engine, pushed further. For W > 14 the seed pool's dense range is capped at 60,000 random seeds, since the full range would be millions of rows. The structured seeds are always kept, and capping only narrows the pool. The b-variant adds the theorem's own seeds: 2^W·R_m(b) for L ≤ 3, m ≤ 8, and 2^a − c, 3·2^a − c, 4·9^k − 9.

| Machine | Family | W | Result | Certificate |
|---|---|---|---|---|
| 3x+1 | K2L | 13–20 | **DEAD** in 0 rounds each | 32 seeds, exact, re-verified |
| B₃,₂ | K2L | 13–14 | **DEAD** | 32 seeds, exact, re-verified |
| B₃,₂ | K2L | 15–20, old pool | "survives on hunted samples", ε* = 0.010–1.009 | — |
| B₃,₂ | K2L | 13–20, theorem seeds added | **DEAD** in 0 rounds each | 32 seeds, exact, re-verified; 5–13 wrap seeds + 11–19 drain seeds in each |
| 3x+1 | K3L | 1–6 | **DEAD** | 181–182 seeds, exact, re-verified |

The B₃,₂ false survival is the most useful thing in this table. Without the wrap seeds, the LP found a potential that beat every seed it had. Once the theorem told it where to look, it died in zero rounds at every W. That's a direct check that the theorem is pointing at the right seeds, and a warning that a "survivor" from a capped pool means very little.

---

## Lethal-control gauntlet

A no-go that also killed a valid potential would be broken. So the controls must survive, and they do.

| Control | Prediction | Result |
|---|---|---|
| **Halving wire** | pure K2 dies (theorem); K2L survives (λ·D₆ is valid) | K2 **DEAD** W = 3–6 (31-seed certificates); K2L **survives** W = 3–6 with ε* = 1–2, even with every theorem seed in the pool |
| **B₃** (positive control) | pure dies; K2L survives at W ≥ 6 | K2L **survives** W = 6–9 (ε* = 0.22, then 1.0) with theorem seeds |
| **5x+1, B₅, B₅,₃** | pure dies (they halve evens), as it should on a machine with diverging orbits | consistent; the theorem never asks for convergence |
| **Negative cycles / rational ghosts** | outside the board (negative or non-integer), no prediction | the proof only uses positive seeds 2^W x |
| **Base 4 / base 5 boards** | the wrap needs gcd(2, B^L − 1) = 1: true for base 4 and base 6, false for base 5 (5^L − 1 is even) | base 4: the same proof runs. Base 5: step 4 breaks, because ×2^W is not a permutation mod 5^L − 1, so the theorem as written doesn't cover base 5. That's an honest edge, not a contradiction |

---

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Wrap identity 2^W R_m(b) = q·6^(Lm) + R_m(s) − q | PROVED | A |
| Pure window potentials dead at every W and every radius on halving machines | PROVED | A (meta no-go) |
| Ψ_cyc invariance for K_rL; K_rL ⇒ λ·D₆ + (invariant part) | PROVED | A |
| Invariance ⇒ Ψ ≡ 0 for r = 1, 2 (W ≤ 40) and r = 3 (W ≤ 16) | COMPUTER-ASSISTED | D |
| Invariance ⇒ Ψ ≡ 0 for all W | OPEN | — |
| λ·D₆ dead on 3x+1 and B₃,₂ | PROVED | B (size) |
| λ·D₆ valid on the wire (W ≥ 3) | PROVED | B (size) |
| λ·D₆ valid on B₃ (W ≥ 6) | MEASURED | B |
| K2L dead W ≤ 20 on 3x+1 and B₃,₂; K3L dead W ≤ 6 | COMPUTER-ASSISTED | D |
| Decode of 298's certificates as wrap cycles | PROVED (reading) | A |
| v₂ − v₃ blindness: it's not a block sum, so it was never in the way | PROVED | A |
| Empty cell | still empty | — |

**Why this doesn't touch the empty cell.** The theorem shuts the last base-6 "local energy" door: any digit-window bookkeeping is blind to ×2^W, so all it can do is count cells, and counting cells is log y. That's the same place Builds 292, 298 and 299 kept landing: the only potential left reads size, and proving size works is the post-seam statement.

## E2. Campaign document

`harness294/MASTER_BRIEF_278_312.md` is written from the 310 brief, plus rows for 311 and 312. The changes:
- weight ≥ 16 and co-weight ≤ D − 8;
- the cell-block row now carries this theorem;
- barrier items 37 (the coset lens off the leash) and 38 (the carry wrap);
- the Audit tally and the folder index (311, 312).

`python3 -I blindspot_harness.py --selftest` prints **SELFTEST PASSED**. It ran from a /tmp copy because the mount refuses exec.

## Files

- `scripts/p0_312.py`: P0 decode → `raw/P0_decode298.txt`
- `scripts/carrymix312.py`: modes CYC (`raw/CYC.txt`) and RANK (`raw/RANK.txt`)
- `scripts/runlp312.py`: LP run-outs with the capped pool → `raw/E1b_tx1_K2L*.txt`, `raw/E1b_b32_K2L*.txt`, `raw/E1b_tx1_K3L.txt`
- `scripts/runlp312b.py`: the same with theorem seeds → `raw/E1b_b32_K2L_thm*.txt`, controls `raw/E1b_ctrl_*.txt`
