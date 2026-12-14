"""Build 339 E1: prune the mu-list for level n from the level-(n-a) per-mu dump.
f_{n,mu} <= T_a * f_{n-a, mu mod 3^(n-a)} (PROVED pointwise), so mu survives only if dump(mu mod 3^(n-a)) * T_a >= t_att,
where t_att is a value of f_n actually attained (exact float evaluation at mu = 2, theta = -1/2, times (1 - 1e-9)).
usage: prune339.py n a T_a_upper dumpfile outfile"""
import sys, math, itertools
n, a = int(sys.argv[1]), int(sys.argv[2]); Ta = float(sys.argv[3]); dump, out = sys.argv[4], sys.argv[5]
M = 3**n; Mp = 3**(n - a)
def f(n, mu, th):
    s = 0.0
    for e in itertools.product((0, 1), repeat=n):
        A = sum(x * 3**i for i, x in enumerate(e)); x = th - mu * A; p = 1.0
        for t in range(1, n + 1): p *= abs(2 * math.cos(math.pi * x / 3**t))
        s += p
    return s
t_att = f(n, 2, -0.5) * (1 - 1e-9)
cls = {}
for line in open(dump):
    mu, b = line.split(); cls[int(mu)] = float(b); cls[Mp - int(mu)] = float(b)
surv = [mu for mu in range(1, M // 2 + 1) if mu % 3 and cls[mu % Mp] * Ta >= t_att]
open(out, 'w').write('\n'.join(map(str, surv)) + '\n')
print(f'n={n} a={a} T_a<={Ta} attained f_n(mu=2,theta=-1/2)={t_att:.6f} -> threshold on level-{n-a} class bound {t_att/Ta:.4f}; '
      f'classes surviving {sum(1 for m in cls if m <= Mp//2 and cls[m]*Ta >= t_att)}; mu survivors mod 3^{n}: {len(surv)} {surv[:12]}')
