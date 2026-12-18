"""Build 416 P0 + E1 + E2 engine: for every machine, tilt rho in {1/2, 4/7}, age j and tree phase d (ancestor depth),
compute the sibling kernel D_j = 32 Coll_j - Tot_j on Z/2^(3j), its spectral anatomy, and pair it against the real
squared-tilt ancestor law pi_d mod 2^(3j) for every m = d + j <= 28.
  usage: spec416.py JMAX [MACH ...] [--rho 1/2|4/7]   -> raw/spec_<MACH>_<rho>_j<j>.json (one file per j)
Ancestor laws: j <= 4 from key3golden415's exact count dump (/tmp/k415/cnt_*.bin, mod 4096, exact Fractions -> float);
j >= 5 from anc416.c (/tmp/k416/anc_*.bin, mod 2^21, float64)."""
import sys, json, math, time; sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib416 as L
sys.path.insert(0, f'{L.PF}/key3golden415/scripts'); import lib415 as G
import numpy as np
from fractions import Fraction as Fr
args = sys.argv[1:]; rho = Fr(1, 2)
if '--rho' in args: i = args.index('--rho'); rho = Fr(args[i + 1]); del args[i:i + 2]
JMAX = int(args[0]); MS = args[1:] or L.MS; JMIN = int(args[0]) if '--only' in sys.argv else 1
MS = [m for m in MS if m != '--only']
r2 = rho * rho; which = 0 if rho == Fr(1, 2) else 1
def Zf(m, d, t): return float(G.Z(m, d, t))
def vclass(N):
    """2-adic valuation class of each cyclic frequency q != 0 (q = 0 -> -1)."""
    q = np.arange(N); v = np.full(N, -1)
    for k in range(int(math.log2(N)) - 1, -1, -1): v[(q % (1 << k) == 0) & (q != 0) & (v == -1) | ((q != 0) & (q % (1 << (k + 1)) != 0) & (q % (1 << k) == 0))] = k
    return v
for m in MS:
    P = L.MACH[m]; Z2 = [Zf(m, d, r2) for d in range(29)]
    for j in range(JMIN, JMAX + 1):
        t0 = time.time(); N = 1 << (3 * j); K = 5 + 3 * j; vc = vclass(N); recs = []
        scale = float(1 << (6 * j)) if which == 0 else 1.0
        for d in range(0, 29 - j):
            if j >= 5 and d > L.DA: break
            h = pow(P, d, 1 << K)
            T, C = L.kernel_chunked(m, j, h, rho) if j >= 5 else L.kernel(m, j, h, rho)
            D = 32 * C - T
            Tf, Df = T.astype(np.float64), D.astype(np.float64); Tb, Db = Tf.mean(), Df.mean()
            # spectral anatomy (cyclic): energy by 2-adic class of q, odd-lane exact zero test
            F = np.fft.fft(Df); E = np.abs(F) ** 2; Etot = E[1:].sum()
            cls = [float(E[vc == k].sum() / Etot) if Etot > 0 else 0.0 for k in range(3 * j)]
            odd_zero = bool(np.all(D.reshape(2, -1)[0] == D.reshape(2, -1)[1])) if which == 0 else None
            lane0 = float(E[(np.arange(N) % 8 == 0) & (np.arange(N) != 0)].sum() / Etot) if Etot > 0 else 0.0
            fib = D.reshape(8, -1).sum(0); fib_zero = bool(np.all(fib == 0))
            # ancestor law at the squared tilt, mod 2^(3j)
            if j <= 4:
                w, sc = G.law(m, d, r2, 3 * j); pi = np.array([float(Fr(x, sum(w))) for x in w])
            else:
                v = L.anc_fold(m, which, d, 3 * j); pi = v / v.sum()
            Fp = np.fft.fft(pi)
            pT, pD = float(pi @ Tf), float(pi @ Df)
            Cq = float(N * (pi @ pi) - 1)
            eps = np.sqrt(max(Cq, 0) / N)                      # ||pi - U||_2
            sDc = float(np.sqrt(((Df - Db) ** 2).sum())); sTc = float(np.sqrt(((Tf - Tb) ** 2).sum()))
            # class-by-class pairing on the cyclic spectrum: sum_q (pi^ - U^)(q) D^(q)* / N, Cauchy-Schwarz inside each 2-adic class
            lanes = 0.0
            for k in range(3 * j):
                sel = vc == k; lanes += float(np.sqrt((np.abs(Fp[sel]) ** 2).sum()) * np.sqrt(E[sel].sum())) / N
            mrecs = []
            m_ = d + j
            pref = 2 * Z2[d] / Z2[m_] / scale        # converts <pi, kernel> into N_eff(m) Pi_m(j) units
            net = pref * pD; pairmass = pref * pT
            denom_lo = pref * (Tb - eps * sTc)       # lower bound on N_eff Pi(j) from the T side
            b_pair = pref * (abs(Db) + eps * sDc); b_lane = pref * (abs(Db) + lanes)
            recs.append({'d': d, 'm': m_, 'Tbar': Tb, 'Dbar': Db, 'Dbar_rel': Db / Tb, 'rmsD_rel': float(Df.std() / Tb), 'rmsT_rel': float(Tf.std() / Tb),
                         'cls': cls, 'lane0': lane0, 'odd_zero': odd_zero, 'fib_zero': fib_zero, 'C3j': Cq,
                         'net': net, 'pairmass': pairmass, 'Delta5': pD / pT, 'b_pair': b_pair, 'b_lane': b_lane, 'b_triv': 31 * pairmass,
                         'unif_part': pref * Db, 'fluct_part': pref * (pD - Db)})
        json.dump({'m': m, 'rho': str(rho), 'j': j, 'recs': recs}, open(f'{L.RAW}/spec_{m}_{str(rho).replace("/", "-")}_j{j}.json', 'w'))
        print(f'{m} rho={rho} j={j}: {len(recs)} phases, {time.time() - t0:.1f}s', flush=True)
