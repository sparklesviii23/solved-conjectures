# r5_small.g : group-theoretic facts used in Proposition 5.1 (proof_r5.md), from the SmallGroups library.
# (a) non-abelian groups of order <= 31 with O_2 = 1: derived subgroup abelian? Sylow 2-subgroup cyclic?
# (b) non-abelian groups of order <= 16 with O_3 = 1: list.
out:=OutputTextFile("r5_small.txt",false);; SetPrintFormattingStatus(out,false);;
for n in [6..31] do for i in [1..NrSmallGroups(n)] do Q:=SmallGroup(n,i);
  if not IsAbelian(Q) and Size(PCore(Q,2))=1 then
    AppendTo(out,"a ",n," ",i," ",StructureDescription(Q)," derived_abelian=",IsAbelian(DerivedSubgroup(Q)),
      " syl2_cyclic=",IsCyclic(SylowSubgroup(Q,2))," syl3_cyclic=",IsCyclic(SylowSubgroup(Q,3)),"\n"); fi;
od; od;
for n in [6..16] do for i in [1..NrSmallGroups(n)] do Q:=SmallGroup(n,i);
  if not IsAbelian(Q) and Size(PCore(Q,3))=1 then
    AppendTo(out,"b ",n," ",i," ",StructureDescription(Q)," derived_abelian=",IsAbelian(DerivedSubgroup(Q)),"\n"); fi;
od; od;
CloseStream(out); QUIT;
