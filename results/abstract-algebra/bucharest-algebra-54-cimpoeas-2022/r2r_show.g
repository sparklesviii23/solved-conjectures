Read("r2r_orbit.g");
Show:=function(G)
  local irr,r,mons,nonmon,keys,kset,blk,b,I,m,sup;
  irr:=Irr(G); r:=Length(irr); mons:=MonVecs(G,irr);
  nonmon:=Filtered([1..r],i->not ForAny(mons,m->m[i]=1 and Sum(m)=1));
  keys:=List(irr,x->BlockKey(G,x)); kset:=Set(keys); blk:=List(keys,k->Position(kset,k));
  Print("degrees ",List(irr,x->x[1])," nonmon ",nonmon," blocks ",blk,"\n");
  for b in Set(blk{nonmon}) do
    I:=Filtered([1..r],i->blk[i]=b);
    Print(" block ",b," irr ",I,"\n");
    for m in mons do
      sup:=Filtered([1..r],i->m[i]>0);
      if IsSubset(I,sup) and Intersection(sup,nonmon)<>[] then Print("   ",m{I},"\n"); fi;
    od;
  od;
end;;
for p in [[48,29],[48,28],[60,5]] do Print(p,"\n"); Show(SmallGroup(p[1],p[2])); od;
QUIT;
