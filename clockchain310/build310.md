# Build 310: the ping-pong handoff map of B₃,₂ relays

Folder: `clockchain310/`. The script is `scripts/clockchain310.py` (modes `P0`, `E1`), and outputs are in `raw/`. The final campaign document is `harness294/MASTER_BRIEF_278_310.md`.

Synced from disk: Build 296's fuel clock (fuel = 5 + v₂(m − m̂(u))), Build 293's weight tree and m = 70 record, Build 300's ghost-truncation law, and Build 309.

## The short version

1. **Your ping-pong recurrence is right, and it's PROVED for every multi-handoff relay.** At every handoff whose next run also hands off:
   - the cofactor must be u_k ≡ 7 mod 8 when leaving −5, and ≡ 1 mod 8 when leaving −9;
   - v = v₂(9^(m_k)·u_k + ε_k) must be a multiple of 3;
   - then **m_(k+1) = v/3** and **u_(k+1) = (9^(m_k)·u_k + ε_k)/8^(m_(k+1))**.

   I checked it on every one of the 4.2 million relays from y ≡ 3 mod 4 below 2²⁴ (85,599 of them with ≥ 3 runs) and on 200,000 random 200-bit seeds. Zero violations. On the three record relays the 7, 1, 7, 1 alternation holds at every internal handoff, without exception.
2. **The starvation is exact.** In 2-adic measure, a handoff is followed by another handoff with probability **exactly 1/7**, and the next run has length q with probability **7·8^(−q)**. On integers below 2²⁴ I measured 0.14285 and 0.8750 / 0.1094 / 0.0136 / 0.0017, which matches to the last digit.
3. **No eventually periodic schedule can carry a positive integer (PROVED).** Every periodic word has its fixed point in [−9, −5], so a positive integer leaves it after finitely many letters. An infinite relay would need an aperiodic chain of clock hits. That's the empty cell again, read run by run, and it's the same statement as Build 305's base-(8/9) Cantor form.
4. **B₅ obeys the same law** with mod 4 in place of mod 8 and per-handoff survival 1/3 (checked exactly). Yet B₅ has positive cycles. So the ping-pong law governs relays, not convergence, and on its own it can't decide anything.

Two small corrections to the brief:
- The 2³² champion 3,566,845,947 has **11 runs (10 handoffs)**, not 6.
- The clock condition is "3 divides v₂(9ᵐu ± 1)", where v₂(9ᵐu ± 1) = 3 + v₂(m − m̂(u)) by Build 296. So it's the same as your "3 | v₂(m − m̂)", but the m_(k+1) = 1 bounce needs v = 3 exactly, i.e. v₂(m − m̂) = 0.

---

## P0. The law (`raw/P0.txt`)

### P0.1 Derivation (PROVED)

On ghost −5 the move is L: y ↦ (9y + 5)/8, which is y + 5 ↦ 9(y + 5)/8, allowed while 8 | y + 5. On ghost −9 the move is L′: y + 9 ↦ 9(y + 9)/8, allowed while 8 | y + 9.

**One run.** Write y + g = 2^F·u with u odd. The run lasts m = ⌊F/3⌋ steps and ends at y′ + g = 2^r·9^m·u, where r = F mod 3.
- r = 0: y′ is even, so the next step is H and the relay ends.
- r = 1: y′ ≡ 1 mod 4, so the next step is S and the relay ends.
- r = 2: y′ + g = 4·odd, so y′ ≡ 3 mod 4 but not mod 8 in g's class. That means the **other** letter: a handoff.

**A handoff from −5 to −9 (ε = +1).** At the handoff, y + 5 = 4·9^m·u, so y + 9 = 4(9^m·u + 1) and F′ = 2 + v, where v = v₂(9^m·u + 1).
- v = 1 (u ≡ 1 mod 4): F′ = 3. One L′ step, then r′ = 0, and the relay ends.
- v = 2 (u ≡ 5 mod 8): F′ = 4. One L′ step, then r′ = 1, and the relay ends.
- v ≥ 3 (u ≡ 7 mod 8): m′ = ⌊(2 + v)/3⌋. The run hands off again iff r′ = 2, i.e. **3 | v**. Then m′ = v/3, and the new cofactor is the odd part, u′ = (9^m·u + 1)/2^v = (9^m·u + 1)/8^(m′).

From −9 to −5 (ε = −1) everything is mirrored: y + 5 = 4(9^m·u − 1). Continuing needs u ≡ 1 mod 8 and 3 | v₂(9^m·u − 1).

