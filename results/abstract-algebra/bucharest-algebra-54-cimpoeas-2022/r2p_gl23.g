# Example 2.5 of proof_r2.md: in GL(2,3) the irreducible character of degree 4 is decomposable in Dhat_Z.
# Replay: gap -q r2p_gl23.g
G:=SmallGroup(48,29);; Print(StructureDescription(G),"\n");
irr:=Irr(G);; subs:=List(ConjugacyClassesSubgroups(G),Representative);;
InDhat:=function(phi) return ForAll(subs, H->ForAll(LinearCharacters(H),
        l->ScalarProduct(RestrictedClassFunction(phi,H),l)>=0)); end;;
chi4:=First(irr, x->x[1]=4);;
psis:=Filtered(irr, x->x[1]=2 and Size(KernelOfCharacter(x))=1);;
Print("degrees ", List(irr,x->x[1]), "\n");
Print("4-psi in Dhat: ", List(psis, p->InDhat(chi4-p)), "\n");
Print("4-psi-psi' in Dhat: ", InDhat(chi4-psis[1]-psis[2]), "\n");
Print("(4-psi)(1), <4-psi,4-psi>: ", (chi4-psis[1])[1], " ", ScalarProduct(chi4-psis[1],chi4-psis[1]), "\n");
QUIT;
