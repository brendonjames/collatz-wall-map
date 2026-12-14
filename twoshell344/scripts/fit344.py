"""Build 344 E2 fits: R(K) = N(<=K)/N(<=K-1) from the exact-boundary coin DP, against
  (a) A (1 - c/K) + d/K^2  [the barrier-walk law: log N = K log A - (3/2) log K + ...  =>  c = 3/2]
  (b) A (1 - c K^(-2/3))   [the brief's alternative]
  (c) A - c log(K)/K.
Least squares in numpy on K in a window; also the fixed-A slope K*(A_saddle - R(K))."""
import sys, numpy as np
def load(fn):
    R = {}
    for l in open(fn):
        if l.startswith('N '):
            p = l.split(); k = int(p[1])
            if k > 0: R[k] = float(p[4])
    return R
def fits(R, A0, lo, hi, name):
    K = np.array([k for k in sorted(R) if lo <= k <= hi], float); y = np.array([R[int(k)] for k in K])
    out = []
    X = np.vstack([np.ones_like(K), -1 / K, 1 / K**2]).T; c, res, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ c
    out.append(f'(a) A - B/K + C/K^2: A = {c[0]:.5f}  B/A = {c[1]/c[0]:.4f}  rms {np.sqrt((r**2).mean()):.2e}')
    X = np.vstack([np.ones_like(K), -K**(-2/3)]).T; c, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ c
    out.append(f'(b) A - B K^(-2/3):  A = {c[0]:.5f}  B/A = {c[1]/c[0]:.4f}  rms {np.sqrt((r**2).mean()):.2e}')
    X = np.vstack([np.ones_like(K), -np.log(K) / K]).T; c, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ c
    out.append(f'(c) A - B log(K)/K:  A = {c[0]:.5f}  B/A = {c[1]/c[0]:.4f}  rms {np.sqrt((r**2).mean()):.2e}')
    sl = [(int(k), k * (A0 - R[int(k)]) / A0) for k in K[::max(1, len(K) // 8)]]
    out.append('K*(A_saddle - R)/A_saddle (-> 3/2 under the barrier law): ' + ' '.join(f'{k}:{v:.3f}' for k, v in sl))
    print(f'{name}  window K = {lo}..{hi}  (saddle A = {A0})'); [print('   ' + s) for s in out]
if __name__ == '__main__':
    fits(load(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
