# Build 470 E2: exact ceil(3k/2) spines from k0 = 3, 5, 7, 9, 11 to t = T.
#  - every exact power-of-2 hit (k & (k - 1) == 0), all t
#  - K(k0) = lim k_t (2/3)^t certified from the bracket [k_T (2/3)^T, (k_T + 1)(2/3)^T]  (k_t (2/3)^t rises, (k_t + 1)(2/3)^t falls)
#  - delta_t = K (3/2)^t - k_t from the parity word, run backwards: delta_t = (2/3)(delta_{t+1} + eps_t / 2)
#    (exact identity; the unknown start delta_T in [0, 1) is damped by (2/3)^(T - t), so t <= T - 200 is exact in double precision)
#  - its histogram in tenths against the fair-coin (2/3)-sum law (solved from F(x) = 1/2 F(1.5x) + 1/2 F(1.5x - 1/2), no sampling)
#    and against the uniform law.
# usage: spines470.py T DIGITS OUT
import sys, math
sys.dont_write_bytecode = True
T = int(sys.argv[1]); D = int(sys.argv[2]); OUT = sys.argv[3]
sys.set_int_max_str_digits(0)
out = []
def say(s): out.append(s); print(s, flush=True)
# coin-sum law CDF on a fine grid by iterating the self-similarity equation (contraction in sup norm by 1/2 each round)
NG = 200000
xs = [i / NG for i in range(NG + 1)]
F = [x for x in xs]
def ev(Fv, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    j = x * NG; i = int(j); w = j - i
    return Fv[i] * (1 - w) + Fv[min(i + 1, NG)] * w
for it in range(60):
    F = [0.5 * ev(F, 1.5 * x) + 0.5 * ev(F, 1.5 * x - 0.5) for x in xs]
coin = [ev(F, (b + 1) / 10) - ev(F, b / 10) for b in range(10)]
say('coin-sum law, tenths of [0, 1): ' + ' '.join(f'{c:.4f}' for c in coin))
K1 = open('spinerace436/raw/K1_digits.txt').read().split()[0]
for k0 in (3, 5, 7, 9, 11):
    k = k0; eps = []; hits = []
    for t in range(T + 1):
        if k & (k - 1) == 0: hits.append((t, k.bit_length() - 1))
        if t == T: break
        eps.append(k & 1)
        k = (3 * k + 1) >> 1 if k & 1 else (3 * k) >> 1
    kT = k
    # certified digits of K
    num_lo = kT * 2 ** T * 10 ** D; num_hi = (kT + 1) * 2 ** T * 10 ** D; den = 3 ** T
    lo = str(num_lo // den); hi = str(num_hi // den)
    c = 0
    while c < min(len(lo), len(hi)) and lo[c] == hi[c]: c += 1
    ip = len(str(kT * 2 ** T // den))
    cert = max(0, c - ip - 1)   # certified decimals after the point (one guard digit)
    Ks = lo[:ip] + '.' + lo[ip:ip + cert]
    # delta histogram from the word, backwards
    dl = 0.5; hist = [0] * 10; n = 0; ones = sum(eps); pairs = [0] * 4
    for t in range(T - 1, -1, -1):
        dl = (2 / 3) * (dl + eps[t] / 2)
        if t <= T - 200:
            hist[min(9, int(dl * 10))] += 1; n += 1
    for t in range(T - 1): pairs[2 * eps[t] + eps[t + 1]] += 1
    sh = [h / n for h in hist]
    chi_coin = sum((hist[b] - n * coin[b]) ** 2 / (n * coin[b]) for b in range(10))
    chi_uni = sum((hist[b] - n / 10) ** 2 / (n / 10) for b in range(10))
    say(f'k0 = {k0}: T = {T}, k_T has {kT.bit_length()} bits; power-of-2 hits (t, exponent): {hits}')
    say(f'   K({k0}) certified to {cert} decimals: {Ks[:62]}...')
    say(f'   parity word: ones share {ones / T:.5f}; pairs 00 01 10 11: ' + ' '.join(f'{x / (T - 1):.4f}' for x in pairs))
    say(f'   delta tenths: ' + ' '.join(f'{s:.4f}' for s in sh) + f'   chi^2 vs coin-sum law {chi_coin:.1f}, vs uniform {chi_uni:.1f} (9 dof)')
    # cross-check against 436's K(1) where the start sits on the main spine (k_2 = 3, k_3 = 5 there)
    if k0 in (3, 5):
        from fractions import Fraction
        m = {3: (9, 4), 5: (27, 8)}[k0]
        nd = min(cert, len(K1) - 2) - 3
        # K(k0) = K(1) * (3/2)^j
        a = int(K1.replace('.', '')[:nd + 1]); val = a * m[0] // m[1]
        ref = str(val); mine = Ks.replace('.', '')
        agree = 0
        while agree < min(len(ref), len(mine)) and ref[agree] == mine[agree]: agree += 1
        say(f'   cross-check: K({k0}) = K(1) (3/2)^{ {3: 2, 5: 3}[k0] } from 436\'s digits agrees to {agree} significant digits (of {nd} available)')
    open(OUT.replace('.txt', f'_K{k0}.txt'), 'w').write(Ks + '\n')
open(OUT, 'w').write('\n'.join(out) + '\n')
