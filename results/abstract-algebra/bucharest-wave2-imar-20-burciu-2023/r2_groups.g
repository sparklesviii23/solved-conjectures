# Round 2 group facts (answer_r2.md, Section 3).
# 1. Orders n < 28224 = 168^2 with a perfect group of order n, n <= 168 suffices since |G|^2 <= N.
Print("perfect group orders <= 168: ", Filtered([1..168], n -> NumberPerfectGroups(n) > 0), "\n");
Print("number of perfect groups of order 120: ", NumberPerfectGroups(120), "\n");
G := SL(2,5);
Print("SL(2,5): order ", Size(G), ", centre order ", Size(Centre(G)),
      ", Schur multiplier ", AbelianInvariantsMultiplier(G), "\n");
A := AlternatingGroup(5);
Print("A5: Schur multiplier ", AbelianInvariantsMultiplier(A), "\n");
Print("SL(2,5) irreducible degrees ", List(Irr(G), Degree), "\n");
Print("degrees of irreducibles of SL(2,5) nontrivial on the centre ",
      List(Filtered(Irr(G), chi -> not IsSubset(KernelOfCharacter(chi), Centre(G))), Degree), "\n");
QUIT;
