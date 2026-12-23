# Build 607 verifier: the threshold-46 output (606's 45 cells + this build's resume) parsed with fresh code (every cell of cells175.txt exactly once, right threshold, verdict line,
# every L = 108 line with 0 out and min joint >= 46), the 47-cell certificate of 596 re-read, a live re-run of one cell from a fresh compile of
# the byte copy of 549's engine, planted faults; then controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B offray48_607/scripts/verify607.py
import os, sys, json, re, subprocess, shutil, filecmp
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '607'
A = json.load(open(os.path.join(RAW, 'A.json'))); L_.append('Build 607 verifier.')
cells = [tuple(map(int, l.split())) for l in open(os.path.join(ROOT, 'offray7bit596', 'raw', 'cells175.txt')) if l.strip()]
chk('coweight607.c is a byte copy of floors54_c_549/scripts/coweight549.c, run607.py of offray46_606/scripts/run606.py', filecmp.cmp(os.path.join(HERE, 'run607.py'), os.path.join(ROOT, 'offray46_606', 'scripts', 'run606.py'), shallow=False) and filecmp.cmp(os.path.join(HERE, 'coweight607.c'), os.path.join(ROOT, 'floors54_c_549', 'scripts', 'coweight549.c'), shallow=False))
t606 = open(os.path.join(ROOT, 'offray46_606', 'raw', 'th46_175.txt')).read(); t607 = open(os.path.join(RAW, 'th46_resume.txt')).read(); txt = t606 + t607
def blocks(t):
    out = {}; cur = None
    for l in t.splitlines():
        m = re.match(r'cell c (\d+) t (\d+) TH (\d+):', l)
        if m: cur = (int(m.group(1)), int(m.group(2))); out.setdefault(cur, []).append([int(m.group(3))]); continue
        if cur: out[cur][-1].append(l)
    return out
def clean(bl, TH):
    """one block per cell, at threshold TH, the L = 108 stage reports 0 out and min joint >= TH, and the verdict is NO SURVIVORS: floor >= TH"""
    if len(bl) != 1 or bl[0][0] != TH: return False
    ls = bl[0][1:]; x = [re.search(r'extra L 108 .*-> out (\d+) .*min joint over all lifts (\d+)', l) for l in ls]; x = [m for m in x if m]
    return len(x) == 1 and int(x[0].group(1)) == 0 and int(x[0].group(2)) >= TH and any(l.strip() == f'=> NO SURVIVORS: floor >= {TH}' for l in ls)
bl = blocks(txt); dead = [c for c in cells if c in bl and clean(bl[c], 46)]; b7 = blocks(t607)
chk(f'cells_todo46.txt is exactly cells175 minus the 606 cells ({len(blocks(t606))} + {sum(1 for l in open(os.path.join(RAW, "cells_todo46.txt")) if l.strip())} = 175)', sorted(tuple(map(int, l.split())) for l in open(os.path.join(RAW, 'cells_todo46.txt')) if l.strip()) == sorted(c for c in cells if c not in blocks(t606)))
chk(f'606 + 607 threshold-46 files: {len(bl)} cell blocks, all from cells175.txt, none twice', all(c in cells for c in bl) and all(len(v) == 1 for v in bl.values()))
chk(f'every cell run is clean at threshold 46 (L = 108: 0 out, min joint >= 46; verdict NO SURVIVORS: floor >= 46): {len(dead)} of {len(bl)}', len(dead) == len(bl))
full = len(dead) == len(cells)
chk(f'A.json agrees with the fresh parse (cells certified >= 46: {len(dead)} / 175, full = {full})', A['46']['dead'] == len(dead) and A['46']['full'] == full)
B596 = json.load(open(os.path.join(ROOT, 'offray7bit596', 'raw', 'B.json')))
chk('offray7bit596: the 47 cell is certified >= 48 (B.json closed) and its threshold-45 sweep was clean', B596.get('closed') is True and B596.get('ok45') is True)
chk(f'conclusion recorded in A.json matches: wt_3(2^n) <= D - 46 off the 2^8 ray is {full} (needs all 175 clean + the 47 cell)', A['g46'] == full)
# live re-run of one cell from a fresh compile
W = '/tmp/b607_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-I', HERE, '-o', f'{W}/cw', os.path.join(HERE, 'coweight607.c'), '-lm'], capture_output=True, text=True)
cc = min([c for c in dead if c in b7] or dead, key=lambda c: float(re.search(r'\(cell wall ([\d.]+) s\)', '\n'.join(bl[c][0][1:])).group(1))) if dead else cells[0]
open(f'{W}/one.txt', 'w').write(f'{cc[0]} {cc[1]}\n')
r = subprocess.run([f'{W}/cw', '46', f'{W}/one.txt', '108:30769400156463619560'], capture_output=True, text=True, env=dict(os.environ, CLASS='1', OMP_NUM_THREADS='4'), cwd=W)
rr = blocks(r.stdout)
chk(f'live re-run of cell {cc} at threshold 46 from a fresh compile: same clean verdict and the same L = 108 line', b.returncode == 0 and cc in rr and clean(rr[cc], 46)
    and [l for l in rr[cc][0][1:] if 'extra L 108' in l] == [l for l in bl[cc][0][1:] if 'extra L 108' in l])
shutil.rmtree(W, ignore_errors=True)
# planted faults
f1 = txt.replace('=> NO SURVIVORS: floor >= 46', '=> SURVIVORS 3 residues, floor >= 45', 1)
chk('PLANT 1: one verdict flipped to SURVIVORS is caught by the clean test', sum(1 for c, v in blocks(f1).items() if clean(v, 46)) == len(dead) - 1)
f2 = re.sub(r'-> out 0 ', '-> out 7 ', txt, count=1)
chk('PLANT 2: an L = 108 line with 7 residues out is caught', sum(1 for c, v in blocks(f2).items() if clean(v, 46)) == len(dead) - 1)
f3 = txt.replace(' TH 46:', ' TH 45:', 1)
chk('PLANT 3: a cell run at threshold 45 instead of 46 is caught', sum(1 for c, v in blocks(f3).items() if clean(v, 46)) == len(dead) - 1)
f4 = txt + txt[txt.index('cell c'):txt.index('\n', txt.index('=>')) + 1]
chk('PLANT 4: a cell block listed twice is caught', any(len(v) != 1 for v in blocks(f4).values()))
# ---------------- standard exit-gate tail (shared text across builds 565..606): controls C1-C4, harness, name scan, hygiene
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
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
