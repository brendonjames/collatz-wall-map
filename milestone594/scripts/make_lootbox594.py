"""Build 594: writes milestone594/LOOTBOX_594.md, the executive summary of Builds 565..594.
Check counts are read from each build's own raw/verify.txt; the clean-gate line is read from raw/gate594/E2_clean_gate.txt when present.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone594/scripts/make_lootbox594.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..')); ARCH = os.path.abspath(os.path.join(BASE, '..'))
names = {}
for d in os.listdir(ARCH):
    m = re.search(r'(\d{3})$', d)
    if m and 565 <= int(m.group(1)) <= 593 and os.path.isdir(os.path.join(ARCH, d)): names[int(m.group(1))] = d
def count(n):
    p = os.path.join(ARCH, names[n], 'raw', 'verify.txt')
    if not os.path.exists(p): return None
    m = re.search(r'(\d+) PASS, (\d+) FAIL', open(p).read().strip().split('\n')[-1]); return (int(m.group(1)), int(m.group(2))) if m else None
ROWS = {
565: ('τ push resumed at (89, 54)', 'OPEN at the wall, 152,962 / 262,136 cones banked; exact k = 6 lookahead tested and shelved'),
566: ('switch register closed form', 'B_(s+1) mod 9^k in closed form; the ghosts written into the bottom columns (PROVED)'),
567: ('collision operator', 'excess agreement = character energy; the 1/9 law (PROVED)'),
568: ('drain tree to depth 38', '2^39 − 1 nodes walked; both two-scalar conditions hold at depths 16..38 (C-A)'),
569: ('entry-delay atlas', 'm* barely depends on the root: every clean entry by depth 27 (MEASURED)'),
570: ('window to 2^164', 'm₈₁ found; C(54) = 80, R_max(54) = 26 (C-A)'),
571: ('window to 2^167', 'm₈₂, m₈₃; m₈₄ > 2^167; C(55) = 81, R_max(55) = 26 (C-A)'),
572: ('rounded gate as a phase sum', 'discrepancy identity PROVED; "variance below random" is not a theorem for every window'),
573: ('pair repulsion', 'v₂(W − W′) = 3r exactly (PROVED); real repulsion on the corner cube (MEASURED)'),
574: ('bit desert to weight 46', 'no start of weight ≤ 46 free-runs past 75; τ_d* ≥ 47 for d > 75 (C-A)'),
575: ('hot leaf (3, [3])', '13 sub-cones dead; only (7, [3, 4]) OPEN (C-A)'),
576: ('the lone 47', 'one residue, one number; dies at L = 120 wherever looked (C-A)'),
577: ('weight 54, batch A', '+3,500 cells certified (C-A)'),
578: ('weight 54, batch B', '+3,450 cells; 9,500 of 30,465 in total (C-A)'),
579: ('blind R = 5 ray', 'dead past 5·10¹³; the 2⁸ shadow ray carries ≥ 20 zeros (C-A)'),
580: ('three-bit weight 4, stage B', '22 tiny solutions below 2¹⁴; stage B closed at K = 14 (C-A)'),
581: ('seven-bit weight 3, stage B', 'dead (C-A)'),
582: ('eight-bit weight 3, a = 0', 'six solutions; stages A, B dead; stage C dead but one ghost family (C-A)'),
583: ('two-bit weights 8, 10, 12, 13', 'nothing up to 2³⁰⁰⁰⁰⁰; weight 13 empty to 2^(10⁸) (C-A)'),
584: ('seven-term reach counts', 'all ten rows PROVED for every even n'),
585: ('w_min(2^71) = 11', 'REFUTED twice; the second certified dip 71 → 72 (C-A)'),
586: ('w_min(2^73) = 11', 'n = 74..76 at 10 or 11, OPEN with ledgers (C-A)'),
587: ('weight-25 tree 36.1657% dug', 'max still 279; 2,645 roots checkpointed (C-A)'),
588: ('mirror half tube', 'decades 1–16 clean; defect law PROVED; decade 17 OPEN'),
589: ('cycles, swap gap, cone 68', 'no primitive cycle L = 61..63; gap clean to 40,000; Tmax(68) = 61 (C-A)'),
590: ('sixth moment', 'a_(k+1) = 26a_k − 90a_(k−1), roots 13 ± √79 (PROVED)'),
591: ('τ_89 = 55', 'full (89, 54) exhaustion + weight-55 witness; floor 55 for d ≥ 89 (C-A)'),
592: ('seam weld', 'one exact auditor over 552..591, 34 checks, 0 FAIL; one cosmetic slip found in 552'),
593: ('Key 7.2 arena', 'Key 7.1 kept whole, layer 7 added, 4/4 planted faults caught; score 5/7 strict, 6/7 workshop'),
}
tot = [0, 0]; lines = []
for n in range(565, 594):
    c = count(n); t, w = ROWS[n]
    if c: tot[0] += c[0]; tot[1] += c[1]
    lines.append(f'| {n} | `{names.get(n, "?")}/` | {t} | {w} | {c[0] if c else "?"} / {c[1] if c else "?"} |')
gate = ''
gp = os.path.join(BASE, 'raw', 'gate594', 'E2_clean_gate.txt')
if os.path.exists(gp):
    gl = [l for l in open(gp).read().split('\n') if l.startswith('CLEAN GATE:')]; gate = gl[0] if gl else ''
out = f"""# LOOTBOX 594: what the 565–594 queue brought home

