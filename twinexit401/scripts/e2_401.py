"""Build 401 P0 + E2 (exact rationals; every real number is a certified rational interval).
P0.1 overlap: the +-2 letter maps f_e(D) = e/9 + (8/9) D send [-2, 2] onto [-2, 14/9] and [-14/9, 2]; their union is [-2, 2], so the
     limit set of the {-2, +2} shadows is the whole interval (PROVED: a compact set equal to the union of its images is the attractor).
P0.2 multiplicity: the 2^k depth-k reach intervals have total length 4 (16/9)^k, so the average number of +-2 words of length k reaching a
     point is (16/9)^k (PROVED); exact counts for sample points.
P0.3 bracket: on TWIN98, z_t = Xi (9/8)^t - Delta_t, Delta_t = (1/9) sum_j (8/9)^j d_(t+j) in [-3, 4]; so |z_t - Xi (9/8)^t| <= 4 (C = 4, PROVED).
E2  for the champions of the 2^30 scan and the 227-bit relay champion (y0 + 7):
     Xi enclosure from T = 1300 twin steps (width 7 (8/9)^1300 < 1e-66); Delta_0 and Delta_(T_exit);
     does the integer prefix word continue as a REAL +-2 fibre past the exit (Delta_(T_exit) in [-2, 2])?  how many real +-2 words of
     length T_exit + k reach Xi (k <= 16), and how many extend the integer prefix?
     The twin's real point x_t = Xi (9/8)^t / 8 in the (4/9, 5/9) tube: first step it falls into the gap, vs T_exit."""
import sys, json, time, random
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from lib366 import champ_y0
RAW = '/mnt/project-files/twinexit401/raw'
out = []; say = lambda s: (out.append(s), print(s, flush=True))
def twin_d(z):
    d = (-9 * z) % 8
    return d - 8 if d > 4 else d
def twin(z): return (9 * z + twin_d(z)) // 8
# P0.1
lo_p, hi_p = F(2, 9) + F(8, 9) * F(-2), F(2, 9) + F(8, 9) * F(2)
lo_m, hi_m = F(-2, 9) + F(8, 9) * F(-2), F(-2, 9) + F(8, 9) * F(2)
assert (lo_m, hi_m) == (F(-2), F(14, 9)) and (lo_p, hi_p) == (F(-14, 9), F(2)) and lo_p <= hi_m
say(f'P0.1 PROVED: f_-([-2,2]) = [{lo_m}, {hi_m}], f_+([-2,2]) = [{lo_p}, {hi_p}]; overlap [{lo_p}, {hi_m}] (width {hi_m - lo_p}); union = [-2, 2]. '
    f'Covering holds for ratio lam iff 2*lam*2 >= 2*... i.e. lam >= 1/2; here lam = 8/9.')
# P0.2
def count_words(Dlo, Dhi, k):
    """number of +-2 words of length k keeping the residual interval inside [-2, 2] (residual' = (9 r - e)/8); returns (sure, ambiguous)."""
    stack = [(Dlo, Dhi, 0)]; sure = amb = 0
    while stack:
        a, b, dpt = stack.pop()
        if dpt == k: sure += 1; continue
        for e in (-2, 2):
            na, nb = (9 * a - e) / 8, (9 * b - e) / 8
            if na >= -2 and nb <= 2: stack.append((na, nb, dpt + 1))
            elif nb < -2 or na > 2: pass
            else: amb += 1
    return sure, amb
rng = random.Random(401)
for _ in range(4):
    x = F(rng.randrange(-10 ** 9, 10 ** 9), 5 * 10 ** 8)
    row = [count_words(x, x, k)[0] for k in (4, 8, 12, 16, 20)]
    say(f'P0.2 x = {float(x):+.6f}: +-2 words of length 4, 8, 12, 16, 20 reaching x: {row}; (16/9)^k = {[round((16/9)**k, 1) for k in (4, 8, 12, 16, 20)]}')
