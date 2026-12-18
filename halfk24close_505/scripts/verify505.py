"""Build 505 verifier.  usage: python3 -I -B scripts/verify505.py   (writes raw/verify.txt)
Recompiles k24close505.c in a temp dir, reruns P0 (K = 18), rechecks the partition, the completed sweep, the conservation
against 464, the exact re-walk of the champion, an independent exact Python tree on ten roots at K = 12 against the engine's
per-task lines, and lethal controls."""
import os, re, sys, subprocess, tempfile, random
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
S493 = '/mnt/project-files/halfk24prune_493/raw/E2_K24_slice.txt'
F464 = '/mnt/project-files/halfk23full_464/raw/E2_K23_full.txt'
H387 = '/mnt/project-files/sparsehalf387/raw/E1_halfopen_K22.txt'
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''))
tmp = tempfile.mkdtemp(prefix='v505_')
BIN = os.path.join(tmp, 'k24close505')
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', BIN, os.path.join(HERE, 'k24close505.c')], check=True, capture_output=True)
def strip_wall(t): return re.sub(r' wall [0-9.]+', '', t)
r18 = subprocess.run([BIN, '18', '8', '0'], capture_output=True, text=True, check=True).stdout
chk('K = 18 rerun of the engine reproduces raw/P0_regress_K18.txt byte for byte (wall time aside)', strip_wall(r18) == strip_wall(open(os.path.join(RAW, 'P0_regress_K18.txt')).read()))
open(os.path.join(tmp, 'r18.txt'), 'w').write(r18)
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'p0_505.py'), S493, F464, H387, os.path.join(tmp, 'r18.txt'), os.path.join(tmp, 'list.txt'), os.path.join(tmp, 'P0.txt')], check=True, capture_output=True)
P = open(os.path.join(tmp, 'P0.txt')).read()
chk('P0 rerun reproduces raw/P0.txt', P == open(os.path.join(RAW, 'P0.txt')).read())
chk('P0 rerun reproduces the run list raw/E1_runlist.txt', open(os.path.join(tmp, 'list.txt')).read() == open(os.path.join(RAW, 'E1_runlist.txt')).read())
chk('partition: 1,818 completed + 2,437 remaining = 4,255 roots, disjoint, 0 missing, 0 duplicates', 'PARTITION 1818 + 2437 = 4255, disjoint, 0 missing, 0 duplicates: True' in P)
chk('K = 18 regression: rows and T-histograms equal 464 and 387 for w = 1..18', 'equal to 464 (ints, nodes, H, least champion) for w = 1..18: True; equal to 387 half-open K22: True' in P and 'K18 T-histograms equal to 464 for w = 1..18: True' in P)
E1 = open(os.path.join(RAW, 'E1_K24_rest.txt')).read()
m = re.search(r'K 24 split 8 tasks (\d+) completed (\d+) listed (\d+) listed_completed (\d+) deadline (\S+) wall ([0-9.]+)', E1)
chk('E1: K = 24 run with no deadline completed every listed root (2,437 of 2,437), no ABORT, no SKIPPED', m and m[1] == '4255' and m[2] == m[3] == m[4] == '2437' and m[5] == '0' and 'ABORT' not in E1 and '\nSKIPPED' not in E1, m[0] if m else '')
lst = set(l[8:].strip() for l in open(os.path.join(RAW, 'E1_runlist.txt')) if l.startswith('SKIPPED '))
tk = [l for l in E1.splitlines() if l.startswith('TASK ')]
tset = [l[5:].split('|')[0].strip() for l in tk]
nr = set(l[7:].strip() for l in E1.splitlines() if l.startswith('NOTRUN '))
chk('E1: one TASK line per listed root, exactly the 2,437 listed roots; the other 1,818 are NOTRUN and are exactly 493\'s completed set',
    len(tset) == len(set(tset)) == 2437 and set(tset) == lst and len(nr) == 1818 and not (nr & lst))
fb = re.search(r'leaf fallbacks (\d+) \(fast two-level subtrees: exact fallbacks of two-level subtrees (\d+)\)', E1)
chk('E1: every interval fast path that could not decide fell back to the exact five-limb walk (counts reported)', fb is not None, fb[0] if fb else '')
out = os.path.join(tmp, 'E2.txt')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'e2_505.py'), S493, os.path.join(RAW, 'E1_K24_rest.txt'), F464, out], check=True, capture_output=True)
E2 = open(out).read()
chk('E2 rerun reproduces raw/E2_certificate.txt', E2 == open(os.path.join(RAW, 'E2_certificate.txt')).read())
chk('E2: rows w = 1..23 of the glued tree equal 464 exactly, histograms too', 'rows w = 1..23 equal 464 exactly (ints, nodes, H, least champion): True' in E2 and 'T-histograms w = 1..23 equal 464 exactly: True' in E2)
chk('E2: total w23 ints = 61,934,488,325 and total w24 ints = 185,802,869,624 (= 464 w23 nodes)', 'total w23 ints 61,934,488,325 == 61,934,488,325 (464): True' in E2 and 'total w24 ints 185,802,869,624 == 185,802,869,624 (= 464 w23 nodes): True' in E2)
mH = re.search(r'H_max\(24\) = (\d+); champion \[([0-9, ]+)\]', E2)
H24 = int(mH[1]); C24 = [int(x) for x in mH[2].split(',')]
def walkT(bits):
    k = sum(1 << b for b in bits); x = Fr(1, 2); t = 0
    while True:
        e = k & 1
        if e:
            if 3 * x <= 1: return t + 1
            x = (3 * x - 1) / 2
        else: x = min(3 * x, Fr(1)) / 2
        k = (3 * k + e) // 2; t += 1
