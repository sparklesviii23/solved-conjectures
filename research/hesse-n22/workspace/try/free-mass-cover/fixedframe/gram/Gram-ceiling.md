# Ceiling on the best individual Hesse triple for the centered-star simulator

At visibility 0.77, the isotropic Hesse costs defeat every conditional measurement of the ten-coefficient centered-star form on every single triple, even when the coefficients can be selected afresh subject to global positivity. Consequently optimizing the sampling masses in this fixed conditional family cannot establish the sharp global Hesse threshold. The bound allows every conditional output to be reassigned to any of the nine Hesse labels. Optimization over general ternary measurements has additional freedom.

Let \(X,Y,Z\) denote Hesse projectors on an independent triple. Their three pair overlaps are \(x=1/4\), their Gram determinant is \(3/8\) and the real part of their cyclic triple product is \(r=1/16\). Put \(f=(x-1/3)^2\). For the Gram conditional effect \(F_X\) in `try/joint-certificates/qutrit-moments/Centered-stars.md`, its trace and the denominator of the normalized assignment are \(3h\), where
\[
 h=1/3+(3x-1)a+(r-1/9)b+3fH .
\]
Expanding the trace against its own line gives
\[
 \operatorname{tr}(XF_X)-h
 =\frac{2(1-x)c+4(r-x)e+2x(1-x)k+4(x^2-r)g}{3}
 +2x(1-x)L+f(1-x)J+2f(1-x)K .
\]
Here \(k\) denotes the coefficient of \(x_{YZ}X\) in the prior note. These expressions are invariant under cyclic permutation of the three labels. The normalized fidelity is therefore \(\operatorname{tr}(XF_X)/h\). To pass at \(v\) it must reach \(1+2v\).

Ten scalar tests from actual real Gram configurations impose linear inequalities on all globally admissible coefficients. The exact verifier solves their transposed coefficient system to express the coefficient vector of \(\operatorname{tr}(XF_X)-(1+2v)h\) as a positive combination of the ten constraint rows. At \(v=77/100\) the resulting rational upper bound is less than \(-52/100000\). An admissible rule cannot have zero mass here, since positive effects of zero trace vanish, contradicting that strict inequality. Repeated or dependent label triples span a plane or a line, and every assigned fidelity is bounded above by the trace of the corresponding plane projection. Their total fidelity is at most two. These two cases exhaust Hesse.

The same ceiling holds if each proposal slot can be reported under any Hesse label, with the decision depending on the proposal triple. On the 72 independent triples the verifier checks all \(72\cdot3\cdot9=1944\) objectives \(\operatorname{tr}(P_jF_i)-(1+2v)h\). There are six distinct linear objective vectors. A separate exact positive dual proves each scalar strictly negative at 0.77. This includes randomized relabeling by convexity. For a dependent triple all the conditional matrices preserve its plane and normal. Every Hesse ray outside that plane has squared projection 1/2 on the normal, by the determinant formula checked over the 12 possible planes. An outside assignment has fidelity at most 1/2 on its positive unit-trace slot, so if any output is outside the plane then the total fidelity is at most 5/2. If all are inside, the sum is at most the trace of the plane projector, namely 2. For a repeated proposal, both identical slots have identical matrices, so an optimal relabeling can assign them the same output and use at most two labels. Their fidelity is again at most 2. An assignment chosen separately after observing a hidden orthonormal basis in a decomposition has additional conditioning information.

The archived positive coefficient choice attains exactly \(44460553965429/58098592407494>0.76526\) on a single independent Hesse triple. This brackets the best attainable individual value between 0.76526 and 0.77, and leaves 0.75 a possible global target for this particular mechanism.

Run `python3 -IS verify_gram_ceiling.pyz` from any directory. The archive includes the earlier rational Gram formula, scalar Rayleigh tests, the ten new cuts and their exact dual check.

## Stronger obstruction when the archived coefficients and distinct-draw masses are fixed

