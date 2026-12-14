"""Patch MASTER_BRIEF_278_327.md -> MASTER_BRIEF_278_329.md (adds Builds 328 and 329: the 52-build campaign 278-329) and resync
BLINDSPOT_CHALLENGE.md.  Numbers are read from fastcone328/raw/E1_K27.txt and collatzcone329/raw/*.txt."""
import re
H = '/mnt/project-files/harness294/'; C = '/mnt/project-files/collatzcone329/raw/'
def W(fn):
    d = {}
    for l in open(fn):
        if l.startswith('W '): _, k, a, cum, em = l.split(); d[int(k)] = (int(a), int(cum), int(em))
    return d
B = W('/mnt/project-files/fastcone328/raw/E1_K27.txt'); KB = max(B)
import glob
KC = max(int(re.search(r'E1_K(\d+)\.txt', f).group(1)) for f in glob.glob(C + 'E1_K*.txt'))
Cw = W(C + f'E1_K{KC}.txt')
tau = int(re.search(r'tau_max\(2\^38\) = (\d+)', open(C + 'P0_1_scan_2p38.txt').read()).group(1))
EC = Cw[KC][2]; NC = Cw[KC][1]; drop = max(tau, EC + 1)
src = open(H + 'MASTER_BRIEF_278_327.md').read()
def rep(o, n, cnt=1):
    global src
    assert o in src, o[:90]; src = src.replace(o, n, cnt)
def line_append(prefix, add):
    global src
    L = src.split('\n')
    for k, l in enumerate(L):
        if l.startswith(prefix): L[k] = l.rstrip()[:-1].rstrip() + add + ' |'; src = '\n'.join(L); return
    raise AssertionError(prefix)
rep('# Campaign document: Builds 278–327, the 50-build campaign', '# Campaign document: Builds 278–329, the 52-build campaign')
rep("`darkunits326/build326.md` and `physpart327/build327.md` directly. All 50 reports are on disk (§5).",
    "`darkunits326/build326.md`, `physpart327/build327.md`, `fastcone328/build328.md` and `collatzcone329/build329.md` directly. All 52 reports are on disk (§5).")
