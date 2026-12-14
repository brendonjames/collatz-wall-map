#!/bin/bash
# Build 386 E1b: (i) the lower ladder rerun with the same binary (MIR = 0), d = 1..15; (ii) upper d = 16, 17
OUT=/mnt/project-files/mirrorbreak386/raw
for d in $(seq 1 15); do
  lo=$(python3 -c "print(10**($d-1))"); hi=$(python3 -c "print(10**$d-1)")
  /tmp/w386/upperz $lo $hi 0 0 > $OUT/E1_lower_d$d.txt 2> $OUT/E1_lower_d${d}_ovf.txt
done
for d in 16 17; do
  lo=$(python3 -c "print(10**($d-1))"); hi=$(python3 -c "print(10**$d-1)")
  s=$(date +%s.%N)
  /tmp/w386/upperz $lo $hi 0 1 > $OUT/E1_upper_d$d.txt 2> $OUT/E1_upper_d${d}_ovf.txt
  e=$(date +%s.%N); echo "wall $(python3 -c "print(round($e-$s,1))") s" >> $OUT/E1_upper_d$d.txt
done
echo ALLDONE > /tmp/w386/sweep2.done
