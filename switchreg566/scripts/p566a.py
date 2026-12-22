# Build 566 Stage A (exact): the low-column switch register in closed form, the borrow states r_k as functions of the last k switches,
# their exact laws (uniform switches, and the exact rho^2-weighted law over every corner to depth DMAX), and the B32 / B32P contrast.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B switchreg566/scripts/p566a.py      -> raw/A.txt, raw/A.json
import os, json, itertools
from fractions import Fraction as F
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def d9(n, L):
    o = []
    for _ in range(L): o.append(n % 9); n //= 9
    return o
def one(B, s, e, P=False):
    if P: Q = (3*e - B) % 8; return Q, (9*B - 3*e + 9**s * Q)//8
    Q = (-B - e) % 8; return Q, (9*B + e + 9**s * Q)//8
def trans(bits, P=False):           # bits[i] = switch used at step s = i + 1; returns carries B_1..B_d and digits Q_1..Q_(d-1)
    B = 0; Bs = [0]; Qs = []
    for s, e in enumerate(bits, 1):
        Q, B = one(B, s, e, P); Qs.append(Q); Bs.append(B)
    return Bs, Qs
inv8 = lambda k: pow(8, -1, 9**k)
def reg(window, k, c=1):
    """closed form: sum_(t=1..k) c * e_(lag t) 9^(t-1) 8^(-t) mod 9^k; window[t-1] = switch at lag t (the switch used t steps before the last one)."""
    return sum(c * window[t - 1] * 9**(t - 1) * pow(inv8(k), t, 9**k) for t in range(1, k + 1)) % 9**k

rec('A1 LOW-COLUMN SWITCH REGISTER, CLOSED FORM (PROVED).')
rec('   Transducer (Build 562/563): Q_s = (-B_s - e_s) mod 8, 8 B_(s+1) = 9 B_s + e_s + 9^s Q_s, B_1 = 0 (e_s = switch used at step s).')
rec('   For s >= k the term 9^s Q_s vanishes mod 9^k, so B_(s+1) = 8^-1 (9 B_s + e_s) mod 9^k, and B_s is only needed mod 9^(k-1). Unrolling k times:')
rec('     B_(s+1) mod 9^k = sum_(t=1..k) e_(s+1-t) 9^(t-1) 8^(-t) mod 9^k        (valid once s >= k)')
rec('   It is the truncation of the 9-adic series  beta_9(e) = sum_(t>=1) e_(s+1-t) 9^(t-1) / 8^t, the unique 9-adic orbit of 8B\' = 9B + e driven by the switch')
rec('   word from the infinite past. Mirror of the real place, theta = (1/9) sum e (8/9)^t, which is the same recursion driven from the infinite future.')
rec('   Digit form: 8^-t = (-1)^t (1 - 9)^-t = (-1)^t sum_n C(n+t-1, t-1) 9^n, so before carry normalisation the coefficient of 9^j is')
rec('     u_j = sum_(t=1..j+1) (-1)^t C(j, t-1) e_(lag t)       (a signed binomial transform of the recent switches),')
rec('   and the base-9 digits are those of V = sum_j u_j 9^j mod 9^k.')
bad = {'closed': 0, 'binom': 0}; n = 0
for d in range(2, 15):
    for mask in range(2**(d - 1)):
        bits = [(mask >> i) & 1 for i in range(d - 1)]; Bs, _ = trans(bits)
        s = d - 1                                   # B_d = B_(s+1)
        for k in range(1, 7):
            if s < k: break
            win = [bits[s - t] for t in range(1, k + 1)]          # bits[s-1] = e_s is lag 1
            v = reg(win, k); n += 1
            if v != Bs[d - 1] % 9**k: bad['closed'] += 1
            V = sum(sum((-1)**t * comb(j, t - 1) * win[t - 1] for t in range(1, j + 2)) * 9**j for j in range(k)) % 9**k
            if V != v: bad['binom'] += 1
rec(f'   checked every mask, d = 2..14, k = 1..6 (closed form and binomial digit form against the transducer): {n} cases, failures {bad}')
OUT['A1'] = dict(n=n, bad=bad)
# single-switch impulses: 9^(t-1) 8^-t, digits
imp = {t: d9(9**(t - 1) * pow(8, -t, 9**8) % 9**8, 8) for t in range(1, 7)}
rec('   Impulse responses (one switch at lag t, all others 0), base-9 digits b_0..b_7 (low first):')
for t, v in imp.items(): rec(f'     lag {t}: {v}')
rec('   Lag 1 is 8^-1 = (8, 7, 7, 7, ...)_9: the first-switch register (7, ..., 7, 8)_9 of 563 is exactly the inverse of 8 read 9-adically.')
OUT['A1']['impulse'] = imp

