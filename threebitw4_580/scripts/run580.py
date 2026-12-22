"""Build 580 driver: stage B of the three-bit weight-4 shape equation (the same shape 456/487/527/548 call stage A, o = 2)
        3^a + 3^c + 3^b + 3^d = 2^i + 2^j + 2^k,   a, b odd, c, d even, i <= j <= k, exactly one of i, j, k odd,
with every trit exponent in [0, 2^K).  Stage A is the part with i >= T = K + 2 (all three 2-exponents large).  Stage B is the rest,
split by s = how many of i, j, k are below T:
  s = 1: i = m < T <= j <= k.  The 2-adic target of P + Q is 2^m (mod 2^T); the lens set is {2^m + 2^j + 2^k mod N3 : j <= k mod 64, parity}.
  s = 2: i <= j < T <= k.  Target 2^i + 2^j; lens set {2^i + 2^j + 2^k mod N3 : k mod 64, parity}.
  s = 3: all below T.  Then V < 3 * 2^T, so every trit exponent is tiny: brute force.
Mod 8 pin: P = 3^odd + 3^even = 3 + 1 = 4 (mod 8) on each side, so P + Q = 0 (mod 8), so the small part must be 0 mod 8 whenever the
large part is a multiple of 2^T.  That kills s = 1 with m <= 2 and s = 2 unless i = j = 2 or 3 <= i <= j.
Every three-lens survivor is then decided EXACTLY: D = V - (small part) must be a sum of 3 - s powers of 2, each >= T, with the parity rule.
usage: run580.py K ENGINE OUTDIR [THREADS]"""
import sys, os, subprocess, time, json
sys.dont_write_bytecode = True
K = int(sys.argv[1]); ENG = sys.argv[2]; OUT = sys.argv[3]; TH = sys.argv[4] if len(sys.argv) > 4 else '4'
T = K + 2; N3 = 65537 * 641 * 6700417; W = 1 << K
os.makedirs(OUT, exist_ok=True); TMP = os.path.dirname(ENG)
log = []; say = lambda s: (log.append(s), print(s, flush=True))
def one_odd(*e): return sum(x & 1 for x in e) == 1
def jset_s1(m): return sorted({(pow(2, m, N3) + pow(2, j, N3) + pow(2, k, N3)) % N3 for j in range(64) for k in range(j, 64) if one_odd(m, j, k)})
def jset_s2(i, j): return sorted({(pow(2, i, N3) + pow(2, j, N3) + pow(2, k, N3)) % N3 for k in range(64) if one_odd(i, j, k)})
def exact(a, c, b, d, small):
    """all (i, j, k) completing the small exponents to an exact solution, every completed exponent >= T"""
    V = 3 ** a + 3 ** c + 3 ** b + 3 ** d; D = V - sum(2 ** e for e in small); r = 3 - len(small); sols = []
    if D <= 0: return sols
    if r == 1:
        if D & (D - 1) == 0:
            k = D.bit_length() - 1
            if k >= T: sols.append(tuple(sorted(small + [k])))
    elif r == 2:
        bits = [e for e in range(D.bit_length()) if D >> e & 1]
        if len(bits) == 2 and bits[0] >= T: sols.append(tuple(sorted(small + bits)))
        if len(bits) == 1 and bits[0] - 1 >= T: sols.append(tuple(sorted(small + [bits[0] - 1] * 2)))
    return [s for s in sols if one_odd(*s)]
jobs = [('s1', (m,)) for m in range(3, T)] + [('s2', (i, j)) for i in range(2, T) for j in range(i, T) if (i == j == 2) or (i >= 3)]
res = {'K': K, 'T': T, 'jobs': []}; sols = set(); T0 = time.time()
for kind, sm in jobs:
    js = jset_s1(*sm) if kind == 's1' else jset_s2(*sm); ET = sum(2 ** e for e in sm) % (1 << T)
    jf = f'{TMP}/j580_{kind}_{"_".join(map(str, sm))}.txt'; sf = f'{TMP}/s580_{kind}_{"_".join(map(str, sm))}.txt'
    open(jf, 'w').write('\n'.join(map(str, js)) + '\n'); open(sf, 'w').close()
    t0 = time.time()
    r = subprocess.run([ENG, str(K), jf, '4', '0', '4', sf], capture_output=True, text=True, env=dict(os.environ, ET580=str(ET), OMP_NUM_THREADS=TH))
    tail = [l for l in r.stdout.splitlines() if l.startswith('K ')][0]
    surv = [tuple(map(int, l.split()[1:5])) for l in open(sf) if l.startswith('SURV')]
    found = set()
    for a, c, b, d in surv:
        for s in exact(a, c, b, d, list(sm)): found.add((min((a, c), (b, d)) + max((a, c), (b, d)), s))
    sols |= found
    c1, c2, c3 = [int(tail.split(x)[1].split(';')[0].strip()) for x in ('after 65537: ', 'after 65537*641: ', 'after 65537*641*6700417: ')]
    probes = int(tail.split('probes ')[1].split(';')[0])
    res['jobs'].append(dict(kind=kind, small=list(sm), ET=ET, jset=len(js), probes=probes, c65537=c1, c641=c2, c3=c3, exact=sorted(map(list, found)), t=round(time.time() - t0, 1)))
    say(f'{kind} small {sm}: target 2-adic {ET}, lens set {len(js)}; probes {probes}; after 65537 {c1}; after 641 {c2}; after 6700417 {c3}; exact solutions {len(found)} {sorted(found)}  [{time.time() - t0:.1f}s]')
    os.remove(jf); os.remove(sf)
# s = 3: V < 3 * 2^T, brute force over trit exponents with 3^e < 3 * 2^T
lim = 0
while 3 ** (lim + 1) < 3 * 2 ** T: lim += 1
s3 = set()
for a in range(1, lim + 1, 2):
    for c in range(0, lim + 1, 2):
        for b in range(1, lim + 1, 2):
            for d in range(0, lim + 1, 2):
                V = 3 ** a + 3 ** c + 3 ** b + 3 ** d
                for i in range(T):
                    for j in range(i, T):
                        k = V - 2 ** i - 2 ** j
                        if k > 0 and k & (k - 1) == 0:
                            k = k.bit_length() - 1
                            if j <= k < T and one_odd(i, j, k): s3.add((min((a, c), (b, d)) + max((a, c), (b, d)), (i, j, k)))
say(f's3 (all three 2-exponents < T = {T}): trit exponents <= {lim}, brute force: {len(s3)} solutions {sorted(s3)}')
sols |= s3
res['s3'] = sorted(map(list, s3)); res['solutions'] = sorted([list(x[0]) + list(x[1]) for x in sols]); res['wall'] = round(time.time() - T0, 1)
say(f'STAGE B, K = {K}: {len(sols)} distinct exact solutions (unordered pair of pairs), wall {time.time() - T0:.0f}s')
for x in sorted(sols): say(f'SOL a,c = {x[0][:2]}  b,d = {x[0][2:]}  i,j,k = {x[1]}  value {3 ** x[0][0] + 3 ** x[0][1] + 3 ** x[0][2] + 3 ** x[0][3]}')
open(os.path.join(OUT, f'E1_stageB_K{K}.txt'), 'w').write('\n'.join(log) + '\n'); json.dump(res, open(os.path.join(OUT, f'E1_stageB_K{K}.json'), 'w'), indent=1)
