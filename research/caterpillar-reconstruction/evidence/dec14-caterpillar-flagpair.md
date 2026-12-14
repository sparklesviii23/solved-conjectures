# A visible site next to any repeated signature suffices

Use dec14-caterpillar-flags.md. We now strengthen the necessary bound to
\[
                               m\le3^r-1.
\]
In particular every collision with at least nine nonleaf sites requires at least three independent small relations, each of discrepancy at most \(4D\).

## 1. Geometry of the local observation

Suppose h is visible and i is adjacent to h. If i is visible we are done by flags §4. Suppose instead that i has a mate j in its nonzero signature group of size two. We know the color of h jointly with the load of \(e_i-e_j\) for equal signatures, or \(e_i+e_j\) for opposite signatures. These are transported in the rival to one h flag and an ordered difference or unordered sum, by flags §§2–3. In particular \(|i-j|\) is preserved.

The covariance with the flag of h gives \(\rho^{|i-h|}\pm\rho^{|j-h|}\). In the difference case a nonzero value determines both exponents in order, as in flags §3. If zero, h is the midpoint and both distances equal one on both paths. In the sum case the value determines the two exponents as a multiset. Its 3-adic valuation identifies the larger exponent with negative sign, even for equal exponents, since 2 is a 3-adic unit. Subtract that summand to get the other. Order the matched unordered pair accordingly; if tied, h is again the midpoint. Thus both paths have the same local geometry, up to reflection.

For the edge h–i cut the paths into an h and an i side. Write \(L_d,R_c\) for the two corresponding rooted weight vectors (including the root factors), with fixed colors d at h and c at i respectively. For example the marginal flag at h is
\[
                   H_d=L_d\sum_{c\ne d}R_c .
\]
It suffices to know the projective class of **either** side. If R is known then this identity gives L projectively; if L is known it gives R projectively by inversion of \(J-I\). Thus as in flags §4 both limbs are recovered by root §2. All comparisons below are at positive q, hence hold over \(\mathbb Q(q)\).

## 2. Reading one side from the pair

If i and j have equal signatures we know their ordered colors whenever they differ. If j is on the i side, compare two h colors \(d,d'\) by fixing i to a third color c and j to any color distinct from c. The observed weight ratio gives \(L_d/L_{d'}\). If j is on the h side, compare two i colors \(c,c'\) by choosing d distinct from both and assigning j the fourth color. This gives \(R_c/R_{c'}\), even if j is adjacent to h.

If i and j have opposite signatures we know their unordered colors.
* When j is on the i side and not adjacent to i, compare two h colors \(d,d'\) by making both i and j the same third color. When j is on the i side and adjacent to i, choose the unordered colors at i,j to be the other two colors outside \(\{d,d'\}\). In both cases the entire i side contributes a common factor independent of the choice between d and \(d'\), giving \(L_d/L_{d'}\).
* When j is on the h side but not adjacent to h, compare two i colors \(c,c'\) by choosing h to have a third color d and requiring the unordered colors at i,j to be \(\{c,d\}\) or \(\{c',d\}\), respectively. Properness forces the d at j. Thus the weight ratio gives \(R_c/R_{c'}\).
* When h is the midpoint of i,j, write P,Q for the rooted limbs beyond h starting at i and j. At fixed h color d the unordered color weights at the two neighbors are the coefficients of
\[
                 B_d\Big(\sum_{c\ne d} P_c z_c\Big)
                       \Big(\sum_{c\ne d} Q_c z_c\Big),
             \qquad B_d=x_d W_d^{\ell_h}.
\]
For any \(d,d'\) take a common coefficient of \(z_c^2\) with \(c\notin\{d,d'\}\) to recover the ratio \(B_d/B_{d'}\). Thus \(\ell_h\) follows because \(W_d/W_{d'}\) is nonconstant. Then every coefficient of \((\sum_c P_c z_c)(\sum_c Q_c z_c)\) follows by a choice of d outside its at most two colors. Unique factorization gives the unordered pair of projective vectors, enough by root §2.

In these comparisons all selected terms have positive weight, because every prescribed coloring respecting adjacency extends on a path.

## 3. Improved counting

Let s be the number of nonzero signature groups having just one site, p the number having two, and v the number of visible sites. In a nonisomorphic collision all visible sites are interior and both neighbors of each are singleton-group sites by §§1–2. Thus \(v\le\max(0,s-1)\): between consecutive singleton-group sites at most one visible site can occur, with none outside those gaps. Since \(s+p\le(3^r-1)/2\),
\[
            m=s+2p+v\le 2(s+p)\le 3^r-1 .
\]
