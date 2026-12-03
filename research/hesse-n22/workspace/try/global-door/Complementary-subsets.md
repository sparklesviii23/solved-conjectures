# Beating the Hesse targets on low-dimensional isotropic contact families

Let the kernel rays of positive-trace costs have projectors P_i with Σ c_i P_i=I. First take A_i=(I−P_i)/(d−1). If the real-linear span of these projectors has dimension at most six in dimension three, the best projective contact visibility is at least **3173/4000 = 0.79325**. This includes every real qutrit frame, in any common unitary coordinates and with any number of labels. At span dimension at most five the bound is **0.8163**. In dimension four, span dimension at most seven gives **0.7861**. An eight-label frame with Σ(c_i−1/2)²≤1/2000000 or Σ c_i²≥2.91 gives **489/625 = 0.7824**. All four rational bounds exceed their respective Hesse benchmark. These are exclusions of cost witnesses. They do not establish the critical visibility of every underlying POVM, which requires all admissible costs.

For the span reduction choose a vertex of the compact nonnegative polytope Σ c_i P_i=I on the given rays. Its positive columns are real-linearly independent, so at most the stated span dimension survive. An improving projective assignment on these labels also works on the original tuple. Real symmetric 3×3 matrices have dimension six.

## Selection objective

Choose at most d rays, allowing additional columns with zero weight. For coefficients a_i≥0 not all zero put K=Σa_i P_i, t=tr K. The best sum of intended squared overlaps is at least (tr√K)²/t. Indeed take the unitary polar completion of the square matrix with columns √a_i ψ_i. Its positive polar trace is Σ√a_i ⟨u_i,ψ_i⟩, and Cauchy–Schwarz gives the assertion. The resulting isotropic contact visibility is at least [(tr√K)²/t−1]/(d−1). The weights a_i used for selection are free.

## Determinant certificate

For each size-d subset S let G_S be its unweighted ray Gram matrix. Cauchy–Binet gives Σ_S det(G_S)∏_{i∈S}c_i=1. Thus some det(G_S)≥1/e_d(c)≥n^d/[d^d binom(n,d)] by Maclaurin's inequality. Pad by zero-weight rays as needed. This determinant sampling step has a classical real analogue in the Dvoretzky–Rogers volume bound. [Volume bound in the Dvoretzky–Rogers lemma](https://msp.org/pjm/2019/301-1/pjm-v301-n1-p06-s.pdf)

At fixed trace d and a positive determinant lower bound D, the minimum of the sum of square roots of the eigenvalues occurs at two distinct eigenvalues, or at the all-equal point. The feasible set is compact and excludes zero eigenvalues. At a nonconstant extremum with active determinant constraint, stationary multipliers give 1/(2√λ)=a+b/λ, leaving at most two eigenvalues. With slack determinant constraint the stationary point is constant. For k copies of the smaller eigenvalue z the other is (d−kz)/(d−k). The product increases strictly on 0<z<1. The checker locates its unique root for D by rational bisection and bounds the square roots from below. Apply the score inequality with unit subset weights. Already this proves the five-label qutrit and seven-label ququart assertions.

## Arbitrary six qutrit coefficients

Pad to six entries and let P=Σ c_i². If P≥323/200, Taylor expansion of c_i³ about 1/2 and c_i≤1 give Σ c_i³≤3/4+2(P−3/2). Newton's identities yield e₃(c)≤5/2−(5/6)(P−3/2). The determinant gate now applies with D=240/577.

Otherwise choose a uniformly random three-subset and put K=Σ_{i∈S}c_i P_i, t=tr K, H=K−tI/3. Its complement is I−K. Sampling without replacement among the six centered summands of zero sum gives E tr H²=P/5. Choose a partition with V=tr H²≤P/5. If V=0, a nonzero side is scalar and passes. For V>0 both traces are positive. Set x=t/√V, y=(3−t)/√V and C=H/√V.

Let L=1+2(3173/4000), a=(L−1)²/4−1/3. For a trace-one state ρ the score (tr√ρ)² lies below L only if

    4L det ρ < [(L−1)²/4−e₂(ρ)]².

Indeed (s²−1)²/4=e₂(ρ)+2s√detρ for s=tr√ρ. Its positive root above one is the last root (the left minus right has strictly increasing derivative there); a strict failure makes the left side of that identity larger than the right when s=√L. The right side being squared above comes from a positive difference.

For ρ=I/3+C/x, e₂=1/3−1/(2x²), detρ=1/27−1/(6x²)+det(C)/x³. Thus failure implies det C<f(x), where

    f(x)=[a²/(4L)−1/27]x³+[a/(4L)+1/6]x+1/(16Lx).

Failure on the other side implies −det C<f(y). A traceless unit-Frobenius Hermitian 3×3 matrix has |det C|≤1/√54<1/6 (at a nonzero extremal determinant two eigenvalues coincide). The checker proves f(3)<−1/6 and f is decreasing and concave on [2,∞). Thus simultaneous failure forces x,y<3, while (x+y)/2=3/(2√V)>2.638 forces x,y>2. Concavity would give 0<f(x)+f(y)≤2f(2.638)<0. This contradiction chooses a physical triple. No locus of frame configurations was sampled.

## Eight ququart rays

Put P=Σ c_i². If P≥2.91, Maclaurin gives e₄(c)≤70[(16−P)/56]², and the determinant gate suffices. For the small-dispersion case put V=tr(K−tI/4)². A uniform four-subset has E V=3P/14. Write η=P−2=Σ(c_i−1/2)². Either side has t≥2−√(2η) by Cauchy–Schwarz applied to the centered four-subset indicator with entries ±1/2. Choose a partition at or below the mean V and center each side by its own trace. Multiplying the traceless part on the selected side by 2/t gives a matrix H of squared norm at most (3P/14)/(1−√(η/2))²≤0.4291. Its score is (tr√(I/2+H))²/2. The sign choice may be made on the unscaled traceless parts since they are negatives, and the bound on 2/t holds on either side. Choose the side for which the centered eigenvalue of largest absolute value is positive (either side at a tie). The four centered eigenvalues in descending outer and inner pairs are h+g, −h+g, k−g, −k−g with g,k≥0 and h≥k+2g. This follows from zero trace by pairing the largest with the smallest. At h=0 the selection is scalar. Otherwise put r=k/h and s=2g/h. Then r,s≥0 and r+s≤1. At the largest radius under consideration,

    h = sqrt[0.4291/(2+2r²+s²)].

The verifier encloses all four eigenvalues of I/2+H at this radius on 843 rational boxes, discarding boxes wholly outside the triangle. It verifies positivity and (Σ√λ)²>2(1+3×0.7824) on every retained box. Smaller radii interpolate with I/2, and concavity of the scalar square root gives the same lower bound. This establishes the full eight-ray statement.

## Allowing unequal traces and anisotropy

Suppose instead that A_i≤(1+δ)s_i(I−P_i)/(d−1) and max_i s_i/min_i s_i≤R. A selected basis with equal-trace isotropic visibility u then has actual visibility at least 1−R(1+δ)(1−u). This follows by bounding the total selected cost from above with the largest trace and the total selected trace from below with the smallest trace. Thus strict margins above the Hesse targets also cover an explicit open range of trace and anisotropy ratios. The argument supplies no such conclusion for arbitrary ratios.

Run python3 -IS verify_selection.py for the exact integer and rational checks.
