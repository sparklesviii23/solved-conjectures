qs:=[37,41,43,47,49,53,59,61,64];;
GRPS:=Concatenation([AlternatingGroup(9),SymmetricGroup(9),Image(IsomorphismPermGroup(PSL(3,4))),
  Image(IsomorphismPermGroup(SL(2,9))),Image(IsomorphismPermGroup(SL(2,11))),Image(IsomorphismPermGroup(SL(2,13))),
  Image(IsomorphismPermGroup(PSU(3,4))),Image(IsomorphismPermGroup(Sz(8)))],
  List(qs,q->Image(IsomorphismPermGroup(PSL(2,q)))),
  [MathieuGroup(12),Image(IsomorphismPermGroup(PSL(3,5)))]);;
NAMES:=Concatenation(["A9 -","S9 -","PSL(3,4) -","SL(2,9) -","SL(2,11) -","SL(2,13) -","PSU(3,4) -","Sz(8) -"],
  List(qs,q->Concatenation("PSL(2,",String(q),") -")),["M12 -","PSL(3,5) -"]);;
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
