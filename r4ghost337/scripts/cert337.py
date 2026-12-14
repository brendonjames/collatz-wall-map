"""Build 337 E2: certified floor for the R = 4 two-pair ghost, using BOTH clocks.
Ghost:  2^(a+9) = 512 + 3^b3 - 3^a3 + 3^T - 3^a4,   7 <= a3 < b3 < a4 < T,   a = n - 8,   (G1) 2*3^(a3-1) | a, so a >= 1458.
Claim certified: no solution with n <= N.  Case split (complete):
  (A) a3 > A := max{a3 : 2*3^(a3-1) <= N}           ->  a >= 2*3^(a3-1) > N.
  (i)  a3 <= A, b3 >= M3:  mod 3^M3 the ghost reads 512*2^a = 512 - 3^a3, so a = r0(a3) mod 2*3^(M3-1), a >= r0(a3).
  (ii) b3 < M3 <= a4:      mod 3^M3: 512*2^a = 512 + 3^b3 - 3^a3, so a >= r(a3, b3).
  (iii) a4 < M3:           mod 2^(a+9) (a+9 >= 1467 >= M2+2): 3^T = 3^a4 + 3^a3 - 3^b3 - 512, so T = T0 mod 2^M2 (one class, or none if
                           the right side is not 1 or 3 mod 8). The smallest T > a4 in the class is Tmin; the next is >= 2^M2.
                           Size (G2): 3^T < 1.5 * 2^(a+9), so n = a + 8 > 1.5849*T - 1.6. Tmin is tested exactly if it is in range.
Every discrete log is verified by pow() (lib337).  Usage: cert337.py N_exponent M3 M2 out_tag"""
import sys, time, json
import multiprocessing as mp
sys.path.insert(0, '/mnt/project-files/r4ghost337/scripts')
from lib337 import dlog2_mod3k, dlog3_mod2k
from fractions import Fraction
from nm337 import test as nmtest
NEXP, M3, M2, TAG = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
N = 10 ** NEXP
A = 7
while 2 * 3 ** A <= N: A += 1          # 2*3^(A-1) <= N < 2*3^A
K = M2 + 2
assert K <= 1467
def nlow(T):      # rigorous lower bound for n given T: n > T*log2(3) - 1.6 ; use 1.5849 < log2 3
    return (15849 * T) // 10000 - 2
def exact_test(a3, b3, a4, T):
    V = 512 + 3 ** b3 - 3 ** a3 + 3 ** T - 3 ** a4
    if V <= 0 or V & (V - 1): return None
    return V.bit_length() - 1 - 9          # a
def job(a3):
    t0 = time.time(); M = 3 ** M3; inv512 = pow(512, -1, M)
    r0 = dlog2_mod3k((512 - 3 ** a3) * inv512 % M, M3)
    rmin = None; rarg = None
    for b3 in range(a3 + 1, M3):
        r = dlog2_mod3k((512 + 3 ** b3 - 3 ** a3) * inv512 % M, M3)
        if rmin is None or r < rmin: rmin, rarg = r, b3
    MK = 1 << K; P = [pow(3, x, MK) for x in range(M3)]
    ntup = dead8 = 0; tminlow = None; targ = None; cands = []
    for b3 in range(a3 + 1, M3):
        base = (P[a3] - P[b3] - 512) % MK
        for a4 in range(b3 + 1, M3):
            ntup += 1
            T0 = dlog3_mod2k((P[a4] + base) % MK, K)
            if T0 is None: dead8 += 1; continue
            Tm = T0 if T0 > a4 else T0 + (1 << M2)
            if nlow(Tm) <= N:
                cands.append((a3, b3, a4, Tm)); Tm += 1 << M2          # if Tm itself dies, the next member of the class
            if tminlow is None or Tm < tminlow: tminlow, targ = Tm, (b3, a4)
    return dict(a3=a3, r0=r0, rmin=rmin, rarg=rarg, ntup=ntup, dead8=dead8, tmin=tminlow, targ=targ, cands=cands, sec=time.time() - t0)
