G:=SmallGroup(576,8000);; Print(IsMonomialGroup(G),"\n");
t:=Runtime(); L:=LowIndexSubgroups(G,12); Print(Length(L)," lowidx ms ",Runtime()-t,"\n");
t:=Runtime(); C:=ConjugacyClassesSubgroups(G); Print(Length(C)," ccs ms ",Runtime()-t,"\n");
G:=SL(2,7);; t:=Runtime(); C:=ConjugacyClassesSubgroups(G); Print(Length(C)," ccs ms ",Runtime()-t,"\n");
QUIT;
