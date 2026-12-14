"""E3: string complexity along orbits: 3x+1 from 2^T - 1, B_{3,2} relay seeds (Thue-Morse, alternating, 160 letters),
5x+1 from 7, B_3, plain halving; lethal controls (negative cycles, rational ghosts) and L_F2(3^T)."""
import sys, os, random, time, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common284 import *

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')

def bm_F2_int(bits):
    """Berlekamp-Massey over F_2 with Python-int bit vectors. bits: list of 0/1. Returns L."""
    C = 1; B = 1; L = 0; m = 1; R = 0
    for n, sn in enumerate(bits):
        R = (R << 1) | sn
        d = bin(C & R).count('1') & 1
        if d == 0: m += 1; continue
        T = C; C ^= B << m
        if 2 * L <= n: L = n + 1 - L; B = T; m = 1
        else: m += 1
    return L

# sanity: agree with the generic BM
random.seed(1)
for _ in range(200):
    s = [random.randint(0, 1) for _ in range(random.randint(1, 80))]
    assert bm_F2_int(s) == bm_Fp(s, 2)[0]

def measures(x, f3=True):
    b = digits(x, 2); L = len(b)
    out = dict(L=L, lz=lz76(b) * math.log2(L) / L if L > 1 else 0, bm2=bm_F2_int(b) / L)
    if f3:
        t = digits(x, 3); out['bm3'] = bm_Fp(t, 3)[0] / len(t); out['L3'] = len(t)
    return out

