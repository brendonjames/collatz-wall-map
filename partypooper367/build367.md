# Build 367: The arithmetic-geometry party-pooper suite

Folder: `/mnt/project-files/partypooper367/`.

Deliverables:
- `ARITHMETIC_GEOMETRY_GAUNTLET.md`, the standalone 15-minute read;
- `shtuka_gauntlet.py`, the 20-check standard-library grader;
- this file;
- `scripts/`;
- `raw/`.

Synced from disk:
- `frobmod366/build366.md`;
- `projprox365/build365.md`;
- `radheight364/build364.md`;
- `xray322/UNIVERSAL_SEAM_SPEC.md` and `xray322/universal_seam.py`;
- `harness294/MASTER_BRIEF_278_360.md` (the newest brief on disk; 361–366 had not been folded in yet);
- `threeswitch335/scripts/verify_threeswitch.py` and `mkbrief335.py`.

## The short version

- **The grader runs: 20 of 20 in 0.65 s, standard library only** (`raw/VERIFY_gauntlet.txt`). Factorizations of large numbers ship inside the file as certificates. Each one is re-verified at run time: the product must match, and every factor must pass a 13-base strong probable-prime test, which is a primality proof below 3.3·10²⁴. 658 numbers are re-verified. 49 factors are larger than that bound and are strong probable primes.
- **The four oracles win exactly where something is frozen.** Each of these is a real closure, CONDITIONAL on the oracle:
  - radical height closes R = 1 (rad 6) and the fixed gap 2ʲ − 3ᵇ = 5 (rad 30);
  - projective proximity closes every fixed dimension, because m_S + h_K = +1·h exactly at {2,3}-unit points;
  - the modification bundle closes contraction, because det 2/3 kills every integral (2,3) relay by log_{3/2}|z₀| + 1 steps.
- **They bounce off every unbounded problem, for four proved reasons:**
  - truth immunity plus a relay value below the walls (0.949 / 5.69 on B₃,₂);
  - the dimension wall (h/w → ∞ on positive non-degenerate {2,3} points);
  - the eternal twin (every B₃,₂ orbit is a prefix of an orbit that never dies, with identical multiplicative data);
  - a critical tube with approximation exponent 0.054.
- **Four corrections to the brief's numbers**, all checked in G7 and G8:
  - C2 is **0.730423 / 4.382536**, not 0.730419 / 4.38251;
  - the 5/4 ratio is **0.878235 / 5.269412**, not 0.8783 / 5.2697;
  - "every trajectory identity has q < 1" fails exactly once in the grader's set: 3x+1 from 27 lands on 3⁴¹·27 + C = 2⁷⁰ with **q = 1.000099**. That is above 1 by a hair, so the oracle (1 + ε) is not contradicted, but the strict claim is false;
  - the relay value 6/(2 − κ) is a proved *floor* for σ, and a ceiling only under near-squarefreeness.
- **The master brief and challenge are synced through 367.** `harness294/MASTER_BRIEF_278_367.md` adds Builds 361–367: intro bullets, four benchmark rows, catalog entries 81–87, an Audit 269 block, file rows and the harness table. `BLINDSPOT_CHALLENGE.md` gets a Build 367 sync note with the trajectory ceiling, the w = O(n/log n) witness barrier and five new automatic rejections (a pre-367 copy is in `raw/`). All three harnesses pass: blindspot SELFTEST PASSED, `verify_threeswitch.py` 50/50, gauntlet 20/20.

---

## P0. Premise and disk-sync checks (`scripts/p0_367.py`, `raw/P0.txt`)

**P0.1 numbers from 364–366, re-derived.**

| quantity | brief | recomputed | verdict |
|---|---|---|---|
| B₃,₂ quality / ratio, log 9/log(81/8) | 0.949122 / 5.69473 | 0.9491220 / 5.694732 | ✓ |
| C2 quality / ratio | 0.730419 / 4.38251 | **0.7304227 / 4.382536** | brief off in the 6th digit |
| 5/4 quality / ratio | 0.8783 / 5.2697 | **0.8782354 / 5.269412** | brief off in the 4th digit |
| Split 1, n ≤ 64 (364 raw) | "typical q ≤ 1.05" | mean 0.974, median 0.978, max 1.137 (n = 18), 86% at q ≤ 1.05 | typical ✓, not every n |
| Split 3, n ≤ 64 | "typical q ≤ 1.05" | mean 0.959, median 0.970, max 1.273 (n = 8), 94% at q ≤ 1.05 | typical ✓ |
| (w + 1)h − w h = +1·h | exact | exact (365 P0, 0 errors; G3, G11) | ✓ |
| #406 per-term height | 2.20 | 1/0.315 = 3.1746 bits = 2.2005 nats | ✓ |
| greedy h/w | grows ≳ c log w | n/w = 3.33, 9.43, 12.05, 16.00 at n = 20, 10³, 10⁴, 10⁵ (365 raw) | MEASURED ✓ |
| half-tube criticality 3ᴺ·2⁻ᴺ·(2/3)ᴺ = 1 | exact | exact for N < 400 | ✓ |
| prefix-ghost exponent | 0.054 | log(9/8)/log 9 = 0.05361 | ✓ |
| 366 twin prefix, curve-ratio fit | — | champion 78 steps = twin prefix; ρ 3.328 against a floor of 3.314 | ✓ |

