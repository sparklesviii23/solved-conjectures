# r6_pqt.g : the projective Q-level atom test PQT of proof_r6.md (Theorem 3.2) for an abstract group Q.
# For each cohomology class (a cyclic quotient A/K of the Schur multiplier A of a Schur cover R -> Q;
# K = A is the trivial class), Gam = R/K, eps a faithful linear character of A/K, and B* = Irr(Gam|eps).
# Lin(Q) acts on B*.  For chi0 in U* (least degree g*), PQT asks:
#  (N) chi0 is not Ind_H^Gam(gamma) for a proper subgroup H >= A/K and a character gamma of H;
#  (A) no "candidate" c is Ind_H^Gam(gamma) for a proper H, where a candidate is a character of Gam over
#      eps with <c,chi0> = 1, <c,chi> = 0 (chi in U*, chi <> chi0), c <> chi0, and for psi in B* \ U*
#      sum over the Lin(Q)-orbit of psi of <c,psi'> <= floor((|S_chi0|/|S_psi|)(psi(1)/g* - 1)).
# Pass: some chi0 satisfies (N) and (A). Exceptional values of theta(1): g* and the degrees of candidates.
PQTClass:=function(Gam,Ahat,eps)
  local irr,B,lin,deg,g,U,W,stab,orb,res,c0,bound,mstar,cls,H,irrH,BH,ind,cands,dfs,found,
        degsC,enumC,ok,okN,best,i,o,p,orbsW,cnt;
  irr:=Irr(Gam);
  B:=Filtered([1..Length(irr)],i->RestrictedClassFunction(irr[i],Ahat)=irr[i][1]*eps);
  lin:=Filtered(LinearCharacters(Gam),m->IsSubset(KernelOfCharacter(m),Ahat));
  deg:=List(B,i->irr[i][1]); g:=Gcd(deg);
  U:=Filtered([1..Length(B)],k->deg[k]=g);
  if U=[] then return rec(pass:=false,why:="U empty",g:=g,degs:=deg); fi;
  W:=Difference([1..Length(B)],U);
  stab:=List(B,i->Number(lin,m->m*irr[i]=irr[i]));
  orb:=List(B,i->Minimum(List(lin,m->Position(B,Position(irr,m*irr[i])))));
  cls:=Filtered(List(ConjugacyClassesSubgroups(Gam),Representative),
               H->IsSubset(H,Ahat) and Size(H)<Size(Gam));
  # induction data: for each proper H, the vectors Ind_H^Gam xi on B, xi in Irr(H|eps)
  ind:=[];
  for H in cls do
    irrH:=Filtered(Irr(H),x->RestrictedClassFunction(x,Ahat)=x[1]*eps);
    Add(ind,[Index(Gam,H),List(irrH,x->[x[1],List(B,i->ScalarProduct(InducedClassFunction(x,Gam),irr[i]))]),
             StructureDescription(H/Ahat)]);
  od;
  # is some vector v <= target with constraint check 'good' a sum of the given induced vectors?
  # dfs over induced vectors (with repetition), building v; report (index, t) of hits.
  res:=[];
  for c0 in U do
    # (N): chi0 itself induced from proper H ?
    okN:=[];
    for H in ind do
      dfs:=function(rem,start,t)
        local j,vv,r;
        if ForAll(rem,x->x=0) then AddSet(okN,[H[1],t,H[3]]); return false; fi;
        for j in [start..Length(H[2])] do
          vv:=H[2][j][2];
          if ForAll([1..Length(rem)],k->vv[k]<=rem[k]) then
            r:=rem-vv; if dfs(r,j,t+H[2][j][1]) then return true; fi;
          fi;
        od;
        return false;
      end;
      dfs(List([1..Length(B)],k->Number([c0],x->x=k)),1,0);
    od;
    # bounds
    bound:=rec();
    mstar:=List([1..Length(B)],k->0); mstar[c0]:=1;
    for p in W do
      mstar[p]:=Int(stab[c0]*(deg[p]-g)/(stab[p]*g));
    od;
    orbsW:=Set(orb{W});
    found:=[]; degsC:=[];
    # enumerate candidates c <= mstar with orbit-sum bounds: record degrees; check inducedness via dfs
    for H in ind do
      dfs:=function(cur,start,t)
        local j,vv,nw,o2,okb;
        # cur: current vector (sum of chosen induced vectors), must have cur[c0]<=1, U-others 0
        if cur[c0]=1 and cur<>List([1..Length(B)],k->Number([c0],x->x=k)) then
          AddSet(found,[H[1],t,H[3]]);
        fi;
        for j in [start..Length(H[2])] do
          vv:=H[2][j][2]; nw:=cur+vv;
          if nw[c0]<=1 and ForAll(U,u->u=c0 or nw[u]=0) then
            okb:=ForAll(orbsW,o2->Sum(Filtered(W,k->orb[k]=o2),k->nw[k])<=
                   mstar[First(W,k->orb[k]=o2)]);
            if okb then dfs(nw,j,t+H[2][j][1]); fi;
          fi;
        od;
        return false;
      end;
      dfs(List([1..Length(B)],k->0),1,0);
    od;
    # degrees of all candidates (for the exceptional theta(1) values): max degree s
    cnt:=g+Sum(orbsW,o2->deg[First(W,k->orb[k]=o2)]*mstar[First(W,k->orb[k]=o2)]);
    if found=[] and okN=[] then
      return rec(pass:=true,chi0:=c0,g:=g,s:=cnt,degs:=deg,stab:=stab);
    fi;
    Add(res,rec(chi0:=c0,Nhits:=okN,Ahits:=found,s:=cnt));
  od;
  return rec(pass:=false,g:=g,degs:=deg,stab:=stab,hits:=res);
end;;
PQT:=function(Q)
  local epi,R,A,Ks,K,res,Gam,Ahat,eps,hom,pr;
  res:=[];
  # trivial class
  Add(res,["triv",PQTClass(Q,TrivialSubgroup(Q),TrivialCharacter(TrivialSubgroup(Q)))]);
  epi:=EpimorphismSchurCover(Q); pr:=IsomorphismPcGroup(Source(epi));
  R:=Image(pr); A:=Image(pr,Kernel(epi));
  Ks:=Filtered(List(ConjugacyClassesSubgroups(A),Representative),K->K<>A and IsCyclic(A/K));
  for K in Ks do
    hom:=NaturalHomomorphismByNormalSubgroup(R,K); Gam:=ImagesSource(hom); Ahat:=Image(hom,A);
    eps:=First(Irr(Ahat),x->Size(KernelOfCharacter(x))=1);
    Add(res,[Concatenation("|A/K|=",String(Size(Ahat))),PQTClass(Gam,Ahat,eps)]);
  od;
  return res;
end;;