def step_T3(x, s): return ((3 * x + 1) // 2, 0) if x % 2 else (x // 2, 0)
def step_T5(x, s): return ((5 * x + 1) // 2, 0) if x % 2 else (x // 2, 0)
def step_B3(x, s):
    if x % 2 == 0: return (x // 2, 0)
    if s < 1: return ((3 * x + 1) // 2, s + 1)
    return ((x + 1) // 2, 0)
def step_B32(x, s):
    if x % 2 == 0: return (x // 2, 0)
    if s < 2: return ((3 * x + 1) // 2, s + 1)
    return ((x + 1) // 2, 0)
def R32(y):
    r = y % 8
    if r % 2 == 0: return y // 2
    if r in (1, 5): return (3 * y + 1) // 4
    if r == 3: return (9 * y + 5) // 8
    return (9 * y + 9) // 8
def br32(y):
    r = y % 8
    return 'H' if r % 2 == 0 else ('S' if r in (1, 5) else ('L' if r == 3 else "L'"))

def tm(m): return ['L' if bin(i).count('1') % 2 == 0 else 'M' for i in range(m)]
def alt(m): return ['L', 'M'] * (m // 2) + ['L'] * (m % 2)
def realise(word):
    A, S, K = 1, 0, 0
    for ch in word:
        c = 5 if ch == 'L' else 9; A, S, K = 9 * A, 9 * S + c * 2 ** K, K + 3
    y0 = (-S * pow(A, -1, 2 ** K)) % 2 ** K
    return y0 or 2 ** K

def orbit(step, x, tmax, stop=1):
    xs = [x]; s = 0
    for t in range(tmax):
        if x <= stop: break
        x, s = step(x, s); xs.append(x)
    return xs

def track(xs, ts, f3=True):
    return [(t, measures(xs[t], f3)) for t in ts if t < len(xs) and xs[t] > 1]

def fmt(t, m):
    s = f"    t={t:5d} bits={m['L']:4d} LZn={m['lz']:.3f} BM2/L={m['bm2']:.3f}"
    if 'bm3' in m: s += f" BM3/L3={m['bm3']:.3f}"
    return s

def zone_avg(rows, key):
    v = [m[key] for _, m in rows if m['L'] >= 40]
    return (sum(v) / len(v), min(v), max(v), len(v)) if v else (float('nan'),) * 3 + (0,)

def main():
    t0 = time.time(); summary = {}
    P('=== E3: string complexity along orbits ===')
    P('LZn = LZ76 phrases * log2(L) / L (about 1 for a random bit string, -> 0 for periodic);')
    P('BM2/L = F_2 linear complexity of the binary string / bitlength (1/2 for a random string); BM3/L3 same in base 3 over F_3.')
    # controls: random strings
    random.seed(284)
    for L in (64, 128, 256, 512):
        xs = [random.getrandbits(L) | (1 << (L - 1)) for _ in range(50)]
        ms = [measures(x) for x in xs]
        P(f'  random {L}-bit integers (50): LZn mean {sum(m["lz"] for m in ms)/50:.3f}, BM2/L mean {sum(m["bm2"] for m in ms)/50:.3f}, '
          f'BM3/L3 mean {sum(m["bm3"] for m in ms)/50:.3f}')
    P('')
    P('--- lethal controls: 2-adic truncations (256 bits) of negative cycles and rational ghosts ---')
    for name, num, den in (('-1', -1, 1), ('-5', -5, 1), ('-17', -17, 1), ('76/5', 76, 5), ('251/13', 251, 13), ('-5/7', -5, 7)):
        N = 256; x = (num * pow(den, -1, 2 ** N)) % 2 ** N
        b = digits(x, 2) + [0] * (N - x.bit_length())
        P(f'  {name:7s}: L_F2 of 256-bit 2-adic window = {bm_F2_int(b):3d}, LZ phrases {lz76(b):3d}, p_4 = {subword(b, 4)}')
    P('  (every ghost: bounded BM complexity and O(1) subword complexity, as the brief says. Positive orbit strings are')
    P('   finite with a top; the ghosts have no top.)')
    P('')
    # (a) 3x+1 from 2^T - 1
    for T in (40, 80, 160):
        x0 = 2 ** T - 1
        xs = orbit(step_T3, x0, 6 * T + 1)
        for t in range(T + 1):
            assert xs[t] == 3 ** t * 2 ** (T - t) - 1
        ts = list(range(0, T + 1, max(1, T // 8))) + list(range(T, 6 * T + 1, max(1, T // 4)))
        rows = track(xs, sorted(set(ts)))
        P(f'--- (a) 3x+1 from 2^{T} - 1: climb x_t = 3^t 2^(T-t) - 1 verified for t <= {T}; seam at t = {T} (x = 3^{T} - 1) ---')
        for t, m in rows: P(fmt(t, m))
        climb = track(xs, range(1, T + 1)); forced = track(xs, range(T + 1, min(len(xs), 6 * T + 1)))
        summary[f'3x+1 T={T} climb'] = {k: zone_avg(climb, k) for k in ('lz', 'bm2', 'bm3')}
        summary[f'3x+1 T={T} forced'] = {k: zone_avg(forced, k) for k in ('lz', 'bm2', 'bm3')}
        # BM2 of the climb vs the low-ones block: the string is (binary of 3^t - 1) above (T - t) trailing ones
        P(f'    climb: BM2 at t = 1, 2, 4, 8, T/4, T/2, T: '
          + ', '.join(str(bm_F2_int(digits(xs[t], 2))) for t in (1, 2, 4, 8, T // 4, T // 2, T)))
    P('')
    P('--- L_F2(W_2(3^T)) / bitlength(3^T), T = 1..600 ---')
    devs = []
    for T in range(1, 601):
        b = digits(3 ** T, 2); L = len(b); l2 = bm_F2_int(b)
        devs.append(l2 - (L + 1) // 2)
        if T in (5, 10, 20, 40, 80, 160, 320, 600): P(f'    T={T:3d} bits={L:4d} L_F2={l2:4d} ratio {l2/L:.3f}')
    P(f'    L_F2(3^T) - ceil(L/2) over T = 1..600: min {min(devs)}, max {max(devs)}, mean {sum(devs)/len(devs):.2f}')
    P('    so multiplication by 3 saturates F_2 linear complexity at once: 3^T is a "random-looking" bit string from T ~ 5 on.')
    P('    The climb x_t = 3^t 2^(T-t) - 1 is (3^t - 1) on top of (T-t) ones: its BM2 is set by the 3^t - 1 block, about t log2(3)/2.')
    P('')
    # (b) B32 relay seeds
    for name, gen in (('Thue-Morse', tm), ('alternating', alt)):
        y0 = realise(gen(160)); ys = [y0]; y = y0
        for t in range(500):
            if y in (1, 7, 9) or y <= 1: break
            y = R32(y); ys.append(y)
        word = [br32(ys[t]) for t in range(min(160, len(ys)))]
        long_steps = sum(1 for w in word if w in ('L', "L'"))
        rows = track(ys, list(range(0, min(len(ys), 501), 20)))
        P(f'--- (b) B_3,2 return map R, {name} 160-letter relay seed ({y0.bit_length()} bits), {len(ys)-1} returns; first 160 letters long: {long_steps} ---')
        for t, m in rows: P(fmt(t, m))
        summary[f'B32 {name} binge'] = {k: zone_avg(track(ys, range(1, 161)), k) for k in ('lz', 'bm2', 'bm3')}
        summary[f'B32 {name} after'] = {k: zone_avg(track(ys, range(161, len(ys))), k) for k in ('lz', 'bm2', 'bm3')}
    P('')
    # (c) 5x+1 from 7
    xs = orbit(step_T5, 7, 1500)
    rows = track(xs, list(range(0, 1501, 100)))
    P(f'--- (c) 5x+1 from 7, t <= 1500 (final bitlength {xs[-1].bit_length()}) ---')
    for t, m in rows: P(fmt(t, m))
    summary['5x+1 from 7 (t 300..1500)'] = {k: zone_avg(track(xs, range(300, 1501, 3)), k) for k in ('lz', 'bm2', 'bm3')}
    # (d) B3 and halving, from 2^T - 1 and random seeds
    for T in (80, 160):
        xs = orbit(step_B3, 2 ** T - 1, 6 * T)
        P(f'--- (d) B_3 from 2^{T} - 1: {len(xs)-1} steps, peak bits {max(x.bit_length() for x in xs)} ---')
        rows = track(xs, list(range(0, len(xs), max(1, len(xs) // 10))))
        for t, m in rows: P(fmt(t, m))
        summary[f'B3 T={T}'] = {k: zone_avg(track(xs, range(1, len(xs))), k) for k in ('lz', 'bm2', 'bm3')}
    random.seed(2841)
    seed = random.getrandbits(400) | (1 << 399) | 1
    for name, step in (('3x+1', step_T3), ('B3', step_B3), ('B32', step_B32), ('5x+1', step_T5)):
        xs = orbit(step, seed, 600)
        summary[f'random 400-bit seed, {name}, t<=600'] = {k: zone_avg(track(xs, range(1, len(xs), 2)), k) for k in ('lz', 'bm2', 'bm3')}
    xs = [seed >> t for t in range(0, 390)]
    summary['halving (seed >> t)'] = {k: zone_avg(track(xs, range(0, len(xs), 2)), k) for k in ('lz', 'bm2', 'bm3')}
    P('')
    P('--- E3.2 zone averages (mean, min, max, samples) over states with >= 40 bits ---')
    for k, d in summary.items():
        P(f'  {k:38s} ' + '  '.join(f'{m}: {d[m][0]:.3f} [{d[m][1]:.3f},{d[m][2]:.3f}] n={d[m][3]}' for m in ('lz', 'bm2', 'bm3')))
    json.dump({k: {m: list(v) for m, v in d.items()} for k, d in summary.items()}, open(os.path.join(RAW, 'E3_summary.json'), 'w'), indent=1)
    P(f'time {time.time()-t0:.0f}s')

if __name__ == '__main__':
    main(); dump(os.path.join(RAW, 'E3.txt'))
