#!/bin/sh
k=$1; A=$((9*k+4)); B=$((9*k+5))
r=$(/tmp/agetube307 9 3 4 $A $B ${TMAX:-3000000} 0 | grep -E "^(EXTINCT|ALIVE)" | head -1)
echo "$k $A $B $r"
