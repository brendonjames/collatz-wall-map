# Build 632 verifier (fresh code; nothing imported from this build's other scripts).  Writes paperclose632/raw/verify.txt,
# plus the referee and showcase transcripts raw/K75_full.txt, raw/K75_faults.txt, raw/showcase.txt.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B paperclose632/scripts/verify632.py
import os, sys, json, time, subprocess, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
L = []; NP = [0, 0]; T0 = time.time()
def check(name, ok, msg):
    NP[0 if ok else 1] += 1; L.append(f'[{"PASS" if ok else "FAIL"}] {name}: {msg}'); print(L[-1], flush=True)
J1 = json.load(open(os.path.join(RAW, 'E1_lattice632.json'))); J2 = json.load(open(os.path.join(RAW, 'E2_o1_closure.json')))
J622 = json.load(open(os.path.join(ROOT, 'rungalattice622', 'raw', 'E1_lattice622.json')))
LAM = J622['lam']
def readlat(m, ctrl=False):
    S, P, cap = {}, [], None
    for ln in open(os.path.join(RAW, f'lattice632_m{m}{"_ctrl" if ctrl else ""}.txt')):
        p = ln.split()
        if not p or p[0] == '#': continue
        if p[0] == 'S': S[int(p[1])] = (float(p[2]), float(p[3]))
        elif p[0] == 'P': P.append((int(p[1]), int(p[2]), float(p[3]), float(p[4])))
        elif p[0] == 'CAP': cap = {8: (float(p[3]), (int(p[5]), int(p[6]))), 11: (float(p[9]), (int(p[11]), int(p[12])))}
    return S, P, cap
LAT = {m: readlat(m) for m in range(2, 9)}; CTL = {m: readlat(m, True) for m in range(2, 5)}
# ---------------- Stage A
def regression_ok(lat):
    ok = True
    for m in (2, 3, 4):
        for r0 in (8, 11):
            old = J622['small'][str(m)]['res'][str(r0)]['cap']; new = lat[m][2][r0][0]; rel = (new - old) / old
            ok &= -1e-11 <= rel <= 1e-9
    return ok
check('V1', regression_ok(LAT), 'C kernel caps for m = 2, 3, 4 (both push depths) sit on 622\'s certified caps: relative difference in [-1e-11, 1e-9]')
def control_ok(ctl):
    ok = True
    for m in (2, 3, 4):
        S, P, cap = ctl[m]; c0 = S[0][0] / LAM ** m
        ok &= c0 >= 1.116 and cap[8][1] != (0, 0) and cap[11][1] != (0, 0)
    return ok
check('V2', control_ok(CTL), 's = 0 control (the window copy let back in): per-shift cap of s = 0 is >= 1.116 at m = 2, 3, 4 and the pair maximum never lands on (0, 0)')
def capfold_ok(lat):
    """recompute every pair cap from the raw pair lines: cap = max pair value / lam^(m+1), both push depths"""
    ok = True
    for m, (S, P, cap) in lat.items():
        for r0, col in ((8, 2), (11, 3)):
            mx = max(p[col] for p in P) / LAM ** (m + 1)
            ok &= abs(mx - cap[r0][0]) <= 1e-12 * cap[r0][0] and len(P) == 2 * len(S)
    return ok
check('V3', capfold_ok(LAT), 'every pair cap m = 2..8 re-folded from the raw pair lines (max / lam^(m+1)) equals the stored CAP line; every shift is paired once per branch')
def assemble(lat, big):
    out = {}
    for r0 in (8, 11):
        pcs = {f'm = {m}': lat[m][2][r0][0] for m in range(2, 9)}
        pcs['m = 9'] = big[str(r0)]['cap_m9']; pcs['m >= 10'] = big[str(r0)]['cap_m10']; out[r0] = (max(pcs.values()), pcs)
    return out
AS = assemble(LAT, J622['big'])
def kappa_ok(AS):
    k8, p8 = AS[8]; k11, p11 = AS[11]
    return (round(k8, 6) == 0.750337 and round(k11, 6) == 0.749427 and max(p8, key=p8.get) == 'm >= 10'
            and all(v < 0.7371 for kk, v in p8.items() if kk != 'm >= 10') and abs(k8 - J1['kappa_r0_8']) < 1e-12 and abs(k11 - J1['kappa_r0_11']) < 1e-12)
