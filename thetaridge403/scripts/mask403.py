"""Build 403: theta masks for tsup403. Cover of the {0,2}-digit set 2K = {sum_{i>=1} e_i 3^-i, e_i in {0,2}} at level c:
intervals [X/3^c, (X+1)/3^c] with X having c trits in {0,2}.  A cell [i/N,(i+1)/N] is kept if it meets the cover (exact integer test).
mode F: theta in Z + 2K (fraction pinned, any integer part);  mode W: theta in 2K (integer part 0).
usage: mask403.py n N c mode outfile"""
import sys, itertools, numpy as np
n, N, c, mode, outf = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
P = 3**c
Xs = [sum(e * 3**(c - 1 - i) for i, e in enumerate(t)) for t in itertools.product((0, 2), repeat=c)]
frac = np.zeros(N, dtype=bool)
for X in Xs:
    # cells i with i*P <= N*(X+1) and N*X <= (i+1)*P
    lo = max(0, -(-(N * X - P) // P)); hi = min(N - 1, (N * (X + 1)) // P)
    frac[lo:hi + 1] = True
# cell N-1 also meets the point 1 = 0.222..., which is in 2K; the integer point theta = 1 belongs to cell N (next unit) -> keep cell 0 of every unit (0 in 2K) too
L = 3**n * N
if mode == 'F':
    m = np.tile(frac, 3**n)
elif mode == 'W':
    m = np.zeros(L, dtype=bool); m[:N] = frac; m[N] = True   # theta in [0,1]; the endpoint 1 sits in cell N
else: raise SystemExit('mode')
open(outf, 'wb').write(np.where(m, b'1', b'0').astype('S1').tobytes())
print(f'n {n} N {N} c {c} mode {mode}: kept {int(m.sum())} of {L} cells; fraction-cells kept {int(frac.sum())}/{N}')
