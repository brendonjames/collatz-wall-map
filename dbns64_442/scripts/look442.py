# Build 442 E2: two-step lookahead {2,3}-unit decomposer of 2^n = 1 + sum of units, against the plain greedy.
# la2:  among the TOP closest units u below R, pick the one that minimises the remainder after ONE more greedy step on R - u.
# la2z: the same, but trailing zeros of each remainder are pulled into a running multiplier (2-adic pull), scoring the odd parts.
# Every decomposition is exact-sum checked.  usage: look442.py NLIST MODES TOP OUT
import sys, math, json, time
sys.dont_write_bytecode = True
import numpy as np
L3 = math.log2(3)
def lg(R):
    b = R.bit_length(); s = max(0, b - 60); return s + math.log2(R >> s)
def cands(R, top):
    """the TOP units 2^a 3^b <= R closest to R from below (exact a for each b)"""
    L = lg(R); B = int(L / L3)
    b = np.arange(B + 1); rest = L - b * L3; a = np.floor(rest); sl = rest - a
    idx = np.argsort(sl)[:top + 8] if top + 8 < B + 1 else np.arange(B + 1)
    out = []
    for i in idx:
        bb = int(b[i]); aa = int(a[i])
        for x in (aa + 1, aa, aa - 1):
            if x >= 0 and (3 ** bb << x) <= R: out.append((3 ** bb) << x); break
    return sorted(out, reverse=True)[:top]           # exact order: float slack only shortlists
def greedy_unit(R): return cands(R, 1)[0]
def odd(R):
    if R == 0: return 0, 0
    s = (R & -R).bit_length() - 1; return R >> s, s
def run(n, mode, top):
    R = 2 ** n - 1; M = 1; terms = [1]
    while R:
        if mode == 'greedy':
            u = greedy_unit(R); s = 0
        else:
            best = None
            for u in cands(R, top):
                r1 = R - u
                if r1 == 0: best = (-1, u); break
                if mode == 'la2z': r1, _ = odd(r1)
                if r1 == 0: best = (-1, u); break
                g = greedy_unit(r1); r2 = r1 - g
                if mode == 'la2z': r2, _ = odd(r2)
                key = r2.bit_length() + (lg(r2) - int(lg(r2)) if r2 else -1)
                if best is None or key < best[0]: best = (key, u)
            u = best[1]
        terms.append(u * M); rem = R - u
        if rem == 0: break
        if mode == 'la2z': rem, s = odd(rem); M <<= s
        R = rem
    assert sum(terms) == 2 ** n, (n, mode)
    return len(terms)
if __name__ == '__main__':
    NL = [int(x) for x in sys.argv[1].split(',')]; MODES = sys.argv[2].split(','); TOP = int(sys.argv[3]); OUT = sys.argv[4]
    out = []; res = []
    def say(s): out.append(s); print(s, flush=True)
    for n in NL:
        row = {'n': n}
        for mode in MODES:
            t0 = time.time(); w = run(n, mode, TOP); row[mode] = w
            say(f'n = {n} {mode}: w = {w}, n/w = {n / w:.3f} bits/term  [{time.time() - t0:.1f}s; exact sum check passed]')
        res.append(row)
    json.dump(res, open(OUT.replace('.txt', '.json'), 'w'))
    open(OUT, 'w').write('\n'.join(out) + '\n')
