# Build 591: τ_89 settled at 55

**Short version: the rung that 565 left hanging is closed. Resuming 565's checkpoint, the remaining 109,174 depth-18 cones of the (89, 54) search ran to exhaustion in 875 s with no witness, so no weight-54 path survives 89 levels and τ_89 ≥ 55. The driver then asked (89, 55) and found a weight-55 word in 178 s, which a fresh big-integer check confirms free-runs 89 steps. So τ_89 = 55, certified from both sides, and the unconditional floor moves up a notch: τ_d* ≥ 55 for every d ≥ 89. That's the first time the ladder has stepped since the 54 plateau at 87–88. The leftover wall went into (90, 55), resumed from 565's probe checkpoint: the search went OPEN at the wall with 87,588 of 262,137 cones exhausted (33.4%) and no witness so far, all of it checkpointed for the next push.**

No 6/7 claim. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `tau95final591/`. Read-only deps: `tau92push565/` (engine, driver, base rungs, cone checkpoints), `freecap8_478/` (incumbent table), `reposync411/`, `harness294/`. Nothing outside this folder was written. C was compiled and run in `/tmp/b591_w` only, and that directory was deleted at the gate.

| file | what it does |
|---|---|
| `scripts/freecap591.c` | The certifier: 565's `freecap565.c` byte for byte below a one-line marker in its opening comment (the verifier checks every code line). Run with the k ≤ 5 tables (the k = 6 table stayed shelved, as 565 recommended). |
| `scripts/run_tau591.py` | 565's driver verbatim below a one-line marker. found yes → τ_m ≤ K, go to m + 1; found no → τ_m ≥ K + 1, retry at K + 1; open → wall. |
| `scripts/p591.py` | Reads the log, re-checks every witness word, chains the rungs from 565's state, summarises the cone checkpoints. Writes `raw/B.txt`, `raw/B.json` (same `B1` layout as 565). |
| `scripts/verify591.py` | Fresh-code verifier. |
| `raw/tau_push.txt` | Certifier log. |
| `raw/cones/*.txt` | Per-cone checkpoints. `cones_m89_K54.txt` and `cones_m90_K55.txt` start with 565's files byte for byte, then carry on. |

---

## B1. How the rung closed (COMPUTER-ASSISTED, exact)

Same tree as 516/564/565: node image z, coin c = (3 − z) mod 4, digit t ∈ {c, c + 4} at level d, cost popcount(t), next image step(z + t·9^d), exact 5-limb arithmetic. SAT(m, K) asks for a path of total cost ≤ K that survives m levels. The depth-18 frontier is deterministic, so a cone line in a checkpoint file is a standalone proof: "no path of weight ≤ K through this prefix survives m levels". Resume just skips the cone indices already on file.

| run | outcome | cones | nodes | wall |
|---|---|---|---|---|
| (89, 54), resumed | **found no**: all cones exhausted, no witness | 262,136 / 262,136 (152,962 from 565 + 109,174 now) | 399,472,527,788 in total (114.3 billion this run) | 875 s |
| (89, 55) | **found yes**: weight-55 witness | stopped after 6,209 cones | 22,791,587,410 | 178 s |
| (90, 55), resumed | **OPEN** at the wall, no witness yet | 87,588 / 262,137 (12,145 from 565 + 75,443 now) | 292,789,467,971 in total (216.2 billion this run) | 1,648 s |

The 109,174 cones 565 didn't reach turned out to be the cheap end of the list. They cost 114 billion nodes against the first 152,962's 285 billion, so 565 had already eaten the expensive part of the tree. Worth knowing for the next rung: cone cost is front-loaded in this frontier order.

**The witness** (89 octal digits, least significant first, weight 55):

`3 3 3 0 0 7 5 2 0 1 1 4 0 0 1 4 0 0 2 1 3 4 0 2 2 0 0 6 0 0 2 3 4 0 0 0 2 0 1 0 0 0 0 0 0 0 1 0 0 1 2 1 4 0 4 4 0 4 0 0 5 0 0 1 0 0 1 2 0 0 5 1 2 1 0 0 0 0 2 2 2 4 0 0 0 0 2 0 0`

The verifier rebuilds the octal input T = Σ t_d·8^d as a big integer, checks the coin rule at every level, checks the popcount sum is exactly 55, and runs the free step (y ≡ 3 mod 4 → step) until it stops. It goes 89 steps or more. The first 88 digits by themselves still survive 88 levels at weight ≤ 55, which squares with τ_88 = 54.

**Bookkeeping that would catch a bad resume.** The (89, 54) checkpoint file starts with 565's file byte for byte (5,676,742 bytes, 152,962 lines). After that, every index 0..262,135 appears exactly once. The log's node total, 399,472,527,788, is exactly the sum of the per-cone node counts (399,472,265,652) plus one node per frontier root (262,136). So nothing was repeated, nothing was skipped, and the two runs stitch together exactly.

## Certified state

- τ_87 = 54, τ_88 = 54 (564, re-chained by 565).
- **τ_89 = 55**: the lower bound comes from the full (89, 54) exhaustion, the upper bound from the witness.
- **τ_d* ≥ 55 for every d ≥ 89.** τ never decreases, because any prefix of a survivor is itself a survivor.
- 55 ≤ τ_90, by monotonicity. Whether τ_90 = 55 is OPEN: the (90, 55) search is 33.4% done and checkpointed. Its cones have cost about 3.3 million nodes each so far, against about 1.5 million for (89, 54).

The ladder's shape near the top is now 53, 54, 54, 55 for d = 86..89. The step pattern stays irregular: one plateau of two, then a climb.

## Honest tag table

| claim | status |
|---|---|
| τ_89 = 55 | COMPUTER-ASSISTED (exhaustive cones plus a big-integer-checked witness) |
| τ_d* ≥ 55 for d ≥ 89 | COMPUTER-ASSISTED + PROVED (monotonicity) |
| resume integrity (565 prefix kept, every cone once, nodes add up) | COMPUTER-ASSISTED (verifier) |
| τ_90 = 55 or more | OPEN (55 ≤ τ_90 holds; the (90, 55) search is 33.4% done and checkpointed) |
| Lock 5b all-d carry-tax law | OPEN (finite rungs only, no 6/7) |

## Controls

C1 (the 4/2 relay and 5x+1 in the harness), C2 (TWIN98's positive fixed point 3), C3 (ghosts −5, −9 of B32), C4 (B32P's 7, the 5x+1 13-cycle) all fire in the verifier tail. Nothing in this build touches Lock 5a or 5b's all-K sentence, so the controls are just a smoke test that the shared machinery still behaves.
