# E1.A: one-trit-past-ridge fibers T_(d+1)[exact depth d] (mu = 2+3^d and -2+3^d mod 3^(d+1); their negatives are mirrors),
# plus the ridge mu = 2 at the same n, for d = 2..12.
out=raw/E1_depth_exact.txt; : > $out
for d in 2 3 4 5 6 7 8 9 10 11 12; do
  n=$((d+1)); p=$((3**d)); N=256; [ $n -ge 11 ] && N=128; [ $n -ge 13 ] && N=64
  printf "%s\n%s\n%s\n" 2 $((2+p)) $((p-2)) > /tmp/x/mud$d.txt
  echo "# d $d n $n N $N" >> $out
  OMP_NUM_THREADS=${THR:-1} /tmp/x/tsup403 $n $N @/tmp/x/mud$d.txt >> $out
done
echo DONE >> $out
