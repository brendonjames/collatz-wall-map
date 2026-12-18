# Build 513: Key 6.1. Builds 505–512 are folded into one referee: 150/150 checks in about 0.8 s of CPU, with Key 6.0's whole arena imported read-only underneath. The score holds at strict 5/7, workshop 6/7. What changed is that each half-lock's open sentence now comes down to one number, and on this bench the two numbers are the same question

Folder: `key61arena513/` (`KEY6_1_SPEC.md`, `scripts/`, `raw/`, this file).

**Read-only deps used:** `key6milestone500/` (the Key 6.0 arena, imported as layers 1–3, which in turn imports Key 5.0's arena and the seam checks), `cubemitm508/`, `multistepneff509/`, `hypercarry510/`, `hullseries511/`, `occupancylock512/`, `halfk24close_505/`, `sixbitclose_506/`, `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `key61arena513/` was written. Python ran as `python3 -I -B` with bytecode writing switched off inside the referee too. After the runs, no `.pyc` appeared anywhere in the imported folders (checked by `verify513.py`).

| file | what it does |
|---|---|
| `KEY6_1_SPEC.md` | The spec sheet: machines, Lock 5a and Lock 5b part tables with tags and arena check ids, the companion flags, and the score. |
| `scripts/key61_arena.py` | The referee. `--verify` runs layers 1–3 (Key 6.0, 112 checks) and layer 4 (38 checks: 11 for Lock 5a, 9 for Lock 5b, 2 flags, 7 verifier files, 7 lethals, the score, the CPU bar). `--full` adds the harness selftest and name scans of the spec and this file. |
| `scripts/verify513.py` | Runs both modes, checks the counts, the CPU bar, the bytecode hygiene and the name scans, and writes `raw/verify.txt`. Raw outputs are in `raw/key61_fast.txt` and `raw/key61_full.txt`. |

---

## The short version

### 1. What the referee checks

**Layers 1–3 (112 checks, imported, untouched):** everything Key 6.0 checked. That covers locks 1–4, Lock 6, the seam locks, Key 6.0's own 5a/5b parts, flags and lethals. The only things left out are Key 6.0's scoreboard and its CPU bar. This file re-scores the whole run and times it end to end.

**Layer 4, Lock 5a (11):**
- **Live:**
  - the ladder to K = 62 (m₆₁ and m₆₂ replayed, m₆₁ − 8^10 fails, slope 1.997 over K = 20..61);
  - the 3-adic mirror cube (exactly 2^n backward-integral residues mod 9^n, n ≤ 4);
  - the carry-relay identity on 469 steps;
  - −117/17 as a free period-2 point;
  - the all-s floor on every record K = 20..61 at its own switch count;
  - the K = 22 record's 18-step periodic shadow, with its T computed exactly.
- **Stored:** the 2^108 certifier (K_max(36) = 56, 20/20 agreement), the hull census, the 399-pair floor table, and the 34,764 shadow windows.

**Layer 4, Lock 5b (9):**
- **Live:**
  - the minimal period of M₂ is exactly 32 (16 fails);
  - the drain recursion on a fresh depth-11 tree, on both B₃,₂ and the ghost.
- **Stored:** the 509 polynomial identity, the 167×+ occupancy separator, the k = 1 regression and the closed k = 2..4 profile certificates, the bridge, the exact recursion and telescoping, and the triangle injection constant (3.94 against 1.9·10²²).

**Flags and verifiers (9):**
- H_max(24) = 275 with conservation on every weight (505);
- a live recount of the 22 six-bit weight-3 values (506);
- the stored verifier files of 505, 506 and 508–512 all pass.

**Lethals (7):**
- B32P's ghost kills the s = 0 floor (7 + 9 < 64);
- the ghost's shadow integer T is exactly 0 (N = −9);
- m₆₁ ± a nudge fails 61 steps;
- the census's longest outsider dies at step 16;
- the ghost occupancy fails the honest bar;
- offset 6 for 5 breaks the carry identity;
- the ghost injection constant blows the telescoped bound by more than 10⁶.

### 2. The score, honestly

| Key | locks 1–4 | 5a | 5b | 6 | strict | workshop |
|---|---|---|---|---|---|---|
| 6.0 | 4/4 | ½ | ½ | 1 | 5/7 | 6/7 |
| **6.1** | 4/4 | ½ | ½ | 1 | **5/7** | **6/7** |

**No lock moved.** The rule was that 511 or 512 would have to close an all-K or all-d sentence unconditionally, and neither did:

- **511 proved two new unconditional theorems.**
  - The all-s coupled run floor: exponential in K for every fixed number of switches, and super-polynomial even when switches grow like a constant times log K.
  - The anti-periodic-shadow length bound.

  Both are all-K statements, but about *restricted* words: few switches, or locally periodic. The records switch at rate ½ and look like coin flips, so the unrestricted statement (the hull lemma, equivalently K_max(m) < ∞ for every m) stays OPEN.
- **512 proved the drain recursion exactly and measured the injection constant at ≤ 3.94 over the whole depth-30 triangle.** A bound on it that's uniform in d is still OPEN.

### 3. What Key 6.1 adds over Key 6.0, in one paragraph

Key 6.0 could say *where* each half-lock was stuck. Key 6.1 can say what the stuck part *is*, and the two answers turn out to be one answer. On the post-seam side, every unconditional theorem so far runs on positivity (y + e > 0, N > 0). On the pre-seam side, the drain recursion turns occupancy into an injection constant, and the only way to blow that constant up is a cell with infinite free run. A *positive* cell with infinite free run is exactly a counterexample to Lock 5a. So, up to depth-uniformity, **bounded injection on B₃,₂ and no eternal positive free run are the same statement.** The ghost B32P shows the mechanism at both ends: its N is −9 (so the shadow integer T vanishes), and its injection constant is 10²² (one landing on the eternal cell 7, drained forever at weight 1).

---

## Status ledger

| claim | tag |
|---|---|
| Key 6.1 referee: 150/150 checks, 0.75–0.9 s CPU across runs (< 1.5 s); `--full` 153/153 | COMPUTER-ASSISTED |
| Key 6.0 arena imported read-only; no bytecode written into 1–510 | checked |
| Score strict 5/7, workshop 6/7 (unchanged) | asserted by K61-SCORE |
| Lock 5a open sentence: the hull lemma | OPEN |
| Lock 5b open sentence: depth-uniform injection constant | OPEN |
| The two open sentences coincide up to depth-uniformity (an infinite injection needs an eternal cell) | PROVED mechanism (512), not a theorem about depth-uniformity |

---

## Where it breaks, and the next welds

- **The target is now a single equidistribution statement.** Paid children step(z + t·9^d) land in Lock 5a's cube F_r mod 2^(3r−1) at no more than C times its density 4^(−r), for every depth. The two-adic gate data (0.2500 per gate, Build 510) and the triangle constant (3.94, Build 512) are the same fact measured twice.
- **The 5a side needs a counting theorem, not a positivity one.** P0(a) and P0(b) of 511 charge for runs and periods. The missing piece charges for *distinct blocks*, meaning how many length-L patterns the congruence Φ_(<M) + N ≡ 0 mod 8^M can afford. The fair-coin complexity of the records says the answer has to come out at 2 bits per step.
- **The referee has headroom:** about 0.8 s of the 1.5 s budget is used. The next key can add about 40 live checks without restructuring.
