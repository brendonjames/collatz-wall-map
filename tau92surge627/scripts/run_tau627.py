# Build 591: copied verbatim from tau92push565/scripts/run_tau565.py (read-only).
# Build 565 driver: push tau_m* from (89, 54) with freecap565.c (k <= 5 exact tables + checkpointed cones), compiled in /tmp.
# Same chaining as 564: SAT(m, K) found yes -> tau_m <= K, go to m + 1 at the same K; found no (all cones exhausted) -> tau_m >= K + 1,
# retry m at K + 1; found open (wall reached) -> the cone checkpoint keeps every finished cone, the run is tagged OPEN.
#   python3 -I -B run_tau565.py BINARY USE6 M_START K_START WALL_SECONDS LOG CKPT_DIR
import sys, subprocess, time, os
binp, use6, m, K, wall, log, ckd = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), sys.argv[6], sys.argv[7]
t0 = time.time(); out = open(log, 'a')
while True:
    left = wall - (time.time() - t0)
    if left < 5: out.write('WALL reached\n'); break
    ck = os.path.join(ckd, f'cones_m{m}_K{K}.txt')
    r = subprocess.run([binp, 'cert6', use6, str(left), ck, str(m), str(K)], capture_output=True, text=True)
    line = [l for l in r.stdout.split('\n') if l.startswith('m ')][0]
    out.write(line + '\n'); out.flush()
    if ' found yes ' in line: m += 1
    elif ' found no ' in line: K += 1
    else: break
out.write(f'END after {time.time() - t0:.0f}s\n'); out.close()
