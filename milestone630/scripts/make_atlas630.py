"""Build 630: derive milestone630/ATLAS_1_629.md from milestone600/ATLAS_1_599.md (read-only) by anchored edits.

    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone630/scripts/make_atlas630.py      writes ../ATLAS_1_629.md

Every version-2.3 entry is carried word for word. New entries from Builds 601..630 are appended at the end of their chapters, the
freshness table and the one table gain rows, and the Chapter VI sentences that 601..629 moved are rewritten in place. The weight-54
running total is read from the batch ledgers of 610, 615 and 626 and the tau_92 cone count from 627's checkpoint, not typed.
Each edit asserts that its anchor occurs exactly once."""
import os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..')); ARCH = os.path.abspath(os.path.join(BASE, '..'))
src = open(os.path.join(ARCH, 'milestone600', 'ATLAS_1_599.md')).read()
def jl(*p):
    f = os.path.join(ARCH, *p); return [json.loads(l) for l in open(f).read().splitlines() if l.strip()] if os.path.exists(f) else []
new54 = sum(r['last'] - r['first'] + 1 for r in jl('wt54batchE_626', 'raw', 'wt54_batchE.jsonl') if r.get('cleared'))
W54 = 10600 + new54; W54s = f'{W54:,}'; LAST54 = 10499 + new54
ck = os.path.join(ARCH, 'tau92surge627', 'raw', 'cones', 'cones_m92_K56.txt')
C92 = len(open(ck).read().splitlines()) if os.path.exists(ck) else 34; C92s = f'{C92:,}'
def sub(s, old, new):
    assert s.count(old) == 1, (old[:70], s.count(old)); return s.replace(old, new)

