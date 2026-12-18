"""E2 for b32cone433.
 (1) T* ladder decades 1..17: decades 1..16 from etastar380/raw/ladder.json (read-only), decade 17 from this build's sweep
     raw/E2_decade17.jsonl (9 sub-ranges).  Exactness: within each sub-range every cell with T_cell >= THR was evaluated
     exactly; since T* <= T_cell - 2, a sub-range best of >= THR - 2 is that sub-range's exact T* record.
 (2) two-signed record ladder: lower-tube and upper-tube cell records per decade (mirrorbreak386/build386.md table, read-only),
     tested against the best-of-two shift ln2/ln(4/3) = 2.409 for a (3/4)-geometric tail.
usage: ladder433.py"""
import sys, json, math, re
sys.dont_write_bytecode = True
R = "/mnt/project-files/"
L380 = json.load(open(R + "etastar380/raw/ladder.json"))
subs = [json.loads(l) for l in open(R + "b32cone433/raw/E2_decade17.jsonl") if l.strip()]
subs = {s["sub"]: s for s in subs}
print("(1) decade-17 sub-ranges [sub*1e16, (sub+1)*1e16 - 1]")
print(" sub  ncand novf  T*max  champion                 its T_cell  exact  T_cell max  T_cell champ")
for k in sorted(subs):
    s = subs[k]
    print(f"  {k}  {s['ncand']:5d} {s['novf']:4d}  {s['tstar_max']:4d}  {s['champion']:20d}  {s['champ_tcell']:5d}      {s['exact']}   {s['tcell_max']:4d}   {s['tcell_champ']}")
complete = sorted(subs) == list(range(1, 10)) and all(s["exact"] for s in subs.values())
best = max(subs.values(), key=lambda s: (s["tstar_max"], -s["champion"]))
tcm = max(subs.values(), key=lambda s: (s["tcell_max"], -s["tcell_champ"]))
print(f" decade 17 complete and exact: {complete}")
print(f" decade 17 T* record: {best['tstar_max']} at {best['champion']} (T_cell {best['champ_tcell']});  cell record {tcm['tcell_max']} at {tcm['tcell_champ']}")
print(f" 380's known lower bound T*(56950096741513141) = 131: record {'>=' if best['tstar_max']>=131 else '<'} 131")
lad = {int(d): (v["tstar_max"], v["champion"], v["tcell_max"]) for d, v in L380.items()}
if complete: lad[17] = (best["tstar_max"], best["champion"], tcm["tcell_max"])
print("\n decade  T*max  T_cell max   T*/decade step")
for d in sorted(lad): print(f"  {d:2d}    {lad[d][0]:4d}   {lad[d][2]:4d}       {lad[d][0]-lad[d-1][0] if d-1 in lad else '':>3}")
def fit(xs, ys):
    n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
    b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs); a = my - b*mx
    res = [y - a - b*x for x, y in zip(xs, ys)]; return a, b, (sum(r*r for r in res)/(n-2))**.5
lam = math.log(10)/math.log(4/3)
for lo, hi in ((6, 16), (6, 17)):
    ds = [d for d in range(lo, hi+1) if d in lad]
    if ds[-1] != hi: continue
    a, b, s = fit(ds, [lad[d][0] for d in ds]); a2, b2, s2 = fit(ds, [lad[d][2] for d in ds])
    print(f" slope d={lo}..{hi}: T* {b:.3f}/decade (resid sd {s:.2f}), T_cell {b2:.3f}/decade (resid sd {s2:.2f}); free-choice {lam:.3f}")
if complete:
    a, b, s = fit(list(range(6, 17)), [lad[d][0] for d in range(6, 17)])
    pred = a + b*17; print(f" d=6..16 line predicts T*(17) = {pred:.2f}; measured {lad[17][0]} (residual {lad[17][0]-pred:+.2f}, line sd {s:.2f})")
# (2) two-signed ladder
txt = open(R + "mirrorbreak386/build386.md").read()
tab = {}
for m in re.finditer(r"^\| (\d+) \| \**(\d+)\** \| .*?\| .*?\| \**(\d+)\** \| (\w+) \|$", txt, re.M):
    tab[int(m.group(1))] = (int(m.group(3)), int(m.group(2)))   # (lower, upper)
print("\n(2) two-signed cell ladder (lower = positive tube, upper = mirror tube)")
print(" d  lower upper  max  |l-u|/2   max - log_{4/3}(N_d)   mean - log_{4/3}(N_d)")
shift = math.log(2)/math.log(4/3); half = []; rc = []; rs = []
for d in sorted(tab):
    l, u = tab[d]; N = 9*10**(d-1); g = math.log(N)/math.log(4/3)
    print(f" {d:2d}  {l:4d} {u:4d}  {max(l,u):4d}   {abs(l-u)/2:5.1f}      {max(l,u)-g:+7.2f}           {(l+u)/2-g:+7.2f}")
    if d >= 5: half.append(abs(l-u)/2); rc.append(max(l,u)-g); rs.append((l+u)/2-g)
n = len(half); mh = sum(half)/n; sh = (sum((h-mh)**2 for h in half)/(n-1))**.5
print(f" d=5..17 ({n} decades): mean |l-u|/2 = {mh:.3f} +- {sh/n**.5:.3f}  (best-of-two shift for a (3/4)-geometric tail: {shift:.3f})")
gs = math.pi/math.sqrt(6)/math.log(4/3)
print(f"   (for two independent extreme draws with scale 1/ln(4/3) = {1/math.log(4/3):.3f}: E|l-u|/2 = {shift:.3f}, sd of |l-u|/2 ~ {((2*gs**2)/4 - 0)**.5:.2f} before the abs)")
print(f" intercepts vs log_{{4/3}} N: combined (max) {sum(rc)/n:+.3f}, single (mean of the two) {sum(rs)/n:+.3f}, difference {sum(rc)/n-sum(rs)/n:+.3f} (= mean |l-u|/2)")
a1, b1, s1 = fit(list(range(5, 18)), [max(tab[d]) for d in range(5, 18)]); a2, b2, s2 = fit(list(range(5, 18)), [sum(tab[d])/2 for d in range(5, 18)])
print(f" free fits d=5..17: max ladder {b1:.3f}/decade, a={a1:.2f} sd {s1:.2f};  mean ladder {b2:.3f}/decade, a={a2:.2f} sd {s2:.2f}; level gap at d=11: {(a1+11*b1)-(a2+11*b2):+.3f}")
# variance check: corr between lower and upper residuals (independence of the two draws)
lr = [tab[d][0]-math.log(9*10**(d-1))/math.log(4/3) for d in range(5, 18)]; ur = [tab[d][1]-math.log(9*10**(d-1))/math.log(4/3) for d in range(5, 18)]
ml, mu = sum(lr)/n, sum(ur)/n
cor = sum((x-ml)*(y-mu) for x, y in zip(lr, ur))/math.sqrt(sum((x-ml)**2 for x in lr)*sum((y-mu)**2 for y in ur))
print(f" lower/upper residual correlation d=5..17: {cor:+.3f}; sd lower {(sum((x-ml)**2 for x in lr)/(n-1))**.5:.2f}, sd upper {(sum((y-mu)**2 for y in ur)/(n-1))**.5:.2f} (extreme-draw sd {gs:.2f})")
