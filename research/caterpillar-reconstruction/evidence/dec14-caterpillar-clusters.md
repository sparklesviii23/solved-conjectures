# Arbitrary repeated clusters, with a fixed local separation and no bound on their number

Partial result on Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. This argument needs the two distance energies but **no spectral separation**, no common scaling of distances and no threshold growing with the number of leaves.

Index the nonleaf spine by \(0,\ldots,M\). All its sites have either zero or one pendant leaf, including one at each endpoint. Fix two binary occupancy polynomials
\[
 U(X)=\sum_{s\in A}X^s,\qquad V(X)=\sum_{s\in B}X^s,
\]
with finite nonempty supports in the nonnegative integers, each containing 0. Put \(u=\max A,\ v=\max B,\ w=\max(u,v)\). Require \(u\ge1\), and require V to be palindromic, \(X^v V(1/X)=V(X)\). U need not be palindromic.

**Theorem.** The full invariant distinguishes all trees in this class:
* at the two ends put marks (sites carrying pendant leaves) at \(A\) and \(M-A\);
* in the interior put any number of copies of B, at \(t_j+B\), \(1\le j\le r\), in increasing order of starts;
* with \(T=M-v,\ t_0=0,\ t_{r+1}=T\), require
\[
                 t_{j+1}-t_j\ge G=7w+8 .
\]

One may use the smaller \(G=6w+8\) whenever \([1\in B]\le[1\in A]\), in particular for U=V or interior singleton V. Within fixed U,V the number and positions of all copies are recovered up to one reversal. The condition is independent of r and M. In particular this covers arbitrarily many copies of **any** fixed palindromic motif containing two or more marked sites (take U=V), with arbitrarily varying sufficiently separated starts. All gaps within a motif can be short or long. Another case is arbitrary fixed end clusters with no palindromicity constraint and all interior marks singletons, with unrelated sufficiently separated interior spacings. V need not occur at all. No claim is made here about rivals with different prescribed U,V, or about the general conjecture.

## 1. Two endpoint energies

Both M and the number L of marks are known from the four-color scalar by dec14-caterpillar-five.md §1. Thus r is known from L. Only \(r>0\) needs consideration.

Let \(b_i=\deg(v_i)-1\) on the nonleaf spine and \(P(X)=\sum b_i X^i,\ P^*(X)=X^M P(1/X)\). The full invariant gives
\[
                  P(-p)P^*(-p)\pmod{p^M}\qquad(p=2,3).                 \tag{1}
\]
Here is the short proof. The four-color polynomial and the sum of all three-palette polynomials are known (the latter counts two-color assignments twice and three-color assignments once). The variance of the sum of color labels under uniform proper coloring with a given palette of size \(p+1\) is the single-color variance times
\(n+2\sum_j D_j(-1/p)^j\), counting unordered pairs of vertices at distance j by \(D_j\). This is because each edge transition acts by \(-1/p\) on centered statistics, and branches of a tree present no filling bias. For the sum of triples subtract the known squares of the means with the known equal count \(3\cdot2^{n-1}\) for each triple before taking the common distance factor. For \(0\le i<M\), the coefficient of \(X^i\) in \(P P^*\) is \(D_{M+2-i}\): the first and last interior sites of each such path are \(M-i>0\) apart, and each gives its degree minus one choices to finish. Multiplying the known distance energy by \((-p)^{M+2}\) gives (1).

Set
\[
 A_1=\sum_{1\le j\le r}X^{t_j},\quad B_1=\sum_{1\le j\le r}X^{T-t_j},\quad
 L_0=1+(1-X)(U-1).
\]
In the following identities use \(X=-p\). The b profile equals the all-one profile plus each interior marked site. Thus
\[
 P\equiv L_0/(1-X)+V A_1+X^M(U(1/X)-1)\pmod{p^M},
\]
and analogously for \(P^*\) with \(B_1\), by the symmetry of V. The last term is common to both candidates, and when multiplied by any difference of \(A_1,B_1\) has valuation at least \(M-u+G>M\). Also \(V(-p)\) and \(L_0(-p)\) are units. Hence, with primes denoting the rival, (1) implies
\[
 L_0(A_1+B_1-A'_1-B'_1)
  +(1-X)V\{A_1 B_1-A'_1B'_1\}\equiv0\pmod{p^M}.
                                                                         \tag{2}
\]

## 2. The first possible conflict