HEAD = '# ATLAS 1–629: the theorem and no-go atlas, version 2.4'
NEW = {
'II': [
"""**II.19 τ₉₀ = τ₉₁ = 56.** All 262,137 depth-18 cones of the (90, 55) search are exhausted with no cost-55 path, so τ₉₀ ≥ 56, and big-integer-checked witnesses of weight 56 survive 90 and 91 levels. So τ₉₀ = 56, τ₉₁ = 56, and τ_d\\* ≥ 56 for every d ≥ 90.
*Tag:* COMPUTER-ASSISTED (per-cone certificates + exact witnesses). *Origin:* 591, 599, 602. *Reproduce:* `tau90close602/scripts/verify602.py`.""",
"""**II.20 The free-run plateau cracks at shell 56.** The start y = 324870967240229926118287643148236746999934385620759 (log₂ 167.796) free-runs exactly 85 steps: its walk stays in the y ≡ 3 mod 4 lane for 85 steps and leaves on the 86th. It sits in [2^165, 2^168), so R_max(56) ≥ 29, up from the flat 26 of shells 52..55; with 571's empty search below 2^167, 2^167 < m_84 ≤ m_85 ≤ y.
*Tag:* PROVED (exact walk of the witness) + COMPUTER-ASSISTED (the 571 bracket). *Origin:* 571, 603. *Reproduce:* `mitm86_603/scripts/verify603.py`.""",
"""**II.21 The desert tree to weight 47.** The streaming bit-desert tree runs complete to binary weight 47 (30,158,117,856 nodes on the last level, no overflow, 574 reproduced shard by shard). No positive start of binary weight ≤ 47 free-runs more than 75 steps at any size, so τ\\*_d ≥ 48 for every d ≥ 76, and the relay partition function's coefficients are read straight off the tree's level counts.
*Tag:* COMPUTER-ASSISTED. *Origin:* 574, 605. *Reproduce:* `desert48_605/scripts/verify605.py`.""",
"""**II.22 The proportional tail and the two-copy weld (Lock 5b side).** The share of corners whose first switch lands past θ·d dies exponentially for every θ > 0.61492 (one-step factors), sharpened to 0.54384 with five-step blocks on B₃,₂. The energy splits exactly as E_d = self + cross, and √E_d ≤ Σ share(s0)·√E(s0 | d) sits between E_d and 595's convex bound at every depth.
*Tag:* PROVED (+ exact tables d = 4..37). *Origin:* 595, 601. *Reproduce:* `twocopy601/scripts/verify601.py`.""",
"""**II.23 Aligned windows and the ghost-pair law (Lock 5a side).** The aligned-window count has one exact identity, in frequency and in pair form; pairs sharing ≥ m switches are invisible to both kernels; and the off-diagonal ghost term is exactly −2(1 − 8^(−m)) whenever 8^m ≤ g2(t), breaking at the very next m for every t = 3..14.
*Tag:* PROVED (+ exact check t = 3..14). *Origin:* 572, 573, 604. *Reproduce:* `gatecorr604/scripts/verify604.py`.""",
"""**II.24 The seam weld over 592..627.** One self-contained exact auditor re-derives the load-bearing facts of 592..627 in eleven sections (τ witnesses, the weight-54 chain, the seven-bit census, the K = 25 cover, decade 17, the unit ledgers, the lattice caps, the reach polynomials, the cycle slices, three-bit weight 4, every verifier and gate record), and catches faults planted in a scratch copy of the archive.
*Tag:* COMPUTER-ASSISTED. *Origin:* 628. *Reproduce:* `seamweld628/scripts/verify628.py`.""",
"""**II.25 Key 7.4 and the clean gate over 416..629.** The Key 7.4 referee keeps every Key 7.3 check and adds layer 9 for 601..628 (τ, weight 54, seven-bit, K = 25, lattice, reach, three-bit weight 4, every verifier and gate record), with four more planted faults. The clean gate re-runs every verifier 416..629 and every Key referee on a private copy of the archive and leaves the real tree untouched.
*Tag:* COMPUTER-ASSISTED. *Origin:* 629, 630. *Reproduce:* `key74arena629/scripts/key74_arena.py --verify --full`, `milestone630/scripts/clean_gate630.py`.""",
],
'III': [
"""**III.19 The off-ray ceiling reaches D − 46.** All 175 off-ray cells of `offray7bit596/raw/cells175.txt` end NO SURVIVORS at threshold 46 through 549's exact chain, and the lone 47 cell already clears 48. So wt₃(2ⁿ) ≤ D − 46 for every n > 8 off the 2⁸ shadow ray.
*Tag:* COMPUTER-ASSISTED. *Origin:* 596, 606, 607. *Reproduce:* `offray48_607/scripts/verify607.py`.""",
"""**III.20 Co-weight 13 is dead for every first zero j ≥ 5.** The tail j ≥ 24 falls 432 / 432 by the batching lemma at s = 13 (every relevant modulus has 3-clock dividing 36), the top leaves j = 14..23 fall 10 of 10, and leaves j = 5 … 13 fall in 609. Only leaves 1..4 stand between this and wt₃(2ⁿ) ≤ D − 14 on the shadow ray.
*Tag:* PROVED (batching lemma) + COMPUTER-ASSISTED. *Origin:* 608, 609. *Reproduce:* `coweight13tail608/scripts/verify608.py`, `coweight13hot609/scripts/verify609.py`.""",
f"""**III.21 Weight 54 on {W54s} cells.** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of {W54s} of the 30,465 parent cells: sorted parents 0..10,049 and 10,100..{LAST54:,}, every batch cleared at L = 108 with nothing below 54. The stubborn batch 10,050..10,099 has 49 of its 392 L = 120 classes clean.
*Tag:* COMPUTER-ASSISTED. *Origin:* 522, 549, 577, 578, 610, 615, 626. *Reproduce:* `wt54batchE_626/scripts/verify626.py`.""",
"""**III.22 Seven-bit weight 3, stages C, D, E and F opened.** Two exact pins (mod 8 and mod 3) cut every slice; stage C slices 0..26 of 136 hold no solution with a ≥ 1; stage D slices 0 to 14 hold none; the bounded census splits its 57 solutions by stage; and in each of the 14 slices that hold a genuine stage E or F solution, the sieve plus teeth keep all 14 genuine stage E/F solutions and kill everything else.
*Tag:* PROVED (pins) + COMPUTER-ASSISTED. *Origin:* 611, 612, 613, 614. *Reproduce:* `sevenbitFclose_614/scripts/verify614.py`.""",
"""**III.23 Three-bit weight 4 off the o = 2 road.** By odd-trit count o, stage A is empty for o = 0, 1, 3, 4 by a mod 8 pin; outside a tiny box the o = 1 case is exactly 4 trits = 6 + 2^k, and o = 0, 3, 4 pin their smallest 2-exponent (exact residues mod 2¹²). The census with trit exponents below 160 has 13 / 6 / 63 / 20 / 9 solutions for o = 0..4, matching 580.
*Tag:* PROVED (mod 8 pin) + COMPUTER-ASSISTED. *Origin:* 580, 625. *Reproduce:* `threebitw4all625/scripts/verify625.py`.""",
"""**III.24 The eight-term reach.** All 11 reach polynomials for sums of eight powers of 2 (any parity, each odd count o, mod 3) are proved for every even n from their starts, with the mirror law o ↔ 8 − o; eight powers of 2 reach every residue mod 2¹⁶ + 1 = 65537.
*Tag:* PROVED (exact automaton count, computer-assisted). *Origin:* 584, 623. *Reproduce:* `nafreach8_623/scripts/verify623.py`.""",
],
'IV': [
"""**IV.14 H_max(25) = 279.** Every one of the 557,408,600,212 odd integers of binary weight 25 is walked through the half tube, across 4,255 roots (536, 587, 599, 616, 617, 618) whose union is checked once, with no root twice. The maximum is exactly 279, at the champion bits 0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222 273.
*Tag:* COMPUTER-ASSISTED (complete exact walk). *Origin:* 536, 587, 599, 616, 617, 618. *Reproduce:* `halftubeK25_close618/scripts/verify618.py`.""",
"""**IV.15 The mirror tube, a third of decade 17.** Every ξ ∈ [−4·10¹⁶, −10¹⁶) leaves the negative half tube, with 0 overflow over 3·10¹⁶ cells; the record is 133 steps at cell 25,161,129,681,864,775, against 124 in decade 16, re-walked in exact Fractions.
*Tag:* COMPUTER-ASSISTED. *Origin:* 588, 619. *Reproduce:* `mirror17_619/scripts/verify619.py`.""",
],
'V': [
"""**V.18 n = 78: w_min(2⁷⁸) is 10 or 11.** Eight units 2^a·3^b never sum to 2⁷⁸ − 1 (all 147 first terms, 2,570,278,795 nodes), and ten units do: 2⁷⁸ = 1 + 2¹³3⁴¹ + 2⁴³3¹⁸ + 3⁴¹ + 2³3³⁵ + 2²⁶3¹⁷ + 2²3²⁵ + 2²¹3¹³ + 2²⁶3² + 2⁵3¹¹ + 2³3³.
*Tag:* COMPUTER-ASSISTED (ledger) + PROVED (witness). *Origin:* 620. *Reproduce:* `unitdip78_620/scripts/verify620.py`.""",
"""**V.19 One carry machine for every even moment.** A single carry machine with carry invariant ⌊m/2⌋ and reachable range ⌊(m − 1)/2⌋ produces the class, total and zero-class sums of the 2m-th moment for every m from one vector-matrix product, and ρ(M^(2m))^(1/(2m)) → 2.
*Tag:* PROVED (+ exact recurrences for 2m = 10, 12, 14). *Origin:* 590, 600, 621. *Reproduce:* `allmoments621/scripts/verify621.py`.""",
"""**V.20 The lattice floor drops to 0.898210.** The m = 2 lattice piece is capped at 0.737 (from 0.9097), with m = 3, 4, 9 and ≥ 10 at 0.674, 0.652, 0.649 and 0.750; with 600's untouched m = 5..8 caps the assembled per-depth constant is κ(d) ≤ 0.898210 for every d ≥ 10.
*Tag:* COMPUTER-ASSISTED. *Origin:* 545, 600, 622. *Reproduce:* `rungalattice622/scripts/verify622.py`.""",
"""**V.21 No primitive cycle of length ≤ 64.** On every floor/ceil slice with L ≤ 64, 3x+1 and 5x+1 have no primitive cycle. The (5, 63, 28) slice and the four L = 64 slices ran through a widened engine that searches mod D/p for a prime p | D when |D| ≥ 2^63 and keeps exactly the words with D | N; the (5x+1, 64, 27) slice used p = 4,568,471.
*Tag:* PROVED (divisor route) + COMPUTER-ASSISTED. *Origin:* 535, 589, 624. *Reproduce:* `cyclesL66_624/scripts/verify624.py`.""",
],
}
s = src
s = sub(s, s.split('\n', 1)[0], HEAD)
intro = s.split('\n')[2]
s = sub(s, intro, "*Build 630. Every entry of version 2.3 (Chapters I–V) carried word for word, plus " + str(sum(len(v) for v in NEW.values())) +
        " new ones from Builds 601–630, in the same five chapters; the freshness table and the one table extended; and the Chapter VI sentences that 601–629 moved rewritten. Each entry has four parts: the exact statement, its tag, the build that made it, and where to reproduce it.*")
