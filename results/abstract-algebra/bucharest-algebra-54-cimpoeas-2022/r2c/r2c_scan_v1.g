# Usage: gap -q with ORDERS:=[...];; (and optionally FIRST:=a;; LAST:=b;; for one order) prepended.
# For every non-monomial SmallGroup(n,i), n in ORDERS (prime powers skipped: p-groups are monomial;
# supersolvable groups skipped: they are monomial):
#   "Q n i n2 i2"  : some minimal normal N has G/N non-monomial, G/N = SmallGroup(n2,i2)  (inherited case)
#   "G n i" / "D degs" / "V vecs" : otherwise, the irreducible degrees and every monomial character
#                                   Ind_H^G(lambda) (H over subgroup classes) as [multiplicity vector, |H|]
#   "T n count_nonmonomial seconds" at the end of each order.
SetPrintFormattingStatus("*stdout*",false);
if not IsBound(FIRST) then FIRST:=1; fi;
if not IsBound(LAST) then LAST:=0; fi;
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
for n in ORDERS do
 if not IsPrimePowerInt(n) then
  t0:=Runtime(); cnt:=0;
  lst:=LAST; if lst=0 then lst:=NrSmallGroups(n); fi;
  for i in [FIRST..lst] do
    G:=SmallGroup(n,i); PrintTo("r2c_progress.txt",n," ",i,"\n");
    if not IsSupersolvableGroup(G) and not IsMonomialGroup(G) then
      cnt:=cnt+1; inh:=false;
      for N in MinimalNormalSubgroups(G) do
        Q:=Image(NaturalHomomorphismByNormalSubgroup(G,N));
        if not IsMonomialGroup(Q) then inh:=IdGroup(Q); break; fi;
      od;
      if inh<>false then Print("Q ",n," ",i," ",inh[1]," ",inh[2],"\n");
      else
        irr:=Irr(G);
        Print("G ",n," ",i,"\n");
        Print("D ",List(irr,x->x[1]),"\n");
        Print("V ",MonVecsH(G,irr),"\n");
      fi;
    fi;
  od;
  Print("T ",n," ",cnt," ",QuoInt(Runtime()-t0,1000),"\n");
 fi;
od;
QUIT;