if __name__ == '__main__':
    t0 = time.time(); out = []
    def say(*a):
        s = ' '.join(map(str, a)); print(s, flush=True); out.append(s)
    say(f'# floor certificate: N = 10^{NEXP};  a3 <= A = {A} (2*3^(A-1) = {2*3**(A-1):.3e} <= N < 2*3^A);  M3 = {M3};  M2 = {M2} (2^M2 = {2**M2:.3e})')
    with mp.Pool(4) as pool:
        res = pool.map(job, list(range(A, 6, -1)), chunksize=1)
    res.sort(key=lambda d: d['a3'])
    tot = sum(d['ntup'] for d in res); d8 = sum(d['dead8'] for d in res)
    r0min = min(res, key=lambda d: d['r0']); rmn = min(res, key=lambda d: d['rmin']); tmn = min(res, key=lambda d: d['tmin'])
    cands = [c for d in res for c in d['cands']]
    say(f'(i)   b3 >= M3: min over a3 of r0(a3) = {r0min["r0"]:.4e} at a3 = {r0min["a3"]}  -> a >= that  (> N: {r0min["r0"] > N})')
    say(f'(ii)  b3 < M3 <= a4: min over (a3, b3) of r(a3, b3) = {rmn["rmin"]:.4e} at (a3, b3) = ({rmn["a3"]}, {rmn["rarg"]})  (> N: {rmn["rmin"] > N})')
    say(f'(iii) a4 < M3: tuples {tot}; dead mod 8 (right side 5 or 7 mod 8) {d8}; smallest admissible top Tmin = {tmn["tmin"]:.4e} at a3 = {tmn["a3"]}, (b3, a4) = {tmn["targ"]}')
    say(f'      implied n > {nlow(tmn["tmin"]):.4e} (killed candidates counted at their next class member); in-range candidates needing a direct test: {len(cands)}')
    hits = []; nexact = nbig = 0; dists = []; wins = 0; t1 = time.time()
    for i, (a3, b3, a4, T) in enumerate(cands):
        if T <= 40000:
            nexact += 1; a = exact_test(a3, b3, a4, T)
            line = f'      candidate {(a3, b3, a4, T)}: exact test -> {"SOLUTION a=" + str(a) if a is not None else "not a power of 2"}'
            if a is not None: hits.append((a3, b3, a4, T, a))
        else:
            nbig += 1; r = nmtest(T, 512 + 3 ** b3 - 3 ** a3 - 3 ** a4); dists.append(r['dist']); wins += len(r['window'])
            line = f'      candidate {(a3, b3, a4, T)}: non-materializing: size window for a+9 {r["window"]}, dist(T log2 3, Z) {r["dist"]:.4f}, residue passes {r["residues"]}, alive {r["alive"]}'
            if r['alive']: hits.append(('big', a3, b3, a4, T))
        if i < 6 or line.find('alive []') < 0 and line.find('not a power') < 0: say(line)
    if cands:
        say(f'      ... all {len(cands)} candidates: {nexact} exact tests, {nbig} non-materializing tests; size windows non-empty for {wins} of them;'
            f' min distance of T*log2(3) to an integer {min(dists) if dists else 0:.3e}; survivors {len(hits)}  [{time.time() - t1:.1f}s]')
    floor = min(2 * 3 ** A, r0min['r0'] + 8, rmn['rmin'] + 8, nlow(tmn['tmin']))   # killed candidates already moved to their next class member
    say(f'VERDICT: ghost solutions with n <= 10^{NEXP}: {len([h for h in hits if h[0] != "big"])} exact; unresolved big candidates: {len([h for h in hits if h[0] == "big"])}')
    say(f'effective certified floor (min of all branch bounds): n > {floor:.4e}')
    say('per-a3 rows: a3, r0, min r, tuples, dead8, Tmin, sec')
    for d in res: say(f'  {d["a3"]:4d}  {d["r0"]:.3e}  {d["rmin"]:.3e}  {d["ntup"]:7d}  {d["dead8"]:6d}  {d["tmin"]:.3e}  {d["sec"]:.1f}')
    say(f'[{time.time() - t0:.0f}s]')
    open(f'/mnt/project-files/r4ghost337/raw/{TAG}.txt', 'w').write('\n'.join(out) + '\n')
    json.dump(dict(N=NEXP, A=A, M3=M3, M2=M2, cands=[list(map(str, c)) for c in cands], hits=[list(map(str, h)) for h in hits]), open(f'/mnt/project-files/r4ghost337/raw/{TAG}.json', 'w'))
