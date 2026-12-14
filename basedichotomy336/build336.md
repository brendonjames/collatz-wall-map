# Build 336: The complete base dichotomy. A ×2^W-invariant window sum vanishes in every base that isn't a power of 2, and odd bases close through the 2-part of B^L − 1

Folder: `basedichotomy336/` (`scripts/`, `raw/`, this file).

**Scripts:**
- `rank336.py`: the exact rank engine. It is `invariance323.py`'s engine run on any base, with two primes.
- `sweep336.sh`: the rank sweeps.
- `verify336.py`: replays the odd-base proof.

**Raw output:**
- `raw/P0_ranks.txt`: odd and mixed bases.
- `raw/P0_ranks_controls.txt`: power-of-2 bases and the even bases 6, 10, 14, 18.
- `raw/E1_replay.txt`: the proof replay.

**Synced from disk:** `invariance323/` (build and engine), `xray322/` (spec and verifier), `harness294/`. There is also a fresh `harness294/MASTER_BRIEF_278_335.md` from Build 335.

**Setting, as in 323.** Ψ(x) is the sum of w(window) over all length-r windows of the zero-padded base-B digits of x, with w(0^r) = 0. Two facts hold for every window sum:
- **(F1) Shift:** Ψ(Bx) = Ψ(x).
- **(F2) Gap additivity:** Ψ(B^K y + z) = Ψ(y) + Ψ(z) whenever z < B^(K−r+1).

The hypothesis is **(Inv)**: Ψ(2^W x) = Ψ(x) for every x ≥ 1.

---

## The headline, in plain words

1. **The dichotomy is complete, for every radius r and every W (PROVED):**

   | base B | result |
   |---|---|
   | not a power of 2 | (Inv) forces Ψ ≡ 0 |
   | a power of 2 | nonzero invariants survive |

   Two mechanisms do it. Between them they cover every base that isn't a power of 2:
   - **Even B = 2^v·q** (q odd ≥ 3, v ≥ 1, e.g. 6, 10, 12, 14, 18, 20, 24, …). Your P0.2 reduction is right: (Inv) hands you ×q^W invariance for free, and Build 323's near-collision proof runs with the pair (2^v, q) in place of (2, 3).
   - **Odd B** (3, 5, 7, 9, 15, …). **The thing the brief flagged as an obstacle is the lever.** B^L − 1 is even, so ×2^W is *not* a permutation mod B^L − 1. Repeated doubling drains every multiple of N = (B^L − 1)/2^v into the zero class. That makes the cyclic window sum **periodic with period N**. Then the same "periodic plus additive ⇒ zero" squeeze as 323's Step 4 kills it. **No near-collision of powers is needed at all**, and nothing irrational is used.
2. **Powers of 2 fail at exactly the two places the two proofs need (PROVED).**
   - B^L − 1 is odd, so the sink is empty.
   - B has no odd factor, so there is no complementary multiplier.

   **MEASURED (exact):** for B = 2^k, the surviving invariants have dimension **(2^gcd(W,k) − 1)·B^(r−1)**. That is full when k | W, and 1·B^(r−1) when gcd(W, k) = 1. It holds in all 64 control rows.
3. **Rank table (COMPUTER-ASSISTED):** 324 of 324 (B, r, W) cases have full rank B^r − B^(r−1). That covers B ∈ {3, 5, 7, 9, 12, 15}, r ≤ 2 with W ≤ 20, and r = 3 (W ≤ 20 for the odd bases, W ≤ 4 for 12 and 15). All 64 rows for B ∈ {6, 10, 14, 18} are full too. The certificates are small: full rank always arrives with x below about 1.5·B^r.
4. **One honest premise note.** The brief's two leads are both true statements, and the brief already noticed that neither closes:
   - the residue pin 2^E = B^L Q + 1 gives Ψ(Q_L n) = 0;
   - the near-collision gives Ψ(Δx) = 0.

   I checked why. Combined, they only ever reproduce the single relation Ψ(D′) = −Ψ(1), where Δ = 1 + B^L D′ (E1.3). Every reading inside the pinned window is consistent with itself. The fix was to stop asking 2^E to look like 1 *in the low digits*, and instead use that it kills the **2-part** of the cyclic modulus.

