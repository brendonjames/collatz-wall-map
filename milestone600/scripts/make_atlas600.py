"""Build 600: derive milestone600/ATLAS_1_599.md from milestone594/ATLAS_1_593.md (read-only) by anchored edits.

    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone600/scripts/make_atlas600.py      writes ../ATLAS_1_599.md

Every version-2.2 entry is carried word for word. New entries from Builds 594..600 are appended at the end of their chapters, the
freshness table and the one table gain rows, and the Chapter VI sentences that 595..600 moved are rewritten in place (the old sentence
is quoted in the freshness note). Numbers of the 599 entry are read from tau90halftube599/raw/AB.json, not typed. Each edit asserts
that its anchor occurs exactly once."""
import os, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..')); ARCH = os.path.abspath(os.path.join(BASE, '..'))
src = open(os.path.join(ARCH, 'milestone594', 'ATLAS_1_593.md')).read()
AB = json.load(open(os.path.join(ARCH, 'tau90halftube599', 'raw', 'AB.json')))
cov = Fr(AB['cov']); pct = f'{float(cov) * 100:.4f}%'; cones = AB['cones']
def sub(s, old, new):
    assert s.count(old) == 1, (old[:70], s.count(old)); return s.replace(old, new)

HEAD = '# ATLAS 1–599: the theorem and no-go atlas, version 2.3'
NEW = {
'II': [
"""**II.17 The s0-stratified corner law.** Split the nonzero corners of depth d by the step s0 of their first switch. With x = 16/49 the B₃,₂ step factors are exactly max 1 + x = 65/49 and min x²(1 + x) = 16640/117649. The full top-state energy E_d = 8·Σ_q P(q)² − 1 never exceeds the mixture bound Σ share(s0)·E(s0) (convexity of Σ P²), and the share of corners whose first switch comes in the last L0 steps is at most an explicit constant times (x³/min step)^d. Both are checked in exact fractions on every row d = 2..37 for B₃,₂ and its twin.
*Tag:* PROVED (convex bound, tail bound) + COMPUTER-ASSISTED (rows to d = 37). *Origin:* 595. *Reproduce:* `borrowweld595/scripts/verify595.py`.""",
"""**II.18 Key 7.3 and the clean gate over 416..599.** The Key 7.3 referee keeps every Key 7.2 check and adds layer 8 for 593..599 (corner law, off-ray kill, hot-leaf cover, nine-unit ledgers, τ₉₀ checkpoint, K = 25 coverage, eighth moment), with four planted faults it must catch. The clean gate runs every per-build verifier 416..599 on a scratch copy bound over the archive inside a private mount namespace and leaves 0 bytes and 0 timestamps changed. Score unchanged: strict 5/7, workshop 6/7.
*Tag:* COMPUTER-ASSISTED. *Origin:* 600. *Reproduce:* `milestone600/scripts/key73_arena.py --verify --full`, `milestone600/scripts/clean_gate600.py`.""",
],
'III': [
"""**III.17 The off-ray ceiling reaches D − 45.** wt₃(2ⁿ) ≤ D − 45 for every n > 8 off the 2⁸ shadow ray. The lone 47 cell clears 48: all 132 classes of its L = 120 kill are dead, 278,694,268,908 lifts with 0 survivors and every bound ≥ 48. The other 175 off-ray cells, certified only at threshold 44 before, all come back with no survivors at threshold 45.
*Tag:* COMPUTER-ASSISTED. *Origin:* 421, 549, 576, 596. *Reproduce:* `offray7bit596/scripts/verify596.py`.""",
"""**III.18 Co-weight 12 is closed: wt₃(2ⁿ) ≤ D − 13 for every n > 8.** The co-weight 12 tree splits into the tail j ≥ 23 (453), the top leaves j = 4..22 (524) and the three hot leaves j = 1, 2, 3. Entered through their children, the hot leaves are covered by 27 dead sub-cones with nothing open: (3, [3]) by 16 (its spine (k, [3, 4]) snaps at k = 9), (2, [2]) by 6 (its spine (k, [2, 4]) snaps at k = 7), (1, [1]) by 5, every one killed by 6481 alone.
*Tag:* COMPUTER-ASSISTED. *Origin:* 453, 524, 575, 597. *Reproduce:* `coweight12spine597/scripts/verify597.py`.""",
],
'IV': [
f"""**IV.13 The weight-25 tree is {pct} dug.** {AB['done']} more of the 2,645 checkpointed roots are walked with 587's engine, unchanged: {AB['s25']:,} more weight-25 integers, so {AB['covered']:,} of the 557,408,600,212 are walked, and their exact maximum is still the incumbent 279. The {AB['left']:,} roots left are listed for the next resume.
*Tag:* COMPUTER-ASSISTED. *Origin:* 536, 587, 599. *Reproduce:* `tau90halftube599/scripts/verify599.py`.""",
],
'V': [
"""**V.16 No third dip: w_min(2⁷⁴) = w_min(2⁷⁵) = w_min(2⁷⁶) = 11.** Nine units 2^a·3^b never sum to 2ⁿ − 1 at n = 74, 75, 76: every first term (147, 149 and 151 of them) is dug to the bottom, across ledgers resumed from 586. Ten units do (586's witnesses, re-summed).
*Tag:* COMPUTER-ASSISTED. *Origin:* 586, 598. *Reproduce:* `unitdip76_598/scripts/verify598.py`.""",
"""**V.17 The eighth moment in closed form.** The carry machine's eighth-moment step is (a, b) → (70a + 112b, 8a + 29b) from (1, 0), so a_(k+1) = 99·a_k − 1134·a_(k−1), the class sums obey C_(k+1) = 297·C_k − 10206·C_(k−1) with minimal order 2, and a_k = (1/2 + (41/1170)√65)·r₊^(k−1) + (1/2 − (41/1170)√65)·r₋^(k−1), r± = (99 ± 9√65)/2, exactly in Q(√65). The per-trit RMS ladder reads 2^(1/2), 6^(1/4), (13 + √79)^(1/6), r₊^(1/8) = 1.41421, 1.56508, 1.67251, 1.74451.
*Tag:* PROVED. *Origin:* 590, 600. *Reproduce:* `milestone600/scripts/octic600.py`.""",
],
}
s = src
s = sub(s, s.split('\n', 1)[0], HEAD)
intro = s.split('\n')[2]
s = sub(s, intro, "*Build 600. Every entry of version 2.2 (Chapters I–V) carried word for word, plus " + str(sum(len(v) for v in NEW.values())) +
        " new ones from Builds 594–600, in the same five chapters; the freshness table and the one table extended; and the Chapter VI sentences that 595–600 moved rewritten, with what changed. Each entry has four parts: the exact statement, its tag, the build that made it, and where to reproduce it. The pinned numbers of the new entries are cross-checked against their origin builds' own records by `milestone600/scripts/verify600.py`, and the cheap ones are recomputed live by the Key 7.3 referee.*")
