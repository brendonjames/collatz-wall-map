# Build 281: Into the Empty Cell — same-sign non-cancellation, the B₃,₂ ghost relay, and the #406 weight-6 test

**Bottom line.**

1. **#406 weight 6 is closed for every n (E3.5, COMPUTER-ASSISTED; nothing imported).** The equation 2ⁿ = 1 + 3ᵃ¹ + 3ᵃ² + 3ᵃ³ + 3ᵃ⁴ + 3ᵃ⁵ with 1 ≤ a₁ < … < a₅ has **no solution at all**. The certificate is 19 small residue tables. It uses the primes 5, 7, 13, 37, 73, 109, 163, 487, 3889 and the 2-adic place mod 8 or 16, and nothing else. Combined with Build 280's weight-4 theorem and the parity law, **any 2ⁿ in 𝒞₃ with n > 8 now has weight ≥ 8.** The new ingredient is exactly the brief's E3 hunch, pushed one notch further: pin the low trits, which pins n in a 3-adic class, and that class tells you 2ⁿ mod every prime whose order of 2 is 2ᵃ·3ᵇ. I call it the **level-k pinned sieve**. It also re-proves weight 4 with a different certificate and passes a planted-solution control on 111 fake solutions.
2. **The P0.1 tautology catch is correct (PROVED, checked on 5,000 segments).** For a single monolithic word W, D_W·x − S_W = 2ᴷ(x − T^K x). The "same-sign non-cancellation inequality" 2ᴷ ≤ (3ᵘ − 2ᴷ)x + S_W is literally "T^K x ≥ x + 1". It says nothing.
3. **B₃,₂: the definition, the mod-8 table, the −5/−9 ghosts and the ping-pong algebra are all correct (PROVED; exhaustively checked on every start below 2³²).** B₃,₂ in R₀⁺ has runaways t − 5 and t − 9 growing like (9/8)ᵐ (PROVED). That's the first time the archive has put B₃,₂ in R₀⁺, and it shows B₃,₂ sits one rung above B₃. **But "in ℕ every B₃,₂ orbit converges" is NOT proved.** I checked it for every start below 2³² (COMPUTER-ASSISTED in range) and no further. An infinite positive ping-pong between the two ghosts is the empty cell itself, and it stays **OPEN**.
4. **"Audit 269's last untested move" was already run, by Build 270.** The brief's Φ is exactly Build 270's dead "Horn 2" potential: its min(·, log₂) cap never binds on positive integers. What's new here is the **Fixed-Window Ghost-Potential No-Go (PROVED):** for *any* finite set of 2-adic ghost points and *any* real weights, no fixed-window potential certifies B₃,₂. It comes from an exact one-step **recharge law**: every branch has a 2-adic preimage of every ghost. The brief's recharge example x = (2^V − 21)/3 is never an integer. The correct entry points are x = 2ᴺ − 7, 2ᴺ − 10 and 2ᴺ − 18. Build 270's delayed survivor, with a window of about one step per bit, is untouched.
5. **The Repeated-Exponent Anchor Obstruction is true and easy (PROVED):** no system of congruences at primes ≥ 5 alone can ever close any even weight w ≥ 4. Anchors exist for every even w. The 2-adic and 3-adic own-place valuations undo the anchors, and that's what W6 uses.

**Standing wall:** loop floor **10,781,274 ups** and #406 count **2N^(log₃2)**, both unchanged. **Not a wall break.** W6 is pointwise and all-n, but its object has a fixed-size description (six exponents), so it lands in Bucket D on the closed side, exactly like W4. **Zero results enter the empty cell.** What moved: **the #406 weight floor goes from ≥ 6 to ≥ 8.**

Folder: `emptycell281/`.
- Scripts: `scripts/emptycell281.py` (sections P0, E1, E2, E3, CTRL, SCAN), `scripts/pinsieve281.py` (the level-k engine), `scripts/verify_w6.py` (an independent re-check of the W6 certificate written a different way), `scripts/relay281.c` (exhaustive B₃,₂ and 3x+1 scans), and `scripts/w8try.py` (the weight-8 attempt).
- Run `python3 -I scripts/emptycell281.py <P0|E1|E2|E3|CTRL|SCAN>` from `emptycell281/`. Output goes to `raw/<section>.txt`. The 2³² scan is `raw/SCAN_b32_2p32.txt` (4 min in C).
- Every `assert` is a checked claim. All arithmetic is exact: Python integers, `Fraction`, numpy int64 only below 2⁶², and 128-bit integers in C.

Status tags as in Volume 4: **PROVED**, **COMPUTER-ASSISTED**, **MEASURED**, **CONDITIONAL**, **HEURISTIC**, **OPEN**. Nothing in this build is CONDITIONAL.

**Which B₃,₂ I used.** This is the archive's definition from Build 236, also used by Build 270, and it is identical to the brief's: state s ∈ {0,1,2} counts consecutive odd steps; even y ↦ (y/2, 0); odd y with s < 2 ↦ ((3y+1)/2, s+1); odd y with s = 2 ↦ ((y+1)/2, 0). Its return map to state 0 is R (table in P0.2). Volume 3's note that "its negatives fall into 0, −5 or −9" is a statement about this same machine. I re-checked it on every negative start down to −10⁷: 2,908,203 end at 0, 5,683,510 at −5, and 1,408,286 at −9. There's no definition conflict to reconcile.

---

## P0. Premise checks