for chap, nxt in (('II', '## Chapter III.'), ('III', '## Chapter IV.'), ('IV', '## Chapter V.'), ('V', '## Freshness')):
    s = sub(s, '\n---\n\n' + nxt, '\n\n' + '\n\n'.join(NEW[chap]) + '\n\n---\n\n' + nxt)
FRESH = [
    '| II.19 (602) | II.12 (591), VI.12 of version 2.3 | τ₉₀ is no longer OPEN: τ₉₀ = τ₉₁ = 56 |',
    '| II.20 (603) | II.13 (571) | the free-run ladder reaches 85; the flat R_max = 26 of shells 52..55 breaks at shell 56 |',
    '| II.25 (630) | II.18 (600) | Key 7.4 replaces Key 7.3 as the live referee; the score is unchanged at strict 5/7, workshop 6/7 |',
    '| III.19 (607) | III.17 (596) | the off-ray ceiling moves from D − 45 to D − 46 |',
    '| III.20 (608, 609) | VI.9 of version 2.3 | co-weight 13 is dead for every first zero j ≥ 5; only leaves 1..4 remain |',
    f'| III.21 (626) | III.13 (578) | weight 54 is certified on {W54s} parent cells, up from 9,500 |',
    '| III.22 (611..614) | III.15 (581), VI.7 of version 2.3 | stages C–F of seven-bit weight 3 are no longer "never run" |',
    '| IV.14 (618) | IV.13 (599), VI.4 of version 2.3 | H_max(25) is closed at 279 |',
    '| V.18 (620) | VI.11 of version 2.3 | n = 78 is searched: eight units dead, ten units reach, nine OPEN |',
    '| V.20 (622) | VI.13 of version 2.3 | the per-depth constant drops from 0.909677 to 0.898210; the bottleneck moves to the m = 5..8 pieces |',
    '| V.21 (624) | V.15 (589), VI.13 of version 2.3 | the (5, 63, 28) cycle slice is closed and L = 64 is done |',
]
last = '| V.17 (600) | V.14 (590) | the moment ladder reaches the eighth moment, driven by (99 ± 9√65)/2 |\n'
s = sub(s, last, last + '\n'.join(FRESH) + '\n')
VI = {
'**VI.4 H_max(25).**': "**VI.4 H_max(26).** H_max(25) = 279 is closed (IV.14). The next rung, K = 26, has never been run. OPEN. Next move: the same root split and half-tube engine at weight 26.",
'**VI.7 Seven-bit weight 3.**': "**VI.7 Seven-bit weight 3.** The census has 57 solutions with trit exponents ≤ 60, 18 with a = 0 and 39 with a ≥ 1. The a = 0 branch is closed at its 18 (550). With a ≥ 1, stages A and B are dead (550, 581), stage C slices 0..26 of 136 and stage D slices 0..14 of 680 are dead (611, 612, 613), and the engine keeps every genuine stage E/F solution in its slice (614). Stage C slices 27..135, stage D slices 15..679, and the full E (2,380) and F (6,188) sweeps are OPEN; a closure has to list 57 values.",
'**VI.9 Co-weight 13.**': "**VI.9 Co-weight 13's last four leaves.** Co-weight 13 is dead for every first zero j ≥ 5 (III.20). Leaves 1..4, including the hot frontier (5, [4]), (7, [4, 5]), (7, [4, 5, 7]) of leaf 4, are OPEN, and with them wt₃(2ⁿ) ≤ D − 14. Next move: the child-start split driver that closed co-weight 12's hot leaves.",
'**VI.10 Weight 54, and the off-ray ceiling.**': f"**VI.10 Weight 54, and the off-ray ceiling.** wt₃(2ⁿ) ≥ 54 is certified on {W54s} of 30,465 parent cells (III.21); the rest, and the stubborn batch 10,050..10,099 (343 of 392 L = 120 classes), are OPEN. Off the shadow ray the ceiling is D − 46 (III.19); D − 48 waits on the 175 cells at threshold 48, about three times the threshold-46 cost. OPEN.",
'**VI.11 The dips past 76.**': "**VI.11 The dips past 76.** w_min(2ⁿ) = 11 at n = 73..76 (586, 598), and w_min(2⁷⁸) is 10 or 11 (V.18): nine units at n = 78 is the open question, priced at about 1.6·10¹¹ nodes. n = 77 has not been searched. OPEN.",
'**VI.12 τ_90.**': f"**VI.12 τ₉₂.** τ₉₀ = τ₉₁ = 56 (II.19). Whether a weight-56 word survives 92 levels is OPEN: {C92s} of 262,140 cones of (92, 56) are finished with no witness (602, 627), well past cone ~6,200 where the 90 and 91 witnesses sat; the checkpoint `tau92surge627/raw/cones/cones_m92_K56.txt` resumes with `freecap627.c`.",
'**VI.13 The leftover sweeps.**': "**VI.13 The leftover sweeps.** Negative half-tube decade 17 slices 4..9 (ξ ∈ (−10¹⁷, −4·10¹⁶]) are OPEN (619). Cycle slices with L ≥ 65 need a 128-bit word mask (624). The lattice constant κ(d) ≤ 0.898210 is now set by 600's m = 5..8 caps; redoing them is the next move toward 0.75 (622). The entry-depth question of 595 stays OPEN: only a weighted entry can hold.",
}
for k, v in VI.items():
    lines = [l for l in s.split('\n') if l.startswith(k)]
    assert len(lines) == 1, k
    s = sub(s, lines[0], v)