*Build 594. Thirty builds, run back to back and unattended, each one behind its own exit gate: a fresh verifier with 0 FAIL, a name scan with 0 hits, the blind-spot harness self-test, a clean `/tmp`, and an archive diff of 0 against the queue's starting snapshot.*

## The trophies

1. **τ_89 = 55** (591). The 54 plateau at d = 87, 88 ends: the full (89, 54) search, stitched across 565 and 591, exhausts all 262,136 cones, and a weight-55 word survives 89 levels. The all-d floor is now **τ_d* ≥ 55 for d ≥ 89**.
2. **The second certified dip** (585, 586). w_min(2^71) = 11, so 71 → 72 dips just like 69 → 70. And w_min(2^73) = 11 too.
3. **The sixth moment in closed form** (590). It is driven by 13 ± √79, and the fourth moment's flat 3^(k−1)·6^(k−1) drops out as a regression.
4. **The free-run ladder to m₈₃** (570, 571). Two windows, 2.1 billion listed starts, three new rungs, R_max stuck at 26 for two shells.
5. **Weight 54 on 9,500 cells** (577, 578). That's up from 2,550; both stubborn cells were broken by one more modulus.
6. **The bit desert to weight 46** (574). Nothing of weight ≤ 46 free-runs past 75, which re-derives τ_68..τ_75 by a second road.
7. **Proved machinery** (566, 567, 572, 573, 584, 588): the switch register's closed form, the collision operator's 1/9 law, the discrepancy identity, the exact v₂ = 3r repulsion, the ten seven-term reach rows and the staircase defect law.
8. **The seam weld and Key 7.2** (592, 593). One auditor re-derives 552..591 from scratch, and the referee now carries everything with four planted faults it has to catch.

## Every build, with its own verifier count

| build | folder | what | outcome | verify PASS / FAIL |
|---|---|---|---|---|
""" + '\n'.join(lines) + f"""
| 594 | `milestone594/` | clean gate, atlas, this lootbox | see below | `raw/verify.txt` |

Verifier checks across 565..593: **{tot[0]:,} PASS, {tot[1]} FAIL**, as recorded by each build's own `raw/verify.txt`.

## The clean gate

{('`' + gate + '`') if gate else 'Recorded in `raw/gate594/E2_clean_gate.txt` once the gate has run.'}

The gate copies the whole archive to `/tmp`, binds the copy over the project path inside a private mount namespace, and runs every verifier from 416 to 593 there, along with the Key referees up to 7.2, the atlas checker, the harness and a name scan of every .md in 552..594. Then it hashes the real tree again. Four doctored files, a comparer self-test and the Key 7.2 fault test all have to turn red.

## Score

Strict **5/7**, workshop **6/7**, unchanged since Key 7.0. Every new result is either a finite certificate or a closed form. None of them is an all-K law for Lock 5a or Lock 5b, so **no 6/7 claim is made**.

## Handoff: the cheapest next moves

- **τ_90**: resume `tau95final591/raw/cones/cones_m90_K55.txt` with the same engine (`freecap591.c`). A witness at weight 55 would make τ_90 = 55; exhaustion would make it 56.
- **w_min(2^74..76)**: resume 586's ledgers (30/147, 41/149 and 17/151 first terms done), on the 2^16·3^8 table.
- **H_max(25)**: run the 2,645 roots in `halftubeK25_587/raw/R1_runlist_next.txt` (about 63.8% of the tree).
- **(7, [3, 4])**: run 575's child-splitting driver on the spine sub-cone, then start (2, [2]) and (1, [1]).
- **Weight 54**: resume the batch chain at sorted parent 9,350.
- **Leftovers**: negative decade 17 (588), cycle slice (5, 63, 28) with a wider engine (589), the 545 prefactor tightening (590).
"""
open(os.path.join(BASE, 'LOOTBOX_594.md'), 'w').write(out)
print('LOOTBOX_594.md written;', tot, 'gate line:', bool(gate))
