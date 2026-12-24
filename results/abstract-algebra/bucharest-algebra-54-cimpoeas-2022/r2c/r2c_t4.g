Print(IsBound(CallWithTimeout),"\n");
G:=SmallGroup(384,20113);;
t:=Runtime(); irr:=Irr(G);; Print(List(irr,x->x[1])," ",Runtime()-t,"\n");
t:=Runtime(); L:=LowIndexSubgroups(G,Maximum(List(irr,x->x[1]))); Print(Length(L)," ",Runtime()-t,"\n");
t:=Runtime(); C:=ConjugacyClassesSubgroups(G); Print(Length(C)," ",Runtime()-t,"\n");
QUIT;
