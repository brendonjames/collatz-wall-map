# Build 323: Every ×2^W-invariant base-6 window sum is zero, at every radius and every W

**Folder:** `invariance323/`
- `scripts/invariance323.py`: standard library only. Modes: `P0`, `PAIRS`, `LEMMAC`, `REPLAY`, `CTRL`, `RANK`, `ALL`;
- `raw/`: `P0.txt`, `E1_pairs.txt`, `LEMMAC.txt`, `REPLAY.txt`, `CTRL.txt`, `RANK.txt`.

I synced from disk first: `carrymix312/build312.md` (the carry-wrap theorem, Step 5, the RANK table), `base6_291/build291.md` (the carry-free ×2 and ×3 rules) and `xray322/build322.md`.

---

## Headline

1. **Build 312's last open step is closed, for every radius r ≥ 1 and every window W ≥ 1 (PROVED).** If a base-6 window sum Ψ satisfies Ψ(2^W x) = Ψ(x) for every positive integer x, then Ψ(x) = 0 for every positive integer x. So the window weights sit in the telescoping kernel.
2. **Corollary (PROVED, every r, every W).** Every window-plus-length potential K_rL = λ·D₆ + Ψ collapses to λ·D₆ on the integers. λ·D₆ was already PROVED dead on 3x+1 and B₃,₂ (312). So **every K_rL is dead on 3x+1 and B₃,₂ at every radius and every W**. That turns Build 312's COMPUTER-ASSISTED table into a theorem and ends the base-6 potential program.
3. **The proof is one page, and it runs on your hunch, re-aimed.** The brief's instinct was right: ×2^W invariance automatically gives ×3^W invariance, and the incommensurability of 2 and 3 is what kills Ψ.
   - The weapon turns out not to be 3-adic surjectivity, though. It is a **near-collision of powers**: 2^M sits just above 3^{M′}.
   - That makes Ψ periodic with period Δ = 2^M − 3^{M′} on a long stretch of integers.
   - Base-6 gap additivity then forces a periodic, additive function on ℤ/Δ to vanish.
4. **The base-4 control behaves exactly as you predicted, and it pins the mechanism down.**
   - In base 4 at even W, ×2^W appends zero digits, so **every** window sum is invariant: constraint rank 0 at r = 1, 2, 3.
   - At odd W, binary weight survives, and so do 4 independent invariants at r = 2.
   - The proof dies in base 4 at exactly one line: no power of 2 sits close above another power of 2.
5. **The proof never uses that ×2 is carry-free in base 6.** It only uses three things: shifting by a whole cell does nothing, blocks separated by r − 1 zeros add, and log 2/log 3 is irrational. So the same theorem holds in **every base 2q with q odd ≥ 3** (10, 14, 18, …), and rank checks in bases 10 and 14 agree. **Base 5 is not covered.** There, ×2 invariance can't be traded for a complementary factor. Ranks are full there too for small (r, W), but all W is OPEN.

---

## P0. Premise checks

### P0.1 The base-4 control (`raw/P0.txt`, PROVED + checked)

| Base 4 | What ×2^W does | Constraint rank / dimension | Invariants that survive |
|---|---|---|---|
| W = 2 (×4) | appends one 0 digit | **0** / 3, 15, 63 (r = 1, 2, 3) | **every** window sum. Random integer weights: 0 failures on 20,000 x |
| W odd (×2 then whole-cell shifts) | shifts the binary layer by one bit | 2/3 (r = 1), 8/12 (r = 2), for W = 1, 3, 5 | 1 at r = 1 (binary weight: 0 failures on 200,000 x), 4 at r = 2 |
| bases 8, 16, W = 1, r = 1 | same | 6/7, 14/15 | binary weight |

**Verdict: your catch is right.** Any proof of "invariant ⇒ zero" has to use that 2 and 6 are incommensurable, because in a base that is a power of 2 the statement is false. The proof below uses it at exactly one point: Step 3 needs a power of 2 just above a power of 3.

### P0.2 What Build 312 actually imposed, and how few block lengths it takes (`raw/P0.txt`)

- **Integer vs cyclic.** Build 312's Steps 1–4 prove cyclic invariance, Ψ_cyc(2^W b mod 6^L − 1) = Ψ_cyc(b), and Step 5 turns that into integer invariance, Ψ(2^W x) = Ψ(x) for all x ≥ 1. `RANK.txt` in 312 imposed the **integer** form. The theorem below needs only the integer form.
- **Free ×3^W.** Ψ(3^W x) = Ψ(2^W · 3^W x) = Ψ(6^W x) = Ψ(x). Adding the ×3^W rows never raises the rank, which confirms they are implied.
- **How few equations it takes:**

