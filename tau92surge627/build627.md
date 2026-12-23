# Build 627: the τ₉₂ surge. 12,883 cones of (92, 56) dug, no witness, and the easy-witness pattern breaks

**Short version.** 602 closed τ₉₀ = τ₉₁ = 56, and both witnesses turned up near cone 6,200 of 262,140. So the bet here was that (92, 56) would cough up its witness just as fast, giving τ₉₂ = 56. I resumed 602's checkpoint (34 cones) with 602's certifier and driver, byte for byte. It ran in two windows: 45 minutes on 4 threads, then 35 minutes on 2, both on a box shared with the cycle and weight-54 runs. **12,883 of 262,140 cones are now finished, each with no weight-56 path that survives 92 levels, and no witness has turned up.** The run is past cone 6,200 by a factor of two. So the pattern from 90 and 91 does not carry to 92. **τ₉₂ stays OPEN**: it's 56 if some later cone holds a witness, and ≥ 57 if every cone comes back empty. (COMPUTER-ASSISTED per cone; the verdict is OPEN.)

Folder: `tau92surge627/`. Read-only deps:
- `tau90close602/` (certifier `freecap602.c`, driver `run_tau602.py`, checkpoint `cones_m92_K56.txt`)
- `reposync411/` and `harness294/`

602's checkpoint was copied into `raw/cones/` and extended there. 602's own copy is untouched. C ran only in `/tmp/b627_w` and `/tmp/b627_verify`, both deleted. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/freecap627.c`, `scripts/run_tau627.py` | 602's certifier and driver, byte for byte. |
| `raw/cones/cones_m92_K56.txt` | One `cone 92 56 i/262140 nodes n` line per finished cone. 602's 34 lines come first, byte for byte; 12,849 are new. A resume skips every listed cone. |
| `raw/tau_surge627.txt` | The driver's run log: two runs, each resuming exactly where the last stopped. |
| `scripts/verify627.py` | Verifier. |

## The run (COMPUTER-ASSISTED, partial)

| run | threads | cones at start | cones at end | nodes this run | wall |
|---|---|---|---|---|---|
| 1 | 4 | 34 | 10,502 | 88,816,366,970 | 2,700 s |
| 2 | 2 | 10,502 | 12,883 | 87,492,796,762 | 2,100 s |

The checkpoint lines sum to 176,260,202,041 nodes. The engine's own per-run totals come out a little higher, because they also count work on cones that were cut off by the wall and never written down. Only finished cones are certified.

The cost per cone is lopsided. The median cone takes about 3.2 million nodes, and the heaviest takes 1.5 billion. Run 2 ran into a dense stretch: 2,381 cones in 35 minutes, against 10,468 in run 1's 45. That's the same kind of slow band that stopped 599 at (90, 55).

## What it says (MEASURED, with a guess on top)

At 90 and 91 the witnesses share their first 55 digits and sit in the same corner of the search order, near cone 6,200. At 92 that corner is now fully dug, and it's empty. So the 55-digit family that carried 90 and 91 doesn't stretch to 92 levels at weight 56. Either a different family carries 92 at weight 56, further along the order, or τ₉₂ jumps to 57. My guess is the jump, because a single family of 91 has already been used up. (HEURISTIC) Either way, it takes the whole remaining 95% of the cones to know, which is roughly 15–30 hours of this box at the measured rates.

## Checks (verifier, `raw/verify.txt`)

- The certifier and driver are byte copies of 602's.
- **The checkpoint:** 602's 34 lines are kept byte for byte at the head, every line is well formed, and no cone appears twice.
- **The run log chains:** each run resumes at exactly the previous run's end count, and the last verdict "open" matches the checkpoint's count.
- **Control:** 602's (91, 56) witness is re-derived with this verifier's own coin-rule code. Every digit is a legal relay choice, the weight is 56, and the free run is ≥ 91.
- **Live:** a fresh compile re-searches three of this build's cheap cones, with every other cone marked done. Each comes back with exactly its stored node count, and no path is found.
- **Planted faults:**
  - a duplicated checkpoint line;
  - a log claiming one more finished cone than the checkpoint holds;
  - a "found no" verdict on this partial checkpoint (which would claim τ₉₂ ≥ 57);
  - one witness digit flipped.

  All 4 are rejected.

## Honest tag table

| claim | status |
|---|---|
| 12,883 cones of (92, 56) contain no weight-56 path of 92 levels | COMPUTER-ASSISTED |
| τ₉₂ = 56 or τ₉₂ ≥ 57 | OPEN |
| τ₉₂ ≥ 56 | COMPUTER-ASSISTED (from τ₉₁ = 56 by monotonicity, 602) |
| the 90/91 witness family doesn't reach 92 | MEASURED (its corner of the search order is empty) |
| τ₉₂ = 57 | HEURISTIC guess |
| 6/7 | not claimed |
