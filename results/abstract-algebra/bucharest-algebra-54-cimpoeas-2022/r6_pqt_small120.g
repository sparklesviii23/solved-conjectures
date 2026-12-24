ORDERS:=[1..120];; OUTF:="r6_pqt_small120.txt";;
# r6_pqt_small.g : PQT (r6_pqt.g) for every SmallGroup Q of order in ORDERS that is solvable and
# non-metabelian (Q'' <> 1), every cohomology class. Output OUTF, same format as r6_pqt_tops.g.
Read("r6_pqt.g");
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
Summ:=function(r)
  if r.pass then return Concatenation("PASS g=",String(r.g)," s=",String(r.s)); fi;
  if not IsBound(r.hits) then return Concatenation("FAIL ",r.why); fi;
  return Concatenation("FAIL ",String(List(r.hits,h->[h.chi0,h.Nhits,h.Ahits])));
end;;
for n in ORDERS do
  for i in [1..NrSmallGroups(n)] do
    P:=SmallGroup(n,i);
    if IsSolvableGroup(P) and not IsAbelian(DerivedSubgroup(P)) then
      t0:=Runtime(); r:=PQT(P);
      for x in r do
        AppendTo(out,"SG(",n,",",i,") ",StructureDescription(P)," ",x[1]," : ",Summ(x[2]),"\n");
      od;
      AppendTo(out,"#  time ",Int((Runtime()-t0)/1000),"\n");
    fi;
  od;
od;
CloseStream(out); QUIT;
