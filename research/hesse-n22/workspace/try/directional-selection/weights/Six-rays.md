# Simultaneous qutrit fidelity with arbitrary isotropic cost traces

Let Σ c_i P_i=I on C³ admit a Parseval subframe with at most six positive rays. There are three assigned labels and one orthonormal basis, with each of its three intended fidelities at least q=8621/10000. Consequently every isotropic cost tuple A_i=s_i(I−P_i)/2 with arbitrary positive s_i passes at v=(3q−1)/2=15863/20000, strictly above the Hesse benchmark. If the projectors are jointly real under one unitary, a vertex of their Parseval weight polytope uses at most six rays because the real symmetric matrices have dimension six. The selected basis can then be real. This also covers all positive costs with Re A_i=s_i(I−P_i)/2 in that basis, allowing independently varying imaginary skew components.

For every finite complex qutrit Parseval frame, including arbitrary traces of the scalar-complement costs, the same method gives visibility at least 19/25. A basic feasible Parseval weight law on the supplied rays uses at most nine labels, since the real dimension of the Hermitian 3×3 matrices is nine. The following table gives the precise guarantees. In any row it suffices to have a weight law with collision probability r=Σ(c_i/3)² at least the reciprocal of the listed support bound.

| Support bound | Simultaneous squared overlap q | Contact visibility | Shape constant K | Small-s gate | Large-s gate | Terminal boxes |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 8621/10000 | 15863/20000 | 44 | 2.815 | 2.859 | 23,133 |
| 7 | 1277/1500 | 777/1000 | 79/2 | 2.791 | 2.848 | 19,318 |
| 8 | 1267/1500 | 767/1000 | 73/2 | 2.780 | 2.841 | 33,827 |
| 9 | 21/25 | 19/25 | 139/4 | 2.774 | 2.836 | 38,886 |

In the derivation below use the six-ray row. Each other row makes the replacements q, K, the two s gates and r≥1/n listed in the table. The same standalone verifier checks each analytic gate, enclosures on the entire three-dimensional overlap cube and the strict moment contradiction for each row.

## A weighted basis criterion for a fixed triple

Let T have the three unit rays as columns, G=T* T, D=det G>0, g=√D, H=√G, s=tr H, h=(s²−3)/2. Let x_ij be the squared overlap of rays i and j, e=3−Σ x_ij, x̄=(Σx_ij)/3, V=Σ(x_ij−x̄)². The trace identity is C(s)=(s²−3)²/4=e+2sg. The exterior-square spectral action gives (√adj G)_kk=(adj H)_kk. Cayley–Hamilton gives H⁴=(s²−h)G+(g−sh)H+sgI and adj H=G−sH+hI. Thus with k the complementary label to i,j,

    b_ij=1−(adj H)_kk=b₀ + l(x_ij−x̄),   b₀=1−h/3,   l=s/(sh−g).

The b_ij lie in [0,1], since the diagonal of √adj G is bounded above by the square root of the corresponding diagonal of adj G, which is 1−x_ij.

For any probability vector p, put B=T diag(p). The squared nuclear norm of B equals tr(B*B)+2||Λ²B||_*. Evaluate the latter trace norm on the polar factor of Λ²T. Its lower bound is Σ_(i<j)(1−b_ij)p_i p_j, since the Gram of Λ²T is adj G up to the conventional signed indexing and complex conjugation. Therefore

    ||T diag(p)||_*² ≥ 1−2 Σ_(i<j) b_ij p_i p_j.

If the right side is at least q for every p, one basis attains fidelity at least q on each column. Here is an attainment argument, including boundary minimizers. Minimize the nuclear norm of T diag(p) on p_i≥ε, Σp_i=1, and take its unitary polar factor U at this minimum. Its derivative in each p_i equals the real diagonal overlap with column i of U, in [0,1]. These derivatives equal some λ on the free coordinates and are ≥λ on the saturated coordinates. Euler's homogeneous identity gives λ≥||T diag(p)||_*−3ε≥√q−3ε. Compactness as ε→0 proves the assertion. Real T gives real polar factors. The same argument applies whenever the *actual* norm is at least √q for every p; the displayed lower bound is a convenient test.

## A shape inequality for a failing triple

Put S²=9q, C=(S²−3)²/4, Φ=4S²D−(C−e)². The exact shape lemma is

    if the triple fails the universal nuclear-norm test, Φ≤44V.

Here are details of the analytical and interval gates. If s≤S then Φ≤0 by the trace identity. If the explicit lower bound in the previous section fails for a p and s≥S, write t=Σ(p_i−1/3)². Elementary symmetric-polynomial expansion gives Σ(p_i p_j−mean pair product)²≤t/4. In homogeneous variables this is (Σp)^4−3(Σp)²e₂(p)−4e₂(p)²+12(Σp)e₃(p)≥0. Substituting p=(a+b+c,a+b,a) expands it with only nonnegative coefficients. Thus Cauchy–Schwarz gives

    (s²−S²)/9 ≤ l √(Vt)−b₀t ≤ l²V/(4b₀).

Subtract the two trace-identity squares to obtain

    Φ ≤ (s²−S²)[(s²+S²−6)sg−4g²].

