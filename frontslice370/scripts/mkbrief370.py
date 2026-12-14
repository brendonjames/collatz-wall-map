# Build MASTER_BRIEF_278_370.md from MASTER_BRIEF_278_367.md (kept unchanged). Adds Builds 368-370. Resyncs BLINDSPOT_CHALLENGE.md (old copy kept in raw/).
import re, json, shutil
H = '/mnt/project-files/harness294/'
S = json.load(open('/mnt/project-files/frontslice370/raw/E1_summary.json'))
src = open(H + 'MASTER_BRIEF_278_367.md').read()
def sub(old, new, count=1):
    global src
    assert src.count(old) >= 1, old[:70]
    src = src.replace(old, new, count)
def after_line(anchor, text, start=0):
    global src
    j = src.index(anchor, start); k = src.index('\n', j); src = src[:k + 1] + text + src[k + 1:]
sub('# Campaign document: Builds 278–367, the 90-build campaign', '# Campaign document: Builds 278–370, the 93-build campaign')
sub("This file supersedes `MASTER_BRIEF_278_360.md`,", "This file supersedes `MASTER_BRIEF_278_367.md`, `MASTER_BRIEF_278_360.md`,")
sub("339, 345, 356, 360 and 367.)", "339, 345, 356, 360, 367 and 370.)")
B32, B5 = S['B32'], S['B5']
after_line('- Build 367 packaged', f"""- Build 368 closed #406 **weight 20** (tail folded mod 72, run mod 144: 144/144 dead; tree 86 certificates, 0 open, coverage 0 uncovered, hot and cold) and **co-weight 10** (tail mod 432 all dead; leaf tree 39 certificates, 0 open, hot and cold; the padded 2⁸ walks its spine alive to k = 12 and dies to the relay lemma at k = 13), so **wt₃(2ⁿ) ≥ 22 and wt₃(2ⁿ) ≤ D − 11 for n > 8** (COMPUTER-ASSISTED). It also flagged that the node map of 341 reads a zero residue as an empty tail; with that fixed the histogram floor reads ≥ 38 (CONDITIONAL, pending 371).
- Build 369 split Rung 3a by the **ridge root** ρ_r(β), the unique a ≡ 1 mod 3 with a⁴ ≡ β²/4 mod 3^r: every base's ridge depth is at most ℓ(β), the last trit where the ridge root lies in the {{0,1}}-digit set, and the class mod 3⁸ is inherited, so each class chains on its own. **PROVED: 0.885149 per trit on ℓ = 1 (33 %), 0.885393 on ℓ ≤ 6 (91 %), 0.891439 on ℓ ≤ 7 (94.15 %)**, all below the 0.89276 ceiling; the global rate stays 0.897791, held up by 256 classes mod 3⁸. The quadratic fiber at m = 3k lowers the ridge (MEASURED) but does not chain (OPEN); the pinned-pool cross part has rms/diagonal 0.228 → 0.071 (k = 2…8).
- Build 370 built a **frontier slicer**: the L-step lookahead table T_L[d](z mod 8^L) is exact and admissible **only when indexed by the depth as well** (period 8^(L−1) in d; PROVED), and it collapses the last L levels exactly. It reproduces 319's s_min(1..78) and B₅'s s_min(1..98) to the bit, proves s_min(79) ≥ 50 in 169 s against 904 s, and pushes **B₃,₂ to m = {B32['mmax']} ({B32['newline']})** and **B₅ to m = {B5['mmax']} ({B5['newline']})**. The warm constant at ρ_c equals the inverse of 332's tree overcount (0.24448 vs 1/4.090; 0.27656 vs 1/3.613; MEASURED), C^(1) = 4ρ²/(1+ρ)² is one forced coin (41 % of the deficit), and the real tree's critical decay (about m^(−1.1)) is faster than an independent-coin tree's (about m^(−0.6) → −½).
""")
after_line('| **Arithmetic-geometry oracles** (364–367) |', f"""| **#406 weight / co-weight, after 368** | — | — | **weight 20 and co-weight 10 closed: wt₃(2ⁿ) ≥ 22 and ≤ D − 11 (n > 8); ≥ 38 CONDITIONAL on 371** | COMPUTER-ASSISTED |
| **Rung 3a by ridge-root class** (369) | — | — | **0.885149 (ℓ = 1), 0.885393 (ℓ ≤ 6), 0.891439 (ℓ ≤ 7, 94.15 % of β); global 0.897791 unchanged** | PROVED |
| **B₃,₂ / B₅ weight front, after 370** | — | — | **s_min exact to m = {B32['mmax']} (B₃,₂) and m = {B5['mmax']} (B₅); s_min(79) = 50; clocked lookahead tables; warm constant at ρ_c = 1/overcount** | COMPUTER-ASSISTED + PROVED |
""")
cat = src.index('87. **The gauntlet (367'); k = src.index('\n', cat)
src = src[:k + 1] + f"""
88. **Weight 20 and co-weight 10 (368, COMPUTER-ASSISTED).** The tails fold (mod 72 and mod 432) and die to the 757 and 530713 lenses; the trees close with 86 and 39 certificates; the real 2⁸ is carried by the co-weight tree until the relay lemma kills it. A zero residue in 341's node map is not an empty tail, and the corrected map points to ≥ 38.

89. **The ridge has an address (369, PROVED).** Fourth powers are one-to-one on the numbers ≡ 1 mod 3, so each β has one ridge root; the worst β never sits on the ridge, and the 0.89276 ceiling is confined to the 256 classes mod 3⁸ where a μ ≡ ±2 base can occur.

90. **A lookahead table needs a clock (370, PROVED).** The cheapest L-step continuation of a relay state depends on z mod 8^L and on the depth mod 8^(L−1); the depth-blind table is not exact. Under a weight cap the tree is all trunk: collapsing 10 levels instead of 5 saves 285 nodes in 233 million, and 32 KB tables beat 16 MB tables on the wall clock.
""" + src[k + 1:]
sub('## 4. Audit 269 tally, Builds 278–367', '## 4. Audit 269 tally, Builds 278–370')
chk = '*Checked against the files:*'; j = src.index(chk)
src = src[:j] + f"""**Builds 368–370 by bucket.**

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | zero-residue premise in 341's node map (368); ridge root and depth lemma, class inheritance (369); clocked lookahead lemma, C^(1) closed forms (370) |
| **C** (statistics) | ℓ ≥ 8 share of V_m 0.656 → 0.875 (369); pinned-pool moments to k = 8 (369); warm ledger on four machines, ρ_c identity, critical decay (370) |
| **D** (finite window) | weight 20, co-weight 10 (368); per-class chains (369, PROVED for all s); s_min to m = {B32['mmax']} / {B5['mmax']} (370) |
| **Empty cell** | **Still empty.** Two #406 floors moved and one class split of Rung 3a; the relay front meter is sharper and its warm constant is explained, but nothing reaches an aperiodic orbit. |

""" + src[j:]
sub('## 5. Where everything lives (278–367)', '## 5. Where everything lives (278–370)')
after_line('| 367 | `partypooper367/` |', """| 368 | `floors368/` | `build368.md` (`scripts/wengine368.py`, `scripts/weight20_368.py`, `scripts/verify368.py`, `scripts/coweight368.py`, `scripts/plant368.py`, `scripts/plantco368.py`, `scripts/census368.py`) |
| 369 | `thetacouple369/` | `build369.md` (`scripts/p0_defect369.py`, `scripts/p0_class369.py`, `scripts/e1_class369.py`, `scripts/quadall369.py`, `scripts/pinfft369.py`, `scripts/ivcheck369.py`, `scripts/ctrl369.py`) |
| 370 | `frontslice370/` | `build370.md` (`scripts/frontslice370.c`, `scripts/verify370.py`, `scripts/ctrl370.py`, `scripts/fit370.py`, `scripts/e2_370.py`, `scripts/mkbrief370.py`) |
""")
sub("| `MASTER_BRIEF_278_367.md` | this file (Build 367); supersedes 278_360 and every earlier brief (all kept on disk unchanged) |",
    "| `MASTER_BRIEF_278_370.md` | this file (Build 370); supersedes 278_367 and every earlier brief (all kept on disk unchanged) |")
