"""Build 448 verifier: writes ONLY signalign448/raw/verify.txt."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PF = os.path.dirname(HERE) + '/'
R = []; ok = lambda n, c, i='': R.append((n, bool(c), i))
E1 = json.load(open(f'{HERE}/raw/E1.json')); E2 = json.load(open(f'{HERE}/raw/E2.json'))
ok('P0(i): all periodic-word fixed points (30 relays, p <= 10) lie in [-e_max, -e_min]', E2['P0']['hull_bad'] == 0, f"{E2['P0']['nw']} words")
ok('P0(ii): every negative offset gives a positive free fixed point -e in its letter class', E2['P0']['ghost_ok'] == E2['P0']['nneg'] == 27)
pp = [o for o in E1.values() if o['quad'] == '++']; other = [o for o in E1.values() if o['quad'] != '++']
ok('E1: all 9 (++) relays: no positive free cycle below 1e5, N_eff growth >= 1.46/level, ladder slope >= 1.65', all(not o['cycles'] and o['g'] >= 1.46 and o['slope'] >= 1.65 for o in pp))
ok('E1: all 21 non-(++) relays: a positive free cycle exists, N_eff growth <= 1.04, ladder slope <= 0.22', all(o['cycles'] and o['g'] <= 1.04 and o['slope'] <= 0.22 for o in other))
ok('E1: every non-(++) relay\'s ghost set contains -e of each negative offset', all(all([-e] in o['cycles'] for e in map(int, k.split(',')) if e < 0) for k, o in E1.items() if o['quad'] != '++'))
E415 = json.load(open(PF + 'key3golden415/raw/E1.json'))['E1']['B32_1/2']['N1'][22]
ok('B32 = (5, 9) tree reproduces 415 N_eff(22) at rho = 1/2', abs(E1['5,9']['N22'] / E415 - 1) < 1e-9, f"{E1['5,9']['N22']:.2f} vs {E415:.2f}")
r447 = [int(l.split()[3]) for l in open(PF + 'freecarry447/raw/E1_ladder_K1_34.txt') if l.split()[1] == '20'][0]
ok('B32 = (5, 9) ladder m_20 equals 447/417', E1['5,9']['m20'] == r447, str(r447))
ok('shift conjugacy y -> y - 8: (5,9) -> (13,17) moves m_20 by exactly -8; (5,1) -> (13,9) -> (21,17) by -8 each',
   E1['13,17']['m20'] == E1['5,9']['m20'] - 8 and E1['13,9']['m20'] == E1['5,1']['m20'] - 8 and E1['21,17']['m20'] == E1['13,9']['m20'] - 8)
ok('LETHAL CONTROL B32P = (5, -7): ghost 7, N_eff frozen (< 20 at depth 22), ladder stuck at 7', [7] in E1['5,-7']['cycles'] and E1['5,-7']['N22'] < 20 and E1['5,-7']['m20'] == 7)
s = E2['seam']; tot = sum(v[1] for v in s.values()); n = sum(v[0] for v in s.values())
ok('E2: seam census covers all y0 < 2^20', n == (1 << 20) - 1, f'{tot} reach the seam')
h = subprocess.run([sys.executable, '-I', '-B', PF + 'harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True).stdout
ok('harness294 selftest', 'SELFTEST PASSED' in h)
ns = subprocess.run([sys.executable, '-I', '-B', PF + 'reposync411/scripts/namescan411.py', HERE + '/build448.md'], capture_output=True, text=True).stdout
ok('name scan build448.md', 'NAME SCAN CLEAN' in ns)
npass = sum(1 for r in R if r[1]); txt = '\n'.join(f"[{'ok' if c else 'FAIL'}] {n}" + (f'  ({i})' if i else '') for n, c, i in R) + f'\nVERIFY 448: {npass}/{len(R)}\n'
open(HERE + '/raw/verify.txt', 'w').write(txt); print(txt); sys.exit(0 if npass == len(R) else 1)
