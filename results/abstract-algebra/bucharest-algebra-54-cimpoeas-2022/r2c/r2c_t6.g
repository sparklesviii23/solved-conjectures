Read("r2c_nonmon_le500.g");
for i in [4215..4222] do
G:=SmallGroup(864,i);
t:=Runtime(); a:=IsSupersolvableGroup(G); t1:=Runtime()-t;
t:=Runtime(); irr:=Irr(G); t4:=Runtime()-t;
t:=Runtime(); L:=LowIndexSubgroups(G,Maximum(List(irr,x->x[1]))); t5:=Runtime()-t;
t:=Runtime(); M:=MinimalNormalSubgroups(G); ids:=List(M,N->IdGroup(G/N)); t6:=Runtime()-t;
Print(i," ",a," ",[t1,t4,t5,t6]," ",Length(L)," ",ids,"\n");
od;
QUIT;