Assume the start lists differ even after reversal. Let a be the first exponent where \(B_1-A'_1\) is nonzero, b the first for \(A_1-A'_1\), ordering by \(a\le b\) after reversing the original if necessary. Write \(e=a+b\). Use
\[
 A_1B_1-A'_1 B'_1=(A_1-A'_1)(B_1-A'_1)+A'_1(A_1+B_1-A'_1-B'_1).
\]
At \(X=-3\), each of the first two factors has exact valuation its first exponent, since that coefficient is \(\pm1\). Likewise a nonzero summed occupancy discrepancy has valuation its first exponent, since its coefficients lie between −2 and 2. The coefficient of the summed discrepancy in (2) is a unit. Thus if such a discrepancy occurs, it first occurs at e, with \(e\le T/2\) by reflection. If none occurs then both comparisons are antisymmetric under reflection, so \(a,b\le T/2\), contradicting (2) since \(a+b<T\) (a midpoint alone cannot be antisymmetric).

The two summands in \(A_1+B_1\) are binary. At a the two original sides differ, for if \(a=b\) both would be opposite the same rival side, contradicting equality of the sums there. Thus \(a<b\), the original and rival occupancies at a agree on each side, and b is a singleton with different orientations in the two words. Consequently \(a\ge G,\ b-a\ge G\), the latter since one word uses the same list at both positions.

Through degree \(a+G-1\), the difference \(B_1-A'_1\) is, up to sign, \(X^a(1-X^\alpha)\), with \(1\le\alpha<G\) or the second term absent: each list has separation G. Use \(\beta\) analogously at b for \(A_1-A'_1\) and write
\[
            D=(1-X^\alpha)(1-X^\beta)
\]
with a missing point giving factor 1. Let C be the signed summed discrepancy in degrees e through \(e+G-1\), shifted down by e, using the sign which puts the product on the opposite side in (2). Thus C comprises at most two positive and two negative monomials, with repetitions allowed. The term containing \(A'_1\) above starts only at degree \(e+G\). Since \(M\ge e+G\), (2) implies
\[
                 L_0 C\equiv (1-X)V D \pmod{p^G},\qquad X=-p,\ p=2,3.         \tag{3}
\]

## 3. From two evaluations to a formal identity

In fact
\[
                  (1-X)V D-L_0 C=0\pmod{X^G}                           \tag{4}
\]
over the integers. Divide by \(1-X\) and argue on the coefficients of the power series at zero. At any first nonzero coefficient below G, divisibility by six follows from (3) at both bases; equivalently one can work with the truncated power series. The constant term must therefore vanish, giving \(C(0)=1\).

The coefficients of \(V D\) are in \([-2,2]\), since V is binary. The coefficients of \(L_0 C/(1-X)\) are the sum of the cumulative coefficients of C and the coefficients of \((U-1)C\). The first part is in \([-1,2]\) by \(C(0)=1\), and the second is in \([-2,2]\). Thus the sole possible nonzero multiple of six would require \(L_0 C/(1-X)\) to have coefficient 4 and \(V D\) coefficient −2, at the same first discrepancy t. This requires both positive atoms of C to have appeared **strictly before** t, and no negative atom to have appeared through t, since \(U-1\) has no constant term. At the second positive atom \(s<t\) the left coefficient is at least 2. This is impossible unless some binomial in D has its nonconstant term by s. But at the earliest such exponent the coefficient of \(V D\) is nonpositive (the positive product term has not yet appeared), while that of \(L_0 C/(1-X)\) is already positive. This too is impossible. This proves (4).

## 4. Local obstruction

Both \(L_0\) and \((1-X)V\) have degree at most \(w+1\). The shifted copies occurring in (4) have starts at zero and at most six further positions: at most three from D and at most three from C. Ignore those at or beyond G. With \(G=7w+8\), the ordered list including zero followed by G has a jump greater than \(w+1\) because at most seven jumps occur. With the reduced threshold \(6w+8\) in the stated special case, a jump of length one is forced in that list: if neither C nor D has an atom at degree one, (4) divided by \(1-X\) at degree one requires \(V_1=1+U_1\), contrary to the hypothesis. Thus here too some jump exceeds \(w+1\), since \(1+6(w+1)<G\).

Truncate the two sides of (4) by including only starts before such a jump. The low parts are exact equal polynomials, with no overlap from higher starts. In particular
\[
                      (1-X)V D_{\rm low}=L_0 C_{\rm low}.
\]
But \(L_0(1)=1\) and \(L_0\) has a negative leading coefficient since \(u\ge1\). At a positive real root \(z>1\) of \(L_0\), V is strictly positive. Also \(D_{\rm low}\) cannot vanish there: the nonconstant monomials of D in order are the negative terms followed by their positive product if present. Every initial part including the constant is nonzero at such z. This contradiction proves the theorem.

## 5. Checks

The companion clusters.py verifies the modular obstruction (3) independently using a Chinese remainder evaluation simultaneously at \(-2,-3\). It covers 1,386 pairs of motifs of spans at most six and 1,308,660 local cases. It also constructs the b words and checks both distance products on 56,700 normalized lists of six varying start distances with motif spans at most four. These are checks, not ingredients in the proof.