for chap, nxt in (('II', '## Chapter III.'), ('III', '## Chapter IV.'), ('IV', '## Chapter V.'), ('V', '## Freshness')):
    s = sub(s, '\n---\n\n' + nxt, '\n\n' + '\n\n'.join(NEW[chap]) + '\n\n---\n\n' + nxt)
FRESH = [
    '| II.18 (600) | II.16 (593) | Key 7.3 replaces Key 7.2 as the live referee; the score is unchanged at strict 5/7, workshop 6/7 |',
    '| III.18 (597) | III.10, III.14 (524, 575) | co-weight 12 is closed on every leaf, so the global bound wt₃(2ⁿ) ≤ D − 13 is no longer OPEN |',
    '| III.17 (596) | VI.10 of version 2.2 | the off-ray ceiling is D − 45, certified; 421 had certified its other 175 cells at threshold 44 only, so the earlier "below D − 47" reading was too generous |',
    f'| IV.13 (599) | IV.11 (587) | the dug share of the weight-25 tree goes from 36.1657% to {pct}, max still 279 |',
    '| V.16 (598) | V.13 (586) | w_min is 11 at n = 74, 75, 76: no third dip in 73..76 |',
    '| V.17 (600) | V.14 (590) | the moment ladder reaches the eighth moment, driven by (99 ± 9√65)/2 |',
]
last = '| V.15 (589) | V.9, V.10 (533, 535) | swap gap clean to L = 40,000; the (306, 485) landing is unique to N = 130,000 |\n'
s = sub(s, last, last + '\n'.join(FRESH) + '\n')
VI = {
'**VI.4 H_max(25).**': f"**VI.4 H_max(25).** H_max(25) ≥ 279 (exact witness), and {pct} of the tree, {AB['covered']:,} integers, tops out at exactly 279 (587, 599). OPEN on the rest, whose {AB['left']:,} roots sit in `tau90halftube599/raw/R2_runlist_next.txt`.",
'**VI.7 Seven-bit weight 3.**': "**VI.7 Seven-bit weight 3.** The census has 57 solutions with trit exponents ≤ 60, 18 with a = 0 and 39 with a ≥ 1 (528, re-derived from scratch in 596). The a = 0 branch is closed at its 18 (550). With a ≥ 1, stages A and B are dead (550, 581), and stages C, D, E, F (136, 680, 2,380 and 6,188 slices) have never been run (596's audit). OPEN; a closure has to list 57 values, not 18.",
'**VI.9 Co-weight 12\'s three hot leaves.**': "**VI.9 Co-weight 13.** Co-weight 12 is closed (III.18), so wt₃(2ⁿ) ≤ D − 13 for every n > 8. Co-weight 13, the step to D − 14, is OPEN. Next move: the same split-on-timeout driver, started at the children of every leaf instead of its root.",
'**VI.10 Weight 54, and the lone 47.**': "**VI.10 Weight 54, and the off-ray ceiling.** wt₃(2ⁿ) ≥ 54 is certified on 9,500 of 30,465 parent cells (522, 549, 577, 578); the other 20,965 are OPEN. Off the shadow ray the ceiling is D − 45 (III.17); the 47 cell is already ≥ 48, so D − 46 and D − 48 wait only on the other 175 cells at thresholds 46 and 48, priced at about 1.5 h and 3–4 h on 4 cores (596). OPEN.",
'**VI.11 The dips past 73.**': "**VI.11 The dips past 76.** w_min(2ⁿ) = 11 at n = 73..76 (586, 598). Whether a third dip exists anywhere is OPEN; n ≥ 77 has not been searched at nine units.",
'**VI.12 τ_90.**': f"**VI.12 τ_90.** 55 ≤ τ_90 (591). Whether a weight-55 word survives 90 levels is OPEN: the (90, 55) search has finished {cones:,} of 262,137 depth-18 cones with no weight-55 survivor (591, 599); the cone checkpoint `tau90halftube599/raw/cones/cones_m90_K55.txt` holds them, and a resume skips every finished cone.",
'**VI.13 The leftover sweeps.**': "**VI.13 The leftover sweeps.** Negative half-tube decade 17 (588) and the cycle slice (5, 63, 28), whose |D| exceeds 2^63 (589), are OPEN. The 545 prefactor tightening was tried in 600: the per-depth constant moves only from 0.909686 at d = 10 to 0.909677 from d = 20 on, because the m = 2 piece sets it; that route is spent. The entry-depth question of 595 stays OPEN too: not every root subtree enters the clean region by depth 30 (1 of 16, 6 of 32 and 8 of 64 at root depths 4, 5, 6 do not), so a uniform entry depth is false as stated, and only a weighted version can hold.",
}
for k, v in VI.items():
    lines = [l for l in s.split('\n') if l.startswith(k)]
    assert len(lines) == 1, k
    s = sub(s, lines[0], v)