| # | Brief's claim | Verdict |
|---|---|---|
| P0.1a | D_w T_w(x) − S_w = (3ᵘ/2ᵏ)(D_w x − S_w) for every finite word | **PROVED** (it's polynomial: D(3ᵘx+S)/2ᵏ − S = (3ᵘ/2ᵏ)(Dx − S) because D − 2ᵏ = −3ᵘ). Holds even when D = 0. Checked exactly on 5,000 random segments: 1,250 each for 3x+1, 5x+1, B₃ and B₃,₂, with lengths up to 60 and seeds up to 10¹². For the cooldown machines, 3ᵘ is replaced by the product of multipliers; cool steps contribute 1. |
| P0.1b | 2ᵏ \| D_w x − S_w | **PROVED** (gcd(3ᵘ, 2ᵏ) = 1), checked on all 5,000. |
| P0.1c | Expanding w ⇒ \|D_w x − S_w\| = \|D_w\|x + S_w, "same sign, can't cancel" | **True, and empty.** Checked on all 1,114 expanding segments. |
| **P0.1d** | **The tautology trap** | **The brief's catch is correct, and it's the most important line in the brief.** D_W x − S_W = 2ᴷx − (3ᵁx + S_W) = 2ᴷ(x − T^K x), checked on all 5,000. So 2ᴷ ≤ \|D_W\|x + S_W just says T^K x ≥ x + 1. **For a fixed word repeated m times, D_w and S_w are frozen while 2^(km) grows; that's the Exit Lemma, and it has teeth. For one monolithic word of length K, D_W and S_W grow with K and the ghost x_W = S_W/D_W moves with the orbit; the divisibility is the orbit itself, renamed.** |
| P0.1e | Contrast check on the Exit Lemma | x = g + 2^V·odd follows the B₃,₂ ghost word (UUD for −5, UUC for −9) for exactly ⌊V/3⌋ periods. Checked for V = 3…39 with 4 odd parts each. |
| P0.2 | B₃,₂ definition and its residue-mod-8 channel table | **Confirmed exactly** on every y ∈ [−10⁵, 10⁵] by composing micro-steps from state 0: y ≡ 0,2,4,6 → D, y/2; 1,5 → UD, (3y+1)/4; **3 → UUD, (9y+5)/8**; **7 → UUC, (9y+9)/8**. Matches Build 236 §1.2. |
| P0.2 | −5 → −7 → −10 → −5 is UUD; −9 → −13 → −19 → −9 is UUC | **Confirmed.** On channel A, y + 5 ↦ (9/8)(y + 5) exactly; on channel B, y + 9 ↦ (9/8)(y + 9) exactly. |
| P0.2 | "UU + forced cool is ALSO 9/8" | **Correct.** (9x+9)/8 = (9/8)(x+1) in the brief's notation. It's the archive's L′ branch. |
| P0.3 | Integer cycles | From every \|y\| ≤ 10⁵: {−9}, {−5}, {0}, {1}, {7, 9}. Multipliers are 9/8, 9/8, 1/2, 3/4 and 27/32. **Cycle-sign theorem for B₃,₂ (PROVED, volume-note style):** multiply R(y)/y around a cycle. The factors are ½, (3 + 1/y)/4, (9 + 5/y)/8 and (9 + 9/y)/8. A positive cycle has every factor above its slope, so the product of slopes is < 1. A negative cycle (y ≤ −2 on odd steps, since −1 ↦ 0) has every factor below its slope, so the product is > 1. **The sign of a nonzero cycle is the sign of (multiplier − 1)**, exactly as for 3x+1 in Build 280. |
| P0.4 | "(t − 5, s = 0) is an exponential runaway in R₀⁺" | **PROVED and checked:** after 3m micro-steps it equals (9/8)ᵐt − 5 exactly (m ≤ 40). Same for t − 9. The structure law of Build 280 carries over: parity reads only the constant term, and the cool step multiplies h by ½. Over c ∈ [−300, 300] with h = t, 209 constant parts run away and 392 contract. **The runaways are exactly the c whose integer R-orbit ends at −5 or −9.** So B₃,₂ is unbounded on R₀⁺, while B₃ is bounded there (Build 280). Rung-1 axioms can prove B₃ bounded but not B₃,₂. |
| P0.4 | "**Yet in ℕ every B₃,₂ orbit converges**" | **Not proved. Flagged.** The brief contradicts itself a paragraph later ("we never proved B₃,₂ converges"). What's true: every start 1 ≤ x < 2³² drops below itself (COMPUTER-ASSISTED, `raw/SCAN_b32_2p32.txt`), so by induction every such start reaches {1} or {7, 9}. Beyond 2³²: **OPEN**. |
| P0.5 | Recharge example x = (2^V − 21)/3 | **Wrong:** 2^V − 21 ≡ 2^V ≢ 0 (mod 3), so it's never an integer (checked V < 400). **Correct algebra:** (3x+1)/4 + 5 = 3(x + 7)/4, so after a UD step the depth on ghost −5 is v₂(x + 7) − 2. The entry point is **x = 2ᴺ − 7**, which lands at depth N − 2 (checked N = 4…199). |
| P0.6 | Φ with min(v₂(x + c), log₂(x + c)) is "size-aware" | **The cap never binds:** for a positive integer z, 2^(v₂ z) divides z, so v₂ z ≤ log₂ z. That's the cold-feed weld itself. So Φ = log₂x + α v₂(x+5) + β v₂(x+9): **Build 270's Horn-2 potential, already PROVED dead for fixed windows.** |
| P0.7 | "Audit 269's one untested move… last untested candidate" | **Stale.** Build 270 ran it (Volume 3 §4.1): a delayed, size-aware potential on B₃,₂. Fixed windows died three ways (PROVED). A window of about bitlength(y) survives with a ψ on 8 residues, COMPUTER-ASSISTED on [2¹⁰, 2¹⁸). The residual statement is OPEN. E2 extends Build 270's no-go and does not revisit the delayed survivor. |

---

## E1. The B₃,₂ two-ghost relay

### E1.1 The moving prefix ghost is trapped in [−9, −5] (PROVED; checked on 3,000 random words)

Take any finite binge word over {L, L′} of length m. Its composite map is y ↦ (9ᵐy + S)/8ᵐ, and its ghost is g = S/(8ᵐ − 9ᵐ).

**Claim:** g ∈ [−9, −5] for every word.

*Proof.* The inverse branches y ↦ (8y − 5)/9 and y ↦ (8y − 9)/9 each map [−9, −5] into itself. For y ∈ [−9, −5], 8y − c ∈ [−81, −45], and dividing by 9 lands back in [−9, −5]. Each inverse branch shrinks distances by 8/9. The composite inverse therefore maps the interval into itself and shrinks it, so its fixed point, which is g, lies inside. ∎

So **a binge is a positive integer chasing a negative real point**, and agreeing with it 2-adically. Exactly: x_m − g = (9/8)ᵐ(x₀ − g). In the reals, x₀ sits at distance ≥ x₀ + 5 from g. In the 2-adics, x₀ agrees with g in 3m bits. The monolithic ghost of P0.1 is literally this g, and the tautology is why it can't stop anything: g moves to wherever the orbit needs it.

### E1.2 The ping-pong algebra (PROVED; checked on 14,386 symbolic cases and every start below 2³²)

**On ghost −5:** write x + 5 = 2^(3m + r)·u with u odd and r ∈ {0, 1, 2}. Then x runs exactly m long steps and exits at x′ = 9ᵐ·2ʳ·u − 5. Since 9ᵐ ≡ 1 (mod 8):
- **r = 0:** x′ ≡ u − 5 is even, so the next step is a halving (D).
- **r = 1:** x′ ≡ 2u − 5 ≡ 1 or 5 (mod 8), so the next step is UD, ratio ¾.
- **r = 2:** x′ ≡ 4 − 5 ≡ 7 (mod 8). **It lands on ghost −9 with fuel v₂(x′ + 9) = 2 + v₂(9ᵐu + 1).** That's exactly 3 when u ≡ 1 (mod 4), and ≥ 4 when u ≡ 3 (mod 4).

**On ghost −9, the mirror image:** x + 9 = 2^(3m + r)·u exits at 9ᵐ2ʳu − 9. r = 0 gives a halving, r = 1 gives UD, and **r = 2 lands on −5 with fuel 2 + v₂(9ᵐu − 1)**. That's exactly 3 when u ≡ 3 (mod 4).

One more detail the brief asked about: with fuel exactly 3 on −9, one L′ step gives x″ + 9 = 9·(9ᵐu + 1)/2, which is odd·9. So x″ is even and **a forced halving follows**.

**The relay graph.** Given a run starts (fuel V ≥ 3), V − 2 is geometric with ratio ½, so r = V mod 3 is 0, 1 or 2 with probabilities **4/7, 2/7 and 1/7** (PROVED by summing the geometric series). On 2³² starts: 715,827,884 exits with r = 0, 357,913,940 with r = 1, and 178,956,986 handoffs, out of 1,252,698,810 runs. That's 4/7, 2/7 and 1/7 to six digits. **One run in seven hands off for free to the other ghost;** the other six end in a contracting step. There were zero failures of the run-length law, the exit-residue law or the handoff-fuel law.

**A real relay, for flavour** (x = 3,566,845,947, the longest binge from any start below 2³²):

| step | 1–4 | 5 | 6–8 | 9 | 10–11 | 12 | 13 | 14 | 15 | 16 | 17–19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ghost | −5 | −9 | −5 | −9 | −5 | −9 | −5 | −9 | −5 | −9 | −5 |
| fuel at entry | 14 | 5 | **11** | 5 | 8 | 5 | 5 | 5 | 5 | 5 | **10** |

The word is LLLLL′LLLL′LLL′LL′LL′LLL: 19 long steps and 6 handoffs, climbing +3.23 bits. Two handoffs **recharged** the −5 tank: from 2 up to 11, and later up to 10. Each recharge reads bits the previous tank never saw. That's Build 236's "every switch draws a new tank", seen live.

### E1.3 Any finite aperiodic relay is realised; what happens after the word ends

**PROVED:** each of the 2ᵐ words over {L, L′} of length m is realised by exactly one residue class mod 8ᵐ. Each long branch is a bijection on residue classes that consumes 3 bits. Checked on 3,000 random words by running the least positive residue.

Thue–Morse, Fibonacci, alternating and random relay words of length 10 to 160 were all realised by seeds of about 3m bits. Each ran exactly its word (overrun 0 or 1), climbed +0.17 bits per step (+27.19 bits at m = 160), and then fell into {1} or {7, 9}. For example, the Thue–Morse word of length 160 reaches 1 after 1,082 returns. On 20,000 random words, the overrun past the prescribed word matched the coin model P(overrun ≥ j) = 4⁻ʲ: 25.3%, 6.4%, 1.5% and 0.4%, against 25%, 6.25%, 1.56% and 0.39% (MEASURED). **Once the word stops being prescribed, the continuation behaves like fresh coins.**

### E1.4 Exhaustive scans (COMPUTER-ASSISTED in range; MEASURED statistics)

Every start 1 ≤ x < 2³² (4.29 × 10⁹) drops below itself, so every one reaches {1} or {7, 9}.
- The longest binge is **19** long steps, at x = 3,566,845,947. The free zone is only log₂x/3 = 10.6 steps, so it overran by **8.4** steps.
- The most handoffs in a single binge is 11, at x = 3,789,677,019.
- The slowest descent took 27 returns.
- The most long steps before descent was 20, at x = 578,775,287.
- The largest climb before descent was +3.23 bits.

The binge-length histogram tracks 2³²·4⁻ᵐ out to m ≈ 14 (758 vs 1,024 at m = 11; 15 vs 16 at m = 14). Note that a K-bit number can binge for about K/2 steps by counting, not K/3, because L versus L′ is a free choice. The single 18/19-step orbit is a mild outlier (expected about 1/16).

### E1.5 What stays open

The brief's question, "can a positive integer ping-pong between −5 and −9 forever?", is the empty cell in its smallest costume. In Build 236's midpoint frame u = y + 7, every long step is u ↦ round(9u/8), the nearest integer, and the binge continues while u ≡ 2 (mod 4). An infinite relay is a positive starting u whose nearest-integer orbit under ×9/8 keeps one parity class forever.
- The 2-adics allow it: every infinite word is realised by exactly one 2-adic integer.
- The reals allow it too: the prefix ghost stays in [−9, −5].
- So nothing on the closed side forbids it.

**OPEN.** No delayed fuel argument appeared that controls the handoffs. E2 shows why the obvious one can't.

---

## E2. Recharge: the exact one-step law and the fixed-window no-go

### E2.1 The recharge law (PROVED; checked on integers near every preimage)

Each branch b of R is affine, R_b(x) = λ_b x + c_b, with λ ∈ {½, ¾, 9/8}. So for any ghost g,

  R_b(x) − g = λ_b·(x − p_{b,g}), where p_{b,g} = (g − c_b)/λ_b is the 2-adic preimage,

and **v₂(R_b x − g) = v₂(x − p_{b,g}) − cost_b**, with cost 1 for H, 2 for S and 3 for L and L′.

| ghost | H | S (UD) | L | L′ | entry seed |
|---|---|---|---|---|---|
| −5 | −10 | **−7** | −5 (stay) | −49/9 | 2ᴺ − 10 → depth N−1; 2ᴺ − 7 → depth N−2 |
| −9 | −18 | −37/3 | −77/9 | −9 (stay) | 2ᴺ − 18 → depth N−1 |

Every preimage lies in its branch's residue class (mod 8, read 2-adically). So **every branch can deposit any depth up to about log₂x on either ghost in one step.** The rational preimages −49/9 and −77/9 are the ghost-to-ghost handoffs of E1.2. On starts below 2³², the largest one-step recharge of v₂(y+5) + v₂(y+9) is **+33**, at x = 2³² − 18 (H). By branch: S gives +30, L gives +27 and L′ gives +24 (MEASURED).

### E2.2 Fixed-Window Ghost-Potential No-Go (PROVED)

**Theorem.** Let G be any finite set of 2-adic integers (for example, rationals with odd denominators), α: G → ℝ any weights of any sign, β any function with |β| ≤ B, and W ≥ 1 any fixed window. Put Φ(x) = log₂x + Σ_g α_g v₂(x − g) + β(x). Then there is no ε > 0 with Φ(R^W x) ≤ Φ(x) − ε for all large positive integers x.

*Proof.* If it held for W, it would hold with drift −nε over every window of nW steps. Let a be the total weight G puts on −5 (0 if −5 ∉ G), and λ = log₂(9/8) = 0.16993.
- **Case a < λ/3.** Take x = 2ᴹ − 5 with M = 3nW + D, where D exceeds every v₂(−5 − g) for g ≠ −5. The first nW returns are long steps on −5, and y = R^{nW}x has y + 5 = (9/8)^{nW}(x + 5). Both x and y are ≡ −5 (mod 2ᴰ), so every other ghost term is identical at x and y and cancels exactly. The −5 term drops by 3a per step. So Φ(y) − Φ(x) ≥ nW(λ − 3a) − 2B, which tends to +∞ with n. Contradiction.
- **Case a ≥ λ/3 > 0.** Let j ≥ 1 be least with −5·2ʲ ∉ G (G is finite). Take x = 2ᴹ − 5·2ʲ with M large. Then j halvings land on 2^(M−j) − 5, at depth M − j on −5, and long steps follow. At x every ghost term is bounded independently of M: for g ≠ −5·2ʲ, v₂(x − g) is fixed once M is large, and at −5 it's 0. At y = R^N x (N = nW ≥ j, fixed), the −5 term is a·(M − j − 3(N − j)), and every other term is bounded. Size drops by at most j bits. So Φ(y) − Φ(x) ≥ a·M − C(G, N, B) → +∞ as M → ∞. Contradiction. ∎

**Checked:** 60 random configurations, each with up to 4 extra rational or integer ghosts, weights in {−0.3, 0, 0.01, 0.04, 0.05, 0.06, 0.2, 1}, W ≤ 12 and B ≤ 5. Every one got an explicit witness with window drift > 2B + 5 (`raw/E2.txt`). The case split sits at **0.05664 = log₂(9/8)/3**, the same constant as Build 270's Horn 2.

**What it adds to Build 270:** Horns 1–2 there handled two ghosts with linear weights. This handles any finite ghost set, any signs, and shows the "size-aware cap" changes nothing. **It does not touch windows that grow with size** (about one step per bit). That's Build 270's surviving certificate, and its residual is still the forced-continuation statement. So the "Recharge Obstruction" is a genuine proved no-go for the fixed-window class. Audit 269's actual move, the delayed one, was already run and relocated the lock rather than breaking it.

### E2.3 Φ jumps at every ghost transition (α = β = 0.06, all x < 2²⁰; MEASURED)

| transition | max ΔΦ | at x |
|---|---|---|
| L → L′ (handoff −5 → −9) | **+1.070** | 932059 |
| L′ → L (handoff −9 → −5) | +0.890 | 116503 |
| S → L / S → L′ (entry by UD) | +0.665 | 1048569 / 349513 |
| H → L / H → L′ (entry by halving) | +0.260 | 1048566 / 1048558 |
| L → L, L′ → L′ (inside a run) | ≤ +0.016, only for x < 100 (the carry log₂(1 + c/9x)) | 55, 59 |

The culprit 932059 is the same edge Build 270 printed (932059 → 2²⁰ − 9). Inside a run, Φ falls by 0.18 − 0.17 every step. **Every positive spike is an entry or a handoff: a recharge.** On 2³² starts the largest one-step ΔΦ is +1.79 (`raw/SCAN_b32_2p32.txt`), and it grows like 0.06·log₂x.

### E2.4 The 3x+1 side (MEASURED; x < 10⁷)

3x+1 has one ghost for its runs of U, namely −1. A climb from odd x lasts exactly v₂(x+1) steps (verified for every odd x < 10⁷; longest 23 at 2²³ − 1). It exits to 3ʳu − 1, which is even, and the number of forced halvings that follow is exactly geometric(½): 2,499,997 / 1,249,995 / 625,005 … for 1, 2, 3 …. There's no relay partner at this level: a 3x+1 handoff always passes through at least one D. Recharge onto −1 is by halving, from x = 2ᴺ − 2. Every start below 10⁷ drops below itself. The worst is 246 steps with 155 U at x = 8,088,063, and the highest U-per-bit ratio is 7.01 at x = 1,126,015. The seam exits 2ᵀ − 1 climb exactly T steps to 3ᵀ − 1, then need 8, 34, 79, 144 and 506 further steps to get back below 2ᵀ − 1, for T = 10, 20, 40, 80 and 160.

---

## E3. #406 weight 6

### E3.0 Anchors (COMPUTER-ASSISTED)

Representations 2ⁿ = 1 + (w−1 powers 3ᵉ with e ≥ 1, repeats allowed), for n ≤ 40:
- **w = 4:** 2⁴ = 1+3+3+9 and 2⁶ = 1+9+27+27 are anchors; 2⁸ = 1+3+9+243 is the real solution.
- **w = 6, exactly the brief's five:** 2⁴ = 1+5·3, 2⁶ = 1+3·3+2·27, 2⁶ = 1+4·9+27, 2⁸ = 1+4·3+243 and 2⁸ = 1+3+9+3·81.
- **w = 8:** five more.

**Anchors exist for every even w from 4 to 86 using n ≤ 8 alone** (split (2ⁿ − 1)/3 into w − 1 powers of 3; splitting 3^(e+1) into three 3ᵉ adds 2 terms). The same works for every even w with larger n.

### E3.1 Sequential pinning is reading trits (PROVED)

a_(j+1) = v₃(2ⁿ − K_j), with K_j = 1 + Σ_(i≤j) 3^(aᵢ), is simply the position of the next nonzero trit. That's always "pinned", for free. **The brief's real point is about when it's bounded,** and that happens only where an anchor 2^(n0) − K = 3^(c0)u0 makes the valuation explicit. Checked claims:
- **2^(8+m) − 13 = 256(2ᵐ − 1) + 3⁵**, so v₃ = min(1 + v₃(m), 5) for even m with v₃(m) ≠ 4, and ≥ 5 when 81 | m. **CONFIRMED** (m ≤ 4000). Inside the branch a₁ = 1, a₂ = 2, one automatically has 9 | m, so a₃ ∈ {3, 4} or a₃ ≥ 5. **CONFIRMED.**
- **K₃ = 40 (a = 1, 2, 3) is dead by the parity law** (PROVED; the brief missed this). It has two odd exponents already, but w + 2o ≡ 0 (mod 8) needs o ∈ {1, 5}, and o = 5 is impossible because a₂ = 2.
- **K₃ = 94 (a = 1, 2, 4):** o = 1 forces a₄ and a₅ even. The anchor 2⁸ − 94 = 162 = 3⁴ + 3⁴ lives here; it's the fifth weight-6 anchor.
- **"Once a₃ is fixed, a₄ is pinned too, leaving one free power":** *pinned, yes; bounded, no.* a₄ = v₃(2ⁿ − K₃) is the 3-adic agreement of n with log₂K₃, which is unbounded. That's why Build 280 saw two free powers. E3.4 and E3.5 show how to kill the unbounded tail anyway.

### E3.2 The Repeated-Exponent Anchor Obstruction (PROVED) and how the own places undo it

**Theorem.** If 2^(n0) = 1 + Σ 3^(eᵢ) with repeats allowed, then for every finite set of primes ℓ ∤ 6 there are infinitely many tuples with *distinct* exponents satisfying 2ⁿ ≡ 1 + Σ 3^(aᵢ) mod every ℓ. Take L₂ = lcm ord_ℓ(2), L₃ = lcm ord_ℓ(3), n = n0 + tL₂ and aᵢ = eᵢ + kᵢL₃ with distinct kᵢ.

*Proof:* each term is unchanged mod every ℓ. ∎

So **no congruence covering at primes ≥ 5 alone can ever close any even weight w ≥ 4**, since anchors exist for every even w (E3.0). Checked: the 5 anchors × 16 primes (the primes ≥ 5 of (2³⁶−1)(3³⁶−1), which are 5, 7, 13, 19, 37, 73, 109, 757 and 530713, plus 17, 163, 193, 257, 433, 577 and 65537) × 20 random distinct lifts all pass. The tool is base-generic: in base 5, 2⁴ = 1+5+5+5 and 2⁸ = 1+5+125+125 are anchors too.

**Undoing, at the 2-adic place (PROVED):** a lift changes f(3) by Σ 3^(eᵢ)(3^(kᵢL₃) − 1), and each bracket has v₂ = 2 + v₂(kᵢL₃). Once v₂(L₃) ≥ n0 − 1, v₂(f(3)) = n0 exactly, which contradicts n > n0. The prime 257 (ord₂₅₇(3) = 256) does this for every n0 ≤ 8; checked on 5 × 200 lifts.

**Undoing, at the 3-adic place (the pin):** n = n0 + tL₂ with 3ˢ | L₂ freezes v₃(2ⁿ − K) at its anchor value whenever that value is below 1 + s. **Anchors die exactly where the brief said real size enters: through the own-place valuations.**

### E3.3 Tail sieves with the primes of 2³⁶ − 1 (COMPUTER-ASSISTED counts; answers the brief's question (a))

| tail | conditions | survivors (ordered residue tuples) | random model |
|---|---|---|---|
| a₁ = 1, a₂ ≥ 3 (18 \| n − 2), four free | primes 7, 19, 73 only | 1,080 | — |
| same | 7, 19, 73 + mod 8 | **0** | 1.1 × 10⁴ |
| same | 5, 7, 13, 19, 37, 73, 109 | **0** | 0.11 |
| 9 \| n, five free | 7, 19 (133) | 21,600 = 2 × Build 280's 10,800 ✓ | 2.8 × 10⁴ |
| same | 7, 19, 73 | 4,320 = 2 × Build 280's 2,160 ✓ | 1.2 × 10⁴ |
| same | 5, 7, 13, 19, 37, 73, 109 | **0** | 11.5 |

The doubled counts are because I enumerate the two classes n ≡ 0, 18 (mod 36) separately. They reproduce Build 280's numbers. **So yes: with the 3-adic class of n in hand, the primes of 2³⁶ − 1 do kill both high-v₃ tails.** Neither tail contains an anchor, so E3.2 doesn't forbid it. The interesting one is the first: no prime-only sieve sees it, but adding "mod 8", which is the parity law, kills it outright. Here's the hand proof.

**Hand proof of the a₁ = 1, a₂ ≥ 3 tail with 7, 73 and mod 8 (PROVED).** 18 | n − 2 gives 2ⁿ ≡ 4 mod 7 and mod 73. So the four free powers must sum to 0 mod 7·73. Mod 8, all four exponents have the same parity, so the sum is 3ᵖ·Σ 9^(bᵢ). Now 9 has order 3 mod 7 (values 1, 2, 4) and order 6 mod 73 (values ±1, ±9, ±8, with |value| tied to b mod 3 exactly as 1 ↔ 1, 2 ↔ 9, 4 ↔ 8). Four values of size ≤ 9 sum to 0 mod 73 only if they sum to 0 as integers. Mod 7 forces the multiset of sizes to be {1, 9, 9, 9}, {1, 1, 1, 8} or {8, 8, 8, 9}, and none of those can sum to zero with signs: an odd number of 9s, an odd number of 1s, or an odd number of 8s gets in the way each time. ∎

### E3.4 The K₃ = 94 branch, one a₄ = A at a time (COMPUTER-ASSISTED, A = 6…60)

2ⁿ ≡ 94 + 3ᴬ (mod 3^(A+1)) fixes n mod 2·3ᴬ. Every prime with ord_ℓ(2) | 2·3ᴬ then knows 2ⁿ mod ℓ, hence 3^(a₅) mod ℓ. Primes found below 3·10⁶: 7, 19, 73, 163, 487, 1459, 2593, 17497, 39367, 52489, 71119, 80191, 87211, 97687, 135433, 139483, 209953, 262657, 379081, 472393, 1220347 and 1299079. **All 28 even A ∈ [6, 60] die**, and the kills are periodic in A:
- A ≡ 0 (mod 6): 7 forces 3^(a₅) ≡ 0.
- A ≡ 2 (mod 6): 73 forces a non-power of 3.
- A ≡ 4 (mod 6): 2593 or 17497 does it.

The brief's "infinite branching" is real, but the branch conditions become periodic in A once A passes the depth of the primes used, so one period settles all A. E3.5 makes that systematic.

### E3.5 The level-k pinned sieve and Theorem W6 (COMPUTER-ASSISTED)

**The engine.** A *pattern* at level k is the set E of exponents ≤ k. All the other exponents are > k and free. The pattern forces 2ⁿ ≡ K := 1 + Σ_E 3ᵉ (mod 3^(k+1)). Since 2 generates the units mod 3^(k+1), that is **one class of n mod 2·3ᵏ**.
- For every prime ℓ with ord_ℓ(2) = 2ᵃ3ᵇ and b ≤ k, 2ⁿ mod ℓ is then known up to n mod 2ᵃ, which is enumerated.
- The free exponents matter only mod L = lcm(ord_ℓ(3), 2^(J−2)).
- The conditions are Σ 3^(bᵢ) ≡ 2ⁿ − K (mod ℓ) and ≡ −K (mod 2ᴶ), the latter for n ≥ J.
- If no residue tuple works, the pattern is dead. Survivors get refined to a deeper level.

This is just the brief's sequential pin with every unbounded tail handled at once: the free exponents are residues, not values.

**Certificate** (`scripts/verify_w6.py`, `raw/E3.txt`):

| level k | pattern E (exponents ≤ k) | free | primes | 2-adic | L |
|---|---|---|---|---|---|
| 2 | ∅ (9 \| n) | 5 | 5, 73 | mod 16 | 12 |
| 2 | {1} | 4 | 7, 73 | mod 8 | 12 |
| 5 | {2} | 4 | 13, 109, 3889 | — | 81 |
| 5 | {2,3} | 3 | 109, 3889 | — | 81 |
| 5 | {2,4} | 3 | 73 | mod 16 | 12 |
| 5 | {2,5}, {2,4,5} | 3, 2 | 73 | mod 8 | 12 |
| 5 | {2,3,5} | 2 | 5 | mod 8 | 4 |
| 5 | {2,3,4}, {2,3,4,5}, {1,2,3}, {1,2,5}, {1,2,3,4}, {1,2,3,5}, {1,2,4,5}, {1,2,3,4,5} | 2…0 | 13 | — | 3 |
| 5 | {1,2,4} (home of the anchor 256 = 94 + 81 + 81) | 2 | 3889 | — | 81 |
| 6 | {1,2} (home of the anchor 256 = 13 + 3·81) | 3 | 487, 37, 163 | mod 8 | 486 |
| 6 | {1,2,6} | 2 | 487, 13 | — | 486 |

**Coverage (checked):** every 5-subset of {1, …, 14} matches exactly one row, so the 19 patterns partition all exponent sets. Rows with J ≥ 3 need n ≥ J ≤ 4, and 2ⁿ < 364 for n < 4 anyway.

**Theorem W6.** No power of 2 equals 1 + five distinct powers of 3.

Why the deep rows need the primes they use:
- **3889** (ord₂ = 648 = 8·81) and **487** (ord₂ = 243) are exactly the primes whose order of 2 carries 3⁴ and 3⁵. Those are what separate the pattern's n-class from the anchor's n = 8. For example, 2⁸ ≡ 13 mod 3⁵ but not mod 3⁶, so the level-6 class of {1,2} differs from 8 mod 243, and 2ⁿ ≢ 256 (mod 487). That's the 3-adic undoing of E3.2, as a single prime.
- **13** kills the dense patterns because it sees n mod 3: in the {2,…} branch 3 | n, so 2ⁿ ≡ ±1 (mod 13), while sums of powers of 3 avoid the needed residues.

**Verification, four independent ways:**
1. **Two engines.** `pinsieve281.Sieve` uses combined-modulus meet-in-the-middle, or an exact reachability table when the modulus is small. `verify_w6.check` was written separately: an explicit n representative found by direct search, discrete-log tables per prime, and pairwise compatibility of the resulting congruences. Both give 0 survivors on all 19 rows.
2. **Weight-4 control.** The same engine, with no tuning, re-proves Theorem W4. With J = 9, every pattern dies, so there are no solutions with n ≥ 9. With J = 8, exactly one pattern survives every level, **{1, 2, 5}, which is 2⁸ = 1 + 3 + 9 + 243.** A different certificate from Build 280 (no 193 → 257 cascade).
3. **Planted-solution control.** I generalised the target to c·2ⁿ and found all 111 weight-6 solutions of c·2ⁿ = 1 + five powers of 3 with c < 2·10⁵ and n < 30. Every one survives its certificate row in both engines. That exercised 11 of the 19 rows, including both level-6 rows. **This control caught a real bug in the engine's c-path while I was building it** (a loop variable shadowing c). It was fixed and the c = 1 run re-done; the c = 1 certificate never went through the buggy line.
4. **Brute force:** 2ⁿ ∈ 𝒞₃ only for n = 0, 2, 8 up to n = 3000.

### E3.6 Weight 8 (attempt; MEASURED)

`scripts/w8try.py` with the same prime pools: at level 2, ∅ and {1} die again. At level 5 five patterns are alive: {2}, {2,3}, {1,2}, {1,2,4}, {1,2,3,4} (54 s). I stopped the level-6 refinement after about 25 minutes without a result: the shallow patterns there carry 5 to 6 free exponents, which is outside the fast paths of the engine. **Weight 8 is OPEN.** The engine's cost grows with the number of free exponents (6 or 7 at the shallow levels), and the weight-8 anchors (five below n = 40) each need their own deep separating prime.

---

## Lethal-control gauntlet

| Control | P0 tautology | E1 relay / R₀⁺ | E2 recharge no-go | E3 sieve and anchors |
|---|---|---|---|---|
| **5x+1** | Identity, divisibility and tautology hold on 1,250 segments (922 expanding). | — | **Fires:** −1 → −2 has multiplier 5/4 > 1, so no fixed-window potential, as it must for a map believed to diverge. | n/a |
| **Negative cycles −1, −5, −17 (3x+1)** | Ghosts are these points exactly. | −5 is shared by 3x+1 and B₃,₂ (UUD is untouched by the cooldown); −17 dies under the cooldown (Build 236). | They're real cycles with multipliers 3/2, 9/8 and 2187/2048: the theorem says nothing kills them, correctly. | n/a |
| **B₃** | 1,250 segments (only 4 expanding: B₃ can't sustain 3ᵘ > 2ᵏ). | Bounded in R₀⁺ (Build 280), unlike B₃,₂. | **Silent:** both return branches have slope ¾, so there's no expanding ghost and ψ = 0 certifies. Every y ∈ [4, 10⁵) drops on its first return. Passes. | n/a |
| **B₃,₂ worst-case 9/8 machine** | 1,250 segments. | The subject of E1: runaways t − 5 and t − 9 in R₀⁺; converges below 2³² (COMPUTER-ASSISTED); infinite relay OPEN. | Fires: no fixed window, for any finite ghost set. | n/a |
| **Plain halving** | — | Bounded and non-terminating in R₀⁺ (Build 280). | **Silent:** ghosts 0 and −1 with slope ½; log₂ certifies. Passes. | n/a |
| **Base 4** | — | — | — | No free zone (2ⁿ = 4^(n/2) is one digit; f(0) = 1 is impossible for n ≥ 1). The 3-adic pin has nothing to read. Engine not run. |
| **Base 5** | — | — | — | Anchors exist (2⁴ = 1+5+5+5 and 2⁸ = 1+5+125+125), so the Anchor Obstruction is base-generic (Bucket A). A base-5 level-k sieve was **not run**. |
| **76/5, 251/13** | Identity exact. Their words are contracting (27/32, 243/256), so they're outside the expanding claims, as the brief said. | — | Allowed as ghost points in G (odd denominators). | Analogue: lifted anchors pass every prime ≥ 5 (E3.2); only the own places (2, 3) see them. |

---

## Verdict and Audit 269 placement

### 1. The P0.1 Monolithic-Ghost Tautology Lemma

For any finite word W, D_W x − S_W = 2ᴷ(x − T^K x) (PROVED). The Exit Lemma works because a *repeated* word freezes the ghost while 2^(km) grows. Let the word grow with the orbit and the ghost moves with it (E1.1: trapped in [−9, −5] for B₃,₂ binges), and the divisibility becomes the orbit's own definition. **This is the precise reason the cold-feed weld kills only closed runaways:** it needs a ghost that stands still.

### 2. The B₃,₂ two-ghost relay and the recharge verdict

- B₃,₂ in R₀⁺ is unbounded (PROVED), with runaways t − 5 and t − 9, so B₃,₂ sits one rung above B₃.
- In ℕ, convergence holds below 2³² (COMPUTER-ASSISTED) and is otherwise OPEN.
- The relay algebra is exact (PROVED): one ghost run in seven ends in a free handoff, and handoffs recharge with fresh bits.
- Audit 269's move was already run in Build 270. Its fixed-window form is now dead for **any finite ghost set with any weights** (PROVED: E2.2, Fixed-Window Ghost-Potential No-Go), via the exact recharge law. Its delayed form survives only by relocating the lock (Build 270). **No wall break on B₃,₂.**

### 3. The w = 6 pinning and anchor audit on #406

- Sequential pinning is trit-reading (PROVED). It's bounded only through anchors or through the n-class it induces.
- Anchors block every prime ≥ 5 sieve at every even weight (PROVED).
- The own-place valuations, 2-adic and 3-adic, undo them (PROVED).
- The level-k pinned sieve turns this into **Theorem W6 (COMPUTER-ASSISTED): weight 6 is impossible.**
- Weight 8 is OPEN.

### 4. Status, buckets, closure axis

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Monolithic-Ghost Tautology Lemma | PROVED | D (one finite word) | Explains why the closed side can't be extended by moving ghosts | No: it marks the cell's boundary |
| B₃,₂ cycle-sign theorem | PROVED | closure-assisted (sign + closure identity) | closed | No |
| B₃,₂ in R₀⁺: runaways t − 5, t − 9 | PROVED | meta no-go (a model of digits + discrete order) | closed runaways | No |
| Prefix ghost ∈ [−9, −5] | PROVED | A + B (2-adic agreement vs real position) | finite words | No |
| Relay algebra; handoff fuel law | PROVED; COMPUTER-ASSISTED to 2³² | A (2-adic digits) | finite runs | No |
| Every finite relay word realised | PROVED | A (free zone) | finite | No |
| B₃,₂ convergence below 2³² | COMPUTER-ASSISTED | D | per seed | No |
| Infinite positive relay / B₃,₂ convergence | **OPEN** | — | aperiodic | **This is the empty cell** |
| Recharge law | PROVED | A | one step | No |
| Fixed-Window Ghost-Potential No-Go | PROVED | meta no-go on a candidate class (fixed windows) | — | No: it shuts a door into the cell |
| Anchor Obstruction | PROVED | A (base-generic) | closed (anchors are finite objects) | No |
| Own-place undoing of anchors | PROVED | A + B weld (v₂ and v₃ read as sizes) | closed | No |
| Tail kills (a₁ = 1, a₂ ≥ 3; 9 \| n) | PROVED (first, by hand) / COMPUTER-ASSISTED | D | closed | No |
| **Theorem W6** | **COMPUTER-ASSISTED** | **D, bounded description** | closed (finite certificate for all n) | **No** |
| w = 8 | OPEN (5 patterns alive at level 5) | — | — | — |

### 5. Standing benchmarks

| Benchmark | Value | After Build 281 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 unconditional count | ≤ 2N^(log₃2) | unchanged |
| **#406 weight floor** | weight ≥ 6 (Build 280) | **weight ≥ 8 (new, COMPUTER-ASSISTED)** |
| B₃,₂ convergence range | 2¹⁶ (Build 270) | **2³²** |
| Wall break | — | **No** |

---

## Corrections recorded

1. The "same-sign non-cancellation inequality" is the tautology T^K x ≥ x + 1, as the brief itself caught.
2. "In ℕ every B₃,₂ orbit converges" is unproved; it's verified below 2³² only.
3. The recharge example x = (2^V − 21)/3 is never an integer. The correct entry is x = 2ᴺ − 7, with depth N − 2.
4. The min(v₂, log₂) cap in Φ is vacuous on positive integers (the cold-feed weld). Φ is Build 270's Horn-2 potential.
5. "Audit 269's last untested move" was already run, in Build 270.
6. "Once a₃ is fixed, v₃ pins a₄, leaving one free power" is pinned but not bounded. The unbounded tail is what Build 280's "two free powers" meant. It dies to the level-k sieve, not to pinning alone.
7. The K₃ = 40 branch dies by the parity law (missed by the brief).
8. Volume 3's "negatives fall into 0, −5, −9" is the same B₃,₂ as the brief's. There's no definition conflict.

## On the bench

1. **Weight 8 with the level-k sieve.** Five patterns are alive at level 5. Each weight-8 anchor needs a prime whose order of 2 carries enough 3s to separate its n-class. Does the certificate stay finite as w grows, and does its depth grow like log w? An unbounded weight floor W(n) → ∞ would be a genuinely new pointwise #406 statement, though still on the closed side.
2. **The relay in the midpoint frame.** Is there any delayed quantity, in the frame u ↦ round(9u/8), that can't be recharged by a single step? E2.1 says no fixed linear combination of 2-adic depths works. The only candidates left read about log y steps at once, which is Build 270's survivor.
3. **A base-5 level-k sieve,** as the control the gauntlet still marks "not run".
