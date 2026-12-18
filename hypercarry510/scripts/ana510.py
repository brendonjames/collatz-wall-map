# Build 510 E1 analysis: from the 2^m certifier histogram (one run at m = MM) derive, for every m <= MM,
# N_surv(m, K) = #{r < 8^m : freerun(r) >= K}, K_max(m) = 1 + max freerun below 8^m, the certified ceiling, the exact ladder m_K
# for every K with m_K < 8^MM (compared with Build 508), and the gate pass rates N_surv(m, K+1)/N_surv(m, K).
import os, sys, json, math
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
fn = sys.argv[1]; MM = int(sys.argv[2])
H = {}; MIN = {}
for ln in open(os.path.join(RAW, fn)):
    t = ln.split()
    if t[0] == 'H': H[(int(t[1]), int(t[2]))] = int(t[3])
    if t[0] == 'MIN': MIN[int(t[1])] = int(t[2])
    if t[0] == 'RELAY': head = ln.strip()
FM = max(f for (_, f) in H)
L = [head]; out = {}
def p(s): L.append(s); print(s)
# leaves are integers r < 8^MM with freerun >= MM; bucket mb = least m with r < 8^m
def nsurv(m, K):
    if K <= MM:  # closed form (PROVED): #{r < 8^m : freerun >= K} = 2^(K-1) * 8^m / 2^(3K-1) = 2^(3m - 2K) when K <= m
        if K <= m: return 2**(3*m - 2*K)
    return sum(c for (mb, f), c in H.items() if mb <= m and f >= K)
rows = []
for m in range(1, MM + 1):
    fmax = max(f for (mb, f), c in H.items() if mb <= m) if any(mb <= m for (mb, f) in H) else None
    # leaves only exist for freerun >= MM; for m < MM we need max freerun below 8^m, which may be < MM -> fall back to exact small enumeration
    rows.append((m, fmax))
# exact max freerun below 8^m for small m by direct enumeration (independent of the C run)
e3, e7 = 5, 9
def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, cap=500):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
small = {}
for m in range(1, 8): small[m] = max(freerun(r) for r in range(3, 8**m, 4))
# exact ladder from MIN lines: m_K = min over f >= K of MIN[f]
ladder = {}
for K in range(MM, FM + 1):
    c = [MIN[f] for f in MIN if f >= K]
    if c: ladder[K] = min(c)
# K_max(m) for m <= MM from the ladder: max freerun below 8^m = max{K : m_K < 8^m}
def maxfree(m):
    if m <= 7: return small[m]
    return max(K for K, v in ladder.items() if v < 8**m) if any(v < 8**m for v in ladder.values()) else None
p(f'max freerun below 8^m, m = 1..7 (direct Python enumeration): {[small[m] for m in range(1, 8)]}')
tab = []
for m in range(1, MM + 1):
    mf = maxfree(m) if m > 7 else small[m]
    if m > 7 and (mf is None or mf < MM):
        # need ladder below MM: use the histogram total for K >= MM only; for these m the max freerun is < MM -> take from 508/447 ladder file
        mf = None
    tab.append((m, mf))
# 508 ladder for cross-check and for m whose ceiling sits below MM
ref = {}
for f in (os.path.join(RAW, 'E1_small_ladder.txt'), os.path.join(RAW, '..', '..', 'cubemitm508', 'raw', 'P0_ladder_B32.txt'), os.path.join(RAW, '..', '..', 'cubemitm508', 'raw', 'E1_ladder_B32.txt')):
    for ln in open(f):
        if ln.startswith('K '): t = ln.split(); ref[int(t[1])] = int(t[3])
for K in range(1, 20):
    y = 3
    pass
agree = sum(1 for K in ladder if K in ref and ladder[K] == ref[K]); comp = sum(1 for K in ladder if K in ref)
smallok = all(max(K for K, v in ref.items() if v < 8**m) == small[m] for m in range(2, 8))
p(f'direct enumeration m <= 7 agrees with the join ladder: {smallok}')
p(f'exact ladder from the certifier (K = {MM}..{max(ladder)}): agrees with Build 508 join on {agree}/{comp} common K')
p(f'certifier ladder: ' + ', '.join(f'm_{K} = {v}' for K, v in sorted(ladder.items()) if v < 8**MM))
full = []
for m in range(1, MM + 1):
    if m <= 7: mf = small[m]
    else:
        cand = [K for K, v in {**ref, **ladder}.items() if v < 8**m]
        mf = max(cand)
    full.append(dict(m=m, maxfree=mf, Kmax=mf + 1, ceiling=8**m, log2ceiling=3*m, ratio=mf / (3*m)))
p('K_max(m) = 1 + max freerun below 8^m  (certifies m_K >= 8^m for every K >= K_max(m)):')
for r in full: p(f"  m = {r['m']:2d}: max freerun below 2^{3*r['m']} is {r['maxfree']:3d}  ->  K_max = {r['Kmax']:3d};  freerun/log2(ceiling) = {r['ratio']:.3f}")
# survival counts and gate pass rates for K >= m at m = MM
p(f'N_surv({MM}, K) for K >= {MM}: ' + ' '.join(str(nsurv(MM, K)) for K in range(MM, FM + 2)))
rates = [nsurv(MM, K + 1) / nsurv(MM, K) for K in range(MM, FM) if nsurv(MM, K) >= 1000]
p(f'gate pass rate N_surv(K+1)/N_surv(K) at m = {MM} (stages with >= 1000 survivors): ' + ' '.join(f'{x:.4f}' for x in rates))
for m in (24, 28, 32, MM):
    rr = [nsurv(m, K + 1) / nsurv(m, K) for K in range(max(m, MM), FM) if nsurv(m, K) >= 1000]
    if rr: p(f'  m = {m}: pass rates ' + ' '.join(f'{x:.4f}' for x in rr))
json.dump(dict(full=full, ladder={str(k): str(v) for k, v in ladder.items()}, agree=[agree, comp], rates=rates,
               nsurv={str(K): nsurv(MM, K) for K in range(MM, FM + 2)}), open(os.path.join(RAW, 'E1_ana.json'), 'w'), indent=1)
open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(L) + '\n')
