IDS:=[[648,531],[648,532],[648,533],[1296,2893],[1296,2894],[1296,2895],[1944,2293],[1944,2294],[1944,3448],[1152,157464],[1152,157465],[1152,157466],[1152,157475],[1152,157476],[1152,157477]];; OUTF:="r4_core_scfail.txt";;
# r4_core.g : r3_core768.g for a list IDS of [order,id] pairs (round 4, proof_r4.md Section 3).
# Set IDS (list of SmallGroup numbers) and OUTF before reading. Output format is that of r2r_core2.g,
# so r3_tests.py and r2r_atoms2.py read it. Monomial characters are computed only from subgroups T >= Z(G):
# an induced character Ind_T nu is irreducible only if T >= Z(G) (proof_r3.md, Lemma 1.3), and the block
# generators are of this form (relations_r2.md, Corollary 2.1).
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
BlockKeyZ:=function(G,x) local Z; Z:=Centre(G);
  return List(GeneratorsOfGroup(Z),z->(z^x)/x[1]); end;;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
for pr in IDS do N:=pr[1]; i:=pr[2];
  G:=SmallGroup(N,i); ZG:=Centre(G);
  core:=IsCyclic(ZG) and ForAll(NormalSubgroups(G),N->not IsAbelian(N) or IsSubset(ZG,N));
  if not core then AppendTo(out,N," ",i," false\n");
  else
    irr:=Irr(G); r:=Length(irr); mons:=MonVecsZ(G,irr);
    nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
    fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
    AppendTo(out,N," ",i," ",fn<>[],"\n");
    if fn<>[] then
      keys:=List(irr,x->BlockKeyZ(G,x)); kset:=Set(keys); blk:=List(keys,k->Position(kset,k));
      AppendTo(out,"G ",N," ",i," ",StructureDescription(G)," faithful_nonmon=",Length(fn),"\n");
      for b in Set(blk{fn}) do
        I:=Filtered([1..r],j->blk[j]=b);
        AppendTo(out,"B ",List(irr{I},x->x[1])," ",List(I,j->j in nonmon),"\n");
        for m in mons do
          if IsSubset(I,Filtered([1..r],j->m[j]>0)) then AppendTo(out,"M ",m{I},"\n"); fi;
        od;
      od;
    fi;
  fi;
od;
CloseStream(out);
QUIT;