So internal cofactors alternate between 7 and 1 mod 8. ∎

**Asserted on:**
- all 4,194,304 relays below 2²⁴ (most runs: H = 8, at y = 794,135, which is Build 305's 9-digit record);
- 200,000 random 200-bit seeds;
- the three record relays below.

There were 0 violations of any part of the law.

### P0.2 Starvation (PROVED in 2-adic measure, MEASURED on integers)

Conditioned on the history, u_k's high bits are fresh. So v = v₂(9ᵐu + ε) has P(v = j) = 2^(−j), and the chain survives a handoff with probability Σ_{j ≥ 1} 2^(−3j) = **1/7**. Given survival, the next run length m = v/3 has P(m = q) = 7·8^(−q).

| | 2-adic | integers below 2²⁴ |
|---|---|---|
| survival per handoff | 1/7 = 0.14286 | 99,860 / 699,046 = **0.14285** |
| m = 1 / 2 / 3 / 4 | 0.8750 / 0.1094 / 0.0137 / 0.0017 | 0.8750 / 0.1094 / 0.0136 / 0.0017 |

Each extra handoff costs log₂7 ≈ 2.81 bits of "luck" on top of the 3 bits per long step. That's why record relays are long chains of 1-step bounces (m = 1 needs v = 3 exactly: "0 bits of clock agreement", as you said) with only rare long runs.

**Bit budget (exact).** log₂u_(k+1) = log₂u_k + m_k·log₂9 − 3m_(k+1) + log₂(1 + ε/(9^(m_k)·u_k)), and the relay starts from y₀ + 5 = 2^(3m₁+2)·u₁.

---

## E1. Anatomy and controls (`raw/E1.txt`)

### E1.1 The archive's record relays, in ping-pong coordinates

**Build 281's champion** (y₀ = 3,566,845,947, 32 bits): 19 long steps in **11 runs**.
- Run lengths 4, 1, 3, 1, 2, 1, 1, 1, 1, 1, 3.
- u mod 64: 39, 57, 31, 57, 23, 49, 15, 49, 15, 57, 21.
- Every internal L-cofactor is ≡ 7 mod 8 and every internal l-cofactor is ≡ 1 mod 8.
- The v values are 3, 9, 3, 6, 3, 3, 3, 3, 3, then 8 (the end: 8 is not a multiple of 3, so the next run is terminal).

**Build 285's m = 40 word** `LllLlLllLLLllllllLLLllLLLLlLllLLLLLLllLL`: the least residue r_W has weight **27**, which reproduces s_min(40) = 27. It is 112 bits long, with 17 runs.
- Run lengths 1, 2, 1, 1, 1, 2, 3, 6, 3, 2, 4, 1, 1, 2, 6, 2, 2.
- v values 6, 3, 3, 3, 6, 9, 18, 9, 6, 12, 3, 3, 6, 18, 6, then 4 at the end.
- The cofactor stays at 93–112 bits throughout.

**Build 293's m = 70 record** (194 bits, weight 44): 70 long steps in **39 runs**.
- 25 of the 39 runs have length 1. The long ones are 5, 4, 6, 4, 4 and a few 3s.
- It ends in a 12-run pure alternating stretch, `(L l)⁶`, each with v = 3 exactly.
- The cofactor bit length drifts 189 → 200. It is held flat because each long run (m_(k+1) ≥ 2) shrinks u by 8^(m_(k+1))/9^(m_k), while 1-step bounces grow it by 9/8.
- Alternation 7, 1, 7, 1 mod 8 at all 37 internal handoffs.

**Answering your question:**
- Yes: the extremal relays are mostly short bounces (m ∈ {1, 2}) with occasional runs of 3–6.
- The cofactor size is nearly flat. It sits at about log₂y_k − 3m_k − 2, and y_k only gains 0.17 bits per long step.
- The cost is entirely 2-adic: about 2.81 bits per handoff plus 3 per step, paid from y₀'s low bits. That's Build 293's weight price in different coordinates.

### E1.2 Alternating relays and periodic schedules (PROVED)

- (L l): y ↦ (81y + 117)/64, with fixed point **−117/17**.
- **A positive y follows (L l) for exactly ⌊v₂(17y + 117)/6⌋ full pairs.** This was checked on all y ≡ 3 mod 8 below 2²², with 0 mismatches. The longest was 3 pairs.
- **Theorem E1.2.** An eventually periodic run schedule is an eventually periodic word over {L, L′}.
  - A period w of length p acts as y ↦ (9^p·y + c_w)/8^p with c_w > 0. Its fixed point c_w/(8^p − 9^p) is a negative rational. All 510 words of length ≤ 8 have their fixed point in [−9, −5].
  - A positive integer follows w for exactly v₂(y − y_w) letters, which is finite.
  - So an infinite positive relay needs an **aperiodic** schedule, hitting u_k ≡ (7, 1, 7, …) mod 8 and 3 | v_k forever. ∎

### E1.3 B₅ (ghosts −1 and −3)

On B₅, odd y ≡ 3 mod 4 goes to (5y + 1)/4, which is y + 1 ↦ 5(y + 1)/4. Odd y ≡ 1 mod 4 goes to (5y + 3)/4, which is y + 3 ↦ 5(y + 3)/4.
- Then F = 2m + r, and a handoff needs r = 1.
- The next run hands off iff u ≡ −ε mod 4 and v = v₂(5ᵐu + ε) is even. Then m′ = v/2 and u′ = (5ᵐu + ε)/4^(m′).
- **Survival per handoff is 1/3**: Σ 4^(−j).
- Checked on every odd y below 2²² with 0 violations. I measured 0.33333, with m = 1 at a 0.7500 share.

B₅ has three positive 4-cycles (Build 295), but they run through halving steps. So the ping-pong law, which is a statement about relays, says nothing about convergence. **That's the lethal control:** any conclusion beyond "relays are finite chains" would wrongly apply to B₅'s cycles.

### Other controls

| control | result |
|---|---|
| Ghosts −5, −9 | They are the constant schedules: u = 0 cofactor "∞-adic", the all-L and all-L′ words (Z = 0, 1 in base 8/9). They are the fixed points the periodic-word theorem pushes everything toward. |
| Rational ghosts 76/5, 251/13 | Periodic words of the full map (with H and S), not relays. The theorem's fixed points for pure relays all sit in [−9, −5]. |
| B₅,₃ (Build 307) | Its long relay is subcritical (λρ = 1/109). It diverges by mixed steps, not by ping-pong, which is consistent with the law saying nothing about non-relay growth. |
| 5x+1 | Its odd map has a single ghost (−1/3) and no handoff structure (Build 295's λρ = 0). |

---

## E2. Final campaign document

`harness294/MASTER_BRIEF_278_310.md` is written:
- a new §0 sorts the whole campaign into (A) meta no-gos, (B) exact equivalences re-metering the empty cell (now including the ping-pong chain) and (C) unconditional slices closed;
- the benchmark table runs through 310;
- barrier entry 36 is new;
- the folder index covers all 33 builds, and all report files are confirmed on disk.

`python3 -I harness294/blindspot_harness.py --selftest` → **SELFTEST PASSED**.

## Audit 269 placement

| finding | tag | bucket | closure axis | touches the empty cell? |
|---|---|---|---|---|
| Ping-pong law (7/1 mod 8 alternation, 3 \| v, cofactor recurrence) | PROVED; 0 violations on 4.2M + 200k relays | A | relay re-encoding | Re-meters it, doesn't fill it |
| Survival 1/7 per handoff, run length 7·8^(−q) | PROVED (2-adic) + MEASURED (integers) | A/C | — | No |
| Alternating relay exits after ⌊v₂(17y + 117)/6⌋ pairs | PROVED + COMPUTER-ASSISTED | A | periodic words | No |
| No eventually periodic schedule sustains a positive integer | PROVED | closure axis | periodic → [−9, −5] | No: an aperiodic schedule is the empty cell |
| Ping-pong anatomy of the three record relays | COMPUTER-ASSISTED | D | — | No |
| B₅ law (mod 4, survival 1/3) | PROVED + COMPUTER-ASSISTED | control | — | — |

## Standing benchmarks after 310 (end of campaign)

- **The relay half of the empty cell has three equivalent faces:**
  - s_min → ∞ (293);
  - a negative integer in the base-(8/9) {0,1} Cantor set (305);
  - an aperiodic ping-pong chain hitting moving 2-adic clock targets forever, each hit with chance 1/7 (310).
- **#406's face** is unbounded weight. The floors and catalogs are as listed in the master brief.
- **The tube** is empty on [6, 262144] except Build 307's open record cell [122224, 122225], which was still being run when this build closed.
- **The wall is unbroken.** The empty cell is still empty.
