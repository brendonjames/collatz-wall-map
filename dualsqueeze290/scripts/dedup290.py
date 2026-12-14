"""Build 290 P0.1 / E1: canonical-triple deduplication of Build 284's annihilator equations, and the push to higher R.
usage: python3 -I dedup290.py count R q          (count shapes / raw keys / canonical triples)
       python3 -I dedup290.py close R q [TL]     (close every canonical triple with Build 284's sieve; TL = time limit s)"""
import sys, os, math, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, '/mnt/project-files/complexity284/scripts')
import common284 as C
import e1b_284 as E1B

def canon(c1, E, F):
    g = math.gcd(math.gcd(c1, abs(E)), abs(F))
    c, e, f = c1 // g, E // g, F // g
    u = 0
    while c % 2 == 0: c //= 2; u += 1
    v = 0
    while e and e % 3 == 0: e //= 3; v += 1
    return (c, e, f), u, v

def shapes(R, q):
    eqs, T = E1B.equations(R, q, True)
    return eqs

def count(R, q):
    t0 = time.time()
    eqs = shapes(R, q)
    raw = set(); can = {}
    for (a, t_, pat, s, A, Top, c1, E, F) in eqs:
        raw.add((c1, E, F))
        k, u, v = canon(c1, E, F)
        can.setdefault(k, []).append((u, v))
    return eqs, raw, can, time.time() - t0

if __name__ == '__main__':
    mode = sys.argv[1]; R = int(sys.argv[2]); q = int(sys.argv[3])
    eqs, raw, can, dt = count(R, q)
    line = f'R = {R}, alphabet {{0..{q-1}}}: shapes {len(eqs)}, raw keys (c1,E,F) {len(raw)}, canonical triples {len(can)}; ' \
           f'collapse shapes/canonical = {len(eqs)/len(can):.2f}x, raw/canonical = {len(raw)/len(can):.2f}x ({dt:.0f}s to generate)'
    print(line, flush=True)
    out = [line]
    if mode == 'close':
        TL = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
        pool = C.harvest(3_000_000)
        t0 = time.time(); nopen = 0; kinds = {}; maxJ = maxK = 0; done = 0; opened = []
        maxshift_n = 0
        for k, shifts in can.items():
            if time.time() - t0 > TL: break
            cert = C.sieve_two_power(k[0], k[1], k[2], pool)
            done += 1
            if cert is None:
                nopen += 1; opened.append(k); continue
            assert C.verify_cert(k[0], k[1], k[2], cert, pool), k
            kinds[cert['kind']] = kinds.get(cert['kind'], 0) + 1
            maxJ = max(maxJ, cert['J']); maxK = max(maxK, cert['K'])
        line = (f'  closed {done - nopen}/{done} canonical triples of {len(can)} ({time.time()-t0:.0f}s); kinds {kinds}; '
                f'max J {maxJ}, max K {maxK}; open {nopen}')
        print(line, flush=True); out.append(line)
        for k in opened[:30]: out.append(f'   OPEN canonical {k}')
        # canonical closure for n' >= J, m' >= K  =>  original closure for n >= J - u >= J - maxu  (u >= 0): still n >= J
        out.append('  (a canonical certificate "no solution with n\' >= J, m\' >= K" covers every original shape with n >= J, m >= K, since n\' = n + u >= n, m\' = m + v >= m)')
    open(os.path.join(RAW, f'E1_{mode}_R{R}_q{q}.txt'), 'w').write('\n'.join(out) + '\n')
