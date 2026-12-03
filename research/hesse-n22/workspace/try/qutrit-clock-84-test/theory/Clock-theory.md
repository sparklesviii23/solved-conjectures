# The 84 clock bases on the phased qutrit SIC family

Write `α = π/9`, `c = cos α`, and use the fiducial `(0,1,exp(it))/√2` with the nine Weyl translates as labels. Changing `t` by `2α` is a diagonal unitary and rowwise relabeling. Conjugation reverses `t`. We can therefore take `0 ≤ t ≤ α`; in this convention the minus-sign Hesse fiducial is equivalent to `t = α`. Define
$$
 q_2=\frac{9-8c}{27},\quad h_2=\frac{3+8c}{27},\quad
 q_3=\frac19,\quad r(t)=\frac{4c}{9\cos(\alpha-t)},\quad
 a=\frac{r(t)-h_2}{q_3-q_2}.
$$
Then the exact optimum, including all eigenbases from singular unitary completions, is
$$
 \boxed{v_{84\text{-clock}}(t)=
 \frac{h_2+a(1/3-q_2)}{1/2+a/3}.}
$$
It decreases strictly on the reduced interval. Its minimum is the Hesse visibility `(1+4c)/6`, and its maximum is the displayed expression at `t=0`. The intervals `0.79312841 < min < 0.79312842` and `0.80124444 < max < 0.80124445` follow by rational root enclosure. The proof below uses the actual contrast eigenbases.

## Equiangular triples and clock eigenvectors

For any ordered triple with a common overlap amplitude, rephase its unit columns so that the three cyclic inner products coincide. Their arguments can be made equal to any cube-root argument of the Bargmann product. The resulting circulant Gram matrix is invariant under cyclic column translation. Thus a common change of coordinates writes the rays as `D^j w`, where `D = diag(1,ω,ω²)` and `w` is a column with arbitrary complex components. A component of `w` vanishes precisely when the Gram is singular. For nonzero components the unitary polar factor of `Σ_j ω^(−j) D^j ww* D^(−j)` is a cyclic coordinate shift conjugated by the diagonal phases of `w`. Its eigenvectors are the three modulations of the flat vector with those phases. They are also the columns of the unitary polar factor of the ray column matrix. This establishes equality of the two bases regardless of the choice of cube root. In the singular case the same phase-gauged shift is a unitary completion, with arbitrary phases on missing components. Cyclically reordering the triple only multiplies its contrast by a unit-modulus scalar. Reversing it also takes an adjoint. These operations preserve the full collection of available eigenbases.

## Three coordinates after averaging

Index a ray by `(x,z)`, where its missing coordinate is `x` and its relative phase from coordinate `x+1` to `x+2` is `exp(it)ω^z`; coordinate arithmetic is modulo three. Average any labeled basis strategy over Weyl translations with the induced labels. The conditional trace-one matrix at `(0,0)` is then the average of the three columns transported back from their reported labels. A diagonal cube-root phase on coordinate 0 fixes that label and removes the two coherences involving the missing coordinate. The coordinate swap of 1 and 2 together with conjugation fixes the label, exchanges the two supported diagonals, and preserves their coherence. Both operations permute the frame and preserve the available clock bases. Let `q` be the missing diagonal and `h` the supported coherence multiplied by `exp(it)` in this matrix. These three real coordinates specify the averaged target completely. For a column `b` reporting label `(x,z)` its contribution before the factor `1/3` is
$$
 q=|b_x|^2,\qquad h=e^{it}\omega^z b_{x+1}\overline{b_{x+2}}.
$$
At visibility `v` the target has `q=(1−v)/3` and `h=v/2`.

There are 54 two-row triples, using exactly two values of the missing coordinate. For comparisons at their three intended labels a diagonal unitary carries each such triple at phase zero to the same triple at phase `t`. Two independent cyclic phase differences can be prescribed. The probabilities and the aligned coherences at the intended labels are therefore independent of `t`. For the two possible orientations of the missing rows, taking the two selected labels' phases to `1,ω` and the singleton's to `1` gives the representatives
$$
 (0,1,1),\ (0,1,\omega),\ (1,0,1)
 \quad\text{or}\quad
 (0,1,1),\ (0,1,\omega),\ (1,1,0),
$$
with common normalization `1/√2`. This follows by cyclic permutation of the coordinates and the same two independent diagonal phase differences. Every such triple has squared ray determinant `3/8` and Gram eigenvalue elementary symmetric functions `3,9/4,3/8`.

A three-row triple has exactly one label of each missing coordinate. Row and column rephasings and a column permutation give its unit-column matrix `(I+exp(iδ)X)/√2` with `X e_x=e_(x+1)`. Reduce `δ` to `[−π/3,π/3]` by choosing the cube root of the product of the three relative phases. The 27 triples split into three groups of nine with `δ=t,t−2α,t+2α`. At the strict interior of the reduced angle interval their ray polar matrix is
$$
 \tfrac13(2I+2X-X^2).
