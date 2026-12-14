#!/bin/sh
k=$1; A=$((5*k+2)); B=$((5*k+3))
r=$(timeout ${TO:-600} /tmp/b317/agetube307 5 2 2 $A $B ${TMAX:-3000000} 0 | grep -E "^(EXTINCT|ALIVE)" | head -1)
echo "$k $A $B ${r:-TIMEOUT}"
