# Build 467: parkfree467, proving the mod-4 tank law, the x₂₅ autopsy, and the park-free B₅ cone

**Read-only deps:** `tankdisp435/`, `sparsetape429/`, `multibinge358/` (the B₅ cone engine was copied, not imported), `reposync411/`, `harness294/`.

## The short version

1. **The 9/8 mod-4 tank law is PROVED for every B ≥ 2.** The counts of C_B mod 4 over all 2^B legal tapes are exactly 2^(B−2) + (x_B + 1, −x_B, −x_B, x_B − 1). There are three pieces:
   - **The mirror.** σ(z) = −14 − z swaps the residues 3 ↔ 7 mod 8 and commutes with the relay. On z ≡ 3 mod 8, T(σz) = (9(−14 − z) + 9)/8 = (−117 − 9z)/8 = σ(T z), and the other branch works the same way. The mirror's fixed point is −7, which sits on the illegal residue 1.
   - **What the mirror does to tanks.** A generic tape with start m ≤ 8^B − 14 has a mirror tape whose start is 8^B − 14 − m, and whose tank is 9^B − 14 − C. Mod 4 that is 3 − C. So the generic tapes pair residues 0 ↔ 3 and 1 ↔ 2.
   - **The two edge tapes.** The only starts in (8^B − 14, 8^B) that survive B steps come from the relay's two negative fixed points, T(−5) = −5 and T(−9) = −9: the all-3 tape (m = 8^B − 5) and the all-7 tape (m = 8^B − 9). Their tanks are 9^B − 5 and 9^B − 9, and **both are ≡ 0 mod 4**. So that pair puts 2 into n₀ and nothing into n₃.

   Put together: n₀ − n₃ = 2 and n₁ = n₂. That is exactly the stated form, with x_B = n₀ − 2^(B−2) − 1. ∎ (B = 1 is the exception: its edge set also holds m = 7.)
2. **The same mirror gives a law for every modulus (PROVED).** For any M:

   n_r − n_(9^B − 14 − r) = [r ≡ 9^B − 5] + [r ≡ 9^B − 9] − [r ≡ −5] − [r ≡ −9] (mod M).

   This was checked tape by tape for M = 8, 16, 72 and 81, B = 2..16. The mod-4 law is the M = 4 shadow of it.
3. **x_B exactly for B ≤ 38, in 8 minutes (COMPUTER-ASSISTED).** The counter only tallies C mod 4. That is 2^39 nodes, run in exact 128-bit arithmetic on 4 threads, and the law holds on every B = 2..38. **B = 25 is the only real surge**, at +4.26·√2^B. Everything from B = 26 to 38 stays within ±0.66·√2^B, and from B = 28 on within ±0.25.
4. **The x₂₅ autopsy: it isn't a few special tapes, it's the whole tape space leaning at once (MEASURED).** Split the B = 25 tilt by 12-digit tape prefix: 2,232 prefixes lean positive and 1,856 lean negative, and half the tilt is spread over 1,362 prefixes. The clue is that **(9/8)²⁵ = 19.0026** is the closest (9/8)^B comes to an integer for any B ≤ 38. The next closest, B = 23 at 15.0144, shows nothing, so it isn't the whole story (HEURISTIC). If it is the trigger, the next comparable boxes would be B = 221 and 314, both far out of reach. B = 35 has a *hidden* resonance: the tilt splits ±52,433 between tapes starting 33/77 and 37/73, but cancels in the total, leaving x₃₅ = −1,178.
5. **Park-free B₅ crossover, now certified exact (COMPUTER-ASSISTED).** I re-ran 358's B₅ pure cone to K = 13 with a hard park cap, and compared it with the uncapped record L_cone:

   | K | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | **12** | **13** |
   |---|---|---|---|---|---|---|---|---|---|---|
   | L_cone (no cap, 358) | 59 | 62 | 77 | 99 | 121 | 137 | 152 | 174 | 211 | 229 |
   | ≤ 2 laps allowed | 28 | 34 | 51 | 76 | 96 | 124 | **152** | **174** | **211** | **229** |
   | **park-free** (no 2 identical cycle laps) | 28 | 34 | 51 | 76 | 96 | 119 | 139 | 164 | **211** | **229** |

   **Strictly park-free words first reach the record at K = 12, and stay there through K = 13. Allowing up to 2 laps, they reach it at K = 10.** This turns 429's single-witness reading ("park-free from K = 12") into an exact certificate. It also explains 429's K = 10 "flip": the K = 10 record needs exactly 2 laps.

## P0: the proof, shop version

**The relay in one line.** Write z = 8u + d. Then d = 3 gives 9u + 4 and d = 7 gives 9u + 9. Two facts follow.
- **Shift rule.** Adding 8^B·j to a start adds 9^B·j to the tank after B steps. The first B digit choices don't see the shift, and each step turns 8^k·j into 9·8^(k−1)·j. So every tape's starts form one class m_t + 8^B·ℤ, and its tanks form C_t + 9^B·ℤ.
- **Mirror rule.** σ(z) = −14 − z conjugates the relay and swaps the two letters. So σ(m_t) follows the mirror tape t′, and its tank is σ(C_t).

