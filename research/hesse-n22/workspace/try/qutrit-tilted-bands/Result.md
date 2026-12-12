# Every finite qutrit measurement is projectively simulable at visibility 18/25

**Theorem (computer-assisted).** For every finite POVM \(E\) on \(\mathbb C^3\), the POVM with effects
\[
 D_v(E_i)=v E_i+(1-v)\operatorname{tr}(E_i)I/3,\qquad v=18/25,
\]
is a convex combination of orthonormal-basis measurements with classical assignment of the outcomes. Thus \(v_3\ge0.72\). The proof places no restriction on the number, ranks, weights or phases of the original effects. The stronger target \(3/4\) remains open.

The previous 143/200 proof supplied the three-draw simulator and the table method. This proof credits an elementary two-column rotation in **both** the unconditional and pivot-conditioned pair tests, using one affine bound for each pair of interpolation nodes. The rotation is chosen on the trace ranges around those nodes. This keeps the optimization over the two directed costs linear. All 39 bands, including the tails, are checked here.

See [mixture construction](Construction.md) for a terminating extraction algorithm and a verified 73-basis example on the Hesse SIC.

## Exact replay

From this directory, with Python 3.13 or a compatible interpreter and no third-party packages, run

```sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verify.py" 6
python3 -IS "$D/mutations.py"
python3 -IS "$D/audit.py"
python3 -IS "$D/ceiling.py"
```

The first command verifies the certificate. The optional argument is the number of worker processes. [Replay log](replay.log) covers 4,016 cells and 3,035,885 pair vertices. These vertices are functions on entire overlap intervals. [Mutation tests](mutations.log) check the importance of the simulator, the tilt, table signs, target and every individual band. [Additional checks](audit.log) test interpolation and polynomial arithmetic on rational fixtures. The analytic reduction is given below. This is a rational certificate with a human proof of the reduction, without a proof-assistant formalization.

## 1. Separation and at most nine contacts

For fixed outcome count, the simulable set is compact and convex since bases form a compact set and deterministic assignments are finite. A failure would give a strict separator \((H_i)\) with larger value on some depolarized measurement than on any labelled basis. Maximize this value over all input POVMs. The objective matrices are \(D_v(H_i)\) by self-adjointness. Semidefinite duality gives a Hermitian \(T\) with
\[
 A_i=T-D_v(H_i)\succeq0,\qquad \max_E\sum_i\operatorname{tr}(D_v(H_i)E_i)=\operatorname{tr}T.
\]
Both problems are strictly feasible by taking equal positive effects and a large scalar dual. At an optimum \(A_i E_i=0\), since the individual nonnegative trace products sum to zero. Spectrally split the effects and retain a vertex of the nonnegative coefficients expressing \(I/3\) in the resulting projectors. More than nine positive coefficients permit a two-sided perturbation by linear dependence in the nine-dimensional real Hermitian space. Write the retained data, with repeated parent costs allowed, as
\[
 \sum_i p_i P_i=I/3,\quad P_i=|u_i\rangle\langle u_i|,\quad
 0<p_i\le1/3,\quad A_i P_i=0,\quad n\le9.
\]
Here \(\sum p_i=1\). The score of a labelled basis with projectors \(R_a\) and labels \(i_a\) is
\[
 \sum_a [\alpha s_{i_a}-\operatorname{tr}(A_{i_a} R_a)],\qquad
 s_i=\operatorname{tr} A_i,\quad \alpha=(1-v)/3 .
\]
Before rescaling this equals \(v\) times the excess of its separator value over \(\operatorname{tr}T\), by inverting \(D_v\). Return split labels to their parents. Under strict separation every such score is negative. A zero cost would win by a constant assignment. Scale the costs so \(\sum p_i s_i=1\), and set \(m=\min s_i\le1\). Write
\[
 x=\operatorname{tr}(P_i P_j),\quad a=s_i y=\operatorname{tr}(A_iP_j),\quad
 b=s_j z=\operatorname{tr}(A_jP_i),\quad u=\sqrt{1-x}.
\]
In particular \(0\le y,z\le1-x\).

