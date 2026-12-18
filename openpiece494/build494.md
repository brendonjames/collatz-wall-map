# Build 494: the open count beats q/2 on 5/4, 7/4 and 9/8 (PROVED), and 5/4 and 9/8 keep every word in one piece

**Folder:** `openpiece494/`. **Read-only deps:** `resabovehalf_465/` (the point automaton, the class counter `tube465.py` used as an independent check), `widthphase439/`, `closeddrip392/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/renew494.py` | exact first-return counts to an anchored reference piece [d, d + ℓ), and the renewal certificate Σ f(k)(2/q)^k > 1 |
| `scripts/pieces494.py` | full exact enumeration of the open tube at any width. Per depth: S_open, total live length, pieces per word (max and histogram), max \|U_w\|, half-integer landings of left ends |
| `scripts/verify494.py` | 14 checks: exact certificates, reruns, the relabelling lemma, the one-piece property, agreement with 465's counter, lethal control |

## Headlines

1. **Open growth > q/2, unconditionally (PROVED + COMPUTER-ASSISTED, exact rationals).** The relabelling lemma turns "returns to a reference piece" into a renewal lower bound. The exact certificates:

   | p/q | reference | depth | certificate Σ f(k)(2/q)^k | open growth ≥ | q/2 |
   |---|---|---|---|---|---|
   | 5/4 | full cell [d, d + 1/2) | 14 | 2441/2048 = 1.1919 | **2.0656** | 2 |
   | 7/4 | full cell | 10 | 6549/512 = 12.79 | **3.3428** | 2 |
   | 9/8 | anchored [d, d + 1/16) | 13 | 16949359/16777216 = 1.0103 | **4.00616** | 4 |

   This discharges the condition 465 left open on the growth side.
2. **For p = q + 1 (5/4 and 9/8) every surviving open word's live set is a single interval, at every depth (PROVED).** So route 1's question "how many cells can one word occupy?" has the answer **one**. The bound fails for 7/4, which reaches 6 pieces, and the lethal control confirms it.
3. **Births are at most one per word per step, and right ends can never touch (PROVED for p odd, q even).** With the one-piece lemma and an "every open point has exactly q/2 children" lemma, this gives an unconditional bound:

     S_closed(n)/S_open(n) ≤ 1 + 2n/q  on 5/4 and 9/8 (PROVED).

   The ratio grows at most linearly. Finiteness needs one more input, uniform window growth (see below), so **c_closed/c_open < ∞ stays CONDITIONAL**, now on a much narrower condition.
4. **E2: at w = 5/9 on 3/2, words carry up to three pieces, not two (COMPUTER-ASSISTED to n = 30).** The mix settles at 70.7% one piece, 24.2% two and 5.1% three, which is 1.3437 pieces per word. S_open(30) = 8,972,477 reproduces 465.

## P0. The relabelling lemma and the renewal bound

**The tube.** A live offset δ moves by δ ↦ (pδ − e)/q for a letter e ∈ {0, …, q−1}. It must stay inside one of the open windows [d, d + 1/2), d ∈ ℤ. A word's live set U_w starts at [0, 1/2), and S_open(n) counts the words of length n with U_w nonempty.

**Relabelling lemma (PROVED).** Shift a whole live set by an integer D: δ ↦ δ + D. Then (p(δ + D) − e)/q = (pδ − e′)/q − k, where e′ = (e − pD) mod q and k is an integer. The windows are invariant under integer shifts, so letter e on the shifted set does exactly what letter e′ does on the unshifted set, up to a shift. Induction on length gives a bijection between the surviving words from X + D and those from X. In particular, **from any anchored piece [d, d + ℓ), the tree of surviving continuations is a relabelled copy of the tree from [0, ℓ).** `verify494.py` checks this on 9/8 with ℓ = 1/16 (d = 0..9, depth 6) and on 5/4 with full cells (d = 0..9, depth 9).

**Monotonicity (PROVED).** A bigger live set keeps every continuation a smaller one keeps.

**The renewal bound.** Start from [0, ℓ). Let f(k) be the number of words of length k whose live set contains an anchored piece [d, d + ℓ) for the first time at step k. Concatenating such blocks, each read through the relabelling of the lowest anchored piece found, gives distinct surviving words: decoding a word block by block is deterministic. So

  S_open(n) ≥ C(n),  C(n) = Σ_k f(k) C(n − k),  C(0) = 1.

