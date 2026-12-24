# r3_famU.g : checks Theorem 4.3 (proof_r3.md) on groups G with G/Z(G) = S4 and non-abelian preimage P of V4.
# Prints: the block degrees, TestMonomial for a and b, whether Ind_S^G(a_S) = a+c and Ind_S^G(b_S) = b+c
# (S = preimage of a Sylow 2-subgroup of G/Z), and whether some nu in Lin(T|lambda), T = <Z,y> with y of
# order 3 modulo Z, has Ind_T^G nu = a+b+c.
out:=OutputTextFile("r3_famU.log",false);; SetPrintFormattingStatus(out,false);;
CheckU:=function(name,G)
  local Z,hom,Q,V,P,z,lam,B,a,b,c,S,T,y,nus,ok1,ok2,ok3;
  Z:=Centre(G); hom:=NaturalHomomorphismByNormalSubgroup(G,Z); Q:=ImagesSource(hom);
  if IdGroup(Q)<>[24,12] then AppendTo(out,name," G/Z is not S4\n"); return; fi;
  V:=Filtered(NormalSubgroups(Q),N->Size(N)=4)[1]; P:=PreImagesSet(hom,V);
  if IsAbelian(P) then AppendTo(out,name," P abelian\n"); return; fi;
  z:=First(Elements(DerivedSubgroup(P)),g->Order(g)=2);
  lam:=First(Irr(Z),l->z^l=-1);
  B:=Filtered(Irr(G),x->ScalarProduct(RestrictedClassFunction(x,Z),lam)<>0);
  SortBy(B,x->x[1]);
  a:=B[1]; b:=B[2]; c:=B[3];
  S:=PreImagesSet(hom,SylowSubgroup(Q,2));
  ok1:=InducedClassFunction(RestrictedClassFunction(a,S),G)=a+c and
       InducedClassFunction(RestrictedClassFunction(b,S),G)=b+c;
  y:=First(Elements(G),g->Order(Image(hom,g))=3); T:=ClosureGroup(Z,y);
  nus:=Filtered(LinearCharacters(T),nu->ScalarProduct(RestrictedClassFunction(nu,Z),lam)<>0);
  ok3:=ForAny(nus,nu->InducedClassFunction(nu,G)=a+b+c);
  AppendTo(out,name," |G|=",Size(G)," |Z|=",Size(Z)," block degrees:",List(B,x->x[1]),
    " a,b monomial:",[TestMonomial(a).isMonomial,TestMonomial(b).isMonomial],
    " a_S,b_S monomial:",[TestMonomial(RestrictedClassFunction(a,S)).isMonomial,
                           TestMonomial(RestrictedClassFunction(b,S)).isMonomial],
    " Ind_S(a_S)=a+c & Ind_S(b_S)=b+c:",ok1," some Ind_T nu=a+b+c:",ok3,"\n");
end;;
for id in [[48,28],[48,29],[96,67],[96,192],[144,121],[144,122],[192,187],[192,963],[240,102],
           [288,400],[288,903],[384,582],[384,5614],[576,1988],[768,1085352],[768,1086041]] do
  CheckU(Concatenation("SmallGroup",String(id)),SmallGroup(id[1],id[2])); od;
CheckU("GL(2,3)xC2xC2",DirectProduct(SmallGroup(48,29),SmallGroup(4,2)));
CheckU("GL(2,3)xC5",DirectProduct(SmallGroup(48,29),CyclicGroup(5)));
CloseStream(out);
QUIT;
