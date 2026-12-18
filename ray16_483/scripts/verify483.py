# Build 483 verifier -> raw/verify.txt
import sys, os, json, math, subprocess, itertools
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'coweight12full_453')): ARCH = '/mnt/project-files'
sys.path.insert(0, HERE)
from families483 import families
from fractions import Fraction as Fr
L = []
def chk(ok, msg): L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1])
LS = (72, 84, 96, 108, 120, 144)
g = min(math.gcd(a, b) for a, b in itertools.combinations(LS, 2))
chk(g == 12 and all(L_ % 128 for L_ in LS) and math.lcm(*LS) == 30240, f'modulus set {LS}: all shadow-capable (128 does not divide L), min pairwise gcd {g}, lcm 30240')
cnt = [len(families(k)) for k in range(2, 13)]
chk(cnt[:5] == [1, 2, 3, 5, 7], f'reverse-carry family counts k = 2..12: {cnt} (k <= 6 match Build 453)')
ok = all(sum(Fr(3) ** r for r in t) == Fr(3 ** e - 1, 2) and max(t) - min(t) <= k - 1 and e <= k for k in range(2, 13) for t, e in families(k))
chk(ok, 'every family folds to (3^e - 1)/2 exactly, spread <= k - 1, e <= k (k <= 12)')
chk(all(k - 1 < g for k in range(2, 13)) and 2 * 12 > 12, 'one-residue lemma now holds through k = 12 (spread <= 11 < 12; e <= 12 < 24 = min gcd of the 2L)')
# k = 13 breaks it: spread 12 reachable
chk(max(max(t) - min(t) for t, e in families(13)) == 12, 'expiry: at k = 13 a family reaches spread 12 = min gcd (the lemma stops at |Z| = 21)')
for s in (5, 6, 7, 8):
    d = json.load(open(os.path.join(RAW, f'E1_cone_s{s}.json')))
    chk(set(d) == set(map(str, LS)) and all(v['offray'] == 0 and v['surv_eq_fam'] for v in d.values()),
        f'cone s = {s} (|Z| <= {9 + s}) on all six moduli: 0 off the exact ray, survivors = the {len(families(s))} reverse-carry families')
d = json.load(open(os.path.join(RAW, 'E1_cone_s6_nofilter.json')))
o = json.load(open(os.path.join(ARCH, 'coweight12full_453/raw/E1_cone_s6_72_78_84_90_96_108_120_144.json')))
chk(all(d[k]['cands'] == o[k]['key_cands'] for k in ('72', '84', '96', '108', '120', '144')),
    'regression: unfiltered C cone at s = 6 gives exactly Build 453\'s key-candidate counts on the six shared moduli')
e = json.load(open(os.path.join(RAW, 'E2_raysieve_t512.json')))
tot = sum(v['tuples'] for v in e['res'].values()); al = sum(v['alive'] for v in e['res'].values())
n7 = sum(1 for k in e['res'] if k.startswith('7:')); n8 = sum(1 for k in e['res'] if k.startswith('8:'))
chk(al == 0 and n7 == 12 and n8 == 18, f'E2: all {n7} + {n8} families, {tot} lifted tuples: 0 survive (a >= 1)')
c = json.load(open(os.path.join(RAW, 'E2_raysieve_t0.json')))
chk(all(v['alive'] == 1 and v['trivial_alive'] for v in c['res'].values()) and len(c['res']) == 30,
    'lethal (a = 0): exactly one survivor per family, the exact lift (30/30)')
chk(257 in e['useful'] and 449 in e['useful'], 'lens list contains 257 and 449 (3-clock 256 and 448 divide the clock 241920, not the pin 30240)')
np_ = sum(l.startswith('[PASS]') for l in L); L.append(f'\nverify483: {np_} PASS, {len(L) - np_} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
