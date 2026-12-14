"""Build 341 E2: the full depth-13 node map at L = 72.
Every n falls in one class c mod 2*3^12 = ord_(3^13)(2).  2^n in C3 needs K_c := 2^c mod 3^13 to have digits in {0,1}: 4096 classes.
On a class, 2^n - K_c = 3^13 * (rest), rest with 0/1 digits and weight w - wt(K_c), so by carry-drop
  w >= B(c) := wt(K_c) + min over the 66430 sub-classes t of S3((2^(n_t) - K_c) mod (3^72 - 1))   (n_t >= 5 so the 2-part is 0).
A residue 0 means 'rest may be empty', i.e. 2^n = K_c exactly (a genuine small solution); then B(c) = wt(K_c).
Output: B(c) for all 4096 classes, the histogram, and every class with B(c) <= 38 with its smallest n."""
import sys, os, json, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__)); from lib341 import *
L = 72; M = 3**L - 1; F = factor_3L(L); o, _ = ord2(F); g = 2 * 3**12; C = o // g; P = 3**13
T12 = bytes(S3(r) for r in range(3**12))
def s3(x):
    s = 0
    while x: x, r = divmod(x, 531441); s += T12[r]
    return s
def work(cs):
    st = pow(2, g, M); res = []
    for c, K in cs:
        wk = S3(K); X = pow(2, c + o, M); mn = 10**9; arg = None
        for t in range(C):
            Y = X - K
            if Y < 0: Y += M
            s = 0 if Y == 0 else s3(Y)
            if s < mn: mn, arg = s, t
            X = X * st % M
        res.append((c, K, wk, wk + mn, (c + o + g * arg) % o))
    return res
if __name__ == '__main__':
    t0 = time.time(); nodes = []; x = 1
    for c in range(g):
        if all(d in '01' for d in tern(x, 13)): nodes.append((c, x))
        x = x * 2 % P
    print(f'{len(nodes)} classes mod 2*3^12 with 0/1 low 13 trits', flush=True)
    chunks = [nodes[i::48] for i in range(48)]
    with Pool(3) as p: parts = p.map(work, chunks, chunksize=1)
    res = sorted(r for part in parts for r in part)
    hist = {}
    for r in res: hist[r[3]] = hist.get(r[3], 0) + 1
    R = '/mnt/project-files/cyclotail341/raw/'
    json.dump(dict(L=L, classes=len(res), hist=dict(sorted(hist.items())), rows=[dict(c=r[0], K=r[1], wtK=r[2], B=r[3], n_arg=str(r[4])) for r in res]),
              open(R + 'E2_nodemap72.json', 'w'))
    with open(R + 'E2_nodemap72.txt', 'w') as f:
        f.write(f'classes {len(res)}  seconds {time.time()-t0:.0f}\nhistogram of B(c): {dict(sorted(hist.items()))}\n')
        for r in res:
            if r[3] <= 38: f.write(f'  c = {r[0]}  K = {tern(r[1], 13)} (wt {r[2]})  B = {r[3]}  at n = {r[4]} mod ord72\n')
    print(open(R + 'E2_nodemap72.txt').read()[:3000])
