# Build 363 P0.2: minimal prime core for the R = 4 two-pair ghost  2^9(2^a - 1) = 3^x1(3^c1 - 1) + 3^x2(3^c2 - 1),
# with 6 | a (G1, a >= 1458) and the depth-10 2-adic lens (left side -512 mod 1024).
# Kill test for a prime set S: clock E(S) = lcm(256, ord2(p), ord3(p) : p in S); a runs over a = 0 mod gcd(E, 1458)
# (the part of G1 a clock can see), optionally pre-filtered by the verdict of a sub-clock E' | E using the primes of S
# that are lenses at E' (every survivor mod E projects to a survivor mod E', so the prefilter loses nothing).
import subprocess, sys, os, json, time
from math import gcd
from sympy import n_order
B = '/tmp/b361/r4min363'; RAW = '/mnt/project-files/runfive363/raw/'
ALL = [5, 7, 11, 13, 17, 31, 41, 61, 97, 193, 241, 257, 641, 769, 7681, 15361]
ORD = {p: (n_order(2, p), n_order(3, p)) for p in ALL}
def lcm(a, b): return a * b // gcd(a, b)
def clock(S):
    E = 256
    for p in S: E = lcm(E, lcm(*ORD[p]))
    return E
def run(E, S, alist, threads=1):
    if not alist: return 0, [], 'empty a-list'
    r = subprocess.run([B, str(E), '10', '1', '1', '512', 'list:' + ','.join(map(str, alist)), ','.join(map(str, S))], capture_output=True, text=True,
                       env=dict(os.environ, OMP_NUM_THREADS=str(threads)))
    out = r.stdout; surv = int(out.split('survivors ')[1].split(';')[0]); al = []
    for ln in out.splitlines():
        if ln.strip().startswith('alive a:'): al = [int(t) for t in ln.split(':')[1].split()]
    return surv, sorted(al), out.strip().splitlines()[0]
def alist_for(E): s = gcd(E, 1458); return list(range(0, E, s))
def kill_test(S, log):
    """exact survivor count at E(S); prefilter by every proper sub-clock in a small ladder"""
    E = clock(S); al = alist_for(E)
    for Ep in sorted({d for d in (256, 768, 1280, 1920, 2304, 3840) if E % d == 0 and d < E and d % 256 == 0}):
        Sp = [p for p in S if Ep % lcm(*ORD[p]) == 0]
        if not Sp: continue
        alp = alist_for(Ep); alp = [a for a in alp if any(a == b % Ep for b in al)]
        s, alive, _ = run(Ep, Sp, alp); alive = set(alive)
        al = [a for a in al if a % Ep in alive]
        log(f'    prefilter E\'={Ep} primes {Sp}: survivors {s}, alive a {len(alive)} -> a-list at E={E}: {len(al)}')
        if not al: return 0, E, []
    s, alive, line = run(E, S, al); log(f'    E={E} primes {S}: survivors {s}; alive a {alive[:12]}')
    return s, E, alive
def trace(S, log):
    E = clock(S); al = alist_for(E); on = []
    log(f'collapse trace at E = {E}: a over {len(al)} residues (a = 0 mod {gcd(E, 1458)}), depth-10 2-adic lens always on')
    s, alive, _ = run(E, [], al, threads=int(os.environ.get('TH', '1'))) if False else (None, None, None)
    for p in S:
        on.append(p); s, alive, _ = run(E, on, al, threads=int(os.environ.get('TH', '1')))
        log(f'  + {p}: survivors {s}, alive a-residues {len(alive)}')
if __name__ == '__main__' and len(sys.argv) > 1:
    out = []; t0 = time.time(); tag = sys.argv[1]
    def log(s): out.append(s); print(s, flush=True); open(RAW + f'P02_{tag}.txt', 'w').write('\n'.join(out) + '\n')
    if tag == 'core1280':
        S = [5, 11, 17, 41, 257, 641]; s, E, _ = kill_test(S, log); log(f'start set {S}: E={E}, survivors {s}')
        for p in list(S):
            T = [q for q in S if q != p]
            if clock(T) % 256: continue
            s, E, _ = kill_test(T, log); log(f'  drop {p}: E={E}, survivors {s} -> {"DROPPED" if s == 0 else "KEPT"}')
            if s == 0: S = T
        log(f'core at the small clock: {S}, E = {clock(S)}')
        for p in S:
            T = [q for q in S if q != p]; s, E, _ = kill_test(T, log); log(f'  minimality: drop {p} -> survivors {s} at E={E}')
        json.dump({'core': S, 'E': clock(S)}, open(RAW + 'P02_core1280.json', 'w'))
    if tag == 'trace':
        S = [int(t) for t in sys.argv[2].split(',')]; trace(S, log)
    sys.exit(0)
if __name__ == '__main__':
    out = []; t0 = time.time()
    def log(s): out.append(s); print(s, flush=True); open(RAW + 'P02_core.txt', 'w').write('\n'.join(out) + '\n')
    log(f'orders (ord2, ord3): {ORD}')
    S = list(ALL); s, E, _ = kill_test(S, log); log(f'full set: E={E}, survivors {s}')
    order = sorted(ALL, key=lambda p: (-lcm(*ORD[p]) % 768 == 0, -p))   # try primes that need the 5-part first, then largest
    order = [p for p in ALL if 768 % lcm(*ORD[p])] + [p for p in reversed(ALL) if 768 % lcm(*ORD[p]) == 0]
    log(f'deletion order: {order}')
    for p in order:
        T = [q for q in S if q != p]; s, E, _ = kill_test(T, log)
        log(f'  drop {p}: E={E}, survivors {s} -> {"DROPPED (still killed)" if s == 0 else "KEPT (needed)"}  [{time.time() - t0:.0f}s]')
        if s == 0: S = T
    log(f'greedy core: {S} ({len(S)} primes), clock E = {clock(S)}')
    # minimality: every single deletion revives survivors
    for p in S:
        T = [q for q in S if q != p]; s, E, _ = kill_test(T, log); log(f'  minimality check drop {p}: survivors {s} at E={E}')
    json.dump({'core': S, 'E': clock(S)}, open(RAW + 'P02_core.json', 'w'))
