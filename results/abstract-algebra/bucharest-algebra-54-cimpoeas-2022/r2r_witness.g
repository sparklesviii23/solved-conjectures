# r2r_witness.g : for small core groups, list each block monomial character with one (H, lambda) inducing it.
Read("r2r_orbit.g");
Wit:=function(G,blockidx)
  local irr, res, cc, H, lam, v, seen;
  irr:=Irr(G); seen:=[];
  for cc in ConjugacyClassesSubgroups(G) do
    H:=Representative(cc);
    for lam in LinearCharacters(H) do
      v:=List(irr,x->ScalarProduct(InducedClassFunction(lam,G),x));
      if ForAll([1..Length(v)],j->v[j]=0 or j in blockidx) and not v{blockidx} in seen then
        Add(seen,v{blockidx});
        Print("   ",v{blockidx},"  from H = ",StructureDescription(H)," (order ",Size(H),"), lambda order ",Order(lam),"\n");
      fi;
    od;
  od;
end;;
for p in [[24,3],[48,29],[60,5]] do
  G:=SmallGroup(p[1],p[2]); irr:=Irr(G);
  Print(p," ",StructureDescription(G)," degrees ",List(irr,x->x[1]),"\n");
  keys:=List(irr,x->BlockKey(G,x));
  # block of a faithful character of minimal degree among non-monomial ones
  fa:=Filtered([1..Length(irr)],j->Size(KernelOfCharacter(irr[j]))=1);
  I:=Filtered([1..Length(irr)],j->keys[j]=keys[fa[1]]);
  Print(" block indices ",I," degrees ",List(irr{I},x->x[1]),"\n");
  Wit(G,I);
od;
QUIT;
