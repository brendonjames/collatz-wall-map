"""Build 313 E1: close R runs of 1-trits for 2^n in C_3 (n > 8) by a trit tree + coset lens + ray folds.
usage: python3 -I runthree313.py R KF KMAX TAG [CM]
  - every node with >= 1 known boundary is sieved by r3engine.sieve (stages 72 -> 144 -> 432);
  - PROVED prune: prefix 1110010 (b1, a2, b2) = (3, 5, 6) is the one-pair n = 8 ghost, dead for n > 8 (Build 302 E1.5, re-checked in P0);
  - nodes with all boundaries known are small n (2^n < 3^(k+1)), dead by the census (no 2^n in C_3 for 8 < n <= 10^11);
  - an alive node B at depth >= KF is folded: its descendants are exactly the nodes B c^(p-k-1) (1-c), p > k (c = top trit),
    each with a new boundary at p; the lens sees p only mod 432, so 432 residue runs cover all p > k at once."""
import sys, time, json, multiprocessing as mp
sys.path.insert(0, '/tmp/b313')
import r3engine as E
if len(sys.argv) > 7 and sys.argv[7] == 'b5':
    import r5engine as E      # base-5 {0,1} control: 2^(n+2) + 1 = sum +-5^e
R, KF, KMAX, TAG = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
CMv = int(sys.argv[5]) if len(sys.argv) > 5 else 1
COLD = len(sys.argv) > 6 and sys.argv[6] == 'cold'
if COLD:      # cold configuration: different stage ladder, reversed prime order, smaller coset tables (more pow-path tests), fresh caches
    E.STAGES = [(144, 6), (432, 6)]
    E.PRIMES = E.PRIMES[::-1]
    E.TABLE_MAX[0] = 10 ** 5
E.CM[0] = CMv
SIGNS = [(+1 if i % 2 == 0 else -1) for i in range(2 * R - 1)]
PP = (1, 1, 1, 0, 0, 1, 0)
RAW = '/mnt/project-files/runthree313/raw'
out = []
def say(s):
    print(s, flush=True); out.append(s)
    open(f'{RAW}/{TAG}.txt', 'w').write('\n'.join(out) + '\n')

def job(bits):
    Es = E.boundaries(list(bits)); c = len(Es)
    if c > 2 * R - 1: return ('dead_count', bits, None)
    if c == 2 * R - 1: return ('small', bits, None)
    if R == 3 and CMv == 1 and E.__name__ == 'r3engine' and bits[:7] == PP: return ('pingpong', bits, None)
    if 2 * R - 1 - c >= 6 or c == 0: return ('unsieved', bits, None)   # all-ones prefix or >= 6 free: expanded only
    ns, mod = E.nclass(bits); st = {}
    alive, surv = E.sieve(Es, SIGNS[c:], ns, mod, stats=st)
    return ('alive' if alive else 'dead', bits, {k: v[0] for k, v in st.items()})

def foldjob(args):
    bits, r = args
    k = len(bits) - 1; c_ = bits[-1]
    Es = E.boundaries(list(bits)); c = len(Es)
    s = +1 if c_ == 1 else -1
    assert SIGNS[c] == s
    ns, mod = E.nclass(bits)
    Kfix = Es + [(r, s)]
    if c + 1 == 2 * R - 1:      # fully determined: value check through the lens only
        pass
    alive, surv = E.sieve(Kfix, SIGNS[c + 1:], ns, mod)
    return (bits, r, alive, None if surv is None else surv[:3].tolist())

if __name__ == '__main__':
    t0 = time.time()
    say(f'# Build 313 R = {R} tree, KF = {KF}, KMAX = {KMAX}, multiplier {CMv}; stages {E.STAGES}; {len(E.PRIMES)} catalog primes')
    level = [(1,)]; k = 0
    tally = {}; folded = []; openl = []
    pool = mp.Pool(4)
    while level:
        res = pool.map(job, level, chunksize=1)
        nxt = []
        for st, bits, info in res:
            tally[st] = tally.get(st, 0) + 1
            if st in ('alive', 'unsieved'):
                ff = 2 * R - 1 - len(E.boundaries(list(bits)))
                if k >= KF and ff - 1 >= 5: openl.append(bits)
                elif k >= KF: folded.append(bits)
                else: nxt += [bits + (0,), bits + (1,)]
        say(f'level {k}: {len(level)} nodes; ' + ', '.join(f'{a} {b}' for a, b in sorted(tally.items())) + f'; next {len(nxt)}; folds queued {len(folded)}  [{time.time()-t0:.0f}s]')
        level = nxt; k += 1
    say(f'tree done: tally {tally}; folds {len(folded)}; open {len(openl)}  [{time.time()-t0:.0f}s]')
    # folds
    fold_res = []
    for item in folded:
        bits = item
        tasks = [(bits, r) for r in range(E.STAGES[-1][0])]
        rr = pool.map(foldjob, tasks, chunksize=4)
        alive_r = [r for (_, r, a, _) in rr if a]
        if alive_r: openl.append(('fold', ''.join(map(str, bits)), alive_r[:50]))
        say(f'fold {"".join(map(str, bits))} (depth {len(bits)-1}): residues mod {E.STAGES[-1][0]} alive: {len(alive_r)} {alive_r[:20]}  [{time.time()-t0:.0f}s]')
        fold_res.append(dict(bits=''.join(map(str, bits)), alive=alive_r))
    json.dump(dict(tally=tally, folds=fold_res, open=[(''.join(map(str, b)) if isinstance(b, tuple) and b and isinstance(b[0], int) else b) for b in openl]), open(f'{RAW}/{TAG}.json', 'w'), indent=1)
    say(f'DONE  [{time.time()-t0:.0f}s]')