| r | W | integer x needed for full rank | cyclic blocks: smallest L reaching full rank |
|---|---|---|---|
| 1 | 4 | 5 | L = 2 |
| 1 | 12 | 5 | L = 3 |
| 2 | 4 | 49 | L = 3 |
| 2 | 12 | 35 | L = 3 |
| 3 | 4 | 215 | L = 4 |
| 3 | 12 | 215 | L = 4 |

Full rank means 5, 30 or 180, which is 6^r − 6^(r−1), the dimension of window weights modulo telescoping.

### P0.3 The brief's own proof sketch

These relations are all correct, and the verifier checks the ones the final proof uses:
- the cold-zero additivity Ψ(6^M x + y) = Ψ(x) + Ψ(y);
- the CRT reading of 2^{aW} mod 6^K;
- the relation Ψ(x) + Ψ(y) = Ψ(z₀) whenever 3^M x + y = 2^{aW} z₀.

**But they don't close on their own.** Each such relation brings in one new integer whose Ψ is unknown (the x = (2^{aW} z₀ − y)/3^M). Chaining them only trades one unknown for another. What closes the loop is turning the relation sideways. Instead of solving for x, put **the same small m** on both sides of a near-collision 2^M ≈ 3^{M′}. Then the unknown is m itself, and the relation says Ψ(m) = Ψ(m + Δ).

---

## E1. The theorem and its proof

**Setting.** Write x in base 6, padded with zeros on both sides. For a window length r ≥ 1 (Build 312's "radius r") and real weights w on length-r digit strings with w(0^r) = 0, let Ψ(x) = Σ_j w(window starting at j). Ψ(0) = 0.

**Theorem E1.1 (PROVED, every r ≥ 1, every W ≥ 1).** If Ψ(2^W x) = Ψ(x) for every integer x ≥ 1, then Ψ(x) = 0 for every integer x ≥ 0.

**Two facts that hold for every window sum (no hypothesis).**
- **(F1) Shift:** Ψ(6x) = Ψ(x). Multiplying by 6 slides the digit string, and the padding absorbs it.
- **(F2) Gap additivity:** if 0 ≤ z < 6^(K−r+1), then Ψ(6^K y + z) = Ψ(y) + Ψ(z).
  - *Why:* the digits at positions K − r + 1, …, K − 1 are zeros (r − 1 of them). A window of length r can't touch both a digit at position ≥ K and one at position ≤ K − r. So every nonzero window sees only one block, and the windows that see only zeros cost w(0^r) = 0.
  - Checked on 3000 random (w, y, z, K) with 0 failures. The margin is sharp: with one zero fewer, a shared window appears (`raw/CTRL.txt`).

**Step 1 (free ×3^W).** Ψ(3^W x) = Ψ(2^W·3^W x) = Ψ(6^W x) = Ψ(x). So Ψ is unchanged by ×2^M and by ×3^M whenever W | M.

**Step 2 (power-of-2 and power-of-3 additivity).** Let W | M. Then:
- (A) Ψ(2^M x + m) = Ψ(x) + Ψ(m) whenever m < 2^M / 6^(r−1);
- (A′) Ψ(3^M x + m) = Ψ(x) + Ψ(m) whenever m < 3^M / 6^(r−1).

*Proof of (A).* Ψ(2^M x + m) = Ψ(3^M(2^M x + m)) [Step 1] = Ψ(6^M x + 3^M m). The condition 3^M m < 6^(M−r+1) is exactly m < 2^M / 6^(r−1), so F2 applies and gives Ψ(x) + Ψ(3^M m) = Ψ(x) + Ψ(m). (A′) is the mirror image, multiplying by 2^M instead.

This is the brief's "3-adic concatenation", and it is a genuinely non-trivial statement. In base 6, 3^M + m is **not** a gap-separated number: m lands right on top of 3^M's low digits, and carries run through them. Invariance forces Ψ to behave as if they didn't.

**Step 3 (a near-collision makes Ψ periodic).** Take M = aW and M′ = bW with
$$0 \;<\; \Delta := 2^M - 3^{M'} \;\le\; \frac{3^{M'}}{6^{2r-1}}.$$
Put B := 3^{M′}/6^(r−1). For every m ≥ 0 with m + Δ < B, the number 2^M + m = 3^{M′} + (m + Δ) can be read two ways:
- by (A): Ψ(2^M + m) = Ψ(1) + Ψ(m);
- by (A′): Ψ(3^{M′} + (m+Δ)) = Ψ(1) + Ψ(m + Δ).

So **Ψ(m + Δ) = Ψ(m)**. Walking down in steps of Δ gives **Ψ(n) = Ψ(n mod Δ) for every 0 ≤ n < B**. Note also that Δ is odd and not divisible by 3.