C grows at the root λ\* of Σ f(k) x^(−k) = 1, and truncating at depth K only lowers λ\*. **Certificate:** Σ_(k ≤ K) f(k)(2/q)^k > 1 implies λ\* > q/2, and that is an exact rational inequality.

**Choosing the reference.** On 9/8 a full cell is a rare target. With ℓ = 1/2 the certificate is only 0.27 at K = 11, and f(k) grows about 3.7× per step, slower than 4, so it would never cross 1. Shrinking the reference to ℓ = 1/16 makes returns frequent, since a cut at a window's left edge makes an anchored piece. The certificate then climbs 0.62, 0.70, 0.77, … and crosses 1 at K = 13, after 194 s and 1.2·10⁸ unfinished words. The scan over ℓ ∈ {1/2, 1/4, 1/8, 1/16, 3/32, 1/32} at K = 7..9 picked 1/16.

**Result (`raw/E1_renew_*.txt`).**
- 5/4: f = 1, 0, 1, 0, 1, 2, 4, 10, 24, 52, 123, 308, 754, 1788. The certificate is 2441/2048, so **λ_open ≥ 2.0656 > 2**.
- 7/4: **λ_open ≥ 3.3428 > 2**, with a large margin.
- 9/8 (ℓ = 1/16): f = 1, 0, 1, 20, 81, 207, 1025, 5439, 20979, 78706, 323096, 1334411, 5345936. The certificate is 16949359/16777216, so **λ_open ≥ 4.00616 > 4**.

The measured growth rates are 2.520, 3.497 and 4.756. The certified bounds sit below them, as they must.

## E1. Route 1: how big is one word's live set?

**One-piece lemma for p = q + 1 (PROVED).**
- Suppose U_w = [a, b) ⊂ [d, d + 1/2) is one interval. Its image under a letter is [A, B) with B − A = (p/q)(b − a) ≤ p/(2q).
- To meet two windows the image must cover a whole gap: A < d′ + 1/2 and B > d′ + 1. That forces (p/q)(b − a) > 1/2, so b − a > q/(2p) and frac(a) < 1/2 − q/(2p). It also forces A ∈ (d′ + 1 − p/(2q), d′ + 1/2).
- But A = (pa − e)/q with frac(a) < 1/2 − q/(2p), so frac(A) lies in ∪_k [k/q, k/q + p/(2q) − 1/2).
  - For 5/4 those are [k/4, k/4 + 1/8), which miss (3/8, 1/2).
  - For 9/8 they are [k/8, k/8 + 1/16), which miss (7/16, 1/2).
- So the image meets at most one window, and the live set stays one interval forever. ∎

The full enumerations agree: max pieces = 1 at every depth, to n = 14 on 5/4 and n = 9 on 9/8 (`raw/E1_pieces_5_4.txt`, `raw/E1_pieces_9_8.txt`). They also confirm the exact identity total live length = (p/2)^n·(1/2) at every depth. 7/4 has p > q + 1 and splits words into up to 6 pieces (1.25 per word on average), which is the lethal control.

**Max |U_w| (MEASURED).** The largest single live set shrinks against the trivial ceiling (p/q)^n/2: on 5/4 the ratio falls 0.134, 0.107, 0.086, 0.069, 0.055, 0.044 at n = 9..14, about ×0.8 per step. So route 1's bound S_open ≥ L_n / max|U_w| beats q/2 numerically too. Proving that decay would mean bounding the largest live set, which is harder than the renewal route, so this build used the renewal as its proof.

## The closed side: what is now PROVED, and what is still conditional

**Right ends never touch (PROVED, p odd and q even).**
- Every right end has the form odd/(2q^j): it starts as d + 1/2, and the image of odd/(2q^j) is (p·odd − 2eq^j)/(2q^(j+1)), whose numerator is again odd.
- For j ≥ 1 such a number is never an integer or a half-integer, and a window cut puts a right end back at d + 1/2.

So closed and open differ only through **left ends landing exactly on a half-integer d′ + 1/2**. There the closed window keeps an isolated point and the open window drops it. A given left end does that for at most one letter. With one piece per word, **births at step t are at most S_open(t − 1)** (PROVED on 5/4 and 9/8).

**Open points have exactly q/2 children (PROVED).** The q candidates (px − e)/q are spaced 1/q apart mod 1. A half-open window of length 1/2 holds exactly q/2 of them, whatever the offset. So any nonempty open word has at least (q/2)^k continuations of length k, which gives S_open(n) ≥ S_open(t − 1)·(q/2)^(n − t + 1). A born point is a half-integer, so it is a non-integer point, and by 465 its closed point tree has exactly (q/2)^m words of length m.

