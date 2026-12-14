"""Build 406 E1 (top grouping): Sum_g |H_t(g)|^2 >= 2^(r+j) * lam(j, r),  lam(j, r) = min over units mu' mod 3^r of lambda_min(C_mu'),
C_mu'(y, y') = prod_{i<r} cos(pi mu' (y - y') 3^i / 3^r),  y, y' in D_j.
Reason (PROVED, build406.md): top groups are B0 = y + 3^j b (b in D_r labels the group).  Sum_g |H|^2 = psi^H Gram psi with psi unimodular on D_j and
Gram(y, y') = sum_{b in D_r} e(mu'(y - y') b / 3^r) = prod_{i<r} (1 + e(x_i)), x_i = mu'(y-y')3^i/3^r, and (1 + e(x))/2 = e(x/2) cos(pi x); the phases
e(sum_i x_i / 2) are linear in y - y', i.e. a diagonal unitary conjugation, so Gram = 2^r U C U^H and Sum_g |H|^2 >= 2^r lambda_min(C) |psi|^2 = 2^(r+j) lambda_min(C).
j = 1: C = [[1, c], [c, 1]], |c| <= |cos(pi mu'/3)| = 1/2 (top factor i = r-1), so lam >= 1/2 (PROVED).
For comparison, low grouping: Sum_g |H|^2 = 2^(r-j) Q >= 2^(r+j) * Qmin_j / 4^j."""
import numpy as np, json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
QMIN = {1: 2.0, 2: 4.91114312, 3: 11.00937829, 4: 25.70524871}
def Dset(n): return np.array([sum(3**i for i in range(n) if m >> i & 1) for m in range(1 << n)])
out = open(R + 'E1_top_lambda.txt', 'w')
def say(s): print(s, flush=True); out.write(s + '\n')
res = {}
say('j  r   min_mu lambda_min(C)   argmin mu\'   mean   | low grouping Qmin_j/4^j')
for j in (1, 2, 3, 4):
    Y = Dset(j); d = Y[:, None] - Y[None, :]
    for r in range(j, 14 - j):
        mus = np.array([m for m in range(1, 3**r) if m % 3]); best = (9.0, None); acc = []
        for ch in range(0, len(mus), 20000):
            mu = mus[ch:ch + 20000]
            C = np.ones((len(mu),) + d.shape)
            for i in range(r):
                C *= np.cos(np.pi * ((mu[:, None, None] * d[None] * 3**i) % (2 * 3**r)) / 3**r)
            ev = np.linalg.eigvalsh(C)[:, 0]; acc.append(ev)
            i0 = int(np.argmin(ev))
            if ev[i0] < best[0]: best = (float(ev[i0]), int(mu[i0]))
        acc = np.concatenate(acc); res[f'{j},{r}'] = dict(lam=best[0], mu=best[1], mean=float(acc.mean()))
        say(f'{j}  {r:2d}   {best[0]:.8f}   {best[1]:>8d}   {acc.mean():.4f}   | {QMIN[j]/4**j:.6f}')
json.dump(res, open(R + 'E1_top_lambda.json', 'w'), indent=1)
