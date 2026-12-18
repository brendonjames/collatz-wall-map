"""P0 for spinerace436: the unit spine k_{t+1} = ceil(3 k_t / 2), k_0 = 1, exact big integers to t = TMAX.
 * power-of-2 hits: k_t = 2^n exactly (only t = 0, 1, 4 known);
 * closeness: z_t = run of 0s right after k_t's top bit (k_t just above a power of 2), o_t = run of 1s (just below the next one).
   A hit needs z_t = n_t (all bits after the top one are 0), with n_t ~ 0.585 t.  For a 'random' k, P(z >= j) = 2^-j, so the
   record max z over t <= T should grow like log2 T, and the expected number of hits after T is sum_t 2^-n_t ~ 3 (2/3)^T / K.
   In log language the miss is frac(t log2(3/2) + log2 K) ~ 2^-z / ln 2 (above) or 1 - ... (below).
 * K(1) = lim k_t (2/3)^t, certified by the bracket [k_T (2/3)^T, (k_T + 1)(2/3)^T].
 * saves the spine parity word eps_t = k_t mod 2, t < TMAX, to raw/spine_word.txt.
usage: p0_436.py TMAX DIGITS [OUTDIR]  (OUTDIR defaults to raw/; files K1_digits.txt and spine_word.txt go there)"""
import sys, math, time
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
TMAX = int(sys.argv[1]); DIG = int(sys.argv[2])
R = (sys.argv[3].rstrip('/') + '/') if len(sys.argv) > 3 else '/mnt/project-files/spinerace436/raw/'
t0 = time.time(); k = 1; eps = []; hits = []; zrec = []; orec = []; zmax = -1; omax = -1; zc = {}; oc = {}
for t in range(TMAX + 1):
    n = k.bit_length() - 1; rest = k - (1 << n)
    if rest == 0: hits.append((t, n)); z = n; o = 0
    else:
        z = n - rest.bit_length()
        comp = (1 << n) - 1 - rest; o = n - comp.bit_length() if comp else n
    zc[z] = zc.get(z, 0) + 1; oc[o] = oc.get(o, 0) + 1
    if rest and z > zmax or o > omax:
        top = k >> max(0, n - 62); fr = math.log2(top / 2.0 ** min(n, 62))
    if rest and z > zmax: zmax = z; zrec.append((t, z, n, fr))
    if o > omax: omax = o; orec.append((t, o, n, 1 - fr))
    if t < TMAX: eps.append(k & 1)
    if t == TMAX: break
    k = (3 * k + 1) >> 1 if k & 1 else (3 * k) >> 1
kT = k
print(f'spine to t = {TMAX}: k_T has {kT.bit_length()} bits; {time.time() - t0:.1f} s')
print(f'power-of-2 hits (t, n): {hits}')
print('record near-misses ABOVE a power of 2: t, zeros after the top bit z_t, log-miss d = frac(t log2(3/2) + log2 K), t*d')
for a, b, c, d in zrec: print(f'   t = {a:6d}  z = {b:2d}  d = {d:.3e}  t*d = {a*d:.3f}')
print('record near-misses BELOW the next power of 2: t, ones after the top bit o_t, 1 - frac, t*(1 - frac)')
for a, b, c, d in orec[1:]: print(f'   t = {a:6d}  o = {b:2d}  d = {d:.3e}  t*d = {a*d:.3f}')
tot = sum(zc.values())
print('P(z >= j) measured vs log2(1 + 2^-j) (log-scale equidistribution of t log2(3/2)): ' + ' '.join(f'{j}:{sum(c for zz, c in zc.items() if zz >= j)/tot:.5f}/{math.log2(1 + 2**-j):.5f}' for j in (1, 2, 4, 8, 12, 16)))
print(f'record z over t <= {TMAX}: {zmax}; log2(T) = {math.log2(TMAX):.2f}; the hit threshold at T is n_T = {kT.bit_length()-1}')
K0 = 1.6222705028847673
for T in (5, 10, 20, 30, 100):
    print(f'  expected further hits after t = {T}: sum 2^-n_t ~ {sum(2.0 ** -(math.log2(K0) + t * math.log2(1.5)) for t in range(T + 1, T + 2000)):.3e}')
# K certification
num_lo = kT * (2 ** TMAX) * 10 ** DIG // 3 ** TMAX; num_hi = (kT + 1) * (2 ** TMAX) * 10 ** DIG // 3 ** TMAX
s_lo, s_hi = str(num_lo), str(num_hi); c = 0
while c < min(len(s_lo), len(s_hi)) and s_lo[c] == s_hi[c]: c += 1
print(f'K(1) certified digits from the t = {TMAX} bracket: {c - 1} decimals (asked {DIG}); first 60: {s_lo[0]}.{s_lo[1:61]}')
ref122 = '62227050288476731595695098289932411306610556231303743218544338737843399972748447638361653983323341100723017878160212168340'
print(f'agrees with 384\'s 122 certified digits: {s_lo[1:123] == ref122}')
open(R + 'K1_digits.txt', 'w').write(f'{s_lo[0]}.{s_lo[1:c]}\n')
open(R + 'spine_word.txt', 'w').write(''.join(map(str, eps)) + '\n')
print(f'spine word 1-density over t < {TMAX}: {sum(eps)/len(eps):.5f}; first 40: {"".join(map(str, eps[:40]))}')
