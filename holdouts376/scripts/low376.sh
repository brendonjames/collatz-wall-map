# every fresh-birth cell [9k+4, 9k+5] inside [6, 32768], fixed engine, B = 128, cap 400000
cd /tmp/w376
k=1
while [ $((9*k+5)) -le 32768 ]; do
  c=$((9*k+4)); r=$(OMP_NUM_THREADS=1 ./wt 9 3 4 $c $((c+1)) 400000 128 0 2>/dev/null | grep -E "^(EXTINCT|ALIVE)")
  echo "$k $c $r" >> /tmp/w376/low_6_32768.txt; k=$((k+1))
done
echo LOWDONE >> /tmp/w376/low_6_32768.txt
