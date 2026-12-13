# Determinant weighting with biased costs

**Analytic negative result.** The proposed per-column maximum fails for a seven-ray resolving frame with every eigenvalue share at least \(7/20\). The same example works for every determinant power from \(3/2\) through \(5/2\). Thus none of the seven requested floors up to .35 suffices for this candidate. This is a failure of a sufficient condition for N22. A basis using cost compensation can still succeed.

**Floating evidence.** The two sum tests survived the 94 joint searches below. A coupled curvature test near Hesse favors the sum tests, although the cross coefficient can scale as \(\sqrt\nu\) and can persist on phased SICs where \(\nu=0\). No unrestricted visibility conclusion follows.

## Definitions

Let \(p_i>0,\ \sum_i p_i P_i=I/3\), where \(P_i=[r_i]\) projects onto a unit ray. Let \(A_i=s_i C_i\succeq0,\ \operatorname{tr}C_i=1,\ C_iP_i=0,\ \delta_i=\lambda_{\min}(C_i|_{P_i^\perp})\). For three independent draws write D for the Gram determinant, R for an ordered orthonormal basis of projectors, \(S=\sum_b s_{i_b}\),
\(v_H=(1+4\cos(\pi/9))/6,\ \alpha=(1-v_H)/3\).
The three proposed quantities at power k are
\[
 M_k=\mathbb E D^k\min_R\max_b (\operatorname{tr}C_{i_b}R_b-\alpha),
\quad N_k=\mathbb E\frac{D^k}{S}\min_R\sum_b s_{i_b}(\operatorname{tr}C_{i_b}R_b-\alpha),
\quad E_k=\mathbb E D^k\min_R\sum_b s_{i_b}(\operatorname{tr}C_{i_b}R_b-\alpha).
\]
The reported normalized scores divide M and N by \(\mathbb E D^k\), and E by \(\mathbb E D^k S\). These denominators are positive. [review.csv](review.csv) also gives the quantities before division. With equal prices N and normalized E agree.

## 1. A seven-ray obstruction for M

In coordinates \(e_0,e_1,e_2\), let \(\omega=e^{2\pi i/3}\). Use the six rays
\[
 r_{a,j}=(e_0+\sqrt3\,\omega^j e_a)/2,\quad a=1,2,\quad j=0,1,2,
\]
with probability \(4/27\) each and the ray \(e_0\) with probability \(1/9\). The two trine sums are diagonal and give the claimed resolution. For a trine ray choose cost
\[
 C_{a,j}=\tfrac{13}{20}([e_0]+[e_a]-[r_{a,j}])+\tfrac7{20}[e_{3-a}],
 \qquad C_0=([e_1]+[e_2])/2 .
\]
There are only two kinds of positive determinant triples.

**A pair from the same trine, plus a ray from the other.** There are 18 unordered triples of determinant \(27/64\). The pair has squared overlap \(7/16\). In plane coordinates the rays are \((c,\pm s)\) after rephasing, \(c^2+s^2=1,\ c^2-s^2=\sqrt7/4,\ cs=3/8\). For their two assigned columns let X and Y be the sums of squared moduli along the first and second plane axes, respectively. Both lie in \([0,1]\). Cauchy–Schwarz bounds the sum of their costs below by
\[
 \tfrac{13}{20}(s\sqrt X-c\sqrt Y)^2+\tfrac7{20}(2-X-Y).
\]
This is convex in X,Y by concavity of the geometric mean. Both derivatives at \((1,1)\) are negative, since the larger is \((13/20)(1+\sqrt7)/8-7/20<0\). The tangent plane there gives a lower bound of \(13/80\). The maximum column cost is at least \(13/160=.08125\).

**One from each trine, plus the axis.** There are 9 unordered triples of determinant \(9/16\). Diagonal phases set both trine indices to zero. Use weights \((.28,.28,.44)\) in this order and let
\[
 F=10^{-5}\begin{pmatrix}654&-6026&-6026\\-6026&-327&1272\\-6026&1272&-327\end{pmatrix},
 \qquad g=10^{-5}(4468,4468,-3606).
\]
For each of the three slots \(w_i C_i-F-g_iI\succ0\). In units of \(10^{-5}\), the first matrix is
\[
 \begin{pmatrix}8528&b&6026\\ b&409&-1272\\6026&-1272&5659\end{pmatrix},\qquad b=6026-4550\sqrt3\in(-1855,-1854).
\]
Its second leading minor is at least 46927 and its determinant at least 52924977, by concavity in b and evaluation at the two integers. The second matrix is a permutation of this one. The third has leading minors \(2952,40241540,4731493600\). Thus the weighted mean cost, hence the maximum, exceeds \(\operatorname{tr}F+\sum_i g_i=.05330\).

