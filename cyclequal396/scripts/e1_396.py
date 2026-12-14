# Build 396 E1: census of (L, U) with 3^U < 2^L < 2^20 3^U, L <= LMAX; exact B = 2^L - 3^U, radical with a time budget,
# quality, the log-refined ratios, and the PROVED cycle bound x_min < U 2^L / (3 B) against the 2^38 floor.
import sys, os, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/radheight364/scripts')
from radlib364 import factor, rad_of
import mpmath as mp
from multiprocessing import Pool
mp.mp.dps = 30
LMAX = int(sys.argv[2]); SECS = int(sys.argv[3]); OUT = sys.argv[1]
def pairs():
    for L in range(2, LMAX + 1):
        U = 0
        while 3 ** (U + 1) < 2 ** L: U += 1
        while U >= 1 and 2 ** L < 2 ** 20 * 3 ** U:
            yield L, U
            U -= 1
def work(LU):
    L, U = LU; B = 2 ** L - 3 ** U
    t = time.time(); f = factor(B, SECS)
    row = dict(L=L, U=U, B_bits=B.bit_length(), gap=float(L - U * mp.log(3, 2)))
    X = mp.mpf(U) * 2 ** L / (3 * B)                     # x_min < X for any 3x+1 cycle with these exponents (PROVED)
    row['xbound'] = float(X); row['xbound_log2'] = float(mp.log(X, 2))
    if f is None:
        row['factored'] = False
    else:
        r = 6 * rad_of(f); C = mp.mpf(2) ** L; lr = mp.log(r)
        sq = B // rad_of(f)
        row.update(factored=True, q=float(mp.log(C) / lr), r1=float(C / (r * lr)), r2=float(C / (r * lr ** 2)),
                   B_over_radB_bits=round(float(mp.log(sq, 2)), 3), nprimes=len(f), maxexp=max(f.values(), default=0))
    row['secs'] = round(time.time() - t, 2)
    return row
if __name__ == '__main__':
    P = list(pairs())
    with Pool(4) as pool: rows = pool.map(work, P, chunksize=2)
    json.dump(rows, open(OUT + '.json', 'w'))
    best = {}
    for r in rows:
        if r['L'] not in best or r['gap'] < best[r['L']]['gap']: best[r['L']] = r
    fac = [r for r in rows if r['factored']]
    lines = [f'# E1 census: {len(rows)} pairs (L <= {LMAX}, 0 < L - U log2 3 < 20); {len(fac)} B fully factored within {SECS}s each',
             f'# max q over factored: {max(r["q"] for r in fac):.6f} at {[(r["L"], r["U"]) for r in fac if r["q"] == max(x["q"] for x in fac)]}',
             f'# max x_min bound U 2^L/(3B) over ALL pairs: 2^{max(r["xbound_log2"] for r in rows):.3f}  (floor 2^38: any pair below it is impossible for a 3x+1 cycle)',
             f'# pairs with x_min bound >= 2^38: {[(r["L"], r["U"]) for r in rows if r["xbound_log2"] >= 38]}',
             f'# q > 1 rows (factored): {len([r for r in fac if r["q"] > 1])};  C/(rad (ln rad)^2) max: {max(r["r2"] for r in fac):.4g};  C/(rad ln rad) max: {max(r["r1"] for r in fac):.4g}',
             '# closest U for each L (the near-collisions):', 'L U gap(bits) B_bits factored q C/(rad lnrad) C/(rad lnrad^2) log2(B/radB) xmin_bound(log2)']
    for L in sorted(best):
        r = best[L]
        lines.append(f'{L} {r["U"]} {r["gap"]:.5f} {r["B_bits"]} {r["factored"]} ' + (f'{r["q"]:.5f} {r["r1"]:.4g} {r["r2"]:.4g} {r["B_over_radB_bits"]}' if r['factored'] else '- - - -') + f' {r["xbound_log2"]:.3f}')
    lines.append('# all rows with q > 1:')
    for r in sorted(fac, key=lambda r: -r['q']):
        if r['q'] > 1: lines.append(f'  (L, U) = ({r["L"]}, {r["U"]}): q = {r["q"]:.6f}, B bits {r["B_bits"]}, log2(B/radB) {r["B_over_radB_bits"]}, gap {r["gap"]:.4f}')
    open(OUT + '.txt', 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines[:6]))
