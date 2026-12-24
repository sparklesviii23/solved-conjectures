# r6_qdeg81.g : the degrees of the members of C(Q) (r6_qtest.g) for the tops of r6_tops81.txt with
# |Q| <= 400, non-empty C(Q) and no Lagrangian/non-Lagrangian candidate. Output r6_qdeg81.txt.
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
out:=OutputTextFile("r6_qdeg81.txt",false);; SetPrintFormattingStatus(out,false);;
for i in [9,17,18,20,26,28,30,31,32,33,34,38] do
  Q:=Image(IsomorphismPcGroup(qs[i])); d:=A1Data(Q);
  AppendTo(out,i," |Q|=",Size(Q)," s=",d.s," degC=",d.degC," lag=",d.lag," nonlag=",d.nonlag,"\n");
od;
CloseStream(out); QUIT;
