"""Build 369 P0.1: defect table.  From a tsup dump (rigorous per-mu upper bounds T_n(mu), sup over theta), group units mu mod 3^n
by their ridge depth d(mu) = v_3(mu^2 - 4) capped at n (= max of v_3(mu - 2), v_3(mu + 2)), and report max_{depth = d} T_n(mu),
its n-th root and its ratio to the ridge value T_n(2).  usage: p0_defect369.py n dumpfile"""
import sys, math
n = int(sys.argv[1]); M = 3**n
T = {}
for line in open(sys.argv[2]):
    mu, b = line.split(); mu = int(mu); T[mu] = float(b); T[M - mu] = float(b)
def v3(x):
    if x % M == 0: return n
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v
best = {}
for mu, b in T.items():
    d = min(n, v3(mu * mu - 4))
    if b > best.get(d, (0, 0))[0]: best[d] = (b, mu)
ridge = best[n][0]
print(f'n = {n}: ridge T_n(+-2) = {ridge:.4f} (rate {ridge**(1/n):.6f}, per trit {math.sqrt(ridge**(1/n)/4):.7f})')
print(' depth d | #mu (both signs) | max T_n(mu) at depth d | argmu | ratio to ridge | T^(1/n) | per-trit sqrt(T^(1/n)/4)')
cnt = {}
for mu in T: d = min(n, v3(mu * mu - 4)); cnt[d] = cnt.get(d, 0) + 1
for d in sorted(best):
    b, mu = best[d]
    print(f'  {d:2d}     | {cnt[d]:6d}           | {b:14.4f}         | {mu:6d} | {b/ridge:.5f}        | {b**(1/n):.6f} | {math.sqrt(b**(1/n)/4):.7f}')
