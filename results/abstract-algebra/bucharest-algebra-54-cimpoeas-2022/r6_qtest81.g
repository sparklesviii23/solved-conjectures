# r6_qtest81.g : Q-level atom test (r6_qtest.g) for every top of r6_tops81.txt. Output r6_qtest81.txt.
Read("r6_qtest.g");
S:=Sp(4,3);; form:=InvariantBilinearForm(S).matrix;;
Aniso:=function(Q)
  local M,subs;
  M:=GModuleByMats(GeneratorsOfGroup(Q),GF(3));
  subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=4 or ForAny(b,u->ForAny(b,w->u*form*w<>0*Z(3))));
end;;
qs:=Filtered(List(ConjugacyClassesSubgroups(S),Representative),
      Q->IsSolvableGroup(Q) and not IsAbelian(Q) and Aniso(Q));;
out:=OutputTextFile("r6_qtest81.txt",false);; SetPrintFormattingStatus(out,false);;
for i in [1..Length(qs)] do
  Q:=Image(IsomorphismPcGroup(qs[i]));
  if Size(Q)<=400 then
    d:=A1Data(Q);
    AppendTo(out,i," |Q|=",Size(Q)," ",StructureDescription(Q)," metab=",IsAbelian(DerivedSubgroup(Q)),
      " s=",d.s," |C|=",d.nC," lag=",d.lag," nonlag=",d.nonlag,"\n");
  fi;
od;
CloseStream(out); QUIT;
