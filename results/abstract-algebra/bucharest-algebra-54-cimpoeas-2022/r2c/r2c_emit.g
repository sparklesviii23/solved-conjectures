# Usage: gap -q with GRPS:=[G1,G2,...];; NAMES:=["...",...];; prepended (or IDS:=[[n,i],...];;).
# Prints for each group the same G/D/V stream as r2c_scan.g (no quotient test).
SetPrintFormattingStatus("*stdout*",false);
MonVecsH:=function(G,irr)
  local res, seen, cc, H, lam, ind, v;
  res:=[]; seen:=[];
  for cc in ConjugacyClassesSubgroups(G) do
    H:=Representative(cc);
    for lam in LinearCharacters(H) do
      ind:=InducedClassFunction(lam,G);
      v:=List(irr,x->ScalarProduct(ind,x));
      if not v in seen then AddSet(seen,v); Add(res,[v,Size(H)]); fi;
    od;
  od;
  return res;
end;;
if IsBound(IDS) then GRPS:=List(IDS,x->SmallGroup(x[1],x[2])); NAMES:=List(IDS,x->Concatenation(String(x[1])," ",String(x[2]))); fi;
for k in [1..Length(GRPS)] do
  G:=GRPS[k]; t0:=Runtime();
  irr:=Irr(G);
  Print("G ",NAMES[k],"\n");
  Print("D ",List(irr,x->x[1]),"\n");
  Print("V ",MonVecsH(G,irr),"\n");
  Print("T ",NAMES[k]," ",QuoInt(Runtime()-t0,1000),"\n");
od;
QUIT;
