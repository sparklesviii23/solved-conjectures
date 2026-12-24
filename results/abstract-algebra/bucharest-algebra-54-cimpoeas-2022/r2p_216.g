# S-projection of the monomial characters of SmallGroup(216,86) (Proposition 12 test in proof_r2.md).
# Replay: gap -q r2p_216.g ; python -I r2p_216.py r2p_216.txt
G:=SmallGroup(216,86);; irr:=Irr(G);;
subs:=List(ConjugacyClassesSubgroups(G),Representative);;
isM:=function(chi) return ForAny(subs, H->Index(G,H)=chi[1] and
        ForAny(LinearCharacters(H), l->ScalarProduct(RestrictedClassFunction(chi,H),l)>0)); end;;
S:=Filtered([1..Length(irr)], j->not isM(irr[j]));;
res:=[];;
for H in subs do for lam in LinearCharacters(H) do
  ind:=InducedClassFunction(lam,G);
  AddSet(res, List(S, j->ScalarProduct(ind,irr[j])));
od; od;
out:=OutputTextFile("r2p_216.txt",false);; SetPrintFormattingStatus(out,false);;
AppendTo(out, List(S,j->irr[j][1]), "\n", res, "\n");; CloseStream(out);;
QUIT;
