QIDX:=[19,21];; MAXG:=12000;; OUTF:="r6_v81_2O.txt";;
# r6_v81.g : solvable core pairs with |F(G):Z(G)| = 81 for the tops QIDX of r6_tops81.txt (same order of
# ConjugacyClassesSubgroups(Sp(4,3)) as r6_tops81.g), groups of order <= MAXG. Output OUTF (r6_lib.g format).
Read("r6_lib.g");
S:=Sp(4,3);; form:=InvariantBilinearForm(S).matrix;;
Aniso:=function(Q)
  local M,subs;
  M:=GModuleByMats(GeneratorsOfGroup(Q),GF(3));
  subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=4 or ForAny(b,u->ForAny(b,w->u*form*w<>0*Z(3))));
end;;
qs:=Filtered(List(ConjugacyClassesSubgroups(S),Representative),
      Q->IsSolvableGroup(Q) and not IsAbelian(Q) and Aniso(Q));;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
for i in QIDX do
  CoreGroupsFromTop(qs[i],3,out,MAXG,Concatenation("T81_",String(i)));
od;
CloseStream(out); QUIT;
