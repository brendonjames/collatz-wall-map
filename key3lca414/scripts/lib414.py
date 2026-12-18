"""Build 414 shared helpers: machines, readers for lca414.c output, exact rationals throughout."""
from fractions import Fraction as Fr
import numpy as np
MACH = {'B32': 9, 'B32P': 9, 'B52': 25}
MS = ['B32', 'B52', 'B32P']
PF = '/mnt/project-files'; ROOT = f'{PF}/key3lca414'; RAW = f'{ROOT}/raw'; TMP = '/tmp/k414'
def step(m, y):
    if m == 'B32':  return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8
    if m == 'B32P': return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y - 7) // 8
    return (25 * y + 5) // 8 if y % 8 == 3 else (25 * y + 1) // 8
def pop(t): return bin(t).count('1')
def read_lca(m):
    """{M: {'root': int, 'vec': [32 ints], 'diag': int, 'tot': {j: int}, 'coll': {j: int}}} from raw/lca_<m>.txt"""
    out = {}; cur = None
    for line in open(f'{RAW}/lca_{m}.txt'):
        p = line.split()
        if p[0] == 'MACH': cur = {'tot': {}, 'coll': {}}; out[int(p[3])] = cur
        elif p[0] == 'ROOTSUM': cur['root'] = int(p[1], 16)
        elif p[0] == 'ROOTVEC': cur['vec'] = [int(x, 16) for x in p[1:]]
        elif p[0] == 'DIAG': cur['diag'] = int(p[1], 16)
        elif p[0] == 'J': cur['tot'][int(p[1])] = int(p[2], 16); cur['coll'][int(p[1])] = int(p[3], 16)
    return out
def split_table(rec):
    """exact Neff, ordered pair mass Pi(j), collision excess Delta5(j) (None if no pairs), C5 from the root vector."""
    Z = rec['root']; Neff = Fr(Z * Z, rec['diag'])
    Pi = {j: Fr(2 * t, Z * Z) for j, t in rec['tot'].items()}
    D = {j: (Fr(32 * rec['coll'][j], t) - 1 if t else None) for j, t in rec['tot'].items()}
    C5 = Fr(32 * sum(x * x for x in rec['vec']), Z * Z) - 1
    return Neff, Pi, D, C5
def read_full(m):
    """M = 28 residue dump: R2[d][r] (scale 2^84), R4[d][r] (scale 2^168), CNT[d][S], r = z mod 4096."""
    R2, R4, CNT = {}, {}, {}
    for line in open(f'{TMP}/o_{m}_28.txt'):
        p = line.split()
        if p[0] == 'R2': R2[int(p[1])] = [int(x, 16) for x in p[2:]]
        elif p[0] == 'R4': R4[int(p[1])] = [int(x, 16) for x in p[2:]]
        elif p[0] == 'CNT': CNT[int(p[1])] = [int(x) for x in p[2:]]
    return R2, R4, CNT
def fold(v, bits):
    out = [0] * (1 << bits); msk = (1 << bits) - 1
    for r, x in enumerate(v): out[r & msk] += x
    return out
def fv(x, d=5): return f'{float(x):.{d}g}'

POP = np.array([bin(i).count('1') for i in range(8)], dtype=np.int64)
def step_np(m, y):
    if m == 'B32':  return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y + 9) // 8)
    if m == 'B32P': return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y - 7) // 8)
    return np.where(y % 8 == 3, (25 * y + 5) // 8, (25 * y + 1) // 8)
def kernel_fast(m, j, h, u):
    """same as kernel(), int64 (weights < 2^(3j) per leaf, products < 2^(6j+2j)), used for large sweeps."""
    P = MACH[m]; K = 5 + 3 * j; mod = 1 << K; c = (3 - u) % 4; Ws = []
    for q in (0, 1):
        t = c + 4 * q; z = step_np(m, (u + t * (h % mod)) % mod); S = POP[t]; hh = h * P % mod
        layer = [(z, np.broadcast_to(S, u.shape))]
        for i in range(1, j):
            nl = []
            for z_, S_ in layer:
                cc = (3 - z_) % 4
                for qq in (0, 1):
                    tt = cc + 4 * qq; nl.append((step_np(m, z_ + tt * hh), S_ + POP[tt]))
            layer = nl; hh = hh * P % mod
        B = np.zeros((len(u), 32), dtype=np.int64); rows = np.arange(len(u))
        for z_, S_ in layer: np.add.at(B, (rows, z_ % 32), np.left_shift(1, 3 * j - S_))
        Ws.append(B)
    return Ws[0].sum(1) * Ws[1].sum(1), (Ws[0] * Ws[1]).sum(1)