The ratio of the first group's total weight to the second's is \((8/3)(3/4)^k\ge3\sqrt3/4\). The first group therefore has fraction greater than .565. The normalized expected maximum before subtracting \(\alpha\) is at least
\[
 .565(.08125)+.435(.05330)=.06909175>.069>\alpha .
\]
For the last inequality, \(4x^3-3x\) is increasing on \([1/2,1]\) and its value at .9395 is below \(1/2\), giving \(\cos(\pi/9)>.9395\). This proves \(M_k>0\). The example is included in the independent [floating family check](family.log). No computer verification of a continuum is used in this argument.

The compensation can be seen directly. On the second kind of triple choose the two trine columns
\(u_1=e_1+((c-1)(e_1+e_2)+\sqrt2 s e_0)/2\),
\(u_2=e_2+((c-1)(e_1+e_2)+\sqrt2 s e_0)/2\)
and the axis column \(u_0=c e_0-s(e_1+e_2)/\sqrt2\), with \(s=1/3,\ c=\sqrt{8/9}\). These are orthonormal. The axis cost is \(1/18\). Each trine cost equals
\((13/20)(\sqrt3s/(2\sqrt2)-(1+c)/4)^2+(7/20)(1-c)^2/4<.053\).
This gives a winning basis even column by column on this triple.

## 2. Numerical adversarial searches

[oracle.py](oracle.py) computes the minimum of a **sum** of three costs as the SDP over three positive unit-trace effects summing to I. The equivalence with ordered bases follows by [extremality](../qutrit-pure-anchor-envelope/Result.md). The M test uses the same convex relaxation with simplex weights optimized separately on each triple. This is a lower bound for the minimum of the maximum over actual bases, which suffices to find failures. Negative values of the relaxed M test alone give no certificate.

[adversary.py](adversary.py) jointly changes the resolving isometry, PSD factors of costs, and log-prices for N or E. The frame uses the polar factor of a complex rectangular matrix, with physical masses \(u_i=3p_i\) equal to squared row norms. The normalized cost is \(\delta Q_i+(1-2\delta)W_i/\operatorname{tr}W_i\), \(Q_i=I-P_i,\ W_i=Q_i L_i L_i^*Q_i\). This enforces the requested lower floor. The objective uses cone dual effects to differentiate the inner optimum, and differentiates the determinants, normalizers and resolving isometry. The log-prices range over \([-6,6]\). Very small raw triple masses at most \(10^{-17}\) are omitted. The trials use Hesse, phased SICs, perturbations, the flagged tetrahedron, Two-Trine, the six-ray off-plane example, and random real and complex starts for 4 through 9 labels.

| score | power | starts | above \(2\cdot10^{-6}\) | largest normalized value |
| --- | ---: | ---: | ---: | ---: |
| M relaxation | 1.5 | 44 | 8 | .00698822 |
| M relaxation | 2 | 55 | 10 | .00591009 |
| M relaxation | 2.5 | 44 | 3 | .00564375 |
| N | 1.5 | 12 | 0 | −.00197386 |
| N | 2 | 23 | 0 | \(8.6\cdot10^{-10}\) |
| N | 2.5 | 12 | 0 | −.00194805 |
| E | 1.5 | 12 | 0 | \(2.7\cdot10^{-10}\) |
| E | 2 | 23 | 0 | \(7.5\cdot10^{-10}\) |
| E | 2.5 | 12 | 0 | −.00212947 |

[Repricing](review.log) of all 237 endpoints gave a largest absolute score change below \(4.5\cdot10^{-11}\). Effect-resolution residuals reached \(9.1\cdot10^{-7}\). The [gradient diagnostic](gradient.log) shows finite-difference and solver sensitivity. There were 47 abnormal L-BFGS-B exits and several iteration limits. Endpoint evaluations are retained in all cases. These searches give no global guarantee. See [first runs](first.log), [floor runs](floors.log), [random runs](random.log) and [input benchmarks](oracle.log).

