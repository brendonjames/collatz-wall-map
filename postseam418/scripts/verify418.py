"""Build 418 verifier: python3 -I verify418.py --verify"""
import sys, json, subprocess, math; sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/postseam418/raw'; O = json.load(open(f'{R}/post.json')); res = []
def chk(n, ok): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {n}')
def step(y, m='B32'):
    if y % 8 == 3: return (9 * y + 5) // 8
    if y % 8 == 7: return (9 * y + 9) // 8 if m == 'B32' else (9 * y - 7) // 8
def rl(y, cap=10**4, m='B32'):
    L = 0
    while L < cap and step(y, m) is not None: y = step(y, m); L += 1
    return L
def fl(y):
    k = 0
    while y % 4 == 3: y = step(y); k += 1
    return k
X = 111209884854704220039493423012636946298849383006247334200693383927547
chk('X relays 78 steps, has 76 octal digits, overrun 2', rl(X) == 78 and (X.bit_length() + 2) // 3 == 76)
yn = X
for _ in range(76): yn = step(yn)
chk('identity on X: overrun = freerun(y_76) = 2', fl(yn) == 2)
chk('negative twin X - 8^79 relays the same 78 steps', rl(X - 8 ** 79) == 78)
chk('B32P y0 = 7: overrun unbounded (10^4 steps)', rl(7, 10**4, 'B32P') == 10**4)
chk('digit-feed identity: 0 failures on random (y0, d)', O['ident_bad'] == 0 and O['ident_n'] > 1000)
chk('all 107 champions reach their last digit and obey overrun = freerun(y_n)', len(O['champs']) == 107 and O['idfail'] == 0)
chk('0 ceiling violations', O['viol'] == 0)
chk('max champion overrun 7', max(r[4] for r in O['champs']) == 7)
h = O['census']['hist']; tot = sum(h)
chk('census below 2^24: 442 seeds reach their last digit; overrun shares within 0.02 of (3/4)4^-k for k <= 2', tot == 442 and all(abs(h[k] / tot - 0.75 * 4 ** -k) < 0.02 for k in range(3)))
chk('exit-born defect: every T vs T = 1 total variation below its sampling floor (24 comparisons)', all(tv < math.sqrt(160 / n) / 2 for R_, T, tv, n in O['E1b']['tvs']) and len(O['E1b']['tvs']) == 24)
chk('exit-born defect is NOT uniform: TV to uniform > 0.5', O['E1b']['unif_tv'] > 0.5)
chk('exit-residue means differ (R=3 ~ 0.09 vs R=4 ~ 0.48)', O['E1b']['means']['1_3'] < 0.1 and O['E1b']['means']['1_4'] > 0.48)
chk('E2: X and twin letters agree before 79 and |D_t(X) - D_t(twin)| <= 14 (8/9)^(79-t)', O['E2']['within'])
chk('E2: the two defects split sign at the exit step 78', [d for t, d in O['E2']['dif'] if t == 78][0] > 3)
p = subprocess.run([sys.executable, '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/postseam418/build418.md'], capture_output=True, text=True)
chk('namescan build418.md: 0 hits', 'NAME SCAN CLEAN' in p.stdout)
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
