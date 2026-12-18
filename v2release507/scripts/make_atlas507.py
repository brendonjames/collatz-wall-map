"""Build 507: make ATLAS_1_506.md from hundreds501/ATLAS_1_500.md (read-only) by anchored edits.

The atlas keeps its shape: forty entries, eight per chapter, PROVED and COMPUTER-ASSISTED only. Builds 505 and 506 were
never in the 1-500 atlas (it admits only closed results, and both were partial at 500), so they come in as upgrades of
the two entries they extend:
  III.7  five-bit weight 3            ->  five- and six-bit weight 3 (506)
  IV.3   the full K = 23 certificate   ->  the full K = 23 and K = 24 certificates (505)
Usage: python3 -I -B v2release507/scripts/make_atlas507.py [ATLAS_1_500] [OUT]"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(BASE, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
SRC = sys.argv[1] if len(sys.argv) > 1 else A('hundreds501', 'ATLAS_1_500.md')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, 'ATLAS_1_506.md')
md = open(SRC).read(); EDITS = []
def edit(old, new, label):
    global md
    if md.count(old) != 1: raise SystemExit(f'anchor {label!r} found {md.count(old)} times')
    md = md.replace(old, new); EDITS.append(label)

edit('# ATLAS 1–500: the theorem and no-go atlas\n', '# ATLAS 1–506: the theorem and no-go atlas\n', 'title')
edit('*Build 501. Forty results, five chapters.',
     '*Build 501, brought to 506 by Build 507: entries III.7 and IV.3 now carry the six-bit closure (506) and the weight-24 half-tube closure (505). Forty results, five chapters.', 'header')
edit('by `hundreds501/scripts/atlas_verify501.py`.', 'by `v2release507/scripts/atlas_verify507.py`.', 'checker name')
edit('''**III.7 Five-bit weight 3.** It's closed in all of ℕ⁸: there are exactly 20 values, and the largest is 65637 = 3¹⁰ + 3⁸ + 3³.
*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 425. *Reproduce:* `multibit425/scripts/verify425.py`.''',
'''**III.7 Five-bit and six-bit weight 3.**

- Five bits: closed in all of ℕ⁸, with exactly 20 values. The largest is 65637 = 3¹⁰ + 3⁸ + 3³.
- Six bits: 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c is closed in all of ℕ⁹, with exactly the 22 census values. The largest is 4,785,157 = 2⁰ + 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁰ + 3⁷ + 3¹⁴. The bottom bit is forced to 2⁰, the a = 0 branch is closed, and a ≥ 1 forces g, h ≤ 17. Then three stages: stage C (136 slices, 73.0 billion sieve cells) gives i ≤ 17, stage D (680 slices, 365.1 billion cells) gives j ≤ 17, and stage E (2,380 slices) is certified slice by slice with 0 open leaves. The only value with k ≥ 18 is 533,637. Every one of the 38/38 stragglers past the first modulus is the shadow of an exact small identity, such as 177,153 = 3 + 3 + 3¹¹.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 425; 457 → 486 → 506. *Reproduce:* `multibit425/scripts/verify425.py`, `sixbitclose_506/scripts/verify506.py`.''', 'III.7')
edit('''**IV.3 The full K = 23 half-tube certificate.** H_max(23) = 258 for 100% of N: 4255 root tasks, with every newborn cell state on one chain (573,484,043 births at weight 19). Also, C(½) = 3/M in closed form.
*Tag:* COMPUTER-ASSISTED + PROVED (closed form). *Origin:* 464. *Reproduce:* `halfk23full_464/scripts/verify464.py`.''',
'''**IV.3 The full K = 23 and K = 24 half-tube certificates.**

- K = 23: H_max(23) = 258 for 100% of N, over 4255 root tasks, with every newborn cell state on one chain (573,484,043 births at weight 19). Also, C(½) = 3/M in closed form.
- K = 24: H_max(24) = 275 for 100% of N. The 4,255 weight-8 roots split exactly into 493's 1,818 and 505's 2,437, and the glued tree holds 185,802,869,624 weight-24 integers, exactly the weight-24 children 464's tree predicts. One integer reaches 275 (`0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222`), and the runner-up is 267. R(24) ≈ 1.4802150489.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 464; 493 → 505. *Reproduce:* `halfk23full_464/scripts/verify464.py`, `halfk24close_505/scripts/verify505.py`.''', 'IV.3')
edit('| III.7 | five-bit weight 3 | PROVED + C-A | 425 |', '| III.7 | five- and six-bit weight 3 | PROVED + C-A | 425, 506 |', 'table III.7')
edit('| IV.3 | H_max(23) = 258 | C-A + PROVED | 464 |', '| IV.3 | H_max(23) = 258, H_max(24) = 275 | PROVED + C-A | 464, 505 |', 'table IV.3')
edit('python3 -I -B hundreds501/scripts/atlas_verify501.py      # writes hundreds501/raw/verify.txt',
     'python3 -I -B v2release507/scripts/atlas_verify507.py      # writes v2release507/raw/atlas_verify.txt', 'reproduce line')
edit('(the weight-3 identities in a box, the valuation law,', '(the weight-3 identities in a box, the six-bit census, the weight-24 champion\'s walk, the valuation law,', 'live list')
open(OUT, 'w').write(md)
print(f'wrote {OUT}: {len(EDITS)} anchored edits')
