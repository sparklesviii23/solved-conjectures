L:=[[108,15],[120,15],[120,34],[120,35],[120,5],[144,121],[144,122],[144,157],[144,36],[160,199],[168,22],[168,42],[180,19],[192,187],[192,204],[192,963],[216,100],[216,25],[216,3],[216,38],[216,88],[240,102],[240,103],[240,154],[240,189],[240,89],[240,90],[240,91],[240,92],[240,93],[24,3],[264,12],[288,400],[288,638],[288,77],[288,860],[288,903],[300,22],[312,25],[320,1581],[320,1582],[320,1586],[324,111],[336,114],[336,115],[336,116],[336,170],[336,208],[336,209],[360,118],[360,119],[360,122],[360,14],[360,51],[360,89],[375,2],[384,5614],[384,582],[384,620],[408,14],[420,13],[432,239],[432,240],[432,241],[432,273],[432,275],[432,329],[432,42],[432,531],[432,57],[456,22],[480,1020],[480,1046],[480,217],[480,218],[480,220],[480,221],[480,257],[480,660],[480,943],[480,946],[48,28],[48,29],[48,33],[504,126],[504,156],[504,157],[504,22],[528,125],[528,87],[528,88],[540,31],[540,41],[552,12],[576,1988],[576,207],[576,3624],[576,5472],[576,8273],[576,8274],[576,8276],[576,8277],[576,8281],[576,8282],[576,8360],[600,14],[600,144],[600,147],[600,54],[60,5],[72,25],[72,3],[96,192],[96,67],[96,74],[768,1083577],[768,1085352],[768,1086041]];; OUTF:="r4_sc_le768.txt";;
# r4_sc.g : the counting criterion SC of proof_r4.md (Theorem 1.2) on solvable core groups.
# Input: list L of [order,id] (read before this file) and OUTF. Uses the character table only.
# For each faithful central character lambda of Z = Z(G): block degrees, theta(1) = sqrt|F/Z|,
# whether theta extends (some degree equals theta(1)), g = gcd of degrees, and SC:
#   for all chi0 in U (degree g) and psi in B \ U:  [Stab(psi) : Stab(psi) cap Stab(chi0)] >= psi(1)/g,
# Stab taken in Lambda = linear characters of G with Z in the kernel.
SCrec:=function(G)
  local Z,F,Q,irr,lin,res,lams,keys,lam,I,degs,g,U,W,stab,ok,c0,psi,s,t,th,ext,met;
  Z:=Centre(G); F:=FittingSubgroup(G); Q:=G/F;
  th:=RootInt(Size(F)/Size(Z)); irr:=Irr(G);
  lin:=Filtered(LinearCharacters(G),m->IsSubset(KernelOfCharacter(m),Z));
  met:=IsAbelian(DerivedSubgroup(Q));
  keys:=List(irr,x->List(GeneratorsOfGroup(Z),z->z^x/x[1]));
  res:=[];
  for lam in Set(keys) do
    I:=Filtered([1..Length(irr)],j->keys[j]=lam);
    if Size(KernelOfCharacter(irr[I[1]]))=1 then
      degs:=List(irr{I},x->x[1]); g:=Gcd(degs);
      U:=Filtered(I,j->irr[j][1]=g); W:=Difference(I,U);
      stab:=function(j) return Filtered(lin,m->m*irr[j]=irr[j]); end;
      ok:=true;
      for c0 in U do for psi in W do
        s:=stab(psi); t:=Filtered(s,m->m*irr[c0]=irr[c0]);
        if Length(s)/Length(t) < irr[psi][1]/g then ok:=false; fi;
      od; od;
      Add(res,rec(degs:=Collected(degs),g:=g,th:=th,ext:=(g=th and Minimum(degs)=th),sc:=ok and U<>[]));
    fi;
  od;
  return rec(Qab:=IsAbelian(Q),Qmet:=met,Q:=StructureDescription(Q),blocks:=res);
end;;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
for p in L do
  G:=SmallGroup(p[1],p[2]);
  if IsSolvableGroup(G) then
    r:=SCrec(G);
    AppendTo(out,p[1],"_",p[2]," Q=",r.Q," ab=",r.Qab," met=",r.Qmet," nblocks=",Length(r.blocks),
      " ext=",Set(List(r.blocks,b->b.ext))," SC=",Set(List(r.blocks,b->b.sc)),
      " degs=",r.blocks[1].degs," th=",r.blocks[1].th,"\n");
  fi;
od;
CloseStream(out);
QUIT;