$$
Indeed `1+exp(iδ)ω^k` has positive cosine half-angle when the phase is chosen as `δ+2πk/3` for `k=−1,0,1`. The polar eigenphase is then `exp(i(δ+2πk/3)/2)`; the displayed matrix is the Fourier inverse after removing the common phase. Thus the supported entries of its intended columns have moduli `2/3` and the missing one has modulus `1/3`. In aligned coordinates their feature point is `(1/9,(4/9)exp(iδ))` or its complex conjugate according to the cyclic orientation convention. With the contribution convention above, `h=(4/9)exp(iδ)`. Phases from undoing row gauges cancel in the aligned coherence. Squared determinants vanish only for the endpoint `|δ|=π/3`. The first two sectors remain nonsingular throughout.

For clarity, the constant averaged two-row point can be read off from the Hesse endpoint. Exactly 72 Hesse triples are independent, 54 of two rows and 18 of three rows. Their equally weighted, intended-label polar strategy is covariant under the Hesse Clifford group. The Fourier matrix and the diagonal phase on the missing coordinate fix the Hesse fiducial line and act irreducibly on its complement. Thus the conditional matrix is scalar there. Its intended overlap is `s²/9`, with `s = tr √G` constant on all 72 triples. The positive singular values give `s²=4+4c`, either using their three elementary symmetric functions or by evaluating the three-row endpoints. This gives visibility `v_H=(1+4c)/6`. At `t=α` the two nonsingular three-row sectors average to `(1/9,4c/9)`. Subtracting their one-quarter contribution from the Hesse point yields exactly `(q_2,h_2)` above. In particular this argument also derives the reality of the two-row average. [Archived Hesse polar calculation](../../Global-frontier.md)

## Primal and dual that match

Write `β=α−t`. The chord joining the first two three-row sectors meets the positive real axis at `r(t)`. Both its endpoints have `q=q_3`. The segment joining `(q_2,h_2)` to `(q_3,r(t))` thus consists of actual strategies. The noisy target line meets it at the displayed visibility. To see the intersection lies on the segment, define `f=1/2+a/3`. At the Hesse endpoint `a=1/2` and the mixture has two-row weight `3/4`. The visibility rises with `a` since `(1/3-q_2)/2-h_2/3>0`. Even at its maximum the target missing probability exceeds `q_2` by the strict inequality `h_2<(1-3q_2)/2`; it is below `q_3` since `v_H>2/3`. This proves the primal claim. The exact checks give the monotonicity and endpoints stated above.

Set `A=a cos β`. The upper certificate is the real linear functional
$$
 L(q,h)=-Aq+\operatorname{Re}(e^{i\beta}h).
$$
Its value on the target equals its common value `H=h_2 cos β−A q_2` on the two-row point and both active three-row sectors when `v` is the displayed optimum. Its coefficient on `v` is strictly positive. The convention with conjugated `h` would conjugate the coefficient as well.

All nonsingular clock columns maximize `L` at their intended labels. For a three-row triple the intended coherence has modulus `4/9`; its angle against the functional is `±α` in the active sectors and `3α=π/3` in the third sector. These angles make the intended cube-root phase maximizing in that row. An alternative missing coordinate raises the diagonal penalty from `A/9` to `4A/9` and has coherence at most `2/9`, already bounded above by the intended real projection. The third sector has a smaller basis score than the two active sectors. For a two-row triple the intended missing probability is in `(0.080,0.081)` for either repeated-row column and in `(0.003,0.004)` for the singleton. Both are the smallest of their respective column populations. The aligned intended coherence of a repeated-row column has real part in `(0.402,0.404)` and imaginary absolute value less than `0.220`; for the singleton its real part exceeds `0.363` and imaginary absolute value is less than `0.001`. The competing-row coherence magnitudes are less than `0.202` and `0.054` respectively. These exact intervals follow from the two representative polar matrices and are checked in the verifier. They imply the intended projected real part is greater than any competing-row coherence. Within the intended row, the angle of the repeated-row coherence with the real axis has magnitude less than `π/6`, so its angle against the functional is below `π/6+α<π/3`. The singleton obeys the same bounds. Hence the best two-row basis score, averaged over its three columns, is its intended score. The two representatives have the same averaged intended feature point by interchanging the two supported coordinates and conjugating, and by conjugation with phase reversal of the labels within their rows. Equivalently in each representative the repeated-row coherences are conjugates and the singleton's is real. These identities follow by interchanging the first two columns under conjugation and diagonal phases. The exact intervals alone are needed for the strict per-column comparisons.

## Singular completions

