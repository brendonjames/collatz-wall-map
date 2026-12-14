#!/bin/bash
# usage: sweep346.sh BIN p s a KLO KHI MULT OFF TMAX PAR OUT   -> cells [MULT*k+OFF, MULT*k+OFF+1], k=KLO..KHI (330's sweeper with the binary as a parameter)
BIN=$1; P=$2; S=$3; A=$4; KLO=$5; KHI=$6; MULT=$7; OFF=$8; TMAX=$9; PAR=${10}; OUT=${11}
seq $KLO $KHI | xargs -P $PAR -I{} sh -c "c=\$(( $MULT*{}+$OFF )); r=\$(OMP_NUM_THREADS=1 $BIN $P $S $A \$c \$((c+1)) $TMAX 128 0 2>/dev/null | grep -E '^(EXTINCT|ALIVE)'); echo {} \$c \$r" > $OUT
