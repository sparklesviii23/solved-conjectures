qs:=[7,8,11,13,16,17,19,23,25,27,29,31,32];;
GRPS:=Concatenation([AlternatingGroup(5),AlternatingGroup(6),AlternatingGroup(7),AlternatingGroup(8),
  SymmetricGroup(5),SymmetricGroup(6),SymmetricGroup(7),SymmetricGroup(8)],
  List(qs,q->Image(IsomorphismPermGroup(PSL(2,q)))),
  [Image(IsomorphismPermGroup(SL(2,5))),Image(IsomorphismPermGroup(SL(2,7))),Image(IsomorphismPermGroup(GL(2,3))),
   Image(IsomorphismPermGroup(PGL(2,7))),Image(IsomorphismPermGroup(PGL(2,9))),Image(IsomorphismPermGroup(PSL(3,3))),
   MathieuGroup(11), Image(IsomorphismPermGroup(PSU(3,3)))]);;
NAMES:=Concatenation(["A5 -","A6 -","A7 -","A8 -","S5 -","S6 -","S7 -","S8 -"],List(qs,q->Concatenation("PSL(2,",String(q),") -")),
  ["SL(2,5) -","SL(2,7) -","GL(2,3) -","PGL(2,7) -","PGL(2,9) -","PSL(3,3) -","M11 -","PSU(3,3) -"]);;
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
