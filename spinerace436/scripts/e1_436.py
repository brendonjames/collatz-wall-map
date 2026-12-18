"""E1 for spinerace436: the spine parity word eps (k_t mod 2, from p0) against the half-tube greedy edge word g.
g = greedy expansion of 3/2 in powers of 2/3 (430's convention: r_0 = 3/2, e = [r >= 1], r -> (3/2)(r - e)), exact integers:
I_t = 2^(t+1) r_t, I_0 = 3, e_t = [I_t >= 2^(t+1)], I_(t+1) = 3 (I_t - e_t 2^(t+1)).
Real gears: the spine's own point is xi = K(1) with k_t + delta_t = K (3/2)^t, delta_t = frac(K (3/2)^t) in [0, 1), and
delta_t = (1/2) sum_{s >= t} eps_s (2/3)^(s+1-t)  (384's telescoping).  The half tube is delta in [0, 1/2).
Tests: (a) where K exits; first letter where eps exceeds g; (b) share of t with delta_t < 1/2, delta histogram, run lengths of
half-tube stays vs (1/2)^r (staying needs eps_t = [delta_t >= 1/3], a fair-coin event); (c) is eps a sliding-block image of g
(or g of eps)?  window w, any lag: count conflicting contexts; conditional entropy H(eps_t | g window); lagged correlations.
usage: e1_436.py"""
import sys, math
from collections import defaultdict
sys.dont_write_bytecode = True
R = '/mnt/project-files/spinerace436/raw/'
eps = [int(c) for c in open(R + 'spine_word.txt').read().strip()]
T = len(eps)
g = []; I = 3
for t in range(T):
    e = 1 if I >= (1 << (t + 1)) else 0; g.append(e); I = 3 * (I - e * (1 << (t + 1)))
open(R + 'greedy_word.txt', 'w').write(''.join(map(str, g)) + '\n')
print(f'words: eps (spine) and g (greedy edge), {T} letters each')
print(f'  eps: {"".join(map(str, eps[:48]))}...  1-density {sum(eps)/T:.5f}')
print(f'  g  : {"".join(map(str, g[:48]))}...  1-density {sum(g)/T:.5f}')
first = next(i for i in range(T) if eps[i] != g[i])
print(f'(a) first disagreement at letter {first}: eps has {eps[first]}, g has {g[first]}  -> eps >lex g there')
# delta_t from the word (tail of 140 letters: error < (2/3)^140 ~ 2e-25)
L = 140; w23 = [(2 / 3) ** (j + 1) for j in range(L)]
delta = [0.5 * sum(eps[t + j] * w23[j] for j in range(L)) for t in range(T - L)]
print(f'    delta_0 = K - 1 = {delta[0]:.10f}  (>= 1/2: K starts outside the half tube)')
inside = [d < 0.5 for d in delta]
near = sum(1 for d in delta if abs(d - 0.5) < 1e-12)
print(f'(b) share of t with delta_t < 1/2: {sum(inside)/len(inside):.5f} over {len(inside)} steps (closest approach to 1/2 within 1e-12: {near})')
hist = [0] * 10
for d in delta: hist[min(9, int(d * 10))] += 1
print('    delta histogram (10 bins on [0,1)): ' + ' '.join(f'{h/len(delta):.4f}' for h in hist))
import random
rnd = random.Random(436); mc = [0] * 10; NMC = 400000
for _ in range(NMC):
    x = 0.5 * sum(w23[j] for j in range(60) if rnd.getrandbits(1)); mc[min(9, int(x * 10))] += 1
print('    fair-coin (2/3)-sum law  (1/2) sum c_s (2/3)^(s+1), Monte Carlo: ' + ' '.join(f'{h/NMC:.4f}' for h in mc))
print('    (so frac(K (3/2)^t) is NOT uniform: it follows the coin-sum law, because the spine word is the coin sequence)')
print('    allowed-band check: k_t even needs delta_t < 2/3, k_t odd needs delta_t >= 1/3: ' + str(sum(1 for t in range(len(delta)) if (eps[t] == 0 and delta[t] >= 2/3) or (eps[t] == 1 and delta[t] < 1/3))) + ' violations')
runs = defaultdict(int); t = 0
while t < len(inside):
    if inside[t]:
        r = 0
        while t + r < len(inside) and inside[t + r]: r += 1
        runs[r] += 1; t += r
    else: t += 1
