P:=3;; NN:=2;; SIZES:=[160,192];; OUTF:="r6_h81_192.txt";;
# r6_heis.g : split core groups p^{1+2n}_+ : Qbar (|Z| = p) for the solvable non-abelian subgroups Qbar of
# Sp(2n,p) with no invariant isotropic subspace, built inside the stabiliser of e1 in Sp(2n+2,p)
# (its p-core is p^{1+2n}_+, with quotient Sp(2n,p)). Parameters: P, NN, SIZES (list of |Qbar| to do),
# OUTF. Blocks are written by BlockData6 (r6_lib.g). Groups that are not core groups are reported only.
Read("r6_lib.g");
S:=Sp(2*NN+2,P);; v:=Concatenation([1],List([1..2*NN+1],i->0))*One(GF(P));;
K:=Stabilizer(S,v,OnRight);; R:=PCore(K,P);;
hom:=NaturalHomomorphismByNormalSubgroup(K,R);; img:=ImagesSource(hom);;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
AppendTo(out,"# |R|=",Size(R)," |K/R|=",Size(img),"\n");
cls:=Filtered(List(ConjugacyClassesSubgroups(img),Representative),
       Q->Size(Q) in SIZES and IsSolvableGroup(Q) and not IsAbelian(Q));;
for Q in cls do
  G:=Image(IsomorphismPcGroup(PreImagesSet(hom,Q)));
  ci:=CoreInfo(G);
  AppendTo(out,"# Qbar=",StructureDescription(Q)," |G|=",Size(G)," core=",ci.core," |F/Z|=",ci.FZ,"\n");
  if ci.core and ci.FZ=P^(2*NN) then
    t0:=Runtime();
    BlockData6(G,Concatenation("H",String(P),"_",String(NN),"_",StructureDescription(Q)),out);
    AppendTo(out,"# time ",Int((Runtime()-t0)/1000)," s\n");
  fi;
od;
CloseStream(out); QUIT;
