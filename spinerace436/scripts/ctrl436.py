"""Lethal controls for spinerace436.
 C1: floor law with the certified K: k_t = floor(K (3/2)^t) at t = 1,000 / 50,000 / 150,000, from K's decimal digits alone,
     against the recursion (independent routes to the same integer).
 C2: the greedy word: remainders stay in [0, 3/2) (I_t < 3 * 2^t) for every 1 <= t < 200,000, and the prefix equals 430's printed g.
 C3: base-3/2 digits re-evaluate: rebuild N from its digits by N <- (3N + d)/2 (integer at every step) for 2^n, n = 1..400.
 C4: the tent law is K's, not everyone's: frac(xi (3/2)^t) for a random 4000-bit xi, t < 1500, is flat (10-bin chi-square),
     while the spine's delta_t is not.  Plus a planted near-miss: z counts 12 zeros on 2^40 + 2^27 + 5.
usage: ctrl436.py"""
import sys, random, math
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
R = '/mnt/project-files/spinerace436/raw/'; ok = True
Kd = open(R + 'K1_digits.txt').read().strip(); ip, fp = Kd.split('.'); D = len(fp); Kint = int(ip + fp)   # K ~ Kint / 10^D
k = 1; want = {1000: None, 50000: None, 150000: None}
for t in range(150001):
    if t in want: want[t] = k
    k = (3 * k + 1) >> 1 if k & 1 else (3 * k) >> 1
bad = 0
for t, kt in want.items():
    lo = Kint * 3 ** t // (2 ** t * 10 ** D); hi = (Kint + 1) * 3 ** t // (2 ** t * 10 ** D)
    bad += not (lo == kt == hi)
print(f'C1: floor law from the {D}-digit K vs recursion at t = 1000, 50000, 150000: {3 - bad} of 3 agree (bracket pinned)'); ok &= bad == 0
g = open(R + 'greedy_word.txt').read().strip(); I = 3; viol = 0
for t in range(len(g)):
    e = int(g[t])
    if t >= 1 and not (0 <= I < 3 * (1 << t)): viol += 1
    I = 3 * (I - e * (1 << (t + 1)))
ref = '101000001001001010000000001000000100001000000100100101'
print(f'C2: greedy remainders in [0, 3/2) for all t = 1..{len(g) - 1} (r_0 = 3/2 is the start): violations {viol}; prefix = 430 g: {g.startswith(ref)}'); ok &= viol == 0 and g.startswith(ref)
bad = 0
for n in range(1, 401):
    N = 1 << n; ds = []
    while N: d = (2 * N) % 3; ds.append(d); N = (2 * N - d) // 3
    M = 0
    for d in reversed(ds):
        if (3 * M + d) % 2: bad += 1; break
        M = (3 * M + d) // 2
    bad += M != (1 << n)
print(f'C3: digits of 2^n (n <= 400) rebuild 2^n with integer steps: {400 - bad} of 400'); ok &= bad == 0
rnd = random.Random(436); M = 4000; A = rnd.getrandbits(M); h = [0] * 10; TT = 1500
for t in range(TT):
    num = A * 3 ** t; den = 1 << (M + t); fr = (num % den) / den; h[min(9, int(fr * 10))] += 1
chi = sum((x - TT / 10) ** 2 / (TT / 10) for x in h)
print(f'C4a: random xi, frac(xi (3/2)^t), t < {TT}: 10-bin chi-square {chi:.1f} on 9 dof (flat); bins ' + ' '.join(str(x) for x in h)); ok &= chi < 27.9
eps = [int(c) for c in open(R + 'spine_word.txt').read().strip()[:TT + 150]]
w23 = [(2 / 3) ** (j + 1) for j in range(140)]
hs = [0] * 10
for t in range(TT): hs[min(9, int(10 * 0.5 * sum(eps[t + j] * w23[j] for j in range(140))))] += 1
chis = sum((x - TT / 10) ** 2 / (TT / 10) for x in hs)
print(f'C4b: spine delta_t, same t range: chi-square vs flat {chis:.1f} (tent law: must be large)'); ok &= chis > 100
k = (1 << 40) + (1 << 27) + 5; n = k.bit_length() - 1; rest = k - (1 << n); z = n - rest.bit_length()
print(f'C4c: planted near-miss 2^40 + 2^27 + 5: zeros after top bit = {z} (expect 12)'); ok &= z == 12
print('CONTROLS', 'ALL PASS' if ok else 'FAILED')
