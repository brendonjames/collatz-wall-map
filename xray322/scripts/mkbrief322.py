"""Patch MASTER_BRIEF_278_320.md -> MASTER_BRIEF_278_322.md (adds Builds 321 and 322).
Also strips the last person-named labels from the prose (project rule), leaving folder and file names alone."""
import re
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_320.md').read()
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

rep('# Campaign document: Builds 278–320, the 43-build campaign (Milestone 320)', '# Campaign document: Builds 278–322, the 45-build campaign')
rep("`pingpongtree319/build319.md` and `milestone320/build320.md` directly. All 43 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_318.md`,",
    "`pingpongtree319/build319.md`, `milestone320/build320.md`, `mahlerz321/build321.md` and `xray322/build322.md` directly. All 45 reports are on disk (§5). Build 322's `xray322/UNIVERSAL_SEAM_SPEC.md` is the standalone 20-minute version of this file: one schema, nine instances, seven walls, four pillars. It supersedes `MASTER_BRIEF_278_320.md`, `MASTER_BRIEF_278_318.md`,")
rep("(Checked again at 312, 314, 316, 318 and 320.)", "(Checked again at 312, 314, 316, 318, 320 and 322.)")
rep("- Build 300 aimed the dual pincer", """- Build 321 put the 3/2 tubes on one exact engine. **The critical 3/2 tube (gap (1/3, 2/3), λρ = 1, centred gap, neutral sawtooth, everything B₃,₂'s (4/9, 5/9) tube has) is never extinct: every odd u₀ ≥ 3 runs the odd relay u ↦ (3u ∓ 1)/2 forever and leaves an eternal point ξ(u₀)/4 (PROVED)**; the exact interval engine keeps exactly 8 and 16 pieces on [4, 8] and [8, 16] for 500 steps. What it lacks is slivering: the dictionary shows #406 (base 3 and 5), the backward preimage tree, B₃,₂ and B₅ all keep exactly 2 children per node out of 3, 3, 5, 8, 4 lifts, while the critical 3/2 relay keeps 2 of 2 (PROVED, tabulated k ≤ 6). The half tube {(3/2)ᵗξ} ∈ [0, 1/2) (λρ = 3/4) reduces to one interval per cell plus k ↦ ⌈3k/2⌉ (PROVED), and **every ξ ∈ [1, 10¹⁰) leaves within 77 steps** (record cell 5,328,275,054; COMPUTER-ASSISTED), records growing about 8 steps per decade as the (3/4)ᵗ law predicts (MEASURED); fresh-birth pruning carries over (PROVED, checked 400/400).
- Build 322 wrote the campaign as one schema, `xray322/UNIVERSAL_SEAM_SPEC.md`: an instance is (place p, expansion rule β = pᵃ/qᵇ, proper digit set D, global target 𝒯 of Type I powers / II wrong-side integers / III bounded weight); the six open problems (#406, B₃,₂ relay, excursion cone, multi-bit #406, base-5 powers, 3/2 half tube) and three lethal controls (commensurable base 4; the full-alphabet critical 3/2 relay; ghost and polynomial completions) sit on one table. The 46 catalog entries fall into **seven impossibility theorems** (algebra, sublinear potentials, one place / sieves, heights, density and spectra, dense meters, width on critical tubes), each with an explicit witness, and **four pillars** that survived every wall (ghost-proof weight, exact valuation ceilings, ghost-phase retention, the linear horizon c* = 1.0314078199). It is a schema, not a reduction: no instance is proved equivalent to another. The companion `xray322/universal_seam.py --verify` runs 30 checks (slivering, digit dictionaries, instances, controls, one witness per wall, the pillars) in about 2 s, standard library only: **30 of 30 pass**.
- Build 300 aimed the dual pincer""")
rep("pure base-6 window potentials at every W and radius, by the carry wrap (312).",
    "pure base-6 window potentials at every W and radius, by the carry wrap (312); width-only arguments on critical tubes, by the full-alphabet 3/2 control (321); the whole catalog sorted into seven walls with witnesses (322).")
rep("| Benchmark | Before 278 | After 288 | **After 320** | Status |", "| Benchmark | Before 278 | After 288 | **After 322** | Status |")
rep("| **Wall break** | No | No | **No** | — |",
"""| **3/2 tubes** (321) | — | — | **critical gap (1/3, 2/3): never extinct, one eternal point ξ(u₀)/4 per odd u₀ ≥ 3 (PROVED); exactly 8 / 16 pieces on [4, 8] / [8, 16] to t = 500. Half tube [0, 1/2): every ξ ∈ [1, 10¹⁰) leaves within 77 steps (75 below 10⁹; closed variant 77 below 10⁹), (3/4)ᵗ survival, fresh-birth pruning holds** | PROVED + COMPUTER-ASSISTED + MEASURED |
| **Slivering dictionary** (321) | — | — | **every open instance keeps exactly 2 children per node: 2 of 3 (#406, backward preimages), 2 of 5 (base 5), 2 of 8 (B₃,₂), 2 of 4 (B₅); the critical 3/2 relay keeps 2 of 2 and never slivers** | PROVED + tabulated k ≤ 6 |
| **Universal seam schema** (322) | — | — | **6 open instances + 3 lethal controls on one form; 46 barriers → 7 impossibility theorems with witnesses; 4 pillars; `universal_seam.py --verify` 30 of 30** | schema (definition) + PROVED witnesses |
| **Wall break** | No | No | **No** | — |""")
# name scrub
rep('It shuts the "heights / Roth / Liouville" door on relays', 'It shuts the "heights / approximation exponent" door on relays')
rep("the exponential Hankel matrix's finite rank is the multi-bit census in matrix form; classical Hankel determinants of 𝒞_b cannot see powers of 2 (base-4 control). It shuts Mahler-style repackaging of #406",
    "the finite rank of the exponential moment matrix (constant along antidiagonals) is the multi-bit census in matrix form; the classical moment-matrix determinants of 𝒞_b cannot see powers of 2 (base-4 control). It shuts functional-equation repackaging of #406")