**Step 4 (a periodic additive function on ℤ/Δ is zero).** For 0 ≤ y < Δ, the numbers 6^r y and 6^r y + 1 are below 6^r Δ ≤ B. So:
- by F2 (K = r, z = 1): Ψ(6^r y + 1) = Ψ(y) + Ψ(1);
- by F1: Ψ(y) = Ψ(6^r y).

Write ψ(ρ) = Ψ(ρ) for ρ ∈ ℤ/Δ and u = 6^r y mod Δ. Step 3 turns those two lines into **ψ(u + 1) = ψ(u) + ψ(1)**. Since 6 is invertible mod Δ, u runs over all of ℤ/Δ as y does. Summing over all u gives Δ·ψ(1) = 0, so ψ(1) = 0, so ψ(u + 1) = ψ(u) for every u, so ψ ≡ ψ(0) = 0. Hence **Ψ(n) = 0 for every n < B.**

**Step 5 (such pairs exist, as large as we like).** The condition is 0 < W(a log 2 − b log 3) ≤ log(1 + 6^(1−2r)). log 2/log 3 is irrational, because 2^a = 3^b has no solution with a, b ≥ 1. So the points a·log₃2 mod 1 come back into every short interval just above 0 infinitely often, with b → ∞. B = 3^{bW}/6^(r−1) is then unbounded, and Ψ vanishes on every [0, B). ∎

**Corollary E1.2 (PROVED, every r, every W).** In K_rL = λ·D₆ + Ψ, Build 312 Steps 1–5 force Ψ(2^W x) = Ψ(x). By E1.1, Ψ ≡ 0 on the integers, so K_rL = λ·D₆ on every integer. λ·D₆ is PROVED dead on 3x+1 (seed 6^N − 1) and on B₃,₂ (the −5 drain) (312). **So no base-6 window-plus-length potential certifies 3x+1 or B₃,₂, at any radius and any W.** It remains valid where it should be: on the wire (W ≥ 3) and on B₃ (W ≥ 6), as in 312.

**Corollary E1.3 (PROVED).** The proof uses only F1, F2, ×2^W invariance and the irrationality of log 2/log q. So the theorem holds verbatim in **every base B = 2q with q odd ≥ 3**: replace 3 by q, and Δ = 2^M − q^{M′} is coprime to B. It holds for **any** function on the integers that satisfies F1 and F2, window sum or not, with values in any group without torsion.

### What I found most interesting

Look at where the contradiction comes from. Ψ never sees the integer 2^8 + m and the integer 3^5 + (m + 13) as different. They are the same integer, read once in "binary blocks" and once in "ternary blocks". Each reading splits off a lone 1 and leaves a remainder, m in one reading and m + 13 in the other. A potential that can't tell ×2 from ×3 apart (Step 1) has to give the two remainders the same value, so it is 13-periodic. Then base-6 gap additivity says it also has to count the lone 1s, and a function on ℤ/13 that both repeats and adds is zero.

So the whole base-6 potential program dies on the same {2,3} near-misses that run through the campaign: 256 vs 243 here, and the convergent pairs of log₃2 everywhere else. Your "incommensurability" hunch is exactly the engine.

There is a nice echo in the table. The pair that does the work at r = 5 is 2^17087915 vs 3^10781274, and 10,781,274 is the Collatz loop floor from the master benchmark table. That's the same convergent of log₃2 showing up again.

### Pair table (`raw/E1_pairs.txt`)

| r | closeness needed (1 + 6^(1−2r)) | least pair at W = 1 | every W ≤ 120 covered? | largest M used |
|---|---|---|---|---|
| 1 | 1 + 1/6 | 2⁸ vs 3⁵ (Δ = 13, B = 243, 6Δ = 78) | yes; 82 of them with exact integers | 58,200 |
| 2 | 1 + 1/216 | 2⁴⁰¹ vs 3²⁵³ | yes; 5 exact | 2,967,240 |
| 3 | 1 + 6⁻⁵ | 2²²⁶¹⁹ vs 3¹⁴²⁷¹ | yes; 1 exact | 3.6·10⁷ |
| 4 | 1 + 6⁻⁷ | 2³⁰¹⁹⁹⁴ vs 3¹⁹⁰⁵³⁷ | yes | 2.1·10⁹ |
| 5 | 1 + 6⁻⁹ | 2³⁰¹⁹⁹⁴ vs 3¹⁹⁰⁵³⁷ (W = 1); 2¹⁷⁰⁸⁷⁹¹⁵ vs 3¹⁰⁷⁸¹²⁷⁴ (W ≥ 2) | yes | 7.6·10¹⁰ |
| 6 | 1 + 6⁻¹¹ | 2²⁷²⁵⁰⁰⁶⁵⁸ vs 3¹⁷¹⁹²⁸⁷⁷³ | yes | 1.3·10¹² |