sub("(re-run in 322, 325, 327, 329, 332, 335, 340, 345, 356, 360 and 367)", "(re-run in 322, 325, 327, 329, 332, 335, 340, 345, 356, 360, 367 and 370)")
sub("**resynced to Build 367** (sync note for 361–367 appended after the 356 note); earlier:", "**resynced to Build 370** (sync note for 368–370 appended after the 367 note); earlier:")
src = src.rstrip('\n') + f"""

Builds 368–370 moved two floors and sharpened one meter. #406 weight 20 and co-weight 10 are closed, so a counterexample needs at least 22 one-trits and at least 11 zero-trits, and a corrected reading of 341's node map points to 38 (368). Rung 3a now has an address for its ceiling: 94 % of β get a proved rate of 0.8914 or better, and the 0.89276 wall lives in 256 classes mod 3⁸ (369). The relay front is exact to m = {B32['mmax']} on B₃,₂ and m = {B5['mmax']} on B₅, the lookahead tables turned out to need a clock, and the warm constant at ρ_c is the tree overcount seen from the other side (370). The empty cell is still empty.
"""
t = re.sub(r'`[^`]*`', '', src)
bad = [n for n in ('Collatz', 'Fermat', 'Mahler', 'Erdős', 'Erdos', 'Cantor', 'Gibbs', 'Mersenne', 'Lyapunov', 'Terras', 'Lagarias', 'Markov', 'Hensel', 'Baker',
                   'Frobenius', 'Szpiro', 'Frey', 'Arakelov', 'shtuka', 'Shtuka', 'Lipschitz', 'Fourier') if n in t[t.index('- Build 368 closed'):]]
