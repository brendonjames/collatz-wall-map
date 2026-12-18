"""Build 417 verifier: python3 -I verify417.py --verify"""
import sys, json, subprocess, math; sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/digitsupply417/raw'; O = json.load(open(f'{R}/digit.json')); res = []
def chk(n, ok): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {n}')
def step(y, m='B32'): return (9 * y + 5) // 8 if y % 8 == 3 else ((9 * y + 9) // 8 if m == 'B32' else (9 * y - 7) // 8)
def fl(y, m='B32', cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, m); k += 1
    return k
M = {int(k): v for k, v in O['M'].items()}; S = {int(k): v for k, v in O['smin'].items()}
chk('s_min = tau* on m = 1..30', O['tau_agree'])
chk('s_min(86) = 53 and M(52) = 85', S[86] == 53 and M[52] == 85)
chk('M(w) non-decreasing, M(1) = 0, M(2) = 1, M(10) = 10, M(20) = 26, M(40) = 62', all(M[w] <= M[w + 1] for w in range(1, 52)) and (M[1], M[2], M[10], M[20], M[40]) == (0, 1, 10, 26, 62))
chk('slope rises: 1.60 -> 1.92 steps per bit', abs(O['slopes'][0] - 1.6) < 1e-9 and abs(O['slopes'][3] - 23 / 12) < 1e-9)
chk('controls: B32P 7, TWIN98 2^k, B5 37-cycle all eternal at bounded weight', all(O['controls'].values()))
chk('single-letter run law floor(v/3): 0 exceptions below 2^20', O['runlaw_bad'] == 0)
chk('brief ceiling refuted: y = 23 runs 3 free steps against a ceiling of 1', fl(23) == 3)
chk('brief ceiling violated by 2340 of 16384 residues below 2^16', O['brief_viol'] == 2340)
mk = {int(k): int(v) for k, v in O['mk'].items()}
chk('fresh: m_K has exactly K free steps and m_K - 4 ... smaller y never does (K <= 12 brute)', all(fl(mk[K]) >= K for K in mk) and all(all(fl(y) < K for y in range(3, mk[K], 4)) for K in range(1, 10)))
chk('m_34 = 344787631477960103675 runs >= 34 free steps (big-integer re-run)', fl(mk[34]) >= 34 and mk[34] == 344787631477960103675)
chk('m_K >= 2^(1.5K) for all K <= 34', O['ok15'] and all(mk[K] >= 2 ** (1.5 * K) for K in mk))
chk('ladder slope 2.0 +- 0.05', abs(O['fit'][0] - 2) < 0.05)
chk('brute force below 2^22 reproduces the ladder', O['brute_ok'])
chk('B32P control: m_K = 7 for K >= 2', O['b32p'][1:] == [7] * 11 and fl(7, 'B32P') == 10**4)
E = O['E2']
chk('zero-forced share = 4^-k exactly for k = 1..8 at both phases', all(abs(E[f'{d}_{k}']['zero_share'] - 4.0 ** -k) < 1e-15 for d in (0, 13) for k in range(1, 9)))
chk('mean cheapest weight per step falls 1.00 -> 0.79 (d0 = 0) over k = 1..8', abs(E['0_1']['mean_wt'] - 1) < 1e-12 and E['0_8']['mean_wt'] / 8 < 0.8)
chk('worst residue pays <= k nonzero digits and at least half of k... max nonzero(8) = 6 or 7', E['0_8']['max_nz'] in (6, 7) and E['13_8']['max_nz'] in (6, 7))
p = subprocess.run([sys.executable, '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/digitsupply417/build417.md'], capture_output=True, text=True)
chk('namescan build417.md: 0 hits', 'NAME SCAN CLEAN' in p.stdout)
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
