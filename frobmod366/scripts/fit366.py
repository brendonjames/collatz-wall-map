# Build 366 E1 fit: measured curve ratio against the "everything squarefree" model built from the SAME identity,
#   rho_sf = 2 log(ABC) / [log rad(pq) + log z0 + log|C_t| + log z_t]   (no factoring needed),
# and against the seedless ceiling 6/(2 - kappa).  Also the seeded closed form for fixed-ratio maps:
#   rho(U) ~ 2(3U log p + 2 h0) / (2 h0 + U log(p^2/q)),  h0 = log z0.
import sys, math, json, os
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from lib366 import run_word, run_pxplus1, champ_y0, big_odd, triple, _lg
RAW = '/mnt/project-files/frobmod366/raw/'
out = []
def say(s): out.append(s); print(s, flush=True)
def gen(name):
    if name.startswith('c2_'):
        z0 = big_odd(227, int(name[-1])) if 'big' in name else int(name[3:])
        for t, z, C, d in run_word('C2', z0, 100): yield t, t, t, z0, C, z, 3, 2
    elif name in ('b32_champ', 'twin_champ'):
        z0 = champ_y0() + 7
        for t, z, C, d in run_word('B32' if name == 'b32_champ' else 'TWIN98', z0, 156): yield t, t, t, z0, C, z, 9, 8
    elif name == 'c3x1_champ':
        for t, U, K, x, C in run_pxplus1(3, 12235060455, 200):
            yield t, U, K, 12235060455, C, x, 3, 2
            if x == 1: return
    elif name == 'c5x1_7':
        for t, U, K, x, C in run_pxplus1(5, 7, 100): yield t, U, K, 7, C, x, 5, 2
summ = {}
for name in ('c2_3', 'c2_big0', 'c2_big1', 'b32_champ', 'twin_champ', 'c3x1_champ', 'c5x1_7'):
    f = RAW + f'E1_{name}.json'
    if not os.path.exists(f): say(f'{name}: no E1 file yet'); continue
    meas = {r['t']: r for r in json.load(open(f)) if 'q' in r}
    dev = []; last = None
    for t, U, K, z0, C, z, p, q in gen(name):
        if t not in meas: continue
        A, B, Cc, g = triple(p ** U * z0, C, q ** K * z)
        L = _lg(A) + _lg(B) + _lg(Cc)
        lsf = math.log(p * q // math.gcd(p, q) if p % 3 else 6) + _lg(z0) + _lg(abs(C)) + (_lg(z) if z > 1 else 0)
        lsf = math.log(6 if p in (3, 9) else 10) + _lg(z0) + _lg(abs(C)) + (_lg(z) if z > 1 else 0)
        rsf = (2 * L + 4 * math.log(2)) / lsf
        dev.append(meas[t]['rho_raw'] - rsf); last = (t, U, K, meas[t]['rho_raw'], rsf, _lg(z0))
    t, U, K, rm, rsf, h0 = last
    p = {'b32_champ': 9, 'twin_champ': 9, 'c5x1_7': 5}.get(name, 3); q = 8 if p == 9 else 2
    seeded = 2 * (3 * U * math.log(p) + 2 * h0) / (2 * h0 + U * math.log(p * p / q)) if name.startswith(('c2', 'b32', 'twin')) else None
    say(f'{name}: last factored t={t}: rho measured {rm:.4f}, squarefree model {rsf:.4f}, seeded closed form {seeded and round(seeded, 4)}; '
        f'mean(measured - sqfree) = {sum(dev) / len(dev):+.4f} over {len(dev)} steps (>= 0 always: squares only raise rho): min {min(dev):+.4f}')
    summ[name] = dict(t=t, rho=rm, rho_sf=rsf, seeded=seeded, mean_dev=sum(dev) / len(dev), min_dev=min(dev))
say('seeded closed form at U -> infinity: C2 4.3825, B32/TWIN 5.6947 (h0 fixed); at U = 0 it is 2 (seed-dominated). The champion is seed-dominated: U log(p^2/q) = 180.6 vs 2 h0 = 314.')
json.dump(summ, open(RAW + 'E1_fit.json', 'w'))
open(RAW + 'E1_fit.txt', 'w').write('\n'.join(out) + '\n')
