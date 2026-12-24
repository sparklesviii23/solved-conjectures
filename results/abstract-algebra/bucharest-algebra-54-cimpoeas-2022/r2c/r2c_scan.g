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
# MyIsMonomial: chi in Irr(G) is monomial iff for some subgroup H of index chi(1) the restriction of chi to H
# has a linear constituent (Frobenius reciprocity + degree count). LowIndexSubgroups(G,d) returns
# representatives of all conjugacy classes of subgroups of index <= d.
MyIsMonomial:=function(G)
  local irr, md, L, chi, ok, H, lin;
  irr:=Filtered(Irr(G),x->x[1]>1);
  if irr=[] then return true; fi;
  md:=Maximum(List(irr,x->x[1]));
  L:=List(LowIndexSubgroups(G,md),H->[Index(G,H),H,LinearCharacters(H)]);
  for chi in irr do
    ok:=false;
    for H in L do
      if H[1]=chi[1] then
        if ForAny(H[3],lam->ScalarProduct(Restricted(chi,H[2]),lam)>0) then ok:=true; break; fi;
      fi;
    od;
    if not ok then return false; fi;
  od;
  return true;
end;;
if not IsBound(MONTEST) then MONTEST:=MyIsMonomial; fi;
# QuickMonomial: sufficient condition. If A is an abelian normal subgroup with G/A supersolvable then G is monomial
# (Isaacs, Character Theory, Theorem 6.22); tried for A = G' and A = Fitting subgroup.
QuickMonomial:=function(G)
  local A;
  for A in [DerivedSubgroup(G),FittingSubgroup(G)] do
    if IsAbelian(A) and IsSupersolvableGroup(G/A) then return true; fi;
  od;
  return false;
end;;
# Order of tests: supersolvable -> skip; QuickMonomial -> skip; a minimal normal N with G/N non-monomial -> "Q"
# (then G is non-monomial, since quotients of monomial groups are monomial); otherwise MONTEST(G) decides and a
# non-monomial G gets the full computation.
for n in ORDERS do
 if not IsPrimePowerInt(n) then
  t0:=Runtime(); cnt:=0;
  lst:=LAST; if lst=0 then lst:=NrSmallGroups(n); fi;
  for i in [FIRST..lst] do
    G:=SmallGroup(n,i); PrintTo("r2c_progress.txt",n," ",i,"\n");
    if not IsSupersolvableGroup(G) and not QuickMonomial(G) then
      inh:=false;
      for N in MinimalNormalSubgroups(G) do
        Q:=Image(NaturalHomomorphismByNormalSubgroup(G,N));
        if IsBound(NONMONIDS) and Size(Q)<=500 then
          # lookup in the complete list of non-monomial SmallGroups of order <= 500 computed by this scan
          if IdGroup(Q) in NONMONIDS then inh:=IdGroup(Q); break; fi;
        elif not MONTEST(Q) then inh:=IdGroup(Q); break; fi;
      od;
      if inh<>false then cnt:=cnt+1; Print("Q ",n," ",i," ",inh[1]," ",inh[2],"\n");
      elif not MONTEST(G) then
        cnt:=cnt+1;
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
