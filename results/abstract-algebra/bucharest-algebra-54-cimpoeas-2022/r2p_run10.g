OPEN:=[[480,256],[480,257],[480,968],[480,969],[480,971],[480,974],[480,1016],[480,1017],[480,1020]];; OUTF:="r2p_p10_451_500.log";;
# Certificate of Proposition 10 in proof_r2.md, for the groups listed in OPEN (pairs [n,i]).
# For each certified non-monomial psi: candidates for the unique atom a_psi are the monomial characters v
# with <v,psi>=1, v <= (coordinatewise minimum of all monomial characters containing psi), all other
# constituents uncertified.  c_psi(chi) = min over candidates of <v,chi>.
# Test: phi_chi := chi - sum_psi c_psi(chi) psi must lie in Dhat, i.e. <Res_H phi, lam> >= 0 for all H, lam in Lin(H).
# Output: n i "P10" (not free) or "open", with the failing chi degree and subgroup order.
# Before that, test of Corollary 3.3 ("P13"): a permutation character pi_H with pi_H - 1 irreducible and
# non-monomial gives a contradiction (pi_H - 1 must lie in M(G)).
P10:=function(G)
  local irr, subs, mono, isM, cert, S, unc, psi, vecs, H, lam, ind, mins, cand, c, chi, phi, j, bad, cs;
  irr:=Irr(G);
  subs:=List(ConjugacyClassesSubgroups(G),Representative);
  mono:=Filtered(subs, H->Size(H)<Size(G) and IsMonomial(H));
  isM:=function(chi) return ForAny(subs, H->Index(G,H)=chi[1] and
        ForAny(LinearCharacters(H), l->ScalarProduct(RestrictedClassFunction(chi,H),l)>0)); end;
  cert:=function(chi) if chi[1]<=3 then return true; fi;
        return ForAny(mono, H->Size(H)>=chi[1]^2 and
          ScalarProduct(RestrictedClassFunction(chi,H),RestrictedClassFunction(chi,H))=1); end;
  S:=Filtered([1..Length(irr)], j->not isM(irr[j]));
  unc:=Filtered([1..Length(irr)], j->not cert(irr[j]));
  for H in subs do
    phi:=InducedClassFunction(TrivialCharacter(H),G)-TrivialCharacter(G);
    if Size(H)<Size(G) and ScalarProduct(phi,phi)=1 and not isM(phi) then return ["P13", Size(H)]; fi;
  od;
  cs:=[];
  for psi in Filtered(S, j->not j in unc) do
    vecs:=[];
    for H in subs do for lam in LinearCharacters(H) do
      if ScalarProduct(RestrictedClassFunction(irr[psi],H),lam)>0 then
        ind:=InducedClassFunction(lam,G);
        Add(vecs, List(irr, x->ScalarProduct(ind,x)));
      fi; od; od;
    mins:=List([1..Length(irr)], j->Minimum(List(vecs,v->v[j])));
    cand:=Filtered(vecs, v->v[psi]=1 and ForAll([1..Length(irr)], j->v[j]<=mins[j]) and
          ForAll([1..Length(irr)], j->j=psi or v[j]=0 or j in unc));
    if cand=[] then return ["P9"]; fi;
    Add(cs, [psi, List([1..Length(irr)], j->Minimum(List(cand,v->v[j])))]);
  od;
  for j in unc do
    phi:=irr[j];
    for c in cs do phi:=phi-c[2][j]*irr[c[1]]; od;
    for H in subs do
      bad:=First(LinearCharacters(H), l->ScalarProduct(RestrictedClassFunction(phi,H),l)<0);
      if bad<>fail then return ["P10", irr[j][1], Size(H)]; fi;
    od;
  od;
  return ["open"];
end;;
out:=OutputTextFile(OUTF,false);
SetPrintFormattingStatus(out,false);
for p in OPEN do
  AppendTo(out,p[1]," ",p[2]," ",P10(SmallGroup(p[1],p[2])),"\n");
od;
CloseStream(out);
QUIT;