rec('')
rec('A2 THE GHOST FIXED POINTS SIT IN THE REGISTER (PROVED).')
rec('   Constant windows: all-zero gives 0; all-ones gives sum 9^(t-1)/8^t = (1/8)/(1 - 9/8) = -1 9-adically, so B = -1 mod 9^k = (8, 8, ..., 8)_9.')
rec('   In the W-chart (y = 4W - 5) W = 0 is y = -5 and W = -1 is y = -9: the two negative fixed points of B32. B32P: 8B\' = 9B - 3e + 9^s Q, the register is')
rec('   sum -3 e 9^(t-1)/8^t, and the all-ones window gives -3 * (-1) = 3 = (3, 0, 0, ...)_9, which is W = 3, y = 7: B32P\'s POSITIVE ghost fixed point.')
rec('   So a run of k ones writes the machine\'s own ghost into the bottom k columns. On B32 that ghost is negative (8888..., a full-width all-8 block that the')
rec('   borrow wave has to cross); on B32P it is the positive integer 3, a single nonzero column with 0s above it: the frozen one-column register of 563.')
okg = True
for k in range(1, 9):
    okg &= reg([1]*k, k) == 9**k - 1 and reg([0]*k, k) == 0 and reg([1]*k, k, c=-3) == 3
    okg &= d9(reg([1]*k, k), k) == [8]*k and d9(reg([1]*k, k, c=-3), k) == [3] + [0]*(k - 1)
for d in range(3, 30):
    Bs, _ = trans([1]*(d - 1), P=True); okg &= Bs[-1] == 3
    Bs, _ = trans([1]*(d - 1)); s = d - 1; okg &= all(Bs[-1] % 9**k == 9**k - 1 for k in range(1, s + 1))
rec(f'   checked: closed form k = 1..8, B32 all-ones carry = -1 mod 9^k for every k <= s and B32P all-ones carry = 3, depths 3..29: {okg}')
rec(f'   W-chart fixed points: B32 W = 0 (e = 0): {9*0 // 8 == 0}; W = -1 (e = 1): {(9*-1 + 1)//8 == -1}; B32P W = 3 (e = 1): {(9*3 - 3)//8 == 3}')
OUT['A2'] = okg

rec('')
rec('A3 THE BORROW STATES r_k OF THE LAST STEP ARE FUNCTIONS OF THE LAST k SWITCHES (PROVED), EXACT TABLES k = 1..6.')
rec('   The step writing B_(s+1) runs r_0 = 0, r_(j+1) = (r_j - d_j) mod 8 over the input digits (d_0, d_1, ...) = (e_s, b_0(B_s), b_1(B_s), ...).')
rec('   So r_k = -(e_s + b_0 + ... + b_(k-2)) mod 8 = -(e_s + (B_s mod 9^(k-1))) mod 8 (9 = 1 mod 8), and by A1 B_s mod 9^(k-1) is the register of the')
rec('   k-1 switches before e_s. Hence r_k = R_k(e_s, e_(s-1), ..., e_(s-k+1)), valid once s - 1 >= k - 1. r_1 = -e_s; r_2 = -(e_s + 8 e_(s-1)) = r_1 (563).')
Rk = {}
for k in range(1, 7):
    tab = {}
    for w in itertools.product((0, 1), repeat=k):        # w[0] = e_s (lag 0), w[1] = e_(s-1) (lag 1), ...
        low = reg(list(w[1:]), k - 1) if k > 1 else 0
        tab[w] = (-(w[0] + low)) % 8
    Rk[k] = tab
badR = 0; nR = 0
for d in range(3, 15):
    for mask in range(2**(d - 1)):
        bits = [(mask >> i) & 1 for i in range(d - 1)]; Bs, Qs = trans(bits); s = d - 1
        Bp = Bs[s - 1]; e = bits[s - 1]; dg = [e] + d9(Bp, s - 1); r = 0; rs = []
        for j in range(s): r = (r - dg[j]) % 8; rs.append(r)
        for k in range(1, 7):
            if k > s: break
            w = tuple(bits[s - 1 - i] for i in range(k)); nR += 1
            if Rk[k][w] != rs[k - 1]: badR += 1
rec(f'   checked against the borrow wave of the last step of every mask, d = 3..14: {nR} cases, failures {badR}')
OUT['A3'] = dict(n=nR, bad=badR, tables={k: {''.join(map(str, w)): v for w, v in t.items()} for k, t in Rk.items()})
for k in range(1, 7):
    cnt = [0]*8
    for v in Rk[k].values(): cnt[v] += 1
    rec(f'   k = {k}: R_k over the 2^{k} windows (uniform switches): counts by r = 0..7 {cnt}; E_k(uniform) = 8 sum P^2 - 1 = {F(8*sum(c*c for c in cnt), 4**k) - 1}')
    OUT.setdefault('uniformE', {})[k] = str(F(8*sum(c*c for c in cnt), 4**k) - 1)