For S≤s≤2.815 these bounds give Φ<44V when V>0. To bound g, center the three singular values at s/3, writing Q=3−s²/3. Their product is at most (s/3)³−s Q/6+Q^(3/2)/√54, since the maximum product of three zero-sum variables of squared norm Q has two equal entries. The verifier bounds the displayed formulas in rational intervals of width 0.001 in s, using the fact that the bracket increases in g throughout (0,1). If s≥2.859 a failing triple is impossible: a diagonal fidelity (H_ii)²<q gives weighted graph degree 1−(H_ii)²=Σ_(j≠i)|H_ij|², so the total fidelity loss is at least twice this degree. Hence s²≤3Σ(H_ii)²<3+6q. When V=0 all diagonals of H coincide and s≥S suffices directly.

For the intermediate range compute the least admissible determinant with Φ≥44V:

    D₀=max{0, 1−Σx−2√(x₁x₂x₃), [(C−e)²+44V]/(4S²)}.

When D₀ exceeds min{1,1−Σx+2√(x₁x₂x₃)}, the box has no such triple. Otherwise D₀ is feasible: the three off-diagonal phases of a Gram can realize every determinant in this interval, and the one- and two-row minors and determinant ensure PSD. With fixed pair overlaps the actual ||T diag(p)||_* increases weakly with determinant, for every p. Indeed trace and e₂ of the weighted Gram stay fixed, while its determinant is (Πp)²D; the largest solution of its trace-root identity therefore increases. This includes p on the boundary by continuity. It suffices to test D₀. The verifier orders the overlaps, encloses D₀, and encloses its physical s≥S using bisection on the increasing branch of the trace identity. It bounds the three b_ij upwards and evaluates their exact quadratic maximum on the simplex. For sorted upper bounds x≤y≤z on the b's the maximum of 2Σ b_ij p_i p_j is z/2 if z≥x+y, and otherwise 2xyz/[2(xy+yz+zx)−x²−y²−z²]. This follows from the three boundary edges and the interior stationary equations. All lower/upper numeric operations are directed dyadic operations on integers; the cover of [0,1]³ has 23,133 terminal boxes. In its upper-s and small-s gates the verifier tests the actual s of D₀, so the monotonicity in the determinant is only needed for the *actual nuclear norm*, not for the exterior-square minorant.

## Averaging removes the failed-triple alternative

The small-s check inside the three-overlap cover applies to the *least* admissible determinant D₀. At that determinant Φ≥KV by construction. When V>0 the checked strict small-s inequality rules out a failed nuclear-norm test there. When V=0, the trace-root identity and Φ≥0 imply s≥S, and the polar diagonal is constant, so the test succeeds as well. For every larger feasible determinant the true nuclear norm for each p can only increase. The two one-sided root bisections use the increasing residual (z²−3)²/4−e−2gz on z≥S up to the initial outward rounding. A positive lower residual gives an upper bound on the root and a nonpositive upper residual gives a lower bound. Each bisection returns only its guaranteed endpoint.

The same theorem holds for any number of rays admitting a Parseval weight law with r=Σ(c_i/3)²≥1/6. A subframe of size at most six has this property by Cauchy–Schwarz. Draw labels i,j,k independently with probabilities π_i=c_i/3. Use δ=E[x²]−1/6. The exact moment identities in ../../global-door/Sharp-qutrit-isotropic.md give E D=2/9, E[D(e−9/4)]=δ and E D²≥1/12+5δ². By conditioning on the third label,

    E[D Σ (x−1/4)²]=E[(1−x)(x−1/4)²] ≤ U(δ,r),
    U(δ,r)=δ+1/16−9r/16−(δ+1/12−3r/4)²/(1/3−r).

For the inequality, remove the diagonal pairs (total probability r), then apply Cauchy–Schwarz to E_off[x (x−1/4)²] with E_off[x]=1/3−r. The bound U decreases in r because its r derivative is −[3/4−(δ+1/12−3r/4)/(1/3−r)]². If r=1/3 the nonnegative off-diagonal overlaps vanish and the selected frame is orthogonal. Also E[D(e−9/4)²]≥(9/2)δ² and Σ(x−1/4)²=V+(e−9/4)²/3.

If every positive-determinant triple failed, the shape lemma would give E[D(Φ−44V)]≤0. Writing B=C−9/4, the moment bounds instead give

    E[D(Φ−44V)] ≥ S²/3−(2/9)B²+2Bδ
        +[20S²+(44/3−1)(9/2)]δ²−44 U(δ,1/6).

The right side is a rational quadratic with positive leading coefficient and negative discriminant. This contradiction proves existence of the robust triple. The proof uses no restriction on trace ratios or phases. For the comparison with the benchmark t₃=(1+4cos(π/9))/6, the verifier places (6v−1)/4 above the root of 8x³−6x−1 on [1/2,1].

There is a second sufficient condition for the same conclusion. Use any Parseval support on at most nine rays, or any weight law with r≥1/9. If δ≥9/100 then the same quadratic, evaluated with U(δ,1/9), has positive value and positive derivative at 9/100 and positive second derivative everywhere. These three rational comparisons are checked by the verifier. More generally the frame-specific test is positivity of the lower bound at the actual pair (δ,r).

Run python3 -IS verify_weights.py. The checker imports only the sibling shape.py and Python standard library modules.
