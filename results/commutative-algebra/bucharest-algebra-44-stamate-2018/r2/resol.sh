#!/bin/sh
# resol.sh "n1,n2,n3,n4" "g1,g2,..." : Singular minimal resolution of the ideal given by the
# listed generators (in variables x1..x4, weights n_i); prints the three differentials.
TMPF=$(mktemp -t resXXXX).sing
cat > $TMPF <<EOS
ring r = 0, (x1,x2,x3,x4), wp($1);
ideal I = $2;
module S = syz(I);
S = minbase(S);
print("NSYZ " + string(ncols(S)));
print(S);
module T = syz(S); T = minbase(T);
print("NSYZ2 " + string(ncols(T)));
print(T);
print("CHECK " + string(size(matrix(I)*matrix(S))) + " " + string(size(matrix(S)*matrix(T))));
quit;
EOS
Singular -q $TMPF; rm -f $TMPF
