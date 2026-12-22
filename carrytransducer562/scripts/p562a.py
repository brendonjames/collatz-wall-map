# Build 562 Stage A: the referee's lock statements, the bit-desert equivalence (no eternal positive free run  <=>  tau_d* -> infinity),
# the exact finite prefix tree of low-weight starts (the "bit desert"), its D_max(r) table, and the coarse horizon from the ceiling table.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B carrytransducer562/scripts/p562a.py [R]
# R = deepest tree level (popcount 2 + R); default 24. Writes raw/A.txt, raw/A.json.
import os, sys, json, random, time, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
R = int(sys.argv[1]) if len(sys.argv) > 1 else 24
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def fr(y, m='B32', cap=10**5):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
pop = lambda n: bin(n).count('1')
# ---------------- A0 the referee's sentences
spec = open(os.path.join(ROOT, 'key7arena521', 'KEY7_SPEC.md')).read()
ar = open(os.path.join(ROOT, 'milestone551', 'scripts', 'key71_arena.py')).read()
row = re.search(r"\('7\.1', 4, .*?'(.*?)'\)\]", ar).group(1)
l5a = [ln for ln in spec.split('\n') if ln.startswith('| 5a |')][0]; l5b = [ln for ln in spec.split('\n') if ln.startswith('| 5b |')][0]
shell = [ln for ln in open(os.path.join(ROOT, 'injectionbound514', 'build514.md')).read().split('\n') if 'uniform shell law' in ln][0]
rec('A0 the referee (milestone551/scripts/key71_arena.py, scoring rows inherited from key7arena521) states the two open half-locks as:')
rec(f'   arena row 7.1 note: "{row}"  (5a = 1/2, 5b = 1/2: workshop credit only)')
rec(f'   spec table: "{l5a.strip()}"')
rec(f'   spec table: "{l5b.strip()}"')
rec(f'   the shell-law sentence (514): "{shell.strip()}"')
rec('   Read as sentences: Lock 5a = "for every K, m_K >= 4^K up to a fixed constant factor (slope 2 for all K)", PROVED would need all K; the ladder (to K = 78) is evidence.')
rec('   Lock 5b = "the uniform shell law: the shell-drain inequality theta < theta* = 4 gamma with gamma_tail >= theta/4 at EVERY depth d"; finite-depth certificates (tau_m* to 86, d <= 36 data) are workshop credit.')
OUT['A0'] = dict(row=row, l5a=l5a.strip(), l5b=l5b.strip(), shell=shell.strip())
# ---------------- A1 bit-desert equivalence
ok1 = all(pop(4*W - 5) == 2 + pop(W - 2) for W in range(2, 200000))
random.seed(5621); ok1 &= all(pop(4*W - 5) == 2 + pop(W - 2) for W in (random.randrange(2, 2**200) for _ in range(20000)))
rec('A1 weight identity (PROVED): T = 4 W0 - 5 = 3 + 4 (W0 - 2), and 3 = 0b11 sits below bit 2, so S_2(T) = 2 + S_2(W0 - 2) for every W0 >= 2 (no carry is possible). '
    f'checked W0 = 2..199,999 and 20,000 random W0 < 2^200: {ok1}')
ok2 = True
for K in range(1, 7):
    n = 3*K - 1; good = set(u for u in range(2**n) if fr(u) >= K)
    for u in range(2**n):
        for c in range(1, 4): ok2 &= (fr(u + c * 2**n) >= K) == (u in good)
rec('A1 cube condition (PROVED, the archive\'s F_K): freerun(T) >= K depends only on T mod 2^(3K-1), because step s reads y_s mod 8 and y_s mod 2^j is fixed by y mod 2^(j+3s). '
    f'exhaustive check K = 1..6, three lifts each: {ok2}')
