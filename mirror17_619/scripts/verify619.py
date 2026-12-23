# Build 619 verifier: engine identity, slice bookkeeping for negative decade 17, exact hist sums, a fresh compile that reproduces 588's
# negative decades 1..8 line for line, an independent Fraction walk (cells 1..1500 and the decade-17 champion), planted faults;
# then the standard tail.   PYTHONDONTWRITEBYTECODE=1 python3 -I -B mirror17_619/scripts/verify619.py
import os, sys, json, re, subprocess, shutil
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '619'; L_.append('Build 619 verifier.')
rd = lambda *p: open(os.path.join(*p)).read()
A588 = os.path.join(ROOT, 'halftubedec18_588')
chk('sievedz619.c and brute619.py are byte copies of 588\'s sievedz588.c and brute588.py', rd(HERE, 'sievedz619.c') == rd(A588, 'scripts', 'sievedz588.c') and rd(HERE, 'brute619.py') == rd(A588, 'scripts', 'brute588.py'))
def blocks(txt):
    out = []; ls = txt.strip().split('\n')
    for i, l in enumerate(ls):
        m = re.match(r'^NEG range (\d+) (\d+) closed (\d+) fresh (\d+) Tmax (\d+) overflow (\d+) nodes (\d+)$', l)
        if m and i + 2 < len(ls) and ls[i + 1].startswith('hist ') and ls[i + 2].startswith('champion '):
            out.append(dict(lo=int(m[1]), hi=int(m[2]), closed=int(m[3]), fresh=int(m[4]), Tmax=int(m[5]), ovf=int(m[6]), nodes=int(m[7]),
                            hist=list(map(int, ls[i + 1].split()[1:])), champ=int(ls[i + 2].split()[1])))
    return out
def audit(bl):
    ok = all(b['lo'] == k * 10 ** 16 and b['hi'] == (k + 1) * 10 ** 16 - 1 for k, b in zip(range(1, 10), bl))
    ok &= all(b['closed'] == 0 and b['ovf'] == 0 and sum(b['hist']) == b['hi'] - b['lo'] + 1 and len(b['hist']) - 1 == b['Tmax'] and b['hist'][-1] > 0
              and b['lo'] <= b['champ'] <= b['hi'] for b in bl)
    return ok and len(bl) >= 1
S = os.path.join(RAW, 'E3_neg_d17.txt'); BL = blocks(rd(S))
done = len(BL); full = done == 9
chk(f'bookkeeping: {done} of 9 slices of 10^16 cells in order from 10^16, each with 0 overflow, half-open mode, hist summing exactly to its cell count, Tmax = top hist entry > 0, champion inside its slice', audit(BL))
if BL:
    Tm = max(b['Tmax'] for b in BL); ch = min(b['champ'] for b in BL if b['Tmax'] == Tm); nodes = sum(b['nodes'] for b in BL)
    J = json.load(open(os.path.join(RAW, 'D17.json')))
    chk(f'summary D17.json matches the slices: cells {sum(sum(b["hist"]) for b in BL):,}, nodes {nodes:,}, Tmax {Tm} at cell {ch} (xi in [-{ch + 1}, -{ch}))',
        J['slices_done'] == done and J['Tmax'] == Tm and J['champion'] == ch and J['nodes'] == nodes and J['cells'] == sum(sum(b['hist']) for b in BL) and J['closed_decade'] == full)
# planted faults
import copy
f1 = copy.deepcopy(BL); f1[0]['hist'][2] -= 1
f2 = copy.deepcopy(BL); f2[-1]['ovf'] = 1
f3 = copy.deepcopy(BL); f3[0]['hist'].append(0)
f4 = copy.deepcopy(BL); f4[0]['lo'] += 1
chk('planted faults: a hist one cell short, one overflow cell, a Tmax that disagrees with the hist, a slice starting one cell late: all 4 rejected', BL and not any(audit(f) for f in (f1, f2, f3, f4)))
W = '/tmp/b619_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
cc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/sz', os.path.join(HERE, 'sievedz619.c')], capture_output=True).returncode == 0
envN = dict(os.environ, TUBE_NEG='1', OMP_NUM_THREADS='4')
ref = blocks(rd(A588, 'raw', 'E1_neg_d1_16.txt'))[:8]
live = [blocks(subprocess.run([f'{W}/sz', str(b['lo']), str(b['hi']), '0'], capture_output=True, text=True, env=envN).stdout) for b in ref] if cc else []
chk('live: a fresh compile reproduces 588\'s negative decades 1..8 (hist, Tmax, champion, node count) line for line', cc and all(l and l[0] == r for l, r in zip(live, ref)) and len(live) == 8)
sys.path.insert(0, HERE); import brute619 as bf
h = {}
for K in range(1, 1501):
    t = bf.T((Fr(-K - 1), True, Fr(-K), False)); h[t] = h.get(t, 0) + 1
eng = blocks(subprocess.run([f'{W}/sz', '1', '1500', '0'], capture_output=True, text=True, env=envN).stdout) if cc else []
chk('live: an independent exact Fraction walk of the negative cells K = 1..1500 gives the engine\'s death histogram entry for entry', bool(eng) and [h.get(t, 0) for t in range(len(eng[0]['hist']))] == eng[0]['hist'] and sum(h.values()) == 1500)
if BL:
    tb = bf.T((Fr(-ch - 1), True, Fr(-ch), False))
    chk(f'live: the Fraction walk of the decade-17 record cell [-{ch + 1}, -{ch}) dies at exactly T = {tb} = the engine\'s Tmax', tb == Tm)
shutil.rmtree(W, ignore_errors=True)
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
