"""Build 634 verifier: Build 400's script is exactly the original plus the recorded edit, a live check run leaves the archived log
alone, the gate script is exactly make_gate634.py applied to 633's gate, and the stored gate record says what build634.md says.
Writes raw/verify.txt.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B approvededit634/scripts/verify634.py"""
import os, sys, json, re, subprocess, hashlib, tempfile, shutil, types
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); ROOT = os.path.dirname(B); RAW = os.path.join(B, 'raw'); G = os.path.join(RAW, 'gate634')
rd = lambda *p: open(os.path.join(*p)).read(); L = []; NP = [0, 0]
def chk(m, ok): NP[0 if ok else 1] += 1; L.append(('PASS ' if ok else 'FAIL ') + m); print(L[-1], flush=True)
gs = rd(HERE, 'clean_gate634.py')
t = tempfile.mkdtemp(); shutil.copy(os.path.join(HERE, 'make_gate634.py'), t)
mk = rd(t, 'make_gate634.py').replace("ROOT = '/mnt/project-files'", f'ROOT = {ROOT!r}'); open(os.path.join(t, 'make_gate634.py'), 'w').write(mk)
subprocess.run([sys.executable, '-I', '-B', os.path.join(t, 'make_gate634.py')], capture_output=True)
chk('clean_gate634.py is make_gate634.py applied to the read-only 633 gate, byte for byte', os.path.exists(f'{t}/clean_gate634.py') and rd(t, 'clean_gate634.py') == gs); shutil.rmtree(t)
E2 = rd(G, 'E2_clean_gate.txt'); ig = rd(G, 'gate', 'inner_gate.txt'); J = json.loads(rd(G, 'gate', 'inner.json')); cg = [l for l in E2.splitlines() if l.startswith('CLEAN GATE:')][-1]
chk('gate record: PASSED, real tree untouched, every fault test caught', '-> PASSED' in cg and 'UNTOUCHED (0 bytes, 0 timestamps)' in cg and 'fault injection 4/4' in cg and all(f'Key 7.{k} fault test 4/4' in cg for k in (2, 3, 4, 5)) and 'date-only rule faults 9/9' in cg)
short = [s for s in J['suites'] if s[1] != s[2]]
chk('exactly two suites are short of their count, by one check each: 507 and 630, both logged deviations', sorted(s[0].split()[0] for s in short) == ['507', '630'] and all(s[2] - s[1] == 1 for s in short) and sorted(J['deviations']) == ['507', '630'] and J['exp'] - J['tot'] == 2)
chk('no suite is marked FAIL', not re.search(r'^   FAIL  ', ig, re.M))
chk('631, 632, 633 and Key 7.5 ran live and passed', all(re.search(rf'^   PASS  {k}', ig, re.M) for k in ('631 capstone5b_631', '632 paperclose632', '633 dategate633', 'paperclose632/scripts/key75_arena.py')))
# the rules, on the stored transcripts
M = types.ModuleType('g634'); M.__file__ = os.path.join(HERE, 'clean_gate634.py'); exec(compile(gs, 'clean_gate634.py', 'exec'), M.__dict__)
F = M.LOG400; Q = M.SCRIPT400; v507 = rd(G, 'gate', 'verify507.txt'); ok = ([], [], [F], [Q])
chk('daterule accepts the stored 507 run with one date-only file and one approved edit', M.daterule(v507, (24, 25), ok)[0])
chk('daterule rejects: a content change, a missing file, an unexplained red, a second failing check, a green count',
    not any(M.daterule(*a)[0] for a in ((v507, (24, 25), ([], [Q], [F], [])), (v507, (24, 25), ([F], [], [], [Q])), (v507, (24, 25), ([], [], [], [])), (v507 + '\nFAIL V1 x\n', (24, 25), ok), (v507, (23, 25), ok))))
bf = rd(G, 'gate', 'verify507_bytefault.txt'); p0 = M.read_tsv(os.path.join(G, 'P0_before.tsv')); r5 = M.read_tsv(os.path.join(ROOT, 'v2release507', 'raw', 'gate507', 'P0_before.tsv'))
moved = [k for k in r5 if k in p0 and p0[k] != r5[k]]
chk("this gate's own snapshot against 507's: nothing missing, two files differ: the log only in its date, the script exactly by the approved edit", all(k in p0 for k in r5) and sorted(moved) == sorted([F, Q]) and p0[F][:2] == r5[F][:2] and (r5[Q][0], p0[Q][0]) == M.EDITS[Q])
chk('507 itself cannot tell a wrong date from a wrong byte: its V25 line is the same in both runs, so the gate has to look for itself', [l for l in bf.splitlines() if l.startswith('FAIL V25')] == [l for l in v507.splitlines() if l.startswith('FAIL V25')])
live = hashlib.sha256(open(os.path.join(ROOT, F), 'rb').read()).hexdigest()
chk('live: the Key 2 timing log holds the original recorded by 507 and by 600', live == r5[F][0] == M.read_tsv(os.path.join(ROOT, 'milestone600', 'raw', 'gate600', 'P0_before.tsv'))[F][0])
old = rd(RAW, 'key2_scoreboard_before_edit.txt'); new = rd(ROOT, Q); H = lambda x: hashlib.sha256(x.encode()).hexdigest()
chk('Build 400: the kept original and the live script have the two SHA-256 values in the ledger', (H(old), H(new)) == M.EDITS[Q])
dl = [l for l in __import__('difflib').ndiff(old.splitlines(), new.splitlines()) if l[:2] in ('- ', '+ ')]
chk('Build 400: the edit touches the import line, the two path lines and the log write, and no check', len(dl) == 10 and old.count('@check(') == new.count('@check(') == 24 and old[old.index('CHECKS = []'):old.index("if __name__")] == new[new.index('CHECKS = []'):new.index("if __name__")])
chk('Build 400: no fixed shop path is left in the script', '/mnt/project-files' not in new)
LG = os.path.join(ROOT, F); st = lambda: (hashlib.sha256(open(LG, 'rb').read()).hexdigest(), os.stat(LG).st_mtime_ns); a = st()
x = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, Q), '--verify'], capture_output=True, text=True)
chk('live: the edited script passes 24/24 and leaves the archived log alone, bytes and date', x.returncode == 0 and '24/24 checks passed' in x.stdout and st() == a)
x = subprocess.run(['bash', os.path.join(ROOT, 'reposync411', 'scripts', 'run_all_verifiers411.sh')], capture_output=True, text=True)
chk('live: the whole 230-check runner passes, started inside the archive, and leaves the log alone, bytes and date', x.returncode == 0 and 'GATE: 230 / 230 PASSED' in x.stdout and st() == a)
md = rd(B, 'build634.md'); chk('build634.md quotes the verdict line exactly', cg in md)
s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, 'build634.md')], capture_output=True, text=True)
chk('namescan411 build634.md: 0 hits', 'NAME SCAN CLEAN' in s.stdout)
chk('no .pyc in this folder', not [f for _, _, fs in os.walk(B) for f in fs if f.endswith('.pyc')])
L.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L[-1]); open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); sys.exit(1 if NP[1] else 0)
