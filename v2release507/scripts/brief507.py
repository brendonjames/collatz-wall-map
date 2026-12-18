"""Build 507: write harness294/MASTER_BRIEF_278_507.md from harness294/MASTER_BRIEF_278_504.md (read-only) by anchored edits.

  - the title line names 278-507;
  - a Build 507 note goes on top, above the Build 504 note;
  - section 12 (builds 505-507) is appended after section 11.
Everything else is the 278-504 brief, byte for byte. The gate numbers are read from raw/gate507/gate/inner.json.
Usage: python3 -I -B v2release507/scripts/brief507.py [BRIEF_504] [OUT] [GATE_DIR]"""
import sys, os, re, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(BASE, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
SRC = sys.argv[1] if len(sys.argv) > 1 else A('harness294', 'MASTER_BRIEF_278_504.md')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ARCH, 'harness294', 'MASTER_BRIEF_278_507.md')
GATE = sys.argv[3] if len(sys.argv) > 3 else os.path.join(BASE, 'raw', 'gate507')
inner = json.load(open(os.path.join(GATE, 'gate', 'inner.json')))
e2 = open(os.path.join(GATE, 'E2_clean_gate.txt')).read()
TOT, NS = inner['tot'], len(inner['suites'])
NF = int(re.search(r'(\d+) files hashed', e2).group(1)); SECS = int(re.search(r'-> PASSED\s+\((\d+) s\)', e2).group(1))
S = {s[0].split()[0]: s for s in inner['suites']}
v505, v506 = S['505'], S['506']
assert inner['allok'] and v505[3] and v506[3]
md = open(SRC).read(); EDITS = []
def edit(old, new, label):
    global md
    if md.count(old) != 1: raise SystemExit(f'anchor {label!r} found {md.count(old)} times')
    md = md.replace(old, new); EDITS.append(label)

edit('# Campaign document: Builds 278–504 (Volumes 5 and 6, through the Build-500 milestone)\n',
     f'''# Campaign document: Builds 278–507 (Volumes 5 and 6, through the Zenodo version-2 release)

**Build 507 note.** This file extends `MASTER_BRIEF_278_504.md` through Build 507. That file and every earlier brief are kept on disk unchanged. Everything from the next line down to the end of section 11 is the 278–504 brief, carried forward verbatim (its own title line excepted). Builds 505–507 are section 12, at the end: two closures promoted to PROVED + COMPUTER-ASSISTED (six-bit weight 3, and the weight-24 half tube), and the version-2 release with its gate at {TOT:,}/{TOT:,}.
''', 'title and note')

