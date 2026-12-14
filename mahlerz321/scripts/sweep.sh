#!/bin/bash
cd /tmp/b321
R=/mnt/project-files/mahlerz321/raw
for c in 0 1; do
  ./znumber321 1 9 $c > $R/E2_z_c${c}_d1.txt
  for d in 2 3 4 5 6 7 8 9 10; do
    lo=$(python3 -c "print(10**($d-1))"); hi=$(python3 -c "print(10**$d - 1)")
    if [ $c = 1 ] && [ $d -gt 9 ]; then continue; fi
    s=$(date +%s.%N); ./znumber321 $lo $hi $c > $R/E2_z_c${c}_d$d.txt; e=$(date +%s.%N); echo "wall $(echo "$e - $s" | bc)" >> $R/E2_z_c${c}_d$d.txt
  done
done
