import sys, json, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/twinclash424/raw'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
J = json.load(open(f'{R}/E2_sizeclash.json'))
ck(J['brackets_ok'] and J['nconv'] >= 5000 and J['DIG'] == 3000, 'convergent brackets all alternate correctly; 3000-digit reach')
f1, f2 = J['fam']['683@i=15'], J['fam']['65@i=23']
ck(f1['ok'] and f1['small_solutions'] == [[26, 14]], '683@i=15: only the ghost (26,14) below 10^3000')
ck(f2['ok'] and f2['small_solutions'] == [[29, 15]], '65@i=23: only the ghost (29,15) below 10^3000')
ck(int(f1['D']) == 2**26 - 3**14 and int(f2['D']) == 2**29 - 3**15, 'targets D recomputed from the ghosts')
# live control: the ghost really solves 2^j - 3^Y = D, and a nearby fake does not
ck(2**26 - 3**14 == 62325895 and 2**27 - 3**14 != 62325895, 'lethal control: ghost passes, shifted fake fails')
P = open(f'{R}/P0_pins.txt').read()
ck('pairs mod 2*3^14 after the i pin: 6561; ghost among them: True' in P, '65 rest>=15: 6561 pairs, ghost inside')
ck('pairs mod 2*3^16 after the i pin: 59049' in P, '65 both 15s lifted: 59049 pairs')
ck('pairs mod 2*3^13 after the i pin: 729; ghost among them: True' in P, '683: 729 pairs, ghost inside')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/twinclash424/build424.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build424.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
