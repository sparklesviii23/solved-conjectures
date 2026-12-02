# The four neutral phase matrices

**Pomirleanu Vlad-Andrei · 2 December 2026**

Use the [complete phase formula](phase-halving-budget.md), beginning with h≥1 halvings and followed by two odd nonhalving labels p,q. Put α=(−1/2)^h. The matrix in (V,z) has first row (2(p+q+2),(2p−q−2)α)/(3pq) and second row (p+2−2q,(p+q−1)α)/(3pq). Its determinant is α/(pq) by multiplying step determinants. The condition for eigenvalue 1 is therefore
`2^h(3pq−2p−2q−4)=(−1)^h(p+q−4)`.

For p,q≥3 the factor on the left before 2^h is positive and at least p+q−4, since pq≥p+q. For p=q=1 the absolute factors are 5 versus 2. If one divisor is 1 and the other is an odd prime l, the equation is 2^h(l−6)=(−1)^h(l−3). It gives l=5,h=1 and l=7,h=2; l=3 has zero right-hand side and l≥11 gives ratio strictly smaller than two. The four ordered patterns are (5,1,1),(1,5,1),(7,1,2),(1,7,2).

Their positive primitive fixed vectors in the raw pair coordinates are (1,3),(3,1),(1,5),(5,1), respectively. In each case the proposed division by l falls on the prime sum l itself, so the vector cannot actually execute the stated pattern. For L consecutive realizations of one matrix A, let v* be its primitive fixed vector and v the entry pair. Then det(v*,A^L v)=det(A)^L det(v*,v). A genuine starting pair has nonzero initial determinant by the fixed-vector exclusion, and its endpoint is integral. Thus (2^h pq)^L divides the nonzero integer det(v*,v), giving the explicit logarithmic repetition bound with bases 10 and 28. This classifies individual neutral matrices, not nonperiodic switching among phases. Conway’s conjecture remains open.

[Exact replay](verify_neutral_phase_matrices.py).
