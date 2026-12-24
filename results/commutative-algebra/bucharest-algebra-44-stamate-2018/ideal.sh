#!/bin/sh
# ideal.sh g1 g2 g3 g4 : minimal binomial generators of I_H and Betti numbers (Singular, char 0)
TMPF=$(mktemp -t idlXXXX).sing; n=$#; gens=$(echo "$@" | tr ' ' ',')
cat > $TMPF <<EOS
LIB "toric.lib";
intmat A[1][$n] = $gens;
ring r0 = 0, (x(1..$n)), dp;
ideal I0 = toric_ideal(A, "hs");
ring r = 0, (x(1..$n)), wp($gens);
ideal I = fetch(r0, I0);
I = minbase(I);
print(I);
resolution re = mres(I, 0);
list L = re; string s2 = "1"; int i;
for (i = 1; i <= size(L); i++) { if (size(L[i]) > 0) { s2 = s2 + " " + string(ncols(L[i])); } }
print("BETTI " + s2);
print(L[size(L)]);
quit;
EOS
Singular -q $TMPF; rm -f $TMPF