To get back into [0, 8^B), add 8^B once for generic starts, or twice for the edge starts in (8^B − 14, 8^B). That gives:
- **generic:** C_t′ = −14 − C_t + 9^B ≡ 3 − C_t (mod 4);
- **edge:** C_t′ = −14 − C_t + 2·9^B.

**The edge starts.** A start in (8^B − 14, 8^B) follows a B-step tape iff the negative number m − 8^B ∈ [−13, −1] does. The legal ones in that window are −13, −9, −5 and −1. −13 and −1 die after one step, while −5 and −9 are fixed points. So for B ≥ 2 the edge set is exactly {all-3, all-7}, with tanks 9^B − 5 and 9^B − 9. Since 9^B ≡ 1 mod 4, both are 0 mod 4.

`scripts/p0_467.py` (`raw/P0_mirror.txt`) checks every tape for B = 2..16: the mirror start, the mirror tank, the edge set, the mod-4 law, and the general-M law for M = 8, 16, 72 and 81. **All pass.** B = 1 is listed as the exception.

**Can x_B be had in polynomial time?** I didn't find a way (OPEN). The tank's residue depends on the *size* of the minimal start, not only on residues, so no finite carry automaton falls out. What the proof does buy is a factor 2: n₃, n₁ and n₂ all follow from n₀.

## E1: x_B to 38 and the autopsy (`scripts/tank467.c`, `scripts/e1_467.py`, `raw/E1_*`)

| B | 25 | 26 | 27 | 29 | 30 | 33 | 35 | 36 | 37 | 38 |
|---|---|---|---|---|---|---|---|---|---|---|
| x_B | **24,660** | 5,371 | 2,212 | −5,716 | −1,939 | 396 | −1,178 | −818 | 512 | 4,955 |
| x_B/√2^B | **+4.26** | +0.66 | +0.19 | −0.25 | −0.06 | +0.004 | −0.006 | −0.003 | +0.001 | +0.009 |

All values match 435 where 435 printed them.

**How smooth the tank law usually is.** The per-prefix tilt has a standard deviation of only 0.01–0.07 of the coin scale for most B ≥ 28. The exceptions are B = 18–20 at about 1.8, B = 25 at 1.32, and B = 35 at 0.79. So the tank residues are far smoother than independent throws, apart from a few boxes.

**The B = 25 tilt is broad, not concentrated.** By first digit it is +24,660 and +24,660, which the mirror forces to be equal. By the first two digits it is +5,460, +19,200, +19,200, +5,460, so every quarter of tape space leans the same way.

## E2: park-capped cone (`scripts/parkcone467.c`, `raw/E2_park_cap{1,2}_K13.txt`)

**The engine.** It is 358's B₅ engine, copied, with one extra state carried through the DFS and both fast-forwards: the last 4 letters plus the length of the current period-4 run. A word is cut, together with its whole subtree, the moment it ends in CAP + 1 consecutive identical laps whose lap is a rotation of `lLLH` (37), `LLlH` (31) or `lllH` (61). This is alignment-free, so it is a bit stricter than 429's lap count.
- CAP = 1000 reproduces 358 exactly for K ≤ 9.
- The cap-1 run took 867 s and the cap-2 run about 15 min, each 0–13 weights in one run.

**Reading.**
- Parking is worth a lot at small weight. At K = 4 the record falls from 59 to 28 without it.
- Allowing 2 laps catches up at K = 10. Fully park-free catches up at K = 12.
- From K = 12 on, the deepest long-step words are aperiodic stitching. The cycle shadowing that dominated 358's low-weight records is just one route to the record, not the only one.
- This matches 429's mechanism: the park is a fixed bonus of about 50 long steps, while stitching buys about 19 per weight bit.

## Controls

- **Brute force:** every m < 8^B for B = 2..6 equals the DFS counts.
- **Regression:** x_B equals 435 on all 10 boxes 435 printed.
- **Lethal control (mirror):** a shifted mirror −12 − z does not commute with the relay.
- **Lethal control (edge tapes):** without the two edge tapes the law would read n₀ = n₃, and every B = 2..38 contradicts that.
- **E2 regression:** with no cap, the engine reproduces 358 for K ≤ 9.
- **E2 independent check:** a separate Python scan confirms every capped record word, K = 4..13, is free of banned laps.
- `scripts/verify467.py` gives **12/12 PASS**. The harness selftest **PASSED**.

## Claim ledger

| Claim | Tag |
|---|---|
| Mod-4 tank law 2^(B−2) + (x+1, −x, −x, x−1), every B ≥ 2 | PROVED (+ tape-by-tape check, B ≤ 16; counts B ≤ 38) |
| General-M mirror law | PROVED (+ M = 8, 16, 72, 81 checked) |
| x_B exact for B ≤ 38; B = 25 the only surge | COMPUTER-ASSISTED |
| Polynomial-time x_B | OPEN |
| x₂₅ tilt is broad across tape space | MEASURED |
| B = 25 ↔ (9/8)^B nearest an integer; next candidates B = 221, 314 | HEURISTIC |
| B = 35 hidden (cancelling) resonance | MEASURED |
| Park-free (cap 1) reaches L_cone exactly from K = 12; cap 2 from K = 10 (through K = 13) | COMPUTER-ASSISTED (exhaustive) |
