QIDX:=[1..7];; OUTF:="r5_v16_a.txt";;
# r5_v16.g : every solvable core pair with |F(G):Z(G)| = 16 and G/F(G) non-abelian (proof_r5.md, Theorem 4.2).
# For each conjugacy class of solvable non-abelian subgroups Qbar of Sp(4,2) with no nonzero invariant
# isotropic subspace, each extension X of V = F_2^4 by Qbar (GAP Extensions), and each cyclic quotient A/K
# of the Schur multiplier A = M(X) (from a Schur cover R -> X), the group G = R/K is built; the blocks of
# the core groups among them are written in r2r_core2.g format. Set DRY:=true to list the groups only.
Read("r5_lib.g");
if not IsBound(DRY) then DRY:=false; fi;
if not IsBound(OUTF) then OUTF:="r5_v16.txt"; fi;
S:=Sp(4,2);; form:=InvariantBilinearForm(S).matrix;;
Aniso:=function(Q)
  local M,subs;
  M:=GModuleByMats(GeneratorsOfGroup(Q),GF(2));
  subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=4 or ForAny(b,u->ForAny(b,w->u*form*w<>0*Z(2))));
end;;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
qs:=Filtered(List(ConjugacyClassesSubgroups(S),Representative),
      Q->IsSolvableGroup(Q) and not IsAbelian(Q) and Aniso(Q));;
AppendTo(out,"# anisotropic solvable non-abelian Qbar in Sp(4,2): ",List(qs,StructureDescription),"\n");
if not IsBound(QIDX) then QIDX:=[1..Length(qs)]; fi;
for Q in qs{QIDX} do
  iso:=IsomorphismPcGroup(Q); P:=Image(iso);
  M:=GModuleByMats(List(Pcgs(P),x->PreImagesRepresentative(iso,x)),GF(2));
  exts:=Extensions(P,M);
  for ix in [1..Length(exts)] do
    XX:=exts[ix]; epi:=EpimorphismSchurCover(XX); pr:=IsomorphismPermGroup(Source(epi)); R:=Image(pr); A:=Image(pr,Kernel(epi));
    Ks:=Filtered(List(ConjugacyClassesSubgroups(A),Representative),K->K<>A and IsCyclic(A/K));
    AppendTo(out,"# Qbar=",StructureDescription(Q)," ext ",ix,"/",Length(exts)," |X|=",Size(XX),
      " M(X)=",AbelianInvariants(A)," cyclic quotients=",Length(Ks),"\n");
    for K in Ks do
      G:=Image(IsomorphismPcGroup(R/K)); ci:=CoreInfo(G);
      AppendTo(out,"#   |G|=",Size(G)," |Z|=",ci.Z," |F/Z|=",ci.FZ," core=",ci.core," Q=",ci.Q,"\n");
      if ci.core and ci.FZ=16 and not DRY then
        WriteBlocks(G,Concatenation(StructureDescription(Q),"_ext",String(ix),"_|G|",String(Size(G))),out);
      fi;
    od;
  od;
od;
CloseStream(out); QUIT;
