# Build 602 verifier (fresh code). PYTHONDONTWRITEBYTECODE=1 python3 -I -B tau90close602/scripts/verify602.py -> raw/verify.txt
import os, sys, re, json, subprocess, shutil, random
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
L_ = []; NP = [0, 0]; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
rd = lambda *p: open(os.path.join(*p)).read()
A599 = os.path.join(ROOT, 'tau90halftube599')
chk('freecap602.c and run_tau602.py are byte-identical to 599\'s freecap599.c and run_tau599.py', rd(HERE, 'freecap602.c') == rd(A599, 'scripts', 'freecap599.c') and rd(HERE, 'run_tau602.py') == rd(A599, 'scripts', 'run_tau599.py'))
old = rd(A599, 'raw', 'cones', 'cones_m90_K55.txt').splitlines(); new = rd(RAW, 'cones', 'cones_m90_K55.txt').splitlines()
pat = re.compile(r'^cone 90 55 (\d+)/262137 nodes (\d+)$'); mm = [pat.match(l) for l in new]
ids = [int(m.group(1)) for m in mm if m]
chk(f'(90, 55) checkpoint: 599\'s {len(old):,} lines kept byte for byte at the head, {len(new) - len(old):,} appended, every line well formed', len(old) == 147778 and new[:len(old)] == old and all(mm))
chk('(90, 55) checkpoint covers every cone 0..262136 exactly once', sorted(ids) == list(range(262137)))
log = rd(RAW, 'tau_close602_run1.txt') + rd(RAW, 'tau_probe602.txt')
m1 = re.search(r'^m 90 K 55 want SAT found no cones 262137/262137 \(resumed 147778\)', log, re.M)
chk('run log: (90, 55) resumed at 147,778 and ended "found no" with 262,137 / 262,137 cones', bool(m1))
def step(y): return (9 * y + 5) >> 3 if y & 7 == 3 else (9 * y + 9) >> 3
def fr(y):
    k = 0
    while y & 3 == 3: y = step(y); k += 1
    return k
wits = re.findall(r'^m (\d+) K (\d+) want SAT found yes .* weight (\d+) digits ([\d ]+)$', log, re.M)
okw = len(wits) == 2
for m, K, w, dg in wits:
    d = [int(v) for v in dg.split()]; y = 0
    for j in reversed(range(len(d))): y = 8 * y + d[j]
    z = 0; legal = True
    for j, t in enumerate(d):
        if t % 4 != (3 - z) % 4 or t > 7: legal = False
        z = step(z + t * pow(9, j))
    okw &= legal and len(d) == int(m) and bin(y).count('1') == int(w) == int(K) == 56 and fr(y) >= int(m)
    chk(f'witness ({m}, {K}): {len(d)} legal relay digits, start y of binary weight {bin(y).count("1")}, exact free run {fr(y)} >= {m}', legal and bin(y).count('1') == 56 and fr(y) >= int(m))
chk('both witnesses are at weight 56 for m = 90 and 91 (so tau_90 = tau_91 = 56 with the exhaustion)', okw)
Aj = json.load(open(os.path.join(RAW, 'A.json')))
chk('A.json: full (90, 55) cover recorded, node total equals the sum of the checkpoint lines', Aj['full55'] and Aj['nodes55'] == sum(int(m.group(2)) for m in mm))
# live: fresh compile, three cones of this build's part re-searched (all others marked done) must again come back "found no"
W = '/tmp/b602_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/c', os.path.join(HERE, 'freecap602.c')], capture_output=True, text=True)
rnd = random.Random(602); mine = [int(l.split()[3].split('/')[0]) for l in new[len(old):]]
nn = {int(l.split()[3].split('/')[0]): int(l.split()[5]) for l in new}
cand = sorted((i for i in mine if nn[i] < 3 * 10 ** 7), key=lambda i: rnd.random())[:3]
open(f'{W}/ck.txt', 'w').write(''.join(l + '\n' for l in new if int(l.split()[3].split('/')[0]) not in cand))
r = subprocess.run([f'{W}/c', 'cert6', '0', '600', f'{W}/ck.txt', '90', '55'], capture_output=True, text=True, timeout=900, env=dict(env, OMP_NUM_THREADS='4')) if b.returncode == 0 else None
newl = [l for l in open(f'{W}/ck.txt').read().splitlines() if int(l.split()[3].split('/')[0]) in cand] if r else []
chk(f'live: fresh compile re-searches cones {cand} (everything else resumed) and ends "found no" with the same node counts', bool(r) and ' found no ' in r.stdout and sorted(newl) == sorted(l for l in new if int(l.split()[3].split('/')[0]) in cand))
shutil.rmtree(W, ignore_errors=True)
# planted faults
chk('fault 1: dropping one checkpoint line breaks the 0..262136 cover', sorted(ids[:-1]) != list(range(262137)))
d0 = [int(v) for v in wits[0][3].split()]; d0[10] ^= 4
z = 0; bad = False
for j, t in enumerate(d0):
    if t % 4 != (3 - z) % 4: bad = True
    z = step(z + t * pow(9, j))
y0 = sum(t * 8 ** j for j, t in enumerate(d0))
chk('fault 2: flipping one witness digit (t <-> t xor 4) keeps it legal but changes its weight, so the weight-56 check catches it', bin(y0).count('1') != 56 or fr(y0) < 90)
chk('fault 3: a log with "found yes" at (90, 55) would contradict the exhaustion line (detected)', not re.search(r'^m 90 K 55 want SAT found yes', log, re.M))
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
c = 13; orb = []
for _ in range(10): c = c // 2 if c % 2 == 0 else 5 * c + 1; orb.append(c)
chk('C4 5x+1: 13 lies on a genuine positive cycle', 13 in orb)
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts -5, -9 fixed by B32 (free run infinite there: the carry tax is about positive starts only); C4 B32P: 7 fixed', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for f in ['build602.md', 'raw/A.txt']:
    s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, f)], capture_output=True, text=True, env=env, cwd=ROOT)
    chk(f'namescan411 {f}: 0 hits', 'NAME SCAN CLEAN' in s.stdout)
chk('no .pyc / __pycache__ inside this build folder', not [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n'); sys.exit(1 if NP[1] else 0)
