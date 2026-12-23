"""Build 632 showcase verifier: one command, under 30 seconds, writes nothing.

    PYTHONDONTWRITEBYTECODE=1 python3 -I -B paperclose632/scripts/showcase_verify632.py

What it does, in order:
  0. records the size and modification time of every file in the archive (so it can prove at the end that it changed nothing);
  1. runs the Key 7.5 referee (--verify --full, then --fault-test): the C1-C4 lethal gauntlet, every inherited Key 7.0..7.4 layer,
     the new layer 10, the harness self-test and the name scan, and the four planted faults;
  2-6. reads the referee's verdicts for every headline result of the archive and adds small live recomputations in exact integers
     (base-3 digits of 2^n, the o = 1 solutions, the kappa(d) assembly, the k = 6 crossover);
  7. re-reads the archive's sizes and times and reports any change.
A headline is GREEN only if every referee check it rests on is PASS and its live recomputation agrees."""
import sys
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
import os, re, json, time, subprocess, math
W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
def A(*a): return os.path.join(ARCH, *a)
def stat_all():
    S = {}
    for dp, dn, fs in os.walk(ARCH):
        dn[:] = [d for d in dn if d not in ('.git', 'uploads')]
        for f in fs:
            p = os.path.join(dp, f)
            try: st = os.stat(p); S[p] = (st.st_size, st.st_mtime_ns)
            except FileNotFoundError: pass
    return S
BEFORE = stat_all()
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
ref = subprocess.run([sys.executable, '-I', '-B', A('paperclose632', 'scripts', 'key75_arena.py'), '--verify', '--full'], capture_output=True, text=True, env=env)
flt = subprocess.run([sys.executable, '-I', '-B', A('paperclose632', 'scripts', 'key75_arena.py'), '--fault-test'], capture_output=True, text=True, env=env)
TAG = {}
for ln in ref.stdout.splitlines():
    m = re.match(r'\[(PASS|FAIL)\] (\S+) (.*)', ln)
    if m: TAG[m.group(2)] = (m.group(1) == 'PASS', m.group(3))
summary = [l for l in ref.stdout.splitlines() if l.startswith('KEY 7.5 ARENA')]
fsum = [l for l in flt.stdout.splitlines() if l.startswith('FAULT TEST')]
ROWS = []; ALL = [True]
def need(*pats):
    """every referee tag matching one of the patterns must exist and PASS"""
    hit = [(t, v) for t, v in TAG.items() if any(re.fullmatch(p, t) for p in pats)]
    missing = [p for p in pats if not any(re.fullmatch(p, t) for t, _ in hit)]
    return bool(hit) and not missing and all(v[0] for _, v in hit), len(hit)
def row(sec, name, tags, live=None, note=''):
    ok, n = need(*tags) if tags else (True, 0)
    lok = True if live is None else live
    good = ok and lok; ALL[0] &= good
    ROWS.append((sec, name, good, n, note)); print(f'  [{"GREEN" if good else "RED  "}] {name}  ({n} referee checks' + (', live check agrees' if live is not None and lok else '') + (f'; {note}' if note else '') + ')')
print('THE WALL: 3x+1 and #406 obstruction archive, showcase verifier (Build 632)\n')
print(f'1. Key 7.5 referee: {summary[-1] if summary else "no summary line"};  {fsum[-1] if fsum else "no fault-test line"}')
row(1, 'C1-C4 lethal gauntlet (full 3/2 relay, TWIN98, B5, 5x+1) and every inherited key layer', [r'A0[1-9]', r'(?!K75-).*'])
row(1, 'Key 7.5 layer 10 (builds 629..632) and its four planted faults', [r'K75-.*'], live=bool(fsum) and fsum[-1].startswith('FAULT TEST: 4/4'))
print('\n2. #406 with one power of 2  (2^n written in base 3 with digits 0 and 1 only, n > 8)')
# live: every 2^n, 9 <= n <= 3000, has a digit 2 in base 3 (digit array doubled in place)
dg = [1]; ok2 = True
for n in range(1, 3001):
    c = 0
    for i in range(len(dg)):
        v = 2 * dg[i] + c; dg[i] = v % 3; c = v // 3
    if c: dg.append(c)
    if n >= 9 and 2 not in dg: ok2 = False
