# Build 511 E2: rational hull census. Every reduced rational x = A/b, b odd <= 999, |x| <= 50,000, that survives >= 60 free steps
# on B32 (+5, +9) and the lethal control B32P (+5, -7). The denominator is fixed along the run: x' = (9x + e)/8 has numerator
# (9A + e b)/8. Candidates are generated exactly by lifting A mod 8^k (2^k classes with k free steps, two digits per lift),
# then every candidate in range is run in exact integers. Survivors are followed to a repeated state (eventual periodicity).
# usage: python3 -I -B scripts/e2_511.py BMAX XMAX  -> raw/E2.txt, raw/E2.json
import os, sys, json, math, time
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
BMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 999; XMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 50000
OUT = []; J = {}
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
RELAYS = {'B32': (5, 9, Fr(-9), Fr(-5)), 'B32P': (5, -7, Fr(-5), Fr(7))}
def run(A, b, e3, e7, cap):
    k = 0
    while k < cap and (A - 3*b) % 4 == 0:
        e = e3 if (A - 3*b) % 8 == 0 else e7
        A = (9*A + e*b) >> 3; k += 1
    return k, A
def classes(b, e3, e7, m):
    """all A mod 8^m with m free steps (as a list of (A mod 8^m)); exactly 2^m of them"""
    cur = [(a, a) for a in range(8) if (a - 3*b) % 4 == 0]      # (residue, its exact 1-step image numerator)
    cur = [(a, (9*a + (e3 if (a - 3*b) % 8 == 0 else e7)*b) >> 3) for a, _ in cur]
    for k in range(1, m):
        nxt = []
        for a, img in cur:
            for d in range(8):
                im = img + d * 9**k
                if (im - 3*b) % 4 == 0:
                    e = e3 if (im - 3*b) % 8 == 0 else e7
                    nxt.append((a + d * 8**k, (9*im + e*b) >> 3))
        cur = nxt
    return [a for a, _ in cur]
T0 = time.time()
for nm, (e3, e7, lo, hi) in RELAYS.items():
    surv = []; longest_out = (0, None); ncand = 0; nrat = 0
    for b in range(1, BMAX + 1, 2):
        R = XMAX * b; m = 1
        while 8**m <= 2*R + 1: m += 1
        cl = classes(b, e3, e7, m); assert len(cl) == 2**m
        M8 = 8**m
        for a in cl:
            A = a - ((a + R) // M8) * M8          # least A >= -R in the class
            while A <= R:
                if math.gcd(A, b) == 1:
                    ncand += 1
                    k, _ = run(A, b, e3, e7, 60)
                    x = Fr(A, b)
                    if k >= 60: surv.append((A, b))
                    elif not (lo <= x <= hi) and k > longest_out[0]: longest_out = (k, (A, b))
                A += M8
    # every survivor: in the hull? eventually periodic? period and denominator law
    rows = []; allin = True; allper = True; dlaw = True
    for A, b in surv:
        x = Fr(A, b); seen = {}; y = A; t = 0
        while y not in seen and t < 5000:
            seen[y] = t; k, _ = run(y, b, e3, e7, 1)
            assert k == 1
            e = e3 if (y - 3*b) % 8 == 0 else e7; y = (9*y + e*b) >> 3; t += 1
        per = y in seen; p = t - seen[y] if per else None; pre = seen[y] if per else None
        inh = lo <= x <= hi; allin &= inh; allper &= per
        if per and pre == 0: dlaw &= (9**p - 8**p) % b == 0
        rows.append([str(x), inh, per, p, pre])
    P(f'=== {nm}: hull [{lo}, {hi}];  b odd <= {BMAX}, |x| <= {XMAX}: {ncand:,} reduced candidates (every A in range whose first m free steps are forced by the 2^m lifted classes, 8^m > range) run exactly, {len(surv)} survive 60 free steps')
    P(f'    all survivors in the hull: {allin};  all eventually periodic: {allper};  purely periodic ones have b | 9^p - 8^p: {dlaw}')
    P(f'    longest free run of any rational OUTSIDE the hull in the census: {longest_out[0]} steps at A/b = {longest_out[1]}')
    by = {}
    for r in rows: by.setdefault((r[3], r[4]), []).append(r[0])
    for (p, pre), xs in sorted(by.items(), key=lambda z: (z[0][0] or 0, z[0][1] or 0)):
        P(f'    period {p}, preperiod {pre}: {len(xs)} points' + (f'  e.g. {", ".join(xs[:6])}' if xs else ''))
    dens = sorted({Fr(r[0]).denominator for r in rows})
    P(f'    denominators that occur: {dens}')
    J[nm] = dict(candidates=ncand, survivors=len(surv), in_hull=allin, periodic=allper, denom_law=dlaw, longest_outside=[longest_out[0], [str(v) for v in longest_out[1]] if longest_out[1] else None], rows=rows, dens=dens)
P(f'(wall {time.time() - T0:.0f} s)')
open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(OUT) + '\n'); json.dump(J, open(os.path.join(RAW, 'E2.json'), 'w'), indent=1)
