"""Build 526: 454's split sieve with the inner meet-in-the-middle moved to C (scripts/mitm526.c -> /tmp/mitm526.so).
454's splitsieve454.py is read as text (read-only), its final `main()` call is dropped, and it is executed in a private
namespace; only run_split is replaced.  Everything else (states, splits, distinctness, the m/i global enumeration with the
3-adic pin, the board, the targets, the 2-adic key) is 454's own code.  The C join raises the lifted-copy reach from
|Y| <= 4 (454's 6e7-row numpy table) to |Y| <= 5 (side B streamed, 1536^3 = 3.6e9 combos).
usage: python3 -I -B ss526.py STATES.json S MODE OUT [noDistinct] [kmax=K] [deadline=SECONDS] [onlyY=r1,r2,..] [threads=N]"""
import sys, os, time, ctypes
import numpy as np
SRC = '/mnt/project-files/twobit10split_454/scripts/splitsieve454.py'
code = open(SRC).read()
assert code.rstrip().endswith('main()')
code = code.rstrip()[:-len('main()')]
NS = {'__name__': 'ss454_ro', '__file__': SRC}
exec(compile(code, SRC, 'exec'), NS)
LIB = ctypes.CDLL('/tmp/mitm526.so')
P = ctypes.c_void_p
LIB.mitm.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_uint64, P, ctypes.c_uint64, ctypes.c_int, P, P, P, ctypes.c_int, P, ctypes.c_int]
LIB.mitm.restype = ctypes.c_long
DEADLINE = max([float(a.split('=')[1]) for a in sys.argv[5:] if a.startswith('deadline=')] or [1e18])
NTH = max([int(a.split('=')[1]) for a in sys.argv[5:] if a.startswith('threads=')] or [4])
T0 = time.time()
STATS = dict(c_calls=0, c_time=0.0)
def run_split_c(state, X, Y, S, T, prs, mode, plant=None, cap=None):
    v = NS['v']; L7 = NS['L7']; globals_ = NS['globals_']
    (_, a1, m0, _), E, i0, F = state
    k = len(Y)
    if k > 5: return 'CAP', None
    if time.time() - T0 > DEADLINE: STATS['deadline'] = STATS.get('deadline', 0) + 1; return 'CAP', None   # logged as CAP = counted alive, never dead
    A = 1 + sum(3 ** x for x in list(E) + list(X))
    K2 = S + v(L7, 2) + 2; N2 = 2 ** K2
    keyp = [p for p, _, _, _ in prs][:4]
    R = N2
    for p in keyp: R *= p
    while R >= 2 ** 62:
        keyp = keyp[:-1]; R = N2
        for p in keyp: R *= p
    ver = [p for p, _, _, _ in prs if p not in keyp]
    def tab(r, mod):
        base = pow(3, r, mod); step = pow(3, L7, mod); out = np.empty(T, dtype=np.uint64); cur = base
        for t in range(T): out[t] = cur; cur = cur * step % mod
        return out
    if k:
        tabR = np.ascontiguousarray(np.concatenate([tab(r, R) for r in Y]))
        vmod = np.array(ver, dtype=np.uint64)
        vtab = np.ascontiguousarray(np.concatenate([tab(r, p) for p in ver for r in Y])) if ver else np.zeros(1, dtype=np.uint64)
    survivors = 0; sample = None
    gl = [(0, 0)] if plant is not None else globals_(state, A, mode)
    for mm, ii in gl:
        tg = {}
        if mode[0] == 'class': tg[N2] = (-A) % N2
        else: tg[N2] = (2 ** mode[1] * pow(3, -a1, N2) - A) % N2
        for p, o2, o3, need in prs:
            lhs = sum(pow(3, x, p) for x in plant) * pow(3, a1, p) % p if plant is not None else (1 + pow(2, mm % o2, p)) * pow(2, ii % o2, p) % p
            tg[p] = (lhs * pow(pow(3, a1, p), -1, p) - A) % p
        if k == 0:
            if all(tg[q] == 0 for q in tg):
                survivors += 1; sample = ((), mm, ii)
                if NS['FIRST']: return survivors, sample
            continue
        t = 0
        for q in [N2] + keyp:
            Mq = R // q; t = (t + tg[q] * Mq * pow(Mq, -1, q)) % R
        vtg = np.array([tg[p] for p in ver] or [0], dtype=np.uint64)
        smp = np.full(k, -1, dtype=np.int32)
        tc = time.time()
        f = LIB.mitm(k, T, R, tabR.ctypes.data_as(P), t, len(ver), vmod.ctypes.data_as(P), vtab.ctypes.data_as(P), vtg.ctypes.data_as(P), 1, smp.ctypes.data_as(P), NTH)
        STATS['c_calls'] += 1; STATS['c_time'] += time.time() - tc
        if f > 0:
            survivors += 1
            if sample is None: sample = (tuple(int(x) for x in smp), mm, ii)
            if NS['FIRST']: return survivors, sample
    return survivors, sample
NS['run_split'] = run_split_c
ONLYY = [tuple(sorted(int(x) for x in a.split('=')[1].split(','))) for a in sys.argv[5:] if a.startswith('onlyY=')]
if ONLYY:   # restrict to the listed lifted multisets (used for planted controls: the plant's own split only)
    _splits = NS['splits']
    NS['splits'] = lambda F, distinct=True: (xy for xy in _splits(F, distinct) if tuple(sorted(xy[1])) in ONLYY)
if __name__ == '__main__':
    NS['main']()
    print(f"# C join calls {STATS['c_calls']}, C time {STATS['c_time']:.1f} s, splits past the deadline (logged CAP) {STATS.get('deadline', 0)}, wall {time.time() - T0:.1f} s")
