# r5_lib.g : shared GAP functions for round 5 (proof_r5.md).
# CoreInfo(G): Z(G) cyclic, every abelian normal subgroup central, |F/Z|, G/F.
# WriteBlocks(G, name, out): the faithful central blocks that contain a non-monomial character, in the
#   r2r_core2.g format ("G ...", "B [degs] [nonmon flags]", "M [vector]"); monomial characters from all
#   subgroups T >= Z(G) (proof_r3.md Lemma 1.5; relations_r2.md Cor. 2.1).
CoreInfo:=function(G)
  local Z,F;
  Z:=Centre(G); F:=FittingSubgroup(G);
  return rec(Zcyc:=IsCyclic(Z),
    core:=IsCyclic(Z) and ForAll(NormalSubgroups(G),N->not IsAbelian(N) or IsSubset(Z,N)),
    Z:=Size(Z), FZ:=Size(F)/Size(Z), Q:=StructureDescription(G/F));
end;;
MonVecsZ:=function(G,irr)
  local res, Z, hom, Q, cc, T, lam;
  res:=[]; Z:=Centre(G); hom:=NaturalHomomorphismByNormalSubgroup(G,Z); Q:=ImagesSource(hom);
  for cc in ConjugacyClassesSubgroups(Q) do
    T:=PreImagesSet(hom,Representative(cc));
    for lam in LinearCharacters(T) do
      AddSet(res,List(irr,x->ScalarProduct(InducedClassFunction(lam,G),x)));
    od;
  od;
  return res;
end;;
WriteBlocks:=function(G,name,out)
  local ZG,irr,r,mons,nonmon,fn,keys,kset,blk,b,I,m;
  ZG:=Centre(G); irr:=Irr(G); r:=Length(irr); mons:=MonVecsZ(G,irr);
  nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
  fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
  AppendTo(out,"G 0 0 ",name," faithful_nonmon=",Length(fn),"\n");
  keys:=List(irr,x->List(GeneratorsOfGroup(ZG),z->(z^x)/x[1])); kset:=Set(keys);
  blk:=List(keys,k->Position(kset,k));
  for b in Set(blk{fn}) do
    I:=Filtered([1..r],j->blk[j]=b);
    AppendTo(out,"B ",List(irr{I},x->x[1])," ",List(I,j->j in nonmon),"\n");
    for m in mons do
      if IsSubset(I,Filtered([1..r],j->m[j]>0)) then AppendTo(out,"M ",m{I},"\n"); fi;
    od;
  od;
end;;
# HeisTop(p, n): all classes of subgroups of order n of SL(2,p) (p odd), each lifted to
# p^{1+2}_+ : Qbar inside the stabiliser of e1 in Sp(4,p); returned as pc groups.
HeisTop:=function(p,n)
  local S,K,R,hom,img,cls,res,c,G;
  S:=Sp(4,p); K:=Stabilizer(S,[1,0,0,0]*One(GF(p)),OnRight); R:=PCore(K,p);
  hom:=NaturalHomomorphismByNormalSubgroup(K,R); img:=ImagesSource(hom);
  cls:=Filtered(ConjugacyClassesSubgroups(img),c->Size(Representative(c))=n);
  res:=[];
  for c in cls do
    G:=PreImagesSet(hom,Representative(c));
    Add(res,Image(IsomorphismPcGroup(G)));
  od;
  return res;
end;;
# BlockData(G): for every faithful central block containing a non-monomial character, a record with
#   degs, nonmon flags, e = ramification index over N (N = preimage of (G/F)'), the Lin(G/N)-stabiliser
#   sizes, the pairwise stabiliser intersections with each chi0 in U, and the monomial vectors.
# Criteria evaluated: LC (proof_r4 Thm 1.4); SCbest (proof_r4 Cor 1.3 with the best chi0 in U:
#   some non-monomial chi0 in U with [S_psi : S_psi cap S_chi0] >= psi(1)/g for all psi not in U);
#   Aprime (proof_r5 Theorem 1.2: some non-monomial chi0 in U with e(chi0) = min e).
BlockData:=function(G)
  local Z,F,hom,N,irr,r,mons,nonmon,fn,keys,kset,blk,res,b,I,degs,g,U,W,lin,stab,e,eta,
        sc,c0,ok,psi,s,t,ap,mine,nm;
  Z:=Centre(G); F:=FittingSubgroup(G); hom:=NaturalHomomorphismByNormalSubgroup(G,F);
  N:=PreImagesSet(hom,DerivedSubgroup(ImagesSource(hom)));
  irr:=Irr(G); r:=Length(irr); mons:=MonVecsZ(G,irr);
  nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
  fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
  keys:=List(irr,x->List(GeneratorsOfGroup(Z),z->(z^x)/x[1])); kset:=Set(keys);
  blk:=List(keys,k->Position(kset,k));
  lin:=Filtered(LinearCharacters(G),m->IsSubset(KernelOfCharacter(m),N));
  res:=[];
  for b in Set(blk{fn}) do
    I:=Filtered([1..r],j->blk[j]=b);
    degs:=List(irr{I},x->x[1]); g:=Gcd(degs);
    U:=Filtered(I,j->irr[j][1]=g); W:=Difference(I,U);
    stab:=List(I,j->Filtered(lin,m->m*irr[j]=irr[j]));
    e:=List(I,function(j) local rr; rr:=RestrictedClassFunction(irr[j],N);
         eta:=First(Irr(N),x->ScalarProduct(rr,x)<>0); return ScalarProduct(rr,eta); end);
    nm:=List(I,j->j in nonmon);
    sc:=false;
    for c0 in Filtered([1..Length(I)],i->I[i] in U and nm[i]) do
      ok:=true;
      for psi in Filtered([1..Length(I)],i->I[i] in W) do
        s:=stab[psi]; t:=Filtered(s,m->m in stab[c0]);
        if Length(s)/Length(t) < degs[psi]/g then ok:=false; fi;
      od;
      if ok then sc:=true; fi;
    od;
    mine:=Minimum(e);
    ap:=ForAny([1..Length(I)],i->I[i] in U and nm[i] and e[i]=mine);
    Add(res,rec(degs:=degs,nonmon:=nm,e:=e,stab:=List(stab,Length),g:=g,
      LC:=Length(I)+Number(nm,x->x)>Sum(degs)/g, SCbest:=sc, Aprime:=ap,
      mons:=Filtered(mons,m->IsSubset(I,Filtered([1..r],j->m[j]>0))){[1..0]},
      mvec:=List(Filtered(mons,m->IsSubset(I,Filtered([1..r],j->m[j]>0))),m->m{I})));
  od;
  return res;
end;;
PrintBlockData:=function(name,G,out)
  local ci,bd,b,m;
  ci:=CoreInfo(G);
  AppendTo(out,"# ",name," |G|=",Size(G)," core=",ci.core," |Z|=",ci.Z," |F/Z|=",ci.FZ," Q=",ci.Q,"\n");
  if not ci.core then return; fi;
  bd:=BlockData(G);
  AppendTo(out,"G 0 0 ",name," nblocks=",Length(bd),"\n");
  for b in bd do
    AppendTo(out,"# degs=",b.degs," e=",b.e," stab=",b.stab," LC=",b.LC," SCbest=",b.SCbest,
      " Aprime=",b.Aprime,"\n");
    AppendTo(out,"B ",b.degs," ",b.nonmon,"\n");
    for m in b.mvec do AppendTo(out,"M ",m,"\n"); od;
  od;
end;;
