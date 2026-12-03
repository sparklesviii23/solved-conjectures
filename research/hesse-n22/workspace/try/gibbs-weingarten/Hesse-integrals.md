# Haar integration for the isotropic Hesse contact

Let the nine Hesse ray projectors have equal prior 1/9 and normalized costs (I−P_i)/2. In any fixed ordered label triple (i,j,k), put X_r=u_r*P_label u_r and V=2(ΣX_r−1). The total score equals V/4−v. Consequently the partition threshold is log E exp(βV/4)/β, and the derivative threshold is the logarithmic derivative with respect to β of the same expectation before division by β. These quantities average over both the Haar basis and independent labels before taking logarithms. With unequal priors only the probabilities of the fixed triples change.

## Exact conditional Laplace moments

Let H=2(P_i−P_k), K=2(P_j−P_k), L=adj K. By completeness V=u₁*Hu₁+u₂*Ku₂. Conditional on u₁, the two-dimensional compression of K has trace −u₁*Ku₁ and determinant u₁*Lu₁. Its b-th spherical moment is the complete homogeneous polynomial in its two eigenvalues divided by b+1.

Let T(m,l,r) be the coefficient of x^m y^l z^r in 1/det(I−xH−yK−zL). The pure-state spherical integral of the corresponding quadratic forms to those powers is 2m!l!r! T(m,l,r)/(m+l+r+2)!. To see this, expand the Gaussian generating integral of exp(g*(xH+yK+zL)g) and divide each homogeneous term by the radial moment of a standard complex Gaussian vector in dimension three.

Writing b=l+2r and n=m+b gives the following Taylor coefficient for each label triple:

    E[V^n]/n! = Σ_{m+l+2r=n} 2 (−1)^(r+l) (l+r)! T(m,l,r) / [(l+2r+1)! (n−r+2)!].

The determinant coefficients are integers for the scaled Hesse matrices. The verifier constructs every one of the 729 pencils directly in the Eisenstein integers, groups equal pencils, and contracts the moments through degree 112. Since −2≤V≤4, the exponential tail at β is bounded by β^(N+1)/(N+1)! divided by 1−β/(N+2); the derivative uses the bound one order lower. Strict rational comparisons enclose the following uniform-prior thresholds within one unit in the final displayed place.

| β | Partition threshold | Derivative threshold |
|---:|---:|---:|
| 1 | .021280434852 | .042990702481 |
| 2 | .043380307171 | .088313332921 |
| 4 | .089455119783 | .183394400894 |
| 8 | .183551446055 | .367327639476 |
| 16 | .339500803705 | .587685428600 |
| 32 | .498627616080 | .698141692935 |

The exact upper bounds on each individual triple imply **partition threshold <0.515 and derivative threshold <0.699 for every prior and every 0<β≤32**. The logarithmic derivative of a positive sum is a convex combination of component logarithmic derivatives; convexity extends the endpoint comparisons to the smaller inverse temperatures. Through β=16 the derivative threshold is below .602 even with adaptive prior selection. Extending the same computation to order 164 at four additional integer arguments shows that the first integer β for the equal-prior derivative to reach 0.670825 is 26. To reach 0.75 it is 70. These are statements about one contact.

## Exact power-law contractions

Let p,q,r denote the rays assigned to the three columns, let x_j=u₁*P_j u₁, and put y=u₁*adj(P_q+P_r)u₁. In u₁'s orthogonal plane the second ray is projected, and the third-column overlap equals a second-column overlap with the orthogonal direction to the projected third ray, with its projected norm retained. The squared inner product of the two resulting vectors is the determinant of the projected pair Gram matrix, which is y. The two-dimensional Gaussian moment therefore gives

    E[X₂^b X₃^c | u₁] = b! c!/(b+c+1)! Σ_t binom(b,t) binom(c,t) (1−x_q)^(b−t) (1−x_r)^(c−t) y^t.

The remaining spherical integral against x_p^a is a coefficient of the inverse four-variable determinant, by the same Gaussian identity. This includes repeated labels and singular projected pairs. hesse_power.py checks the resulting exact table. The equal-prior column lists primal visibility; it also applies to the dual with γ=2. The cap applies to **every prior and admissible γ**, since each factor (1−γ/2+γX/2)^k is a nonnegative mixture of monomials X^a with 0≤a≤k. The score ratio is a convex combination of the fixed-triple ratios, whose maximum is checked over all exponent patterns. The cap need not be attained by a product prior.

| k | Equal-prior visibility | Cap for optimized weights and tilt |
|---:|---:|---:|
| 1 | 1/4 | 23/80 |
| 2 | 2/5 | 876/2009 |
| 3 | 116967/235736 | 113607/219320 |
| 4 | 10256647/18374380 | 59687098/104843035 |
| 6 | 12113720121/19300555190 | 487541118933/773796343775 |
| 8 | 4104405599897101/6177936033113086 | 29512626798063132/44387684828211145 |

Thus even the k=8 optimized cap is below 0.664884 on Hesse. A procedure that additionally selects a different projective simulator lies outside this obstruction.