## 2. Necessary inequalities from binary assignments

For distinct labels with \(s=s_i,t=s_j\), set \(K=(1-2\alpha)s-\alpha t\) and \(J=(1-2\alpha)t-\alpha s\). Optimizing the singleton column against a repeated label in both directions gives
\[
 -J I\prec A_i-A_j\prec K I.
\]
Testing at the contact rays gives \(a<K, b<J\). Hence all traces are at most \((1/\alpha-2)m\). In particular \(m\ge 1/(1/\alpha-2)>11/100\). For a trace band \([l,h]\) we need only
\[
 \frac{1-v}{v(2-3p_i)}\le s_i\le
 \min\left(\frac{1+2v}{1-v+3vp_i},\ l+(1-l)/p_i,\ (1/\alpha-2)h\right).
\]
The first bound follows by summing \(a<K\) with weights \(p_j\) off the diagonal, using \(\sum_j p_j a=s/3\). For the first upper bound sum \(0<J\) with the same weights. The second uses the lower bound \(l\) on all other traces. These bounds justify the rectangle pruning in [checker.py](checker.py). Also
\[
 x\le\frac{(1-3p_i)(1-3p_j)}{9p_i p_j}
\]
by \(3p_iP_i+3p_jP_j\preceq I\), or its two-column Gram matrix.

For \(x<1\) compress the difference to the ray plane. Each compressed cost has rank at most one with trace \(a/(1-x)\) or \(b/(1-x)\). Their range directions have squared overlap \(x\). The eigenvalue spread of the difference is
\(\sqrt{(1-x)(a+b)^2+x(a-b)^2}/(1-x)\). It is bounded by \(K+J=v(s+t)\), hence \(a+b\le v(s+t)u\).

A second bound follows by taking the variance of the compressed difference at \(u_j\). Its mean is \(a\) and the variance is \(xa^2/(1-x)\), bounded by \((K-a)(J+a)\) from the spectral interval. Thus
\[
 a\le \tfrac12\left[(1-x)(K-J)+\sqrt{(1-x)^2(K-J)^2+4(1-x)KJ}\right]
 \le K-\frac{K^2}{K+J}x .
\]
The radical is concave in \(1-x\), so the tangent at one gives the last bound. Exchange labels for \(b\). At \(x=1\) both directed costs vanish.

### Exact outer polygon at each node pair

Use the smallest and largest grid traces in cells incident to the two nodes, denoted \(s_-,s_+,t_-,t_+\). Set \(c=1-2\alpha-\alpha t_-/s_+\), \(d=1-2\alpha-\alpha s_-/t_+\), and \(r=\min(1,s_-/t_+,t_-/s_+)\). These upper-bound \(K/s,J/t\) and lower-bound the smaller trace ratio, respectively. If either cap is negative, the node pair is impossible. The function \(C-C^2x/(C+D)\) increases in both nonnegative inputs. Thus
\[
 y\le c-\frac{c^2x}{c+d t_+/s_-},\qquad z\le d-\frac{d^2x}{d+c s_+/t_-}.
\]
A zero numerator means zero correction. Further, for \(q\in\{1/2,13/20,4/5,19/20\}\),
\[
 y+z\le(1+r)v\frac{1+q^2-x}{2q}+(1-r)(1-x).
\]
Indeed divide \(a+b\le v(s+t)u\) by the larger trace and add the missing fraction of the smaller normalized cost using \(y,z\le u^2\). If \(vu\le u^2\) the ratio can be reduced to \(r\). Otherwise the trivial \(2u^2\) bound suffices. Then majorize \(u\) by the indicated tangent.

The checker uses the lowest incident weights for the upper bound on \(x\). It drops a pair if those weights times the minimal trace excesses over \(l\) already sum to more than \(1-l\). All polygon boundaries in \((y,z)\) are axial or have slope minus one, with offsets affine in \(x\). Intersecting every nonparallel pair of boundaries and clipping the result against all inequalities gives the complete list of affine vertices and their validity intervals. This includes coincident and collapsed faces.

