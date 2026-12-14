"""Build 406 E2 at fixed alphas (k = 3..11): grouped diagonal D and Tr K_g^2 = sum |W^H W|^2 for low/top, j = 0..4, summed over A0 in {1,2}.
CS_r = sum_A0 2^r sqrt(Tr), FL = sum_A0 2^r sqrt(D) (diagonal floor), both / 12^k.  Also per A0:
  G4 = sum_t |G'_t|^4 (should be 18^(k-1), 372),  qlow = D / (4^(r-j) G4) (must sit in [Qmin_j^2, Qmax_j^2] for low when k >= 2j+1),
  and the proved low floor  FLlow_proved = 2 * Qmin_j * 4^(k-1) * 18^((k-1)/2) / 8^j / 12^k.
usage: e2fixed406.py k tag alpha [alpha ...]   (appends to raw/E2_fixed.jsonl)"""
import sys, os, json, time, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib406 import Vmat, grouped, diag_tr, inverses
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
QMIN = {0: 1.0, 1: 2.0, 2: 4.91114312, 3: 11.00937829, 4: 25.70524871}      # certified (E1_Qmin.txt); j = 0: Q = 1
k = int(sys.argv[1]); tag = sys.argv[2]; als = [int(x) for x in sys.argv[3:]]
N = 3**(2 * k - 1); ai = {A0: inverses(k, A0, N) for A0 in (1, 2)}
for al in als:
    al %= N; assert al % 3; t0 = time.time(); rec = dict(k=k, alpha=al, tag=tag, rows={})
    acc = {}
    for A0 in (1, 2):
        V, G = Vmat(k, al, A0, ai[A0]); G4 = float((np.abs(G)**4).sum()); rec[f'G4_rel_A0{A0}'] = G4 / 18**(k - 1) - 1
        for kind in ('low', 'top'):
            for j in range(0, min(4, k - 1) + 1):
                if j == 0 and kind == 'top': continue
                r = k - 1 - j; W = grouped(V, k, r, kind); D, tr = diag_tr(W)
                a = acc.setdefault((kind, j), dict(CS=0.0, FL=0.0, ratio=[], q=[]))
                a['CS'] += 2**r * tr**0.5 / 12**k; a['FL'] += 2**r * D**0.5 / 12**k; a['ratio'].append(tr / D)
                if r >= j: a['q'].append(D / (4**(r - j) * G4))
        del V
    for (kind, j), a in acc.items():
        pf = 2 * QMIN[j] * 4**(k - 1) * 18**((k - 1) / 2) / 8**j / 12**k if (kind == 'low' and k >= 2 * j + 1) else None
        rec['rows'][f'{kind}{j}'] = dict(CS=a['CS'], FL=a['FL'], ratio_max=max(a['ratio']), ratio_min=min(a['ratio']),
                                          sqrtq=[x**0.5 for x in a['q']], FL_proved=pf)
    rec['sec'] = round(time.time() - t0, 1)
    with open(R + 'E2_fixed.jsonl', 'a') as f: f.write(json.dumps(rec) + '\n')
    print(k, al, tag, rec['sec'], {kk: round(v['CS'], 4) for kk, v in rec['rows'].items()}, flush=True)
