"""Build 551: the text blocks that make_atlas551.py welds into ATLAS_1_550.md."""
HEAD = '# ATLAS 1–550: the theorem and no-go atlas, version 2.1'
INTRO = ("*Build 551. The fifty results of version 2, carried word for word, plus NNEW new ones from Builds 544–550, "
         "in five chapters; a freshness table that says which entries newer builds have overtaken; and a sixth chapter of the "
         "sentences that are still open. Each entry has four parts: the exact statement, its tag, the build that made it, and "
         "where to reproduce it. Every pinned number is cross-checked against the origin build's own archived report by "
         "`milestone551/scripts/atlas_verify551.py`, and the cheap ones are recomputed live.*")
NEW = {
 'II': [
"""**II.11 The zero-sum calendar holds for every j ≥ 2.** Move the cell and the phase together: Φ_β(u, h) = (u − c₀·2^β, h + 2^β) with c₀ = (3 − u) mod 4. Sibling 0's start doesn't move, and sibling 1's moves by 2^(β+2). With β = 3j − 1 the pair gives D^(2) + D^(2)∘Φ = 2D^(1); with β = 3j − 2 it gives D^(1) + D^(1)∘Φ = 0, pair by pair. Both shifts keep the phase at 1 mod 8 only when β ≥ 3, which is j ≥ 2, so the age-j calendar sums to zero over every full period for b = 1..5 on B₃,₂, B₅,₂ and B32P. j = 1 is the lone exception (±800): it has no legal partner phase. The same build carried the exact free-run ladder to K = 72 on a 256-bit join: m₇₁ = m₇₂ = 8,449,389,247,459,291,323,266,991,217,345,804,193,846,807, and m₇₃ > 2^148.
*Tag:* PROVED (bijection, both identities) + COMPUTER-ASSISTED (51,130,368 exhaustive pairs; the ladder). *Origin:* 544. *Reproduce:* `calendarzero544/scripts/verify544.py`.

"""],
 'III': [
"""**III.11 Seven-bit weight 3: the a = 0 branch is closed, and stage A is empty.** With a = 0, the equation 1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c has exactly the 18 census solutions across all of ℕ⁹. The largest is 531,523 = 1 + 3⁴ + 3¹². Every sieve state that got through the cheap locks was the shadow of an exact small identity, and all 640 of them died to the deep-2 primes while 8 planted identities lived. With a ≥ 1, prime 241 is welded into the sieve at no lift cost (2 and 3 have orders 24 and 120 mod 241, and both divide the state's clocks). It takes all 536,887,296 stage-A cells down to one state, and 7, another free tooth (orders 3 and 6), kills that one. So every solution with a ≥ 1 has f ≤ 17.
*Tag:* PROVED (pins, the free 241 tooth) + COMPUTER-ASSISTED (sieve, ghost killer, box). *Origin:* 550. *Reproduce:* `sevenbit_241_550/scripts/verify550.py`.

""",
"""**III.12 Three-bit weight 4, stage A, is dead at K = 16.** In the stage-A shape 2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d), with a, b odd, c, d even and exactly one odd bit, there is no solution with every trit exponent below 2¹⁶. The three-lens join (65537, 641, 6700417) over all 32,768 two-adic buckets leaves 1,944 survivors. Every one of them dies to the 480-wheel lenses 97·414721·23041, while all 30 genuine small identities pass those lenses.
*Tag:* COMPUTER-ASSISTED. *Origin:* 548. *Reproduce:* `threebitw4_close548/scripts/verify548.py`.

"""],
 'V': [
"""**V.11 Rung 3a at 0.8927645 for every primitive h.** Add s·3^r to a point of the window [−1, 0]: the first r steps of the ridge recursion only read positions mod 3, so the path weights are the window's own and the shift surfaces as a plain integer s at the bottom. That unrolling closes the last lattice sliver: F_(d+1)(θ; u) ≤ 0.909686·λ₊^(d+1) there for every d ≥ 10, so every depth group sits under 0.970415·λ₊^(d+1), and the chain gives M_s(h) ≤ 2.5705·(λ₊/4)^⌊s/2⌋. That is 0.8927645 per trit for 100% of primitive h, with no cutoff.
*Tag:* PROVED (unrolling, chain) + COMPUTER-ASSISTED (rigorous cells). *Origin:* 545. *Reproduce:* `rung3aclose545/scripts/verify545.py`.

""",
"""**V.12 The dip at n = 70.** Nine units 2^a·3^b can't sum to 2^69 − 1: the search walked or soundly cut every branch (45.2 billion nodes, 137 first terms). So w_min(2^69) = 11 exactly, and with the nine-unit witness at 70, w_min(2^70) = 10. The minimum goes down as n goes up. Eight units are refuted at n = 65, 66, 67, 68, 70, 72, so w_min = 10 exactly at all six.
*Tag:* COMPUTER-ASSISTED. *Origin:* 547. *Reproduce:* `dip70_72_547/scripts/verify547.py`.

"""],
}
FRESH = [
 '| III.11 (550) | III.9 (506) | the weight-3 ladder reaches seven bits: the a = 0 branch closes at 18 values and stage A of the a ≥ 1 branch is empty |',
 '| II.11 (544) | II.10 (513, 516, 521) | the calendar\'s period, a live check in Key 7.0, now has its zero sum PROVED for every j ≥ 2; the ladder runs to K = 72 |',
 '| V.11 (545) | V.1 (339, 369) | the global Rung 3a rate drops from 0.897791 to 0.8927645 per trit, for 100% of primitive h |',
 '| V.12 (547) | V.7 (461, 490) | w_min is exact at n = 65–70 and 72, with the certified dip 11 → 10 at 69 → 70 |',
]
VI_REPLACE = [
 ('**VI.7 Seven-bit weight 3.** The census has 57 solutions (528), and every pin and cheap sieve stage holds. The full stage A sieve, priced at about 2 h on this box, is OPEN.',
  '**VI.7 Seven-bit weight 3.** The census has 57 solutions (528). The a = 0 branch is closed at its 18, and stage A of the a ≥ 1 branch is empty (550), so any further solution has a ≥ 1 and f ≤ 17. Stages B onward of the a ≥ 1 branch are OPEN. Next move: the same 16-stripe sieve with five free bits.'),
]
VI_ADD = [
 '**VI.9 Co-weight 12\'s three hot leaves.** wt₃(2ⁿ) ≤ D − 13 for every n > 8 waits only on the leaves (3, [3]), (2, [2]) and (1, [1]). The root node of (3, [3]) did not return in about 1.6 hours of one shared core (546), so all three are OPEN. Next move: split the root by one more bit before searching it, so the checkpointed driver can bank partial work.\n\n',
 '**VI.10 Weight 54, and the lone 47.** wt₃(2ⁿ) ≥ 54 is certified on 2,550 of 30,465 parent cells, the weakest 665 included (522, 549); the other 27,915 are OPEN, at about 3 s per parent on a shared box. Off the shadow ray, the single cell (531440, 62157) still sits at joint bound 47 after lifts by L = 108, 60 and 90 (924 residues), and L = 120 or 144 costs over 10¹⁵ lifts per residue (549). Off-ray co-weight below D − 47 is OPEN.\n\n',
 '**VI.11 The third dip.** Is w_min(2^71) = 11? A ten-unit witness gives w_min(2^71) ≤ 11 (547). The nine-unit search ran 2,400 s and banked 56 first terms of a resumable ledger before its cap, so the third dip, 11 → 10 at 71 → 72, is OPEN.\n\n',
]
TABLE = [
 ('| III.10 | co-weight 12 closed | C-A | 524 |', ['| III.11 | seven-bit a = 0 branch, stage A | PROVED + C-A | 550 |', '| III.12 | three-bit weight 4, K = 16 | C-A | 548 |']),
 ('| II.10 | Key 6.1 / Key 7.0 | C-A + PROVED | 513, 516, 521 |', ['| II.11 | zero-sum calendar, every j ≥ 2 | PROVED + C-A | 544 |']),
 ('| V.10 | unique landing (306, 485) | PROVED + C-A | 533 |', ['| V.11 | Rung 3a 0.8927645 | PROVED + C-A | 545 |', '| V.12 | dip at n = 70 | C-A | 547 |']),
]
REPRO = """## Reproducing the atlas

```
python3 -I -B milestone551/scripts/make_atlas551.py      # rebuilds this file from atlasv2_540/ATLAS_1_540.md
python3 -I -B milestone551/scripts/atlas_verify551.py    # writes milestone551/raw/atlas_verify.txt
```

The checker parses this file for every entry, the freshness table and Chapter VI. It confirms each entry has a statement, a tag from the allowed list, an origin and a pointer, and that every pointer exists in the archive. It confirms each pinned constant appears both here and in the origin build's own report, and that all fifty version-2 entries are carried word for word. It replays the cheap ones live (the weight-3 identities in a box, the valuation law, the eigenvalue root, the paired calendar map on a small machine, the dip witnesses, the seven-bit a = 0 box). And it runs the name scan.
"""
NEWSRC = [
 ('III.11', 'sevenbit_241_550', 'build550.md', ['18 census solutions', '531,523 = 1 + 3⁴ + 3¹²', '536,887,296', 'f ≤ 17', 'free tooth']),
 ('III.12', 'threebitw4_close548', 'build548.md', ['1,944', '97·414721·23041', 'all 30 genuine small identities', '32,768']),
 ('VI.9', 'coweight12close_546', 'build546.md', ['1.6 hours']),
 ('VI.10', 'floors54_c_549', 'build549.md', ['2,550', '27,915', '924 residues']),
 ('VI.11', 'dip70_72_547', 'build547.md', ['56 first terms', '2,400 s']),
 ('II.11', 'calendarzero544', 'build544.md', ['Φ_β(u, h) = (u − c₀·2^β, h + 2^β)', '51,130,368', '±800', '8,449,389,247,459,291,323,266,991,217,345,804,193,846,807', 'm₇₃ > 2^148']),
 ('V.11', 'rung3aclose545', 'build545.md', ['0.909686', '0.970415', '2.5705', '0.8927645', '100% of primitive h']),
 ('V.12', 'dip70_72_547', 'build547.md', ['w_min(2^69) = 11', 'w_min(2^70) = 10', '65, 66, 67, 68, 70', '45.2 billion nodes', '137 first terms']),
]
VI_N = 11