## 3. Distinct triples from a three-draw simulator

The [simulator certificate](co7_1e.json) is copied from the earlier 143/200 experiment. We verify its identities afresh with [verify_sos.py](verify_sos.py). Write \([B]_0=B-\operatorname{tr}(B)I/3\). For projectors \(X,Y,Z\) the three cyclic outputs have the form
\[
 F_X=hI+[T(X,Y,Z)-\tfrac13\sum_{\rm cyc}T]_0,
\]
with cyclic scalar \(h\). The coefficient order is defined in [gram_engine.py](gram_engine.py). The scalar monomials have total degree at most two in the three squared overlaps and the real and imaginary parts of \(\operatorname{tr}(XYZ)\). For \(T\) they multiply the identity, the projectors, and the Hermitian sums and imaginary differences of ordered two- and three-projector words. The outputs sum to \(3hI\) and each has trace \(3h\).

* **Positivity.** For unit columns \(V=[u_X,u_Y,u_Z]\) the checker compares every entry of \(V^*F_X V\) as a polynomial in the three complex inner products and their conjugates. [sos_blocks.py](sos_blocks.py) expands a sum of positive forms with multipliers one, squared-overlap complements and the Gram determinant. The forms are vector Gram sums, scalar Gram sums times \(I\) or \(I-P\), and Gram sums using conjugate cross products. For the latter, pairing a normal with the missing column gives the conjugate determinant up to orientation. The 545 Hermitian coefficient blocks are checked by exact rational elimination with a zero-pivot test. Equality on invertible triples proves positivity there and continuity covers singular triples.
* **Averaging.** With \(Y,Z\) drawn independently from any law with mean \(I/3\), the identity is
\[
 \mathbb E F_X=I/3+w[X]_0,\qquad w=11846385966919/17592186044416.
\]
By covariance one may set \(X=e_1e_1^*\). The polynomial is of degree at most three in each of the other projectors. [moment_engine.py](moment_engine.py) homogenizes each moment to degree three using the unit norm, then uses the nine first-moment constraints to eliminate nine of the 100 third-moment coordinates. It checks all coefficients of the residual in the remaining 91 variables. Only sufficiency of this polynomial identity is needed.
* **Repeated labels.** [exact_star.py](exact_star.py) verifies the polynomial identity
\[
 F_X(X,Y,Y)=d(x)I+b_X(x)X+b_Y(x)Y+b_Z(x)(XY+YX)+c(x)i[X,Y].
\]
Here \(x=\operatorname{tr}(XY)\), and we use \(h(x)=\operatorname{tr}(F_X)/3\) in this specialization, with \(h_*=h(1)\). The verifier derives [these polynomials](rule.json) from the same rational coefficients.

Any positive ternary tuple of trace-one effects summing to \(I\) is a convex combination of labelled bases in dimension three. If all three ranks are at least two, the traceless support perturbations have total dimension at least nine and their sum takes values in dimension eight. A nonzero two-sided perturbation excludes extremality. A rank-one effect is a projector, leaving complementary trace-one effects on a plane, which diagonalize together and mix the two assignments. Compact convexity proves the assertion. Thus any nonzero output triple divided by \(3h\) can be used, and a zero-mass triple contributes zero.

Draw labels independently with probabilities \(p_i\). The full average score of the unnormalized outputs is \(w-v\) by the averaging identity and \(\sum p_i s_i=1\). Delete every triple with a repeated label. Deleting three copies of \(i\) adds \(3vh_*s_i p_i^3\). For a singleton \(i\) with two copies of \(j\), the aggregate effect for \(j\) is \(3hI-F_X\). Cross and commutator terms drop out of both cost traces by contact. Summing both orientations gives the remaining score
\[
 w-v+3vh_*\sum_i s_i p_i^3+3\sum_{i<j}p_ip_j B_{ij},
\]
where \(p=p_i,q=p_j\), \(U=d-(1-v)h,\ V=(1+2v)h-d\), and
\[
 B_{ij}=(sq+tp)U+(sp+tq)V+sy(qb_Y-pb_X)+tz(pb_Y-qb_X).
\]
Under strict separation this score is nonpositive.

