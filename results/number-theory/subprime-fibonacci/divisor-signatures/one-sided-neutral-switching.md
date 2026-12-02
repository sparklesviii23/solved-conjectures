# No one-sided neutral switching tail

**Pomirleanu Vlad-Andrei · 2 December 2026**

Use the four [neutral matrices](neutral-phase-matrices.md) in raw pair coordinates:
A=(1,3;6,8)/10 for (5,1,1), B=(5,15;2,4)/10 for (1,5,1), C=(3,5;10,26)/28 for (7,1,2), D=(21,35;4,8)/28 for (1,7,2). There is no genuine tail consisting only of A and C, or only of B and D, even under arbitrary switching within either pair.

For A,C use the positive integer functional L(a,b)=2a+5b, invariant under C. The change in one A is (2/5)(3a−b), and A multiplies 3a−b by −1/10. Thus after any nonempty run of A the change has the same sign as the first change, because the finite geometric sum of powers of −1/10 is positive. Immediately after any C the new ratio b/a is (10+26r)/(3+5r)>3 for r>0. Every A-run following C therefore strictly decreases L, which stays constant through C-runs. An infinite genuine pure run is already excluded by the determinant and prime guard. Otherwise infinitely many alternating runs would force the positive integer L to decrease indefinitely. Ignore an initial finite A-run if present.

For B,D use L'(a,b)=4a+7b, invariant under D. One B changes it by (3/5)(3b−a), and B multiplies 3b−a by −1/10. After D the ratio (4+8r)/(21+35r) is below 1/3, so every B-run following D strictly decreases L'. The same integer argument applies. Thus a surviving neutral-only itinerary must switch the position of its nontrivial divisor infinitely often. This does not resolve such two-sided switching or Conway's conjecture.

[Exact supporting replay](verify_one_sided_neutral.py).