say('P0.3 PROVED: Xi(9/8)^t - z_t = Delta_t = (1/9) sum_j (8/9)^j d_(t+j); d in [-3, 4] and (1/9) sum (8/9)^j = 1 give Delta_t in [-3, 4], C = 4; '
    'on a pinned stretch the letters are +-2 and the partial sums live in [-2, 2]')
# E2
champ = [int(x.split(':')[0]) for x in open(f'{RAW}/E1_exit_2p30.txt').read().split('top')[1].split()]
seeds = [('scan', z) for z in champ] + [('B32 champion 227-bit', champ_y0() + 7)]
T = 1300; rows = []
for tag, z0 in seeds:
    t0 = time.time()
    zs = [z0]; ds = []
    for t in range(T): ds.append(twin_d(zs[-1])); zs.append(twin(zs[-1]))
    Te = next(t for t in range(T) if zs[t] % 8 not in (2, 6))
    w = F(8, 9) ** T
    Xlo, Xhi = w * (zs[T] - 3), w * (zs[T] + 4)          # Xi in [Xlo, Xhi]  (Delta_T in [-3, 4])
    def Delta(t): return (Xlo * F(9, 8) ** t - zs[t], Xhi * F(9, 8) ** t - zs[t])
    D0 = Delta(0); De = Delta(Te)
    in_band = De[0] >= -2 and De[1] <= 2
    # real +-2 words: all words of length k from the root reaching Xi, and words extending the integer prefix past T_e
    allw = [count_words(D0[0], D0[1], k)[0] for k in (8, 12, 16)]
    ext = [count_words(De[0], De[1], k)[0] if in_band else 0 for k in (0, 4, 8, 12, 16)]
    # tube itinerary of the twin's real point x_t = Xi (9/8)^t / 8: first t with frac in (4/9, 5/9)
    gap_t = None; amb = False
    for t in range(0, 400):
        a, b = Xlo * F(9, 8) ** t / 8, Xhi * F(9, 8) ** t / 8
        n = a.numerator // a.denominator
        if b.numerator // b.denominator != n: amb = True; break
        fa, fb = a - n, b - n
        if fa > F(4, 9) and fb < F(5, 9): gap_t = t; break
        if not (fb <= F(4, 9) or fa >= F(5, 9)): amb = True; break
    width = float(Xhi - Xlo)
    xi = Xlo; digits = str(xi.numerator * 10 ** 60 // xi.denominator)
    r = dict(tag=tag, z0=z0, bits=z0.bit_length(), T_exit=Te, exit_letter=ds[Te], Xi60=digits, width=width,
             Delta0=(float(D0[0]), float(D0[1])), DeltaExit=(float(De[0]), float(De[1])), prefix_continues_real=in_band,
             real_words_from_root_k8_12_16=allw, real_words_extending_prefix_k0_4_8_12_16=ext, tube_gap_step=gap_t, tube_ambiguous=amb)
    rows.append(r)
    say(f'E2 {tag} z0 = {z0 if z0 < 10**12 else str(z0)[:12] + "..."} ({z0.bit_length()} bits): T_exit = {Te} (letter {ds[Te]}); '
        f'Xi = {digits[:-60] or "0"}.{digits[-60:][:24]}... (width {width:.1e}); Delta_0 in [{float(D0[0]):+.4f}]; Delta_exit = {float(De[0]):+.4f}; '
        f'prefix continues as a real +-2 fibre: {in_band}; real words extending it, k = 0,4,8,12,16: {ext}; twin point falls in the tube gap at t = {gap_t}'
        f'{" (ambiguous)" if amb else ""}  [{time.time()-t0:.1f}s]')
json.dump(rows, open(f'{RAW}/E2_champions.json', 'w'), indent=1)
open(f'{RAW}/E2_champions.txt', 'w').write('\n'.join(out) + '\n')
