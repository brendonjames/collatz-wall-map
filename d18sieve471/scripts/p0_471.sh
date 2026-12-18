#!/bin/bash
# Build 471 P0: mirror engine, plain (MODE 0) and range-legal (MODE 1, LAZY, EMPTYCUT), decades 1..16, against 386's upper tube.
# binary: /tmp/w471/bs471 compiled from scripts/birthsieve471.c (gcc -O3 -march=native -fopenmp)
OUT=/mnt/project-files/d18sieve471/raw
for d in $(seq 1 16); do
  lo=$(python3 -I -B -c "print(10**($d-1))"); hi=$(python3 -I -B -c "print(10**$d-1)")
  /tmp/w471/bs471 $lo $hi 999 0 0 0 1 > $OUT/P0_m0_d$d.txt 2> $OUT/P0_m0_d${d}_ovf.txt
  /tmp/w471/bs471 $lo $hi 999 1 1 1 1 > $OUT/P0_m1_d$d.txt 2> $OUT/P0_m1_d${d}_ovf.txt
done
echo ALLDONE > $OUT/P0_done.txt