**P0.2 name scanner (`scripts/namescan367.py`).** It strips code blocks and backticks, then searches for 70 name stems: the 335 list plus the campaign list, with a whole-word guard for short stems that hide inside ordinary words. The scanner was itself tested on a planted line, where it caught 4 of 4 names. Results:
- `ARITHMETIC_GEOMETRY_GAUNTLET.md`, `build367.md`, `MASTER_BRIEF_278_367.md` and `BLINDSPOT_CHALLENGE.md`: **0 hits**;
- the generator `mkbrief367.py` also refuses to write the brief if any name survives.

One honest note on names: the file `shtuka_gauntlet.py` keeps the name the brief asked for, so it only ever appears inside backticks. In prose, Oracle IV is the "rank-2 modification bundle".

---

## E1. The grader (`shtuka_gauntlet.py`, `raw/VERIFY_gauntlet.txt`, `raw/AUDIT_scorecard.txt`)

| check | what it verifies | result |
|---|---|---|
| G1 | R = 1 closes under Oracle I | n ≤ 3000: only n = 0, 2; a fake D = 1000 has q ≈ 613 |
| G2 | fixed gap 2ʲ − 3ᵇ = 5 | j ≤ 3000: (3, 1), (5, 3); rad = 30 |
| G3 | proximity identity at fixed w | exact on 6 points (w up to 32); w = 3 last solution n = 8 |
| G4 | contractive kill | 3 ≤ \|z₀\| ≤ 5000 within the bound (max excess −0.71); 10³⁰ + 7 at t = 170 ≤ 171.37 |
| G5 | #406 splits, n ≤ 64 | Split 1 mean 0.974, max 1.137; Split 3 mean 0.958, max 1.273 |
| G6 | four terms, two growing gaps | 12 identities, q 0.356 to 0.436 |
| G7 | relay values < 1, < 6 for every p > q | 1042 pairs; 0.949122 / 5.6947, 0.730423 / 4.3825, 0.878235 / 5.2694 |
| G8 | trajectory identities | 127 identities on 5 orbits; one exception, 27's landing at q = 1.000099 |
| G9 | 3ᵖ + 1 ∈ C₃ | 39 primes p ≤ 199, max q 0.9981 |
| G10 | positivity ⇒ non-degenerate | 86,726 subsets, 0 vanishing |
| G11 | proximity identity on mixed points | w = 18, 40, 106: exact |
| G12 | greedy n/w | 5.00, 6.25, 9.43, 10.96 at n = 60, 200, 1000, 4000 |
| G13 | signed cascade | h/w = 8.81, 12.85 bits ≥ 3.786 |
| G14 | prefix-ghost exponent | μₜ 0.049 to 0.104; asymptotic 0.0536 |
| G15 | criticality | exact for (3,2), (9,8), (5,4), N ≤ 300 |
| G16 | integrality equivalence | 450 orbits plus 3000 words; end-integral ⇒ prefix-integral |
| G17 | C2 eternal integrality | 15 seeds × 200 steps; same legs and det sign as B₃,₂ |
| G18 | 5x+1 cycles as periodic bundles | 13 and 17: 7 steps, det 125/128, fixed |
| G19 | the sliver | B₃,₂ 2ᵏ of 8ᵏ (k ≤ 5); C2 all odd (k ≤ 12); real side 8/9 |
| G20 | three switches | C1 base 4; C2 twin prefix; C3 ghosts and −5 + 8ᴷt |

**A small new proof inside G16 (PROVED).** If z₀ ∈ ℤ and zₜ ∈ ℤ, then every intermediate zⱼ is integral. The reason is that pᵗz₀ + Cₜ = p·(pᵗ⁻¹z₀ + Cₜ₋₁) + d·qᵗ⁻¹, and p is a unit mod q. So "holomorphic at the end" already means "relays every step". The grader checks it on 3000 random words.

