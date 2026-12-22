# Build 568: per-chunk checkpoint summaries. Reads each finished tree568 chunk binary (the Acc struct of tree568.c) and writes
# raw/chunks/<M>_D<D>_c<ii>.txt: nodes per depth, slow-path count, and at the last two depths the (r, paid count, all count) rows.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B deepdrain568/scripts/chunksum568.py MACHINE D CHUNKDIR
import os, sys, array
HERE = os.path.dirname(os.path.abspath(__file__)); OUTD = os.path.join(HERE, '..', 'raw', 'chunks')
m, D, cdir = sys.argv[1], int(sys.argv[2]), sys.argv[3]
DM, RC, SM = 39, 65, 120
n_cnt = DM*RC*SM; n_h = DM*32*SM
for i in range(64):
    fn = os.path.join(cdir, f'{m}_D{D}_c{i:02d}.bin')
    if not os.path.exists(fn): continue
    raw = open(fn, 'rb').read(); a = array.array('Q'); a.frombytes(raw[:8*(2*n_cnt + n_h)])
    off = 8*(2*n_cnt + n_h) + 16*DM*RC + 16*DM; slow = int.from_bytes(raw[off:off + 8], 'little')
    cnt = lambda d, r, s: a[(d*RC + r)*SM + s]; inj = lambda d, r, s: a[n_cnt + (d*RC + r)*SM + s]
    L = [f'chunk {i:02d} machine {m} depth {D} binary_bytes {len(raw)} slow_path_nodes {slow}']
    for d in range(6, D + 1): L.append(f'nodes d {d} {sum(a[(d*RC)*SM:(d*RC + RC)*SM])}')
    for d in (D - 1, D):
        for r in range(RC):
            c = sum(cnt(d, r, s) for s in range(SM)); p = sum(inj(d, r, s) for s in range(SM))
            if c: L.append(f'r d {d} r {r} all {c} paid {p}')
    open(os.path.join(OUTD, f'{m}_D{D}_c{i:02d}.txt'), 'w').write('\n'.join(L) + '\n')
print('done')
