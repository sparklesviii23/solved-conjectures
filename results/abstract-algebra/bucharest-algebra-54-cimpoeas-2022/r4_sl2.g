# r4_sl2.g : non-abelian subgroups of Sp(2,p) = SL(2,p), p = 3, 5, 7, acting irreducibly on F_p^2
# (for dim 2 every line is isotropic, so "anisotropic" = irreducible).
out:=OutputTextFile("r4_sl2.txt",false);; SetPrintFormattingStatus(out,false);;
for p in [3,5,7] do
  S:=SL(2,p);
  for c in ConjugacyClassesSubgroups(S) do Q:=Representative(c);
    if IsSolvableGroup(Q) and not IsAbelian(Q) and
       MTX.IsIrreducible(GModuleByMats(GeneratorsOfGroup(Q),GF(p))) then
      AppendTo(out,"p=",p," |Q|=",Size(Q)," ",StructureDescription(Q)," met=",IsAbelian(DerivedSubgroup(Q)),
        " Op=",Size(PCore(Q,p))," M(Syl2)=",AbelianInvariantsMultiplier(SylowSubgroup(Q,2)),
        " Syl3cyc=",IsCyclic(SylowSubgroup(Q,3)),"\n");
    fi;
  od;
od;
CloseStream(out); QUIT;