---

## P0. Premise checks

### P0.1 Rank tables (COMPUTER-ASSISTED; `raw/P0_ranks.txt`, `raw/P0_ranks_controls.txt`)

The engine imposes Ψ(2^W x) − Ψ(x) = 0 for x = 1, 2, … as rows on the window weights, modulo telescoping, where the full dimension is B^r − B^(r−1). Ranks are computed modulo 2^61 − 1 and 2^89 − 1, and the two always agree. Full rank mod a prime certifies full rank over ℚ.

| B | r = 1 | r = 2 | r = 3 | largest x needed (r = 1 / 2 / 3) |
|---|---|---|---|---|
| 3 | full, W ≤ 20 | full, W ≤ 20 | full, W ≤ 20 | 4 / 10 / 31 |
| 5 | full | full | full | 6 / 26 / 157 |
| 7 | full | full | full | 11 / 74 / 544 |
| 9 | full | full | full | 14 / 122 / 1094 |
| 12 = 4·3 | full | full | full (W ≤ 4) | 15 / 195 / 1727 |
| 15 | full | full | full (W ≤ 4) | 53 / 788 / 3657 |
| 6, 10, 14, 18 (control) | full, W ≤ 8 | full, W ≤ 8 | — | ≤ 27 / ≤ 426 |

**Power-of-2 controls (exact nullities, W ≤ 8, x ≤ 4000):**

| B | W with gcd(W, k) = 1 | gcd = 2 | k \| W |
|---|---|---|---|
| 2 | nullity 1, 2, 4 (= everything) | — | — |
| 4 | 1, 4, 16 | — | 3, 12, 48 (everything) |
| 8 | 1, 8, 64 | — | 7, 56, 448 (everything) |
| 16 | 1, 16 | 3, 48 | 15, 240 (everything) |

Every row equals (2^gcd(W,k) − 1)·B^(r−1) (MEASURED). **The mechanism (HEURISTIC):** ×2^W only shifts the binary layer by W bits. So every function of the base-2^g blocks, with g = gcd(W, k), is invariant, and those are what survive. The binary weight is the g = 1 case.

### P0.2 Every even base that isn't a power of 2 (PROVED)

Let B = 2^v q with q odd ≥ 3 and v ≥ 1.

**Step 1: two invariant multipliers.**
- Write a = 2^v and b = q.
- From (Inv), Ψ(a^W x) = Ψ(2^(vW) x) = Ψ(x).
- Then Ψ(b^W x) = Ψ(a^W b^W x) = Ψ(B^W x) = Ψ(x), using F1 at the last step.

**Step 2: power-of-a and power-of-b additivity.** For W | M:
- Ψ(a^M x + m) = Ψ(b^M(a^M x + m)) = Ψ(B^M x + b^M m) = Ψ(x) + Ψ(m) when m < a^M/B^(r−1).
- The same holds with a and b swapped.

**Step 3: a near-collision gives a period.**
- Take 0 < Δ = a^M − b^(M′) ≤ b^(M′)/B^(2r−1). Such pairs exist because log a/log b = v·log 2/log q is irrational, since a power of 2 never equals a power of an odd q.
- Reading a^M + m in both ways gives Ψ(m + Δ) = Ψ(m) on a long initial stretch.
- Δ is odd and prime to q, so it is coprime to B.

**Step 4: periodic plus additive forces zero.** This is verbatim 323: ψ(u + 1) = ψ(u) + ψ(1) on all of ℤ/Δ, so ψ(1) = 0, so ψ ≡ 0.

**Step 5:** B = b^(M′)/B^(r−1) → ∞, so Ψ ≡ 0. ∎

This covers B = 12 and 20 (v = 2), 24 (v = 3), and the rest. The rank rows for 6, 10, 12, 14, 18 agree. Build 323 had stated it only for B = 2q.

---

## E1. Odd bases: the 2-part sink (PROVED; replay in `raw/E1_replay.txt`)

