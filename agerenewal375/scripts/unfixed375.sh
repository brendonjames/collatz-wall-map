cd /tmp/w375
ulimit -v 3000000
for B in 1 2 3 5 7 16; do OMP_NUM_THREADS=1 BUGGY=1 STEPS=BUG454_$B.txt timeout 120 ./wt 9 3 4 454000 454001 30000 $B 0 > logbug_$B.txt 2>&1; echo "exit $?" >> logbug_$B.txt; done
echo BUGDONE > bugdone.txt
