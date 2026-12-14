"""Build 342 E2: transfer ratio R_k(alpha) = E_k(alpha) / E_(k-1)(alpha mod 3^(2k-3)) over all unit alpha, from the Build 339 FFT arrays
(half rfft: index alpha in [0, N/2]; fold alpha > N/2 to N - alpha, same modulus).  Also: where the level-k worst alpha sits over its parent."""
import numpy as np, json
def full(k):
    E = np.load(f'/tmp/b339/E_k{k}.npy').astype(np.float64); N = 3**(2 * k - 1); a = np.arange(N); return E[np.minimum(a, N - a)]
out = open('/mnt/project-files/polyfiber342/raw/E2.txt', 'w')
def say(s): print(s, flush=True); out.write(s + '\n')
prev = full(2)
for k in range(3, 9):
    Ek = full(k); N = 3**(2 * k - 1); Np = 3**(2 * k - 3); a = np.arange(N); u = a % 3 != 0
    par = prev[a % Np]; R = Ek[u] / par[u]
    ia = int(np.argmax(np.where(u, Ek, -1))); pa = ia % Np
    pu = prev[np.arange(Np) % 3 != 0]; pct = float((pu < prev[pa]).mean())
    ir = int(a[u][np.argmax(R)])
    say(f'k={k}: max_alpha R = {R.max():.3f} (alpha {ir}, E_k/12^k {Ek[ir]/12**k:.4f}, parent E/12^(k-1) {prev[ir % Np]/12**(k-1):.4f});  '
        f'mean R = {R.mean():.3f};  R at the worst alpha {ia}: {Ek[ia]/prev[pa]:.3f};  parent of worst sits at percentile {pct:.3f} of level k-1 '
        f'(parent E/12^(k-1) = {prev[pa]/12**(k-1):.4f}, level max {pu.max()/12**(k-1):.4f});  max E_k / max E_(k-1) = {Ek[u].max()/pu.max():.3f};  '
        f'frac alpha with R > 12: {(R > 12).mean():.3f}, R > 20.09: {(R > 20.09).mean():.4f}')
    prev = Ek
