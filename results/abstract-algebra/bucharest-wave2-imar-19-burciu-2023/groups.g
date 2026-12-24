# answer.md, Steps 2 and 8: perfect groups of small order; type of Z(Vec_A5).
Print("orders n in [2..168] with a perfect group, and their number:\n");
for n in [2..168] do
  if NumberPerfectGroups(n) > 0 then Print(n, ": ", NumberPerfectGroups(n), "\n"); fi;
od;
G := AlternatingGroup(5);;
Print("A5 centre size: ", Size(Centre(G)), "\n");
L := [];;
for c in ConjugacyClasses(G) do
  C := Centralizer(G, Representative(c));
  Print("class size ", Size(c), ", centralizer ", StructureDescription(C), "\n");
  for chi in Irr(C) do Add(L, Size(c) * chi[1]); od;
od;
Print("rank of Z(Vec_A5): ", Length(L), "; type ", Collected(L), "; sum of squares ", Sum(L, x -> x^2), "\n");

Print("Schur multiplier invariants: A5 ", AbelianInvariantsMultiplier(G),
      ", V4 ", AbelianInvariantsMultiplier(Group((1,2)(3,4),(1,3)(2,4))),
      ", C3 ", AbelianInvariantsMultiplier(CyclicGroup(3)),
      ", C5 ", AbelianInvariantsMultiplier(CyclicGroup(5)), "\n");
Print("number of irreducible characters: A5 ", Length(Irr(G)), ", SL(2,5) ", Length(Irr(SL(2,5))), "\n");
QUIT;
