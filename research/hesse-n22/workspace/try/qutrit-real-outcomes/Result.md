# Four fifths for all jointly real qutrit measurements

**Exact computer-assisted theorem.** Let $E_i$ be a finite qutrit POVM. Suppose one orthonormal coordinate system makes all its effects real. Then there is a convex mixture of labelled orthonormal bases, real in those coordinates, with effects
$$
 \boxed{\quad \frac45 E_i+\frac{\operatorname{tr} E_i}{15} I .\quad}
$$
There is no bound on the number of outcomes or on the effect ranks. A basis may use a label more than once. The result implies simulation at the Hesse visibility $v_H=(1+4\cos(\pi/9))/6$. Indeed $t_H=3+6v_H>6$ solves $t_H(t_H-6)^2=24$, and the increasing left side exceeds 24 already at $3+6(79313/100000)$. Visibility can be reduced by mixing with a trivial randomized measurement.

There are [two consequences for complex systems](Complex.md), including a weighted exclusion for arbitrary numbers of contacts. The unrestricted complex Hesse theorem remains open.

## Verification

Only [replay.py](replay.py) and [v800.json.gz](v800.json.gz) are needed for the real theorem. The verifier uses the Python standard library with assertions active. All calculations for acceptance are exact. From this directory use Python 3.10 or later.

~~~sh
python3 -IS replay.py
~~~

The [exact replay](exact80.log) checks 286 signed identities and 3,822 Gram blocks. They consist of 3,654 local blocks, 96 conditional harmonic blocks and 72 residual-frame blocks. The lower bound on the final gap in certificate units is $1038383891/10^{12}$. This number has no direct interpretation as an increase in visibility.

The [separate audit](audit.log) tests the normal expansion, Legendre coefficients, diagonal restoration and 240 contraction identities on a rational frame, using all 720 permutations for each word. [A second certificate](v79313.json.gz) independently encodes the lower [79313/100000 target](exact.log). For the complex input extension the last command replays the [previous unrestricted bound](../qutrit-residual-compression/Result.md). The [numerical discovery and negative tests](../qutrit-real-six/Result.md) are separate.

~~~sh
python3 -IS replay.py
python3 -IS audit.py
python3 -IS complex.py
python3 -IS replay.py v79313.json.gz
python3 -IS ../qutrit-residual-compression/replay.py ../qutrit-residual-compression/v763.gz 763/1000
~~~

## Reduction to six contacts

A real symmetric cost can be tested using the real trace pairing. Let $D_v(H)=vH+\alpha\operatorname{tr}(H)I$, with $v=4/5$ and $\alpha=(1-v)/3=1/15$. The convex hull of labelled real bases for the given outcome set is compact. A strict separation from $D_v(E)$ would give real symmetric scores $H_i$. Maximization over real input POVMs and semidefinite duality give
$$
 \max_{\sum F_i=I,\ F_i\succeq 0}\sum_i\operatorname{tr}\big(D_v(H_i) F_i\big)
 =\min_{T\succeq D_v(H_i)}\operatorname{tr}T.
$$
Both sides have strictly feasible points. The dual slacks $A_i=T-D_v(H_i)$ are positive semidefinite and annihilate the optimal effects. Put $s_i=\operatorname{tr}A_i$. From $D_v^{-1}(B)=(B-\alpha\operatorname{tr}(B)I)/v$, strict separation gives
$$
 \sum_{a=1}^3\operatorname{tr}((A_{i_a}-\alpha s_{i_a}I)R_a)>0
 \tag{1}
$$
for every real orthonormal basis of projectors $R_a$ and every assignment of labels.

Split the optimal effects spectrally into real rays $P_i=q_iq_i^T$ of unit vectors and give each ray its parent cost. On this list take an extreme nonnegative resolution $\sum_i a_iP_i=I$. More than six positive coefficients would give a linear dependence in the six-dimensional space of real symmetric matrices, hence a two-sided perturbation. Duplicate an existing contact with zero weight to fill six positions if necessary. Any assigned slot gives a valid original label. In doubled weights,
$$
 0\le u_i=2a_i\le2,\qquad
 \sum_i u_i=6,\qquad \sum_i u_iP_i=2I,\qquad A_iP_i=0.
$$
A zero cost contradicts (1) by constant assignment. Normalize $\sum_i s_i/6=1$. The assignment of $P_j$ to $j$ and both other columns to $i$ gives
$$
 (1-2\alpha)s_i-\operatorname{tr}(A_iP_j)-\alpha s_j>0 .
