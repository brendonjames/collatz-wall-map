"""Build 372: nested B0-block bounds and the dual t-Gram (pairing-inequality) bound at m = 1.
Setting (Build 342): A = A0 + 3 t (A0 in {1, 2}, 0 <= t < 3^(k-1)), B = B0 + 3^(k-1) B1low + (frozen top digit), N = 3^(2k-1),
phi_A(B) = A^-1 B - 3^k 2^-1 A^-2 B0^2.  V_t(B0) = sum_{B1low} e(alpha phi(B0 + 3^(k-1) B1low)/N)  (the coherent B1low bundle, as in 342).
S_A0 = V^H V (B0 x B0), K_A0 = V V^H (t x t).  |F(A0)|^2 = |1 + e(u0/3)|^2 = 1 at m = 1 for a unit alpha.
  E_k        = sum_A0 |F|^2 sum S                                  (exact)
  BLK_r^low  = sum_A0 |F|^2 sum_{g,g'} |sum_{B0 in g, B0' in g'} S|  groups = bottom r trits of B0 (2^r groups)
  BLK_r^top  = same with groups = top r trits of B0
  r = k-1 is 342's BLK; r = 0 is E_k.
  CS_BLK     = sum_A0 |F|^2 2^(k-1) sqrt(sum |S|^2),  sum |S|^2 = Tr(S^2) = Tr(K^2) = sum |K|^2  (dual Gram identity)
  K(t,t) = sum_B0 |V_t(B0)|^2 = 2^(k-1) |G'_t|^2 (B0-free), so the t-diagonal of Tr(K^2) is 4^(k-1) sum_t |G'_t|^4.
V is built by the direct phase sum (342's engine, exact integer phases) and cross-checked against the factored form for k <= 6."""
import sys, os, json, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import Dset, frozen
def Vmat(k, al, A0, direct):
    N = 3**(2 * k - 1); inv2 = pow(2, -1, N); c = 3**k * inv2 % N; T = 3**(k - 1); n0 = 2**(k - 1)
    B0 = Dset(k - 1); Bl = Dset(k - 1); b0sq = B0 * B0 % N
    V = np.empty((T, n0), dtype=complex); G = np.empty(T, dtype=complex)
    for t in range(T):
        ai = pow(A0 + 3 * t, -1, N); c2 = c * ai % N * ai % N
        lin0 = (al * ((ai * B0 % N - c2 * b0sq % N) % N)) % N
        g = np.exp(2j * np.pi * ((al * ai % N) * (3**(k - 1) * Bl) % N) / N).sum()     # B1low bundle, B0-free
        G[t] = g
        if direct:
            b = (B0[None, :] + 3**(k - 1) * Bl[:, None]); bsq = np.broadcast_to(b0sq, b.shape)
            ph = (al * (((ai * b) % N - (c2 * bsq) % N) % N)) % N
            V[t] = np.exp(2j * np.pi * ph / N).sum(axis=0)
        else:
            V[t] = np.exp(2j * np.pi * lin0 / N) * g
    return V, G
def groups(k, r, kind):
    idx = np.arange(2**(k - 1))
    return (idx & ((1 << r) - 1)) if kind == 'low' else (idx >> (k - 1 - r))
def run(args):
    k, al, tag = args; t0 = time.time(); out = dict(k=k, alpha=al, tag=tag)
    E = 0.0; blk = {('low', r): 0.0 for r in range(k)}; blk.update({('top', r): 0.0 for r in range(k)}); cs = 0.0
    trS2 = 0.0; diagK2 = 0.0; G4 = 0.0; chk = 0.0
    for A0 in (1, 2):
        V, G = Vmat(k, al, A0, direct=(k <= 6))
        if k <= 6:
            V2, _ = Vmat(k, al, A0, direct=False); chk = max(chk, float(np.abs(V - V2).max()))
        F2 = abs(frozen(k, 1, al, A0))**2
        S = V.conj().T @ V
        E += F2 * S.sum().real
        for kind in ('low', 'top'):
            for r in range(k):
                g = groups(k, r, kind); ng = 1 << r
                M = np.zeros((ng, ng), dtype=complex); np.add.at(M, (g[:, None], g[None, :]), S)
                blk[(kind, r)] += F2 * np.abs(M).sum()
        s2 = float((np.abs(S)**2).sum()); trS2 += F2 * s2
        cs += F2 * 2**(k - 1) * np.sqrt(s2)
        dk = (np.abs(V)**2).sum(axis=1); diagK2 += F2 * float((dk**2).sum()); G4 += float((np.abs(G)**4).sum())
        if k <= 7:
            K = V @ V.conj().T; out.setdefault('trace_identity_relerr', 0.0)
            out['trace_identity_relerr'] = max(out['trace_identity_relerr'], abs(float((np.abs(K)**2).sum()) - s2) / s2)
            out.setdefault('Kdiag_B0free_maxdev', 0.0)
            out['Kdiag_B0free_maxdev'] = max(out['Kdiag_B0free_maxdev'], float(np.abs(np.abs(V)**2 - (np.abs(G)**2)[:, None]).max()))
    d = 12**k
    out.update(E_12k=E / d, CS_12k=cs / d, trS2=trS2, diagK2=diagK2, offK2_share=1 - diagK2 / trS2, G4=G4, factored_vs_direct=chk,
               BLK_low={r: blk[('low', r)] / d for r in range(k)}, BLK_top={r: blk[('top', r)] / d for r in range(k)}, sec=round(time.time() - t0, 1))
    return out
if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    rng = np.random.default_rng(372); tasks = []; worst = {}
    for k in range(2, kmax + 1):
        N = 3**(2 * k - 1)
        if k <= 8:
            Earr = np.load(f'/tmp/b339/E_k{k}.npy'); ix = np.arange(len(Earr)); w = int(np.argmax(np.where(ix % 3 != 0, Earr, -1))); worst[k] = w
            tasks.append((k, w, 'worstE'))
            tasks += [(k, int(x), 'random') for x in rng.integers(1, N, 6) if x % 3][:4]
        else:
            w8 = worst[8]; tasks += [(k, w8 + j * 3**15, 'lift8') for j in (0, 1, 2)] + [(k, int(x), 'random') for x in rng.integers(1, N, 6) if x % 3][:3]
    tasks.sort(key=lambda x: -x[0])
    o = open(f'/mnt/project-files/nestedblock372/raw/NEST_k2_{kmax}.jsonl', 'w')
    with Pool(4) as p:
        for r in p.imap_unordered(run, tasks):
            o.write(json.dumps(r) + '\n'); o.flush()
    print('done')
