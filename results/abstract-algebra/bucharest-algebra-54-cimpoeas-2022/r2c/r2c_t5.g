for i in [2600..2620] do
G:=SmallGroup(864,i);
t:=Runtime(); a:=IsSupersolvableGroup(G); t1:=Runtime()-t;
t:=Runtime(); b:=IsAbelian(DerivedSubgroup(G)); t2:=Runtime()-t;
F:=FittingSubgroup(G); c:=IsAbelian(F) and IsSupersolvableGroup(G/F); t3:=Runtime()-t;
t:=Runtime(); irr:=Irr(G); t4:=Runtime()-t;
Print(i," ",[a,b,c]," ",[t1,t2,t3,t4],"\n");
od;
QUIT;
