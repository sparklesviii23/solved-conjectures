# r6_tops81.g : all conjugacy classes of solvable non-abelian subgroups Qbar of Sp(4,3) with no nonzero
# invariant isotropic subspace (proof_r6.md). For each: order, structure, whether Qbar' is abelian, Sylow 2 and 3.
S:=Sp(4,3);; form:=InvariantBilinearForm(S).matrix;;
Aniso:=function(Q)
  local M,subs;
  M:=GModuleByMats(GeneratorsOfGroup(Q),GF(3));
  subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=4 or ForAny(b,u->ForAny(b,w->u*form*w<>0*Z(3))));
end;;
out:=OutputTextFile("r6_tops81.txt",false);; SetPrintFormattingStatus(out,false);;
cl:=ConjugacyClassesSubgroups(S);;
qs:=Filtered(List(cl,Representative),Q->IsSolvableGroup(Q) and not IsAbelian(Q) and Aniso(Q));;
for Q in qs do
  AppendTo(out,Size(Q)," ",StructureDescription(Q)," metab=",IsAbelian(DerivedSubgroup(Q)),
    " Syl2=",StructureDescription(SylowSubgroup(Q,2))," Syl3=",StructureDescription(SylowSubgroup(Q,3)),
    " M(Q)=",AbelianInvariantsMultiplier(Q),"\n");
od;
CloseStream(out); QUIT;
