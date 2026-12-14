"""Tilted mass on the local ghost residues, TV decay of z mod 32 per level, and the B52 2-adic mirror on the kernel."""
import numpy as np
T = '/tmp/w373/T_'; L = []
def pr(s): print(s); L.append(s)
pr('Tilted mass pi_n(u*) of the local ghost residues mod 2^K (K = 2+3k), and the uniform share 2^-K; counts at rho = 1 in brackets')
for mach, gh in (('B32', (-5, -9)), ('B32P', (7, -5)), ('B52', (None, None))):
    Hp = np.fromfile(T + mach + '_Hp.bin').reshape(-1, 1 << 17); Hc = np.fromfile(T + mach + '_Hc.bin', dtype=np.uint64).reshape(-1, 1 << 17)
    if mach == 'B52': gh = (-5 * pow(17, -1, 1 << 17)) % (1 << 17), (-pow(17, -1, 1 << 17)) % (1 << 17); names = ('-5/17', '-1/17')
    else: names = tuple(str(g) for g in gh)
    for n in (16, 22, 28):
        p = Hp[n] / Hp[n].sum(); row = []
        for k in (1, 2, 3, 4, 5):
            K = 2 + 3 * k; pk = p.reshape(-1, 1 << K).sum(axis=0); ck = Hc[n].reshape(-1, 1 << K).sum(axis=0)
            row.append(f'K={K}: ' + ', '.join(f'{nm} {pk[g % (1 << K)]:.2e} [{int(ck[g % (1 << K)])}]' for nm, g in zip(names, gh)) + f' (uniform {2.0**-K:.1e})')
        pr(f'  {mach} n={n}: ' + ' | '.join(row))
pr('TV of the tilted law of z_n mod 32 from uniform, per level (the k = 1 hypothesis needs < 0.0300 on B32/B52, theta = 0.0441 on B32P)')
for mach in ('B32', 'B32P', 'B52'):
    Hp = np.fromfile(T + mach + '_Hp.bin').reshape(-1, 1 << 17); tv = []
    for n in range(0, 29):
        p = Hp[n].reshape(-1, 32).sum(axis=0); p = p / p.sum(); tv.append(0.5 * np.abs(p - 1 / 32).sum())
    pr(f'  {mach}: ' + ' '.join(f'{x:.4f}' for x in tv))
    if mach != 'B32P':
        n = np.arange(14, 29); sl = np.polyfit(n, np.log(np.array(tv)[14:29]), 1)[0]
        pr(f'    fitted decay per level n = 14..28: {np.exp(sl):.4f}  (27/32 = 0.84375); first level below 0.0300: n = {next(i for i, x in enumerate(tv) if x < 0.03 and all(y < 0.03 for y in tv[i:]))}')
pr('B52 2-adic mirror on the kernel: u -> h - 6/17 - u (2-adic), s -> 1-s, c -> 3-c')
def stepf(y): return (25 * y + 5) >> 3 if y % 8 == 3 else (25 * y + 1) >> 3
def path(u, s, h, k):
    cs = []; y = u
    for j in range(k + 1):
        c = (3 - y) % 4; cs.append(c)
        if j == k: break
        y = stepf(y + (c + 4 * ((s >> j) & 1)) * h); h *= 25
    return cs
rng = np.random.default_rng(5)
for k in (1, 2, 3, 4):
    K = 2 + 3 * k; N = 1 << K; c617 = (-6 * pow(17, -1, N)) % N; bad = tot = 0
    for n in range(min(64, 1 << (K - 3))):
        h = pow(25, n, N)
        for u in (range(N) if k <= 2 else rng.integers(0, N, 64)):
            u = int(u)
            for s in range(1 << k):
                a = path(u, s, h, k); b = path((h + c617 - u) % N + 4 * N, (~s) & ((1 << k) - 1), h, k); tot += 1; bad += any(x + y != 3 for x, y in zip(a, b))
    pr(f'  k={k}: {tot} paths, {bad} violations')
open('/mnt/project-files/mirrorodd373/raw/GHOSTMASS373.txt', 'w').write('\n'.join(L) + '\n')
