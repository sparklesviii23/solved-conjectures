#!/bin/sh
# tgen.sh A B C P Q R : Singular syzygies of the family-T ideal (generator order h1..h6 of answer.md)
A=$1;B=$2;C=$3;P=$4;Q=$5;R=$6
n1=$((B*(C+Q)+P*(Q+1))); n2=$((A*P*(Q+1)+B*(Q*(R-1)-1))); n3=$((A*(C+Q)-Q*(R-1)+1)); n4=$((A*P*(C-1)+B*C*(R-1)+B+P*R))
echo "T A=$A B=$B C=$C P=$P Q=$Q R=$R : $n1 $n2 $n3 $n4"
./resol.sh "$n1,$n2,$n3,$n4" "x1^$A-x2*x3^$B, x1*x2^$C-x3^$P*x4^$Q, x1^$R*x2^($C-1)-x4^($Q+1), x1^($R-1)*x3^$P-x2*x4, x1^($R-2)*x3^(2*$P)*x4^($Q-1)-x2^($C+1), x1^($A-$R+1)*x4-x3^($P+$B)"
