QQ:=SmallGroup(48,28);; OUTF:="r5_2O_qdata.txt";;
# r5_qdata.g : Q-level data for a group Q (proof_r5.md, Sections 2-3). Set QQ and OUTF before reading.
# Writes: D (degrees), L (linear flags), S i j [vector of beta_i*beta_j],
# C n cls [vector] for Ind_C^Q delta over cyclic subgroups C (n = |C|, cls = size of the class of a generator),
# H n [vector] for Ind_H^Q delta over all subgroup classes H (the monomial characters of Q).
Q:=QQ;; irr:=Irr(Q);; k:=Length(irr);;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
AppendTo(out,"D ",List(irr,x->x[1]),"\n");
for i in [1..k] do for j in [i..k] do
  AppendTo(out,"S ",i," ",j," ",List(irr,x->ScalarProduct(irr[i]*irr[j],x)),"\n");
od; od;
for cc in ConjugacyClassesSubgroups(Q) do
  C:=Representative(cc);
  for d in LinearCharacters(C) do
    v:=List(irr,x->ScalarProduct(InducedClassFunction(d,Q),x));
    AppendTo(out,"H ",Size(C)," ",v,"\n");
    if IsCyclic(C) then
      g:=MinimalGeneratingSet(C); if g=[] then g:=[One(Q)]; fi;
      AppendTo(out,"C ",Size(C)," ",Size(ConjugacyClass(Q,g[1]))," ",v,"\n");
    fi;
  od;
od;
CloseStream(out); QUIT;
