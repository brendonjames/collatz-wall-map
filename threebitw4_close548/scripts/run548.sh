#!/bin/bash
# Build 548 E1: K = 16 three-bit weight-4 stage A, all 64 chunks, one process per chunk (a finished chunk is skipped on rerun).
# Chunk lines -> raw/E1_K16_chunks_all.txt, survivors -> raw/E1_K16_surv_all.txt (SURV lines tagged by the chunk header line).
R=$(cd "$(dirname "$0")/../raw" && pwd); B=/tmp/sj548; J=/home/user/work/nafpoly487/raw/E2_J3_residues.txt
[ -f "$J" ] || J=$(dirname "$0")/../../nafpoly487/raw/E2_J3_residues.txt
touch $R/E1_K16_chunks_all.txt
for c in $(seq 0 63); do
  grep -q "^CHUNK $c/64 " $R/E1_K16_chunks_all.txt && continue
  echo "# chunk $c" >> $R/E1_K16_surv_all.txt
  OMP_NUM_THREADS=${THREADS:-4} $B 16 $J 64 $c $((c + 1)) $R/E1_K16_surv_all.txt | grep "^CHUNK" >> $R/E1_K16_chunks_all.txt
done
echo "DONE548 $(date -u +%H:%M:%S)" >> $R/E1_K16_chunks_all.txt
