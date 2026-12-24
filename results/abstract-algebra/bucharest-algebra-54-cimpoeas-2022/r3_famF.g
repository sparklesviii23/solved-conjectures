# r3_famF.g : checks the hypotheses and the conclusion of Theorem 3.3 (proof_r3.md) on sample groups.
# P = Fitting subgroup, Z = Z(G). For every lambda in Irr(Z) with a unique theta in Irr(P|lambda) of degree
# sqrt|P:Z| (fully ramified) it prints: P/Z abelian, G/P abelian, the number of G-invariant Lagrangians,
# the degrees in Irr(G|lambda), and GAP's TestMonomial verdict on those characters.
out:=OutputTextFile("r3_famF.log",false);; SetPrintFormattingStatus(out,false);;
CheckF:=function(name,G)
  local P,Z,irrZ,irrP,irrG,lam,th,B,Lag,d,mon,kl;
  P:=FittingSubgroup(G); Z:=Centre(G);
  irrZ:=Irr(Z); irrP:=Irr(P); irrG:=Irr(G);
  for lam in irrZ do
    th:=Filtered(irrP,t->ScalarProduct(RestrictedClassFunction(t,Z),lam)<>0);
    if Length(th)=1 and th[1][1]^2=Index(P,Z) and th[1][1]>1 then
      th:=th[1]; d:=th[1]; kl:=KernelOfCharacter(lam);
      Lag:=Filtered(NormalSubgroups(G),L->IsSubset(P,L) and IsSubset(L,Z) and Index(P,L)=d
                    and IsSubset(kl,DerivedSubgroup(L)));
      B:=Filtered(irrG,x->ScalarProduct(RestrictedClassFunction(x,Z),lam)<>0);
      mon:=List(B,x->TestMonomial(x).isMonomial);
      AppendTo(out,name," |G|=",Size(G)," |P|=",Size(P)," |Z|=",Size(Z)," theta(1)=",d,
        " P/Z ab:",IsAbelian(P/Z)," G/P ab:",IsAbelian(G/P)," invariant Lagrangians:",Length(Lag),
        " degrees:",Set(List(B,x->x[1]))," #B=",Length(B)," monomial flags:",Set(mon),"\n");
      return;
    fi;
  od;
  AppendTo(out,name," no fully ramified theta found\n");
end;;
for id in [[24,3],[48,33],[72,3],[108,15],[160,199],[216,3],[375,2],[768,1083577]] do
  CheckF(Concatenation("SmallGroup",String(id)),SmallGroup(id[1],id[2])); od;
# constructed members: E extraspecial, a an automorphism of order m centralising Z(E)
Build:=function(E,m) local A,a,z,x,k,t;
  A:=AutomorphismGroup(E); z:=Centre(E);
  for t in [1..20000] do
    x:=Random(A); k:=Order(x);
    if k mod m=0 then a:=x^(k/m);
      if ForAll(GeneratorsOfGroup(z),g->Image(a,g)=g) then
        return SemidirectProduct(Group(a),IdentityMapping(Group(a)),E); fi; fi;
  od;
  return fail;
end;;
G:=Build(ExtraspecialGroup(2^5,"-"),5);; CheckF("2^{1+4}_-:C5",G);
G:=Build(ExtraspecialGroup(3^5,3),5);; CheckF("3^{1+4}_+:C5",G);
G:=Build(ExtraspecialGroup(7^3,7),8);; CheckF("7^{1+2}_+:C8",G);
G:=Build(ExtraspecialGroup(2^7,"-"),9);; CheckF("2^{1+6}_-:C9",G);
CloseStream(out);
QUIT;
