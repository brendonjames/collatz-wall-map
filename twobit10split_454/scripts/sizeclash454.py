"""Build 454 E2: size clash on the weight-10 fixed-i one-copy twins (same mechanism as twinclash424, re-implemented here).
Every ALIVE split with exactly one lifted slot in raw/E1_ssfix_*_k4.txt is read.  With i fixed, a1, exact set E u X and the lifted
residue r, the equation (1 + 2^m) 2^i = 3^a1 (A + 3^y), A = 1 + sum_{E u X} 3^x, becomes
        2^j - 3^Y = D := 3^a1 A - 2^i,   j = i + m,  Y = a1 + y,  y = r + L t (t >= 1)  =>  Y >= Ymin = a1 + r + L.
If |D| < 3^Y / 2 then |Y log2 3 - j| < 3|D| / 3^Y (elementary).  Best approximation: q_k <= Y < q_(k+1) => |Y log2 3 - j| >= 1/(q_k + q_(k+1)).
No solution in [max(Ymin, q_k), q_(k+1)) once 3^max(Ymin, q_k) > 3|D| (q_k + q_(k+1)); checked for every convergent up to 10^DIG.
The ghost itself (t = 0, y = r) is checked to be the exact relaxed digit-2 value.  usage: sizeclash454.py DIG"""
import sys, re, glob, json, math
sys.dont_write_bytecode = True
import mpmath as mp
DIG = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
L = 124416; RAW = '/mnt/project-files/twobit10split_454/raw'
twins = []
for f in sorted(glob.glob(RAW + '/E1_ssfix_*_k4.txt')):
    st = None
    for line in open(f):
        if line.startswith('state '): st = eval(line[6:])
        m = re.match(r'  ALIVE X = \[([^\]]*)\], Y = \[(\d+)\]:', line)
        if m:
            i = int(re.search(r'ssfix_(\d+)_', f).group(1)); a1 = st[0][1]; E = list(st[1])
            X = [int(x) for x in m.group(1).split(',') if x.strip()]; r = int(m.group(2))
            A = 1 + sum(3 ** x for x in E + X); D = 3 ** a1 * A - 2 ** i
            twins.append(dict(i=i, a1=a1, E=E, X=X, r=r, D=D, Ymin=a1 + r + L))
mp.mp.dps = 3 * DIG + 200
a = mp.log(3) / mp.log(2)
qs, ps, aq = [], [], []; pm, qm, p, q = 0, 1, 1, 0; x = a
while True:
    ai = int(mp.floor(x)); aq.append(ai); pm, p = p, ai * p + pm; qm, q = q, ai * q + qm; ps.append(p); qs.append(q)
    if q > 10 ** DIG: break
    x = 1 / (x - ai)
ok_br = all(((ps[k] - qs[k] * a) * (-1) ** (k + 1)) > 0 for k in range(len(ps) - 1))
out = [f'convergents of log2 3 up to 10^{DIG}: {len(qs)}, largest partial quotient {max(aq)}, alternating brackets certified: {ok_br}']
res = []
for tw in twins:
    D, Ymin = tw['D'], tw['Ymin']
    # ghost: t = 0 => 2^j = D + 3^(a1 + r): is it a power of 2 (the relaxed ghost needs the repeated copy, so it should NOT be a clean solution)
    g = D + 3 ** (tw['a1'] + tw['r']); ghost_pow2 = g > 0 and g & (g - 1) == 0
    good = True; worst = None
    for k in range(len(qs) - 1):
        lo, hi = max(Ymin, qs[k]), qs[k + 1]
        if hi <= lo: continue
        # 3^lo > 3 |D| (q_k + q_(k+1)) in exact integers via logs with margin
        rhs_bits = (3 * abs(D) * (qs[k] + qs[k + 1])).bit_length()           # ln(rhs) < rhs_bits * ln 2 (conservative)
        margin = float(mp.mpf(lo) * mp.log(3) - rhs_bits * mp.log(2)) if lo < 10 ** 300 else float('inf')
        if lo >= 10 ** 300: assert lo * 10986 > rhs_bits * 6932 + 100000   # integer form of lo ln3 > rhs_bits ln2 + 10
        if worst is None or margin < worst: worst = margin
        if margin <= 1: good = False
    s = (f"i = {tw['i']}, a1 = {tw['a1']}, exact {tw['E'] + tw['X']}, lifted copy of {tw['r']}: 2^j - 3^Y = D = {D} (|D| ~ 3^{math.log(abs(D), 3):.2f}), Y >= {Ymin}; "
         f"ghost t = 0 gives 2^j = {g} ({'power of 2' if ghost_pow2 else 'not a power of 2'}); size clash over all convergents to 10^{DIG}: "
         f"{'NO SOLUTION' if good else 'FAILS'} (smallest log-margin {worst:.1f} nats)")
    out.append(s); res.append(dict(tw, D=str(D), ghost=str(g), ghost_pow2=ghost_pow2, dead=good, margin=worst))
out.append(f'one-copy fixed-i twins: {len(twins)}, killed below Y = 10^{DIG}: {sum(r["dead"] for r in res)}')
open(RAW + '/E2_sizeclash.txt', 'w').write('\n'.join(out) + '\n'); json.dump(dict(DIG=DIG, nconv=len(qs), maxpq=max(aq), brackets=ok_br, twins=res), open(RAW + '/E2_sizeclash.json', 'w'))
print('\n'.join(out))
