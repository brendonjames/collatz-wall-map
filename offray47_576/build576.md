# Build 576: the lone 47 is one number, and it dies at L = 120 wherever we've looked

**Short version: I re-ran 549's chain on the 47 cell, (c, t) = (531,440, 62,157), at threshold 48, and dumped every survivor. It reproduces 549 exactly: 14 → 909,104 → 924 residues, 1,188 (n, D) pairs, floor 47. Then I took the survivors apart in exact Python. **The 47 isn't a family of coincidences. It is a single number.** All 924 survivors share one residue n mod o_108, and at that residue the L = 108 bound at upper-zero offset e = 22 is exactly 47. Every survivor's joint bound is that same 47. The other moduli just failed to push higher: the 60 and 90 stages only ever *kept* lifts whose own bounds were ≤ 47. So the question "is the 47 structural?" turns into "does any lift of that one class survive one more independent modulus?" I computed o_120 exactly (3^120 − 1 splits into cyclotomic pieces all under 2^51) and ran a class-mode kill test at L = 120. The 924 residues fall into 132 classes mod gcd(Mod, o_120), and each class has 2,111,320,219 lifts. In the 25-minute slice, **34 of the 132 classes finished, and every one died: 0 survivors in 71.8 billion lifts, every bound ≥ 48.** Those 34 classes cover 236 of the 924 residues. The other 98 classes are OPEN, but nothing so far looks structural, and the run is checkpointed.**

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `offray47_576/`. Read-only deps: `floors54_c_549/` (the engine and its archived logs), `floors50_421/` (the cell definition), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C ran only in `/tmp/b576_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/offray576.c` (+ `cold405_copy.h`) | `coweight549.c` plus two additions: a dump of the final survivors (env DUMPFIN), and a KILL mode that scans every lift of a class at one new modulus and counts values with a bound under threshold. |
| `scripts/order576.py` | Exact o_L by cyclotomic splitting and full factorization. It reproduces 549's o_60, o_90, o_108 and gives o_120 = 195851919820989518578800. |
| `scripts/p576.py` | Exact diagnosis of the survivors. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify576.py` | Fresh-code verifier. |
| `raw/chain_TH48.txt`, `raw/surv90.txt.gz` | The chain log and the 924 survivors (n mod Mod, clock indices, bounds). |
| `raw/classes120.txt`, `raw/kill120.txt`, `raw/open120.txt` | The 132 classes, the 34 finished kill lines, and the 98 open classes (the resume list). |

---

## A1. What the 47 actually is (COMPUTER-ASSISTED, exact)

Recall the bound. For each modulus 3^L − 1 and each upper-zero offset e, B_L(e) = (13 − wt K) + S3(Q_e − (2^n − K) mod 3^L − 1), where S3 is the ternary digit sum. The cell's floor is the minimum over D of the maximum over L. A survivor needs every B_L < 48.

Re-reading the 1,188 surviving pairs in Python:

- Every pair has joint bound exactly 47, and every stored bound matches the Python recomputation.
- **B_108 = 47 at every pair**, always at offset e = 22 (that is, D ≡ 35 mod 216).
- **All 924 residues are the same mod o_108**: n ≡ 22800602558982858254. So B_108 is literally the same number every time.
- The other bounds sit just under the line: B_72 = 43, B_78 = 43 and B_54 = 41 at every pair, while B_48, B_60 and B_90 sit between 41 and 47.
- At L = 108 the remainder V has exactly 35 nonzero trits out of 108 and a run of 16 zero trits. A uniform residue would have about 72 nonzero trits. That's what a bound of 47 looks like up close: one sparse remainder.

So the lone 47 is one sparse remainder mod 3^108 − 1, at one class of n and one offset, plus the lifts that happened to stay ≤ 47 under 60 and 90.

## A2. Is it structural? The independence test (MEASURED, then COMPUTER-ASSISTED)

If the remainders at different moduli behave independently, the survival rates should look like tail probabilities of a digit sum. At L = 90 a random 90-trit remainder sums to about 90, with spread about 7.7. The chance it comes in at 47 or under is about 10^−8. The measured L = 90 survival rate was 924 / (909,104 × 59,225) ≈ 1.7·10^−8. That's the same ballpark. On that model, L = 120 (mean 120, spread about 8.9) passes a lift with probability around 10^−16. With 2.1·10^9 lifts per class, a class surviving would be a 10^−7 event, unless something structural holds the remainders down.

A structural 47 would show up as surviving lifts. In the 34 finished classes there are none: **71,784,887,446 lifts, 0 with B_120 < 48**. The verifier re-checked 240 random lifts in Python, and every one has B_120 ≥ 48. (COMPUTER-ASSISTED)

## A3. No free modulus in reach (COMPUTER-ASSISTED)

Before paying for lifts I checked every L = 100..121: does 2^(Mod·F) ≡ 1 mod the odd part of 3^L − 1 for some F ≤ 4,096? Only L = 108 qualifies, and it's already used. So there is no cheap extra modulus in the engine's range, and L = 120 has to be paid for in full (F = 2,111,320,219 per class).

## Where it broke

The wall. Each class takes about 45 s on 4 cores, and 132 classes need about 99 minutes. The slice did 34. `raw/open120.txt` lists the other 98 in the exact input format of KILL mode, so a resume is one command. If all 132 die, the 47 cell clears 48 and the off-ray floor reaches D − 48. Engine caveat: the u192 residue arithmetic caps L at 121, so L = 144 and above need a wider engine.

## Honest tag table

| claim | status |
|---|---|
| the 549 chain reproduced (924 residues, floor 47) | COMPUTER-ASSISTED |
| the 47 is B_108 = 47 at one class mod o_108, offset e = 22 | COMPUTER-ASSISTED (exact Python) |
| o_120 exact | PROVED (factorization with exact prime tests) + regression on o_60, o_90, o_108 |
| 34/132 classes (236/924 residues) killed at L = 120 | COMPUTER-ASSISTED |
| survival rates fit independent digit-sum tails | HEURISTIC |
| 98 classes at L = 120; the 47 cell as a whole | OPEN |
| off-ray co-weight ≤ D − 48 | OPEN |
