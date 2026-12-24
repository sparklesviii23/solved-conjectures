# r6_weil81.g : Weil-bound refinement (proof_r6.md Lemma 1.2, Corollary 2.1(v)) for the tops Q <= Sp(4,3)
# whose trivial class passes PQT with s >= 9 = theta(1).  The only possible atom a_1 is then theta-hat*c
# with c in C(Q) of degree 9 = theta(1) (W = 0, H = Q), and c must satisfy |c(x)|^2 <= |C_V(x)| for all x.
# For each such Q we list the members of C(Q) of degree 9 that satisfy the bound (expected: none).
S:=Sp(4,3);; form:=InvariantBilinearForm(S).matrix;;
Aniso:=function(Q)
  local M,subs;
  M:=GModuleByMats(GeneratorsOfGroup(Q),GF(3));
  subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=4 or ForAny(b,u->ForAny(b,w->u*form*w<>0*Z(3))));
end;;
qs:=Filtered(List(ConjugacyClassesSubgroups(S),Representative),
      Q->Size(Q) in [160,192,384] and IsSolvableGroup(Q) and not IsAbelian(Q) and Aniso(Q));;
out:=OutputTextFile("r6_weil81.txt",false);; SetPrintFormattingStatus(out,false);;
for Q in qs do
  irr:=Irr(Q); lin:=LinearCharacters(Q); cc:=ConjugacyClasses(Q);
  fix:=List(cc,c->3^(4-RankMat(Representative(c)-One(Representative(c)))));
  nl:=Filtered([1..Length(irr)],i->irr[i][1]>1);
  stab:=List(irr,x->Number(lin,m->m*x=x));
  orbrep:=List(irr,x->Minimum(List(lin,m->Position(irr,m*x))));
  orbs:=Set(orbrep{nl});
  bounds:=List(orbs,o->Int((irr[o][1]-1)/stab[o]));
  # enumerate c = 1 + sum, degree exactly 9
  one:=Position(irr,TrivialCharacter(Q));
  cands:=[];
  rec_:=function(k,vec,deg)
    local orbmem,tt,v,j,d;
    if deg>9 then return; fi;
    if k>Length(orbs) then if deg=9 then Add(cands,ShallowCopy(vec)); fi; return; fi;
    orbmem:=Filtered(nl,i->orbrep[i]=orbs[k]);
    for tt in Filtered(Tuples([0..bounds[k]],Length(orbmem)),t->Sum(t)<=bounds[k]) do
      v:=ShallowCopy(vec); d:=deg;
      for j in [1..Length(orbmem)] do v[orbmem[j]]:=tt[j]; d:=d+tt[j]*irr[orbmem[j]][1]; od;
      rec_(k+1,v,d);
    od;
  end;
  v0:=List(irr,x->0); v0[one]:=1; rec_(1,v0,1);
  # r = |c(x)|^2 is a totally real cyclotomic; "every Galois conjugate of r is <= n" is decided exactly:
  # the minimal polynomial p of r is real-rooted, and its roots are <= n iff the coefficients of
  # p(n - y) alternate in sign (Descartes). The set of conditions over all x is Galois-stable.
  leq:=function(r,n)
    local y,p,q,co,d;
    if IsRat(r) then return r<=n; fi;
    y:=Indeterminate(Rationals,"y"); p:=MinimalPolynomial(Rationals,r);
    q:=Value(p,n-y); co:=CoefficientsOfUnivariatePolynomial(q); d:=Length(co)-1;
    if co[d+1]<0 then co:=-co; fi;
    return ForAll([0..d],i->(-1)^(d-i)*co[i+1]>=0);
  end;
  nrm:=function(z) return z*ComplexConjugate(z); end;
  surv:=Filtered(cands,v->ForAll([1..Length(cc)],k->
          leq(nrm(Sum([1..Length(irr)],i->v[i]*irr[i][k])),fix[k])));
  AppendTo(out,Size(Q)," ",StructureDescription(Q)," candidates of degree 9: ",Length(cands),
    "; satisfying the Weil bound: ",Length(surv),"\n");
od;
CloseStream(out); QUIT;