For `0≤t<α` only the three same-row triples are singular. In the two supported coordinates their contrast is a rank-one multiple of a matrix unit, so every unitary completion sends one standard coordinate to a phase times the other. Therefore every eigenvector has equal modulus on these two coordinates, including eigenvectors inside a degenerate eigenspace. For an eigenbasis let `q_j` be its three missing-coordinate probabilities in this singular row. They sum to one. Reporting in this row costs diagonal term `−A q_j` with coherence magnitude `(1−q_j)/2`. Reporting elsewhere costs `−A(1−q_j)/2` with coherence magnitude `√[q_j(1−q_j)/2]`.

Let `k` columns report in the singular row. For `k=0,3` the total score is at most `1−A`, using Cauchy–Schwarz for `k=0`. For `k=1` let `q` be that column's missing probability. By Cauchy–Schwarz the other two coherence magnitudes sum to at most `√[(1−q)(1+q)/2]`. After adding the penalties the total is at most `1/2+1/√2−A/2`, its value at `q=0`.

For `k=2` let `u=1−q`, where `q` is the missing probability on the column reporting elsewhere. If the two same-row labels are equal, the sum of their coherences has modulus at most `u/2` by basis completeness. If they differ, their cube-root multipliers have sum of modulus one and difference of modulus `√3`. The sum of the two original coherences has modulus at most `u/2`, and their difference has modulus at most `(2−u)/2`. Decomposing the weighted sum into these sum and difference parts bounds it by `√3/2−(√3−1)u/4`, also valid for equal labels. Thus the total score is at most
$$
 \sqrt3/2+\sqrt{u(1-u)/2}-Bu,\qquad
 B=(\sqrt3-1)/4+3A/2.
$$
Its maximum is `√3/2+(√(B²+1/2)−B)/2`. All four bounds are strictly less than `3H`. Indeed `1/2≤A≤23/25`, `3H≥3c h_2−3A q_2`, and subtracting the latter affine expression from each upper bound gives a convex function of `A`. The rational verifier checks both endpoints. At `t=α` one has `A=1/2` and `L=|⟨ψ,b⟩|²−1/2` for a column and its reported ray. For an independent triple, cyclic averaging in its modulation coordinates makes the conditional effect have diagonal `1/3`. Positivity bounds each off-diagonal magnitude by `1/3`, so its overlap with the fiducial is at most `(Σ_k |w_k|)^2/3`, attained by the phase-aligned polar column. For every independent Hesse triple this is `s²/9`. Repeated labels or a dependent triple have assigned overlap sum at most two by comparison with their joint span projector. This gives the exact upper bound at Hesse over all projective bases and all reports, including singular mixed-row completions.

The unrestricted endpoint ceiling also follows directly. A reported triple spanning at most a two-plane has isotropic score at most two, by summing its three column scores against the projector onto that plane. This includes repeated reports. For any independent Hesse triple let \(X\) be its ray matrix, \(G=X^*X\), \(s=\operatorname{tr}\sqrt G\), and \(k=s/3\). The diagonal entries of \(\sqrt G\) all equal \(k\) by the circulant gauge. The Hermitian matrix \(Y=k(XX^*)^{1/2}\) satisfies \(X_i^*Y^{-1}X_i=1\) for all three columns. Hence \(Y\succeq X_iX_i^*\) for each assigned label and the score on any orthonormal basis is at most \(\operatorname{tr}Y=s^2/3\). The intended ray polar attains this value. All independent Hesse triples have the same Gram spectrum as the two-row representative, and \(s^2/3=(4+4c)/3>2\). Thus the endpoint argument covers even a mixed-row singular contrast with any choice of completion.

## Extended single-triple bound

Let `t_1,t_2,t_3` be the overlap amplitudes and `φ` the cyclic Bargmann phase. Rephase two off-diagonal elements of the ordinary unit-column Gram matrix `G` to be nonnegative, with the third carrying the Bargmann phase. When an overlap vanishes the phase is immaterial. Write
$$
 e=3-\sum_i t_i^2,\qquad
 D=1-\sum_i t_i^2+2t_1t_2t_3\cos\phi .
$$
The three nonnegative eigenvalues of `G` are the roots of `λ³−3λ²+e λ−D`. Let `s,q,r` be the first, second, and third elementary symmetric functions of their square roots. In particular `r=√D` and `s=√(3+2q)`. If the rank is at least two, `q>0` and the assigned amplitude on polar column `i` is
$$
 d_i
 =s-(sq-r)\frac{(1+q)^2-|G_{jk}|^2}{D+qe+3q^2+q^3},
 \qquad\{i,j,k\}=\{0,1,2\}.
$$
This follows from Cayley–Hamilton for `Y=√G`, giving `Y(G+qI)=sG+rI`, then the cofactor formula for the diagonal of `(G+qI)^(-1)`. At rank one `d_i=1/√3`. The least amplitude occurs opposite the smallest overlap amplitude, since `sq−r>0`.

