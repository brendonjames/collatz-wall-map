# Build 601 analysis, part A (proportional tail) and part B (exact two-copy split of the top-state energy).
# Reads borrowweld595/raw/corner_<M>_D37.txt.gz (read-only) and twocopy601/raw/kstep_c.txt (k-step multipliers).
# Exact integers / Fractions in every certificate line; floats only in the printed columns.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B twocopy601/scripts/p601.py -> raw/A.txt A.json B.txt B.json
import os, sys, json, gzip, math
from fractions import Fraction as F
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
x = F(16, 49); SM = 120
T_ = []
def rec(s): T_.append(s); print(s, flush=True)
def flush(name, obj):
    open(os.path.join(RAW, name + '.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(obj, open(os.path.join(RAW, name + '.json'), 'w'), indent=1); T_.clear()
def cfirst(s0, P):
    if P: return 1 if s0 == 1 else 3 * s0 - 3
    return 2 if s0 == 1 else 3 * s0 - 2
def load(M):
    T = {}
    for ln in gzip.open(os.path.join(ROOT, 'borrowweld595', 'raw', f'corner_{M}_D37.txt.gz'), 'rt'):
        p = ln.split()
        if p[0] == 'END': continue
        d, s0, q, S, c = map(int, p[1:]); T.setdefault(d, {}).setdefault(s0, [0] * 8)
        T[d][s0][q] += c * 16 ** S * 49 ** (SM - S)      # exact weight numerator over 49^SM
    return T
def kstep():
    out = {0: {}, 1: {}}
    for ln in open(os.path.join(RAW, 'kstep_c.txt')):
        p = ln.split(); m, k = int(p[1]), int(p[3]); out[m][k] = (F(int(p[7]), 49 ** (3 * k)), F(int(p[12]), 49 ** (3 * k)))
    return out
def energy(v):
    Z = sum(v); return F(8 * sum(a * a for a in v), Z * Z) - 1
def mbound(Mk, M1, k, n):     # upper bound on the weight multiplier of n free steps using k-blocks
    return Mk ** (n // k) * M1 ** (n % k)
def partA(TT, KS):
    OUT = {}
    rec('A. PROPORTIONAL TAIL. x = 16/49. share(s0 | d) = (stratum weight) / Z_d.')
    rec('   Bound (PROVED): stratum weight <= x^c(s0) * Mup(d-1-s0), Z_d >= stratum-1 weight >= x^c(1) * Mlow(d-2),')
    rec('   with Mup / Mlow built from exact k-step block multipliers M_k = max, m_k = min over all (B mod 8^k, 9^s mod 8^k) states.')
    for P, M in ((0, 'B32'), (1, 'B32P')):
        T = TT[M]; ks = KS[P]; res = {}
        M1, m1 = ks[1]
        rec(f'=== {M}')
        for k in sorted(ks):
            Mk, mk = ks[k]
            lM = math.log(Mk) / k; lm = math.log(mk) / k
            th = (lM - lm) / (3 * math.log(1 / x) + lM)
            rec(f'   k = {k}: M_k^(1/k) = {math.exp(lM):.6f}, m_k^(1/k) = {math.exp(lm):.6f}, crossover theta*_k = {th:.5f} (alpha = 1 - theta* = {1 - th:.5f})')
            res[f'k{k}'] = dict(M=str(Mk), m=str(mk), theta=th)
        # exact check of the theorem's bound against the tables, theta = 0.62 (k = 1) and theta = 0.56 (k = 5, B32) / 0.42 (k=5, B32P)
        chk = {}
        for k, th in ((1, F(62, 100)), (5, F(56, 100) if P == 0 else F(42, 100))):
            Mk, mk = ks[k]; ok = True; rows = []
            for d in range(10, 38):
                Z = sum(sum(v) for v in T[d].values())
                cut = (th * d).__floor__()
                share = F(sum(sum(v) for s0, v in T[d].items() if s0 > cut), Z)
                Zlow = x ** cfirst(1, P) * mbound(mk, m1, k, d - 2)
                bnd = sum(x ** cfirst(s0, P) * mbound(Mk, M1, k, d - 1 - s0) for s0 in range(cut + 1, d)) / Zlow
                ok &= share <= bnd; rows.append((d, float(share), float(bnd)))
                # every stratum the cut keeps runs at least d - 1 - cut wave steps
            rec(f'   theorem check k = {k}, theta = {th}: exact share(s0 > floor(theta d)) <= PROVED bound at every d = 10..37: {ok}')
            for d, s, b in rows:
                if d in (12, 20, 28, 37): rec(f'      d = {d}: share = {s:.3e}, bound = {b:.3e}, kept strata run >= {d - 1 - int(float(th) * d)} wave steps')
            chk[f'k{k}'] = dict(theta=str(th), ok=ok)
        res['check'] = chk
        # all-d decay: the bound's rate per unit d (k-block version) for the chosen theta
        for k, th in ((1, 0.62), (5, 0.56 if P == 0 else 0.42)):
            Mk, mk = ks[k]; lM = math.log(Mk) / k; lm = math.log(mk) / k
            rate = th * (3 * math.log(1 / x) + lM) - (lM - lm)
            rec(f'   decay rate of the bound at theta = {th} (k = {k}): exp(-{rate:.5f} d) times a constant')
        # bulk energies under the proportional cut
        rec('   max E(s0 | d) over kept strata s0 <= floor(theta* d) (theta* = k = 5 crossover), exact tables:')
        thk = res['k5']['theta']; mx = {}
        for d in range(10, 38):
            Z = sum(sum(v) for v in T[d].values())
            E = {s0: energy(v) for s0, v in T[d].items() if s0 <= int(thk * d) and sum(v)}
            a = max(E, key=E.get); mx[d] = (a, str(E[a]))
            if d % 3 == 1 or d >= 35: rec(f'      d = {d}: cut s0 <= {int(thk * d)}, max E = {float(E[a]):.4f} at s0 = {a}; E(s0=1) = {float(E[1]):.3e}')
        res['bulkmax'] = mx
        OUT[M] = res
    flush('A', OUT)
def partB(TT):
    OUT = {}
    rec('B. TWO-COPY SPLIT (exact identity): E_d = sum_s share_s^2 E(s) + 2 sum_(s<t) share_s share_t X(s,t),  X(s,t) = 8 <P_s - U, P_t - U>.')
    for M in ('B32', 'B32P'):
        T = TT[M]; res = {}; okid = True
        rec(f'=== {M}:   d   E_d   self = sum share^2 E   cross total   cross(1,2) term   X(1,2)   corr(1,2) = X/sqrt(E1 E2)')
        for d in range(4, 38):
            Z = sum(sum(v) for v in T[d].values())
            P = {s: [F(a, sum(v)) for a in v] for s, v in T[d].items() if sum(v)}
            sh = {s: F(sum(T[d][s]), Z) for s in P}
            Ef = energy([sum(T[d][s][q] for s in T[d]) for q in range(8)])
            Es = {s: 8 * sum((p - F(1, 8)) ** 2 for p in P[s]) for s in P}
            self_ = sum(sh[s] ** 2 * Es[s] for s in P)
            ss = sorted(P); cross = F(0); X12 = None
            for i, s in enumerate(ss):
                for t in ss[i + 1:]:
                    X = 8 * sum((P[s][q] - F(1, 8)) * (P[t][q] - F(1, 8)) for q in range(8))
                    cross += 2 * sh[s] * sh[t] * X
                    if (s, t) == (1, 2): X12 = X
            okid &= (self_ + cross == Ef)
            c12 = 2 * sh[1] * sh[2] * X12 if X12 is not None else F(0)
            corr = float(X12) / math.sqrt(float(Es[1]) * float(Es[2])) if X12 is not None and Es[1] and Es[2] else float('nan')
            res[d] = dict(E=str(Ef), self=str(self_), cross=str(cross), cross12=str(c12), X12=str(X12), corr12=corr)
            if d % 3 == 1 or d >= 34:
                rec(f'      {d:2d}  {float(Ef):.3e}  {float(self_):.3e}  {float(cross):+.3e}  {float(c12):+.3e}  {float(X12) if X12 is not None else 0:+.3e}  {corr:+.3f}')
        rec(f'   identity self + cross = E_d exact at every d = 4..37: {okid}')
        rec('   triangle bound (PROVED: sqrt(E_d/8) is the length of sum_s share_s (P_s - U)): sqrt(E_d) <= sum_s share_s sqrt(E(s)) <= sqrt(convex bound)')
        okt = True
        for d in range(4, 38):
            Z = sum(sum(v) for v in T[d].values()); shs = {s: sum(v) / Z for s, v in T[d].items() if sum(v)}
            Es = {s: float(energy(T[d][s])) for s in shs}
            tri = sum(float(shs[s]) * math.sqrt(max(0.0, Es[s])) for s in shs) ** 2
            cvx = sum(float(shs[s]) * Es[s] for s in shs); Ef = float(F(res[d]['E']))
            okt &= Ef <= tri * (1 + 1e-12) and tri <= cvx * (1 + 1e-12)
            res[d]['triangle'] = tri; res[d]['convex'] = cvx
            if d in (16, 24, 32, 36, 37): rec(f'      d = {d}: E_d = {Ef:.3e}, triangle bound = {tri:.3e}, convex bound = {cvx:.3e}, ratio convex/triangle = {cvx / tri:.2f}')
        rec(f'   E_d <= triangle bound <= convex bound at every d = 4..37: {okt}')
        res['identity'] = okid; OUT[M] = res
    flush('B', OUT)
def partC():
    OUT = {}
    rec('C. TWO-COPY AUDIT of the (1, 2) cross term (twocopy601.c, long double weights, MEASURED; exact totals checked in the verifier).')
    rec('   X(1,2 | d) = agree + sum_(s*=3..d-1) cross(s*), where s* is the first step at which the two copies read different switch bits.')
    rec('   cancel = |X| / (|agree| + sum |cross(s*)|) (1 = no cancellation, small = heavy cancellation).')
    for M in ('B32', 'B32P'):
        res = {}
        rec(f'=== {M}:  d   X(1,2)     agree      first third  middle third  last third   cancel   pairs mass reading identical bits (agree weight)')
        for ln in open(os.path.join(RAW, f'twocopy_{M}_D34.txt')):
            p = ln.split()
            if p[0] != 'D': continue
            d = int(p[1]); X = float(p[3]); ag = float(p[5]); cr = [float(v) for v in p[6:]]
            n = len(cr); a, b = n // 3, 2 * n // 3
            t1, t2, t3 = sum(cr[:a]), sum(cr[a:b]), sum(cr[b:])
            tot = abs(ag) + sum(abs(c) for c in cr); cancel = abs(X) / tot if tot else 0.0
            res[d] = dict(X=X, agree=ag, first=t1, middle=t2, last=t3, cancel=cancel)
            if d >= 8 and (d % 4 == 0 or d >= 31):
                rec(f'      {d:2d}  {X:+.3e}  {ag:+.2e}  {t1:+.3e}   {t2:+.3e}    {t3:+.3e}   {cancel:.3f}')
        OUT[M] = res
    flush('C', OUT)
if __name__ == '__main__':
    TT = {M: load(M) for M in ('B32', 'B32P')}
    partA(TT, kstep()); partB(TT); partC()
