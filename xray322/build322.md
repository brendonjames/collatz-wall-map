# Build 322: The universal seam, X-rayed: one schema, seven walls, four pillars

**Folder:** `xray322/`
- `UNIVERSAL_SEAM_SPEC.md`: the standalone specification (§1 object, §2 instances and controls, §3 seven impossibility theorems, §4 four pillars, §5 summary);
- `universal_seam.py`: the companion verifier, standard library only. `python3 -I universal_seam.py --verify` runs 30 checks; `--list` prints the instance table. Checks T2–T3 import `harness294/blindspot_harness.py` when it is reachable;
- `scripts/mkbrief322.py`: the patcher that turns `MASTER_BRIEF_278_320.md` into `harness294/MASTER_BRIEF_278_322.md`;
- `raw/`: `verify322.txt` (the full verify output), `list322.txt` (the instance table), `selftest322.txt` (the harness self-test).

I synced from disk first: the 320 master brief and its 46-entry catalog, `BLINDSPOT_CHALLENGE.md`, Build 305's digit form, and Build 321's tubes and dictionary.

---

## Headline

1. **The whole campaign fits on one form, and the form is the payload.**
   - An instance is a place p, an expansion rule β = pᵃ/qᵇ, a *proper* digit set D, and a global target 𝒯. The target is Type I (a thin orbit such as {2ⁿ}), Type II (integers on the wrong side of the real line from the sliver set's hull) or Type III (graded by binary weight).
   - The six open problems sit on that form: #406, the B₃,₂ relay, the excursion cone, multi-bit #406, base-5 powers and the 3/2 half tube.
   - So do the three lethal controls: commensurable base 4, the full-alphabet critical 3/2 relay, and the ghost / polynomial completions. **The open instances live exactly in the gap the controls leave: coprime bases, a proper digit set, and a genuinely global target.**
   - This is a schema, not a reduction. Nothing here proves that solving one instance solves another, and the spec says so in its first paragraph.
2. **All 46 catalog barriers (plus Build 321's, now entry 47) sort into seven impossibility theorems, each with a witness that runs in seconds.**
   - The seven walls are algebra, sublinear potentials, one place or sieves, heights, density and spectra, dense meters, and width on critical tubes.
   - Every catalog entry is placed (spec §3.8). Each wall's witness is an explicit object that passes every test the tool class can ask and still gets the wrong answer.
3. **Four pillars survived every wall:**
   - ghost-proof weight trees;
   - exact valuation ceilings;
   - keeping the ghost's phase;
   - a linear look-ahead, with c* = 1.0314078199.

   Each one is PROVED necessary against at least one witness. Whether the four together are sufficient is OPEN.
4. **`universal_seam.py --verify`: 30 of 30 checks pass in about 2 s.** The verifier caught one false claim in its own first draft: the co-weight of 2^(3m+2) − 9 is 1, not 2. That is fixed and recorded (spec Theorem 6).
5. **`MASTER_BRIEF_278_322.md` is written.** It covers 45 builds, the blindspot self-test passes, and the last three person-named labels in the brief's prose are gone (entries 29 and 34). The patcher now refuses to write if any such label is left outside backticks.

No wall broke. The empty cell is still empty.

---

## P0. Premise checks

| Premise in the brief | Verdict | Evidence |
|---|---|---|
| The ℤ₃ sliver tower runs "mod 2, 6, 18, 54" | **True for the moduli** (2·3^(k−1) is the period of 2 mod 3ᵏ). The *counts* at those moduli are 1, 2, 4, 8, and both are recorded | [S1]; direct count to k = 6 |
| "We proved these are all instances of one universal object" | **Reworded.** They share one schema; no equivalence between instances is proved | spec §0, §2 |
| "37+ meta no-go theorems" | **The catalog has 47 entries.** About 35 are no-gos on tool classes; the rest are equivalences, closures and positive tools, and they appear in the pillars | spec §3.8 |
| C2 is "critical, λρ = 1, yet infinite integer survivors" | **True (321, PROVED)** | [C2], [T7] |
| T6 witness: 2^(3m+2) − 9 has small co-weight and relays ≥ m steps | **True with co-weight 1** (the first draft said 2, and the verifier rejected it) | [T6] for m ≤ 79 |
| "Publication-grade", 20-minute read | It is written to be read cold. Whether it is publication-grade is for a reader to judge, not for me to claim | — |

**Names.** The brief's titles name people (for the tubes, the theorems, the tree argument and the analytic tools). As the project rules require, the spec and the brief call each one by its mechanics: "the 3/2 half tube", "finite-branching compactness", "exact valuation rules", "approximation exponent", "moment matrix", "functional-equation repackaging". "Cantor set" is kept as the brief's own term for the sliver set.

---

## E1. The verifier (`universal_seam.py`)

### What it is

The `CantorSeamInstance` class holds (key, name, place, base, digit set, lifts, kept, target, status, open question, control flag), and there are 9 instances: I1–I6 and C1–C3. `--list` prints the table, which is saved in `raw/list322.txt`. The checks come in six families:

| Family | Checks | What they verify |
|---|---|---|
| Slivering | S1–S5 | Exact 2-of-p trees: #406 base 3 (k ≤ 5), base 5 (k ≤ 4), B₃,₂ mod 8ᵏ (k ≤ 5), backward preimages from 1, 5 and 7 (k ≤ 6), B₅ mod 4ᵏ (k ≤ 7) |
| Digit dictionaries | D1–D4 | Base-(8/9) digits give the relay length on 18,384 seeds with 0 mismatches. The ghosts are 0^∞ and 1^∞. The base-(2/3) digits of the critical relay always use the full alphabet. The base-(4/5) digits of B₅ match on 16,384 seeds |
| Instances | I1–I7 | #406 to n ≤ 3000. s_min(1..23) matches 293/319. Full convergence on [10, 2¹⁷). Multi-bit gives 9 pairs. Every arithmetic fact in the weight-2 hand proof holds. The base-5 twin facts hold. On the half tube, the one-piece engine equals a plain rational engine |
| Controls | C1–C3 | 4ᵐ is always base-4 {0,1}. Every odd u relays, and ξ(u)/4 stays out of the gap. −5 + 8ᴷt runs ≥ K steps |
| Walls | T1–T7 | One witness per impossibility theorem (details in the spec) |
| Pillars | P1–P4 | w_hand(1..10) is reproduced, and so are the four valuation rules. The subset-sum residue formula holds for every word with m ≤ 7. c* = 1.0314078199 |

### Scorecard (`raw/verify322.txt`)

| id | result | headline output |
|---|---|---|
| S1 | ok | 2, 4, 8, 16, 32 classes; 2 of 3 per node |
| S2 | ok | 2, 4, 8, 16; 2 of 5 per node |
| S3 | ok | 1, 2, 4, 8, 16, 32 |
| S4 | ok | 2 of 3 per node from 1, 5, 7 |
| S5 | ok | 2 of 4 per node |
| D1 | ok | 18,384 seeds, 0 mismatches |
| D2 | ok | 0^∞ and 1^∞ |
| D3 | ok | full alphabet: nothing sliced away |
| D4 | ok | 16,384 seeds, 0 mismatches |
| I1 | ok | n ∈ {0, 2, 8} |
| I2 | ok | s_min(1..23) = 2 4 4 6 6 8 8 9 10 10 11 11 12 13 14 14 15 16 16 17 17 18 18 |
| I3 | ok | max returns to drop = 13 |
| I4 | ok | 9 pairs, largest 2⁸ + 2¹¹ |
| I5 | ok | 27 → 19 → 7; 7, 73 and 19, 757 all hold |
| I6 | ok | 41 → 13 → 61 holds; twin only 6, 130 |
| I7 | ok | engines agree; record 39 at 8101 |
| C1 | ok | infinite family; 2 not a unit mod 4 |
| C2 | ok | every odd u eternal |
| C3 | ok | every finite depth reachable by integers |
| T1 | ok | runaway affine in t; evaluation tautology |
| T2 | ok | KILLED_BY_GHOST_DRAIN_-5 (bucket A) |
| T3 | ok | anchors at w = 4, 6, 8; 193 → 257 forces 256 \| c against v₂(c) = 7 |
| T4 | ok | K = 4: 58 terms / 51-bit tail; K = 6: 73 / 237 |
| T5 | ok | mod-8 counts 2080 2044 2016 2044 2080 2052 2016 2052; mirror exact |
| T6 | ok | runs = 3, co-weight = 1, relay ≥ m (m ≤ 79) |
| T7 | ok | 8 pieces t = 2…120; width 1.97·10⁻²¹ |
| P1 | ok | w_hand(1..10) = 4 4 7 8 9 10 10 11 13 14 |
| P2 | ok | four valuation rules |
| P3 | ok | subset-sum formula exact, v₂(A_mj) = 2 + 3j |
| P4 | ok | c* = 1.0314078199, θ* = 3.900765 |
| **total** | **30 / 30** | `VERIFY PASSED: 30 of 30 checks`, about 2.2 s |

---

## E2. The spec's summary table (`UNIVERSAL_SEAM_SPEC.md` §5)

| § | Item | Content | Status |
|---|---|---|---|
| 1 | Object | 𝓘 = (p, β, D, 𝒯); seam = sliver set ∩ global target | definition |
| 1 | Sliver towers | 2 kept of 3, 5, 8, 4 per node | PROVED + COMPUTER-ASSISTED counts |
| 1 | Digit dictionaries | relay ⟺ base-(8/9) {0,1}; ghosts 0^∞, 1^∞; 3/2 relay full alphabet | PROVED |
| 2 | Open instances | #406, relay, excursion cone, multi-bit, base 5, half tube | OPEN (finite windows COMPUTER-ASSISTED) |
| 2 | Lethal controls | base 4; full-alphabet 3/2; ghosts and polynomials | PROVED infinite |
| 3 | Theorem 1 | algebra can't see integers (witness −5 + 8ᴷt) | PROVED |
| 3 | Theorem 2 | sublinear potentials die on ghost drains (two-link cycle) | PROVED |
| 3 | Theorem 3 | one place or sieves fooled by anchors (n = 8 copies) | PROVED |
| 3 | Theorem 4 | {2,3} heights superlinear; relay heights = product formula | PROVED |
| 3 | Theorem 5 | statistics exactly uniform, mirrored, phase-blind | PROVED |
| 3 | Theorem 6 | dense meters flat (2^(3m+2) − 9) | PROVED |
| 3 | Theorem 7 | width can't kill a critical tube (C2) | PROVED |
| 4 | Pillar 1 | ghost-proof weight; s_min exact to 78 | PROVED equivalence + COMPUTER-ASSISTED |
| 4 | Pillar 2 | exact valuation ceilings; anchor relays | PROVED |
| 4 | Pillar 3 | ghost phase; subset-sum residues | PROVED formula, MEASURED decay, CONDITIONAL floor |
| 4 | Pillar 4 | linear horizon c* = 1.0314 | PROVED independence, HEURISTIC asymptote |
| — | Empty cell | pointwise, one aperiodic orbit | **OPEN** |

### What the X-ray actually shows

Here's the part I find most useful once everything is on one page. **Each control is one of the three things a proof has to use, turned off:**

- **C1 turns off coprimality.** In base 4, 2 isn't a unit, and powers are {0,1} strings forever.
- **C2 turns off slivering.** The digit set is the full alphabet, so the critical tube has eternal points.
- **C3 turns off "positive integer".** The ghosts and polynomials pass every local test.

**The walls are the tool classes that fail to notice one of those three switches:**
- Theorems 1, 2 and 6 never see "positive integer", so they die on C3.
- Theorem 5 and Theorem 7 never see "proper digit set" pointwise, only on average, so they die on C2 or on the mirror.
- Theorem 3 sees the digit set at one place only, and the anchors fool it.
- Theorem 4 sees coprimality only through heights, and with unboundedly many terms heights grow too fast.

**The pillars are the tools that touch a switch directly:**
- weight touches "positive integer", because a finite-weight branch must freeze onto an actual integer;
- exact valuations touch coprimality pointwise;
- phase touches the ghost-versus-positive split;
- the linear horizon is the size you have to look ahead before "integer" and "ghost" come apart.

So the blueprint really says this: a proof must flip all three switches at once, on one orbit. That is the empty cell rewritten. It isn't a way in. **That combination is OPEN.**

---

## Controls (lethal-control gauntlet)

| Control | Result |
|---|---|
| Commensurable base 4 (C1) | Infinite family. The schema flags it as degenerate: "no slivering" [C1] |
| Full-alphabet critical 3/2 relay (C2) | Infinite: every odd u. Width-only arguments fail here as predicted [C2, T7] |
| Ghost / polynomial completions (C3) | Infinite at every depth. The algebra wall's witness [C3, T1] |
| Planted false claim (T6, first draft) | **Caught**: the co-weight assertion failed on the first run and was fixed to the true value 1 |
| Name scrub | The patcher asserts there are no person-named labels outside backticks. It passed on the 322 brief |
| Harness self-test | `blindspot_harness.py --selftest` → SELFTEST PASSED (`raw/selftest322.txt`) |

---

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| One schema (p, β, D, 𝒯) for 6 open instances + 3 controls | definition | A | — | No (restates it) |
| 47 catalog entries → 7 walls with explicit witnesses | PROVED (each witness) | A (meta no-go) | — | No |
| 4 pillars, each necessary against a witness | PROVED necessity; sufficiency OPEN | A | — | No |
| Three switches: coprime, proper digit set, positive integer | PROVED (by the controls) | A | — | No |
| `universal_seam.py --verify` 30/30 | COMPUTER-ASSISTED | D | finite checks | No |
| T6 co-weight corrected to 1 | PROVED | — | — | No |

---

## Final Build 322 standing benchmarks

| Benchmark | Standing after 322 | Status |
|---|---|---|
| #406 | no 2ⁿ ∈ 𝒞₃ with 8 < n ≤ 10¹¹; weight ≥ 16, co-weight ≤ D − 8, run count ≥ 4, A_Q ≥ 13 on counterexamples | COMPUTER-ASSISTED (+ PROVED pieces) |
| Weight-2 identity 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ | exactly 10, 12, 36 for all exponents; base-5 twin exactly 6, 130 | PROVED |
| Multi-bit #406 | weights 3, 5, 7 empty for all j; weight 4 = {40, 768, 1056, 2304} for i ≤ 300 | COMPUTER-ASSISTED |
| B₃,₂ relay | weight ≤ 49 ⇒ ≤ 78 long steps; s_min exact to m = 78 (48), s_min(79) ≥ 50; w_hand exact to h = 54 | COMPUTER-ASSISTED |
| B₃,₂ excursion | weight ≤ 25 ⇒ drop within 95 returns for every y₀ ≥ 10; every start below 2³² converges | COMPUTER-ASSISTED |
| (4/9, 5/9) tube | empty on [6, 262144] except the cell [122224, 122225], alive at t = 460,050 | COMPUTER-ASSISTED |
| Critical 3/2 tube | never extinct; one eternal point per odd integer | PROVED (control) |
| 3/2 half tube | every ξ ∈ [1, 10¹⁰) leaves within 77 steps | COMPUTER-ASSISTED |
| Rung 3a rate | 0.925936 per trit | PROVED |
| Linear horizon | c* = 1.0314078199 | HEURISTIC asymptote |
| Walls / pillars | 7 impossibility theorems; 4 pillars; 30/30 executable checks | PROVED witnesses |
| **Wall break** | **No** | — |

The empty cell is still empty. What Build 322 adds is a precise list of what a filler must look like: something that uses coprimality, a proper digit set and positivity, all at once, on a single orbit.
