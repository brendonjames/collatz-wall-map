# Build 564 Stage B driver: push the certified tau_m* past m = 86 with the 478/516 certifier (freecap564.c, compiled in /tmp).
# Monotonicity (a prefix of a survivor is a survivor) means: SAT(m, K) gives tau_m' <= K for every m' <= m, UNSAT(m, K) gives tau_m' >= K + 1
# for every m' >= m. Starting from tau_86 = 53 we probe SAT(m, K) upward; the first failure is itself an exhaustive UNSAT(m, K), then K += 1.
#   python3 -I -B run_tau564.py BINARY M_START K_START WALL_SECONDS LOG
import sys, subprocess, time
binp, m, K, wall, log = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
t0 = time.time(); out = open(log, 'a')
while time.time() - t0 < wall:
    left = wall - (time.time() - t0)
    try:
        r = subprocess.run([binp, 'cert', '0', '1e9', str(m), str(K), 'SAT'], capture_output=True, text=True, timeout=left)
    except subprocess.TimeoutExpired:
        out.write(f'TIMEOUT m {m} K {K} after {left:.0f}s (no certificate)\n'); out.flush(); break
    line = [l for l in r.stdout.split('\n') if l.startswith('m ')][0]
    out.write(line + '\n'); out.flush()
    if ' found yes ' in line: m += 1          # tau_m <= K; try one deeper at the same budget
    else: K += 1                               # exhaustive: no path of weight <= K survives m steps, tau_m >= K + 1; retry same m at K + 1
out.write(f'END after {time.time() - t0:.0f}s\n'); out.close()
