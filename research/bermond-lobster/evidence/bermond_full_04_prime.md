# A stronger junction criterion, including a prime-modulus class with no width congruence

Notation, sign choices and direct-leaf budget are exactly those of §§2–3 of 04_exclusion. In particular the active gap has positive sign and its successor has positive sign. Write \(b=C+m+1\), \(C>0\), \(w_1,\ldots,w_m\) for the numbers of children of the local X neighbors other than the two spine neighbors (zero for direct leaves), and \(A\) for the signed displacement sum **excluding** these local requests. All congruences in this note are modulo \(b\).

## 1. Consequences

If \(b\) is prime and \(m\ge C\), the construction works unconditionally on all widths. This statement still requires the gap position and direct-leaf budget above. There is no bound on the number of other sites or other decorations.

More generally, for a prime \(b\) and arbitrary \(m\), the only profiles not resolved here have all of:

* \(A=0\), \(2\le C\), and \(m<C\).
* Among \(w_1,\ldots,w_m\) either one has nonzero residue, or two have opposite nonzero residues. All other entries vanish modulo \(b\).
* For that nonzero residue \(u\), the least absolute representative of \(C/u\) has magnitude greater than \(m\).

These are exceptions of a sufficient test, not counterexamples.

The proof of the zero-\(A\) case also works for composite \(b\) with \(\gcd(b,C)=1\). There the two possible exception types require \(u\) a unit. No general claim for composite \(b\) and nonzero \(A\) is made.

## 2. Permutation argument

If \(C=1\) the active Z has a head of width one, and 04_apron Theorem A applies. A nonzero \(A\) for prime \(b\) is covered by 04_exclusion §4.2. Hence take \(C\ge2,\ A=0,\ \gcd(b,C)=1\).

Form the following multiset of \(b\) coefficients, of sum zero:
\[
           w_1,\ldots,w_m,\quad w_*=-\sum_{i=1}^m w_i,\quad 0^C .
\]
The last C terms stand for the active residues U. The distinguished coefficient \(w_*\) stands for residue zero. Use the permutational-sum theorem of [Z. L. Nagy, **Permutations over cyclic groups**, Theorems 1.3 and 1.5, Proposition 1.4](https://arxiv.org/pdf/1211.6875); for prime \(b\) this is the earlier result of Gács, Héger, Nagy and Pálvölgyi (Theorem 1.1 there). The publication is [European Journal of Combinatorics 41 (2014), 68–78](https://doi.org/10.1016/j.ejc.2014.03.010).

Unless exceptional, assign all \(b\) residues once to the coefficients with weighted sum zero. Translate every assigned residue by the same amount to put \(w_*\) at 0; the sum stays zero. The \(m\) local offsets and \(C\) marker offsets have the required sizes and avoid 0. We have \(S=0\), and \(U\) has no nonzero period: the order of a period divides both \(C\) and \(b\). Apply 04_exclusion §4.3.

For even \(b\) the homogeneous exception in Proposition 1.4 cannot occur because some coefficient is zero. In the other exceptional form (also the only one for odd \(b\)) all coefficients except two equal some \(a\); those two are \(a\pm u\) for a unit \(u\). Since \(C\ge2,\ b\ge3\), a nonzero \(a\) would require \(2u=0\), impossible. Thus there are exactly two nonzero coefficients \(u,-u\), including possibly \(w_*\). This gives exactly the two width types listed above.

If \(C/u\) has a representative \(d\) with \(1\le |d|\le m\), assign the local coefficients and \(w_*\) to the interval \(0,\ldots,m\), giving the coefficient \(u\) a residue \(d\) larger (as a signed difference) than that given to \(-u\). Their weighted sum is exactly \(C\) modulo \(b\). Again translate to put \(w_*\) at 0. Now \(U\) is the complement of a cyclic interval; \(U+1\) differs from \(U\) by one replacement of difference \(C\). So 04_exclusion §1 applies with \(\delta=1\). Finally \(m\ge C\) gives \(m\ge\lfloor b/2\rfloor\), sufficient for every nonzero \(C/u\).

## 3. Broader finite criterion for the exclusion step

For any \(b\), fixed \(U'\ne U\) of the same size as \(U\), and a multiset of nonzero shifts, a legal move schedule exists **if and only if** the shifts can be partitioned into parts, one per matched pair in some bijection from \(U\setminus U'\) onto \(U'\setminus U\), such that each part sums modulo \(b\) to its destination minus its source. Necessity follows by drawing the directed multigraph of moves. Net outdegree is \(+1\) at a source, \(-1\) at a destination and zero elsewhere. Successively extract directed source-to-destination paths (a source must reach a destination by summing imbalances on its reachable set). Balanced remainder edges form cycles. Put all the zero-sum cycles into any one part. Conversely execute the parts one by one by §1 of 04_exclusion. Other parts do not change their prescribed endpoints because these are all distinct and each part changes only its own endpoints. This last observation was also independently provided during the lane 02 audit. This equivalence concerns the finite **move model**, not all possible graceful labelings.
