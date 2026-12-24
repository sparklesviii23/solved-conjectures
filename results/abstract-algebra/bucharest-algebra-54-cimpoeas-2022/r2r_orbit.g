# r2r_orbit.g : symmetry (Gamma-orbit) obstruction to freeness of M(G).
# Gamma = <twists by Lin(G), Galois, Aut(G)> acting on Irr(G).
# Blocks: central characters on Z(G). Criterion T / O as in relations_r2.md.
MonVecs:=function(G,irr)
  local res, cc, H, lam, ind;
  res:=[];
  for cc in ConjugacyClassesSubgroups(G) do
    H:=Representative(cc);
    for lam in LinearCharacters(H) do
      ind:=InducedClassFunction(lam,G);
      AddSet(res,List(irr,x->ScalarProduct(ind,x)));
    od;
  od;
  return res;
end;;
GammaPerms:=function(G,irr)
  local perms, lin, e, k, A, a, cl, reps, img, newchi, l;
  perms:=[];
  lin:=Filtered(irr,x->x[1]=1);
  for l in lin do Add(perms,PermList(List(irr,x->Position(irr,x*l)))); od;
  e:=Exponent(G);
  for k in PrimeResidues(e) do
    Add(perms,PermList(List(irr,x->Position(irr,GaloisCyc(x,k)))));
  od;
  A:=AutomorphismGroup(G);
  cl:=ConjugacyClasses(G); reps:=List(cl,Representative);
  for a in GeneratorsOfGroup(A) do
    img:=List(reps,g->PositionProperty(cl,c->Image(a,g) in c));
    Add(perms,PermList(List(irr,x->Position(irr,ClassFunction(G,List(img,i->x[i]))))));
  od;
  return Group(Concatenation([()],perms));
end;;
BlockKey:=function(G,x)
  local Z; Z:=Centre(G);
  return List(GeneratorsOfGroup(Z),z->(z^x)/x[1]);
end;;
Analyse:=function(G)
  local irr, r, mons, nonmon, Gam, keys, kset, blk, Uorbs, res, U, In, orbs, s, rows, m, sup, b, row, ok, sub, d, nm, allok;
  irr:=Irr(G); r:=Length(irr);
  mons:=MonVecs(G,irr);
  nonmon:=Filtered([1..r],i->not ForAny(mons,m->m[i]=1 and Sum(m)=1));
  Gam:=GammaPerms(G,irr);
  keys:=List(irr,x->BlockKey(G,x));
  kset:=Set(keys);
  blk:=List(keys,k->Position(kset,k));
  # Gamma acts on blocks
  Uorbs:=Orbits(Gam,[1..r]);  # orbits on Irr
  # union of blocks of a Gamma-orbit of blocks = closure
  res:=[];
  allok:=false;
  for U in Set(List([1..r],i->Set(Filtered([1..r],j->ForAny(Orbit(Gam,i),t->blk[t]=blk[j]))))) do
    In:=Intersection(U,nonmon);
    if In<>[] then
      orbs:=Orbits(Gam,In);
      s:=Length(orbs);
      rows:=[];
      for m in mons do
        sup:=Filtered([1..r],i->m[i]>0);
        if IsSubset(U,sup) and Length(Set(blk{sup}))=1 then
          row:=List(orbs,o->Sum(o,i->m[i]));
          if Sum(row)>0 then AddSet(rows,row); fi;
        fi;
      od;
      nm:=Minimum(List(rows,Sum));
      # Criterion O: no s-subset of rows with det +-1
      ok:=true;
      if s<=6 and Binomial(Length(rows),s)<=200000 then
        for sub in Combinations(rows,s) do
          d:=DeterminantMat(sub);
          if d=1 or d=-1 then ok:=false; break; fi;
        od;
      else ok:=fail; fi;
      Add(res,[Length(In),s,nm,ok]);
      if ok=true then allok:=true; fi;
    fi;
  od;
  return [r,Length(nonmon),allok,res];
end;;
