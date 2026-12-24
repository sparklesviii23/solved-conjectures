IDS:=[1083577,1084104,1084938,1084939,1085253,1085254,1085317,1085318,1085319,1085352,1085879,1085926,1085941,1086041,1087217,1088339,1088340,1088341,1088342,1088343,1088344,1088508,1088519,1088520,1088646,1088647,1089042,1089104,1089105,1089106,1089107,1090062,1090068,1090089,1090090,1090091,1090092,1090093,1090094,1090095,1090096,1090177,1090178,1090179,1090180,1090209,1090210,1090211,1090212,1090220,1090221,1090222,1090223,1090229,1090230];; OUTF:="r3_core768.txt";;
# r3_core768.g : exact core test and block data for the order-768 groups that pass r3_scan768.g.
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
for i in IDS do
  G:=SmallGroup(768,i); ZG:=Centre(G);
  core:=IsCyclic(ZG) and ForAll(NormalSubgroups(G),N->not IsAbelian(N) or IsSubset(ZG,N));
  if not core then AppendTo(out,"768 ",i," false\n");
  else
    irr:=Irr(G); r:=Length(irr); mons:=MonVecsZ(G,irr);
    nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
    fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
    AppendTo(out,"768 ",i," ",fn<>[],"\n");
    if fn<>[] then
      keys:=List(irr,x->BlockKeyZ(G,x)); kset:=Set(keys); blk:=List(keys,k->Position(kset,k));
      AppendTo(out,"G 768 ",i," ",StructureDescription(G)," faithful_nonmon=",Length(fn),"\n");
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
