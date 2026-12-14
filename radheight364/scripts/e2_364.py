# Build 364 E2: radical-height quality along trajectory identities  p^U z0 + C_t = q^K z_t  (exact integers).
import sys, os, math, json
sys.path.insert(0, os.path.dirname(__file__))
from radlib364 import factor, rad_of, positive_triple, _lg
RAW = '/mnt/project-files/radheight364/raw/'
def orbit(name):
    """yields (t, U, K, z0, C, z_t, p, q) with p^U z0 + C = q^K z_t"""
    if name in ('c3x1_champ', 'c3x1_w11'):
        x0 = 12235060455 if name == 'c3x1_champ' else sum(2 ** e for e in (0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518))
        x, U, K, C = x0, 0, 0, 0
        while x % 2 == 0: x //= 2; K += 1
        t = 0
        while x > 1 and t < 120:
            y = 3 * x + 1; C = 3 * C + 2 ** K; U += 1
            while y % 2 == 0: y //= 2; K += 1
            x = y; t += 1
            yield t, U, K, x0, C, x, 3, 2
    elif name in ('b32_champ', 'b32_steered'):
        if name == 'b32_champ':
            d = [int(c) for c in '3 7 3 3 1 5 4 0 5 1 0 0 2 1 0 0 7 0 1 0 2 0 0 0 4 1 0 2 0 0 0 4 2 0 0 0 1 1 1 0 0 0 0 0 1 0 0 2 5 1 5 1 4 0 0 0 0 4 2 2 0 0 0 0 0 0 5 0 4 0 0 0 0 4 0 2 0 0'.split()]
            z0 = sum(b * 8 ** i for i, b in enumerate(d))
        else:
            z0 = 2 ** (3 * 20 + 2) - 9
        z, C, t = z0, 0, 0
        while z % 8 in (3, 7) and t < 200:
            h = 5 if z % 8 == 3 else 9
            C = 9 * C + h * 8 ** t; z = (9 * z + h) // 8; t += 1
            yield t, t, 3 * t, z0, C, z, 9, 2
    elif name == 'c2_u3':
        z0 = 3; z, C = z0, 0
        for t in range(1, 101):
            s = 1 if (3 * z + 1) % 4 == 2 else -1
            C = 3 * C + s * 2 ** (t - 1); z = (3 * z + s) // 2
            assert z % 2 == 1
            yield t, t, t, z0, C, z, 3, 2
    elif name == 'c5x1_7':
        x0 = 7; x, K, C = x0, 0, 0
        for t in range(1, 101):
            y = 5 * x + 1; C = 5 * C + 2 ** K
            while y % 2 == 0: y //= 2; K += 1
            x = y
            yield t, t, K, x0, C, x, 5, 2
    elif name == 'c5x1_cycle13':
        x0 = 13; x, K, C = x0, 0, 0
        for t in range(1, 31):
            y = 5 * x + 1; C = 5 * C + 2 ** K
            while y % 2 == 0: y //= 2; K += 1
            x = y
            yield t, t, K, x0, C, x, 5, 2
name = sys.argv[1]; secs = int(sys.argv[2]) if len(sys.argv) > 2 else 10
out = []; res = []
def say(s): out.append(s); print(s, flush=True)
say(f'# orbit {name}: identity p^U z0 + C_t = q^K z_t, positive coprime triple after dividing by the gcd; q_traj = log C / log rad(ABC)')
for t, U, K, z0, C, z, p, q in orbit(name):
    lhs, rhs = p ** U * z0 + C, q ** K * z
    assert lhs == rhs, (name, t)
    A, B, Cc, g = positive_triple(p ** U * z0, C, rhs)
    fs = [factor(x, secs) for x in (A, B, Cc)]
    if any(f is None for f in fs):
        res.append((t, None)); say(f't={t}: (unfactored within {secs}s)  height {Cc.bit_length()} bits'); continue
    f = {}
    for h in fs: f.update(h)
    r = rad_of(f); qt = _lg(Cc) / _lg(r)
    sq = _lg(r) / (_lg(A) + _lg(B) + _lg(Cc))    # how much of the full product the radical keeps
    res.append((t, round(qt, 6), g, Cc.bit_length(), round(sq, 4)))
    if t <= 10 or t % 10 == 0 or qt > 0.95: say(f't={t}: gcd g = {g}, height {Cc.bit_length()} bits, q_traj = {qt:.6f}, log rad / log(ABC) = {sq:.4f}')
fq = [x[1] for x in res if x[1] is not None]
say(f'SUMMARY {name}: {len(fq)} of {len(res)} prefixes factored; q_traj max {max(fq):.6f}, last {fq[-1]:.6f}, mean of last 20 {sum(fq[-20:]) / len(fq[-20:]):.6f}')
json.dump(res, open(RAW + f'E2_{name}.json', 'w'))
open(RAW + f'E2_{name}.txt', 'w').write('\n'.join(out) + '\n')
