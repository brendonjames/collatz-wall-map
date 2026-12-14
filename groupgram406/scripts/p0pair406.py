"""Build 406 P0.2: anatomy of the j = 1 low-group off-diagonal entry S(B0, B0 + 3^(k-2)).
Exact reduction (PROVED in build406.md): V_t(B0 + 3^(k-2)) / V_t(B0) = e(alpha a/3^(k+1)) e(-alpha B0/3) for k >= 3 (a = A_t^-1, a^2 = 1 mod 3), so
   S(B0, B0+3^(k-2)) = e(-alpha B0/3) J(alpha),   J(alpha) = sum_t |G'_t|^2 e(alpha a_t / 3^(k+1)),
and |S| is the same for every one of the 2^(k-2) low pairs.  J depends on alpha mod 3^(k+1) only, so the max over ALL units alpha is a finite sweep:
units mod 3^(k+1) form a cyclic group (generator 2), J is a correlation on it -> one FFT of length 2*3^k.
Also: J = sum_d n(d) I_k(alpha(3d+1)) with n(d) = #{(y,y') in D_(k-1)^2 : y - y' = d}, sum n = 4^(k-1)  (checked numerically k <= 6).
Outputs max_alpha |J| / 6^(k-1) (the brief's premise: group energy = 2*6^(k-1) + 2 Re S, with |S| claimed O(k 3^(k/2)))."""
import sys, os, json, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib406 import Vmat, Dset
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
out = open(R + 'P0_pair.txt', 'w')
def say(s): print(s, flush=True); out.write(s + '\n')
def Gp2(x, k):   # |G'|^2 as a function of x = alpha a mod 3^k
    g = np.ones(len(x))
    for i in range(k - 1): g *= 4 * np.cos(np.pi * ((x * 3**i) % 3**k) / 3**k)**2
    return g
def Jall(k, A0):
    P = 3**(k + 1); n = 2 * 3**k
    lg = np.empty(P, dtype=np.int64); x = 1
    elems = np.empty(n, dtype=np.int64)
    for e in range(n): elems[e] = x; lg[x] = e; x = 2 * x % P
    c = np.zeros(n)
    for t in range(3**(k - 1)): c[lg[pow(A0 + 3 * t, -1, P)]] += 1
    f = Gp2(elems % 3**k, k) * np.exp(2j * np.pi * elems / P)
    # J(alpha = 2^s) = sum_e c[e] f[e + s]  -> correlation
    J = np.fft.ifft(np.conj(np.fft.fft(c)) * np.fft.fft(f))
    return elems, J
rows = []
say('k  max_alpha |J|/6^(k-1)  (A0=1)   (A0=2)   argmax alpha   median|J|/6^(k-1)   brief O(k 3^(k/2))/6^(k-1)   energy band for every j=1 low group: [1 - rho, 1 + rho] x 2*6^(k-1), rho = max|J|/6^(k-1)')
for k in range(3, 13):
    rec = dict(k=k)
    for A0 in (1, 2):
        el, J = Jall(k, A0); m = np.abs(J) / 6**(k - 1); i = int(np.argmax(m))
        rec[A0] = (float(m.max()), int(el[i]), float(np.median(m)), float(1 + (J.real / 6**(k - 1)).min()), float(1 + (J.real / 6**(k - 1)).max()))
    rows.append(rec)
    say(f'{k:2d}   {rec[1][0]:.6f}   {rec[2][0]:.6f}   {rec[1][1]:>8d}   {rec[1][2]:.6f}   {k*3**(k/2)/6**(k-1):.4f}   '
        f'[{1-max(rec[1][0],rec[2][0]):.6f}, {1+max(rec[1][0],rec[2][0]):.6f}]')
# direct checks k <= 6: S from V, decomposition through I_k
say('direct check (V from the engine, every low pair, random alphas):')
rng = np.random.default_rng(406)
for k in range(3, 7):
    N = 3**(2 * k - 1); worst = 0.0; worst2 = 0.0
    for al in [int(x) for x in rng.integers(1, N, 8) if x % 3]:
        for A0 in (1, 2):
            V, G = Vmat(k, al, A0); n0 = V.shape[1]; P = 3**(k + 1)
            ai = [pow(A0 + 3 * t, -1, P) for t in range(3**(k - 1))]
            J = sum(abs(G[t])**2 * np.exp(2j * np.pi * (al * ai[t] % P) / P) for t in range(len(ai)))
            B0 = Dset(k - 1)
            for i in range(n0 >> 1):
                S = np.vdot(V[:, i], V[:, i + (n0 >> 1)])
                worst = max(worst, abs(S - np.exp(-2j * np.pi * (al * int(B0[i]) % 3) / 3) * J))
            # decomposition through I_k
            Y = Dset(k - 1); nd = {}
            for y in Y:
                for y2 in Y: nd[int(y - y2)] = nd.get(int(y - y2), 0) + 1
            Jd = sum(c * sum(np.exp(2j * np.pi * (al * (3 * d + 1) * a % P) / P) for a in ai) for d, c in nd.items())
            worst2 = max(worst2, abs(Jd - J))
    say(f'  k={k}: max |S - e(-alpha B0/3) J| = {worst:.2e};  max |J - sum_d n(d) I(alpha(3d+1))| = {worst2:.2e}')
json.dump(rows, open(R + 'P0_pair.json', 'w'), indent=1)