**Putting it together (PROVED on 5/4 and 9/8):**

  S_closed(n) − S_open(n) ≤ Σ_(t=1..n) S_open(t − 1)·(q/2)^(n − t) ≤ Σ_t (2/q)·S_open(n) = (2n/q)·S_open(n).

So **S_closed/S_open ≤ 1 + 2n/q**: the ratio grows at most linearly, never exponentially.

**The last gap (CONDITIONAL).** Making the ratio bounded needs **uniform window growth**: S_open(n) ≥ c·μ^(n−t)·S_open(t) for some μ > q/2 and all t ≤ n. Then the sum above is geometric. The renewal gives μ = λ\* for every word that carries an anchored reference piece, but not for words whose single piece is tiny and unanchored. The data says the ratio has already flattened (465: 1.643 at n = 14 on 5/4, with increment ratios near q/p). A proof needs a lower bound on the share of words carrying an anchored piece at every depth. That is the next door.

## E2. The piece structure at w = 5/9 on 3/2 (`raw/E2_pieces_3_2_w5_9.txt`)

The open tube at w = 5/9 was enumerated exactly to n = 30, which is 8,972,477 words at n = 30 and matches 465's count.

| n | S_open | growth | pieces per word | 1 piece | 2 pieces | 3 pieces |
|---|---|---|---|---|---|---|
| 24 | 415,837 | 1.6686 | 1.3437 | 70.7% | 24.2% | 5.06% |
| 27 | 1,931,635 | 1.6685 | 1.3437 | 70.7% | 24.2% | 5.06% |
| 30 | 8,972,477 | 1.6685 | 1.3437 | 70.7% | 24.2% | 5.06% |

**What it says (COMPUTER-ASSISTED to n = 30; the limit shares are MEASURED).**
- 465 called this "two pieces". It is really **up to three**. A piece of width ≤ 5/9 is stretched by 3/2 to at most 5/6 and can straddle one gap of width 4/9, and two straddling pieces can sit side by side in one word's image.
- The mix locks in within about 20 steps and then does not move in the fourth decimal.
- The largest live set shrinks against (3/2)^n·(5/9) by about 0.67 per step. The live sets stay a dust of at most three short intervals.

This is the state space that a closed-form 5/9 ratio would have to run on: a three-piece automaton rather than 438's single renewal chain. Writing that automaton is OPEN.

## Verification

`python3 -I -B scripts/verify494.py` gives **14/14 PASS** (`raw/verify.txt`). The checks:
- all three certificates recomputed exactly from the raw first-return counts;
- byte-for-byte reruns of 5/4 and 7/4, and of the first 10 levels of the 9/8 run;
- the relabelling lemma on two maps;
- one piece per word and the exact length identity on 5/4 and 9/8;
- open counts equal to 465's independent class counter (5/4 to n = 9, 9/8 to n = 6);
- both E2 checks.

The lethal control is 7/4, where p > q + 1 and words split into several pieces. The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| relabelling lemma; monotonicity; renewal lower bound S_open ≥ C(n) | PROVED |
| open growth ≥ 2.0656 (5/4), ≥ 3.3428 (7/4), ≥ 4.00616 (9/8), so > q/2 on all three | PROVED + COMPUTER-ASSISTED (exact certificates) |
| for p = q + 1 every open word is a single interval | PROVED |
| right ends never touch; births ≤ one per word per step (5/4, 9/8) | PROVED |
| every open point has exactly q/2 children | PROVED |
| S_closed/S_open ≤ 1 + 2n/q on 5/4 and 9/8 | PROVED |
| c_closed/c_open < ∞ on 5/4 and 9/8 | CONDITIONAL (on uniform window growth; growth > q/2 itself is now PROVED) |
| max \|U_w\| decays about 0.8× per step against (p/q)^n/2 on 5/4 | MEASURED |
| at w = 5/9 on 3/2: at most 3 pieces; mix 70.7 / 24.2 / 5.1% | COMPUTER-ASSISTED (n ≤ 30) / MEASURED (limit) |

## Next doors

1. **Uniform window growth.** Show that a fixed share of words at every depth carries an anchored piece of length ≥ 1/16. A one-piece word gets anchored every time its image is cut at a left edge, so this looks like another small renewal. It would turn the linear bound into c_closed/c_open < ∞.
2. **The three-piece automaton for 5/9.** Track (pieces, positions mod the window) as a finite-type state. The stable 70.7 / 24.2 / 5.1 split says the chain mixes fast.
