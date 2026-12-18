#!/bin/bash
# E1: one-trit-past-ridge caps T_(d+1)[exact d] (mu = 3^d + 2 and 3^d - 2 mod 3^(d+1); negatives are mirrors) and the ridge
# mu = 2 at the same n and N, with the fast engine conv426.  Output: raw/E1_caps.txt
out=/mnt/project-files/allones426/raw/E1_caps.txt; : > $out
for d in 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
  n=$((d+1)); p=$((3**d)); N=256
  [ $n -ge 13 ] && N=128; [ $n -ge 14 ] && N=64; [ $n -ge 15 ] && N=32; [ $n -ge 16 ] && N=8
  echo "# d $d n $n N $N" >> $out
  OMP_NUM_THREADS=4 /tmp/conv426 $n $N 2 $((p+2)) $((p-2)) >> $out
done
echo DONE >> $out
