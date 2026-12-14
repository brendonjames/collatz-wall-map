"""Build 406 P0.1 / E1: the one-third-period inverse sum I_k(delta, A0) = sum_{t < 3^(k-1)} e(delta A_t^-1 / 3^(k+1)), A_t = A0 + 3t.
Exact maximum over every unit delta mod 3^(k+1) by one FFT of the indicator of {A_t^-1 mod 3^(k+1)} (length 3^(k+1)), k = 2..12,
and the proved bound  |I_k| <= (sqrt3/2) 3^h (ln(P/2) + 1),  h = ceil((k+1)/2), P = 3^(k+1-h)."""
import numpy as np, math, json
R = '/mnt/project-files/groupgram406/raw/'
out = open(R + 'P0_inverse_sum.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
say('k  : max_delta |I_k| (A0=1)  (A0=2)   3^(k/2)   ratio max/3^(k/2)   proved bound   bound/3^(k/2)   6^(k-1)   3^(k-1) (trivial)')
rows = []
for k in range(2, 13):
    N = 3**(k + 1); best = {}
    for A0 in (1, 2):
        ind = np.zeros(N)
        for t in range(3**(k - 1)): ind[pow(A0 + 3 * t, -1, N)] += 1
        F = np.fft.fft(ind)            # F[d] = sum_x ind[x] e(-d x / N); |.| same as e(+)
        d = np.arange(N); unit = d % 3 != 0
        best[A0] = float(np.abs(F[unit]).max()); arg = int(d[unit][np.argmax(np.abs(F[unit]))])
        # three thirds of the full period sum to zero: check
        if A0 == 1:
            full = np.zeros(N)
            for t in range(3**k): full[pow(A0 + 3 * t, -1, N)] += 1
            fz = float(np.abs(np.fft.fft(full)[unit]).max())
    h = (k + 2) // 2; P = 3**(k + 1 - h)
    bd = math.sqrt(3) / 2 * 3**h * (math.log(P / 2) + 1)
    rows.append(dict(k=k, max1=best[1], max2=best[2], bound=bd))
    say(f'{k:2d} : {best[1]:12.4f} {best[2]:12.4f} {3**(k/2):10.3f}   {max(best.values())/3**(k/2):.4f}   {bd:12.3f}   {bd/3**(k/2):.3f}   {6**(k-1):>10d}   {3**(k-1):>8d}   (full-period sum max {fz:.1e})')
json.dump(rows, open(R + 'P0_inverse_sum.json', 'w'), indent=1)
say('Proof of the bound (PROVED): A_t runs once over the A = A0 mod 3 in [0, 3^k). Write A = w + 3^h z, w < 3^h, z < 3^(k-h). Since 2h >= k+1,')
say('  A^-1 = w^-1 - 3^h w^-2 z (mod 3^(k+1)). The z-sum is geometric: |sum_{z<3^(k-h)} e(-delta w^-2 z / P)| = |sin(pi a/3)| / |sin(pi a/P)| with a = delta w^-2 mod P a unit,')
say('  so <= (sqrt3/2) / |sin(pi a/P)|.  As w runs over its 3^(h-1) values, w mod P covers the class A0 mod 3 evenly (3^(2h-k-1) times each), and w -> w^-2 is a bijection')
say('  from that class onto the units = 1 mod 3, so a runs over one coset of size P/3, each 3^(2h-k-1) times. With sin(pi x) >= 2x on [0, 1/2],')
say('  sum over all a in [1, P-1] of 1/|sin(pi a/P)| <= P (1 + ln(P/2)).  Hence |I_k| <= 3^(2h-k-1) (sqrt3/2) P (1 + ln(P/2)) = (sqrt3/2) 3^h (1 + ln(P/2)). QED')
