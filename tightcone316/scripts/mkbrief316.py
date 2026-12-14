"""Patch MASTER_BRIEF_278_314.md -> MASTER_BRIEF_278_316.md and resync BLINDSPOT_CHALLENGE.md.
usage: mkbrief316.py KMAX NODES EMAX  (Build 316's top exhausted weight, |E_<=KMAX|, Emax(KMAX))"""
import sys, shutil
K, N, E = sys.argv[1], sys.argv[2], int(sys.argv[3])
D = max(27, E + 1)
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_314.md').read()
def rep(o, n):
    global src
    assert o in src, o[:70]; src = src.replace(o, n, 1)
rep('# Campaign document: Builds 278–314, the 37-build campaign', '# Campaign document: Builds 278–316, the 39-build campaign')
rep("`runthree313/build313.md` and `seamslice314/build314.md` directly. All 37 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_312.md`,",
    "`runthree313/build313.md`, `seamslice314/build314.md`, `cantor89_315/build315.md` and `tightcone316/build316.md` directly. All 39 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_314.md`, `MASTER_BRIEF_278_312.md`,")
rep("(Checked again at 312 and 314.)", "(Checked again at 312, 314 and 316.)")
rep("- Build 300 aimed the dual pincer", f"""- Build 315 wrote the relay partition function Z_m(ρ) = Σ_(r∈R_m) ρ^(S₂(r)) as an exact double-product Fourier sum and proved every phase-blind (triangle) bound dead: shifting the ghost word to 0 gives T_m ≥ 1. Measured, Z_m(½) tracks its DC term (27/32)ᵐ with a steady ratio 0.141 (m ≤ 20); a bounded ratio at one ρ < ρ* would give s_min(m) ≥ 0.245m − O(1) (CONDITIONAL). A planted positive ghost makes the ratio blow up, so the constant ratio is the signature of no bounded-weight relays.
- Build 316 dropped Build 303's cone floor from 64 to 2³² (allowed by Build 281's exhaustive scan). Slopes become −1, −0.4150375, +0.1699250, +0.1699250, and the 2³² cone equals the pure cone 3^U ≥ 2^K node for node for every node with ≤ 75,234 consumed bits (PROVED by the one-sided gap of log₂3). Multi-core C exhausted weight ≤ {K}: {N} nodes, Emax({K}) = {E}; at weight 23 the tree shrank from 6.36·10⁹ to 2.43·10⁹ nodes and Emax from 84 to 79. **Every y₀ ≥ 10 in ℕ with S₂(y₀) ≤ {K} drops below itself within {D} returns** (COMPUTER-ASSISTED). The saddle min_θ Ψ(x*, θ) = 1 gives tree growth 1/x* = 3.5524196 (measured ratio climbing 3.17 → 3.31 by K = 23) and a first-moment excursion price c_e* = 0.18383 bits/return (HEURISTIC).
- Build 300 aimed the dual pincer""")
rep("weight ≤ 23 ⇒ drop within 85 returns;", f"weight ≤ {K} ⇒ drop within {D} returns for every y₀ ≥ 10 (316; was weight ≤ 23, 85 returns, y₀ ≥ 64 in 303);")
rep("| Benchmark | Before 278 | After 288 | **After 314** | Status |", "| Benchmark | Before 278 | After 288 | **After 316** | Status |")
rep("**every y₀ ≥ 64 of weight ≤ 23, any size, drops below itself within 85 returns**; e_min(84) = 23 (0.27 bits/return vs 0.63 for binges); tree ×3.5 per weight; ghost-proof (303)",
    f"every y₀ ≥ 64 of weight ≤ 23 drops within 85 returns (303); **316: floor 2³², cone = pure 3^U ≥ 2^K (≤ 75,234 bits); every y₀ ≥ 10 in ℕ of weight ≤ {K}, any size, drops below itself within {D} returns** ({N} nodes; at K = 23: 2.43·10⁹ nodes vs 6.36·10⁹, Emax 79 vs 84); saddle growth 1/x* = 3.5524 (measured 3.31 at K = 23, still climbing), c_e* = 0.1838 (HEURISTIC); ghost-proof (303)")