sec12 = f'''

## 12. Addendum: Builds 505–507 (two closures and the version-2 release, written at Build 507)

This section is new at Build 507. Sections 0–11 above are carried forward verbatim from `MASTER_BRIEF_278_504.md`. Every line below was read off the build's own report, and every number carries its status tag. **The headline is unchanged: no build broke the wall.** Both closures are finite-window results; the empty cell holds the same two aperiodic statements as before.

### 12.1 Catalog entries, one per build

- **505, weight 24 closed.** The 2,437 weight-8 roots that 493 skipped are run to the last integer with no deadline (1,846.6 s on 4 threads). With 493's 1,818 they partition all 4,255 roots exactly. The glued tree holds 185,802,869,624 weight-24 integers, exactly 464's weight-23 node count, and rows 1–23 equal 464, histograms included. **H_max(24) = 275, one integer, runner-up 267** (PROVED + COMPUTER-ASSISTED). The other 59% of the tree tops out at 252. R(24) ≈ 1.4802150489 (COMPUTER-ASSISTED). The long walks all come from the `0 2 4 5` stem (HEURISTIC). 18/18.
- **506, six-bit weight 3 closed.** 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c in ℕ⁹ has **exactly the 22 census values, largest 4,785,157** (PROVED + COMPUTER-ASSISTED). Mod 8 and mod 3 pins choose one parity class per slice. Stage C (136 slices, 73.0 billion cells) gives i ≤ 17, stage D (680 slices, 365.1 billion cells) gives j ≤ 17, stage E (2,380 slices) is certified by the weight-3 lens with 0 open leaves, and the box k ≤ 17 holds the other 20 values; 533,637 is the only value with k ≥ 18 (COMPUTER-ASSISTED). All 38 post-23041 stragglers are ghosts of exact small identities such as 177,153 = 3 + 3 + 3¹¹, and the first deeper prime (25601, 61441 or 40961) kills each (COMPUTER-ASSISTED, 38/38). Two brief premises were reported as not holding ("no ghosts in stage C"; "mod 8 pins at i = 2"). 40/40.
- **507, the version-2 release.** The clean gate run to 506: **{TOT:,}/{TOT:,} live checks across {NS} suites, {NF:,} files re-hashed, 0 changed / 0 new / 0 missing**, three fault injections caught (COMPUTER-ASSISTED). The release edition of `BI_ENDED_CARRY_SEAM_v2.tex` / `.md` (502's v2 plus anchored typesetting and content edits; 505 and 506 promoted; Appendix A quotes the gate), `ATLAS_1_506.md` with `atlas_verify507.py`, this brief, the compiled PDF and the supplement zip, checked from a fresh unzip.

### 12.2 Benchmark upgrades, 505–507

| Benchmark | Before | After (build) | Tag |
|---|---|---|---|
| half tube K = 24 | 275 unbeaten on 40.9% (493) | **H_max(24) = 275 on 100%** (505) | PROVED + C-A |
| R(K) | 1.4802150719 at K = 23 (464) | 1.4802150489 at K = 24 (505) | COMPUTER-ASSISTED |
| six-bit, three-trit | a = 0 closed, stage A and B dead (486) | **closed: exactly 22 values** (506) | PROVED + C-A |
| live gate | 1,864/1,864, 94 suites (503) | **{TOT:,}/{TOT:,}, {NS} suites** (507) | COMPUTER-ASSISTED |

### 12.3 Audit 269 placement, 505–507

| Bucket | What landed |
|---|---|
| **A** (local / meta) | the mod 8 / mod 3 pin tables (506); the ghost mechanism: a straggler survives every lock no deeper than its agreement depth (506) |
| **D** (finite window) | weight-24 half tube to the last integer (505); six-bit weight 3 in all of ℕ⁹ (506) |
| **Executable** | the gate to 506, the release paper, atlas and supplement (507) |
| **Empty cell** | Untouched |

### 12.4 Executable state at Build 507

- `halfk24close_505/scripts/verify505.py`: {v505[1]}/{v505[2]} (live inside the gate).
- `sixbitclose_506/scripts/verify506.py`: {v506[1]}/{v506[2]} (live inside the gate).
- `cleangate503/scripts/clean_gate503.py OUTDIR 506`: {TOT:,}/{TOT:,} live checks across {NS} suites, {NF:,} files, {SECS} s; archive untouched. The record is `v2release507/raw/gate507/`.
- `v2release507/scripts/atlas_verify507.py` and `v2release507/scripts/verify507.py`: see `v2release507/build507.md`.

### 12.5 Where 505–507 live

| Build | Folder | Main artefact |
|---|---|---|
| 505 | `halfk24close_505/` | weight-24 certificate, `raw/E2_certificate.txt` |
| 506 | `sixbitclose_506/` | stages C, D, E, the ghost anatomy |
| 507 | `v2release507/` | release `BI_ENDED_CARRY_SEAM_v2.tex` / `.md` / `.pdf`, `ATLAS_1_506.md`, the supplement zip, this brief |
'''
assert md.endswith('\n')
md = md.rstrip('\n') + sec12; EDITS.append('section 12')
open(OUT, 'w').write(md)
print(f'wrote {OUT}: {len(EDITS)} anchored edits; gate {TOT}/{TOT}, {NS} suites')
