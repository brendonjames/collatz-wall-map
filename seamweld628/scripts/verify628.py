"""Build 628 verifier: runs the campaign auditor seamweld628.py over the live archive (must be 0 FAIL in all 11 sections), then plants
three faults in a scratch overlay of the archive (symlinks to every build, tampered copies of one build each) and demands the auditor
catch each one in the right section.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B seamweld628/scripts/verify628.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '628'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
env0 = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
os.makedirs(RAW, exist_ok=True)
OUT = os.path.join(RAW, 'E1_seamweld628.txt')
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'seamweld628.py'), OUT], capture_output=True, text=True, env=env0, cwd=ROOT)
o = open(OUT).read() if os.path.exists(OUT) else ''
tot = re.search(r'^TOTAL (\d+) PASS, (\d+) FAIL', o, re.M); secs = re.findall(r'^== (\d+)\.', o, re.M)
chk(f'seamweld628 over the live archive: exit 0, {tot.group(1) if tot else "?"} PASS, {tot.group(2) if tot else "?"} FAIL, sections {len(secs)} of 11', r.returncode == 0 and bool(tot) and tot.group(2) == '0' and int(tot.group(1)) >= 20 and len(secs) == 11)
by = re.search(r'^by section: (.*)$', o, re.M)
chk(f'every section carries at least one check and none fails ({by.group(1) if by else "?"})', bool(by) and all(int(a) == int(b) and int(b) > 0 for a, b in re.findall(r'(\d+)/(\d+)', by.group(1))))
# planted faults in a scratch overlay
W = '/tmp/b628_verify'
def overlay(build, edit):
    shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
    for d in os.listdir(ROOT):
        if d in (build, 'seamweld628'): continue
        os.symlink(os.path.join(ROOT, d), os.path.join(W, d))
    shutil.copytree(os.path.join(ROOT, build), os.path.join(W, build), ignore=shutil.ignore_patterns('*.pyc', '__pycache__'))
    os.makedirs(os.path.join(W, 'seamweld628', 'scripts')); shutil.copy(os.path.join(HERE, 'seamweld628.py'), os.path.join(W, 'seamweld628', 'scripts'))
    edit(os.path.join(W, build))
    rr = subprocess.run([sys.executable, '-I', '-B', os.path.join(W, 'seamweld628', 'scripts', 'seamweld628.py')], capture_output=True, text=True, env=env0, cwd=W)
    return rr.returncode, rr.stdout
def sub(path, a, b):
    s = open(path).read(); assert a in s; open(path, 'w').write(s.replace(a, b, 1))
def bysec(out, n):
    m = re.search(r'^by section: (.*)$', out, re.M)
    return dict(re.findall(r'(\d+): (\d+)/(\d+)', m.group(1)) and [(k, (int(a), int(b))) for k, a, b in re.findall(r'(\d+): (\d+)/(\d+)', m.group(1))]).get(str(n)) if m else None
def p1(d):
    s = open(os.path.join(d, 'raw', 'E3_neg_d17.txt')).read(); m = re.search(r'^hist 0 0 (\d+)', s, re.M)
    sub(os.path.join(d, 'raw', 'E3_neg_d17.txt'), m.group(0), f'hist 0 0 {int(m.group(1)) + 1}')
rc, out = overlay('mirror17_619', p1); s5 = bysec(out, 5)
chk(f'fault 1: one decade-17 histogram cell added -> auditor fails, and the failure lands in section 5 ({s5})', rc != 0 and s5 is not None and s5[0] < s5[1])
def p2(d):
    s = open(os.path.join(d, 'raw', 'run_n78.txt')).read(); m = re.search(r'WITNESS .*?terms 2\^(\d+)\*', s)
    sub(os.path.join(d, 'raw', 'run_n78.txt'), m.group(0), m.group(0).replace(f'2^{m.group(1)}*', f'2^{int(m.group(1)) + 1}*'))
rc, out = overlay('unitdip78_620', p2); s6 = bysec(out, 6)
chk(f'fault 2: the n = 78 ten-unit witness nudged 2^a -> 2^(a+1) -> auditor fails in section 6 ({s6})', rc != 0 and s6 is not None and s6[0] < s6[1])
def p3(d):
    p = os.path.join(d, 'raw', 'verify.txt'); s = open(p).read().rstrip('\n').split('\n')
    s[-1] = re.sub(r'(\d+) PASS, 0 FAIL', lambda m: f'{int(m.group(1)) - 1} PASS, 1 FAIL', s[-1]); open(p, 'w').write('\n'.join(s) + '\n')
rc, out = overlay('threebitw4all625', p3); s11 = bysec(out, 11)
chk(f'fault 3: build 625\'s verify.txt rewritten to 1 FAIL -> auditor fails in section 11 ({s11})', rc != 0 and s11 is not None and s11[0] < s11[1])
shutil.rmtree(W, ignore_errors=True)
chk('scratch overlay /tmp/b628_verify removed; the live archive was only read (every tampered file lived in the overlay copy)', not os.path.exists(W))
# ---------------- standard exit-gate tail (controls C1-C4, harness, name scan, hygiene, archive diff)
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
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(RAW) if f.endswith('.txt') and f[:1] in 'AB'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files present at queue start): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'] and not _d.get('sealed_mutated'))
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
