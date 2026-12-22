#!/bin/bash
# Build 550: full stage A at NF = 6 (W = 3, T = 18, mask 36, CP 1, E = 1) in 16 stripes STEP 16, OFFSET 0..15, prime 241 welded in.
# Each stripe appends its full summary block (and any STATE / CELL lines) to raw/E2_stageA_stripes.txt; finished stripes are skipped on rerun.
R=$(cd "$(dirname "$0")/../raw" && pwd); B=/tmp/sieve550; O=$R/E2_stageA_stripes.txt; touch $O
for off in $(seq 0 15); do
  grep -q "STEP 16 OFFSET $off:" $O && continue
  echo "=== stripe $off / 16 start $(date -u +%H:%M:%S)" >> $O
  OMP_NUM_THREADS=${THREADS:-2} $B 3 6 18 36 1 1 1 1 1 1 1 1 1 16:$off | grep -vE "^(joint|prime) " >> $O
done
echo "DONE550 $(date -u +%H:%M:%S)" >> $O
