OPEN:=[[432,233],[432,529]];;
# S-projection of the monomial characters (Proposition 3.6 of proof_r2.md) for the groups in OPEN.
# Writes one file per group: r2p_p12_<n>_<i>.txt (line 1 degrees of S, line 2 S-parts); then run r2p_p12.py on it.
for p in OPEN do
  G:=SmallGroup(p[1],p[2]); irr:=Irr(G);
  subs:=List(ConjugacyClassesSubgroups(G),Representative);
  isM:=function(chi) return ForAny(subs, H->Index(G,H)=chi[1] and
        ForAny(LinearCharacters(H), l->ScalarProduct(RestrictedClassFunction(chi,H),l)>0)); end;
  S:=Filtered([1..Length(irr)], j->not isM(irr[j]));
  res:=[];
  for H in subs do for lam in LinearCharacters(H) do
    ind:=InducedClassFunction(lam,G);
    AddSet(res, List(S, j->ScalarProduct(ind,irr[j])));
  od; od;
  out:=OutputTextFile(Concatenation("r2p_p12_",String(p[1]),"_",String(p[2]),".txt"),false); SetPrintFormattingStatus(out,false);
  AppendTo(out, List(S,j->irr[j][1]), "\n", res, "\n"); CloseStream(out);
od;
QUIT;