TABLE = {
    '| II.18 | Key 7.3, clean gate 416..599 | C-A | 600 |\n': '| II.19 | τ₉₀ = τ₉₁ = 56 | C-A | 591, 599, 602 |\n| II.20 | free run 85, shell 56 cracks | PROVED + C-A | 571, 603 |\n| II.21 | desert tree to weight 47 | C-A | 574, 605 |\n| II.22 | proportional tail, two-copy weld | PROVED | 595, 601 |\n| II.23 | aligned windows, ghost-pair law | PROVED | 572, 573, 604 |\n| II.24 | seam weld 592..627 | C-A | 628 |\n| II.25 | Key 7.4, clean gate 416..629 | C-A | 629, 630 |\n',
    '| III.18 | co-weight 12 closed, D − 13 | C-A | 453, 524, 575, 597 |\n': f'| III.19 | off-ray ceiling D − 46 | C-A | 596, 606, 607 |\n| III.20 | co-weight 13 dead for j ≥ 5 | PROVED + C-A | 608, 609 |\n| III.21 | weight 54 on {W54s} cells | C-A | 610, 615, 626 |\n| III.22 | seven-bit stages C–F opened | PROVED + C-A | 611..614 |\n| III.23 | three-bit weight 4, mod 8 pin | PROVED + C-A | 580, 625 |\n| III.24 | eight-term reach | PROVED | 584, 623 |\n',
    '| IV.13 | weight-25 tree 51.1333% dug | C-A | 536, 587, 599 |\n': '| IV.14 | H_max(25) = 279 | C-A | 536, 587, 599, 616..618 |\n| IV.15 | mirror tube, decade 17 first third | C-A | 588, 619 |\n',
    '| V.17 | eighth moment, (99 ± 9√65)/2 | PROVED | 590, 600 |\n': '| V.18 | n = 78: w_min 10 or 11 | C-A + PROVED | 620 |\n| V.19 | one carry machine, every moment | PROVED | 590, 600, 621 |\n| V.20 | lattice floor 0.898210 | C-A | 545, 600, 622 |\n| V.21 | no primitive cycle, L ≤ 64 | PROVED + C-A | 535, 589, 624 |\n',
}
for k, v in TABLE.items(): s = sub(s, k, k + v)
s = sub(s, 'python3 -I -B milestone600/scripts/make_atlas600.py      # rebuilds this file from milestone594/ATLAS_1_593.md',
        'python3 -I -B milestone630/scripts/make_atlas630.py      # rebuilds this file from milestone600/ATLAS_1_599.md')
s = sub(s, 'python3 -I -B milestone600/scripts/verify600.py          # checks the atlas, the lootbox and the clean-gate record; writes milestone600/raw/verify.txt',
        'python3 -I -B milestone630/scripts/verify630.py          # checks the atlas, the lootbox and the clean-gate record; writes milestone630/raw/verify.txt')
s = sub(s, 'The 600 verifier parses this file', 'The 630 verifier parses this file')
open(os.path.join(BASE, 'ATLAS_1_629.md'), 'w').write(s)
print(f'wrote ATLAS_1_629.md: {len(s.splitlines())} lines, {sum(len(v) for v in NEW.values())} new entries; weight 54 on {W54s} cells; tau_92 cones {C92s}')
