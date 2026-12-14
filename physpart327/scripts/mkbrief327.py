"""Patch MASTER_BRIEF_278_325.md -> MASTER_BRIEF_278_327.md (adds Builds 326 and 327: the 50-build campaign 278-327).
Every number below was read from darkunits326/build326.md and physpart327/build327.md (raw files in physpart327/raw/)."""
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_325.md').read()
def rep(o, n, cnt=1):
    global src
    assert o in src, o[:90]; src = src.replace(o, n, cnt)
def line_append(prefix, add):
    global src
    L = src.split('\n')
    for k, l in enumerate(L):
        if l.startswith(prefix):
            L[k] = l.rstrip()[:-1].rstrip() + add + ' |'; src = '\n'.join(L); return
    raise AssertionError(prefix)

rep('# Campaign document: Builds 278–325, the 48-build campaign', '# Campaign document: Builds 278–327, the 50-build campaign')
rep("`axes324/build324.md` and `weight16_325/build325.md` directly. All 48 reports are on disk (§5).",
    "`axes324/build324.md`, `weight16_325/build325.md`, `darkunits326/build326.md` and `physpart327/build327.md` directly. All 50 reports are on disk (§5).")
rep("It supersedes `MASTER_BRIEF_278_322.md`,", "It supersedes `MASTER_BRIEF_278_325.md`, `MASTER_BRIEF_278_322.md`,")
rep("(Checked again at 312, 314, 316, 318, 320, 322 and 325.)", "(Checked again at 312, 314, 316, 318, 320, 322, 325 and 327.)")
rep("- Build 300 aimed the dual pincer", """- Build 326 pinned the top half of Route B: completing the Cantor set only to the honest interval P_k = {1 ≤ A < 3^k, 3 ∤ A} gives a pool of 2·3^(k−1) units, 3^(k−1) times smaller than 314's (PROVED), and the dark-unit rule is exact (for k ≥ 5 the worst α has none). The pinned pool grows like about 12^k (max_α Z_pinned(2)/12^k = 0.229 … 0.385 for k = 2..7, MEASURED exact), far under the 20.09 threshold, and its B₀-diagonal block is exactly 12^k/6 (PROVED). But the pairs cost: the stationary-phase lemma |K| ≤ 2·3^(k+j) is PROVED, and completing an interval of length 3^k against modulus 3^(2k−1) sits exactly on the square-root line (53.6 against a trivial 54), while pair-by-pair sums grow like 29^k. **Rung 3a stays at 0.925936 (PROVED); Route B is CONDITIONAL 0.8491 on the cleaner interval hypothesis max_α Σ_(A∈P_k) |Q·G|² ≤ C·12^k**, measured true to k = 7.
- Build 327 moved the relay partition function into physical carry space, where the ghost's shift is never erased. **The one-step law Z_(m+1)(ρ) = (1+ρ)·Σ_σ ρ^(S₂(r_W(σ)) + S₂(c_m(σ))) is PROVED** (the two children digits are c and c+4) and holds with 0 exact failures on five machines (B₃,₂ to m = 26, i.e. 6.7·10⁷ words). Under the Gibbs measure at ρ = ½ the coin law on B₃,₂ goes to (¼, ¼, ¼, ¼) (0.2509, 0.2502, 0.2498, 0.2491 at m = 26) and the step ratio sits at 27/32: **low-weight words cannot bias the next coin (MEASURED)**, and the weight is carried by a bulk cloud of e^H ≈ 1.5·10⁶ paths (about 1.73 per step). The positive-ghost control holds Z_m(½) near 0.45, its ratio near 1, and its cloud stalls (e^H ≈ 87 at m = 26, per-step 1.19 and falling; at ρ = ¼ the ghost carries 73% and e^H ≈ 2.5). At ρ = ¼ the real machine's coins are not uniform and Z/DC drifts down about 6% per step (MEASURED: the cooled measure does feel the coin). **The fixed-k zero-desert lemma is PROVED**: max_σ M_1 = 1 + ρ at every m (a c = 0 node has a free child), and for every k Build 300's steered slice 2^(3m+2) − 9 is a depth-(m+1) node whose integer relays ℓ − 1 ≥ k more steps for free, so sup_m max_σ M_k(σ; ρ) ≥ 1 for every k and every ρ. No bounded-horizon worst-case step can close Z_m → 0.
- Build 300 aimed the dual pincer""")
line_append('| **Rung 3a character-sum rate**', ' **326: unchanged at 0.925936; Route B rewritten on the pinned interval pool P_k (2·3^(k−1) units, ~12^k growth measured to k = 7), CONDITIONAL 0.8491 on max_α Σ|Q·G|² ≤ C·12^k; completion sits exactly on the square-root line**')
line_append('| **s_min → ∞ ⟺ no infinite positive relay**', ' **327: exact one-step Gibbs law Z_(m+1) = (1+ρ)Σρ^(S₂ r + S₂ c) (PROVED); Gibbs coin law → uniform at ρ = ½ to m = 26 (MEASURED); fixed-k zero-desert lemma sup_m max_σ M_k ≥ 1 for every k (PROVED)**')
rep("\n15. **Cycle-sign theorem", """
51. **Completing an interval at its own square root buys nothing (326, PROVED lemma + MEASURED).** The pinned pool is an honest interval, so completion is allowed, but its length 3^k against modulus 3^(2k−1) is exactly the square-root length: each pair's inverse sum costs 3^(k−1/2)·log after completion, and pair-by-pair sums grow like 29^k against the 12^k the pool needs. Any proof of the 12^k hypothesis must beat square-root size on inverse sums at the square-root length and use cancellation across pairs.

52. **No bounded-horizon worst case closes the partition function (327, PROVED).** Write M_k(σ; ρ) for the weight a node's depth-k subtree carries relative to the node. A node whose own integer keeps relaying has a zero-cost path through its subtree, so M_k ≥ 1; at k = 1 every c = 0 node already gives 1 + ρ, and for every k Build 300's steerable seam slice 2^(3m+2) − 9 supplies a node with a free desert of length ≥ k. So max_σ M_k < 1 never holds, at any ρ, and Z_m → 0 can only come from Gibbs averaging over prefixes or a horizon that grows with m, the same sublinear-window barrier as the potentials of 292. The averaging itself looks perfect at ρ = ½ (coins uniform under the Gibbs measure, cloud of about 1.73^m paths), and visibly imperfect when cooled to ρ = ¼.

15. **Cycle-sign theorem""")
rep("| 322 | `xray322/` |", """| 326 | `darkunits326/` | `build326.md` (exact pool engine `scripts/pinned326.c`, pairs `scripts/gram326.py`, stationary phase `scripts/kloost326.py`, `scripts/controls326.py`, `scripts/ivcheck326.py`) |
| 327 | `physpart327/` | `build327.md` (relay-tree scanner `scripts/gibbs327.c`: HIST, MK, DESERT on B₃,₂, positive ghost, B₅,₂, B₅, B₅,₃; analysis `scripts/physpart327.py`; witnesses `scripts/desert327.py`; `scripts/controls327.py`; this patcher `scripts/mkbrief327.py`); this file is `harness294/MASTER_BRIEF_278_327.md` |
| 322 | `xray322/` |""")
rep("this patcher `scripts/mkbrief325.py`); this file is `harness294/MASTER_BRIEF_278_325.md` |", "patcher `scripts/mkbrief325.py`); `harness294/MASTER_BRIEF_278_325.md` |")
line_append('| **A** (local', '; pinned interval pool and dark-unit rule, stationary-phase lemma (326); one-step Gibbs law, fixed-k zero-desert lemma (327)')
line_append('| **C** (statistics', '; ~12^k pinned-pool growth, 29^k pair sums (326); Gibbs coin law, bulk-cloud entropy 1.73 per step, ρ = ¼ coin bias (327)')
line_append('| **D** (finite window', '; pinned pools to k = 7 (326); relay trees to m = 26 (B₃,₂), 28 (B₅), 24 (B₅,₂), 16 (B₅,₃), deserts to m = 22 (327)')
line_append('| **Empty cell** |', ' **After 327: still empty.** The partition function decays by averaging, and the zero-desert lemma shows averaging is the only way')
rep("## 4. Audit 269 tally, Builds 278–325", "## 4. Audit 269 tally, Builds 278–327")
rep("## 5. Where everything lives (278–325)", "## 5. Where everything lives (278–327)")
rep("| `MASTER_BRIEF_278_325.md` | this file; supersedes", "| `MASTER_BRIEF_278_327.md` | this file; supersedes 278_325,")
rep("| File | State (checked in Build 322) |", "| File | State (checked in Build 327) |")
rep("**SELFTEST PASSED** (re-run in 322)", "**SELFTEST PASSED** (re-run in 322, 325 and 327)")
rep("**resynced to Build 320**:", "**resynced to Build 327** (#406 floors: weight ≥ 18, co-weight ≤ D − 9, R = 4 down to one ghost; Rung 3a unchanged at 0.925936; Rung 4 do-not-resubmit list gains bounded-horizon M_k steps, 327; pre-327 copy in `raw/BLINDSPOT_CHALLENGE_pre327.md`). Before that, resynced to Build 320:")
rep("**State of the empty cell after 48 builds.**", "**State of the empty cell after 50 builds.**")
src = src.rstrip('\n') + """

Builds 326–327 close the 50-build campaign on the two analytic fronts. Build 326 moved Route B onto an honest interval of units, where the growth (about 12^k) is comfortably under threshold but every pairwise tool sits exactly on the square-root line; Rung 3a stays at 0.925936. Build 327 rewrote the relay partition function in physical carry space and found the decay is a pure averaging effect: the one-step law is exact, the Gibbs-weighted coin is uniform at ρ = ½, the mass sits on a cloud of about 1.73^m paths, and a proved zero-desert lemma shows no fixed look-ahead worst case can ever certify it. The empty cell is still empty after 50 builds.
"""
open(H + 'MASTER_BRIEF_278_327.md', 'w').write(src)
print('wrote', len(src), 'chars')