**How the search works.**
- It runs over one-sided best approximations of log₂3 from above. Those are the semiconvergents, so the search is complete for "least a".
- Each pair is checked with 120-digit logarithms and an explicit margin, and with exact integers whenever aW ≤ 40,000.
- Existence for every (r, W) is PROVED (Step 5). The table only shows that the pairs are concrete. For r = 1, W = 1 there are 278 working pairs with a < 2000.

---

## Verification

| Check | Result | File |
|---|---|---|
| F1, F2 on random weights | 0 failures / 3000 | `CTRL.txt` |
| Lemma C as an exact linear system on unknowns v[0..6^r Δ): equations v[0] = 0, period Δ, v[6^r y] = v[y], v[6^r y + 1] = v[y] + v[1] | solution space {0} for every Δ coprime to 6 below 60 (r = 1) and below 14 (r = 2) | `LEMMAC.txt` |
| Ablation: drop the "+1" equations / the period | solution space grows to dimension 1 / 53, so both ingredients are needed | `LEMMAC.txt` |
| Proof replay at r = 1, W = 1: only the 2,990 invariance instances that Steps 1–3 actually use (pair 2⁸, 3⁵) | rank 5 of 5 | `REPLAY.txt` |
| Build 312's RANK table, extended | full rank for r = 1, 2, 3 at every W ≤ 80 (was W ≤ 40, 40, 16) and r = 4 (rank 1080) at every W ≤ 6 | `RANK.txt` |

---

## Lethal-control gauntlet (`raw/P0.txt`, `raw/CTRL.txt`)

| Control | What happens | Verdict |
|---|---|---|
| **Base 4, W even** | ×2^W is a whole-cell shift; every window sum is invariant (rank 0) | theorem **false**, as it must be; the proof fails at Step 3 (no 2^M just above a 2^{M′}) |
| **Base 4 / 8 / 16, W odd** | binary weight is invariant; 1 invariant at r = 1, 4 at r = 2 (base 4) | theorem false; same failure point |
| **Base 10 = 2·5, base 14 = 2·7** | full rank (9 / 90; 13 / 182) at W = 1, 2, 3, 4, 6 | theorem true; Corollary E1.3 covers both |
| **Base 5** (2 ∤ 5; ×2 has long carries; 2 not invertible mod 5^L − 1 in the cyclic picture) | full rank (4 / 20) at W ≤ 4, r ≤ 2 | COMPUTER-ASSISTED for those; all W **OPEN**: the proof needs B = 2q |
| **Halving wire, B₃** | λ·D₆ certifies them (312) | collapse to λ·D₆ is harmless there: correct |
| **3x+1, B₃,₂** | λ·D₆ dead (312) | **K_rL dead at every r, W (PROVED)** |
| **5x+1** | positive cycle 13 → 66 → 33 → 166 → 83 → 416 → 208 → 104 → 52 → 26 → 13 | no strictly decreasing potential can exist, so nothing to wrongly certify |

---

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| ×2^W-invariant base-6 window sums vanish, every r and W (E1.1) | PROVED | A (meta no-go) | — | No |
| K_rL collapses to λ·D₆, so it is dead on 3x+1 and B₃,₂ at every r and W (E1.2) | PROVED | A (meta no-go) | — | No |
| Same theorem in every base 2q, q odd ≥ 3, and for any gap-additive shift-invariant function (E1.3) | PROVED | A | — | No |
| Base-4/8/16 failure: every window sum invariant (W even), binary weight (W odd) | PROVED | control | — | No |
| Base 5 full rank, r ≤ 2, W ≤ 4 | COMPUTER-ASSISTED | D | finite window | No |
| Base 5, all W | OPEN | — | — | No |
| RANK table extended to W ≤ 80 (r ≤ 3), W ≤ 6 (r = 4) | COMPUTER-ASSISTED (now superseded by E1.1) | D | — | No |

Theorem 2 of Build 322's spec (the sublinear-potential wall) is now unconditional on the base-6 side: catalog entries 14 and 38 lose their "all W OPEN" tail.

---

## Standing benchmarks after Build 323

| Benchmark | Before | After 323 | Status |
|---|---|---|---|
| Pure base-6 window potentials | dead at every W and radius (312) | unchanged | PROVED |
| Invariance ⇒ Ψ ≡ 0 | r ≤ 2 for W ≤ 40, r = 3 for W ≤ 16 (312); all W OPEN | **every r ≥ 1, every W ≥ 1** | **PROVED** |
| K_rL = λ·D₆ + Ψ on 3x+1 and B₃,₂ | reduces to λ·D₆ where invariance ⇒ 0 (COMPUTER-ASSISTED) | **dead at every r and every W** | **PROVED** |
| Base-6 potential program | one open bolt | **closed** | PROVED |
| Same statement in other bases | — | every base 2q, q odd ≥ 3: PROVED; powers of 2: false; base 5: OPEN | mixed |
| Empty cell | still empty | still empty | — |
