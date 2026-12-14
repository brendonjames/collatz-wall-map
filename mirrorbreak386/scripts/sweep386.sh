#!/bin/bash
# Build 386 E1: upper tube / negative k sweep, decade d = m in [10^(d-1), 10^d - 1]
OUT=/mnt/project-files/mirrorbreak386/raw
for d in $(seq 1 15); do
  lo=$(python3 -c "print(10**($d-1))"); hi=$(python3 -c "print(10**$d-1)")
  s=$(date +%s.%N)
  /tmp/w386/upperz $lo $hi 0 1 > $OUT/E1_upper_d$d.txt 2> $OUT/E1_upper_d${d}_ovf.txt
  e=$(date +%s.%N); echo "wall $(python3 -c "print(round($e-$s,1))") s" >> $OUT/E1_upper_d$d.txt
done
echo ALLDONE > /tmp/w386/sweep.done
