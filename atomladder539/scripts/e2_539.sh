#!/bin/bash
# Build 539 E2: twenty fresh decade-18 slices (width 1e15): ten starts x both tubes, THR 124, EMPTYCUT 1.
# Engine = d18sieve471's birthsieve471.c compiled unchanged to /tmp/w539/bs471 (gcc -O3 -march=native -fopenmp).
# Starts are disjoint from 471 (100, 225, ..., 850) and 499 (143, 230, ..., 926).  Budget stop at 17 minutes.
OUT=$(dirname "$0")/../raw
START=$(date +%s)
for s in 187 274 361 448 535 622 709 796 883 970; do
  for mir in 0 1; do
    lo=$(python3 -I -B -c "print($s*10**15)"); hi=$(python3 -I -B -c "print(($s+1)*10**15-1)")
    if [ $(( $(date +%s) - START )) -gt 1020 ]; then echo "BUDGET STOP before s=$s mir=$mir" >> $OUT/E2_log.txt; break 2; fi
    /tmp/w539/bs471 $lo $hi 124 0 0 1 $mir > $OUT/E2_s${s}_m${mir}.txt 2> $OUT/E2_s${s}_m${mir}_ovf.txt
    echo "s=$s mir=$mir done at $(( $(date +%s) - START )) s" >> $OUT/E2_log.txt
  done
done
echo ALLDONE >> $OUT/E2_log.txt
