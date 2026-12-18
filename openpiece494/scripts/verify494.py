"""Build 494 verifier.  usage: python3 -I -B scripts/verify494.py"""
import os, re, sys, subprocess, tempfile
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T465 = '/mnt/project-files/resabovehalf_465/scripts'
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''))
tmp = tempfile.mkdtemp(prefix='v494_')
def run(*args):
    out = os.path.join(tmp, 'o.txt')
    subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, args[0])] + [str(a) for a in args[1:4]] + [out] + [str(a) for a in args[4:]], check=True, capture_output=True)
    return open(out).read()
def fk(txt): return [int(v) for _, v in re.findall(r'(\d+):(\d+)', txt.split('first returns f(k):')[1].split('\n')[0])]
def cert(f, q): return sum(F(v) * F(2, q) ** (k + 1) for k, v in enumerate(f))
# 1. certificates from the raw files, recomputed exactly
for name, q in (('E1_renew_5_4.txt', 4), ('E1_renew_7_4.txt', 4), ('E1_renew_9_8_l16.txt', 8)):
    f = fk(open(os.path.join(RAW, name)).read()); c = cert(f, q)
    chk(f'{name}: exact certificate sum f(k) (2/q)^k > 1', c > 1, f'{c} = {float(c):.6f}')
# 2. reruns: 5/4 and 7/4 in full, 9/8 to K = 10 (the prefix of the K = 13 run)
chk('rerun 5/4 (l = 1/2, K = 14) reproduces the raw file', run('renew494.py', 5, 4, 14).split('\n')[1:] == open(os.path.join(RAW, 'E1_renew_5_4.txt')).read().split('\n')[1:])
chk('rerun 7/4 (l = 1/2, K = 10) reproduces the raw file', run('renew494.py', 7, 4, 10).split('\n')[1:] == open(os.path.join(RAW, 'E1_renew_7_4.txt')).read().split('\n')[1:])
f10 = fk(run('renew494.py', 9, 8, 10, 1, 16)); f13 = fk(open(os.path.join(RAW, 'E1_renew_9_8_l16.txt')).read())
chk('rerun 9/8 (l = 1/16) to K = 10 matches the first 10 first-return counts of the K = 13 run', f10 == f13[:10], str(f10))
# 3. the relabelling lemma: from [d, d + l) every d gives the same counts of surviving words (depth 6)
def counts_from(p, q, d, ln, ld, n):
    S0 = 2 * ld; out = [0] * (n + 1)
    def dfs(pc, Sc, t):
        out[t] += 1
        if t == n: return
        S2 = q * Sc; h = S2 // 2
        for e in range(q):
            nx = []
            for a, b in pc:
                A, B = p * a - e * Sc, p * b - e * Sc; dd = A // S2
                while dd * S2 < B:
                    lo = max(A, dd * S2); hi = min(B, dd * S2 + h)
                    if lo < hi: nx.append((lo, hi))
                    dd += 1
            if nx: dfs(nx, S2, t + 1)
    dfs([(d * S0, d * S0 + S0 * ln // ld)], S0, 0); return out
base = counts_from(9, 8, 0, 1, 16, 6)
chk('relabelling lemma (9/8, l = 1/16): starts [d, d + 1/16), d = 0..9, give identical word counts to depth 6', all(counts_from(9, 8, d, 1, 16, 6) == base for d in range(10)), str(base))
b54 = counts_from(5, 4, 0, 1, 2, 9)
chk('relabelling lemma (5/4, full cell): d = 0..9 identical to depth 9', all(counts_from(5, 4, d, 1, 2, 9) == b54 for d in range(10)))
# 4. one piece per word for p = q + 1; exact total length identity; open counts against 465's engine
for name, mx in (('E1_pieces_5_4.txt', 1), ('E1_pieces_9_8.txt', 1)):
    rows = [l.split() for l in open(os.path.join(RAW, name)) if re.match(r'\s*\d+\s', l)]
    chk(f'{name}: max pieces per word = {mx} at every depth, total length = (p/2)^n / 2 exactly', all(int(r[4]) == mx and r[6] == 'True' for r in rows), f'{len(rows)} depths')
rows74 = [l.split() for l in open(os.path.join(RAW, 'E1_pieces_7_4.txt')) if re.match(r'\s*\d+\s', l)]
chk('lethal: 7/4 (p > q + 1) does split words into several pieces (max 6), so the one-piece lemma needs p = q + 1', max(int(r[4]) for r in rows74) > 1)
code = ("import sys; sys.dont_write_bytecode = True; sys.path.insert(0, %r); import tube465; from fractions import Fraction as F; "
        "print(tube465.counts(5, 4, F(1, 2), False, 9)[0]); print(tube465.counts(9, 8, F(1, 2), False, 6)[0])") % T465
o = subprocess.run([sys.executable, '-I', '-B', '-c', code], capture_output=True, text=True, check=True).stdout.split('\n')
mine54 = [int(r[1]) for r in [l.split() for l in open(os.path.join(RAW, 'E1_pieces_5_4.txt')) if re.match(r'\s*\d+\s', l)]][:10]
mine98 = [int(r[1]) for r in [l.split() for l in open(os.path.join(RAW, 'E1_pieces_9_8.txt')) if re.match(r'\s*\d+\s', l)]][:7]
chk('open counts equal 465\'s independent class counter (5/4 to n = 9, 9/8 to n = 6)', str(mine54) == o[0] and str(mine98) == o[1], f'{o[0]} | {o[1]}')
E2 = open(os.path.join(RAW, 'E2_pieces_3_2_w5_9.txt')).read()
chk('E2: 3/2 at w = 5/9 reproduces 465\'s S_open(30) = 8,972,477', re.search(r'\n30\s+8972477\s', E2))
chk('E2: at most 3 pieces per word to n = 30; piece mix settles at 1.3437 per word', all(int(l.split()[4]) <= 3 for l in E2.split('\n') if re.match(r'\s*\d+\s', l)) and ' 1.3437 ' in E2.split('\n')[-2])
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify494: {p}/{len(res)} PASS\n')
print(f'verify494: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
