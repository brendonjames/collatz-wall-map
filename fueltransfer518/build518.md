# Build 518: Lock 5b. The fuel gauge is a good idea that buys nothing here, and the reason is instructive. Fuel strictly drops by one on every free step (PROVED, checked on 20,000 images), and the ghost really does sit at full tank forever. But the transfer bound's looseness doesn't come from long free runs. It comes from the zero-fuel bulk, where both children are paid and the gauge reads empty on every machine. So the fuel bound lands within 0.03 of Build 476's run-length bound everywhere, and it still doesn't separate. Your ∂Q/∂H separator does work: the ghost's worst block factor grows by 1.45–2.0× from height 10 to 18 at every depth, the honest machines' by 0.64–1.42×, and the per-node absolute growth splits them with no overlap at all

Folder: `fueltransfer518/` (`scripts/`, `raw/`, this file). Machines, coins, tilt, depth-28 trees and the sliding block factor Q_k(v; H) are exactly Build 476's. Q_k(v; H) is the sum, over the 2^k descendants k levels down, of the squared share of v's height-H mass that each one carries.

**Read-only deps used:** `horizonfree476/` (its tree code, its exact maxima and run-state bounds in `raw/ana.json`), `occupancylock512/` and `multistepneff509/` (context: shells and N_eff), `reposync411/`, `harness294/`. Nothing outside `fueltransfer518/` was written. C went into `/tmp`. Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/tree518.c` | Build 476's tree pass (about 11 s per machine) with the transfer state replaced by the fuel f = free run of the node's image (capped at 10). It records the split ranges keyed by (f, f_left, f_right, height), and per depth the node-wise ratio and difference Q₆(v; 18) vs Q₆(v; 10). Outputs are in `raw/tree518_*.txt`. |
| `scripts/ana518.py` | Fuel-state transfer bound and E2 tables (`raw/ana518.txt`, `raw/ana.json`). |
| `scripts/verify518.py` | `raw/verify.txt`. |

---

## The short version

### 1. P0/E1: the fuel-gauge transfer bound (COMPUTER-ASSISTED, valid on the whole tree)

**The gauge itself (PROVED).** Let f(v) be the free run of v's image, capped at 10. A node with f ≥ 1 has coin 0, so its cheap child is the plain relay step. That child's image free-runs exactly one less: f − 1. So along any free path the fuel strictly drops, and at f = 0 the node has to pay. The verifier replays this on 20,000 random 80-bit images on both machines. On B32P the ghost 7 sits at the cap, and its free child is 7 again: the tank never empties.

**The bound.** Same recursion as 476, with the state swapped:

> B_j(f, h) = max over every observed (f, f_L, f_R) at height h and a ∈ {a_min, a_max} of a²·B_(j−1)(f_L, h−1) + (1 − a)²·B_(j−1)(f_R, h−1).

It's valid (≥ the exact max in 36/36 cases) and it's a contraction (< 1 everywhere). Here's how it compares, ρ = ½:

| | exact max | 476 run-length state | **518 fuel state** | memoryless |
|---|---|---|---|---|
| B₃,₂, k = 8, H = 18 | 0.502 | 0.752 | **0.781** | 0.905 |
| B₃,₂, k = 8, H = 12 | 0.445 | 0.875 | **0.897** | 0.915 |
| B₅,₂, k = 8, H = 18 | 0.272 | 0.820 | **0.818** | 0.904 |
| **B32P**, k = 8, H = 12 | 0.575 | 0.779 | **0.774** | 0.817 |
| **B32P**, k = 8, H = 18 | 0.858 | 0.905 | **0.905** | 0.905 |

**The fuel gauge doesn't help.** Across all 30 cases it shares with 476, it's within 0.03 of the run-length bound, sometimes a hair better and sometimes a hair worse. **And it still doesn't separate:** at k = 8, H = 12 it gives 0.897 on B₃,₂ against 0.774 on the ghost.

**Why (this is the useful part).** The worst splits in the recursion all come from nodes with **f = 0**. Those are the paid nodes, where both children cost something and the tilted mass can split very unevenly. The gauge reads "empty" there on every machine, so it adds no information exactly where the bound is loosest. Fuel only distinguishes nodes in the middle of a free run, and those splits are already gentle on B₃,₂. So the honest lesson is this: **a per-node state, whether it's run length so far or fuel left, can't close the gap from 0.78 to the true 0.50.** The looseness is the max over the whole paid bulk, and fixing it needs a weighted, occupancy-type transfer, the same conclusion Build 514 reached from the injection side.

### 2. E2: the height-derivative separator (COMPUTER-ASSISTED)

Here's R_H(d) = max_v Q₆(v; 18) / max_v Q₆(v; 10) at each depth d = 0..10. That's how much the worst block factor grows when you give every node 8 more levels below it:

| depth d | 0 | 2 | 4 | 6 | 8 | 10 | range |
|---|---|---|---|---|---|---|---|
| B₃,₂, ρ = ½ | 0.93 | 1.05 | 0.99 | 1.42 | 0.96 | 0.99 | 0.70–1.42 |
| B₅,₂, ρ = ½ | 1.00 | 0.87 | 0.85 | 0.85 | 1.40 | 0.97 | 0.64–1.40 |
| **B32P, ρ = ½** | **1.72** | **1.61** | **1.45** | **1.64** | **1.62** | **1.66** | **1.45–1.72** |
| B₃,₂, ρ = 4/7 | 0.97 | 1.06 | 0.96 | 1.06 | 0.93 | 0.95 | 0.81–1.09 |
| **B32P, ρ = 4/7** | **2.00** | **1.92** | **1.74** | **1.87** | **1.89** | **1.97** | **1.74–2.00** |

- **At ρ = 4/7 the separation is wide:** the honest machines top out at 1.19, and the ghost never drops below 1.74.
- **At ρ = ½ it's clean but thin:** 1.42 against 1.45. The honest machines have a few depths (6 for B₃,₂, 8 for B₅,₂) where a new worst node appears at height 18 that wasn't the worst at height 10.

**Node by node, the absolute growth is the cleanest light.** Here's max_v [Q₆(v; 18) − Q₆(v; 10)] per depth:

| | ρ = ½, max over d ≤ 10 | ρ = 4/7, max over d ≤ 10 | ghost's min over d |
|---|---|---|---|
| B₃,₂ | 0.216 | 0.075 | |
| B₅,₂ | 0.164 | 0.079 | |
| **B32P** | | | **0.284 (½), 0.267 (4/7)** |

No overlap at any depth on either tilt. The honest machines' worst node gains at most 0.22 from 8 extra levels, while the ghost's best depth still gains 0.27. **The node-wise ratio, by contrast, fails:** small honest nodes can triple (B₃,₂ reaches 3.1 at d = 10), because a ratio of two small numbers is noisy. So the light to wire in is **the absolute height derivative at the heavy end, not a ratio.**

---

## Status ledger

| claim | tag |
|---|---|
| Fuel drops by exactly one along every free step; ghost 7 has infinite fuel and a fixed free child | PROVED + checked (20,000 images) |
| Fuel-state transfer bound valid and < 1 on all 36 (machine, ρ, k, H) cases | COMPUTER-ASSISTED |
| Fuel state within 0.03 of the run-length state; no separation (0.897 vs 0.774 at k = 8, H = 12) | COMPUTER-ASSISTED |
| Bound looseness sits at f = 0 (paid bulk), where the gauge reads empty on every machine | MEASURED (mechanism) |
| Exact Q maxima reproduce Build 476 on all 30 shared cases | COMPUTER-ASSISTED |
| R_H(d): honest ≤ 1.42 (½), ≤ 1.19 (4/7); B32P ≥ 1.45 (½), ≥ 1.74 (4/7), d = 0..10 | COMPUTER-ASSISTED |
| Node-wise absolute growth Q₆(·; 18) − Q₆(·; 10): honest ≤ 0.22, ghost ≥ 0.27 at every depth | COMPUTER-ASSISTED |
| sup over all depths of max_v Q_k(v; H) on B₃,₂ stays < 1 | OPEN |

---

## Where it breaks, and the next welds

- **Every per-node state has now been tried (476: run so far; 518: fuel left) and both stall at about 0.78.** The slack is in the paid bulk, so the next transfer has to carry mass, not just a label. One option is to weight each observed split by how much tilted mass actually passes through it, which is the same move as Build 514's profile cells.
- **The ∂Q/∂H light is ready for the Key 7.0 referee** in its absolute form: "the heaviest-node gain from height 10 to 18 stays under 0.23" is a single number per depth, and the ghost fails it everywhere by a margin of 0.04 or more.
