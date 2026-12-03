# Unrestricted qutrit visibility of at least 7/10

Every finite complex qutrit POVM becomes projectively simulable under depolarization at **7/10**. The proof below covers normalized minimum trace from 337/1000 through 1. The two-polar-column simulation covers the interval up to 27/80, including the overlap. These are complementary cost traces in a Helstrom contact reduction, so arbitrary input effect ranks, traces and outcome counts are covered. The universal theorem at the Hesse visibility remains open.

At trial visibility \(v\), write \(\alpha=(1-v)/3\). For physical kernel projectors \(P_i\) and positive costs \(A_iP_i=0\), put \(p_i=c_i/3\) and normalize \(s_i=\operatorname{tr}A_i\) by \(\sum p_i s_i=1\). Thus \(\sum p_iP_i=I/3\). Each profile assumes a specified interval for \(m=\min_i s_i\). The standalone replay prints the exact union of certified intervals. Constant-label strategies handle zero costs.

Assume all labeled basis assignments fail. The binary assignment which gives the ray of label j to j and its complement to i implies
\[
 y_{ij}=\operatorname{tr}(A_iP_j)<(1-2\alpha)s_i-\alpha s_j
 \qquad(i\ne j).
\]
In addition, \(0\le y_{ij}/s_i\le 1-x_{ij}\) where \(x_{ij}=\operatorname{tr}(P_iP_j)\). Every ratio \(s_j/s_i\) is at most \(R=3/(1-v)-2\). Averaging the binary inequality while using \(y_{ii}=0\) gives
\[
 \frac{1-v}{v(2-3p_i)}\le s_i\le \frac{1+2v}{1-v+3vp_i}.
\]
Also \(p_is_i+(1-p_i)m\le1\). Tightness on a two-ray span gives \(9p_i p_j x_{ij}\le(1-3p_i)(1-3p_j)\).

## Recovery of all repeated draws

Use the positive ten-coefficient STAR conditional measurement from the previous centered-star certificate. Discard all draws with any repeated label. The exact ternary simulation theorem makes the retained mixture projective. Let \(w\) be the unfiltered visibility and \(h_*\) the mass scalar for a draw with three identical labels. On a draw whose singleton label is i and repeated label is j, write the singleton slot as
\[
 F_i=dI+b_X P_i+b_Y P_j+b_Z(P_iP_j+P_jP_i).
\]
All coefficients depend solely on \(x=x_{ij}\). The trace is \(3h\) and the other slots sum to \(3hI-F_i\). Let \(U=d-(1-v)h\) and \(V=(1+2v)h-d\). Deleting this draw recovers
\[
 H_{ij}=s_iU+s_jV+b_Y y_{ij}-b_X y_{ji}.
\]
The verifier expands the exact archived coefficients to compute these polynomials. The full surplus after deletion equals
\[
(w-v)+3v h_*\sum_i s_i p_i^3
 +3\sum_{i<j} p_i p_j [p_j H_{ij}+p_i H_{ji}].
\]

## Checking a profile

Each node in a table gives four potentials \((A,B,C,D)\) that interpolate bilinearly in its probability and normalized trace coordinates. The letter \(A\) in this paragraph denotes a scalar potential. For each pair the checker establishes the scalar lower bound
\[
p_jH_{ij}+p_iH_{ji}\ge A_i+A_j+(B_i+B_j)x_{ij}
 +C_i y_{ij}/s_i+C_j y_{ji}/s_j+D_i s_j+D_j s_i.
\]
For each physically possible pair of cells, use conservative upper bounds on \(x_{ij}\), \(y_{ij}/s_i\), and \(y_{ji}/s_j\) from the union of incident cells at each vertex. At fixed values of these last three coordinates the difference is multilinear in \((p_i,s_i,p_j,s_j)\). Vertex checks suffice. Each normalized-cost coordinate has endpoints zero and the lesser of \(1-x_{ij}\) and its constant pair cap. After splitting at these kinks the checker verifies a univariate polynomial of degree at most three over each interval by rational Bernstein bounds and subdivision.

Summing the lower bound over unordered pairs uses the exact row sums \(1-p_i,\ 1/3-p_i,\ 1/3,\ 1-p_i s_i\) for the variables \(1,x_{ij},y_{ij}/s_i,s_j\), with weights \(p_j\) on \(j\ne i\). Each single-label cell must satisfy
\[
p\big[(w-v)s+3v h_*sp^2
   +3\{A(1-p)+B(1/3-p)+C/3+D(1-ps)\}
   -\nu(s-1)-10^{-12}\big]-\mu(1-9p)\ge0 .
\]
This polynomial has degree at most three in p and two in s. The checker verifies its tensor Bernstein coefficients. The normalization cancels the terms with \(\nu\). With at most nine positive labels, \(\mu\le0\) makes the sum of the remaining right-hand sides nonnegative. The verifier reserves an additional positive surplus of one trillionth after summation. Thus the all-distinct mixture has positive surplus and at least one labeled assignment passes.

All serialized profiles store exact integer coefficients, rational knots, and the rational downward shift applied to the A potentials. The verifier reconstructs the necessary cells from the inequalities above and checks every required coefficient. Run `python3 -IS verify_pair_cover.pyz` from any directory.

## Optional inequality from a polar pair and a least-trace report

For profiles with a nonzero `polar` multiplier, use the actual two-polar-columns strategy in `try/free-mass-cover/recovery/Polar-pairs.md`. Under simultaneous failure it gives \(\sum_i p_i[s_i f(p_i)-2\alpha+vm/3]>0\) with \(f(p)=(1-1/\sqrt{2-3p})/2\). For \(q=3/4\), the affine tangent \(a-bp\) has \(a=1/2-3q/4+q^3/2\), \(b=3q^3/4\), and upper-bounds this concave function. Replacing the actual minimum by its band's upper endpoint only increases the expression. The row certificate subtracts a nonnegative multiple of this upper expression before certifying positive total surplus. Both sign and domain of the implication are thereby preserved. A zero multiplier recovers the displayed row formula.


## Closing the small-minimum interval

Let the default report have minimum normalized trace m. The pair-polar strategy described above has surplus at least \(2(1-v)/3-vm/3-\sum_i p_i s_i f(p_i)\). Pair failure at \(v=7/10\) implies \(m\le s_i\le8m\). Write \(r=\sqrt8\) and \(S=\sum p_i^2s_i\). Cauchy–Schwarz and \((s_i-m)(s_i-8m)\le0\) give
\[
 (1+mr)^2\le S\sum_i (s_i+mr)^2/s_i\le 9Sm(1+r)^2.
\]
By AM–GM, \(S\ge4r/[9(1+r)^2]\). This right-hand side decreases for \(r>1\), so substituting the rational upper bound \(99/35\) is safe. Bound the concave function f by its affine tangent \(a-bp\) at inverse square-root value \(q=53/70\). The resulting explicit surplus for all \(m\le27/80\) exceeds \(7181/1539727000\) or equals it at the rational bound. The verifier checks the strict positive rational value, that 337/1000 is at most 27/80, and that no gap occurs in the union of the nine certified tables.

To reproduce the full result, run `python3 -IS verify_pair_cover.pyz` from any directory. The archive bundles both proof notes, the earlier STAR positivity verifier, and exact data for all nine bands.
