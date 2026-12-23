"""Build 608 copy of coweight12full_453/scripts/tailbatch453.py: only RAW (this build's raw/) and the default SCO (13) differ.
Original docstring:
Build 453 E2: batched co-weight 12 tail on shadowray399's split engine (one_co399 / scoeng399 / eng324, all imported read-only,
bytecode off; nothing is written outside coweight12full_453).
Batching lemma (PROVED, checked live below): in the tail node the fixed zero j enters the engine only through Kmod = -1 - 2*3^j
modulo the base primes, the stage-36 lens primes and 2^J = 16.  Every one of those moduli G has ord_G(3) | 36 (asserted), so
the whole stage-36 computation (base rows, stage-36 filter, survivors) is identical for all j in one class mod 36.
So: run each of the 36 representatives j = 432 + rho (rho = 0..35) through stage 36 ONLY.  A representative with no stage-36
survivor kills its whole class: the 12 tail residues rho, rho+36, ..., rho+396 mod 432.
usage:  SCO=12 tailbatch453.py REP | EQUIV rho1,rho2,.. | PLANT k"""
import os, sys, json, time, random
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '13')
sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
import multiprocessing as mp
import one_co399 as O
E = O.E
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
def eng36(c=1):
    e = O.eng(c)                      # same pool as the full hot tail engine (stages 36, 72, 144, 432)
    if not hasattr(e, '_full'): e._full = list(e.stages)
    return e
def run36(fixed, const, groups, split, n_res, n_mod, c=1):
    e = eng36(c); e.stages = [36]
    try: return e.run(fixed, const, groups, split, n_res, n_mod)
    finally: e.stages = list(e._full)
def tail_args(j):
    r = O.S - 1; h = (r + 1) // 2; g = r - h
    return [(-2, j)], -1, [(-2, h), (-2, g), (1, 1)], ([(-2, h)], [(-2, g), (1, 1)]), 3 ** O.EFOLD - 1, 2 * 3 ** O.EFOLD
def check_lemma():
    e = eng36(); cls = e.classes(3 ** O.EFOLD - 1, 2 * 3 ** O.EFOLD); Mn = cls[0][1]
    bp = e.base_primes(36, Mn); used = set(p['G'] for p in bp)
    l36 = [p for p in e.pool if 36 % p['d'] == 0 and p['G'] not in used]
    Gs = [p['G'] for p in bp] + [p['G'] for p in l36] + [2 ** e.J]
    assert all(pow(3, 36, G) == 1 for G in Gs)
    return len(bp), len(l36), [p['G'] for p in bp]
def repjob(rho):
    t = time.time(); r = run36(*tail_args(432 + rho))
    return dict(rho=rho, alive36=r['alive'], base=r['base'], nalive=r['nalive'], killed={str(a): b for a, b in r['killed'].items()}, t=round(time.time() - t, 1), rss=O.rss())
def fulljob(rho):
    t = time.time(); r = O.node(None, None, tail=432 + rho)
    return dict(rho=rho, alive=r['alive'], base=r['base'], killed={str(a): b for a, b in r['killed'].items()}, t=round(time.time() - t, 1))
def plantjob(seed):
    rnd = random.Random(453 + seed); S = O.S
    while True:
        j = rnd.randint(O.EFOLD + 1, O.EFOLD + 25); D = rnd.randint(j + S + 1, j + S + 25)
        Z = sorted([j] + rnd.sample(range(j + 1, D), S - 1))
        X = 3 ** D - 1 - 2 * sum(3 ** z for z in Z); v = E.vp(X, 2)
        if v >= 7: break
    c = X >> v; n = v - 1
    assert c * 2 ** (n + 1) + 1 + 2 * sum(3 ** z for z in Z) == 3 ** D and c > 1
    T = sum(3 ** i for i in range(O.EFOLD + 1)) * pow(c, -1, 3 ** (O.EFOLD + 1)) % 3 ** (O.EFOLD + 1)
    n_res, n_mod = E.dlog2_mod_qpow(T, 3, O.EFOLD)
    assert (n - n_res) % n_mod == 0
    fx, const, groups, split, _, _ = tail_args(j)
    t = time.time(); r = run36(fx, const, groups, split, n_res, n_mod, c=c)
    return dict(seed=seed, c=c, n=n, D=D, Z=Z, alive36=r['alive'], base=r['base'], nalive=r['nalive'], t=round(time.time() - t, 1))
if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time(); out = []
    def say(s): print(s, flush=True); out.append(s); open(f'{RAW}/E2_{mode}.txt', 'w').write('\n'.join(out) + '\n')
    nb, nl, bpG = check_lemma()
    say(f'# co-weight s = {O.S}, EFOLD {O.EFOLD}; batching lemma: {nb} base primes {bpG} + {nl} stage-36 lens primes + 2^{O.eng().J}: all have 3-clock | 36 (asserted)')
    pool = mp.Pool(int(os.environ.get('COPOOL', 4)))
    if mode == 'REP':
        dead = 0
        for r in pool.imap(repjob, range(36), chunksize=1):
            dead += not r['alive36']
            say(f"  rho = {r['rho']:2d} (class of 12 tail residues): stage-36 {'SURVIVORS ' + str(r['nalive']) if r['alive36'] else 'all dead'}; base {r['base']} kills {r['killed']} [{r['t']}s, {r['rss']} MB]")
        say(f'DONE: {dead}/36 classes dead at stage 36 => {12 * dead}/432 tail residues dead  ({time.time() - t0:.0f}s)')
    elif mode == 'EQUIV':
        for r in pool.imap(fulljob, [int(x) for x in sys.argv[2].split(',')], chunksize=1):
            say(f"  full engine j = {r['rho']} mod 432 (class {r['rho'] % 36}): {'ALIVE' if r['alive'] else 'dead'} base {r['base']} kills {r['killed']} [{r['t']}s]")
    elif mode == 'PLANT':
        for r in pool.imap(plantjob, range(1, int(sys.argv[2]) + 1), chunksize=1):
            say(f"  plant {r['seed']}: c = {r['c']}, n = {r['n']}, D = {r['D']}, zeros {r['Z']}: stage-36 {'ALIVE (' + str(r['nalive']) + ' rows)' if r['alive36'] else 'DEAD'} base {r['base']} [{r['t']}s]")
    pool.close()