**Timing.** Total 0.65 s. The slowest checks are G16 (0.15 s) and G12 (0.13 s).

## E2. Documents and sync

- `ARITHMETIC_GEOMETRY_GAUNTLET.md` covers: the board, the four oracles, the four wins (G1–G4), the four party-pooper theorems A–D with witnesses, the scorecard, how to run the grader, corrections, and the Audit 269 placement.
- `harness294/MASTER_BRIEF_278_367.md` is generated by `scripts/mkbrief367.py` from 278_360, which stays unchanged on disk.
- `harness294/BLINDSPOT_CHALLENGE.md` gets a "Sync note, Build 367" appended by `scripts/syncblind367.py`. The pre-367 copy is `raw/BLINDSPOT_CHALLENGE_pre367.md`.

## Controls

Every lethal control the brief listed is a grader check:

| control | grader check(s) |
|---|---|
| R = 1 | G1 |
| fixed gap | G2 |
| fixed w | G3 |
| C1, base 4 | G20 |
| C2, eternal odd relays and the 9/8 twin | G17, G20 |
| C3, ghosts −5 and −9, and the polynomial −5 + 8ᴷt | G20 |
| 5x+1 cycles 13 and 17 | G18 |
| 5x+1 divergent seed 7 | G8 |
| positive {2,3}-unit witnesses | G10–G12 |

Harnesses, with output in `raw/`:
- `blindspot_harness.py --selftest`: SELFTEST PASSED;
- `verify_threeswitch.py --verify`: 50 of 50 in 3.54 s;
- `shtuka_gauntlet.py --verify`: 20 of 20 in 0.65 s.

## Audit 269 placement

| bucket | items |
|---|---|
| **A** (proved) | oracle closures of R = 1, fixed gaps, fixed w, contraction (conditional on each oracle); truth immunity; σ floor with limit 6/(2 − κ) < 6; the proximity identity; positivity ⇒ non-degenerate; w(n) = o(n); the eternal twin and the blindness corollary; end-integral ⇒ prefix-integral; criticality; the prefix-ghost rate |
| **B** (computer-assisted) | the 20 grader checks and their certificates |
| **C** (measured) | split, trajectory and four-term qualities; greedy n/w; μₜ |
| **Open** | the empty cell: whether a positive integer keeps v₂(zₜ) = 1 forever under z ↦ (9z ± 2)/8 (and the other unbounded cells) |

## Status ledger

| claim | tag |
|---|---|
| G1–G4: the oracles close R = 1, the fixed gap, fixed w and contraction | PROVED reduction, CONDITIONAL on each oracle; COMPUTER-ASSISTED windows |
| relay values log p/log(p²/q) < 1, 6 log p/log(p²/q) < 6 for all p > q | PROVED |
| σ ≥ squarefree value at every step; equality in the limit | PROVED floor; CONDITIONAL ceiling |
| brief constants for C2 and 5/4 | corrected (G7) |
| q < 1 on every grader trajectory identity except 27's landing (q = 1.000099) | COMPUTER-ASSISTED |
| positive decompositions are non-degenerate; w(n) = o(n); C(w)/w → ∞ | PROVED |
| every B₃,₂ orbit is a prefix of an eternal TWIN orbit | PROVED |
| end-integral ⇒ prefix-integral for coprime p, q | PROVED |
| grader 20/20 in 0.65 s, standard library only | COMPUTER-ASSISTED (49 factors are strong probable primes above 3.3·10²⁴) |
| the empty cell | OPEN |

## Files

- Top level:
  - `ARITHMETIC_GEOMETRY_GAUNTLET.md`;
  - `shtuka_gauntlet.py`;
  - `build367.md`.
- Scripts:
  - `p0_367.py`;
  - `mkcerts367.py` (offline certificates, uses the 364 timed factoring);
  - `gauntlet_body.py` plus `assemble367.py` (pack certificates into the grader);
  - `namescan367.py`;
  - `mkbrief367.py`;
  - `syncblind367.py`.
- Raw:
  - `P0.txt`;
  - `certs367.json`;
  - `mkcerts.log`;
  - `VERIFY_gauntlet.txt`;
  - `AUDIT_scorecard.txt`;
  - `HARNESS_blindspot_selftest.txt`;
  - `HARNESS_threeswitch_verify.txt`;
  - `BLINDSPOT_CHALLENGE_pre367.md`;
  - `NAMESCAN.txt`.
- Also written: `harness294/MASTER_BRIEF_278_367.md` (new) and `harness294/BLINDSPOT_CHALLENGE.md` (sync note appended).
