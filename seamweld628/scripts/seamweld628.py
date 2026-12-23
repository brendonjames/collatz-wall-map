"""Build 628: seamweld628.py, one self-contained exact-arithmetic auditor for Builds 592..627 (592's auditor covered 552..591).
Every check is fresh code: Python int / Fraction only, the archive is read and never written.  Sections:
  1. tau ladder witnesses (602, 627): coin-rule digits re-derived, weight, free run, fresh big integers
  2. weight-54 chain 549 -> 577 -> 578 -> 610 -> 615 -> 626: one contiguous checkpoint, every clear at 54, the running total
  3. seven-bit weight 3 (611..614): the 57-solution census re-summed, stage split, the E/F positive controls
  4. K = 25 half-tube (536, 587, 599, 616, 617, 618): one cover of the 4,255 roots, exact weight-25 total, the maximum
  5. negative mirror decade 17 (619): slice histograms sum to the cell counts
  6. w_min(2^n) (586, 598, 620): ledgers cover every first term once, witnesses re-sum
  7. rung 3a pieces (600, 622): kappa assembled from the stored caps
  8. eight-term reach (623): polynomials against stored counts, mirror law, a fresh brute force at n = 8
  9. cycles (589, 624): every slice line parsed, no primitive cycle, the 13/17 control
 10. three-bit weight 4 (580, 625): census re-summed, mod 8 pin, the 580 regression
 11. ledger: every build 592..627 has a verify.txt with 0 FAIL, and 601..627 an exitgate with GATE PASS
usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B seamweld628.py [OUT.txt]"""
import os, sys, re, json, math, itertools
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
P = lambda *a: os.path.join(ROOT, *a)
def txt(*a): return open(P(*a)).read() if os.path.exists(P(*a)) else ''
L_ = []; NP = [0, 0]; SEC = {}; cur = ['']
def sec(name): cur[0] = name; L_.append(f'== {name}'); print(L_[-1], flush=True); SEC[name] = [0, 0]
def chk(name, ok):
    ok = bool(ok); NP[0 if ok else 1] += 1; SEC[cur[0]][0 if ok else 1] += 1
    s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
def jl(*a): return [json.loads(l) for l in txt(*a).splitlines() if l.strip()]

# ================= 1. tau witnesses
sec('1. tau ladder witnesses (602, 627)')
def coin_witness(line, m, K):
    mw = re.match(rf'm {m} K {K} want SAT found yes .* weight {K} digits ([\d ]+)$', line.strip())
    if not mw: return False
    dg = list(map(int, mw.group(1).split())); z = 0; ok = len(dg) == m and sum(bin(t).count('1') for t in dg) == K
    for d, t in enumerate(dg):
        c = (3 - z) % 4; ok &= t in (c, c + 4); zz = z + t * 9 ** d; z = (9 * zz + 5) // 8 if zz % 8 == 3 else (9 * zz + 9) // 8
    T = sum(t * 8 ** d for d, t in enumerate(dg)); k = 0
    while k < m + 10 and T % 4 == 3: T = (9 * T + 5) // 8 if T % 8 == 3 else (9 * T + 9) // 8; k += 1
    return ok and k >= m
WIT = {}
for b, f in (('tau90close602', 'tau_probe602.txt'), ('tau92surge627', 'tau_surge627.txt')):
    for ln in txt(b, 'raw', f).splitlines():
        m = re.match(r'm (\d+) K (\d+) want SAT found yes', ln)
        if m: WIT[(int(m.group(1)), int(m.group(2)))] = coin_witness(ln, int(m.group(1)), int(m.group(2)))
chk(f'every tau witness line in 602 and 627 re-derived here (coin rule, weight K, free run >= m, fresh big integers): {sorted(WIT)}', WIT and all(WIT.values()) and WIT.get((90, 56)) and WIT.get((91, 56)))
chk('602: the (90, 55) checkpoint is complete (262,137 cones, no witness), so tau_90 >= 56; with the witnesses tau_90 = tau_91 = 56',
    len(txt('tau90close602', 'raw', 'cones', 'cones_m90_K55.txt').splitlines()) == 262137 and 'm 90 K 55' not in ' '.join(l for l in txt('tau90close602', 'raw', 'tau_probe602.txt').splitlines() if 'found yes' in l))

