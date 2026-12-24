#!/bin/zsh
# for each case: Singular computes Hilbert function of S/J(f) and dimension of singular locus
while read n d f; do
  if [ $n = 2 ]; then R="ring r=32003,(x,y,z),dp;"; else R="ring r=32003,(x,y,z,w),dp;"; fi
  echo "$R poly f=$f; ideal J=jacob(f); ideal G=std(J); int sd=dim(G); print(\"SD \"+string(sd)); 
  if(sd<=1){ setring r; int k; string out=\"HF\"; for(k=0;k<=3*($n+1)*($d-2)+10;k++){ out=out+\" \"+string(size(kbase(G,k))); } print(out);} quit;" | Singular -q 2>&1 | tr '\n' ' '
  echo " | $n $d"
done < $1
