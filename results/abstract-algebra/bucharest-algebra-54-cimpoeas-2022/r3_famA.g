# r3_famA.g : sanity check of the mechanism of Theorem 2.1 (proof_r3.md) on sample non-solvable groups.
# N = solvable residual (perfect). n0 = least index of a subgroup not containing N, H such a subgroup,
# y = Ind_H^G 1 minus its linear constituents. The proof needs: y(1) < n0 and y has a constituent
# whose kernel does not contain N. Both are printed.
out:=OutputTextFile("r3_famA.log",false);; SetPrintFormattingStatus(out,false);;
L:=[["A5",AlternatingGroup(5)],["A6",AlternatingGroup(6)],["A7",AlternatingGroup(7)],
    ["S5",SymmetricGroup(5)],["S6",SymmetricGroup(6)],["S7",SymmetricGroup(7)],
    ["PSL(2,7)",PSL(2,7)],["PSL(2,8)",PSL(2,8)],["PSL(2,11)",PSL(2,11)],["PSL(2,13)",PSL(2,13)],
    ["SL(2,5)",SL(2,5)],["SL(2,7)",SL(2,7)],["SL(2,9)",SL(2,9)],["PGL(2,7)",PGL(2,7)],
    ["GL(2,4)",GL(2,4)],["GL(2,5)",GL(2,5)],["C2xA5",DirectProduct(CyclicGroup(2),AlternatingGroup(5))],
    ["A4xA5",DirectProduct(AlternatingGroup(4),AlternatingGroup(5))],["A5xS3",DirectProduct(AlternatingGroup(5),SymmetricGroup(3))],
    ["(A5xA5):2",WreathProduct(AlternatingGroup(5),SymmetricGroup(2))]];;
for p in L do
  G:=p[2]; if not IsPermGroup(G) then G:=Image(IsomorphismPermGroup(G)); fi;
  N:=Last(DerivedSeriesOfGroup(G));
  best:=fail;
  for cc in ConjugacyClassesSubgroups(G) do H:=Representative(cc);
    if not IsSubset(H,N) and (best=fail or Index(G,H)<Index(G,best)) then best:=H; fi; od;
  H:=best; n0:=Index(G,H);
  pi:=InducedClassFunction(TrivialCharacter(H),G);
  irr:=Irr(G); lin:=Filtered(irr,x->x[1]=1);
  ell:=Sum(lin,mu->ScalarProduct(pi,mu)*mu);
  y:=pi-ell;
  cons:=Filtered(irr,x->ScalarProduct(y,x)<>0);
  nt:=ForAny(cons,x->not IsSubset(KernelOfCharacter(x),N));
  AppendTo(out,p[1]," |G|=",Size(G)," |N|=",Size(N)," n0=",n0," ell(1)=",ell[1]," y(1)=",y[1],
        " y(1)<n0:",y[1]<n0," N-nontrivial constituent:",nt,"\n");
od;
CloseStream(out);
QUIT;
