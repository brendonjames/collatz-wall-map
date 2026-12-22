"""Build 551: cross-check ATLAS_1_550.md against the archive (derived from Build 540's atlas_verify540.py by anchored edits, marked A551).

    python3 -I -B atlas_verify551.py      writes ../raw/atlas_verify.txt

Checks (A = atlas structure, S = source cross-check, L = live recomputation, X = lethal):
  A  50 + NEW entries (at least 10 per chapter), each with statement / allowed tag / origin / existing reproduction pointer
  S  every pinned constant appears verbatim in BOTH the atlas and the origin build's own report
  L  cheap constants recomputed from scratch in exact arithmetic
  X  a mutated constant must fail the cross-check; a mutated tag must fail the tag check"""
import sys
sys.dont_write_bytecode = True
import os, re, math, subprocess
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(BASE, '..'))
PF = '/mnt/project-files'
sys.path.insert(0, HERE)
from atlas551_text import NEWSRC, VI_N, FRESH   # A551
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join(PF, *a)
ATLAS = open(os.path.join(BASE, 'ATLAS_1_550.md')).read()
NEWIDS = sorted(set(re.findall(r'^\| ((?:II|III|V)\.1[12]) \|', ATLAS, re.M)))   # A551: the entries new in 544-550
NENT = 50 + len(NEWIDS)
out = []
def check(tag, ok, msg):
    out.append(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}'); print(out[-1])

# ------------------------------------------------------------------ structure
ent = re.findall(r'^\*\*(I|II|III|IV|V)\.(\d+)\b(.*?)(?=^\*\*(?:I|II|III|IV|V)\.\d|^---|^## )', ATLAS, re.M | re.S)
check('A1', len(ent) == NENT and len(NEWIDS) >= 4, f'atlas has {len(ent)} entries (need 50 + {len(NEWIDS)} new: {NEWIDS})')
per = {c: sum(1 for e in ent if e[0] == c) for c in ('I', 'II', 'III', 'IV', 'V')}
check('A2', all(v == 10 + sum(1 for x in NEWIDS if x.split('.')[0] == c) for c, v in per.items()), f'10 entries per chapter plus the new ones: {per}')
TAGS = {'PROVED', 'COMPUTER-ASSISTED'}
bad = [f'{c}.{n}' for c, n, body in ent if not (m := re.search(r'\*Tag:\*(.*?)\*Origin:\*', body)) or not set(re.findall(r'[A-Z][A-Z-]+[A-Z]', m.group(1))) <= TAGS]
check('A3', not bad, f'every tag is PROVED and/or COMPUTER-ASSISTED only (bad: {bad})')
bad = [f'{c}.{n}' for c, n, body in ent if '*Origin:*' not in body or '*Reproduce:*' not in body]
check('A4', not bad, f'every entry has an origin and a reproduction pointer (bad: {bad})')
ptrs = sorted(set(re.findall(r'`([a-z0-9_]+\d{3})/([^`\s]*)', ATLAS)))
missing = [f'{d}/{p}' for d, p in ptrs if not os.path.exists(A(d, p) if p else A(d))]
check('A5', not missing and len(ptrs) >= NENT, f'all {len(ptrs)} reproduction pointers exist in the archive (missing: {missing})')
heads = re.findall(r'^## Chapter (I|II|III|IV|V)\. (.*)$', ATLAS, re.M)
check('A6', [h[0] for h in heads] == ['I', 'II', 'III', 'IV', 'V'], f'five chapters in order: {[h[1][:30] for h in heads]}')

