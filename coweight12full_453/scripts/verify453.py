"""Build 453 verifier -> coweight12full_453/raw/verify.txt only.  Re-runs (into /tmp) the cone for s = 4, 5, 6 on L = 72 and 144 and the
lens sieve; checks the token-family algebra independently; checks the tail ledger against 422's archived base counts.
Run: PYTHONDONTWRITEBYTECODE=1 python3 -B verify453.py"""
import os, sys, json, re, subprocess, math, itertools
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; D = PF + '/coweight12full_453'; W = '/tmp/v453'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
env = dict(os.environ, RAW453=W, PYTHONDONTWRITEBYTECODE='1')
# 1. independent family derivation: reverse carries (one token at p -> three at p-1) from the ones block {0..e-1}
def families(k):
    res = set()
    for e in range(k % 2 or 2, k + 1, 2):
        frontier = {tuple(range(e))}
        for _ in range((k - e) // 2):
            frontier = {tuple(sorted(m[:i] + m[i + 1:] + (m[i] - 1,) * 3)) for m in frontier for i in range(len(m))}
        res |= {(m, e) for m in frontier}
    return res
for k in (2, 3, 4, 5, 6):
    fam = families(k)
    chk(f'k = {k}: every reverse-carry family folds to (3^e - 1)/2 exactly', all(sum(3 ** (r + 3) for r in m) == 27 * (3 ** e - 1) // 2 for m, e in fam), f'{len(fam)} families')
    spread = max(max(m) - min(m) for m, e in fam)
    chk(f'k = {k}: token window spread {spread} < 6 = min pairwise gcd of the 8 moduli', spread < 6)
Ls = [72, 78, 84, 90, 96, 108, 120, 144]
chk('min pairwise gcd of the 8 shadow moduli is 6; lcm 393120', min(math.gcd(a, b) for a, b in itertools.combinations(Ls, 2)) == 6 and math.lcm(*Ls) == 393120)
chk('k = 7 breaks the one-residue lemma (spread 6 reachable)', max(max(m) - min(m) for m, e in families(7)) >= 6)
# 2. cone re-run (L = 72, 144) and agreement with the family list
for s in (4, 5, 6):
    subprocess.run([sys.executable, '-B', D + '/scripts/cone453.py', str(s), '72,144'], env=env, capture_output=True, check=True)
    r = json.load(open(f'{W}/E1_cone_s{s}_72_144.json'))
    fam = {(tuple(x - 13 for x in X), e) for e, X in r['72']['surv']}
    chk(f'cone s = {s}: 0 off-ray survivors at L = 72, 144; survivors == reverse-carry families of k = {s}',
        r['72']['offray'] == 0 and r['144']['offray'] == 0 and fam == families(s) and r['144']['surv'] == r['72']['surv'], f'{len(fam)} families')
arch = open(f'{PF}/shadowray399/raw/E1_cone_72_78_84_90_96_108_120_144_s4.txt').read()
chk('cone s = 4 regression vs 399 archived survivors', '[(2, [12, 12, 12, 14]), (2, [13, 13, 13, 13]), (4, [13, 14, 15, 16])]' in arch and
    json.load(open(f'{W}/E1_cone_s4_72_144.json'))['72']['surv'] == [[2, [12, 12, 12, 14]], [2, [13, 13, 13, 13]], [4, [13, 14, 15, 16]]])
full = {s: json.load(open(f'{D}/raw/E1_cone_s{s}_72_78_84_90_96_108_120_144.json')) for s in (5, 6)}
chk('archived full cone s = 5, 6: all 8 moduli, 0 off-ray, identical survivor lists', all(full[s][str(L)]['offray'] == 0 and full[s][str(L)]['surv'] == full[s]['72']['surv'] for s in (5, 6) for L in Ls))
# 3. lens sieve re-run
for tgt in (512, 0):
    subprocess.run([sys.executable, '-B', D + '/scripts/raysieve453.py', '3144960', '3000000', str(tgt)], env=env, capture_output=True, check=True)
    r = json.load(open(f'{W}/E1_raysieve_3144960_t{tgt}.json'))['res']
    fams = {(tuple(int(x) for x in k.split(':')[1].strip('()').split(',')), int(k.split(':')[2])) for k in r}
    chk(f'sieve families == reverse-carry families k = 5, 6 (t = {tgt})', fams == families(5) | families(6), f'{len(fams)}')
    if tgt == 512: chk('a >= 1: every lifted tuple of all 12 families dies', all(v['alive'] == 0 for v in r.values()), str(sum(v['tuples'] for v in r.values())))
    else: chk('lethal control a = 0: exactly one survivor in each of the 12 families (the exact lift u = r mod CLK)', all(v['alive'] == 1 for v in r.values()))
# 4. tail ledger
rep = open(D + '/raw/E2_REP.txt').read()
chk('tail: 36/36 classes dead at stage 36 => 432/432', 'DONE: 36/36 classes dead at stage 36 => 432/432 tail residues dead' in rep and rep.count('all dead') == 36 and 'SURVIVORS' not in rep)
a422 = open(PF + '/coweight12_422/raw/E2_tail12_sample.txt').read()
repb = {int(m.group(1)): m.group(2) for m in re.finditer(r'rho = +(\d+) .*? base (\d+) kills (\{[^}]*\})', rep)}
repk = {int(m.group(1)): m.group(3) for m in re.finditer(r'rho = +(\d+) .*? base (\d+) kills (\{[^}]*\})', rep)}
arc = [(int(m.group(1)), m.group(2), m.group(3)) for m in re.finditer(r'j = (\d+) mod 432: dead base (\d+) kills (\{[^}]*\})', a422)]
chk('422 archived tail residues: base count and kills equal this build class representative (j mod 36), plus the 422 report class-0 base 12,682,504 in its report',
    len(arc) == 12 and all(repb[j % 36] == b and repk[j % 36] == k for j, b, k in arc) and repb[0] == '12682504' and '12,682,504' in open(PF + '/coweight12_422/build422.md').read(), f'{len(arc)} archived residues')
eq = open(D + '/raw/E2_EQUIV.txt').read()
b1 = re.search(r'rho =  1 .* base (\d+)', rep).group(1)
chk('equivalence: full engine on j = 37, 145 reproduces class-1 representative base and kills; j = 72 reproduces class 0',
    eq.count(f'base {b1}') == 2 and 'j = 72 mod 432 (class 0): dead base 12682504' in eq)
pl = open(D + '/raw/E2_PLANT.txt').read()
chk('lethal control: 4/4 planted c != 1 twelve-zero tail solutions ALIVE through the stage-36-only engine', pl.count('stage-36 ALIVE') == 4)
for m in re.finditer(r'c = (\d+), n = (\d+), D = (\d+), zeros \[([^\]]*)\]', pl):
    c, n, Dd = map(int, m.groups()[:3]); Z = [int(x) for x in m.group(4).split(',')]
    chk(f'plant exact identity c 2^(n+1) + 1 + 2 sum 3^z = 3^D (D = {Dd}), 12 zeros, first zero >= 23', c * 2 ** (n + 1) + 1 + 2 * sum(3 ** z for z in Z) == 3 ** Dd and len(Z) == 12 and min(Z) >= 23)
out.append(f'TOTAL {nok}/{nall}')
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