rec('A1 prefix lemma (PROVED). Let T = 3 + sum_(i=1..r) 2^(a_i + 2) with a_1 < ... < a_r, T^(j) = 3 + sum_(i <= j) 2^(a_i + 2) (T^(0) = 3), and suppose freerun(T) >= d.')
rec('   T - T^(j) is divisible by 2^(a_(j+1) + 2). Put K = min(d, floor((a_(j+1) + 3)/3)); then 3K - 1 <= a_(j+1) + 2, so T^(j) = T mod 2^(3K - 1) and freerun(T^(j)) >= K.')
rec('   So for each j < r EITHER freerun(T^(j)) >= d, OR floor((a_(j+1) + 3)/3) <= freerun(T^(j)), i.e.  a_(j+1) <= 3 freerun(T^(j)) - 1.')
rec('   (The prompt\'s cap 3 F - 2 is one too tight: floor((a+3)/3) <= F  <=>  a <= 3F - 1. Example: T = 27 = 3 + 2^2 + 2^4 has a = (0, 2), T^(1) = 7 with freerun(7) = 1, and a_2 = 2 = 3*1 - 1.')
rec(f'    Also freerun(7) = 1, not 2: 7 -> 9, and 9 = 1 mod 4. With the right count the small cases read: a_1 <= 3 freerun(3) - 1 = 2; a_1 = 0 gives T^(1) = 7 (freerun 1), so a_2 <= 2. Nothing dies at level 1; the desert opens a little later.)')
# brute-force audit of the lemma on every survivor-prefix below 2^22
viol = 0; tight = 0; nchk = 0
for T in range(3, 1 << 22, 4):
    F = fr(T); a = [i - 2 for i in range(2, T.bit_length()) if T >> i & 1]
    P = 3
    for j in range(len(a)):
        Fp = fr(P)
        if Fp < F:
            nchk += 1
            if a[j] > 3*Fp - 1: viol += 1
            if a[j] == 3*Fp - 1: tight += 1
        P += 1 << (a[j] + 2)
rec(f'   audited on every T = 3 mod 4 below 2^22 and every prefix with freerun(T^(j)) < freerun(T): {nchk} prefix steps, violations {viol}, steps where the cap a = 3F - 1 is hit exactly {tight}')
OUT['A1'] = dict(weight=ok1, cube=ok2, lemma_checks=nchk, violations=viol, tight=tight)
rec('A1 THEOREM (bit-desert equivalence, PROVED). The following are equivalent for B_3,2:  (i) no positive integer free-runs for ever;  (ii) m_K -> infinity;  (iii) C(e) = max_(1 <= y < 8^e) freerun(y) < infinity for every e;  (iv) tau_d* -> infinity.')
rec('   (i)<=>(ii)<=>(iii): m_K is non-decreasing; if it is bounded by Y then some y <= Y has freerun >= K for infinitely many K, i.e. for ever; conversely an eternal y bounds every m_K. (iii) is (ii) read by shells.')
rec('   (iv) => (i): an eternal y >= 1 has y mod 8^d (nonzero, since y = 3 mod 4) free-running >= d steps (cube condition) with weight <= S_2(y), so tau_d* <= S_2(y) for all d.')
rec('   (i) => (iv): the PREFIX TREE. Level 0 is the single node 3. A node T^(j) with last bit a_j and finite F = freerun(T^(j)) has the children T^(j) + 2^(b+2), a_j < b <= 3F - 1. Under (i) every F is finite,')
rec('   so every level is FINITE (finite branching, induction). Let M(r) = max freerun over level r and D_max(r) = max_(j <= r) M(j). If S_2(T) = 2 + r and freerun(T) = F, apply the lemma with d = F: let j0 be the')
rec('   first j with freerun(T^(j)) >= F (j0 = r if none); for j < j0 the cap holds, so T^(j0) is a tree node at level j0 with freerun >= F. Hence F <= D_max(r): weight 2 + r never survives past depth D_max(r),')
rec('   so tau_d* >= 3 + r for every d > D_max(r), for ALL d (not just the computed range). And tau_d* = min{2 + j : some level-j node has freerun >= d} EXACTLY, because every node is itself a survivor (reduce it mod 8^d).')
# ---------------- A2 the tree
inc = {int(a): int(b) for a, b in (ln.split() for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if ln.strip())}
lev = [(3, -1, fr(3))]; best = {}; tab = []; Dm = 0; t0 = time.time()
for r in range(0, R + 1):
    M = max(F for T, a, F in lev); Dm = max(Dm, M)
    arg = min(T for T, a, F in lev if F == M)
    for T, a, F in lev:
        for d in range(1, F + 1): best.setdefault(d, 2 + r)
    tab.append(dict(r=r, w=2 + r, nodes=len(lev), M=M, Dmax=Dm, argT=str(arg)))
    if r == R: break
    nl = []
    for T, a, F in lev:
        for b in range(a + 1, 3*F):
            T2 = T + (1 << (b + 2)); nl.append((T2, b, fr(T2)))
    lev = nl
