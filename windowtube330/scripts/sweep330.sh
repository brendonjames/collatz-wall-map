#!/bin/bash
# usage: sweep330.sh p s a KLO KHI MULT OFF TMAX PAR OUT   -> cells [MULT*k+OFF, MULT*k+OFF+1], k=KLO..KHI
P=$1; S=$2; A=$3; KLO=$4; KHI=$5; MULT=$6; OFF=$7; TMAX=$8; PAR=$9; OUT=${10}
seq $KLO $KHI | xargs -P $PAR -I{} sh -c "c=\$(( $MULT*{}+$OFF )); r=\$(OMP_NUM_THREADS=1 /tmp/b330/windowtube330 $P $S $A \$c \$((c+1)) $TMAX 128 0 2>/dev/null | grep -E '^(EXTINCT|ALIVE)'); echo {} \$c \$r" > $OUT
