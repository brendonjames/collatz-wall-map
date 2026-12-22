"""Build 594: derive milestone594/ATLAS_1_593.md from milestone551/ATLAS_1_550.md (read-only) by anchored edits.

    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone594/scripts/make_atlas594.py      writes ../ATLAS_1_593.md

Every version-2.1 entry is carried word for word. New entries from Builds 552..593 are appended at the end of their chapters, the
freshness table and the one table gain rows, Chapter VI is updated where a 552..593 run moved a sentence, and two open sentences are
added. Each edit asserts that its anchor occurs exactly once."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..')); ARCH = os.path.abspath(os.path.join(BASE, '..'))
src = open(os.path.join(ARCH, 'milestone551', 'ATLAS_1_550.md')).read()
def sub(s, old, new):
    assert s.count(old) == 1, (old[:70], s.count(old)); return s.replace(old, new)

HEAD = '# ATLAS 1–593: the theorem and no-go atlas, version 2.2'
NEW = {
'II': [
"""**II.12 The τ ladder steps to 55.** τ_87 = τ_88 = 54 and **τ_89 = 55**: no weight-54 path of the B₃,₂ relay tree survives 89 levels (all 262,136 depth-18 cones exhausted, 399,472,527,788 nodes, stitched from two runs), and a weight-55 word of length 89 does. Because a prefix of a survivor survives, **τ_d* ≥ 55 for every d ≥ 89**. Independently, no positive start of binary weight ≤ 46 free-runs more than 75 steps, which re-derives τ_68..τ_75 by a second algorithm.
*Tag:* COMPUTER-ASSISTED (+ PROVED monotonicity). *Origin:* 564, 565, 574, 591. *Reproduce:* `tau95final591/scripts/verify591.py`, `desert45_574/scripts/verify574.py`.""",
"""**II.13 The free-run ladder to m₈₃.** Every start y < 2^167 with free run ≥ 68 is listed (2,147,462,591 of them). The ladder gains m₈₁ (log₂ 162.658), m₈₂ (log₂ 165.136) and m₈₃ = 117598356414881206494106421505722877262546725046263 (log₂ 166.330), and m₈₄ > 2^167. On the universal ceiling, C(54) = 80, C(55) = 81, and R_max = 26 at both shells.
*Tag:* COMPUTER-ASSISTED. *Origin:* 560, 570, 571. *Reproduce:* `mitm84_571/scripts/verify571.py`.""",
"""**II.14 The block-jump survival law.** In u_i = (q_i + s_i)/8 the block jump is a clean 2-adic map. A closed block of length L costs exactly 8^(−L), so the block costs sum to 1/7 and 6/7 of survivors die at every switch, with block lengths independent from switch to switch. One real number β fixes every block integer by rounding, and survival is the statement that each rounded integer passes its 2-adic gate (1,548 blocks, 1,469 gates on the records K = 2..80, 0 failures).
*Tag:* PROVED (+ audited). *Origin:* 561, 564. *Reproduce:* `blockjump561/scripts/verify561.py`, `realblock564/scripts/verify564.py`.""",
"""**II.15 The switch register and the collision operator.** The bottom of the base-9 carry is a 9-adic number in closed form, B_(s+1) mod 9^k = Σ_(t=1..k) e_(s+1−t)·9^(t−1)·8^(−t). Two weighted copies run through the borrow wave agree on a column with an excess chance equal to that column's character energy, and one uniform base-9 digit kills every mod-8 character by exactly 1/9.
*Tag:* PROVED. *Origin:* 566, 567. *Reproduce:* `switchreg566/scripts/verify566.py`, `borrowwave567/scripts/verify567.py`.""",
"""**II.16 Key 7.2 and the seam weld.** One self-contained auditor re-derives the load-bearing facts of 552..591 in exact arithmetic (34 PASS, 0 FAIL), and the Key 7.2 referee keeps all 222 Key 7.1 checks and adds 66 more (full mode), with four planted faults that it must catch. Score unchanged: strict 5/7, workshop 6/7.
*Tag:* COMPUTER-ASSISTED. *Origin:* 592, 593. *Reproduce:* `seamweld592/scripts/verify592.py`, `key72arena593/scripts/key72_arena.py --verify --full`.""",
],
'III': [
"""**III.13 Weight 54 on 9,500 cells.** wt₃(2ⁿ) ≥ 54 for every n > 8 in 9,500 of the 30,465 parent cells (522's 1,450, 549's 1,100, then 3,500 and 3,450). The two stubborn batches each came down to one cell whose L = 108 bound sat at 52, killed at L = 90 (c = 354,026) and at L = 120 over 160.5 billion lifts (c = 703,644).
*Tag:* COMPUTER-ASSISTED. *Origin:* 522, 549, 577, 578. *Reproduce:* `wt54batchB_578/scripts/verify578.py`.""",
"""**III.14 The hot leaf (3, [3]) is down to its spine.** Splitting from the root's children instead of searching the root, 13 sub-cones closed dead with exact certificates, and everything under (3, [3]) is dead except the one sub-cone (7, [3, 4]).
*Tag:* COMPUTER-ASSISTED. *Origin:* 575. *Reproduce:* `coweight12_575/scripts/verify575.py`.""",
"""**III.15 More weight-3 and weight-4 stages closed.** Seven-bit weight 3: stage B is dead, so with a ≥ 1 every solution has its two lowest free bits at 17 or below. Three-bit weight 4: below 2¹⁴ the shape equation has exactly 22 solutions, and stage B closes in the window K = 14. Eight-bit weight 3, the a = 0 branch: six solutions in the box, stages A and B dead.
*Tag:* COMPUTER-ASSISTED (+ PROVED reductions). *Origin:* 580, 581, 582. *Reproduce:* `sevenbitw3_581/scripts/verify581.py`, `threebitw4_580/scripts/verify580.py`, `eightbitw3_582/scripts/verify582.py`.""",
"""**III.16 Two-bit census and the seven-term reach.** No two-bit 2^i + 2^j of trit weight 8, 10 or 12 up to 2³⁰⁰⁰⁰⁰, and weight 13 is empty up to 2^(10⁸). The seven-power masked reach counts close in all ten rows, each a degree-7 polynomial in n, for every even n from its start.
*Tag:* COMPUTER-ASSISTED (+ PROVED carry machine). *Origin:* 583, 584. *Reproduce:* `twobitw13_583/scripts/verify583.py`, `nafreach7_584/scripts/verify584.py`.""",
],
'IV': [
"""**IV.11 The weight-25 tree is 36.1657% dug.** With 505's exact engine, 201,590,522,396 of the 557,408,600,212 weight-25 integers are walked, and their exact maximum is the incumbent 279. A checkpoint lists the 2,645 roots left.
*Tag:* COMPUTER-ASSISTED. *Origin:* 536, 587. *Reproduce:* `halftubeK25_587/scripts/verify587.py`.""",
"""**IV.12 The half tube's mirror twin and the staircase defect.** The negative tube is clean on decades 1–16, and a positive slice [10¹⁸, 1.1·10¹⁸) tops out at 135. The staircase density obeys an exact finite-horizon defect law, P h_T − h_T = (2/3)^(T+1)([y < r_(T+1)] − (2/3) r_(T+1)).
*Tag:* PROVED (defect law) + COMPUTER-ASSISTED (sweeps). *Origin:* 588. *Reproduce:* `halftubedec18_588/scripts/verify588.py`.""",
],
'V': [
"""**V.13 The second certified dip, and n = 73.** Nine units can't make 2^71 − 1 (REFUTED twice, the second time in one shot over 67,772,318,132 nodes), so w_min(2^71) = 11 and 71 → 72 is a second certified dip. Nine units can't make 2^73 − 1 either, so w_min(2^73) = 11.
*Tag:* COMPUTER-ASSISTED. *Origin:* 585, 586. *Reproduce:* `unitmin71_585/scripts/verify585.py`, `unitmin75_586/scripts/verify586.py`.""",
"""**V.14 The sixth moment of the rung-3a product.** The sixth-moment class sum is 3^(k−1)(a_k − b_k), with (a, b) → (20a + 30b, a + 6b) from (1, 0), so a_(k+1) = 26a_k − 90a_(k−1) and a_k = [(7 + √79)(13 + √79)^(k−1) + (√79 − 7)(13 − √79)^(k−1)]/(2√79). a_11 = 22,559,547,424,480.
*Tag:* PROVED (+ exact check to k = 11). *Origin:* 590. *Reproduce:* `rung3amoment590/scripts/verify590.py`.""",
"""**V.15 Cycles, the swap gap and the soft landing, pushed.** The swap-gap strip is clean to L = 40,000. Cycle slices at L = 61..63 hold no primitive cycle. (306, 485) is still the unique landing below 0.0046 for N ≤ 130,000. The B₃,₂ cone is exact at B = 68, with Tmax(68) = 61 at 61,454,877,920,834,717,463.
*Tag:* COMPUTER-ASSISTED. *Origin:* 589. *Reproduce:* `cyclesL64_589/scripts/verify589.py`.""",
],
}
FRESH = """| V.13 (585, 586) | V.12 (547) | the third dip is closed: w_min(2^71) = 11, a second certified dip at 71 → 72, and w_min(2^73) = 11 |
| II.12 (591) | II.10 (516, 564) | the τ ladder steps from the 54 plateau to τ_89 = 55; the all-d floor is now 55 for d ≥ 89 |
| II.13 (571) | II.11 (544) | the free-run ladder runs to m₈₃, not 72 |
| II.16 (593) | II.10, II.11 (521, 551) | Key 7.2 replaces Key 7.1 as the live referee; the score is unchanged at strict 5/7, workshop 6/7 |
| IV.11 (587) | IV.9 (505, 536) | H_max(25) is still OPEN, but the dug share goes from 9.09% to 36.1657% with the max still 279 |
| V.15 (589) | V.9, V.10 (533, 535) | swap gap clean to L = 40,000; the (306, 485) landing is unique to N = 130,000 |
"""
VI = {
'**VI.4 H_max(25).**': """**VI.4 H_max(25).** H_max(25) ≥ 279 (exact witness), and 36.1657% of the tree, 201,590,522,396 integers, tops out at exactly 279 (587). OPEN on the other 63.8%, whose 2,645 roots sit in a checkpoint list.""",
'**VI.7 Seven-bit weight 3.**': """**VI.7 Seven-bit weight 3.** The census has 57 solutions (528). The a = 0 branch is closed at its 18 (550). With a ≥ 1, stage A is empty (550) and stage B is dead (581), so any further solution has its two lowest free bits at 17 or below. The remaining stages are OPEN.""",
'**VI.9 Co-weight 12\'s three hot leaves.**': """**VI.9 Co-weight 12's three hot leaves.** wt₃(2ⁿ) ≤ D − 13 for every n > 8 waits only on the leaves (3, [3]), (2, [2]) and (1, [1]). Everything under (3, [3]) is dead except the sub-cone (7, [3, 4]) (575). (2, [2]) and (1, [1]) were not started. OPEN. Next move: the same child-splitting driver on (7, [3, 4]).""",
'**VI.10 Weight 54, and the lone 47.**': """**VI.10 Weight 54, and the lone 47.** wt₃(2ⁿ) ≥ 54 is certified on 9,500 of 30,465 parent cells (522, 549, 577, 578); the other 20,965 are OPEN. The lone 47 off the shadow ray is a single number: all 924 survivors share one residue mod o₁₀₈, and it dies at L = 120 wherever it has been looked at (576). Off-ray co-weight below D − 47 is OPEN.""",
'**VI.11 The third dip.**': """**VI.11 The dips past 73.** The third dip is closed (V.13). w_min(2^74), w_min(2^75) and w_min(2^76) each sit at 10 or 11, with resumable nine-unit ledgers holding 30/147, 41/149 and 17/151 first terms (586). OPEN.""",
}
VI_ADD = """
**VI.12 τ_90.** 55 ≤ τ_90 (591). Whether a weight-55 word survives 90 levels is OPEN, and the (90, 55) cone checkpoint holds the finished cones.

**VI.13 The leftover sweeps.** Negative half-tube decade 17 (588) and the cycle slice (5, 63, 28), whose |D| exceeds 2^63 (589), are OPEN.
"""
TABLE = {
'| II.11 | zero-sum calendar, every j ≥ 2 | PROVED + C-A | 544 |\n': """| II.12 | τ_89 = 55, floor 55 | C-A + PROVED | 564, 565, 574, 591 |
| II.13 | free-run ladder to m₈₃ | C-A | 570, 571 |
| II.14 | block-jump survival law | PROVED | 561, 564 |
| II.15 | switch register, collision operator | PROVED | 566, 567 |
| II.16 | Key 7.2, seam weld | C-A | 592, 593 |
""",
'| III.12 | three-bit weight 4, K = 16 | C-A | 548 |\n': """| III.13 | weight 54 on 9,500 cells | C-A | 522, 549, 577, 578 |
| III.14 | hot leaf down to (7, [3, 4]) | C-A | 575 |
| III.15 | weight-3 / weight-4 stages | C-A + PROVED | 580, 581, 582 |
| III.16 | two-bit census, seven-term reach | C-A + PROVED | 583, 584 |
""",
'| IV.10 | fat-window density | PROVED | 532 |\n': """| IV.11 | weight-25 tree 36.1657% dug | C-A | 536, 587 |
| IV.12 | mirror tube, defect law | PROVED + C-A | 588 |
""",
'| V.12 | dip at n = 70 | C-A | 547 |\n': """| V.13 | second dip, n = 71 and 73 | C-A | 585, 586 |
| V.14 | sixth moment, 13 ± √79 | PROVED | 590 |
| V.15 | cycles, swap gap, soft landing | C-A | 589 |
""",
}
s = src
s = sub(s, s.split('\n', 1)[0], HEAD)
intro = s.split('\n')[2]
s = sub(s, intro, "*Build 594. Every theorem entry of version 2.1 (Chapters I–V) carried word for word, plus " + str(sum(len(v) for v in NEW.values())) +
        " new ones from Builds 552–593, in the same five chapters; a freshness table that says which entries newer builds have overtaken; and a sixth chapter of the sentences that are still open. Each entry has four parts: the exact statement, its tag, the build that made it, and where to reproduce it. The pinned numbers of the new entries are cross-checked against their origin builds' own reports by `milestone594/scripts/verify594.py`, and the cheap ones are recomputed live by the Key 7.2 referee.*")