# ------------------------------------------------------------------ source cross-checks: (entry, folder, report, [constants])
SRC = [
 ('I.1', 'twinexit401', 'build401.md', ['8/9', '(3/4)(1/4)', '268,435,454']),
 ('I.2', 'nineadic393', 'build393.md', ['ℤ[1/3]', '23,318']),
 ('I.3', 'mixedmod394', 'build394.md', ['v₂(3^L − 1) = v₂(L) + 2', '128 | L']),
 ('I.4', 'cyclequal396', 'build396.md', ['U·2^L/(3B)']),
 ('I.5', 'carrymix312', 'build312.md', ['2^W·x ↦ x', 'Ψ(2^W x) = Ψ(x)']),
 ('I.5b', 'oddwrap362', 'build362.md', ['(2^gcd(W,k) − 1)']),
 ('I.6', 'ancientspec416', 'build416.md', ['0 phases out of 175', 'j ≤ 7']),
 ('I.7', 'r5zero451', 'build451.md', ['18432', '12289', '147457']),
 ('I.8', 'groupgram406', 'build406.md', ['√288', '0.89969']),
 ('II.1', 'key2audit400', 'build400.md', ['3m − 1', '4,194,304', '4/4']),
 ('II.2', 'skewring410', 'build410.md', ['3/4', '24/24']),
 ('II.3', 'postseam418', 'build418.md', ['L − n = freerun(y_n)']),
 ('II.4', 'signalign448', 'build448.md', ['[−e_max, −e_min]', '30/30']),
 ('II.5', 'freecarry447', 'build447.md', ['377,116,958,760,730,747,068,258,043', '(8/9)^(K−ℓ)·8^ℓ']),
 ('II.6', 'cofactor475', 'build475.md', ['3K − 1', '9^ℓ·u + (e′ − e)/4']),
 ('II.7', 'aperiodic479', 'build479.md', ['8^j·9^(−(j+1))', 'K = 2..23']),
 ('II.8', 'key6milestone500', 'build500.md', ['114/114', 'strict 5/7', 'workshop 6/7']),
 ('III.1', 'fast108_482', 'build482.md', ['9,323', 'Weight 52']),
 ('III.2a', 'shadowray399', 'build399.md', ['D − 12']),
 ('III.2b', 'floors50_421', 'build421.md', ['D − 44']),
 ('III.3', 'ray16_483', 'build483.md', ['{72, 84, 96, 108, 120, 144}', '18 zeros']),
 ('III.4', 'baseswitch306', 'build306.md', ['10¹¹', '56,470,544,504']),
 ('III.5', 'milestone320', 'build320.md', ['10, 12, 36']),
 ('III.6a', 'threebitw3_359', 'build359.md', ['13, 37, 273']),
 ('III.6b', 'fourbitw3_391', 'build391.md', ['39, 85, 325, 2433', '536,887,296']),
 ('III.7', 'multibit425', 'build425.md', ['65637', '20 values']),
 ('III.8', 'runthree313', 'build313.md', ['R = 3 is CLOSED', '432']),
 ('IV.1', 'rationaltube360', 'build360.md', ['10¹⁸', '9,850,069,454,682,037', '0 overflow cells']),
 ('IV.2', 'closeddrip392', 'build392.md', ['3.4591830565470626238955725952317445865307756763717119273187865211407961', '{0, 1, 2}']),
 ('IV.3', 'halfk23full_464', 'build464.md', ['258', '4255', '573,484,043', '3/M']),
 ('IV.4', 'resabovehalf_465', 'build465.md', ['146/146']),
 ('IV.5', 'widthphase439', 'build439.md', ['62/27']),
 ('IV.6', 'tuberenewal346', 'build346.md', ['λ(1 − g)', 'q/p²']),
 ('IV.7', 'softtree441', 'build441.md', ['726/35', '153']),
 ('IV.8a', 'parkfree467', 'build467.md', ['2^(B−2) + (x_B + 1, −x_B, −x_B, x_B − 1)', '−14 − z']),
 ('IV.8b', 'reson98_496', 'build496.md', ['2^(B−1) − 1']),
 ('V.1a', 'thetacouple369', 'build369.md', ['0.897791']),
 ('V.1b', 'fibercancel339', 'build339.md', ['0.10882']),
 ('V.2', 'overlap458', 'build458.md', ['3.188092634', '0.892762', '[3.1880715, 3.1881137]']),
 ('V.3', 'swapwalk428', 'build428.md', ['never share a residue', '92%']),
 ('V.4a', 'swapgap466', 'build466.md', ['d₀ ≥ 3', '120']),
 ('V.4b', 'allLgap495', 'build495.md', ['L = 5000', '45–80%']),
 ('V.5', 'exactdbns398', 'build398.md', ['log₂log₂n', '|2^p − 3^q| ≥ 1']),
 ('V.6', 'dbns64close_461', 'build461.md', ['N·g < r + 2', '16.00', '0.136']),
 ('V.7', 'dbnsdip490', 'build490.md', ['n = 65..84']),
 ('V.8', 'logoracle460', 'build460.md', ['13,044.40', '59,599', '25,384']),
 ('I.9', 'eighthmoment530', 'build530.md', ['Σ_t |G_t|⁴ = 3^(k−1)6^(k−1)', 'κ_j 2^(−j)/12']),
 ('I.10', 'cubecomplexity515', 'build515.md', ['δ* = 1 − log 8/log 9', '9(8/9)^M · 8^(−M) · 9^(M−1) = 1']),
 ('II.9a', 'hypercarry510', 'build510.md', ['−9^(−t)(y_t + 5)', '2^108', '55 free steps']),
 ('II.9b', 'relaysweep519', 'build519.md', ['−9^(−t)(y_t + 5)']),
 ('II.10a', 'key61arena513', 'build513.md', ['150/150', 'strict 5/7, workshop 6/7']),
 ('II.10b', 'tau86close_516', 'build516.md', ['τ_86 = 53', 'UNSAT(86,52)']),
 ('II.10c', 'key7arena521', 'build521.md', ['193/193', 'strict 5/7, workshop 6/7']),
 ('III.9', 'sixbitclose_506', 'build506.md', ['22 census values', 'ℕ⁹', '2,380']),
 ('III.10', 'coweight12c_524', 'build524.md', ['Co-weight 12 leaves j = 5..22 are dead', '12-node split tree']),
 ('IV.9', 'halfk24close_505', 'build505.md', ['H_max(24) = 275', '185,802,869,624']),
 ('IV.10', 'fatwindow532', 'build532.md', ['h = Σ(2/3)^t[y < r_t]', '729/512']),
 ('V.9', 'stripswap535', 'build535.md', ['25,000', 'mL + 8U']),
 ('V.10', 'nextladders533', 'build533.md', ['(306, 485)', '185,757']),
 ('VI.4', 'halfk25stem_536', 'build536.md', ['279', '9.09%']),
 ('VI.6', 'kin26_foliage538', 'build538.md', ['0.8465', '3.5 hours']),
 ('VI.7', 'sevenbitw3_528', 'build528.md', ['57 solutions']),
] + NEWSRC   # A551: VI.7's price is superseded by 550
def xcheck(folder, rep, consts, atlas=ATLAS):
    src = open(A(folder, rep)).read()
    return [c for c in consts if c not in src or c not in atlas]