rep("15. **Cycle-sign theorem for B₃,₂", """47. **Width cannot kill a critical tube: the full-alphabet control (321, PROVED).** The 3/2 tube with gap (1/3, 2/3) has λρ = 1, a centred gap and neutral sawtooth averages, exactly like B₃,₂'s (4/9, 5/9) tube, yet every odd integer leaves an eternal point in it, because its 2-adic digit set is the full alphabet. Any tube-emptiness argument that uses only criticality, centring and averages proves something false here; a real proof has to use slivering (2 kept of 8 for B₃,₂). Build 322 files this under its Theorem 7 with entries 9, 19, 32, 33, 40 and 43.

15. **Cycle-sign theorem for B₃,₂""")
rep("""**Update (307).** Fresh-birth pruning swept""", """**Update (321–322).** The critical 3/2 tube is a lethal control for this whole problem: same λρ = 1, same centred gap, same neutral sawtooth, and still one eternal point per odd integer. So the open (4/9, 5/9) tube can only die for a reason the 3/2 tube lacks, and the only candidate on the table is its proper 2-adic digit set (2 kept of 8). Build 322's spec states this as Theorem 7.

**Update (307).** Fresh-birth pruning swept""")
rep("## 4. Audit 269 tally, Builds 278–320", "## 4. Audit 269 tally, Builds 278–322")
rep("| **A** (local, digit-level, or a meta no-go on a tool class) | ", "| **A** (local, digit-level, or a meta no-go on a tool class) | seven-wall grouping of the catalog with witnesses, universal seam schema and verifier (322); full-alphabet critical-tube control, slivering dictionary, half-tube reduction and fresh-birth pruning (321); ")
rep("| **C** (statistics and magnitudes, killed by controls) | ", "| **C** (statistics and magnitudes, killed by controls) | (3/4)ᵗ half-tube survival law, 8 steps per decade (321); ")
rep("| **D** (finite window or finite description) | ", "| **D** (finite window or finite description) | half tube to 10¹⁰ (77 steps), critical 3/2 pieces to t = 500 (321); ")
rep("| **Empty cell** | **Still empty** (re-metered once more by w_hand, 319).", "| **Empty cell** | **Still empty** (re-metered once more by w_hand, 319; written as one seam question in 322, with the half-tube cousin \"does any ξ > 0 stay in [0, 1/2) forever?\" OPEN from 321).")
rep("## 5. Where everything lives (278–320)", "## 5. Where everything lives (278–322)")
rep("this patcher `scripts/mkbrief320.py`); this file is `harness294/MASTER_BRIEF_278_320.md` |",
    "patcher `scripts/mkbrief320.py`); `harness294/MASTER_BRIEF_278_320.md` |\n| 321 | `mahlerz321/` | `build321.md` (critical tube `scripts/tube32_321.py`, fresh birth `scripts/fresh321.py`, dictionary `scripts/dictionary321.py`, exact C engine `scripts/znumber321.c`, Fraction cross-check `scripts/zcheck321.py`, records `scripts/champ321.py`) |\n| 322 | `xray322/` | `build322.md`, `UNIVERSAL_SEAM_SPEC.md`, `universal_seam.py` (30-check verifier), this patcher `scripts/mkbrief322.py`; this file is `harness294/MASTER_BRIEF_278_322.md` |")
rep("| File | State (checked in Build 320) |", "| File | State (checked in Build 322) |")
rep("**SELFTEST PASSED** (re-run in 320)", "**SELFTEST PASSED** (re-run in 322)")
rep("| `MASTER_BRIEF_278_320.md` | this file (Milestone 320); supersedes 278_318,", "| `MASTER_BRIEF_278_322.md` | this file; supersedes 278_320, 278_318,")
L = src.split('\n')
for k, l in enumerate(L):
    if l.startswith('| `MASTER_BRIEF_278_322.md` |'):
        L.insert(k + 1, "| `../xray322/universal_seam.py` | `python3 -I universal_seam.py --verify` → **VERIFY PASSED: 30 of 30 checks** (about 2 s); imports `blindspot_harness.py` for checks T2–T3 when it sits beside it or in `harness294/` |"); break
src = '\n'.join(L)
rep("**State of the empty cell after 43 builds.**", "**State of the empty cell after 45 builds.**")
src = src.rstrip('\n') + """

Builds 321–322 change the shape of the map, not the wall. Build 321 found the cleanest lethal control in the archive: a critical tube that looks exactly like B₃,₂'s and still keeps one eternal point per odd integer, because its digit set is the full alphabet. Build 322 wrote everything on one form, an expansion rule, a proper digit set and a global target, and sorted every barrier into seven walls, each with a witness that runs in seconds. Four things survived every wall: a ghost-proof weight, exact valuations, the ghost's phase, and a linear look-ahead. Nobody has combined them, and the empty cell is still empty.
"""
# last check: no person-named labels left in prose lines (folder/file names in backticks are allowed)
bad = re.compile(r'Erd[őo]s|Mahler|Hasse|Roth|Liouville|Lyapunov|K[őo]nig|Fourier|Walsh|Hankel|Cram[ée]r|H[öo]lder|Lagarias|Terras|Ramanujan|Nagell', re.I)
for l in src.split('\n'):
    for m in bad.finditer(re.sub(r'`[^`]*`', '', l)):
        raise AssertionError('name left: ' + l[:120])
open(H + 'MASTER_BRIEF_278_322.md', 'w').write(src)
print('written', len(src), 'chars')
