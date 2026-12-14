"""Patch MASTER_BRIEF_278_316.md -> MASTER_BRIEF_278_318.md (adds Builds 317 and 318)."""
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_316.md').read()
def rep(o, n, cnt=1):
    global src
    assert o in src, o[:80]; src = src.replace(o, n, cnt)
def line_append(prefix, add):
    global src
    L = src.split('\n')
    for k, l in enumerate(L):
        if l.startswith(prefix):
            L[k] = l.rstrip()[:-1].rstrip() + add + ' |'; src = '\n'.join(L); return
    raise AssertionError(prefix)
rep('# Campaign document: Builds 278–316, the 39-build campaign', '# Campaign document: Builds 278–318, the 41-build campaign')
rep("`cantor89_315/build315.md` and `tightcone316/build316.md` directly. All 39 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_314.md`,",
    "`cantor89_315/build315.md`, `tightcone316/build316.md`, `holdout317/build317.md` and `twobit318/build318.md` directly. All 41 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_316.md`, `MASTER_BRIEF_278_314.md`,")
if "`cantor89_315/build315.md`, `tightcone316/build316.md`, `holdout317" not in src:
    raise SystemExit('header patch failed')
rep("(Checked again at 312, 314 and 316.)", "(Checked again at 312, 314, 316 and 318.)")
rep("- Build 300 aimed the dual pincer", """- Build 317 re-ran the record cell [122224, 122225] with exact sub-cell sharding (bit-identical to the old engine on [4171, 4172]): it is alive at t = 460,050 with about 22,500 pieces, and every survivor sits at one point, ξ\\*\\*\\* = 122224.97347769538395863611086105499694769683232892… (50 digits, fixed by survivor monotonicity). The fresh-birth theorem generalizes to any critical tube (cells [pk + a, pk + a + 1]); B₅ is extinct on [4, 4096] (record 8,377) with records to 172,494 below 108,253. Record survivors wander uniformly: no ghost hugging.
- Build 318 classified two-bit #406, 2ⁱ + 2ʲ ∈ 𝒞₃, by ternary weight with a new self-contained lens engine. Odd weight forces i = 0 and every exponent ≥ 1 (PROVED); weight 4 forces i ∈ {1, 2} unless exactly two exponents are odd, and then i ≥ 3 (PROVED, mod 8). **Weights 3, 5 and 7 are empty for every j (COMPUTER-ASSISTED)**; weight 4 is exactly {40, 768, 1056, 2304} for every j whenever i ≤ 300. Open: weight 4 with two free exponents i ≥ 301 (a two-variable family; the 2-adic side alone never closes it).
- Build 300 aimed the dual pincer""")
rep("multi-bit catalogs (j ≤ 10⁵,", "two-bit weights 3, 5, 7 empty and weight 4 = {40, 768, 1056, 2304} for i ≤ 300 at every j (318), multi-bit catalogs (j ≤ 10⁵,")
rep("| Benchmark | Before 278 | After 288 | **After 316** | Status |", "| Benchmark | Before 278 | After 288 | **After 318** | Status |")
line_append('| **Multi-bit #406**', '. **318: by ternary weight, for ALL j: weight 1 = {3, 9}, weight 2 = {10, 12, 36} (to 10¹⁵³¹, 308), weights 3, 5, 7 empty, weight 4 = {40, 768, 1056, 2304} whenever i ≤ 300 (COMPUTER-ASSISTED, lens engine with planted controls); open: weight 4, i ≥ 301**')
line_append('| **Critical real relay tube**', '. **317: the holdout is alive at t = 460,050; survivors pinned to ξ\\*\\*\\* = 122224.973477695383958636110861054997…; generalized fresh-birth pruning [pk + a, pk + a + 1]**')
line_append('| **B₅ / B₅,₂ / B₅,₃ phase**', '. **317: B₅ tube extinct on [4, 4096] (record 8,377 at [3692, 3693]); records to 172,494 in (4096, 108253], 3–4 deep holdout cells**')
rep("15. **Cycle-sign theorem for B₃,₂", """43. **Survivor monotonicity pins a record before it dies (317, PROVED).** The tube's survivor set at step t contains the one at every later step, so once all live pieces of a cell lie inside a tiny window, the eventual last survivor's digits are fixed by it. ξ\\*\\*\\* is known to 50 digits while its lifetime is still open. Sharding by pieces is exact because the tube cuts act on one point at a time.

44. **Parity pins in two-bit #406 (318, PROVED + COMPUTER-ASSISTED).** A sum of w powers of 3 has the parity of w, and four of them are 4, 6, 0, 2 or 4 mod 8 according to how many exponents are odd. So odd weight collapses two-bit #406 to one free power (i = 0), and weight 4 does too unless two exponents are odd. With one free power the 3-adic level fixes j's class, and the mod-64 plus pinned-prime meet-in-the-middle and coset primes finish every case at level ≤ 4. The surviving hard core is genuinely two-variable: 2ⁱ(1 + 2ᵐ) = 3ᵃ(1 + 3ˣ + 3ʸ + 3ᶻ), where each side pins only the other side's valuation.

15. **Cycle-sign theorem for B₃,₂""")
rep("## 4. Audit 269 tally, Builds 278–316", "## 4. Audit 269 tally, Builds 278–318")
rep("| **A** (local, digit-level, or a meta no-go on a tool class) | ", "| **A** (local, digit-level, or a meta no-go on a tool class) | generalized fresh-birth pruning, survivor monotonicity (317); parity pins for two-bit #406 (318); ")
rep("| **C** (statistics and magnitudes, killed by controls) | ", "| **C** (statistics and magnitudes, killed by controls) | uniform anatomy of the record survivors ξ\\*, ξ\\*\\*, ξ\\*\\*\\* (317); ")
rep("| **D** (finite window or finite description) | ", "| **D** (finite window or finite description) | holdout alive to 460,050, B₅ tube to 4096 (317); two-bit weights 3, 5, 7 and weight 4 for i ≤ 300 (318); ")
rep("## 5. Where everything lives (278–316)", "## 5. Where everything lives (278–318)")
rep("this file is `harness294/MASTER_BRIEF_278_316.md` |", "`harness294/MASTER_BRIEF_278_316.md` |\n| 317 | `holdout317/` | `build317.md` (`scripts/shardedtube317.c`, driver `scripts/holdout317.py`, `scripts/anatomy317.py`, `scripts/locate317.py`, `scripts/freshB5.sh`) |\n| 318 | `twobit318/` | `build318.md` (lens engine `scripts/lens318.py`, census `scripts/twobit318.py`, runs `scripts/real.py`, `scripts/fixedi.py`, controls `scripts/plant.py`); this file is `harness294/MASTER_BRIEF_278_318.md` |")
rep("| File | State (checked in Build 316) |", "| File | State (checked in Build 318) |")
rep("**SELFTEST PASSED** (re-run in 316)", "**SELFTEST PASSED** (re-run in 318)")
rep("| `MASTER_BRIEF_278_316.md` | this file; supersedes 278_314,", "| `MASTER_BRIEF_278_318.md` | this file; supersedes 278_316, 278_314,")
rep("**State of the empty cell after 39 builds.**", "**State of the empty cell after 41 builds.**")
src = src.rstrip('\n') + """

Builds 317–318 push two frontiers. The tube's record cell is still alive at 460,050 steps, but its eventual champion ξ\\*\\*\\* is already pinned to 50 digits, and its trajectory looks like pure luck. Two-bit #406 now has a weight-by-weight classification for every j at weights 3–7 (weight 4 up to i = 300), and its one open piece is the first genuinely two-variable {2,3} equation in the archive. The empty cell is still empty.
"""
open(H + 'MASTER_BRIEF_278_318.md', 'w').write(src); print('ok')
