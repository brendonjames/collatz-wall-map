# Build 443 lethal controls.  usage: ctrl443.py MERGE_BIN OUT
import sys, subprocess, re, os, tempfile, shutil
sys.dont_write_bytecode = True
MB = sys.argv[1]; OUT = sys.argv[2]
out = []; fails = 0
def say(s): out.append(s); print(s, flush=True)
def check(name, ok, detail=''):
    global fails
    fails += (not ok); say(f'{"PASS" if ok else "FAIL"} {name} {detail}')
def run(p, T):
    d = tempfile.mkdtemp(prefix='c443_')
    r = subprocess.run([MB, str(p), str(T), d], capture_output=True, text=True).stdout
    shutil.rmtree(d)
    U = {}; C = {}
    for line in r.split('\n'):
        m = re.match(r't (\d+) U (\d+) collisions (\d+)', line)
        if m: U[int(m.group(1))] = int(m.group(2)); C[int(m.group(1))] = int(m.group(3))
    return U, C
def states_py(p, T):
    S = {(0, 0)}; Us = {}; Cs = {}
    for t in range(1, T + 1):
        N = set(); tot = 0
        for k, c in S:
            pk = p ** k
            x = c if c % 2 == 0 else c + pk; N.add((k, x // 2))
            x = c if c % 2 == 1 else c + pk; N.add((k + 1, (p * x + 1) // 2))
        Cs[t] = 2 * len(S) - len(N); S = N; Us[t] = len(S)
    return Us, Cs
# C1: streaming engine == 402 archive (p = 3 to t = 24 here) and the p = 1 total collapse U(t) = t + 1
U3, _ = run(3, 24)
old = {}
for line in open('/mnt/project-files/adjmerge402/raw/U_p3.txt'):
    m = re.match(r't (\d+) U (\d+)', line)
    if m: old[int(m.group(1))] = int(m.group(2))
check('C1a streaming U_3(t) == 402 archive for t <= 24', all(U3[t] == old[t] for t in range(1, 25)))
U1, _ = run(1, 20)
check('C1b p = 1 total collapse: U(t) = t + 1 for t <= 20', all(U1[t] == t + 1 for t in range(1, 21)))
# C2: streaming engine == brute set propagation, U and collision counts, p = 9 and 17 to t = 14
ok = True
for p in (9, 17):
    Uc, Cc = run(p, 14); Up, Cp = states_py(p, 14)
    ok &= all(Uc[t] == Up[t] and Cc[t] == Cp[t] for t in range(1, 15))
check('C2 U and per-step collision counts == brute set propagation (p = 9, 17, t <= 14)', ok)
# C3: every collision is a merge point (p b + 1, b): brute check that equal children come from an even/odd pair with x_even = p x_odd + 1
bad = 0; seen = 0
for p in (3, 5, 7):
    S = {(0, 0)}
    for t in range(12):
        src = {}
        for k, c in S:
            pk = p ** k
            xe = c if c % 2 == 0 else c + pk; src.setdefault((k, xe // 2), []).append(('E', xe))
            xo = c if c % 2 == 1 else c + pk; src.setdefault((k + 1, (p * xo + 1) // 2), []).append(('O', xo))
        for key, lst in src.items():
            if len(lst) > 1:
                seen += 1
                kinds = sorted(l[0] for l in lst)
                if kinds != ['E', 'O']: bad += 1
                else:
                    xe = [l[1] for l in lst if l[0] == 'E'][0]; xo = [l[1] for l in lst if l[0] == 'O'][0]
                    bad += xe != p * xo + 1
        S = set(src)
check('C3 every same-step collision is exactly one even/odd pair with x_even = p x_odd + 1', bad == 0 and seen > 0, f'({seen} collisions, {bad} exceptions)')
# C4: the coset lens bites only where it should: a fake restriction "c mod 3 != 0" for p = 5 is violated; the true one c mod 5 in <2> never is
S = {(0, 0)}
for t in range(14):
    N = set()
    for k, c in S:
        pk = 5 ** k
        x = c if c % 2 == 0 else c + pk; N.add((k, x // 2))
        x = c if c % 2 == 1 else c + pk; N.add((k + 1, (5 * x + 1) // 2))
    S = N
fake = sum(1 for k, c in S if k >= 1 and c % 3 == 0); true = sum(1 for k, c in S if k >= 1 and c % 5 == 0)
check('C4 fake mod-3 restriction violated (> 0) while the true mod-5 restriction holds (0)', fake > 0 and true == 0, f'(fake violations {fake}, true violations {true})')
say(f'CTRL SUMMARY: {"ALL PASS" if fails == 0 else f"{fails} FAIL"}')
open(OUT, 'w').write('\n'.join(out) + '\n')
