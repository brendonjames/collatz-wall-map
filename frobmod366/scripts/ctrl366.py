# Build 366 controls: contractive kills (and their time reversal), base-4 commensurable, ghosts, 5x+1 cycles.
import sys, math, json
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from lib366 import run_word, run_pxplus1, triple, factor, _lg, MAPS, curve_stats
RAW = '/mnt/project-files/frobmod366/raw/'
out = []; res = {}
def say(s): out.append(s); print(s, flush=True)
def stats_identity(a, b, c, secs=6):
    A, B, C, g = triple(a, b, c)
    s = curve_stats(A, B, C, secs)
    return s, g

say('## CTRL-1 contractive (2,3): z -> (2z - e)/3. Kill bound and the curve read along the orbit')
last = None; lastok = None
for z0 in (10 ** 30 + 7, 10 ** 12 + 39):
    for t, z, C, d in run_word('CON23', z0, 400):
        if t % 20 == 0 or abs(z) <= 1:
            s, g = stats_identity(2 ** t * z0, C, 3 ** t * z) if z else (None, None)
            if s:
                say(f'z0={z0} t={t} |z_t| bits {abs(z).bit_length()}: q={s["q"]:.4f} rho_raw={s["rho_raw"]:.4f}')
                lastok = (z0, t, s)
            elif abs(z) <= 1: say(f'z0={z0} t={t} z_t={z}: death identity did not factor in budget')
            last = (t, z)
        if abs(z) <= 1: break
    say(f'z0={z0}: killed at t = {last[0]} with z_t = {last[1]}')
say(f'Time reversal: each step z = (3 z_next + e)/2 is a full-alphabet 3/2 expansion, so the death identity 2^t z0 + C_t = 3^t z_t '
    f'IS an expansive 3/2 identity read backward. Last factored (z0={lastok[0]}, t={lastok[1]}): rho {lastok[2]["rho_raw"]:.4f}, q {lastok[2]["q"]:.4f}; '
    f'C2 value 4.38 / 0.73, contractive seedless ceiling 14.46 / 2.41')
res['CON23'] = {'last_factored': [lastok[0], lastok[1], lastok[2]['rho_raw'], lastok[2]['q']]}

say('## CTRL-2 contractive B3: z -> (3z + s)/4 on odd z. Every odd seed ends at a ghost (+-1) or dies at an even value')
ends = {'ghost+1': 0, 'ghost-1': 0, 'dies_even': 0}; maxt = 0
for z0 in range(-20001, 20002, 2):
    z = z0; t = 0
    while True:
        if z in (1, -1): ends['ghost%+d' % z] += 1; break
        if z % 2 == 0: ends['dies_even'] += 1; break
        z = (3 * z + MAPS['B3C'][2](z)) // 4; t += 1
    maxt = max(maxt, t)
say(f'all odd |z0| <= 20001: {ends}; longest life {maxt} steps (bound log_(4/3) 20001 + 2 = {math.log(20001) / math.log(4 / 3) + 2:.1f})')
res['B3C'] = {'ends': ends, 'maxt': maxt}

say('## CTRL-3 base 4 (commensurable): 4^m = 2^(2m). The step matrix [[4/2, 0],[0, 1]] = [[2,0],[0,1]] has ONE leg (the place 2)')
ok = True
for m in range(1, 61):
    n = 4 ** m; digs = []
    while n: digs.append(n % 4); n //= 4
    A, B, C = 4 ** m, 0, 2 ** (2 * m)
    disc = 16 * (A * B * C) ** 2
    ok &= set(digs) <= {0, 1} and disc == 0
say(f'm = 1..60: base-4 digits in {{0,1}} and the identity 4^m + 0 = 2^(2m) gives B = 0, so the curve Y^2 = X(X - A)(X + B) has discriminant 0 (singular): {ok}')
res['C1'] = ok

say('## CTRL-4 ghosts: fixed points are eternal integral orbits with an honest multiplicative profile')
for lab, name, z, p, q in (('B32 y=-5 (centered z=2)', 'B32', 2, 9, 8), ('B32 y=-9 (centered z=-2)', 'B32', -2, 9, 8), ('C2 / 3x+1 ghost u=-1', 'C2', -1, 3, 2)):
    zs = [zz for t, zz, C, d in run_word(name, z, 50)]
    assert all(zz == z for zz in zs) and len(zs) == 50
    rows = []
    for t in (5, 10, 20, 30, 40):
        s = curve_stats(q ** t, p ** t - q ** t, p ** t, 10)
        if s: rows.append((t, round(s['q'], 4), round(s['rho_raw'], 4)))
    say(f'{lab}: fixed for 50 steps; identity after the gcd |z|: {q}^t + ({p}^t - {q}^t) = {p}^t; (t, q, rho_raw): {rows}')
    res['ghost ' + lab] = rows

say('## CTRL-5 5x+1 cycles 13 and 17: eternal bounded orbits; per-lap identities 5^U x0 + C = 2^K x0')
for x0 in (13, 17):
    rows = []
    for t, U, K, x, C in run_pxplus1(5, x0, 18):
        if x == x0:
            s, g = stats_identity(5 ** U * x0, C, 2 ** K * x0)
            rows.append((t // 3, U, K, g, s and round(s['q'], 4), s and round(s['rho_raw'], 4)))
    say(f'x0 = {x0}: laps (lap, U, K, gcd, q, rho_raw): {rows}')
    res[f'5x1_cycle{x0}'] = rows
json.dump(res, open(RAW + 'CTRL.json', 'w'))
open(RAW + 'CTRL.txt', 'w').write('\n'.join(out) + '\n')
