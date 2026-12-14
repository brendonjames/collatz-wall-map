#!/bin/bash
# P0.2: sievedz334 vs znumber321, full histograms + Tmax + champion, every decade; half-open to 10^10, closed to 10^9
cd /tmp/b334
for c in 0 1; do
  for d in 1 2 3 4 5 6 7 8 9 10; do
    if [ $c = 1 ] && [ $d -gt 9 ]; then continue; fi
    if [ $d = 1 ]; then lo=1; else lo=$(python3 -c "print(10**($d-1))"); fi; hi=$(python3 -c "print(10**$d - 1)")
    a=$(./sievedz334 $lo $hi $c | sed -n '1p;2p' | sed 's/ nodes [0-9]*//')
    ca=$(./sievedz334 $lo $hi $c | sed -n 3p | awk '{print $2}')
    if [ $d -le 9 ]; then
      b=$(./znumber321 $lo $hi $c | sed -n '1p;2p'); cb=$(./znumber321 $lo $hi $c | sed -n 3p | awk '{print $2}')
    else
      b=$(cat /mnt/project-files/mahlerz321/raw/E2_z_c${c}_d$d.txt | sed -n '1p;2p'); cb=$(sed -n 3p /mnt/project-files/mahlerz321/raw/E2_z_c${c}_d$d.txt | awk '{print $2}')
    fi
    if [ "$a" = "$b" ] && [ "$ca" = "$cb" ]; then s=MATCH; else s=DIFFER; fi
    echo "closed=$c decade=$d [$lo,$hi]: $s  Tmax $(echo "$a" | head -1 | awk '{print $7}') champion(sieve) $ca champion(321) $cb"
  done
done