At **0.72**, a nine-label, nonuniform, physical Gaussian-rational tuple has strictly negative surplus for the all-distinct average of the archived STAR conditional effects. All 72 ordered binary strategies also strictly fail, even after full optimization of their bases. The nine constant assignments fail. Any retained portion of a same-label or repeated-label conditional strategy is a positive mixture of these failing binary or constant strategies, so retaining it cannot rescue the average. A rational basis with labels 6, 7 and 8 passes at **0.9313** on this tuple. This example concerns the archived conditional assignment and its independent-draw weights on distinct triples.

The verifier constructs the physical weights by exact elimination on nine independent Hermitian projector coordinates. Write \(p_i=c_i/3\). Each cost is a rational positive square compressed to its own kernel complement. For a binary multiset with repeated label i and singleton j, the minimum assigned cost is \(s_i+\lambda_{\min}(A_j-A_i)\). Subtracting the trial threshold and a margin of one hundred-thousandth leaves a positive semidefinite rational matrix in every case.

For every distinct multiset compute its three conditional effects from the archived ten coefficients. The direct sum of their signed surplus with weights \(6p_i p_j p_k\) is strictly below minus one hundred-thousandth. The verifier independently recovers the identical rational number by subtracting all repeated draws from the raw simulator. Checking the orthogonal columns and scoring their projectors gives the competing basis above. The source data are in `deleted_tuple.json`.

The unrestricted 0.70 lower bound is certified in [the pair-cover proof](../paircover/Pair-cover.md).

## Determinant reweighting and a common obstruction at 0.75

For each distinct triple \(S=\{i,j,k\}\), put \(d_S=\det G_S\) and assign its original STAR slots the unnormalized probability factor \(6p_ip_jp_k((1-\lambda)+\lambda d_S)\), for \(0\le\lambda\le1\). The trace factor \(3h_S\) in the conditional measurement is included in the strategy mass. On Hesse, \(d_S\) vanishes on the 12 dependent triples and is 3/8 on the remaining 72. At \(\lambda=1\), their matrix sum gives exactly the isotropic noisy Hesse POVM at \(v=44460553965429/58098592407494\). The verifier checks every used positive matrix directly. If each labeled kernel projector changes by at most \(r\) in operator norm, each normalized effect has complementary compression at most \((1-v)/3+vr^2\). Consequently this single simulation ensemble suffices for every tuple of positive complementary costs in the independent radius 0.0815 at visibility 0.75.

On the physical 0.72 example above, the determinant endpoint reaches 0.8055 for the saved costs. For arbitrary positive costs sharing its kernels it reaches 0.7667, by bounding each output effect on its original kernel complement. The same effects cover independent perturbations of these kernels of operator norm at most 0.062027 at visibility 0.75. These are dual cost-cover neighborhoods. An input POVM with the specified rays still requires the projective-simulation inclusion appropriate to that input.

A second physical tuple defeats **every** \(\lambda\) at 0.75. Its nine projectors span the Hermitian matrices and their unique positive identity weights are unequal. All 72 optimal labeled binaries and nine constant assignments fail by more than 0.00001. Direct exact sums place both the unnormalized independent-draw and determinant-draw surpluses below \(-0.00001\). The intermediate scores are affine in \(\lambda\). A convex combination of the separately normalized endpoints has the same obstruction.

The same example also rejects every fixed-default pair-polar strategy using ordered pair weights \(3p_ip_j(1-x_{ij})/2\). Its two in-plane columns cost \(3\sum_{ij}p_ip_j\operatorname{tr}(A_iP_j)(1-\sqrt{1-x_{ij}})/2\). The mean perpendicular projector is \(I/3\), and each of the two proposal marginals equals \(p\). The best fixed default therefore has trace \(m=\min_i s_i\). Rational enclosures put its surplus below \(-0.00099\). An exact ONB on labels 2, 4 and 6 passes at **0.9374**. The squared-determinant weighting of the archived conditional measurements also passes this tuple at **0.7644**. Thus the example is a common obstruction to these specified averages at 0.75. The actual ternary optimizers on this tuple have positive slack. Inputs and factors are in `reweighted_tuple.json`.