tot = sum(runs.values())
print('    half-tube stays (run lengths of delta < 1/2): ' + ' '.join(f'{r}:{runs[r]}' for r in sorted(runs)[:16]) + f'  longest {max(runs)}')
print('    P(stay >= r): ' + ' '.join(f'{r}:{sum(c for rr, c in runs.items() if rr >= r)/tot:.4f}' for r in (1, 2, 3, 4, 6, 8, 12, 16, 20)))
tail = lambda r: sum(c for rr, c in runs.items() if rr >= r) / tot
print(f'    tail ratio per step, r = 6..20: {(tail(20)/tail(6))**(1/14):.4f}  (half-tube survival 3/4; a fair coin would give 1/2)')
ex = [t for t in range(len(delta) - 1) if inside[t]]
fz = sum(1 for t in ex if delta[t] < 1/3) / len(ex)
print(f'    exits only from delta in [1/3, 1/2) with eps = 0: share of inside steps with delta < 1/3 (forced even step, always stays) {fz:.4f}')
mism = sum(1 for t in range(len(delta) - 1) if inside[t] and inside[t + 1] and eps[t] != (1 if delta[t] >= 1/3 else 0))
print(f'    check: inside->inside steps always have eps_t = [delta_t >= 1/3]: {mism} exceptions')
cond = [eps[t] == (1 if delta[t] >= 1/3 else 0) for t in range(len(delta)) if inside[t]]
print(f'    P(eps_t = [delta_t >= 1/3] | inside) = {sum(cond)/len(cond):.4f}  (fair coin 0.5)')
print('(c) is eps a sliding-block image of g?  window g[t+a .. t+a+w-1]; trained on the first half, scored on the second (bits/letter)')
def xent(src, dst, w, a, own=False):
    half = T // 2; ctx = defaultdict(lambda: [1, 1])
    def key(t):
        k = 0
        for j in range(w): k = (k << 1) | src[t + a + j]
        return k
    for t in range(w + 1, half): ctx[key(t)][dst[t]] += 1
    H = 0.0; n = 0
    for t in range(half, T - w - 1):
        v = ctx[key(t)]; H -= math.log2(v[dst[t]] / (v[0] + v[1])); n += 1
    return H / n
pe = sum(eps) / T; pg = sum(g) / T
he = -(pe * math.log2(pe) + (1 - pe) * math.log2(1 - pe)); hg = -(pg * math.log2(pg) + (1 - pg) * math.log2(1 - pg))
for w in (4, 8, 12, 16):
    best = min((xent(g, eps, w, a), a) for a in range(-w, 1))
    own = xent(eps, eps, w, -w)
    print(f'    eps given g-window {w:2d}: {best[0]:.4f} bits (offset {best[1]:+d});  eps given its own past {w}: {own:.4f};  marginal {he:.4f}')
for w in (4, 8, 12, 16):
    best = min((xent(eps, g, w, a), a) for a in range(-w, 1))
    own = xent(g, g, w, -w)
    print(f'    g given eps-window {w:2d}: {best[0]:.4f} bits (offset {best[1]:+d});  g given its own past {w}: {own:.4f};  marginal {hg:.4f}')
cors = []
pe = sum(eps) / T; pg = sum(g) / T
for s in range(-50, 51):
    num = 0; n = 0
    for t in range(max(0, -s), min(T, T - s)): num += (eps[t] - pe) * (g[t + s] - pg); n += 1
    cors.append((s, num / n / math.sqrt(pe * (1 - pe) * pg * (1 - pg))))
mx = max(cors, key=lambda x: abs(x[1]))
print(f'    lagged correlation Corr(eps_t, g_(t+s)), |s| <= 50: max |c| = {abs(mx[1]):.4f} at s = {mx[0]} (null 2 sd = {2/math.sqrt(T):.4f})')
# (d) the parity given the real gear: Bayes reversal of the coin-sum law.
# delta_t = eps_t / 3 + (2/3) delta_(t+1).  If eps_t is a fair coin independent of delta_(t+1) ~ rho, then exactly
#   P(eps_t = 1 | delta_t = x) = rho(1.5x - 0.5) / (rho(1.5x - 0.5) + rho(1.5x)).
import numpy as np
D = np.array(delta); E = np.array(eps[:len(delta)])
fine = np.linspace(0, 1, 201); dens, _ = np.histogram(D, bins=fine, density=True)
rho = lambda y: np.where((y >= 0) & (y < 1), dens[np.clip((y * 200).astype(int), 0, 199)], 0.0)
print('(d) P(eps_t = 1 | delta_t) measured vs the reversal formula rho(1.5x - 1/2) / (rho(1.5x - 1/2) + rho(1.5x)):')
for lo, hi in ((0, 1/3), (1/3, 0.4), (0.4, 0.5), (0.5, 0.6), (0.6, 2/3), (2/3, 1)):
    m = (D >= lo) & (D < hi); x = D[m]; pp = rho(1.5 * x - 0.5) / np.maximum(rho(1.5 * x - 0.5) + rho(1.5 * x), 1e-300)
    print(f'    [{lo:.3f}, {hi:.3f}): n = {m.sum():6d}  measured {E[m].mean():.4f}  formula {pp.mean():.4f}')