check('V4', kappa_ok(AS), f'kappa re-assembled over m = 2..8 (this build), m = 9 and m >= 10 (622): {AS[8][0]:.6f} for d >= 10, {AS[11][0]:.6f} for d >= 21; every piece but m >= 10 < 0.7371; m = 5..8 max {max(AS[8][1][f"m = {m}"] for m in range(5, 9)):.6f}')
check('V5', J1['regression_ok'] and J1['control_ok'] and J1['independent_ok'] and J1['assembly_numpy_ok'], 'stored Stage A flags: regression, control, independent numpy interval path product (m = 5, 6), numpy re-assembly all True')
# ---------------- Stage B
def o1(tr): return sum(t % 2 for t in tr) == 1
p1 = all((2 ** i + 2 ** j + 2 ** k) % 8 == 6 and i <= 2 or (2 ** i + 2 ** j + 2 ** k) % 8 != 6 for i in range(12) for j in range(i, 12) for k in range(j, 12))
p1b = all(sum(3 ** t for t in tr) % 8 == 6 for tr in itertools.combinations_with_replacement(range(10), 4) if o1(tr))
check('V6', p1 and p1b, 'P1 fresh: one odd trit exponent gives 6 mod 8 for every exponent tuple < 10, and a bit sum = 6 mod 8 forces the smallest exponent i <= 2 (exponents < 12)')
M12 = 4096; per = 1
while pow(3, per, M12) != 1: per += 1
pw = [pow(3, t, M12) for t in range(per)]
import numpy as np
Ev = np.unique(np.array(pw[0::2], dtype=np.int64)); Od = np.unique(np.array(pw[1::2], dtype=np.int64))
E2s = np.unique((Ev[:, None] + Ev[None, :]) % M12); E3s = np.unique((E2s[:, None] + Ev[None, :]) % M12)
res = set(np.unique((E3s[:, None] + Od[None, :]) % M12).tolist())
pats = sorted({(i, j) for i in range(12) for j in range(i, 12) if (2 ** i + 2 ** j) % M12 in res})
one = [i for i in range(12) if 2 ** i % M12 in res]
check('V7', len(res) == 512 and pats == [(1, 2)] and one == [] and 0 not in res, f'P2 fresh (period of 3 mod 2^12 = {per}, three even exponents plus one odd): trit side hits {len(res)} residues; with k >= 12 only (i, j) = {pats} survives')
def box(kmax, tmax, extra=()):
    T = {}
    for tr in itertools.combinations_with_replacement(range(tmax + 1), 4):
        if o1(tr): T.setdefault(sum(3 ** t for t in tr), []).append(tr)
    out = []
    for bt in itertools.combinations_with_replacement(range(kmax + 1), 3):
        v = sum(2 ** b for b in bt)
        for tr in T.get(v, []): out.append((v, list(tr), list(bt)))
    return sorted(out + list(extra))
B17 = box(17, 11); B60 = box(60, 38)
stored = sorted((v, list(a), list(b)) for v, a, b in J2['box'])
def box_ok(b): return b == stored and len(b) == 6 and all(sum(3 ** t for t in a) == v == sum(2 ** t for t in bb) for v, a, bb in b)
check('V8', box_ok(B17) and B60 == B17, f'box re-exhausted: k <= 17 (trits <= 11) gives exactly the 6 stored solutions; a wider fresh brute force k <= 60, trits <= 38 adds none ({len(B60)} solutions)')
def z_scan():
    P9 = {9 ** v: v for v in range(800)}
    hits2 = []
    for k in range(1, 1200):
        R = 4 + 2 ** k; u = 1; t = 9
        while t < R:
            r = R - t
            if r % 3 == 0 and r // 3 in P9: hits2.append((u, P9[r // 3], k))
            u += 1; t *= 9
    hits1 = []
    for k in range(1, 260):
        R = 5 + 2 ** k; u = 1; tu = 9
        while tu < R:
            v = u; tv = tu
            while tu + tv < R:
                r = R - tu - tv
                if r % 3 == 0 and r // 3 in P9: hits1.append((u, v, P9[r // 3], k))
                v += 1; tv *= 9
            u += 1; tu *= 9
    return hits2, hits1