rec(f'A2 the exact prefix tree, levels r = 0..{R} (weight 2 + r), built in {time.time() - t0:.1f} s. COMPUTER-ASSISTED, exact integers:')
rec('   r  weight  nodes  M(r)  D_max(r)   smallest start of weight 2 + r reaching M(r)')
for x in tab: rec(f'   {x["r"]:2d}  {x["w"]:3d}  {x["nodes"]:8d}  {x["M"]:3d}  {x["Dmax"]:3d}   {x["argT"]}')
dmaxR = tab[-1]['Dmax']
tau_tree = {d: best[d] for d in sorted(best) if best[d] <= 2 + R}
agree = all(tau_tree[d] == inc[d] for d in tau_tree)
rec(f'   tau_d* read off the tree for d = 1..{max(tau_tree)} (every d with tau_d* <= {2 + R}): equals the 478/516 certified table at every one of them: {agree}')
rec(f'   ALL-d FLOOR (PROVED lemma + COMPUTER-ASSISTED tree): tau_d* >= {3 + R} for every d > {dmaxR}, i.e. no start of binary weight <= {2 + R} free-runs more than {dmaxR} steps, at any size.')
rec('   Honest comparison: tau_d* is non-decreasing (a prefix of a survivor is a survivor), so the archive\'s tau_86* = 53 already gives tau_d* >= 53 for all d >= 86. The tree re-derives the')
rec(f'   table independently (a second certifier, no lookahead tables, no DFS budget) but at r <= {R} its floor is weaker than 53. What the tree adds is the reason: each level is finite ONLY because')
rec('   every node has finite free run, which is exactly Lock 5a. Growth per level (nodes(r+1)/nodes(r)) = ' + ', '.join(f'{tab[i+1]["nodes"]/tab[i]["nodes"]:.2f}' for i in range(len(tab) - 1)))
OUT['A2'] = dict(table=tab, tau_tree=tau_tree, agree=agree, R=R, Dmax=dmaxR)
# ---------------- A3 coarse horizon from the ceiling table only
ceil = dict((e, v) for e, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'B.json')))['ceiling'])
rec('A3 coarse horizon from the universal ceiling C(e) alone (PROVED recursion, exact table e <= 52 from Build 560): a node of top bit a_j + 2 is < 8^e_j with e_j = ceil((a_j + 3)/3),')
rec('   so freerun <= C(e_j) and a_(j+1) <= 3 C(e_j) - 1. Starting from a_1 <= 2: A(1) = 2, A(j+1) = 3 C(ceil((A(j) + 3)/3)) - 1, and weight 2 + r survives at most C(ceil((A(r) + 3)/3)) steps.')
A = 2; coarse = []
for r in range(1, 12):
    e = -(-(A + 3) // 3)
    if e not in ceil: coarse.append((r, A, e, None)); break
    coarse.append((r, A, e, ceil[e])); A = 3*ceil[e] - 1
rec('   (r, A(r), e, depth bound C(e)): ' + ', '.join(f'({r}, {a}, {e}, {c})' for r, a, e, c in coarse))
rec('   The coarse recursion runs off the table after a few levels: one shell ceiling per bit is far too generous. The exact tree is what makes the desert visible.')
OUT['A3'] = coarse
# ---------------- A4 lethal separation
rec('A4 lethal controls on the prefix tree:')
rec(f'   B32P: freerun_B32P(3) = {fr(3, "B32P")}; the node T^(1) = 7 has freerun_B32P(7) = {fr(7, "B32P", 5000)} (cap 5000: the ghost is a fixed point), so level 1 already has an infinite node,')
rec('   its children are unbounded, and the tree is infinite at level 1. That is C^B32P(1) = infinity, and indeed tau^B32P stalls at 3 (the start 7 itself, weight 3) at every depth.')
bt = [min(T for T in range(3, 1 << 14, 4) if fr(T, 'B32P') >= d and T < 8**d) for d in range(1, 5)]
rec(f'   brute-force cheapest B32P survivors d = 1..4: {bt}, weights {[pop(t) for t in bt]}; B32 at the same depths: tau = {[inc[d] for d in range(1, 5)]}')
tw = max(fr(T, 'TWIN98', 3000) for T in range(3, 4096, 4))
rec(f'   TWIN98: max free run over T < 4096 is {tw} (cap 3000), reached at T = 3: step_TWIN98(3) = (27 - 3)/8 = 3 is a POSITIVE fixed point of weight 2, so its level-0 node is already infinite and tau^TWIN98 = 2 at every depth: {step("TWIN98", 3) == 3}. Rejected at the root.')
b52 = [fr(T, 'B52') for T in range(3, 4096, 4)]
rec(f'   B52: the lemma and the equivalence are relay-universal (they only use "step reads y mod 8"); B52 max free run below 4096 is {max(b52)}. The theorem certifies nothing about which relay has finite C(e): that is the whole content of Lock 5a.')
OUT['A4'] = dict(b32p_7=fr(7, 'B32P', 5000), b32p_tau=[pop(t) for t in bt], twin=tw, b52=max(b52))
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
