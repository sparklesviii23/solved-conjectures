# For every non-monomial group of order <= MAXN (SmallGroups library), print the monomial characters as vectors of multiplicities.
MonVecs:=function(G)
  local irr, res, cc, H, lam, ind, v;
  irr:=Irr(G); res:=[];
  for cc in ConjugacyClassesSubgroups(G) do
    H:=Representative(cc);
    for lam in LinearCharacters(H) do
      ind:=InducedClassFunction(lam,G);
      v:=List(irr,x->ScalarProduct(ind,x));
      AddSet(res,v);
    od;
  od;
  return res;
end;;
out:=OutputTextFile("mon2.txt",false);
for n in Difference([201..300],[256]) do
  for i in [1..NrSmallGroups(n)] do
    G:=SmallGroup(n,i);
    if not IsMonomialGroup(G) then
      AppendTo(out,n," ",i," ",MonVecs(G),"\n");
    fi;
  od;
od;
CloseStream(out);
QUIT;