$$
Thus $s_j\le R s_i$ with $R=1/\alpha-2$. We prove a contradiction for all such contacts. This also proves the six-contact statement for complex complementary costs on jointly real rays, since taking their real parts preserves positivity on real vectors, the trace and the kernel requirement.

## Test matrices

Use the uniform average over permutations of the six slots. Local positions start at 0. Put $G_{ij}=q_i^Tq_j$. A local matrix is
$$
 M=g\,\det(G_{J,J})\sum_{ab} C_{ab} f_a f_b^T .
$$
The empty determinant is one. The integer lower triangle in each record encodes a matrix $L$ with strictly positive diagonal. The checker uses $C=LL^T$, which is positive definite. The $f_a$ are overlap monomials times 1, a unit column $q_i$, or a cross product $q_i\times q_j$, with a common type in each block. Scalar results multiply $I$. On four positions $g=u_0u_1u_2u_3$. On three positions the factor codes from 0 to 4 mean $2-u,u,u^2,(2-u)^2,u(2-u)$, one factor per position. All multipliers are nonnegative.

Write $Q_r$ for the matrix of columns in a list $r$ and define
$$
 L_{r,c}=\det G_{r,c}\ I-Q_c\operatorname{adj}(G_{r,c})Q_r^T.
$$
For two-element lists this is the outer product of the corresponding cross products, by expansion of the alternating tensors. For three-element lists it is zero by inversion, extended by continuity to all column matrices. All four-by-four Gram determinants are zero by rank. These last two kinds of identities, multiplied by overlap monomials and the four weights, give the signed zero terms.

The following channels use a positive semidefinite matrix $M$ and costs at positions 0 and 1.
* S contributes $\operatorname{tr}(A_0 M)$.
* R requires $M=mI$ and contributes $m(s_0-s_1/R)$.
* B contributes $\operatorname{tr}[A_0((1-2\alpha)\operatorname{tr}M\,I-M)]+\operatorname{tr}[A_1(M-\alpha\operatorname{tr}M\,I)]$. Diagonalize $M$ and assign each single eigenvector to label 1 and its complementary plane to label 0. This contribution is a nonnegative sum of binary basis losses.
* T adds $M$ to the first effect on the triple of labels in positions 0,1,2. It contributes $\operatorname{tr}((A_0-\alpha s_0 I)M)$. The balancing argument below controls the sum of these contributions.

The extra residual-frame blocks use $s_0\,\operatorname{tr}\big[M(2I-\sum_{j=0}^2u_jP_j)\big]\ge0$. The signed target contributes $\delta s_0$ with average $\delta>0$.


## Conditional Legendre squares

Fix positions 0 and 1. For each of the four remaining labels $j$, let $F_j$ be the matrix of row features with $j$ inserted at position 2. In the scalar case use a row vector and interpret its scalar output as a multiple of $I$. Let $P_\ell$ now denote the degree-$\ell$ Legendre polynomial normalized by $P_\ell(1)=1$. The matrix
$$
 \frac{u_0u_1}{12}\sum_{j,k}
 u_j u_k P_\ell(q_j^Tq_k)\, F_j C F_k^T
 \tag{2}
$$
is positive semidefinite. In fact for normalized area on the real unit sphere,
$$
 P_\ell(x^Ty)=(2\ell+1)\int P_\ell(w^Tx)P_\ell(w^Ty)\,dw .
$$
The checker verifies this polynomial identity for every used degree. Rotate $x$ to the first coordinate vector and set $y=(t,\sqrt{1-t^2},0)$. Odd moments vanish. The even moments of the sphere are
$$
 \int w_1^{2a}w_2^{2b}\,dw=\frac{(2a-1)!!(2b-1)!!}{(2a+2b+1)!!}.
$$
For instance, take three independent standard normals, separate radius and direction, and divide their product moments by the radial moment. The one-coordinate moments follow by integration by parts. The same recurrence on the radial density proportional to $r^2 e^{-r^2/2}$ gives the denominator. The code **addition** expands the integral and compares each coefficient. Thus (2) is a positive integral of matrix squares.

