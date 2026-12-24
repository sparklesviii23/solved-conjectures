MAXN:=200;; OUTF:="r2r_core200.txt";;
# r2r_core.g : classify each non-monomial group by reduction step.
# Q = some non-monomial chi has nontrivial kernel (Theorem 1 / quotient)
# C = all non-monomial chi faithful, and G has a non-central abelian normal subgroup (Clifford reduction)
# R = core case: some faithful non-monomial chi, all abelian normal subgroups central.
# For R cases: print the Z(G)-block of each non-monomial chi with its monomial characters.
Read("r2r_orbit.g");
out:=OutputTextFile(OUTF,false); SetPrintFormattingStatus(out,false);
for n in [1..MAXN] do for i in [1..NrSmallGroups(n)] do
  G:=SmallGroup(n,i);
  if not IsMonomialGroup(G) then
    irr:=Irr(G); r:=Length(irr); mons:=MonVecs(G,irr);
    nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
    if ForAny(nonmon,j->Size(KernelOfCharacter(irr[j]))>1) then lab:="Q";
    elif ForAny(NormalSubgroups(G),N->IsAbelian(N) and not IsSubset(Centre(G),N)) then lab:="C";
    else lab:="R"; fi;
    AppendTo(out,n," ",i," ",lab," ",StructureDescription(G),"\n");
    if lab="R" then
      keys:=List(irr,x->BlockKey(G,x)); kset:=Set(keys); blk:=List(keys,k->Position(kset,k));
      for b in Set(blk{nonmon}) do
        I:=Filtered([1..r],j->blk[j]=b);
        AppendTo(out,"B ",List(irr{I},x->x[1])," ",List(I,j->j in nonmon),"\n");
        for m in mons do
          sup:=Filtered([1..r],j->m[j]>0);
          if IsSubset(I,sup) then AppendTo(out,"M ",m{I},"\n"); fi;
        od;
      od;
    fi;
  fi;
od; od;
CloseStream(out);
QUIT;