# ================= 2. weight-54 chain
sec('2. weight-54 chain (549 -> 577 -> 578 -> 610 -> 615 -> 626)')
CH = [('wt54batchA_577', 'wt54_batchA.jsonl'), ('wt54batchB_578', 'wt54_batchB.jsonl'), ('wt54batchC_610', 'wt54_batchC.jsonl'), ('wt54batchD_615', 'wt54_batchD.jsonl'), ('wt54batchE_626', 'wt54_batchE.jsonl')]
rows = []
for b, f in CH: rows += [(b, r) for r in jl(b, 'raw', f)]
contig = all(rows[i + 1][1]['first'] == rows[i][1]['last'] + 1 for i in range(len(rows) - 1)) and rows[0][1]['first'] == 2400
good = all(r['stages'][-1].startswith('L108: surv 0') and all(int(t.split(':')[0]) >= 54 for t in r['stages'][-1].split('min-hist ')[1].split(' |')[0].split()) for _, r in rows if r['cleared'])
notc = [(b, r['first']) for b, r in rows if not r['cleared']]
pushed = {r['first'] for b, r in rows if not r['cleared'] and 'CLEARED' in txt(b, 'raw', f'E2_push{r["first"]}.txt').strip().split('\n')[-1]}
openb = [f0 for _, f0 in notc if f0 not in pushed]
ncert = 2400 + 150 + sum(r['last'] - r['first'] + 1 for _, r in rows if r['cleared'] or r['first'] in pushed)
chk(f'one contiguous checkpoint from sorted parent 2,400 (549 ends at 2,399) to {rows[-1][1]["last"]:,}: {len(rows)} batches, each clear at L = 108 with min-hist >= 54; not clear at 108: {notc}, cleared by deeper pushes: {sorted(pushed)}, OPEN: {openb}',
    contig and good)
chk(f'running total: 2,400 (549) + 150 (parents 20,000..20,149) + the chain = {ncert:,} of 30,465 parent cells with wt3(2^n) >= 54', ncert >= 10600)

# ================= 3. seven-bit weight 3
sec('3. seven-bit weight 3 (611..614)')
S = json.loads(txt('sevenbitDE_613', 'raw', 'E1_trits_c1000.json'))['solutions']
ok = all(1 + sum(2 ** b for b in s['bits']) == s['N'] == 3 ** s['a'] + 3 ** s['b'] + 3 ** s['c'] and len(s['bits']) == 6 for s in S)
st = {}
for s in S:
    if s['a'] >= 1: st[s['stage']] = st.get(s['stage'], 0) + 1
chk(f'the census: {len(S)} solutions of 1 + six powers of 2 = three powers of 3 with c <= 1000, each re-summed exactly; with a >= 1 by stage: {st}', ok and len(S) == 57 and st.get('E') == 3 and st.get('F') == 11)
K = jl('sevenbitFclose_614', 'raw', 'known_EF.jsonl')
chk(f'614 positive control: {len(K)} slice records, every genuine E/F solution alive, 0 other states alive', len(K) == 14 and all(r['own_alive'] and r['others_alive'] == 0 for r in K))
nC = sum(1 for _ in jl('sevenbitC1_611', 'raw', 'stageC.jsonl')) + sum(1 for _ in jl('sevenbitC2_612', 'raw', 'stageC.jsonl'))
chk(f'stage C slices recorded dead across 611 + 612: {nC} (of 136); stage D: {len(jl("sevenbitDE_613", "raw", "stageD.jsonl"))} (of 680)', nC >= 27)

# ================= 4. K = 25 half-tube
sec('4. K = 25 half-tube (536, 587, 599, 616, 617, 618)')
def tasks(path):
    d = {}
    for l in txt(*path).splitlines():
        if l.startswith('TASK'):
            a, b = l[5:].split('|'); x = b.split(); d[a.strip()] = (list(map(int, x[:4])), list(map(int, x[4:])))
    return d
SRC = [('halfk25stem_536', 'raw', 'E2_K25_stem.txt'), ('halfk25stem_536', 'raw', 'E2_K25_champroot.txt'), ('halftubeK25_587', 'raw', 'E1_K25_slice2.txt'),
       ('tau90halftube599', 'raw', 'E2_K25_resume.txt'), ('halftubeK25_A_616', 'raw', 'E2_K25_616.txt'), ('halftubeK25_B_617', 'raw', 'E2_K25_617.txt'), ('halftubeK25_close618', 'raw', 'E2_K25_618.txt')]
ALL = {}; dup = 0
for s_ in SRC:
    for k, v in tasks(s_).items(): dup += k in ALL; ALL[k] = v
