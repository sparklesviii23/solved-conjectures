MINN:=576;; MAXN:=576;; SKIP:=[];; OUTF:="r2r_core576.txt";;
# r2r_core2.g : core pairs (G,chi): chi faithful non-monomial, every abelian normal subgroup central.
# Prints, for every non-monomial G of order MINN..MAXN (prime powers skipped: p-groups are monomial),
# whether G is core; for core G the Z(G)-block of every faithful non-monomial chi with its monomial characters.
Read("r2r_orbit.g");
out:=OutputTextFile(OUTF,false); SetPrintFormattingStatus(out,false);
for n in [MINN..MAXN] do
 if not IsPrimePowerInt(n) and n>1 and not n in SKIP then
 for i in [1..NrSmallGroups(n)] do
  G:=SmallGroup(n,i);
  if IsCyclic(Centre(G)) and not IsMonomialGroup(G) then
    ZG:=Centre(G);
    core:=IsCyclic(ZG) and ForAll(NormalSubgroups(G),N->not IsAbelian(N) or IsSubset(ZG,N));
    AppendTo(out,n," ",i," ",core,"\n");
    if core then
      irr:=Irr(G); r:=Length(irr); mons:=MonVecs(G,irr);
      nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
      fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
      keys:=List(irr,x->BlockKey(G,x)); kset:=Set(keys); blk:=List(keys,k->Position(kset,k));
      AppendTo(out,"G ",n," ",i," ",StructureDescription(G)," faithful_nonmon=",Length(fn),"\n");
      for b in Set(blk{fn}) do
        I:=Filtered([1..r],j->blk[j]=b);
        AppendTo(out,"B ",List(irr{I},x->x[1])," ",List(I,j->j in nonmon),"\n");
        for m in mons do
          sup:=Filtered([1..r],j->m[j]>0);
          if IsSubset(I,sup) then AppendTo(out,"M ",m{I},"\n"); fi;
        od;
      od;
    fi;
  fi;
 od;
 fi;
od;
CloseStream(out);
QUIT;
