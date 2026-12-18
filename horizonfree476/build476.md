# Build 476: Lock 5b. Holding the subtree height fixed does exactly what we wanted to the ghost: B32P's block factor stops depending on depth and is set by the height H alone, climbing toward 1 as H grows (0.15, 0.51, 0.78, 0.83 for H = 8, 12, 16, 18). But it uncovers a second artifact on the honest machines. With H fixed, B₃,₂'s worst node keeps getting worse as depth adds more nodes to be unlucky. At short heights it even beats the ghost. So the clean separator isn't "how big is the worst Q". It's "does Q keep climbing when you give the node more room below it"

Folder: `horizonfree476/` (`scripts/`, `raw/`, this file). Machines, coin rule, tilt and the depth-28 trees are exactly 445's (B₃,₂ = `B32`, B₅,₂ = `B52`, positive-ghost control `B32P`; coin c = (3 − z) mod 4, children t = c and c + 4, tilt ρ^popcount(t)).

**Read-only deps used:** `masssplit445/` (its depth-28 Q_k tables and root masses, as cross-checks), `key3golden415/` (context only), `reposync411/`, `harness294/`. Nothing outside `horizonfree476/` was written.

| file | what it does |
|---|---|
| `scripts/tree476.c` | One pass over each 2²⁹-node tree (about 11 s, 4 cores). Every node carries its mass Z_h for every height h it has below it, plus the squared-share sums A_j at the heights the block factors need. Logs max Q_k(v; H) per depth for k ∈ {6, 8}, H ∈ {8, 10, 12, 16, 18}, both tilts, overall and binned by node mass. Logs the split-ratio ranges for the transfer bound, keyed by (cheap-run length, coin, children's coins, height). |
| `scripts/ana476.py` | Tables (`raw/E1.txt`), the run-conditioned transfer bound (`raw/E2.txt`), `raw/ana.json`. |
| `scripts/verify476.py` | `raw/verify.txt`. |

---

## The short version

1. **The sliding block factor (definition, PROVED bookkeeping).** Give every node v the same height H below it, so its leaves sit at depth d + H no matter where v is:

   > Q_k(v; H) = Σ over the 2^k descendants u, k levels down, of (ρ^(S_u − S_v) · Z_(H−k)(u) / Z_H(v))².

   The block bound telescopes exactly as in 445, because the shares inside the block are all measured against the same fixed floor. Setting H = 28 − d gives back 445's numbers, and it does: 60/60 slices match 445 to the last digit, root masses included.

2. **The ghost is flat in depth now (COMPUTER-ASSISTED, depth-28 trees).** On B32P with H fixed, the worst Q_k(v; H) hardly moves with depth. Every (k, H) with H ≥ 12 has a spread under 22% across all depths. What sets its size is H:

   | B32P, ρ = ½, depth 8 | H = 8 | 10 | 12 | 16 | 18 |
   |---|---|---|---|---|---|
   | Q₆ | 0.40 | 0.55 | 0.69 | 0.85 | **0.89** |
   | Q₈ | 0.15 | 0.35 | 0.51 | 0.78 | **0.83** |

   Here's why it climbs. The ghost path has tilt weight exactly 1 forever (cheap coin, popcount 0, at every step), while the rest of the tree's mass decays: B₃,₂'s whole root mass at height 28 is only 0.0012 at ρ = ½. Give the ghost node more height and its own path's share of the block's mass goes to 1, and Q goes with it. So **445's "0.97 → 0.17 at deep d" really was the horizon**, and it's gone.

   The queue's thresholds: at H = 18, ρ = ½, B32P stays ≥ 0.85 at every depth for k = 6 (0.88–0.92). For k = 8 it sits at 0.81–0.86, so not quite 0.85 everywhere. An 8-level block just needs a taller H than 18 to saturate.

3. **The honest machines drift with depth instead (COMPUTER-ASSISTED, and it's the important part).** On B₃,₂ with H held fixed, the worst node at depth d keeps getting worse as d grows:

   | B₃,₂, k = 8, H = 12, ρ = ½ | d = 0–4 | 6 | 8 | 10 | 12 | 14 | **16** |
   |---|---|---|---|---|---|---|---|
   | max_v Q₈(v; 12) | 0.02–0.05 | 0.31 | 0.21 | 0.32 | 0.33 | 0.39 | **0.45** |

   This isn't a horizon effect, since the height is fixed. It's an extreme-value effect: at depth d you're maxing over 2^d nodes, and more nodes means more lopsided ones. The heavy-node version (only nodes carrying at least 10⁻⁶ of the root mass) gives the same numbers, so these aren't featherweights. Here's the punchline: **at short heights the honest machine beats the ghost.** At k = 6, H = 8, depth 20, B₃,₂'s worst node scores 0.64 and B32P's scores 0.44.

   The queue's "B₃,₂ strictly bounded away from 1" holds on everything I can reach. At H = 18, k = 8 it's < 0.55 at ρ = ½ (max 0.502) and < 0.25 at 4/7 (max 0.223), at every depth 0..10. But I can't promise it stays there for deep d at fixed H, because the drift is still going up at the last depth I can see.

4. **So the separator is the H-direction (MEASURED).** Read the tables the other way: fix the depth and grow H.

   | depth 10, ρ = ½, Q₆ | H = 8 | 10 | 12 | 16 | 18 |
   |---|---|---|---|---|---|
   | B₃,₂ | 0.39 | 0.63 | 0.59 | 0.58 | 0.62 |
   | B₅,₂ | 0.47 | 0.51 | 0.48 | 0.50 | 0.50 |
   | B32P | 0.37 | 0.53 | 0.71 | 0.85 | **0.89** |

   The honest machines saturate by H ≈ 10 and sit there. The ghost keeps climbing because its weight-1 path keeps paying. A lopsided honest node is lopsided for a while (a long free run), then the run ends and its subtree evens out. A ghost node is lopsided forever. That's the Lock 5b light I'd wire into Key 6.0: **watch ∂Q/∂H, not Q**.

5. **The run-conditioned transfer bound (COMPUTER-ASSISTED, valid on the depth-28 tree).** I gave every node a state (r, c): r is the run of cheap coins just before it (capped at 7) and c is its own coin. For each (state, children's coins, height) I recorded the full range of the split a = ρ^p₀·Z(left)/Z(node) over every node in the tree. Then

   > B_j(s, h) = max over recorded (s, c_L, c_R) and a ∈ {a_min, a_max} of a²·B_(j−1)(left state, h−1) + (1 − a)²·B_(j−1)(right state, h−1),

   which bounds every node's Q_k(v; H) by induction. Convexity in a means the endpoints suffice.

   | B₃,₂, ρ = ½ | exact max | run-conditioned bound | memoryless (product of worst splits) |
   |---|---|---|---|
   | k = 8, H = 18 | 0.502 | **0.752** | 0.905 |
   | k = 8, H = 16 | 0.429 | 0.817 | 0.906 |
   | k = 8, H = 12 | 0.445 | 0.875 | 0.915 |
   | B₃,₂, ρ = 4/7, k = 8, H = 18 | 0.223 | **0.531** | 0.695 |

   The cheap-run state buys a real improvement, from 0.905 to 0.752 (per level 0.965). And it's a genuine contraction below 1. But it's still 1.5–2.5× above the truth, and **it doesn't separate the machines**: at ρ = ½, k = 8, H = 12 the bound is 0.875 on B₃,₂ and 0.779 on B32P. On the ghost it's nearly tight (0.905 vs 0.858 at H = 18) because one path really does carry everything. A max-over-states bound can't see that a cheap run on B₃,₂ must end. That needs a state that remembers how long the run can still go, and that's exactly 478's free-run cap.

---

## E1 details (`raw/E1.txt`)

Full per-depth rows for all three machines, both tilts, k ∈ {6, 8}, H ∈ {8, 10, 12, 16, 18}. Each row also has the heavy-node max and, from the raw file, the length of the cheap-coin chain hanging under the argmax node. The B₃,₂ argmax nodes almost never sit on a cheap chain: the chain length is 0 in most rows. Their lopsidedness comes from mass imbalance further down, not from a free run starting right at the node. On B32P the argmax at shallow depth is the ghost chain itself (chain length 27, 26, 25, … as the depth goes 1, 2, 3, …).

B₅,₂ behaves like B₃,₂: depth drift at fixed H, saturation in H at fixed depth.

## E2 details (`raw/E2.txt`)

30 cases (3 machines × 2 tilts × 5 (k, H) pairs). The transfer bound is ≥ the exact max in all 30 and ≤ the memoryless product in all 30. What it buys over memoryless is small at short H (0.890 vs 0.890 at k = 6, H = 8: the state can't help when the block is the whole height) and grows with H.

## Verifier (`raw/verify.txt`)

It checks the 60 full-horizon slices against 445 and both root masses. An independent Python re-implementation of Q_k(v; H) from scratch matches the C tree on 24 shallow cases. It checks B32P's flatness in depth and its monotone climb in H, B₃,₂'s depth drift and its win over the ghost at H = 8, the queue's thresholds (met at k = 6, and the honest miss at k = 8 recorded as such), and the transfer bound's validity and its improvement over memoryless. Plus the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| Sliding block factor Q_k(v; H) telescopes; H = 28 − d reproduces 445 exactly | **PROVED** (definition) + COMPUTER-ASSISTED (60/60) |
| B32P: Q_k(·; H) flat in depth, rising with H toward 1 | COMPUTER-ASSISTED (depth 28) + mechanism (weight-1 ghost path) |
| B₃,₂: max Q₈(·; 18) ≤ 0.502 (ρ = ½), ≤ 0.223 (ρ = 4/7) on every depth 0..10 | COMPUTER-ASSISTED |
| B₃,₂: max over nodes at fixed H drifts up with depth (extreme-value effect) | MEASURED |
| Honest machines saturate in H; the ghost doesn't. ∂Q/∂H is the separator | MEASURED |
| Run-conditioned transfer bound: B₃,₂ k = 8, H = 18, ρ = ½ gives Q₈ ≤ 0.752 on the whole tree | COMPUTER-ASSISTED |
| sup over all depths of max_v Q_k(v; H) on B₃,₂ stays < 1 | OPEN |

## What I'd weld next

1. **Give the transfer state a fuel gauge.** Replace "cheap-run length so far" with "how many more free steps this node can still afford" (478's k_max). A state that knows its run must end should stop paying for ghost-length runs on B₃,₂ and close the gap from 0.75 to the true 0.50.
2. **Test ∂Q/∂H as a key light.** Score each node by Q_k(v; H₂)/Q_k(v; H₁) for H₂ > H₁. The ghost's ratio should stay well above 1 at every depth, while the honest machines' ratio hovers near 1 even at their worst nodes.
