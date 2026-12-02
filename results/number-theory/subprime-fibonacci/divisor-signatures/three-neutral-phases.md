# Three neutral phases share a bounded invariant polygon

**Pomirleanu Vlad-Andrei · 2 December 2026**

Use the four [raw-pair neutral matrices](neutral-phase-matrices.md) A=(1,3;6,8)/10, B=(5,15;2,4)/10, C=(3,5;10,26)/28, D=(21,35;4,8)/28, labelled respectively (5,1,1),(1,5,1),(7,1,2),(1,7,2). Any genuine orbit whose tail uses only B,C,D eventually cycles, with arbitrary switching. Consequently an escaping orbit made eventually entirely of neutral phases must use A infinitely often.

The rational certificate is the nonnegative downwards-closed polygon
     x≤395, y≤225, 2x+5y≤1215, 4x+7y≤2133.
Its vertices are (0,0),(395,0),(395,79),(360,99),(45,225),(0,225). It is invariant under B,C,D: all matrices are positive, so it suffices to check their images on the three upper vertices (the other three are coordinatewise dominated). Exact integer substitution of the matrix numerators and multiplying by their denominators gives all four output inequalities; 18 vertex-image checks were replayed including the dominated vertices. For example B(45,225)=(360,99), C(45,225)=(45,225), D(395,79)=(395,79). Any positive seed lies in some scaled polygon. Every genuine checkpoint after it remains bounded under arbitrary choices of B,C,D, so some integral checkpoint must repeat, and the original time evolution is deterministic. This conclusion requires no arithmetic primality checks for the invariant itself.

An independent mod-3 reduction constrains the needed A runs. For a primitive pair reduce the two entries mod 3 and coarsen to four projective states denoted ∞=(0,1), 0=(1,0), +=(1,1), −=(1,−1). Along an escaping orbit all odd sums can be taken >3 (finitely many smaller states, recurrence would cycle). The odd steps in all four neutral types have divisors 1,5 or 7, so any sum zero mod3 is forbidden; halve steps simply use inverse 2 mod3. The exact transition table is:
     ∞: C→+, D→+;    0: B→+;   +: A→−;   −: A→+, B→−, C→−, D→−.
All unspecified transitions are forbidden; parity or other primes could exclude more. After the finite prefix, any run of consecutive A between other labels must therefore have even length. The remaining neutral question can be studied in the central − state using {A²,B,C,D}, but A² is not covered by this polygon. The unrestricted Conway conjecture remains open.

[Exact Python replay](verify_three_neutral_phases.py).
