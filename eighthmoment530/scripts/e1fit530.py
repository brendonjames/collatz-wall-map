#!/usr/bin/env python3
"""Build 530 E1 analysis: from raw/E1_diag_k*.jsonl, per k and grouping (low/top) and j:
  max over the alpha sample of FLn (459's quantity), of kappa (|G|^4-weighted RMS of Q/2^(k-1)), of M4 (the squaring-step 4th-moment bound),
  the range of gamma = Gamma / (3^(k-1) 6^(k-1)) over alpha (it should depend only on the unit class, i.e. not at all after the A0 pairing),
  and fits  max kappa ~ c (2 phi)^j,  max M4 ~ c' rho^j  (least squares in log, j = 1..min(6, k-2)).
  The t-averaged route: FLn <= sum_A0 (sqrt(gamma_A0)/12) sqrt(M4) 2^-j, so phi_M4 = sqrt(rho)/2 is the phi this bound can deliver.
usage: e1fit530.py RAWDIR OUT.txt OUT.json"""
import sys, json, glob, os, math
import numpy as np
sys.dont_write_bytecode = True
raw = sys.argv[1]; out = []; say = lambda s: (print(s, flush=True), out.append(s))
res = {}
for f in sorted(glob.glob(os.path.join(raw, 'E1_diag_k*.jsonl')), key=lambda p: int(p.split('_k')[1].split('.')[0])):
    recs = [json.loads(l) for l in open(f)]
    if not recs: continue
    k = recs[0]['k']; res[k] = dict(n=len(recs), rows={})
    gam = [v['A0'][a]['gamma'] for r in recs for v in r['rows'].values() for a in ('1', '2')]
    res[k]['gamma'] = (min(gam), max(gam))
    for nm in recs[0]['rows']:
        FL = max(r['rows'][nm]['FLn'] for r in recs)
        kap = max(r['rows'][nm]['A0'][a]['kappa'] for r in recs for a in ('1', '2'))
        m4 = max(r['rows'][nm]['A0'][a]['M4'] for r in recs for a in ('1', '2'))
        ku = max(r['rows'][nm]['A0'][a]['kappa_unw'] for r in recs for a in ('1', '2'))
        arg = max(recs, key=lambda r: r['rows'][nm]['FLn'])['alpha']
        res[k]['rows'][nm] = dict(FLn=FL, kappa=kap, M4=m4, kappa_unw=ku, arg=arg)
say('k   #alpha  gamma range            grouping  j:  max FLn   max kappa  max M4   (kappa_unweighted)')
for k, v in res.items():
    say(f'{k:2d}  {v["n"]:6d}  {v["gamma"][0]:.6f}..{v["gamma"][1]:.6f}')
    for nm, x in v['rows'].items():
        say(f'                                   {nm:6s}    {x["FLn"]:.6f}   {x["kappa"]:.4f}    {x["M4"]:.4f}   ({x["kappa_unw"]:.4f})')
say('')
say('fits over j = 1..min(6, k-2):  max kappa ~ (2 phi)^j  and  max M4 ~ rho^j;  phi (kappa) vs phi_M4 = sqrt(rho)/2;  FLn direct phi')
fits = {}
for k, v in res.items():
    for side in ('low', 'top'):
        js = sorted(int(nm[3:]) for nm in v['rows'] if nm.startswith(side))
        if len(js) < 3: continue
        J = np.array(js, float)
        def slope(vals): return float(np.polyfit(J, np.log(vals), 1)[0])
        kap = [v['rows'][f'{side}{j}']['kappa'] for j in js]; m4 = [v['rows'][f'{side}{j}']['M4'] for j in js]; fl = [v['rows'][f'{side}{j}']['FLn'] for j in js]
        phik = math.exp(slope(kap)) / 2; rho = math.exp(slope(m4)); phiFL = math.exp(slope(fl))
        fits[f'{k}{side}'] = dict(phi_kappa=phik, rho=rho, phi_M4=math.sqrt(rho) / 2, phi_FL=phiFL)
        say(f'  k = {k:2d} {side}: phi from FLn {phiFL:.4f}   phi from kappa {phik:.4f}   M4 growth rho {rho:.4f}  ->  phi_M4 = {math.sqrt(rho) / 2:.4f}')
json.dump(dict(res={str(k): v for k, v in res.items()}, fits=fits), open(sys.argv[3], 'w'), indent=1)
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
