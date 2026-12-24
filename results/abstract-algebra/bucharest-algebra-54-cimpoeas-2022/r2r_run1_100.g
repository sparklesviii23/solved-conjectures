MAXN:=100;;
Read("r2r_orbit.g");
for n in [1..MAXN] do for i in [1..NrSmallGroups(n)] do
  G:=SmallGroup(n,i);
  if not IsMonomialGroup(G) then
    a:=Analyse(G);
    Print(n," ",i," ",StructureDescription(G)," r=",a[1]," nonmon=",a[2]," PROVED=",a[3]," ",a[4],"\n");
  fi;
od; od;
QUIT;
