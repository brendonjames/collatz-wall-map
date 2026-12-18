"""Build 424 E2: the size clash for one-copy lifted twins.

A one-copy twin keeps every slot of the ghost exact except one copy of the repeated exponent, which moves to y = r + L t (t >= 1).
For the two open families this collapses to a THREE-term equation with a fixed right side:
   683 family at i = 15 (a1 = 1):   2^15 + 2^j = 3 (A + 3^y)  <=>  2^j - 3^Y = 2^26 - 3^14,  Y = y + 1 = 14 + L t
   65  family at i = 23 (a1 = 0):   2^23 + 2^j = A + 3^y      <=>  2^j - 3^Y = 2^29 - 3^15,  Y = y = 15 + L t
(the ghost itself is (j, Y) = (26, 14) resp. (29, 15)).  If 2^j - 3^Y = D with |D| < 3^Y / 2, then |Y log2 3 - j| < 3|D| / 3^Y.
Best approximation (PROVED, elementary): if q_k <= Y < q_(k+1) (convergent denominators of log2 3) then |Y log2 3 - j| >= 1/(q_k + q_(k+1)).
So no solution exists in [max(Ymin, q_k), q_(k+1)) whenever 3^max(Ymin, q_k) > 3 |D| (q_k + q_(k+1)).  We check this for every k up to
a convergent beyond 10^DIG, with log2 3 computed to 3 DIG + 100 digits (the convergents are certified by re-checking p/q brackets)."""
import sys, json
sys.dont_write_bytecode = True
import mpmath as mp
DIG = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
mp.mp.dps = 3 * DIG + 200
a = mp.log(3) / mp.log(2)
# continued fraction
ps, qs, x = [], [], a; pm, qm, p, q = 0, 1, 1, 0; aq = []
while True:
    ai = int(mp.floor(x)); aq.append(ai)
    pm, p = p, ai * p + pm; qm, q = q, ai * q + qm; ps.append(p); qs.append(q)
    if q > 10 ** DIG: break
    x = 1 / (x - ai)
# certify: alternating brackets p_k/q_k around a, checked at full precision (error of a is ~10^-(3 DIG))
ok_brackets = all(((ps[k] - qs[k] * a) * (-1) ** (k + 1)) > 0 for k in range(len(ps) - 1))
fam = {'683@i=15': (2 ** 26 - 3 ** 14, 400), '65@i=23': (2 ** 29 - 3 ** 15, 400)}
L3 = mp.log(3)
out = {'DIG': DIG, 'nconv': len(qs), 'max_partial_quotient': max(aq), 'brackets_ok': bool(ok_brackets), 'fam': {}}
for name, (D, Ymin) in fam.items():
    good = True
    for k in range(len(qs) - 1):
        lo = max(Ymin, qs[k])
        if lo >= qs[k + 1]: continue
        # need 3^lo > 3 |D| (q_k + q_(k+1))  <=>  lo ln 3 > ln(3|D|) + ln(q_k + q_(k+1))
        if not (lo * L3 > mp.log(3 * abs(D)) + mp.log(qs[k] + qs[k + 1])): good = False; break
    out['fam'][name] = {'D': str(D), 'Ymin': Ymin, 'closed_below_digits': len(str(qs[-1])) - 1 if good else None, 'ok': good}
    print(f'{name}: 2^j - 3^Y = {D}: no solution with {Ymin} <= Y < q_{len(qs)-1} (~10^{len(str(qs[-1])) - 1}): {good}')
print(f'log2 3: {len(qs)} convergents, largest partial quotient {max(aq)}, brackets alternate correctly: {ok_brackets}')
# exact small-range brute force: Y < 400, every j, both families (finds only the ghost)
for name, (D, _) in fam.items():
    sols = [(j, Y) for Y in range(1, 400) for j in [ (3 ** Y + D).bit_length() - 1 ] if 3 ** Y + D > 0 and 3 ** Y + D == 2 ** j]
    out['fam'][name]['small_solutions'] = sols; print(f'{name}: exact solutions with Y < 400: {sols}')
json.dump(out, open('/mnt/project-files/twinclash424/raw/E2_sizeclash.json', 'w'), indent=1)