U = set(tasks(SRC[0])) | set(tasks(SRC[1])) | {l[8:].strip() for l in txt('halftubeK25_587', 'raw', 'R0_runlist_rest.txt').splitlines() if l.startswith('SKIPPED')}
tot = sum(v[0][1] for v in ALL.values()); hm = max(v[0][3] for v in ALL.values())
champ = max(ALL.values(), key=lambda v: v[0][3])[1]
chk(f'cover: {len(ALL)} distinct roots dug, 0 duplicates, inside the 4,255-root universe; weight-25 total {tot:,} = {float(F(tot, 557408600212)) * 100:.4f}% of 557,408,600,212; max H {hm}' + (' -- CLOSED' if set(ALL) == U else ''),
    dup == 0 and len(U) == 4255 and set(ALL) <= U and hm == 279 and (set(ALL) != U or tot == 557408600212))
chk(f'the H = 279 champion has 25 bits and starts with its root: {champ[:8]}', len(champ) == 25 and champ == sorted(champ))

# ================= 5. mirror decade 17
sec('5. negative mirror decade 17 (619)')
bl = re.findall(r'^NEG range (\d+) (\d+) closed 0 fresh \d+ Tmax (\d+) overflow (\d+) nodes \d+\nhist ([\d ]+)\nchampion (\d+)', txt('mirror17_619', 'raw', 'E3_neg_d17.txt'), re.M)
okm = all(sum(map(int, h.split())) == int(hi) - int(lo) + 1 and int(ov) == 0 and len(h.split()) - 1 == int(tm) for lo, hi, tm, ov, h, ch in bl)
chk(f'{len(bl)} of 9 slices of decade 17: every histogram sums to its cell count, 0 overflow, Tmax = top entry; record {max((int(t) for _, _, t, _, _, _ in bl), default=0)}', bl and okm)

# ================= 6. w_min
sec('6. w_min(2^n) (586, 598, 620)')
def units(n):
    N = 2 ** n - 1; out = []; a = 1
    while a <= N:
        b = a
        while b <= N: out.append(b); b *= 3
        a *= 2
    return sorted(out)
def ledger_cover(led, n, k):
    U_ = units(n); N = 2 ** n - 1; lo = next(i for i, u in enumerate(U_) if k * u >= N)
    seen = [int(m.group(1)) for m in re.finditer(rf'^TASK {n} {k} (\d+) \d+$', led, re.M)]
    return len(seen) == len(set(seen)) and set(seen) == set(range(lo, len(U_))), len(seen), len(U_) - lo
res = {}
for n in (74, 75, 76): res[(n, 9)] = ledger_cover(txt('unitdip76_598', 'raw', f'ledger_n{n}.txt'), n, 9)[0]
chk(f'598: nine-unit ledgers at n = 74, 75, 76 cover every first term exactly once: {res}', all(res.values()))
w620 = txt('unitdip78_620', 'raw', 'run_n78.txt') + txt('unitdip78_620', 'raw', 'run_n77.txt')
wl = [(int(n_), [(int(a), int(b)) for a, b in re.findall(r'2\^(\d+)\*3\^(\d+)', t)]) for n_, t in re.findall(r'^n (\d+) k \d+ WITNESS .*?terms (.*?) count', w620, re.M)]
chk(f'620: every witness line re-sums exactly (1 + units = 2^n): {[(n_, len(t) + 1) for n_, t in wl]}', all(1 + sum(2 ** a * 3 ** b for a, b in t) == 2 ** n_ for n_, t in wl))

# ================= 7. rung 3a
sec('7. rung 3a pieces (600, 622)')
J = json.loads(txt('rungalattice622', 'raw', 'E1_lattice622.json')); P6 = json.loads(txt('milestone600', 'raw', 'P.json'))
cS = P6['B600']['cSm']; kap = max(J['kappa_r0_8'], max(cS[str(m)]['9'] for m in range(5, 9)))
chk(f'622: kappa(d) <= max(redone pieces {J["kappa_r0_8"]:.6f}, 600\'s m = 5..8 caps) = {kap:.6f} for every d >= 10, below 600\'s {P6["kap"]:.6f}', kap < P6['kap'] and kap == cS['5']['9'] and J['kappa_r0_8'] < 0.76)

