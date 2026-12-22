# Build 579 verifier: kernel cross-check at the new range, the sweep log (contiguous with 525), a live top-block rerun and lethal plants;
# the s = 10 cones (72, 84 from 523; 108, 120, 144 here), the five-modulus sieve, the k = 13 sieve; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B base3r5_579/scripts/verify579.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '579'
import gzip, shutil
L_.append('Build 579 verifier.')
TMP = '/tmp/b579_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-pthread', '-o', f'{TMP}/clash', os.path.join(HERE, 'clash579.c'), '-lm'], capture_output=True).returncode == 0
# --- P0: kernel vs 400-bit logs at both ends of the new range, exact big integers on k <= 60
rows = f'{TMP}/rows.txt'
with open(rows, 'w') as f:
    for a, b in ((1, 60), (12800000001, 12800000100), (34399999901, 34400000000)):
        f.write(subprocess.run([f'{TMP}/clash', str(a), str(b), '0'], capture_output=True, text=True).stdout)
st = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'selftest579.py'), rows, f'{TMP}/st.txt'], capture_output=True, text=True).stdout
m = re.search(r'rows (\d+) mismatches (\d+) least \(full weight - \(top\+bottom\)\) over k<=400: (\d+)', st)
chk(f'P0 kernel cross-check, fresh compile: {m.group(1) if m else "?"} values of k (k <= 60 exact big integers; k = 1.28e10 and k = 3.44e10 with 400-bit logs), mismatches {m.group(2) if m else "?"}', okc and m is not None and m.group(1) == '260' and m.group(2) == '0')
st0 = open(os.path.join(RAW, 'P0_selftest_endpoints.txt')).read()
chk('stored endpoint selftest (400 rows at k = 1.28e10 and 3.44e10): 0 mismatches', 'rows 400 mismatches 0' in st0)
# --- E1: the sweep log, contiguous with 525
def blocks(txt): return sorted(tuple(int(x) for x in g[:8]) + (float(g[8]),) for g in re.findall(r'BLOCK k (\d+)\.\.(\d+) killed (\d+) survivors (\d+) topkills (\d+) bottom (\d+) least (\d+) \(k (\d+)\) drift (\S+)', txt))
old = blocks(open(os.path.join(ROOT, 'r5fourlevel525', 'raw', 'E1_clash_k1_2e10.txt')).read())
txt = open(os.path.join(RAW, 'E1_clash_k128e8_344e8.txt')).read(); bl = blocks(txt)
pre = 0
for b in old + bl:
    if b[0] == pre + 1: pre = b[1]
chk(f'E1: 525 blocks ({len(old)}) + these blocks ({len(bl)}) are contiguous k = 1..{pre:,}: every a = 1458k <= {1458 * pre:,} killed, 0 survivors', pre == 34_400_000_000 and all(b[2] == b[1] - b[0] + 1 and b[3] == 0 for b in bl) and 'SURVIVOR' not in txt and 'survivors 0  top-window' in txt)
chk(f'E1 bookkeeping: least lower bound {min(b[6] for b in bl)} >= 7 in every new block; top kills + bottom rescues = block size; bottom rescues {sum(b[5] for b in bl)}; max anchor drift {max(b[8] for b in bl):.3e} < 0.05', all(b[6] >= 7 for b in bl) and all(b[4] + b[5] == b[2] for b in bl) and max(b[8] for b in bl) < 0.05)
o = subprocess.run([f'{TMP}/clash', '34399000001', '34400000000', '4', '1000000'], capture_output=True, text=True).stdout
chk('E1 live: fresh-compile rerun of the top 10^6 values of k (a up to 5.0155e13): 0 survivors, least bound >= 7', 'killed 1000000 survivors 0' in o and int(re.search(r'least lower bound (\d+)', o).group(1)) >= 7)
src = open(os.path.join(HERE, 'selftest579.py')).read().split('rows = ')[0]
NS = {'__name__': 'st'}; exec(compile(src, 'selftest579.py', 'exec'), NS)
rnd = random.Random(579); bad = 0
for _ in range(150):
    n = rnd.randrange(200, 900); ex = sorted(rnd.sample(range(1, n), 5)) + [n]
    N = sum(rnd.choice((1, -1)) * 3 ** e for e in ex[:-1]) + 3 ** n
    dg = NS['digits3'](N); top_e = len(dg) - 1; Aex = 0
    for x in reversed(dg[top_e + 1 - 30:]): Aex = Aex * 3 + x
    top = min(NS['bal_weight'](Aex + d) for d in range(-5, 6)); bot = NS['cost_mod'](N % 3 ** 44, 44)
    if top + bot >= 7: bad += 1