## 4. Conditional pair measurements and the rotation gain

Sample an ordered pair with probability \(3pq(1-x)/2\). Parseval gives first marginal \(p_i\). Given that label, the mean projector of the normal to the pair plane is \((I-P_i)/2\), since the projected second ray has this mean and the two projectors sum to \(I-P_i\). The unconditional normal mean is \(I/3\). Assign the normal to a fixed minimum-trace label. Its conditional score is at least \(-(1/2-\alpha)h_0\) where \(h_0\) denotes the upper endpoint of the trace band, and the unconditional score is \(-vm/3\).

Choose the optimal two columns within the plane. The minimum cost times \(1-x\) is
\[
 Q=\frac{a+b-\sqrt{u^2(a+b)^2+x(a-b)^2}}2.
\]
This follows from the least eigenvalue of the compressed difference in Section 2. Coincident rays receive zero sampling probability. At each label take a nonnegative multiplier \(\lambda_i\) for the conditional score times its first marginal, and take \(H\ge0\) for the unconditional score. Under strict separation the sum of these scores and the distinct-triple score is nonpositive. Using the normal lower bounds, it is at least
\[
 \sum_i p_i\left[(w-v)s_i+3vh_*s_i p_i^2+
 \lambda_i(\alpha s_i-(1/2-\alpha)h_0)+H(2\alpha-vh_0/3)\right]
 +3\sum_{i<j}p_ip_j E_{ij},
\]
\[
 E_{ij}= B_{ij}+\frac\alpha2(1-x)(\lambda_i t+\lambda_j s)
 -\left(H+\frac{\lambda_i+\lambda_j}{2}\right) Q.
\]

The symmetric polar cost is \(Q_0=(1-u)(a+b)/2\). For \(0\le d\le k\le1\) and \(k^2\le 2d-d^2\),
\[
 Q_0-Q\ge \tfrac{x}{2}\big[(k-du)a-(k+du)b\big].
\]
Indeed project \((u(a+b),\sqrt{x}(a-b))\) onto the unit vector \((\sqrt{1-k^2x}, k\sqrt{x})\) and use \(\sqrt{1-k^2x}\ge1-dx\). The latter follows by squaring. One may reverse the two roles.

For each pair of interpolation nodes, choose the forward orientation only when \(s_->t_+\), or the reverse only when \(t_->s_+\), otherwise take zero. The [checker](checker.py) verifies the two scalar inequalities on every tilt. In the forward orientation the affine gain used is
\[
 G=\tfrac{x}{2}\big[(k-du)s_-y-(k+du)t_+z\big].
\]
Since \(k-du\ge0\), this bounds the actual gain from below throughout every incident cell pair. The reverse bound exchanges the roles. This construction allows different tilts at the corners without treating the optimum as affine.

## 5. From finitely many checks to the continuum

Each band table gives a rectangular grid in \((p,s)\) and five values \((A,B,C,D,\lambda)\) at every required node. Here these letters denote scalar potentials. Interpolate bilinearly in each cell. For an edge write
\[
 L_{ij}= A_i+B_i x+C_i y+D_i t + A_j+B_j x+C_j z+D_j s.
\]
At every pair of active nodes the checker proves \(E_{ij}\ge L_{ij}\) with \(Q\) replaced by \(Q_0-G\). For fixed overlap the difference is affine in \((y,z)\), so the polygon vertices suffice. On each vertex interval substitute \(x=1-u^2\). The result is a polynomial of degree at most six in \(u\). The checker clears positive denominators, rounds the two radical endpoints outwards to a grid of step \(10^{-9}\), and certifies nonnegative Bernstein coefficients, subdividing by exact bisection where necessary. The integer transform scales every coefficient by the same positive factor \(60\cdot10^{54}\).