rep("It supersedes `MASTER_BRIEF_278_325.md`,", "It supersedes `MASTER_BRIEF_278_327.md`, `MASTER_BRIEF_278_325.md`,")
rep("(Checked again at 312, 314, 316, 318, 320, 322, 325 and 327.)", "(Checked again at 312, 314, 316, 318, 320, 322, 325, 327 and 329.)")
rep("- Build 300 aimed the dual pincer", f"""- Build 328 fast-forwarded the zero-cost tails of Build 316's pure cone: at weight K exactly one child has a zero block and it is the true B₃,₂ step of the integer z (PROVED), so those subtrees are single orbit walks, run on z mod 2⁶⁴ with an exact fallback. The engine reproduces 316 node for node (K = 20, 23, 25; Python tree to K = 17) at 165 M nodes/s (4.45×) and exhausts **E_(2³²) to weight 27: {B[27][1]:,} nodes, Emax(27) = {B[27][2]}**. So **every y₀ ≥ 10 in ℕ with S₂(y₀) ≤ 27 drops below itself within {max(27, B[27][2] + 1)} B₃,₂ returns (COMPUTER-ASSISTED)**. Growth per level 3.3265 (saddle 3.5524), K/Emax 0.270 (saddle 0.1838).
- Build 329 ran the excursion cone on the actual 3x+1 map T (x/2, (3x+1)/2) for the first time. On T each node has exactly one free child and one 1-bit child (PROVED, since 3^U is odd). A self-contained sieve scan shows **every 2 ≤ x₀ < 2³⁸ drops below itself, τ_max(2³⁸) = {tau} (COMPUTER-ASSISTED)**; the 2³⁸-floor cone equals the pure cone 3^(U_t) ≥ 2^t for every word shorter than 301,994 steps (PROVED by the one-sided gap of log₂3; the brief's ">500,000" was a slip); **e_min(m) → ∞ ⟺ every positive orbit of T reaches 1 (PROVED given the scan)**. Exhausting the cone to weight {KC} ({NC:,} nodes, Emax = {EC}) gives the archive's first all-ℕ sparse-weight theorem on 3x+1: **every x₀ ≥ 2 with S₂(x₀) ≤ {KC} drops below itself within {drop} steps of T (COMPUTER-ASSISTED)**. The closed-form saddle is θ* = ln(ln2/ln(3/2))/ln3 = 0.488077, μ* = 1.931813, **1/x* = 28.3311 per weight level** (the brief's 28.381 was an arithmetic slip), and c_e* = 0.005613 bits per step (about 178 steps per weight unit).
- Build 300 aimed the dual pincer""")
line_append('| **Full-excursion meter e_min(m)**', f' **328: weight ≤ 27 ⇒ drop within {max(27, B[27][2] + 1)} returns (E_(2³²) to 2.96·10¹¹ nodes, fast-forward engine). 329: the same meter on 3x+1 itself: e_min → ∞ ⟺ 3x+1 convergence (PROVED given the 2³⁸ scan); S₂(x₀) ≤ {KC} ⇒ drop within {drop} steps, every x₀ ≥ 2; saddle 28.3311 per level**')
line_append('| **B₃,₂ convergence scan**', f' **329: 3x+1 scan, every 2 ≤ x₀ < 2³⁸ drops, τ_max = {tau} (sieve mod 2²⁶, self-contained)**')
rep("\n15. **Cycle-sign theorem", f"""
53. **A zero-cost tail is the seed's own orbit (328, PROVED).** In a weight-capped digit tree, a node at the cap can only append zero blocks, and appending zeros just runs the integer forward under the true map. So the cap level of every such tree is a set of orbit walks, not a tree. It makes exhaustion cheaper, and it also says where the depth comes from: the deepest nodes are integers that ride their own orbit along the cone's edge (the weight-27 record ends with slack 0.029 bits).

54. **On 3x+1 the coin is a theorem, and the cone sees only the floor (329, PROVED + COMPUTER-ASSISTED).** Each node's two children cost exactly 0 and 1 bit, so the weight sum per node is 1 + x with no averaging at all, and the growth constant has a closed form (1/x* = 1/(2/μ* − 1) = 28.3311, with μ* = min over θ of 2^−θ + (3/2)^θ). What the pure cone cannot see is a cycle: a positive cycle has 3^u < 2^t over a lap, so it leaves the pure cone; the floor-perturbed cone keeps it (5x+1's 13 and 17). That is why the equivalence needs the floor and the floor needs the scan: the scan to 2³⁸ is what excludes cycles, and the cone handles everything above it, up to 301,994 steps where the floor cone and the pure cone part ways.

15. **Cycle-sign theorem""")
rep("| 322 | `xray322/` |", f"""| 328 | `fastcone328/` | `build328.md` (fast-forward cone engine `scripts/fastcone328.c`, companion `scripts/fastcone328.py`: BRUTE, DEEP, TABLE) |
| 329 | `collatzcone329/` | `build329.md` (2³⁸ sieve scan `scripts/scan329.c`, 3x+1 cone engine `scripts/collatz329.c`, companion `scripts/collatzcone329.py`: WINDOW, SADDLE, BRUTE, DEEP, CTRL; this patcher `scripts/mkbrief329.py`); this file is `harness294/MASTER_BRIEF_278_329.md` |
| 322 | `xray322/` |""")
rep("this patcher `scripts/mkbrief327.py`); this file is `harness294/MASTER_BRIEF_278_327.md` |", "patcher `scripts/mkbrief327.py`); `harness294/MASTER_BRIEF_278_327.md` |")
line_append('| **A** (local', '; zero-cost tail = orbit walk (328); two-child 0/1 law and closed-form saddle on 3x+1, floor-vs-pure cone window 301,994 (329)')
line_append('| **D** (finite window', f'; E_(2³²) to weight 27 (328); 3x+1 scan to 2³⁸, 3x+1 cone to weight {KC} (329)')
line_append('| **Empty cell** |', ' **After 329: still empty**, now metered directly on 3x+1: e_min → ∞ is the conjecture itself')
rep("## 4. Audit 269 tally, Builds 278–327", "## 4. Audit 269 tally, Builds 278–329")
rep("## 5. Where everything lives (278–327)", "## 5. Where everything lives (278–329)")
rep("| `MASTER_BRIEF_278_327.md` | this file; supersedes", "| `MASTER_BRIEF_278_329.md` | this file; supersedes 278_327,")
rep("| File | State (checked in Build 327) |", "| File | State (checked in Build 329) |")
rep("**SELFTEST PASSED** (re-run in 322, 325 and 327)", "**SELFTEST PASSED** (re-run in 322, 325, 327 and 329)")
rep("**resynced to Build 327** (", f"**resynced to Build 329** (Rung 4 finite-levels line: B₃,₂ weight ≤ 27 ⇒ drop within {max(27, B[27][2] + 1)} returns (328); 3x+1 e_min equivalence and S₂ ≤ {KC} drop theorem (329); pre-329 copy in `raw/BLINDSPOT_CHALLENGE_pre329.md`). Before that, resynced to Build 327 (")
rep("**State of the empty cell after 50 builds.**", "**State of the empty cell after 52 builds.**")
src = src.rstrip('\n') + f"""

Builds 328–329 carry the excursion meter to its natural home. Build 328 noticed that the cap level of a weight tree is just integers walking their own orbits and used it to push B₃,₂'s all-ℕ guarantee to weight 27. Build 329 then ran the same meter on 3x+1 itself, where the two-child structure makes the per-node weight law exact and the growth constant closed-form (28.3311 per level): every x₀ ≥ 2 of binary weight ≤ {KC} drops below itself within {drop} steps, and e_min → ∞ is exactly the conjecture. Each level costs about 20–28 times the last, so this is the same finite ladder as before, now on the real map. The empty cell is still empty after 52 builds.
"""
open(H + 'MASTER_BRIEF_278_329.md', 'w').write(src)
print('wrote MASTER_BRIEF_278_329.md', len(src), 'chars')
# BLINDSPOT_CHALLENGE sync
p = H + 'BLINDSPOT_CHALLENGE.md'; s = open(p).read()
import shutil, os
if not os.path.exists(H + 'raw/BLINDSPOT_CHALLENGE_pre329.md'): shutil.copy(p, H + 'raw/BLINDSPOT_CHALLENGE_pre329.md')
o = "Full excursions too: every y₀ ≥ 10 in ℕ of weight ≤ 25 drops below itself within 95 returns, whatever the size (Build 316, floor 2³²; the tree grows 3.552× per weight by the saddle law, so weight levels never add up to all of ℕ), and e_min(m) → ∞ (minimum weight to stay above the start for m returns) is equivalent to full convergence of B₃,₂ (Build 303)."
n = f"Full excursions too: every y₀ ≥ 10 in ℕ of weight ≤ 27 drops below itself within {max(27, B[27][2] + 1)} returns, whatever the size (Builds 316 and 328, floor 2³²; the tree grows about 3.33× per weight, saddle 3.552, so weight levels never add up to all of ℕ), and e_min(m) → ∞ (minimum weight to stay above the start for m returns) is equivalent to full convergence of B₃,₂ (Build 303). The same holds on 3x+1 itself (Build 329): e_min → ∞ ⟺ every positive orbit reaches 1, given a self-contained scan to 2³⁸; every x₀ ≥ 2 with binary weight ≤ {KC} drops within {drop} steps; the tree grows about 20× per weight level (saddle 28.33)."
if o in s: s = s.replace(o, n)
else: assert n in s
s = s.replace("Benchmarks below are synced to Build 327.", "Benchmarks below are synced to Build 329.")
open(p, 'w').write(s); print('BLINDSPOT_CHALLENGE.md synced to 329')
