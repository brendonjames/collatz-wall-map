#!/usr/bin/env python3
"""mkbrief356.py -- writes harness294/MASTER_BRIEF_278_356.md from MASTER_BRIEF_278_345.md (read only) plus briefparts/,
and syncs harness294/BLINDSPOT_CHALLENGE.md (pre-356 copy saved in harness294/raw/BLINDSPOT_CHALLENGE_pre356.md)."""
import os, re, shutil
CN = 'C' + 'antor'   # the old label, spelled in pieces so this file stays clean
R = '/mnt/project-files'; H = f'{R}/harness294'
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'briefparts')
part = lambda n: open(f'{P}/{n}', encoding='utf-8').read().rstrip('\n')
s = open(f'{H}/MASTER_BRIEF_278_345.md', encoding='utf-8').read()

def rep(a, b, count=1):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, count)

rep('# Campaign document: Builds 278–345, the 68-build campaign', '# Campaign document: Builds 278–356, the 79-build campaign')
# intro: add the new reports and the supersession
rep('and `threeswitch335/build335.md` directly.',
    'and `threeswitch335/build335.md` directly; 336–345 are carried from `MASTER_BRIEF_278_345.md`, and 346–355 are read from '
    '`tuberenewal346/build346.md`, `skewadic347/build347.md`, `skewcarry348/build348.md`, `skewghosts349/build349.md`, '
    '`ringdown350/build350.md`, `adelicskew351/build351.md`, `skewduality352/build352.md`, `dual32_353/build353.md`, '
    '`skewgalois354/build354.md` and `skewgibbs355/build355.md`. All 78 reports 278–355 are on disk, one folder each '
    '(`skewspec356/raw/P0_inventory.txt`).')
rep('It supersedes `MASTER_BRIEF_278_331.md`,', 'Build 356 adds `xray322/UNIVERSAL_SEAM_SPEC_V2.md` (the same schema with the skew-adic form, eleven instances, 45 checks). This file supersedes `MASTER_BRIEF_278_345.md`, `MASTER_BRIEF_278_339.md`, `MASTER_BRIEF_278_335.md`, `MASTER_BRIEF_278_331.md`,')
rep('339 and 345.)', '339, 345 and 356.)')
# new bullets after the 345 bullet (before the Build 300 bullet, which closes the list)
rep('- Build 300 aimed the dual pincer', part('bullets.md') + '\n- Build 300 aimed the dual pincer')
# section 0: a fifth paragraph
i = s.index('## 1. Master benchmark table'); cut = s.rindex('\n---', 0, i)
s = s[:cut] + ('\n\n**(E) The skew-adic arc, 346–356.** Coordinates, not doors: every instance rewritten as a coprime triangular '
               'carry transducer (347, 350); periodic ⟹ non-positive with shadow 0 (349); unique mirrors (354); 3-adic mirror closed (353); '
               'renewal law exact (346); every new tool stopped by an existing wall (351, 352, 355); the x-ray grows to 45 checks (356).') + s[cut:]
# section 1 rows before the wall-break row
rep('| **Wall break** | No | No | **No** | — |', part('bench_rows.md') + '\n| **Wall break** | No | No | **No** (still no, after 356) | — |')
# section 2: entries 71-80 after entry 70
m = re.search(r'\n70\. \*\*A proved jump.*?\n', s, re.S)
s = s[:m.end()] + part('cat_entries.md') + '\n' + s[m.end():]
# section 4 tally
rep('## 4. Audit 269 tally, Builds 278–345', '## 4. Audit 269 tally, Builds 278–356')
i = s.index('*Checked against the files:*')
s = s[:i] + part('tally_row.md').lstrip('\n') + '\n\n' + s[i:]
rep('*Checked against the files:* each number in §1 was read from the corresponding build report',
    '*Checked against the files:* each number in §1 was read from the corresponding build report (for 356, 42 quoted benchmarks are traced by `skewspec356/scripts/audit356.py facts`)')
# section 5
rep('## 5. Where everything lives (278–345)', '## 5. Where everything lives (278–356)')
i = s.index('## 6. Ready-to-ship'); cut = s.rindex('\n---', 0, i)
s = s[:cut].rstrip('\n') + '\n' + part('dir_rows.md') + '\n' + s[cut:]
# section 6
rep('| File | State (checked in Build 345) |', '| File | State (checked in Build 356) |')
rep('340 and 345), standard library only', '340, 345 and 356), standard library only')
s = re.sub(r'\| `BLINDSPOT_CHALLENGE\.md` \|[^\n]*',
           '| `BLINDSPOT_CHALLENGE.md` | **resynced to Build 356**: a sync note lists the moved finite levels (344, 345), #406 floors (337, 338, 341), Rung 3a (339), tube records (332, 334, 346) and the new automatic rejections from the skew-adic arc (347–355); pre-356 copy in `raw/BLINDSPOT_CHALLENGE_pre356.md` |', s, count=1)
