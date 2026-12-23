"""Build 635 verifier: each edited Build 400 script is exactly its kept original plus the recorded edit; live plain runs give the archived
results and write nothing; the gate script is exactly make_gate635.py applied to 634's gate; and the stored gate record says what
build635.md says. Writes raw/verify.txt.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B key2paths635/scripts/verify635.py"""
import os, sys, json, re, subprocess, hashlib, tempfile, shutil, types
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); ROOT = os.path.dirname(B); RAW = os.path.join(B, 'raw'); G = os.path.join(RAW, 'gate635')
rd = lambda *p: open(os.path.join(*p)).read(); L = []; NP = [0, 0]
def chk(m, ok): NP[0 if ok else 1] += 1; L.append(('PASS ' if ok else 'FAIL ') + m); print(L[-1], flush=True)
gs = rd(HERE, 'clean_gate635.py')
t = tempfile.mkdtemp(); shutil.copy(os.path.join(HERE, 'make_gate635.py'), t)
mk = rd(t, 'make_gate635.py').replace("ROOT = '/mnt/project-files'", f'ROOT = {ROOT!r}'); open(os.path.join(t, 'make_gate635.py'), 'w').write(mk)
subprocess.run([sys.executable, '-I', '-B', os.path.join(t, 'make_gate635.py')], capture_output=True)
chk('clean_gate635.py is make_gate635.py applied to the read-only 634 gate, byte for byte', os.path.exists(f'{t}/clean_gate635.py') and rd(t, 'clean_gate635.py') == gs); shutil.rmtree(t)
E2 = rd(G, 'E2_clean_gate.txt'); ig = rd(G, 'gate', 'inner_gate.txt'); J = json.loads(rd(G, 'gate', 'inner.json')); cg = [l for l in E2.splitlines() if l.startswith('CLEAN GATE:')][-1]
chk('gate record: PASSED, real tree untouched, every fault test caught', '-> PASSED' in cg and 'UNTOUCHED (0 bytes, 0 timestamps)' in cg and 'fault injection 4/4' in cg and all(f'Key 7.{k} fault test 4/4' in cg for k in (2, 3, 4, 5)) and 'date-only rule faults 9/9' in cg)
short = [s for s in J['suites'] if s[1] != s[2]]
chk('exactly two suites are short of their count, by one check each: 507 and 630, both logged deviations', sorted(s[0].split()[0] for s in short) == ['507', '630'] and all(s[2] - s[1] == 1 for s in short) and sorted(J['deviations']) == ['507', '630'] and J['exp'] - J['tot'] == 2)
chk('no suite is marked FAIL', not re.search(r'^   FAIL  ', ig, re.M))
chk('631, 632, 633, 634 and Key 7.5 ran live and passed', all(re.search(rf'^   PASS  {k}', ig, re.M) for k in ('631 capstone5b_631', '632 paperclose632', '633 dategate633', '634 approvededit634', 'paperclose632/scripts/key75_arena.py')))
# the rules, on the stored transcripts
M = types.ModuleType('g635'); M.__file__ = os.path.join(HERE, 'clean_gate635.py'); exec(compile(gs, 'clean_gate635.py', 'exec'), M.__dict__)
F = M.LOG400; Q = M.SCRIPT400; E = sorted(M.EDITS); v507 = rd(G, 'gate', 'verify507.txt'); ok = ([], [], [F], E)
chk('daterule accepts the stored 507 run with one date-only file and three approved edits', M.daterule(v507, (24, 25), ok)[0])
chk('daterule rejects: a content change, a missing file, an unexplained red, a second failing check, a green count',
    not any(M.daterule(*a)[0] for a in ((v507, (24, 25), ([], [Q], [F], E[:1] + E[2:])), (v507, (24, 25), ([F], [], [], E)), (v507, (24, 25), ([], [], [], [])), (v507 + '\nFAIL V1 x\n', (24, 25), ok), (v507, (23, 25), ok))))
bf = rd(G, 'gate', 'verify507_bytefault.txt'); p0 = M.read_tsv(os.path.join(G, 'P0_before.tsv')); r5 = M.read_tsv(os.path.join(ROOT, 'v2release507', 'raw', 'gate507', 'P0_before.tsv'))
moved = [k for k in r5 if k in p0 and p0[k] != r5[k]]
chk("this gate's own snapshot against 507's: nothing missing, four files differ: the log only in its date, the three scripts exactly by the approved edits", all(k in p0 for k in r5) and sorted(moved) == sorted([F] + E) and p0[F][:2] == r5[F][:2] and all((r5[q][0], p0[q][0]) == M.EDITS[q] for q in E))
chk('507 itself cannot tell a wrong date from a wrong byte: its V25 line is the same in both runs, so the gate has to look for itself', [l for l in bf.splitlines() if l.startswith('FAIL V25')] == [l for l in v507.splitlines() if l.startswith('FAIL V25')])
live = hashlib.sha256(open(os.path.join(ROOT, F), 'rb').read()).hexdigest()
chk('live: the Key 2 timing log holds the original recorded by 507 and by 600', live == r5[F][0] == M.read_tsv(os.path.join(ROOT, 'milestone600', 'raw', 'gate600', 'P0_before.tsv'))[F][0])
H = lambda x: hashlib.sha256(x.encode()).hexdigest(); K = os.path.join(ROOT, 'key2audit400')
for n in ('e2_tax400', 'naive_key2_check'):
    q = f'key2audit400/scripts/{n}.py'; old = rd(RAW, f'{n}_before_edit.txt'); new = rd(ROOT, q)
    chk(f'Build 400 {n}: the kept original and the live script have the two SHA-256 values in the ledger', (H(old), H(new)) == M.EDITS[q])
chk('Build 400: no fixed shop path is left in any of its scripts', not [f for f in os.listdir(f'{K}/scripts') if f.endswith('.py') and '/mnt/project-files' in rd(K, 'scripts', f)])
st = lambda: {f: (hashlib.sha256(open(f'{K}/raw/{f}', 'rb').read()).hexdigest(), os.stat(f'{K}/raw/{f}').st_mtime_ns) for f in os.listdir(f'{K}/raw')}
a = st(); same = []
norm = lambda t: re.sub(r'\[ *\d+s\]|done in \d+s', '', t).strip()
ps = [(subprocess.Popen([sys.executable, '-I', '-B', f'{K}/scripts/{n}.py'], stdout=subprocess.PIPE, text=True), r_) for n, r_ in (('e2_tax400', 'E2_tax.txt'), ('naive_key2_check', 'P0_naive.txt'))]
for p, r_ in ps: t_ = p.communicate()[0]; same.append(p.returncode == 0 and norm(t_) == norm(rd(K, 'raw', r_)))
chk('live: both edited scripts print their archived results again, timings aside', same == [True, True])
chk("live: those runs left every file in Build 400's raw folder alone, bytes and date", st() == a)
md = rd(B, 'build635.md'); chk('build635.md quotes the verdict line exactly', cg in md)
s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, 'build635.md')], capture_output=True, text=True)
chk('namescan411 build635.md: 0 hits', 'NAME SCAN CLEAN' in s.stdout)
chk('no .pyc in this folder', not [f for _, _, fs in os.walk(B) for f in fs if f.endswith('.pyc')])
L.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L[-1]); open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); sys.exit(1 if NP[1] else 0)
