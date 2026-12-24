# r6_small_tops.g : data for proof_r6.md Proposition 4.3 (Conjecture 2.3 up to order 8000).
# (1) PQT (r6_pqt.g) for S3 x C4, S3 x S3, S3 x D10, and the order-16 tops of Sp(4,3) with non-trivial multiplier.
# (2) For S3 x S3 and S3 x D10 acting anisotropically on F_2^6 = X (+) Y (X the natural S3-plane, Y a faithful
#     anisotropic module of the second factor, or X (x) X' for S3 x S3), and for the order-16 tops Qbar of Sp(4,3):
#     which subgroups of index 2 fix a Lagrangian (an invariant isotropic subspace of half dimension).
Read("r6_pqt.g");
out:=OutputTextFile("r6_small_tops.txt",false);; SetPrintFormattingStatus(out,false);;
Summ:=function(r)
  if r.pass then return Concatenation("PASS g=",String(r.g)," s=",String(r.s)); fi;
  if not IsBound(r.hits) then return Concatenation("FAIL ",r.why); fi;
  return Concatenation("FAIL ",String(List(r.hits,h->[h.chi0,h.Nhits,h.Ahits])));
end;;
for Q in [DirectProduct(SymmetricGroup(3),CyclicGroup(4)), DirectProduct(SymmetricGroup(3),SymmetricGroup(3)),
          DirectProduct(SymmetricGroup(3),DihedralGroup(10))] do
  P:=Image(IsomorphismPcGroup(Q));
  for x in PQT(P) do AppendTo(out,"PQT ",StructureDescription(P)," ",x[1]," : ",Summ(x[2]),"\n"); od;
od;
LagFixers:=function(Q,p,form)  # index-2 subgroups of the matrix group Q fixing a Lagrangian
  local res,H,M,subs,d;
  d:=Length(form); res:=[];
  for H in Filtered(List(ConjugacyClassesSubgroups(Q),Representative),H->Index(Q,H)=2) do
    M:=GModuleByMats(GeneratorsOfGroup(H),GF(p)); subs:=MTX.BasesSubmodules(M);
    if ForAny(subs,b->Length(b)=d/2 and ForAll(b,u->ForAll(b,w->u*form*w=0*Z(p)))) then
      Add(res,StructureDescription(H)); fi;
  od;
  return res;
end;;
# S3 x S3 and S3 x D10 inside Sp(6,2): build block-diagonal matrices
s3:=SL(2,2);; f2:=[[0,1],[1,0]]*Z(2);;
S42:=Sp(4,2);; f4:=InvariantBilinearForm(S42).matrix;;
Aniso:=function(Q,p,form)
  local M,subs,d;
  d:=Length(form); M:=GModuleByMats(GeneratorsOfGroup(Q),GF(p)); subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=d or ForAny(b,u->ForAny(b,w->u*form*w<>0*Z(p))));
end;;
form6:=DirectSumMat(f2,f4);;
for Y in Filtered(List(ConjugacyClassesSubgroups(S42),Representative),
         H->(StructureDescription(H) in ["D10","S3"]) and Aniso(H,2,f4)) do
  gens:=Concatenation(List(GeneratorsOfGroup(s3),g->DirectSumMat(g,One(Y))),
                      List(GeneratorsOfGroup(Y),h->DirectSumMat(One(s3),h)));
  Q:=Group(gens);
  AppendTo(out,"Sp(6,2): S3 x ",StructureDescription(Y)," on X+Y aniso=",Aniso(Q,2,form6),
    " index-2 subgroups fixing a Lagrangian: ",LagFixers(Q,2,form6),"\n");
od;
# S3 x S3 on X (+) (X (x) X'): first factor acts on X and on X (x) X', second only on X'
xx:=List(GeneratorsOfGroup(s3),g->DirectSumMat(g,KroneckerProduct(g,One(s3))));;
yy:=List(GeneratorsOfGroup(s3),h->DirectSumMat(One(s3),KroneckerProduct(One(s3),h)));;
Q:=Group(Concatenation(xx,yy));; form6b:=DirectSumMat(f2,KroneckerProduct(f2,f2));;
AppendTo(out,"Sp(6,2): S3 x S3 on X + X(x)X' order=",Size(Q)," aniso=",Aniso(Q,2,form6b),
  " index-2 subgroups fixing a Lagrangian: ",LagFixers(Q,2,form6b),"\n");
# order-16 tops of Sp(4,3) with non-trivial multiplier
S43:=Sp(4,3);; f43:=InvariantBilinearForm(S43).matrix;;
for Q in Filtered(List(ConjugacyClassesSubgroups(S43),Representative),
         H->Size(H)=16 and not IsAbelian(H) and Aniso(H,3,f43)) do
  P:=Image(IsomorphismPcGroup(Q));
  AppendTo(out,"Sp(4,3): ",StructureDescription(Q)," M=",AbelianInvariantsMultiplier(Q),
    " index-2 subgroups fixing a Lagrangian: ",LagFixers(Q,3,f43),"\n");
  for x in PQT(P) do AppendTo(out,"   PQT ",x[1]," : ",Summ(x[2]),"\n"); od;
od;
CloseStream(out); QUIT;