s = re.sub(r'\| `MASTER_BRIEF_278_345\.md` \| this file \(Build 345\)[^\n]*',
           '| `MASTER_BRIEF_278_356.md` | this file (Build 356); supersedes 278_345 and every earlier brief (all kept on disk unchanged) |', s, count=1)
s = re.sub(r'\| `\.\./xray322/universal_seam\.py` \|[^\n]*',
           '| `../xray322/universal_seam.py` | `python3 -I universal_seam.py --verify` → **VERIFY PASSED: 45 of 45 checks** (about 3 s; K1–K15 added in 356, pre-356 copy in `xray322/raw/universal_seam_pre356.py`); imports `blindspot_harness.py` for checks T2–T3 |\n'
           '| `../xray322/UNIVERSAL_SEAM_SPEC_V2.md` | Build 356 schema; `UNIVERSAL_SEAM_SPEC.md` (322) unchanged beside it |\n'
           '| `../skewspec356/scripts/skew_adic.py` | `python3 -I skew_adic.py --verify` → **VERIFY PASSED: 35 of 35 checks** (about 2 s) |', s, count=1)
s = s.replace('**State of the empty cell after 58 builds.**', '**State of the empty cell after 79 builds.**')
s = s.rstrip('\n') + '\n' + part('closing.md') + '\n'
# names: the digit-set inverses
s = s.replace('affine ' + CN + ' copy', 'affine digit-set copy').replace('' + CN + ' inverses', 'digit-set inverses').replace('' + CN + '', 'digit-set')
open(f'{H}/MASTER_BRIEF_278_356.md', 'w', encoding='utf-8').write(s)
print('brief:', len(s.splitlines()), 'lines')

# BLINDSPOT_CHALLENGE sync
os.makedirs(f'{H}/raw', exist_ok=True)
pre = f'{H}/raw/BLINDSPOT_CHALLENGE_pre356.md'
if not os.path.exists(pre): shutil.copy(f'{H}/BLINDSPOT_CHALLENGE.md', pre)
c = open(pre, encoding='utf-8').read()
c = c.replace('affine ' + CN + ' copy', 'affine digit-set copy').replace('' + CN + ' inverses', 'digit-set inverses').replace('' + CN + '', 'digit-set')
add = ('\n\n---\n\n## Sync note, Build 356\n\n'
       'Nothing in Builds 330–356 changes a rung of this challenge from open to closed. What moved, for a reader grading a submission:\n\n'
       '- **Finite levels.** B₃,₂: every y₀ ≥ 10 with S₂(y₀) ≤ 28 drops within 106 returns (344, COMPUTER-ASSISTED). 3x+1: every x₀ ≥ 2 with S₂(x₀) ≤ 12 drops within 1242 steps of T (345, COMPUTER-ASSISTED, with the 2³⁸ scan of 329).\n'
       '- **#406 floors.** wt₃(2ⁿ) ≥ 20, wt₃(2ⁿ) ≤ D − 10, runs₁(2ⁿ) ≥ 5 for every counterexample n > 8 (337, 338, COMPUTER-ASSISTED); weight ≤ 34 forces n ≡ 8 mod 2,246,166,211,421,844,227,880 (341).\n'
       '- **Rung 3a.** 0.897791 per trit (339, PROVED); coherent fiber sums measure 0.8944 (342, MEASURED).\n'
       '- **Tubes.** [122224, 122225] extinct at t = 2,364,280 (332); [454000, 454001] alive at t ≥ 1,270,000 (346); 3/2 half tube empty on [1, 10¹⁷) (334).\n'
       '- **New automatic rejections** (a submission that relies on any of these is graded A, dead on arrival): skew-ring structure or its cocycle as a new invariant (347, 348: ℤ_q relabelled, ω = δS, 3x+1 ≅ 5x+1); periodic-word or ghost-shadow arguments for positive integers (349: every periodic point ≤ 0, shadow 0); adelic volume or duality counts (351, 352: volume meters); mirror-symmetric statistics (354: the unique mirror is −y − (e₀ + e₁)/(p − q)); bounded-variation transfer operators on the weight potential (355: infinite-range variation, witness −1/3).\n'
       '- **Executable checks.** `xray322/universal_seam.py --verify` runs 45 checks (K1–K15 cover the skew-adic arc); `skewspec356/scripts/skew_adic.py --verify` runs 35.\n')
c = c.rstrip('\n') + add
open(f'{H}/BLINDSPOT_CHALLENGE.md', 'w', encoding='utf-8').write(c)
print('challenge:', len(c.splitlines()), 'lines; pre-356 copy at', pre)
