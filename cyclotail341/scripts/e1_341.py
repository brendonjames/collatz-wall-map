"""Build 341 E1: tail candidate tables.  For a modulus M = 3^L - 1 = 2^a * M_odd and a 3-adic depth k (2*3^k | n):
the classes of n mod ord_(M_odd)(2) hit by n = 0 mod 2*3^k are the multiples of g_k = gcd(ord, 2*3^k); for n >= a the 2-part of
2^n mod M is 0.  So the candidates are X_t = 2^(ord + g_k t) mod M, t = 0 .. ord/g_k - 1 (all n >= a).
W(L, k) = min_t S3(X_t).  Carry-drop (P0.1): a counterexample 2^n in C3 with 2*3^k | n has wt3(2^n) >= W(L, k), with equal parity.
usage: e1_341.py L [k ...]   (k defaults to v3(ord); prints the minimum, the count at each S3, and the argmin rows)"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(__file__)); from lib341 import *
L = int(sys.argv[1]); F = factor_3L(L); o, per = ord2(F); M = 3**L - 1
ks = [int(x) for x in sys.argv[2:]] or [v3(o)]
R = '/mnt/project-files/cyclotail341/raw/'
for k in ks:
    g = gcd(o, 2 * 3**k); C = o // g
    t0 = time.time(); X = pow(2, o, M); step = pow(2, g, M)
    hist = {}; best = []; mn = 10**9
    for t in range(C):
        s = S3fast(X, L); hist[s] = hist.get(s, 0) + 1
        if s < mn: mn = s; best = [(t, X)]
        elif s == mn and len(best) < 20: best.append((t, X))
        X = X * step % M
    res = dict(L=L, k=k, ord=o, g=g, count=C, W=mn, hist=dict(sorted(hist.items())), seconds=round(time.time() - t0, 1),
               argmin=[dict(t=t, n_class=f'{o + g*t} mod {o}', X=str(x), tern=tern(x, L)) for t, x in best])
    print(json.dumps({kk: v for kk, v in res.items() if kk != 'argmin'}), flush=True)
    for b in res['argmin'][:6]: print('   ', b['n_class'], b['tern'], 'S3 =', mn)
    json.dump(res, open(R + f'E1_L{L}_k{k}.json', 'w'), indent=1)
