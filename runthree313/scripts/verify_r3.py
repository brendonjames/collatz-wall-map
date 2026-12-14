"""Build 313 independent verifier for R = 3 (written separately from r3engine; shares only the prime catalog file).
1. The (193, 257) ping-pong facts, re-derived, plus brute force.
2. Re-walk the trit tree from scratch; every node is classified by its own boundary count; nodes with >= 1 boundary
   are tested by a meet-in-the-middle join on one coset prime + pure-Python pow checks on every other prime,
   with lifting 72 -> 144 -> 432 done by explicit Python loops.  The all-ones ray at depth KF is folded mod 432.
usage: python3 -I verify_r3.py KF"""
import sys, json, math, itertools, time
import numpy as np
from multiprocessing import Pool
KF = int(sys.argv[1])
RAW = '/mnt/project-files/runthree313/raw'
out = []
def say(s):
    print(s, flush=True); out.append(s); open(f'{RAW}/E1_verify_KF{KF}.txt', 'w').write('\n'.join(out) + '\n')

def order(a, G, N):     # multiplicative order of a mod prime G, N = G - 1 factorizable by trial division
    o = N; m = N; q = 2; fac = []
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0: m //= q
        q += 1
    if m > 1: fac.append(m)
    for q in fac:
        while o % q == 0 and pow(a, o // q, G) == 1: o //= q
    return o

cat = json.load(open('/mnt/project-files/cosetsieve311/raw/P0_catalog.json'))
PR = []
for ent in cat.values():
    for p in ent['primes']:
        if 'o2' in p and p['G'] < 2 ** 59 and not p.get('big'):
            G = p['G']
            # re-derive the 3-order independently (G-1 trial division is fine up to ~1e12; for larger trust only checks)
            d = p['o3']; assert pow(3, d, G) == 1
            for q in (2, 3):
                if d % q == 0: assert pow(3, d // q, G) != 1
            assert pow(2, p['o2'], G) == 1
            PR.append((G, d, p['o2']))

def v2(x): return (x & -x).bit_length() - 1
def pingpong():
    assert order(3, 193, 192) == 16 and order(2, 193, 192) == 96
    assert order(2, 257, 256) == 16 and order(3, 257, 256) == 256
    for c in range(1, 2001):
        assert v2(3 ** c - 1) == (1 if c % 2 else v2(c) + 2)
    sols = [(a, y, c) for a in range(1, 401) for c in range(1, 401)
            for y in [None] if False]
    # brute force 2^9 (2^a - 1) = 3^y (3^c - 1), a, c <= 400
    hits = []
    for a in range(1, 401):
        L = 2 ** 9 * (2 ** a - 1)
        y = 0
        while L % 3 == 0: L //= 3; y += 1
        # need L = 3^c - 1
        c = (L + 1).bit_length()
        x = L + 1; cc = 0
        while x % 3 == 0: x //= 3; cc += 1
        if x == 1 and cc >= 1 and y > 6: hits.append((a, y, cc))
    return hits

def tri_bounds(bits):
    out = []
    for j in range(1, len(bits)):
        if bits[j - 1] != bits[j]: out.append((j, +1 if bits[j - 1] == 1 else -1))
    return out

def nmod(bits):
    k = len(bits) - 1; q = 3 ** (k + 1)
    T = sum(3 ** j for j, b in enumerate(bits) if b) % q
    # brute-force discrete log by stepping in the cyclic group of order 2*3^k (independent of the engine's lifting)
    m = 2 * 3 ** k
    if m <= 2 * 3 ** 9:
        x = 1
        for n in range(m):
            if x == T: return n, m
            x = x * 2 % q
        raise ValueError
    # larger: lift one trit at a time from the brute-forced level-9 answer
    n, mm = nmod(bits[:10])
    for j in range(10, k + 1):
        qq = 3 ** (j + 1)
        n = [n + t * mm for t in range(3) if pow(2, n + t * mm, qq) == T % qq][0]; mm *= 3
    return n, mm

SG = [1, -1, 1, -1, 1]
def coset_ok(G, o2, nstar, mod, X):
    M = math.gcd(mod, o2)
    if X % G == 0: return False
    return pow(X * pow(pow(2, (nstar + 1) % M, G), -1, G) % G, o2 // M, G) == 1

def node_dead(args):
    Kfix, fs, nstar, mod = args
    f = len(fs)
    L1 = 72
    # MITM join on the best prime with d | 72 and small coset
    best = None
    for G, d, o2 in PR:
        if 72 % d: continue
        M = math.gcd(mod, o2); C = o2 // M
        if C > 2 * 10 ** 5: continue
        if best is None or C / G < best[0]: best = (C / G, G, d, o2)
    _, G, d, o2 = best
    M = math.gcd(mod, o2)
    g = pow(2, M, G); x0 = pow(2, (nstar + 1) % M, G)
    Cset = np.sort(np.array([x0 * pow(g, i, G) % G for i in range(o2 // M)], dtype=np.int64))
    K = (sum(s * pow(3, e, G) for e, s in Kfix) - 1) % G
    h = f // 2
    def side(idx):
        tups = list(itertools.product(range(L1), repeat=len(idx)))
        vals = np.array([sum(fs[i] * pow(3, t[j], G) for j, i in enumerate(idx)) % G for t in tups], dtype=np.int64) if tups and idx else np.zeros(1, dtype=np.int64)
        return tups if idx else [()], vals
    At, Av = side(list(range(h))); Bt, Bv = side(list(range(h, f)))
    Av = (Av + K) % G
    o = np.argsort(Bv); Bs = Bv[o]
    cand = []
    for i in range(len(Av)):
        q = (Cset - Av[i]) % G
        lo = np.searchsorted(Bs, q, 'left'); hi = np.searchsorted(Bs, q, 'right')
        for a, b in zip(lo.tolist(), hi.tolist()):
            for j in o[a:b].tolist(): cand.append(At[i] + Bt[j])
    # filter: 2^5 and every prime with d | 72 by pow
    def passes(t, L, J):
        q = 2 ** J
        if (sum(s * pow(3, e, q) for e, s in Kfix) - 1 + sum(s * pow(3, x, q) for s, x in zip(fs, t))) % q: return False
        for G2, d2, o22 in PR:
            if L % d2: continue
            X = (sum(s * pow(3, e, G2) for e, s in Kfix) - 1 + sum(s * pow(3, x, G2) for s, x in zip(fs, t))) % G2
            if not coset_ok(G2, o22, nstar, mod, X): return False
        return True
    surv = [t for t in cand if passes(t, 72, 5)]
    for L, J, prevL in ((144, 6, 72), (432, 6, 144)):
        r = L // prevL
        surv = [tuple(x + prevL * l for x, l in zip(t, lf)) for t in surv for lf in itertools.product(range(r), repeat=f)]
        surv = [t for t in surv if passes(t, L, J)]
        if len(surv) > 50000: return False, len(surv)
    return len(surv) == 0, len(surv)

if __name__ == '__main__':
    t0 = time.time()
    hits = pingpong()
    say(f'ping-pong facts: ord_193(3) = 16, ord_193(2) = 96, ord_257(2) = 16, ord_257(3) = 256, v2(3^c - 1) law for c <= 2000: OK; brute force a, c <= 400: {hits}')
    pool = Pool(4)
    level = [(1,)]; k = 0; tally = {}; folds = []
    while level:
        jobs = []; meta = []
        nxt = []
        for bits in level:
            Es = tri_bounds(bits); c = len(Es)
            if c > 5: tally['too many boundaries'] = tally.get('too many boundaries', 0) + 1; continue
            if c == 5: tally['small n'] = tally.get('small n', 0) + 1; continue
            if bits[:7] == (1, 1, 1, 0, 0, 1, 0): tally['ping-pong'] = tally.get('ping-pong', 0) + 1; continue
            if c == 0:
                if k >= KF: folds.append(bits)
                else: nxt += [bits + (0,), bits + (1,)]
                tally['all-ones'] = tally.get('all-ones', 0) + 1; continue
            ns, mod = nmod(bits)
            if 2 * 3 ** k < 2 * 3 ** 6:      # too shallow for a sharp lens: expand without testing (sound)
                nxt += [bits + (0,), bits + (1,)]; tally['expanded untested'] = tally.get('expanded untested', 0) + 1; continue
            jobs.append((Es, SG[c:], ns, mod)); meta.append(bits)
        res = pool.map(node_dead, jobs, chunksize=1)
        for bits, (dead, ns_) in zip(meta, res):
            if dead: tally['dead'] = tally.get('dead', 0) + 1
            elif k >= KF: folds.append(bits); tally['fold'] = tally.get('fold', 0) + 1
            else: nxt += [bits + (0,), bits + (1,)]; tally['alive'] = tally.get('alive', 0) + 1
        say(f'level {k}: {len(level)} nodes, tally {tally}  [{time.time()-t0:.0f}s]')
        level = nxt; k += 1
    for bits in folds:
        ns, mod = nmod(bits); Es = tri_bounds(bits); c = len(Es)
        s = 1 if bits[-1] == 1 else -1
        res = pool.map(node_dead, [(Es + [(r, s)], SG[c + 1:], ns, mod) for r in range(432)], chunksize=2)
        alive = [r for r, (d_, _) in enumerate(res) if not d_]
        say(f'fold {"".join(map(str, bits))}: residues alive {len(alive)} {alive[:20]}  [{time.time()-t0:.0f}s]')
    say('VERIFY DONE')