[Two-plane optimization](family-floors.log) varies both trine latitudes and costs, and also a six-label doublet/trine/axis version. Columns are first polygon size, floor, power, symmetry-reduced M estimate, full M estimate, equal-price N score, then the five shape and price parameters in [family.py](family.py). In the symmetric seven-ray search at power two, M is positive at .37 and the best local value is negative at .38. The analytic bound above establishes failure through .35. The true global critical floor remains undetermined. The six-ray search also produced positive M values, including at the .30 floor at power two.

## 3. Coupling of geometry and cost bias

For the unperturbed price \(s_i=1\), write \(C_i=(Q_i+B_i)/2\) in the three Pauli directions on each plane. Let U be the polar basis on the triple. With \(L=\mathbb E D^2\) and
\[
 M_i^\circ=\operatorname{traceless}_{Q_i}\mathbb E_{j,k}
   D^2 Q_i[U_1]Q_i ,
\]
the bias contribution to the normalized score is
\(\sum_i p_i\operatorname{tr}(B_i M_i^\circ)/(2L)=C^\top b\),
where b stacks the Pauli coefficients. [coupled.py](coupled.py) computes this both ways.

Write c for the polar gap \(\alpha\) minus the normalized isotropic cost. At the polar basis use six skew-Hermitian generators K and the path \(U\exp(\sum_a \theta_a K_a)\). Compute the derivative \(g_0+Gb\) of the mean column cost in those coordinates and the isotropic Hessian H by differentiation. Use the predicted tilt gain
\[
 \tfrac12\mathbb E_{D^2}(g_0+Gb)^\top H^{-1}(g_0+Gb)
       =k_0+2x^\top b+b^\top K_*b .
\]
This is a local quadratic model. Only triples of determinant above .12 and least Hessian eigenvalue above .005 contribute to the predicted gain. The maximum omitted normalized weight was .01138. All triples enter the polar score. The ratio optimized over b in the model without the geometry gradient is
\[
  \sup_b\frac{C^\top b}{c+b^\top K_*b}
  =\tfrac12\sqrt{C^\top K_*^\dagger C/c}.
\]
This formula assumes \(c>0\) and C in the range of \(K_*\). The adjusted version uses \(C-2x,c+k_0\). The N and E variants add centered price variations, differentiating their respective denominators. These ratios are numerical local diagnostics. The finite B test takes the indicated direction, caps the largest individual norm at one, and evaluates actual unitary bases at step sizes 0, 1/2 and 1. Its denominator uses the observed improvement.

[1,280 perturbations and ten phased SICs](coupled.csv) gave a worst finite B ratio .199315 and strictly negative finite perturbed scores. Hesse itself has vanishing numerator and denominator. [curvature.py](curvature.py) also searches over all 28 physical isometry tangent directions at Hesse by a generalized eigenvalue calculation. The eight nontrivial row phases and nine common unitary directions are projected away. Three central-difference steps gave the following limiting estimates.

| cost variations | raw ratio | adjusted ratio |
| --- | ---: | ---: |
| B alone | .18794 | .17495 |
| B and prices in N | .18794 | .17495 |
| B and prices in E | .26686 | .28118 |

[Curvature log](curvature.log) · [finite perturbation log](coupled.log). In the worst infinitesimal B direction the norm of the cross coefficient divided by \(\sqrt\nu\) is .02520 at step .0001 and .02519 at step .001. Moreover phase .001 has \(\nu=0\) in theory and nonzero polar mark norm around \(1.4\cdot10^{-8}\) numerically. A uniform estimate proportional to \(\nu\|B\|\) would miss both effects. The measured ratios suggest retaining the actual polar gap, including its phase dependence, and the basis tilt.

## Replay

From this directory use Python 3.11+ with NumPy, SciPy and Clarabel. Stored endpoints permit a short check.

~~~sh
export PYTHONPATH=../qutrit-volume-transport:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 family.py
python3 review.py
python3 coupled.py
python3 curvature.py
~~~

For independent searches in a disposable copy, use the same path and run the following. L-BFGS-B paths and solver statuses can change with the numerical environment.

~~~sh
python3 oracle.py
python3 adversary.py
python3 adversary.py first 3 48 2000
python3 adversary.py floors 4 38 3000
python3 adversary.py random 4 55 4000
python3 floors.py
~~~
