#!/usr/bin/env python3
"""tree395.py -- Build 324/363's run-count tree driver, on the Build 395 engine (eng395: numpy base meet-in-the-middle at L_0,
C lifting kernel r5tree395 after it).  The tree logic (node types, ghost prefix 1110010, folds of alive nodes at depth KF over
p mod Lf, the all-ones fold at depth 20 over j mod 432) is 363's mode_RTREE, unchanged.
usage: tree395.py R KF KMAX TAG q c MODE      MODE = hot | cold    (env NPROC)"""
import sys, os, time, json
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/runfivetree395/scripts'); sys.path.insert(0, '/mnt/project-files/runfive363/scripts')
import eng395 as E5
import eng363 as E
import tree363 as T
RAW = '/mnt/project-files/runfivetree395/raw'
EFOLD = 20; KF5 = 12
PP = (1, 1, 1, 0, 0, 1, 0)
_ENG = {}
def _eng(q, c, mode):
    key = (q, c, mode)
    if key not in _ENG:
        if q == 3 and mode == 'hot': _ENG[key] = E5.Engine395(q=3, kap=1, stages=(36, 72, 144, 432), J=4, A=7, c=c, maxbits=59)
        elif q == 3: _ENG[key] = E5.Engine395(q=3, kap=1, stages=(72, 144, 432), J=5, A=6, c=c, maxbits=40)
        else: _ENG[key] = E5.Engine395(q=5, kap=2, stages=(60, 120, 240), J=4, A=6, c=c)
    return _ENG[key]
def rjob(args):
    bits, R, q, c, mode = args
    Es = T.boundaries(list(bits)); cn = len(Es)
    if cn > 2 * R - 1: return ('dead_count', bits, None)
    if cn == 2 * R - 1: return ('small', bits, None)
    if q == 3 and c == 1 and bits[:7] == PP: return ('ghost', bits, None)
    if cn == 0: return ('allones', bits, None)
    t = time.time(); res = T.run_node(_eng(q, c, mode), bits, R, q=q, c=c)
    return ('alive' if res['alive'] else 'dead', bits, dict(base=res['base'], t=round(time.time() - t, 2), ovf=res.get('overflow'), bad=res.get('recheck_bad', 0)))
def rfold(args):
    bits, p, R, q, c, tail, mode = args
    eng = _eng(q, c, mode)
    if tail:
        nov = (3 ** EFOLD - 1, 2 * 3 ** EFOLD) if q == 3 else E.dlog2_mod_qpow((q ** (KF5 + 1) - 1) // (q - 1), q, KF5)
        res = T.run_node(eng, (1,), R, q=q, c=c, extra=(p, +1), n_override=nov)
    else:
        k = len(bits) - 1; top = bits[-1]; s = +1 if top == 1 else -1
        Tv = sum(q ** i for i in range(k + 1) if bits[i]) * pow(c, -1, q ** (k + 1))
        res = T.run_node(eng, bits, R, q=q, c=c, extra=(p, s), n_override=E.dlog2_mod_qpow(Tv, q, k))
    return (bits, p, res['alive'], res['base'])
def main():
    import multiprocessing as mp
    R, KF, KMAX, TAG = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    q = int(sys.argv[5]); c = int(sys.argv[6]); mode = sys.argv[7]
    out = []
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s); open(f'{RAW}/{TAG}.txt', 'w').write('\n'.join(out) + '\n')
    t0 = time.time(); Lf = 432 if q == 3 else 240
    say(f'# R = {R} tree, base {q}, multiplier {c}, {mode}: fold alive nodes at depth {KF}; all-ones fold at depth {EFOLD if q == 3 else KF}; stages {_eng(q, c, mode).stages}')
    pool = mp.Pool(int(os.environ.get('NPROC', '3')))
    level = [(1,)]; k = 0; tally = {}; folds = []; ghosts = []; openl = []; allones_fold = None; slow = []; bad = 0; ovf = 0
    while level and k <= KMAX:
        res = pool.map(rjob, [(b, R, q, c, mode) for b in level], chunksize=1)
        nxt = []
        for st, bits, info in res:
            tally[st] = tally.get(st, 0) + 1
            if info: bad += info['bad']; ovf += bool(info['ovf'])
            if st == 'ghost': ghosts.append(bits)
            elif st == 'allones':
                if (q == 3 and k == EFOLD) or (q != 3 and k == KF): allones_fold = bits
                else: nxt += [bits + (0,), bits + (1,)]
            elif st == 'alive':
                if k >= KF: folds.append(bits)
                else: nxt += [bits + (0,), bits + (1,)]
            elif st == 'small':
                Es = T.boundaries(list(bits)); V = -1 + sum(s_ * q ** e for e, s_ in Es)
                if V > 0 and V % c == 0 and ((V // c) & (V // c - 1)) == 0: openl.append(('exact small solution', ''.join(map(str, bits))))
        say(f'level {k}: {len(level)} nodes; ' + ', '.join(f'{a} {b}' for a, b in sorted(tally.items())) + f'; next {len(nxt)}; folds {len(folds)}; ghosts {len(ghosts)}; overflow-alive {ovf}; recheck_bad {bad}  [{time.time() - t0:.0f}s]')
        level = nxt; k += 1
    for bits in level: openl.append(('unexpanded', ''.join(map(str, bits))))
    fres = []
    for bits in folds:
        kk = len(bits) - 1
        tasks = [(bits, (rho if rho > kk else rho + Lf), R, q, c, False, mode) for rho in range(Lf)]
        rr = pool.map(rfold, tasks, chunksize=4)
        al = [p % Lf for (_, p, a, _) in rr if a]
        say(f'fold {"".join(map(str, bits))}: residues alive {len(al)} {al[:12]}  [{time.time() - t0:.0f}s]')
        fres.append(dict(bits=''.join(map(str, bits)), alive=al))
        if al: openl.append(('fold', ''.join(map(str, bits)), al[:40]))
    if allones_fold is not None:
        if q != 3:
            maxv = max(E.vp(p_['o2'], q) for p_ in _eng(q, c, mode).pool); assert maxv <= KF
        tasks = [(allones_fold, Lf + rho, R, q, c, True, mode) for rho in range(Lf)]
        rr = pool.map(rfold, tasks, chunksize=4)
        al = [p % Lf for (_, p, a, _) in rr if a]
        say(f'all-ones fold (j mod {Lf}): residues alive {len(al)} {al[:12]}  [{time.time() - t0:.0f}s]')
        if al: openl.append(('allones', al[:40]))
    say(f'DONE: tally {tally}; ghost nodes {["".join(map(str, g)) for g in ghosts[:6]]}; open {len(openl)}; overflow-alive nodes {ovf}; recheck_bad {bad}  [{time.time() - t0:.0f}s]')
    for o in openl[:40]: say('  OPEN', o)
    json.dump(dict(tally=tally, folds=fres, ghosts=[''.join(map(str, g)) for g in ghosts], open=openl), open(f'{RAW}/{TAG}.json', 'w'), indent=1)
if __name__ == '__main__':
    main()
