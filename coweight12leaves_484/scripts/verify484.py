# Build 484 verifier -> raw/verify.txt
import os, sys, json, re, ast
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'shadowray399')): ARCH = '/mnt/project-files'
L = []
def chk(ok, msg): L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1])
reg = json.loads(open(os.path.join(RAW, 'P0_reg_s11_leaf4.txt')).read().strip().splitlines()[-1])
arch = [l for l in open(os.path.join(ARCH, 'shadowray399/raw/E2_tree_hot.txt')) if 'node (4, [4])' in l][0]
m = re.search(r'dead base (\d+)\s+kills (\{.*?\})', arch)
chk(reg['alive'] is False and reg['base'] == int(m.group(1)) and reg['killed'] == ast.literal_eval(m.group(2)),
    f'P0 regression: co-weight 11 leaf (4, [4]) re-run = Build 399 archive (dead, base {reg["base"]}, kills {reg["killed"]})')
p12 = json.load(open(os.path.join(RAW, 'P0_profile_s12_leaf22.json'))); p11 = json.load(open(os.path.join(RAW, 'P0_profile_s11_leaf21.json')))
chk(p12['t_sideA'] + p12['t_sideB'] < 0.02 * p12['est_base_search_total'],
    f'profile s = 12: side tables {p12["t_sideA"] + p12["t_sideB"]:.1f} s vs base search {p12["est_base_search_total"]:.0f} s per leaf: sharing side tables cannot help (< 2%)')
chk(p12['side_A'] == 22957480 and p12['side_B'] == 2598960 and p11['side_A'] == 2598960,
    'side table sizes: C(53,6) = 22,957,480 and C(52,5) = 2,598,960 multisets (s = 12: 6 + 5 split; s = 11: 5 + 5)')
c = json.load(open(os.path.join(RAW, 'P0_classes_per_leaf.json')))
chk(all(v == 64 for S in c for v in c[S].values()), 'every top leaf scans exactly 64 n-classes at co-weight 11 and 12')
s = json.load(open(os.path.join(RAW, 'E1_sweep_s12.json')))
chk(len(s['done']) == 0 and len(s['unfinished']) == 19, 'E1 sweep (16 min, 3 workers, leaves 4..22): 0 leaves finished, recorded as CAP (no claim)')
np_ = sum(l.startswith('[PASS]') for l in L); L.append(f'\nverify484: {np_} PASS, {len(L) - np_} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
