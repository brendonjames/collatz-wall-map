#!/bin/bash
OUT=/mnt/project-files/sparsehalf387/raw
s=$(date +%s.%N); /tmp/w387/sparse 22 0 6 > $OUT/E1_halfopen_K22.txt; e=$(date +%s.%N)
echo "wall $(python3 -c "print(round($e-$s,1))") s" >> $OUT/E1_halfopen_K22.txt
s=$(date +%s.%N); /tmp/w387/sparseC 17 1 6 > $OUT/E1_closed_K17.txt; e=$(date +%s.%N)
echo "wall $(python3 -c "print(round($e-$s,1))") s" >> $OUT/E1_closed_K17.txt
echo done > /tmp/w387/run22.done
#!/bin/bash
OUT=/mnt/project-files/sparsehalf387/raw
s=$(date +%s.%N); /tmp/w387/sparseC 20 1 6 > $OUT/E1_closed_K20.txt; e=$(date +%s.%N)
echo "wall $(python3 -c "print(round($e-$s,1))") s" >> $OUT/E1_closed_K20.txt
echo done > /tmp/w387/runC.done
