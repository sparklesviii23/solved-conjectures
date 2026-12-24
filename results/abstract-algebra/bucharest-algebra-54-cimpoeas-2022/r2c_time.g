for n in [384, 576, 600, 720, 960] do
t:=Runtime(); c:=0; m:=0;
for i in [1..Minimum(NrSmallGroups(n),1500)] do
  G:=SmallGroup(n,i);
  if not IsSupersolvableGroup(G) then c:=c+1; if not IsMonomialGroup(G) then m:=m+1; fi; fi;
od;
Print(n," nonSS ",c," nonmon ",m," ms ",Runtime()-t,"\n");
od;
QUIT;
