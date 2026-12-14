cd /tmp/w375
for spec in "9 8 4" "5 4 2" "3 2 1"; do for A in 0 1 2 3 4 99; do
  set -- $spec; ./agemc POP $1 $2 $3 $A 1000000 200 800 $A > E1_POP_$1_A$A.txt
done; done
echo E1DONE > e1done.txt
cd /tmp/w375
for spec in "9 8 4" "5 4 2"; do set -- $spec; for A in 8 16 32; do ./agemc POP $1 $2 $3 $A 1000000 300 800 $A > E1_POP_$1_A$A.txt & done; wait; done
echo DONE > e1bdone.txt