TABLE = {
    '| II.16 | Key 7.2, seam weld | C-A | 592, 593 |\n': '| II.17 | s0-stratified corner law | PROVED + C-A | 595 |\n| II.18 | Key 7.3, clean gate 416..599 | C-A | 600 |\n',
    '| III.16 | two-bit census, seven-term reach | C-A + PROVED | 583, 584 |\n': '| III.17 | off-ray ceiling D − 45 | C-A | 421, 549, 576, 596 |\n| III.18 | co-weight 12 closed, D − 13 | C-A | 453, 524, 575, 597 |\n',
    '| IV.12 | mirror tube, defect law | PROVED + C-A | 588 |\n': f'| IV.13 | weight-25 tree {pct} dug | C-A | 536, 587, 599 |\n',
    '| V.15 | cycles, swap gap, soft landing | C-A | 589 |\n': '| V.16 | no third dip at 74..76 | C-A | 586, 598 |\n| V.17 | eighth moment, (99 ± 9√65)/2 | PROVED | 590, 600 |\n',
}
for k, v in TABLE.items(): s = sub(s, k, k + v)
s = sub(s, 'python3 -I -B milestone594/scripts/make_atlas594.py      # rebuilds this file from milestone551/ATLAS_1_550.md',
        'python3 -I -B milestone600/scripts/make_atlas600.py      # rebuilds this file from milestone594/ATLAS_1_593.md')
s = sub(s, 'python3 -I -B milestone594/scripts/verify594.py          # checks the atlas, the lootbox and the clean-gate record; writes milestone594/raw/verify.txt',
        'python3 -I -B milestone600/scripts/verify600.py          # checks the atlas, the lootbox and the clean-gate record; writes milestone600/raw/verify.txt')
s = sub(s, 'The 594 verifier parses this file', 'The 600 verifier parses this file')
open(os.path.join(BASE, 'ATLAS_1_599.md'), 'w').write(s)
print(f'wrote ATLAS_1_599.md: {len(s.splitlines())} lines, {sum(len(v) for v in NEW.values())} new entries')
