# r6_lib.g : shared GAP code for round 6 (proof_r6.md). Uses r5_lib.g (CoreInfo, MonVecsZ).
# BlockData6(G): for every faithful central block of G containing a non-monomial character:
#   degs, nonmon flags, orbit index of each character under Lambda = Lin(G/N) (N = preimage of (G/F)'),
#   stabiliser orders in Lambda, e = <psi_N, eta> (eta a constituent of psi_N), and all monomial vectors
#   of the block (characters Ind_T^G nu with Z(G) <= T, nu linear).
# Output lines: "G name", "B degs", "N nonmon", "O orbit ids", "S stab sizes", "E e values", "M vec".
Read("r5_lib.g");
BlockData6:=function(G,name,out)
  local Z,F,hom,N,irr,r,mons,nonmon,fn,keys,kset,blk,b,I,lin,stab,orb,e,m,i,rr,eta,irrN;
  Z:=Centre(G); F:=FittingSubgroup(G); hom:=NaturalHomomorphismByNormalSubgroup(G,F);
  N:=PreImagesSet(hom,DerivedSubgroup(ImagesSource(hom)));
  irr:=Irr(G); r:=Length(irr); mons:=MonVecsZ(G,irr);
  nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
  fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
  keys:=List(irr,x->List(GeneratorsOfGroup(Z),z->(z^x)/x[1])); kset:=Set(keys);
  blk:=List(keys,k->Position(kset,k));
  lin:=Filtered(LinearCharacters(G),m->IsSubset(KernelOfCharacter(m),N));
  irrN:=Irr(N);
  AppendTo(out,"G ",name," |G|=",Size(G)," |Z|=",Size(Z)," |F/Z|=",Size(F)/Size(Z),
    " Q=",StructureDescription(G/F)," |Lin(Q)|=",Length(lin),"\n");
  for b in Set(blk{fn}) do
    I:=Filtered([1..r],j->blk[j]=b);
    stab:=List(I,j->Number(lin,m->m*irr[j]=irr[j]));
    orb:=List(I,j->Minimum(List(lin,m->Position(irr,m*irr[j]))));
    e:=List(I,function(j) rr:=RestrictedClassFunction(irr[j],N);
         eta:=First(irrN,x->ScalarProduct(rr,x)<>0); return ScalarProduct(rr,eta); end);
    AppendTo(out,"B ",List(irr{I},x->x[1]),"\n");
    AppendTo(out,"N ",List(I,j->j in nonmon),"\n");
    AppendTo(out,"O ",orb,"\n");
    AppendTo(out,"S ",stab,"\n");
    AppendTo(out,"E ",e,"\n");
    for m in mons do
      if IsSubset(I,Filtered([1..r],j->m[j]>0)) then AppendTo(out,"M ",m{I},"\n"); fi;
    od;
  od;
end;;
# CoreGroupsFromTop(Q, p, out, maxG): Q a matrix group in Sp(2n,p) (no invariant isotropic subspace);
# for each extension X of V by Q and each cyclic quotient A/K (K <> A) of the Schur multiplier A of X
# (Schur cover R -> X), G = R/K; if G is a core group with |F/Z| = |V| and |G| <= maxG, write its blocks.
# Blocks repeating an earlier (degs, nonmon, mons) key are skipped (Lemma 4.1 of proof_r5.md).
SEEN6:=[];;
CoreGroupsFromTop:=function(Q,p,out,maxG,label)
  local iso,P,M,exts,ix,XX,epi,pr,R,A,Ks,K,G,ci,dim;
  dim:=Length(One(Q)); iso:=IsomorphismPcGroup(Q); P:=Image(iso);
  M:=GModuleByMats(List(Pcgs(P),x->PreImagesRepresentative(iso,x)),GF(p));
  exts:=Extensions(P,M);
  for ix in [1..Length(exts)] do
    XX:=exts[ix]; epi:=EpimorphismSchurCover(XX); pr:=IsomorphismPermGroup(Source(epi));
    R:=Image(pr); A:=Image(pr,Kernel(epi));
    Ks:=Filtered(List(ConjugacyClassesSubgroups(A),Representative),K->K<>A and IsCyclic(A/K)
          and Size(XX)*Size(A)/Size(K)<=maxG);
    AppendTo(out,"# ",label," Qbar=",StructureDescription(Q)," ext ",ix,"/",Length(exts)," |X|=",Size(XX),
      " M(X)=",AbelianInvariants(A)," quotients=",Length(Ks),"\n");
    for K in Ks do
      G:=Image(IsomorphismPcGroup(R/K)); ci:=CoreInfo(G);
      AppendTo(out,"#   |G|=",Size(G)," |Z|=",ci.Z," |F/Z|=",ci.FZ," core=",ci.core,"\n");
      if ci.core and ci.FZ=p^dim then
        BlockData6(G,Concatenation(label,"_ext",String(ix),"_",String(Size(G))),out);
      fi;
    od;
  od;
end;;
