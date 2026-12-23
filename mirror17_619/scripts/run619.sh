#!/bin/bash
# Build 619: negative decade 17 of the half tube, xi in (-10^17, -10^16], in nine slices of 10^16 cells, one line block per slice,
# appended to raw/E3_neg_d17.txt (checkpoint: a slice is done once its 'champion' line is there; a restart skips done slices).
# engine: scripts/sievedz619.c = halftubedec18_588/scripts/sievedz588.c byte for byte, compiled to /tmp/b619_w/sz.
R=$(cd "$(dirname "$0")/../raw" && pwd); E=/tmp/b619_w/sz; export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}; WALL=${WALL:-3000}
start=$(date +%s)
for k in 1 2 3 4 5 6 7 8 9; do
  lo=$(python3 -I -B -c "print($k * 10**16)"); hi=$(python3 -I -B -c "print(($k + 1) * 10**16 - 1)")
  grep -q "^NEG range $lo $hi " $R/E3_neg_d17.txt 2>/dev/null && continue
  left=$((WALL - ($(date +%s) - start))); [ $left -lt 60 ] && { echo "WALL before slice $k" >> $R/E3_neg_d17.log; break; }
  t0=$(date +%s); TUBE_NEG=1 timeout $left $E $lo $hi 0 > /tmp/b619_w/slice.txt 2>> /tmp/b619_w/err.txt
  if grep -q '^champion' /tmp/b619_w/slice.txt; then cat /tmp/b619_w/slice.txt >> $R/E3_neg_d17.txt; echo "slice $k done in $(( $(date +%s) - t0 )) s" >> $R/E3_neg_d17.log
  else echo "slice $k cut by the wall after $(( $(date +%s) - t0 )) s" >> $R/E3_neg_d17.log; break; fi
done
