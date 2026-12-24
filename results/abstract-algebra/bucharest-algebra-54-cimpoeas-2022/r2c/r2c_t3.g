G:=SmallGroup(384,20113);;
t:=Runtime(); Print(IsSupersolvableGroup(G)," ",Runtime()-t,"\n");
t:=Runtime(); Print(IsMonomialGroup(G)," ",Runtime()-t,"\n");
t:=Runtime(); Print(Length(MinimalNormalSubgroups(G))," ",Runtime()-t,"\n");
QUIT;