h2, h1 = z_scan()
check('V9', all(k <= 17 for *_, k in h2 + h1) and len(h2) + len(h1) > 0, f'exact big-integer scans of the split equations past the box: z0 = 2 (9^u + 3*9^v = 4 + 2^k) for k < 1200 hits {h2}; z0 = 1 (9^u + 9^v + 3*9^w = 5 + 2^k) for k < 260 hits {h1}; all inside k <= 17')
C = J2['controls']
check('V10', J2['P1'] and J2['P2']['ok'] and all(v['survivors'] == 0 for v in J2['sieve'].values()) and J2['sieve']['1']['cells'] == 536887296
      and len(C['plants']) == 8 and all(p['survived'] and p['nudged_gone'] for p in C['plants']) and C['genuine_ok'],
      'stored sieves: z0 = 2 (32,768 cells) and z0 = 1 (536,887,296 cells) 0 survivors; 8/8 planted solutions survive, 8/8 nudged by +2^18 die; the 6 genuine solutions pass every lock')
locks = [65537, 257, 17, 5, 41, 193]
gen = all((sum(3 ** t for t in a) - 2 ** b[0] - 2 ** b[1] - 2 ** b[2]) % p == 0 for v, a, b in stored for p in locks)
check('V11', gen and all(480 % (p - 1) == 0 or 480 % pow_order == 0 for p in locks for pow_order in [next(e for e in range(1, p) if pow(2, e, p) == 1)]),
      'fresh: every genuine solution satisfies its identity mod each lock prime, and the order of 2 mod every lock prime divides 480 (so the k-mask mod 480 is well posed)')
# ---------------- Stage C: referee and showcase, transcripts saved
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def run(args, out):
    t = time.time(); r = subprocess.run([sys.executable, '-I', '-B'] + args, cwd=ROOT, env=ENV, capture_output=True, text=True); dt = time.time() - t
    open(os.path.join(RAW, out), 'w').write(r.stdout + r.stderr); return r, dt
K75 = os.path.join(HERE, 'key75_arena.py')
r, dt = run([K75, '--verify', '--full'], 'K75_full.txt'); last = [l for l in r.stdout.splitlines() if l.strip()][-1] if r.stdout.strip() else ''
import re
mm = re.search(r'(\d+)/(\d+) passed', last)
check('V12', r.returncode == 0 and mm is not None and mm.group(1) == mm.group(2) and int(mm.group(1)) >= 413, f'key75_arena --verify --full: {last.strip()} ({dt:.1f} s)')
r, dt = run([K75, '--fault-test'], 'K75_faults.txt'); last = [l for l in r.stdout.splitlines() if l.strip()][-1] if r.stdout.strip() else ''
check('V13', r.returncode == 0 and '4/4' in r.stdout, f'key75_arena --fault-test: {last.strip()}')
r, dt = run([os.path.join(HERE, 'showcase_verify632.py')], 'showcase.txt'); last = [l for l in r.stdout.splitlines() if l.strip()][-1] if r.stdout.strip() else ''
check('V14', r.returncode == 0 and last.endswith('ALL PASS') and dt < 30 and '0 archive changes' in last, f'showcase_verify632: {last[:160]} (wall {dt:.1f} s)')
# ---------------- planted faults: each must be caught by the matching fresh check
bad = {m: (S, P, dict(cap)) for m, (S, P, cap) in LAT.items()}; bad[8][2][8] = (bad[8][2][8][0] * (1 - 1e-6), bad[8][2][8][1])
check('F1', not capfold_ok(bad), 'planted: m = 8 cap shaved by one part per million -> the re-fold from the pair lines catches it')
check('F2', not box_ok(sorted(stored + [(2 ** 1 + 2 ** 2 + 2 ** 9, [0, 1, 2, 6], [1, 2, 9])])), 'planted: a fake seventh solution 518 (false identity) -> the box comparison and re-summing catch it')
bigbad = json.loads(json.dumps(J622['big'])); bigbad['8']['cap_m10'] = 0.70
check('F3', not kappa_ok(assemble(LAT, bigbad)), 'planted: m >= 10 piece lowered to 0.70 -> the kappa assembly no longer reproduces the certified value and the culprit piece moves')
ctlbad = {m: (dict(S), P, cap) for m, (S, P, cap) in CTL.items()}; ctlbad[3][0][0] = (1.0 * LAM ** 3, 0)
check('F4', not control_ok(ctlbad), 'planted: s = 0 control cap forced to 1.0 (a fake closure of the window copy) -> the lethal control catches it')
L.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L[-1]); print(f'({time.time() - T0:.1f} s)')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
sys.exit(1 if NP[1] else 0)
