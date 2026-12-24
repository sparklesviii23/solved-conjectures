N:=1944;; LO:=1;; HI:=NrSmallGroups(1944);; OUTF:="r4_scan_1944.txt";;
# r4_scan.g : prefilter + exact core test for SmallGroup(N,i), i in [LO..HI]; set N, LO, HI, OUTF first.
# Prefilter (necessary for a core pair with G/F(G) non-abelian, proof_r4.md Lemma 3.1):
#   Z(G) cyclic, Z(G) <= F = F(G), Z(F) = Z(G), |F/Z| a square > 1, G/F non-abelian.
# Exact core test on survivors: every abelian normal subgroup of G is central.
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
t0:=Runtime();; npre:=0;;
for i in [LO..HI] do
  G:=SmallGroup(N,i); ZG:=Centre(G);
  if IsCyclic(ZG) then
    F:=FittingSubgroup(G);
    if Size(F)<Size(G) and IsSubset(F,ZG) and Size(Centre(F))=Size(ZG) then
      q:=Size(F)/Size(ZG);
      if q>1 and RootInt(q)^2=q and not IsAbelian(G/F) then
        npre:=npre+1;
        if ForAll(NormalSubgroups(G),M->not IsAbelian(M) or IsSubset(ZG,M)) then
          AppendTo(out,N," ",i,"\n");
        fi;
      fi;
    fi;
  fi;
od;
AppendTo(out,"done ",LO," ",HI," prefilter=",npre," ms=",Runtime()-t0,"\n");
CloseStream(out); QUIT;
