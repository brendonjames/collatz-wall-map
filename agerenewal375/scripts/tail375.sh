cd /tmp/w375
run() { ./agemc TAIL $1 $2 $3 $4 100000 30000 $5 > TAIL_$1_A$4.txt; echo "TAIL $1 A$4 done" >> taildone.txt; }
run 9 8 4 99 11 &
run 5 4 2 99 12 &
wait
run 9 8 4 0 13 &
run 5 4 2 0 14 &
wait
echo ALL >> taildone.txt
