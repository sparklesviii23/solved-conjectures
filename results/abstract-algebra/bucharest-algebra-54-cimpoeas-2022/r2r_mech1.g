# r2r_mech1.g : mechanism (1). For each core group in IDS and each faithful non-monomial block (central character theta),
# list for every abelian subgroup T >= Z(G) the multiset {Ind_T^G mu : mu in Lin(T), mu|Z = theta} (block coordinates).
# Each such multiset sums to Ind_Z^G theta.
Read("r2r_orbit.g");
out:=OutputTextFile(OUTF,false); SetPrintFormattingStatus(out,false);
for p in IDS do
  G:=SmallGroup(p[1],p[2]); irr:=Irr(G); r:=Length(irr); ZG:=Centre(G);
  mons:=MonVecs(G,irr);
  nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
  fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
  keys:=List(irr,x->BlockKey(G,x));
  Ts:=Filtered(List(ConjugacyClassesSubgroups(G),Representative),T->IsAbelian(T) and IsSubset(T,ZG));
  for k in Set(keys{fn}) do
    I:=Filtered([1..r],j->keys[j]=k);
    AppendTo(out,"G ",p[1]," ",p[2]," ",List(irr{I},x->x[1]),"\n");
    for m in mons do if ForAll([1..r],j->m[j]=0 or j in I) then AppendTo(out,"M ",m{I},"\n"); fi; od;
    for T in Ts do
      L:=[];
      for mu in LinearCharacters(T) do
        v:=List(irr,x->ScalarProduct(InducedClassFunction(mu,G),x));
        if ForAll([1..r],j->v[j]=0 or j in I) then Add(L,v{I}); fi;
      od;
      AppendTo(out,"T ",StructureDescription(T)," ",L,"\n");
    od;
  od;
od;
CloseStream(out);
QUIT;
