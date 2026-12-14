# Build 398 E2: greedy vs hybrid {2,3}-unit decomposers of 2^n = 1 + sum of units.
# greedy: subtract the largest unit u <= R.  h2: among the TOP closest units below R pick the one maximising log2 R - log2 R',
# R' = (R - u) / 2^v2(R - u) (the free trailing zeros are pulled into a running multiplier).  h23: also pull out 3^v3(R - u).
import sys, math, json, time
sys.dont_write_bytecode = True
import numpy as np
L3 = math.log2(3)
def lg(R):
    b = R.bit_length(); s = max(0, b - 60); return s + math.log2(R >> s)
def cands(R, top):
    L = lg(R); B = int(L / L3)
    b = np.arange(B + 1); rest = L - b * L3; a = np.floor(rest); sl = rest - a
    idx = np.argsort(sl)[:top]
    out = []
    for i in idx:
        bb = int(b[i]); aa = int(a[i])
        for x in (aa + 1, aa, aa - 1):          # float guard: take the exact largest a with 2^a 3^b <= R
            if x >= 0 and (3 ** bb << x) <= R: out.append(((3 ** bb) << x, x, bb)); break
    return out
def v(n, p):
    c = 0
    while n % p == 0: n //= p; c += 1
    return c
def run(n, mode, top=48):
    R = 2 ** n - 1; M = 1; terms = [1]; steps = 0
    while R:
        if mode == 'greedy':
            u = max(cands(R, 16))[0]; rem = R - u; s = t = 0
        else:
            best = None
            for u, a, b in cands(R, top):
                rem = R - u
                if rem == 0: best = (float('inf'), u, 0, 0); break
                s = (rem & -rem).bit_length() - 1
                t = v(rem >> s, 3) if mode == 'h23' else 0
                Rp = (rem >> s) // 3 ** t
                sc = lg(R) - (lg(Rp) if Rp > 0 else -1)
                if best is None or sc > best[0]: best = (sc, u, s, t)
            _, u, s, t = best; rem = R - u
        terms.append(u * M); steps += 1
        if rem == 0: break
        R = (rem >> s) // 3 ** t; M = M * (2 ** s) * 3 ** t
    assert sum(terms) == 2 ** n, (n, mode)
    return len(terms), terms
if __name__ == '__main__':
    out = []; res = []
    def say(s): out.append(s); print(s, flush=True)
    for n in [int(x) for x in sys.argv[1].split(',')]:
        row = {'n': n}
        for mode in sys.argv[2].split(','):
            t0 = time.time(); w, T = run(n, mode)
            pos = all(x > 0 for x in T)
            row[mode] = w
            say(f'n = {n} {mode}: w = {w}, n/w = {n / w:.3f} bits/term, h/w = {n * math.log(2) / w:.3f}; exact sum check passed; all terms positive {pos}; distinct terms {len(set(T))}  [{time.time() - t0:.1f}s]')
        res.append(row)
    json.dump(res, open(sys.argv[3] + '.json', 'w'))
    open(sys.argv[3] + '.txt', 'w').write('\n'.join(out) + '\n')
