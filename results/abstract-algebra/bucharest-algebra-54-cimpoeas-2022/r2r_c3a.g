MINN:=1;; MAXN:=300;; SKIP:=[];; OUTF:="r2r_core3_300.txt";;
# r2r_core3.g : find all core groups G (Z(G) cyclic, every abelian normal subgroup central,
# some faithful non-monomial irreducible) of order MINN..MAXN, prime powers skipped (p-groups are monomial),
# orders in SKIP skipped. Non-core groups need no computation (reduction theorem).
Read("r2r_orbit.g");
out:=OutputTextFile(OUTF,false); SetPrintFormattingStatus(out,false);
for n in [MINN..MAXN] do
 if not IsPrimePowerInt(n) and n>1 and not n in SKIP then
 cnt:=0;
 for i in [1..NrSmallGroups(n)] do
  G:=SmallGroup(n,i);
  ZG:=Centre(G);
  if IsCyclic(ZG) and IsSubset(ZG,Centre(FittingSubgroup(G))) and
     ForAll(NormalSubgroups(G),N->not IsAbelian(N) or IsSubset(ZG,N)) then
      irr:=Irr(G); r:=Length(irr);
      fa:=Filtered([1..r],j->Size(KernelOfCharacter(irr[j]))=1);
      if fa<>[] then
      mons:=MonVecs(G,irr);
      fn:=Filtered(fa,j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
      if fn<>[] then
      cnt:=cnt+1;
      keys:=List(irr,x->BlockKey(G,x)); kset:=Set(keys); blk:=List(keys,k->Position(kset,k));
      AppendTo(out,"G ",n," ",i," ",StructureDescription(G)," faithful_nonmon=",Length(fn),"\n");
      for b in Set(blk{fn}) do
        I:=Filtered([1..r],j->blk[j]=b);
        AppendTo(out,"B ",List(irr{I},x->x[1])," ",List(I,j->ForAny(mons,m->m[j]=1 and Sum(m)=1)=false),"\n");
        for m in mons do
          sup:=Filtered([1..r],j->m[j]>0);
          if IsSubset(I,sup) then AppendTo(out,"M ",m{I},"\n"); fi;
        od;
      od;
      fi; fi;
  fi;
 od;
 AppendTo(out,"# order ",n," groups ",NrSmallGroups(n)," core ",cnt,"\n");
 fi;
od;
CloseStream(out);
QUIT;