assert not bad, bad
open(H + 'MASTER_BRIEF_278_370.md', 'w').write(src)
# BLINDSPOT resync
shutil.copy(H + 'BLINDSPOT_CHALLENGE.md', '/mnt/project-files/frontslice370/raw/BLINDSPOT_CHALLENGE_pre370.md')
bc = open(H + 'BLINDSPOT_CHALLENGE.md').read().rstrip('\n') + f"""

---

## Sync note, Build 370

Nothing in Builds 368–370 changes a rung from open to closed. New for a grader:
- **#406 floors.** Weight 20 and co-weight 10 are closed (368): a counterexample 2ⁿ, n > 8, has wt₃ ≥ 22 one-trits and at least 11 zero-trits (wt₃ ≤ D − 11). A corrected reading of 341's node map gives ≥ 38, CONDITIONAL until Build 371 audits it.
- **Rung 3a.** Global proved rate unchanged at 0.897791 (339). New proved per-class rates: 0.885149, 0.885393, 0.891439 on ℓ = 1, ℓ ≤ 6, ℓ ≤ 7 (369). A submission claiming a uniform rate below 0.89276 must handle the 256 ridge-root classes mod 3⁸, where a μ ≡ ±2 base can occur.
- **Relay front.** s_min is exact to m = {B32['mmax']} on B₃,₂ and m = {B5['mmax']} on B₅ (370). Reject any lookahead or residue-table argument for the relay tree that indexes by z mod 8^L alone: the exact table carries the depth mod 8^(L−1) too.
- **Warm constants.** At ρ_c the warm constant equals 1/(tree overcount) to 4 digits on B₃,₂ (MEASURED, 370); it is a carry deficit, not a separate phenomenon.
"""
open(H + 'BLINDSPOT_CHALLENGE.md', 'w').write(bc)
print('MASTER_BRIEF_278_370.md', len(src.splitlines()), 'lines; BLINDSPOT_CHALLENGE.md', len(bc.splitlines()), 'lines')
