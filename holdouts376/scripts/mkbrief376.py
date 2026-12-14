"""mkbrief376.py: write harness294/MASTER_BRIEF_278_376.md from MASTER_BRIEF_278_370.md plus Builds 371-376,
and append the Build 376 sync note to harness294/BLINDSPOT_CHALLENGE.md (once).  The 370 brief is left unchanged.
Text for 376 is read from holdouts376/raw/B376_brief_parts.json, written at the end of the build."""
import json, re, sys
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_370.md').read()
P = json.load(open('/mnt/project-files/holdouts376/raw/B376_brief_parts.json'))

def sub1(s, old, new):
    assert s.count(old) == 1, ('anchor not unique', old[:60], s.count(old))
    return s.replace(old, new)

s = src
s = sub1(s, '# Campaign document: Builds 278–370, the 93-build campaign', '# Campaign document: Builds 278–376, the 99-build campaign')
s = sub1(s, 'and `partypooper367/build367.md`.', 'and `partypooper367/build367.md`; 368–370 are carried from `MASTER_BRIEF_278_370.md`; 371–376 are read from `carryjump371/build371.md`, `nestedblock372/build372.md`, `mirrorodd373/build373.md`, `foresight374/build374.md`, `agerenewal375/build375.md` and `holdouts376/build376.md`.')
s = sub1(s, 'This file supersedes `MASTER_BRIEF_278_367.md`,', 'This file supersedes `MASTER_BRIEF_278_370.md`, `MASTER_BRIEF_278_367.md`,')
s = sub1(s, '356, 360, 367 and 370.)', '356, 360, 367, 370 and 376.)')

bul = '\n'.join([
 "- Build 371 found the whole story of 368's conditional floor: 341's node map read a zero residue as an empty tail, which touched exactly one cell (the 2⁸ shadow). With the representative fixed (PROVED) and 665 low sub-classes lifted through L = 18 … 78 (1.76·10⁹ cells, hot and cold agreeing), **wt₃(2ⁿ) ≥ 46 for every n > 8 (COMPUTER-ASSISTED)**. A mirror co-weight map (39·10⁹ cells) gives **wt₃(2ⁿ) ≤ D − 34 for every n > 8 off the single ray n ≡ 8 mod 1,596,218,129,234,820** (the 2⁸ shadow, where 368's D − 11 stands); its degenerate cell 2⁹(2^(n−8) − 1) = 3¹³(3^(D−13) − 1) dies through 257 (PROVED).",
 "- Build 372 nested Rung 3a's blocks: the t-period of trit i is 3^(2k−1−m−i), Σ_t|G′|⁴ = 18^(k−1) per fiber and the t-diagonal of Tr K² is 2·72^(k−1), so **any block-pairing bound of this shape has ceiling 0.89969 per trit (PROVED)**. Grouped pairing measures 0.8972 (j = 2) and 0.8916 (j = 3) (MEASURED, k ≤ 10); the proved global rate stays 0.897791.",
 "- Build 373 put the B₃,₂ coin into k-step kernels (0 mismatches in 6.4·10⁹ checks). Under uniform u the coins are i.i.d., ΣD = 0, ΣX = ¼ΣM and ΣM = 2^K(27/32)^k (PROVED); every machine has 2-adic local ghosts (B₃,₂: −5, −9) at which the running average of X/M is ≥ 2/3, so **no pointwise coin bound can hold** (PROVED). What can work is mixing: **TV(z mod 32) < 0.0300 ⇒ d < 1/9 (PROVED reduction)**, measured below 0.03 from n = 17 and 0.0032 at n = 28 (MEASURED).",
 "- Build 374 added a 4-step jump tier and a 127-bit walk entry to 345's 3x+1 cone engine (identical output at K = 1..11; 1.28× at K = 11, 774 M nodes/s) and a two-bit foresight beam that rediscovers the K = 11 and K = 12 champions blind. **Certified floors: Emax(13) ≥ 1321, Emax(14) ≥ 1428, Emax(15) ≥ 1603, Emax(100) ≥ 14,535, Emax(150) ≥ 22,153, Emax(151) ≥ 22,259 (COMPUTER-ASSISTED)**; beam slope 151.5 steps per bit against the saddle's 178.15; the wall slack at death is uniform on [0, 1) (PROVED range). B₃,₂ steering rediscovers Emax(28) = 105.",
 "- Build 375 found 346's B = 7 window-engine anomaly: at a rebase with ⌊x_L⌋ ≡ 0 mod q^B the limb count was trimmed and fraction bits ≥ 64 were dropped (PROVED; it also broke B = 1, 2, 3, 5). **Fixed engine bit-identical to 317 in counts and exact 256-bit widths for B ∈ {1, 2, 3, 5, 7, 16, 37, 128, 223} on [454000, 454001] (t ≤ 30,000) and [4171, 4172] (extinct 226,797) (COMPUTER-ASSISTED).** The phase update frac(λy + d/q) (p = q + 1) gives a zero-parameter age-lattice model: W/N 0.10138 / 0.17613 / 1/3 against 0.10135 / 0.17607 / 1/3 measured, B₅'s histogram bumps are exact atoms (3/20 holds 9.74% real, 9.72% model) (MEASURED). **The tail constant is C = 2h₀/σ² with h₀ = 1/p** (v(ℓ) PROVED; the critical-diffusion step HEURISTIC): independent digits give 31.75 / 24.60, and a family's shared digit lowers σ² by 8–11% on B₃,₂, giving 34.4–35.7 against the measured ≈ 34 (MEASURED).",
 P['bullet376']])