**Cyclic window sums.** For L ≥ 2r and a cyclic L-digit string b ∈ [1, B^L − 1], let Ψ_cyc(b) be the sum of w over the L cyclic windows. The residue 0 of ℤ/(B^L − 1) is represented by the all-(B − 1) string B^L − 1. This makes ψ(b) := Ψ_cyc(b) a function on ℤ/(B^L − 1). It has three properties:
- (R) **Rotation:** ψ(B·b) = ψ(b).
- (S) **Small strings:** ψ(m) = Ψ(m) when 1 ≤ m < B^(L−r+1). The string then has ≥ r − 1 leading zeros, so the cyclic windows are exactly the integer windows.
- (A) **Cyclic gap additivity:** for 1 ≤ y < B^(L−2r+1), ψ(B^r y + 1) = ψ(y) + Ψ(1). The lone 1 at position 0 has r − 1 zeros on both sides cyclically: positions 1…r−1 are empty, and so are positions L−r+1…L−1, because y's top 2r − 1 digits are zero. So no window sees both pieces.

### Lemma 1 (cyclic invariance from integer invariance, PROVED, any base)

**Statement.** (Inv) implies ψ(2^W b) = ψ(b) on ℤ/(B^L − 1).

**Proof.**
- Let P_k(b) = b·(B^(Lk) − 1)/(B^L − 1), which is k copies of the string b. Then Ψ(P_k(b)) = k·ψ(b) + O(1), where the O(1) comes from the 2(r − 1) boundary windows.
- Write 2^W b = q(B^L − 1) + b″ with b″ ∈ [1, B^L − 1] and 0 ≤ q < 2^W.
- Then 2^W P_k(b) = q·B^(Lk) + (P_k(b″) − q).
  - Subtracting q only disturbs the lowest block, plus at most a single borrow into the next block. That borrow stops there, because b″ ≠ 0.
  - The top q has bounded size.
- So Ψ(2^W P_k(b)) = k·ψ(b″) + O(1).
- (Inv) then gives k·ψ(b) = k·ψ(b″) + O(1) for every k, so ψ(b) = ψ(b″). ∎

`verify336.py` S1 checks that the difference Ψ(2^W P_k(b)) − k·ψ(b″) is *exactly* independent of k. It does so on 300 random (B, r, L, W, w, b) with arbitrary weights and no hypothesis: 300/300.

### Lemma 2 (the sink makes ψ periodic, PROVED, B odd)

**Statement.** Let B be odd, v = v₂(B^L − 1) ≥ 1 and N = (B^L − 1)/2^v. Then ψ(b + jN) = ψ(b) for all b and j.

**Proof.**
- Pick k with Wk ≥ v. Then 2^(Wk)·jN = j·2^(Wk−v)·(B^L − 1) ≡ 0, so 2^(Wk)(b + jN) ≡ 2^(Wk) b mod B^L − 1.
- Apply Lemma 1 k times on each side: ψ(b + jN) = ψ(2^(Wk)(b + jN)) = ψ(2^(Wk) b) = ψ(b). ∎

Repeated doubling forgets everything about b except its class mod N. The 2-part of the modulus is a drain. For even B the modulus B^L − 1 is odd, v = 0, and there is no drain. That is the whole difference.

### Lemma 3 (the 2-part can be made as large as needed, PROVED)

**Statement.** For B odd and t ≥ 1, v₂(B^(2^t) − 1) = v₂(B² − 1) + t − 1.

**Proof.**
- B^(2^(t+1)) − 1 = (B^(2^t) − 1)(B^(2^t) + 1).
- For t ≥ 1, B^(2^t) is an odd square, so B^(2^t) ≡ 1 mod 4 and B^(2^t) + 1 ≡ 2 mod 4.
- So each doubling of L adds exactly one factor of 2. ∎

S3 checks this exactly for t ≤ 6 and ten odd bases. Choose L = 2^t with 2^v ≥ 2B^(2r−1). For example:
- B = 3: L = 2, 16, 128, 2048 for r = 1, 2, 3, 4.
- B = 5: L = 4, 64, 2048, 65536.