chk(f'E1 lethal: 150 planted numbers of signed ternary weight 6 are never killed by the two windows ({bad} wrongly killed)', bad == 0)
# --- E2: the shadow-ray cone at s = 10 on 72, 84 (523's log) and 108, 120, 144 (here)
old = open(os.path.join(ROOT, 'rayclash523', 'raw', 'E1_cone_s10_partial_72_84.log')).read()
ok523 = all(f'L = {L}: ' in old and 'OFF exact ray 0; survivors == the 45 reverse-carry families: True' in [l for l in old.splitlines() if l.startswith(f'L = {L}:')][0] for L in (72, 84))
new = {}
for L in (108, 120, 144):
    p = os.path.join(RAW, f'E2_cone_s10_split5_L{L}.json')
    if os.path.exists(p): new[L] = json.load(open(p))[str(L)]
okn = all(v['surv'] == 45 and v['offray'] == 0 and v['surv_eq_fam'] and v['fam'] == 45 for v in new.values())
chk(f'E2 cone s = 10 (|Z| <= 19): L = 72, 84 from 523 and L = {sorted(new)} here, each: 45 survivors = the 45 k = 10 families, 0 off the exact ray', ok523 and okn and sorted(new) == [108, 120, 144])
# --- E2: the five-modulus sieve (96 dropped) kills every family for a >= 1, keeps the exact lift for a = 0
s5 = open(os.path.join(RAW, 'E2_sieve_five_no96.txt')).read()
k5 = re.findall(r'target 512  k = +(\d+) .*?alive on every lens: (\d+)', s5); c5 = re.findall(r'target   0  k = +(\d+) .*?families.*?alive on every lens: (\d+); exact lift among survivors in (\d+)/(\d+)', s5)
chk(f'E2 sieve on {{72, 84, 108, 120, 144}} (PIN 15120): all families k = 2..12 dead for a >= 1 ({len(k5)} rows, all 0); control a = 0 keeps the exact lift in every family ({sum(int(x[2]) for x in c5)}/{sum(int(x[3]) for x in c5)})',
    'PIN = 15120' in s5 and len(k5) == 11 and all(x[1] == '0' for x in k5) and len(c5) == 11 and all(x[2] == x[3] for x in c5))
from math import lcm
chk('E2 pin arithmetic: lcm(72, 84, 108, 120, 144) = 15120 (96 is not needed); lcm with 96 = 30240', lcm(72, 84, 108, 120, 144) == 15120 and lcm(72, 84, 96, 108, 120, 144) == 30240)
p13 = os.path.join(RAW, 'E3_sieve_k13_six.txt')
if os.path.exists(p13):
    s13 = open(p13).read(); m13 = re.search(r'target 512  k = 13 .*?(\d+) families.*?alive on every lens: (\d+)', s13); c13 = re.search(r'target   0  k = 13 .*?exact lift among survivors in (\d+)/(\d+)', s13)
    chk(f'E3 sieve k = 13 (|Z| = 22) on the six moduli: {m13.group(1) if m13 else "?"} families, alive for a >= 1: {m13.group(2) if m13 else "?"}; a = 0 control exact lift {c13.group(1) if c13 else "?"}/{c13.group(2) if c13 else "?"}', m13 is not None and m13.group(1) == '178' and m13.group(2) == '0' and c13 is not None and c13.group(1) == c13.group(2) == '178')
shutil.rmtree(TMP, ignore_errors=True)
# ---------------- standard exit-gate tail (shared text across builds 565..594): controls C1-C4, harness, name scan, hygiene, archive diff
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
_hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', _hr.returncode == 0 and 'SELFTEST PASSED' in _hr.stdout)
_c = 13; _orb = [_c]
for _ in range(10): _c = _c // 2 if _c % 2 == 0 else 5*_c + 1; _orb.append(_c)
chk('C4 5x+1: 13 lies on a genuine positive cycle (13 -> ... -> 13 in 10 steps)', 13 in _orb[1:])
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5 and -9 are fixed points of B32 (outside every positive object); C4 B32P: 7 is a positive fixed point', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(os.path.join(B, 'raw')) if f.endswith('.txt') and f[:1] in 'ABCDE'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files outside this build): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
