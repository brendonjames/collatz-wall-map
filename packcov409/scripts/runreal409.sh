#!/bin/sh
# E1 real snapshots (Build 409): windowtube375 (compiled from 375's source into /tmp/w409/wt) streams exact piece dumps with full H
# into realcov409.py; three families as in 375.
S=/mnt/project-files/packcov409/scripts; R=/mnt/project-files/packcov409/raw; cd /tmp/w409
while [ ! -f /tmp/w409/e1done.txt ]; do sleep 20; done
for f in r5 r32; do rm -f $f; mkfifo $f; done
PROG=/tmp/w409/prog5 python3 -I -B $S/realcov409.py 5 2 < r5 > $R/E1_real_B5_108252.txt 2>&1 &
PROG=/tmp/w409/prog32 python3 -I -B $S/realcov409.py 9 3 < r32 > $R/E1_real_B32_454000.txt 2>&1 &
: 4171 already done
OMP_NUM_THREADS=1 DUMPT=1000 DUMPT2=400000 DUMPMOD=4000 DUMPF=r5 ./wt 5 2 2 108252 108253 400001 128 0 > /dev/null 2>&1 &
OMP_NUM_THREADS=1 DUMPT=1000 DUMPT2=200000 DUMPMOD=2000 DUMPF=r32 ./wt 9 3 4 454000 454001 200001 128 0 > /dev/null 2>&1 &
: 4171 already done
wait; echo REALDONE > /tmp/w409/realdone.txt
