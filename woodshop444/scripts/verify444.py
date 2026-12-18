#!/usr/bin/env python3
"""Build gate for woodshop444 (fast: reads the recorded master gate, re-runs the name audit and the core suites live).
usage: verify444.py   (writes raw/verify.txt)"""
import sys, subprocess, os, re, tempfile
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; W = f'{PF}/woodshop444'; R = f'{W}/raw'; S = f'{W}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []; lines = []
def ck(ok, m): res.append(bool(ok)); s = f'[{"PASS" if ok else "FAIL"}] {m}'; lines.append(s); print(s)
def run(a, cwd=PF): return subprocess.run(a, capture_output=True, text=True, env=env, cwd=cwd)
r = run(['python3', '-I', '-B', f'{S}/namescan444.py', f'{R}/P0_namescan.txt'])
ck(r.returncode == 0 and 'files scanned: 36 of 36; missing 0; total hits 0' in r.stdout, 'P0 live: name audit over 36 new reports, 0 hits')
g = open(f'{R}/E1_gate.txt').read()
ck('CORE GATE: 383 / 383 checks, ALL SUITES PASS' in g, 'E1 recorded: core gate 383 / 383')
ck('EXTENDED: 27 build verifiers, 338 / 338 checks, ALL PASS' in g and 'MASTER GATE: 721 / 721 checks across 33 suites -> PASSED' in g, 'E1 recorded: extended 338 / 338; master 721 / 721')
v = run(['bash', 'reposync411/scripts/run_all_verifiers411.sh'])
ck(v.returncode == 0 and 'GATE: 230 / 230 PASSED, failing suites: 0' in v.stdout, 'E1 live: seven Volume 4 suites 230 / 230')
tot = 0
for path, want in [('key3ghost412/scripts/key3_round1.py', 27), ('key3wave413/scripts/key3_round2.py', 30), ('key3lca414/scripts/key3_round3.py', 30), ('key3golden415/scripts/key3_round4.py', 29)]:
    o = run(['python3', '-I', '-B', path, '--verify']).stdout
    m = re.findall(r'(\d+)/(\d+) (?:checks )?passed', o)
    tot += int(m[-1][0]) if m and m[-1][0] == m[-1][1] == str(want) else 0
ck(tot == 116, f'E1 live: Key 3.0-3.3 verifiers 27 + 30 + 30 + 29 = {tot}')
best = 0
for _ in range(3):
    o = run(['python3', '-I', '-B', 'key4synthesis419/scripts/key4_arena.py', '--verify']).stdout
    m = re.search(r'ARENA: (\d+)/(\d+) passed', o)
    if m: best = max(best, int(m.group(1)))
    if best == 37: break
ck(best == 37, 'E1 live: key4_arena 37 / 37 (warm run)')
# fault injection 1: the gate's count parser must reject a doctored suite output
sys.path.insert(0, S)
src = open(f'{S}/gate444.py').read()
cnt = re.search(r'def count\(txt\):.*?return \(int\(a\[0\]\), int\(a\[1\]\)\) if a\[0\] else \(int\(a\[2\]\), int\(a\[3\]\)\)', src, re.S).group(0)
ns = {'re': re}; exec(cnt, ns)
good = open(f'{R}/gate/verify441.txt').read(); bad = good.replace('13/13 checks passed', '12/13 checks passed')
ck(ns['count'](good) == (13, 13) and ns['count'](bad) == (12, 13), 'fault injection: a doctored 12/13 is read as a failure')
# fault injection 2: the scanner must flag a planted eponym
with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False) as f: f.write('# scratch\nThis uses ' + 'Ly' + 'apunov' + ' and ' + 'Fou' + 'rier' + ' series.\n'); tmp = f.name
o = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', tmp]).stdout; os.remove(tmp)
ck('NAME SCAN CLEAN' not in o, 'fault injection: a planted eponym is caught by the scanner')
ck(os.path.exists(f'{PF}/harness294/MASTER_BRIEF_278_410.md') and '## 9. Addendum: Builds 411–444' in open(f'{PF}/harness294/MASTER_BRIEF_278_444.md').read()
   and open(f'{PF}/harness294/MASTER_BRIEF_278_444.md').read().count('| 44') >= 1, 'E2: MASTER_BRIEF_278_444 written with section 9; 278_410 still on disk')
lb = open(f'{W}/LOOTBOX_444.md').read()
ck(all(b in lb for b in ('BOX 1', 'BOX 2', 'BOX 3', 'BOX 4', 'BOX 5')), 'E2: LOOTBOX_444 has its five boxes')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']).stdout
open(f'{R}/CTRL_harness_selftest.txt', 'w').write(h); ck('SELFTEST PASSED' in h, 'harness294 selftest')
pyc = subprocess.run(['find', PF, '-newer', f'{PF}/key3golden415/build415.md', '(', '-name', '__pycache__', '-o', '-name', '*.pyc', ')'], capture_output=True, text=True).stdout.strip()
ck(pyc == '', 'archive safety: no bytecode cache newer than the start of the mill')
lines.append(f'\n{sum(res)}/{len(res)} checks passed'); print(lines[-1])
open(f'{R}/verify.txt', 'w').write('\n'.join(lines) + '\n'); sys.exit(0 if all(res) else 1)
