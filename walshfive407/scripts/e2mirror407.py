"""Build 407 E1b (the 3-bit law on the tree) and P0.3 / E2 (mirror split), n = 1..27 (d_{n+1} needs depth n+1 <= 28).
3-bit law: nu_n(b) = sum_u pi_n(u) M(u) 1[b(u) = b] / sum pi M,  b(u) = ((u + c h) >> 2) mod 8,  c = (3 - u) mod 4,  h = P^n.
   d_{n+1} = sum_b nu_n(b) r(b) exactly (checked against the coin bias at depth n+1 from the tree counts).
Mirror (373): B32 u' = h - 14 - u, B32P u' = h + 2 - u, B52 u' = h - 6/17 - u (2-adic), all mod 32, h = P^n.
   pi^+- = (pi(u) +- pi(u'))/2, D^+- likewise; <pi, D> = <pi+, D+> + <pi-, D->, same for M (exact).
Count mirror: C_n(w, u') vs C_n(3n - w, u) (the word mirror t -> 7 - t sends S_2 to 3n - S_2)."""
import sys, os, json, numpy as np
from fractions import Fraction as F
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib407 import kernel1, MACH
from treeio407 import pit, counts
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []; JS = {}
def say(s): print(s, flush=True); L.append(s)
RT = {'B32': [F(-2, 3), 0, 0, 0, F(1, 3), 1, F(1, 3), -1], 'B32P': [F(-1, 3), F(2, 3), F(-1, 3), F(-2, 3), 0, F(1, 3), F(2, 3), F(-1, 3)],
      'B52': [0, F(1, 3), 1, F(1, 3), -1, F(-2, 3), 0, 0]}
def mirror(m, h, u):
    if m == 'B32': return (h - 14 - u) % 32
    if m == 'B32P': return (h + 2 - u) % 32
    return (h - 6 * pow(17, -1, 32) - u) % 32
for m in ('B32', 'B32P', 'B52'):
    P = MACH[m][0]; JS[m] = []
    say(f'=== {m}')
    say('  n | TV5(pi_n) | TV3(nu_n) [threshold 1/18 or 1/12] | d_(n+1) exact (= E_nu r: check) | <pi+,D+> <pi-,D-> | <pi+,M+> <pi-,M-> | |pi-|_1 | count-mirror mismatches')
    thr = F(1, 12) if m == 'B32P' else F(1, 18)
    for n in range(1, 28):
        h = pow(P, n, 32); M, D, X = kernel1(m, h)
        pt = pit(m, n, 5); Z = sum(pt); pi = [F(x, Z) for x in pt]
        # 3-bit law
        nu = [F(0)] * 8; den = sum(pi[u] * M[u] for u in range(32))
        for u in range(32):
            c = (3 - u) % 4; b = ((u + c * h) >> 2) % 8 if False else (((u + c * h) % 32) >> 2)
            nu[b] += pi[u] * M[u] / den
        dnu = sum(nu[b] * RT[m][b] for b in range(8))
        p1 = pit(m, n + 1, 2); dtree = F(p1[3] - p1[0], sum(p1))      # coin 0 <-> z = 3 mod 4, coin 3 <-> z = 0 mod 4
        tv5 = sum(abs(x - F(1, 32)) for x in pi) / 2; tv3 = sum(abs(x - F(1, 8)) for x in nu) / 2
        # mirror split
        mi = [mirror(m, h, u) for u in range(32)]
        pp = [(pi[u] + pi[mi[u]]) / 2 for u in range(32)]; pm = [(pi[u] - pi[mi[u]]) / 2 for u in range(32)]
        Dp = [(D[u] + D[mi[u]]) / 2 for u in range(32)]; Dm = [(D[u] - D[mi[u]]) / 2 for u in range(32)]
        Mp = [(M[u] + M[mi[u]]) / 2 for u in range(32)]; Mm = [(M[u] - M[mi[u]]) / 2 for u in range(32)]
        Np = sum(a * b for a, b in zip(pp, Dp)); Nm = sum(a * b for a, b in zip(pm, Dm)); Ep = sum(a * b for a, b in zip(pp, Mp)); Em = sum(a * b for a, b in zip(pm, Mm))
        assert (Np + Nm) / (Ep + Em) == dnu
        # count mirror
        C = counts(m)[n]; mm = 0
        for w in range(0, 3 * n + 1):
            a = C[w].reshape(-1, 32).sum(0); b = C[3 * n - w].reshape(-1, 32).sum(0)
            mm += int(sum(abs(int(a[mi[u]]) - int(b[u])) for u in range(32)))
        rec = dict(n=n, tv5=float(tv5), tv3=float(tv3), d=str(dnu), dcheck=(dnu == dtree), Np=float(Np), Nm=float(Nm), Ep=float(Ep), Em=float(Em),
                   pim1=float(sum(abs(x) for x in pm)), countmis=mm)
        JS[m].append(rec)
        say(f'  {n:2d} | {float(tv5):.5f} | {float(tv3):.5f} {"<" if tv3 < thr else ">"} | {float(dnu):+.6f} {dnu == dtree} | {float(Np):+.6f} {float(Nm):+.6f} | {float(Ep):.5f} {float(Em):+.5f} | {rec["pim1"]:.5f} | {mm}')
    ok = all(r['dcheck'] for r in JS[m]); first = next((r['n'] for r in JS[m] if all(x['tv3'] < float(thr) for x in JS[m] if x['n'] >= r['n'])), None)
    first5 = next((r['n'] for r in JS[m] if all(x['tv5'] < 1 / 32 for x in JS[m] if x['n'] >= r['n'])), None)
    say(f'  d_(n+1) = E_nu r exact on all n: {ok};  TV3 < {thr} from n = {first};  TV5 < 1/32 from n = {first5}')
    tv3 = np.array([r['tv3'] for r in JS[m]]); pim = np.array([r['pim1'] for r in JS[m]])
    if m != 'B32P':
        ns = np.arange(14, 28); say(f'  fitted decay n = 14..27: TV3 x{np.exp(np.polyfit(ns, np.log(tv3[13:27]), 1)[0]):.4f}/level, |pi-|_1 x{np.exp(np.polyfit(ns, np.log(pim[13:27]), 1)[0]):.4f}/level')
json.dump(JS, open(R + 'E2_mirror.json', 'w'), indent=1); open(R + 'E2_mirror.txt', 'w').write('\n'.join(L) + '\n')
