# Build 482 P0: why every L = 54 residue has at most ONE bad lift at L = 78 -- and why it is the same lift for the whole parent cell.
#  (1) The joint bound at stage L depends on n only through (c, n mod o_L) (2^n mod 3^L - 1 has period o_L once n >= v2(3^L - 1)).
#  (2) A residue n mod Mod has lifts n + k*Mod, k < F = lcm(Mod, o_L)/Mod: they hit every class mod o_L that is = n mod G, G = gcd(Mod, o_L),
#      each EXACTLY ONCE (F = o_L / G).
#  (3) At L = 78 after the L = 54 stage, G = gcd(Mod54, o78) = gcd(o72, o78) = 1,195,740: the L = 48/54 refinement adds nothing mod o78.
#      So every residue of a parent cell sees the SAME 22,607 classes -- the parent's own classes mod o78.
#  => a parent with b bad classes mod o78 gives every one of its residues exactly b bad lifts.  Measured b in {0, 1} so far; on batch 0 the
#     2283 survivors are 2283 copies of ONE class n* = 17,697,235,806 (mod o78) of ONE parent, i.e. one value of 2^n mod 3^78 - 1.
#  Predictor (exact, not heuristic): scan the parent's 22,607 classes once; glue by gluing the two congruences.
import sys, os, json, math, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
o72 = 70607251260; o48 = 51840; o54 = 53003160; o78 = 27032094180; o108 = 30769400156463619560
Mod54 = 1760097559409280
L = []; out = {}
def p(s): L.append(s); print(s)
lcm = lambda a, b: a // math.gcd(a, b) * b
p(f'Mod after L=54 = lcm(o72, o48, o54) = {lcm(lcm(o72, o48), o54)} (= {Mod54}: {lcm(lcm(o72, o48), o54) == Mod54})')
for nm, o in (('o78', o78), ('o108', o108)):
    p(f'  gcd(o72, {nm}) = {math.gcd(o72, o)};  gcd(Mod54, {nm}) = {math.gcd(Mod54, o)};  lifts per residue {nm}/gcd(Mod54,{nm}) = {o // math.gcd(Mod54, o)}')
out['G78'] = math.gcd(Mod54, o78); out['G78_eq_parent'] = math.gcd(Mod54, o78) == math.gcd(o72, o78)
res = [tuple(map(int, l.split())) for l in open(os.path.join(RAW, 'P0_batch0_L54_residues.txt'))]
S = [tuple(map(int, l.split())) for l in open(os.path.join(RAW, 'P0_batch0_L78_survivors_fullscan.txt'))]
G = math.gcd(Mod54, o78)
byc = collections.defaultdict(set)
for b, c, n in res: byc[c].add(n % G)
p(f'batch 0 (10 parents): {len(res)} L=54 residues; distinct (c, n mod G78) = {sum(len(v) for v in byc.values())} (one per parent: {all(len(v) == 1 for v in byc.values()) and len(byc) == 10})')
cls = collections.Counter((c, n % o78) for j, c, n in S)
perres = collections.Counter((c, n % Mod54) for j, c, n in S)
p(f'full per-residue scan: {len(S)} L=78 survivors = {len(cls)} distinct class(es) (c, n mod o78) = {list(cls)};  max survivors per residue = {max(perres.values())}')
p(f'  distinct values of 2^n mod 3^78 - 1 among survivors: {len(set(pow(2, n, 3**78 - 1) for j, c, n in S))}')
cpar = list(cls)[0][0]
p(f'  residues of the parent with c = {cpar}: {sum(1 for b, c, n in res if c == cpar)}; survivors: {len(S)} (every residue of that parent, once each)')
out.update(nres=len(res), ncls=len(cls), maxper=max(perres.values()), nS=len(S), oneper=all(len(v) == 1 for v in byc.values()))
# exact predictor replay: parent-level scan (engine, modulus G78 per parent class) reproduces the per-residue survivors
eng = sys.argv[1] if len(sys.argv) > 1 else '/tmp/x482/fastlift482n'
keys = sorted({(c, n % G) for b, c, n in res})
open('/tmp/x482/p0k.txt', 'w').write(''.join(f'0 {c} {k}\n' for c, k in keys))
subprocess.run([eng, '78', str(o78), str(G), '52', '/tmp/x482/p0k.txt', '/tmp/x482/p0o.txt'], capture_output=True, env=dict(os.environ, OMP_NUM_THREADS='4'))
cs = [tuple(map(int, l.split())) for l in open('/tmp/x482/p0o.txt')]
def crt(n1, m1, n2, m2):
    g = math.gcd(m1, m2); m2g = m2 // g; t = ((n2 - n1) // g) * pow(m1 // g, -1, m2g) % m2g
    return (n1 + m1 * t) % (m1 // g * m2)
glued = set()
for b, c, n in res:
    for j, c2, m in cs:
        if c2 == c and (m - n) % G == 0: glued.add((max(b, j), c, crt(n, Mod54, m, o78)))
p(f'parent-level scan: {len(keys)} classes x 22607 lifts = {len(keys) * 22607} evaluations (vs {len(res) * 22607} per residue); bad classes found {len(cs)}; glued survivors == full scan: {glued == set(S)}')
out.update(pred_ok=glued == set(S), nbad=len(cs))
json.dump(out, open(os.path.join(RAW, 'P0_phase.json'), 'w'), indent=1)
open(os.path.join(RAW, 'P0_phase.txt'), 'w').write('\n'.join(L) + '\n')
