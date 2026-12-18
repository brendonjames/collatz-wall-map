# Build 511: Lock 5a. Your all-s coupled run floor is a theorem, and it's exact at s = 0. Every fixed number of switches now costs exponentially many bits, so the s ≤ 17 wall is gone. The anti-periodic-shadow theorem is a theorem too: one multiply by (9^p − 8^p) and a sign. It holds on all 34,764 periodic windows of the record words, and on B32P the same number T is exactly 0 forever. The rebalanced join reaches K = 62. The hull census to b ≤ 999 turns up 30 eternal rationals, every one of them inside [−9, −5] and eventually periodic

Folder: `hullseries511/` (`scripts/`, `raw/`, this file). The relay is B₃,₂ in the y-chart:

- letter L: y ≡ 3 mod 8 ↦ (9y + 5)/8;
- letter L′: y ≡ 7 mod 8 ↦ (9y + 9)/8;
- a step is free when y ≡ 3 mod 4.

The switch word is ε_t = 1 when step t is an L′ step. The lethal control is B32P, (+5, −7), whose L′ letter has the positive fixed point 7.

**Read-only deps used:** `hypercarry510/` (the series picture and the hull question), `cubemitm508/` (its join engine, compiled unchanged into `/tmp`, and the record ladder K = 20..60), `freecarry447/` (the s ≤ 17 bound this build replaces; context only), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `hullseries511/` was written. C went into `/tmp`, and Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/switchmin511.c` | Exact s-switch minima. It walks all 2^(K−1) cube corners for K = 2..28 in reflected-binary order. It reads each corner's own K-th letter off bit 3K − 1 of the running sum (the carry identity from Build 510), so every full K-letter word gets its least integer. |
| `scripts/p0_511.py` | P0(a): the floor against the exact minima, plus a brute-force cross-check and the B32P control. P0(b): the shadow theorem replayed on every record (`raw/P0.txt`, `raw/P0.json`). |
| `scripts/e1_mitm511.py` | E1 engine push. It drives Build 508's join with a rebalanced split (stored list 2^28 instead of 2^26) and a tight window 2^(2K+5). Every hit is re-checked in Python big integers. |
| `scripts/e1_511.py` | E1 word statistics for the records K = 20..62 (`raw/E1.txt`, `raw/E1.json`). |
| `scripts/e2_511.py` | E2 rational hull census (`raw/E2.txt`, `raw/E2.json`). |
| `scripts/verify511.py` | `raw/verify.txt`. |

---

## The short version

### 1. P0(a): the all-s coupled run floor (PROVED, then checked against exact minima)

You wanted to stop doing the runs one at a time and couple all s + 1 of them in a single inequality chain. That works, and the chain closes up into a clean geometric recursion.

**The two facts it stands on (both PROVED, both re-checked on 3,000 random starts in the verifier):**

1. *The run law.* Inside a one-letter run of length l on offset e (5 for L, 9 for L′) that starts at y_t, put X = y_t + e. Each L step does X ↦ 9X/8, and so does each L′ step, because (9y + 9)/8 + 9 = 9(y + 9)/8. Staying on the letter for l steps needs 8^l | X. If the run is followed by another *free* step on the other letter, you also get one more factor of 4. So:
   - X = 4·8^l·u with u odd, for every run that isn't the last one in the window;
   - 8^l | X, for the last run, which the window cuts off.
2. *The size sandwich.* y_(t+1) + 9 = (9y_t + e + 72)/8 ≤ (9/8)(y_t + 9), since e ≤ 9. So y_t + e ≤ (9/8)^t·(y_0 + 9).

**The chain.** Write Y = log₂(y_0 + 9), α = log₂(9/8), λ = 1 + α/3, and Z = Y − 2. Run r starts at time t_r and has length l_r, and the lengths add up to K. Since X > 0 (this is where positivity enters), fact 1 and fact 2 give 3l_r + 2 ≤ α·t_r + Y. That turns into

> t_(r+1) + Z/α ≤ λ·(t_r + Z/α)  (for every run but the last),

and the last run picks up an extra 2/3. Start from t_0 = 0 and multiply up:

> **log₂(y_0 + 9) ≥ 2 + α·(K − 2/3) / (λ^(s+1) − 1),  λ = 1 + α/3.**

That's your formula on the nose. The only change is K − 2/3 in place of K, because the run at the end of the window only owes 8^l, not 4·8^l. (For an eternal run, every run is followed by another free step, and you get your exact K.)

**What it buys.** The slope per step is α/(λ^(s+1) − 1), and it's positive for every s:

| switches s | 0 | 1 | 2 | 5 | 10 | **17** | 18 | 25 | 40 |
|---|---|---|---|---|---|---|---|---|---|
| guaranteed bits per free step | 3.000 | 1.459 | 0.945 | 0.434 | 0.204 | **0.100** | 0.092 | 0.053 | 0.020 |

- **Every fixed s:** m_K(≤ s switches) ≥ 2^(c_s·K) − 9, with c_s > 0. There's nothing special about 17 any more. The slope halves roughly every 8 switches, and it never reaches zero.
- **Unbounded switching, still super-polynomial:** let s(K) ≤ (1 − η)·ln K / ln λ. Then λ^(s+1) ≤ λ·K^(1−η), and log₂(y_0 + 9) ≥ (α/λ)·K^η roughly. For example, η = ½ at K = 10⁹ with up to 188 switches still forces 5,106 bits.
- **s = 0 is exactly tight.** The cheapest switch-free run is all-L′ from y = 8^K − 9, so y + 9 = 8^K. The floor says y + 9 ≥ 8^K. That's equality, at every K = 2..28.

**Against the exact minima (COMPUTER-ASSISTED, 0 violations).** `switchmin511` produces m_K(exactly s switches) for every K ≤ 28 and every s. It agrees with brute force over every y < 2^18 (K ≤ 6), and every minimum it returns was replayed. The floor holds on all 399 (K, s) pairs with s ≤ 24. The slack, in bits, grows with K (`raw/P0.txt` has the full grid):

| K = 28, s | 0 | 1 | 2 | 3 | 5 | 8 | 12 | 17 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| log₂(m_K(≤ s) + 9) − floor | 0.00 | 37.6 | 46.3 | 50.5 | 52.5 | 51.2 | 51.6 | 49.9 | 51.1 |

Here's how to read it. The floor is perfect when nothing switches, and it gets loose fast once things do. At s ≥ 3 the true cost sits 40 to 50 bits above it at K = 28. The floor treats each run's leftover factor u as if it could be 1, but the records pay for those u's at about 2 bits per step (the 2.0 slope from Build 508). So the floor is the right *shape* for a theorem: it's exponential for every fixed s. It just isn't the right *constant*.

**Lethal control (B32P): m_K(0 switches) = 7 at every K = 2..28.** The floor would demand 7 + 9 ≥ 8^K. The proof breaks at exactly one spot: X = y + e₇ = 7 − 7 = 0, so "4·8^l divides X" says nothing at all. Positivity of y + e is the whole engine.

### 2. P0(b): the anti-periodic-shadow theorem (PROVED, 0 violations on 34,764 windows)

Here's your multiply-through, written out. Put Φ(ε) = Σ ε_t (8/9)^t, and let Φ_(<M) be the first M terms. A positive start y_0 sits at Φ = −N 2-adically, with N = 9(y_0 + 5)/4 > 0. If y_0 free-runs F steps, then

> Φ_(<M) + N ≡ 0 mod 8^M  for every M ≤ F − 1.

(The verifier replays this on every record word, 1,793 congruences.)

Now suppose the word is p-periodic, with block w, on the window [K₀, K₀ + mp). The window is a geometric sum, so multiply by 1 − (8/9)^p = (9^p − 8^p)/9^p. The tail of the window collapses to a term (8/9)^(K₀+mp)·W, and that vanishes mod 8^(K₀+mp). Clear the denominators and you get one integer:

> **T = (P_(K₀) + N·9^(K₀−1))·(9^p − 8^p) + 8^(K₀)·W ≡ 0 mod 8^(K₀ + mp),**

with P_(K₀) = Σ_(t<K₀) ε_t 8^t 9^(K₀−1−t) and W = Σ_(i<p) w_i 8^i 9^(p−1−i). On B₃,₂ with y_0 ≥ 1, every term is ≥ 0 and N > 0, so T > 0. Also P_(K₀) < 9^(K₀) and W < 9^p − 8^p, so T < 9^(K₀+p)·(N + 9). A positive multiple of 8^(K₀+l) has to be at least 8^(K₀+l), which gives

> **8^(K₀+l) < 9^(K₀+p)·(N + 9), i.e. l < 0.0566·K₀ + 1.0566·p + log₂(N + 9)/3.**

Those are your constants. Here's what it says in plain words. **A positive run can't shadow any periodic word for long.** The allowance grows by only 0.057 extra steps per step of depth, plus about one period, plus a third of the bit-size of the start. With K₀ fixed and l → ∞ it rules out eventually periodic words outright. That's the periodic-word theorem from Builds 447/510 again, but now with an explicit length.

- **On the records (COMPUTER-ASSISTED):** every (K₀, p, maximal m) window of every record word K = 1..60 satisfies T ≡ 0 mod 8^(K₀+l), 0 < T < 9^(K₀+p)(N + 9), and the length bound. That's 34,764 windows and 0 violations. The tightest one uses 84% of its allowance: m₂₂'s word starts with a 6-letter block repeated three times (l = 18 against a bound of 21.4).
- **Lethal control (B32P):** there the normalization is Φ = 3(x + 5)/4, so the ghost 7 sits at Φ = +9, which means N = −9 < 0. Then T = 0 *exactly*, at every K₀ < 40 and p = 1, 2, 3. The divisibility "8^(K₀+l) | T" becomes empty, and 7 shadows the one-letter word L′ forever. **The sign of N is the whole theorem.** It's the same positivity that drives P0(a), seen in the series coordinates.

### 3. E1: the record words look like coin flips, and the join reaches K = 61

**Word complexity (MEASURED, records K = 20..62).** p(L) is the number of distinct length-L factors of m_K's K-letter free word. Here's the mean z-score against 400 fair-coin words of the same length:

| L | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| z (records vs coins) | +0.00 | +0.03 | −0.03 | −0.00 | −0.12 | −0.25 | −0.32 | −0.48 |

- Up to L = 4 the records are indistinguishable from coins. At L = 5..8 they run slightly *poorer* (z −0.1 to −0.5). That's the occasional long run, and the K = 22 record with its repeated 6-letter block (its p(L) flatlines at 8).
- **32/43 records still reach ≥ 90% of the maximum possible p(8).** A low-complexity word of the automatic or substitution type would sit near c·L, and nothing does.
- Letter balance is 0.527 L′. The run-length ratios go 0.46, 0.46, 0.56, 0.39 (fair coin: 0.50).
- **The largest periodic-shadow ratio is (l − p)/K = 0.545,** at K = 22. Everywhere else it's ≤ 0.30, and from K ≥ 54 on it's ≤ 0.19. For a record, log₂ N ≈ 2K, so the P0(b) bound lets l − p reach about (0.057 + 2/3)·K ≈ 0.72·K. The records stay well inside that.

Reading it: **there's no word-level structure to exploit.** The minimizers don't drift towards periodic or low-complexity patterns. They look like fair coins whose only bias is a slight taste for runs. So any proof of the hull lemma has to work against an essentially arbitrary word, which is exactly the form P0(a) and P0(b) take.

**Engine push to K = 61 (COMPUTER-ASSISTED, exact).** The join's cost is the streamed low half, which is 2^(K−1−Hh) sums. 508 capped the stored list at 2^26 (1.6 GB). With 15 GB here, Hh = 28 fits: 3.2 GB of keys plus the radix-sort scratch. That cuts the stream by 4×. Tightening the target window doesn't help, because candidates were already about 2 per K. Regression: m₅₆ is reproduced exactly.

> **m₆₁ = 5,122,056,372,146,909,755,252,812,384,025,269,783 ≈ 2^121.95** (log₂ m/K = 1.999). Join time 439 s (466 s wall, partly overlapped with Build 512's tree runs). It free-runs exactly 61 steps. It's the third-lowest corner of F₆₀ from 508's table (r₍₃₎ of K = 60), which is a nice consistency check between the two runs.

> **m₆₂ = 7,995,474,003,067,681,779,651,750,205,920,293,111 ≈ 2^122.59** (log₂ m/K = 1.977). Join time 886 s (915 s wall). It's m₆₁'s second-lowest corner from the K = 61 run, and it free-runs exactly 62 steps.

So **every positive y < m₆₃ coasts at most 62 free steps**, and the ladder fit stays on slope 2.00. Against your 15-minute window: K = 61 fits easily (7.8 minutes), and K = 62 lands just over (15.3 minutes). The rebalanced split buys exactly one rung per 15 minutes. K = 63 would need a 2^29 list (about 13 GB with sort scratch) or a true three-list split.

### 4. E2: the rational hull census to odd b ≤ 999 (COMPUTER-ASSISTED, exact)

The denominator never changes along a run: x = A/b goes to (9A + e·b)/8 over b. So for each odd b the candidates come out of the same lifting as the Build 510 certifier. The classes of A mod 8^m whose first m steps are free number exactly 2^m, with two digits per lift, and 8^m is bigger than the whole range |A| ≤ 50,000·b. Each candidate then runs in exact integers. In all, 83,717 reduced rationals on B₃,₂ and 83,373 on B32P had their first m steps checked and were run out.

**B₃,₂: exactly 30 rationals survive 60 free steps, and all 30 lie in [−9, −5] and are eventually periodic** (each replayed 300 more steps):

| period | preperiod | count | examples |
|---|---|---|---|
| 1 | 0 | 2 | −5, −9 (the two ghosts) |
| 1 | 1, 2, 3 | 2, 4, 8 | −77/9, −49/9; −437/81, …; −3901/729, … |
| 2 | 0 | 2 | −117/17, −121/17 |
| 2 | 1 | 2 | −1021/153, −1121/153 |
| 3 | 0 | 6 | −1341/217, −1373/217, … (9³ − 8³ = 217) |
| 4 | 0 | 4 | −1013/145, … (145 divides 9⁴ − 8⁴ = 2465) |

- **Every purely periodic survivor of period p has denominator dividing 9^p − 8^p.** That's forced: the p-step map is x ↦ (9^p·x + C)/8^p, so its fixed point is −C/(9^p − 8^p). The preperiodic ones carry extra 3s (9, 81, 729, 153 = 9·17): one backward step multiplies the denominator by 9.
- **The longest free run of any rational outside the hull is 16 steps** (−20,209,751/427). Build 510's b ≤ 17 census had 8. The longest outsider run grows slowly with the box, like a long-but-finite free run of a big integer, and none comes close to 60.

**B32P (lethal control):** 44 survivors, all in its hull [−5, 7] and all eventually periodic, with the same denominator law. Among them is **the positive ghost 7**, plus positive periodic points like 11/17 and 139/145. The hull lemma holds there too. It just doesn't help, because B32P's hull contains positive numbers.

---

## Status ledger

| claim | tag |
|---|---|
| Run law: y_t + e = 4·8^l·u (u odd) for non-final runs, 8^l \| y_t + e for the final run; y_t + 9 ≤ (9/8)^t (y_0 + 9) | PROVED; re-checked on 3,000 random starts |
| All-s coupled run floor log₂(y_0 + 9) ≥ 2 + α(K − 2/3)/((1 + α/3)^(s+1) − 1) | PROVED |
| m_K(≤ s) ≥ 2^(c_s K) − 9 for every fixed s, c_s > 0; super-polynomial for s ≤ (1 − η) ln K / ln(1 + α/3) | PROVED (corollary) |
| s = 0 exact: m_K(0 switches) = 8^K − 9, floor tight | PROVED; checked K = 2..28 |
| Floor vs exact m_K(≤ s), K ≤ 28, s ≤ 24 | COMPUTER-ASSISTED, 0 violations / 399 |
| B32P breaks the floor at X = 7 − 7 = 0 (m_K(0) = 7) | PROVED + checked |
| Φ_(<M) + N ≡ 0 mod 8^M for M ≤ F − 1 | PROVED; 1,793 record congruences |
| Anti-periodic-shadow theorem: 8^(K₀+l) < 9^(K₀+p)(N + 9) for any p-periodic window, l = mp | PROVED |
| 34,764 record windows K = 1..60, 0 violations; tightest 84% of the bound | COMPUTER-ASSISTED |
| B32P: N = −9, T = 0 exactly, infinite shadow | PROVED + checked |
| Record words have fair-coin subword complexity to L = 4, slightly low at L = 5..8 | MEASURED |
| m₆₁ = 5,122,056,372,146,909,755,252,812,384,025,269,783 and m₆₂ = 7,995,474,003,067,681,779,651,750,205,920,293,111 (join, Hh = 28); every y < m₆₃ coasts ≤ 62 | COMPUTER-ASSISTED |
| Hull census b odd ≤ 999, \|x\| ≤ 50,000: every 60-step survivor is in the hull and eventually periodic (30 on B₃,₂, 44 on B32P) | COMPUTER-ASSISTED, exact |
| Periodic points have denominator dividing 9^p − 8^p | PROVED + checked |
| Hull lemma (every eternal rational lies in the hull) | OPEN |
| A proved floor m_K ≥ 2^(cK) with no limit on switches | OPEN |

---

## Where it breaks, and the next welds

- **Both theorems run on the same single fuel: positivity of X = y + e (P0(a)) and of N (P0(b)).** B32P kills each one at exactly that spot. That's good news, because the lethal control is failing for the right reason. It also says what's missing. Neither argument uses the 2-adic *fairness* of the gates (0.2500 per stage, Build 510). Each one charges for runs and periods. The records have neither. They switch 0.5 times per step with no periodic structure, so s ~ K/2 and the floor's slope has decayed to nothing.
- **The weld to try next: couple the two theorems.** P0(a) bounds a word with few switches. P0(b) bounds a word that's locally periodic. A word with many switches and no periodicity has high subword complexity, and E1 says the records sit right there. The missing third piece is a bound on "how many distinct length-L blocks can the 2-adic congruence Φ_(<M) + N ≡ 0 mod 8^M afford". That's a counting statement about the cube F_M, and the fair-gate data says the answer is 4^(−1) per step.
- **The hull census is now a clean picture:** every eternal rational is a periodic point with denominator dividing 9^p − 8^p, or one of its 3-power backward images. The hull lemma is equivalent to "no other rational ever free-runs forever", and nothing in b ≤ 999 even gets past 16 steps.
- **Engine:** both new rungs are in `raw/E1_ladder_K61_62.txt` (the console log is `raw/E1_console.txt`), and both were re-checked by the big-integer replay. The next rung costs another doubling.
