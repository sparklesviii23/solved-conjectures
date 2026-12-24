#!/bin/sh
# betti.sh g1 g2 ... : Betti numbers of K[H] (char 0) via Singular toric ideal + mres
TMPF=$(mktemp -t bettiXXXX).sing; n=$#; gens=$(echo "$@" | tr ' ' ',')
cat > $TMPF <<EOS
LIB "toric.lib";
intmat A[1][$n] = $gens;
ring r0 = 0, (x(1..$n)), dp;
ideal I0 = toric_ideal(A, "hs");
ring r = 0, (x(1..$n)), wp($gens);
ideal I = fetch(r0, I0);
I = minbase(I);
resolution re = mres(I, 0);
list L = re; string s2 = "1"; int i;
for (i = 1; i <= size(L); i++) { if (size(L[i]) > 0) { s2 = s2 + " " + string(ncols(L[i])); } }
print("BETTI " + s2);
quit;
EOS
Singular -q $TMPF
