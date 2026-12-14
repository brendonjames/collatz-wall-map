# streams exact piece dumps (every 100 steps) into shared375.py; three families in parallel
S=/mnt/project-files/agerenewal375/scripts; R=/mnt/project-files/agerenewal375/raw; W=/tmp/w375
cd /tmp
python3 -I $S/shared375.py - 5 2 < $W/fifo5 > $R/E2_shared_B5_108252.txt 2>&1 &
python3 -I $S/shared375.py - 9 3 < $W/fifo32 > $R/E2_shared_B32_454000.txt 2>&1 &
python3 -I $S/shared375.py - 9 3 < $W/fifo41 > $R/E2_shared_B32_4171.txt 2>&1 &
cd $W
OMP_NUM_THREADS=1 DUMPSHORT=1 DUMPT=1000 DUMPT2=400000 DUMPMOD=100 DUMPF=fifo5 ./wt 5 2 2 108252 108253 400001 128 0 > /dev/null 2>&1 &
OMP_NUM_THREADS=1 DUMPSHORT=1 DUMPT=1000 DUMPT2=200000 DUMPMOD=100 DUMPF=fifo32 ./wt 9 3 4 454000 454001 200001 128 0 > /dev/null 2>&1 &
OMP_NUM_THREADS=1 DUMPSHORT=1 DUMPT=1000 DUMPT2=226000 DUMPMOD=100 DUMPF=fifo41 ./wt 9 3 4 4171 4172 226797 128 0 > /dev/null 2>&1 &
wait; echo SHRDONE > $W/shrdone.txt
