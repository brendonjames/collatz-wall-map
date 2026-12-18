"""Build 454 verifier -> twobit10split_454/raw/verify.txt only (scratch in /tmp/v454).  Run: python3 -I -B verify454.py"""
import os, sys, re, json, subprocess, difflib
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; D = PF + '/twobit10split_454'; W = '/tmp/v454'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
SS = D + '/scripts/splitsieve454.py'
def run(js, mode, o, *extra): subprocess.run([sys.executable, '-I', '-B', SS, js, '9', mode, o, *extra], check=True, capture_output=True); return open(o).read()
# port diff: only docstring/usage + KMAX lines differ from 389
a = open(PF + '/twobit8_389/scripts/splitsieve389.py').read().splitlines(); b = open(SS).read().splitlines()
ch = [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if l[:1] in '+-' and not l.startswith(('+++', '---'))]
bad = [l for l in ch if not any(k in l for k in ('Build 389', 'Build 454', 'Changes vs 389', 'from the levels list', 'usage:', 'KMAX', 'byk.setdefault(k, [0, 0', 'splits, alive'))]
chk('port: splitsieve454 differs from 389 only in docstring, usage and the KMAX cap', not bad, f'{len(ch)} changed lines')
# P0 fixed-i ledger
exp = {1: 2, 2: 4, 3: 12, 4: 4, 5: 0, 6: 38, 7: 6, 8: 28, 9: 2, 10: 0}
got = {i: int(re.search(r'(\d+) survivors after level', open(f'{D}/raw/P0_fixi_{i}.txt').read().splitlines()[-1]).group(1)) for i in exp}
chk('P0 fixed-i engine i = 1..10 survivor counts (i = 5, 10 closed)', got == exp, str(got))
# k <= 2 rerun on all 132
main = PF + '/twobit10_423/raw/E1_w10_main.txt.json'
t = run(main, 'class', W + '/k2.txt', 'kmax=2')
strip = lambda x: re.sub(r'\([0-9.]+ s\)', '', x)
chk('rerun k<=2 on 132 class states == archived file (timings stripped)', strip(t) == strip(open(D + '/raw/E1_split_all132_k2.txt').read()))
chk('k<=2: 132 states, 41 alive splits', t.count('\nstate ') == 132 and 'TOTAL alive splits: 41' in t)
k3 = open(D + '/raw/E1_split_all132_k3.txt').read(); blocks = k3.split('\nstate ')[1:]
none3 = sum(1 for bl in blocks if re.search(r'splits, 0 alive', bl))
chk('k<=3 ledger: 132 states, 121 with no alive split at |Y| <= 3', len(blocks) == 132 and none3 == 121, f'{none3}')
# lethal: distinctness off resurrects the exact ghost
st0 = json.load(open(main)); json.dump({'levels': st0['levels'], 'states': st0['states'][:1]}, open(W + '/s0.json', 'w'))
on = run(W + '/s0.json', 'class', W + '/on.txt', 'kmax=0'); off = run(W + '/s0.json', 'class', W + '/off.txt', 'noDistinct', 'kmax=0')
chk('lethal C1: with distinctness OFF the all-exact ghost split (|Y| = 0) is ALIVE; ON it is never generated', 'Y = []' in off and 'ALIVE' in off and 'Y = []' not in on)
# plants
pl = open(D + '/raw/CTRL_plants_w10.txt').read()
own = ['Y = [10]:', 'Y = [10, 11]:', 'Y = [6, 10, 13]:', 'Y = [4, 4, 4, 15]:']
chk('lethal C2: 4/4 planted weight-10 identities keep their own split ALIVE', all(re.search(r'ALIVE X = \[[^\]]*\], ' + re.escape(o), pl) for o in own))
PJ = json.load(open(D + '/raw/CTRL_plants_w10.json'))
chk('plants are 9 distinct exponents with 2^20 | V', all(len(set(s[4])) == 9 and (1 + sum(pow(3, x, 2 ** 20) for x in s[4])) % 2 ** 20 == 0 for s in PJ['states']))
# size clash
sc = json.load(open(D + '/raw/E2_sizeclash.json'))
chk('E2: 1 one-copy fixed-i twin, killed for all Y < 10^3000; 5756 convergents, max partial quotient 8228, brackets certified',
    len(sc['twins']) == 1 and sc['twins'][0]['dead'] and sc['nconv'] == 5756 and sc['maxpq'] == 8228 and sc['brackets'])
tw = sc['twins'][0]; A = 1 + sum(3 ** x for x in tw['E'] + tw['X'])
chk('E2 twin algebra: D = 3^a1 A - 2^i and ghost 2^j = D + 3^(a1+r) = 2^24', int(tw['D']) == 3 ** tw['a1'] * A - 2 ** tw['i'] and int(tw['D']) + 3 ** (tw['a1'] + tw['r']) == 2 ** 24)
def d3(n):
    s = []
    while n: s.append(n % 3); n //= 3
    return s
g = d3(2 + 2 ** 24)
chk('ghost (1, 24): 2 + 2^24 has digit sum 10 and contains a digit 2 (census ghost, not a solution)', sum(g) == 10 and 2 in g)
out.append(f'TOTAL {nok}/{nall}')
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
