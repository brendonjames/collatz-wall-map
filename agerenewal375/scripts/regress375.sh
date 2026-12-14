#!/bin/sh
cd /tmp/w375
job() { # name cmd...
  n=$1; shift; s=$(date +%s); "$@" > log_$n.txt 2>&1; echo "$n done $(( $(date +%s)-s ))s" >> regdone.txt; }
export OMP_NUM_THREADS=1
{
echo "ref454"; echo "ref4171"
for B in 1 2 3 5 7 16 37 128 223; do echo "w454_$B"; echo "w4171_$B"; done
} | xargs -P 4 -I{} sh -c '
n={}; cd /tmp/w375; s=$(date +%s)
case $n in
 ref454) ./st 9 3 4 454000 454001 30000 1 | awk "/^STEP/{print \$2,\$3,\$4}" > R_454.txt ;;
 ref4171) ./st 9 3 4 4171 4172 230000 1 | tee tail4171.txt | awk "/^STEP/{print \$2,\$3,\$4}" > R_4171.txt ;;
 w454_*) B=${n#w454_}; STEPS=W454_$B.txt ./wt 9 3 4 454000 454001 30000 $B 0 > log_$n.txt 2>&1 ;;
 w4171_*) B=${n#w4171_}; STEPS=W4171_$B.txt ./wt 9 3 4 4171 4172 230000 $B 0 > log_$n.txt 2>&1 ;;
esac
echo "$n done $(( $(date +%s)-s ))s" >> regdone.txt'
echo ALLDONE >> regdone.txt