rep("15. **Cycle-sign theorem for B₃,₂", """41. **Phase-blind bounds on the relay partition function are dead (315, PROVED).** Z_m(ρ) is an exact Fourier pairing of a cosine product with a (1 + ρe(·)) product. Any bound that takes absolute values loses the shift that separates a positive start from the ghost word, and after the shift the ghost contributes ρ⁰ = 1 at every m. The whole decay lives in one phase. A proof has to keep it.

42. **The cone floor is free to raise, and the cone becomes pure (316, PROVED + COMPUTER-ASSISTED).** A minimal counterexample sits above every exhaustively checked floor, so the perturbed slopes can be taken at 2³². There they are within 3.4·10⁻¹⁰ bits of the pure slopes, and the closest 3^U can come to 2^K from below (one-sided gap of log₂3) keeps the two cones identical up to 75,234 consumed bits. Tightening shrinks the tree by a constant factor (2.6× at K = 23) but leaves the growth rate in place: the saddle 1/x* = 3.552 is a property of the pure cone, so closing weight levels one at a time never reaches all of ℕ. The meter still sees every finite weight and no aperiodic orbit.

15. **Cycle-sign theorem for B₃,₂""")
rep("## 4. Audit 269 tally, Builds 278–314", "## 4. Audit 269 tally, Builds 278–316")
rep("| **A** (local, digit-level, or a meta no-go on a tool class) | ", "| **A** (local, digit-level, or a meta no-go on a tool class) | phase-blind bound no-go T_m ≥ 1 (315); floor-raising lemma and pure-cone coincidence (316); ")
rep("| **C** (statistics and magnitudes, killed by controls) | ", "| **C** (statistics and magnitudes, killed by controls) | Z_m/DC ratio 0.141, B₅ and B₅,₂ ratios (315); saddle 1/x* = 3.552 and c_e* = 0.184, B₅,₂ saddle 57,753, B₅,₃ no weight price (316); ")
rep("| **D** (finite window or finite description) | ", f"| **D** (finite window or finite description) | Z_m for m ≤ 20 (315); 2³² excursion tree to weight {K} (316); ")
rep("## 5. Where everything lives (278–314)", "## 5. Where everything lives (278–316)")
rep("this file is `harness294/MASTER_BRIEF_278_314.md` |", "`harness294/MASTER_BRIEF_278_314.md` |\n| 315 | `cantor89_315/` | `build315.md` (`scripts/cantor89_315.py`: P0, ZM, SHELL, CTRL) |\n| 316 | `tightcone316/` | `build316.md` (multi-core tree `scripts/exctree316.c`, companion `scripts/tightcone316.py`, controls `scripts/ctrl316.py`, `scripts/sad_ctrl.py`); this file is `harness294/MASTER_BRIEF_278_316.md` |")
rep("| File | State (checked in Build 314) |", "| File | State (checked in Build 316) |")
rep("**SELFTEST PASSED** (re-run in 314)", "**SELFTEST PASSED** (re-run in 316)")
rep("| `MASTER_BRIEF_278_314.md` | this file; supersedes 278_312,", "| `MASTER_BRIEF_278_316.md` | this file; supersedes 278_314, 278_312,")
rep("**State of the empty cell after 37 builds.**", "**State of the empty cell after 39 builds.**")
src = src.rstrip('\n') + f"""

Builds 315–316 sharpen two meters without moving the wall. The relay partition function decays exactly like its DC term with a constant factor, and every bound that forgets the ghost's phase is provably dead (315). The full-excursion tree, re-floored at 2³², is now the pure cone 3^U ≥ 2^K: every y₀ ≥ 10 in ℕ of weight ≤ {K} drops within {D} returns, and the saddle law pins the tree growth at 3.552 per weight. Each weight level closes, but the cost per level grows by a fixed factor forever, so the empty cell is still empty.
"""
open(H + 'MASTER_BRIEF_278_316.md', 'w').write(src)
# BLINDSPOT resync
b = open(H + 'BLINDSPOT_CHALLENGE.md').read()
shutil.copy(H + 'BLINDSPOT_CHALLENGE.md', H + 'raw/BLINDSPOT_CHALLENGE_pre316.md')
o = "Full excursions too: every y₀ ≥ 64 of weight ≤ 23 drops below itself within 85 returns, whatever the size,"
assert o in b
b = b.replace(o, f"Full excursions too: every y₀ ≥ 10 in ℕ of weight ≤ {K} drops below itself within {D} returns, whatever the size (Build 316, floor 2³²; the tree grows 3.552× per weight by the saddle law, so weight levels never add up to all of ℕ),", 1)
open(H + 'BLINDSPOT_CHALLENGE.md', 'w').write(b)
print('ok', K, N, E, D)
