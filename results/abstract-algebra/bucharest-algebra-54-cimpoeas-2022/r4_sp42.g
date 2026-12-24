# r4_sp42.g : solvable non-abelian subgroups Q of Sp(4,2) (up to conjugacy) acting on V = F_2^4 with no
# nonzero Q-invariant totally isotropic subspace ("anisotropic"). Reports order, structure, whether Q' is
# abelian, O_2(Q), the Sylow 2- and 3-subgroups, the Schur multiplier of the Sylow 2-subgroup, and whether
# Q preserves a quadratic form of plus or minus type (needed when Z(G) has 2-part of order 2).
S:=Sp(4,2);; J:=InvariantBilinearForm(S).matrix;;
iso:=function(W) return ForAll(W,u->ForAll(W,v->u*J*v=0*Z(2))); end;;
aniso:=function(Q) local M,subs;
  M:=GModuleByMats(GeneratorsOfGroup(Q),GF(2));
  subs:=MTX.BasesSubmodules(M);
  return ForAll(subs,b->Length(b)=0 or Length(b)=4 or not iso(b));
end;;
# quadratic forms q with polarization J: q(x) = sum_{i<j} J[i][j] x_i x_j + sum_i a_i x_i ; type by number of zeros
V:=Elements(GF(2)^4);;
qf:=function(a) return x->Sum([1..4],i->a[i]*x[i])+Sum([1..4],i->Sum([i+1..4],j->J[i][j]*x[i]*x[j])); end;;
forms:=List(Elements(GF(2)^4),a->qf(a));;
qtype:=function(q) local n; n:=Number(V,x->IsZero(q(x))); if n=10 then return 1; elif n=6 then return -1; fi; return 0; end;;
pres:=function(Q,q) return ForAll(GeneratorsOfGroup(Q),g->ForAll(V,x->q(x*g)=q(x))); end;;
inO:=function(Q,e) return ForAny(forms,q->qtype(q)=e and pres(Q,q)); end;;
cls:=ConjugacyClassesSubgroups(S);;
out:=OutputTextFile("r4_sp42.txt",false);; SetPrintFormattingStatus(out,false);;
AppendTo(out,"Sp(4,2) classes of subgroups: ",Length(cls),"\n");
for c in cls do Q:=Representative(c);
  if IsSolvableGroup(Q) and not IsAbelian(Q) and aniso(Q) then
    P2:=SylowSubgroup(Q,2); P3:=SylowSubgroup(Q,3);
    AppendTo(out,Size(Q)," ",StructureDescription(Q)," met=",IsAbelian(DerivedSubgroup(Q)),
      " O2=",Size(PCore(Q,2))," Syl2=",StructureDescription(P2)," M(Syl2)=",AbelianInvariantsMultiplier(P2),
      " Syl3cyc=",IsCyclic(P3)," inO+=",inO(Q,1)," inO-=",inO(Q,-1),"\n");
  fi;
od;
CloseStream(out); QUIT;
