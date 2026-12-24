# r3_weil216.g : checks the hypotheses of Proposition 4.4 (proof_r3.md) for SmallGroup(216,88) = 3^{1+2}:Q8.
out:=OutputTextFile("r3_weil216.log",false);; SetPrintFormattingStatus(out,false);;
G:=SmallGroup(216,88);; P:=FittingSubgroup(G);; ZZ:=Centre(G);; H:=HallSubgroup(G,[2]);;
AppendTo(out,"|P|=",Size(P)," |Z|=",Size(ZZ)," |H|=",Size(H)," H=Q8:",IdGroup(H)=[8,4],
  " invariant Lagrangians:",Number(NormalSubgroups(G),L->IsSubset(P,L) and IsSubset(L,ZZ) and Size(L)=9),"\n");
for lam in Filtered(Irr(ZZ),l->l[1]=1 and not IsOne(l)) do
  ext:=Filtered(Irr(G),x->x[1]=3 and ScalarProduct(RestrictedClassFunction(x,ZZ),lam)<>0);
  for th in ext do
    tau:=RestrictedClassFunction(th,H);
    AppendTo(out,"lambda ",Position(Irr(ZZ),lam)," extension degrees of constituents of tau: ",
      List(Filtered(Irr(H),b->ScalarProduct(tau,b)<>0),b->[b[1],ScalarProduct(tau,b)]),"\n");
  od;
od;
CloseStream(out); QUIT;
