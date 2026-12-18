"""Build 516 E2: survival-conditioned pre-seam zero-run caps.
For each depth m = 35..70 and slack delta = 0, 1, 2 run the allsat walker of freecap516.c at budget K = tau_m* + delta:
it lists EVERY input word of cost <= K that survives m relay steps (exact k <= 5 lookahead prunes only nodes that provably cannot
reach depth m inside the budget), and reports the longest zero-digit run that is followed by a later nonzero digit (pre-seam).
usage: python3 -I -B run_e2_516.py BINARY incumbents.txt out.txt [deadline_s]"""
import sys, subprocess, time
binary, inc, out = sys.argv[1], sys.argv[2], sys.argv[3]
deadline = float(sys.argv[4]) if len(sys.argv) > 4 else 900.0
tau = {}
for line in open(inc):
    p = line.split()
    if len(p) >= 2 and p[0].isdigit(): tau[int(p[0])] = int(p[1])
t0 = time.time(); f = open(out, 'w')
for delta in (0, 1, 2):
    for m in range(35, 71):
        if time.time() - t0 > deadline:
            f.write(f"DEADLINE before delta {delta} m {m}\n"); f.flush(); break
        r = subprocess.run([binary, 'allsat', str(m), str(tau[m] + delta)], capture_output=True, text=True)
        line = r.stdout.strip().splitlines()[-1]
        f.write(f"delta {delta} tau {tau[m]} {line}\n"); f.flush()
f.close()
