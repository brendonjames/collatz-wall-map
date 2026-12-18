"""Build 490 P0 numeric companion: brute-force check of the hand-proved largest-gap formula
max gap = delta_(k-1) - (r-1) delta_k for N = r q_k + q_(k-1) + s, and of the three-length set.
alpha is an exact rational stand-in P/Q (a deep cut-off of a chosen expansion); every N tested is below q_(last-2),
so the stand-in shares the expansion that the formula reads.  Points i*P mod Q are integers: all gaps are exact.
usage: python3 -I -B gap490.py OUT"""
import sys, math
from fractions import Fraction as F

def cf(x, depth):
    a = []
    for _ in range(depth):
        t = math.floor(x); a.append(t); x = x - t
        if x == 0: break
        x = 1 / x
    return a

def convergents(a):
    p = [1, a[0]]; q = [0, 1]
    for t in a[1:]:
        p.append(t*p[-1]+p[-2]); q.append(t*q[-1]+q[-2])
    return p[1:], q[1:]          # p_k/q_k for k = 0..

def gaps(alpha, N):
    P, Q = alpha.numerator, alpha.denominator
    pts = sorted((i*P) % Q for i in range(N))
    g = [pts[i+1]-pts[i] for i in range(N-1)] + [Q - pts[-1] + pts[0]]
    return [F(x, Q) for x in g]

def predict(alpha, a, q, N):
    # delta_k = |q_k alpha - p_k| ; find k with q_k + q_{k-1} <= N < q_{k+1} + q_k, then r, s
    p_, q_ = convergents(a)
    d = [abs(q_[i]*alpha - p_[i]) for i in range(len(q_))]
    for k in range(1, len(q_)-1):
        if q_[k] + q_[k-1] <= N < q_[k+1] + q_[k]:
            r = (N - q_[k-1]) // q_[k]
            s = N - r*q_[k] - q_[k-1]
            if r > a[k+1]: r = a[k+1]; s = N - r*q_[k] - q_[k-1]
            big = d[k-1] - (r-1)*d[k]
            mid = d[k-1] - r*d[k]
            return big, {d[k], mid, big} - {0}, (k, r, s)
    return None

def run(out):
    tests = 0; fails = 0; lines = []
    # exact stand-ins: deep convergents of chosen expansions (patterns give known irrationals; random ones give generic alpha)
    import random
    random.seed(490)
    exps = {"[0;2,2,2,...]": [0]+[2]*40, "[0;1,1,1,...]": [0]+[1]*60, "[0;1,2,1,2,...]": [0]+[1,2]*25,
            "[0;1,1,1,2,2,...] (log2 3 - 1)": [0,1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5,7,1,1,4,8,1,11,1,20,2],
            "[0;7,15,1,292,...]": [0,7,15,1,292,1,1,1,2,1,3,1,14,2,1,1,2,2,2,2]}
    for t in range(6):
        exps[f"random{t}"] = [0] + [random.randint(1, 9) for _ in range(30)]
    for nm, a in exps.items():
        p_, q_ = convergents(a)
        alpha = F(p_[-1], q_[-1])
        Nmax = min(1500, q_[-3])
        for N in range(3, Nmax):
            pr = predict(alpha, a, q_, N)
            if pr is None: continue
            big, lens, (k, r, s) = pr
            g = gaps(alpha, N)
            ok = (max(g) == big) and (set(g) <= lens)
            tests += 1
            if not ok:
                fails += 1
                if fails < 10: lines.append(f"FAIL {nm} N={N} k={k} r={r} s={s} max={max(g)} pred={big}")
        lines.append(f"{nm}: N = 3..{Nmax-1} checked")
    # lethal control: the off-by-one formula delta_{k-1} - r*delta_k as the LARGEST gap must fail somewhere
    a = exps["[0;1,2,1,2,...]"]; p_, q_ = convergents(a); alpha = F(p_[-1], q_[-1]); bad = 0
    for N in range(3, 500):
        pr = predict(alpha, a, q_, N)
        if pr is None: continue
        big, lens, (k, r, s) = pr
        if max(gaps(alpha, N)) != big - abs(q_[k]*alpha - p_[k]): bad += 1
    lines.append(f"lethal control (wrong formula delta_(k-1) - r*delta_k as the largest gap): {bad} mismatches (must be > 0)")
    lines.append(f"TOTAL {tests} (alpha, N) cases, {fails} failures of 'max gap = delta_(k-1) - (r-1) delta_k' and 'all gaps in the three-length set'")
    open(out, "w").write("\n".join(lines) + "\n"); print("\n".join(lines[-3:]))
    return fails == 0 and bad > 0
if __name__ == "__main__":
    sys.exit(0 if run(sys.argv[1]) else 1)
