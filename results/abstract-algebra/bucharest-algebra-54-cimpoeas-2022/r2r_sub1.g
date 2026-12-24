ORDERS:=[48,72,96,120,144];;
# r2r_sub.g : search monomial groups G of the given orders containing a subgroup isomorphic to SL(2,3).
# Test: G has Q <= G with Q = Q8 and x of order 3 normalising Q with <Q,x> of IdGroup [24,3].
S:=SmallGroup(24,3);
for n in ORDERS do
  found:=0;
  for i in [1..NrSmallGroups(n)] do
    G:=SmallGroup(n,i);
    if IsMonomialGroup(G) then
      P:=SylowSubgroup(G,2);
      qs:=Filtered(List(ConjugacyClassesSubgroups(P),Representative),q->Size(q)=8 and IdGroup(q)=[8,4]);
      ok:=false;
      for q in qs do
        Nq:=Normalizer(G,q);
        if Size(Nq) mod 3 = 0 then
          for y in Elements(SylowSubgroup(Nq,3)) do
            if Order(y)=3 and IdGroup(ClosureGroup(q,y))=[24,3] then ok:=true; break; fi;
          od;
        fi;
        if ok then break; fi;
      od;
      if ok then found:=found+1; if found<=3 then Print("monomial ",n," ",i," ",StructureDescription(G)," contains SL(2,3)\n"); fi; fi;
    fi;
  od;
  Print("order ",n," monomial groups containing SL(2,3): ",found,"\n");
od;
QUIT;
