#!/usr/bin/env python3
"""brute357.py -- independent check of the meet-in-the-middle: for random stage-1 queries (weight 6, and weight 9
queries with at most 5 free exponents) enumerate EVERY free multiset mod 36 directly and compare the hit sets; then
for random level-0 survivors enumerate every child at level 1 directly and compare with lift()."""
import sys, random, itertools, time
sys.path.insert(0, '/mnt/project-files/twobit69_357/scripts')
import numpy as np
import tb357 as E

def brute_hits(P, cls, Ef, i, lev=0):
    L, C2 = P.levels[lev]; ps = E.primes_at(L, C2); N = E.N_at(L)
    tg = P.targets(cls, Ef, i, ps, N); R, t = E.crt(tg)
    f = P.w - 1 - len(Ef)
    rows = E.msets(L, f); P3 = E.pow3_table(L, R)
    s = E.sums_mod(P3, rows, R)
    return {tuple(int(x) for x in rows[k]) for k in np.nonzero(s == t)[0]}

def mitm_hits(P, cls, Ef, i):
    st = E.stage1(P, [cls], log=lambda *a: None)
    return {fr for c, e, ii, fr in st if e == Ef and ii == i}

if __name__ == '__main__':
    rng = random.Random(3570); bad = 0; nq = 0; nh = 0
    for w, part, K in ((6, 'main', 25), (6, 'tail', 25), (9, 'main', 15), (9, 'tail', 15)):
        P = E.Problem(w)
        pool = E.main_classes(P, 0) if part == 'main' else E.tail_classes(P, 0)
        done = 0
        while done < K:
            cls = rng.choice(pool)
            lv = list(P.leaves(cls, 0))
            if not lv: continue
            Ef, i = rng.choice(lv)
            if w == 9 and 8 - len(Ef) > 5: continue
            a = brute_hits(P, cls, Ef, i); b = mitm_hits(P, cls, Ef, i)
            nq += 1; nh += len(a); done += 1
            if a != b: bad += 1; print('MISMATCH', w, cls, Ef, i, len(a), len(b))
    # queries known to have hits (taken from the stage-1 survivor lists)
    for w, part, K in ((6, 'main', 20), (6, 'tail', 20), (9, 'main', 10)):
        P = E.Problem(w)
        pool = E.main_classes(P, 0) if part == 'main' else E.tail_classes(P, 0)
        st = E.stage1(P, pool, log=lambda *a: None)
        qs = sorted({(c, e, i) for c, e, i, fr in st if not (w == 9 and 8 - len(e) > 5)}, key=repr)
        for cls, Ef, i in rng.sample(qs, min(K, len(qs))):
            a = brute_hits(P, cls, Ef, i); b = mitm_hits(P, cls, Ef, i)
            nq += 1; nh += len(a)
            if a != b: bad += 1; print('MISMATCH', w, cls, Ef, i, len(a), len(b))
    print(f'stage-1 brute force vs meet-in-the-middle: {nq} queries, {nh} brute-force hits, {bad} mismatches')
    # lift check: level 0 -> 1 by direct child enumeration
    bad = 0; ns = 0
    for w, part in ((6, 'main'), (9, 'tail')):
        P = E.Problem(w)
        cls = (E.main_classes(P, 0) if part == 'main' else E.tail_classes(P, 0))
        st = E.stage1(P, cls, log=lambda *a: None)
        sample = rng.sample(st, min(40, len(st)))
        L0, C20 = P.levels[0]; L, C2 = P.levels[1]
        ps = [p for p in E.primes_at(L, C2) if p not in E.primes_at(L0, C20)]; N = E.N_at(L)
        got = set(E.lift(P, sample, 1, log=lambda *a: None))
        want = set()
        for c, Ef, i, fr in sample:
            ich = [None] if w == 9 else [i + P.Mi(0) * t for t in range(P.Mi(1) // P.Mi(0))]
            for c2 in E.class_children(P, c, 1):
                for i2 in ich:
                    tg = P.targets(c2, Ef, i2, ps, N)
                    for ts in itertools.product(range(L // L0), repeat=len(fr)):
                        fr2 = tuple(sorted(x + L0 * t for x, t in zip(fr, ts)))
                        if all(sum(pow(3, x, M) for x in fr2) % M == tg[M] for M in tg):
                            want.add((c2, Ef, i2, fr2))
        ns += len(sample)
        if got != want: bad += 1; print('LIFT MISMATCH', w, part, len(got), len(want))
        print(f'lift check w={w} {part}: {len(sample)} level-0 survivors, {len(want)} children by direct enumeration, engine {len(got)}')
    print(f'lift brute force: {bad} mismatches')
