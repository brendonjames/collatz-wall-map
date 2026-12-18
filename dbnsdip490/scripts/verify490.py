"""Build 490 verifier: re-sum every witness in exact Python integers, re-read every refutation line,
re-run the gap checker's summary, and run lethal controls.  usage: python3 -I -B scripts/verify490.py"""
import os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''))
TERM = re.compile(r'2\^(\d+)\*3\^(\d+)')
def witnesses(path):
    out = []
    for line in open(path):
        if ' WITNESS ' in line:
            n, k = map(int, re.match(r'n (\d+) k (\d+)', line).groups())
            terms = [(int(a), int(b)) for a, b in TERM.findall(line.split('terms', 1)[1])]
            out.append((n, k, terms))
    return out
def status(path):
    st = {}
    for line in open(path):
        m = re.match(r'n (\d+) k (\d+) (REFUTED|CAPPED|WITNESS)', line)
        if m: st[(int(m[1]), int(m[2]))] = m[3]
    return st
def wsum(terms): return 1 + sum((1 << a) * 3 ** b for a, b in terms)
files = [f for f in sorted(os.listdir(RAW)) if f.startswith('E') and f.endswith('.txt') and 'look' not in f]
allw = []
for f in files: allw += [(f,) + w for w in witnesses(os.path.join(RAW, f))]
bad = [(f, n, k) for f, n, k, t in allw if not (len(t) <= k and wsum(t) == 2 ** n)]
chk('every witness re-sums to 2^n in big integers with at most k units', allw and not bad, f'{len(allw)} witnesses, bad {bad}')
# table: w_min bounds per n from the scan files
lo, hi = {}, {}
for f in files:
    st = status(os.path.join(RAW, f))
    for (n, k), s in st.items():
        if s == 'REFUTED': lo[n] = max(lo.get(n, 0), k + 2)          # k units refuted (and all fewer, by the run order) -> w >= k+2
        if s == 'WITNESS': hi[n] = min(hi.get(n, 99), k + 1)
for f, n, k, t in allw: hi[n] = min(hi.get(n, 99), len(t) + 1)
tab = {n: (lo.get(n), hi.get(n)) for n in sorted(set(lo) | set(hi))}
open(os.path.join(RAW, 'table490.txt'), 'w').write('\n'.join(f'n {n} w_min in [{a}, {b}]' for n, (a, b) in tab.items()) + '\n')
chk('regression: engine reproduces w(53)=9, w(62)=9 bounds, w(64)<=10', tab.get(53) == (9, 9) and tab.get(62) == (9, 9) and tab.get(64, (0, 99))[1] == 10, str({n: tab.get(n) for n in (53, 62, 64)}))
scan = {n: tab.get(n) for n in range(65, 85)}
chk('scan covers every n = 65..84 with a lower and an upper bound', all(v and v[0] and v[1] for v in scan.values()), str(scan))
chk('super-dip hunt: no 8-unit (w = 9) witness turned up for any n = 65..84 inside its cap (a hunt, not a refutation)', all(status(os.path.join(RAW, f)).get((n, 8)) != 'WITNESS' for f in files for n in range(65, 85)))
# lethal controls
t = allw[-1][3]; n = allw[-1][1]
chk('lethal: a witness with one exponent nudged no longer sums to 2^n', wsum([(t[0][0] + 1, t[0][1])] + t[1:]) != 2 ** n)
chk('lethal: dropping a term breaks the sum', wsum(t[1:]) != 2 ** n)
g = open(os.path.join(RAW, 'P0_gapcheck.txt')).read()
m = re.search(r'TOTAL (\d+) .*?, (\d+) failures', g); mm = re.search(r'wrong formula.*?: (\d+) mismatches', g)
chk('P0 numeric companion: largest gap formula, 0 failures on > 10,000 cases', m and int(m[1]) > 10000 and int(m[2]) == 0, m[0] if m else '')
chk('P0 lethal control: the off-by-one largest-gap formula fails', mm and int(mm[1]) > 0, mm[0] if mm else '')
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify490: {p}/{len(res)} PASS\n')
print(f'verify490: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