rec('   Complement symmetry (PROVED): flipping every switch maps the register v to (9^(k-1) - 1) - v, = -v mod 8, so r_k(1 - w) = 7 - r_k(w): every table is a palindrome.')
okc = all(Rk[k][tuple(1 - b for b in w)] == 7 - v for k in Rk for w, v in Rk[k].items())
rec(f'   checked k = 1..6: {okc}')
rec('   Uniform-switch energies E_k = 8 sum P^2 - 1 (exact), k = 1..14 (2^k windows each):')
UE = {}
for k in range(1, 15):
    cnt = [0]*8
    for mm in range(2**k):
        w = [(mm >> i) & 1 for i in range(k)]
        cnt[(-(w[0] + (reg(w[1:], k - 1) if k > 1 else 0))) % 8] += 1
    UE[k] = F(8*sum(c*c for c in cnt), 4**k) - 1
    okc &= all(cnt[r] == cnt[7 - r] for r in range(8))
rec('     ' + ', '.join(f'E_{k} = {UE[k]}' for k in UE))
rec('   Exact law for k = 3..5: E_k = (3/2) * 4^-(k-3) (column 3 halves E_2 = 3, columns 4 and 5 each divide the energy by exactly 4); from k = 6 on the ratio is no longer 4')
rec('   (E_6 = 5/128 instead of 3/128, E_7 = 17/512, a spike E_10 = 687/32768, then E_14 = 17/4194304), so the clean 1/4 law is a low-column fact, not a theorem for all k.')
OUT['A3']['complement'] = okc; OUT['A3']['uniformE'] = {k: str(v) for k, v in UE.items()}
rec('')
rec('A4 EXACT rho^2-WEIGHTED LAW OF r_k (k = 1..6), EVERY CORNER TO DEPTH DMAX, x = 16/49 (exact Fractions).')
rec('   Corner weight as in 563: first switch at s0 costs c(s0) = 2 (s0 = 1) or 3 s0 - 2, then each later digit adds pop(Q_s). Only nonzero corners.')
x = F(16, 49); DMAX = 20
# DFS over switch words, tracking B, the exponent S, and the last 6 switches; accumulate counts[d][k][r][S]
acc = {d: {k: [dict() for _ in range(8)] for k in range(1, 7)} for d in range(2, DMAX + 1)}
def dfs(s, B, had, S, hist):
    if s == DMAX: return
    for e in (0, 1):
        Q, Bn = one(B, s, e)
        nh = had or e
        nS = S + pop(Q) if had else ((2 if s == 1 else 3*s - 2) if e else 0)
        h2 = (e,) + hist[:5]
        d = s + 1
        if nh:
            for k in range(1, 7):
                if k > s: break
                r = Rk[k][h2[:k]] if len(h2) >= k else None
                dd = acc[d][k][r]; dd[nS] = dd.get(nS, 0) + 1
        dfs(d, Bn, nh, nS, h2)
dfs(1, 0, False, 0, ())
law = {}
for d in range(8, DMAX + 1, 2):
    law[d] = {}
    for k in range(1, 7):
        ws = [sum(c * x**S for S, c in acc[d][k][r].items()) for r in range(8)]; Z = sum(ws)
        P = [w / Z for w in ws]; E = 8*sum(p*p for p in P) - 1
        law[d][k] = dict(P=[str(p) for p in P], E=str(E), Ef=float(E))
for k in range(1, 7):
    rec(f'   k = {k}: E_k(d) for d = ' + ', '.join(f'{d}: {law[d][k]["Ef"]:.4f}' for d in sorted(law)))
OUT['A4'] = dict(DMAX=DMAX, law={d: {k: v for k, v in law[d].items()} for d in law})
# weighted law of the last-k switch window vs the product of its marginals: is the window close to i.i.d.?
rec('   Window marginal: rho^2-weighted P(e_s = 1) at d = ' + ', '.join(f'{d}: {float(sum(F(c) * x**S for r in (7,) for S, c in acc[d][1][r].items()) / sum(sum(F(c)*x**S for S, c in acc[d][1][rr].items()) for rr in range(8))):.4f}' for d in sorted(law)))
rec('   (r_1 = 7 exactly when e_s = 1.) The bottom two columns therefore carry one switch bit with weighted bias p_d; E_1 = E_2 = 8(p^2 + (1-p)^2) - 1 = 3 + 16 (p - 1/2)^2.')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