row(2, 'weight floor: any counterexample has at least 52 base-3 ones', [r'K6-F1'], live=ok2, note='live: 2^n has a base-3 digit 2 for every n = 9..3000')
row(2, 'co-weight ceiling wt_3(2^n) <= D - 13 (hot-leaf cover closed)', [r'K73-SPINE-2'])
row(2, 'off the 2^8 shadow ray: wt_3(2^n) <= D - 46', [r'K74-V-606', r'K74-G-606', r'K74-V-607', r'K74-G-607', r'K73-OFF-3'])
print('\n3. #406 with several powers of 2: closed exponential-equation families')
J = json.load(open(A('paperclose632', 'raw', 'E2_o1_closure.json')))
ok3 = len(J['box']) == 6 and all(v == sum(3 ** e for e in t) == sum(2 ** e for e in b) and sum(e & 1 for e in t) == 1 for v, t, b in J['box'])
row(3, 'two-bit and eight-bit weight-3 families (582, 583)', [r'K72-V-582', r'K72-V-583'])
row(3, 'six-bit weight 3 (22 values) and seven-bit weight 3 (57 census values, a = 0 branch closed)', [r'K61-F2', r'K74-SEVEN-1', r'K74-SEVEN-2', r'K71-F-550a'])
row(3, 'NEW: three-bit weight 4 with one odd trit exponent, all of N^7: exactly 6 solutions', [r'K75-632-2', r'K75-632-3', r'K74-W4-1', r'K74-W4-2'], live=ok3,
    note='live: 6, 6, 14, 22, 38, 262 re-summed on both sides')
print('\n4. Rung 3a')
L = json.load(open(A('paperclose632', 'raw', 'E1_lattice632.json'))); kap = max(L['pieces_r0_8'].values())
row(4, 'one carry machine for every even moment (621)', [r'K74-V-621', r'K74-G-621'])
row(4, 'rate 0.8927645 per trit for every primitive h (545)', [r'K71-F-545'])
row(4, 'NEW: lattice decay kappa(d) <= 0.750337 for every d >= 10 (every piece m >= 2)', [r'K75-632-1'], live=abs(kap - 0.750337) < 5e-7, note=f'live: max over the 9 pieces = {kap:.6f}')
print('\n5. {2,3}-units, the 3/2 half tube, eight-term reach, cycles')
row(5, 'unit dips: w_min(2^69) = 11 -> 10 at 70, w_min(2^71) = 11 -> 72, no third dip at 74..76', [r'K71-F-547', r'K72-UNIT-1', r'K72-UNIT-2', r'K73-UNIT-1', r'K73-UNIT-2'])
row(5, 'half tube: H_max(25) = 279 over all 557,408,600,212 weight-25 integers', [r'K74-K25-1', r'K74-K25-2'])
row(5, 'signed reach: r = 7 and r = 8 rows, every residue mod 65537 reached', [r'K72-V-584', r'K74-REACH-1', r'K74-REACH-2'])
row(5, 'no primitive cycle of 3x+1 or 5x+1 with L <= 64', [r'K72-COV-3', r'K74-V-624', r'K74-G-624'])
print('\n6. The seam: exact laws of the free/forced boundary')
K6 = {}
for ln in open(A('capstone5b_631', 'raw', 'kstep_c6.txt')):
    p = ln.split(); K6[(int(p[1]), int(p[3]))] = (int(p[7]), int(p[12]))
M, m = K6[(0, 6)]; lM = (math.log(M) - 18 * math.log(49)) / 6; lm = (math.log(m) - 18 * math.log(49)) / 6
th = (lM - lm) / (3 * math.log(49 / 16) + lM)
row(6, 'input-octal bijection, 2/9-arc circle law, 1/7 block-jump law (554, 555, 561)', [r'K72-V-554', r'K72-V-555', r'K72-V-561'])
row(6, 'bit-desert equivalence and the bi-base 9 <-> 8 automaton (562, 563)', [r'K72-V-562', r'K72-V-563'])
row(6, 'proportional tail, two-copy weld (601)', [r'K74-V-601', r'K74-G-601'])
row(6, 'NEW: theta*_6 = 0.49341 and No-Go Wall #9 (631)', [r'K75-631-.*', r'K75-V-631', r'K75-G-631'], live=round(th, 5) == 0.49341, note=f'live: theta*_6 = {th:.5f} from the stored numerators')
AFTER = stat_all()
changed = [p for p in BEFORE if AFTER.get(p) != BEFORE[p]]; added = [p for p in AFTER if p not in BEFORE]
wall = time.time() - W0
print(f'\n7. archive untouched: {len(BEFORE)} files, {len(changed)} changed, {len(added)} added (size + modification time)')
fast = wall < 30
ok = ALL[0] and not changed and not added and fast and ref.returncode == 0 and flt.returncode == 0
print(f'\nSHOWCASE: {sum(r[2] for r in ROWS)}/{len(ROWS)} headlines GREEN, referee {summary[-1].split(": ")[1] if summary else "?"}, faults {fsum[-1].split(": ")[1] if fsum else "?"}, '
      f'{len(changed) + len(added)} archive changes, {wall:.1f} s (< 30 s: {fast})  ->  {"ALL PASS" if ok else "NOT PASSED"}')
sys.exit(0 if ok else 1)
