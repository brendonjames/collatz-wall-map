"""Build 492: the greedy word g of 3/2 in exact integers.
r_0 = 3/2, g_t = [r_t >= 1], r_(t+1) = (3/2)(r_t - g_t).  Writing r_t = N_t / 2^(t+1):
N_0 = 3, N_(t+1) = 3 (N_t - g_t 2^(t+1)), and g_t = [N_t >= 2^(t+1)].  Every letter is exact (no rounding anywhere).
Writes OUT_PREFIX.ones (1-positions, one per line) and OUT_PREFIX.rtop (q and floor(r_q 2^256) for 1-positions q <= QR).
usage: python3 -I -B g492.py NMAX QR OUT_PREFIX"""
import sys, time
import gmpy2
from gmpy2 import mpz
def main(NMAX, QR, pre):
    t0 = time.time(); N = mpz(3); P = mpz(2); ones = []; rtop = []
    for t in range(NMAX):
        if N >= P:
            ones.append(t)
            if t <= QR:
                sh = (t + 1) - 256
                rtop.append((t, int(N >> sh) if sh >= 0 else int(N << -sh)))
            N -= P
        N *= 3; P <<= 1
    open(pre + '.ones', 'w').write('\n'.join(map(str, ones)) + '\n')
    open(pre + '.rtop', 'w').write('\n'.join(f'{q} {v}' for q, v in rtop) + '\n')
    print(f'g to {NMAX} letters: {len(ones)} ones, density {len(ones) / NMAX:.6f}, {time.time() - t0:.1f} s')
if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