Then B^(L−2r+1) − 1 ≥ N, so the integers y ∈ [1, B^(L−2r+1)) meet **every** class mod N.

### Theorem (PROVED, every odd B ≥ 3, every r ≥ 1, every W ≥ 1)

(Inv) forces Ψ(m) = 0 for every m ≥ 1.

**Proof.**
1. Fix r. Take L = 2^t as in Lemma 3, and let N = (B^L − 1)/2^v.
2. By Lemma 2, ψ descends to ℤ/N.
3. For y ∈ [1, B^(L−2r+1)), (A) and (R) give ψ(B^r y + 1) = ψ(B^r y) + ψ(1).
4. As y runs over that range, u = B^r y mod N runs over **all of ℤ/N**. The y cover every class, and B^r is invertible mod N because N | B^L − 1.
5. So ψ(u + 1) = ψ(u) + ψ(1) for every u ∈ ℤ/N.
6. Sum over u ∈ ℤ/N: the left side telescopes to 0, so N·ψ(1) = 0, so ψ(1) = 0. Then ψ(u + 1) = ψ(u) for all u, so ψ is constant, and ψ ≡ ψ(1) = 0.
7. By (S), Ψ(m) = ψ(m) = 0 for 1 ≤ m < B^(L−r+1).
8. Letting t → ∞ covers every m. ∎

**Replay (S4, COMPUTER-ASSISTED).** The cyclic-invariance rows at the *single* length L that the proof picks already have full rank: 13 of 13 cases. These are B = 3, 5, 7, 9, 15 at r = 1 for several W, and B = 3 at r = 2 (L = 16) for W = 1, 2, 6. So one cyclic length really does carry the whole weight, as the proof says.

**What carries it, in shop language.** The proof never looks at a single long integer. It asks one question: what does doubling do to a periodic digit pattern of period L? For an odd base, doubling eventually forgets the 2-part of the pattern's residue. Forgetting it means the window sum can't tell b from b + N. A pattern-counter that also adds up over separated blocks can't survive being blind to a whole coset. So it counts nothing.

### E1.3 Why the brief's two routes loop (PROVED diagnosis)

Take E with 2^E ≡ 1 mod B^L (a multiple of W·ord_(B^L)(2)), and write 2^E = B^L Q + 1.
- Then 2^E n = B^L·Qn + n, so Ψ(Qn) = 0 for n < B^(L−r+1). **True.**
- Add a near-collision 2^E = B^K + Δ with E in the same pinned family. Then Δ ≡ 1 mod B^L, i.e. Δ = 1 + B^L D′, so Ψ(Δx) = 0 and Ψ(Qx) = 0 both reduce to **Ψ(D′x) = −Ψ(x)**.
- Every further reading inside the pinned window, including Ψ(2^E y + m) = Ψ(y + m), reproduces that same relation. Each new equation brings a new unknown.

The brief saw the loop itself ("that gives Ψ(Qn) = 0, whereas we want Ψ(n) = 0"). The way out was to read 2^E mod B^L − 1 instead of mod B^L. The high and low ends then wrap onto each other, and the even part of the modulus does the killing.

---

## E2. Consequences

### E2.1 Window-plus-length potentials in every base (PROVED given (Inv); CONDITIONAL for the machine step)

Any potential K = λ·D_B + Ψ_B whose window part must satisfy Ψ(2^W x) = Ψ(x) on the integers has **Ψ_B ≡ 0 when B isn't a power of 2**. So K = λ·D_B, and λ·D_B falls to the ghost drains exactly as in 312/323.

The step "the machine's exact halving forces (Inv)" is Build 312's carry-wrap derivation. 312 did it in base 6 using ×2^W as a permutation mod 6^L − 1. For odd bases that permutation fails, which is the very fact used above. So I tag the full chain "machine ⇒ (Inv) ⇒ dead" as **CONDITIONAL in odd bases** until 312's Steps 1–4 are re-derived there. The theorem itself needs only (Inv).

**Powers of 2.** The survivors are base-2^g block functions, with binary weight S₂ as the r = 1, g = 1 case. These are exactly the finite-state binary meters that the drain-cycle wall (spec Theorem 2) already kills on 3x+1 and B₃,₂. So the unification you sketched holds:

| base | what survives (Inv) | how it dies on the machines |
|---|---|---|
| not a power of 2 | nothing (this build) | λ·D_B falls to the ghost drains (312/323) |
| 2^k | base-2^g block counts, g = gcd(W, k) | the two-link drain cycle (Theorem 2) |

The cross-check: `universal_seam.py --verify` gives 30/30 and the selftest passes. The spec's Theorem 2 and C1 are unchanged. This build adds the base-B form of C1's degeneracy: commensurability is exactly what keeps invariants alive.

---

## Controls (`raw/P0_ranks_controls.txt`, `raw/E1_replay.txt`)

| control | result |
|---|---|
| B = 2, 4, 8, 16 at W even and odd | nullity (2^gcd(W,k) − 1)·B^(r−1) in all 64 rows: full when k \| W, binary-weight-type invariants otherwise |
| Composite non-2-power 6, 10, 12, 14, 15, 18 | full rank in every row |
| Odd 3, 5, 7, 9 | full rank, r ≤ 3, W ≤ 20 |
| Where the odd proof breaks for even B | v₂(B^L − 1) = 0, so the sink is empty (S2 checks the sink only for odd B; for even B the map is a bijection) |
| Where the even proof breaks for 2^k | no odd q, so there is no second multiplier and no near-collision |
| Cyclic lemma under arbitrary weights | 300/300 exact (S1) |
| `universal_seam.py --verify` | 30 of 30 |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |

I didn't re-run the halving wire, B₃ or 5x+1. They test the λ·D part of a potential, which this build doesn't touch. 323's validity of λ·D on the wire and on B₃ stands.

---

## Audit 269 table

| Result | Tag | Bucket | Moves the wall? |
|---|---|---|---|
| **Odd B: (Inv) ⇒ Ψ ≡ 0, all r, all W (the 2-part sink)** | **PROVED** | A (meta no-go) | No: closes a tool class |
| Even B = 2^v q: (Inv) ⇒ Ψ ≡ 0, all r, all W | PROVED (323 with (2^v, q)) | A | No |
| **Complete base dichotomy: Ψ ≡ 0 ⟺ B is not a power of 2** | **PROVED** | A | No |
| Power-of-2 nullity (2^gcd(W,k) − 1)·B^(r−1) | MEASURED (exact, 64 rows) + HEURISTIC mechanism | C | No |
| Rank tables, 324 + 64 + 64 rows | COMPUTER-ASSISTED | D | No |
| Residue-pin and near-collision routes loop on Ψ(D′) = −Ψ(1) | PROVED | A | No |
| Window-plus-length potentials dead in every non-2-power base | PROVED given (Inv); CONDITIONAL on porting 312's halving step to odd bases | A | No |
| **Empty cell** | — | — | **Still empty** |

## Standing benchmarks (updated)

| statement | status |
|---|---|
| ×2^W-invariant base-6 window sums vanish | closed (323) |
| **… in every base 2^v q** | **closed (336)** |
| **… in every odd base** | **closed (336)** |
| power-of-2 bases keep (2^gcd(W,k) − 1)·B^(r−1) invariants | measured (336) |
| window-plus-length potential program | dead in every base that isn't a power of 2 (given the halving step); binary meters dead by Theorem 2 |

---

## Where this leaves things

The base-6 potential program died in 323 on a {2,3} near-miss. In odd bases it dies on something even plainer: **B^L − 1 is even, and doubling eventually forgets the even part.** Commensurability is the only escape, and powers of 2 are the only bases that have it. So "window sums plus length" is closed as a tool class in every base. That is a wall, not a way in, and the empty cell is unchanged.

The sink idea itself might travel. Any statement where ×2 acts on a cyclic modulus with a 2-part gets a free periodicity: the 3-adic and 5-adic digit-set questions of #406 are the obvious places to try it. In #406 the multiplier is 2 and the modulus is a power of 3, which is odd, so the drain doesn't exist there directly. Whether some auxiliary even modulus can be brought in is a question for a later build. I'm noting it, not claiming it.