s = sub1(s, '\n\n---\n\n## 0. The campaign by type', '\n' + bul + '\n\n---\n\n## 0. The campaign by type')

rows = '\n'.join([
 "| **#406 weight / co-weight, after 371** | — | — | **wt₃(2ⁿ) ≥ 46 for n > 8; wt₃(2ⁿ) ≤ D − 34 off the 2⁸-shadow ray n ≡ 8 mod 1,596,218,129,234,820 (D − 11 on it); the 341 zero-residue reading fixed** | COMPUTER-ASSISTED + PROVED |",
 "| **Rung 3a nested blocks** (372) | — | — | **block-pairing route ceiling 0.89969 per trit (PROVED); grouped pairing 0.8972 / 0.8916 at j = 2 / 3 (MEASURED); global proved rate 0.897791 unchanged** | PROVED + MEASURED |",
 "| **B₃,₂ coin kernels** (373) | — | — | **no pointwise coin bound (ghost running average ≥ 2/3, PROVED); TV(z mod 32) < 0.0300 ⇒ d < 1/9 (PROVED reduction); TV 0.0032 at n = 28 (MEASURED)** | PROVED + MEASURED |",
 "| **3x+1 cone floors, after 374** | — | — | **Emax(13) ≥ 1321, Emax(14) ≥ 1428, Emax(15) ≥ 1603, Emax(100) ≥ 14,535, Emax(150) ≥ 22,153, Emax(151) ≥ 22,259 (certified); exact Emax(12) = 1241 (345)** | COMPUTER-ASSISTED |",
 "| **Tube window engine and renewal, after 375** | — | — | **exact at every block size B ≥ 1 (rebase fix, counts and 256-bit widths vs 317); W/N predicted 0.10138 / 0.17613 / 1/3 with zero parameters; C = 2h₀/σ²: 31.75 independent, 34.4–35.7 with the family's shared digit** | COMPUTER-ASSISTED + PROVED + MEASURED |",
 P['row376']])
s = sub1(s, '\n| **Wall break** | No | No | **No** (still no, after 356) | — |', '\n' + rows + '\n| **Wall break** | No | No | **No** (still no, after 376) | — |')

s = sub1(s, '## 4. Audit 269 tally, Builds 278–370', '## 4. Audit 269 tally, Builds 278–376')
tally = '\n'.join([
 '**Builds 371–376 by bucket.**', '',
 '| Bucket | What landed there |', '|---|---|',
 "| **A** (local / meta) | zero-residue representative (371); nested-block route ceiling 0.89969 (372); no pointwise coin bound, ghost running averages (373); jump-tier guard, wall-slack range (374); rebase limb bug and fix, phase update frac(λy + d/q), v(ℓ), h₀ = 1/p, C2 closed pair (375)" + P['tallyA'] + " |",
 "| **C** (statistics) | grouped pairing 0.8972 / 0.8916 (372); TV mixing of z mod 32 (373); beam slopes 151.5 vs 178.15 (374); age-lattice model, B₅ atoms, C = 2h₀/σ² with family covariance (375)" + P['tallyC'] + " |",
 "| **D** (finite window) | wt₃ ≥ 46 and co-weight D − 34 off one ray (371); Emax floors at K = 13, 14, 15, 100, 150, 151 (374); 18 exact block-size regressions (375)" + P['tallyD'] + " |",
 "| **Empty cell** | **Still empty.** " + P['tallyEmpty'] + " |", ''])
