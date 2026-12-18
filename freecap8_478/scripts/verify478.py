# Build 478 verifier. Writes raw/verify.txt.  python3 -I -B scripts/verify478.py
import os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'ana.json')))
fs = {int(a): int(b) for a, b in (l.split() for l in open(os.path.join(RAW, 'incumbents_frontslice370.txt')))}
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def survives(y0, m, e3=5, e7=9):
    y = y0
    for d in range(m):
        if y % 8 not in (3, 7): return False
        y = step(y, e3, e7)
    return True
# 1. independent Python budget tree for small W (premax / postmax), B32 and the lethal control B32P
def budget_tree(W, e3=5, e7=9, DCAP=200):
    best = {'pre': 0, 'post': 0, 'hitcap': False}
    def rec(d, S, z, run):
        if d >= DCAP: best['hitcap'] = True; return
        c = (3 - (z & 3)) & 3; any_ = False
        for t in (c, c + 4):
            cost = bin(t).count('1')
            if S + cost > W: continue
            any_ = True; z2 = step(z + t * 9**d, e3, e7)
            if t == 0: rec(d + 1, S, z2, run + 1)
            else:
                if run > best['pre']: best['pre'] = run
                rec(d + 1, S + cost, z2, 0)
        if not any_ and run > best['post']: best['post'] = run
    rec(0, 0, 0, 0); return best
caps = {c['W']: c for c in A['caps']}
ok = all(budget_tree(W)['pre'] == caps[W]['premax'] and budget_tree(W)['post'] == caps[W]['postmax'] for W in (8, 10, 12, 14, 16, 18))
chk('independent Python budget trees W = 8..18 reproduce premax and postmax exactly', ok)
ctl = budget_tree(6, 5, -7, DCAP=60)
chk(f'lethal control B32P (budget 6): the tree is infinite (hits the depth-60 guard) and pre-seam zero runs reach {ctl["pre"]} (unbounded: sit on ghost 7, pay 1 later)', ctl['hitcap'] and ctl['pre'] >= 50)
# 2. size cap
ks = {int(k): v for k, v in A['ksize'].items()}
viol = sum(1 for c in A['caps'] for d, v in enumerate(c['bydepth']) if d in ks and v > ks[d])
chk(f'every exhaustive by-start-depth cap respects the PROVED size cap k_size(d) ({viol} violations)', viol == 0)
chk('size cap values: k_size(2) = 3, k_size(5) = 8, k_size(10) = 15 (from 447 m_k and z_d + 9 <= (9/8)^d (8^d + 8))', ks[2] == 3 and ks[5] == 8 and ks[10] == 15)
# 3. the budget caps grow like W/3 (counting law) and exceed 8 from W = 30
pm = {c['W']: c['premax'] for c in A['caps']}
chk(f'premax(W) <= 8 for W <= 28, > 8 from W = 30 (W=30: {pm[30]}, W=46: {pm.get(46)})', all(pm[W] <= 8 for W in pm if W <= 28) and all(pm[W] > 8 for W in pm if W >= 30))
chk('premax(W)/W within [0.30, 0.37] for every W >= 30', all(0.30 <= pm[W] / W <= 0.37 for W in pm if W >= 30))
# 4. all minimum-weight survivors
al = A['allsat']; ms = sorted(a['m'] for a in al)
chk(f'all-survivor scan covers m = 35..{max(ms)} at budget tau_m* (frontslice370 values)', ms == list(range(35, max(ms) + 1)) and all(a['K'] == fs[a['m']] for a in al))
chk('every scanned m has >= 1 survivor at budget tau_m*', all(a['nsol'] >= 1 for a in al))
mx = max(a['premax'] for a in al)
chk(f'longest pre-seam zero run over ALL minimum-weight survivors, m = 35..{max(ms)}, is exactly 10 (m = 58, 59): the 449 bar of 8 was witness-specific', mx == 10 and sorted(a['m'] for a in al if a['premax'] == 10) == [58, 59])
chk('and it stays far below the weight-budget cap premax(tau_m*) for every m >= 45', all(a['premax'] < pm.get(min(a['K'], 46), 99) for a in al if a['m'] >= 45))
ok = 0
for a in al:
    y0 = sum(t * 8**d for d, t in enumerate(a['digits']))
    ok += y0 > 0 and bin(y0).count('1') == a['K'] and survives(y0, a['m'])
chk(f'the argmax survivor of every m re-runs as a positive integer of weight tau_m* surviving m steps ({ok}/{len(al)})', ok == len(al))
# 5. E1 certificates
ce = A['cert']
if ce:
    chk('every E1 run returned its expected verdict (UNSAT at tau-1, SAT at tau)', all(c['ok'] == 'OK' for c in ce))
    good = 0; nsat = 0
    for c in ce:
        if c['found'] == 'yes':
            nsat += 1; y0 = sum(t * 8**d for d, t in enumerate(c['digits']))
            good += y0 > 0 and bin(y0).count('1') == c['K'] and survives(y0, c['m'])
    chk(f'every E1 SAT witness re-runs exactly ({good}/{nsat})', good == nsat)
    unsat = {c['m']: c['K'] for c in ce if c['want'] == 'UNSAT' and c['ok'] == 'OK'}
    sat = {c['m']: c['K'] for c in ce if c['want'] == 'SAT' and c['ok'] == 'OK'}
    cert = []
    for m in range(79, 89):
        lo = max([K + 1 for mm, K in unsat.items() if mm <= m] + [0]); hi = min([K for mm, K in sat.items() if mm >= m] + [999])
        if lo == hi: cert.append((m, lo))
    agree = all(fs[m] == v for m, v in cert if m in fs)
    chk(f'E1 certifies tau_m* for m in {[m for m, v in cert]} (monotone bracketing) and agrees with frontslice370 on all of them', agree and len(cert) >= 1)
    json.dump(cert, open(os.path.join(RAW, 'E1_certified.json'), 'w'))
L.append(f'\nverify478: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