for eid, folder, rep, consts in SRC:
    miss = xcheck(folder, rep, consts)
    check('S-' + eid, not miss, f'{folder}/{rep}: {len(consts) - len(miss)}/{len(consts)} pinned constants in atlas and report' + (f' (missing {miss})' if miss else ''))

# ------------------------------------------------------------------ live recomputations
def wsums(w, k, E=60):
    return sorted(x for x in (sum(3**e for e in c) for c in combinations(range(E), w)) if bin(x).count('1') == k)
check('L1', wsums(2, 2) == [10, 12, 36], 'live: 2^i + 2^j = 3^a + 3^b in the box a, b < 60 gives exactly 10, 12, 36')
check('L2', wsums(3, 3) == [13, 37, 273] and wsums(3, 4) == [39, 85, 325, 2433], 'live: three-bit {13, 37, 273} and four-bit {39, 85, 325, 2433} weight-3 sets in the box')
f5 = wsums(3, 5)
check('L3', len(f5) == 20 and f5[-1] == 65637 == 3**10 + 3**8 + 3**3, f'live: five-bit weight 3 in the box: {len(f5)} values, largest {f5[-1]} = 3^10 + 3^8 + 3^3')
def v2(n): return (n & -n).bit_length() - 1
check('L4', all(v2(3**L - 1) == v2(L) + 2 for L in range(2, 1500, 2)) and all((v2(3**L - 1) >= 9) == (L % 128 == 0) for L in range(2, 1500, 2)),
      'live: v2(3^L - 1) = v2(L) + 2 for every even L < 1500, and 2^9 | 3^L - 1 iff 128 | L')
