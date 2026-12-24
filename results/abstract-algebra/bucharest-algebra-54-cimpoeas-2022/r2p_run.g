LO:=451;; HI:=500;;
# Certificates from proof_r2.md (Theorem 7 and Proposition 9), for every non-monomial group of order in [LO..HI].
# "cert" = irreducible character that is indecomposable in Dhat_Z(G) by Lemma 4/5:
#    degree <= 3, or irreducible restriction to a monomial subgroup.
# Output per group: n i r #S #uncertified [degrees of uncertified] T7 (all certified => not free by Theorem 7)
#   and, if not all certified, P9: for each certified non-monomial psi the test of Proposition 9.
# Replay: (echo 'LO:=1;; HI:=300;;'; cat r2p_crit.g) > r2p_run.g && gap -q r2p_run.g
Crit:=function(G)
  local irr, subs, mono, isM, cert, S, unc, res, psi, vecs, H, lam, ind, v, mins, ok, p9, cc;
  irr:=Irr(G);
  subs:=List(ConjugacyClassesSubgroups(G),Representative);
  mono:=Filtered(subs, H->Size(H)<Size(G) and IsMonomial(H));
  isM:=function(chi) return ForAny(subs, H->Index(G,H)=chi[1] and
        ForAny(LinearCharacters(H), l->ScalarProduct(RestrictedClassFunction(chi,H),l)>0)); end;
  cert:=function(chi) local r; if chi[1]<=3 then return true; fi;
        return ForAny(mono, H->Size(H)>=chi[1]^2 and
          ScalarProduct(RestrictedClassFunction(chi,H),RestrictedClassFunction(chi,H))=1); end;
  S:=Filtered([1..Length(irr)], j->not isM(irr[j]));
  unc:=Filtered([1..Length(irr)], j->not cert(irr[j]));
  res:=[Length(irr), Length(S), Length(unc), List(unc,j->irr[j][1])];
  if unc=[] then Add(res,"T7"); return res; fi;
  p9:=[];
  for psi in Filtered(S, j->not j in unc) do
    vecs:=[];
    for H in subs do for lam in LinearCharacters(H) do
      if ScalarProduct(RestrictedClassFunction(irr[psi],H),lam)>0 then
        ind:=InducedClassFunction(lam,G);
        Add(vecs, List(irr, x->ScalarProduct(ind,x)));
      fi; od; od;
    mins:=List([1..Length(irr)], j->Minimum(List(vecs,v->v[j])));
    ok:=ForAny(vecs, v->v[psi]=1 and ForAll([1..Length(irr)], j->v[j]<=mins[j]) and
          ForAll([1..Length(irr)], j->j=psi or v[j]=0 or j in unc));
    Add(p9, ok);
  od;
  if ForAny(p9, x->x=false) then Add(res,"P9"); else Add(res,"open"); fi;
  return res;
end;;
out:=OutputTextFile(Concatenation("r2p_crit_",String(LO),"_",String(HI),".log"),false);
SetPrintFormattingStatus(out,false);
for n in [LO..HI] do
  if not (IsPrimePowerInt(n) or n=1) then
  for i in [1..NrSmallGroups(n)] do
    G:=SmallGroup(n,i);
    if not IsMonomialGroup(G) then
      AppendTo(out,n," ",i," ",Crit(G),"\n");
    fi;
  od; fi;
od;
CloseStream(out);
QUIT;