To extend this check, average the corners independently for the two labels with their bilinear weights, keeping \(x,y,z\) fixed. The terms of \(B_{ij}\), \(L_{ij}\) and the cross-label offsets reproduce their actual values. The charge \(H+(\lambda_i+\lambda_j)/2\) is nonnegative and averages exactly, so the credited rotation gain is at most the true charged gain. The only other products that require care are \(\lambda_i s_i\) and \(\lambda_j s_j\) in the polar cost. The node constraints make \(\lambda\) nondecreasing in trace at each fixed weight. Hence the interpolated product is at least the product of interpolants, by nonnegative covariance. This term enters with a minus sign. Thus the average of the corner lower estimates is a lower bound for the actual edge expression.

Using the row identities
\[
 \sum_{j\ne i} p_j(1,x,y,t)=(1-p_i,1/3-p_i,1/3,1-p_i s_i),
\]
the resulting total lower bound is \(\sum_i p_i R_i\), with
\[
 R_i=(w-v)s_i+3vh_*s_i p_i^2+\lambda_i(\alpha s_i-(1/2-\alpha)h_0)
 +H(2\alpha-vh_0/3)
 +3[A_i(1-p_i)+B_i(1/3-p_i)+C_i/3+D_i(1-p_i s_i)] .
\]
Each table includes \(\mu\le0\) and \(\nu\) such that, throughout every required cell,
\[
 p[R-\nu(s-1)-10^{-12}]-\mu(1-9p)\ge0 .
\]
The checker uses tensor-product Bernstein coefficients of bidegree \((3,2)\), which suffices by bilinearity. Summing yields
\(\sum_i p_i R_i\ge10^{-12}+\mu(n-9)\ge10^{-12}\).
This contradicts strict separation. The [39 certified bands](bands) join from \(11/100\) to one, and Section 2 excludes smaller positive minima. This proves the theorem.

## 6. What blocks 3/4 in this method

**Exact negative result for the fixed strategy family.** Take the Hesse SIC, with rays given by the three cyclic shifts of \((0,1,-\omega^j)/\sqrt2\), \(j=0,1,2\), \(\omega=\exp(2\pi i/3)\). Then \(p_i=1/9, x=1/4\) off the diagonal. Set \(A_i=(I-P_i)/2\), so \(s_i=1, y=z=3/8\). The score in Section 3 is affine in \(v\) with unique zero
\[
 \frac{26865126428574533}{36080087092350768}\simeq0.7445970504.
\]
Every unconditional pair test with a fixed normal report pays normal cost \(1/3\). Even choosing the best fixed normal report separately for each pivot gives conditional mean normal cost at least \((1-3/8)/2=5/16\). The plane cost is nonnegative and the three offsets sum to \(1-v\). Thus no nonnegative mixture of these tests and that fixed distinct-triple score wins at \(3/4\). Binary and constant assignments also lose since two copies alone cost at least \(1/2\). This is an obstruction to those averages, not a counterexample to N22. See [calculation](ceiling.py) and [log](ceiling.log).

## Search provenance

The simulator and its five support modules plus its verifier come from the earlier qutrit-star-exact-0715 experiment. The row and polygon code was adapted from its middle checker. The polynomial checks are independent of LP tolerances. The optional [coarse search](cheb.py) and [finer search](new.py) use NumPy, SciPy and highspy. They cannot certify the bound. [accept.py](accept.py) rounds a proposal and requires exact acceptance. To reproduce a representative fit from this folder, use a scratch copy to preserve the saved tables.

```sh
K=1 LPITERS=64 python new.py 0.72 0.43 0.435 13 10
python accept.py fit_new1_0.72_0.43_0.435.json
K=1 python new.py 0.75 0.42 0.421 14 12
```

The [0.75 search](logs/test75.log) returned a negative relaxed margin. The Hesse calculation above gives an independent exact limitation. A separate [unequal-weight triple experiment](../qutrit-weighted-triples/Result.md) also failed to certify 0.75.