for chap, nxt in (('II', '## Chapter III.'), ('III', '## Chapter IV.'), ('IV', '## Chapter V.'), ('V', '## Freshness')):
    s = sub(s, '\n---\n\n' + nxt, '\n\n' + '\n\n'.join(NEW[chap]) + '\n\n---\n\n' + nxt)
s = sub(s, '| V.12 (547) | V.7 (461, 490) | w_min is exact at n = 65–70 and 72, with the certified dip 11 → 10 at 69 → 70 |\n',
        '| V.12 (547) | V.7 (461, 490) | w_min is exact at n = 65–70 and 72, with the certified dip 11 → 10 at 69 → 70 |\n' + FRESH)
for k, v in VI.items():
    line = [l for l in s.split('\n') if l.startswith(k)]
    assert len(line) == 1, k
    s = sub(s, line[0], v)
s = sub(s, '\n## One table', VI_ADD + '\n## One table')
for k, v in TABLE.items(): s = sub(s, k, k + v)
rep = s[s.index('## Reproducing the atlas'):]
s = s.replace(rep, """## Reproducing the atlas

```
python3 -I -B milestone594/scripts/make_atlas594.py      # rebuilds this file from milestone551/ATLAS_1_550.md
python3 -I -B milestone594/scripts/verify594.py          # checks the atlas, the lootbox and the clean-gate record; writes milestone594/raw/verify.txt
```

The 594 verifier parses this file for every entry, the freshness table and Chapter VI. It confirms each entry has a statement, a tag from the allowed list, an origin and a pointer, and that every pointer exists in the archive. It confirms the version-2.1 text is carried word for word, and that each new entry's pinned numbers appear in its origin build's own report. It runs the name scan too.
""")
open(os.path.join(BASE, 'ATLAS_1_593.md'), 'w').write(s)
print('ATLAS_1_593.md written:', s.count('\n'), 'lines,', sum(len(v) for v in NEW.values()), 'new entries')
