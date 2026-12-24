# r5_2O_Q.g : Q-level data for the binary octahedral group Q = 2.S4^- = SmallGroup(48,28) (proof_r5.md, Section 3).
# Prints the character degrees, and for each class of cyclic subgroups C (order n) the vectors
# Ind_C^Q delta (delta in Lin(C)) in the basis Irr(Q). Output -> r5_2O_Q.txt
Q:=SmallGroup(48,28);; irr:=Irr(Q);;
out:=OutputTextFile("r5_2O_Q.txt",false);; SetPrintFormattingStatus(out,false);;
AppendTo(out,"Q ",StructureDescription(Q)," Sylow2=",StructureDescription(SylowSubgroup(Q,2)),"\n");
AppendTo(out,"D ",List(irr,x->x[1]),"\n");
AppendTo(out,"F ",List(irr,x->Size(KernelOfCharacter(x))=1),"\n");
for cc in ConjugacyClassesSubgroups(Q) do
  C:=Representative(cc);
  if IsCyclic(C) then
    # type of a generator: order and the class sizes (distinguishes the two kinds of C4)
    g:=MinimalGeneratingSet(C); if g=[] then g:=[One(Q)]; fi;
    for d in LinearCharacters(C) do
      AppendTo(out,"C ",Size(C)," ",Size(ConjugacyClass(Q,g[1]))," ",
        List(irr,x->ScalarProduct(InducedClassFunction(d,Q),x)),"\n");
    od;
  fi;
od;
CloseStream(out); QUIT;
