"""Build 315: partition function Z_m(rho) = sum_{r in R_m} rho^{S2(r)} over the m-step relay residues, and its Fourier form.
Machines (relay letters; each step reads b bits):
  B32 : y = 3 mod 8 -> (9y+5)/8 ; y = 7 mod 8 -> (9y+9)/8 ; continue while the image is 3 mod 4      (b = 3, p = 9)
  B52 : y = 3 mod 8 -> (25y+5)/8 ; y = 7 mod 8 -> (25y+1)/8 ; continue while the image is 3 mod 4    (b = 3, p = 25)
  B5  : y = 3 mod 4 -> (5y+1)/4 ; y = 1 mod 4 -> (5y+3)/4 ; continue while the image is odd          (b = 2, p = 5)
R_m = residues y mod 2^(b m) whose first m steps are relay steps; |R_m| = 2^m.
modes: P0 | ZM MMAX | SHELL MMAX | CTRL MMAX"""
import sys, math, time, itertools
import numpy as np
RAW = '/mnt/project-files/cantor89_315/raw'
out = []
def say(s, tag):
    print(s, flush=True); out.append(s); open(f'{RAW}/{tag}.txt', 'w').write('\n'.join(out) + '\n')

MACH = {
    'B32': dict(b=3, p=9, ok=lambda y: y % 4 == 3, step=lambda y: (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8),
    'B52': dict(b=3, p=25, ok=lambda y: y % 4 == 3, step=lambda y: (25 * y + 5) // 8 if y % 8 == 3 else (25 * y + 1) // 8),
    'B32P': dict(b=3, p=9, ok=lambda y: y % 4 == 3, step=lambda y: (9 * y + 5) // 8 if y % 8 == 3 else (9 * y - 7) // 8),   # lethal control: positive ghost 7 (fixed point of (9y-7)/8)
    'B5':  dict(b=2, p=5, ok=lambda y: y % 2 == 1, step=lambda y: (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4),
}

def relay_sets(name, M):
    """yield (m, list of residues r mod 2^(b m)) for m = 1..M by lifting; tracks y_m(r) exactly."""
    mc = MACH[name]; b, p = mc['b'], mc['p']
    cur = [(0, 0)]          # (r, y_0(r)) at m = 0, modulus 1
    for m in range(1, M + 1):
        N = 2 ** (b * (m - 1)); nxt = []
        pk = p ** (m - 1)
        for r, yk in cur:
            for t in range(2 ** b):
                r2 = r + t * N; y2 = yk + t * pk           # y_(m-1)(r2) = y_(m-1)(r) + t p^(m-1)
                if mc['ok'](y2): nxt.append((r2, mc['step'](y2)))
        cur = nxt
        yield m, [r for r, _ in cur]

def S2(x): return bin(x).count('1')

def A(m, j): return (-4 * 8 ** j * pow(9, -(j + 1), 8 ** m)) % 8 ** m

def mode_P0():
    tag = 'P0'
    say('# P0: relay residue sets, the subset-sum formula, and the double-product Fourier identity', tag)
    for m, R in relay_sets('B32', 12):
        N = 8 ** m
        F = sorted((N - 5 + sum(s * A(m, j) for j, s in enumerate(sig))) % N for sig in itertools.product((0, 1), repeat=m))
        assert sorted(R) == F and len(set(R)) == 2 ** m
    say('B32: R_m by direct simulation == Build 305 subset-sum set {(8^m - 5 + sum sigma_j A_mj) mod 8^m} for m = 1..12; |R_m| = 2^m (injective)', tag)
    for rho in (0.5, 1 / 3):
        for m, R in relay_sets('B32', 6):
            N = 8 ** m
            ind = np.zeros(N); ind[R] = 1
            W = np.array([rho ** S2(r) for r in range(N)])
            direct = W[R].sum()
            Fi = np.fft.fft(ind); FW = np.fft.fft(W)      # fft(x)[h] = sum x_r e(-h r / N)
            four = (Fi * np.conj(FW)).sum().real / N
            # product formulas
            h = np.arange(N)
            prodR = 2 ** m * np.prod([np.abs(np.cos(np.pi * h * A(m, j) / N)) for j in range(m)], axis=0)
            prodW = np.prod([1 + rho * np.exp(-2j * np.pi * h * 2 ** bb / N) for bb in range(3 * m)], axis=0)
            e1 = np.max(np.abs(np.abs(Fi) - prodR)); e2 = np.max(np.abs(FW - prodW))
            # triangle sum and the shifted (ghost-to-0) partition function
            T = (np.abs(Fi) * np.abs(FW)).sum() / N
            R0 = [(r + 5) % N for r in R]          # shift c = 8^m - 5 -> 0
            Z0 = sum(rho ** S2(r) for r in R0)
            say(f'rho = {rho:.4f}, m = {m}: Z direct {direct:.12f}, Fourier {four:.12f} (diff {abs(direct-four):.1e}); |hat1_R| product err {e1:.1e}, hat W product err {e2:.1e}; DC {(2**m*(1+rho)**(3*m))/N:.6f}; triangle T_m = {T:.4f} >= Z^(0) = {Z0:.4f} >= 1', tag)

def mode_ZM(MMAX, name='B32', tag='P0_2_ZM'):
    rhos = [0.25, 0.40, 0.50, 0.55, 4 ** (1 / 3) - 1]
    b = MACH[name]['b']
    say(f'# Z_m(rho) / DC_m(rho), {name}, DC_m = (2 ((1+rho)/2)^{b})^m; also s_min(m)', tag)
    prev = None
    for m, R in relay_sets(name, MMAX):
        w = np.array([S2(r) for r in R])
        cnt = np.bincount(w)
        smin = int(w.min())
        row = []
        for rho in rhos:
            Z = sum(c * rho ** k for k, c in enumerate(cnt))
            DC = (2 * ((1 + rho) / 2) ** b) ** m
            row.append(f'{Z/DC:.4f}')
        Zh = sum(c * 0.5 ** k for k, c in enumerate(cnt))
        say(f'm = {m:2d}: s_min = {smin:2d}; Z_m(1/2) = {Zh:.6e}; ratios Z/DC at rho = ' + ', '.join(f'{r:.4f}: {x}' for r, x in zip(rhos, row)), tag)

def mode_SHELL(MMAX):
    tag = 'E1_SHELL'
    rho = 0.5
    say('# E1: Fourier sum split by 2-adic shells v = v2(h); rho = 1/2. Z = sum_v S_v (signed, with the -5 phase); Z0 = same with the phase removed (ghost at 0); T = triangle', tag)
    for m, R in relay_sets('B32', MMAX):
        N = 8 ** m
        ind = np.zeros(N); ind[R] = 1
        ind0 = np.zeros(N); ind0[[(r + 5) % N for r in R]] = 1
        W = np.array([rho ** S2(r) for r in range(N)])
        Fi, Fi0, FW = np.fft.fft(ind), np.fft.fft(ind0), np.fft.fft(W)
        h = np.arange(N); v = np.array([((int(x) & -int(x)).bit_length() - 1) if x else 3 * m for x in h])
        terms = (Fi * np.conj(FW)).real / N; terms0 = (Fi0 * np.conj(FW)).real / N; tabs = np.abs(Fi) * np.abs(FW) / N
        line = []
        for vv in range(3 * m + 1):
            sel = v == vv
            line.append(f'v={vv}: {terms[sel].sum():+.4f}/{terms0[sel].sum():+.4f}/{tabs[sel].sum():.4f}')
        say(f'm = {m}: Z = {terms.sum():.5f}, Z0 = {terms0.sum():.5f}, T = {tabs.sum():.4f}', tag)
        say('    shell (signed / ghost-at-0 / abs): ' + '; '.join(line), tag)
    # Cauchy-Schwarz bound on |Z - DC|
    for m in range(1, 21):
        cs = math.sqrt((2 ** m - 4 ** m / 8 ** m) * ((1 + rho * rho) ** (3 * m) - (1 + rho) ** (6 * m) / 8 ** m))
        if m in (1, 2, 5, 10, 15, 20): say(f'Cauchy-Schwarz bound |Z - DC| <= sqrt((2^m - 4^m/8^m)((1+rho^2)^(3m) - (1+rho)^(6m)/8^m)) at m = {m}: {cs:.4e} (DC = {(27/32)**m:.4e})', tag)

if __name__ == '__main__':
    md = sys.argv[1]
    if md == 'P0': mode_P0()
    elif md == 'ZM': mode_ZM(int(sys.argv[2]))
    elif md == 'SHELL': mode_SHELL(int(sys.argv[2]))
    elif md == 'CTRL':
        for nm in (sys.argv[3:] or ('B5', 'B52')): out.clear(); mode_ZM(int(sys.argv[2]), nm, f'E2_ZM_{nm}')
