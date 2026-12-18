import sys, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/spinerace436'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
p0 = open(f'{R}/P0.txt').read()
ck('power-of-2 hits (t, n): [(0, 0), (1, 1), (4, 3)]' in p0 and 'k_T has 116994 bits' in p0, 'P0: hits only t = 0, 1, 4 to t = 200,000')
ck('t = 140083  z = 18' in p0 and 't =  28881  o = 18' in p0, 'P0: record misses z = 18 (t = 140,083), o = 18 (t = 28,881)')
ck('1:0.58496/0.58496 2:0.32192/0.32193' in p0, 'P0: P(z >= j) = log2(1 + 2^-j)')
ck("35217 decimals" in p0 and "agrees with 384's 122 certified digits: True" in p0, 'P0: K to 35,217 decimals, agrees with 384')
os.makedirs('/tmp/v436', exist_ok=True)
live = run(['python3', '-I', f'{S}/p0_436.py', '3000', '400', '/tmp/v436'])
ck('power-of-2 hits (t, n): [(0, 0), (1, 1), (4, 3)]' in live and "agrees with 384's 122 certified digits: True" in live, 'P0 live (t = 3000): hits and K digits reproduce')
e1 = open(f'{R}/E1.txt').read()
ck('first disagreement at letter 3' in e1 and 'delta_0 = K - 1 = 0.6222705029' in e1, 'E1.1: exit at letter 3, delta_0 = 0.6223')
ck('0.0319 0.0732 0.1051 0.1339 0.1559 0.1574' in e1 and 'allowed-band check' in e1 and ': 0 violations' in e1, 'E1.2: tent law and allowed band (0 violations)')
ck('tail ratio per step, r = 6..20: 0.7568' in e1, 'E1.3: half-tube stay tail 0.757')
ck('[0.400, 0.500): n =  31160  measured 0.3851  formula 0.3857' in e1, 'E1.4: reversal law matches')
e2 = run(['python3', '-I', f'{S}/e2_436.py', '600'])
ck('3001 of 3001 (mismatches 0)' in e2 and open(f'{R}/E2.txt').read().count('7690285 internal digits') == 1, 'E2: spine digits = own word; stored 7.69M-digit run')
ct = run(['python3', '-I', f'{S}/ctrl436.py']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build436.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build436.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
