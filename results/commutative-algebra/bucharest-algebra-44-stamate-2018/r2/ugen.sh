#!/bin/sh
# ugen.sh A L M N : Singular syzygies of the family-U ideal (generator order of answer.md)
A=$1;L=$2;M=$3;N=$4
n1=$((L*N+M+N-1)); n2=$((A*(M+1)+N-2)); n3=$((A*N*(L+1)-2*A-N+2)); n4=$((A*(L+1)*(M+1)-2*L-M-1))
echo "U A=$A L=$L M=$M N=$N : $n1 $n2 $n3 $n4"
./resol.sh "$n1,$n2,$n3,$n4" "x1^$A-x2*x3, x1^($A-1)*x2^$L-x3*x4, x1^($A-2)*x2*x3^$M-x4^$N, x1*x2^($L-1)*x4^($N-1)-x3^($M+1), x1^($A-1)*x3^$M-x2^$L*x4^($N-1), x1*x4-x2^($L+1)"