# ================= 8. eight-term reach
sec('8. eight-term reach (623)')
R8 = json.loads(txt('nafreach8_623', 'raw', 'E1_reach8.json')); rows8 = [str(o) for o in range(9)] + ['any', 'mod3']
okp = all(1 + F(sum(c * n ** e for e, c in enumerate(R8[k]['num'])), R8[k]['den']) == R8[k]['vals'][str(n)] for k in rows8 for n in range(R8[k]['n0'], 41, 2))
chk('every r = 8 polynomial equals its stored counts at every even n from its start to 40, and o <-> 8 - o share a polynomial', okp and all(R8[str(o)]['num'] == R8[str(8 - o)]['num'] for o in range(9)))
Fm = 257; reach = {o: set() for o in range(9)}; pw = [pow(2, x, Fm) for x in range(16)]
for ms in itertools.combinations_with_replacement(range(16), 8): reach[sum((x % 8) & 1 for x in ms)].add(sum(pw[x] for x in ms) % Fm)
chk('fresh brute force at n = 8 (every multiset of 8 exponents mod 16): all nine single-parity counts and the any-row equal the stored values', all(len(reach[o]) == R8[str(o)]['vals']['8'] for o in range(9)) and len(set().union(*reach.values())) == R8['any']['vals']['8'])

# ================= 9. cycles
sec('9. cycles (589, 624)')
cl = [l for l in (txt('cyclesL64_589', 'raw', 'E2_cycles_L61_63.txt') + txt('cyclesL66_624', 'raw', 'E2_cycles_L63_64.txt')).splitlines() if l.startswith('m=')]
sl = {tuple(map(int, re.match(r'm=(\d+) L=(\d+) U=(\d+)', l).groups())): int(re.search(r'primitive \(period L\): (\d+)', l).group(1)) for l in cl}
chk(f'{len(sl)} cycle slices at L = 61..64 parsed; primitive cycles found: {sum(sl.values())}; (5, 63, 28) present: {(5, 63, 28) in sl}', sl and sum(sl.values()) == 0)
c13 = [l for l in cl if l.startswith('m=5 L=63 U=27')]
chk('the free control: (5x+1, 63, 27) finds exactly the 13 and 17 cycles wound nine times', c13 and 'cycles [(13, 7), (17, 7)]' in c13[0])

# ================= 10. three-bit weight 4
sec('10. three-bit weight 4 (580, 625)')
C = json.loads(txt('threebitw4all625', 'raw', 'E1_census625.json'))
okc = all(int(v) == sum(3 ** x for x in q) == sum(2 ** e for e in r) and sum(x & 1 for x in q) == int(o) for o, Ls in C['sols'].items() for v, q, r in Ls)
chk(f'625 census re-summed exactly: {dict((o, len(Ls)) for o, Ls in C["sols"].items())}; every o != 2 solution has smallest 2-exponent <= 2 (mod 8 pin)', okc and all(r[0] <= 2 for o in '0134' for v, q, r in C['sols'][o]))
A580 = {(tuple(sorted(s[:4])), tuple(s[4:])) for s in json.loads(txt('threebitw4_580', 'raw', 'E1_stageB_K14.json'))['solutions']}
chk('580 regression: its 22 ordered solutions are exactly the 15 one-odd o = 2 census multisets', A580 == {(tuple(q), tuple(r)) for v, q, r in C['sols']['2'] if sum(e & 1 for e in r) == 1})

# ================= 11. ledger
sec('11. ledger 592..627')
names = {}
for d in os.listdir(ROOT):
    m = re.search(r'(\d{3})$', d)
    if m and 592 <= int(m.group(1)) <= 627 and os.path.isdir(P(d)): names[int(m.group(1))] = d
bad = []
for n in range(592, 628):
    d = names.get(n); v = txt(d, 'raw', 'verify.txt') if d else ''
    last = v.strip().split('\n')[-1] if v.strip() else ''
    if not re.search(r'\b\d+ PASS, 0 FAIL\s*$', last): bad.append((n, 'verify'))
    if n >= 601 and not re.search(r'^GATE PASS$', txt(d, 'raw', 'exitgate.txt') if d else '', re.M): bad.append((n, 'gate'))
chk(f'all builds 592..627 present with verify.txt at 0 FAIL, and 601..627 with an exit gate GATE PASS (problems: {bad})', not bad and len(names) == 36)
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
L_.append('by section: ' + '; '.join(f'{k.split(".")[0]}: {v[0]}/{v[0] + v[1]}' for k, v in SEC.items())); print(L_[-1])
if len(sys.argv) > 1: open(sys.argv[1], 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
