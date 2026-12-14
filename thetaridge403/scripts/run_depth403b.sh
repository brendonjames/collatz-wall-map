# continuation of run_depth403.sh for d = 10, 11 (mu = 2 dropped at n >= 11 to save time; the ridge comparison uses n <= 10)
out=raw/E1_depth_exact.txt
for d in 10 11; do
  n=$((d+1)); p=$((3**d)); N=128
  printf "%s\n%s\n" $((2+p)) $((p-2)) > /tmp/x/mud$d.txt
  echo "# d $d n $n N $N" >> $out
  OMP_NUM_THREADS=${THR:-1} /tmp/x/tsup403 $n $N @/tmp/x/mud$d.txt >> $out
done
echo DONE >> $out