The off-diagonal part of (2) is the uniform average over the 12 ordered choices for positions 2 and 3. The four diagonal terms contribute the triple average with weight $u_0u_1u_2^2/3$. The expansion **spin** uses both parts together, and uses the exchange of $j,k$ for the transposed half of the Gram matrix. Only S, R and B occur in these blocks. Their tested costs are fixed during this conditional averaging.

## Counting and exact reductions

The checker keeps three residuals.
1. The scalar functional, including target, paired with the cost at position 0 after relabelling.
2. The sum of the three T effects on the assigned triple minus one third of its trace times $I$.
3. Three times the trace of the T effect for one distinguished member minus the sum of the traces on that triple.

The calculations average over all permutations. For residual 2 retain the unordered triple as an index, so relabellings of its three positions are allowed. For residual 3 retain the triple and one member, moved to position 0. One effect contributes its trace with coefficients $2,-1,-1$ in the three possible positions of that member. These are the channels 0,1,2 in the code.

Words consist of weight powers, undirected overlap edges and either $I$ or a terminal $q_a q_b^T$. Only symmetric parts are needed, since the total tests are symmetric and costs are symmetric. Diagonal inner products are one. In channel 0 a terminal with either end at position 0 vanishes on pairing. The total number of occurrences at each label is even, including the terminal. The verifier checks this property when reducing a word.

Pin position 0 for channel 0, and positions 0,1,2 for the two balance channels. Also pin all other slots appearing in the term except the one to be eliminated. Let $J$ be the resulting pinned set. When the eliminated label has weight exponent one and either two or zero vector occurrences, its conditional averages are
$$
 \mathbb{E}[u_jP_j\mid J]=\frac{2I-\sum_{i\in J}u_iP_i}{6-|J|},\qquad
 \mathbb{E}[u_j\mid J]=\frac{6-\sum_{i\in J}u_i}{6-|J|}.
$$
The identity part in the first rule reconnects the two adjacent edges or the terminal. Apply repeatedly. On a scalar terminal on three vertices that contains all three edges, the length-three identity $L_{r,r}=0$ gives a substitution. The coefficient of the scalar triangle is two because the two orientations coincide. Substitution lowers degree in the scalar part. The trace channel retains its scalar terminal without this substitution.

Collect the residual coefficients up to the permitted permutations. In each channel the verifier sums their absolute values multiplied by $2^{\sum e_i}$ for the weight powers $e_i$. Call these bounds $\sigma_0,\sigma_1,\sigma_2$. All overlap factors and terminals have norm at most one. In channel 0 the remaining trace factor has average one. Thus the functional has absolute value at most $\sigma_0$.

## Balancing the triple effects

For each of the 20 triples $J$, sum the T effects conditional on the assigned unordered triple being $J$. Denote these by $T_i$ for $i\in J$. Put $U=\sum_{i\in J}T_i$, $D=U-\operatorname{tr}(U)I/3$ and $b_i=3\operatorname{tr}T_i-\operatorname{tr}U$. Then $\|D\|\le\sigma_1$ and $|b_i|\le\sigma_2$. For the latter, adding the three trace contributions with the distinguished index moved to position 0 sums over the three choices of its original position. Averaging over the remaining orderings gives three times the conditional value of $b_i$ at that member. The stated bound is conservative.

Add to each $T_i$ the matrix
$$
 -D/3-b_i I/9+eI,\qquad e=\sigma_1/3+\sigma_2/9 .
$$
Each increment lies between $0$ and $2eI$. The corrected effects have equal traces and their sum is that common trace times $I$.

A triple of real positive semidefinite matrices with this property is a scaled convex mixture of real orthonormal-basis projections. For a positive common trace normalize it to one. If all three ranks were at least two, their supported real symmetric traceless perturbations would have total dimension at least six. Their sum lies in dimension five. A nonzero perturbation of sum zero is therefore possible in both directions. Every extreme point has a rank-one member, which is a projection. The other members act on its complementary plane, sum to its identity, and diagonalize together. Their trace constraints then give a mixture of the two assignments in this eigenbasis. The zero-trace case is immediate.

The corrected T loss is nonnegative by (1). Subtracting the increments costs at most $2e\sum_{i\in J}s_i$. The average of this trace sum over the 20 triples is three. All other tests have nonnegative averages. Thus (1) would require
$$
 \delta\le \sigma_0+2\sigma_1+\tfrac23\sigma_2 .
$$
The verifier proves the strict reverse inequality by integer and rational operations. This contradiction proves the theorem.
