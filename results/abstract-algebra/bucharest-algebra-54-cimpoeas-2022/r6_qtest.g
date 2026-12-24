# r6_qtest.g : the Q-level atom test of proof_r6.md (Corollary 2.2) for an abstract group Q.
# A1Data(Q) returns: s(Q); the classes of proper subgroups H with HQ' = Q whose permutation character
# Ind_H^Q 1 lies in C(Q) (the "Lagrangian candidates" for a_1); and, for every c in C(Q) of the form
# Ind_H^Q gamma (H proper, gamma a character of H of degree t >= 2), the pairs (|Q:H|, t)
# ("non-Lagrangian candidates"), and whether some c in C(Q) has H = Q (degree = theta(1) needed).
# C(Q) = { c = 1 + sum c_beta beta : c != 1, <c,mu> = 0 for linear mu != 1,
#          sum over the Lin(Q)-orbit [beta] of c_beta' <= floor((beta(1)-1)/|Stab_{Lin(Q)}(beta)|) }.
A1Data:=function(Q)
  local irr,lin,nl,stab,orbrep,orbs,o,b,bounds,s,der,cls,H,pi,inC,lagc,cands,choices,c,vecs,v,
        tabH,indmat,res,i,j,tt,sol,ok,deg,orbmem,dist,combos,cc,x,nonlag,q;
  irr:=Irr(Q); lin:=LinearCharacters(Q);
  nl:=Filtered([1..Length(irr)],i->irr[i][1]>1);
  stab:=List(irr,x->Number(lin,m->m*x=x));
  orbrep:=List(irr,x->Minimum(List(lin,m->Position(irr,m*x))));
  orbs:=Set(orbrep{nl});
  bounds:=List(orbs,o->Int((irr[o][1]-1)/stab[o]));
  s:=1+Sum([1..Length(orbs)],k->irr[orbs[k]][1]*bounds[k]);
  inC:=function(vec) # vec: multiplicities on irr
    local k;
    if vec[Position(irr,lin[1])]<>1 then return false; fi;
    if ForAny(lin,m->m<>lin[1] and vec[Position(irr,m)]<>0) then return false; fi;
    for k in [1..Length(orbs)] do
      if Sum(Filtered(nl,i->orbrep[i]=orbs[k]),i->vec[i])>bounds[k] then return false; fi;
    od;
    return Sum(vec)>1;
  end;
  der:=DerivedSubgroup(Q);
  cls:=List(ConjugacyClassesSubgroups(Q),Representative);
  lagc:=[];
  for H in cls do
    if Size(H)<Size(Q) and Size(ClosureGroup(H,der))=Size(Q) then
      pi:=List(irr,x->ScalarProduct(InducedClassFunction(TrivialCharacter(H),Q),x));
      if inC(pi) then Add(lagc,[Index(Q,H),StructureDescription(H)]); fi;
    fi;
  od;
  # enumerate C(Q)
  combos:=[ List(irr,x->0) ]; combos[1][Position(irr,lin[1])]:=1;
  for o in [1..Length(orbs)] do
    orbmem:=Filtered(nl,i->orbrep[i]=orbs[o]);
    dist:=Filtered(Tuples([0..bounds[o]],Length(orbmem)),t->Sum(t)<=bounds[o]);
    cc:=[];
    for c in combos do for tt in dist do
      v:=ShallowCopy(c); for j in [1..Length(orbmem)] do v[orbmem[j]]:=tt[j]; od; Add(cc,v);
    od; od;
    combos:=cc;
  od;
  combos:=Filtered(combos,v->Sum(v)>1);
  nonlag:=[];
  for H in cls do
    if Size(H)<Size(Q) then
      tabH:=Irr(H);
      indmat:=List(tabH,y->List(irr,x->ScalarProduct(InducedClassFunction(y,Q),x)));
      for v in combos do
        deg:=Sum([1..Length(irr)],i->v[i]*irr[i][1]);
        if deg mod Index(Q,H)=0 and deg/Index(Q,H)>=2 then
          # is v = sum_y x_y Ind(y) with x_y >= 0 integers?  (small search by solving over rationals first)
          sol:=SolutionMat(indmat,v);
          ok:=false;
          if sol<>fail and ForAll(sol,z->IsInt(z) and z>=0) and NullspaceMat(indmat)=[] then ok:=true;
          elif sol<>fail then ok:=fail; fi;  # non-unique or non-integral: undecided, record
          if ok<>false then AddSet(nonlag,[Index(Q,H),deg/Index(Q,H),ok]); fi;
        fi;
      od;
    fi;
  od;
  return rec(s:=s, nC:=Length(combos), degC:=Set(combos,v->Sum([1..Length(irr)],i->v[i]*irr[i][1])),
             lag:=lagc, nonlag:=nonlag);
end;;
