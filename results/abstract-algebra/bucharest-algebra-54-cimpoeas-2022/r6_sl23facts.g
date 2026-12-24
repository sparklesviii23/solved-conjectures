# r6_sl23facts.g : facts about SL(2,3) used in proof_r6.md Theorem 2.3 (output r6_sl23facts.txt).
Q:=SL(2,3);; irr:=Irr(Q);; lin:=LinearCharacters(Q);; z:=-One(Q);;
out:=OutputTextFile("r6_sl23facts.txt",false);; SetPrintFormattingStatus(out,false);;
AppendTo(out,"degrees ",List(irr,x->x[1]),"\n");
AppendTo(out,"stabilisers in Lin ",List(irr,x->Number(lin,m->m*x=x)),"\n");
AppendTo(out,"value at -1 divided by degree ",List(irr,x->(z^x)/x[1]),"\n");
for H in List(ConjugacyClassesSubgroups(Q),Representative) do
  if Size(H)<Size(Q) then
    pi:=InducedClassFunction(TrivialCharacter(H),Q);
    AppendTo(out,"|H|=",Size(H)," ",StructureDescription(H)," Ind 1 = ",List(irr,x->ScalarProduct(pi,x)),
      " contains a linear char <> 1 or the degree-3 char: ",
      ForAny(irr,x->x<>irr[1] and (x[1]=1 or x[1]=3) and ScalarProduct(pi,x)>0),"\n");
  fi;
od;
CloseStream(out); QUIT;