s = sub1(s, '*Checked against the files:*', tally + '\n*Checked against the files:*')

s = sub1(s, '## 5. Where everything lives (278–370)', '## 5. Where everything lives (278–376)')
loc = '\n'.join([
 "| 371 | `carryjump371/` | `build371.md` (`scripts/hot_nodemap371.py`, `scripts/cold_setup371.py`, `scripts/cold371.c`, `scripts/lift371.py`, `scripts/lift2_371.py`, `scripts/coldlift371.c`, `scripts/p0_371.py`, `scripts/degen371.py`, `scripts/shadow371.py`, `scripts/ctrl371.py`) |",
 "| 372 | `nestedblock372/` | `build372.md` (`scripts/nest372.py`, `scripts/table372.py`, `scripts/ctrl372.py`, `scripts/csgroup372.py`, `scripts/lib342.py`) |",
 "| 373 | `mirrorodd373/` | `build373.md` (`scripts/kernel373.c`, `scripts/tree373.c`, `scripts/ana373.py`, `scripts/ghostmass373.py`) |",
 "| 374 | `foresight374/` | `build374.md` (`scripts/walk128_374.c`, `scripts/regress374.sh`, `scripts/p0_374.py`, `scripts/fscore374.c`, `scripts/foresight374.py`, `scripts/burst374.py`, `scripts/b32steer374.py`, `scripts/verifyb32_374.py`, `scripts/ctrl374.py`, `scripts/anab374.py`) |",
 "| 375 | `agerenewal375/` | `build375.md` (`scripts/windowtube375.c`, `scripts/shardedtube375ref.c`, `scripts/agemc375.c`, `scripts/e2theory375.py`, `scripts/ana375.py`, `scripts/atoms375.py`, `scripts/shared375.py`, `scripts/sigreal375.py`, `scripts/tail375.py`, `scripts/dumpdiff375.py`) |",
 P['loc376']])
anchor = [l for l in s.split('\n') if l.startswith('| 370 | `frontslice370/`')][0]
s = sub1(s, anchor + '\n', anchor + '\n' + loc + '\n')

s = s.replace('(re-run in 322, 325, 327, 329, 332, 335, 340, 345, 356, 360, 367 and 370)', '(re-run in 322, 325, 327, 329, 332, 335, 340, 345, 356, 360, 367, 370 and 376)')
bl = [l for l in s.split('\n') if l.startswith('| `BLINDSPOT_CHALLENGE.md` |')][0]
s = sub1(s, bl, bl.replace('**resynced to Build 370** (sync note for 368–370 appended after the 367 note)', '**resynced to Build 376** (sync note for 371–376 appended after the 370 note)'))
mb = [l for l in s.split('\n') if l.startswith('| `MASTER_BRIEF_278_370.md` |')][0]
s = sub1(s, mb, '| `MASTER_BRIEF_278_376.md` | this file (Build 376); supersedes 278_370 and every earlier brief (all kept on disk unchanged) |')
us = [l for l in s.split('\n') if l.startswith('| `../xray322/universal_seam.py` |')][0]
s = sub1(s, us, us.replace('**VERIFY PASSED: 45 of 45 checks**', '**VERIFY PASSED: 45 of 45 checks** (re-run in 376)'))
open(H + 'MASTER_BRIEF_278_376.md', 'w').write(s)

bc = open(H + 'BLINDSPOT_CHALLENGE.md').read()
if '## Sync note, Build 376' not in bc:
    bc = bc.rstrip('\n') + '\n\n' + P['sync376'] + '\n'
    open(H + 'BLINDSPOT_CHALLENGE.md', 'w').write(bc)
print('wrote MASTER_BRIEF_278_376.md (%d lines); BLINDSPOT_CHALLENGE.md has the 376 note: %s' % (s.count('\n') + 1, '## Sync note, Build 376' in open(H + 'BLINDSPOT_CHALLENGE.md').read()))
