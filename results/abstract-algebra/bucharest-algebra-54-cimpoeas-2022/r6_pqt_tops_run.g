QMAX:=200;; OUTF:="r6_pqt_tops.txt";;
# r6_pqt_tops.g : PQT (r6_pqt.g) for the anisotropic solvable non-abelian subgroups of Sp(4,2) and Sp(4,3)
# of order <= QMAX, every cohomology class. Output OUTF: one line per (top, class).
Read("r6_pqt.g");
Aniso:=function(Q,p,form)
  local M,subs,d;
  d:=Length(form);
  M:=GModuleByMats(GeneratorsOfGroup(Q),GF(p));
  subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=d or ForAny(b,u->ForAny(b,w->u*form*w<>0*Z(p))));
end;;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
Summ:=function(r)
  if r.pass then return Concatenation("PASS g=",String(r.g)," s=",String(r.s)); fi;
  if not IsBound(r.hits) then return Concatenation("FAIL ",r.why); fi;
  return Concatenation("FAIL ",String(List(r.hits,h->[h.chi0,h.Nhits,h.Ahits])));
end;;
for p in [2,3] do
  S:=Sp(4,p); form:=InvariantBilinearForm(S).matrix;
  qs:=Filtered(List(ConjugacyClassesSubgroups(S),Representative),
        Q->Size(Q)<=QMAX and IsSolvableGroup(Q) and not IsAbelian(Q) and Aniso(Q,p,form));
  for Q in qs do
    P:=Image(IsomorphismPcGroup(Q)); t0:=Runtime();
    r:=PQT(P);
    for x in r do
      AppendTo(out,"Sp(4,",p,") ",Size(P)," ",StructureDescription(P)," metab=",IsAbelian(DerivedSubgroup(P)),
        " ",x[1]," : ",Summ(x[2]),"\n");
    od;
    AppendTo(out,"#  time ",Int((Runtime()-t0)/1000),"\n");
  od;
od;
CloseStream(out); QUIT;
