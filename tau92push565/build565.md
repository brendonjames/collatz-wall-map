# Build 565: the τ push past d = 88 (Lock 5b's carry-tax ladder)

**Short version: no new rung this time, and it's reported straight. The (89, 54) search, the one that decides whether τ_89 is 54 or 55, ran its full 40-minute budget on 4 threads and stopped with 152,962 of its 262,136 depth-18 cones exhausted (285 billion nodes) and no witness. Every finished cone is a checkpointed, exhaustive "no weight-54 path through this prefix", so the next push (Build 591) resumes exactly where this one stopped and repeats nothing. A 10-minute upper-bound probe at (90, 55) found no witness either (12,145 cones exhausted, also checkpointed). The certified state stays where Build 564 left it: τ_87 = τ_88 = 54, 54 ≤ τ_89 ≤ 55, and the unconditional floor τ_d* ≥ 54 for every d ≥ 87. The certifier upgrade did land. It now has an exact k = 6 lookahead table (2^31 entries, sound: 300 sampled entries brute-forced at random lifts, 0 mismatches). It cuts nodes by 29–30%, but it runs slightly slower in wall time because of cache misses on the 2 GB table, so it was tested and not adopted.**

No 6/7 claim. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `tau92push565/`. Read-only deps: `realblock564/` (the base rungs, its certifier and log), `tau86close_516/` (the original certifier `freecap516.c`), `freecap8_478/` (the incumbent table), `reposync411/`, `harness294/`. Nothing outside this folder was written. C was compiled and run in `/tmp` only.

| file | what it does |
|---|---|
| `scripts/freecap565.c` | The certifier: 516's branch-and-bound and k ≤ 5 tables, plus an optional exact k = 6 table, a chained tail bound, a depth-18 cone frontier with per-cone checkpoints and resume, and a wall clock. |
| `scripts/run_tau565.py` | The push driver (the same chaining logic as 564, with an OPEN outcome at the wall). |
| `scripts/p565.py` | Reads the log, re-checks every witness, chains the rungs, summarises the cone checkpoints and the k = 6 regression. Writes `raw/B.txt`, `raw/B.json`. |
| `scripts/verify565.py` | Fresh-code verifier. |
| `raw/tau_push.txt` | Certifier log. |
| `raw/cones/cones_m89_K54.txt`, `raw/cones/cones_m90_K55.txt` | Per-cone checkpoints: one line per exhausted cone. Build 591 resumes from these. |
| `raw/k6_test.txt`, `raw/k6_samples.txt` | The k = 6 regression and 300 sampled table entries. |

---

## B1. The push (COMPUTER-ASSISTED, OPEN at the wall)

The tree is the B₃,₂ relay tree exactly as in 516 and 564. Node image z, coin c = (3 − z) mod 4, digit t ∈ {c, c + 4}, cost popcount(t), next image step(z + t·9^d), with exact 5-limb arithmetic. SAT(m, K) asks for a path of total cost ≤ K that survives m levels.

| run | outcome | cones exhausted | nodes | wall |
|---|---|---|---|---|
| (89, 54) | **OPEN** at the 2,400 s wall, no witness | 152,962 / 262,136 (58.4%) | 285,148,498,071 | 2,400 s |
| (90, 55) | **OPEN** at a 600 s probe wall, no witness | 12,145 / 262,137 (4.6%) | 76,563,916,008 | 601 s |

For scale: 564's exhaustive (87, 53) took 234 billion nodes and 1,842 s. The (89, 54) run has already spent more than that and is 58% of the way through its cones. Cone sizes vary a lot, so that's not a time estimate.

**What the checkpoint means.** The depth-18 frontier is deterministic: the same (m, K) gives the same list of cones in the same order. A cone line is written only after that cone's depth-first search finished uninterrupted, and each written line is an exhaustive proof that no path of weight ≤ K through that prefix survives m levels. The union over all cones is the full search. So when Build 591 finishes the remaining 109,174 cones, it will have the complete answer for (89, 54), with nothing done twice.

**Certified state (unchanged from 564):**
- τ_87 = 54, τ_88 = 54;
- 54 ≤ τ_89 ≤ 55;
- **τ_d* ≥ 54 for every d ≥ 87** (τ is non-decreasing because a prefix of a survivor is a survivor).

## B2. The k = 6 lookahead (tested, sound, not adopted)

Six more levels read z mod 2^(3·6−1) = 2^17 and the phase 9^d mod 2^17, and 9 has order 2^14 there. So an exact six-level minimum table needs 2^17 × 2^14 = 2^31 entries (2 GB). Built in about 3 s on 4 threads.

- **Soundness:** 300 random entries were re-derived by brute force over all 64 six-step paths, at the stored residues and again at random lifts z + 2^17·u, d + 2^14·v. 0 mismatches (the verifier repeats a third of them at fresh lifts).
- **Regression on known UNSAT instances:**

| instance | 516 | 565, k ≤ 5 | 565, exact k = 6 |
|---|---|---|---|
| (70, 43) | 1,152,687,180 nodes, 9.9 s | 1,152,681,780 nodes, 9.9 s | 813,811,294 nodes, 10.4 s |
| (72, 44) | 1,959,298,456 nodes, 17.1 s | 1,959,295,020 nodes, 16.6 s | 1,383,162,250 nodes, 17.5 s |

All three agree: no path. The k ≤ 5 version matches 516 node for node, up to frontier bookkeeping (516 counts its depth-14 frontier, 565 its depth-18 one). The k = 6 table removes about 29% of the nodes, but every lookup is a cache miss into 2 GB, so it ends up 3–6% slower in wall time. The push used k ≤ 5.

**Chained tail bound.** I also added an admissible bound for the levels beyond the table: remaining cost ≥ LB_k(z) + G(j − k), with G built from g(k), the unconditional k-level minimum. On this tree g(1..6) = 0, because a zero digit is always possible somewhere, so the chained term adds nothing. Recorded so nobody tries it again.

## Honest tag table

| claim | status |
|---|---|
| τ_87 = τ_88 = 54, τ_d* ≥ 54 for d ≥ 87 | COMPUTER-ASSISTED (Build 564, re-chained here) |
| τ_89 ∈ {54, 55} | OPEN (58.4% of the decisive search done, checkpointed) |
| τ_90 ≤ 55 | OPEN (no witness in a 10-minute probe) |
| exact k = 6 table is admissible | PROVED construction + 300 brute-force samples |
| k = 6 table speeds up the certifier | FALSE on this machine (fewer nodes, slower wall time) |
| chained tail bound helps | FALSE (g(k) = 0 for k ≤ 6) |

## Next weld

Build 591 resumes (89, 54) from `raw/cones/cones_m89_K54.txt` with the same binary and settings. If it finishes with no witness, τ_89 = 55 and the all-d floor goes to 55 for d ≥ 89. If it finds a witness, τ_89 = 54 and the next decisive search is (90, 54). Either way, the 152,962 finished cones are never searched again.
