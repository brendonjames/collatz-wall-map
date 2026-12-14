# Build 366 E1: what the multiplicative side sees along each orbit.
#  (a) the state itself: omega(z_t) and log rad(z_t) / log z_t
#  (b) the trajectory identity p^U z0 + C_t = q^K z_t -> positive coprime A + B = C -> curve Y^2 = X(X - A)(X + B)
#      quality q = log C / log rad(ABC), discriminant-conductor ratio rho = log|disc| / log conductor (raw and 2-adically reduced)
import sys, math, json, time
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from lib366 import run_word, run_pxplus1, champ_y0, big_odd, triple, factor, _lg, ceiling
RAW = '/mnt/project-files/frobmod366/raw/'
name = sys.argv[1]; secs = int(sys.argv[2]) if len(sys.argv) > 2 else 8

def orbit():
    if name.startswith('c2_'):
        z0 = big_odd(227, int(name[-1])) if 'big' in name else int(name[3:])
        T = 78 if 'big' in name else 100
        for t, z, C, d in run_word('C2', z0, T): yield t, t, t, z0, C, z, 3, 2
    elif name == 'twin_champ':
        z0 = champ_y0() + 7
        for t, z, C, d in run_word('TWIN98', z0, 156): yield t, t, t, z0, C, z, 9, 8
    elif name == 'b32_champ':
        z0 = champ_y0() + 7
        for t, z, C, d in run_word('B32', z0, 200): yield t, t, t, z0, C, z, 9, 8
    elif name == 'c3x1_champ':
        for t, U, K, x, C in run_pxplus1(3, 12235060455, 200):
            yield t, U, K, 12235060455, C, x, 3, 2
            if x == 1: return
    elif name == 'c5x1_7':
        for t, U, K, x, C in run_pxplus1(5, 7, 100): yield t, U, K, 7, C, x, 5, 2

fz0 = None; rows = []; out = []
def say(s): out.append(s); print(s, flush=True)
say(f'# E1 {name}: per-step factor budget {secs}s')
t0 = time.time()
for t, U, K, z0, C, z, p, q in orbit():
    assert p ** U * z0 + C == q ** K * z
    if fz0 is None: fz0 = factor(z0, 60)
    fz = factor(z, secs)
    row = {'t': t, 'U': U, 'K': K, 'bits_z': z.bit_length()}
    if fz is not None and z > 1:
        row['omega'] = len(fz); row['radshare_z'] = sum(math.log(r) for r in fz) / _lg(z)
    elif z == 1:
        row['omega'] = 0; row['radshare_z'] = None
    A, B, Cc, g = triple(p ** U * z0, C, q ** K * z)
    row['g'] = g
    fC = factor(abs(C), secs) if C else {}
    if fz is not None and fC is not None and fz0 is not None:
        primes = set(fz) | set(fC) | set(fz0) | {2, 3, 5}
        lr = sum(math.log(r) for r in primes if A % r == 0 or B % r == 0 or Cc % r == 0)
        L = _lg(A) + _lg(B) + _lg(Cc)
        ev = [x for x in (A, B, Cc) if x % 2 == 0][0]; v2 = (ev & -ev).bit_length() - 1
        row['q'] = _lg(Cc) / lr; row['rho_raw'] = (2 * L + 4 * math.log(2)) / lr
        row['rho_red'] = (2 * L - 8 * math.log(2)) / lr if v2 >= 4 else None
        row['v2_even'] = v2
    rows.append(row)
    if t <= 5 or t % 10 == 0 or row.get('rho_raw', 0) > 5.8:
        say(f"t={t:3d} U={U} K={K} bits(z)={row['bits_z']} omega={row.get('omega')} radshare_z={row.get('radshare_z') and round(row['radshare_z'], 4)} "
            f"q={row.get('q') and round(row['q'], 4)} rho_raw={row.get('rho_raw') and round(row['rho_raw'], 4)} rho_red={row.get('rho_red') and round(row['rho_red'], 4)} g={g}")
last = rows[-1]
kap = last['K'] * math.log(2 if name != 'b32_champ' else 8) / (last['U'] * math.log({'b32_champ': 9, 'c5x1_7': 5}.get(name, 3)))
if name in ('b32_champ', 'twin_champ'): kap = math.log(8) / math.log(9)
cq, cr = ceiling(2, 2, kap)
fq = [r for r in rows if 'q' in r]; fo = [r for r in rows if r.get('omega') is not None]
tail = fq[-20:]
say(f'SUMMARY {name}: steps {len(rows)}, identity factored {len(fq)}, state factored {len(fo)}; kappa(final) = {kap:.4f}; '
    f'near-squarefree ceilings q* = {cq:.4f}, rho* = {cr:.4f}')
if fq:
    say(f'  q: max {max(r["q"] for r in fq):.4f}, mean last 20 {sum(r["q"] for r in tail) / len(tail):.4f}; '
        f'rho_raw: max {max(r["rho_raw"] for r in fq):.4f}, mean last 20 {sum(r["rho_raw"] for r in tail) / len(tail):.4f}; '
        f'rho_red available {sum(1 for r in fq if r["rho_red"] is not None)}')
if fo:
    rs = [r['radshare_z'] for r in fo if r['radshare_z']]
    say(f'  state: omega max {max(r["omega"] for r in fo)}, mean {sum(r["omega"] for r in fo) / len(fo):.2f}; radshare_z mean {sum(rs) / len(rs):.4f}, min {min(rs):.4f}')
say(f'  wall {time.time() - t0:.1f}s')
json.dump(rows, open(RAW + f'E1_{name}.json', 'w'))
open(RAW + f'E1_{name}.txt', 'w').write('\n'.join(out) + '\n')