An exact lower bound for arbitrary complementary positive costs of arbitrary traces on the three assigned labels is
$$
 V_{\mathrm{polar}}(t_1,t_2,t_3,\phi)=3\min_i d_i^2-2.
$$
Indeed the weighted assigned cost is at most `Σ_i s_i(1−d_i²)` for `s_i=tr A_i`, using `A_i≤s_i(I−P_i)`. A unitary completion of the ray polar factor gives the same formula at singularity. The target test is `min_i d_i²≥11/12`. Equal isotropic costs improve the expression to `(Σ_i d_i²−1)/2`.

This formula gives a strictly larger passing region than the maximum-overlap test. With overlap amplitudes `(2/5,0,0)` the minimum squared amplitude is `(1+√(21/25))/2`, which passes. The favorable equal-amplitude point `(2/5,2/5,2/5,φ=0)` has minimum amplitude `(√(9/5)+2√(3/5))/3` and also passes. Both examples use the actual clock basis. The second follows from the cyclic Gram lemma. For the first, the overlap pair lies in a two-dimensional block and the third ray is perpendicular. In ray polar coordinates the two-dimensional contrast, up to a unit scalar, has form
$$
 b(I+tX)+i\ell Z,\qquad b=\cos(\pi/3),\quad
 \ell=\pm\sin(\pi/3)\sqrt{1-t^2},
$$
where `X` swaps the two coordinates and `Z=diag(1,−1)`. Its unitary polar factor is `(bI+iℓ Z)/√(b²+ℓ²)`: multiplying the contrast by its adjoint gives a Hermitian matrix with eigenvalues `√(b²+ℓ²)±bt`, both positive. The two diagonal components of this factor are distinct, so the clock basis contains the two ray polar columns, together with the perpendicular ray.

For a general unequal triple one can compute an exact guarantee using the actual clock basis. Write the ray column matrix as `WY` with `W` unitary and `Y=√G`. The contrast is conjugate by `W` to
$$
 M=Y\operatorname{diag}(1,\omega^2,\omega)Y.
$$
If `V` is an eigenvector matrix of a unitary polar factor of `M`, a bottleneck assignment gives
$$
 V_{\mathrm{clock}}(G;V)=
 3\max_{\pi\in S_3}\min_i |(YV)_{i,\pi(i)}|^2-2 .
$$
Take the best admissible completion and eigenbasis when these are nonunique. These operations work directly on the four Gram invariants. For an algebraic triple the nonsingular, simple-spectrum expression can be evaluated using univariate algebraic roots and spectral projectors, or by outward-rounded intervals with eigenvalue separation. The ray polar formula is available as a separate projective strategy when the actual clock columns differ. Its passing region alone does not establish inclusion in the fixed clock ensemble.

## Structural scope

At the plus SIC endpoint `t=0`, all pair overlaps are `1/2`. No polar triple there passes the extended all-trace single-triple bound. For three-row triples the assigned squared amplitude is `(8/9)cos²(δ/2)≤8/9`; two-row triples have squared amplitude `(4+4c)/9<8/9`. In a same-row triple the sum of three assigned squared amplitudes cannot exceed two, by comparison with the common two-plane projector. In fact cyclic averaging of any assigned basis for an equiangular triple gives a conditional effect with diagonal `1/3` in the cyclic modulation coordinates, so the phase-aligned polar columns maximize the sum of assigned overlaps. Thus the fidelity bottleneck underlying the extended test remains at most `8/9` even with other bases. The clock ensemble nevertheless has the exact larger visibility proved above.

The plus endpoint has a three-row Gram determinant `1/2`, compared with Hesse's maximum `3/8`. The determinant is 12-Lipschitz for the maximum of the three projector operator-norm distances. Each pair trace changes by at most twice that distance and the triple trace by at most three times it, by a telescoping expansion and the trace norm bound of one for products of unit rank-one projectors. Consequently the plus endpoint is at projector distance at least `1/96` from any common unitary and permutation of Hesse. This gives an explicit separated frame that needs an ensemble argument for the stated triple test.

The archived moment estimate guarantees a large polar score for some triple in every equal-weight frame. For general triples its basis can differ from the clock basis, and the moment estimate controls equal isotropic costs. A universal theorem would need to control membership in the clock convex hull against arbitrary witness tuples, or resolve whether a low-overlap/ensemble dichotomy holds for every frame. The exact SIC result and the enlarged single-triple region handle distinct geometries within this question. [Archived moment estimate](../../global-door/Sharp-qutrit-isotropic.md)

Run the [rational verifier](verify_theory.py) under `python3 -IS`. It checks the endpoint enclosures, all representative column comparisons, all rational singular-completion thresholds, and both single-triple examples. The trigonometric formulas and continuum implications are proved above.
