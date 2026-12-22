"""Build 579 copy of 523's cone driver (only the /tmp paths changed, and one JSON/log file per L via SUFL). Build 523 E1 driver (483 driver with the engine swapped for cone523 and a chosen a + b split): the shadow-ray cone on the gcd >= 12 modulus set {72, 84, 96, 108, 120, 144} (78 and 90 dropped), s = 5..8.
For each L: key primes (|H_p| = 1, H_p = <2^R mod p>), K = their product capped below 2^62; the C engine lists every (e, X) with
X = Q_e (mod K); each candidate is re-checked on the 2-part and every lens prime p < 2^40 with |H_p| <= 2*10^6 (453's lens rule), and
finally exactly (T = 256 mod 3^L - 1 or not).  Survivors are compared with the reverse-carry families (zero offsets r = x - 13 mod L).
usage: cone523.py s a L1,L2,... outdir     (a = size of the stored multiset side)"""
import sys, os, json, time, subprocess
sys.dont_write_bytecode = True
from sympy import n_order
from math import gcd
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(ROOT, 'carryjump371', 'scripts'))
from lib341 import factor_3L
sys.path.insert(0, os.path.join(ROOT, 'ray16_483', 'scripts'))
from families483 import families
R = 1596218129234820
S = int(sys.argv[1]); AS = int(sys.argv[2]); LS = [int(x) for x in sys.argv[3].split(',')]; OUT = sys.argv[4]
log = []; say = lambda s: (log.append(s), print(s, flush=True))
res = {}
for L in LS:
    t0 = time.time(); M = 3 ** L - 1; F = factor_3L(L); v = F.get(2, 0)
    Q = [(3 ** 13 * ((3 ** e - 1) // 2)) % M for e in range(2 * L)]
    lens = []; key = []
    for p in F:
        if p == 2: continue
        o = n_order(2, p); h = o // gcd(o, R)
        if h == 1: key.append(p)
        if p >= 2 ** 40 or h > 2 * 10 ** 6: continue
        g = pow(2, R, p); H = set(); x = 256 % p
        for i in range(h): H.add(x); x = x * g % p
        lens.append((h / p, p, H))
    lens.sort(key=lambda t: t[0])
    K = 1
    for p in sorted(key, reverse=True):
        if K * p < 2 ** 62: K *= p
    fin = f'/tmp/b579_w/cone579_{L}_{S}.in'
    with open(fin, 'w') as f:
        f.write(f'{L} {S} {K}\n' + ' '.join(str(pow(3, a, K)) for a in range(L)) + '\n' + ' '.join(str(q % K) for q in Q) + '\n')
        flt = []
        NOF = os.environ.get('NOFILTER') == '1'
        if v and not NOF: flt.append((2 ** v, [0]))
        for _, p, H in lens:
            if not NOF and len(H) <= 200000 and len(flt) < 6: flt.append((p, sorted(H)))
        f.write(f'{len(flt)}\n')
        for p, H in flt:
            f.write(f'{p} {len(H)}\n' + ' '.join(map(str, H)) + '\n' + ' '.join(str(pow(3, a, p)) for a in range(L)) + '\n' + ' '.join(str((256 + q) % p) for q in Q) + '\n')
    r = subprocess.run([os.environ.get('CONE', '/tmp/b579_w/cone579'), fin, str(AS)], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='4'))
    cands = set()
    for l in r.stdout.splitlines():
        t = list(map(int, l.split())); cands.add((t[0], tuple(sorted(t[1:]))))
    surv = []
    for e, X in sorted(cands):
        Xv = sum(3 ** a for a in X); T = (256 + Q[e] - Xv) % M
        if v and T % (2 ** v): continue
        if all(T % p in H for _, p, H in lens): surv.append((e, list(X), T == 256 % M))
    non = [x for x in surv if not x[2]]
    fam = set()
    for t, e in families(S):
        fam.add((e, tuple(sorted((r + 13) % L for r in t))))
    ss = set((e, tuple(X)) for e, X, _ in surv)
    famL = set((e % (2 * L), X) for e, X in fam)
    res[str(L)] = dict(K=str(K), keyprimes=len(key), keybits=K.bit_length(), lenses=len(lens), cands=len(cands), surv=len(surv), offray=len(non),
                       fam=len(fam), surv_eq_fam=ss == famL, engine=r.stderr.strip())
    say(f'L = {L}: K {K.bit_length()} bits ({len(key)} key primes), {len(lens)} lenses; s = {S} (|Z| <= {9 + S}): key candidates {len(cands)}, lens survivors {len(surv)}, '
        f'OFF exact ray {len(non)}; survivors == the {len(fam)} reverse-carry families: {ss == famL}  [{time.time() - t0:.0f}s]  ({r.stderr.strip()})')
SUF = ('_nofilter' if os.environ.get('NOFILTER') == '1' else '') + os.environ.get('SUFL', '')
open(os.path.join(OUT, f'E1_cone_s{S}_split{AS}{SUF}.txt'), 'w').write('\n'.join(log) + '\n')
json.dump(res, open(os.path.join(OUT, f'E1_cone_s{S}_split{AS}{SUF}.json'), 'w'), indent=1)
