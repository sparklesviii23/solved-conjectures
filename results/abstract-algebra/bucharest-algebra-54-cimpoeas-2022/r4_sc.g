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
