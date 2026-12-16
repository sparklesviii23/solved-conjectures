# Induce the trivial character of the subfield subgroup SL(2,4) to G = SL(2,64); print degrees and multiplicities.
G:=SL(2,64);;
L:=SL(2,4);;            # matrices over GF(4) are also matrices over GF(64)
Print("L subgroup of G: ",IsSubgroup(G,L)," |G|=",Size(G)," |L|=",Size(L),"\n");
irr:=Irr(G);;
ind:=InducedClassFunction(TrivialCharacter(L),G);;
m:=List(irr,x->ScalarProduct(ind,x));;
deg:=List(irr,x->x[1]);;
for d in Set(deg) do
  Print("degree ",d,": multiplicities ",Collected(m{Filtered([1..Length(irr)],i->deg[i]=d)}),"\n");
od;
QUIT;