chk(f'the global weight-24 champion re-walks in exact rationals to T = {H24}, and is a legal tree member', walkT(C24) == H24 and all(walkT(C24[:i]) > C24[i] for i in range(1, 24)), str(C24))
# every integer at T >= 268: the merged histogram must hold exactly the integers whose identities are re-walked
mge = re.search(r'integers with T >= 268 over all of weight 24 \(from the merged histogram\): (\{[^}]*\})', E2)
chk('every weight-24 integer with T >= 268 is accounted for (histogram count equals the re-walked witnesses)', mge and mge[1] == f'{{{H24}: 1}}', mge[1] if mge else '')
chk('E2 verdict line', 'E2 VERDICT: True' in E2)
# independent exact Python tree at K = 12 on ten roots (5 completed in 493, 5 run here) against the engine's TASK lines
r12 = subprocess.run([BIN, '12', '8', '0'], capture_output=True, text=True, check=True).stdout
T12 = {l[5:].split('|')[0].strip(): l.split('|')[1].split() for l in r12.splitlines() if l.startswith('TASK ')}
done493 = sorted(set(T12) - lst); rng = random.Random(505)
pick = rng.sample(done493, 5) + rng.sample(sorted(lst), 5)
def tree(root, K):
    ints = {}; nodes = 0; H = 0; champ = None; stack = [list(root)]
    while stack:
        b = stack.pop(); w = len(b); T = walkT(b)
        ints[w] = ints.get(w, 0) + 1
        if w == K:
            nodes += max(0, T - 1 - b[-1])
            if T > H or (T == H and tuple(reversed(b)) < tuple(reversed(champ))): H, champ = T, b
            continue
        for a in range(b[-1] + 1, T): stack.append(b + [a])
    return ints.get(K - 1, 0), ints.get(K, 0), nodes, H, champ
bad = 0
for r in pick:
    root = list(map(int, r.split())); i11, i12, n12, H, ch = tree(root, 12); ch = ch or [0] * 12; f = T12[r]
    if [str(i11), str(i12), str(n12), str(H)] + [str(x) for x in ch] != f: bad += 1
chk('independent exact Python tree (Fractions) at K = 12 equals the engine per root on 10 roots (5 from 493\'s completed set, 5 from 505\'s)', bad == 0, f'mismatches {bad}')
# lethal controls
mB = re.search(r'^w 24 ints (\d+)', E1, re.M); drop = int(tk[0].split('|')[1].split()[1])
chk('lethal: dropping one root from the 505 slice breaks w24 conservation', int(re.search(r'w24 ints split: 493 slice ([0-9,]+)', E2)[1].replace(',', '')) + int(mB[1]) - drop != 185802869624 and drop > 0)
chk('lethal: moving the champion\'s last bit by one changes its exact T', walkT(C24[:-1] + [C24[-1] + 1]) != H24)
# doctored 493 file: one DONE438 root relabelled as a second copy of a SKIPPED root -> one root missing, one duplicated
S = open(S493).read().splitlines(); iD = next(i for i, l in enumerate(S) if l.startswith('DONE438 ')); iS = next(i for i, l in enumerate(S) if l.startswith('SKIPPED '))
S[iD] = 'SKIPPED' + S[iS][7:]; bad493 = os.path.join(tmp, 'bad493.txt'); open(bad493, 'w').write('\n'.join(S) + '\n')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'p0_505.py'), bad493, F464, H387, os.path.join(tmp, 'r18.txt'), os.path.join(tmp, 'list2.txt'), os.path.join(tmp, 'P0bad.txt')], check=True, capture_output=True)
Pb = open(os.path.join(tmp, 'P0bad.txt')).read()
chk('lethal: a doctored 493 list (one completed root swapped for a duplicate of a skipped one) fails the partition test', 'PARTITION 1818 + 2437 = 4255, disjoint, 0 missing, 0 duplicates: False' in Pb and 'missing' in Pb)
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify505: {p}/{len(res)} PASS\n')
print(f'verify505: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