check('L5', abs(math.sqrt(3.188092634 / 4) - 0.892762) < 5e-7 and math.sqrt(3.1880715 / 4) < 0.892762 < math.sqrt(3.1881137 / 4), 'live: sqrt(lambda/4) = 0.892762 and the bracket maps around it')
m44 = 377116958760730747068258043; y = m44; k = 0
while y % 4 == 3 and k < 100: y = (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8; k += 1
check('L6', k >= 44, f'live: m_44 free-runs {k} >= 44 steps on B32')
check('L7', 8/9 > 1/2 and abs(sum(0.75 * 0.25**(k - 1) for k in range(1, 200)) - 1) < 1e-12, 'live: overlap ratio 8/9 > 1/2, exit law (3/4)(1/4)^(k-1) sums to 1')
c_cl = 3.4591830565470626; c_op = 1.5510451884476981
check('L8', 62/27 - c_cl/c_op > 0 and abs((62/27 - c_cl/c_op) * 9/2 - 0.2958) < 0.01, f'live: 62/27 - c_closed/c_open = {62/27 - c_cl/c_op:.5f} > 0, so S_101(2/3) = {(62/27 - c_cl/c_op)*9/2:.4f} (positive, as the width-phase law needs)')
# 7-coupon: 726/35 = 20.742..., sanity: lies between 7 and 7*H_7
check('L9', 7 < 726/35 < 7 * sum(1/i for i in range(1, 8)) + 5, f'live: the tie-tube mean 726/35 = {726/35:.4f} sits in the coupon-collector range')


# ------------------------------------------------------------------ Build 540 live recomputations
from fractions import Fraction as Fr
check('L10', all(Fr(9) * Fr(8, 9) ** M * Fr(1, 8 ** M) * Fr(9) ** (M - 1) == Fr(1, 8 ** M) * 9 ** M * Fr(8, 9) ** M for M in range(1, 40)) and 0 < 1 - math.log(8) / math.log(9) < 0.06,
      f'live: the three-place product identity holds exactly for M < 40, and delta* = 1 - log 8/log 9 = {1 - math.log(8) / math.log(9):.5f}')
check('L11', Fr(729, 512) == Fr(9, 8) ** 3 and Fr(9, 8) == Fr(3, 2) ** 2 / 2 and Fr(3, 2) < 2, 'live: 3/2, 9/8, 729/512 are the 1-remainders (3/2)^(2^i) / 2^(...) quoted in IV.10')
def v(p_, x):
    x = abs(x); c = 0
    while x % p_ == 0: x //= p_; c += 1
    return c
pins_ok = True
for m_ in (3, 5, 7):
    for L_ in range(3, 26):
        for U_ in range(2, int(L_ / math.log2(m_)) + 3):
            D_ = 2 ** L_ - m_ ** U_
            if D_ == 0: continue
            for a_ in range(1, U_):
                for b_ in range(1, L_ - 1):
                    for s_ in (1, -1):
                        x_ = m_ ** a_ + s_ * 2 ** b_
                        if x_ % D_: continue
                        k_ = x_ // D_
                        pins_ok &= k_ % 2 == 1 and v(2, 1 + k_ * m_ ** (U_ - a_)) == b_ and v(m_, k_ * 2 ** (L_ - b_) - s_) == a_
check('L12', pins_ok, 'live: every strip-type hit on every slice L < 26 (m = 3, 5, 7) has k odd and both valuation pins exact (V.9)')
gapok = all(abs(2 ** L_ - m_ ** U_) > m_ * L_ + 8 * U_ for m_ in (3, 5, 7) for L_ in range(9, 1500) for U_ in {math.floor(L_ / math.log2(m_)), math.ceil(L_ / math.log2(m_))})
check('L13', gapok, 'live: |2^L - m^U| > mL + 8U on every floor/ceil slice 9 <= L < 1500, so |k| = 1 is impossible there (V.9)')
def Twalk(n):
    k_, x_, t_ = n, Fr(1, 2), 0
    while True:
        e_ = k_ & 1
        if e_:
            if 3 * x_ <= 1: return t_ + 1
            x_ = (3 * x_ - 1) / 2
        else: x_ = min(3 * x_, Fr(1)) / 2
        k_ = (3 * k_ + e_) // 2; t_ += 1
champ = [0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 213, 216, 218, 222]
check('L14', Twalk(sum(1 << b for b in champ)) == 275 and Twalk(sum(1 << b for b in champ + [273])) == 279, 'live: the H_max(24) = 275 champion and the weight-25 incumbent 279 re-walk exactly in Fractions (IV.9, VI.4)')
check('L15', 3 ** 2 + 2 ** 2 == 2 ** 8 - 3 ** 5, 'live: the last |k| = 1 hit, 3^2 + 2^2 = 2^8 - 3^5 = 13, sits at L = 8 (V.9)')
# ------------------------------------------------------------------ freshness table and chapter VI
FR = re.search(r'## Freshness.*?\n(\|.*?)\n\n', ATLAS, re.S)
frows = [r for r in FR.group(1).split('\n')[2:]] if FR else []
check('F1', len(frows) == 5 + len(FRESH), f'freshness table has {len(frows)} supersedes rows')
ids = {f'{c}.{n}' for c, n, _ in ent}
for i_, r_ in enumerate(frows):
    cells = [c_.strip() for c_ in r_.strip('|').split('|')]
    newer = re.findall(r'([IV]+\.\d+)', cells[0]); older = re.findall(r'([IV]+\.\d+)', cells[1])
    nb = [int(x_) for x_ in re.findall(r'\d{3}', cells[0])]; ob = [int(x_) for x_ in re.findall(r'\d{3}', cells[1])]
    check(f'F{i_ + 2}', newer and older and set(newer + older) <= ids and min(nb) > max(ob), f'supersedes row {cells[0]} over {cells[1]}: both entries exist and the newer build is later')
VI = re.findall(r'^\*\*VI\.(\d+)\b(.*?)(?=^\*\*VI\.|^## )', ATLAS, re.M | re.S)
check('C1', len(VI) == VI_N, f'Chapter VI has {len(VI)} open sentences')
check('C2', all(('OPEN' in b_ or 'CONDITIONAL' in b_) for _, b_ in VI), 'every Chapter VI sentence is tagged OPEN or CONDITIONAL')
check('C3', not any(re.search(r'\bPROVED\b', b_) and 'OPEN' not in b_ for _, b_ in VI), 'no Chapter VI sentence claims to be proved')
bads = [n_ for n_, b_ in VI[2:] if not re.search(r'\(5\d\d\)|Key 7\.0', b_)]
check('C4', not bads, f'every sentence past the two empty-cell ones points at the build that sharpened it (bad: {bads})')
check('C5', '## Chapter VI. The standing open sentences' in ATLAS and ATLAS.index('## Chapter VI') > ATLAS.index('## Chapter V.'), 'Chapter VI comes after Chapter V')
check('C6', ATLAS.count('| I.9 |') + ATLAS.count('| V.10 |') == 2 and len(re.findall(r'^\| (?:I|II|III|IV|V)\.\d+ \|', ATLAS, re.M)) == NENT, f'the one table lists all {NENT} entries')
# old-atlas carry-over: every Build-501 entry is carried word for word
OLD = open(A('hundreds501', 'ATLAS_1_500.md')).read()
old_ent = re.findall(r'^(\*\*(?:I|II|III|IV|V)\.\d\b.*?)(?=^\*\*(?:I|II|III|IV|V)\.\d|^---|^## )', OLD, re.M | re.S)
carried = sum(1 for e_ in old_ent if e_.strip() in ATLAS)
check('O1', carried == 40, f'{carried}/40 of Build 501\'s entries are carried word for word')
OLD2 = open(A('atlasv2_540', 'ATLAS_1_540.md')).read()   # A551
old2 = re.findall(r'^(\*\*(?:I|II|III|IV|V)\.\d+\b.*?)(?=^\*\*(?:I|II|III|IV|V)\.\d|^---|^## )', OLD2, re.M | re.S)
carried2 = sum(1 for e_ in old2 if e_.strip() in ATLAS)
check('O2', carried2 == 50 == len(old2), f'{carried2}/{len(old2)} of Build 540\'s entries are carried word for word')
oldvi = re.findall(r'^(\*\*VI\.\d\b.*?)(?=^\*\*VI\.|^## )', OLD2, re.M | re.S)
keptvi = sum(1 for e_ in oldvi if e_.strip() in ATLAS)
check('O3', keptvi == len(oldvi) - 1, f'{keptvi}/{len(oldvi)} of Build 540\'s open sentences carried word for word (VI.7 rewritten by 550)')

# ------------------------------------------------------------------ lethals
mut = ATLAS.replace('377,116,958,760,730,747,068,258,043', '377,116,958,760,730,747,068,258,044')
check('X1', xcheck('freecarry447', 'build447.md', ['377,116,958,760,730,747,068,258,044'], mut) != [], 'lethal: m_44 off by one is not found in the 447 report')
check('X2', xcheck('closeddrip392', 'build392.md', ['3.4591830565470626238955725952317445865307756763717119273187865211407962']) != [], 'lethal: c_closed with a wrong 70th decimal is rejected')
mt = re.sub(r'(\*\*IV\.6 .*?\*Tag:\*) PROVED', r'\1 HEURISTIC', ATLAS, flags=re.S)
ent2 = re.findall(r'^\*\*(I|II|III|IV|V)\.(\d)\b(.*?)(?=^\*\*(?:I|II|III|IV|V)\.\d|^---|^## )', mt, re.M | re.S)
bad2 = [1 for c, n, body in ent2 if (m := re.search(r'\*Tag:\*(.*?)\*Origin:\*', body)) and not set(re.findall(r'[A-Z][A-Z-]+[A-Z]', m.group(1))) <= TAGS]
check('X3', len(bad2) == 1, 'lethal: a HEURISTIC tag smuggled into the atlas is caught by the tag check')
check('X4', wsums(3, 5, 9) != f5, 'lethal: a too-small box (exponents < 9) misses five-bit values')

mt2 = ATLAS.replace('H_max(24) = 275', 'H_max(24) = 276')
check('X5', xcheck('halfk24close_505', 'build505.md', ['H_max(24) = 276'], mt2) != [], 'lethal: H_max(24) = 276 is not found in the 505 report')
check('X6', Twalk(sum(1 << b for b in champ[:-1] + [223])) != 275, 'lethal: the weight-24 champion with its top bit moved does not walk to 275')
mt3 = ATLAS.replace('**VI.5 The swap gap for every L.** d₀ ≥ 3 on every floor/ceil slice.', '**VI.5 The swap gap for every L.** d₀ ≥ 3 on every floor/ceil slice is PROVED.')
VI3 = re.findall(r'^\*\*VI\.(\d)\b(.*?)(?=^\*\*VI\.|^## )', mt3, re.M | re.S)
check('X7', any(re.search(r'\bPROVED\b', b_) for _, b_ in VI3), 'lethal: a PROVED smuggled into Chapter VI is visible to the C3 scan')
check('X8', not all(abs(2 ** L_ - 3 ** U_) > 3 * L_ + 8 * U_ for L_ in range(3, 9) for U_ in {math.floor(L_ / math.log2(3)), math.ceil(L_ / math.log2(3))}), 'lethal: below L = 9 the |k| = 1 size test fails somewhere, as the (8, 5) hit says it must')

# ------------------------------------------------------------------ A551: live recomputations for the entries new in 544-550
m72 = 8449389247459291323266991217345804193846807; y = m72; k72 = 0
while y % 4 == 3 and k72 < 200: y = (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8; k72 += 1
check('L16', k72 == 72 and '8,449,389,247,459,291,323,266,991,217,345,804,193,846,807' in ATLAS, f'live: m_71 = m_72 free-runs exactly {k72} steps on B32 (II.11)')
def phi_ok(j, beta):
    M, H = 1 << 3 * j, 1 << 3 + 3 * j
    img = set(); stays = True
    for u in range(0, M, max(1, M // 64)):
        for h in range(1, H, 8 * max(1, H // 8 // 64)):
            c0 = (3 - u) % 4; u2 = (u - c0 * (1 << beta)) % M; h2 = (h + (1 << beta)) % H
            stays &= h2 % 8 == 1 and (3 - u2) % 4 == c0; img.add((u2, h2))
    return stays
check('L17', all(phi_ok(j, b) for j in range(2, 6) for b in (3 * j - 1, 3 * j - 2)),
      'live: for j = 2..5 and beta = 3j - 1, 3j - 2 the paired map keeps h = 1 mod 8 and the level-0 coin c0 (II.11)')
WIT = []
for fn in ('E2_k8_refutations.txt', 'E1_n69_k10_witness.txt'):
    for l_ in open(A('dip70_72_547', 'raw', fn)).read().splitlines():
        mm = re.match(r'n (\d+) k (\d+) WITNESS .*? terms (.*?) count', l_)
        if mm: WIT.append((int(mm.group(1)), int(mm.group(2)), [(int(a), int(b)) for a, b in re.findall(r'2\^(\d+)\*3\^(\d+)', mm.group(3))]))
def wsum(ts): return sum(2 ** a * 3 ** b for a, b in ts)
wok = {(n_, k_) for n_, k_, ts in WIT if len(ts) == k_ and wsum(ts) == 2 ** n_ - 1}
ref = open(A('dip70_72_547', 'raw', 'E1_n69_k9.txt')).read()
check('L18', {(n_, 9) for n_ in (65, 66, 67, 68, 70, 72)} <= wok and (69, 10) in wok and re.search(r'n 69 k 9 REFUTED', ref) is not None,
      f'live: the nine-unit witnesses at n = 65..68, 70, 72 and the ten-unit witness at 69 re-add to 2^n - 1 in big integers; n = 69 k = 9 is logged REFUTED (V.12)')
check('L19', abs(math.sqrt(3.1881137 / 4) - 0.8927645) < 5e-8 and math.sqrt(3.1881137 / 4) > 0.892762,
      f'live: sqrt(3.1881137/4) = {math.sqrt(3.1881137 / 4):.8f}, the upper end of the eigenvalue bracket, is the 0.8927645 rate (V.11)')
def a0box():
    hits = []
    for g_ in (1, 2):
        for rest in combinations(range(g_ + 1, 24), 5):
            x_ = (1 << g_) + sum(1 << r_ for r_ in rest); d_ = []; t_ = x_
            while t_: d_.append(t_ % 3); t_ //= 3
            if (sum(d_) == 2 and max(d_) <= 2): hits.append(1 + x_)
    return sorted(hits)
A0 = a0box()
check('L20', len(A0) == 18, f'live: the exact a = 0 box (six bits with lowest bit 2 or 4, all below 2^24) holds {len(A0)} two-trit values, largest {A0[-1] if A0 else None} (III.11)')
# A551 lethals
mut4 = ATLAS.replace('8,449,389,247,459,291,323,266,991,217,345,804,193,846,807', '8,449,389,247,459,291,323,266,991,217,345,804,193,846,809')
check('X9', xcheck('calendarzero544', 'build544.md', ['8,449,389,247,459,291,323,266,991,217,345,804,193,846,809'], mut4) != [], 'lethal: m_72 with a wrong last digit is not found in the 544 report')
n_, k_, ts = WIT[0]; bad = [(ts[0][0] + 1, ts[0][1])] + ts[1:]
check('X10', wsum(bad) != 2 ** n_ - 1, 'lethal: a dip witness with one exponent nudged no longer sums to 2^n - 1')
check('X11', not phi_ok(1, 2) and not phi_ok(1, 1), 'lethal: at j = 1 both shifts (beta = 2, 1) knock the phase off 1 mod 8')

# ------------------------------------------------------------------ name scan
r = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), os.path.join(BASE, 'ATLAS_1_550.md')], capture_output=True, text=True)
check('N1', 'NAME SCAN CLEAN' in r.stdout, 'namescan411 ATLAS_1_550.md: 0 hits')
r = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), os.path.join(BASE, 'build551.md')], capture_output=True, text=True)
check('N2', 'NAME SCAN CLEAN' in r.stdout or not os.path.exists(os.path.join(BASE, 'build551.md')), 'namescan411 build551.md: 0 hits')
h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(BASE, 'raw', 'atlas_harness.txt'), 'w').write(h.stdout[-3000:]); check('H1', 'SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
open(os.path.join(BASE, 'raw', 'atlas_namescan.txt'), 'w').write(r.stdout)

np_ = sum(l.startswith('[PASS]') for l in out)
out.append(f'\natlas_verify551: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(os.path.join(BASE, 'raw', 'atlas_verify.txt'), 'w').write('\n'.join(out) + '\n')
sys.exit(0 if np_ == len(out) - 1 else 1)
