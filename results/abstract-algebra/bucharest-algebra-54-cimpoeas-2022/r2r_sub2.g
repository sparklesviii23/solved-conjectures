# r2r_sub2.g : G = SmallGroup(96,204) is monomial and contains K = SL(2,3); the SL(2,3) relation collapses.
Read("r2r_orbit.g");
G:=SmallGroup(96,204); irr:=Irr(G); mons:=MonVecs(G,irr);
Print("IsMonomialGroup: ",IsMonomialGroup(G),"; every irreducible is a monomial character: ",
  ForAll([1..Length(irr)],j->ForAny(mons,m->m[j]=1 and Sum(m)=1)),"\n");
K:=First(List(ConjugacyClassesSubgroups(G),Representative),H->Size(H)=24 and IdGroup(H)=[24,3]);
Print("K = SL(2,3): ",IdGroup(K),"\n");
irrK:=Irr(K); ZK:=Centre(K);
fK:=Filtered(irrK,x->x[1]=2 and x[Position(ConjugacyClasses(K),ConjugacyClass(K,First(Elements(ZK),z->Order(z)=2)))]<0);
# the four atoms of the faithful block of K: pair sums and the triple
at:=[fK[1]+fK[2],fK[1]+fK[3],fK[2]+fK[3],fK[1]+fK[2]+fK[3]];
Print("K-atoms are monomial characters of K: ",ForAll(at,a->a in List(MonVecs(K,irrK),v->Sum([1..Length(v)],j->v[j]*irrK[j]))),"\n");
for a in at do Print("Ind_K^G of K-atom = ",List(irr,x->ScalarProduct(InducedClassFunction(a,G),x)),"\n"); od;
Print("degrees of Irr(G): ",List(irr,x->x[1]),"\n");
QUIT;
